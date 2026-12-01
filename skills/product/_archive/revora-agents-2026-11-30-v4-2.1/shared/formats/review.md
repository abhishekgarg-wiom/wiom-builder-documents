# Format: review

Written by the Reviewer after all its dimension sub-agents finish. Saved as `review-<doc>-vN.md`, where `<doc>-vN` is the document reviewed (same N). Merges every dimension file into one findings table. Ends `Next: guide:reviewed`; Revora holds it until the matching OS review exists.

First line: `# Review: <doc>-vN`, then `**Mode:** concept-review | change-review | prd-review`, `**Reviewed:** <doc>-vN.md`, `**Verdict:**`, `**Blocking open:** <number of Critical or High rows with Status open>`.

Verdict values: concept-review `go | rework | stop` (a recommendation to Gate 1; humans decide); change-review `small-ok | switch-to-full | rework` (`switch-to-full` is binding); prd-review `ready | rework`. `go`, `small-ok` and `ready` need `**Blocking open:** 0`; the script checks it.

| Section | What goes in it |
| --- | --- |
| In short | Three to five sentences: is the idea or document sound, the biggest risk, the one thing to fix first. |
| Dimensions | One row per dimension in the mode's list below, with its file. Every dimension runs every time. |
| Findings | Every finding from the dimension files, de-duplicated, renumbered F1 and on, Dimension column kept. Earlier findings carried with their new Status. |
| Overrides carried forward | Every override in the run state, unchanged. Header row only if none. |

Dimension lists (the script checks the Dimensions table against the list for the Mode):

```dimensions
concept-review: evidence-measure-size, strategy, simpler-option, risk-check-metrics, what-else-could-break, completeness
change-review: small-change-bar, evidence-measure-size, strategy, simpler-option, risk-check-metrics, what-else-could-break, requirement-ac-quality, edge-cases
prd-review: completeness, requirement-ac-quality, flows-states, consistency, edge-cases, what-else-could-break, scope-bound, risk-check-metrics, brief-matches-prd
```

```verdicts
concept-review: go, rework, stop
change-review: small-ok, switch-to-full, rework
prd-review: ready, rework
```

```format
headings:
- ## In short
- ## Dimensions
- ## Findings
- ## Overrides carried forward
tables:
## Dimensions => | Dimension | File | Result | Findings |
## Findings => | ID | Severity | Dimension | Where | Finding | Evidence | Why it matters | Question or fix | Who answers | Status |
## Overrides carried forward => | ID | Finding | Overridden by | Reason | Date |
fields:
- **Mode:**
- **Reviewed:**
- **Verdict:**
- **Blocking open:**
steps:
- read-inputs
- run-dimensions
- merge
- verdict
- check
```
