#!/usr/bin/env python3
"""s2dcheck.py: mechanical checks for Solution to Design V3.0 run files.

Structure only. It proves that every PRD item is traced, placed, covered and cited; it never judges
whether a flow or a design is right (that is solution-critic-agent's lane).

  s2dcheck.py ids PRD.md [--id-regex RE]                    list the IDs the PRD gives
  s2dcheck.py trace PRD.md PRD_TRACE.md [--id-regex RE]     every PRD ID traced, columns valid
  s2dcheck.py workflow PRD_TRACE.md SOLUTION_WORKFLOW.md    every app-facing item placed, flows and decisions well formed,
                                                           §0 Review brief has its ten parts in plain words (no codes);
                                                           each decision compared on goal, customer effort, risk, team effort
  s2dcheck.py asks MESSAGE.md [MESSAGE.md ...]              every numbered question with A/B options has one "(suggested)"
                                                           option, a "Why <letter>:" line naming that option, and each
                                                           option compared on Goal, Effort, Risk, Team (a table or a line)
  s2dcheck.py corners SOLUTION_WORKFLOW.md CORNER_CASES.md [--pass-f DIR]  every class x flow cell filled, every known case
                                                           carried (workflow §4 and every CC- id in <app>/pass-F/)
  s2dcheck.py coverage PRD_TRACE.md COVERAGE.md flow.json [--corners CORNER_CASES.md]
  s2dcheck.py storyboard SOLUTION_WORKFLOW.md storyboard.json   the storyboard draws exactly the workflow's happy flows
  s2dcheck.py paths                                         every path this folder's own files cite resolves inside it
  s2dcheck.py context [--builder DIR] [--context DIR]      every org-context path a customer lane cites exists in context/ (override 9)
  s2dcheck.py amends PASS_F_DIR APP_DIR                    every pass-F row (by id) a pass-E file changed or dropped (raise as -AMENDS-F)
  s2dcheck.py plain RUN_DIR                                every .md the run wrote opens in plain words (talking-to-people.md §4b)
  s2dcheck.py score MISSION_NOTEBOOK.md [--out RUN_SCORE.md]   the run's scorecard from its gate log (learning-agent reads it)
  s2dcheck.py delegated MISSION_NOTEBOOK.md [--since TS]   the RULING … under DELEGATION lines in §5 (the "settled without asking you (N)" count)
  s2dcheck.py promised MISSION_NOTEBOOK.md                 every RULING that promises a later lane ("before E11") has that lane's LAUNCHED/DONE line in time
  s2dcheck.py budget [--map READING_MAP.json]              what each role reads at the start stays within its budget
  s2dcheck.py logline MISSION_NOTEBOOK.md "ENTRY" [--at HH:MM]   write one gate-log line into §5, stamped by the clock (or back-dated
                                                           with --at, never before the last line); refuses one out of order or ahead of it
  s2dcheck.py names LANE_FILE --plan FILE [FILE ...] [--doctrine FILE ...] [--repo CLONE --base COMMIT]
                                                           names (screens, states, keys, components) a lane file uses that no plan file gives;
                                                           a storyboard's own step and screen ids, names in the lane's doctrine files and
                                                           names in the app at the base commit are not made up
  s2dcheck.py sha FILE [FILE ...]                          each file's body hash (from line 2 when line 1 is a DRAFT/LOCKED stamp), for lock lines
  s2dcheck.py baseline SHIPPED_BASELINE.md [--screens CLONE]  every capture copied unchanged from the screenshot repo (override 16)
  s2dcheck.py ready MISSION_NOTEBOOK.md F9|E0|E1|E8|X1      before a costly or outward stage: its gates passed on a person's words,
                                                           nothing STALE, no approved file changed since (CHANGED AFTER APPROVAL)
  s2dcheck.py grade RUN_DIR [--out RUN_GRADE.md]           a finished run graded on outcomes (coverage, gates, APK, prototype, flags, hand-over)

Exit 0 on PASS, 1 on FAIL. Python 3, standard library only.
"""
import argparse
import contextlib
import io
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

FOLDER = Path(__file__).resolve().parents[2]          # Solution to Design V3.0/
TOKENS = {'<CSP>': FOLDER / 'csp-design-builder', '<CUS>': FOLDER / 'customer-design-builder'}
VENDORED = ('csp-design-builder', 'customer-design-builder', 'context')  # copies: checked by sync_lanes.py


def procedure_version(roots=(FOLDER, FOLDER / '01-solution-to-design-agent')):
    """The first line of a VERSION file at the procedure root (the folder is not always a git repo), else None."""
    for r in roots:
        v = Path(r) / 'VERSION'
        if v.is_file():
            first = v.read_text(encoding='utf-8').strip().splitlines()
            if first:
                return first[0].strip()
    return None

KINDS = {'STORY', 'MUST', 'MUST-NOT', 'AC', 'GUARDRAIL', 'BOUNDARY', 'CONFIG', 'TRANSITION', 'STATE',
         'TERM', 'TRADEOFF', 'OPEN', 'NOT-ASKED', 'OVERRIDE', 'OTHER'}
APPS = {'CSP', 'Customer', 'Technician', 'Hub', 'Backend', '—', '-'}
USER_APPS = {'CSP', 'Customer', 'Technician'}
SHOWS = {'SEES', 'DOES', 'TOLD', 'REFUSED', 'WAITS', 'NONE'}
TSTATUS = {'SETTLED', 'OPEN', 'AI-GENERATED'}
CLASSES = {f'K{i}' for i in range(0, 13)}
OWNERS = {'journey', 'hierarchy', 'ui-elements', 'motion', 'spec-author', 'copy', 'attention', 'comms', 'measurement',
          'payment-flows', 'recharge-understanding', 'belief-stabilization', 'backend', 'PRD owner'}
SEVERITIES = {'MUST', 'SHOULD', 'COULD'}
COV = re.compile(r'^(SHOWN|PARTIAL|NOT BUILT|OUT|SERVER|BLOCKED|RULED|WAITING PRD-\d+)$')

TABLE_ID = re.compile(r'^(AC-[A-Z0-9]+(?:-[A-Z0-9]+)*|G\d+|B\d+|C-\d+|T-\d+)$')


class Report:
    def __init__(self, name):
        self.name, self.fails, self.notes = name, [], []

    def fail(self, msg):
        self.fails.append(msg)

    def note(self, msg):
        self.notes.append(msg)

    def done(self):
        for m in self.notes:
            print(f'  note: {m}')
        for m in self.fails:
            print(f'  FAIL: {m}')
        verdict = 'PASS' if not self.fails else f'FAIL ({len(self.fails)} lines)'
        print(f'{self.name}: {verdict}')
        return 0 if not self.fails else 1


# ---------- markdown helpers ----------

def cells(line):
    line = line.strip()
    if not line.startswith('|'):
        return None
    parts = [c.strip() for c in line.strip('|').split('|')]
    return parts


def is_sep(parts):
    return all(re.fullmatch(r':?-{2,}:?', p or '-') for p in parts)


def clean(text):
    text = re.sub(r'\*\*|`', '', text)
    return re.sub(r'\s+', ' ', text).strip()


def section(text, heading_re):
    """Text from a '## ' heading matching heading_re up to the next '## ' heading."""
    lines = text.splitlines()
    out, inside = [], False
    for ln in lines:
        if ln.startswith('## '):
            if inside:
                break
            if re.search(heading_re, ln):
                inside = True
                continue
        if inside:
            out.append(ln)
    return '\n'.join(out) if inside else None


def tables(text):
    """Yield (header, rows) for each markdown table in text; rows are lists of cells.
    Blank lines inside a table do not end it: a row with the same number of cells after
    blank lines, that is not itself a new header (no separator under it), continues it."""
    lines = (text or '').splitlines()
    header, rows, i = None, [], 0
    while i < len(lines):
        parts = cells(lines[i])
        if parts is None:
            if header is not None and not lines[i].strip():
                j = i
                while j < len(lines) and not lines[j].strip():
                    j += 1
                nxt = cells(lines[j]) if j < len(lines) else None
                after = cells(lines[j + 1]) if j + 1 < len(lines) else None
                if nxt is not None and len(nxt) == len(header) and not is_sep(nxt) and not (after and is_sep(after)):
                    i = j
                    continue
            if header is not None:
                yield header, rows
            header, rows = None, []
            i += 1
            continue
        if header is None:
            header = parts
        elif is_sep(parts):
            pass
        else:
            rows.append(parts)
        i += 1
    if header is not None:
        yield header, rows


def table_with(text, *names):
    for header, rows in tables(text):
        hs = [clean(h).lower() for h in header]
        if all(any(n.lower() == h for h in hs) for n in names):
            return [clean(h) for h in header], rows
    return None, []


def col(header, name):
    for i, h in enumerate(header):
        if h.lower() == name.lower():
            return i
    return None


def read(path):
    p = Path(path)
    if not p.is_file():
        sys.exit(f'no such file: {path}')
    return p.read_text(encoding='utf-8')


# ---------- PRD ids ----------

def prd_ids(text, id_regex=None):
    """IDs a Wiom-format PRD gives (prd-trace-format.md section 4), in order."""
    ids, seen = [], set()

    def add(i):
        i = clean(i)
        if i and i not in seen:
            seen.add(i)
            ids.append(i)

    custom = re.compile(id_regex) if id_regex else None
    heading = ''
    na_count = 0
    in_header_row = False
    for ln in text.splitlines():
        if ln.startswith('## '):
            heading = ln[3:].strip().lower()
            na_count = 0
        if '-->' in ln:
            for m in re.finditer(r':\s*(T\d+)\b', ln):
                add(m.group(1))
        for m in re.finditer(r'\*\*(B\d+)\*\*', ln):
            add(m.group(1))
        parts = cells(ln)
        if parts is None:
            in_header_row = False
            continue
        if is_sep(parts):
            continue
        first = clean(parts[0]) if parts else ''
        if custom:
            if custom.fullmatch(first):
                add(first)
            continue
        if re.fullmatch(r'R\d+', first) and len(parts) >= 4:
            add(first)
            for m in re.finditer(r'\*\*\(([a-z])\)\*\*', parts[2]):
                add(f'{first}{m.group(1)}')
            for m in re.finditer(r'\*\*\(([ivx]+)\)\*\*', parts[3]):
                add(f'{first} MUST NOT ({m.group(1)})')
            continue
        if TABLE_ID.fullmatch(first):
            add(first)
            continue
        if heading.startswith('open questions') and re.fullmatch(r'\d+', first):
            add(f'OQ-{first}')
            continue
        if heading.startswith('not asked'):
            if first.lower().startswith('location'):
                continue
            na_count += 1
            add(f'NA-{na_count}')
    return ids


# ---------- trace ----------

def load_trace(path):
    text = read(path)
    s1 = section(text, r'§1') or ''
    header, rows = table_with(s1, 'ID', 'Kind', 'App', 'Shows')
    return text, header, rows


def app_facing(header, rows, app=None, kinds=False):
    """[(id, app_cell)] of app-facing trace rows, optionally for one app; with kinds, (id, app_cell, kind)."""
    out = []
    ci, ca, cs, ck = col(header, 'ID'), col(header, 'App'), col(header, 'Shows'), col(header, 'Kind')
    for r in rows:
        if max(ci, ca, cs) >= len(r):
            continue
        apps = {a.strip() for a in clean(r[ca]).split('+')}
        if apps & USER_APPS and clean(r[cs]) != 'NONE':
            if app is None or app in apps:
                row = (clean(r[ci]), clean(r[ca]))
                out.append(row + (clean(r[ck]) if ck is not None and ck < len(r) else '',) if kinds else row)
    return out


def cmd_ids(a):
    ids = prd_ids(read(a.prd), a.id_regex)
    for i in ids:
        print(i)
    print(f'{len(ids)} IDs')
    return 0


HEADER_TIME = re.compile(r'(?:^|[·|])[>*\s-]*(?:Read|Written|Updated|Stamped|Generated)\b[^:\n·]{0,20}:\**\s*(\d{4}-\d\d-\d\d \d\d:\d\d)', re.I | re.M)


def clock_warn(rep, path, text, whole=False):
    """WARN (never FAIL) when a time the file states about itself is more than 30 min from when it was saved: a
    lane typed a clock time by hand instead of taking it from `date` (tests 6: "Read: 12:00" written at 14:38).
    The header's Read:/Written:/Updated: times are compared both ways; with whole, any time in the file later than
    the save is a time written ahead of the clock."""
    import datetime as dt
    try:
        saved = dt.datetime.fromtimestamp(Path(path).stat().st_mtime)
    except OSError:
        return
    head = re.split(r'^## ', text, maxsplit=1, flags=re.M)[0]
    seen = set()
    for m in HEADER_TIME.finditer(head):
        t = dt.datetime.strptime(m.group(1), '%Y-%m-%d %H:%M')
        if abs((saved - t).total_seconds()) > 1800 and m.group(1) not in seen:
            seen.add(m.group(1))
            rep.note(f'WARN the header says {m.group(1)}, but the file was saved at {saved:%Y-%m-%d %H:%M}: '
                     'take times from `date`, never type them')
    if whole:
        for d, hm in FULL_TS.findall(text):
            t = dt.datetime.strptime(f'{d} {hm}', '%Y-%m-%d %H:%M')
            if (t - saved).total_seconds() > 1800 and f'{d} {hm}' not in seen:
                seen.add(f'{d} {hm}')
                rep.note(f'WARN the file says {d} {hm}, later than it was saved ({saved:%Y-%m-%d %H:%M}): '
                         'a time typed ahead of the clock; take times from `date`')


def cmd_trace(a):
    rep = Report('trace')
    want = prd_ids(read(a.prd), a.id_regex)
    text, header, rows = load_trace(a.trace)
    if not re.search(r'^Status: v\d+', text, re.M):
        rep.fail('header has no "Status: v<n>" line')
    if not re.search(r'SHA-256 [0-9a-f]{12}', text):
        rep.fail('header names no SHA-256 for the source')
    if header is None:
        rep.fail('§1 has no table with the columns ID, Kind, App, Shows')
        return rep.done()
    for name in ('ID', 'Kind', 'Section', 'What it says', 'Actor', 'App', 'Shows', 'Status'):
        if col(header, name) is None:
            rep.fail(f'§1 table has no "{name}" column')
    if rep.fails:
        return rep.done()
    ci, ck, ca, cs, ct = (col(header, n) for n in ('ID', 'Kind', 'App', 'Shows', 'Status'))
    got, dup = [], set()
    for r in rows:
        if len(r) < len(header):
            rep.fail(f'row has {len(r)} cells, header has {len(header)}: {" | ".join(r)[:80]}')
            continue
        i = clean(r[ci])
        if i in got:
            dup.add(i)
        got.append(i)
        if clean(r[ck]) not in KINDS:
            rep.fail(f'{i}: Kind "{clean(r[ck])}" not in {sorted(KINDS)}')
        apps = [x.strip() for x in clean(r[ca]).split('+')]
        if not all(x in APPS for x in apps):
            rep.fail(f'{i}: App "{clean(r[ca])}" not in {sorted(APPS)}')
        if clean(r[cs]) not in SHOWS:
            rep.fail(f'{i}: Shows "{clean(r[cs])}" not in {sorted(SHOWS)}')
        if clean(r[ct]) not in TSTATUS:
            rep.fail(f'{i}: Status "{clean(r[ct])}" not in {sorted(TSTATUS)}')
    for i in sorted(dup):
        rep.fail(f'{i}: appears more than once')
    missing = [i for i in want if i not in got]
    for i in missing:
        rep.fail(f'missing from trace: {i}')
    extra_ok = set(re.findall(r'TR-ID-EXTRA\s+([^\n]+)', text))
    extra_ok = {clean(x) for line in extra_ok for x in line.split(',')}
    for i in got:
        if i not in want and not i.startswith('X-') and i not in extra_ok:
            rep.fail(f'{i}: in the trace but not found in the PRD (name it under TR-ID-EXTRA, or use an X- id)')
    s2 = section(text, r'§2') or ''
    q_ids = re.findall(r'^\|\s*(PRD-\d+)\s*\|', s2, re.M)
    for q in {x for x in q_ids if q_ids.count(x) > 1}:
        rep.fail(f'{q}: appears more than once in §2')
    rep.note(f'{len(want)} PRD IDs, {len(got)} trace rows, {len(app_facing(header, rows))} app-facing, {len(q_ids)} PRD- questions')
    clock_warn(rep, a.trace, text)
    return rep.done()


# ---------- workflow ----------

def workflow_parts(text):
    s3 = section(text, r'§3') or ''
    flows = {}
    blocks = re.split(r'^### ', s3, flags=re.M)[1:]
    for b in blocks:
        m = re.match(r'(HF-\d+)\b', b)
        if not m:
            continue
        hid = m.group(1)
        h, rows = table_with(b, 'App', 'Actor')
        app = clean(rows[0][col(h, 'App')]) if h and rows else ''
        flows[hid] = {'text': b, 'app': app}
    s5 = section(text, r'§5') or ''
    screens = re.findall(r'^\|\s*(S-\d+)\s*\|', s5, re.M)
    h5, r5 = table_with(s5, 'App')
    screen_app = {}
    if h5:
        ca5 = col(h5, 'App')
        for r in r5:
            if r and re.fullmatch(r'S-\d+', clean(r[0])) and ca5 < len(r):
                screen_app[clean(r[0])] = clean(r[ca5])
    s4 = section(text, r'§4') or ''
    cc_rows = [c for c in (cells(l) for l in s4.splitlines()) if c and re.fullmatch(r'CC-\d+', clean(c[0]))]
    s6 = section(text, r'§6') or ''
    dds = {}
    for b in re.split(r'^### ', s6, flags=re.M)[1:]:
        m = re.match(r'(DD-\d+)\b', b)
        if m:
            dds[m.group(1)] = b
    return flows, screens, cc_rows, dds, screen_app


BRIEF_PARTS = ('The problem', 'The objective', 'Who the customer is', 'Jobs to be done', "Today's journey",
               'The new journey', 'How it helps', 'Decisions for you', 'Risks and open items', 'Links')
