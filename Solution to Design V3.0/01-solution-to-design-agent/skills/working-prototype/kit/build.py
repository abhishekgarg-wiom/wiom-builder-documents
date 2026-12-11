#!/usr/bin/env python3
"""Working-prototype kit: one self-contained HTML page per stage, from a run's data files.

  build.py build    DATA OUT.html --mode M [--words FILE] [--captures DIR] [--images DIR] [--apk SHA]
  build.py check    DATA --mode M [--words FILE] [--captures DIR] [--apk SHA]    the data check only
  build.py selftest OUT.html [--width 1440]          runs ?selftest=1 in headless Chrome; exit 0 PASS, 1 FAIL, 3 no Chrome
  build.py shots    OUT.html DIR --tag NAME [--widths 1440,500] [--query "notes=1"]

M is one of first, review1, review2, review3, final. DATA holds page.json, cases.json, decisions.json (optional),
flowchart.json, brief.json (the designer's brief: required in review1, see brief.py) and words.json (optional;
or --words <app>/OUTPUT.md). --captures holds <shot id>.png (and flow.json
with each screen's APK, as capture_run.py writes it). The data contract is in ../SKILL.md. Python 3; Pillow only to
shrink captures (without it they are embedded as they are).
"""
import argparse, base64, hashlib, io, json, os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brief import check_brief

HERE = os.path.dirname(os.path.abspath(__file__))
MODES = ('first', 'review1', 'review2', 'review3', 'final')
REAL = ('review2', 'review3', 'final')
CHANNELS = ('app', 'wa', 'push', 'sms')
ROWS = ('goal', 'effort', 'risk', 'team')
CODE_RX = re.compile(r'\b(HF|CC|DD|PRD|SW|SB|PT|SOL)-\d+|\bS-\d+\b')
SKIP = {'if', 'type', 'tone', 'icon', 'kind', 'state', 'url', 'hl', 'noBack', 'sm', 'user', 'capture', 'src'}
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
JS_FILES = ['engine.js', 'views.js', 'panel.js', 'feedback.js', 'chart.js', 'selftest.js', 'main.js']


def load(data, name, default=None):
    p = os.path.join(data, name)
    if not os.path.exists(p):
        if default is not None:
            return default
        sys.exit(f'missing {p}')
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def load_words(data, words):
    """words.json {key: text}, or an OUTPUT.md whose key tables read | `key` | English | Hindi | ..."""
    path = words or os.path.join(data, 'words.json')
    if not os.path.exists(path):
        return {}, ''
    raw = open(path, 'rb').read()
    sha = hashlib.sha256(raw).hexdigest()[:12]
    if path.endswith('.json'):
        return json.loads(raw.decode('utf-8')), sha
    out, sec = {}, None
    for line in raw.decode('utf-8').split('\n'):
        if line.startswith('## '):
            sec = None
        if line.startswith('### '):
            sec = line.strip()
        m = re.match(r'^\| `([^`]+)` \|(.*)$', line)
        if m and sec and 'key' in sec.lower():
            cells = [c.strip() for c in m.group(2).rstrip().rstrip('|').split('|')]
            out[m.group(1)] = cells[1] if len(cells) > 1 and cells[1] else cells[0]
    return out, sha


def strings(node, key=None):
    """Every string a person can read inside a phone's data (not the keys that only steer the drawing)."""
    if key in SKIP:
        return
    if isinstance(node, str):
        yield node
    elif isinstance(node, list):
        for x in node:
            yield from strings(x)
    elif isinstance(node, dict) and not node.get('user'):  # a line the customer types is not the app's words
        for k, v in node.items():
            yield from strings(v, k)


# Clean, not a wireframe (procedure owner, 2026-12-10: "some screen becomes very text heavy for the customer ... the UI
# should be clean and easy for customer to understand"). The same limits as the review canvas (parts.LIMITS), plus how
# much a screen says in all. Today's app words ("~") are not counted: they ship as they are.
LIMITS = {'heading': 6, 'line': 12, 'rows': 2, 'texts': 2, 'notes': 1, 'buttons': 2, 'screen': 30}


