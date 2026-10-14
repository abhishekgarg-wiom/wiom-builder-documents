# Round 1 answers: netbox-recovery

Solver round 1, 2026-10-15. Problems N1 to N3 in `r1-problems.md` are answered here as P1 to P3. Paths below are
relative to `context/` unless written in full. "Folder" means `04-workflow-context/netbox-recovery/`. Sibling folders
were read from the frozen copy at commit 2b9692b.

---

## P1. The Technician who can't get the Netbox: refusal, "someone already took it", "it's broken and not ours"

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "The pickup task will just sit against my name as unfinished" | **True, and worse than the Technician thinks.** The Technician App has no action that gives a pickup up in any state; the report-unable dialog never opens (01-actions.md, Technician: "Technician App: open a named pickup", ISS-NBREC-261 (Medium)). The task stays in Pickup task: PENDING_PICKUP or IN_PROGRESS until the owner acts, a rescue, a custody scan, a warehouse return or the timed loss (step 02 §2 "Let it sit"). But it sits against no *record* of theirs: no money record names a member (core §2), and lateness touches no quality or allocation record (step 02 §5, `inferred`). |
| "No one above me can tell the problem was the customer refusing" | **True.** The Technician has nowhere to record it. The owner can choose "customer refused" as one of five report-unable reasons, but the reason changes nothing (step 03 §3 "Who pays the charge") and Wiom Ops never sees it (01-actions.md, CSP owner: "CSP app: report unable"; Wiom Ops: "Wiom Hub: browse pickups": "no report-unable reason; no queue"). The owner's pickup list never says who a pickup is named to, and the updates list names the current assignee, not who acted (ISS-NBREC-98 (Low)). |
| "They stopped paying, so I was sent" | Consistent: the day-15 lapse check raises the pickup (step 01 §2 diagram B). The customer is never told whether or when a CSP is coming (core §7.11; 01-actions.md, Customer: "Customer app: ask for a return" and "Messages: let the plan lapse"). |
| "Someone already took it" / "it's broken and not ours to give back" | **Often literally true in this system.** The folder shows at least five ways a pickup task names a Netbox that is no longer at that home, or is not the one there: (1) a Wiom Hub change-device swap leaves custody on the removed Netbox, so the pickup names the one staff or the CSP already took away, and the Netbox at the home is the replacement (ISS-SERVICE-65 (Critical), step 01 §5 "Which Netbox the pickup names"; service-task-to-resolution step 06 §2 "Wiom Hub swap"); (2) a deactivation start fails a live app swap and sends the old Netbox, which the CSP already holds, into recovery (ISS-SERVICE-42 (Critical)); (3) the customer self-dropped and the CSP took CSP app: accept a self-drop, which leaves the pickup task open until a warehouse return (ISS-NBREC-09 (High); 02-lifecycles.md, Netbox custody: CUSTOMER_RECOVERY_PENDING → RETRIEVAL_PENDING "the pickup task stays open"); (4) the legacy pickup chain runs beside TAS, with its own task and photo review, live state UNKNOWN, and "who collects returns" is UNKNOWN (core §9); (5) a Netbox already deployed can be installed at a second home, so custody's connection link can point at the wrong home (ISS-INSTALL-07, step 01 §6). "Broken" fits (1) and (2): those swaps exist because the old Netbox was faulty. |

So the problem is real, and the Technician's account is likely right more often than the system can know. A
design that treats every failed visit as a CSP failure, or every refusal as the customer's fault, would be wrong in
both directions.

### Q1. Where does this problem live?

- **Step:** step 3, Visit and scan (`steps/03-field-recovery.md`), at the moment a visit ends with no Netbox in
  hand. Upstream, step 1 decides which Netbox the task names and step 2 decides who holds the task.
- **Actor and action:** the Technician, in the Technician App, on a pickup named to them. The action they need,
  "this visit failed, and here is why", does not exist for them (01-actions.md, Technician). The nearest action is
  the owner's CSP app: report unable (01-actions.md, CSP owner), which the CSP app also hides on a pickup named to
  a member (ISS-NBREC-93 (Medium) covers the overdue case; "not on a pickup named to a member").
- **Records:** Pickup task (TAS), which has no state for "visited, not handed over" (02-lifecycles.md, Pickup task:
  PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING, COMPLETED, CANCELLED, FAILED); Netbox custody (Asset Custody OS),
  where the only outcome of giving up is Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST with loss reason not
  recovered from customer (02-lifecycles.md, Netbox custody); and CSP due (Payment Settlement OS), which a Path B
  charge creates (step 06 §2).

### Q2. Why does it happen?

1. **No outcome exists between "recovered" and "lost".** The pickup task can only complete (a scan or photos of a
   Netbox in hand), be cancelled by report unable (which makes the Netbox LOST at once), be cancelled by a rescue,
   or fail at the loss deadline (02-lifecycles.md, Pickup task). A refusal at the door has no record of its own.
2. **Giving up is a money event, not an information event.** Report unable is an immediate ₹200 Path B charge on
   the recorded holder, whatever the reason chosen, and no Wiom team takes over, though the sheet says "Pickup
   ticket will be removed from you and Wiom will handle it" (core §7.7; 01-actions.md, CSP owner: "CSP app: report
   unable", ISS-NBREC-05 (High)). So the owner has a reason *not* to report a refusal: waiting costs nothing unless
   the timed loss runs (core §7.4), and the timed loss charges the same Path B anyway (step 06 §2).
3. **The Technician is cut out of the only exit.** Nothing in the Technician App opens report unable
   (ISS-NBREC-261 (Medium)); the CSP app hides it on a pickup named to a member (01-actions.md, CSP owner: "CSP app:
   report unable", Offered when). Taking a pickup back sends no push (01-actions.md, CSP owner: "CSP app: name a
   member").
4. **Nothing escalates at the deadline.** The pickup deadline moves nothing; badges arm only while TAS's scheduler
   flag is on (off by code default); nothing gives the Wiom Ops team a queue or an alert (core §7.3, §7.11; step 02
   §3 "Two clocks"; 02-lifecycles.md, Measures and clocks).
5. **The task can name a Netbox that is not at the home** (the five causes above; step 01 §5 and §6). Nothing
   checks, before a visit, that the named Netbox is still serving that connection.
6. **The customer is not prepared for the visit.** The customer is never told a CSP is coming, or when, and the
   refund is released only by a legacy close with resolution picked, not by the Netbox coming back (01-actions.md,
   Customer: "Customer app: open the pickup summary"; step 07 §1). A customer who has been told nothing about the
   refund has a reason to refuse until they see it. The Customer Closure OS names exactly this (§5.5, the D-007C
   filter: a refusal conditioned on an unmet Wiom obligation is not a customer refusal).

### Q4. What else moves if I change it?

- **Money (step 06):** any new outcome that does not move the Netbox to LOST does not create a Path B due. Anything
  that does create one runs into the Security Deposit, top-up requests and Netbox credit (02-lifecycles.md,
  Measures and clocks; step 06 §3 "Top-up").
- **The loss deadline:** Asset Custody OS's loss sweep is global and runs on every Netbox past its deadline (core
  §7.3; step 02 §3 "Blocked pickup"). A "refused" outcome that leaves the Netbox in CUSTOMER_RECOVERY_PENDING would
  still be swept to LOST and charged Path B at the deadline unless the design says what the clock does.
- **The customer side (step 07, step 01):** the customer security deposit order and the legacy pickup record stay
  OPEN while the Netbox is not recovered; the late fee can step up on lapse orders (step 07 §3, though ISS-NBREC-252
  says step-ups likely never land). A Wiom contact with the customer touches the message orchestrator (step 07 §5
  "Messages").
- **Other workflows:** service-task-to-resolution (the Wiom Hub and app swaps that make "already taken" true; its
  core §8 "Shared netbox-recovery" row); `task-delegation` (naming, taking back; core §8); the Unified Attention
  Framework banners that count pickups (step 02 §3 "Home screen"). Cross-workflow effects beyond those two folders
  are unchecked: the interdependence context is not built (`03-interdependence-context/README.md`).

### Q10. Is this the right place to intervene?

