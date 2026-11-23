"""Tests for s2dcheck.py: each check passes on the fixtures and fails on a broken copy.

Run: python3 -m unittest discover -s "Solution to Design V1.0/01-solution-to-design-agent/checks" -v
"""
import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

import s2dcheck

FIX = Path(__file__).resolve().parent / 'fixtures'


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = s2dcheck.main([str(a) for a in argv])
    return code, out.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for f in FIX.iterdir():
            shutil.copy(f, self.tmp / f.name)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def edit(self, name, old, new):
        p = self.tmp / name
        text = p.read_text(encoding='utf-8')
        self.assertIn(old, text, f'fixture {name} lacks the text to mutate')
        p.write_text(text.replace(old, new, 1), encoding='utf-8')

    def f(self, name):
        return self.tmp / name


class TestIds(Base):
    def test_ids_from_wiom_format(self):
        ids = s2dcheck.prd_ids(self.f('PRD_EXAMPLE.md').read_text(encoding='utf-8'))
        for want in ('R1', 'R1a', 'R1b', 'R1 MUST NOT (i)', 'AC-FAIL-1', 'G1', 'B1', 'C-01', 'T2', 'T-1', 'NA-1', 'OQ-1'):
            self.assertIn(want, ids)
        self.assertEqual(len(ids), len(set(ids)))


class TestTrace(Base):
    def test_pass(self):
        self.assertEqual(run('trace', self.f('PRD_EXAMPLE.md'), self.f('PRD_TRACE.md'))[0], 0)

    def test_missing_row_fails(self):
        self.edit('PRD_TRACE.md', '| R2a | MUST |', '| R2x | MUST |')
        code, out = run('trace', self.f('PRD_EXAMPLE.md'), self.f('PRD_TRACE.md'))
        self.assertEqual(code, 1)
        self.assertIn('missing from trace: R2a', out)

    def test_bad_enum_fails(self):
        self.edit('PRD_TRACE.md', '| CSP owner | CSP | DOES | SETTLED |', '| CSP owner | CSP | CLICKS | SETTLED |')
        self.assertEqual(run('trace', self.f('PRD_EXAMPLE.md'), self.f('PRD_TRACE.md'))[0], 1)


class TestWorkflow(Base):
    def test_pass(self):
        self.assertEqual(run('workflow', self.f('PRD_TRACE.md'), self.f('SOLUTION_WORKFLOW.md'))[0], 0)

    def test_unplaced_item_fails(self):
        self.edit('SOLUTION_WORKFLOW.md', '| R2a | HF-2 | |\n', '')
        code, out = run('workflow', self.f('PRD_TRACE.md'), self.f('SOLUTION_WORKFLOW.md'))
        self.assertEqual(code, 1)
        self.assertIn('R2a has no row', out)

    def test_single_option_decision_fails(self):
        self.edit('SOLUTION_WORKFLOW.md', '- (b) a new screen — room for what happens next\n', '')
        code, out = run('workflow', self.f('PRD_TRACE.md'), self.f('SOLUTION_WORKFLOW.md'))
        self.assertEqual(code, 1)
        self.assertIn('DD-1: 1 option', out)

    def test_undefined_screen_fails(self):
        self.edit('SOLUTION_WORKFLOW.md', '2. app — confirms the request — S-3', '2. app — confirms the request — S-9')
        self.assertEqual(run('workflow', self.f('PRD_TRACE.md'), self.f('SOLUTION_WORKFLOW.md'))[0], 1)

    def test_out_without_reason_fails(self):
        self.edit('SOLUTION_WORKFLOW.md', '| T-1 | OUT — accepted trade-off, no reminder in this release | |', '| T-1 | OUT | |')
        self.assertEqual(run('workflow', self.f('PRD_TRACE.md'), self.f('SOLUTION_WORKFLOW.md'))[0], 1)

    def test_story_without_happy_flow_fails(self):
        self.edit('SOLUTION_WORKFLOW.md', '| R2 | HF-2 | |', '| R2 | CC-1 | |')
        code, out = run('workflow', self.f('PRD_TRACE.md'), self.f('SOLUTION_WORKFLOW.md'))
        self.assertEqual(code, 1)
        self.assertIn('R2: an app-facing story needs at least one happy flow', out)

    def test_missing_flags_section_fails(self):
        self.edit('SOLUTION_WORKFLOW.md', '## §F Flags', '## Flags')
        self.assertEqual(run('workflow', self.f('PRD_TRACE.md'), self.f('SOLUTION_WORKFLOW.md'))[0], 1)