BRIEF_CODES = re.compile(r'\b(?:DD|PRD|CC|HF|SW)-\d+\b|\bX-\d+-\d+\b|\bSOL-[A-Z0-9]+(?:-[A-Z0-9]+)*\b|\bS-\d+\b')
JTBD_LINE = re.compile(r'\bWhen\b.+\bI want\b.+\bso (?:I|that)\b', re.I)


def brief_key(heading):
    """The canonical brief part a '### ' heading names ("4. Jobs to be done" -> "jobs to be done"), else ''."""
    h = re.sub(r'^\s*\d+[.)]\s*', '', clean(heading)).replace('’', "'").lower().rstrip(':. ')
    return next((p.lower() for p in BRIEF_PARTS if h == p.lower() or h.startswith(p.lower() + ' ')), '')


def brief_parts(s0):
    """{canonical part: body} for each '### ' part of the §0 brief, in file order."""
    out = {}
    pieces = re.split(r'^### +(.*)$', s0 or '', flags=re.M)
    for k in range(1, len(pieces), 2):
        key = brief_key(pieces[k])
        if key and key not in out:
            out[key] = pieces[k + 1]
    return out


ASK_HEAD = re.compile(r'^\s*\*\*(\d+)\.\s*(.+?)\*\*\s*$')
ASK_OPT = re.compile(r'^\s*(?:[-*]\s+)?\*\*([A-Z])[.)]\*\*\s*(.*)$')
ASK_WHY = re.compile(r'^\s*(?:[-*]\s+)?[*_]{0,2}Why\s+([A-Z])\s*:\s*[*_]{0,2}\s*(.*)$')
ASK_END = re.compile(r'^\s*(#{1,6}\s|\*\*[^*]+\*\*\s*:?\s*$|Decided already\b)', re.I)


def ask_blocks(text):
    """Numbered question blocks: a bold "**n. ...**" line, then lines up to the next such line, a heading or a
    bold-only line ("**Good to know**"). Only blocks with at least one "**A.**" option line count.
    -> [{'n', 'title', 'opts': [(letter, text)], 'why': [(letter, text)]}]"""
    out, cur = [], None
    for ln in (text or '').splitlines():
        m = ASK_HEAD.match(ln)
        if m and not ASK_OPT.match(ln):
            cur = {'n': m.group(1), 'title': m.group(2), 'opts': [], 'why': [], 'lines': []}
            out.append(cur)
            continue
        if cur is None:
            continue
        cur['lines'].append(ln)
        mo, mw = ASK_OPT.match(ln), ASK_WHY.match(ln)
        if mo:
            cur['opts'].append((mo.group(1), mo.group(2)))
        elif mw:
            cur['why'].append((mw.group(1), mw.group(2)))
        elif ASK_END.match(ln):
            cur = None
    return [b for b in out if b['opts']]


def ask_problems(b):
    """What is wrong with one question block (empty when it is decision-ready)."""
    bad = []
    sug = [k for k, t in b['opts'] if re.search(r'\(suggested\)', t, re.I)]
    if len(b['opts']) < 2:
        bad.append(f'{len(b["opts"])} option; a choice needs at least A and B')
    if len(sug) != 1:
        bad.append('no option is marked "(suggested)"' if not sug else
                   f'{len(sug)} options are marked "(suggested)" ({", ".join(sug)}); mark exactly one')
    if not b['why']:
        bad.append('no "Why <letter>:" line')
    elif sug and len(sug) == 1 and b['why'][0][0] != sug[0]:
        bad.append(f'"Why {b["why"][0][0]}:" but the suggested option is {sug[0]}')
    return bad


COMPARE_ROWS = ('Effect on the goal', 'Customer effort', 'Risk', 'Team effort')
COMPACT_ROWS = (('Goal', re.compile(r'\b(?:effect on the )?goal\s*:\s*\S', re.I)),
                ('Effort', re.compile(r'(?<!team )\b(?:customer )?effort\s*:\s*\S', re.I)),
                ('Risk', re.compile(r'\brisk\s*:\s*\S', re.I)),
                ('Team', re.compile(r'\bteam(?: effort)?\s*:\s*\S', re.I)))


def compare_problems(b):
    """Each option of a choice is compared on four objective rows ("Not measured" when unknown), so the choice rests
    on reasons, not on the look (procedure owner, 2026-12-07). Either a table (| Effect on the goal | Customer effort
    | Risk | Team effort | rows, one cell per option) or, under or on each option's line, a compact
    "Goal: … · Effort: … · Risk: … · Team: …". Empty when either form is complete."""
    rows = {}
    for ln in b.get('lines', []):
        cells = [c.strip() for c in ln.strip().strip('|').split('|')] if ln.strip().startswith('|') else []
        if cells:
            key = next((r for r in COMPARE_ROWS if cells[0].strip('* ').lower().startswith(r.lower())), None)
            if key:
                rows[key] = cells[1:]
    table = []
    for r in COMPARE_ROWS:
        if r not in rows:
            table.append(f'no "| {r} |" row comparing the options')
        elif len([c for c in rows[r] if c]) < len(b['opts']):
            table.append(f'the "{r}" row has an empty cell (write "Not measured" when unknown)')
    if not table:
        return []
    per, cur = {}, None
    for ln in b.get('lines', []):
        mo = ASK_OPT.match(ln)
        if mo:
            cur = mo.group(1)
        elif ASK_WHY.match(ln):
            cur = None
        if cur:
            per[cur] = per.get(cur, '') + ' ' + ln
    compact = []
    if any(COMPACT_ROWS[0][1].search(t) for t in per.values()):
        for k, _ in b['opts']:
            miss = [name for name, rx in COMPACT_ROWS if not rx.search(per.get(k, ''))]
            if miss:
                compact.append(f'option {k} has no {", ".join(f"{m}:" for m in miss)} (compare each option on Goal, Effort, Risk, Team; "Not measured" when unknown)')
        return compact
    if not rows:
        return ['the options are not compared on goal, customer effort, risk and team effort: add "Goal: … · Effort: … · Risk: … · Team: …" under each option, or a table with those four rows ("Not measured" when unknown)']
    return table


def cmd_asks(a):
    """Every numbered question to a person is decision-ready: options A/B..., one suggested, and why."""
    rep = Report('asks')
    n = 0
    for path in a.files:
        blocks = ask_blocks(read(path))
        n += len(blocks)
        for b in blocks:
            for why in ask_problems(b) + compare_problems(b):
                rep.fail(f'{Path(path).name}: question {b["n"]}: {why}')
        rep.note(f'{Path(path).name}: {len(blocks)} numbered question(s) with options'
                 + (f' ({", ".join(b["n"] for b in blocks)})' if blocks else ''))
    if not n:
        rep.note('no numbered question with **A.** options found: nothing to check')
    return rep.done()


def check_brief(rep, text):
    """§0 Review brief: its ten parts, plain words without internal codes, decision-ready choices."""
    s0 = section(text, r'§0') or ''
    parts = brief_parts(s0)
    for p in BRIEF_PARTS:
        if p.lower() not in parts:
            rep.fail(f'§0 Review brief has no "### {p}" part')
    plain = re.sub(r'\]\([^)]*\)|<[^>]*>|https?://\S+', ' ', s0)
    for code in sorted(set(m.group(0) for m in BRIEF_CODES.finditer(plain))):
        rep.fail(f'§0 Review brief uses the internal code "{code}"; say it in plain words')
    jobs = parts.get('jobs to be done')
    if jobs is not None and not JTBD_LINE.search(jobs):
        rep.fail('§0 Jobs to be done has no line of the form "When …, I want …, so I can / so I feel …"')
    dec = parts.get('decisions for you')
    if dec is not None:
        for b in ask_blocks(dec):
            for why in ask_problems(b) + compare_problems(b):
                rep.fail(f'§0 Decisions for you, question {b["n"]}: {why}')
    return len(parts)


def cmd_workflow(a):
    rep = Report('workflow')
    _, th, trows = load_trace(a.trace)
    text = read(a.workflow)
    if not re.search(r'^Status: (DRAFT v\d+\.r\d+|CONFIRMED v\d+ by .+, \d{4}-\d\d-\d\d \d\d:\d\d)', text, re.M):
        rep.fail('header has no "Status: DRAFT v<n>.r<k>" or "Status: CONFIRMED v<n> by <name>, <ts>" line')
    for n in [str(i) for i in range(0, 11)] + ['F', 'G']:
        if not re.search(rf'^## §{n}\b', text, re.M):
            rep.fail(f'no "## §{n}" section')
    check_brief(rep, text)
    flows, screens, cc_rows, dds, _screen_app = workflow_parts(text)
    if not flows:
        rep.fail('§3 has no "### HF-<n> · <name>" happy flow')
    for s in {x for x in screens if screens.count(x) > 1}:
        rep.fail(f'{s}: defined more than once in §5')
    for hid, f in flows.items():
        b = f['text']
        if not f['app']:
            rep.fail(f'{hid}: no App | Actor table, or its App cell is empty')
        steps = re.findall(r'^\s*\d+\.\s+\S', b, re.M)
        if not steps:
            rep.fail(f'{hid}: no numbered steps')
        if '```mermaid' not in b:
            rep.fail(f'{hid}: no mermaid flowchart')
        for s in set(re.findall(r'\bS-\d+\b', b)):
            if s not in screens:
                rep.fail(f'{hid}: cites {s}, which §5 does not define')
    cc_ids = [clean(c[0]) for c in cc_rows]
    for c in {x for x in cc_ids if cc_ids.count(x) > 1}:
        rep.fail(f'{c}: defined more than once in §4')
    for c in cc_rows:
        if len(c) < 2 or clean(c[1]) not in CLASSES:
            rep.fail(f'{clean(c[0])}: Class "{clean(c[1]) if len(c) > 1 else ""}" not K0-K12')
    for did, b in dds.items():
        if 'Why open:' not in b:
            rep.fail(f'{did}: no "Why open:" line')
        opts = re.findall(r'^\s*-\s*\([a-z]\)', b, re.M)
        if len(opts) < 2:
            rep.fail(f'{did}: {len(opts)} option(s); a decision needs at least two')
        if 'Recommendation:' not in b:
            rep.fail(f'{did}: no "Recommendation:" line')
        if 'PRD ids:' not in b:
            rep.fail(f'{did}: no "PRD ids:" line')
    s8 = section(text, r'§8') or ''
    h8, r8 = table_with(s8, 'PRD id', 'Covered by')
    if h8 is None:
        rep.fail('§8 has no table with the columns PRD id, Covered by')
    else:
        ci, cc = col(h8, 'PRD id'), col(h8, 'Covered by')
        placed = {}
        for r in r8:
            if max(ci, cc) < len(r):
                placed[clean(r[ci])] = clean(r[cc])
        defined = set(flows) | set(cc_ids) | set(screens)
        ci_, cs_ = col(th, 'ID'), col(th, 'Shows')
        shows = {clean(r[ci_]): clean(r[cs_]) for r in trows if max(ci_, cs_) < len(r)}
        for i, _app, kind in app_facing(th, trows, kinds=True):
            if i not in placed:
                rep.fail(f'app-facing {i} has no row in the §8 trace map')
                continue
            cov = placed[i]
            if re.match(r'OUT\b', cov):
                if not re.match(r'OUT\s*[—-]\s*\S', cov):
                    rep.fail(f'{i}: OUT without a reason')
                continue
            refs = re.findall(r'\b(?:HF|CC|S)-\d+\b', cov)
            if not refs:
                rep.fail(f'{i}: Covered by "{cov}" names no HF-, CC- or S- id')
            refusal = shows.get(i) == 'REFUSED' and any(r.startswith('CC-') for r in refs)
            if kind == 'STORY' and not refusal and not any(r.startswith('HF-') for r in refs):
                rep.fail(f'{i}: an app-facing story needs at least one happy flow (HF-) in its trace-map row, or OUT with a reason '
                         '(a story whose Shows is REFUSED may be placed by its corner case, CC-, alone)')
            for ref in refs:
                if ref not in defined:
                    rep.fail(f'{i}: Covered by cites {ref}, which the workflow does not define')
    s7 = section(text, r'§7') or ''
    q = re.findall(r'^\|\s*(PRD-\d+)\s*\|', s7, re.M)
    for x in {y for y in q if q.count(y) > 1}:
        rep.fail(f'{x}: appears more than once in §7')
    rep.note(f'{len(flows)} happy flows, {len(cc_ids)} corner cases known, {len(screens)} screens, {len(dds)} decisions, {len(q)} PRD questions')
    clock_warn(rep, a.workflow, text, whole=True)
    return rep.done()


# ---------- corners ----------

def file_app(text):
    m = re.search(r'^# .*\((CSP|Customer|Technician)\)', text, re.M)
    return m.group(1) if m else None


def case_ids_in(cell):
    """A case row's id cell: one CC-<n>, or a group row listing each id ("CC-1, CC-4, CC-24"). None if neither."""
    c = clean(cell)
    return re.findall(r'CC-\d+', c) if re.fullmatch(r'CC-\d+(\s*,\s*CC-\d+)*', c) else None


def cmd_corners(a):
    rep = Report('corners')
    wtext = read(a.workflow)
    text = read(a.corners)
    app = file_app(text)
    if not app:
        rep.fail('title has no "(<app>)": "# Corner Cases — <slug> (CSP|Customer|Technician)"')
    if not re.search(r'^Status: v\d+', text, re.M):
        rep.fail('header has no "Status: v<n>" line')
    if not re.search(r'^Scanned:', text, re.M):
        rep.fail('header has no "Scanned:" line')
    s0 = section(text, r'§0') or ''
    for lab in ('Cases:', 'PRD-silent:', 'New beyond'):
        if lab not in s0:
            rep.fail(f'§0 has no "{lab}" line')
    flows, _, wcc, _, screen_app = workflow_parts(wtext)
    mine = [h for h, f in flows.items() if app and app in f['app']]
    s1 = section(text, r'§1') or ''
    h1, r1 = table_with(s1, 'Class')
    if h1 is None:
        rep.fail('§1 has no coverage map table')
    else:
        for h in mine:
            if col(h1, h) is None:
                rep.fail(f'§1 coverage map has no column for {h}')
        classes_seen = set()
        for r in r1:
            k = clean(r[0])
            classes_seen.add(k)
            for i, h in enumerate(h1[1:], start=1):
                cell = clean(r[i]) if i < len(r) else ''
                if not cell:
                    rep.fail(f'§1 {k} × {h}: empty cell')
                elif cell.upper().startswith('N/A') and not re.match(r'N/A\s*[—-]\s*\S', cell):
                    rep.fail(f'§1 {k} × {h}: N/A without a reason')
        for k in (f'K{i}' for i in range(1, 13)):
            if k not in classes_seen:
                rep.fail(f'§1 coverage map has no row for {k}')
    s2 = section(text, r'§2') or ''
    h2, r2 = table_with(s2, 'Class', 'Severity')
    got = []
    if h2 is None:
        rep.fail('§2 has no cases table with Class and Severity columns')
    else:
        idx = {n: col(h2, n) for n in ('Class', 'From', 'PRD says', 'Owner', 'Severity', 'Source')}
        for n, i in idx.items():
            if i is None:
                rep.fail(f'§2 table has no "{n}" column')
        for r in r2:
            if r:
                cid = clean(r[0])
                ids = case_ids_in(cid)
                if not ids:
                    rep.fail(f'§2 row id "{cid}" is not CC-<n> or a group "CC-<n>, CC-<m>, ..."')
                    continue
                got.extend(ids)

                def g(n):
                    i = idx.get(n)
                    return clean(r[i]) if i is not None and i < len(r) else ''
                if g('Class') not in CLASSES:
                    rep.fail(f'{cid}: Class "{g("Class")}" not K0-K12')
                if not g('PRD says'):
                    rep.fail(f'{cid}: PRD says is empty (an id and its words, or PRD-SILENT)')
                owners = {o.strip() for o in g('Owner').split(',')}
                if not owners or not owners <= OWNERS:
                    rep.fail(f'{cid}: Owner "{g("Owner")}" not in {sorted(OWNERS)}')
                if g('Severity') not in SEVERITIES:
                    rep.fail(f'{cid}: Severity "{g("Severity")}" not MUST, SHOULD or COULD')
                if not (g('Source').startswith('WORKFLOW §4') or re.match(r'NEW\s*[—-]\s*\S', g('Source'))):
                    rep.fail(f'{cid}: Source "{g("Source")}" is neither "WORKFLOW §4" nor "NEW — <evidence>"')
        for c in {x for x in got if got.count(x) > 1}:
            rep.fail(f'{c}: appears more than once in §2')
    for c in wcc:
        cid = clean(c[0])
        frm = clean(c[2]) if len(c) > 2 else ''
        hf = re.search(r'HF-\d+', frm)
        if hf and hf.group(0) not in mine:
            continue
        sc = re.search(r'S-\d+', frm)
        if not hf and sc and app and app not in screen_app.get(sc.group(0), app):
            continue
        if cid not in got:
            rep.fail(f'{cid} (workflow §4) is not carried into §2')
    # R-44: an id a pass-F lane minted (the <app>/pass-F/ snapshot beside this file) must reach the corner-case file too.
    passf = Path(a.pass_f) if getattr(a, 'pass_f', None) else Path(a.corners).resolve().parent / 'pass-F'
    if passf.is_dir():
        minted = {}
        for f in sorted(passf.rglob('*')):
            if f.is_file() and f.suffix in ('.md', '.json', '.txt'):
                for cid in re.findall(r'(?<![\w-])CC-\d+(?!\d)', f.read_text(encoding='utf-8', errors='replace')):
                    minted.setdefault(cid, f.relative_to(passf).as_posix())
        for cid, where in sorted(minted.items(), key=lambda x: int(x[0][3:])):
            if not re.search(r'(?<![\w-])' + cid + r'(?!\d)', text):
                rep.fail(f'{cid} (named in pass-F {where}) is not in {Path(a.corners).name}')
        rep.note(f'{len(minted)} CC- ids named in {passf.name}/, each checked')
    rep.note(f'app {app}: {len(mine)} happy flows, {len(got)} cases')
    return rep.done()


