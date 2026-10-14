# Round 2 answers: service-task-to-resolution

Solver run 2026-10-15. P1, P2 and P3 answer N1, N2 and N3 of `r2-problems.md`, in that order. Each problem is
treated on its own. Folder paths are relative to `context/04-workflow-context/service-task-to-resolution/` unless
named otherwise. "STR" means that folder. Sibling folders were read from the frozen copies at commit 9fe759d.

---

## P1. Ops: service tasks the customer delayed are costing CSPs this cycle's Bonus

### Checking the reporter's claims first

| Claim | What the folder shows | Source |
|---|---|---|
| "Fixing the record now" is something Ops can do | No route rewrites a resolution score row on request. A row is rewritten only by a later signal for the same task: a late swap commit, or a recompute event that no code sends. No interface (Kapture, Wiom Hub) shows or edits the service task. So today there is nothing Ops can "fix". | 02-lifecycles.md, Measures and clocks ("Resolution score row", "When the verdict reads the rows"); 00-core.md §7.7; 01-actions.md, Wiom CX team intro |
| The delay was "the customer not answering", and Ops can see it | On the main path nothing records a contact attempt. The IVR connection flag is off by `code default`, so both apps dial the customer's own number and nothing is bridged or logged. The customer check is never asked. TAS's unresolved close, which carries a "customer unreachable" reason, has no live sender. Whatever Ops sees is someone's account: a CSP's word, or a note in Kapture. Which it is is UNKNOWN. | steps/03 §3 ("Calls"); 02-lifecycles.md, Customer check result, Restore task (direct close as unresolved) |
| Turnaround time runs "between being assigned and resolved" | Roughly right. The deadline counts from classification, and assignment happens in the same request. But two metrics are in play. Resolution timeliness uses the turnaround flag against the subtype's deadline. Long-open uses Quality OS's own 48-hour wall clock from classification, and it counts a late resolution too. Which one failed decides what a fix would have to change. | 02-lifecycles.md, Measures and clocks |
| The tier band "dropped" and the Bonus "shrank" | The folder shows a cliff, not a slope. Any verdict other than compliant or in recovery sets the tier band to none, and Compensation OS pays no Bonus on none. One failing metric loses the whole cycle's Bonus. A partial shrink would have to come from Compensation OS rules outside this folder, which I have not checked. | 02-lifecycles.md, Measures and clocks ("Quality verdict"); steps/04 §3 |
| There is a moment when "this cycle's standing is finalised" | Quality OS takes a snapshot of every metric each day, from a run called from outside it. On the configured verdict days it takes the verdict from that day's snapshot. A row written or rewritten before that snapshot counts in that cycle. Nothing locks a row once a verdict has read it. The verdict days have no `code default`. | 02-lifecycles.md, Measures and clocks; core §8 (quality hand-off row) |

**So, the answer to the Ops user's direct question.** A change to a task's resolution score row counts in this cycle
only if it is written before the snapshot of the cycle's verdict day. After that the verdict already taken stands;
whether a later snapshot ever re-takes a past cycle's verdict is not in the folder. But no governed way to make that
change exists today, by hand or otherwise. Ops should not tell any CSP that a correction is coming. The Support
Resolution OS spec forbids rolling back a closed or unresolvable task, "reversing would corrupt Quality OS baseline"
(Support_Resolution_OS_v2 §12.4). The one correction it does govern, reclassification to the platform, says: same
window, take the task out of the CSP's set; window closed, credit the next window, forward-effective
(Support_Resolution_OS_v2 §4.3, the RECLASSIFIED_TO_PLATFORM row). Whether that forward-effective rule should apply to
this cycle's cases is a call for a person (see Questions).

### Q1. Where does this problem live?

- **Where it shows:** at the end of the cycle, in Quality OS's verdict and the tier band Compensation OS pays on
  (core §8, quality hand-off row; 02-lifecycles.md Measures and clocks).
- **Where it starts:** step 3, CSP works the task, when the CSP or Technician tries to reach the customer and can't.
  Nothing there records the failed contact (steps/03 §2 diagram, the "calls" opt block; §3 "Calls" and "Not live in
  the apps").
- **Where it gets scored:** step 4, when Resolve or a Kapture closure moves `Service task: ASSIGNED, ESCALATED →
  RESOLVED`. That computes the turnaround flag and sends the quality signal, and Quality OS writes the row
  (steps/04 §2 diagram, §3 "Turnaround flag", "Money").
- **Actors:** the CSP owner or Admin, and the Technician (01-actions.md, CSP owner: "call the customer"; Technician:
  "call the customer"). The Ops user is not an actor in this folder. No interface lets them touch the service task
  (01-actions.md, Wiom CX team intro: Wiom Hub has no service-task page).
- **Records:** the service task (Support Resolution OS), the restore task (TAS), and Quality OS's resolution score row
  (02-lifecycles.md, Service task; Measures and clocks).

### Q2. Why does it happen?

1. **No outcome for "customer could not be reached".** TAS has an unresolved close carrying a customer-unreachable
   reason. No live app sends it, and it is allowed only for the three direct-close subtypes (02-lifecycles.md,
   Restore task, `ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS → CANCELLED` direct close row). For a no-internet task,
   the only ways out are Resolve, a Kapture closure, a swap commit or a deactivation (02-lifecycles.md, Service task
   transitions).
2. **The clock never stops.** The deadline counts from classification. Long-open counts from classification on
   Quality OS's own clock, reads only the resolution time, and never removes a breach once a later resolution comes
   (02-lifecycles.md, Measures and clocks). The Support Resolution OS spec makes the resolution clock continuous by
   design (INV-SR-16).
3. **Under the code default, resolving late costs more than never resolving.** The TAT breach timer sits on the
   callback scheduler, off by `code default`. An open task therefore has no row and counts in neither time metric.
   A task the CSP finally resolves after the customer reappears gets a row with a late turnaround flag, and a
   long-open breach if it took more than 48 hours (steps/05 §3 "Money"; 02-lifecycles.md Measures and clocks;
   ISS-SERVICE-62 (High)). The CSP who keeps trying and closes the case is the one who pays.
4. **Information never reaches the CSP.** The CSP app shows no earnings or quality impact and sends no push on a TAT
   breach (01-actions.md, CSP owner "open the restore task" and "Pushes" rows; ISS-SERVICE-20 (High)). The CSP can't
   flag an unreachable customer while it is happening, and it can't see what the breach costs.
5. **The customer may not answer because of us.** The customer is never told who is coming or when (core §7.10). The
   contact card gives the CSP Admin's or owner's real number, and the CSP's call shows up as an unknown number on the
   main path (01-actions.md, Customer "report an internet problem", "call the executor"; ISS-SERVICE-10 (Critical)).
   This is `inferred` from what each side is told. It means some "customer not answering" may be our own
   information gap, not the customer's choice.
6. **When the verdict reads the rows is nobody's information.** Verdict days are configured with no `code default`,
   and nothing in the folder tells Ops or a CSP when the snapshot will be taken (02-lifecycles.md, Measures and
   clocks).

### Q4. What else moves if I change it?

- **Quality OS → Compensation OS:** the rows feed resolution timeliness and long-open, then the verdict, the tier
  band and the Bonus (core §8, quality hand-off row; steps/04 §5 "Depends on it"). By the OS spec, Enforcement OS
  acts only on patterns Quality OS finds (Support_Resolution_OS_v2 INV-SR-18). A change in what counts therefore
  also changes enforcement exposure. That effect is unchecked, because earnings and enforcement have no folders.
- **Service task end:** ending a task unresolvable moves `Assignment: OPEN → CLOSED_BY_ESCALATION` and `Restore
  task: … → CANCELLED`, and the CSP's drilldown shows a cancelled task as "Issue resolved" (02-lifecycles.md, Service
  task `→ UNRESOLVABLE` row; 01-actions.md CSP owner, ISS-SERVICE-18 (High)).
- **The customer's case:** the legacy service record doesn't move on any service task end (steps/04 §1). So an
  unresolvable end tells the customer nothing unless a message is added.
- **IVR service:** using masked calls as evidence means turning on the IVR connection flag for everyone. That changes
  every restore task's calls and the IVR PIN reaching the customer (steps/03 §4 levers; 02-lifecycles.md IVR PIN).
  Who allocates IVR PINs for restore tasks is UNKNOWN (steps/03 §7).
- **Other workflows:** shifting shares the service task lifecycle and already ends unresolvable (core §8, `shifting-flow`
  row). Any change to how Quality OS reads unresolvable ends also touches deactivation ends from netbox-recovery
  (core §8, netbox-recovery row). Cross-workflow effects beyond these hand-off rows are unchecked: the
  interdependence context is not built.

### Q10. Is this the right place to intervene?

No. The Ops user wants to step in at the verdict, but the fact that decides the case ("the customer did not
answer") exists only at step 3, and it is lost there. A correction at cycle end would add a standing manual review:
someone reconstructing, after the event, what nobody recorded at the time. That is the locator the systems-thinking
file names, "repeated manual effort … marks the exact place where the system is failing to correct itself"
(10-Wiom-Systems-Thinking, "The one that governs the rest"). The better move removes the need for the correction
step altogether: record the failed contact as evidence when it happens, and let the scoring rule read it. This
works on the rules lever (what counts) and the information lever (the CSP and customer see the contact state)
(10-Wiom-Systems-Thinking §4, Information flows, Rules). Upstream, telling the customer who is coming and from which
number cuts unreachability at its source (core §7.10; steps/01 §3).

### Q3. What can change, and what can't?

- **Hard limits** (00-Wiom-Company-Context §5): cash-flow fit is not touched. The platform test passes, since nothing
  here gives the CSP the customer or the collection.
- **Settled positions:** neutral rules over negotiated ones. No case-by-case exceptions, so a CSP's standing can't
  hang on whether Ops looked at its tasks (02-Wiom-Strategic-Tradeoffs §7). Automation over headcount rules out a
  per-case human review as the mechanism (§9, §5).
- **CSP principles, binding §11:** where a case needs someone's discretion at run time to come out fair, the rule is
  wrong (§11.4, "The one that governs the rest"). The Ops user's ask is exactly that kind of case. Risk follows
  control: a customer who doesn't answer is not something the CSP controls (§5 P4). Enforcement is impersonal (§5
  P6). The gate tests: Taking part and Standing currently fail for an honest CSP who is scored on a customer's
  absence (§2 tests 3–4).
