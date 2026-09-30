"""Safety, flexible records and dependency-scoped provenance (not agent quality)."""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('parallel_runner', Path(__file__).resolve().parents[1] / 'run.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class MissionRecords(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'core.md').write_text('core rule')
        (self.root / 'domain.md').write_text('relevant rule')
        (self.root / 'unrelated.md').write_text('unrelated')
        self.scope = contextlib.ExitStack()
        self.addCleanup(self.scope.close)
        self.scope.enter_context(patch.object(runner, 'ROOT', self.root))
        self.scope.enter_context(patch.object(runner, 'CORE_SOURCES', ('core.md',)))
        self.scope.enter_context(contextlib.redirect_stdout(io.StringIO()))

    def new(self, **kwargs):
        return runner.new_mission('sample', **kwargs)

    def test_creates_one_record_and_refuses_overwrite(self):
        mission = self.new()
        self.assertEqual({'mission.md', 'context-lock.json'}, {p.name for p in mission.iterdir()})
        before = (mission / 'mission.md').read_bytes()
        self.assertIn(b'no readiness or success claimed', before)
        with self.assertRaises(FileExistsError):
            self.new()
        self.assertEqual(before, (mission / 'mission.md').read_bytes())

    def test_request_is_literal_data(self):
        request = 'Problem: `touch SHOULD_NOT_EXIST` $(echo test)\nObjective: serve customers'
        mission = self.new(request=request)
        self.assertIn(request, (mission / 'mission.md').read_text())
        self.assertFalse((self.root / 'SHOULD_NOT_EXIST').exists())

    def test_reject_path_escape_and_shell_text(self):
        for name in ('../escape', '/tmp/escape', 'a/b', '$(echo bad)', '', '..'):
            with self.assertRaises(ValueError):
                runner.new_mission(name)
        self.assertFalse((self.root / 'missions').exists())

    def test_reject_symlink_parent(self):
        real = self.root / 'real'
        real.mkdir()
        link = self.root / 'link'
        link.symlink_to(real, target_is_directory=True)
        with self.assertRaises(ValueError):
            runner.new_mission('sample', parent=link)
        self.assertEqual([], list(real.iterdir()))

    def test_unrelated_source_change_does_not_drift(self):
        mission = self.new()
        (self.root / 'unrelated.md').write_text('changed unrelated workflow')
        (self.root / 'new-unrelated.md').write_text('added unrelated workflow')
        self.assertEqual([], runner.status(mission))

    def test_changed_tracked_source_detected_without_rewriting(self):
        mission = self.new(sources=['domain.md'])
        before = (mission / 'context-lock.json').read_bytes()
        (self.root / 'domain.md').write_text('changed policy')
        self.assertEqual(['domain.md'], runner.status(mission))
        self.assertEqual(before, (mission / 'context-lock.json').read_bytes())
        with self.assertRaises(ValueError):
            runner.track_sources(mission, ['domain.md'])
        self.assertEqual(before, (mission / 'context-lock.json').read_bytes())

    def test_deleted_source_reported(self):
        mission = self.new(sources=['domain.md'])
        (self.root / 'domain.md').unlink()
        self.assertEqual(['domain.md'], runner.status(mission))

    def test_new_relevant_source_can_be_tracked(self):
        mission = self.new()
        runner.track_sources(mission, ['domain.md'])
        self.assertIn('domain.md', runner.read_lock(mission)['files'])
        self.assertEqual([], runner.status(mission))

    def test_invalid_source_rejected_before_create(self):
        with self.assertRaises(ValueError):
            self.new(sources=['missing.md'])
        self.assertFalse((self.root / 'missions').exists())

    def test_source_symlink_outside_library_rejected(self):
        with tempfile.TemporaryDirectory() as outside:
            source = Path(outside) / 'private.md'
            source.write_text('do not read')
            (self.root / 'escape.md').symlink_to(source)
            with self.assertRaises(ValueError):
                self.new(sources=['escape.md'])

    def test_custom_record_without_lock_is_supported(self):
        folder = self.root / 'custom'
        folder.mkdir()
        record = folder / 'my-notebook.md'
        record.write_text('Status: investigating\n')
        self.assertIsNone(runner.status(folder))
        self.assertIsNone(runner.status(record))

    def test_schema_one_lock_is_readable(self):
        mission = self.new()
        lock = runner.read_lock(mission)
        lock['schema'] = 1
        (mission / 'context-lock.json').write_text(json.dumps(lock))
        self.assertEqual([], runner.status(mission))

    def test_malformed_lock_is_not_silently_reset(self):
        mission = self.new()
        path = mission / 'context-lock.json'
        path.write_text('{"schema":2,"files":[]}')
        with self.assertRaises(ValueError):
            runner.status(mission)
        self.assertEqual('{"schema":2,"files":[]}', path.read_text())

    def test_new_does_not_call_global_admission_check(self):
        with patch.object(runner, 'check', side_effect=AssertionError('must not call')):
            with patch('sys.argv', ['run.py', 'new', 'sample']):
                self.assertEqual(0, runner.main())

    def test_no_records_reports_missing_input(self):
        with self.assertRaises(ValueError):
            runner.status(self.root / 'absent')


if __name__ == '__main__':
    unittest.main()
