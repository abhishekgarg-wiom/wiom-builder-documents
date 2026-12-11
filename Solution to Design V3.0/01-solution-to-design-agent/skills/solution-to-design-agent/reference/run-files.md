# Where the files go
> **In plain words** · Where every file of a run is kept.
> - **What you need to do:** nothing. This is the agent's reference file.

Part of the Solution to Design procedure (`01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md`), §5, moved here. Read it only when the router (§6) or a stretch tells you to. Section and rule numbers point into the core file.

All in the working repo, never inside this folder.

```
design-runs/<slug>/
  MISSION_NOTEBOOK.md        the notebook (solution-notebook format)
  source/                    the PRD and its companions, copied unchanged
  PRD_TRACE.md  PRD_CRITIQUE.md
  first_idea.json            S1c: the quick first idea, drawn from the PRD alone before today's app is read (optional, never a gate)
  FIRST_IDEA.html, FIRST_IDEA.md   built from it by the kit: the clickable page, and its listing
  SOLUTION_WORKFLOW.md  WORKFLOW_CRITIQUE.md  SOLUTION_WORKFLOW.html
  storyboard.json  STORYBOARD.md  STORYBOARD.html    S4d, S4e: the storyboard, its listing, its page
  STORYBOARD_REVIEW.md       the builder's marks on the page, read back before each Gate W·V turn
  storyboard/png/            each storyboard screen alone, exported at the lock for Gate F
  <app>/                     one per app the PRD reaches: csp/ or customer/ (the lanes' run dir)
    CODE_TRUTH_REPORT.md  SHIPPED_BASELINE.md  baseline/  PERSONA_BRIEF.md   S2, S3 (per app)
    JOURNEY_MAP.md  SCREEN_HIERARCHY.md  COMPONENT_SPEC.md  MOTION_SPEC.md
    VS_DRAFT.md  SC_DRAFT.md  MODULE_TEMPLATE_DRAFT.md  SLOT_KEY_MAP.md  OUTPUT.md  LOG.md
    visuals/structure/       E6 (pass F has none: the locked storyboard stands in its place)
    PASS_F.md  PASS_E.md     the pass packages
    pass-F/                  at E0: an unchanged copy of every pass-F stage file, frozen
    CORNER_CASES.md          E0
    BUILD_REPORT.E.md  build/   the APK (one build, at E8)
    review-canvas/           F9, Review 2 (spec.json, screens.py, src/, flat/, png/)
    prototype/               E9 (capture, flow.json, page); handoff/ at X1
    WIOMS_WAY_SCORECARD.F.md  WIOMS_WAY_SCORECARD.md  QA_REPORT.md  COVERAGE.md
  SOLUTION_PACKAGE.md        the final package, after X1
  RUN_SCORE.md               X2: the run in numbers, from the gate log (s2dcheck.py score)
  LEARNINGS.md               X2: what the run taught about the agent itself (learning-agent)
```

`<slug>` is short and names the PRD (`csp-availability-r1`). Every lane launch names both the run dir and the app folder, because the notebook and the front files sit one level above the lanes' run dir. What differs by app (the code truth, the baseline, the persona) lives in the app folder, so a PRD for both apps never overwrites one app's file with the other's.
