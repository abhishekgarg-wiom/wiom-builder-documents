---
name: s2d-handoff
description: Builds the engineering handoff page and its review file from the accepted APK, with the full section set, as the apk-handoff lane. Use when the builder has accepted the solution at Gate E and the run is started with builder:handoff.
---

# Handoff (X1)

Skill lanes (paths relative to `<docs>/Solution to Design V2.0/`):
- CSP: `<CSP>/02-implementation-design-agent/skills/apk-handoff/SKILL.md`, kit beside it
- Customer: `<CUS>/02-implementation-design-agent/skills/customer-apk-handoff/SKILL.md`, kit beside it

Procedure: §9 "X1"; §7 "The base commit" (the drift check before X1). Contracts RV-3. Read the lane in full: H0–H7 are your steps.

## Input

`run-state.md`, `MISSION_NOTEBOOK.md` (read only: the `SOLUTION ACCEPTED` line names the APK), `source/` (the PRD), `<app>/PASS_E.md` (comparison only), `BUILD_REPORT.E.md`, the accepted APK in `<app>/build/`, `<app>/prototype.zip`, `<app>/s2d-<slug>-<app>.bundle`.

## Steps

1. **Check the APK** is the one `SOLUTION ACCEPTED` names (the first 12 of its SHA-256). Another APK: `Next: blocked: APK does not match SOLUTION ACCEPTED`.
2. **Drift check before X1** (procedure §7): carry on at the base commit whatever moved; list in the code section the files the app's branch changed since the base, and after a "keep" ruling, the changed files the merge will meet.
3. **H0–H7** of the lane with the **full section set**: screens, APK vs spec, component, web page and copy, tokens, code, lifecycle, gaps, checklist, questions. The prototype stays at the top. Reuse the pass-E capture from `prototype.zip`; recapture only what H2 needs beyond it.
4. **Publish (RV-3)** under the run's page name, `prototype-<app>.html`, as its next version, so reviewers keep one file; `handoff/handoff.md` is the review file from the same build. Attach both to the Linear issue.
5. Notebook lines: `HANDOFF PUBLISHED prototype-<app>.html v<n> — review file handoff/handoff.md — APK <12> — parity <result>`.

## Next

`Next: guide:package`. Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] Built from the accepted APK; the code section names the base commit and the drift check.
- [ ] The full section set; every checklist item has its status in the APK.
- [ ] Parity PASS; nothing drawn; the review file written by the same build.
