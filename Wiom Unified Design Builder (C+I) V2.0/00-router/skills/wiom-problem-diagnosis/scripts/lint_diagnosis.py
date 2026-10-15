#!/usr/bin/env python3
"""Format lint for a Wiom Problem Diagnosis (.md).

Checks structure, completeness, placeholders, evidence links, group consistency,
status honesty, job statement form, and (with --terms) banned or deprecated words.
Judgement checks (logic, causality, solution-in-disguise) are left to the agent.

Usage:
  python lint_diagnosis.py <diagnosis.md> [--terms operational.md system.md] [--json]
Exit code: 0 if no errors, 1 if errors, 2 on bad input.
"""
import argparse
import json
import re
import sys

H2_ORDER = [
    "1. The Issue Itself",
    "2. Who Is Affected",
    "3. Root Cause Exploration",
    "4. Problem Reframing",
    "5. Desired Outcome",
    "Evidence register",
    "Untested beliefs",
    "Open questions",
    "Parked solution ideas",
]
STATUSES = ["Draft", "Not proven", "Proven"]
CITE = re.compile(r"\[((?:[EUQ]\d+)(?:\s*,\s*[EUQ]\d+)*)\]")
OPEN = re.compile(r"\[Q\d+\]")


def is_open(s):
    return bool(OPEN.search(s or ""))


PLACEHOLDER = re.compile(r"<[^>\n]{1,80}>|\bTBD\b|\bTODO\b|\bTBC\b")
FAKE_RIVAL = {"", "none", "n/a", "na", "-", "—", "other", "others", "random", "unknown", "nothing"}
SOLUTION_WORDS = [
    "app", "screen", "button", "notification", "notify", "feature", "wiom", "dashboard",
    "sms", "whatsapp", "ivr", "banner", "bell", "click", "tap", "download", "website",
    "otp", "reminder", "pop-up", "popup", "alert", "portal", "bot", "chatbot", "message",
]
LONG_WORDS = {
    "utilise": "use", "utilize": "use", "utilisation": "use", "leverage": "use",
    "facilitate": "help", "commence": "start", "approximately": "about",
    "numerous": "many", "additional": "more", "subsequently": "later",
    "prior to": "before", "in order to": "to", "endeavour": "try", "ascertain": "find out",
    "demonstrate": "show", "sufficient": "enough", "initiate": "start",
    "terminate": "end", "optimise": "improve", "optimize": "improve",
    "in the event that": "if", "with regard to": "about", "a number of": "some (or the number)",
    "on a daily basis": "daily", "at this point in time": "now", "whilst": "while",
}
VAGUE = ["many", "often", "most", "significant", "significantly", "a lot", "lots of",
         "several", "frequently", "majority", "huge", "massive"]
PASSIVE = re.compile(r"\b(is|are|was|were|be|been|being)\s+(\w+ed|\w+en)\b", re.I)


class Lint:
    def __init__(self):
        self.findings = []

    def add(self, sev, check, where, issue, fix=""):
        self.findings.append({"severity": sev, "check": check, "where": where, "issue": issue, "fix": fix})

    def errors(self, exclude=()):
        return [f for f in self.findings if f["severity"] == "error" and f["check"] not in exclude]


# ---------- parsing helpers ----------

def split_h2(text):
    """Return list of (title, body) for each H2, and the preamble."""
    parts = re.split(r"(?m)^## (.+?)\s*$", text)
    pre = parts[0]
    secs = [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]
    return pre, secs


def split_h3(body):
    parts = re.split(r"(?m)^### (.+?)\s*$", body)
    return parts[0], [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]


def tables(body):
    """Return list of tables; each table = (header list, list of row lists)."""
    out, cur = [], []
    for line in body.splitlines() + [""]:
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cur.append(s)
        else:
            if len(cur) >= 2:
                rows = [[c.strip() for c in r[1:-1].split("|")] for r in cur]
                hdr, data = rows[0], [r for r in rows[2:]]
                out.append((hdr, data))
            cur = []
    return out


