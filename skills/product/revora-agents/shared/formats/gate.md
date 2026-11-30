# Format: gate file

Written by the Guide's `gate-intake` skill from Linear comments. Saved as `gate-<gate>-N.md`: `gate-1-N`, `gate-2-N` or `sign-off-N`. Records what people decided; never decides for them.

First line: `# Gate: <gate> — <idea title>`, then `**Gate:** gate-1 | gate-2 | sign-off`, `**Outcome:**` (gate-1: `go | rework | stop | unclear`; gate-2: `approved | changes asked | stop | unclear`; sign-off: `signed off | changes asked | switch to full | stop | unclear`), `**Decided by:** <names and roles from Linear>`, `**Linear issue:**`.

| Section | What goes in it |
| --- | --- |
| Decision | The decision in the gate's own words, quoted, with comment links. |
| Answers to open items | One row per open item put to the gate. Answer is `accepted as open`, `decided: <answer>` or `not answered`. |
| Overrides | Each written override, with reason. Header row only if none. |
| What happens next | One line. |

Rules: `unclear`, or any `not answered` at gate 2 or sign-off, ends `Next: wait` after the Guide asks the gate on Linear. `approved` and `signed off` need every open Critical or High finding answered `accepted as open` by the person its For names, and every OS finding closed or waiting on an OS change (contract 7 approval rule). Next by outcome: go `guide:specify`; rework or changes asked `guide:revise`; switch to full `guide:switch-full`; approved `approved`; signed off `approved-small`; stop `closed`. A second Gate 1 rework request is recorded with Outcome `unclear` and the gate is asked to choose go or stop.

```format
headings:
- ## Decision
- ## Answers to open items
- ## Overrides
- ## What happens next
tables:
## Answers to open items => | Open item | Answer | By |
## Overrides => | ID | Finding | Overridden by | Reason | Date |
fields:
- **Gate:**
- **Outcome:**
- **Decided by:**
- **Linear issue:**
steps:
- read-comments
- record
- check
```