- **Customer principles, binding §9:** attribution comes from evidence, and a person's judgement alone can't create
  it. Unknown defaults to the customer being blameless (11-Wiom-Customer-OS-Principles §3 C4). "Check what we owed
  first": before holding anything against the customer, establish that their silence wasn't a response to something
  we didn't deliver (§6). Adding a new kind of end, or changing what counts against a CSP, changes what the system
  treats as a kind of truth, so it goes to a person (§9.3).
- **Owning OS: Support Resolution OS** (System Terminology §2.1: service task, TAT breach). The spec already defines
  the outcome this needs. `UNRESOLVABLE` with reason `CUSTOMER_UNREACHABLE` after `P99` contact attempts
  (`max_contact_attempts`, 3) (§5, §7.6), carried in the resolution signal's `unresolvable_reason`, whose meaning
  Quality OS decides (§7.3, INV-SR-15). It also says no human triggers or suppresses escalation (INV-SR-06), the
  resolution clock never resets (INV-SR-16), closed tasks can't be rolled back (§12.4), and attribution changes need
  system-verifiable evidence (INV-SR-20).
- **Divergences to flag:** the code has no live sender for any unreachable end. Its unresolved close is limited to
  three direct-close subtypes. Quality OS counts every unresolvable end as a long-open breach (steps/04 §6
  ISS-SERVICE-66). The spec's reclassification correction route has no caller (02-lifecycles.md, Service task
  `RECLASSIFIED_TO_PLATFORM` rows).

### Q5. What's already broken or unknown nearby?

- **Design hazards to respect:**
  - ISS-SERVICE-66 (Critical). An unresolvable end counts as a long-open breach. The hazard names this exact case:
    don't add a customer-unreachable end "without keeping such ends out of long-open" (steps/04 §6; steps/05 §6).
  - ISS-SERVICE-02. Support Resolution OS routes accept any caller. A new end or a correction route can't trust its
    caller (steps/04 §6; steps/02 §6).
  - ISS-SERVICE-03 (Critical). A Kapture closure scores on a caller-supplied time. Ops must not "fix" times through
    Kapture closures, and the design must not extend that path (steps/04 §6).
  - ISS-SERVICE-01 (Critical) and ISS-SERVICE-07. Resolution is the CSP's word, and every close is labelled system
    verified. Don't weight scoring on a label or on the CSP's word (steps/04 §6).
  - ISS-SERVICE-08 (Critical). Any member of the CSP can act on a task. A "customer unreachable" claim must rest on
    system evidence, not on who pressed the button (steps/03 §6).
  - ISS-SERVICE-10 (Critical). The customer's raw number reaches both apps. Masked calls don't hide numbers today
    (steps/03 §6).
- **Lesser defects cited:** ISS-SERVICE-62 (High), open tasks don't count; ISS-SERVICE-20 (High), no push for a
  breach; ISS-SERVICE-14 (High), first response never reaches Support Resolution OS (01-actions.md).
- **Unknowns:**
  - The production verdict days.
  - Whether the callback scheduler is on in production (it decides whether open tasks count).
  - The per-subtype deadline windows (no `code default`).
  - The IVR connection flag in production.
  - Who allocates IVR PINs for restore tasks (steps/03 §7).
  - What Compensation OS does between tier bands (no folder).

### Q6. How would we know it worked?

(Metric identifiers from the analytics layer were not available to me. Each item names the query I would run.)

- **Before (sizing the problem):**
  - Of resolution score rows with `resolved_within_tat` false, or long-open breaches, in the last two cycles, the
    share where the service task's interval contains bridged-but-unanswered calls in the IVR service's call records.
    This is test-cohort CSPs only, the one place calls are logged today.
  - The number of CSPs whose quality verdict would flip from non-compliant or at risk to compliant if those rows
    were excluded.
- **After:**
  - The count of `CUSTOMER_UNREACHABLE` ends per CSP per week. The pattern should be flat, not spiking at cycle
    ends.
  - The reopen or new-task rate within 7 days after an unreachable end. A high rate means customers were reachable
    and the end is being gamed.
  - The time from intake to first logged contact attempt.
  - The number of CSPs losing the Bonus where the failing metric is timeliness or long-open, before and after.
  - Requests from Ops to correct scoring by hand, which should drop to zero.

### Recommendation and options

**Options:**

| # | Option | Where in the journey | Verdict |
|---|---|---|---|
| A | **Ops correction route** (the ask): a Wiom Hub action that rewrites a task's resolution score row before the verdict-day snapshot, on Ops's judgement | Cycle end (Quality OS) | Rejected. It is attribution by a person's judgement (C4), a discretionary exception (CSP §11.4), a rollback the OS forbids on closed tasks (§12.4), and a new any-caller route on money (ISS-SERVICE-02). It adds a standing manual step. |
| B | **Remove the correction step: an evidenced "customer unreachable" end at the moment it happens.** Contact attempts go through masked calls and are logged by the IVR service. After the OS's contact-attempt count, spread over working hours and made only after the customer was told who will call, the CSP or Technician can end the task `UNRESOLVABLE` / `CUSTOMER_UNREACHABLE`. Quality OS keeps those ends out of timeliness and long-open, and counts them as their own pattern signal. The customer is told, and one tap opens a new task. | Step 3 → step 4 | **Recommended** |
| C | **Stop the clock** while an evidenced contact attempt is unanswered, so the turnaround flag excludes customer-wait time | Steps 3–4 | Rejected for now. It breaks the OS's continuous-clock invariant (INV-SR-16), which exists to stop clock gaming. It is a change to a kind of truth (Customer §9.3), and it needs a pause and resume state the code doesn't have. Worth asking about only if B's data shows many customers are reachable later the same day. |
| D | **Prevent unreachability upstream:** tell the customer at intake and on naming who is coming, roughly when, and the masked number that will call | Steps 1–3 | Recommended as a companion, not on its own. It cuts the cause (Q2.5) but gives no fair outcome when the customer still can't be reached. |
| E | **Make the cut-off visible:** publish the verdict-day snapshot time to Ops and show the CSP which tasks are counting against it before then | Cycle end | Partly kept. Showing the CSP which tasks count is the information lever (CSP §5 P8). On its own it just moves the scramble earlier. |

**Recommended: B, with D.** As changes to rules, states, information, money and who does what:

