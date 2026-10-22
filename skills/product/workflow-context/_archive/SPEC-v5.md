# workflow-context skill: specification

Status: **APPROVED** (owner, 2026-10-06; v5) · Amended after owner review: a terminology file per folder and no
abbreviations (2026-10-06); a front-end and a back-end view, with states as exact code values (2026-10-07). Earlier specs and plans are in `_archive/` as history; nothing here depends on them.

**Contents:** 1 Purpose · 2 The questions · 3 What goes in · 4 Folder layout · 5 Words and writing ·
6 How we build a folder · 7 Safeguards · 8 How we test a folder · 9 Refresh · 10 Interfaces · 11 Out of scope

## 1. Purpose

A workflow context folder tells an AI agent how one workflow works today: who acts, through which apps and
systems, what each actor sees and when, and what rules and money drive the outcome. The agent has a problem
statement and uses the folder to choose the **conceptual design** of a solution. The implementation stage reads
the code for everything else. So the folder holds only what shapes a design, once.

The agent gets these from elsewhere, and the folder doesn't repeat them: the global and solution context
(`context/00-*`, `01-*`), other workflows' folders, the interdependence context (not built yet;
`context/03-interdependence-context/README.md`), data through a data connector, and code at the next stage.

## 2. The questions

**The folder must answer four questions** for any problem in the workflow: Q1 where does it live, Q2 why does it
happen, Q4 what else moves if I change it, Q10 is this the right place to intervene. Every section serves at least
one, and every test scores only these. The solving agent also works through six more (Q3, Q5–Q9) from other
sources. The full wording of all ten, and where each is answered, has one home:
`context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`. The numbers keep their original order so earlier work
stays comparable.

## 3. What goes in

**Inclusion test:** a fact goes in only if it changes the agent's conceptual design. If the implementation stage
can read it from code, leave it there.

**One home per fact:** each fact lives in exactly one file. The core routes and summarises; it never repeats
detail. Actions, lifecycles and steps link to each other instead of copying.

**Two views, joined.** The folder describes the workflow from the front end (`01-actions.md`: which actor does what
on which interface, when it is offered, what it triggers, what they see) and from the back end
(`02-lifecycles.md`: each entity's stored status fields, their states and transitions, with triggers, conditions
and knock-on moves). Fixed references join them (`Lifecycle: FROM → TO`, `Interface: action`). Each workflow step's
sequence diagram shows both in time. **States are the exact values the code stores**, never invented.

| The folder holds | Left to the code and the implementation stage |
|---|---|
| **Actors:** who they are, which interfaces they use; per actor, each action, when it is offered and what it triggers | Screen layouts, copy, navigation |
| **Lifecycles:** each stored status field this workflow moves or depends on, with every state value, transition, trigger, condition and knock-on move | Field and table names other than the state values |
| **Systems and interfaces:** each app and backend system, the records it owns, and what passes between them (business events and calls) | API names, payloads, field and event names |
| Workflow steps and decision points, including **business branches** (for example: the customer recharges and the pickup is called off) | Exceptions, abuse, half-done states, clashing records, failure handling, races, recovery |
| **Information flow** (in `01-actions.md`): what each actor sees or hears, when, and where that differs from what the system knows | Push mechanics, links, routing |
| Rules, timers, who may act; money: who pays whom, when, how much (with its source) | Ledger schemas, how a rule is coded |
| **Design hazards:** trust or permission gaps, money paid wrongly or twice, corrupted records, one line each | All other defects (`_maintainer/issues-register.md`) |
| Levers: settings and rules a solution could change | Effort, cost and reuse estimates |
| Interfaces to other workflows (names only) | How other workflows work inside |
| Unknowns that change a design | Production values and frequencies (data) |

Removed from the folder: intent labels, "outside the normal case", "work and cost today", observables, and
per-step issue lists.

## 4. Folder layout

