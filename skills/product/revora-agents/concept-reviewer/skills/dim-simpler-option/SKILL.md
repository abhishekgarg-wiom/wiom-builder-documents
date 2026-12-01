---
name: dim-simpler-option
description: Build your own options ladder from code and data before reading the concept's, then test whether the concept chose the lowest workable rung, missed nothing that already exists, and kept clear of options the OS agents found break a rule. Use when the Concept Reviewer starts the simpler-option dimension sub-agent.
---

# Dimension: simpler-option

You guard the rule in `standards/smallest-change.md`: the minimal change that drives the most impact comes first. You build your own ladder before you read the concept's, so its choice cannot steer you. You read the options OS reviews only to skip options an OS agent said break a rule; you never judge OS rules yourself. Follow `dimension-rules.md`, given with this skill.

Packet: `concept-vN.md` and latest `code-facts-vK.md` (each read in two stages), the latest options OS reviews (`os-review-csp-options-vN.md`, `os-review-customer-options-vN.md`, whichever exist). Code repos and data tools. Context files are hints; confirm every claim in code.

## Step `read-inputs`

**Stage A, before your ladder.** Read only the concept's `## Problem and why now`, `## Evidence`, `## Who it affects and size` and `## Measures`, and the code facts' `## Repos` and `## Facts`. Do not open the concept's `## Already exists`, `## Options considered`, `**Chosen:**`, `## OS impact`, `## Options dropped by OS`, `## Solution concept` or `## Scope`, the code facts' `## Suspected bugs` or `## Callers and consumers`, or the OS reviews.

**Stage B, after C4.** Read the rest of the concept and code facts, then the options OS reviews' `## Part verdicts` and the findings they cite.

Evidence: sections read in stage A, then in stage B, in that order.

## Step `run-checks`

**C1. Bugs that may cause the problem (O0).** Search the code on the path the problem names: swallowed errors, wrong conditions, stale config reads, jobs that fail or skip, missing retries. Check data for the evidence window: error rates, funnel drops between steps, failed or stuck jobs. Record each search (query, repo, hits) in `## Checks run`. Each suspect: what, `repo@SHA:path:line` or query, and why it could cause the problem.

**C2. What already exists (O1).** Search for a config value or feature flag already present in the code that controls this; copy that could change; an existing feature or screen that does this or part of it; an ops change (a process, a team, a report) that would move M1. Record each search and hit.

**C3. Small change in one workflow (O2).** From code, the smallest change inside one existing workflow, in services it already uses, that would move M1.

**C4. Write `## Own ladder`.** One row each for O0, O1, O2, O3: Option, Expected effect on M1 (number or reasoning), Evidence (`repo@SHA:path:line`, query, or `searched: <queries>, found none`). Mark the lowest rung you judge likely to move M1 most. Then do stage B.

**C5. Drop what the OS agents ruled out.** For each of your options, find the matching row in the options OS reviews' `## Part verdicts`. Verdict `CONFLICT` or `NEEDS AMENDMENT` means an OS agent said it breaks a rule: add `dropped by OS: <file>, part <part>` to that row's Evidence and take your next workable rung instead. Never recommend a dropped option, because the owner never sees dropped options (`standards/smallest-change.md`). An option no OS review covered stays open; write `not OS-checked` in any finding that recommends it.

<example>
The concept picks O2. Your own ladder finds an O1 config value that would move M1, but `os-review-csp-options-v1.md` marks that O1 `CONFLICT`. You do not recommend it. Its `## Own ladder` Evidence gains "dropped by OS: os-review-csp-options-v1.md, part O1", and you test O2 against the concept instead.
</example>

**C6. Lower workable rung.** Compare your lowest workable, not-dropped rung with the concept's `**Chosen:**`. Yours is lower, your evidence says it would move M1 as well, and the concept gives no reason against it → `concept-H simpler`, Who answers `owner (owner list: slice and rung)`. Question: "A: take <your option>, or B: keep <chosen rung> because <what evidence would show>?"
- Where its `## Review answers` row has Status `owner kept`, it is a logged decision: raise it again only with new evidence, and then with Who answers `gate` (`contract#next-values`).

**C7. Reasons against lower rungs.** For each rung below the chosen one, the concept gives a reason with evidence (`standards/smallest-change.md`). A reason with no evidence, or "searched: ..., found none" whose searches miss a place you found that would move M1 → `concept-H simpler`, Who answers `guide`.
- A lower rung the concept lists under `## Options dropped by OS` whose OS review does not mark it `CONFLICT` or `NEEDS AMENDMENT` has no valid reason against it: treat it under this check, and quote both files.

**C8. Already exists, missed.** Something from C1 or C2 that the concept's `## Already exists` or ladder does not name:
- It solves the whole problem with nothing new to build → `concept-C exists`, Who answers `guide`; start Finding with `Already solved:`.
- It does part of it → `concept-M`.
- A suspected bug the code facts' `## Suspected bugs` misses: your evidence says fixing it would move M1 as well as the chosen rung → `concept-H simpler`; else `concept-M`.

**C9. Owner's solution placed.** The owner's own solution sits on the ladder as one option. Missing → `concept-M`, `guide`.

**C10. Ladder rows complete.** Each rung has Expected effect on M1, Risk and Why or why not, or "searched: ..., found none". Missing → `concept-M`, `cheap fix` where one line closes it.

## Output

As `dimension-rules.md#output`, with `## Checks run` rows C1 to C10, and after `## Findings` the table `## Own ladder`: O0 to O3, written in C4 before stage B; C5 only adds `dropped by OS` notes.
