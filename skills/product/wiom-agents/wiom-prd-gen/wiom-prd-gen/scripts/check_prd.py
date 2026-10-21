#!/usr/bin/env python3
"""check_prd.py - mechanical checks for a Wiom PRD (Template v6).

Run (from any folder; give the path to this skill's folder):
    python3 -I <skill folder>/scripts/check_prd.py <PRD.md> [--phases P1.md P2.md ...]
        [--changelog CL.md] [--note NOTE.md] [--sizes] [--final] [--json]

With --phases, <PRD.md> is the master and the phase files are given in
order (P1 first). The script never edits files and writes nothing to disk.
Standard library only.
Exit 0 = no errors, 1 = errors, 2 = bad arguments or a file it cannot read.

Parsing conventions (the template keeps these shapes):
- Sections: "## <n>. <title>" headings. Appendices by exact title:
  "## AI-generated content for review", "## Not asked", "## Overrides".
- Rule rows: a table with header | ID | Story | MUST | MUST NOT |.
  Letters (a), (b) ... in MUST. Numbered items (i), (ii) ... in MUST NOT.
  A letter or number counts only at the start of the cell, after a space,
  or right after "**" - so "plan(s)" is not an obligation (s).
  A MUST with no letters is one obligation "Rn". An unnumbered, non-empty
  MUST NOT cell is one obligation "Rn MUST NOT".
- AC rows: a table with header | AC | Given / When / Then | Verifies | Status |.
- Guardrail rows: a table with header | ID | Guardrail | One line | Anchors |.
- Parameter rows: a table whose header starts | ID | Parameter |.
- Boundary items: "**B1**", "**B2**" ... in section 2.
- IDs: G\\d+, B\\d+, R\\d+[a-z]?, "R\\d+ MUST NOT ( (i) )", AC-R\\d+-\\d+,
  AC-(WF|FAIL|REG|GRD|BV|RACE|DUP|CFG)-\\d+, T\\d+, C-\\d{2}.
- Diagram: the first ```mermaid block in section 5; state-diagram edge
  labels follow " : ". A whole edge built in a later phase carries
  "· Pk" after its trigger; a later side-effect carries "R8a (P2)".
- Phase number of a phase file: its place in --phases (P1 first). If its
  header "**Phase** — k of n" row gives another number, S11 warns. A file
  run alone whose header has a Phase row is treated as that phase's PRD
  for the shape check (S16).

Checks (each maps to a lint check in references/lint-checklist.md):
S1 unique IDs (L3) · S2 cited IDs defined (L3) · S3 no cited AC that is not
defined (L3) · S4 obligation coverage (L5) · S5 guardrails and Boundary
items (L4, L7) · S6 Tn coverage (L6) · S7 Mermaid labels and the
Not-possible opening line (L6) · S8 size (L13, L16) · S9 code-name
heuristic (L11, J3) · S10 duplicate candidates (L9) · S11 phase set
(L15, L16) · S12 banned text (L2, L15, AC dim 2) · S13 engineering note (L11)
· S14 markers and Not-asked rows (L2) · S15 AC ID form, place and Status (L3)
· S16 sections and leftover template text (L1) · S17 header cells (L14).
"""

import argparse
import json
import os
import re
import sys

# ---------------------------------------------------------------- constants

FIXED_NOT_POSSIBLE = ("Every state × trigger pair not drawn above is ruled out by a rule, "
                      "a guardrail or the Boundary. The pairs below are the only ones no "
                      "rule rules out.")

# Mirrors the banned list in references/ac-evaluation.md (Part 1, dimension 2).
# That file is the home of the list; change both together.
BANNED_AC_WORDS = [r"\bfast\b", r"\bproperly\b", r"\bgracefully\b", r"\buser-friendly\b",
                   r"\bappropriate\b", r"\bcorrectly\b", r"\bseamless\b", r"\brobust\b",
                   r"\bshould handle\b", r"\betc\."]
INTERIM_TEXT = [r"until Phase \d", r"until P\d", r"Final behaviour", r"\binterim\b"]
FINAL_TEXT = [("AI GENERATED", r"AI GENERATED"), ("warning sign", "⚠"),
              ("[CLARIFY", r"\[CLARIFY"), ("OPEN", r"\bOPEN\b"), ("TBD", r"TBD")]

AC_RE = re.compile(r"\bAC-(?:R\d+|[A-Z]+)-\d+\b")
MUSTNOT_RE = re.compile(r"(?<![\w-])R(\d+)\s+MUST NOT(?:\s*\(([ivx]+)\))?")
RULE_RE = re.compile(r"(?<![\w-])R(\d+)([a-z])?(?![\w])(?!-\w)")
RANGE_RE = re.compile(r"(?<![\w-])R(\d+)([a-z])\s*[–-]\s*(?:R(\d+))?([a-z])\b")
G_RE = re.compile(r"(?<![\w-])G(\d+)(?![\w])(?!-\w)")
B_RE = re.compile(r"(?<![\w-])B(\d+)(?![\w])(?!-\w)")
T_RE = re.compile(r"(?<![\w-])T(\d+)(?![\w])(?!-\w)")
C_RE = re.compile(r"(?<![\w-])C-(\d{2})(?![\w])(?!-\w)")
URL_RE = re.compile(r"https?://\S+")
# A letter (a) or number (i) counts only at the start of the cell, after
# whitespace, or right after "**" - never inside a word such as "plan(s)".
_ITEM_START = r"(?:^|(?<=\s)|(?<=\*\*))\*{0,2}"
LETTER_RE = re.compile(_ITEM_START + r"\(([a-z])\)\*{0,2}")
ROMAN_RE = re.compile(_ITEM_START + r"\((i|ii|iii|iv|v|vi|vii|viii|ix|x|xi|xii)\)\*{0,2}")
MARKER = "⚠️ *AI GENERATED — review*"
TBD_NOT_ASKED = "[TBD — not asked]"
NEAR_MISS_RE = [re.compile(r"AI[\s\-–—]*GENERATED"),
                re.compile(r"\bAI[\s\-–—]*generated\s*[-–—:]+\s*review", re.I)]
AC_GROUPS = ("WF", "FAIL", "REG", "GRD", "BV", "RACE", "DUP", "CFG")
ANY_AC_RE = re.compile(r"\bAC-([A-Za-z]+|R\d+)-\d+\b")
SECTION_TITLES = {"1": "Terminology Used", "2": "Objective & Guardrails",
                  "3": "Stories, Rules & Acceptance Criteria", "4": "Cross-cutting Acceptance Criteria",
                  "5": "System Behaviour", "6": "Configurability", "7": "Phases & test plan"}
APPENDICES = ("AI-generated content for review", "Not asked", "Overrides")
PLACEHOLDER_RE = re.compile(r"\[[^\]]+\](?!\()")
VERSION_RE = re.compile(r"\bv\d+(?:\.\d+)*\b")
EMPTY_CELLS = {"", "—", "-", "–", "n/a", "none"}

