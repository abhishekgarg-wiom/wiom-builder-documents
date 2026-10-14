---
name: workflow-context
description: Build, refresh, restructure or test a Wiom workflow context folder (context/04-workflow-context/<slug>/) — a code-checked, design-level model of one end-to-end workflow (actors, systems map, journey with business branches, problem router, a front-end view of each actor's actions, a back-end view of each entity's state lifecycles using exact code states, a sequence diagram per workflow step, rules, money, design hazards, hand-offs to other workflows) that lets an AI agent choose the conceptual design of a solution to a problem statement. Use when asked to document how a workflow works today for a solving agent, write or update workflow context, check a workflow folder against code, test whether it is enough, or add the next workflow from the Workflow Inventory.
---

# Workflow context folders

A workflow context folder tells an AI agent how one workflow works today, why it behaves as it does, and where it
can change. The agent has a problem statement and uses the folder to choose the **conceptual design** of a
solution; the next stage reads the code for detail. Folders live in `context/04-workflow-context/<slug>/`. The
first is `netbox-recovery/`; look at it to see a finished folder.

**The standard is four questions** (Q1 where it lives, Q2 why it happens, Q4 what else moves, Q10 the right place
to intervene), worded in `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`. Every part of a folder serves
them; every test scores against them.

**Contents:** [Files](#files) · [How it runs](#how-it-runs) · [Procedure](#procedure) ·
[Placeholders](#placeholders) · [Your checks](#your-checks-after-every-agent) · [Modes](#modes) ·
[Rules that are easy to break](#rules-that-are-easy-to-break) · [Lessons](#lessons)

## Files

| File | What it is |
|---|---|
| `SPEC.md` | The original approved design (2026-10-01). Superseded where it differs from this file, `TEMPLATE.md`, `RUBRIC.md` or `prompts/` (the 2026-10-09 changes: interface inventory, six roles, revise mode, two-round pass) |
| `TEMPLATE.md` | The folder format: core, `01-actions.md` (front end), `02-lifecycles.md` (back end), workflow steps, terminology file, `_maintainer/` (issues register format, provenance fields) |
| `WRITING-RULES.md` | Rules every folder shares: plain writing, abbreviations (only those a terminology file defines), what counts as a state and how to spell it, the reference forms, folder terms, labels, severity, switch states, set phrasings |
| `TERMINOLOGY-TEMPLATE.md` | The format of each folder's `<SLUG>-TERMINOLOGY.md` |
| `RUBRIC.md` | How a test round scores a folder; lead severities; the pass and stop rules |
| `prompts/` | One template per role: `interface-reader.md`, `author.md`, `author-fix.md`, `checker.md`, `problem-author.md`, `solver.md`, `grader.md` |
| `scripts/snapshot.sh` | Read-only copies of repos at their deployed refs; fails loudly on a bad path, ref or empty copy |
| `scripts/interfaces.py` | Lists candidate interfaces (screens, sheets, dialogs, label files, experiment assignment, Wiom Hub pages, server presenters) holding the workflow's seed terms |
| `scripts/lint-folder.sh` | Mechanical checks (its header lists every tag and the conventions it relies on); `--partial` while files are still missing |
| `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md` | The solving agent's guide; the one home of the ten questions |
| `context/03-interdependence-context/README.md` | Placeholder: how workflows connect. Not built yet. |
| `_archive/` | Superseded specs, plans and the old generator. History only; nothing here uses them. |

## How it runs

You (the session running this skill) are the **orchestrator**. You run six roles through the **Agent tool**
(`subagent_type: general-purpose`), filling the templates in `prompts/`. Don't use the Workflow tool for this
skill: it relays the user's message to every subagent as outranking its task, which twice led agents to edit the
skill and log decisions the owner never made.

| Role | Model | Count |
|---|---|---|
| Interface reader | Sonnet | One per interface (each app; Wiom Hub; server presenters), before the author. Writes pointer rows, no verdicts |
| Author | Opus | One agent, resumed with SendMessage for narrow fix passes; a fresh one for a sweep, a revise, or after several passes (`author-fix.md`). A split: one fresh author per new folder |
| Checker | Opus | One fresh agent |
| Problem author | Sonnet | One per test round |
| Solver | Opus | One per test round, for all three problems |
| Grader | Opus | One per test round |

**Agent budget.** The session runs at most 20 agents at once, helpers included, and refuses the rest with "Do not
retry". On 2026-10-08 three authors fanning out hit it: five of one author's eight helpers never ran, the author
covered their slices with a few greps and never said so, and all four of that folder's critical leads sat there.
Keep about 12 or fewer running; launch interface readers yourself; authors run at most two helpers and helpers run
none. After every reply, look for a refused or failed spawn and relaunch its slice.

**Cost:** a new folder takes about 4–6 interface readers (Sonnet, 0.2–0.4M each), the author (1–1.5M for the first
write), the checker (about 0.5M) and its fix pass, and at least two test rounds, since PASSED needs two (each about
1–1.5M: problem author 0.1M, solver 0.25M, grader 0.35M, the author's fix pass 0.3–0.8M). Expect about 8–12M per
folder. Observed before the inventory: 5.8M with three rounds; 6.8M and 8.7M for two folders that stopped without a
pass. A resumed author's
pass costs more as its context grows. Tell the user the cost before you start, and run only when they asked for
this work or invoked this skill.

## Procedure

### 0. Set up
- In the context repo (`wiom-builder-documents`), work on a branch, never `main`. If you're not on one, create
  `context/<slug>` from an up-to-date `main` before any agent writes.
- Make a scratch folder for the run, `<scratchpad>/<slug>/`, with `src/` (snapshots), `leads/` and `rounds/`.
  Use absolute paths everywhere: subagents have no fixed working folder.

### 1. Pick the workflow and the mode
Take the slug from `Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md` (§2). Full profiles are in
`workflow-inventory-profiles.json`: a list under `profiles`, each with a `slug`. Prefer PRIMARY workflows. A folder
may cover a whole journey that spans several inventory slugs (`booking-to-install` covered ten before it was split): then its slug is the
journey's name, and its provenance lists the inventory slugs it covers. Then pick
the mode (see [Modes](#modes)): **generate** if no folder exists, **restructure** if one exists in an older layout
(the lint reports `LAYOUT:` lines for old files), **refresh** if one exists and code has moved.

### 2. Scout (you, no agents)
1. **Read the profile as a lead, not a source.** It is often written from specs and can be stale.
2. **Settle the words first.** Check the workflow's names (its task, its records, its actors) against
   `context/00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`. The inventory's
   own name may use a retired word. Write the one-line description in canonical terms. Take any conflict to the
   owner now, before the author starts.
3. **Find the repos.** `/Users/dmw/Claude/wiom-platform-map/` maps the estate: `AGENTS.md` (concept → repo) and
   `_memory/REFS.txt` (repo → local path). Scan-only clones live under `$WIOM_REPOS` (default
   `~/Claude/.wiom-map-repos`). Four repos under `~/Claude/` are a developer's live working trees
   (`csp-os-yaml`, `booking-service-java`, `CustomerApp-KOTLIN`, `wiom-csp-app-apr09`): never stash, reset, check
   out or merge in them. Where two checkouts look alike, use the one REFS.txt names. A repo the profile names but
   the map doesn't have: say so and ask.
4. **Name each repo's deployed branch.** Usually `origin/main`. The CSP app's production build runs from `master`
   (`release-build.yml`) while `development` is ahead of it: which one to read is the owner's choice for each run;
   ask, and record the answer in provenance. REFS.txt may record a developer's feature branch (it does for
   `csp-os-yaml`): that is not what is deployed. When unsure, read the repo's deploy config (`.github/workflows`,
   deployment files) for the branch that deploys; if it still isn't clear, ask the owner. Compare each local
   `origin/<branch>` with GitHub (`git ls-remote origin <branch>`): local clones often lag (10 of 19 did on
   2026-10-08). Ask the owner up front whether to fetch, then record the sha of `origin/<branch>`.
5. **Search the code** with seed terms to confirm which repos hold the workflow, and sketch the likely workflow
   steps for the author. What you hand over are **leads**: mark any conclusion (reachability, "X causes Y", an
   amount) as unverified, so the author re-derives it. On 2026-10-08 authors repeated scouts' wrong conclusions
   ("hand-off exhaustion moves the task to the platform") and framings (a legacy main path, "install proof").
6. **Find which path new cases take today.** A/B experiment arms and remote config can send every new case down
   one path while older paths stay in the code (on 2026-10-08 only four booking groups were assigned to new
   bookings; the author's first draft followed a legacy one). Read where the apps assign experiments and remote
   config, and the code defaults. The folder's main path follows what new cases do; older paths are marked
   branches; the production split is out of scope (`TEMPLATE.md` rule (4)).
   **Production configuration is out of scope:** never state what an environment sets, whether a timer or scheduler
   runs in production, or raise an issue on it (owner, 2026-10-14).
7. **Pick the issue id prefix:** the workflow's acronym in the System Terminology file (NBREC), or else a short word
   in capitals that names it (RESTORE, INSTALL). It must differ from every other folder's prefix (`grep -h '^### ISS-'
   context/04-workflow-context/*/_maintainer/issues-register.md`).

### 3. Snapshot the code
```bash
<skill>/scripts/snapshot.sh <scratch>/src <scratch>/repos.txt     # lines: name|/absolute/path|<sha or origin/branch>
```
Pin the shas you recorded in step 2 so the snapshot matches what you scouted. Add `--fetch` only if the owner
agreed to fetch in step 2.4; it moves `origin/<branch>` but never touches a working tree. Every repo line must print
`files=N`; any `FAIL` stops the run until fixed. Keep the printed shas for the author's prompt and `provenance.md`.

### 3b. Interface inventory
1. Run `<skill>/scripts/interfaces.py <scratch>/src <seeds> [--min-hits 2] --server <presenter repos> --out
   <scratch>/interfaces-<slug>.md`. It stops with an error if an app's snapshot folder or a `--server` path is
   missing (rename with `--app`). Seeds: the workflow's record names, endpoint path fragments and code words
   (`install/candidates`, `security-deposit`, `es-recharge`); with common words in the list use `--min-hits 2` and
   read what it says it left out. Presenter repos: the services whose code decides what a screen shows (the CSP
   gateway's feed, the booking service's chat, message services). Aim for at most about 40 candidates per reader.
2. Launch one **interface reader** (`prompts/interface-reader.md`, Sonnet) per interface section of that file (two
   for a section over about 40 candidates), within the agent budget. Each writes
   `{{FOLDER}}/_maintainer/interfaces/<interface>.md`, the one exception to "other roles write only to scratch".
3. Check each file has a row for every candidate, or a "Not this workflow" line with a reason. Relaunch a reader for
   any candidate under "Not read"; step 3b is not done until that list is empty.

**Split folders:** the readers write to the old folder's `_maintainer/interfaces/` as staging. Each new folder's
author copies the rows its folder owns into its own inventory and ends them; you check every staging row landed in
exactly one new folder before removing the old folder.

The inventory exists because discovery happened in testing: 28 of 29 failing round leads on 2026-10-08 came from
screens and presenters nobody had listed. It is closed: the author ends every row as an action row or "not
design-level: <reason>", the lint checks that, and the checker audits the list against the code tree.

### 4. Author writes
Fill `prompts/author.md` for the mode and launch it. When it replies, run [your checks](#your-checks-after-every-agent).
Collect the author's questions for the owner (terminology, unclear meanings) and ask them after the pass; the author
doesn't wait for answers.

### 5. Checker
Fill `prompts/checker.md`; launch it. It writes its leads to `<scratch>/leads/checker.md`.

### 6. Author fixes
Send `prompts/author-fix.md` to the author with the checker's leads file. Run your checks. Write each lead as a
lead: never "settle: X is true". On 2026-10-08 a checker's one-sided claim relayed as "settle the UNKNOWN" became a
round 4 critical after three verifiers passed it.

When several folders are built together, run the cross-folder check (step 6b in "Several folders at once") now,
before round 1.

### 7. Test rounds
Each round K:
1. **Problems.** From round 2, copy the previous round's failing problems (one or two; `RUBRIC.md`, "Regression")
   word for word into `<scratch>/rounds/rK-problems.md`. The **problem author** writes the rest as new problems to
   `<scratch>/rounds/rK-new.md`, from a mix you write by `RUBRIC.md`'s "Problem mix" rule; append them to the problems
   file, numbered so the file has P1–P3, and to `<scratch>/prior-problems.txt` so none repeats.
   **Siblings:** extract each sibling folder at the round's commit to scratch (`git -C <repo> archive <sha>
   context/04-workflow-context/<sibling> | tar -x -C <scratch>/siblings-rK`) and give that path and sha as
   `{{SIBLINGS}}` to the solver and the grader.
2. **Solver** answers all three in `<scratch>/rounds/rK-answers.md`.
3. **Grader** scores them in `<scratch>/rounds/rK-grade.md` and writes leads.
4. **Author fixes** every lead (`author-fix.md`), pass or not. Run your checks.

Pass, regression and stop rules: `RUBRIC.md`, their one home. If the stop rule calls for an **inventory pass**:
re-run `interfaces.py` with the seeds the failing leads show were missing, launch readers for the new candidates,
then a fresh author in revise mode limited to the new rows, a checker pass on them, and resume the rounds.

### 8. Record and register
- **`_maintainer/provenance.md`:** the fields in `TEMPLATE.md` ("_maintainer"). Only you write it. Include proposed
  terms and the owner's answers.
- **`context/context-index.md`:** a "Start here" row and a row in the `04-workflow-context/` table.
- **`v1/context/registry.json`:** the next free `S` id, pointing at the folder's `00-core.md`.
- **`v1/context/INDEX.md`:** list the folder in the "Existing workflow" row.
- **`context/_maintainer/NEXT-STEPS.md`:** log open items (facts outside the code, owner decisions, terminology updates).

### 9. Ship
`main` is protected: push the branch and `gh pr create --base main`. Merging redeploys `serve/`, which publishes
`context/` except `_maintainer/`, `_archive/` and `03-interdependence-context/` (check with
`node serve/server.js --list`). Leave folders `DRAFT` until a person reviews them.

## Placeholders

Every path is absolute. `<skill>` is this folder; `<scratch>` is the run's scratch folder from step 0.

| Placeholder | Fill with |
|---|---|
| `{{SKILL}}` | `<repo>/skills/product/workflow-context` |
| `{{CTX}}` | `<repo>/context` |
| `{{FOLDER}}` | `<repo>/context/04-workflow-context/<slug>` |
| `{{SLUG}}`, `{{SLUG_UPPER}}` | the slug, and the slug in capitals (`RESTORE-FLOW`) |
| `{{ONE_LINE_DESCRIPTION}}` | your canonical-terms description from step 2 |
| `{{SRC}}`, `{{SHAS}}` | `<scratch>/src`, and the `name sha ref` lines snapshot printed |
| `{{MODE_LINE}}`, `{{OLD_FILES}}`, `{{CHANGED}}`, `{{EXTRA_SCOPE}}` | from the comment in `author.md` for the mode; `{{EXTRA_SCOPE}}` is empty except in restructure and a split |
| `{{OLD_LEADS}}` | revise: the earlier run's leads and grade files |
| `{{OLD_FOLDER}}`, `{{NEW_FOLDERS}}`, `{{SPLIT_POINT}}`, `{{ID_RULE}}` | a split: the old folder's path; the new folders' paths; the moment the case crosses from one to the other, in the owner's words; and which issue prefix this folder uses (the old one, or a new one with "formerly ISS-…" for moved issues) |
| `{{WORKFLOW_HINTS}}` | the profile's path and slug, seed terms, the repos and why, your sketch of the workflow steps, and the issue id prefix |
| `{{EXTRA_QUESTIONS}}` | extra numbered checks for the checker (a recent change to verify, a claim carried without proof); empty if none |
| `{{OUT_FILE}}`, `{{LEADS_FILE}}`, `{{PROBLEMS_FILE}}`, `{{ANSWERS_FILE}}`, `{{PRIOR_PROBLEMS_FILE}}` | files under `<scratch>` as in steps 5–7 |
| `{{MIX}}`, `{{COUNT}}` | the new problems' voices and situations by `RUBRIC.md`'s "Problem mix" rule, and how many new problems to write (three less the regression problems) |
| `{{INTERFACE}}`, `{{CANDIDATES_FILE}}`, `{{SECTION}}` | for an interface reader: the interface's file name (`csp-app`), the script's output file, and the section heading to read |
| `{{SIBLINGS}}` | for the solver and the grader: the scratch path of the sibling folders extracted at the round's commit, and the sha; "no sibling folders" when there are none |
| `{{INVENTORY_PROFILES}}` | the profiles JSON path from step 1 |
| `{{N}}`, `{{SOURCE}}`, `{{SUMMARY}}` | the fix pass number, whose leads they are, and one line per critical and major lead |

## Your checks after every agent

1. **Before** launching an agent, take a baseline: `git -C <repo> status --porcelain -uall > <scratch>/before.txt`.
2. **After** it replies, compare: `git -C <repo> status --porcelain -uall` against the baseline. Every new or
   changed path must be inside the agent's write scope (folder files for the author; its own
   `_maintainer/interfaces/<interface>.md` for an interface reader; nothing in the repo for the other roles, whose
   output goes to scratch).
3. **Revert only what that agent changed outside its scope:** `git -C <repo> checkout -- <path>` for a tracked
   file, delete a file it created. Never touch a path that was already in the baseline: that is someone's own work.
   Record any breach in provenance.
4. **Lint:** `<skill>/scripts/lint-folder.sh <folder>` reports 0 errors (use `--partial` only while an author is
   mid-write).
5. **Read what changed** in the design hazards and diagrams (`git diff` for tracked files; open new files).
6. **Spot-check against code:** one state list against its status field's definition, and **every changed claim
   behind a critical or major lead**, reading both sides of any boundary it crosses (sender and receiver, in every
   state of the receiving record). If an agent doubts a fact that matters, check the code yourself before passing
   the doubt on. Your confirmations held in every round on 2026-10-08; agents' self-reports didn't: fix replies said
   "I read the cited code" when their transcripts show they hadn't.
7. **Refused or failed spawns** (see "Agent budget"): look for them in every reply and relaunch the slice.
8. **Stalls:** if an agent stops with no output, resume it with SendMessage (load it with ToolSearch
   `select:SendMessage` if it is deferred) and ask it to write its output file as it goes.

## Modes

**Generate:** steps 0–9 as written.

**Several folders at once:** run them in one branch and one run folder, kept in the repo so the run survives an
interrupted session: `context/_maintainer/runs/<date>-<name>/` (not published). It holds:
- `RUN.md`: the ledger. A resume protocol at the top; the owner's rulings; paths; a state table per folder (scouted,
  authored, checked, fixed, each round, passed or stopped, recorded); a dated event log; and one **Next action**
  line, updated after every event.
- `repos.txt`: one snapshot shared by every folder, pinned by sha.
- `scout-<slug>.md`, `prompts/` (every filled prompt, saved as a file so an agent gets a short pointer prompt),
  `leads/`, `rounds/<slug>/`, `prior-problems-<slug>.txt`.
- Running logs: `owner-questions.md` (batched, marked blocking or not), `updates-for-other-context.md` (changes owed
  to global, solution and interdependence context), `skill-improvements.md`.

Each folder moves through steps 3b–8 on its own (pipelined, not in lockstep), within the agent budget.
Commit after every agent step and push after each phase; open a draft PR early. Resume protocol: read `RUN.md`;
check `git log` and `git status`; confirm the snapshot prints `files=N` for every repo, else rebuild it from
`repos.txt`; relaunch any step with no output file as a fresh agent (agent ids don't survive a new session; see
`author-fix.md` for a fresh author); continue from **Next action**. **Step 6b, cross-folder check:** after each
folder's checker leads are fixed and **before round 1**, one Opus checker compares the folders' hand-off tables
(core §8) and shared lifecycles; its leads go to each folder's author. (On 2026-10-08 it ran after the last round,
too late: its seam leads had already failed rounds.) Example:
`context/_maintainer/runs/2026-10-08-three-workflows/`.

**Revise** (a current folder that failed testing, or a skill change that changes how folders are built): steps 0–3b,
then a **fresh** author with the revise mode line in `author.md`, which rebuilds `01-actions.md` from the interface
inventory and re-checks the whole folder against the wiring and state-space rules; then the checker, fixes, the
cross-folder check if siblings changed, and test rounds.

**A split** is a revise into two or more new folders, one fresh author per new folder, in parallel. Each writes only
its own new folder (`{{EXTRA_SCOPE}}`) and reads the old one. A fact goes to the folder where it happens; a defect to
the folder where its cause lives, cited by id from the other. Issue ids are kept for life: one new folder keeps the
old prefix for the issues it takes; the others take a new prefix and map each moved issue as "formerly ISS-…". After
both finish: check the staging inventory (step 3b), lint each new folder (sibling citations resolve once all
registers exist), rename citations in sibling folders by the mapping, then `git rm` the old folder and update the
index and the guide's folder table.

**Restructure** (a folder in an older layout): steps 0–3b, then `author.md` with the restructure mode line,
`{{OLD_FILES}}` listing the old files and `{{EXTRA_SCOPE}}` allowing their removal. Then a checker (it may read the
folder's previous commit to find facts that lost their home), fixes, and test rounds to PASSED, because the
information moves.

**Refresh** (code has moved under a current folder):
1. Snapshot at the new refs.
2. For each repo, list the changed files since the refs in `provenance.md` (`git diff --name-only <old>..<new>`).
3. Use `sources.md` to find what those files back: claims, states, transitions, actions, diagrams.
4. If nothing the folder relies on changed, record the new refs in provenance and stop.
5. If the diff adds or changes screens, sheets, dialogs, label files, Wiom Hub pages or presenters, re-run
   `interfaces.py` and an interface reader for each changed interface, so the inventory stays closed. A folder with
   no inventory yet gets one (step 3b).
6. Otherwise, or then, send `author.md` with the refresh mode line and `{{CHANGED}}`. The author updates
   `02-lifecycles.md`, `01-actions.md`, the inventory's Ends as, the steps, the register, the terminology file and the
   core wherever the diff touches them.
7. One checker pass, focused on what changed. One test round: a PASSED folder that passes it stays PASSED; one that
   fails it is no longer PASSED and needs two passing rounds in a row.

## Rules that are easy to break
- **Leads, not fixes.** Checkers and graders never write replacement text; the author reads the code and writes
  its own fix, in the fact's one home.
- **One home per fact.** A step that restates a transition's condition drifts from it. Detail that changes no
  design goes to builder notes; defects go to the issues register.
- **States are code values.** Only values the code stores in a status field, written as the code's name in
  uppercase (`WRITING-RULES.md`, "States"). Never a reason, flag, computed condition, display status or step.
- **Diagrams are claims.** Every message, state and branch is checked against code.
- **Write scope in every prompt.** No agent edits the skill, a plan, a spec, the index or `provenance.md`.
- **Never claim a pass the last round didn't show,** and never write anything in the owner's name.
- **Abbreviations only where a terminology file defines them** (`WRITING-RULES.md`, "Abbreviations"). Ask the
  owner whenever terminology sources disagree or a meaning is unclear.
- **Code is the source.** Snapshots of deployed branches only. Never use specs or docs as facts, and never stash,
  reset or check out a developer's tree.

## Lessons
From the skill-evolution rerun, 2026-10-09 to 10.
- After the changes, the three folders that had never passed each passed their first round (also under the old
  rubric), and the checkers' first leads fell from 1/6/18 and 1/8/15 to 0/1/10, 1/1/12 and 0/3/9. No round lead was
  about an interface missing from the inventory; the one major was a misread presenter on a row the author had.
  What remains is understanding: where a screen's value really comes from.
- Readers wrote rows in three layouts until one was fixed; a seed list missed a whole wizard (use
  `--expand-modules` where an app has one), and "Not read" lists needed follow-up readers.

From the three-folder run, 2026-10-08 to 09 (one passed, two stopped without a pass).
- **State lists held; wiring and interfaces did not.** Every state list survived every round. Of 57 critical and
  major leads (diagnosed from the agents' transcripts, `context/_maintainer/runs/2026-10-09-skill-evolution/`),
  65% were in code an agent had already read and then misread (18), left out (13) or lost in a helper's reply (6);
  13 were in code nobody opened, mostly app screens, label files, Wiom Hub tabs and the server code that decides
  what a screen shows. Hence the wiring rule, the state-space rule and the closed interface inventory.
- **Pasted helper replies lose facts.** Authors pasted 150k–185k characters of replies and wrote 13–17 files in
  about 20 minutes; right facts were dropped and wrong ones copied. Helpers now write pointer rows to files.
- **The skill's own exclusions hid a critical:** "no copy" and "failure handling stays out" parked the failure
  screen whose message ("escalated to the Wiom ops team") was a round's critical. Messages that say what the system
  did, and what an actor is told on failure, are now in.
- **Tests can put errors in.** A grader's one-sided claim, written in by a fix pass, became a later round's
  critical. Fixes re-derive both sides; the orchestrator re-reads every changed critical or major claim.
- A first draft followed a legacy path because experiments and remote config weren't read. Scout which path new
  cases take before the author starts.
- Authors that delegated reading to helper agents wrote facts they had not seen. The author opens the code itself.
- A single passing round is a sample: netbox-recovery alternated fail, pass, fail, pass under one rule. A folder is
  PASSED after two passing rounds, with regression problems.
- Shared defects across folders (a correction balance forgiven; a first plan's confirmation dropped before the
  access record exists) were found twice, once in each folder. The cross-folder check aligns them; a folder cites
  another folder's Critical id where it bites.

From netbox-recovery, 2026-10-01 to 07.
- One author plus independent checking beats many small agents: a 353-agent run cost ten times more and drifted.
  A separate evidence base caused 47% of defects; the author reads code directly.
- Every failing test lead has been a missing interface or a missing fact in what an actor sees: a missed screen, a
  second approval tool, a sheet's amount. The author lists every interface before writing the actions file.
  (That list lived in the author's reply and was not kept up on 2026-10-08; it is now the closed interface
  inventory, a file the lint and the checker read.)
- State lists written from memory drift from code: the folder's first state lists missed values the code has
  (PROOF_SUBMITTED, PENDING_CSP_RECEIPT, WIOM_INVENTORY) and drew reasons and a computed status as states. States
  are now copied from the field's definition and lint-checked.
- Word budgets forced good facts out; the inclusion test and one home per fact work better. Intent labels,
  exceptions, cost and observables added bulk without helping a design.
- Solvers read too much when nothing routes them; the router and the question-to-source map cut the load.
- A problem that states its own cause tests nothing; problem authors describe only what people see.
- If every detail counts, testing never converges. Test design-level facts and leave detail to the code.
