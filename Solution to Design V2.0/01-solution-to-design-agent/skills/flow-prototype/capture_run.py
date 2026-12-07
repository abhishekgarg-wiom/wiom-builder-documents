#!/usr/bin/env python3
"""capture_run.py: run the apk-handoff kit's capture.py without babysitting it (F9 / E9).

The kit (capture.py, copied with the builders) stays unchanged: this wrapper only calls its CLI
(`capture.py run FLOW OUT --from STEP` and `capture.py nodes`) and adb.

  capture_run.py plan FLOW.json [--cases FILE]          the groups and segments a run would use (no emulator).
        A step may carry "cases": ["CC-12", "CC-40"]: one scenario per distinct end state, with the case ids it
        shows (a states index). The run copies the list onto the screen in OUT/flow.json. --cases FILE: every
        CC- id in FILE (the states index, CORNER_CASES.md) must be on a step; exit 1 names the ones that are not.
  capture_run.py run FLOW.json OUT_DIR [--from STEP] [--resume] [--retries N] [--stall S] [--checkpoints]
                     [--dump-cap S] [--app customer|csp | --kit CAPTURE_PY]
        Group by group. A group starts at a reset step (one whose `before` runs `pm clear`, or that says
        "group_start": true). When a step fails, the step and the rest of its group go under "blocked" in
        OUT/flow.json with the log line, the screen at that moment is kept in OUT/_blocked/<step>.png + .nodes.txt,
        and the run goes on from the next group's reset. Ends with the list of blocked steps (exit 2 if any).
        --checkpoints: go on from the next step in the same group marked "checkpoint": true (a step that walks
        back to the group's scenario list) instead of the next group. --retries N: rerun a failed group (or
        checkpoint part) from its start N times before blocking it. --stall S: a kit call silent for S seconds
        (default 240) is stopped and counted as a failed step.
        OUT/flow.json must not exist unless --resume or --from is given (recapture into a new folder, then merge).
        Pause: `touch OUT/pause` stops the run before its next group (a reset step) until the file is gone, so
        an install can be slotted in; OUT/_run/STATE.json then says "paused". STATE.json (state running, paused
        or done; pid; group; the step to resume from) is kept current: see `status`. While it runs, the Mac is
        kept awake (caffeinate -w) and the phone's heads-up pop-ups are off (a push still goes to the shade);
        the setting is put back at the end (--heads-up keep leaves it alone).
        UI dumps: every `uiautomator dump` is stopped after --dump-cap seconds (default 15). A loader step
        ("loading": true, or "then_wait": 0 on the step or one of its actions) keeps its PNG but gets no UI dump,
        and the next step's tap skips the dump of the loader when it taps by "bounds" or "xy" (test 6: a dump
        waits for an idle screen, so a skeleton cost about 6 minutes a step).
  capture_run.py time FLOW.json OUT_DIR [--group N | --step ID] [run options]
        Dry run on the emulator: walk one group (default: the first with a loader) into a throwaway OUT_DIR
        and print the seconds each step took, plus the whole flow's time at that pace.
  capture_run.py status OUT_DIR
        Is a capture (maybe started in the background before a cut) done, still running, paused, or stopped
        without finishing? Exit 0 done, 3 running or paused, 4 stopped (it prints the --resume --from line), 1 none.
  capture_run.py words OUTPUT.md CAPTURE_DIR [--reasons FILE] [--column "Hindi string"]
        Every customer key of the words file (Register CUSTOMER, or every key when the table has no Register)
        is on at least one captured screen (the text and content-desc of its UI dump; {placeholders} match any
        value, **bold** and line breaks ignored), or is listed in FILE with a reason ("`key` reason" a line;
        key* for a family). Exit 1 names the keys on no screen. Run it before the capture's marker.
  capture_run.py diff OLD_CAPTURE NEW_CAPTURE [--prefix hf ...] [--amends FILE ...] [--min-px N] [--top-dp DP]
        Pixel-compares the main-journey screens (ids starting hf, or --prefix) of both captures, the status bar
        (top --top-dp, default 52 dp: clock and icons) left out. Lists each changed screen; exit 1 when a changed or missing one
        is not named in an --amends file (an -AMENDS-F line, a build report). Needs Pillow (else compares bytes).
  capture_run.py merge FROM_DIR INTO_DIR ID [ID ...] [--apk SHA] [--marker PATH]
        Copy the recaptured screens (png + xml) into INTO_DIR, check each copy byte for byte, update those
        screens' entries in INTO_DIR/flow.json (capture time, activity, the APK that drew them) and the taps
        recorded on them, drop them from "blocked", then write the marker (default INTO_DIR/.done) last.
        IDs may also be given as one quoted, space- or comma-separated list.
  capture_run.py kill PKG [--mode process|force-stop] [--tries N] [--no-home]
        Close the app and prove it with `pidof` (am kill can leave the process alive: test 5, cc32-after).
        process (default): Home, `am kill`, then `kill -9` (run-as, then su) until pidof is empty; keeps the
        saved state, like the phone closing the app. force-stop: `am force-stop`. Exit 1 if it is still alive.
  capture_run.py burst X,Y [X,Y ...] [--times N] [--gap-ms MS] [--shot OUT.png [--within S]]
        Raw `input tap`s in one adb call, no UI dump in between (fast taps, "copy x3 quickly").
        --shot: a screencap in the same device call, right after the last tap (a state that lasts a few seconds,
        e.g. a 6 s system bubble). --within S: exit 1 if the shot came more than S s after the last tap.

Extra actions the run understands in a step's "before"/"after" (expanded before the kit sees the flow):
  {"burst": {"xy": [540, 1200], "times": 3, "gap_ms": 0}}  or  {"burst": [[540, 1200], [540, 1300]]}
        becomes one kit `shell` action of raw `input tap`s.
  {"kill": "com.pkg"}  or  {"kill": {"package": "com.pkg", "mode": "process"}}   ("before" only)
        the run stops the kit there, kills the app as `kill` does (verified with pidof), then goes on.
        A kill that cannot be verified blocks the step.

Quick step (run here, not by the kit): taps by remembered xy, then a screenshot, no UI dump in between (test 6:
a dump took longer than a 6 s bubble). Put every tap from the one that starts the short state in it:
  {"id": "cc40", "title": "Sent after copy", "from": "cc39", "quick": {"burst": [[540, 1200], [980, 2200]],
   "gap_ms": 300, "within": 6}}
        Saves OUT/<id>.png with an empty xml (marked like a loader screen); a late or missing shot blocks the step.
        No "before", "after", "tap" or "key" on a quick step.

Python 3, standard library only (Pillow, when installed, for `diff`).
"""
import argparse
import hashlib
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[3]           # Solution to Design V2.0/
KITS = {
    'customer': FOLDER / 'customer-design-builder/02-implementation-design-agent/skills/customer-apk-handoff/kit/capture.py',
    'csp': FOLDER / 'csp-design-builder/02-implementation-design-agent/skills/apk-handoff/kit/capture.py',
}
ADB = os.environ.get('ADB') or str(Path.home() / 'Library/Android/sdk/platform-tools/adb')
DONE_LINE = re.compile(r'^\s*[✓·]\s+(\S+)')
BY = 'capture_run'


