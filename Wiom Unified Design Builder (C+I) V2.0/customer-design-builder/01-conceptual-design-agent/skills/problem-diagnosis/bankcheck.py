#!/usr/bin/env python3
"""Validate question-bank.md after an edit.

Usage:  python3 bankcheck.py [path/to/question-bank.md]
Prints one line per problem and exits 1 if there are any; prints a summary and exits 0 otherwise.
Stdlib only.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "question-bank.md")
text = open(path, encoding="utf-8").read()
lines = text.splitlines()
problems = []

# Conditions defined in the conditions table ("| `tag` | True when ... |").
cond_block = text.split("**Ask when**", 1)[1].split("**Status**", 1)[0] if "**Ask when**" in text else ""
conditions = set(re.findall(r"^\|\s*`([a-z][a-z-]*)`", cond_block, re.M))
concept_only = set(re.findall(r"^\|\s*`([a-z][a-z-]*)`\s*\*\(concept\)\*", cond_block, re.M))
if "always" not in conditions:
    problems.append("conditions table: missing the `always` row")

HEAD = re.compile(r"^#### (\S+) — (.+?) · (\S+) · (\S+) · (\S+)\s*$")
blocks = []  # (id, name, gate, cond, status, start_line, stage)
stage = None
for i, line in enumerate(lines):
    if line.startswith("# Stage DIAGNOSE"):
        stage = "DIAGNOSE"
    elif line.startswith("# Stage CONCEPT"):
        stage = "CONCEPT"
    if line.startswith("#### "):
        m = HEAD.match(line)
        if not m:
            problems.append(f"line {i+1}: heading not in the form '#### ID — name · GATE · condition · STATUS': {line!r}")
            continue
        blocks.append((*m.groups(), i, stage))

seen = {}
for qid, name, gate, cond, status, start, stg in blocks:
    where = f"{qid} (line {start+1})"
    if not re.fullmatch(r"D\d+\.\d+|K\d+", qid):
        problems.append(f"{where}: ID must look like D<section>.<n> or K<n>")
    if qid in seen:
        problems.append(f"{where}: duplicate ID (also at line {seen[qid]+1}) — IDs are never reused")
    seen[qid] = start
    if gate not in ("MUST", "SHOULD", "CAN"):
        problems.append(f"{where}: gate '{gate}' is not MUST / SHOULD / CAN")
    if cond not in conditions:
        problems.append(f"{where}: condition '{cond}' is not defined in the conditions table")
    if status not in ("ACTIVE", "PARKED", "RETIRED"):
        problems.append(f"{where}: status '{status}' is not ACTIVE / PARKED / RETIRED")
    if qid.startswith("D") and cond in concept_only:
        problems.append(f"{where}: condition '{cond}' is concept-only and cannot be settled before Gate D")
    if stg == "DIAGNOSE" and not qid.startswith("D"):
        problems.append(f"{where}: a D-question must sit under '# Stage DIAGNOSE'")
    if stg == "CONCEPT" and not qid.startswith("K"):
        problems.append(f"{where}: a K-check must sit under '# Stage CONCEPT'")
    # Block body = until the next heading of level <= 4.
    end = next((j for j in range(start + 1, len(lines)) if re.match(r"^#{1,4} ", lines[j])), len(lines))
    body = "\n".join(lines[start + 1:end])
    ask_ok = re.search(r"^\*\*(Ask|Check[^*]*)(\*\*|:)", body, re.M)
    if not ask_ok:
        problems.append(f"{where}: missing the **Ask:** line (or **Check…:** for a K-check)")
    for field in ("Why", "Feeds", "Origin"):
        if not re.search(rf"\*{field}[^*]*\*", body):
            problems.append(f"{where}: missing required field *{field}*")
    if qid.startswith("D") and not re.search(r"\*Good answer[^*]*\*", body):
        problems.append(f"{where}: missing required field *Good answer*")
    if not re.search(r"\*Push back when[^*]*\*", body):
        problems.append(f"{where}: missing required field *Push back when*")
    origin = re.search(r"\*Origin:\*\s*(.+)", body)
    if origin and "Added" in origin.group(1) and not re.search(r"\*Evidence[^*]*\*", body):
        problems.append(f"{where}: added question has no *Evidence* (use 'Owner judgment — <why>' if there is no incident)")
    if status == "RETIRED":
        if not re.search(r"\*Retired \d{4}-\d{2}-\d{2} — .+\*", body):
            problems.append(f"{where}: RETIRED but no '*Retired <date> — <reason>*' line under the heading")
        idx = text.split("## Retired questions", 1)[-1]
        if f"| {qid} |" not in idx:
            problems.append(f"{where}: RETIRED but not listed in the 'Retired questions' index")

version = re.search(r"\*\*Bank version:\*\*\s*(v[\d.]+)", text)
if not version:
    problems.append("header: no '**Bank version:** v<n>' line")

if problems:
    print(f"bankcheck: {len(problems)} problem(s) in {path}")
    for p in problems:
        print("  -", p)
    sys.exit(1)

active = [b for b in blocks if b[4] == "ACTIVE"]
print(f"bankcheck: OK — {version.group(1)} · {len(blocks)} questions "
      f"({sum(1 for b in active if b[6]=='DIAGNOSE')} active interview, "
      f"{sum(1 for b in active if b[6]=='CONCEPT')} active concept checks, "
      f"{sum(1 for b in blocks if b[4]=='RETIRED')} retired) · {len(conditions)} conditions")
