# Round 5 answers · service-task-to-resolution · 2026-10-15

The problems file numbers them N1–N3; they are answered here as P1 (N1), P2 (N2) and P3 (N3). Folder abbreviations:
"core" = `service-task-to-resolution/00-core.md`, "actions" = `01-actions.md`, "lifecycles" = `02-lifecycles.md`,
"step N" = `steps/0N-*.md`, "SR OS" = `02-os-context/01-csp-os/Support_Resolution_OS_v2.md`.

---

## P1 · A Technician arrives and the internet is already working

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "I got sent out because the connection was down" | True path: a chat or helpline record reaches the CSP queue, Support Resolution OS creates the service task and TAS the restore task; the CSP names the Technician (Restore task: PENDING_ACCEPTANCE → ACCEPTED → ASSIGNED_TECHNICIAN) and the Technician gets a push (step 3 §2; lifecycles, Restore task). |
| "By the time I check the Netbox it is working" | Plausible, and nothing tells him beforehand. The Technician App's drilldown loads once and shows no Netbox state (actions, Technician: open the restore task). The system does hold the Netbox's last ping (the chat's ping gate, step 1 §3; the IVR call flow, step 1 §2; Wiom Hub's diagnostics, actions, Wiom CX team) but none of it reaches the restore task or either app. Possible reasons it came back, none of which reach the CSP or the Technician: an Outage that recovered (router outage detection messages only the customers, step 1 §2 Outage hand-off); a Wiom Hub remote switch or Wiom Hub swap (actions, Wiom CX team: "nothing tells the CSP or the customer"); a connection PAUSED for a missed ISP renewal that resumed (core §8; recharge-to-isp-renewal step 8, where what a paused connection does to service is UNKNOWN); a fault that cleared on its own. |
| "I don't know how to close this out" | True. The Technician App's only close is Resolve, whose sheet asks "Have you fixed it?"; yes opens the celebration screen (actions, Technician App: Resolve). There is no "working when I arrived" outcome. The unresolved close with ten reasons exists in TAS, but no live app sends it, it is limited to three direct-close subtypes, and none of its reasons is "found working" (lifecycles, Restore task: → CANCELLED by direct close; step 4 §2). Diagnose and start work have no live caller (step 3 §3). Proof steps are refused by TAS (actions, Technician App: tap a proof step). So he must either say he fixed something he did not, or leave the task open. |
| "No way to show my CSP that I actually went" | True. TAS records the resolver (owner, Technician or other) and the CSP gets a completed push (lifecycles, Restore task → COMPLETED), but nothing records arrival, presence or the customer's word: start work is not live, the customer check's route does not exist (lifecycles, Customer check result), and Resolve is allowed straight from PENDING_ACCEPTANCE, so a Technician's Resolve is indistinguishable from one tapped from anywhere (step 3 §6, ISS-SERVICE-01). Every close is labelled "system verified" whatever ran (step 4 §3, ISS-SERVICE-07). |

### Q1 · Where does it live?

- **Step:** step 3 (Technician named, visit) into step 4 (Resolve). Upstream: step 2 creates the restore task and nothing
  rechecks the Netbox between intake and the visit (step 1 §2 runs the ping gate only to choose a chat message).
- **Actor and action:** Technician, Technician App: Resolve (actions, Technician); behind him the CSP owner, who reads the
  result in CSP app: open the restore task (actions, CSP owner).
- **Records:** Restore task: ASSIGNED_TECHNICIAN → AWAITING_VERIFICATION → COMPLETED; System check result: NOT_RUN →
  PENDING → PASS / FAIL / UNAVAILABLE / NOT_RUN; Customer check result stays NOT_RUN; Service task: ASSIGNED, ESCALATED
  → RESOLVED → CLOSED (lifecycles, Restore task, System check result, Customer check result, Service task). The legacy
  service record stays OPEN (step 4 §1).

### Q2 · Why does it happen?

1. **No recheck before or at the visit.** The Netbox's ping is read at intake and in Wiom Hub, never for the restore
   task; an Outage's recovery tells only customers (step 1 §2; core §8 `outage-flow` row). Information flow, not
   effort, is missing.
2. **The close has one meaning.** Resolve means "fixed"; the only alternatives are not live or are limited to three
   subtypes (step 4 §2 Direct-close subtypes; lifecycles, Restore task direct-close rows). So the record forces a
   false statement or an open task.
3. **No evidence of a visit exists anywhere.** Start work, customer check and the proof steps are dead (step 3 §3
   "Not live in the apps"); naming proves nothing because any token of the CSP can act (step 3 §6, ISS-SERVICE-08).
4. **The customer is not told either.** Nothing tells the customer who is coming, when, or that the CSP resolved
   (core §7 item 10), so the customer at the door is as uninformed as the Technician.
5. **Incentive is neutral to truth.** No per-task payout (core §7 item 7); a Resolve inside the deadline helps the
   CSP's resolution timeliness whatever happened (lifecycles, Measures and clocks), and the Technician App's ₹20 line
   is false (actions, Technician App: Resolve, ISS-SERVICE-48 (High)). Nothing in the system rewards an honest
   "found working".

### Q4 · What else moves if I change it?

- **Service task** (Support Resolution OS): a new outcome rides on RESOLVED, as the swap's resolution type already does
  (lifecycles, Swap mirror; SR OS §4.4 "DEVICE_REPLACED is a resolution type, not a separate outcome"). The quality
  signal and Quality OS's resolution score row follow (lifecycles, Measures and clocks); Quality OS treats every RESOLVED
  alike (SR OS §7.3 policy note), so scoring does not move unless its owner decides.
- **Restore task** (TAS): a new resolution path and a stored handshake result; the restore family's state enum is
  shared with shifting (lifecycles, Restore task intro). The CSP's timeline (actions, CSP owner: open the restore task)
  is where the CSP would see it.
- **Legacy service record**: still not moved by a CSP-side close (core §7 item 1; ISS-SERVICE-16 (High)); no rating
  link follows unless that gap is closed separately.
- **Reopen lineage**: a fault that returns inside the reopen window becomes a linked reopen (step 7 §3); Quality OS
  ignores the lineage (lifecycles, Measures and clocks).
- **Other workflows (unchecked; interdependence context not built):** `outage-flow` (an Outage recovery could annotate
  the cards: core §8), recharge-to-isp-renewal (a PAUSED connection resuming: its step 8, read), `technician-work-delivery`
  (the Technician App feed: core §8). The task completion handshake is a global term (Operational Terminology §7.1);
  whether the install task already implements one that could be reused is for the implementation stage.

### Q10 · Is this the right place?

