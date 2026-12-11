---
name: s2d-handoff
description: Builds the hand-over from the accepted APK: handoff.md for engineering (the tech page is built and checked locally, never published), the built app page, with the full section set, as the apk-handoff lane, and the prototype for everyone in final mode with the flow chart and a QA test mode. Use when the builder has accepted the solution at Gate E and the run is started with builder:handoff.
---

# Handoff (X1)

Skill lanes (paths relative to `<docs>/Solution to Design V3.0/`):
- CSP: `<CSP>/02-implementation-design-agent/skills/apk-handoff/SKILL.md`, kit beside it
- Customer: `<CUS>/02-implementation-design-agent/skills/customer-apk-handoff/SKILL.md`, kit beside it

Procedure: §9 "X1"; §7 "The base commit" (the drift check before X1); `phases/phase-4-hand-over.md` ("Three linked pages and one file", "What X1 builds", "The canvas matches the APK before the hand-over", "The prototype for everyone"). Contracts RV-3 and RV-20. Read the lane in full: H0–H7 are your steps. Read `01-solution-to-design-agent/skills/working-prototype/SKILL.md` for step 4a.

## Input

`run-state.md`, `MISSION_NOTEBOOK.md` (read only: the `SOLUTION ACCEPTED` line names the APK), `source/` (the PRD), `<app>/PASS_E.md` (comparison only), `BUILD_REPORT.E.md`, the accepted APK in `<app>/build/`, `<app>/prototype.zip`, `<app>/s2d-<slug>-<app>.bundle`.

## Steps

1. **Check the APK** is the one `SOLUTION ACCEPTED` names (the first 12 of its SHA-256). Another APK: `Next: blocked: APK does not match SOLUTION ACCEPTED`.
2. **Drift check before X1** (procedure §7): carry on at the base commit whatever moved; list in the code section the files the app's branch changed since the base, and after a "keep" ruling, the changed files the merge will meet.
3. **H0–H7** of the lane with the **full section set**: screens, APK vs spec, component, web page and copy, tokens, code, lifecycle, gaps, checklist, questions. The prototype stays at the top. Reuse the pass-E capture from `prototype.zip`; recapture only what H2 needs beyond it.
4. **Hand over (RV-3, procedure owner 2026-12-11).** Do not publish the tech page or the real-app prototype as Artifacts. Attach `handoff/handoff.md` to the Linear issue's Resources as `<ticket>_tech_handoff.md`; the links shared are the everyone prototype, the review canvas and the built app page (the pass-E prototype, titled "the built app, every screen"), each linking to the other two; every link inside `handoff.md` must open for its readers.
4a. **The prototype for everyone** (RV-20; `phase-4-hand-over.md`, "The prototype for everyone"). Bring `<app>/prototype/data/` to final: every journey and situation of the accepted build with a plain title, who, when and ends with, situations in plain theme groups branching off their journey step; each step in the final words (`"@key"` from `OUTPUT.md`), its `expect` and its `shots`; every decision with its `pick`, four rows and reason; the flow chart. No code and no em dash anywhere a person reads. `page.json` keeps `canvas_url` (the review canvas's attachment link, which the Guide's hand-over redraw just republished), `built_app_url` (the built app page) and `brief.json`: the final build fails without them. Build `handoff/everyone.html` with `build.py build <app>/prototype/data <app>/handoff/everyone.html --mode final --words <app>/OUTPUT.md --captures <app>/prototype/capture --apk <accepted APK SHA-256>`; `selftest` at 1440 and 500 must PASS, and look at its `shots`, once with `--query qa=1` (test mode). A situation with no captured screen keeps its steps and says "No recorded screen"; list it in `## Done`. Attach it as the next version of `working-prototype-<app>.html`. No Chrome: the procedure's fallback, `app_prototype.py plaincheck` then `app_prototype.py build <handoff.json> handoff/everyone.html --plain <app>/prototype/PLAIN_MAP.json --apk <sha>`, and say why in `## Done`.
5. Notebook lines: `EVERYONE PROTOTYPE PUBLISHED working-prototype-<app>.html v<n> — handoff/everyone.html — from APK <12>; <n> journeys, <m> situations, <k> steps; selftest PASS`, then `CANVAS SYNCED to APK <12> <canvas version>; changed: <boards>` and `HANDOFF PUBLISHED everyone working-prototype-<app>.html v<n> · canvas <link> · built app prototype-<app>.html v<n> · md <ticket>_tech_handoff.md · from APK <12>; parity <result>` (`phase-4-hand-over.md`, "The hand-over line"; never the tech page or tech prototype).

## Next

`Next: guide:package`. Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] Built from the accepted APK; the code section names the base commit and the drift check.
- [ ] The full section set; every checklist item has its status in the APK.
- [ ] Parity PASS; nothing drawn; the review file written by the same build.
- [ ] `handoff/everyone.html` built in `final` mode from the accepted APK, with the brief and the canvas link, selftest PASS (test mode included), attached as the working prototype's next version.
- [ ] The solution page and `handoff.md` list every event's chat and WhatsApp messages in order, buttons only on each channel's last message (`phase-4-hand-over.md`).