# ---------------- flow parsing (no emulator) ----------------
def is_reset(step):
    if step.get('group_start') or step.get('reset'):
        return True
    return any(isinstance(a, dict) and str(a.get('shell', '')).strip().startswith('pm clear')
               for a in step.get('before', []))


def groups(steps):
    """[(start, end)] index ranges; a group starts at step 0 and at every reset step."""
    starts = [0] + [i for i, s in enumerate(steps) if i and is_reset(s)]
    return [(a, b) for a, b in zip(starts, starts[1:] + [len(steps)])]


def captures(step):
    """True when the step saves a new screen."""
    return step.get('capture') is not False and not step.get('same_as')


def is_loader(step):
    """A step whose own screen is a loader: "loading": true, or "then_wait": 0 on the step or one of its actions."""
    if not captures(step):
        return False
    acts = [a for k in ('before', 'after') for a in step.get(k, []) if isinstance(a, dict)]
    return bool(step.get('loading')) or step.get('then_wait') == 0 or any(a.get('then_wait') == 0 for a in acts)


def dump_mode(step, prev):
    """Which UI dumps the shim skips for this step: 'before' the screenshot (the tap on a loader, when it taps by
    bounds or xy and so needs no nodes), 'after' it (the step's own loader screen), 'both', or ''."""
    tap = step.get('tap') or {}
    before = bool(prev and is_loader(prev) and ('bounds' in tap or 'xy' in tap))
    after = is_loader(step)
    return 'both' if before and after else 'before' if before else 'after' if after else ''


def split_dump(seg, prev=None):
    """[(mode, steps)]: a step with a dump mode runs alone (the mode is set per kit call); others stay together."""
    out = []
    for st in seg:
        m = dump_mode(st, prev)
        if m or not out or out[-1][0]:
            out.append((m, [st]))
        else:
            out[-1][1].append(st)
        prev = st
    return out


def burst_points(spec):
    """{"xy": [x, y], "times": n, "gap_ms": ms}, {"points": [...]} or [[x, y], ...] → (points, gap_ms)."""
    if isinstance(spec, dict):
        pts = [spec['xy']] * int(spec.get('times', 1)) if 'xy' in spec else list(spec.get('points', []))
        gap = spec.get('gap_ms', 0)
    else:
        pts, gap = list(spec), 0
    if not pts:
        raise ValueError('burst has no taps')
    return pts, gap


def burst_shell(spec):
    """One shell line of raw taps (see burst_points)."""
    pts, gap = burst_points(spec)
    sep = f'; sleep {gap / 1000:g}; ' if gap else '; '
    return sep.join(f'input tap {int(x)} {int(y)}' for x, y in pts)


def expand_action(a):
    if isinstance(a, dict) and 'burst' in a:
        b = {k: v for k, v in a.items() if k != 'burst'}
        b['shell'] = burst_shell(a['burst'])
        return b
    return a


def kill_spec(a, package):
    k = a['kill']
    if isinstance(k, dict):
        return {'package': k.get('package') or package, 'mode': k.get('mode', 'process'), 'tries': k.get('tries', 3)}
    return {'package': package if k is True else k, 'mode': 'process', 'tries': 3}


def plan(steps, package=None):
    """Split steps into items: ('kit', [steps]) runs through capture.py; ('kill', spec, step_id) and
    ('quick', step) run here. burst actions are expanded; a step whose `before` holds a kill is split around it."""
    items, cur = [], []
    for st in steps:
        if 'quick' in st:
            extra = [k for k in ('before', 'after', 'tap', 'key') if k in st]
            if extra:
                raise ValueError(f'step {st["id"]}: a quick step takes no {", ".join(extra)}')
            burst_points(st['quick'].get('burst', []))
            if cur:
                items.append(('kit', cur))
                cur = []
            items.append(('quick', st))
            continue
        if any(isinstance(a, dict) and 'kill' in a for a in st.get('after', [])):
            raise ValueError(f'step {st["id"]}: put "kill" in "before", not "after"')
        st = dict(st)
        for key in ('before', 'after'):
            if key in st:
                st[key] = [expand_action(a) for a in st[key]]
        before = st.get('before', [])
        cut = [i for i, a in enumerate(before) if isinstance(a, dict) and 'kill' in a]
        if not cut:
            cur.append(st)
            continue
        prev, n = 0, 0
        for i in cut:
            if before[prev:i]:
                n += 1
                cur.append({'id': f'{st["id"]}~pre{n}', 'capture': False, 'before': before[prev:i], 'after_wait': 0})
            if cur:
                items.append(('kit', cur))
                cur = []
            items.append(('kill', kill_spec(before[i], package), st['id']))
            prev = i + 1
        rest = dict(st, before=before[prev:])
        if not rest['before']:
            del rest['before']
        cur.append(rest)
    if cur:
        items.append(('kit', cur))
    return items


