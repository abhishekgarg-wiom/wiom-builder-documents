#!/usr/bin/env python3
"""build_storyboard.py: build the Gate W·V page from a run's storyboard.json, or the quick-first-idea page
(S1c) from a run's first_idea.json.

    python3 -I build_storyboard.py <run>/storyboard.json [--run <run dir>] [--out <run>/STORYBOARD.html]
                                   [--md <run>/STORYBOARD.md] [--png <dir>] [--picks DD-1=c,DD-6=a] [--no-shrink]

What it does, in order:
  1. checks the file's structure (storyboard-format.md §3): parts, screens, steps, decisions, picks, images;
  2. embeds each capture it names (paths relative to the run dir), shrunk to 540 px wide JPEG with `sips`
     when the machine has it, so the page is one file;
  3. writes the page from kit/storyboard.html, and STORYBOARD.md, the readable listing the pass-F lanes read;
  4. with --png, exports every phone step as a 360 x 800 PNG through headless Chrome, under the locked picks
     (or the recommendations, or --picks), for flow-prototype's "Built vs storyboard" overlays at Gate F.

A first idea ("format": "first-idea/1", storyboard-format.md §8) is built the same way into FIRST_IDEA.html and
FIRST_IDEA.md: kit screens only (it is drawn before today's app is read, so no captures), every step cites the PRD
items it shows, and every case the PRD needs points at the journey that plays it or at the open question it waits on.

It checks structure only. Whether the storyboard draws the confirmed workflow is `s2dcheck.py storyboard`.
Exit 0 when built, 1 on a structure error (nothing is written). Python 3, standard library only.
"""
import argparse
import base64
import datetime as dt
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent
TEMPLATE = KIT / 'storyboard.html'

PARTS = {'title', 'text', 'link', 'card', 'status', 'badge', 'note', 'list', 'radios', 'choices', 'field', 'row',
         'notice', 'summary', 'tile', 'header', 'door', 'buttons', 'gap'}
TONES = {'positive', 'warning', 'info', 'critical', 'neutral', 'brand'}
TAGS = {'new', 'extends', 'shipped'}
ICONS = {'hub', 'server', 'person', 'clock'}
STATUS = re.compile(r'^(DRAFT (v\d+)|LOCKED (v\d+) by .+, \d{4}-\d\d-\d\d \d\d:\d\d)$')
FI_STATUS = re.compile(r'^FIRST IDEA (v\d+)$')
FI_FLOW = re.compile(r'^(HF|UC)-(\d+)$')
HEX = re.compile(r'^#[0-9A-Fa-f]{6}$')
CHROME = ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
          '/Applications/Chromium.app/Contents/MacOS/Chromium',
          'google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome')


