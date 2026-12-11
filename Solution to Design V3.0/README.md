# Solution to Design V3.0

**Status:** v3.0 · 2026-12-07 · grown from V2.0 after its first real task (PLA-284, the net-box return): plain Review 1 brief and ticket for the design owner, per-app sign-off owners, a prototype for everyone at hand-over, FEEDBACK.md with one pull request per task. V2.0 history below.

**V2.0 status (history):** v2.0 DRAFT, awaiting Ashish Agrawal's lock · **Built:** 2026-11-23 · pass-E and happy-flow speed-ups 2026-11-25 · the storyboard at Gate W·V 2026-11-26 · the agent owns the solution within its mandate 2026-11-30 · shipped screens from the screenshot repos 2026-12-01 · **To run it:** paste [`RUN_PROMPT.md`](RUN_PROMPT.md) to Claude with this folder's path and the PRD.

> **What's changing and why:** [`IMPROVEMENTS.md`](IMPROVEMENTS.md).
>
> **New here? Read [`HOW_IT_WORKS.md`](HOW_IT_WORKS.md) first**: the whole process on one page, in plain words: 4 phases, the 3 reviews you take part in, and what every code in these files means.

The product team has written a PRD and the solution is already decided. This folder takes that PRD to **the solution inside the app**: the CSP app or the customer app, the main journeys first drawn on a screen canvas for Review 2, then built once as a mock APK, shown as an interactive prototype of the APK's own screens, and handed over as three linked pages (the prototype for everyone, the review canvas, the built app) plus `handoff.md` for engineering on the ticket.

It has no diagnosis and no conceptual stage. In their place is one gate of its own, **Gate W·V**: the **solution workflow** and a **storyboard** of its happy flows, phone screens drawn on the shipped app's own screenshots (from the app's screenshot repo, nothing built) and the design system's parts, which the builder reviews working on the Review 1 prototype, and locks, about two hours into a run, before anything else is designed. Then it works in two passes: the **happy flows** first, designed, built and shown as a prototype until the builder is aligned, and only then **every corner case**, the same way.

## A folder that stands on its own

Everything a run needs is inside this folder. Copy it anywhere, or share it with someone who has nothing else from the repo, and it runs.

| Inside | What it is |
|---|---|
| `01-solution-to-design-agent/` | **The new part.** The Solution to Design Agent, its five sub-agents, four skills, five file formats, the storyboard kit and the checks |
| `csp-design-builder/` | **The CSP-side lanes**, for the CSP app and the Technician App: the Implementation Design Agent's journey, hierarchy, components, motion, specs, structure visuals, copy, build, APK handoff, values and QA lanes, plus code-truth, the shared rulebook and design doctrine, and the persona-brief skill |
| `customer-design-builder/` | **The customer-side lanes**, for the customer app: the same set, plus the customer builder's payment-flows, recharge-understanding and belief-stabilization lanes |
| `context/` | **The org context** the lanes read: terminology, company and solution context, the CSP and customer OS rules, the workflow context, the organisation synthesis |
| `VENDORED.md` | Where every copied file came from, its hash, and the one path rewrite made |
| `revora-agents/` | **The same workflow as three Revora agents** (Design Guide, Design Critic, App Builder): their prompts, skills and shared rules. They read everything else from this folder at run time. DRAFT, not yet run end to end |

The two builder folders and `context/` are copies. They come from Wiom Unified Design Builder (C+I) V2.0 and from the repo's `context/` in `wiom-tech/wiom-builder-documents`. They are the same set of files V2.0's own Implementation Design Agent package carries, byte for byte, with one change: in `csp-design-builder/`, the path to the org context is rewritten to lead to this folder's `context/` instead of the repo's. Nothing in a run reaches outside this folder, except the app repos it builds and reads.

## Which builder to use

| You have | Use |
|---|---|
| A PRD with the solution decided ("we know what to build") | **This folder** |
| A problem, a symptom or a metric, and no decided solution | Wiom Unified Design Builder (C+I) V2.0, in `wiom-tech/wiom-builder-documents`: its router, then the Conceptual Design Agent (two concepts) and the Implementation Design Agent |

## The flow

