#!/usr/bin/env bash
# lint-folder.sh — mechanical checks for a workflow context folder.
#
# Usage:  lint-folder.sh [--partial] <folder> [<terminology-file>]
#   folder: context/04-workflow-context/<slug>   (checks 00-core.md, 01-actions.md, 02-lifecycles.md,
#           <SLUG>-TERMINOLOGY.md and steps/*.md; ABBREV also checks _maintainer/issues-register.md)
#   terminology-file: defaults to the first 00-global-context/Wiom-Operational-Terminology.md found above <folder>
#   --partial: while an author is still writing, don't report the folder's files that don't exist yet.
#
# Conventions the checks rely on (TEMPLATE.md):
#   02-lifecycles.md headings are `### <Lifecycle> · <owning system>`; a states table starts `| State |`, a
#   transitions table `| From → To |`. Issues-register entries are `### ISS-<PFX>-NN · <title>` with the severity
#   in the heading or on a `Severity:` line below it. Every `## ` section of 01-actions.md is an actor. An issue id
#   with another folder's prefix must be Critical in that sibling folder's register.
#
# Output: one tagged line per finding.
#   Errors (exit 1 if any):  LAYOUT: CODEREF: TERM: ABBREV: IDENT: STATE: SWITCH: HEADING: DIAGRAM: HAZARD: DUPLICATE: LINK: LABEL:
#                            INVENTORY: (every _maintainer/interfaces/ row ended) ONEHOME: (a core ₹ figure has a home elsewhere)
#   Review (an agent or a person decides): SIZE: PASSIVE: LONGWORD: ABSOLUTE: FIXED:
# STATE checks `Lifecycle: STATE` and `Lifecycle: FROM → TO` references and any UPPER_SNAKE word; it does not
# check `Interface: action` references.
# Text inside backticks and fenced blocks is skipped for TERM, SWITCH, DUPLICATE and the review checks.
set -u
partial=0
if [ "${1:-}" = "--partial" ]; then partial=1; shift; fi
folder="${1:?folder required}"
term="${2:-}"
python3 - "$folder" "$term" "$partial" <<'PY'
import re, sys, os, glob
folder, termfile, partial = os.path.realpath(sys.argv[1]), sys.argv[2], sys.argv[3] == '1'
if not termfile:
    d = folder
    while d != os.path.dirname(d):
        c = os.path.join(d, '00-global-context', 'Wiom-Operational-Terminology.md')
        if os.path.exists(c): termfile = c; break
        d = os.path.dirname(d)
errors = 0
def out(tag, f, line, msg, err=True):
    global errors
    print(f"{tag}: {os.path.relpath(f, folder)}:{line}: {msg}")
    if err: errors += 1

core = os.path.join(folder, '00-core.md')
steps = sorted(glob.glob(os.path.join(folder, 'steps', '*.md')))
register = os.path.join(folder, '_maintainer', 'issues-register.md')
slug = os.path.basename(folder)
termf = os.path.join(folder, slug.upper() + '-TERMINOLOGY.md')
actions = os.path.join(folder, '01-actions.md')
lifec = os.path.join(folder, '02-lifecycles.md')
files = [f for f in [core, actions, lifec, termf] + steps if os.path.exists(f)]

# ---------- LAYOUT
def missing(f, msg):
    if not partial: out('LAYOUT', f, 0, msg)
if not os.path.exists(core): missing(core, 'missing')
if not steps: missing(os.path.join(folder, 'steps'), 'no workflow step files')
for old in ('issues', 'stages', 'issues.md', 'observables.md'):
    if os.path.exists(os.path.join(folder, old)): out('LAYOUT', os.path.join(folder, old), 0, 'old layout left behind')
if not os.path.exists(register): missing(register, 'missing (every known defect lives here)')
if not os.path.exists(termf): missing(termf, 'missing (this workflow\'s own words; see TERMINOLOGY-TEMPLATE.md)')
if not os.path.exists(actions): missing(actions, 'missing (front-end view: each actor\'s actions)')
if not os.path.exists(lifec): missing(lifec, 'missing (back-end view: each entity\'s state lifecycles)')

