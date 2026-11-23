# Contracts: problem-owner workflow (v3)

Version: 1.3 · 21 Nov 2026 (dry-run 2 fixes; see §12) · Source of truth for every agent, format file and script in `revora-v3/`.
Plan: Claude Doc "PRD workflow plan v3: from business idea to build". Where this file and an agent file differ, this file wins. §12 wins over §11, and §11 over everything above it.

Contents: 1 Agents · 2 Flow and steps · 3 Run state · 4 Header on every output · 5 IDs and markers · 6 Gates and findings · 7 Small change · 8 Formats and the format check · 9 Writing · 10 Context files · 11 Rules added in v1.2 · 12 Rules added in v1.3

## 1. Agents

| Agent | Folder | Talks to a person | Code access | Writes |
| --- | --- | --- | --- | --- |
| Guide | `agents/guide/` | Problem owner | Read | solution case, PRD, plain summary, run state |
| Reviewer | `agents/reviewer/` | No | Read | validation review, PRD review, handoff check |
| Spec Writer | `agents/spec-writer/` | No | No | coding spec, design brief, change request |
| OS Review | existing, not built here | No | No | OS review (its own format) |

Agents share no folder. Each handoff passes files. Every new version is also attached to the Linear issue.

## 2. Flow and steps

| # | Step | Agent | Mode / skill | Input packet | Output | Next (written in the output's `Next:` line) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Validate | Guide | `validate` | owner's idea, run state (new) | `solution-case-vN.md`, run state | `reviewer:validation` |
| 2 | Validation review | Reviewer | `validation-review` | solution case, run state, earlier validation reviews | `validation-review-vN.md` | `guide:fix-case` (blockers, loop < 2) · `gate-1` (always on verdict stop) · `guide:specify` (small change confirmed, verdict go, no open blocker) |
| 3 | Fix case | Guide | `fix-findings` | solution case, validation review, run state | new solution case, run state | `reviewer:validation` |
| 4 | Gate 1 | people | — | solution case, latest validation review, run state | Linear decision comment, saved as `gate-1-decision-N.md` | `guide:specify` (go) · `guide:fix-case` (rework, once) · `closed` (stop) |
| 5 | Specify | Guide | `specify` | approved solution case, latest gate-1 decision (if any), validation review, run state | `prd-vN.md`, run state | `reviewer:prd` + `os-review` (both, in parallel) |
| 6 | PRD review | Reviewer + OS Review | `prd-review` | PRD, approved solution case, gate-1 decision, earlier reviews, run state | `prd-review-vN.md`, `<name>-review.md` (OS) | `guide:prd-reviewed` (Revora sends both reviews to the Guide once both exist for the same PRD version; the Guide then runs fix-prd if either review has a blocker it can act on and prd-loops < 2, else walk-through) |
| 7 | Fix PRD | Guide | `fix-findings` | PRD, PRD review, OS review, run state | new PRD, run state | `reviewer:prd` + `os-review` |
| 8 | Walk-through | Guide | `walkthrough` | PRD, PRD review, OS review, run state | final PRD for gate (Status `Ready for gate`), `plain-summary-vN.md`, run state | `spec-writer` · `reviewer:prd + os-review` (owner changed requirements, scope or behaviour during the walk-through, prd-loops below 2/2) |
| 9 | Write specs | Spec Writer | `coding-spec`, `design-brief` | PRD, plain summary, run state, and the latest coding spec, design brief and handoff check if any exist | `coding-spec-vN.md` + `design-brief-vN.md`, or `change-request-N.md` | `reviewer:handoff` · `guide:change` |
| 10 | Handoff check | Reviewer | `handoff-check` | PRD, plain summary, coding spec, design brief, run state, earlier handoff checks | `handoff-check-vN.md` | `spec-writer` (problems, loop < 2) · `gate-2` |
| 11 | Gate 2 | people | — | everything above, run state | Linear comments, saved as `gate-2-comments-N.md`, or approval/stop | `guide:change` (comments, gate-2-rounds < 2) · `approved` · `closed` |
| — | Change | Guide | `fix-findings` (change mode) | PRD, change request or gate-2 comments, run state | new PRD (owner confirmed), run state; a new plain summary only when it routes to `spec-writer` | `reviewer:prd` + `os-review` if the change touches requirements, scope or behaviour; else `spec-writer` (Revora sends the latest coding spec, design brief and handoff check with it) |