CODE_PATTERNS = [
    ("backticks", re.compile(r"`[^`]+`")),
    ("snake_case", re.compile(r"\b[a-z][a-z0-9]*(?:_[a-z0-9]+)+\b")),
    ("UPPER_SNAKE", re.compile(r"\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b")),
    ("CamelCase", re.compile(r"\b[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]*)+\b")),
    ("file extension", re.compile(r"\b[\w-]+\.(?:java|kt|py|js|ts|tsx|jsx|go|rb|cs|php|yml|yaml|"
                                  r"json|xml|sql|md|properties|gradle|sh|html|css)\b")),
    ("path", re.compile(r"\b[\w.-]+(?:/[\w.-]+){2,}")),
    (":line number", re.compile(r"\.\w{1,6}:\d+\b")),
]


# ---------------------------------------------------------------- helpers

def norm_ws(s):
    return re.sub(r"\s+", " ", s).strip()


def split_cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def is_sep(line):
    return bool(re.match(r"^\s*\|?\s*:?-{2,}", line)) and set(line.strip()) <= set("|-: ")


def roman_ok(s):
    return s in ("i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii")


def ids_in(text, expand_ranges=False):
    """Return the set of ID tokens cited in text."""
    out = set()
    text = URL_RE.sub(" ", text)
    for m in AC_RE.finditer(text):
        out.add(m.group(0))
    rest = AC_RE.sub(" ", text)
    for m in MUSTNOT_RE.finditer(rest):
        if m.group(2):
            out.add("R%s MUST NOT (%s)" % (m.group(1), m.group(2)))
        else:
            out.add("R%s MUST NOT" % m.group(1))
    if expand_ranges:
        for m in RANGE_RE.finditer(rest):
            n1, l1, n2, l2 = m.group(1), m.group(2), m.group(3), m.group(4)
            if n2 and n2 != n1:
                continue
            if l1 <= l2:
                for o in range(ord(l1), ord(l2) + 1):
                    out.add("R%s%s" % (n1, chr(o)))
    for m in RULE_RE.finditer(rest):
        out.add("R%s%s" % (m.group(1), m.group(2) or ""))
    for rx, p in ((G_RE, "G"), (B_RE, "B"), (T_RE, "T")):
        for m in rx.finditer(rest):
            out.add(p + m.group(1))
    for m in C_RE.finditer(rest):
        out.add("C-" + m.group(1))
    return out


def split_gwt(cell):
    """Split an AC cell into (given, when, then) as lower-case strings."""
    t = cell.replace("*", "")
    low = t.lower()
    g = re.search(r"\bgiven\b", low)
    w = re.search(r"\bwhen\b", low[g.end():]) if g else re.search(r"\bwhen\b", low)
    if g and w:
        wpos = g.end() + w.start()
        wend = g.end() + w.end()
    elif w:
        wpos, wend = w.start(), w.end()
    else:
        wpos = wend = None
    th = re.search(r"\bthen\b", low[wend:]) if wend is not None else re.search(r"\bthen\b", low)
    tpos = (wend + th.start()) if (th and wend is not None) else (th.start() if th else len(low))
    given = low[g.end():wpos].strip(" ,") if (g and wpos is not None) else ""
    when = low[wend:tpos].strip(" ,") if wend is not None else ""
    then = low[tpos:].strip(" ,")
    return given, when, then


def words(s):
    return set(re.findall(r"[\w₹]+(?:[.:]\w+)*", s.lower()))


# ---------------------------------------------------------------- document model

