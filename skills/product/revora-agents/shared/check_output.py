#!/usr/bin/env python3
"""Format check for PRD workflow v4 outputs (contract sections 6, 7, 8, 15, 16). Shape only.

Usage: check_output.py <doc> <file> [--agent guide|reviewer|os-review] [--final]
                       [--prev-review <file> ...] [--formats DIR]
Formats: --formats, else formats/ next to this script, else ../formats/.
Exit 0 pass (prints OK), 1 fail (one problem per line, then FAIL), 2 usage. Stdlib only.
"""
import argparse
import os
import re
import sys

HEADER_KEYS = ["doc", "idea", "version", "agent", "date", "inputs"]
AGENTS = ["guide", "reviewer", "os-review"]
NEXT_VALUES = {"review:change", "review:concept", "review:prd", "guide:reviewed", "wait", "guide:specify",
               "guide:revise", "guide:switch-full", "approved", "approved-small", "closed", "none"}
BLOCKED = re.compile(r"blocked: \S.*")
VERDICTS = ["PASS", "PASS WITH CONDITIONS", "CANNOT DETERMINE", "NEEDS AMENDMENT", "CONFLICT"]
OI_RULES = (("Kind", ["guess", "question", "finding"]),
            ("For", ["owner", "gate-1", "gate-2", "code owner", "engineering", "design", "OS owner"]),
            ("Status", ["open", "confirmed", "corrected", "answered", "accepted as open"]))
ENUMS = {  # table heading -> allowed values per column (contract 7, 8, 12, 13; os-review.md)
    "## Findings": (("Severity", ["Critical", "High", "Medium", "Low"]),
                    ("Who answers", ["guide", "owner", "engineering", "OS owner", "gate"]),
                    ("Status", ["open", "closed", "disputed", "overridden"])),
    "## Acceptance criteria": (("Kind", ["normal", "rule held", "rule broken", "at limit", "past limit", "failure",
                                         "branch"]),),
    "## Engineering questions": (("Decide before build", ["yes", "no"]),),
    "## Part verdicts": (("Verdict", VERDICTS),),
    "## Strategy rows": (("Holds / breaks / not relevant", ["holds", "breaks", "not relevant"]),),
    "## Open items": OI_RULES, "### Open items": OI_RULES}
ZERO_BLOCKING_VERDICTS = ["go", "small-ok", "ready"]
STEPS_RUN, FILES_READ = "## Steps run", "## Files read"
EMPTY = {"", "—", "–", "-"}
NO_HEADER = {"run-state"}         # contract 5: no header, Steps run or Files read
ANSWERING_DOCS = {"concept", "change-request", "prd"}   # take --prev-review
STAGES = ["chat", "change-review", "sign-off", "concept-review", "gate-1", "prd", "prd-review", "gate-2",
          "approved", "closed"]
STAGE_FOR_NEXT = {  # contract 3 and 5: the run-state Stage each Next fits (wait, none, blocked fit any)
    "review:change": ["change-review"], "review:concept": ["concept-review"], "review:prd": ["prd-review"],
    "guide:specify": ["gate-1", "prd"], "guide:revise": STAGES[:-2], "guide:switch-full": STAGES[:-2],
    "approved": ["approved"], "approved-small": ["approved"], "closed": ["closed"]}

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
            if cur is not None: blocks.append(cur)
            cur = (s[3:].strip(), []) if cur is None else None
        elif cur is not None and s: cur[1].append(s)
    return blocks

def table_spec(s):
    head, cols = s.split("=>", 1)
    return head.strip(), split_row(cols)

