# Round 3 answers · service-task-to-resolution

Solving agent, 2026-10-08. Folder abbreviations: **core** = `00-core.md`, **actions** = `01-actions.md`,
**lifecycles** = `02-lifecycles.md`, **S1…S7** = `steps/0N-*.md`. Global: **CO** = `00-Wiom-Company-Context.md`,
**ST** = `02-Wiom-Strategic-Tradeoffs.md`, **CUS** = `11-Wiom-Customer-OS-Principles-WIP.md`, **CSPP** =
`12-Wiom-CSP-OS-Principles-WIP.md`, **SYS** = `10-Wiom-Systems-Thinking.md`, **EV** = `15-Wiom-Evidence-Principles-WIP.md`.
Interdependence context is a placeholder (`03-interdependence-context/README.md`), so every cross-workflow effect
below is **unchecked**; I use core §8 only.

---

## P1 · Helpline promise, nobody came, chat starts over

### Routing and what I read

Router rows used (core §5): "A problem raised never reached any CSP" (Wiom CX user · Service task · steps 2, 1);
"Duplicate records or tasks for one customer" (Customer · Legacy service record, Chat session, Service task · 1, 2);
"A reopen refused, or a fresh task instead of the old one" (Customer · Chat session, Legacy record, Service task · 7, 1).
Read: core in full; actions §Customer, §Wiom CX user, §CSP owner; lifecycles §Service task, §Legacy service record,
§Chat session, §Calling code, §Measures and clocks; S1, S2. Opened **S3** for one gap: whether any visit or slot
concept exists once a CSP holds the task (the customer was promised a "visit slot"). Opened **S7** for one gap: whether
a fresh record loses the time already elapsed (compensation and deadline counting).

### Q1 · Where does it live?
- **Step 1, helpline branch → step 2 intake** (core §4; S1 §1 exit table, last row). A helpline call creates "a
  half-record sent to the newer record service (not in the snapshot); what reaches Support Resolution OS is UNKNOWN"
  (actions §Customer, "Helpline call: report no internet"; S1 §2 business branches; S1 §7).
- **Step 1, chat open-record gate** (Chat session: B → C). The gate reads only "the legacy system's newest record and
  two internet subtypes, so an open record from IVR or the Wiom CX team can be missed" (actions §Customer, "report an
  internet problem", truth column; lifecycles §Chat session B → C). The helpline half-record lives in the newer record
  service, not the legacy system, so the gate finds nothing and runs the whole flow again (ping, Netbox, problem
  choice) — the "same questions".
- **Records:** the helpline half-record (newer record service), possibly a Service task (Support Resolution OS) and
  Restore task (TAS) if the half-record reached intake, and — if the customer completes chat — a new Legacy service
  record: (new) → OPEN and a second Service task: (new) → INTAKE.
- **Actors:** Customer; Wiom CX user (who took the call); CSP owner (if a restore task exists).

### Q2 · Why does it happen?
1. **No reconciliation between records** (core §7.1; lifecycles intro). Each channel writes its own record; the chat
   reads only one of them.
2. **No "visit slot" exists anywhere in this workflow.** Nothing tells the customer "who will come or when" (actions
   §Customer, "create the record": "Nothing says who will come or when"; core §7.10). Restore tasks have a deadline,
   not an appointment (lifecycles §Restore task; S3 §2 has no scheduling step). The helpline promise is unbacked by
   any record; what the call flow plays is "UNKNOWN in code" (actions §Customer, helpline row).
3. **Even if a service task exists, nothing makes it move or report.** The escalation ladder sits on a scheduler that
   prod config turns off (core §7.3; S2 §3 "Timers armed"); first response never reaches Support Resolution OS (S3
   §3). The customer is never told the CSP's actions (actions §Customer, "Messages": "Nothing tells the customer when
   the CSP resolves, when the case is escalated or taken over, or that a Technician was named"). The only certain
   customer-facing chase is the legacy record's one-time TAT breach message (lifecycles §Measures, customer-facing
   turnaround time) — which a helpline half-record may not have.
4. **No callback mechanism.** Calling codes are off in prod config except a test cohort (lifecycles §Calling code;
   S3 §4 "IVR connection flag: Off (prod config)"); chat-created records carry "No contact number" (actions §Customer).
5. **Starting over really does lose the elapsed time.** A new chat record gets its own deadline from its own intake
   (lifecycles §Measures "Deadline"); call-centre intake is never de-duplicated against the window (S2 §3
   "De-duplication": "only field intake … call-centre intake, which is every legacy notice, is not"); compensation
   counts "hours from creation to resolution" **of the legacy record** (S7 §3 "Compensation"), so two days spent in a
   helpline half-record count for nothing.

### Q3 · What can change, and what can't?
- Hard limits not strained: platform test and structural boundary (CO §5, §7) — the fix is information flow inside
  Wiom's own systems; the CSP still services the connection. Cash-flow fit: the customer is paying for days they
  cannot use, so leaving this alone strains CUS P2 ("our delay does not consume what they paid for").
- Settled positions: "The customer belongs to Wiom" — Wiom holds "the front line of support" (ST §2); automation over
  headcount (ST §9) argues against fixing this with more CX callbacks.
- Binding: CUS §9.1 — the decision turns on **C1 "one fact, one owner"** (three-plus records for one problem) and
  **C3 "states say what is true now"** (the chat must not say "no open problem" when one exists). Changing what
  counts as a customer obligation (e.g. making "promised visit" a new owed state) is architectural → CUS §9.3 says
  escalate; I avoid it.

### Q4 · What else moves?
- Support Resolution OS intake, Legacy record, Chat session gate, booking service, newer record service (core §3).
- Quality OS: a second service task for the same fault is a second ledger row, scored on its own flag (lifecycles
  §Measures); duplicates distort the CSP's resolution timeliness and long-open counts (core §8, quality rows).
