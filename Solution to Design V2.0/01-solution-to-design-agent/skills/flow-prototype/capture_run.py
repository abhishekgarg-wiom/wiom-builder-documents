#!/usr/bin/env python3
"""capture_run.py: run the apk-handoff kit's capture.py without babysitting it (F9 / E9).

The kit (capture.py, copied with the builders) stays unchanged: this wrapper only calls its CLI
(`capture.py run FLOW OUT --from STEP` and `capture.py nodes`) and adb.

  capture_run.py plan FLOW.json                          the groups and segments a run would use (no emulator)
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
        UI dumps: every `uiautomator dump` is stopped after --dump-cap seconds (default 15). A loader step
        ("loading": true, or "then_wait": 0 on the step or one of its actions) keeps its PNG but gets no UI dump,
        and the next step's tap skips the dump of the loader when it taps by "bounds" or "xy" (test 6: a dump
        waits for an idle screen, so a skeleton cost about 6 minutes a step).
  capture_run.py time FLOW.json OUT_DIR [--group N | --step ID] [run options]
        Dry run on the emulator: walk one group (default: the first with a loader) into a throwaway OUT_DIR
        and print the seconds each step took, plus the whole flow's time at that pace.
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

Python 3, standard library only.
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
    return 0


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


def mark_no_dump(out, ids):
    """Note in OUT/flow.json that these screens have a PNG but no UI dump (merge accepts their empty xml)."""
    p = Path(out) / 'flow.json'
    if not p.exists():
        return
    rec = read_json(p)
    for i in ids:
        if i in rec.get('screens', {}):
            rec['screens'][i]['dump'] = NO_DUMP
    write_json(p, rec)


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
    t0 = time.time()
    blocked, attempted, summary = [], set(), []
    for gi, (s, e) in enumerate(groups(steps)):
        if e <= first:
            continue
        part = steps[max(s, first):e]
        attempted |= {x['id'] for x in part}
        while part:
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
    s = sub.add_parser('plan'); s.add_argument('flow')
    s = sub.add_parser('run'); s.add_argument('flow'); s.add_argument('out')
    s.add_argument('--from', dest='start'); s.add_argument('--resume', action='store_true')
    s.add_argument('--retries', type=int, default=0); s.add_argument('--stall', type=int, default=240)
    s.add_argument('--checkpoints', action='store_true')
    s.add_argument('--app', choices=sorted(KITS), default='customer'); s.add_argument('--kit')
    s.add_argument('--dump-cap', type=float, default=15)
    s = sub.add_parser('time'); s.add_argument('flow'); s.add_argument('out')
    s.add_argument('--group', type=int); s.add_argument('--step')
    s.add_argument('--retries', type=int, default=0); s.add_argument('--stall', type=int, default=240)
    s.add_argument('--app', choices=sorted(KITS), default='customer'); s.add_argument('--kit')
    s.add_argument('--dump-cap', type=float, default=15)
    s = sub.add_parser('merge'); s.add_argument('src'); s.add_argument('dst'); s.add_argument('ids', nargs='+')
    s.add_argument('--apk'); s.add_argument('--marker')
    s = sub.add_parser('kill'); s.add_argument('pkg'); s.add_argument('--mode', choices=['process', 'force-stop'], default='process')
    s.add_argument('--tries', type=int, default=3); s.add_argument('--no-home', action='store_true')
    s = sub.add_parser('burst'); s.add_argument('points', nargs='+'); s.add_argument('--times', type=int, default=1)
    s.add_argument('--gap-ms', type=int, default=0); s.add_argument('--shot'); s.add_argument('--within', type=float)
    a = p.parse_args(argv)
    return {'plan': cmd_plan, 'run': cmd_run, 'time': cmd_time, 'merge': cmd_merge, 'kill': cmd_kill, 'burst': cmd_burst}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
