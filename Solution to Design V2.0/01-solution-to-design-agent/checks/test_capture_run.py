"""Tests for skills/flow-prototype/capture_run.py: the parts that run without an emulator.

Run: cd 01-solution-to-design-agent/checks && python3 -m unittest
"""
import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills' / 'flow-prototype'))
import capture_run as cr  # noqa: E402

PKG = 'com.example.app'
RESET = [{'shell': f'pm clear {PKG}'}, {'shell': f'am start -n {PKG}/.Main'}, {'wait': 8}]
PNG = b'\x89PNG\r\n\x1a\n' + b'x' * 20


def flow():
    return [
        {'id': 'reset', 'capture': False, 'before': RESET},
        {'id': 'home', 'title': 'Home'},
        {'id': 'menu', 'from': 'home', 'tap': {'desc': 'entry'}},
        {'id': '_s1', 'capture': False, 'before': RESET + [{'tap': {'desc': 'entry'}}]},
        {'id': 'cc01', 'title': 'Timeout', 'file': 'A.kt', 'from': 'menu', 'tap': {'desc': 'cc01'}},
        {'id': 'cc01-again', 'from': 'cc01', 'tap': {'resource_id': 'retry'}, 'same_as': 'cc01'},
        {'id': 'cc01-help', 'title': 'Help', 'from': 'cc01', 'tap': {'resource_id': 'help'}},
        {'id': '_s2', 'capture': False, 'group_start': True, 'before': [{'key': 'BACK'}]},
        {'id': 'cc32', 'title': 'Killed', 'before': [{'key': 'HOME'}, {'kill': PKG}, {'shell': f'am start -n {PKG}/.Main'}]},
        {'id': 'cc26', 'title': 'Copy x3', 'after': [{'burst': {'xy': [540, 1200], 'times': 2}}]},
    ]


class TestGroups(unittest.TestCase):
    def test_groups_start_at_resets(self):
        g = cr.groups(flow())
        self.assertEqual(g, [(0, 3), (3, 7), (7, 10)])

    def test_first_step_is_a_group_even_without_reset(self):
        self.assertEqual(cr.groups([{'id': 'a'}, {'id': 'b'}]), [(0, 2)])

    def test_captures(self):
        f = {s['id']: s for s in flow()}
        self.assertFalse(cr.captures(f['reset']))
        self.assertFalse(cr.captures(f['cc01-again']))
        self.assertTrue(cr.captures(f['cc01-help']))


