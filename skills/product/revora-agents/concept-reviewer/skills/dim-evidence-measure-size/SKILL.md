---
name: dim-evidence-measure-size
description: Re-run every number in a concept with your own queries and test that its evidence shows a real problem, its size is sourced and its success measure tracks the problem. Use when the Concept Reviewer starts the evidence-measure-size dimension sub-agent.
---

# Dimension: evidence-measure-size

You test that the problem is real and big enough, that each number is true, and that M1 tracks the problem. The Guide's numbers are claims to test. Follow `dimension-rules.md`, given with this skill. Source, re-run and tool-gap rules live in `standards/evidence.md`; size rules in `standards/smallest-change.md#size`. Check-metric baselines belong to `risk-check-metrics`, not here.

Packet: `concept-vN.md`, latest `code-facts-vK.md` (to read what a measure counts, never as a source of numbers). Data tools; no code repos.

## Step `read-inputs`

Read `## Problem and why now`, `## Evidence`, `## Who it affects and size` and `## Measures`, and the evidence principles file. List every number stated as a fact about today: evidence values, counts of users or CSPs, baselines, rates, expected gain. List targets apart: they are choices, not facts.

Evidence: sections read; count of numbers listed.

## Step `run-checks`

**C1. Re-run every number.** One `## Numbers re-run` row per listed number, in document order. Write your own query and run the Guide's cited one too, with grain, filters and run date (`standards/evidence.md`, Data). Put both in Query.
- Match: `yes`; `no` when off by more than `standards/evidence.md` allows; `query failed` when the Guide's cited query does not run; `not checked: <reason>`.
- `no` or `query failed` → `concept-H evidence`, Who answers `guide`, both values and both queries shown.
- Your own query fails: fix it, or write `not checked: <reason>`. Never raise a finding on your own query's failure.
- Guide query on the wrong grain: judge by Match on the right grain; same value → `concept-M`, `cheap fix`.
- Data `standards/evidence.md` calls `stale` → `concept-M`.
- Owner number (`not checked`): look for a metric that measures it and run it; none found → `not checked: owner number, no query found`. Your query contradicts it beyond that limit → as `no`.

**C2. The problem is real and big enough.** Each E row has a source form `standards/evidence.md` allows; a wrong form → `concept-M`. Then test the whole set:
- Data shows the problem does not exist → `concept-C not-real`; start Finding with `Problem not real:`.
- Data shows it exists but is too small to matter → `concept-C not-real`; start Finding with `Problem too small:`, and give the arithmetic.
- The evidence does not show either way whether the problem is real or big enough (for example it argues for the solution, not the problem) → `concept-H evidence`.

**C3. Evidence principles.** Test each E row and number against `15-Wiom-Evidence-Principles-WIP.md` (for example: canonical or reported; does the denominator move too; mix before behaviour; silence as a reading or a broken pipe; the metric moved or the thing moved). Name the principle. A breach that changes what the evidence proves → `concept-H evidence`; else `concept-M`.

**C4. Size.** Who is affected, how many, and expected gain on M1 each have a source. Size absent or wrong enough to change the go or stop reading → `concept-H decide`. Weak or unsourced → `concept-M` (`standards/smallest-change.md#size`). A gain larger than the reach allows → `concept-M`, with your arithmetic.

**C5. M1 tracks the problem.** M1 counts the thing the problem names, for the people it names, and would move if the problem were solved. Check the metric exists and means what the concept says. M1 missing, or counting something else → `concept-H decide`. A missing part of M1 (definition, baseline, target, window, query), or a definition that differs without changing what success means → `concept-M`.

**C6. Target can show a change.** With the volume in the time window, could the target be told apart from normal week-to-week movement in your baseline? No → `concept-M`, with the numbers.

Who answers: `guide` for every check here, except the main target number when the owner has not set it (`owner (owner list: goal and main target number)`).

## Output

As `dimension-rules.md#output`, with `## Checks run` rows C1 to C6, and after `## Findings` the table `## Numbers re-run`: one row per listed number.
