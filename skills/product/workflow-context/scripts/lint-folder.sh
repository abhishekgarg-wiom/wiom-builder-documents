#!/usr/bin/env bash
# lint-folder.sh — mechanical checks for a workflow context folder.
#
# Usage:  lint-folder.sh [--partial] [--review] [--since <git ref>] [--require-inventory] <folder> [<terminology-file>]
#   folder: context/04-workflow-context/<slug>   (checks 00-core.md, 01-actions.md, 02-lifecycles.md,
#           <SLUG>-TERMINOLOGY.md and steps/*.md; ABBREV, PRODCONFIG and ISSUE also check
#           _maintainer/issues-register.md)
#   terminology-file: defaults to the first 00-global-context/Wiom-Operational-Terminology.md found above <folder>
#   --partial: while an author is still writing, don't report the folder's files that don't exist yet.
#   --review: print the review lines. Without it, each review tag prints one count line (`COUNT: <TAG> <n>`).
#   --since <ref>: review lines only for lines changed since that git ref (untracked files count as changed).
#   --require-inventory: a folder with no _maintainer/interfaces/ is an INVENTORY error, not a review line.
#
# Conventions the checks rely on (TEMPLATE.md):
#   02-lifecycles.md headings are `### <Lifecycle> · <owning system>`; a states table starts `| State |`, a
#   transitions table `| From → To |`. Issues-register headings are
#   `### ISS-<PFX>-NN · <title> · <Severity> · <status> · step <NN-slug>`. Every `## ` section of 01-actions.md is
#   an actor. An issue id with another folder's prefix must be in that sibling folder's register.
#
# Output: one tagged line per finding.
#   Errors (exit 1 if any):  LAYOUT: CODEREF: TERM: ABBREV: IDENT: STATE: SWITCH: PRODCONFIG: HEADING: DIAGRAM:
#                            HAZARD: ISSUE: DUPLICATE: LINK: LABEL: ONEHOME: (a core ₹ figure has a home elsewhere)
#                            INVENTORY: (every _maintainer/interfaces/ row ended; with --require-inventory, the
#                            folder has one)
#   Review (an agent or a person decides; printed with --review): SIZE: PASSIVE: LONGWORD: ABSOLUTE: FIXED:
#                            PRODNOTE: (production configuration in builder-notes, sources or notes)
#                            INVENTORY: (no _maintainer/interfaces/, without --require-inventory)
#   Warning (always printed, no exit code): VERSION: (provenance.md's `Terminology: vX` is older than the global
#                            terminology files, or missing)
#   LINT: --since names a ref git can't diff against (exit 2). The last line is `lint-folder: N error(s)`.
# STATE checks `Lifecycle: STATE` and `Lifecycle: FROM → TO` references and any UPPER_SNAKE word; it does not
# check `Interface: action` references.
# Text inside backticks and fenced blocks is skipped for TERM, SWITCH, DUPLICATE and the review checks; TERM also
# skips text in double quotes (a screen's or message's own words, quoted).
set -u
partial=0; review=0; since=""; reqinv=0; pos=()
while [ $# -gt 0 ]; do
  case "$1" in
    --partial) partial=1 ;;
    --review) review=1 ;;
    --since) since="${2:?--since needs a git ref}"; shift ;;
    --require-inventory) reqinv=1 ;;
    *) pos+=("$1") ;;
  esac
  shift
done
folder="${pos[0]:?folder required}"
term="${pos[1]:-}"
python3 - "$folder" "$term" "$partial" "$review" "$since" "$reqinv" <<'PY'
import re, sys, os, glob, subprocess
folder, termfile, partial = os.path.realpath(sys.argv[1]), sys.argv[2], sys.argv[3] == '1'
show_review, since, require_inv = sys.argv[4] == '1', sys.argv[5], sys.argv[6] == '1'
if not termfile:
    d = folder
    while d != os.path.dirname(d):
        c = os.path.join(d, '00-global-context', 'Wiom-Operational-Terminology.md')
        if os.path.exists(c): termfile = c; break
        d = os.path.dirname(d)
