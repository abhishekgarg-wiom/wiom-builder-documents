import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('wiom', ROOT / 'v1/scripts/wiom.py')
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)


class MissionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.root = self.base / 'library'
        (self.root / 'v1/context').mkdir(parents=True)
        (self.root / 'v1/templates').mkdir()
        (self.root / 'source.md').write_text('authoritative source')
        w.write_json(self.root / 'v1/context/registry.json', {'sources': [{'id': 'S1', 'path': 'source.md'}]})
        for f in ('mission.md', 'design.md', 'verification.md'):
            (self.root / 'v1/templates' / f).write_text((ROOT / 'v1/templates' / f).read_text())
        self.m = w.new_mission(self.root, 'test-mission', 'Protect service work', 'concept')

    def tearDown(self):
        self.tmp.cleanup()

    def artifact(self, name='proof.md', text='Observed evidence'):
        p = self.m / name
        p.write_text(text)
        return {'path': name, 'sha256': w.digest(p)}

    def valid(self, endpoint='concept'):
        e = w.read_json(self.m / 'evidence.json')
        e['endpoint'] = endpoint
        e['author'] = 'builder-1'
        e['problem_acceptance'] = {'accepted': True, 'by': 'owner', 'reference': 'Accepted user brief, turn 1'}
        kinds = ['foundation', 'boundaries', 'existing-system', 'architecture', 'concept']
        if endpoint != 'concept':
            kinds += ['design', 'regression-plan']
        if endpoint in ('implementation', 'release'):
            repo = self.base / 'app'
            repo.mkdir(exist_ok=True)
            subprocess.run(['git', 'init', '-q', str(repo)], check=True)
            (repo / 'app.py').write_text('print("working")\n')
            subprocess.run(['git', '-C', str(repo), 'add', '.'], check=True)
            subprocess.run(['git', '-C', str(repo), '-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'fixture'], check=True)
            e['repositories'] = [w.repo_snapshot(repo)]
            kinds += ['tests', 'runtime', 'regression']
        proof = self.artifact()
        e['checks'] = [{'id': str(i), 'kind': kind, 'status': 'pass', 'requirement': 'Test requirement',
                        'result': 'Observed result', 'artifacts': [proof]} for i, kind in enumerate(kinds)]
        for c in e['checks']:
            if c['kind'] in ('tests', 'regression'):
                c.update(command='fixture command (test data only)', exit_code=0, environment='isolated test fixture')
        e['review'] = {'independent': True, 'reviewer': 'reviewer-2', 'endpoint': endpoint,
                       'verdict': 'PASS', 'snapshot': w.snapshot(self.m, e),
                       'artifacts': [{'path': 'verification.md', 'sha256': w.digest(self.m / 'verification.md')}]}
        w.write_json(self.m / 'evidence.json', e)
        return e

    def errors(self, e=None):
        if e is not None:
            w.write_json(self.m / 'evidence.json', e)
        return w.check(self.m, self.root)

    def test_fresh_mission_is_not_ready(self):
        self.assertGreater(len(self.errors()), 5)

    def test_valid_concept_can_pass(self):
        self.valid()
        self.assertEqual(self.errors(), [])

    def test_no_overwrite_on_duplicate(self):
        before = (self.m / 'mission.md').read_bytes()
        with self.assertRaises(ValueError):
            w.new_mission(self.root, 'test-mission', 'replace', 'concept')
        self.assertEqual(before, (self.m / 'mission.md').read_bytes())

    def test_path_traversal_names_rejected(self):
        for name in ('../escape', '/tmp/escape', 'a/b', '.', 'a;touch-x', 'hello world'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                w.new_mission(self.root, name, 'problem', 'concept')

    def test_empty_problem_rejected(self):
        with self.assertRaises(ValueError):
            w.new_mission(self.root, 'empty', ' ', 'concept')

    def test_problem_is_data_not_shell(self):
        text = '$(touch /tmp/unwanted) `echo nope` <script> & 中文 हिन्दी'
        m = w.new_mission(self.root, 'literal', text, 'concept')
        self.assertIn(text, (m / 'mission.md').read_text())

    def test_missing_workspace_rejected(self):
        with self.assertRaises(ValueError):
            w.new_mission(self.root, 'x', 'p', 'concept', self.base / 'missing')

    def test_workspace_symlink_escape_rejected(self):
        workspace = self.base / 'workspace'
        workspace.mkdir()
        (workspace / 'docs').symlink_to(self.base)
        with self.assertRaises(ValueError):
            w.new_mission(self.root, 'x', 'p', 'concept', workspace)

    def test_context_change_invalidates_review(self):
        self.valid()
        (self.root / 'source.md').write_text('changed rule')
        self.assertTrue(any('Context changed' in x for x in self.errors()))

    def test_deleted_context_source_is_error(self):
        self.valid()
        (self.root / 'source.md').unlink()
        with self.assertRaises(ValueError):
            self.errors()

    def test_changed_design_stales_review(self):
        self.valid()
        (self.m / 'design.md').write_text('changed design')
        self.assertTrue(any('stale' in x for x in self.errors()))

    def test_changed_ledger_claim_stales_review(self):
        e = self.valid()
        e['checks'][0]['result'] = 'Different claim after review'
        self.assertTrue(any('stale' in x for x in self.errors(e)))

    def test_refreshed_context_requires_impact_assessment(self):
        e = self.valid()
        e['context_changes'] = [{'paths': ['source.md'], 'impact': 'pending assessment'}]
        e['review']['snapshot'] = w.snapshot(self.m, e)
        self.assertTrue(any('impact assessment' in x for x in self.errors(e)))

    def test_missing_check_id_rejected(self):
        e = self.valid()
        e['checks'][0].pop('id')
        self.assertTrue(any('string ID' in x for x in self.errors(e)))

    def test_self_review_rejected(self):
        e = self.valid()
        e['review']['reviewer'] = e['author']
        self.assertTrue(any('Independent reviewer' in x for x in self.errors(e)))

    def test_missing_acceptance_rejected(self):
        e = self.valid()
        e['problem_acceptance']['accepted'] = False
        self.assertTrue(any('acceptance' in x for x in self.errors(e)))

    def test_changed_artifact_rejected(self):
        self.valid()
        (self.m / 'proof.md').write_text('changed evidence')
        self.assertTrue(any('changed artifact' in x for x in self.errors()))

    def test_changed_verification_report_rejected(self):
        self.valid()
        (self.m / 'verification.md').write_text('REWORK: blocking finding')
        self.assertTrue(any('changed artifact' in x for x in self.errors()))

    def test_review_report_must_be_included(self):
        e = self.valid()
        e['review']['artifacts'] = [self.artifact()]
        self.assertTrue(any('hashed verification.md' in x for x in self.errors(e)))

    def test_dirty_submodule_content_changes_snapshot(self):
        self.valid('implementation')
        parent = self.base / 'app'
        child = self.base / 'child'
        child.mkdir()
        subprocess.run(['git', 'init', '-q', str(child)], check=True)
        (child / 'lib.py').write_text('original')
        subprocess.run(['git', '-C', str(child), 'add', '.'], check=True)
        subprocess.run(['git', '-C', str(child), '-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'fixture'], check=True)
        subprocess.run(['git', '-C', str(parent), '-c', 'protocol.file.allow=always', 'submodule', 'add', '-q', str(child), 'vendor'], check=True)
        (parent / 'vendor/lib.py').write_text('dirty version one')
        before = w.repo_snapshot(parent)
        (parent / 'vendor/lib.py').write_text('dirty version two')
        self.assertNotEqual(before, w.repo_snapshot(parent))

    def test_open_blocker_rejected(self):
        e = self.valid()
        e['findings'] = [{'id': 'B1', 'blocking': True, 'status': 'open'}]
        self.assertTrue(any('blocking finding' in x for x in self.errors(e)))

    def test_duplicate_checks_rejected(self):
        e = self.valid()
        e['checks'].append(copy.deepcopy(e['checks'][0]))
        self.assertTrue(any('unique' in x for x in self.errors(e)))

    def test_na_cannot_waive_boundary(self):
        e = self.valid()
        e['checks'][1].update(status='na', reason='did not write a spec', reviewed_by='reviewer-2')
        self.assertTrue(any('cannot be waived' in x for x in self.errors(e)))

    def test_concept_does_not_certify_implementation(self):
        self.valid()
        errors = w.check(self.m, self.root, 'implementation')
        self.assertTrue(any('actual Git' in x for x in errors))
        self.assertTrue(any('exact endpoint' in x for x in errors))

    def test_valid_implementation_fixture_passes(self):
        self.valid('implementation')
        self.assertEqual(self.errors(), [])

    def test_changed_code_invalidates_review(self):
        self.valid('implementation')
        (self.base / 'app/app.py').write_text('changed implementation')
        errors = self.errors()
        self.assertTrue(any('Repository changed' in x for x in errors))
        self.assertTrue(any('stale' in x for x in errors))

    def test_untracked_code_changes_snapshot(self):
        self.valid('implementation')
        (self.base / 'app/new.py').write_text('new code')
        self.assertTrue(any('Repository changed' in x for x in self.errors()))

    def test_nonzero_test_cannot_pass(self):
        e = self.valid('implementation')
        next(c for c in e['checks'] if c['kind'] == 'tests')['exit_code'] = 1
        self.assertTrue(any('zero exit' in x for x in self.errors(e)))

    def test_boolean_is_not_exit_code(self):
        e = self.valid('implementation')
        next(c for c in e['checks'] if c['kind'] == 'tests')['exit_code'] = False
        self.assertTrue(any('zero exit' in x for x in self.errors(e)))

    def test_release_requires_authority_and_observation(self):
        self.valid('release')
        errors = self.errors()
        self.assertTrue(any('authorization' in x for x in errors))
        self.assertTrue(any('not evaluated' in x for x in errors))

    def test_unknown_endpoint_rejected(self):
        self.valid()
        self.assertEqual(w.check(self.m, self.root, 'shipped-ish'), ['Unknown endpoint.'])


if __name__ == '__main__':
    unittest.main()