def chat_buttons(step):
    """Buttons only on the last message of an event (procedure owner, 2026-12-10: "the CTA or CTAs should be available
    only in the last message"). One step's chat (app) or WhatsApp list is one event; each A/B/C option is checked alone."""
    errs = []
    for ch, lst in (('chat', (step.get('app') or {}).get('chat') if isinstance(step.get('app'), dict) else None), ('WhatsApp', step.get('wa'))):
        if not isinstance(lst, list):
            continue
        conds = sorted({m.get('if') for m in lst if isinstance(m, dict) and m.get('if')}) or [None]
        for c in conds:
            ms = [m for m in lst if isinstance(m, dict) and not m.get('user') and (not m.get('if') or m.get('if') == c)]
            early = [i + 1 for i, m in enumerate(ms[:-1]) if m.get('buttons')]
            if early:
                errs.append(f'{ch}: button on message {", ".join(map(str, early))} of {len(ms)}' + (f' (option {c})' if c else '')
                            + ': buttons go only on the last message of the event')
    return errs


def clean_screen(app, W):
    if not isinstance(app, dict):
        return []
    errs = []
    word = lambda t: (W.get(t[1:], '') if t.startswith('@') else ('' if t.startswith('~') else t))
    n = lambda t: len(word(str(t or '')).split())

    def one(blocks, foot, where):
        total, texts, notes = 0, 0, 0
        for b in blocks:
            ty, t = b.get('type'), b.get('text', '')
            if ty in ('h', 'h2') and n(t) > LIMITS['heading']:
                errs.append(f'{where}heading has {n(t)} words (at most {LIMITS["heading"]}): {word(t)[:60]!r}')
            if ty in ('p', 'pl', 'note'):
                texts += 1
                notes += ty == 'note'
                if n(t) > LIMITS['line']:
                    errs.append(f'{where}a line has {n(t)} words (at most {LIMITS["line"]}): {word(t)[:60]!r}')
            if ty == 'card':
                rows = [r for r in b.get('rows', []) if any(n(x) for x in r)]
                if len(rows) > LIMITS['rows']:
                    errs.append(f'{where}a card has {len(rows)} new rows (at most {LIMITS["rows"]})')
                total += sum(n(x) for r in rows for x in r)
            if ty == 'list':
                total += sum(n(x if isinstance(x, str) else x.get('text', '')) for x in b.get('items', []))
            if ty == 'row':
                total += n(b.get('title')) + n(b.get('sub'))
            total += n(t) + n(b.get('label'))
        for f in foot:
            t = f if isinstance(f, str) else f.get('text')
            if not str(t or '').strip():
                errs.append(f'{where}a button with no words (a button is {{"text": ..., "kind": ...}})')
            total += n(t)
        if texts > LIMITS['texts']:
            errs.append(f'{where}{texts} lines of text and notes under the heading (at most {LIMITS["texts"]}): say it once, or let the picture say it')
        if notes > LIMITS['notes']:
            errs.append(f'{where}{notes} note boxes (at most {LIMITS["notes"]}): never a stack of notes')
        if len(foot) > LIMITS['buttons']:
            errs.append(f'{where}{len(foot)} buttons (at most {LIMITS["buttons"]}: one main, one other)')
        if total > LIMITS['screen']:
            errs.append(f'{where}the screen says {total} new words (at most {LIMITS["screen"]}): too much for a customer to read')

    sc = app.get('screen')
    if isinstance(sc, dict) and 'blocks' in sc:
        bl = sc.get('blocks', [])
        conds = sorted({b['if'] for b in bl if b.get('if')}) or [None]
        for c in conds:   # one A/B/C variant at a time: what a customer sees together
            one([b for b in bl if not b.get('if') or b['if'] == c], [f for f in sc.get('foot', []) if not (isinstance(f, dict) and f.get('if') and f['if'] != c)],
                f'option {c}: ' if c else '')
    d = app.get('dialog')
    if isinstance(d, dict):
        body = d.get('body', [])
        if len(body) > LIMITS['texts']:
            errs.append(f'dialog has {len(body)} lines (at most {LIMITS["texts"]})')
        for t in body:
            if n(t) > LIMITS['line']:
                errs.append(f'dialog line has {n(t)} words (at most {LIMITS["line"]}): {word(t)[:60]!r}')
        if n(d.get('title')) > LIMITS['heading']:
            errs.append(f'dialog title has {n(d.get("title"))} words (at most {LIMITS["heading"]})')
    return errs


