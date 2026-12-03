#!/usr/bin/env python3
"""Format check for PRD workflow outputs, contract 3.4 (contract#every-output, #ids-and-open-items, #findings,
#reading, #formats-and-check). Shape only, never judgement.

Usage: check_output.py <doc> <file> [--agent <agent-id>] [--run a|b|single] [--final] [--direct] [--prev <file>]...
                       [--formats DIR] [--agents-dir DIR]
--prev: an earlier review, validation or OS review of the previous version (never the previous document),
once per file; for concept, change-request, prd (## Review answers) and validation (## Earlier findings).
--run: a validation's run letter from the task line; fails if **Run:** says another run.
--direct: an OS review a person asked for outside a run (allows Next: none and any **Reviewed:** file).
Blocked short form: a doc whose only ## heading is ## In short and that ends `Next: blocked: <reason>`
passes with its header alone (contract#next-values).
Formats: --formats, else formats/ next to this script, else ../formats/.
Reading lists (for ## Files read): the ```reading block of <agents-dir>/<agent>/AGENTS.md. Agents dir:
--agents-dir, else the folder above this script (shared/check_output.py -> ../<agent>/AGENTS.md),
else ../agents/.
Exit 0 pass (prints OK), 1 fail (one problem per line, then FAIL), 2 usage. Python 3 standard library only.
"""
import argparse
import os
import re
import sys

HEADER_KEYS = ["doc", "idea", "version", "agent", "date", "inputs"]
AGENTS = ["guide", "concept-reviewer", "prd-validator", "csp-os-review", "customer-os-review"]
WRITERS = {"dimension": ["concept-reviewer"], "review": ["concept-reviewer"], "validation": ["prd-validator"],
           "os-review": ["csp-os-review", "customer-os-review"]}          # every other doc: guide
OS_SIDE = {"csp-os-review": "csp", "customer-os-review": "customer"}
RUN_STATE_NEXT = {"review:options", "review:change", "review:concept", "review:prd", "review:prd-final", "wait",
                  "guide:specify", "guide:revise", "guide:switch-full", "approved", "approved-small", "closed",
                  "none"}
ROUTING = {"review", "validation", "os-review"}       # end `Next: guide:reviewed`; every other doc `Next: none`
BLOCKED = re.compile(r"blocked: \S.*")
VERDICTS = ["PASS", "PASS WITH CONDITIONS", "CANNOT DETERMINE", "NEEDS AMENDMENT", "CONFLICT"]
SEVERITIES = ["Critical", "High", "Medium", "Low"]
OI_RULES = (("Kind", ["guess", "default", "question", "finding"]),
            ("For", ["owner", "gate-1", "gate-2", "code owner", "engineering", "design", "OS owner"]),
            ("Status", ["open", "confirmed", "corrected", "answered", "accepted as open"]))
FINDING_STATUS = ["open", "closed", "disputed", "overridden"]
ENUMS = {  # table heading -> allowed values per column
    "## Findings": (("Severity", SEVERITIES),
                    ("Who answers", ["guide", "owner", "engineering", "OS owner", "gate"]),
                    ("Status", FINDING_STATUS)),
    "## Acceptance criteria": (("Kind", ["normal", "rule held", "rule broken", "at limit", "past limit", "failure",
                                         "branch"]),),
    "## Engineering questions": (("Decide before build", ["yes", "no"]),),
    "## Part verdicts": (("Verdict", VERDICTS),),
    "## Strategy rows": (("Holds / breaks / not relevant", ["holds", "breaks", "not relevant"]),),
    "## Carry into solutioning": (("Severity", ["Medium", "Low"]),),
    "## Earlier findings": (("Status now", FINDING_STATUS),),
    "## Review answers": (("Status", ["fixed", "cut", "default", "asked", "disputed", "owner kept", "carried"]),),
    "## OS impact": (("Side", ["csp", "customer"]), ("In scope", ["yes", "no", "unsure"])),
    "## Open items": OI_RULES, "### Open items": OI_RULES}
ZERO_BLOCKING_VERDICTS = ["go", "small-ok", "ready"]
RULE_LEVEL = {"K": "Critical", "H": "High", "M": "Medium", "L": "Low"}
RULE_ID = re.compile(r"(K[1-4]|H[1-7]|M|L)( borderline)?")
OS_RULE = re.compile(r"(os-[a-z]+(?:-[a-z]+)*)( borderline)?")     # codes set in the prd-os-review-core skill
CONCEPT_RULE = re.compile(r"concept-(C (?:not-real|exists)|H (?:evidence|strategy|simpler|decide)|M|L)( borderline)?")
X0_RESULTS = ["small path holds", "full-path", "simpler-option"]
STEPS_RUN, FILES_READ = "## Steps run", "## Files read"
EMPTY = {"", "—", "–", "-"}
NO_HEADER = {"run-state"}         # contract#run-state: no header, Steps run or Files read
ANSWERING_DOCS = {"concept", "change-request", "prd"}    # --prev: ## Review answers
PREV_DOCS = ANSWERING_DOCS | {"validation"}              # validation: ## Earlier findings
STAGES = ["chat", "options-review", "change-review", "sign-off", "concept-review", "gate-1", "prd", "prd-review",
          "gate-2", "approved", "closed"]
STAGE_FOR_NEXT = {  # the run-state Stage each Next fits (wait, none, blocked fit any)
    "review:options": ["options-review"], "review:change": ["change-review"], "review:concept": ["concept-review"],
    "review:prd": ["prd-review"], "review:prd-final": ["prd-review"], "guide:specify": ["gate-1", "prd"],
    "guide:revise": STAGES[:-2], "guide:switch-full": STAGES[:-2],
    "approved": ["approved"], "approved-small": ["approved"], "closed": ["closed"]}
