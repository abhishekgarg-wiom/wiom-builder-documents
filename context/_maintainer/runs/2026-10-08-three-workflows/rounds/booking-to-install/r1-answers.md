# Booking to Install · round 1 answers (solving agent)

Folder: `context/02-workflow-context/booking-to-install/` (cited below as core, actions, lifecycles, step N).
Interdependence context: **not built** (its README says it holds no facts), so every effect across workflows below
is **unchecked** beyond core §8.

Reading order, shared by all three problems: the guide; core in full; the problems; then per problem as listed in
its "Files read" section. Global files read once and used for all three: `00-Wiom-Company-Context.md` (§5 tests,
§7), `02-Wiom-Strategic-Tradeoffs.md`, `10-Wiom-Systems-Thinking.md` (§1–3, information flows, rules, §5–8),
`11-Wiom-Customer-OS-Principles-WIP.md` (§2, §3, §5, binding §9), `12-Wiom-CSP-OS-Principles-WIP.md` (§2–4, P8,
E1–E3, S1–S2, binding §11), `13-CSP-Persona.md`, `14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`.

---

## P1 · Customer: "choose another day" fixed a day I never agreed to

### Router and reading

Rows used (core §5): "The customer's chosen date, or the date page after paying" → Customer, Booking status, Install
task, steps 2, 1; and "A date moved without the other side agreeing" → steps 4, 2. The complaint (the chat *offered*
a date and had a "choose another day" button) only exists on the legacy CSP-proposed path, so step 4 is where it
shows; step 2 is the upstream step and step 1 says which group the booking is in.

Read: actions §Customer (all rows), §CSP owner (propose a date, change the date), §Wiom Ops user (callback row);
lifecycles: Booking status, Customer booking state, Slot confirmation call, Slot callback request, Cancel call
request, Install task, Measures and clocks; steps 4, 2, 1 (sequence diagrams first).
Extra step opened: **step 8**, because the customer's second fear is losing the booking fee and only step 8 says
what each cancel or failure path refunds. Step 5 was read for P2 and used here for the "nobody home" branch.

### Q1 · Where does it live?

- **Step 4, legacy path** (step 4 §2 first diagram). A chat card with a CSP-proposed date and a "choose another
  date" button exists only while Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED (actions, Customer rows
  "confirm the proposed date" and "choose another date"). New bookings pick their own date on a page after paying
  (step 1 §3 groups table; core §1), so this customer holds a **legacy standard booking** or an older app build.
- **Actor and action:** Customer, `Customer app: choose another date`. It is "the same accept with the customer's
  date": TAS stores it as the confirmed date and anchors the install deadline on it, without asking the CSP
  (actions, Customer).
- **Records that moved:** Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED (no status
  guard); Install task: AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER → AWAITING_TECHNICIAN_ASSIGNMENT;
  Slot confirmation call: ACTIVE → COMPLETED; any Slot callback request: SCHEDULED → ACCEPTED_FROM_APP
  (lifecycles, Booking status row 97; Install task row 524; Slot confirmation call; Slot callback request).
- **What was missing afterwards:** any customer action to change a confirmed date. TAS's "customer reschedule"
  transition (AWAITING_CUSTOMER_SLOT_CONFIRMATION → AWAITING_SLOT_PROPOSAL) has no caller (lifecycles, Install task);
  the cancel reason "unavailable date" opens a dialog that only closes (actions, Customer "cancel the booking");
  call requests and callback requests are worked by nobody (lifecycles, Cancel call request, Slot callback request);
  Wiom Hub has no change-date screen (actions, Wiom Ops user, last row).

### Q2 · Why does it happen?

The reporter's belief ("I tapped choose another day and it fixed a day I never agreed to") is consistent with the
folder, which offers four mechanisms. The folder does not say which one fired for this customer:

1. **The accept carries a date the customer may not have chosen.** "Confirm" sends "the date stored on the phone";
   "choose another date" is the same accept with the customer's date; the booking service applies it with no status
   guard (actions, Customer; lifecycles, Booking status row 97). Nothing in the folder checks that the date came from
   a pick on the page. *That the page can be skipped or send a stale date is my inference; the implementation stage
   must confirm it in code.*
2. **Two copies of the date.** TAS owns the confirmed date; the booking service keeps its own copy, and "a breach
   moves only the booking's" (step 4 §3, first bullet). At the end of an unanswered proposal day the booking service
   moves its stored date one day on and sends a breach message "with a new promised date" (lifecycles, Booking status
   row 99; Customer booking state, breach rows). So the customer can be told a day the CSP side does not hold.
