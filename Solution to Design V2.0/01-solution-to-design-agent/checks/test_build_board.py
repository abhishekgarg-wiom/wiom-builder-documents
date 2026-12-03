"""Tests for skills/solution-workflow-board/build_board.py: it builds the fixture run, survives heading
rewording, and its self-check catches a page that drops or changes what the files say.

Run from this folder: python3 -m unittest -q test_build_board
"""
import contextlib
import io
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIX = HERE / 'fixtures'
sys.path.insert(0, str(HERE.parent / 'skills' / 'solution-workflow-board'))
import build_board as bb  # noqa: E402

RUN_FILES = ('SOLUTION_WORKFLOW.md', 'WORKFLOW_CRITIQUE.md', 'PRD_TRACE.md', 'MISSION_NOTEBOOK.md')


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for name in RUN_FILES:
            shutil.copy(FIX / name, self.tmp / name)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def edit(self, name, old, new, regex=False):
        p = self.tmp / name
        text = p.read_text(encoding='utf-8')
        if regex:
            new_text = re.sub(old, new, text, flags=re.M)
            self.assertNotEqual(text, new_text, f'{name}: pattern {old!r} matched nothing')
        else:
            self.assertIn(old, text, f'{name} lacks the text to change')
            new_text = text.replace(old, new, 1)
        p.write_text(new_text, encoding='utf-8')

    def build(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = bb.main([str(self.tmp), '--now', '2027-01-02 12:00'])
        return code, out.getvalue()

    def page(self):
        return (self.tmp / 'SOLUTION_WORKFLOW.html').read_text(encoding='utf-8')

    def recheck(self, page):
        """Build the expectations, then check a changed page against them."""
        b = bb.Board(self.tmp, '2027-01-02 12:00')
        b.build()
        return bb.self_check(b, page)[0]


class Builds(Base):
    def test_fixture_builds_and_passes(self):
        code, out = self.build()
        self.assertEqual(code, 0, out)
        self.assertIn('self-check: PASS', out)
        page = self.page()
        self.assertNotIn('{{', page)
        self.assertIn('<meta name="workflow-version" content="DRAFT v1.r0">', page)
        for i in ('HF-1', 'HF-2', 'DD-1'):
            self.assertIn(f'id="{i}"', page)
        self.assertIn('verdict-PUSHBACK', page)

    def test_counts(self):
        code, out = self.build()
        self.assertIn('2 happy flows', out)
        self.assertIn('2 new + 1 extended screens', out)
        self.assertIn('1 decisions (0 open)', out)       # DD-1 ruled in the notebook
        self.assertIn('1 PRD questions (1 open)', out)
        self.assertIn('critic PUSHBACK', out)

    def test_open_decision_without_notebook_ruling(self):
        (self.tmp / 'MISSION_NOTEBOOK.md').unlink()
        code, out = self.build()
        self.assertEqual(code, 0, out)
        self.assertIn('1 decisions (1 open)', out)

    def test_baseline_capture_shown(self):
        (self.tmp / 'csp' / 'baseline').mkdir(parents=True)
        shutil.copy(FIX / 'baseline-earnings.png', self.tmp / 'csp' / 'baseline' / 'earnings.png')
        code, out = self.build()
        self.assertEqual(code, 0, out)
        self.assertIn('src="csp/baseline/earnings.png"', self.page())

    def test_heading_wording_changes(self):
        self.edit('SOLUTION_WORKFLOW.md', r'^## (§\w+) .*$', r'## \1 · Something else entirely', regex=True)
        self.edit('WORKFLOW_CRITIQUE.md', '## Verdict: PUSHBACK', '## The overall verdict — PUSHBACK')
        code, out = self.build()
        self.assertEqual(code, 0, out)
        self.assertIn('critic PUSHBACK', out)

    def test_sections_without_numbers_found_by_content(self):
        for old, new in (('## §3 Happy flows', '## Journeys'), ('## §4 Corner cases known now', '## Odd cases'),
                         ('## §5 Screens and surfaces', '## Surfaces'), ('## §6 Design decisions for the builder', '## Choices'),
                         ('## §7 Questions for the PRD owner', '## Asks'), ('## §8 Trace map', '## Mapping')):
            self.edit('SOLUTION_WORKFLOW.md', old, new)
        code, out = self.build()
        self.assertEqual(code, 0, out)
        self.assertIn('2 happy flows', out)
        self.assertIn('id="DD-1"', self.page())

    def test_extra_columns_and_notes_kept(self):
        self.edit('SOLUTION_WORKFLOW.md', '| Actor | App | What they can do in this solution | PRD ids |\n|---|---|---|---|\n'
                  '| CSP owner | CSP | see a delay and its date; ask for a callback once | R1, R2 |',
                  '| Actor | App | What they can do in this solution | PRD ids | Since |\n|---|---|---|---|---|\n'
                  '| CSP owner | CSP | see a delay and its date; ask for a callback once | R1, R2 | v1 |\n\n'
                  'Note: Finance acts in no flow.')
        code, out = self.build()
        self.assertEqual(code, 0, out)
        page = self.page()
        self.assertIn('<th>Since</th>', page)
        self.assertIn('Finance acts in no flow.', page)

    def test_table_split_by_blank_line(self):
        self.edit('SOLUTION_WORKFLOW.md', '| R2 | HF-2 | |\n', '\n| R2 | HF-2 | |\n')
        code, out = self.build()
        self.assertEqual(code, 0, out)

    def test_builder_flags_shown(self):
        self.edit('SOLUTION_WORKFLOW.md', '## §F Flags\n\nNone.',
                  '## §F Flags\n\n- SW-NO-ENTRY · owner: builder · no door today\n- SW-PRD-SILENT PRD-1 · owner: PRD owner')
        code, out = self.build()
        self.assertEqual(code, 0, out)
        page = self.page()
        self.assertIn('<code>SW-NO-ENTRY</code>', page)
        self.assertNotIn('SW-PRD-SILENT', page)

    def test_no_builder_flags_drops_section(self):
        code, out = self.build()
        self.assertNotIn('id="flags"', self.page())

    def test_missing_critique(self):
        (self.tmp / 'WORKFLOW_CRITIQUE.md').unlink()
        code, out = self.build()
        self.assertEqual(code, 0, out)
        self.assertIn('flag: WB-MISSING-INPUT WORKFLOW_CRITIQUE.md', out)
        self.assertIn('Not written yet', self.page())

    def test_missing_section(self):
        self.edit('SOLUTION_WORKFLOW.md', r'^## §9 Out of scope\n(?:.*\n)*?(?=## §10)', '', regex=True)
        code, out = self.build()
        self.assertEqual(code, 0, out)
        self.assertIn('flag: WB-MISSING-INPUT SOLUTION_WORKFLOW.md §9', out)

    def test_no_workflow(self):
        (self.tmp / 'SOLUTION_WORKFLOW.md').unlink()
        code, out = self.build()
        self.assertEqual(code, 2)


class SelfCheckCatches(Base):
    def setUp(self):
        super().setUp()
        code, out = self.build()
        self.assertEqual(code, 0, out)
        self.good = self.page()

    def misses(self, old, new, regex=False):
        if regex:
            page = re.sub(old, new, self.good, count=1, flags=re.S)
            self.assertNotEqual(page, self.good, f'pattern {old!r} matched nothing')
        else:
            self.assertIn(old, self.good)
            page = self.good.replace(old, new, 1)
        return self.recheck(page)

    def test_good_page_has_no_miss(self):
        self.assertEqual(self.recheck(self.good), [])

    def test_dropped_trace_row(self):
        m = self.misses(r'<tr><td><code>R1 MUST NOT \(i\)</code></td>.*?</tr>', '', regex=True)
        self.assertTrue(any('row "R1 MUST NOT (i)" is not on the page' in x for x in m), m)
        self.assertTrue(any('PRD_TRACE.md: app-facing row "R1 MUST NOT (i)"' in x for x in m), m)

    def test_changed_cell(self):
        m = self.misses('refused; sees it is already asked', 'refused')
        self.assertTrue(any('row "CC-1", cell "outcome"' in x for x in m), m)

    def test_dropped_step(self):
        m = self.misses(r'<li>app — confirms the request — S-3</li>', '', regex=True)
        self.assertIn('HF-2: 2 steps in the file, 1 on the page', m)

    def test_dropped_option(self):
        m = self.misses(r'<li>\(b\) a new screen[^<]*</li>', '', regex=True)
        self.assertIn('DD-1: 2 options in the file, 1 on the page', m)

    def test_dropped_flow_and_decision(self):
        m = self.misses('id="HF-1"', 'id="HF-x"')
        self.assertIn('HF-1: no happy-flow block on the page', m)
        m = self.misses('<div class="dd" id="DD-1"', '<div class="dd" id="DD-9"')
        self.assertIn('DD-1: no decision card on the page', m)

    def test_changed_mermaid(self):
        m = self.misses('P[push] --&gt; D[delay details]', 'P[push] --&gt; X[other]')
        self.assertIn('SOLUTION_WORKFLOW.md §3 HF-1: its mermaid block is not on the page verbatim', m)

    def test_placeholder_and_stamp(self):
        m = self.misses('<meta name="workflow-version" content="DRAFT v1.r0">', '<meta name="workflow-version" content="{{X}}">')
        self.assertTrue(any(x.startswith('placeholder left') for x in m), m)
        self.assertTrue(any(x.startswith('meta workflow-version') for x in m), m)

    def test_critique_table_row(self):
        m = self.misses('<tr><td>Nothing dropped</td><td>holds</td></tr>', '')
        self.assertTrue(any(x.startswith('WORKFLOW_CRITIQUE.md: table 1 has 2 rows in the file, 1 on the page') for x in m), m)

    def test_ids_with_markup_are_not_false_misses(self):
        # cell text is compared as read, so backticks, bold and escaped characters never miss
        self.edit('SOLUTION_WORKFLOW.md', '| T1 | S-2 | |', '| T1 | S-2 | `code` and **bold** & <angle> |')
        code, out = self.build()
        self.assertEqual(code, 0, out)


if __name__ == '__main__':
    unittest.main()