LATEST = ["code facts", "options", "concept", "change request", "PRD", "design brief"]
OS_STAGE_DOC = {"options": "options", "concept": "concept", "prd": "prd", "prd-changes": "prd",
                "change": "change-request"}
SIZE = re.compile(r"(\d[\d,]*) words · (\d+) AC")


def split_row(line):
    s = line.strip()
    s = s[1:] if s.startswith("|") else s
    s = s[:-1] if s.endswith("|") and not s.endswith("\\|") else s
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", s)]   # `\|` is a literal pipe


def unquote(s):
    return s.strip().strip("`").strip()


def fenced_blocks(text):
    """[(info string, non-empty stripped body lines)] for every ``` block."""
    blocks, cur = [], None
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("```"):
            if cur is not None:
                blocks.append(cur)
            cur = (s[3:].strip(), []) if cur is None else None
        elif cur is not None and s:
            cur[1].append(s)
    return blocks


def table_spec(s):
    head, cols = s.split("=>", 1)
    return head.strip(), split_row(cols)


def load_format(path):
    spec = {"headings": [], "tables": {}, "fields": [], "steps": [], "lists": {}, "verdicts": {},
            "dim_tables": {}, "strategy": []}
    for info, lines in fenced_blocks(read(path)):
        key = None
        for s in lines:
            if info == "format" and re.fullmatch(r"[a-z]+:", s):
                key = s[:-1]
            elif info == "format" and key == "tables":
                spec["tables"].update([table_spec(s)])
            elif info == "format" and key and s.startswith("- "):
                spec.setdefault(key, []).append(s[2:].strip())
            elif info in ("dimensions", "stages", "checks", "verdicts", "dimension-tables"):
                k, v = (x.strip() for x in s.split(":", 1))
                if info == "dimension-tables":
                    spec["dim_tables"][k] = table_spec(v)
                else:
                    spec["verdicts" if info == "verdicts" else "lists"][k] = [x.strip() for x in v.split(",")]
            elif info == "strategy":                        # dimension.md
                spec["strategy"].append(s.split()[0])
    return spec


def norm_path(p):
    """One spelling per path: wiom-builder-documents paths bare, other repos as `<repo>:<path>`."""
    p = unquote(p)
    p = p[len("wiom-tech/"):] if p.startswith("wiom-tech/") and ":" in p else p
    return p.split(":", 1)[1] if p.startswith("wiom-builder-documents:") else p


def load_reading(path):
    """(allowed patterns, never patterns) from the ```reading block of an AGENTS.md, or None if no block."""
    blocks = [lines for info, lines in fenced_blocks(read(path)) if info == "reading"]
    if not blocks:
        return None
    allow, never = [], []
    for s in blocks[0]:
        kind, _, rest = s.partition(":")
        pat = norm_path(re.sub(r"<[^>/]+>", "*", rest.split(" | ", 1)[0]))
        if kind.strip() in ("always", "when"):
            allow.append(pat)
        elif kind.strip() == "never":
            never.append(pat)
    return allow, never


def glob_re(pattern):
    """`*` matches within one path segment, `**` across segments."""
    return re.compile(".*".join(re.escape(p).replace(r"\*", "[^/]*") for p in pattern.split("**")))


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class Table:   # rows: (line number, {column: cell}, cell count)
    def __init__(self, cols, rows, start, end):
        self.cols, self.rows, self.start, self.end = cols, rows, start, end

    def column(self, name):
        return [r.get(name, "") for _, r, _ in self.rows]


class Doc:
    def __init__(self, text):
        self.lines = text.splitlines()
        self.fence, inside = [], False
        for line in self.lines:
            is_fence = line.strip().startswith("```")
            self.fence.append(is_fence or inside)
            inside = inside != is_fence
        self.header, self.header_end = None, -1
        if self.lines and self.lines[0].strip() == "---":
            end = next((i for i in range(1, len(self.lines)) if self.lines[i].strip() == "---"), None)
            if end:
                self.header_end, self.header = end, {k.strip(): v.strip() for k, v in
                                                     (l.split(":", 1) for l in self.lines[1:end] if ":" in l)}
        self.heads = [(i, len(l) - len(l.lstrip("#")), l.strip()) for i, l in enumerate(self.lines)
                      if re.match(r"#{1,6} \S", l) and not self.fence[i] and i > self.header_end]

    def section(self, heading):
        """(first body line, end) of the first such heading, up to the next of the same or higher level."""
        level = len(heading.split(" ", 1)[0])
        for n, (i, _, text) in enumerate(self.heads):
            if text == heading:
                return i + 1, next((j for j, lv, _ in self.heads[n + 1:] if lv <= level), len(self.lines))
        return None

    def table(self, start, end):
        """First table in [start, end), before any heading."""
        end = next((j for j, _, _ in self.heads if start <= j < end), end)
        is_row = [not self.fence[k] and self.lines[k].strip().startswith("|") for k in range(len(self.lines))]
        i = next((k for k in range(start, end) if is_row[k]), None)
        if i is None:
            return None
        j = next((k for k in range(i, end) if not is_row[k]), end)
        cols, body = split_row(self.lines[i]), list(range(i + 1, j))
        if body and all(re.fullmatch(r":?-+:?", c) for c in split_row(self.lines[body[0]])):
            body = body[1:]
        cells = [(k + 1, split_row(self.lines[k])) for k in body]
        return Table(cols, [(n, dict(zip(cols, c)), len(c)) for n, c in cells], i, j)

    def field(self, label):
        for i, l in enumerate(self.lines):
            s = re.sub(r"^[-*] ", "", l.strip())
            if not self.fence[i] and i > self.header_end and s.startswith(label):
                return s[len(label):].strip()
        return None

    def title(self):
        return next((t for _, lv, t in self.heads if lv == 1), "")


def blocking_ids(table, statuses=("open",)):
    return [r["ID"] for _, r, _ in (table.rows if table else [])
            if r.get("Severity") in ("Critical", "High") and r.get("Status") in statuses]