def check(data, mode, words, captures, apk, images=None):
    page = load(data, 'page.json')
    cases = load(data, 'cases.json')['cases']
    decs = load(data, 'decisions.json', {'decisions': []})['decisions']
    flow = load(data, 'flowchart.json', {'overview': {'nodes': [], 'edges': []}})
    W, _ = load_words(data, words)
    errs, warns = [], []
    ids = [c.get('id') for c in cases]
    byid = {c.get('id'): c for c in cases}
    if len(set(ids)) != len(ids):
        errs.append('case ids repeat')
    if not [c for c in cases if c.get('kind') == 'journey']:
        errs.append('no main journey (kind "journey")')
    for ch in page.get('channels', []):
        if ch not in CHANNELS:
            errs.append(f'page.channels: unknown channel {ch!r} (use {", ".join(CHANNELS)})')
    dec_ids = {d.get('id'): d for d in decs}
    # decisions: the four rows and the reason, for every option (procedure owner's rule, 2026-12-07)
    for d in decs:
        name = d.get('q') or d.get('id')
        keys = [o.get('k') for o in d.get('opts', [])]
        if not d.get('id') or not d.get('q'):
            errs.append(f'decision {name}: needs id and q')
        if len(keys) < 2:
            errs.append(f'decision {name}: needs at least two options')
        if d.get('sug') not in keys:
            errs.append(f'decision {name}: sug must name one of its options')
        if not str(d.get('why', '')).strip():
            errs.append(f'decision {name}: no "why" for the suggested option')
        for o in d.get('opts', []):
            for r in ('t',) + ROWS:
                if not str(o.get(r, '')).strip():
                    errs.append(f'decision {name}, option {o.get("k")}: row "{r}" is empty (write "Not measured." when unknown)')
        if mode == 'final' and d.get('pick') not in keys:
            errs.append(f'decision {name}: final mode needs the ruled option in "pick"')
    # cases and their steps
    plain = []
    for c in cases:
        nm = c.get('title') or c.get('id')
        for f in ('id', 'title', 'who', 'when', 'ends'):
            if not str(c.get(f, '')).strip():
                errs.append(f'case {nm}: "{f}" is empty')
        plain += [c.get(f, '') for f in ('title', 'who', 'when', 'ends')]
        if c.get('kind') != 'journey':
            fr = c.get('from')
            if not fr or fr[0] not in byid or byid[fr[0]].get('kind') != 'journey' or not (0 <= fr[1] < len(byid[fr[0]].get('steps', []))):
                errs.append(f'situation {nm}: "from" must name a journey and one of its step numbers (0-based)')
            if c.get('trigger'):
                plain += [c['trigger'].get('who', ''), c['trigger'].get('act', '')]
        if not c.get('steps'):
            errs.append(f'case {nm}: no steps')
        for i, s in enumerate(c.get('steps', [])):
            where = f'{nm} step {i + 1}'
            if not s.get('title'):
                errs.append(f'{where}: no title')
            plain += [s.get(f, '') for f in ('title', 'caption', 'expect', 'changed')]
            if s.get('by'):
                plain += [s['by'].get('who', ''), s['by'].get('act', '')]
            for ch in CHANNELS:
                if ch in s and ch not in page.get('channels', ['app', 'wa', 'push']):
                    errs.append(f'{where}: content for {ch!r}, a channel page.json does not list')
                for t in strings(s.get(ch)):
                    if t.startswith('@') and t[1:] not in W:
                        errs.append(f'{where}: words key {t[1:]!r} is not in the words file')
                    if mode == 'final' and not t.startswith(('@', '~')) and t.strip():
                        errs.append(f'{where}: draft line in final mode: {t[:50]!r} (use "@key" from the words, or "~" for today\'s app text)')
                    if '—' in t:
                        errs.append(f'{where}: em dash in {t[:40]!r}')
            for e in chat_buttons(s):
                (warns if mode == 'first' else errs).append(f'{where}: {e}')
            for e in clean_screen(s.get('app'), W):
                (warns if mode == 'first' else errs).append(f'{where}: {e}')
            for m in re.finditer(r'"if":\s*"([^"]+)"', json.dumps(s, ensure_ascii=False)):
                for part in re.split(r'\s*,\s*|\s+and\s+', m.group(1)):
                    mm = re.match(r'^\s*([^=\s]+)\s*=\s*([a-z|]+)\s*$', part, re.I)
                    if not mm or mm.group(1) not in dec_ids or not set(mm.group(2).lower().split('|')) <= {o['k'] for o in dec_ids[mm.group(1)].get('opts', [])}:
                        errs.append(f'{where}: "if": {part!r} names no decision option')
            for im in re.findall(r'"(?:capture|src)":\s*"([^"]+)"', json.dumps(s, ensure_ascii=False)):
                if not find_image(im, data, images, captures):
                    errs.append(f'{where}: shipped-app capture {im!r} not found (--images, DATA/images or --captures)')
            if mode in REAL:
                for sh in s.get('shots', []):
                    if not captures or not os.path.exists(os.path.join(captures, sh + '.png')):
                        errs.append(f'{where}: real capture {sh!r} not found in --captures')
    # flow chart
    ov = flow.get('overview', {})
    nids = {n['id'] for n in ov.get('nodes', [])}
    if not nids:
        errs.append('flowchart.json: the overview has no boxes')
    if not any(n.get('t') == 'dia' for n in ov.get('nodes', [])) or not any(n.get('t') == 'end' for n in ov.get('nodes', [])):
        errs.append('flowchart.json: the overview needs decisions ("t": "dia") and end states ("t": "end")')
    for n in ov.get('nodes', []):
        plain.append(n.get('l', ''))
        g = n.get('go')
        if g and (g[0] not in byid or not (0 <= g[1] < len(byid[g[0]].get('steps', [])))):
            errs.append(f'flowchart.json: box {n.get("id")} plays {g}, which is not a case step')
    for e in ov.get('edges', []):
        if e[0] not in nids or e[1] not in nids:
            errs.append(f'flowchart.json: arrow {e[0]} > {e[1]} joins a box that does not exist')
        if len(e) > 2:
            plain.append(e[2])
    shown = {n['go'][0] for n in ov.get('nodes', []) if n.get('go')}
    for c in cases:
        if c.get('kind') == 'journey' and c['id'] not in shown:
            errs.append(f'flowchart.json: journey {c.get("title")!r} has no box in the overview')
    # plain words outside the phones
    plain += [page.get('title', ''), page.get('about', ''), page.get('goal', ''), page.get('standins', '')] + page.get('rules', [])
    plain += [x for q in page.get('questions', []) for x in (q.get('q', ''), q.get('who', ''), q.get('meanwhile', ''))]
    plain += [x for d in decs for x in [d.get('q', ''), d.get('why', '')] + [o.get(r, '') for o in d.get('opts', []) for r in ('t',) + ROWS]]
    for t in plain:
        if CODE_RX.search(str(t)):
            errs.append(f'internal code where a person reads it: {str(t)[:60]!r}')
        if '—' in str(t):
            errs.append(f'em dash in {str(t)[:60]!r}')
    # the designer's brief (procedure owner, 2026-12-10): problem, objective, customer, three jobs, today's flow
    brief = load(data, 'brief.json', {})
    if mode in ('review1', 'final') or brief:   # the hand-over keeps the brief (procedure owner, 2026-12-10)
        errs += check_brief(brief)
    for sc in brief.get('today_screens', []):
        if not find_image(sc.get('capture', ''), data, images, captures):
            errs.append(f'brief.json: today\'s screen {sc.get("capture")!r} not found (--images <app>/baseline)')
    cu = page.get('canvas_url', '')
    if cu and not cu.startswith('https://'):
        errs.append('page.json: canvas_url must be the review canvas link (https://...)')
    if mode == 'final' and not cu:
        errs.append('page.json: no canvas_url. The hand-over carries the review canvas: set its link ("See all screens"), then rebuild')
    elif mode in ('review1', 'review3') and not cu:
        warns.append('no canvas_url in page.json: add the review canvas link once it is published, then rebuild ("See all screens")')
    # the hand-over is three pages, each linking the other two (2026-12-11, STA-128): the everyone prototype also links
    # the built app, every screen
    bu = page.get('built_app_url', '')
    if bu and not bu.startswith('https://'):
        errs.append('page.json: built_app_url must be the link of the built app, every screen (https://...)')
    if mode == 'final' and not bu:
        errs.append('page.json: no built_app_url. The hand-over links the built app, every screen: set its link ("Built app screens"), then rebuild')
    if mode == 'final' and not (apk or apk_from(captures)):
        errs.append('final mode: name the APK (--apk, or flow.json in --captures)')
    if mode in ('first', 'review1') and not page.get('questions'):
        warns.append('no open questions in page.json (fine if the PRD answers everything)')
    return errs, warns