class Doc(object):
    def __init__(self, path):
        self.path = path
        self.name = os.path.basename(path)
        with open(path, encoding="utf-8", errors="replace") as fh:
            self.text = fh.read()
        self.lines = self.text.split("\n")
        self.phase = None
        self.sections = []      # (key, title, start_line_idx, end_line_idx)
        self.rules = {}         # Rn -> list of blocks
        self.rule_dups = []
        self.acs = {}           # id -> dict
        self.ac_order = []
        self.ac_dups = []
        self.guards = {}
        self.guard_dups = []
        self.params = {}
        self.param_dups = []
        self.bounds = {}
        self.bound_dups = []
        self.diagram = None     # dict(kind, start, end, edges)
        self.tn = {}            # Tn -> list of (label, line, phase)
        self.not_possible = None
        self.header_phase = None
        self.parse()

    # line -> section key
    def section_of(self, idx):
        key = None
        for k, _t, s, e in self.sections:
            if s <= idx < e:
                key = k
        return key

    def where(self, idx):
        return "%s:%d" % (self.name, idx + 1)

    def parse(self):
        lines = self.lines
        # sections
        heads = []
        for i, ln in enumerate(lines):
            m = re.match(r"^##\s+(\d+)\.\s+(.*)$", ln)
            if m:
                heads.append((m.group(1), m.group(2).strip(), i))
                continue
            m = re.match(r"^##\s+(AI-generated content for review|Not asked|Overrides)\b", ln)
            if m:
                heads.append((m.group(1), m.group(1), i))
        for n, (k, t, s) in enumerate(heads):
            e = heads[n + 1][2] if n + 1 < len(heads) else len(lines)
            self.sections.append((k, t, s, e))
        # header phase row
        for ln in lines[:40]:
            m = re.search(r"\*\*Phase\*\*[^|]*?(\d+)\s+of\s+(\d+)", ln)
            if m:
                self.header_phase = int(m.group(1))
                break
        # tables
        i = 0
        while i < len(lines):
            ln = lines[i]
            if ln.lstrip().startswith("|") and i + 1 < len(lines) and is_sep(lines[i + 1]):
                head = [norm_ws(c).lower() for c in split_cells(ln)]
                kind = None
                if head[:4] == ["id", "story", "must", "must not"]:
                    kind = "rule"
                elif head and head[0] == "ac" and len(head) >= 3 and "given" in head[1] \
                        and head[2] == "verifies":
                    kind = "ac"
                elif head[:2] == ["id", "guardrail"]:
                    kind = "guard"
                elif head[:2] == ["id", "parameter"]:
                    kind = "param"
                j = i + 2
                while j < len(lines) and lines[j].lstrip().startswith("|"):
                    if kind:
                        self._row(kind, j, split_cells(lines[j]))
                    j += 1
                i = j
                continue
            i += 1
        # boundary items in section 2
        for k, _t, s, e in self.sections:
            if k == "2":
                for idx in range(s, e):
                    for m in re.finditer(r"\*\*(B\d+)\*\*", lines[idx]):
                        b = m.group(1)
                        if b in self.bounds:
                            self.bound_dups.append((b, idx))
                        else:
                            self.bounds[b] = idx
        self._diagram()

    def _row(self, kind, idx, cells):
        cells = cells + [""] * (5 - len(cells))
        first = cells[0].replace("*", "").strip()
        if kind == "rule":
            m = re.match(r"^R(\d+)$", first)
            if not m:
                return
            must, mn = cells[2], cells[3]
            letters = {}
            ms = list(LETTER_RE.finditer(must))
            for n, mm in enumerate(ms):
                end = ms[n + 1].start() if n + 1 < len(ms) else len(must)
                letters.setdefault(mm.group(1), must[mm.end():end].strip(" .;*"))
            items = {}
            rs = list(ROMAN_RE.finditer(mn))
            for n, mm in enumerate(rs):
                end = rs[n + 1].start() if n + 1 < len(rs) else len(mn)
                items.setdefault(mm.group(1), mn[mm.end():end].strip(" .;*"))
            block = dict(id=first, story=cells[1], must=must, mustnot=mn, letters=letters,
                         items=items, line=idx, row=self.lines[idx].strip(),
                         mn_empty=mn.replace("*", "").strip().lower() in EMPTY_CELLS)
            if first in self.rules:
                self.rule_dups.append((first, idx))
                self.rules[first].append(block)
            else:
                self.rules[first] = [block]
        elif kind == "ac":
            if not AC_RE.fullmatch(first):
                return
            d = dict(id=first, gwt=cells[1], verifies=cells[2], status=cells[3], line=idx,
                     row=self.lines[idx].strip(), section=self.section_of(idx))
            if first in self.acs:
                self.ac_dups.append((first, idx))
            else:
                self.acs[first] = d
                self.ac_order.append(first)
        elif kind == "guard":
            if not re.match(r"^G\d+$", first):
                return
            d = dict(id=first, anchors=cells[3], line=idx, row=self.lines[idx].strip(),
                     zero="zero tolerance" in self.lines[idx].lower())
            if first in self.guards:
                self.guard_dups.append((first, idx))
            else:
                self.guards[first] = d
        elif kind == "param":
            if not re.match(r"^C-\d{2}$", first):
                return
            d = dict(id=first, line=idx, row=self.lines[idx].strip())
            if first in self.params:
                self.param_dups.append((first, idx))
            else:
                self.params[first] = d

    def _diagram(self):
        lines = self.lines
        s5 = [(s, e) for k, _t, s, e in self.sections if k == "5"]
        rng = s5[0] if s5 else None
        if not rng:
            return
        start = None
        for idx in range(rng[0], rng[1]):
            if lines[idx].strip().startswith("```mermaid"):
                start = idx
                break
        if start is None:
            return
        end = start + 1
        while end < len(lines) and not lines[end].strip().startswith("```"):
            end += 1
        body = [(i, lines[i]) for i in range(start + 1, end)]
        kind = None
        for _i, ln in body:
            if ln.strip():
                head = ln.strip()
                kind = "state" if head.startswith("stateDiagram") else (
                    "flow" if head.startswith(("flowchart", "graph")) else "other")
                break
        edges = []
        for i, ln in body:
            if kind == "state":
                m = re.match(r"^\s*(\S+)\s*-->\s*(\S+?)\s*:(.*)$", ln)
                if m:
                    label = m.group(3).strip()
                    edges.append(dict(src=m.group(1), dst=m.group(2), label=label, line=i))
                    tm = re.match(r"^T(\d+)\b", label)
                    if tm:
                        ph = None
                        head = label.split(" / ")[0]
                        pm = re.search(r"·\s*P(\d+)\b", head)
                        if pm:
                            ph = int(pm.group(1))
                        self.tn.setdefault("T" + tm.group(1), []).append((label, i, ph))
            else:
                for rx in (r'--\s*"([^"]*)"\s*-->', r"-->\s*\|([^|]*)\|", r"--\s+([^\"\-][^>]*?)\s+-->"):
                    for m in re.finditer(rx, ln):
                        edges.append(dict(src="", dst="", label=m.group(1), line=i))
        self.diagram = dict(kind=kind, start=start, end=end, edges=edges)
        # Not possible from here
        for idx in range(end, rng[1]):
            if "Not possible from here" in lines[idx]:
                after = lines[idx].split("Not possible from here", 1)[1]
                tail = [after] + lines[idx + 1: min(idx + 6, rng[1])]
                txt = norm_ws(" ".join(tail).replace("*", "").replace("_", " "))
                txt = re.sub(r"^[:.\s]+", "", txt)
                self.not_possible = dict(line=idx, text=txt)
                break

    # derived views
    def body_lines(self):
        """Lines scanned for citations: skip guidance blockquotes."""
        for i, ln in enumerate(self.lines):
            if ln.lstrip().startswith(">"):
                continue
            yield i, ln

    def obligations(self):
        """Return dict obligation-id -> line."""
        out = {}
        for rn, blocks in self.rules.items():
            for b in blocks:
                if b["letters"]:
                    for l in b["letters"]:
                        out["%s%s" % (rn, l)] = b["line"]
                elif b["must"].replace("*", "").strip().lower() not in EMPTY_CELLS \
                        and not re.match(r"^%s, continued" % rn, b["story"]):
                    out[rn] = b["line"]
                if b["items"]:
                    for it in b["items"]:
                        out["%s MUST NOT (%s)" % (rn, it)] = b["line"]
                elif not b["mn_empty"]:
                    out["%s MUST NOT" % rn] = b["line"]
        return out

    def defined(self):
        d = set(self.acs) | set(self.guards) | set(self.params) | set(self.bounds) | set(self.tn)
        for rn, blocks in self.rules.items():
            d.add(rn)
            for b in blocks:
                for l in b["letters"]:
                    d.add(rn + l)
                for it in b["items"]:
                    d.add("%s MUST NOT (%s)" % (rn, it))
                if not b["mn_empty"]:
                    d.add("%s MUST NOT" % rn)
        return d


# ---------------------------------------------------------------- results

class Check(object):
    def __init__(self, cid, lint, title):
        self.id, self.lint, self.title = cid, lint, title
        self.hits = []
        self.skipped = None

    def add(self, sev, where, msg):
        self.hits.append(dict(severity=sev, where=where, message=msg))

    def count(self, sev):
        return sum(1 for h in self.hits if h["severity"] == sev)

    def result(self):
        if self.skipped:
            return "SKIP"
        if self.count("error"):
            return "FAIL"
        if self.count("warning"):
            return "WARN"
        if self.count("info"):
            return "INFO"
        return "PASS"


# ---------------------------------------------------------------- the checks

