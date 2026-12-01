# Format: handoff note

Written by every agent at the end of every run, a blocked run included (contracts §5). Saved in the run folder as `handoff-<agent>-<skill>-<YYYYMMDD-HHMM>.md`. It is the run's one routing output. The design files keep their own formats; this note lists them.

## Layout

Header block, then the title line `# Handoff: <slug> · <skill>`, then these sections in this order, then the `Next:` line as the last line.

```
---
doc: handoff
run: <slug>
agent: <guide | critic | builder> <instructions version>
skill: <skill name, e.g. s2d-prd-trace>
stages: <procedure stage ids done in this run, e.g. S0, S1>
date: <YYYY-MM-DD HH:MM>
inputs: <files read from the packet>
self-check: <passed | failed: reason>
format-check: <passed | failed: reason>
---
```

| Section | What goes in it |
| --- | --- |
| Done | One to three plain sentences: what this run did, and the verdict if it was a check. |
| Files written | One row per file written or changed, with its path under the run folder, what it is, and its version or the first 12 of its SHA-256. |
| Checks run | One row per check (s2dcheck, the kit's parity report, the baseline compare), with its result in one line. |
| Flags raised | One row per new flag, with its ID in the lane's own prefix, the flag in one line, its owner and its status. |
| Questions for a person | One row per question the Guide must put to a person: the ID it answers, the question, who answers it (builder, PRD owner, lock authority), and the recommended option. |
| Notebook lines | The gate-log lines for what this run did, in the solution-notebook §4 format, in a `text` code block. The Guide appends them to the notebook. Empty block if none. |
| Packet for the next step | The files the next step should read first, with why. The whole run folder travels anyway (contracts §6). |

Rules the check enforces:
- The header has every key; `doc: handoff`; the agent has a version; the skill belongs to that agent.
- `self-check: passed`, except in a blocked note (last line `Next: blocked: <reason>`), which may carry `self-check: failed: <reason>` (contracts §5).
- The headings, exactly and in order. Each table has exactly its columns. An empty table is a header row only, never a `—` row.
- The last line is `Next: <value>`, a value this skill may write (contracts §3), or `Next: blocked: <reason>`. One `Next:` line in the file.
- With `--run-dir`: every file in Files written and in Packet for the next step exists under the run folder.

```format
headings:
- ## Done
- ## Files written
- ## Checks run
- ## Flags raised
- ## Questions for a person
- ## Notebook lines
- ## Packet for the next step
tables:
## Files written => | File | What | Version or SHA-256 |
## Checks run => | Check | Result |
## Flags raised => | ID | Flag | Owner | Status |
## Questions for a person => | ID | Question | For | Recommended |
## Packet for the next step => | File | Why |
fields:
```