# ---------- lifecycles: parse states and transitions (used by STATE and ABBREV)
lifecycles = {}   # name -> {'states': set(), 'trans': set(), 'line': n}
if os.path.exists(lifec):
    cur = None; mode = None
    for i, l in enumerate(open(lifec, encoding='utf-8'), 1):
        if l.startswith('### ') and '·' not in l:
            out('STATE', lifec, i, 'lifecycle heading must be "### <Lifecycle> · <owning system>"'); cur = None; mode = None; continue
        m = re.match(r'^### (.+?)\s*·', l)
        if m:
            cur = m.group(1).strip(); lifecycles[cur] = {'states': set(), 'trans': set(), 'line': i}; mode = None; continue
        if l.startswith('## '): cur = None; mode = None; continue
        if cur is None or not l.startswith('|'): 
            if not l.startswith('|'): mode = None
            continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        if re.match(r'^-+$', cells[0].replace(':', '')): continue
        if cells[0].lower() == 'state': mode = 'states'; continue
        if cells[0].lower().startswith('from'): mode = 'trans'; continue
        if mode == 'states':
            v = re.sub(r'[*`]', '', cells[0]).strip()
            if re.fullmatch(r'[A-Z][A-Z0-9_]*', v): lifecycles[cur]['states'].add(v)
            else: out('STATE', lifec, i, f'"{cells[0]}" is not a code state value (uppercase, exact)')
        elif mode == 'trans':
            m2 = re.match(r'^(.+?)\s*→\s*([A-Z][A-Z0-9_]*)$', re.sub(r'[*`]', '', cells[0]).strip())
            if not m2: out('STATE', lifec, i, f'"{cells[0]}" is not "FROM → TO"'); continue
            for fr in [x.strip() for x in m2.group(1).split(',')]:
                if fr != '(new)' and fr not in lifecycles[cur]['states']:
                    out('STATE', lifec, i, f'{cur}: {fr} is not in its states table')
                lifecycles[cur]['trans'].add((fr, m2.group(2)))
            if m2.group(2) not in lifecycles[cur]['states']:
                out('STATE', lifec, i, f'{cur}: {m2.group(2)} is not in its states table')
    for n, d in lifecycles.items():
        if not d['states']: out('STATE', lifec, d['line'], f'{n}: no states table')
all_states = set().union(*[d['states'] for d in lifecycles.values()]) if lifecycles else set()

def prose_lines(f):
    fence = False
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if l.strip().startswith('```'): fence = not fence; continue
        if fence: continue
        yield i, re.sub(r'`[^`]*`', '', l)

# ---------- SIZE (review only)
for f in files:
    print(f"SIZE: {os.path.relpath(f, folder)}:0: {len(open(f, encoding='utf-8').read().split())} words")

# ---------- CODEREF (anywhere, fenced blocks included)
code_pat = re.compile(r'\.(java|kt|kts|py|tsx?|jsx?|ya?ml|sql|cs)\b|/api/|src/main|\bcsp-os-yaml\b|\bcustomer-java\b|'
                      r'\bbooking-service-java\b|\bwiom-hub\b|\bCustomerApp-KOTLIN\b|\bwiom-csp-app\b|\bTechnician-App\b|'
                      r'\b[a-z]+(?:-[a-z0-9]+)*-(?:service|svc|java|kotlin|net|app|api)\b|'
                      r'\b[0-9a-f]{9,40}\b|\b[A-Z][a-z]+(Service|Controller|Impl|Repository|ViewModel|Screen)\b')
for f in files:
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        for m in code_pat.finditer(l): out('CODEREF', f, i, m.group(0))