# ---------- coverage ----------

def cmd_coverage(a):
    rep = Report('coverage')
    _, th, trows = load_trace(a.trace)
    text = read(a.coverage)
    flow = json.loads(read(a.flow))
    screens = set((flow.get('screens') or {}).keys())
    blocked = {b.get('id') for b in flow.get('blocked') or [] if isinstance(b, dict)}
    app = file_app(text)
    if not app:
        rep.fail('title has no "(<app>)": "# Coverage — <slug> (CSP|Customer|Technician)"')
    m = re.search(r'Verdict:\s*(PASS|PUSHBACK|BLOCK)', section(text, r'§0') or '')
    verdict = m.group(1) if m else None
    if not verdict:
        rep.fail('§0 has no "Verdict: PASS | PUSHBACK | BLOCK" line')
    bad_for_pass = []

    def check_rows(sec_re, ids_needed, label, must_ids):
        s = section(text, sec_re) or ''
        header, rows = table_with(s, 'Status', 'Shown in')
        if header is None:
            rep.fail(f'{label} has no table with Status and Shown in columns')
            return
        cs, cw = col(header, 'Status'), col(header, 'Shown in')
        seen = {}
        for r in rows:
            i = clean(r[0])
            st = clean(r[cs]) if cs < len(r) else ''
            sh = clean(r[cw]) if cw < len(r) else ''
            for x in case_ids_in(i) or [i]:
                seen[x] = st
            if not COV.match(st):
                rep.fail(f'{label} {i}: Status "{st}" not one of SHOWN, PARTIAL, NOT BUILT, OUT, SERVER, BLOCKED, WAITING PRD-<n>')
                continue
            refs = [x.strip() for x in re.split(r'[,;]', sh) if x.strip() and x.strip() not in ('—', '-')]
            if st in ('SHOWN', 'PARTIAL', 'SERVER') and not refs:
                rep.fail(f'{label} {i}: {st} names no capture screen')
            for ref in refs:
                ref_id = ref.split(' ')[0]
                if ref_id not in screens and ref_id not in blocked:
                    rep.fail(f'{label} {i}: "{ref_id}" is not a screen or blocked id in flow.json')
            if st in ('NOT BUILT', 'PARTIAL', 'BLOCKED') and (must_ids is None or set(case_ids_in(i) or [i]) & must_ids):
                bad_for_pass.append(f'{i} {st}')
        for i in ids_needed:
            if i not in seen:
                rep.fail(f'{label}: no row for {i}')

    facing = [i for i, _ in app_facing(th, trows, app)] if app else []
    check_rows(r'§1', facing, '§1', None)
    if a.corners:
        ctext = read(a.corners)
        s2 = section(ctext, r'§2') or ''
        h2, r2 = table_with(s2, 'Class', 'Severity')
        case_ids, must = [], set()
        if h2:
            cs = col(h2, 'Severity')
            for r in r2:
                ids = case_ids_in(r[0]) or []
                case_ids.extend(ids)
                if cs is not None and cs < len(r) and clean(r[cs]) == 'MUST':
                    must.update(ids)
        check_rows(r'§2', case_ids, '§2', must)
    if verdict == 'PASS' and bad_for_pass:
        rep.fail('verdict PASS, but these are not shown: ' + ', '.join(bad_for_pass))
    rep.note(f'app {app}: {len(facing)} app-facing PRD items; {len(screens)} captured screens, {len(blocked)} blocked; verdict {verdict}')
    return rep.done()


# ---------- storyboard ----------

def cmd_storyboard(a):
    """The storyboard draws the workflow it names: its happy flows, their screens, its decisions."""
    rep = Report('storyboard')
    text = read(a.workflow)
    try:
        sb = json.loads(read(a.storyboard))
    except json.JSONDecodeError as x:
        rep.fail(f'storyboard.json does not parse: {x}')
        return rep.done()
    m = re.search(r'^Status: (?:DRAFT (v\d+)\.r\d+|CONFIRMED (v\d+) by )', text, re.M)
    wv = (m.group(1) or m.group(2)) if m else None
    sv = re.match(r'v\d+', sb.get('workflow') or '')
    if not wv:
        rep.fail('the workflow has no Status line with its version')
    elif not sv or sv.group(0) != wv:
        rep.fail(f'the storyboard draws workflow {sb.get("workflow")}, but the workflow is at {wv} (SP-STALE: redraw)')
    flows, screens, _cc, dds, screen_app = workflow_parts(text)
    app = sb.get('app') or ''
    apps = {x.strip() for x in app.split('+')}
    in_app = {h for h, f in flows.items() if any(x in f['app'] for x in apps)}
    drawn = {f.get('id') for f in sb.get('flows') or []}
    for h in sorted(in_app - drawn, key=lambda x: int(x[3:])):
        rep.fail(f'{h} is a happy flow of {app} in the workflow, and the storyboard does not draw it')
    for h in sorted(drawn - set(flows), key=str):
        rep.fail(f'{h} is drawn, and the workflow has no such happy flow (SB-WORKFLOW-GAP)')
    for h in sorted((drawn & set(flows)) - in_app, key=str):
        rep.fail(f'{h} is drawn, but the workflow gives it to another app')
    s5 = section(text, r'§5') or ''
    h5, r5 = table_with(s5, 'New or extends', 'Flows')
    kind, sflows = {}, {}
    if h5:
        cn, cf = col(h5, 'New or extends'), col(h5, 'Flows')
        for r in r5:
            sid = clean(r[0])
            if re.fullmatch(r'S-\d+', sid):
                kind[sid] = clean(r[cn]) if cn < len(r) else ''
                sflows[sid] = set(re.findall(r'HF-\d+', r[cf])) if cf < len(r) else set()
    sc = sb.get('screens') or {}
    shown = {}
    for f in sb.get('flows') or []:
        for st in f.get('steps') or []:
            for s in st.get('s') or []:
                if s not in screens:
                    rep.fail(f'{f.get("id")} step {st.get("id")}: cites {s}, which the workflow\'s §5 does not define')
                shown.setdefault(s, []).append(sc.get(st.get('screen')) or {})
    for sid in screens:
        if sflows.get(sid, set()) & in_app and screen_app.get(sid, app) in apps | {''} and sid not in shown:
            rep.fail(f'{sid} is on {", ".join(sorted(sflows[sid] & in_app))} in the workflow, and no step shows it')
    for sid, drawn_as in shown.items():
        if kind.get(sid, '').lower().startswith('extends') and not any(
                x.get('capture') or x.get('no_capture') or (x.get('sheet') and (sc.get(x['sheet'].get('over')) or {}).get('capture'))
                for x in drawn_as):
            rep.fail(f'{sid} extends a shipped screen, and no step draws it on its capture or says why not ("no_capture")')
    decs = {x.get('id'): x for x in sb.get('decisions') or []}
    for did, b in dds.items():
        if did not in decs:
            rep.fail(f'{did} is open in the workflow, and the storyboard has no board or "board": false for it')
            continue
        x = decs[did]
        rec = re.search(r'Recommendation:\s*\(([a-z])\)', b)
        if rec and x.get('rec') != rec.group(1):
            rep.fail(f'{did}: the storyboard recommends ({x.get("rec")}), the workflow ({rec.group(1)})')
        letters = re.findall(r'^\s*-\s*\(([a-z])\)', b, re.M)
        if x.get('board') is not False and sorted(o.get('k') for o in x.get('options') or []) != sorted(letters):
            rep.fail(f'{did}: options {sorted(o.get("k") for o in x.get("options") or [])} on the board, {sorted(letters)} in the workflow')
    for did in decs:
        if did not in dds:
            rep.fail(f'{did} is drawn, and the workflow\'s §6 has no such decision')
    if sb.get('copy') != 'draft' and not str(sb.get('status', '')).startswith('LOCKED'):
        rep.fail('"copy" must be "draft" before the lock: the copy lane writes the real strings')
    steps = sum(1 for f in sb.get('flows') or [] for s in f.get('steps') or [] if s.get('screen'))
    rep.note(f'{app}: {len(drawn & in_app)} of {len(in_app)} happy flows drawn, {steps} screen steps, '
             f'{len(shown)} of {len(screens)} workflow screens shown, {len(decs)} decisions')
    return rep.done()


def cmd_reviewproto(a):
    """The Review 1 prototype's .md reaches every happy flow, corner case, surface and open decision of the workflow it names, with a switch per open decision."""
    rep = Report('reviewproto')
    text, md = read(a.workflow), read(a.proto)
    m = re.search(r'^Status: (?:DRAFT (v\d+)\.r\d+|CONFIRMED (v\d+) by )', text, re.M)
    wv = (m.group(1) or m.group(2)) if m else None
    pv = re.search(r'\bWorkflow: (v\d+)', md)
    if not pv:
        rep.fail('no "Workflow: v<n>" line: name the workflow version the prototype plays')
    elif wv and pv.group(1) != wv:
        rep.fail(f'the prototype plays workflow {pv.group(1)}, but the workflow is at {wv}: rebuild it')
    st = re.search(r'^Selftest: (\S+)', md, re.M)
    if not st or st.group(1) != 'PASS':
        rep.fail('the "Selftest:" line does not say PASS (run the page with ?selftest=1)')
    flows, screens, cc_rows, dds, _sa = workflow_parts(text)
    want = [h for h, f in flows.items() if 'removed in' not in f['text'].splitlines()[0]]
    want += [clean(r[0]) for r in cc_rows if 'removed in' not in ' '.join(r)]
    h, rows = table_with(md, 'Id', 'How to reach')
    if not h:
        rep.fail('no coverage table with "Id" and "How to reach" columns')
        return rep.done()
    ch = col(h, 'How to reach')
    got, seen = set(), ''
    for r in rows:
        ids = re.findall(r'(?:HF|CC)-\d+', clean(r[0]))
        got.update(ids)
        seen += ' ' + ' '.join(r)
        if ids and (ch >= len(r) or not clean(r[ch]).strip('—- ')):
            rep.fail(f'{", ".join(ids)}: no way to reach it in the prototype')
    for i in want:
        if i not in got:
            rep.fail(f'{i} is in the workflow, and the prototype\'s coverage table does not reach it')
    for i in sorted(got - set(want)):
        rep.fail(f'{i} is in the coverage table, and the workflow has no such flow or case')
    for s in screens:
        if not re.search(rf'\b{s}\b', seen):
            rep.fail(f'{s} (a §5 screen or surface) is shown by no row of the coverage table')
    op, sw = (re.search(rf'^{k}: (.*)$', md, re.M) for k in ('Options played', 'Switches'))
    for d in dds:
        if not op or not re.search(rf'\b{d}\b', op.group(1)):
            rep.fail(f'{d} is open in the workflow, and the prototype does not say which option it plays')
        if not sw or not re.search(rf'\b{d}\b', sw.group(1)):
            rep.fail(f'{d} is open in the workflow, and the prototype has no switch for it (name it on the "Switches:" line)')
    rep.note(f'{len(got & set(want))} of {len(want)} flows and cases reached, {len(screens)} surfaces, {len(dds)} decisions')
    return rep.done()


# ---------- paths ----------

def cmd_paths(a):
    rep = Report('paths')
    n = 0
    for md in sorted(FOLDER.rglob('*.md')):
        rel_parts = md.relative_to(FOLDER).parts
        if 'fixtures' in rel_parts or rel_parts[0] in VENDORED or md.name == 'VENDORED.md':
            continue
        text = md.read_text(encoding='utf-8')
        for raw in re.findall(r'`([^`\n]+)`', text):
            cand = raw.strip()
            if not (cand.startswith(('<CSP>/', '<CUS>/', '../', '01-solution-to-design-agent/', 'context/')
                                    + tuple(v + '/' for v in VENDORED[:2]))):
                continue
            if cand.startswith('../'):
                rep.fail(f'{md.relative_to(FOLDER)}: `{raw}` points outside this folder')
                continue
            if any(ch in cand for ch in ('…', '*')) or re.search(r'<(?!CSP>|CUS>)[^>]+>', cand):
                continue
            cand = cand.split(' ')[0] if not cand.startswith('../Wiom Unified') else cand
            for tok, base in TOKENS.items():
                if cand.startswith(tok + '/'):
                    target = base / cand[len(tok) + 1:]
                    break
            else:
                target = (FOLDER / cand) if not cand.startswith('../') else (FOLDER / cand)
            target = Path(str(target).rstrip('/'))
            n += 1
            if not target.exists():
                rep.fail(f'{md.relative_to(FOLDER)}: `{raw}` does not resolve ({target})')
        links = re.findall(r'\]\(<([^>]+)>\)', text) + re.findall(r'\]\(([^)<#\s][^)#\s]*)\)', text)
        for link in links:
            if link.startswith(('http', 'mailto:')):
                continue
            n += 1
            if not (md.parent / unquote(link.split('#')[0])).resolve().is_relative_to(FOLDER):
                rep.fail(f'{md.relative_to(FOLDER)}: link ({link}) points outside this folder')
                continue
            if not (md.parent / unquote(link.split('#')[0])).exists():
                rep.fail(f'{md.relative_to(FOLDER)}: link ({link}) does not resolve')
    rep.note(f'{n} paths and links checked')
    return rep.done()


ORG_CITE = re.compile(r'org-context/([A-Za-z0-9_./*-]*)')
ROW_TOKEN = re.compile(r'`([^`\n]+)`')
REL_PATH = re.compile(r'^(?:[\w.-]+/)*[\w.*-]+$')


def _exists(ctx, path):
    """A cited path exists in ctx: a file or folder, or at least one match of a glob or of a file-name prefix."""
    path = path.rstrip('/')
    if any(ch in path for ch in '*?['):
        return any(ctx.glob(path))
    if (ctx / path).exists():
        return True
    parent, _, stem = path.rpartition('/')
    return '.' not in stem and any((ctx / parent).glob(stem + '*')) if (ctx / parent).is_dir() else False


def _row_paths(rest, folder, builder):
    """In a table row that cites an org-context folder, the backticked paths after the citation are relative to it
    (`00-core.md`; `steps/01`, `05`): a bare name follows the folder of the path before it in the row.
    A path that resolves inside the builder itself (`00-shared/...`) is the builder's own, not the context's."""
    out, base = [], folder
    rest = rest[1:] if rest.startswith('`') else rest  # the citation's own closing backtick
    for tok in ROW_TOKEN.findall(rest):
        tok = tok.strip()
        if 'org-context/' in tok or tok.startswith(('<', 'http')) or not REL_PATH.match(tok):
            continue
        if '/' in tok and (builder / tok.rstrip('/')).exists():
            continue
        if not ('/' in tok or tok.endswith(('.md', '.json')) or re.fullmatch(r'\d{2}', tok)):
            continue
        if '/' in tok:
            rel = f'{folder}/{tok}'
            base = f'{folder}/{tok.rsplit("/", 1)[0]}'
        else:
            rel = f'{base}/{tok}'
        out.append(rel)
    return out


def cmd_context(a):
    """One context for both sides (procedure override 9): a customer lane that cites a path under its builder's
    `00-shared/rulebook/org-context/` reads the same path under this folder's `context/`, so every such path must
    exist there: plain paths, globs, and the paths a table row gives relative to the folder it cites.
    `SNAPSHOT.md` reads as VENDORED.md's org-context record. It checks that the paths exist, not what they say."""
    rep = Report('context')
    builder = Path(a.builder) if a.builder else FOLDER / 'customer-design-builder'
    ctx = Path(a.context) if a.context else FOLDER / 'context'
    snapshot_dir = builder / '00-shared' / 'rulebook' / 'org-context'
    cited = {}
    for f in sorted(builder.rglob('*.md')):
        if f.is_relative_to(snapshot_dir):
            continue  # the snapshot itself, not a lane
        where = f.relative_to(builder)
        for line in f.read_text(encoding='utf-8').splitlines():
            for m in ORG_CITE.finditer(line):
                path = m.group(1).rstrip('.')
                if not path:
                    continue
                cited.setdefault(path, where)
                if path.endswith('/') and line.lstrip().startswith('|'):
                    for rel in _row_paths(line[m.end():], path.rstrip('/'), builder):
                        cited.setdefault(rel, where)
    for path, where in sorted(cited.items()):
        if path == 'SNAPSHOT.md':
            if not (FOLDER / 'VENDORED.md').exists():
                rep.fail(f'{where} cites org-context/SNAPSHOT.md and VENDORED.md is missing')
            continue
        if not _exists(ctx, path):
            rep.fail(f'{where} cites org-context/{path}: nothing in {ctx.name}/ matches '
                     '(name its current file in override 9, or refresh context/)')
    rep.note(f'{len(cited)} org-context paths cited by the customer lanes, checked against {ctx.name}/ (existence only)')
    return rep.done()


AMENDS_SKIP = {'OUTPUT.md': 'compared key by key at E7', 'LOG.md': "copy's log",
               'BUILD_REPORT.F.md': 'pass E writes BUILD_REPORT.E.md', 'PASS_F.md': 'the pass-F package'}


STAMP = re.compile(r'^(?:LOCKED|DRAFT|CONFIRMED|AMENDED|SUPERSEDED|Status\s*:)', re.I)
NOTES_COL = re.compile(r'\b(?:notes?|evidence|sources?|status)\b', re.I)
ROW_ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.:/#-]*$')
OPEN_CELL = re.compile(r'^(?:|[—–-]|tbd|open|n/?a\b.*\bpass e\b.*)$', re.I)   # a pass-F cell left for pass E to close
OPEN_MARK = re.compile(r'\bn/?a\s*[—–:,-]?\s*(?:(?:for|until|in|at)\s+)?pass e\b', re.I)   # R-52: still open at E5
OPEN_CLAUSE = re.compile(r'^\W{0,3}n/?a\s*[—–:-]?\s*pass e\b(?:\s*\(new\))?\s*:?', re.I)


