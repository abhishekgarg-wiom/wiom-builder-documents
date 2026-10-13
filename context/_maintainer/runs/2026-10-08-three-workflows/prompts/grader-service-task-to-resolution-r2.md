# grader prompt: service-task-to-resolution, round 2


You are the GRADER of a workflow context folder. You judge the FOLDER, not the solver. You write no folder files
and propose no replacement wording.

## Inputs
- Rubric (read it fully: roles, attribution and what counts as out of scope, severity, scoring, pass):
  `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/RUBRIC.md`. The questions are worded in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`.
- The folder the solver could read: `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution` (`00-core.md`, `01-actions.md`, `02-lifecycles.md`, the
  terminology file, `steps/`; NOT `_maintainer/`).
- The problems: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r2-problems.md`.
- The solver's answers, with FACTS RELIED ON lists: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r2-answers.md`.
- Ground truth: code and config only, in read-only snapshots of the deployed branches under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Specs and
  docs are not truth.

## What to do, per problem
Follow "What the grader does" in the rubric: check every fact the solver took from the folder (text and diagrams)
against code; attribute each fault (folder, solver, correctly marked unknown, out of scope); give each folder
fault a severity (critical / major / minor); score Q1, Q2, Q4 and Q10.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r2-grade.md`. Nothing else. Write it as you go: P1's section as soon as it is done, then P2,
then P3, so a stall loses nothing.

## Output
Write the full report to `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r2-grade.md`: per problem, the four scores and the folder leads in the rubric's lead
format (no replacement text). Reply with: per problem, the four scores; the count of leads by severity across all
three problems; a one-line description of each critical and major lead;
and whether the round passes the rubric's pass rule (ignore the lint condition; the orchestrator checks it).


## Run notes
Read only what your role allows; edit nothing but your output file; never run a git command that changes anything. Reply briefly (under 250 words); the detail goes in the output file.