def run(master, phases, changelog, note, final, sizes):
    docs = [master] + phases
    phased = bool(phases)
    for n, p in enumerate(phases):
        p.phase = n + 1
    checks = []

    def C(cid, lint, title):
        c = Check(cid, lint, title)
        checks.append(c)
        return c

    all_defined = set()
    for d in docs:
        all_defined |= d.defined()

    # S1 unique IDs
    c = C("S1", "L3", "Every defined ID unique")
    for d in docs:
        for lst, label in ((d.ac_dups, "AC"), (d.guard_dups, "guardrail"),
                           (d.param_dups, "parameter"), (d.bound_dups, "Boundary item")):
            for i, (x, idx) in enumerate(lst):
                c.add("error", d.where(idx), "%s %s defined more than once in this file" % (label, x))
        for rn, idx in d.rule_dups:
            c.add("error", d.where(idx), "rule %s has more than one rule row in this file" % rn)
        for tn, uses in d.tn.items():
            if len(uses) > 1:
                texts = set(norm_ws(u[0].split(" / ")[0]) for u in uses)
                if len(texts) > 1:
                    c.add("error", d.where(uses[1][1]),
                          "%s labels %d edges with different triggers" % (tn, len(uses)))
                else:
                    c.add("info", d.where(uses[1][1]),
                          "%s drawn on %d edges with the same trigger (one transition from several states)"
                          % (tn, len(uses)))
    if phased:
        seen = {}
        for p in phases:
            for kind, keys in (("AC", p.acs), ("guardrail", p.guards), ("parameter", p.params),
                               ("Boundary item", p.bounds)):
                for k in keys:
                    if k in seen and seen[k][0] != p.name:
                        c.add("error", p.name, "%s %s also defined in %s" % (kind, k, seen[k][0]))
                    else:
                        seen.setdefault(k, (p.name,))
            for rn, blocks in p.rules.items():
                for b in blocks:
                    for l in list(b["letters"]) + ["MUST NOT (%s)" % it for it in b["items"]]:
                        key = rn + l if not l.startswith("MUST") else "%s %s" % (rn, l)
                        if key in seen and seen[key][0] != p.name:
                            c.add("error", p.where(b["line"]), "%s also defined in %s" % (key, seen[key][0]))
                        else:
                            seen.setdefault(key, (p.name,))

    # S2 / S3 cited IDs defined
    c2 = C("S2", "L3", "Every cited ID defined (file or set)")
    c3 = C("S3", "L3", "No text cites an AC id that is not defined")
    for d in docs:
        scope = all_defined if phased else d.defined()
        rule_ids = set()
        for dd in (docs if phased else [d]):
            rule_ids |= set(dd.rules)
        reported = set()
        for idx, ln in d.body_lines():
            for x in sorted(ids_in(ln)):
                if x in scope:
                    continue
                key = (x, idx)
                if key in reported:
                    continue
                reported.add(key)
                if x.startswith("AC-"):
                    c3.add("error", d.where(idx), "%s is cited but not defined" % x)
                else:
                    m = re.match(r"^R(\d+)([a-z])$", x)
                    if m and ("R" + m.group(1)) in rule_ids:
                        c2.add("error", d.where(idx), "%s: rule R%s has no letter (%s)"
                               % (x, m.group(1), m.group(2)))
                    else:
                        c2.add("error", d.where(idx), "%s is cited but not defined" % x)

    # S4 obligation coverage
    c = C("S4", "L5", "Every obligation verified; over-coverage candidates")
    base = master
    obligations = base.obligations()
    cover = {}
    ac_phase = {}
    if phased:
        for p in phases:
            for a in p.acs:
                ac_phase.setdefault(a, p.phase)
    for a in base.ac_order:
        for x in ids_in(base.acs[a]["verifies"], expand_ranges=True):
            cover.setdefault(x, []).append(a)
    for ob, idx in sorted(obligations.items(), key=lambda kv: kv[1]):
        acs = cover.get(ob, [])
        if not acs:
            c.add("error", base.where(idx), "%s has no AC whose Verifies cites it" % ob)
        elif len(acs) > 1:
            c.add("info", base.where(idx), "%s is cited by %d ACs (%s) - check for a named branch or keep-list case"
                  % (ob, len(acs), ", ".join(acs[:6]) + (" ..." if len(acs) > 6 else "")))
    if phased:
        ob_phase = {}
        for p in phases:
            for ob, idx in p.obligations().items():
                ob_phase.setdefault(ob, (p, idx))
        for ob, (p, idx) in ob_phase.items():
            acs_here = [a for a in p.acs if ob in ids_in(p.acs[a]["verifies"], expand_ranges=True)]
            if not acs_here:
                c.add("error", p.where(idx), "%s has no AC in its own phase (P%d)" % (ob, p.phase))

    # S5 guardrails and Boundary items
    c = C("S5", "L4, L7", "Guardrails and Boundary items verified")
    for g, gd in base.guards.items():
        citing = [a for a in base.ac_order if g in ids_in(base.acs[a]["verifies"])]
        if not citing:
            c.add("error", base.where(gd["line"]), "%s is cited by no AC's Verifies" % g)
        for a in sorted(set(AC_RE.findall(gd["anchors"]))):
            if a in base.acs and g not in ids_in(base.acs[a]["verifies"]):
                c.add("error", base.where(gd["line"]), "%s anchors %s, but %s does not cite %s back"
                      % (g, a, a, g))
        if gd["zero"] and not any(a.startswith("AC-GRD-") for a in citing):
            c.add("error", base.where(gd["line"]), "%s is zero tolerance but has no AC-GRD citing it" % g)
    for b, idx in base.bounds.items():
        if not any(b in ids_in(base.acs[a]["row"]) for a in base.ac_order):
            c.add("error", base.where(idx), "Boundary item %s is cited by no AC" % b)
    if phased:
        for g, gd in base.guards.items():
            anchored_rules = set(re.findall(r"(?<![\w-])R\d+(?![\w-])", AC_RE.sub(" ", gd["anchors"])))
            for p in phases:
                holds = any(ob for ob in p.obligations() if re.match(r"^(R\d+)", ob).group(1) in anchored_rules)
                if holds and not any(g in ids_in(p.acs[a]["verifies"]) for a in p.acs):
                    c.add("error", p.name, "P%d holds an obligation of a rule %s anchors, but no AC there cites %s"
                          % (p.phase, g, g))

    # S6 Tn coverage
    c = C("S6", "L6", "Every Tn edge verified; no Tn with a flowchart")
    diag_doc = base if base.diagram else (phases[0] if phased and phases[0].diagram else None)
    if not diag_doc or not diag_doc.diagram:
        c.skipped = "no mermaid diagram in section 5"
    elif diag_doc.diagram["kind"] == "state":
        all_acs = {}
        for d in docs:
            all_acs.update(d.acs)
        for tn, uses in sorted(diag_doc.tn.items(), key=lambda kv: int(kv[0][1:])):
            if not any(tn in ids_in(a["verifies"]) for a in all_acs.values()):
                c.add("error", diag_doc.where(uses[0][1]), "%s is cited by no AC's Verifies" % tn)
    else:
        for d in docs:
            for idx, ln in d.body_lines():
                for x in ids_in(ln):
                    if re.match(r"^T\d+$", x):
                        c.add("error", d.where(idx), "%s used, but section 5 holds a flowchart" % x)

    # S7 Mermaid labels and Not-possible line
    c = C("S7", "L6", "Mermaid labels clean; Not-possible opening line")
    any_diag = False
    for d in docs:
        if not d.diagram:
            continue
        any_diag = True
        for e in d.diagram["edges"]:
            bad = sorted(set(ch for ch in e["label"] if ch in ":;#"))
            if bad:
                c.add("error", d.where(e["line"]), "edge label contains %s" % " ".join(repr(b) for b in bad))
        if d.diagram["kind"] == "state":
            if not d.not_possible:
                c.add("error", d.name, "state diagram but no 'Not possible from here' line in section 5")
            elif not d.not_possible["text"].startswith(FIXED_NOT_POSSIBLE):
                c.add("error", d.where(d.not_possible["line"]),
                      "Not-possible list does not open with the fixed line")
    if not any_diag:
        c.skipped = "no mermaid diagram in section 5"

    # S8 size
    c = C("S8", "L13, L16", "Characters per file and section")
    size_rows = []
    for d in docs:
        n = len(d.text)
        is_master = phased and d is master
        size_rows.append((d.name, n, len(d.acs)))
        for k, t, s, e in d.sections:
            size_rows.append(("%s §%s %s" % (d.name, k, t) if k.isdigit() else "%s %s" % (d.name, t),
                              len("\n".join(d.lines[s:e])),
                              sum(1 for a in d.acs.values() if s <= a["line"] < e)))
        if is_master:
            c.add("info", d.name, "%d characters - master of a phased set, exempt" % n)
        elif n > 30000:
            c.add("warning", d.name, "%d characters - above 30,000: split, or record an override" % n)
        elif n > 25000:
            c.add("info", d.name, "%d characters - above 25,000: offer Step B" % n)
    if changelog:
        rows = table_after(changelog, r"^###\s+Size")
        for cells in rows:
            name = cells[0].replace("`", "").strip()
            for d in docs:
                if name == d.name and len(cells) >= 5:
                    after = re.sub(r"[^\d]", "", cells[2])
                    acs_after = re.sub(r"[^\d]", "", cells[4])
                    if after and int(after) != len(d.text):
                        c.add("warning", changelog.name, "Size row for %s says %s characters; file has %d"
                              % (d.name, cells[2], len(d.text)))
                    if acs_after and int(acs_after) != len(d.acs):
                        c.add("warning", changelog.name, "Size row for %s says %s ACs; file has %d"
                              % (d.name, cells[4], len(d.acs)))

    # S9 code-name heuristic
    c = C("S9", "L11, J3", "Code, setting and field names in rule, AC and §6 rows")
    for d in docs:
        rows = []
        for blocks in d.rules.values():
            rows += [(b["line"], b["row"]) for b in blocks]
        rows += [(a["line"], a["row"]) for a in d.acs.values()]
        rows += [(p["line"], p["row"]) for p in d.params.values()]
        for idx, row in sorted(rows):
            row = URL_RE.sub(" ", row)
            found = []
            for label, rx in CODE_PATTERNS:
                for m in rx.finditer(row):
                    tok = m.group(0)
                    if label == "CamelCase" and re.match(r"^(?:AC|R\d)", tok):
                        continue
                    found.append("%s %s" % (label, tok))
            seen = []
            for f in found:
                if f not in seen:
                    seen.append(f)
            if seen:
                c.add("warning", d.where(idx), "; ".join(seen[:5]) + (" ..." if len(seen) > 5 else ""))

    # S10 duplicate candidates
    c = C("S10", "L9", "Duplicate AC candidates")
    acl = [base.acs[a] for a in base.ac_order]
    parsed = {}
    for a in acl:
        g, w, _t = split_gwt(a["gwt"])
        parsed[a["id"]] = (g, w, words(g + " " + w), ids_in(a["verifies"]))
    for i in range(len(acl)):
        for j in range(i + 1, len(acl)):
            a, b = acl[i]["id"], acl[j]["id"]
            ga, wa, sa, va = parsed[a]
            gb, wb, sb, vb = parsed[b]
            if not (va & vb):
                continue
            exact = ga and wa and norm_ws(ga) == norm_ws(gb) and norm_ws(wa) == norm_ws(wb)
            jac = len(sa & sb) / float(len(sa | sb)) if (sa | sb) else 0.0
            if exact or jac >= 0.6:
                tail = ""
                if phased and ac_phase.get(a) != ac_phase.get(b):
                    tail = " - different phases, never merge"
                c.add("info", base.where(acl[i]["line"]), "%s and %s: %s (word overlap %d%%, shared %s)%s"
                      % (a, b, "merge candidate, same Given and When" if exact else "overlap",
                         int(round(jac * 100)), ", ".join(sorted(va & vb)[:4]), tail))

    # S11 phase set
    c = C("S11", "L15", "Phase set matches the master")
    if not phased:
        c.skipped = "not phased (no --phases)"
    else:
        phase_set_checks(c, master, phases, changelog, ac_phase)

    # S12 banned text
    c = C("S12", "L2, L15, AC dim 2", "Banned words and text")
    for d in docs:
        for a in d.acs.values():
            for rx in BANNED_AC_WORDS:
                for m in re.finditer(rx, a["gwt"], re.I):
                    c.add("error", d.where(a["line"]), "%s uses banned word '%s'" % (a["id"], m.group(0)))
        for idx, ln in d.body_lines():
            for rx in INTERIM_TEXT:
                for m in re.finditer(rx, ln, re.I):
                    c.add("error", d.where(idx), "interim phase text '%s'" % m.group(0))
            if final:
                for label, rx in FINAL_TEXT:
                    if re.search(rx, ln):
                        c.add("error", d.where(idx), "'%s' left after finalise" % label)

    # S13 engineering note
    c = C("S13", "L11", "Engineering note matches the PRD")
    if not note:
        c.skipped = "no --note"
    else:
        all_acs = set()
        for d in docs:
            all_acs |= set(d.acs)
        prd_text = "\n".join(d.text for d in docs).lower()
        sec = None
        systems = []
        for idx, ln in enumerate(note.lines):
            m = re.match(r"^##\s+(\d+)\.", ln)
            if m:
                sec = m.group(1)
                continue
            if sec == "1":
                m = re.match(r"^###\s+(.+?)\s*$", ln)
                if m:
                    systems.append((m.group(1), idx))
            if sec == "2" and ln.lstrip().startswith("|") and not is_sep(ln):
                cells = split_cells(ln)
                if cells and cells[0].lower() == "ac":
                    continue
                for a in AC_RE.findall(cells[0] if cells else ""):
                    if a not in all_acs:
                        c.add("warning", note.where(idx), "observation map names %s, which the PRD does not define" % a)
        for name, idx in systems:
            if name.lower() not in prd_text:
                c.add("warning", note.where(idx), "system '%s' is not named in the PRD" % name)

    # S14 markers and Not-asked rows
    c = C("S14", "L2", "Markers match the AI-generated rows; TBDs match the Not-asked rows")
    for d in docs:
        marker_shape_checks(c, d, final)
    for extra, label in ((note, "engineering note"), (changelog, "change log")):
        if extra:
            for idx, ln in extra.body_lines():
                if MARKER in ln:
                    c.add("error", extra.where(idx), "the %s carries an AI-generated marker; it must carry none" % label)
                elif any(rx.search(ln) for rx in NEAR_MISS_RE):
                    c.add("warning", extra.where(idx), "the %s has text that looks like a marker; check it is only prose"
                          % label)

    # S15 AC ID form, place and Status
    c = C("S15", "L3", "AC prefixes from the fixed list; AC-Rn-m under its own Rn; Status Settled or OPEN")
    for d in docs:
        ac_form_checks(c, d)

    # S16 sections and leftover template text
    c = C("S16", "L1", "Sections in order; §7 only when phased; no 📋 or ✏️ left; rule and AC tables read")
    for d in docs:
        if phased:
            role = "master" if d is master else ("p1" if d.phase == 1 else "pk")
        elif d.header_phase:
            role = "p1" if d.header_phase == 1 else "pk"
        else:
            role = "single"
        shape_checks(c, d, role)

    # S17 header cells
    c = C("S17", "L14", "Header cells filled; terminology versions recorded")
    for d in docs:
        header_checks(c, d, final)

    return checks, size_rows