3. **Dates move without the customer.** TAS moves a past date on automatically, at most twice, with a 16:00 same-day
   cutoff (step 4 §2 branches; §4 levers); the CSP can move a confirmed date once (actions, CSP owner "change the
   date"). Neither path is shown as asking the customer.
4. **The CSP can only offer today or tomorrow, at a fixed noon** (actions, CSP owner "propose a date"; step 4 §4).
   A customer who cannot be home on either day is pushed into "choose another date" by design.

Behind all four: core §7.2 (two copies of progress, joined by one-way messages, nothing reconciles) and §7.5 ("the
customer's date wins … on the legacy path nothing confirms an unanswered proposal"). Information: the CSP is told
nothing when the customer moves its date except the changed date on the task (actions, Customer "choose another date";
step 4 §3 "Who is told what").

**The customer's two fears, checked against the folder:**
- *"The Technician will show up when nobody is home."* Plausible. TAS's date is whatever the customer's app last sent
  and the CSP plans from it. If nobody is home: the Technician's app has no failure report (actions, Technician); the
  CSP can report it cannot be done → Install task: → INSTALLATION_REPORTED_FAILED, Connection: PENDING_INSTALL →
  REQUESTED and a reroute to another CSP, which the customer is not told about (step 8 §2, §3). The fourth failure ends
  the booking (lifecycles, Measures and clocks, install tries). With no arrival, the breach timer sends the customer
  another "new promised date" (step 5 §2 branches) and the 72-hour install deadline cancels and reroutes (step 8
  branches table).
- *"I've lost my booking fee."* **Not true by the code**, but the customer is told otherwise. A customer cancel at a
  serviceable location refunds the booking fee in full; the 14-day cap and other system paths refund in full; only a
  Wiom-side cancel keeps ₹15 (code default) (step 8 branches table, §3). However, the cancel screen warns "₹X will not
  be refunded", and no screen shows a refund amount, date or status (actions, Customer "cancel the booking"; step 8 §3).
  A legacy standard booking that paid "last week" is about a week from the 14-day cap, which cancels and refunds even
  an install under way (step 8 branches; lifecycles, Measures and clocks).

### Q3 · What can change, and what can't?

- **Hard limits** (company context §5): cash-flow fit and platform hold for every option below; none adds a charge.
  A fee for changing a date would strain cash-flow fit and is excluded. The CSP does not own the customer, so the date
  stays a Wiom–customer commitment that the CSP is told about, not one the CSP negotiates (company context §7).
- **Settled positions:** automation over headcount (tradeoffs §9) rules out fixing this by re-enabling Wiom Hub's
  callback screen and staffing it; customer belongs to Wiom (§2).
- **Customer principles (binding §9):** the decision turns on **C1 one fact, one owner** (TAS owns the confirmed
  date; the booking service's copy must not tell the customer a different day) and **P4 cooperation matters more than
  completion** (a customer who answered must not end up worse off). Per §9.3, changing which system owns the install
  date counts as changing a kind of truth: name it and take it to a person.
- **CSP gate (binding §11):** test 4 (standing) and E1 (no changes out of the blue): a customer move must reach the
  CSP as a visible, explained change, and S1 says the Technician must not be left standing at an empty home.

### Q4 · What else moves if the date changes?

The install deadline and badge timers anchor on TAS's confirmed date (lifecycles, Install task row 518/526; step 4
§3); the booking service's breach timers and slot-day check-ins read its own copy (lifecycles, Measures and clocks);
Quality OS's on-time outcome depends on the date (step 4 §5 "Depends on it"); the CSP's one date change is counted
per confirmed date (actions, CSP owner "change the date"); IVR calls and callback requests close on an accept
(lifecycles, Slot confirmation call). The 14-day cap runs from the first booking payment, not from the date
(lifecycles, Measures and clocks), so any later date can collide with it. Other workflows: `install-slot-scheduling`
shares the date (core §8). Cross-workflow effects otherwise unchecked.

### Q5 · What's already broken or unknown nearby?

Hazards (step 4 §6, step 2 §6): **ISS-BOOKING-07** (IVR's acceptance webhook and the callback update confirm a date
with no proof) and **ISS-BOOKING-03** (accept and proposal messages write over cancelled or later statuses; do not read
CUSTOMER_SLOT_CONFIRMED as a date agreed). Unknowns (step 4 §7; core §9): how many legacy bookings still run this path;
what the IVR call says; how often proposals end unanswered; who answers customers who phone to reschedule.

### Q10 · Is this the right place to intervene?

It shows at step 4's accept but starts upstream: the legacy path exists only because older bookings never got the
customer's date before allocation (step 1 §3; core §4 dashed lines). The live path already has the customer pick from
the server's dates, and TAS already accepts a customer date that arrives after task creation (lifecycles, Install task
row 525; step 3 branch "No date on file"). So the proposal step can be removed rather than improved. Separately, the
missing customer re-pick hurts every group, not only legacy ones: nothing in actions lets any customer move a
confirmed date. Systems-thinking lenses: **information flows** (the customer and the CSP each see a different date
and neither sees the other's move) and **rules** (who may move a date, and how often).

### Options

| # | Option | Where | What changes |
|---|---|---|---|
| A | **Remove the CSP-proposed date** for remaining legacy bookings (removes a step) | Steps 2–4 | A legacy booking without a date gets the same date page the live groups use, before or instead of a CSP proposal; the customer's pick moves Install task: AWAITING_SLOT_PROPOSAL → SLOT_CONFIRMED_BY_CUSTOMER (an existing move). IVR date calls stop. |
| B | **A customer-owned date change** after confirmation (different place: after the date is fixed) | Step 4 main path, step 5 | The customer gets "change my install date" in chat, before arrival, limited in count, from the server's available dates. It moves TAS's confirmed date and deadline the way a CSP change does (no state change), and the CSP's card says "the customer moved the visit to <day>". The "unavailable date" cancel reason opens this instead of a dead dialog. |
| C | **Truthful confirmation**: one date, stated back | Step 4 accept; booking service messages | An accept is taken only with a date the customer picked on the page; the confirmation message states the date TAS now holds; the booking service's breach message stops inventing its own "new promised date" and reads TAS's. |
| D | Widen the CSP's proposal choices (parameter) | Step 4 | Propose more than today or tomorrow, or several dates to pick from. Weak lever: keeps the proposal step and the two copies of the date. |
| E | Re-enable Wiom Hub's callback and change-date screens and staff them | Wiom Hub | A person fixes the date. Fails tradeoffs §9 and adds per-customer manual cost (tradeoffs §5). Rejected. |

### Recommendation: B with C built in; A only if data shows the legacy volume is material

**What changes (rules, states, information, money, who does what):**
- *Rule:* the customer may move their own confirmed install date before arrival, a limited number of times (value to
  be set; no threshold proposed here), to a date the server offers. A customer move does not count against the CSP's
  own one change, and is never treated as a CSP failure or a late install.
- *States:* none new. TAS's confirmed date and install deadline move as they do on a CSP change (actions, CSP owner
  "change the date": "No state change: the date moves and the install deadline re-anchors"); booking-side breach
  timers re-arm on the new date.
- *Information:* one date, owned by TAS. Every customer message about the date (confirmation, breach, check-ins)
  states TAS's date; the CSP's card and feed say the customer moved it and to when; the customer's confirmation
  states the exact day.
- *Accept guard (C):* an accept or change carries a date only from the customer's pick, checked against TAS's live
  task, not against Booking status (ISS-BOOKING-03).
- *Money:* none. No fee for changing a date. The booking fee's refundability is unchanged; the cancel screen's "will not
  be refunded" warning should match what the booking service actually refunds (step 8 §3), as a separate truth fix.
- *Who does what:* the customer self-serves; no Wiom person is added; the CSP replans on a visible notice.

**Q7 · Cost and shifted burden.** Build: a customer chat action, a booking service guard and a message to TAS that
reuses the existing date-change behaviour, and a CSP notice. Medium-small. Running cost: none per customer. Burden
shifts onto the **CSP**, who must replan a visit the customer moved; today it already absorbs unannounced moves
(Q2), so the notice makes an existing burden visible and bounded. It removes wasted Technician visits and the
unworked call and callback requests (both reach nobody today), so the net shifted burden is lower.

**Q8 · Outside the normal case.**
- The new date lands after the **14-day cap**: the cap would cancel and refund a booking the customer just re-dated
  (lifecycles, Measures and clocks). Either the offered dates stop before the cap or the cap moves with a customer
  re-date. That changes what is owed and when, so it goes to a person (customer principles §9.3).
- Re-dating on the day, or after the Technician has left: cut off before arrival (same boundary as the CSP change);
  after that, only the CSP's failure path exists.
- The task was cancelled or rerouted meanwhile: the change must go to the current task; a change aimed at a closed
  task is refused and the customer told.
- Repeated re-dating to stall: the count limit; after it, the cancel path with its existing refund.
- Older app builds that cannot show the action: the chat is server-driven (actions, Customer intro), so it is
  expected to reach them; the implementation stage must confirm for native date pages.
- IVR press-1 or callback confirmations are not the customer's pick (ISS-BOOKING-07): they must not set or move a date
  under this rule.
- What is left for people: nothing routine. A customer who phones still reaches nobody (core §9), which stays an open
  question for Wiom CX.

**Q4 for the recommendation.** Moves TAS's confirmed date and deadline, the booking service's breach timers and
messages, Quality OS's on-time anchor, the CSP's feed and card, and the customer's chat. Touches
`install-slot-scheduling` (core §8); other cross-workflow effects unchecked.

**Q5 · Issues it touches and how it avoids leaning on them.** ISS-BOOKING-03: the change checks TAS's live task, not
Booking status. ISS-BOOKING-07: IVR and callback acceptance stay out of the date-setting rule. Core §7.2 (one-way
messages, no reconciliation): the date's owner is TAS and the booking service reads it, so a lost message cannot
leave the customer believing a different day. That needs a read, not one more push; the implementation stage
decides how.

### Q6 · How would we know it worked?

- Share of installs whose Technician arrived on TAS's confirmed date (on-time, by Quality OS's outcome flag).
- CSP failure reports with a customer-unavailable reason, before and after.
- Cancels whose reason is "unavailable date", and Cancel call requests: REQUESTED per week.
- Customer date changes per booking, and how many installs complete after one.
- Bookings where the date the customer was last told differs from TAS's confirmed date (should reach zero).

