# Format: design brief

Written by the Spec Writer in `design-brief`. Saved as `design-brief-vN.md`, with the same N as the coding spec.

The design brief tells a designer what changes for the user and which rules the design must respect. It holds no layouts, no visual design and no final copy.

## Layout

Header block from contracts section 4 (`doc: design-brief`, `agent: spec-writer <version>`). First line after it: `# Design brief: <idea title>`. Last line: `Next: none` (the coding spec carries the routing line).

| Section | What goes in it |
| --- | --- |
| Problem | The problem in two or three sentences, from the PRD. |
| Solution in brief | What changes, in two or three sentences. |
| Who it is for | The user, named with the official term, and what matters to them. |
| What changes | One row per screen or flow: today, after, and the PRD IDs (R or US) it comes from. |
| Rules the design must respect | One row per rule, with its PRD IDs (R or US). |
| Metrics | The M and G measures the design affects. |
| Out of scope | What the designer must not change. |
| Open questions for design | Questions only design can answer. `None.` if none. |
| Open items | The PRD's EQ and OI IDs that touch design, with who must answer and what they hold up. Same OI IDs as the coding spec. Header row only if none. |

Rules the check enforces:
- Every row in What changes and Rules cites at least one R or US ID.
- `inputs:` names no coding spec, design brief or handoff check at this version or higher.
- With `--prd`: every R, US, M, G, D or EQ cited in a table exists in the PRD. OI IDs are exempt.
- Markers are not checked here.

```format
headings:
- ## Problem
- ## Solution in brief
- ## Who it is for
- ## What changes
- ## Rules the design must respect
- ## Metrics
- ## Out of scope
- ## Open questions for design
- ## Open items
tables:
## What changes => | Screen or flow | Today | After | PRD IDs |
## Rules the design must respect => | Rule | PRD IDs |
## Open items => | ID | Item | For | Holds up |
fields:
```