def load_format(path):
    spec = {"headings": [], "tables": {}, "fields": [], "steps": [], "lists": {}, "verdicts": {},
            "dim_tables": {}, "strategy": [], "hard": []}
    for info, lines in fenced_blocks(read(path)):
        key = None
        for s in lines:
            if info == "format" and re.fullmatch(r"[a-z]+:", s): key = s[:-1]
            elif info == "format" and key == "tables": spec["tables"].update([table_spec(s)])
            elif info == "format" and key and s.startswith("- "): spec.setdefault(key, []).append(s[2:].strip())
            elif info in ("dimensions", "stages", "verdicts", "dimension-tables"):  # review, os-review, dimension
                k, v = (x.strip() for x in s.split(":", 1))
                if info == "dimension-tables": spec["dim_tables"][k] = table_spec(v)
                else: spec["verdicts" if info == "verdicts" else "lists"][k] = [x.strip() for x in v.split(",")]
            elif info == "strategy":                        # dimension.md
                spec["strategy"].append(s.split()[0])
                spec["hard"] += [s.split()[0]] if "(hard limit)" in s else []
    return spec

def load_context(path):
    return [tuple(x.strip() for x in s.split(":", 1)) for info, lines in fenced_blocks(read(path))
            if info == "context" for s in lines if ":" in s]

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
        if i is None: return None
        j = next((k for k in range(i, end) if not is_row[k]), end)
        cols, body = split_row(self.lines[i]), list(range(i + 1, j))
        if body and all(re.fullmatch(r":?-+:?", c) for c in split_row(self.lines[body[0]])): body = body[1:]
        cells = [(k + 1, split_row(self.lines[k])) for k in body]
        return Table(cols, [(n, dict(zip(cols, c)), len(c)) for n, c in cells], i, j)
    def field(self, label):
        for i, l in enumerate(self.lines):
            s = re.sub(r"^[-*] ", "", l.strip())
            if not self.fence[i] and i > self.header_end and s.startswith(label): return s[len(label):].strip()
        return None

def blocking_ids(table):
    return [r["ID"] for _, r, _ in (table.rows if table else [])
            if r.get("Severity") in ("Critical", "High") and r.get("Status") == "open"]

