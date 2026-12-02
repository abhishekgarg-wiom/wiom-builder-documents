---
name: prd-concept
description: Writes the concept for the reviewers and Gate 1, or the change request a coding agent can build from. Use when the options pass is back and the owner has chosen a rung, when a small change moves to the full path, or when scope added after Gate 1 needs a new concept version.
---

# Concept or change request

Outputs: `concept-vN.md` (format `formats/concept.md`, run state `Next: review:concept`) or `change-request-vN.md` (format `formats/change-request.md`, run state `Next: review:change`). Each ends `Next: none`. Steps: the format's list (concept: `understand`, `worth-it`, `read-code`, `size`, `ladder`, `risk`, `scope`, `triage`, `core-decisions`, `check`; change request: `understand`, `worth-it`, `read-code`, `size`, `ladder`, `risk`, `triage`, `edge-cases`, `small-bar`, `check`); steps that ran in an earlier run are `yes` with evidence naming where they stand (for example `owner, 2026-11-27: "..." (run-state OI2)` or `carried from change-request-v2 ## Options considered`).

Later versions are written through `prd-resolve-findings`, which fills `## Review answers`. Here N is 1, or the next number on a switch to full or added scope.

## Triage (`triage`, and `small-bar` on the small path)

Test the seven items of `standards/small-change-bar.md` against the code facts, for the chosen rung (`prd-options` also runs this test on each remaining option before the rung question). Each item needs evidence (searches run, every hit classified, other repos checked); an item with no evidence fails.

- All seven hold and risk is `low` or `medium`: small.
- Any item fails, you are unsure, or risk is `high`: full.
- The owner may ask for the full path when the bar holds; take it and record their words.
- The owner may never move an idea to small when the bar fails. Tell them in plain words which item fails and what it means ("this changes what the customer pays, so a group of reviewers must see it first").
- Never ask the owner to judge a bar item; they are about the system. If item 5 fails only because a product choice is open, that choice is the question.

Write `Path:` in the run state. Evidence: the failing item (full), or `all seven hold: see ## Small-change bar` (small).

## Core decisions (`core-decisions`, concept v1 only)

The five core decisions in `standards/owner-decisions.md#asking`, asked once, here, each as one framed choice with the code facts and OS facts that bear on it.

1. For each, check whether code facts or an earlier answer settle it. If so, it is not a question.
2. A core decision off the owner list becomes a default under `standards/owner-decisions.md#defaults`, with a one-line reason.
3. Ask the rest in one message within the budget in `standards/owner-decisions.md#asking` (read `Owner questions asked:` first). If the rung is still open and the rung plus these exceed one round's budget, the rung went alone (`prd-options`) and these go now, in the next round. If these alone exceed it, ask a full round now and the rest in the round after, still before concept v1. Add each to the count; money items start `money:`. Show the defaults as one list in the same message: "I chose these; reply only to change one."
4. Set Stage `chat`, `Waiting on: owner - prd-concept: <OI IDs>`, run state `Next: wait`. On the reply, write the concept. Unanswered: flagged default, except money and rung, which stay open questions.

Never ask these again in a later version or after Gate 1 unless new code, data, OS or OS-owner evidence appears; name it. In round 2 core choices asked late cost an extra owner round.

Evidence: the OI IDs asked or defaulted.

## Shared sections (concept and change request)

Header per `contract#every-output`: `doc: concept` or `doc: change-request`, `agent: guide <version from the AGENTS.md header>`. Then `**Path:**`, `**Side:**`, `**Risk:**`.

| Section | Write |
| --- | --- |
| Problem / Why | Who has the problem, what goes wrong, why now. The change request: three lines with the measure and how we will know it worked. |
| Evidence | E rows, sources per `standards/evidence.md`. |
| Who it affects and size / Size | Every group it lands on, how many, expected gain, source (from `prd-understand`). |
| Measures | M1 (M2 only if needed): definition, baseline, target, window, query. |
| Already exists | Concept only: what in code or in flight already does part of this, with CF IDs, or `Nothing found` with the searches. |
| OS impact | The table from the options file, updated if the options pass widened `Side:`. |
| Options considered | The ladder rows from `options`, then `**Chosen:**`. |
| Options dropped by OS | One row per dropped option, from the options pass. `None.` when none. |
| Risk and check metrics | Rows `Scope`, `Impact area`, `Undo` from code facts (`standards/smallest-change.md#risk`); a reason with no CF ID is `[OIn]` Kind `guess`. Then `### Check metrics`: from the callers and impact area, each with a query run now and a baseline; an alarm level you cannot set from data is a default. Concept: also `**Side effects:**` (from callers; `none found` only if the callers list is empty for every kind) and `**Tradeoffs:**` (what we give up, any strategy tradeoff it leans on, with its open item for `gate-1`). |
| Open items | Every `[OIn]`, plus carried findings, with run-state IDs. |
| Review answers | Header row only in v1. |

