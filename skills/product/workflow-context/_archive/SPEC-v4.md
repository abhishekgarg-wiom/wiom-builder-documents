# workflow-context skill: specification v4

Status: **SUPERSEDED by `SPEC-v5.md` on 2026-10-06** (kept as history). Was approved 2026-10-03. Decisions V1–V15 are in
`PLAN-v3.md`.

**Contents:** 1 Purpose · 2 The ten questions · 3 What goes in · 4 Folder layout · 5 Words and writing ·
6 How we build a folder · 7 Safeguards · 8 How we test a folder · 9 Refresh · 10 Interfaces · 11 Out of scope

## 1. Purpose

A workflow context folder tells an AI agent how one workflow works today, why it behaves as it does, and where it
can change. The agent has a problem statement and uses the folder to choose the **conceptual design** of a
solution. The next stage, implementation planning, reads the code for the detail. So the folder must be right on
the facts that shape a design, and it may leave fine detail to the code.

The agent gets these from elsewhere, and the folder doesn't repeat them: the global and solution context
(`context/00-*`, `01-*`), other workflows' folders, the interdependence context (not built yet; see
`context/03-interdependence-context/README.md`), data through an MCP, and code at the next stage.

## 2. The ten questions

The standard. The agent must be able to answer each for any problem in the workflow. Every part of a folder
serves at least one, and every test scores against them.

| # | Question |
|---|---|
| Q1 | **Where does this problem live?** Which workflow step, actor and hand-off. |
| Q2 | **Why does it happen?** The rules, timers, incentives and data that produce the behaviour. |
| Q3 | **What can change, and what can't?** Real limits, as against behaviour that just happens to be that way. |
| Q4 | **What else moves if I change it?** Links to other records, workflows and money. |
| Q5 | **What's already broken or unknown nearby?** So the solution doesn't rest on it. |
| Q6 | **How would we know it worked?** Where the outcome shows. |
| Q7 | **Is the benefit worth the total cost?** Building it, running it, and the work it shifts onto other people, not just the visible gain. |
| Q8 | **What happens outside the normal case?** Exceptions, abuse, partial completion, clashing updates and failure recovery. Who handles the cases the solution can't resolve? |
| Q9 | **What do we know, and what are we assuming?** Observed facts, reported experience and inferred mechanisms. Which uncertain assumption could overturn the solution? |
| Q10 | **Is this the right place to intervene?** A problem may show at one hand-off but start upstream. Could removing the need for a step work better than improving it? |

## 3. What goes in

**Test for any fact:** would knowing it change the agent's conceptual design, that is, its answer to one of
the ten questions? If not, leave it to the code.

