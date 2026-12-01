# Format: review

Written by the Concept Reviewer after all its dimension runs finish. Concept stage only. Saved as `review-concept-vN.md`, where `concept-vN` is the concept reviewed (same N). Merges every dimension file into one findings table. Ends `Next: guide:reviewed`; Revora holds it until the matching OS reviews exist.

First line after the header: `# Review: concept-vN`, then `**Mode:** concept-review`, `**Reviewed:** concept-vN.md`, `**Verdict:** go | rework | stop`, `**Blocking open:** <number of Critical or High rows with Status open>`.

Verdicts are a recommendation to Gate 1; people decide (`contract#findings`). `go` needs `**Blocking open:** 0`; the script checks it. `stop` may stand with blocking findings open.

| Section | What goes in it |
| --- | --- |
| In short | Three to five sentences: is the idea sound, the biggest risk, the one thing to fix first. |
| Dimensions | One row per dimension in the list below, with its file. Every dimension runs every time. |
| Findings | Every finding from the dimension files, de-duplicated, renumbered F1 and on, Dimension column kept. Earlier findings carried with their new Status. Rule is the concept rule code from `standards/severity.md#concept-stage` (`concept-H strategy`), optionally followed by ` borderline`; its letter must match the Severity. |
| Overrides carried forward | Every override in the run state, unchanged. Header row only if none. |

```dimensions
concept-review: evidence-measure-size, strategy, simpler-option, risk-check-metrics, what-else-could-break, completeness
```

```verdicts
concept-review: go, rework, stop
```

The header `version:` equals the N of `**Reviewed:**`.

```format
headings:
- ## In short
- ## Dimensions
- ## Findings
- ## Overrides carried forward
tables:
## Dimensions => | Dimension | File | Result | Findings |
## Findings => | ID | Severity | Rule | Dimension | Where | Finding | Evidence | Why it matters | Question or fix | Who answers | Status |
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