# ---------- TERM: global retired (§8 table) and "Banned, never used" terms
terms = set()
if os.path.exists(termfile):
    t = open(termfile, encoding='utf-8').read()
    sec8 = re.search(r'## 8\. Deprecated terms(.*?)\n## ', t, re.S)
    if sec8:
        body = sec8.group(1)
        for row in re.findall(r'^\| ([^|]+) \|', body, re.M):
            if row.strip().lower() in ('retired term', '---'): continue
            for w in row.split(','):
                w = w.strip()
                if re.search(r'in product contexts|prioritisation|success marker|^lead$|^lottery$', w, re.I): continue
                if w: terms.add(w.lower())
        never = re.search(r'\*\*Banned, never used\.\*\*[^:]*:(.*?)(?:, and bare|\. Replacements|$)', body, re.S)
        if never:
            for w in never.group(1).split(','):
                w = w.strip()
                if w and 'bare' not in w: terms.add(w.lower())
else:
    print(f'TERM: terminology file not found: {termfile}'); errors += 1
term_pats = [(w, re.compile(r'(?<![\w-])' + re.escape(w) + r'(?![\w-])', re.I)) for w in sorted(terms)]
for f in files:
    for i, l in prose_lines(f):
        for w, p in term_pats:
            if p.search(l): out('TERM', f, i, f'retired/banned term "{w}"')

# ---------- ABBREV: abbreviations only where a terminology file defines them (WRITING-RULES.md, "Abbreviations")
# Allowed: terms and acronyms in the global terminology files' tables (not their deprecated sections), codes in the
# folder's terminology file (first column), and a short list of common abbreviations.
keep_phrases = re.compile(r'ISS-[A-Z0-9]+-\d+|\b[A-Z][\w-]* OS\b|\bQ(10|[1-9])\b')
keep_words = {'UNKNOWN', 'DRAFT', 'OS', 'SMS', 'PIN', 'PDF', 'URL', 'API', 'GST', 'KYC', 'TDS', 'PAN'}
abbr = re.compile(r'(?<![\w-])[A-Z][A-Z0-9]+s?(?![\w-])')
def table_abbrevs(path, cols):
    found = set(); skip = False
    if not path or not os.path.exists(path): return found
    for l in open(path, encoding='utf-8'):
        if l.startswith('#'): skip = bool(re.search(r'deprecated|retired', l, re.I)); continue
        if skip or not l.startswith('|') or set(l.strip()) <= set('|-: '): continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        for k in cols:
            if k < len(cells):
                for m in abbr.finditer(re.sub(r'`[^`]*`', '', cells[k])): found.add(m.group(0).rstrip('s') if m.group(0).endswith('s') and len(m.group(0)) > 2 else m.group(0))
    return found
gdir = os.path.dirname(termfile) if termfile else ''
keep_words |= table_abbrevs(termfile, [0, 2])
keep_words |= table_abbrevs(os.path.join(gdir, 'Wiom-System-Terminology.md') if gdir else '', [0, 1])
keep_words |= table_abbrevs(termf, [0])
keep_words |= {w + 's' for w in list(keep_words)}
def mermaid_visible(l, kind):
    # Only text a reader sees. Ids of participants, nodes and states are never shown, so they're skipped.
    m = re.match(r'\s*(?:participant|actor)\s+\S+\s+as\s+(.*)', l)
    if m: return m.group(1)
    if kind in ('sequenceDiagram', 'stateDiagram'):
        if re.match(r'\s*(alt|else|opt|loop|par|and|critical|break|rect)\b', l): return re.sub(r'^\s*\w+', '', l)
        return l.split(':', 1)[1] if ':' in l else ''
    vis = re.findall(r'\[([^\]]*)\]|\(([^)]*)\)|\{([^}]*)\}|\|([^|]*)\||"([^"]*)"', l)
    return ' '.join(' '.join(x) for x in vis)
def abbrev_lines(f):
    # Prose (backticks removed) plus the visible text of mermaid diagrams.
    fence = None; kind = None
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        st = l.strip()
        if st.startswith('```'):
            fence = None if fence is not None else st[3:].strip(); kind = None; continue
        if fence is None: yield i, re.sub(r'`[^`]*`', '', l)
        elif fence == 'mermaid':
            if kind is None:
                kind = (re.match(r'\s*(\w+)', l) or [None, ''])[1].replace('-v2', ''); continue
            yield i, mermaid_visible(re.sub(r'`[^`]*`', '', l), kind)
