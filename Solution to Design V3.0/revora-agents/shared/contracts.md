# Contracts: Solution to Design workflow in Revora

Version: 1.5 · 11 Dec 2026 (aligned with the 2026-12-10 V3.0 update, PR #172: no build in pass F, Review 2 on the review canvas, E8 the run's one build, the designer's brief, the five-part hand-over, RV-25; v1.4, 9 Dec 2026, added the reviewer's pasted reply from the working prototype, RV-23, and a run that starts from Conceptual Design V3's `CONCEPT.md` or from a problem, RV-24; v1.3, 8 Dec 2026, aligned with Solution to Design V3.0 on who signs, the owners line, the Review 1 ticket, one prototype format, clear questions and the feedback loop: RV-18 to RV-22) · Owner: Ashish Agrawal · Status: DRAFT, not yet run end to end.
Source of truth for the three Revora agents in `Solution to Design V3.0/revora-agents/`: Design Guide, Design Critic and App Builder. Where an agent file or a skill differs from this file, this file wins. §9 lists every place where Revora changes the Solution to Design procedure; everywhere else the procedure wins on design rules.

Built on the pattern of the Product team's PRD workflow (`skills/product/revora-agents/`, Dhruv Mathur, v3), and on Dhruv's guide "Setting up agents in Revora" v0.3.

Contents: 1 Agents · 2 Where the rules live · 3 Flow and steps · 4 Run state · 5 Handoff note · 6 Packets and files · 7 Gates and replies · 8 Loops and caps · 9 What Revora changes in the procedure · 10 Context files · 11 Tools · 12 Tested and untested

## 1. Agents

| Agent | Folder | Talks to a person | Code access | Writes |
| --- | --- | --- | --- | --- |
| Design Guide | `guide/` | The builder; the PRD owner through `PRD-` questions; the app's design owners at Review 1, the sign-offs and Review 3 (RV-18) | Read only: the docs repo and the app repos | Run state, notebook, `FEEDBACK.md`, every design file of S0–S4 and F1–F7 / E1–E7, the storyboard (`storyboard.json`, its pages, `STORYBOARD_REVIEW.md`), the Review 1 working prototype (`REVIEW1_PROTOTYPE.html`, its data in `prototype-data/` with `brief.json`), the review canvas (`<app>/review-canvas/`, Reviews 1 and 2, and its hand-over redraw), the Review 2 working prototype (`working-prototype-<app>.html`, `review1` mode with the final words), the gate pages and turns, the Review 1 ticket, the pass packages, `SOLUTION_PACKAGE.md` |
| Design Critic | `critic/` | No | Read only: the docs repo; the app repos where a lane reads code (the corner-case scan) | `PRD_CRITIQUE.md`, `WORKFLOW_CRITIQUE.md`, `CORNER_CASES.md`, `WIOMS_WAY_SCORECARD*.md`, `QA_REPORT.md`, `COVERAGE.md` |
| App Builder | `builder/` | No | The docs repo read only; the app repo: one local branch `s2d/<slug>`, never pushed | `SHIPPED_BASELINE.md` + `baseline/`, the build branch (as a git bundle), the run's one APK (E8) and its rebuilds, `BUILD_REPORT.E.md`, `prototype/` (the APK page and the working prototype in `review3` and `final` mode), `handoff/` (with `everyone.html`) |

- **The builder** is a designer. A designer who starts a run is its builder. A PM may start a run by handing in a PRD; the Guide then asks the PM once which designer is the builder (RV-11). The builder runs Review 1's rounds (picks and change notes), holds Gate F (Review 2), every `DD-` ruling, and copy's JUDGMENT and PC items.
- **The app's design owners** sign the rest (procedure §2, `reference/sign-offs.md` §1). For each app **any one** owner signs Review 1 (Gate W·V), both detailed-design sign-offs (Gates L·F and L·E) and Review 3 (Gate E); one yes is enough. Customer app: Rukmum Vatsalya or Abhishek Garg. CSP app (and the Technician App): Vikash Singh, Saad Beg or Saurav Keshari. iOS and others: Abhishek Garg or Ashish Agrawal. **Ashish Agrawal** signs any app at any step, and his yes on a system or business call is the organisation's alignment (`ORG ALIGNMENT`): go on without asking anyone again. A builder who is an owner of the app signs with their own yes, and the gate line says `— builder is a <app> owner`. "The lock authority" in the procedure means the owner who answers. This replaces V2.0's rule that the builder signs Reviews 1 and 3 and that only Rukmum signs customer locks.
- **The PRD owner** (named in the PRD header) answers `PRD-` questions. A PM holds no gate. In a run that starts from `CONCEPT.md`, the PRD owner is the problem owner who agreed the concept (its "Agreed by" line, RV-24).

## 2. Where the rules live

The design rules are not copied into Revora. Each agent reads them from the attached repo `wiom-tech/wiom-builder-documents` (written `<docs>` below: the folder of the checkout that holds `Solution to Design V3.0/`).

| What | Path in `<docs>` | Loaded into Revora? |
| --- | --- | --- |
| This file | `Solution to Design V3.0/revora-agents/shared/contracts.md` | No. Read at the start of every run |
| Plain-writing rules (shared with Product) | `skills/product/revora-agents/shared/writing-rules.md` | No. Read at the start of every run |
| How to talk to people: the status header and the question shape | `Solution to Design V3.0/01-solution-to-design-agent/formats/talking-card.md` (the full rulebook `talking-to-people.md` beside it) | No. The Guide reads the card at the start of every run (RV-21) |
| Who signs, the Review 1 ticket, a relayed yes | `Solution to Design V3.0/01-solution-to-design-agent/skills/solution-to-design-agent/reference/sign-offs.md` | No. Read at S0, at Gate W·V and at every reply that carries an owner's yes (RV-18, RV-19) |
| `FEEDBACK.md` and its pull request | `Solution to Design V3.0/01-solution-to-design-agent/skills/solution-to-design-agent/reference/feedback.md`, with `skills/solution-notebook/feedback-template.md` | No. Read at S0, after each sign-off and at the end (RV-22) |
| The working-prototype kit (the one prototype format) | `Solution to Design V3.0/01-solution-to-design-agent/skills/working-prototype/` (SKILL.md, `kit/build.py`; §1a the reviewer's reply), and `agents/review-prototype-agent.md` for Review 1 | No. Run from the repo (RV-20, RV-23) |
| Conceptual Design V3 and its hand-off | `Conceptual Design V3.0/README.md`, `Conceptual Design V3.0/01-concept-agent/formats/concept-handoff.md` | No. Read at S0 when the run starts from `CONCEPT.md` or from a problem with no decided solution (RV-24) |
| The procedure (stages, gates, overrides, hard rules R1–R13) | `Solution to Design V3.0/01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md` | No. Read the section a skill names |
| The notebook format | `Solution to Design V3.0/01-solution-to-design-agent/skills/solution-notebook/SKILL.md` | No |
| The five new lanes, five formats, checks | `Solution to Design V3.0/01-solution-to-design-agent/agents/`, `formats/`, `checks/` | No |
| The storyboard kit (page template, build script, parts) | `Solution to Design V3.0/01-solution-to-design-agent/skills/solution-storyboard/kit/` | No. Run from the repo |
| The review canvas (Reviews 1 and 2, the hand-over's fifth part) | `Solution to Design V3.0/01-solution-to-design-agent/skills/review-canvas/` (SKILL.md, `kit/`) | No. Run from the repo (RV-25) |
| The copied CSP and customer lanes | `Solution to Design V3.0/csp-design-builder/`, `Solution to Design V3.0/customer-design-builder/` | No |
| The org context | `Solution to Design V3.0/context/` | No |
| Each agent's prompt | `revora-agents/<agent>/AGENTS.md` | Yes: pasted into Prompts |
| Each agent's skills | `revora-agents/<agent>/skills/<skill>/` (SKILL.md, `formats/`, `check_output.py`) | Yes: uploaded |

`<CSP>` means `<docs>/Solution to Design V3.0/csp-design-builder` and `<CUS>` means `<docs>/Solution to Design V3.0/customer-design-builder`, as in the procedure. Read the copied lanes from those folders only, never from a skill of the same name elsewhere in Revora (the `design-skills` folder holds older copies).

If `<docs>` cannot be read, write a blocked note (§5) and end with `Next: blocked: cannot read <file> from the repo`.

## 3. Flow and steps

One Revora run of one agent does one step. The step writes one handoff note (§5) that ends with one `Next:` line. Revora reads that line and starts the next step. Skill names in Revora carry the prefix `s2d-` (`s2d-intake`, `s2d-design-pass` and so on), so they never clash with other teams' skills.

| # | Step | Procedure stages | Agent | Skill(s), in order | Next |
| --- | --- | --- | --- | --- | --- |
| 1 | Start | S0, S1 | guide | `intake`, `prd-trace` | `critic:prd` · `parked` (who the builder is, or which app, not yet answered; or a problem came with no decided solution, RV-24) |
| 2 | PRD critique | S1b | critic | `prd-critique` | `guide:trace-fix` (findings against the trace, trace-loops below 2; in answer mode up to two rounds per answer, uncounted) · `guide:today` (otherwise, no `SOLUTION_WORKFLOW.md` yet) · `guide:workflow-fix` (otherwise, a workflow exists: an answer amends it) |
| 3 | Trace fix | S1 again | guide | `prd-trace` (fix or answer mode) | `critic:prd` |
| 4 | Today in the app | S2 code truth, S3 persona | guide | `today` | `builder:baseline` (any run with a shipped screen) · `guide:workflow` (every screen new) |
| 5 | Baseline | S2 baseline, both apps, from the screenshot repos (override 16, nothing built); F1b, E1b top-ups; re-picks after a base move | builder | `baseline` | `guide:workflow` (at S2) · `guide:design` (inside a pass) |
| 6 | Workflow and storyboard | S4, DS index, S4d | guide | `solution-workflow`, `storyboard` (draw) | `critic:workflow` |
| 7 | Workflow critique | S4b | critic | `workflow-critique` | `guide:workflow-fix` (PUSHBACK or BLOCK, workflow-loops below 2) · `guide:gate-w` (PASS, or at the cap) |
| 8 | Workflow fix or amendment | S4 again, S4d where touched | guide | `solution-workflow` (fix or amendment mode), `storyboard` (draw: only the touched screens) | `critic:workflow` |
| 9 | Review 1: pages, the brief, the working prototype and the review canvas, the ticket draft | S4c, S4e, S4f | guide | `workflow-page` | `gate-w` |
| 10 | Wait for a person | ⏸ a gate, a park or a block | a person (§7) | — | the reply starts the Guide's gate intake |
| 11 | Gate intake | records the reply | guide | `gate-intake` | §7 |
| 12 | Design pass | F1–F5 (from the locked storyboard; F6 skipped) or E1–E6, on-demand lanes, F1b/E1b requests; fixes | guide | `design-pass` | `guide:copy` (drafts ready, or a fix changed spec rows or keys) · `builder:baseline` (a capture is needed first) · `builder:build` (a fix that changed no spec row and no key) · `guide:design` (a long pass goes on in a new run) · `guide:workflow-fix` (a change departs from the confirmed workflow) |
| 13 | Copy draft | F7 / E7 draft (override 7) | guide | `copy` (draft mode) | `gate-lock` |
| 14 | Copy final, pass package | F7 / E7, `PASS_F.md` / `PASS_E.md` | guide | `copy` (final mode), `package` | `guide:canvas` (pass F) · `builder:build` (pass E) |
| 14a | Review canvas | F8 skipped, F9 (no build: RV-25) | guide | `review-canvas` | `critic:values` · `guide:design` (`PT-SB-DRIFT`: a screen differs from the storyboard with no ruling) |
| 15 | Build and prototype | E8 + E9: the run's one build (happy flows and corner cases) and its first capture, with "Built vs canvas"; and rebuilds | builder | `build`, `prototype` | `critic:check` · `guide:design` (`PT-` flags: parity FAIL, a screen or scenario the capture cannot reach, a happy-flow screen that differs from its canvas board with no ruling) |
| 16 | Values, pass F | F10, on the canvas renders | critic | `values-check` | `guide:gate-f` |
| 17 | Gate F turn | — | guide | `package` (gate mode) | `gate-f` |
| 18 | Corner-case scan | E0 | critic | `corner-cases` | `guide:design` |
| 19 | Checks, pass E | E10, E11, E12 | critic | `values-check`, `design-qa`, `coverage` | `guide:hold` (QA HOLD, or coverage BLOCK or PUSHBACK, with a finding a lane can fix, hold-rounds below 2) · `guide:gate-e` (QA SHIP and coverage PASS; or the only open items are for the PRD owner; or hold-rounds at the cap) |
| 20 | HOLD | sorts the findings to their lanes | guide | `design-pass` (fix mode) | as step 12 |
| 21 | Gate E turn | — | guide | `package` (gate mode) | `gate-e` (QA SHIP and coverage PASS) · `parked` (open items only the PRD owner can clear; or the HOLD-cap turn waiting on the builder, §8) · `guide:design` (gate F: parity not PASS) |
| 21a | Canvas for the hand-over | X1 part 5: screens changed after Review 2 redrawn, icons as the APK's | guide | `review-canvas` (hand-over mode) | `builder:handoff` |
| 22 | Handoff | X1 (with the prototype for everyone, `final` mode, linking the canvas) | builder | `handoff` | `guide:package` |
| 23 | Package | `SOLUTION_PACKAGE.md`, `FEEDBACK.md` and its pull request (RV-22) | guide | `package` (final mode) | `guide:design` (another app is next in `APP ORDER`) · `closed` |

**All `Next:` values.** `critic:prd`, `critic:workflow`, `critic:values`, `critic:corners`, `critic:check`, `guide:trace-fix`, `guide:today`, `guide:workflow`, `guide:workflow-fix`, `guide:gate-w`, `guide:gate`, `guide:design`, `guide:copy`, `guide:canvas`, `guide:gate-f`, `guide:hold`, `guide:gate-e`, `guide:package`, `builder:baseline`, `builder:build`, `builder:handoff`, `gate-w`, `gate-lock`, `gate-f`, `gate-e`, `parked`, `closed`, `blocked: <reason>`. `guide:gate` is what the workflow sends the Guide after any person's reply (step 10). v1.5 adds one value, `guide:canvas` (the review canvas, RV-25): the Revora workflow's router needs that one new route to the Guide. `gate-w` and `guide:gate-w` name Gate W·V (Review 1).

**Two apps in one PRD** (procedure §10). Steps 1–9 and Gate W·V run once for the whole PRD (one storyboard, each flow on its own app's captures); S2 and S3 run once per app, into each app folder. Steps 12–23, the spec locks and Gates F and E run per app, in the builder's `APP ORDER`; the run state's `App:` line names the app the pass is on (`now:`). Each app has its own branch, bundle (`s2d-<slug>-<app>.bundle`), APK and prototype file.

## 4. Run state

`run-state.md` sits in the run folder and travels with every handoff. **Only the Design Guide writes it.** The Critic and the Builder read it and route on its counters. Format:

```
# Run state: <slug>
Linear issue: <ID or "not set">
Builder: <name>
PRD owner: <name>
App: <csp | customer | csp + customer> · now: <csp | customer> · order: <csp, customer | customer, csp | n/a>
Owners <app>: <the app's design owners> · builder <is | is not> an owner
Pass: <front | F | E | handoff | done>
Stage: <procedure stage id, e.g. S4b, S4d, F5, E9, X1>
Base commit: <csp <sha 12> · customer <sha 12> | none>
Latest versions: trace vN · workflow vN · storyboard <vN | none> · specs <F vN | E vN | none> · APK <sha 12 | none> · prototype <file vN | none>
Counters: trace-loops N/2 · workflow-loops N/2 · hold-rounds N/2
Status: <active | parked | closed | accepted>
```

Then one table:

```
## Open items
| ID | Item | Raised by | For | Status |
```

- `none` for a value that does not exist yet, never `—`.
- One `Owners <app>:` line per app the `App:` line names, in its order, written at S0 from `reference/sign-offs.md` §1 (V3.0 writes one owners line per app; V2.0's `Lock authority: CSP … · Customer …` line is gone, and the format check refuses it). It mirrors the notebook's `LOCK AUTHORITY <app> owners …` line.
- A counter goes up by one each time its fix runs. A fix runs only while its counter is below 2 (§8). `hold-rounds` is per app: it goes back to 0 when `now:` moves to the next app.
- `Status: parked` when a person has not answered the same in-chat ask twice in a row, or the run waits on the PRD owner (§8): `Stage:` names the stage that waits; any reply resumes it.
- The notebook (`MISSION_NOTEBOOK.md`, solution-notebook format) is the run's design record: gate log, flag ledger, rulings. The run state is only what Revora routing needs. Both are the Guide's alone.

## 5. Handoff note

Every run writes one handoff note, `handoff-<agent>-<skill>-<YYYYMMDD-HHMM>.md`, in the run folder. It is the run's routing output. The design files keep their own formats (the lanes', the procedure's); the note lists them. Format: `formats/handoff-note.md` in every skill.

```
---
doc: handoff
run: <slug>
agent: <guide | critic | builder> <instructions version>
skill: <skill name>
stages: <procedure stage ids done in this run>
date: <YYYY-MM-DD HH:MM>
inputs: <files read>
self-check: <passed | failed: reason>
format-check: <passed | failed: reason>
---
# Handoff: <slug> · <skill>

## Done
## Files written
| File | What | Version or SHA-256 |
## Checks run
| Check | Result |
## Flags raised
| ID | Flag | Owner | Status |
## Questions for a person
| ID | Question | For | Recommended |
## Notebook lines
## Packet for the next step
| File | Why |

Next: <value>
```

- `## Notebook lines` holds, in a `text` code block, the gate-log lines (solution-notebook §4 format) for what the run did: `LAUNCHED`, `APPLIED`, `BUILT APK`, `PROTOTYPE PUBLISHED`, `PAUSED AT`. Only the Guide writes the notebook: at the start of each run it appends the lines of every handoff note in the run folder written after its own last note, in time order.
- `## Packet for the next step` names the files the next step should read first. They must exist in the run folder; the whole folder travels anyway (§6).
- An empty table is a header row only.
- **A blocked note.** When an agent cannot go on, it still writes a handoff note: what it wrote so far, `self-check: failed: <reason>` (or `passed` if the self-check held), the reason in `## Done`, and the last line `Next: blocked: <reason>`. This is the only note that may hand off with a failed self-check.
- **The run's last chat message** is short: what the run did, and for a gate the gate turn (§7), then the same `Next:` line as the note. Revora routes on that line.
- `python3 skills/<skill>/check_output.py handoff <note> --run-dir <run>` must exit 0 before the run ends. Exit 1: fix and rerun. Exit 2: called wrong.

## 6. Packets and files

- **The run folder** is `design-runs/<slug>/`, laid out as the procedure §5 says. It is never inside `<docs>`.
- **The packet is always the whole run folder**, big files included, passed by Revora to the next step (as one zip, `run-<slug>.zip`, when it must be). No step trims it. This keeps every file a later step needs (the notebook, the earlier notes, `DS_INDEX.md`, `copy-draft/`, the bundle) in reach.
- **Big files live in the run folder too:** the APK in `<app>/build/`; `<app>/baseline.zip`; `<app>/prototype.zip` (the whole `<app>/prototype/` folder); the build branch as `<app>/s2d-<slug>-<app>.bundle`, made with `git bundle create <file> <base>..s2d/<slug>`. The next build re-creates the branch from the base commit and the bundle. The branch is never pushed (procedure R11).
- **Every new file version is also attached to the run's Linear issue** when one is set, as the Product workflow does. The Linear issue is where a person finds the gate pages and the prototype.
- **`FEEDBACK.md`** sits in the run folder from S0 and travels with it. It is never attached to Linear and never published as a page (RV-22).
- **A file the skill needs is missing**: write a blocked note and end `Next: blocked: <file> missing from the run folder`.

## 7. Gates and replies

Each wait for a person is a Revora human-input step. Its prompt names who must answer (the holder) and points to the gate turn. The Guide writes the gate turn as `gate-<w|lock|f|e>-turn-<n>.md`, attaches it to Linear tagged to the holder, and puts its text in the run's last message before the `Next:` line. Every turn opens with the four-line status header and asks in the question shape (RV-21). When the holder is an app owner who is not the builder, the turn also goes on the Review 1 ticket as a comment, shown to the builder first (RV-19).

| Wait | `Next:` before it | Who answers | Question (procedure §7, §8) | Passes on |
| --- | --- | --- | --- | --- |
| W·V (Review 1) | `gate-w` | the builder (picks, change notes, "create it" for the ticket); an owner of the app (the yes, in chat or as a comment on the Review 1 ticket) | "Is this the solution to build? Reply Lock it, with any picks or changes, or paste what **Copy my reply** on the prototype gives you." (RV-23) | `OWNER YES Review 1`, then `WORKFLOW CONFIRMED v<n>` and `STORYBOARD LOCKED v<m>` (naming the prototype), in the same minute |
| L·F, L·E (sign-offs) | `gate-lock` | an owner of the app (the locks); the builder (copy's JUDGMENT and PC items) | lock or amend the spec drafts, in one sitting | `OWNER YES Sign-off F|E`, then `SoT LOCKED (pass F|E)` |
| F (Review 2) | `gate-f` | the builder | "Are the main journeys right as drawn: the storyboard you locked, with these differences?" (on the review canvas, RV-25) | `HAPPY FLOWS ALIGNED` (naming the canvas version) |
| E (Review 3) | `gate-e` | an owner of the app | "Accept this as the solution for <slug>: the happy flows and every corner case, as built?" | `OWNER YES Review 3`, then `SOLUTION ACCEPTED` |
| Parked | `parked` | the person the open item names | the open ask | their reply |
| Blocked | `blocked: <reason>` | the builder (or whoever the reason names) | how to resolve the reason | their reply |

**Gate intake** (`guide:gate`) records the reply verbatim with the Revora user's name and the reply time, then routes. While a wait an owner holds is open, it also reads the Review 1 ticket's comments: an owner's comment there is their own words, quoted with its link; a yes relayed by anyone else counts only with the owner's words quoted (`relayed by <name>`). Every owner's yes is logged `OWNER YES <Review 1 | Sign-off F | Sign-off E | Review 3> by <owner>, <ts> — "<words>" — via <chat | Linear <id> comment <url> | relayed by <name>>` before the gate line (RV-18). A reply pasted from the working prototype's **Copy my reply** is read as RV-23 says.

| Wait | Reply | Next |
| --- | --- | --- |
| W·V, the ticket | the builder's "create it" (with the owner they pick) | the Guide creates the Review 1 ticket, logs `REVIEW TICKET CREATED`, `gate-w` again |
| W·V, first confirmation | an owner's yes (the builder's own when they are an owner) to a named workflow version and storyboard version; every open critique finding ruled, every decision picked (or "Accept all suggestions"), no change note open | `guide:design` (pass F starts; the storyboard is stamped first) |
| W·V, an amendment mid-run | a yes to the amended version | `guide:design` (fix mode, narrowed to what the amendment touches; `Pass` kept) |
| W·V, a pasted reply | the text **Copy my reply** gives (RV-23) | read item by item into the rows below: picks are rulings, "Something new" and notes on steps are change notes, "Not picked yet" stays open; then route as the rows below say |
| W·V | picks or rulings, no yes yet; or open critique findings unruled | `gate-w` (each pick logged as a `RULING`; ask what is left, then the question again) |
| W·V | change notes on screens that keep the workflow's flows, steps and screens | the Guide redraws only those screens in this same run (`storyboard`, change round), rebuilds the pages, `gate-w` again; not counted in any loop |
| W·V | a change to a flow, a step or a screen of the workflow | `guide:workflow-fix` (amendment mode, the storyboard redrawn where touched; not counted in workflow-loops) |
| L·F, L·E | an owner's lock (or a standing lock in their words), and every copy JUDGMENT and PC item answered by the builder | `guide:copy` (final mode); JUDGMENT or PC items still open: `gate-lock` for the builder |
| L·F, L·E | amend | `guide:design` (fix mode, narrowed to the amended rows) |
| F | yes | `critic:corners` (after the E0 snapshot) |
| F, E | a change | `guide:design` (fix mode, narrowed), or `guide:workflow-fix` when it departs from the workflow |
| E | an owner's yes | `guide:canvas` (hand-over mode: the canvas made to match the accepted solution, RV-25), then `builder:handoff` |
| Parked | the answer to the ask that parked the run | resume that stage in the same run (intake and trace at S0/S1); at the HOLD cap: (a) `guide:hold`, (b) `critic:check`, (c) `parked` |
| Parked or any | a PRD owner's answer to a `PRD-` question | `PRD ANSWER` logged; no rule changed: back to the stage that waited; a rule changed: `guide:trace-fix` (answer mode, procedure §11) |
| Parked or any | a new PRD version | asked once "Switch the run to v<new>?"; on yes `guide:trace-fix` (answer mode) |
| Blocked | the reason resolved (a tool back, a file added) | the step that blocked, again |
| Blocked, app branch moved | the builder's keep or move (procedure §7) | keep: `builder:build`; move: `guide:design` (fix mode: base move) |
| any | stop | `closed` |
| any | a reply from someone who does not hold this wait | recorded as a comment; the same wait again. The second time, `parked` with an open item naming the holder |
| any | a delegation ("take all the decisions") | `DEVIATION` (procedure R10); the Guide lists the exact items it covers and asks the builder to say yes to that list; the gate question is still asked on its own |

- **A gate never passes on silence, a document, a delegation or an earlier run.** Name, time, words: procedure R10. Once a `DEVIATION` for a delegation is in the notebook, every later gate turn says so in one line, and that the builder's own words are still owed at the gate.
- **Questions a lane raises for the builder** are asked as soon as that lane finishes (procedure §7, "F1–F5"), a `-DEPARTS-SB` item (override 8) with the storyboard screen and the lane's proposal side by side. In Revora the Guide asks them in its own chat during the run, in the question shape (RV-21): numbered, standalone, A/B/C with one (suggested), each option compared on goal, customer effort, risk and team effort, and a "Why <letter>:" line. A question with no reply by the end of the run goes on with the suggested option, marked `pending ruling`, and the next gate asks it again.
- The Critic and the Builder never ask a person. They list questions in their handoff note; the Guide asks them in its next run.

## 8. Loops and caps

| Loop | Counter | Cap | At the cap |
| --- | --- | --- | --- |
| PRD critique → trace fix | `trace-loops` | 2 | The critic's open trace findings go to Gate W·V as open items; the run goes on |
| Workflow critique → workflow fix | `workflow-loops` | 2 | Each open finding goes to the builder at Gate W·V as its own item; Gate W·V passes only when each has a `RULING` (procedure §7: "until the critic says PASS, or the builder rules on what is left at Gate W·V") |
| Pass-E checks → HOLD fix → rebuild | `hold-rounds` | 2 | The Guide writes a HOLD-cap turn and parks the run for the builder (no person is in that chat). Each open item the builder can rule goes to them, with three options: (a) one more fix round for that item (`RULING HOLD-EXTRA <id>`; the counter stays at 2 and the round covers only the items so ruled), (b) a ruling the procedure allows (a screen accepted as blocked, a case ruled out, an `-AMENDS-F` change rejected: procedure §8, "When the gate cannot be reached as things stand"), (c) leave it open. After the rulings the Critic checks again (`critic:check`). Gate E is asked only on QA SHIP and coverage PASS |

- Findings only the PRD owner can clear (a QA S1 that waits on a `PRD-` answer) never count as a hold round. The Guide writes the HOLD package (procedure §8), posts it to the PRD owner, and parks the run at its stage until the answer comes.
- A person's change at a gate is not a loop and has no cap: the person decides when to stop. A gate's rework is still narrowed to what the change touches (procedure §7, "Changes asked at Gate F").

## 9. What Revora changes in the procedure

The procedure (`Solution to Design V3.0/01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md`) was written for one Claude session that launches subagents. These are the only changes Revora makes. Each binds every agent, and each is quoted in the skills that touch it.

| # | Procedure says | In Revora |
| --- | --- | --- |
| RV-1 | The operator launches every lane as a subagent | The Design Guide applies the non-cold lanes itself, one lane at a time, from the lane's file read in full, under the launch block of procedure §4 (the procedure's "No subagent tool" path). The cold lanes (solution-critic, corner-case, wioms-way, design-qa) run in the Design Critic, a separate agent with no memory of the design conversation, so they **are** independent: never mark them `IN-SESSION` |
| RV-2 | The operator builds and captures | The App Builder runs code-truth's shipped-screen baseline (S2, F1b, E1b: copied from the screenshot repos, no build and no emulator), ui-builder (E8, the run's one build: RV-25), flow-prototype (E9) and apk-handoff (X1) |
| RV-3 | Publish the page as an Artifact, one URL kept for the run | Save the page in the run folder and attach it to the Linear issue. "One URL" becomes one file name per app (`prototype-<app>.html`), each new version attached. Gate turns name the file and its version. The workflow also puts each gate turn on the approval card (an `emit_artifact` step from the Guide's last message) |
| RV-4 | The operator keeps the notebook; lanes never write it | Only the Guide writes `MISSION_NOTEBOOK.md` and `run-state.md`. The Critic and the Builder put their gate-log lines in their handoff note's `## Notebook lines` |
| RV-5 | Critic and workflow loops run until PASS or a gate ruling | Capped at 2 rounds (§8) |
| RV-6 | E11 and E12 pre-check while E9 captures (`QA_REPORT.PRE.md`, `COVERAGE.PRE.md`) | Not run. The Builder does E8 and E9 in one run; the Critic then checks once, on E9's capture. The procedure's HOLD path holds as written |
| RV-7 | The run's branch lives in a local clone | The branch lives in the Builder's sandbox for one run, and travels between runs as `<app>/s2d-<slug>-<app>.bundle` (§6). Never pushed, never a pull request, unless the builder asks |
| RV-8 | Gate words are recorded with the person's name and the clock time | The name is the Revora user who replied; the time is the reply's time in Revora (IST) |
| RV-9 | A lane's questions are asked as it finishes | As §7: the Guide asks in chat; the Critic and the Builder list them for the Guide |
| RV-10 | No Android build environment: `PAUSED AT E8` | The Builder writes a blocked note, `Next: blocked: no Android build environment: <what is missing>`; the Guide logs `PAUSED AT <stage>` from it |
| RV-11 | The builder is "the person who gave you the run prompt" | A designer who starts a run is its builder. A PM may start a run; the Guide then asks the PM once which designer is the builder. A PM is never the builder |
| RV-12 | The HOLD path repeats until QA SHIP and coverage PASS | Capped at 2 rounds; at the cap the builder rules item by item (§8) |
| RV-13 | A new session logs `RESUMED` and runs the drift check | Every Revora step is a new run. The Guide logs `RESUMED` only when the run comes back from a wait (a gate, a park, a block). The drift check runs before E8 and X1 (the Builder) and at each `RESUMED` |
| RV-14 | The storyboard (S4d) is drawn beside the workflow critic | Revora runs one step at a time, so the Guide draws it in the same run as the workflow, right after it (steps 6 and 8), and the Critic then checks the workflow. A fix or amendment redraws only the screens its workflow version touches |
| RV-15 | The storyboard's screens are exported as PNGs at the lock (solution-storyboard §5) | The Guide exports them at the start of F9, with the Chrome it needs for the review canvas (`build_storyboard.py --png`). None there: `SP-PNG-SKIPPED`, and `PASS_F.md` links the storyboard page |
| RV-16 | Review 1 is signed off on the working prototype; picks, change notes and the lock come in the chat reply | As written, and the pages are Linear attachments with no store: picks and OKs made on the prototype or the storyboard page stay in that browser. The reply is the record: the Guide writes `STORYBOARD_REVIEW.md` from it, and a pick in the reply is the builder's own words, so it is the ruling. The storyboard and workflow pages are still built and attached, as records, never sent for review |
| RV-17 | Procedure v1.5: the operator reconciles and repairs lane outputs (R4), chooses the order once inputs exist and may merge two lanes (R3, §6), takes a delegation and a standing lock as rulings (R10, §7, Gate L·F), runs a reconcile step after E4 and E5, and the customer lanes read `context/` (override 9) | Not yet adopted in Revora: until these agents are aligned with v1.5, the Guide keeps v1.4's rules on these points. It does not edit another lane's output, runs the stages in the procedure's table order, records a delegation as a `DEVIATION` (§7 below), and holds every lock sitting. Where this file or an agent's `AGENTS.md` and the procedure differ on them, this file wins. Override 9, the `CONTEXT` line and `s2dcheck.py amends` (listing pass-F rows changed in pass E, each asked at Gate E) are adopted as written: they only add checks |
| RV-18 | Procedure §2, `reference/sign-offs.md`: any one design owner of the app signs Reviews 1 and 3 and both sign-offs; Ashish Agrawal signs anything | Adopted as written (§1, §7). The run state carries one `Owners <app>:` line per app (§4). The gate-w, gate-lock and gate-e waits are answered by an owner; the builder still runs Review 1's rounds and holds Gate F. An owner's yes arrives in the Revora chat (their own Revora name) or as a comment on the Review 1 ticket, which the Guide reads at every gate intake while the wait is open |
| RV-19 | The Review 1 ticket (`reference/sign-offs.md` §3): drafted with the Review 1 message, shown to the builder, created only on "create it", assigned to the owner they pick, linked to the PRD ticket | The Guide drafts it at step 9 (`MSG_review1_ticket.md`, `s2dcheck.py asks` passes) and shows it in the gate-w turn with one question: which owner to assign. It creates it in Linear in the gate intake that records "create it", in the PRD ticket's team, linked as related; with no Linear access it gives the builder the text to paste. Later turns for that owner (the sign-off list, Review 3) go on the same ticket as comments, shown to the builder first |
| RV-20 | One prototype format, the working-prototype kit: `review1` (S4f, and F9 with the final words), `review3` (E9), `final` (X1, the prototype for everyone, with the flow chart and test mode); Review 2 alone is the review canvas (RV-25) | The Guide builds Review 1's (`REVIEW1_PROTOTYPE.html`, data in `prototype-data/` with `brief.json`, the review-prototype-agent's rules) and, at F9, `working-prototype-<app>.html` in `review1` mode with the final words and the ruled picks; it needs headless Chrome for the kit's `selftest`. The Builder copies the data to `<app>/prototype/data/` at E9 and republishes the same file in `review3`, and at X1 builds `handoff/everyone.html` in `final` mode (it needs `brief.json` and the canvas link), attached as that file's next version. The APK page (`prototype-<app>.html`, RV-3) stays the engineering page, beside it. No Chrome: the kit's selftest cannot run, so the Builder writes a blocked note; at X1 only, `app_prototype.py build --plain` is the fallback the procedure allows |
| RV-21 | Every message opens with the four-line status header; every A/B/C question is in the question shape, compared on goal, customer effort, risk and team effort, with one (suggested) and a "Why" line (`talking-card.md`) | Adopted as written for every gate turn, every in-chat ask and every `PRD-` question the Guide posts. `s2dcheck.py asks` runs on each gate-turn file and `MSG_` file before it is sent; a FAIL is fixed first. "Status" or "what's happening?" from anyone gets the four lines plus "Waiting on" |
| RV-22 | `FEEDBACK.md` updated after each sign-off; one pull request per task to `wiom-tech/wiom-builder-documents` under `Solution to Design V3.0/feedback/`, only on the builder's OK (`reference/feedback.md`) | The Guide starts `FEEDBACK.md` at S0 and fills each step's section in the gate intake that records that sign-off (`FEEDBACK UPDATED <step>`). At the end (package, final mode) it asks the builder for the OK and, on it, opens the pull request with the Revora run's GitHub access, carrying only `Solution to Design V3.0/feedback/<run-id>.md`. This is the one write to a repo any Revora agent makes. No write access: give the builder the file and log `FEEDBACK PR — not sent: <why>` |

| RV-23 | The working prototype in `review1` and `review3` (and the review canvas's **Your reply** board, the same text shape) carries the reviewer's reply (working-prototype SKILL.md §1a): **Your pick** under each choice (Pick, or **Something new** with their own idea), **Your note** under every step, "Take the suggestion for the rest", the answer (Lock it or Not yet) and **Copy my reply**. Phase 1 Gate W·V reads the pasted reply | Adopted. In Revora it is how marks on the page reach the record (RV-16): the page keeps them only in that browser, so every review turn (Reviews 1, 2 and 3) asks the reviewer to tap **Your reply**, then **Copy my reply**, and paste it in the reply. The Guide reads a pasted reply at gate intake as the words of the person who pasted it: each pick is a `RULING` (Review 1) or their answer on that choice; "Something new" and each note on a step are change notes, naming the step and the options on when it was written; "Not picked yet" stays open and is asked again; "Take the suggestion for the rest" is "Accept all suggestions" for the choices not picked; the answer line is their gate answer (Lock it, Not yet, or Change when it carries changes). A reply pasted by the builder is the builder's words: an owner's yes still needs that owner (RV-18). The kit's reply is off in `first` and `final` |
| RV-24 | Solution to Design starts from a PRD whose solution is decided. Conceptual Design V3 (`Conceptual Design V3.0/`) takes a problem to one agreed concept and ends with `CONCEPT.md`, "the PRD with the solution decided", which is put into Solution to Design's first box | Revora runs only Solution to Design. **A run may start from `CONCEPT.md`:** the Guide reads it as the PRD of record (S0, S1). The PRD owner is the problem owner who agreed it ("Agreed by"); the app comes from its "App" line, checked against its §4 screens; §1 gives the objective and the measure, §7 the number that moves first; §4 names the screens S2 reads; every open item in §8 and §12 becomes a `PRD-` question for the owner it names (an accepted gap stays accepted, with who accepted it); each §11 alignment is a settled fact, logged as a `DIRECTION` line with its owner's words and link, never asked again; its draft screens and click-through are rough drafts, a hint for S4, never the storyboard. **A problem with no decided solution** (a symptom, a metric, a diagnosis file, no PRD and no `CONCEPT.md`): the Guide designs no concept. At S0 it asks the starter one question in the question shape, A (suggested): run Conceptual Design V3 first, from its guide page (`Conceptual Design V3.0/guide/index.html`) or `RUN_PROMPT.md` in Claude Code, then start this run again with its `CONCEPT.md`; B: hand in the PRD or the decided solution. It ends `Next: parked`. **Feedback paths:** a Solution to Design run's `FEEDBACK.md` always goes to `Solution to Design V3.0/feedback/<run-id>.md` (RV-22), also when it started from `CONCEPT.md`. The concept run's lessons go to `Conceptual Design V3.0/feedback/<run-id>.md`, sent by Conceptual Design V3 itself, never by a Revora agent |

| RV-25 | The 2026-12-10 update (PR #172): F8 is not run, the one build is E8 (the happy flows and every corner case), captured once at E9 with "Built vs canvas"; Review 1 and Review 2 also get the **review canvas** (`skills/review-canvas/`), Review 2 on the canvas alone, drawn from the screenshot repo with the design system's parts; the designer's brief (`brief.json`) opens the Review 1 prototype and the canvas; the hand-over has five parts, the fifth the canvas (redrawn where a ruling changed it, icons as the APK's); on the customer app the chat is not walked or captured unless the run changes its UI; canvas comments are read as change notes; the agent never posts or messages anyone | Adopted, with these Revora changes. **Who:** the Guide draws the canvas (S4f inside `workflow-page`; F9 and the hand-over redraw in the new skill `s2d-review-canvas`, `Next: guide:canvas`); the Builder builds once at E8. **Publishing (RV-3):** Revora has no Design canvas page, so the canvas is `<app>/review-canvas.zip` (its flattened boards) plus its PNGs, attached to the Linear issue under one name for the run; its link is that attachment (or the file name with no issue). **Comments:** a Linear attachment has no canvas comments, so marks on the canvas reach the run only through the reply (RV-16, RV-23). **Messaging:** the Guide still attaches files and posts gate turns, `PRD-` questions and the Review 1 ticket's comments on Linear, as this file says (RV-3, RV-19); it sends nothing anywhere else (no Slack, no WhatsApp), and every message to another team is drafted for the builder to send |

## 10. Context files

Paths are in `<docs>`. The lanes name their own context files; read those when you apply a lane. Below is what each agent reads on every run, before any skill.

| Agent | Always | When needed |
| --- | --- | --- |
| Guide | this file; `skills/product/revora-agents/shared/writing-rules.md`; `Solution to Design V3.0/01-solution-to-design-agent/formats/talking-card.md`; `Solution to Design V3.0/README.md`; the procedure's §1–§5 and §12; `Solution to Design V3.0/01-solution-to-design-agent/skills/solution-notebook/SKILL.md`; `Solution to Design V3.0/context/00-global-context/Wiom-Operational-Terminology.md`; `Solution to Design V3.0/context/00-global-context/Wiom-System-Terminology.md` | The procedure section the skill names; the lane files the skill names; `Solution to Design V3.0/context/01-solution-context/13-CSP-Persona.md` (CSP side) or `14-Customer-Persona.md` (customer side) |
| Critic | this file; the lane file the skill names, in full | The procedure section the skill names; the format file the lane names |
| Builder | this file; the procedure's §7 "The base commit" and §12 | The lane file the skill names; the I-procedure's I11 and I12 (`<CSP>/02-implementation-design-agent/skills/implementation-design-agent/SKILL.md`, `<CUS>/02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md`) |

Never read: anything under `_archive/`, `_maintainer/` or `90-later-versions/`; the conceptual-design skills (problem-diagnosis, concept-board, conceptual-design-agent) and Conceptual Design V3's procedure (`Conceptual Design V3.0/01-concept-agent/skills/`, its `lanes/`), which this workflow does not run (RV-24 reads only its README and hand-off format); the `design-skills` folder in Revora.

## 11. Tools

| Agent | Tools | If down |
| --- | --- | --- |
| Guide | The docs repo (read; one feedback pull request per task, RV-22), and Python 3 to run its checks, the storyboard kit (`build_storyboard.py`), the working-prototype kit (`build.py`) and the review-canvas kit (`build.py`, `flatten.py`, `render_png.sh`), with headless Chrome or Chromium for the kit's `selftest`, the canvas renders and the storyboard PNGs, and Node for the canvas's `dc_logic_test.js`; the app repos `wiom-tech/wiom-csp-app-apr09` (`master`) and `wiom-tech/customer-app-kotlin` (`main`), read only; the other repos in the Boundary Maps, read only; code search; Linear (read the issue and its comments, comment, attach, create the Review 1 ticket) | Docs repo or app repo: blocked note, `Next: blocked: cannot read <repo>`. Linear: carry on, keep files in the run folder, add an open item `Linear down: files not attached` |
| Critic | The docs repo (read); the app repos, read only, for the corner-case scan | Blocked note, `Next: blocked: cannot read <file> from the repo` |
| Builder | The docs repo (read); the app repo (clone, one local branch); JDK 21, the Android SDK (`$ANDROID_HOME`), an Android emulator, jadx (a pinned release); Chrome or Chromium, headless, for the working prototype's `selftest` (RV-20); Linear (attach) | No SDK, emulator or jadx: blocked note, `Next: blocked: no Android build environment: <what is missing>` (RV-10). Never a prototype drawn from the specs (procedure R8) |

## 12. Tested and untested

Tested in the Product workflow (Dhruv's guide, marked [tested] there): prompts pasted into Prompts; skills uploaded with their format files and check script; shared rules and context read from the repo by exact path; `Next:` routing; one routing output per run; `Next: blocked: <reason>`; review loops capped at 2; one agent keeps the running record; no `: ` inside a skill description.

Tested here: one made-up case (the synthetic payout-delay PRD) walked by hand through every step and ten unhappy paths, acting only from these files (26 Nov 2026). Its 21 findings are fixed in v1.1.

Not yet tested here:
- The whole workflow, end to end, in Revora. No PRD has run through it. It is set up there as a draft (README, "Setting it up in Revora").
- Runs clone repositories as the person who starts them: each designer must connect their own GitHub in Revora first. The first machine test failed on exactly this ("could not read Username for github.com").
- Whether a Revora machine can build the CSP mock APK and run an emulator for the E9 captures (another team's workflow compiles the CSP app on Revora machines with JDK 21 and `$ANDROID_HOME`; none is known to run an emulator). The S2 baseline no longer needs either: it is copied from the screenshot repos, which the designer's GitHub must be able to read.
- How Revora passes the run folder between steps, and how big a folder or Linear attachment it carries (APK, capture zips, bundles).
- Whether the Guide can hold a whole pass (F1–F5) in one run, or needs the pass split per lane.
- Gate pages as Linear attachments, in place of a hosted link (RV-3).
- The storyboard in Revora: the Guide drawing it from the captures in one run, the builder reviewing a page with no store and answering in the reply (RV-16), and the PNG export on a Revora machine (RV-15).
- v1.5 (11 Dec 2026): the review canvas drawn, zipped and attached on a Revora machine, and reviewed from a Linear attachment with no canvas comments; the one build at E8 (RV-25).
- v1.4 (9 Dec 2026): a pasted **Copy my reply** read at gate intake (RV-23), and a run started from a real `CONCEPT.md` (RV-24).
- The V3.0 alignment (RV-18 to RV-22, 8 Dec 2026): an owner answering through a Linear comment that the Guide reads at gate intake; the Guide creating the Review 1 ticket; the working-prototype kit and its Chrome selftest on a Revora machine; the feedback pull request from a Revora run's GitHub access.
