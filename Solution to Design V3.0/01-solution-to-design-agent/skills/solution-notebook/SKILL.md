---
name: solution-notebook
description: >-
  The format of MISSION_NOTEBOOK.md in a Solution to Design V3.0 run, the one notebook that travels through a run from PRD intake to the handoff. Sections, who writes them, stage statuses, the gate-log line formats, the flag ledger and its prefixes, and the starter template. Load it to start, resume or audit a Solution to Design run's notebook. A format only; it grants no design authority. Trigger on: "start the notebook", "resume the run", "solution to design notebook", "gate log", "flag ledger".
---

# Solution notebook: format and conventions

Status: **v1.0 DRAFT, awaiting Ashish Agrawal's lock** (written 2026-11-23; history in `CHANGELOG.md`). Built on the copied builders' mission-notebook format (`csp-design-builder/00-shared/skills/mission-notebook/SKILL.md`), with the conceptual sections replaced by the PRD of record and the workflow of record. The file keeps the name `MISSION_NOTEBOOK.md`, because the reused lanes look for it by that name.

Contents: 1 Sections and writers · 2 Quote, never paraphrase · 3 Stage statuses · 4 Gate-log lines · 5 Flag ledger and prefixes · 6 Staleness and resuming · 7 Starter template (own file)

## 1. Sections and writers

There is one writer: the operator (solution-to-design-agent). Lanes write their own files, never the notebook. The operator changes a lane's file only as solution-to-design-agent R4 allows (a logged reconcile or repair, or a stamp on the gate holder's recorded words).

| Section | Holds | When it is written |
|---|---|---|
| Header | run dir, builder, PRD owner, PRD of record, app(s), repos read, current stage, prototype URL(s) | S0, then at every change |
| §1 PRD of record | the PRD's objective and guardrails, quoted, with file, version and SHA-256 | S0 (after S1, the trace path and version) |
| §2 Success | what the PRD says success is, quoted; "the PRD names no measure" when it names none | S0 |
| §3 Boundary values | the PRD's limits and configurable values the design must respect (its configurability table, time limits, roles), quoted with their IDs | after S1 |
| §4 Stage plan and status | one row per stage of the procedure's table, per app for the passes | S0, then as each stage moves |
| §5 Gate log | append-only lines (§4 below) | as events happen |
| §6 Flag ledger | every open flag with its owner | at each stage gate |
| §7 Workflow of record | the confirmed `SOLUTION_WORKFLOW.md` version, the confirmation line, the locked storyboard version and its `STORYBOARD LOCKED` line with the picks, every `DD-` ruling and every ruling on a builder-owned flag, quoted; on the customer side the `CHECKPOINTS` and `BELIEF GATE` lines; the lock authority per app; the app order | at Gate W·V; frozen until an amendment is confirmed, when the old §7 is kept verbatim under `§7 (superseded <ts>)`. Every lane launch receives it |
| §8 Decisions index | each ruling, lock and acceptance, with where its words are | as they happen |
| §9 Work completed | the files each stage produced, the APKs, the page links | as they happen |
| §10 Learning | what the run taught, as proposals for this folder's maintainer | at the end, never applied mid-run |

## 2. Quote, never paraphrase

§1, §2, §3 and §7 carry other people's words: copy them exactly, with their source (`> "<text>" — PRD v1.1 §2 G3`). Too long? Point to the section. Human words at a gate are recorded once, exactly, and never edited.

## 3. Stage statuses

| Status | Meaning |
|---|---|
| PENDING | not started |
| RUNNING | the launch is logged; the stage gate has not passed |
| DONE | the contracted file exists and its flags are in §6. A gate row: only once its gate line exists |
| SKIPPED — <reason> | not run, with its reason; QA reads it as N/A |
| STALE | an input changed after it ran; re-run before anything consumes it |
| PAUSED | waiting on a person: a gate, a lock, a `PRD-` answer, a missing build environment |
| BLOCKED — <flag> | waiting on a flag's answer; other flows go on (R2) |

## 4. Gate-log lines

One line per entry, never edited: `- <YYYY-MM-DD HH:MM> · <entry>`. The leading stamp is from the clock (`date "+%F %H:%M"`). A time inside an entry is when the person acted.

Every line's exact format is in `01-solution-to-design-agent/skills/solution-notebook/gate-log-lines.md`: look a line up when you write it. The rule that matters most: a human gate passes only on its line carrying the words of the person who holds it (the list there says whose).

## 5. Flag ledger

`| Flag | Raised by | Stage | Summary | Owner | Blocks | State |`

