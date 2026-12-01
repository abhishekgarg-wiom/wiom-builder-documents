---
name: s2d-solution-workflow
description: Writes SOLUTION_WORKFLOW.md, the states, happy flows, known corner cases, screens and open design decisions the PRD asks the app to carry, or its next version after the critic or the builder asks for changes. Use when the run is started with guide:workflow or guide:workflow-fix.
---

# Solution workflow (S4)

Procedure: §7 "S4, S4b, S4c", "S4d, S4e" and "While Gate W·V waits"; §11 (a workflow amendment). Lane: `01-solution-to-design-agent/agents/solution-workflow-agent.md` (paths relative to `<docs>/Solution to Design V2.0/`). Format: `01-solution-to-design-agent/formats/workflow-format.md`.

You apply the solution-workflow lane yourself (contracts RV-1). Read it and the format in full. Its hard rules bind you: never slots, components, copy, motion or code.

## Input

`run-state.md`, `MISSION_NOTEBOOK.md`, `source/`, `PRD_TRACE.md`, `PRD_CRITIQUE.md`, and from each app folder `CODE_TRUTH_REPORT.md`, `PERSONA_BRIEF.md`, and `SHIPPED_BASELINE.md` and `baseline/` from the App Builder (both apps). Fix mode also: the latest `WORKFLOW_CRITIQUE.md`, or the gate reply that asked for the change (`gate-w-turn-<n>.md` and the notebook's ruling lines).

## Steps

1. **Append** the notebook lines of every handoff note written after your own last note (the Builder's baseline, the Critic's).
2. **New workflow.** Write `SOLUTION_WORKFLOW.md` v1 as the lane says. Use the critic's WORKFLOW-mode checks (`01-solution-to-design-agent/agents/solution-critic-agent.md`, "WORKFLOW mode", items 1–7) as your self-check before you hand over.
3. **Fix mode** (`guide:workflow-fix`).
   - Versions follow the workflow format (its header rule, and §5): `n` moves when content changes (`v<n+1>.r0`), `k` when only a record changes (a ruling recorded, a critic answer noted: `v<n>.r<k+1>`). Keep the old file as `SOLUTION_WORKFLOW.<YYYYMMDD-HHMM>.md`.
   - After a critique: answer every PUSHBACK and BLOCK finding in the next version. Add one to `workflow-loops`. Never run a critique fix when `workflow-loops` is 2/2: write a blocked note, `Next: blocked: workflow-loops at cap`.
   - **Amendment mode**: a change asked at Gate W·V that changes a flow, step or screen, a change at Gate F or E that departs from the confirmed workflow, a trace change from a PRD answer or a new PRD version (procedure §11). Write the amendment as a new version, marking in §G what changed and which confirmed parts it touches. It does not count in `workflow-loops`. Gate W·V then confirms the changed part only, with the storyboard screens it touches redrawn.
4. Run, from `<docs>/Solution to Design V2.0/`: `python3 01-solution-to-design-agent/checks/s2dcheck.py workflow <run>/PRD_TRACE.md <run>/SOLUTION_WORKFLOW.md`. Fix until it passes.
5. **DS index** (first version only, per app): `python3 01-solution-to-design-agent/checks/ds_index.py <run>/<app>/DS_INDEX.md` from the same folder. It restates no rule.
6. **Flags.** Every `SW-` flag in the ledger with its owner; every new `PRD-` question posted on Linear to the PRD owner. Log `LAUNCHED solution-workflow-agent (S4)`. **Run state:** `Stage: S4`, `Latest versions: workflow v<n>[.r<k>]`.

## Output and Next

- `SOLUTION_WORKFLOW.md` (next version), `<app>/DS_INDEX.md` (first time), the notebook, the run state.
- **Then, in this same run, apply `skills/s2d-storyboard/SKILL.md` in draw mode** (contracts RV-14): the first storyboard, or the screens this workflow version touches redrawn. That skill writes the run's one handoff note and ends `Next: critic:workflow`. This skill writes no note of its own.

## Self-check

- [ ] Every step, state and screen cites a PRD id, a baseline row or a `DD-` item.
- [ ] Every app-facing trace row is in the trace map.
- [ ] Each happy flow is the path when all goes as the PRD intends; refusals, failures and races are in the corner cases.
- [ ] No `DD-` item for a choice the PRD settles; no silent choice without one.
- [ ] Each happy flow starts at a door the app has today, or a `DD-` item proposes the new door.
- [ ] `s2dcheck.py workflow` passes.
- [ ] In fix mode: every finding answered, or the gate's change made; the counter rule followed.