def section_range(doc, key):
    for k, _t, s, e in doc.sections:
        if k == key:
            return s, e
    return None


def table_data_rows(doc, start, end):
    """(line index, cells) for every data row of every table between start and end."""
    out = []
    i = start
    while i < end:
        ln = doc.lines[i]
        if ln.lstrip().startswith("|") and i + 1 < end and is_sep(doc.lines[i + 1]):
            j = i + 2
            while j < end and doc.lines[j].lstrip().startswith("|"):
                cells = split_cells(doc.lines[j])
                if any(x.strip() for x in cells):
                    out.append((j, cells))
                j += 1
            i = j
            continue
        i += 1
    return out


def marker_shape_checks(c, d, final):
    ai = section_range(d, "AI-generated content for review")
    na = section_range(d, "Not asked")
    if final:
        for rng, title in ((ai, "AI-generated content for review"), (na, "Not asked")):
            if rng:
                c.add("error", d.where(rng[0]), "'## %s' is still there; finalise deletes it" % title)
    markers = tbds = 0
    first_marker = first_tbd = None
    for idx, ln in d.body_lines():
        in_ai = ai and ai[0] <= idx < ai[1]
        in_na = na and na[0] <= idx < na[1]
        if not in_ai:
            n = ln.count(MARKER)
            if n and first_marker is None:
                first_marker = idx
            markers += n
        if not in_na:
            n = ln.count(TBD_NOT_ASKED)
            if n and first_tbd is None:
                first_tbd = idx
            tbds += n
        rest = ln.replace(MARKER, " ").replace("AI-generated content for review", " ")
        for rx in NEAR_MISS_RE:
            m = rx.search(rest)
            if m:
                c.add("error", d.where(idx), "'%s' looks like a marker but is not the exact string %s"
                      % (m.group(0), MARKER))
                break
        if ln.lstrip().startswith("|"):
            for cell in split_cells(ln):
                if MARKER in cell and TBD_NOT_ASKED in cell:
                    c.add("error", d.where(idx), "one cell holds both a marker and %s" % TBD_NOT_ASKED)
                    break
    ai_rows = len(table_data_rows(d, ai[0], ai[1])) if ai else 0
    na_rows = len(table_data_rows(d, na[0], na[1])) if na else 0
    if markers and not ai:
        c.add("error", d.where(first_marker), "%d markers but no '## AI-generated content for review' section" % markers)
    elif markers and not ai_rows:
        c.add("error", d.where(ai[0]), "%d markers but the AI-generated section has no rows" % markers)
    elif ai_rows and not markers:
        c.add("error", d.where(ai[0]), "%d AI-generated rows but no marker in the text" % ai_rows)
    elif markers < ai_rows:
        c.add("warning", d.where(ai[0]), "%d AI-generated rows but only %d markers: every row needs at least one"
              % (ai_rows, markers))
    if tbds and not na:
        c.add("error", d.where(first_tbd), "%d %s but no '## Not asked' section" % (tbds, TBD_NOT_ASKED))
    elif tbds and not na_rows:
        c.add("error", d.where(na[0]), "%d %s but the Not asked section has no rows" % (tbds, TBD_NOT_ASKED))
    elif na_rows and not tbds:
        c.add("error", d.where(na[0]), "%d Not asked rows but no %s in the text" % (na_rows, TBD_NOT_ASKED))
    elif tbds != na_rows:
        c.add("warning", d.where(na[0]), "%d %s but %d Not asked rows: they should match"
              % (tbds, TBD_NOT_ASKED, na_rows))


