#!/usr/bin/env python3
"""Format check for the Solution to Design Revora agents (contracts.md §4, §5).

Usage:
  check_output.py handoff <note.md> [--run-dir <run folder>]
  check_output.py run-state <run-state.md>

handoff    checks a handoff note: the header block, the title, the ## headings in
           order, the table columns, the notebook-lines code block, and that the
           last line is a Next: value this agent's skill may write (contracts §3).
           With --run-dir, every file named in "Files written" and "Packet for the
           next step" must exist under the run folder.
run-state  checks run-state.md: the header lines in order, one owners line per
           app, the counters, the status, and the Open items table.

Exit 0 pass, 1 fail (one line per problem), 2 usage error.
Python 3 standard library only. The master copy lives in
Solution to Design V3.0/revora-agents/scripts/; each skill carries a copy
(scripts/sync_copies.py). Never edit a copy.
"""
import os
import re
import sys

VERSION = "1.5"

# Which skill belongs to which agent, and the Next values each may write
# (contracts.md §3). "blocked: <reason>" is always allowed.
ALL_NEXT = {
    "critic:prd", "critic:workflow", "critic:values", "critic:corners", "critic:check",
    "guide:trace-fix", "guide:today", "guide:workflow", "guide:workflow-fix", "guide:gate-w",
    "guide:gate", "guide:design", "guide:copy", "guide:canvas", "guide:gate-f", "guide:hold", "guide:gate-e",
    "guide:package", "builder:baseline", "builder:build", "builder:handoff",
    "gate-w", "gate-lock", "gate-f", "gate-e", "parked", "closed",
}

SKILLS = {
    "guide": {
        "s2d-intake": {"parked"},
        "s2d-prd-trace": {"critic:prd"},
        "s2d-today": {"builder:baseline", "guide:workflow"},
        "s2d-solution-workflow": set(),  # the note is written under s2d-storyboard, in the same run
        "s2d-storyboard": {"critic:workflow"},
        "s2d-workflow-page": {"gate-w"},
        # gate intake routes every kind of reply, so it may write any value but its own
        "s2d-gate-intake": ALL_NEXT - {"guide:gate"},
        "s2d-design-pass": {"guide:copy", "builder:baseline", "builder:build", "guide:design",
                            "guide:workflow-fix", "guide:canvas"},
        "s2d-copy": {"gate-lock"},
        # the review canvas (F9, no build; and the hand-over redraw): contracts RV-25
        "s2d-review-canvas": {"critic:values", "builder:handoff", "guide:design"},
        "s2d-package": {"builder:build", "guide:canvas", "gate-f", "gate-e", "critic:check", "guide:hold",
                        "guide:design", "parked", "closed"},
    },
    "critic": {
        "s2d-prd-critique": {"guide:trace-fix", "guide:today", "guide:workflow-fix"},
        "s2d-workflow-critique": {"guide:workflow-fix", "guide:gate-w"},
        "s2d-values-check": {"guide:gate-f"},
        "s2d-corner-cases": {"guide:design"},
        "s2d-design-qa": set(),  # pass E: the note is written under s2d-coverage
        "s2d-coverage": {"guide:hold", "guide:gate-e"},
    },
    "builder": {
        "s2d-baseline": {"guide:workflow", "guide:design"},
        "s2d-build": set(),  # the note is written under s2d-prototype
        "s2d-prototype": {"critic:check", "guide:design"},  # E9 only: pass F builds nothing
        "s2d-handoff": {"guide:package"},
    },
}

HEADER_KEYS = ["doc", "run", "agent", "skill", "stages", "date", "inputs", "self-check", "format-check"]

HANDOFF_HEADINGS = [
    "## Done",
    "## Files written",
    "## Checks run",
    "## Flags raised",
    "## Questions for a person",
    "## Notebook lines",
    "## Packet for the next step",
]

HANDOFF_TABLES = {
    "## Files written": ["File", "What", "Version or SHA-256"],
    "## Checks run": ["Check", "Result"],
    "## Flags raised": ["ID", "Flag", "Owner", "Status"],
    "## Questions for a person": ["ID", "Question", "For", "Recommended"],
    "## Packet for the next step": ["File", "Why"],
}

RUN_STATE_HEAD = [
    ("Linear issue:", r"Linear issue: (not set|[A-Z][A-Z0-9]*-\d+)$"),
    ("Builder:", r"Builder: \S.*$"),
    ("PRD owner:", r"PRD owner: \S.*$"),
    ("App:", r"App: (csp|customer|csp \+ customer) · now: (csp|customer) · order: (csp, customer|customer, csp|n/a)$"),
]

# One owners line per app the App: line names, in that order (V3.0 sign-offs: any one
# design owner of the app signs Reviews 1 and 3 and both sign-offs).
OWNERS_RE = r"Owners (csp|customer): [^·]*\S · builder (is|is not) an owner$"

