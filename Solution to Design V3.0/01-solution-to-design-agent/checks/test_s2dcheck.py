"""Tests for s2dcheck.py: each check passes on the fixtures and fails on a broken copy.

Run: python3 -m unittest discover -s "Solution to Design V3.0/01-solution-to-design-agent/checks" -v
"""
import contextlib
import io
import json
import re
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
            if f.is_file():   # folders (run-t5/) are whole runs, copied by the tests that use them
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

    def test_hand_typed_read_time_warns_not_fails(self):
        # T6-2: "Read: 12:00" in a file written at 14:38.
        import os
        p = self.f('PRD_TRACE.md')
        text = p.read_text(encoding='utf-8')
        text = re.sub(r'^(Status: v\d+[^\n]*)$', r'\1 · Read: 2026-12-04 12:00', text, count=1, flags=re.M)
        p.write_text(text, encoding='utf-8')
        import datetime as dt
        saved = dt.datetime(2026, 12, 4, 14, 38).timestamp()
        os.utime(p, (saved, saved))
        code, out = run('trace', self.f('PRD_EXAMPLE.md'), p)
        self.assertEqual(code, 0, out)
        self.assertIn('WARN the header says 2026-12-04 12:00', out)

    def test_missing_row_fails(self):
        self.edit('PRD_TRACE.md', '| R2a | MUST |', '| R2x | MUST |')
        code, out = run('trace', self.f('PRD_EXAMPLE.md'), self.f('PRD_TRACE.md'))
        self.assertEqual(code, 1)
        self.assertIn('missing from trace: R2a', out)

    def test_bad_enum_fails(self):
        self.edit('PRD_TRACE.md', '| CSP owner | CSP | DOES | SETTLED |', '| CSP owner | CSP | CLICKS | SETTLED |')
        self.assertEqual(run('trace', self.f('PRD_EXAMPLE.md'), self.f('PRD_TRACE.md'))[0], 1)


class TestAsks(Base):
    def asks(self):
        return run('asks', self.f('ASKS_MESSAGE.md'))

    # procedure owner, 2026-12-07: every option compared on goal, customer effort, risk, team effort
    def test_compact_option_missing_risk_fails(self):
        self.edit('ASKS_MESSAGE.md', ' · Risk: a worry before they can act', '')
        code, out = self.asks()
        self.assertEqual(code, 1)
        self.assertIn('question 1: option B has no Risk:', out)

    def test_no_comparison_fails(self):
        self.edit('ASKS_MESSAGE.md', '   Goal: Not measured · Effort: none, they look there already · Risk: none recorded · Team: one row\n', '')
        self.edit('ASKS_MESSAGE.md', '   Goal: Not measured · Effort: none · Risk: a worry before they can act · Team: a new card\n', '')
        code, out = self.asks()
        self.assertEqual(code, 1)
        self.assertIn('question 1: the options are not compared on goal, customer effort, risk and team effort', out)

    def test_table_missing_row_fails(self):
        self.edit('ASKS_MESSAGE.md', '| Team effort | A panel | A new screen | A note |\n', '')
        code, out = self.asks()
        self.assertEqual(code, 1)
        self.assertIn('question 2: no "| Team effort |" row comparing the options', out)

    def test_table_empty_cell_fails(self):
        self.edit('ASKS_MESSAGE.md', '| Risk | None recorded | None recorded | They may miss it |', '| Risk | None recorded | None recorded |  |')
        code, out = self.asks()
        self.assertEqual(code, 1)
        self.assertIn('the "Risk" row has an empty cell', out)

    def test_pass(self):
        code, out = self.asks()
        self.assertEqual(code, 0, out)
        self.assertIn('2 numbered question(s) with options (1, 2)', out)   # 3 has no A/B options: not a choice

    def test_no_suggested(self):
        self.edit('ASKS_MESSAGE.md', '(suggested). Where', '. Where')
        code, out = self.asks()
        self.assertEqual(code, 1)
        self.assertIn('question 1: no option is marked "(suggested)"', out)

    def test_two_suggested(self):
        self.edit('ASKS_MESSAGE.md', '- **B.** Its own screen.', '- **B.** Its own screen (suggested).')
        code, out = self.asks()
        self.assertIn('question 2: 2 options are marked "(suggested)" (A, B)', out)

    def test_no_why(self):
        self.edit('ASKS_MESSAGE.md', '*Why A:* partners open earnings when money is late.\n', '')
        code, out = self.asks()
        self.assertEqual(code, 1)
        self.assertIn('question 1: no "Why <letter>:" line', out)

    def test_why_letter_mismatch(self):
        self.edit('ASKS_MESSAGE.md', 'Why A: one step', 'Why B: one step')
        code, out = self.asks()
        self.assertEqual(code, 1)
        self.assertIn('question 2: "Why B:" but the suggested option is A', out)
        self.assertNotIn('question 1:', out)

    def test_single_option(self):
        self.edit('ASKS_MESSAGE.md', '**B.** On the home screen. Seen sooner, but far from the payout history.\n', '')
        code, out = self.asks()
        self.assertIn('question 1: 1 option; a choice needs at least A and B', out)

    def test_several_files(self):
        other = self.f('OTHER.md')
        other.write_text('**1. Pick one?**\n**A.** this\n**B.** that\n', encoding='utf-8')
        code, out = run('asks', self.f('ASKS_MESSAGE.md'), other)
        self.assertEqual(code, 1)
        self.assertIn('OTHER.md: question 1: no option is marked', out)


class TestWorkflowBrief(Base):
    def wf(self):
        return run('workflow', self.f('PRD_TRACE.md'), self.f('SOLUTION_WORKFLOW.md'))

    def test_brief_passes(self):
        code, out = self.wf()
        self.assertEqual(code, 0, out)

    def test_missing_part(self):
        self.edit('SOLUTION_WORKFLOW.md', '### 7. How it helps', '### 7. Why it is good')
        code, out = self.wf()
        self.assertEqual(code, 1)
        self.assertIn('§0 Review brief has no "### How it helps" part', out)

    def test_part_without_number_or_curly_quote(self):
        self.edit('SOLUTION_WORKFLOW.md', "### 5. Today's journey", '### Today\u2019s journey')
        self.assertEqual(self.wf()[0], 0)

    def test_old_paragraph_fails(self):
        p = self.f('SOLUTION_WORKFLOW.md')
        text = re.sub(r'## §0 Review brief\n.*?(?=## §1)', '## §0 The solution in one paragraph\n\nText.\n\n',
                      p.read_text(encoding='utf-8'), flags=re.S)
        p.write_text(text, encoding='utf-8')
        code, out = self.wf()
        self.assertEqual(code, 1)
        self.assertEqual(out.count('§0 Review brief has no'), 10)

    def test_codes_fail(self):
        for code_ in ('DD-1', 'X-13-4', 'PRD-7', 'CC-12', 'SOL-3-1', 'HF-2'):
            with self.subTest(code_):
                shutil.copy(FIX / 'SOLUTION_WORKFLOW.md', self.f('SOLUTION_WORKFLOW.md'))
                self.edit('SOLUTION_WORKFLOW.md', 'The partner opens it and sees', f'The partner ({code_}) opens it and sees')
                code, out = self.wf()
                self.assertEqual(code, 1)
                self.assertIn(f'uses the internal code "{code_}"', out)

    def test_code_in_image_path_is_not_a_code(self):
        self.edit('SOLUTION_WORKFLOW.md', '(storyboard/delay-details.png)', '(storyboard/S-2-DD-1.png)')
        self.assertEqual(self.wf()[0], 0)

    def test_jtbd_form(self):
        p = self.f('SOLUTION_WORKFLOW.md')
        text = p.read_text(encoding='utf-8')
        text = re.sub(r'(### 4\. Jobs to be done\n).*?(?=### 5)', r'\1\n- See the date.\n\n', text, flags=re.S)
        p.write_text(text, encoding='utf-8')
        code, out = self.wf()
        self.assertEqual(code, 1)
        self.assertIn('Jobs to be done has no line of the form', out)

    def test_brief_decision_not_ready(self):
        self.edit('SOLUTION_WORKFLOW.md', '*Why A:* the partner', '*Why B:* the partner')
        code, out = self.wf()
        self.assertEqual(code, 1)
        self.assertIn('§0 Decisions for you, question 1: "Why B:" but the suggested option is A', out)

    def test_brief_decision_without_objective_rows(self):
        # procedure owner, 2026-12-07: each Review 1 choice is compared on goal, customer effort, risk, team effort
        self.edit('SOLUTION_WORKFLOW.md', '| Risk | None recorded | None recorded |\n', '')
        code, out = self.wf()
        self.assertEqual(code, 1)
        self.assertIn('question 1: no "| Risk |" row comparing the options', out)

    def test_brief_decision_compact_rows_pass(self):
        p = self.f('SOLUTION_WORKFLOW.md')
        t = p.read_text(encoding='utf-8')
        t = re.sub(r'\n\| \| A \| B \|\n.*?\| Team effort \|[^\n]*\n', '\n', t, flags=re.S)
        t = t.replace('One step; the partner stays where they were.', 'One step; the partner stays where they were.\n   Goal: Not measured · Effort: one step · Risk: none recorded · Team: a panel')
        t = t.replace('More room for what happens next, one more step back.', 'More room for what happens next, one more step back.\n   Goal: Not measured · Effort: one more step back · Risk: none recorded · Team: a new screen')
        p.write_text(t, encoding='utf-8')
        code, out = self.wf()
        self.assertEqual(code, 0, out)

    def test_brief_decision_empty_row_cell(self):
        self.edit('SOLUTION_WORKFLOW.md', '| Team effort | A panel on the delay screen | A new screen |', '| Team effort | A panel on the delay screen |  |')
        code, out = self.wf()
        self.assertEqual(code, 1)
        self.assertIn('the "Team effort" row has an empty cell', out)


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

    def test_group_row_passes_and_carries_each_id(self):
        # T6-32: cases landing on one state are one row listing each id.
        self.edit('CORNER_CASES.md', '| CC-2 | K6 | HF-2 step 1 | no network |', '| CC-2, CC-7 | K6 | HF-2 step 1 | no network |')
        code, out = run('corners', self.f('SOLUTION_WORKFLOW.md'), self.f('CORNER_CASES.md'))
        self.assertEqual(code, 0, out)

    def test_group_row_as_range_fails(self):
        self.edit('CORNER_CASES.md', '| CC-2 | K6 | HF-2 step 1 | no network |', '| CC-2..7 | K6 | HF-2 step 1 | no network |')
        code, out = run('corners', self.f('SOLUTION_WORKFLOW.md'), self.f('CORNER_CASES.md'))
        self.assertEqual(code, 1)
        self.assertIn('not CC-<n> or a group', out)

    def test_pass_f_ids_must_reach_the_corner_file(self):
        # R-44: ids a pass-F lane minted (CC-162) are dropped at E0 unless checked.
        (self.tmp / 'pass-F').mkdir()
        (self.tmp / 'pass-F' / 'SLOT_KEY_MAP.md').write_text('| `a.b` | CC-2 and CC-162 |\n', encoding='utf-8')
        code, out = run('corners', self.f('SOLUTION_WORKFLOW.md'), self.f('CORNER_CASES.md'))
        self.assertEqual(code, 1, out)
        self.assertIn('CC-162 (named in pass-F SLOT_KEY_MAP.md) is not in CORNER_CASES.md', out)
        self.assertNotIn('CC-2 (named', out)
        other = self.tmp / 'elsewhere'
        other.mkdir()
        code, out = run('corners', self.f('SOLUTION_WORKFLOW.md'), self.f('CORNER_CASES.md'), '--pass-f', other)
        self.assertEqual(code, 0, out)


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

    def test_group_row_maps_each_case_id(self):
        # T6-32: a grouped corner row needs each of its ids in coverage; a grouped coverage row gives them.
        self.edit('CORNER_CASES.md', '| CC-2 | K6 | HF-2 step 1 | no network |', '| CC-2, CC-7 | K6 | HF-2 step 1 | no network |')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('no row for CC-7', out)
        self.edit('COVERAGE.md', '| CC-2 | SHOWN | cc2-offline |', '| CC-2, CC-7 | SHOWN | cc2-offline |')
        code, out = run(*self.args())
        self.assertEqual(code, 0, out)

    def test_group_row_with_must_gap_fails_pass(self):
        self.edit('COVERAGE.md', '| CC-1 | SHOWN | cc1-already | |\n| CC-2 | SHOWN | cc2-offline | |',
                  '| CC-1, CC-2 | NOT BUILT | — | |')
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


