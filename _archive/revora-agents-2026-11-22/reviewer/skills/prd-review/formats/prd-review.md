# Format: PRD review

Written by the Reviewer in `prd-review`. Saved as `prd-review-vN.md`, where N is the version of the PRD it reviews. The OS review is a separate file in its own format. The PRD review may quote marker strings; the check does not read markers here.

The PRD review lists what is missing, unclear, or could break elsewhere. It never rewrites PRD text.

## Layout

Header block from contracts section 4 (`doc: prd-review`, `agent: reviewer <version>`). First line after it: `# PRD review: <idea title>`. Then `**Blockers open:**`, the number of blocker rows still `open`. Last line: `Next: guide:prd-reviewed`. Revora starts the Guide once this review and the OS review for the same PRD version both exist; the Guide then decides between fix-prd and walk-through.

| Section | What goes in it |
| --- | --- |
| Findings | F1 and on. Severity `blocker` or `suggestion`. Check is `completeness`, `clarity`, `what else could break` or `case match`. Section names the PRD section or ID. Evidence says what was found and where. Fix says what would close it. Who answers is `owner`, `engineering manager`, `OS owner` or `gate` (technical blockers go to the engineering manager as open items for Gate 2). Status `open`, `closed`, `disputed` or `overridden`. |
| Overrides carried forward | Every override from earlier gates, copied unchanged: OV ID, finding, who overrode it, reason, date. If there are none, the table is the header row only. |

Rules the check enforces:
- `**Blockers open:**` matches the table.
- `inputs:` names `prd-vN.md` with N equal to this file's version, and no newer PRD.

```format
headings:
- ## Findings
- ## Overrides carried forward
tables:
## Findings => | ID | Severity | Check | Section | Evidence | Fix | Who answers | Status |
## Overrides carried forward => | ID | Finding | Overridden by | Reason | Date |
fields:
- **Blockers open:**
```