- **Rules:** a service-issue task may end `UNRESOLVABLE` with reason `CUSTOMER_UNREACHABLE` only when:
  - the system holds the contact-attempt count of logged, masked call attempts (the OS's `P99`, a setting),
    spread over a governed span inside working hours;
  - and the customer was sent who-is-coming, with the number that will call, before the first attempt.

  The CSP's word alone never qualifies. Quality OS keeps these ends out of resolution timeliness and long-open. This
  is the same rule change ISS-SERVICE-66 needs for deactivation ends, so do both together. It counts them per CSP as
  a separate weekly pattern, so a CSP that "can't reach" everyone shows up.
- **States:** no new state. It uses the spec's existing `UNRESOLVABLE` and `CUSTOMER_UNREACHABLE`, so it extends a
  commitment rather than inventing one (Customer §4, "reach for the setting first"). What changes is that the reason
  becomes live for service-issue subtypes, and how Quality OS reads it.
- **Information:**
  - The customer gets three messages: who will come and from which number (D); "we tried to reach you N times";
    and a one-tap way to raise it again, which starts a fresh task with its own clock. Every message names the next
    step.
  - The CSP app shows the attempt count and when the unreachable end becomes available.
  - Once closed, the task reads "Customer not reachable", not "Issue resolved" (ISS-SERVICE-18).
- **Money:** none moves per task. The Bonus changes only through Quality OS's reading.
- **Who does what:**
  - The CSP or Technician calls through the app, which they already do. The system decides when the end is
    allowed.
  - The customer answers or re-raises.
  - Ops does nothing case by case.
- **This cycle:** no governed route exists. A person decides whether to apply the OS's forward-effective precedent
  to this cycle's cases where system call records exist. Until then, nobody tells a CSP anything.

**Total cost and shifted burden (Q7).** Build cost is moderate, on paper:

- Turn on and finish masked calling for restore tasks (the IVR PIN allocation caller is missing).
- Log call outcomes against the service task.
- Add one CSP-app and Technician-App action.
- Make the unreachable end live in Support Resolution OS.
- Change one Quality OS reading rule (shared with the ISS-SERVICE-66 fix).
- Add three customer messages.

Running cost is near zero, with no per-case human work, unlike option A, which needs Ops reviewing every disputed
task every cycle forever. The burden shifts onto the CSP, which must call through the app rather than directly: a
small change, and one that also hides numbers. The customer gets one more message, and has to re-raise if they were
away. The burden comes off Ops, and off honest CSPs who are now losing the Bonus. Exact estimates are for
implementation planning.

**Outside the normal case (Q8):**

- **Abuse: the CSP calls at odd hours, or calls once and claims unreachable.** The rule spaces attempts across working
  hours, and only system-logged calls count. A per-CSP weekly pattern of unreachable ends goes to Quality OS. Who
  handles it: the system, through Quality OS's pattern reading.
- **The customer says nobody called.** They re-raise with one tap, and that gives a new task. The pattern shows up
  in the reopen-after-unreachable rate. The customer holds this.
- **The masked-call path is down or not shown for that CSP.** No evidence means no unreachable end, and the task is
  scored as today. Customer blameless by default (C4).
- **The customer is reached on attempt N-1 and the fix comes late.** Scored normally: the clock never paused, by
  design.
- **An exiting CSP, or a card cancelled by the ladder.** No restore task means no attempts, so the end isn't
  available. These stay in the folder's known orphan cases (steps/05; ISS-SERVICE-64 (High)).
- **The task is Kapture-closed during the attempts.** The Kapture closure wins, as today.
- **Deactivation ends.** Same Quality OS reading fix (ISS-SERVICE-66).
- **The implementation stage settles in code:** identity on the new end (ISS-SERVICE-02); that cancelling the
  restore task leaves no "resolved" banner; and the race with the ladder's cancel.

**Issues touched and how it avoids leaning on them (Q5):**

- ISS-SERVICE-66 is fixed, not extended: unreachable and deactivation ends stay out of long-open.
- It doesn't rely on the CSP's word (ISS-SERVICE-01/07/08). The evidence is the IVR service's call record.
- It doesn't use Kapture's caller-supplied time (ISS-SERVICE-03).
- It needs identity on the new end (ISS-SERVICE-02).
- It doesn't assume masked calling hides numbers today (ISS-SERVICE-10). Turning it on is part of the work.

### Known and assumed (Q9)

**The assumption that could overturn it:** that a material share of the breaches Ops is seeing really are customers
who didn't answer, and that call records can show it. If most of the "customer not answering" turns out to be CSPs
not calling, or calling once, B helps few honest CSPs, and the real lever is D plus the first-response stamp
(ISS-SERVICE-14). If call records can't be produced for restore tasks (no IVR PIN allocation), B has no evidence base.

**Data queries to test it:**

1. For test-cohort CSPs, where IVR PINs are shown: for each service task in the last two cycles whose row has
   `resolved_within_tat` false or a long-open breach, count the masked calls in its interval and how many were
   unanswered. What share has three or more unanswered calls before resolution?
2. For the same tasks: the time from intake to first call attempt. Long gaps mean the CSP, not the customer.
3. From `daily_metric_snapshots` and the configured verdict days (`QU_CYCLE_BOUNDARY_DAYS`), which CSPs' verdicts
   failed on timeliness or long-open alone, and by how many rows. Would removing the evidenced-unreachable rows flip
   them?
4. Production settings: `CALLBACK_SCHEDULER_ENABLED`, the per-subtype deadline windows, the IVR connection flag, the
   verdict days.
5. The rate at which customers raise the problem again within 7 days of a long-delayed resolution. It is a proxy
   for whether "unreachable" customers were really away.

**Known:** everything in the FACTS list. **Assumed:**

- That the CSP can't reach these customers because of the customer, not because of the CSP. Nothing records this
  today.
- That Quality OS's reading of `unresolvable_reason` can be changed without amending the signal schema. The field
  already exists (Support_Resolution_OS_v2 §7.3), but I did not read Quality OS's spec.
- That the "shrunk" Bonus is the tier band going to none.

### Questions for a person

1. Should this cycle's affected cases get the OS's forward-effective treatment (credit next window), and only where
   system call records exist? Or should nothing change retroactively?
2. Confirm that Quality OS should keep `CUSTOMER_UNREACHABLE` and `CONNECTION_INACTIVE` ends out of the time metrics.
   This changes what counts against a CSP (Customer §9.3).
3. What are the verdict days, and who would own telling Ops and CSPs when the snapshot is taken?
4. What evidence does the Ops user currently look at when they "see" the customer didn't answer?

### What the implementation stage must confirm in code

- That Quality OS stores `unresolvable_reason` on the row, and that long-open can filter on it.
- That the IVR service can produce per-call outcomes for a restore task, and who should allocate restore-task IVR
  PINs.
- How TAS's unresolved close would be opened to service-issue subtypes, and its identity check (ISS-SERVICE-02, -08).
- The race between this end and the ladder's tier-0 cancel (steps/05 §3).
- Whether a past cycle's verdict is ever re-taken from a later snapshot.

### FACTS RELIED ON

1. The deadline is classification plus the subtype's window. Windows for the no-internet subtypes have no
   `code default` — 02-lifecycles.md, Measures and clocks.
2. Resolution timeliness counts resolved rows, plus open rows only once a breach signal stamped them. Passes at 80%
   with at least 10 due (code default) — 02-lifecycles.md, Measures and clocks.
3. Long-open: Quality OS's own 48-hour clock from classification, reading only resolution time; an unresolvable row
   counts as a breach; a later resolution never removes one (ISS-SERVICE-66) — 02-lifecycles.md, Measures and
   clocks; steps/04 §3, §6.
4. Any verdict other than compliant or in recovery sets the tier band to none, and Compensation OS pays no Bonus on
   none — 02-lifecycles.md, Measures and clocks.
5. A daily snapshot is taken from a run called from outside Quality OS. The verdict comes from the verdict-day
   snapshot. A row rewritten before then counts. Nothing locks a row. No route rewrites a row on request. Verdict
   days have no `code default` — 02-lifecycles.md, Measures and clocks; core §8.
6. Rows are rewritten only by a later signal for the same task (a late swap commit; a recompute event no code sends)
   — 02-lifecycles.md, Measures and clocks.
7. The TAT breach timer is on the callback scheduler, off by `code default`. Under it, open tasks have no row
   (ISS-SERVICE-62) — steps/05 §3, §4; 02-lifecycles.md.
8. TAS's unresolved close, with ten reasons including customer unreachable, applies only to three direct-close
   subtypes, and no live app sends it — 02-lifecycles.md, Restore task.
9. The IVR connection flag is off by `code default`. On the main path both apps dial the customer's own number and
   calls are not bridged — steps/03 §3 "Calls"; §4.
10. Who allocates IVR PINs for restore tasks is UNKNOWN — steps/03 §7.
11. The customer is never told who is coming or when. The contact card gives a real CSP number (ISS-SERVICE-10) —
    core §7.10; 01-actions.md Customer.
12. The CSP sees no earnings or quality impact and gets no push for a breach (ISS-SERVICE-20) — 01-actions.md CSP
    owner.
13. A Kapture closure resolves at the caller-supplied closing time (ISS-SERVICE-03) — 02-lifecycles.md, Service
    task; steps/04 §6.
14. An unresolvable end moves the assignment to CLOSED_BY_ESCALATION and cancels the restore task. The CSP app shows
    a cancelled task as "Issue resolved" (ISS-SERVICE-18) — 02-lifecycles.md; 01-actions.md.
15. No service task end moves the legacy service record — steps/04 §1.
16. Wiom Hub has no service-task page, and Kapture shows nothing of the service task — 01-actions.md, Wiom CX team.
17. Support Resolution OS routes accept any caller (ISS-SERVICE-02) — steps/04 §6, steps/05 §6.
18. OS spec: `CUSTOMER_UNREACHABLE` after `P99` attempts (3); the resolution clock is continuous (INV-SR-16); no
    rollback on CLOSED/UNRESOLVABLE (§12.4); the reclassification correction is forward-effective once the window
    closes (§4.3); Quality OS decides what the signal means (INV-SR-15) — Support_Resolution_OS_v2 §4.3, §5, §7.3,
    §7.6, §8, §12.4.

### Files read (P1)

- `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`
- STR `00-core.md` (in full); `01-actions.md` (in full: Customer, CSP owner, Admin, Technician, Wiom CX team,
  Platform executor); `02-lifecycles.md` (Service task, Assignment, Swap mirror, Restore task and its result fields,
  Legacy service record, Connection, Measures and clocks)
- STR steps: 04 (router), 05 (router), 07 (router), 03 (the upstream step, for where the contact happens)
- STR `SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md` (looked up within turnaround time, quality verdict, resolution
  score row)
- `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`; `Wiom-System-Terminology.md`
  §1–2 (ownership map); `Wiom-Operational-Terminology.md` (looked up Bonus, Technician, service task)
- `01-solution-context/10-Wiom-Systems-Thinking.md` (§1–4 selected points, §5–7), `11-…Customer-OS-Principles`
  (§2–9), `12-…CSP-OS-Principles` (§2–11), `15-Wiom-Evidence-Principles-WIP.md`, `13-CSP-Persona.md`
- `02-os-context/01-csp-os/Support_Resolution_OS_v2.md` (owning OS: service task, TAT breach)
- `03-interdependence-context/README.md` (not built)

---

## P2. Technician: the same dead connection, three visits in a month, and nobody connects them

### Checking the reporter's claims first

| Claim | What the folder shows | Source |
|---|---|---|
| "Sent to the same house three times" for "the same" problem | Each visit is a separate service task, with its own restore task, deadline and score. A new task is linked to an earlier one only when it arrives within Support Resolution OS's reopen window: 48 hours (`code default`) from the earlier task's resolution, for the same connection, class and subtype. Three visits in a month will mostly fall outside it and stay unlinked. | 02-lifecycles.md, Service task `(new) → INTAKE`; Measures and clocks (reopen window) |
| How the repeat reached the CSP | After a CSP's Resolve the legacy service record stays OPEN. A new chat report then shows the customer the open record and creates nothing. So a repeat most likely came through the helpline or the Wiom CX team in Kapture, or through a Kapture closure followed by a reopen. Which path these three took is not knowable from the folder. | steps/07 §2 business branches ("CSP resolved, legacy record still OPEN"); steps/01 §1; 01-actions.md Wiom CX team |
| "I do the fix I was told to do" | The Technician is told only the issue, the address, the contact and connection details. No diagnosis is recorded: TAS's diagnose has no live caller. Resolve is accepted whatever the connection check says, and the check runs only for the two no-internet subtypes. Nothing tells the Technician whether the fix held. | 01-actions.md Technician; steps/03 §3 "Not live in the apps"; steps/04 §3 "Resolution gate" |
| "Does the CSP think I did a bad job the first two times?" | Nothing tells the CSP these are repeats either. The restore drilldown has a block for the connection's earlier problems, but it stays empty because the CSP gateway sends no entries for it. The CSP's only past view is the older-work archive, cards for 30 days, ungrouped. Quality OS scores each task on its own turnaround flag and ignores the reopen flag and lineage, so a recurrence scores as a new fault, not as a bad fix. | 02-lifecycles.md, Restore task intro; 01-actions.md CSP owner "see older work"; Measures and clocks (Deadline) |
| "Does anyone above him know these are the same house?" | On the Wiom side nothing shows it. Support Resolution OS keeps a lineage, only within the 48-hour window, and no interface shows it. Kapture and Wiom Hub show nothing of the service task. The customer backend's per-plan-cycle count of service-type records is the only repeat count in the code, and it is used only to pick apology buckets. The Wiom CX team can see the customer's past records in Kapture, but not the visits. | 02-lifecycles.md, Service task intro; steps/07 §5 Precedents; 01-actions.md Wiom CX team intro |

### Q1. Where does this problem live?

- **Where it shows:** step 3, CSP works the task. It shows when the Technician opens a restore task named to them
  (`Technician App: open the restore task`) and sees nothing of the connection's past (01-actions.md, Technician;
  steps/03 §2 diagram).
