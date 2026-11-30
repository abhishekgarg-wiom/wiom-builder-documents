# Format: PRD

Written by the Guide in `specify`, `fix-findings` and `walkthrough`. Saved as `prd-vN.md`.

The PRD says why and what: the problem, the measure, who gets what, and what the system must do. It never says how to build it: no code design, screen design, estimates or tickets. Every guess is marked, so a guess never passes as fact.

## Layout

Header block from contracts section 4 (`doc: prd`, `agent: guide <version>`). First line after it: `# PRD: <idea title>`. Then `**Status:**`, which is `Draft` or `Ready for gate` (set at the walk-through; set back to `Draft` if the owner changes requirements, scope or behaviour there). The PRD has no `Approved` status: approval lives in the run state and the Gate 2 file. Last line: `Next: reviewer:prd + os-review` (Status `Draft`), `spec-writer` (Status `Ready for gate`) or `parked`. Two next steps are always the one exact string `reviewer:prd + os-review`.

| Section | What goes in it |
| --- | --- |
| Problem | The problem and who has it, carried from the approved solution case. |
| Measures | M rows (success) and at least one G row (guardrail), all six fields filled, as in the solution case. |
| Today and after | One row per area: what happens today, what happens after. |
| Scope | `**In scope:**` and `**Out of scope:**` lines. |
| Who it affects | The people and teams the change lands on, inside and outside the owner's area. The plain summary and handoff check use it. |
| User stories | US1 and on: as a, I want, so that. |
| Requirements | R1 and on. Each names the user story it serves. |
| Failure behaviour | What the customer gets when something fails, and by when, tied to an R ID. |
| Rollout | Who gets it first, and how it widens. |
| Data changes | New or changed data the business cares about, in plain words. `None.` if none. |
| Engineering view | `**Areas affected:**` (from the code), `**Must not break:**`, then a table of open engineering questions EQ1 and on, each for a named person. |
| Decisions log | D1 and on: what, who, why, options rejected, and whether it reaches beyond the owner's area (`yes` or `no`). |
| Open items and overrides | Two sub-tables. `### Open items`: OI1 and on, for a gate or a named person; every `[CLARIFY: ...]` has an `open` row. `### Overrides`: OV1 and on, each gate override copied with its reason; the Finding column names the finding, such as `F3, validation-review-v2`. |
| Guesses to confirm | One `open` row per `⚠️ *AI GENERATED — review*` in the text. Later Status `confirmed`, `corrected` or `moved to clarify`. |
| Not asked | One `open` row per `[TBD — not asked]` in the text. Later Status `answered` or `moved to clarify`. |

Rules the check enforces:
- No other `##` headings. A `###` heading may not name implementation, architecture, technical design, database, API, estimates or tickets.
- Every cell in a row holds something (`—` in a cell that has nothing). An empty table is the header row only, never a row of `—`.
- Every R names a real US. Every ID used in a table exists in its table (prose is not checked).
- `Next: spec-writer` needs Status `Ready for gate`; `Next: reviewer:prd + os-review` needs Status `Draft`.
- A `moved to clarify` row names its open item ("see OI4"), that OI is in `### Open items`, and a line of the text outside these tables holds a `[CLARIFY: ...]` with the same OI ID, for example `[CLARIFY: which city goes first?] (OI4)`. Checked with and without `--final`.
- With `--final` (Gate 2 entry rule): Status `Ready for gate`, no `⚠️ *AI GENERATED — review*`, no `[TBD — not asked]`, no `open` row in Guesses to confirm or Not asked, and every `[CLARIFY: ...]` has an open item. A guess the owner cannot confirm becomes a `[CLARIFY: ...]` with an open item for Gate 2.

```format
headings:
- ## Problem
- ## Measures
- ## Today and after
- ## Scope
- ## Who it affects
- ## User stories
- ## Requirements
- ## Failure behaviour
- ## Rollout
- ## Data changes
- ## Engineering view
- ## Decisions log
- ## Open items and overrides
- ## Guesses to confirm
- ## Not asked
tables:
## Measures => | ID | Metric | Definition | Baseline | Target | Time window | Data source |
## Today and after => | Area | Today | After |
## User stories => | ID | As a | I want | So that |
## Requirements => | ID | Requirement | User story |
## Failure behaviour => | Failure | What the customer gets | By when | Requirement |
## Engineering view => | ID | Open engineering question | For | Status |
## Decisions log => | ID | Decision | Who | Why | Options rejected | Beyond owner's area |
### Open items => | ID | Item | Raised by | For | Status |
### Overrides => | ID | Finding | Overridden by | Reason | Date |
## Guesses to confirm => | Where | Guess | Basis | Status |
## Not asked => | Where | Question | Status |
fields:
- **Status:**
- **In scope:**
- **Out of scope:**
- **Areas affected:**
- **Must not break:**
```
