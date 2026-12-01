---
name: s2d-coverage
description: Checks that every app-facing PRD item and every corner case is in the built APK as captured, as the solution-critic lane in COVERAGE mode, and routes the pass-E checks to Gate E or back for fixes. Use when the run is started with critic:check, after design QA.
---

# Coverage (E12) and the pass-E route

Lane: `01-solution-to-design-agent/agents/solution-critic-agent.md`, "Verdicts", "COVERAGE mode" and "Hard rules" (paths relative to `<docs>/Solution to Design V2.0/`). Format: `01-solution-to-design-agent/formats/coverage-format.md`. Procedure: §8 "E10–E12" and "When the gate cannot be reached as things stand". Contracts §8 and RV-6: the **confirm** run only, on E9's capture; `COVERAGE.PRE.md` is not written.

## Input

The run folder (contracts §6). You read: `run-state.md`, `MISSION_NOTEBOOK.md` (read only: §7 and every `RULING` line), `PRD_TRACE.md`, the confirmed `SOLUTION_WORKFLOW.md`, and in the app folder (`now:` in the run state): `CORNER_CASES.md`, `BUILD_REPORT.E.md`, `PASS_E.md`, the prototype capture (unzip `prototype.zip`: `capture/flow.json`, PNGs, UI dumps), and this run's `QA_REPORT.md` and `WIOMS_WAY_SCORECARD.md`.

## Steps

1. Run COVERAGE mode as the lane says: for every app-facing trace row and every `CC-` row, find the capture that shows it and read the dump text; `RULED` only with its `RULING` line; a behaviour in the APK that no PRD item or `DD-` ruling asks for is a finding.
2. Write `<app>/COVERAGE.md` with `flow.json` ids in "Shown in" (an earlier one moved to `COVERAGE.<YYYYMMDD-HHMM>.md` first), then run from `<docs>/Solution to Design V2.0/`:
   `python3 01-solution-to-design-agent/checks/s2dcheck.py coverage <run>/PRD_TRACE.md <run>/<app>/COVERAGE.md <run>/<app>/prototype/capture/flow.json --corners <run>/<app>/CORNER_CASES.md`. Fix your own file until it passes; the verdict is yours.
3. Do not head the report `IN-SESSION` (contracts RV-1).
4. Notebook lines: `LAUNCHED solution-critic-agent (E12) …` and the verdict.
5. **The run's handoff note**, for all three checks: `stages: E10, E11, E12`; all three reports in `## Files written`; each verdict in `## Checks run`; every HOLD finding, coverage finding and open `W-` flag in `## Flags raised` with its owning lane (the PRD owner for a finding only a `PRD-` answer can clear); what only the builder can rule in `## Questions for a person`.

## Next

Read `hold-rounds` from the run state.
- `Next: guide:gate-e` when QA is SHIP and coverage is PASS.
- `Next: guide:gate-e` when every open finding (QA S1, coverage BLOCK or PUSHBACK) can only be cleared by the PRD owner: the Guide parks the run with the HOLD package; this never counts as a hold round (contracts §8).
- `Next: guide:hold` when QA is HOLD, or coverage is BLOCK or PUSHBACK, with at least one finding a lane can fix, and `hold-rounds` is below 2.
- `Next: guide:gate-e` when `hold-rounds` is 2/2 and findings are still open: the Guide puts each to the builder (contracts §8). Gate E itself is asked only on SHIP and PASS.

## Self-check

- [ ] Every app-facing trace row and every `CC-` row has a status from the format.
- [ ] No `RULED` without its `RULING` line.
- [ ] `s2dcheck.py coverage` passes.
- [ ] One handoff note for the three checks; the route follows the verdicts, the owners and `hold-rounds`.
