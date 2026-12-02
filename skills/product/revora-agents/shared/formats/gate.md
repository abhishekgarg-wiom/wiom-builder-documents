# Format: gate file

Written by the Guide's `prd-gate-intake` skill from Linear comments. Saved as `gate-<1|2|sign-off>-N.md`: `gate-1-N`, `gate-2-N` or `gate-sign-off-N`. Records what people decided; never decides for them.

First line after the header: `# Gate: <gate> — <idea title>`, then `**Gate:** gate-1 | gate-2 | sign-off`, `**Outcome:**` (gate-1: `go | rework | stop | unclear`; gate-2: `approved | changes asked | stop | unclear`; sign-off: `signed off | changes asked | switch to full | stop | unclear`), `**Decided by:** <names and roles from Linear>`, `**Decided on:** <doc>-vN.md` (the version the gate decided on; reviews of later versions count as after this gate, `contract#loops-and-caps`), `**Linear issue:**`.

| Section | What goes in it |
| --- | --- |
| Decision | The decision in the gate's own words, quoted, with comment links. |
| Answers to open items | One row per open item put to the gate. Answer is `accepted as open`, `decided: <answer>` or `not answered`. |
| Overrides | Each written override, with reason. Header row only if none. |
| What happens next | One line. |

What each outcome allows and which Next it leads to: `contract#ids-and-open-items` (approval rule), `contract#loops-and-caps` and the Guide's `prd-gate-intake` skill.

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
- **Decided on:**
- **Linear issue:**
steps:
- read-comments
- record
- check
```