### Q9 · Known and assumed

**Known (folder):** the accept takes the customer's date without the CSP; there is no customer re-pick; two copies
of the date exist; the refund rules. **Assumed:** that this customer's unknown date came from the system (stale phone
date, breach-moved booking copy, automatic re-date or a CSP change), not from the customer mis-tapping a date on the
page. **The assumption that could overturn the recommendation:** if most such dates are CSP changes or automatic
re-dates rather than the customer's own accept, the fix belongs in C's information flow and the CSP change rules,
and B adds little. Also: if few legacy bookings remain, A is not worth doing.

Data queries (table and field names to be confirmed by the implementation stage):
1. Legacy volume: count open bookings by group where Booking status in (G2_TRIGGERED, ZERO_PARTNER_INTEREST,
   SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED, SLOT_PROPOSED_DATE_BREACHED), last 30 days of booking payments.
2. Where the date came from: for install tasks that passed AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER,
   compare the proposed date, the date in the booking service's accept, the booking's stored date and TAS's confirmed
   date; split by "same as proposal" / "customer-picked" / "moved by CSP change" / "moved by automatic re-date".
3. Two copies: count bookings where the booking service's stored date ≠ TAS's confirmed date at the start of the
   slot day.
4. Nobody home: INSTALLATION_REPORTED_FAILED by reason, joined to whether the date was a customer-changed one.
5. Unworked asks: Slot callback request: SCHEDULED and Cancel call request: REQUESTED counts by week; cancels with
   reason "unavailable date".