errors = 0
review_lines = []   # (tag, file, line, text): printed at the end, with --review
def out(tag, f, line, msg, err=True):
    global errors
    text = f"{tag}: {os.path.relpath(f, folder)}:{line}: {msg}"
    if err:
        print(text); errors += 1
    else:
        review_lines.append((tag, f, line, text))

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
maint_ok = {'issues-register.md', 'builder-notes.md', 'sources.md', 'provenance.md', 'interfaces', 'notes'}
mdir = os.path.join(folder, '_maintainer')
if os.path.isdir(mdir):
    for e in sorted(os.listdir(mdir)):
        if e.startswith('.') or e in maint_ok: continue
        out('LAYOUT', os.path.join(mdir, e), 0, '_maintainer/ holds only issues-register.md, builder-notes.md, sources.md, '
            'provenance.md, interfaces/ and notes/ (TEMPLATE.md, "_maintainer"); delete or move this')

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
    out('SIZE', f, 0, f"{len(open(f, encoding='utf-8').read().split())} words", err=False)

# ---------- CODEREF (anywhere, fenced blocks included)
code_pat = re.compile(r'\.(java|kt|kts|py|tsx?|jsx?|ya?ml|sql|cs)\b|/api/|src/main|\bcsp-os-yaml\b|\bcustomer-java\b|'
                      r'\bbooking-service-java\b|\bwiom-hub\b|\bCustomerApp-KOTLIN\b|\bwiom-csp-app\b|\bTechnician-App\b|'
                      r'\b[a-z]+(?:-[a-z0-9]+)*-(?:service|svc|java|kotlin|net|app|api)\b|'
                      r'\b[0-9a-f]{9,40}\b|\b[A-Z][a-z]+(Service|Controller|Impl|Repository|ViewModel|Screen)\b')
# The terminology file's Identifier column may hold a service or repository name in backticks (TEMPLATE.md,
# "Terminology file"); nowhere else in the main files.
def identifier_cols(f):
    """Per line of a markdown file: the index of its table's "Identifier" column, if any."""
    cols, hdr = {}, None
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if not l.startswith('|'): hdr = None; continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        if hdr is None:
            hdr = next((k for k, c in enumerate(cells) if c.lower() == 'identifier'), -1); continue
        if hdr >= 0: cols[i] = hdr
    return cols
repo_name = re.compile(r'`[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)*`')
for f in files:
    idc = identifier_cols(f) if f == termf else {}
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if i in idc:
            cells = l.rstrip('\n').split('|')
            k = idc[i] + 1
            if k < len(cells): cells[k] = repo_name.sub('', cells[k])
            l = '|'.join(cells)
        for m in code_pat.finditer(l): out('CODEREF', f, i, m.group(0))

# ---------- TERM: words never to use in prose (WRITING-RULES.md, "Which file wins"). Sources: Operational §8 (its
# table and "Banned, never used"), every "Banned: …" and "**Deprecated: …**" note in an Operational Usage rule cell,
# and System §6's retired names.
# Not linted, with the reason:
# - "lead": also an English verb, and the skill's own word for a checker's finding (maintainer files only).
# - a list whose last item scopes it ("for this", "when the payout is meant", "in device context"), and an item
#   with a qualifier in brackets: banned only in one sense, which the checker judges.
# - GENERIC: everyday words banned only as a stand-in for one term ("payment" for recharge, "plan" for
#   customer entitlement); the checker judges them.
# A word that differs from its canonical term only by case (PAYG for PayG) is matched case-sensitively.
GENERIC = {'lead', 'owner', 'user', 'care', 'job', 'order', 'line', 'account', 'payment', 'package', 'pack', 'plan',
           'validity', 'subscription', 'buffer', 'extension', 'credit', 'deposit', 'bucket', 'balance', 'statement',
           'payout', 'incentive', 'commission', 'risk', 'liability', 'quota', 'limit', 'area', 'cluster', 'estimate',
           'latency', 'verification', 'acceptance', 'agreement', 'time', 'expert', 'confirm', 'module', 'ticket',
           'recharge', 'settlement', 'availability', 'bandwidth', 'throughput', 'device', 'router', 'box', 'hardware',
           'top-up', 'renewal'}   # renewal: its own pattern below ("ISP renewal" and "Renewal Validator" are canonical)
