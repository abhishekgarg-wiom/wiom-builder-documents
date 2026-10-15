# Fix pass 6 prompt: service-task-to-resolution (fresh author, 2026-10-14)


You are the AUTHOR of one workflow context folder. I (the orchestrator) will later send leads from an independent
checker and from test graders. You may be resumed to fix them, or a fresh author may take over from your files, so
keep the files complete: everything you know that matters belongs in the folder or `_maintainer/`.

## The folder
`/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution` (the `service-task-to-resolution` workflow: a customer's internet problem raised through the customer app chat, an IVR call or the Wiom CX team, turned into a service task for the CSP, worked by the CSP or a Technician (including escalation, platform takeover and a Netbox swap), and resolved).
The folder exists and is current; you are fixing leads on it.


The folder describes how this workflow works today, at design level, for an AI agent that has a problem
statement and must choose the conceptual design of a solution. The folder must let that agent answer four
questions (Q1, Q2, Q4, Q10 in the format file); the implementation stage reads the code for everything else.

All paths below are absolute.

## Read first: these bind you
- `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/TEMPLATE.md`: the format, the layout, what goes in (the inclusion test and its three exceptions,
  **rule (4)**: production configuration is out of scope, and the **main-path** rule), the two views, diagrams, and
  the issues register's heading and status words.
- `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/WRITING-RULES.md`: plain writing, abbreviations, states and the reference forms, folder terms, labels
  (what `code default` means), severity and how a main file cites an issue, switch states, set phrasings, and the
  writing rules (6 strong claims, 7 values and units, 12 wiring). This prompt doesn't repeat them.
- `/Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/TERMINOLOGY-TEMPLATE.md`: the format of `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution/SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md` and owner-ruled
  words. Words shared with other folders: WRITING-RULES.md, "Which file wins". Every identifier appears in that file once; the core and steps use plain
  names.
- `/Users/dmw/Claude/wiom-builder-documents-revise/context/00-global-context/Wiom-Operational-Terminology.md` wins on every business word;
  `/Users/dmw/Claude/wiom-builder-documents-revise/context/00-global-context/Wiom-System-Terminology.md` decides system names.
- `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/RULINGS.md`: the owner's rulings that are not terms. They bind every folder.

If two terminology sources disagree, or an expansion or meaning is unclear, don't pick: list it in your reply as a
question for the owner and write a plain description meanwhile. Don't stop to wait for an answer.

## Your method
- **Facts come from code and config only,** in read-only snapshots of the deployed branches under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`
  (csp-os-yaml@15ca74fcf, booking-service-java@0d7b57e63, CustomerApp-KOTLIN@57883948b, wiom-csp-app@7c2a78e3f, customer-java@609ac097e, payments-service@6fdd43387, polygon@fafe8370f, partner-slot@c525cef31, customer-profile-service@a4643b840, customer-offer-service@e8a302731, ivr-service@22187a196, message-orchestrator-service@630c1cad1, msg-intent-classifier@bb3ae6247, router-outage-detection@e3c124982, tickets-service-net@abd00372c, Technician-App@da3d45530, wiom-hub@3b7a4ec84, csp-attention-framework-service@f6a317ffa, inventory-service@bc0b020c9, genie-serviceability@577eac05f, installation@ddc5a2170, data-usage-aggregator@cab4a51cb). Never use specs, operating specs, product requirement documents or docs in repos as facts.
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
- **The main path** (TEMPLATE.md, "Main path", its one home): where an experiment or remote flag picks the path,
  read the assignment code and its `code default`, and apply that rule. If the result looks wrong for the business,
  ask in your reply.
- **Open the code yourself; helpers write pointers.** Read state machines, enums and the central services whole,
  yourself. If you use helpers: at most two at a time, sliced by an end-to-end flow (not by repo), each writing
  `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution/_maintainer/notes/<flow>.md` with `path:line` for every fact and no conclusions beyond the lines; they
  launch no helpers. Don't paste their replies into your work: read their notes file and open the lines behind any
  claim you write. **If a helper spawn is refused or fails, stop that slice:** say so in your reply and either read
  the slice fully yourself or ask me to relaunch it. Never cover a slice with a few greps.
- **Resolve your doubts in code before you reply.** For each fact you are least sure of, open the code that
  settles it and fix the folder, or leave it UNKNOWN naming the file to read.
- **The interface inventory is closed.** Interface readers have written pointer rows in
  `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution/_maintainer/interfaces/*.md`: every screen, sheet, dialog, Wiom Hub page and presenter that holds this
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
See `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/RUN.md` "Log" and `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/RULINGS.md`.

Write one file at a time and save it before moving on, so nothing is lost if your context fills: the issues
register, then `02-lifecycles.md`, then the terminology file (identifiers may appear only there), then
`01-actions.md` (built from the interface inventory's rows), then the inventory's **Ends as** column, then the
workflow steps (each with its sequence diagram), then the core (with its systems map,
journey and router). While files are still missing, run `bash /Users/dmw/Claude/wiom-builder-documents-revise/skills/product/workflow-context/scripts/lint-folder.sh --partial /Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution`;
at the end run it without `--partial` and fix until it reports 0 errors. Then run the lint with
`--review --since 85aa7611ed6488e078a22003fd57c439e6d97b45` once at the end and fix review lines in text you wrote.

## Write scope
You may create or edit ONLY these, inside `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution`: `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md`, `steps/*.md`,
`_maintainer/issues-register.md`, `_maintainer/builder-notes.md`, `_maintainer/sources.md`, the **Ends as** column and
added rows in `_maintainer/interfaces/*.md`, and `_maintainer/notes/*.md`. Do not create or edit any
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


---

# Fix pass


Pass 6: the round 4 grader leads on the folder. 

Same rules, "Read first" files and write scope as in `author.md`, for `/Users/dmw/Claude/wiom-builder-documents-revise/context/04-workflow-context/service-task-to-resolution`. A lead about
the inventory (a missing interface, a row wrongly ended) is fixed there and in `01-actions.md`. Code comes only from
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead:
1. **State the claim** the folder makes that the lead disputes.
2. **Re-derive it from code yourself.** A lead is a lead, never a fact, whoever wrote it. Read the cited code and
   the code around it, and **both sides of any boundary** the claim crosses: the sender and the receiver, and the
   receiver's handling in every state of the record it receives. Graders and checkers have been wrong when they
   read one side.
3. **Fix every sentence carrying the claim:** grep the whole folder (core, actions, lifecycles, steps, terminology,
   diagrams) for it, and fix each, in the fact's one home with links elsewhere. An absolute ("only", "no screen",
   "never") is rewritten scoped, with the evidence the wiring and state-space rules ask for, not patched with the
   one exception the lead named, or it comes back.
4. Put a defect in the register, with a severity and a status (`TEMPLATE.md`, "_maintainer"). Reject a lead the
   code doesn't support, and say why. Never cut a design fact. A lead about production configuration (what an
   environment sets, whether a timer runs in production) is out of scope (`TEMPLATE.md` rule (4)): reject it.

Run the lint until it reports 0 errors. Then run it with `--review --since 85aa7611ed6488e078a22003fd57c439e6d97b45` once at the end and fix review
lines in text you wrote. If a helper spawn is refused or fails, say so; don't cover its slice with a quick pass.

Full leads: `/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/rounds/service-task-to-resolution/r4-grade.md`.
Summary of the critical and major leads:
- No critical or major lead (round 4 passed). 5 minor leads in the grade file:
  - P1-L1: the core (§2 CSP owner row, §7 item 8, §8 carry-fee row) says the Hub swap's carry fee and recall always follow; only a new Netbox that is IDLE and was installed before (or CUSTODIED while the custodied switch is on, off by code default) is charged. Step 6 §3 already has the condition.
  - P1-L2: the Hub route refuses a new Netbox that is in transit; only the "in use" checks are commented out.
  - P2-L1: the IVR service routes "high pain" callers to a separate queue (5 calls a day, 5 distinct days in 7, or an open record older than a set time), counts per phone number, reads the outage flag; the folder calls IVR routing UNKNOWN.
  - P2-L2: Support Resolution OS stores a reopen count per lineage and a submission count per task; the legacy record has its own reopen count; step 7 §5 calls the customer backend's count the only one.
  - P3-L1: an app swap's commit writes no audit row and no custody-state event for either Netbox and gives the removed one no retrieval reason, so the CSP's Netbox history never shows a swap.
- Also: netbox-recovery is now the home of the terms "free allowance" and "custodied carry-fee switch"; make this folder's rows (terminology lines ~59-60) say "see `netbox-recovery` terminology" (WRITING-RULES "Which file wins").

Reply with: per lead, fixed / rejected (with reason) / partly, and the files and line ranges you read for it (both
sides where it crosses a boundary); the other places you fixed the same claim; the final lint line; and any
question for the owner in the form `author.md` gives (say what the actor sees).