def _closes_open(old, new):
    """True when the only change to a cell is pass E filling what pass F left open: the whole old cell is a
    placeholder (`N/A — pass E…`, empty, `—`, TBD), or the two first differ at an `N/A — pass E` clause and every word
    the old cell has after it is still in the new one (nothing taken away)."""
    old, new = clean(old), clean(new)
    if OPEN_CELL.match(old):
        return True
    k = next((i for i, (x, y) in enumerate(zip(old, new)) if x != y), min(len(old), len(new)))
    at = max(old.rfind(' ', 0, k), old.rfind('(', 0, k), old.rfind(',', 0, k)) + 1
    m = OPEN_CLAUSE.match(old[at:])
    if not m:
        return False
    rest = set(re.findall(r'\w+', old[at + m.end():].lower()))
    return rest <= set(re.findall(r'\w+', new[at:].lower()))


DS_TOKEN = r'[a-z][\w-]*(?:\.[\w-]+)+'
RAW_NUM = r'\(?[~≈]?\d+(?:\.\d+)?\s*(?:ms|s|dp|sp|px|%)?\)?'
NUM_AFTER_TOKEN = re.compile(rf'({DS_TOKEN})\s*[=:]?\s*{RAW_NUM}(?![\w.])')
NUM_BEFORE_TOKEN = re.compile(rf'(?<![\w.]){RAW_NUM}\s+({DS_TOKEN})')


def _drops_number(old, new):
    """True when the only change to a cell removes raw numbers that sat next to an unchanged token
    (`motion.page` 300 ms → `motion.page`): a wording repair, no value changed (T6-46)."""
    def squash(t):
        return re.sub(r'\s+([,;.)])', r'\1', ' '.join(t.split()))
    old, new = clean(old), clean(new)
    cut = NUM_BEFORE_TOKEN.sub(r'\1', NUM_AFTER_TOKEN.sub(r'\1', old))
    return cut != old and squash(cut) == squash(new)


def _norm(text):
    return ' '.join(text.split())


def _parse_md(text):
    """Split a stage file into (prose lines, table rows). Skipped: the status/stamp line above the title, the title,
    the plain-words block right under it (talking-to-people.md §4b: a view for people, rewritten freely, never
    content), headings, blank lines and table separators. Each table row is (header, heading, cells), whitespace
    normalised."""
    prose, rows = [], []
    lines = text.splitlines()
    i, n = 0, len(lines)
    while i < n and (not lines[i].strip() or STAMP.match(lines[i].strip())):
        i += 1
    if i < n:
        i += 1                                    # the title (or, without a heading, the first line)
    while i < n and (not lines[i].strip() or lines[i].strip().startswith('>')):
        i += 1                                    # the plain-words block
    heading, header = '', None
    for raw in lines[i:]:
        line = _norm(raw)
        parts = cells(line) if line.startswith('|') else None
        if parts is None:
            header = None
            if not line:
                continue
            if line.startswith('#'):
                heading = line.lstrip('#').strip().lower()
                continue
            prose.append(line)
            continue
        parts = [_norm(c) for c in parts]
        if header is None:
            header = parts
        elif not is_sep(parts):
            rows.append((tuple(header), heading, parts))
    return prose, rows


def _content_lines(text):
    """The lines that carry content (prose, and table rows as whole lines): no stamp, title, plain-words block,
    headings or table separators."""
    prose, rows = _parse_md(text)
    return prose + ['| ' + ' | '.join(c) + ' |' for _, _, c in rows]


def _row_id(first):
    """The row's id: the first cell without backticks/bold when it is one token (HF-1, S-3, pause.x.y,
    return-offer.support, 2), or its leading id token (`S-1 Home` -> S-1, `RU-GAP-3 the reason` -> RU-GAP-3); a short
    label is its own key."""
    t = clean(first).strip()
    if not t:
        return None
    if ROW_ID.match(t):
        return t
    tok = t.split(' ', 1)[0].rstrip(':,·')
    if ROW_ID.match(tok) and re.search(r'\d|[.]\w', tok) and re.search(r'[A-Za-z]', tok):
        return tok
    return t.lower()


def _sig(header):
    return tuple(clean(h).lower() for h in header)


def _cell_eq(a, b):
    return clean(a) == clean(b)


def _short(text, n=80, other=None):
    """text cut to n characters; with other given, the window starts a little before where the two first differ."""
    text = clean(text)
    start = 0
    if other is not None:
        other = clean(other)
        k = next((i for i, (x, y) in enumerate(zip(text, other)) if x != y), min(len(text), len(other)))
        start = max(0, k - 20) if k > n - 20 else 0
    out = text[start:start + n]
    return ('…' if start else '') + out + ('…' if start + n < len(text) else '')


def diff_rows(old_rows, cur_rows):
    """Match pass-F table rows to pass-E rows by (table header, id), wherever they sit. When an id repeats inside one
    kind of table (a slot listed per state), its rows pair up: identical rows first, then rows under the same section
    heading, then each left-over pass-F row with the most alike left-over pass-E row (at least half the cells equal).
    A row with no id must reappear whole. Returns (changed, notes_only, closed, removed, added): changed/notes_only/
    closed items are (id, [(column, old, new)]); closed = only cells pass F left open (`N/A — pass E…`, empty, `—`,
    TBD) were filled; removed items are (id or None, row text)."""
    groups = {}
    for side, rows in ((0, old_rows), (1, cur_rows)):
        for header, heading, c in rows:
            rid = _row_id(c[0]) if c else None
            key = (_sig(header), rid) if rid else (_sig(header), None, tuple(clean(x) for x in c))
            groups.setdefault(key, ([], []))[side].append((heading, header, c))

    def same(x, y):
        return len(x) == len(y) and all(_cell_eq(p, q) for p, q in zip(x, y))

    def alike(x, y):
        return sum(1 for p, q in zip(x, y) if _cell_eq(p, q))

    changed, notes_only, closed, removed = [], [], [], []
    added = 0
    for key, (olds, curs) in groups.items():
        rid = key[1]
        curs = list(curs)
        pairs, left = [], []
        for o in olds:                                     # 1. identical rows
            hit = next((x for x in curs if same(o[2], x[2])), None)
            if hit:
                curs.remove(hit)
            else:
                left.append(o)
        rest = []
        for o in left:                                     # 2. same section heading
            hit = next((x for x in curs if x[0] == o[0]), None) if len(olds) > 1 else None
            if hit:
                curs.remove(hit)
                pairs.append((o, hit))
            else:
                rest.append(o)
        for o in rest:                                     # 3. the most alike left-over row
            if rid is None or not curs:
                removed.append((rid, '| ' + ' | '.join(o[2]) + ' |'))
                continue
            best = max(curs, key=lambda x: alike(o[2], x[2]))
            if len(olds) == 1 and len(curs) == 1 or alike(o[2], best[2]) * 2 >= len(o[2]):
                curs.remove(best)
                pairs.append((o, best))
            else:
                removed.append((rid, '| ' + ' | '.join(o[2]) + ' |'))
        added += len(curs)
        for (_, hd, c), (_, _, nc) in pairs:
            diffs = []
            for i in range(max(len(c), len(nc))):
                a = c[i] if i < len(c) else ''
                b = nc[i] if i < len(nc) else ''
                if not _cell_eq(a, b):
                    name = clean(hd[i]) if i < len(hd) and clean(hd[i]) else f'column {i + 1}'
                    diffs.append((name, a, b))
            if not diffs:
                continue
            if all(_closes_open(o, nw) for _, o, nw in diffs):
                closed.append((rid, diffs))
            elif all(NOTES_COL.search(name) or _closes_open(o, nw) or _drops_number(o, nw) for name, o, nw in diffs):
                notes_only.append((rid, diffs))
            else:
                changed.append((rid, diffs))
    return changed, notes_only, closed, removed, added


def cmd_amends(a):
    """What pass E changed in the happy flows (procedure §8). Table rows of a pass-F stage file (the E0 snapshot) are
    matched to the pass-E file by their id, wherever they now sit: a row whose cells differ is CHANGED (each is an
    -AMENDS-F item, named with the columns that moved), a row that is gone is REMOVED (also -AMENDS-F). Rows only
    pass E has are ADDED: counted, never amendments. A change only in a Notes/Evidence/Source/Status column is
    listed as notes-only (so is a cell whose only change drops a raw number beside an unchanged token), and a cell pass F left open for pass E (`N/A — pass E…`, empty, `—`, TBD) now filled is
    listed as N/A closed (also when only an `N/A — pass E` clause inside the cell was filled); neither is counted. A cell
    of the pass-E file that still says `N/A — pass E` is STILL OPEN and fails (R-52: run at E5, before the lock). Prose lines the current file no longer holds (whitespace aside) count as
    removed. Exit 1 when there is anything to raise. Amendment files beside the locked specs are named for reading
    by hand."""
    passf, app = Path(a.pass_f), Path(a.app)
    if not passf.is_dir():
        print(f'amends: FAIL — no pass-F snapshot at {passf}')
        return 1
    n_changed = n_removed = n_added = n_notes = n_closed = n_prose = 0
    still_open = []
    for f in sorted(passf.glob('*.md')):
        if f.name in AMENDS_SKIP:
            print(f'  note: {f.name} not compared ({AMENDS_SKIP[f.name]})')
            continue
        old_prose, old_rows = _parse_md(f.read_text(encoding='utf-8'))
        cur_path = app / f.name
        if not cur_path.exists():
            n_removed += len(old_rows)
            n_prose += len(old_prose)
            print(f'  {f.name}: REMOVED in pass E ({len(old_rows)} rows, {len(old_prose)} prose lines)')
            continue
        cur_prose, cur_rows = _parse_md(cur_path.read_text(encoding='utf-8'))
        for header, _h, c in cur_rows:   # R-52: a cell pass F left for pass E that pass E never closed
            for i, cell in enumerate(c):
                if OPEN_MARK.search(clean(cell)):
                    name = clean(header[i]) if i < len(header) and clean(header[i]) else f'column {i + 1}'
                    still_open.append(f'{f.name} {_row_id(c[0]) or "(row)"}: {name}: "{_short(clean(cell), 90)}"')
        changed, notes_only, closed, removed, added = diff_rows(old_rows, cur_rows)
        cur_set = set(cur_prose)
        gone = list(dict.fromkeys(line for line in old_prose if line not in cur_set))
        n_changed += len(changed)
        n_removed += len(removed)
        n_added += added
        n_notes += len(notes_only)
        n_closed += len(closed)
        n_prose += len(gone)
        if not (changed or notes_only or closed or removed or gone or added):
            continue
        print(f'  {f.name}: {len(changed)} changed, {len(removed)} removed, {added} added, '
              f'{len(notes_only)} notes-only, {len(closed)} N/A closed, {len(gone)} prose lines gone')
        for rid, diffs in changed:
            print(f'    ~ {rid or "(row)"}: ' + '; '.join(f'{c}: "{_short(o, other=nw)}" → "{_short(nw, other=o)}"'
                                                     for c, o, nw in diffs))
        for rid, row in removed:
            print(f'    - REMOVED {rid or "(row)"}: {row[:200]}')
        for rid, diffs in notes_only:
            print(f'    · notes only {rid or "(row)"}: ' + '; '.join(f'{c}: "{_short(o, 50)}" → "{_short(nw, 50)}"'
                                                                     for c, o, nw in diffs))
        for rid, diffs in closed:
            print(f'    · N/A closed {rid or "(row)"}: ' + ', '.join(c for c, _, _ in diffs))
        for line in gone:
            print(f'    - prose: {line[:200]}')
    for f in sorted(app.glob('*Amendment*.md')):
        if KEPT_STAMP.search(f.name):
            continue
        print(f'  read by hand: {f.name} (every item that changes or removes a locked row is -AMENDS-F)')
    print(f'amends: {n_changed} changed rows, {n_removed} removed, {n_added} added (not amendments), '
          f'{n_notes} notes-only' + (f', {n_closed} N/A closed' if n_closed else '')
          + (f', {n_prose} prose lines gone' if n_prose else ''))
    for line in still_open:
        print(f'  STILL OPEN {line}')
    total = n_changed + n_removed
    verdict = 'nothing to raise' if not total else f'{total} to raise as -AMENDS-F (each changed or removed row)'
    if n_prose:
        verdict += f'; {n_prose} prose lines gone: read by hand, raise only a line that held a decision'
    if still_open:
        verdict += (f'; {len(still_open)} "N/A — pass E" marks still open: pass E must design each (or rule it out '
                    'with a RULING) before the E5 lock, whatever the case\'s priority')
    print(f'amends: {verdict}')
    return 1 if total or still_open else 0

PLAIN_HEAD = re.compile(r'^> \*\*(In plain words|Where we are)\*\*')
PLAIN_CODES = re.compile(r'\b(?:HF|UC|DD|CC|PRD|SW|SB|TR|QA)-\d+\b|\bS-\d+\b|\bGate [A-Z]|\b(?:S[0-4][a-e]?|[FE]\d{1,2}|X1)\b|\.md\b|\bv\d+\.r\d+\b|§')
KEPT_STAMP = re.compile(r'\.\d{8}-\d{4}\.')   # a kept old copy: X.20261202-2143.md, X.20261202-2143.v4r0-draft.md
PLAIN_SKIP = re.compile(r'(^|/)(handoff|source|pass-F|_operator|prototype|_speculative)(/|$)|^SOLUTION_PACKAGE\.md$|\.\d{8}-\d{4}\.[^/]*$')


def kit_generated(name, lines):
    """A file the apk-handoff kit writes and forbids editing (test 5, T5-50): the parity report (*.parity.md),
    the review file (build_handoff.py's OUT.md) and the truth file (apk_truth.py's APK_TRUTH.md)."""
    head = '\n'.join(lines[:4])
    return (name.endswith('.parity.md') or head.startswith(('# Parity — ', '# APK truth — ', '# Parity: ', '# APK truth: '))
            or ('review file' in head and 'written by `build_handoff.py`' in head))


def cmd_plain(a):
    """Every .md the run wrote opens, under its first line, with the plain-words block, and the block uses no codes.
    The hand-over (handoff/, SOLUTION_PACKAGE.md), the PRD in source/, the frozen pass-F copies and kept old reports
    are skipped, and so are the files the apk-handoff kit writes (kit_generated)."""
    rep = Report('plain')
    run = Path(a.run)
    n, gen = 0, []
    for md in sorted(run.rglob('*.md')):
        rel = md.relative_to(run).as_posix()
        if PLAIN_SKIP.search(rel):
            continue
        lines = md.read_text(encoding='utf-8').splitlines()
        if kit_generated(md.name, lines):
            gen.append(rel)
            continue
        n += 1
        # the block sits under the title; a status stamp may come before the title (spec files: line 1 is the stamp)
        start = 1
        if lines and not lines[0].startswith('#'):
            k = next((i for i, l in enumerate(lines[:4]) if l.startswith('# ')), None)
            if k is not None:
                start = k + 1
        block = []
        for ln in lines[start:]:
            if not block and not ln.strip():
                continue
            if ln.startswith('>'):
                block.append(ln)
            else:
                break
        if not block or not PLAIN_HEAD.match(block[0]):
            rep.fail(f'{rel}: does not open with "> **In plain words** · …" under its title')
            continue
        if len(block) > 8:
            rep.fail(f'{rel}: the plain block has {len(block)} lines; at most 8')
        for ln in block:
            for code in sorted(set(m.group(0) for m in PLAIN_CODES.finditer(ln))):
                rep.fail(f'{rel}: the plain block uses the code "{code}"; say it in plain words')
    rep.note(f'{n} files read')
    if gen:
        rep.note(f'{len(gen)} written by the apk-handoff kit, skipped (never hand-edited): {", ".join(gen)}')
    return rep.done()


LOG_LINE = re.compile(r'^- (\d{4}-\d\d-\d\d \d\d:\d\d) · (.+)$')
MILESTONES = [('First idea shared', 'FIRST IDEA SHARED'), ('Review 1 passed', 'WORKFLOW CONFIRMED'),
              ('Review 2 passed', 'HAPPY FLOWS ALIGNED'), ('Review 3 passed', 'SOLUTION ACCEPTED'),
              ('Handed over', 'HANDOFF PUBLISHED')]