def stem(path):
    return os.path.basename(path)[:-3] if path.endswith(".md") else os.path.basename(path)


class Checker:
    def __init__(self, name, text, spec, reading, agent=None, final=False, prev=None, filename="", extra_spec=None,
                 direct=False):
        self.name, self.spec, self.reading, self.agent, self.final = name, spec, reading, agent, final
        self.d, self.prev, self.fails, self.tables, self.fields = Doc(text), prev or [], [], {}, {}
        self.filename, self.extra_spec, self.direct = os.path.basename(filename), extra_spec or {}, direct
        self.want_run = None              # --run: the run letter the task gave (validation only)
        self.dim = unquote(self.d.field("**Dimension:**") or "") if name == "dimension" else ""
        self.extra = spec["dim_tables"].get(self.dim)       # (heading, cols) of a dimension's own table
        self.writer = ((self.d.header or {}).get("agent") or "").split(" ")[0]

    def fail(self, msg, line=None):
        self.fails.append(("line %d: " % line if line else "") + msg)

    def rows(self, heading):
        return self.tables[heading].rows if heading in self.tables else []

    def value(self, label):
        return unquote(self.fields.get(label) or "")

    def first(self, label):
        return (self.value(label).split() or [""])[0]

    def short_form(self):
        """contract#next-values: header, ## In short with the reason, `Next: blocked: <reason>`."""
        last = next((l.strip() for l in reversed(self.d.lines) if l.strip()), "")
        h2 = [t for _, lv, t in self.d.heads if lv == 2]
        return self.name not in NO_HEADER and BLOCKED.fullmatch(last[len("Next: "):] if last.startswith("Next: ")
                                                                  else "") and h2 == ["## In short"]

    def run(self):
        full = self.name not in NO_HEADER
        if self.short_form():
            self.check_header()
            sec = self.d.section("## In short")
            if not any(self.d.lines[i].strip() and not self.d.lines[i].startswith("Next:") for i in range(*sec)):
                self.fail("## In short: give the reason the run could not finish")
            self.check_next()
            return self.fails
        if full:
            self.check_header()
        self.check_headings()
        for heading, cols in list(self.spec["tables"].items()) + ([self.extra] if self.extra else []):
            self.get_table(heading, cols)
        self.check_fields()
        if full:
            self.check_steps()
            self.check_files_read()
        self.check_next()
        self.check_links()
        self.check_open_items()
        self.check_enums()
        self.check_rules()
        if "## OS impact" in self.tables:
            self.check_os_impact()
        getattr(self, "check_" + self.name.replace("-", "_"), lambda: None)()
        if self.prev and self.name in ANSWERING_DOCS:
            self.check_review_answers()
        self.check_reviewed_version()
        return self.fails

    def check_header(self):           # contract#every-output
        h = self.d.header
        if h is None:
            return self.fail("header block missing: open and close it with '---' lines")
        writers = WRITERS.get(self.name, ["guide"])
        rules = {"doc": (re.escape(self.name), "'%s'" % self.name), "version": (r"\d+", "a number"),
                 "agent": (r"(%s) \d+\.\d+" % "|".join(writers), "'<agent-id> <MAJOR.MINOR>' with agent-id "
                           + " | ".join(writers)),
                 "date": (r"\d{4}-\d{2}-\d{2}", "YYYY-MM-DD")}
        for k in HEADER_KEYS:
            rx, want = rules.get(k, (".+", ""))
            if not h.get(k):
                self.fail("header: '%s:' missing or empty" % k)
            elif not re.fullmatch(rx, h[k]):
                self.fail("header: %s: is '%s', want %s" % (k, h[k], want))

    def check_headings(self):
        expected = list(self.spec["headings"])
        if self.extra:                # a dimension's own table goes after ## Findings
            expected.insert(expected.index("## Findings") + 1, self.extra[0])
        if self.name not in NO_HEADER:
            expected += [STEPS_RUN, FILES_READ]
        found = [(i, t) for i, lv, t in self.d.heads if lv in (2, 3)]
        texts, last = [t for _, t in found], -1
        for e in expected:
            if e not in texts:
                self.fail("heading missing: %s" % e)
                continue
            pos = texts.index(e)
            if texts.count(e) > 1:
                self.fail("heading appears more than once: %s" % e)
            if pos < last:
                self.fail("heading out of order: %s" % e, found[pos][0] + 1)
            last = max(last, pos)
        for i, lv, t in self.d.heads:
            if lv == 2 and t not in expected:
                self.fail("heading not in the format: %s" % t, i + 1)

    def get_table(self, heading, cols):
        sec = self.d.section(heading)
        if sec is None:
            return None               # the heading check reported it
        t = self.d.table(*sec)
        if t is None and any(self.d.lines[i].startswith("None") for i in range(*sec)):
            return None               # format prose allows `None.` / `None needed: <reason>`
        if t is None or t.cols != cols:
            got = " (found | %s |)" % " | ".join(t.cols) if t else ""
            return self.fail("%s: want a table | %s |%s" % (heading, " | ".join(cols), got), sec[0])
        seen = set()
        for n, row, width in t.rows:
            cells = list(row.values())
            if width != len(cols):
                self.fail("%s: row has %d cells, want %d" % (heading, width, len(cols)), n)
            elif all(c in EMPTY for c in cells):
                self.fail("%s: row of only '—'; an empty table is the header row only" % heading, n)
            elif "" in cells:
                self.fail("%s: empty cell in column '%s'" % (heading, cols[cells.index("")]), n)
            if cols[0] == "ID" and row["ID"] in seen:
                self.fail("%s: duplicate ID %s" % (heading, row["ID"]), n)
            seen.add(row.get("ID"))
        self.tables[heading] = t
        return t

    def check_fields(self):
        for label in self.spec["fields"]:
            v = self.fields[label] = self.d.field(label)
            if v is None or (self.name == "run-state" and not v):
                self.fail("field %s: %s" % ("missing" if v is None else "empty", label))

    def check_steps(self):            # contract#every-output
        t = self.get_table(STEPS_RUN, ["Step", "Done", "Evidence"])
        rows = {unquote(r["Step"]): (n, r) for n, r, _ in (t.rows if t else [])}
        for step in self.spec["steps"] if t else []:
            n, r = rows.get(step, (None, None))
            if r is None:
                self.fail("%s: step '%s' missing" % (STEPS_RUN, step))
                continue
            if r.get("Done") != "yes" and not re.fullmatch(r"no: \S.*", r.get("Done", "")):
                self.fail("%s: step '%s' Done must be 'yes' or 'no: <reason>'" % (STEPS_RUN, step), n)
            if r.get("Evidence", "") in EMPTY:
                self.fail("%s: step '%s' has no evidence (counts as not run)" % (STEPS_RUN, step), n)

    def check_files_read(self):       # contract#every-output and #reading
        sec = self.d.section(FILES_READ)
        if sec is None:
            return
        paths, t = [], self.d.table(*sec)
        if t is not None and t.cols != ["Path"]:
            self.fail("%s: table must have one column | Path |" % FILES_READ, t.start + 1)
        elif t is not None:
            paths += [(n, r["Path"]) for n, r, _ in t.rows]
        paths += [(i + 1, re.sub(r"^\s*[-*] ", "", self.d.lines[i])) for i in range(*sec)
                  if re.match(r"\s*[-*] \S", self.d.lines[i]) and not self.d.fence[i]]
        who = self.agent or self.writer
        if who not in AGENTS:
            return self.fail("%s: cannot tell the agent; pass --agent" % FILES_READ)
        reading = self.reading(who)
        if isinstance(reading, str):
            return self.fail("%s: %s" % (FILES_READ, reading))
        allow, never = ([glob_re(p) for p in ps] for ps in reading)
        for n, raw in paths:
            p = norm_path(raw)
            if ".." in re.split(r"[/:]", p):
                self.fail("%s: path climbs out with '..': %s" % (FILES_READ, p), n)
            elif any(rx.fullmatch(p) for rx in never):
                self.fail("%s: path is on the never list of %s: %s" % (FILES_READ, who, p), n)
            elif not any(rx.fullmatch(p) for rx in allow):
                self.fail("%s: path not on the reading list of %s: %s" % (FILES_READ, who, p), n)

    def check_next(self):             # contract#next-values
        lines, fence = self.d.lines, self.d.fence
        nexts = [i for i, l in enumerate(lines) if not fence[i] and l.strip().startswith("Next:")]
        last = max((i for i, l in enumerate(lines) if l.strip()), default=-1)
        m = re.fullmatch(r"Next: (.+)", lines[last].strip()) if last >= 0 else None
        v = self.next = m and m.group(1).strip()
        if len(nexts) > 1:
            self.fail("more than one Next: line")
        want = RUN_STATE_NEXT if self.name == "run-state" else {"none"} if self.direct \
            else {"guide:reviewed"} if self.name in ROUTING else {"none"}
        if not m:
            self.fail("last non-empty line must be 'Next: <value>'")
        elif not (BLOCKED.fullmatch(v) or v in want):
            self.fail("Next: '%s' is not allowed; want %s or blocked: <reason>" % (
                v, "a contract#next-values value the Guide writes" if self.name == "run-state"
                else " | ".join(want)), last + 1)

    def link(self, child, col, prefix, parent):
        """Each row of `child` names >= 1 ID of `parent` in `col`; returns the parent IDs never named."""
        ids, used = set(self.tables[parent].column("ID")), set()
        for n, r, _ in self.rows(child):
            refs = re.findall(r"\b(%s\d+)\b" % prefix, r.get(col, ""))
            if not refs:
                self.fail("%s: %s names no %s ID" % (child, r.get("ID"), prefix), n)
            for ref in refs:
                if ref not in ids:
                    self.fail("%s: %s names %s, not in %s" % (child, r.get("ID"), ref, parent), n)
            used.update(refs)
        return sorted(ids - used)

    def check_links(self):            # whole-token ID links
        have = self.tables.keys()
        if self.name == "prd" and {"## User stories", "## Requirements"} <= have:
            for us in self.link("## Requirements", "User story", "US", "## User stories"):
                self.fail("## User stories: %s has no requirement" % us)
        if self.name in ("prd", "change-request") and {"## Requirements", "## Acceptance criteria"} <= have:
            for r in self.link("## Acceptance criteria", "Requirement", "R", "## Requirements"):
                self.fail("## Requirements: %s has no acceptance criterion" % r)

    def check_open_items(self):       # contract#ids-and-open-items
        heading = next((h for h in ("### Open items", "## Open items") if h in self.spec["tables"]), None)
        t = self.tables.get(heading)
        if t is None:
            return
        cited = {oi for i, l in enumerate(self.d.lines) if not t.start <= i < t.end
                 for oi in re.findall(r"\[(OI\d+)\]", l)}
        for oi in sorted(cited - set(t.column("ID"))):
            self.fail("[%s] is in the text but has no row in %s" % (oi, heading))
        for n, r, _ in t.rows:
            if r.get("Status") != "open":
                continue
            if r.get("Kind") != "finding" and self.name != "run-state" and r["ID"] not in cited:
                self.fail("%s: open %s is not marked [%s] in the text" % (heading, r["ID"], r["ID"]), n)
            exempt = (r.get("Kind") == "default" or (self.name == "prd" and re.match(r"(money|rung):", r.get("Item", "")))
                      or (self.name == "change-request" and r.get("Kind") == "finding" and r.get("For") == "OS owner"
                          and re.match(r"os-parameter:", r.get("Item", ""))))
            if exempt:
                continue
            if self.final and self.name == "prd" and r.get("Kind") in ("guess", "question") and r.get("For") == "owner":
                self.fail("--final: %s is an open %s for the owner (Gate 2 entry rule)" % (r["ID"], r["Kind"]), n)
            if self.final and self.name == "change-request":
                self.fail("--final: %s is open; at sign-off a change request holds only defaults and os-parameter sign-offs (small-path sign-off rule)" % r["ID"], n)

    def check_enums(self):
        for heading, rules in ENUMS.items():
            for n, r, _ in self.rows(heading):
                for col, allowed in rules:
                    if col in r and r[col] not in allowed:
                        self.fail("%s: %s %s '%s' not in: %s" % (heading, r.get("ID") or unquote(list(r.values())[0]),
                                                                col, r[col], ", ".join(allowed)), n)
                if r.get("Decide before build") == "yes" and r.get("Decide by") in EMPTY:
                    self.fail("%s: %s decides before build but names no one in Decide by" % (heading, r["ID"]), n)

    def check_rules(self):            # contract#findings: the Rule column; standards/severity.md
        rx, want = {"validation": (RULE_ID, "a rule ID (K1-K4, H1-H7, M, L)"),
                    "review": (CONCEPT_RULE, "a concept rule code (concept-H strategy)"),
                    "dimension": (CONCEPT_RULE, "a concept rule code (concept-H strategy)"),
                    "os-review": (OS_RULE, "an OS rule code (os-money, os-rule-asserted)")}.get(self.name, (None, ""))
        for n, r, _ in self.rows("## Findings") if rx else []:
            m = rx.fullmatch(unquote(r.get("Rule", "")))
            if not m:
                self.fail("## Findings: %s Rule '%s' is not %s, then optional ' borderline'"
                          % (r.get("ID"), r.get("Rule"), want), n)
            elif self.name != "os-review" and r.get("Severity") in SEVERITIES and RULE_LEVEL[m.group(1)[0]] != r["Severity"]:
                self.fail("## Findings: %s Rule %s sets %s, but Severity is %s" % (
                    r.get("ID"), unquote(r["Rule"]).replace(" borderline", ""), RULE_LEVEL[m.group(1)[0]],
                    r["Severity"]), n)

    def check_os_impact(self):        # standards/os-routing.md#impact-test
        rows = {r.get("Side"): (n, r) for n, r, _ in self.rows("## OS impact")}
        for side in ("csp", "customer"):
            if side not in rows:
                self.fail("## OS impact: want one row for side '%s'" % side)
        for side, (n, r) in rows.items():
            if not re.search(r"\bCF\d+\b", r.get("Code fact", "")):
                self.fail("## OS impact: %s row names no CF ID" % side, n)
        hit = {s for s, (_, r) in rows.items() if r.get("In scope") in ("yes", "unsure")}
        unsure = any(r.get("In scope") == "unsure" for _, r in rows.values())
        side = self.first("**Side:**")
        want = "both" if unsure or hit >= {"csp", "customer"} else next(iter(hit)) if hit else None
        if side not in ("csp", "customer", "both"):
            self.fail("**Side:** '%s' is not one of: csp, customer, both" % side)
        elif want and side != "both" and side != want:
            self.fail("**Side:** is '%s', but ## OS impact puts %s in scope; want %s" % (
                side, " and ".join(sorted(hit)), want if want == "both" else want + " or both"))

    def check_dimension(self):        # standards/strategy-check.md, dimension.md ```strategy
        dims = self.extra_spec.get("lists", {}).get("concept-review", [])
        if dims and self.dim not in dims:
            self.fail("**Dimension:** '%s' is not a concept dimension: %s" % (self.dim, ", ".join(dims)))
        if not self.value("**Reviewed:**").startswith("concept-v"):
            self.fail("**Reviewed:** must be a concept (concept-vN.md); dimensions run at concept stage only")
        heading = "## Strategy rows"
        if self.dim != "strategy" or heading not in self.tables:
            return
        codes = [re.match(r"[A-Z]+\d+\b", unquote(r["Item"])) for _, r, _ in self.rows(heading)]
        for (n, _, _), m in zip(self.rows(heading), codes):
            if not m:
                self.fail("%s: Item must start with an item code (T3, MT5)" % heading, n)
        for code in [c for c in self.spec["strategy"] if c not in {m.group(0) for m in codes if m}]:
            self.fail("%s: item %s missing" % (heading, code))
        sev = [r.get("Severity") for _, r, _ in self.rows("## Findings")]
        breaks = [m.group(0) for (_, r, _), m in zip(self.rows(heading), codes) if m and "breaks" in r.values()]
        if breaks and not {"Critical", "High"} & set(sev):
            self.fail("%s: a 'breaks' row needs a High or Critical finding in ## Findings" % heading)

    def check_list(self, label, table, col, what):
        key, lists = self.value(label), self.spec["lists"]
        if key not in lists:
            self.fail("%s '%s' is not one of: %s" % (label, key, ", ".join(lists)))
        got = {unquote(r[col]): (n, r) for n, r, _ in self.rows(table)}
        for item in lists.get(key, []) if table in self.tables else []:
            if item not in got:
                self.fail("%s: %s '%s' missing for %s" % (table, what, item, key))
        return got, lists.get(key)

    def check_verdict(self, key):
        """Verdict in the list for `key`; Blocking open matches the findings; zero-blocking verdicts."""
        verdict, allowed = self.first("**Verdict:**"), self.spec["verdicts"].get(key, [])
        if allowed and verdict not in allowed:
            self.fail("**Verdict:** '%s' is not one of: %s" % (verdict, ", ".join(allowed)))
        if "## Findings" in self.tables:
            statuses = ("open", "disputed") if self.name == "validation" else ("open",)   # contract#findings
            count, stated = len(blocking_ids(self.tables["## Findings"], statuses)), self.value("**Blocking open:**")
            if stated != str(count):
                self.fail("**Blocking open:** is '%s', but %d Critical or High findings are %s" % (
                    stated, count, " or ".join(statuses)))
            if verdict in ZERO_BLOCKING_VERDICTS and count:
                self.fail("**Verdict:** %s needs zero blocking findings; %d are open" % (verdict, count))
        return verdict

    def check_review(self):
        mode = self.value("**Mode:**")
        got, want = self.check_list("**Mode:**", "## Dimensions", "Dimension", "dimension")
        for dim, (n, r) in sorted(got.items()) if want else []:
            if dim not in want:
                self.fail("## Dimensions: '%s' is not a %s dimension" % (dim, mode), n)
            elif not unquote(r["File"]).startswith("dim-%s-" % dim):
                self.fail("## Dimensions: %s File must be named dim-%s-..." % (dim, dim), n)
        if not self.value("**Reviewed:**").startswith("concept-v"):
            self.fail("**Reviewed:** must be a concept (concept-vN.md); the review runs at concept stage only")
        self.check_verdict(mode)

    def check_os_review(self):
        stage = self.value("**Stage:**")
        self.check_list("**Stage:**", "## Checks run", "Check", "check")
        side, want_side = self.first("**Side:**"), OS_SIDE.get(self.writer)
        if side not in ("csp", "customer"):
            self.fail("**Side:** '%s' must be one side: csp or customer" % side)
        elif want_side and side != want_side:
            self.fail("**Side:** is '%s', but %s writes side %s" % (side, self.writer, want_side))
        m = re.fullmatch(r"os-review-([a-z]+)-(.+)\.md", self.filename)
        if m and re.search(r"-v\d+$", m.group(2)) and not self.direct:
            if m.group(1) != side:
                self.fail("file name side '%s' differs from **Side:** '%s'" % (m.group(1), side))
            if self.value("**Reviewed:**") != m.group(2) + ".md":
                self.fail("file name names %s, but **Reviewed:** is '%s'" % (m.group(2), self.value("**Reviewed:**")))
        doc = OS_STAGE_DOC.get(stage)
        if doc and not self.direct and not re.fullmatch(r"%s-v\d+\.md" % doc, self.value("**Reviewed:**")):
            self.fail("**Reviewed:** at stage %s must be %s-vN.md" % (stage, doc))
        parts = self.tables.get("## Part verdicts")
        if parts is not None and not parts.rows:
            return self.fail("## Part verdicts: needs at least one row")
        if stage == "options":
            rungs = [re.match(r"O[0-3]\b", unquote(p)) for p in parts.column("Part")] if parts else []
            for (n, r, _), rung in zip(parts.rows if parts else [], rungs):
                if not rung:
                    self.fail("## Part verdicts: at stage options each Part starts with its rung O0-O3", n)
            names = [r.group(0) for r in rungs if r]
            for dup in sorted({x for x in names if names.count(x) > 1}):
                self.fail("## Part verdicts: rung %s has more than one row" % dup)
        found = [v for v in (parts.column("Verdict") if parts else []) if v in VERDICTS]
        worst = max(found, key=VERDICTS.index) if found else None
        if worst and self.value("**Verdict:**") != worst:
            self.fail("**Verdict:** is '%s', want the most severe part verdict '%s'" % (self.value("**Verdict:**"), worst))

    def check_validation(self):       # formats/validation.md
        task, run = self.first("**Task:**"), self.first("**Run:**")
        reviewed = self.value("**Reviewed:**")
        if task not in ("prd", "change"):
            return self.fail("**Task:** '%s' is not one of: prd, change" % task)
        doc = "prd" if task == "prd" else "change-request"
        if not re.fullmatch(r"%s-v\d+\.md" % doc, reviewed):
            self.fail("**Reviewed:** for task %s must be %s-vN.md" % (task, doc))
        if self.d.title() != "# Validation: %s" % stem(reviewed):
            self.fail("first line after the header must be '# Validation: %s'" % stem(reviewed))
        if run not in ("single", "a", "b"):
            self.fail("**Run:** '%s' is not one of: single, a, b" % run)
        m = re.fullmatch(r"validation-.+-v\d+(?:-([ab]))?\.md", self.filename)
        if m and run in ("single", "a", "b") and (m.group(1) or "single") != run:
            self.fail("**Run:** is '%s', but the file name says %s" % (run, m.group(1) or "single"))
        if self.want_run and run != self.want_run:
            self.fail("**Run:** is '%s', but the task gave run %s (--run)" % (run, self.want_run))
        size = self.value("**Size checked:**")
        if not (SIZE.fullmatch(size) or (task == "change" and size == "not applicable")):
            self.fail("**Size checked:** '%s' must read '<words> words · <n> AC'%s" % (
                size, " or 'not applicable'" if task == "change" else ""))
        checks = self.spec["lists"].get(task, [])
        rows = {unquote(r["Check"]): (n, r) for n, r, _ in self.rows("## Checks run")}
        x0 = rows.get("X0", (0, {}))[1].get("Result", "")
        need = checks if task == "prd" or x0 == "small path holds" else ["X0"]
        for c in need if "## Checks run" in self.tables else []:
            if c not in rows:
                self.fail("## Checks run: check '%s' missing for task %s" % (c, task))
        fids = set(self.tables["## Findings"].column("ID")) if "## Findings" in self.tables else set()
        for c, (n, r) in rows.items():
            res = r.get("Result", "")
            if c not in checks:
                self.fail("## Checks run: '%s' is not a check for task %s" % (c, task), n)
            elif c == "X0":
                if res not in X0_RESULTS:
                    self.fail("## Checks run: X0 Result '%s' not in: %s" % (res, ", ".join(X0_RESULTS)), n)
            elif res not in ("pass", "findings") and not re.fullmatch(r"not applicable: \S.*", res):
                self.fail("## Checks run: %s Result '%s' must be pass, findings or 'not applicable: <proof>'"
                          % (c, res), n)
            elif res == "findings":
                named = re.findall(r"\bF\d+\b", r.get("Findings", ""))
                if not named:
                    self.fail("## Checks run: %s has findings but names no F ID" % c, n)
                for f in named:
                    if f not in fids:
                        self.fail("## Checks run: %s names %s, not in ## Findings" % (c, f), n)
        for n, r, _ in self.rows("## Findings"):
            dim = unquote(r.get("Dimension", ""))
            if dim == "X0" or dim not in checks:
                self.fail("## Findings: %s Dimension '%s' must be a check of task %s other than X0"
                          % (r["ID"], dim, task), n)
            elif rows.get(dim, (0, {}))[1].get("Result") != "findings":
                self.fail("## Findings: %s is under %s, but ## Checks run does not show %s with findings"
                          % (r["ID"], dim, dim), n)
        verdict = self.check_verdict(task)
        if task == "change" and x0:
            want = x0 if x0 in ("full-path", "simpler-option") else None
            if want and verdict != want:
                self.fail("**Verdict:** is '%s', but X0 is %s; want %s" % (verdict, x0, want))
            elif not want and verdict in ("full-path", "simpler-option"):
                self.fail("**Verdict:** %s needs X0 Result %s; X0 is '%s'" % (verdict, verdict, x0))
        for name, table in self.prev:            # ## Earlier findings answers every open earlier finding
            earlier = [(unquote(r.get("Earlier ID", "")), r.get("From", "")) for _, r, _ in self.rows("## Earlier findings")]
            for _, r, _ in table.rows:
                st = r.get("Status")
                if st in ("open", "disputed", "overridden") and not any(e == r.get("ID") and unquote(f) == stem(name)
                                                                         for e, f in earlier):
                    self.fail("## Earlier findings: %s finding %s of %s has no row" % (st, r.get("ID"), name))

    def check_prd(self):
        sec = self.d.section("## Flows")
        if self.rows("## Flows") and not any(self.d.lines[i].strip().startswith("```mermaid") for i in range(*sec)):
            self.fail("## Flows: the Flows table has rows but no ```mermaid block")
        if self.final and not self.value("**Status:**").startswith("Ready for gate 2"):
            self.fail("--final: **Status:** must be 'Ready for gate 2'")
        m = SIZE.fullmatch(self.value("**Size:**"))
        if not m:
            self.fail("**Size:** '%s' must read '<words> words · <n> AC'" % self.value("**Size:**"))
        elif "## Acceptance criteria" in self.tables and int(m.group(2)) != len(self.rows("## Acceptance criteria")):
            self.fail("**Size:** says %s AC, but ## Acceptance criteria has %d rows" % (
                m.group(2), len(self.rows("## Acceptance criteria"))))

    def check_ladder(self, heading, every_rung, chosen=True):   # standards/smallest-change.md#the-ladder
        rungs, have = [], heading in self.tables
        for n, r, _ in self.rows(heading):
            m = re.match(r"O[0-3]\b", unquote(r["Rung"]))
            rungs.append(m and m.group(0))
            if not m:
                self.fail("%s: rung '%s' is not O0-O3" % (heading, r["Rung"]), n)
        for o in ("O0", "O1", "O2", "O3") if every_rung and have else []:
            if rungs.count(o) != 1:
                self.fail("%s: want exactly one row for %s, found %d" % (heading, o, rungs.count(o)))
        for n, r, _ in self.rows("## Options dropped by OS"):
            if not re.match(r"O[0-3]\b", unquote(r["Rung"])):
                self.fail("## Options dropped by OS: rung '%s' is not O0-O3" % r["Rung"], n)
            if not unquote(r["OS review"]).startswith("os-review-"):
                self.fail("## Options dropped by OS: OS review must name an os-review file", n)
        if not chosen:
            return
        m = re.search(r"\bO[0-3]\b", self.value("**Chosen:**"))
        if not m:
            self.fail("**Chosen:** must name a rung O0-O3")
        elif have and m.group(0) not in rungs:
            self.fail("**Chosen:** %s is not a row in %s" % (m.group(0), heading))

    def check_options(self):
        self.check_ladder("## Ladder", every_rung=True, chosen=False)

    def check_concept(self):
        self.check_ladder("## Options considered", every_rung=True)

    def check_change_request(self):
        self.check_ladder("## Options considered", every_rung=False)
        if not re.match(r"(low|medium)\b", self.value("**Risk:**")):
            self.fail("**Risk:** must be low or medium; a high-risk change is never small")
        if "## Small-change bar" in self.tables:
            nums = [int(m.group(0)) for m in (re.match(r"\d+", unquote(b))
                    for b in self.tables["## Small-change bar"].column("Bar")) if m]
            if sorted(nums) != list(range(1, 8)):
                self.fail("## Small-change bar: want one row for each bar item 1-7, found %s"
                          % (", ".join(map(str, nums)) or "none"))

    def check_run_state(self):        # contract#run-state and #next-values
        stage, fits = self.value("Stage:"), STAGE_FOR_NEXT.get(self.next or "")
        if stage not in STAGES:
            self.fail("Stage: '%s' is not one of: %s" % (stage, ", ".join(STAGES)))
        elif fits and stage not in fits:
            self.fail("Stage: '%s' does not fit Next: %s; want %s" % (stage, self.next, " | ".join(fits)))
        latest = self.value("Latest:")
        for label in LATEST if latest else []:
            if not re.search(r"(^|· )%s (v\d+|none)\b" % re.escape(label), latest):
                self.fail("Latest: must name '%s vN' or '%s none'" % (label, label))
        if self.next == "wait" and self.value("Waiting on:").startswith("gate") and stage not in ("gate-1", "gate-2", "sign-off"):
            self.fail("Stage: '%s' does not fit Next: wait with Waiting on: gate; want gate-1 | gate-2 | sign-off" % stage)
        posts = self.value("Linear posts:")
        if posts and posts != "none":
            for entry in re.split(r"[,;] ", posts):
                if not re.fullmatch(r"[a-z0-9-]+ [a-z-]+-v\d+ \d{4}-\d{2}-\d{2}", entry.strip()):
                    self.fail("Linear posts: entry '%s' must read '<kind> <doc>-vN <YYYY-MM-DD>'" % entry.strip())
        asked = self.value("Owner questions asked:")
        if asked and not asked.isdigit():
            self.fail("Owner questions asked: '%s' must be a whole number" % asked)

    def check_reviewed_version(self):   # the header version is the reviewed document's N
        if self.name not in ("review", "validation", "os-review", "dimension") or self.direct or not self.d.header:
            return
        m = re.search(r"-v(\d+)\.md$", self.value("**Reviewed:**"))
        v = self.d.header.get("version", "")
        if m and v.isdigit() and m.group(1) != v:
            self.fail("header: version: is %s, but **Reviewed:** is version %s; want the same N" % (v, m.group(1)))

    def check_review_answers(self):   # contract#findings: every blocking finding of the last reviews answered
        if "## Review answers" not in self.tables:
            return
        answered = [unquote(a) for a in self.tables["## Review answers"].column("Finding")]
        stems = [stem(name) for name, _ in self.prev]

        def answers(row, fid, name):   # IDs repeat across files: a row naming a file answers only that file
            named = [x for x in stems if x in row]
            return re.match(r"%s\b" % re.escape(fid), row) and (not named or stem(name) in named)
        for name, table in self.prev:
            for fid in blocking_ids(table):
                if not any(answers(a, fid, name) for a in answered):
                    self.fail("## Review answers: blocking finding %s of %s has no row" % (fid, name))