6. Cap collision: bookings whose TAS confirmed date is later than first booking payment + 14 days.

### Questions for a person; what implementation must confirm

- Person: may a customer re-date move the 14-day cap? Who owns the install date (TAS) for every customer message?
  How many date changes may a customer make? Is the cancel screen's "will not be refunded" warning still wanted?
- Implementation: what date "choose another date" actually sends when the page is skipped or closed; whether the
  breach message's "new promised date" ever reaches TAS; whether older builds render a server-driven date action;
  whether the CSP change path can be reused for a customer-initiated move without counting against the CSP.

### FACTS RELIED ON

- Chat date card and "choose another date" exist only on the legacy CSP-proposed path; new bookings pick on a page
  after paying — actions §Customer rows "confirm the proposed date", "choose another date", "pick an install date";
  step 1 §3 groups table; core §1.
- "Choose another date" is the same accept with the customer's date; TAS stores it and anchors the deadline without
  asking the CSP; the CSP is told nothing but the changed date — actions §Customer; step 4 §2 business branches.
- Confirm sends the date stored on the phone — actions §Customer "confirm the proposed date".
- SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED has no status guard — lifecycles, Booking status.
- A breach moves the booking's stored date one day and sends a new promised date; TAS's date is not moved —
  lifecycles, Booking status (SLOT_PROPOSED_DATE_BREACHED row); step 4 §3.
