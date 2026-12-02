# Format: change request for code

Written by the Guide on the small path (`prd-concept` skill, then `prd-resolve-findings`). Saved as `change-request-vN.md`. Goes to the PRD Validator (task `change`) and the OS agents in scope, then to Linear for the receiving team's code owner to sign off, then to the coding agent with the code facts. A coding agent must be able to build it without asking a question.

First line after the header: `# Change request: <idea title>`, then `**Path:** small`, `**Side:**`, `**Risk:** low | medium` (high is never small), `**Code owner:**` (team and person, from code facts or the Repo Finder index).

| Section | What goes in it |
| --- | --- |
| Why | Three lines: the problem, the measure, how we will know it worked. |
| Evidence | E rows with sources (`standards/evidence.md`). |
| Size | Who is affected, how many, expected gain, source of each number. |
| Measures | M rows with query and baseline. |
| OS impact | As in `formats/options.md`: one row per side, with the CF IDs that show it. |
| Options considered | Ladder rows; for a small change usually O0, O1 or O2, with one line on why nothing simpler works. `**Chosen:**` line. |
| Options dropped by OS | As in the concept. Header row only if none. |
| Behaviour today and after | One row per behaviour, with CF IDs for today. |
| Requirements | R rows. |
| Acceptance criteria | AC rows, Given/When/Then, exact values (`standards/prd-standard.md`). |
| Edge cases | One row per case that can happen on the parts the change touches, old app versions that read what changes included, with the outcome and its AC ID, or `none: optional` when that AC would not be essential (`standards/prd-standard.md#essential-ac`). |
| Values and terms | Every value, limit and term, with unit. Meaning says where the value is set in production (config key, table or constant, from code facts) and, for a limit, whether the boundary value is in or out (`600 s is accepted`). |
| Small-change bar | One row per bar item 1 to 7 (`standards/small-change-bar.md`), with evidence. |
| Risk and check metrics | Risk table (Scope, Impact area, Undo), then `### Check metrics` with the CM table. |
| Rollback | `**Rollback:**` the named way back. `**Tests:**` the tests the coding agent adds or changes, each naming the AC it proves. In C4 the coding agent had 7 build questions, among them where a value is set, the exact boundary and which tests to add. |
| Open items | OI rows. At sign-off (`--final`) no `open` row except Kind `default`, and Kind `finding` For `OS owner` whose Item starts `os-parameter:` (the OS owner's sign-off; `contract#ids-and-open-items`, small-path sign-off rule). The `money:` and `rung:` exemption is for Gate 2 only. |
| Review answers | As in the concept. Status is `fixed`, `cut`, `default`, `asked`, `disputed`, `owner kept` or `carried` (`contract#findings`). |

```format
headings:
- ## Why
- ## Evidence
- ## Size
- ## Measures
- ## OS impact
- ## Options considered
- ## Options dropped by OS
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
## OS impact => | Side | In scope | Code fact |
## Options considered => | Rung | Option | Expected effect on M1 | Risk | Why or why not |
## Options dropped by OS => | Rung | Option | OS rule broken | OS review |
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
- **Tests:**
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