The waste is the trip, and it starts upstream: the system knew (or could know) the Netbox was back before the
Technician left. The stronger interventions are information flows (Systems Thinking §4, Information flows): show the
Netbox's live state on the card and drilldown so the CSP or Technician calls the customer first (CSP app / Technician
App: call the customer already exist, step 3 §2). Removing the visit entirely needs a customer confirmation that the
platform does not have today: the verification route has no caller and its customer prompt is a log line (step 4 §2
Customer verification). And the visit cannot be removed for everyone: a pinging Netbox does not prove the customer's
internet works (slow speed and frequent disconnection have no connection check at all: step 4 §3). So the right
place is both: an upstream signal that avoids most needless trips, and an honest close at the door for the trips that
still happen.

### Q3 · What can change, and what can't?

- **Owner OS:** Support Resolution OS owns the service task (System Terminology §2.1). Its verification model is
  sequential: telemetry first, customer confirmation if inconclusive, with methods SYSTEM_VERIFIED / CUSTOMER_CONFIRMED
  / TIMEOUT_AUTO_RESOLVED (SR OS §4.3, §7.7). The code labels every close system verified and never asks the customer
  (step 4 §3; ISS-SERVICE-07): **divergence flagged**. A new resolution type does not need the locked signal schema
  changed (SR OS §7.3, INV-SR-12) but does need product sign-off as a registry addition (SR OS §7.4 "governed,
  extensible registry").
- **Hard limits:** cash-flow fit not touched; platform test passes (no Wiom ownership of wiring) (Company Context §5).
  Automation test favoured: the handshake is self-serve.
- **Settled positions:** none reversed (Strategic Tradeoffs). "The ticket is closed, so it is fixed. No… sustained
  healthy readings are" (Customer OS Principles §7) and "Attribution comes from evidence" (C4) are the lenses.
- **CSP principles (binding §11):** gate test 4 (standing) and S1 "never left standing in front of a customer looking
  lost" are exactly what fails today for the CSP's Technician; P8 "they see their own work".

### Options

| # | Option | Where in the journey | What changes |
|---|---|---|---|
| A | **Netbox status on the card, nothing else** | Step 3 | Both apps' restore drilldown and card show "Netbox online since … / offline since …", read on open. No new close. |
| B | **Honest close at the door (recommended core)** | Step 4 | Resolve offers two outcomes: "Fixed it" and "Working when I arrived". Either is completed by a task completion handshake (happy code sent to the customer's registered number, keyed in by the Technician). The CSP's timeline shows outcome, handshake done or not, and the Netbox's state. |
| C | **Remove the visit when it is not needed** (removes a step) | Between steps 2 and 3 | When the Netbox of a no-internet task has stayed online for a set period after intake, the customer is asked by message "Is your internet working now?"; a yes resolves the task as restored before a visit and retires the card with that reason; a no or no answer leaves the visit in place. |
| D | **Tie restore tasks to an Outage** (different place) | Upstream, `outage-flow` | Router outage detection's per-CSP Netbox list marks matching restore tasks at detection and recovery ("Outage recovered at …, call before visiting"), using the unused incident card (step 2 §5 Precedents). |

### Recommendation: A + B now; C once a customer confirmation path exists; D with the Outage work

**Rules and states.** Add a resolution type on the service task, "restored before visit" (working-on-arrival), beside
the existing swap resolution type; the service task still goes ASSIGNED / ESCALATED → RESOLVED. Do not use the
unresolved close or UNRESOLVABLE for it (step 4 §6, ISS-SERVICE-66). Record the verification method truthfully: the
customer's handshake makes it CUSTOMER_CONFIRMED; a connection check yes without a handshake makes it system
verified; neither makes it unverified (SR OS §7.3 values).

**Information flow.**
- Technician App and CSP app drilldown: Netbox online/offline since, refreshed on open (A). The Technician App also
  gets the CSP app's missing notices (ISS-SERVICE-57 (Medium)), so he knows a recharge-expired case before he leaves.
- At the door: "Fixed it" or "Working when I arrived", then the happy code. The customer receives a message naming
  the outcome, the time the Netbox came back and the visit time, and the one action if it drops again (reopen the
  same case; step 7's reopen, with its window).
- CSP timeline: Technician, outcome, handshake time, Netbox state at that moment. That is the proof the Technician
  asked for, and it is the customer's word, not his.

**Money.** None moves. Scoring of a "restored before visit" close stays as for any resolution until Quality OS's owner
decides otherwise (SR OS §7.3: differentiation is Quality OS's call). The false ₹20 promise on the celebration screen
should go in the same release (ISS-SERVICE-48), since the screen would now follow an honest "nothing to fix".

**Who does what.** Technician: one extra step (the code), replacing a false yes. Customer: reads out a code. CSP:
reads a clearer timeline. Wiom: sends one message per close.

**What else moves (Q4).** Service task resolution type; restore task close path and timeline; the customer message
path (today messages come from the legacy record, step 1 §2; a new sender keyed on the service task is needed);
Quality OS unchanged by default. Cross-workflow effects with `outage-flow`, recharge-to-isp-renewal and
`technician-work-delivery` are unchecked.

**Cost and shifted burden (Q7).** Moderate: both apps, TAS, Support Resolution OS, one message sender and an OTP
send per visit. The running cost is a message per close. It shifts a small step onto the customer and Technician and
removes the CSP's need to chase its Technician by phone (CSP Persona §6.4 "treat repeated intervention as a finding").
Worth it: the alternative is a resolution record that cannot tell a fix from a self-cleared fault, which is exactly
the "corrupted downstream signals" SR OS §1 exists to prevent.

**Cases outside the normal path (Q8).**
- Customer not home or will not give the code: close without a handshake, recorded as such; the CSP sees "no
  handshake". Not an unresolvable end (ISS-SERVICE-66).
- Customer gives the code by phone without a visit: the handshake proves contact with the customer and his
  confirmation, not presence. Whether presence must be proved (location at the door) is a question for a person.
- The fault returns after the visit: a linked reopen (step 7 §3); the legacy 48-hour refusal (ISS-SERVICE-63 (Medium))
  and "still facing the issue" doing nothing (ISS-SERVICE-59 (Medium)) still apply and must be fixed or the customer's
  one action fails.
- The card was cancelled by the ladder before he arrived (tier 0 at the first-response window, step 5 §3): today the
  Technician App shows it as resolved (ISS-SERVICE-18 (High)) and a refused Resolve still shows the celebration
  (ISS-SERVICE-19 (High)). The new close must show "taken away", not success. P2's ladder repair removes most of this.
- Kapture closure meanwhile (step 4 §2), or the connection deactivated: the handshake must be refused on a closed task.
- Abuse: a CSP choosing "working when I arrived" to avoid fixing. The customer's code is the gate; without it the
  close is visibly unconfirmed.

**Issues it touches and how it avoids leaning on them (Q5).** ISS-SERVICE-01 (Critical) and -07: the new outcome
pays and scores nothing new, and is not weighted by method. ISS-SERVICE-08 (Critical): proof comes from the customer's
code, not from who is named or which token acted. ISS-SERVICE-02 (Critical): the handshake check must be server-side
with an identity check, not a new open route. ISS-SERVICE-10 (Critical): the code goes to the customer's registered
number; no number is shown. ISS-SERVICE-66 (Critical): no unresolvable end. ISS-SERVICE-16 (High): the customer message
does not depend on the legacy record. Unknowns: what the Connection Validation Service checks (step 4 §7); which
service serves the ping route (step 1 §7).

### Known and assumed (Q9)

**The assumption that could overturn it:** that the Netbox's ping, read before and at the visit, is a reliable sign
that the customer's internet works. If many "online" Netboxes still have customers without usable internet (Wi-Fi
inside the home, speed), option A would talk CSPs out of needed visits, and C would be wrong. B survives either way,
because the customer's confirmation, not the ping, closes it.

**Data queries.**
1. For restore tasks resolved by a Technician in the last 90 days, join each to the Netbox's ping history: was the
   Netbox pinging continuously from intake, from the moment the Technician was named, or only shortly before Resolve?
   Split by subtype. This sizes the "found working" population.
2. For the same tasks, the reopen rate inside the reopen window, by that split: if "pinging since naming" tasks
   reopen as often as the rest, the ping does not mean fixed.
3. Share of those tasks whose connection had an Outage (router outage detection's Netbox list) overlapping the
   service task, and share where the connection went PAUSED → ACTIVE in the same window.
4. Time from Netbox recovery to Resolve, by resolver (owner, Technician, other).
After launch: share of closes "restored before visit", handshake completion rate, reopen rate by outcome, and (with
C) visits avoided.

### FACTS RELIED ON

- Technician App's only close is Resolve, "Have you fixed it?", then the celebration screen with a false ₹20 line —
  actions, Technician: Technician App: Resolve; ISS-SERVICE-48.
- Proof steps refused; start work, diagnose, customer check not live — actions, Technician: tap a proof step; step 3 §3.
- Unresolved close: ten reasons, three direct-close subtypes, no live sender — lifecycles, Restore task; step 4 §2.
- Resolve allowed from PENDING_ACCEPTANCE; any token of the CSP can act — step 3 §3, §6; step 4 §3.
- Every close labelled system verified; connection check only for two no-internet subtypes; any result resolves —
  step 4 §3; lifecycles, Service task ASSIGNED, ESCALATED → RESOLVED; System check result.
- Customer check route does not exist; customer never asked — lifecycles, Customer check result.
- TAS records the resolver; CSP and every Technician get the completed push — lifecycles, Restore task → COMPLETED.
- Netbox ping read at the chat gate, by the IVR, by Wiom Hub; never on the restore task — step 1 §2, §3; actions,
  Wiom CX team: run network diagnostics.
- Outage tells only customers; per CSP; no gate reads it; incident card unused — step 1 §2; step 2 §5; core §8.
- Wiom Hub switches and swap tell nobody — actions, Wiom CX team.
- PAUSED connection resumes on a confirmed ISP renewal; what paused does to service is UNKNOWN —
  recharge-to-isp-renewal step 8 §1, §3 (sibling, frozen copy).
- Drilldown loads once; cancelled task shown as resolved; refused Resolve only logged — actions, Technician;
  ISS-SERVICE-18, -19.
- Tier 0 cancels the card at the first-response window on any unresolved task — step 5 §3; core §7 item 4.
- Legacy record not moved by a CSP Resolve; customer not told — core §7 items 1 and 10; step 4 §1.
- Reopen is a new linked task; Quality OS ignores lineage — step 7 §3; lifecycles, Measures and clocks.
- No per-task payout; quality metrics via the resolution score row — core §7 item 7; step 4 §3.
- SR OS: resolution type DEVICE_REPLACED is a type not an outcome; verification model; signal schema locked;
  Quality OS treats RESOLVED equally — SR OS §4.4, §7.3, §7.7, INV-SR-12.
- Happy code and task completion handshake are canonical terms — Operational Terminology §7.1.

### Files read (P1)

Guide; core (all); actions (Customer, CSP owner, Admin, Technician, Wiom CX team, Platform executor: all); lifecycles
(all); steps 3, 4 (router), 7 (router), and 1 (upstream gap: what the system knows of the Netbox before dispatch);
folder terminology (grep: ping completion check, Outage check, Resolve, direct close); recharge-to-isp-renewal (sibling)
`00-core.md` §8 and step 8 §1–§3 (the PAUSED crossing); Company Context; Strategic Tradeoffs; Customer OS Principles;
CSP OS Principles; CSP Persona; Customer Persona; Systems Thinking §2, §4 (Delays to Rules), §6–§8; Evidence Principles;
Operational Terminology (grep: Technician, Wiom Ops, Wiom CX, handshake, happy code, service task); System Terminology
§2 ownership map; SR OS (all).

---

## P2 · A Wiom Ops user deciding whether Wiom takes over a stalled service task

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "I'm looking at a service task that's still sitting with the CSP" | No interface in the folder shows a service task to Wiom staff. Wiom Hub has no service-task page; Kapture shows nothing of the service task, the restore task, the named Technician or an escalation (actions, Wiom CX team, and the note under its table). Support Resolution OS's escalation and verification logs appear nowhere (lifecycles, Service task intro). What staff can see is the legacy service record in Kapture, which stays OPEN after a CSP's Resolve (ISS-SERVICE-16 (High)). So "still sitting with the CSP" can be wrong both ways: the CSP may already have resolved, or, on the main path, the ladder has already cancelled the CSP's card at the first-response window and nobody holds it (step 5 §3: "the ladder ends with the case ASSIGNED to the same CSP, no open assignment and the card cancelled"). |
| "I have to decide whether Wiom should step in and take over" | No such action exists. Takeover is only the hand-off timer at the hand-off limit, unreachable with the code-default limit; the platform executor has no interface and its team is UNKNOWN (step 5 §3; actions, Platform executor; core §9). The Wiom Ops team is not an actor in this folder at all (core §2). The only staff action that takes a case off the CSP is Kapture: resolve, which resolves the service task at the agent's closing time, completes the CSP's card and shows the CSP "Customer says internet is working" (actions, Wiom CX team: Kapture: resolve; ISS-SERVICE-03, -50). The owning OS forbids the decision being a person's: "Escalation is system-triggered only; no human triggers or suppresses it" and executor assignment is deterministic (SR OS INV-SR-06, INV-SR-07, §7.6). |
| "He might have had it sorted within the hour" | Nothing tells anyone what the CSP has done. TAS stamps first response (accept, name a member, Resolve) but never sends it out (step 3 §3), so Support Resolution OS escalates on time alone; the CSP is never told of an escalation (actions, CSP owner: Pushes, ISS-SERVICE-20 (High)). |
| "The customer is the one sitting without internet" | True, and under the code default the stalled task costs the CSP nothing in quality while it stays open (no breach row: step 5 §3, ISS-SERVICE-62 (High)). |

### Q1 · Where does it live?

- **Step:** step 5 (escalation and takeover), fed by step 3's missing first-response signal. Step 2 arms the timers.
- **Actors:** the platform executor (no interface, team UNKNOWN) and the Wiom CX team (Kapture); the reporter's Wiom Ops
  user has no surface here. The CSP owner is the one taken from (actions, CSP owner; Platform executor).
- **Records:** Service task: ASSIGNED → ESCALATED → ASSIGNED; Assignment: OPEN → REASSIGNED (count up); Restore task:
  … → CANCELLED with no replacement; Restore urgency (TAS's own marks, unrelated to the ladder) (lifecycles, Service
  task, Assignment, Restore task, Restore urgency).

### Q2 · Why does it happen?

1. **The ladder judges on time alone, because its one liveness input is cut.** Tier 0 fires on any unresolved task;
   the first-response event is built at both ends and only TAS's outbox listener is missing (step 3 §3; step 5 §3).
2. **The ladder takes work away and gives it to nobody.** Auto-reassignment cancels the CSP's card and names no one;
   with the code-default hand-off limit no case reaches takeover; the platform executor has no work surface (core §7
   item 4; step 5 §3, §4 levers "New executor on reassignment: none", "Platform work surface: none"). A person outside
   the system ends up making the call by hand, which is the signature of a missing balancing loop (Systems Thinking
   §4 Balancing loops; "the one that governs the rest").
3. **Information is split.** Staff see Kapture; the CSP side lives in TAS and Support Resolution OS; neither side sees
   the other (core §7 item 10).
4. **Incentives point the wrong way.** An open task costs the CSP nothing unless the breach signal fires (callback
   scheduler off by code default), and platform-executor tasks are excluded from scoring (lifecycles, Measures and
   clocks), so a takeover would also erase the CSP's miss, where the OS says "Original CSP keeps the miss" (SR OS
   §7.6).
5. **"Take over" is undefined physically.** Wiom owns no wiring (Company Context §1); the OS says another party
   "cannot repair infrastructure it doesn't own" (SR OS §7.6). What the platform can do is on the Netbox and platform
   side: remote checks and switches, a swap (actions, Wiom CX team; step 6). For a fault in the CSP's line, a takeover
   moves the case to someone who cannot fix it.

### Q4 · What else moves if I change it?

- **Restore task** (TAS): keeping the card instead of cancelling it changes what the CSP and Technician see and stops
  the false "Issue resolved" banner after a reassignment (actions, CSP owner: open the restore task, ISS-SERVICE-18).
- **Assignment** and **Service task** states (Support Resolution OS).
- **Quality OS:** the TAT breach signal (callback scheduler) creates rows for open tasks; turning it on changes every
  CSP's resolution timeliness and long-open counts, and through the verdict the tier band and the Bonus, once the
  cycle-closed emission switch is on (lifecycles, Measures and clocks; Bonus hand-off). A deactivation's end counts as a
  long-open breach (ISS-SERVICE-66 (Critical)).
- **CSP notification service:** new pushes for escalation and takeover.
- **Wiom Hub:** a platform-executor queue would be a new page.
- **Shared users of the same ladder (unchecked):** shifting shares the lifecycle and restore family (core §8
  `shifting-flow`); exiting CSPs get no card and rely on the ladder alone (core §8 `csp-exit-journey`; ISS-SERVICE-64
  (High)); TAS's urgency marks and the attention framework's overdue banner run beside it (step 5 §5).

### Q10 · Is this the right place?

No: the decision the Ops user describes is the place where the system's failure shows, not where it starts. It starts
at step 3 (the first-response signal that never leaves TAS) and in step 5's rules (cancel-and-name-nobody, unreachable
takeover). And the takeover step itself may not need to exist for most cases: for a fault in the CSP's line Wiom
cannot fix anything, so the right question is not "when do we take over" but "whose fault class is this", answered by
evidence (Netbox and Outage state), which belongs at intake and diagnosis (step 2; SR OS §7.4 post-diagnosis
reclassification, §7.5 zone override). "If a case seems to need someone's judgement to come out right, the rule is
wrong" (CSP OS Principles, the one that governs the rest; §11.4).

### Q3 · What can change, and what can't?

- **Owner OS:** Support Resolution OS (System Terminology §2.1: service task, escalation, TAT breach). Its rules a design
  keeps: escalation system-triggered only (INV-SR-06); executor deterministic (INV-SR-07); escalation stays in the
  serving CSP's chain and never reassigns to a different CSP; tier 1 notifies the CSP; tier 2 gives the platform
  ownership and closes the CSP's task; reassignment loop capped, then takeover mandatory; the original CSP keeps the
  miss (SR OS §7.6); platform tasks enter an internal Wiom operations interface (SR OS §7.5), still undefined (OI-SR-05).
  **Divergences flagged:** the code reassigns to nobody and cancels the card (vs "single owner at a time, clean
  transfer"); first response never reaches the ladder (vs INV-SR-22's intent); the code-default hand-off limit and
  first-response window differ from the OS's parameters (SR OS §5), which is why takeover is unreachable; the CSP is not
  notified at tier 1.
- **Hard limits:** platform test: a design that has Wiom repair CSP wiring would make Wiom an infrastructure owner, so
  takeover must mean Netbox- or platform-side work and customer care, not line repair (Company Context §5 test 3).
- **Settled positions:** Automation over headcount (Strategic Tradeoffs §9): a per-case human judgement is the cost
  the tradeoff names. Neutral rules (§7): the same rule for every CSP, no case-by-case call.
- **CSP principles (binding §11):** P6 enforcement impersonal; E1 no changes out of the blue (turning on breach
  scoring must be announced); E2 fail small and calmly.

### Options

| # | Option | Where | What changes |
|---|---|---|---|
| A | **Let the rule decide, and give takeover a receiver (recommended)** (removes the human step) | Steps 3 and 5 | Wire first response; stop cancelling the card on tier 0 and below-limit hand-offs; push the CSP at each tier; set the ladder's parameters to the owning OS's values so takeover is reachable; takeover lands in a Wiom Hub queue the platform executor works, with the evidence attached; the CSP keeps the miss. |
| B | **Better view, same human decision** | Wiom Hub / Kapture | Show staff the service task, tier, first response, Technician named, Netbox state, repeat contacts; staff still decide. Rejected as the answer: it keeps a per-case judgement the OS forbids (INV-SR-06) and that cannot scale (Strategic Tradeoffs §5, §9). Its view is reused as A's work surface. |
| C | **Route by evidence before the ladder** (different place) | Steps 2 and 3 | At intake and at the first-response window, read the Netbox and Outage state: a task inside a known Outage, or with a confirmed Netbox fault, goes to the platform by rule (SR OS §7.5 override, keyed on router outage detection's per-CSP Netbox list rather than a zone, step 1 §5); the rest stays with the CSP. |
| D | **No takeover of CSP-side faults at all** (removes a step) | Step 5 | Escalation only inside the CSP, plus customer messages; Wiom acts only on Netbox-side causes. Fails the customer gate (CSP OS Principles §2 tests 1–2) for an unresponsive or exiting CSP (ISS-SERVICE-64), so not alone. |

### Recommendation: A, with C for Netbox and Outage cases

**Rules and states.**
1. TAS sends the first-response event it already declares; Support Resolution OS already subscribes and skips tier 0
   on it (step 3 §3). This alone separates "accepted and named" from "nobody has touched it".
2. Tier 0 and below-limit hand-offs keep the CSP's card (no Restore task → CANCELLED, no Assignment → REASSIGNED with
   no executor); they mark the service task ESCALATED and push the CSP owner and Admins. Only one card exists at a time
   (SR OS §7.6 "no parallel ownership").
3. Takeover becomes reachable by setting the hand-off limit and windows to the owning OS's parameters (deploy settings,
   step 5 §4); values stay with their owner (CSP OS Principles §11.6).
4. At takeover the CSP's card closes as taken over, with a push saying so, and the case appears in a platform queue in
   Wiom Hub with: time since intake, first response and when, Technician named, CSP actions in TAS's timeline, Netbox
   online/offline since, Outage overlap, repeat contacts.
5. C: a task whose Netbox sits inside a live Outage on router outage detection's list for that CSP, or whose Netbox
   fault is confirmed (swap or diagnosis), is routed to the platform by rule, through the reclassification route that
   exists with no caller (lifecycles, Service task → RECLASSIFIED_TO_PLATFORM), once its quality correction is fixed
   (ISS-SERVICE-33 (Medium)).

**Information flow.** CSP: told at every tier and at takeover. Platform executor: a queue, not a judgement. Customer:
P3's messages carry the same states. The Ops user stops choosing; they work what the rule hands them.

**Money.** Takeover does not erase the CSP's miss: the breach signal must create the row before the takeover's
platform-executor resolution is skipped (lifecycles, Measures and clocks). That needs the callback scheduler on, a
change to every CSP's scoring, so it is a decision for Quality OS's owner and is announced in advance (E1). It must not
add an unresolvable end for scored subtypes (ISS-SERVICE-66).

**What else moves (Q4).** TAS cancellation behaviour, Support Resolution OS ladder, Quality OS rows, CSP pushes, a new
Wiom Hub page; shifting and exiting-CSP cases ride the same ladder (unchecked across workflows).

**Cost and shifted burden (Q7).** Step 1 is small (a missing listener). Steps 2–3 are moderate code and settings
changes. Step 4 is a new staff page and a named team (owner decision). The main shifted burden: the CSP gets more
pushes and keeps cases it would previously have silently lost; the platform team gets a real queue instead of none.
It removes the recurring per-case judgement entirely. Worth it: today the ladder runs, cancels work and hands it to
nobody on every task not resolved inside the first-response window.

**Cases outside the normal path (Q8).**
- CSP accepted and named a Technician but is slow: first response stops tier 0; tier 1 at the deadline notifies; the
  case still reaches takeover by rule if unresolved, which is the impersonal outcome the CSP principles ask for (P6).
- Technician en route when takeover fires: the CSP's card closes with a push to the CSP and the Technician (today the
  Technician gets none: actions, Technician: Pushes). A race with the CSP's Resolve: the OS's precedence says
  resolution wins (SR OS §4.3, INV-SR-19).
- Exiting CSP: no card ever exists (ISS-SERVICE-64); the rule should send it to the platform at intake, not wait for
  the ladder.
- Connection deactivated mid-ladder: unresolvable, and a long-open breach (ISS-SERVICE-66); unchanged here, flagged.
- Gaming: a CSP accepting instantly then sitting (first response is liveness, not resolution; tier 1 still fires); a
  CSP stalling so Wiom does the work (it keeps the miss).
- Fake timer calls: the timer routes accept any caller (step 5 §6, ISS-SERVICE-02 (Critical)); an identity check on
  them is a prerequisite, since this design depends on the ladder.
- Kapture closure during takeover: resolves the service task as today (step 4 §2); the platform queue must drop it.

**Issues it touches (Q5).** ISS-SERVICE-13 (High) platform executor with no surface: fixed by the queue, but the team
is an owner ruling. ISS-SERVICE-14 (High) first response never sent: fixed. ISS-SERVICE-18 (High), -20 (High): the CSP
sees and is told the truth. ISS-SERVICE-62 (High): an owner decision, not assumed. ISS-SERVICE-33 (Medium): C waits on
it. ISS-SERVICE-02 (Critical): prerequisite. ISS-SERVICE-66 (Critical): not extended. Unknown: who works a platform
task (core §9), whether the reallocation event has a sender (step 5 §7).

### Known and assumed (Q9)

**The assumption that could overturn it:** that the task scheduler is on in production and the ladder is actually
cancelling cards. If it is off, no ladder runs (step 5 §1), every stalled task simply waits, and the Ops user's manual
look is the only escalation; then the first move is a rules design that starts the ladder in its repaired form, not a
repair of a running one. A second: that CSP activity before the deadline (accept, name) really predicts resolution; if
it does not, first response separates nothing and the rule needs another signal (the Netbox state).

**Data queries.**
1. Last 30 days: count of service tasks by highest escalation tier and by assignment status; count of restore tasks
   CANCELLED with no replacement, and what ended their service tasks (Kapture closure, deactivation, still ASSIGNED).
2. For CSP-resolved tasks: distribution of resolution time from intake, split by whether TAS stamped first response
   (accept or name) before the first-response window; and the share resolved after their card was cancelled.
3. For tasks cancelled by tier 0: the customer's later contacts (new chat records, helpline calls by number, Kapture
   reopens) within 48 hours.