- Compensation (customer backend) follows the legacy record, not the service task (S7 §3).
- Hand-offs (core §8): `renewal-recharge-habit` (an older recharge event closes open legacy records — a recharge
  could silently close the record the customer is waiting on); `outage-flow` (no gate reads an outage, so area
  outages also produce repeated records). Cross-workflow effects **unchecked**.

### Q5 · What's broken or unknown nearby?
- ISS-SERVICE-09: the legacy system's open-record fetch takes no identity (S1 §6) — a design must not add a richer
  "your open case" read on that route without an identity check.
- ISS-SERVICE-02: Support Resolution OS accepts any caller (S2 §6) — the same caveat for reading the service task.
- ISS-SERVICE-10: contact card exposes the CSP Admin's real number (S1 §6) — do not lean on it as "callback".
- Unknowns: what the helpline creates and whether it reaches Support Resolution OS (S1 §7; core §9); whether the
  task scheduler is on (core §9); whether TAS urgency timers fire (S3 §7).

### Q10 · Is this the right place to intervene?
The symptom shows at the chat (step 1), but the case was lost one step earlier, at the **helpline → intake hand-off**,
and the waiting was made invisible by step 3's information gap. Improving the chat's questions would treat the
symptom; the deeper lever is **information flow** (SYS §4 "Information flows") — every customer channel reading the
one owner of the case — plus a **balancing loop** (SYS §4) so an unattended case is pulled back. Removing a step:
the chat's re-diagnosis (ping, Netbox, problem choice) is unnecessary when an open case already exists and can be
skipped entirely.

### Q6 · How would we know it worked?
- Share of customers with an open service task who open a second record/task within its life (target: near zero).
- Share of helpline "internet down" calls that yield a service task with an executor (target: all, or an explicit
  redirect reason).
- Median time from first contact (any channel) to Restore task: PENDING_ACCEPTANCE, and to resolution, measured from
  the **first** contact rather than the latest record.
- Repeat chat sessions per open case (customer re-contact rate).
(Exact metric identifiers must come from the analytics layer, EV §4.1; I name none as canonical.)

### Options

