# solver prompt: service-task-to-resolution, round 2


You are the SOLVING AGENT for three Wiom problems. For each, find where the problem lives and why, and choose the
conceptual design of a solution. The next stage plans the implementation and reads the code.

Read first, and follow: `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`.

## What you may read: ONLY these
- that guide;
- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution/00-core.md`, `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution/01-actions.md`, `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution/02-lifecycles.md` and the workflow step files
  in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution/steps/`, as the router directs (record which parts you read); the folder's terminology file when a
  word is unclear;
- the global files the guide's map names, under `/Users/dmw/Claude/wiom-builder-documents/context/00-global-context/` and `/Users/dmw/Claude/wiom-builder-documents/context/01-solution-context/`
  (not `_archive`);
- the interdependence context under `/Users/dmw/Claude/wiom-builder-documents/context/03-interdependence-context/`, if it has been built.

Never open `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution/_maintainer/`, any code, any other repo, or any other file. You have no data access; write
the data queries you would run instead.

## The problems
In `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r2-problems.md` (P1–P3). Treat each independently. A problem may contain claims about how the system works;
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
You may write only `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/service-task-to-resolution/r2-answers.md` (sections P1, P2, P3). Nothing else. Write it as you go: P1's section as soon as
it is done, then P2, then P3, so a stall loses nothing. Reply with a short summary: per problem,
the recommendation in one line and the files you read.


## Run notes
Read only what your role allows; edit nothing but your output file; never run a git command that changes anything. Reply briefly (under 250 words); the detail goes in the output file.