for f in files + ([register] if os.path.exists(register) else []):
    for i, l in abbrev_lines(f):
        for m in abbr.finditer(keep_phrases.sub(' ', l)):
            if m.group(0) not in keep_words and m.group(0) not in all_states: out('ABBREV', f, i, f'{m.group(0)}: no terminology file defines it (define it in the folder terminology file, or spell it out)')

# ---------- IDENT: code identifiers live once, in the terminology file
labels_ok = {'UNKNOWN', 'inferred', 'code default'}
ident = re.compile(r'`([^`]+)`')
for f in [core, actions, lifec] + steps:
    if not os.path.exists(f): continue
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        for m in ident.finditer(l):
            t = m.group(1)
            if t in labels_ok or t.startswith('ISS-') or t.endswith('.md') or t.startswith('steps/'): continue
            if t in all_states or re.match(r'^[A-Z][\w ]*: ', t): continue
            if re.search(r'[A-Z]{2,}|_|[a-z][A-Z]', t): out('IDENT', f, i, f'`{t}`: give identifiers only in the terminology file')

# ---------- STATE: references resolve; no invented states anywhere
if lifecycles:
    names = '|'.join(re.escape(n) for n in sorted(lifecycles, key=len, reverse=True))
    tref = re.compile(r'\b(' + names + r'): ((?:\(new\)|[A-Z][A-Z0-9_]*)(?:, [A-Z][A-Z0-9_]*)*) → ([A-Z][A-Z0-9_]*)')
    sref = re.compile(r'\b(' + names + r'): ([A-Z][A-Z0-9_]*)\b(?! →)')
    under = re.compile(r'(?<![\w`-])[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+(?![\w`-])')
    loose = re.compile(r'\b(?i:(' + names + r')): [A-Z(][A-Z0-9_(), ]*\s*(->|-->)')
    for f in [core, actions, lifec] + steps:
        if not os.path.exists(f): continue
        for i, l in abbrev_lines(f):
            for m in under.finditer(l):
                if m.group(0) not in all_states: out('STATE', f, i, f'{m.group(0)} looks like a state but no lifecycle has it')
        for i, l in enumerate(open(f, encoding='utf-8'), 1):
            if loose.search(l): out('STATE', f, i, 'write transitions with "→", not "->"')
            for m in re.finditer(r'\b(?i:(' + names + r')): (?=[A-Z][A-Z0-9_]*\b|\(new\))', l):
                if m.group(1) not in lifecycles: out('STATE', f, i, f'"{m.group(1)}": write the lifecycle name exactly as its heading')
            for m in tref.finditer(l):
                n = m.group(1)
                for fr in [x.strip() for x in m.group(2).split(',')]:
                    if (fr, m.group(3)) not in lifecycles[n]['trans']:
                        out('STATE', f, i, f'{n}: {fr} → {m.group(3)} is not in its transitions table')
            for m in sref.finditer(l):
                if m.group(2) not in lifecycles[m.group(1)]['states']:
                    out('STATE', f, i, f'{m.group(1)}: {m.group(2)} is not one of its states')

# ---------- SWITCH
sw = re.compile(r'\b(switched off|turned off|disabled)\b', re.I)
for f in files:
    for i, l in prose_lines(f):
        if sw.search(l) and not re.search(r'removed in code|build flag|remote flag', l, re.I):
            out('SWITCH', f, i, sw.search(l).group(0))

# ---------- PRODCONFIG: production configuration is out of scope (TEMPLATE.md rule (4), owner 2026-10-14)
pc = re.compile(r'prod UNKNOWN|prod(uction)? config|off in prod|on in prod|in production config|application-prod|set in production|production (value|setting|env)', re.I)
for f in files + ([register] if os.path.exists(register) else []):
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if pc.search(l) and not re.search(r'out of scope|rule \(4\)', l):
            out('PRODCONFIG', f, i, f'"{pc.search(l).group(0)}": production configuration is out of scope (TEMPLATE.md rule (4))')

# ---------- HEADING
step_heads = ['Boundary', 'Flow', 'Rules, timers and money', 'Levers',
              'Upstream, downstream and interfaces', 'Design hazards', 'Unknowns']
