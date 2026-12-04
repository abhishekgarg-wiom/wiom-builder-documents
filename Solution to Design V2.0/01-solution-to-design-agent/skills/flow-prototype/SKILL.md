---
name: flow-prototype
description: F9 and E9 of the Solution to Design Agent - turns the pass's APK into the interactive prototype the builder aligns on at Gate F (the happy flows) and Gate E (every corner case), using the copied apk-handoff kit - emulator captures of the APK's own screens in a phone frame, a tap target wherever the capture tapped, every happy flow walkable from its entry screen, every corner case opened from its mock scenario - published to one Artifact URL that the run keeps through to the final handoff. Applied in-flow by the operator. Never draws a screen. Use at F9 and E9, or when asked to "show the happy flows as a prototype", "republish the prototype", "make the prototype from this build".
---

# Flow prototype: F9 and E9, show the pass as the app

Status: **v1.3 DRAFT, awaiting Ashish Agrawal's lock** (written 2026-11-23; HOLD-path recapture and the early start in pass F, 2026-11-25; built vs storyboard in pass F, 2026-11-26). Flags: `PT-`. Paths are relative to the root of `Solution to Design V2.0/`; `<CSP>` and `<CUS>` as in the procedure (`solution-to-design-agent/SKILL.md`).

The builder aligns on what the app does, not on a picture of what it should do. So the prototype of each pass is made from that pass's APK: every screen is a capture, every tap target a recorded tap. This skill adds the pass rules to the apk-handoff skill and its kit (copied into this folder with the builders), which do the capturing and the page:

- CSP: `<CSP>/02-implementation-design-agent/skills/apk-handoff/SKILL.md`, kit in `kit/` beside it.
- Customer: `<CUS>/02-implementation-design-agent/skills/customer-apk-handoff/SKILL.md`, kit in `kit/` beside it.

Read the app's apk-handoff `SKILL.md` and its `reference/handoff-format.md` in full before the first capture. Their hard rules (H-R1 to H-R5) bind you here.

## 1. Inputs and output

| | Pass F (F9) | Pass E (E9) |
|---|---|---|
| Starts | when F8 launches: read the skills and the kit and draft the flow file (step 2) from `JOURNEY_MAP.md`, the workflow and `PASS_F.md` while F8 builds; the truth step and the capture wait for the APK | when E8 is DONE (QA and coverage pre-check beside it) |
| APK | the pass-F APK from `BUILD_REPORT.F.md` | the pass-E APK from `BUILD_REPORT.E.md` |
| Flows to capture | every `HF-` in the confirmed workflow for this app | every `HF-` again, plus every `CC-` in `CORNER_CASES.md` |
| Design files (comparison only) | `PASS_F.md`, the locked storyboard (`STORYBOARD.md`, `storyboard/png/`) | `PASS_E.md`, `visuals/structure/` |
| Output | `<app>/prototype/` (`apk-truth/`, `capture/`, `flow-input.json`, `handoff.json`, `out/handoff.html` + parity + `handoff.md`), the published page; after a rebuild for a change asked at Gate F, the last capture kept as `capture-F<n>/` and only the changed screens recaptured (step 4b) | the same folder, rebuilt; the old capture kept as `capture-passF/`. On a HOLD-path rebuild: the last pass-E capture kept as `capture-E<n>/`, and only the screens the rebuild can change recaptured (step 4b) |

## 2. Steps

1. **Truth.** Run the kit's `apk_truth.py` on the APK with `--grep` for the new screens and the PRD's key terms (apk-handoff H1).
2. **Write the flow file by flow.** Every capture step's `id` starts with the flow it belongs to: `hf1-…`, `hf2-…`, `cc7-…`. In pass F, a capture step that shows a storyboard step takes that step's id (`hf2-send`), so the page can pair the APK's screen with the storyboard's; a screen the storyboard does not have (one a `-DEPARTS-SB` ruling added) takes a new id. A screen two flows share is captured once, under the first flow, and the second flow's step taps into it from its own previous screen. Each flow records every move as a `from` + `tap` step (apk-handoff H2: "capture the moves, not only the screens"), so the flow can be walked by tapping.
   - **One start screen.** The kit's parity report measures "reached by tapping" from the prototype's start screen only. So the start is the app's home, and each flow's entry is captured as a tap from it (the drawer row, the home card) or, in pass E, from the scenario list, which is itself a screen tapped from home. Then every flow and every case is reachable from the start, and parity proves it.
   - **A system dialog that may not appear** (the notification permission on a relaunch, a battery prompt) is never a required step: clear it with a guarded setup step that taps only when the dialog is on screen (`uiautomator dump` first), so a walk does not stop when Android skips it.
   - **An entry that is not a tap** (a push, a deep link) is opened by a setup step, and the flow is checked by hand from its own entry: list each such flow in the page's flow table as "opens from the screen list", and say so in the gate turn.
