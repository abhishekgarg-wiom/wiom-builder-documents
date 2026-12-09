---
name: s2d-prototype
description: Turns the pass's APK into what people review at Reviews 2 and 3, the APK page made only of emulator captures with every happy flow and in pass E every corner case walkable by tapping, and the working prototype republished in review2 or review3 mode with each step's real capture. Use when the run is started with builder:build, right after the build.
---

# Prototype (F9, E9)

Skill lane: `01-solution-to-design-agent/skills/flow-prototype/SKILL.md` (paths relative to `<docs>/Solution to Design V3.0/`), which runs the apk-handoff kit:
- CSP: `<CSP>/02-implementation-design-agent/skills/apk-handoff/SKILL.md`, kit in `kit/` beside it
- Customer: `<CUS>/02-implementation-design-agent/skills/customer-apk-handoff/SKILL.md`, kit beside it

Procedure: §4 overrides 6 and 8; §7 "F9 — prototype" and "Gate F — the happy flows, as built against the storyboard"; §8 "E9 — prototype"; R8, R15 (retest only what moved). Contracts RV-3 (the page is a file attached to Linear, not a hosted link), RV-15 (you export the storyboard's screens) and RV-20 (one prototype format). Read flow-prototype and apk-handoff in full, and `01-solution-to-design-agent/skills/working-prototype/SKILL.md`.

## Input

What `s2d-build` produced in this run (the APK, `BUILD_REPORT.F.md` or `.E.md`), and from the run folder (contracts §6): `SOLUTION_WORKFLOW.md`, `<app>/JOURNEY_MAP.md`, `<app>/PASS_F.md` or `PASS_E.md`, (pass F) the locked storyboard `storyboard.json` and `STORYBOARD.md` (comparison only), (pass E) `<app>/visuals/structure/` (comparison only), `CORNER_CASES.md` and the last `prototype.zip`.

## Steps

1. **Tools.** The kit needs Python 3, `adb`, `emulator`, `aapt2` and **jadx** (for `apk_truth.py`). jadx missing: install a pinned release in the sandbox if the machine allows (one named version from `https://github.com/skylot/jadx/releases`, its SHA-256 checked and written in the build report; never "latest"); if it cannot be installed, a blocked note, `Next: blocked: no Android build environment: jadx missing`.
2. **Pass F: the storyboard's screens** (RV-15), once per run folder: when `storyboard/png/` is missing, run from `<docs>/Solution to Design V3.0/`: `python3 -I 01-solution-to-design-agent/skills/solution-storyboard/kit/build_storyboard.py <run>/storyboard.json --png <run>/storyboard/png`. It draws each step's screen alone under the locked picks, through headless Chrome or Chromium. None on the machine: log `SP-PNG-SKIPPED` in `## Flags raised`, and the comparison table links `STORYBOARD.html` instead of overlaying.
3. Follow flow-prototype §2, steps 1–7, exactly: truth, the flow file by flow (one start screen), corner cases from the scenario list (pass E), capture on a read-only emulator, `handoff.json` with the pass's sections, build and check with the kit's `build_handoff.py`, and walk it once in a browser (the machine's browser).
   - After a rebuild (a HOLD fix or a gate change): step 4b. Recapture exactly the screens the build report lists under "Screens this round can change", plus new ones; keep the rest; each recaptured screen's note names its APK; the earlier capture kept as `capture-F<n>/` or `capture-E<n>/` (override 6).
   - Pass E first time: keep the pass-F capture as `capture-passF/`.
   - **Pass F, built vs storyboard** (flow-prototype §2, steps 2 and 5): name each capture step after the storyboard step it shows; add each step's storyboard PNG as that screen's comparison overlay ("the storyboard, locked v<m>"); put the table "Built vs storyboard" first in `handoff.json`. A difference is what a person would see (a part added, removed or moved, another component, another action); the final strings replacing the drafts are not. Each difference names its reason: a `-DEPARTS-SB` ruling, a Gate L·F amendment, or nothing, which is `PT-SB-DRIFT <step id>`.
4. **Parity must be PASS.** A flow the capture cannot finish: `PT-BLOCKED-<id>`; when the build is at fault, it goes back to the Guide as a flag (the Guide routes a rebuild). A screen reached only from the screen list where the APK reaches it by a tap: `PT-UNREACHED`, back to step 2. Never draw a screen.
5. **Publish (RV-3).** Name the page `prototype-<app>.html` and keep that name for the whole run (pass F, pass E, rebuilds; the handoff reuses it). Rebuild with the file name as the third argument of `build_handoff.py` so `handoff.md` names it. Zip the whole `<app>/prototype/` folder as `<app>/prototype.zip` in the run folder. Attach the page, `handoff.md` and `prototype.zip` to the Linear issue.
5a. **The working prototype, next mode (RV-20).** Pass F, first time: copy the Guide's `prototype-data/` to `<app>/prototype/data/` (keep the Guide's copy as it is). Then, in `<app>/prototype/data/`, edit only what this pass changed (kit §6): each step's `shots` (the capture ids of this pass's APK), `changed` on the steps that differ from the last review, the decisions' `pick` from notebook §7, and in pass E the corner cases from `CORNER_CASES.md` with their `from` step. Build `working-prototype-<app>.html` with `build.py build <app>/prototype/data <run>/working-prototype-<app>.html --mode review2` (pass F) or `--mode review3` (pass E) `--captures <app>/prototype/capture --apk <APK SHA-256>`, then `selftest` at 1440 and 500, and look at the `shots`; fix every FAIL. The reviewer's reply (kit SKILL.md §1a: **Your pick**, **Your note** on every step, **Copy my reply**) is on in both modes, as `build.py` bundles it; never turn it off: it is how Reviews 2 and 3 bring the reviewer's marks into the reply (contracts RV-23). Attach it under the same file name for the whole run; it is the review link, the APK page is the detail beside it.
6. Notebook lines: `PROTOTYPE PUBLISHED (pass F|E) prototype-<app>.html v<n> — parity <PASS|FAIL> — <screens> screens, <taps> tap targets — flows walkable <ids> — blocked <ids>` and, in pass F, `— differ from the storyboard <n> (<step ids>)`; then `REVIEW PROTOTYPE PUBLISHED working-prototype-<app>.html v<n> — mode review2|review3 — selftest PASS — APK <12>`.
7. **The run's handoff note**, under this skill, `stages: F8, F9` or `E8, E9`: the APK, the bundle, the build report, the page, `working-prototype-<app>.html`, `handoff.md`, `prototype.zip` in `## Files written`; the build's flags and `PT-` flags in `## Flags raised`.

## Next

- Pass F: `Next: critic:values`.
- Pass E: `Next: critic:check`.
- Parity FAIL, or a `PT-BLOCKED-`, `PT-SCENARIO-MISSING` or `PT-SB-DRIFT` flag a rebuild or a lane must answer: list each flag with its evidence in `## Flags raised`, and `Next: guide:design` (the Guide sorts them in fix mode). Never a prototype with a flow missing.
- A missing tool or environment: a blocked note, `Next: blocked: no Android build environment: <what is missing>`.

Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] Every screen in the page is a capture of this pass's APK; every tap target a recorded tap.
- [ ] Parity PASS; every happy flow (and in pass E every corner case) walkable from its entry.
- [ ] Blocked screens listed with their reasons, never drawn.
- [ ] The page keeps the run's one file name.
- [ ] The working prototype republished in this pass's mode, under its one file name, selftest PASS, each step's `shots` from this pass's APK, the reviewer's reply on.
- [ ] Pass F: every capture paired with its storyboard step; every difference has a reason or a `PT-SB-DRIFT` flag.