def check(d, run):
    """Return a list of structure errors; empty means the page can be built."""
    errs = []
    e = errs.append
    fi = d.get('format') == 'first-idea/1'
    if d.get('format') not in ('storyboard/1', 'first-idea/1'):
        e('"format" must be "storyboard/1" (the Review 1 page) or "first-idea/1" (the quick first idea)')
    ver = d.get('version', '')
    if not re.fullmatch(r'v\d+', ver or ''):
        e('"version" must be v<n>')
    if fi:
        mf = FI_STATUS.match(d.get('status', '') or '')
        if not mf:
            e('"status" must be "FIRST IDEA v<n>" (a first idea is never locked)')
        elif mf.group(1) != ver:
            e(f'"status" names {mf.group(1)} but "version" is {ver}')
        locked = False
        if d.get('copy') != 'draft':
            e('"copy" must be "draft": every word in a first idea is a placeholder')
        for k in ('slug', 'title', 'app', 'problem', 'task'):
            if not d.get(k):
                e(f'"{k}" is missing')
        g = d.get('goal') or {}
        if not g.get('what'):
            e('"goal" needs "what": the number or outcome the PRD wants to move, in its words')
        if not d.get('users'):
            e('"users" is empty: who meets this, and in what moment')
        for i, u in enumerate(d.get('users') or []):
            if not u.get('who') or not u.get('moment'):
                e(f'user {i + 1}: needs "who" and "moment"')
    else:
        m = STATUS.match(d.get('status', '') or '')
        if not m:
            e('"status" must be "DRAFT v<n>" or "LOCKED v<n> by <name>, <YYYY-MM-DD HH:MM>"')
        elif (m.group(2) or m.group(3)) != ver:
            e(f'"status" names {m.group(2) or m.group(3)} but "version" is {ver}')
        locked = bool(m and m.group(3))
        if d.get('copy') not in ('draft', 'final'):
            e('"copy" must be "draft" (every string a draft until F7) or "final"')
        for k in ('slug', 'title', 'workflow', 'app'):
            if not d.get(k):
                e(f'"{k}" is missing')
        if not re.fullmatch(r'v\d+(\.r\d+)?', d.get('workflow', '') or ''):
            e('"workflow" must be the workflow version it draws, v<n> or v<n>.r<k>')

    images = d.get('images') or {}
    if fi and images:
        e('a first idea is drawn from the PRD alone, before today\'s app is read: "images" must be empty')
    for k, p in images.items():
        if not re.fullmatch(r'[a-z0-9_-]+', k):
            e(f'image id "{k}": lowercase letters, digits, - and _ only')
        if not (run / p).is_file():
            e(f'image "{k}": {p} not found under {run}')

    decs = d.get('decisions') or []
    opts = {}
    for x in decs:
        did = x.get('id', '')
        if not re.fullmatch(r'FD-\d+' if fi else r'DD-\d+', did):
            e(f'decision "{did}": id must be ' + ('FD-<n> (a first-idea direction; DD- numbers belong to the workflow)' if fi else 'DD-<n>'))
            continue
        if did in opts:
            e(f'{did}: listed twice')
        if x.get('board') is False:
            if not x.get('no_board'):
                e(f'{did}: "board": false needs "no_board", why there is nothing to see')
            opts[did] = {x.get('rec')}
            continue
        ks = [o.get('k') for o in x.get('options') or []]
        if len(ks) < 2:
            e(f'{did}: a board needs at least two options')
        if x.get('rec') not in ks:
            e(f'{did}: "rec" ({x.get("rec")}) is not one of its options')
        opts[did] = set(ks)

    def when_ok(w, where):
        if w is None:
            return
        if not isinstance(w, dict):
            e(f'{where}: "when" must map DD ids to an option letter or a list of them')
            return
        for dd, v in w.items():
            for letter in (v if isinstance(v, list) else [v]):
                if dd not in opts:
                    e(f'{where}: "when" names {dd}, which is not in "decisions"')
                elif letter not in opts[dd]:
                    e(f'{where}: "when" names {dd} ({letter}), not one of its options')

    screens = d.get('screens') or {}

    def walk(ps, where, keys):
        for i, p in enumerate(ps or []):
            w = f'{where} part {i + 1}'
            t = p.get('type')
            if t not in PARTS:
                e(f'{w}: unknown part type "{t}" (kit/PARTS.md)')
                continue
            when_ok(p.get('when'), w)
            if p.get('key'):
                keys.add(p['key'])
            if 'tone' in p and p['tone'] not in TONES:
                e(f'{w}: tone "{p["tone"]}" not one of {sorted(TONES)}')
            for st in (p.get('status'),) if isinstance(p.get('status'), dict) else ():
                if st.get('tone') not in TONES:
                    e(f'{w}: status tone "{st.get("tone")}" not one of {sorted(TONES)}')
            if t == 'card':
                walk(p.get('parts'), w, keys)
            if t in ('list', 'radios', 'choices', 'buttons'):
                if not p.get('items'):
                    e(f'{w}: "{t}" needs "items"')
                for j, it in enumerate(p.get('items') or []):
                    when_ok(it.get('when'), f'{w} item {j + 1}')
                    if it.get('key'):
                        keys.add(it['key'])
            if t in ('title', 'text', 'link', 'status', 'badge', 'note', 'door') and not p.get('text'):
                e(f'{w}: "{t}" needs "text"')

    def screen_keys(sid, seen=()):
        s = screens.get(sid) or {}
        keys = set()
        walk(s.get('body'), f'screen {sid}', keys)
        for j, b in enumerate(s.get('bottom') or []):
            when_ok(b.get('when'), f'screen {sid} bottom {j + 1}')
            if b.get('key'):
                keys.add(b['key'])
        for o in (s.get('overlays') or []) + (s.get('inserts') or []):
            if o.get('key'):
                keys.add(o['key'])
            walk(o.get('parts'), f'screen {sid} overlay/insert', keys)
        sh = s.get('sheet')
        if sh:
            walk(sh.get('parts'), f'screen {sid} sheet', keys)
            for b in sh.get('buttons') or []:
                if b.get('key'):
                    keys.add(b['key'])
        if s.get('surface') == 'push':
            for it in (s.get('push') or {}).get('items') or []:
                if it.get('key'):
                    keys.add(it['key'])
        return keys

    for sid, s in screens.items():
        w = f'screen {sid}'
        if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', sid):
            e(f'{w}: id must be lowercase letters, digits and -')
        if s.get('tag') not in TAGS:
            e(f'{w}: "tag" must be one of {sorted(TAGS)}')
        if not s.get('name'):
            e(f'{w}: "name" is missing')
        kinds = [k for k in ('capture', 'sheet') if s.get(k)] + (['push'] if s.get('surface') == 'push' else [])
        kit = bool(s.get('body') or s.get('top_bar') or s.get('bottom'))
        if len(kinds) > 1 or (kinds and kit):
            e(f'{w}: one of "capture", "sheet", "surface": "push" or a kit body, not several')
        if not kinds and not kit:
            e(f'{w}: draws nothing (no capture, sheet, push or body)')
        if fi and s.get('tag') not in ('new', 'extends'):
            e(f'{w}: a first idea draws only "new" or "extends" screens, from the kit')
        if fi and s.get('capture'):
            e(f'{w}: a first idea draws every screen from the kit, never on a capture')
        elif s.get('capture'):
            if s['capture'] not in images:
                e(f'{w}: capture "{s["capture"]}" is not in "images"')
            if s.get('tag') == 'new':
                e(f'{w}: a new screen is drawn from the kit, never on a capture')
            for o in s.get('overlays') or []:
                if not all(isinstance(o.get(c), (int, float)) for c in ('x', 'y', 'w', 'h')):
                    e(f'{w}: every overlay needs numeric x, y, w, h (CSS px on the 360-wide screen)')
                if 'bg' in o and not HEX.match(o['bg']):
                    e(f'{w}: overlay "bg" must be #RRGGBB, read from the capture')
                when_ok(o.get('when'), f'{w} overlay')
            ys = [o.get('y') for o in s.get('inserts') or []]
            if not all(isinstance(y, (int, float)) and 0 < y < 800 for y in ys):
                e(f'{w}: every insert needs a numeric "y" between 0 and 800')
            for o in s.get('inserts') or []:
                when_ok(o.get('when'), f'{w} insert')
        elif not fi and s.get('tag') in ('extends', 'shipped') and not s.get('no_capture'):
            e(f'{w}: a shipped screen is drawn on its capture, or carries "no_capture": <reason>')
        if s.get('sheet') and s['sheet'].get('over') not in screens:
            e(f'{w}: sheet "over" names {s["sheet"].get("over")}, which is not a screen')
        if s.get('progress') and not (isinstance(s['progress'], list) and len(s['progress']) == 2):
            e(f'{w}: "progress" is [step, of]')

    flows = d.get('flows') or []
    if not flows:
        e('"flows" is empty')
    seen_steps = set()
    for f in flows:
        fid = f.get('id', '')
        if fi:
            fm2 = FI_FLOW.match(fid)
            fm = fm2 and re.fullmatch(r'\w+-(\d+)', fid)
            pre = fm2.group(1).lower() if fm2 else ''
        else:
            fm = re.fullmatch(r'HF-(\d+)', fid)
            pre = 'hf'
        if not fm:
            e(f'flow "{fid}": id must be ' + ('HF-<n> (a main journey) or UC-<n> (an unusual case)' if fi else 'HF-<n>'))
            continue
        if not f.get('title'):
            e(f'{fid}: "title" is missing')
        steps = f.get('steps') or []
        if not steps:
            e(f'{fid}: no steps')
        for st in steps:
            sid = st.get('id', '')
            w = f'{fid} step {sid}'
            sm = re.match(rf'^{pre}(\d+)-[a-z0-9][a-z0-9-]*$', sid)
            if not sm or sm.group(1) != fm.group(1):
                e(f'{w}: step id must start "{pre}{fm.group(1)}-"')
            if sid in seen_steps:
                e(f'{w}: step id used twice')
            seen_steps.add(sid)
            when_ok(st.get('when'), w)
            if bool(st.get('screen')) == bool(st.get('event')):
                e(f'{w}: a step has a "screen" or an "event", one of them')
                continue
            if st.get('event'):
                ev = st['event']
                if ev.get('icon') not in ICONS:
                    e(f'{w}: event icon must be one of {sorted(ICONS)}')
                if not ev.get('head') or not ev.get('text'):
                    e(f'{w}: event needs "head" and "text"')
                continue
            if st['screen'] not in screens:
                e(f'{w}: screen "{st["screen"]}" is not in "screens"')
                continue
            if not st.get('cap') or not st.get('act'):
                e(f'{w}: a screen step needs "cap" (what the user meets) and "act" (what they do)')
            if fi:
                if not st.get('prd') or not all(isinstance(x, str) and x.strip() for x in st['prd']):
                    e(f'{w}: "prd" lists the PRD_TRACE ids this step shows (a first idea has no workflow yet)')
            elif not all(re.fullmatch(r'S-\d+', x) for x in st.get('s') or ['?']):
                e(f'{w}: "s" lists the workflow S- ids this step shows')
            tap = st.get('tap', screens[st['screen']].get('tap'))
            if tap and tap not in screen_keys(st['screen']):
                e(f'{w}: "tap" is "{tap}", but screen {st["screen"]} has no part with that key')

    for x in decs:
        for o in x.get('options') or []:
            for sid in o.get('show') or []:
                if sid not in screens:
                    e(f'{x.get("id")} ({o.get("k")}): shows {sid}, which is not a screen')
            if x.get('board') is not False and not o.get('show'):
                e(f'{x.get("id")} ({o.get("k")}): an option on a board shows at least one screen')

    for i, fl in enumerate(d.get('flags') or []):
        if not re.fullmatch(r'SB-[A-Z][A-Z-]*', fl.get('id', '') or '') or not fl.get('text') or not fl.get('owner'):
            e(f'flag {i + 1}: needs "id" (SB-<CODE>), "text" and "owner"')
    if fi:
        qids = set()
        for i, q in enumerate(d.get('questions') or []):
            qid = q.get('id', '')
            if not re.fullmatch(r'PRD-\d+', qid):
                e(f'question {i + 1}: id must be the PRD-<n> it is in PRD_TRACE.md or PRD_CRITIQUE.md')
            if qid in qids:
                e(f'{qid}: listed twice')
            qids.add(qid)
            if q.get('big') not in (None, True, False):
                e(f'{qid}: "big" is true or absent')
            if not q.get('text') or not q.get('who'):
                e(f'{qid or "question " + str(i + 1)}: needs "text" and "who" (the person who can answer)')
        nbig = sum(1 for q in d.get('questions') or [] if q.get('big'))
        if nbig > 5:
            e(f'{nbig} questions marked "big": at most 5 (the ones that change the solution most); the rest fold away on the page')
        fids = {f.get('id') for f in flows}
        used = set()
        if not d.get('cases'):
            e('"cases" is empty: every case the PRD needs, each pointing at the journey that plays it or the question it waits on')
        for i, c in enumerate(d.get('cases') or []):
            w = f'case {i + 1} ("{(c.get("case") or "")[:40]}")'
            if not c.get('case') or not c.get('gets'):
                e(f'{w}: needs "case" (the situation) and "gets" (what the user should get)')
            if not isinstance(c.get('prd'), list):
                e(f'{w}: "prd" lists the PRD_TRACE ids it comes from ([] when the PRD is silent)')
            if not c.get('flow') and not c.get('q'):
                e(f'{w}: points at nothing: give "flow" (the journey that plays it) or "q" (the question it waits on)')
            if c.get('flow') and c['flow'] not in fids:
                e(f'{w}: "flow" is {c["flow"]}, which is not in "flows"')
            if c.get('q') and c['q'] not in qids:
                e(f'{w}: "q" is {c["q"]}, which is not in "questions"')
            if c.get('prd') == [] and not c.get('q'):
                e(f'{w}: the PRD is silent on it, so it needs "q", the question for the PRD owner')
            used.add(c.get('flow'))
        for fid in sorted(x for x in fids - used if x):
            e(f'{fid}: no case points at it (every journey is there to play a case)')
    if locked:
        picks = d.get('picks') or {}
        for x in decs:
            if x.get('board') is not False and picks.get(x.get('id')) not in opts.get(x.get('id'), set()):
                e(f'LOCKED, but "picks" has no option for {x.get("id")} (the RULING lines give it)')
    return errs


