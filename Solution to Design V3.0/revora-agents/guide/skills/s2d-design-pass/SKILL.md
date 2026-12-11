---
name: s2d-design-pass
description: Runs the design lanes of one pass in order (journey, hierarchy, components, motion, spec drafts, structure frames in pass E, and the on-demand lanes), scoped to the happy flows as the locked storyboard draws them in pass F or the whole solution in pass E, or a fix narrowed to what a gate, a HOLD, an amendment or a base move asks. Use when the run is started with guide:design or guide:hold.
---

# Design pass (F1–F5, E1–E6) and narrowed fixes

Procedure: §4 (the launch block, the alias table, the eight overrides), §6 (the stage table and the on-demand lanes), §7 "Pass F scope", "F1–F5", "The base commit", "Changes asked at Gate F"; §8 "Pass E scope", "E1–E7, Gate L·E", "When the gate cannot be reached as things stand"; §11. The I-procedure's I1–I6 (I6 in pass E only) and Gate L, for the side you are on:
- CSP: `<CSP>/02-implementation-design-agent/skills/implementation-design-agent/SKILL.md`
- Customer: `<CUS>/02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md` (also "The I3→I4 checkpoints" and "The chat-key belief gate")

Paths are relative to `<docs>/Solution to Design V3.0/`. The lane files are in the procedure's §3 Lane Map. You apply each lane yourself, one at a time, from its file read in full (contracts RV-1).

## Input

The run folder (contracts §6). You read: `run-state.md`, `MISSION_NOTEBOOK.md`, `source/`, `PRD_TRACE.md`, the confirmed `SOLUTION_WORKFLOW.md`, the locked storyboard (`STORYBOARD.md`; open `STORYBOARD.html` to see a screen), and the app folder (`now:` in the run state): `PERSONA_BRIEF.md`, `CODE_TRUTH_REPORT.md`, `DS_INDEX.md`, `SHIPPED_BASELINE.md` and `baseline.zip`, and the stage files so far. Pass E also: `<app>/pass-F/`, `<app>/CORNER_CASES.md`. Fix mode also: the gate turn and reply, or the Critic's `QA_REPORT.md`, `COVERAGE.md` and `WIOMS_WAY_SCORECARD*.md`, or the `RULING REPO-BASE` line.

## The launch block

Before each lane, write its launch block into the notebook's `LAUNCHED` line and keep it in front of you while you hold the lane's pen (procedure §4): the run folder and the app folder; the exact input paths; the output contract; the builder folder (`<CSP>` or `<CUS>`); the Boundary Map; that builder's alias table; notebook §2, §3 and §7 (every `DD-` ruling, verbatim: follow the ruling, never the workflow's recommendation where they differ); **the alias table and the overrides of procedure §4**; the pass scope; in pass F, the locked storyboard (override 8); for a lane that mints IDs, the next free `CC-` and `PRD-` numbers.

## Steps: a pass

1. **Append** the notebook lines of every handoff note written after your own last note. Read notebook §4: start at the first stage of this pass for this app that is not DONE.
2. **Scope.** Pass F: the happy flows of the confirmed workflow and only them, as the locked storyboard draws them (override 8), override 1 (states off the path are `N/A — pass E` with their `CC-` id). Each lane formalises the storyboard's screens, their order and each screen's part order, and still checks every rule of its own. A lane whose rules make it differ from the storyboard raises `<its prefix>-DEPARTS-SB <step id>` and the item is asked at once, in chat, with the storyboard screen and the lane's proposal side by side. Pass E: the whole solution; each lane keeps its pass-F decisions unless a corner case cannot be served without changing one, which it flags with `-AMENDS-F`.
3. **Lanes in order**, each as the I-procedure's stage, each gated as there (procedure §7, "F1–F5"): the file exists; its flags are in the ledger; **every flag only the builder can rule is asked before the next lane**, in chat, one item per question, the lane's recommended option first. No reply by the end of the lane: go on with the recommended option, item OPEN and `pending ruling`.
   - F1/E1 journey. Then **F1b/E1b**: shipped screens in `JOURNEY_MAP.md` §2 not yet in `SHIPPED_BASELINE.md` need a capture, from the screenshot repo (override 16). If any: write `<app>/BASELINE_REQUEST.md` (the missing screens, the files that render them, the screenshot flows to look in), and end `Next: builder:baseline`. The Builder returns `guide:design`, and you go on from F2/E2. If none: log `N/A` with the reason.
   - On-demand lanes, as procedure §6 says: attention before F2/E2 for any interrupting surface; comms after attention and before F5/E5; language after F1 when the trace's §3 holds a term the app will show; measurement before E11 when the PRD names a metric or the workflow changes a funnel; ds-steward for any `GAP-` or `ST-`.
   - F2/E2 hierarchy · F3/E3 components (read `DS_INDEX.md` first and, in pass F, each storyboard part's component in the kit's `PARTS.md` as the first guess; then open and cite every skill you rely on) · customer side: the payment-flows and recharge-understanding checkpoints after F3/E3 when the `CHECKPOINTS` line says REQUIRED · F4/E4 motion (wiom-motion §9) · F5/E5 spec drafts (pass E: amendments beside the locked files, never over them) · **F6 is not run**: log `SKIPPED F6 — the locked storyboard stands in its place (override 4)` · E6 structure frames over the whole solution (visual-render, structure pass only: override 4).
