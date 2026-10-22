---
name: workflow-context
description: Build, refresh, restructure, test or terminology-sweep a Wiom workflow context folder (context/04-workflow-context/<slug>/), a code-checked, design-level model of one workflow for a solving agent. Use when asked to document how a workflow works today, write, update or check a workflow folder against code, test whether it is enough, or add the next workflow from the Workflow Inventory.
---

# Workflow context folders

A workflow context folder tells an AI agent how one workflow works today, why, and where it can change, so it can
choose the **conceptual design** of a solution to a problem statement. Folders live in
`context/04-workflow-context/<slug>/`.

**The standard is four questions** (Q1 where it lives, Q2 why it happens, Q4 what else moves, Q10 the right place
to intervene), worded in `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`. Every part of a folder serves
them; every test scores against them.

## Files

`<skill>` is this folder; `<repo>` is `wiom-builder-documents`; `<run>` and `<snapshots>` are set in step 0;
`<scratch>` is your session scratchpad.

| File | What it is |
|---|---|
| `MODES.md` | Every mode but generate |
| `TEMPLATE.md` | Folder format; `_maintainer/` (issues register, provenance); rule (4), production configuration |
| `WRITING-RULES.md` | Rules every folder shares: words, abbreviations, states, references, labels, severity, wiring |
| `TERMINOLOGY-TEMPLATE.md` | The format of a folder's `<SLUG>-TERMINOLOGY.md` |
| `RUBRIC.md` | Test scoring, lead severities, the pass, regression and stop rules |
| `prompts/` | One template per role, plus `sweep.md`; `PLACEHOLDERS.md` says how to fill them |
| `scripts/` | `snapshot.sh`, `interfaces.py`, `duration-bindings.py`, `lint-folder.sh`, `lint-terms.py`; each header gives usage |
| `context/_maintainer/RULINGS.md` | Owner rulings that are not terms |
| `HISTORY.md` | Why the rules are as they are; not needed to run the skill |

## How it runs

You are the **orchestrator**. Run the roles through the **Agent tool** (`subagent_type: general-purpose`), filling
the templates in `prompts/`. Don't use the Workflow tool: it relays the user's message to every subagent as
outranking its task.

| Role | Model | Count |
|---|---|---|
| Interface reader | Sonnet | One per interface (each app, Wiom Hub, server presenters); pointer rows, no verdicts |
| Author | Opus | One, resumed with SendMessage for narrow fixes; fresh for a sweep, a revise or after several passes (`author-fix.md`); one per new folder in a split |
| Checker | Opus | One, fresh |
| Cross-folder checker | Opus | One per run that touches folders with hand-offs between them (step 6b) |
| Problem author, solver, grader | Sonnet, Opus, Opus | One each per test round |
| Fact verifier | Opus (cross-service), Sonnet (lookup) | Read-only; confirms a fact in code before you write it into a global file |

**Agent budget.** The session runs at most 20 agents at once, helpers included, and refuses the rest with "Do not
retry". Keep about 12 or fewer running; launch interface readers yourself; helpers launch none. After every reply,
look for a refused or failed spawn and relaunch its slice.

**Cost:** about 8–12M tokens for a new or revised folder (each test round 1–1.5M); 0.1–0.3M per folder for a
sweep. Tell the user before you start, and run only when they asked for this work or invoked this skill.

## Procedure

### 0. Set up
- Work on a branch of `<repo>`, never `main`; if needed create `context/<slug>` from an up-to-date `main` first.
- **Run folder** `<run>` = `<repo>/context/_maintainer/runs/<date>-<name>/` (unpublished; survives the session):
  `RUN.md` (ledger: `MODES.md#several-folders-at-once`), `prompts/`, `leads/`, `rounds/`.