RUN_STATE_LINES = [
    ("Pass:", r"Pass: (front|F|E|handoff|done)$"),
    ("Stage:", r"Stage: (S0|S1b?|S2|S3|S4[b-f]?|W|F1b?|F[2-9]|F10|L·F|F|E0|E1b?|E[2-9]|E1[0-2]|L·E|E|X1|done)$"),
    ("Base commit:", r"Base commit: (none|(csp [0-9a-f]{7,40})( · customer [0-9a-f]{7,40})?|customer [0-9a-f]{7,40})$"),
    ("Latest versions:", r"Latest versions: trace (v\d+|none) · workflow (v\d+(\.r\d+)?|none) · storyboard (v\d+|none) · specs (F v\d+|E v\d+|none) · APK ([0-9a-f]{12}|none) · prototype (\S+ v\d+|none)$"),
    ("Counters:", r"Counters: trace-loops ([0-2])/2 · workflow-loops ([0-2])/2 · hold-rounds ([0-2])/2$"),
    ("Status:", r"Status: (active|parked|closed|accepted)$"),
]

OPEN_ITEMS_COLS = ["ID", "Item", "Raised by", "For", "Status"]

NEXT_RE = re.compile(r"^Next: (.+)$")


def cells(line):
    s = line.strip()
    if not (s.startswith("|") and s.endswith("|")):
        return None
    return [c.strip() for c in s[1:-1].split("|")]


def sections(lines):
    """Map each ## heading to the lines under it (until the next ## or Next:)."""
    out, cur = {}, None
    for ln in lines:
        if ln.startswith("## "):
            cur = ln.strip()
            out[cur] = []
        elif ln.startswith("Next: "):
            cur = None
        elif cur is not None:
            out[cur].append(ln)
    return out


def check_table(name, body, cols, problems, allow_empty=True):
    rows = [c for c in (cells(l) for l in body) if c is not None]
    if not rows:
        problems.append(f"{name}: no table (an empty table is a header row only)")
        return []
    if rows[0] != cols:
        problems.append(f"{name}: columns must be | {' | '.join(cols)} |, found | {' | '.join(rows[0])} |")
        return []
    data = rows[1:]
    if data and all(re.fullmatch(r":?-{3,}:?", c) for c in data[0]):
        data = data[1:]
    for r in data:
        if len(r) != len(cols):
            problems.append(f"{name}: row has {len(r)} cells, expected {len(cols)}: | {' | '.join(r)} |")
        if r and all(c in ("—", "-", "") for c in r):
            problems.append(f"{name}: an empty table is a header row only, never a '—' row")
    if not allow_empty and not data:
        problems.append(f"{name}: needs at least one row")
    return data


def check_handoff(path, run_dir=None):
    problems = []
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    # header block
    if not lines or lines[0].strip() != "---":
        return ["header block missing: the file must start with ---"]
    try:
        end = lines.index("---", 1)
    except ValueError:
        return ["header block not closed with ---"]
    head = {}
    for ln in lines[1:end]:
        if ":" in ln:
            k, v = ln.split(":", 1)
            head[k.strip()] = v.strip()
    for k in HEADER_KEYS:
        if k not in head:
            problems.append(f"header: missing '{k}:'")
    if head.get("doc") != "handoff":
        problems.append("header: doc must be 'handoff'")
    agent_ver = head.get("agent", "").split()
    agent = agent_ver[0] if agent_ver else ""
    skill = head.get("skill", "")
    if agent not in SKILLS:
        problems.append(f"header: agent must be guide, critic or builder with a version, found '{head.get('agent', '')}'")
    elif len(agent_ver) != 2 or not re.fullmatch(r"\d+\.\d+", agent_ver[1]):
        problems.append("header: agent needs its instructions version, e.g. 'guide 1.0'")
    if agent in SKILLS and skill not in SKILLS[agent]:
        problems.append(f"header: skill '{skill}' is not one of the {agent}'s skills ({', '.join(sorted(SKILLS[agent]))})")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", head.get("date", "")):
        problems.append("header: date must be YYYY-MM-DD HH:MM")
    if not head.get("run"):
        problems.append("header: run (the slug) is empty")
    last_line = next((l.strip() for l in reversed(lines) if l.strip()), "")
    blocked = last_line.startswith("Next: blocked: ")
    sc = head.get("self-check", "")
    if sc != "passed" and not (blocked and sc.startswith("failed")):
        problems.append(f"header: self-check is '{sc}'; only a blocked note (Next: blocked: <reason>) may carry 'failed: <reason>'")
    fc = head.get("format-check", "")
    if not (fc == "passed" or fc.startswith("failed")):
        problems.append("header: format-check must be 'passed' or 'failed: <reason>'")

    body = lines[end + 1:]
    title = next((l for l in body if l.strip()), "")
    if not title.startswith("# Handoff: "):
        problems.append("title: first line after the header must start '# Handoff: '")

    heads = [l.strip() for l in body if l.startswith("## ")]
    if heads != HANDOFF_HEADINGS:
        problems.append("headings must be, in order: " + " · ".join(h[3:] for h in HANDOFF_HEADINGS)
                        + "; found: " + " · ".join(h[3:] for h in heads))
    sec = sections(body)
    if "## Done" in sec and not any(l.strip() for l in sec["## Done"]):
        problems.append("## Done: say in one to three sentences what the run did")
    files = []
    for name, cols in HANDOFF_TABLES.items():
        if name in sec:
            data = check_table(name, sec[name], cols, problems)
            if name in ("## Files written", "## Packet for the next step"):
                files += [(name, r[0].strip("`")) for r in data if r]
    nb = "\n".join(sec.get("## Notebook lines", []))
    if "## Notebook lines" in sec and "```text" not in nb:
        problems.append("## Notebook lines: put the gate-log lines in a ```text code block (empty if none)")
    for m in re.finditer(r"^- (\S+ \S+) · ", nb, re.M):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", m.group(1)):
            problems.append(f"## Notebook lines: '{m.group(1)}' is not a YYYY-MM-DD HH:MM stamp")

    # Next line
    tail = [l for l in lines if l.strip()]
    last = tail[-1].strip() if tail else ""
    m = NEXT_RE.match(last)
    if not m:
        problems.append("the last line must be 'Next: <value>'")
    else:
        val = m.group(1).strip()
        allowed = SKILLS.get(agent, {}).get(skill, set())
        if val.startswith("blocked: "):
            if len(val) <= len("blocked: "):
                problems.append("Next: blocked needs a reason")
        elif val not in allowed:
            problems.append(f"Next: '{val}' is not a value {skill} may write; allowed: "
                            + ", ".join(sorted(allowed) + ["blocked: <reason>"]))
    if sum(1 for l in lines if NEXT_RE.match(l.strip())) != 1:
        problems.append("one Next: line only, at the end")

    if run_dir:
        for name, f in files:
            if not f or f in ("—", "-"):
                continue
            p = f.split(" ")[0]
            if not os.path.exists(os.path.join(run_dir, p)):
                problems.append(f"{name}: '{p}' does not exist under {run_dir}")
    return problems