def score(text, saved=None):
    """The numbers a run leaves in its gate log. Wall-clock hours include time spent waiting for people."""
    import datetime as dt
    log = []
    # Every gate-log line wherever it sits (a run may append past the last section).
    for ln in text.splitlines():
        m = LOG_LINE.match(ln.strip())
        if m:
            log.append((dt.datetime.strptime(m.group(1), '%Y-%m-%d %H:%M'), m.group(2)))
    # Kept in file order: the clock check below reports a line written out of order.
    sc = {'procedure': (re.search(r'^Procedure:\s*(\S+)', text, re.M) or [None, procedure_version() or '?'])[1],
          'slug': (re.search(r'^# Mission Notebook — (\S+)', text, re.M) or [None, '?'])[1]}
    start = next((t for t, e in log if e.startswith('STARTED')), log[0][0] if log else None)
    sc['started'] = start.strftime('%Y-%m-%d %H:%M') if start else '?'
    for name, key in MILESTONES:
        t = next((t for t, e in log if e.startswith(key)), None)
        sc[name] = round((t - start).total_seconds() / 3600, 1) if (t and start) else None
    starts = lambda k: [e for _, e in log if e.startswith(k)]
    WHO = re.compile(r'(?: by |— )([^,—()]+), ((?:\d{4}-\d\d-\d\d )?\d\d:\d\d)')
    all_rulings = starts('RULING')
    real = [e for e in all_rulings if WHO.search(e) or 'under DELEGATION' in e]
    sc['unread rulings'] = [e[:90] for e in all_rulings if e not in real]
    rulings = [e for e in real if 'under DELEGATION' not in e]
    sc['asked'] = len(rulings)
    sc['delegated'] = len(real) - len(rulings)
    sc['answer messages'] = len({m.group(1).strip() + m.group(2) for e in rulings for m in [WHO.search(e)] if m})
    sc['not as suggested'] = sum(1 for e in rulings if 'not as suggested' in e)
    sc['as suggested'] = sum(1 for e in rulings if 'as suggested' in e and 'not as suggested' not in e)
    sc['untagged'] = sc['asked'] - sc['as suggested'] - sc['not as suggested']
    crit = starts('CRITIC')
    sc['critic rounds'] = len(crit)
    sc['critic pushbacks'] = sum(1 for e in crit if ('PUSHBACK' in e or 'BLOCK' in e) and not e.startswith('CRITIC PRD'))   # PRD gaps are questions, not rework
    sc['check fails'] = sum(1 for e in starts('CHECK') if 'FAIL' in e)
    for k in ('DEVIATION', 'LANES RECONCILED', 'REPAIRED', 'MODEL UP', 'STALE', 'PAUSED AT', 'STORYBOARD CHANGED',
              'WORKFLOW AMENDED', 'PRD QUESTION', 'PRD ANSWER', 'BUILT APK', 'DIRECTION', 'LAUNCHED',
              'LOCKED ROW CHANGED'):
        sc[k] = len(starts(k))
    sc['feedback'] = list(dict.fromkeys(re.sub(r'^FEEDBACK (by )?', '', e) for e in starts('FEEDBACK')))
    sc['speculative'] = sum(1 for e in starts('LAUNCHED') if 'speculative' in e)
    sc['promoted'] = len(starts('PROMOTED'))
    sc['discarded'] = len(starts('DISCARDED'))
    sc['in-session'] = sum(1 for _, e in log if 'IN-SESSION' in e)
    sc['clock'] = []
    for (t0, _), (t1, e1) in zip(log, log[1:]):
        if t1 < t0:
            sc['clock'].append(f'{t1:%Y-%m-%d %H:%M} comes after {t0:%H:%M}: "{e1[:60]}"')
    if saved and log and max(t for t, _ in log) > saved:
        sc['clock'].append(f'a stamp ({max(t for t, _ in log):%Y-%m-%d %H:%M}) is later than the notebook was last saved ({saved:%H:%M}): written ahead of the clock')
    return sc


def score_md(sc):
    h = lambda v: '—' if v is None else f'{v} h'
    pct = (f'{round(100 * sc["as suggested"] / (sc["as suggested"] + sc["not as suggested"]))}%'
           if sc['as suggested'] + sc['not as suggested'] else '—')
    L = [f'# Run score — {sc["slug"]}',
         f'> **In plain words** · How this run went, in numbers, so we can see whether the agent is getting better.',
         f'> - **What it says:** review 1 after {h(sc["Review 1 passed"])}, the last review after {h(sc["Review 3 passed"])}; '
         f'{sc["asked"]} rulings in {sc["answer messages"]} replies, {pct} with the suggestion; {sc["DEVIATION"]} times the agent went off its own rules.',
         f'> - **What you need to do:** nothing. The learning helper reads this.'
         + (f' Note: {len(sc["clock"])} time stamp problem(s), so some hours may be wrong.' if sc['clock'] else ''), '',
         f'Procedure: {sc["procedure"]} · Started: {sc["started"]} · Written by `s2dcheck.py score` from the gate log. Hours are wall-clock, waiting included.', '',
         '## §1 Time from the start', '', '| Milestone | Hours |', '|---|---|']
    L += [f'| {n} | {h(sc[n])} |' for n, _ in MILESTONES]
    L += ['', '## §2 People', '', '| Measure | Count |', '|---|---|',
          f'| Rulings by people (RULING lines) | {sc["asked"]} |',
          f'| … in how many replies (one "accept all" is one reply) | {sc["answer messages"]} |',
          f'| … answered with the suggestion | {sc["as suggested"]} ({pct}) |',
          f'| … answered otherwise | {sc["not as suggested"]} |',
          f'| … not tagged | {sc["untagged"]} |',
          f'| Settled under a delegation, not asked | {sc["delegated"]} |',
          f'| Directions on the first idea | {sc["DIRECTION"]} |',
          f'| Draft screens redrawn (any reason) | {sc["STORYBOARD CHANGED"]} |',
          f'| Questions to the PRD owner / answered | {sc["PRD QUESTION"]} / {sc["PRD ANSWER"]} |',
          '', '## §3 Rework', '', '| Measure | Count |', '|---|---|',
          f'| Critic rounds (pushbacks) | {sc["critic rounds"]} ({sc["critic pushbacks"]}) |',
          f'| Checker fails | {sc["check fails"]} |',
          f'| Deviations | {sc["DEVIATION"]} |',
          f'| Lanes reconciled / repaired | {sc["LANES RECONCILED"]} / {sc["REPAIRED"]} |',
          f'| Workflow amended after confirm | {sc["WORKFLOW AMENDED"]} |',
          f'| Locked rows changed after the last gate | {sc["LOCKED ROW CHANGED"]} |',
          f'| Stale stages | {sc["STALE"]} |',
          f'| Model raised after failures | {sc["MODEL UP"]} |',
          f'| Pauses | {sc["PAUSED AT"]} |',
          f'| Test app builds | {sc["BUILT APK"]} |',
          f'| Cold checks done in-session, not independent | {sc["in-session"]} |',
          f'| Speculative starts / kept / thrown away | {sc["speculative"]} / {sc["promoted"]} / {sc["discarded"]} |',
          f'| Lane launches | {sc["LAUNCHED"]} |',
          '', '## §4 What people said about the agent', '']
    clock = ['', '## §4b Clock problems', ''] + ([f'- {c}' for c in sc['clock']] or ['- None: every stamp is in order.'])
    L += [f'- {e}' for e in sc['feedback']] or ['- No FEEDBACK lines.']
    L += clock
    L += ['', '## §5 Ledger row', '', 'Copied by learning-agent into `01-solution-to-design-agent/learning/LEDGER.md` §1:', '',
          f'| {sc["slug"]} | {sc["started"][:10]} | {sc["procedure"]} | {h(sc["Review 1 passed"])} | {h(sc["Review 2 passed"])} | '
          f'{h(sc["Review 3 passed"])} | {sc["asked"]} | {pct} | {sc["critic rounds"]} | {sc["DEVIATION"]} | '
          f'{sc["LANES RECONCILED"] + sc["REPAIRED"]} | {len(sc["feedback"])} |', '']
    return '\n'.join(L)


def compare_md(a_sc, b_sc, a_name='A', b_name='B'):
    """Two runs side by side, from their gate logs: phase hours, people and rework."""
    names = [n for n, _ in MILESTONES]
    def phases(sc):
        out, prev = [], 0.0
        for n in names:
            v = sc[n]
            out.append(None if v is None else round(v - prev, 1))
            prev = v if v is not None else prev
        return out
    def d(x, y):
        if x is None or y is None:
            return '—'
        return f'{y - x:+g}'
    pa, pb = phases(a_sc), phases(b_sc)
    L = [f'# Run comparison — {a_name} vs {b_name}',
         f'> **In plain words** · Two runs side by side, from their logs, to see whether a change to the agent made it faster or asked people less.',
         f'> - **What you need to do:** nothing. A minus in the last column means {b_name} needed less.', '',
         'Hours are wall-clock (waiting for people and outages included); read them beside the run notes.', '',
         f'## §1 Time', '', f'| Phase | {a_name} (h) | {b_name} (h) | Change |', '|---|---|---|---|']
    labels = ['Start → first idea', 'First idea → Review 1', 'Review 1 → Review 2', 'Review 2 → Review 3', 'Review 3 → hand-over']
    fmt = lambda v: '—' if v is None else f'{v}'
    for lab, x, y in zip(labels, pa, pb):
        L.append(f'| {lab} | {fmt(x)} | {fmt(y)} | {d(x, y)} |')
    L.append(f'| **Start → last milestone reached** | {fmt(max([v for v in (a_sc[n] for n in names) if v is not None], default=None))} | '
             f'{fmt(max([v for v in (b_sc[n] for n in names) if v is not None], default=None))} | |')
    rows = [('Rulings asked of people', 'asked'), ('… in how many replies', 'answer messages'),
            ('Settled under a delegation', 'delegated'), ('Questions to the PRD owner', 'PRD QUESTION'),
            ('Critic rounds', 'critic rounds'), ('Critic pushbacks', 'critic pushbacks'), ('Checker fails', 'check fails'),
            ('Repairs', 'REPAIRED'), ('Reconciles', 'LANES RECONCILED'), ('Deviations', 'DEVIATION'),
            ('Stale stages', 'STALE'), ('Test apps built', 'BUILT APK'), ('Lanes launched', 'LAUNCHED'),
            ('Speculative starts / kept / thrown away', None)]
    L += ['', '## §2 People and rework', '', f'| Measure | {a_name} | {b_name} | Change |', '|---|---|---|---|']
    for lab, k in rows:
        if k is None:
            L.append(f'| {lab} | {a_sc["speculative"]}/{a_sc["promoted"]}/{a_sc["discarded"]} | '
                     f'{b_sc["speculative"]}/{b_sc["promoted"]}/{b_sc["discarded"]} | |')
        else:
            L.append(f'| {lab} | {a_sc[k]} | {b_sc[k]} | {d(a_sc[k], b_sc[k])} |')
    for nm, sc in ((a_name, a_sc), (b_name, b_sc)):
        if sc['clock']:
            L.append(f'\nClock problems in {nm}: ' + '; '.join(sc['clock'][:3]))
    return '\n'.join(L) + '\n'


def cmd_compare(a):
    scs = []
    for nb in (a.a, a.b):
        text = Path(nb).read_text(encoding='utf-8')
        scs.append(score(text))
    out = compare_md(scs[0], scs[1], a.a_name, a.b_name)
    if a.out:
        Path(a.out).write_text(out, encoding='utf-8')
    print(out)
    return 0


def cmd_score(a):
    text = read(a.notebook)
    if not any(LOG_LINE.match(l.strip()) for l in text.splitlines()):
        print('score: FAIL — no gate-log lines ("- <YYYY-MM-DD HH:MM> · <entry>") in the notebook')
        return 1
    import datetime as dt
    md = score_md(score(text, dt.datetime.fromtimestamp(Path(a.notebook).stat().st_mtime).replace(second=0, microsecond=0)))
    if a.out:
        Path(a.out).write_text(md + '\n', encoding='utf-8')
        print(f'score: written {a.out}')
    else:
        print(md)
    return 0


DELEGATED = re.compile(r'^RULING\s+(.+?)\s+—\s+under DELEGATION\b')
TIMES = re.compile(r'×\s*(\d+)\b')


def ruling_items(head):
    """How many items a delegated RULING line settles: the sum of its `×n` marks outside parentheses (R-30), else 1."""
    bare = head
    while re.search(r'\([^()]*\)', bare):
        bare = re.sub(r'\([^()]*\)', '', bare)
    return sum(int(x) for x in TIMES.findall(bare)) or 1
RULING_ID = re.compile(r'[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+')
DELEGATION_LINE = re.compile(r'^DELEGATION by [^,]+, (\d{4}-\d\d-\d\d \d\d:\d\d)\b.*?\bcovers (.+)$')
LANE_STAGE = {'journey': 1, 'hierarchy': 2, 'ui-elements': 3, 'motion': 4, 'spec-author': 5, 'visual-render': 6,
              'copy': 7, 'ui-builder': 8, 'builder': 8, 'flow-prototype': 9, 'wioms-way': 10, 'design-qa': 11}


def delegation_scope(covers):
    """None when the scope covers every lane; else the set of (pass, stage) it names, e.g. F1–F5 and E1–E5."""
    if re.search(r'\b(?:every|all|each) lanes?\b', covers, re.I):
        return None
    got = set()
    for p, a, b in re.findall(r'\b([FE])(\d+)\s*[–-]\s*[FE]?(\d+)\b', covers):
        got |= {(p, n) for n in range(int(a), int(b) + 1)}
    got |= {(p, int(n)) for p, n in re.findall(r'\b([FE])(\d+)\b', covers)}
    return got


def ruling_stage(head, entry):
    """(pass or None, stage or None, lane) of a delegated ruling: from an id like E8-… / E8R1-…, else its lane."""
    lm = re.search(r'recommended by ([\w-]+)', entry)
    lane = re.sub(r'^(?:customer|csp)-|-agent$', '', lm.group(1)) if lm else ''
    m = re.match(r'([FE])(\d+)', head)
    if m:
        return m.group(1), int(m.group(2)), lane
    return None, LANE_STAGE.get(lane), lane


def cmd_delegated(a):
    """The gate-log lines `RULING <id> (<option>) — under DELEGATION <ts> — …` (gate-log-lines.md): items settled
    for the builder without asking. One line each (a line that settles several ids counts once, as written, unless it
    carries `×n`: `RULING J-ADDS-PATH-STATE ×12 (a) — …` counts 12; several marks add up), then
    `delegated: <n> since <ts>`. With --since only lines stamped at or after it. A line a later log line withdraws
    (`RULING <id> line is withdrawn`) is listed apart and not counted; one a later CORRECTION names is counted and
    marked for reading by hand. A line whose lane or stage the cited DELEGATION line's scope leaves out is warned
    about (the stage from an id like E8-…, else from `recommended by <lane>`). The Gate E message's "settled without asking you (N)" takes N from here."""
    import datetime as dt
    text = read(a.notebook)
    m5 = re.search(r'^## §5 Gate log.*?$(.*?)(?=^## §6|\Z)', text, re.M | re.S)
    if not m5:
        print('delegated: FAIL — no "## §5 Gate log" section in the notebook')
        return 1
    since = None
    if a.since:
        try:
            since = dt.datetime.strptime(a.since.strip(), '%Y-%m-%d %H:%M')
        except ValueError:
            print(f'delegated: FAIL — --since "{a.since}" is not "YYYY-MM-DD HH:MM"')
            return 1
    # Gate-log lines are read wherever they sit: a run that kept appending after the last section
    # (test 4: §5 lines after §10) must still be counted. Lines outside §5 are reported, to move.
    log, stray, loose = [], 0, []
    start5, end5 = m5.start(1), m5.end(1)
    pos = 0
    for ln in text.splitlines(keepends=True):
        here = pos
        pos += len(ln)
        m = LOG_LINE.match(ln.strip())
        if not m:
            continue
        log.append((dt.datetime.strptime(m.group(1), '%Y-%m-%d %H:%M'), m.group(1), m.group(2)))
        if not (start5 <= here < end5):
            stray += 1
        if re.search(r'(settled|decided|ruled) under DELEGATION|^RULING\b.*\bDELEGATION\b', m.group(2)) and not DELEGATED.match(m.group(2)):
            loose.append((m.group(1), m.group(2)))
    log.sort(key=lambda x: x[0])
    n = 0
    withdrawn, outside = [], []
    scopes = {dm.group(1): (dm.group(2), delegation_scope(dm.group(2)))
              for _, _, e in log for dm in [DELEGATION_LINE.match(e)] if dm}
    for i, (t, ts, entry) in enumerate(log):
        m = DELEGATED.match(entry)
        if not m or (since and t < since):
            continue
        head = m.group(1)
        idm = RULING_ID.search(head)
        rid = idm.group(0) if idm else head.split(' (')[0]
        pat = re.compile(r'(?<![\w-])' + re.escape(rid) + r'(?![\w-])')
        later = [(lts, e) for _, lts, e in log[i + 1:] if pat.search(e) and not DELEGATED.match(e)]
        if any(re.search(r'RULING\s+' + re.escape(rid) + r'\b.*\bwithdrawn\b', e) for _, e in later):
            withdrawn.append((ts, head))
            continue
        n += ruling_items(head)
        cm = re.search(r'under DELEGATION (\d{4}-\d\d-\d\d \d\d:\d\d)', entry)
        covers, scope = scopes.get(cm.group(1) if cm else '', ('', None))
        if scope:
            ps, st, lane = ruling_stage(head, entry)
            if st is None or not any(q == (ps or q[0], st) for q in scope):
                outside.append((ts, head, f'{lane or "lane not named"}, '
                                + (f'{ps or "F/E"}{st}' if st else 'a lane run on demand') + f'; covers {_short(covers, 60)}'))
        corr = [lts for lts, e in later if e.startswith('CORRECTION')]
        print(f'  {ts} · {_short(head, 140)}' + (f'  [named by CORRECTION {corr[0]}: read by hand]' if corr else ''))
    for ts, head in withdrawn:
        print(f'  withdrawn, not counted: {ts} · {_short(head, 140)}')
    for ts, entry in loose:
        print(f'  NOT A RULING LINE, not counted: {ts} · {_short(entry, 140)}  (write it as `RULING <id> (<option>) — under DELEGATION <ts> — …`)')
    for ts, head, why in outside:
        print(f'  WARN outside the DELEGATION\'s scope: {ts} · {_short(head, 100)} ({why}): ask the builder')
    if stray:
        print(f'  note: {stray} gate-log line(s) sit outside "## §5 Gate log": counted, but move them into §5')
    print(f'delegated: {n} since {a.since.strip() if a.since else "the start"}')
    return 1 if loose else 0


PROMISE = re.compile(r'\bbefore\s+(E\d+[a-z]?)\b|\bwill\s+(?:check|see|review|confirm|measure)\b'
                     r'|\blane\s+(?:checks|sees|reviews|confirms|measures)\b|\bnote to the\b', re.I)
LANE_NAME = re.compile(r'\b(?:the\s+)?([A-Za-z][\w-]*)\s+lane\b')
WILL_CHECK = re.compile(r'\b([A-Za-z][\w-]*?)(?:-agent)?\s+will\s+(?:check|see|review|confirm|measure)\b')
NOT_LANE = {'the', 'a', 'an', 'this', 'that', 'same', 'next', 'own', 'one', 'other', 'it', 'we', 'i', 'they', 'he',
            'she', 'you', 'who', 'which', 'builder', 'someone', 'later', 'each', 'every', 'lane'}