4. Share of stalled tasks whose Netbox was offline throughout, and share inside an Outage on router outage detection's
   list for that CSP: the size of option C's population.
5. The production values of the hand-off limit, first-response window and task and callback scheduler settings.

### FACTS RELIED ON

- Wiom Hub has no service-task page; Kapture shows nothing of the service task, restore task, Technician or escalation
  — actions, Wiom CX team (intro and note).
- SR OS escalation and verification logs shown nowhere — lifecycles, Service task intro.
- Legacy record stays OPEN after a CSP Resolve — core §7 item 1; ISS-SERVICE-16.
- Tier 0 fires on any unresolved task; auto-reassignment cancels the card and names no one; hand-off limit makes
  takeover unreachable; platform executor no surface — step 5 §2, §3; core §7 item 4; actions, Platform executor.
- First response stamped inside TAS only; both ends built, listener missing — step 3 §3.
- Kapture: resolve resolves the service task at agent time and completes the card; "Customer says internet is
  working" — actions, Wiom CX team; ISS-SERVICE-03, -50.
- CSP gets no push for escalation, breach, reassignment, takeover, cancellation — actions, CSP owner: Pushes; step 5 §3.
- Open task costs the CSP nothing without the breach signal; callback scheduler off by code default; platform tasks
  excluded — step 5 §3; lifecycles, Measures and clocks.
