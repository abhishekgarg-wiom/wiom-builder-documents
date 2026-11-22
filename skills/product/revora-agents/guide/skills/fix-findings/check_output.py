#!/usr/bin/env python3
"""Format check for revora-v3 outputs (contracts.md section 8).

Usage: check_output.py <doc> <file> [--prd <prd file>] [--final]

Reads formats/<doc>.md (next to this script, in ./formats or in ../formats)
and checks the output: header block, title, ## headings in order, table
columns, bold fields, the Next: line, IDs and markers.
Exit 0 pass, 1 fail (one line per problem), 2 usage error.
Python 3 standard library only. Follows contracts.md v1.3 (section 12 wins, then 11).
"""
import datetime
import os
import re
import sys

DOCS = ["solution-case", "validation-review", "prd", "plain-summary", "prd-review",
        "coding-spec", "design-brief", "handoff-check", "change-request",
        "run-state", "gate-1-decision", "gate-2-comments"]

MARK_AI = "⚠️ *AI GENERATED — review*"
MARK_TBD = "[TBD — not asked]"
CLARIFY_RE = re.compile(r"\[CLARIFY: [^\]\[]+\]")
ID_TOKEN_RE = re.compile(r"\b(US|EQ|OI|OV|TC|CR|R|D|M|G|E|A|F)(\d+)\b")
PRD_KINDS = {"R", "US", "M", "G", "D", "EQ", "OI", "OV"}

TITLES = {
    "solution-case": "Solution case", "validation-review": "Validation review",
    "prd": "PRD", "plain-summary": "Plain summary", "prd-review": "PRD review",
    "coding-spec": "Coding spec", "design-brief": "Design brief",
    "handoff-check": "Handoff check", "change-request": "Change request",
    "run-state": "Run state", "gate-1-decision": "Gate 1 decision",
    "gate-2-comments": "Gate 2 comments",
}

WRITER = {
    "solution-case": "guide", "prd": "guide", "plain-summary": "guide",
    "gate-1-decision": "guide", "gate-2-comments": "guide",
    "validation-review": "reviewer", "prd-review": "reviewer", "handoff-check": "reviewer",
    "coding-spec": "spec-writer", "design-brief": "spec-writer", "change-request": "spec-writer",
}

NEXT = {
    "solution-case": ["reviewer:validation", "parked"],
    "validation-review": ["guide:fix-case", "gate-1", "guide:specify"],
    "prd": ["reviewer:prd + os-review", "spec-writer", "parked"],
    "plain-summary": ["none"],
    "prd-review": ["guide:prd-reviewed"],
    "coding-spec": ["reviewer:handoff"],
    "design-brief": ["none"],
    "handoff-check": ["spec-writer", "gate-2"],
    "change-request": ["guide:change"],
    "gate-1-decision": ["guide:specify", "guide:fix-case", "closed", "gate-1"],
    "gate-2-comments": ["guide:change", "approved", "closed", "gate-2"],
}
BLOCKED_RE = re.compile(r"^blocked: \S.*$")  # accepted for every doc (contracts 11.3)

HEADER_KEYS = ["doc", "idea", "version", "agent", "date", "inputs", "self-check", "format-check"]
OPTIONAL_HEADER_KEYS = []
COUNTERS_RE = re.compile(
    r"^validation-loops (\d)/2 · gate-1-rework (\d)/1 · prd-loops (\d)/2 · "
    r"change-requests (\d)/2 · handoff-loops (\d)/2 · gate-2-rounds (\d)/2$")
CHECK_RESULT_RE = re.compile(r"^(passed|failed: .+)$")
WHO_ANSWERS = ["owner", "engineering manager", "OS owner", "gate"]

FINDING_STATUS = ["open", "closed", "disputed", "overridden"]
EVIDENCE_TAGS = ["from data", "from the owner, not checked", "from a document, not confirmed in code",
                 "not checked: tool unavailable"]
# A review takes the version of the document it reviews (contracts 12.4).
REVIEWED_DOC = {"validation-review": "solution-case", "prd-review": "prd", "handoff-check": "coding-spec"}
SPEC_DOCS = ("coding-spec", "design-brief")
SPEC_INPUT_RE = re.compile(r"\b(coding-spec|design-brief|handoff-check)-v(\d+)\.md\b")
MUST_NOT_BREAK_RE = re.compile(r"must not break", re.I)
GATE2_APPROVAL_ANSWER = r"accepted as open|decided: \S.*"
SEVERITY = ["blocker", "suggestion"]
GUESS_STATUS = ["open", "confirmed", "corrected", "moved to clarify"]
OPEN_CLOSED = ["open", "closed"]
RUN_STATE_ITEM_STATUS = ["open", "closed", "asked, no reply (1)", "asked, no reply (2)"]
NOT_ASKED_STATUS = ["open", "answered", "moved to clarify"]
DATE_RE = r"\d{4}-\d{2}-\d{2}"
GAP_KIND = (r"(missing edge or negative case|missing edge case|missing negative case|contradiction|"
            r"untestable after scoring|unconfirmed guess or not asked|unconfirmed guess|not asked)( \(.+\))?")

