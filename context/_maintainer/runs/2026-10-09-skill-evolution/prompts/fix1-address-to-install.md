# Fresh fix author prompt: address-to-install (2026-10-10)


You are the AUTHOR of one workflow context folder. I (the orchestrator) will later send leads from an independent
checker and from test graders. You may be resumed to fix them, or a fresh author may take over from your files, so
keep the files complete: everything you know that matters belongs in the folder or `_maintainer/`.

## The folder
`/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/address-to-install` (the `address-to-install` workflow: from the connection request (the booking sent to CSP OS after the customer's address), through allocation to a CSP, the install date, Technician assignment and the on-site install (customer security deposit, install Handshake), to the install completing (the install payout triggered) or failing).
The folder exists and is current; you are fixing leads on it. (It was split from booking-to-install on 2026-10-10 by another author; read the old folder only to compare.)


The folder describes how this workflow works today, at design level, for an AI agent that has a problem
statement and must choose the conceptual design of a solution. The folder must let that agent answer four
questions (Q1, Q2, Q4, Q10 in the format file); the implementation stage reads the code for everything else.

All paths below are absolute.

## Rules: read these first
- Format, layout, the four questions, what goes in, diagrams: `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TEMPLATE.md`
- Plain writing (short words, active voice, name who acts), **no abbreviations**, folder terms, labels,
  severity, switch states, set phrasings: `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/WRITING-RULES.md`
- This workflow's own words: `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/address-to-install/ADDRESS-TO-INSTALL-TERMINOLOGY.md`, built from
  `/Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/TERMINOLOGY-TEMPLATE.md`. Every identifier appears there once; the core and steps use plain names.
- If two terminology sources disagree, or an expansion or meaning is unclear, don't pick: list it in your reply
  as a question for the owner and write a plain description meanwhile. Don't stop to wait for an answer.
- Business terms win on every word: `/Users/dmw/Claude/wiom-builder-documents/context/00-global-context/Wiom-Operational-Terminology.md`
- Facts come from CODE AND CONFIG only, in read-only snapshots of the deployed branches under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`
  (csp-os-yaml@15ca74fcf, booking-service-java@0d7b57e63, CustomerApp-KOTLIN@57883948b, wiom-csp-app@7c2a78e3f, customer-java@609ac097e, payments-service@6fdd43387, polygon@fafe8370f, partner-slot@c525cef31, customer-profile-service@a4643b840, customer-offer-service@e8a302731, ivr-service@22187a196, message-orchestrator-service@630c1cad1, msg-intent-classifier@bb3ae6247, router-outage-detection@e3c124982, tickets-service-net@abd00372c, Technician-App@da3d45530, wiom-hub@3b7a4ec84, csp-attention-framework-service@f6a317ffa, inventory-service@bc0b020c9, genie-serviceability@577eac05f, installation@ddc5a2170, data-usage-aggregator@cab4a51cb). Never use specs, operating specs, product requirement documents or docs in repos as facts. No intent labels.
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
  production split is an unknown.
- **Open the code yourself; helpers write pointers.** Read state machines, enums and the central services whole,
  yourself (every state list built that way held). If you use helpers: at most two at a time, sliced by an
  end-to-end flow (not by repo), each writing `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/address-to-install/_maintainer/notes/<flow>.md` with `path:line` for every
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
  `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/address-to-install/_maintainer/interfaces/*.md`: every screen, sheet, dialog, Wiom Hub page and presenter that holds this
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
Seeds and the candidate list behind the staging inventory: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/interfaces/candidates-booking-to-install.md`.

Read first, as leads (not facts; re-derive from code):
- the diagnosis of what went wrong last time in this workflow:
  `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/diagnosis/booking-to-install.md` (its lead table and section 8), and `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/diagnosis/DIAGNOSIS.md`;
- the old scouting notes `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/scout-booking-to-install.md` or `scout-recharge-to-isp-renewal.md`, whichever is
  yours (conclusions in them are unverified).

Sibling folders (read-only; don't edit): `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/`, `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/service-task-to-resolution/` and the other
folders in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/`. Where your workflow moves a record a sibling already has a lifecycle for (Connection, Netbox
custody, Customer access, Customer status, Customer security deposit order, Plan), use **the same lifecycle name and
state list**, and show the transitions your workflow makes or reacts to. Your core §8 names the new folders
`booking-fee-to-address` and `address-to-install` (not `booking-to-install`).

**Owner rulings that bind this folder.**
- Terms (2026-10-08): the CSP's earning for an ISP renewal is the **ISP renewal payout**; free days of internet at
  install are **extra internet days** (never for service-failure compensation, which is **entitlement extension**);
  the install happy code check is the **Handshake** (customer to Technician); who works a service task moved to the
  PLATFORM executor is UNKNOWN. A customer **recharge** and a CSP's **ISP renewal** are different events: never
  "renewal" alone, never "ISP recharge" or "CSP recharge" in prose. CSPs have connections, never customers.
- Code (2026-10-08): the CSP app is read at `development` (production builds from `master`; say so where it matters).
- Scope (2026-10-09):
  - booking-to-install is split at the moment the booking is sent to CSP OS to spawn a connection, after the
    customer's address input: **booking-fee-to-address** (booking fee paid → address → connection request) and
    **address-to-install** (connection request → install completing or failing).
  - **booking-fee-to-address owns the booking fee and its refund on any cancellation**, before or after the
    connection request (a cancellation in address-to-install hands the refund off to it). address-to-install owns
    the customer security deposit refund when an install fails.
  - **The install payout:** booking ends when the install completes and the payout is triggered; its verification
    and release are earnings' work (no folder). recharge-to-isp-renewal owns only the ISP renewal proof review.
  - **After install:** split by subject: internet problems → service-task-to-resolution; plan and recharge
    questions → recharge-to-isp-renewal.
  - **Refunds by what is refunded:** plan refunds and refund disputes belong to recharge-to-isp-renewal. Each folder
    describes Wiom Hub's Refund Requests queue for its own refunds.
  - **Wiom Hub teams:** the **Wiom Ops team** reviews ISP renewal proofs; the **Wiom CX team** handles refunds.
  - **Zero-deposit booking groups other than J2:** the whole booking payment is the booking fee; the first plan is
    separate.

Status: `DRAFT`, As of: 2026-10-09. Never run a git command that changes anything (no add, commit, checkout, stash);
the orchestrator commits. Inventory profiles (leads only): `/Users/dmw/Claude/wiom-builder-documents/Wiom Design Builder V.0/skills/wiom-design-ux/workflow-inventory-profiles.json`.

**Reply briefly (under 400 words):** files written; lifecycles (name, owner, states, transitions count); actor
sections with action counts; inventory rows ended as actions vs not design-level; Critical issues by id with one line
each; doubts resolved and those left UNKNOWN; helper spawns refused or failed; questions for the owner; the final lint
line. Everything else goes in the files.

Write one file at a time and save it before moving on, so nothing is lost if your context fills: the issues
register, then `02-lifecycles.md`, then the terminology file (identifiers may appear only there), then
`01-actions.md` (built from the interface inventory's rows), then the inventory's **Ends as** column, then the
workflow steps (each with its sequence diagram), then the core (with its systems map,
journey and router). While files are still missing, run `bash /Users/dmw/Claude/wiom-builder-documents/skills/product/workflow-context/scripts/lint-folder.sh --partial /Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/address-to-install`;
at the end run it without `--partial` and fix until it reports 0 errors. Review its `PASSIVE:`,
`LONGWORD:` and `ABSOLUTE:` lines in the text you wrote.

## Write scope
You may create or edit ONLY these, inside `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/address-to-install`: `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`ADDRESS-TO-INSTALL-TERMINOLOGY.md`, `steps/*.md`,
`_maintainer/issues-register.md`, `_maintainer/builder-notes.md`, `_maintainer/sources.md`, the **Ends as** column and
added rows in `_maintainer/interfaces/*.md`, and `_maintainer/notes/*.md`, and reading /Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-to-install (you don't edit or delete it). Do not create or edit any
other file anywhere: not the skill, not any PLAN or SPEC file, not `context-index.md`, not
`_maintainer/provenance.md`. Plans, logs and records belong to me. If something outside your scope needs
changing, say so in your reply.

Leave no helper agents running when you reply.

## Reply with
What you wrote or changed (brief, per file), the final lint line, the doubts you resolved and those
left UNKNOWN, every helper spawn that was refused or failed, and every code defect you found that changes a design.
Say "I read the code for X" only where you did.

## Run notes (2026-10-09)
- The staging inventory (`context/02-workflow-context/booking-to-install/_maintainer/interfaces/`, 8 files, about 100
  rows) was written by readers in mixed layouts. When you copy a row into your folder, rewrite it in the layout of
  `skills/product/workflow-context/prompts/interface-reader.md` ("Row layout": a `### Interface: …` section, one
  `- **Column:** …` line per column, ending `- **Ends as:**`), and fill **Ends as**. Every staging row must land in
  exactly one of the two new folders; say in your reply which staging rows you took.
- Each staging file ends with "Not read" items. Open those that fall on your side and add rows for them; the
  readers' replies flagged: `RolloutCoverageAssistSheet.kt`, `DeclineConfirmedScreen` (not located), the address voice
  note composable, the customer app's chat copy (message templates in message-orchestrator-service), and IVR call
  scripts.
- Readers' findings to re-derive (leads, not facts): a pre-paid bypass in the Technician app wizard (S8 → S14 when
  the install task is INSTALLATION_IN_PROGRESS_POST_FEE and the fee is paid); the ISP renewal audio plays twice
  (S11 overlay and S15); NetBoxDeclineAssistSheet has no caller; the CSP app's booking overflow menu is gated on
  `isCustomerScheduled && isRolloutDeclineCohort`; `cost_breakdown_flow` remote config (default J5N) decides the
  booking arm.


# Fix pass


Pass 1 (after the split): an independent checker's leads on the folder. 

Same rules and write scope as in `author.md` (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`ADDRESS-TO-INSTALL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`, `_maintainer/builder-notes.md`,
`_maintainer/sources.md`, the **Ends as** column and added rows in `_maintainer/interfaces/*.md`, and
`_maintainer/notes/*.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/address-to-install`, and reading the old folder booking-to-install (never editing it); nothing else anywhere). A lead about the inventory (a
missing interface, a row wrongly ended) is fixed there and in `01-actions.md`. Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead:
1. **State the claim** the folder makes that the lead disputes.
2. **Re-derive it from code yourself.** A lead is a lead, never a fact, whoever wrote it. Read the cited code and
   the code around it, and **both sides of any boundary** the claim crosses: the sender and the receiver, and the
   receiver's handling in every state of the record it receives. Graders and checkers have been wrong when they
   read one side.
3. **Fix every sentence carrying the claim:** grep the whole folder (core, actions, lifecycles, steps, terminology,
   diagrams) for it, and fix each, in the fact's one home with links elsewhere. An absolute ("only", "no screen",
   "never") is rewritten scoped, with the evidence the wiring and state-space rules ask for, not patched with the
   one exception the lead named; one such sentence came back in three rounds.
4. Put a defect in the register. Reject a lead the code doesn't support, and say why. Never cut a design fact.

Run the lint until it reports 0 errors. If a helper spawn is refused or fails, say so; don't cover its slice with
a quick pass.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/leads/address-to-install-checker.md`.
Summary of the critical and major leads:
- Major 1 (orchestrator confirmed the booking-service side: `BookingService.java:2528` and `CreateSignalService.java:199` set the install marker to BOOKING_CREATE_SIGNAL with no check of its current value; `ConnectionDeactivatedService.java:118-121` reads the marker): the lead claims the marker can go back from VERIFY_HAPPY_CODE after the Handshake, so a late signal plus the day-7 request expiry would cancel and fully refund a working customer. Re-derive both sides; the sender of the Netbox-side signal may be outside the snapshot (say so, and what would make it Critical).
- Major 2: the lead claims the notification service forwards eight more install events to CleverTap (cancels to the owner and Admins, slot selected, customer slot confirmed, a 9 AM install-day reminder per CSP and named Technician, "task assigned" shown by the Technician app as a full-screen push, the install payout credit), so "nothing tells the CSP" is false at the event level; whether CleverTap sends each is campaign config (UNKNOWN). Re-derive and fix every sentence carrying the claim.
- Major 3: the owner rulings on refunds aren't applied: name the Wiom CX team for refunds; describe Wiom Hub's Refund Requests queue for this folder's refunds (deposit, install-day payment) or say it doesn't hold them; Booking Detail labels Booking payment status "Booking Fee Refund Status" though the deposit refund writes it.
- Nine minor leads in the file, including interfaces missing from the inventory (add rows and end them).

Reply with: per lead, fixed / rejected (with reason) / partly, and the files and line ranges you read for it (both
sides where it crosses a boundary); the other places you fixed the same claim; the final lint line.