- Reclassification route exists with no caller; its quality correction keeps the breach — lifecycles, Service task;
  step 5 §2.
- Exiting CSP gets no card — step 2 §2; ISS-SERVICE-64.
- Timer routes accept any caller — step 5 §6; ISS-SERVICE-02.
- Router outage detection keeps a per-CSP Netbox list — step 1 §2, §5.
- SR OS: INV-SR-06, INV-SR-07, INV-SR-19, INV-SR-22; §7.5 platform executor and zone override; §7.6 escalation tiers,
  same-CSP chain, original CSP keeps the miss, loop cap; §5 parameters; OI-SR-05.
- Wiom owns no wiring — Company Context §1; Strategic Tradeoffs §1.
- Wiom Ops team definition — Operational Terminology §3.3.

### Files read (P2)

As for P1 (all read once for this run); for P2 specifically: core §2, §5, §7, §8, §9; actions (CSP owner, Technician,
Wiom CX team, Platform executor); lifecycles (Service task, Assignment, Restore task, Restore urgency, Measures and
clocks); steps 5, 3 (router), 2 (the step the router adds for stuck cases; upstream timers), 4 §2 (Kapture closure);
SR OS §4–§8; CSP OS Principles; Strategic Tradeoffs; Company Context; Systems Thinking; Evidence Principles.

