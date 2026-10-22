# Round 4 answers: service-task-to-resolution

Solver: round 4, 2026-10-15. The problems file numbers the problems N1–N3; the sections below are P1 = N1, P2 = N2,
P3 = N3. Each was treated on its own. Folder references are to
`context/04-workflow-context/service-task-to-resolution/` unless a sibling folder is named; sibling references are to
the frozen copies at commit 2fd8288. The interdependence context is not built (its README says so), so every effect
across workflows below is checked only against the hand-off tables and the sibling files named, and is otherwise
unchecked.

---

## P1. CSP owner: the wallet dips after service work, and nothing says which task cost what

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| Each service task "cost me or earned me" something | **Wrong as a picture of the code.** No service task carries a payout or a charge. Compensation OS reads no service-task, restore or swap event (core §2 CSP owner row; core §7 item 7; step 3 §3 "Money"; step 4 §3 "Money"). Nothing a CSP does on a restore task is paid. The only payment message tied to a task is the Technician App's "₹20 for every task completed within the defined time", which nothing in the code read pays (01-actions, Technician App: Resolve; ISS-SERVICE-48 (High)). If the owner's sense of "earned" comes from his Technicians, it rests on that false screen |
| The wallet "shows a lower number" some weeks | **Plausible, through routes that never name a task.** Service work reaches the CSP's money three ways, all indirect: (1) a Netbox swap made in Wiom Hub leaves custody on the wrong Netbox, so carry fee charges the CSP daily for the Netbox now at the home, the carry-fee cap recall sends that Netbox to a hand-back the CSP cannot meet, and the hand-back sweep then prices a Path A loss on the wallet (step 6 §3 "Money"; ISS-SERVICE-65 (Critical)); (2) an app swap, if its flag is on, sends the old Netbox to hand-back, and a missed hand-back window becomes a Path A loss on the wallet (02-lifecycles, Netbox custody: DEPLOYED → RETRIEVAL_PENDING; netbox-recovery step 8 "Hand-back timeout"); (3) the quality verdict, fed by service tasks' turnaround and long-open rows and customer ratings, can cost the cycle's Bonus, which shows as a Bonus that never arrives rather than as a debit, and only while Quality OS's cycle-closed emission switch is on (off by `code default`) (02-lifecycles, Measures and clocks, "Bonus hand-off") |
| "Too many jobs pile up before I even notice the dip" | **True, and built in.** Each route above runs on a delay: carry fee starts only after the Carry Fee Idle Days Threshold (7 days, `code default`), charges on charge dates, and recalls at the cap (25 units, `code default`) (step 6 §3; netbox-recovery 02-lifecycles, Carry fee); Path A follows the hand-back window (set at deployment, no `code default`) and then a collection date after a cool-off (netbox-recovery step 6 §3 "Collection"); a Bonus outcome comes once per earning period (02-lifecycles, Bonus hand-off) |
| "I can't match any one entry back to the house it came from" | **True.** The deduction breakdown lists each Netbox with its identifier and amount, with no pickup task, loss reason or date (netbox-recovery 01-actions, CSP app: open a deduction breakdown); the Netbox tab's charge lists give no cause, task or loss date (netbox-recovery 01-actions, CSP app: open the Netbox tab); nothing on a carry-fee charge names the swap (01-actions, Wiom Hub: swap the Netbox); the quality screen shows counts only, never which tasks (01-actions, CSP app: see the quality status); the restore task screens show no earnings or quality impact (01-actions, CSP app: open the restore task). After a Wiom Hub swap the charge names a Netbox the CSP's records call stock, which is in fact at a customer's home, so even the Netbox identifier points him the wrong way |

### Q1. Where does this problem live?

- **Where it shows:** the CSP owner's wallet, earnings and Netbox tab (netbox-recovery 01-actions, CSP owner: check the
  wallet and dues, open a deduction breakdown, open the Netbox tab) and the quality screen (01-actions, CSP app: see
  the quality status).
- **Where it starts:**
  - Step 6, Netbox swap, the Wiom Hub branch: staff with the change-device permission swap the Netbox through the
    inventory system; Netbox custody, Netbox swap, the service task and the restore task do not move (01-actions,
    Wiom Hub: swap the Netbox; step 6 §1 and its second sequence diagram). Record: Netbox custody (Asset Custody OS),
    then Carry fee (Asset Custody OS), then the carry-fee debit (Compensation OS) and CSP due (Payment Settlement
    OS).
  - Step 6, the app swap's commit: Netbox custody: DEPLOYED → RETRIEVAL_PENDING for the old Netbox
    (02-lifecycles, Netbox custody), then netbox-recovery step 8's hand-back sweep (Netbox custody:
    RETRIEVAL_PENDING → LOST, Path A).
  - Steps 4 and 5: the quality signal and the TAT breach signal write the resolution score row, which feeds the
    quality verdict and tier band (02-lifecycles, Measures and clocks; step 4 §3 "Money"; step 5 §3 "Money").
- **Actor:** the CSP owner (and his Admins, who act as the owner: 01-actions, Admin). The staff member who does the
  Wiom Hub swap is the actor whose action starts the money, from a team the folder records as UNKNOWN (step 6 §7).

Parts read: core in full; 01-actions CSP owner, Admin, Technician, Wiom CX team; 02-lifecycles Service task, Restore
task, Netbox swap, Netbox custody, Measures and clocks; steps 4, 5, 7 (router row for quality, verdict and bonus),
step 6 (router row for a Wiom Hub swap's carry fee and recall), step 3 (router row for what the CSP can see of past
restore work).

### Q2. Why does it happen?

1. **No money rule links a task to money**, so there is nothing per task to show (core §7 item 7). The owner's
   mental model (task in, money in or out) has no counterpart in the code.
2. **The money that does move follows custody, and custody is wrong after the swap that is actually used.** The app
   swap's entry is a remote flag, off by `code default`, so on the main path the Wiom Hub swap is the only swap
   (core §7 item 8; step 6 §1). It never reaches Asset Custody OS. Custody keeps the removed Netbox DEPLOYED on the
   connection and the new one in the CSP's stock, and carry fee picks Netboxes by custody state alone (step 6 §3
   "Custody" and "Money"). The CSP is charged for a Netbox that a Wiom staff member placed in a customer's home.
3. **Delays hide the cause.** Threshold, charge dates, cap, hand-back window and collection dates put weeks between
   the visit and the debit (rows above). By then the owner has done many visits, which is exactly what he reports.
4. **The information that would join them is absent.** Money rows carry a Netbox and an amount; the swap lives only
   in the inventory system's swap audit (step 6 §1 "Owners of the truth"); the quality screen names no task. Nothing
   tells the CSP of a Wiom Hub swap (01-actions, Wiom Hub: swap the Netbox).
5. **The quality route is real but mostly off, and partly unfair when on.** A task counts in resolution timeliness
   and long-open only once it has a resolution score row, and an open task gets one only from the TAT breach timer on
   the callback scheduler (off by `code default`) (ISS-SERVICE-62 (High)); a task a connection deactivation ends
   counts as a long-open breach the CSP could not prevent (ISS-SERVICE-66 (Critical)); ratings are credited to the
   customer's current CSP and counted per post (ISS-SERVICE-61 (Critical)); and the verdict reaches Compensation OS
   only with the emission switch on (02-lifecycles, Bonus hand-off).

### Q4. What else moves if I change it?

- **Netbox custody** is shared with netbox-recovery (core §8 Shared row; netbox-recovery core §8 Shared row,
  `netbox-swap`). Moving custody at a Wiom Hub swap changes which Netbox a later deactivation start sends into
  recovery and which one a pickup names (netbox-recovery 02-lifecycles, Netbox custody: CUSTODIED, IDLE → DEPLOYED
  "Takes over the old Netbox's connection and customer"); it starts a hand-back clock on the removed Netbox, with
  its Path A and write-off sweeps (same file, DEPLOYED → RETRIEVAL_PENDING); it changes neither the CSP's Outstanding
  Netbox Count nor its Netbox credit (ordering room), since both Netboxes stay in counted states (netbox-recovery
  02-lifecycles, Measures and clocks).
- **Carry fee:** the new Netbox stops being charged once DEPLOYED (step 6 §3 "Custody"); its stale carry-fee value
  stays and resumes when it next reaches stock (netbox-recovery 02-lifecycles, Carry fee, "Stays in step by"). The
  free allowance slot it held goes back to a Netbox really in stock.
- **Money already taken:** carry-fee debits, recalls and Path A dues already made on Netboxes at homes (Compensation
  OS; Payment Settlement OS CSP dues). Reversing them uses Payment Settlement OS's reversal routes, which pick the
  newest due for a Netbox and can refund the wrong one (ISS-NBREC-16, netbox-recovery step 6 §6).
- **Inventory system and legacy installation service:** the Wiom Hub swap already writes the swap audit and emits
  *device swapped*, which closes an older pickup task (01-actions, Wiom Hub: swap the Netbox).
- **Quality OS:** a committed swap updates the connection's Netbox type (02-lifecycles, Netbox swap
  PROVISIONAL → COMMITTED) and resolves the service task, which writes a resolution score row; a late commit rewrites
  a row in place (ISS-SERVICE-04 (Critical)).
- **Unchecked:** `carry-fee-accrual`, `earnings-cycle-payout`, `netbox-stock-order` have no folder.

### Q10. Is this the right place to intervene?

The symptom shows at the wallet, which belongs to netbox-recovery and the earnings workflow. It starts upstream, in
step 6, where a swap changes a Netbox at a home without telling custody, and in steps 4 and 5, where scoring happens
out of the CSP's sight. Two leverage points fit (`10-Wiom-Systems-Thinking` §2, "someone acts against their own
interest… cannot see the consequence" and "everyone is following the rules and the outcome is still wrong"):

- **Rules (Meadows 5):** custody does not follow the swap that is actually used. Explaining a wrong charge better
  does not make it right; it has to stop at the swap.
- **Information flows (Meadows 6):** even correct charges cannot be traced to a house or a task.

Removing the need for a step works here: if the Wiom Hub swap is merged into the same custody move as the app swap,
the separate "custody-blind" path disappears, and with it the main way service work costs the CSP money. Improving
the wallet's wording alone would be the weaker move, and would breach step 6's hazard (ISS-SERVICE-65: must not read
carry-fee debits, recalls or Path A losses as charges for stock the CSP holds).