- Automatic re-dates (2, 16:00 cutoff) and the CSP's one change within 3 days — step 4 §2, §4; actions §CSP owner.
- CSP proposals only today or tomorrow, fixed noon — actions §CSP owner "propose a date"; step 4 §4.
- Customer reschedule transition has no caller; auto-confirm is a no-op — lifecycles, Install task; step 4 §3.
- "Unavailable date" cancel reason opens a dialog that only closes — actions §Customer "cancel the booking".
- Nobody works callback or call requests; Wiom Hub cannot change a date — lifecycles, Slot callback request, Cancel
  call request; actions §Wiom Ops user.
- Technician's app has no failure report; CSP failure → reroute, customer not told; fourth failure ends the booking —
  actions §Technician; step 8 §2, §3; lifecycles, Measures and clocks.
- Refunds: customer cancel at a serviceable location refunds the booking fee in full; system paths full; Wiom-side
  cancel keeps ₹15; the app warns the fee will not be refunded; no refund status shown — step 8 branches table, §3;
  actions §Customer.
- 14-day cap from the first booking payment cancels even an install under way — step 8 branches; lifecycles,
  Measures and clocks.
- Install deadline 72 hours from end of slot day — lifecycles, Measures and clocks.
- Hazards ISS-BOOKING-07, ISS-BOOKING-03 — step 4 §6; step 2 §6.

### Files read for P1

Core (all); actions §Customer, §CSP owner, §Wiom Ops user, §Wiom CX user; lifecycles §Booking (status, payment
status, customer booking state, install marker), §Slot confirmation call, §Slot callback request, §Cancel call
request, §Connection, §Allocation, §Install task, §Measures and clocks; steps 1, 2, 4 (router), 8 (extra: refund
fear), 5 (read for P2); terminology file (grep for slot terms); global files listed at the top.

---

## P2 · Admin: a red card, a task handed to a teammate three days ago, and no safe next move

### Router and reading

Rows used (core §5): "An Admin or the owner doing the install themself" → Admin, Install task, steps 5, 6; and
"Technician late, or the day passed with no one" → Technician, Install task, Booking status, steps 5, 4.
Upstream of step 5 is step 3 (step 4 only on the legacy path).

Read: actions §Admin, §CSP owner (all rows), §Technician (open, arrival, payment wait, Handshake); lifecycles: Install
task, Install badge, Install deposit, Booking status, Customer booking state, Connection, Allocation, Measures and
clocks; steps 5, 6 (router), 3 (upstream), 4 (router, read for P1).
Extra steps opened: **step 7**, because a task that sits for three days after the connection-info step is outside the
install deadline, and only step 7 says what holds it there (Handshake lockout, RATING_PENDING with no timer);
**step 8**, because the deadline's cancellation and reroute decide whether the task can still be handed to anyone.

### Q1 · Where does it live?

- **Step 5** (Technician assigned and arrival), with the stall possibly in step 6 or 7 depending on how far the
  teammate got. **Actor:** Admin, who has every CSP owner action (actions §Admin). **Actions:** `CSP app: open a new
  booking` (the Home card) and `CSP app: assign or change the Technician` (actions §CSP owner).
- **Records:** Install task and **Install badge** (TAS), for what the card shows; Booking status and Customer booking
  state (booking service), for what the customer has been told.
- **Checking the Admin's two fears against the folder:**
  - *"Tapping into it will mark the install as mine."* **False for opening.** Opening a card moves nothing (actions
    §CSP owner "open a new booking": no state change). **True only if the Admin picks themself** in the assign sheet:
    the on-site steps appear only to the person named, so a self-assignment is what makes it theirs (actions §CSP
    owner "do the install itself"; step 5 branch "The owner does it"). The card then reads "scheduled (self)" before
    the server answers (actions §CSP owner "assign or change the Technician"). Nothing in the app tells the Admin
    which tap does what.
  - *"The customer already believes nobody is coming."* **Possibly true, and the Admin cannot see it.** If the
    teammate did not confirm arrival by 21:00 on the slot day, the booking service moved Booking status:
    INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED and Customer booking state: →
    BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED and sent the customer a breach message with a new promised date; "the CSP
    is told nothing by the booking service" (step 5 §2 branches; lifecycles, Customer booking state). The 48-hour
    zero-action window also sends delay messages that cannot see a Technician (core §7.9; lifecycles, Customer
    booking state).

### Q2 · Why does it happen?

