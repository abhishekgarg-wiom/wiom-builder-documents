# Service Task to Resolution · Round 1 · Solver answers

Solver: SOLVING AGENT, 2026-10-08. Sources: only the files listed under "Files read" in each section. No code, no
data. Data queries are written, not run. Interdependence context is NOT BUILT (its README says so), so every
cross-workflow effect below comes from core §8 and is **unchecked**.

Abbreviations used only in this file: SRO = Support Resolution OS. Paths are relative to
`context/02-workflow-context/service-task-to-resolution/` unless they start with `00-global-context/` or
`01-solution-context/`.

---

## P1 · Customer: same drop three times a month, told "fixed" before confirming

### Reporter's claims, checked against the folder

| Claim | What the folder says | Verdict |
|---|---|---|
| "The app told me the problem was fixed before I'd confirmed" | A CSP's Resolve tells the customer nothing and leaves the legacy service record OPEN (01-actions.md, Customer, "Messages: read updates"; step 4 §2 note "legacy record stays OPEN; nothing tells the customer"). The customer gets a "resolved" message and rating link only when a Wiom CX user resolves in Kapture (step 4 §2 opt block; step 7 §2). No path ever asks the customer first: PENDING_VERIFICATION has no caller and the customer check result is never reached (02-lifecycles.md, Service task rows "ASSIGNED, ESCALATED → PENDING_VERIFICATION"; Customer check result "Stays in step by: nothing live. The customer is never asked") | **Partly true.** "Before I confirmed" is true of every path. The "fixed" message itself can only have come from a Kapture closure (or from the CSP or Technician in person). Which one it was is unknown: see Q9 queries |
| "Someone comes, it works a day or two, then drops again the same way" | Resolve has no gate. The connection check runs only for the two no-internet subtypes, and any answer resolves. Frequent disconnection, the "drops" subtype, is never checked (step 4 §3 "Resolution gate"; core §7.2; ISS-SERVICE-01) | **Consistent.** Nothing in the system tests whether the fix held |
| "Nobody asks why it keeps returning" | A reopen is a new service task. It is linked to the earlier one only if it comes in within SRO's 48-hour reopen window for the same connection, class and subtype (02-lifecycles.md, Service task "(new) → INTAKE"; Measures and clocks, "Reopen window 48 hours, prod config"). The chat offers "same issue?" only within 48 hours, and refuses a chat reopen after 48 hours (step 1 §3; step 7 §2 business branches). The folder names no repeat-fault check anywhere | **True.** A drop that returns after "a day or two" lands at or just past 48 hours. It then arrives as a new, unlinked fault with a fresh deadline |
| "Will anyone believe it's the same problem?" | Lineage depends on the 48-hour window and on an exact match of class and subtype. A different problem pick in chat (supply down vs frequent disconnection) gives a different subtype (step 1 §3 "Record type"; 01-actions.md "pick the problem") | **True.** The system has no memory of "the same problem" beyond 48 hours |
| "Paying for days I can't use" | Compensation follows the legacy record only. The customer backend sends an apology quoting extra internet hours, but its plan-extension call is commented out, so it adds no days. The legacy system has its own extension path, and which one runs in prod is UNKNOWN (step 7 §3 "Compensation"; core §7.7). A CSP-resolved record never resolves on the legacy side, so it gets no compensation path at all (step 4 §1 note) | **Grounded.** Days may be promised and never given, and a CSP-resolved fault promises nothing |
| "Should I raise it again?" | If the last fault was CSP-resolved, the legacy record is still OPEN. A new chat report then finds that open record and shows it, so the customer cannot raise a new one (step 7 §2, "CSP resolved, legacy record still OPEN"; step 1 §2 "Open record found"). If it was Kapture-resolved more than 48 hours ago, a chat reopen is refused and the customer must raise a new problem (step 7 §2) | **The confusion is designed in.** What the customer can do depends on a state they cannot see |

### Q1 · Where does this problem live?

- **Steps:** mainly **step 4** (Resolve and close: resolution without a gate and without the customer) and **step 7**
  (Reopen, rating and after close: the 48-hour lineage, and compensation tied to the legacy record). **Step 1** is the
  re-entry point (the open-record and recently-resolved gates). **Step 3** is upstream, where Resolve is one tap from
  any working state (step 3 §4, "One-tap accept and resolve").
- **Actors and actions:** CSP owner, Admin or Technician on "CSP app: Resolved" or "Technician's app: Resolve"
  (01-actions.md, CSP owner and Technician). The customer on "Customer app chat: report an internet problem" and "same
  issue" (01-actions.md, Customer). The Wiom CX user on "Kapture: resolve" and "Kapture: reopen" (01-actions.md, Wiom
  CX user).
- **Records:** `Service task: ASSIGNED, ESCALATED → RESOLVED → CLOSED` and its reopen lineage (02-lifecycles.md,
  Service task). `System check result` (TAS), which never gates. `Legacy service record`, which stays OPEN after a CSP
  close. `Chat session: C → C_ASK_SAME` (48 hours).
- Core §5 router rows used: "The customer says it was marked resolved but the internet is still down" (steps 4, 3, 7),
  and "A reopen refused, or a fresh task instead of the old one" (steps 7, 1).

### Q2 · Why does it happen?

1. **Rule: resolution is the CSP's word.** Any check answer resolves, and frequent disconnection is never checked.
   Every close is labelled "system verified" (core §7.2; step 4 §3; ISS-SERVICE-01, -07).
2. **Rule: the customer confirmation loop exists but is dead.** PENDING_VERIFICATION, the customer-verification timer
   and the customer check result all exist, and nothing calls them (02-lifecycles.md, Service task and Customer check
   result; step 4 §2 "Customer verification").
3. **Timer: the memory is shorter than the fault cycle.** The reopen window, the chat's recently-resolved window and
   the legacy reopen window are all 48 hours (02-lifecycles.md, Measures and clocks). A fault that returns every 2 to
   3 days escapes all three.
4. **Incentive: patching scores better than fixing.** The CSP is scored on resolution within turnaround time,
   long-open tasks and the customer rating (02-lifecycles.md, Measures and clocks). An unlinked recurrence is a new
   task with a fresh deadline, so three quick patches can count as three on-time resolutions. The folder warns of
   this: "a false resolution comes back as a reopen with a new deadline, after the first was scored on time"
   (step 7 §6, ISS-SERVICE-01). No metric counts repeat faults on a connection. The ledger carries a reopen flag
   (step 7 §3 "Quality"), but whether any metric reads it is not stated.
5. **Information flow: three records, no reconciliation.** The customer sees the legacy record. A CSP resolve never
   reaches it, so the customer either hears nothing, or hears "resolved" only from a Kapture closure that asked no one
   (core §7.1, §7.10).
6. **Money: compensation is announced, not applied,** and follows the legacy record rather than the service task
   (core §7.7; step 7 §3).

### Q3 · What can change, and what can't?

- **Settled positions this lands on:** Customer OS §7 "The ticket is closed, so it is fixed. No. Closure by any
  operational actor is not evidence of restoration. **Sustained healthy readings are.**" This is the deciding
  principle. Also C1, one fact with one owner (resolution today has three owners); C2, response scales to verified
  harm; P2, our delay does not consume what they paid for (01-solution-context/11, §3, §5, §7).
- **Hard limits** (00-global-context/00 §5): cash-flow fit is untouched, and the platform boundary is untouched. Wiom
  owns the customer relationship and the front line of support (02-Strategic-Tradeoffs §2), so Wiom deciding when a
  fault counts as fixed is inside the model.
- **CSP gate** (01-solution-context/12 §2, §11): any change to how a CSP's resolution counts must pass all four tests.
  P4, risk follows control, says uptime and the local infrastructure are the CSP's domain, so holding a CSP to a fix
  that lasts is fair. E1, no changes out of the blue: the scoring change must be announced, not applied backwards.
- **Must go to a person:** making verified downtime create a **restorative obligation** (entitlement extension)
  changes what the system treats as owed. That is an architectural change (Customer OS §4, §9.3). I name it here and
  do not settle it.
- **Settings vs commitments** (Customer OS §4): the windows are settings. "Resolved means sustained healthy readings"
  is a commitment, and the folder shows the code already models it (PENDING_VERIFICATION), so it is closer to
  switching on an existing commitment than inventing one.

### Q4 · What else moves if I change it?

- **Quality OS** (02-lifecycles.md, Measures and clocks; step 4 §3). Resolution time, the turnaround flag, long-open
  (48 hours) and the ledger row all key on RESOLVED. A hold before RESOLVED would push tasks toward long-open unless the
  long-open clock stops at the CSP's Resolve. Ledger rows land only on CLOSED, after delivery of the quality signal.