def ac_form_checks(c, d):
    bad = {}
    for idx, ln in d.body_lines():
        for m in ANY_AC_RE.finditer(ln):
            g = m.group(1)
            if re.match(r"^R\d+$", g) or g in AC_GROUPS:
                continue
            bad.setdefault(m.group(0), idx)
    for x, idx in sorted(bad.items(), key=lambda kv: kv[1]):
        c.add("error", d.where(idx), "%s: AC groups are AC-R<n>, %s only" % (x, ", ".join(AC_GROUPS)))
    for a in d.ac_order:
        ac = d.acs[a]
        m = re.match(r"^AC-R(\d+)-\d+$", a)
        if m:
            if ac["section"] != "3":
                c.add("error", d.where(ac["line"]), "%s sits outside section 3" % a)
            else:
                head = None
                for k in range(ac["line"] - 1, -1, -1):
                    if re.match(r"^###\s", d.lines[k]):
                        head = d.lines[k].strip()
                        break
                hm = re.match(r"^###\s+R(\d+)\b", head or "")
                if not hm or hm.group(1) != m.group(1):
                    c.add("error", d.where(ac["line"]), "%s is not under its own R%s heading (it sits under %s)"
                          % (a, m.group(1), "'%s'" % head if head else "no heading"))
        status = norm_ws(ac["status"].replace(MARKER, " ").replace("*", ""))
        if status not in ("Settled", "OPEN"):
            c.add("error", d.where(ac["line"]), "%s Status is '%s'; it must be Settled or OPEN" % (a, status))


def shape_checks(c, d, role):
    keys = [k for k, _t, _s, _e in d.sections if k.isdigit()]
    nums = [int(k) for k in keys]
    if nums != sorted(set(nums)):
        c.add("error", d.name, "numbered sections out of order or repeated: %s" % ", ".join("§" + k for k in keys))
    need = {"single": range(1, 7), "master": range(1, 8), "p1": range(1, 8), "pk": (3,)}[role]
    for n in need:
        if n not in nums:
            c.add("error", d.name, "no '## %d. %s' section" % (n, SECTION_TITLES[str(n)]))
    for n in nums:
        if n > 7:
            c.add("error", d.name, "section %d is not in Template v6" % n)
    if 7 in nums and role in ("single", "pk"):
        rng = section_range(d, "7")
        title = [t for k, t, _s, _e in d.sections if k == "7"][0]
        c.add("error", d.where(rng[0]), "'§7 %s': §7 is only for Phases & test plan, in a phased master and P1" % title)
    apps = [(k, s) for k, _t, s, _e in d.sections if not k.isdigit()]
    order = [APPENDICES.index(k) for k, _s in apps]
    if order != sorted(set(order)):
        c.add("error", d.name, "appendix sections out of order or repeated; the order is %s" % " · ".join(APPENDICES))
    last_num = max([s for k, _t, s, _e in d.sections if k.isdigit()] or [-1])
    for k, s in apps:
        if s < last_num:
            c.add("error", d.where(s), "'## %s' comes before a numbered section" % k)
    for sym, label in (("📋", "📋 guidance"), ("✏️", "✏️ example")):
        hits = [i for i, ln in enumerate(d.lines) if sym in ln]
        if hits:
            c.add("error", d.where(hits[0]), "%s left in the file (%d %s)"
                  % (label, len(hits), "line" if len(hits) == 1 else "lines"))
    if section_range(d, "3"):
        if not d.rules:
            c.add("error", d.where(section_range(d, "3")[0]),
                  "§3 holds no rule row the script can read: the rule table header must be | ID | Story | MUST | MUST NOT |")
        if not d.acs:
            c.add("error", d.where(section_range(d, "3")[0]),
                  "no AC row the script can read: the AC table header must be | AC | Given / When / Then | Verifies | Status |")


