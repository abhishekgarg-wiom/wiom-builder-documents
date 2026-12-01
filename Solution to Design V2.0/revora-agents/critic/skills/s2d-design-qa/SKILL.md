---
name: s2d-design-qa
description: Checks the finished pass-E package for mechanical conformance against its written doctrine and across stages, as the design-qa lane, and gives SHIP or HOLD in QA_REPORT.md. Use when the run is started with critic:check, after the values check of pass E.
---

# Design QA (E11)

Lanes (paths relative to `<docs>/Solution to Design V2.0/`):
- CSP: `<CSP>/02-implementation-design-agent/agents/design-qa-agent.md`
- Customer: `<CUS>/02-implementation-design-agent/agents/customer-design-qa-agent.md`

Procedure: §4 (the alias table, including design-qa's F-D row under `EXEMPTION (c)`, and override 1), §6 row E11, §8 "E10–E12". Contracts RV-6: no pre-check; you check once, on E9's capture. Read the lane in full: it is your instructions.

## Input

`run-state.md`, `MISSION_NOTEBOOK.md` (read only: the gate log, the ledger, the rulings), `source/`, `PRD_TRACE.md`, `SOLUTION_WORKFLOW.md`, `WORKFLOW_CRITIQUE.md`, the whole `<app>/` folder: `PASS_E.md`, every stage file, `OUTPUT.md`, `LOG.md`, the locked specs, `BUILD_REPORT.E.md`, `WIOMS_WAY_SCORECARD.md`, the prototype capture and its parity report.

## Steps

1. Apply the lane with the alias table. Its F-D check under `EXEMPTION (c)` checks instead: the PRD of record is in `source/` with its SHA-256; the `WORKFLOW CONFIRMED` line quotes the builder's words and is timestamped before the first F-stage launch; the latest `WORKFLOW_CRITIQUE.md` is PASS, or each open finding has a `RULING` line. Its concept checks are N/A.
2. Check the full rules on the pass-E files (override 1: the `N/A — pass E` rows of pass F must all be closed now).
3. Write `<app>/QA_REPORT.md` in the lane's format: SHIP or HOLD, the findings with their severity and the closed authority each cites, the checks run, and what is routed to wioms-way. An earlier report: move it to `QA_REPORT.<YYYYMMDD-HHMM>.md` first.
4. Notebook lines: `LAUNCHED design-qa (E11) …` and the verdict.
5. Go on to `skills/s2d-coverage/SKILL.md` in the same run.

## Self-check

- [ ] Every finding cites a rule from the lane's closed authority list; no taste judgment.
- [ ] The F-D row checked as the alias table says.
- [ ] Every pass-F `N/A — pass E` row is closed or a finding.
- [ ] Reported, never fixed.