---

## P3 · A customer down for two days who had to call, and cannot tell if anyone is working on it

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "With no internet I can't open the app to raise it" | Partly. The only in-app entry is the customer app's chat, which needs data; its support-chat icon is not an entry to this workflow (actions, Customer intro). The phone's own mobile data may work, but the customer persona's household runs out of mobile data and shares a hotspot (Customer Persona §2; extrapolated beyond the buying decision, as §6.6 requires us to say). |
| "Does a phone call get treated the same as the app?" | No. Chat creates a legacy record straight into the CSP queue with a type set in code (supply down or frequent disconnection), and intake follows (step 1 §2; actions, Customer app chat: create the record). A helpline call goes through the IVR service's call flow; the stage's queue data sets the half-record's title, folder and queue (UNKNOWN); it passes the newer record service to Kapture, and reaches a CSP only if it is in, or moved to, the CSP queue with a title in Support Resolution OS's title map (actions, Customer: Helpline call: report no internet; step 1 §2). An unknown title is refused with nothing told to anyone (step 2 §2, ISS-SERVICE-26 (Medium)); a failed lookup raises no record at all (ISS-SERVICE-68 (Medium)); the duplicate check can divert a record moved to the CSP queue (ISS-SERVICE-45 (High)). |
| "Is someone actually working on it now?" | On the main path, after two days, most likely nobody holds a card. Tier 0 fires at the first-response window on any unresolved task, because first response never reaches Support Resolution OS, and cancels the CSP's card naming no one; the ladder ends with the case ASSIGNED and no card (step 5 §3; core §7 item 4). If the CSP did resolve, the legacy record stays OPEN and the customer is not told (core §7 items 1, 10). The customer is never told of an escalation or a named Technician (actions, Customer: Messages). |
| "Will I have to call back and explain everything again?" | Probably yes. The IVR service looks up the caller's latest record by phone number and routes by it and its age, and counts repeat calls per calling number for high-pain routing, but every call still raises its own half-record; what the newer record service does with repeats is UNKNOWN (actions, Customer: Helpline call; folder terminology, high-pain routing). The chat's open-record check sees only two internet subtypes, so it can miss a call-raised record (ISS-SERVICE-30 (Medium)). |
| "No way to check on any of it myself" | True. The customer app has no list of past records; status exists only as earlier chat messages (actions, Customer intro). Customer messages are: record created, one TAT breach message, resolved (only from a Kapture closure) and the apology (actions, Customer: Messages: read updates). Nothing on the call path reads a case's state back. |

