---
name: s2d-prototype
description: Turns the run's one APK into what people review at Review 3, the APK page made only of emulator captures with every happy flow and every corner case walkable by tapping and checked against the review canvas, and the working prototype republished in review3 mode with each step's real capture. Use when the run is started with builder:build, right after the build.
---

# Prototype (E9, the run's first capture)

Skill lane: `01-solution-to-design-agent/skills/flow-prototype/SKILL.md` (paths relative to `<docs>/Solution to Design V3.0/`), which runs the apk-handoff kit:
- CSP: `<CSP>/02-implementation-design-agent/skills/apk-handoff/SKILL.md`, kit in `kit/` beside it
- Customer: `<CUS>/02-implementation-design-agent/skills/customer-apk-handoff/SKILL.md`, kit beside it

Procedure: §4 overrides 6 and 8; §8 "One APK, captured once" and "E9 — prototype, the run's first capture"; R8, R15 (retest only what moved). Contracts RV-3 (the page is a file attached to Linear, not a hosted link), RV-20 (one prototype format) and RV-25 (no build in pass F). Read flow-prototype and apk-handoff in full, and `01-solution-to-design-agent/skills/working-prototype/SKILL.md`.

## Input

What `s2d-build` produced in this run (the APK, `BUILD_REPORT.E.md`), and from the run folder (contracts §6): `SOLUTION_WORKFLOW.md`, `<app>/JOURNEY_MAP.md`, `<app>/PASS_E.md`, the review canvas (`<app>/review-canvas/png/` and `spec.json`, comparison only), `<app>/visuals/structure/` (comparison only), `CORNER_CASES.md`, the Guide's `prototype-data/` and, on a rebuild, the last `prototype.zip`.

## Steps

1. **Tools.** The kit needs Python 3, `adb`, `emulator`, `aapt2` and **jadx** (for `apk_truth.py`). jadx missing: install a pinned release in the sandbox if the machine allows (one named version from `https://github.com/skylot/jadx/releases`, its SHA-256 checked and written in the build report; never "latest"); if it cannot be installed, a blocked note, `Next: blocked: no Android build environment: jadx missing`.
2. **One APK, captured once** (procedure §8). Capture every happy flow and corner case once; a later capture only for the screens a ruled change rebuilds (R15). **Customer app: the chat is not walked or captured** (its UI is fixed): its messages are checked in the hand-over's message list, except a chat button that opens a screen or link new in this run, tapped once on the APK. Walk the chat only when the run changes the chat UI.
3. Follow flow-prototype §2, steps 1–7, exactly: truth, the flow file by flow (one start screen), corner cases from the scenario list, capture on a read-only emulator, `handoff.json` with the pass's sections, build and check with the kit's `build_handoff.py`, and walk it once in a browser (the machine's browser).
   - After a rebuild (a HOLD fix or a gate change): step 4b. Recapture exactly the screens the build report lists under "Screens this round can change", plus new ones; keep the rest; each recaptured screen's note names its APK; the earlier capture kept as `capture-F<n>/` or `capture-E<n>/` (override 6).
   - **Built vs canvas** (procedure §8, E9): name each happy-flow capture step after its board on the review canvas; add the board's PNG as that screen's comparison overlay ("the review canvas, v<n>"); put the table "Built vs canvas" first in `handoff.json`. A difference is what a person would see (a part added, removed or moved, another component, another action). Each names its reason: a pass-E `-AMENDS-F` ruling, a Gate L·E amendment, or nothing, which is `PT-SB-DRIFT <step id>`.
4. **Parity must be PASS.** A flow the capture cannot finish: `PT-BLOCKED-<id>`; when the build is at fault, it goes back to the Guide as a flag (the Guide routes a rebuild). A screen reached only from the screen list where the APK reaches it by a tap: `PT-UNREACHED`, back to step 2. Never draw a screen.
5. **Publish (RV-3).** Name the page `prototype-<app>.html` and keep that name for the whole run (E9, rebuilds; the handoff reuses it). Rebuild with the file name as the third argument of `build_handoff.py` so `handoff.md` names it. Zip the whole `<app>/prototype/` folder as `<app>/prototype.zip` in the run folder. Attach the page, `handoff.md` and `prototype.zip` to the Linear issue.
5a. **The working prototype, Review 3 (RV-20).** First time: copy the Guide's `prototype-data/` (with `brief.json`, the canvas link and each case's `board`) to `<app>/prototype/data/` (keep the Guide's copy as it is). Then, in `<app>/prototype/data/`, edit only what changed (kit §6): each step's `shots` (the capture ids of the APK), `changed` on the steps that differ from Review 2, the decisions' `pick` from notebook §7, and the corner cases from `CORNER_CASES.md` with their `from` step. Build `working-prototype-<app>.html` with `build.py build <app>/prototype/data <run>/working-prototype-<app>.html --mode review3 --captures <app>/prototype/capture --apk <APK SHA-256>`, then `selftest` at 1440 and 500, and look at the `shots`; fix every FAIL. The reviewer's reply (kit SKILL.md §1a: **Your pick**, **Your note** on every step, **Copy my reply**) is on in `review3`, as `build.py` bundles it; never turn it off: it is how Review 3 brings the reviewer's marks into the reply (contracts RV-23). Attach it under the same file name for the whole run; it is the review link, the APK page is the detail beside it.
6. Notebook lines: `PROTOTYPE PUBLISHED (pass E) prototype-<app>.html v<n> — parity <PASS|FAIL> — <screens> screens, <taps> tap targets — flows walkable <ids> — blocked <ids> — differ from the canvas <n> (<step ids>)`; then `REVIEW PROTOTYPE PUBLISHED working-prototype-<app>.html v<n> — mode review3 — selftest PASS — APK <12>`.
7. **The run's handoff note**, under this skill, `stages: E8, E9`: the APK, the bundle, the build report, the page, `working-prototype-<app>.html`, `handoff.md`, `prototype.zip` in `## Files written`; the build's flags and `PT-` flags in `## Flags raised`.

## Next

- `Next: critic:check`.
- Parity FAIL, or a `PT-BLOCKED-`, `PT-SCENARIO-MISSING` or `PT-SB-DRIFT` flag a rebuild or a lane must answer: list each flag with its evidence in `## Flags raised`, and `Next: guide:design` (the Guide sorts them in fix mode). Never a prototype with a flow missing.
- A missing tool or environment: a blocked note, `Next: blocked: no Android build environment: <what is missing>`.

Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] Every screen in the page is a capture of the run's APK; every tap target a recorded tap.
- [ ] Parity PASS; every happy flow and every corner case walkable from its entry; on the customer app the chat not walked unless the run changed its UI.
- [ ] Blocked screens listed with their reasons, never drawn.
- [ ] The page keeps the run's one file name.
- [ ] The working prototype republished in this pass's mode, under its one file name, selftest PASS, each step's `shots` from the APK, the reviewer's reply on.
- [ ] Every happy-flow capture paired with its canvas board; every difference has a reason or a `PT-SB-DRIFT` flag.
