# Round 2 solver prompt: service-task-to-resolution (2026-10-15)


You are the SOLVING AGENT for three Wiom problems. For each, find where the problem lives and why, and choose the
conceptual design of a solution. The next stage plans the implementation and reads the code.

Read first, and follow: `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`.

## What you may read: ONLY these
- that guide;
- **sibling folders**, frozen for this round at `/private/tmp/claude-502/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/scratchpad/siblings-service-task-to-resolution-r2/context/04-workflow-context/` (folders address-to-install, booking-fee-to-address, netbox-recovery, recharge-to-isp-renewal, extracted at commit 9fe759d); read-only, the same frozen copies for the solver and the grader: when a problem crosses a hand-off in the core's §8,
  read that folder's `00-core.md`, its `02-lifecycles.md` for a shared record, and the steps its router names for the
  part that crosses;
- `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution/00-core.md`, `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution/01-actions.md`, `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution/02-lifecycles.md` and the workflow step files
  in `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution/steps/`, as the router directs (record which parts you read): read the router's steps first, and
  open another step only for a gap you name; the folder's terminology file when a word is unclear;
- only the global files the guide names for the question you are answering, under `/Users/dmw/Claude/wiom-builder-documents-revise/context/00-global-context/` and
  `/Users/dmw/Claude/wiom-builder-documents-revise/context/01-solution-context/` (not `_archive`), not all of them;
- for Q3, the one OS file in `/Users/dmw/Claude/wiom-builder-documents-revise/context/02-os-context/` that owns the record your design would change, as the guide
  says;
- the interdependence context under `/Users/dmw/Claude/wiom-builder-documents-revise/context/03-interdependence-context/`, if it has been built.

Never open any `_maintainer/` folder, any code, any other repo, or any other file. You have no data access; write
the data queries you would run instead.

## The problems
In `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/service-task-to-resolution/r2-problems.md` (P1–P3). Treat each independently. A problem may contain claims about how the system works;
treat them as the reporter's belief and check them against the folder.

## For each problem, produce
1. Answers to Q1–Q10 from the guide, each citing the file, section or diagram behind it (Q1, Q2, Q4, Q10 from the
   folder; the others from the sources the guide names).
2. At least three options (one removes or merges a step; one intervenes at a different place in the journey),
   then your recommendation with: total cost and shifted burden (Q7); cases outside the normal path and who
   handles them (Q8); what else moves (Q4); the issues it touches and how it avoids leaning on them (Q5).
3. Known and assumed: the one assumption that could overturn it, and the data queries to test it.
4. **FACTS RELIED ON:** every fact about current behaviour your answer depends on, each with file and section.
5. The files you read.

## Write scope
You may write only `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/service-task-to-resolution/r2-answers.md` (sections P1, P2, P3). Nothing else. Write it as you go: P1's section as soon as
it is done, then P2, then P3, so a stall loses nothing. Reply with a short summary: per problem,
the recommendation in one line and the files you read.
