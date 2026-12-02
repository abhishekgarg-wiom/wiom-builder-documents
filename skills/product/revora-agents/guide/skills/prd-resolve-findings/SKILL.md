---
name: prd-resolve-findings
description: Turns the reviews of a concept, change request or PRD into the next version or a gate post. Use when started with guide reviewed on a concept, change request or PRD, when a gate sent a document back with guide revise, or when the owner answers questions this skill asked.
---

# Resolve findings

Output: the next version of the document, written with its own skill and format (`prd-concept` for a concept or change request, `prd-specify` for a PRD and design brief), plus the run state. Steps not touched by the findings are `yes` with evidence `carried from <doc>-v<N-1>, unchanged`.

Findings follow `contract#findings`; levels follow `standards/severity.md`. Counts come from the files in the packet, never from a counter, and restart after the latest gate file (`contract#loops-and-caps`, counting from files).

## Pair check

The packet holds every output the triggering Next value expects for the latest version N (`contract#next-values`): for a concept, `review-concept-vN.md` and one OS review per side in scope; for a change request, `validation-change-request-vN.md` and the OS reviews; for a PRD, `validation-prd-vN.md` after `review:prd`, or `validation-prd-vN-a.md` and `-b.md` after `review:prd-final`, and the OS reviews. If one is missing: `Next: blocked: <file> missing`.

Blocking = Critical or High with Status `open` in any of them, and in a validation also `disputed` (`contract#findings`), less findings the run state overrides. An override never applies to an OS finding.

## Decide (first row that fits)

| Document | Condition | Do | Run state Next |
| --- | --- | --- | --- |
| change request | verdict `full-path` (binding) | Tell the owner why, in plain words. Path `full`. | `guide:switch-full` |
| change request | verdict `simpler-option`, and no `answered` open item holds the owner's choice on this simpler option | One owner question: keep this change, or take the simpler option, with what each means; the Item starts `rung:`. `Waiting on: owner - prd-resolve-findings: <OI>`, Stage unchanged. | `wait` |
| change request | the owner answered the simpler-option question | Keep: log their answer as an `answered` open item and a `## Review answers` row with Status `owner kept`, fix any other findings, write the next version; this counts as a fix loop. Next `review:change`. Simpler: back to `prd-concept` triage at that rung; Next as `prd-concept` sets it (`review:change`, or `review:concept` on the full path, where the concept-stage OS review checks the new rung). | `review:change` or as `prd-concept` sets it |
| change request | blocking open, fix loops below 2, every blocking finding Who answers `guide` or `owner` | Fix. | `review:change` |
| change request | blocking open otherwise, or an OS finding whose Who answers is `OS owner` other than `os-parameter` (`contract#ids-and-open-items`, small-path sign-off rule) | Path `full`. | `guide:switch-full` |
| change request | blocking 0, verdict `small-ok` | `## Last cheap fixes` if any, then `prd-post-to-linear` small-path post. Stage `sign-off`. | `wait` |
| concept | verdict `stop`, owner not yet told | No fix loop. Tell the owner in chat and ask for their view. Stage unchanged, `Waiting on: owner - prd-resolve-findings: stop`. | `wait` |
| concept | verdict `stop`, owner's view recorded | Gate 1 post with the stop recommendation and their view. Stage `gate-1`. | `wait` |
| concept | at least one blocking finding Who answers `guide` or `owner`, no fix loop used yet | Fix those; carry the rest. | `review:concept` |
| concept | otherwise | Gate 1 post rule (`contract#ids-and-open-items`); carry each blocking finding as an open item (Kind `finding`, For `gate-1` or `OS owner`); `prd-post-to-linear` Gate 1 post, or a re-submission comment if the issue exists. Stage `gate-1`. | `wait` |
| PRD | after `review:prd` | Fix every blocking `guide` finding; Medium and Low as `contract#findings` says. A clean v1 goes to its round on v1 itself (`contract#loops-and-caps`). | `review:prd-final` |
| PRD | Gate 2 is due (a round passed, 3 rounds done, or a send-back round done) and the Gate 2 entry rule fails | Ask the owner the open owner items (`## Ask the owner`); unanswered ones follow `standards/owner-decisions.md#asking`. | `wait` |
| PRD | latest round passes | `## Last cheap fixes` if any, then `prd-post-to-linear` Gate 2 post. Stage `gate-2`. | `wait` |
| PRD | after a Gate 2 send-back, its one round done | Gate 2 re-submission with the open findings listed. | `wait` |
| PRD | fewer than 3 `review:prd-final` rounds done | Fix. | `review:prd-final` |
| PRD | 3 rounds done | `## Last cheap fixes` if any, then Gate 2 post with the open findings listed. Stage `gate-2`. | `wait` |

