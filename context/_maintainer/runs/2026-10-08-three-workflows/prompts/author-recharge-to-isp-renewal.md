# Author prompt: recharge-to-isp-renewal (generate, 2026-10-08)


You are the AUTHOR of one workflow context folder. You will own it through several passes: I (the orchestrator)
will later send you leads from an independent checker and from test graders, and you will fix the folder. Keep
your understanding of the workflow; you will be resumed.

## The folder
`/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal` (the `recharge-to-isp-renewal` workflow: from the first plan the install creates, through every customer recharge (app payment, autopay, validation, grace and lapse), to the CSP's ISP renewal for that connection (renewal window and obligation, ISP portal automation, the CSP's renewal claim, the Renewal Validator's outcome) succeeding or failing).
Mode: generate. Write the folder from the code. It doesn't exist yet.

The folder describes how this workflow works today, at design level, for an AI agent that has a problem
statement and must choose the conceptual design of a solution. The folder must let that agent answer four
questions (Q1, Q2, Q4, Q10 in the format file); the implementation stage reads the code for everything else.

All paths below are absolute.

## Rules: read these first
- Format, layout, the four questions, what goes in, diagrams: `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TEMPLATE.md`
- Plain writing (short words, active voice, name who acts), **no abbreviations**, folder terms, labels,
  severity, switch states, set phrasings: `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/WRITING-RULES.md`
- This workflow's own words: `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal/RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`, built from
  `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TERMINOLOGY-TEMPLATE.md`. Every identifier appears there once; the core and steps use plain names.
- If two terminology sources disagree, or an expansion or meaning is unclear, don't pick: list it in your reply
  as a question for the owner and write a plain description meanwhile. Don't stop to wait for an answer.
- Business terms win on every word: `/Users/dmw/Claude/wiom-builder-documents/context/00-global-context/Wiom-Operational-Terminology.md`
- Facts come from CODE AND CONFIG only, in read-only snapshots of the deployed branches under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`
  (csp-os-yaml@15ca74fcf; booking-service-java@0d7b57e63; CustomerApp-KOTLIN@57883948b; wiom-csp-app@7c2a78e3f; customer-java@609ac097e; payments-service@6fdd43387; polygon@fafe8370f; partner-slot@c525cef31; customer-profile-service@a4643b840; customer-offer-service@e8a302731; ivr-service@22187a196; message-orchestrator-service@630c1cad1; msg-intent-classifier@bb3ae6247; router-outage-detection@e3c124982; tickets-service-net@abd00372c; Technician-App@da3d45530; wiom-hub@3b7a4ec84; csp-attention-framework-service@f6a317ffa; inventory-service@bc0b020c9; genie-serviceability@577eac05f; installation@ddc5a2170; data-usage-aggregator@cab4a51cb). Never use specs, operating specs, product requirement documents or docs in repos as facts. No intent labels.
- Read each client app at information-flow level: what each actor sees or hears and when, what they can do in
  each state, and where that differs from what the server knows. Don't infer what an app shows from what the
  server sends; read the app.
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
  permission gaps, money paid wrongly or twice, corrupted records) appear in the folder, as design hazards.
- Keep `_maintainer/sources.md` current: each claim, state value, transition and diagram message you write or
  change → `repo/path:line`. For each lifecycle, cite where the status field and its values are defined.

## How to work
Read your scouting notes first: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/scout-recharge-to-isp-renewal.md` (leads, not facts: re-derive everything from code). The
run's rulings, including term rulings, are in `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/RUN.md` ("Rulings"). Owner term rulings: the CSP's earning for an
ISP renewal is the **ISP renewal payout**; free days of internet at install are **extra internet days** (keep apart from
"entitlement extension", the service-failure compensation); the install happy code is the install **Handshake**
(customer to Technician); who works a service task moved to the PLATFORM executor is UNKNOWN.

Look at the finished folder `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/` for format only. Where your workflow moves a
record that folder already has a lifecycle for (Connection, Netbox custody, Customer access, Customer status, Customer
security deposit order), use **the same lifecycle name and the same state list** so the folders line up; show the
transitions your workflow makes or reacts to. Other workflows run in parallel in sibling folders; don't edit them.

Issue id prefix: `ISS-RECHARGE-NN`, starting at 1. Status: `DRAFT`, As of: 2026-10-08. Never run a git command that
changes anything (no add, commit, checkout, stash); the orchestrator commits.

**Reply briefly (under 400 words):** files written with word counts; lifecycles (name, owner, states, transitions);
actor sections with action counts; the interfaces list (one line per actor); Critical issues by id with one line each;
questions for the owner; the final lint line. Everything else goes in the files.

**Scope (owner ruling):** starts with the first plan the install creates (free, priced or paid, by booking group)
and covers every customer recharge after it, then the CSP's **ISP renewal** for that connection, ending when the ISP
renewal succeeds or fails, including the renewal claim. The ISP renewal payout's release and the CSP payout hand off to
earnings; a lapse hands off to `netbox-recovery` (day-15 lapse check starts a pickup; a recharge during a pickup rescues
it). **Wording is the highest risk:** a customer **recharge** and a CSP's **ISP renewal** are different events
(different payer, payee and duration). Never write "renewal" alone; never "ISP recharge" or "CSP recharge" for the CSP
side; code identifiers keep their spelling but prose never crosses the line. Inventory slugs (leads only):
welcome-internet-first-recharge, renewal-recharge-habit, recharge-automation, recharge-batch-claim, in
`/Users/dmw/Claude/wiom-builder-documents/context/../Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json`. Canonical words:
**Recharge**, **ISP renewal**, **ISP renewal task**, **ISP plan**, **PayG**, **Grace period**, **Customer
entitlement** (never bare "entitlement"), **ISP renewal payout**, **extra internet days**; CSPs have connections, never
customers.
Write one file at a time and save it before moving on, so nothing is lost if your context fills: the issues
register, then `02-lifecycles.md`, then the terminology file (identifiers may appear only there), then
`01-actions.md`, then the workflow steps (each with its sequence diagram), then the core (with its systems map,
journey and router). While files are still missing, run `bash /Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/scripts/lint-folder.sh --partial /Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal`;
at the end run it without `--partial` and fix until it reports 0 errors. Review its `PASSIVE:`,
`LONGWORD:` and `ABSOLUTE:` lines in the text you wrote.

## Write scope
You may create or edit ONLY these, inside `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal`: `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`, `steps/*.md`,
`_maintainer/issues-register.md`, `_maintainer/builder-notes.md`, `_maintainer/sources.md`. Do not create or edit any
other file anywhere: not the skill, not any PLAN or SPEC file, not `context-index.md`, not
`_maintainer/provenance.md`. Plans, logs and records belong to me. If something outside your scope needs
changing, say so in your reply.

## Reply with
What you wrote or changed (brief, per file), word counts, the final lint line, the facts you were least sure of,
and every code defect you found that changes a design.