```mermaid
flowchart TD
  P([PRD from the product team]) --> S0[S0 Intake<br/>PRD copied unchanged · app named · repos fetched]
  S0 --> S1[S1 PRD trace<br/>prd-reader-agent]
  S1 --> S1b[S1b PRD critique<br/>solution-critic-agent]
  S1b --> S2[S2 Today in the app<br/>code-truth · shipped baseline from the<br/>screenshot repos, per app, no build]
  S2 --> S3[S3 Who<br/>persona-brief, from the canon]
  S3 --> S4[S4 Solution workflow<br/>solution-workflow-agent]
  S4 --> S4b[S4b Workflow critique] --> S4c[S4c Workflow page]
  S4 --> S4d[S4d Storyboard<br/>storyboard-agent, beside the critic]
  S4d --> S4e[S4e Storyboard page<br/>a record]
  S4e --> S4f[S4f Review 1 working prototype<br/>the one review link]
  S4c --> GW{{Gate W·V · the builder<br/>reviews and locks the workflow<br/>and its storyboard}}
  S4f --> GW
  GW -. "change notes: redraw<br/>the touched screens" .-> S4d
  GW --> F15[F1–F5 Happy flows, formalised<br/>from the locked storyboard]
  F15 --> GLF{{Gate L·F<br/>spec lock}}
  GLF --> F7[F7 Copy] --> F9[F9 Review canvas<br/>every screen drawn, no build]
  F9 --> F10[F10 Values, on the canvas renders]
  F10 --> GF{{Gate F · the builder<br/>checks the drawn screens against<br/>the storyboard}}
  GF --> E0[E0 Corner-case scan<br/>corner-case-agent, cold]
  E0 --> E15[E1–E5 Every corner case<br/>the same lanes, whole solution]
  E15 --> E6[E6 Structure frames] --> GLE{{Gate L·E<br/>spec lock}}
  GLE --> E7[E7 Copy] --> E8[E8 The one build<br/>happy flows + a scenario per case]
  E8 --> E9[E9 Prototype, the first capture] --> E1012[E10 Values · E11 QA and E12 Coverage confirm]
  E8 --> PRE[E11 QA · E12 Coverage pre-check<br/>while E9 captures]
  PRE -. "HOLD or BLOCK: fix, rebuild,<br/>recapture changed screens" .-> E8
  PRE --> E1012
  E1012 --> GE{{Gate E · the builder<br/>accepts the whole solution}}
  GE --> X1[X1 Hand-over: three linked pages<br/>prototype for everyone · review canvas · built app<br/>+ handoff.md on the ticket]
  GF -. "change asked" .-> F15
  GE -. "change asked" .-> E15
  F15 -. "PRD wrong or silent" .-> Q([PRD- question to the PRD owner])
  E15 -. "PRD wrong or silent" .-> Q
```

## The gates

The builder is the person who runs the prompt. They run every review and hold Gate F (Review 2) and every `DD-` ruling. Gates W·V, L·F, L·E and E need a yes from any one design owner of the app (procedure §2, `01-solution-to-design-agent/skills/solution-to-design-agent/reference/sign-offs.md`): customer app, Rukmum Vatsalya or Abhishek Garg; CSP app, Vikash Singh, Saad Beg or Saurav Keshari; iOS and other platforms, Abhishek Garg or Ashish Agrawal; Ashish Agrawal for anything. A builder who is an owner signs with their own yes. At Review 1 the agent drafts a Linear ticket for the owner and creates it on the builder's OK. Each gate is one question, answered in the holder's own words (in chat, as a Linear comment, or quoted in a relay), recorded with their name and the time.

| Gate | When | What the builder sees | The question | Passes on |
|---|---|---|---|---|
| **W·V** · solution workflow and storyboard | after S4f, about two hours in | **the working prototype**, the one review link (builder's rule 2026-12-06): every flow and known corner case playing, every channel's phone side by side with on/off toggles, an A/B(/C) switch per open decision that redraws the screens, the suggested option preselected, each option compared on four objective rows (effect on the goal, customer effort, risk, team effort) with the reason for the suggestion, a simulator, a case picker, a Flow chart tab, and the workflow write-up as "Solution notes". The storyboard and workflow pages are built and published as records and inputs, not sent for review | "Is this the solution to build? Reply Lock it, with any picks or changes." | `WORKFLOW CONFIRMED v<n>` and `STORYBOARD LOCKED v<m>`, in the same minute |
| **L·F** · spec lock | after F5 | the spec drafts for the happy flows, beside the locked storyboard and any ruled departure from it; under a standing lock, only the exception list | lock or amend | `SoT LOCKED (pass F)`, or `SoT LOCKED (pass F, by exception)` |
| **F** · happy flows | after F10 | **the review canvas** (from the 2026-12-10 update): every screen of the main journeys and the known unusual situations drawn from the screenshot repo, one board per case, labelled arrows, new or changed parts framed orange; no build. Before the 2026-12-10 update: the working prototype in review2 mode and the interactive prototype: the pass-F APK's own screens in a phone frame, each happy flow walkable by tapping, led by the screens that differ from the locked storyboard (each capture can be laid over its storyboard screen); the values verdict; open flags and PRD questions | "Are the happy flows right as built: the storyboard you locked, with these differences?" | `HAPPY FLOWS ALIGNED`, on a named APK |
| **L·E** · spec lock | after E6 | the amended specs, beside structure frames of the whole solution; under a standing lock, only the exception list | lock or amend | `SoT LOCKED (pass E)`, or `SoT LOCKED (pass E, by exception)` |
| **E** · corner cases and the whole solution | after E12 | the same prototype links (the working prototype in review3 mode), now with every corner case opening from its scenario; every change to a happy flow, with both captures; QA, values and coverage | "Accept this as the solution: the happy flows and every corner case, as built?" | `SOLUTION ACCEPTED`, on a named APK |

**How Gate W·V works.** The storyboard is drawn while the workflow critic runs, and the working prototype is built on it, so the first thing the builder sees, about two hours into a run, is the solution working, not a workflow in text. They tap through, flip each decision's switch (the screens redraw), and reply in chat with their picks, any change, and "Lock it". (Since 2026-12-06 the storyboard page's own marks and Lock are no longer the way in; it stays a record.) A change round redraws only the touched screens, in minutes, on the same link. A pick or a page lock is never the ruling: the operator quotes each back in chat, and the builder's words there are what the gate records. After the lock, pass F formalises what was locked and checks every rule; a lane that has to depart from the storyboard asks at once, with both screens side by side. Pass F draws no structure frames: the locked storyboard stands in their place.