| # | Option | Kind | Leverage |
|---|---|---|---|
| A | **Every channel reads the case owner.** The chat's open-record gate reads open service tasks for the customer (Support Resolution OS), not only the legacy system's newest record; when one exists it shows truthful status (with the CSP, Technician named, past deadline, with Wiom) and skips the diagnosis flow. A "still waiting" button attaches a chase to the **same** task instead of creating a record. | Different place (step 1 gate reads step 2's owner) + removes a step (re-diagnosis) | Information flow |
| B | **One intake path.** Helpline "internet down" no longer creates a separate half-record; it goes through the same intake as chat (a legacy record in the CSP queue → intake notice), so every channel produces the same records. | Removes/merges a step (the helpline's parallel record path) | Stock-and-flow structure |
| C | **Status out + a working balancing loop at step 3.** Tell the customer when the restore task is created, when a Technician is named, and when the deadline passes unresolved; at the deadline, route the unresolved case to a Wiom CX queue (since the ladder is off). | Different place (steps 3/5) | Information flow + balancing loop |
| D | **Stop promising what no record holds.** Helpline script and chat messages promise only what the system tracks (a deadline, not a visit slot). | Parameter/wording | Weakest |

### Recommendation: A, conditional on B's precondition, with C's deadline signal

1. **Rule:** for an internet problem, the case's owner is the service task (C1). Every customer-facing entry (chat,
   helpline, Kapture) first looks up a live service task for the customer's connection; if one exists, it attaches
   to it and does not open another.
2. **Information flow:** the chat shows the customer the true state of that task in plain words: with whom, by when,
   whether it is late. A live REDIRECTED or platform-executor task must be shown as "with Wiom" not "a CSP is coming"
   (C3; lifecycles §Service task REDIRECTED; actions §Platform executor).
3. **States:** no new states. "Customer chased" is recorded on the existing task as an event, not as a new task.
4. **Precondition (B):** if data shows helpline calls do not create a service task, fix intake first (merge into the
   chat/Kapture intake path); otherwise A has nothing to read.
5. **Deadline signal (C, minimal):** when an unresolved task passes its deadline, the customer gets one status
   message and the case surfaces to whoever acts (a Wiom CX queue), because the escalation ladder cannot be relied
   on (core §7.3).
6. **Money:** none new. Elapsed time is preserved by attaching to the first record, so the existing compensation
   bucket counts from the real start (S7 §3). Whether that compensation is actually *applied* is a separate defect
   (plan extension commented out, S7 §3) — out of scope, noted for P3.

**Q7 cost and shifted burden:** moderate build — a cross-system read from the chat to Support Resolution OS (with
identity), helpline-intake change, one message. Running cost low. Burden shifts **onto Wiom CX** (deadline-passed
cases now surface to them) and onto the **CSP** (overdue tasks become visible to the customer); burden comes **off
the customer** (no repetition) and off CX handling of duplicate records. Passes ST §9 (self-serve status replaces
calls). Avoids CSPP S1 (CSP looking small) by showing the customer facts, not blame.

**Q8 outside the normal path:**
- Customer with more than one connection — intake takes the newest connection in any state (core §7.5; S2 §3), so
  the lookup may attach to the wrong connection; implementation must key on the connection the customer is asking
  about. Owner: implementation.
- Task CANCELLED in TAS while the service task reads ASSIGNED (after reassignment; lifecycles §Restore task "Stays in
  step by") — status must not say "CSP working"; route to CX. Owner: Wiom CX.
- Platform-executor or REDIRECTED task — nobody works it (actions §Platform executor) — show "with Wiom", route to CX.
- A recharge closing the open legacy record (core §8 row 1) — the chase must still find the service task.
- Abuse: a chase on someone else's task — needs identity (ISS-SERVICE-09/02).
- A genuinely new, different fault while one is open — the customer needs a way to say "different problem"; owner:
  implementation, with the class/subtype from the title map (S2 §3).

**Q4 (for the recommendation):** moves the chat gate (Chat session B → C condition), helpline intake, Wiom CX queue
load; reduces duplicate service tasks and so changes Quality OS ledger counts for CSPs (fewer double-scored faults).
Hand-off to `renewal-recharge-habit` (record closure on recharge) is unchecked.

**Q5 (how it avoids leaning on issues):** does not use the legacy open-record fetch without identity (ISS-SERVICE-09);
does not rely on escalation timers (core §7.3) — it uses the deadline only as a display/route trigger, and the TAT
breach callback scheduler is the one confirmed on (lifecycles §Measures, TAT breach timer); does not use the contact
card's number as the callback path (ISS-SERVICE-10).

### Known and assumed (Q9)
- **Assumption that could overturn it:** that the helpline call produced *something* reachable (a service task or a
  legacy record). If the half-record never reaches Support Resolution OS, the customer's case does not exist on the
  CSP side at all, and the problem is purely step 1's helpline branch — B becomes the recommendation and A is second.
- Also assumed: that "nobody came" means the CSP never acted, not that the CSP resolved without visiting (core §7.2,
  ISS-SERVICE-01) — if the latter, this is the "resolved but still down" router row (steps 4, 3, 7).
- **Data queries:**
  1. Newer record service: count helpline "internet down" half-records last 30 days; left-join to Support Resolution
     OS service tasks on customer/record id; share with no task; share with task in REDIRECTED; share with platform
     executor.
  2. For customers with a helpline half-record, count chat-created legacy records within 7 days; time between them.
  3. Service tasks per customer connection open concurrently (same class/subtype) — duplicate rate by intake channel.
  4. For service tasks from helpline intake: Restore task state distribution after 48 h (PENDING_ACCEPTANCE,
     ACCEPTED, ASSIGNED_TECHNICIAN, CANCELLED, COMPLETED) and resolver type.
  5. Parameter Store: Support Resolution OS task-scheduler setting in prod.

### Questions for a person / implementation must confirm
- Person: what does the helpline script promise ("visit slot")? Who owns the helpline flow? Who should receive
  deadline-passed cases given the platform executor team is UNKNOWN (core §9)?
- Implementation: the newer record service's intake behaviour; identity on any new read; how the chat identifies the
  connection in question.

### FACTS RELIED ON (P1)
1. Helpline call → half-record in newer record service; reach to Support Resolution OS UNKNOWN — actions §Customer
   "Helpline call"; S1 §1, §2 branches, §7; core §9.
2. Chat open-record gate reads only the legacy system's newest record and two internet subtypes; IVR/CX records can
   be missed — actions §Customer "report an internet problem"; lifecycles §Chat session B → C; S1 §3 "Open record".
3. Gate order and full re-diagnosis when no open record found — S1 §3 "Gate order"; lifecycles §Chat session.
4. Nothing tells the customer who will come or when; no contact number for chat records — actions §Customer "create
   the record"; core §7.10.
5. No appointment/slot concept on the restore task — lifecycles §Restore task states; S3 §2.
6. Escalation timers on a scheduler off in prod config; first response never reaches SR — core §7.3–7.4; S2 §3; S3 §3.
7. TAT breach callback scheduler on in prod config — lifecycles §Measures clocks table.
8. Customer-facing TAT breach message once, from the legacy record — lifecycles §Measures "Customer-facing turnaround
   time"; S1 §3.
9. Call-centre intake not de-duplicated; skip only for same record — S2 §3; lifecycles §Service task (new) → INTAKE.
10. A new task gets its own deadline from its own intake — lifecycles §Measures "Deadline".
11. Compensation counts from legacy record creation to resolution; plan extension commented out — S7 §3.
12. Calling codes off in prod config except test cohort — lifecycles §Calling code; S3 §4.
13. Intake routes by newest connection in any state — core §7.5; S2 §3.
14. Recharge closes open legacy records — core §8; lifecycles §Legacy record OPEN → CLOSED.
15. ISS-SERVICE-09, -02, -10 hazards — S1 §6; S2 §6.

### Files read for P1
`USING-WORKFLOW-CONTEXT.md`; `00-core.md`; `01-actions.md`; `02-lifecycles.md`; `steps/01-problem-raised.md`;
`steps/02-service-task-created.md`; `steps/03-csp-works-task.md` (gap: visit/slot concept);
`steps/07-reopen-and-after.md` (gap: elapsed time and compensation); `03-interdependence-context/README.md`;
`00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`;
`01-solution-context/10-Wiom-Systems-Thinking.md`, `11-…Customer-OS-Principles-WIP.md`,
`12-…CSP-OS-Principles-WIP.md`, `15-…Evidence-Principles-WIP.md`.

---

## P2 · Swap "credit" promised, wallet deduction instead

### Routing and what I read

Router rows used (core §5): "The old Netbox after a swap: hand-back, loss or carry fee" (CSP owner · Netbox custody ·
step 6); "A CSP's quality verdict, breach count or bonus moved by service tasks" (CSP owner · Service task · steps 4,
5); "A swap committed but the new Netbox does not work" (CSP owner · Netbox swap, Swap check result · 6). Read:
actions §CSP owner, §Technician; lifecycles §Netbox swap, §Swap check result, §Swap mirror, §Netbox custody, §Service
task, §Measures; **S6**, **S4**; S3 (already read; it is the step upstream of S6). I did **not** open S5: the
problem has no escalation symptom, and S4 §3 already gives the quality-to-money path. The CSP wallet and the carry-fee
and hand-back money rules live in other workflows (`netbox-recovery`, `carry-fee-accrual`, `earnings-cycle-payout`,
core §8) that my brief does not let me open; those links are **unchecked**.

### Checking the reporter's claims against the folder
- *"My app told me the Netbox had failed through no fault of mine and the swap cost would come back as a credit."*
  **No screen in the folder says this.** The swap screens listed are: gate pass/rejection, "Verifying swap…", "Swap
  not verified", "Something went wrong … escalated to the Wiom ops team", "NetBox swapped! The new NetBox is live", a
  reminder to return the old Netbox (actions §CSP owner, swap rows). The CSP picks a fault reason (hardware, software,
  connectivity) itself (S6 §2 action 1) — the system makes no fault attribution. **Treat as belief**; the
  implementation stage must confirm whether any server-driven text promises a credit.
- *"The swap cost"* — **no swap cost exists in this workflow:** "No charge or payout for the swap itself" (S6 §3
  Money); "No payout or charge per service task" (S4 §3; core §7.7).
- *"A deduction against that same service task"* — nothing in this folder moves money keyed to a service task.
  The deduction must originate in a neighbouring workflow that the swap feeds (below).

### Q1 · Where does it live?
- **Step 6, commit** (Netbox swap: PROVISIONAL → COMMITTED) and its **custody side-effects**: Netbox custody: DEPLOYED →
  RETRIEVAL_PENDING (old; "starts the hand-back clock, whose loss and write-off sweeps then apply") and Netbox custody:
  CUSTODIED, IDLE → DEPLOYED (new; "clears the carry-fee flags but not the carry-fee state; no audit row")
  (lifecycles §Netbox custody; S6 §3 Custody).
- **The hand-off out of the workflow** to `carry-fee-accrual`, `netbox-stock-order`, `netbox-recovery` and
  `earnings-cycle-payout` (core §8), where the wallet line is written.
- **Actor:** CSP owner (or Technician) at CSP app: confirm the swap / self-attest, and later reading the wallet.
- **Information surface:** CSP app: open the restore task — "No earnings or quality impact is shown" (actions
  §CSP owner).

### Q2 · Why does it happen?
Candidate mechanisms, in order of how directly the folder supports them:
1. **Carry fee on the new Netbox.** Commit clears its carry-fee flags "by hand" but leaves its carry-fee state "as it
   was" (S6 §3; lifecycles §Netbox custody CUSTODIED, IDLE → DEPLOYED). A Netbox now serving a customer may still be
   treated as idle stock by carry-fee accrual. *Inferred from the folder; unchecked across workflows.*
2. **Hand-back liability on the old Netbox.** Commit starts its hand-back clock; loss and write-off rules apply if it
   never reaches the warehouse (S6 §3 Money). Same-day timing makes a loss sweep less likely, but its existence as a
   liability may be booked early. *Unchecked.*
3. **Wrong custody after a failed swap** (ISS-SERVICE-42): if the swap failed after PROVISIONAL (deactivation
   mid-swap), custody of both Netboxes is wrong and a pickup names the old one the CSP holds (S6 §2 branches). Less
   likely here — the CSP says it was swapped and handled.
4. **Quality → bonus.** A swap commit resolves the task and sends a quality signal (lifecycles §Service task ASSIGNED
   → RESOLVED on swap committed); a late commit re-resolves and resends (ISS-SERVICE-04). This moves bonus
   *eligibility*, not a per-task line, so it is unlikely to appear as a deduction "against that task".
Why the CSP can't tell: **no information flow from money back to the task** (actions §CSP owner, "No earnings or quality
impact is shown"); custody moves on "a ping or the CSP's word" with no audit row (S6 §5 Precedents; lifecycles
§Netbox custody); and the CSP cannot tell whether the swap was really verified, because self-attested and automatic
commits are recorded as "system verified" (ISS-SERVICE-07) and the screen stops checking after the first miss
(actions §CSP owner, "retry the check").

### Q3 · What can change, and what can't?
- Hard limits fine: no change to pricing, customer ownership or the platform boundary (CO §5, §7).
- CSPP §11 gate: currently fails test 4 **Standing** (an unexplained wallet line cannot be shared with a peer
  without embarrassment) and the constraint **S1 "never left looking small"** (the CSP fears going back to the
  customer). The decision turns on **P4 "risk follows control"** (a Netbox is Wiom's device, CO §1; a device fault
  is not the CSP's to carry) and **E1 "no changes out of the blue"**. Also C4 "attribution comes from evidence"
  (CUS §3) — the CSP's own fault-reason pick is not attribution.
- Do not state commercial values (CSPP §11.6): any carry-fee or loss amount is for the people who set it.
- Settled: no graded or discretionary exceptions (CSPP §8) — a fix must be a rule for every CSP, not a manual refund.

### Q4 · What else moves?
Netbox custody of two Netboxes (Asset Custody OS); hand-back/loss sweeps (`netbox-recovery`); carry fee
(`carry-fee-accrual`); stock (`netbox-stock-order`); the wallet (`earnings-cycle-payout`); Quality OS (the swap
commit's quality signal, and "Quality OS updates the connection's Netbox type", lifecycles §Netbox swap). All
cross-workflow links **unchecked** (interdependence README).

### Q5 · What's broken or unknown nearby?
ISS-SERVICE-07 (overrides recorded as verified), ISS-SERVICE-05 (no ownership check; self-attest accepted from any
CSP), ISS-SERVICE-04 (late commit re-resolves), ISS-SERVICE-06 ("device replaced" written before any check),
ISS-SERVICE-42 (custody wrong after a late failure), ISS-SERVICE-46 (false "escalated to ops") — all S6 §6. Unknowns:
swap flag's prod value; how often automatic override commits (S6 §7).

### Q10 · Is this the right place to intervene?
The symptom shows in the wallet (another workflow), but the money is *set up* at step 6's commit, where custody of two
Netboxes moves with no audit row and with one carry-fee field left stale. Fixing the wallet line after the fact
treats the symptom; the commit is where the decision should be made and recorded. The weak lever is a dispute form;
the stronger levers are a **rule** at commit (SYS §4 Rules) and **information** back to the task (SYS §4 Information
flows).

### Q6 · How would we know it worked?
- Wallet deductions referencing a Netbox swapped in the last N days (any type) — should fall to those with a recorded,
  explained reason.
- New Netboxes in DEPLOYED that still accrue carry fee — should be zero.
- CSP contacts/disputes about swap-related deductions — should fall (beware EV E4: a drop may mean the channel broke).
- Swap commit-reason mix (verified vs CSP override vs automatic override) — watched so a money rule does not reward
  overrides.

### Options

| # | Option | Kind | Leverage |
|---|---|---|---|
| A | **Show the money on the task.** The restore task and swap-complete screen state what the swap sets in motion: return the old Netbox by when, what happens if it is not returned, and any wallet line linked to either Netbox with its reason. Remove any unbacked promise text. | Information flow at step 6/3 | Information flows |
| B | **One swap settlement at commit.** At Netbox swap: COMMITTED, the system records, once, the money outcome for both Netboxes: the new one leaves carry fee because it is DEPLOYED (fix the stale carry-fee state); the old one carries only a return obligation, with fault attribution decided later from evidence (its return check), not from the CSP's reason pick. Downstream workflows consume this decision instead of inferring their own. | Different place (custody commit, upstream of the wallet) | Rules + one fact, one owner |
| C | **Merge hand-back into the swap for faulty devices.** For a swap whose reason is a Netbox fault, the old Netbox's return becomes part of the same task (scan-back closes the swap's money), removing the separate hand-back clock and its loss sweep as an independent step that can fire on its own. | Removes/merges a step | Stock-and-flow |
| D | **Contest a wallet line from the task.** A listening channel: the CSP flags a deduction; the system reviews. | Weakest; adds a person | Listening (CSPP P9) |

### Recommendation: B, with A as its visible half

- **Rule (B):** a swap commit is the single point where the money consequences of moving two Netboxes are decided and
  recorded (C1). The new Netbox's carry-fee state is brought in line with DEPLOYED at the same moment its flags are
  cleared. The old Netbox enters a return obligation; any loss or charge on it follows only the existing governed
  rule, applied visibly, and device-fault attribution is settled by evidence on return (C4), not by the CSP's pick
  and not by the commit reason.
- **Information (A):** the restore task (still visible after completion) shows the swap's outcome: commit reason in
  plain words (checked, or not checked — so the CSP knows whether to worry about the box), the return obligation and
  its due time, and any wallet line tied to either Netbox with its reason. Swap screens stop promising anything the
  system does not record (ISS-SERVICE-46 precedent).
- **States:** no new custody states. If the carry-fee "state" is itself a lifecycle in another workflow, aligning it is
  a cross-workflow change → confirm with its owner (CUS §9.3 / CSPP §11.1 escalate if it changes a kind of truth).
- **Money:** no new payment or credit. If Wiom decides a device fault should reimburse something, that is a commercial
  decision for a person (CSPP §11.6), not part of this design.

**Q7 cost and shifted burden:** small-to-moderate build — a commit-time update in Asset Custody OS, a read of linked
wallet lines into the task view. Removes recurring burden from CSPs (chasing unexplained deductions) and from whoever
answers those disputes; shifts a little onto Asset Custody OS's owners (one more rule to keep) and onto the carry-fee
owner (consume the commit decision). Passes CSPP gate tests 3 and 4; supports E3 ("less to keep track of").

**Q8 outside the normal path:**
- Self-attested or automatic-override commits where the new Netbox does not actually work (ISS-SERVICE-07): the
  settlement must not treat them as verified; showing "not checked" lets the CSP decide whether to revisit the box.
- Swap failed after PROVISIONAL (ISS-SERVICE-42): custody is wrong; the settlement must not fire, and the case needs
  an owner — today nobody (ISS-SERVICE-46). Owner: Asset Custody OS team / Wiom ops, to be named by a person.
- Swap driven by another CSP's token (ISS-SERVICE-05): settlement must attach to the custody CSP, not the caller.
- Late commit on a closed task (ISS-SERVICE-04): the settlement must be idempotent per swap, not per resolution event.
- Old Netbox never returned: the existing loss rule applies — visibly, with warning, not as a surprise.
- Abuse: CSPs labelling every swap a device fault to dodge liability — attribution from return evidence closes it.

**Q4 (for the recommendation):** touches Asset Custody OS (commit), the carry-fee and hand-back rules in
`carry-fee-accrual` / `netbox-recovery`, the wallet in `earnings-cycle-payout`, the CSP app's restore drilldown.
Cross-workflow effects **unchecked**.

**Q5 (avoiding the issues):** does not use the commit reason or "device replaced" as proof (ISS-SERVICE-07, -06); keys
on the swap record, not on service task status (ISS-SERVICE-04); attaches to custody CSP, not caller (ISS-SERVICE-05);
does not promise a hand-off to ops (ISS-SERVICE-46).

### Known and assumed (Q9)
- **Assumption that could overturn it:** that the deduction is caused by the swap's custody moves (carry fee on the
  new Netbox or a hand-back liability on the old one). If it is unrelated to custody — e.g. a bonus-eligibility change
  from the quality verdict, or a different earnings item merely labelled with the task — then B fixes nothing and the
  answer is A alone (explain wallet lines) plus a look at the earnings workflow.
- Also assumed: no app text promises a credit. If a server-driven string does, removing it is urgent and cheap.
- **Data queries:**
  1. For this CSP: wallet ledger lines in the swap's week, with type, reason and any linked Netbox/task id.
  2. Across CSPs: wallet deductions within 7 days of a committed swap, grouped by deduction type; compare with
     CSPs who did not swap.
  3. New Netboxes moved CUSTODIED/IDLE → DEPLOYED by swap: count still carrying an active carry-fee state; any accrual
     after deployment.
  4. Old Netboxes moved to RETRIEVAL_PENDING by swap: time to return; share reaching loss/write-off; charges booked.
  5. Swap records: commit-reason distribution; share later followed by a reopen on the same connection.
  6. App remote strings / server message tables: any text containing "credit" on swap or restore screens.

### Questions for a person / implementation must confirm
- Person: is a Netbox hardware fault meant to be cost-free to the CSP? Who owns carry-fee accrual and the wallet
  line types? Who holds a failed swap (ISS-SERVICE-46)?
- Implementation: what carry-fee state the new Netbox keeps after commit and what reads it; what wallet line was
  written and from which service; whether any screen promises a credit.

### FACTS RELIED ON (P2)
1. No charge or payout for the swap itself — S6 §3 Money.
2. No payout or charge per service task; money only through the quality verdict — S4 §3; core §7.7.
3. Swap screens and their texts; the CSP picks the fault reason — actions §CSP owner swap rows; S6 §2 action 1.
4. Commit moves custody: old DEPLOYED → RETRIEVAL_PENDING (hand-back clock, loss/write-off sweeps); new CUSTODIED,
   IDLE → DEPLOYED (carry-fee flags cleared, state left as it was, no audit row) — lifecycles §Netbox custody; S6 §3.
5. Commit happens on a ping, self-attest after three misses, or automatic override at 20 min — lifecycles §Netbox swap;
   core §7.8.
6. Overrides recorded as system verified; screen stops checking after first miss — ISS-SERVICE-07 (S6 §6); actions
   §CSP owner "retry the check".
7. Swap commit resolves the task and sends a quality signal; late commit re-resolves — lifecycles §Service task;
   ISS-SERVICE-04.
8. CSP sees no earnings or quality impact on the task — actions §CSP owner "open the restore task".
9. Hand-offs to carry-fee-accrual, netbox-stock-order, netbox-recovery, earnings-cycle-payout — core §8.
10. Failed swap after PROVISIONAL leaves custody wrong — ISS-SERVICE-42 (S6 §2, §6).
11. Swap steps check no ownership — ISS-SERVICE-05 (S6 §3, §6).

### Files read for P2 (beyond P1's)
`steps/06-netbox-swap.md`; `steps/04-resolve-and-close.md`. (Global files as listed under P1.)

---

## P3 · Install-origin fault found on a restore visit, "handed off" to nobody

### Routing and what I read

No router row names an install-origin fault directly. Closest rows (core §5): "Cases stuck with nobody working them
after escalation or takeover" (Platform executor · Service task, Assignment · steps 5, 2); "The customer was
promised extra days that never came" (Customer · Legacy service record · step 7); and core §8's hand-off row from
`install-task-lifecycle`: "Installation defects as a class with a 24-hour deadline; no title maps to it today" (step
2). Read: actions §Technician, §CSP owner, §Customer, §Wiom CX user, §Platform executor; lifecycles §Service task
(class transitions, RECLASSIFIED_TO_PLATFORM), §Assignment (DIAGNOSED_NOT_CSP), §Restore task (direct close
unresolved), §Measures; S2, S3 (upstream: where the Technician diagnoses), S4 (the only exit the Technician has), S7
(compensation). Opened **S5** for one gap: what hand-off routes exist from a CSP to another executor (reclassify,
platform takeover) and whether any runs.

### Q1 · Where does it live?
- **Step 3 → step 4**: the Technician, on the restore drilldown, diagnoses an install-origin fault. The Technician's
  app offers only Resolve, calls, swap steps and a refused proof step (actions §Technician). "Start work, diagnose,
  escalate and the customer check exist in TAS but no live app sends them" (S3 §3).
- **Record:** the Service task (Support Resolution OS) stays in the class its title gave it (service issue, no
  internet), ASSIGNED to the CSP; the Restore task (TAS) sits in ASSIGNED_TECHNICIAN/ACCEPTED. The "hand-off" the
  customer was told about has **no record**: RECLASSIFIED_TO_PLATFORM and Assignment: DIAGNOSED_NOT_CSP have no caller
  (lifecycles §Service task, §Assignment); the unresolved close with reasons has no live app (lifecycles §Restore task
  → CANCELLED, direct close).
- **Upstream origin:** the defect was created in `install-task-lifecycle` (core §8, "In" row) — another workflow.
- **Actors:** Technician, CSP owner, Customer; possibly Wiom CX (if the customer calls again).

### Q2 · Why does it happen?
1. **The installation-defect class exists but nothing reaches it from a restore.** It has its own 24-hour deadline
   and goes to the CSP (lifecycles §Measures "Deadline"; S2 §3 "Executor"), but "no title maps to it today" (core §8).
   A Wiom CX title change to a class with a different deadline window "does nothing to the service task" (actions
   §Wiom CX user, "change the title"). So the system cannot even record the Technician's diagnosis.
2. **The only hand-off routes do not run.** Reclassify-to-platform has no caller; tier 2 only through a customer denial
   nothing calls; the platform executor has "no interface" and "the service task reads ASSIGNED, as if someone holds
   it" (S5 §2 branches; actions §Platform executor). Escalation timers are off in prod config (S5 §1).
3. **So people improvise.** The Technician's "different kind of work, handed off" is spoken, not recorded — exactly
   the case the settled CUS §7 rule forbids ("This case needs something outside the toolkit … Improvising is a
   breach"). Nobody can tell the customer whose job it is because the system holds no answer (core §7.10).
4. **The likely end states are both bad.** (a) The CSP taps Resolve to clear the card: the task resolves "whatever
   the connection check said" (core §7.2; S4 §3), the customer is not told and the legacy record stays OPEN (S4 §1);
   a later report becomes a reopen scored "as a new fault" (lifecycles §Measures). (b) Nobody acts: TAT breach at the
   deadline and long-open at 48 h on Quality OS's clock (S5 §3; lifecycles §Measures), but no one is prompted to finish.
5. **The customer's days.** Compensation follows the legacy record (hours from creation to resolution, matched to
   resolution buckets; repeat buckets when more than one service-type record falls in the plan cycle) and the
   customer backend's plan-extension call is commented out, so the apology quotes hours that are not added; the
   legacy system's own extension covers a single record only; which runs in prod is UNKNOWN (S7 §3; actions
   §Customer "Messages"). An outage spanning two records or two plan cycles is likely under-counted.