def kv_table(tbl):
    return {r[0]: (r[1] if len(r) > 1 else "") for r in tbl[1] if r}


def cites(s):
    ids = []
    for m in CITE.finditer(s or ""):
        ids += [x.strip() for x in m.group(1).split(",")]
    return ids


def has_cite(s):
    return bool(cites(s))


TEMPLATE_TEXT = [
    "If the reframed problem is resolved", "If our root cause is right and the starting issue eases",
    "How we will know the job is done", "Jobs to be done", "shows up most when", "Top quartile of past Wiom performance",
    "Read by someone outside the team", "10x simpler or radically different framing", "Explained to an outsider",
    "Why did that happen?", "More likely, and why", "What would disprove it", "Stopped at level", "completed five levels",
    "beyond our control", "Who Is Affected", "Root Cause Exploration", "Problem Reframing", "Desired Outcome",
    "Job statement", "Desired outcome", "Impact metric", "In their own words", "Our reading",
    "Trend over time", "When and where", "Observable symptoms", "Who exactly", "Share of base",
    "Current value", "What it shows", "Where used", "What would test it", "Raised in", "Evidence register",
    "Untested beliefs", "Open questions", "Parked solution ideas", "Aspirational target", "Industry best",
]


def strip_template(s):
    for t in TEMPLATE_TEXT:
        s = re.sub(re.escape(t), " ", s, flags=re.I)
    s = re.sub(r"(?m)^#+ .*$", " ", s)
    return s


def strip_quotes_code(s):
    s = re.sub(r"`[^`]*`", " ", s)
    s = re.sub(r"\"[^\"]*\"|“[^”]*”", " ", s)
    return s


# ---------- terminology ----------

def load_terms(paths):
    banned, deprecated, text_all = {}, {}, ""
    for p in paths:
        try:
            t = open(p, encoding="utf-8").read()
        except OSError as e:
            print(f"cannot read terms file {p}: {e}", file=sys.stderr)
            sys.exit(2)
        text_all += t + "\n"
        for line in t.splitlines():
            clean = line.replace("**", "")
            for label, bucket in (("Banned", banned), ("Deprecated", deprecated)):
                for m in re.finditer(label + r"(?: as a substitute for \w+)?:\s*([^.|]+)", clean):
                    for item in re.split(r",|\bor\b", m.group(1)):
                        item = re.sub(r"\(.*?\)", "", item).strip().strip("*").strip()
                        if not item or len(item) < 3:
                            continue
                        if re.search(r"\b(when|used|in|as|for|bare|where|this)\b", item):
                            continue  # context-dependent ban; judgement check handles it
                        bucket.setdefault(item.lower(), line.strip()[:120])
        # deprecated tables: first column of "Retired term" / "Retired name" tables
        for hdr, rows in tables(t):
            if hdr and hdr[0].lower().startswith("retired"):
                for r in rows:
                    for item in re.split(r",|·", r[0].replace("**", "")):
                        item = re.sub(r"\(.*?\)", "", item).strip()
                        if item and len(item) >= 3 and not re.search(r"\b(in|for|any|other)\b", item):
                            deprecated.setdefault(item.lower(), "retired-terms table")
    return banned, deprecated, text_all


# ---------- checks ----------

