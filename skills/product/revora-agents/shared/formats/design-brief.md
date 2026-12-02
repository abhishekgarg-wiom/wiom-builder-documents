# Format: design brief

Written by the Guide alongside the PRD (`prd-specify` skill). Saved as `design-brief-vN.md`, same N as the PRD it matches. Goes to the design agent with the PRD after Gate 2. Says what each screen, message or moment must do, never how it looks.

First line after the header: `# Design brief: <idea title>`, then `**PRD:** prd-vN.md`.

| Section | What goes in it |
| --- | --- |
| Who and when | Users (persona by side), the moment they meet the change. |
| Screens and moments | One row per screen, message or state the user sees; what it must do; PRD IDs. |
| Messages and copy | Exact text the PRD fixes, with V or AC IDs. Copy not fixed by the PRD is marked `[OIn]` for design. |
| States to design | Empty, loading, error, first-time, at-limit, offline, old app version, each tied to an AC or edge case. |
| Must not change | What design must keep as is. |
| Open items | OI rows. |

```format
headings:
- ## Who and when
- ## Screens and moments
- ## Messages and copy
- ## States to design
- ## Must not change
- ## Open items
tables:
## Screens and moments => | Screen or moment | Must do | PRD IDs |
## Messages and copy => | Where | Text | PRD IDs |
## States to design => | State | What the user sees or can do | PRD IDs |
## Open items => | ID | Kind | Item | For | Status |
fields:
- **PRD:**
steps:
- read-prd
- screens
- copy
- states
- check
```