### Q3 · What can change, and what can't?
- Hard limits fine: the CSP keeps servicing the connection; Wiom keeps the customer (CO §7; ST §2).
- CSPP **P4 "risk follows control"**: "a correct install task" and the local infrastructure are the CSP's to carry
  and repair (CSPP §5 P4). So an install-origin fault on the CSP's own wiring is **not** a reason to move the case off
  the CSP. Only a fault in what Wiom controls (the Netbox, provisioning) justifies a different owner.
- CUS **C4 "attribution comes from evidence"**: the Technician's observation is evidence, not attribution; "unknown
  defaults to treating the customer as blameless". CUS **P4 "cooperation matters more than completion"** and **P2
  "our delay does not consume what they paid for"**: the customer's days lost to our (Wiom + CSP) delay are not spent.
- Settled (CUS §7): "Extend the case, we are nearly there — No"; "outside the toolkit — escalate or close as
  unresolvable"; "The ticket is closed, so it is fixed — No". These bound any design.
- Changing who owns "days owed" (legacy record → service task) is a C1 ownership change → escalate to a person
  (CUS §9.3). No thresholds stated.

### Q4 · What else moves?
Service task class/deadline (Support Resolution OS); Quality OS: resolution timeliness counts service-issue **and**
installation-defect tasks, so a class change does not escape scoring, but it changes the deadline (4 working hours →
24 calendar hours) (lifecycles §Measures); customer compensation (customer backend / legacy system, S7 §3);
`install-task-lifecycle` and `quality-compliance-ladder` (install quality, core §8) — **unchecked**; the platform
executor (no surface).