- **Where it starts:** in two places.
  - Step 4, resolve and close. A Resolve completes the task whether or not the fix held (`Service task: ASSIGNED →
    RESOLVED` on the CSP's word, steps/04 §2 diagram, §3), so a fix that didn't hold leaves the system as "resolved".
  - Step 2, service task created. The returning fault becomes an unrelated new task unless it lands inside the
    48-hour reopen window (steps/02 §2 action 4).
- **Actors:**
  - The Technician (Technician App drilldown and Resolve).
  - The CSP owner or Admin, who names the Technician and sees the archive.
  - The Wiom CX team, through whom the repeats likely arrive.
  - The customer, who sees the same person come back.
- **Records:**
  - The service task and its reopen lineage (Support Resolution OS).
  - The restore task and its empty earlier-problems block (TAS).
  - The legacy service record (legacy tickets service).

### Q2. Why does it happen?

1. **A repeat is not a recognised thing.** Lineage exists only inside the 48-hour reopen window. Outside it, every
   return is a fresh task, and Support Resolution OS's de-duplication covers field intake only, which no legacy notice
   is (02-lifecycles.md Service task; steps/02 §3 "De-duplication").
2. **Nobody is shown the history.** The drilldowns' earlier-problems block stays empty (the CSP gateway sends none).
   The Technician App has no archive. The CSP's archive is a 30-day list of cards, not a view by connection
   (02-lifecycles.md Restore task intro; 01-actions.md Technician intro, CSP owner "see older work").
3. **"Done" doesn't mean fixed.**
   - Resolve doesn't wait on the connection check.
   - Every close is labelled "system verified".
   - The customer is never asked.

   So a fix that fails a day later is invisible until the customer raises it again (steps/04 §3; core §7.2;
   ISS-SERVICE-01 (Critical), ISS-SERVICE-07).
4. **No different response on a repeat.** Every return gets the same restore task with the same subtype. The two
   things that could change the outcome are both out of reach on the main path:
   - The app Netbox swap sits behind a flag that is off by `code default`.
   - Wiom Hub's swap resolves nothing and isn't tied to the task.

   Nothing asks for a diagnosis (core §7.8; steps/03 §3).
5. **Scoring hides it.** Quality OS scores each task on its own flag and ignores lineage. A recurring fault shows up
   as several quick, on-time resolutions rather than as one fault never fixed (02-lifecycles.md Measures and clocks;
   steps/07 §3 "Quality"). Nobody above the CSP gets a signal, because the metric reads healthy.
6. **The cause may sit outside the CSP's and the Technician's reach.** A connection PAUSED after a missed ISP renewal
   reads to the customer as supply down. Intake routes it as a restore task to the same CSP that holds the open ISP
   renewal task, and nothing links the two (core §8, recharge-to-isp-renewal shared row; steps/02 §3 "Customer
   access"). The recharge-to-isp-renewal core says a paused connection has no known effect on service
   (recharge-to-isp-renewal 00-core §7.7, §9). So whether this explains repeats is an assumption to test, not a fact.
7. **What the customer sees makes the Technician look like the cause.** The customer is never told who is coming,
   that the problem was recognised as a repeat, or what will be done differently (core §7.10). The Technician App's
   celebration screen and its ₹20 promise reward each Resolve as a new success (01-actions.md Technician Resolve;
   ISS-SERVICE-48 (High)).

### Q4. What else moves if I change it?

- **Service task lineage (Support Resolution OS):** a reopen's resolution minutes already count from the first task's
  intake, though Quality OS ignores them (02-lifecycles.md Measures and clocks). Stretching the reopen window itself
  to a month would turn a recurrence three weeks later into one task that is weeks late. That is a different scoring
  outcome, and the reason to add a separate repeat marker rather than widen the reopen window.
- **Restore task view (TAS, CSP gateway):** both drilldowns read the restore task's detail through the CSP gateway,
  whose restore reads trust a path CSP id or no token (steps/03 §6, ISS-SERVICE-08 (Critical)). A new history read
  inherits that unless it is fixed.
- **Quality OS:** if a repeat is scored by lineage, resolution timeliness and long-open change for CSPs with recurring
  faults. That feeds the verdict, the tier band and the Bonus (core §8, quality hand-off row).
- **Customer messages:** the legacy tickets service and the message orchestrator would carry any "this is a repeat"
  message. Its gate messages are message-orchestrator data (steps/01 §4).
- **Customer compensation:** the customer backend's per-plan-cycle record count picks the "repeat" apology buckets
  (steps/07 §3). Don't couple a new repeat marker to it.
- **Other workflows:**
  - recharge-to-isp-renewal: a PAUSED connection beside an open ISP renewal task.
  - netbox-recovery: a committed app swap hands back the old Netbox. A Wiom Hub swap leaves custody on the removed
    Netbox (core §8; ISS-SERVICE-65 (Critical)).
  - `outage-flow`: no gate reads an outage, so each customer in an area outage raises a record (core §8).

  Effects beyond these hand-off rows are unchecked.

### Q10. Is this the right place to intervene?

Partly. The Technician's pain shows at the drilldown, and showing history there is cheap and right: it is the
information lever ("someone acting against their interest because they can't see the consequence",
10-Wiom-Systems-Thinking §4 Information flows). But history alone only lets everyone watch the house fail a fourth
time. The fault starts at step 4, where "done" is accepted without anything showing the fix held. It continues at
step 2, where the return isn't recognised. Each return is a manual loop, a person walking back in, and that marks a
missing balancing loop (10-Wiom-Systems-Thinking §4 Balancing loops; "The one that governs the rest"). The repeat
should change what the system does next, not only what people see. The strongest step would be to remove the repeat
visit itself by not closing a no-internet task until the connection is seen to be healthy. That depends on a check
whose content is unknown (steps/04 §7), so it is the next step, not this one.

### Q3. What can change, and what can't?

- **Hard limits** (00-Wiom-Company-Context §5): cash-flow fit is not touched. The platform test passes, since the
  CSP's history view is of its own connections and gives it no customer relationship.
- **Settled positions:** automation over headcount (02-Wiom-Strategic-Tradeoffs §9). The fix must not be a person
  spotting repeats. Neutral rules (§7): the same repeat rule for every CSP.
- **CSP principles (binding §11):**
  - "They see their own work": enough to correct themselves and trust the system is fair, with no customer names,
    no payment data and no comparison with others (12 §5 P8). History has to be this CSP's own work on this
    connection.
  - Risk follows control (P4). A repeat caused by the Netbox, which Wiom owns, or by something outside the CSP must
    not land on the CSP as a scoring penalty without evidence.
  - Never left looking small in front of a customer (S1). This is the Technician's exact fear.
  - Less to keep track of (E3). The CSP shouldn't have to remember houses.
- **Customer principles (binding §9):**
  - The settled position "the ticket is closed, so it is fixed. No." Closure by any operational actor is not
    evidence of restoration (11 §7).
  - "Memory belongs to the person" (P10).
  - Customers see what is happening and what will be done (C4 framing in §3, §7).
- **Owning OS: Support Resolution OS** (System Terminology §2.1: service task).
  - Its reopen rule says a repeat within the window "counts as failed/unstable resolution not a new complaint",
    with `is_reopen` and `reopen_count` on the signal, "consumed by Quality OS as a repeat-failure signal"
    (Support_Resolution_OS_v2 §4.3 Reopening rule; §7.3; INV-SR-21).
  - Separate records preserve complaint intensity (INV-SR-10).
  - The CSP sees task type, timer and escalation state, not customer contact details or internal taxonomy (§3 P8).
- **Divergences to flag:**
  - Quality OS in code ignores the reopen flag and lineage (02-lifecycles.md Measures and clocks), against INV-SR-21
    and §7.3's note.
  - The spec's customer verification step (PENDING_VERIFICATION) has no caller (02-lifecycles.md Service task).

### Q5. What's already broken or unknown nearby?

- **Hazards:**
  - ISS-SERVICE-01 (Critical). Resolve on the CSP's word. Don't treat a Resolve as a fix, and don't reward on
    RESOLVED (steps/04 §6; steps/03 §6). Also: "a false resolution comes back as a reopen with a new deadline … must
    not count reopens as new faults without the lineage" (steps/07 §6).
  - ISS-SERVICE-07. The "system verified" label is meaningless. Don't weight history or repeats by verification
    method (steps/04 §6).
  - ISS-SERVICE-08 (Critical). TAS checks the CSP, not the named Technician, and the gateway's restore reads trust a
    path CSP id or no token. Don't rely on naming to limit who sees history (steps/03 §6).
  - ISS-SERVICE-10 (Critical). The raw customer number reaches both apps. The history view must carry no customer
    contact data (steps/03 §6).
  - ISS-SERVICE-09 (Critical). Reopens can be made for any account. Don't treat a reopen as the customer's act
    (steps/07 §6). So a repeat count built from reopens alone could be inflated by a bad caller.
- **Lesser defects:**
  - ISS-SERVICE-18 (High): a cancelled task shows as resolved, so history must not inherit that label.
  - ISS-SERVICE-65 (Critical): Wiom Hub swaps are invisible to the task and custody.
  - ISS-SERVICE-57 (Medium): the Technician App misses the CSP's notices.
- **Unknowns:**
  - What the Connection Validation Service checks (steps/04 §7).
  - Whether the newer record service carries Kapture closures (core §9).
  - Which Wiom team uses Wiom Hub's network diagnostics (core §9).
  - Whether a PAUSED connection affects service (recharge-to-isp-renewal 00-core §9).

### Q6. How would we know it worked?

(Queries; metric identifiers were not available to me.)

- **Sizing:**
  - Over 90 days, the share of connections with two or more, and three or more, service-issue service tasks within
    any 30-day span.
  - Of those repeats, the share linked by lineage today (inside 48 hours).
  - The system check result on each earlier task (PASS / FAIL / UNAVAILABLE / NOT_RUN).
  - The share where the earlier task was resolved straight from PENDING_ACCEPTANCE (no acceptance first).
  - The share whose earlier task was a Kapture closure.
- **After:**
  - The repeat-of-repeat rate: connections reaching a third task within 30 days after the second was flagged.
  - The time between repeats.
  - The share of flagged repeats that end with a diagnosis recorded, or with a Netbox swap.
  - Customer ratings on repeat tasks.
  - Fewer CSP-side take-backs on repeat tasks (a proxy for the CSP distrusting the Technician).

### Recommendation and options

**Options:**

| # | Option | Where in the journey | Verdict |
|---|---|---|---|
| A | **Show the history.** Fill the restore drilldown's existing earlier-problems block in both apps with this CSP's own past service tasks on this connection: date, subtype, who acted (role, not name), what ended it (Resolve, Kapture closure, swap, taken away), and the check result where one ran. | Step 3 (view) | Kept, as part of the recommendation. On its own it shows the problem without changing the fourth visit. |
| B | **Recognise a repeat and change the response.** Support Resolution OS counts resolved service-issue tasks on the same connection within a repeat window (a setting, longer than the reopen window, which stays 48 hours). A new task that crosses the repeat threshold is marked a repeat: the card and drilldown say so. The repeat asks the visitor to record a diagnosis before Resolve (TAS's diagnose exists but isn't live). It offers the Netbox swap where the swap is on. Where the connection is PAUSED with an open ISP renewal task, it shows that alongside. The customer is told it was recognised as a repeat and what is different this time. | Steps 2 and 3 | **Recommended (with A)** |
| C | **Remove the repeat visit: don't close a no-internet task until the connection is seen healthy.** Resolve moves the task to waiting, not done. It closes only when the connection check or Netbox telemetry shows the connection holding for a set span. A return inside that span is the same task, not a new visit. This merges "re-raise → new task → new visit" into the open task. | Step 4 | Next step, not now. It is the strongest lever, but it rests on a check whose content is UNKNOWN (steps/04 §7) and on verification machinery that has no live caller. Built on today's check, it would gate on a signal nobody has validated. |
| D | **Check remotely before sending anyone back.** On a repeat, the system first reads the Netbox's ping, recent data use and the ISP renewal state. Where the cause isn't on site, it routes to whoever holds that cause instead of dispatching. | Between steps 2 and 3 | Folded into B as information shown to the CSP. As routing it would need an owner for remote diagnosis, and which team uses Wiom Hub's diagnostics is UNKNOWN (core §9). |
| E | **Score repeats by lineage** (the OS's INV-SR-21): a repeat counts as a failed earlier resolution, not a new on-time one | Quality OS | Question for a person. It follows the spec but changes what counts against a CSP. Without a diagnosis that separates CSP-side from Wiom-side causes, it would break "risk follows control". Revisit once B has produced diagnoses. |

**Recommended: A + B.** As changes to rules, states, information, money and who does what:

- **Rules:**
  - A repeat is a counted reading: the number of resolved service-issue tasks on this connection, by any CSP
    executor of this CSP, within the repeat window. Window and threshold are settings.
  - It is a reading, not a new state and not a change to the reopen lineage. The reopen window and its scoring stay
    as they are.
  - On a repeat task, Resolve needs a recorded diagnosis: one of TAS's existing Netbox fault codes, plus a
    wiring/CSP-side option it lacks today. The swap is offered where enabled.
- **States:** none added. The existing diagnose action in TAS becomes live for repeat tasks (steps/03 §3).
- **Information:**
  - **Technician:** the drilldown shows the earlier visits on this connection: dates, what ended each, and the
    diagnosis if recorded. That is something to show the family.
  - **CSP owner:** the card says "repeat: Nth visit in N days", so the CSP sees a pattern of the house, not a
    Technician's failure.
  - **Customer:** a message on a repeat saying it is the same problem coming back, recognised as such, and that
    this visit includes a deeper check.
  - **Wiom:** the repeat count goes into the service task's record and resolution signal (the spec's `is_reopen` and
    `reopen_count` already exist; the repeat count is a separate field to agree), so Quality OS and any later
    pattern reading can see it. No human watcher is required.
- **Money:** none in this round. Scoring stays as today until option E is decided.
- **Who does what:**
  - The system recognises repeats.
  - The visitor records the diagnosis.
  - The CSP owner decides who goes, now with the history in view.
  - No Wiom person has to spot repeats.

**Total cost and shifted burden (Q7):**

- **Build:**
  - A history read in the CSP gateway, filling an existing app block, after fixing that read's identity check.
  - A repeat count in Support Resolution OS.
  - A repeat label on the card.
  - Making diagnose live for repeat tasks (both apps), plus one customer message.
- **Running cost:** none per case.
- **Burden:**
  - On the visitor, one extra choice on repeat tasks only.
  - On the CSP, nothing new, and less to remember.
  - Off the Technician, the blame, and off the customer, the confusion about why the same person keeps coming.
- **The benefit** is mostly in the fourth and later visits avoided once diagnoses point at the real cause. Its size
  depends on the repeat rate, which is a data question (Q6).

**Outside the normal case (Q8):**

- **The connection changed CSP between visits.** History shows only this CSP's own work (CSP P8). The repeat count
  still counts the connection's tasks, but shows no other CSP's detail. CSP reassignment has no sender today anyway
  (steps/05 §2).
- **A task the ladder cancelled, or a Kapture closure with no visit.** History must label it "taken away" or
  "closed by Wiom", never "resolved" (ISS-SERVICE-18, ISS-SERVICE-50).
- **Repeats inside an area outage.** Many connections fail at once. Nothing reads outages today (core §8
  `outage-flow`), so these will count as repeats. Who holds it: unsolved; the outage workflow has no folder. Flag the
  case where many nearby connections are repeats at once.
- **A Wiom Hub swap between visits.** Not visible to the task (ISS-SERVICE-65). History would show nothing; the
  implementation stage decides whether to read the inventory system's swap audit.
- **A repeat caused by a PAUSED connection.** It is shown to the CSP beside the open ISP renewal task. The
  cross-workflow fix belongs to recharge-to-isp-renewal and is unchecked here.
- **Gaming: a visitor records a "Netbox fault" every time to shift blame.** The diagnosis is shown in history to the
  CSP owner. A Netbox fault without a swap is visible as a pattern.
- **A bad caller inflating reopens (ISS-SERVICE-09).** The repeat count uses resolved service tasks, not legacy
  reopens.
- **Partial: the diagnose call fails.** Resolve stays allowed, with the failure logged. A repeat must not trap a
  fixed connection open.
- **The customer moved, giving a new connection.** History is keyed to the connection, so it doesn't carry. Whether
  the person's history should follow (Customer P10) is a question below.

**Issues touched and how it avoids leaning on them (Q5):**

- It doesn't treat Resolve as proof (ISS-SERVICE-01). History shows what ended each task and the check result, and
  doesn't claim a fix.
- It doesn't use the "system verified" label (ISS-SERVICE-07).
- It requires the history read to check the token's CSP and to carry no contact data (ISS-SERVICE-08, -10).
- It doesn't build on reopens (ISS-SERVICE-09).
- It doesn't change scoring, so it neither rewards nor penalises on RESOLVED (ISS-SERVICE-01's "must not pay, reward
  or score on RESOLVED without a real gate").

### Known and assumed (Q9)

**The assumption that could overturn it:** that these repeats are mostly the same fault on one connection that a
better diagnosis would fix. If most repeats are area outages, or connections paused for missed ISP renewals, the
lever isn't the visitor's view or diagnosis. It is outage recognition at intake, or the link to the ISP renewal task,
both outside this folder. A history view would then document repeats nobody on site can prevent.

**Data queries to test it:**

1. For connections with three or more service-issue tasks in 30 days: how many other connections in the same zone
   had a task within ±6 hours of each? A high share means outages.
2. For the same tasks: the connection's state at intake (PAUSED or not), and whether an ISP renewal task was open for
   it then.
3. The Netbox ping history and daily data use (the router outage detection ping; the data-usage aggregator) between
   each Resolve and the next intake. Did the connection come back at all after the "fix"?
4. The share of earlier tasks resolved straight from PENDING_ACCEPTANCE, or within minutes of naming: resolutions
   too fast to include a visit.
5. The share of repeat connections later swapped, either in the app or in Wiom Hub (the inventory system's swap
   audit).

**Known:** the FACTS list. **Assumed:**

- That a Technician wants the history and would use it. There is no Technician persona; the CSP persona excludes
  Technicians (13-CSP-Persona "Not for").
- That TAS's diagnose codes plus one CSP-side option are enough to separate causes.
- That the repeat window and threshold can be chosen from data.

### Questions for a person

1. Should a repeat be scored as a failed earlier resolution (the spec's INV-SR-21), once diagnoses can separate
   CSP-side from Wiom-side causes?
2. Should a customer's service history follow the person across connections (Customer P10), or stay with the
   connection?
3. Which Wiom team owns remote diagnosis before a repeat dispatch?
4. Is showing a Technician their colleagues' past visits on the same connection acceptable? Roles only, no names, is
   proposed.

### What the implementation stage must confirm in code

- Why the CSP gateway sends no earlier-problems entries, and what the block expects.
- That the gateway's restore reads can be made to check the token's CSP (ISS-SERVICE-08).
- That Support Resolution OS can query resolved tasks by connection cheaply.
- What TAS's diagnose stores, and whether it can be made reachable from ASSIGNED_TECHNICIAN (today it is allowed only
  from IN_PROGRESS, which no live app reaches).
- How the customer message is wired through the legacy tickets service.

### FACTS RELIED ON

1. Lineage: a new intake is a reopen, linked, only when a task for the same connection, class and subtype was resolved
   inside the reopen window (48 hours, `code default`) — 02-lifecycles.md Service task `(new) → INTAKE`; Measures and
   clocks.
2. De-duplication covers field intake only; legacy notices are call-centre intake — steps/02 §3.
3. A reopen keeps its own deadline, and its minutes count from the first intake. Quality OS scores each task on its
   own flag and ignores reopen flag, lineage and minutes, so a recurrence scores as a new fault — 02-lifecycles.md
   Measures and clocks; steps/07 §3.
4. The drilldowns' earlier-problems block stays empty because the CSP gateway sends no entries — 02-lifecycles.md
   Restore task intro.
5. The Technician App lists only tasks named to the member, live or recently closed, with no archive — 01-actions.md
   Technician intro.
6. The CSP's older-work archive: cards past 7 days, closed restore tasks kept 30 days (`code default`); the CSP's
   only list of its own past restore work — 01-actions.md CSP owner; terminology "older-work window".
7. Resolve resolves whatever the connection check says; the check runs only for two no-internet subtypes; Resolve is
   allowed from PENDING_ACCEPTANCE; every close is labelled system verified — steps/04 §3; core §7.2.
8. Diagnose exists in TAS (four Netbox fault codes, from IN_PROGRESS only) but no live app sends it, and it moves
   nothing in Support Resolution OS — steps/03 §3.
9. After a CSP's Resolve the legacy record stays OPEN; a new chat report shows the open record and creates nothing —
   steps/07 §2; steps/01 §2.
10. The app Netbox swap is behind a flag off by `code default`; a Wiom Hub swap resolves nothing and leaves custody
    on the removed Netbox (ISS-SERVICE-65) — core §7.8; 01-actions.md Wiom CX team.
11. Kapture and Wiom Hub show nothing of the service task; Support Resolution OS's escalation and verification logs
    have no interface — 02-lifecycles.md Service task intro; 01-actions.md Wiom CX team.
12. The customer backend's per-plan-cycle count of service-type records is the only repeat count in the code, used
    for apology buckets — steps/07 §3, §5.
13. A PAUSED connection after a missed ISP renewal is routed as a restore task to the same CSP, with nothing linking
    it to the open ISP renewal task — core §8; steps/02 §3; recharge-to-isp-renewal 00-core §8. A paused connection
    has no known effect on service — recharge-to-isp-renewal 00-core §7.7, §9.
14. No gate reads an outage; each customer in an area outage raises a record — core §8 `outage-flow`.
15. The gateway's restore reads trust a path CSP id or no token; TAS checks the CSP, not the named member
    (ISS-SERVICE-08) — steps/03 §6.
16. The Technician App's celebration screen promises ₹20 per task, which nothing pays (ISS-SERVICE-48) — 01-actions.md
    Technician.
17. The customer is never told who is coming or that the CSP resolved — core §7.10.
18. OS spec: a reopen within the window counts as a failed or unstable resolution, with `is_reopen` and `reopen_count`
    consumed by Quality OS as a repeat-failure signal (§4.3, §7.3, INV-SR-21); records stay separate to preserve
    intensity (INV-SR-10); the CSP sees task type, timer and escalation state only (§3 P8) — Support_Resolution_OS_v2.

### Files read (P2)

- In addition to P1's list (same guide, core, actions, lifecycles, global files and Support Resolution OS spec):
  - STR steps 03 and 04 (router, for "what can a Technician see of their own past work"), 07 (router, for "a fresh
    task instead of the old one"), 01 (router for that row; also the gap of how a repeat reaches the CSP when the
    legacy record stays open), and 02 (for the gap of how a new intake is linked or not).
  - Sibling `recharge-to-isp-renewal/00-core.md` (frozen copy), for the PAUSED-connection hand-off in core §8.
  - STR terminology (looked up older-work window, reopen lineage).
- Not read: step 06 (netbox swap). Core §7.8 and 01-actions.md were enough for the swap entry the design offers.

---

## P3. Customer: six days without internet, now fixed. Do those days count against what I paid?

### Checking the reporter's claims first

| Claim | What the folder shows | Source |
|---|---|---|
| "Down for six days before someone finally came" | The folder gives several ways a case reaches nobody for days. Which applied here is unknown. **(a)** With the code-default ladder, a task still unresolved at the first-response window (4 hours) escalates; auto-reassignment cancels the CSP's restore task and names nobody, and the CSP's drilldown then says "Issue resolved". **(b)** An exiting CSP gets no restore task. **(c)** A record whose title isn't in the title map gets no service task. **(d)** A Wiom CX team record can be diverted to the duplicate queue. In each, only a Kapture closure, a deactivation or a new record moves the case. | core §1 "Failing looks like", §4 journey, §7.4; steps/05 §1–3; steps/02 §1; 02-lifecycles.md Legacy service record "Duplicate check" |
| "The problem is marked resolved now" | That depends on who closed it. A CSP's Resolve never reaches the legacy service record: the customer isn't told, and the record stays OPEN. A Wiom CX team closure in Kapture resolves the legacy record and sends a "resolved" message with a rating link. For a service-type record, the customer backend also sends an apology quoting extra internet hours from its resolution buckets. If the customer saw "resolved", the Kapture path is the likely one. They may also have been promised hours already. | steps/04 §1, §2; steps/07 §2 action 1; 01-actions.md Customer "Messages: read updates" |
| "Do those six days still count against what I bought?" | Yes. Nothing in the code read pauses or extends the customer entitlement for a fault on one connection. The apology's entitlement-extension call is commented out. The older extension path has no caller. So no path applies the hours the apology quotes, for any bucket. The only route that gives days back is staff's bulk outage-compensation plan: extra internet days for a list of customers, tied to no legacy record or service task. | steps/07 §3 "Compensation", §5 Precedents; core §2, §7.7; ISS-SERVICE-23 (High) |
| "Do I ask, wait, or accept?" | Nothing tells the customer which. The customer app has no claim action and no list of past records. The only Wiom-side routes are manual, taken by staff on their own initiative: the bulk outage-compensation plan, and a plan refund the Wiom CX team can raise and approve. Both are outside this folder. | 01-actions.md Customer intro and rows; recharge-to-isp-renewal 00-core §2 (Wiom CX team), steps/02 business branches |
| "Nobody is still looking at what happened before it was fixed" | Right. The service task closes once the quality signal is delivered. Nothing after it reads the fault's length on the customer's side, except the customer backend's bucket lookup, which only sends a message. No record holds a debt to the customer. | 02-lifecycles.md Service task `RESOLVED → CLOSED`; steps/07 §1 exits ("Nothing happens"), §3 |

Wording note: a fault on one connection is a service task, not an "outage". Operational Terminology keeps "outage"
for many connections at once. The defined term "bulk outage-compensation plan" is the one exception, used here as
named.

### Q1. Where does this problem live?

- **Where it shows:** step 7, reopen, rating and after close. That is the only place anything is computed for the
  customer after a fault, and it computes a message, not days (steps/07 §2 diagram: `LG->>CB: record resolved`, `CB->>CU:
  apology push`; §3 "Compensation").
- **Where it starts:** in three places.
  - The six days came from steps 2, 3 and 5: the case reaching nobody (steps/05 §2 diagram, the auto-reassignment
    branch; steps/02 §1).
  - The missing restoration is a rule in the customer backend: compensation follows the legacy record, and the
    extension is removed (steps/07 §3, §4 levers "Entitlement-extension call").
  - The customer's uncertainty is an information gap: they are not told whether the CSP resolved, and not told what
    they are owed (core §7.10).
- **Actors:**
  - The customer: chat, messages, rating.
  - The Wiom CX team: Kapture closure and reopen.
  - Staff with the outage-compensation route (team UNKNOWN; recharge-to-isp-renewal 00-core §2, "Other Wiom staff").
- **Records:**
  - The legacy service record, which triggers the apology.
  - The service task, which holds intake and resolution times and lineage.
  - The customer's plan rows and plan end (customer backend, recharge-to-isp-renewal 02-lifecycles.md "Plan rows").

### Q2. Why does it happen?

1. **Compensation is wired to the wrong record and switched off.** The apology fires only when a service-type legacy
   record resolves. A CSP's Resolve never resolves it (ISS-SERVICE-16 (High)), so many fixed faults trigger nothing.
   When it does fire, it quotes hours that nothing adds (steps/07 §3; ISS-SERVICE-23 (High)).
2. **What sizes it isn't the harm.** The buckets map hours from record creation to resolution, and the bucket
   values are UNKNOWN (steps/07 §3, §4, §7). Record times aren't when internet stopped and started. A Kapture closure
   carries a caller-supplied time (ISS-SERVICE-03 (Critical)). A Resolve says nothing about whether the connection
   came back (ISS-SERVICE-01 (Critical)).
3. **The only real days-back route is manual and detached.** Staff's bulk outage-compensation plan gives extra
   internet days to a typed list, tied to no record, on a route checked only by a shared password
   (recharge-to-isp-renewal steps/02 business branches; STR steps/07 §5).
4. **The customer's days keep running regardless.** The plan end is the latest end of any plan row. Nothing in
   service-task code touches it (recharge-to-isp-renewal 02-lifecycles.md Measures and clocks; STR steps/07 §5
   "entitlement extension belongs with customer access, which no service-task code calls").
5. **Nobody owns "after".** No state or record carries an obligation to the customer once the service task closes
   (02-lifecycles.md Service task, Legacy service record). The governing customer principle names this failure:
   value that disappears without a decision (11-Wiom-Customer-OS-Principles, "The one that governs the rest").
6. **Information.** The customer sees a 4-hour turnaround promise and one TAT breach message, and is never told who
   is coming, about escalation, or that the CSP resolved (01-actions.md Customer "Messages: read updates"; steps/01
   §3). With no claim action and no history in the app, the customer has nothing to ask with.

### Q4. What else moves if I change it?

- **Plan rows and everything keyed to the plan end** (recharge-to-isp-renewal, frozen copy). Days given as a plan
  slice reuse the same plan activation as a paid recharge (the reward free plan and the bulk outage-compensation plan
  both do). That:
  - publishes *recharge paid* to the CSP platform;
  - moves the timeline (reminders, autopay timing, the day-15 lapse check) to the new end;
  - closes the customer security deposit order, so a refund owed is no longer paid (netbox-recovery step 7);
  - can rescue a lapsed connection;
  - in the outage-compensation route, asks the legacy tickets service to close the Netbox's cash-collection and
    pickup records.

  Sources: recharge-to-isp-renewal steps/02 business branches; 02-lifecycles.md Reward `CREDITED → REDEEMED`,
  Customer security deposit order `→ CLOSED`.
- **CSP side.** More customer days means Customer Access Entitlement OS keeps asking the CSP for ISP renewals while
  the customer has days. The CSP earns an ISP renewal payout per confirmation, which counts towards the Bonus
  (recharge-to-isp-renewal 00-core §1, §7.1, §7.6). So days given back can mean an extra ISP renewal, and its payout,
  for Wiom.
- **Quality and CSP scoring:** unchanged. Compensation reads the fault, not the CSP's score. Don't make the customer's
  days depend on the CSP's turnaround flag.
- **Customer messages:** the apology message from the customer backend would be replaced or rewritten, along with the
  "resolved" workflow content in the message orchestrator (steps/07 §2, §4).
- **Unchecked:**
  - The bulk outage-compensation plan's owner, an open owner question (steps/07 §5).
  - The earnings side of extra ISP renewals.
  - The interdependence context, which is not built.

### Q10. Is this the right place to intervene?

Two problems sit here, and they want different places.

- **The customer's question** ("do those days count, and do I have to ask?") belongs at the moment the connection is
  verified back. Today the system ends the case there and computes only a message. The right move removes a step the
  customer would otherwise have to take, asking or chasing. The decision becomes the system's, made from evidence
  of harm. That is the rules lever: what the system owes, decided by rule (10-Wiom-Systems-Thinking §4 Rules; §6
  "Would this be needed if the product were right?").
- **The six days** start upstream, in the ladder and intake leaving cases with nobody (steps/02, steps/05). Fixing
  that reduces how often this happens, but answers nothing for this customer. It is a companion, not the answer.

Pausing the customer's days while a fault is open would act earlier still. But it means moving a clock that drives
half of another workflow (recharge-to-isp-renewal 00-core §7.1–7.2), so it is not the place to start.

### Q3. What can change, and what can't?

- **Hard limits** (00-Wiom-Company-Context §5):
  - Cash-flow fit: passes, and is the point. A household on short pay-as-you-go plans loses a large share of what it
    paid in six days, so giving the days back fits the cash-flow test.
  - The platform test passes. The customer relationship and the compensation stay Wiom's (§7: the customer deals
    with no one but Wiom for disputes).
- **Settled positions:**
  - The customer belongs to Wiom (02-Wiom-Strategic-Tradeoffs §2): Wiom carries the restoration, not the CSP.
  - Automation over headcount, and almost no tolerance for per-customer manual cost (§5, §9). A human-approved claim
    per customer breaks the arithmetic.
  - "The customer is the objective" (the governing line).
- **Customer principles (binding §9):** the two the decision turns on.
  - **"Our delay does not consume what they paid for"** (P2): "if we are the reason those days could not be used,
    they are not spent."
  - **"Response scales to verified harm"** (C2), with "Courtesy is not compensation" (P8): a goodwill gesture is not a
    way to discharge something owed.

  Also relevant:
  - "Attribution comes from evidence … unknown defaults to treating the customer as blameless" (C4).
  - "Value is never silently absorbed" (P7, and the governing line).
  - Settled: "The ticket is closed, so it is fixed. No."
  - The restorative obligation kind is discharged by entitlement extension (§6).

  Changing what the system owes a customer is a change to a kind of truth, so it goes to a person (§9.3).
- **Owning OS: Recovery OS** (System Terminology §2.3: "Restorative orchestration after a service failure"). Its spec
  already commits to this design:
  - Compensation is rule-based, not by agent discretion (INV-REC-06).
  - Extensions before coupons (INV-REC-14).
  - "Extensions are proportional by construction (2-hour outage → 2 hours added)" (§1 restorative proportionality).
  - Ticket closure is not recovery (INV-REC-01).
  - Telemetry authors technical restoration (§10.1).
  - Compensation follows technical restoration, with an interim acknowledgement allowed for prolonged incidents (§8.2
    RECOVERY_COMPENSATION_DETERMINED sequencing).
  - The customer bears no burden of proof for a Wiom-side failure (§3.1 C2).
  - Communication obligations need delivery confirmation (INV-REC-09, INV-REC-23).
  - Open obligations carry if the customer exits (§5.7).
- **Divergences to flag:**
  - The code has no recovery case at all. Compensation follows the legacy record, and the extension is commented out
    (steps/07 §3), which breaks INV-REC-14 and INV-REC-06 in practice.
  - The OS is itself inconsistent on approval. At MVP compensation is "rule-recommended, human-approved" (§2.2,
    TRD-REC-03), while CASE_SLA_BREACHED compensation is "mandatory, automatic, and immediate. No agent gate" (§8.2).
    Which governs a verified multi-day fault is a question for a person.
  - Recovery OS uses "outage" for one connection's fault; Operational Terminology does not.

### Q5. What's already broken or unknown nearby?

- **Hazards and issues:**
  - ISS-SERVICE-23 (High). The apology promises hours that nothing applies. Any design must either apply what is
    promised or stop promising it (steps/07 §3; 01-actions.md Customer).
  - ISS-SERVICE-16 (High). A CSP's Resolve never reaches the legacy record, so don't key compensation to the legacy
    record's resolution (01-actions.md Customer).
  - ISS-SERVICE-01 (Critical). Don't treat RESOLVED as restoration. "Must not pay, reward or score on RESOLVED without
    a real gate" (steps/04 §6). That covers paying a customer too: the size and the timing must come from the
    connection, not the CSP's tap.
  - ISS-SERVICE-03 (Critical). A Kapture closure carries a caller-supplied time. Don't size compensation from it
    (steps/04 §6).
  - ISS-SERVICE-09 (Critical). Reopens and legacy routes take no identity. A customer-side claim route would inherit
    that (steps/07 §6). The design adds no claim route.
  - ISS-SERVICE-61 (Critical). Ratings take the account from the request. Don't gate compensation on a rating
    (steps/07 §6).
- **Cross-folder:** the plan path closes the deposit order, losing a refund owed (recharge-to-isp-renewal
  02-lifecycles.md, Customer security deposit order). The outage-compensation route is checked only by a shared
  password (recharge-to-isp-renewal steps/02).
- **Unknowns:**
  - The bucket values (steps/07 §7).
  - Which Wiom team uses Wiom Hub's network diagnostics (core §9).
  - What stops or restores a customer's internet, and whether service actually stops (recharge-to-isp-renewal 00-core
    §9).
  - The ping gate's route owner (steps/01 §7).
  - Who owns the bulk outage-compensation plan (steps/07 §5).