class TestPlan(unittest.TestCase):
    def test_burst_expands_to_one_shell(self):
        self.assertEqual(cr.burst_shell({'xy': [540, 1200], 'times': 3}),
                         'input tap 540 1200; input tap 540 1200; input tap 540 1200')
        self.assertEqual(cr.burst_shell([[1, 2], [3, 4]]), 'input tap 1 2; input tap 3 4')
        self.assertIn('sleep 0.05', cr.burst_shell({'xy': [1, 2], 'times': 2, 'gap_ms': 50}))
        items = cr.plan(flow()[9:], PKG)
        self.assertEqual(items[0][1][0]['after'], [{'shell': 'input tap 540 1200; input tap 540 1200'}])

    def test_kill_splits_the_step(self):
        items = cr.plan(flow()[7:], PKG)
        kinds = [i[0] for i in items]
        self.assertEqual(kinds, ['kit', 'kill', 'kit'])
        pre = items[0][1]
        self.assertEqual([s['id'] for s in pre], ['_s2', 'cc32~pre1'])
        self.assertEqual(pre[1]['before'], [{'key': 'HOME'}])
        self.assertFalse(pre[1]['capture'])
        self.assertEqual(items[1][1]['package'], PKG)
        self.assertEqual(items[1][2], 'cc32')
        self.assertEqual(items[2][1][0]['id'], 'cc32')
        self.assertEqual(items[2][1][0]['before'], [{'shell': f'am start -n {PKG}/.Main'}])
        self.assertEqual(items[2][1][1]['id'], 'cc26')

    def test_kill_true_uses_flow_package_and_after_is_refused(self):
        items = cr.plan([{'id': 'x', 'before': [{'kill': True}]}], PKG)
        self.assertEqual(items[0], ('kill', {'package': PKG, 'mode': 'process', 'tries': 3}, 'x'))
        with self.assertRaises(ValueError):
            cr.plan([{'id': 'x', 'after': [{'kill': PKG}]}], PKG)

    def test_plan_command(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'f.json'
            p.write_text(json.dumps({'package': PKG, 'steps': flow()}))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(cr.main(['plan', str(p)]), 0)
            self.assertIn('3 groups', out.getvalue())
            self.assertIn('kill(com.example.app)', out.getvalue())


class TestBlocked(unittest.TestCase):
    def test_failed_step_and_rest_of_group_blocked(self):
        part = flow()[3:7]
        e = cr.blocked_entries(part, 1, 'no node matches', '_blocked/cc01.png')
        self.assertEqual([b['id'] for b in e], ['cc01', 'cc01-help'])   # same_as and setup steps are not screens
        self.assertIn('stopped at this step: no node matches', e[0]['reason'])
        self.assertIn('step cc01 before it', e[1]['reason'])
        self.assertTrue(all({'id', 'title', 'file', 'reason'} <= set(b) for b in e))

    def test_record_blocked_keeps_hand_entries_and_drops_captured(self):
        rec = {'screens': {'cc05': {}}, 'blocked': [
            {'id': 'pay', 'title': 'Pay', 'reason': 'by hand'},
            {'id': 'cc05', 'title': 'x', 'reason': 'old', 'by': cr.BY},
            {'id': 'cc01', 'title': 'x', 'reason': 'old run', 'by': cr.BY}]}
        new = [{'id': 'cc01', 'title': 'x', 'reason': 'new run', 'by': cr.BY}]
        cr.record_blocked(rec, new, {'cc01', 'cc05'})
        self.assertEqual([(b['id'], b['reason']) for b in rec['blocked']], [('pay', 'by hand'), ('cc01', 'new run')])

    def test_dedupe_links_keeps_last(self):
        rec = {'links': [{'from': 'a', 'to': 'b', 'bounds_px': [1]}, {'from': 'a', 'to': 'c'},
                         {'from': 'a', 'to': 'b', 'bounds_px': [2]}]}
        cr.dedupe_links(rec)
        self.assertEqual(rec['links'], [{'from': 'a', 'to': 'c'}, {'from': 'a', 'to': 'b', 'bounds_px': [2]}])

    def test_run_refuses_existing_capture(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / 'f.json'
            f.write_text(json.dumps({'package': PKG, 'steps': flow()}))
            (Path(d) / 'out').mkdir()
            (Path(d) / 'out' / 'flow.json').write_text('{}')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(cr.main(['run', str(f), str(Path(d) / 'out')]), 1)
            self.assertIn('REFUSED', out.getvalue())


class TestKill(unittest.TestCase):
    def fake(self, survive):
        """A device whose process survives `survive` kill attempts."""
        state = {'alive': True, 'kills': 0, 'cmds': []}

        def sh(c):
            state['cmds'].append(c)
            if c.startswith('pidof'):
                return '1234\n' if state['alive'] else ''
            if 'kill' in c or 'force-stop' in c:
                state['kills'] += 1
                if state['kills'] > survive:
                    state['alive'] = False
            return ''
        return sh, state

    def test_gone_on_first_try(self):
        sh, st = self.fake(0)
        gone, log = cr.kill_app(PKG, sh=sh, pause=0)
        self.assertTrue(gone)
        self.assertEqual(st['cmds'][0], 'input keyevent 3')
        self.assertIn('nothing', log[-1])

    def test_am_kill_survives_then_kill9(self):
        sh, st = self.fake(1)
        gone, _ = cr.kill_app(PKG, sh=sh, pause=0)
        self.assertTrue(gone)
        self.assertIn(f'run-as {PKG} kill -9 1234', st['cmds'])

    def test_still_alive_is_reported(self):
        sh, _ = self.fake(99)
        gone, log = cr.kill_app(PKG, tries=2, sh=sh, pause=0)
        self.assertFalse(gone)
        self.assertEqual(len(log), 2)

    def test_force_stop(self):
        sh, st = self.fake(0)
        self.assertTrue(cr.kill_app(PKG, mode='force-stop', sh=sh, pause=0)[0])
        self.assertIn(f'am force-stop {PKG}', st['cmds'])
        self.assertNotIn('input keyevent 3', st['cmds'])


class TestMerge(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.src, self.dst = self.tmp / 'new', self.tmp / 'capture'
        self.src.mkdir()
        self.dst.mkdir()
        for sid in ('a', 'b', 'c'):
            (self.dst / f'{sid}.png').write_bytes(PNG + b'old')
            (self.dst / f'{sid}.xml').write_text('<old/>')
        cr.write_json(self.dst / 'flow.json', {
            'package': PKG, 'installed': {'versionCode': '1'},
            'screens': {s: {'title': s.upper(), 'png': f'{s}.png', 'xml': f'{s}.xml', 'note': 'n',
                            'captured': '2026-12-04 10:00'} for s in 'abc'},
            'links': [{'from': 'a', 'to': 'b', 'bounds_px': [0, 0, 1, 1], 'code': 'x'}],
            'blocked': [{'id': 'b', 'title': 'B', 'reason': 'old'}]})
        for sid in ('a', 'b'):
            (self.src / f'{sid}.png').write_bytes(PNG + b'new' + sid.encode())
            (self.src / f'{sid}.xml').write_text(f'<new id="{sid}"/>')
        cr.write_json(self.src / 'flow.json', {
            'installed': {'versionCode': '2'},
            'screens': {s: {'title': s.upper(), 'png': f'{s}.png', 'xml': f'{s}.xml', 'activity': 'Main',
                            'captured': '2026-12-04 12:27', 'note': 'n'} for s in 'ab'},
            'links': [{'from': 'a', 'to': 'b', 'bounds_px': [5, 5, 9, 9], 'bounds_dp': [2, 2, 3, 3]}]})

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_merge_copies_updates_and_marks_last(self):
        (self.dst / '.done').write_text('stale')
        ok, lines = cr.merge(self.src, self.dst, cr.split_ids(['a b']), apk='ce155d3104443eaf00')
        self.assertTrue(ok, lines)
        self.assertEqual((self.dst / 'a.png').read_bytes(), PNG + b'newa')
        self.assertEqual((self.dst / 'c.png').read_bytes(), PNG + b'old')
        rec = cr.read_json(self.dst / 'flow.json')
        self.assertEqual(rec['screens']['a']['captured'], '2026-12-04 12:27')
        self.assertEqual(rec['screens']['a']['installed'], {'versionCode': '2'})
        self.assertEqual(rec['screens']['a']['note'], 'n · APK ce155d310444')
        self.assertEqual(rec['screens']['c']['captured'], '2026-12-04 10:00')
        self.assertEqual(rec['links'][0]['bounds_px'], [5, 5, 9, 9])
        self.assertEqual(rec['links'][0]['code'], 'x')
        self.assertEqual(rec['blocked'], [])
        marker = json.loads((self.dst / '.done').read_text())
        self.assertEqual(marker['merged'], ['a', 'b'])
        self.assertFalse(list(self.dst.glob('*.merge-tmp')))

    def test_missing_file_copies_nothing_and_writes_no_marker(self):
        (self.dst / '.done').write_text('stale')
        ok, lines = cr.merge(self.src, self.dst, ['a', 'zz'])
        self.assertFalse(ok)
        self.assertIn('zz', '\n'.join(lines))
        self.assertFalse((self.dst / '.done').exists())
        self.assertEqual((self.dst / 'a.png').read_bytes(), PNG + b'old')

    def test_not_a_png_is_refused(self):
        (self.src / 'a.png').write_bytes(b'nope')
        ok, lines = cr.merge(self.src, self.dst, ['a'])
        self.assertFalse(ok)
        self.assertIn('not a PNG', '\n'.join(lines))

    def test_split_ids(self):
        self.assertEqual(cr.split_ids(['a b,c', 'd']), ['a', 'b', 'c', 'd'])

    def test_merge_cli_and_custom_marker(self):
        m = self.tmp / 'merged.marker'
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cr.main(['merge', str(self.src), str(self.dst), 'a', '--marker', str(m)])
        self.assertEqual(code, 0, out.getvalue())
        self.assertTrue(m.exists())


FAKE_KIT = r'''
import json, sys, time
from pathlib import Path
if sys.argv[1] == "nodes":
    print("activity: fake"); sys.exit(0)
flow = json.loads(Path(sys.argv[2]).read_text()); out = Path(sys.argv[3]); start = sys.argv[sys.argv.index("--from") + 1]
rp = out / "flow.json"
rec = json.loads(rp.read_text()) if rp.exists() else {"package": flow.get("package"), "screens": {}, "links": []}
log = out / "calls.txt"; log.write_text((log.read_text() if log.exists() else "") + start + "\n")
on = False
for st in flow["steps"]:
    on = on or st["id"] == start
    if not on: continue
    if st.get("hang"): time.sleep(30)
    if st.get("fail"): sys.exit("no node matches {'desc': 'x'} on the current screen.")
    if st.get("capture") is False:
        print("· " + st["id"]); continue
    if not st.get("same_as"):
        rec["screens"][st["id"]] = {"title": st.get("title", st["id"]), "png": st["id"] + ".png", "xml": st["id"] + ".xml"}
    if st.get("from"): rec["links"].append({"from": st["from"], "to": st.get("same_as") or st["id"]})
    rp.write_text(json.dumps(rec))
    print("✓ " + st["id"])
'''


class TestRunWithFakeKit(unittest.TestCase):
    """The run loop end to end, with a stand-in for capture.py that prints what it prints and exits as it exits."""
    def test_keep_going_blocks_and_continues(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            kit = d / 'kit.py'
            kit.write_text(FAKE_KIT)
            steps = [s for s in flow() if s['id'] not in ('cc32',)]
            next(s for s in steps if s['id'] == 'cc01')['fail'] = True
            f = d / 'f.json'
            f.write_text(json.dumps({'package': PKG, 'steps': steps}))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cr.main(['run', str(f), str(d / 'cap'), '--kit', str(kit), '--stall', '30'])
            self.assertEqual(code, 2, out.getvalue())
            rec = cr.read_json(d / 'cap' / 'flow.json')
            self.assertEqual(sorted(rec['screens']), ['cc26', 'home', 'menu'])
            self.assertEqual([b['id'] for b in rec['blocked']], ['cc01', 'cc01-help'])
            self.assertIn('no node matches', rec['blocked'][0]['reason'])
            self.assertTrue((d / 'cap' / '_blocked' / 'cc01.nodes.txt').exists())
            summary = cr.read_json(d / 'cap' / '_blocked' / 'BLOCKED.json')
            self.assertEqual(summary[0]['step'], 'cc01')
            self.assertEqual(summary[0]['skipped'], ['cc01-again', 'cc01-help'])
            self.assertEqual((d / 'cap' / 'calls.txt').read_text().split(), ['reset', '_s1', '_s2'])
            self.assertIn('BLOCKED cc01', out.getvalue())

    def run_flow(self, d, steps, *extra):
        kit = d / 'kit.py'
        kit.write_text(FAKE_KIT)
        f = d / 'f.json'
        f.write_text(json.dumps({'package': PKG, 'steps': steps}))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cr.main(['run', str(f), str(d / 'cap'), '--kit', str(kit), *extra])
        return code, out.getvalue(), cr.read_json(d / 'cap' / 'flow.json')

    def test_checkpoint_keeps_the_rest_of_the_group(self):
        with tempfile.TemporaryDirectory() as d:
            steps = [{'id': 'reset', 'capture': False, 'before': RESET}, {'id': 'a', 'fail': True}, {'id': 'b'},
                     {'id': '_ba', 'capture': False, 'checkpoint': True}, {'id': 'c'}]
            code, out, rec = self.run_flow(Path(d), steps, '--checkpoints')
            self.assertEqual(code, 2, out)
            self.assertEqual(sorted(rec['screens']), ['c'])
            self.assertEqual([b['id'] for b in rec['blocked']], ['a', 'b'])
            self.assertIn('checkpoint _ba', out)

    def test_stall_is_a_failed_step(self):
        with tempfile.TemporaryDirectory() as d:
            steps = [{'id': 'a'}, {'id': 'b', 'hang': True}, {'id': '_s', 'capture': False, 'before': RESET}, {'id': 'c'}]
            code, out, rec = self.run_flow(Path(d), steps, '--stall', '2')
            self.assertEqual(code, 2, out)
            self.assertEqual(sorted(rec['screens']), ['a', 'c'])
            self.assertIn('no output for 2 s', rec['blocked'][0]['reason'])


if __name__ == '__main__':
    unittest.main()