terms = {}   # word -> case-sensitive?
def add_term(w, canon=''):
    w = re.sub(r'[*`]', '', w).strip().rstrip('.').strip()
    if not w or w.lower() in GENERIC or re.search(r'[()]|\bbare\b|^any other|in product contexts|prioritisation|'
                                                   r'success marker', w, re.I): return
    cs = any(t.lower() == w.lower() and t != w for t in re.findall(r'[\w-]+', canon))
    terms[w if cs else w.lower()] = cs
def note_lists(cell):
    for m in re.finditer(r'\*\*Deprecated: ([^*]+?)\*\*', cell):
        yield [x for x in m.group(1).split(',')]
    for m in re.finditer(r'(?<![\w*])Banned: ([^.]*)\.', cell):
        lst = [x.strip() for x in m.group(1).split(',')]
        if lst and re.match(r'(for|in|when|as) ', lst[-1]): continue   # scoped: the checker judges it
        yield lst
gdir = os.path.dirname(termfile) if termfile else ''
sysfile = os.path.join(gdir, 'Wiom-System-Terminology.md') if gdir else ''
if os.path.exists(termfile):
    t = open(termfile, encoding='utf-8').read()
    sec8 = re.search(r'## 8\. Deprecated terms(.*?)\n## ', t, re.S)
    if sec8:
        body = sec8.group(1)
        for row in re.findall(r'^\| ([^|]+) \|', body, re.M):
            if row.strip().lower() in ('retired term', '---'): continue
            for w in row.split(','): add_term(w)
        never = re.search(r'\*\*Banned, never used\.\*\*[^:]*:(.*?)(?:, and bare|\. Replacements|$)', body, re.S)
        if never:
            for w in never.group(1).split(','):
                if 'bare' not in w: add_term(w)
    for l in t.split('\n'):
        if not l.startswith('| '): continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        if len(cells) < 4: continue
        for lst in note_lists(cells[-1]):
            for w in lst: add_term(w, re.sub(r'[*`]', '', cells[0]))
else:
    print(f'TERM: terminology file not found: {termfile}'); errors += 1
if sysfile and os.path.exists(sysfile):
    sec6 = re.search(r'## 6\. Deprecated[^\n]*\n(.*?)\n## ', open(sysfile, encoding='utf-8').read(), re.S)
    for row in re.findall(r'^\| ([^|]+) \|', sec6.group(1) if sec6 else '', re.M):
        if row.strip().lower() in ('retired name', '---'): continue
        for w in row.split(' · '):
            w = re.sub(r', for \w+$', '', w.strip())
            m = re.match(r'^(\w+)/(\w+) (.+)$', w)   # "Fraud/Financial Policy Violation"
            for x in ([f'{m.group(1)} {m.group(3)}', f'{m.group(2)} {m.group(3)}'] if m else [w]): add_term(x)
# "Recharge Validator" is retired for RV only: Customer Recharge Validator (CRV) keeps it.
not_after = {'recharge validator': r'(?<!Customer )'}
term_pats = [(w, re.compile(r'(?<![\w-])' + not_after.get(w, '') + re.escape(w) + r'(?![\w-])', 0 if cs else re.I))
             for w, cs in sorted(terms.items())]
term_pats.append(('renewal used bare', re.compile(r'(?<![\w-])(?<!ISP )renewals?(?![\w-])(?! Validator)', re.I)))
term_pats.append(('UPI alone (write UPI ID)', re.compile(r'(?<![\w-])UPI(?![\w-])(?! ID)')))
for f in files:
    pl = [(i, re.sub(r'"[^"]*"|“[^”]*”', '', l).strip()) for i, l in prose_lines(f)]
    for k, (i, l) in enumerate(pl):
        # prose is wrapped: join the neighbouring lines' edge words, so "ISP⏎renewal" reads as one phrase
        pw = pl[k - 1][1].split()[-3:] if k else []
        nw = pl[k + 1][1].split()[:3] if k + 1 < len(pl) else []
        pre = (' '.join(pw) + ' ') if pw else ''
        text = pre + l + ((' ' + ' '.join(nw)) if nw else '')
        for w, p in term_pats:
            if any(m.end() > len(pre) and m.start() < len(pre) + len(l) for m in p.finditer(text)):
                out('TERM', f, i, f'retired/banned term "{w}" (WRITING-RULES.md, "Which file wins")')

