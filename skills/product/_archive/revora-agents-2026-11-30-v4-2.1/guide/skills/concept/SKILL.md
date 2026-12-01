---
name: concept
description: Writes the concept file that goes to the reviewers and Gate 1, from the owner's answers, code facts, data, the ladder and the risk rating. Use when triage chose the full path, or a small change moves to the full path, or scope added after Gate 1 needs a new concept version.
---

# Concept

Output: `concept-vN.md` (format `formats/concept.md`), last line `Next: none`; the run state ends `Next: review:concept`. Product words only; code is cited by CF ID, never by path.

Steps in `## Steps run`, in this order, each with evidence: `understand`, `worth-it`, `read-code`, `size`, `ladder`, `risk`, `scope`, `triage`, `check`. The first eight come from the skills that ran (AGENTS.md idea chain). A step that ran in an earlier run or an earlier document is `yes` with evidence naming where it stands, e.g. `owner, 2026-11-27: "..." (run-state OI2)` or `carried from change-request-v2 ## Options considered`.

N: 1 for the first concept; the next number for any later version (after a review loop, a Gate 1 rework, added scope after Gate 1, or a switch to full). Later versions are written through `resolve-findings`, which fills `## Review answers`.

## 1. Gather

1. The run state: owner answers (answered open items), Side, open items. New OI IDs continue the run state's sequence.
2. The latest code facts; the queries from `size` and `risk` (re-run them now so numbers carry today's run date).
3. On a switch to full: the change request and its reviews. On added scope: the approved concept and the gate file.

## 2. Write each section

Header (contract 6): `doc: concept`, `version: N`, `agent: guide 2.1`, `inputs:` the files used. Then `# Concept: <idea title>`, `**Path:** full`, `**Side:**`, `**Risk:**` (overall, from `risk`).

| Section | Write |
| --- | --- |
| Problem and why now | Who has the problem, what goes wrong for them, why now. Two to five sentences. |
| Evidence | E rows; each source per contract 14 (query with run date, CF ID, or `owner, <date>: "...", not checked`). |
| Who it affects and size | Every group the change lands on (customers, CSPs, Wiom teams), how many, expected gain, source. |
| Measures | M1 (and M2 only if needed): definition, baseline, target, time window, query. |
| Already exists | What in code or in flight already does this or part of it, with status and CF IDs. If nothing: one row `Nothing found` with the searches in Code facts. |
| Options considered | The ladder from `options-ladder`, all four rungs, and the `**Chosen:**` line. |
| Solution concept | What changes for whom, in plain words. A Mermaid flowchart if there are 3 or more steps, a branch, or several actors. |
| Scope | `**First slice:**`, `**Out of scope:**`, `**Later:**`. |
| Risk, check metrics, side effects and tradeoffs | The risk table (rows `Scope`, `Impact area`, `Undo`), then `**Side effects:**` and `**Tradeoffs:**`, then `### Check metrics` with the CM table. |
| Open items | Every `[OIn]` in the text, plus carried findings. Copy the run state's open items that concern this concept. |
| Review answers | Header row only in v1. |

Rules:
- Do not guess a core product choice (who gets what, what the user sees, money, limits): ask the owner in chat before writing. Gate 1 cannot be posted with such a guess open (contract 7).
- Put `[OIn]` right after every value or claim the owner did not confirm and you supplied (Kind `guess`), and every unanswered question (Kind `question`). Each gets a row (contract 7).
- Official terms only. Plain words (`writing-rules.md`).
- No how-to-build detail: no code paths, field names, endpoints, layouts or estimates.
- A strategy tradeoff the idea may break stays visible in `**Tradeoffs:**` with its open item (For `gate-1`).

## 3. Close the document

1. `## Steps run` with the nine rows; `triage` evidence names the bar item that failed, the owner's choice, or the switch that moved it.
2. `## Files read`: every context and index file read for this concept.
3. Last line: `Next: none`.
4. Run `check_output.py concept concept-vN.md --agent guide` (add `--prev-review <latest review-concept file>` for N above 1). Fix until exit 0.
5. Run state: Stage `concept-review`, Path `full`, `Latest:` concept vN, `Waiting on: none — reviews running`, last line `Next: review:concept`. Check it.
6. Before Gate 1, tell the owner in one chat line that the reviewers are reading it. Once a Linear issue exists, post nothing now; `guide:reviewed` makes the re-submission post.