class TestStoryboard(Base):
    def args(self):
        return 'storyboard', self.f('SOLUTION_WORKFLOW.md'), self.f('storyboard.json')

    def test_pass(self):
        code, out = run(*self.args())
        self.assertEqual(code, 0, out)

    def test_missing_flow_fails(self):
        self.edit('SOLUTION_WORKFLOW.md', '### HF-2 · Ask for a callback', '### HF-3 · Ask for a callback')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('HF-3 is a happy flow of CSP', out)

    def test_stale_workflow_version_fails(self):
        self.edit('SOLUTION_WORKFLOW.md', 'Status: DRAFT v1.r0', 'Status: DRAFT v2.r0')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('SP-STALE', out)

    def test_recommendation_mismatch_fails(self):
        self.edit('storyboard.json', '"rec": "a"', '"rec": "b"')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('the storyboard recommends (b)', out)

    def test_shipped_screen_without_capture_fails(self):
        self.edit('storyboard.json', '"name": "delay details", "tag": "extends", "capture": "earnings",',
                  '"name": "delay details", "tag": "extends", "body": [{"type": "text", "text": "x"}],')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('S-2 extends a shipped screen', out)

    def test_unknown_screen_id_fails(self):
        self.edit('storyboard.json', '"s": ["S-1"]', '"s": ["S-9"]')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('cites S-9', out)


class TestReviewProto(Base):
    def args(self):
        return 'reviewproto', self.f('SOLUTION_WORKFLOW.md'), self.f('REVIEW1_PROTOTYPE.md')

    def test_pass(self):
        code, out = run(*self.args())
        self.assertEqual(code, 0, out)

    def test_missing_corner_case_fails(self):
        self.edit('REVIEW1_PROTOTYPE.md', '| CC-2 | No network', '| CC-9 | No network')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('CC-2 is in the workflow', out)
        self.assertIn('CC-9 is in the coverage table', out)

    def test_unreachable_row_fails(self):
        self.edit('REVIEW1_PROTOTYPE.md', 'Simulator: Network off, then tap "Call me back"', '—')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('CC-2: no way to reach it', out)

    def test_stale_workflow_and_selftest_fail(self):
        self.edit('SOLUTION_WORKFLOW.md', 'Status: DRAFT v1.r0', 'Status: DRAFT v2.r0')
        self.edit('REVIEW1_PROTOTYPE.md', 'Selftest: PASS', 'Selftest: FAIL')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('rebuild it', out)
        self.assertIn('does not say PASS', out)

    def test_surface_and_decision_missing_fail(self):
        self.edit('REVIEW1_PROTOTYPE.md', '| S-1, S-2 | push, app |', '| S-2 | push, app |')
        self.edit('REVIEW1_PROTOTYPE.md', 'Options played: DD-1 (a)', 'Options played: (a)')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('S-1 (a §5 screen or surface)', out)
        self.assertIn('DD-1 is open', out)

    def test_decision_without_switch_fails(self):
        self.edit('REVIEW1_PROTOTYPE.md', 'Switches: DD-1 (A suggested / B)', 'Switches: none')
        code, out = run(*self.args())
        self.assertEqual(code, 1)
        self.assertIn('DD-1 is open in the workflow, and the prototype has no switch', out)


class TestStoryboardBuild(Base):
    def build(self, *extra):
        import importlib.util
        kit = Path(__file__).resolve().parents[1] / 'skills' / 'solution-storyboard' / 'kit' / 'build_storyboard.py'
        spec = importlib.util.spec_from_file_location('build_storyboard', kit)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = mod.main([str(self.f('storyboard.json')), '--no-shrink', *extra])
        return code, out.getvalue()

    def test_builds_one_file_page_and_listing(self):
        code, out = self.build()
        self.assertEqual(code, 0, out)
        page = self.f('STORYBOARD.html').read_text(encoding='utf-8')
        self.assertTrue(page.startswith('<title>Payout delay (example) Storyboard</title>'))
        self.assertNotIn('{{', page.split('id="sb-data"')[0])
        self.assertIn('data:image/png;base64,', page)
        listing = self.f('STORYBOARD.md').read_text(encoding='utf-8')
        self.assertIn('Status: DRAFT v1', listing)
        self.assertIn('hf2-sheet', listing)

    def test_unknown_part_fails_and_writes_nothing(self):
        self.edit('storyboard.json', '{"type": "title", "text": "हम आपको कॉल करेंगे"}', '{"type": "carousel", "text": "x"}')
        code, out = self.build()
        self.assertEqual(code, 1)
        self.assertIn('unknown part type "carousel"', out)
        self.assertFalse(self.f('STORYBOARD.html').exists())

    def test_tap_on_missing_key_fails(self):
        self.edit('storyboard.json', '"tap": "open"', '"tap": "nowhere"')
        code, out = self.build()
        self.assertEqual(code, 1)
        self.assertIn('no part with that key', out)

    def test_locked_needs_picks(self):
        self.edit('storyboard.json', '"status": "DRAFT v1"', '"status": "LOCKED v1 by Example Builder, 2027-01-02 12:00"')
        code, out = self.build()
        self.assertEqual(code, 1)
        self.assertIn('"picks" has no option for DD-1', out)

    def _bottom_when_b(self, lock):
        d = json.loads(self.f('storyboard.json').read_text(encoding='utf-8'))
        d['screens']['confirm-screen']['bottom'].append({'kind': 'secondary', 'text': 'केवल बी में', 'when': {'DD-1': 'b'}})
        if lock:
            d['status'], d['picks'] = 'LOCKED v1 by Example Builder, 2027-01-02 12:00', {'DD-1': 'a'}
        self.f('storyboard.json').write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')

    def test_draft_listing_prints_each_parts_condition(self):
        self._bottom_when_b(lock=False)
        code, out = self.build()
        self.assertEqual(code, 0, out)
        listing = self.f('STORYBOARD.md').read_text(encoding='utf-8')
        self.assertIn('केवल बी में (only when DD-1 b)', listing)
        self.assertIn('hf2-screen', listing)

    def test_locked_listing_keeps_only_the_picked_option(self):
        # T6-16: after the lock, a part drawn only for the unpicked option is not listed.
        self._bottom_when_b(lock=True)
        code, out = self.build()
        self.assertEqual(code, 0, out)
        listing = self.f('STORYBOARD.md').read_text(encoding='utf-8')
        self.assertIn('Listed under the locked picks only', listing)
        self.assertNotIn('केवल बी में', listing)
        self.assertIn('hf2-sheet', listing)
        self.assertNotIn('hf2-screen', listing)


class TestFirstIdeaBuild(Base):
    def fi(self, *extra):
        import importlib.util
        kit = Path(__file__).resolve().parents[1] / 'skills' / 'solution-storyboard' / 'kit' / 'build_storyboard.py'
        spec = importlib.util.spec_from_file_location('build_storyboard', kit)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = mod.main([str(self.f('first_idea.json')), *extra])
        return code, out.getvalue()

    def test_builds_first_idea_page_and_listing(self):
        code, out = self.fi()
        self.assertEqual(code, 0, out)
        page = self.f('FIRST_IDEA.html').read_text(encoding='utf-8')
        self.assertTrue(page.startswith('<title>Payout delay (example) · First idea</title>'))
        listing = self.f('FIRST_IDEA.md').read_text(encoding='utf-8')
        self.assertIn('Status: FIRST IDEA v1', listing)
        self.assertIn('| 8 | After asking: who calls, and when | Not known yet | PRD-SILENT | — | PRD-2 |', listing)
        self.assertFalse(self.f('STORYBOARD.html').exists())

    def test_trace_rows_all_in_cases(self):
        code, out = self.fi('--trace', str(self.f('PRD_TRACE.md')))
        self.assertEqual(code, 0, out)
        self.edit('first_idea.json', '"prd": ["T-1"], "flow": "HF-1"}', '"prd": [], "q": "PRD-1"}')
        code, out = self.fi('--trace', str(self.f('PRD_TRACE.md')))
        self.assertEqual(code, 1)
        self.assertIn('trace row T-1 is app-facing', out)

    def test_listing_opens_in_plain_words(self):
        code, out = self.fi()
        self.assertEqual(code, 0, out)
        md = self.f('FIRST_IDEA.md').read_text(encoding='utf-8').splitlines()
        self.assertTrue(md[1].startswith('> **In plain words**'))

    def test_first_idea_refuses_captures(self):
        self.edit('first_idea.json', '"images": {}', '"images": {"earnings": "baseline-earnings.png"}')
        code, out = self.fi()
        self.assertEqual(code, 1)
        self.assertIn('"images" must be empty', out)

    def test_case_must_point_somewhere(self):
        self.edit('first_idea.json', '"prd": ["T3", "T1"], "flow": "UC-3"}', '"prd": ["T3", "T1"]}')
        code, out = self.fi()
        self.assertEqual(code, 1)
        self.assertIn('points at nothing', out)
        self.assertIn('UC-3: no case points at it', out)

    def test_silent_case_needs_a_question(self):
        self.edit('first_idea.json', '"prd": [], "q": "PRD-2"}', '"prd": [], "flow": "HF-2"}')
        code, out = self.fi()
        self.assertEqual(code, 1)
        self.assertIn('the PRD is silent on it', out)

    def test_step_cites_prd(self):
        self.edit('first_idea.json', '"id": "uc3-paid", "screen": "paid", "prd": ["T3"],', '"id": "uc3-paid", "screen": "paid",')
        code, out = self.fi()
        self.assertEqual(code, 1)
        self.assertIn('"prd" lists the PRD_TRACE ids', out)