- **The red colour carries no current fact.** Install badge: NORMAL → URGENT is raised by any of four timers (slot
  proposal 1h, Technician assignment 1h, arrival with fee unpaid 2h, speed test 4h), and "nothing resets it to
  NORMAL"; OVERDUE is never written (lifecycles, Install badge; Measures and clocks). A card can be red from an
  assignment reminder that fired before the hand-over, or from any later step. It says nothing about the home.
- **The CSP app shows no task history or reason.** The CSP sees area, address, date and the card (actions §CSP owner
  "open a new booking"). The moves with reason and actor exist in TAS, but only Wiom Hub's Installation Journey shows
  them (actions §Wiom Ops user). No record names the Admin who acted (actions §Admin).
- **Three days is past where the system acts on its own, depending on the step reached** (lifecycles, Install task;
  Measures and clocks; step 7 §2):
  - before the connection-info step (TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE, PRE_FEE, FEE_COLLECTION_PENDING): the
    72-hour install deadline from the end of the slot day cancels the task (CANCELLED_BY_UPSTREAM), reports an install
    failure and reroutes the connection to another CSP; the cancelled task leaves the CSP app's list (step 8 §3). If
    the card is still there, the deadline may not have passed yet;
  - after it: the deadline no longer applies. A task locked after three wrong Handshake codes stays at
    AWAITING_CUSTOMER_OTP for good (no app sends the resend that unlocks it); RATING_PENDING has no timer and shows
    "installation complete" (step 7 §2 branches; actions §CSP owner "do the install itself").
- **Two copies of the visit.** The customer's breach message changes only the booking service's date; TAS's date and
  the CSP's card stay as they were (step 4 §3; core §7.2). So the customer may expect a day the CSP does not know about.
- **Reassignment itself is permissive.** Changing the Technician is allowed in every non-final state from
  TECHNICIAN_ASSIGNED on, even mid-install; TAS keeps the state, so the next person continues from where the task is
  (lifecycles, Install task TECHNICIAN_ASSIGNED → TECHNICIAN_ASSIGNED; step 5 branches). That is safe for the Admin's
  aim, but the Admin cannot know it.

Systems-thinking lens: **information flows**. The Admin acts against their own interest (freezing instead of
reassigning) because they cannot see the consequence of either action (10-Systems-Thinking §4, "Reach for it when").

### Q3 · What can change, and what can't?

- Hard limits (company context §5): none in tension; no option touches price, payment or who owns the customer.
- CSP principles, binding §11: all four gate tests run. The ones under pressure are **test 4 (standing)** and
  **S1 never left looking small**: the CSP cannot answer a customer who was told nobody is coming. Also **E3 less to
  keep track of** and **P8 they see their own work** (enough to correct themselves; not customer names or payment data).
  §11.4: a design that needs someone's judgement at run time is a wrong rule, so "ask Wiom support what happened"
  is not an answer.
- CSP persona binding §6: comprehension is the floor; **never show an affordance he cannot use**; the Admin's
  texture is provisional (persona §4 evidence note), so the design should serve the owner-operator shape too.
- Customer principles: **C3 states say what is true now** applies directly to a latched badge.

### Q4 · What else moves if I change it?

Reassigning sends the booking service a reassign message (lifecycles, Install task); the Technician-assigned message
can move Booking status back to INSTALLATION_ROHIT_ASSIGNED and re-arm the no-arrival breach timer, and the customer
gets a chat message naming the Technician with a masked-calling link (lifecycles, Booking status row 101; step 5 §2).
Install deadline, badge timers and Quality OS's on-time flag hang on the task's date (step 4 §5). A failure report
instead reroutes the connection away from this CSP and counts towards the four-failure limit (step 8). Hand-offs:
`install-task-lifecycle`, `technician-job-execution`, `task-delegation` (core §8; step 5 §5). Cross-workflow
effects otherwise unchecked: the same badge mechanism appears in pickup and service tasks (step 3 §5 precedent),
so a change to it reaches them.

### Q5 · What's already broken or unknown nearby?

ISS-BOOKING-08 (the named member is not checked against the CSP; do not rely on the named Technician as proof of who
did the work; step 5 §6). ISS-BOOKING-03 (Technician-assigned and arrival messages write over a cancelled booking;
step 5 §6). ISS-BOOKING-23 (the Installation Journey reads a CSP gateway route that needs no sign-in; actions §Wiom Ops
user) — must not be reused to show history in the CSP app. ISS-BOOKING-13/14 (Handshake code weaknesses; step 7 §6).
Unknowns: how often CSPs name themselves (step 5 §7); how many installs stay at RATING_PENDING or locked (step 7 §7).

### Q10 · Is this the right place to intervene?