### Q6. How would we know it worked?

(Queries; metric identifiers were not available to me.)

- **Sizing:**
  - For service tasks resolved in the last 90 days, the distribution of time from intake to resolution, and of
    telemetry-verified unusable time: no ping and no data use from the router outage detection pings and the
    data-usage aggregator's daily use.
  - The share over 1, 3 and 6 days.
  - Of those, the share whose legacy record was Kapture-resolved, and so got the apology. The bucket rows hit
    (`t_ticket_resolution_bucket`).
  - The share that got any bulk outage-compensation plan.
- **After:**
  - The share of verified multi-day faults with an entitlement extension applied, and the time from verified
    restoration to applied.
  - The share whose extension message was confirmed delivered.
  - The recharge rate within 7 and 30 days after a verified multi-day fault, compared with the period before. Mind the
    mix (15-Wiom-Evidence-Principles E3) and treat it as evidence, not a target.
  - Contacts to the Wiom CX team about the same fault after resolution.
  - The count of apology messages quoting hours with nothing applied, which should be zero.

### Recommendation and options

**Options:**

| # | Option | Where in the journey | Verdict |
|---|---|---|---|
| A | **Keep the existing promise:** switch the customer backend's entitlement-extension call back on, so the apology's bucket hours are applied when a service-type legacy record resolves | Step 7, legacy record | Rejected as the design, though it shows the gap. It fires only for Kapture-resolved service-type records (ISS-SERVICE-16), sizes from record times rather than harm (ISS-SERVICE-03), and uses unknown buckets. Until replaced, either apply the hours or stop quoting them. |
| B | **Give back verified lost days automatically, and remove the customer's need to ask.** On each closed service task, compute unusable time from the connection's own readings, from the earlier of the customer's report and the loss of signal, to sustained restoration. Turn it into extra internet days by rule, apply an entitlement extension stacked after the current plan end, and tell the customer in one message. | Step 7, keyed to the service task, after verified restoration | **Recommended** |
| C | **Stop the days running:** while a verified fault is open, the customer entitlement doesn't count down | Intake (step 2) to restoration | Rejected for now. It is the purest form of "our delay does not consume", but it moves the plan-end clock that drives reminders, autopay, the day-15 lapse check, Customer Access Entitlement OS's supply obligation and the CSP's ISP renewal window (recharge-to-isp-renewal 00-core §7.1–7.2). Many of those clocks may not tick reliably. The gain over B is small. |
| D | **Remove the six days at the source:** make auto-reassignment name a real holder, stop intake assigning exiting CSPs, and tell someone about refused titles | Steps 2 and 5 | Companion. It reduces how often this happens and should be done, but it is a CSP-side change with its own design (core §7.4–7.6) and leaves this customer's question unanswered. |
| E | **A "claim lost days" action** in chat, decided by the Wiom CX team | Step 7, customer-initiated | Rejected. It puts the burden of proof on the customer (Recovery OS §3.1 C2), runs on discretion (INV-REC-06), costs a person per customer (Tradeoffs §5), and would inherit the legacy routes' missing identity checks (ISS-SERVICE-09). |

