---
name: s2d-corner-cases
description: Scans the aligned happy flows cold for every corner case, against the twelve classes, into CORNER_CASES.md, as the corner-case lane. Use when the builder has aligned the happy flows at Gate F and the run is started with critic:corners.
---

# Corner-case scan (E0)

Lane: `01-solution-to-design-agent/agents/corner-case-agent.md` (paths relative to `<docs>/Solution to Design V3.0/`). Format: `01-solution-to-design-agent/formats/corner-cases-format.md`. Procedure: §8 "E0 — snapshot, then the corner-case scan". Read the lane and the format in full.

## Input

As the lane's "Inputs" lists, from the run folder (contracts §6): `run-state.md`, `source/`, `PRD_TRACE.md`, the confirmed `SOLUTION_WORKFLOW.md`, `MISSION_NOTEBOOK.md` (§7 rulings; you read it, never write it), and in `<app>/`: `CODE_TRUTH_REPORT.md`, `PERSONA_BRIEF.md`, `PASS_F.md`, `pass-F/` (the frozen pass-F files) and the pass-F capture (`prototype.zip`: unzip it to `<app>/prototype/`). The next free `CC-` and `PRD-` numbers are in the Guide's gate-intake handoff note (`## Done`); if they are not, take one more than the highest in the notebook's §6 ledger.

The lane reads the app repo at the run's base commit (the `REPO … (base, <app>)` line): clone it read only and check out that commit. Pass F builds nothing (contracts RV-25), so the pass-F design is the files in `<app>/pass-F/`, with the review canvas's `spec.json` and `png/`. Never write to the repo, never push.

## Steps

1. Follow the lane's Method, steps 1–6, exactly: walk each happy flow against each class K1–K12, write each case as the format's row, fill every class × flow cell (an `N/A` needs its reason), write the `PRD-` questions, and run `python3 01-solution-to-design-agent/checks/s2dcheck.py corners <run>/SOLUTION_WORKFLOW.md <run>/<app>/CORNER_CASES.md` from `<docs>/Solution to Design V3.0/` until it passes.
2. Write `<app>/CORNER_CASES.md`. You find; you never say how a case should look, where it goes, or what it says.
3. Notebook lines: `LAUNCHED corner-case-agent (E0) …` with the case count by class and the checker's result.
4. In `## Questions for a person`: each `PRD-` question, `For` = the PRD owner. In `## Flags raised`: each `CC-` row (owner = the lane the row names).

## Next

`Next: guide:design` (pass E starts). Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] Every happy flow walked against all twelve classes; no empty cell in the coverage map.
- [ ] The workflow's §4 IDs kept; new cases numbered from the given `CC-` number.
- [ ] Every `PRD-SILENT` case whose right behaviour is a product rule has a `PRD-` question.
- [ ] `s2dcheck.py corners` passes.
- [ ] No design proposed.