def trace_gaps(d, trace):
    """Every app-facing row of PRD_TRACE.md §1 (App not Backend, Hub or —; Shows not NONE) is cited by a case."""
    try:
        text = trace.read_text(encoding='utf-8')
    except OSError as x:
        return [f'--trace: cannot read {trace}: {x}']
    cited = {i for c in d.get('cases') or [] for i in c.get('prd') or []}
    head, gaps = None, []
    for ln in text.split('## §2')[0].splitlines():
        if not ln.startswith('|'):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if head is None:
            head = cells
            continue
        if set(''.join(cells)) <= set('-: '):
            continue
        row = dict(zip(head, cells))
        if row.get('App') in ('Backend', 'Hub', '—', '-', '') or row.get('Shows') == 'NONE':
            continue
        if row.get('ID') and row['ID'] not in cited:
            gaps.append(f'trace row {row["ID"]} is app-facing ({row.get("App")}, {row.get("Shows")}) but no case cites it')
    return gaps


def shrink(path, tmp):
    """540-wide JPEG through macOS sips when present; else the file as it is."""
    if shutil.which('sips') is None:
        return path.read_bytes(), 'png' if path.suffix.lower() == '.png' else 'jpeg'
    out = Path(tmp) / (path.stem + '.jpg')
    r = subprocess.run(['sips', '--resampleWidth', '540', '-s', 'format', 'jpeg', '-s', 'formatOptions', '82',
                        str(path), '--out', str(out)], capture_output=True)
    if r.returncode or not out.exists():
        return path.read_bytes(), 'png' if path.suffix.lower() == '.png' else 'jpeg'
    return out.read_bytes(), 'jpeg'


