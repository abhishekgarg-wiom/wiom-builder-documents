---
name: wiom-solution
description: Stage 3 of the Wiom problem-solving chain. Run the Solution agent to generate and compare a ladder of interventions, recommend what to learn or deliver, and specify the next actions against an approved objective. Produces solution_spec.md and solution_execution_record.md.
disable-model-invocation: true
argument-hint: "[project-slug] — the project whose objective is approved"
---

# Run the Solution agent

You are running **stage 3** of the Wiom problem-solving chain — the last stage that exists.

## Read these first, in this order, in full

1. `../reference/agents.md` — the shared contract.
2. `../reference/solution_agent_instructions.md` — your method.

**Read both now.** Do not work from a summary, including this skill's.

## What you need before you start

From the project folder: the objective brief, its execution record and its lint report; the RCA report, its execution record and its lint report.

**Check the approval state and both lint verdicts.** Approval of the objective is not permission to deploy anything — see the three permission levels in `agents.md`. Explore freely; a prepared test plan is not permission to run it.

## Boundaries

Do not redo the analysis or reshape the objective to suit a favoured intervention. Do not hide new causal analysis under "current-state mapping" — if you turn up something material, record it as new evidence and send a focused request to the responsible stage, then continue the work it does not block.

Do not attach a number to an impact the evidence does not carry. Keep observed burden, arithmetic decomposition, illustrative scenarios, owner targets, forecasts, materiality thresholds and test decision criteria distinct.

## Where the work goes

Write to the project's `solution/` stage folder:

- `solution_spec.md`
- `solution_execution_record.md`

Both required even when no change is recommended. Superseded versions to `_archive/`. Record friction in the project's `notes.md`.

## When you finish

State overall status — **Ready for decision**, **Partly ready**, or **Blocked pending input** — with readiness and authorization shown separately per option.

**The chain ends here. Deliver the spec and stop.** Later stages (planning, design, coding, QA) have no agents in this suite. Do not improvise them: work produced outside an agent's rules is work nobody can check. The next step is the solution lint review.