class TestPlainBlock(unittest.TestCase):
    """talking-to-people.md §4b: the plain-words block under a file's title is a view; amends never counts it."""
    def test_plain_block_is_not_content(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location('s2dcheck', Path(__file__).resolve().parent / 's2dcheck.py')
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        a = mod._content_lines('# Journey map\n> **In plain words** · old\n> - one\n\nStatus: v1\n> a quote that is content\n| x |')
        b = mod._content_lines('# Journey map\n> **In plain words** · new and longer\n\nStatus: v1\n> a quote that is content\n| x |')
        self.assertEqual(a, b)
        self.assertIn('> a quote that is content', a)

    def test_plain_command(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / 'handoff').mkdir()
            (tmp / 'handoff' / 'handoff.md').write_text('# Handoff\nTechnical only.\n')
            (tmp / 'SOLUTION_PACKAGE.md').write_text('# Package\n')
            (tmp / 'PRD_TRACE.md').write_text('# PRD Trace\n> **In plain words** · Everything the PRD asks for.\n> - **What you need to do:** nothing.\n\nStatus: v1\n')
            code, out = run('plain', tmp)
            self.assertEqual(code, 0, out)
            (tmp / 'VS_DRAFT.md').write_text('DRAFT — NOT LOCKED\n\n# Visual spec\n\n> **In plain words** · How each screen is built.\n')
            code, out = run('plain', tmp)
            self.assertEqual(code, 0, out)
            (tmp / 'CORNER_CASES.md').write_text('# Corner cases\nStatus: v1\n')
            (tmp / 'JOURNEY_MAP.md').write_text('# Journey\n> **In plain words** · The order of screens in HF-2.\n')
            code, out = run('plain', tmp)
            self.assertEqual(code, 1)
            self.assertIn('CORNER_CASES.md: does not open', out)
            self.assertIn('uses the code "HF-2"', out)
            for kept in ('CORNER_CASES.20261202-2143.md', 'X.20261202-2143.v4r0-draft.md'):
                (tmp / kept).write_text('# Old\nno plain block\n')
            code, out = run('plain', tmp)
            self.assertNotIn('20261202-2143', out)
        finally:
            shutil.rmtree(tmp)


class TestScore(Base):
    def test_score_reads_the_gate_log(self):
        out_file = self.tmp / 'RUN_SCORE.md'
        code, out = run('score', self.f('MISSION_NOTEBOOK.md'), '--out', out_file)
        self.assertEqual(code, 0, out)
        md = out_file.read_text(encoding='utf-8')
        self.assertIn('| Review 1 passed | 2.0 h |', md)
        self.assertIn('| Review 3 passed | 9.5 h |', md)
        self.assertIn('| … answered with the suggestion | 1 (50%) |', md)
        self.assertIn('| Settled under a delegation, not asked | 1 |', md)
        self.assertIn('| Critic rounds (pushbacks) | 2 (1) |', md)
        self.assertIn('the sign-off message was too long', md)
        self.assertIn('| Speculative starts / kept / thrown away | 1 / 1 / 0 |', md)
        self.assertIn('| example-payout-delay | 2027-01-02 | v1.6 | 2.0 h | 6.0 h | 9.5 h | 2 | 50% | 2 | 1 | 0 | 1 |', md)

    def test_score_flags_clock_problems(self):
        self.edit('MISSION_NOTEBOOK.md', '- 2027-01-02 19:30 · SOLUTION ACCEPTED', '- 2027-01-02 09:30 · SOLUTION ACCEPTED')
        out_file = self.tmp / 'RUN_SCORE.md'
        code, out = run('score', self.f('MISSION_NOTEBOOK.md'), '--out', out_file)
        md = out_file.read_text(encoding='utf-8')
        self.assertIn('2027-01-02 09:30 comes after 16:00', md)
        self.assertIn('time stamp problem', md)

    def test_score_counts_locked_rows_changed_after_the_last_gate(self):
        # T6-51: a ruling after Review 3 that changes a locked row is listed for the lock authority and counted.
        self.edit('MISSION_NOTEBOOK.md', '- 2027-01-02 19:30 · SOLUTION ACCEPTED',
                  '- 2027-01-02 19:30 · LOCKED ROW CHANGED VS row 4 — Critical → Warning — by RULING 19:25 after Gate E\n'
                  '- 2027-01-02 19:30 · SOLUTION ACCEPTED')
        out_file = self.tmp / 'RUN_SCORE.md'
        run('score', self.f('MISSION_NOTEBOOK.md'), '--out', out_file)
        self.assertIn('| Locked rows changed after the last gate | 1 |', out_file.read_text(encoding='utf-8'))

    def test_score_needs_a_gate_log(self):
        (self.tmp / 'empty.md').write_text('# Mission Notebook — x\n')
        code, out = run('score', self.tmp / 'empty.md')
        self.assertEqual(code, 1)

    def test_procedure_version_from_version_file(self):
        # T6-1: the folder is not always a git repo; a VERSION file names the procedure.
        self.assertIsNone(s2dcheck.procedure_version([self.tmp]))
        (self.tmp / 'VERSION').write_text('v2.0 1275ffa\n', encoding='utf-8')
        self.assertEqual(s2dcheck.procedure_version([self.tmp]), 'v2.0 1275ffa')
        text = self.f('MISSION_NOTEBOOK.md').read_text(encoding='utf-8')
        text = re.sub(r'^Procedure:.*\n', '', text, flags=re.M)
        old = s2dcheck.procedure_version
        s2dcheck.procedure_version = lambda: 'v2.0'
        try:
            self.assertEqual(s2dcheck.score(text)['procedure'], 'v2.0')
        finally:
            s2dcheck.procedure_version = old


class TestDelegated(unittest.TestCase):
    """The Gate E count of items settled without asking comes from the gate log, not memory."""

    NB = ('# Mission Notebook — x\n\n## §5 Gate log (append-only)\n\n'
          '- 2027-01-02 12:05 · DELEGATION by B, 2027-01-02 12:05 — "pick the small ones" — covers the routine items\n'
          '- 2027-01-02 13:00 · RULING J-3 (a) — under DELEGATION 2027-01-02 12:05 — recommended by journey: "keep the order"\n'
          '- 2027-01-02 13:30 · RULING DD-1 (a) by B, 13:29 — "yes" — as suggested\n'
          '- 2027-01-02 14:00 · RULING CM-ROUTE (home, no route) — under DELEGATION 2027-01-02 12:05 — as the lane recommends\n'
          '- 2027-01-02 14:00 · RULING SA-KEYS, -YEAR (keep) — under DELEGATION 2027-01-02 12:05 — as the lane recommends\n'
          '- 2027-01-02 14:10 · RULING E8-1 (accept) — under DELEGATION 2027-01-02 12:05 — as the lane recommends\n'
          '- 2027-01-02 14:20 · CORRECTION — the 14:10 RULING E8-1 line is withdrawn: not in scope; CM-ROUTE goes to the builder too\n'
          '\n## §6 Flag ledger\n- 2027-01-02 15:00 · RULING X-9 (a) — under DELEGATION 2027-01-02 12:05 — outside §5\n')

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.nb = self.tmp / 'MISSION_NOTEBOOK.md'
        self.nb.write_text(self.NB, encoding='utf-8')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_counts_delegated_lines(self):
        code, out = run('delegated', self.nb)
        self.assertEqual(code, 0, out)
        self.assertIn('2027-01-02 13:00 · J-3 (a)', out)
        self.assertNotIn('DD-1', out)
        self.assertIn('X-9', out)  # a ruling line outside §5 still counts, with a note to move it
        self.assertIn('1 gate-log line(s) sit outside', out)
        self.assertIn('CM-ROUTE (home, no route)  [named by CORRECTION 2027-01-02 14:20', out)
        self.assertIn('withdrawn, not counted: 2027-01-02 14:10 · E8-1', out)
        self.assertIn('delegated: 4 since the start', out)

    def test_ruling_outside_the_scope_is_warned(self):
        # T6-41: a delegation for F1–F5 and E1–E5 does not cover the build's or an on-demand lane's items.
        nb = self.NB.replace('covers the routine items', 'covers the routine items of F1–F5 and E1–E5')
        nb = nb.replace('\n## §6', '- 2027-01-02 14:30 · RULING MS-STOPLINE (accept) — under DELEGATION 2027-01-02 12:05 — '
                        'recommended by customer-measurement-agent: "accept"\n'
                        '- 2027-01-02 14:31 · RULING E8-INSET (keep) — under DELEGATION 2027-01-02 12:05 — '
                        'recommended by customer-ui-builder: "keep"\n\n## §6')
        self.nb.write_text(nb, encoding='utf-8')
        code, out = run('delegated', self.nb)
        self.assertEqual(code, 0, out)
        self.assertIn("WARN outside the DELEGATION's scope: 2027-01-02 14:30 · MS-STOPLINE (accept) (measurement, a lane run on demand", out)
        self.assertIn('E8-INSET (keep) (ui-builder, E8', out)
        self.assertNotIn('J-3 (a) (journey', out)
        self.nb.write_text(nb.replace('of F1–F5 and E1–E5', 'of every lane in passes F and E (design and build)'),
                           encoding='utf-8')
        self.assertNotIn('WARN', run('delegated', self.nb)[1])

    def test_loose_delegation_line_is_flagged(self):
        self.nb.write_text(self.NB + '- 2027-01-02 16:00 · DONE payment lane — kept-days line settled under DELEGATION 12:05\n', encoding='utf-8')
        code, out = run('delegated', self.nb)
        self.assertEqual(code, 1)
        self.assertIn('NOT A RULING LINE', out)

    def test_since(self):
        code, out = run('delegated', self.nb, '--since', '2027-01-02 14:00')
        self.assertEqual(code, 0, out)
        self.assertNotIn('J-3', out)
        self.assertIn('delegated: 3 since 2027-01-02 14:00', out)

    def test_bad_input(self):
        self.assertEqual(run('delegated', self.nb, '--since', 'yesterday')[0], 1)
        (self.tmp / 'empty.md').write_text('# x\n')
        self.assertEqual(run('delegated', self.tmp / 'empty.md')[0], 1)

    def test_times_n_counts_items(self):
        # R-30: one line per flag class may carry ×n; marks inside parentheses are prose, not counts.
        self.nb.write_text(self.NB.replace('\n## §6', '- 2027-01-02 14:40 · RULING J-ADDS-PATH-STATE ×12 (25 steps ×3) — '
                                           'under DELEGATION 2027-01-02 12:05 — recommended by journey: "add"\n'
                                           '- 2027-01-02 14:41 · RULING J-NO-SCHEMA, J-COLLIDES ×2 — under DELEGATION 2027-01-02 12:05 — as recommended\n\n## §6'),
                           encoding='utf-8')
        code, out = run('delegated', self.nb)
        self.assertEqual(code, 0, out)
        self.assertIn('delegated: 18 since the start', out)
        self.assertEqual(s2dcheck.ruling_items('X-1 (each (a) ×4)'), 1)


class TestBudget(unittest.TestCase):
    def test_real_map_passes(self):
        code, out = run('budget')
        self.assertEqual(code, 0, out)
        self.assertIn('operator:', out)

    def test_over_budget_and_missing_file_fail(self):
        import json
        m = json.loads((s2dcheck.FOLDER / '01-solution-to-design-agent' / 'READING_MAP.json').read_text(encoding='utf-8'))
        m['operator']['budget_kb'] = 1
        m['lanes']['prd-reader-agent']['start'].append('01-solution-to-design-agent/nope.md')
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / 'map.json').write_text(json.dumps(m))
            code, out = run('budget', '--map', tmp / 'map.json')
            self.assertEqual(code, 1)
            self.assertIn('over its budget of 1 KB', out)
            self.assertIn('nope.md does not exist', out)
        finally:
            shutil.rmtree(tmp)


class TestPaths(unittest.TestCase):
    def test_folder_paths_resolve(self):
        code, out = run('paths')
        self.assertEqual(code, 0, out)