3. **Corner cases (E9).** Capture breadth first: every case's own-state screen first, then the result taps of the must-handle cases, then the rest as time allows (test 4: a full-depth walk of 121 cases did not fit; breadth first entered all of them). Before saving a case's screen, check that the card on screen names that case's id; a list offset otherwise files a screen under the wrong case. Each `CC-` starts from the scenario list: a tap on its scenario (the name `BUILD_REPORT.E.md` gives), then what the user meets and every move out of it. A case the scenario list lacks is `PT-SCENARIO-MISSING <CC id>`: back to E8, never captured some other way.
4. **Capture** on the run's one read-only emulator session (`emu.sh up`, then `emu.sh fresh <APK> <package>`; reused-lanes override 13), as apk-handoff H2 says. Never start a second emulator or shut the session down yourself. A screen the capture cannot reach goes under `blocked` with its reason and log line; it is `PT-BLOCKED-<id>`, and the page lists it. Never draw it.
4a. **Capture details.** A state that lasts under 2 seconds (a loader, a toast) is captured with `"then_wait": 0` on the tap before it; the kit's default 1.5 s wait misses it. Its UI dump may show the next state: trust the PNG. Every link needs a code note for parity, Back and language links included. A recapture writes into `capture.new/` and swaps it in when done, never `rm -rf capture` while the values lane may be reading it.
4b. **After a rebuild** (the HOLD path in pass E, or a change asked at Gate F or E). Recapture exactly the screens the build report lists under "Screens this round can change", plus any new screen, on the new APK, by the same flow-file steps. Add a `table` "Changed since the last version" (screen, what changed, why: the ruling, flag or finding). Keep every other screen's capture. Set each recaptured screen's `note` to name its APK (the first 12 of its SHA-256), and say in the page header which APKs the page holds and that the unmarked screens were captured on the earlier one. A listed screen the new APK cannot reach is blocked, never left as its old capture. Then build and check on the merged capture (step 6). The builder may rule a full recapture instead (procedure §8, `RULING E9-SCOPE`).
5. **Write `handoff.json`** with these sections, in this order:
   - pass F: `screens`; a `table` "Built vs storyboard" placed first (each storyboard step: its id, the capture that shows it, `same` or `differs`, what differs, and why: the `-DEPARTS-SB` ruling, a Gate L·F amendment, `SB-CAPTURE-STALE` for a storyboard step drawn on an older screenshot where the difference is one the base commit's code explains (procedure override 16; marked `same`), or `PT-SB-DRIFT` when nothing explains it. Test data on a screenshot (names, numbers) that differs from the mock build's is not a difference; then every captured screen the storyboard lacks, with its ruling); a `table` "Happy flows in this prototype" (`HF` id, name, start screen, what to tap, PRD ids); one `mermaid` per happy flow (verbatim from the workflow); a `table` "Decisions applied" (each `DD-` ruling with its words); a `gaps` register of open flags (each with its owner); `questions` (the open `PRD-` questions with their owner). To show the pairs, copy each step's storyboard PNG from `storyboard/png/` into `prototype/src/sb/` and add it as that screen's `prototype.compare` overlay ("the storyboard, locked v<m>"). With no PNGs (`SP-PNG-SKIPPED`), the table's storyboard column links the storyboard page instead. "Differs" means a difference the builder would see: a part added, removed or moved, another component, another action; the final strings replacing the drafts are not a difference.
   - pass E: the pass-F sections, plus a `table` "Corner cases" (`CC` id, class, scenario, how to open it, what the user meets, PRD id or PRD-SILENT) placed after the happy flows; and a `table` "Changed since Gate F" listing every `-AMENDS-F` change. To show both captures, copy each changed screen's pass-F PNG from `capture-passF/` into `prototype/src/passF/` and add it as that screen's `prototype.compare` overlay ("the pass-F capture"); the kit embeds only captures and `src/` images, never an image in a table cell.
   - `prototype.start`: the first happy flow's entry screen. `prototype.order`: every captured screen, grouped by flow in workflow order, then the corner cases in `CC` order. The page header names the pass ("Happy flows · pass F" or "Happy flows and corner cases · pass E"), the APK's SHA-256 and the branch commit.
6. **Build and check** with the kit's `build_handoff.py` (apk-handoff H6). The parity report must say **PASS**, and its Prototype lines must show every happy flow's screens reached by tapping from that flow's entry screen. A screen reached only from the screen list, where the APK reaches it by a tap from the start screen, is `PT-UNREACHED`: back to step 2. A flow listed in step 2 as "opens from the screen list" is not.
7. **Walk it once** in a browser, as apk-handoff H6 says, flow by flow.
8. **Publish** as an Artifact (load the Artifact tool's design guidance first). The first publish of the run creates the URL; every later pass, rebuild and X1 handoff publish to the **same URL**. Rebuild with the URL as the third argument so `handoff.md` names it. Log `PROTOTYPE PUBLISHED (pass <F|E>) …` with the parity result, screen and tap-target counts, the flows walkable and the blocked screens.

## 3. Flags (`PT-`, PROPOSED)

| Code | When | Goes to |
|---|---|---|
| `PT-BLOCKED-<screen>` | a screen the capture cannot reach | the build (F8 or E8) when the build is why; else carried with its reason |
| `PT-UNREACHED` | a screen the APK reaches by a tap that the prototype cannot | this skill, step 2 |
| `PT-PARITY-FAIL` | the parity report fails | this skill, step 5 |
| `PT-SCENARIO-MISSING <CC id>` | a corner case with no mock scenario in the build | E8 |
| `PT-SB-DRIFT <step id>` | in pass F, a built screen that differs from the locked storyboard with no ruling behind it | F8, or the lane whose file differs; cleared before Gate F |

## 4. Hard rules

- Every screen is a capture of this pass's APK, or after a rebuild of the APK its note names; every tap target is a recorded tap (apk-handoff H-R1, procedure override 6). The storyboard screens (pass F), the E6 structure frames and any spec image appear only as labelled comparison overlays.
- Blocked, never drawn (H-R2). A missing screen is a finding about the build.
- The page decides nothing (H-R3). What the builder asks to change at Gate F or E goes to its owning lane through the procedure.
- Rebuild, never patch (H-R5). A new APK means a new capture (after a rebuild, of the screens it can change) and a rebuild, republished to the same URL.
- No pass shows a flow it was not scoped to: pass F shows no corner case, even if the build happens to reach one.
- A step only the server can cause (a status that changes on a date, a push) opens from the page's screen list, captured from the APK in that state through the test build's made-up data, and is labelled "starts on the server". That is a capture, not a drawing.
