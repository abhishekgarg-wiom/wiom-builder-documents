# Changelog — Solution to Design V1.0

## v1.0 DRAFT — 2026-11-23

Created at Ashish Agrawal's request: a builder for the case where the product team shares a PRD with the solution already decided. No conceptual solution is made. A gate shares the solution workflow first, and nothing else starts until it is confirmed (Gate W). The happy flows are then designed, built in the app and shown as an interactive prototype of the APK's screens until the builder is aligned (Gate F), and only after that every corner case (Gate E).

- New: the Solution to Design Agent (procedure skill), the notebook format, the workflow board, the flow prototype skill.
- New sub-agents: prd-reader-agent, solution-workflow-agent, corner-case-agent, solution-critic-agent (PRD, WORKFLOW and COVERAGE modes).
- New formats: `PRD_TRACE.md`, `SOLUTION_WORKFLOW.md`, `CORNER_CASES.md`, `COVERAGE.md`; checked by `checks/s2dcheck.py` (16 tests on a synthetic fixture).
- Reused, by path, from Wiom Unified Design Builder (C+I) V2.0 at `wiom-tech/wiom-builder-documents` main `e213bb5`: the Implementation Design Agent's lanes on both sides, code-truth, persona-brief and wioms-way.
- Built on the five deviations the CSP Availability R1 run (19–20 Nov 2026) had to record against the V2.0 procedure.