def lint(text, terms=None):
    L = Lint()
    pre, secs = split_h2(text)

    # S1 title
    m = re.search(r"(?m)^# Problem Diagnosis:\s*(.+)$", pre)
    if not m or not m.group(1).strip():
        L.add("error", "S1 title", "top", "Missing '# Problem Diagnosis: <name>' title.", "Add the title line.")

    # S2 header
    hdr_tables = tables(pre)
    header = kv_table(hdr_tables[0]) if hdr_tables else {}
    for f in ["PM", "Date", "Status", "Untested beliefs", "Terminology"]:
        if not header.get(f):
            L.add("error", "S2 header", "header", f"Header field '{f}' missing or empty.", "Fill it.")
    if header.get("Date") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", header["Date"]):
        L.add("error", "S2 header", "header", "Date is not YYYY-MM-DD.", "Fix the date.")
    status = header.get("Status", "")
    if status and status not in STATUSES:
        L.add("error", "S2 header", "header", f"Status '{status}' is not one of {STATUSES}.", "Use one value.")
    if header.get("Terminology") and not re.search(r"v\d", header["Terminology"]):
        L.add("warning", "S2 header", "header", "Terminology cell lacks version numbers.", "Record both versions and the read date.")

    # S3 section order
    titles = [t for t, _ in secs]
    if titles != H2_ORDER:
        missing = [t for t in H2_ORDER if t not in titles]
        extra = [t for t in titles if t not in H2_ORDER]
        msg = []
        if missing:
            msg.append(f"missing: {missing}")
        if extra:
            msg.append(f"not in format: {extra}")
        if not missing and not extra:
            msg.append("sections out of order")
        L.add("error", "S3 structure", "whole file", "; ".join(msg), "Match the output format (Appendix A of the skill) exactly.")
    S = dict(secs)

    # S4 placeholders
    for i, line in enumerate(text.splitlines(), 1):
        if OPEN.search(line):
            continue
        if PLACEHOLDER.search(strip_quotes_code(line)):
            L.add("error", "S4 placeholder", f"line {i}", f"Placeholder left: {line.strip()[:80]}", "Replace with PM content or a [U#].")
        elif re.search(r"(?<!\")\.\.\.(?!\")", strip_quotes_code(line)) and not line.strip().startswith(">"):
            L.add("warning", "S4 placeholder", f"line {i}", "'...' found; check it is not a gap.", "")

    # §1
    s1 = S.get(H2_ORDER[0], "")
    t1 = tables(s1)
    q1 = kv_table(t1[0]) if t1 else {}
    for q in ["Observable symptoms", "When and where", "Trend over time", "If solved", "Goal"]:
        if not q1.get(q):
            L.add("error", "S5 §1", f"§1 {q}", "Missing or empty.", "Get it from the PM.")
    for q in ["Observable symptoms", "Trend over time"]:
        if q1.get(q) and not has_cite(q1[q]):
            L.add("error", "Q1 evidence", f"§1 {q}", "No [E#] or [U#] citation.", "Cite evidence or mark as untested belief.")
    if q1.get("Observable symptoms") and not is_open(q1["Observable symptoms"]) and not re.search(r"\d", q1["Observable symptoms"]):
        L.add("error", "Q3 symptom", "§1 Observable symptoms", "No number in the symptom.", "Ask the PM for the measured value.")
    if q1.get("Trend over time") and not is_open(q1["Trend over time"]) and not re.match(r"(Worsened|Improved|Unchanged)\b", q1["Trend over time"]):
        L.add("error", "S5 §1", "§1 Trend over time", "Must start with Worsened / Improved / Unchanged.", "")
    if q1.get("Trend over time") and not is_open(q1["Trend over time"]) and len(re.findall(r"\d", q1["Trend over time"])) < 2:
        L.add("warning", "L3 trend", "§1 Trend over time", "Fewer than two data points visible.", "Give two points in time.")
    if q1.get("Goal") and not is_open(q1["Goal"]) and not re.match(r"(Functional|Strategic)\b", q1["Goal"]):
        L.add("error", "S5 §1", "§1 Goal", "Must start with Functional or Strategic.", "")

    # §2
    s2 = S.get(H2_ORDER[1], "")
    pre2, h3s2 = split_h3(s2)
    t2 = tables(pre2)
    groups = {}
    if not t2 or not t2[0][1]:
        L.add("error", "S6 §2", "§2 group table", "No group table.", "")
    else:
        for r in t2[0][1]:
            r = r + [""] * (4 - len(r))
            g = r[0].strip()
            if not re.fullmatch(r"[A-Z]", g):
                L.add("error", "S6 §2", f"§2 group '{g}'", "Group label must be one capital letter.", "")
                continue
            groups[g] = r[1]
            if not r[1] or not r[2] or not r[3]:
                L.add("error", "S6 §2", f"§2 Group {g}", "Actor, Who exactly or Share is empty.", "")
            if r[3] and not has_cite(r[3]):
                L.add("error", "Q1 evidence", f"§2 Group {g} share", "Share has no citation.", "")
            if r[3] and not is_open(r[3]) and not re.search(r"\d", r[3]):
                L.add("error", "L4 share", f"§2 Group {g} share", "Share has no number.", "")
            if terms and r[1] and r[1].lower() not in terms[2].lower():
                L.add("warning", "C1 terminology", f"§2 Group {g} actor", f"Actor '{r[1]}' not found in the terminology.", "Use a canonical actor.")
    g2 = {}
    for title, body in h3s2:
        mm = re.match(r"Group ([A-Z])\b", title)
        if mm:
            g2[mm.group(1)] = body
    for g in groups:
        if g not in g2:
            L.add("error", "S13 groups", f"§2 Group {g}", "No '### Group X' detail block.", "")
            continue
        tt = tables(g2[g])
        kv = kv_table(tt[0]) if tt else {}
        for q in ["In their own words", "Our reading", "Emotions", "Behaviours", "Workarounds"]:
            v = kv.get(q, "")
            if not v:
                L.add("error", "S6 §2", f"§2 Group {g} {q}", "Missing or empty.", "")
            elif q != "Our reading" and not has_cite(v) and not v.lower().startswith("none seen"):
                L.add("error", "Q1 evidence", f"§2 Group {g} {q}", "No citation.", "")
        w = kv.get("In their own words", "")
        if w and not is_open(w) and not re.search(r"[\"“]", w):
            L.add("error", "Q4 quote", f"§2 Group {g} own words", "No verbatim quote marks.", "Use the actor's exact words.")
    for g in g2:
        if g not in groups:
            L.add("error", "S13 groups", f"§2 Group {g}", "Detail block for a group not in the group table.", "")

    # §3
    s3 = S.get(H2_ORDER[2], "")
    _, h3s3 = split_h3(s3)
    g3 = {re.match(r"Group ([A-Z])", t).group(1): b for t, b in h3s3 if re.match(r"Group ([A-Z])", t)}
    for g in groups:
        if g not in g3:
            L.add("error", "S13 groups", f"§3 Group {g}", "No root cause chain for this group.", "")
            continue
        body = g3[g]
        tt = tables(body)
        if not tt:
            L.add("error", "S7 §3", f"§3 Group {g}", "No why-chain table.", "")
            continue
        levels = []
        for r in tt[0][1]:
            r = r + [""] * (7 - len(r))
            lv = r[0].strip()
            if not lv.isdigit():
                L.add("error", "S7 §3", f"§3 Group {g}", f"Bad level '{lv}'.", "")
                continue
            lv = int(lv)
            levels.append(lv)
            where = f"§3 Group {g} level {lv}"
            names = ["Why?", "Cause 1", "Cause 2", "More likely", "Evidence", "What would disprove it"]
            for n, c in zip(names, r[1:7]):
                if not c:
                    L.add("error", "S7 §3", where, f"'{n}' empty.", "")
            if r[3].strip().lower().strip(".") in FAKE_RIVAL and r[3]:
                L.add("error", "Q6 rival", where, f"Cause 2 '{r[3]}' is not a real rival.", "Ask for a real rival cause.")
            if r[4] and not is_open(r[4]) and not re.match(r"\s*[12]\b", r[4]):
                L.add("error", "S7 §3", where, "'More likely' must start with 1 or 2.", "")
            if r[5]:
                if not has_cite(r[5]):
                    L.add("error", "Q1 evidence", where, "Evidence has no [E#]/[U#].", "")
                elif not is_open(r[5]) and not (re.search(r"Cause 1", r[5]) and re.search(r"Cause 2", r[5])):
                    L.add("warning", "Q7 evidence", where, "Evidence not given for both causes.", "Cite evidence per cause.")
            if re.search(r"\b(lack of|no|missing|absence of|don't have|do not have)\b.{0,30}\b(feature|app|system|tool|reminder|notification|screen|dashboard|process)\b", " ".join(r[2:4]), re.I):
                L.add("warning", "L2 solution", where, "A cause reads like a missing solution.", "Ask what the actor fails to do, and why.")
        if levels and levels != list(range(len(levels))):
            L.add("error", "L5 chain", f"§3 Group {g}", f"Levels not contiguous from 0: {levels}.", "")
        if levels and max(levels) > 5:
            L.add("error", "S7 §3", f"§3 Group {g}", "More than five levels below 0.", "")
        ms = re.search(r"\*\*Stopped at level:\*\*\s*(\d)\s*[—-]\s*(.+)", body)
        if ms and is_open(ms.group(2)):
            pass
        elif not ms:
            L.add("error", "L6 stop", f"§3 Group {g}", "Missing '**Stopped at level:** N — reason'.", "")
        else:
            n = int(ms.group(1))
            if levels and n != max(levels):
                L.add("error", "L6 stop", f"§3 Group {g}", f"Stopped at {n} but the last level is {max(levels)}.", "")
            if n < 5 and not re.search(r"beyond our control", ms.group(2), re.I):
                L.add("error", "L6 stop", f"§3 Group {g}", "Stopped before level 5 without a 'beyond our control' reason.", "Push on, or state why it is beyond control.")
        mr = re.search(r"\*\*Root cause:\*\*\s*(.+)", body)
        if not mr or not mr.group(1).strip():
            L.add("error", "L8 root cause", f"§3 Group {g}", "Missing '**Root cause:**' line.", "")

    # §4
    s4 = S.get(H2_ORDER[3], "")
    pre4, h3s4 = split_h3(s4)
    t4 = tables(pre4)
    q4 = kv_table(t4[0]) if t4 else {}
    for q in ["Explained to an outsider", "10x simpler or radically different framing", "Read by someone outside the team"]:
        if not q4.get(q):
            L.add("error", "S8 §4", f"§4 {q}", "Missing or empty.", "")
    if q4.get("Read by someone outside the team", "").lower().startswith("not yet"):
        L.add("warning", "S8 §4", "§4 outside read", "No one outside the team has read the reframe.", "Ask someone from another team to read it.")
    asm = [b for t, b in h3s4 if t.startswith("Assumptions")]
    if not asm:
        L.add("error", "S8 §4", "§4 Assumptions", "Missing Assumptions block.", "")
    else:
        ta = tables(asm[0])
        n = len(ta[0][1]) if ta else 0
        if n == 0:
            L.add("warning", "S8 §4", "§4 Assumptions", "No assumptions listed.", "Every diagnosis rests on some; ask.")
        elif n < 3:
            L.add("warning", "S8 §4", "§4 Assumptions", f"Only {n} assumption(s).", "Probe actor, behaviour, incentives, systems.")
        for r in (ta[0][1] if ta else []):
            r = r + [""] * (4 - len(r))
            if r[2] and not is_open(r[2]) and r[2] not in {"Actor", "Behaviour", "Incentives", "Systems"}:
                L.add("error", "S8 §4", f"§4 Assumption {r[0]}", f"'About' must be Actor / Behaviour / Incentives / Systems, not '{r[2]}'.", "")
            if not r[1] or not r[3]:
                L.add("error", "S8 §4", f"§4 Assumption {r[0]}", "Assumption or check empty.", "")
    rs = {}
    for t, b in h3s4:
        mm = re.match(r"Problem reframe summary\s*[—-]\s*Group ([A-Z])", t)
        if mm:
            rs[mm.group(1)] = b
    phrases = [r"(is|are) trying to", r"but (is|are) struggling because", r"We believe the root cause is",
               r"which occurs due to", r"This creates", r"shows up most when", r"We can validate this by"]
    for g in groups:
        if g not in rs:
            L.add("error", "S13 groups", f"§4 Group {g}", "No reframe summary for this group.", "")
            continue
        quote = " ".join(l.lstrip("> ").strip() for l in rs[g].splitlines() if l.strip().startswith(">"))
        if is_open(quote):
            continue
        for p in phrases:
            if not re.search(p, quote, re.I):
                L.add("error", "S8 reframe", f"§4 Group {g} summary", f"Missing '{p}'.", "Use the exact summary sentence.")
        slots = re.findall(r"\*\*(.+?)\*\*", quote)
        if len(slots) < 8:
            L.add("error", "S8 reframe", f"§4 Group {g} summary", f"{len(slots)} of 8 bold slots filled.", "")

    # §5
    s5 = S.get(H2_ORDER[4], "")
    pre5, h3s5 = split_h3(s5)
    t5 = tables(pre5)
    q5 = kv_table(t5[0]) if t5 else {}
    for q in ["If the reframed problem is resolved", "If our root cause is right and the starting issue eases"]:
        if not q5.get(q):
            L.add("error", "S9 §5", f"§5 {q}", "Missing or empty.", "")
    blocks5 = dict(h3s5)
    jt = tables(blocks5.get("Jobs to be done", ""))
    seen = set()
    for r in (jt[0][1] if jt else []):
        r = r + [""] * (4 - len(r))
        g, dim, stmt, basis = r[0], r[1], r[2], r[3]
        seen.add((g, dim))
        where = f"§5 JTBD Group {g} {dim}"
        low = stmt.lower()
        if is_open(stmt):
            continue
        if not low.startswith("when "):
            L.add("error", "C5 JTBD", where, "Does not start with 'When'.", "Name the situation first.")
        if "i want" not in low:
            L.add("error", "C5 JTBD", where, "Missing 'I want'.", "")
        if "so i can" not in low:
            L.add("error", "C5 JTBD", where, "Missing 'so I can'.", "")
        hits = [w for w in SOLUTION_WORDS if re.search(r"\b" + re.escape(w) + r"\b", low)]
        if hits:
            L.add("warning", "C5 JTBD", where, f"Possible solution words: {hits}.", "Job statements stay solution-free.")
        if dim == "Emotional" and "feel" not in low:
            L.add("warning", "C5 JTBD", where, "Emotional job does not name a feeling.", "")
        if dim == "Social" and not re.search(r"\b(see|seen|think|thought|view|look|trust)\b", low):
            L.add("warning", "C5 JTBD", where, "Social job does not say how others see the actor.", "")
        if not has_cite(basis):
            L.add("error", "Q1 evidence", where, "'Based on' has no citation.", "")
    for g in groups:
        for dim in ["Functional", "Emotional", "Social"]:
            if (g, dim) not in seen:
                L.add("error", "S9 JTBD", f"§5 Group {g}", f"No {dim} job statement.", "")
    mt = tables(blocks5.get("How we will know the job is done", ""))
    mg = set()
    for r in (mt[0][1] if mt else []):
        r = r + [""] * (5 - len(r))
        mg.add(r[0])
        where = f"§5 metric Group {r[0]}"
        if not all(r[:5]):
            L.add("error", "S9 metric", where, "A cell is empty.", "")
        if r[1] and not is_open(r[1]) and not re.match(r"(Minimise|Minimize|Increase|Maximise|Maximize|Reduce)\b", r[1]):
            L.add("warning", "S9 metric", where, "Desired outcome lacks a direction verb.", "Start with Minimise / Increase.")
        if r[4] and not has_cite(r[4]):
            L.add("error", "Q1 evidence", where, "Current value has no citation.", "")
    for g in groups:
        if g not in mg:
            L.add("error", "S9 metric", f"§5 Group {g}", "No impact metric row.", "")
    bt = tables(blocks5.get("Benchmark", ""))
    bk = kv_table(bt[0]) if bt else {}
    names = ["Industry best", "Aspirational target", "Top quartile of past Wiom performance"]
    for n in names:
        row = [r for r in (bt[0][1] if bt else []) if r and r[0] == n]
        if not row or len(row[0]) < 3 or not row[0][1] or not row[0][2]:
            L.add("error", "S9 benchmark", f"§5 {n}", "Value or source missing.", "")
    tq = [r for r in (bt[0][1] if bt else []) if r and r[0] == names[2]]
    if tq and len(tq[0]) > 2 and not has_cite(tq[0][2]):
        L.add("error", "Q1 evidence", "§5 Top quartile", "Wiom benchmark has no [E#].", "")
    ib = [r for r in (bt[0][1] if bt else []) if r and r[0] == names[0]]
    if ib and len(ib[0]) > 2 and ib[0][2] and not re.search(r"https?://|\[E\d+\]", ib[0][2]):
        L.add("warning", "Q9 benchmark", "§5 Industry best", "No link or evidence row.", "")
    mc = re.search(r"\*\*Chosen benchmark:\*\*\s*(.+)", blocks5.get("Benchmark", ""))
    if not mc:
        L.add("error", "S9 benchmark", "§5 Chosen benchmark", "Missing '**Chosen benchmark:**' line.", "")
    else:
        v = mc.group(1)
        if is_open(v):
            pass
        elif not any(v.startswith(n) for n in names):
            L.add("error", "S9 benchmark", "§5 Chosen benchmark", "Must name one of the three benchmarks.", "")
        if not is_open(v) and not re.search(r"[—-]\s*\S", v):
            L.add("error", "S9 benchmark", "§5 Chosen benchmark", "No reason given after the dash.", "")

    # Evidence and untested registers
    def register(title, prefix):
        body = S.get(title, "")
        if body.strip().rstrip(".").lower() == "none":
            return {}
        tt = tables(body)
        reg = {}
        for r in (tt[0][1] if tt else []):
            if r and r[0]:
                if r[0] in reg:
                    L.add("error", "S10 register", title, f"Duplicate ID {r[0]}.", "")
                if not re.fullmatch(prefix + r"\d+", r[0]):
                    L.add("error", "S10 register", title, f"Bad ID '{r[0]}'.", "")
                reg[r[0]] = r
        return reg

    ereg = register("Evidence register", "E")
    ureg = register("Untested beliefs", "U")
    qreg = register("Open questions", "Q")
    for qid, r in qreg.items():
        r = r + [""] * (3 - len(r))
        if not all(r[1:3]):
            L.add("error", "S14 open", f"Question {qid}", "Question or where-used empty.", "")
    for eid, r in ereg.items():
        r = r + [""] * (5 - len(r))
        if r[1] not in {"Data", "Call"}:
            L.add("error", "Q2 evidence", f"Evidence {eid}", f"Type must be Data or Call, not '{r[1]}'.", "")
        if not all(r[2:5]):
            L.add("error", "Q2 evidence", f"Evidence {eid}", "Source, date or finding empty.", "")
        if r[2] and re.fullmatch(r"(internal data|data|calls?|user calls|customer calls|we spoke to (users|customers))\.?", r[2].strip(), re.I):
            L.add("error", "Q2 evidence", f"Evidence {eid}", "Source too vague to find again.", "Name the query/dashboard or who was called, how many, when.")
    for uid, r in ureg.items():
        r = r + [""] * (4 - len(r))
        if not all(r[1:4]):
            L.add("error", "S11 untested", f"Belief {uid}", "Belief, where used, or test empty.", "")
    body_wo_regs = "\n".join(b for t, b in secs if t not in ("Evidence register", "Untested beliefs", "Open questions"))
    cited = set(cites(body_wo_regs))
    for c in sorted(cited):
        if c.startswith("E") and c not in ereg:
            L.add("error", "S10 register", c, "Cited but not in Evidence register.", "")
        if c.startswith("U") and c not in ureg:
            L.add("error", "S11 untested", c, "Cited but not in Untested beliefs.", "")
        if c.startswith("Q") and c not in qreg:
            L.add("error", "S14 open", c, "Cited but not in Open questions.", "")
    for e in ereg:
        if e not in cited:
            L.add("warning", "S10 register", e, "Evidence row never cited.", "Cite it or remove it.")
    for q in qreg:
        if q not in cited:
            L.add("warning", "S14 open", q, "Open question never cited in the body.", "Cite it where the answer goes.")
    if qreg:
        L.add("error", "S14 open", "Open questions", f"{len(qreg)} open question(s) still need the PM's answer.", "Ask the PM; replace each [Q#] with the answer.")
    for u in ureg:
        if u not in cited:
            L.add("error", "S11 untested", u, "Untested belief never cited in the body.", "Cite it where used, or remove it.")
    pk = S.get("Parked solution ideas", "")
    if pk.strip().rstrip(".").lower() != "none" and not tables(pk):
        L.add("error", "S12 parked", "Parked solution ideas", "Neither a table nor 'None.'", "")

    # Groups in §5 consistent
    for g, _ in seen:
        if g not in groups:
            L.add("error", "S13 groups", f"§5 Group {g}", "Group not defined in §2.", "")

    # Terminology words
    if terms:
        banned, deprecated, _ = terms
        scan = strip_template(strip_quotes_code(body_wo_regs + "\n" + S.get("Evidence register", "")))
        scan = re.sub(r"(?i)jobs? to be done|job statement", " ", scan)
        for bucket, label in ((deprecated, "deprecated"), (banned, "banned")):
            for w, src in bucket.items():
                hits = len(re.findall(r"(?i)(?<![\w-])" + re.escape(w) + r"(?:s|es)?(?![\w-])", scan))
                if hits:
                    L.add("warning", "C1 terminology", f"{hits}x", f"'{w}' is {label} in the terminology ({src[:70]}).", "Check the sense; use the canonical term if it is the governed meaning.")

    # Writing rules (prose only)
    prose = strip_template(strip_quotes_code(body_wo_regs))
    for w, short in LONG_WORDS.items():
        n = len(re.findall(r"(?i)\b" + re.escape(w) + r"\b", prose))
        if n:
            L.add("warning", "C2 writing", f"{n}x", f"'{w}' — use '{short}'.", "")
    for w in VAGUE:
        n = len(re.findall(r"(?i)\b" + re.escape(w) + r"\b", prose))
        if n:
            L.add("warning", "Q5 vague", f"{n}x", f"Vague word '{w}'.", "Replace with a number where possible.")
    pas = [m.group(0) for m in PASSIVE.finditer(prose)]
    if pas:
        L.add("warning", "C2 writing", f"{len(pas)}x", f"Possible passive voice: {sorted(set(pas))[:6]}.", "Prefer active voice.")

    # S11 status honesty (last, needs the other errors)
    errs = L.errors()
    try:
        ucount = int(header.get("Untested beliefs", "x"))
    except ValueError:
        ucount = None
        L.add("error", "S11 status", "header", "Untested beliefs is not a number.", "")
    if ucount is not None and ucount != len(ureg):
        L.add("error", "S11 status", "header", f"Header says {ucount} untested beliefs; register has {len(ureg)}.", "")
    expected = "Draft" if errs else ("Not proven" if ureg else "Proven")
    if status in STATUSES and status != expected:
        L.add("error", "S11 status", "header", f"Status is '{status}' but should be '{expected}'.", f"Set status to {expected}.")
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--terms", nargs="*", default=[])
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        text = open(a.file, encoding="utf-8").read()
    except OSError as e:
        print(f"cannot read {a.file}: {e}", file=sys.stderr)
        sys.exit(2)
    terms = load_terms(a.terms) if a.terms else None
    L = lint(text, terms)
    f = L.findings
    ne = sum(x["severity"] == "error" for x in f)
    nw = sum(x["severity"] == "warning" for x in f)
    if a.json:
        print(json.dumps({"errors": ne, "warnings": nw, "findings": f}, indent=2))
    else:
        verdict = "PASS (format)" if ne == 0 else "FAIL"
        print(f"{verdict} — {ne} errors, {nw} warnings" + ("" if terms else " (terminology not checked: pass --terms)"))
        if f:
            print("\n| # | Check | Severity | Where | Issue | Fix |\n|---|---|---|---|---|---|")
            for i, x in enumerate(sorted(f, key=lambda x: x["severity"] != "error"), 1):
                print(f"| {i} | {x['check']} | {x['severity']} | {x['where']} | {x['issue']} | {x['fix']} |")
    sys.exit(1 if ne else 0)


if __name__ == "__main__":
    main()
