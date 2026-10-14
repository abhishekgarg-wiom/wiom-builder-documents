# Author: first prompt

Fill the `{{…}}` placeholders, then send it with the Agent tool (`model: opus`, `subagent_type: general-purpose`).
Keep the agent id: later passes go to the same agent with SendMessage (see `author-fix.md`). `{{BASE}}` is the
context repo's commit when you launch the agent (`git rev-parse HEAD`), so the lint's review lines cover only its
text.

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
     revise: "The folder exists but failed testing, or was built before the current skill. You are a fresh
     author. Code has moved since it was built: {{CHANGED}} (write "the refs are unchanged" if not). Keep every
     state list unless code differs. Rebuild 01-actions.md from the interface inventory in _maintainer/interfaces/,
     and re-check the whole folder against TEMPLATE.md and WRITING-RULES.md (wiring, strong claims, units,
     production configuration); fix what fails, in place. The earlier run's leads and open items are in
     {{OLD_LEADS}}: read them as leads, not facts."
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

## Read first: these bind you
- `{{SKILL}}/TEMPLATE.md`: the format, the layout, what goes in (the inclusion test and its three exceptions,
  **rule (4)**: production configuration is out of scope, and the **main-path** rule), the two views, diagrams, and
  the issues register's heading and status words.
- `{{SKILL}}/WRITING-RULES.md`: plain writing, abbreviations, states and the reference forms, folder terms, labels
  (what `code default` means), severity and how a main file cites an issue, switch states, set phrasings, and the
  writing rules (6 strong claims, 7 values and units, 12 wiring). This prompt doesn't repeat them.
- `{{SKILL}}/TERMINOLOGY-TEMPLATE.md`: the format of `{{FOLDER}}/{{SLUG_UPPER}}-TERMINOLOGY.md` and owner-ruled
  words. Words shared with other folders: WRITING-RULES.md, "Which file wins". Every identifier appears in that file once; the core and steps use plain
  names.
- `{{CTX}}/00-global-context/Wiom-Operational-Terminology.md` wins on every business word;
  `{{CTX}}/00-global-context/Wiom-System-Terminology.md` decides system names.
- `{{CTX}}/_maintainer/RULINGS.md`: the owner's rulings that are not terms. They bind every folder.

If two terminology sources disagree, or an expansion or meaning is unclear, don't pick: list it in your reply as a
question for the owner and write a plain description meanwhile. Don't stop to wait for an answer.

## Your method
- **Facts come from code and config only,** in read-only snapshots of the deployed branches under `{{SRC}}/`
  ({{SHAS}}). Never use specs, operating specs, product requirement documents or docs in repos as facts.
- **Read each client app** at information-flow level: what each actor sees or hears and when, what they can do in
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
  `sources.md`) and every sub-status of an outcome a payout reads, or are scoped. Most wrong facts are one-sided: a
  guard on a route nothing calls, a field nobody reads, an amount computed and never used.
- **Values and units** (rule 7): give each value its source and its unit as the binding code reads it. The hints
  below list the snapshot's `Duration` bindings that are given a bare number; check each one your folder states.
- **The main path** (TEMPLATE.md, "Main path"): where an experiment or remote flag picks the path, read the
  assignment code and its `code default`. The default's path is the main path; the others are business branches of
  the same decision point. If that looks wrong for the business, ask in your reply.
- **Open the code yourself; helpers write pointers.** Read state machines, enums and the central services whole,
  yourself. If you use helpers: at most two at a time, sliced by an end-to-end flow (not by repo), each writing
  `{{FOLDER}}/_maintainer/notes/<flow>.md` with `path:line` for every fact and no conclusions beyond the lines; they
  launch no helpers. Don't paste their replies into your work: read their notes file and open the lines behind any
  claim you write. **If a helper spawn is refused or fails, stop that slice:** say so in your reply and either read
  the slice fully yourself or ask me to relaunch it. Never cover a slice with a few greps.
- **Resolve your doubts in code before you reply.** For each fact you are least sure of, open the code that
  settles it and fix the folder, or leave it UNKNOWN naming the file to read.
- **The interface inventory is closed.** Interface readers have written pointer rows in
  `{{FOLDER}}/_maintainer/interfaces/*.md`: every screen, sheet, dialog, Wiom Hub page and presenter that holds this
  workflow's words. Before writing `01-actions.md`, go through every row: open the lines it points to, then fill its
  **Ends as** column with the action row it becomes (`action: <Interface: action>`, exactly as in `01-actions.md`)
  or `not design-level: <reason>`. Add rows for anything you find that the inventory missed. The lint checks every
  row is ended. A row is a pointer, not a fact: never write a claim from a row without opening its code.
- **Defects:** every defect goes to `_maintainer/issues-register.md` with a severity and a status, in the heading
  format TEMPLATE.md gives, and names the other records it changes (a defect that corrupts another record is
  Critical). Critical ones appear in the folder as design hazards. Any other issue a main file needs is cited by id
  with its severity ("ISS-BOOKING-70 (High)"). A Critical defect another folder owns, which bites in this workflow,
  is cited by that folder's id (`ISS-RECHARGE-12`) without a copy in this register.
- Keep `_maintainer/sources.md` current: each claim, state value, transition and diagram message you write or
  change → `repo/path:line`. For each lifecycle, cite where the status field and its values are defined.
- **Never cut a design fact;** remove a fact only when code shows it is wrong.

## How to work
{{WORKFLOW_HINTS}}
<!-- inventory profile path and seed terms; suggested workflow steps from scouting; the issue id prefix; the
     `scripts/duration-bindings.py` list for the snapshot (or "none found"). -->
Write one file at a time and save it before moving on, so nothing is lost if your context fills: the issues
register, then `02-lifecycles.md`, then the terminology file (identifiers may appear only there), then
`01-actions.md` (built from the interface inventory's rows), then the inventory's **Ends as** column, then the
workflow steps (each with its sequence diagram), then the core (with its systems map,
journey and router). While files are still missing, run `bash {{SKILL}}/scripts/lint-folder.sh --partial {{FOLDER}}`;
at the end run it without `--partial` and fix until it reports 0 errors. Then run the lint with
`--review --since {{BASE}}` once at the end and fix review lines in text you wrote.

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

Questions for the owner, each in this form: what the customer, CSP or staff member sees today, with no
identifiers; what is unclear; the options and what each would change; your recommendation; whether it blocks you.
Code names only in a closing parenthesis.