### Q5 · What's broken or unknown nearby?
ISS-SERVICE-01 (Resolve on the CSP's word; a false resolution returns as a reopen with a new deadline, S4 §6, S7 §6);
ISS-SERVICE-07 (every close recorded as system verified); ISS-SERVICE-02 (routes accept any caller; S5 §6: timers may
not be genuine); ISS-SERVICE-03 (Kapture closure scores on caller-supplied time). Unknowns: who works a platform task
(core §9); task scheduler on/off; which compensation path runs (S7 §7).

### Q10 · Is this the right place to intervene?
The fault began upstream at install (another workflow); preventing it there (an install accepted only on sustained
healthy readings, CUS §7 "closure is not evidence of restoration") is the deepest fix but is outside this folder.
Within this workflow, the problem is a **hand-off that should not exist**: the install-origin fault belongs to the
same CSP that holds the restore task (P4), so the right move is to *remove* the hand-off, keep one case, and record
the diagnosis as evidence. Leverage: **rules** (who owns an install-origin fault mid-restore) and **information
flows** (the diagnosis reaching install quality and the customer) (SYS §4).

### Q6 · How would we know it worked?
- Share of restore tasks on connections where a Technician recorded an install-origin diagnosis that end in
  sustained restoration (no reopen within the reopen window) vs end in a reopen or a second record.
- Time from first contact to restoration for such cases (measured over linked tasks, not per task).
- Count of service tasks per connection in the first months after install (install-defect leading indicator).
- Customer days lost vs days compensated, per case (the restorative obligation discharged, CUS P7).

### Options

| # | Option | Kind | Leverage |
|---|---|---|---|
| A | **No hand-off: same case, same CSP, diagnosis recorded.** The Technician records "fault present since install" as a fact on the existing task (TAS's diagnose action, made live); the task stays with the CSP, the deadline keeps counting from first intake, and the customer is told in plain words what is being done and by when. The fact feeds install quality for the installing CSP. | Removes a step (the hand-off) | Rules + information |
| B | **Reclassify in place to installation defect.** Make the existing class reachable mid-restore: the task's class changes to installation defect, counting from first intake (as a revived REDIRECTED task does); install quality hears it. | Same step, routing change | Rules |
| C | **Fix at install (upstream).** Install acceptance needs sustained healthy readings; an early-life fault returns to the install workflow, not to restore. | Different place in the journey (install-task-lifecycle) | Goals/rules upstream |
| D | **Hand to Wiom ops (platform).** Route install-origin faults to the platform executor. | Different owner | — rejected: no work surface, and P4 puts the wiring with the CSP |

### Recommendation: A (with B's attribution signal, not its deadline)

- **Who does what:** the CSP that holds the restore task finishes the job, whatever the fault's origin, because the
  wiring is its domain (CSPP P4). Only a fault in Wiom's device or provisioning moves ownership — and that route must
  be built with a real holder before anyone uses it (it does not exist today; actions §Platform executor).
- **States/rules:** no new states. The Technician's diagnosis is recorded on the task as evidence (C4). The deadline
  does **not** reset or lengthen: it keeps counting from the first intake (avoids B's 4 h → 24 h window becoming an
  escape hatch). Resolution still needs restoration; the CSP must not close it to clear the card (ISS-SERVICE-01 is a
  hazard this design must not lean on; making Resolve gated is the implementation stage's adjacent question).
- **Information:** the customer gets one plain status after the visit — the fault was found, the same team is fixing
  it, the expected time — and is not asked to repeat the story (the chat should show this case; see P1's
  recommendation). The CSP sees the case is still theirs.
- **Attribution (from B):** the install-origin fact flows to install quality for whoever installed (unchecked
  cross-workflow), not as a penalty on the restore.
- **Money / days owed:** the customer's lost days are counted over the whole case — first contact to sustained
  restoration across linked tasks — and the system decides and records what is owed (CUS P2, P7; restorative
  obligation, CUS §6). Today's announced-but-not-applied extension must be decided either way, not left silent.
  Where that obligation lives (legacy record vs service task) is an ownership question → a person decides.

**Q7 cost and shifted burden:** low-to-moderate build — make an existing TAS action live in the Technician's/CSP app,
a status message, carry the first-intake time into compensation. Burden shifts **onto the CSP** (no escape from an
install-origin fault; more work on that visit) — legitimate under P4, but CSPP F4/E2 mean the work must be paced
fairly, and CSPP S2 means the diagnosis must not read as blame. Burden comes **off the customer** (no re-telling) and
off Wiom CX (no orphaned hand-off to chase). A compensation decision may raise Wiom's cost per case — the price of
CUS P2.

**Q8 outside the normal path:**
- The installing CSP differs from today's CSP (reassignment; CSP exit) — intake routes to the newest connection's CSP
  (S2 §3); the restore CSP fixes it, and attribution goes to the installer. Who carries cost then is a person's call.
- Fault genuinely in Wiom's device/provisioning — needs a real Wiom holder; until built, the case must stay visible
  to Wiom CX rather than be parked with the platform executor.
- Fix needs materials or more time than the deadline — CUS §7 forbids open-ended extension: the case is escalated for
  a toolkit review or closed cleanly as unresolvable, with the customer's days owed recorded (P7).
- Customer not home / refuses rewiring — existing unresolved reasons (lifecycles §Restore task direct close), none live.
- Gaming: CSPs labelling ordinary faults "since install" to shift blame to installers — attribution must come from
  evidence (connection history since install), not the label (C4).
- Two records already open (P1 pattern) — attach to the first.

**Q4 (for the recommendation):** TAS restore task (diagnosis recorded), Support Resolution OS (deadline unchanged),
Quality OS (install-origin fact; resolution timeliness unchanged), customer compensation path, install quality in
`install-task-lifecycle` / `quality-compliance-ladder` (unchecked).

**Q5 (avoiding the issues):** does not route to the platform executor (no surface); does not rely on escalation
timers (S5 §1); does not treat RESOLVED as restoration (ISS-SERVICE-01/-07); does not use caller-supplied times
(ISS-SERVICE-03); does not count a reopen as a new fault (S7 §6).

### Known and assumed (Q9)
- **Assumption that could overturn it:** that the install-origin fault is in the CSP's wiring (its control). If such
  faults are mostly in Wiom's device or provisioning, P4 puts them with Wiom, A is wrong, and the answer is to build a
  real Wiom holder (a working platform route) first.
- Also assumed: the restore CSP usually is the installing CSP.
- **Data queries:**
  1. Service tasks on connections in their first months after install, as a share of all service tasks; repeat rate
     on the same connection.
  2. For those: Netbox swap rate and commit reason (device fault) vs no swap (wiring) — proxy for whose control.
  3. Connections where the restore CSP ≠ installing CSP (needs install records from `install-task-lifecycle`).
  4. Kapture titles / notes mentioning installation on internet-problem records; how they classified (likely
     REDIRECTED or service issue).
  5. Legacy records per customer per plan cycle for these connections, and compensation actually applied
     (extension days, coupons) vs apology hours quoted.

### Questions for a person / implementation must confirm
- Person: who owns install-origin faults when the installer is a different CSP; who should own "days owed" (legacy
  record or service task); is there to be a Wiom holder for device/provisioning faults (core §9, owner ruling UNKNOWN).
- Implementation: TAS's diagnose action and what it stores; how first-intake time reaches compensation; whether any
  install-quality path accepts a restore-time diagnosis.

### FACTS RELIED ON (P3)
1. Installation-defect class exists, 24-hour deadline, goes to the CSP; no title maps to it — core §8; S2 §3;
   lifecycles §Measures "Deadline", §Service task CLASSIFIED → ASSIGNED.
2. Diagnose/escalate/start-work exist in TAS, no live app — S3 §3; actions §Technician (only Resolve, calls, swap).
3. RECLASSIFIED_TO_PLATFORM and DIAGNOSED_NOT_CSP have no caller — lifecycles §Service task, §Assignment; S5 §2.
4. Unresolved close with ten reasons has no live app — lifecycles §Restore task → CANCELLED.
5. Title change to a different deadline window does nothing — actions §Wiom CX user "change the title".
6. Platform executor has no interface; task reads ASSIGNED — actions §Platform executor; core §7.4.
7. Escalation timers on scheduler off in prod config — S5 §1; core §7.3.
8. Resolve resolves regardless of check; legacy record stays OPEN; customer not told — core §7.1–7.2; S4 §1, §3.
9. Reopen is a new task; Quality OS ignores lineage, scores recurrence as new — lifecycles §Measures; S7 §3.
10. Resolution timeliness counts service-issue and installation-defect tasks — lifecycles §Measures.
11. TAT breach at deadline (on); long-open at 48 h on Quality OS clock — S5 §3; lifecycles §Measures.
12. Compensation follows legacy record; repeat buckets by plan cycle; plan extension commented out; legacy extension
    single record; prod path UNKNOWN — S7 §3, §7.
13. Intake routes by newest connection's CSP — S2 §3; core §7.5.
14. Install-task-lifecycle hand-off — core §8.

### Files read for P3 (beyond P1's and P2's)
`steps/05-escalation.md`.

---

## All files read (whole round)
- `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`
- `context/02-workflow-context/service-task-to-resolution/00-core.md`, `01-actions.md`, `02-lifecycles.md`
- `steps/01-problem-raised.md`, `02-service-task-created.md`, `03-csp-works-task.md`, `04-resolve-and-close.md`,
  `05-escalation.md`, `06-netbox-swap.md`, `07-reopen-and-after.md` (all seven; S3, S5, S7 opened for named gaps)
- `context/03-interdependence-context/README.md` (placeholder; no facts)
- `context/00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`
- `context/01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`,
  `12-Wiom-CSP-OS-Principles-WIP.md`, `15-Wiom-Evidence-Principles-WIP.md`
- The problem file `r3-problems.md` and the prompt. Not read: terminology file (no word was unclear), personas,
  any `_maintainer/` of the workflow folder, any code.