### Q3. What can change, and what can't?

- **Hard limits** (`00-Wiom-Company-Context` §5): cash-flow fit and the platform test are not strained; nothing here
  touches customer pricing, collection or the customer relationship (§7). Scale and automation favour fixing at the
  source over explaining by support calls.
- **Settled positions** (`02-Wiom-Strategic-Tradeoffs`): none is reversed. Tradeoff 7 (neutral rules) is served: the
  same custody rule for every CSP. The settled "show them a monthly dashboard so they feel calm — No"
  (`12-…CSP-OS-Principles` §8) is not what is proposed; the proposal puts the cause on rows the CSP already sees.
- **CSP OS gate** (`12-…` §2, §5, §7, binding §11): the current behaviour fails P4 (risk follows control: the CSP is
  charged for a Netbox a Wiom staff member moved, and for a recall it cannot meet), P8 (they see their own work),
  E1 (no changes out of the blue) and E3 (less to keep track of). Gate test 4 ("standing"): a CSP could not share
  "you paid carry fee on a Netbox installed in a customer's home" without embarrassment for Wiom. The proposal must
  pass all four; see the recommendation.
- **Owning OS, Compensation OS** (owns carry fee, CSP payout and Bonus: `Wiom-System-Terminology` §2.1;
  `02-os-context/01-csp-os/Compensation_OS_v3.md`):
  - INV-COMP-03: every debit, carry fee included, is trigger-based and deterministic, with no manual penalty path.
    A one-off correction of past debits must be a rule applied to every affected CSP, not case-by-case relief.
  - E1 in its primitive table ("money already earned is never clawed back") and INV-COMP-02 (entitlement records are
    immutable): corrections are forward entries that return money, never rewrites of history.
  - "Visibility before consequence" (OSTF §4.9, its §2 table) and message block MB-COMP-008 ("NetBox [ID] has been
    idle for [C05] days. Daily carry fee of ₹[C04] will apply from tomorrow"): the OS expects a per-Netbox notice
    before carry fee starts. **Divergence to flag:** in the code the daily deduction notice sits behind a remote flag,
    off by `code default` (netbox-recovery 01-actions, CSP app: see the daily deduction notice), so on the main path
    no notice comes before the charge.
  - §12 Non-goals and T-COMP-05: the Bonus is not computed on Service Resolution; the tier comes from Service
    Stability only. **Divergence to flag:** in the code one failing metric of four, including resolution timeliness
    and long-open, sets the tier band to none and loses the Bonus (02-lifecycles, Measures and clocks, "Quality
    verdict"). The pending v2.6 rewrite of INV-COMP-04 (verdict COMPLIANT alone gates the Bonus) may make the code's
    behaviour the intended one. That is a question for a person, not something this design settles.
- **Asset Custody OS** (read for P3, and relevant here because the record whose state is wrong is custody): every
  DEVICE_SWAP traces to a complaint (ASM-ACO-09) and is atomic (INV-ACO-19); corrections are forward-only
  (INV-ACO-02). The Wiom Hub swap breaks ASM-ACO-09 today. The pending Faulty Device Replacement amendment would make
  a fault Wiom's cost, with no carry fee and no loss charge during a 1-for-1 fault swap (INV-ACO-REPLACEMENT-01,
  PENDING).

### Options

| # | Option | Kind | What changes | Main weakness |
|---|---|---|---|---|
| A | **Label the money:** every carry-fee debit, Path A and Path B due and Bonus outcome shown to the CSP carries its cause (the event, its date, the Netbox, the connection's locality, and the service task or swap where one exists), on the deduction breakdown, the Netbox tab's charge lists and the wallet | Information, at the wallet (a different place in the journey) | Extends rows that already exist (netbox-recovery step 6 §5 precedent: the charge lists already show per-Netbox dues with amount and date) | Alone, it labels wrong charges as stock charges, which ISS-SERVICE-65's hazard forbids, and leaves the money wrongly taken |
| B | **Merge the two swaps:** the Wiom Hub swap commits through Asset Custody OS like an app swap, tied to the connection's open service task; plus a one-time correction of custody and of the money already taken on Netboxes the swap audit shows went into homes | Removes a step (the custody-blind path) | Stops the main service-side source of wrong debits at its start | Needs staff to name the service task, and a correction rule for past charges |
| C | **Show quality per task:** the restore drilldown and the older-work archive say what each task did to quality (on time, late, long-open breach, ended by the connection closing, not scored), and the quality screen lists the tasks behind each count | Information, at the task (step 4) | Answers the "am I losing on service work" question for the Bonus route | Leaves the Netbox charges, the real wallet debits, untouched |
| D | **Price fault swaps at zero for the CSP:** adopt the pending fault-replacement rule, so a 1-for-1 fault swap carries no carry fee and no loss charge on either Netbox during the swap window, and a faulty Netbox's hand-back is Wiom's cost | Rule (money) | Removes the CSP's exposure even where custody lags | Needs the pending amendment decided; does not fix custody naming the wrong Netbox, so pickups and counts stay wrong |

### Recommendation: B, with A's cause carried on every Netbox-driven money row, and C's per-task quality line

**Rules and states.**
1. A Netbox swap in Wiom Hub becomes a custody event. Staff pick the connection's open service task (or the Hub
   opens one, as call-centre intake, so ASM-ACO-09's "every swap traces to a complaint" holds). Wiom Hub sends the
   swap to Support Resolution OS and Asset Custody OS, which run the same eligibility guards as the app swap (old
   Netbox DEPLOYED on this connection, new one CUSTODIED or IDLE, same CSP: step 6 §3 "Eligibility") before the
   inventory system asks the Netbox remote service to change it. On success, custody moves exactly as an app swap's
   commit does: Netbox custody: DEPLOYED → RETRIEVAL_PENDING (old), Netbox custody: CUSTODIED, IDLE → DEPLOYED (new),
   and the service task resolves. No new states are added.
2. **One-time correction, as a rule for every CSP** (INV-COMP-03): for each Wiom Hub swap in the inventory system's
   swap audit since the start of that path, Asset Custody OS writes a forward-effective custody correction
   (INV-ACO-02), and every carry-fee debit, cap recall and Path A due on the new Netbox dated after its swap is
   reversed to where it was taken from. Path A losses on Netboxes that were in a home are reversed the way a rescue
   reverses (the loss reversal request, which looks up the newest loss due for this CSP and this Netbox), never
   through the custody scan's route, which takes the newest due for the Netbox from any CSP or kind (netbox-recovery
   step 6 §2 and §6, ISS-NBREC-16).
3. Whether a fault swap's old Netbox should cost the CSP anything if its hand-back lapses is the pending fault
   amendment's question (option D); this design leaves the current hand-back rules in place and names it as a
   question for a person.

**Information flow.**
4. Every carry-fee debit, Path A due and Path B due carries its cause, using fields the records already hold: the
   custody event that started it (swap commit, cap recall, hand-back timeout, report unable), its date, and, for a
   swap, the service task and the connection's locality. The deduction breakdown and the Netbox tab's lists show it
   in one short line per Netbox ("Netbox 1234 · old box from the swap at [locality] on 3 Oct · not handed back by
   10 Oct"). No customer name (CSP OS P8).
5. The restore drilldown and the older-work archive show, after a swap, the old Netbox's hand-back line with its date,
   and after close, the task's quality outcome in plain words (on time, late, open more than 48 hours, ended by the
   connection closing). Deactivation-ended tasks are labelled as such, not as the CSP's breach, so the line does not
   teach the CSP that long-open measures stalled work (ISS-SERVICE-66 hazard). The quality screen lists the tasks
   behind each count.
6. Where earnings show, one plain line: service tasks carry no per-task payment or charge. The Technician App's
   "₹20 for every task" screen is removed (ISS-SERVICE-48); it promises money nothing pays.

**Money.** No new charge or payout. The correction returns money once. Going forward, Wiom carries the carry fee on a
Netbox it placed in a home, which is the correct owner under P4.

**Who does what.** Wiom Hub staff pick (or open) a service task before a swap. The Wiom Finance team approves the
one-time correction's totals; Payment Settlement OS executes it. The CSP does nothing new.

**Gate check** (`12-…` §2): (1) and (2) customers: no change to the customer's service; the home's Netbox is unchanged
by the correction. (3) Taking part: removes a charge a CSP could not control. (4) Standing: every line is shareable,
and the false ₹20 promise goes. Design aims: the CSP learns the cause where he already looks, with no new screen
(E3).

**Total cost and shifted burden (Q7).** Building: moderate. Wiom Hub, the inventory system, Support Resolution OS and
Asset Custody OS must agree on one swap call; cause fields on carry-fee and due events (Compensation OS, Payment
Settlement OS) and app lines are small. The one-time correction is a data job plus a Finance review. Running: none
beyond today's swap. Shifted burden: a small step for Wiom Hub staff (picking a task); Wiom absorbs carry fee it now
charges wrongly (`00-Wiom-Company-Context` §4 Financial: Netboxes are Wiom's capital, and a mis-recorded one hides
where it really earns). The benefit is worth it: the alternative is a CSP absorbing unexplained debits, which this
persona answers by carrying doubt or calling support (`13-CSP-Persona` §3 "Will not").

**Cases outside the normal path (Q8), and who handles them.**
- A Wiom Hub swap typed with another home's Netbox: today the server checks neither status (01-actions, Wiom Hub:
  swap the Netbox); under the design Asset Custody OS's guards refuse a Netbox not DEPLOYED on this connection, and
  staff see the refusal. Staff handle it.
- A new Netbox not in this CSP's stock (Wiom staff bring their own, or another CSP's): the same-CSP guard refuses.
  Who supplies a Netbox from outside the CSP's stock, and how custody records it, is a question for a person.
- The remote change fails after the guards pass: custody must move only once the Netbox remote service confirms
  (INV-ACO-19, atomic); whether that service reverses on its own after a failure is UNKNOWN (step 6 §7). The
  implementation stage settles it.
- A past swap whose new Netbox has since been deactivated, recalled, marked LOST or written off: the correction must
  reverse money, not reopen custody episodes that have ended; a WRITTEN_OFF Netbox has no due, so nothing moves
  (netbox-recovery step 6 §3 "Write-off"). Finance reviews the totals.
- A CSP that has exited: refunds land after the wallet closed at CSP exit: S5 (netbox-recovery step 6 §3 "Exit").
  Finance handles them by hand.
