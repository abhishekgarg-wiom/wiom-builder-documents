# Format: Gate 1 decision

Written by the Guide from the Gate 1 decision comment in Linear. Saved as `gate-1-decision-N.md`, where N is the Gate 1 round (1, or 2 after a rework). The doc type stays `gate-1-decision`.

This file records what the review group decided and how it answered each open blocker, so later steps never depend on reading Linear.

## Layout

Header block from contracts section 4, with `doc: gate-1-decision`, `agent: guide <version>` and `version: N` equal to the round. First line after it: `# Gate 1 decision: <idea title>`. Then:
- `**Decision:**` is `go`, `rework` or `stop`.
- `**Decided by:**` names the people.
- `**Linear comment:**` gives the comment link or ID.

Last line: `Next: guide:specify` (go), `guide:fix-case` (rework) or `closed` (stop). If the gate asks for rework a second time, which is more than allowed, say so in the decision comment section and end `Next: gate-1`: the gate must choose go or stop.

Gate intake writes only this file and the run state. This file's `Next:` starts the next mode in a new run.

| Section | What goes in it |
| --- | --- |
| Decision comment | The gate's comment, quoted word for word. |
| Answers to open blockers | One row per open blocker: the finding (review file and F ID), the gate's answer, whether it is an override (`yes` or `no`), and the reason. Every override is copied to the run state with an `OV<n>` ID. If there is no open blocker, the table is the header row only. |

```format
headings:
- ## Decision comment
- ## Answers to open blockers
tables:
## Answers to open blockers => | Finding | Answer | Override | Reason |
fields:
- **Decision:**
- **Decided by:**
- **Linear comment:**
```
