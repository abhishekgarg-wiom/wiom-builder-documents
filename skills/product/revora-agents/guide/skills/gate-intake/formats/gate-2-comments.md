# Format: Gate 2 comments

Written by the Guide from the Gate 2 comments in Linear. Saved as `gate-2-comments-N.md`, where N is the comment round.

This file records one Gate 2 round: the comments, the answers to open items, any overrides, and the outcome.

## Layout

Header block from contracts section 4, with `doc: gate-2-comments`, `agent: guide <version>` and `version: N` equal to the round. First line after it: `# Gate 2 comments: <idea title>`. Then:
- `**Round:**` is `1` or `2`, matching the header version. Round 3 or more with Outcome `comments` means the gate went past its two rounds: the file then ends `Next: gate-2` and asks the gate to approve or stop. An approval or stop can carry any round number.
- `**Outcome:**` is `comments`, `approved` or `stopped`.
- `**Linear comment:**` gives the comment links or IDs.

Last line: `Next: guide:change` (comments), `approved` or `closed` (stopped). Approval needs an answer for every open item in the run state; until then gate intake writes `Next: blocked: gate has not answered every open item`. If the gate comments a third time, which is more than allowed, say so and end `Next: gate-2`: the gate must approve or stop. On approval the run state Status becomes `approved`.

Gate intake writes only this file and the run state. This file's `Next:` starts the next mode in a new run.

| Section | What goes in it |
| --- | --- |
| Comments | One row per comment: who made it, the comment word for word, and the PRD item or spec it touches. |
| Answers to open items | One row per open item the gate answered: the OI ID, the answer, who gave it. On approval: one row for every open item in the run state, with Answer `accepted as open` or `decided: <answer>`. |
| Overrides | One row per blocker the gate overrode: the finding, who overrode it, the reason. Every override is copied to the run state and the PRD with an `OV<n>` ID. An empty table is the header row only. |

```format
headings:
- ## Comments
- ## Answers to open items
- ## Overrides
tables:
## Comments => | From | Comment | Touches |
## Answers to open items => | Open item | Answer | From |
## Overrides => | Finding | Overridden by | Reason |
fields:
- **Round:**
- **Outcome:**
- **Linear comment:**
```