Routing notes:
- Two next steps are written as one exact string: `Next: reviewer:prd + os-review`.
- OS Review writes no `Next:` line. Revora waits until the PRD review and the OS review for the same PRD version both exist, then starts the Guide (`guide:prd-reviewed`).
- Any gate outcome (decision, comments, approval, stop) starts the Guide's gate intake, so the Guide records it in the run state, saves the gate file and writes the Next line.
- Handoff loops skip the Guide. The Reviewer counts handoff loops from the earlier handoff checks in its packet for the current PRD version and states the count in its output; the Guide copies it into the run state the next time it runs.

## 3. Run state: the file that travels with every handoff

`run-state.md` goes with every handoff. Only the Guide writes it; other agents read it and never change it. Format:

```
# Run state: <idea title>
Linear issue: <ID or "not set">
Stage: <step name from section 2>
Size: small | not small | not decided
Latest versions: solution case vN · PRD vN · specs vN
Counters: validation-loops N/2 · gate-1-rework N/1 · prd-loops N/2 · change-requests N/2 · handoff-loops N/2 · gate-2-rounds N/2
Status: active | parked | closed | approved
```

Then two tables:

```
## Open items
| ID | Item | Raised by | For | Status |

## Overrides
| ID | Finding | Overridden by | Reason | Date |
```

Rules:
- A loop counter goes up by one each time the matching fix runs. A fix runs only while its counter is below the cap. At the cap, open blockers become open items for the next gate instead of another loop.
- `prd-loops` counts one Guide fix followed by a rerun of both PRD reviews. An owner change at the walk-through that sends the PRD back to both reviews also counts as one PRD loop. If prd-loops is already 2/2, the Guide applies the change, adds an open item for Gate 2 saying the reviews have not seen it, and writes `Next: spec-writer`.
- `handoff-loops` counts handoff checks for the current PRD version only. The Guide sets it back to 0 when the PRD version changes.
- `Linear issue:` Revora creates the issue when the owner starts and passes its ID in the first packet; the Guide writes it here.
- An unanswered ask is tracked in the Open items Status column as `asked, no reply (1)` or `(2)`. "No reply" means the owner has not answered by the time Revora wakes the Guide again on the same ask. Any owner reply sets the Status back to `open`.
- If the owner gives no reply when asked twice in a row, the Guide sets Status `parked`, sets `Stage:` to the step that waits on the owner, and writes `Next: parked`. Either gate can close a parked issue.

## 4. Header on every output

Every output .md starts with this block (format check reads it):

```
---
doc: <solution-case | validation-review | prd | plain-summary | prd-review | coding-spec | design-brief | handoff-check | change-request | gate-1-decision | gate-2-comments>
idea: <idea title>
version: <N>
agent: <guide | reviewer | spec-writer> <instructions version, e.g. 1.0>
date: <YYYY-MM-DD>
inputs: <file names used>
self-check: <passed | failed: reason>
format-check: <passed | failed: reason>
---
```

and ends with one line: `Next: <value from section 2>`.

## 5. IDs and markers

| ID | Meaning | Lives in |
| --- | --- | --- |
| E1, E2 | Evidence item | Solution case |
| M1 | Success measure | Solution case, PRD |
| G1 | Guardrail metric | Solution case, PRD |
| A1 | Assumption or risk | Solution case |
| US1 | User story | PRD |
| R1, R2 | Requirement | PRD |
| D1 | Decision (decisions log) | PRD |
| EQ1 | Open engineering question | PRD |
| OI1 | Open item for a gate | PRD, run state |
| F1 | Finding | Reviews |
| TC1 | Test case | Coding spec |
| CR1 | Change request number | Change request |
| OV1 | Override | Run state, PRD |

Markers (exact strings, from wiom-prd-gen):
- `⚠️ *AI GENERATED — review*` at each place the agent supplied a value, behaviour or decision the owner did not state. Each one also gets a row in the `## Guesses to confirm` table.
- `[TBD — not asked]` for anything never asked. Each one gets a row in `## Not asked`.
- `[CLARIFY: <question>]` for a point that needs an answer. Each one gets an open item.
- A `## Guesses to confirm` or `## Not asked` row with Status `moved to clarify` names its open item ("see OI4"); that OI exists in the open items, and the text holds a `[CLARIFY: ...]` with the same OI ID on its line.
- Never two markers in one cell.
- A new OI ID takes the next free number after the highest in the PRD and run state.

