---
name: s2d-baseline
description: Writes the shipped-screen baseline for a run's app (CSP or customer), SHIPPED_BASELINE.md and baseline/, with captures copied from the app's screenshot repo and rows read from the app's code at the run's base commit; tops it up with screens a pass needs, or re-picks captures after the base commit moves. Nothing is built. Use when the run is started with builder:baseline.
---

# Shipped-screen baseline (S2; F1b, E1b top-ups)

Lane: `<CSP>/00-shared/agents/code-truth-agent.md`, the "Shipped baseline" stage and "Output — `SHIPPED_BASELINE.md` (stage I1b)" (paths relative to `<docs>/Solution to Design V2.0/`), changed by **procedure override 10**: the captures come from the app's screenshot repo, never from a build. The customer side uses the same format, with `<CUS>/00-shared/agents/customer-code-truth-agent.md` for reading its code. The I-procedure's I1b row and "Extend the shipped screen; don't replace it" in `<CSP>/02-implementation-design-agent/skills/implementation-design-agent/SKILL.md`. Procedure: §4 override 10; §7 "S2, S3", "F1–F5" (F1b), "The base commit"; §8 (E1b).

| App | Code (rows) | Screenshots (captures) |
| --- | --- | --- |
| CSP | `wiom-tech/wiom-csp-app-apr09` at the base commit | `wiom-tech/csp-app-screenshots`, `main` |
| Customer | `wiom-tech/customer-app-kotlin` at the base commit | `wiom-tech/customer-app-screenshots`, `main` |

## Input

`run-state.md` (the base commit, and the `SCREENSHOTS` commit once one is recorded), `MISSION_NOTEBOOK.md` (read only), `PRD_TRACE.md`, `<app>/CODE_TRUTH_REPORT.md`, `<app>/BASELINE_REQUEST.md` (the screens to capture, the code files that render each, the screenshot flows likely to show it), and on a top-up the existing `<app>/SHIPPED_BASELINE.md` and `<app>/baseline.zip`.

## Steps

1. **Clone both repos, read only.** The app repo fresh, `git checkout <base commit>` from the run state, never a newer tip. The screenshot repo as a partial clone: `git clone --filter=blob:none --no-checkout https://github.com/<screenshot repo>.git`. At S2, and after a base move, record its commit; on a top-up, read at the commit the run already recorded. Both repos are private. No read access to the screenshot repo: write every requested screen as `CODE ONLY` (`CD-NO-CAPTURE`, "no read access"), put the access request in `## Questions for a person`, and go on (procedure §7, S0). Nothing is built and no emulator is started.
2. **Find each requested screen in the screenshot runs.** List the flows (`git ls-tree -d --name-only HEAD`) and each candidate flow's steps (`git ls-tree --name-only HEAD '<folder>/'`); the folder names (CSP `<area>__<flow>`, customer a plain name) and the step names (`tapOnElement-<label>`, `assertCondition-<id>`) say where a screen appears. Read an image with `git show <commit>:'<folder>/<file>' > <tmp>.png`, and look at it.
3. **Pick a settled frame.** The step where the screen has settled (after its `waitForAnimationToEnd`, or the `assertCondition` naming one of its elements): never a loading skeleton, a permission dialog or a frame mid-animation, unless that state is the one requested. `final.png` is not always settled. One file per requested state.
4. **Copy it unchanged** to `<app>/baseline/<screen-id>-<n>.png`: byte for byte (`git show`), never cropped, resized, retouched or annotated. Its run date: `git log --diff-filter=A -1 --format='%cs %s' -- '<folder>/<file>'` gives the commit that added it; the run date is the date its message gives for the runs ("(Nov 24 runs)"), else the date of the repo's commit before it.
5. **Write `<app>/SHIPPED_BASELINE.md`** in the lane's format, `@ <base commit>`: per screen, its sections in order, its components, what each tap does, with `file:line` from the code at the base commit, and its captures in override 10's form: the header names the source once (`- **Captures:** \`<owner/repo>\` @ \`<commit>\`, Maestro runs of <date>`), and each section pairs each capture with its screenshot, one per line (`` `baseline/<file>.png` ← `<folder>/<file>.png` ``; `…/` repeats the folder before). The "Renderer selection" line gives the flag or state from the code, and what the capture shows of it.
   - **Older than the base?** End each section with a `Freshness:` line, worked out as override 10 says: the app commit the screenshots stand on (the version a capture prints, else the branch's first-parent commit at the run date), then `git diff --name-only <that commit> <base> -- <the files that render it>`. Nothing: `FRESH`. Anything: `MAY DIFFER FROM BASE <commits>`, with `CD-STALE`. The code rows win where the two differ.
   - **No run shows it:** the section is `CODE ONLY`, with `CD-NO-CAPTURE` and the folders searched. Never build to capture it, and never draw it.
   - Names, numbers and addresses on a screenshot are Maestro test data: never written into a row as fact.
   - On a top-up, add sections; never rewrite earlier ones. After a base move (`RULING REPO-BASE … move`), re-pick the requested screens from the fresh screenshot commit and re-run the freshness check at the new base; keep the old rows and captures marked `superseded <ts>`, and add the new ones.
6. **Check:** `python3 <docs>/Solution to Design V2.0/01-solution-to-design-agent/checks/s2dcheck.py baseline <app>/SHIPPED_BASELINE.md --screens <screenshot clone>`. Fix every FAIL line; record the result in `## Checks run`.
7. **Package:** `<app>/baseline.zip` of `<app>/baseline/`, in the run folder, with its SHA-256.
8. Notebook lines: `LAUNCHED code-truth-agent (S2 baseline | F1b | E1b) — out: SHIPPED_BASELINE.md …`, at S2 or after a base move `SCREENSHOTS <owner/repo> @ <commit> (<app>) — <n> flows, latest run <date>`, and `CHECK baseline <app> — …` with the screens captured, `CODE ONLY` and `MAY DIFFER FROM BASE`.

## Next

- At S2 (the run state's `Pass: front`): `Next: guide:workflow` once every app in the run has its baseline. With two apps, do both in this one run.
- A top-up or a re-pick inside a pass: `Next: guide:design`.

Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] Rows read at the base commit; captures from the recorded screenshot commit; nothing built; no repo pushed to.
- [ ] Every requested screen has a settled capture, or is `CODE ONLY` with the folders searched.
- [ ] Every capture is a byte-identical copy naming its source (`s2dcheck.py baseline` PASS).
- [ ] Every captured section has a `Freshness:` line; `MAY DIFFER FROM BASE` and `CD-STALE` where the code changed since the screenshots' build.
- [ ] Nothing drawn, and no test data written as fact.