| The folder holds | The code holds (next stage) |
|---|---|
| Workflow steps, decision points, states and moves, in plain names | Class, file, API, table and field names (except each state's identifier, once) |
| **Information flow:** what each actor sees or hears, when, what they can do, and where that differs from what the system knows | Copy, layouts, navigation, links, routing, push mechanics |
| Rules, timers, checks, who may act | How the code implements a rule |
| Money: who pays whom, when, how much (with its source), reversals | Ledger schemas, event payloads |
| Intent, from code only | Commit history |
| Exceptions, abuse, half-done states, clashing records, failure, who handles what's left | Retry and transaction internals, unless they change an outcome |
| Work and cost today per actor; which system owns each truth | Effort estimates |
| Interfaces to other workflows (names only) | How other workflows work inside |
| Issues that change a design; unknowns | Bugs in copy, routing or analytics (`_maintainer/builder-notes.md`) |
| Observables, as business names | Query text |

## 4. Folder layout

A small graph: the core routes to workflow steps, and each step links to its own issues.

```
context/02-workflow-context/
  USING-WORKFLOW-CONTEXT.md       how the agent uses any folder; question → global file map
  <slug>/
    00-core.md                    always read · ≤ 2,500 words · has the problem router
    steps/NN-<step>.md            read per problem · ≤ 2,000 words each · 5–9 workflow steps
    issues/NN-<step>.md           read with its step · ≤ 2,500 words each
    observables.md                read for Q6 · ≤ 800 words
    _maintainer/                  never read by the solving agent; never published
      sources.md                  each claim → its place in code
      builder-notes.md            detail and defects that change no design, for the next stage
      provenance.md               refs read, runs, test record, proposed terms
```

**Load path for a problem:** the guide → `00-core.md` → the router picks 2–3 workflow steps → those steps →
their issues files → `observables.md` for Q6 → only the global files the guide maps to each question.
Typical load: about 20–30k words, against 45–70k before the reduction.

The exact section lists are in `TEMPLATE.md`.

## 5. Words and writing

`VOCABULARY.md` sets the terms, labels, severity scale, switch states, set phrasings and plain-writing rules
(short words, active voice, name who acts). The business terminology file wins on every word. `scripts/
lint-folder.sh` enforces the mechanical rules and flags the rest for review.

## 6. How we build a folder

One orchestrator (the session running the skill) and four roles, through the **Agent tool**, not the Workflow
tool. The Agent tool passes only the prompt the orchestrator writes; the Workflow tool relays the user's message
to every subagent, which twice pulled agents out of their task. Prompt templates for each role are in
`prompts/`.

| Role | Model | Count | Does |
|---|---|---|---|
| **Author** | Opus | 1, kept across passes (SendMessage) | Reads the code and writes the whole folder, step by step, saving each file as it goes. Later fixes every lead, working each out again from code. One author means one voice, one set of terms, no hand-off loss. Split by step groups only when a workflow is too large for one context. |
| **Checker** | Opus | 1 fresh agent per check | Reads the folder and the code. Returns leads only: wrong claims, gaps against the ten headings, core/step/issue contradictions, severity. Writes nothing. |
| **Problem author** | Sonnet | 1 per test round | Writes three problem statements. Never sees the folder. |
| **Solver** | Opus | 1 per test round | Answers all three problems from the folder and the global context only. No code, no data. |
| **Grader** | Opus | 1 per test round | Scores the folder on the ten questions, checks the solver's facts against code, and returns leads only. |

**Sequence:**
1. Snapshot the code.
2. Author writes.
3. Lint.
4. Checker.
5. Author fixes.
6. Lint.
7. Test rounds, each followed by author fixes and a lint, until a pass or a stop.
8. The orchestrator records the run.

**Cost:** about 8–12 agent launches and 4–6M tokens for a new folder. The v3 pipeline used 353 agents and
39M tokens.

## 7. Safeguards

- **Leads, not fixes.** Checkers and graders name the file, section, what the folder says or lacks, what the
  code shows and where. They write no replacement text. The author reads the code itself and writes its own
  correction, everywhere the fact appears.
- **Nobody cuts a design fact to save space.** The author moves decision-free detail to builder notes to make
  room. A fact comes out only when code shows it is wrong.
- **Write scope in every prompt.** The author may write only the folder's agent-facing files plus
  `_maintainer/sources.md` and `_maintainer/builder-notes.md`. The other roles write only their own output
  file in the scratchpad. No role edits the skill, a plan, a spec, the index, `provenance.md` or the run log.
- **The orchestrator checks after every agent:** `git status` shows only allowed paths changed, and the lint is
  clean. It reverts anything else and records it.
- **Read-only code.** Snapshots of deployed branches only. Nobody checks out, stashes or resets a developer's
  working tree.
- **Only the orchestrator writes the plan, provenance and run log, and never in the owner's name.**

## 8. How we test a folder

Each round has three problems, in the voice of whoever would raise them. The mix rotates across rounds over
customer, CSP owner or Admin, Technician, Wiom Ops, money, reliability, and a problem that crosses into another
workflow. The grader scores each of the ten questions 0–3 (diagnostic) and runs two checks (accuracy, room to
redesign). It reports each fault as a lead with a severity:

| Severity | Meaning |
|---|---|
| critical | The folder misled the design on a fact that matters (wrong, or a missing hazard) |
| major | A fact that changes the design was missing or wrong |
| minor | Detail that changes no design, or a slip the design survives |

**Pass:** **no critical leads and at most one major lead across the three problems**, and `lint-folder.sh`
reports 0 errors. Fix every lead after the round either way.

**Stop:** after a pass; after 4 rounds; or after two rounds with no fall in major leads. Never claim a pass the
last round didn't show.

## 9. Refresh

1. Snapshot.
2. Diff each repo since the refs in `provenance.md`.
3. Use `sources.md` to find the workflow steps the changed code affects.
4. The author updates those steps, their issues and the core.
5. One checker pass.
6. One test round.

## 10. Interfaces

Each folder shows its edges in one table in the core, so an interdependence context can later be built by
joining folders: `Direction (in / out / shared) | Other workflow (inventory slug) | What crosses | Record and
owner | Workflow step`.

## 11. Out of scope

- Implementation detail, effort estimates, code design.
- How other workflows work inside.
- Production values and frequencies, which come from data.
- Changes to the global terms; the folder proposes them and the owner rules.