# Per doc, per table key: id = regex for the first column (unique), enums,
# refs = column -> kinds that column must cite (each cited ID must exist in
# this doc unless the kind is external), min = minimum data rows.
TABLE_RULES = {
    "solution-case": {
        "## Evidence": {"id": r"E\d+", "min": 1,
                        "enums": {"Tag": EVIDENCE_TAGS}},
        "## Measures": {"id": r"[MG]\d+", "min": 2},
        "## Assumptions and risks": {"id": r"A\d+", "min": 1},
        "## Open questions": {"id": r"OI\d+", "enums": {"Status": OPEN_CLOSED}},
        "## Review answers": {"pattern": {"Finding": r"(F\d+|Gate 1 comment).*"},
                              "enums": {"Status": ["fixed", "owner disagrees", "open item"]}},
        "## Guesses to confirm": {"enums": {"Status": GUESS_STATUS}},
        "## Not asked": {"enums": {"Status": NOT_ASKED_STATUS}},
    },
    "validation-review": {
        "## Checks": {"min": 4, "enums": {"Result": ["pass", "concern", "fail"]}},
        "## Findings": {"id": r"F\d+", "enums": {"Severity": SEVERITY, "Status": FINDING_STATUS,
                                                  "Who answers": WHO_ANSWERS}},
    },
    "prd": {
        "## Measures": {"id": r"[MG]\d+", "min": 2},
        "## Today and after": {"min": 1},
        "## User stories": {"id": r"US\d+", "min": 1},
        "## Requirements": {"id": r"R\d+", "min": 1, "refs": {"User story": ["US"]}},
        "## Failure behaviour": {"min": 1, "refs": {"Requirement": ["R"]}},
        "## Engineering view": {"id": r"EQ\d+", "enums": {"Status": OPEN_CLOSED}},
        "## Decisions log": {"id": r"D\d+", "enums": {"Beyond owner's area": ["yes", "no"]}},
        "### Open items": {"id": r"OI\d+", "enums": {"Status": OPEN_CLOSED}},
        "### Overrides": {"id": r"OV\d+", "pattern": {"Date": DATE_RE}},
        "## Guesses to confirm": {"enums": {"Status": GUESS_STATUS}},
        "## Not asked": {"enums": {"Status": NOT_ASKED_STATUS}},
    },
    "prd-review": {
        "## Findings": {"id": r"F\d+", "enums": {
            "Severity": SEVERITY, "Status": FINDING_STATUS,
            "Check": ["completeness", "clarity", "what else could break", "case match"],
            "Who answers": WHO_ANSWERS}},
        "## Overrides carried forward": {"id": r"OV\d+", "pattern": {"Date": DATE_RE}},
    },
    "coding-spec": {
        "## Test cases": {"id": r"TC\d+", "min": 1, "enums": {
            "Case": ["normal", "edge", "failure", "regression"],
            "Type": ["unit", "integration", "end-to-end", "manual"]}},
        "## Coverage": {"id": r"R\d+", "min": 1, "refs": {"Test cases": ["TC", "EQ", "OI"]}},
        "## Engineering questions": {"id": r"EQ\d+"},
        "## Open items": {"id": r"OI\d+"},
    },
    "design-brief": {
        "## What changes": {"min": 1, "refs": {"PRD IDs": ["R", "US"]}},
        "## Rules the design must respect": {"min": 1, "refs": {"PRD IDs": ["R", "US"]}},
        "## Open items": {"id": r"OI\d+|EQ\d+"},
    },
    "handoff-check": {
        "## Trace": {"id": r"R\d+", "min": 1, "enums": {"Status": ["traced", "not traced"]},
                     "pattern": {"Test cases": r"none|(TC|OI|EQ)\d+(, (TC|OI|EQ)\d+)*"}},
        "## Findings": {"id": r"F\d+", "enums": {
            "Severity": SEVERITY, "Status": FINDING_STATUS,
            "Document": ["coding spec", "design brief", "plain summary"]}},
    },
    "change-request": {
        "## Gaps": {"id": r"Gap \d+", "min": 1, "refs": {"Where in PRD": ["R", "US", "D", "M", "G", "EQ"]},
                    "pattern": {"Kind": GAP_KIND}},
        "## Options": {"min": 2, "pattern": {"Gap": r"Gap \d+"}},
    },
    "run-state": {
        "## Open items": {"id": r"OI\d+", "enums": {"Status": RUN_STATE_ITEM_STATUS}},
        "## Overrides": {"id": r"OV\d+", "pattern": {"Date": DATE_RE}},
    },
    "gate-1-decision": {
        "## Answers to open blockers": {"enums": {"Override": ["yes", "no"]}},
    },
    "gate-2-comments": {
        "## Answers to open items": {"pattern": {"Open item": r"OI\d+"}},
    },
}

FIELD_RULES = {
    "solution-case": {"**Size:**": r"small|not small", "**Riskiest assumption:**": r"A\d+"},
    "validation-review": {"**Verdict:**": r"go|rework|stop", "**Blockers open:**": r"\d+",
                          "**Small change:**": r"confirmed|rejected|not proposed"},
    "prd": {"**Status:**": r"Draft|Ready for gate"},
    "prd-review": {"**Blockers open:**": r"\d+"},
    "handoff-check": {"**Result:**": r"pass|problems", "**Handoff loops:**": r"[0-2]/2"},
    "change-request": {"**CR:**": r"CR\d+"},
    "run-state": {
        "Stage:": r"Validate|Validation review|Fix case|Gate 1|Specify|PRD review|Fix PRD|"
                  r"Walk-through|Write specs|Handoff check|Gate 2|Change",
        "Size:": r"small|not small|not decided",
        "Latest versions:": r"solution case (v\d+|none) · PRD (v\d+|none) · specs (v\d+|none)",
        "Counters:": COUNTERS_RE.pattern[1:-1],
        "Status:": r"active|parked|closed|approved",
    },
    "gate-1-decision": {"**Decision:**": r"go|rework|stop"},
    "gate-2-comments": {"**Round:**": r"[1-9]", "**Outcome:**": r"comments|approved|stopped"},
}

# Kinds whose IDs this doc owns: every use must point to a row in this doc.
OWN_KINDS = {
    "solution-case": {"E", "M", "G", "A", "OI"},
    "prd": {"US", "R", "D", "EQ", "OI", "OV", "M", "G"},
    "coding-spec": {"TC"},
    "run-state": {"OI", "OV"},
}

# Markers are checked only in these docs (contracts 11.19): (guesses table,
# not-asked table, open-items table). Other docs may quote marker strings.
MARKER_TABLES = {
    "solution-case": ("## Guesses to confirm", "## Not asked", "## Open questions"),
    "prd": ("## Guesses to confirm", "## Not asked", "### Open items"),
    "plain-summary": (None, None, None),
}

PRD_FORBIDDEN_SUB = re.compile(
    r"implementation|architecture|technical design|database|\bapi\b|estimate|ticket", re.I)
PLAIN_SUMMARY_MAX_WORDS = 600


class UsageError(Exception):
    pass


# ---------------------------------------------------------------- format file

def find_format_file(doc):
    here = os.path.dirname(os.path.abspath(__file__))
    for d in (here, os.path.join(here, "formats"), os.path.join(here, "..", "formats")):
        p = os.path.join(d, doc + ".md")
        if os.path.isfile(p):
            return os.path.normpath(p)
    raise UsageError("format file %s.md not found next to the script, in ./formats or ../formats" % doc)