4. **Extend the shipped screen, don't replace it** (the I-procedure's rule): a shipped section moved, removed or rebuilt is its own question to the builder, with the baseline capture beside it.
5. **Long passes.** If you are near the end of your working room, finish the lane you are on, log it, and end `Next: guide:design`. The next run starts at the first stage not DONE.
6. **Run state:** `Stage` = the last stage done; `Latest versions: specs <F|E> v<n>` when F5/E5 ran.

## Steps: fix mode

1. **Sort** each finding or change to its owning lane (procedure §7 "Changes asked at Gate F", §8 "When the gate cannot be reached as things stand").
   - **A HOLD** (`guide:hold`): add one to `hold-rounds` first. Never run when it is already 2/2, except for items the builder ruled `RULING HOLD-EXTRA <id>` (contracts §8): then fix only those, and leave the counter at 2. Findings only the PRD owner can clear are not fixed here (contracts §8).
   - **A base move** (`RULING REPO-BASE … move`): apply the code-truth lane to the changed files the run cites, at the new base commit, and update `CODE_TRUTH_REPORT.md`. List the baseline screens those files touch in `<app>/BASELINE_REQUEST.md` and end `Next: builder:baseline` first; the Builder fetches the screenshot repo again, re-picks those captures, re-runs the freshness check at the new base and returns. A finding that contradicts the confirmed workflow: `Next: guide:workflow-fix` (procedure §11).
   - **An amendment** confirmed at Gate W·V mid-run: the stages it touches, as STALE in notebook §4.
   - **`PT-SB-DRIFT` from the review canvas** (pass F: a drawn screen differs from the locked storyboard with no ruling): the lane that caused it fixes it, then `Next: guide:canvas` to redraw only those boards.
   - **`PT-` flags from the Builder** (pass E: parity FAIL, a screen the capture cannot reach, a missing scenario, a happy-flow screen that differs from its canvas board): a build fault goes back to the build (`Next: builder:build`, naming the flags); a design gap goes to its owning lane; a screen that truly cannot be reached is put to the builder to accept as blocked (`RULING <id>`).
2. **Re-run that lane and everything after it**, each narrowed to the screens and keys the change touches; each later lane still checks its whole file for consistency. Earlier files are moved to `<NAME>.<YYYYMMDD-HHMM>.md`, never overwritten.
3. A change that departs from the confirmed workflow: end `Next: guide:workflow-fix` instead (procedure §11).
4. What no lane can fix (a screen the capture cannot reach, a case the builder would rule out, an `-AMENDS-F` change the builder rejects) goes to the builder in chat, one item per question; each answer is a `RULING <id> …` line.

## Next

- `guide:copy` when the F5 drafts (pass F) or the E5 drafts and E6 frames (pass E) are done, or when a fix changed a spec row or a label key (copy drafts the changed keys; the lock then covers the amended rows).
- `builder:baseline` for an F1b/E1b top-up, or a re-pick from the screenshot repo after a base move.
- `guide:canvas` in pass F when a fix changed no spec row and no label key (pass F builds nothing: the canvas redraws only the boards the fix touches, contracts RV-25).
- `builder:build` in pass E when a fix changed no spec row and no label key (a build-only fix, or a base move with no design change).
- `guide:design` to continue a long pass in a new run.
- `guide:workflow-fix` when the change departs from the confirmed workflow.

## Self-check

- [ ] Each lane ran from its file read in full, with the launch block, the alias table and the overrides that apply.
- [ ] Pass F holds only happy-flow states; every off-path state is `N/A — pass E` with a `CC-` id.
- [ ] Pass F follows the locked storyboard; every difference is a `-DEPARTS-SB` flag asked at once, never a silent one. F6 logged as skipped.
- [ ] Pass E: every change to a pass-F decision carries `-AMENDS-F`.
- [ ] Every builder-only flag was asked as its lane finished, or is `pending ruling`.
- [ ] No Hindi string written on an unlocked spec, not even a placeholder.
- [ ] A HOLD round followed the counter rule; a base move re-read the changed files at the new base.
- [ ] Every flag in the ledger with an owner; every new `PRD-` question posted to the PRD owner.
