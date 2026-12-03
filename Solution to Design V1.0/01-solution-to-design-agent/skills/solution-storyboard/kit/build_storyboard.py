#!/usr/bin/env python3
"""build_storyboard.py: build the Gate W·V page from a run's storyboard.json.

    python3 -I build_storyboard.py <run>/storyboard.json [--run <run dir>] [--out <run>/STORYBOARD.html]
                                   [--md <run>/STORYBOARD.md] [--png <dir>] [--picks DD-1=c,DD-6=a] [--no-shrink]

What it does, in order:
  1. checks the file's structure (storyboard-format.md §3): parts, screens, steps, decisions, picks, images;
  2. embeds each capture it names (paths relative to the run dir), shrunk to 540 px wide JPEG with `sips`
     when the machine has it, so the page is one file;
  3. writes the page from kit/storyboard.html, and STORYBOARD.md, the readable listing the pass-F lanes read;
  4. with --png, exports every phone step as a 360 x 800 PNG through headless Chrome, under the locked picks
     (or the recommendations, or --picks), for flow-prototype's "Built vs storyboard" overlays at Gate F.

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
STEP_ID = re.compile(r'^hf(\d+)-[a-z0-9][a-z0-9-]*$')
STATUS = re.compile(r'^(DRAFT (v\d+)|LOCKED (v\d+) by .+, \d{4}-\d\d-\d\d \d\d:\d\d)$')
HEX = re.compile(r'^#[0-9A-Fa-f]{6}$')
CHROME = ('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
          '/Applications/Chromium.app/Contents/MacOS/Chromium',
          'google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome')


def check(d, run):
    """Return a list of structure errors; empty means the page can be built."""
    errs = []
    e = errs.append
    if d.get('format') != 'storyboard/1':
        e('"format" must be "storyboard/1"')
    ver = d.get('version', '')
    if not re.fullmatch(r'v\d+', ver or ''):
        e('"version" must be v<n>')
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
    for k, p in images.items():
        if not re.fullmatch(r'[a-z0-9_-]+', k):
            e(f'image id "{k}": lowercase letters, digits, - and _ only')
        if not (run / p).is_file():
            e(f'image "{k}": {p} not found under {run}')

    decs = d.get('decisions') or []
    opts = {}
    for x in decs:
        did = x.get('id', '')
        if not re.fullmatch(r'DD-\d+', did):
            e(f'decision "{did}": id must be DD-<n>')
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
        if s.get('capture'):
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
        elif s.get('tag') in ('extends', 'shipped') and not s.get('no_capture'):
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
        fm = re.fullmatch(r'HF-(\d+)', fid)
        if not fm:
            e(f'flow "{fid}": id must be HF-<n>')
            continue
        if not f.get('title'):
            e(f'{fid}: "title" is missing')
        steps = f.get('steps') or []
        if not steps:
            e(f'{fid}: no steps')
        for st in steps:
            sid = st.get('id', '')
            w = f'{fid} step {sid}'
            sm = STEP_ID.match(sid)
            if not sm or sm.group(1) != fm.group(1):
                e(f'{w}: step id must start "hf{fm.group(1)}-"')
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
            if not all(re.fullmatch(r'S-\d+', x) for x in st.get('s') or ['?']):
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
    if locked:
        picks = d.get('picks') or {}
        for x in decs:
            if x.get('board') is not False and picks.get(x.get('id')) not in opts.get(x.get('id'), set()):
                e(f'LOCKED, but "picks" has no option for {x.get("id")} (the RULING lines give it)')
    return errs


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
    L = [f'# Storyboard — {d["slug"]}', '',
         f'Status: {d["status"]}',
         f'Workflow drawn: {d["workflow"]} · App: {d["app"]} · Copy: {d["copy"]} · Builder: {d.get("builder", "")}',
         f'Generated from `storyboard.json` by build_storyboard.py. Do not edit this file; edit storyboard.json and rebuild.', '']
    if d.get('picks'):
        L += ['Locked picks: ' + ', '.join(f'{k} ({v})' for k, v in sorted(d['picks'].items())), '']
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
            pad = '  ' * depth
            when = (' (only when ' + ', '.join(f'{k} {v}' for k, v in p['when'].items()) + ')') if p.get('when') else ''
            key = f' [key {p["key"]}]' if p.get('key') else ''
            text = p.get('text') or p.get('title') or p.get('label') or ''
            out.append(f'{pad}- {p["type"]}{(" " + p["tone"]) if p.get("tone") else ""}: {text}{key}{when}')
            if p.get('status'):
                out.append(f'{pad}  - status {p["status"].get("tone")}: {p["status"].get("text")}')
            for it in p.get('items') or []:
                it_when = (' (only when ' + ', '.join(f'{k} {v}' for k, v in it['when'].items()) + ')') if it.get('when') else ''
                out.append(f'{pad}  - {it.get("title") or it.get("text") or ""}{(" — " + it["meta"]) if it.get("meta") else ""}'
                           f'{" [on]" if it.get("on") else ""}{(" [key " + it["key"] + "]") if it.get("key") else ""}{it_when}')
            out += outline(p.get('parts'), depth + 1)
        return out

    for sid, s in d['screens'].items():
        L += [f'### `{sid}` · {s.get("name", "")} · {s.get("tag")}', '']
        if s.get('capture'):
            L.append(f'Drawn on the capture `{d["images"][s["capture"]]}`.')
            for o in sorted(s.get('inserts') or [], key=lambda o: o.get('y', 0)):
                L.append(f'- inserted at y {o["y"]}' + ((' (only when ' + ', '.join(f'{k} {v}' for k, v in o['when'].items()) + ')') if o.get('when') else '') + ':')
                L += ['  ' + x for x in outline(o.get('parts'))]
            for o in s.get('overlays') or []:
                L.append(f'- laid over x {o["x"]} y {o["y"]} w {o["w"]} h {o["h"]}' + ((' (only when ' + ', '.join(f'{k} {v}' for k, v in o['when'].items()) + ')') if o.get('when') else '') + ':')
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
            L.append(f'- bottom button {b.get("kind", "secondary")}: {b.get("text", "")}' + (f' [key {b["key"]}]' if b.get('key') else ''))
        if s.get('sheet'):
            sh = s['sheet']
            L.append(f'- sheet over `{sh["over"]}`: {sh.get("title", "")}')
            L += [f'  - {x}' for x in sh.get('lines') or []]
            L += ['  ' + x for x in outline(sh.get('parts'))]
            L += [f'  - button {b.get("kind", "secondary")}: {b.get("text", "")}' for b in sh.get('buttons') or []]
        L.append('')
    L += ['## §4 Flags', '']
    L += [f'- {fl["id"]}{(" " + fl["step"]) if fl.get("step") else ""} — {fl["text"]} — owner: {fl["owner"]}' for fl in d.get('flags') or []] or ['None.']
    L.append('')
    if d.get('changes'):
        L += ['## §5 Changes by version', '', '| Version | Step | What changed | Why |', '|---|---|---|---|']
        L += [f'| {c.get("version", "")} | {c.get("step", "")} | {c.get("what", "")} | {c.get("why", "")} |' for c in d['changes']]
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
    a = ap.parse_args(argv)
    src = Path(a.storyboard).resolve()
    run = Path(a.run).resolve() if a.run else src.parent
    try:
        d = json.loads(src.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError) as x:
        print(f'storyboard: cannot read {src}: {x}')
        return 1
    errs = check(d, run)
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
    fills = {'{{TITLE}}': html.escape(f'{d["title"]} Storyboard'), '{{STATUS}}': html.escape(d['status']),
             '{{GENERATED_AT}}': dt.datetime.now().strftime('%Y-%m-%d %H:%M')}
    for k, v in fills.items():
        page = page.replace(k, v)
    page = page.replace('{{DATA}}', blob)
    left = re.findall(r'\{\{[A-Z_]+\}\}', page.replace(blob, ''))
    if left:
        print(f'build_storyboard: FAIL; placeholders left: {sorted(set(left))}')
        return 1
    out = Path(a.out).resolve() if a.out else run / 'STORYBOARD.html'
    md = Path(a.md).resolve() if a.md else run / 'STORYBOARD.md'
    out.write_text(page, encoding='utf-8')
    md.write_text(listing(d) + '\n', encoding='utf-8')
    picks = {x['id']: x.get('rec') for x in d.get('decisions') or []}
    picks.update(d.get('picks') or {})
    picks.update(data.get('png_picks') or {})

    def holds(w):
        return not w or all(picks.get(dd) in (v if isinstance(v, list) else [v]) for dd, v in w.items())

    steps = [s['id'] for f in d['flows'] for s in f['steps'] if s.get('screen') and holds(s.get('when'))]
    print(f'  page: {out} ({len(page.encode()) / 1e6:.2f} MB) · listing: {md}')
    print(f'  {len(d["flows"])} flows, {len(steps)} screen steps, {len(d["screens"])} screens, '
          f'{sum(1 for x in d.get("decisions") or [] if x.get("board") is not False)} boards')
    if a.png:
        export_png(page, steps, Path(a.png).resolve())
    print('build_storyboard: BUILT')
    return 0


if __name__ == '__main__':
    sys.exit(main())