def cmd_plan(a):
    flow = json.loads(Path(a.flow).read_text(encoding='utf-8'))
    steps = flow['steps']
    gs = groups(steps)
    ncap = sum(captures(s) for s in steps)
    nload = sum(is_loader(s) for s in steps)
    print(f'{len(steps)} steps, {ncap} screens, {len(gs)} groups, {nload} loader step(s) (no UI dump)')
    for gi, (s, e) in enumerate(gs):
        part = steps[s:e]
        items = plan(part, flow.get('package'))
        segs = ' + '.join(f'kit[{len(it[1])}]' if it[0] == 'kit' else f'quick({it[1]["id"]})' if it[0] == 'quick'
                          else f'kill({it[1]["package"]})' for it in items)
        print(f'  group {gi + 1}: {part[0]["id"]} … {part[-1]["id"]}  ({e - s} steps, '
              f'{sum(captures(x) for x in part)} screens)  {segs}')
    on = step_cases(steps)
    if on:
        print(f'{len({c for v in on.values() for c in v})} case id(s) on {len(on)} state screen(s)')
    if a.cases:
        want = sorted(set(CASE_ID.findall(Path(a.cases).read_text(encoding='utf-8'))), key=lambda c: int(c[3:]))
        have = {c for v in on.values() for c in v} | {f'CC-{int(m.group(1))}' for st in steps if captures(st)
                                                      for m in [re.match(r'cc(\d+)(?=-|$)', st['id'], re.I)] if m}
        miss = [c for c in want if c not in have]
        print(f'cases: {len(want) - len(miss)} of {len(want)} case ids in {a.cases} on a capture step'
              + (f'; on none: {", ".join(miss)}' if miss else ''))
        return 1 if miss else 0
    return 0


CASE_ID = re.compile(r'\bCC-\d+\b')


def step_cases(steps):
    """{step id: [CC ids]} from each capture step's "cases" list (a states index: one scenario per end state)."""
    out = {}
    for st in steps:
        if captures(st) and st.get('cases'):
            out[st['id']] = [f'CC-{int(m.group(1))}' if m else str(c)
                             for c in st['cases'] for m in [re.fullmatch(r'(?:cc)?-?(\d+)', str(c).strip(), re.I)]]
    return out