- A "Fix" row first checks for blocking `owner` findings: if any, ask them (`## Ask the owner`), run state `Next: wait`, and write the version on the reply with the row's review Next.
- Fix loops and PRD rounds are counted as `contract#loops-and-caps` says. A round passes by the PRD pass rule there: open or disputed Critical and High count; OS findings whose Who answers is `OS owner` do not stop a pass and go to Gate 2.
- Medium and Low findings alone never start a loop. In any version, fix only those marked `cheap fix` that change no behaviour; carry the rest to the next gate (PRD: `## Carry into solutioning`), because each behaviour change is a new chance to break something (C2).

## Sort every finding

Take every finding, blocking first, from all the files: one root cause found by runs `a` and `b` is one fix, answered under both IDs. Disputed, overridden and OS-owner findings from the last set before the latest gate carry on with the same IDs (`contract#loops-and-caps`, carrying across a gate).

| Who answers | Do |
| --- | --- |
| `guide` | Blocking: fix it in the next version. Medium or Low: only a `cheap fix` that changes no behaviour, else carry it (`contract#findings`). A `cheap fix` is closed without asking anyone. |
| `engineering` | PRD: an EQ row (`Decide before build` yes or no). Concept: an open item For `engineering`. Change request: answer it from code facts; if they cannot, the change is not small (switch to full). |
| `owner` | Blocking: an owner question (`## Ask the owner`). Medium or Low: a default where `standards/owner-decisions.md#defaults` allows, else an open item for the next gate. |
| `OS owner` | Carry as an open item (Kind `finding`, For `OS owner`). On a change request, an `os-parameter` finding is the OS owner's sign-off question at small-path sign-off (its Item starts `os-parameter:`); any other OS-owner finding moves the change to the full path (`contract#ids-and-open-items`). Conditions of a `PASS WITH CONDITIONS` answered by `guide` or `owner` are written into the document instead. A finding that only restates an amendment the OS owner agreed to (B) is `carried` and never starts a round; its open item stays `open` (`standards/prd-standard.md#pending-os-changes`); post Gate 2 once nothing else blocks, with the amendment as a blocking dependency. After Gate 1, a part a new OS finding shows waits on an unagreed OS change leaves the first slice (decisions log, `**Later:**`) unless the OS owner agrees in writing (`standards/prd-standard.md#pending-os-changes`). |
| `gate` | Carry as an open item (Kind `finding`, For `gate-1`, `gate-2`, or `code owner` on the small path). A simpler option the owner declined: record their reason; no further loop. A strategy `breaks` clears only by changing the idea or by the owner calling it a deliberate strategy change. |

A finding the owner disagrees with: Status `disputed`, their reason quoted, carried to the next gate. Never drop it. Never re-raise or "fix" an overridden finding.

### Verify before you fix

Check a finding's claim about the code in code facts, or run `prd-read-code`. If the code says otherwise, answer it with the CF ID and change nothing; mark it `disputed`. In round 2 the Guide followed a reviewer claim that the next review reversed.

The same goes for your own fix or default: before you write one that depends on how code behaves (what a refund changes, which record a status lives in, who can start an action), find that behaviour in code facts or run `prd-read-code`, and cite the CF ID in the `## Review answers` Evidence. In the re-test, a refund fix assumed a refund moves the plan end and a pickup row said a pickup "cannot happen"; code showed both wrong and each became the next round's blocker.

## Fix at the cause (`standards/scope-and-size.md`)

1. **Cut or keep before adding.** First ask whether cutting the part, or keeping today's behaviour, closes the finding and still serves the first slice. Prefer it, unless an owner answer decided that part (`standards/owner-decisions.md#no-reversal`). Log each cut in the decisions log (PRD) or `**Later:**` (concept); cuts are shown at the next gate.
2. **Fix the rule in its home.** Change a rule in its R row, a value in its V row, a case outcome in its edge row, a status change in the transitions table (`standards/prd-standard.md#one-home-for-each-rule`). Then search the PRD (edge rows, decisions-log rows and open-item rows included), every diagram node and the brief for the ID and the old words and numbers; replace any restatement with the ID, and update the AC that test it. In round 2, 7 of 23 engineering Highs came from a fix that changed a rule but not the places that restated it; in C5 it happened again with the last-day count.
2a. **Not this change's bug.** A finding about behaviour the change does not touch, or about an optional AC, is answered `disputed` with `prd-standard.md#bugs-and-todays-behaviour` or `#essential-ac`; change nothing. An "Optional AC to cut" finding is a cheap fix: cut them.
3. **Stop rule** (`contract#loops-and-caps`, counted as it says): if Critical plus High did not fall since the last round, add no new rules this version. Close the rest by a cut or the OS-safe default, and say so in the gate post.
4. On a PRD, re-run the `prd-specify` steps `standard-walk` (on the changed parts) and `size-line`.
5. **Check each added or changed rule** before writing the version: against every other rule in the PRD with a condition on the same figure, screen or state (can both hold at once?), against the quoted words of every owner answer it touches (dates, start points, scope), and for what old app versions do with it. In C2, fix-added rules made 3 of engineering's 10 Critical/High in round 1 and 2 of 8 in round 2.
6. **Owner answers written in this version** are checked against each other, and any finding whose fix would change an answer's effect becomes an owner question (`standards/owner-decisions.md#cannot-build`, `#answers-agree`). A fix that has a new money effect the owner never decided is not an owner question now: write a default and a `money:` open item for Gate 2 (`contract#findings`).
7. **Never add a rule for a Medium or Low finding.** Fix those only by a `cheap fix` that changes no behaviour; else carry them. In C2 round 2 a rule added for a Medium clashed with an older rule and became a Critical.

