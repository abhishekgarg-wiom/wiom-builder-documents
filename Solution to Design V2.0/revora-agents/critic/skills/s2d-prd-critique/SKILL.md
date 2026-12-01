---
name: s2d-prd-critique
description: Checks cold whether the PRD is designable for an app and whether PRD_TRACE.md is faithful to it, as the solution-critic lane in PRD mode. Use when the run is started with critic:prd.
---

# PRD critique (S1b)

Lane: `01-solution-to-design-agent/agents/solution-critic-agent.md`, "Verdicts", "PRD mode" and "Hard rules" (paths relative to `<docs>/Solution to Design V2.0/`). Procedure: §7 "S1, S1b". Read the lane in full: it is your instructions.

## Input

`run-state.md`, `source/` (the PRD of record and its companions), `PRD_TRACE.md`, earlier `PRD_CRITIQUE*.md` if any, the Guide's handoff note.

## Steps

1. Run PRD mode exactly as the lane says: the faithful-trace sample, designability, open items. Every finding has its number, what is wrong, the evidence, the owner and the question.
2. Sort the findings into the lane's two lists: **against the trace** (back to the Guide's trace) and **against the PRD** (questions for the PRD owner, each marked with the flows it would block).
3. Write `PRD_CRITIQUE.md` with the lane's header line (`Mode: PRD · on PRD_TRACE.md v<n> · PRD <file> <version>`). A critique already there for the same trace version: `Next: blocked: PRD_TRACE.md already critiqued at v<n>`. An earlier critique of an older version: move it to `PRD_CRITIQUE.<YYYYMMDD-HHMM>.md` first.
4. Do not head the report `IN-SESSION`: you are a separate agent (contracts RV-1).
5. Notebook lines: `LAUNCHED solution-critic-agent (S1b) — in: PRD_TRACE.md v<n>, source/<PRD> — out: PRD_CRITIQUE.md — scope: n/a`, and one line with the verdict.
6. In `## Questions for a person`: every finding against the PRD, `For` = the PRD owner.

## Next

Read `trace-loops` from the run state.
- `Next: guide:trace-fix` when there is at least one finding **against the trace** and `trace-loops` is below 2. In answer mode (the trace's change log says the version answers a `PRD ANSWER` or a new PRD version), `trace-loops` is not read: route trace findings to `guide:trace-fix` up to twice per answer, counted from the trace's change log; after that, they go to the builder at the amendment's Gate W·V.
- Otherwise (PASS; or only PRD findings, which become `PRD-` flags and do not stop the run, procedure §7; or `trace-loops` is 2/2, and open trace findings go to Gate W·V, contracts §8):
  - `Next: guide:today` when the run folder has no `SOLUTION_WORKFLOW.md` yet;
  - `Next: guide:workflow-fix` when `SOLUTION_WORKFLOW.md` exists (an answer-mode trace: the workflow is amended from the changed rows, procedure §11).
- In answer mode, check the changed rows and every row they touch.

Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] At least one row in five sampled, and every `MUST-NOT`, `REFUSED` and `OPEN` row.
- [ ] Every finding cites its evidence and names its owner; none proposes a design.
- [ ] Two lists, trace and PRD; each PRD finding names the flows it would block.
- [ ] The route follows `trace-loops`.