The symptom shows at the door (step 3) but has three sources: a missing outcome in step 3 (no way to record a failed
visit), a rule in step 6 (report unable is priced as a loss whatever the reason), and upstream causes in steps 1 and
7 (the task names the wrong Netbox; the customer was never told a visit or a refund was coming). Read through
`01-solution-context/10-Wiom-Systems-Thinking.md` §2, this is an **information-flow** failure ("nobody reacts to
something plainly visible": the Technician knows, the system doesn't) layered on a **rules** failure (everyone
follows the rules and the CSP is charged for a customer's act). Adding only a "refused" button (information) without
changing what happens next would make the refusal visible and leave it costing the CSP, so the rule has to move too.
The upstream causes are worth removing rather than handling at the door: a visit to a home whose Netbox was already
swapped out should not be dispatched at all.

### Q3. What can change, and what can't?

Sources: `00-global-context/00-Wiom-Company-Context.md` §5, §7; `00-global-context/02-Wiom-Strategic-Tradeoffs.md`
§2, §9; `01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md` §5 P4, P6, P8, §7 E2, S1, §11;
`01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md` §3 C4, §5 P4, §9; and, for the record the design changes
(Netbox custody and its loss), `02-os-context/01-csp-os/Asset_Custody_OS_v2.md`.

- **Can't change:** the customer belongs to Wiom (Company Context §7; Tradeoffs §2), so the CSP must not be made the
  party that persuades, negotiates with or chases the customer to hand the Netbox over (CSP principles F2: "they
  never enforce payment", S1: never left standing powerless in front of a customer). Asset Custody OS is the single
  writer of custody truth and observes rather than punishes (Asset Custody OS §1 one-line lock, INV-ACO-01,
  INV-ACO-04). A pickup task does not auto-close (INV-ACO-REC-08). Not-recovered-from-customer is a liability
  distinct from CSP custody loss (INV-ACO-REC-06).
- **Can change:** what TAS offers a Technician, what reasons a failed visit records and who sees them, and when (or
  whether) a failed visit becomes LOST. The Asset Custody OS's pending CSP Bounded Agent amendment already proposes a
  route for CSP-reported field reality, adjudicated, with Asset Custody OS still the only writer (§1 PENDING, §4.4
  Custody Reconciliation Service, INV-ACO-AGENT-01, INV-ACO-OWN-CSP-01). A design here should fit that shape, not
  invent a parallel one.
- **Tension to take to a person:** CSP principle P4 ("risk follows control": a design that moves exposure onto a CSP
  for something they cannot influence has broken it) says a verified customer refusal should not cost the CSP ₹200.
  But the Path B charge for not recovered from customer is a deliberate pending policy: Payment Settlement OS §4.4
  cites the Compensation OS amendment's INV-CS-SD-05, "regardless of CSP effort". Customer principle C4 and the
  Customer Closure OS (§5.5) also say a refusal must be evidenced, not asserted. Whether a *verified* refusal is
  charged to the CSP is a policy decision for the owner of Compensation OS; this design does not settle it, and
  flags it.
- **Divergence from the OS:** the folder shows the code charging report unable at once on the recorded holder, who
  may not be the task's CSP (ISS-NBREC-254), with no reason captured downstream. The Customer Closure OS expects a
  mandatory structured `non_recovery_reason` on every non-recovery and a filter before CUSTOMER_REFUSED is set
  (§5.5, INV-EXIT-06, INV-EXIT-28). Nothing in the folder writes such a reason, so the code diverges from the OS here.

### Q5. What's already broken or unknown nearby?

Hazards the design must not rely on, extend or expose (step 03 §6, step 02 §6, step 06 §6):
- ISS-NBREC-18, ISS-NBREC-19, ISS-NBREC-63: TAS checks only a CSP id taken from the request path; no permission
  check; any member can act on a pickup named to another. **A new Technician outcome must be checked at the CSP
  gateway against the signed-in member and the task's named member, bound to the token**, or any CSP could file
  "refused" on any pickup.
- ISS-NBREC-254: charges go to the recorded holder, not the task's CSP. The design must not read a failed visit as
  the charged CSP's act.
- ISS-NBREC-11: the Blocked pickup correction reopens a LOST Netbox without reversing the charge. The design must
  not use "make it LOST, then reopen" as its way of pausing.
- ISS-NBREC-05 (High): report unable promises Wiom takes over and nobody does. The new outcome must not repeat that
  promise unless a named Wiom queue exists.
- ISS-SERVICE-65 (Critical) and ISS-SERVICE-42 (Critical): custody can name the wrong Netbox after a swap. The
  design must not trust custody alone to say which Netbox is at the home.
- Unknowns: whether the legacy task chain still dispatches anyone (core §9); who collects returns (step 08 §7); how
  often the label check rejects a right Netbox (step 03 §7).

### Options

**Option A. Remove a step: drop "report unable" as a CSP money action, and merge every non-recovery into one
Wiom-owned decision at the loss deadline.** The CSP app and Technician App stop pricing a give-up; any failed
visit just records an outcome and the pickup runs on to the loss deadline, where Wiom (not the CSP) decides the
non-recovery reason and the charge. *For:* one path to LOST instead of two; removes the incentive to sit on a
refusal. *Against:* the CSP waits the whole window with an open card and no way to close it, which is the
Technician's complaint; and the loss sweep today classifies nothing (core §7.3).

**Option B. Intervene earlier in the journey (steps 1 and 7): don't send a visit that is bound to fail.** Before
the pickup task is offered, check that the named Netbox is the one serving the connection (the Netbox remote
service's mapping, the inventory system's swap audit, any accepted self-drop or warehouse return on it), and tell
the customer before the visit that a CSP is coming, what refund they will get and how to self-drop (the Customer
Closure OS's announced pickup and Stage 2 refund-provisioned commitment, §5.11, INV-EXIT-16). *For:* removes the
"already taken" and the "show me my refund first" refusals at the source. *Against:* does nothing for a customer
who still refuses, and leaves the Technician with no way to record a failed visit.

**Option C. Add a visit-outcome record at step 3, open to the named Technician, that hands the pickup back without a
loss and routes it by reason.** The Technician (and owner, and Admin) can record "visited, not handed over" with
one of a few fixed reasons (customer refused; customer says it was already collected; customer says this Netbox is
not theirs or is broken; nobody home), with the visit time and place captured by the app. Each reason routes:
"already collected" and "not theirs" go to a system check against swap, self-drop, warehouse and legacy records;
"refused" goes to Wiom to contact the customer; "nobody home" stays with the CSP for another visit. No outcome makes
the Netbox LOST by itself.

**Option D. Keep today's flow; just open report unable to the Technician and show its reason to Wiom Ops.** Cheap,
but every refusal becomes an immediate ₹200 charge on the CSP, now at the Technician's hand, with nobody acting on
the reason. It fixes the Technician's visibility and makes the CSP's money problem worse.

### Recommendation: Option C, with Option B's pre-visit check for the "already taken" causes

**Rules and states.**
- A new field outcome on the pickup task (TAS): *visit failed*, with a fixed reason list and the visit's time and
  place. It is recorded from the Technician App or CSP app by the member the pickup is named to (or the owner or an
  Admin), checked at the CSP gateway against the signed-in member. Recording it does **not** move Netbox custody and
  does not create a CSP due.
- The pickup stops being the CSP's to act on for the reasons Wiom must handle ("refused", "already collected", "not
  theirs or broken"): it shows on the CSP's list as "with Wiom", with the reason, not as overdue. "Nobody home" keeps
  it with the CSP.
- **"Already collected" and "not theirs or broken"** trigger a reconciliation check, before anyone is charged, against
  the records that make the claim true today: a Wiom Hub swap on that customer (inventory system's swap audit), a
  failed app swap, an accepted self-drop or warehouse return on the named Netbox, a legacy record closed as picked,
  and the Netbox remote service's current mapping for the connection. A match corrects the pickup (re-aims it at the
  Netbox actually at the home, or closes it as already recovered) through Asset Custody OS, which stays the only
  writer. This is the Custody Reconciliation Service shape the Asset Custody OS amendment already proposes (§4.4).
- **"Refused"** goes to the Customer Closure OS's custody-dispute and non-recovery path (§5.2, §5.5, §10.2): Wiom
  contacts the customer, first checks whether Wiom owed something (was the visit announced, was the refund amount
  shown: the D-007C filter), and either re-arranges the visit or sets the non-recovery reason with evidence. The CSP
  is told the outcome.
- **The loss clock:** while the pickup is "with Wiom", the loss sweep must not turn it LOST on the CSP's account.
  Either the sweep skips pickups held by Wiom, or the loss it records carries the Wiom-set non-recovery reason. Which
  CSP pays what for a verified refusal is the open policy question in Q3.

**Information flow.**
- The Technician sees "Recorded: customer refused. This pickup is now with Wiom." and the pickup leaves their open
  work. The owner sees the same, with who recorded it.
- Wiom Ops (or the team that owns Customer Closure OS's dispute adjudication) gets the reason in a list it can work,
  with the visit's time and place. The Wiom Hub pickups list today shows no reason and no queue (01-actions.md, Wiom
  Ops user), so this is a new view, not an existing one.
- The customer is told before any visit (Option B part) and, after a refusal is recorded, contacted by Wiom, not by
  the CSP.

**Money.** No charge on a failed-visit outcome. Today's report unable stays for the CSP who genuinely cannot do the
job (the CSP's own choice to give up), but its sheet must stop promising that Wiom takes over unless the routing
above exists for it.

**Who does what.** Technician: records what happened. CSP owner: sees it, re-visits "nobody home" cases. Wiom: owns
customer contact, reconciliation and the non-recovery decision. Asset Custody OS: writes any custody correction.

**What else moves (Q4).** TAS's pickup task gains a recorded outcome and a "held by Wiom" condition; Asset Custody
OS's loss sweep must respect it; Customer Closure OS's non-recovery reason gets a real input; the customer security
deposit order and legacy record are untouched until the custody outcome settles; the CSP's money changes only by not
being charged for a failed visit. The swap fix itself belongs to service-task-to-resolution (ISS-SERVICE-65): this
design only catches its effect at the door.

**Cost and shifted burden (Q7).** Build: one new outcome in two apps and TAS, a gateway member check, a reconciliation
check that reads four existing record sources, a list for the Wiom team, a change to the loss sweep. Running cost:
Wiom now owns customer contact on refusals, which today nobody does, so headcount appears where the system had
silently charged the CSP instead. That is honest (Tradeoffs §5, §9 ask for automation, and the reconciliation check is
automatable; the customer contact can start as an automated message plus a call only on no reply). The burden moves
off the CSP and Technician (fewer wasted visits, no charge for the customer's act) and onto Wiom, where P4 says it
belongs. Rough judgement: worth it, because today's alternative is the CSP paying ₹200 or sitting on an open card for
something it does not control, which fails the CSP gate test 3 and 4 (CSP principles §2) and S1.

**Cases outside the normal path (Q8).**
- *False claims to skip a visit:* a Technician records "refused" without visiting. Guard: the app captures time and
  place at recording; Wiom's customer contact verifies; repeated unverified outcomes become a weekly pattern signal,
  never a single-event penalty (CSP principles P6).
- *Another CSP files the outcome:* blocked only if the new action checks the token's member against the task
  (ISS-NBREC-18, -63).
- *Customer says "already collected" falsely:* the reconciliation check finds no supporting record; the pickup goes to
  Wiom's customer contact like a refusal.
- *Reconciliation finds the Netbox at another home (ISS-INSTALL-07) or in the CSP's own stock after a failed swap:*
  re-aim the pickup or close it; an implementation-stage question is how Asset Custody OS writes that correction
  without a new illegal move.
- *Customer recharges while the pickup is with Wiom:* the rescue cancels the task as today (02-lifecycles.md, Pickup task: → CANCELLED, reason rescued); the Wiom case
  must close with it.
- *Loss deadline passes while Wiom has not acted:* the design must say what happens; default should favour the CSP
  (not charged) and raise the case, not quietly sweep it.
- *Partial completion:* outcome recorded, reconciliation call fails. The pickup must stay "with Wiom" and the failure
  be visible to the Wiom team, not silently revert to the CSP.

**Issues it touches and how it avoids leaning on them (Q5).** It adds a member check at the gateway rather than
trusting TAS's path id (ISS-NBREC-18, -19, -63); it never uses LOST-then-reopen (ISS-NBREC-11); it doesn't read the
holder as the actor (ISS-NBREC-254); it checks swap and self-drop records rather than trusting custody
(ISS-SERVICE-65, -42; ISS-NBREC-09); it doesn't re-promise a Wiom takeover without a queue (ISS-NBREC-05).

### Known and assumed (Q9)

**The assumption that could overturn it:** that a large share of failed visits are refusals or "already taken"
cases rather than CSPs not going at all. If most open pickups are simply never visited, a "refused" button mainly
becomes a way to hand work to Wiom, and the better design is Option A's single Wiom-owned decision plus a working
deadline escalation.

Data queries (no data access in this round; to run through the data connector):
1. Report unable by reason: count of Pickup task: → CANCELLED with cancel reason CSP reported unable, by the five
   report-unable reasons, by month, and the share later rescued (custody back to DEPLOYED) or later scanned found.
2. Pickups named to a Technician that end FAILED (timed loss) or stay open past the deadline, against pickups worked
   by the owner: share and median days open.
3. "Already taken" causes: pickup tasks whose named Netbox (a) appears as the old Netbox in the inventory system's
   swap audit before the recovery start, (b) went Netbox custody: → RETRIEVAL_PENDING by accept a self-drop while the
   task stayed open, (c) had its legacy pickup record closed as picked before the task closed, or (d) is not the
   Netbox the Netbox remote service maps to the connection at recovery start.
4. Whether the customer was told: share of lapse pickups where a message about the pickup went out before the task
   opened (message orchestrator logs), and refusal rate where it did against where it didn't.
5. Scan-attempt logs (CSP app only, step 03 §7) on tasks later reported unable: did a visit happen at all.

Known: the mechanisms above are code facts from the folder. Assumed: that Technicians visit before giving up; that
refusals are frequent enough to matter (the Customer Closure OS's own "buildability evidence" in §1 cites operating
data on silent and unrecovered devices, but those are not figures this answer may state or rely on).

**Questions for a person.** Should a verified customer refusal cost the CSP the Path B charge (CSP principle P4
against the pending INV-CS-SD-05)? Which Wiom team owns refusal follow-up and Customer Closure OS's dispute
adjudication? **For the implementation stage to confirm in code:** whether TAS can hold a "held by Wiom" condition on
an open task without a new state; whether the loss sweep can skip such tasks; how Asset Custody OS would write a
re-aim to a different Netbox; whether the legacy task chain still dispatches collectors.

### FACTS RELIED ON (P1)

1. The Technician App offers no way to give a pickup up; the report-unable dialog never opens. (01-actions.md,
   Technician, "Technician App: open a named pickup"; step 03 §2 business branches; ISS-NBREC-261.)
2. The CSP app hides report unable on a pickup named to a member and on an overdue in-progress one. (01-actions.md,
   CSP owner, "CSP app: report unable", Offered when.)
3. Report unable makes Pickup task: PENDING_PICKUP, IN_PROGRESS → CANCELLED and Netbox custody:
   CUSTOMER_RECOVERY_PENDING → LOST at once, with a ₹200 Path B charge on the recorded holder whatever the reason.
   (02-lifecycles.md, Pickup task and Netbox custody rows; step 03 §3 "Who pays the charge"; step 06 §3 "Path B
   price"; core §7.7.)
4. The report-unable sheet says Wiom will handle it; no Wiom team takes over; Wiom Ops never sees the reason.
   (01-actions.md, CSP owner, "CSP app: report unable"; ISS-NBREC-05.)
5. Wiom Hub's pickups list has no report-unable reason, no queue, no tool to reassign or take over. (01-actions.md,
   Wiom Ops user, "Wiom Hub: browse pickups".)
6. At the pickup deadline nothing escalates; badge timers need TAS's scheduler flag, off by code default. (core §7.3;
   step 02 §2 "Let it sit", §3 "Two clocks".)
7. The loss sweep is global, runs on Asset Custody OS's scheduler flag (on by code default), and moves every Netbox
   past the loss deadline to LOST with Path B. (core §7.3; step 02 §3; step 06 §4 levers.)
8. No money record names a member; lateness touches no quality or allocation record (`inferred`). (core §2; step 02
   §5.)
9. The pickup's updates list names the current assignee, not who acted; pickup list rows never say who it's named
   to. (01-actions.md, CSP owner, "CSP app: open the pickup" and "open the pickup list"; ISS-NBREC-98.)
10. A Wiom Hub change-device swap never tells Asset Custody OS, so a later pickup names the removed Netbox.
    (step 01 §5; 01-actions.md, Wiom Hub user with customer permissions; service-task-to-resolution step 06 §2;
    ISS-SERVICE-65.)
11. A deactivation start fails a live app swap and sends the old Netbox into recovery. (step 01 §6; service-task-to-
    resolution step 06 §2; ISS-SERVICE-42.)
12. Accept a self-drop moves custody to RETRIEVAL_PENDING and leaves the pickup task open until a warehouse return.
    (02-lifecycles.md, Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → RETRIEVAL_PENDING;
    01-actions.md, "CSP app: accept a self-drop"; ISS-NBREC-09.)
13. The legacy pickup chain runs beside TAS, live state UNKNOWN; who collects returns is UNKNOWN. (core §9; step 08
    §7.)
14. The customer is never told whether a CSP is coming or when; the refund is released only by a legacy close with
    resolution picked. (core §7.10, §7.11; 01-actions.md, Customer; step 07 §1.)
15. The task's CSP comes from the connection and is never compared with the holder. (step 01 §3 "Which CSP";
    ISS-NBREC-254.)
16. TAS checks only a path CSP id; no named-permission check; any member can act on another's pickup. (step 02 §3
    "Who may act", §6; ISS-NBREC-18, -19, -63.)
17. The Blocked pickup correction reopens a LOST Netbox without reversing the charge. (step 02 §6; ISS-NBREC-11.)
18. The pickup task has no state between open and recovered, cancelled or failed. (02-lifecycles.md, Pickup task.)

### Files read (P1)

Guide: `04-workflow-context/USING-WORKFLOW-CONTEXT.md`. Folder: `00-core.md` (all); `01-actions.md` (all sections;
Technician, CSP owner, Wiom Ops user, Customer used here); `02-lifecycles.md` (Netbox custody, Carry fee, Pickup task,
Photo check, Pickup badge, Measures and clocks); steps 03 and 02 (router: Technician row "a Technician can't hand a
pickup back", steps 3, 2), step 06 (router: CSP owner row "couldn't reach", for the charge), step 01 (gap: which
Netbox the task names, and why "already taken" can be true). Terminology: `NETBOX-RECOVERY-TERMINOLOGY.md` (searched
for Path A/B, loss reasons, report unable). Sibling (core §8 "Shared service-task-to-resolution `netbox-swap`" row):
service-task-to-resolution `00-core.md` and `steps/06-netbox-swap.md` (§1, §2 Wiom Hub swap and failed swap, §3,
§6). Global: `00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `10-Wiom-Systems-Thinking.md`,
`11-Wiom-Customer-OS-Principles-WIP.md`, `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`,
`15-Wiom-Evidence-Principles-WIP.md`, `Wiom-System-Terminology.md` §2. OS: `02-os-context/01-csp-os/Asset_Custody_OS_v2.md`
(§1 to §4, §8). The Customer Closure OS (`wiom-cust-closure-os-v3.0`) was read for P3 and is cited here only where it
names the refusal rules. Interdependence: `03-interdependence-context/README.md` (not built).

---

## P2. The CSP owner's wallet deductions: unexplained, for Netboxes not held or already handed back, with no way to stop them

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "My **wallet** keeps showing deductions tied to Netboxes" | **Partly right about where.** Two Netbox charges come out of the wallet: a **Path A** loss price (hand-back timeout, the CSP's own mark as lost, or a Wiom Ops mark lost), taken wallet first with the rest as loss excess from later credits, and **carry fee** on held stock. The **Path B** ₹200 (report unable, or the loss sweep on a Netbox never recovered from the customer) comes from the CSP's **Security Deposit**, never the wallet (step 06 §3 "Collection"; core §7.8). The CSP app blurs the two: a Netbox charged Path B shows "marked lost" with no amount, no date and no Security Deposit wording, so it reads like a wallet loss still pending (01-actions.md, CSP owner, "CSP app: open a Netbox's detail", ISS-NBREC-264 (High)). |
| "Nothing explaining **which** Netbox it's for" | **Not quite.** Each collection run sends one deduction push per path, whose link opens a breakdown with one row per Netbox: its identifier and amount (01-actions.md, "CSP app: open a deduction breakdown"). What is missing is everything else: the rows carry no pickup task, no loss reason and no date, so the CSP cannot tell which pickup or which day a charge came from. The deduction breakdown is reached only from the push. |
| "The amount is just there, already subtracted" | **Mostly true.** The daily deduction notice ("Money will be deducted on {date}") is behind a remote flag, off by code default (01-actions.md, "CSP app: see the daily deduction notice"). The Netbox tab's "about to be deducted" money lines show only when the server allows pending deductions to be shown (01-actions.md, "CSP app: open the Netbox tab"). The upcoming-charge list shows only dues collecting on the next date (01-actions.md, "CSP app: check the wallet and dues"). After a hand-back timeout the CSP "hears nothing until the deduction posts" (step 08 §2). A Path A loss does show its deduction date and amount on that Netbox's detail while pending, but only if the CSP opens it. |
| "Netboxes I don't even remember still holding" | **Plausible, from several code paths.** (1) The pickup task goes to the connection's CSP, but charges and carry fee go to the Netbox's *recorded holder*, and the two can differ (step 01 §3 "Which CSP", ISS-NBREC-254), most likely from migration loads (`inferred`). (2) Any CSP can report unable on another CSP's pickup, charging the victim (step 06 §6, ISS-NBREC-18). (3) After a scan, the Netbox lands in the holder's stock, with its carry fee, while the payout goes to whoever confirmed (step 03 §3 "Who holds it after a scan"). (4) A Wiom Hub swap leaves custody showing the new Netbox in the CSP's stock while it actually serves a home (ISS-SERVICE-65 (Critical); service-task-to-resolution step 06 §2), so stock the CSP doesn't have can sit on its books (whether it then accrues carry fee is `inferred`: carry fee runs on IDLE and CUSTODIED stock, service-task-to-resolution step 06 §3 "Custody"). |
| "Ones I'm sure I already handed back" | **Plausible, and the system cannot tell.** (1) A CSP return (or an accepted self-drop, or a carry-fee cap recall) puts the Netbox in RETRIEVAL_PENDING, but nothing schedules a collection or names a collector; the hand-back sweep reads state and start date alone, so a slow collection becomes Netbox custody: RETRIEVAL_PENDING → LOST and a Path A charge (step 08 §3 "Hand-back timeout"; 01-actions.md, "CSP app: return this Netbox"). (2) A Netbox physically handed over can still time out: a failed hand-off between the inventory system, the bridge service and Asset Custody OS is logged and dropped (ISS-NBREC-79). (3) A warehouse return after the loss reverses nothing (core §7.8; step 08 §3 "Money"; step 08 §4 "No charge reversal on return"). (4) The date the CSP is shown for a return is 7 days after hand-back started (CSP gateway code default), not the loss date (01-actions.md, "CSP app: return this Netbox"). |
| "Could keep happening every week" | **True for carry fee and repeated runs.** Carry fee charges on each charge date while a Netbox sits in stock, until the cap, then recalls the Netbox into hand-back, which can then time out into a Path A loss (02-lifecycles.md, Carry fee; step 08 §2). Loss dues collect on each collection date; a Path B due with the deposit short rolls to the next date (step 06 §2). |
| "No way to know if it's correct, let alone stop it" | **True.** No CSP-platform code writes DISPUTED_PENDING_REVIEW; a due in MANUAL_REVIEW_REQUIRED has no tool and no alert; the Wiom Finance team corrects money by hand outside the workflow (02-lifecycles.md, CSP due; 01-actions.md, Wiom Finance team). The only CSP-side ways to stop or reverse a Netbox charge are: scan a LOST Netbox back ("I found it", which reverses with no Wiom check, ISS-NBREC-87 (High)); a rescue or reinstall; or, for carry fee, returning the Netbox, which starts the hand-back clock that causes (1) above. |

### Q1. Where does this problem live?

- **Steps:** step 6, CSP payout and charges (`steps/06-csp-money.md`), where dues are created and collected; step 8
  (`steps/08-after-recovery.md`), where carry fee runs, hand-back times out and warehouse returns land; step 3,
  where report unable and scans set who holds and who pays.
- **Actor and interfaces:** the CSP owner (and Admin, who acts on the owner's money: 01-actions.md, Admin), on the
  CSP app's wallet, deduction breakdown, Netbox tab and Netbox detail (01-actions.md, CSP owner).
- **Records:** CSP due (Payment Settlement OS), the stored charge; Netbox custody and Carry fee (Asset Custody OS),
  the facts the charge rests on (state, holder, loss reason, hand-back start); the loss price (Compensation OS).

### Q2. Why does it happen?

1. **Charges fire from clocks and stored state, not from evidence of fault.** The hand-back sweep reads state and
   start date alone (step 08 §3); the loss sweep takes every Netbox past its loss deadline (core §7.3); report
   unable charges whatever the reason (core §7.7). Nothing checks the warehouse before a timeout charge (ISS-NBREC-79)
   or the holder before a report-unable charge (ISS-NBREC-254).
2. **The custody record the charge rests on can be wrong.** Holder and task CSP can disagree (step 01 §3); a Wiom Hub
   swap never reaches custody (ISS-SERVICE-65); a third-party warehouse return pays the holder (ISS-NBREC-13). So a
   correct calculation on a wrong record charges the wrong CSP.
3. **Wiom controls the collection but the CSP carries its delay.** Nothing schedules a collector after a CSP
   return; who collects is UNKNOWN (step 08 §2, §7). The CSP has to return a Netbox to stop carry fee, and returning
   it starts the clock that can cost it Path A.
4. **The CSP sees amounts without causes.** Breakdown rows carry no reason or date (01-actions.md, "open a deduction
   breakdown"); Path B charges are shown as a pending wallet loss (ISS-NBREC-264); every Netbox history line except
   "reported lost" shows a raw reason code (01-actions.md, "open a Netbox's detail"); the daily notice is off by
   code default; no push comes for a hand-back loss until the deduction.
5. **There is no contest route.** DISPUTED_PENDING_REVIEW is never written; MANUAL_REVIEW_REQUIRED is a dead end with
   no alert (02-lifecycles.md, CSP due). The one self-service reversal (custody scan) reverses without any Wiom check
   and refunds the newest due for the Netbox, any CSP or kind (ISS-NBREC-16, ISS-NBREC-87), so it cannot be the
   basis of a contest route.
6. **A late return is never credited.** A warehouse return of a LOST Netbox reverses nothing (core §7.8), so a CSP
   who did hand it back, late or into a dropped message, stays charged.

### Q4. What else moves if I change it?

- **Payment Settlement OS:** collection order (Path A before Path B), loss excess, Security Deposit top-ups, Netbox
  credit (ordering room), exit settlement (step 06 §3; core §8 "Out reconciliation-settlement, exit-settlement,
  csp-wallet-withdrawal, sd-top-up"). Holding a contested due changes the deposit and ordering room the CSP sees.
- **Asset Custody OS:** the hand-back sweep, the loss sweep, the warehouse return handler and its anomaly flags
  (step 08 §3 "Disposition and flags": nothing reads the flags today).
- **Compensation OS:** loss pricing (Path A, Path B) and the recovery payout; a reversal of a priced loss.
- **Other workflows:** `netbox-warehouse-return` (who collects, the return log), `carry-fee-accrual`,
  `device-loss-liability` (core §8; no folders), service-task-to-resolution (the Wiom Hub swap that leaves custody
  wrong), exit (an exiting CSP's dues are released without netting, ISS-NBREC-52). Cross-workflow effects outside
  service-task-to-resolution are unchecked: the interdependence context is not built.

### Q10. Is this the right place to intervene?

The symptom shows on the wallet (step 6), but most wrong charges start upstream: in step 8, where a hand-back times
out with no collection scheduled and a late return reverses nothing, and in the custody record itself (step 1's
holder split, the Wiom Hub swap). By `10-Wiom-Systems-Thinking.md` §2 this is "someone acts against their own
interest because they cannot see the consequence" (**information flows**: the CSP can't see why or when) together
with "everyone follows the rules and the outcome is still wrong" (**rules**: the charge rule reads a clock where it
should read evidence). The "one that governs the rest" in that file applies too: the Wiom Finance team's hand
adjustment batch is the repeated manual effort that marks the missing loop (a contest route). Fixing only the display
would make wrong charges legible but leave them wrong; fixing only the records would take months and leave the CSP
blind meanwhile. So the design has two parts: explain and contest at step 6, and stop the clearest wrong charge (the
hand-back timeout on a Netbox Wiom has or never collected) at step 8.

### Q3. What can change, and what can't?

Sources: `00-Wiom-Company-Context.md` §4 (Financial), §5; `02-Wiom-Strategic-Tradeoffs.md` §7, §8;
`12-Wiom-CSP-OS-Principles-WIP.md` §4, §5 (P4, P6, P8, P9), §7 (E1, E2, E3, S3), §11; `13-CSP-Persona.md` §3, §6;
and the OS that owns the record changed, `02-os-context/01-csp-os/Payment_Settlement_OS_v4.md`.

- **Can't change:** Payment Settlement OS moves money and does not decide it; it applies no discretionary
  corrections and never writes back to Compensation OS (§1 one-line lock, §2 Does NOT, §7 write-back prohibition).
  So the *decision* that a charge was wrong must come from upstream (Asset Custody OS's custody truth, Compensation
  OS's price), and Payment Settlement OS only holds, collects or refunds. Corrections are forward entries, never a
  rewrite (§12 rollback protocol; Asset Custody OS INV-ACO-02). The deposit is collateral (ASM-PAY-05). Neutral rules:
  the same contest route for every CSP, no case-by-case deals (Tradeoffs §7; CSP principles §8 "This one is good, can
  we make an exception. No.").
- **Must hold:** Payment Settlement OS's own primitives include E2 No Discretionary Deductions and F4 Transparency,
  and its CSP dashboard calls for liability line items at Level 2 (§3, Appendix A). CSP principles: P4 (risk follows
  control: Wiom's collection delay is not the CSP's to carry), P8 (they see their own work), E1 (nothing out of the
  blue), E2 (no panic: fail small and calmly), S3 and P9 (a listening channel is compulsory, but a contest that
  implies negotiation would be a defect; the contest must be a rule-checked correction, not a bargain).
- **Divergence from the OS to flag:** the code collects dues the CSP cannot see coming (daily notice off, no reason
  or date) and keeps no contest state in use, against Payment Settlement OS's F4 and liability-line-item dashboard.
  And Asset Custody OS's INV-ACO-08 says hand-back loss fires only after its window with no manual override: the
  design's pre-charge warehouse check is deterministic, not a manual override, but the implementation stage must
  confirm it keeps that invariant.

### Q5. What's already broken or unknown nearby?

- ISS-NBREC-16 (the scan route refunds the newest due for the Netbox, any CSP or kind): the contest route must not
  reuse it; any reversal must match CSP, Netbox and kind (step 06 §6).
- ISS-NBREC-87: the custody scan reverses with no Wiom check and sends "refund scheduled" either way. The design must
  not treat "I found it" as a contest outcome.
- ISS-NBREC-79: a dropped warehouse message lets a returned Netbox time out. The design's pre-charge check must read
  the inventory system, not custody alone.
- ISS-NBREC-13: a third-party return pays the holder. Don't treat a warehouse return as proof the CSP returned it;
  use the returner type.
- ISS-NBREC-254, ISS-NBREC-18: the charged CSP may not be the one who acted. The contest must be allowed to say "not
  my Netbox" and check holder history.
- ISS-NBREC-11: a Blocked pickup correction leaves the first charge in place; the contest check should catch a
  second Path B on the same Netbox.
- ISS-NBREC-52, ISS-NBREC-55: exit releases deposit with dues open; carry fee can land on a non-holder.
- ISS-NBREC-264 (High): the Netbox detail shows a Path B Security Deposit charge as a pending wallet loss.
- Unknowns: how many CSPs lack a go-live date (step 06 §7); who collects and which returner type the warehouse logs
  (step 08 §7); policy not set in code on whether a third-party return should clear a charge (step 06 §7).

### Options

**Option A. Remove a step: drop the hand-back sweep's automatic Path A charge.** A Netbox in RETRIEVAL_PENDING is
charged only after Wiom has a record of a failed collection attempt (or the CSP's own mark as lost), not on time
alone. *For:* removes the largest class of "I handed it back" charges at the source; the CSP stops carrying Wiom's
collection delay (P4). *Against:* needs a collection record that does not exist today (who collects is UNKNOWN), and
leaves the CSP who really keeps a Netbox uncharged until that record exists.

**Option B. Intervene at a different place: make the records right (step 1 and the Wiom Hub swap) and schedule
collection (step 8).** Carry Wiom Hub swaps into custody; reconcile holder against connection CSP; have Wiom book a
collection when a hand-back starts. *For:* the root fix for "not mine" and "handed back". *Against:* spans
service-task-to-resolution and the unmapped `netbox-warehouse-return` workflow; slow; does nothing for charges
already on wallets, and still leaves the CSP blind.

**Option C. Explain every charge before it is collected, and give the CSP one rule-checked contest route.** Each CSP
due carries, and the CSP app shows before the collection date: the Netbox, what happened (in words, not a code),
when, which pickup it came from if any, the amount and source (wallet or Security Deposit), the date it will be
taken, and the one action that would stop it. A contest ("I returned this", "I never held this", "this pickup
wasn't mine") holds that due from collection while an automatic check runs against the inventory system's return
log, the swap audit and the custody history; the result reverses it or confirms it, with the reason shown.

**Option D. Settings only: turn on the daily deduction notice and the pending-deduction display.** Cheap, uses
existing copy. But the notice's carry-fee line is the app's own projection, not a server figure, and it still names
no cause and offers no contest (01-actions.md, "see the daily deduction notice").

### Recommendation: Option C, plus the narrow step-8 rule from Option A (no timeout charge without a warehouse check, and a late warehouse return reverses the timeout charge)

**Rules and states.**
1. **Every loss due and carry-fee charge carries its cause.** Asset Custody OS already stores the loss reason, the
   holder and the dates; Compensation OS prices; Payment Settlement OS stores the due with the Netbox. The due (or the
   view the CSP app reads) must carry: loss reason or carry-fee spell, event date, the pickup task if there was one,
   who acted (where the system knows), source ledger and collection date.
2. **A contest state that is actually used.** On a CSP contest the due moves CSP due: PENDING →
   DISPUTED_PENDING_REVIEW (a state the code documents and nothing writes: 02-lifecycles.md, CSP due); collection runs
   skip it. An automatic check (upstream of Payment Settlement OS, since it does not decide money) reads: the
   inventory system's return log for that Netbox (any return after the hand-back start, by any returner type), the
   swap audit (was this Netbox swapped out by Wiom Hub), the custody history (was this CSP the holder when the loss
   was recorded, and who reported unable), and an existing due for the same Netbox and kind. Outcomes: reverse
   (CSP due: → REVERSED, refunded to its source, as a forward entry), or confirm with the reason the check found.
   A case the check cannot settle goes to a named Wiom queue with a fixed time limit, and while it waits the due is
   not collected. What happens at the time limit is a policy setting for a person to set; the CSP principles' P4 and
   the customer principle "unknown defaults to treating the customer as blameless" point toward not collecting.
3. **No hand-back timeout charge on a Netbox the warehouse has.** Before the hand-back sweep makes Netbox custody:
   RETRIEVAL_PENDING → LOST, it checks the inventory system for a received return (the guard ISS-NBREC-79 already
   asks for). And a by-CSP warehouse return of a Netbox that went LOST on a hand-back timeout reverses that Path A due
   (today: reverses nothing, core §7.8). This rule does not reverse a third-party return; whether that should clear a
   charge is the open policy question in step 06 §7.
4. Not changed: Path A and Path B prices, the collection order, cool-offs. Those are settings owned elsewhere.

**Information flow.**
- **Before collection:** a notice listing each charge due on the next collection date, with cause, Netbox, amount,
  source and date, and the one action that would stop it ("scan it if you have it", "contest if you returned it").
  Use the cool-off that already sits between a due's creation and its collection date (step 06 §3 "Collection").
- **On the Netbox detail:** fix the Path B wording so a Security Deposit charge reads as one (ISS-NBREC-264); show
  the reason in words for every loss reason, not only "reported lost".
- **On a hand-back:** show the real loss date, not the 7-day gateway date, and whether a collection is booked.
- **After a contest:** the result and its reason, in the app and a push.

**Money.** No new charges. Some charges reversed that today stand (late or dropped returns, wrong holder, swapped-out
Netboxes). Collection of contested dues waits for the check.

**Who does what.** CSP: reads, acts (scan, return) or contests. The automatic check: settles most contests from
records. A named Wiom team (Wiom Finance team or Wiom Ops; to be decided): the cases records can't settle, replacing
today's untracked hand adjustments. Payment Settlement OS: holds, collects or refunds; it decides nothing.

**What else moves (Q4).** Payment Settlement OS's collection run must skip held dues, which changes the deposit
balance and ordering room the CSP sees while a contest runs; Asset Custody OS's hand-back sweep gains a pre-check and
its warehouse handler a reversal; Compensation OS must accept a reversal of a priced Path A loss; exit settlement must
treat a held due explicitly (it nets nothing today, ISS-NBREC-52). The record fixes in Option B stay worth doing and
belong to service-task-to-resolution (the Wiom Hub swap) and `netbox-warehouse-return` (collection booking).

**Cost and shifted burden (Q7).** Build: cause fields on dues or a joined view, a pre-collection notice (the app
already has one behind a flag), a contest action, a check that reads three or four existing record sources, a
pre-check in one sweep, a reversal in one handler, and a small queue. Running: Wiom absorbs charges that were its own
records' or collectors' fault, which is the principle (P4), and the Finance team's hand work becomes a tracked queue.
The burden moves off the CSP (who today carries wrong charges and the fear in the persona: "will the earning definitely
arrive", "what if I tap the wrong thing") and onto Wiom's record-keeping. Rough judgement: clearly worth it. A CSP who
cannot tell whether money taken from them is correct fails CSP gate test 4 (standing: could they share every
consequence with a peer?) and constraints E1 and E2, whatever the amounts.

**Cases outside the normal path (Q8).**
- *Contest everything to delay collection:* the check is automatic and quick; a due the records confirm is collected
  on the next date with its reason; repeated contests the records reject become a weekly pattern signal, not a
  penalty per contest (CSP principles P6). Contests are per due, not per wallet.
- *CSP really kept the Netbox:* the check finds no return record and the holder history matches; the due is confirmed
  with that reason.
- *Contest on a Path B for a customer refusal:* routes to P1's design (Wiom-held refusal and Customer Closure OS's
  non-recovery reason); the contest check itself can't settle it from records.
- *Partial failure:* the check can't reach the inventory system. The due must stay held and the case go to the queue,
  not fall back to collection.
- *Two reversals for one Netbox:* the reversal must match CSP, Netbox and kind (ISS-NBREC-16), and a due already
  REVERSED cannot be reversed again.
- *Exit in flight:* a held due at CSP exit: S4 or S5 must be settled or explicitly carried, not released silently.
- *Admin contests on the owner's money:* allowed (operations and money-in sit with the Admin per `13-CSP-Persona.md`
  §4), but the owner sees who contested.
- *Third-party return, or a Netbox the warehouse logged under another CSP:* policy question (step 06 §7); the check
  reports it rather than deciding.

**Issues it touches and how it avoids leaning on them (Q5).** It does not use the custody scan or its reversal lookup
(ISS-NBREC-16, -87); it checks the warehouse rather than trusting custody after a timeout (ISS-NBREC-79); it uses
returner type rather than reading every warehouse return as the CSP's (ISS-NBREC-13); it checks holder history rather
than assuming the charged CSP acted (ISS-NBREC-254, -18); it catches a second Path B after a Blocked pickup correction
(ISS-NBREC-11); it requires a CSP-scoped check at the CSP gateway for the new contest action (ISS-NBREC-18, -19).

### Known and assumed (Q9)

**The assumption that could overturn it:** that a material share of Netbox charges are *wrong*, not just
unexplained. If almost every charge the records could check turns out correct, the contest route and pre-check add
cost for little gain, and Option D plus the cause fields (explanation only) is the right size. If most wrong charges
come from hand-backs with no collector, the strongest fix is Option B's collection booking, which sits outside this
folder.

Data queries:
1. Netbox charges by kind: count and value of CSP dues by path (A, B), by loss reason (not recovered from customer,
   hand-back timeout, Wiom Ops loss, CSP custody loss), and carry-fee charges, per CSP per week; share of CSPs charged
   in three or more consecutive weeks.
2. Hand-back timeouts that were really returns: Path A dues with loss reason hand-back timeout where the inventory
   system logged a return of that Netbox (any returner type) before, or within some days after, the loss; and where
   Asset Custody OS later recorded the Netbox RETURNED.
3. Wrong holder: dues where the charged CSP differs from the connection's CSP or from the CSP that acted (report
   unable caller); dues on Netboxes in the inventory system's swap audit as the new Netbox while custody showed it in
   stock.
4. Collection delay: time from Netbox custody: → RETRIEVAL_PENDING to a warehouse return, by returner type and
   region; share that never return before the hand-back window.
5. The dead ends: dues in MANUAL_REVIEW_REQUIRED (count, value, age); dues undated because the CSP has no go-live date;
   Finance adjustment-batch entries that reference Netbox charges.
6. Contact signal: CSP support contacts or "Talk to Wiom support" taps mentioning deductions, if logged (with the
   evidence principles' caution that silence may mean a broken reporting path, `15-Wiom-Evidence-Principles-WIP.md`
   E4).

**Questions for a person.** Which Wiom team owns contests the records can't settle, and what happens at its time
limit? Should a third-party warehouse return clear the CSP's charge (step 06 §7)? Should Path B fall back to the
wallet (step 06 §7)? **For the implementation stage to confirm in code:** whether dues can carry loss reason, event
date and pickup task cheaply (or need a join across Asset Custody OS, Compensation OS and Payment Settlement OS);
whether the collection run can skip DISPUTED_PENDING_REVIEW; whether the hand-back sweep can read the inventory system
synchronously; whether a Wiom Hub-swapped Netbox actually accrues carry fee while custody shows it in stock.

### FACTS RELIED ON (P2)

1. Path A is an age-band price taken wallet first, rest as loss excess; Path B is a flat ₹200 from the Security
   Deposit, all or nothing; Path A never touches the deposit and Path B never the wallet. (step 06 §3 "Collection",
   "Path A price", "Path B price"; core §7.8.)
2. Loss reasons and their paths: not recovered from customer prices Path B; hand-back timeout, Wiom Ops loss and CSP
   custody loss price Path A. (NETBOX-RECOVERY-TERMINOLOGY.md; step 06 §1.)
3. Deduction push per path per run; the breakdown lists Netbox identifier and amount, with no pickup task, loss reason
   or date. (01-actions.md, CSP owner, "CSP app: open a deduction breakdown", "check the wallet and dues".)
4. The daily deduction notice is behind a remote flag, off by code default; its carry-fee line is the app's own
   projection. (01-actions.md, "CSP app: see the daily deduction notice".)
5. Netbox tab money lines show only when the server allows pending deductions to be shown; the upcoming-charge list
   shows only dues collecting on the next date. (01-actions.md, "open the Netbox tab", "check the wallet and dues".)
6. A Path B charge shows on the Netbox detail as "marked lost" with no amount, date or Security Deposit wording.
   (01-actions.md, "CSP app: open a Netbox's detail"; ISS-NBREC-264.)
7. Charges go to the recorded holder, which can differ from the task's CSP; the split most likely comes from migration
   loads (`inferred`). (step 01 §3; ISS-NBREC-254.)
8. Any CSP can run report unable on another CSP's pickup. (step 03 §6; step 06 §6; ISS-NBREC-18.)
9. After a scan, the Netbox lands in the holder's stock with its carry fee, and the payout goes to the confirming CSP.
   (step 03 §3 "Who holds it after a scan".)
10. A Wiom Hub swap leaves custody showing the old Netbox deployed and the new one in the CSP's stock.
    (service-task-to-resolution step 06 §2, §3 "Custody"; ISS-SERVICE-65.)
11. A CSP return, accepted self-drop or cap recall puts the Netbox in RETRIEVAL_PENDING; nothing schedules a visit or
    names a collector; the hand-back sweep reads state and start date alone and prices Path A. (step 08 §2, §3
    "Hand-back timeout"; 01-actions.md, "CSP app: return this Netbox", "open the Netbox tab".)
12. A failed inventory-to-bridge-to-custody hand-off is logged and dropped, so a Netbox in the warehouse can time out
    and be charged. (step 08 §6; ISS-NBREC-79.)
13. A warehouse return reverses no loss charge or write-off. (core §7.8; step 08 §3 "Money", §4.)
14. The return date shown is 7 days after hand-back start (CSP gateway code default), not the loss date.
    (01-actions.md, "CSP app: return this Netbox"; step 08 §4.)
15. Carry fee charges on each charge date while in stock, to a cap, then recalls the Netbox into hand-back.
    (02-lifecycles.md, Carry fee; step 08 §2, §3.)
16. No code writes DISPUTED_PENDING_REVIEW; nothing moves a due out of MANUAL_REVIEW_REQUIRED; no alert; Finance
    corrects by hand. (02-lifecycles.md, CSP due; step 06 §3 "Dispute and review"; 01-actions.md, Wiom Finance team.)
17. The custody scan of a LOST Netbox reverses at once with no Wiom check and picks the newest due for the Netbox, any
    CSP or kind. (01-actions.md, "CSP app: custody scan"; 02-lifecycles.md, CSP due: PENDING, SETTLED → REVERSED;
    ISS-NBREC-16, -87.)
18. After a hand-back timeout the CSP hears nothing until the deduction posts. (step 08 §2.)
19. A loss due is dated to the first collection date after its cool-off and collected only in a run on a collection
    date. (02-lifecycles.md, CSP due; step 06 §3.)
20. Exit releases the deposit without netting open dues. (step 06 §3 "Exit"; ISS-NBREC-52.)

### Files read (P2)

Folder: `00-core.md`; `01-actions.md` (CSP owner, Admin, Wiom Finance team, Collector and warehouse, Wiom Ops user);
`02-lifecycles.md` (Netbox custody, Carry fee, CSP due, Measures and clocks); steps 06, 08 and 03 (router rows: "The
CSP was charged for a Netbox it returned, never held or couldn't reach" → steps 3, 6, 8; "What a CSP... can see of
their own... deductions" → steps 2, 6, 3; step 02 had already been read for P1), step 01 (gap: why the holder can
differ from the task's CSP). Terminology: `NETBOX-RECOVERY-TERMINOLOGY.md` (loss reasons, Path A/B, deduction notice).
Sibling: service-task-to-resolution `00-core.md` and `steps/06-netbox-swap.md` (for the Wiom Hub swap's effect on
custody). Global: `00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `10-Wiom-Systems-Thinking.md`,
`12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`,
`Wiom-System-Terminology.md` §2. OS: `02-os-context/01-csp-os/Payment_Settlement_OS_v4.md` (all). Asset Custody OS,
read for P1, is cited for INV-ACO-02 and INV-ACO-08 only. Interdependence: not built.

---

## P3. The customer who returned the Netbox and, weeks later, has no deposit refund and nothing to show

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "I handed back the Netbox... weeks with no sign of my security deposit" | **Very likely, and handing it back is not what releases the refund.** In code the only release is Legacy pickup record: OPEN → CLOSED with resolution picked, reported to the customer backend. No pickup task outcome, no custody state and no warehouse return reaches the order (step 07 §1 "What releases it", §5 "No link to the CSP side"; core §7.10). The CSP's scan, Wiom Ops's photo approval, a custody scan, an accepted self-drop and a warehouse return all move the CSP-platform chain only. TAS emits a customer-addressed recovery event, but only Asset Custody OS subscribes; the customer backend's picked route has no readable caller (step 07 §5; core §9). A release therefore depends on the legacy task chain (live state UNKNOWN) or the Wiom CX team closing the case as picked in Kapture (step 07 §2; 01-actions.md, Wiom CX team). |
| "Nothing telling me whether it's being processed, rejected, or forgotten" | **True.** The app reads only the order's status and UPI ID flag: no amount, no date, no stage (01-actions.md, Customer, "Customer app: check the refund"). The chat banner says "Refund in process" or "Service suspended" by customer status; with an order open, chat reads internet inactive; after a failed payout nothing tells the customer and chat falls back to "net active"; with the Netbox detached and no open order the app says the refund is complete whether or not anything was paid. The customer is never told why a refund stalled (core §7.11). |
| "I don't know who to ask" | **True in effect.** The Wiom CX team works Kapture, which shows only the legacy record (01-actions.md, Wiom CX team). Wiom Hub's refund view takes "CSP collected Net-box" from the legacy chain, not from custody, and shows a released order with no UPI ID as "Not started", like one never released (01-actions.md, "Wiom Hub: see refund details"). So whoever the customer reaches may also see nothing wrong. |
| "What I did wrong, if anything" | **Possibly nothing; possibly a step nobody told them cost the refund.** Things that stop or lose the refund without telling the customer: any plan activation closes the open order, unpaid, including a recharge, autopay, a reward plan and staff's bulk outage-compensation plan given without payment (02-lifecycles.md, Customer security deposit order: → CLOSED; recharge-to-isp-renewal step 02 business branches); a lapse order has no UPI ID, so a release goes to ROUTER_PICKED_BUT_NO_UPI and waits for one (step 07 §2); a payout request above ₹500, or of ₹0 or less, or during a payments service outage, is refused and the whole release rolls back, leaving the order CREATED as if nothing happened (ISS-NBREC-23 (High), ISS-NBREC-24 (High)); a failed payout result ends at FAILED with no message and no retry, and a FAILED order takes no new UPI ID (step 07 §3 "Result"; 01-actions.md, "add or change the UPI ID"). |
| "Nothing I can point to that proves I returned it" | **True.** The customer gets no confirmation at hand-over. The scan's proof is a blank one-pixel image (ISS-NBREC-41 (High)); the older flow's 4-digit code is made up by the phone and nothing checks it (01-actions.md, "CSP app: work a pickup in the older pickup flow"); the summary promises "Refund as soon as Net-Box is returned", which is not what releases it (01-actions.md, "Customer app: open the pickup summary"). |
| "This money simply isn't coming" | **For some states, true.** A FAILED order never retries; a rolled-back release looks unreleased forever; an order closed by any plan activation loses the refund (step 07 §3 "Closing"). Nothing in code forfeits the deposit on a clock (step 07 §3 "Amount"), so the money is held, not forfeited by rule: it is silently absorbed. |

### Q1. Where does this problem live?

- **Step:** step 7, Deposit refund (`steps/07-customer-refund.md`), at its release: the hand-off from "Netbox back"
  to "order released". The Netbox comes back in steps 3, 4 and 8; the order opens in step 1; step 5 closes it on a
  recharge or cancel.
- **Actor and action:** the Customer, on Customer app: check the refund (and the UPI ID page); the Wiom CX team in
  Kapture (resolve as picked); the Wiom Hub user with customer permissions (see refund details) (01-actions.md).
- **Records:** Customer security deposit order (customer profile service), Legacy pickup record (legacy tickets
  service), Customer status (customer backend: REMOVED on release), and on the other chain Netbox custody (Asset
  Custody OS), which knows the Netbox is back and tells nobody on the customer side (02-lifecycles.md).

### Q2. Why does it happen?

1. **Two chains, no bridge.** One start writes four records and nothing compares them (core §7.1). The refund follows
   the legacy record; the Netbox's return is recorded on the CSP-platform chain (step 01 §5 "Two chains start here
   and never meet"; step 07 §5).
2. **The release can fail with no trace.** A refused or failed payout request writes FAILED and rolls back, so the
   order looks unreleased and nothing records the failure; a failure result ends at FAILED with no retry or message
   (02-lifecycles.md, Customer security deposit order: CREATED → PROCESSING row and PROCESSING → FAILED row).
3. **Other events quietly cancel the refund.** Any plan activation, paid or not, closes the order whatever its
   status; only a payout already in flight still lands (step 07 §3 "Closing"; core §7.10).
4. **The customer and the people they reach see no stage.** The order holds the breakdown, the app never shows it; the
   customer profile service's by-customer route already returns deposit, late fee, pickup charge and refund but the
   app reads only status and UPI ID flag (step 07 §5 "Precedents"). Wiom Hub reads the legacy chain.
5. **The hand-over leaves no evidence the customer holds.** No receipt; the scan proof is blank (ISS-NBREC-41).

### Q4. What else moves if I change it?

- **The release's side effects:** today the same close that releases the refund also frees the Netbox in the Netbox
  remote service, revokes autopay, marks the whole account REMOVED and archives it 30 minutes later, account-wide
  (02-lifecycles.md, Legacy pickup record: OPEN → CLOSED resolution picked; Customer status; ISS-NBREC-257). Moving
  the trigger moves all of these unless they are separated.
- **Payments service:** one payout per order key; a repeat replays and pays nothing; its per-customer duplicate checks
  are removed (step 07 §3 "Payout"; ISS-NBREC-69).
- **The CSP-platform chain:** using a custody fact as a release trigger makes the CSP's confirmation, today unchecked
  (ISS-NBREC-18, -19, -20; blank proof), release customer money.
- **Messages:** every customer message goes through the message orchestrator's workflows (step 07 §5 "Messages").
- **Other workflows:** recharge-to-isp-renewal (every plan closes the deposit order; its core §8 "Out netbox-recovery"
  row; its step 02); address-to-install (the deposit amount copied at install, core §8). The legacy record and Kapture
  are shared with the Wiom CX team's own work. Cross-workflow effects beyond those two folders are unchecked.

### Q10. Is this the right place to intervene?

The symptom shows at the refund (step 7), but the cause is a missing link between step 3/8 (the Netbox comes back)
and step 7 (the refund is released): the information never crosses. In `10-Wiom-Systems-Thinking.md` terms this is an
**information-flow** failure first (the fact exists in Asset Custody OS and does not reach the order) and a **rules**
failure second (the release rule reads the wrong record: the legacy close, not the Netbox). Improving the legacy close
(asking the Wiom CX team to close more cases as picked in Kapture) would be the "people keep intervening" pattern the
file warns about (§"The one that governs the rest"). Removing the legacy close as the gate, so the Netbox's return
releases the refund, removes that manual step instead of improving it. The payout-failure and display gaps sit at the
same step and need fixing there.

### Q3. What can change, and what can't?

Sources: `00-Wiom-Company-Context.md` §5 (cash-flow fit leads), §4 (Operational: self-service);
`02-Wiom-Strategic-Tradeoffs.md` §2, §9; `11-Wiom-Customer-OS-Principles-WIP.md` §3 (C1, C3), §5 (P4, P7), §6 (financial
obligation), §8 ("Refunds stuck after the Netbox was collected"), §9; `14-Customer-Persona.md` §4 (Q6: "if I stop
paying, is the equipment taken?"), §6; and the OS that owns the closure refund,
`02-os-context/02-customer-os/wiom-cust-closure-os-v3.0-locked-20260622.md` (Customer Closure OS; System Terminology §2.3
names it as owning "custody, refund, closure communication"; it is work in progress).

- **Can't change:** the customer security deposit is a financial obligation, returned as money (customer principles
  §6). Value must never be silently absorbed; it may be forfeited only under a governed, recorded rule (P7 and the
  file's governing rule). One fact, one owner: Asset Custody OS owns custody truth (System Terminology §2.1; Asset
  Custody OS INV-ACO-01), so the legacy record should not be the authority on "picked" (C1). A customer is never
  penalised because Wiom failed to finish something (P4). Cash-flow fit leads: a held deposit is a real cost to this
  customer (Company Context §5).
- **What the owning OS already says the design should be:** the Customer Closure OS auto-triggers the deposit refund on
  DEVICE_RECOVERED within a set time, with no manual step and no agent approval, and if the trigger fails it must not be
  suppressed but re-queued and flagged (§5.8, INV-EXIT-24). The refund runs through four customer-visible stages, from
  "eligible" through "provisioned" and "finalized" (Netbox received, transfer started) to "executed" (§5.11,
  INV-EXIT-27). A failed or no-UPI payout goes through a governed protocol (automatic retry, staff contact, an
  alternative payout) before any write-off (§5.12, INV-EXIT-29). Communications are multi-channel, never app-only
  (INV-EXIT-13), and no exit is silent (INV-EXIT-04). DEVICE_RECOVERED needs pickup proof (same Netbox, condition,
  scan/photo/OTP, a system marking); incomplete proof goes to dispute adjudication, with the default favouring the
  customer when evidence is sparse (§5.2, §10.2).
- **Divergence to flag:** the code releases on a legacy-record close, not on custody; has no stages; rolls back a
  refused payout silently; never retries a failed one; and closes an owed refund on any plan activation. Each breaks a
  Closure OS rule above (INV-EXIT-24, -27, -29) and customer principle P7. The design below keeps the OS's rules; it
  does not add a new kind of state the OS lacks.

### Q5. What's already broken or unknown nearby?

Hazards (step 07 §6) the design must not rely on, extend or expose:
- ISS-NBREC-69: a customer can be refunded twice through a second order. Any new release trigger must check the
  customer's earlier payouts first, not rely on the payments service.
- ISS-NBREC-250: neither refund service checks the caller. A new release or status route must be bound to the customer
  or to an authenticated system event.
- ISS-NBREC-257: release side effects act on the whole account. The design must not attach account removal or
  archival to a single Netbox's return.
- ISS-NBREC-72, ISS-NBREC-30, ISS-NBREC-255: the order's self-drop flag and pickup charge are overwritten by app entries
  and lapse re-raises. The stage shown to the customer must not present the stored amount as their choice without
  checking it.
- ISS-NBREC-143: no deposit config means no deductions; ISS-NBREC-252: late-fee step-ups likely never land; don't price
  the shown refund on stepped-up fees until logs show them.
- On the CSP side: ISS-NBREC-41 (blank scan proof), ISS-NBREC-18/-19/-20 (unchecked confirmations), ISS-NBREC-21
  (accept a self-drop finds the Netbox by identifier alone), ISS-SERVICE-65 (custody can name a removed Netbox).
- Unknowns (step 07 §7, core §9): does anything call the picked route; who sends the legacy "recovered" message; how
  many refunds fall above ₹500 or at ₹0 or below; can an archived customer add a UPI ID.

### Options

**Option A. Remove a step: release the refund on the Netbox's return, not on the legacy close.** When Asset Custody OS
records the Netbox leaving Netbox custody: CUSTOMER_RECOVERY_PENDING because it came back (recovery confirmed by scan
or photo approval, a custody scan, an accepted self-drop, or a by-CSP warehouse return), the customer side releases
that customer's order. The legacy close stays only as a second trigger while the legacy chain lives. *For:* the
Netbox's return is the fact the customer was promised the refund on; removes the dependence on the Wiom CX team
closing Kapture cases. *Against:* release then rests on CSP-side confirmations that are weakly checked today.

**Option B. Intervene earlier: give the customer proof and an amount at hand-over.** When the Netbox is scanned or a
self-drop accepted, the customer gets a message: "Netbox {id} received by {CSP} on {date}. Your refund of ₹X will be
sent to UPI {masked}." And at the return request, the amount and the stages ahead. *For:* answers "nothing to point
to" directly. *Against:* a receipt for a refund that still never comes makes the broken promise more visible, unless
the release is fixed too.

**Option C. Fix the release's failure handling and status, keep the trigger.** Record a refused payout request as a
failure instead of rolling back; let a FAILED order take a new UPI ID; retry under a governed rule with a new payout key;
show the customer and Wiom Hub the real stage and breakdown. *For:* fixes the "forgotten" case for orders that do get
released. *Against:* leaves every CSP-platform recovery with no release at all.

**Option D. Leave the system; work it by hand.** A Wiom team reconciles custody returns against open orders weekly and
closes the legacy records as picked in Kapture. *For:* no build. *Against:* manual per customer, against Tradeoffs §5
and §9; the reconciliation is exactly the missing loop the system should run.

### Recommendation: Option A as the core, with Option C's failure handling and Option B's receipt as the customer-visible stages the Customer Closure OS already requires

**Rules and states.**
1. **Release on the Netbox's return.** The customer-side release runs when Asset Custody OS records the Netbox back
   from that customer: Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE (recovery confirmed by a scan, a Wiom Ops photo
   approval or a custody scan), → RETRIEVAL_PENDING (accepted self-drop) or → RETURNED (warehouse return by the CSP). The
   event names the connection, not the customer (step 07 §5 "Precedents"), so the customer backend maps the connection
   to its customer and order. The legacy close as picked remains a second trigger until the legacy chain is retired;
   whichever comes first releases, and the second is a no-op (one release per order, checked against earlier payouts
   for that customer: ISS-NBREC-69).
2. **Separate the refund from account removal.** The Netbox's return releases the refund only. Freeing the Netbox in the
   remote service, revoking autopay, REMOVED and archival stay on their current trigger or move to a per-connection
   rule; they must not ride on the new trigger account-wide (ISS-NBREC-257).
3. **Failures are recorded and worked, never rolled back.** A refused or failed payout request leaves the order in a
   visible failed state with its reason (cap, amount, service down, UPI rejected). A FAILED order accepts a new UPI ID.
   Retries and the fallback (Wiom contact, alternative payout) follow the Customer Closure OS's protocol (§5.12); no
   write-off before it is exhausted. Whether refunds above the ₹500 code cap need splitting or another rail is a
   setting to decide once data shows how many there are.
4. **No silent forfeit after the Netbox is back.** Once the Netbox has been recorded back, a plan activation must not
   close the order unpaid (today it does: 02-lifecycles.md, → CLOSED). Before the Netbox is back, a recharge that
   rescues the connection may still close the order (the customer kept the Netbox), but the customer is told the
   refund is cancelled because the Netbox stays, and the close is recorded as that decision (customer principle P7).
5. Not changed: the refund amount rule (deposit less late fee less pickup charge), the pickup charge and late-fee
   tiers.

**Information flow (the stages the customer sees, after the Customer Closure OS's four stages).**
- At the return request or lapse: the refund amount with its breakdown, how to self-drop, and that a CSP will come.
- At hand-over (the release trigger): a receipt with the Netbox, the date, who received it, and "₹X refund starting".
  This is the proof the customer asked for, and it is Wiom's record, not the customer's word.
- On payout: "₹X sent to UPI {masked}", then "₹X paid" or "Payout failed: update your UPI ID" with the action.
- Multi-channel, not app-only (INV-EXIT-13): the app plus a message.
- Wiom Hub's refund view reads the same stage and the custody fact, so the Wiom CX team sees what the customer sees,
  and a failed or stuck refund appears in a list for the team that owns refund follow-up.

**Money.** No new charges. Refunds owed today and never released get released. Refunds that are refused or fail stay
owed and visible instead of vanishing.

**Who does what.** Asset Custody OS: records the return (unchanged). Customer backend and customer profile service:
release on that fact, record failures, send stages. Customer: adds or fixes a UPI ID when asked. A named Wiom team:
refunds that fail repeatedly (the Closure OS protocol's staff phase). Wiom CX team: no longer needs to close cases as
picked in Kapture for the refund to move.

**What else moves (Q4).** Customer status and archival decouple from the refund trigger; the payments service gets
retries with new keys under a duplicate check; the message orchestrator gets new stage messages; recharge-to-isp-renewal's
"every plan closes the deposit order" rule narrows to orders whose Netbox has not come back; Wiom Hub's refund view
reads custody. The CSP's money is untouched: step 6 and step 7 stay separate.

**Cost and shifted burden (Q7).** Build: a subscription from the customer side to custody's recovery events with a
connection-to-customer map, a release that no longer carries account removal, failure recording and retry, a few
messages and a status view, and a narrowed close-on-plan rule. Running: a small Wiom queue for repeated payout failures.
The burden moves off the customer (chasing, guessing, losing the deposit) and off the Wiom CX team (hand closes in
Kapture), onto an automated link. Rough judgement: clearly worth it. The deposit is the customer's own money, the OS
already requires an automatic trigger, and today's design fails the cash-flow-fit test for a customer whose money is
held with no end.

**Cases outside the normal path (Q8).**
- *A false or wrong-CSP confirmation releases the refund while the Netbox is still at the home* (ISS-NBREC-18, -20,
  -21): the customer is paid; the Netbox is recorded in the CSP's stock, so the CSP carries the custody liability. The
  implementation stage should require that the confirmation names the task's Netbox and connection, and that the new
  member check from P1 applies. Whether to hold release for an accepted self-drop until the warehouse return is a
  choice to make with data on accepted self-drops.
- *The Netbox at the home is not the one custody names* (ISS-SERVICE-65): the scan fails on the real Netbox, photos
  stall, and nothing triggers release. P1's reconciliation check is the route; meanwhile the customer should see "we
  are confirming your Netbox", not silence. Per the Closure OS, sparse evidence defaults toward the customer (§10.2).
- *Lapse order with no UPI ID:* release moves to ROUTER_PICKED_BUT_NO_UPI and the stage asks for one; whether an
  archived customer can still add it is UNKNOWN, which is one more reason to decouple archival.
- *Customer with a second live connection:* release must touch only this connection's order; no account removal.
- *Customer recharges after returning the Netbox:* the app refuses recharge once the Netbox is detached (01-actions.md,
  check the refund); if a plan still activates (staff's bulk outage-compensation plan), rule 4 keeps the refund owed.
- *Both triggers fire* (custody, then a late legacy close): the second is a no-op; a re-close after a Kapture reopen
  must not move a SUCCESSFUL order (today it replays to PROCESSING: 02-lifecycles.md, SUCCESSFUL → PROCESSING).
- *A payout reported failed after success* (ISS-NBREC-65): the stage must not flip a paid customer to "failed" without
  checking the payments service's own record.
- *Abuse:* any caller can redirect a refund today (ISS-NBREC-250); the release route must accept only the system event,
  and a UPI ID change must be customer-bound.

**Issues it touches and how it avoids leaning on them (Q5).** It checks earlier payouts before paying (ISS-NBREC-69);
it binds the new route to a system event and customer-bound UPI changes (ISS-NBREC-250); it keeps account removal off
the per-Netbox trigger (ISS-NBREC-257); it does not use the stored self-drop flag as the customer's choice
(ISS-NBREC-72, -30, -255); it records refused requests instead of relying on FAILED to find them (ISS-NBREC-24).

### Known and assumed (Q9)

**The assumption that could overturn it:** that most stuck refunds are stuck because the release never fires (the
Netbox came back on the CSP-platform chain and no legacy close followed), rather than because released payouts fail
(no UPI ID, the ₹500 cap, failures). If the legacy chain or the Wiom CX team in fact closes most returns as picked, the
priority flips to Option C (failure handling and status) and the trigger change is secondary.

Data queries:
1. Netbox back, refund not released: orders still CREATED (or CLOSED unpaid) whose customer's Netbox left Netbox
   custody: CUSTOMER_RECOVERY_PENDING by recovery (IDLE with a recovery method, RETRIEVAL_PENDING by accepted self-drop,
   RETURNED by CSP), with days since that move.
2. Release source: of orders that reached PROCESSING, how many followed a legacy close from the legacy task side against
   a Kapture resolve as picked; how many legacy records closed picked by the close-all message or admin bulk close
   (which release nothing).
3. Rolled-back releases: orders still CREATED or ROUTER_PICKED_BUT_NO_UPI whose legacy record closed with resolution
   picked (step 07 §7 names this query).
4. Amounts: distribution of refund amounts on orders; share above ₹500 and at ₹0 or below.
5. Failures: orders in FAILED and ROUTER_PICKED_BUT_NO_UPI by age; share of lapse orders with no UPI ID.
6. Silent forfeits: orders → CLOSED by a plan activation after the Netbox had come back, and by the bulk
   outage-compensation plan.
7. Time to money: days from custody recovery to SUCCESSFUL, for orders that got there.
8. Contact: refund-related chat or Kapture cases per returned Netbox (with the evidence principles' caution that few
   contacts may mean no route to complain, `15-Wiom-Evidence-Principles-WIP.md` E4).

**Questions for a person.** Which team owns failed-refund follow-up? Should an accepted self-drop release the refund at
once, or wait for the warehouse? Should staff's bulk outage-compensation plan close deposit orders at all? **For the
implementation stage to confirm in code:** whether the customer backend can subscribe to Asset Custody OS's recovery
events and map connection to customer and order; how to split the release from account removal and archival; how the
customer profile service can record a refused payout without the rollback; whether the payments service's cap can be
met by splitting.

### FACTS RELIED ON (P3)

1. Only Legacy pickup record: OPEN → CLOSED with resolution picked, reported to the customer backend, releases the
   refund; no pickup task outcome, custody state or warehouse return reaches the order. (step 07 §1, §3 "Release", §5;
   core §7.10.)
2. TAS's customer-addressed recovery event has only Asset Custody OS as a subscriber; the customer backend's picked
   route has no readable caller. (step 07 §5; core §9.)
3. The legacy task chain's live state is UNKNOWN; the Wiom CX team can resolve as picked or retained in Kapture.
   (core §9; 01-actions.md, Wiom CX team; 02-lifecycles.md, Legacy pickup record.)
4. A close-all message or admin bulk close writes picked without reporting to the customer backend, so it releases
   nothing. (02-lifecycles.md, Legacy pickup record; step 07 §3 "Release".)
5. A refused (above ₹500, ₹0 or less) or failed payout request writes FAILED, throws, and rolls the release back; the
   order stays CREATED or ROUTER_PICKED_BUT_NO_UPI and nothing records the failure. (02-lifecycles.md, Customer security
   deposit order: CREATED → PROCESSING; step 07 §2; ISS-NBREC-23, -24.)
6. A failed payout result ends at FAILED with no message and no retry; a FAILED order takes no new UPI ID. (step 07 §3
   "Result"; 01-actions.md, Customer, "add or change the UPI ID", "check the refund".)
7. Any plan activation, paid or not (including the bulk outage-compensation plan), closes the open order whatever its
   status; only a payout already in flight still lands. (02-lifecycles.md, → CLOSED row; step 07 §3 "Closing";
   recharge-to-isp-renewal step 02 business branches.)
8. A lapse order has no UPI ID; a release then goes to ROUTER_PICKED_BUT_NO_UPI with a message asking for one. (step 07
   §2; 02-lifecycles.md.)
9. The app shows no amount or date; banners follow customer status; after a failed payout chat falls back to "net
   active"; with the Netbox detached and no open order the app says the refund is complete. (01-actions.md, Customer,
   "check the refund".)
10. The by-customer route already returns deposit, late fee, pickup charge and refund; the app reads only status and UPI
    ID flag. (step 07 §5 "Precedents".)
11. Wiom Hub's refund view reads "CSP collected" from the legacy chain and shows ROUTER_PICKED_BUT_NO_UPI as "Not
    started". (01-actions.md, Wiom Hub user with customer permissions, "see refund details".)
12. The scan's proof is a blank one-pixel image; the older flow's 4-digit code is unchecked. (step 03 §3 "Proof";
    01-actions.md, CSP owner; ISS-NBREC-41.)
13. The release's side effects free the Netbox, revoke autopay, mark the whole account REMOVED and archive it 30 minutes
    later. (02-lifecycles.md, Legacy pickup record and Customer status; step 07 §3 "After release"; ISS-NBREC-257.)
14. The payout is keyed on the order; a repeat replays and pays nothing; per-customer duplicate checks are removed.
    (step 07 §3 "Payout"; ISS-NBREC-69.)
15. Asset Custody OS's recovery-confirmed event names the connection, not the customer. (step 07 §5 "Precedents".)
16. Nothing charges the customer beyond the deposit and no clock forfeits it. (step 07 §3 "Amount".)
17. A customer cancel or recharge on a running plan closes the order and legacy record; the customer is not told a
    refund owed is gone. (01-actions.md, Customer, "Customer app: recharge" and "Customer app: cancel the return".)

### Files read (P3)

Folder: `00-core.md`; `01-actions.md` (Customer, Wiom CX team, Wiom Hub user with customer permissions, CSP owner for
proof); `02-lifecycles.md` (Customer security deposit order, Legacy pickup record, Legacy photo check, Customer status,
Netbox custody); steps 07 and 08 (router row "The deposit refund never came or nobody knows when...": steps 7, 8),
step 01 (upstream of step 7: how the order and legacy record open) and step 03 (gap: what proof a hand-over leaves).
Sibling (core §8 "In recharge-to-isp-renewal" row): recharge-to-isp-renewal `00-core.md` (§8 and router rows, by
search) and `steps/02-customer-recharge.md` (actions and business branches on closing the deposit order);
address-to-install `00-core.md` (§8 rows, by search). Global: `00-Wiom-Company-Context.md`,
`02-Wiom-Strategic-Tradeoffs.md`, `10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`,
`14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`, `Wiom-System-Terminology.md` §2. OS:
`02-os-context/02-customer-os/wiom-cust-closure-os-v3.0-locked-20260622.md` (§1, §2, §5, §6.1, §10, §12). Interdependence:
not built.
