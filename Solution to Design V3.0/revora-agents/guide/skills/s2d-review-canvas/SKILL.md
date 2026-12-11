---
name: s2d-review-canvas
description: Draws the review canvas for Review 2 (F9) with no build, every happy-flow screen and known corner case on the shipped app's look with what changed framed and noted, renders it, republishes the working prototype with the final words, and at the hand-over redraws the screens a later ruling changed with the APK's icons. Use when the run is started with guide:canvas.
---

# Review canvas (F9, and before the hand-over)

Skill lane: `01-solution-to-design-agent/skills/review-canvas/SKILL.md` (paths relative to `<docs>/Solution to Design V3.0/`), read in full; its kit is in `kit/` beside it and runs from the repo. Procedure: R8, R15; `phases/phase-2-main-journeys.md` "No build in pass F", "F9 — the review canvas" and "Reading the Review 2 reply"; `phases/phase-4-hand-over.md` item 5. Contracts RV-3, RV-15, RV-20, RV-23, RV-25.

Pass F builds no app (contracts RV-25): Review 2 is this canvas, drawn, never called a capture. The run's one build is E8.

## Which mode

- **Review 2** (`Pass: F` in the run state): the first canvas of pass F, or a change round after Gate F's reply or a fix.
- **Hand-over** (`Pass: handoff`, after `SOLUTION ACCEPTED`): the canvas made to match the accepted solution before X1.

## Input

The run folder (contracts §6): `run-state.md`, `MISSION_NOTEBOOK.md`, `SOLUTION_WORKFLOW.md`, `storyboard.json`, `prototype-data/` (with `brief.json`), and in the app folder (`now:`): `PASS_F.md`, the locked specs, `SCREEN_HIERARCHY.md`, `OUTPUT.md` (or `copy-draft/`), `baseline/` (unzip `baseline.zip`), the Review 1 canvas in `<app>/review-canvas/` when S4f drew one. Hand-over mode adds the Gate E rulings, `prototype.zip` (the APK's captures) and `BUILD_REPORT.E.md`.

## Review 2 mode (F9)

1. **Ready.** `python3 01-solution-to-design-agent/checks/s2dcheck.py ready <run>/MISSION_NOTEBOOK.md F9`. FAIL: get the missing gate line or re-run the STALE stage (a blocked note naming it).
2. **Storyboard PNGs** (contracts RV-15), once per run folder: when `storyboard/png/` is missing, `python3 -I 01-solution-to-design-agent/skills/solution-storyboard/kit/build_storyboard.py <run>/storyboard.json --png <run>/storyboard/png`. No Chrome: `SP-PNG-SKIPPED`, and `PASS_F.md` links `STORYBOARD.html` instead.
3. **Draw** as the lane's §2 to §4 say, in `<app>/review-canvas/`: `screens.py` on `kit/parts.py`, every happy-flow screen with copy's final words (draft lines marked as drafts when `OUTPUT.md` is not written yet) and every corner case already known (workflow §4) with draft lines; each shipped screen redrawn from its `baseline/` capture; one case per board, labelled arrows, every part new or changed framed orange with its `slot`; each screen's `"dev"` note and each board's. `spec.json` has `"stage": "Review 2"`, `"brief"` pointing at `<run>/prototype-data/brief.json`, `"prototype_url"` (below) and the decisions still open. Build, flatten, render and look at the PNGs (lane §4 steps 4 to 6); `node kit/dc_logic_test.js` for the decision and reply boards. No Chrome or no Node: a blocked note, `Next: blocked: no Chrome for the review canvas`.
4. **Against the storyboard.** List each screen that differs from the locked storyboard: what differs and its reason (a `-DEPARTS-SB` ruling, a Gate L·F amendment), or `PT-SB-DRIFT <step id>` when there is none. A drift goes back to its owning lane before Gate F (`Next: guide:design`).
5. **Publish (RV-3, RV-25).** Revora has no Design canvas page: zip `<app>/review-canvas/flat/` as `<app>/review-canvas.zip`, and attach it and `<app>/review-canvas/png/` to the Linear issue under the same names for the whole run (no issue: keep them in the run folder). The canvas link is the zip's attachment link (or its file name). On a round, rebuild only the changed boards (lane "Fast rounds") and attach the new version with "Changed since the last look" in its title.
6. **The working prototype, Review 2.** Rebuild `REVIEW1_PROTOTYPE.html`'s data with the final words as `working-prototype-<app>.html` (`build.py build <run>/prototype-data <run>/working-prototype-<app>.html --mode review1 --words <app>/OUTPUT.md`, the decided picks set), with `canvas_url` and each case's `board`; set the canvas spec's `"prototype_url"` to its attachment, rebuild once. `selftest` at 1440 and 500 must PASS. Both carry **Your reply** and **Copy my reply** (RV-23).
7. Notebook lines: `REVIEW CANVAS PUBLISHED v<n> review-canvas.zip — <app> — boards <n>, screens <n>, changed <ids or "all"> — differ from the storyboard <n> (<step ids>)` and `REVIEW PROTOTYPE PUBLISHED working-prototype-<app>.html v<n> — final words — selftest PASS`. Mark F8 `SKIPPED F8 — one build, at E8 (contracts RV-25)` the first time, and F9 DONE. **Run state:** `Stage: F9`; `Latest versions: … prototype working-prototype-<app>.html v<n>`.
8. `Next: critic:values` (F10 reads `<app>/review-canvas/png/`).

## Hand-over mode

1. **Redraw what changed after Review 2.** Every screen a ruling changed after `HAPPY FLOWS ALIGNED` (pass E amendments, Gate E changes) is redrawn as a fast round, so the canvas matches the accepted solution.
2. **Icons follow the APK** (procedure owner, 2026-12-10): where the build reused an icon the app already has (`BUILD_REPORT.E.md`, the E9 captures), the canvas screen takes that icon.
3. Republish as Review 2 step 5, and log `REVIEW CANVAS PUBLISHED v<n> … — hand-over: matches the accepted solution`. From here the canvas and the solution page are engineering's source of truth.
4. `Next: builder:handoff` (the everyone prototype links this canvas: `canvas_url`).

## Never

- Never edit the kit, and never call a drawn screen a capture or "the app".
- Never a grey box or placeholder where the screenshot repo has the screen; never a dark theme.
- Never codes in what a person reads, except the small case tags.

## Self-check

- [ ] Every happy-flow screen and known corner case drawn, one case per board, each change framed with its slot and its note.
- [ ] Each shipped screen redrawn from its `baseline/` capture; words from `OUTPUT.md`, drafts marked.
- [ ] Every screen that differs from the locked storyboard has a reason or a `PT-SB-DRIFT` flag.
- [ ] The PNGs looked at; the decision and reply boards' logic test passed.
- [ ] `review-canvas.zip` and the PNGs attached under the run's one name; the working prototype rebuilt with the canvas link, selftest PASS.
- [ ] Hand-over mode: every screen changed after Review 2 redrawn; icons as the APK's.