- Abuse: a CSP claiming a swap happened to avoid carry fee. Only swaps in the inventory system's swap audit or in
  Asset Custody OS count; a CSP's word moves nothing.
- A Bonus lost on a verdict already taken stays lost: verdicts are final once taken (02-lifecycles, Measures and
  clocks). The per-task quality line explains it; it does not reopen it.

**What else moves (Q4)** as listed above: custody of both Netboxes, pickups that later name the right Netbox, the
hand-back clock on the old one, carry fee and the free allowance, dues and their reversals, the service task's
resolution and its quality row.

**Issues it touches and how it avoids leaning on them (Q5).**
- ISS-SERVICE-65 (Critical): fixed at the source, and the hazard's demand ("a fix must say what happens to charges,
  recalls and losses already made") is met by rule 2.
- ISS-SERVICE-05 (Critical), swap steps check no ownership: the Hub path adds a staff identity and the guards; the
  design does not rely on the app swap's actor being accountable.
- ISS-SERVICE-42 (Critical), custody wrong after a swap fails past the provisional step: the design does not read
  custody as truth for those cases; the correction's input is the inventory swap audit, not custody.
- ISS-SERVICE-04 (Critical), a late swap commit re-resolves a closed task: the quality line reads the row as it
  stands and says so; nothing here pays on RESOLVED.
- ISS-SERVICE-66 (Critical) and ISS-SERVICE-62 (High): the quality line labels deactivation-ended tasks and tasks
  that never got a row, rather than presenting long-open as stalled work.
- ISS-SERVICE-61 (Critical): ratings are not shown per task, because they are not tied to one.
- ISS-NBREC-16, ISS-NBREC-79 (netbox-recovery step 6 and 8 hazards): reversals filter by holder and kind; a hand-back
  timeout on a Netbox that reached the warehouse is not treated as proof of loss.

### Q6. How would we know it worked?

Measured from the systems of record (Asset Custody OS, Compensation OS, Payment Settlement OS), weekly per CSP, since a
monthly average hides the bad weeks (`12-…CSP-OS-Principles` §3, "judge by the week"):
- Carry-fee units and debits on Netboxes the inventory system's swap audit shows installed in a home: should fall to
  zero after the merge, and the one-time correction should return the past total.
- Wiom Hub swaps with no matching Asset Custody OS swap record: zero.
- Path A dues with loss reason hand-back timeout on Netboxes that left a home through a swap commit, before and after.
- Share of CSP-visible debits that carry a cause: all of them.
- CSP support contacts about unexplained deductions (the Help page's report and trust-line calls), per week. This is
  a reported signal, not a canonical one (`15-…Evidence` E1), and a fall could also mean the reporting path broke (E4).
- Technician App: the ₹20 screen no longer shown.

### Known and assumed (Q9)

**The one assumption that could overturn it:** that this owner's dips come from Netbox events tied to service visits
(Wiom Hub swaps, or swapped-out Netboxes timing out), and not from pickups, a Bonus that never arrived, or ordinary
week-to-week variation in base CSP payout. If Wiom Hub swaps are rare, the custody fix is still right but does not
answer him, and the cause line (rule 4) carries most of the value.

Data queries I would run (no data access; `15-Wiom-Evidence-Principles` §4: the canonical source is the system of
record, so each query reads Payment Settlement OS dues, Compensation OS entries and Asset Custody OS custody, not a
dashboard figure):
1. For this CSP, the last 12 weeks: every wallet and Security Deposit debit by kind (carry fee, Path A, Path B, loss
   excess), with Netbox identifier, custody event and date; join the Netbox identifier to the inventory system's swap
   audit as the new Netbox, and to Asset Custody OS swap records. Share of debit value on Netboxes swapped into homes.
2. Across CSPs: Wiom Hub swaps per week, and the custody state of each new Netbox 7 and 30 days after the swap
   (expect CUSTODIED or IDLE, which confirms the gap at scale).
3. Carry-fee units charged on Netboxes whose last ping comes from a customer connection (router outage detection's
   device status by Netbox), i.e. charged as stock while online at a home.
4. Path A dues with loss reason hand-back timeout on Netboxes that entered RETRIEVAL_PENDING through a swap commit,
   and how many of those later reached the warehouse (a warehouse return reverses nothing: netbox-recovery step 8 §3).
5. Quality OS cycle verdicts for this CSP, the failing metric in each, the long-open rows ended by a deactivation,
   and whether the cycle-closed emission switch was on in each period; Compensation OS Bonus entitlements, zero or
   not.
6. Live values of the app swap flag, Asset Custody OS's callback scheduler, the emission switch, the carry-fee rate
   (Rate Card) and the hand-back window. The folder gives only `code default` values.

### Questions for a person

- Which staff team holds Wiom Hub's change-device permission, and do they swap during a service case or on their own
  (step 6 §7)?
- Should a fault swap ever cost the CSP: the pending fault-replacement amendment (INV-ACO-REPLACEMENT-01)?
- Is the Bonus meant to depend on resolution timeliness and long-open (code) or on Service Stability only
  (Compensation OS T-COMP-05, §12)?
- Who supplies, and who holds in custody, a replacement Netbox that does not come from the CSP's own stock?

### What the implementation stage must confirm in code

The inventory system's swap route and Wiom Hub's call into it; whether the Netbox remote service's change is
reversible; the fields carry-fee and due events already hold (custody event, dates); that the loss reversal request
route filters by CSP and Netbox as the sibling folder says; the Technician App's pay screen source.

### FACTS RELIED ON

- No payout or charge per service task; Compensation OS reads no service-task, restore or swap event: core §2 CSP
  owner row; core §7 item 7; step 3 §3; step 4 §3; step 6 §3 "Money".
- Technician App promises ₹20 per task, which nothing pays: 01-actions, Technician App: Resolve (ISS-SERVICE-48).
- App swap entry is a remote flag, off by `code default`; the Wiom Hub swap needs only a staff permission and is the
  only swap on the main path: core §7 item 8; step 6 §1.
- Wiom Hub swap moves no custody, swap, service-task or restore record; writes the inventory swap audit and emits
  *device swapped*, read only by the legacy installation service; checks neither Netbox's status; tells nobody:
  01-actions, Wiom Hub: swap the Netbox; step 6 §2 second diagram.
- After a Wiom Hub swap, carry fee charges the new Netbox as stock past the Carry Fee Idle Days Threshold (7 days,
  `code default`), takes a free-allowance slot or charges one unit a day as a carry-fee debit on the wallet; at the
  cap (25 units, `code default`) the cap recall moves it to RETRIEVAL_PENDING, a system return the CSP cannot
  cancel; the hand-back sweep then marks it LOST and Compensation OS prices Path A; nothing names the swap: step 6 §3
  "Money"; netbox-recovery 02-lifecycles, Carry fee.
- App swap commit: Netbox custody: DEPLOYED → RETRIEVAL_PENDING (old) and CUSTODIED, IDLE → DEPLOYED (new); carry
  fee never charges a DEPLOYED Netbox; the new Netbox's carry-fee value is left in place: 02-lifecycles, Netbox
  custody; step 6 §3 "Custody"; netbox-recovery 02-lifecycles, Carry fee "Stays in step by".
- Hand-back sweep: RETRIEVAL_PENDING → LOST past the hand-back window, read from state and start date alone, priced
  Path A: netbox-recovery 02-lifecycles, Netbox custody; step 8 §3 "Hand-back timeout".
- Path A collects from the wallet on a collection date after a cool-off; Path B from the CSP's Security Deposit:
  netbox-recovery step 6 §3 "Collection".
- Deduction breakdown rows carry Netbox and amount only, no task, reason or date; Netbox tab charge lists give no
  cause, task or loss date; daily deduction notice behind a remote flag off by `code default`: netbox-recovery
  01-actions, CSP owner.
- Quality screen shows counts only, never which tasks; restore screens show no earnings or quality impact: 01-actions,
  CSP app: see the quality status; CSP app: open the restore task.
- An open task counts in resolution timeliness and long-open only once a breach signal makes its row; the TAT breach
  timer runs on the callback scheduler, off by `code default`: 02-lifecycles, Measures and clocks; step 5 §3
  (ISS-SERVICE-62).
- A deactivation's unresolvable end counts as a long-open breach unless excluded: 02-lifecycles, Measures and clocks
  (ISS-SERVICE-66).
- Ratings credited to the customer's current CSP, every post counted: 01-actions, Customer app: rate the resolution
  (ISS-SERVICE-61).
- One failing metric sets the tier band to none and loses the Bonus; the verdict reaches Compensation OS only while
  the cycle-closed emission switch is on (off by `code default`); verdicts and Bonuses are final once taken:
  02-lifecycles, Measures and clocks, "Quality verdict" and "Bonus hand-off".
- Outstanding Netbox Count includes CUSTODIED, DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING,
  RECOVERY_HOLD; Netbox credit is the Security Deposit's coverage less that count: netbox-recovery 02-lifecycles,
  Measures and clocks.
- Reversal by the scan route picks the newest due for the Netbox, any CSP or kind: netbox-recovery step 6 §6
  (ISS-NBREC-16).

### Files read for P1

- `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`
- `service-task-to-resolution/00-core.md` (in full), `01-actions.md` (in full), `02-lifecycles.md` (in full),
  `steps/03-csp-works-task.md`, `steps/04-resolve-and-close.md`, `steps/05-escalation.md`, `steps/06-netbox-swap.md`,
  `steps/07-reopen-and-after.md`
- Siblings (frozen copies): `netbox-recovery/00-core.md`, `netbox-recovery/01-actions.md` (CSP owner, Admin,
  Technician sections), `netbox-recovery/02-lifecycles.md` (Netbox custody, Carry fee, Measures and clocks),
  `netbox-recovery/steps/06-csp-money.md`, `netbox-recovery/steps/08-after-recovery.md`
- `03-interdependence-context/README.md` (not built)
- `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`,
  `Wiom-System-Terminology.md` (§2 ownership map only)
- `01-solution-context/10-Wiom-Systems-Thinking.md`, `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`,
  `15-Wiom-Evidence-Principles-WIP.md`
- `02-os-context/01-csp-os/Compensation_OS_v3.md` (§1, §2, §9–§12, carry-fee references)

---

## P2. Wiom CX team: the same customer calls a third time this week, and nobody can tell if it is one fault

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "I can't tell whether it's the one problem still not fixed or a fresh fault" | **True: the CX view holds none of the facts that would tell.** The Kapture panel shows the customer's address, pincode, Netbox identifier and CSP, and nothing of the service task, the restore task, the named Technician or an escalation (01-actions, Wiom CX team, closing paragraph). Kapture keeps only the team's own past records. Wiom Hub's Network Diagnostics tab shows the Netbox's ping status and device data, but which team uses it is UNKNOWN (core §9), and nothing ties a reading to a record (01-actions, Wiom Hub: run network diagnostics) |
| "I handle each call the way I'm supposed to" | **The folder cannot say what that way is.** It records what each Kapture action does, not the team's procedure. Each helpline call raises its own Kapture half-record through the IVR service and the newer record service, which becomes a legacy record (01-actions, Helpline call: report no internet). A new record, moved to the CSP queue with a mapped title, becomes a **new** service task: call-centre intake is never checked against the de-duplication window (step 2 §3 "De-duplication"). It is linked to an earlier task as a reopen only when that task, on the same connection, class and subtype, was resolved inside the 48-hour reopen window (02-lifecycles, Service task: (new) → INTAKE). A Kapture reopen has no window and also makes a new task (01-actions, Kapture: reopen). So whether three calls become one linked case, three separate cases or two duplicate cards depends on timing and on which Kapture action the agent picks, which no rule in the code settles |
| "He'll keep losing days to something nobody above me even knows has happened three times" | **True.** Nothing counts repeat contacts for anyone who acts. Quality OS scores each task on its own turnaround flag and ignores the reopen flag and lineage, so a recurrence scores as a new fault (02-lifecycles, Measures and clocks, "Deadline"; step 7 §3 "Quality"). The only repeat count in the code read is the customer backend's count of service-type records per plan cycle, used to pick apology buckets (step 7 §5 "Precedents"). Escalation reaches nobody: the CSP is never told, auto-reassignment names no new holder, and the platform executor has no work surface and on the main path never receives a case (core §7 item 4; 01-actions, Platform executor) |
| (Implicit) the customer is calling because the fault persists | **Not the only reason in the code.** The customer is never told who is coming, when, or that the CSP resolved (core §7 item 10). A CSP's Resolve never reaches the legacy record, so the customer's chat still shows the record open and offers no rating or reopen (step 7 §2 "CSP resolved, legacy record still OPEN"). And on the main path a task not resolved inside the first-response window loses its card: TAS's first-response stamp never reaches Support Resolution OS, so tier 0 fires and auto-reassignment cancels the restore task with no replacement (step 5 §3 "Tier 0", "Auto-reassignment"; ISS-SERVICE-14 (High)). A customer whose case has silently reached nobody will call again, and a new Kapture record is then the only thing that puts a card back in front of a CSP |

### Q1. Where does this problem live?

- **Where it shows:** step 1 (problem raised), the helpline call and the Wiom CX team's Kapture actions (01-actions,
  Customer: Helpline call; Wiom CX team: create, move to the CSP queue, reopen). Record: the legacy service record
  (legacy tickets service, mirrored in Kapture).