for s in steps:
    hs = [re.sub(r'^##\s+(\d+\.\s*)?', '', l).strip() for l in open(s, encoding='utf-8') if l.startswith('## ')]
    for k, want in enumerate(step_heads):
        if k >= len(hs) or not hs[k].lower().startswith(want.lower()):
            out('HEADING', s, 0, f'heading {k+1} should be "{want}" (found "{hs[k] if k < len(hs) else "-"}")')
    if len(hs) > len(step_heads): out('HEADING', s, 0, f'{len(hs)} headings, expected {len(step_heads)}')
if os.path.exists(core):
    n = sum(1 for l in open(core, encoding='utf-8') if re.match(r'^## \d+\.', l))
    if n != 9: out('HEADING', core, 0, f'{n} numbered sections, expected 9')

# ---------- DIAGRAM
if os.path.exists(core):
    txt = open(core, encoding='utf-8').read()
    if len(re.findall(r'```mermaid\s*\n\s*(flowchart|graph)', txt)) < 2:
        out('DIAGRAM', core, 0, 'needs two mermaid flowcharts (systems map in §3, journey in §4)')
for s in steps:
    if not re.search(r'```mermaid\s*\n\s*sequenceDiagram', open(s, encoding='utf-8').read()):
        out('DIAGRAM', s, 0, 'needs a mermaid sequenceDiagram in §2')
def sections(f):
    secs = re.split(r'^## ', open(f, encoding='utf-8').read(), flags=re.M)[1:]
    return [(x.split('\n', 1)[0].strip(), x) for x in secs]
if os.path.exists(actions):
    for title, body in sections(actions):
        if not re.search(r'```mermaid\s*\n\s*(flowchart|graph)', body):
            out('DIAGRAM', actions, 0, f'actor "{title}" needs a mermaid flowchart')
if os.path.exists(lifec):
    for title, body in sections(lifec):
        if title.lower().startswith('measures'): continue
        if not re.search(r'```mermaid\s*\n\s*stateDiagram', body):
            out('DIAGRAM', lifec, 0, f'entity "{title}" needs a mermaid stateDiagram for its main lifecycle')
        for blk in re.findall(r'```mermaid\s*\n\s*stateDiagram[^\n]*\n(.*?)```', body, re.S):
            for a, b in re.findall(r'^\s*(\[\*\]|[A-Z][A-Z0-9_]*)\s*-->\s*(\[\*\]|[A-Z][A-Z0-9_]*)', blk, re.M):
                for v in (a, b):
                    if v != '[*]' and v not in all_states: out('STATE', lifec, 0, f'diagram in "{title}": {v} is not in any states table')

# ---------- HAZARD: every id in the folder exists in a register and is Critical. An id with this folder's prefix
# must be in this folder's register; an id with another prefix must be in a sibling folder's register (a hazard
# another workflow owns, cited where it bites here).
def read_register(path):
    sev = {}
    if not os.path.exists(path): return sev
    cur_id = None
    for l in open(path, encoding='utf-8'):
        m = re.match(r'^#{2,4} (ISS-[A-Z0-9]+-\d+)\b(.*)', l)
        if m:
            cur_id = m.group(1)
            s = re.search(r'\b(Critical|High|Medium|Low)\b', m.group(2)); sev[cur_id] = s.group(1) if s else None
            continue
        ms = re.match(r'^[-*\s]*\**Severity:?\**:?\s*\**(Critical|High|Medium|Low)\b', l, re.I)
        if ms and cur_id and sev.get(cur_id) is None: sev[cur_id] = ms.group(1).capitalize()
        m2 = re.match(r'^\| (ISS-[A-Z0-9]+-\d+) \|(.*)', l)
        if m2 and m2.group(1) not in sev:
            s = re.search(r'\b(Critical|High|Medium|Low)\b', m2.group(2)); sev[m2.group(1)] = s.group(1) if s else 'Low'
    return sev
pfx = lambda iid: iid.rsplit('-', 1)[0]
sev = read_register(register)
own_pfx = {pfx(k) for k in sev}
sibling_sev = {}
for reg in glob.glob(os.path.join(os.path.dirname(folder), '*', '_maintainer', 'issues-register.md')):
    if os.path.realpath(reg) != os.path.realpath(register):
        sibling_sev.update(read_register(reg))
