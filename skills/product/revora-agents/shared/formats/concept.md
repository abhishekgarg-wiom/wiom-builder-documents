# Format: concept

Written by the Guide (`prd-concept` skill, then `prd-resolve-findings`). Saved as `concept-vN.md`. The high level solution concept that goes to Gate 1. Product words only; code facts sit in their own file and are cited by CF ID.

First line after the header: `# Concept: <idea title>`, then `**Path:** full`, `**Side:** csp | customer | both`, `**Risk:** low | medium | high`.

| Section | What goes in it |
| --- | --- |
| Problem and why now | The problem, who has it, why now. |
| Evidence | E rows: what shows the problem is real, each with a source (`standards/evidence.md`). |
| Who it affects and size | People, CSPs and teams the change lands on; how many; expected gain; source of each number (`standards/smallest-change.md#size`). |
| Measures | M rows (success). |
| Already exists | What in code or in flight already does this or part of it, with CF IDs. |
| OS impact | As in `formats/options.md`: one row per side, with the CF IDs that show it. Sets `**Side:**`. |
| Options considered | The ladder O0 to O3 (`standards/smallest-change.md#the-ladder`), one row per rung, the owner's solution placed on it, the chosen rung and why each lower rung will not work. `**Chosen:**` line. |
| Options dropped by OS | Each option the OS agents' options pass found breaks an OS rule: the rung, the option, the rule, and the OS review file that says so. Header row only if none. |
| Solution concept | What changes for whom, in plain words. A Mermaid flow if 3+ steps, a branch, or several actors. |
| Scope | `**First slice:**`, `**Out of scope:**`, `**Later:**`. |
| Risk, check metrics, side effects and tradeoffs | Risk table (rows `Scope`, `Impact area`, `Undo`), the `**Side effects:**` and `**Tradeoffs:**` lines, then `### Check metrics` with the CM table (`standards/smallest-change.md#risk`). |
| Open items | OI rows (`contract#ids-and-open-items`). Kind `default` for a Guide default (`standards/owner-decisions.md#defaults`). |
| Review answers | One row per blocking finding of the reviews passed with `--prev`: how it was answered. Finding starts with the ID; add the file name, `F1 (review-concept-v1)`, because IDs repeat across files. Header row only in v1. Status is `fixed`, `cut`, `default`, `asked`, `disputed`, `owner kept` or `carried` (`contract#findings`). |

The `core-decisions` step records the five core owner decisions asked once at concept v1 (`standards/owner-decisions.md#asking`); its evidence names the open items or answers that hold them.

```format
headings:
- ## Problem and why now
- ## Evidence
- ## Who it affects and size
- ## Measures
- ## Already exists
- ## OS impact
- ## Options considered
- ## Options dropped by OS
- ## Solution concept
- ## Scope
- ## Risk, check metrics, side effects and tradeoffs
- ### Check metrics
- ## Open items
- ## Review answers
tables:
## Evidence => | ID | Evidence | Source |
## Who it affects and size => | Who | How many | Expected gain | Source |
## Measures => | ID | Metric | Definition | Baseline | Target | Time window | Query |
## Already exists => | What | Status | Code facts |
## OS impact => | Side | In scope | Code fact |
## Options considered => | Rung | Option | Expected effect on M1 | Risk | Why or why not |
## Options dropped by OS => | Rung | Option | OS rule broken | OS review |
## Risk, check metrics, side effects and tradeoffs => | Area | Rating | Reason |
### Check metrics => | ID | Metric | Why it could move | Query | Baseline | Alarm level |
## Open items => | ID | Kind | Item | For | Status |
## Review answers => | Finding | Answer | Evidence | Status |
fields:
- **Path:**
- **Side:**
- **Risk:**
- **Chosen:**
- **First slice:**
- **Out of scope:**
- **Later:**
- **Side effects:**
- **Tradeoffs:**
steps:
- understand
- worth-it
- read-code
- size
- ladder
- risk
- scope
- triage
- core-decisions
- check
```