The symptom is on the Home card, but it comes from upstream: TAS's latched badge (a rule) and the booking service's
customer messages, which never reach the CSP side (information). A step can be removed: a separate badge field that
must then be explained is not needed if the card's urgency comes from the task's current state and how long it has sat
there. A different place in the journey is the customer side: the "new promised date" the booking service invents on a
breach (shared root with P1). The stall itself (lockout, no rating timer) sits in step 7, downstream of where the
Admin sees it.

### Options

| # | Option | Where | What changes |
|---|---|---|---|
| A | **Retire the latched badge** (removes a step): card urgency and its one-line label come from the task's current state, time in that state and its last move (who, when) | TAS → CSP app card | Install badge stops being a separate stored truth; red means "this task has sat in <state> for <time>". |
| B | **A safe hand-over** | CSP app assign sheet | Opening a task is visibly read-only; "Send someone else" (team members) is separate from "Do it myself"; before confirming, the sheet says where the task stands and that the new person continues from there; nothing reads as done before the server answers. |
| C | **Show what the customer was told** (different place: booking service → CSP side) | Booking service, TAS, CSP card | The booking service's breach and delay messages carry TAS's date, and the CSP card shows "customer told: visit missed, new day <date>". Needs a new cross-system message, or the P1 "one date owner" change. |
| D | **Close the stalls the deadline misses** | Step 7 rules | A Handshake resend from the apps after a lockout; a timer on RATING_PENDING. Addresses one cause of a 3-day stall, not the Admin's blindness. |
| E | Admin phones Wiom support to read the Installation Journey | Wiom Hub | Manual, per-case; fails §11.4 and tradeoffs §9. Rejected. |

### Recommendation: A and B together; C next, alongside P1's single-date change; D if data shows lockouts drive stalls

**What changes:**
- *Information (A):* the card states the task's current step in plain words, how long it has been there, and who
  last moved it and when (TAS already stores moves with reason and actor). Red is derived from "sat too long in this
  state" (the per-state limits are parameters, not set here), and clears when the state moves. If the task has been
  cancelled or moved to another CSP, the card says so rather than vanishing.
- *Rules (B):* open = read; "Send someone else" lists the CSP's active members; "Do it myself" is a separate,
  named choice; the confirmation states "<name> will continue from <step>; <old name> will no longer see it; the
  customer will be told who is coming". Optimistic display ("scheduled (self)") is removed.
- *States:* none new. Install badge becomes derived (or is dropped); reassignment uses the existing TECHNICIAN_ASSIGNED
  → TECHNICIAN_ASSIGNED move.
- *Money:* none.
- *Who does what:* the Admin decides from the card alone; no Wiom person is involved.

**Q7 · Cost and shifted burden.** TAS: derive urgency from state and time; expose the last move to the CSP gateway
(not through the open Installation Journey route). CSP app: card and sheet changes; old builds keep the old card until
updated. Medium. It removes the Admin's need to call anyone and shifts no work onto customers or Wiom staff. Pickup and
service tasks use the same badge mechanism (step 3 §5), so they are either changed too or deliberately left alone.

**Q8 · Outside the normal case.**
- The task was already cancelled by the deadline and rerouted: the card says "moved to another CSP on <date>" and
  offers nothing to reassign (persona §6.3: absent, not disabled).
- Mid-install with the customer security deposit paid: reassignment continues the same task; failure reports are
  refused once paid (step 6 §3), so the card must not offer one.
- Locked after three wrong codes, or RATING_PENDING: reassigning does not unlock or close it; the card must say so
  plainly. The unlock itself is D, or a question for a person.
- The teammate left the CSP or is inactive: the list holds active members only (actions §CSP owner); the old
  assignee's app may still show the task as new (actions §Technician "open a named install") — implementation to
  confirm that a reassign removes it.
- Two Admins acting at once: TAS's "must change the assignee" condition; last write wins — confirm in code.
- Accidental self-assignment: allow a change straight back, with the same confirmation.
- What is left for people: the lockout case, until D exists.

**Q4 for the recommendation.** Moves only the CSP-side view and the reassign flow; the reassign still sends the booking
service a Technician-assigned message, so the customer hears a new name. Badge timers' consumers (attention framework
feed and pushes, core §3) need checking; cross-workflow effects through the shared badge are unchecked.

**Q5 · How it avoids leaning on known issues.** It shows the named Technician as "who the task is with", never as
proof of who did the work (ISS-BOOKING-08); it does not use the booking service's statuses as live (ISS-BOOKING-03);
it does not extend the unauthenticated Installation Journey route (ISS-BOOKING-23).

