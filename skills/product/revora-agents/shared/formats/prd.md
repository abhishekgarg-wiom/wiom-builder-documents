# Format: PRD

Written by the Guide (`specify`, then `resolve-findings`). Saved as `prd-vN.md`. Says why and what, never how to build. Cites no code; the code facts travel beside it. Built to pass engineering's validation first time (contract 13).

First line after the header: `# PRD: <idea title>`, then `**Status:** Draft | Ready for gate 2`, `**Approved concept:** concept-vN.md`, `**Side:**`, `**Risk:**`.

| Section | What goes in it |
| --- | --- |
| Problem and why now | Carried from the approved concept. |
| Who it affects and size | As in the concept, updated if data changed. |
| Goals, measures and guardrails | M rows, then `### Check metrics` with CM rows (the guardrails). |
| Options considered | The approved ladder, carried from the concept. |
| Scope, out of scope and later | `**First slice:**`, `**Out of scope:**`, `**Later:**`. Nothing past the approved first slice. |
| Risk, check metrics, side effects and tradeoffs | Risk table, `**Side effects:**`, `**Tradeoffs:**`. |
| User stories | US rows. |
| Requirements | R rows, each naming its US. |
| Acceptance criteria | AC rows (contract 13). Kind is `normal`, `rule held`, `rule broken`, `at limit`, `past limit`, `failure`, `branch`. |
| Flows | FL rows, each with a Mermaid diagram below the table (```mermaid). `None needed: <reason>` only if no flow meets the contract 13 trigger. |
| States and lifecycle | A Mermaid state diagram and a transitions table, or `No status changes.` |
| Edge cases and failure behaviour | One row per case that can happen, with the outcome and AC ID. |
| Values, units and terms | V rows: every value, limit, status and term in one place. |
| Affected surfaces and dependencies | `### Affected surfaces` (SF rows, with old-version behaviour) and `### Dependencies` (DP rows, each with an owner). |
| Data and reporting | New or changed data, events and reports, and what happens to existing records. `None.` if none. |
| Rollout and non-functional needs | Rollout plan, then one row per need (scale, response time, security, personal data, audit, monitoring, feature flag, rollback). |
| Decisions log | D rows. |
| Engineering questions | EQ rows: how-to-build questions for engineering. Never block. `Decide before build` is `yes` or `no`; Decide by is a person and date, or `—` for `no`. |
| Open items and overrides | `### Open items` and `### Overrides`. |
| Review answers | One row per blocking finding of the last review. Header row only in v1. |

Rules the check enforces (besides contract 6 and 7):
- Every R names a real US; every AC names a real R; every R has at least one AC; every US has at least one R.
- Flows table not empty ⇒ at least one ```mermaid block in `## Flows`.
- With `--final` (Gate 2 entry rule): Status `Ready for gate 2`, no `open` OI row of Kind `guess` or `question` For `owner`.

```format
headings:
- ## Problem and why now
- ## Who it affects and size
- ## Goals, measures and guardrails
- ### Check metrics
- ## Options considered
- ## Scope, out of scope and later
- ## Risk, check metrics, side effects and tradeoffs
- ## User stories
- ## Requirements
- ## Acceptance criteria
- ## Flows
- ## States and lifecycle
- ## Edge cases and failure behaviour
- ## Values, units and terms
- ## Affected surfaces and dependencies
- ### Affected surfaces
- ### Dependencies
- ## Data and reporting
- ## Rollout and non-functional needs
- ## Decisions log
- ## Engineering questions
- ## Open items and overrides
- ### Open items
- ### Overrides
- ## Review answers
tables:
## Who it affects and size => | Who | How many | Expected gain | Source |
## Goals, measures and guardrails => | ID | Metric | Definition | Baseline | Target | Time window | Query |
### Check metrics => | ID | Metric | Why it could move | Query | Baseline | Alarm level |
## Options considered => | Rung | Option | Expected effect on M1 | Risk | Why or why not |
## Risk, check metrics, side effects and tradeoffs => | Area | Rating | Reason |
## User stories => | ID | As a | I want | So that |
## Requirements => | ID | Requirement | User story |
## Acceptance criteria => | ID | Requirement | Kind | Given | When | Then |
## Flows => | ID | Flow | Actors | Trigger | End states |
## Edge cases and failure behaviour => | Case | Requirement | What happens | AC |
## Values, units and terms => | ID | Value or term | Meaning | Unit or allowed values |
### Affected surfaces => | ID | Surface | What changes | Old versions still in use |
### Dependencies => | ID | Team, partner or service | What we need | Owner |
## Data and reporting => | Data | Change | Existing records |
## Rollout and non-functional needs => | Need | Target or reason it does not apply |
## Decisions log => | ID | Decision | Who | Why | Options rejected |
## Engineering questions => | ID | Question | Why it matters | For | Decide before build | Decide by |
### Open items => | ID | Kind | Item | For | Status |
### Overrides => | ID | Finding | Overridden by | Reason | Date |
## Review answers => | Finding | Answer | Evidence | Status |
fields:
- **Status:**
- **Approved concept:**
- **Side:**
- **Risk:**
- **First slice:**
- **Out of scope:**
- **Later:**
- **Side effects:**
- **Tradeoffs:**
steps:
- read-inputs
- stories-requirements
- acceptance-criteria
- flows-states
- edge-cases
- values-terms
- nonfunctional
- scope-bound
- standard-walk
- check
```