# ---------- ABBREV: abbreviations only where a terminology file defines them (WRITING-RULES.md, "Abbreviations")
# Allowed: terms and acronyms in the global terminology files' tables (not their deprecated sections), codes in the
# folder's terminology file (first column), and a short list of common abbreviations.
keep_phrases = re.compile(r'ISS-[A-Z0-9]+-\d+|\b[A-Z][\w-]* OS\b|\bQ(10|[1-9])\b')
keep_words = {'UNKNOWN', 'DRAFT', 'OS', 'SMS', 'PIN', 'PDF', 'URL', 'API', 'GST', 'KYC', 'TDS', 'PAN'}
abbr = re.compile(r'(?<![\w-])[A-Z][A-Z0-9]+s?(?![\w-])')
def table_abbrevs(path, cols, skip_heads=r'deprecated|retired'):
    found = set(); skip = False
    if not path or not os.path.exists(path): return found
    for l in open(path, encoding='utf-8'):
        if l.startswith('#'): skip = bool(re.search(skip_heads, l, re.I)); continue
        if skip or not l.startswith('|') or set(l.strip()) <= set('|-: '): continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        for k in cols:
            if k < len(cells):
                for m in abbr.finditer(re.sub(r'`[^`]*`', '', cells[k])): found.add(m.group(0).rstrip('s') if m.group(0).endswith('s') and len(m.group(0)) > 2 else m.group(0))
    return found
keep_words |= table_abbrevs(termfile, [0, 2])
keep_words |= table_abbrevs(sysfile, [0, 1])
# Proposed terms and words that clash are not defined yet (TERMINOLOGY-TEMPLATE.md): they don't count.
keep_words |= table_abbrevs(termf, [0], r'deprecated|retired|clash|proposed')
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
pc = re.compile(r'prod UNKNOWN|prod(uction)? config|off in prod|on in prod|in production config|application-prod|'
                r'set in production|production (value|setting|env|profile)|needs prod data|prod overrides?|\bin prod\b', re.I)
scoped = re.compile(r'out of scope|rule \(4\)')
for f in files + ([register] if os.path.exists(register) else []):
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        # an issue heading is a title, not a restatement: "out of scope" there doesn't excuse it
        if pc.search(l) and (l.startswith('#') and 'ISS-' in l or not scoped.search(l)):
            out('PRODCONFIG', f, i, f'"{pc.search(l).group(0)}": production configuration is out of scope (TEMPLATE.md rule (4))')
notes = [os.path.join(folder, '_maintainer', x) for x in ('builder-notes.md', 'sources.md')]
notes += sorted(glob.glob(os.path.join(folder, '_maintainer', 'notes', '**', '*.md'), recursive=True))
for f in notes:
    if not os.path.exists(f): continue
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if pc.search(l) and not scoped.search(l):
            out('PRODNOTE', f, i, f'"{pc.search(l).group(0)}": production configuration (TEMPLATE.md rule (4)); restate or cut', err=False)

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
    # §8's table shape is fixed: the interdependence context joins folders on it (TEMPLATE.md, core §8)
    handoff = ['Direction', 'Other workflow', 'What crosses', 'Record and owner', 'Step']
    sec8 = None; seen_tbl = False
    for i, l in enumerate(open(core, encoding='utf-8'), 1):
        if l.startswith('## '): sec8 = l.startswith('## 8.'); continue
        if sec8 and l.startswith('|') and not seen_tbl:
            seen_tbl = True
            cells = [re.sub(r'[*`]', '', c).strip() for c in l.strip().strip('|').split('|')]
            if len(cells) != len(handoff) or any(not c.startswith(h) for c, h in zip(cells, handoff)):
                out('HEADING', core, i, '§8 table header must be "| ' + ' | '.join(handoff) + ' |"')
        if sec8 is False and seen_tbl: break
    if not seen_tbl and not partial: out('HEADING', core, 0, '§8 has no hand-off table')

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

