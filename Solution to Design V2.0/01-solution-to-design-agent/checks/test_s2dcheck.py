"""Tests for s2dcheck.py: each check passes on the fixtures and fails on a broken copy.

Run: python3 -m unittest discover -s "Solution to Design V2.0/01-solution-to-design-agent/checks" -v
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
        self.assertIn('S-2 Details | HF-1', out)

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


class TestBaseline(unittest.TestCase):
    """Override 10: captures are screenshots copied unchanged from the app's screenshot repo."""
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