### Q1 · Where does it live?

- **Steps:** step 1 (helpline branch) → step 2 (intake: CSP queue and title map) → step 5 (the ladder that
  cancels the card) → step 7 (what the customer can do after, and what they are told).
- **Actors and actions:** Customer: Helpline call: report no internet; Messages: read updates (actions, Customer).
  Wiom CX team: Kapture: move to the CSP queue, change the title, resolve (actions, Wiom CX team).
- **Records:** Legacy service record: (new) → OPEN through the Kapture webhook; Service task: (new) → INTAKE →
  CLASSIFIED → ASSIGNED → ESCALATED → ASSIGNED; Restore task: PENDING_ACCEPTANCE → CANCELLED (lifecycles).

### Q2 · Why does it happen?

1. **Two intake paths with different determinism.** Chat's type is set in code; the call's title and queue come from
   IVR queue data and, where it is not routed straight to the CSP queue, an agent's disposition (step 1 §2, §7).
   The owning OS requires "ops may log — ops does not classify" (SR OS §2.4).
2. **One case is not one record across channels.** Every call raises a half-record; repeats are counted per number,
   calls only; call-centre intake is not de-duplicated in Support Resolution OS (step 2 §3), though a live task for
   the same legacy record is returned (lifecycles, Service task (new) → INTAKE).
3. **The customer hears only from the legacy record.** Every message comes from the legacy tickets service or the
   customer backend; none from the service task's states (step 1 §2; step 7 §2). The OS's communication states
   (received, assigned, priority attention, resolved, unable to resolve) are not sent (SR OS §7.8): **divergence**.