# ---------- ISSUE: register headings follow one layout, with a closed status list (TEMPLATE.md, "_maintainer")
SEVS = ('Critical', 'High', 'Medium', 'Low')
STATUSES = ('confirmed', 'suspected', 'needs data', 'withdrawn')
WD = re.compile(r'withdrawn \((\S[^()]*?) (\d{4}-\d{2}-\d{2}): (.+)\)')
STEP = re.compile(r'step (\d{2}-[a-z0-9-]+)')
LAYOUT_TXT = '"### ISS-<PFX>-NN · <title> · <Severity> · <status> · step <NN-slug>"'
def read_register(path, check=False):
    """id -> (severity or None, withdrawn?). With check, report ISSUE lines for this folder's register."""
    sev = {}
    if not os.path.exists(path): return sev
    cur_id = None
    for i, l in enumerate(open(path, encoding='utf-8'), 1):
        m = re.match(r'^#{2,4} (ISS-[A-Z0-9]+-\d+)\b(.*)', l)
        if m:
            cur_id = m.group(1)
            segs = [x.strip() for x in m.group(2).strip().lstrip('·').split(' · ')]
            tail = segs.pop() if segs and WD.fullmatch(segs[-1]) else None
            step = segs.pop() if segs and STEP.fullmatch(segs[-1]) else None
            status = segs.pop() if len(segs) > 1 and segs[-1] not in SEVS and segs[-2] in SEVS else None
            sv = segs.pop() if segs and segs[-1] in SEVS else None
            withdrawn = bool(tail) or (status or '').startswith('withdrawn')
            if not sv:
                s2 = re.search(r'\b(Critical|High|Medium|Low)\b', m.group(2)); sv = s2.group(1) if s2 else None
                if check: out('ISSUE', path, i, f'{cur_id}: no severity where the layout puts it: {LAYOUT_TXT}')
            elif check and (status is None and not tail or status and status not in STATUSES and not WD.fullmatch(status)):
                out('ISSUE', path, i, f'{cur_id}: status "{status or "-"}" must be one of confirmed, suspected, needs data, '
                    f'withdrawn (<who> <date>: <reason>), after the severity: {LAYOUT_TXT}')
            elif check and status == 'withdrawn' and not tail:
                out('ISSUE', path, i, f'{cur_id}: a withdrawn heading ends "· withdrawn (<who> <date>: <reason>)"')
            if check and sv and not step:
                out('ISSUE', path, i, f'{cur_id}: the heading ends "· step <NN-slug>" (or that, then '
                    f'"· withdrawn (<who> <date>: <reason>)"): {LAYOUT_TXT}')
            elif check and step and steps and not os.path.exists(os.path.join(folder, 'steps', STEP.fullmatch(step).group(1) + '.md')):
                out('ISSUE', path, i, f'{cur_id}: "{step}": no such file in steps/')
            if check and cur_id in sev: out('ISSUE', path, i, f'{cur_id}: id used twice')
            sev[cur_id] = (sv, withdrawn)
            continue
        ms = re.match(r'^[-*\s]*\**Severity:?\**:?\s*\**(Critical|High|Medium|Low)\b', l, re.I)
        if ms and cur_id and sev.get(cur_id, (1,))[0] is None: sev[cur_id] = (ms.group(1).capitalize(), sev[cur_id][1])
        m2 = re.match(r'^\| (ISS-[A-Z0-9]+-\d+) \|(.*)', l)
        if m2 and m2.group(1) not in sev:
            redirect = re.match(r'\s*ISS-[A-Z0-9]+-\d+\s*\|', m2.group(2))   # an "old id | new id" row is not an entry
            if check and not redirect: out('ISSUE', path, i, f'{m2.group(1)}: every issue has its own heading: {LAYOUT_TXT}')
            s2 = re.search(r'\b(Critical|High|Medium|Low)\b', m2.group(2))
            sev[m2.group(1)] = (s2.group(1) if s2 else 'Low', bool(re.search(r'withdrawn', m2.group(2), re.I)))
    return sev

# ---------- HAZARD: every id in the folder exists in a register (this folder's for its own prefix, a sibling's for
# another). In the design hazards (step §6, core §7) only Critical ids. Elsewhere an id may be cited with its
# severity, `ISS-BOOKING-70 (High)`; a bare id must be Critical. A withdrawn id is never cited (ISSUE).
pfx = lambda iid: iid.rsplit('-', 1)[0]
sev = read_register(register, check=True)
own_pfx = {pfx(k) for k in sev}
sibling_sev = {}
for reg in glob.glob(os.path.join(os.path.dirname(folder), '*', '_maintainer', 'issues-register.md')):
    if os.path.realpath(reg) != os.path.realpath(register):
        sibling_sev.update(read_register(reg))
