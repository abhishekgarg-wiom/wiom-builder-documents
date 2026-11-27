---
name: s2d-workflow-critique
description: Checks cold whether SOLUTION_WORKFLOW.md is faithful to the PRD before Gate W·V, as the solution-critic lane in WORKFLOW mode. Use when the run is started with critic:workflow.
---

# Workflow critique (S4b)

Lane: `01-solution-to-design-agent/agents/solution-critic-agent.md`, "Verdicts", "WORKFLOW mode" and "Hard rules" (paths relative to `<docs>/Solution to Design V1.0/`). Procedure: §7 "S4, S4b, S4c". Read the lane in full.

## Input

`run-state.md`, `source/`, `PRD_TRACE.md`, `PRD_CRITIQUE.md`, `SOLUTION_WORKFLOW.md`, earlier `WORKFLOW_CRITIQUE*.md` if any, and from each app folder `CODE_TRUTH_REPORT.md`, `PERSONA_BRIEF.md` and (CSP) `SHIPPED_BASELINE.md`.

## Steps

1. Run WORKFLOW mode exactly as the lane says, items 1–7: nothing invented, nothing dropped, the split, decisions really open, entry points real, extend what ships, and the checker:
   `python3 01-solution-to-design-agent/checks/s2dcheck.py workflow <run>/PRD_TRACE.md <run>/SOLUTION_WORKFLOW.md`, run from `<docs>/Solution to Design V1.0/`.
2. Write `WORKFLOW_CRITIQUE.md` with the lane's header line (`Mode: WORKFLOW · on SOLUTION_WORKFLOW.md v<n>.r<k>`), the verdict (PASS, PUSHBACK or BLOCK), the findings, and the questions for the builder at Gate W·V. An earlier critique: move it to `WORKFLOW_CRITIQUE.<YYYYMMDD-HHMM>.md` first. A critique already there for this exact revision: `Next: blocked: SOLUTION_WORKFLOW.md already critiqued at v<n>.r<k>`.
3. Do not head the report `IN-SESSION` (contracts RV-1).
4. Notebook lines: `LAUNCHED solution-critic-agent (S4b) …` and the verdict.
5. In `## Questions for a person`: the questions for the builder at Gate W·V, `For` = the builder.

## Next

Read `workflow-loops` from the run state.
- `Next: guide:workflow-fix` when the verdict is PUSHBACK or BLOCK and `workflow-loops` is below 2.
- `Next: guide:gate-w` when the verdict is PASS, or `workflow-loops` is 2/2 (each open finding then goes to the builder at Gate W·V, contracts §8).

Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] All seven items checked; the checker's result reported.
- [ ] A `DD-` item the PRD settles is a BLOCK; a silent choice is a PUSHBACK.
- [ ] Every finding cites its evidence; none proposes a design.
- [ ] The route follows `workflow-loops`.