**Recommended: B (with D as a separate companion).** As changes to rules, states, information, money and who does
what:

- **Rules:**
  - When a service-issue service task closes, the system measures unusable time from the connection's own readings:
    Netbox ping and daily data use. Records and taps are not used.
  - Start: the earlier of intake and the first sign of loss. End: the first sustained healthy reading. The span is a
    setting.
  - Days given = unusable time, rounded up to whole days by a stated rule (a setting). Below a minimum (a setting),
    nothing.
  - Unknown cause counts as Wiom's, so the customer is blameless by default (C4). Only evidence of a customer-side
    cause excludes days. Whether "Netbox switched off" counts as such evidence is a question for a person.
  - A coupon is never a substitute (INV-REC-14).
- **Timing:**
  - Applied once restoration is verified, not on Resolve.
  - For a fault still open past a multi-day threshold, the customer gets an interim acknowledgement saying days will
    be given back when it is fixed (Recovery OS §8.2 interim acknowledgement).
- **States:** a restoration decision recorded against the service task: none owed, owed, applied, or carried.
  "Carried" is for a customer whose plan path can't take it (see Q8). This is the new kind of truth to take to a
  person. It is the Recovery OS's restorative obligation in its smallest form, not a new invented state.
- **Money:**
  - Extra internet days, through the same plan activation the reward free plan and the bulk outage-compensation plan
    use: a plan slice stacked after the latest plan end, nothing to pay.
  - Wiom carries the forgone revenue, plus any extra ISP renewal payout that keeping the connection supplied for
    those days causes.
  - The CSP pays nothing (customer is Wiom's; risk follows control is not reopened here).
- **Information:**
  - One message at restoration: "Your internet was off from [date] to [date]. We have added N days. Your plan now runs
    to [date]." Its delivery is confirmed.
  - The existing apology message is retired or replaced, so nothing quotes hours that aren't applied.
  - If the customer re-raises the same fault within the window, the next decision counts the whole span once.
- **Who does what:**
  - The system decides and applies within a cap (a setting).
  - Above the cap, or where the readings are missing, a rule-recommended amount goes to a person to approve, per
    Recovery OS TRD-REC-03.
  - The customer does nothing.
  - The Wiom CX team no longer improvises.

**Total cost and shifted burden (Q7):**

- **Build:**
  - Reading per-connection ping and daily data use for the task's interval.
  - The decision rule and its record.
  - Calling the existing free-plan activation.
  - A message.
  - Retiring the apology's hours.
- **Running:** small, plus human review only above the cap.
- **Money:** the real cost is the days given, which grows with how often and how long faults run. That is why D is
  worth doing alongside, since it shrinks both.
- **Burden:**
  - Taken off the customer, who no longer has to ask or chase.
  - Taken off the Wiom CX team, no more case-by-case judgement.
  - Nothing new on the CSP, beyond possibly one more ISP renewal per long fault.
- **The case for it:** the customer principles call this value silently absorbed today (P7). The Recovery OS's own
  data says repeat and unresolved faults go with lower retention (§1 Buildability evidence, team figures I don't
  restate). The size of the benefit is for data (Q6).

**Outside the normal case (Q8):**

- **The plan expired during the fault.** The days stack from now (a plan slice after a lapse starts now). This rescues
  the connection, so the customer isn't charged to get back the service we failed to give. Check P2 against the case
  where the customer had already recharged to get service back: the extension then stacks after that plan's end.
- **The customer is in a pickup, or has a customer security deposit refund owed.** The plan path would close the
  deposit order and lose the refund (recharge-to-isp-renewal 02-lifecycles.md). In that case, don't apply days.
  Record the decision as "carried" for the person, and hand it to netbox-recovery's refund. Who holds it:
  netbox-recovery and its owner; unchecked here. This matches Recovery OS's obligation carry on exit (§5.7).
- **Readings missing** (a Netbox that sends nothing, the telemetry route down). Fall back to intake-to-resolution
  time, marked lower-confidence, and send it to a person above the cap. Never default to zero (C4).
- **The fault was the customer's side** (the Netbox unplugged at home). Exclude only on evidence; a person settles
  what counts. Silence isn't evidence.
- **Area outage, many connections.** Each closed service task gets its own decision. Customers who never raised a
  task get nothing from this rule; the bulk outage-compensation plan stays the route for them. Who holds it: the
  outage workflow, no folder. Don't double-give: if a bulk plan covered the same days, the rule subtracts it.
- **Abuse: a CSP or Kapture "resolution" timed to inflate the days.** It can't happen, because sizing uses readings,
  not record times (ISS-SERVICE-03).
- **Abuse: a customer unplugging to earn days.** The days given equal the days lost, so there is no gain.
  Repeat-pattern review sits with Recovery OS's Recovery Debt reading.
- **The customer reopens and the fault returns.** The new task's decision subtracts days already given for the
  overlapping span.
- **Partial failure: the plan activation fails.** The decision stays "owed" and is retried. It never quietly lapses
  (P7).
- **Pushes and chat fail to deliver.** Recovery OS requires an alternate channel (INV-REC-23).

**Issues touched and how it avoids leaning on them (Q5):**

- ISS-SERVICE-23 is resolved: hours stop being quoted, and days are applied.
- It doesn't key to the legacy record (ISS-SERVICE-16).
- It doesn't trust RESOLVED or caller-supplied times (ISS-SERVICE-01, -03).
- It doesn't add a customer claim route (ISS-SERVICE-09).
- It doesn't gate on a rating (ISS-SERVICE-61).
- It avoids the deposit-order loss by routing those customers to "carried".
- The bulk outage-compensation route's shared-password check is not extended: the rule calls the plan activation
  from inside the platform, not through that route. The implementation stage confirms this.

### Known and assumed (Q9)

**The assumption that could overturn it:** that the connection's own readings can tell "no usable internet" from
"customer away, Netbox switched off, or a power cut at home". If ping and daily data use can't separate these, the
harm can't be verified automatically. The rule then has to fall back to record times, which are gameable and
inaccurate, or to a person per case, which is the cost the design exists to avoid. A related point: the
recharge-to-isp-renewal folder says what actually stops a customer's internet is unknown. If service often continued
through what the records call a fault, the days lost are smaller than the records suggest.

**Data queries to test it:**

1. For service tasks closed in 90 days: daily data use per connection for each day between intake and resolution
   (the data-usage aggregator; also visible in Wiom Hub). What share show zero use throughout, partial use, or normal
   use?
2. The same for Netbox pings (router outage detection). How often do "no ping" and "zero use" disagree?
3. For tasks over 3 days: the share where the restore task was CANCELLED while the service task stayed ASSIGNED
   (orphaned by auto-reassignment), the share with an exiting CSP, and the share created only after a Kapture reopen
   or new record. This sizes D.
4. The resolution bucket table (`t_ticket_resolution_bucket`, `extra_internet_in_hours`): what is promised today, and
   for how many customers in 90 days.
5. Bulk outage-compensation plans in 90 days: how many customers, how many days, and whether any overlap closed
   service tasks.
6. How many customers with a long verified fault had a customer security deposit order open or a pickup started at
   restoration. This sizes the "carried" path.

**Known:** the FACTS list. **Assumed:**

- That the extra ISP renewal cost to Wiom is acceptable. Not checked; the earnings side has no folder.
- That the plan activation used by the reward free plan can be called for this without the side effects listed
  beyond the deposit order. To confirm in code.
- That customers read and believe a dated message. The customer persona covers buying, not service; this is
  extrapolated (14-Customer-Persona §6.6). The comparer does ask, before buying, "If it goes down, is anything
  credited back?" (§4).

### Questions for a person

1. Confirm that a verified multi-day fault creates something Wiom owes the customer (extra internet days), decided by
   rule. This is a new kind of truth (Customer §9.3).
2. Approval: is it applied automatically within a cap (Tradeoffs §5, §9; Recovery OS CASE_SLA_BREACHED), or
   human-approved at first (Recovery OS TRD-REC-03)? And what is the cap?
3. What evidence excludes days as the customer's own doing?
4. Which folder and team own the bulk outage-compensation plan, and should it subtract from this rule or the reverse?
5. Retire the apology's quoted hours now, before B ships? Today it is a promise nothing keeps.

### What the implementation stage must confirm in code

- That per-connection ping and daily data use can be read for a time interval.
- The plan activation's side effects when called for an entitlement extension (deposit order, rescue, legacy
  closes).
