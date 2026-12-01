---
name: s2d-package
description: Assembles a pass package (PASS_F.md or PASS_E.md) for the build, the Gate F or Gate E turn for the builder with the rulings owed before it, or the final SOLUTION_PACKAGE.md after the handoff. Use when copy is final, or the run is started with guide:gate-f, guide:gate-e or guide:package.
---

# Package: pass packages, gate turns, the final package

Procedure: §7 "`PASS_F.md`", "Gate F — the happy flows, as built against the storyboard"; §8 "E1–E7, Gate L·E", "When the gate cannot be reached as things stand", "Gate E"; §9 "X1", "`SOLUTION_PACKAGE.md`", "Hand off"; §10. Contracts §7, §8 and RV-3. Paths relative to `<docs>/Solution to Design V2.0/`.

## Input

The run folder (contracts §6). You read: `run-state.md`, `MISSION_NOTEBOOK.md`, `source/`, `SOLUTION_WORKFLOW.md`, the app folder (`now:` in the run state): the stage files, the locked specs, `OUTPUT.md`, `CORNER_CASES.md` (pass E), the build reports, the Critic's reports, `prototype-<app>.html` and `handoff/`, and the handoff notes since your last note.

## Pass mode (after copy is final)

1. Write `<app>/PASS_F.md` (pass F) or `<app>/PASS_E.md` (pass E) as procedure §7 says: the confirmed workflow's happy flows and §10 build notes (quoted), the `DD-` rulings (quoted from notebook §7), in pass F the locked storyboard (its `STORYBOARD LOCKED` line, `STORYBOARD.md`) with a table "Departures from the storyboard" (step id, what differs, the `-DEPARTS-SB` flag and its `RULING`), the stage files (linked, with their flags), the lock line, the open flags table with each owner. Pass E adds the corner cases and the workflow's §10 scenarios, and lists every `-AMENDS-F` flag first.
2. **Run state:** `Stage: F7` or `E7`. `Next: builder:build`.

## Gate mode (`guide:gate-f`, `guide:gate-e`)

1. **Append** the notebook lines of every handoff note written after your own last note (the Builder's `BUILT APK`, `PROTOTYPE PUBLISHED`; the Critic's verdicts).
2. **Gate F** needs F9's parity PASS and no `PT-SB-DRIFT` open (procedure §7). If not: the `PT-` flags go to their owning lanes, `Next: guide:design` (fix mode).
3. **Gate E** needs QA SHIP and coverage PASS (procedure §8). If not:
   - **Only the PRD owner can clear what is open** (a QA S1 waiting on a `PRD-` answer, contracts §8): write the HOLD package (`PASS_E.md`, `QA_REPORT.md`, `COVERAGE.md`, the prototype file), led by HOLD and the open S1 list with owners; post it on Linear to the PRD owner; `Status: parked`, `Stage: E11`; `Next: parked`.
   - **`hold-rounds` at the cap** (contracts §8): no person is in this chat, so write `gate-e-turn-<n>.md` (the HOLD-cap turn) and attach it to Linear tagged to the builder. List each open item the builder can rule (leave out items only the PRD owner can clear: they park the run as above), each with its options: (a) one more fix round for it (`RULING HOLD-EXTRA <id>`), (b) a ruling the procedure allows (a screen accepted as blocked, a case ruled out, an `-AMENDS-F` change rejected), (c) leave it open; the recommended option first. Each item is an open item in the run state, `For` the builder. `Status: parked`, `Stage: E11`. `Next: parked`. Gate intake routes the answers.
4. **Gate turn.** Write `gate-<f|e>-turn-<n>.md`, attach it to Linear tagged to the builder, and put its text in your last message:
   - **F:** the prototype file (`prototype-<app>.html`, its version, where it is attached), one line per happy flow saying where to start and what to tap; first, the screens that differ from the locked storyboard (from the page's "Built vs storyboard" table), each with what differs and the ruling behind it, then the count of screens that match; the values verdict and its open `W-` flags; every flag a lane raised for the builder; the `PRD-` questions still open; then "Are the happy flows right as built: the storyboard you locked, with these differences?"
   - **E:** the prototype file, the corner cases grouped by flow and how to open each; every `-AMENDS-F` change on its own line with the pass-F and pass-E captures; QA, values and coverage verdicts; every open `PRD-` question with its owner and what the build does meanwhile; then "Accept this as the solution for <slug>: the happy flows and every corner case, as built?" Add "with copy pending" when copy did not run to the end.
   - If the app's branch moved since the base commit, one line saying so (procedure §7, "The base commit").
   - If the notebook holds a delegation `DEVIATION`, one line saying so and that the builder's own words are still owed at this gate (procedure R10).
5. Log `PAUSED AT F|E`. **Run state:** `Stage: F` or `E`. `Next: gate-f` or `Next: gate-e`.

## Final mode (`guide:package`)

1. **Append** the Builder's `HANDOFF PUBLISHED` lines.
2. Write `SOLUTION_PACKAGE.md` (with two apps: one section per app, the second app added when it is done) as procedure §9 says: the PRD of record (version, SHA-256), the confirmed workflow and every ruling (quoted), the gate lines of W, L·F, F, L·E and E, links to every stage file and to `pass-F/`, the APK (file, SHA-256, branch, commit), the base commit and the last drift check, both build reports, the handoff page and review file, QA, values and coverage, and the open flags with owners. Nothing silently dropped.
3. Tell the builder in one message: the handoff page file, the review file, the APK, the open flags with their owners. Attach everything to Linear.
4. **Another app next** in `APP ORDER` and not yet done: set `App: … now: <next app>`, `Pass: F`, `Stage: F1`, `Status: active`, and `hold-rounds 0/2` (the HOLD counter is per app). `Next: guide:design`.
5. **Last app done:** fill notebook §9 (work completed) and §10 (learning, as proposals, never applied mid-run). `Pass: done`, `Stage: done`, `Status: accepted`. `Next: closed`.

## Self-check

- [ ] Pass package: every quote is verbatim with its source; every open flag has an owner.
- [ ] Gate turn: its precondition holds (parity PASS and no `PT-SB-DRIFT` for F; SHIP and PASS for E); Gate F leads with the differences from the storyboard; one question, in the procedure's words; the delegation line when one exists.
- [ ] At the cap: every open item put to the builder with its three options, and routed by the answers.
- [ ] Final package: every gate line present; nothing dropped from the flag ledger; the next app started when there is one.
