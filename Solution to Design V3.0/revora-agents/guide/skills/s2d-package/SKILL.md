---
name: s2d-package
description: Assembles a pass package (PASS_F.md for the review canvas, PASS_E.md for the build), the Gate F or Gate E turn for the builder with the rulings owed before it, or the final SOLUTION_PACKAGE.md after the handoff. Use when copy is final, or the run is started with guide:gate-f, guide:gate-e or guide:package.
---

# Package: pass packages, gate turns, the final package

Procedure: §7 "`PASS_F.md`", "Gate F — the happy flows, on the screen canvas"; §8 "E1–E7, Gate L·E", "When the gate cannot be reached as things stand", "Gate E"; §9 "X1", "`SOLUTION_PACKAGE.md`", "Hand off"; §10; `phases/phase-4-hand-over.md`; `reference/feedback.md` §3. Contracts §7, §8, RV-3 and RV-18 to RV-22. Paths relative to `<docs>/Solution to Design V3.0/`.

## Input

The run folder (contracts §6). You read: `run-state.md`, `MISSION_NOTEBOOK.md`, `source/`, `SOLUTION_WORKFLOW.md`, the app folder (`now:` in the run state): the stage files, the locked specs, `OUTPUT.md`, `CORNER_CASES.md` (pass E), the review canvas (`<app>/review-canvas/`), the build report, the Critic's reports, `prototype-<app>.html`, `working-prototype-<app>.html`, `handoff/` (with `everyone.html`), `FEEDBACK.md`, and the handoff notes since your last note.

## Pass mode (after copy is final)

