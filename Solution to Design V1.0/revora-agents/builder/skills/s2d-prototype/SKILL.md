---
name: s2d-prototype
description: Turns the pass's APK into the interactive prototype people align on, made only of emulator captures of the APK's own screens, with every happy flow and in pass E every corner case walkable by tapping. Use when the run is started with builder:build, right after the build.
---

# Prototype (F9, E9)

Skill lane: `01-solution-to-design-agent/skills/flow-prototype/SKILL.md` (paths relative to `<docs>/Solution to Design V1.0/`), which runs the apk-handoff kit:
- CSP: `<CSP>/02-implementation-design-agent/skills/apk-handoff/SKILL.md`, kit in `kit/` beside it
- Customer: `<CUS>/02-implementation-design-agent/skills/customer-apk-handoff/SKILL.md`, kit beside it

Procedure: §4 override 6; §7 "F9 — prototype"; §8 "E9 — prototype"; R8. Contracts RV-3: the page is a file attached to Linear, not a hosted link. Read flow-prototype and apk-handoff in full.

## Input

What `s2d-build` produced in this run (the APK, `BUILD_REPORT.F.md` or `.E.md`), and from the run folder (contracts §6): `SOLUTION_WORKFLOW.md`, `<app>/JOURNEY_MAP.md`, `<app>/PASS_F.md` or `PASS_E.md`, `<app>/visuals/structure/` (comparison only), (pass E) `CORNER_CASES.md` and the last `prototype.zip`.

## Steps

1. **Tools.** The kit needs Python 3, `adb`, `emulator`, `aapt2` and **jadx** (for `apk_truth.py`). jadx missing: install a pinned release in the sandbox if the machine allows (one named version from `https://github.com/skylot/jadx/releases`, its SHA-256 checked and written in the build report; never "latest"); if it cannot be installed, a blocked note, `Next: blocked: no Android build environment: jadx missing`.
2. Follow flow-prototype §2, steps 1–7, exactly: truth, the flow file by flow (one start screen), corner cases from the scenario list (pass E), capture on a read-only emulator, `handoff.json` with the pass's sections, build and check with the kit's `build_handoff.py`, and walk it once in a browser (the machine's browser).
   - After a rebuild (a HOLD fix or a gate change): step 4b. Recapture exactly the screens the build report lists under "Screens this round can change", plus new ones; keep the rest; each recaptured screen's note names its APK; the earlier capture kept as `capture-F<n>/` or `capture-E<n>/` (override 6).
   - Pass E first time: keep the pass-F capture as `capture-passF/`.
3. **Parity must be PASS.** A flow the capture cannot finish: `PT-BLOCKED-<id>`; when the build is at fault, it goes back to the Guide as a flag (the Guide routes a rebuild). A screen reached only from the screen list where the APK reaches it by a tap: `PT-UNREACHED`, back to step 2. Never draw a screen.
4. **Publish (RV-3).** Name the page `prototype-<app>.html` and keep that name for the whole run (pass F, pass E, rebuilds; the handoff reuses it). Rebuild with the file name as the third argument of `build_handoff.py` so `handoff.md` names it. Zip the whole `<app>/prototype/` folder as `<app>/prototype.zip` in the run folder. Attach the page, `handoff.md` and `prototype.zip` to the Linear issue.
5. Notebook lines: `PROTOTYPE PUBLISHED (pass F|E) prototype-<app>.html v<n> — parity <PASS|FAIL> — <screens> screens, <taps> tap targets — flows walkable <ids> — blocked <ids>`.
6. **The run's handoff note**, under this skill, `stages: F8, F9` or `E8, E9`: the APK, the bundle, the build report, the page, `handoff.md`, `prototype.zip` in `## Files written`; the build's flags and `PT-` flags in `## Flags raised`.

## Next

- Pass F: `Next: critic:values`.
- Pass E: `Next: critic:check`.
- Parity FAIL, or a `PT-BLOCKED-` or `PT-SCENARIO-MISSING` flag a rebuild or a lane must answer: list each flag with its evidence in `## Flags raised`, and `Next: guide:design` (the Guide sorts them in fix mode). Never a prototype with a flow missing.
- A missing tool or environment: a blocked note, `Next: blocked: no Android build environment: <what is missing>`.

Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] Every screen in the page is a capture of this pass's APK; every tap target a recorded tap.
- [ ] Parity PASS; every happy flow (and in pass E every corner case) walkable from its entry.
- [ ] Blocked screens listed with their reasons, never drawn.
- [ ] The page keeps the run's one file name.