def here():
    return os.path.dirname(os.path.abspath(__file__))


def find_formats(arg):
    options = [arg] if arg else [os.path.join(here(), d, "formats") for d in (".", "..")]
    return next((d for d in options if os.path.isdir(d)), options[0])


def reading_lists(arg):
    """agent -> (allow, never), or an error string. Looks in --agents-dir, else ../ (shared layout), else ../agents."""
    dirs = [arg] if arg else [os.path.join(here(), ".."), os.path.join(here(), "..", "agents")]

    def get(agent):
        path = next((os.path.join(d, agent, "AGENTS.md") for d in dirs
                     if os.path.isfile(os.path.join(d, agent, "AGENTS.md"))), None)
        if path is None:
            return "no reading list: %s/AGENTS.md not found in %s; pass --agents-dir" % (agent, " or ".join(dirs))
        lists = load_reading(path)
        return lists if lists else "no ```reading block in %s" % path
    return get


def usage(msg):
    return print("usage error: " + msg, file=sys.stderr) or 2


def main(argv):
    ap = argparse.ArgumentParser(description="Format check for PRD workflow outputs (contract 3.4).")
    for arg in ("doc", "file"):
        ap.add_argument(arg)
    ap.add_argument("--agent", choices=AGENTS, help="whose reading list checks ## Files read (default: header)")
    ap.add_argument("--run", choices=("a", "b", "single"), help="validation: the run letter the task gave")
    ap.add_argument("--final", action="store_true", help="gate entry rules (prd: Gate 2; change request: sign-off)")
    ap.add_argument("--direct", action="store_true", help="os-review a person asked for outside a run")
    ap.add_argument("--prev", "--prev-review", dest="prev", action="append", default=[],
                    help="an earlier review, validation or OS review of the previous version; once per file")
    ap.add_argument("--formats", help="formats folder")
    ap.add_argument("--agents-dir", help="folder holding <agent>/AGENTS.md")
    a = ap.parse_args(argv)           # exits 2 on a usage error
    fdir = find_formats(a.formats)
    fmt = os.path.join(fdir, a.doc + ".md")
    if a.doc == "README" or not os.path.isfile(fmt):
        return usage("no format for doc '%s' in %s" % (a.doc, fdir))
    for path in [a.file] + a.prev:
        if not os.path.isfile(path):
            return usage("cannot read %s" % path)
    if a.prev and a.doc not in PREV_DOCS:
        return usage("--prev applies only to %s" % ", ".join(sorted(PREV_DOCS)))
    if a.direct and a.doc != "os-review":
        return usage("--direct applies only to os-review")
    if a.run and a.doc != "validation":
        return usage("--run applies only to validation")
    if len(set(map(os.path.abspath, a.prev))) != len(a.prev):
        return usage("--prev names the same file twice; pass each file once")
    prev = []
    for path in a.prev:
        pdoc = Doc(read(path))
        kind = (pdoc.header or {}).get("doc", "")
        if kind not in ("review", "validation", "os-review"):
            return usage("--prev takes an earlier review, validation or OS review, not '%s' (%s); never the "
                         "previous document" % (kind or "no header", path))
        sec = pdoc.section("## Findings")
        table = pdoc.table(*sec) if sec else None
        if table is None or "Severity" not in table.cols:
            return usage("no ## Findings table in %s" % path)
        prev.append((os.path.basename(path), table))
    review = os.path.join(fdir, "review.md")
    extra = load_format(review) if a.doc == "dimension" and os.path.isfile(review) else None
    checker = Checker(a.doc, read(a.file), load_format(fmt), reading_lists(a.agents_dir), a.agent, a.final, prev,
                      a.file, extra, a.direct)
    checker.want_run = a.run
    fails = checker.run()
    print("\n".join(fails + ["FAIL" if fails else "OK"]))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