def cmd_promised(a):
    """RULING lines in the gate log that promise a later lane ("measurement lane checks before E11", "the copy lane
    will check", "note to the X lane before E11"), and whether that lane has a LAUNCHED, RESUMED or DONE line
    naming it before the stage the promise names (E11 when none). Fails for each promise no such line keeps
    (test 5, T5-42: three rulings promised the measurement lane before E11; it never ran). With no line for that
    stage yet, the whole log is read: run it just before launching the stage."""
    import datetime as dt
    text = read(a.notebook)
    log = []
    for ln in text.splitlines():
        m = LOG_LINE.match(ln.strip())
        if m:
            log.append((dt.datetime.strptime(m.group(1), '%Y-%m-%d %H:%M'), m.group(1), m.group(2)))
    log.sort(key=lambda x: x[0])                       # stable: file order within a minute
    rep = Report('promised')
    stage_at = {}

    def first_line(stage):
        if stage not in stage_at:
            st = re.compile(rf'^(?:(?:LAUNCHED|RESUMED)\b[^—]*?\((?:[^)]*\W)?{stage}\b|{stage}\b)')
            stage_at[stage] = next((i for i, (_, _, e) in enumerate(log) if st.search(e)), None)
        return stage_at[stage]

    def head(entry):
        h = entry.split(' — ')[0]
        return h.split(' from `')[0]

    n = 0
    for i, (t, ts, entry) in enumerate(log):
        if not entry.startswith('RULING'):
            continue
        if not PROMISE.search(entry):
            continue
        rid = entry.split()[1] if len(entry.split()) > 1 else entry
        if any(re.search(r'RULING\s+' + re.escape(rid) + r'\b.*\bwithdrawn\b', e) for _, _, e in log[i + 1:]):
            continue
        lanes = [m.group(1) for m in LANE_NAME.finditer(entry)] + [m.group(1) for m in WILL_CHECK.finditer(entry)]
        lanes = list(dict.fromkeys(x for x in lanes if x.lower() not in NOT_LANE))
        if not lanes:
            continue
        sm = re.search(r'\bbefore\s+(E\d+[a-z]?)\b', entry, re.I)
        stage = sm.group(1).upper() if sm else 'E11'
        cut = first_line(stage)
        upto = log[:cut] if cut is not None else log
        for lane in lanes:
            n += 1
            word = re.compile(r'(?<![\w])' + re.escape(lane) + r'(?![\w])', re.I)
            kept = next(((lts, e) for _, lts, e in upto
                         if re.match(r'(LAUNCHED|RESUMED)\b', e) and word.search(head(e))
                         or re.search(r'\bDONE\b', head(e)) and word.search(head(e))), None)
            where = f'before {stage}' + ('' if cut is not None else f' (no {stage} line yet: whole log read)')
            if kept:
                print(f'  {ts} · {rid}: {lane} lane {where} → kept: {kept[0]} · {_short(kept[1], 80)}')
            else:
                print(f'  {ts} · {rid}: {lane} lane {where} → NOT RUN')
                rep.fail(f'{rid} ({ts}) promises the {lane} lane {where}, and no LAUNCHED/RESUMED/DONE line names it: '
                         f'launch it in time, or withdraw the ruling (`RULING {rid} line is withdrawn`) and rule again without the promise')
    rep.note(f'{n} promise(s) read')
    return rep.done()


FULL_TS = re.compile(r'\b(\d{4}-\d\d-\d\d) (\d\d:\d\d)\b')
BARE_TS = re.compile(r'(?<![\d:-])(\d\d):(\d\d)(?![\d:])')
FUTURE_TS = re.compile(r'\b(?:expected|due|planned|scheduled|ETA|about|around|until)\s+(?:(?:at|by|about|around)\s+)?'
                       r'(?:\d{4}-\d\d-\d\d )?\d\d:\d\d\b', re.I)   # a time still to come (T6-43): not checked


# The one form of the acceptance line that GE, WORDS, APK_SHA, `ready X1` and the grade all read (2026-12-11, STA-128:
# a free-form sentence with the APK hash buried mid-text was logged and then failed X1). Text after the hash is allowed.
ACCEPTANCE_FORM = 'SOLUTION ACCEPTED by <name>, <time> \u2014 "<their words>" \u2014 <App> \u2014 APK <first 12 hex of SHA-256> [(note)]'
ACCEPTANCE_LINE = re.compile(r'^SOLUTION ACCEPTED (?:\(COPY PENDING\) )?by (?P<name>[^,"\u201c\u2014]+?), (?P<time>[^"\u201c\u2014]+?)'
                             r' \u2014 ["\u201c](?P<words>[^"\u201d]+)["\u201d] \u2014 (?P<app>[^"\u201c\u2014]+?)'
                             r' \u2014 APK (?P<sha>[0-9a-f]{12})(?![0-9A-Za-z])(?P<rest>.*)$')


def acceptance_problems(entry):
    """[] when a SOLUTION ACCEPTED entry has the one form the checks read, else the reason with the form to use."""
    m = ACCEPTANCE_LINE.match(entry)
    if m and GE_PATTERN.search(entry) and WORDS.search(entry) and (APK_SHA.findall(entry) or [None])[0] == m.group('sha'):
        return []
    return [f'a SOLUTION ACCEPTED line must have the one form `ready X1` and the grade read: {ACCEPTANCE_FORM}; '
            'example: SOLUTION ACCEPTED by Abhishek Garg, 00:37 \u2014 "review 3 is approved from my side" \u2014 '
            'Customer \u2014 APK 446009384ce6 (restates the 06:21 line). Put anything else after the hash or in a second line']


def cmd_logline(a):
    """Write one gate-log line into §5, stamped by the clock here (never by hand). Refuses a line that would be
    out of order (the log already holds a later stamp: an earlier line was written ahead of the clock), an entry
    that carries its own stamp, and a time inside the entry later than the clock (test 3: "17:31" typed at 17:29),
    unless "expected", "due", "about" or the like comes before it (a time still to come). A bare time after an
    earlier day's date in the same entry is that day's (R-11). A RULING line whose option is an empty "()" or whose
    DD- id is followed by anything but "(<letter>)", "by" or " — " is refused (R-26: zsh did not split a loop's words).
    The entry may be one quoted argument or its words unquoted (R-2); checks/log.sh wraps the call for zsh.
    The line goes at the end of §5, before "## §6", never after the last section (test 4: 210 lines after §10)."""
    import datetime as dt
    now = dt.datetime.strptime(a.now, '%Y-%m-%d %H:%M') if a.now else dt.datetime.now().replace(second=0, microsecond=0)
    at = None
    if getattr(a, 'at', None):
        try:
            at = (dt.datetime.strptime(a.at, '%Y-%m-%d %H:%M') if '-' in a.at
                  else dt.datetime.combine(now.date(), dt.datetime.strptime(a.at, '%H:%M').time()))
        except ValueError:
            print(f'logline: REFUSED, --at "{a.at}" is not HH:MM or YYYY-MM-DD HH:MM; nothing written')
            return 1
    entry = ' '.join(' '.join(a.entry if isinstance(a.entry, list) else [a.entry]).split())
    path = Path(a.notebook)
    text = path.read_text(encoding='utf-8')
    m5 = re.search(r'^## §5 Gate log.*?$(.*?)(?=^## §6|\Z)', text, re.M | re.S)
    if not m5:
        print('logline: FAIL — no "## §5 Gate log" section in the notebook')
        return 1
    bad = []
    if not entry:
        bad.append('the entry is empty')
    if re.match(r'^-?\s*\d{4}-\d\d-\d\d \d\d:\d\d\s*·', entry):
        bad.append('the entry carries its own stamp: give the entry only, the helper stamps it')
    rhead = entry.split(' — ')[0] if entry.startswith('RULING ') else ''
    if rhead and (re.search(r'\(\s*\)', rhead) or re.match(r'RULING DD-\d+\b(?! \([A-Za-z]\)(?: |,|$)| by\b|,|$)', rhead)):
        bad.append('a RULING line\'s option is not "(<letter>)" (an empty "()" or stray words after the id: a shell '
                   'loop that did not split its words, as zsh does not); write it as `RULING DD-<n> (<letter>) by …`')
    if entry.startswith('SOLUTION ACCEPTED'):
        bad += acceptance_problems(entry)
    stamps = [dt.datetime.strptime(m.group(1), '%Y-%m-%d %H:%M')
              for ln in text.splitlines() for m in [LOG_LINE.match(ln.strip())] if m]
    if stamps and max(stamps) > now and not entry.startswith('CORRECTION'):
        bad.append(f'the log already holds a line stamped {max(stamps):%Y-%m-%d %H:%M}, later than the clock '
                   f'({now:%Y-%m-%d %H:%M}): that line was written ahead of the clock. Write a CORRECTION line for it first')
    fix = entry.startswith('CORRECTION')   # a correction names the line written ahead, by its time
    past = FUTURE_TS.sub('', entry)
    for d, t in ([] if fix else FULL_TS.findall(past)):
        if dt.datetime.strptime(f'{d} {t}', '%Y-%m-%d %H:%M') > now:
            bad.append(f'the time "{d} {t}" in the entry is later than the clock ({now:%Y-%m-%d %H:%M})')
    masked = FULL_TS.sub(lambda m: m.group(1) + ' ' * 6, past)   # a full stamp's time is checked above; its date stays
    for bm in ([] if fix else BARE_TS.finditer(masked)):
        h, mi = bm.groups()
        if int(h) > 23 or int(mi) > 59:
            continue
        dates = re.findall(r'\b\d{4}-\d\d-\d\d\b', masked[:bm.start()])
        if dates and dates[-1] < f'{now:%Y-%m-%d}':   # a quoted time under an earlier date the entry already gives (R-11)
            continue
        ahead = (int(h) * 60 + int(mi)) - (now.hour * 60 + now.minute)
        if 0 < ahead <= 90:
            bad.append(f'the time "{h}:{mi}" in the entry is later than the clock ({now:%H:%M}); '
                       'if it is from an earlier day, write it with its date')
    if at is not None:   # back-dated: an event that happened earlier, written now (tests 6: a send logged a minute late)
        if at > now:
            bad.append(f'--at {at:%Y-%m-%d %H:%M} is later than the clock ({now:%Y-%m-%d %H:%M})')
        elif stamps and at < max(stamps):
            bad.append(f'--at {at:%Y-%m-%d %H:%M} is older than the last gate-log line ({max(stamps):%Y-%m-%d %H:%M}): '
                       'the log stays in order; give the true time inside the entry instead')
    if bad:
        for b in bad:
            print(f'  FAIL: {b}')
        print('logline: REFUSED — nothing written')
        return 1
    stamp = at or now
    if at is not None and at != now:
        entry += f' (logged {now:%H:%M})'
    line = f'- {stamp:%Y-%m-%d %H:%M} · {entry}'
    if a.dry_run:   # the stamp the line would get, for a file that must cite it first (a lock stamp)
        print(line)
        print('logline: dry run, nothing written')
        return 0
    body = text[m5.start(1):m5.end(1)]
    keep = body.rstrip('\n')
    tail = body[len(keep):] or '\n'
    if m5.end(1) < len(text) and tail.count('\n') < 2:
        tail = '\n\n'
    new = text[:m5.start(1)] + keep + '\n' + line + tail + text[m5.end(1):]
    path.write_text(new, encoding='utf-8')
    stray = sum(1 for ln in text[m5.end(1):].splitlines() if LOG_LINE.match(ln.strip()))
    if stray:
        print(f'  note: {stray} gate-log line(s) sit after §5; they stay (append-only), new lines go into §5')
    print(line)
    return 0


NAME_TOKEN = re.compile(r'`([^`\s]+)`')
JSON_NAME_KEYS = {'id', 'screen', 'state', 'part', 'component', 'key', 'slot', 'from', 'to'}
NAME_SHAPE = re.compile(r'^(?:[a-z][A-Za-z0-9_]*(?:[.-][A-Za-z0-9_]+)+|[a-z]+[A-Z][A-Za-z0-9]*|[A-Z][A-Z0-9_]+(?:_[A-Z0-9]+)+|S-\d+[a-z]?|HF-\d+|Wiom[A-Z]\w+)$')
NOT_NAME = re.compile(r'\.(?:md|kt|kts|java|json|xml|png|html|py|sh|txt|gradle|apk|aab)$|/'
                      r'|^(?:text|bg|stroke|icon|space|radius|shadow|elevation|motion|duration|easing|font|type|chat\.bg)[.-]')   # design-system tokens


CODE_IDENT = re.compile(r'^[a-z]+[A-Z][A-Za-z0-9]*$')   # applyCorner: a Kotlin helper's name, in a build report
ID_USE = re.compile(r'\b(?:screen|state|key|route|slot)s?\b', re.I)


def ruling_suffixes(plan_paths):
    """[(ruling entry, {suffix})] from the RULING lines of any --plan file that is a mission notebook (R-55): a ruling
    that names `.nocontact` beside `delreq` gives every key ending in .nocontact whose other parts it names."""
    out = []
    for p in plan_paths:
        t = read(p)
        if not re.search(r'^## §5 Gate log', t, re.M):
            continue
        for ln in t.splitlines():
            m = LOG_LINE.match(ln.strip())
            if m and m.group(2).startswith('RULING'):
                sfx = set(re.findall(r'(?<![\w.])\.([A-Za-z][\w-]*(?:\.[\w-]+)*)', m.group(2)))
                if sfx:
                    out.append((m.group(2), sfx))
    return out


def ruled_name(tok, rulings):
    for entry, sfx in rulings:
        for x in sfx:
            if tok.endswith('.' + x) and tok != x:
                rest = [q for q in tok[:-len(x) - 1].split('.') if len(q) >= 3]
                if any(re.search(r'(?<![\w-])' + re.escape(q) + r'(?![\w-])', entry) for q in rest):
                    return True
    return False


def cmd_names(a):
    """Names a lane file uses (a screen, state, slot, key or component, written in backticks) that no plan file
    gives: each is a name the lane invented, to raise as a flag at once (launch block contract). Prints each with
    its first line; exit 1 when any. Files, paths and flag ids are ignored. Names the lane may mint (journey's
    screens, spec-author's keys) are fine: pass the earlier files as --plan, and read the list, not the exit code,
    for those lanes. In a BUILD_REPORT a camelCase code identifier (applyCorner) is skipped unless its line uses it
    as a screen, state, key, slot or route id (R-42). A mission notebook given as --plan also lends its RULING
    lines' key families: `.nocontact` named beside `delreq` covers `chat.delreq.m1.nocontact` (R-55)."""
    plan = '\n'.join(read(p) for p in a.plan)
    doctrine = '\n'.join(read(p) for p in (a.doctrine or []))
    lane = read(a.lane)
    seen, rep = {}, Report(f'names {Path(a.lane).name}')
    own, skipped = set(), {'own': [], 'doctrine': [], 'app': [], 'code': [], 'ruling': []}
    is_report = 'BUILD_REPORT' in Path(a.lane).name
    rulings = ruling_suffixes(a.plan)
    is_json = a.lane.endswith('.json')
    if is_json:
        # A storyboard or flow file: its names are the values of id-like keys, written here as `name` lines.
        try:
            data = json.loads(lane)
        except ValueError as x:
            print(f'names: FAIL — {a.lane} is not JSON: {x}')
            return 1
        found = []
        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in JSON_NAME_KEYS and isinstance(v, str):
                        found.append(v)
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(data)
        # Ids the storyboard's own contract mints (storyboard-format.md): its steps' ids, its screens' keys, its flags.
        if isinstance(data, dict):
            for f in data.get('flows') or []:
                own.update(st.get('id') for st in (f.get('steps') or []) if isinstance(st, dict) and isinstance(st.get('id'), str))
            if isinstance(data.get('screens'), dict):
                own.update(data['screens'])
            own.update(x.get('id') for x in data.get('flags') or [] if isinstance(x, dict) and isinstance(x.get('id'), str))
        lane = '\n'.join(f'`{v}`' for v in found)
    for i, ln in enumerate(lane.splitlines(), 1):
        for tok in NAME_TOKEN.findall(ln):
            tok = tok.strip('.,;:()')
            if tok in seen or NOT_NAME.search(tok) or not (is_json and re.match(r'^[A-Za-z][\w.-]+$', tok) and not re.match(r'^[A-Z]{1,6}-[A-Z0-9-]+$', tok) or NAME_SHAPE.match(tok)):
                continue
            seen[tok] = i
            word = re.compile(r'(?<![\w-])' + re.escape(tok) + r'(?![\w-])')
            if word.search(plan):   # a short form (`.a.b`) counts
                continue
            if is_report and CODE_IDENT.match(tok) and not ID_USE.search(ln):   # R-42: a code identifier, not a plan name
                skipped['code'].append(tok)
            elif rulings and ruled_name(tok, rulings):
                skipped['ruling'].append(tok)
            elif tok in own:
                skipped['own'].append(tok)
            elif doctrine and word.search(doctrine):
                skipped['doctrine'].append(tok)
            elif a.repo and in_app(a.repo, a.base, tok):
                skipped['app'].append(tok)
            else:
                rep.fail(f'line {i}: `{tok}` is in no plan file: raise it as a name this lane made up, or point to where the plan gives it')
    rep.note(f'{len(seen)} names read; plan files: {", ".join(Path(p).name for p in a.plan)}')
    for why, label in (('own', "the storyboard's own step, screen or flag ids"), ('doctrine', "in the lane's doctrine files"),
                       ('app', f'in the app at {a.base}'),
                       ('code', 'code identifiers in a build report, not used as a screen, state or key id'),
                       ('ruling', "a key family a notebook RULING names (`.suffix` with the key's other part)")):
        if skipped[why]:
            rep.note(f'{len(skipped[why])} not made up ({label}): ' + ', '.join(skipped[why][:12]) + (' …' if len(skipped[why]) > 12 else ''))
    if not seen and lane.strip():
        rep.fail('0 names read from a file that has content: the check cannot see this file\'s names, so it proves nothing; check them by hand and say so')
    return rep.done()