for f in files:
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'ISS-[A-Z0-9]+-\d+', l):
            iid = m.group(0)
            if pfx(iid) in own_pfx or not own_pfx:
                if iid not in sev: out('HAZARD', f, i, f'{iid} not in _maintainer/issues-register.md')
                elif sev[iid] != 'Critical': out('HAZARD', f, i, f'{iid} is {sev[iid]} in the register; only Critical issues belong in the folder')
            elif iid not in sibling_sev: out('HAZARD', f, i, f'{iid} is not in any sibling folder\'s issues register')
            elif sibling_sev[iid] != 'Critical': out('HAZARD', f, i, f'{iid} is {sibling_sev[iid]} in its folder\'s register; only Critical issues belong in a folder')

# ---------- INVENTORY: every interface inventory row ends as an action row or "not design-level: <reason>"
# Rows are `### Interface: …` sections (or bold row titles) each with an "Ends as:" line, or table rows with an
# "Ends as" column. Every "Ends as" value is checked; a section with no "Ends as" line is reported.
invdir = os.path.join(folder, '_maintainer', 'interfaces')
def check_ends(inv, i, v, act_txt):
    v = v.strip().strip('`* ')
    if re.fullmatch(r'\(.*\)|[-–—]*|tbd|todo', v, re.I): v = ''   # placeholders left for the author
    if not v:
        if not partial: out('INVENTORY', inv, i, 'row not ended: write "action: <Interface: action>" or "not design-level: <reason>"')
    elif v.lower().startswith('not design-level'):
        if len(v.split(':', 1)[-1].strip()) < 3: out('INVENTORY', inv, i, 'give the reason after "not design-level:"')
    elif v.lower().startswith('action:'):
        if partial: return   # 01-actions.md may not exist yet
        for ref in re.split(r';\s*action:\s*', v.split(':', 1)[1]):
            ref = ref.strip().strip('`')
            if ref and ref not in act_txt: out('INVENTORY', inv, i, f'"{ref}" is not in 01-actions.md')
    else:
        out('INVENTORY', inv, i, 'Ends as must start "action:" or "not design-level:"')
if not os.path.isdir(invdir):
    out('INVENTORY', folder, 0, 'no _maintainer/interfaces/: this folder has no closed interface inventory yet (SKILL.md step 3b)', err=False)
else:
    act_txt = open(actions, encoding='utf-8').read() if os.path.exists(actions) else ''
    ends_re = re.compile(r'^\s*[-*]*\s*\**Ends as:?\**:?\s*(.*)$')
    for inv in sorted(glob.glob(os.path.join(invdir, '*.md'))):
        hdr = None; sec = None; sec_line = 0; sec_ended = True; in_rows = True
        lines = open(inv, encoding='utf-8').read().split('\n')
        for i, l in enumerate(lines + ['## end'], 1):
            if l.startswith('## '):
                in_rows = not re.match(r'## (Not this workflow|Not read|Unreachable|Experiment|Remote)', l, re.I)
            if l.startswith('### ') or l.startswith('## '):
                if sec and not sec_ended and not partial: out('INVENTORY', inv, sec_line, f'"{sec[:60]}" has no "Ends as" line')
                sec = l[4:].strip() if (l.startswith('### ') and in_rows) else None; sec_line = i; sec_ended = False
                hdr = None; continue
            m2 = re.match(r'^\|\s*\**Ends as\**\s*\|(.*?)\|\s*$', l)
            if m2 and in_rows:   # two-column table: | Ends as | value |
                sec_ended = True; check_ends(inv, i, m2.group(1), act_txt); continue
            if l.startswith('|'):
                cells = [c.strip() for c in l.strip().strip('|').split('|')]
                if hdr is None: hdr = [c.lower() for c in cells]; continue
                if set(l.strip()) <= set('|-: ') or 'ends as' not in hdr: continue
                k = hdr.index('ends as'); check_ends(inv, i, cells[k] if len(cells) > k else '', act_txt); continue
            hdr = None
            m = ends_re.match(l) or re.search(r'Ends as\**\s*:\s*\**([^|`]*)', l)
            if m and in_rows:
                sec_ended = True; check_ends(inv, i, m.group(1), act_txt)