def listing(d):
    """STORYBOARD.md: the readable listing of storyboard.json that the pass-F lanes read."""
    nb = sum(1 for x in d.get('decisions') or [] if x.get('board') is not False)
    L = [f'# Storyboard — {d["slug"]}',
         f'> **In plain words** · The draft screens of the solution, as a list: what the user sees on each screen of each main journey.',
         f'> - **What it says:** {len(d["flows"])} main journeys on {len(d["screens"])} screens, with {nb} choices drawn as screens.',
         '> - **What you need to do:** nothing here. Review the screens on the page you were sent; this list is for the agent\'s helpers.', '',
         f'Status: {d["status"]}',
         f'Workflow drawn: {d["workflow"]} · App: {d["app"]} · Copy: {d["copy"]} · Builder: {d.get("builder", "")}',
         f'Generated from `storyboard.json` by build_storyboard.py. Do not edit this file; edit storyboard.json and rebuild.', '']
    # After the lock, list only what the locked picks show (test 6: lanes misread a send button drawn for the
    # unpicked option); before it, every part carries its "only when" condition.
    locked = d['status'].startswith('LOCKED') and bool(d.get('picks'))
    picks = d.get('picks') or {}

    def holds(w):
        return not locked or not w or all(picks.get(dd) in (v if isinstance(v, list) else [v]) for dd, v in w.items())

    def only(w):
        return '' if locked or not w else ' (only when ' + ', '.join(f'{k} {"/".join(v) if isinstance(v, list) else v}' for k, v in w.items()) + ')'

    if d.get('picks'):
        L += ['Locked picks: ' + ', '.join(f'{k} ({v})' for k, v in sorted(d['picks'].items())), '']
    if locked:
        L += ['Listed under the locked picks only: steps and parts drawn for the other options are left out '
              '(storyboard.json keeps them).', '']
    L += ['## §1 Decisions drawn', '', '| DD | Board | Options | Recommendation | Screens per option |', '|---|---|---|---|---|']
    for x in d.get('decisions') or []:
        if x.get('board') is False:
            L.append(f'| {x["id"]} | no — {x.get("no_board", "")} | — | ({x.get("rec")}) | — |')
        else:
            L.append(f'| {x["id"]} | yes | ' + '; '.join(f'({o["k"]}) {o.get("name", "")}' for o in x['options'])
                     + f' | ({x["rec"]}) | ' + '; '.join(f'({o["k"]}) {", ".join(o.get("show", []))}' for o in x['options']) + ' |')
    L += ['', '## §2 Happy flows', '']
    for f in d['flows']:
        L += [f'### {f["id"]} · {f.get("title", "")}', '', f.get('ends', ''), '',
              '| # | Step | S- ids | Screen | Kind | What the user meets | What they do | Only when |', '|---|---|---|---|---|---|---|---|']
        n = 0
        for st in f['steps']:
            if not holds(st.get('when')):
                continue
            when = ', '.join(f'{k} ({"/".join(v) if isinstance(v, list) else v})' for k, v in (st.get('when') or {}).items())
            if st.get('event'):
                L.append(f'| — | {st["id"]} | — | outside the app | event | {st["event"].get("head", "")}: {st["event"].get("text", "")} | — | {when} |')
                continue
            n += 0 if st.get('door') else 1
            sc = d['screens'].get(st['screen'], {})
            L.append(f'| {"or" if st.get("door") else n} | {st["id"]} | {", ".join(st.get("s", []))} | `{st["screen"]}` {sc.get("name", "")} | '
                     f'{sc.get("tag", "")} | {st.get("cap", "")} | {st.get("act", "")} | {when} |')
        L.append('')
    L += ['## §3 Screens and their parts', '',
          'Part order is the order on the screen, top to bottom. Every string is a ' + ('**draft**' if d['copy'] == 'draft' else 'string') + '.', '']

    def outline(ps, depth=0):
        out = []
        for p in ps or []:
            if not holds(p.get('when')):
                continue
            pad = '  ' * depth
            when = only(p.get('when'))
            key = f' [key {p["key"]}]' if p.get('key') else ''
            text = p.get('text') or p.get('title') or p.get('label') or ''
            out.append(f'{pad}- {p["type"]}{(" " + p["tone"]) if p.get("tone") else ""}: {text}{key}{when}')
            if p.get('status'):
                out.append(f'{pad}  - status {p["status"].get("tone")}: {p["status"].get("text")}')
            for it in p.get('items') or []:
                if not holds(it.get('when')):
                    continue
                it_when = only(it.get('when'))
                out.append(f'{pad}  - {it.get("title") or it.get("text") or ""}{(" — " + it["meta"]) if it.get("meta") else ""}'
                           f'{" [on]" if it.get("on") else ""}{(" [key " + it["key"] + "]") if it.get("key") else ""}{it_when}')
            out += outline(p.get('parts'), depth + 1)
        return out

    for sid, s in d['screens'].items():
        L += [f'### `{sid}` · {s.get("name", "")} · {s.get("tag")}', '']
        if s.get('capture'):
            L.append(f'Drawn on the capture `{d["images"][s["capture"]]}`.')
            for o in sorted(s.get('inserts') or [], key=lambda o: o.get('y', 0)):
                if not holds(o.get('when')):
                    continue
                L.append(f'- inserted at y {o["y"]}' + only(o.get('when')) + ':')
                L += ['  ' + x for x in outline(o.get('parts'))]
            for o in s.get('overlays') or []:
                if not holds(o.get('when')):
                    continue
                L.append(f'- laid over x {o["x"]} y {o["y"]} w {o["w"]} h {o["h"]}' + only(o.get('when')) + ':')
                L += ['  ' + x for x in outline(o.get('parts'))]
        elif s.get('no_capture'):
            L.append(f'No capture: {s["no_capture"]}')
        if s.get('surface') == 'push':
            for it in (s.get('push') or {}).get('items') or []:
                L.append(f'- notification: {it.get("app", "")} · {it.get("title", "")} · {it.get("body", "")}{" (other app, context)" if it.get("dim") else ""}')
        if s.get('top_bar'):
            L.append(f'- top bar: {s["top_bar"].get("title", "")}')
        if s.get('progress'):
            L.append(f'- progress: {s["progress"][0]} of {s["progress"][1]}')
        L += outline(s.get('body'))
        for b in s.get('bottom') or []:
            if holds(b.get('when')):
                L.append(f'- bottom button {b.get("kind", "secondary")}: {b.get("text", "")}' + (f' [key {b["key"]}]' if b.get('key') else '') + only(b.get('when')))
        if s.get('sheet'):
            sh = s['sheet']
            L.append(f'- sheet over `{sh["over"]}`: {sh.get("title", "")}')
            L += [f'  - {x}' for x in sh.get('lines') or []]
            L += ['  ' + x for x in outline(sh.get('parts'))]
            L += [f'  - button {b.get("kind", "secondary")}: {b.get("text", "")}' + only(b.get('when'))
                  for b in sh.get('buttons') or [] if holds(b.get('when'))]
        L.append('')
    L += ['## §4 Flags', '']
    L += [f'- {fl["id"]}{(" " + fl["step"]) if fl.get("step") else ""} — {fl["text"]} — owner: {fl["owner"]}' for fl in d.get('flags') or []] or ['None.']
    L.append('')
    if d.get('changes'):
        L += ['## §5 Changes by version', '', '| Version | Step | What changed | Why |', '|---|---|---|---|']
        L += [f'| {c.get("version", "")} | {c.get("step", "")} | {c.get("what", "")} | {c.get("why", "")} |' for c in d['changes']]
        L.append('')
    return '\n'.join(L)