- **Compensation OS:** the quality verdict sets bonus eligibility (core §7.7, §8 "Out: quality-compliance-ladder,
  bonus-qualification-window, earnings-cycle-payout").
- **TAS restore task:** it already has AWAITING_VERIFICATION, and a return path AWAITING_VERIFICATION → IN_PROGRESS on
  escalation (02-lifecycles.md, Restore task). The CSP app shows "verifying, then resolved". The Technician's app shows
  a celebration screen at once (01-actions.md, Technician "Resolve").
- **Legacy record, Kapture and the customer backend:** the rating link and compensation hang off the legacy resolve
  (step 7 §2–3).
- **Netbox swap:** a committed swap is itself a resolution (core §7.8, step 6). Any hold must cover the swap path too,
  or swaps become the way around it.
- **Other workflows** (core §8, unchecked): `outage-flow` (an area outage would fail any telemetry check for reasons
  outside one CSP's task); `renewal-recharge-habit` (a recharge closes open legacy records; a lapsed plan blocks the
  chat); `netbox-recovery` (a connection ending makes open tasks UNRESOLVABLE).

### Q5 · What's already broken or unknown nearby?

- **Design hazards to avoid leaning on:**
  - ISS-SERVICE-01 (no real gate): the design adds a gate. It must not score on RESOLVED before that gate.
  - ISS-SERVICE-07 ("system verified" on every close): the design needs a distinct record of how a resolution was
    verified, not the existing label.
  - ISS-SERVICE-03 (Kapture closure time supplied by the caller): don't extend.
  - ISS-SERVICE-09 (reopens take no identity): a customer's confirm or deny must come through the authenticated app,
    not the open legacy routes.
  - ISS-SERVICE-04 (a late swap re-resolves): don't key verification off the service task's status after a swap.
  - Sources: step 4 §6, step 7 §6, step 6 §6.
- **Dead paths that look usable:** the "customer denies" path goes to tier 2 and platform takeover, where there is no
  work surface (02-lifecycles.md, "PENDING_VERIFICATION → ESCALATED"; core §7.4). The design must send a denial back
  to the same CSP, never to the platform executor.
- **Unknowns:** what the connection check service checks and how often it answers (step 4 §7); which compensation
  path runs in prod (step 7 §7); how often the legacy record stays OPEN after a CSP resolve (step 7 §7); whether the
  newer record service tells the legacy record of a CSP resolve (core §9).

### Q6 · How would we know it worked?

There are no data access and no metric identifiers in my files, so the metric names below are descriptive and must be
mapped to analytics-layer identifiers (Evidence E6, §4.1).
- **Recurrence rate:** the share of resolved service tasks on a connection followed by another service-issue task on
  the same connection within 7, 14 and 30 days. It should fall.
- **Linked share:** of those recurrences, the share carrying a reopen lineage. It should rise toward all of them.
- **Hold outcome:** the share of CSP Resolves that pass the stability check (telemetry or customer confirmation)
  against those returned to the CSP.
- **Customer re-contact:** helpline or Kapture records per connection within 14 days of a resolution.
- **Compensation:** applied days against promised hours on resolved records.
- Guard metrics (must not worsen): the CSP's resolution timeliness and long-open, read weekly (CSP OS §3, "judge by
  the week"), and the time from first intake to sustained health.

### Q7 · Is the benefit worth the total cost?

See the recommendation below. In short: a modest build, because the states and timers already exist (SRO
PENDING_VERIFICATION, TAS AWAITING_VERIFICATION, a customer-verification timer). The main cost is wiring, a
customer-facing message, and quality-rule changes. The benefit is structural: it stops the system scoring patches as
fixes, which is the reinforcing loop behind this complaint.

### Q8 · Outside the normal case

Covered in the recommendation.

### Q10 · Is this the right place to intervene?

The symptom shows at step 7 (reopen refused, unlinked, no compensation). It starts at **step 4**, where a resolution
is accepted without evidence it held. Widening the reopen window alone (a step 7 parameter) would make recurrences
visible, but it would leave the reinforcing loop of a quick close, a fresh task and an on-time score in place. In
systems terms (01-solution-context/10 §4) this is a **balancing loop that was never closed**: the verification loop
was built and left unwired, plus an **information flow** that never reaches the customer. A parameter (the window)
alone would be weaker. There is also a step-removal option: if resolution waits for sustained health, the customer's
"raise it again" step mostly disappears.

### Options

| # | Option | Kind | What changes | Main weakness |
|---|---|---|---|---|
| A | **Lengthen memory.** Lift the SRO reopen window, the chat's recently-resolved window and the legacy 48-hour reopen window to a recurrence window, and match lineage on the connection plus the class (not the exact subtype) | Parameter (step 7, step 1) | Recurrences link to the first task. Resolution minutes count from the first intake (02-lifecycles.md, deadline note). The chat offers "same issue?" for longer | Still resolves on the CSP's word. Still tells the customer nothing true. Patching still scores on time at the first close |
| B | **Resolved means it held** (recommended core). After Resolve, the service task enters a hold (the existing PENDING_VERIFICATION). It resolves only when the connection stays healthy over a stability window, or the customer confirms. A customer denial or a failed reading returns the task to the same CSP, in the same lineage, with the clock still running. This **merges "resolve" and "customer re-raises" into one loop**: the customer no longer has to raise it again | Rule plus information flow (step 4; removes most of step 7's re-entry) | The customer is told "Your CSP says it's fixed. Is it working?" instead of "fixed". The CSP sees "checking it holds". The quality signal goes out on the held resolution | Depends on a health signal that can see drops (unknown, Q9). Adds time before close |
| C | **Recurrence check at intake** (a different place: step 1 and step 2). When a connection has its Nth service-issue task in a rolling window, intake marks it a repeat fault, attaches the history to the restore task, and requires a diagnosis (for example "Netbox, wiring, upstream") before Resolve is offered, opening step 6's swap where the Netbox is the cause | Rule at intake | The CSP sees "This connection has had 3 faults in 30 days" and must diagnose. The customer is told it is being treated as the same problem | Acts only after the customer has suffered the repeats. Diagnosis is still the CSP's word |
| D | **Remove the customer's report altogether** (a different place: detection). Telemetry (router outage detection pings) reopens the lineage automatically when a resolved connection drops again within the window | Information flow | No customer action is needed to re-raise | Crosses into `outage-flow` (core §8: "Nothing today"). The ping route in prod is UNKNOWN (step 1 §7). Larger build |
| E | **Compensation follows the service task and verified downtime** | Money rule | The days owed are computed from verified downtime on the lineage, not from the legacy record's resolve | Changes what is owed: architectural, so it goes to a person (Customer OS §9.3) |

### Recommendation: B, with A's lineage change, and E taken to a person

**The change, in rules, states, information, money and who does what:**

1. **Rule (step 4).** A CSP Resolve, Technician Resolve or committed swap moves the service task to a hold, not to
   RESOLVED. It becomes RESOLVED when either (a) the connection's health readings stay healthy for a stability window
   (a setting; no value stated here, per Customer OS §9.4), or (b) the customer confirms in the app. The CSP's
   resolution time is stamped at the CSP's Resolve, so turnaround time is not penalised by the hold. "Counts as
   resolved" and the ledger row wait for the hold to end.
2. **Rule (denial).** A customer denial, or a failed health reading inside the window, returns the same service task to
   the same CSP's restore task (AWAITING_VERIFICATION → IN_PROGRESS already exists in TAS) with the history shown. It
   must **not** go to tier 2 or the platform executor, which has no work surface.
3. **Lineage (A, as a setting).** Recurrences after the hold link to the first task on the **connection** over a
   recurrence window, so "the same problem" survives past 48 hours. The chat offers "same issue?" over the same window.
4. **Information.**
   - Customer: "Your CSP has marked this fixed. Is your internet working?", with yes and no buttons. A no keeps the case
     open with the same CSP, so the customer never has to decide whether to "raise it again".
   - Kapture: shows the hold, so a Wiom CX user does not resolve over it.
   - CSP app: "Checking the fix holds", then resolved or returned.
   - Labels: record how each resolution was verified (health readings, customer, timeout) as a distinct fact, not the
     existing "system verified".
5. **Who does what.** The CSP still fixes. The system, not a Wiom CX user, decides when it is fixed. The customer
   gives one tap of evidence, optional, since health readings suffice.
6. **Money.** No CSP payout per task changes. Quality: a recurrence inside the lineage counts against the first
   resolution's timeliness (the folder already counts reopen minutes from the first intake), announced in advance
   (E1). **Taken to a person:** whether verified downtime on a lineage creates a restorative entitlement extension
   (Customer OS §6, "Restorative"; P2) and which of the two compensation paths is the governed one (step 7 §7).

**Q4, what else moves:**
- Quality OS's long-open and timeliness rules need the hold time treated explicitly.
- TAS needs the returned state, and the CSP and Technician apps need copy (the Technician's celebration screen
  "at once" becomes premature).
- The legacy record and Kapture must hear of the hold and the final resolution. Today nothing joins them (core §7.1).
  This is the single biggest dependency.
- The swap path must enter the same hold (core §7.8).
- `outage-flow` (unchecked): an area outage would fail readings, so a hold must recognise a known outage and not
  return the task to the CSP for it.

**Q7, cost and shifted burden:**
- Build is moderate. The states exist, but the work spans SRO (wiring the hold and the denial route back to the CSP),
  TAS, two apps' copy, the customer chat message, Kapture or legacy sync, and a Quality OS rule change.
- Run cost is a health check per resolution over the window.
- Shifted burden:
  - CSPs carry tasks open slightly longer and see more returned tasks. That is fair under P4, because uptime is the
    CSP's domain, and it is visible, not out of the blue.
  - Customers carry one optional tap.
  - Wiom CX loses repeat calls.
- Net judgement: worth it. It removes a manual loop (customer re-raising, CX re-handling) that Systems Thinking's
  governing rule calls the locator of a missing loop.

**Q8, cases outside the normal path, and who handles them:**
- The customer does not answer. Health readings decide, and with no readings a timeout resolves under a distinct label
  (system).
- The Netbox is off or unplugged by the customer, so there are no readings. This is treated as no evidence, not as a
  failure. The customer is asked, and the timeout applies (system). It must not count against the CSP (C4: attribution
  from evidence).
- A false denial to win extra days. Health readings outrank the customer's word for compensation (C2, C4). This needs
  a person's ruling, with E.
- Area outage during the hold. The task is not returned to the CSP; the case moves to the outage flow (owner
  unchecked: `outage-flow` has no folder).
- The connection ends or deactivation starts during the hold. The task goes UNRESOLVABLE as today (step 4 branch).
- The customer recharges or the plan lapses during the hold. A recharge closes open legacy records today (step 7
  branch). The hold must not be closed by that event (implementation must confirm).
- A late swap commit re-resolves a closed task (ISS-SERVICE-04). The hold must key on its own record, not on the
  service task's status.
- The CSP keeps getting the same connection back. After N returns it becomes option C's repeat-fault path (diagnosis
  required, swap offered). The CSP handles it; persistent cases go to the CSP quality ladder (unchecked).

**Q5, issues touched and how it avoids leaning on them:**
- It adds the gate ISS-SERVICE-01 lacks.
- It records verification separately, rather than reading ISS-SERVICE-07's label.
- It routes denials away from the dead tier-2 and platform path (core §7.4).
- It takes confirmations only through the authenticated customer app, not the open legacy routes (ISS-SERVICE-09,
  ISS-SERVICE-02).
- It does not use Kapture's caller-supplied closing time (ISS-SERVICE-03).

### Known and assumed (Q9)

- **Known (folder):**
  - Resolution has no gate; the customer is never asked; recurrences past 48 hours are unlinked.
  - Compensation follows the legacy record and its extension call is commented out.
  - A CSP resolve leaves the legacy record OPEN.
- **Assumed:**
  - That the customer's drops are visible in Netbox or connection telemetry. Today frequent disconnection is not
    checked at all, and what the connection check service checks is UNKNOWN (step 4 §7).
  - That repeat faults on one connection are common enough to matter.
  - That the "fixed" message came from a Kapture closure.
- **The one assumption that could overturn it:** **that a health signal exists that can tell "held" from "dropping
  again" within a few days.** If the connection check can only say "pinged recently", intermittent drops will pass
  the hold. B then reduces to customer confirmation only, and option C (repeat-fault diagnosis) becomes the main
  lever.
- **Data queries to test it** (descriptive; table names from the folder's terminology identifiers):
  1. Recurrence: for service tasks (`complaint`) with `primary_class = SERVICE_ISSUE` resolved in the last 90 days,
     count the same `connection` with another service-issue intake within 2, 3, 7, 14 and 30 days of `resolved_at`.
     Split by `secondary_subtype`, by whether `reopen_of_complaint_id` / `lineage_id` is set, and by restore-task
     `resolved_by_actor_type`.
  2. Lineage escape: of recurrences within 14 days, the share with no lineage (outside the 48-hour reopen window or a
     different subtype).
  3. Telemetry visibility: for frequent-disconnection tasks later followed by a recurrence, pull Netbox ping or
     session history for the 72 hours after the CSP's Resolve. Do drops appear (ping gaps, session restarts)? Compare
     with tasks not followed by a recurrence. This is the overturning test.
  4. Check result vs recurrence: for no-internet tasks, `system_verification_result` (PASS, FAIL, UNAVAILABLE,
     NOT_RUN) against recurrence within 7 days.
  5. Which message the customer got: legacy `Ticket` records joined to service tasks. What share stayed OPEN after the
     CSP resolve, and what share were resolved in Kapture (`sub_status`), with the time between the CSP resolve and
     the Kapture resolve.
  6. Compensation: for service-type legacy records resolved, the apology hours sent against any entitlement extension
     recorded (customer backend and legacy extension path). Which path ran?
  7. Quality: for CSPs, on-time resolutions that were followed by a recurrence within 7 days, as a share of their
     on-time count (`complaint_resolution_ledger.resolved_within_tat` and the reopen flag).

**Questions for a person:**
- Does verified downtime create a restorative entitlement extension, and on which record (Customer OS §6, §9.3)?
- Which compensation path is the governed one?
- Who should own the stability window value?

**The implementation stage must confirm in code:**
- PENDING_VERIFICATION's timers and routes are usable without the tier-2 consequence.
- What the connection check service can see.
- How a Kapture "move to the CSP queue" or reopen interacts with a held task.
- Whether a recharge event would close a held case.

### FACTS RELIED ON (P1)

1. A CSP Resolve resolves the service task whatever the connection check says. The check runs only for no internet and
   recharge done but no internet. (step 4 §2–3; 02-lifecycles.md, Service task "ASSIGNED, ESCALATED → RESOLVED" via
   system check; core §7.2)
2. Every close is recorded as "system verified", customer outcome "not required". (step 4 §3 "Labels")
3. PENDING_VERIFICATION, the customer-verification route and timer, and the customer check result have no live caller.
   A denial would go to tier 2 and platform takeover. (02-lifecycles.md, Service task rows to and from
   PENDING_VERIFICATION; Customer check result)
4. A CSP Resolve does not move the legacy record, and nothing tells the customer. (step 4 §1 note, §2; 01-actions.md,
   Customer "Messages: read updates"; core §7.1, §7.10)
5. A Kapture resolve sends the customer a "resolved" message and rating link, and (for service type) an apology quoting
   extra hours. (01-actions.md, Wiom CX user "Kapture: resolve"; step 7 §2)
6. A reopen is a new service task, linked only within SRO's 48-hour reopen window for the same connection, class and
   subtype. Its resolution minutes count from the first task's intake. (02-lifecycles.md, Service task
   "(new) → INTAKE"; Measures and clocks; step 7 §3)
7. The chat offers "same issue?" only for a record resolved in the last 48 hours, and refuses chat reopens after 48
   hours. The direct reopen button has no window. (step 1 §3; step 7 §2 branches; 02-lifecycles.md, Chat session
   "C → C_ASK_SAME")
8. If the legacy record is still OPEN, a new chat report shows that record and no new one is raised. (step 7 §2
   branches; step 1 §2)
9. Frequent disconnection is the others type, a 24-calendar-hour deadline, and is outside the connection check. (step 1
   §3; 02-lifecycles.md, Measures and clocks; step 4 §3)
10. Compensation follows the legacy record. The customer backend's plan extension is commented out. The legacy
    extension path exists, and which runs is UNKNOWN. (step 7 §3, §7; core §7.7)
11. The quality verdict uses resolution timeliness, long-open (48 hours) and customer rating, and sets bonus
    eligibility. The ledger gets a reopen row with a reopen flag. (02-lifecycles.md, Measures and clocks; step 7 §3)
12. A committed swap resolves the task. (core §7.8; step 6 §1)
13. The restore task has AWAITING_VERIFICATION and a path back to IN_PROGRESS. (02-lifecycles.md, Restore task)
14. Hazards ISS-SERVICE-01, -02, -03, -04, -07, -09 as worded. (step 4 §6; step 7 §6; step 6 §6; step 1 §6)

### Files read (P1)

- `../USING-WORKFLOW-CONTEXT.md`
- `00-core.md` (in full)
- `01-actions.md` (Customer, CSP owner, Technician, Wiom CX user, Platform executor)
- `02-lifecycles.md` (Service task, Assignment, Restore task, System check result, Customer check result, Legacy
  service record, Chat session, Measures and clocks)
- `steps/04-resolve-and-close.md`, `steps/03-csp-works-task.md` (upstream), `steps/07-reopen-and-after.md`,
  `steps/01-problem-raised.md`, `steps/06-netbox-swap.md` (swap as resolution)
- `SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md` (identifiers)
- `00-global-context/00-Wiom-Company-Context.md`, `00-global-context/02-Wiom-Strategic-Tradeoffs.md`
- `01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`,
  `12-Wiom-CSP-OS-Principles-WIP.md`, `14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`
- `context/03-interdependence-context/README.md` (not built)

---

## P2 · CSP: escalated and taken away before I could close it; I can't see who has it

### Reporter's claims, checked against the folder

| Claim | What the folder says | Verdict |
|---|---|---|
| "The task got escalated on me" | The CSP is never told of an escalation. The tier arrives empty in the drilldown, and no push goes out for an escalation, a breach, a reassignment, a takeover or a cancellation (01-actions.md, CSP owner "open the restore task", "Pushes"; step 5 §3 "What the CSP sees") | **The CSP inferred it.** The system never said so. What they saw was the card changing |
| "Taken out of my hands before I could get back to the house" | Tier 0 fires at intake plus the first-response window if no first-response stamp exists. The stamp never leaves TAS, so **any** unresolved task escalates even if the CSP accepted in time. The assignment goes REASSIGNED, and TAS cancels the restore task with no replacement (step 5 §2–3; step 3 §3 "What first response means"; core §7.4). **But** every escalation timer sits on a task scheduler that prod config turns off (core §7.3; step 5 §1) | **Plausible but not certain.** If the scheduler really is off, tier 0 did not do this. The other ways a card leaves a CSP are: a Wiom CX user's Kapture closure (card COMPLETED, "Customer says internet is working"); the connection ending (CANCELLED, shown as resolved); and platform takeover (needs a hand-off limit of 2 or less) (step 3 §1 exits; step 4 §2 branches; 02-lifecycles.md, Restore task). Which one happened is the first data question (Q9) |
| "I can no longer see who's handling it or what's being done" | After a tier-0 reassignment **nobody** handles it. The service task returns to ASSIGNED under the same CSP with no open assignment and no restore task (step 5 §3 "Hand-off"; core §4 "ORPH: Nobody works it"). After a platform takeover, the platform executor has no work surface (01-actions.md, Platform executor). The cancelled card's drilldown reads "Issue resolved / Connection is back online" (01-actions.md, CSP owner; terminology §4, `RESOLVED` display) | **True, and worse than the CSP thinks.** There is no one to see. The app also shows a false "resolved" |
| "I look like I abandoned him" | The customer still sees the open legacy record, with a contact card carrying the CSP Admin's or owner's real number (01-actions.md, Customer "report an internet problem"; ISS-SERVICE-10). The customer is never told of an escalation or takeover (01-actions.md, Customer "Messages") | **True.** The customer is pointed back to a CSP who no longer has the task |
| "Will this count against me?" | Below the hand-off limit the executor stays the same CSP (step 5 §2). The TAT breach signal fires at the deadline if the task is still open with a CSP executor (step 5 §3). Long-open counts tasks unresolved 48 hours after opening. Timeliness counts open breached tasks (02-lifecycles.md, Measures and clocks). Platform-executor tasks are excluded (same) | **Likely yes,** in the orphan case: the CSP is scored on a task it can no longer act on. No, only if it went to the platform |
| "Will he come back to me next time?" | Intake routes to the CSP on the customer's newest connection (step 2 §3 "Who is the CSP"). No code sends a reallocation, and TAS ignores one (core §8 "CSP reassignment") | **Yes.** The next service task routes to the same CSP. (The CSP does not own the customer, CSP OS P2. The connection stays with them.) |

### Q1 · Where does this problem live?

- **Step 5** (escalation and takeover: auto-reassignment cancels the card and names no one). Upstream, **step 3** (CSP
  works the task: the first response is recorded only inside TAS). **Step 2**, where the timers are armed, is
  upstream of both. **Step 4** applies if the cause was a Kapture closure or the connection ending.
- **Actor:** CSP owner or Admin (01-actions.md, CSP owner: "open the restore task", "send to team", "Pushes").
- **Records:**
  - `Service task: ASSIGNED → ESCALATED → ASSIGNED`
  - `Assignment: OPEN → REASSIGNED`
  - `Restore task: ACCEPTED / ASSIGNED_TECHNICIAN → CANCELLED`
  - `Restore urgency` (02-lifecycles.md)
- Core §5 router rows used: "A task escalated although the CSP accepted it in time" (5, 3); "A restore task vanished
  from the CSP's list…" (5, 4); "The CSP never hears of an escalation, a breach or a takeover" (5, 3); "Cases stuck
  with nobody working them…" (5, 2).

### Q2 · Why does it happen?

1. **Information flow, TAS to SRO.** The CSP's accept stamps first response inside TAS only. SRO still sees no
   response and escalates on time alone (step 3 §3; 01-actions.md "send to team, picking self").
2. **Rule: escalation takes away and gives to no one.** Auto-reassignment names no executor. TAS creates a replacement
   only for a named CSP executor type, which SRO never sends (02-lifecycles.md, Restore task "→ CANCELLED"; step 5 §4
   "New executor on reassignment: none named").
3. **Rule: takeover leads nowhere.** The platform executor has no interface. Who works it is UNKNOWN by owner ruling
   (core §9; 01-actions.md, Platform executor). With the code-default hand-off limit, takeover is never reached at all
   (step 5 §3).
4. **Information flow, SRO to the CSP.** There is no push for escalation or cancellation. A cancelled card displays as
   "Issue resolved" (step 5 §3).
5. **Incentive and rule: scoring does not follow control.** The task stays under the CSP's name for the breach,
   long-open and timeliness metrics after its card is gone (02-lifecycles.md, Measures and clocks; step 5 §3 "Money").
6. **Uncertainty.** Whether any of this runs depends on the task scheduler being on in prod (core §9). If it is off,
   the "taken away" event was most likely a Kapture closure or a connection end. That has the same information gap
   (no push; "Customer says internet is working"), but a different cause.

### Q3 · What can change, and what can't?

- **CSP OS gate** (01-solution-context/12 §2, §11; all four tests run). The present behaviour fails **Standing**:
  - S1, "Never left looking small": the CSP stands before the customer "looking lost, powerless or overruled", which
    is exactly this case.
  - P4, "Risk follows control": the CSP is scored on a task it can no longer touch.
  - P8, "They see their own work".
  - E1, "No changes out of the blue".
  These are binding redesign signals, not trade-offs.
- **Customer first** (02-Strategic-Tradeoffs, "The one that governs the rest"; CSP OS gate test 1). A stalled case
  must still reach someone who acts. Simply never escalating fails the customer. The escalation loop stays; it must end
  in a real holder.
- **Neutral rules** (Tradeoffs §7) and **replaceable never casually** (CSP OS P11). Moving the case to another CSP
  needs cause, the same rule for every CSP. Timer-based removal of a CSP who did respond is not cause.
- **The customer is Wiom's** (Company Context §7; CSP OS P2). "Will he come back to me" is answered by the connection,
  not by ownership. Wording to the CSP must say "Wiom customer" and "connection" (CSP OS §10).
- **Must go to a person:** who works a platform task (core §9, owner ruling UNKNOWN). No design here can assume a
  platform holder exists.

### Q4 · What else moves if I change it?

- **SRO's** first-response stamp and timers; the Assignment record's REASSIGNED and OPEN states; the hand-off timer,
  limit and takeover (step 5 §4).
- **TAS:** what it does on a reassignment (cancel vs keep), urgency marks and nudges (step 3 §4). Pushes come through
  the CSP notification service (core §3).
- **Quality OS:** the breach signal (seven class and subtype pairs) and long-open. Who the executor is decides
  inclusion (step 5 §3; 02-lifecycles.md, Measures and clocks).
- **IVR calling code:** repoints to the CSP owner on a take-back. Whether that works in prod is UNKNOWN (step 3 §7).
- **Customer:** today the contact card points back to the CSP, and nothing tells the customer of escalation
  (01-actions.md, Customer).
- **Kapture:** shows none of the CSP-side state (01-actions.md, Wiom CX user, panel note). A Wiom CX user cannot see
  that a case is orphaned.
- **Other workflows** (core §8, unchecked): `threshold-attention-ladder` and `attention-ack` (urgent and overdue marks,
  unread counts) run beside the ladder and "do not talk to it" (step 5 §5 precedents). `quality-compliance-ladder` and
  `bonus-qualification-window` (bonus eligibility). CSP reassignment (no sender today).

### Q5 · What's already broken or unknown nearby?

- **Hazards:**
  - ISS-SERVICE-02: the timer routes accept any caller. The design must not depend on escalation timers being genuine
    (step 5 §6).
  - ISS-SERVICE-08: TAS checks the CSP, not the named Technician (step 3 §6).
  - ISS-SERVICE-10: the raw number reaches the apps and the customer (step 3 §6; step 1 §6).
  - ISS-SERVICE-01: an accepted or named task is not a visit (step 3 §6).
- **Unknowns:**
  - Whether the task scheduler is on.
  - The live first-response window, hand-off window and limit (core §9).
  - Whether TAS's urgency timers fire in prod (step 3 §7).
  - Who works platform tasks (core §9).
  - Whether the newer record service carries Kapture closures (core §9).

### Q6 · How would we know it worked?

- Restore tasks cancelled while ACCEPTED, ASSIGNED_TECHNICIAN or IN_PROGRESS with no successor restore task: should go
  to zero.
- Service tasks ASSIGNED with no OPEN assignment and no live restore task (orphans), and their age: should go to zero.
- Breach signals and long-open counts on tasks whose restore task was cancelled before the deadline: should go to zero.
- First-response stamps present in SRO for tasks accepted in TAS: should match.
- CSP-side: share of CSPs whose card count dropped by a cancellation with no push. Customer-side: helpline re-contacts
  on orphaned cases.
- Guard: the time from intake to a real holder acting on stalled cases (the customer test) must not get longer.

### Q7 · Is the benefit worth the total cost?

See the recommendation. The core repair is small: one signal from TAS to SRO, plus pushes and honest copy. A real
holder for stalled cases is the expensive part, and it is owner-gated.

### Q8 · Outside the normal case

Covered in the recommendation.

### Q10 · Is this the right place to intervene?

The pain shows at step 5, but two causes are upstream:
- In **step 3**, the CSP's response never leaves TAS, which is an information-flow defect.
- In **step 2**, the timers are armed against a stamp that cannot arrive.

Fixing the ladder's ending (step 5) without fixing the stamp would still pull tasks off responsive CSPs. Fixing only
the stamp would still leave a non-responsive CSP's case orphaned. So both places are needed.

There is also a step-removal option. The tier-0 "first response" escalation duplicates TAS's own urgency ladder
(nudges, URGENT, OVERDUE), which already runs on the same restore task (step 5 §5 precedents). Merging the two removes
a whole escalation stage.

In systems terms (01-solution-context/10 §4), the main lever is **information flows** (the CSP's response isn't seen;
the CSP isn't told). The second is **balancing loops**: the escalation loop exists but ends by removing the actor
rather than adding one. Its governing rule applies too: CSPs and customers manually phoning each other is the locator
of the missing loop.

### Options

| # | Option | Kind | What changes | Main weakness |
|---|---|---|---|---|
| A | **Carry the first response, and tell the CSP the truth.** TAS's accept, member naming or Resolve stamps first response in SRO, so tier 0 never fires on a task the CSP took up. Every escalation, cancellation, Kapture closure or connection end sends the CSP a push. The drilldown shows the stored state ("Closed by Wiom support", "Connection ended", "Escalated: still yours") instead of "Issue resolved" | Information flow (steps 3, 5) | The P2 situation cannot arise for a CSP who accepted. When the card does leave, the CSP knows why and who closed it | Leaves the orphan ending for CSPs who really don't respond. An accept costs nothing, so a CSP can accept everything to dodge tier 0, and tier 0 then measures nothing (Q8) |
| B | **Escalation never takes a task away without a named holder** (removes or merges a step). Fold tier 0 into TAS's urgency ladder: escalation raises urgency, unread marks and visibility, and the case **stays with the CSP** until a holder with a work surface takes it. Removal happens only on a named transfer. Until the owner rules who the platform holder is, the "holder" is the Wiom CX queue in Kapture, which then needs the case visible there | Rules (step 5), merging the tier-0 stage into step 3's urgency | No orphans. No cancelled-but-scored tasks. The CSP sees "Overdue: Wiom support is now following this up" rather than a vanished card | Needs a Kapture view of CSP-side state (none today), and an owner ruling on the platform holder |
| C | **Commit-to-visit at accept** (a different place: step 3 entry, customer-facing). On accept, the CSP picks a visit window. The customer is told who is coming and when, which the folder says never happens today (core §7.10). Escalation measures against the CSP's own committed window and the deadline, not against an invisible first-response timer | Rules plus information, upstream | The CSP's word to the customer becomes the system's word (S1). Escalation fires only on a missed commitment the CSP made | More CSP input (a free choice risks negotiation, so it must be a fixed choice list, persona §3 "will not write free text"). Larger build across the customer app and TAS |
| D | **Real reassignment to another CSP** in the locality (two or more per locality, Tradeoffs §6) when the deadline passes | Rules | The case reaches someone with a work surface | Moves work between CSPs on a timer: P11 needs cause. It touches allocation and earnings (unchecked), and the visit is to a connection another CSP wired, which is P4 trouble. Owner decision |

### Recommendation: A now, plus B as the rule; C as a later step

**The change:**

1. **Information (A).** The CSP's first action in TAS (accept, name a member, Resolve) reaches SRO as the first
   response. Tier 0 then fires only on tasks nobody took up.
2. **Rule (B).**
   - No escalation cancels a CSP's restore task unless a named holder with a work surface takes the case in the same
     move. Escalation means "more attention", not "taken away".
   - Below that, the CSP keeps the task, with the URGENT or OVERDUE marks TAS already has and the deadline warning
     push.
   - Takeover to a holder happens only once the owner names who works platform tasks and gives them a surface. Until
     then, a stalled case is surfaced to Wiom CX in Kapture, with the CSP-side state (accepted, member named, overdue).
3. **Information to the CSP.**
   - A push and a true drilldown state for every way a card ends: "Escalated: still yours, due by …", "Wiom support
     closed this after the customer confirmed it was working", "Connection ended", and, once it exists, "Wiom support
     has taken this over; you don't need to act".
   - Never "Issue resolved" on a cancelled card.
   - The wording follows CSP OS §10: impersonal, no blame, "Wiom customer" and "connection".
4. **Scoring.**
   - A task counts against a CSP's long-open and timeliness only while the CSP is its holder.
   - From the moment a named holder takes it, it leaves the CSP's count (P4: risk follows control).
   - Breach signals fire only for tasks the CSP still holds.
   - Announced in advance (E1).
5. **Customer.** When a case changes holder, the customer is told who has it now. The contact card then points to the
   current holder, not the CSP's real number (ISS-SERVICE-10 is a separate defect, which must not be leaned on).

**Q4, what else moves:**
- SRO's first-response handling and reassignment rule.
- TAS's reaction to reassignment (keep the card, not cancel) and its pushes, through the CSP notification service.
- The CSP and Technician app copy.
- Quality OS's inclusion rule (holder-based).
- Kapture (a view of CSP-side state).
- The legacy message templates for the customer.
- `threshold-attention-ladder` / `attention-ack` (unchecked). The merged urgency becomes the only CSP-facing
  escalation signal, so those workflows' marks must agree with SRO's tiers.

**Q7, cost and shifted burden:**
- A is small: one event from TAS to SRO, push templates, and drilldown copy.
- B is medium: the SRO and TAS rule change, plus a Kapture view, which is the costly part because Kapture is a third
  party mirrored by the legacy system (01-actions.md, Wiom CX user).
- Shifted burden:
  - Wiom CX takes stalled cases until the platform holder exists. That is a real headcount cost, and it strains
    Tradeoffs §9 (automation over headcount) and Company Context test 5. I name the strain; it is a matter of degree,
    not a hard limit.
  - CSPs carry more pushes, but fewer surprises.
- Net: A is clearly worth it. B is worth it because the alternative (orphans scored against CSPs) fails two binding
  CSP gate tests.

**Q8, cases outside the normal path, and who handles them:**
- **A CSP who accepts everything at once to stop tier 0** (an abuse of A). Tier 1 at the deadline, TAS's
  OVERDUE mark and the breach signal still apply. Accepting is not a visit (ISS-SERVICE-01). The system handles this;
  P1's verification hold is the real guard.
- **A CSP who never responds.** The case goes to the named holder (Wiom CX today), and the customer is told (Wiom CX).
- **The task scheduler is off in prod.** Then tier 0 and tier 1 never run, and the case simply ages with the CSP. The
  breach signal still fires (callback scheduler on). B's "surface to Wiom CX" must then hang off the breach signal or
  TAS's OVERDUE mark, not the task scheduler (implementation must confirm).
- **The CSP is exiting.** TAS gives exiting CSPs no new tasks (in-memory list, core §8). A live task held by an
  exiting CSP needs a named holder (owner, unchecked: `csp-exit-journey`).
- **A Technician is named when the task moves.** The Technician gets a push too. Today they get none on cancellation
  (01-actions.md, Technician "Pushes").
- **The connection ends mid-task.** UNRESOLVABLE as today, but the CSP is told "Connection ended".
- **A Kapture closure while the CSP is on the way.** The CSP is told "Closed by Wiom support". This is the step 4
  router case "A Wiom CX user closed it in Kapture, but a Technician was still sent". Whether the closure reaches SRO
  depends on the newer record service (core §9).
- **Timer routes called by an outsider** (ISS-SERVICE-02). The design must not treat an escalation event as genuine
  proof of CSP fault. Scoring keys on holder and deadline, not on escalation events.

**Q5, issues touched and how it avoids leaning on them:**
- It removes reliance on the dead first-response stamp and the empty reassignment.
- It doesn't use the platform executor until the owner names one.
- Scoring doesn't key on escalation events (ISS-SERVICE-02).
- It doesn't rely on naming to limit who acts (ISS-SERVICE-08).
- It doesn't assume numbers are hidden (ISS-SERVICE-10).

### Known and assumed (Q9)

- **Known (folder):**
  - The first response never reaches SRO.
  - Tier 0 cancels the card and names no one.
  - There is no push for escalation or cancellation.
  - The cancelled drilldown says "Issue resolved".
  - Scoring follows the executor, and the executor stays the same CSP below the limit.
- **Assumed:** that this CSP's card left through **tier 0 auto-reassignment**.
- **The one assumption that could overturn it:** **that the escalation ladder is running in prod at all** (core §9,
  task scheduler off in prod config, Parameter Store may override). If it is off, no CSP has ever lost a card this way.
  The real cause would be Kapture closures or connection ends. Option A's honest-ending pushes and drilldown would
  then be the whole fix, and B would be a guard for when the ladder is switched on.
- **Data queries to test it:**
  1. Restore tasks moved to CANCELLED in the last 90 days, split by the previous state (PENDING_ACCEPTANCE, ACCEPTED,
     ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION) and by trigger (reassignment, takeover, unresolvable,
     reclassification). Also restore tasks COMPLETED with `resolved_by_actor_type` = Wiom CX user. This shows which
     mechanism takes cards away.
  2. Service tasks with `escalation_tier` = 0 or 1 set, by month. Any non-zero count means the task scheduler is on.
     Cross-check against Parameter Store `AWS_SCHEDULER_ENABLED`, `FIRST_RESPONSE_SLA`, `MAX_AUTO_REASSIGNMENT_ATTEMPTS`.
  3. Orphans: service tasks in ASSIGNED with no assignment in OPEN and no live restore task. Count, age, and how they
     ended (Kapture closure, connection deactivated, reopen).
  4. Of tasks escalated at tier 0, the share whose restore task had already reached ACCEPTED or ASSIGNED_TECHNICIAN
     before the first-response window (accepted in time but still escalated).
  5. Quality impact: breach signals (`COMPLAINT_SLA_BREACHED`) and long-open counts on tasks whose restore task was
     CANCELLED before the deadline, per CSP per week.
  6. Executor after the ladder: tasks with `executor_type` = PLATFORM and how they ended.

**Questions for a person:**
- Who works a platform task, and through what surface (core §9 owner ruling)?
- Until then, should Wiom CX hold stalled cases, accepting the headcount strain?
- Is moving a case to another CSP in the locality ever allowed, and on what cause (P11)?

**The implementation stage must confirm in code:**
- The prod scheduler and parameter values.
- That TAS's first-response stamp can be sent without double-firing tier 0.
- How TAS reacts to a reassignment that carries no executor.
- Whether the attention-framework marks and SRO tiers can share one signal.

### FACTS RELIED ON (P2)

1. The first response is recorded in TAS on accept, member naming or Resolve, and never sent to SRO. (step 3 §3;
   01-actions.md, CSP owner "send to team, picking self"; 02-lifecycles.md, Restore task "PENDING_ACCEPTANCE →
   ACCEPTED")
2. Tier 0 fires at intake plus the first-response window on any task still ASSIGNED without the stamp. The assignment
   goes REASSIGNED, and TAS cancels the restore task with no replacement. (02-lifecycles.md, Service task "ASSIGNED →
   ESCALATED" (first-response timer); Assignment "OPEN → REASSIGNED"; Restore task "→ CANCELLED"; step 5 §2–3)
3. All escalation timers need the task scheduler, off in prod config, which Parameter Store may override. (core §7.3,
   §9; step 5 §1, §4)
4. The hand-off below the limit keeps the same executor with no open assignment. Takeover needs a live limit of 2 or
   less. The platform executor has no work surface. (step 5 §3; 01-actions.md, Platform executor; core §4)
5. There is no push for escalation, TAT breach, reassignment, takeover or cancellation. A cancelled task's drilldown
   reads "Issue resolved / Connection is back online", and its card line can say "Platform takeover". (01-actions.md,
   CSP owner "open the restore task", "Pushes"; step 5 §3)
6. The TAT breach signal (callback scheduler, on in prod) fires at the deadline if the task is still open with a CSP
   executor, for seven class and subtype pairs. Long-open and timeliness count breached and long-open tasks. Platform
   tasks are excluded. (step 5 §3; 02-lifecycles.md, Measures and clocks)
7. Other ways a card leaves: a Kapture closure (COMPLETED, resolver Wiom CX user, "Customer says internet is
   working"), or the connection ending (CANCELLED). (step 3 §1; step 4 §2; 01-actions.md, CSP owner)
8. The customer sees the open legacy record with a contact card carrying the CSP Admin's or owner's real number, and
   is never told of an escalation or takeover. (01-actions.md, Customer; ISS-SERVICE-10)
9. Intake routes to the CSP on the customer's newest connection. No reallocation event is sent. (step 2 §3; core §8)
10. The Kapture panel shows nothing of the service task, the restore task or an escalation. (01-actions.md, Wiom CX
    user panel note)
11. TAS's urgency marks and nudges run beside the ladder and do not talk to it. (step 5 §5; step 3 §3)
12. Hazards ISS-SERVICE-01, -02, -08, -10 as worded. (step 3 §6; step 5 §6; step 1 §6)

### Files read (P2)

- `../USING-WORKFLOW-CONTEXT.md`
- `00-core.md` (in full)
- `01-actions.md` (CSP owner, Admin, Technician, Customer, Wiom CX user, Platform executor)
- `02-lifecycles.md` (Service task, Assignment, Restore task, Restore urgency, Measures and clocks)
- `steps/05-escalation.md`, `steps/03-csp-works-task.md`, `steps/02-service-task-created.md` (upstream),
  `steps/04-resolve-and-close.md`
- `SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md`
- `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`
- `01-solution-context/10-Wiom-Systems-Thinking.md`, `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`,
  `15-Wiom-Evidence-Principles-WIP.md`
- `context/03-interdependence-context/README.md` (not built)

---

## P3 · Wiom CX user: customer says still down on a closed task; reopen or fresh, what happens to the turnaround time, who owns it

### Reporter's claims, checked against the folder

| Claim | What the folder says | Verdict |
|---|---|---|
| "A service task I can see was already closed out" | A Wiom CX user works in Kapture. Kapture shows the legacy service record and **nothing** of the service task, the restore task, the named Technician or an escalation (01-actions.md, Wiom CX user panel note; core §7.10). What they see as "closed out" is the **legacy record** in RESOLVED or CLOSED. After a CSP resolve, the legacy record stays **OPEN** while the service task is CLOSED (step 4 §1; 02-lifecycles.md, Legacy service record "Stays in step by: … disagree for good after a CSP resolve") | **Mistaken in a way that matters.** The CX user cannot see the service task. There are two different situations behind "closed" (below) |
| "Reopen that same task or raise a fresh one" | No action reopens a service task. **Every reopen is a new service task**, linked to the earlier one only inside SRO's 48-hour reopen window for the same connection, class and subtype. The old task's state does not move (02-lifecycles.md, Service task intro and "(new) → INTAKE"; step 7 §3) | **The choice is between two legacy-record actions** that both create a new service task. The difference is lineage, and the CX user's choice does not decide it |
| "What happens to the turnaround time already running" | The old task's deadline is spent. It was scored when resolved, and its ledger row stays (step 7 §3 "Quality"). A reopen gets **its own deadline**, but its resolution minutes count from the first task's intake (02-lifecycles.md, Measures and clocks, deadline note). The customer-facing turnaround time (4 or 24 hours) belongs to the legacy record and is not the service task's deadline (02-lifecycles.md, Measures and clocks). Whether a reopen resets the customer-facing turnaround time is not stated | **Nothing "already running" carries over** except, for a linked reopen, the minutes counted from the first intake |
| "Who ends up owning it" | SRO routes every intake to the CSP on the customer's newest connection, in any state (step 2 §3). A title that maps to no problem is REDIRECTED with no executor, and nobody is told (step 2 §2) | **The same CSP**, almost always. The real risk is not "wrong owner" but "no owner", if the title falls through |

### What the CX user can do today, by what Kapture shows

| Kapture shows | Today's mechanics | Effect |
|---|---|---|
| Legacy record **RESOLVED or CLOSED** (a Kapture closure, a rating, a recharge, an auto-close or a bulk close) | **Kapture: reopen**: Legacy service record RESOLVED, CLOSED → OPEN, priority high. SRO gets an intake notice as call centre, and a new service task is linked as a reopen if within 48 hours of the last resolution (01-actions.md, Wiom CX user "Kapture: reopen"; 02-lifecycles.md, Legacy service record "RESOLVED, CLOSED → OPEN") | A new task goes to the same CSP with a fresh deadline. It is linked only inside 48 hours. Whether the legacy 48-hour window applies to Kapture reopens is unclear: it "applies only to the booking service's chat source and one internal source" (02-lifecycles.md), and which internal source is not stated |
| Legacy record **OPEN** (the CSP resolved; the service task is CLOSED; the CX user sees an "open" record and may believe it is still being worked) | Kapture reopen is not offered (it needs RESOLVED or CLOSED). Creating a new record makes a second OPEN legacy record and a new service task (unlinked unless within 48 hours). Kapture resolve then reopen would send the customer a "resolved" message, a rating link and an apology push first (01-actions.md, Customer "Messages"; step 7 §2). Whether re-moving the open record to the CSP queue re-sends intake is not stated | No action is clean. **This is the case behind the CX user's uncertainty**, and the folder flags it: "How often the legacy record stays OPEN after a CSP resolve" is an unknown (step 7 §7) |

### Q1 · Where does this problem live?

- **Step 7** (reopen, rating and after close: the reopen paths and lineage) and **step 4** (resolve and close: a CSP
  close that never reaches the legacy record). **Step 1** is the entry the CX user is re-running (Kapture: create a
  record, then move it to the CSP queue). **Step 2** is downstream, where intake decides lineage and owner.
- **Actor:** Wiom CX user (01-actions.md, Wiom CX user: "Kapture: create", "move to the CSP queue", "resolve",
  "reopen").
- **Records:**
  - `Legacy service record` (OPEN / RESOLVED / CLOSED, legacy system and Kapture)
  - `Service task` (CLOSED; a new one through `(new) → INTAKE`)
  - The reopen lineage
- Core §5 router rows used: "The CSP resolved, but the customer's record stays open and no rating comes" (4, 7); "A
  reopen refused, or a fresh task instead of the old one" (7, 1); "The customer says it was marked resolved but the
  internet is still down" (4, 3, 7).

### Q2 · Why does it happen?

1. **Information flow.** The CX user decides from Kapture, which mirrors only the legacy record. Kapture shows nothing
   of the service task, the resolver, the system check result (PASS, FAIL or UNAVAILABLE) or the Technician
   (01-actions.md, Wiom CX user panel note). They cannot tell "CSP marked it fixed" from "Wiom CX closed it" from
   "auto-closed".
2. **Three records, no reconciliation.** A CSP resolve never moves the legacy record, so "closed" in one place and
   "open" in another are both normal (core §7.1).
3. **Rule: lineage is decided by timing and labels, not by the CX user's choice.** Reopen and fresh both create a new
   service task. Linking depends on SRO's 48-hour window and an exact match of connection, class and subtype
   (02-lifecycles.md, Service task "(new) → INTAKE").
4. **Rule: titles decide routing.** A record whose title maps to no problem is REDIRECTED silently (core §7.6), so a
   "fresh one" typed with a non-standard title reaches no CSP.
5. **The root, upstream:** the task was closed without the customer, and with no check for most subtypes
   (core §7.2). The CX user is absorbing by hand the gap left at step 4.

### Q3 · What can change, and what can't?

- **Customer OS (binding §9):**
  - C1, one fact with one owner: whether this customer's fault is resolved has three owners today.
  - §7 settled: "The ticket is closed, so it is fixed. No."
  - §7 settled: "This case needs something outside the toolkit. No." Improvising is a breach. Either escalate for a
    toolkit review, or close cleanly.
  The CX user improvising between reopen and fresh is exactly that.
- **CSP OS's governing rule:** "If a case seems to need someone's judgement to come out right, the rule is wrong"
  (12, closing; §11.4). The CX user's dilemma is a rule defect to report, not a training gap.
- **Tradeoffs §2:** Wiom owns the front line of support, so changing what the CX user sees and does is in Wiom's
  hands. **§9 automation over headcount:** the fix should remove the call, not script it.
- **CSP gate:** the owner of a reopen stays the connection's CSP (P1 demand comes from the system; P4 risk follows
  control). Any change in how reopens score must be announced (E1).
- **Hard limits:** none touched.

### Q4 · What else moves if I change it?

- **Legacy system and Kapture** (reopen paths, the customer-facing turnaround time, the TAT breach message, priority)
  (02-lifecycles.md, Legacy service record).
- **SRO intake:** de-duplication skips call-centre intake (step 2 §3), so duplicate legacy records give duplicate
  tasks. Lineage and deadlines also live here.
- **TAS:** a new restore task and pushes for the CSP (step 2).
- **Quality OS:** each reopen adds a ledger row with the reopen flag, and the original row stays (step 7 §3).
- **Customer messages and compensation:** these hang off legacy resolves, so a "resolve then reopen" workaround fires
  an apology and maybe compensation (step 7 §2–3).
- **Chat:** an OPEN legacy record blocks the customer's own chat re-raise (step 1 §2), which is why the customer
  calls.
- **Other workflows** (core §8, unchecked): `renewal-recharge-habit` (a recharge closes open legacy records, so a
  record may read CLOSED for a reason unrelated to a fix); `netbox-recovery` (if the connection has ended, intake still
  routes to the old CSP, step 2 §3); `outage-flow` (if an area outage is the cause, nothing tells the CX user,
  01-actions.md, Kapture panel note "no code read sets an outage flag").

### Q5 · What's already broken or unknown nearby?

- **Hazards:**
  - ISS-SERVICE-09: the legacy routes take no identity. Don't treat a reopen as the customer's act (step 7 §6).
  - ISS-SERVICE-01: a false resolution comes back as a reopen. Don't count reopens as new faults without the lineage
    (step 7 §6).
  - ISS-SERVICE-03: Kapture closure time is supplied by the caller (step 4 §6).
  - ISS-SERVICE-02: SRO intake accepts any caller (step 2 §6).
- **Unknowns:**
  - Whether the newer record service carries Kapture closures and title changes, and whether anything tells the
    legacy record of a CSP resolve (core §9).
  - How often the legacy record stays OPEN after a CSP resolve (step 7 §7).
  - How often titles fall through to "other" (step 2 §7).
  - Whether the legacy rating service changes the record (step 7 §7).

### Q6 · How would we know it worked?

- Repeat contacts: customers with a second helpline or Kapture contact within 7 days for the same connection after a
  "still down" call. Should fall.
- Duplicate OPEN legacy records per customer. Should fall to zero.
- The share of "still down" contacts that end in a linked lineage task rather than an unlinked new task. Should rise.
- REDIRECTED service tasks created from CX-created records. Should fall to zero.
- Handle time for "still down" calls (if the CX tool records it).
- Guard: CSP timeliness and long-open, weekly, so that lineage scoring does not produce sudden swings (E1, E2).

### Q7 · Is the benefit worth the total cost?

See the recommendation. The cheapest worthwhile piece is a single "still not working" action that does the
lineage-correct thing whatever the legacy record's state. The deeper piece, a CSP resolve reaching the legacy record,
is shared with P1 and pays off across all three problems.

### Q8 · Outside the normal case

Covered in the recommendation.

### Q10 · Is this the right place to intervene?

The problem **shows** at the CX user's decision (step 7 and step 1 re-entry), but it **starts** at step 4. A close
that nobody verified, and that never reached the record the CX user sees, creates both the customer's call and the CX
user's blindness.

The strongest lever is to **remove the decision**. The CX user should not have to choose between reopen and fresh, or
reason about turnaround clocks. One action ("customer says still not working") should apply a system rule. Better
still, upstream, the case should not be closed until it held (P1's option B), which removes most of these calls.

In systems terms:
- **Rules:** the decision belongs to the system.
- **Information flows:** Kapture should show the service-task truth.
- Systems Thinking's governing rule applies: repeated manual effort marks the missing loop.

### Options

| # | Option | Kind | What changes | Main weakness |
|---|---|---|---|---|
| A | **A rule card for CX today** (no build). If Kapture shows RESOLVED or CLOSED, use Kapture reopen. If OPEN, escalate to a named internal owner rather than creating a second record. Always use a standard internet-problem title. Tell the customer the same CSP will be sent and within what time | Process | Stops the worst outcomes now: duplicates, REDIRECTED fresh records, and a "resolved" message sent to an angry customer | Relies on judgement and on what the CX user cannot see. It hard-codes today's quirks. Customer OS §7 calls improvising a breach, so this is a stopgap only |
| B | **One "still not working" action; the system decides lineage** (removes a step: the CX user's decision). Kapture gets one action on any record of the customer, whatever its state. It sends a still-down notice keyed to the **connection**. SRO then decides: if the latest service task on this connection resolved within the recurrence window, it opens a linked reopen (same lineage, same CSP, with resolution counted from the first intake); otherwise a new task. It always uses the standard title, so it can never be REDIRECTED. The legacy record moves to OPEN in place, with no second record and no "resolved" message | Rules | The CX user tells the customer one thing: "Your earlier fault is reopened with your CSP." Turnaround: a new deadline for the CSP's visit, with the fault's total time counted from the first report | Needs a new legacy action and a Kapture button (third party). The lineage window is a setting needing an owner |
| C | **Show the truth in Kapture** (information flow, step 4 → Kapture). The Kapture panel shows: service-task state, who resolved (CSP, Technician, Wiom CX, system), the system check result, when, the lineage count, and any live restore task | Information | The CX user can say "your CSP marked it fixed at 3 pm; the line check failed" | Still leaves the decision with the CX user. Kapture integration cost |
| D | **Close the gap upstream** (a different place in the journey: step 4). A CSP resolve reaches the legacy record (the folder lever "Resolution message to the legacy system: None today", step 4 §4), and resolution waits for sustained health (P1 option B) | Rules plus information | The customer can re-raise in the app ("same issue?") instead of calling. Fewer "still down" calls exist at all | A larger build, shared with P1. It does not by itself answer the CX user's question for the calls that still come |

### Recommendation: B, with A as the interim answer and D as the shared upstream fix

**The change:**

1. **Who decides.** The system, not the CX user, decides whether a "still down" report continues the earlier fault or
   starts a new one. The rule is the connection's latest service task, its resolution time and the recurrence window.
   It is not the legacy record's state, the channel or the exact subtype.
2. **One action, with states.** Kapture "customer says still not working" on any of the customer's records. The legacy
   record returns to OPEN in place (no second record). SRO creates the new linked task under a standard title. No
   "resolved" message, rating link or apology goes out as a side effect.
3. **Turnaround, stated plainly** (the CX user's question):
   - The earlier deadline is over, and its result stands as recorded.
   - The continued fault gets a new deadline for the CSP to act.
   - The time to fix the fault is measured from the customer's **first** report. Quality already does this for linked
     reopens (02-lifecycles.md, Measures and clocks), and the rule extends it to the wider window.
   - The customer is told one time: the customer-facing turnaround time restarts at the reopen. Whether it should is a
     question for a person, below.
4. **Owner.** The CSP on the connection, as today. If the connection has ended or a different CSP now serves it, the
   system routes to the **current** active connection's CSP, not the newest-in-any-state (fixing step 2 §3's "an ended
   connection still routes to its CSP" for this path). Implementation must confirm.
5. **Information.** The CSP sees "Reopened: the customer says it is still not working after your fix on <date>" with
   the history (CSP OS §10 wording; no blame). The CX user sees the outcome: linked or new, the CSP, and the deadline.
6. **Interim (A).** Until B ships, CX follows the rule card in Option A, and the cases where the record is OPEN go to
   one named owner. That count is itself the data for D.
7. **Upstream (D, shared with P1).** A CSP resolve updates the legacy record, so Kapture and the chat see the same end
   as SRO.

**Q4, what else moves:**
- The legacy system (a new reopen-in-place action) and Kapture (a button).
- SRO intake: connection-keyed lineage, a standard title, and routing to the current connection's CSP.
- TAS: a new restore task with history.
- Quality OS: a lineage-wide time to fix, announced in advance.
- Customer messaging: suppressing the resolved, apology and rating side effects on this path.
- `renewal-recharge-habit` (unchecked): a recharge must not close a reopened record as a side effect.

**Q7, cost and shifted burden:**
- A costs nothing to build, but carries ongoing CX judgement, so it must stay temporary.
- B is moderate: one legacy route, one Kapture button, and SRO rule changes. Kapture is third-party, so the button may
  be the slowest part.
- C is moderate, and is optional if B and D land.
- Shifted burden:
  - CSPs get reopens that count against the first fix's timeliness. This is fair under P4, since the fix is the CSP's
    to make, if announced.
  - CX loses a decision.
  - Customers get one consistent answer.
- Net: worth it. It removes a recurring judgement call from every "still down" contact, which Customer OS §7 forbids
  being left to improvisation.

**Q8, cases outside the normal path, and who handles them:**
- **The customer is wrong** (internet works, or the problem is in-home Wi-Fi or a device). The CSP visit and P1's
  health readings settle it (C4: attribution from evidence). Repeated false reports surface as lineage counts and are
  not penalised without evidence (P6).
- **Area outage.** Today nothing tells the CX user (Kapture has no outage flag). The case should go to `outage-flow`
  rather than to one CSP (unchecked; no folder).
- **Plan expired.** The chat gate filters this, and Kapture does not (step 1 §3). B must check plan state and send the
  customer to renewal, not to the CSP (Customer OS P3; implementation must confirm).
- **The connection has ended or the Netbox has been picked up.** The connection-ended path makes tasks UNRESOLVABLE
  (step 4). B must not raise a CSP task on an ended connection. CX handles it as an account question.
- **The earlier case is still live under escalation or orphaned** (P2's orphan). B finds the live task and returns it,
  rather than creating a new one (SRO already returns the earlier task when one is live for the same record, step 2
  §2). Implementation must extend that to the connection key.
- **Multiple open legacy records** from earlier workarounds. B attaches to the latest and closes the duplicates with a
  recorded reason (a CX one-off clean-up).
- **An IVR or helpline half-record exists** in the newer record service. Unknown whether SRO sees it (step 1 §7).
  Implementation must check that B doesn't double-create.
- **Abuse:** reopen routes with no identity (ISS-SERVICE-09). B's action must come only from authenticated CX users,
  and must not be exposed on the open legacy routes.

**Q5, issues touched and how it avoids leaning on them:**
- It keeps the lineage, so reopens are not counted as new faults (ISS-SERVICE-01's note).
- It doesn't use Kapture's closing time (ISS-SERVICE-03).
- It doesn't trust the open intake and legacy routes as the customer's act (ISS-SERVICE-02, -09).
- It avoids title-dependent routing by fixing the title (core §7.6).

### Known and assumed (Q9)

- **Known (folder):**
  - Kapture shows only the legacy record.
  - A CSP resolve leaves it OPEN.
  - Every reopen is a new service task, linked only within 48 hours.
  - A reopen has its own deadline, with resolution minutes counted from the first intake.
  - The owner is the CSP on the newest connection.
  - Unknown titles are REDIRECTED silently.
- **Assumed:**
  - That most "still down on a closed task" calls are cases where the CSP resolved and the fault didn't hold.
  - That the CX user's "closed" means the legacy record shows RESOLVED or CLOSED.
- **The one assumption that could overturn it:** **that the "closed" record the CX user sees is usually a legacy
  RESOLVED or CLOSED record.** If it is mostly the other case (legacy still OPEN after a CSP resolve, or closed by a
  recharge or auto-close unrelated to any fix), the problem is chiefly the three-record split. Then D (the CSP resolve
  reaching the legacy record) becomes the primary fix, and B a secondary convenience.
- **Data queries to test it:**
  1. For legacy `Ticket` records in the CSP queue over the last 90 days, join to service tasks by record. Get the
     distribution of (legacy state, Kapture `sub_status`, service-task state) at 24 and 72 hours after the service
     task's resolution. What share are legacy OPEN with the service task CLOSED?
  2. For legacy records moved RESOLVED or CLOSED → OPEN by a Kapture reopen, the time since the last resolution, and
     whether SRO linked the new task (`reopen_of_complaint_id` set). Split by under and over 48 hours.
  3. CX-created records (Kapture create) for customers who already had a legacy record OPEN, or one resolved in the
     last 7 days: count and outcome (duplicate tasks; REDIRECTED tasks from non-standard titles).
  4. Why records closed: legacy CLOSED by rating vs recharge vs the 2-hour auto-close vs bulk close, for records later
     followed by a "still down" contact.
  5. For reopened lineages, `system_verification_result` and `resolved_by_actor_type` on the prior task (was the "fix"
     a CSP word with FAIL, UNAVAILABLE or NOT_RUN?).
  6. Customer-facing turnaround time on Kapture reopens: does `tatEndDate_Time_Stamp` reset, and does a second TAT
     breach message fire? This answers part of the CX user's turnaround question.

**Questions for a person:**
- Should the customer-facing turnaround time restart on a reopen, or count from the first report (C1: which clock does
  the customer own)?
- What is the recurrence window, and who owns it?
- Until B ships, who is the named owner for "legacy OPEN but CSP resolved" cases?

**The implementation stage must confirm in code:**
- Which internal source the legacy 48-hour reopen window covers.
- Whether moving an OPEN record to the CSP queue again re-sends intake.
- Whether the newer record service sends intake for Kapture-created records.
- How SRO's "return the earlier live task" check can key on the connection.

### FACTS RELIED ON (P3)

1. Kapture shows the customer's address, pincode, Netbox and CSP. It shows nothing of the service task, the restore
   task, the named Technician or an escalation, and no outage flag. (01-actions.md, Wiom CX user panel note)
2. A CSP Resolve does not move the legacy record. The two disagree for good after a CSP resolve. (step 4 §1; 02-lifecycles.md,
   Legacy service record "Stays in step by")
3. Kapture reopen is offered on a RESOLVED or CLOSED record. It sets priority high, and SRO gets an intake notice as
   call centre. (01-actions.md, Wiom CX user "Kapture: reopen"; 02-lifecycles.md, Legacy service record "RESOLVED,
   CLOSED → OPEN")
4. The legacy 48-hour reopen window applies only to the chat source and one internal source. (02-lifecycles.md, Legacy
   service record; step 7 §3)
5. A reopen is a new service task. It is linked only within SRO's 48-hour window for the same connection, class and
   subtype, and the old task's state does not move. (02-lifecycles.md, Service task intro and "(new) → INTAKE"; step 7
   §3)
6. A reopen keeps its own deadline. Its resolution minutes count from the first task's intake. (02-lifecycles.md,
   Measures and clocks)
7. The customer-facing turnaround time (4 or 24 hours) is the legacy record's, checked once, and is not the service
   task's deadline. (02-lifecycles.md, Measures and clocks; step 1 §3)
8. SRO routes to the CSP on the customer's newest connection in any state. An ended connection still routes to its
   CSP. (step 2 §3)
9. An unknown title is REDIRECTED with no executor, and nobody is told. (step 2 §2; core §7.6)
10. De-duplication applies only to field intake. Call-centre intake (every legacy notice) is not checked. A live task
    for the same record returns the earlier task. (step 2 §3; 02-lifecycles.md, Service task "(new) → INTAKE")
11. Kapture resolve sends the customer a "resolved" message and rating link, and for service type an apology push.
    (01-actions.md, Wiom CX user "Kapture: resolve"; step 7 §2)
12. An OPEN legacy record blocks a new chat report, and the customer is shown the open record. (step 1 §2; step 7 §2)
13. A legacy record can be CLOSED by a recharge, the 2-hour call-centre auto-close or a bulk close. (02-lifecycles.md,
    Legacy service record "OPEN → CLOSED")
14. Each reopen adds a ledger row with the reopen flag, and the original row stays. (step 7 §3)
15. Hazards ISS-SERVICE-01, -02, -03, -09 as worded. (step 7 §6; step 4 §6; step 2 §6)

### Files read (P3)

- `../USING-WORKFLOW-CONTEXT.md`
- `00-core.md` (in full)
- `01-actions.md` (Wiom CX user, Customer, CSP owner)
- `02-lifecycles.md` (Service task, Legacy service record, Chat session, Restore task, Measures and clocks)
- `steps/07-reopen-and-after.md`, `steps/04-resolve-and-close.md` (upstream), `steps/01-problem-raised.md`,
  `steps/02-service-task-created.md`
- `SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md`
- `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`
- `01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`,
  `12-Wiom-CSP-OS-Principles-WIP.md`, `14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`
- `context/03-interdependence-context/README.md` (not built)

### Note across P1–P3 (for the reviewer)

The three problems share one upstream cause in this folder:
- a resolution accepted on the CSP's word (step 4);
- the end of a case not reaching the record the customer and Wiom CX see (core §7.1);
- an escalation path that removes rather than hands over (step 5).

Each answer above stands alone, as asked. A single programme fixing step 4's gate and its link to the legacy record
would carry part of every recommendation.