A change asked at a gate goes back to the lane that owns it; everything after that lane runs again, narrowed to the screens and keys the change touches (only the changed screens are recaptured), and the gate is asked again. Questions a lane raises for the builder are asked as soon as that lane finishes, not held for the next gate, so no later lane is built on an answer that changes (unless a delegation covers them, below). A change that departs from the confirmed workflow amends the workflow first, and the builder confirms the amended version. What no lane can fix (a screen the capture cannot reach, a case the builder would rather rule out) is put to the builder one item at a time before Gate E, so the gate always has a way through.

**Who decides what (v1.5).** The agent owns the solution within its mandate: the PRD, the workflow and storyboard locked at Gate W·V, and every ruling. Inside it, the agent chooses how the work runs. Lanes start as soon as their inputs exist, side by side or two at a time. When lanes disagree, the agent reconciles their files itself, and it repairs a fault a check finds. Each change is a new revision with a logged line, and the file's checks run again. The agent asks whoever holds the decision for anything that changes the mandate. Two standing rulings are offered once, right after Gate W·V:
- a **delegation**: routine lane questions take the lane's recommended option without being asked one by one, and they are shown in one block at the next gate, where any can be overturned;
- a **standing lock**: the spec drafts are locked by exception. The lock authority sees only what departs from the storyboard, the workflow or the PRD, plus copy's questions.

Never delegated: a gate answer, a `DD-` decision, copy's JUDGMENT and PC items, an item with no recommendation, a change to an aligned happy flow or a departure from the locked storyboard, a shipped section moved or removed, a term or glossary ruling, an item from a file the agent wrote itself, and anything that removes a corner case from the build. In pass E, a check (`s2dcheck.py amends`) lists every pass-F row that changed, flagged or not, and each goes to the builder at Gate E. The agent never writes a Hindi string or an independent lane's verdict. The cold corner-case scan, QA, coverage, values, the builds and the prototypes from the APK are never skipped.

## Happy flows first, then corner cases

- **The happy flows** are the paths a user takes when everything goes as the PRD intends: one at least for every PRD story the app carries. In pass F every lane covers only them, including the loading and success states on their path. No refusal, error, race or expiry is designed or built yet.
- **Corner cases** are everything else. The workflow lists the ones the PRD already names. After Gate F, corner-case-agent scans every happy flow, cold, against twelve classes (refusal, boundary, race and duplicate, timing, failure, offline and slow, role and permission, data shape, entry and re-entry, collision with another feature, reversal, silence and understanding). Pass E then re-runs every lane over the whole solution.
- **The happy flows stay as aligned.** A lane in pass E that cannot serve a corner case without changing a happy flow raises a `-AMENDS-F` flag, and the change goes to the builder at Gate E as its own question.
- **Every corner case is reachable in the prototype.** The pass-E build gives each case a mock scenario (CSP: in the mock flavour, behind the debug entry; customer: a `qaDebug`-only route), and the prototype opens each case from its scenario.

## What is new, and what is copied in

