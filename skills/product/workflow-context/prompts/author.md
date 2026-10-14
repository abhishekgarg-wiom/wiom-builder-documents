# Author: first prompt

Fill the `{{…}}` placeholders, then send it with the Agent tool (`model: opus`, `subagent_type: general-purpose`).
Keep the agent id: later passes go to the same agent with SendMessage (see `author-fix.md`).

---

You are the AUTHOR of one workflow context folder. I (the orchestrator) will later send leads from an independent
checker and from test graders. You may be resumed to fix them, or a fresh author may take over from your files, so
keep the files complete: everything you know that matters belongs in the folder or `_maintainer/`.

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
     steps, the register, the terminology file and the core. Change nothing the diff doesn't touch."
     fix (a fresh author for a fix pass, followed by author-fix.md): "The folder exists and is current; you are
     fixing leads on it."
     revise: "The folder exists but failed testing, and the skill has changed. You are a fresh author. Keep every
     state list unless code differs. Rebuild 01-actions.md from the interface inventory in _maintainer/interfaces/,
     and re-check the whole folder against the wiring and state-space rules below; fix what fails, in place.
     The earlier run's leads are in {{OLD_LEADS}}: read them as leads, not facts."
     split (one author per new folder; {{FOLDER}} is this author's NEW folder): "The old folder {{OLD_FOLDER}} is
     being split into {{NEW_FOLDERS}} at {{SPLIT_POINT}}. Another author writes the other folder at the same time.
     Write {{FOLDER}} from the old folder and the code: the facts that happen on your side of the split, re-checked as
     in revise. Copy the staging inventory rows ({{OLD_FOLDER}}/_maintainer/interfaces/) your folder owns into
     {{FOLDER}}/_maintainer/interfaces/ and end them. A defect goes to the folder where its cause lives; cite the
     other folder's id where it bites here. Issue ids: {{ID_RULE}}." Set {{EXTRA_SCOPE}} to ", and reading
     {{OLD_FOLDER}}" (you don't edit or delete it). -->

The folder describes how this workflow works today, at design level, for an AI agent that has a problem
statement and must choose the conceptual design of a solution. The folder must let that agent answer four
questions (Q1, Q2, Q4, Q10 in the format file); the implementation stage reads the code for everything else.

All paths below are absolute.

## Rules: read these first
- Format, layout, the four questions, what goes in, diagrams: `{{SKILL}}/TEMPLATE.md`
- Plain writing (short words, active voice, name who acts), **abbreviations only where a terminology file defines them**, folder terms, labels,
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
- **Check every promise an app makes.** For each action row: every button's handler, whether a dialog can be
  dismissed, which success and status screens still exist, when a screen stops polling, defaults and pre-selections,
  date or amount ranges, and where a colour or badge comes from (app, gateway or server). Check every message that
  states what the system did or will do against what the server does. A promise the server doesn't keep is a fact
  for `01-actions.md`, and a defect.
- **Wiring and strong claims** (WRITING-RULES.md rules 12 and 6, their one home): every trigger, guard, transition
  and field names its live sender and its reader; follow a computed value to where it is written. "Always",
  "never", "only" and "no screen" hold in every state of the receiving record (handler × state table in
  `sources.md`) and every sub-status of an outcome a payout reads, or are scoped. Most wrong facts on 2026-10-08 were
  one-sided: a guard on a route nothing calls, a field nobody reads, an amount computed and never used.
- **Follow what new cases do today.** Where an A/B experiment or remote config picks the path, the main path is the
  one new cases are assigned now (read the assignment code and its defaults); older paths are marked branches; the
  production split, like all production configuration, is out of scope (`TEMPLATE.md` rule (4)): describe what
  the code does and its defaults, never what an environment sets.
- **Open the code yourself; helpers write pointers.** Read state machines, enums and the central services whole,
  yourself (every state list built that way held). If you use helpers: at most two at a time, sliced by an
  end-to-end flow (not by repo), each writing `{{FOLDER}}/_maintainer/notes/<flow>.md` with `path:line` for every
  fact and no conclusions beyond the lines; they launch no helpers. Don't paste their replies into your work: read
  their notes file and open the lines behind any claim you write. **If a helper spawn is refused or fails, stop that
  slice:** say so in your reply and either read the slice fully yourself or ask me to relaunch it. A refused helper
  covered by a few greps cost one folder all four of its critical leads.
- **Resolve your doubts in code before you reply.** For each fact you are least sure of, open the code that
  settles it and fix the folder, or leave it UNKNOWN naming the file to read. An author's unresolved doubts
  predicted half of a checker's major leads.
- **Inclusion test** (TEMPLATE.md, "What goes in", is its one home): a fact goes in only if it changes the
  conceptual design; detail you find goes to `_maintainer/builder-notes.md`. Mind its three exceptions, which look
  like detail but stay in: messages that say what the system did, what each actor is told on failure and who holds
  the case, and races that drop or corrupt a record. A failure screen's message parked in builder notes was a
  test's critical lead.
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
- **The interface inventory is closed.** Interface readers have written pointer rows in
  `{{FOLDER}}/_maintainer/interfaces/*.md`: every screen, sheet, dialog, Wiom Hub page and presenter that holds this
  workflow's words. Before writing `01-actions.md`, go through every row: open the lines it points to, then fill its
  **Ends as** column with the action row it becomes (`action: <Interface: action>`, exactly as in `01-actions.md`)
  or `not design-level: <reason>`. Add rows for anything you find that the inventory missed. The lint checks every
  row is ended. A row is a pointer, not a fact: never write a claim from a row without opening its code.
- **Diagrams are claims:** every message, state and branch must match the code.
- **Defects:** every defect goes to `_maintainer/issues-register.md` with a severity, and names the other records it
  changes (a defect that corrupts another record is Critical). Only Critical ones (trust or
  permission gaps, money paid wrongly or twice, corrupted records) appear in the folder, as design hazards. A
  Critical defect another folder owns, which bites in this workflow, is cited by that folder's id
  (`ISS-RECHARGE-12`) without a copy in this register.
- Keep `_maintainer/sources.md` current: each claim, state value, transition and diagram message you write or
  change → `repo/path:line`. For each lifecycle, cite where the status field and its values are defined.

## How to work
{{WORKFLOW_HINTS}}
<!-- generate: inventory profile path and seed terms; suggested workflow steps from scouting. -->
Write one file at a time and save it before moving on, so nothing is lost if your context fills: the issues
register, then `02-lifecycles.md`, then the terminology file (identifiers may appear only there), then
`01-actions.md` (built from the interface inventory's rows), then the inventory's **Ends as** column, then the
workflow steps (each with its sequence diagram), then the core (with its systems map,
journey and router). While files are still missing, run `bash {{SKILL}}/scripts/lint-folder.sh --partial {{FOLDER}}`;
at the end run it without `--partial` and fix until it reports 0 errors. Review its `PASSIVE:`,
`LONGWORD:` and `ABSOLUTE:` lines in the text you wrote.

## Write scope
You may create or edit ONLY these, inside `{{FOLDER}}`: `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`{{SLUG_UPPER}}-TERMINOLOGY.md`, `steps/*.md`,
`_maintainer/issues-register.md`, `_maintainer/builder-notes.md`, `_maintainer/sources.md`, the **Ends as** column and
added rows in `_maintainer/interfaces/*.md`, and `_maintainer/notes/*.md`{{EXTRA_SCOPE}}. Do not create or edit any
other file anywhere: not the skill, not any PLAN or SPEC file, not `context-index.md`, not
`_maintainer/provenance.md`. Plans, logs and records belong to me. If something outside your scope needs
changing, say so in your reply.

Leave no helper agents running when you reply.

## Reply with
What you wrote or changed (brief, per file), the final lint line, the doubts you resolved and those
left UNKNOWN, every helper spawn that was refused or failed, and every code defect you found that changes a design.
Say "I read the code for X" only where you did.