# ---------- ONEHOME: a rupee figure in the core must also be in the file that is its home (the core states no fact first)
if os.path.exists(core):
    others = ' '.join(open(f, encoding='utf-8').read() for f in files if f != core)
    others = re.sub(r'\s+', '', others)
    sec = ''
    for i, l in prose_lines(core):
        if l.startswith('## '): sec = l
        if sec.startswith('## 8.'): continue   # hand-offs describe another workflow's side; their home is here
        for m in re.finditer(r'₹\s?[\d,]+(?:\.\d+)?', l):
            amt = re.sub(r'\s+', '', m.group(0)).rstrip(',')
            if amt not in others: out('ONEHOME', core, i, f'{amt} is in the core but in no step, actions, lifecycles or terminology file: state it in its home first')

# ---------- DUPLICATE: the same sentence (12+ words) in two files
seen = {}
for f in files:
    txt = ' '.join(l for _, l in prose_lines(f))
    for sent in re.split(r'(?<=[.!?])\s+', txt):
        norm = re.sub(r'[^a-z0-9 ]', '', re.sub(r'\s+', ' ', sent.lower())).strip()
        if len(norm.split()) >= 12:
            seen.setdefault(norm, set()).add(f)
for norm, fs in seen.items():
    if len(fs) > 1:
        names = ', '.join(sorted(os.path.relpath(x, folder) for x in fs))
        out('DUPLICATE', sorted(fs)[0], 0, f'same sentence in {names}: "{norm[:90]}…"')

# ---------- LINK
for f in files:
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'\]\(([^)#\s]+\.md)(#[^)]*)?\)', l):
            tgt = os.path.normpath(os.path.join(os.path.dirname(f), m.group(1)))
            if not os.path.exists(tgt): out('LINK', f, i, m.group(1))

# ---------- LABEL
ok = {'UNKNOWN', 'inferred', 'code default'}
for f in files:
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        for m in re.finditer(r'`(implement\w*|infer\w*|deliberat\w*|accident\w*|intent[^`]*|code default[^`]*|prod config[^`]*|reported[^`]*)`', l):
            if m.group(1) not in ok: out('LABEL', f, i, f'`{m.group(1)}` is not an allowed label')
    for i, l in prose_lines(f):
        if re.search(r'\b(is|are) (fixed|required)\b', l):
            out('FIXED', f, i, 'check this isn\'t calling today\'s behaviour a fixed limit (the global context decides limits)', err=False)

# ---------- review heuristics
longw = ['utilise', 'utilize', 'leverage', 'demonstrate', 'approximately', 'terminate', 'facilitate', 'commence',
         'initiate', 'prior to', 'subsequent to', 'in order to', 'sufficient', 'regarding', 'additional', 'in the event that']
lw = re.compile(r'\b(' + '|'.join(re.escape(w) for w in longw) + r')\w*', re.I)
passive = re.compile(r'\b(is|are|was|were|be|been|being|gets|get|got)\s+(\w+ly\s+)?(\w+ed|\w+en|paid|sent|set|built|shown|told|made|held|kept|read|run|written)\b(?!\s+(to|by the time))', re.I)
absol = re.compile(r'\b(only|never|always|none|no record)\b', re.I)
scope = re.compile(r'\b(on the|in the|in any|for the|for a|at the|within|across|per|from the|of the|unless|except|server-side|in code)\b', re.I)
for f in files:
    for i, l in prose_lines(f):
        for m in lw.finditer(l): out('LONGWORD', f, i, m.group(0), err=False)
        m = passive.search(l)
        if m: out('PASSIVE', f, i, m.group(0), err=False)
        if absol.search(l) and not scope.search(l): out('ABSOLUTE', f, i, absol.search(l).group(0), err=False)

print(f'lint-folder: {errors} error(s)')
sys.exit(1 if errors else 0)
PY
