# Changelog — Solution to Design V1.0

## v1.0.1 DRAFT — 2026-11-23

A cold review of v1.0 against the V2.0 lanes found 24 problems (2 blockers, 6 high). All are fixed:

- **QA would always HOLD (blocker).** The alias table now maps design-qa's F-D check under `EXEMPTION (c)`: the PRD of record, the Gate W confirmation before the first F-stage launch, and the workflow critique, in place of the concept checks. It also maps `STAGE0_CRITIQUE.md`, `CONCEPT_VALUES_CHECK.md`, concept §L/§K and the question bank (N/A).
- **Concept-element IDs unmapped (blocker).** Journey and QA's X10 read the workflow's `HF-` and `S-` ids where they ask for `CE-` ids.
- **Rulings reached no lane.** Every launch now carries notebook §2, §3 and §7 (the workflow of record and every ruling), and the operator writes the workflow's `CONFIRMED` status line on the builder's words.
- **Overrides stated.** Four named overrides of reused lanes (pass scope vs journey R2/R3, the run's branch, per-pass build reports, no final visuals pass) replace "nothing else changes".
- **Gate E always had a way through.** Items no lane can fix (a screen that can't be captured, a case ruled out, a rejected `-AMENDS-F`) are ruled by the builder before Gate E (`RULED` in coverage); a QA S1 only the PRD owner can clear delivers the HOLD package, as in V2.0.
- **Customer side.** The `CHECKPOINTS` and `BELIEF GATE` lines are written at Gate W from the workflow's marked surfaces; no baseline stage (the customer builder has none), so its build check is the package-and-diff check; customer-side spec locks default to Rukmum (decision 11).
- **Two apps.** Code truth, baseline and persona brief are per app; `CC-` and `PRD-` numbers are one series handed out by the operator.
- **Smaller fixes.** Baseline top-ups after F1 and E1 (F1b, E1b); `BUILD_REPORT.F.md` / `.E.md` and a frozen `pass-F/` snapshot at E0; workflow §10 quoted in the pass packages; pass-E copy diffed against pass F (`O-AMENDS-F <key>`); critic trace findings go back to the reader; one start screen for prototype reachability, with push-opened flows walked by hand; pass-F captures shown as compare overlays; X1 before `SOLUTION_PACKAGE.md`; builder-owned `SW-` flags on the Gate W page; gate-log lines aligned (F and E lines name the APK; new `LOCK AUTHORITY`, `APP ORDER`, copy-stage and checkpoint lines); Technician App copy gap declared.
- **Checker.** `CLARIFY` dropped from trace statuses; stories must reach a happy flow; `§F`/`§G` required; `RULED` coverage status; more owner lanes; corner cases from a screen filtered by that screen's app. 20 tests.

## v1.0 DRAFT — 2026-11-23

Created at Ashish Agrawal's request: a builder for the case where the product team shares a PRD with the solution already decided. No conceptual solution is made. A gate shares the solution workflow first, and nothing else starts until it is confirmed (Gate W). The happy flows are then designed, built in the app and shown as an interactive prototype of the APK's screens until the builder is aligned (Gate F), and only after that every corner case (Gate E).

- New: the Solution to Design Agent (procedure skill), the notebook format, the workflow board, the flow prototype skill.
- New sub-agents: prd-reader-agent, solution-workflow-agent, corner-case-agent, solution-critic-agent (PRD, WORKFLOW and COVERAGE modes).
- New formats: `PRD_TRACE.md`, `SOLUTION_WORKFLOW.md`, `CORNER_CASES.md`, `COVERAGE.md`; checked by `checks/s2dcheck.py` (16 tests on a synthetic fixture).
- Reused, by path, from Wiom Unified Design Builder (C+I) V2.0 at `wiom-tech/wiom-builder-documents` main `e213bb5`: the Implementation Design Agent's lanes on both sides, code-truth, persona-brief and wioms-way.
- Built on the five deviations the CSP Availability R1 run (19–20 Nov 2026) had to record against the V2.0 procedure.
