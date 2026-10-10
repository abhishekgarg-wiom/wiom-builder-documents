# Round 2 answers: address-to-install (solver, 2026-10-10)

Folder: `context/02-workflow-context/address-to-install/` (cited as core, actions, lifecycles, step N). Global files
cited by short name. The interdependence context folder exists but is empty, so every effect across workflows is
checked only against core §8 and is marked where unchecked.

---

## P1. Technician at the gate, red "time has run out" banner, no arrival button

### Checking the reporter's claims first

| Claim | What the folder says | Verdict |
|---|---|---|
| "The time for it has run out" | The Technician's app shows the red banner "समय निकल गया" ("Overdue", time has run out) **only** for Install task: INSTALLATION_REPORTED_FAILED. The app never turns a late task red: the CSP gateway sends the timer state in lowercase and the app matches only uppercase, so a late but live task never colours its timer line (actions, Technician: open a named install; step 4 §3 "Badges and the red card"; lifecycles, Install badge). The install deadline does not produce this banner either: it moves the task to CANCELLED_BY_UPSTREAM, which the Technician's app shows as "New task" with a start button (actions, Technician: open a named install; lifecycles, Install task, the CANCELLED_BY_UPSTREAM row) | **Wrong.** No timer ran out. Someone on the CSP side (owner or Admin) used CSP app: decline or report it cannot be done after the Technician was named, and the banner's words misdescribe it |
| "There's no button to tell it I've arrived" | Correct, and correct by the server's rules: INSTALLATION_REPORTED_FAILED is a final state (Install task status: OPEN → CANCELLED); confirm arrival is only offered from TECHNICIAN_ASSIGNED (lifecycles, Install task; actions, Technician: confirm arrival) | **Right**, but the reason is that the task is closed, not that it is late |
| "Wait for someone on their side to sort it out" | Nothing can reopen it. There is no transition out of INSTALLATION_REPORTED_FAILED; the CSP that reported now holds a permanent refusal for this connection (lifecycles, Allocation: ACCEPTED → UNASSIGNED "a permanent refusal only when the CSP reported the failure"); nothing in code lets the Trustline release a task (actions, Technician: wait for the customer's payment, same point for any task); no Wiom Hub screen reassigns a CSP or changes a date (actions, Wiom CX team preamble) | **Nobody can sort it out** on the CSP side or the Wiom side |
| "Just start the work anyway" | Every on-site step needs the task in its expected state, in strict order (lifecycles, Install task: ARRIVED_AT_SITE → … "Steps in strict order"); the arrival needs TECHNICIAN_ASSIGNED and a named member | Starting is impossible through the app; working off-app would install a Netbox on a connection the system has already rerouted |

### Q1. Where does this problem live?

- **Workflow step:** step 4 (Technician named and arrival) is where it shows; the cause is step 7's first branch
  (CSP failure report, tries left) firing while step 4 is in progress (step 4 §1 exits table: "CSP reports it cannot
  be done → INSTALLATION_REPORTED_FAILED → step 7"; step 7 §2 first diagram).
- **Actors and actions:** the CSP owner or Admin's *CSP app: decline or report it cannot be done* (after acceptance,
  offered while the deposit is unpaid) and the Technician's *Technician's app: open a named install*
  (actions, CSP owner and Technician tables).
- **Records:** Install task: TECHNICIAN_ASSIGNED → INSTALLATION_REPORTED_FAILED; Install task status: OPEN → CANCELLED;
  Connection: PENDING_INSTALL → REQUESTED (tries left) or → PENDING_DEACTIVATION (fourth failure, code default);
  Allocation: ACCEPTED → UNASSIGNED with a permanent refusal for this CSP and a reroute (lifecycles, Install task
  INSTALLATION_REPORTED_FAILED row; Connection PENDING_INSTALL → REQUESTED row; Allocation ACCEPTED → UNASSIGNED row).
  Booking status stays INSTALLATION_ROHIT_ASSIGNED (step 4 §1 exits: "unchanged").

### Q2. Why does it happen?

1. **No signal reaches the named Technician when the CSP reports a failure.** "No event tells the Technician of a
   failure report, a cancel, a reassignment away from them or a date change" (actions, Technician: open a named
   install). TAS's failure report sends no event to the notification service at all (actions, CSP owner: read a
   notification, "the install deadline's cancel, a breach and a CSP date change send no event"; step 7 §3 "What the
   CSP is told": "The install deadline's cancel and a failure report send no such event. The named Technician gets
   none"). So the Technician learns only by opening the task, here at the gate.
2. **The banner's words are false.** It says the time ran out; the truth is a CSP decision. It carries no reason and
   no next step (step 7 §3; actions, Technician row).
3. **The CSP's report screen does not show who is on the way or what it will do to them.** The CSP is shown a toast
   ("Exit confirmed", legacy) or a sheet about its own service status; nothing tells it that the named Technician is
   not told, that the customer is not told, that the refusal is permanent for this connection, or that the last
   allowed failure ends the customer's booking (actions, CSP owner: decline or report, "What the actor sees next" and
   "Where that differs"). Legacy CSPs get the same reason list for before and after acceptance, including "No one
   free to install it", "The customer said no", "I couldn't understand the address" — reasons an owner can pick from
   a distance while his own Technician is travelling.
4. **The customer is not told either.** On a failure with tries left the booking service only logs the task-cancelled
   message; the chat still names the first Technician, and the next CSP's Technician will be refused by the booking
   service's naming guard (step 7 §3 "What the customer is told"; step 4 §2 "A new CSP after a failure"; lifecycles,
   Booking status → INSTALLATION_ROHIT_ASSIGNED condition). So the family outside is still expecting this person.
5. **No undo and no stand-down state.** The failure report is final at once, and the reroute starts immediately
   (lifecycles, Allocation ACCEPTED → UNASSIGNED "a reroute"). Two copies of progress, joined by one-way messages,
   with nothing reconciling them (core §7 item 2) is the general pattern; here the Technician's phone is the third
   copy.
6. **Information gap noted in core §7 item 10:** nothing tells the CSP the consequences of its acts. That gap now has
   a person standing in front of a customer as its visible cost.

Why would a CSP report failure while its own Technician is going? The folder cannot say (step 4 §7 and step 7 §7
carry no figure on it). Plausible readings: the owner and Technician did not coordinate; the owner picked "customer
unreachable" or "customer said no" after a call that went unanswered; a mis-tap on the legacy date screen's
"I want to leave" (actions, CSP app: accept the booking, "for the legacy cohort 'I want to leave'"). These are
assumptions for the data queries below.

### Q3. What can change, and what can't?

- **Hard limits not touched** by any option below: cash-flow fit (no new customer payment) and the platform boundary
  (00-Company §5). The structural boundary (CSP does not own the customer, set pricing or collect) is untouched; the
  Technician still collects nothing.
- **Settled positions that bear on it:** automation over headcount (02-Tradeoffs §9) rules out "the Trustline revives
  the task" as a design; the customer is the objective (02-Tradeoffs, closing section), so a fix that protects the
  CSP's convenience but leaves the customer uninformed fails.
- **CSP principles (12 §11, binding):** all four gate tests must pass. Today the flow fails test 4 *Standing* and
  constraint S1 (a Technician of the CSP left "looking lost, powerless or overruled" in front of a customer), and E2
  (no panic; fail small and calmly). The binding rule "if a case seems to need someone's judgement at run time, the
  rule is wrong" (12 §11 item 4) applies: today the Technician must judge whether to call, wait or start.
