---
name: s2d-baseline
description: Captures the shipped CSP app screens a run touches, from a mock build at the run's base commit, into SHIPPED_BASELINE.md and baseline/, tops it up with screens a pass needs, or re-captures screens after the base commit moves. Use when the run is started with builder:baseline.
---

# Shipped-screen baseline (S2 for CSP; F1b, E1b top-ups)

Lane: `<CSP>/00-shared/agents/code-truth-agent.md`, the "Shipped baseline" stage and "Output — `SHIPPED_BASELINE.md` (stage I1b)" (paths relative to `<docs>/Solution to Design V2.0/`). The I-procedure's I1b row and "Extend the shipped screen; don't replace it" in `<CSP>/02-implementation-design-agent/skills/implementation-design-agent/SKILL.md`. Procedure: §7 "S2, S3", "F1–F6" (F1b), §8 (E1b), "The base commit". CSP only: the customer side has no baseline stage.

## Input

`run-state.md` (the base commit), `MISSION_NOTEBOOK.md` (read only), `PRD_TRACE.md`, `csp/CODE_TRUTH_REPORT.md`, `csp/BASELINE_REQUEST.md` (the screens to capture and how to reach each), and on a top-up the existing `csp/SHIPPED_BASELINE.md` and `baseline.zip`.

## Steps

1. **Environment.** Check JDK 21, `$ANDROID_HOME`, the emulator and an AVD (the machine notes in `AGENTS.md`). Missing: `Next: blocked: no Android build environment: <what is missing>`.
2. **Clone** `wiom-tech/wiom-csp-app-apr09` fresh, `git checkout <base commit>` from the run state. Never a newer tip. Apply only the machine notes' placeholders (git-ignored files). If the mock flavour does not compile at the base commit, stop: `Next: blocked: mock flavour does not build at <base 12>: <first error>`. A patch to make it build is the builder's ruling, never yours.
3. **Build** the mock flavour (`./gradlew assembleMockDebug`, with the `GRADLE_OPTS` note). Record the APK's SHA-256.
4. **Capture** each requested screen on a read-only emulator (`emulator -avd <AVD> -read-only -no-snapshot-save`), reaching it as the request says, with the apk-handoff kit's `capture.py` (`<CSP>/02-implementation-design-agent/skills/apk-handoff/kit/`). One PNG per screen state in `csp/baseline/<screen-id>-<n>.png`. A screen you cannot reach: list it as not captured, with the reason. Never draw it.
5. **Write `csp/SHIPPED_BASELINE.md`** in the lane's format, `@ <base commit>`: per screen, its sections in order, its components, what each tap does, with `file:line` from the code at the base commit and the capture beside it. On a top-up, add rows; never rewrite earlier ones. After a base move (`RULING REPO-BASE … move`), re-capture the requested screens at the new base, keep the old rows and captures marked `superseded <ts>`, and add the new ones.
6. **Package:** `csp/baseline.zip` of `csp/baseline/`, in the run folder, with its SHA-256.
7. Notebook lines: `LAUNCHED code-truth-agent (S2 baseline | F1b | E1b) — out: SHIPPED_BASELINE.md …` and `REPO wiom-tech/wiom-csp-app-apr09 @ <base> (read only)` for the capture build.

## Next

- At S2 (the run state's `Pass: front`): `Next: guide:workflow`.
- A top-up or a re-capture inside a pass: `Next: guide:design`.

Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] Built and captured at the base commit, nothing newer; no repo pushed to.
- [ ] Every requested screen captured, or listed as not captured with its reason.
- [ ] Every claim in `SHIPPED_BASELINE.md` has a capture and a `file:line`.
- [ ] Nothing drawn.
