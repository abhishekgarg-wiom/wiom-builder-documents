# Changelog — Solution to Design V1.0

## Revora agents v1.1 DRAFT — 2026-11-26

The workflow set up as three Revora agents, at Ashish Agrawal's request ("setup similar for the design", 2026-11-26), on the pattern of the Product team's Revora agents (`skills/product/revora-agents/`, Dhruv Mathur) and Dhruv's guide "Setting up agents in Revora" v0.3. New folder `revora-agents/`; nothing else in this folder changes.

- **Three agents.** Design Guide (talks to the builder, runs the non-cold lanes, keeps the notebook and the run state), Design Critic (the cold lanes: solution-critic, corner-case, wioms-way, design-qa, now truly independent as a separate agent), App Builder (baseline captures, build, prototype, handoff). Rulings by Ashish, 2026-11-26: "3: Guide, Critic, Builder", "Test a Revora machine first", "Yes, open a PR".
- **The rules stay here.** The agents read the procedure, the lanes, the formats, the checks and the org context from this folder at run time; Revora holds only the prompts and 19 thin skills (`s2d-` prefix), each with `check_output.py` and its format files.
- **What Revora changes** is listed once, in `revora-agents/shared/contracts.md` §9 (RV-1 to RV-13): who runs each stage, gate pages as Linear attachments, the notebook written only by the Guide, critic and HOLD loops capped at 2 (at the HOLD cap the builder rules item by item; Gate E still needs SHIP and PASS), no QA/coverage pre-check (one check after E9), the build branch carried between runs as a per-app git bundle, a PM may start a run and names the designer who is the builder, `RESUMED` only after a wait.
- **Tested by hand** (Dhruv's guide §5): a cold agent walked the synthetic payout-delay PRD through every step and ten unhappy paths, acting only from the files. 21 findings, 6 blockers (packets dropping files, no route after `blocked`, the branch-moved path, Gate E asked at the HOLD cap, PRD answers mid-run, a two-app run closing after the first app); all fixed in v1.1: the whole run folder travels as the packet, gate intake handles every reply (gates, parks, blocks, PRD answers, base moves, delegations), copy picks its mode per locked file version.
- **Not yet run in Revora**, and not yet tested on a Revora machine (APK build and emulator).

## v1.3 DRAFT — 2026-11-25

The happy-flow prototype comes faster, and so does every round after Gate F, at Ashish Agrawal's request ("I want the prototype of happy flow to be produced faster so that we can check it and make iterations faster", then "Yes, all of them", 2026-11-25). Each change only overlaps steps, removes repeated work or asks questions sooner: every lane, check and rule stays.

- **Why.** In the first run the path from the PRD to the happy-flow prototype took about 12 h of working time (front 2 h 11 m, pass F about 9 h 45 m), besides the overnight wait and the lock review. Of that: the 14 questions the lanes raised for the builder were held until Gate L·F, and his answers then re-ran hierarchy, components, specs and frames (1 h 13 m); the comms and glossary locks came in a second sitting (38 m); copy waited for the lock (39 m); the build walked the happy flows (23 m) and the prototype then prepared (46 m) and captured them again; components spent 1 h 42 m finding its way through 16,000 lines of design system; each critic needed three rounds (30 m).
- **Questions asked as lanes finish** (§7 F1–F6). Every flag only the builder can rule is asked before the next lane launches, one at a time with the recommended option first, so no later lane is built on an answer that changes. If the builder cannot be reached, the next lane goes on with the recommended option, marked `pending ruling`; only an answer that differs re-runs anything, narrowed to what it touches.
- **One lock sitting** (§7 Gate L·F). The four drafts, the comms spec's string hand-off and the glossary rows are locked together, with F6's open items asked first.
- **Copy drafts during the lock review** (override 7). copy-agent drafts in its work folder while the lock authority reviews, and its JUDGMENT and PC items are asked in the same sitting; it writes `OUTPUT.md` only after the lock, once the locked files' SHA-256 match what it drafted from (K0b). The copy-stage gate and R5 still hold for every string the run keeps.
- **Comms and language run beside hierarchy and components** (§6 on-demand lanes): comms reads only the journey, persona and attention; language only the terms.
- **A design-system index** (`checks/ds_index.py`, written while Gate W waits): every file, heading and table of the copied design system with its line number (16,000 lines → about 1,300). It restates no rule; the components lane still opens and cites the skills.
- **The capture is the walk** (override 5 extended to F8). The build smoke-tests each happy flow's entry; flow-prototype starts with the build, prepares its flow file while F8 codes, captures once when the APK lands, and F10 runs on that capture beside the page build.
- **Critic self-check** (prd-reader, solution-workflow). Each author applies its critic's checks to its own file before handing over; the critic still checks cold.
- **Changes asked at Gate F, narrowed** (§7, override 6 extended). Every later lane writes only the change for the screens and keys it touches; the lock covers only amended rows; copy redoes only changed keys; only changed screens are recaptured, with a "Changed since the last version" table; values re-scores only those. Gate E's changes are handled the same way.
- **Expected saving**, on a run like the first: the PRD to the happy-flow prototype in about 6 h 35 m of working time instead of about 12 h; a one-screen change after Gate F in about 1.5–2.5 h instead of 6–7 h. The components estimate (about 50 m saved) is to be tested on the next run.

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
