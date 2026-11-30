# Format: concept

Written by the Guide (`concept` skill, then `resolve-findings`). Saved as `concept-vN.md`. The high level solution concept that goes to Gate 1. Product words only; code facts sit in their own file and are cited by CF ID.

First line after the header: `# Concept: <idea title>`, then `**Path:** full`, `**Side:** csp | customer | both`, `**Risk:** low | medium | high`.

| Section | What goes in it |
| --- | --- |
| Problem and why now | The problem, who has it, why now. |
| Evidence | E rows: what shows the problem is real, each with a source (contract 14). |
| Who it affects and size | People, CSPs and teams the change lands on; how many; expected gain; source of each number. |
| Measures | M rows (success). |
| Already exists | What in code or in flight already does this or part of it, with CF IDs. |
| Options considered | The ladder O0–O3 (contract 9), the owner's solution placed on it, the chosen rung and why each lower rung will not work. `**Chosen:**` line. |
| Solution concept | What changes for whom, in plain words. A Mermaid flow if 3+ steps, a branch, or several actors. |
| Scope | `**First slice:**`, `**Out of scope:**`, `**Later:**`. |
| Risk, check metrics, side effects and tradeoffs | Risk table (scope, impact area, undo), CM rows, side effects from callers, tradeoffs. |
| Open items | OI rows (contract 7). |
| Review answers | One row per finding from the last reviews: how it was answered. Header row only in v1. |

```format
headings:
- ## Problem and why now
- ## Evidence
- ## Who it affects and size
- ## Measures
- ## Already exists
- ## Options considered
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
## Options considered => | Rung | Option | Expected effect on M1 | Risk | Why or why not |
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
- check
```

The risk section holds the risk table (rows `Scope`, `Impact area`, `Undo`), the `**Side effects:**` and `**Tradeoffs:**` lines, then `### Check metrics` with its table.