## Ask the owner (owner-list items only)

One message for all blocking owner findings this run, within the budget in `standards/owner-decisions.md#asking` (read `Owner questions asked:` first). Before sending, check every option against earlier answers and each other (`standards/owner-decisions.md#answers-agree`); an answer code makes impossible goes here too (`#cannot-build`). Every option offered must meet every condition in the latest OS reviews. Never re-ask a logged decision unless the finding names new evidence. Show any new defaults in the same message. Before any Linear issue: in chat. After: a Linear comment through `prd-post-to-linear` (`owner-questions`). Add each to the count; money and rung items start `money:` or `rung:`. Set `Waiting on: owner - prd-resolve-findings: <OI IDs>`, Stage unchanged, run state `Next: wait`. On the reply, record each answer as `contract#ids-and-open-items` says (the chosen option's words, not "all (a)"), then write the version. Unanswered: flagged default, except money and rung.

## Write the next version

1. Use the document's skill for sections and checks. Never add scope past the approved first slice; that goes back to Gate 1 (`prd-concept` skill, `## Scope added after Gate 1`).
2. Fold every answer into the body: a PRD decision lands in an R or AC.
3. `## Review answers`: one row for every blocking finding of the last round (validations, reviews, OS reviews) and every gate ask, one finding ID per row, shaped as the document's format says. Status is one of the values in `contract#findings`. Put the ID the answer created in Answer: an engineering finding turned into `EQ<n>` is `fixed`; an overridden finding is `carried` with its `OV<n>`; an OS-owner finding is `carried` with its `OI<n>`. No size-growth reason is needed.
4. PRD: `## Carry into solutioning` (`| Finding | Severity | Item |`) holds the Medium and Low findings not fixed, each with its ID and one line.
5. Keep run-state overrides and carried open items in the document's open items.

## Last cheap fixes

In the run that writes the Gate 2 post or the small-path post, with no extra run and no review (`contract#loops-and-caps`). You may write one more version holding only `cheap fix` items, the Status line, and (PRD) `## Carry into solutioning` with every other open Medium and Low finding, plus a same-N design brief changed only where a cheap fix touched it.
- After a passed round or `small-ok`: only cheap fixes that change no behaviour.
- After round 3: every open `cheap fix` finding, blocking ones too, each checked as `## Fix at the cause` steps 2 and 5 say. In the re-test the last open High was a one-line fix the round cap left no room for.

Its `## Review answers` gives each applied fix Status `fixed` with `applied, not reviewed` in Answer, and open OS-owner findings Status `carried`. Check it with `--final` (and `--prev` for each file of the last round). The post names the last validated version and lists each fix as `applied, not reviewed`. Without such a version, the last validated version goes as it is.

## A gate sent it back (`guide:revise`)

Read the gate file: Gate 1 rework means the concept; Gate 2 changes asked means the PRD and brief; sign-off changes asked means the change request. Treat each ask as a blocking finding named `<gate file>: "<ask>"`, Who answers `guide` unless it is an owner-list choice. Sort, fix and write the next version as above. Run state `Next: review:concept`, `review:prd-final` or `review:change`. Counts restart from the new gate file; after a Gate 2 send-back, one round, then Gate 2 again. After review, the post is a re-submission comment.

## Close

1. Run the document's check. Add one `--prev <file>` for each review, validation and OS review of the previous version (never the previous document; never on the design brief). On the version for the Gate 2 post or the small-path post, add `--final`. Fix until exit 0, at most two fixes (`contract#formats-and-check`).
2. Run state: Stage and `Waiting on:` as the Decide row sets them (`gate-1`, `gate-2` or `sign-off` after a post; unchanged while the owner is asked); else `concept-review`, `change-review` or `prd-review` with `Waiting on: none - reviews running`. `Latest:` updated; new open items; last line the Next from `## Decide`.