def in_app(repo, base, name):
    """The name appears as a whole word in the app's tracked files at the base commit (git grep at that commit)."""
    import subprocess
    r = subprocess.run(['git', '-C', str(repo), 'grep', '-q', '-w', '-F', name, base, '--'], capture_output=True)
    return r.returncode == 0


def body_sha12(path):
    """The hash of the file from line 2 when line 1 is a status stamp (DRAFT, LOCKED, ...), else of the whole file:
    stamping line 1 at a lock does not change it, so a copy drafted before the lock compares equal (K0b)."""
    import hashlib
    data = Path(path).read_bytes()
    if STAMP_LINE.match(data):
        data = data.split(b'\n', 1)[1] if b'\n' in data else b''
    return hashlib.sha256(data).hexdigest()[:12]


def cmd_sha(a):
    bad = 0
    for f in a.files:
        p = Path(f)
        if not p.is_file():
            print(f'{f}: no such file')
            bad += 1
            continue
        stamped = bool(STAMP_LINE.match(p.read_bytes()))
        print(f'{f} sha {body_sha12(p)}' + ('  (from line 2: line 1 is a stamp)' if stamped else '  (whole file: no stamp on line 1)'))
    return 1 if bad else 0


def cmd_budget(a):
    """Every role in READING_MAP.json: its start files exist, and their total size is within its budget.
    Every own agent in agents/ and every stretch of the core procedure's table has a role."""
    rep = Report('budget')
    mp = Path(a.map) if a.map else FOLDER / '01-solution-to-design-agent' / 'READING_MAP.json'
    try:
        m = json.loads(mp.read_text(encoding='utf-8'))
    except (OSError, ValueError) as x:
        print(f'budget: FAIL — cannot read {mp}: {x}')
        return 1

    def size(paths, who):
        n = 0
        for raw in paths:
            path = raw
            for tok, real in TOKENS.items():
                path = path.replace(tok, str(real))
            f = Path(path) if Path(path).is_absolute() else FOLDER / path
            if not f.is_file():
                rep.fail(f'{who}: {raw} does not exist')
                continue
            n += f.stat().st_size
        return n

    rows = []
    def role(who, r):
        n = size(r.get('start') or [], who)
        b = r.get('budget_kb')
        rows.append((who, round(n / 1024, 1), b))
        if b is not None and n > b * 1024:
            rep.fail(f'{who}: reads {n / 1024:.1f} KB at the start, over its budget of {b} KB')
    role('operator', m.get('operator') or {})
    for k, r in (m.get('stretches') or {}).items():
        role(f'stretch {k}', r)
    for k, r in (m.get('lanes') or {}).items():
        role(k, r)
    for k, r in (m.get('reused_lanes') or {}).items():
        for app, paths in r.items():
            rows.append((f'{k} ({app})', round(size(paths, f'{k} ({app})') / 1024, 1), None))
    own = {f.stem for f in (FOLDER / '01-solution-to-design-agent' / 'agents').glob('*.md')}
    for o in sorted(own - set(m.get('lanes') or {})):
        rep.fail(f'agents/{o}.md has no role in the reading map')
    core = (FOLDER / '01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md').read_text(encoding='utf-8')
    for st in re.findall(r'^\| (\d[a-z]?) \| [^|]*→', core, re.M):
        if st not in (m.get('stretches') or {}):
            rep.fail(f'stretch {st} is in the procedure\'s table but not in the reading map')
    for who, kb, b in rows:
        rep.note(f'{who}: {kb} KB' + (f' (budget {b} KB)' if b is not None else ' (reused lane, reported only)'))
    return rep.done()


BASE_HEAD = re.compile(r'^#\s+Shipped Baseline\s+[—-]\s+.+@\s*`?([0-9a-f]{7,40})\b', re.M)
BASE_SRC = re.compile(r'Captures:?\**:?\s*`?([\w.-]+/[\w.-]+)`?\s*@\s*`?([0-9a-f]{7,40})`?')
BASE_PAIR = re.compile(r'`(baseline/[^`]+?\.png)`\s*(?:←|<-)\s*`([^`]+?\.png)`')
BASE_FILE = re.compile(r'baseline/[^\s`()]+?\.png')
SHA = re.compile(r'\b[0-9a-f]{7,40}\b')
NO_CAPTURE = ('CD-NO-CAPTURE', 'CD-BASELINE-MISSING')


def _baseline_sections(text):
    """(heading, body) for each screen section: a '## ' heading of the form '<id> — <what renders it>'.
    Other '## ' headings (an index, open flags, role differences) end the previous section and are not screens."""
    out, cur, body = [], None, []
    for line in text.splitlines():
        if line.startswith('## ') or line.startswith('# '):
            if cur is not None:
                out.append((cur, '\n'.join(body)))
            cur, body = (line[3:].strip(), []) if line.startswith('## ') and ' — ' in line else (None, [])
        elif cur is not None:
            body.append(line)
    if cur is not None:
        out.append((cur, '\n'.join(body)))
    return out


def _screenshot_bytes(clone, commit, rel):
    """The file as the screenshot repo holds it at the recorded commit (git show), else the working tree's."""
    if (clone / '.git').exists() and commit:
        import subprocess
        r = subprocess.run(['git', '-C', str(clone), 'show', f'{commit}:{rel}'], capture_output=True)
        if r.returncode == 0:
            return r.stdout
    f = clone / rel
    return f.read_bytes() if f.is_file() else None


def cmd_baseline(a):
    """Override 16: the baseline's captures are screenshots copied unchanged from the app's screenshot repo.
    The header names the screenshot repo and commit; each screen section pairs every capture with its source
    (`baseline/<file>.png` ← `<folder>/<file>.png`, where `…/` repeats the previous folder), or is CODE ONLY
    with CD-NO-CAPTURE; a capture marked MAY DIFFER FROM BASE names commits and CD-STALE; with --screens,
    every capture is byte-identical to its source at the recorded commit (superseded ones are not compared)."""
    rep = Report('baseline')
    path = Path(a.baseline)
    text = read(path)
    root = path.parent
    clone = Path(a.screens) if a.screens else None
    if clone is not None and not clone.is_dir():
        rep.fail(f'--screens {clone} is not a folder')
        clone = None
    if not BASE_HEAD.search(text):
        rep.fail('no "# Shipped Baseline — <slug> @ <commit>" header: the rows must name the base commit they were read at')
    first = text.find('\n## ')
    src = BASE_SRC.search(text if first < 0 else text[:first])
    if not src:
        rep.fail('the header names no screenshot source: "- **Captures:** `<owner/repo>` @ `<commit>`, Maestro runs of <date>"')
    commit = src.group(2) if src else None
    sections = _baseline_sections(text)
    if not sections:
        rep.fail('no screen sections ("## <id> — <what renders it>")')
    paired = {}
    for head, body in sections:
        prev = None
        for m in BASE_PAIR.finditer(body):
            source = m.group(2).strip()
            if source.startswith(('…/', '.../')) and prev:
                source = prev + '/' + source.split('/', 1)[1]
            prev = source.rsplit('/', 1)[0] if '/' in source else prev
            paired.setdefault(m.group(1), (head, source, 'superseded' in (head + body).lower()
                                           and 'superseded' in body[max(0, m.start() - 200):m.end() + 80].lower() or 'superseded' in head.lower()))
    counts = {'captured': 0, 'CODE ONLY': 0, 'MAY DIFFER FROM BASE': 0}
    compared = 0
    for head, body in sections:
        sid = head.split(' — ')[0].strip()
        files = list(dict.fromkeys(BASE_FILE.findall(body)))
        pairs = [m.group(1) for m in BASE_PAIR.finditer(body)]
        if not pairs:
            if 'CODE ONLY' in body or 'CODE ONLY' in head:
                counts['CODE ONLY'] += 1
                if not any(c in body for c in NO_CAPTURE):
                    rep.fail(f'{sid}: CODE ONLY without CD-NO-CAPTURE and the flows searched')
            else:
                rep.fail(f'{sid}: no capture (`baseline/<file>.png` ← `<folder>/<file>.png`) and not marked CODE ONLY with CD-NO-CAPTURE')
            continue
        counts['captured'] += 1
        for f in files:
            if f not in paired:
                rep.fail(f'{sid}: {f} names no source (`{f}` ← `<folder>/<file>.png`)')
        for f in pairs:
            local = root / f
            if not local.is_file():
                rep.fail(f'{sid}: {f} is cited and not in {root / "baseline"}')
                continue
            _, source, superseded = paired[f]
            if source.startswith(('…/', '.../')):
                rep.fail(f'{sid}: {f} ← {source}: "…/" with no folder before it to repeat')
                continue
            if clone is None or superseded:
                continue
            want = _screenshot_bytes(clone, commit, source)
            if want is None:
                rep.fail(f'{sid}: {f} ← {source}, which is not in {clone}' + (f' at {commit}' if commit else ''))
            elif want != local.read_bytes():
                rep.fail(f'{sid}: {f} is not a byte-identical copy of {source} (never crop, resize or retouch)')
            else:
                compared += 1
        stale = [ln for ln in body.splitlines() if 'MAY DIFFER FROM BASE' in ln]
        if stale:
            counts['MAY DIFFER FROM BASE'] += 1
            if not any(SHA.search(ln.split('MAY DIFFER FROM BASE', 1)[1]) for ln in stale):
                rep.fail(f'{sid}: MAY DIFFER FROM BASE names no commit since the screenshot run')
            if 'CD-STALE' not in body:
                rep.fail(f'{sid}: MAY DIFFER FROM BASE without CD-STALE')
    bdir = root / 'baseline'
    if bdir.is_dir():
        for f in sorted(bdir.glob('*.png')):
            if f'baseline/{f.name}' not in paired:
                rep.note(f'baseline/{f.name} is in the folder and paired with no source')
    rep.note(f'screen sections {len(sections)}: captured {counts["captured"]}, CODE ONLY {counts["CODE ONLY"]}, '
             f'MAY DIFFER FROM BASE {counts["MAY DIFFER FROM BASE"]}; '
             + (f'{compared} captures compared byte for byte with {clone}' + (f' at {commit}' if commit else '')
                if clone else 'not compared (no --screens)'))
    return rep.done()

# ---------- ready, grade ----------

STAGE_ID = re.compile(r'\b(S\d[a-f]?|[FE]\d{1,2}[a-z]?|X\d)\b')
APK_SHA = re.compile(r'\bAPK (?:SHA-256 )?([0-9a-f]{12})\b')
CANVAS_VER = re.compile(r'\bcanvas (?:version )?([0-9]{6,}-[0-9a-f]{4})\b')   # the 2026-12-10 update: Review 2 is held on the review canvas
APK_BUILT = re.compile(r'(\S+\.apk)\)?,?\s+\(?(?:[^()]*?\bSHA-256\s+)?([0-9a-f]{12})\b')
FILE_SHA = re.compile(r'([\w./-]+\.[A-Za-z0-9]+) (?:sha|SHA-256) ([0-9a-f]{12})\b')
VERSION_TOKEN = re.compile(r'^v?\d+(?:\.\d+)+[a-z]?$', re.I)
STAMP_LINE = re.compile(rb'^(?:DRAFT|LOCKED|CONFIRMED|SIGNED|APPROVED|SUPERSEDED)\b')
WORDS = re.compile(r'\bby [^,"“]+.*?["“][^"”]+["”]')
APP_DIRS = ('customer', 'csp', 'technician')
# A later line that shows a stage re-done (besides "<stage> DONE", "PROMOTED <stage>", "SKIPPED <stage>").
STALE_CLOSERS = {'S1': [r'CHECK trace — PASS'], 'S4': [r'CHECK workflow — PASS'],
                 'S4c': [r'^WORKFLOW PAGE PUBLISHED', r'^APPLIED solution-workflow-board'],
                 'S4d': [r'^STORYBOARD CHANGED', r'^STORYBOARD PUBLISHED', r'CHECK storyboard — PASS'],
                 'S4e': [r'^STORYBOARD PUBLISHED'],
                 'S4f': [r'^REVIEW PROTOTYPE BUILT', r'^REVIEW PROTOTYPE PUBLISHED'],
                 'F8': [r'^BUILT APK \(pass F'], 'E8': [r'^BUILT APK \(pass E'],
                 'F9': [r'^PROTOTYPE PUBLISHED \(pass F', r'^REVIEW CANVAS PUBLISHED'], 'E9': [r'^PROTOTYPE PUBLISHED \(pass E']}
# What a stage needs before it starts: (plain name, line pattern, must carry a person's words).
WV = [('Review 1: the builder confirmed the solution workflow', r'^WORKFLOW CONFIRMED v\d+ by ', True),
      ('Review 1: the storyboard was locked', r'^STORYBOARD LOCKED v\d+ by ', False)]
LF = ('Sign-off of the main journeys (SoT LOCKED, pass F)', r'^SoT LOCKED \(pass F\b', True)
LE = ('Sign-off of the unusual situations (SoT LOCKED, pass E)', r'^SoT LOCKED \(pass E\b', True)
GF = ('Review 2: the builder aligned the happy flows', r'^HAPPY FLOWS ALIGNED by ', True)
GE = ('Review 3: the builder accepted the solution', r'^SOLUTION ACCEPTED (?:\(COPY PENDING\) )?by ', True)
GE_PATTERN = re.compile(GE[1])
# the 2026-12-10 update: pass F builds no app; F9 is the review canvas. 'F8' is kept for runs started before the 2026-12-10 update.
READY = {'F8': WV + [LF], 'F9': WV + [LF], 'E0': [GF], 'E1': [GF], 'E8': [LE], 'X1': [GE]}


def gate_log(text):
    """[(index, 'YYYY-MM-DD HH:MM', entry)] in file order, wherever the lines sit."""
    out = []
    for ln in text.splitlines():
        m = LOG_LINE.match(ln.strip())
        if m:
            out.append((len(out), m.group(1), m.group(2)))
    return out


def last_line(log, pattern):
    hits = [x for x in log if re.search(pattern, x[2])]
    return hits[-1] if hits else None


MSG_STALE = re.compile(r'\bMSG_[\w.-]*\.md\b|\bmessages?\b', re.I)


def stale_closer(log, i, ts, e):
    """The stamp of a later line that closes a STALE naming no stage, or None: for a message (MSG_*.md, "message"),
    a REVIEW ASKED / QUESTION ASKED line; for any, a RECONCILED or CORRECTION line quoting the STALE's time (R-16)."""
    msg = MSG_STALE.search(e)
    for _j, lts, le in log[i + 1:]:
        if msg and re.match(r'(?:REVIEW|QUESTION) ASKED\b', le):
            return lts
        if re.search(r'\b(?:RECONCILED|CORRECTION)\b', le) and ts in le:
            return lts
    return None


def open_stale(log, closed=None):
    """[(stamp, stage, entry)] for every stage a STALE line names that no later line shows re-done; a STALE naming
    no stage gives stage '?' unless stale_closer finds a line, which goes to `closed` as (stamp, closer stamp)."""
    out = []
    for i, ts, e in log:
        if not e.startswith('STALE'):
            continue
        head = re.split(r' — |: ', e, maxsplit=1)[0]
        if re.match(r'STALE\s*\(closed\b', head):
            continue
        stages = list(dict.fromkeys(STAGE_ID.findall(head[5:])))
        if not stages:
            by = stale_closer(log, i, ts, e)
            if by is None:
                out.append((ts, '?', e))
            elif closed is not None:
                closed.append((ts, by))
            continue
        later = [x[2] for x in log[i + 1:]]
        for s in stages:
            pats = [rf'\b{s}\b[^—;]{{0,40}}\bDONE\b', rf'^(?:PROMOTED|SKIPPED) {s}\b'] + STALE_CLOSERS.get(s, [])
            if not any(re.search(p, x) for x in later for p in pats):
                out.append((ts, s, e))
    return out


def build_records(log):
    """[(index, path, sha12)] from BUILT APK lines and from DONE lines that name an APK file and its hash."""
    out = []
    for i, _ts, e in log:
        if not re.search(r'\bBUILT APK\b|\bDONE\b', e):   # a BUILT APK clause inside a REPAIRED line too (R-40)
            continue
        for m in APK_BUILT.finditer(e):
            out.append((i, m.group(1).lstrip('(`').rstrip('`'), m.group(2)))
    return out


def find_file(run, rel):
    for base in [run] + [run / d for d in APP_DIRS]:
        p = base / rel
        if p.is_file():
            return p
    return None