def check_run_state(path):
    problems = []
    lines = [l.rstrip() for l in open(path, encoding="utf-8").read().splitlines()]
    nonblank = [l for l in lines if l.strip()]
    if not nonblank or not nonblank[0].startswith("# Run state: "):
        problems.append("first line must be '# Run state: <slug>'")
    idx = 1
    apps = []

    def expect(label, pat):
        nonlocal idx
        if idx >= len(nonblank) or not nonblank[idx].startswith(label):
            problems.append(f"line {idx + 1}: expected '{label} …' (lines in the order of contracts §4)")
        elif not re.fullmatch(pat, nonblank[idx]):
            problems.append(f"'{nonblank[idx]}' does not match the format of contracts §4")
        idx += 1

    for label, pat in RUN_STATE_HEAD:
        if label == "App:" and idx < len(nonblank):
            m = re.match(r"App: (csp \+ customer|csp|customer) ", nonblank[idx])
            if m:
                apps = m.group(1).split(" + ")
        expect(label, pat)
    for app in apps or ["csp"]:
        expect(f"Owners {app}:", OWNERS_RE)
    if idx < len(nonblank) and nonblank[idx].startswith("Owners "):
        problems.append(f"'{nonblank[idx]}': one owners line per app the App: line names, no more")
        idx += 1
    if any(l.startswith("Lock authority:") for l in nonblank):
        problems.append("'Lock authority:' is the V2.0 line: write one 'Owners <app>:' line per app (contracts §4)")
    for label, pat in RUN_STATE_LINES:
        expect(label, pat)
    if "## Open items" not in [l.strip() for l in lines]:
        problems.append("## Open items table missing")
    else:
        sec = sections(lines)
        check_table("## Open items", sec["## Open items"], OPEN_ITEMS_COLS, problems)
    if any(l.strip() == "—" for l in lines):
        problems.append("use 'none' for a value that does not exist yet, never '—'")
    return problems


def main(argv):
    if len(argv) < 3 or argv[1] not in ("handoff", "run-state"):
        print("usage: check_output.py handoff <note.md> [--run-dir DIR] | run-state <run-state.md>")
        return 2
    path = argv[2]
    if not os.path.isfile(path):
        print(f"no such file: {path}")
        return 2
    if argv[1] == "handoff":
        run_dir = None
        if "--run-dir" in argv:
            i = argv.index("--run-dir")
            if i + 1 >= len(argv):
                print("--run-dir needs a folder")
                return 2
            run_dir = argv[i + 1]
        problems = check_handoff(path, run_dir)
    else:
        problems = check_run_state(path)
    if problems:
        for p in problems:
            print(f"FAIL {p}")
        return 1
    print(f"PASS {argv[1]} {os.path.basename(path)} (check_output {VERSION})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