def listing_fi(d):
    """FIRST_IDEA.md: the readable listing of first_idea.json, read by the workflow and storyboard agents."""
    nq = len(d.get('questions') or [])
    L = [f'# First idea — {d["slug"]}',
         f'> **In plain words** · The quick first idea, as a list: what the PRD asks for, every case it needs, and what it doesn\'t answer yet.',
         f'> - **What it says:** {len(d["cases"])} cases, {len(d["flows"])} journeys to try; {nq} question{"" if nq == 1 else "s"} still open.',
         '> - **What you need to do:** nothing. Try the page you were sent; reply only if you want to steer.', '',
         f'Status: {d["status"]} · App: {d["app"]} · Builder: {d.get("builder", "")}',
         'A first idea from the PRD alone, before today\'s app was read. Binds nothing; never a ruling.',
         'Generated from `first_idea.json` by build_storyboard.py. Do not edit this file; edit first_idea.json and rebuild.', '',
         '## §1 The brief', '', f'- Problem: {d["problem"]}', f'- Task: {d["task"]}',
         f'- Goal: {d["goal"]["what"]}' + (f' (target: {d["goal"]["target"]})' if d['goal'].get('target') else '')]
    L += [f'- User: {u["who"]}: {u["moment"]}' for u in d['users']]
    L += ['', '## §2 Cases the PRD needs', '', '| # | Case | What the user should get | PRD | Played in | Waits on |', '|---|---|---|---|---|---|']
    L += [f'| {i} | {c["case"]} | {c["gets"]} | {", ".join(c["prd"]) or "PRD-SILENT"} | {c.get("flow") or "—"} | {c.get("q") or "—"} |'
          for i, c in enumerate(d['cases'], 1)]
    L += ['', '## §3 Questions the PRD does not answer yet', '', '| ID | Question | Why it matters | Who can answer | Our guess meanwhile |', '|---|---|---|---|---|']
    L += [f'| {q["id"]} | {q["text"]} | {q.get("why", "")} | {q["who"]} | {q.get("guess", "—")} |' for q in d.get('questions') or []] or ['None.']
    L += ['', '## §4 Where it could go different ways', '', '| ID | Question | Options | Suggested | Why |', '|---|---|---|---|---|']
    L += [f'| {x["id"]} | {x.get("question", "")} | ' + '; '.join(f'({o["k"]}) {o.get("name", "")}' for o in x.get('options') or [])
          + f' | ({x.get("rec")}) | {x.get("because", x.get("why", ""))} |' for x in d.get('decisions') or []] or ['None.']
    L += ['', '## §5 Journeys and cases, step by step', '']
    for f in d['flows']:
        L += [f'### {f["id"]} · {f.get("title", "")}', '', f.get('ends', ''), '',
              '| Step | PRD | Screen | What the user meets | What they do | Only when |', '|---|---|---|---|---|---|']
        for st in f['steps']:
            when = ', '.join(f'{k} ({"/".join(v) if isinstance(v, list) else v})' for k, v in (st.get('when') or {}).items())
            if st.get('event'):
                L.append(f'| {st["id"]} | — | outside the app | {st["event"].get("head", "")}: {st["event"].get("text", "")} | — | {when} |')
            else:
                L.append(f'| {st["id"]} | {", ".join(st.get("prd", []))} | `{st["screen"]}` {d["screens"].get(st["screen"], {}).get("name", "")} | '
                         f'{st.get("cap", "")} | {st.get("act", "")} | {when} |')
        L.append('')
    L += ['## §6 What the run checks next in today\'s app', '']
    L += [f'- {x}' for x in d.get('next') or []] or ['- (none listed)']
    L.append('')
    return '\n'.join(L)


