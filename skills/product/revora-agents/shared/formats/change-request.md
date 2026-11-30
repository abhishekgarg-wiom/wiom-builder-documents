# Format: change request for code

Written by the Guide on the small path. Saved as `change-request-vN.md`. Goes to Linear for the receiving team's code owner to sign off, then to the coding agent with the code facts. A coding agent must be able to build it without asking a question.

First line after the header: `# Change request: <idea title>`, then `**Path:** small`, `**Side:**`, `**Risk:** low | medium` (high is never small), `**Code owner:**` (team and person, from code facts or the Repo Finder index).

| Section | What goes in it |
| --- | --- |
| Why | Three lines: the problem, the measure, how we will know it worked. |
| Evidence | E rows with sources. |
| Size | Who is affected, how many, expected gain, source of each number. |
| Measures | M rows with query and baseline. |
| Options considered | Ladder rows; for a small change usually O0 or O1 or O2, with one line on why nothing simpler works. `**Chosen:**` line. |
| Behaviour today and after | One row per behaviour, with CF IDs for today. |
| Requirements | R rows. |
| Acceptance criteria | AC rows, Given/When/Then, exact values (contract 13). |
| Edge cases | One row per case that can happen (contract 13 list, incl. old app versions), outcome and AC ID. |
| Values and terms | Every value, limit and term, with unit. |
| Small-change bar | One row per bar item 1–7 (contract 11), with evidence. |
| Risk and check metrics | Risk table (Scope, Impact area, Undo), then `### Check metrics` with the CM table. |
| Rollback | `**Rollback:**` the named way back. |
| Open items | OI rows. Must have no `open` row at sign-off. |
| Review answers | As in the concept. |

```format
headings:
- ## Why
- ## Evidence
- ## Size
- ## Measures
- ## Options considered
- ## Behaviour today and after
- ## Requirements
- ## Acceptance criteria
- ## Edge cases
- ## Values and terms
- ## Small-change bar
- ## Risk and check metrics
- ### Check metrics
- ## Rollback
- ## Open items
- ## Review answers
tables:
## Evidence => | ID | Evidence | Source |
## Size => | Who | How many | Expected gain | Source |
## Measures => | ID | Metric | Definition | Baseline | Target | Time window | Query |
## Options considered => | Rung | Option | Expected effect on M1 | Risk | Why or why not |
## Behaviour today and after => | Behaviour | Today | After | Code facts |
## Requirements => | ID | Requirement |
## Acceptance criteria => | ID | Requirement | Kind | Given | When | Then |
## Edge cases => | Case | Requirement | What happens | AC |
## Values and terms => | ID | Value or term | Meaning | Unit or allowed values |
## Small-change bar => | Bar | Holds | Evidence |
## Risk and check metrics => | Area | Rating | Reason |
### Check metrics => | ID | Metric | Why it could move | Query | Baseline | Alarm level |
## Open items => | ID | Kind | Item | For | Status |
## Review answers => | Finding | Answer | Evidence | Status |
fields:
- **Path:**
- **Side:**
- **Risk:**
- **Code owner:**
- **Chosen:**
- **Rollback:**
steps:
- understand
- worth-it
- read-code
- size
- ladder
- risk
- triage
- edge-cases
- small-bar
- check
```