- **Where it is decided:** step 2 (service task created): Support Resolution OS's intake rules decide whether a new
  contact is a new task, a reopen or nothing (02-lifecycles, Service task: (new) → INTAKE). Record: the service task
  and its reopen lineage.
- **Where it starts, for many repeats:** step 5 (the ladder cancels the CSP's card and names nobody) and step 4 (the
  CSP resolves on its own word; the legacy record and the customer never hear) (core §5 router rows for "Cases stuck
  with nobody working them" and "The CSP resolved, but the customer's record stays open").
- **Actor:** the Wiom CX team, using Kapture (and possibly Wiom Hub's customer page); the customer, by helpline and
  chat.

Parts read: core in full; 01-actions Wiom CX team, Customer, CSP owner, Platform executor; 02-lifecycles Service task,
Assignment, Restore task, Legacy service record, Chat session, Measures and clocks; steps 1, 2 and 7 (router rows for
"what can the Wiom CX team see of past records", "a problem raised that never reached any CSP, duplicate records" and
"a reopen refused, a fresh task instead of the old one"); steps 4 and 5 for the gap "why does the customer come back".

### Q2. Why does it happen?

1. **Three records, no reconciliation.** The legacy record (what CX and the customer see), the service task (the
   case) and the restore task (the CSP's card) move on their own events; Kapture shows none of the second two
   (core §7 items 1 and 10).
2. **Linking is accidental.** The service task links a repeat only inside 48 hours of a resolution, on the same
   connection, class and subtype (02-lifecycles, Measures and clocks, "Reopen window"). A repeat while the first task
   is still open is not linked at all: call-centre intake skips de-duplication, so the CSP gets a second card for the
   same home (step 2 §3). A repeat after 48 hours is a new case with no history.
3. **The judgement is pushed onto the agent.** "Same or new" is a classification. Nothing classifies it; the agent's
   choice of Kapture action does, without the facts.
4. **The ladder takes work away and gives it to nobody**, so cases stall unseen and the customer's next call is what
   revives them (core §7 item 4; step 5 §3).
5. **False resolutions come back as new faults.** Resolve closes on the CSP's word whatever the connection check says,
   and most subtypes get no check (ISS-SERVICE-01 (Critical)); the recurrence then arrives as a fresh task with a
   fresh deadline, scored on its own (step 7 §6 hazard on ISS-SERVICE-01).
6. **No signal leaves the front line.** Nothing aggregates contacts per connection, and the one escalation surface the
   design has (the platform executor) has no interface and no owner (core §9, owner ruling UNKNOWN).

### Q4. What else moves if I change it?

- **Support Resolution OS:** how intakes create, link or join tasks; the reopen lineage; the deadline a repeat gets
  (02-lifecycles, Service task, Measures and clocks).
- **TAS and the CSP:** how many cards a home produces (one per live case, rather than one per record), and whether a
  card survives a reassignment (02-lifecycles, Restore task: … → CANCELLED rows).
- **Quality OS:** if repeats join the original case, fewer resolution score rows are written, and the original task
  carries the recurrence. Today a reopen gets its own row scored on its own deadline (02-lifecycles, Measures and
  clocks). Bonus effects follow through the verdict, only with the emission switch on.
- **Customer backend:** its per-plan-cycle count of service-type records picks the apology bucket and coupon (step 7
  §3 "Compensation"); fewer separate records moves customers from repeat buckets to single-record buckets. No hours
  are applied either way (ISS-SERVICE-23 (High)).
- **Legacy tickets service and Kapture:** records and their duplicate queue (02-lifecycles, Legacy service record,
  "Duplicate check").
- **Other workflows:** a connection PAUSED after a missed ISP renewal reads to the customer as supply down and raises
  a restore task beside the open ISP renewal task, with nothing linking them (core §8, recharge-to-isp-renewal
  Shared row). Repeat contacts from such a customer are an ISP renewal problem, not a fault. Outages: each customer
  in one raises a record and a card (core §8, `outage-flow`). I did not open the recharge-to-isp-renewal folder; that
  effect is unchecked beyond the hand-off row.

### Q10. Is this the right place to intervene?

The problem shows at the helpline and in Kapture, but most of it starts upstream: in step 5, where the case loses its
holder without anyone being told, and in step 4, where a resolution on the CSP's word is never confirmed or told to the
customer. Asking the agent to judge better at the call is the weakest place to act (`10-Wiom-Systems-Thinking` §1:
most proposals act lower than they realise). Two leverage points fit:

- **Information flows (Meadows 6):** the agent and the people above cannot see that the case is the same, who holds
  it, or that it has come back three times.
- **Rules (Meadows 5):** whether a repeat is the same case should be a rule, not an agent's choice of button; and a
  rule, not a person, should move a case that keeps coming back.

Removing the need for a step helps more than improving it: if the ladder stops leaving cases with nobody, and the
customer hears when the CSP resolves, a share of the repeat calls never happens. The systems-thinking file's
governing rule applies directly: the agent re-logging the call is "repeated manual effort … the exact place where the
system is failing to correct itself".

### Q3. What can change, and what can't?

- **Hard limits:** none strained. The customer stays Wiom's (`00-Wiom-Company-Context` §7); the front line of support is
  Wiom's by settled position (`02-Wiom-Strategic-Tradeoffs` §2). Automation (test 5) favours a rule over agent
  judgement; tradeoff 9 (automation over headcount) means a human queue must be kept to the cases a rule cannot settle.
- **Customer OS principles** (binding §9; the two the decision turns on):
  - C1, one fact, one owner: whether a contact is the same case is a fact owned by Support Resolution OS; Kapture and
    the agent may show it but not redefine it.
  - Settled: "The ticket is closed, so it is fixed. No. Closure by any operational actor is not evidence of
    restoration. Sustained healthy readings are." The design uses the Netbox's readings, not the closure, to show
    whether the fault was ever gone.
- **Owning OS, Support Resolution OS** (owns service task, escalation, TAT breach: `Wiom-System-Terminology` §2.1;
  `02-os-context/01-csp-os/Support_Resolution_OS_v2.md`):
  - §2.4 and INV-SR-02: "Ops may log — ops does not classify"; no human triage discretion. Today's behaviour, where the
    agent's Kapture action decides whether a repeat is linked, breaks this in effect.
  - INV-SR-06: escalation is system-triggered only; no human triggers or suppresses it. So the design cannot let the
    agent "escalate"; a rule must.
  - INV-SR-10 and trade-off 1: each complaint is its own record and complaint intensity is preserved; INV-SR-11:
    within P94 (15 minutes) duplicates on the same customer, connection, class and subtype collapse with a submission
    count.
  - §4.3 reopening rule and INV-SR-21: within P_SR_REOPEN_WINDOW (48 hours) from resolution, a repeat on the same
    connection and primary class joins the original lineage with **no fresh SLA clock** (the clock resumes from the
    original intake), counts as a failed resolution, and raises reopen_count; §7.3 says Quality OS consumes
    reopen_count as a repeat-failure signal.
  - §7.6: tier 2 hands the case to the platform (Wiom Network Operations Layer), whose tasks enter an internal Wiom
    operations interface; §7.8: system-triggered customer messages at each state.
  - **Divergences to flag** (code against OS): a reopen gets its own deadline (02-lifecycles, Measures and clocks),
    against INV-SR-21's no fresh clock; Quality OS ignores lineage, against §7.3; call-centre intake is not
    de-duplicated, against INV-SR-11; tier 1 notifies no supervisor and the platform executor has no interface,
    against §7.6; no §7.8 customer message is sent (core §7 item 10).

### Options

| # | Option | Kind | What changes | Main weakness |
|---|---|---|---|---|
| A | **Show the agent the case:** on the customer's page, the connection's open and recent service tasks: who holds each (CSP, named Technician, or nobody since a reassignment), how each ended (CSP resolve with the connection check's result, Kapture closure, deactivation), contacts in the last 7 days, and the Netbox's ping since the last resolution | Information, at intake | Cheap; uses records that exist | The agent still classifies and still cannot move the case; breaks "ops does not classify" in spirit |
| B | **Decide by rule at intake and move repeats by rule:** Support Resolution OS links every contact on a connection to its live case, or to a case resolved inside the reopen window; counts contacts per connection; and at a configured count in a rolling window moves the case, with its history, to a named Wiom team. The agent sees the system's answer | Rule, at step 2 | Removes the agent's judgement; puts the repeat in front of someone who can act | Needs a named team and a surface (none exists: ISS-SERVICE-13) |
| C | **Remove the cause of repeat contacts:** TAS sends the first-response stamp it already records (both ends are built: step 3 §3), and a reassignment that names no new holder no longer cancels the CSP's card; a CSP Resolve reaches the legacy record, so the customer gets the "resolved" message and the rating and reopen buttons | Removes a step (the nameless reassignment) and moves the intervention upstream to steps 4 and 5 | Fewer calls happen at all; cases stop vanishing | Does not help the agent with the calls that still come |
| D | **Merge the records:** the legacy record for an internet problem becomes a view of the service task (one fact, one owner) | Removes a record | The deepest fix for "three records, no reconciliation" | Large; touches Kapture, the customer app and every legacy path; out of proportion to this problem |

### Recommendation: B, shown to the agent as in A, with C's two ladder fixes shipped first

**Rules and states.**
1. **Precondition, from C.** TAS's first-response event is sent (only its outbox listener is missing: step 3 §3), so
   tier 0 stops firing on tasks the CSP has acted on. And when Support Resolution OS reassigns with no new executor,
   TAS keeps the CSP's card instead of cancelling it (02-lifecycles, Restore task: … → CANCELLED, "A reassignment
   creates a replacement only for a named CSP executor type"). Without this, the repeat count in rule 3 mostly
   measures the ladder's own cancellations.
2. **One case per connection and problem class, by rule** (Support Resolution OS, step 2). Every internet-problem intake
   from any source, call-centre included:
   - with a live service task on the same connection and primary class: written as its own complaint record
     (INV-SR-10), linked to the live task, contact count up, **no second card and no new deadline**; inside P94 it
     collapses as INV-SR-11 already says;
   - with one resolved inside P_SR_REOPEN_WINDOW: a reopen as today, but on the original lineage's clock (INV-SR-21),
     not a fresh deadline;
   - otherwise: a new case, carrying a pointer to the connection's previous case for display.
   No new state. A new field on the service task (contact count) and the lineage already declared in §7.3.
3. **Repeat escalation, by rule** (INV-SR-06). When a case's contact count reaches a configured number inside a
   configured rolling window (both SPR settings; no values stated here), or a reopen follows a CSP resolve whose
   connection check failed or did not run and the Netbox has not pinged since, Support Resolution OS moves the case to
   a named Wiom team's queue with its history. The CSP's card stays until that team takes it, so the case is never
   held by nobody. **Which team** is a question for a person (the platform executor's owner ruling is UNKNOWN: core §9).

**Information flow.**
4. The agent's view (Wiom Hub's customer page, which already holds network diagnostics, or Kapture's panel through the
   legacy tickets service): the system's answer in one line ("Same problem: third contact since Monday. CSP marked it
   fixed Tuesday 14:10, no connection check. Netbox has not been online since."), who holds it now, what the customer
   can be told, and whether it has been moved to the Wiom team. The agent logs; the system classifies (SR OS §2.4).
5. The CSP's card shows that the customer has contacted again, as a count, without the channel (SR OS P8).
6. The customer, on a contact that joins a live case, is told it is the same case and that it is still being worked,
   using the §7.8 message for the case's current state. Whether to tell a customer the case moved to a Wiom team is a
   wording choice for the message owners.

**Money.** None moves. Quality OS gets the lineage and contact count it already declares (§7.3); how it weighs them is
Quality OS's call and is left out of this design. Option C's "CSP resolve reaches the legacy record" is a separate,
worthwhile change; it is not part of this recommendation because it changes the customer's rating and apology flow,
which this problem does not need.

**Who does what.** The agent logs and reads; the rule decides "same or new" and when to escalate; a named Wiom team
works escalated repeats; the CSP sees one card per case.

**Total cost and shifted burden (Q7).** Building: rule 1 is small (both ends of the first-response event exist; the
card-keeping change is one TAS rule). Rule 2 is moderate (Support Resolution OS intake and its lineage; the contact
count). Rule 4 is moderate if shown in Wiom Hub, larger if pushed into Kapture, a third-party tool. Rule 3 needs a
queue surface and a team: the largest cost, and new human work, which strains tradeoff 9 (automation over headcount).
It is bounded by the threshold, and the systems-thinking reading is that these cases already cost human effort today,
spread across repeated calls and agents. Running: a staffed queue sized by the threshold. Shifted burden: off the
agent (no judgement) and off the customer (fewer calls); onto the named team; the CSP gets fewer duplicate cards. The
benefit is worth it if repeat contacts are a meaningful share of internet-problem contacts (Q9 tests this).

**Cases outside the normal path (Q8), and who handles them.**
- **A genuinely new fault inside the window** (a fresh cable cut after a real fix): the rule joins it as the same
  case. SR OS defines this as a failed resolution by design (§4.3). The Netbox's readings in the agent's view show
  whether it was online between the contacts; whether readings should split a case is an OS change, flagged as a
  question for a person.
- **A different problem on the same connection** (slow speed after no internet): a different subtype stays a separate
  record (INV-SR-11, §4.3 similarity criteria); the contact count is per connection and class, so it is shown but
  counts separately.
- **An Outage:** many customers of one CSP calling repeatedly would each cross the threshold. The rule must recognise
  router outage detection's per-CSP Outage list (step 1 §5 precedent) and escalate the Outage once, not each home.
  Implementation settles the mechanism; the platform-executor class is where SR OS says such cases belong (§7.5).
- **A connection PAUSED for a missed ISP renewal:** repeats are a supply cut, not a fault. The agent's view should show
  the connection's state; routing these away from the CSP's restore card is the recharge-to-isp-renewal folder's
  question (unchecked).
- **An exiting CSP** (no card from the start: ISS-SERVICE-64 (High)): rule 1 does not create a card; the case reaches
  the threshold and moves to the Wiom team. That is the intended safety net.
- **Abuse:** Support Resolution OS's intake accepts any caller (ISS-SERVICE-02 (Critical)), and the booking service's
  reopen route reopens any record for any account (ISS-SERVICE-09 (Critical)). A forged or mistaken contact could push a
  case to the queue. The escalation moves work to Wiom people, not money to anyone, so the harm is bounded; the
  implementation must count only intakes from the legacy tickets service and the newer record service.
- **A customer calling only to ask who is coming:** counted as a contact. It is a true signal of the information gap
  (core §7 item 10), and option C's customer messages are the fix for it.
- **The named team never acts:** the case must not lose its CSP card (rule 3), and the queue's age needs its own
  timer; otherwise this becomes the platform executor's dead end again (ISS-SERVICE-13 hazard).

**What else moves (Q4)** as above: cards per home, deadlines on repeats, Quality OS rows, apology buckets, Kapture
records.

**Issues it touches and how it avoids leaning on them (Q5).**
- ISS-SERVICE-14 (High) and ISS-SERVICE-18 (High): rule 1 removes the cancellation that makes the CSP see "resolved"
  on a case nobody holds.
- ISS-SERVICE-13 (High), platform executor with no surface: the design does not route to it; it requires a named team
  and a surface, and says so.
- ISS-SERVICE-01 (Critical): the design does not trust RESOLVED; it reads the connection check's result and the
  Netbox's readings, and the step 7 hazard ("must not count reopens as new faults without the lineage") is met by
  linking.
- ISS-SERVICE-30 (Medium), the chat's open-record check misses IVR and CX records: the linking happens in Support
  Resolution OS by connection, not in the chat's legacy lookup.
- ISS-SERVICE-45 (High), the legacy duplicate queue diverts records with no service task: the design does not rely on
  it; a diverted record still never reaches intake, which the implementation stage should check.
- ISS-SERVICE-26 (Medium), unknown titles refused silently: a refused contact is not counted; the agent's view should
  show that no case exists for a record, so the agent can see a refusal rather than assume a case.
- ISS-SERVICE-02 and ISS-SERVICE-09 (Critical): handled under abuse above.
- Unknowns: what the newer record service sends (core §9) decides whether Kapture closures reach the case; the team
  that uses Wiom Hub's diagnostics (core §9).

### Q6. How would we know it worked?

Weekly, from Support Resolution OS, TAS and the legacy tickets service (system of record, `15-…Evidence` E1):
- Restore tasks cancelled with no new holder (Assignment: REASSIGNED with the card cancelled): should fall to near zero
  once rule 1 ships.
- Second and later internet-problem contacts per connection within 7 days, as a share of all internet-problem
  contacts. Check the denominator first (E2): a change in how helpline half-records are titled or queued moves it
  without any change in faults.
- Live service tasks per connection: never more than one per problem class (no duplicate cards).
- Time from a case's first contact to the Netbox's sustained healthy readings (the customer OS's test of restoration),
  not to a closure.
- Escalated repeats: count, age in the queue, and how they end.
- Agent handling time on repeat calls (reported, not canonical).

### Known and assumed (Q9)

**The one assumption that could overturn it:** that repeat contacts within a week are mostly the **same** unresolved
fault, orphaned by the ladder or falsely resolved, rather than new faults or calls for information. If most repeats are
customers asking who is coming, option C (telling the customer) is the better first move and the escalation queue
would fill with cases that need a message, not a person.

Data queries I would run (system-of-record tables, not reported counts; `15-…Evidence` E1, E2):
1. Per connection, contacts in rolling 7-day windows: legacy records created or reopened (chat, helpline half-records,
   Kapture) and service-task intakes; the distribution of contacts per connection per week, and the share of all
   internet-problem contacts that are the second or later in a week. Denominator: all internet-problem contacts, by
   source.
2. For connections with three or more contacts in 7 days, how each earlier service task ended: restore task cancelled
   by tier 0 or a hand-off (Assignment: REASSIGNED), CSP resolve with System check result PASS, FAIL, UNAVAILABLE or
   NOT_RUN, Kapture closure, still open.
3. The Netbox's ping history (router outage detection's device status) between consecutive contacts: online and
   steady after the resolution (a likely new fault), or never back (the same fault).
4. Time from a restore task's cancellation with no holder to the next contact on the same connection.
5. How agents log repeats: new Kapture record versus Kapture reopen, by queue and title; how many repeat records
   produced a second live service task for the same connection (duplicate cards).
6. Repeat contacts inside a router outage detection Outage for the same CSP, and contacts on connections in PAUSED.
7. Live values of the first-response window, hand-off window and limit, the task scheduler and callback scheduler
   settings, and the reopen window. The folder gives only `code default` values.

### Questions for a person

- Which Wiom team owns a case that keeps coming back, and on what surface (the platform executor's owner ruling is
  UNKNOWN)?
- What contact count and window should move a case (an SPR setting; no value is proposed here)?
- Should the Netbox's readings between contacts be allowed to split a case into "new fault", which would change SR OS's
  deterministic similarity criteria?
- What is the Wiom CX team's current procedure for a repeat caller: new record or reopen?

### What the implementation stage must confirm in code

That TAS records the first-response stamp and only the outbox listener is missing; what the newer record service sends
on a helpline half-record and on Kapture closures; whether the legacy tickets service can pass the connection on a
call-centre intake; how a contact on a live case should reach Support Resolution OS without creating a second
restore task; the IVR service's per-queue titles for helpline half-records.

### FACTS RELIED ON

- Kapture panel shows address, pincode, Netbox identifier and CSP, nothing of the service task, restore task, named
  Technician or escalation: 01-actions, Wiom CX team, closing paragraph.
- Wiom Hub's Network Diagnostics shows ping status and device data; ties nothing to a record; which team uses it is
  UNKNOWN: 01-actions, Wiom Hub: run network diagnostics; core §9.
- A helpline call raises a Kapture half-record through the IVR service and newer record service, which becomes a legacy
  record; it reaches the CSP only in the CSP queue with a mapped title: 01-actions, Helpline call: report no internet;
  step 1 §1.
- Call-centre intake is never de-duplicated; only field intake is: step 2 §3 "De-duplication".
- A task is skipped only when a live task exists for the same record; a resolved task on the same connection, class and
  subtype inside the reopen window (48 hours, `code default`) makes the new one a reopen: 02-lifecycles, Service task:
  (new) → INTAKE; Measures and clocks.
- A Kapture reopen has no window and creates a new service task: 01-actions, Kapture: reopen; 02-lifecycles, Legacy
  service record: RESOLVED, CLOSED → OPEN.
- A reopen gets its own deadline; Quality OS ignores the reopen flag and lineage: 02-lifecycles, Measures and clocks,
  "Deadline"; step 7 §3 "Quality".
- The only repeat count in the code read is the customer backend's per-plan-cycle count of service-type records: step 7
  §5 "Precedents"; step 7 §3 "Compensation".
- TAS's first response never reaches Support Resolution OS; tier 0 fires on any task still ASSIGNED at the
  first-response window; auto-reassignment names no executor and cancels the restore task with no replacement; both ends
  of the first-response event are built and only TAS's outbox listener is missing: step 5 §3; step 3 §3 "What first
  response means"; 02-lifecycles, Restore task: … → CANCELLED.
- The platform executor has no interface and no case reaches it on the main path: 01-actions, Platform executor;
  core §7 item 4.
- The CSP is never told of an escalation, reassignment or takeover, and sees a cancelled task as resolved: core §7 item
  10; 01-actions, CSP app: open the restore task (ISS-SERVICE-18).
- A CSP's Resolve never reaches the legacy record; the customer gets no "resolved" message and no rating link: core §7
  item 1; step 4 §2; step 7 §2.
- Resolve resolves whatever the connection check says, which runs only for two subtypes: step 4 §3 (ISS-SERVICE-01).
- The legacy duplicate check diverts a record to the duplicate queue only when another open record has a live legacy
  CSP task: 02-lifecycles, Legacy service record, "Duplicate check".
- A connection PAUSED for a missed ISP renewal becomes a restore task beside the open ISP renewal task, unlinked: step 2
  §3 "Customer access"; core §8.
- Router outage detection keeps per-CSP Outages and tells only customers: step 1 §2 "Outage hand-off"; step 1 §5.
- Support Resolution OS's routes accept any caller; the booking service's reopen route reopens any record for any
  account: step 2 §6; step 7 §6.

### Files read for P2

- `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`
- `service-task-to-resolution/00-core.md` (in full), `01-actions.md` (in full), `02-lifecycles.md` (in full),
  `steps/01-problem-raised.md`, `steps/02-service-task-created.md`, `steps/07-reopen-and-after.md`; for the gap "why
  the customer comes back", `steps/03-csp-works-task.md`, `steps/04-resolve-and-close.md`, `steps/05-escalation.md`
- No sibling folder: the problem crosses only into recharge-to-isp-renewal and `outage-flow` through core §8 rows,
  which I used as given (unchecked)
- `03-interdependence-context/README.md` (not built)
- `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `Wiom-System-Terminology.md`
  (§2 only)
- `01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`,
  `15-Wiom-Evidence-Principles-WIP.md`
- `02-os-context/01-csp-os/Support_Resolution_OS_v2.md` (§1–§3, §4.3 reopening rule, §5, §7.3, §7.5–§7.8, §8–§12)

---

## P3. CSP Admin: after a week of service visits, the Netbox count doesn't match what the team holds

### Checking the reporter's claims first

| Claim | What the folder shows |
|---|---|
| "The number of Netboxes I'm supposed to be holding" | The CSP app's Netbox tab shows the Netbox count and how many are deployed or held, plus a strip of Netboxes in Netbox custody: RETRIEVAL_PENDING to "hand to Wiom agent" (netbox-recovery 01-actions, CSP app: open the Netbox tab). Those numbers come from Asset Custody OS's custody records, one per Netbox, whose holder is a CSP (netbox-recovery 02-lifecycles, Netbox custody). Whether the "held" figure includes RETRIEVAL_PENDING is not stated in the folders |
| "…between my own hands and whatever my team members still have" | **The system has no such split.** Custody records a CSP as holder, never a team member; no money or custody record names the member who acted (netbox-recovery core §2, Technician row; netbox-recovery 01-actions, Admin, "no money record names the member who acted"). Asset Custody OS's own scope is "which CSP holds which NetBox" (Asset Custody OS §2.1 item 3). So "which of my technicians still has the one that's missing" cannot be answered from any record today |
| "I don't know which visit it happened at" | **True.** An app swap's history is held only by Asset Custody OS's swap record, and no interface shows it once the swap screens close (02-lifecycles, Netbox swap); the new Netbox's move to DEPLOYED at a swap commit writes no audit row (02-lifecycles, Netbox custody: CUSTODIED, IDLE → DEPLOYED). A Wiom Hub swap is held only in the inventory system's swap audit (step 6 §1) |
| "I can't tell if it's just a counting mistake on my side or a Netbox that genuinely went somewhere" | **There is a third answer the Admin cannot see: the record itself can be wrong, with no Netbox lost.** After a Wiom Hub swap, the only swap on the main path, custody keeps the removed Netbox DEPLOYED on the connection and the new one in the CSP's stock (step 6 §1, §3; ISS-SERVICE-65 (Critical)). The held list then names a Netbox that is installed in a customer's home, and omits the removed one the Technician carried away. The totals can even agree while the identifiers do not, so a check by Netbox identifier or by scan shows one "missing" and one "extra". The same happens when an app swap fails after its provisional step (ISS-SERVICE-42 (Critical)), and possibly when a gate rejection comes after the hardware was already changed (step 6 §2, "Gate rejected": what the home is then on is UNKNOWN). A genuine loss, a removed Netbox a member never handed in, is also possible, and the record cannot tell the two apart |
| "I'm the one who will have to explain it to the owner" | **True, and the money lands on the CSP.** A Netbox the record calls stock but which is at a home draws carry fee, and at the cap a recall to a hand-back the CSP cannot meet, ending in a Path A loss on the wallet; a removed Netbox left in a member's pocket after an app swap goes from RETRIEVAL_PENDING to LOST at the hand-back window, also Path A (step 6 §3 "Money"; netbox-recovery step 8 §2) |

### Q1. Where does this problem live?

- **Step 6, Netbox swap**, both kinds: the Wiom Hub swap (staff, change-device permission; custody unchanged) and the
  app swap (CSP or Technician; custody moves at commit) (step 6 §1). Actor: the CSP owner or Admin, a Technician, and
  Wiom staff. Records: Netbox swap and Netbox custody (Asset Custody OS); the inventory system's device records and
  swap audit.
- **Where it surfaces:** netbox-recovery's custody views and hand-back (netbox-recovery 01-actions, CSP app: open the
  Netbox tab, open a Netbox's detail; step 8 hand-back).
- **Upstream:** step 3, where the CSP names a Technician for the visit; TAS records the named Technician and the
  resolver (02-lifecycles, Restore task), but checks the CSP, not the member (ISS-SERVICE-08 (Critical)).

Parts read: core in full; 01-actions CSP owner, Admin, Technician, Wiom CX team; 02-lifecycles Netbox swap, Swap check
result, Netbox custody, Restore task; steps 6 and 5 (router row for "a Netbox swap… the old Netbox's hand-back, or a
swap done in Wiom Hub that custody and a later pickup never saw"); step 3 for the gap "who holds the task inside the
CSP". Sibling netbox-recovery: core, 01-actions (CSP owner, Admin, Technician), 02-lifecycles (Netbox custody, Carry
fee, Measures and clocks), steps 6 and 8 (its router row "the warehouse has the Netbox, but records show it out; a
Netbox's history of holders").

### Q2. Why does it happen?

1. **Two swaps, one of them custody-blind.** The app swap needs a remote flag that is off by `code default`; the Wiom
   Hub swap needs only a staff permission and never reaches Asset Custody OS (core §7 item 8). On the main path, every
   swap leaves custody naming the wrong Netbox at the home and in stock.
2. **Custody stops at the CSP.** Nothing records which member took a Netbox out of a home, so the Admin cannot ask the
   right person. TAS knows who was named to the visit, and who tapped Resolve, but not who physically carried a Netbox
   (02-lifecycles, Restore task; step 3 §3).
3. **No history the Admin can read.** No interface shows a swap after its screens close; the new Netbox's deploy
   writes no audit row; the Netbox detail's history shows raw reason codes (netbox-recovery 01-actions, CSP app: open a
   Netbox's detail).
4. **Nothing checks custody against the field.** Asset Custody OS moves custody on events and takes the caller's word
   (core §7 item 9); a ping from a Netbox the record calls stock is never compared with custody. The Netbox stays
   wrong until a recall or a pickup trips over it, weeks later.
5. **Incentive.** For a Technician, nothing records a Netbox against him, so nothing prompts him to hand it in; for the
   Admin, the consequence is the CSP's money and his own explanation to the owner (`13-CSP-Persona` §4).

### Q4. What else moves if I change it?

- **Netbox custody** (shared with netbox-recovery: core §8 Shared row): which Netbox a later deactivation sends into
  recovery and which one a pickup names; the hand-back clock and its Path A and write-off sweeps on the removed Netbox;
  the new Netbox's carry fee stopping once DEPLOYED (netbox-recovery 02-lifecycles, Netbox custody rows for the swap
  commit). The Outstanding Netbox Count and Netbox credit (ordering room) do not change by number (both Netboxes stay
  in counted states), only by identity (netbox-recovery 02-lifecycles, Measures and clocks).
- **Money already taken** on the wrong Netbox: carry-fee debits, cap recalls, Path A dues (step 6 §3 "Money").
- **TAS:** the restore task's named member and resolver, if used to name who carried the Netbox.
- **Inventory system:** its own device records, which a Wiom Hub swap already moves (01-actions, Wiom Hub: swap the
  Netbox); and the legacy installation service, which closes an older pickup task on *device swapped*.
- **Quality OS:** a committed swap resolves the task and updates the connection's Netbox type (02-lifecycles, Netbox
  swap PROVISIONAL → COMMITTED).
- **Unchecked:** `netbox-warehouse-return` and `netbox-stock-order` (no folder); who collects a hand-back is UNKNOWN
  (netbox-recovery step 8 §7).

### Q10. Is this the right place to intervene?

The Admin meets the problem at the Netbox tab, but it starts at the swap, where the record and the hardware part
ways, and a count check at the tab can only find the difference after the fact. The strongest move removes the step
that creates most differences: the custody-blind swap. Two leverage points (`10-Wiom-Systems-Thinking` §2):

- **Rules (Meadows 5):** custody does not follow the swap that is actually used; merging the two swaps fixes the
  record at its source.
- **Information flows (Meadows 6):** the Admin cannot see where a Netbox went or who carried it, so he cannot correct
  himself. Adding that signal is cheap compared with chasing Technicians by phone, the manual effort that marks the
  missing loop (`10-…` "The one that governs the rest").

### Q3. What can change, and what can't?

- **Hard limits** (`00-Wiom-Company-Context` §5): none strained. The Netbox is Wiom's capital and "accurate tracking" is
  part of what good looks like (§4 Financial, §6), so a record that names the wrong Netbox works against the model.
- **Settled positions** (`02-Wiom-Strategic-Tradeoffs`): tradeoff 1 (Wiom owns the Netbox) makes Wiom the party that
  must know where it is; nothing is reversed.
- **CSP OS gate** (`12-…CSP-OS-Principles` §2, binding §11): today's behaviour fails P4 (risk follows control: the CSP
  pays for a mismatch a Wiom staff member's swap created) and P8 (they see their own work: the Admin cannot see his).
  A member-level line inside the CSP is allowed by P8 (it shows the CSP its own team's work, not customers' data or
  other CSPs). The admin persona's texture is marked provisional (`13-CSP-Persona` §4); the design turns on his "what
  will I have to tell the owner" question, so that assumption is flagged.
- **Owning OS, Asset Custody OS** (owns Netbox, device custody, device swap, custody loss: `Wiom-System-Terminology`
  §2.1; `02-os-context/01-csp-os/Asset_Custody_OS_v2.md`):
  - INV-ACO-01: Asset Custody OS is the single source of custody truth; no other system may override or cache it. The
    inventory system's own device records after a Wiom Hub swap are a second truth that breaks this today.
  - ASM-ACO-09: every DEVICE_SWAP traces to a complaint. INV-ACO-19: a swap is atomic. INV-ACO-02: forward-only;
    errors are corrected by forward-effective entries. **Divergence to flag:** the Wiom Hub swap has no complaint and
    no custody move.
  - §2.1 item 3: custody tracks which CSP holds a Netbox. A member-level holder would widen custody's scope, so the
    design keeps the member as display information drawn from TAS, not a custody state.
  - Appendix A (CSP custody view): per Netbox, current state and "Last State Change (date + trigger)". The design's
    per-Netbox last-event line is what the OS already asks for.
  - Pending amendments, not settled: the Custody Reconciliation Service, through which CSPs propose corrections that
    Asset Custody OS adjudicates and writes, motivated by "25 CSP complaints in 9 days" of custody diverging from
    physical reality (§4.4, PENDING), with INV-ACO-CUSTOMER-01 blocking any CSP-initiated move out of DEPLOYED while the
    customer is active; and the Faulty Device Replacement amendment, under which a fault is Wiom's cost (§4,
    PENDING). The design is compatible with both and depends on neither.
  - INV-ACO-03 and INV-ACO-04: custody holds no money and applies no consequence; the design adds none there.

### Options

| # | Option | Kind | What changes | Main weakness |
|---|---|---|---|---|
| A | **Merge the two swaps:** the Wiom Hub swap commits through Asset Custody OS like an app swap, tied to the connection's service task; plus a one-time, evidence-based correction of custody (and the money it drove) for past Wiom Hub swaps | Removes a step (the custody-blind path) | The record stops naming the wrong Netbox | Does not tell the Admin which member has a removed Netbox |
| B | **Name the carrier:** after any swap, the removed Netbox shows on the Netbox tab as "taken out at [locality] on [date] during [member]'s visit", until the Admin confirms it in hand with a scan; the Technician App shows the Technician the Netboxes he took out and must hand to his CSP | Information plus one action, at the swap and the hand-back | Answers "which visit" and "which member"; gives the Admin something to show the owner | Rests on TAS's record of who did the visit, which is the named member, not a proven actor (ISS-SERVICE-08) |
| C | **Explain the count at the tab:** the Netbox tab lists, for every Netbox the record says the CSP holds, the event that last moved it; a Netbox recorded as stock that is pinging from a customer's connection is flagged as "online at a customer's home" and sent to Asset Custody OS for a check, not counted against the Admin | Information and a check, at a different place in the journey (after the fact) | Catches every source of mismatch, swap or not | Finds the difference late; a correction must be decided by evidence, not by the CSP's word |
| D | **Send removed faulty Netboxes straight to Wiom:** under the pending fault amendment, a removed faulty Netbox is Wiom's cost and returns to Wiom without sitting in the CSP's count | Rule, at the swap | The CSP's count stops depending on members carrying faulty boxes | Needs the pending amendment decided and a collector, whose identity is UNKNOWN (netbox-recovery step 8 §7) |

### Recommendation: A and B together, with C's "online at a customer's home" check as the safety net

**Rules and states.**
1. **One swap path.** A Wiom Hub swap is tied to the connection's open service task (opened as call-centre intake if
   none exists) and goes through the same guards and the same atomic custody move as the app swap: Netbox custody:
   DEPLOYED → RETRIEVAL_PENDING (old), Netbox custody: CUSTODIED, IDLE → DEPLOYED (new), only once the Netbox remote
   service confirms (INV-ACO-19). No new custody state.
2. **One-time correction by evidence.** For each Wiom Hub swap in the inventory system's swap audit, Asset Custody OS
   writes a forward-effective correction (INV-ACO-02) moving the two Netboxes as the swap would have, and the carry
   fee, recalls and Path A dues charged on the Netbox that was really at the home are reversed. The input is the swap
   audit, never the CSP's word; no CSP-initiated move out of DEPLOYED (pending INV-ACO-CUSTOMER-01's spirit).
3. **Safety net (from C).** Asset Custody OS compares, each day, the Netboxes it records as CSP stock (IDLE,
   CUSTODIED) with Netboxes pinging from a customer's connection (router outage detection's device status, which
   Wiom Hub's diagnostics already read). A match is flagged on the Netbox's detail as "online at a customer's home",
   its carry fee and cap recall are held while the flag stands, and a named Wiom team reviews it (team: question for a
   person). This catches failed swaps (ISS-SERVICE-42) and gate rejections after a physical change, which the merged
   path alone does not.

**Information flow.**
4. **The carrier.** When a swap commits, the removed Netbox's line on the Netbox tab says where and when it came out
   and whose visit it was: the member TAS records as named on the restore task, or "the CSP's own login" when none was
   named, or "a Wiom Hub swap" when staff did it. The line stays until the Admin scans the Netbox in hand ("received
   from team"), or it reaches the warehouse. The scan moves no custody state; it records receipt, like the custody
   scan's where-found note. The Technician App shows the Technician "Netbox [ID], taken out at [locality] on [date]:
   hand it to your CSP".
5. **The last event per Netbox** (Asset Custody OS Appendix A, "Last State Change (date + trigger)"): every Netbox on
   the tab shows, in words, the event that last moved it and its date, including swaps (the new Netbox's deploy gets the
   audit row it lacks today).

**Money.** No new charge. Rule 2 returns money once; rule 3 holds carry fee on a flagged Netbox until reviewed. The
hand-back rules for a removed Netbox are unchanged: if a member keeps it past the hand-back window, Path A still lands
on the CSP, which is the CSP's to manage inside its team (P4: it controls its members). Whether a faulty Netbox's
hand-back should cost the CSP at all is option D's question for a person.

**Who does what.** Wiom Hub staff tie a swap to a task. The Technician hands a removed Netbox to the Admin, who scans
it. A named Wiom team reviews "online at a customer's home" flags. The Wiom Finance team approves rule 2's totals.

**Total cost and shifted burden (Q7).** Building: rule 1 as in P1 (one swap call across Wiom Hub, the inventory system,
Support Resolution OS and Asset Custody OS; moderate). Rule 2 is a one-off data job with a Finance review. Rule 3 needs
a daily join of custody and ping data, and a review queue (moderate, plus some staff time). Rules 4 and 5 are display
work and one receipt action (small to moderate; the swap request must carry the acting member, which the
implementation stage confirms). Running: the review queue. Shifted burden: a scan per removed Netbox for the Admin
(small, and it gives him the proof the persona asks for); Wiom absorbs charges it now places on CSPs by mistake. Worth
it: the alternative is an Admin phoning Technicians and explaining losses the record invented.

**Cases outside the normal path (Q8), and who handles them.**
- **The Technician did not remove the old Netbox, or reverted the swap** after a self-attested or automatic commit
  (02-lifecycles, Netbox swap: PROVISIONAL → COMMITTED, CSP override and automatic override, both unchecked): custody
  says the old one is coming back; the safety net flags it as online at the home. The Wiom review team handles it.
- **A gate rejection after the hardware was changed** (step 6 §2): no swap record exists; only the safety net can catch
  it. The gate check's saved "device replaced" is not read as proof (ISS-SERVICE-06 hazard).
- **The wrong member named:** anyone in the CSP can act on any task (ISS-SERVICE-08). The line says "during [member]'s
  visit", not "held by", and the Admin's scan is what clears it. The Admin settles it inside his team.
- **A member leaves the CSP holding a Netbox:** the line keeps the former member's name; custody and liability stay the
  CSP's, as today.
- **A typed identifier that acts on another home's Netbox** (Wiom Hub checks neither status today): the guards in
  rule 1 refuse; staff see the refusal.
- **Abuse:** an Admin scanning a Netbox he does not hold to clear a line. The scan needs the Netbox's label in the
  camera, as the custody scan does, and moves no custody or money, so the gain is small.
- **A flagged Netbox whose home has since deactivated:** the flag hands it to recovery under netbox-recovery's rules,
  where custody now names the right Netbox.

**What else moves (Q4)** as above: pickups name the right Netbox; hand-back clocks start on the right one; carry fee
stops on Netboxes in homes; Quality OS's Netbox type follows.

**Issues it touches and how it avoids leaning on them (Q5).**
- ISS-SERVICE-65 (Critical): fixed at the source; the hazard's "say what happens to charges, recalls and losses already
  made" is rule 2.
- ISS-SERVICE-42 (Critical): not read as truth; caught by the safety net.
- ISS-SERVICE-05 (Critical) and ISS-SERVICE-08 (Critical): the design does not treat the swap's actor or the named
  member as proven; the member line is information, and the scan is the Admin's own confirmation.
- ISS-SERVICE-06 (step 6 §6; the folder gives no severity): "device replaced" is never read as proof of a swap.
- ISS-SERVICE-07: self-attested and automatic commits are not treated as checked; the safety net covers them.
- ISS-NBREC-79 and ISS-NBREC-191 (netbox-recovery step 8 §6): the design does not treat custody as warehouse truth and
  does not reuse the gateway's state read as an ownership check.
- Unknowns: the Netbox remote service's behaviour after a failure and on a Wiom Hub swap (step 6 §7); the staff team
  with the change-device permission (step 6 §7); who collects hand-backs (netbox-recovery step 8 §7).

### Q6. How would we know it worked?

Weekly per CSP, from Asset Custody OS, the inventory system and router outage detection:
- Netboxes recorded as CSP stock (IDLE, CUSTODIED) that ping from a customer's connection: should fall to near zero,
  and the flags that remain should be reviewed within the review team's window.
- Wiom Hub swaps with no Asset Custody OS swap record: zero.
- Removed Netboxes with a receipt scan, and the time from swap commit to scan.
- Removed Netboxes going LOST at the hand-back window: should fall; if it does not, members keeping Netboxes is the
  real driver (Q9).
- Carry fee and Path A charged on Netboxes later found in a home: zero going forward.
- CSP contacts about custody mismatches (reported, not canonical; a fall may also be a broken reporting path,
  `15-…Evidence` E4).

### Known and assumed (Q9)

**The one assumption that could overturn it:** that most count mismatches after service visits come from custody-blind
or failed swaps (the record is wrong), not from members keeping or losing removed Netboxes (the Netbox is gone). If
physical loss dominates, rules 1–3 matter less and rule 4 (naming the carrier, and the receipt scan) carries the value.

Data queries I would run:
1. For this CSP: Netboxes in Netbox custody: IDLE or CUSTODIED whose last ping (router outage detection's device status
   by Netbox) came from a customer's connection in the last 7 days; and Netboxes recorded DEPLOYED on a connection that
   have not pinged since a swap on that connection.
2. Across CSPs: Wiom Hub swaps per week (inventory system's swap audit), and for each, the custody state of both
   Netboxes 1, 7 and 30 days later.
3. App swaps (Asset Custody OS swap records) by commit reason (verified, CSP override, automatic override) and by FAILED
   after PROVISIONAL; for each failed one, whether the new Netbox pings from the home.
4. Removed Netboxes (Netbox custody: RETRIEVAL_PENDING from a swap commit): share reaching the warehouse, share going
   LOST at the hand-back window, and the time between.
5. For the restore tasks behind those swaps: the named Technician and the resolver recorded by TAS, to see how often the
   person named is the person who resolved.
6. Live values of the app swap flag, Asset Custody OS's callback scheduler and the hand-back window. The folder gives only
   `code default` values.

### Questions for a person

- Which Wiom team reviews "online at a customer's home" flags and corrects custody?
- Should a faulty Netbox's hand-back ever cost the CSP (pending fault-replacement amendment)?
- Should member-level holding ever become part of custody (a scope change for Asset Custody OS), or stay display
  information from TAS?
- Which staff team swaps in Wiom Hub, and when?

### What the implementation stage must confirm in code

Whether swap requests carry the acting member's identity (the folder records only the caller's CSP); whether the
Netbox tab's "held" figure includes RETRIEVAL_PENDING; how the inventory system's device records and Asset Custody OS
diverge after a Wiom Hub swap; that router outage detection's device status can be read per Netbox for a daily
comparison; the Netbox detail's history source.

### FACTS RELIED ON

- Custody records a CSP as holder; no record names the member; Asset Custody OS tracks which CSP holds each Netbox:
  netbox-recovery 02-lifecycles, Netbox custody; netbox-recovery core §2 (Technician row); netbox-recovery 01-actions,
  Admin; Asset Custody OS §2.1.
- The Netbox tab shows the count, deployed and held, three charge cards and a strip of RETRIEVAL_PENDING Netboxes to
  hand to a Wiom agent, with no days left: netbox-recovery 01-actions, CSP app: open the Netbox tab.
- No interface shows an app swap after its screens close; the new Netbox's deploy at commit writes no audit row:
  02-lifecycles, Netbox swap; Netbox custody: CUSTODIED, IDLE → DEPLOYED.
- The Netbox detail shows a history of state changes with raw reason codes: netbox-recovery 01-actions, CSP app: open a
  Netbox's detail.
- App swap entry is a remote flag, off by `code default`; the Wiom Hub swap is the only swap on the main path, never
  reaches Asset Custody OS, and leaves the old Netbox DEPLOYED and the new one in stock; only the inventory system's
  swap audit holds it: core §7 item 8; step 6 §1, §2, §3 "Custody".
- Wiom Hub sends typed identifiers and the server checks neither Netbox's status: 01-actions, Wiom Hub: swap the Netbox.
- App swap commit moves the old Netbox to RETRIEVAL_PENDING (hand-back clock) and the new one to DEPLOYED, holder
  unchanged: 02-lifecycles, Netbox custody; netbox-recovery 02-lifecycles, Netbox custody (swap rows).
- Commits can be self-attested or automatic, both unchecked: 02-lifecycles, Netbox swap: PROVISIONAL → COMMITTED.
- A swap failed after provisional leaves the new Netbox serving the home while custody keeps it in stock: step 6 §2
  "Connection deactivation starts mid-swap" (ISS-SERVICE-42).
- A gate rejection comes after the hardware is changed; what the home is then on is UNKNOWN; the gate check saves
  "device replaced" before checking: step 6 §2 "Gate rejected"; step 6 §6 (ISS-SERVICE-06).
- After a Wiom Hub swap, carry fee charges the Netbox at the home as stock; the cap recall and hand-back sweep end in
  Path A: step 6 §3 "Money".
- Hand-back sweep: RETRIEVAL_PENDING → LOST past the hand-back window, priced Path A: netbox-recovery 02-lifecycles,
  Netbox custody; netbox-recovery step 8 §2.
- TAS records the named Technician and the resolver; anyone in the CSP can act on a named task: 02-lifecycles, Restore
  task; step 3 §3 "Who can act" (ISS-SERVICE-08).
- Outstanding Netbox Count's counted states and Netbox credit: netbox-recovery 02-lifecycles, Measures and clocks.
- The custody scan needs a live scan session and a where-found note: netbox-recovery 01-actions, CSP app: custody
  scan.
- Wiom Hub's diagnostics already read a Netbox's ping status from router outage detection's device-status route: step 1
  §2 "Outage hand-off"; 01-actions, Wiom Hub: run network diagnostics.

### Files read for P3

- `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`
- `service-task-to-resolution/00-core.md` (in full), `01-actions.md` (in full), `02-lifecycles.md` (in full),
  `steps/06-netbox-swap.md`, `steps/05-escalation.md`, `steps/03-csp-works-task.md`; `steps/01-problem-raised.md`
  for the ping route
- Siblings (frozen copies): `netbox-recovery/00-core.md`, `netbox-recovery/01-actions.md` (CSP owner, Admin,
  Technician), `netbox-recovery/02-lifecycles.md` (Netbox custody, Carry fee, Measures and clocks),
  `netbox-recovery/steps/06-csp-money.md`, `netbox-recovery/steps/08-after-recovery.md`
- `03-interdependence-context/README.md` (not built)
- `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `Wiom-System-Terminology.md`
  (§2 only)
- `01-solution-context/10-Wiom-Systems-Thinking.md`, `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`,
  `15-Wiom-Evidence-Principles-WIP.md`
- `02-os-context/01-csp-os/Asset_Custody_OS_v2.md` (§1–§4, §8, Appendix A)
