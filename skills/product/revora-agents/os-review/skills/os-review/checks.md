# Stage checks

One entry per check in the ```stages block of `formats/os-review.md`. Each entry: which stages run it, what to test on each side, pass, fail, severity, and the engineering OS check it covers (OS-01 to OS-12). Which sections to read: `csp-sources.md` and `customer-sources.md` section 4.

Contents: objectives · principles · primitives · rules · capability · states · entities · source-of-truth · terms · ac-vs-os · domain · architecture-sla · Checks that run on every review

Severity always follows AGENTS.md section 8: money differs = Critical; a state, gate, cut-off, principle or rule differs = Critical if an AC, requirement or rule in the document asserts it, else High; only names or ownership differ with the same behaviour = Medium. A concept has no ACs, so at `concept` a non-money conflict is High.

Result values for `## Checks run`: `pass`, `condition`, `fail`, `cannot determine`, `not relevant: <why>` (with evidence that the case cannot happen: quote the document section), and for `architecture-sla` also `not covered by the sources`.

## objectives

- **Stages:** concept, change. **OS check:** none directly; supports OS-06. Kept from the CSP Checker (C1).
- **Test:** does each part serve, or at least not work against, the objective of every OS it touches?
  - CSP: the touched OS's Objective; then the four gate tests of the principles file, in order (the customer as volume grows, the customer across CSPs, taking part, standing). All four must pass.
  - Customer: the touched OS file's doctrine line ("B2I OS captures truth. It does not manufacture conversions."); RS-02/03: no OS is aimed at an outcome such as retention, recharge rate, save rate or NPS.
- **Pass:** every touched objective holds and, on the CSP side, all four gate tests pass.
- **Fail:** the part makes an OS chase an outcome its objective forbids, or fails a gate test. A failed gate test means redesign, not a trade-off: `CONFLICT`.
- **Severity:** High; Critical if money or an AC asserts the behaviour.

## principles

- **Stages:** concept, prd, change. **OS check:** OS-06.
- **Test:**
  - CSP: the ten constraints (CSPs never sell; never keep customers by bending; their effort is not how we grow; enough work to be worth it; no changes out of the blue; no panic; less to keep track of; never left looking small; never treated as hired hands; their experience is heard); the settled questions; banned friction (confusion, unclear rules, extra steps, feeling small or blamed); any run-time discretion or exception ("the rule is wrong" is the finding).
  - Customer: Constitution C1–C4 and principles P1–P13 in `global-rules-and-gates.md` §2; file 11's settled questions as reasoning (auto-confirm on silence, save rate, flag non-recharge, tell them they are at risk, offers to leavers, survey score as input).
- **Pass:** no principle, constraint or settled question is broken or reopened.
- **Fail:** one is broken (`CONFLICT`), or the idea reopens a settled question (`CONFLICT`, naming the question). A finding resting only on reasoning sections takes one step lower confidence.
- **Severity:** Critical if an AC or requirement asserts it or money is involved; else High.

## primitives

