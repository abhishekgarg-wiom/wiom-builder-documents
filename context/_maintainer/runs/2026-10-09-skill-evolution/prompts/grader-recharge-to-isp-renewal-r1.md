# grader prompt: recharge-to-isp-renewal, round 1 of the 2026-10-09 run


You are the GRADER of a workflow context folder. You judge the FOLDER, not the solver. You write no folder files
and propose no replacement wording.

## Inputs
- Rubric (read it fully: roles, attribution and what counts as out of scope, severity, pass):
  `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/RUBRIC.md`. The questions are worded in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`.
- The folder the solver could read: `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal` (`00-core.md`, `01-actions.md`, `02-lifecycles.md`, the
  terminology file, `steps/`; NOT `_maintainer/`), and the sibling folders frozen at `/private/tmp/claude-502/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/scratchpad/siblings-r1/context/02-workflow-context` (sibling folders extracted at commit d3cdaeb).
- The problems: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/rounds/recharge-to-isp-renewal/r1-problems.md`.
- The solver's answers, with FACTS RELIED ON lists: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/rounds/recharge-to-isp-renewal/r1-answers.md`.
- Ground truth: code and config only, in read-only snapshots of the deployed branches under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Specs and
  docs are not truth.

## What to do, per problem
Follow "What the grader does" in the rubric: check every fact the solver took from the folder (text and diagrams)
against code; attribute each fault (folder, solver, correctly marked unknown, sibling folder, out of scope); give
each folder fault a severity (critical / major / minor) with the counterfactual the rubric asks for.

How to check:
- **A claim that crosses a service boundary needs both sides read:** cite the sender and the receiver, and the
  receiver's handling in the state the case is in. If you read one side, say "one side read" and don't raise it as
  more than minor. A one-sided grader claim once became a later round's critical after a fix pass copied it.
- **Read whole methods**, not grep lines. Don't use helper agents' claims unless you re-open the code yourself.
- **A fact confirmed in an earlier round** holds only for the condition it was checked under (the state, the
  group); say which.
- **If the problem's premise is false** (a screen or promise that doesn't exist), say so and grade the rest; don't
  hunt for a screen to match it.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/rounds/recharge-to-isp-renewal/r1-grade.md`. Nothing else. Write it as you go: P1's section as soon as it is done, then P2,
then P3, so a stall loses nothing.

## Output
Write the full report to `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/rounds/recharge-to-isp-renewal/r1-grade.md`: per problem, a facts-checked table (each fact the solver relied on: Right,
Partly or False, with the code location and the folder line that led to it) and the folder leads in the rubric's
lead format (no replacement text). Reply with: the count of leads by severity across all three problems; a one-line description of each critical and major lead;
and whether the round passes the rubric's pass rule (ignore the lint condition; the orchestrator checks it).


## This run's extra duties (2026-10-10)
1. **Grade under both rubrics.** First under the current `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/RUBRIC.md` (your main verdict). Then add a section
   "Under the 2026-10-08 rubric": read it with `git -C /Users/dmw/Claude/wiom-builder-documents show ee14b87:skills/product/workflow-context/RUBRIC.md`,
   re-label each lead's severity by its definitions, and say whether the round passes under it.
2. **Tag each critical and major lead by inventory status:** find the interface the lead is about in
   `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal/_maintainer/interfaces/` (you may read that folder; the solver could not) and write one of: `absent` (no
   row for it), `not design-level` (a row ended so), `action row` (a row ended as an action), or `server` (no
   interface involved).
3. **Tag each critical and major lead with a root cause:** E (code nobody opened), U (read and misread), A (known
   but left out), F (a fix pass put it in), S (seam), T (test calibration), using the folder's `_maintainer/sources.md`
   and inventory to judge what was read.


## Run notes
Read only what your role allows; edit nothing but your output file; never run a git command that changes anything; no helper agents. Reply briefly (under 250 words); the detail goes in the output file.
