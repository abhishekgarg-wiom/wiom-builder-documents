---
name: dim-risk-check-metrics
description: Test a concept's risk ratings, check metrics and tradeoffs against code and data, re-running every check-metric query. Use when the Concept Reviewer starts the risk-check-metrics dimension sub-agent.
---

# Dimension: risk-check-metrics

You test the concept's risk table, check metrics and tradeoffs against `standards/smallest-change.md#risk` and `#check-metrics`. Callers, consumers, side effects and named parties belong to `what-else-could-break`; do not raise them here. At PRD stage nobody re-checks these values, so this is their only check. Follow `dimension-rules.md`, given with this skill.

Packet: `concept-vN.md`, latest `code-facts-vK.md`. Code repos and data tools.

## Step `read-inputs`

Read the concept's risk table (rows `Scope`, `Impact area`, `Undo`), `**Risk:**`, `### Check metrics`, `**Tradeoffs:**`, and the sections that say what changes (`## Solution concept`, `## Scope`). Read the code facts' `## Repos` and `## Facts`.

Evidence: sections read.

## Step `run-checks`

For C1 to C4 the test is: would Gate 1 read the idea's risk differently if the rating were right? Yes → `concept-H decide`, Who answers `guide`. No → `concept-M`. A missing reason → `concept-M`, `cheap fix` where code facts already hold it.

**C1. Scope.** From code, list the services, screens, states and data the change touches. Compare with the `Scope` row.

**C2. Impact area.** Does the change touch money, device custody, entitlement, legal meaning, or how many users it reaches? Check in code (what the touched code writes or decides) and data (reach). Compare with the `Impact area` row.

**C3. Undo.** Find in code the config flag, value revert or contained code path the `Undo` row claims. A claimed flag that does not exist, or undo rated easier than the code shows, is a wrong rating.

**C4. Overall.** `**Risk:**` is the highest of the three (`standards/smallest-change.md#risk`). Lower than the highest → `cheap fix`, judged by the test above.

**C5. A check metric for each harm.** For each touched core path (money, service state, the CSP, a device, what the customer sees), is there a CM row that would show harm? Missing → `concept-M`, `guide`. Guardrail levels are Guide work, never `owner` (`standards/owner-decisions.md`).

**C6. Each CM works.** Each CM row has Metric, Why it could move, Query, Baseline and Alarm level. Write your own query and run the cited one too (`standards/evidence.md`, Data).
- The cited query does not run, or your baseline is off the stated one by more than `standards/evidence.md` allows → `concept-H evidence`, `guide`, both values and both queries shown.
- Your own query fails: fix it, or write `not checked: <reason>`.
- Query measures something other than the metric name → `concept-M`.
- Alarm level with no reason, or inside the normal movement of your baseline → `concept-M`.
- Data `standards/evidence.md` calls `stale` → `concept-M`.

**C7. Tradeoffs.** `**Tradeoffs:**` says what we give up. Empty or "none" while your reading shows a cost (a slower path, a lost option, a cost to a CSP) → `concept-M`.

## Output

As `dimension-rules.md#output`, with `## Checks run` rows C1 to C7.