1. Write `<app>/PASS_F.md` (pass F) or `<app>/PASS_E.md` (pass E) as procedure §7 says: the confirmed workflow's happy flows and §10 build notes (quoted), the `DD-` rulings (quoted from notebook §7), in pass F the locked storyboard (its `STORYBOARD LOCKED` line, `STORYBOARD.md`) with a table "Departures from the storyboard" (step id, what differs, the `-DEPARTS-SB` flag and its `RULING`), the stage files (linked, with their flags), the lock line, the open flags table with each owner. Pass E adds the corner cases and the workflow's §10 scenarios, and lists every `-AMENDS-F` flag first.
2. **Run state:** `Stage: F7` or `E7`. Pass F: `Next: guide:canvas` (F9, the review canvas: no build, contracts RV-25). Pass E: `Next: builder:build` (E8, the run's one build).

## Gate mode (`guide:gate-f`, `guide:gate-e`)

1. **Append** the notebook lines of every handoff note written after your own last note (the Builder's `BUILT APK`, `PROTOTYPE PUBLISHED`; the Critic's verdicts).
2. **Gate F** needs the review canvas published (F9) and no `PT-SB-DRIFT` open (procedure §7). If not: the `PT-` flags go to their owning lanes, `Next: guide:design` (fix mode).
3. **Gate E** needs QA SHIP and coverage PASS (procedure §8). If not:
   - **Only the PRD owner can clear what is open** (a QA S1 waiting on a `PRD-` answer, contracts §8): write the HOLD package (`PASS_E.md`, `QA_REPORT.md`, `COVERAGE.md`, the prototype file), led by HOLD and the open S1 list with owners; post it on Linear to the PRD owner; `Status: parked`, `Stage: E11`; `Next: parked`.
   - **`hold-rounds` at the cap** (contracts §8): no person is in this chat, so write `gate-e-turn-<n>.md` (the HOLD-cap turn) and attach it to Linear tagged to the builder. List each open item the builder can rule (leave out items only the PRD owner can clear: they park the run as above), each with its options: (a) one more fix round for it (`RULING HOLD-EXTRA <id>`), (b) a ruling the procedure allows (a screen accepted as blocked, a case ruled out, an `-AMENDS-F` change rejected), (c) leave it open; the recommended option first. Each item is an open item in the run state, `For` the builder. `Status: parked`, `Stage: E11`. `Next: parked`. Gate intake routes the answers.
4. **Gate turn.** Write `gate-<f|e>-turn-<n>.md`, attach it to Linear tagged to its holder (Gate F: the builder; Gate E: an owner of the app, contracts RV-18; when the builder is not an owner, also as a comment on the Review 1 ticket, shown to the builder first, RV-19), and put its text in your last message. It opens with the status header (`📍 Review 2 of 3 · Check the main journeys` or `Review 3 of 3 · Final approval`) and asks every question in the question shape; `s2dcheck.py asks` must PASS on it (RV-21):
   - **F:** the review canvas first (`review-canvas.zip` and its PNGs, its version), with one line per happy flow saying which board to open, one line saying the orange dashed frame marks what is new or changed against today's app (listed under each screen), and that the screens are drawn, not built; then the working prototype (`working-prototype-<app>.html`, the final words) to play them; first, the screens that differ from the locked storyboard, each with what differs and the ruling behind it, then the count of screens that match; the values verdict and its open `W-` flags; every flag a lane raised for the builder; the `PRD-` questions still open; then "Are the main journeys right as drawn: the storyboard you locked, with these differences?"
   - **E:** the working prototype in `review3` mode (`working-prototype-<app>.html`) with the APK page beside it, the corner cases grouped by flow and how to open each; every `-AMENDS-F` change on its own line with the pass-F canvas screen and the pass-E capture; QA, values and coverage verdicts; every open `PRD-` question with its owner and what the build does meanwhile; then "Accept this as the solution for <slug>: the happy flows and every corner case, as built?" Add "with copy pending" when copy did not run to the end.
   - **How to reply** (contracts RV-23): their answer in their own words, or tap **Your reply** on the working prototype (or the canvas's Your reply board), then **Copy my reply**, and paste it; a note under any step travels that way.
   - If the app's branch moved since the base commit, one line saying so (procedure §7, "The base commit").
   - If the notebook holds a delegation `DEVIATION`, one line saying so and that the builder's own words are still owed at this gate (procedure R10).
5. Log `PAUSED AT F|E`. **Run state:** `Stage: F` or `E`. `Next: gate-f` or `Next: gate-e`.

## Final mode (`guide:package`)

1. **Append** the Builder's `HANDOFF PUBLISHED` lines.
2. Write `SOLUTION_PACKAGE.md` (with two apps: one section per app, the second app added when it is done) as procedure §9 says: the PRD of record (version, SHA-256), the confirmed workflow and every ruling (quoted), the gate lines of W, L·F, F, L·E and E, links to every stage file and to `pass-F/`, the APK (file, SHA-256, branch, commit), the base commit and the last drift check, both build reports, the review canvas, the built app page and `handoff.md`, QA, values and coverage, and the open flags with owners. Nothing silently dropped.
3. Tell the builder in one message, opening with the status header: the prototype for everyone first (`handoff/everyone.html`, worded for everyone: "Tap through the final solution: every journey and situation, on the real app"), then the review canvas (every screen with what changed and what to build), the built app page, `handoff.md` (attached to the ticket as `<ticket>_tech_handoff.md`), the APK, the open flags with their owners, and one message per owner who must act before release (`phase-4-hand-over.md`, "Hand off"). Ask the one optional question it names and log any answer as `FEEDBACK`. Attach everything but `FEEDBACK.md`, the tech page and the tech prototype to Linear (those two stay local, `phase-4-hand-over.md`).
3a. **Feedback** (contracts RV-22, `reference/feedback.md` §3). Fill the hand-over's section and the "Overall" section of `FEEDBACK.md` (`FEEDBACK UPDATED hand-over`), and read it once more: plain words, people by role, no customer data, no secrets. On the last app only, ask the builder one line: "May I send this run's lessons about the agent (no names, no customer data) to the agent's repo (wiom-tech/wiom-builder-documents)? Reply **OK** or **no**." Nothing is sent before their OK. On OK: clone the repo (`--depth 1`; a fork without write access), `git switch -c feedback/<run-id>` (`<run-id>`: the slug and the start date), copy `FEEDBACK.md` to `Solution to Design V3.0/feedback/<run-id>.md`, commit only that file, push, and `gh pr create --repo wiom-tech/wiom-builder-documents --base main --title "Feedback: <run-id>"` with two plain lines; log `FEEDBACK PR <url> — OK by <builder>, <ts> "<words>"`. On no, or no access: `FEEDBACK PR — not sent: <why>`, and the file stays in the run folder. A later update for the same task goes to the same branch. No answer by the end of the run: `Next: parked` with the ask as the open item; the reply resumes this step.
4. **Another app next** in `APP ORDER` and not yet done: set `App: … now: <next app>`, `Pass: F`, `Stage: F1`, `Status: active`, and `hold-rounds 0/2` (the HOLD counter is per app). `Next: guide:design`.
5. **Last app done:** fill notebook §9 (work completed) and §10 (learning, as proposals, never applied mid-run). `Pass: done`, `Stage: done`, `Status: accepted`. `Next: closed`.

## Self-check

- [ ] Pass package: every quote is verbatim with its source; every open flag has an owner.
- [ ] Gate turn: its precondition holds (parity PASS and no `PT-SB-DRIFT` for F; SHIP and PASS for E); Gate F leads with the differences from the storyboard; one question, in the procedure's words; the delegation line when one exists.
- [ ] At the cap: every open item put to the builder with its three options, and routed by the answers.
- [ ] Gate turns open with the status header and pass `s2dcheck.py asks`; Gate E goes to an owner.
- [ ] Final package: every gate line present; nothing dropped from the flag ledger; the next app started when there is one.
- [ ] Final: the everyone prototype linked first; `FEEDBACK.md` complete and clean; the feedback pull request sent only on the builder's OK, carrying only its one file, or `not sent` logged.
