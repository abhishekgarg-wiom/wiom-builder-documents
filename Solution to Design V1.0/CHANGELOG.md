# Changelog — Solution to Design V1.0

## v1.2 DRAFT — 2026-11-25

Pass E made faster, at Ashish Agrawal's request ("Apply all three", then "add these updates in the rule and add it to the process", 2026-11-25), from the first end-to-end run (CSP Availability R1).

- **Why.** In that run the build lane's own walk (E8) captured 430 screens over about 4 h, and the prototype (E9) then captured 494 of the same screens over 3 h 42 m. QA and coverage started only after E9, so their HOLD and PUSHBACK arrived about 3 h 40 m after the build was ready, and the fix round then faced a full recapture.
- **The build proves itself; the prototype is the one capture** (override 5). E8 walks one capture per corner-case scenario showing that it opens, plus the happy flows; a HOLD-path rebuild walks one proof per fix, plus the happy flows. Every later lane reads E9's capture.
- **QA and coverage pre-check while E9 captures** (§8). From E8 DONE, design-qa and solution-critic-agent (COVERAGE) run side by side with E9 on the build and its own captures (`QA_REPORT.PRE.md`, `COVERAGE.PRE.md`). A HOLD or BLOCK starts the fix round at once, and builder-only items are asked then. After E9 they confirm on the prototype's capture, re-reading only what moved; Gate E reads the confirms. Coverage's format and the critic's COVERAGE mode describe both passes.
- **The HOLD path is narrowed to what changed** (§8, override 6). The rebuild lists, per commit, every prototype screen it can change; E9 recaptures only those, each screen naming its APK, and the page header naming every APK it holds; E10 re-scores only the recaptured screens. The builder may still ask for a full recapture (`RULING E9-SCOPE`).
- **Expected saving**, on a run like the first: about 3–4 h per build round from capturing once, about 3 h 40 m earlier on any HOLD, and about 2 h per fix round from the narrowed recapture.

## v1.1.1 DRAFT — 2026-11-23

One gap fixed, at Ashish Agrawal's go-ahead ("Yes, fix it", 2026-11-23): the run read the app at one commit and built on another.

- **The gap.** S0 fetched the app repo and S2 read the code truth and the baseline at that commit, but F8 cut the build branch from the tip of `master` (or `main`) at build time. Gate W and Gate F can take days, so the build could start from code the run had never read, and nothing made the run notice.
- **The base commit.** The commit fetched at S0 is now each app's base commit for the whole run (`REPO … (base, <app>)`). S2, F1b, E1b and E0 read it; F8 cuts `s2d/<slug>` from it (override 2, R11).
- **Drift check** before F8, E8 and X1 and at every `RESUMED`: how far the app's branch has moved, and which changed files the code truth or baseline cite (`REPO MOVED …`). Nothing the run read changed: carry on, and say so in the next gate turn. Something it read changed, before a build: the builder rules once (`RULING REPO-BASE …`): keep the base (the handoff lists the files for engineering) or move it (code truth re-reads them, the stages they touch go STALE, an existing branch is rebased and rebuilt).
- **Recorded.** The notebook gets the base-commit header line and the `REPO MOVED` and `RULING REPO-BASE` lines; the `BUILT APK` line names the base commit; `SOLUTION_PACKAGE.md` and the handoff's code section carry the base commit and the last drift check. README and the run prompt say the same.

## v1.1 DRAFT — 2026-11-23

The folder is now independent. Ruled by Ashish Agrawal: "Copy them in", then "Make this folder independent" (2026-11-23).

- **Lanes copied in.** `csp-design-builder/` and `customer-design-builder/` hold the same files as V2.0's Implementation Design Agent package (each builder's top-level files, `00-shared/`, `02-implementation-design-agent/`, `90-later-versions/`, `99-reference/`, and the conceptual files the lanes cite, persona-brief among them): 456 files, byte-identical.
- **Org context copied in.** `context/` is the repo's `context/` without its top-level `_maintainer/` working area: 211 files. The one rewrite: in `csp-design-builder/`, the org-context path is rewritten from the repo's `context/` to this folder's, so the CSP lanes read this folder's copy. All 22 rewritten paths resolve with the folder standing alone.
- **`checks/sync_lanes.py`** copies both in (`--build`) and verifies them: byte for byte against their sources inside the repo, or against the file list and hashes in the new `VENDORED.md` when the folder stands alone. The set is read from V2.0's `00-router/split-packages.py`, so it cannot drift from V2.0's own package.
- **Repointed.** `<CSP>` and `<CUS>` now name the copies; the procedure calls the side's own procedure "the I-procedure"; the notebook, workflow agent, reader, flow prototype, agent card, run prompt and manifest cite only paths inside the folder. `s2dcheck.py paths` now fails on any path or link in this folder's own files that leads outside it.
- **README rewritten** for a self-contained folder: what is inside, how the copies are kept current, checks run from inside the folder, decision 1 recorded as ruled.
- **Repo housekeeping.** The 11 `_archive/` and `_maintainer/` folders in the copies are added to both `wiom-v1` stage manifests' exclusions, as was done for V2.0's packages, and `wiom-v1/sources.json` is refreshed; `serve/publish.txt` serves nothing from this folder.
- 21 tests: the copies match `VENDORED.md` is one of them. Verified standalone: the folder copied alone outside the repo passes `paths`, `sync_lanes.py` and every test.

