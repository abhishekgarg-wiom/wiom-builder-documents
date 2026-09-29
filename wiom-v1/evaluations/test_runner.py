"""Safety and resume checks for the local starter; not mission quality tests."""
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
    def test_create_and_refuse_overwrite(self):
        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()):
            parent = Path(temp)
            destination = runner.new_mission('sample', parent)
            before = (destination / 'mission.md').read_text()
            self.assertIn('Mission: sample', before)
            self.assertIn('no readiness or success claimed', before)
            with self.assertRaises(FileExistsError):
                runner.new_mission('sample', parent)
            self.assertEqual(before, (destination / 'mission.md').read_text())
            self.assertIn('NOT REVIEWED', (destination / 'verification.md').read_text())

    def test_reject_path_escape_and_shell_text(self):
        with tempfile.TemporaryDirectory() as temp:
            for name in ('../escape', '/tmp/escape', 'a/b', '$(echo bad)', '', '..'):
                with self.assertRaises(ValueError):
                    runner.new_mission(name, Path(temp))
            self.assertEqual([], list(Path(temp).iterdir()))

    def test_reject_symlink_parent(self):
        with tempfile.TemporaryDirectory() as temp:
            real = Path(temp) / 'real'
            real.mkdir()
            link = Path(temp) / 'link'
            link.symlink_to(real, target_is_directory=True)
            with self.assertRaises(ValueError):
                runner.new_mission('sample', link)
            self.assertEqual([], list(real.iterdir()))

    def test_drift_detected_without_rewriting_lock(self):
        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()):
            with patch.object(runner, 'snapshot', return_value={'source.md': 'old'}):
                destination = runner.new_mission('sample', Path(temp))
            before = (destination / 'context-lock.json').read_bytes()
            with patch.object(runner, 'snapshot', return_value={'source.md': 'new', 'added.md': 'new'}):
                self.assertEqual(['added.md', 'source.md'], runner.status(destination))
            self.assertEqual(before, (destination / 'context-lock.json').read_bytes())

    def test_incomplete_mission_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                runner.status(temp)


if __name__ == '__main__':
    unittest.main()
