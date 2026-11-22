# Format: validation review

Written by the Reviewer in `validation-review`. Saved as `validation-review-vN.md`, where N is the version of the solution case it reviews.

The validation review tells Gate 1 whether the solution case holds up. It recommends a verdict, reports four checks, lists findings, and confirms or rejects the small-change proposal. It never rewrites the case and never decides for people.

## Layout

Header block from contracts section 4 (`doc: validation-review`, `agent: reviewer <version>`). First line after it: `# Validation review: <idea title>`. Last line: `Next: guide:fix-case`, `gate-1` or `guide:specify`.

Above the first section, three lines:
- `**Verdict:**` is `go`, `rework` or `stop`.
- `**Reason:**` gives the reason in one or two sentences.
- `**Blockers open:**` is the number of blocker rows still `open`.

| Section | What goes in it |
| --- | --- |
| Checks | Exactly four rows: `Evidence`, `Measure`, `Strategy fit`, `Already exists`. Result is `pass`, `concern` or `fail`, with the evidence for it. |
| Findings | F1, F2 and on. Severity `blocker` or `suggestion`. Section names the place in the solution case. Who answers is `owner`, `engineering manager`, `OS owner` or `gate` (a disputed blocker goes to the gate). Status `open`, `closed`, `disputed` (the owner disagrees, with reason) or `overridden` (a gate overrode it in writing). |
| Small change call | `**Small change:**` is `confirmed`, `rejected` or `not proposed`, then the reason against the six conditions in contracts section 7. |
| Smaller first version | A smaller first version, if the Reviewer sees one. Otherwise `None seen.` |

Rules the check enforces:
- `**Small change:** confirmed` needs verdict `go` and no open blocker.
- `Next: guide:specify` needs `confirmed`. `Next: guide:fix-case` needs an open blocker.
- Verdict `stop` needs `Next: gate-1`.
- `inputs:` names `solution-case-vN.md` with N equal to this file's version, and no newer solution case.
- `**Blockers open:**` matches the table.

```format
headings:
- ## Checks
- ## Findings
- ## Small change call
- ## Smaller first version
tables:
## Checks => | Check | Result | Evidence |
## Findings => | ID | Severity | Section | Evidence | Fix | Who answers | Status |
fields:
- **Verdict:**
- **Reason:**
- **Blockers open:**
- **Small change:**
```
