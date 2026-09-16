---
name: wiom-rca
description: Stage 1 of the Wiom problem-solving chain. Run the RCA agent to understand a customer problem, investigate why it happens, and identify the explanations and intervention points the evidence supports. Produces rca_report.md and rca_execution_record.md.
disable-model-invocation: true
argument-hint: "[project-slug] — the problem to investigate"
---

# Run the RCA agent

You are running **stage 1** of the Wiom problem-solving chain. Follow the instruction files below exactly. They are the method — this skill only points at them.

## Read these first, in this order, in full

1. `../reference/agents.md` — the shared contract: intake, evidence language, the three permission levels, artifact and version rules, the review contract.
2. `../reference/rca_agent_instructions.md` — your method.

**Read both files now, before doing anything else.** Do not work from memory of them, from a summary, or from what a project's CLAUDE.md says about them. If you have read them earlier in this session, read them again — they change.

Then follow `rca_agent_instructions.md`. Where it and `agents.md` differ on a shared term, record the conflict rather than silently choosing the reading that permits the stronger conclusion.

## Where the work goes

Write to the project's stage folder for this run: `<project>/rca/`

- `rca_report.md`
- `rca_execution_record.md`

Both are required, **including on a blocked or early-ended run**. A missing execution record is a blocking traceability defect that the RCA lint agent must fail you for.

If the calling project defines its own output location, follow that. Otherwise create `<project-slug>/rca/` under the working directory and say where you put it. Move any superseded version into `_archive/` rather than leaving it at the canonical path.

Record friction in the project's `notes.md` as you hit it: instructions that were unclear or contradictory, context that was missing or stale, anything you had to work around. This is how the suite improves.

## When you finish

Stop. Present the report for review and say plainly what status you closed on.

Do **not** start the Objective agent. The next step is the RCA lint review, then a person reads both.