Rules: product words only; code by CF ID, never by path. No how-to-build detail. Conditions from a `PASS WITH CONDITIONS` OS verdict are written in. A `CANNOT DETERMINE` option kept gets an open item For `OS owner`.

## Concept only (`scope`)

- `## Solution concept`: what changes for whom, in plain words. A Mermaid flowchart if there are 3 or more steps, a branch or several actors.
- `## Scope`: `**First slice:**` (the smallest thing that moves M1), `**Out of scope:**` (including what a reader might assume), `**Later:**` (extras, higher rungs, follow-ups). Rules in `standards/smallest-change.md#the-ladder` (scope bound).
- Gate 1 post rule (`contract#ids-and-open-items`): no open `guess` For `owner` on an owner-list item. Ask before writing rather than guess.

## Change request only

The reader is a coding agent with only this file and the code facts. It may name today's behaviour by CF ID.

1. `**Code owner:**` per `contract#linear`: the touched repo's `CODEOWNERS`; else the team of the most frequent recent committers to the touched paths, read by a `prd-read-code` sub-agent from commit history (read only) and recorded in code facts; else `to be named by the reviewers group`. `**Risk:**` is never `high`; if it is, go back to triage.
2. `## Behaviour today and after`: one row per behaviour that changes. Today cites CF IDs; After is exact.
3. Requirements, AC, edge cases and values follow the change-request checks of `standards/prd-standard.md` (those marked "CR: y"), as written for `prd-specify`. Edge cases (`edge-cases`): the V15 list, old app versions from code facts callers.
4. `## Small-change bar`: one row per item 1 to 7, `Holds` `yes`, evidence by CF, search and CM IDs.
5. `**Rollback:**` the named way back, with its CF ID. `**Tests:**` the tests to add or change, each naming its AC. Each value's Meaning says where it is set in production (CF ID) and whether a limit's boundary value is in or out (`formats/change-request.md`).
6. **Build test.** Read the change request as the coding agent would. List every question it would ask (what value, what message, what happens when, which version). Each must be answered in the file. A product choice: ask the owner. A how-to-build gap the code facts cannot answer: the change is not small; go back to triage.
7. Aim for no open items. Questions and guesses must be settled before the sign-off post (`--final`). A default stays `open` and is listed in the post (`contract#ids-and-open-items`); write the default into its requirement or AC as the behaviour, so the coding agent has no question.

## On a switch to the full path (`guide:switch-full`)

Set Path `full`; never move back to small. Carry everything the change request holds and everything the owner said. Run `prd-options` (`## On a switch to the full path`), then `## Core decisions` here (only the core decisions not already answered), then write the concept. `triage` evidence names what moved it: the Validator verdict, the fix-loop cap or the sign-off. Owner questions go in chat, or as Linear comments once an issue exists.

## Scope added after Gate 1

Also used when an OS finding after Gate 1 can only be fixed by changing the approved concept. Write a new concept version holding the addition or change, run state `Next: review:concept`. After review, `prd-resolve-findings` re-submits it to Gate 1 as a Linear comment. This does not use up the Gate 1 rework (`contract#loops-and-caps`). On the new `go`, `prd-specify` writes the next PRD version (not v1) from the new concept; rounds restart from the new gate file.

## Close (`check`)

1. `## Steps run`, `## Files read`, last line `Next: none`.
2. Run `check_output.py <doc> <file> --agent guide`. Above v1, add one `--prev <file>` for each review, validation and OS review of the previous version (never the previous document). Fix until exit 0, at most two fixes (`contract#formats-and-check`).
3. Run state: Stage `concept-review` or `change-review`, `Path:`, `Latest:`, `Waiting on: none - reviews running`, last line `Next: review:concept` or `Next: review:change`. Before any Linear issue exists, tell the owner in one chat line that the reviewers are reading it; after, post nothing now.