| | Lane | What it does |
|---|---|---|
| New | `solution-to-design-agent` (skill: the operator is the agent) | Runs S0 to X1 and owns the solution within its mandate: sequences the lanes, reconciles and repairs their outputs on the record, asks the gates, keeps the notebook, assembles. Never a Hindi string, an independent verdict or a gate answer |
| New | `prd-reader-agent` | S1: the PRD, item by item, in `PRD_TRACE.md`: who each item is for, which app, what the user meets |
| New | `solution-critic-agent` | Independent check in three modes: PRD (S1b), WORKFLOW (S4b), COVERAGE (E12) |
| New | `solution-workflow-agent` | S4: the solution workflow: states, happy flows, known corner cases, screens, entry points, decisions, trace map |
| New | `solution-workflow-board` (skill) | S4c: the workflow page, the full text the Gate W·V page links to |
| New | `storyboard-agent` | S4d: each happy flow drawn as phone screens, each open decision as a board; every change round at Gate W·V |
| New | `review-prototype-agent` | S4f: the Review 1 working prototype, the one review link, rebuilt on every workflow or storyboard version until the lock |
| New | `working-prototype` (skill and kit) | The one prototype format for every person-facing stage (procedure owner, 2026-12-07): every channel's phone side by side, the other people played from a panel, step and replay, notes, a Flow chart tab; modes `first` (S1c), `review1` (S4f, switches with four objective rows), `review2` and `review3` (the real captures), `final` (X1, the page for everyone with test mode); one link republished per stage; `build.py` with a data check and a headless selftest |
| New | `solution-storyboard` (skill and kit) | S4e: the Gate W·V page built from `storyboard.json` with the kit (design-system parts, captures, review store), the review read back, the lock and the screens exported for Gate F |
| New | `corner-case-agent` | E0: the cold corner-case scan |
| New | `review-canvas` (skill and kit) | F9, Review 2 (2026-12-10 update): every screen of the main journeys and the known unusual situations, redrawn from the screenshot repo on a Design canvas; one board per case, labelled arrows, new or changed parts framed orange; no build |
| New | `flow-prototype` (skill) | E9 (F9 before the 2026-12-10 update): the prototype made from the APK, with the apk-handoff kit; at X1, `app_prototype.py` makes the tech prototype (checked locally, never published); its plain page from `PLAIN_MAP.json` is the fallback for everyone when the working-prototype kit cannot run |
| New | `solution-notebook` (skill) | The notebook's format |
| New | `checks/s2dcheck.py` | Mechanical checks of the trace, workflow, storyboard, corner cases, coverage and this folder's own paths; that the customer lanes' context paths resolve in `context/`; and what pass E changed in the pass-F files (`amends`) |
| New | `checks/sync_lanes.py` | Copies the lanes and the org context in, or verifies them |
| Copied | code-truth, persona-brief, journey, hierarchy, ui-elements, wiom-motion, spec-author, visual-render, copy, ui-builder, apk-handoff, wioms-way, design-qa; on demand attention, comms, language, measurement, ds-steward; customer payment-flows, recharge-understanding, belief-stabilization | Run from `csp-design-builder/` or `customer-design-builder/` in this folder, as general-purpose subagents with their file's text verbatim |