- **Snapshot folder** `<snapshots>` = `~/Claude/.workflow-context-runs/<date>/` (outside the repo, kept until the
  folder's next refresh): `src/` and `repos.txt`. Reuse one when the owner wants the run on the same code as other
  folders.
- **Pin the skill:** write `git -C <repo> rev-parse HEAD` in `RUN.md`. The installed skill is a symlink to the repo,
  so the checked-out branch is the live skill; log any skill change made mid-run in `RUN.md`.
- Use absolute paths everywhere: subagents have no fixed working folder.

### 1. Pick the workflow and the mode
Take the slug from `<repo>/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory.md` (§2); profiles are
in `workflow-inventory-profiles.json` beside it (`profiles[].slug`). Prefer PRIMARY workflows. A folder covering a
journey of several inventory slugs takes the journey's name and lists the slugs in provenance. Pick the mode
([Modes](#modes)).

### 2. Scout (you, no agents)
1. **Read the profile as a lead, not a source**: it is often written from specs.
2. **Settle the words.** Check the workflow's names (task, records, actors) against
   `context/00-global-context/Wiom-Operational-Terminology.md`, `Wiom-System-Terminology.md` and
   `context/_maintainer/RULINGS.md`; write the one-line description in canonical terms. Take conflicts to the owner
   now.
3. **Find the repos** with `/Users/dmw/Claude/wiom-platform-map/`: `AGENTS.md` (concept → repo), `_memory/REFS.txt`
   (repo → path; it wins where two checkouts look alike). Scan-only clones: `$WIOM_REPOS` (default
   `~/Claude/.wiom-map-repos`). `csp-os-yaml`, `booking-service-java`, `CustomerApp-KOTLIN` and `wiom-csp-app-apr09`
   under `~/Claude/` are a developer's live trees: never stash, reset, check out or merge in them. A repo the map
   lacks: ask.
4. **Name each repo's deployed branch:** usually `origin/main`, never a feature branch REFS.txt may name; when
   unsure, read `.github/workflows`, then ask. The CSP app builds production from `master` while `development` is
   ahead: the owner picks one per run. Clones lag: compare with `git ls-remote origin <branch>`, ask whether to
   fetch, and record the sha.
5. **Search the code** with seed terms to confirm the repos, and sketch the likely steps. Hand these over as
   **leads**: mark any conclusion (reachability, "X causes Y", an amount) unverified.
6. **Find the main path.** Read where the apps assign experiments and remote config, and the code defaults, and
   apply `TEMPLATE.md`, "Main path"; if the result looks wrong, ask the owner. Production configuration is out of
   scope (`TEMPLATE.md` rule (4)).
7. **Pick the issue id prefix** (`TEMPLATE.md`, "_maintainer") and check it is unique:
   `grep -h '^### ISS-' context/04-workflow-context/*/_maintainer/issues-register.md`.

### 3. Snapshot the code
```bash
<skill>/scripts/snapshot.sh <snapshots>/src <snapshots>/repos.txt   # lines: name|/absolute/path|<sha or origin/branch>
<skill>/scripts/duration-bindings.py <snapshots>/src
```
Pin the shas from step 2. Add `--fetch` only if the owner agreed in step 2.4 (it moves `origin/<branch>`, never a
working tree). Every repo must print `files=N`; any `FAIL` stops the run. Keep the shas for the prompts and
provenance. Every `duration-bindings.py` line goes into the author's hints as a unit to check.

### 3b. Interface inventory
1. Run `<skill>/scripts/interfaces.py <snapshots>/src <seeds> --server <presenter repos> --out
   <run>/interfaces-<slug>.md`. Seeds: record names, endpoint fragments, code words (`install/candidates`). Add
   `--min-hits 2` when seeds include common words (read what it left out), and `--expand-modules` where an app has a
   multi-screen wizard, whose steps often never name the workflow. Presenter repos: services whose code decides what
   a screen shows (the CSP gateway's feed, the booking service's chat, message services).
2. Launch one **interface reader** (`prompts/interface-reader.md`) per section of that file, two for a section over
   about 40 candidates. Each writes `{{FOLDER}}/_maintainer/interfaces/<interface>.md`.
3. Check every candidate has a row or a "Not this workflow" reason. Relaunch a reader for anything under "Not read";
   3b is done when that list is empty.

The inventory is closed: the author ends every row, the lint checks it, the checker audits it against the code tree.

### 4. Author writes
Fill `prompts/author.md` for the mode (`prompts/PLACEHOLDERS.md`; `{{WORKFLOW_HINTS}}` carries your scouting and
the duration list) and launch it. Run [your checks](#your-checks-after-every-agent). Ask
its owner questions after the pass ([format](#owner-questions)); the author doesn't wait.

### 5. Checker
Fill `prompts/checker.md`; launch it. Its leads go to `<run>/leads/checker.md`.

### 6. Author fixes
Send `prompts/author-fix.md` with the leads file; write each as a lead (`author-fix.md`). Run your checks.

### 6b. Cross-folder check
On every run, `<skill>/scripts/lint-terms.py <repo>/context/04-workflow-context`: fix `TERMSPLIT` and `LEGACY`
errors, review `TERMDUP` lines. When the run touches a folder with hand-offs to another (core §8), launch
`prompts/cross-folder-checker.md` once each folder's checker leads are fixed, **before round 1**; its leads go to
each folder's author. A shared word has one home (`WRITING-RULES.md`, "Which file wins").

### 7. Test rounds
Each round K:
1. **Problems.** From round 2, copy the previous round's failing problems (`RUBRIC.md`, "Regression") word for word
   into `<run>/rounds/rK-problems.md`. The **problem author** writes the rest to `<run>/rounds/rK-new.md` from a mix
   you set by `RUBRIC.md`, "Problem mix"; append them (P1–P3 in all) and add them to `<run>/prior-problems.txt`.
   **Siblings:** `git -C <repo> archive <sha> context/04-workflow-context/<sibling> | tar -x -C
   <scratch>/siblings-rK` for each sibling; give the path and sha as `{{SIBLINGS}}` to the solver and grader.
2. **Solver** answers all three in `<run>/rounds/rK-answers.md`.
3. **Grader** scores them in `<run>/rounds/rK-grade.md` and writes leads.
4. **Author fixes** every lead (`author-fix.md`), pass or not. Run your checks.

Pass, regression and stop rules: `RUBRIC.md`. An **inventory pass** (when the stop rule calls for one): re-run
`interfaces.py` with the seeds the failing leads show were missing, readers for the new candidates, a fresh revise
author limited to the new rows, a checker pass on them; then resume the rounds.

### 8. Record and register
- **`_maintainer/provenance.md`** (only you write it; fields in `TEMPLATE.md`, "_maintainer"): include the skill's
  commit, the snapshot path, `Terminology: v<N>` (the global files' version checked against), proposed terms and
  the owner's answers.
- **`context/context-index.md`:** a "Start here" row and a `04-workflow-context/` row, in canonical terms (check
  them by hand against the banned words, `WRITING-RULES.md`, "Which file wins": the lint reads only a folder).
- **`USING-WORKFLOW-CONTEXT.md`:** the "Which folder" table, with the hand-offs that cross.
- **`v1/context/registry.json`** (next free `S` id → `00-core.md`) and **`v1/context/INDEX.md`** ("Existing workflow").
- **`context/_maintainer/RULINGS.md`:** a row per new ruling that is not a term.
  **`context/_maintainer/OPEN-ITEMS.md`:** open items.
- **Derived copies** outside `context/` (in `Wiom Unified Design Builder (C+I) V2.0/`, the
  `00-shared/rulebook/org-context/` snapshot of `csp-design-builder/` and of `customer-design-builder/`;
  the customer one is synced from Rukmum's repo): mark stale in the header, or regenerate.

### 9. Ship
Push the branch and `gh pr create --base main` (`main` is protected). Merging publishes `context/` except
`_maintainer/`, `_archive/` and `03-interdependence-context/` (`node serve/server.js --list`). Folders stay `DRAFT`
until a person reviews them.

## Your checks after every agent

1. **Baseline** before launch: `git -C <repo> status --porcelain -uall > <scratch>/before.txt`.
2. **Compare** after the reply. Every new or changed path must be in the agent's write scope: folder files for the
   author, its own `_maintainer/interfaces/<interface>.md` for a reader, its own output file in `<run>` for others.
3. **Revert only what that agent changed outside its scope** (`git checkout -- <path>`, or delete a file it
   created). Never touch a path already in the baseline: it is someone's own work. Record breaches in provenance.
4. **Lint:** `<skill>/scripts/lint-folder.sh --require-inventory <folder>` reports 0 errors. Drop
   `--require-inventory` only in a sweep of a folder with no inventory; `--partial` only mid-write.
5. **Read what changed** in design hazards and diagrams.
6. **Spot-check against code:** one state list against its field's definition, and every changed claim behind a
   critical or major lead, reading both sides of any boundary (sender and receiver, in every state of the receiving
   record). Check a doubt that matters yourself before passing it on; an agent's report of what it read is not
   evidence.
7. **Refused or failed spawns:** relaunch the slice.
8. **Stalls:** resume the agent with SendMessage (ToolSearch `select:SendMessage` if deferred) and ask it to write
   its output file as it goes.

## Owner questions

Agents list questions; you merge duplicates across folders and send each as:
1. **What happens today**, as the customer, CSP or staff member sees it, in one or two sentences. No identifiers.
2. **What is unclear.**
3. **Options**, each with what it changes and in which folders.
4. **Recommendation.**
5. **Blocking or not.**

Code names only in a closing parenthesis. Answers go in provenance; rulings that aren't terms in `RULINGS.md`.

## Modes

| Mode | When | Read |
|---|---|---|
| Generate | No folder exists | Steps 0–9 |
| Several folders at once | Two or more folders in one run | `MODES.md#several-folders-at-once` |
| Revise | A folder failed testing, was built before the current skill, or a skill change alters how folders are built | `MODES.md#revise` |
| Split | One folder becomes two or more | `MODES.md#split` |
| Restructure | Older layout (the lint's `LAYOUT: … old layout left behind` lines) | `MODES.md#restructure` |
| Refresh | Code moved under a current folder | `MODES.md#refresh` |
| Sweep | A terminology version, owner rulings or a new skill rule changes words or scope | `MODES.md#sweep` |

## Rules that are easy to break
- **Leads, not fixes.** Checkers and graders never write replacement text; the author re-reads the code.
- **Write scope in every prompt.** No agent edits the skill, a plan, a spec, the index or `provenance.md`.
- **Never claim a pass the last round didn't show,** and never write anything in the owner's name.
- **Code is the source.** Snapshots at pinned refs; never specs or docs as facts. Where terminology sources disagree
  or a meaning is unclear, ask the owner.