```
context/04-workflow-context/
  USING-WORKFLOW-CONTEXT.md       how the agent uses any folder; the questions and where to answer each
  <slug>/
    00-core.md                    always read · actors, systems map, journey, problem router, entity index
    01-actions.md                 front-end view · per actor: actions, when offered, what they trigger, what they see
    02-lifecycles.md              back-end view · per entity: status fields, states, transitions
    <SLUG>-TERMINOLOGY.md         read when a word is unclear · this workflow's own words and identifiers
    steps/NN-<step>.md            read per problem · one per workflow step, each with a sequence diagram
    _maintainer/                  never read by the solving agent; never published
      issues-register.md          every known defect, with severity, for the implementation stage
      builder-notes.md            detail that changes no design, for the implementation stage
      sources.md                  each claim → its place in code
      provenance.md               refs read, runs, test record (orchestrator only)
```

**Load path for a problem:** the guide → `00-core.md` → the router names an actor section, a lifecycle and 2–3
workflow steps → those parts → only the global files the guide maps to the agent's other questions. The folder's terminology file only when a word is
unclear.

**Size:** no hard budgets. The lint reports file size as a review note and flags any sentence repeated across
files. A large file prompts the question "is this all design-level, and does each fact have one home?"

Section lists: `TEMPLATE.md`. Terminology file: `TERMINOLOGY-TEMPLATE.md`.

## 5. Words and writing

`WRITING-RULES.md` sets the rules every folder shares: plain writing (short words, active voice, name who acts),
**no abbreviations** (only never-expand names such as CSP and TAS, and canonical terms that contain one, such as
ISP renewal), folder terms, labels, switch states and set phrasings. Each folder's `<SLUG>-TERMINOLOGY.md` holds
that workflow's own words, each with its code identifier given once. The global terminology files win on every
business and platform word. Where files disagree, or a meaning is unclear, the author asks the owner.
`scripts/lint-folder.sh` enforces the mechanical rules and flags the rest for review.

## 6. How we build a folder

The orchestrator (the session running the skill) runs five roles through the **Agent tool**, from the templates
in `prompts/`:
- **author** (Opus, one agent kept across passes);
- **checker** (Opus, fresh);
- per test round: **problem author** (Sonnet), **solver** (Opus) and **grader** (Opus).

Three modes: **generate** (a new folder), **restructure** (an existing folder in an older layout) and **refresh**
(code has moved). The procedure for each is in `SKILL.md`.

**Sequence:**
1. Snapshot the code.
2. Author writes.
3. Lint.
4. Checker (claims, states, transitions, actions, and every diagram against code).
5. Author fixes.
6. Lint.
7. Test rounds, each followed by author fixes and a lint, until a pass or a stop.
8. The orchestrator records the run.

## 7. Safeguards

- **Leads, not fixes:** checkers and graders write no replacement text; the author reads the code and writes its own
  correction everywhere the fact appears.
- **Diagrams are claims:** every message and state in a diagram is checked against code like a sentence.
- **Write scope in every prompt:** the author writes only the folder's files and its `_maintainer/` working files
  (not `provenance.md`); other roles write only their output file. No role edits the skill, a plan, a spec, the
  index or the run log.
- **The orchestrator checks after every agent:** nothing outside the agent's write scope changed, against a
  baseline taken before it ran, and the lint reports 0 errors. It reverts only what that agent changed outside its
  scope, never a person's own work.
- **Read-only code:** snapshots of deployed branches only.
- **Only the orchestrator writes plans, provenance and the run log, never in the owner's name.**

## 8. How we test a folder

Each round has three problems, in the voice of whoever would raise them, rotating across customer, CSP owner or
Admin, Technician, Wiom Ops, money, reliability, and problems that cross into other workflows. Problems describe
what the person sees, never how the system works inside. The solver answers all ten questions; the grader judges
only what the **folder** contributed to Q1, Q2, Q4 and Q10. Lead severities and the pass and stop rules have one
home: `RUBRIC.md`.

## 9. Refresh

When code moves, only the parts it touches are redone: the procedure is in `SKILL.md` ("Refresh").

## 10. Hand-offs to other workflows

The core's hand-offs table (§8) names every crossing to another workflow in one fixed shape (`TEMPLATE.md`), so an
interdependence context can later be built by joining folders.

## 11. Out of scope

- Implementation detail, exceptions and failure handling, effort and cost.
- How other workflows work inside.
- Production values and frequencies.
- Changes to the global terms, which the owner rules on.