- **Stages:** concept, change. **OS check:** OS-06 (CSP primitives), OS-05 (Customer entity tiers).
- **Test:**
  - CSP: the eleven primitives (demand comes from the system; the customer is Wiom's; price is set centrally; risk follows control; value builds at the centre; enforcement is impersonal; advantage grows, nobody is trapped; they see their own work; we listen, we decide; leaving is clean; replaceable in principle, never casually) and the conditions on a price change. Watch for CSPs selling or steering demand, choosing connections, quoting a price, risk moved onto a CSP for what they do not control, ranks or grades, consequences from one event, showing a CSP what they should not see.
  - Customer: entity tiers (person, service instance, connection, Netbox) and what each OS keys to; the person / service split (memory, ledger and trust live on the person; quality, posture, classification and custody stay on one service instance); `product_id` fixed on a service instance; the service instance minted by B2I at final intent, never at login.
- **Pass:** every primitive and tier rule holds.
- **Fail:** a part breaks one. A CSP primitive breach is `CONFLICT`, Who answers `owner` (A or B), Needs a person names the founder; if the owner chooses B it becomes `NEEDS AMENDMENT`, Who answers `OS owner`, like every other kept conflict (AGENTS.md section 8).
- **Severity:** Critical if money, an AC or a requirement is involved; else High.

## rules

- **Stages:** concept, prd, change. **OS check:** OS-03, OS-02.
- **Test:** does any part break an invariant or rule of an OS it touches? Read each rule's text, not its heading.
  - CSP: the Invariants section of each touched OS.
  - Customer: every INV row in `invariants.md` §3 (statement and precise form: Show, Hold/block, Always, and scope); global rules in `global-rules-and-gates.md` §4; `## Rules` of each touched OS file. If the document claims an exception, find its EX record in `exceptions.md` §2: it counts only if its status is `on hold` or `permanent`, its `review_by` has not passed, and its `breaks` and *where* match the part.
- **Pass:** no rule broken, or every break is covered by a matching in-force EX record (cite it).
- **Fail:** a rule is broken with no matching record (`CONFLICT`); the document cites an EX record that does not exist, is `proposed`, expired or does not match (`CONFLICT`; nothing excuses the difference, OS-02); the rule row is `revisit` (`CANNOT DETERMINE`).
- **Severity:** money = Critical; otherwise Critical if an AC or requirement asserts the break, else High.

## capability

- **Stages:** concept, change. **OS check:** OS-07 (first half).
- **Test:** does the idea rebuild something an OS already provides: a computation, a status, a decision, a notification, a service?
  - CSP: Scope & Boundary, Primitives and Interfaces of each OS that might already do it.
  - Customer: `## Entity and attributes` of each touched OS file; `ancillary-services.md`; for anything proposed as new OS content, the four gates in `global-rules-and-gates.md` §2 (state, event, invariant, doctrine): content that passes none belongs in a workflow.
- **Pass:** the idea uses what the OS provides, or adds something no OS covers and says who will own it.
- **Fail:** the idea builds a second copy of an OS capability (`PASS WITH CONDITIONS` if pointing to the existing one fixes it, else `CONFLICT`); the idea adds OS content that passes none of the four gates (`PASS WITH CONDITIONS`: move it to the workflow).
- **Severity:** High; Critical if the copied capability decides money.

## states

- **Stages:** prd, change. **OS check:** OS-04.
- **Test:** every state, the way into and out of it, every gate, every cut-off and every clock in the document matches the OS. No state change is added, skipped or reversed. No manual gate replaces one the OS decides by rule. No state is shown to a user before its conditions are met.
  - CSP: States & Transitions of each touched OS.
  - Customer: `## States` of each touched OS file (qualify, disqualify, clock, `terminal`) and `global-rules-and-gates.md` §3.1. Transitions belong to the workflow layer and may be designed freely; what qualifies or disqualifies a state, and terminal states, may not change.
- **Pass:** every state the document uses means and qualifies as the OS says.
- **Fail:** a state, gate, cut-off or terminal differs (`CONFLICT`); the document adds a new state another OS would read (`NEEDS AMENDMENT`).
- **Severity:** Critical if an AC or requirement asserts it, else High.

## entities

- **Stages:** prd, change. **OS check:** OS-05.
- **Test:** each entity means the same after the change as before. Two distinct things are not treated as one (CSP: task done, connection active, access enabled; Customer: booking vs service instance, si:ACTIVE vs con:FUNDED_ACTIVE, NOT_ACTIVATED vs closure). No new attribute is put on the wrong entity (a sum owed on the service instance instead of the person's ledger).
  - CSP: Objective and States of the owning OS.
  - Customer: `entity-register.md` §1 and §2, which win over every other file.
- **Pass:** every entity and attribute keeps its meaning and its entity.
- **Fail:** an entity changes meaning, two are merged, or an attribute sits on the wrong entity (`CONFLICT`, or `NEEDS AMENDMENT` if the idea is sound only with an OS change).
- **Severity:** Critical if money or an AC is involved, else High; Medium if only the name differs and behaviour is the same.

## source-of-truth

- **Stages:** prd, change. **OS check:** OS-07 (second half), OS-02.
- **Test:** does any part create a second place where an OS-owned fact is decided, stored for decisions, corrected by hand or worked out again? Reading the owner's truth and showing it is fine. Not fine: a separate status other logic relies on, a manual "correct status" edit, an ops sheet used instead of the system, a second calculation of a governed number, a repair that writes state directly, a second record of a sum owed.
  - CSP: Scope & Boundary "does not" lists and Interfaces.
  - Customer: Canonical Customer Truth (C1), INV-09, INV-01 and INV-02, CM-24, `entity-register.md` §1 Owner column.
- **Pass:** every fact has one writer, its owner.
- **Fail:** a second writer or copy that can disagree (`CONFLICT`; `PASS WITH CONDITIONS` if making it a read of the owner's value fixes it).
- **Severity:** Critical if the fact is money; else High.

## terms

- **Stages:** prd, change. **OS check:** OS-08.
- **Test:** every OS entity, state and role in the document uses the OS's own word, in the OS's sense.
  - CSP: principles §10 language lock (CSP, not partner; connections, not a CSP's customers; CSP payout, not commission; no levels, ranks or grades); the terminology files.
  - Customer: entity and state names as `entity-register.md` and the OS files spell them, with prefixes where they could be confused; never "lapsed customer" (CON-13); churn only on si:CLOSURE_COMPLETED, NOT_ACTIVATED is leakage (B2I-28, CLO-30); no "at risk" or "in resolution" shown to a customer (RS-08, INV-07).
- **Pass:** every term matches.
- **Fail:** a synonym or a term used in another sense. If the meaning changes, raise it under `entities` instead.
- **Severity:** Medium when behaviour is the same; Low for wording only. A Medium or Low terms finding may sit on a `PASS` part.

## ac-vs-os

- **Stages:** prd, change (a concept has no ACs). **OS check:** OS-10.
- **Test:** every AC, one by one: does it assert a value, state, gate, cut-off, order of steps, message or visible outcome that differs from the OS? Check the Given state against the state's qualify cells, the Then against the rules and the INV precise forms, and any status or reason against the value lists. An AC that contradicts the OS is wrong, not weak.
- **Pass:** no AC contradicts the OS.
- **Fail:** an AC contradicts the OS (`CONFLICT`, Where = the AC ID). An AC that relies on an EX record must be tagged with it, as `exceptions.md` requires.
- **Severity:** Critical on money, data or what the customer sees; else High.

## domain

- **Stages:** prd, change. **OS check:** none in OS-01..12; kept from the CSP Checker (C4). Supports OS-07.
- **Test:** does each part sit in the OS whose objective and scope cover that job? Warn when one OS starts doing what another owns or what its own "does not" list rules out (custody logic that decides routing; quality logic that applies money consequences; Closure judging departure; RS acting). Warn when a part fits no OS at all.
  - Customer: the split test at the top of `global-rules-and-gates.md` (a rule about one OS lives in that OS) and "What each OS keys to".
- **Pass:** each part sits with its owner.
- **Fail:** work in the wrong OS (`PASS WITH CONDITIONS` if moving it fixes it, else `CONFLICT`); a part no OS covers (`CANNOT DETERMINE`, new scope that needs a decision, Who answers `OS owner`).
- **Severity:** High; Medium if only ownership is named wrongly and behaviour is the same.

## architecture-sla

- **Stages:** prd only. **OS check:** OS-11.
- **Test:** does the document keep every architecture limit and service level an OS states?
  - CSP: Parameters & Thresholds (SPR-registered windows and limits), clocks in States, Structural Assumptions, Interface Contract.
  - Customer: SLA rules and clocks (B2I-21, CLO-24, SQ-17, INV-14, the Clock column of `## States`). Architecture limits and service-level values are not in `os-specs/`: values live in the parameter registry, referenced by ID.
- **Pass:** every stated limit, window and clock is kept.
- **Fail:** the document removes or bypasses a window or clock, breaks a structural assumption or interface ownership, or changes a Constitutional-tier parameter (`CONFLICT`). A different value for an ordinary parameter is `PASS WITH CONDITIONS`: name the parameter ID and its owning OS; the value change goes to that owner.
- **Not covered:** when no source states the limit or value the document relies on, the result is `not covered by the sources`, with no finding. This is a valid result.
- **Severity:** Critical if money or service state; else High; Medium for an ordinary parameter value.

## Checks that run on every review

These are not rows in `## Checks run`; AGENTS.md enforces them on every stage.

| OS check | Where it is handled |
| --- | --- |
| OS-01 Record which OS version was used | `**OS versions:**` with `repo@SHA` for each repo read; `read-inputs` evidence; one Low finding if a SHA cannot be read, carried after (AGENTS.md sections 4 and 11) |
| OS-02 OS wins; nothing excuses a difference | AGENTS.md section 7 rule 1; applied in `rules`, `source-of-truth` and every check |
| OS-09 OS conflicts graded the same way | AGENTS.md section 8 severity table, applied to every finding |
| OS-12 Each conflict offers option A or B | AGENTS.md section 8 "The A-or-B question"; SKILL step 7 |