class TestCorners(Base):
    def test_pass(self):
        self.assertEqual(run('corners', self.f('SOLUTION_WORKFLOW.md'), self.f('CORNER_CASES.md'))[0], 0)

    def test_empty_cell_fails(self):
        self.edit('CORNER_CASES.md', '| K4 | CC-3 | N/A — no timer |', '| K4 | CC-3 |  |')
        self.assertEqual(run('corners', self.f('SOLUTION_WORKFLOW.md'), self.f('CORNER_CASES.md'))[0], 1)

    def test_dropped_known_case_fails(self):
        self.edit('CORNER_CASES.md', '| CC-2 | K6 | HF-2 step 1 | no network |', '| CC-9 | K6 | HF-2 step 1 | no network |')
        code, out = run('corners', self.f('SOLUTION_WORKFLOW.md'), self.f('CORNER_CASES.md'))
        self.assertEqual(code, 1)
        self.assertIn('CC-2 (workflow §4) is not carried', out)


class TestCoverage(Base):
    def args(self):
        return ('coverage', self.f('PRD_TRACE.md'), self.f('COVERAGE.md'), self.f('flow.json'),
                '--corners', self.f('CORNER_CASES.md'))

    def test_pass(self):
        self.assertEqual(run(*self.args())[0], 0)

    def test_unknown_screen_fails(self):
        self.edit('COVERAGE.md', '| R2a | SHOWN | hf2-asked |', '| R2a | SHOWN | hf2-drawn |')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('hf2-drawn', out)

    def test_pass_verdict_with_gap_fails(self):
        self.edit('COVERAGE.md', '| CC-1 | SHOWN | cc1-already |', '| CC-1 | NOT BUILT | — |')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('verdict PASS, but', out)

    def test_ruled_status_passes(self):
        self.edit('COVERAGE.md', '| CC-1 | SHOWN | cc1-already |', '| CC-1 | RULED | — |')
        self.assertEqual(run(*self.args())[0], 0)

    def test_corner_case_from_other_app_screen_is_not_required(self):
        self.edit('SOLUTION_WORKFLOW.md', '| S-3 | callback confirmation | CSP | New | HF-2 | — |',
                  '| S-3 | callback confirmation | Customer | New | HF-2 | — |')
        self.edit('SOLUTION_WORKFLOW.md', '| CC-2 | K6 | HF-2 step 1 |', '| CC-2 | K6 | S-3 |')
        self.edit('CORNER_CASES.md', '| CC-2 | K6 | HF-2 step 1 | no network |', '| CC-9 | K6 | HF-2 step 1 | no network |')
        code, out = run('corners', self.f('SOLUTION_WORKFLOW.md'), self.f('CORNER_CASES.md'))
        self.assertNotIn('CC-2 (workflow §4) is not carried', out)


class TestPaths(unittest.TestCase):
    def test_folder_paths_resolve(self):
        code, out = run('paths')
        self.assertEqual(code, 0, out)


class TestVendored(unittest.TestCase):
    def test_copies_match_their_record(self):
        """The copied lanes and context match VENDORED.md, with or without the sources beside the folder."""
        import importlib.util
        spec = importlib.util.spec_from_file_location('sync_lanes', Path(__file__).resolve().parent / 'sync_lanes.py')
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.assertEqual(mod.verify_from_record(), [])


if __name__ == '__main__':
    unittest.main()