4. **The ladder orphans the case** (P2; step 5 §3), so even a correctly raised case may have nobody on it at day two.
5. **The customer's only status channel is the one that is down.** The chat is the status channel; the phone has no
   status at all.

### Q4 · What else moves if I change it?

- **IVR service** (call flow, half-record, a new read of a case's state), **newer record service** (not in the
  snapshot), **legacy tickets service** (record, webhook, messages), **Kapture** (records, CX team's view),
  **Support Resolution OS** (intake, a contact count, new outbound customer messages), **message orchestrator** and the
  text/WhatsApp sender (core §3).
- **Quality OS:** a customer's reply to "is it working?" sets the verification method (SR OS §7.3); Quality OS treats
  every resolution alike in v1.
- **Reopen lineage** (step 7 §3) if a "not working" reply reopens.
- **Other workflows (unchecked):** recharge-to-isp-renewal: a two-day loss can be a PAUSED connection after a missed
  ISP renewal, which intake sends to the same CSP as a restore task with nothing linking the open ISP renewal task
  (core §8; step 2 §3; sibling step 8: what a paused connection does to service is UNKNOWN); `outage-flow`: an Outage
  call still raises its own half-record (step 1 §2); netbox-recovery: a deactivation ends the task unresolvable (step 4
  §2).

### Q10 · Is this the right place?

The call is a symptom: the customer called because they had no status and no reason to believe the case was moving,
and because the only status channel needs the internet that is down. Three places to act: upstream, raise the case
before the customer has to call (the Netbox has been offline for two days and the platform reads its ping: step 1 §2);
at intake, make a call land exactly as a chat report does; downstream, give status over the phone and SMS. None of
these helps if the case has no owner at day two, so P2's ladder repair is a precondition, not a separate topic.

### Q3 · What can change, and what can't?

- **Owner OS:** Support Resolution OS. Rules kept: every channel enters the same classification pipeline (INV-SR-01),
  classification deterministic (INV-SR-02), the intake channel preserved (INV-SR-09), contact intensity preserved:
  duplicates within the de-duplication window collapse with the submission count raised, not dropped (INV-SR-10,
  INV-SR-11); system-triggered customer messages at each state (SR OS §7.8, content product-configurable); customer
  sees status, not internal routing (SR OS §3 P8). **Divergences flagged:** call intake depends on queue data and
  disposition; no state messages; call-centre intake not de-duplicated.
- **Customer principles (binding §9):** C1 one fact, one owner: the case's status must come from the service task,
  not the legacy record that diverges from it; "the ticket is closed, so it is fixed. No." (§7): "resolved" messages
  must ask, not assert; P8 courtesy is not compensation: no new promise of hours (ISS-SERVICE-23 (High)).
- **Company Context §5:** Bharat test favours SMS and voice; automation test favours a self-serve IVR status; hard
  limits not touched. **Strategic Tradeoffs §2:** Wiom holds the front line of support, so status is Wiom's to give,
  not the CSP's.

### Options

| # | Option | Where | What changes |
|---|---|---|---|
| A | **A call lands exactly like a chat report, once per case** | Steps 1–2 | The helpline's no-internet stages raise the record in the CSP queue with a title from the title map, set by the call-flow stage, not by an agent (SR OS §2.4); a call while a case is open attaches to it (contact counted on the record and the service task, no new half-record). |
| B | **Status by phone and text** | Steps 2–7 | Text or WhatsApp messages driven by the service task's states: received (with a case reference), with your CSP, a Technician named, being given priority, marked fixed: "reply 1 if working, 2 if not". A "2" reopens or escalates the same case. When a caller with an open case reaches the IVR, it plays the case's state before queueing. |
| C | **Raise it before they call** (removes a step: the customer's report) | Before step 1 | When a Netbox on an active, plan-active connection stays offline past a set time and is not on an Outage list, the platform messages the customer "Your Netbox has been offline since … Reply 1 to raise a repair"; a yes raises the case through the same intake. |
| D | **Fix the orphaning first** | Step 5 | P2's option A. Without it, B's "with your CSP" message is false at day two. |

### Recommendation: D as the precondition, then A + B; C as the next step

**Rules and states.**
- The IVR's no-internet stages map to a fixed title in the title map and the CSP queue; the half-record is no longer
  left to an agent's disposition for this class (the Wiom CX team can still retitle, as today: actions, Kapture: change
  the title).
- A call from the customer's registered number while a legacy record is OPEN for that connection attaches to it:
  the record's and the service task's contact counts rise, intensity is kept, no second record. Support Resolution OS
  already returns the live task for the same record (lifecycles, Service task (new) → INTAKE).
- A refused title is no longer silent: the refusal goes back to Kapture as a visible state (ISS-SERVICE-26).

**Information flow (customer, on channels that work without home internet).**
- Messages keyed on service-task states, per SR OS §7.8, carrying no internal routing: received; with your CSP; a
  Technician named (with the IVR PIN where shown, never a raw number: ISS-SERVICE-10); priority (on escalation);
  "your CSP has marked this fixed: reply 1 if working, 2 if not". A "2" or a call within the reopen window reopens
  the same case (step 7); silence does not close it as confirmed (Customer OS Principles §7, "auto-confirm … No").
- The IVR plays an open case's state to a caller from the registered number before queueing, so a call-back is a
  status check, not a re-explanation.
- The Wiom CX team's Kapture panel gets the same state and the contact count (today it shows none: actions, Wiom CX
  team note).

**Money.** None moves. No compensation promise is added; the existing apology's unapplied hours (ISS-SERVICE-23) are
not extended.

**Who does what.** The customer calls once and gets text updates; the IVR answers status questions; the Wiom CX team
stops disposing call records by hand for this class; the CSP sees nothing new beyond P2's changes (SR OS §3 P8: the CSP
does not see the channel).

**What else moves (Q4).** IVR call flow and queue data, newer record service (outside the snapshot), legacy tickets
service, Support Resolution OS intake and a new message sender, message orchestrator, Kapture panel. Cross-workflow
effects with recharge-to-isp-renewal, `outage-flow` and netbox-recovery unchecked.

**Cost and shifted burden (Q7).** Moderate: IVR flow changes and a state read, a message sender keyed on the service
task, an attach rule at intake. Running cost: a few texts per case and IVR minutes. It shifts work off the Wiom CX
team (fewer repeat calls, no manual disposition for this class) and off the customer. Worth it on Strategic Tradeoffs
§5 alone: repeat calls are per-customer manual handling.