- How to retire the customer backend's apology.
- Where the restoration decision record lives (Recovery OS is not built; the customer backend owns compensation
  today).
- That the extension's *recharge paid* doesn't trigger a fresh first-recharge path on a lapsed account (as the reward
  path can: recharge-to-isp-renewal steps/02).

### FACTS RELIED ON

1. On the code-default ladder, tier 0 fires at the first-response window (4 hours, code default). Auto-reassignment
   cancels the CSP's restore task and names nobody, and the CSP's drilldown shows "Issue resolved" — steps/05 §1–3;
   core §7.4; 01-actions.md CSP owner.
2. An exiting CSP gets no restore task; an unknown title gets no service task; the duplicate check can divert a CX
   team record — steps/02 §1–2; 02-lifecycles.md Legacy service record.
3. A CSP's Resolve doesn't move the legacy record; the customer isn't told (ISS-SERVICE-16) — steps/04 §1–2;
   01-actions.md Customer.
4. A Kapture closure resolves the legacy record; the customer gets "resolved" plus a rating link; for service-type
   records an apology quoting extra internet hours — steps/07 §2; 02-lifecycles.md Legacy service record
   `OPEN → RESOLVED`.
5. The buckets map creation-to-resolution hours to extra internet hours and a coupon; values UNKNOWN; the extension
   call is commented out; the older path has no caller; no path applies the hours (ISS-SERVICE-23) — steps/07 §3, §4,
   §7.