class TestContext(unittest.TestCase):
    """Override 9: the customer lanes read context/, so every org-context path they cite must exist there."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / 'builder' / 'agents').mkdir(parents=True)
        (self.tmp / 'context' / '00-global-context').mkdir(parents=True)
        (self.tmp / 'context' / '00-global-context' / 'Terms.md').write_text('terms', encoding='utf-8')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def lane(self, text):
        (self.tmp / 'builder' / 'agents' / 'lane.md').write_text(text, encoding='utf-8')
        return run('context', '--builder', self.tmp / 'builder', '--context', self.tmp / 'context')

    def test_folder_passes(self):
        code, out = run('context')
        self.assertEqual(code, 0, out)

    def test_cited_path_present_passes(self):
        code, out = self.lane('Read `00-shared/rulebook/org-context/00-global-context/Terms.md`. See also org-context/SNAPSHOT.md.')
        self.assertEqual(code, 0, out)

    def test_cited_path_missing_fails(self):
        code, out = self.lane('Read `00-shared/rulebook/org-context/02-os-context/Old_OS_Draft.md`.')
        self.assertEqual(code, 1, out)
        self.assertIn('Old_OS_Draft.md', out)

    def test_glob_without_match_fails(self):
        code, out = self.lane('Read `org-context/00-global-context/*no-such*.md`.')
        self.assertEqual(code, 1, out)

    def test_glob_with_match_passes(self):
        code, out = self.lane('Read `org-context/00-global-context/Te*.md`.')
        self.assertEqual(code, 0, out)

    def test_row_paths_resolve_against_the_cited_folder(self):
        (self.tmp / 'context' / '00-global-context' / 'steps').mkdir()
        (self.tmp / 'context' / '00-global-context' / 'steps' / '01-start.md').write_text('x', encoding='utf-8')
        code, out = self.lane('| `org-context/00-global-context/` | what | `Terms.md`; `steps/01`, `02` |')
        self.assertEqual(code, 1, out)
        self.assertIn('steps/02', out)
        self.assertNotIn('steps/01:', out)

    def test_snapshot_folder_itself_is_not_a_lane(self):
        snap = self.tmp / 'builder' / '00-shared' / 'rulebook' / 'org-context'
        snap.mkdir(parents=True)
        (snap / 'SNAPSHOT.md').write_text('org-context/only-in-the-snapshot.md', encoding='utf-8')
        code, out = self.lane('No citations here.')
        self.assertEqual(code, 0, out)


class TestAmends(unittest.TestCase):
    """Procedure §8: every pass-F line that pass E no longer holds is listed, flagged or not."""

    ROWS = '# Journey Map v1\n\n## 2 Screens\n| Screen | Flow |\n|---|---|\n| S-1 Home | HF-1 |\n| S-2 Details | HF-1 |\n'

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / 'csp' / 'pass-F').mkdir(parents=True)
        (self.tmp / 'csp' / 'pass-F' / 'JOURNEY_MAP.md').write_text(self.ROWS, encoding='utf-8')
        (self.tmp / 'csp' / 'pass-F' / 'OUTPUT.md').write_text('# Output\nkey = old\n', encoding='utf-8')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def current(self, text):
        (self.tmp / 'csp' / 'JOURNEY_MAP.md').write_text(text, encoding='utf-8')
        return run('amends', self.tmp / 'csp' / 'pass-F', self.tmp / 'csp')

    def test_only_additions_pass(self):
        code, out = self.current(self.ROWS.replace('# Journey Map v1', '# Journey Map v2') + '| S-3 Error | CC-1 |\n')
        self.assertEqual(code, 0, out)
        self.assertIn('nothing to raise', out)

    def test_changed_row_is_listed(self):
        code, out = self.current(self.ROWS.replace('| S-2 Details | HF-1 |', '| S-2 Details (moved) | HF-1 |'))
        self.assertEqual(code, 1, out)
        self.assertIn('~ S-2: Screen: "S-2 Details" → "S-2 Details (moved)"', out)
        self.assertIn('amends: 1 changed rows, 0 removed', out)

    def test_removed_file_is_listed(self):
        code, out = run('amends', self.tmp / 'csp' / 'pass-F', self.tmp / 'csp')
        self.assertEqual(code, 1, out)
        self.assertIn('REMOVED', out)

    def test_amendment_files_named_for_reading(self):
        (self.tmp / 'csp' / 'SC_Amendment_1_DRAFT.md').write_text('# SC amendment\n', encoding='utf-8')
        code, out = self.current(self.ROWS)
        self.assertEqual(code, 0, out)
        self.assertIn('read by hand: SC_Amendment_1_DRAFT.md', out)
        self.assertIn('OUTPUT.md not compared', out)

    def test_kept_amendment_copies_not_named(self):
        for name in ('SC_Amendment_3_DRAFT.md', 'SC_Amendment_3_DRAFT.20261202-2143.md',
                     'VS_Amendment_3.20261202-2143.v4r0-draft.md'):
            (self.tmp / 'csp' / name).write_text('# amendment\n', encoding='utf-8')
        code, out = self.current(self.ROWS)
        self.assertIn('read by hand: SC_Amendment_3_DRAFT.md ', out)
        self.assertNotIn('20261202-2143', out)



class TestAmendsById(unittest.TestCase):
    """Table rows are matched by (table header, id), not by line: a whole-file rewrite is not a pile of amendments."""

    F = ('LOCKED v2 by X, 2026-12-02 19:09\n\n# Slot to Key Map v1\n\n> **In plain words** · old view\n\n'
         'Scope: the happy flows.\n\n## Keys\n'
         '| slot-id | Key | Meaning | Notes |\n|---|---|---|---|\n'
         '| `pause-screen.title` | pause.title | screen title | from HF-1 |\n'
         '| `return-offer.support` | pause.return_offer.support | help line | shipped |\n'
         '| HF-1 | pause.flow | the flow | — |\n')

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / 'pass-F').mkdir()
        (self.tmp / 'pass-F' / 'SLOT_KEY_MAP.md').write_text(self.F, encoding='utf-8')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def current(self, text):
        (self.tmp / 'SLOT_KEY_MAP.md').write_text(text, encoding='utf-8')
        return run('amends', self.tmp / 'pass-F', self.tmp)

    def rows(self):
        return self.F.split('|---|---|---|---|\n')

    def test_number_dropped_beside_a_token_is_notes_only(self):
        # T6-46: "`motion.page` 300 ms" → "`motion.page`" is a wording repair, not an -AMENDS-F row.
        self.assertTrue(s2dcheck._drops_number('`motion.page` 300 ms, `ease.standard`', '`motion.page`, `ease.standard`'))
        self.assertTrue(s2dcheck._drops_number('gap (16 dp) `space.md`', 'gap `space.md`'))
        self.assertFalse(s2dcheck._drops_number('`motion.page` 300 ms', '`motion.surface`'))
        self.assertFalse(s2dcheck._drops_number('`motion.page` 300 ms', '`motion.page` 200 ms'))
        self.assertFalse(s2dcheck._drops_number('wait 300 ms then fade', 'wait then fade'))
        (self.tmp / 'pass-F' / 'SLOT_KEY_MAP.md').write_text(
            self.F.replace('| pause.title | screen title |', '| pause.title 300 ms | screen title |'), encoding='utf-8')
        code, out = self.current(self.F)
        self.assertEqual(code, 0, out)
        self.assertIn('1 notes-only', out)

    def test_reorder_only(self):
        head, body = self.rows()
        lines = body.splitlines(keepends=True)
        code, out = self.current(head + '|---|---|---|---|\n' + ''.join(reversed(lines)))
        self.assertEqual(code, 0, out)
        self.assertIn('amends: 0 changed rows, 0 removed, 0 added (not amendments), 0 notes-only', out)

    def test_inserted_rows_are_added_only(self):
        text = self.F.replace('| HF-1 |', '| `paused.pinned.cta` | pause.cta | button | new |\n| HF-1 |')
        text += '| CC-12 | pause.corner | corner | new |\n'
        code, out = self.current(text)
        self.assertEqual(code, 0, out)
        self.assertIn('0 changed rows, 0 removed, 2 added (not amendments)', out)

    def test_one_cell_changed_names_column(self):
        code, out = self.current(self.F.replace('| help line |', '| help line, now a link |'))
        self.assertEqual(code, 1, out)
        self.assertIn('amends: 1 changed rows, 0 removed', out)
        self.assertIn('~ return-offer.support: Meaning: "help line" → "help line, now a link"', out)

    def test_row_removed(self):
        code, out = self.current(self.F.replace('| HF-1 | pause.flow | the flow | — |\n', ''))
        self.assertEqual(code, 1, out)
        self.assertIn('0 changed rows, 1 removed', out)
        self.assertIn('REMOVED HF-1', out)

    def test_notes_only_not_counted(self):
        code, out = self.current(self.F.replace('| shipped |', '| shipped, see code truth §2 |'))
        self.assertEqual(code, 0, out)
        self.assertIn('0 changed rows, 0 removed, 0 added (not amendments), 1 notes-only', out)
        self.assertIn('notes only return-offer.support: Notes', out)

    def test_whitespace_reflow_and_new_view(self):
        text = self.F.replace('LOCKED v2 by X, 2026-12-02 19:09\n\n', '').replace('old view', 'a new, longer view')
        text = text.replace('| HF-1 | pause.flow | the flow | — |', '|HF-1|   pause.flow |the   flow| — |')
        text = text.replace('|---|---|---|---|', '| :--- | --- | --- | --- |').replace('Scope: the', 'Scope:   the')
        code, out = self.current(text)
        self.assertEqual(code, 0, out)
        self.assertIn('amends: 0 changed rows, 0 removed, 0 added (not amendments), 0 notes-only', out)
        self.assertIn('nothing to raise', out)

    def test_repeated_ids_narrowed_by_heading(self):
        f = ('# Hierarchy\n\n## Screen A\n| # | Item |\n|---|---|\n| 1 | title |\n| 2 | body |\n\n'
             '## Screen B\n| # | Item |\n|---|---|\n| 1 | header |\n')
        (self.tmp / 'pass-F' / 'SLOT_KEY_MAP.md').write_text(f, encoding='utf-8')
        cur = f.replace('## Screen B\n| # | Item |\n|---|---|\n| 1 | header |\n', '')
        cur = '# Hierarchy\n\n## Screen B\n| # | Item |\n|---|---|\n| 1 | header, bold |\n\n' + cur.split('\n\n', 1)[1]
        code, out = self.current(cur)
        self.assertEqual(code, 1, out)
        self.assertIn('1 changed rows, 0 removed', out)
        self.assertIn('~ 1: Item: "header" → "header, bold"', out)


    def test_na_pass_e_closed_is_not_an_amendment(self):
        text = self.F.replace('| HF-1 | pause.flow | the flow | — |', '| HF-1 | pause.flow | the flow, CC-3 | E18 |')
        f = self.F.replace('| the flow |', '| the flow, N/A — pass E |')
        (self.tmp / 'pass-F' / 'SLOT_KEY_MAP.md').write_text(f, encoding='utf-8')
        code, out = self.current(text)
        self.assertEqual(code, 0, out)
        self.assertIn('1 N/A closed', out)
        self.assertIn('N/A closed HF-1: Meaning, Notes', out)

    def test_na_pass_e_still_open_fails(self):
        # R-52: a pass-F "N/A, pass E" mark that pass E never closed fails at E5, whatever the priority.
        f = self.F.replace('| the flow |', '| the flow, N/A, pass E |')
        (self.tmp / 'pass-F' / 'SLOT_KEY_MAP.md').write_text(f, encoding='utf-8')
        code, out = self.current(f)
        self.assertEqual(code, 1, out)
        self.assertIn('STILL OPEN SLOT_KEY_MAP.md HF-1: Meaning: "the flow, N/A, pass E"', out)
        self.assertIn('1 "N/A — pass E" marks still open', out)

    def test_repeated_id_with_renamed_section(self):
        f = ('# Spec\n\n## Default\n| slot-id | component | tokens |\n|---|---|---|\n| a.cta | cta | brand |\n\n'
             '## Loading\n| slot-id | component | tokens |\n|---|---|---|\n| a.cta | spinner | brand |\n')
        (self.tmp / 'pass-F' / 'SLOT_KEY_MAP.md').write_text(f, encoding='utf-8')
        code, out = self.current(f.replace('## Default', '## 3a Default state').replace('## Loading', '## 3b Waits')
                                 .replace('| spinner | brand |', '| spinner | inverse |'))
        self.assertEqual(code, 1, out)
        self.assertIn('amends: 1 changed rows, 0 removed, 0 added', out)
        self.assertIn('~ a.cta: tokens: "brand" → "inverse"', out)

class TestBaseline(unittest.TestCase):
    """Override 16: captures are screenshots copied unchanged from the app's screenshot repo."""
    PNG = b'\x89PNG\r\n\x1a\n' + b'stand-in screenshot bytes'
    TAIL = 'step-016-tapOnElement-(i)^Continue.png'

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.app = self.tmp / 'run' / 'csp'
        (self.app / 'baseline').mkdir(parents=True)
        self.clone = self.tmp / 'csp-app-screenshots'
        for folder, name, data in [('home__home_earnings_card', self.TAIL, self.PNG),
                                   ('home__home_earnings_card', 'final.png', self.PNG + b'2'),
                                   ('Booking cancel and rebook', 'step-020-tapOnPointV2-20%,30%.png', self.PNG + b'3')]:
            (self.clone / folder).mkdir(parents=True, exist_ok=True)
            (self.clone / folder / name).write_bytes(data)
        for name, data in [('home-1.png', self.PNG), ('home-2.png', self.PNG + b'2'), ('book-1.png', self.PNG + b'3')]:
            (self.app / 'baseline' / name).write_bytes(data)
        self.text = (
            '# Shipped Baseline — payout-delay @ 1f4e642c9a01\n\n'
            '- **Captures:** `wiom-tech/csp-app-screenshots` @ `fc19ea0`, Maestro runs of 24 Nov, 606×1280 PNG.\n\n'
            '## Screen index\n| S1 | home | CODE ONLY not used here |\n\n'
            '## S1 home — `HomeScreen`, home/HomeScreen.kt:40\n'
            '| # | section | composable | title key | shows when | contents |\n'
            'Captures:\n'
            f'- `baseline/home-1.png` ← `home__home_earnings_card/{self.TAIL}` (settled).\n'
            '- `baseline/home-2.png` ← `…/final.png`.\n'
            'Freshness: FRESH.\n\n'
            '## S2 booking — `BookingScreen`, booking/Booking.kt:9\n'
            'Capture: `baseline/book-1.png` ← `Booking cancel and rebook/step-020-tapOnPointV2-20%,30%.png`.\n\n'
            '## S3 drawer — `DrawerSheet`, home/Drawer.kt:12\n'
            '**CODE ONLY, CD-NO-CAPTURE.** Searched home__home_drawer_rows, home__home_drawer_navigation.\n\n'
            '## Open flags\n- none\n')
        self.write(self.text)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, text):
        (self.app / 'SHIPPED_BASELINE.md').write_text(text, encoding='utf-8')

    def check(self, screens=True):
        args = ['baseline', self.app / 'SHIPPED_BASELINE.md']
        return run(*(args + (['--screens', self.clone] if screens else [])))

    def test_copied_captures_pass(self):
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn('3 captures compared byte for byte', out)
        self.assertIn('screen sections 3', out)   # the index and the flags are not screens

    def test_changed_bytes_fail(self):
        (self.app / 'baseline' / 'home-1.png').write_bytes(self.PNG + b'cropped')
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn('not a byte-identical copy', out)

    def test_repeated_folder_resolves(self):
        (self.app / 'baseline' / 'home-2.png').write_bytes(b'other')
        code, out = self.check()
        self.assertIn('home-2.png is not a byte-identical copy of home__home_earnings_card/final.png', out)

    def test_capture_without_source_fails(self):
        self.write(self.text.replace('- `baseline/home-1.png` ← `home__home_earnings_card/' + self.TAIL + '`', '- `baseline/home-1.png` from a mock build'))
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn('home-1.png names no source', out)

    def test_header_without_source_fails(self):
        self.write(self.text.replace('- **Captures:** `wiom-tech/csp-app-screenshots` @ `fc19ea0`', '- **Captures:** from the app'))
        code, out = self.check(screens=False)
        self.assertEqual(code, 1)
        self.assertIn('names no screenshot source', out)

    def test_two_captures_on_one_line(self):
        self.write(self.text.replace('Capture: `baseline/book-1.png`',
                                     f'Captures: `baseline/home-1.png` ← `home__home_earnings_card/{self.TAIL}`, `baseline/book-1.png`'))
        code, out = self.check()
        self.assertEqual(code, 0, out)

    def test_source_missing_from_clone_fails(self):
        self.write(self.text.replace(self.TAIL, 'step-099-runFlow.png'))
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn('which is not in', out)

    def test_cited_capture_missing_fails(self):
        (self.app / 'baseline' / 'home-1.png').unlink()
        code, out = self.check(screens=False)
        self.assertEqual(code, 1)
        self.assertIn('is cited and not in', out)

    def test_code_only_needs_flag(self):
        self.write(self.text.replace('**CODE ONLY, CD-NO-CAPTURE.**', '**CODE ONLY.**'))
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn('CODE ONLY without CD-NO-CAPTURE', out)

    def test_section_with_neither_fails(self):
        self.write(self.text + '\n## S4 sheet — `PickupSheet`, pickup/Sheet.kt:8\n| # | section |\n')
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn('S4 sheet: no capture', out)

    def test_stale_capture_needs_commit_and_flag(self):
        self.write(self.text.replace('Freshness: FRESH.', 'Freshness: MAY DIFFER FROM BASE — the card moved'))
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn('names no commit', out)
        self.assertIn('without CD-STALE', out)
        self.write(self.text.replace('Freshness: FRESH.', 'Freshness: MAY DIFFER FROM BASE 3c9e1d2 (2026-11-27), CD-STALE'))
        code, out = self.check()
        self.assertEqual(code, 0, out)

    def test_superseded_section_not_compared(self):
        self.write(self.text.replace('## S1 home — ', '## S1 home (superseded 2026-12-02 10:00) — '))
        (self.app / 'baseline' / 'home-1.png').write_bytes(self.PNG + b'older')
        code, out = self.check()
        self.assertEqual(code, 0, out)

    def test_compares_at_the_recorded_commit(self):
        import subprocess
        g = ['git', '-C', str(self.clone), '-c', 'user.name=t', '-c', 'user.email=t@t']
        if subprocess.run(['git', '--version'], capture_output=True).returncode:
            self.skipTest('no git')
        subprocess.run(g[:3] + ['init', '-q'], check=True)
        subprocess.run(g + ['add', '-A'], check=True)
        subprocess.run(g + ['commit', '-qm', 'runs'], check=True)
        sha = subprocess.run(g[:3] + ['rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
        (self.clone / 'home__home_earnings_card' / self.TAIL).write_bytes(b'changed after the run')
        self.write(self.text.replace('`fc19ea0`', f'`{sha}`'))
        code, out = self.check()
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


class TestCompare(unittest.TestCase):
    def test_compare_same_run_has_zero_change(self):
        import s2dcheck as s
        text = (Path(__file__).parent / 'fixtures' / 'MISSION_NOTEBOOK.md').read_text(encoding='utf-8')
        out = s.compare_md(s.score(text), s.score(text), 'one', 'two')
        self.assertIn('| Start → first idea |', out)
        self.assertIn('In plain words', out)
        self.assertNotRegex(out, r'\| [+-][1-9]')


class TestTablesBlankLine(unittest.TestCase):
    def test_blank_line_inside_table_continues_it(self):
        import s2dcheck as s
        text = '| A | B |\n|---|---|\n| 1 | x |\n\n| 2 | y |\n\n| C | D |\n|---|---|\n| 3 | z |\n'
        got = list(s.tables(text))
        self.assertEqual(len(got), 2)
        self.assertEqual([r[0] for r in got[0][1]], ['1', '2'])
        self.assertEqual(got[1][0], ['C', 'D'])


class TestLogline(unittest.TestCase):
    """Gate-log lines are stamped by the helper, never ahead of the clock or out of order, and land in §5."""

    NB = ('# Mission Notebook — x\n\n## §5 Gate log (append-only)\n\n'
          '- 2027-01-02 12:05 · STARTED by solution-to-design-agent\n'
          '- 2027-01-02 12:10 · RULING DD-1 (a) by B, 12:09 — "yes" — as suggested\n'
          '\n## §6 Flag ledger\n| Flag |\n|---|\n\n## §10 Learning\n'
          '- 2027-01-02 12:08 · CHECK trace — PASS — s2dcheck.py\n')

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.nb = self.tmp / 'MISSION_NOTEBOOK.md'
        self.nb.write_text(self.NB, encoding='utf-8')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_writes_stamped_line_at_end_of_section_5(self):
        code, out = run('logline', self.nb, 'CHECK workflow — PASS — s2dcheck.py', '--now', '2027-01-02 12:20')
        self.assertEqual(code, 0, out)
        text = self.nb.read_text(encoding='utf-8')
        want = '- 2027-01-02 12:20 · CHECK workflow — PASS — s2dcheck.py\n\n## §6 Flag ledger'
        self.assertIn('as suggested\n' + want, text)
        self.assertIn('1 gate-log line(s) sit after §5', out)

    def test_refuses_when_the_log_is_ahead_of_the_clock(self):
        code, out = run('logline', self.nb, 'LAUNCHED journey (F1)', '--now', '2027-01-02 12:09')
        self.assertEqual(code, 1)
        self.assertIn('later than the clock', out)
        self.assertEqual(self.nb.read_text(encoding='utf-8'), self.NB)
        code, out = run('logline', self.nb, 'CORRECTION — the 12:10 line was stamped ahead of the clock', '--now', '2027-01-02 12:09')
        self.assertEqual(code, 0, out)   # a correction may name the line it corrects
        self.assertIn('- 2027-01-02 12:09 · CORRECTION', self.nb.read_text(encoding='utf-8'))

    def test_a_time_still_to_come_is_accepted_when_marked(self):
        # T6-43: "expected 12:50" in an OVERRUN line is a plan, not a typed-ahead stamp.
        code, out = run('logline', self.nb, 'OVERRUN E9 — close expected 12:47, Review 3 about 13:10', '--now', '2027-01-02 12:29')
        self.assertEqual(code, 0, out)
        code, out = run('logline', self.nb, 'OVERRUN E9 — close at 12:47', '--now', '2027-01-02 12:30')
        self.assertEqual(code, 1, out)

    def test_refuses_a_time_in_the_entry_ahead_of_the_clock(self):
        code, out = run('logline', self.nb, 'RULING DD-2 (b) by B, 12:31 — "B"', '--now', '2027-01-02 12:29')
        self.assertEqual(code, 1)
        self.assertIn('"12:31"', out)
        code, out = run('logline', self.nb, 'RULING DD-2 (b) by B, 2027-01-02 12:31 — "B"', '--now', '2027-01-02 12:29')
        self.assertEqual(code, 1)
        code, out = run('logline', self.nb, 'RESUMED at F1 — last entry read: 23:50', '--now', '2027-01-03 08:00')
        self.assertEqual(code, 0, out)   # a time far ahead on the clock is from an earlier day

    def test_refuses_an_entry_with_its_own_stamp(self):
        code, out = run('logline', self.nb, '- 2027-01-02 12:20 · LAUNCHED journey', '--now', '2027-01-02 12:20')
        self.assertEqual(code, 1)
        self.assertIn('own stamp', out)

    def test_no_section_5(self):
        self.nb.write_text('# Mission Notebook — x\n', encoding='utf-8')
        code, out = run('logline', self.nb, 'STARTED', '--now', '2027-01-02 12:20')
        self.assertEqual(code, 1)

    def test_at_back_dates_an_event(self):
        # T6-6, T6-29: a send at 12:15 logged at 12:20 carries 12:15, and says when it was written.
        code, out = run('logline', self.nb, 'SENT Review 1 message', '--now', '2027-01-02 12:20', '--at', '12:15')
        self.assertEqual(code, 0, out)
        self.assertIn('- 2027-01-02 12:15 · SENT Review 1 message (logged 12:20)', self.nb.read_text(encoding='utf-8'))
        code, out = run('logline', self.nb, 'SENT x', '--now', '2027-01-02 12:20', '--at', '2027-01-02 12:16')
        self.assertEqual(code, 0, out)

    def test_at_refuses_before_the_last_line_or_after_the_clock(self):
        code, out = run('logline', self.nb, 'SENT x', '--now', '2027-01-02 12:20', '--at', '12:09')
        self.assertEqual(code, 1)
        self.assertIn('older than the last gate-log line', out)
        code, out = run('logline', self.nb, 'SENT x', '--now', '2027-01-02 12:20', '--at', '12:25')
        self.assertEqual(code, 1)
        self.assertIn('later than the clock', out)
        code, out = run('logline', self.nb, 'SENT x', '--now', '2027-01-02 12:20', '--at', 'noon')
        self.assertEqual(code, 1)
        self.assertEqual(self.nb.read_text(encoding='utf-8'), self.NB)

    def test_entry_given_as_words(self):
        # R-2: the entry may come unquoted, as words; log.sh is one word zsh can run from a variable.
        code, out = run('logline', self.nb, 'CHECK', 'trace', '—', 'PASS', '--now', '2027-01-02 12:20')
        self.assertEqual(code, 0, out)
        self.assertIn('- 2027-01-02 12:20 · CHECK trace — PASS\n', self.nb.read_text(encoding='utf-8'))
        import os, subprocess
        sh = Path(s2dcheck.__file__).with_name('log.sh')
        r = subprocess.run([str(sh), 'SENT x', '--now', '2027-01-02 12:21'], capture_output=True, text=True,
                           env={**os.environ, 'S2D_NOTEBOOK': str(self.nb)})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('- 2027-01-02 12:21 · SENT x\n', self.nb.read_text(encoding='utf-8'))

    def test_a_bare_time_under_an_earlier_date_is_that_days(self):
        # R-11: "edited 22:41" quoted under yesterday's date is not ahead of today's clock.
        code, out = run('logline', self.nb, 'FEEDBACK by B, 2027-01-01 22:50 — "edited 22:41 last night"', '--now', '2027-01-02 22:30')
        self.assertEqual(code, 0, out)
        code, out = run('logline', self.nb, 'FEEDBACK by B, 2027-01-02 22:20 — "edited 22:41"', '--now', '2027-01-02 22:31')
        self.assertEqual(code, 1, out)

    def test_ruling_option_must_be_a_letter(self):
        # R-26: zsh's `set -- $p` left "RULING DD-3 x k ()".
        for bad in ('RULING DD-3 x k () by B, 12:15 — "yes"', 'RULING J-3 () — under DELEGATION 2027-01-02 12:05'):
            code, out = run('logline', self.nb, bad, '--now', '2027-01-02 12:20')
            self.assertEqual(code, 1, bad)
            self.assertIn('is not "(<letter>)"', out)
        self.assertEqual(self.nb.read_text(encoding='utf-8'), self.NB)
        for good in ('RULING DD-3 (b) by B, 12:15 — "yes"', 'RULING DD-4 by B, 12:15 — "no"',
                     'RULING W-7 (group the number) — under DELEGATION 2027-01-02 12:05'):
            code, out = run('logline', self.nb, good, '--now', '2027-01-02 12:20')
            self.assertEqual(code, 0, out)

    def test_acceptance_line_must_have_the_one_form(self):
        # 2026-12-11, STA-128: a free-form acceptance with the APK hash mid-text was logged, then failed ready X1.
        for bad in ('SOLUTION ACCEPTED by Abhishek Garg at 12:15 saying review 3 is approved from my side, so APK '
                    '446009384ce6 is the customer build we hand over',
                    'SOLUTION ACCEPTED by B, 12:15 - "yes" - Customer - APK 446009384ce6',
                    'SOLUTION ACCEPTED by B, 12:15 \u2014 "yes" \u2014 Customer \u2014 APK 446009384ce6f',
                    'SOLUTION ACCEPTED by B, 12:15 \u2014 yes \u2014 Customer \u2014 APK 446009384ce6'):
            code, out = run('logline', self.nb, bad, '--now', '2027-01-02 12:20')
            self.assertEqual(code, 1, bad)
            self.assertIn('SOLUTION ACCEPTED by <name>, <time>', out)
        self.assertEqual(self.nb.read_text(encoding='utf-8'), self.NB)
        for good in ('SOLUTION ACCEPTED by Abhishek Garg, 00:37 \u2014 "review 3 is approved from my side" \u2014 '
                     'Customer \u2014 APK 446009384ce6 (restates the 06:21 line)',
                     'SOLUTION ACCEPTED (COPY PENDING) by B, 12:15 \u2014 "yes, ship it" \u2014 CSP \u2014 APK 0123456789ab'):
            code, out = run('logline', self.nb, good, '--now', '2027-01-02 12:20')
            self.assertEqual(code, 0, out)


class TestNames(unittest.TestCase):
    """A name a lane uses that the plan never gave is listed, so it is raised at once."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / 'JOURNEY_MAP.md').write_text(
            '| screen | state |\n|---|---|\n| `pause-length` | `pause-length.loading` |\n| `S-2` | `WiomButton` |\n'
            'keys: `pause.bar.title`\n', encoding='utf-8')
        (self.tmp / 'COMPONENT_SPEC.md').write_text(
            '| slot | component |\n|---|---|\n| `pause-length` | `WiomButton` (`text.brand`, `space-8`) |\n'
            '| `pause-length.loading` | see `JOURNEY_MAP.md` |\n| `pause-confirm.sheet` | `WiomFancyCard` |\n'
            '| `S-2` | `S-9` · `.bar.title` · flag `H-DEPARTS-SB` |\n', encoding='utf-8')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_lists_invented_names_only(self):
        code, out = run('names', self.tmp / 'COMPONENT_SPEC.md', '--plan', self.tmp / 'JOURNEY_MAP.md')
        self.assertEqual(code, 1)
        for made_up in ('`pause-confirm.sheet`', '`WiomFancyCard`', '`S-9`'):
            self.assertIn(made_up, out)
        for given in ('`pause-length`', '`WiomButton`', '`text.brand`', '`space-8`', 'JOURNEY_MAP', '`.bar.title`', 'H-DEPARTS-SB'):
            self.assertNotIn(given + ' is in no plan', out)
        self.assertIn('FAIL (3 lines)', out)

    def test_pass_when_all_given(self):
        (self.tmp / 'L.md').write_text('uses `pause-length` and `S-2`\n', encoding='utf-8')
        code, out = run('names', self.tmp / 'L.md', '--plan', self.tmp / 'JOURNEY_MAP.md')
        self.assertEqual(code, 0, out)

    def test_reads_storyboard_json(self):
        d = Path(tempfile.mkdtemp())
        (d / 'sb.json').write_text(json.dumps({"states": [{"id": "PasswordHidden"}, {"id": "Loading"}], "screens": [{"id": "hf1-row", "parts": [{"part": "list-item"}]}]}), encoding='utf-8')
        (d / 'plan.md').write_text('`PasswordHidden` and `hf1-row` and `list-item`\n', encoding='utf-8')
        code, out = run('names', d / 'sb.json', '--plan', d / 'plan.md')
        self.assertEqual(code, 1, out)
        self.assertIn('`Loading`', out)
        self.assertNotIn('`PasswordHidden` is in no plan', out)

    def test_storyboard_own_ids_are_not_made_up(self):
        # T6-8: a storyboard's step ids, screen keys and flag ids are its own contract's.
        d = Path(tempfile.mkdtemp())
        (d / 'storyboard.json').write_text(json.dumps({
            'flows': [{'id': 'HF-1', 'steps': [{'id': 'hf1-back', 'screen': 'details'}, {'id': 'hf1-ghost', 'screen': 'details'}]}],
            'screens': {'details': {'body': [{'type': 'card', 'key': 'madeUpKey'}]}},
            'flags': [{'id': 'SB-ONE'}]}), encoding='utf-8')
        (d / 'plan.md').write_text('`HF-1`\n', encoding='utf-8')
        code, out = run('names', d / 'storyboard.json', '--plan', d / 'plan.md')
        self.assertEqual(code, 1, out)
        self.assertIn('`madeUpKey` is in no plan', out)
        for own in ('hf1-back', 'hf1-ghost', 'details'):
            self.assertNotIn(f'`{own}` is in no plan', out)
        self.assertIn("storyboard's own step, screen or flag ids", out)

    def test_doctrine_names_are_not_made_up(self):
        # T6-15: the motion skill's own tokens.
        (self.tmp / 'MOTION.md').write_text('uses `spring.settle` and `animateContentSize` and `pause-length`\n', encoding='utf-8')
        (self.tmp / 'SKILL.md').write_text('Tokens: `spring.settle`; Compose: animateContentSize\n', encoding='utf-8')
        code, out = run('names', self.tmp / 'MOTION.md', '--plan', self.tmp / 'JOURNEY_MAP.md')
        self.assertEqual(code, 1)
        code, out = run('names', self.tmp / 'MOTION.md', '--plan', self.tmp / 'JOURNEY_MAP.md', '--doctrine', self.tmp / 'SKILL.md')
        self.assertEqual(code, 0, out)
        self.assertIn("in the lane's doctrine files", out)

    def test_names_in_the_app_at_base_are_not_made_up(self):
        # T6-23: a build report names the app's own code.
        import subprocess
        repo = self.tmp / 'app'
        repo.mkdir()
        g = lambda *x: subprocess.run(['git', '-C', str(repo), *x], check=True, capture_output=True)
        g('init', '-q'); g('config', 'user.email', 't@t'); g('config', 'user.name', 't')
        (repo / 'A.kt').write_text('fun trackCleverTapOnly() {}\n', encoding='utf-8')
        g('add', '-A'); g('commit', '-qm', 'base')
        base = subprocess.run(['git', '-C', str(repo), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        (repo / 'B.kt').write_text('fun netDetailsStringsFor() {}\n', encoding='utf-8')
        g('add', '-A'); g('commit', '-qm', 'branch')
        (self.tmp / 'REPORT.md').write_text('off: `trackCleverTapOnly`; new: `netDetailsStringsFor`\n', encoding='utf-8')
        code, out = run('names', self.tmp / 'REPORT.md', '--plan', self.tmp / 'JOURNEY_MAP.md', '--repo', repo, '--base', base)
        self.assertEqual(code, 1)
        self.assertIn('`netDetailsStringsFor` is in no plan', out)
        self.assertNotIn('`trackCleverTapOnly` is in no plan', out)
        self.assertIn(f'in the app at {base}', out)

    def test_build_report_code_identifiers_skipped(self):
        # R-42: a build report's Kotlin helpers are not plan names; a camelCase screen id still is.
        (self.tmp / 'BUILD_REPORT.F.md').write_text('added `applyCorner` and `openCorner` helpers\n'
                                                     'new screen `pauseHolder` wired\n', encoding='utf-8')
        code, out = run('names', self.tmp / 'BUILD_REPORT.F.md', '--plan', self.tmp / 'JOURNEY_MAP.md')
        self.assertEqual(code, 1, out)
        self.assertIn('`pauseHolder` is in no plan', out)
        self.assertNotIn('`applyCorner` is in no plan', out)
        self.assertIn('2 not made up (code identifiers', out)
        (self.tmp / 'NOTES.md').write_text('added `applyCorner`\n', encoding='utf-8')
        self.assertEqual(run('names', self.tmp / 'NOTES.md', '--plan', self.tmp / 'JOURNEY_MAP.md')[0], 1)

    def test_notebook_ruling_lines_are_a_plan_source(self):
        # R-55: PC-E3 "mint delreq .nocontact variant" covers chat.delreq.m1.nocontact.
        (self.tmp / 'MISSION_NOTEBOOK.md').write_text(
            '# N\n\n## §5 Gate log\n\n- 2027-01-02 12:10 · RULING copy PC-E3 (mint delreq .nocontact variant) — under DEVIATION\n'
            '\n## §6 Flags\nnotes: `.other` for pause\n', encoding='utf-8')
        (self.tmp / 'SC_AMEND.md').write_text('`chat.delreq.m1.nocontact` and `chat.pause.m1.nocontact` and '
                                              '`chat.pause.m1.other`\n', encoding='utf-8')
        code, out = run('names', self.tmp / 'SC_AMEND.md', '--plan', self.tmp / 'JOURNEY_MAP.md', self.tmp / 'MISSION_NOTEBOOK.md')
        self.assertEqual(code, 1, out)
        self.assertNotIn('`chat.delreq.m1.nocontact` is in no plan', out)
        self.assertIn('`chat.pause.m1.nocontact` is in no plan', out)
        self.assertIn('`chat.pause.m1.other` is in no plan', out)
        self.assertIn('1 not made up (a key family a notebook RULING names', out)


class TestPromised(unittest.TestCase):
    """T5-42: a ruling that promises a later lane fails the check when that lane never ran before E11."""
    HEAD = '# Mission notebook\n\n## §5 Gate log (append-only)\n\n'
    RULE = ('- 2026-12-04 09:36 · RULING UB-F8a-8 (a) — under DELEGATION 2026-12-04 09:35 — recommended by '
            'customer-ui-builder: "keep the names" (measurement lane checks before E11)\n')
    QA = ('- 2026-12-04 11:39 · LAUNCHED customer-design-qa (E11 pre-check) from `x.md` — model opus — in: notes on the '
          'measurement lane\n- 2026-12-04 11:48 · E11 PRE-CHECK DONE (Customer) — QA-5 measurement lane never ran\n')
    MEAS = ('- 2026-12-04 11:00 · LAUNCHED customer-measurement-agent (E7, on demand) from '
            '`customer-design-builder/x.md` — model sonnet\n')

    def check(self, body):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'MISSION_NOTEBOOK.md'
            p.write_text(self.HEAD + body + '\n## §6 Flag ledger\n', encoding='utf-8')
            return run('promised', p)

    def test_lane_never_run_fails(self):
        code, out = self.check(self.RULE + self.QA)
        self.assertEqual(code, 1, out)
        self.assertIn('UB-F8a-8', out)
        self.assertIn('measurement lane before E11 → NOT RUN', out)

    def test_lane_launched_before_e11_passes(self):
        code, out = self.check(self.RULE + self.MEAS + self.QA)
        self.assertEqual(code, 0, out)
        self.assertIn('kept: 2026-12-04 11:00', out)

    def test_lane_launched_after_e11_fails(self):
        late = self.MEAS.replace('11:00', '12:00')
        code, out = self.check(self.RULE + self.QA + late)
        self.assertEqual(code, 1, out)

    def test_no_e11_yet_reads_whole_log(self):
        code, out = self.check(self.RULE)
        self.assertEqual(code, 1, out)
        self.assertIn('no E11 line yet', out)
        code, out = self.check(self.RULE + self.MEAS)
        self.assertEqual(code, 0, out)

    def test_other_stage_and_will_check(self):
        rule = '- 2026-12-04 09:40 · RULING CP-2 (b) — the copy lane will check the toast words before E7\n'
        e7 = '- 2026-12-04 10:00 · LAUNCHED customer-ui-builder (E7) from `x.md`\n'
        code, out = self.check(rule + e7)
        self.assertEqual(code, 1, out)
        self.assertIn('copy lane before E7', out)
        copy = '- 2026-12-04 09:50 · LAUNCHED customer-copy-agent (E7a) from `x.md`\n'
        code, out = self.check(rule + copy + e7)
        self.assertEqual(code, 0, out)

    def test_withdrawn_and_plain_rulings_ignored(self):
        w = '- 2026-12-04 10:00 · RULING UB-F8a-8 line is withdrawn — the builder dropped the names question\n'
        plain = '- 2026-12-04 10:01 · RULING DD-1 (a) — keep the shipped row\n'
        code, out = self.check(self.RULE + w + plain + self.QA)
        self.assertEqual(code, 0, out)
        self.assertIn('0 promise(s) read', out)


class TestPlainKitFiles(unittest.TestCase):
    """T5-50: files the apk-handoff kit writes (and forbids editing) are skipped by `plain`."""
    def test_kit_files_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            out = tmp / 'customer' / 'out'
            out.mkdir(parents=True)
            (out / 'handoff.html.parity.md').write_text('# Parity — handoff page vs APK\n\nResult: **PASS**\n')
            (out / 'handoff.E9.md').write_text('# Net details · hand-off — review file\n\nThe content of the handoff '
                                               'page `handoff.html` as Markdown, written by `build_handoff.py` from the same\n')
            (out / 'APK_TRUTH.md').write_text('# APK truth — com.x 1.0\n\n- File: x.apk\n')
            code, text = run('plain', tmp)
            self.assertEqual(code, 0, text)
            self.assertIn('3 written by the apk-handoff kit', text)
            (out / 'NOTES.md').write_text('# Notes\nno block, and it mentions build_handoff.py and review file\n')
            code, text = run('plain', tmp)
            self.assertEqual(code, 1, text)
            self.assertIn('NOTES.md', text)


class RunCopy(unittest.TestCase):
    """A copy of fixtures/run-t5: the gate log, trace, workflow, coverage and two small stand-in APKs of a finished
    small run (t5), trimmed."""
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.run_dir = self.tmp / 'run'
        shutil.copytree(FIX / 'run-t5', self.run_dir)
        self.nb = self.run_dir / 'MISSION_NOTEBOOK.md'

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def drop(self, start):
        lines = self.nb.read_text(encoding='utf-8').splitlines()
        kept = [l for l in lines if not (l.startswith('- 20') and l.split(' · ', 1)[1].startswith(start))]
        self.assertLess(len(kept), len(lines), f'no line starts with {start}')
        self.nb.write_text('\n'.join(kept) + '\n', encoding='utf-8')

    def add(self, entry, stamp='2026-12-04 12:50'):
        text = self.nb.read_text(encoding='utf-8').replace('\n## §6', f'- {stamp} · {entry}\n\n## §6', 1)
        self.nb.write_text(text, encoding='utf-8')

    def sub(self, old, new):
        text = self.nb.read_text(encoding='utf-8')
        self.assertIn(old, text)
        self.nb.write_text(text.replace(old, new), encoding='utf-8')


class TestReady(RunCopy):
    def test_every_stage_the_run_reached_passes(self):
        for stage in ('F8', 'E0', 'E1', 'E8', 'X1'):
            code, out = run('ready', self.nb, stage)
            self.assertEqual(code, 0, f'{stage}: {out}')
            self.assertIn(f'{stage} may start', out)

    def test_built_apk_inside_a_repaired_line_binds_the_apk(self):
        # R-40: "REPAIRED … ; BUILT APK (pass F, r4) — … <file>.apk SHA-256 <12>" still names the file.
        self.sub('2026-12-04 09:57 · BUILT APK (pass F) build/wiom-qa-debug-2026_12_01-qa-3126.apk (com.i2e1.wiom_gold 2026_12_01-qa, SHA-256 3b84be432d46)',
                 '2026-12-04 09:57 · REPAIRED words — 2 keys; BUILT APK (pass F, r4) — customer — s2d/x @ 71a01330 — build/wiom-qa-debug-2026_12_01-qa-3126.apk SHA-256 3b84be432d46 (')
        code, out = run('ready', self.nb, 'E0')
        self.assertEqual(code, 0, out)
        self.assertIn('APK file build/wiom-qa-debug-2026_12_01-qa-3126.apk still has hash 3b84be432d46', out)

    def test_f9_review_canvas_needs_the_same_gates_as_f8(self):
        # the 2026-12-10 update: pass F builds no app; the review canvas (F9) starts on Review 1 and the main-journey sign-off.
        code, out = run('ready', self.nb, 'F9')
        self.assertEqual(code, 0, out)
        self.assertIn('F9 may start', out)
        self.drop('SoT LOCKED (pass F')
        code, out = run('ready', self.nb, 'F9')
        self.assertEqual(code, 1)
        self.assertIn('MISSING Sign-off of the main journeys', out)

    def test_review2_on_the_canvas_passes_e1_without_an_apk(self):
        # the 2026-12-10 update: "HAPPY FLOWS ALIGNED … — canvas <version> — …" names no APK; E1 may start on it.
        self.sub('APK 3b84be432d46 — HF-1', 'canvas 1796905717-bd2e — HF-1')
        code, out = run('ready', self.nb, 'E1')
        self.assertEqual(code, 0, out)
        self.assertIn('given on the review canvas, version 1796905717-bd2e', out)

    def test_missing_lock_fails_f8(self):
        self.drop('SoT LOCKED (pass F')
        code, out = run('ready', self.nb, 'F8')
        self.assertEqual(code, 1)
        self.assertIn('MISSING Sign-off of the main journeys', out)

    def test_missing_gate_fails_e0_and_x1(self):
        self.drop('HAPPY FLOWS ALIGNED')
        self.assertEqual(run('ready', self.nb, 'E0')[0], 1)
        self.drop('SOLUTION ACCEPTED')
        code, out = run('ready', self.nb, 'X1')
        self.assertEqual(code, 1)
        self.assertIn('MISSING Review 3', out)

    def test_gate_without_words_fails(self):
        self.sub('"Yes, A" —', 'as agreed —')
        code, out = run('ready', self.nb, 'E0')
        self.assertEqual(code, 1)
        self.assertIn("carries no person's words", out)

    def test_open_stale_fails_until_done_again(self):
        self.add('STALE F3 — cause: COMPONENT_SPEC.md v3')
        code, out = run('ready', self.nb, 'E8')
        self.assertEqual(code, 1)
        self.assertIn('STALE F3 (marked at 2026-12-04 12:50)', out)
        self.add('F2 + F3 + F4 DONE (Customer) — redone', '2026-12-04 12:51')
        self.assertEqual(run('ready', self.nb, 'E8')[0], 0)

    def test_message_stale_closed_by_review_asked(self):
        self.add('STALE MSG_1r_review1_update_to_builder.md — cause: WORKFLOW AMENDED v5')
        code, out = run('ready', self.nb, 'E8')
        self.assertEqual(code, 1)
        self.assertIn('STALE at 2026-12-04 12:50 names no stage', out)
        self.assertIn('log a RECONCILED line quoting 2026-12-04 12:50', out)
        self.add('REVIEW ASKED Gate W·V (round 2) to the builder — MSG_1r2_review1_to_builder.md', '2026-12-04 12:51')
        code, out = run('ready', self.nb, 'E8')
        self.assertEqual(code, 0, out)
        self.assertIn('STALE at 2026-12-04 12:50 (names no stage) closed by 2026-12-04 12:51', out)

    def test_message_stale_closed_by_reconciled_quoting_time(self):
        self.add('STALE the Review 1 message (MSG_1b_review1_to_builder.md) — cause: an amendment')
        self.add('RECONCILED — the STALE line of 2026-12-04 11:00 → settled; files changed: none', '2026-12-04 12:51')
        self.assertEqual(run('ready', self.nb, 'E8')[0], 1)
        self.add('RECONCILED — the STALE line of 2026-12-04 12:50 → superseded; files changed: none', '2026-12-04 12:52')
        code, out = run('ready', self.nb, 'E8')
        self.assertEqual(code, 0, out)
        self.assertIn('closed by 2026-12-04 12:52', out)

    def test_unnamed_stale_fails_while_unclosed(self):
        self.add('STALE the PM note — cause: an amendment')
        self.add('NOTE — the PM note is being redrafted', '2026-12-04 12:51')
        code, out = run('ready', self.nb, 'E8')
        self.assertEqual(code, 1)
        self.assertIn('STALE at 2026-12-04 12:50 names no stage and no later line closes it', out)

    def test_workflow_amended_after_confirm_fails_f8(self):
        self.add('WORKFLOW AMENDED v2 → v3 — a new case — STALE F1')
        code, out = run('ready', self.nb, 'F8')
        self.assertEqual(code, 1)
        self.assertIn('the workflow changed at 2026-12-04 12:50', out)

    def test_apk_changed_after_approval(self):
        (self.run_dir / 'build' / 'wiom-qa-debug-2026_12_01-qa-3126.G3A.apk').write_bytes(b'rebuilt after the yes\n')
        code, out = run('ready', self.nb, 'X1')
        self.assertEqual(code, 1)
        self.assertIn('CHANGED AFTER APPROVAL build/wiom-qa-debug-2026_12_01-qa-3126.G3A.apk: needs a new approval', out)

    def test_later_build_than_the_accepted_apk_fails_x1(self):
        apk = self.run_dir / 'build' / 'later.apk'
        apk.write_bytes(b'a build after acceptance\n')
        self.add(f'BUILT APK (pass E) build/later.apk (com.x 1, SHA-256 {s2dcheck.sha12(apk)}) from r branch s2d/x @ 1')
        code, out = run('ready', self.nb, 'X1')
        self.assertEqual(code, 1)
        self.assertIn('CHANGED AFTER APPROVAL build/later.apk', out)

    def test_named_file_hash_in_a_lock_line(self):
        spec = self.run_dir / 'customer' / 'VS_DRAFT.md'
        spec.write_text('LOCKED v1\n# Spec\n', encoding='utf-8')
        self.sub('— customer/VS_DRAFT.md', f'— customer/VS_DRAFT.md sha {s2dcheck.sha12(spec)}')
        code, out = run('ready', self.nb, 'F8')
        self.assertEqual(code, 0, out)
        self.assertIn('customer/VS_DRAFT.md still has hash', out)
        spec.write_text('LOCKED v1\n# Spec, edited after the lock\n', encoding='utf-8')
        code, out = run('ready', self.nb, 'F8')
        self.assertEqual(code, 1)
        self.assertIn('CHANGED AFTER APPROVAL customer/VS_DRAFT.md: needs a new approval', out)

    def test_version_token_is_not_a_file(self):
        # T6-45: "v1.2 sha …" in a lock line names a version, not a file.
        self.sub('— customer/VS_DRAFT.md', '— amendment v1.2 sha 0123456789ab')
        code, out = run('ready', self.nb, 'F8')
        self.assertEqual(code, 0, out)
        self.assertNotIn('v1.2 is not in the run folder', out)

    def test_lock_line_sha_is_of_the_body_without_the_stamp(self):
        # T6-27: stamping line 1 at the lock does not change the body hash a lock line or copy's K0b names.
        spec = self.run_dir / 'customer' / 'VS_DRAFT.md'
        spec.write_text('DRAFT — NOT LOCKED\n# Spec\n', encoding='utf-8')
        body = s2dcheck.body_sha12(spec)
        spec.write_text('LOCKED v1 by R, 2026-12-04 12:00\n# Spec\n', encoding='utf-8')
        self.assertEqual(s2dcheck.body_sha12(spec), body)
        code, out = run('sha', spec)
        self.assertEqual(code, 0)
        self.assertIn(f'sha {body}  (from line 2', out)
        self.sub('— customer/VS_DRAFT.md', f'— customer/VS_DRAFT.md sha {body}')
        code, out = run('ready', self.nb, 'F8')
        self.assertEqual(code, 0, out)
        spec.write_text('LOCKED v1 by R, 2026-12-04 12:00\n# Spec, edited\n', encoding='utf-8')
        code, out = run('ready', self.nb, 'F8')
        self.assertEqual(code, 1)
        self.assertIn('CHANGED AFTER APPROVAL customer/VS_DRAFT.md', out)

    def test_an_acceptance_logline_takes_passes_ready_x1(self):
        # Anything logline accepts as SOLUTION ACCEPTED is read by ready X1 (same name, words and APK hash).
        self.drop('SOLUTION ACCEPTED')
        self.drop('HANDOFF PUBLISHED')
        self.drop('X1 DONE')
        last = max(s2dcheck.gate_log(self.nb.read_text(encoding='utf-8')), key=lambda x: x[1])[1]
        code, out = run('logline', self.nb, 'SOLUTION ACCEPTED by Test Builder, 12:20 \u2014 "yes, ship it" \u2014 '
                        'Customer \u2014 APK a7342befa7b0 (restates the earlier line)', '--now', last[:11] + '23:50')
        self.assertEqual(code, 0, out)
        code, out = run('ready', self.nb, 'X1')
        self.assertEqual(code, 0, out)

    def test_apk_without_a_file_is_a_note(self):
        self.sub('SHA-256 3b84be432d46', 'SHA-256 000000000000')
        code, out = run('ready', self.nb, 'E0')
        self.assertEqual(code, 0, out)
        self.assertIn('its bytes are not checked', out)


class TestGrade(RunCopy):
    def dims(self, out):
        return {m.group(1): m.group(2) for m in re.finditer(r'^\| ([a-g]) \| [^|]+ \| (PASS|FAIL|UNKNOWN|INFO) \|', out, re.M)}

    def test_pass_and_written(self):
        out_file = self.tmp / 'RUN_GRADE.md'
        code, out = run('grade', self.run_dir, '--out', out_file)
        self.assertEqual(code, 0, out)
        self.assertEqual(set(self.dims(out).values()), {'PASS', 'INFO'})
        md = out_file.read_text(encoding='utf-8')
        self.assertTrue(md.startswith('# Run grade: t5-net-details\n> **In plain words** ·'))
        self.assertIn('4.2 h', md)
        self.assertNotIn('\u2014', md.split('| | Dimension')[0])   # no long dash in the words written for people
        code, text = run('plain', self.tmp)
        self.assertEqual(code, 0, text)

    def test_no_acceptance_fails(self):
        self.drop('SOLUTION ACCEPTED')
        code, out = run('grade', self.run_dir)
        self.assertEqual(code, 1)
        d = self.dims(out)
        self.assertEqual((d['b'], d['c']), ('FAIL', 'FAIL'))
        self.assertIn('no SOLUTION ACCEPTED line, so no time', out)

    def test_accepted_apk_not_the_last_build_fails(self):
        self.sub('APK a7342befa7b0 (G3A', 'APK 0123456789ab (G3A')
        code, out = run('grade', self.run_dir)
        self.assertEqual(code, 1)
        self.assertEqual(self.dims(out)['c'], 'FAIL')
        self.assertIn('is not the accepted APK 0123456789ab', out)

    def test_uncovered_prd_rule_fails(self):
        cov = self.run_dir / 'customer' / 'COVERAGE.md'
        text = cov.read_text(encoding='utf-8')
        cov.write_text(re.sub(r'^\| R1a \| SHOWN \|.*\n', '', text, count=1, flags=re.M), encoding='utf-8')
        code, out = run('grade', self.run_dir)
        self.assertEqual(code, 1)
        self.assertEqual(self.dims(out)['a'], 'FAIL')
        self.assertIn('R1a', out)

    def test_last_critic_block_and_open_stale_fail(self):
        self.add('CRITIC COVERAGE mode on COVERAGE.md v2 — BLOCK (1)')
        self.add('STALE E9 — cause: a rebuild', '2026-12-04 12:51')
        code, out = run('grade', self.run_dir)
        self.assertEqual(code, 1)
        self.assertEqual(self.dims(out)['e'], 'FAIL')
        self.assertIn('the last COVERAGE critic verdict (2026-12-04 12:50) is BLOCK', out)
        self.assertIn('STALE E9', out)

    def test_handoff_publishing_a_tech_page_fails(self):
        # 2026-12-11, STA-128: three linked pages and handoff.md; the tech page and tech prototype are never published.
        self.drop('X1 DONE')
        self.sub('HANDOFF PUBLISHED customer/prototype/out/handoff.html (local file',
                 'HANDOFF PUBLISHED everyone https://claude.ai/a/1 \u00b7 canvas https://claude.ai/a/2 \u00b7 '
                 'tech page https://claude.ai/a/3 \u00b7 md STA-1_tech_handoff.md (local file')
        code, out = run('grade', self.run_dir)
        self.assertEqual(code, 1)
        self.assertEqual(self.dims(out)['f'], 'FAIL')
        self.assertIn('publishes a tech page or tech prototype link', out)
        self.sub('tech page https://claude.ai/a/3', 'https://example.org/handoff/prototype.html')
        code, out = run('grade', self.run_dir)
        self.assertEqual(self.dims(out)['f'], 'FAIL', out)
        self.sub('https://example.org/handoff/prototype.html', 'built app https://claude.ai/a/3 (customer/prototype/out/handoff.html)')
        code, out = run('grade', self.run_dir)
        self.assertEqual(self.dims(out)['f'], 'PASS', out)   # the built app page's own file is not the tech page

    def test_handoff_three_links_and_md_passes(self):
        self.drop('X1 DONE')
        self.drop('HANDOFF PUBLISHED')
        self.add('HANDOFF PUBLISHED everyone https://claude.ai/a/1 \u00b7 canvas https://claude.ai/a/2 \u00b7 '
                 'built app https://claude.ai/a/3 \u00b7 md STA-1_tech_handoff.md')
        code, out = run('grade', self.run_dir)
        self.assertEqual(self.dims(out)['f'], 'PASS', out)
        self.assertNotIn('names no handoff.md', out)
        self.sub(' \u00b7 md STA-1_tech_handoff.md', '')
        code, out = run('grade', self.run_dir)
        self.assertEqual(self.dims(out)['f'], 'PASS', out)
        self.assertIn('INFO: the line names no handoff.md', out)

    def test_no_handoff_fails(self):
        self.drop('HANDOFF PUBLISHED')
        self.drop('X1 DONE')
        code, out = run('grade', self.run_dir)
        self.assertEqual(code, 1)
        self.assertEqual(self.dims(out)['f'], 'FAIL')