def find_chrome():
    for c in CHROME:
        p = Path(c)
        if p.is_absolute() and p.exists():
            return str(p)
        w = shutil.which(c)
        if w:
            return w
    return None


def export_png(page_html, steps, outdir):
    chrome = find_chrome()
    if not chrome:
        print('  png: no Chrome or Chromium found; skipped (flow-prototype links the page instead)')
        return 0
    outdir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        wrap = Path(tmp) / 'page.html'
        wrap.write_text('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=360">'
                        '</head><body>' + page_html + '</body></html>', encoding='utf-8')
        n = 0
        for sid in steps:
            out = outdir / f'{sid}.png'
            subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=360,800',
                            '--virtual-time-budget=6000', f'--user-data-dir={tmp}/profile', f'--screenshot={out}',
                            wrap.as_uri() + f'#only-{sid}'], capture_output=True, timeout=90)
            n += out.exists()
        print(f'  png: {n} of {len(steps)} screens written to {outdir}')
        return n


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('storyboard')
    ap.add_argument('--run')
    ap.add_argument('--out')
    ap.add_argument('--md')
    ap.add_argument('--png')
    ap.add_argument('--picks', help='DD-1=c,DD-6=a: the picks the PNGs are drawn with (default: locked picks, else the recommendations)')
    ap.add_argument('--no-shrink', action='store_true')
    ap.add_argument('--trace', help='PRD_TRACE.md: for a first idea, check every app-facing trace row is in a case')
    a = ap.parse_args(argv)
    src = Path(a.storyboard).resolve()
    run = Path(a.run).resolve() if a.run else src.parent
    try:
        d = json.loads(src.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError) as x:
        print(f'storyboard: cannot read {src}: {x}')
        return 1
    errs = check(d, run)
    if a.trace and d.get('format') == 'first-idea/1':
        errs += trace_gaps(d, Path(a.trace))
    if errs:
        for x in errs:
            print(f'  FAIL: {x}')
        print(f'build_storyboard: FAIL ({len(errs)} lines); nothing written')
        return 1
    data = dict(d)
    with tempfile.TemporaryDirectory() as tmp:
        imgs = {}
        for k, p in (d.get('images') or {}).items():
            raw, kind = (run / p).read_bytes(), ('png' if p.lower().endswith('.png') else 'jpeg')
            if not a.no_shrink:
                raw, kind = shrink(run / p, tmp)
            imgs[k] = f'data:image/{kind};base64,' + base64.b64encode(raw).decode()
        data['images'] = imgs
    if a.picks:
        data['png_picks'] = dict(x.split('=', 1) for x in a.picks.split(',') if '=' in x)
    blob = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    page = TEMPLATE.read_text(encoding='utf-8')
    fi = d.get('format') == 'first-idea/1'
    if fi and a.png:
        print('build_storyboard: --png is for the locked storyboard, not a first idea')
        return 1
    fills = {'{{TITLE}}': html.escape(f'{d["title"]} · First idea' if fi else f'{d["title"]} Storyboard'), '{{STATUS}}': html.escape(d['status']),
             '{{GENERATED_AT}}': dt.datetime.now().strftime('%Y-%m-%d %H:%M')}
    for k, v in fills.items():
        page = page.replace(k, v)
    page = page.replace('{{DATA}}', blob)
    left = re.findall(r'\{\{[A-Z_]+\}\}', page.replace(blob, ''))
    if left:
        print(f'build_storyboard: FAIL; placeholders left: {sorted(set(left))}')
        return 1
    stem = 'FIRST_IDEA' if fi else 'STORYBOARD'
    out = Path(a.out).resolve() if a.out else run / f'{stem}.html'
    md = Path(a.md).resolve() if a.md else run / f'{stem}.md'
    out.write_text(page, encoding='utf-8')
    md.write_text((listing_fi(d) if fi else listing(d)) + '\n', encoding='utf-8')
    picks = {x['id']: x.get('rec') for x in d.get('decisions') or []}
    picks.update(d.get('picks') or {})
    picks.update(data.get('png_picks') or {})

    def holds(w):
        return not w or all(picks.get(dd) in (v if isinstance(v, list) else [v]) for dd, v in w.items())

    steps = [s['id'] for f in d['flows'] for s in f['steps'] if s.get('screen') and holds(s.get('when'))]
    print(f'  page: {out} ({len(page.encode()) / 1e6:.2f} MB) · listing: {md}')
    print(f'  {len(d["flows"])} flows, {len(steps)} screen steps, {len(d["screens"])} screens, '
          f'{sum(1 for x in d.get("decisions") or [] if x.get("board") is not False)} boards'
          + (f', {len(d["cases"])} cases, {len(d.get("questions") or [])} open questions' if fi else ''))
    if a.png:
        export_png(page, steps, Path(a.png).resolve())
    print('build_storyboard: BUILT')
    return 0


if __name__ == '__main__':
    sys.exit(main())