6. The only compensation route in the code read is staff's bulk outage-compensation plan: extra internet days for a
   list, tied to no record — steps/07 §5; core §2, §8 `outage-flow`.
7. That route makes a nothing-to-pay plan through the same plan activation as a paid recharge: *recharge paid*, the
   deposit order closes, the timeline moves, a lapsed connection can be rescued, and it asks the legacy tickets
   service to close cash-collection and pickup records; it is checked only by a shared password —
   recharge-to-isp-renewal steps/02 business branches.
8. A reward's free plan is stacked after the latest plan end and publishes *recharge paid* — recharge-to-isp-renewal
   02-lifecycles.md Reward.
9. Every plan slice closes the customer security deposit order, so a refund owed is no longer paid —
   recharge-to-isp-renewal 02-lifecycles.md Customer security deposit order.
10. The plan end is the latest end of any plan row; a recharge starts at the current plan end, or now after a lapse
    — recharge-to-isp-renewal 02-lifecycles.md Measures and clocks.
11. Customer Access Entitlement OS asks the CSP for an ISP renewal only while the customer still has days; each
    confirmation earns an ISP renewal payout and counts towards the Bonus — recharge-to-isp-renewal 00-core §1,
    §7.1, §7.6.
12. What stops or restores a customer's internet is UNKNOWN; daily data use per connection is visible in Wiom Hub —
    recharge-to-isp-renewal 00-core §9.
13. The customer app has no list of past records and no claim action; the customer is never told who is coming or
    that the CSP resolved — 01-actions.md Customer; core §7.10.
14. The customer-facing turnaround time is 4 or 24 hours, checked once — steps/01 §3; 02-lifecycles.md Measures and
    clocks.
15. Service task `RESOLVED → CLOSED` on quality signal delivery; no record carries anything owed to the customer
    after — 02-lifecycles.md Service task; steps/07 §1.
16. Resolve resolves on the CSP's word (ISS-SERVICE-01); a Kapture closure carries a caller-supplied time
    (ISS-SERVICE-03) — steps/04 §3, §6.
17. Wiom Hub network diagnostics show the Netbox's device data, ping status and last speed test, tied to no record —
    01-actions.md Wiom CX team.
18. Recovery OS: rule-based compensation (INV-REC-06); extensions before coupons (INV-REC-14); proportional
    extensions (§1); ticket closure isn't recovery (INV-REC-01); telemetry authors restoration (§10.1); compensation
    after technical restoration, interim allowed for prolonged incidents (§8.2); human-approved at MVP (§2.2,
    TRD-REC-03) versus automatic on CASE_SLA_BREACHED (§8.2); obligations carry on exit (§5.7); delivery confirmation
    required (INV-REC-23) — wiom-cust-recovery-os-v3.0-locked-20260622.

### Files read (P3)

- In addition to P1's list (guide, core, actions, lifecycles, global files):
  - STR steps 07 (router, for "promised extra hours that never came"), 04 (where resolution and the legacy record
    part), 01 (for what the customer is told at intake), and 05 and 02 (for the gap of how a case reaches nobody for
    six days).
  - Sibling `recharge-to-isp-renewal` frozen copy: `00-core.md`, `02-lifecycles.md` (Reward, Measures and clocks;
    the Customer security deposit order row by search), and `steps/02-customer-recharge.md` (business branches and
    rules on the free outage-compensation plan and recharge offers). These are the router's steps for "the offer's
    extra internet days", the part that crosses.
  - `01-solution-context/14-Customer-Persona.md`.
  - `00-global-context/Wiom-Operational-Terminology.md` (looked up customer entitlement, entitlement extension, extra
    internet days, outage).
  - Owning OS: `02-os-context/02-customer-os/wiom-cust-recovery-os-v3.0-locked-20260622.md` (§1–8, §9–13).
- Not read: Quality OS, Compensation OS or any other OS file; netbox-recovery folder files (its effects are cited only
  through the recharge-to-isp-renewal and STR folders).
