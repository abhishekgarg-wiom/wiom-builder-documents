---
name: workflow-context
description: Build, refresh, restructure or test a Wiom workflow context folder (context/02-workflow-context/<slug>/) — a code-checked, design-level model of one end-to-end workflow (actors, systems map, journey with business branches, problem router, a front-end view of each actor's actions, a back-end view of each entity's state lifecycles using exact code states, a sequence diagram per workflow step, rules, money, design hazards, hand-offs to other workflows) that lets an AI agent choose the conceptual design of a solution to a problem statement. Use when asked to document how a workflow works today for a solving agent, write or update workflow context, check a workflow folder against code, test whether it is enough, or add the next workflow from the Workflow Inventory.
---

# Workflow context folders

A workflow context folder tells an AI agent how one workflow works today, why it behaves as it does, and where it
can change. The agent has a problem statement and uses the folder to choose the **conceptual design** of a
solution; the next stage reads the code for detail. Folders live in `context/02-workflow-context/<slug>/`. The
first is `netbox-recovery/`; look at it to see a finished folder.

**The standard is four questions** (Q1 where it lives, Q2 why it happens, Q4 what else moves, Q10 the right place
to intervene), worded in `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`. Every part of a folder serves
them; every test scores against them.

**Contents:** [Files](#files) · [How it runs](#how-it-runs) · [Procedure](#procedure) ·
[Placeholders](#placeholders) · [Your checks](#your-checks-after-every-agent) · [Modes](#modes) ·
[Rules that are easy to break](#rules-that-are-easy-to-break) · [Lessons](#lessons)

## Files

| File | What it is |
|---|---|
| `SPEC.md` | The approved design |
| `TEMPLATE.md` | The folder format: core, `01-actions.md` (front end), `02-lifecycles.md` (back end), workflow steps, terminology file, `_maintainer/` (issues register format, provenance fields) |
| `WRITING-RULES.md` | Rules every folder shares: plain writing, no abbreviations, what counts as a state and how to spell it, the reference forms, folder terms, labels, severity, switch states, set phrasings |
| `TERMINOLOGY-TEMPLATE.md` | The format of each folder's `<SLUG>-TERMINOLOGY.md` |
| `RUBRIC.md` | How a test round scores a folder; lead severities; the pass and stop rules |
| `prompts/` | One template per role: `author.md`, `author-fix.md`, `checker.md`, `problem-author.md`, `solver.md`, `grader.md` |
| `scripts/snapshot.sh` | Read-only copies of repos at their deployed refs; fails loudly on a bad path, ref or empty copy |
| `scripts/lint-folder.sh` | Mechanical checks (its header lists every tag and the conventions it relies on); `--partial` while files are still missing |
| `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md` | The solving agent's guide; the one home of the ten questions |
| `context/03-interdependence-context/README.md` | Placeholder: how workflows connect. Not built yet. |
| `_archive/` | Superseded specs, plans and the old generator. History only; nothing here uses them. |

## How it runs

You (the session running this skill) are the **orchestrator**. You run five roles through the **Agent tool**
(`subagent_type: general-purpose`), filling the templates in `prompts/`. Don't use the Workflow tool for this
skill: it relays the user's message to every subagent as outranking its task, which twice led agents to edit the
skill and log decisions the owner never made.

| Role | Model | Count |
|---|---|---|
| Author | Opus | One agent for the run, resumed with SendMessage for each fix pass (see `author-fix.md` for when to start a fresh one) |
| Checker | Opus | One fresh agent |
| Problem author | Sonnet | One per test round |
| Solver | Opus | One per test round, for all three problems |
| Grader | Opus | One per test round |

**Cost (observed on netbox-recovery):** a new folder takes 5 launches with one test round, up to 14 at the
four-round cap. Expect about 6–9M tokens: author 1–1.5M for the first write, checker about 0.5M, and per test round
about 1–1.5M (problem author 0.1M, solver 0.25M, grader 0.35M, the author's fix pass 0.3–0.8M). A resumed author's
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
`workflow-inventory-profiles.json`: a list under `profiles`, each with a `slug`. Prefer PRIMARY workflows. Then pick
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
4. **Name each repo's deployed branch.** Usually `origin/main`; the CSP app ships from `origin/development`.
   REFS.txt may record a developer's feature branch (it does for `csp-os-yaml`): that is not what is deployed. When
   unsure, read the repo's deploy config (`.github/workflows`, deployment files) for the branch that deploys; if it
   still isn't clear, ask the owner. Record the sha of `origin/<branch>` now.
5. **Search the code** with seed terms to confirm which repos hold the workflow, and sketch the likely workflow
   steps for the author.
6. **Pick the issue id prefix:** the workflow's acronym in the System Terminology file (NBREC), or else the slug's
   first word in capitals (RESTORE).

### 3. Snapshot the code
```bash
<skill>/scripts/snapshot.sh <scratch>/src <scratch>/repos.txt     # lines: name|/absolute/path|<sha or origin/branch>
```
Pin the shas you recorded in step 2 so the snapshot matches what you scouted. Add `--fetch` only if you want the
latest remote state; it moves `origin/<branch>` but never touches a working tree. Every repo line must print
`files=N`; any `FAIL` stops the run until fixed. Keep the printed shas for the author's prompt and `provenance.md`.

### 4. Author writes
Fill `prompts/author.md` for the mode and launch it. When it replies, run [your checks](#your-checks-after-every-agent).
Collect the author's questions for the owner (terminology, unclear meanings) and ask them after the pass; the author
doesn't wait for answers.

### 5. Checker
Fill `prompts/checker.md`; launch it. It writes its leads to `<scratch>/leads/checker.md`.

### 6. Author fixes
Send `prompts/author-fix.md` to the author with the checker's leads file. Run your checks.

### 7. Test rounds
Each round K:
1. **Problem author** writes three problems to `<scratch>/rounds/rK-problems.md`. Keep `<scratch>/prior-problems.txt`
   and append each round's problems to it, so none repeats. Choose the round's mix from the rotation in
   `RUBRIC.md`.
2. **Solver** answers all three in `<scratch>/rounds/rK-answers.md`.
3. **Grader** scores them in `<scratch>/rounds/rK-grade.md` and writes leads.
4. **Author fixes** every lead (`author-fix.md`), pass or not. Run your checks.

Pass and stop rules: `RUBRIC.md`. The pass needs the lint at 0 errors on the folder the round tested.

### 8. Record and register
- **`_maintainer/provenance.md`:** the fields in `TEMPLATE.md` ("_maintainer"). Only you write it. Include proposed
  terms and the owner's answers.
- **`context/context-index.md`:** a "Start here" row and a row in the `02-workflow-context/` table.
- **`v1/context/registry.json`:** the next free `S` id, pointing at the folder's `00-core.md`.
- **`v1/context/INDEX.md`:** list the folder in the "Existing workflow" row.
- **`context/_maintainer/NEXT-STEPS.md`:** log open items (production checks, owner decisions, terminology updates).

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
| `{{FOLDER}}` | `<repo>/context/02-workflow-context/<slug>` |
| `{{SLUG}}`, `{{SLUG_UPPER}}` | the slug, and the slug in capitals (`RESTORE-FLOW`) |
| `{{ONE_LINE_DESCRIPTION}}` | your canonical-terms description from step 2 |
| `{{SRC}}`, `{{SHAS}}` | `<scratch>/src`, and the `name sha ref` lines snapshot printed |
| `{{MODE_LINE}}`, `{{OLD_FILES}}`, `{{CHANGED}}`, `{{EXTRA_SCOPE}}` | from the comment in `author.md` for the mode; `{{EXTRA_SCOPE}}` is empty except in restructure |
| `{{WORKFLOW_HINTS}}` | the profile's path and slug, seed terms, the repos and why, your sketch of the workflow steps, and the issue id prefix |
| `{{EXTRA_QUESTIONS}}` | extra numbered checks for the checker (a recent change to verify, a claim carried without proof); empty if none |
| `{{OUT_FILE}}`, `{{LEADS_FILE}}`, `{{PROBLEMS_FILE}}`, `{{ANSWERS_FILE}}`, `{{PRIOR_PROBLEMS_FILE}}` | files under `<scratch>` as in steps 5–7 |
| `{{MIX}}` | three voices from the rotation in `RUBRIC.md` this round hasn't covered yet |
| `{{INVENTORY_PROFILES}}` | the profiles JSON path from step 1 |
| `{{N}}`, `{{SOURCE}}`, `{{SUMMARY}}` | the fix pass number, whose leads they are, and one line per critical and major lead |

## Your checks after every agent

1. **Before** launching an agent, take a baseline: `git -C <repo> status --porcelain -uall > <scratch>/before.txt`.
2. **After** it replies, compare: `git -C <repo> status --porcelain -uall` against the baseline. Every new or
   changed path must be inside the agent's write scope (folder files for the author; nothing in the repo for the
   other roles, whose output goes to scratch).
3. **Revert only what that agent changed outside its scope:** `git -C <repo> checkout -- <path>` for a tracked
   file, delete a file it created. Never touch a path that was already in the baseline: that is someone's own work.
   Record any breach in provenance.
4. **Lint:** `<skill>/scripts/lint-folder.sh <folder>` reports 0 errors (use `--partial` only while an author is
   mid-write).
5. **Read what changed** in the design hazards and diagrams (`git diff` for tracked files; open new files).
6. **Spot-check against code:** one state list against its status field's definition, and one transition or claim
   the pass added, using `sources.md` to find the code. If an agent doubts a fact that matters, check the code
   yourself before passing the doubt on.
7. **Stalls:** if an agent stops with no output, resume it with SendMessage (load it with ToolSearch
   `select:SendMessage` if it is deferred) and ask it to write its output file as it goes.

## Modes

**Generate:** steps 0–9 as written.

**Restructure** (a folder in an older layout): steps 0–3, then `author.md` with the restructure mode line,
`{{OLD_FILES}}` listing the old files and `{{EXTRA_SCOPE}}` allowing their removal. Then a checker (it may read the
folder's previous commit to find facts that lost their home), fixes, and at least one test round, because the
information moves.

**Refresh** (code has moved under a current folder):
1. Snapshot at the new refs.
2. For each repo, list the changed files since the refs in `provenance.md` (`git diff --name-only <old>..<new>`).
3. Use `sources.md` to find what those files back: claims, states, transitions, actions, diagrams.
4. If nothing the folder relies on changed, record the new refs in provenance and stop.
5. Otherwise send `author.md` with the refresh mode line and `{{CHANGED}}`. The author updates
   `02-lifecycles.md`, `01-actions.md`, the steps, the register, the terminology file and the core wherever the
   diff touches them.
6. One checker pass, focused on what changed. One test round.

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
- **No abbreviations** beyond never-expand names (CSP, TAS, IVR…) and canonical terms (ISP renewal, NAS ID, UPI
  ID…). Ask the owner whenever terminology sources disagree or a meaning is unclear.
- **Code is the source.** Snapshots of deployed branches only. Never use specs or docs as facts, and never stash,
  reset or check out a developer's tree.

## Lessons
From netbox-recovery, 2026-10-01 to 07.
- One author plus independent checking beats many small agents: a 353-agent run cost ten times more and drifted.
  A separate evidence base caused 47% of defects; the author reads code directly.
- Every failing test lead has been a missing interface or a missing fact in what an actor sees: a missed screen, a
  second approval tool, a sheet's amount. The author lists every interface before writing the actions file.
- State lists written from memory drift from code: the folder's first state lists missed values the code has
  (PROOF_SUBMITTED, PENDING_CSP_RECEIPT, WIOM_INVENTORY) and drew reasons and a computed status as states. States
  are now copied from the field's definition and lint-checked.
- Word budgets forced good facts out; the inclusion test and one home per fact work better. Intent labels,
  exceptions, cost and observables added bulk without helping a design.
- Solvers read too much when nothing routes them; the router and the question-to-source map cut the load.
- A problem that states its own cause tests nothing; problem authors describe only what people see.
- If every detail counts, testing never converges. Test design-level facts and leave detail to the code.
