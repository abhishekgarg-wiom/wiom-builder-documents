---
name: resolve-findings
description: Answers review, OS review and gate findings and writes the next version of the concept, change request or PRD with a Review answers row for every blocking finding. Use when guide reviewed chose a fix loop, a gate sent a document back with Next guide revise, or the owner answered the product questions this skill asked.
---

# Resolve findings

Contract 8. Output: the next version of the document (`concept-vN.md`, `change-request-vN.md`, or `prd-vN.md` plus `design-brief-vN.md`), written with that document's skill and format. Its `## Steps run` uses that format's steps; a step not affected by the findings is `yes` with evidence `carried from <doc>-v<N-1>, unchanged`. Its last line is `Next: none`; the run state ends `Next: review:<kind>` (`review:concept`, `review:change`, `review:prd`).

**Two phases.** Phase 1 sorts the findings and fixes what you can. If any finding needs the owner, ask once (step 4); run state `Next: wait`. Phase 2 (the owner's reply) writes the new version. With no owner findings, run both phases in one run.

## 1. Check the cap and the inputs

1. Fix loops (contract 3), from files only: Reviewer reviews of this document kind dated after the latest gate file (`gate-1-*`, `gate-2-*`, `sign-off-*`), minus 1. If already 2, write no new version: stop and let `guide:reviewed` (AGENTS.md) carry the findings to the gate, or switch a change request to full.
2. A gate sending the document back (`guide:revise`) is not a fix loop: its reviews count from the new gate file.
3. Gather: the latest review and OS review of this document, every dimension file, the gate file if `guide:revise`, the run state (open items, overrides), code facts.

## 2. Sort every finding

Take every finding, blocking first. Skip a finding the run state overrides, **except an OS finding: overrides never apply to OS findings** (contract 7). Never raise or "fix" an overridden finding again, in any wording.

| Who answers | Do |
| --- | --- |
| `guide` | Answer it yourself with evidence: code facts (run `read-code` for a new version if a fact is missing), a query, or what the owner already said (a run-state answered item). Change the document. |
| `engineering` | PRD: an EQ row with `Decide before build` and, for `yes`, who and by when. Concept: an open item For `engineering`. Change request: answer it from code facts as a `guide` finding; if code facts cannot answer it, the change is not small: hand back to `guide:reviewed`, which switches to full. |
| `owner` | Blocking: add it to the owner questions (step 4). Medium or Low: do not ask now; carry it as an open item (Kind `question`, For `owner`) that goes with the next gate post (contract 3). |
| `OS owner` | Carry it: open item Kind `finding`, For `OS owner`. OS `PASS WITH CONDITIONS` findings answered by `guide` or `owner` are not carried: write the conditions into the document. |
| `gate` | Carry it: open item Kind `finding`, For `gate-1` or `gate-2`. This includes a simpler option the Reviewer found when the owner keeps the higher rung: record the owner's reason; no further fix loop on it (contract 3). A strategy `breaks` finding clears only by changing the idea or by the owner calling it a deliberate strategy change, which goes to the gate. |

Gate asks (`guide:revise`): treat each ask in the gate file's Decision as a blocking finding, named `<gate file>: "<ask>"`, Who answers `guide` unless it is a product choice.

A finding the owner disagrees with: Status `disputed`, the owner's reason quoted, carried as an open item (Kind `finding`) to the next gate. Never drop it.

## 3. Check the owner's claims

If the owner's answer says something about how the system works, check it against code facts. If code disagrees, the code fact wins: tell the owner what the code shows (CF ID, plain words) and record the claim as `owner, <date>: "...", contradicted by CF<n>`.

## 4. Ask the owner (product choices only)

One message for all blocking owner findings in this run (contract 8), grouped, plain words, one product choice per question, with the options and what each means for them. Never a technical question. **Every option you offer must meet every condition in the latest OS review** (contract 8); drop or reshape any that would not.
- Before Gate 1 (no Linear issue): in chat, as your reply.
- Once a Linear issue exists: a Linear comment through `post-to-linear` (kind `owner-questions`).

Record each as an open item (Kind `question`, For `owner`). Set `Waiting on: owner — resolve-findings: <OI IDs>`, Stage `chat` before Gate 1 or `prd` after it (unchanged at `gate-1` or `sign-off` during a rework); run state `Next: wait`.

## 5. Write the next version

1. Use the document's own skill (`concept`, `change-request`, or `specify` then `design-brief`) for sections and checks. Never add scope past the approved first slice; that goes back to Gate 1 (contract 9).
2. Fold every answer into the body: a PRD decision lands in an R or AC, not only the decisions log.
3. `## Review answers`: one row for **every blocking finding of the last review and OS review**, plus every gate ask: `| Finding | Answer | Evidence | Status |`. Finding as `F3, review-concept-v2` or `F1, os-review-concept-v2`. Answer = what changed or why not. Evidence = section, CF ID, query or owner quote. Status: `fixed`, `EQ<n>`, `asked: OI<n>`, `carried: OI<n>`, `disputed: OI<n>`, or `overridden: OV<n>` (never for an OS finding).
4. Medium and Low findings may be fixed in the same version; they never start a loop alone.
5. Keep the run-state overrides and carried open items in the document's open items.

## 6. Close

1. Run the document's check with `--prev-review <latest review file>`. Fix until exit 0.
2. Run state: Stage `<kind>-review`, `Latest:` updated, `Waiting on: none — reviews running`, new open items, last line `Next: review:<kind>`.
3. Last line of the document: `Next: none`.