# ---------------- flow.json record helpers (no emulator) ----------------
def read_json(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def write_json(p, obj):
    p = Path(p)
    tmp = p.with_name(p.name + '.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding='utf-8')
    os.replace(tmp, p)


def record_blocked(rec, entries, attempted_ids):
    """Replace this wrapper's earlier blocked entries for the attempted steps with the new ones; keep hand-written
    entries; drop any entry whose screen is now captured."""
    keep = [b for b in rec.get('blocked', [])
            if not (b.get('by') == BY and b['id'] in attempted_ids) and b['id'] not in rec.get('screens', {})]
    have = {b['id'] for b in keep}
    rec['blocked'] = keep + [b for b in entries if b['id'] not in have and b['id'] not in rec.get('screens', {})]
    return rec


def blocked_entries(steps, fail_idx, reason, dump_rel):
    """The failed step and every later screen of its group, as kit "blocked" entries {id, title, file, reason}."""
    failed = steps[fail_idx]
    out = []
    for j, st in enumerate(steps[fail_idx:]):
        if not captures(st):
            continue
        why = (f'capture stopped at this step: {reason}' if j == 0 else
               f'not reached: step {failed["id"]} before it in the same group failed ({reason})')
        out.append({'id': st['id'], 'title': st.get('title', st['id']), 'file': st.get('file', ''),
                    'reason': f'{why}. Screen at the stop: {dump_rel}', 'by': BY})
    return out


def dedupe_links(rec):
    """A group run twice (a retry) records its taps twice: keep the last of each (from, to, code, label, key)."""
    seen, out = set(), []
    for l in reversed(rec.get('links', [])):
        k = (l.get('from'), l.get('to'), l.get('code'), l.get('label'), l.get('key'))
        if k in seen:
            continue
        seen.add(k)
        out.append(l)
    rec['links'] = out[::-1]
    return rec


# ---------------- device helpers ----------------
def adb(*args, binary=False, timeout=60):
    try:
        r = subprocess.run([ADB, *args], capture_output=True, timeout=timeout)
    except (subprocess.TimeoutExpired, OSError):   # no adb / no device: the caller sees empty output
        return b'' if binary else ''
    return r.stdout if binary else r.stdout.decode('utf-8', 'replace')


def kill_app(pkg, mode='process', tries=3, home=True, sh=None, pause=1.0):
    """Close pkg and prove it is gone with pidof. sh(cmd) runs a device shell line and returns its output.
    Returns (gone, log lines)."""
    log = []
    if sh is None:
        if adb('get-state').strip() != 'device':     # no device: an empty pidof would look like "gone"
            return False, ['no device answers adb']
        sh = lambda c: adb('shell', c)
    pids = lambda: sh(f'pidof {pkg}').split()
    if home and mode == 'process':
        sh('input keyevent 3')
        time.sleep(pause)
    for t in range(1, tries + 1):
        if mode == 'force-stop':
            sh(f'am force-stop {pkg}')
        else:
            sh(f'am kill {pkg}')
            time.sleep(pause)
            left = pids()
            if left:
                p = ' '.join(left)
                sh(f'run-as {pkg} kill -9 {p}')
                time.sleep(pause / 2)
                if pids():
                    sh(f'su 0 kill -9 {p}')
        time.sleep(pause)
        left = pids()
        log.append(f'try {t}: pidof {pkg} → {" ".join(left) or "nothing"}')
        if not left:
            return True, log
    return False, log


def cmd_kill(a):
    gone, log = kill_app(a.pkg, a.mode, a.tries, home=not a.no_home)
    for l in log:
        print('  ' + l)
    print(f'kill: {a.pkg} {"gone" if gone else "NOT VERIFIED GONE"} ({a.mode})')
    return 0 if gone else 1


PNG_HEAD = b'\x89PNG\r\n\x1a\n'
DEV_SHOT = '/sdcard/s2d_quick.png'


def quick_shot(points, png, gap_ms=0, within=None):
    """Taps then screencap in one device shell line (no adb round trip, no UI dump between), then pull the PNG.
    Returns (ok, seconds from the last tap to the end of the shot, reason)."""
    line = burst_shell({'points': points, 'gap_ms': gap_ms}) + f'; screencap -p {DEV_SHOT}'
    t = time.time()
    adb('shell', line)
    took = max(0.0, time.time() - t - (len(points) - 1) * gap_ms / 1000)
    data = adb('exec-out', 'cat', DEV_SHOT, binary=True)
    adb('shell', f'rm -f {DEV_SHOT}')
    if not data.startswith(PNG_HEAD):
        return False, took, 'no screenshot came back from the phone'
    Path(png).write_bytes(data)
    if within and took > within:
        return False, took, f'shot came {took:.1f} s after the last tap, more than {within:g} s'
    return True, took, ''


def run_quick(st, out, package=None):
    """A quick step: taps + shot, then its screen (and link) in OUT/flow.json. Returns (ok, reason)."""
    q = st['quick']
    pts, gap = burst_points(q.get('burst', []))
    ok, took, why = quick_shot(pts, out / f'{st["id"]}.png', gap, q.get('within'))
    if not ok:
        return False, why
    (out / f'{st["id"]}.xml').write_text('', encoding='utf-8')
    p = out / 'flow.json'
    rec = read_json(p) if p.exists() else {'package': package, 'screens': {}, 'links': []}
    rec['screens'][st['id']] = {'title': st.get('title', st['id']), 'file': st.get('file', ''),
                                'png': f'{st["id"]}.png', 'xml': f'{st["id"]}.xml', 'note': st.get('note', ''),
                                'captured': time.strftime('%Y-%m-%d %H:%M'), 'dump': NO_DUMP,
                                'quick': f'shot {took:.1f} s after the last tap'}
    rec['screens'][st['id']].update({'cases': v for v in step_cases([st]).values()})
    if st.get('from'):
        rec.setdefault('links', []).append({'from': st['from'], 'to': st['id'], 'code': st.get('code', ''),
                                            'prd': st.get('prd', ''), 'label': st.get('label', ''), 'key': '',
                                            'xy': list(pts[-1])})
    write_json(p, rec)
    print(f'    ✓ {st["id"]}  (quick shot, {took:.1f} s after the last tap)', flush=True)
    return True, ''


def cmd_burst(a):
    pts = []
    for p in a.points:
        x, y = (int(v) for v in p.split(','))
        pts.append([x, y])
    if a.shot:
        ok, took, why = quick_shot(pts * a.times, a.shot, a.gap_ms, a.within)
        print(f'burst: {len(pts) * a.times} taps, shot {a.shot} {took:.2f} s after the last tap' + (f': {why}' if why else ''))
        return 0 if ok else 1
    line = burst_shell({'points': pts * a.times, 'gap_ms': a.gap_ms})
    t = time.time()
    adb('shell', line)
    print(f'burst: {len(pts) * a.times} taps in {time.time() - t:.2f} s')
    return 0


# ---------------- run ----------------
SHIM = '''import os, subprocess, sys
from pathlib import Path
real, args, e = os.environ['S2D_REAL_ADB'], sys.argv[1:], os.environ
flag = Path(e['S2D_SHOT_FLAG'])
if args[:1] == ['exec-out'] and 'screencap' in args:
    flag.touch()
if args[:3] != ['shell', 'uiautomator', 'dump']:
    os.execv(real, [real] + args)
skip = e.get('S2D_DUMP_SKIP', '')
if skip == 'both' or skip == ('after' if flag.exists() else 'before'):
    print('ui dump skipped by capture_run (loader screen)'); sys.exit(1)
cap = float(e.get('S2D_DUMP_CAP', '15'))
try:
    r = subprocess.run([real] + args, capture_output=True, timeout=cap)
except subprocess.TimeoutExpired:
    subprocess.run([real, 'shell', 'pkill', '-f', 'uiautomator'], capture_output=True, timeout=10)
    print(f'ui dump stopped by capture_run after {cap:g} s'); sys.exit(1)
sys.stdout.buffer.write(r.stdout); sys.stderr.buffer.write(r.stderr); sys.exit(r.returncode)
'''


def shim_env(out, mode='', cap=15):
    """Env for a kit call: ADB points at a shim that caps (or skips) `uiautomator dump` and passes the rest on."""
    d = Path(out) / '_run'
    d.mkdir(parents=True, exist_ok=True)
    shim = d / 'adb_shim'
    if not shim.exists():
        shim.write_text(f'#!{sys.executable}\n' + SHIM, encoding='utf-8')
        shim.chmod(0o755)
    flag = d / 'shot.flag'
    flag.unlink(missing_ok=True)
    return {'ADB': str(shim), 'S2D_REAL_ADB': ADB, 'S2D_DUMP_SKIP': mode, 'S2D_DUMP_CAP': str(cap),
            'S2D_SHOT_FLAG': str(flag)}


def stream(cmd, stall, extra_env=None, seen=None):
    """Run cmd, echo its lines, return (exit code or None when it stalled, lines).
    seen (a list) gets (time.time(), line) for each line."""
    env = dict(os.environ, PYTHONUNBUFFERED='1', **(extra_env or {}))
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, text=True,
                         encoding='utf-8', errors='replace')
    q, lines = queue.Queue(), []
    def read():
        try:
            for l in p.stdout:
                q.put(l)
        except (ValueError, OSError):   # closed after a stall
            pass
        q.put(None)
    threading.Thread(target=read, daemon=True).start()
    while True:
        try:
            l = q.get(timeout=stall)
        except queue.Empty:
            p.kill()
            p.wait()
            p.stdout.close()
            return None, lines
        if l is None:
            break
        lines.append(l.rstrip('\n'))
        if seen is not None:
            seen.append((time.time(), lines[-1]))
        print('    ' + lines[-1], flush=True)
    code = p.wait()
    p.stdout.close()
    return code, lines


def run_kit(kit, flow_head, seg, out, tag, stall, cap=15, seen=None):
    """Run one segment through capture.py, one kit call per dump mode (split_dump).
    Returns (ok, index of the failed step in seg, reason)."""
    base = 0
    for n, (mode, sub) in enumerate(split_dump(seg)):
        tmp = out / '_run' / f'{tag}.{n}.json'
        tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_text(json.dumps(dict(flow_head, steps=sub), ensure_ascii=False, indent=1), encoding='utf-8')
        code, lines = stream([sys.executable, str(kit), 'run', str(tmp), str(out), '--from', sub[0]['id']], stall,
                             shim_env(out, mode, cap), seen)
        done = {m.group(1) for l in lines for m in [DONE_LINE.match(l)] if m}
        if code == 0 and all(s['id'] in done for s in sub):
            if mode in ('after', 'both'):
                mark_no_dump(out, [s['id'] for s in sub])
            mark_screens(out, {k: {'cases': v} for k, v in step_cases(sub).items()})
            base += len(sub)
            continue
        idx = next((i for i, s in enumerate(sub) if s['id'] not in done), len(sub) - 1)
        said = [l.strip() for l in lines if l.strip() and not DONE_LINE.match(l)]
        if code is None:
            reason = f'no output for {stall} s, stopped'
        else:
            reason = (said[-1] if said else f'capture.py exited {code}')
        return False, base + idx, reason[:300]
    return True, None, ''


NO_DUMP = 'skipped: loader screen (capture_run)'


def mark_screens(out, fields):
    """Add {screen id: {key: value}} to those screens' entries in OUT/flow.json."""
    p = Path(out) / 'flow.json'
    if not fields or not p.exists():
        return
    rec = read_json(p)
    for i, f in fields.items():
        if i in rec.get('screens', {}):
            rec['screens'][i].update(f)
    write_json(p, rec)


def mark_no_dump(out, ids):
    """Note in OUT/flow.json that these screens have a PNG but no UI dump (merge accepts their empty xml)."""
    mark_screens(out, {i: {'dump': NO_DUMP} for i in ids})


def keep_screen(kit, out, sid, cap=15):
    d = out / '_blocked'
    d.mkdir(exist_ok=True)
    png = adb('exec-out', 'screencap', '-p', binary=True)
    if png:
        (d / f'{sid}.png').write_bytes(png)
    r = subprocess.run([sys.executable, str(kit), 'nodes'], capture_output=True, text=True, timeout=120,
                       env=dict(os.environ, **shim_env(out, '', cap)))
    (d / f'{sid}.nodes.txt').write_text(r.stdout + r.stderr, encoding='utf-8')
    return f'_blocked/{sid}.png, _blocked/{sid}.nodes.txt'


def run_part(a, kit, head, package, part, out, gi, seen=None):
    """Run part (a group, or its tail from a checkpoint), retrying from its first step. Returns (ok, step, reason)."""
    for attempt in range(a.retries + 1):
        ok, fail_step, reason = True, None, ''
        for k, item in enumerate(plan(part, package)):
            if item[0] == 'kit':
                ok, idx, reason = run_kit(kit, head, item[1], out, f'g{gi + 1:02d}-{part[0]["id"]}-{k}', a.stall,
                                          a.dump_cap, seen)
                if not ok:
                    fail_step = item[1][idx]['id'].split('~pre')[0]
            elif item[0] == 'quick':
                ok, reason = run_quick(item[1], out, package)
                if not ok:
                    fail_step = item[1]['id']
                elif seen is not None:
                    seen.append((time.time(), f'✓ {item[1]["id"]}'))
            else:
                spec = item[1]
                gone, log = kill_app(spec['package'], spec['mode'], spec['tries'])
                print(f'    kill {spec["package"]}: ' + '; '.join(log), flush=True)
                if not gone:
                    ok, fail_step, reason = False, item[2], f'{spec["package"]} still running after {spec["tries"]} kills ({log[-1]})'
            if not ok:
                break
        if ok or attempt == a.retries:
            return ok, fail_step, reason
        print(f'  group {gi + 1}: {fail_step} failed ({reason}); retry {attempt + 1} of {a.retries} from {part[0]["id"]}')


# ---------------- run session: state file, pause, keep-awake, heads-up off ----------------
PAUSE_POLL = 5
HEADS_UP = 'heads_up_notifications_enabled'


def write_state(out, **kw):
    """OUT/_run/STATE.json: what a relaunch after a cut reads (see `status`)."""
    p = Path(out) / '_run' / 'STATE.json'
    p.parent.mkdir(parents=True, exist_ok=True)
    st = read_json(p) if p.exists() else {}
    st.update(kw, pid=os.getpid(), updated=time.strftime('%Y-%m-%d %H:%M:%S'))
    write_json(p, st)


def wait_if_paused(out):
    """While OUT/pause exists, wait (the operator is slotting an install). Returns the seconds waited."""
    f = Path(out) / 'pause'
    if not f.exists():
        return 0
    t = time.time()
    print(f'  paused: {f} exists; remove it to go on', flush=True)
    write_state(out, state='paused')
    while f.exists():
        time.sleep(PAUSE_POLL)
    write_state(out, state='running')
    print(f'  resumed after {(time.time() - t) / 60:.1f} min', flush=True)
    return time.time() - t


def keep_awake():
    """macOS: no idle or system sleep while this process lives (caffeinate -w). None elsewhere."""
    if sys.platform != 'darwin' or os.environ.get('S2D_NO_KEEP_AWAKE') or not shutil.which('caffeinate'):
        return None
    try:
        return subprocess.Popen(['caffeinate', '-is', '-w', str(os.getpid())], stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, start_new_session=True)
    except OSError:
        return None


class Session:
    """For a run's lifetime: the Mac kept awake, the phone's heads-up pop-ups off (a test push would cover the
    top of the screen in a picture of record; it still lands in the shade), put back as it was at the end."""
    def __init__(self, heads_up='off'):
        self.heads_up, self.old = heads_up, None

    def __enter__(self):
        self.awake = keep_awake()
        if self.heads_up == 'off':
            self.old = adb('shell', 'settings', 'get', 'global', HEADS_UP).strip()
            adb('shell', 'settings', 'put', 'global', HEADS_UP, '0')
        return self

    def __exit__(self, *exc):
        if self.heads_up == 'off':
            if self.old in ('0', '1'):
                adb('shell', 'settings', 'put', 'global', HEADS_UP, self.old)
            else:
                adb('shell', 'settings', 'delete', 'global', HEADS_UP)
        if self.awake:
            self.awake.terminate()
        return False


def pid_alive(pid):
    try:
        os.kill(int(pid), 0)
    except PermissionError:
        return True
    except (OSError, ValueError, TypeError):
        return False
    return True


def run_status(out):
    """(exit code, line) for OUT's capture: 0 done, 3 running or paused, 4 stopped unfinished, 1 no run."""
    p = Path(out) / '_run' / 'STATE.json'
    if not p.exists():
        return 1, f'status: no run state in {p.parent} (not started by this tool, or an older one)'
    st = read_json(p)
    where = f'group {st.get("group", "?")} of {st.get("groups", "?")}, at {st.get("resume_from", "?")}'
    if st.get('state') == 'done':
        return 0, (f'status: DONE at {st.get("updated")}: {st.get("screens", "?")} screens, '
                   f'{st.get("blocked", 0)} blocked (exit {st.get("exit")}). Build the page from it; do not recapture.')
    if pid_alive(st.get('pid')):
        return 3, f'status: {st.get("state", "running").upper()} (pid {st["pid"]}), {where}, updated {st.get("updated")}'
    return 4, (f'status: STOPPED without finishing (pid {st.get("pid")} gone), {where}, updated {st.get("updated")}. '
               f'Resume: capture_run.py run {st.get("flow", "<flow>")} {out} --resume --from {st.get("resume_from", "<step>")}')


def cmd_status(a):
    code, line = run_status(a.out)
    print(line)
    return code


def cmd_run(a):
    kit = Path(a.kit) if a.kit else KITS[a.app]
    flow = read_json(a.flow)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rec_path = out / 'flow.json'
    if rec_path.exists() and not (a.resume or a.start):
        print(f'run: REFUSED — {rec_path} exists. Capture into a new folder and merge, or pass --resume.')
        return 1
    head = {k: v for k, v in flow.items() if k != 'steps'}
    steps = flow['steps']
    ids = [s['id'] for s in steps]
    if a.start and a.start not in ids:
        print(f'run: no step "{a.start}" in {a.flow}')
        return 1
    first = ids.index(a.start) if a.start else 0
    gs = groups(steps)
    write_state(out, state='running', flow=str(Path(a.flow).resolve()), started=time.strftime('%Y-%m-%d %H:%M:%S'),
                groups=len(gs), group=0, resume_from=ids[first] if ids else '', exit=None)
    with Session(a.heads_up):
        return run_groups(a, kit, flow, head, steps, gs, first, out, rec_path)


def run_groups(a, kit, flow, head, steps, gs, first, out, rec_path):
    t0 = time.time()
    blocked, attempted, summary = [], set(), []
    for gi, (s, e) in enumerate(gs):
        if e <= first:
            continue
        part = steps[max(s, first):e]
        attempted |= {x['id'] for x in part}
        while part:
            wait_if_paused(out)
            write_state(out, state='running', group=gi + 1, resume_from=part[0]['id'])
            ok, fail_step, reason = run_part(a, kit, head, flow.get('package'), part, out, gi)
            if ok:
                print(f'  group {gi + 1}: done')
                break
            fi = next(i for i, x in enumerate(part) if x['id'] == fail_step)
            nxt = next((j for j in range(fi + 1, len(part)) if part[j].get('checkpoint')), None) if a.checkpoints else None
            cut = part[fi:nxt]
            where = keep_screen(kit, out, fail_step, a.dump_cap)
            blocked += blocked_entries(cut, 0, reason, where)
            summary.append((fail_step, reason, where, [x['id'] for x in cut[1:]]))
            print(f'  group {gi + 1}: BLOCKED at {fail_step}: {reason} → '
                  + (f'checkpoint {part[nxt]["id"]}' if nxt else 'next group'))
            part = part[nxt:] if nxt else []
    rec = read_json(rec_path) if rec_path.exists() else {'package': flow.get('package'), 'screens': {}, 'links': []}
    write_json(rec_path, dedupe_links(record_blocked(rec, blocked, attempted)))
    (out / '_blocked').mkdir(exist_ok=True)
    write_json(out / '_blocked' / 'BLOCKED.json', [{'step': f, 'reason': r, 'screen': w, 'skipped': sk}
                                                    for f, r, w, sk in summary])
    mins = (time.time() - t0) / 60
    print(f'run: {len(rec["screens"])} screens, {len(rec["links"])} links, {len(summary)} stop(s), '
          f'{len(blocked)} screen(s) blocked, {mins:.1f} min')
    for f, r, w, sk in summary:
        print(f'  BLOCKED {f}: {r}\n    screen: {w}\n    skipped with it: {", ".join(sk) or "nothing"}')
    if summary:
        print(f'  to retry one: capture_run.py run {a.flow} {out} --from <step>   (or recapture into a new folder and merge)')
    write_state(out, state='done', screens=len(rec['screens']), blocked=len(blocked), exit=2 if summary else 0,
                minutes=round(mins, 1))
    return 2 if summary else 0


def cmd_time(a):
    """Walk one group on the emulator into a throwaway folder; print seconds per step."""
    kit = Path(a.kit) if a.kit else KITS[a.app]
    flow = read_json(a.flow)
    out = Path(a.out)
    if (out / 'flow.json').exists():
        print(f'time: REFUSED, {out / "flow.json"} exists (give a throwaway folder)')
        return 1
    steps, gs = flow['steps'], groups(flow['steps'])
    if a.step:
        gi = next((g for g, (s, e) in enumerate(gs) if a.step in [x['id'] for x in steps[s:e]]), None)
    elif a.group:
        gi = a.group - 1 if 0 < a.group <= len(gs) else None
    else:
        gi = next((g for g, (s, e) in enumerate(gs) if any(is_loader(x) for x in steps[s:e])), 0)
    if gi is None:
        print('time: no such group or step')
        return 1
    s, e = gs[gi]
    part = steps[s:e]
    out.mkdir(parents=True, exist_ok=True)
    seen = []
    t0 = time.time()
    with Session(a.heads_up):
        ok, fail_step, reason = run_part(a, kit, {k: v for k, v in flow.items() if k != 'steps'}, flow.get('package'),
                                         part, out, gi, seen)
    total = time.time() - t0
    print(f'time: group {gi + 1} ({part[0]["id"]} … {part[-1]["id"]}), {len(part)} steps, {total:.0f} s'
          + ('' if ok else f', STOPPED at {fail_step}: {reason}'))
    ends = [(t, m.group(1)) for t, l in seen for m in [DONE_LINE.match(l)] if m]
    loaders = {x['id'] for x in part if is_loader(x)}
    prev = t0
    for t, sid in ends:
        dt, prev = t - prev, t
        flag = '  SLOW: is this screen a loader? mark it "loading": true' if dt > 30 and sid not in loaders else ''
        print(f'  {dt:6.1f} s  {sid}' + ('  (loader, no UI dump)' if sid in loaders else '') + flag)
    print(f'  whole flow at this pace: about {total / max(len(part), 1) * len(steps) / 60:.0f} min for {len(steps)} steps')
    return 0 if ok else 2


# ---------------- words on screens (no emulator) ----------------
def table_cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def customer_words(path, column='hindi string'):
    """{key: string} of the customer keys in the words file (copy's OUTPUT.md): every table row whose header has
    the column, keyed by its first cell (`key`); a row whose Register cell does not start CUSTOMER is left out."""
    words, col, reg, column = {}, None, None, column.lower()
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        if not line.startswith('|'):
            col = None
            continue
        row = table_cells(line)
        low = [c.lower() for c in row]
        if column in low:
            col, reg = low.index(column), (low.index('register') if 'register' in low else None)
            continue
        if col is None or set(''.join(row)) <= set('-: '):
            continue
        m = re.match(r'^`([^`]+)`(?:\s*·\s*`(\.[^`]+)`)?$', row[0])
        if not m or col >= len(row) or not row[col]:
            continue
        if reg is not None and reg < len(row) and not row[reg].upper().startswith('CUSTOMER'):
            continue
        words[m.group(1) + (m.group(2) or '')] = row[col]
    return words


def norm_text(s):
    """One line, no markdown bold, a written \\n as a space, whitespace collapsed."""
    return re.sub(r'\s+', ' ', s.replace('\\n', ' ').replace('**', '')).strip()


def word_pattern(s):
    """A string as a regex over screen text: a {placeholder} matches any short value."""
    parts = re.split(r'(\{[^{}]+\})', norm_text(s))
    return re.compile(''.join('.{1,60}?' if i % 2 else re.escape(x) for i, x in enumerate(parts)))


def screen_texts(cap):
    """{screen id: the text and content-desc of its UI dump, as one line} for every captured screen."""
    import html
    cap = Path(cap)
    rec = read_json(cap / 'flow.json') if (cap / 'flow.json').exists() else {}
    files = {sid: cap / e.get('xml', f'{sid}.xml') for sid, e in rec.get('screens', {}).items()} or \
        {x.stem: x for x in sorted(cap.glob('*.xml'))}
    out = {}
    for sid, f in files.items():
        if f.is_file():
            raw = f.read_text(encoding='utf-8', errors='replace')
            out[sid] = norm_text(' '.join(html.unescape(v) for v in re.findall(r'(?:text|content-desc)="([^"]*)"', raw)))
    return out


def read_reasons(path):
    """[(key or key*, reason)] from lines "`key` reason" or "key: reason"."""
    out = []
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        m = re.match(r'^\s*(?:[-*|]\s*)?`([^`]+)`\s*[:|·-]?\s*(.*)$', line) or \
            re.match(r'^\s*(?:[-*]\s*)?([\w.*-]+\.[\w.*-]+)\s*[:·-]?\s*(.*)$', line)
        if m and m.group(2).strip(' |'):
            out.append((m.group(1).strip(), m.group(2).strip(' |')))
    return out


def words_check(words, texts, reasons=()):
    """(found {key: screen}, excused {key: reason}, missing [keys])."""
    import fnmatch
    found, excused, missing = {}, {}, []
    for key, s in words.items():
        pat = word_pattern(s)
        sid = next((i for i, t in texts.items() if pat.search(t)), None)
        if sid:
            found[key] = sid
            continue
        why = next((r for k, r in reasons if k == key or fnmatch.fnmatchcase(key, k)), None)
        if why:
            excused[key] = why
        else:
            missing.append(key)
    return found, excused, missing


def cmd_words(a):
    words = customer_words(a.output, a.column)
    texts = screen_texts(a.capture)
    found, excused, missing = words_check(words, texts, read_reasons(a.reasons) if a.reasons else ())
    print(f'words: {len(words)} customer keys, {len(found)} on a captured screen ({len(texts)} UI dumps), '
          f'{len(excused)} listed with a reason, {len(missing)} on no screen')
    for k in missing:
        print(f'  MISSING {k}: {words[k][:70]}')
    if missing:
        print('  capture a screen that shows each (E8 report: the tap that shows the state), or list it with a reason')
    return 1 if missing else 0


# ---------------- diff two captures ----------------
def pixel_change(a, b, top=0, tol=16):
    """(changed pixels, box) between two PNGs, the top `top` px left out; (-1, None) when the sizes differ.
    Without Pillow: (0 or -2, None) by bytes."""
    try:
        from PIL import Image, ImageChops
    except ImportError:
        return (0 if sha(a) == sha(b) else -2), None
    A, B = Image.open(a).convert('RGB'), Image.open(b).convert('RGB')
    if A.size != B.size:
        return -1, None
    if top:
        A, B = (x.crop((0, top, x.width, x.height)) for x in (A, B))
    r, g, bl = ImageChops.difference(A, B).split()
    m = ImageChops.lighter(ImageChops.lighter(r, g), bl).point(lambda v: 255 if v > tol else 0)
    box = m.getbbox()
    return m.histogram()[255], (box and [box[0], box[1] + top, box[2], box[3] + top])


def capture_diff(old, new, prefixes=('hf',), amends_text='', min_px=100, top_dp=52):
    """[(id, what, named)] for the main-journey screens of OLD that changed or went missing in NEW."""
    old, new = Path(old), Path(new)
    ro, rn = read_json(old / 'flow.json'), read_json(new / 'flow.json')
    top = round(top_dp * (rn.get('density') or 2.625))
    rows = []
    for sid, e in ro.get('screens', {}).items():
        if not any(sid.lower().startswith(p.lower()) for p in prefixes):
            continue
        named = bool(re.search(r'(?<![\w-])' + re.escape(sid) + r'(?![\w-])', amends_text))
        n = rn.get('screens', {}).get(sid)
        if not n or not (new / n.get('png', f'{sid}.png')).is_file():
            rows.append((sid, 'missing in the new capture', named))
            continue
        px, box = pixel_change(old / e.get('png', f'{sid}.png'), new / n.get('png', f'{sid}.png'), top)
        if px == -1:
            rows.append((sid, 'size changed', named))
        elif px == -2:
            rows.append((sid, 'bytes differ (no Pillow: the clock may be all it is)', named))
        elif px > min_px:
            rows.append((sid, f'{px} px changed in {box}', named))
    return rows


def cmd_diff(a):
    text = '\n'.join(Path(f).read_text(encoding='utf-8') for f in a.amends or [])
    rows = capture_diff(a.old, a.new, a.prefix or ['hf'], text, a.min_px, a.top_dp)
    bad = [r for r in rows if not r[2]]
    for sid, what, named in rows:
        print(f'  {"named  " if named else "CHANGED"} {sid}: {what}')
    print(f'diff: {len(rows)} main-journey screen(s) changed, {len(bad)} not named in an amends/build-report line')
    return 1 if bad else 0


# ---------------- merge ----------------
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def split_ids(raw):
    return [i for r in raw for i in re.split(r'[\s,]+', r) if i]


def merge(src, dst, ids, apk=None, marker=None, now=None):
    """Copy ids' png + xml from src to dst, verify, update dst/flow.json, write the marker last.
    Returns (ok, lines)."""
    src, dst = Path(src), Path(dst)
    marker = Path(marker) if marker else dst / '.done'
    lines, bad = [], []
    if marker.exists():
        marker.unlink()                       # never leave an old marker for a poller to see
    rec_path = dst / 'flow.json'
    if not rec_path.exists():
        return False, [f'merge: {rec_path} does not exist']
    rec = read_json(rec_path)
    srec = read_json(src / 'flow.json') if (src / 'flow.json').exists() else {'screens': {}, 'links': []}
    if not ids:
        return False, ['merge: no ids given']
    for sid in ids:
        ent = srec.get('screens', {}).get(sid, {})
        names = [ent.get('png', f'{sid}.png'), ent.get('xml', f'{sid}.xml')]
        for k, n in enumerate(names):
            empty_ok = k == 1 and ent.get('dump') == NO_DUMP
            if not (src / n).is_file() or ((src / n).stat().st_size == 0 and not empty_ok):
                bad.append(f'{sid}: {src / n} missing or empty')
        if names[0] and (src / names[0]).is_file() and (src / names[0]).read_bytes()[:8] != b'\x89PNG\r\n\x1a\n':
            bad.append(f'{sid}: {names[0]} is not a PNG')
    if bad:
        return False, bad + ['merge: nothing copied, no marker written']
    stamp = now or time.strftime('%Y-%m-%d %H:%M')
    for sid in ids:
        ent = dict(srec.get('screens', {}).get(sid, {}))
        names = [ent.get('png', f'{sid}.png'), ent.get('xml', f'{sid}.xml')]
        for n in names:
            tmp = dst / (n + '.merge-tmp')
            shutil.copyfile(src / n, tmp)
            if sha(tmp) != sha(src / n):
                tmp.unlink()
                bad.append(f'{sid}: copy of {n} differs from its source')
                continue
            os.replace(tmp, dst / n)
            if sha(dst / n) != sha(src / n):
                bad.append(f'{sid}: {dst / n} differs from its source after the copy')
        old = rec['screens'].get(sid, {})
        new = dict(old, **ent) if ent else dict(old)
        new.setdefault('title', sid)
        new['png'], new['xml'] = names
        if not ent.get('captured'):
            new['captured'] = time.strftime('%Y-%m-%d %H:%M', time.localtime((src / names[0]).stat().st_mtime))
        if srec.get('installed'):
            new['installed'] = srec['installed']
        new['merged'] = f'{stamp} from {src.name}'
        if apk:
            tag = f'APK {apk[:12]}'
            new['note'] = new.get('note', '') if tag in new.get('note', '') else (
                (new.get('note', '') + ' · ' if new.get('note') else '') + tag)
        rec['screens'][sid] = new
        lines.append(f'  {sid}: copied {", ".join(names)}, captured {new.get("captured")}')
    # taps recorded on a merged screen were measured on its old capture: take the new bounds where the recapture has them
    fresh = {(l.get('from'), l.get('to')): l for l in srec.get('links', []) if l.get('from') in ids}
    nlinks = 0
    for i, l in enumerate(rec.get('links', [])):
        k = (l.get('from'), l.get('to'))
        if k in fresh:
            rec['links'][i] = dict(l, **{x: fresh[k][x] for x in ('bounds_px', 'bounds_dp', 'matched') if x in fresh[k]})
            nlinks += 1
    rec['blocked'] = [b for b in rec.get('blocked', []) if b.get('id') not in ids]
    if bad:
        return False, lines + bad + ['merge: FAILED, flow.json not updated, no marker written']
    write_json(rec_path, rec)
    lines.append(f'  flow.json: {len(ids)} screen entries updated, {nlinks} tap(s) re-measured')
    marker.write_text(json.dumps({'merged': ids, 'from': str(src), 'at': stamp}, ensure_ascii=False) + '\n',
                      encoding='utf-8')
    lines.append(f'merge: {len(ids)} screen(s) merged; marker {marker}')
    return True, lines


def cmd_merge(a):
    ok, lines = merge(a.src, a.dst, split_ids(a.ids), a.apk, a.marker)
    print('\n'.join(lines))
    return 0 if ok else 1


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('plan'); s.add_argument('flow'); s.add_argument('--cases')
    s = sub.add_parser('run'); s.add_argument('flow'); s.add_argument('out')
    s.add_argument('--from', dest='start'); s.add_argument('--resume', action='store_true')
    s.add_argument('--retries', type=int, default=0); s.add_argument('--stall', type=int, default=240)
    s.add_argument('--checkpoints', action='store_true')
    s.add_argument('--app', choices=sorted(KITS), default='customer'); s.add_argument('--kit')
    s.add_argument('--dump-cap', type=float, default=15)
    s.add_argument('--heads-up', choices=['off', 'keep'], default='off')
    s = sub.add_parser('time'); s.add_argument('flow'); s.add_argument('out')
    s.add_argument('--group', type=int); s.add_argument('--step')
    s.add_argument('--retries', type=int, default=0); s.add_argument('--stall', type=int, default=240)
    s.add_argument('--app', choices=sorted(KITS), default='customer'); s.add_argument('--kit')
    s.add_argument('--dump-cap', type=float, default=15)
    s.add_argument('--heads-up', choices=['off', 'keep'], default='off')
    s = sub.add_parser('status'); s.add_argument('out')
    s = sub.add_parser('words'); s.add_argument('output'); s.add_argument('capture'); s.add_argument('--reasons')
    s.add_argument('--column', default='Hindi string')
    s = sub.add_parser('diff'); s.add_argument('old'); s.add_argument('new')
    s.add_argument('--prefix', action='append'); s.add_argument('--amends', action='append')
    s.add_argument('--min-px', type=int, default=100); s.add_argument('--top-dp', type=float, default=52)
    s = sub.add_parser('merge'); s.add_argument('src'); s.add_argument('dst'); s.add_argument('ids', nargs='+')
    s.add_argument('--apk'); s.add_argument('--marker')
    s = sub.add_parser('kill'); s.add_argument('pkg'); s.add_argument('--mode', choices=['process', 'force-stop'], default='process')
    s.add_argument('--tries', type=int, default=3); s.add_argument('--no-home', action='store_true')
    s = sub.add_parser('burst'); s.add_argument('points', nargs='+'); s.add_argument('--times', type=int, default=1)
    s.add_argument('--gap-ms', type=int, default=0); s.add_argument('--shot'); s.add_argument('--within', type=float)
    a = p.parse_args(argv)
    return {'plan': cmd_plan, 'run': cmd_run, 'time': cmd_time, 'merge': cmd_merge, 'kill': cmd_kill, 'burst': cmd_burst,
            'status': cmd_status, 'words': cmd_words, 'diff': cmd_diff}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
