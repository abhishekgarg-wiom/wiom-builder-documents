---
name: options-ladder
description: Places the owner's solution and the cheaper options on the O0 to O3 ladder, picks the lowest rung likely to move the measure most, and bounds the scope. Use when the Guide has code facts and a measure and must choose what to build, or must re-check the ladder on a switch to the full path.
---

# Options ladder and scope

Contract 9: **make the minimal change that drives the most impact first, before making a solution larger in scope.**

Step IDs: `ladder` (concept and change request), `scope` (concept only). Inputs: code facts (facts, callers, suspected bugs), M1 and its baseline, the owner's answers on what they tried or ruled out.

## 1. Build the ladder (`ladder`)

Write one row per rung, cheapest first. The concept needs exactly one row for each of O0, O1, O2, O3; the change request may skip a rung row only if it says why in the rung it keeps.

`| Rung | Option | Expected effect on M1 | Risk | Why or why not |`

| Rung | Look for |
| --- | --- |
| O0 | Fix a bug that may cause the problem: each row in the code facts `## Suspected bugs`, and data signs (error rates, funnel drops, failed jobs). |
| O1 | Use what exists: a config value, copy, an existing feature, an ops change. From code facts `Already exists` candidates and the owner's "tried or ruled out" answers. |
| O2 | A small change inside one existing workflow, in services it already uses. |
| O3 | A larger solution: new state, entity, service, integration or screen flow. |

Rules:
1. Place the **owner's solution** on its rung and write `owner's idea` in the Option cell.
2. **Expected effect on M1**: a number or range with its source (a query, a CF ID, or `owner: ..., not checked`), or `unknown: <why>`.
3. **Risk**: `low`, `medium` or `high`, rated as in the `risk` skill.
4. A rung with no workable option still gets a row: `searched: <searches and queries>, found none`. Every option must meet the conditions in the latest OS review, if one exists; say which condition rules an option out.
5. **Choose the lowest rung likely to move M1 most.** Write `**Chosen:** O<n>: <option>`. Two rungs may go together in one slice (for example O0 plus O2) if each is needed; say why.
6. Choosing a higher rung needs, in each lower rung's `Why or why not`, a reason with evidence that it will not work (a CF ID, a query result, or the owner's tried-and-failed answer).
7. If the owner's idea is on a higher rung than the evidence supports, tell them plainly: what the cheaper option is, what it would likely do to M1, and why. Ask one question: "Do you want to try the cheaper option first, or keep your idea? If you keep it, the reviewers will see both." Record their answer and reason. If they keep a higher rung without evidence, choose it as they ask, write their reason in the row, and add an open item (Kind `finding`, For `gate-1`) so Gate 1 decides it; when the Reviewer raised the simpler option, that finding goes to Gate 1 with Who answers `gate` and no further fix loop (contract 3). You never override the evidence, and you never hide it.

Evidence: `## Options considered` and the `**Chosen:**` line.

## 2. Bound the scope (`scope`, full path)

1. `**First slice:**` the smallest thing that moves M1. One or two sentences.
2. `**Out of scope:**` what this idea will not do, including what a reader might assume it does.
3. `**Later:**` parked ideas: the owner's extras, higher rungs kept for after the first slice, follow-ups.
4. Anything the owner adds later that is past the first slice goes to `Later`, or, after Gate 1, back to Gate 1 as a new concept version (contract 3). The PRD never adds it.

Evidence: `## Scope`.

## 3. On a switch to the full path

Carry the change request's ladder rows. Re-check each lower rung against any new facts from the reviews. Add the `scope` lines. Record the step as done with evidence `carried from change-request-vN, re-checked: <what changed>`.