def header_checks(c, d, final):
    first = next((i for i, ln in enumerate(d.lines) if ln.startswith("## ")), len(d.lines))
    head = "\n".join(d.lines[:first])
    for label in ("Owner", "Reviewer", "Status", "Sign-off", "Version", "Terminology source"):
        m = re.search(r"\*\*%s\*\*\s*[—–-]\s*([^|\n]*)" % re.escape(label), head)
        if not m:
            c.add("error", d.name, "header has no '%s' cell" % label)
        elif norm_ws(m.group(1)).lower() in EMPTY_CELLS:
            c.add("error", d.name, "header '%s' cell is empty" % label)
    cons = re.findall(r"\*\*Consulted\b[^*|]*\*\*\s*[—–-]\s*([^|\n]*)", head)
    if not cons:
        c.add("error", d.name, "header has no 'Consulted — <domain>' cell")
    for v in cons:
        if norm_ws(v).lower() in EMPTY_CELLS:
            c.add("error", d.name, "a header 'Consulted' cell is empty")
    m = re.search(r"\*\*Terminology source\*\*\s*[—–-]\s*([^|\n]*)", head)
    if m:
        v = m.group(1)
        if "Operational" not in v or "System" not in v or len(VERSION_RE.findall(v)) < 2:
            c.add("error", d.name, "Terminology source must name both files, each with its version (for example v0.7)")
    for idx in range(first):
        ln = d.lines[idx]
        if not ln.lstrip().startswith("|") or is_sep(ln):
            continue
        for cell in split_cells(ln):
            if TBD_NOT_ASKED in cell:
                c.add("error" if final else "warning", d.where(idx), "header cell holds %s" % TBD_NOT_ASKED)
            elif final:
                for pm in PLACEHOLDER_RE.finditer(URL_RE.sub(" ", cell)):
                    c.add("error", d.where(idx), "header cell still holds the placeholder %s" % pm.group(0))


def table_after(doc, heading_rx):
    """Rows (as cell lists) of the first table after a heading matching heading_rx."""
    rows = []
    lines = doc.lines
    i = 0
    while i < len(lines):
        if re.match(heading_rx, lines[i]):
            j = i + 1
            while j < len(lines) and not lines[j].lstrip().startswith("|"):
                if lines[j].startswith("#"):
                    return rows
                j += 1
            first = True
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                if not is_sep(lines[j]):
                    if first:
                        first = False
                    else:
                        rows.append(split_cells(lines[j]))
                j += 1
            return rows
        i += 1
    return rows


def phase_set_checks(c, master, phases, changelog, ac_phase):
    by_phase = dict((p.phase, p) for p in phases)
    for p in phases:
        if p.header_phase is not None and p.header_phase != p.phase:
            c.add("warning", p.name, "header says phase %d, but it is file %d in --phases"
                  % (p.header_phase, p.phase))
    # ACs: exactly one phase, identical rows
    where = {}
    for p in phases:
        for a in p.acs:
            where.setdefault(a, []).append(p)
    for a in master.ac_order:
        ps = where.get(a, [])
        if not ps:
            c.add("error", master.where(master.acs[a]["line"]), "%s is in no phase PRD" % a)
        elif len(ps) > 1:
            c.add("error", master.where(master.acs[a]["line"]), "%s is in %s" % (a, ", ".join(x.name for x in ps)))
        for p in ps:
            if p.acs[a]["row"] != master.acs[a]["row"]:
                c.add("error", p.where(p.acs[a]["line"]), "%s row differs from the master's" % a)
    for a, ps in where.items():
        if a not in master.acs:
            c.add("error", ps[0].where(ps[0].acs[a]["line"]), "%s is not in the master" % a)
    # guardrail and parameter rows identical
    for attr, label in (("guards", "guardrail"), ("params", "parameter")):
        for p in phases:
            for k, v in getattr(p, attr).items():
                mv = getattr(master, attr).get(k)
                if mv is None:
                    c.add("error", p.where(v["line"]), "%s %s is not in the master" % (label, k))
                elif mv["row"] != v["row"]:
                    c.add("error", p.where(v["line"]), "%s %s row differs from the master's" % (label, k))
    # rule letters
    letter_home = {}
    for p in phases:
        for rn, blocks in p.rules.items():
            mblocks = master.rules.get(rn)
            for b in blocks:
                if not mblocks:
                    c.add("error", p.where(b["line"]), "rule %s is not in the master" % rn)
                    continue
                mb = mblocks[0]
                for l, txt in b["letters"].items():
                    letter_home.setdefault(rn + l, []).append(p)
                    if l not in mb["letters"]:
                        c.add("error", p.where(b["line"]), "%s%s is not in the master" % (rn, l))
                    elif norm_ws(mb["letters"][l]) != norm_ws(txt):
                        c.add("error", p.where(b["line"]), "%s%s differs from the master's wording" % (rn, l))
                for it, txt in b["items"].items():
                    key = "%s MUST NOT (%s)" % (rn, it)
                    letter_home.setdefault(key, []).append(p)
                    if it not in mb["items"]:
                        c.add("error", p.where(b["line"]), "%s is not in the master" % key)
                    elif norm_ws(mb["items"][it]) != norm_ws(txt):
                        c.add("error", p.where(b["line"]), "%s differs from the master's wording" % key)
                if not b["letters"] and not b["items"] and b["row"] != mb["row"]:
                    c.add("error", p.where(b["line"]), "rule %s row differs from the master's" % rn)
                full = set(b["letters"]) == set(mb["letters"]) and set(b["items"]) == set(mb["items"])
                if full and (b["letters"] or b["items"]) and b["row"] != mb["row"]:
                    c.add("error", p.where(b["line"]), "rule %s row differs from the master's" % rn)
                if not full and b["story"] != mb["story"] and not re.match(r"^%s, continued" % rn, b["story"]):
                    c.add("error", p.where(b["line"]), "split rule %s: story is neither the master's nor '%s, continued'"
                          % (rn, rn))
    for rn, mblocks in master.rules.items():
        mb = mblocks[0]
        for l in mb["letters"]:
            if (rn + l) not in letter_home and rn in [r for p in phases for r in p.rules]:
                c.add("error", master.where(mb["line"]), "%s%s is in no phase PRD" % (rn, l))
        if rn not in [r for p in phases for r in p.rules]:
            c.add("error", master.where(mb["line"]), "rule %s is in no phase PRD" % rn)
    # phase of each ID
    phase_of = {}
    for p in phases:
        for a in p.acs:
            phase_of.setdefault(a, p.phase)
        for g in p.guards:
            phase_of.setdefault(g, p.phase)
        for b in p.bounds:
            phase_of.setdefault(b, p.phase)
        for k in p.params:
            phase_of.setdefault(k, p.phase)
        for rn, blocks in p.rules.items():
            phase_of[rn] = min(phase_of.get(rn, p.phase), p.phase)
            for b in blocks:
                for l in b["letters"]:
                    phase_of.setdefault(rn + l, p.phase)
                for it in b["items"]:
                    phase_of.setdefault("%s MUST NOT (%s)" % (rn, it), p.phase)
                if not b["mn_empty"]:
                    phase_of.setdefault("%s MUST NOT" % rn, p.phase)
    tdoc = phases[0] if phases[0].tn else master
    for tn, uses in tdoc.tn.items():
        marks = [u[2] for u in uses if u[2]]
        phase_of[tn] = max(marks) if marks else 1
    # AC placement
    for a in master.ac_order:
        if a not in ac_phase:
            continue
        row = master.acs[a]
        g, _w, _t = split_gwt(row["gwt"])
        deps = ids_in(row["verifies"]) | ids_in(g)
        deps |= set(x for x in ids_in(row["row"]) if re.match(r"^(T\d+|C-\d{2})$", x))
        deps.discard(a)
        known = [(phase_of[x], x) for x in deps if x in phase_of]
        need = max(known)[0] if known else 1
        have = ac_phase[a]
        p = by_phase[have]
        if have < need:
            c.add("error", p.where(p.acs[a]["line"]), "%s sits in P%d but checks %s from P%d"
                  % (a, have, max(known)[1], need))
        elif have > need:
            c.add("warning", p.where(p.acs[a]["line"]), "%s sits in P%d; everything it checks exists by P%d"
                  % (a, have, need))
    # C-nn defined once, in the earliest phase that uses it
    homes = {}
    for p in phases:
        for k in p.params:
            homes.setdefault(k, []).append(p)
    for k in master.params:
        hs = homes.get(k, [])
        if not hs:
            c.add("error", master.where(master.params[k]["line"]), "%s is defined in no phase PRD" % k)
            continue
        if len(hs) > 1:
            c.add("error", hs[1].name, "%s is defined in %s" % (k, ", ".join(h.name for h in hs)))
        first_use = None
        for p in phases:
            defline = p.params.get(k, {}).get("line")
            for idx, ln in p.body_lines():
                if idx == defline:
                    continue
                if k in ids_in(ln):
                    first_use = p.phase if first_use is None else min(first_use, p.phase)
                    break
        if first_use is not None and first_use != hs[0].phase:
            c.add("error", hs[0].name, "%s is defined in P%d but first used in P%d" % (k, hs[0].phase, first_use))
    # P1 holds every Gn, the diagram and a section 7
    p1 = by_phase.get(1)
    if p1:
        for g in master.guards:
            if g not in p1.guards:
                c.add("error", p1.name, "P1 does not hold guardrail %s" % g)
        for b in master.bounds:
            if b not in p1.bounds:
                c.add("error", p1.name, "P1 does not hold Boundary item %s" % b)
        if not p1.diagram:
            c.add("error", p1.name, "P1 holds no diagram in section 5")
        if not any(k == "7" for k, _t, _s, _e in p1.sections):
            c.add("error", p1.name, "P1 has no section 7 Phases & test plan")
    # change log part B
    if changelog:
        rows = table_after(changelog, r"^###\s+AC to phase")
        mapped = {}
        for cells in rows:
            ids = AC_RE.findall(cells[0]) if cells else []
            m = re.search(r"P(\d+)", cells[1]) if len(cells) > 1 else None
            for a in ids:
                if m:
                    mapped[a] = int(m.group(1))
        if not rows:
            c.add("error", changelog.name, "no 'AC to phase' table in change log part B")
        for a in master.ac_order:
            if a not in ac_phase:
                continue
            if a not in mapped:
                c.add("error", changelog.name, "%s is missing from the AC-to-phase map" % a)
            elif mapped[a] != ac_phase[a]:
                c.add("error", changelog.name, "%s: map says P%d, file is P%d" % (a, mapped[a], ac_phase[a]))