cite = re.compile(r'ISS-[A-Z0-9]+-\d+(?: \((Critical|High|Medium|Low)\))?')
for f in files:
    hazard_sec = False
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        if l.startswith('## '):
            hazard_sec = (f == core and l.startswith('## 7.')) or (f in steps and bool(re.match(r'## (\d+\.\s*)?Design hazards', l)))
        for m in cite.finditer(l):
            iid, written = m.group(0).split(' ')[0], m.group(1)
            own = pfx(iid) in own_pfx or not own_pfx
            reg = sev if own else sibling_sev
            where = '_maintainer/issues-register.md' if own else 'any sibling folder\'s issues register'
            if iid not in reg: out('HAZARD', f, i, f'{iid} not in {where}'); continue
            sv, wd = reg[iid]
            if wd: out('ISSUE', f, i, f'{iid} is withdrawn: no main file cites it'); continue
            if sv is None: out('HAZARD', f, i, f'{iid} has no severity in its register'); continue
            if written and written != sv:
                out('HAZARD', f, i, f'{iid} is written ({written}) but is {sv} in its register')
            elif hazard_sec and sv != 'Critical':
                out('HAZARD', f, i, f'{iid} is {sv}: design hazards (step §6, core §7) hold only Critical issues')
            elif not written and sv != 'Critical':
                out('HAZARD', f, i, f'{iid} is {sv} in its register: cite it with its severity, "{iid} ({sv})"')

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
    out('INVENTORY', folder, 0, 'no _maintainer/interfaces/: this folder has no closed interface inventory yet (SKILL.md step 3b)', err=require_inv)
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

# ---------- VERSION (warning): the folder was checked against the current global terminology (MODES.md#sweep)
def vtuple(v): return tuple(int(x) for x in v.split('.'))
gv = []
for g in (termfile, sysfile):
    if g and os.path.exists(g):
        m = re.search(r'\*\*Status\.\*\*\s*v(\d+(?:\.\d+)*)', open(g, encoding='utf-8').read())
        if m: gv.append(m.group(1))
prov = os.path.join(folder, '_maintainer', 'provenance.md')
if gv and os.path.exists(prov):
    newest = max(gv, key=vtuple)
    fv = re.findall(r'Terminology:\s*v(\d+(?:\.\d+)*)', open(prov, encoding='utf-8').read())
    if not fv:
        print(f'VERSION: _maintainer/provenance.md:0: no "Terminology: v{newest}" line; record the version this folder was checked against')
    elif vtuple(max(fv, key=vtuple)) < vtuple(newest):
        print(f'VERSION: _maintainer/provenance.md:0: checked against terminology v{max(fv, key=vtuple)}; the global files are '
              f'v{newest}: run a sweep (MODES.md#sweep)')

# ---------- review lines: all with --review; only changed lines with --since; else one count per tag
def changed_lines(f):
    """Line numbers changed since `since` (None means every line: untracked, or not in git)."""
    d = os.path.dirname(f)
    try:
        if subprocess.run(['git', '-C', d, 'ls-files', '--error-unmatch', f], capture_output=True).returncode != 0:
            return None
        diff = subprocess.run(['git', '-C', d, 'diff', '-U0', since, '--', f], capture_output=True, text=True)
    except OSError:
        return None
    if diff.returncode != 0:
        print(f'LINT: --since {since}: {diff.stderr.strip()}'); sys.exit(2)
    got = set()
    for m in re.finditer(r'^@@ -\S+ \+(\d+)(?:,(\d+))? @@', diff.stdout, re.M):
        a, n = int(m.group(1)), int(m.group(2) or 1)
        got.update(range(a, a + n))
    return got
if since:
    cache = {}
    def keep_line(f, line):
        if f not in cache: cache[f] = changed_lines(f) if os.path.isfile(f) else None
        c = cache[f]
        return c is None or (line in c if line else bool(c))
    review_lines = [r for r in review_lines if keep_line(r[1], r[2])]
if show_review:
    for r in review_lines: print(r[3])
counts = {}
for r in review_lines: counts[r[0]] = counts.get(r[0], 0) + 1
for tag in sorted(counts):
    print(f'COUNT: {tag} {counts[tag]} review line(s){" since " + since if since else ""}'
          f'{"" if show_review else " (--review prints them)"}')
print(f'lint-folder: {errors} error(s)')
sys.exit(1 if errors else 0)
PY