class Checker:
    def __init__(self, name, text, spec, context, agent=None, final=False, prev=None):
        self.name, self.spec, self.context, self.agent, self.final = name, spec, context, agent, final
        self.d, self.prev, self.fails, self.tables, self.fields = Doc(text), prev or [], [], {}, {}
        self.dim = unquote(self.d.field("**Dimension:**") or "") if name == "dimension" else ""
        self.extra = spec["dim_tables"].get(self.dim)       # (heading, cols) of a dimension's own table
    def fail(self, msg, line=None):
        self.fails.append(("line %d: " % line if line else "") + msg)
    def rows(self, heading):
        return self.tables[heading].rows if heading in self.tables else []
    def value(self, label):
        return self.fields.get(label) or ""
    def run(self):
        full = self.name not in NO_HEADER
        if full: self.check_header()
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
        getattr(self, "check_" + self.name.replace("-", "_"), lambda: None)()
        if self.prev: self.check_review_answers()
        return self.fails
    def check_header(self):           # contract 6
        h = self.d.header
        if h is None: return self.fail("header block missing: open and close it with '---' lines")
        rules = {"doc": (re.escape(self.name), "'%s'" % self.name), "version": (r"\d+", "a number"),
                 "agent": ("(%s)( .*)?" % "|".join(AGENTS), " | ".join(AGENTS)), "date": (r"\d{4}-\d{2}-\d{2}", "YYYY-MM-DD")}
        for k in HEADER_KEYS:
            rx, want = rules.get(k, (".+", ""))
            if not h.get(k): self.fail("header: '%s:' missing or empty" % k)
            elif not re.fullmatch(rx, h[k]): self.fail("header: %s: is '%s', want %s" % (k, h[k], want))
    def check_headings(self):
        expected = list(self.spec["headings"])
        if self.extra:                # a dimension's own table goes after ## Findings
            expected.insert(expected.index("## Findings") + 1, self.extra[0])
        if self.name not in NO_HEADER: expected += [STEPS_RUN, FILES_READ]
        found = [(i, t) for i, lv, t in self.d.heads if lv in (2, 3)]
        texts, last = [t for _, t in found], -1
        for e in expected:
            if e not in texts:
                self.fail("heading missing: %s" % e)
                continue
            pos = texts.index(e)
            if texts.count(e) > 1: self.fail("heading appears more than once: %s" % e)
            if pos < last: self.fail("heading out of order: %s" % e, found[pos][0] + 1)
            last = max(last, pos)
        for i, lv, t in self.d.heads:
            if lv == 2 and t not in expected: self.fail("heading not in the format: %s" % t, i + 1)
    def get_table(self, heading, cols):
        sec = self.d.section(heading)
        if sec is None: return None               # the heading check reported it
        t = self.d.table(*sec)
        if t is None and any(self.d.lines[i].startswith("None") for i in range(*sec)):
            return None               # format prose allows `None.` / `None needed: <reason>`
        if t is None or t.cols != cols:
            got = " (found | %s |)" % " | ".join(t.cols) if t else ""
            return self.fail("%s: want a table | %s |%s" % (heading, " | ".join(cols), got), sec[0])
        seen = set()
        for n, row, width in t.rows:
            cells = list(row.values())
            if width != len(cols): self.fail("%s: row has %d cells, want %d" % (heading, width, len(cols)), n)
            elif all(c in EMPTY for c in cells):
                self.fail("%s: row of only '—'; an empty table is the header row only" % heading, n)
            elif "" in cells: self.fail("%s: empty cell in column '%s'" % (heading, cols[cells.index("")]), n)
            if cols[0] == "ID" and row["ID"] in seen: self.fail("%s: duplicate ID %s" % (heading, row["ID"]), n)
            seen.add(row.get("ID"))
        self.tables[heading] = t
        return t
    def check_fields(self):
        for label in self.spec["fields"]:
            v = self.fields[label] = self.d.field(label)
            if v is None or (self.name == "run-state" and not v):
                self.fail("field %s: %s" % ("missing" if v is None else "empty", label))
    def check_steps(self):            # contract 6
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
    def check_files_read(self):       # contract 6 and 15
        sec = self.d.section(FILES_READ)
        if sec is None: return
        paths, t = [], self.d.table(*sec)
        if t is not None and t.cols != ["Path"]:
            self.fail("%s: table must have one column | Path |" % FILES_READ, t.start + 1)
        elif t is not None: paths += [(n, r["Path"]) for n, r, _ in t.rows]
        paths += [(i + 1, re.sub(r"^\s*[-*] ", "", self.d.lines[i])) for i in range(*sec)
                  if re.match(r"\s*[-*] \S", self.d.lines[i]) and not self.d.fence[i]]
        if self.name in ("dimension", "review"):    # context-files.md: per dimension; review: all only
            who = "reviewer-" + self.dim if self.name == "dimension" else "all"
        else:
            who = self.agent or ((self.d.header or {}).get("agent") or "?").split()[0]
            if who not in AGENTS: return self.fail("%s: cannot tell the agent; pass --agent" % FILES_READ)
        allow = [glob_re(p) for k, p in self.context if k in ("all", who)]
        never = [glob_re(p) for k, p in self.context if k == "never"]
        for n, raw in paths:
            p = unquote(raw)
            p = p[len("wiom-tech/"):] if p.startswith("wiom-tech/") and ":" in p else p
            p = p.split(":", 1)[1] if p.startswith("wiom-builder-documents:") else p
            if ".." in re.split(r"[/:]", p): self.fail("%s: path climbs out with '..': %s" % (FILES_READ, p), n)
            elif any(rx.fullmatch(p) for rx in never):
                self.fail("%s: path is on the never list: %s" % (FILES_READ, p), n)
            elif not any(rx.fullmatch(p) for rx in allow):
                self.fail("%s: path not allowed for %s in context-files.md: %s" % (FILES_READ, who, p), n)
    def check_next(self):             # contract 3: run-state routes for the Guide, the review for the Reviewer
        lines, fence = self.d.lines, self.d.fence
        nexts = [i for i, l in enumerate(lines) if not fence[i] and l.strip().startswith("Next:")]
        last = max((i for i, l in enumerate(lines) if l.strip()), default=-1)
        m = re.fullmatch(r"Next: (.+)", lines[last].strip()) if last >= 0 else None
        v = self.next = m and m.group(1).strip()
        if len(nexts) > 1: self.fail("more than one Next: line")
        if self.name == "os-review":
            for i in [i for i in nexts if i != last or not BLOCKED.fullmatch(v or "")]:
                self.fail("os-review writes no Next: line except a last 'Next: blocked: <reason>'", i + 1)
            return
        want = {"run-state": NEXT_VALUES, "review": {"guide:reviewed"}}.get(self.name, {"none"})
        if not m: self.fail("last non-empty line must be 'Next: <value>'")
        elif not (BLOCKED.fullmatch(v) or v in want):
            self.fail("Next: '%s' is not allowed; want %s or blocked: <reason>" % (v, "a contract section 3 value"
                      if self.name == "run-state" else " | ".join(want)), last + 1)
    def link(self, child, col, prefix, parent):
        """Each row of `child` names >= 1 ID of `parent` in `col`; returns the parent IDs never named."""
        ids, used = set(self.tables[parent].column("ID")), set()
        for n, r, _ in self.rows(child):
            refs = re.findall(r"\b(%s\d+)\b" % prefix, r.get(col, ""))
            if not refs: self.fail("%s: %s names no %s ID" % (child, r.get("ID"), prefix), n)
            for ref in refs:
                if ref not in ids: self.fail("%s: %s names %s, not in %s" % (child, r.get("ID"), ref, parent), n)
            used.update(refs)
        return sorted(ids - used)
    def check_links(self):            # contract 7 and 13: whole-token ID links
        have = self.tables.keys()
        if self.name == "prd" and {"## User stories", "## Requirements"} <= have:
            for us in self.link("## Requirements", "User story", "US", "## User stories"):
                self.fail("## User stories: %s has no requirement" % us)
        if self.name in ("prd", "change-request") and {"## Requirements", "## Acceptance criteria"} <= have:
            for r in self.link("## Acceptance criteria", "Requirement", "R", "## Requirements"):
                self.fail("## Requirements: %s has no acceptance criterion" % r)
    def check_open_items(self):       # contract 7
        heading = next((h for h in ("### Open items", "## Open items") if h in self.spec["tables"]), None)
        t = self.tables.get(heading)
        if t is None: return
        cited = {oi for i, l in enumerate(self.d.lines) if not t.start <= i < t.end
                 for oi in re.findall(r"\[(OI\d+)\]", l)}
        for oi in sorted(cited - set(t.column("ID"))):
            self.fail("[%s] is in the text but has no row in %s" % (oi, heading))
        for n, r, _ in t.rows:
            if r.get("Status") != "open": continue
            if r.get("Kind") != "finding" and self.name != "run-state" and r["ID"] not in cited:
                self.fail("%s: open %s is not marked [%s] in the text" % (heading, r["ID"], r["ID"]), n)
            if self.final and self.name == "prd" and r.get("Kind") in ("guess", "question") and r.get("For") == "owner":
                self.fail("--final: %s is an open %s for the owner (Gate 2 entry rule)" % (r["ID"], r["Kind"]), n)
            if self.final and self.name == "change-request":
                self.fail("--final: %s is open; a change request has no open item at sign-off" % r["ID"], n)
    def check_enums(self):
        for heading, rules in ENUMS.items():
            for n, r, _ in self.rows(heading):
                for col, allowed in rules:
                    if col in r and r[col] not in allowed:
                        self.fail("%s: %s %s '%s' not in: %s" % (heading, r.get("ID") or unquote(list(r.values())[0]),
                                                                col, r[col], ", ".join(allowed)), n)
                if r.get("Decide before build") == "yes" and r.get("Decide by") in EMPTY:
                    self.fail("%s: %s decides before build but names no one in Decide by" % (heading, r["ID"]), n)
    def check_dimension(self):        # contract 12, dimension.md ```strategy
        heading = "## Strategy rows"
        if self.dim != "strategy" or heading not in self.tables: return
        codes = [re.match(r"[A-Z]+\d+\b", unquote(r["Item"])) for _, r, _ in self.rows(heading)]
        for (n, _, _), m in zip(self.rows(heading), codes):
            if not m: self.fail("%s: Item must start with an item code (T3, MT5)" % heading, n)
        for code in [c for c in self.spec["strategy"] if c not in {m.group(0) for m in codes if m}]:
            self.fail("%s: item %s missing" % (heading, code))
        sev = [r.get("Severity") for _, r, _ in self.rows("## Findings")]
        breaks = [m.group(0) for (_, r, _), m in zip(self.rows(heading), codes) if m and "breaks" in r.values()]
        if breaks and not {"Critical", "High"} & set(sev):
            self.fail("%s: a 'breaks' row needs a High finding in ## Findings" % heading)
        if set(breaks) & set(self.spec["hard"]) and "Critical" not in sev:
            self.fail("%s: a 'breaks' on hard limit %s needs a Critical finding" % (heading, ", ".join(
                sorted(set(breaks) & set(self.spec["hard"])))))
    def check_list(self, label, table, col, what):
        key, lists = self.value(label), self.spec["lists"]
        if key not in lists: self.fail("%s '%s' is not one of: %s" % (label, key, ", ".join(lists)))
        got = {unquote(r[col]): (n, r) for n, r, _ in self.rows(table)}
        for item in lists.get(key, []) if table in self.tables else []:
            if item not in got: self.fail("%s: %s '%s' missing for %s" % (table, what, item, key))
        return got, lists.get(key)
    def check_review(self):
        mode = self.value("**Mode:**")
        got, want = self.check_list("**Mode:**", "## Dimensions", "Dimension", "dimension")
        for dim, (n, r) in sorted(got.items()) if want else []:
            if dim not in want: self.fail("## Dimensions: '%s' is not a %s dimension" % (dim, mode), n)
            elif not unquote(r["File"]).startswith("dim-%s-" % dim):
                self.fail("## Dimensions: %s File must be named dim-%s-..." % (dim, dim), n)
        verdict, allowed = (self.value("**Verdict:**").split() or [""])[0], self.spec["verdicts"].get(mode, [])
        if verdict not in allowed: self.fail("**Verdict:** '%s' is not one of: %s" % (verdict, ", ".join(allowed)))
        if "## Findings" in self.tables:
            count, stated = len(blocking_ids(self.tables["## Findings"])), self.value("**Blocking open:**")
            if stated != str(count):
                self.fail("**Blocking open:** is '%s', but %d Critical or High findings are open" % (stated, count))
            if verdict in ZERO_BLOCKING_VERDICTS and count:
                self.fail("**Verdict:** %s needs zero blocking findings; %d are open" % (verdict, count))
    def check_os_review(self):
        self.check_list("**Stage:**", "## Checks run", "Check", "check")
        parts = self.tables.get("## Part verdicts")
        if parts is not None and not parts.rows: return self.fail("## Part verdicts: needs at least one row")
        found = [v for v in (parts.column("Verdict") if parts else []) if v in VERDICTS]
        worst = max(found, key=VERDICTS.index) if found else None
        if worst and self.value("**Verdict:**") != worst:
            self.fail("**Verdict:** is '%s', want the most severe part verdict '%s'" % (self.value("**Verdict:**"), worst))
    def check_prd(self):
        sec = self.d.section("## Flows")
        if self.rows("## Flows") and not any(self.d.lines[i].strip().startswith("```mermaid") for i in range(*sec)):
            self.fail("## Flows: the Flows table has rows but no ```mermaid block")
        if self.final and not self.value("**Status:**").startswith("Ready for gate 2"):
            self.fail("--final: **Status:** must be 'Ready for gate 2'")
    def check_ladder(self, every_rung):   # contract 9
        rungs, have = [], "## Options considered" in self.tables
        for n, r, _ in self.rows("## Options considered"):
            m = re.match(r"O[0-3]\b", unquote(r["Rung"]))
            rungs.append(m and m.group(0))
            if not m: self.fail("## Options considered: rung '%s' is not O0-O3" % r["Rung"], n)
        for o in ("O0", "O1", "O2", "O3") if every_rung and have else []:
            if rungs.count(o) != 1:
                self.fail("## Options considered: want exactly one row for %s, found %d" % (o, rungs.count(o)))
        m = re.search(r"\bO[0-3]\b", self.value("**Chosen:**"))
        if not m: self.fail("**Chosen:** must name a rung O0-O3")
        elif have and m.group(0) not in rungs:
            self.fail("**Chosen:** %s is not a row in ## Options considered" % m.group(0))
    def check_concept(self): self.check_ladder(every_rung=True)
    def check_change_request(self):
        self.check_ladder(every_rung=False)
        if not re.match(r"(low|medium)\b", self.value("**Risk:**")):
            self.fail("**Risk:** must be low or medium; a high-risk change is never small")
        if "## Small-change bar" in self.tables:
            nums = [int(m.group(0)) for m in (re.match(r"\d+", unquote(b))
                    for b in self.tables["## Small-change bar"].column("Bar")) if m]
            if sorted(nums) != list(range(1, 8)):
                self.fail("## Small-change bar: want one row for each bar item 1-7, found %s"
                          % (", ".join(map(str, nums)) or "none"))
    def check_run_state(self):        # contract 3 and 5
        stage, fits = self.value("Stage:"), STAGE_FOR_NEXT.get(self.next or "")
        if stage not in STAGES: self.fail("Stage: '%s' is not one of: %s" % (stage, ", ".join(STAGES)))
        elif fits and stage not in fits:
            self.fail("Stage: '%s' does not fit Next: %s; want %s" % (stage, self.next, " | ".join(fits)))
    def check_review_answers(self):   # contract 8: every blocking finding of the last reviews answered
        if "## Review answers" not in self.tables: return
        answered = [unquote(a) for a in self.tables["## Review answers"].column("Finding")]
        for name, table in self.prev:
            for fid in blocking_ids(table):
                if not any(re.match(r"%s\b" % re.escape(fid), a) for a in answered):
                    self.fail("## Review answers: blocking finding %s of %s has no row" % (fid, name))