**How the copied lanes are run.** They were written for a run that starts from a confirmed concept. Here the PRD and the confirmed workflow stand in for it, recorded in the notebook as `EXEMPTION (c) — PRD of record`. Every launch carries an alias table (procedure §4): where a lane's file says `SOLUTION_CONCEPT.md` it reads `SOLUTION_WORKFLOW.md` and the PRD, and its concept-element IDs become the workflow's flow and screen IDs; `DIAGNOSIS.md` becomes the PRD's objective and guardrails; QA's concept checks are replaced by checks on the PRD of record and the Gate W·V confirmation; a return to the conceptual agent becomes a question for the PRD owner. Nine named overrides (pass scope, the run's branch, per-pass build reports, no final visuals and no pass-F frames, the capture is the walk, partial recapture, copy drafts during the lock review, the locked storyboard bounds pass F, one context for both sides) are stated on every launch; everything else in a copied lane binds as written. The copies are never edited here (see "Keeping the copies current").

## The apps

| App | Built from | Branch | Build |
|---|---|---|---|
| CSP app | `https://github.com/wiom-tech/wiom-csp-app-apr09` | `master` (never `main`) | mock flavour, `./gradlew assembleMockDebug` |
| Customer app | `https://github.com/wiom-tech/customer-app-kotlin` | `main` | `qaDebug`, `./gradlew assembleQaDebug -PwiomEnvGate=false` |

- A standalone clone, fetched fresh for the run. The commit fetched at intake is the run's **base commit**: the code truth and the shipped-screen baseline's rows are read at it, and the run's **one local branch** `s2d/<slug>` is cut from it, so the build changes the code the run actually read. Pass F builds the happy flows on it; pass E extends it. The branch is never pushed, and no pull request is opened unless the builder asks.
- **What the app looks like today comes from its screenshot repo, not a build** (override 16). Nothing is built and no emulator runs before the run's one build (E8; the 2026-12-10 update).

  | App | Screenshots | What they are |
  |---|---|---|
  | CSP app | `https://github.com/wiom-tech/csp-app-screenshots` (`main`, private) | Maestro runs of 78 flows (Nov 24 runs), one folder per flow (`<area>__<flow>`), one PNG per step plus `final.png` |
  | Customer app | `https://github.com/wiom-tech/customer-app-screenshots` (`main`, private) | Maestro runs of 20 flows (Nov 29 runs), one folder per flow, one PNG per step plus `final.png` |

  The run pins each repo at a commit (`SCREENSHOTS` line). S2 picks the settled frame of each shipped screen a flow touches and copies it unchanged into `<app>/baseline/`, naming the screenshot it came from; `s2dcheck.py baseline` checks every copy byte for byte at the recorded commit. The repos do not say which app build the runs were made on, so S2 finds it (the version a screenshot prints, else the branch's commit on the run date) and marks each capture whose screen's code changed since then `MAY DIFFER FROM BASE`; the code at the base commit wins where they differ. A screen no run shows is `CODE ONLY` and is drawn from the kit on the storyboard. Both apps now have a baseline.
- Before each build and before the handoff, the run checks whether the app's branch has moved on since. If it changed files the run read, the builder chooses: keep building on the base commit (the handoff then lists those files for engineering), or move the run to the new commit (the code truth re-reads them and the stages they touch re-run). The base never moves without the builder's words.
- Every other Wiom repo is read only, from a fetched clone at a recorded commit. The list is in each builder's Boundary Map (`csp-design-builder/00-shared/rulebook/README.md` §2e, `customer-design-builder/00-shared/rulebook/README.md` §2f). A change the design needs in another repo (a backend rule, a message template) is a flag naming that repo, never made, and never faked in the UI as if shipped.
- A PRD whose screens live in the Technician App has no build source here yet: the run asks the builder for the repo and branch.
- No Android build environment: the run pauses at the build and says what is missing. It never shows a drawn prototype instead.

## A run's files

All in a `design-runs/` folder beside the work, never inside this folder.

```
design-runs/<slug>/
  MISSION_NOTEBOOK.md  source/  PRD_TRACE.md  PRD_CRITIQUE.md
  SOLUTION_WORKFLOW.md  WORKFLOW_CRITIQUE.md  SOLUTION_WORKFLOW.html
  storyboard.json  STORYBOARD.md  STORYBOARD.html  STORYBOARD_REVIEW.md  storyboard/png/
  csp/ or customer/      everything that differs by app, both passes:
    CODE_TRUTH_REPORT.md  SHIPPED_BASELINE.md  baseline/  PERSONA_BRIEF.md
    JOURNEY_MAP.md … OUTPUT.md  visuals/structure/  PASS_F.md  PASS_E.md  pass-F/  CORNER_CASES.md
    BUILD_REPORT.F.md  BUILD_REPORT.E.md  build/  prototype/ (PLAIN_MAP.json)  handoff/ (everyone.html)
    WIOMS_WAY_SCORECARD.F.md  WIOMS_WAY_SCORECARD.md  QA_REPORT.md  COVERAGE.md
  SOLUTION_PACKAGE.md    assembled after the handoff
```

## Folder map

```
README.md · RUN_PROMPT.md · MANIFEST.md · CHANGELOG.md · VENDORED.md
01-solution-to-design-agent/                the new part
  README.md                                 the agent card
  skills/solution-to-design-agent/SKILL.md  the procedure: the agent itself
  skills/solution-notebook/SKILL.md         MISSION_NOTEBOOK.md format
  skills/solution-workflow-board/           the workflow page: SKILL.md, template.html
  skills/solution-storyboard/               the Gate W·V page: SKILL.md, kit/ (storyboard.html, build_storyboard.py, PARTS.md)
  skills/review-canvas/                     F9, Review 2: SKILL.md, kit/ (parts.py, board.py, build.py, flatten.py, render_png.sh), example/
  skills/flow-prototype/SKILL.md            E9 and the hand-over prototype, from the APK
  skills/working-prototype/                 the one prototype format: SKILL.md, kit/ (build.py, the page), example/
  agents/                                   prd-reader · solution-critic · solution-workflow · storyboard · corner-case
  formats/                                  prd-trace · workflow · storyboard · corner-cases · coverage
  checks/                                   s2dcheck.py, sync_lanes.py, tests and a synthetic fixture
csp-design-builder/                         copied: the CSP-side lanes (00-shared, 02, 90, 99, cited 01 files)
customer-design-builder/                    copied: the customer-side lanes (the same, plus _build/)
context/                                    copied: the org context (without its _maintainer/ working area)
revora-agents/                              the workflow as three Revora agents: shared/contracts.md, guide/, critic/, builder/
```

## Checks

Run from inside this folder:

```bash
python3 01-solution-to-design-agent/checks/s2dcheck.py paths
```

```bash
python3 01-solution-to-design-agent/checks/s2dcheck.py context
```

```bash
python3 01-solution-to-design-agent/checks/sync_lanes.py
```

```bash
python3 -m unittest discover -s 01-solution-to-design-agent/checks -v
```

- `s2dcheck.py paths` checks that every path and link in this folder's own files resolves **inside this folder**; a path that leads outside it fails.
- `s2dcheck.py context` checks that every org-context path a customer lane cites (plain, glob, or relative to a cited folder) exists in `context/`, so both apps read one context (override 9). It checks that the paths exist, not what the files say.
- `s2dcheck.py baseline <app>/SHIPPED_BASELINE.md --screens <screenshot clone>` runs inside a run, at S2, F1b and E1b: the header names the screenshot repo and commit; every shipped screen pairs each capture with the screenshot it came from, or is `CODE ONLY` with `CD-NO-CAPTURE`; every capture is a byte-identical copy of that screenshot at the recorded commit; a capture marked `MAY DIFFER FROM BASE` names the commits and `CD-STALE`.
- `s2dcheck.py amends <app>/pass-F <app>` runs inside a run, in pass E: it lists every pass-F line the pass-E files no longer hold, so no change to a happy flow reaches the lock or Gate E unseen.
- `sync_lanes.py` verifies the copies. Beside V2.0 and the repo's `context/`, it compares them with their sources byte for byte. On its own, it checks them against the file list and hashes recorded in `VENDORED.md`.
- The tests (58) break a synthetic run on purpose and confirm each check fails, build the synthetic storyboard into a page, check that every context path the customer lanes cite resolves in `context/`, and confirm the copies match `VENDORED.md`.

## Keeping the copies current

The copies are generated; never edit them here.

1. Change a lane in Wiom Unified Design Builder (C+I) V2.0, or a file in the repo's `context/`, and merge it there.
2. From a clone of `wiom-tech/wiom-builder-documents`, run `python3 "Solution to Design V3.0/01-solution-to-design-agent/checks/sync_lanes.py" --build`.
3. Commit the refreshed copies and the new `VENDORED.md` together.

Without step 2 the copies stay at the commit `VENDORED.md` names. That is safe: a run uses that version until someone refreshes it. Run `sync_lanes.py` without `--build` in the repo to see whether the copies have fallen behind; it lists every file that differs.

## Why it exists

The Unified Design Builder starts from a problem. Product increasingly hands over a PRD in which the solution is already decided, and the design work is to make it real in the app. A run on the CSP Availability R1 PRD (November 2026) took that path by hand with V2.0's Implementation Design Agent and had to record five deviations from it: the PRD stood in for the confirmed concept, the lanes were condensed into one file, the copy was written outside the copy lane, QA was skipped, and the gates were decided under a delegation. Each of those is now a stage or a gate here: the PRD of record with its own workflow gate, the lanes run per pass, the copy lane after a per-pass spec lock, QA and a coverage check before acceptance, and the builder's own three gates.

## Decisions

### Ruled

1. **The lanes and the org context are copied in, and the folder is independent.** Ruled by Ashish Agrawal, 2026-11-23: "Copy them in", then "Make this folder independent". The copies are generated by `sync_lanes.py` from their sources, verified byte for byte, and recorded in `VENDORED.md`. The trade-off is about 25 MB of copies, and a refresh after every change to their sources.

22. **Shipped screens come from the screenshot repos, not from a build** (v2.0, override 16). Requested by Ashish Agrawal, 2026-12-01; the three choices within it ruled by him the same day, each as recommended: "Go with your recommendations for all three". S2 copies the shipped screens a flow touches from `wiom-tech/csp-app-screenshots` and `wiom-tech/customer-app-screenshots`; nothing is built before F8. Open within it, each with its recommendation first:
    - **a screen no run shows** is `CODE ONLY` and drawn from the kit (`SB-NO-CAPTURE`), and is first seen in the app at E9 (F9 before the 2026-12-10 update). Not taken: a mock build at S2 for just those screens, as before.
    - **a capture older than the base commit** is used, marked `MAY DIFFER FROM BASE`, with the code rows winning. Not taken: to drop such a capture and draw the screen from the kit.
    - **the customer side now has a baseline**, in the CSP lane's format, and the "Extend the shipped screen" rule holds there too. Not taken: to keep the customer side as before, with the screenshots used by the storyboard only.

23. **Pass F builds no app; Review 2 is held on a screen canvas** (2026-12-10 update). Ruled by Abhishek Garg, procedure owner, 2026-12-10, during the STA-128 run: "lets skip the APK part in phase 2 that is very time taken process", then "Build once, in Phase 3 (Recommended)"; "craft a canvas with all the screen how it will looks that will be enough"; "should exactly look like the real app like design and this can have flow arrow what button will open what can cases defined as the heading and then below the screens"; "the UI should be clean and easy for customer to understand"; "highlight all the changed we done in the existing wherever there are changes"; and "we need to make this norm in the s2d/v3 agent". F8 is not run; F9 is the review canvas (`01-solution-to-design-agent/skills/review-canvas/`); F10 reads its renders; the one build is E8 and the first capture E9. Every published page is light themed (his words, 2026-12-10: "the text is made for dark theme and everything else is in white theme"); every event message goes on push, WhatsApp and the app's chat ("we should send chat messages also along with the push and whatsapp"). Replaces decisions 5 and 16 for runs started from the 2026-12-10 update. Not taken: a build before Gate F (v3.0), which cost hours per round before the main journeys were agreed.

11. **Sign-off owners per app** (ruled by Abhishek Garg, procedure owner, 2026-12-07; replaces the default that Rukmum held the customer-side locks). Any one design owner of the app signs Review 1, both detailed-design sign-offs and Review 3; Review 2 stays with the builder. Customer: Rukmum Vatsalya or Abhishek Garg (Abhishek Kumar). CSP: Vikash Singh, Saad Beg or Saurav Keshari. iOS and others: Abhishek Garg or Ashish Agrawal. Ashish Agrawal signs anything, and his yes on a system or business call is the organisation's alignment.

### Awaiting your ruling

Each is reversible. None is locked until you say so.

2. **The PRD stands in for the concept through `EXEMPTION (c)` and the alias table; the copied lanes are not edited.** The alternative is to add a Solution to Design entry to each lane's own file, in V2.0, and copy again.
3. **The persona brief is applied from the canon at S3, without an interview.** Every downstream lane checks against it. The alternative is to skip it and pass the persona canon directly.
4. **A spec lock in each pass (Gates L·F and L·E).** The copy lane writes Hindi strings only on locked specs, and the prototype has to carry real words to be readable. The alternative, prototype copy on unlocked drafts, would need a change to the copy lane's contract.
5. **Superseded by 23 (2026-12-10 update).** **Both pass prototypes are made from the APK**, never drawn: what the builder aligns on is what the app does. The cost is a build before Gate F. The alternative is an HTML prototype for pass F and the APK only for pass E.
6. **Gate E is also the final acceptance.** Values, QA and coverage run before it, so the builder accepts once, informed.
7. **One branch per run** (`s2d/<slug>`), extended by pass E, and **one prototype link per app**, republished through to the handoff.
8. **The values check runs at the end of pass F too** (F10), so tone and words are caught before the corner cases multiply them.
9. **The PRD owner holds no gate.** The PRD owner answers `PRD-` questions and may sit in on Gate W·V; the app's design owners sign it (ruling 11). The alternative is to have the PRD owner co-sign the workflow.
10. **New flag prefixes** `PRD-`, `TR-`, `SW-`, `WB-`, `SB-`, `SP-`, `CC-`, `PT-` and the suffixes `-AMENDS-F` and `-DEPARTS-SB`, PROPOSED until locked (solution-notebook §5).
12. **The workflow gate becomes Gate W·V, with a storyboard drawn before it** (v1.4): the one thing designed before the workflow is confirmed, and it binds nothing until it is locked with it. The alternative is the text-only Gate W of v1.3, with the first visuals at the F6 frames.
13. **The locked storyboard bounds pass F** (override 8): the lanes formalise it, and a lane that must differ asks at once (`-DEPARTS-SB`). The alternative is that the lanes design from the workflow, as in v1.3, and the storyboard is only a picture for the gate.
14. **No structure frames in pass F** (F6 dropped); E6 draws the whole solution in pass E. The alternative is to keep F6 as a second look before the spec lock.
15. **Marks on the page count only once confirmed in chat.** A pick, an OK, a note or a page lock is the cue; the builder's words in chat are the ruling. The alternative is to treat a signed-in pick or lock on the page as the builder's recorded answer.
16. **Superseded by 23 (2026-12-10 update): Gate F checks the drawn screens against the storyboard.** Was: **Gate F checks the build against the storyboard**, led by the screens that differ. The alternative is the full review of v1.3.
17. **The agent owns the solution within its mandate** (v1.5, R1, R4). It reconciles and repairs lane outputs itself, on the record, instead of sending each contradiction back hop by hop. The alternative is v1.4's rule that lane outputs are immutable to the operator.
18. **Routine items may be delegated** (R10). The delegation is a ruling, not a `DEVIATION`; its fixed exclusions protect the gates, copy's own questions, aligned happy flows, the locked storyboard, shipped sections, terms and every corner case. The alternative is v1.4's rule that every item is asked one at a time.
19. **Spec locks by exception under a standing lock** (Gates L·F, L·E). The lock authority opts in, and is asked only about departures, new surfaces and new glossary or comms rows. The alternative is the full lock sitting in every pass.
20. **Order is the agent's once inputs exist** (R3, §6). Lanes start side by side, two authoring lanes may run as one agent, and a small scope may be written holding the lane's pen. The independent checks, the builds and the prototypes are never skipped or merged. The alternative is v1.4's fixed order.
21. **One context for both sides** (override 9, R13). The customer lanes read this folder's `context/` instead of their builder's 14 October snapshot: 82 files there differ from `context/`, including older CSP OS versions. The alternative is to keep two contexts, or to refresh the customer builder's snapshot at its source in V2.0 (the customer builder's owners' call).

## Known gaps, declared rather than hidden

- **Not yet run end to end.** The paths resolve and the checks pass; no PRD has yet been driven through every stage.
- **v1.5 has not run yet.** Its rules come from the record of the first run (CSP Availability R1) and from Satyam Darmora's four-pillar review (21 Nov 2026, PR #102). The intended test is to re-run that PRD on v1.5 and compare human minutes, questions asked, time to Gates F and E, and whether the same corner cases and QA findings are still caught.
- **The Revora agents keep v1.4's rules on these points** (no operator edits, fixed order, delegation as a `DEVIATION`, every lock sitting). They read this procedure live, so `revora-agents/shared/contracts.md` says so explicitly (RV-17): where the two differ on these points, the contract wins in Revora. Aligning the agents is a separate change.
- **The customer builder's own context snapshot is still copied in**, byte-identical, though a run no longer reads it (override 9). `s2dcheck.py context` fails if a customer lane ever cites a path `context/` lacks.
- **The storyboard is tested on a demo only.** A page drawn by hand on the finished CSP Availability R1 run (three of its nine flows, two of its eleven decisions) was approved as the review format on 2026-11-26; the agent, the kit and the build script that produce it for a run are new in v1.4 and have run on the synthetic fixture only. The timings in `CHANGELOG.md` are estimates until a run measures them.
- **The kit has 19 parts.** A screen that needs a component it lacks (a dialog, a toast, tabs, a loader) is drawn with the closest part and flagged `SB-PART-MISSING`; adding a part is a change to this folder.
- **The kit's parts are drawn from the CSP app's design system.** On the customer side, a new part drawn into a customer screenshot uses CSP parts until the kit has customer ones.
- **The screenshot repos cover what their Maestro flows walk**: 78 CSP flows and 20 customer flows on 2026-12-01. A shipped screen outside them is `CODE ONLY` until a Maestro flow captures it. The repos record no app commit, so freshness is judged from the run date and the code's history (override 16). Their data is Maestro test data. A Maestro step frame can be mid-load; S2 picks a settled one by looking.
- **v2.0 has not run yet.** Its rule follows the CSP Attendance R1 run, which took its baseline from the screenshots on 2026-11-30 under a one-off ruling; that run's baseline passes `s2dcheck.py baseline` (20 captures, byte for byte). No run has yet gone through v2.0 as written.
- **The Gate F overlays need Chrome or Chromium** on the machine for the PNG export; without it the comparison links the storyboard page instead.
- **The copies can fall behind their sources.** They are a snapshot at the commit `VENDORED.md` names, until `sync_lanes.py --build` is run again.
- **Some links inside the copied org context point at repo tooling** (`skills/product/workflow-context/`, the context maintainers' area). They are for whoever maintains the context, and no lane needs them.
- **The checker reads the Wiom PRD format** (the sample: CSP Availability R1 v1.1). A PRD in another format is traced with its own IDs (`--id-regex`) or the reader's `X-` IDs, flagged `TR-NO-IDS`.
- **The copied lanes' text still names concept files and V2.0 stage numbers.** The alias table carries the mapping on every launch; a lane that reports a missing concept file has not been given it. A cold review on 2026-11-23 (24 findings) found the places where a lane would otherwise stall; they were fixed in v1.0.1 (`CHANGELOG.md`).
- **The customer app has no mock flavour.** Each run's build lane names how mock data and corner-case scenarios are supplied inside `qaDebug`.
- **The Technician App has no build source named, and no copy lane.** The CSP copy lane covers CSP app surfaces only, so a Technician App run builds with label keys showing and asks Gates F and E "with copy pending" (`O-NO-COPY-LANE`).
- **The customer builder's own build check is unchanged.** Its I11 checks the build against the package and the branch diff; the run adds the baseline's rows beside it (procedure §8, E8).
- **Flows that open from a push or a deep link** are walked by hand in the prototype: the capture kit measures reachability from one start screen.
- **The copied lanes are themselves DRAFT** in V2.0, awaiting their own lock.
- **Not installed** into `~/.claude`. Runtime isolation applies: lanes run from their files, never from installed agents of the same name.
