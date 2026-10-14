# Workflow context folder: format

**Contents:** [Purpose](#purpose) · [The questions](#the-questions) · [What goes in](#what-goes-in) ·
[Layout](#layout) · [Two views](#two-views) · [00-core.md](#00-coremd) · [01-actions.md](#01-actionsmd) ·
[02-lifecycles.md](#02-lifecyclesmd) · [Workflow steps](#workflow-steps) · [Diagrams](#diagrams) ·
[Terminology file](#terminology-file) · [_maintainer](#_maintainer) · [Checklist](#checklist)

Read `WRITING-RULES.md` before you write a word. It sets the plain-writing, abbreviation and state rules, the
reference formats, folder terms, labels, switch states and set phrasings every folder uses.

## Purpose

A workflow context folder tells an AI agent how one workflow works today: who acts, on which interface, what each
actor sees, which records change state, and what rules and money drive the outcome. The agent uses it to choose the
**conceptual design** of a solution; the implementation stage reads the code for everything else.

The agent gets these from elsewhere, and the folder doesn't repeat them: the global and solution context
(`context/00-*`, `01-*`), the OS rules in `context/02-os-context/`, other workflows' folders, the interdependence
context (not built yet), data through a data connector, and code at the next stage.

**Load path for a problem:** the guide → `00-core.md` → the router names an actor section, a lifecycle and 2–3
workflow steps → those parts → only the global files the guide maps to the agent's other questions. The folder's
terminology file only when a word is unclear.

## The questions

The folder must let the agent answer four questions for any problem in the workflow: **Q1** where does it live,
**Q2** why does it happen, **Q4** what else moves if I change it, **Q10** is this the right place to intervene.
Their full wording, with the other six questions and where each is answered, has one home:
`context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`. Each section below is tagged with the questions it
serves.

## What goes in

**Inclusion test:** a fact goes in only if it changes the agent's conceptual design. If the implementation stage
can read it from code, leave it there.

**One home per fact:** each fact lives in exactly one file. The core routes and summarises; it never repeats
detail. Actions, lifecycles and steps link to each other instead of copying.

| Put in the folder | Its home | Leave out |
|---|---|---|
| Actors, their interfaces, what they gain or lose | Core §2 | Layouts, navigation, wording (except **(1)** a message that says what the system did or will do) |
| What each actor can do on each interface, when, what it triggers, what they see next | `01-actions.md` | Push mechanics, links, routing |
| Each stored status field: its states, transitions, triggers, conditions and knock-on moves | `02-lifecycles.md` | Field and table names other than the states themselves |
| Systems and what passes between them | Core §3 diagram | API and event names |
| Workflow steps and **business branches** | Core §4 diagram; steps | Exceptions, abuse, half-done states; failure handling (except **(2)** what each actor is told on failure, and who holds the case after); races (except **(3)** one that drops or corrupts a record) |
| Rules, timers, money with its source; levers | Steps | How a rule is coded; effort, cost |
| Design hazards (trust or permission gaps, money paid wrongly or twice, corrupted records) | Steps | All other defects (`_maintainer/issues-register.md`; a main file may cite one by id with its severity) |
| Unknowns that change a design | Core §9; steps | Production values, frequencies; **production configuration** (**(4)**, below) |

**(4) Production configuration is out of scope** (owner, 2026-10-14). What an environment sets (environment values,
production profile files, the live value of a remote flag, whether a scheduler or timer runs in production, network
and gateway access policy) is an implementation detail and is not reliably apparent from source. Don't state it as a fact, don't raise an issue on
it and don't list it as an unknown. Describe what the code does and its `code default` (`WRITING-RULES.md`,
"Labels", defines which value that is). A code defect whose effect depends on a configured value (a unit-less
number read as milliseconds, say) is stated as the code's behaviour, without asserting the production value.

**Main path.** Where a remote flag or an experiment picks which path a case takes, the main path is the one the
`code default` picks. The other paths are business branches of the same decision point. If that looks wrong for
the business, list it as a question for the owner; don't decide it from what production might set.

This table is the one home of the inclusion test and its three exceptions **(1)–(3)**, of rule **(4)** and of the
main-path rule; other files point here. The exceptions look like detail but change designs.

**Sources:** code and config at pinned commits, from snapshots of deployed branches. Never specs, operating specs, product requirement
documents or docs in repos. If code doesn't settle a fact, write `UNKNOWN`. **Never invent a state:** a state is a value the
code stores in a status field (`WRITING-RULES.md`, "States").

## Layout

```
context/04-workflow-context/<slug>/
  00-core.md             always read: actors, systems map, journey, problem router, entity index
  01-actions.md          front-end view: per actor, what they do on which interface and what it triggers
  02-lifecycles.md       back-end view: per entity, each stored status field's states and transitions
  <SLUG>-TERMINOLOGY.md  this workflow's own words and identifiers (TERMINOLOGY-TEMPLATE.md)
  steps/NN-<step>.md     read per problem; 5–9 workflow steps, each joining actions to transitions in time
  _maintainer/           never read by the solving agent; never published
    issues-register.md   every known defect with severity (Critical/High/Medium/Low), for implementation
    builder-notes.md     detail that changes no design, for implementation
    sources.md           each claim, state, transition and diagram message → repo/path:line
    interfaces/          the closed interface inventory: one file per interface, a pointer row per screen
    notes/               helpers' pointer notes, if the author used helpers
    provenance.md        refs read, runs, test record (orchestrator only)
```

`_maintainer/` holds only the entries above; the lint reports anything else there as `LAYOUT:`. Old evidence
bases, run notes and archives go to git history or the run folder, not here.

No word budgets. The lint reports sizes for review, and fails on a sentence repeated across files.

Workflow steps follow the journey a case takes, not code modules. Name each the way an actor would.

## Two views

The folder describes the workflow twice, from two sides, joined by fixed references:
- **Front end, `01-actions.md`:** what each actor does on each interface. Each action names the states in which it
  is offered and the transitions it triggers.
- **Back end, `02-lifecycles.md`:** what each record goes through. Each transition names its trigger (an action, a
  timer or another system) and what else it moves.
- **Steps** join the two in time: a step's sequence diagram shows the actions and transitions in order.

References use the fixed forms in `WRITING-RULES.md` ("States"): `Lifecycle: STATE`, `Lifecycle: FROM → TO`,
`Lifecycle: (new) → TO` and `Interface: action`. An **interface** is an app, screen, tool, chat or call an actor
uses.

## 00-core.md

Header: title, `Status: DRAFT`, `As of: YYYY-MM-DD`, "Read with `../USING-WORKFLOW-CONTEXT.md`". Nine numbered
sections, in this order:

1. **Purpose and outcomes:** what the workflow is for; what working and failing look like for each actor. *(Q2)*
2. **Actors:** `Actor | Interfaces | What they gain or lose`, each actor linking to its section in
   `01-actions.md`. *(Q1, Q2)*
3. **Systems and interfaces:** a mermaid diagram of actors, apps and backend systems and what passes between them.
   No table: lifecycles say what each system owns, and actions and transitions say what passes. *(Q1, Q4)*
4. **Journey:** a mermaid flowchart of the workflow steps with every business branch (where a case can leave the
   main path, and where it rejoins or ends). No table: steps hold their own entry, exit and decision points.
   *(Q1, Q10)*
5. **Problem router:** `If the problem is about… | Actor section | Lifecycle | Read steps`. 10–20 rows, written as
   the symptoms people report, naming 2–3 steps each. Include a row per actor for "what can I see of my own past
   work" and a row per main record for "where is its history"; a problem with no row makes a solver read every
   step. *(Q1)*
6. **Entities and their states:** an index: `Entity | Status fields (owning system) | Steps`, linking to
   `02-lifecycles.md`. No states or meanings here. *(Q1, Q4)*
7. **What drives behaviour:** the 8–12 rules, timers, money flows and information gaps that explain most of what
   happens, each linking to its home. Like step §6, it holds design hazards: an issue id here is a Critical one
   (`WRITING-RULES.md`, "Severity"). *(Q2)*
8. **Hand-offs with other workflows:** `Direction (in / out / shared) | Other workflow (inventory slug) | What
   crosses | Record and owner | Step`. Say when the other workflow has no folder yet. This table's shape is fixed:
   the interdependence context will join folders on it. *(Q4)*
9. **Unknowns, and where reality may differ:** `Unknown | What it would change | Who or what settles it`, including
   systems that run side by side (not production configuration, rule (4)). *(Q2)*

## 01-actions.md

Header as the core. One `## <Actor>` section per actor, in core §2's order. Each section has:
1. A line naming the actor's interfaces (apps, Wiom Hub, a call, a counter).
2. A mermaid `flowchart LR` of the actor's path: one node per action, labelled `Interface: action`, with decision
   diamonds and end nodes.
3. A table, one row per action:

   `Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step`

   - **Offered when:** the states in which the interface offers it (`Lifecycle: STATE`), or "always".
   - **Triggers:** the transitions it causes (`Lifecycle: FROM → TO`), or "no state change" and what it does
     instead (a call, a message).
   - **What the actor sees next / where that differs:** information flow at the moments that matter, including
     what they are never told, and every message that says what the system did or will do, with whether it does.
     *(Q1, Q2)*

   Every row of the interface inventory (`_maintainer/interfaces/`) ends as one of these action rows or as "not
   design-level: <reason>"; the lint checks it.

## 02-lifecycles.md

Header as the core. One `## <Entity>` section per business entity (Netbox, pickup task, connection…). Within it,
one `### <Lifecycle> · <owning system>` per stored status field that this workflow moves, or whose value a step
depends on. The lifecycle name is the one references use (`Netbox custody`, `Pickup task`, `Photo check`).

The entity's **main** lifecycle has, in order:
1. **States table:** `State | Meaning | End state? | Steps`. List **every value the code defines** for the field;
   mark values this workflow never reaches "reached in other workflows". The Meaning column glosses a code word
   that misleads.
2. A mermaid `stateDiagram-v2` of the transitions this workflow makes or reacts to.
3. **Transitions table:** `From → To | Trigger | System | Condition | Also moves | Step`.
   - **Trigger:** an action (`Interface: action`), a timer, or another system's event.
   - **Condition:** what must hold, including reasons and flags (these are not states).
   - **Also moves:** other transitions it causes (`Lifecycle: FROM → TO`) and money it writes.
   - A transition no code ever makes: say so in Condition ("nothing calls it").

A **secondary** lifecycle (another system's copy of the same entity, or a second status field on the record) has
the states table, the transitions table, and one line, **"Stays in step by:"**, naming the event that updates it and
whether it can disagree with the main one. A diagram is optional.

A record with **no stored status field** has no lifecycle. It appears only in "Also moves" (for example "Compensation
OS writes a ₹50 payout entry").

End the file with **Measures and clocks**: counts or values computed from states (say what they count) and the
timers that move states, each with its source. *(Q1, Q2, Q4)*

## Workflow steps

`steps/NN-<step>.md`. Header: title and step number. Seven headings, in this order, named exactly so:

1. `## 1. Boundary`: entry and exit states (`Lifecycle: STATE`); what feeds the step; which system owns the truth
   here. *(Q1)*
2. `## 2. Flow`: a mermaid **sequence diagram** (see [Diagrams](#diagrams)), then the normal path as numbered
   actions (each naming who acts), then each **business branch**: what triggers it and where it leads. Use the
   reference forms; don't restate a transition's condition (it lives in `02-lifecycles.md`) or an action's
   information flow (it lives in `01-actions.md`). *(Q1, Q2)*
3. `## 3. Rules, timers and money`. *(Q2, Q4)*
4. `## 4. Levers`: `Setting or rule | Value and source | Who can change it | Effect`. *(Q10)*
5. `## 5. Upstream, downstream and interfaces`: what feeds this step, why it exists, what depends on it, which
   other systems or workflows it touches, and precedents elsewhere. *(Q4, Q10)*
6. `## 6. Design hazards`: one line each: what is broken, and what a design must not rely on, extend or expose
   (`ISS-<PFX>-NN`, the id in the issues register, or another folder's Critical id where its defect bites here).
   Only Critical issues: trust or permission gaps, money paid wrongly or twice, and corrupted records. Write "none"
   if none. Other issues may be cited elsewhere, with their severity (`WRITING-RULES.md`, "Severity"). *(Q2, Q4)*
7. `## 7. Unknowns`: what code doesn't settle here that would change a design. *(Q2)*

## Diagrams

All diagrams are mermaid, and every message, state and branch in them is a claim checked against code.
- **Core §3, systems and interfaces:** `flowchart LR`. Actors on the left, apps, then backend systems; one node per
  system; edges labelled with what passes ("deactivation request", "recovery confirmed", "₹50 payout").
- **Core §4, journey:** `flowchart TD`. One node per workflow step, plus the branch points and outcomes, so a reader
  sees every way a case leaves, rejoins or ends. Nodes are steps and outcomes, never invented states.
- **Actions, per actor:** `flowchart LR` of the actor's actions.
- **Lifecycles, per main lifecycle:** `stateDiagram-v2`. Node names are the exact state values; edge labels are
  the trigger.
- **Step §2, sequence:** `sequenceDiagram`. Participants are actors, apps and backend systems. Show the normal path
  and each business branch (`alt` / `opt` blocks), with `Note over` lines for state changes and what an actor sees
  at key moments. Keep each to about 25 messages; split by branch if it grows past that.

## Terminology file

`<SLUG>-TERMINOLOGY.md`, from `TERMINOLOGY-TEMPLATE.md`. Every word the folder uses that the global terminology
files and `WRITING-RULES.md` don't define is here, once, with its code identifier. States are not here: they live
in `02-lifecycles.md`, under their exact code values. Its Identifier column is the only place in the main files
where a service or repository name may appear.

## _maintainer

- **`issues-register.md`:** every known defect, one entry each, starting with this heading (the lint reads it):

  `### ISS-<PFX>-NN · <title> · <Severity> · <status> · step <NN-slug>`

  Then Symptom / Cause / Effect / Risk. **Severity** is Critical, High, Medium or Low (`WRITING-RULES.md`,
  "Severity"). **Status** is exactly one of:
  - `confirmed`: both sides read in code (sender and receiver, writer and reader);
  - `suspected`: one side read, or reasoned;
  - `needs data`: only a count or frequency settles its reach. Never a production setting (rule (4));
  - `withdrawn`: the heading keeps its id, severity and step, and ends with the status and its reason:
    `### ISS-NBREC-01 · <title> · High · step 02-pickup-assignment · withdrawn (owner 2026-10-14: <reason>)`. No
    main file cites a withdrawn issue.

  Detail such as "carried from an earlier run" or "re-checked" goes in the body, not the status. Ids are kept for
  life. **`<PFX>`** is the workflow's acronym in the System Terminology file (NBREC), or else a short word in
  capitals that names it (RESTORE, INSTALL). It must differ from every other folder's prefix. Critical entries are
  the source of the steps' design hazards.
- **`builder-notes.md`:** detail that changes no design, for implementation.
- **`sources.md`:** each claim, state value, transition and diagram message → `repo/path:line`, grouped by file.
  Each lifecycle names the status field's definition. Each trigger and guard names its live sender or caller and
  its reader. Each "always", "never" or "only" claim about a handler has its handler × state table.
- **`interfaces/<interface>.md`:** the closed interface inventory, one file per interface, written by interface
  readers as pointer rows (columns: `prompts/interface-reader.md`). The author fills **Ends as** with `action: <Interface: action>` (exactly as in `01-actions.md`) or `not
  design-level: <reason>`.
- **`notes/<flow>.md`:** a helper's pointer notes, if the author used helpers: `path:line` per fact, no
  conclusions.
- **`provenance.md`:** only the orchestrator writes it. One section per run: date and mode; the skill's commit sha;
  the inventory slugs the folder covers; the snapshot path (`~/Claude/.workflow-context-runs/<date>/src/`) and the
  code refs read (repo, branch, sha, and why that branch where the owner chose it); a line `Terminology: v0.N`, the
  global terminology version the folder was checked against; the agents and their passes; the checker's and each
  test round's lead counts and result; the orchestrator's spot-checks; proposed terms and questions for the owner;
  tokens used.

## Checklist

Run `scripts/lint-folder.sh <folder>`. It must report 0 errors; its header lists every error tag (`ABBREV:`,
`PRODCONFIG:`, `DUPLICATE:` and the rest). Once at the end, run it with `--review --since <base>` and fix the review
lines in text you wrote. Then by hand:
- [ ] Every state is a value the code stores; every value of each field is listed; no reason, flag or derived
      condition is drawn as a state.
- [ ] Every action names when it is offered and what it triggers; every transition names its trigger.
- [ ] Every interface inventory row is ended (the lint checks); every message that says what the system did is
      checked against the server.
- [ ] Every trigger and guard has a live sender and a reader; every "always", "never", "only" and "no screen" claim
      holds in every state, or is scoped.
- [ ] Each step has a sequence diagram; the core has the systems map and the journey with every branch.
- [ ] The router covers the symptoms people report, every actor section, every lifecycle and every step file.
- [ ] Every design hazard is Critical in the register; any other issue a main file cites carries its severity, and
      none is withdrawn.
- [ ] Every value has its source and its unit as the binding code reads it.
- [ ] No fact has two homes.