def find_image(im, data, images, captures):
    """A shipped-app capture a draft screen sits on: --images (the app's baseline/), then DATA/images, then --captures."""
    for d in (images, os.path.join(data, 'images'), captures):
        p = d and os.path.join(d, im + '.png')
        if p and os.path.exists(p):
            return p
    return ''


def webp(p):
    """Half size, WebP, as app_prototype.py embeds captures (PNG as it is without Pillow)."""
    try:
        from PIL import Image
        im = Image.open(p).convert('RGB')
        im = im.resize((max(1, im.width // 2), max(1, im.height // 2)))
        buf = io.BytesIO()
        im.save(buf, 'WEBP', quality=72, method=6)
        return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()
    except ImportError:
        return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()


def apk_from(captures):
    p = captures and os.path.join(captures, 'flow.json')
    if not p or not os.path.exists(p):
        return ''
    scr = json.load(open(p, encoding='utf-8')).get('screens', {})
    dated = [(v.get('captured', ''), v.get('apk')) for v in scr.values() if v.get('apk')]
    return max(dated)[1] if dated else ''


def embed_shots(cases, captures):
    real, shot_apk = {}, {}
    fl = os.path.join(captures, 'flow.json') if captures else ''
    scr = json.load(open(fl, encoding='utf-8')).get('screens', {}) if fl and os.path.exists(fl) else {}
    for c in cases:
        for s in c.get('steps', []):
            for sh in s.get('shots', []):
                p = captures and os.path.join(captures, sh + '.png')
                if sh in real or not p or not os.path.exists(p):
                    continue
                real[sh] = webp(p)
                shot_apk[sh] = (scr.get(sh) or {}).get('apk', '')
    return real, shot_apk


def build(a):
    errs, warns = check(a.data, a.mode, a.words, a.captures, a.apk, a.images)
    for w in warns:
        print('NOTE', w)
    if errs:
        print('\n'.join('FAIL ' + e for e in errs))
        sys.exit(1)
    page = load(a.data, 'page.json')
    cases = load(a.data, 'cases.json')
    decs = load(a.data, 'decisions.json', {'decisions': []})['decisions']
    flow = load(a.data, 'flowchart.json', {'overview': {'nodes': [], 'edges': []}})
    brief = load(a.data, 'brief.json', {})
    W, wsha = load_words(a.data, a.words)
    real, shot_apk = embed_shots(cases['cases'], a.captures) if a.mode in REAL else ({}, {})
    imgs = {im: webp(find_image(im, a.data, a.images, a.captures)) for im in sorted(set(re.findall(r'"(?:capture|src)":\s*"([^"]+)"', json.dumps([cases, brief], ensure_ascii=False))))}
    apk = a.apk or apk_from(a.captures) if a.mode in REAL else ''
    b = {'apk': (apk or '')[:12], 'wsha': wsha, 'wn': len(W), 'shots': len(real), 'shotApk': {k: v[:12] for k, v in shot_apk.items()}}
    fonts = ["@font-face{font-family:'Material Symbols Rounded';font-style:normal;font-weight:400;font-display:block;src:url(data:font/woff2;base64,%s) format('woff2')}"
             % base64.b64encode(open(os.path.join(HERE, 'fonts', 'ms.woff2'), 'rb').read()).decode()]
    for fn, rng in json.load(open(os.path.join(HERE, 'fonts', 'fonts.json'))):
        fonts.append("@font-face{font-family:'Noto Sans';font-style:normal;font-weight:100 900;font-display:swap;src:local('Noto Sans'),url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}"
                     % (base64.b64encode(open(os.path.join(HERE, 'fonts', fn), 'rb').read()).decode(), rng))
    J = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
    data = '\n'.join(['const PAGE=' + J(page) + ';', 'const CASES_IN=' + J(cases) + ';', 'const DECISIONS=' + J(decs) + ';',
                      'const FLOW=' + J(flow) + ';', 'const BRIEF=' + J(brief) + ';', 'const WORDS=' + J(W) + ';', 'const MODE=' + J(a.mode) + ';', 'const BUILD=' + J(b) + ';'])
    js = '\n'.join(open(os.path.join(HERE, f), encoding='utf-8').read() for f in JS_FILES)
    lang = page.get('lang') or ('hi' if re.search('[ऀ-ॿ]', json.dumps(W, ensure_ascii=False) + json.dumps(cases, ensure_ascii=False)) else 'en')
    html = open(os.path.join(HERE, 'shell.html'), encoding='utf-8').read()
    for k, v in (('/*FONTS*/', '\n'.join(fonts)), ('/*CSS*/', open(os.path.join(HERE, 'style.css'), encoding='utf-8').read()),
                 ('/*TITLE*/', page.get('title', '')), ('/*LANG*/', lang), ('/*MODE*/', a.mode), ('/*REAL*/', J(real)), ('/*IMAGES*/', J(imgs)), ('/*DATA*/', data), ('/*JS*/', js)):
        html = html.replace(k, v)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    open(a.out, 'w', encoding='utf-8').write(html)
    n_steps = sum(len(c.get('steps', [])) for c in cases['cases'])
    print(f'BUILT {a.out} · mode {a.mode} · {len(html.encode()) / 1e6:.2f} MB · {len(cases["cases"])} cases, {n_steps} steps · '
          f'{len(decs)} decisions · words {len(W)}{" (" + wsha + ")" if wsha else ""} · real screens {len(real)}{" · APK " + b["apk"] if b["apk"] else ""}')


def chrome_ok():
    return os.path.exists(CHROME) or bool(shutil.which(CHROME))


def selftest(a):
    if not chrome_ok():
        print('SKIP no Chrome at', CHROME)
        sys.exit(3)
    url = 'file://' + os.path.abspath(a.page) + '?selftest=1'
    r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--virtual-time-budget=60000', f'--window-size={a.width},900', '--dump-dom', url],
                       capture_output=True, text=True, timeout=240)
    m = re.search(r'<pre id="selftest-out"[^>]*>(.*?)</pre>', r.stdout, re.S)
    import html as H
    txt = H.unescape(m.group(1)).strip() if m else ''
    print(txt or 'SELFTEST FAIL (no output: the page did not run)')
    sys.exit(0 if txt.splitlines() and txt.splitlines()[-1].startswith('SELFTEST PASS') else 1)


def shots(a):
    if not chrome_ok():
        print('SKIP no Chrome at', CHROME)
        sys.exit(3)
    os.makedirs(a.dir, exist_ok=True)
    for w in [int(x) for x in a.widths.split(',')]:
        h = 900 if w >= 1000 else (1024 if w >= 700 else 900)
        out = os.path.join(a.dir, f'{a.tag}-{w}.png')
        url = 'file://' + os.path.abspath(a.page) + ('?' + a.query if a.query else '')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=8000', f'--window-size={w},{h}', f'--screenshot={out}', url],
                       capture_output=True, timeout=120)
        print(out if os.path.exists(out) else f'FAIL no screenshot at {w}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    for name in ('build', 'check'):
        p = sp.add_parser(name)
        p.add_argument('data')
        if name == 'build':
            p.add_argument('out')
        p.add_argument('--mode', required=True, choices=MODES)
        p.add_argument('--words')
        p.add_argument('--captures')
        p.add_argument('--apk')
        p.add_argument('--images', help="shipped-app captures draft screens sit on (the app's baseline/)")
    p = sp.add_parser('selftest'); p.add_argument('page'); p.add_argument('--width', type=int, default=1440)
    p = sp.add_parser('shots'); p.add_argument('page'); p.add_argument('dir'); p.add_argument('--tag', required=True)
    p.add_argument('--widths', default='1440,500'); p.add_argument('--query', default='')
    a = ap.parse_args()
    if a.cmd == 'build':
        build(a)
    elif a.cmd == 'check':
        errs, warns = check(a.data, a.mode, a.words, a.captures, a.apk, a.images)
        for w in warns:
            print('NOTE', w)
        print('\n'.join('FAIL ' + e for e in errs) or 'PASS')
        sys.exit(1 if errs else 0)
    elif a.cmd == 'selftest':
        selftest(a)
    else:
        shots(a)


if __name__ == '__main__':
    main()
