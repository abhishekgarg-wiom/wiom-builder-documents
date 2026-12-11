---
name: s2d-build
description: Builds the run's one mock APK in pass E, the happy flows as the review canvas draws them and a mock scenario per corner case, on the run's one branch, as the ui-builder lane, and writes the build report. Use when the run is started with builder:build.
---

# Build (E8, the run's one build, and rebuilds)

Pass F builds nothing (contracts RV-25): F8 is not run and Review 2 is on the review canvas. A `builder:build` in pass F is a routing error: a blocked note, `Next: blocked: no build in pass F`.

Lanes (paths relative to `<docs>/Solution to Design V3.0/`):
- CSP: `<CSP>/02-implementation-design-agent/agents/ui-builder.md`; the I-procedure's I11 in `<CSP>/02-implementation-design-agent/skills/implementation-design-agent/SKILL.md`
- Customer: `<CUS>/02-implementation-design-agent/agents/customer-ui-builder.md`; the I11 of `<CUS>/02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md`

Procedure: §4 overrides 2, 3 and 5; §7 "The base commit" and "No build in pass F"; §8 "E8 starts on the locked specs", "E8 — the run's one build" and "One APK, captured once" and "When the gate cannot be reached as things stand"; R8, R11, R12. Read the lane and these sections in full.

## Input

The run folder (contracts §6). You read: `run-state.md` (the app `now:`, its base commit), `MISSION_NOTEBOOK.md` (read only: `REPO` and `RULING REPO-BASE` lines), and in the app folder: `PASS_E.md` (with `PASS_F.md` linked), the review canvas (`<app>/review-canvas/png/`, what the happy flows must look like), the locked specs, `OUTPUT.md`, `COMPONENT_SPEC.md`, `MOTION_SPEC.md`, `SHIPPED_BASELINE.md` and `baseline.zip`, (pass E) `CORNER_CASES.md`, `s2d-<slug>-<app>.bundle` when an earlier build made one, and on a rebuild the Guide's handoff note naming what to fix.

## Steps

1. **Environment** as in the machine notes, jadx included. Missing: a blocked note, `Next: blocked: no Android build environment: <what is missing>` (contracts RV-10).
2. **Clone and drift check** (procedure §7). Clone the app repo fresh. `git fetch`, `git rev-list --count <base>..origin/<branch>`. When the tip moved: `git diff --name-only <base> origin/<branch>`, and which of those files `CODE_TRUTH_REPORT.md` or `SHIPPED_BASELINE.md` cite. Put a `REPO MOVED …` line in your notebook lines.
   - Files the run read changed, and the notebook has no `RULING REPO-BASE <app>` naming this tip: stop with a blocked note, `Next: blocked: app branch moved, files the run read changed: <files>`. The Guide asks the builder.
   - Otherwise (nothing the run read changed, or a keep ruling for this tip): go on at the base commit.
3. **Branch.**
   - First build for this app: `git checkout -b s2d/<slug> <base>`.
   - Later builds: `git checkout -b s2d/<slug> <base>`, then `git fetch <bundle> s2d/<slug>` and `git reset --hard FETCH_HEAD`. The branch must match the bundle's tip before you change anything (contracts RV-7).
   - **After a move ruling** (`RULING REPO-BASE … move to <new>`, and the run state's base is the new commit): re-create the branch on the old base from the bundle as above, then `git rebase --onto <new base> <old base> s2d/<slug>`. Conflicts you cannot resolve without a design decision: a blocked note naming the files.
4. **Build as the lane says**, from the pass package and the locked specs only. Its rules hold, with the procedure's additions:
   - Every happy flow runs end to end on mock data and looks as its board on the review canvas; a step the server would do is answered by the mock and listed as a server contract assumption.
   - Every `CC-` row gets a named mock scenario that puts the app into that case, reachable from a scenario list that is itself a tap from the prototype's start screen. CSP: mock flavour only, behind the debug entry. Customer: `qaDebug`-only route.
   - Every flow's entry is reachable by a tap from the start screen; an entry that is only a push or a deep link is named for a capture setup step.
   - A locked spec you cannot build as written: a flag for the Guide with the spec row and the reason; never a design change of your own.
5. **Compile and assemble.** CSP `./gradlew assembleMockDebug`; customer `./gradlew assembleQaDebug -PwiomEnvGate=false`. Commit on `s2d/<slug>`, one commit per logical change.
6. **Smoke test** (override 5): install on a read-only emulator; each happy flow's entry opens and its first move lands; each scenario opens. One capture each. The end-to-end walk is the prototype's capture, next.
7. **Baseline check:** CSP, every changed shipped screen against its `baseline/` capture, row by row, as I11 says; customer, the package-and-diff check its I11 prescribes, with the baseline's rows beside it. The captures are screenshots, not this build's base: a section marked `MAY DIFFER FROM BASE` is checked against its code rows where the two differ, a `CODE ONLY` section against its code rows alone, and a difference the screenshot's older build explains is noted, not a build fault (procedure §8, E8).
8. **Report.** `<app>/BUILD_REPORT.E.md` (override 3): the repo, the base commit and the drift check, the branch tip, the APK's SHA-256, the environment found (JDK, SDK, emulator, jadx versions), each flow's smoke result, the baseline rows, server contract assumptions, and the scenario list (`CC-` id, how to reach it, what it shows). On a rebuild: "Screens this round can change", per commit, listing every screen id in the last `flow.json` the commit can change, erring on the side of more.
9. **Package** in the run folder: the APK in `<app>/build/`, and `git bundle create <app>/s2d-<slug>-<app>.bundle <base>..s2d/<slug>`, each with its SHA-256.
10. Notebook lines: `BUILT APK (pass E) <file> SHA-256 <12> — branch s2d/<slug> @ <tip 12> on base <base 12>`.
11. Go straight on to `skills/s2d-prototype/SKILL.md` in the same run. It writes the run's handoff note.

## Self-check

- [ ] Branch cut from the base commit, re-created from the bundle, or rebased on a move ruling; never pushed; no pull request.
- [ ] Built only from the pass package and the locked specs; no design decision of your own.
- [ ] Built in pass E only; every `CC-` row has a scenario reachable from the start screen; every happy flow as its canvas board.
- [ ] Mock data and scenarios only in the mock flavour or `qaDebug` routes.
- [ ] The build report names the environment, the drift check and every server contract assumption.
