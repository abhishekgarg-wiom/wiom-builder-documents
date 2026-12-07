"""Tests for skills/flow-prototype/capture_run.py: the parts that run without an emulator.

Run: cd 01-solution-to-design-agent/checks && python3 -m unittest
"""
import contextlib
import io
import json
import os
import shutil
import subprocess
import threading
import time
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills' / 'flow-prototype'))
import capture_run as cr  # noqa: E402

PKG = 'com.example.app'
_FAKE_ADB_DIR = tempfile.TemporaryDirectory()


def setUpModule():
    """Never reach a real phone: adb is a stand-in that answers nothing; no caffeinate from the tests."""
    fake = Path(_FAKE_ADB_DIR.name) / 'adb'
    fake.write_text('#!/bin/sh\nexit 0\n')
    fake.chmod(0o755)
    cr.ADB = str(fake)
    os.environ['S2D_NO_KEEP_AWAKE'] = '1'


def tearDownModule():
    _FAKE_ADB_DIR.cleanup()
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
import json, os, sys, time
from pathlib import Path
if sys.argv[1] == "nodes":
    print("activity: fake"); sys.exit(0)
flow = json.loads(Path(sys.argv[2]).read_text()); out = Path(sys.argv[3]); start = sys.argv[sys.argv.index("--from") + 1]
rp = out / "flow.json"
rec = json.loads(rp.read_text()) if rp.exists() else {"package": flow.get("package"), "screens": {}, "links": []}
log = out / "calls.txt"; log.write_text((log.read_text() if log.exists() else "") + start + "\n")
ml = out / "modes.txt"; ml.write_text((ml.read_text() if ml.exists() else "") + start + ":" + os.environ.get("S2D_DUMP_SKIP", "?") + "\n")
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