def parse_format(path):
    """Return {'headings': [...], 'tables': {key: [cols]}, 'table_order': [...], 'fields': [...]}."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    try:
        start = next(i for i, ln in enumerate(lines) if ln.strip() == "```format")
    except StopIteration:
        raise UsageError("%s has no ```format block" % path)
    spec = {"headings": [], "tables": {}, "table_order": [], "fields": []}
    section = None
    closed = False
    for ln in lines[start + 1:]:
        s = ln.strip()
        if s == "```":
            closed = True
            break
        if not s:
            continue
        m = re.match(r"^(headings|tables|fields):\s*(.*)$", s)
        if m:
            section = m.group(1)
            s = m.group(2).strip()
            if not s:
                continue
        if section is None:
            raise UsageError("%s: line outside headings/tables/fields: %s" % (path, s))
        if s.startswith("- "):
            s = s[2:].strip()
        if section == "headings":
            if not s.startswith("## "):
                raise UsageError("%s: heading entry must start with '## ': %s" % (path, s))
            spec["headings"].append(s)
        elif section == "tables":
            if "=>" not in s:
                raise UsageError("%s: table entry needs '=>': %s" % (path, s))
            key, cols = [x.strip() for x in s.split("=>", 1)]
            if not re.match(r"^#{2,3} \S", key):
                raise UsageError("%s: table key must be a ## or ### heading: %s" % (path, key))
            spec["tables"][key] = split_cells(cols)
            spec["table_order"].append(key)
        else:
            spec["fields"].append(s)
    if not closed:
        raise UsageError("%s: ```format block is not closed" % path)
    if not spec["headings"]:
        raise UsageError("%s: format block lists no headings" % path)
    for key in spec["tables"]:
        if key.startswith("## ") and key not in spec["headings"]:
            raise UsageError("%s: table key %s is not in headings" % (path, key))
    return spec


# ---------------------------------------------------------------- output parsing

def split_cells(row):
    s = row.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def is_sep(line):
    s = line.strip()
    return s.startswith("|") and re.match(r"^\|(\s*:?-{3,}:?\s*\|)+\s*$", s) is not None


class Doc:
    def __init__(self, text, has_header):
        self.lines = text.splitlines()
        self.header = {}
        self.header_order = []
        self.header_end = -1
        self.problems = []
        self.has_header = has_header
        # mask code fences
        self.in_code = [False] * len(self.lines)
        inside = False
        for i, ln in enumerate(self.lines):
            if ln.strip().startswith("```"):
                self.in_code[i] = True
                inside = not inside
                continue
            self.in_code[i] = inside
        self.headings = []  # (index, level, text)

    def body(self):
        start = self.header_end + 1
        for i in range(start, len(self.lines)):
            if not self.in_code[i]:
                yield i, self.lines[i]


def problem(probs, idx, msg):
    probs.append((idx, msg))


def parse_header(doc, probs):
    lines = doc.lines
    if not lines or lines[0].strip() != "---":
        problem(probs, 0, "file must start with the header block ('---' on line 1)")
        return
    for i in range(1, len(lines)):
        s = lines[i].strip()
        if s == "---":
            doc.header_end = i
            break
        m = re.match(r"^([a-z-]+):\s*(.*)$", s)
        if not m:
            problem(probs, i, "header line is not 'key: value': %s" % s)
            continue
        doc.header[m.group(1)] = m.group(2).strip()
        doc.header_order.append(m.group(1))
        doc.in_code[i] = True
    if doc.header_end < 0:
        problem(probs, 0, "header block is not closed with '---'")
        doc.header_end = len(lines) - 1
    for i in range(0, doc.header_end + 1):
        doc.in_code[i] = True


def check_header(doc, docname, probs):
    h = doc.header
    for k in HEADER_KEYS:
        if k not in h:
            problem(probs, 0, "header is missing '%s:'" % k)
        elif not h[k]:
            problem(probs, 0, "header '%s:' is empty" % k)
    for k in doc.header_order:
        if k not in HEADER_KEYS and k not in OPTIONAL_HEADER_KEYS:
            problem(probs, 0, "header has unknown key '%s:'" % k)
    present = [k for k in doc.header_order if k in HEADER_KEYS]
    if present == sorted(present, key=HEADER_KEYS.index) and len(set(present)) != len(present):
        problem(probs, 0, "header repeats a key")
    elif present != sorted(present, key=HEADER_KEYS.index):
        problem(probs, 0, "header keys are out of order; expected %s" % ", ".join(HEADER_KEYS))
    if h.get("doc") and h["doc"] != docname:
        problem(probs, 0, "header doc is '%s' but the check was run for '%s'" % (h["doc"], docname))
    if h.get("version") and not re.match(r"^\d+$", h["version"]):
        problem(probs, 0, "header version must be a whole number, got '%s'" % h["version"])
    if h.get("agent"):
        m = re.match(r"^(guide|reviewer|spec-writer) \d+\.\d+$", h["agent"])
        if not m:
            problem(probs, 0, "header agent must be '<guide|reviewer|spec-writer> <N.N>', got '%s'" % h["agent"])
        elif m.group(1) != WRITER[docname]:
            problem(probs, 0, "header agent is '%s' but %s is written by %s" % (m.group(1), docname, WRITER[docname]))
    if h.get("date"):
        try:
            datetime.datetime.strptime(h["date"], "%Y-%m-%d")
        except ValueError:
            problem(probs, 0, "header date must be YYYY-MM-DD, got '%s'" % h["date"])
    for k in ("self-check", "format-check"):
        if h.get(k) and not CHECK_RESULT_RE.match(h[k]):
            problem(probs, 0, "header %s must be 'passed' or 'failed: <reason>', got '%s'" % (k, h[k]))
    if h.get("self-check", "").startswith("failed"):
        problem(probs, 0, "self-check failed; never hand off a failed self-check (write 'Next: blocked: <reason>')")


def check_title(doc, docname, probs):
    h1 = [(i, ln) for i, ln in doc.body() if re.match(r"^# \S", ln)]
    want = "# %s: " % TITLES[docname]
    if not h1:
        problem(probs, None, "no title line; expected '%s<idea title>'" % want)
        return
    if len(h1) > 1:
        problem(probs, h1[1][0], "more than one '# ' title line")
    i, ln = h1[0]
    if not ln.startswith(want):
        problem(probs, i, "title must start with '%s'" % want.strip())
    elif doc.has_header and doc.header.get("idea") and ln[len(want):].strip() != doc.header["idea"]:
        problem(probs, i, "title idea '%s' differs from header idea '%s'" % (ln[len(want):].strip(), doc.header["idea"]))


def collect_headings(doc):
    for i, ln in doc.body():
        m = re.match(r"^(#{1,6}) (.+?)\s*$", ln)
        if m:
            doc.headings.append((i, len(m.group(1)), "%s %s" % (m.group(1), m.group(2))))


def check_headings(doc, spec, probs):
    got = [(i, t) for i, lvl, t in doc.headings if lvl == 2]
    want = spec["headings"]
    got_t = [t for _, t in got]
    for t in want:
        if t not in got_t:
            problem(probs, None, "missing heading '%s'" % t)
    for i, t in got:
        if t not in want:
            problem(probs, i, "heading '%s' is not in the format" % t)
    seen = set()
    for i, t in got:
        if t in seen:
            problem(probs, i, "heading '%s' appears twice" % t)
        seen.add(t)
    known = [t for t in got_t if t in want]
    order = [t for t in want if t in known]
    dedup = []
    for t in known:
        if t not in dedup:
            dedup.append(t)
    if dedup != order:
        problem(probs, None, "headings are out of order; expected: %s" % " / ".join(want))


def section_range(doc, key):
    """(start, end) line range of the heading `key`, ending at the next heading of
    the same or higher level."""
    if key is None:
        return None
    lvl = len(key.split(" ", 1)[0])
    for n, (i, l, t) in enumerate(doc.headings):
        if t == key:
            end = len(doc.lines)
            for j, l2, _ in doc.headings[n + 1:]:
                if l2 <= lvl:
                    end = j
                    break
            return i, end
    return None


def first_table(doc, key):
    """Header cells, header index and data rows [(idx, cells)] of the first
    table after heading `key` and before the next heading of any level."""
    rng = section_range(doc, key)
    if not rng:
        return None
    start, _ = rng
    nxt = len(doc.lines)
    for j, _, _ in doc.headings:
        if j > start:
            nxt = j
            break
    i = start + 1
    while i < nxt:
        ln = doc.lines[i]
        if not doc.in_code[i] and ln.strip().startswith("|"):
            head = split_cells(ln)
            if i + 1 >= nxt or not doc.lines[i + 1].strip().startswith("|"):
                return {"head": head, "idx": i, "rows": [], "bad_sep": False}  # empty table
            if not is_sep(doc.lines[i + 1]):
                return {"head": head, "idx": i, "rows": [], "bad_sep": True}
            rows = []
            j = i + 2
            while j < nxt and doc.lines[j].strip().startswith("|"):
                rows.append((j, split_cells(doc.lines[j])))
                j += 1
            return {"head": head, "idx": i, "rows": rows, "bad_sep": False}
        i += 1
    return {"head": None, "idx": start, "rows": [], "bad_sep": False}


def check_tables(doc, docname, spec, probs):
    tables = {}
    rules = TABLE_RULES.get(docname, {})
    for key in spec["table_order"]:
        cols = spec["tables"][key]
        t = first_table(doc, key)
        if t is None:
            if key.startswith("### "):
                problem(probs, None, "missing sub-heading '%s'" % key)
            continue  # missing ## heading already reported
        if t["head"] is None:
            problem(probs, t["idx"], "no table under '%s'; expected | %s |" % (key, " | ".join(cols)))
            continue
        if t["bad_sep"]:
            problem(probs, t["idx"], "table under '%s' has no separator row (| --- |) after its header" % key)
            continue
        if t["head"] != cols:
            problem(probs, t["idx"], "table under '%s' has columns | %s |; expected | %s |"
                    % (key, " | ".join(t["head"]), " | ".join(cols)))
            continue
        tables[key] = t
        r = rules.get(key, {})
        rows = t["rows"]
        if len(rows) < r.get("min", 0):
            problem(probs, t["idx"], "table under '%s' needs at least %d row(s), has %d" % (key, r["min"], len(rows)))
        ids = {}
        for idx, cells in rows:
            if len(cells) != len(cols):
                problem(probs, idx, "row under '%s' has %d cells; expected %d" % (key, len(cells), len(cols)))
                continue
            if all(v in ("—", "-", "–", "") for v in cells):
                problem(probs, idx, "row under '%s' holds only '—'; an empty table is the header row only" % key)
                continue
            for c, v in zip(cols, cells):
                if not v:
                    problem(probs, idx, "empty cell in column '%s' under '%s' (write — for nothing)" % (c, key))
            if "id" in r and cells[0]:
                if not re.match("^(%s)$" % r["id"], cells[0]):
                    problem(probs, idx, "ID '%s' under '%s' does not match %s" % (cells[0], key, r["id"].replace("\\d+", "<n>")))
                elif cells[0] in ids:
                    problem(probs, idx, "duplicate ID '%s' under '%s'" % (cells[0], key))
                else:
                    ids[cells[0]] = idx
            for c, allowed in r.get("enums", {}).items():
                v = cells[cols.index(c)]
                if v and v not in allowed:
                    problem(probs, idx, "'%s' under '%s' must be one of: %s; got '%s'" % (c, key, " | ".join(allowed), v))
            for c, pat in r.get("pattern", {}).items():
                v = cells[cols.index(c)]
                if v and not re.match("^(%s)$" % pat, v):
                    problem(probs, idx, "'%s' under '%s' has a bad value '%s'" % (c, key, v))
            for c, kinds in r.get("refs_all", {}).items():
                v = cells[cols.index(c)]
                found = set(m.group(1) for m in ID_TOKEN_RE.finditer(v))
                for k in kinds:
                    if v and k not in found:
                        problem(probs, idx, "'%s' under '%s' must cite a %s ID; got '%s'" % (c, key, k, v))
            for c, kinds in r.get("refs", {}).items():
                v = cells[cols.index(c)]
                found = [m.group(1) for m in ID_TOKEN_RE.finditer(v)]
                if v and not any(k in kinds for k in found):
                    problem(probs, idx, "'%s' under '%s' must cite a %s ID; got '%s'" % (c, key, " or ".join(kinds), v))
    return tables


def find_field(doc, label):
    for i, ln in doc.body():
        if ln.startswith(label):
            return i, ln[len(label):].strip()
    return None


def check_fields(doc, docname, spec, probs):
    vals = {}
    rules = FIELD_RULES.get(docname, {})
    for label in spec["fields"]:
        f = find_field(doc, label)
        if f is None:
            problem(probs, None, "missing field line '%s'" % label)
            continue
        i, v = f
        if not v:
            problem(probs, i, "field '%s' is empty" % label)
            continue
        pat = rules.get(label)
        if pat and not re.match("^(%s)$" % pat, v):
            problem(probs, i, "field '%s' has a bad value '%s'" % (label, v))
            continue
        vals[label] = (i, v)
    return vals


def check_next(doc, docname, probs):
    body = [(i, ln) for i, ln in enumerate(doc.lines) if ln.strip()]
    if not body:
        return None
    i, last = body[-1]
    m = re.match(r"^Next: (.+?)\s*$", last)
    if not m:
        problem(probs, i, "last line must be 'Next: <value>'; got '%s'" % last.strip()[:60])
        return None
    v = m.group(1)
    if BLOCKED_RE.match(v):
        return v
    if v not in NEXT[docname]:
        problem(probs, i, "Next value '%s' is not allowed for %s; use one of: %s | blocked: <reason>"
                % (v, docname, " | ".join(NEXT[docname])))
        return None
    others = [j for j, ln in enumerate(doc.lines) if ln.startswith("Next:") and j != i and not doc.in_code[j]]
    for j in others:
        problem(probs, j, "'Next:' line must appear once, as the last line")
    return v


def table_ids(tables, key):
    t = tables.get(key)
    return set(c[0] for _, c in t["rows"]) if t else set()


def check_id_refs(doc, docname, tables, probs, next_idx):
    own = OWN_KINDS.get(docname)
    if not own:
        return
    defined = set()
    for t in tables.values():
        for _, cells in t["rows"]:
            m = ID_TOKEN_RE.fullmatch(cells[0]) if cells else None
            if m and m.group(1) in own:
                defined.add(cells[0])
    reported = set()
    for i, ln in table_lines(doc):
        for m in ID_TOKEN_RE.finditer(ln):
            tok = m.group(0)
            if m.group(1) in own and tok not in defined and tok not in reported:
                reported.add(tok)
                problem(probs, i, "%s is used but has no row in this document" % tok)


def table_lines(doc):
    """Table rows in the body (IDs are checked in tables only, never in prose)."""
    for i, ln in doc.body():
        if ln.strip().startswith("|") and not is_sep(ln):
            yield i, ln


def open_rows(t, col="Status"):
    if not t:
        return 0
    k = t["head"].index(col)
    return sum(1 for _, c in t["rows"] if len(c) > k and (c[k] == "open" or c[k].startswith("asked, no reply")))


def check_markers(doc, docname, tables, probs, final, next_idx):
    if docname not in MARKER_TABLES:
        return
    gkey, nkey, okey = MARKER_TABLES[docname]
    granges = [section_range(doc, k) for k in (gkey, nkey)]

    def inside(i, r):
        return r is not None and r[0] <= i < r[1]

    ai = tbd = cl = 0
    first = {}
    for i, ln in doc.body():
        if i == next_idx:
            continue
        n_ai, n_tbd, n_cl = ln.count(MARK_AI), ln.count(MARK_TBD), len(CLARIFY_RE.findall(ln))
        if not inside(i, granges[0]):
            ai += n_ai
            if n_ai:
                first.setdefault("ai", i)
        if not inside(i, granges[1]):
            tbd += n_tbd
            if n_tbd:
                first.setdefault("tbd", i)
        cl += n_cl  # a CLARIFY inside the open-items table also needs an open row
        if n_cl:
            first.setdefault("cl", i)
        rest = CLARIFY_RE.sub(" ", ln.replace(MARK_AI, " ").replace(MARK_TBD, " "))
        if "AI GENERATED" in rest.upper().replace("-", " ") or "⚠" in rest:
            problem(probs, i, "text looks like a guess marker but is not the exact string %s" % MARK_AI)
        if re.search(r"\bTBD\b", rest):
            problem(probs, i, "text looks like a not-asked marker but is not the exact string %s" % MARK_TBD)
        if "CLARIFY" in rest:
            problem(probs, i, "text looks like a CLARIFY marker but is not '[CLARIFY: <question>]'")
        if ln.strip().startswith("|"):
            for cell in split_cells(ln):
                n = cell.count(MARK_AI) + cell.count(MARK_TBD) + len(CLARIFY_RE.findall(cell))
                if n > 1:
                    problem(probs, i, "one table cell holds %d markers; never two in one cell" % n)
                    break

    gt, nt, ot = tables.get(gkey), tables.get(nkey), tables.get(okey)
    if ai:
        if gkey is None:
            problem(probs, first["ai"], "%s is not allowed in %s" % (MARK_AI, docname))
        elif gt is not None and ai != open_rows(gt):
            problem(probs, first["ai"], "%d guess marker(s) but %d open row(s) in '%s'; each marker needs one row"
                    % (ai, open_rows(gt), gkey))
    elif gt is not None and open_rows(gt):
        problem(probs, gt["idx"], "%d open row(s) in '%s' but no %s in the text" % (open_rows(gt), gkey, MARK_AI))
    if tbd:
        if nkey is None:
            problem(probs, first["tbd"], "%s is not allowed in %s" % (MARK_TBD, docname))
        elif nt is not None and tbd != open_rows(nt):
            problem(probs, first["tbd"], "%d %s but %d open row(s) in '%s'; each needs one row"
                    % (tbd, MARK_TBD, open_rows(nt), nkey))
    elif nt is not None and open_rows(nt):
        problem(probs, nt["idx"], "%d open row(s) in '%s' but no %s in the text" % (open_rows(nt), nkey, MARK_TBD))
    if cl:
        if okey is None:
            problem(probs, first["cl"], "[CLARIFY: ...] is not allowed in %s (it has no open-items table)" % docname)
        elif ot is not None and cl > open_rows(ot):
            problem(probs, first["cl"], "%d [CLARIFY: ...] marker(s) but only %d open row(s) in '%s'; each needs an open item"
                    % (cl, open_rows(ot), okey))
    # contracts 12.3: a 'moved to clarify' row names an OI that exists, and a
    # [CLARIFY: ...] in the text carries that OI ID on its line.
    oi_ids = set(c[0] for _, c in ot["rows"]) if ot else set()
    orange = section_range(doc, okey)
    clarify_lines = [ln for i, ln in doc.body() if CLARIFY_RE.search(ln) and not any(
        inside(i, r) for r in (granges[0], granges[1], orange))]
    for key, t in ((gkey, gt), (nkey, nt)):
        if not t or "Status" not in t["head"]:
            continue
        k = t["head"].index("Status")
        for idx, c in t["rows"]:
            if len(c) <= k or c[k] != "moved to clarify":
                continue
            ois = [m.group(0) for m in ID_TOKEN_RE.finditer(" ".join(c)) if m.group(1) == "OI"]
            if not ois:
                problem(probs, idx, "'moved to clarify' row under '%s' must name its open item (see OI<n>)" % key)
                continue
            for oi in ois:
                if oi not in oi_ids:
                    problem(probs, idx, "'moved to clarify' row names %s, which is not in '%s'" % (oi, okey))
                elif not any(re.search(r"\b%s\b" % oi, ln) for ln in clarify_lines):
                    problem(probs, idx, "'moved to clarify' row names %s, but no [CLARIFY: ...] line in the text carries %s" % (oi, oi))
    if final:
        if ai:
            problem(probs, first["ai"], "--final: %d unconfirmed %s left" % (ai, MARK_AI))
        if tbd:
            problem(probs, first["tbd"], "--final: %d %s left" % (tbd, MARK_TBD))
        if gt is not None and open_rows(gt) and not ai:
            problem(probs, gt["idx"], "--final: '%s' still has open rows" % gkey)
        if nt is not None and open_rows(nt) and not tbd:
            problem(probs, nt["idx"], "--final: '%s' still has open rows" % nkey)


def prd_ids(path):
    try:
        with open(path, encoding="utf-8") as f:
            lines = f.read().splitlines()
    except OSError as e:
        raise UsageError("cannot read --prd file: %s" % e)
    ids, reqs = set(), []
    for ln in lines:
        if ln.strip().startswith("|") and not is_sep(ln):
            cells = split_cells(ln)
            m = ID_TOKEN_RE.fullmatch(cells[0]) if cells else None
            if m and m.group(1) in PRD_KINDS:
                ids.add(cells[0])
                if m.group(1) == "R" and cells[0] not in reqs:
                    reqs.append(cells[0])
    if not reqs:
        raise UsageError("--prd file has no requirement rows (R1, R2 ...)")
    return ids, reqs


def check_against_prd(doc, docname, tables, prd_path, probs, next_idx):
    ids, reqs = prd_ids(prd_path)
    reported = set()
    for i, ln in table_lines(doc):
        for m in ID_TOKEN_RE.finditer(ln):
            if m.group(1) in PRD_KINDS - {"OI"} and m.group(0) not in ids and m.group(0) not in reported:
                reported.add(m.group(0))
                problem(probs, i, "%s is cited but does not exist in the PRD" % m.group(0))
    key = {"coding-spec": "## Coverage", "handoff-check": "## Trace"}.get(docname)
    if key:
        have = table_ids(tables, key)
        for r in reqs:
            if r not in have:
                problem(probs, None, "PRD requirement %s has no row in '%s'" % (r, key))


def check_versions(doc, docname, probs):
    """Contracts 12.4 (a review has the version of what it reviews) and 12.5 (spec numbering)."""
    ver, inputs = doc.header.get("version", ""), doc.header.get("inputs", "")
    if not ver.isdigit():
        return
    if docname in REVIEWED_DOC:
        kind = REVIEWED_DOC[docname]
        named = [int(n) for n in re.findall(r"(?<![\w-])%s-v(\d+)\.md\b" % re.escape(kind), inputs)]
        if int(ver) not in named:
            problem(probs, 0, "%s v%s must review %s-v%s.md, and name it in inputs (contracts 12.4)" % (docname, ver, kind, ver))
        elif max(named) > int(ver):
            problem(probs, 0, "inputs name %s-v%d.md, newer than this review's version %s (contracts 12.4)" % (kind, max(named), ver))
    if docname in SPEC_DOCS:
        older = [(m.group(1), int(m.group(2))) for m in SPEC_INPUT_RE.finditer(inputs)]
        top = max(older, key=lambda x: x[1]) if older else None
        if top and top[1] >= int(ver):
            problem(probs, 0, "version %s must be above every spec or handoff check in the packet; inputs name %s-v%d.md (contracts 12.5)" % (ver, top[0], top[1]))


# ---------------------------------------------------------------- doc rules

def doc_specific(doc, docname, tables, fields, next_value, probs):
    def blockers_open(key):
        t = tables.get(key)
        if not t:
            return None
        h = t["head"]
        return sum(1 for _, c in t["rows"] if len(c) == len(h)
                   and c[h.index("Severity")] == "blocker" and c[h.index("Status")] == "open")

    v = lambda label: fields.get(label, (None, None))[1]

    if docname == "solution-case":
        t = tables.get("## Measures")
        if t:
            kinds = set(c[0][:1] for _, c in t["rows"] if c and c[0])
            for k, name in (("M", "success measure (M row)"), ("G", "guardrail (G row)")):
                if k not in kinds:
                    problem(probs, t["idx"], "'## Measures' needs at least one %s" % name)
    if docname == "prd":
        t = tables.get("## Measures")
        if t:
            kinds = set(c[0][:1] for _, c in t["rows"] if c and c[0])
            for k, name in (("M", "success measure (M row)"), ("G", "guardrail (G row)")):
                if k not in kinds:
                    problem(probs, t["idx"], "'## Measures' needs at least one %s" % name)
        st = v("**Status:**")
        want = {"spec-writer": "Ready for gate", "reviewer:prd + os-review": "Draft"}.get(next_value)
        if st and want and st != want:
            problem(probs, fields["**Status:**"][0], "Next is %s, so Status must be '%s' (contracts 12.9); got '%s'" % (next_value, want, st))
        for i, lvl, text in doc.headings:
            if lvl >= 3 and PRD_FORBIDDEN_SUB.search(text):
                problem(probs, i, "heading '%s' looks like how to build it; the PRD says why and what only" % text)
    if docname in ("validation-review", "prd-review"):
        n = blockers_open("## Findings")
        b = v("**Blockers open:**")
        if n is not None and b is not None and int(b) != n:
            problem(probs, fields["**Blockers open:**"][0], "Blockers open says %s but the table has %d open blocker(s)" % (b, n))
        if docname == "validation-review" and next_value == "guide:fix-case" and n == 0:
            problem(probs, None, "Next is guide:fix-case but there is no open blocker")
    if docname == "validation-review":
        t = tables.get("## Checks")
        if t:
            names = [c[0] for _, c in t["rows"]]
            want = ["Evidence", "Measure", "Strategy fit", "Already exists"]
            if sorted(names) != sorted(want):
                problem(probs, t["idx"], "'## Checks' must have exactly these rows: %s; got %s" % (", ".join(want), ", ".join(names)))
        sc, verdict = v("**Small change:**"), v("**Verdict:**")
        n = blockers_open("## Findings")
        if sc == "confirmed" and (verdict != "go" or n):
            problem(probs, fields["**Small change:**"][0], "small change can be confirmed only with verdict go and no open blocker")
        if next_value == "guide:specify" and sc != "confirmed":
            problem(probs, None, "Next is guide:specify but the small change is not confirmed")
        if verdict == "stop" and next_value and next_value != "gate-1" and not BLOCKED_RE.match(next_value):
            problem(probs, None, "Verdict is stop, so Next must be gate-1 (contracts 12.8); got '%s'" % next_value)
    if docname == "plain-summary":
        words = 0
        for i, ln in doc.body():
            if ln.startswith("Next:") or re.match(r"^# ", ln):
                continue
            words += len(re.findall(r"\w+", ln))
            for m in ID_TOKEN_RE.finditer(ln):
                problem(probs, i, "ID %s found; the plain summary holds no IDs" % m.group(0))
                break
        if words > PLAIN_SUMMARY_MAX_WORDS:
            problem(probs, None, "plain summary has %d words; one page is at most %d" % (words, PLAIN_SUMMARY_MAX_WORDS))
    if docname == "coding-spec":
        tc, cov = tables.get("## Test cases"), tables.get("## Coverage")
        if tc and cov:
            tc_ids = table_ids(tables, "## Test cases")
            cov_r = table_ids(tables, "## Coverage")
            def r_ids(text):  # whole tokens only: R1 never matches R10
                return set(m.group(0) for m in ID_TOKEN_RE.finditer(text) if m.group(1) == "R")
            h = tc["head"]
            ci, gi = h.index("Case"), h.index("Given")
            cited = set()
            for idx, c in tc["rows"]:
                if len(c) != len(h):
                    continue
                cited |= r_ids(c[1])
                kinds = set(m.group(1) for m in ID_TOKEN_RE.finditer(c[1]))
                if c[ci] == "regression":  # contracts 12.10: an R or a US is enough
                    if not kinds & {"R", "US"}:
                        problem(probs, idx, "regression case %s must cite an R or US ID in 'PRD IDs'" % c[0])
                    if not MUST_NOT_BREAK_RE.search(" ".join(c[gi:gi + 3])):
                        problem(probs, idx, "regression case %s must say 'must not break' in Given, When or Then" % c[0])
                else:
                    for k in ("R", "US"):
                        if c[1] and k not in kinds:
                            problem(probs, idx, "'PRD IDs' under '## Test cases' must cite a %s ID; got '%s'" % (k, c[1]))
            for r in sorted(cited - cov_r):
                problem(probs, cov["idx"], "%s is tested but has no row in '## Coverage'" % r)
            listed = set()
            for idx, c in cov["rows"]:
                for m in ID_TOKEN_RE.finditer(c[1] if len(c) > 1 else ""):
                    if m.group(1) == "TC" and m.group(0) not in tc_ids:
                        problem(probs, idx, "Coverage cites %s, which is not in '## Test cases'" % m.group(0))
                    elif m.group(1) == "TC":
                        listed.add(m.group(0))
                        row = [cc for _, cc in tc["rows"] if cc[0] == m.group(0)][0]
                        regression_us_only = len(row) == len(h) and row[ci] == "regression" and not r_ids(row[1])
                        if c[0] not in r_ids(row[1]) and not regression_us_only:
                            problem(probs, idx, "Coverage lists %s under %s, but %s does not cite %s" % (m.group(0), c[0], m.group(0), c[0]))
            for idx, c in tc["rows"]:
                if c and c[0] in tc_ids and c[0] not in listed:
                    problem(probs, idx, "%s is not listed in '## Coverage'; every test case needs a Coverage row" % c[0])
    if docname == "handoff-check":
        res = v("**Result:**")
        t = tables.get("## Trace")
        untraced = sum(1 for _, c in t["rows"] if c[-1] == "not traced") if t else 0
        n = blockers_open("## Findings") or 0
        if res == "pass" and (untraced or n):
            problem(probs, fields["**Result:**"][0], "Result is pass but %d row(s) are not traced and %d blocker(s) are open" % (untraced, n))
        if next_value == "spec-writer" and res == "pass":
            problem(probs, None, "Next is spec-writer but Result is pass")
        loops = v("**Handoff loops:**")
        if next_value == "spec-writer" and loops and int(loops[0]) >= 2:
            problem(probs, fields["**Handoff loops:**"][0], "Next is spec-writer but handoff loops are at the cap (%s); open problems go to Gate 2" % loops)
    if docname == "change-request":
        cr = v("**CR:**")
        if cr and doc.header.get("version") and cr[2:] != doc.header["version"]:
            problem(probs, fields["**CR:**"][0], "CR %s does not match header version %s" % (cr, doc.header["version"]))
        gaps, opts = tables.get("## Gaps"), tables.get("## Options")
        if gaps and opts:
            gap_ids = table_ids(tables, "## Gaps")
            count = {}
            for idx, c in opts["rows"]:
                if c[0] not in gap_ids:
                    problem(probs, idx, "option names %s, which is not in '## Gaps'" % c[0])
                count[c[0]] = count.get(c[0], 0) + 1
            for g in sorted(gap_ids):
                if count.get(g, 0) < 2:
                    problem(probs, opts["idx"], "%s needs at least two options in '## Options'" % g)
    if docname == "gate-1-decision":
        want = {"go": ["guide:specify"], "rework": ["guide:fix-case", "gate-1"],
                "stop": ["closed"]}.get(v("**Decision:**"))
        if want and next_value and next_value not in want and not BLOCKED_RE.match(next_value):
            problem(probs, None, "Decision %s needs 'Next: %s', got '%s'" % (v("**Decision:**"), "' or 'Next: ".join(want), next_value))
    if docname == "gate-2-comments":
        want = {"comments": ["guide:change", "gate-2"], "approved": ["approved"],
                "stopped": ["closed"]}.get(v("**Outcome:**"))
        if want and next_value and next_value not in want and not BLOCKED_RE.match(next_value):
            problem(probs, None, "Outcome %s needs 'Next: %s', got '%s'" % (v("**Outcome:**"), "' or 'Next: ".join(want), next_value))
        t = tables.get("## Answers to open items")
        if v("**Outcome:**") == "approved" and t:
            k = t["head"].index("Answer")
            for idx, c in t["rows"]:
                if len(c) > k and not re.match("^(%s)$" % GATE2_APPROVAL_ANSWER, c[k]):
                    problem(probs, idx, "on approval each Answer is 'accepted as open' or 'decided: <answer>' (contracts 12.12); got '%s'" % c[k])
        rnd = v("**Round:**")
        if rnd and doc.header.get("version") and rnd != doc.header["version"]:
            problem(probs, fields["**Round:**"][0], "Round %s does not match header version %s" % (rnd, doc.header["version"]))
        if rnd and rnd.isdigit() and int(rnd) > 2 and v("**Outcome:**") == "comments" and next_value != "gate-2":
            problem(probs, fields["**Round:**"][0], "Comments after round 2 are past the cap: the file must end 'Next: gate-2'")
    if docname == "run-state":
        c = v("Counters:")
        if c:
            m = COUNTERS_RE.match(c)
            caps = [2, 1, 2, 2, 2, 2]
            for n, cap in zip(m.groups(), caps):
                if int(n) > cap:
                    problem(probs, fields["Counters:"][0], "a counter is past its cap (%s/%d)" % (n, cap))
        if any(ln.startswith("Next:") for _, ln in doc.body()):
            problem(probs, None, "run state has no 'Next:' line")


# ---------------------------------------------------------------- main

def run(docname, path, prd=None, final=False):
    """Return a list of problem strings (empty means pass). Raises UsageError."""
    if docname not in DOCS:
        raise UsageError("unknown doc '%s'; use one of: %s" % (docname, ", ".join(DOCS)))
    spec = parse_format(find_format_file(docname))
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        raise UsageError("cannot read %s: %s" % (path, e))
    has_header = docname != "run-state"
    doc = Doc(text, has_header)
    probs = []
    if has_header:
        parse_header(doc, probs)
        check_header(doc, docname, probs)
    elif doc.lines and doc.lines[0].strip() == "---":
        problem(probs, 0, "run state has no front-matter header; start with '# Run state: <idea title>'")
    collect_headings(doc)
    check_title(doc, docname, probs)
    check_headings(doc, spec, probs)
    tables = check_tables(doc, docname, spec, probs)
    fields = check_fields(doc, docname, spec, probs)
    next_value, next_idx = None, None
    if has_header:
        next_value = check_next(doc, docname, probs)
        nz = [i for i, ln in enumerate(doc.lines) if ln.strip()]
        next_idx = nz[-1] if nz and doc.lines[nz[-1]].startswith("Next:") else None
    check_id_refs(doc, docname, tables, probs, next_idx)
    check_markers(doc, docname, tables, probs, final, next_idx)
    if final and docname == "prd":
        st = fields.get("**Status:**")
        if st and st[1] != "Ready for gate":
            problem(probs, st[0], "--final: Status must be 'Ready for gate', not %s" % st[1])
    if prd:
        check_against_prd(doc, docname, tables, prd, probs, next_idx)
    if has_header:
        check_versions(doc, docname, probs)
    doc_specific(doc, docname, tables, fields, next_value, probs)
    out = []
    for idx, msg in sorted(probs, key=lambda p: (-1 if p[0] is None else p[0])):
        out.append("%s:%s: %s" % (path, "" if idx is None else idx + 1, msg) if idx is not None else "%s: %s" % (path, msg))
    return out


def main(argv):
    args = list(argv)
    prd, final = None, False
    pos = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--final":
            final = True
        elif a == "--prd":
            if i + 1 >= len(args):
                return usage("--prd needs a file")
            prd = args[i + 1]
            i += 1
        elif a.startswith("--prd="):
            prd = a.split("=", 1)[1]
        elif a in ("-h", "--help"):
            print(__doc__.strip())
            return 0
        elif a.startswith("-"):
            return usage("unknown option %s" % a)
        else:
            pos.append(a)
        i += 1
    if len(pos) != 2:
        return usage("need <doc> and <file>")
    try:
        problems = run(pos[0], pos[1], prd, final)
    except UsageError as e:
        return usage(str(e))
    except Exception as e:  # a bug in the checker, not in the output
        sys.stderr.write("internal error in check_output.py: %r\n" % e)
        return 2
    if problems:
        for p in problems:
            print("FAIL " + p)
        print("format check failed: %d problem(s) in %s (%s)" % (len(problems), pos[1], pos[0]))
        return 1
    print("format check passed: %s (%s)" % (pos[1], pos[0]))
    return 0


def usage(msg):
    sys.stderr.write("usage error: %s\nusage: check_output.py <doc> <file> [--prd <prd file>] [--final]\n" % msg)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