## v1.0.1 DRAFT — 2026-11-23

A cold review of v1.0 against the V2.0 lanes found 24 problems (2 blockers, 6 high). All are fixed:

- **QA would always HOLD (blocker).** The alias table now maps design-qa's F-D check under `EXEMPTION (c)`: the PRD of record, the Gate W confirmation before the first F-stage launch, and the workflow critique, in place of the concept checks. It also maps `STAGE0_CRITIQUE.md`, `CONCEPT_VALUES_CHECK.md`, concept §L/§K and the question bank (N/A).
- **Concept-element IDs unmapped (blocker).** Journey and QA's X10 read the workflow's `HF-` and `S-` ids where they ask for `CE-` ids.
- **Rulings reached no lane.** Every launch now carries notebook §2, §3 and §7 (the workflow of record and every ruling), and the operator writes the workflow's `CONFIRMED` status line on the builder's words.
- **Overrides stated.** Four named overrides of reused lanes (pass scope vs journey R2/R3, the run's branch, per-pass build reports, no final visuals pass) replace "nothing else changes".
- **Gate E always had a way through.** Items no lane can fix (a screen that can't be captured, a case ruled out, a rejected `-AMENDS-F`) are ruled by the builder before Gate E (`RULED` in coverage); a QA S1 only the PRD owner can clear delivers the HOLD package, as in V2.0.
- **Customer side.** The `CHECKPOINTS` and `BELIEF GATE` lines are written at Gate W from the workflow's marked surfaces; no baseline stage (the customer builder has none), so its build check is the package-and-diff check; customer-side spec locks default to Rukmum (decision 11).
- **Two apps.** Code truth, baseline and persona brief are per app; `CC-` and `PRD-` numbers are one series handed out by the operator.
- **Smaller fixes.** Baseline top-ups after F1 and E1 (F1b, E1b); `BUILD_REPORT.F.md` / `.E.md` and a frozen `pass-F/` snapshot at E0; workflow §10 quoted in the pass packages; pass-E copy diffed against pass F (`O-AMENDS-F <key>`); critic trace findings go back to the reader; one start screen for prototype reachability, with push-opened flows walked by hand; pass-F captures shown as compare overlays; X1 before `SOLUTION_PACKAGE.md`; builder-owned `SW-` flags on the Gate W page; gate-log lines aligned (F and E lines name the APK; new `LOCK AUTHORITY`, `APP ORDER`, copy-stage and checkpoint lines); Technician App copy gap declared.
- **Checker.** `CLARIFY` dropped from trace statuses; stories must reach a happy flow; `§F`/`§G` required; `RULED` coverage status; more owner lanes; corner cases from a screen filtered by that screen's app. 20 tests.

## v1.0 DRAFT — 2026-11-23

Created at Ashish Agrawal's request: a builder for the case where the product team shares a PRD with the solution already decided. No conceptual solution is made. A gate shares the solution workflow first, and nothing else starts until it is confirmed (Gate W). The happy flows are then designed, built in the app and shown as an interactive prototype of the APK's screens until the builder is aligned (Gate F), and only after that every corner case (Gate E).

- New: the Solution to Design Agent (procedure skill), the notebook format, the workflow board, the flow prototype skill.
- New sub-agents: prd-reader-agent, solution-workflow-agent, corner-case-agent, solution-critic-agent (PRD, WORKFLOW and COVERAGE modes).
- New formats: `PRD_TRACE.md`, `SOLUTION_WORKFLOW.md`, `CORNER_CASES.md`, `COVERAGE.md`; checked by `checks/s2dcheck.py` (16 tests on a synthetic fixture).
- Reused, by path, from Wiom Unified Design Builder (C+I) V2.0 at `wiom-tech/wiom-builder-documents` main `e213bb5`: the Implementation Design Agent's lanes on both sides, code-truth, persona-brief and wioms-way.
- Built on the five deviations the CSP Availability R1 run (19–20 Nov 2026) had to record against the V2.0 procedure.