def sha12(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()[:12]


def check_binding(rep, run, log, line, label):
    """Every file the approval names by its hash still has that hash; an APK is found through the build line that
    names the same hash. A file that moved after approval needs a new approval."""
    i, _ts, e = line
    builds = build_records(log)
    for sha in APK_SHA.findall(e):
        rec = [b for b in builds if b[2] == sha]
        if not rec:
            rep.note(f'{label}: no build line names the file of APK {sha}; its bytes are not checked')
            continue
        rel = rec[-1][1]
        p = find_file(run, rel)
        if p is None:
            rep.note(f'{label}: APK file {rel} is not in the run folder; its bytes are not checked')
        elif sha12(p) != sha:
            rep.fail(f'CHANGED AFTER APPROVAL {rel}: needs a new approval ({label} was given on {sha}, the file is now {sha12(p)})')
        else:
            rep.note(f'{label}: APK file {rel} still has hash {sha}')
    for ver in CANVAS_VER.findall(e):
        rep.note(f'{label}: given on the review canvas, version {ver} (a published page, no file to hash)')
    for rel, sha in FILE_SHA.findall(e):
        if VERSION_TOKEN.match(rel):   # "v1.2 sha …": a version, not a file (T6-45)
            continue
        p = find_file(run, rel)
        if p is None:
            rep.note(f'{label}: {rel} is not in the run folder; its bytes are not checked')
        elif sha not in (body_sha12(p), sha12(p)):   # the body's hash (line 1's stamp left out), or the whole file's
            rep.fail(f'CHANGED AFTER APPROVAL {rel}: needs a new approval ({label} was given on {sha}, the file is now {body_sha12(p)})')
        else:
            rep.note(f'{label}: {rel} still has hash {sha}')


def gate_status(log, need):
    """(line or None, problem or None) for one requirement: the latest such line, with a person's words."""
    name, pat, words = need
    line = last_line(log, pat)
    if not line:
        return None, f'{name}: no line in the gate log'
    if words and not WORDS.search(line[2]):
        return line, f'{name}: the line at {line[1]} carries no person\'s words ("by <name> ... "<words>"")'
    return line, None


def cmd_ready(a):
    """Fail-closed check before a costly or outward stage: the gates it needs passed on a person's words, no stage is
    still STALE, and no file an approval named by its hash has changed since."""
    stage = a.stage.upper()
    rep = Report(f'ready {stage}')
    path = Path(a.notebook)
    log = gate_log(read(a.notebook))
    run = path.resolve().parent
    if not log:
        rep.fail('no gate-log lines in the notebook')
        return rep.done()
    for need in READY[stage]:
        line, problem = gate_status(log, need)
        if problem:
            rep.fail(f'MISSING {problem}')
            continue
        rep.note(f'OK {need[0]}: line at {line[1]}')
        check_binding(rep, run, log, line, need[0].split(':')[0])
    if stage in ('F8', 'F9'):
        wc, sb = last_line(log, WV[0][1]), last_line(log, WV[1][1])
        amended = last_line(log, r'\bWORKFLOW AMENDED v\d+|^PRD CHANGED\b')
        changed = last_line(log, r'^STORYBOARD CHANGED\b')
        if wc and amended and amended[0] > wc[0]:
            rep.fail(f'MISSING Review 1 again: the workflow changed at {amended[1]}, after it was confirmed at {wc[1]}')
        if sb and changed and changed[0] > sb[0]:
            rep.fail(f'MISSING Review 1 again: the storyboard changed at {changed[1]}, after it was locked at {sb[1]}')
    if stage == 'X1':
        acc = last_line(log, GE[1])
        builds = build_records(log)
        if acc and builds:
            sha = (APK_SHA.findall(acc[2]) or [None])[0]
            _i, rel, last = builds[-1]
            if sha and last != sha:
                rep.fail(f'CHANGED AFTER APPROVAL {rel}: needs a new approval (the last build is {last}, '
                         f'the solution was accepted on {sha})')
    closed = []
    for ts, s, e in open_stale(log, closed):
        if s == '?':
            rep.fail(f'STALE at {ts} names no stage and no later line closes it: "{e[:70]}" '
                     f'(log a RECONCILED line quoting {ts} once it is settled)')
        else:
            rep.fail(f'STALE {s} (marked at {ts}) has no later line showing {s} done again')
    for ts, by in closed:
        rep.note(f'STALE at {ts} (names no stage) closed by {by}')
    if not rep.fails:
        rep.note(f'{stage} may start')
    return rep.done()


def _quiet(fn, ns):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = fn(ns)
    return code, [l.strip()[6:] for l in out.getvalue().splitlines() if l.strip().startswith('FAIL:')]


def _flow_files(app_dir, cov_text):
    named = re.search(r'Capture:\s*`?(\S+?flow\.json)', cov_text)
    cands = []
    if named:
        cands += [app_dir / named.group(1), app_dir / 'prototype' / named.group(1)]
    cands.append(app_dir / 'prototype' / 'flow.json')
    rest = sorted(app_dir.glob('prototype/*/flow.json'), key=lambda p: (-len(json.loads(p.read_text(encoding='utf-8')).get('screens') or {}), -p.stat().st_mtime))
    seen, out = set(), []
    for p in cands + rest:
        if p.is_file() and p.resolve() not in seen:
            seen.add(p.resolve())
            out.append(p)
    return out


def grade_coverage(run):
    trace, wf = run / 'PRD_TRACE.md', run / 'SOLUTION_WORKFLOW.md'
    if not trace.is_file() or not wf.is_file():
        return 'UNKNOWN', 'no PRD_TRACE.md or SOLUTION_WORKFLOW.md in the run folder'
    apps = [run / d for d in APP_DIRS if (run / d / 'COVERAGE.md').is_file()]
    if not apps:
        return 'FAIL', 'no final coverage file (<app>/COVERAGE.md)'
    code, fails = _quiet(cmd_workflow, argparse.Namespace(trace=str(trace), workflow=str(wf)))
    if code:
        return 'FAIL', f'the workflow does not place every app-facing rule: {fails[0]}'
    _, th, trows = load_trace(trace)
    reasons, total = [], 0
    for app_dir in apps:
        cov = app_dir / 'COVERAGE.md'
        text = cov.read_text(encoding='utf-8')
        app = file_app(text)
        corners = app_dir / 'CORNER_CASES.md'
        flows = _flow_files(app_dir, text)
        if not flows:
            return 'FAIL', f'{app_dir.name}: no prototype flow.json to check the coverage against'
        first = None
        for fl in flows:
            ns = argparse.Namespace(trace=str(trace), coverage=str(cov), flow=str(fl),
                                    corners=str(corners) if corners.is_file() else None)
            code, fails = _quiet(cmd_coverage, ns)
            if code == 0:
                break
            first = first or fails
        else:
            return 'FAIL', f'{app_dir.name}: the coverage check fails: {first[0]}'
        m = re.search(r'Verdict:\s*(PASS|PUSHBACK|BLOCK)', section(text, r'§0') or '')
        if not m or m.group(1) != 'PASS':
            return 'FAIL', f'{app_dir.name}: the coverage verdict is {m.group(1) if m else "missing"}, not PASS'
        h, rows = table_with(section(text, r'§1') or '', 'Status', 'Shown in')
        status = {clean(r[0]): clean(r[col(h, 'Status')]) for r in rows if col(h, 'Status') < len(r)}
        facing = [i for i, _ in app_facing(th, trows, app)]
        total += len(facing)
        bad = [f'{i} {status.get(i, "no row")}' for i in facing if status.get(i, 'no row') in ('no row', 'NOT BUILT', 'BLOCKED', 'PARTIAL')]
        if bad:
            return 'FAIL', f'{app_dir.name}: app-facing rules not covered: {", ".join(bad[:5])}'
        waiting = [i for i in facing if status.get(i, '').startswith('WAITING')]
        counts = {}
        for i in facing:
            k = status[i].split(' ')[0]
            counts[k] = counts.get(k, 0) + 1
        reasons.append(f'{app_dir.name} {len(facing)} rules (' + ', '.join(f'{v} {k}' for k, v in sorted(counts.items()))
                       + (f'; waiting on the PRD owner: {", ".join(waiting)}' if waiting else '') + ')')
    return 'PASS', 'every app-facing rule is placed in the workflow and covered in the build: ' + '; '.join(reasons)


def grade_gates(log):
    needs = [('W·V',) + WV[0][1:], ('W·V lock',) + WV[1][1:], ('L·F',) + LF[1:], ('F',) + GF[1:],
             ('L·E',) + LE[1:], ('E',) + GE[1:]]
    missing = []
    for need in needs:
        _line, problem = gate_status(log, need)
        if problem:
            missing.append(problem)
    if missing:
        return 'FAIL', '; '.join(missing)
    return 'PASS', 'Reviews 1, 2 and 3 and both sign-offs each carry a person\'s words'


def grade_apk(run, log):
    acc = last_line(log, GE[1])
    builds = build_records(log)
    if not builds:
        return 'FAIL', 'no build line names an APK file and its hash'
    if not acc:
        return 'FAIL', 'no SOLUTION ACCEPTED line, so no accepted APK'
    sha = (APK_SHA.findall(acc[2]) or [None])[0]
    if not sha:
        return 'FAIL', 'the SOLUTION ACCEPTED line names no APK hash'
    _i, rel, last = builds[-1]
    if last != sha:
        return 'FAIL', f'the last build ({rel}, {last}) is not the accepted APK {sha}'
    p = find_file(run, rel)
    if p is not None and sha12(p) != sha:
        return 'FAIL', f'CHANGED AFTER APPROVAL {rel}: the file is now {sha12(p)}, accepted on {sha}'
    return 'PASS', f'the accepted APK {sha} is the last build ({rel}' + (', bytes checked)' if p else ', file not in the folder)')


def grade_prototype(run, log):
    line = last_line(log, r'^PROTOTYPE PUBLISHED \(pass E')
    if not line:
        return 'FAIL', 'no PROTOTYPE PUBLISHED (pass E) line'
    if not re.search(r'\bparity PASS\b', line[2]):
        return 'FAIL', f'the pass-E prototype at {line[1]} does not say parity PASS'
    m = re.search(r'(https?://\S+|[\w./-]+\.html)', line[2])
    if m and not m.group(1).startswith('http') and find_file(run, m.group(1)) is None:
        return 'FAIL', f'the prototype page {m.group(1)} is not in the run folder'
    return 'PASS', f'pass-E prototype published at {line[1]}, parity PASS' + (f', {m.group(1)}' if m else '')


def grade_flags(log):
    bad = [f'STALE {s} (marked at {ts}) never done again' for ts, s, _e in open_stale(log)]
    last = {}
    for _i, ts, e in log:
        for m in re.finditer(r'\bCRITIC (PRD|WORKFLOW|COVERAGE) mode on [^—]*?— (PASS|PUSHBACK|BLOCK)\b', e):
            last[m.group(1)] = (ts, m.group(2))
    bad += [f'the last {mode} critic verdict ({ts}) is BLOCK' for mode, (ts, v) in last.items() if v == 'BLOCK']
    if bad:
        return 'FAIL', '; '.join(bad)
    return 'PASS', 'no stage left stale; last critic verdicts: ' + (', '.join(f'{k} {v[1]}' for k, v in sorted(last.items())) or 'none logged')


TECH_LABEL = re.compile(r'\btech\b|\bsolution page\b', re.I)   # a link labelled as the tech page or tech prototype
TECH_FILE = re.compile(r'handoff(?:\.responsive)?\.html|\bprototype\.html', re.I)   # its files, unless labelled as one of the three
THREE_PAGES = re.compile(r'\beveryone\b|\bcanvas\b|\bbuilt app\b', re.I)


def grade_handoff(log):
    """The hand-over is three linked pages (everyone, canvas, built app) and handoff.md on the ticket (2026-12-11,
    STA-128). A published link to the tech solution page or the tech prototype fails; a line naming no handoff.md is
    noted. Expected: HANDOFF PUBLISHED everyone <url> · canvas <url> · built app <url> · md <ticket>_tech_handoff.md"""
    pub = last_line(log, r'^HANDOFF PUBLISHED\b')
    line = pub or last_line(log, r'^X1 DONE\b')
    if not line:
        return 'FAIL', 'no HANDOFF PUBLISHED or X1 DONE line'
    for seg in re.split(r' \u00b7 |;', line[2]):
        seg = re.sub(r'\S*handoff\.md\b', '', seg)   # the .md on the ticket is wanted, "tech_handoff.md" included
        if re.search(r'https?://', seg) and (TECH_LABEL.search(seg) or (TECH_FILE.search(seg) and not THREE_PAGES.search(seg))):
            return 'FAIL', (f'the hand-over at {line[1]} publishes a tech page or tech prototype link ("{seg.strip()[:80]}"): '
                            'only the everyone prototype, the canvas and the built app page go out; tech gets handoff.md')
    note = '' if re.search(r'handoff\.md\b', line[2]) else '; INFO: the line names no handoff.md (<ticket>_tech_handoff.md on the ticket)'
    return 'PASS', f'hand-over recorded at {line[1]}' + note


GRADE_DIMS = [('a', 'Every app-facing PRD rule covered'), ('b', 'Every gate passed on a person\'s words'),
              ('c', 'The accepted APK is the last build'), ('d', 'The prototype exists'),
              ('e', 'No blocking flag left open'), ('f', 'Handed over'), ('g', 'Hours to final approval')]


def grade(run):
    run = Path(run)
    nb = run / 'MISSION_NOTEBOOK.md'
    text = nb.read_text(encoding='utf-8') if nb.is_file() else ''
    log = gate_log(text)
    res = {}
    res['a'] = grade_coverage(run)
    if not log:
        for k in 'bcdef':
            res[k] = ('UNKNOWN', 'no gate log (MISSION_NOTEBOOK.md)')
    else:
        res['b'] = grade_gates(log)
        res['c'] = grade_apk(run, log)
        res['d'] = grade_prototype(run, log)
        res['e'] = grade_flags(log)
        res['f'] = grade_handoff(log)
    sc = score(text) if log else {'Review 3 passed': None, 'slug': run.name}
    h = sc['Review 3 passed']
    res['g'] = ('INFO', f'{h} h from the start to SOLUTION ACCEPTED (wall clock, waiting included)' if h is not None
                else 'no SOLUTION ACCEPTED line, so no time')
    overall = 'PASS' if all(res[k][0] == 'PASS' for k in 'abcdef') else 'FAIL'
    slug = sc.get('slug') if sc.get('slug') not in (None, '?') else run.name
    return slug, res, overall, h


def grade_md(slug, res, overall, hours):
    failed = [name for k, name in GRADE_DIMS[:6] if res[k][0] != 'PASS']
    L = [f'# Run grade: {slug}',
         '> **In plain words** · Whether this run delivered what a finished run must, judged on what it left behind, not on the order of its steps.',
         f'> - **What it says:** {"the run delivered everything a finished run needs" if overall == "PASS" else "the run falls short on: " + "; ".join(n.lower() for n in failed)}'
         + (f'; final approval came {hours} h after the start.' if hours is not None else '.'),
         '> - **What you need to do:** nothing. The learning helper reads this beside the run score.', '',
         f'Overall: **{overall}** (PASS only when the first six rows pass) · Written by `s2dcheck.py grade` from the run folder.', '',
         '| | Dimension | Result | Why |', '|---|---|---|---|']
    for k, name in GRADE_DIMS:
        r, why = res[k]
        L.append(f'| {k} | {name} | {r} | {why.replace("|", "/")} |')
    return '\n'.join(L) + '\n'


def cmd_grade(a):
    run = Path(a.run_dir)
    if not run.is_dir():
        sys.exit(f'no such folder: {a.run_dir}')
    slug, res, overall, hours = grade(run)
    md = grade_md(slug, res, overall, hours)
    if a.out:
        Path(a.out).write_text(md, encoding='utf-8')
        print(f'grade: written {a.out}')
    print(md)
    print(f'grade: {overall}')
    return 0 if overall == 'PASS' else 1


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('ids'); s.add_argument('prd'); s.add_argument('--id-regex')
    s = sub.add_parser('trace'); s.add_argument('prd'); s.add_argument('trace'); s.add_argument('--id-regex')
    s = sub.add_parser('workflow'); s.add_argument('trace'); s.add_argument('workflow')
    s = sub.add_parser('asks'); s.add_argument('files', nargs='+')
    s = sub.add_parser('corners'); s.add_argument('workflow'); s.add_argument('corners')
    s.add_argument('--pass-f', help="the pass-F snapshot whose CC- ids must all be in the corner-case file (default: pass-F/ beside it)")
    s = sub.add_parser('coverage'); s.add_argument('trace'); s.add_argument('coverage'); s.add_argument('flow'); s.add_argument('--corners')
    s = sub.add_parser('storyboard'); s.add_argument('workflow'); s.add_argument('storyboard')
    s = sub.add_parser('reviewproto'); s.add_argument('workflow'); s.add_argument('proto')
    sub.add_parser('paths')
    s = sub.add_parser('context'); s.add_argument('--builder'); s.add_argument('--context')
    s = sub.add_parser('amends'); s.add_argument('pass_f'); s.add_argument('app')
    s = sub.add_parser('plain'); s.add_argument('run')
    s = sub.add_parser('score'); s.add_argument('notebook'); s.add_argument('--out')
    s = sub.add_parser('compare'); s.add_argument('a'); s.add_argument('b'); s.add_argument('--a-name', default='A'); s.add_argument('--b-name', default='B'); s.add_argument('--out')
    s = sub.add_parser('budget'); s.add_argument('--map')
    s = sub.add_parser('delegated'); s.add_argument('notebook'); s.add_argument('--since')
    s = sub.add_parser('promised'); s.add_argument('notebook')
    s = sub.add_parser('logline'); s.add_argument('notebook'); s.add_argument('entry', nargs='+', help='the entry: one quoted argument, or its words (joined by single spaces)'); s.add_argument('--now', help=argparse.SUPPRESS); s.add_argument('--dry-run', action='store_true')
    s.add_argument('--at', help='HH:MM or YYYY-MM-DD HH:MM: back-date an event, never before the last line nor after the clock')
    s = sub.add_parser('names'); s.add_argument('lane'); s.add_argument('--plan', nargs='+', required=True)
    s.add_argument('--doctrine', nargs='+', help="the lane's own skill and doctrine files: names they give are not made up")
    s.add_argument('--repo'); s.add_argument('--base')
    s = sub.add_parser('sha'); s.add_argument('files', nargs='+')
    s = sub.add_parser('baseline'); s.add_argument('baseline'); s.add_argument('--screens')
    s = sub.add_parser('ready'); s.add_argument('notebook'); s.add_argument('stage', type=str.upper, choices=sorted(READY))
    s = sub.add_parser('grade'); s.add_argument('run_dir'); s.add_argument('--out')
    a = p.parse_args(argv)
    if a.cmd == 'names' and bool(a.repo) != bool(a.base):
        p.error('names: --repo and --base go together')
    return {'ids': cmd_ids, 'trace': cmd_trace, 'workflow': cmd_workflow, 'asks': cmd_asks, 'corners': cmd_corners,
            'coverage': cmd_coverage, 'storyboard': cmd_storyboard, 'reviewproto': cmd_reviewproto, 'paths': cmd_paths,
            'context': cmd_context, 'amends': cmd_amends, 'plain': cmd_plain, 'score': cmd_score, 'compare': cmd_compare, 'budget': cmd_budget,
            'delegated': cmd_delegated, 'promised': cmd_promised, 'logline': cmd_logline, 'names': cmd_names,
            'baseline': cmd_baseline, 'ready': cmd_ready, 'grade': cmd_grade, 'sha': cmd_sha}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