The solution case holds no verdict (the Reviewer gives it). Its `[CLARIFY: ...]` points go in `## Open questions` with OI IDs.

Evidence tags: `from data` (fetched by the agent, source named), `from the owner, not checked`, `from a document, not confirmed in code` (a context file says it; the code was not checked), or `not checked: tool unavailable` (the repo or MCP could not be reached).

## 6. Gates and findings

- Every finding is `blocker` or `suggestion`. Only blockers need an answer.
- A fix loop starts only for blockers the Guide can act on with the owner. Blockers the owner disputes, and technical blockers, go straight to the next gate as open items (the Guide records the owner's reason in the open item).
- A plain summary that does not match the PRD, found at the handoff check, is an open item for Gate 2.
- A fixed blocker closes when the next review run confirms it. A blocker the owner disagrees with stays open with the owner's reason until a gate decides.
- A gate can override a blocker only in writing, with a reason. The Guide copies each override into the run state and the PRD's `## Open items and overrides`.
- OS Review verdicts: `PASS WITH CONDITIONS` = blocker the Guide can fix with the owner. `NEEDS AMENDMENT`, `CONFLICT`, `CANNOT DETERMINE`, and any low-confidence finding = open item for Gate 2, naming the OS owner.
- Technical blockers (code, data, systems) are open items for the engineering manager at Gate 2, not questions for the owner.
- Gate 1 may ask for rework once; the second time it must choose go or stop. Gate 2 gets two comment rounds; then it must approve or stop. Product leader breaks ties at both gates.
- Gate 2 entry rule: the PRD has no unconfirmed `⚠️ *AI GENERATED — review*` marker, no `[TBD — not asked]`, and every blocker is fixed or an open item.

## 7. Small change

The Guide proposes `Size: small` in the solution case. The Reviewer confirms only if all hold: (1) changes existing behaviour in one workflow and the systems that workflow already uses; (2) needs no new system or data; (3) the measure is already tracked; (4) strategy fit raises no concern; (5) verdict go; (6) no open blocker. Otherwise Gate 1.

## 8. Formats and the format check

- One format file per output in `formats/<doc>.md`. Each holds a human description and a machine block:

```format
headings: <exact ## headings in order, one per line, prefixed "- ">
tables: <heading> => | col | col | ...   (one per line)
fields: <bold label lines that must appear, e.g. **Verdict:**>
```

- `scripts/check_output.py <doc> <file> [--prd <prd file>] [--final]` reads the matching format file and checks headings, table columns, header block, `Next:` line, IDs and markers. Exit 0 pass, 1 fail, 2 usage error. Python 3 standard library only.
- Each agent runs its copy, `python3 skills/<skill>/check_output.py ...`, on its own output and hands off only on exit 0.
- Copies: each agent folder carries the format files it writes and the script under `skills/<skill>/` as listed in `scripts/sync_copies.sh`. The same script puts `contracts.md` and `writing-rules.md` in `agents/shared/`, and with a repo path mirrors `agents/` to `skills/product/revora-agents/` in `wiom-tech/wiom-builder-documents`, the copy Revora reads.

## 9. Writing

- Outputs a person reads (solution case, PRD, plain summary, reviews, design brief) follow `skills/product/revora-agents/shared/writing-rules.md` in the `wiom-tech/wiom-builder-documents` repo.
- Exact terms from the two terminology files. Never a synonym for an official term.
- The PRD covers why and what, never how to build it.

## 10. Context files

Paths in `wiom-tech/wiom-builder-documents`. Agents name them by path; code is the source of truth, documents about how the system works are hints to confirm in code.

| Agent | Always | When needed |
| --- | --- | --- |
| Guide | `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`, `context/00-global-context/00-Wiom-Company-Context.md`, `context/00-global-context/02-Wiom-Strategic-Tradeoffs.md`, `context/00-global-context/03-Wiom-Platform-Overview.md`, `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md` | `context/01-solution-context/10-Wiom-Systems-Thinking.md`, `context/01-solution-context/13-CSP-Persona.md` or `14-Customer-Persona.md`, `context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md` or `12-Wiom-CSP-OS-Principles-WIP.md`, `context/03-interdependence-context/HANDOFFS.md`, `SHARED-RECORDS.md`, `context/04-workflow-context/<workflow>/00-core.md` |
| Reviewer | both terminology files, `00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `15-Wiom-Evidence-Principles-WIP.md` | `03-Wiom-Platform-Overview.md`, persona and principles files by side, `03-interdependence-context/HANDOFFS.md`, `SHARED-RECORDS.md`, `GAPS.md` |
| Spec Writer | both terminology files | persona file by side (design brief) |
| OS Review | its own 14 files | — |

Tools: Guide and Reviewer get read access to all code repos and the Wiom Analytics MCP. Guide gets Linear (read issue and comments, post comments, attach files).

## 11. Rules added in v1.2 (win over sections 1–10; §12 wins over these)

Routing
1. PRD review always ends `Next: guide:prd-reviewed`. The Guide's `prd-reviewed` mode reads both reviews and the run state: if either has a blocker the Guide can act on with the owner and prd-loops < 2, run fix-prd; else run the walk-through. Same run, no extra handoff.
2. One output per run routes. The others end `Next: none`. Routing outputs: PRD (specify, fix-prd, walk-through, change), coding spec or change request (Spec Writer). Plain summary and design brief end `Next: none`.
3. If an agent cannot run (missing input, a check it cannot pass), it writes no handoff output and ends with one line `Next: blocked: <reason>`. Revora shows it to a person. The script accepts this value.
4. Walk-through: if the owner changes requirements, scope or behaviour, set PRD Status `Draft`, add one to prd-loops and write `Next: reviewer:prd + os-review`. If prd-loops is already 2/2, apply the change, add an open item for Gate 2 that the reviews have not seen it, keep `Ready for gate` if the Gate 2 entry rule holds, and write `Next: spec-writer` (§12.1).
5. Gate intake writes only the gate file and the run state. The gate file's Next starts the next mode in a new run. Gate files follow their format files and are checked like any output. If a gate asks for more rework or rounds than allowed, the gate file says so and ends `Next: gate-1` or `Next: gate-2` (the gate must decide). Approval: run state Status `approved`, gate file `Next: approved`. The PRD has no `Approved` status.
6. Handoff loops: the Reviewer counts earlier handoff checks in its packet, for the current PRD version only, that ended `Next: spec-writer`, writes `**Handoff loops:** N/2` and routes on it. A new PRD version starts the count at 0. The Guide copies the count into the run state next time it runs.
7. Spec versions: the next number is one more than the highest of the run state's `specs vN` and any coding spec, design brief or handoff check in the Spec Writer's packet (§12.5).

Content
8. A guess the owner cannot confirm at the walk-through: take the guessed text out of the requirement, put `[CLARIFY: <question>]` in its place, and add an open item for Gate 2. Gate 2 entry rule: a `[CLARIFY]` is allowed only if it has an open item.
9. Overrides use `OV<n>` IDs; the finding (e.g. `F3, validation-review-v2`) goes in the Finding column.
10. Change mode writes a new PRD, and a new plain summary only when it routes straight to `spec-writer`. When it routes to the reviews, the walk-through writes the next plain summary.
11. The PRD has a `## Who it affects` section (people and teams the change lands on); the plain summary and handoff check use it.
12. A change request file can hold several gaps: a `## Gaps` table (Gap | Kind | Where in PRD | Why it blocks) and a `## Options` table (Gap | Option | What happens). One file counts as one change request.
13. Coding spec: test case table carries a `PRD IDs` column (R and US IDs; a `regression` case needs only one, §12.10). Adds `## Engineering questions` (EQ carried from the PRD) and `## Open items` (OI). AC scores are the Spec Writer's self-check; only failures appear, as gaps or open items. Coverage lists R IDs.
14. Design brief rows cite R or US IDs. It has `## Open items` too.
15. OI IDs in specs need not exist in the PRD (exempt from the `--prd` check).
16. Validation and PRD review findings tables carry a `Who answers` column: `owner` | `engineering manager` | `OS owner` | `gate`. PRD review Check values include `case match`.
17. Solution case has a `## Review answers` table (Finding | Answer | Status), empty (header row only) in v1. An empty table is a header row only, never a `—` row.
18. Run state uses `none` for a version that does not exist yet.
19. Markers are checked only in the solution case, PRD and plain summary. Reviews and specs may quote marker strings. IDs are checked in tables and ID columns, not in prose (one exception: the OI ID on a `[CLARIFY]` line, §12.3). ID matching is whole-token (R1 never matches R10).
20. `self-check: failed` fails the format check: an agent never hands off with a failed self-check (it writes `Next: blocked: ...`).
21. Each agent reads this file and the writing rules from the repo `wiom-tech/wiom-builder-documents` at `skills/product/revora-agents/shared/` (`contracts.md`, `writing-rules.md`). They are not loaded into the agent. AGENTS.md, skills (with their format files and `check_output.py`) and MCPs are loaded into each agent directly.
22. The Guide's `validate` skill puts each `[CLARIFY]` as an OI row in the case's `## Open questions` and in the run state.

## 12. Rules added in v1.3 (win over anything above)

Loops and routing
1. **Walk-through owner change.** An owner change to requirements, scope or behaviour at the walk-through counts as a PRD loop: prd-loops +1, PRD Status `Draft`, `Next: reviewer:prd + os-review`. If prd-loops is already 2/2, the Guide applies the change, adds an open item for Gate 2 saying the reviews have not seen it, and writes `Next: spec-writer`.
2. **Cap before counter.** A fix runs only if its counter is below the cap; then the Guide adds one. A counter at its cap means `Next: blocked: <counter> at cap` and no file changes.
3. **Moved to clarify.** A `## Guesses to confirm` or `## Not asked` row with Status `moved to clarify` names an OI ("see OI4") that exists in the open items, and the text holds a `[CLARIFY: ...]` with that OI ID on the same line. When the clarify is answered later, the row becomes `confirmed`, `corrected` or `answered`. The format check fails otherwise, with or without `--final`.
4. **Review version.** A review takes the version of the document it reviews: `validation-review-vN` reviews `solution-case-vN`, `prd-review-vN` reviews `prd-vN`, `handoff-check-vN` reviews `coding-spec-vN`. Its `inputs:` names that document. If the packet already holds a review of the same kind at that version, the Reviewer writes `Next: blocked: <document> already reviewed at vN`.
5. **Spec numbering.** The Spec Writer's packet always holds the latest coding spec, design brief and handoff check if any exist. Next specs number = 1 + the highest of the run state's `specs vN` and any spec or handoff check in the packet. The Guide updates `specs vN` from any spec it sees (gate intake, change).
6. **Linear issue.** Revora creates the Linear issue when the owner starts and passes its ID in the first packet; the Guide writes it into the run state. Before any `Next: gate-1` or `Next: gate-2` it writes, if the run state says `Linear issue: not set`, the Guide writes `Next: blocked: no Linear issue`.
7. **Handoff loops per PRD version.** The handoff-loop count covers handoff checks for the current PRD version only. The Guide may set `handoff-loops` back to 0 when the PRD version changes.
8. **Stop goes to the gate.** A validation review with verdict `stop` always ends `Next: gate-1` (or `Next: blocked: <reason>`), whatever its blockers.

Checks
9. **PRD Status and Next agree.** `Next: spec-writer` needs `**Status:** Ready for gate`; `Next: reviewer:prd + os-review` needs `**Status:** Draft`.
10. **Coding spec coverage.** Every TC appears in `## Coverage`. Case value `regression` is added: a regression case cites an R or a US (one is enough) and says "must not break" in its Given, When or Then. It may be listed in Coverage under the requirement it protects. The handoff check treats a regression case as tracing to that requirement, never as "tests something else".
11. **Reviewer and loop caps.** The Reviewer reads `validation-loops` and `prd-loops` from the run state. At the cap, open blockers with `Who answers` `owner` get `gate`.
12. **Gate 2 approval.** An approval's `## Answers to open items` has one row for every open item in the run state, with the gate's answer: `accepted as open` or `decided: <answer>`. Gate intake asks the gate on Linear for any missing answer and writes `Next: blocked: gate has not answered every open item` until all are answered; then `Next: approved`.
13. **Evidence tag.** `from a document, not confirmed in code` is added (a context file says it; the code was not checked). The validate self-check item "what exists today came from the code" is also met by a `not checked: tool unavailable` tag.
14. **Parking.** On parking, `Stage:` is the step that waits on the owner, so resume restarts there. "No reply" means the owner has not answered by the time Revora wakes the Guide again on the same ask. Any owner reply resets the count (Status back to `open`).

Smaller fixes
15. A disputed blocker (the owner disagrees) is an open item for the next gate, with the owner's reason (§6, §11).
16. A change request carries no `**PRD item:**` line; the `## Gaps` table's Where in PRD column holds the PRD IDs.
