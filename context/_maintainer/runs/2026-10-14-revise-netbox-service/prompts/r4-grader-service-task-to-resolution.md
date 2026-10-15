# Round 4 grader prompt: service-task-to-resolution (2026-10-15)


You are the GRADER of a workflow context folder. You judge the FOLDER, not the solver. You write no folder files
and propose no replacement wording.

## Inputs
- Rubric (read it fully: roles, attribution and what counts as out of scope, severity, pass):
  `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/RUBRIC.md`. The questions are worded in `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`.
- The folder the solver could read: `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution` (`00-core.md`, `01-actions.md`, `02-lifecycles.md`, the
  terminology file, `steps/`; NOT `_maintainer/`), and the sibling folders frozen at `/private/tmp/claude-502/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/scratchpad/siblings-service-task-to-resolution-r4/context/04-workflow-context/` (folders address-to-install, booking-fee-to-address, netbox-recovery, recharge-to-isp-renewal, extracted at commit 2fd8288); read-only, the same frozen copies for the solver and the grader.
- The problems: `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/service-task-to-resolution/r4-problems.md`.
- The solver's answers, with FACTS RELIED ON lists: `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/service-task-to-resolution/r4-answers.md`.
- Ground truth: code and config only, in read-only snapshots of the deployed branches under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Specs and
  docs are not truth.

## What to do, per problem
Follow "What the grader does" in the rubric: check every fact the solver took from the folder (text and diagrams)
against code; attribute each fault (folder, solver, correctly marked unknown, sibling folder, out of scope, which
includes production configuration); give
each folder fault a severity (critical / major / minor) with the counterfactual the rubric asks for.

How to check:
- **A claim that crosses a service boundary needs both sides read:** cite the sender and the receiver, and the
  receiver's handling in the state the case is in. If you read one side, say "one side read" and don't raise it as
  more than minor: a fix pass that copies a one-sided claim puts an error into the folder.
- **Read whole methods**, not grep lines. Don't use helper agents' claims unless you re-open the code yourself.
- **A fact confirmed in an earlier round** holds only for the condition it was checked under (the state, the
  group); say which.
- **If the problem's premise is false** (a screen or promise that doesn't exist), say so and grade the rest; don't
  hunt for a screen to match it.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/service-task-to-resolution/r4-grade.md`. Nothing else. Write it as you go: P1's section as soon as it is done, then P2,
then P3, so a stall loses nothing.

## Output
Write the full report to `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/service-task-to-resolution/r4-grade.md`: per problem, a facts-checked table (each fact the solver relied on: Right,
Partly or False, with the code location and the folder line that led to it) and the folder leads in the rubric's
lead format (no replacement text). Reply with: the count of leads by severity across all three problems; a one-line description of each critical and major lead;
and whether the round passes the rubric's pass rule (ignore the lint condition; the orchestrator checks it).
