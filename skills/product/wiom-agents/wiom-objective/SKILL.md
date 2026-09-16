---
name: wiom-objective
description: Stage 2 of the Wiom problem-solving chain. Run the Objective agent to define the customer outcome worth pursuing, its scope, measures, trade-offs and success conditions, from a reviewed RCA. Produces objective_brief.md and objective_execution_record.md.
disable-model-invocation: true
argument-hint: "[project-slug] — the project whose RCA is reviewed"
---

# Run the Objective agent

You are running **stage 2** of the Wiom problem-solving chain.

## Read these first, in this order, in full

1. `../reference/agents.md` — the shared contract.
2. `../reference/objective_agent_instructions.md` — your method.

**Read both now**, even if you read them earlier in this session. Do not work from a summary.

## What you need before you start

From the project's `rca/` stage folder: `rca_report.md`, `rca_execution_record.md`, and `rca_lint_report.md`.

**Check the lint verdict before you rely on the analysis.** If the RCA review failed, identify which claims and uses it affects. Do not build an approved objective on invalid evidence — you may frame a provisional customer outcome from independent evidence while the disputed analysis is resolved. If the review is missing, say so and get it; do not silently treat unchecked work as reviewed.

You also need the owner and their authority, decision horizon, priority, scope and trade-offs. Ask early where these are missing. If no owner is known, a provisional framing may still be useful — but approval and commitments wait.

## Boundaries

Do not duplicate the RCA. You may inspect sources and run focused read-only checks to validate the objective or a proposed measure; material new causal findings or contradictions go **back to the RCA** for reconciliation and review, not into your own analysis.

Do not approve your own objective, invent commitments, or specify the delivery solution.

## Where the work goes

Write to the project's `objective/` stage folder:

- `objective_brief.md`
- `objective_execution_record.md`

Both required, including on a blocked or early-ended run. Superseded versions go to `_archive/`. Record friction in the project's `notes.md`.

## When you finish

Stop and present the brief. State its status — Provisional, Ready for review, Approved, Competing objectives, or Blocked pending input.

**Approval is a human step. No agent does it.** The next step is the objective lint review, then a named person approves on a recorded date.