- **Customer principles (11 §9, binding):** the one or two that turn: C3 *States say what is true now* (the banner
  and the chat both say something untrue) and P4 *Cooperation matters more than completion* (the customer turned up;
  a failure the CSP reported spends one of the customer's install tries and can end the booking at the fourth).
  Changing what counts as a state (a new "stand-down pending" state) is an architectural change and is escalated,
  not decided here (11 §9 item 3).

### Q4. What else moves if I change it?

- TAS's events to the notification service and the push provider (core §3 map; step 4 §5): adding the named
  Technician as a recipient of a failure-report event, and adding the event itself. Whether a push is sent and its
  words are push-provider campaign config, outside the code (core §9 row "Which of the notification service's events
  the push provider turns into pushes").
- The booking service's handler of TAS's task-cancelled message with further attempts (today: log only; step 7 §3).
  Making it send a chat message must not make it a closure or refund path (step 7 §6 ISS-INSTALL-17, ISS-BOOKING-18).
- The booking service's naming guard (step 4 §4 lever "Booking service's naming guard"): a customer message about the
  stood-down Technician interacts with it, because the next CSP's Technician will not reach the customer.
- Demand Allocation OS's permanent refusal and reroute (lifecycles, Allocation) and Connection Lifecycle OS's try
  count (lifecycles, Connection; core §7) — unchanged by the recommendation, but now stated to the CSP.
- Quality OS: counts a reported failure only for its counted reasons (actions, CSP owner: decline or report) —
  unchanged.
- Across workflows (core §8): a customer told the visit is off may cancel, which runs `booking-fee-to-address`'s
  cancel and booking-fee refund and this folder's deposit refund (core §8 "Out booking-fee-to-address" row). Effect
  on cancel volume across that hand-off is **unchecked** (no interdependence context).

### Q5. What's already broken or unknown nearby?

Design hazards the recommendation must not lean on:
- ISS-INSTALL-04 (step 4 §6): the Technician-assigned and arrival messages write over a cancelled booking. The
  recommendation must not read Booking status INSTALLATION_ROHIT_ASSIGNED as "the visit is still on"; it reads TAS's
  Install task state as the truth.
- ISS-INSTALL-05 (step 4 §6, step 3 §6): dates split between booking and TAS. The customer message must not quote a
  date or name a new Technician.
- ISS-INSTALL-17 and ISS-BOOKING-18 (step 7 §6): many refund doors. The customer message adds no closure and no
  refund.
- ISS-INSTALL-03 (step 4 §6): the named Technician is not proof of who acts. The notice goes to the member TAS has on
  the task; it does not certify anything.
- The CSP gateway's lowercase timer state (actions, Technician row): do not use the Technician's timer colour as a
  signal.
Unknowns: whether pushes are sent and their words (core §9); how often CSPs change the Technician (step 4 §7); the
live install tries count and deadline (core §9 first row).

### Q6. How would we know it worked?

No data access; queries to run (TAS, booking service, Technician's app analytics):
1. Baseline and after: share of INSTALLATION_REPORTED_FAILED tasks where the named Technician opened the task, or TAS
   logged a refused arrival or step call, **after** the report time. Target: falls towards zero.
2. Minutes from the failure report to the named Technician's first open of the task (should become "notified at the
   report", i.e. a delivered push within minutes).
3. Trustline calls (Wiom PTL team) mentioning a closed or red task, per week.
4. Customer chat messages within 24 hours of a failure report with tries left (today the customer is silent or
   asking); and customer cancels within 48 hours of a failure report, before and after (watch it does not rise
   sharply — that would mean the message frightens customers off a reroute that would have worked).
5. Distribution of failure reports by reason and by time after Technician naming, before and after the CSP-side
   consequence sheet; and the share of reports later followed by the same CSP's Technician acting on site (mis-taps).

### Q7. Is the benefit worth the total cost?

See the recommendation's cost section.

### Q8. What happens outside the normal case?

See the recommendation.

### Q9. What do we know, and what are we assuming?

See "Known and assumed".

### Q10. Is this the right place to intervene?

The problem shows at the Technician's screen in step 4 but starts upstream, at the CSP's report in step 7's first
branch, and before that in the CSP's own coordination with its Technician. Meadows points that fit (10-Systems §2):
**information flows** (people act irrationally because they cannot see a consequence: the owner cannot see the
Technician is at the gate, the Technician cannot see the owner's decision, the customer sees neither) and **rules**
(the report is final and immediate even when a named person is on the way). Removing the step entirely (the
Technician's "arrival" or the CSP's remote report) was considered (Options C and D below). Intervening only at the
Technician's banner (Option A) treats the symptom; the report point is where the information must leave from.

### Options

**Option A — Tell the truth on the Technician's screen (information flow, at the symptom).**
Replace the red "time has run out" banner for INSTALLATION_REPORTED_FAILED with what happened: "Your CSP has handed
this connection back. Do not start. Wiom will tell the customer." Same for CANCELLED_BY_UPSTREAM and
CANCELLED_BY_CUSTOMER, which today show "New task" with start. Cheap (app copy and a state mapping), but the
Technician still learns only at the gate.

**Option B — Push the decision to everyone it affects, at the moment it is made (information flow, at the source).**
When TAS records INSTALLATION_REPORTED_FAILED (and any cancel) on a task with a named member, it emits an event the
notification service sends to that named member; the Technician's app shows a notification that opens the
corrected screen from Option A. The booking service, on a task-cancelled message with further attempts, sends the
customer one chat message: the visit by the named Technician is off, Wiom is finding another CSP, nothing to pay, no
action needed; no date, no new name. The CSP app's report sheet, when a member is named, shows "{name} will be told
to stop" and the true consequences (this connection will not come back to you; the customer is told by Wiom).

**Option C — Merge the decision into the visit: once a Technician is named for today, the remote failure report
becomes a "stand down" that the person on site can overrule (rules; new state, escalate).**
A CSP report on a task at TECHNICIAN_ASSIGNED dated today does not close the task at once: it holds for a short
window during which the named Technician is notified and can either confirm arrival (which cancels the report) or
acknowledge. After the window the failure takes effect as today. This removes the race but adds a state to Install
task and a delay to the reroute, which is an architectural change (11 §9 item 3; 11 §4).

**Option D — Remove the remote report after the Technician is named; failures from then on are reported on site
(remove a step).**
The CSP app stops offering "report it cannot be done" from TECHNICIAN_ASSIGNED; failure is reported from the
Technician's app after arrival (the arrival and selfie are the evidence), or the CSP uses "Change day" or changes
the Technician instead. This puts the decision where the facts are, but adds a decline action to the Technician's
app (it has none today: actions, Technician preamble), forces a trip to a home that may genuinely be impossible (no
Netbox in stock, customer said no on the phone), and pushes friction onto the CSP (12 §4: extra steps never
allowed).

**Option E — A different place in the journey: make arrival unnecessary for this question by making the CSP's
morning plan explicit (upstream, step 4's install-day reminder).**
At TAS's daily install-day reminder (step 4 §3), the owner and each Technician get today's list; the owner confirms
or releases each install in the morning, before anyone travels. A release after that point would be the exception.
This reduces mid-day reports but relies on a daily owner act (a recurring manual check; 12 §7 E3, F3) and on the
push campaign being live (UNKNOWN).

### Recommendation: Option B (with A's corrected screen as its landing page)

**Changes, as rules, states, information flow, money and who does what (no code):**
- *Information flow:* a CSP failure report, and every cancel, on a task with a named member reaches that member at
  once, by an event TAS already has the plumbing for (TAS → notification service → push provider; core §3). The
  Technician's app maps INSTALLATION_REPORTED_FAILED, CANCELLED_BY_UPSTREAM and CANCELLED_BY_CUSTOMER to a plain
  closed screen: what happened (the CSP handed it back, or the booking was cancelled), "do not start", and that Wiom
  tells the customer. No reason codes shown that would let the Technician argue with the customer.
- *Customer information:* the booking service's existing task-cancelled-with-further-attempts message triggers one
  chat message to the customer (from the booking service, Wiom's voice): this visit is off, Wiom is finding another
  CSP, nothing to do or pay. It quotes no date and no Technician name (ISS-INSTALL-05, naming guard).
- *CSP information:* the report sheet names the member who will be stood down and states the true consequences
  already in the code — this connection will not come back to this CSP; one of the customer's tries is used; the
  customer will be told by Wiom. This closes the gap core §7 item 10 names.
- *States and money:* none change. No new state, no change to tries, refusals, reroute, quality counting or refunds.
- *Who does what:* the CSP still owns the decision; the Technician no longer has to decide anything at the gate;
  the customer is told by Wiom, not by the Technician (customer belongs to Wiom: 02-Tradeoffs §2).

**Total cost and shifted burden (Q7).** Small: one new event recipient and event, one push campaign, one app screen
mapping, one chat template keyed to a message the booking service already receives, and copy on one CSP sheet. Run
cost: push volume proportional to failure reports. Shifted burden: none onto people; it removes the Trustline call
and the Technician's judgement call. The CSP gets one more line to read on a sheet it already sees. Passes 12 §2
tests: customer experience improves and is the same across CSPs (tests 1, 2); taking part unaffected (3); standing
improves — the Technician is not left at the gate (4). Hard limits untouched (00-Company §5).

**Cases outside the normal path (Q8), and who handles them:**
- *Technician has no data or the push is not delivered* (device reality, 13-Persona §2): the corrected screen from
  Option A still tells the truth when they open the task. Nobody else needed.
- *The CSP reported by mistake.* Still no undo (unchanged behaviour). The sheet's consequence line is the guard. If
  data (Q6 query 5) shows many mis-taps, escalate Option C (a new state) to a person.
- *Fourth failure ends the booking* (tries exhausted): the closure path already sends a closure message quoting the
  total paid (step 7 §2); the new chat message must not also fire, so it keys only on "further attempts". Note a
  missing count value reads as further attempts (step 7 §3) — the implementation stage must confirm the two
  messages cannot both go.
- *Customer cancels after the message:* runs the existing cancel path and refunds in `booking-fee-to-address` and
  step 7; no new refund door.
- *Reassignment away from the Technician* (CSP changes the member): same event to the removed member; the task is
  not closed, so the screen says "reassigned to your team", not "closed".
- *Customer already paid the deposit on site before the report:* impossible after payment lands (TAS refuses failure
  reports from INSTALLATION_IN_PROGRESS_POST_FEE: step 5 §3); a deposit paid earlier carries over to the next CSP's
  task (lifecycles, Install task preamble). The message says "nothing to pay again" only if the implementation
  confirms the carry-over reaches the customer's bill.
- *Abuse:* a Technician cannot use the new screen to do anything; there is no new action.

**What else moves (Q4):** as listed in Q4 above. Cross-workflow: customer cancel volume into
`booking-fee-to-address` (unchecked).

**Issues it touches and how it avoids leaning on them (Q5):** reads TAS's task state, never Booking status
(ISS-INSTALL-04); quotes no date or name (ISS-INSTALL-05, naming guard); adds no closure or refund
(ISS-INSTALL-17, ISS-BOOKING-18); does not rely on the Technician's timer colour (gateway lowercase defect).

### Known and assumed (Q9)

- **Known (folder):** the red banner means a CSP failure report; nothing tells the Technician or the customer; the
  task cannot be reopened; the CSP is permanently refused this connection.
- **The assumption that could overturn it:** that these reports are deliberate CSP decisions the Technician simply
  was not told about. If instead most are **mis-taps or confusion on the CSP's screens** (for example "I want to
  leave" beside "Send to team" on the legacy date screen), notifying people faster only spreads a mistake faster;
  the fix then is at the CSP's screen and an undo window (Option C), escalated as a new state.
- **Queries to test it:**
  1. INSTALLATION_REPORTED_FAILED tasks: reason, minutes since Technician naming, minutes since acceptance, whether
     the report came from the legacy or rollout screens, and whether the named member opened or started the task
     after the report.
  2. Of those, the share where the same CSP's Technician confirmed arrival attempts (refused) or called the
     customer within the hour after the report (a sign the CSP side was not of one mind).
  3. Repeat pattern by CSP: share of a CSP's failure reports filed on the install date with a named member.
  4. Trustline call logs tagged to install tasks in a final state.

### Questions for a person, and for the implementation stage

- Person: should a failure report on the install day with a named Technician be reversible for a short window
  (a new state: escalated per 11 §9 item 3)?
- Implementation: confirm TAS can address the named member on a failure-report event; confirm the booking service's
  further-attempts flag cannot be missing on the fourth failure (step 7 §3 "a missing value reads as further
  attempts"); confirm what the Technician's app shows for each final state; confirm the push campaign exists or can.

### FACTS RELIED ON

1. The Technician's app shows the red "समय निकल गया" banner with no button only for INSTALLATION_REPORTED_FAILED —
   actions, Technician: open a named install; step 7 §3 "What the CSP is told".
2. A late live task never turns red in the Technician's app (lowercase timer state) — actions, Technician: open a
   named install; lifecycles, Install badge.
3. The install deadline cancels to CANCELLED_BY_UPSTREAM, which the app shows as "New task" — lifecycles, Install task
   CANCELLED_BY_UPSTREAM row; actions, Technician row.
4. A failure report after acceptance: Install task → INSTALLATION_REPORTED_FAILED, status OPEN → CANCELLED,
   Connection PENDING_INSTALL → REQUESTED or → PENDING_DEACTIVATION — lifecycles, Install task (INSTALLATION_REPORTED_FAILED
   row); Connection (PENDING_INSTALL → REQUESTED row).
5. The reporting CSP gets a permanent refusal for this connection — lifecycles, Allocation ACCEPTED → UNASSIGNED row;
   step 7 §3 "After a failure".
6. No event tells the Technician of a failure report, cancel, reassignment away or date change; the failure report
   sends no event to the notification service — actions, Technician: open a named install; actions, CSP owner: read
   a notification; step 7 §3.
7. The customer is not told when a CSP fails and the booking reroutes; the booking service only logs a task-cancelled
   message with further attempts — step 7 §3 "What the customer is told"; step 7 §2 diagram note.
8. The booking service refuses a second Technician naming, so the customer keeps the first name — step 4 §2 branches;
   lifecycles, Booking status → INSTALLATION_ROHIT_ASSIGNED condition.
9. Confirm arrival is offered only from TECHNICIAN_ASSIGNED; steps run in strict order — actions, Technician: confirm
   arrival; lifecycles, Install task rows.
10. No Wiom Hub screen reassigns a CSP or changes a date; nothing lets the Trustline release a task — actions, Wiom CX
    team preamble; actions, Technician: wait for the customer's payment.
11. The Technician's app offers no decline, failure report, on-site cancel, date change or reassignment; Help dials
    the Trustline — actions, Technician preamble.
12. The CSP is not told that the last allowed failure ends the booking; legacy report shows only "Exit confirmed" —
    actions, CSP owner: decline or report.
13. The fourth failure (code default) moves Connection to PENDING_DEACTIVATION and closes the booking with a full
    refund and a closure message — lifecycles, Connection; step 7 §2 and §4.
14. A missing further-attempts value reads as further attempts — step 7 §3.
15. Failure reports are refused from INSTALLATION_IN_PROGRESS_POST_FEE on — step 5 §3; lifecycles, Install task.
16. A deposit already paid on the connection carries over to the new task — lifecycles, Install task preamble.
17. TAS already emits several install events to the notification service, and push sending is campaign config —
    core §7 item 10; core §9.

### Files read for P1

- `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md` (full)
- `address-to-install/00-core.md` (full)
- `address-to-install/01-actions.md` (full; Technician and CSP owner sections carry P1)
- `address-to-install/02-lifecycles.md` (Booking status, Booking payment status, Customer booking state, Booking
  install marker, Booking refund timer, Connection, Allocation, Install task and its fields, Netbox, Customer access,
  Measures and clocks; lines 250–320, Slot confirmation call and Slot callback request, not read)
- Router steps for "Technician late, or the day passed with no one": `steps/04-technician-and-arrival.md`,
  `steps/03-install-date.md` (upstream of step 4); plus `steps/07-failure-and-cancellation.md` for the gap "what the
  red banner state means and what follows it"
- Global: `00-global-context/00-Wiom-Company-Context.md`, `00-global-context/02-Wiom-Strategic-Tradeoffs.md`,
  `01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`,
  `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`
- Sibling folders: none needed (the problem does not cross a hand-off in core §8 except the possible customer cancel,
  which is noted as unchecked)

---

## P2. Install tasks "under way" for days, CSPs say "happening now", same names every week

### Checking the reporter's claims first

| Claim | What the folder says | Verdict |
|---|---|---|
| The list cannot tell "never turned up" from "turned up and stuck" | TAS stores the difference: TECHNICIAN_ASSIGNED (no arrival) versus ARRIVED_AT_SITE and every later state (lifecycles, Install task). But arrival is the Technician's word, nothing checks location, and both apps move on even if TAS refused it (step 4 §3 "Arrival"). Where the Ops list comes from, and which fields it shows, is not in the folder: no Wiom Hub screen lists open install tasks across CSPs (actions, Wiom CX team and Wiom staff sections; Installation Journey is one customer at a time) | **Partly wrong.** The records can split the list; the list in use evidently does not, and the "arrived" split rests on a self-report |
| Tasks sit "under way" three, four, five days | The install deadline cancels a stalled task 72 hours after the end of its date (or after creation before a date), **but only while the connection-info step is not done** (lifecycles, Install task CANCELLED_BY_UPSTREAM row; Measures and clocks, Install deadline; step 3 §3). After that step there is no timer: RATING_PENDING has none (step 6 §1, §2 "Nobody rates the customer"); a task locked after three wrong Handshake codes stays at AWAITING_CUSTOMER_OTP and "the install deadline no longer applies" (step 6 §2 "Wrong code"). Also a task's age is not its lateness: the deadline runs from the date, which a CSP change or an automatic re-date moves (step 3 §2, §3) | **Right, and expected by the design.** Tasks older than date + 3 days that are still open are almost all past the Netbox bind, where nothing ends them |
| Every CSP insists the install is happening right now | For RATING_PENDING the CSP app shows "installation complete" and offers no action (actions, CSP owner: do the install itself; step 6 §2); for a CSP to say "happening" there contradicts its own screen. From INSTALLATION_IN_PROGRESS_POST_FEE on, TAS refuses a failure report (step 5 §3; lifecycles, Install task INSTALLATION_REPORTED_FAILED row), so the CSP has no way to hand the install back; and the install payout only starts at the Handshake (step 6 §2). "Happening" is the only answer that keeps the payout possible and that the CSP's screens allow | **Believable as behaviour, not as fact.** The CSP has no action that matches the truth and every reason to say "happening" |
| The same names come back each week | A stock with an inflow and no outflow grows: states past the bind have no clock, no CSP exit and no Wiom screen (core §7 items 6, 8; step 6 §1). POST_FEE tasks do end, at `booking-fee-to-address`'s 14-day cap, because Booking status is still below NETBOX_CONFIGURED; AWAITING_CUSTOMER_OTP and RATING_PENDING do not (lifecycles, Customer booking state → CANCELLED_REFUND_INITIATED condition) | **Right**, and the mechanism explains "growing share" |

### Q1. Where does this problem live?

- **Steps:** step 6 (Handshake and completion) and the end of step 5 (on-site setup after the Netbox bind), with
  step 4 for the "never turned up" share (step 4 §1, step 5 §1, step 6 §1 exits tables).
- **Record:** Install task (TAS) and Install task status (OPEN), with the install deadline clock (lifecycles, Install
  task; Measures and clocks). Neighbouring records that say what is really true: Connection (Connection Lifecycle
  OS), Booking status and Customer booking state (booking service), Netbox custody (Asset Custody OS).
- **Actors:** the CSP owner and Admin (no action fits a stalled post-bind install; actions, CSP owner), the
  Technician (no failure report, no code resend; actions, Technician preamble and "enter the Handshake code"), and
  the Wiom Ops user, who **has no interface in this folder** for open installs (core §2 names the Wiom Ops team only
  for the ISP renewal photo review; actions, Wiom staff (team UNKNOWN)).

The open tasks older than their deadline fall into classes, by state (lifecycles, Install task; step 5; step 6):

| Class | Install task | What is really true | Ends by itself? |
|---|---|---|---|
| A. Installed, not rated | RATING_PENDING | Connection ACTIVE, Netbox DEPLOYED, Quality OS outcome written, payout chain started; only the CSP's or Technician's rating of the customer is missing (step 6 §2) | No timer. Only an upstream cancel closes it, as CANCELLED_BY_UPSTREAM (ISS-INSTALL-11) |
| B. Handshake locked | AWAITING_CUSTOMER_OTP after three wrong codes | Netbox set up, first plan active (Booking status NETBOX_CONFIGURED); Connection PENDING_INSTALL; no payout; no app can unlock (step 6 §2) | Never on the TAS side; the booking side may auto-verify after 24 hours, which TAS never hears |
| C. Handshake never entered | AWAITING_CUSTOMER_OTP, tries left | As B; the customer may never have received the code (it comes only after the customer rates the visit and names the Wi-Fi; actions, Customer: rate the visit) | Never on the TAS side |
| D. Set up, not finished | INSTALLATION_IN_PROGRESS_POST_FEE after the connection-info step | Customer paid; Netbox bound but not deployed; no account and no first plan before the speed test; optical power outside range blocks the next step in the app (actions, Technician: set up and bind) | Only at the 14-day cap, with a full refund (step 7 §2 "14-day cap"); the CSP cannot report failure |
| E. Before the bind, past the deadline | TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE, PRE_FEE, FEE_COLLECTION_PENDING | Should have been cancelled by the deadline; open only if the date moved, or the deadline did not fire | Yes, at the deadline (live value UNKNOWN: core §9) |
| F. Not yet late | Any pre-bind state within date + 72 hours | Age since creation, not lateness | Yes |

### Q2. Why does it happen?

1. **The only clock that ends a stalled install switches off at the Netbox bind.** "Install task: → CANCELLED_BY_UPSTREAM
   and an install failure, unless the connection-info step is done" (lifecycles, Measures and clocks, Install
   deadline). A second Handshake clock exists but is off (same row).
2. **The CSP's exit switches off at payment.** Failure reports are refused from INSTALLATION_IN_PROGRESS_POST_FEE on
   (step 5 §3). So for classes B–D, neither a timer nor the CSP can end the task.
3. **The task closes on a step nobody needs.** TAS closes the task only at the CSP's or Technician's rating of the
   customer, whose result nothing reads (step 6 §3 "Two ratings"; lifecycles, Install task RATING_PENDING →
   CONNECTION_ACTIVE row). Class A is installed in every other system (lifecycles, Measures and clocks, "What
   'install complete' means").
4. **The Handshake lock has no way out.** Three wrong codes; "TAS refuses every code until a resend no app sends"
   (step 6 §2; lifecycles, Install task AWAITING_CUSTOMER_OTP rows).
5. **Booking-side completion is never heard on the TAS side.** The 24-hour auto-verify writes INSTALLED on the
   booking side; "TAS does not hear of it" (step 6 §2). So two systems disagree indefinitely (core §7 item 2, 6).
6. **The CSP is paid only through the Handshake** and has no action that tells the truth about a stalled post-bind
   install, so its answer to a phone call is "happening" (step 6 §2; step 5 §3; 13-Persona §3 "fears, all of them
   about money"; "will not interpret an ambiguous state").
7. **Nobody is watching by design.** No Wiom Hub view lists open installs (actions, Wiom CX team; Wiom staff); the
   CSP's red card is computed only from the date, never from time stuck in a state (lifecycles, Install badge), and
   the Handshake reminder only turns a card amber after 4 hours (Measures and clocks, Install badges).

### Q3. What can change, and what can't?

- Hard limits (00-Company §5): no option asks the customer to pay or moves the CSP into collection; platform boundary
  untouched.
- Automation over headcount (02-Tradeoffs §9) and the systems-thinking rule that repeated manual effort marks a
  missing loop (10-Systems, closing section) both say the weekly list and the phone calls are the symptom, not the
  fix. A design that only improves the list keeps a person in the loop.
- CSP principles (12 §11): all four gate tests. The current state fails E3 (*less to keep track of*) and the
  standing tests only indirectly; the binding point is item 4: the Ops user must judge which to chase, so the rule is
  wrong. P4 *Risk follows control*: a lock the CSP cannot clear must not cost the CSP its payout.
- Customer principles (11 §9): C1 *One fact, one owner* (installed on one side, open on the other) and P7 *Value is
  never silently absorbed* (class D: the customer paid on install day and has no internet until a refund at the
  14-day cap). Changing what "complete" means for the install task, or adding a new end state, is an architectural
  change: escalated, not decided (11 §9 item 3).

### Q4. What else moves if I change it?

- Install task status COMPLETED is read wherever "install complete" is counted from TAS (lifecycles, Measures and
  clocks); Wiom Hub's Installation Journey shows each task's moves (actions, Wiom CX team).
- The payout chain, Quality OS's outcome, Netbox custody and Connection: ACTIVE already move at the Handshake (step 6
  §2), so moving the task's completion to the Handshake moves none of them.
- The rating and optical-power check reads the CSP's rating; nothing reads its result (step 6 §4).
- A Handshake code reissue touches the booking service (owner of the code and the match; step 6 §1 "Owners"), the
  customer's chat (message orchestrator), and the Handshake security hazards (ISS-INSTALL-09, -10).
- Any new end for class D crosses `netbox-recovery`: a bound but undeployed Netbox on a connection that ends looks
  like "a closing with no Netbox to recover" there (netbox-recovery core §8, "In address-to-install … Install tries
  exhausted and a CSP-wide deactivation end never-installed connections the same way"). And a refund on that end runs
  step 7's refund doors (ISS-INSTALL-17).
- `booking-fee-to-address`'s 14-day cap already ends class D; changing that is not proposed.

### Q5. What's already broken or unknown nearby?

- ISS-INSTALL-09, ISS-INSTALL-10 (step 6 §6): the code never changes; after the auto-verify any code passes. A design
  must **not** ask CSPs to "enter any code" to clear class B/C, even though it would work today.
- ISS-INSTALL-11 (step 6 §6): an upstream cancel can close an installed task. Must not read a cancelled task as not
  installed.
- ISS-INSTALL-08 (step 6 §6, step 5 §6): an unbound reading sends a working connection back to REQUESTED. The
  classification must read Netbox custody and the Handshake, not only Connection.
- ISS-INSTALL-04 (step 4 §6): booking statuses are written over cancelled bookings. Classify by TAS state first.
- ISS-INSTALL-17 (step 7 §6): no shared refund record. No new closure-with-refund path without one.
- Unknowns: how many installs stay at RATING_PENDING or locked (step 6 §7); live install deadline value (core §9);
  Quality OS no-show go-live (core §9).

### Q6. How would we know it worked?

Queries (TAS joined to booking service, Connection Lifecycle OS and Asset Custody OS):
1. Weekly snapshot of open install tasks by class A–F above, with days since entering the state and days since the
   task's date. Success: classes A–C fall to near zero; the total open-past-deadline stock stops growing.
2. Weekly carry-over: share of tasks open past their deadline this week that were also open last week ("same names").
3. Class B: count of Handshake locks per week, and time from lock to completion after the change.
4. Class D: count reaching the 14-day cap from POST_FEE, with the customer's install-day payment refunded; time from
   bind to cap.
5. CSP payout lag: days from Netbox setup (speed test) to payout credit, before and after.

### Q7–Q9

In the recommendation and "Known and assumed".

### Q10. Is this the right place to intervene?

The problem shows on an Ops list, but no person-run list can fix tasks that have no exit; the cause is in the rules
of steps 5–6 (Meadows **balancing loops**: the deadline that pulls stalled installs back stops at the bind; **rules**:
the task closes on an unneeded rating and the CSP has no hand-back after payment; 10-Systems §2 rows "something
drifts out of range and nothing pulls it back"). **Information flows** to Ops explain the second half of the
complaint (which to chase), and a better list is useful to size the work, but on its own it makes the manual chase
permanent (10-Systems §6 "Would this be needed if the product were right?"). Removing the rating as the closing step
removes a whole class instead of chasing it.

### Options

**Option 1 — Split the list (information flow at the symptom).** Give the Ops user a classified view built from
records that already exist: class A–F, time stuck in state, and a verdict per class (leave A; system fault B; chase
C, D, E with the specific missing act). Cheap and immediate; keeps a weekly human loop.

**Option 2 — Complete the install task at the Handshake; the rating of the customer becomes optional (removes a
step).** RATING_PENDING stops holding the task open: the task completes when the Handshake passes, and a rating, if
given, is recorded on the completed task. Removes class A from the open list and from ISS-INSTALL-11's reach.

**Option 3 — Give the Handshake lock a self-serve way out (balancing loop in step 6).** After the third wrong code,
the Technician's and CSP app offer "send the customer a new code"; the booking service issues a **new** code to the
customer's chat and TAS resets the tries for it. A Handshake clock (the one that exists but is off) raises an alert
to the CSP when the task sits at AWAITING_CUSTOMER_OTP past a setting. Clears class B and C without relying on the
auto-verify.

**Option 4 — Keep the install deadline running until the Handshake and let the CSP hand back after payment (rules,
different place: step 5).** The deadline no longer stops at the bind; at expiry, or on the CSP's hand-back, the
existing failure path runs (reroute or closure with refund). Ends class D early. But it lands on a Netbox bound and
not deployed at the home, which `netbox-recovery` treats as nothing to recover, and on a customer who paid; it adds
refund traffic through doors that have no shared record (ISS-INSTALL-17).

**Option 5 — A Wiom Hub queue for Ops to unlock, close or cancel stalled installs.** Rejected as the main fix: people
in the loop by design (02-Tradeoffs §9; 12 §11 item 4), and a Hub action that cancels would add a refund door.

### Recommendation: Options 2 + 3, with Option 1 as the measuring instrument, and Option 4 escalated

**Changes:**
- *Rule (Option 2):* the install task is complete when the Handshake passes. The CSP's or Technician's rating of the
  customer is offered after completion and recorded if given; it no longer holds the task open. "Complete" then
  means one thing in TAS, Connection Lifecycle OS, Asset Custody OS, Quality OS and the CSP app (11 C1). Because this
  changes what TAS's completion means, a person signs it off (11 §9 item 3), but it removes a state's role rather
  than adding one.
- *Balancing loop (Option 3):* a lock is cleared by the people in front of the customer, with a new code from the
  booking service to the customer's chat; the Handshake clock alerts the CSP (not Wiom) when a task waits at the
  Handshake past a setting. No reliance on the booking side's auto-verify or on the unchanged code.
- *Information (Option 1):* the classified list, built from existing records, for Ops to measure classes D and E and
  to watch the stock fall. It is a reading, not a work queue; Ops calls only class D and E, each with the specific
  missing act.
- *Escalated (Option 4):* whether a paid, Netbox-bound install should have a timed end and a CSP hand-back before the
  14-day cap — it needs a decision on what happens to the bound Netbox (a `netbox-recovery` design) and one shared
  refund record (ISS-INSTALL-17). Take to a person with Q6 query 4's size.
- *Money:* none moves directly. Class B/C completions start the CSP's install payout sooner (step 6 §2).

**Total cost and shifted burden (Q7).** Option 2: small (a state rule in TAS, one screen order in each app). Option 3:
moderate (a code reissue in the booking service, a button in two apps, turning on a clock that exists, one alert).
Option 1: a query and a simple view. Burden removed: the weekly phone round for classes A–C and the CSP's guessing.
Burden added: the CSP may get a Handshake alert (one more thing to act on, but it is the act that pays it). Passes
12 §2: customers get completed installs counted consistently (1, 2); CSPs get paid sooner for work done (3); nothing
embarrassing to share (4).

**Cases outside the normal path (Q8):**
- *The customer is no longer reachable for a new code* (class C): the Handshake alert stays with the CSP; the
  booking side's auto-verify may already show INSTALLED. The design must not treat that as a Handshake (ISS-INSTALL-10);
  the case stays open and visible in class C. Who handles: the CSP; Ops only reads.
- *Repeated wrong codes after reissue* (guessing): the reissue count needs a limit (setting) and each reissue
  invalidates the old code; implementation settles.
- *An upstream cancel after the Handshake:* with Option 2 the task is already complete; the cancel's effect on the
  connection is unchanged (ISS-INSTALL-11 remains for connection and allocation; the implementation stage confirms
  TAS refuses to cancel a completed task).
- *Netbox read as unbound at the Handshake* (ISS-INSTALL-08): the task completes in TAS while the connection goes
  back to REQUESTED; the classified list must show it as a separate fault, not as installed.
- *Class D past the 14-day cap:* the cap cancels and refunds as today; the bound Netbox stays at the home with no
  pickup (netbox-recovery core §8). Named, not solved, here: escalated.
- *A CSP that never finishes after the bind on purpose* (to avoid a failure count): visible in class D by CSP; a
  weekly pattern, not a single event (12 §5 P6).

**Issues it touches and how it avoids leaning on them (Q5):** never uses "any code passes" (ISS-INSTALL-10) or the
fixed code (ISS-INSTALL-09); classifies by TAS state, Netbox custody and Handshake, not Booking status
(ISS-INSTALL-04, -08); adds no refund door (ISS-INSTALL-17); does not rely on Connection: ACTIVE after the Handshake
(ISS-INSTALL-08).

### Known and assumed (Q9)

- **Known (folder):** no clock and no CSP exit exist past the bind; the task closes on a rating; the lock has no way
  out; the auto-verify is not heard by TAS.
- **The assumption that could overturn it:** that the aged open stock is mostly **classes A–C** (post-Handshake or at
  the Handshake). If it is mostly **class D** (paid, bound, not finished) or **class E** (deadline not firing), Options
  2–3 barely move it, and the real work is the escalated Option 4 or a deadline that is misconfigured in production.
- **Queries to test it:** Q6 query 1 (class mix of tasks open past date + 72 hours); for class E, compare each task's
  live deadline anchor with its date (CSP date changes, automatic re-dates) and check whether the deadline job ran;
  for class B/C, the share where the booking side already reads INSTALLED; for "every CSP says happening", the share
  of called tasks in class A (where the CSP app itself says complete).

### Questions for a person, and for the implementation stage

- Person: approve "complete at the Handshake" (a change to what TAS's completion means). Decide Option 4's question:
  should a paid, bound install have a timed end before the 14-day cap, and who recovers the bound Netbox?
- Person: where does the Ops list come from today, and which states does it call "under way"? (Not in the folder.)
- Implementation: what TAS's existing resend does to the code and tries; whether the booking service can issue a new
  code; whether TAS refuses an upstream cancel of a completed task; the live install deadline and whether it fires.

### FACTS RELIED ON

1. The install deadline cancels only while the connection-info step is not done; 72 hours after the end of the date
   or after creation; a second Handshake clock is off — lifecycles, Measures and clocks (Install deadline);
   lifecycles, Install task CANCELLED_BY_UPSTREAM row; step 3 §3.
2. Failure reports are refused from INSTALLATION_IN_PROGRESS_POST_FEE on — step 5 §3; lifecycles, Install task
   INSTALLATION_REPORTED_FAILED row.
3. RATING_PENDING has no timer; the CSP app shows "installation complete" and offers no action — step 6 §1, §2;
   actions, CSP owner: do the install itself; lifecycles, Install task RATING_PENDING meaning.
4. At the Handshake the connection goes ACTIVE, the Netbox DEPLOYED, Quality OS's outcome is written and the payout
   chain starts; the task closes only at the rating — step 6 §2; lifecycles, Install task rows.
5. Three wrong codes lock the task; no app sends the resend; the install deadline no longer applies — step 6 §2;
   actions, Technician: enter the Handshake code.
6. The booking side's 24-hour auto-verify writes INSTALLED and TAS never hears; any code passes after it — step 6 §2;
   ISS-INSTALL-10 in step 6 §6.
7. The rating and optical-power check's result is read by nothing — step 6 §3, §4.
8. Arrival is the Technician's word; apps move on even if TAS refused — step 4 §3.
9. A task's date and deadline move with CSP date changes and automatic re-dates — step 3 §2, §3; lifecycles, Measures
   and clocks.
10. The 14-day cap cancels mid-install with a full refund while Booking status is below NETBOX_CONFIGURED — lifecycles,
    Customer booking state → CANCELLED_REFUND_INITIATED row; step 7 §2 business branches.
11. Booking status reaches NETBOX_CONFIGURED at the speed test (first plan) — lifecycles, Booking status;
    step 5 §2.
12. No Wiom Hub screen lists open installs across CSPs; Installation Journey is by mobile number — actions, Wiom CX
    team and Wiom staff sections.
13. The Wiom Ops team appears in this folder only for the ISP renewal photo review — core §2.
14. The red card is computed from the date only; the Handshake badge fires at 4 hours — lifecycles, Install badge;
    Measures and clocks.
15. An upstream cancel can close a RATING_PENDING task — step 6 §2; ISS-INSTALL-11.
16. A connection ended before install looks like a closing with no Netbox to recover in `netbox-recovery` —
    netbox-recovery core §8.

### Files read for P2

- Same address-to-install core, actions, lifecycles and global files as P1.
- Router steps: row "Technician late, or the day passed with no one" (steps 4, 3, already read for P1); row "Customer
  paid on install day but the Technician's screen still waits" (`steps/05-on-site-setup.md`); row "The Handshake
  code … locked out" (`steps/06-handshake-and-completion.md`); `steps/07-failure-and-cancellation.md` (read for P1)
  for the 14-day cap and refund doors.
- Sibling: `netbox-recovery/00-core.md` §8 hand-offs only (grep of the hand-off rows), for the gap "what happens to a
  bound, undeployed Netbox if a post-bind install ends" (Option 4).

---

## P3. Customer asked for ₹300 "customer security deposit" on install day after paying a booking fee

### Checking the reporter's claims first

The answer depends on the booking's **group**, which decides what is paid at booking and on install day
(booking-fee-to-address step 1 §3, groups table; address-to-install step 5 §2 business branches; terminology file
rows "deposit group", "pay-at-install groups"):

| Group | Paid at booking | Owed on install day | What the customer was told before | What the Technician's app says |
|---|---|---|---|---|
| Deposit group (and legacy C–F, G, H) | Booking fee | **Customer security deposit**, amount set on the booking from the location's deposit config | Plain payment page at checkout (no itemisation); later a chat card after the address with the date, the booking fee, the deposit amount and the extra internet days; booking details show the deposit (booking-fee-to-address actions, pay the booking fee; save the address; view the booking details) | "the customer pays only the ₹300 security fee"; after the identity step, the task's deposit amount (₹300 when the booking had none) |
| Pay-at-install groups (the compiled default for new bookings) | Booking fee | **Their first plan**, as an installation payment; **no deposit** | Itemised checkout: deposit at ₹0 and "On install day you pay only for the recharge you pick" (booking-fee-to-address actions, pay the booking fee) | The same fixed "₹300 security fee; no other payment is permitted" copy (actions, Technician: confirm arrival; wait for the customer's payment) |
| Plan-at-booking group | Its first plan (fee at 0) | **Nothing**; TAS stamps the install-day payment paid at creation and both apps skip the payment pages | Plain payment page | The arrival page still says "₹300 security fee"; the payment page is skipped (step 5 §2) |

| Claim | What the folder says | Verdict |
|---|---|---|
| "I already paid a booking fee… now ₹300 more" | For the deposit group, a second, install-day payment is the design: booking fee at booking, customer security deposit on install day (booking-fee-to-address step 1 §3). For the other live groups the deposit is not owed | **Right for the deposit group; wrong for the others**, and the customer cannot tell which from what the Technician says |
| "The Technician is asking me to pay" | The Technician collects no cash; the customer pays in the customer app through the legacy payment service; the Technician's app waits until TAS hears the payment landed (step 5 §2 action 2; core §7 item 5). The Technician's app shows a fixed ₹300 "security fee" whatever the group (actions, Technician: confirm arrival, "The ₹300 and 'no other payment' are app copy, whatever the group") | **Right that he asks; the amount and the kind of payment he names come from fixed app copy, not from this booking** |
| "He won't go any further until I pay" | True by rule for the deposit and pay-at-install groups: TAS refuses the ISP account step until Install deposit reads PAID (step 5 §3 "No payment, no setup") | **Right** — the Technician is not bluffing; his app will not let him continue |
| "Something went wrong with the fee I already paid" | The booking fee and the install-day payment are separate legs on the same booking (lifecycles, Booking payment status: BOOKING_AMOUNT_VERIFIED is the booking payment; INSTALLATION_PAYMENT_RECEIVED is the install-day payment) | **No**, in the normal case; the booking fee is not being re-charged |
| "Being made to pay twice for the same connection" | The deposit is not the booking fee and is refunded at a later exit, less a pickup charge (none on self-drop) and any late fee (netbox-recovery core §1–2), or on a failed install (step 7). But real double-charge risks exist on this screen: a pending payment shown as failed with a retry (ISS-INSTALL-16) | **Not the same charge; a real double-charge risk exists only if the payment screen says "failed" and they retry** |

### Q1. Where does this problem live?

- **Step:** step 5, on-site setup and the install-day payment, at Install task: FEE_COLLECTION_PENDING (step 5 §1–2).
  Its origin is upstream in `booking-fee-to-address` step 1 (what the group and checkout told the customer) — a hand-off
  in core §8 ("In booking-fee-to-address: the booking with its group, deposit amount…").
- **Actors and actions:** Technician's app: confirm arrival (the "₹300 only" page), capture Aadhaar, wait for the
  customer's payment; Customer app: pay the deposit or installation payment (actions, Technician and Customer).
- **Records:** Install deposit: NOT_APPLICABLE → PENDING (TAS); Booking payment status: BOOKING_AMOUNT_VERIFIED →
  INSTALLATION_PAYMENT_RECEIVED (booking service) (lifecycles, Install deposit; Booking payment status).

### Q2. Why does it happen?

1. **The Technician is the one who speaks the price, and his words are fixed copy.** "A fixed ₹300 on the
   pay-as-you-go and payment pages; the task's deposit amount (₹300 when the booking had none)… The CSP: no amount.
   Nobody sees the booking's recorded amount" (step 5 §3 "What each person sees about money"). So for two of the
   three live groups, what he says is wrong, and for the deposit group the ₹300 may not be the booking's amount.
2. **The customer hears about the install-day payment from Wiom once, in passing, or is told the opposite.** The
   deposit group's checkout does not itemise it; the deposit amount appears in a chat card after the address and on
   the booking details page; the pay-at-install checkout says deposit ₹0 (booking-fee-to-address actions). Nothing in
   the folder sends a reminder of the install-day payment before the visit (step 4's Technician-assigned message names
   the Technician; its wording is UNKNOWN: core §9).
3. **The payment blocks the setup at the moment the Technician is standing there** (step 5 §3; core §7 item 5), so the
   customer must decide under pressure, in front of him (core §7 item 4: "the booking group sets the install-day
   money").
4. **The customer's bill shows amounts the phone holds**, not the server's (actions, Customer: pay the deposit or
   installation payment; ISS-BOOKING-04 in step 5 §6). Three sources of "what is owed" exist: the checkout, the phone's
   bill, and the Technician's copy; none is the booking's recorded amount.
5. **The refund rule is explained only on the bill's refund note** (actions, Customer: pay, "the deposit line with
   its refund note"), and the refund happens months later in another workflow (netbox-recovery core §1).

### Q3. What can change, and what can't?

- **Hard limits:** cash-flow fit leads (00-Company §5 test 1). Any option that moves the deposit earlier (to booking)
  raises the entry payment before any value is delivered: it strains test 1 and must be escalated, not decided.
  The structural boundary: the CSP never collects or quotes price (00-Company §7; 12 §5 P3 *Price is set centrally*:
  "A design must never require a CSP to quote, explain or defend a price"; 13-Persona §6 item 5). Today's design
  breaks P3: the Technician's app makes him quote ₹300.
- **Settled positions:** the customer belongs to Wiom; Wiom holds pricing and payment (02-Tradeoffs §2). Whether a
  deposit exists at all is a group decision set by product (booking-fee-to-address step 1 §4 group weights); this
  answer does not reopen it.
- **Customer principles (11 §9):** C1 *One fact, one owner* — the amount owed on install day has three versions; the
  booking record should own it and every screen read it. P7 *Value is never silently absorbed* — the deposit must be
  shown with its real refund rule, not "fully refundable".
- **CSP principles (12 §11):** gate test 4 *Standing* and S1 (the Technician must not be left defending a charge to a
  frightened family); F1 (never need a CSP to explain to win a connection).

### Q4. What else moves if I change it?

- `booking-fee-to-address` owns the checkout and the booking groups (core §8 "In" row; sibling core §8 "Out
  address-to-install"): copy changes at checkout are that folder's.
- The message orchestrator's templates (wording outside the code: core §9) for any pre-visit message.
- The CSP gateway's constants (extra internet days 14 or 2) and the Technician's app fixed copy (step 5 §4 levers).
- The customer app's bill (amounts from the phone) and the booking service's stored deposit amount, which is copied to
  the customer backend at account creation and read later by `netbox-recovery`'s refund (step 5 §3; core §8 "Out
  netbox-recovery").
- `netbox-recovery`: the refund rule we describe to the customer must match its rules (refunded at exit by UPI ID,
  less a pickup charge unless self-dropped, less any late fee; lost by recharging first) — netbox-recovery core §1–2.
  Effects inside that folder beyond its core are **unchecked**.
- No change to TAS's "no payment, no setup" rule, Install deposit, or Booking payment status transitions.

### Q5. What's already broken or unknown nearby?

- ISS-INSTALL-16 (step 5 §6): pending shown as failed with a retry, so a retry can charge twice. The recommendation
  must not tell the customer "if it fails, pay again"; it must say "if it says pending or failed, do not pay again;
  wait".
- ISS-INSTALL-14 (step 5 §6): a deposit from a customer-slot group is taken and recorded nowhere.
- ISS-BOOKING-04 (step 5 §6): purpose and amount come from the app. The amount shown must come from the server.
- ISS-INSTALL-13 (step 7 §6): deposit refunds recorded but not sent on a partial refund; must not promise "refunded in
  full on any cancel".
- Paid before the CSP's first act: the payment is dropped and the Technician's screen waits on a paid customer
  (step 5 §2). A customer told to pay early could fall into this.
- Unknowns: live group weights (core §9); the deposit amount per location in prod (step 5 §4); the chat wording
  (core §9).

### Q6. How would we know it worked?

Queries (booking service, payment service, customer chat, Trustline, TAS):
1. Install-day payments per booking by group: count of install-day payment attempts per booking (two or more within
   30 minutes = possible double charge), before and after.
2. Customer chat messages and Trustline calls on install day containing deposit, "pay again", "₹300", "twice",
   by group.
3. Time from FEE_COLLECTION_PENDING to Install deposit PAID (customer hesitation at the door), by group.
4. Installs abandoned at FEE_COLLECTION_PENDING (ended by the deadline or a failure report from that state), by group.
5. Customer cancels on install day after arrival, by group.

### Q7–Q9

In the recommendation and "Known and assumed".

### Q10. Is this the right place to intervene?

The problem shows at the door in step 5 but starts upstream: the customer should know what install day costs before
the Technician arrives, from Wiom, and the Technician should never be the one naming a price. Meadows: **information
flows** (the customer cannot see that the second payment is expected and separate; the Technician sees a number that
is not the booking's) and **rules** (who speaks the price). Removing the install-day payment step by moving the
deposit to booking (Option C) was considered; it strains the cash-flow-fit hard limit.

### Options

**Option A — One amount, from the booking, on every screen (information flow at the door).** The customer app's bill
and the Technician's app read the install-day amount and its kind (customer security deposit / first plan / nothing)
from the booking record, not from the phone or a fixed constant. The Technician's pages stop saying "₹300 security
fee" and say "The customer's Wiom app shows what to pay; never take cash". Fixes the wrong words for two groups; the
customer still hears of it at the door.

**Option B — Tell the customer before the day, in Wiom's voice (information flow, earlier in the journey).** At
checkout for the deposit group, itemise what is paid now and what on install day, with the deposit's refund rule; at
the Technician-assigned message, repeat: "On install day you will pay ₹X customer security deposit in the Wiom app.
This is not the booking fee. It comes back when you return the Netbox, as the app explains." Pay-at-install groups get
the matching line for their first plan; the plan-at-booking group gets "nothing to pay on install day".

**Option C — Remove the install-day payment step: take the deposit at booking (removes a step).** The deposit group
pays booking fee plus deposit at checkout, as the plan-at-booking group already pays its first plan at booking; the
install visit has no payment gate, the Technician never waits and never mentions money. Costs: a larger payment
before any CSP has accepted (cash-flow fit, hard limit, 00-Company §5), more money exposed to the many refund doors
(ISS-INSTALL-17, ISS-BOOKING-18) when installs fail. Escalate, do not decide.

**Option D — Drop the deposit for new bookings (different place: the group weights).** Move all new bookings to the
zero-deposit live groups (a remote-config change: booking-fee-to-address step 1 §4). Removes the question entirely,
but removes the deposit that `netbox-recovery` uses against Netbox loss; a commercial decision for a person.

### Recommendation: Options A + B

**Changes:**
- *Information flow and rule (who speaks the price):* the booking record owns the install-day amount and kind; the
  customer app's bill reads it from the server; the Technician's app shows the kind and the server amount at most,
  never a fixed ₹300, and its copy says payment happens only in the customer's Wiom app. The Technician never has to
  explain or defend a price (12 P3).
- *Earlier information:* the customer hears from Wiom, at checkout (deposit group) and again with the Technician's
  name before the visit, exactly what install day costs for their group, that it is separate from the booking fee,
  and the real refund rule (from `netbox-recovery`, not "fully refundable").
- *On the payment page:* when the app shows pending or failed, it tells the customer not to pay again and that a
  debited amount is checked (guarding ISS-INSTALL-16, without promising a refund the code does not make).
- *States and money:* none change. The deposit amount, groups, TAS's payment gate and refunds stay as they are.
- *Who does what:* Wiom tells the customer; the customer pays in the app; the Technician waits. The CSP is unchanged.

**Total cost and shifted burden (Q7).** Low: copy and a server-read amount in two apps, a checkout itemisation (in
`booking-fee-to-address`), two message templates. Removes Technician arguments at the door and Trustline and chat
contacts. No person added. Passes 12 §2: consistent customer experience across CSPs (tests 1, 2); standing restored
(4). Cash-flow fit unchanged (no payment moved).

**Cases outside the normal path (Q8):**
- *Customer refuses to pay on the day:* unchanged — the setup stays blocked; the CSP can report it cannot be done
  until payment lands, or the deadline ends it (step 5 §2 "The customer does not pay"). The customer was told in
  advance, so a refusal is informed.
- *Customer paid before the CSP's first act* (dropped payment): the Technician's screen waits on a paid customer
  (step 5 §2). The new pre-visit message must not invite paying early; implementation confirms no pay button is
  offered before the CSP's first act.
- *Payment pending or app says failed:* customer told not to retry; double charges still possible from the payment
  service's side (UNKNOWN whether it refuses duplicates: core §9).
- *Customer-slot groups' deposit recorded nowhere* (ISS-INSTALL-14): unchanged; this design must not route those
  bookings to a deposit bill.
- *Deposit amount differs from ₹300 by location:* the server amount shows; no fixed figure anywhere.
- *A Technician asks for cash anyway:* the customer has been told payment happens only in the app; a cash ask is a
  breach that stops immediately (12 §8 settled question on cash), a matter for the CSP-side enforcement, not this
  flow.

**What else moves (Q4):** checkout copy (`booking-fee-to-address`), message templates, the Technician's app and CSP
gateway constants, the customer app's bill source. Netbox-recovery's refund rule is quoted, not changed (unchecked
beyond its core).

**Issues it touches and how it avoids leaning on them (Q5):** reads the server amount, not the phone's
(ISS-BOOKING-04); tells customers not to retry a pending payment (ISS-INSTALL-16); does not promise full refunds on
cancel (ISS-INSTALL-13); does not invite early payment (dropped payment before the CSP's first act).

### What to tell this customer now (for the CX team, until the change lands)

Ask the booking's group (Wiom Hub Booking Detail shows the deposit amount: actions, Wiom CX team). Deposit group: the
customer security deposit is a normal, separate install-day payment, made in the Wiom app (never cash), returned when
the Netbox is returned, less any pickup charge or late fee. Pay-at-install group: there is no deposit; what is owed is
the first plan, shown in the app. Plan-at-booking group: nothing is owed. In every group: if the app says pending or
failed, do not pay again.

### Known and assumed (Q9)

- **Known (folder):** the Technician's app shows a fixed ₹300 whatever the group; the setup is blocked until the
  install-day payment lands; the deposit group's second payment is by design; the pay-at-install checkout says deposit
  ₹0.
- **The assumption that could overturn it:** that customers raising this are mostly in the **deposit group** and
  simply were not told clearly. If most are in the **pay-at-install or plan-at-booking groups**, the problem is not
  missing information but the Technician's app telling them to pay a deposit they do not owe — still fixed by Option A,
  but the urgency and the CX answer change, and a check for wrongly taken deposits (ISS-INSTALL-14) becomes the first
  query.
- **Queries to test it:** install-day contacts about a "deposit" or "₹300", by booking group; install-day payments by
  purpose key (deposit vs installation payment) by group, looking for deposit keys on pay-at-install bookings (the
  booking service rewrites them: terminology "installation payment"); deposit amounts per booking against ₹300;
  the live group weights (customer app remote config).

### Questions for a person, and for the implementation stage

- Person: Option C (deposit at booking) and Option D (no deposit) are commercial decisions; neither is recommended.
- Person: the customer-facing words for the deposit's refund rule must match `netbox-recovery`'s current rules.
- Implementation: can the Technician's app and the customer app read the booking's install-day amount from the
  server; what the Technician-assigned message says today; whether the pending page can stop offering a retry.

### FACTS RELIED ON

1. Groups and what each pays at booking and on install day — booking-fee-to-address step 1 §3 (groups table);
   address-to-install step 5 §2 (business branches by group); terminology file rows "deposit group",
   "pay-at-install groups", "installation payment".
2. The pay-at-install checkout itemises the deposit at ₹0 and says "On install day you pay only for the recharge you
   pick"; deposit and plan-at-booking groups get the plain payment page — booking-fee-to-address actions, Customer
   app: pay the booking fee.
3. The deposit amount appears in the chat card after the address and on booking details — booking-fee-to-address
   actions, save the address; view the booking details.
4. The Technician's app says "the customer pays only the ₹300 security fee; no other payment is permitted" whatever
   the group; after the identity step it shows the task's deposit amount, ₹300 when none — actions, Technician:
   confirm arrival, capture Aadhaar, wait for the customer's payment; step 5 §3.
5. The CSP sees no amount; nobody sees the booking's recorded amount — step 5 §3.
6. The Technician collects no cash; the customer pays in the customer app — step 5 §2 action 2; core §7 item 5.
7. TAS refuses the ISP account step until Install deposit reads PAID — step 5 §3; lifecycles, Install task POST_FEE
   self-transition condition.
8. Plan-at-booking group: Install deposit stamped PAID at creation, payment pages skipped — step 5 §2; lifecycles,
   Install deposit NOT_APPLICABLE → PAID row.
9. The customer's bill shows amounts the phone holds; "Payment successful" without a server check; pending turns to
   failed with a retry (ISS-INSTALL-16) — actions, Customer: pay the deposit or installation payment.
10. A payment before the CSP's first act is dropped — step 5 §2; lifecycles, Install deposit "Stays in step by".
11. The deposit is refunded at a later exit by UPI ID less a pickup charge (none on self-drop) and any late fee, and
    lost by recharging first — netbox-recovery core §1, §2.
12. The deposit amount stored is copied to the customer record at account creation and read by netbox-recovery —
    step 5 §3; core §8.
13. Deposit amount per location from polygon deposit config, no Hub screen — step 5 §4.
14. Wiom Hub Booking Detail shows the deposit amount — actions, Wiom CX team: view the booking detail.
15. Group weights are customer app remote config, default empty, compiled default a pay-at-install family —
    booking-fee-to-address step 1 §3, §4.
16. Customer cancel refunds deposit; partial refunds record but do not send the deposit (ISS-INSTALL-13) — step 7 §3.

### Files read for P3

- Same address-to-install core, actions, lifecycles and global files as P1; terminology file
  `ADDRESS-TO-INSTALL-TERMINOLOGY.md` (grep for deposit and group terms); `00-global-context/Wiom-Operational-Terminology.md`
  (grep for deposit and booking fee).
- Router steps for "Wrong deposit or install-day amount shown, charged or refunded": `steps/05-on-site-setup.md`,
  `steps/07-failure-and-cancellation.md` (both already read).
- Sibling, for the hand-off "booking with its group, deposit amount" (core §8): `booking-fee-to-address/00-core.md`
  (full), `booking-fee-to-address/steps/01-booking-fee-paid.md` (the step its router names for "the group, the price
  or what is paid later is not what the customer expected"), and `booking-fee-to-address/01-actions.md` (grep for
  deposit: the checkout, address and booking-details rows); `steps/02-install-date.md` and `steps/03-address.md`
  only grepped for "deposit" (a few lines), not read.
- Sibling, for the deposit's refund rule: `netbox-recovery/00-core.md` §1–2 and §8 (partial read).
