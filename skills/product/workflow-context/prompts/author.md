# Author: first prompt

Fill the `{{…}}` placeholders, then send it with the Agent tool (`model: opus`, `subagent_type: general-purpose`).
Keep the agent id: later passes go to the same agent with SendMessage (see `author-fix.md`).

---

You are the AUTHOR of one workflow context folder. You will own it through several passes: I (the orchestrator)
will later send you leads from an independent checker and from test graders, and you will fix the folder. Keep
your understanding of the workflow; you will be resumed.

## The folder
`{{FOLDER}}` (the `{{SLUG}}` workflow: {{ONE_LINE_DESCRIPTION}}).
{{MODE_LINE}}
<!-- generate: "Write the folder from the code. It doesn't exist yet."
     restructure: "The folder exists in an older layout; restructure it to the current format, keeping every
     fact that is still right. The older files are: {{OLD_FILES}}. You may delete them (git rm) once their facts
     have a new home." Set {{EXTRA_SCOPE}} to ", and deleting the older files listed above".
     refresh: "The folder is current as of the refs in its provenance. Code has moved since: {{CHANGED}}
     (repo, old sha → new sha, changed files). sources.md maps claims to code; update every claim, state,
     transition, action and diagram those changes touch, in 02-lifecycles.md and 01-actions.md as well as the
     steps, the register, the terminology file and the core. Change nothing the diff doesn't touch." -->

The folder describes how this workflow works today, at design level, for an AI agent that has a problem
statement and must choose the conceptual design of a solution. The folder must let that agent answer four
questions (Q1, Q2, Q4, Q10 in the format file); the implementation stage reads the code for everything else.

All paths below are absolute.

## Rules: read these first
- Format, layout, the four questions, what goes in, diagrams: `{{SKILL}}/TEMPLATE.md`
- Plain writing (short words, active voice, name who acts), **no abbreviations**, folder terms, labels,
  severity, switch states, set phrasings: `{{SKILL}}/WRITING-RULES.md`
- This workflow's own words: `{{FOLDER}}/{{SLUG_UPPER}}-TERMINOLOGY.md`, built from
  `{{SKILL}}/TERMINOLOGY-TEMPLATE.md`. Every identifier appears there once; the core and steps use plain names.
- If two terminology sources disagree, or an expansion or meaning is unclear, don't pick: list it in your reply
  as a question for the owner and write a plain description meanwhile. Don't stop to wait for an answer.
- Business terms win on every word: `{{CTX}}/00-global-context/Wiom-Operational-Terminology.md`
- Facts come from CODE AND CONFIG only, in read-only snapshots of the deployed branches under `{{SRC}}/`
  ({{SHAS}}). Never use specs, operating specs, product requirement documents or docs in repos as facts. No intent labels.
- Read each client app at information-flow level: what each actor sees or hears and when, what they can do in
  each state, and where that differs from what the server knows. Don't infer what an app shows from what the
  server sends; read the app.
- **Check every promise an app makes.** For each action row, open the screen code: every button's handler, whether
  a dialog can be dismissed, which success and status screens still exist, when a screen stops polling. Read the
  apps' label files (strings, label JSON) and Wiom Hub's screens for each message an actor sees about this
  workflow, and check each one against what the server does ("escalated", "refund done", "renewed"). A promise the
  server doesn't keep is a fact for `01-actions.md`, and a defect. In testing, nearly every failing lead was here.
- **Follow what new cases do today.** Where an A/B experiment or remote config picks the path, the main path is the
  one new cases are assigned now (read the assignment code and its defaults); older paths are marked branches; the
  production split is an unknown.
- **Open the code yourself.** Helper agents may find files for you, but open each cited line before you write a
  claim on it. List in your reply anything you wrote without reading the code.
- **Inclusion test:** a fact goes in only if it changes the conceptual design. Exceptions, failure handling, abuse,
  half-done states, effort and cost, and field-level detail stay out (detail you find goes to
  `_maintainer/builder-notes.md`). Business branches (normal ways a case leaves the main path) stay in.
- **One home per fact:** the core routes and summarises; it never repeats a step's detail. Steps link, not copy.
- **No word budgets.** Write what a design needs, once. Never cut a design fact; remove a fact only when code shows
  it is wrong.
- **States come from code, exactly.** For each entity, find every stored status field this workflow moves or
  depends on: enums on persisted records, and text status columns (list the values the code writes into them).
  Write each state as the code's name for the value, in uppercase; WRITING-RULES.md ("States") covers mixed-case
  enums, lowercase strings, bare numbers and shared enums. List every value the field defines. Never draw a
  reason, a flag, a computed condition, a money entry or an app's own display status as a state; a record with no
  status field gets no lifecycle. Reason codes are identifiers (terminology file). Another system's copy of an
  entity is its own lifecycle; say how it stays in step and whether it can disagree.
- **Two views, joined:** `01-actions.md` (per actor: action, when offered, what it triggers, what they see) and
  `02-lifecycles.md` (per entity: states, transitions, triggers, conditions, what else moves). Use the reference
  forms in WRITING-RULES.md exactly, so every action points to real transitions and every transition to its
  trigger. Steps join the two in time and never restate a transition's condition or an action's information flow.
- **Find every interface first.** Before writing `01-actions.md`, list every screen, menu, chat flow, call and
  back-office tool (in every app, Wiom Hub, and older tools still in the menu) that shows or changes a lifecycle's
  state. Each gets an action row. Put the list in your reply, not in the folder. Missing interfaces were the
  failing leads when this format was first tested.
- **Diagrams are claims:** every message, state and branch must match the code.
- **Defects:** every defect goes to `_maintainer/issues-register.md` with a severity. Only Critical ones (trust or
  permission gaps, money paid wrongly or twice, corrupted records) appear in the folder, as design hazards. A
  Critical defect another folder owns, which bites in this workflow, is cited by that folder's id
  (`ISS-BOOKING-09`) without a copy in this register.
- Keep `_maintainer/sources.md` current: each claim, state value, transition and diagram message you write or
  change → `repo/path:line`. For each lifecycle, cite where the status field and its values are defined.

## How to work
{{WORKFLOW_HINTS}}
<!-- generate: inventory profile path and seed terms; suggested workflow steps from scouting. -->
Write one file at a time and save it before moving on, so nothing is lost if your context fills: the issues
register, then `02-lifecycles.md`, then the terminology file (identifiers may appear only there), then
`01-actions.md`, then the workflow steps (each with its sequence diagram), then the core (with its systems map,
journey and router). While files are still missing, run `bash {{SKILL}}/scripts/lint-folder.sh --partial {{FOLDER}}`;
at the end run it without `--partial` and fix until it reports 0 errors. Review its `PASSIVE:`,
`LONGWORD:` and `ABSOLUTE:` lines in the text you wrote.

## Write scope
You may create or edit ONLY these, inside `{{FOLDER}}`: `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`{{SLUG_UPPER}}-TERMINOLOGY.md`, `steps/*.md`,
`_maintainer/issues-register.md`, `_maintainer/builder-notes.md`, `_maintainer/sources.md`{{EXTRA_SCOPE}}. Do not create or edit any
other file anywhere: not the skill, not any PLAN or SPEC file, not `context-index.md`, not
`_maintainer/provenance.md`. Plans, logs and records belong to me. If something outside your scope needs
changing, say so in your reply.

Leave no helper agents running when you reply.

## Reply with
What you wrote or changed (brief, per file), word counts, the final lint line, the facts you were least sure of,
and every code defect you found that changes a design.
