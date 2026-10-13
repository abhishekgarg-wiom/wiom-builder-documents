# Diagnosis analyst: the test harness

Read `analyst-common.md` in this folder first and follow it. Your subject is the TEST, not one folder: the problem
authors (Sonnet), solvers (Opus) and graders (Opus) across all three folders' rounds (10 rounds in all), with the
netbox-recovery era's rounds (`era=netbox` rows in `agents.tsv`, roles grader, solver, problem-author or "other")
as a contrast, since that folder passed. The rubric is `git show ee14b87:skills/product/workflow-context/RUBRIC.md`;
the role prompts are `RUN/prompts/{problem-author,solver,grader}-<slug>-rN.md`.

## Your task
Write `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/diagnosis/harness.md`:

1. **Problems:** for each of the 30 problems, one row: `folder-round-P | voice (actor) | what it is about | surface it
   leads into (app, Wiom Hub, server, seam with another folder) | did it state its own cause? | was the answer in
   the folder, another folder, or nowhere?`. Then: are problem authors drifting towards app-detail or seam problems
   round by round, and why (the prior-problems rule, the voice rotation, the profile)?
2. **Grading calibration:** for every critical and major lead in every round, apply `RUBRIC.md` yourself: does the
   missing or wrong fact change the solver's recommended design or its Q1/Q2/Q4/Q10 answer? Give your own severity
   next to the grader's. Show where graders were inconsistent with each other or with the rubric.
3. **Convergence:** per round, how many failing leads came from surfaces no earlier round touched. Is this test
   expected to converge on a folder of this breadth? What would make it converge without letting real gaps through
   (for example a fixed question bank, design-change test for severity, scoring only the router's steps)?
4. **Grader method:** what graders read (tool calls 76–114; some spawned helpers); whether each lead's code claim
   is right (spot-check at least five leads in the code snapshot); leads that were wrong.
5. **Solvers:** did they follow the router (files read: 1 to 23)? Did reading more lead to better answers? Which
   failures came from a fact the folder had but the solver didn't reach? Which needed another folder?
6. **Problem authors (Sonnet):** quality of problems; would another model or a different brief do better?
7. **Hypotheses H4, H5 (yours), and anything the others reveal about the harness.**
8. **Candidate changes** to the rubric and the three role prompts, including what to remove, each tied to evidence.
