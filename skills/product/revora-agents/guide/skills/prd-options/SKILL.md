---
name: prd-options
description: Writes the options file, the ladder of what could be built with a risk rating per option. Use when the Guide has code facts and a measure and must lay out what could be built, when the options pass comes back with guide reviewed, or on a switch to the full path.
---

# Options

Output: `options-vN.md` (format `formats/options.md`), last line `Next: none`; the run state ends `Next: review:options`. Steps: `understand`, `read-code`, `ladder`, `os-impact`, `check`.

The rule is `standards/smallest-change.md`: the minimal change that drives the most impact first. Why the options pass exists: in round 2, four options the Guide offered on one idea later failed against the OS or the code, each costing a review round.

## Ladder (`ladder`)

One row per rung, O0 to O3, in `## Ladder`: `| Rung | Option | Expected effect on M1 | Risk | Why or why not |`.

| Rung | Look for |
| --- | --- |
| O0 | Each code facts `## Suspected bugs` row of Kind `causes the problem`, and data signs (error rates, funnel drops, failed jobs). |
| O1 | What exists: a config value, copy, an existing feature, an ops change. From code facts and the owner's "tried or ruled out" answer. |
| O2 | A small change inside one existing workflow, in services it already uses. |
| O3 | A larger solution: new state, entity, service, integration or screen flow. |

1. Place the owner's own idea on its rung and write `owner's idea` in the Option cell.
2. Check every option in code before it goes on the ladder: the CF that shows it can work, or a `prd-read-code` run to find out. An option the code rules out gets `Why or why not` with the CF and is not offered.
3. Expected effect on M1: a number or range with its source, or `unknown: <why>`.
4. Risk: `low`, `medium` or `high`, the highest of scope, impact area and undo (`standards/smallest-change.md#risk`), with CF IDs. Never effort.
5. A rung with no workable option says `searched: <searches and queries>, found none`.
6. Mark the recommended rung: the lowest likely to move M1 most. A higher rung needs, in each lower rung's row, evidence it will not work. Two rungs may go together in one slice (for example O0 plus O2) when each is needed; say why.

Evidence: `## Ladder`.

## OS impact (`os-impact`)

Answer the impact test in `standards/os-routing.md#impact-test` from code facts, for every option on the ladder, not only the recommended one. `## OS impact`: `| Side | In scope | Code fact |`, one row for `customer` and one for `csp`. Set `**Side:**` and the run state's `Side:`. When unsure, `both`.

You never read OS rules files. Do not guess whether an option breaks a rule; that is what the options pass is for.

Evidence: `## OS impact`.

## Write and hand off (`check`)

1. `## The ask`: the idea line, the owner's words, M1 and its baseline.
2. `## Open items`: every `[OIn]`, with run-state IDs.
3. Header per `contract#every-output`: `doc: options`, `agent: guide <version from the AGENTS.md header>`. `## Steps run` (`understand` and `read-code` name where they stand), `## Files read`, last line `Next: none`.
4. Run `check_output.py options options-vN.md --agent guide`. Fix until exit 0, at most two fixes (`contract#formats-and-check`).
5. Run state: Stage `options-review`, `Latest:` options vN, `Waiting on: none - options pass running`, last line `Next: review:options`. Tell the owner in one line that you are checking the options against the system rules.

## When the options pass comes back (`guide:reviewed`, doc `options`)

The packet holds one OS review per side in scope, stage `options`, with one Part verdict row per option.

1. **Pair check.** Every OS review the run state's `Side:` expects exists for this options version; else `Next: blocked: <file> missing`.
2. **Other side affected.** A finding "Customer side affected" (or CSP) sets `Side: both`; `Side:` never narrows. Write options vN+1 with the same ladder and the updated `## OS impact`, and end `Next: review:options`, before you ask the rung, so every option the owner sees is cleared by every side. Both sides review vN+1; one quick pass costs less than a concept round. A side added later, at a concept, change or PRD review, is covered by that review's catch-up (`standards/os-routing.md`); on the small path, re-run triage when it is added.
3. **Drop** each option with a part verdict `CONFLICT` or `NEEDS AMENDMENT`. List it for the concept or change request's `## Options dropped by OS`: `| Rung | Option | OS rule broken | OS review |`. The owner never chooses a dropped option.
4. **Keep with a flag** an option whose verdict is `CANNOT DETERMINE`: it goes to the OS owner at Gate 1 (`contract#linear`). Keep an option `PASS WITH CONDITIONS` and write its conditions into the concept or change request.
5. **The owner's own idea dropped.** Tell them in plain words which rule it breaks. Whether to wait for an OS change is on the owner list (`standards/owner-decisions.md#the-owner-list`): ask it as one question in the rung message, with the OS-safe option beside it. If they choose to wait, the idea stays as `**Chosen:**` with the OS finding as an open item (Kind `finding`, For `OS owner`); the concept is written as normal, and approval later waits on the OS change (`contract#ids-and-open-items`, approval rule).
6. **Nothing left.** If every option is dropped, tell the owner plainly, and either rebuild the ladder (new options version, `Next: review:options`) or offer to stop (`Next: closed` on their word).
7. **Triage each remaining option** with the `prd-concept` skill's triage test, so you know which take the small path. Record the result per option; it is not yet the path.
8. **Rung question.** The rung is an owner-list item. Ask it as one question: the remaining options in plain words, the one you recommend and why, what each means for them, and which path each takes. If every remaining option takes the full path and the rung plus the core decisions still open fit in one round's budget (`standards/owner-decisions.md#asking`), ask the core decisions in the same message (`prd-concept`, `## Core decisions`); otherwise ask the rung alone, and the core decisions in the next round. Count each in `Owner questions asked:`; the rung item starts `rung:`.
9. Set Stage `chat`, `Waiting on: owner - prd-concept: <OI IDs>`, run state `Next: wait`. On the reply, `prd-concept` runs.

If only one option remains, it is the recommended rung: tell the owner and go straight to `prd-concept` with no rung question.

Evidence for these choices goes in the concept or change request (`ladder` step: `options-vN.md` plus the OS reviews).

## The owner keeps a higher rung

If the owner's idea sits higher than the evidence supports, tell them plainly what the cheaper option is and what it would likely do to M1. Ask once: "Do you want to try the cheaper option first, or keep your idea? If you keep it, the reviewers will see both." If they keep it, choose it as they ask, write their reason in the row, and add an open item (Kind `finding`, For `gate-1`). You never override the evidence, and you never hide it.

## On a switch to the full path

Carry the change request's ladder rows and dropped options. Re-check each lower rung against new facts from the reviews. Record `ladder` with evidence `carried from change-request-vN, re-checked: <what changed>`. A new options pass is needed only if the ladder gained an option.