**Cases outside the normal path (Q8).**
- Caller not from the registered number (a relative's phone): today the lookup fails and the call is treated as an
  unregistered caller's (ISS-SERVICE-68); status must not be read to an unidentified number (ISS-SERVICE-09
  (Critical)). Such calls fall back to the Wiom CX team.
- Plan expired: the IVR's plan-inactive stage, not a CSP case; the message says so.
- Connection PAUSED for a missed ISP renewal: a CSP visit does not cure it; whether to say so to the customer depends
  on the unknown in the sibling folder (what PAUSED does to service). Flag for the implementation stage.
- Inside a known Outage: the Outage stage already handles the call; it should attach to the case, not raise another.
- Customer replies "2" after a CSP Resolve outside the reopen window: a new case, linked by the customer, not the
  legacy 48-hour refusal (ISS-SERVICE-63).
- The CSP's card cancelled by the ladder: until P2's fix lands, the message must say "we are chasing this", not "your
  CSP is working on it" (CSP Persona §6.2's rule applies to customers too: never claim what the system has not done).
- Deactivation mid-case: the case ends unresolvable; the OS's message "we were unable to resolve your issue; a Wiom
  team member will contact you" (SR OS §7.8) needs a team behind it (core §9 platform executor UNKNOWN).

**Issues it touches (Q5).** ISS-SERVICE-09 (Critical) and -68 (Medium): status and reopen by phone need an identity
check on the caller number. ISS-SERVICE-26 (Medium), -45 (High), -30 (Medium): intake gaps the attach rule must not
inherit. ISS-SERVICE-16 (High): messages keyed on the service task, not the legacy record. ISS-SERVICE-10 (Critical):
no raw numbers. ISS-SERVICE-23 (High): no new hours promised. ISS-SERVICE-59, -63 (Medium): the reopen paths a "2"
reply must not reuse as they stand. Unknowns: the IVR stages' queue data and half-record titles, and the newer record
service's handling of repeats (step 1 §7); message workflow content (core §9).

### Known and assumed (Q9)

**The assumption that could overturn it:** that helpline no-internet calls often fail to become a CSP's restore task,
or become several. If the queue data already sends them to the CSP queue with a mapped title and the newer record
service already merges repeats, A is nearly free and the whole problem is status (B) and orphaning (D). Second: that
customers who call have a phone that receives texts and WhatsApp reliably; voice status in the IVR covers those who do
not.

**Data queries.**
1. Join the IVR service's inbound call log (no-internet stages) to half-records, legacy records and service tasks by
   customer and time: share of calls that produce a service task, time from call to restore task, share refused or
   left outside the CSP queue, share with more than one record per open case.
2. For customers who called the helpline about no internet: number of calls per open case, and days between first
   contact and resolution, compared with chat-raised cases.
3. For service tasks older than two days and still open: how many have a live restore task, and how many had it
   cancelled by the ladder (ties to P2's query 1).
4. Share of those long-open cases whose connection was PAUSED at intake, or inside an Outage on router outage
   detection's list.
5. For option C: how many Netboxes on active, plan-active connections stay offline past the chosen time without any
   record being raised, and what share later raise one.

### FACTS RELIED ON

- Customer app has no list of past records; support-chat icon is not an entry — actions, Customer intro.
- Chat creates the record in the CSP queue with a code-set type — step 1 §2, §3; actions, Customer: create the record.
- Helpline call: call-flow stages, queue data, half-record through the newer record service to Kapture; reaches a CSP
  only in the CSP queue with a mapped title; every call raises a half-record; repeats counted per number — actions,
  Customer: Helpline call; step 1 §2, §5, §7; folder terminology (helpline call flow, high-pain routing).
- Failed lookup raises nothing — ISS-SERVICE-68; unknown title refused silently — step 2 §2, ISS-SERVICE-26;
  duplicate queue — lifecycles, Legacy service record (Duplicate check), ISS-SERVICE-45.
- Open-record check sees two internet subtypes only — actions, Customer: report an internet problem, ISS-SERVICE-30.
- Call-centre intake not de-duplicated; a live task for the same record is returned — step 2 §3; lifecycles, Service
  task (new) → INTAKE.
- Customer messages: created, one TAT breach, resolved (Kapture only), apology — actions, Customer: Messages.
- Tier 0 cancels the card on any unresolved task; ladder ends with no card — step 5 §3; core §7 item 4.
- CSP Resolve never reaches the legacy record — core §7 item 1; ISS-SERVICE-16.
- PAUSED connection becomes a restore task beside the ISP renewal task — core §8; step 2 §3; recharge-to-isp-renewal
  step 8 §3 (sibling).
- Router outage detection reads Netbox pings and keeps per-CSP Outage lists; IVR Outage stage still raises a
  half-record — step 1 §2.
- SR OS: INV-SR-01, -02, -09, -10, -11; §2.4 ops may log, not classify; §3 P8; §7.3 verification values; §7.8
  communication states.

### Files read (P3)

As for P1 (all read once for this run); for P3 specifically: core §1–§9; actions (Customer, Wiom CX team); lifecycles
(Service task, Legacy service record, Chat session, IVR PIN, Measures and clocks); steps 2, 1 (router), 7 (router:
what the customer can see; reopen), 5 (the gap: whether anyone holds the case at day two); folder terminology (helpline
call flow, high-pain routing, Outage check); recharge-to-isp-renewal (sibling) `00-core.md` §8 and step 8 §1–§3;
Customer OS Principles; Customer Persona; Company Context; Strategic Tradeoffs; SR OS (all).

---

## Questions for a person, and what the implementation stage must confirm

**P1.** Person: should a "restored before visit" close count in the CSP's resolution timeliness like a fix (Quality
OS's owner)? Must a visit prove presence at the home, or is the customer's code enough? Is a message per close an
acceptable running cost? Implementation: whether the install task's task completion handshake (happy code) exists in
TAS and the Technician App and can be reused; which service serves the last-ping route; what the Connection Validation
Service checks; whether the CSP drilldown's timeline already shows resolver and check result.

**P2.** Person: which team is the platform executor, and what it may do on a CSP-side fault (core §9; SR OS OI-SR-05)?
Should the breach signal be turned on, and when is that announced to CSPs (Quality OS's owner)? Implementation: the
production values of the task and callback scheduler settings, hand-off limit and first-response window; TAS's missing
outbox listener for first response; an identity check on the timer routes (ISS-SERVICE-02).

**P3.** Person: which channel reaches a customer without home internet (text, WhatsApp, voice), and may the IVR read a
case's state to the registered number? Implementation: the IVR stages' queue data and half-record titles; what the
newer record service does with repeat half-records; what a PAUSED connection does to service (recharge-to-isp-renewal
unknown).
