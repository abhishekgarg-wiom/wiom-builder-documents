# Format: run state

Written only by the Guide. Saved as `run-state.md` and passed with every handoff. Other agents read it and never change it.

The run state says where the idea is in the flow, which versions are current, how many loops each step has used, and what is open or overridden. It has no front-matter header and no `Next:` line.

## Layout

The first line is `# Run state: <idea title>`. Then six plain lines, in this order:

| Line | Value |
| --- | --- |
| `Linear issue:` | The issue ID Revora passes in the first packet, or `not set`. With `not set`, the Guide never writes `Next: gate-1` or `gate-2`: it writes `Next: blocked: no Linear issue`. |
| `Stage:` | A step name from contracts section 2: Validate, Validation review, Fix case, Gate 1, Specify, PRD review, Fix PRD, Walk-through, Write specs, Handoff check, Gate 2, Change. When parked, the step that waits on the owner. |
| `Size:` | `small`, `not small` or `not decided`. |
| `Latest versions:` | `solution case vN · PRD vN · specs vN`. Write `none` in place of `vN` before the first version exists. |
| `Counters:` | `validation-loops N/2 · gate-1-rework N/1 · prd-loops N/2 · change-requests N/2 · handoff-loops N/2 · gate-2-rounds N/2`. No count may pass its cap. `handoff-loops` counts the current PRD version only; the Guide may set it back to 0 on a new PRD version. |
| `Status:` | `active`, `parked`, `closed` or `approved`. |

| Section | What goes in it |
| --- | --- |
| Open items | OI1 and on: the item, who raised it, who it is for, Status `open`, `closed`, `asked, no reply (1)` or `asked, no reply (2)` (the owner had not answered when Revora woke the Guide again on the same ask; any reply sets it back to `open`). Every `[CLARIFY: ...]` has a row that is not closed. |
| Overrides | OV1 and on: the finding (such as `F3, validation-review-v2`), who overrode it, the reason, the date (YYYY-MM-DD). |

An empty table is the header row only. The check does not read markers in the run state.

```format
headings:
- ## Open items
- ## Overrides
tables:
## Open items => | ID | Item | Raised by | For | Status |
## Overrides => | ID | Finding | Overridden by | Reason | Date |
fields:
- Linear issue:
- Stage:
- Size:
- Latest versions:
- Counters:
- Status:
```