class TestLoaderDumps(unittest.TestCase):
    """T6-42: no UI dump on a loader screen; every other dump capped."""
    STEPS = [{'id': 'reset', 'capture': False, 'after_wait': 0, 'before': RESET},
             {'id': 'manage', 'tap': {'desc': 'entry'}},
             {'id': 'loading', 'loading': True, 'from': 'manage', 'tap': {'resource_id': 'row'}},
             {'id': 'failed', 'from': 'loading', 'tap': {'bounds': [1, 2, 3, 4]}, 'after_wait': 10},
             {'id': 'toast', 'from': 'failed', 'before': [{'tap': {'desc': 'copy'}, 'then_wait': 0}]},
             {'id': 'help', 'from': 'toast', 'tap': {'resource_id': 'help'}}]

    def test_marks_and_modes(self):
        f = {s['id']: s for s in self.STEPS}
        self.assertEqual([cr.is_loader(s) for s in self.STEPS], [False, False, True, False, True, False])
        self.assertEqual(cr.dump_mode(f['loading'], f['manage']), 'after')
        self.assertEqual(cr.dump_mode(f['failed'], f['loading']), 'before')
        self.assertEqual(cr.dump_mode(f['help'], f['toast']), '')       # taps by id: needs the nodes
        self.assertEqual(cr.dump_mode(dict(f['loading'], tap={'xy': [1, 2]}), f['loading']), 'both')
        self.assertEqual([(m, [x['id'] for x in g]) for m, g in cr.split_dump(self.STEPS)],
                         [('', ['reset', 'manage']), ('after', ['loading']), ('before', ['failed']),
                          ('after', ['toast']), ('', ['help'])])

    def test_run_sets_the_mode_per_kit_call_and_marks_the_screen(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            code, out, rec = TestRunWithFakeKit.run_flow(None, d, self.STEPS)
            self.assertEqual(code, 0, out)
            modes = (d / 'cap' / 'modes.txt').read_text().split()
            self.assertEqual(modes, ['reset:', 'loading:after', 'failed:before', 'toast:after', 'help:'])
            self.assertEqual(rec['screens']['loading']['dump'], cr.NO_DUMP)
            self.assertNotIn('dump', rec['screens']['failed'])

    def shim(self, d, mode, cap, shot=False, args=('shell', 'uiautomator', 'dump', '/sdcard/ui.xml')):
        fake = d / 'adb'
        fake.write_text(f'#!{sys.executable}\nimport sys, time\n'
                        'a = sys.argv[1:]\n'
                        'if a[:3] == ["shell", "uiautomator", "dump"]:\n'
                        '    time.sleep(float(open(__file__ + ".sleep").read())); print("UI hierchary dumped to: x")\n'
                        'else: print("real:" + " ".join(a))\n')
        fake.chmod(0o755)
        (d / 'adb.sleep').write_text('0')
        old = cr.ADB
        cr.ADB = str(fake)
        try:
            env = cr.shim_env(d, mode, cap)
        finally:
            cr.ADB = old
        if shot:
            Path(env['S2D_SHOT_FLAG']).touch()
        return env, fake

    def call(self, env, args):
        import os
        import subprocess
        r = subprocess.run([env['ADB'], *args], capture_output=True, text=True, env=dict(os.environ, **env), timeout=20)
        return r.stdout

    def test_shim_passes_on_skips_and_caps(self):
        dump = ['shell', 'uiautomator', 'dump', '/sdcard/ui.xml']
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            env, fake = self.shim(d, 'after', 2)
            self.assertIn('real:shell input tap 1 2', self.call(env, ['shell', 'input', 'tap', '1', '2']))
            self.assertIn('dumped', self.call(env, dump))                       # before the screenshot: dumped
            self.call(env, ['exec-out', 'screencap', '-p'])
            self.assertNotIn('dumped', self.call(env, dump))                    # after it: skipped
            env, fake = self.shim(d, 'before', 2)
            self.assertIn('skipped', self.call(env, dump))
            env, fake = self.shim(d, '', 1)
            (d / 'adb.sleep').write_text('5')
            import time
            t = time.time()
            said = self.call(env, dump)
            self.assertIn('stopped by capture_run after 1 s', said)
            self.assertLess(time.time() - t, 4)

    def test_merge_accepts_the_empty_dump_of_a_loader(self):
        with tempfile.TemporaryDirectory() as d:
            src, dst = Path(d) / 'new', Path(d) / 'cap'
            src.mkdir(); dst.mkdir()
            (src / 'l.png').write_bytes(PNG); (src / 'l.xml').write_text('')
            cr.write_json(dst / 'flow.json', {'screens': {}, 'links': []})
            cr.write_json(src / 'flow.json', {'screens': {'l': {'png': 'l.png', 'xml': 'l.xml'}}, 'links': []})
            self.assertFalse(cr.merge(src, dst, ['l'])[0])
            cr.write_json(src / 'flow.json', {'screens': {'l': {'png': 'l.png', 'xml': 'l.xml', 'dump': cr.NO_DUMP}},
                                              'links': []})
            ok, lines = cr.merge(src, dst, ['l'])
            self.assertTrue(ok, lines)

    def test_time_walks_one_group_and_reports_seconds(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / 'kit.py').write_text(FAKE_KIT)
            f = d / 'f.json'
            f.write_text(json.dumps({'package': PKG, 'steps': [{'id': 'a'}, {'id': 'r', 'group_start': True}]
                                     + self.STEPS[1:]}))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cr.main(['time', str(f), str(d / 't'), '--kit', str(d / 'kit.py')])
            o = out.getvalue()
            self.assertEqual(code, 0, o)
            self.assertIn('time: group 2 (r … help), 6 steps', o)
            self.assertRegex(o, r'\d+\.\d s  loading  \(loader, no UI dump\)')
            self.assertIn('whole flow at this pace', o)
            self.assertNotIn('a\n', (d / 't' / 'calls.txt').read_text())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(cr.main(['time', str(f), str(d / 't'), '--kit', str(d / 'kit.py')]), 1)


class TestQuickShot(unittest.TestCase):
    """T6-49: taps by remembered xy and a screenshot in one device call, no UI dump between."""
    def fake_run(self, png=PNG, calls=None):
        def run(cmd, **kw):
            if calls is not None:
                calls.append(cmd[1:])
            out = png if cmd[1:3] == ['exec-out', 'cat'] else b''
            return mock.Mock(stdout=out, returncode=0)
        return run

    def test_burst_shot_taps_then_screencaps_in_one_shell_line(self):
        calls = []
        with tempfile.TemporaryDirectory() as d, mock.patch.object(cr.subprocess, 'run', self.fake_run(calls=calls)):
            shot = Path(d) / 's.png'
            with contextlib.redirect_stdout(io.StringIO()):
                code = cr.main(['burst', '540,1200', '980,2200', '--shot', str(shot), '--within', '6'])
            self.assertEqual(code, 0)
            self.assertEqual(shot.read_bytes(), PNG)
            self.assertEqual(calls[0], ['shell', f'input tap 540 1200; input tap 980 2200; screencap -p {cr.DEV_SHOT}'])
            self.assertEqual(calls[1], ['exec-out', 'cat', cr.DEV_SHOT])
            self.assertFalse(any('uiautomator' in ' '.join(c) for c in calls))

    def test_no_png_or_late_shot_fails(self):
        with tempfile.TemporaryDirectory() as d:
            with mock.patch.object(cr.subprocess, 'run', self.fake_run(png=b'')):
                self.assertFalse(cr.quick_shot([[1, 2]], Path(d) / 'a.png')[0])
            with mock.patch.object(cr.subprocess, 'run', self.fake_run()), mock.patch.object(cr.time, 'time',
                                                                                          side_effect=[0.0, 9.0]):
                ok, took, why = cr.quick_shot([[1, 2]], Path(d) / 'b.png', within=6)
            self.assertFalse(ok)
            self.assertIn('more than 6 s', why)

    def test_plan_runs_a_quick_step_itself_and_refuses_extra_keys(self):
        q = {'id': 'cc40', 'from': 'cc39', 'quick': {'burst': [[1, 2], [3, 4]], 'within': 6}}
        items = cr.plan([{'id': 'cc39'}, q, {'id': 'cc41'}])
        self.assertEqual([i[0] for i in items], ['kit', 'quick', 'kit'])
        with self.assertRaises(ValueError):
            cr.plan([dict(q, tap={'desc': 'x'})])

    def test_run_records_the_quick_screen_and_link(self):
        steps = [{'id': 'reset', 'capture': False, 'before': RESET}, {'id': 'cc39', 'title': 'Copied'},
                 {'id': 'cc40', 'title': 'Sent', 'from': 'cc39', 'quick': {'burst': [[1, 2], [3, 4]], 'within': 6}},
                 {'id': 'cc41', 'from': 'cc40'}]
        real = cr.subprocess.run
        def run(cmd, **kw):
            if cmd[0] == cr.ADB:
                return mock.Mock(stdout=PNG if cmd[1:3] == ['exec-out', 'cat'] else b'', returncode=0)
            return real(cmd, **kw)
        with tempfile.TemporaryDirectory() as d, mock.patch.object(cr.subprocess, 'run', run):
            d = Path(d)
            code, out, rec = TestRunWithFakeKit.run_flow(None, d, steps)
            self.assertEqual(code, 0, out)
            self.assertEqual(rec['screens']['cc40']['dump'], cr.NO_DUMP)
            self.assertEqual((d / 'cap' / 'cc40.png').read_bytes(), PNG)
            self.assertIn({'from': 'cc39', 'to': 'cc40', 'code': '', 'prd': '', 'label': '', 'key': '', 'xy': [3, 4]},
                          rec['links'])
            self.assertIn('cc41', rec['screens'])


class TestSession(unittest.TestCase):
    """R-39 pause, R-56 state file and status, R-59 heads-up off, R-64 keep-awake."""
    def test_pause_waits_until_the_file_is_gone(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(cr, 'PAUSE_POLL', 0.05):
            d = Path(d)
            (d / 'pause').touch()
            seen = []
            def lift():
                time.sleep(0.3)
                seen.append(cr.read_json(d / '_run' / 'STATE.json')['state'])
                (d / 'pause').unlink()
            threading.Thread(target=lift).start()
            with contextlib.redirect_stdout(io.StringIO()) as o:
                waited = cr.wait_if_paused(d)
            self.assertGreaterEqual(waited, 0.25)
            self.assertEqual(seen, ['paused'])
            self.assertEqual(cr.read_json(d / '_run' / 'STATE.json')['state'], 'running')
            self.assertIn('paused', o.getvalue())
            self.assertEqual(cr.wait_if_paused(d), 0)

    def test_run_pauses_between_groups_and_ends_done(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(cr, 'PAUSE_POLL', 0.05):
            d = Path(d)
            (d / 'cap').mkdir()
            (d / 'cap' / 'pause').touch()
            threading.Timer(0.3, lambda: (d / 'cap' / 'pause').unlink()).start()
            code, out, rec = TestRunWithFakeKit.run_flow(None, d, [{'id': 'a'}, {'id': 'r', 'group_start': True}, {'id': 'b'}])
            self.assertEqual(code, 0, out)
            self.assertIn('resumed after', out)
            st = cr.read_json(d / 'cap' / '_run' / 'STATE.json')
            self.assertEqual((st['state'], st['screens'], st['exit'], st['group']), ('done', 3, 0, 2))
            code, line = cr.run_status(d / 'cap')
            self.assertEqual(code, 0, line)
            self.assertIn('DONE', line)

    def test_status_running_stopped_none(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            self.assertEqual(cr.run_status(d)[0], 1)
            cr.write_state(d, state='running', group=3, groups=9, resume_from='r3', flow='/f.json')
            self.assertEqual(cr.run_status(d)[0], 3)            # this process is alive
            dead = subprocess.Popen([sys.executable, '-c', 'pass']); dead.wait()
            st = cr.read_json(d / '_run' / 'STATE.json'); st['pid'] = dead.pid
            cr.write_json(d / '_run' / 'STATE.json', st)
            code, line = cr.run_status(d)
            self.assertEqual(code, 4, line)
            self.assertIn(f'run /f.json {d} --resume --from r3', line)

    def test_heads_up_off_for_the_run_and_put_back(self):
        for old, last in (('1', ('put', 'global', cr.HEADS_UP, '1')), ('null', ('delete', 'global', cr.HEADS_UP))):
            calls = []
            def adb(*a, **k):
                calls.append(a)
                return old if a[1:3] == ('settings', 'get') else ''
            with mock.patch.object(cr, 'adb', adb):
                with cr.Session('off'):
                    self.assertEqual(calls[-1], ('shell', 'settings', 'put', 'global', cr.HEADS_UP, '0'))
            self.assertEqual(calls[-1], ('shell', 'settings') + last)
        with mock.patch.object(cr, 'adb', mock.Mock()) as m:
            with cr.Session('keep'):
                pass
            m.assert_not_called()

    def test_keep_awake_is_caffeinate_on_this_process(self):
        with mock.patch.object(cr.sys, 'platform', 'darwin'), mock.patch.dict(os.environ, {'S2D_NO_KEEP_AWAKE': ''}), \
                mock.patch.object(cr.shutil, 'which', return_value='/usr/bin/caffeinate'), \
                mock.patch.object(cr.subprocess, 'Popen') as po:
            cr.keep_awake()
        self.assertEqual(po.call_args[0][0], ['caffeinate', '-is', '-w', str(os.getpid())])
        with mock.patch.object(cr.sys, 'platform', 'linux'):
            self.assertIsNone(cr.keep_awake())


class TestCases(unittest.TestCase):
    """R-41: one scenario per end state, with its case ids."""
    STEPS = [{'id': 'reset', 'capture': False, 'before': RESET},
             {'id': 'cc12-ended', 'cases': ['CC-12', 'cc40', 41]},
             {'id': 'cc50', 'title': 'Own row'}]

    def test_plan_checks_the_states_index(self):
        self.assertEqual(cr.step_cases(self.STEPS), {'cc12-ended': ['CC-12', 'CC-40', 'CC-41']})
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            f = d / 'f.json'; f.write_text(json.dumps({'steps': self.STEPS}))
            idx = d / 'STATES.md'
            idx.write_text('| state | cases |\n| ended | CC-12, CC-40, CC-41 |\n| own | CC-50 |\n')
            with contextlib.redirect_stdout(io.StringIO()) as o:
                self.assertEqual(cr.main(['plan', str(f), '--cases', str(idx)]), 0, o.getvalue())
            self.assertIn('3 case id(s) on 1 state screen(s)', o.getvalue())
            idx.write_text(idx.read_text() + '| lost | CC-77 |\n')
            with contextlib.redirect_stdout(io.StringIO()) as o:
                self.assertEqual(cr.main(['plan', str(f), '--cases', str(idx)]), 1)
            self.assertIn('on none: CC-77', o.getvalue())

    def test_run_writes_the_cases_on_the_screen(self):
        with tempfile.TemporaryDirectory() as d:
            code, out, rec = TestRunWithFakeKit.run_flow(None, Path(d), self.STEPS)
            self.assertEqual(code, 0, out)
            self.assertEqual(rec['screens']['cc12-ended']['cases'], ['CC-12', 'CC-40', 'CC-41'])
            self.assertNotIn('cases', rec['screens']['cc50'])


OUTPUT_MD = """# OUTPUT
### Screen keys
| Key | Register | English meaning | Hindi string | Notes |
|---|---|---|---|---|
| `p.title` | CUSTOMER (SC) | title | नेट-बॉक्स **वापसी** | |
| `p.days` | CUSTOMER | days | {days} दिन बाकी\\nजल्दी करें | |
| `p.help.a11y` | CUSTOMER | spoken | मदद | |
| `p.wa.b1` | CUSTOMER | whatsapp | नमस्ते | |
| `p.sms` | CUSTOMER | sms | एसएमएस | |
| `p.debug` | INTERNAL | not shown | x | |
"""


class TestWords(unittest.TestCase):
    """R-58: every customer key of the words file on a captured screen, or listed with a reason."""
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        d = self.d = Path(self.td.name)
        (d / 'OUTPUT.md').write_text(OUTPUT_MD)
        cap = d / 'cap'; cap.mkdir()
        cr.write_json(cap / 'flow.json', {'screens': {'s1': {'xml': 's1.xml'}, 'l': {'xml': 'l.xml'}}, 'links': []})
        (cap / 's1.xml').write_text('<hierarchy><node text="नेट-बॉक्स वापसी" content-desc="" />'
                                    '<node text="3 दिन बाकी&#10;जल्दी  करें" /><node text="" content-desc="मदद" /></hierarchy>')
        (cap / 'l.xml').write_text('')

    def tearDown(self):
        self.td.cleanup()

    def test_found_missing_and_excused(self):
        words = cr.customer_words(self.d / 'OUTPUT.md')
        self.assertEqual(sorted(words), ['p.days', 'p.help.a11y', 'p.sms', 'p.title', 'p.wa.b1'])
        found, excused, missing = cr.words_check(words, cr.screen_texts(self.d / 'cap'),
                                                 [('p.sms', 'HELD, no SMS screen')])
        self.assertEqual(sorted(found), ['p.days', 'p.help.a11y', 'p.title'])
        self.assertEqual(excused, {'p.sms': 'HELD, no SMS screen'})
        self.assertEqual(missing, ['p.wa.b1'])

    def test_cli_with_a_reasons_file(self):
        r = self.d / 'reasons.md'
        r.write_text('- `p.sms` HELD, no SMS screen\n- `p.wa.*`: WhatsApp is shown on its own screen in pass F\n')
        with contextlib.redirect_stdout(io.StringIO()) as o:
            self.assertEqual(cr.main(['words', str(self.d / 'OUTPUT.md'), str(self.d / 'cap'), '--reasons', str(r)]), 0)
        self.assertIn('3 on a captured screen', o.getvalue())
        with contextlib.redirect_stdout(io.StringIO()) as o:
            self.assertEqual(cr.main(['words', str(self.d / 'OUTPUT.md'), str(self.d / 'cap')]), 1)
        self.assertIn('MISSING p.wa.b1', o.getvalue())


@unittest.skipUnless(__import__('importlib').util.find_spec('PIL'), 'Pillow not installed')
class TestDiff(unittest.TestCase):
    """R-60: changed main-journey screens between two captures."""
    def cap(self, d, name, shots):
        from PIL import Image, ImageDraw
        c = d / name; c.mkdir()
        cr.write_json(c / 'flow.json', {'density': 1.0, 'links': [],
                                        'screens': {s: {'png': f'{s}.png'} for s in shots}})
        for s, (clock, box) in shots.items():
            im = Image.new('RGB', (200, 400), 'white'); dr = ImageDraw.Draw(im)
            dr.rectangle([0, 0, 40 + clock, 20], fill='black')          # the status bar clock
            if box:
                dr.rectangle([50, 100, 150, 200], fill='red')
            im.save(c / f'{s}.png')
        return c

    def test_changed_named_and_ignored(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            old = self.cap(d, 'old', {'hf1-a': (0, False), 'hf1-b': (0, False), 'hf2-c': (0, False), 'cc3': (0, False)})
            new = self.cap(d, 'new', {'hf1-a': (30, False), 'hf1-b': (0, True), 'cc3': (0, True)})
            rows = cr.capture_diff(old, new)
            self.assertEqual([(r[0], r[2]) for r in rows], [('hf1-b', False), ('hf2-c', False)])
            self.assertIn('px changed in [50, 100, 151, 201]', rows[0][1])
            am = d / 'AMENDS.md'; am.write_text('-AMENDS-F A-3: hf1-b label solid\nhf2-c dropped\n')
            with contextlib.redirect_stdout(io.StringIO()) as o:
                self.assertEqual(cr.main(['diff', str(old), str(new), '--amends', str(am)]), 0, o.getvalue())
            with contextlib.redirect_stdout(io.StringIO()) as o:
                self.assertEqual(cr.main(['diff', str(old), str(new), '--prefix', 'hf', '--prefix', 'cc']), 1)
            self.assertIn('CHANGED cc3', o.getvalue())


EMU = Path(__file__).resolve().parents[1] / 'skills' / 'flow-prototype' / 'emu.sh'
FAKE_SDK_ADB = r"""#!/bin/bash
R="$(cd "$(dirname "$0")/.." && pwd)"; echo "adb $*" >> "$R/calls"
case "$1" in
  devices) echo "List of devices attached"; [ -f "$R/up" ] && printf 'emulator-5554\tdevice\n' ;;
  wait-for-device) for _ in $(seq 100); do [ -f "$R/up" ] && break; sleep 0.05; done ;;
  emu) if [ "$2" = kill ]; then rm -f "$R/up"; else cat "$R/avd"; echo OK; fi ;;
  shell) case "$*" in *boot_completed*) echo 1 ;; *google.com*) [ -f "$R/netok" ] ;; *) true ;; esac ;;
esac
exit $?
"""
FAKE_SDK_EMU = r"""#!/bin/bash
R="$(cd "$(dirname "$0")/.." && pwd)"
if [ "$1" = -list-avds ]; then printf 'only_avd\n'; exit 0; fi
echo "emulator $*" >> "$R/calls"; echo "$2" > "$R/avd"; touch "$R/up" "$R/netok"
"""


class TestEmu(unittest.TestCase):
    """R-57 / R-64: emu.sh against a made-up SDK (never the real emulator)."""
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        r = self.r = Path(self.td.name)
        for sub, name, body in (('platform-tools', 'adb', FAKE_SDK_ADB), ('emulator', 'emulator', FAKE_SDK_EMU)):
            (r / sub).mkdir()
            (r / sub / name).write_text(body); (r / sub / name).chmod(0o755)
        self.log = r / 'emu.log'

    def tearDown(self):
        self.td.cleanup()

    def emu(self, *args):
        env = dict(os.environ, ANDROID_HOME=str(self.r), CAFFEINATE='', EMU_BOOT_POLL='0')
        env.pop('EMU_LOG', None)
        return subprocess.run(['bash', str(EMU), *args], capture_output=True, text=True, env=env, timeout=30)

    def calls(self):
        return (self.r / 'calls').read_text() if (self.r / 'calls').exists() else ''

    def test_up_without_a_name_reuses_the_last_avd_in_the_log(self):
        self.log.write_text('2026-12-06 23:39:34 emu up: started first_avd (7s)\n'
                            '2026-12-07 11:45:52 emu up: started wiom_vip_test (7s)\n')
        p = self.emu('up', str(self.log))
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('emulator -avd wiom_vip_test -read-only', self.calls())
        self.assertIn('emu up: started wiom_vip_test', self.log.read_text().splitlines()[-1])
        p = self.emu('up', str(self.log))                       # running now: reused, named in the log
        self.assertIn('emu up: reused the running emulator (AVD wiom_vip_test)', self.log.read_text())

    def test_up_with_no_log_takes_the_only_avd_and_old_form_still_works(self):
        self.assertIn('emulator -avd only_avd', (self.emu('up'), self.calls())[1])
        (self.r / 'up').unlink()
        self.assertEqual(self.emu('up', 'named_avd', str(self.log)).returncode, 0)
        self.assertIn('emulator -avd named_avd', self.calls())

    def test_net_fix_does_down_up_fresh(self):
        self.log.write_text('x emu up: started wiom_vip_test (7s)\n')
        self.emu('up', str(self.log))
        self.emu('fresh', '/b/app.apk', 'com.x', str(self.log))
        (self.r / 'netok').unlink()
        p = self.emu('net', str(self.log))
        self.assertEqual(p.returncode, 1)
        self.assertIn('net --fix', p.stdout)
        open(self.r / 'calls', 'w').close()
        p = self.emu('net', '--fix', str(self.log))
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        c = self.calls()
        self.assertLess(c.index('adb emu kill'), c.index('emulator -avd wiom_vip_test'))
        self.assertLess(c.index('emulator -avd'), c.index('adb install -r -d /b/app.apk'))
        self.assertIn('adb shell pm clear com.x', c)
        self.assertIn('emu net: ok after the fix', self.log.read_text())


if __name__ == '__main__':
    unittest.main()