def find_formats(arg):
    options = [arg] if arg else [os.path.join(os.path.dirname(os.path.abspath(__file__)), d, "formats")
                                 for d in (".", "..")]
    return next((d for d in options if os.path.isdir(d)), options[0])

def usage(msg):
    return print("usage error: " + msg, file=sys.stderr) or 2

def main(argv):
    ap = argparse.ArgumentParser(description="Format check for PRD workflow v4 outputs.")
    for arg in ("doc", "file"): ap.add_argument(arg)
    ap.add_argument("--agent", choices=AGENTS)
    ap.add_argument("--final", action="store_true", help="gate entry rules (prd: Gate 2; change request: sign-off)")
    ap.add_argument("--prev-review", action="append", default=[],
                    help="a previous review of this document (Reviewer review, OS review); repeatable")
    ap.add_argument("--formats", help="formats folder")
    a = ap.parse_args(argv)           # exits 2 on a usage error
    fdir = find_formats(a.formats)
    fmt, ctx = os.path.join(fdir, a.doc + ".md"), os.path.join(fdir, "context-files.md")
    if a.doc in ("README", "context-files") or not os.path.isfile(fmt):
        return usage("no format for doc '%s' in %s" % (a.doc, fdir))
    for path in [ctx, a.file] + a.prev_review:
        if not os.path.isfile(path): return usage("cannot read %s" % path)
    if a.prev_review and a.doc not in ANSWERING_DOCS:
        return usage("--prev-review applies only to %s" % ", ".join(sorted(ANSWERING_DOCS)))
    prev = []
    for path in a.prev_review:
        pdoc = Doc(read(path))
        sec = pdoc.section("## Findings")
        table = pdoc.table(*sec) if sec else None
        if table is None or "Severity" not in table.cols: return usage("no ## Findings table in %s" % path)
        prev.append((os.path.basename(path), table))
    fails = Checker(a.doc, read(a.file), load_format(fmt), load_context(ctx), a.agent, a.final, prev).run()
    print("\n".join(fails + ["FAIL" if fails else "OK"]))
    return 1 if fails else 0

if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