### Q6 · How would we know it worked?

- Time from a task's last move to the next reassignment or move, for tasks idle more than a day.
- Count of tasks cancelled by the install deadline that had been reassigned or self-assigned in their last day.
- Self-assignments followed by a change back within a short window (wrong-tap rate).
- Share of red cards whose task has moved in the last few hours (should fall to zero once the badge is derived).
- CSP support contacts about "what happened to this install" (if such a channel is recorded).

### Q9 · Known and assumed

**Known (folder):** opening moves nothing; self-assignment is what makes the install the Admin's; reassignment is
allowed mid-install and keeps the state; the badge never resets; the customer gets breach messages the CSP never sees.
**Assumed:** that the stall is visible information the Admin lacks, not a task already gone (deadline) or locked
(Handshake). **The assumption that could overturn it:** if most three-day-old red cards are locked or RATING_PENDING
tasks, A and B make the problem visible but do not fix it, and D becomes the main recommendation.

Data queries (names to be confirmed):
1. For install tasks with Install badge: URGENT and no move for 48 hours or more, count by current state and by which
   timer raised the badge (TECHNICIAN_ASSIGNMENT_URGENT, ARRIVED_AT_SITE_URGENT, HAPPY_CODE_SUBMIT_URGENT,
   SLOT_PROPOSAL_URGENT).
2. Of those, how many are AWAITING_CUSTOMER_OTP with the try count at the limit, or RATING_PENDING.
3. TECHNICIAN_ASSIGNED → TECHNICIAN_ASSIGNED moves per task, and the task's outcome within 72 hours.
4. Bookings at ROHIT_ASSIGNED_BUT_SLOT_BREACHED or with a delay message sent while the TAS task was ARRIVED_AT_SITE or
   later (customer told nobody is coming while someone was there).
5. Self-assignments (assignee = CSP owner or Admin account) and how often they are changed back.

### Questions for a person; what implementation must confirm

- Person: should a locked Handshake be unlockable by the CSP, and how (D)? Should the CSP see what the customer was
  told about their own task (C), given P8 "they see their own work"?
- Implementation: what the CSP app card shows today for each install state; whether a reassign removes the task from
  the old assignee's app; whether badge timers drive attention-framework pushes; whether the CSP app shows cancelled
  tasks at all.

### FACTS RELIED ON

- Admin has every owner action; no record names the Admin — actions §Admin.
- Opening a booking moves nothing; card shows area, address, date — actions §CSP owner "open a new booking".
- Assign or change: allowed from TECHNICIAN_ASSIGNED onward, even mid-install; card shows "scheduled (self)" or "sent to a
  member" before the server answers; list is all active members; member not checked (ISS-BOOKING-08) — actions §CSP
  owner; lifecycles, Install task; step 5 §3.
- On-site steps only for the person named; self-assignment makes the owner the doer — actions §CSP owner "do the install
  itself"; step 5 branches.
- Install badge raised by four timers (1h, 1h, 2h, 4h), never reset, OVERDUE never written — lifecycles, Install badge;
  Measures and clocks.
- Breach at 21:00 on the slot day with no arrival; customer gets a new promised date; CSP told nothing — step 5 §2
  branches; lifecycles, Booking status, Customer booking state.
- Delay messages cannot see a Technician — core §7.9; lifecycles, Customer booking state.
- Install deadline 72 hours, only before the connection-info step; cancels, reports a failure, reroutes; a cancelled
  install leaves the CSP's list — lifecycles, Install task, Measures and clocks; step 8 §3.
- Handshake lockout after three wrong codes, no app resend; RATING_PENDING has no timer — step 7 §2.
- Moves with reason and actor are visible only in Wiom Hub's Installation Journey, via an unauthenticated route —
  actions §Wiom Ops user (ISS-BOOKING-23).
- Failure reports refused once the deposit is paid — step 6 §3.
- Reassignment sends the booking service a Technician-assigned message; the customer is told the name — lifecycles,
  Install task, Booking status; step 5 §2.

### Files read for P2

Core (all); actions §Admin, §CSP owner, §Technician, §Wiom Ops user; lifecycles §Install task, §Install task status,
§Install deposit, §Install badge, §Booking status, §Customer booking state, §Connection, §Allocation, §Measures and
clocks; steps 5, 6 (router), 3 (upstream), 7 (extra: stalls beyond the deadline), 8 (extra: deadline outcome), 4 (read
for P1); terminology file (badge names); global files listed at the top.

---
