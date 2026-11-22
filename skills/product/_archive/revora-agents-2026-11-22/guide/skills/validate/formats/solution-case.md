# Format: solution case

Written by the Guide in `validate` and `fix-findings`. Saved as `solution-case-vN.md`.

The solution case says why the idea is worth building: the problem, the evidence, and how we will know it worked. It holds no requirements, no design and nothing about how to build it. The Guide never gives a verdict here; the Reviewer and Gate 1 do.

## Layout

The file starts with the header block from contracts section 4 (`doc: solution-case`, `agent: guide <version>`). The first line after it is `# Solution case: <idea title>`, with the same title as the header. The last line is `Next: <value>`.

| Section | What goes in it |
| --- | --- |
| Problem and who has it | The problem in the owner's words, made plain, and who has it. A solution dressed as a problem is steered back to the problem. |
| Evidence | One row per evidence item, E1, E2 and on. Tag each `from data` (the agent fetched it and names the source), `from the owner, not checked`, `from a document, not confirmed in code` (a context file says it; the code was not checked), or `not checked: tool unavailable` (the repo or MCP could not be reached). |
| Solution in plain words | What the owner wants to change, in a few sentences. No requirements. |
| Measures | M rows for success measures and at least one G row for the guardrail (the number that must not get worse). Every row fills all six fields: metric, definition, baseline, target, time window, data source. For a G row, Target holds the limit. |
| What exists today | What the code and data show exists now, and what the change touches. Name repos and files. |
| Who it affects | Customers, partners and teams outside the owner's area. |
| Assumptions and risks | A1, A2 and on: what we assume, what happens if it is wrong, how to check it. |
| Size | `**Size:**` is `small` or `not small`, with `**Size reason:**` against the small-change rule (contracts section 7). `**Riskiest assumption:**` names one A ID. |
| Open questions | Points that need an answer, OI1 and on, with who must answer. Every `[CLARIFY: ...]` in the text has an open row here, and the same OI is in the run state. |
| Review answers | One row per blocker from the latest validation review: the finding (`F2, validation-review-v1`), the answer, and Status `fixed`, `owner disagrees` or `open item`. Empty (header row only) in v1. |
| Guesses to confirm | One row for each `⚠️ *AI GENERATED — review*` in the text. Status `open` until the owner confirms or corrects it. |
| Not asked | One row for each `[TBD — not asked]` in the text. Status `open` until answered. |

Rules the check enforces:
- Every cell in a row holds something; write `—` in a cell that has nothing. An empty table is the header row only, never a row of `—`.
- The number of markers in the text equals the number of `open` rows in `## Guesses to confirm`; the same for `[TBD — not asked]` and `## Not asked`.
- Never two markers in one cell.
- Every E, M, G, A or OI ID used in the text exists in its table.
- A `moved to clarify` row in Guesses to confirm or Not asked names its open item ("see OI4"), that OI is in `## Open questions`, and a line of the text holds a `[CLARIFY: ...]` with the same OI ID.

```format
headings:
- ## Problem and who has it
- ## Evidence
- ## Solution in plain words
- ## Measures
- ## What exists today
- ## Who it affects
- ## Assumptions and risks
- ## Size
- ## Open questions
- ## Review answers
- ## Guesses to confirm
- ## Not asked
tables:
## Evidence => | ID | Evidence | Tag | Source |
## Measures => | ID | Metric | Definition | Baseline | Target | Time window | Data source |
## Assumptions and risks => | ID | Assumption or risk | If wrong | How to check |
## Open questions => | ID | Question | For | Status |
## Review answers => | Finding | Answer | Status |
## Guesses to confirm => | Where | Guess | Basis | Status |
## Not asked => | Where | Question | Status |
fields:
- **Size:**
- **Size reason:**
- **Riskiest assumption:**
```