- **Enters:** every flag in each stage file, at its stage gate; each open critic finding as `<MODE> critique v<n> #<k>`, except a finding against the PRD, which enters once, as its `PRD-` question (never twice); each persona-brief §8 assumption listed for confirmation as `P-A<n>`; every `W-` from either scorecard; every QA finding as `QA<run>-<id>`; every `CC-` row that is not yet shown in an APK; every `PRD-` question.
- **Blocks:** the stage, gate or flow whose required input it holds, else `—`.
- **State:** OPEN · RESOLVED (cite the file and section or the §5 line that closed it) · STANCE (the builder held a position, recorded verbatim) · CARRIED (open, blocks nothing now, travels into the package with a named owner).

**Prefixes.** The reused lanes keep their own prefixes (`CD-`, `P-`, `J-`, `H-`, `U-`, `GAP-`, `M-`, `SA-`, `VR-`, `PC`, `L-`, `AT-`, `CM-`, `ME-`, `ST-`, `W-`, `O-`, and the customer builder's `PF-`, `RU-`, `BS-`), with their meanings in those lanes' files. This folder adds the prefixes below. They are **PROPOSED, awaiting lock**: until locked, the operator records each in §10 the first time it is raised.

| Prefix | Raised by | Stage | Owner |
|---|---|---|---|
| `PRD-` | prd-reader-agent, solution-critic-agent, or the operator for any lane's finding that only the PRD can settle | any | the PRD owner |
| `TR-` | prd-reader-agent (for example `TR-NO-IDS`, `TR-COMPANION-CONFLICT`) | S1 | the reader, or the PRD owner when the source itself is unclear |
| `SW-` | solution-workflow-agent (for example `SW-PRD-SILENT`, `SW-SHIPPED-CONFLICT`, `SW-CROSS-APP`) | S4 | the workflow agent, or the owner its file names per code |
| `WB-` | solution-workflow-board (`WB-STALE`, `WB-MISSING-INPUT`) | S4c | the operator |
| `SB-` | storyboard-agent (`SB-NO-CAPTURE`, `SB-CAPTURE-STALE`, `SB-PART-MISSING`, `SB-TERM`, `SB-WORKFLOW-GAP`) | S4d | the owner its file names per code |
| `SP-` | solution-storyboard (`SP-STALE`, `SP-UNSAVED`, `SP-PNG-SKIPPED`) | S4e, Gate W·V | the operator |
| `CC-` | corner-case-agent: the case IDs are the flags, until each is shown in the APK | E0 | the lane its row names |
| `PT-` | flow-prototype (`PT-BLOCKED-<screen>`, `PT-UNREACHED`, `PT-PARITY-FAIL`, `PT-SCENARIO-MISSING`, `PT-SB-DRIFT`) | F9 (`PT-SB-DRIFT` only), E9 | the lane that caused it, the build (back to E8), or the operator |
| `-DEPARTS-SB` | a suffix: any pass-F lane whose rules make it differ from the locked storyboard (`J-DEPARTS-SB`, `H-DEPARTS-SB`, `U-DEPARTS-SB`), with the step id | F1–F5 | the builder, asked at once |
| `-AMENDS-F` | a suffix, not a prefix: any lane in pass E that changes a decision aligned at Gate F (`J-AMENDS-F`, `H-AMENDS-F`) | E1–E7 | the builder, at Gate E |

`DD-<n>` (design decisions to rule) and `HF-<n>` (happy flows) are IDs in `SOLUTION_WORKFLOW.md`, not flags: an unruled `DD-` is ledgered as `SW-DD-OPEN DD-<n>`.

**One series per run.** `CC-` and `PRD-` numbers are given out by the operator from this ledger: every launch of a lane that mints them carries the next free number, and both apps of a two-app run draw from the same series.

## 6. Staleness and resuming

- **STALE.** Re-running a stage makes everything downstream of it STALE (solution-to-design-agent R5). Mark the §4 status and log a STALE line. A STALE stage is never an input to another.
- **Resuming.** Sessions crash; the notebook must not depend on anyone's transcript. A new session reads the header, §4 and the last §5 line, logs `RESUMED`, runs the drift check on each app's base commit (`01-solution-to-design-agent/skills/solution-to-design-agent/reference/base-commit.md`), and continues from the first stage that is not DONE.

## 7. Starter template

In `01-solution-to-design-agent/skills/solution-notebook/starter-template.md`: read it at S0 only. `FEEDBACK.md` starts from `01-solution-to-design-agent/skills/solution-notebook/feedback-template.md`.