# ---------------------------------------------------------------- output

def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Mechanical checks for a Wiom PRD (Template v6). Never edits files.",
        epilog="Exit 0 = no errors, 1 = errors, 2 = bad arguments or a file it cannot read.")
    ap.add_argument("prd", help="the PRD, or the master when --phases is given")
    ap.add_argument("--phases", nargs="+", default=[], help="phase PRDs in order, P1 first")
    ap.add_argument("--changelog", help="the change log file")
    ap.add_argument("--note", help="the engineering note file")
    ap.add_argument("--sizes", action="store_true", help="print the change log part A size table")
    ap.add_argument("--final", action="store_true", help="finalise mode: no markers, CLARIFY, OPEN or TBD left; "
                    "the AI-generated and Not asked sections gone; no header placeholders")
    ap.add_argument("--json", action="store_true", help="print a machine-readable object")
    args = ap.parse_args(argv)
    try:
        master = Doc(args.prd)
        phases = [Doc(p) for p in args.phases]
        changelog = Doc(args.changelog) if args.changelog else None
        note = Doc(args.note) if args.note else None
    except (IOError, OSError) as e:
        sys.stderr.write("check_prd: cannot read file: %s\n" % e)
        return 2
    checks, size_rows = run(master, phases, changelog, note, args.final, args.sizes)
    errors = sum(c.count("error") for c in checks)
    warnings = sum(c.count("warning") for c in checks)
    infos = sum(c.count("info") for c in checks)
    code = 1 if errors else 0

    if args.json:
        out = dict(files=[d.path for d in [master] + phases],
                   phased=bool(phases),
                   summary=dict(errors=errors, warnings=warnings, infos=infos),
                   checks=[dict(id=c.id, lint=c.lint, title=c.title, result=c.result(),
                                skipped=c.skipped, errors=c.count("error"),
                                warnings=c.count("warning"), infos=c.count("info"), hits=c.hits)
                           for c in checks],
                   exit=code)
        if args.sizes:
            out["sizes"] = [dict(item=r[0], chars=r[1], acs=r[2]) for r in size_rows]
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return code

    print("check_prd.py — %s%s" % (master.name, (" + %d phase PRDs" % len(phases)) if phases else ""))
    print("Files: %s" % ", ".join("%s (%d chars, %d ACs)" % (d.name, len(d.text), len(d.acs))
                                  for d in [master] + phases))
    print("")
    print("| Check | Lint | Result | Errors | Warnings | Info | What |")
    print("|---|---|---|---|---|---|---|")
    for c in checks:
        print("| %s | %s | %s | %d | %d | %d | %s%s |" % (
            c.id, c.lint, c.result(), c.count("error"), c.count("warning"), c.count("info"),
            c.title, (" (skipped: %s)" % c.skipped) if c.skipped else ""))
    print("")
    for c in checks:
        if not c.hits:
            continue
        rank = {"error": 0, "warning": 1, "info": 2}
        hits = sorted(c.hits, key=lambda h: rank.get(h["severity"], 3))
        print("%s — first %d of %d" % (c.id, min(10, len(hits)), len(hits)))
        for h in hits[:10]:
            print("  [%s] %s — %s" % (h["severity"], h["where"], h["message"]))
        print("")
    if args.sizes:
        print("Change log part A — Size (paste the current values into After):")
        print("| File / section | Before (chars) | After (chars) | ACs before | ACs after |")
        print("|---|---|---|---|---|")
        for item, n, a in size_rows:
            print("| %s | | %d | | %d |" % (item, n, a))
        print("")
    print("Total: %d errors, %d warnings, %d info. Exit %d." % (errors, warnings, infos, code))
    return code


if __name__ == "__main__":
    sys.exit(main())
