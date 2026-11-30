# Format: plain summary

Written by the Guide in `walkthrough`. Saved as `plain-summary-vN.md`.

A one-page summary of the PRD for the people at Gate 2, in business words. It says nothing the PRD does not say. It holds no requirement IDs and no technical detail.

## Layout

Header block from contracts section 4 (`doc: plain-summary`, `agent: guide <version>`). First line after it: `# Plain summary: <idea title>`. Last line: `Next: none`. The PRD written in the same run carries the routing `Next:` line.

| Section | What goes in it |
| --- | --- |
| For the gate: decisions and who else this affects | The decisions the gate must know about, and everyone the PRD's `## Who it affects` names outside the owner's area. Always first. |
| What changes for whom | Short bullets: who sees what change. |
| The measure | The success measure and the guardrail, with baseline and target. |
| In and out | What is in scope and what is not. |
| Open items | What is still open for the gate, and who must answer. |

Rules the check enforces:
- At most 600 words below the title (one page).
- No IDs such as R1, US1, EQ1, TC1, D1, OI1, M1 or G1.
- No markers: the walk-through has settled every guess before this is written.

```format
headings:
- ## For the gate: decisions and who else this affects
- ## What changes for whom
- ## The measure
- ## In and out
- ## Open items
tables:
fields:
```
