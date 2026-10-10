# Round 2 answers: booking-fee-to-address (solver, 2026-10-10)

Folders: `booking-fee-to-address` (this folder) and `address-to-install` (sibling, frozen copy at cc4b7ad).
Cross-workflow effects: the interdependence context is **not built** (`03-interdependence-context/README.md`), so
every effect across workflows below is checked only against the two folders' hand-off tables and the address-to-install parts
named, and is otherwise **unchecked**.

---

## P1. Customer moving two lanes over after paying the booking fee

### The reporter's claims, checked

| Claim | What the folder says | Verdict |
|---|---|---|
| "I don't know if the chat will let me put in a different address once the fee is paid" | Three doors exist: the chat's "edit address" answer, sent in every state from the address save until the Technician arrives; the booking details page's pencil; the "wrong address" cancel reason, which offers "change address" (booking-fee-to-address `01-actions.md` Customer: change the address; view the booking details; cancel the booking). | Wrong: the app lets them enter a new address. What it does with it is the problem (below). |
| "The fee changes by area, so I'll be told to pay again" | The fee for a location comes from the polygon service at booking (booking-fee-to-address step 01 §3). The change-address path moves no money and asks for none (booking-fee-to-address step 03 §3 "Money. None moves."; `02-lifecycles.md` Booking status row "→ G2_TRIGGERED, location-change route": no money in "Also moves"). | Wrong as a fear: nothing re-prices or charges. But nothing *decides* the fee for the new place either; it silently stays at the old place's fee. |
| "I'll lose what I paid and have to start over" | A customer cancel refunds the booking fee in full (`02-lifecycles.md` Measures: Refund requested on a cancel), though the cancel dialog says "₹{fee} won't be refunded" (booking-fee-to-address step 05 §3). Starting over on the same account inherits the old first-payment time (ISS-BOOKING-76) and a new booking for the same mobile number overwrites the live one (ISS-BOOKING-02). | Half right: the money is not lost, but the app tells them it will be; and "start over" is genuinely hazardous. |

### Q1. Where does this problem live?
- **Step:** booking-fee-to-address step 3 (Address), business branch "The customer changes the address" (`steps/03-address.md` §2), at the
  hand-off of step 4 when a connection request has already gone (`steps/04-connection-request.md` §1).
- **Actor and action:** Customer, `Customer app: change the address` (`01-actions.md` Customer). Reached through the
  chat's "edit address" answer (its button's mode, edit or plain, is UNKNOWN: template content), the booking details
  pencil (`Customer app: view the booking details`, re-runs the save route), or the cancel screen's "wrong address".
- **Records:** `Booking status` (booking service): the location-change route writes `→ G2_TRIGGERED` from VERIFIED,
  ADDRESS_PENDING, CUSTOMER_SLOT_CONFIRMED, CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED,
  ROHIT_ASSIGNED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ARRIVED, UNSERVICEABLE_V2 (`02-lifecycles.md` Booking status,
  transition table). `Connection` (Connection Lifecycle OS): REQUESTED or PENDING_INSTALL, created from the old
  location and its zone (`02-lifecycles.md` Connection). The install task (TAS) in address-to-install.
- **Most likely position of this customer:** every live group pays, picks a date at once, then gives the address
  (booking-fee-to-address core §4, step 02 §1), so a customer "waiting for the installation" almost certainly has a REQUESTED or
  PENDING_INSTALL connection already. The rarer case (paid, dated, no address saved yet) is just a first address
  save and the problem does not arise.

### Q2. Why does it happen?
1. **The address change is a separate route that does not re-run the hand-off.** The location-change route writes
   G2_TRIGGERED over any status, sends "booking confirmed" and "address updated", and sends **no** connection request;
   for a live group the request trigger is latched and stays blocked (booking-fee-to-address step 03 §2 branch; `02-lifecycles.md`
   Booking status row for the location-change route; core §7.3 "The request goes once").
2. **One-way messages, no reconciliation.** The booking service and the CSP platform talk once and nothing reconciles
   them (booking-fee-to-address core §1, `02-lifecycles.md` Connection "Stays in step with the booking by"). There is no "address
   changed" message to Connection Lifecycle OS or to TAS (booking-fee-to-address core §3 systems map: the only arrows to CL are
   "connection request, cancellation").
3. **The zone and the CSP were fixed by the old location.** The connection request carries the location and the
   ranked CSP list from booking time; Connection Lifecycle OS resolves the zone once (booking-fee-to-address step 04 §2–3; address-to-install step 01
   §2). A new location two lanes over may sit in the same zone or not; nothing asks.
4. **No coverage check after payment.** The wrong-address flow's location check calls serviceability and ignores the
   answer (booking-fee-to-address step 03 §3; core §7.4; `01-actions.md` "change the address": "the flow continues at an unserviceable
   location").
5. **The fee is bound once, at booking, and nothing owns it after.** Polygon gives the fee before payment (booking-fee-to-address step 01
   §3); no later step reads it again (step 03 §3, step 04 §3 "Money. None moves.").
6. **What the customer is told is not tied to what happened.** "Booking confirmed" is sent "whatever happened"
   (`01-actions.md` change the address, "Where that differs"); re-saving from booking details resends the
   confirmation card and "finding an engineer" (step 03 §2).
7. **Conflict between folders on what the CSP side sees (must be settled at implementation).** booking-fee-to-address says "After the
   connection request, the CSP side never hears the new address: TAS copied the address when it made the install
   task" (`01-actions.md` change the address; step 03 §2). address-to-install says "The install detail also reads the booking live
   on every open: address, landmark, map pin and the customer's voice note" (address-to-install step 02 §3; address-to-install core §3 arrow "read
   the booking at creation and on each detail open"). If address-to-install is right, the CSP app's detail shows the new text and pin
   while the connection's zone, the allocated CSP and the ranked list still belong to the old location, which is
   worse than a clean "old address": the CSP sees a place it may not cover with no signal that it moved. Whether
   the Technician's app reads live too is not stated in the parts read.

### Q3. What can change, and what can't?
- **Hard limits** (`00-Wiom-Company-Context.md` §5, §7): cash-flow fit leads; asking a customer who is moving house
  to pay again or wait for a refund and re-pay strains it. The CSP must not own the customer: the address change must
  go through Wiom's system, never by the customer phoning the Technician to redirect them. Platform test: neutral
  routing; the new location must be routed by the same rules as any other.
- **Settled positions** (`02-Wiom-Strategic-Tradeoffs.md` §2 "A customer who moves keeps Wiom"; §5 "almost no
  tolerance for per-customer cost": no design that needs a person per move; §9 automation over headcount).
- **Customer principles, binding §9 of `11-...`:** escalate when a change alters what counts as a state or something
  owed. The two the decision turns on: *one fact, one owner* (the address must have one owner and every consumer must
  read it from there, not keep a stale copy) and *value is never silently absorbed* (the fee difference, if any, must
  be decided by a governed rule and recorded, not left to fall out of the code). No thresholds stated.
- **Can change:** the change-address route, the coverage check, the messages, how the CSP side is told. **Can't
  (without a person):** whether the fee is re-priced on a move; that is a pricing rule, and Wiom owns pricing.

### Q4. What else moves if I change it?
- **Booking status** (must stop writing G2_TRIGGERED over later states; ISS-BOOKING-03). Wiom Hub's labels and the
  booking service's routing read it (`02-lifecycles.md` Booking status intro).
- **Connection / Allocation / install task (address-to-install):** a location in a different zone, or outside every zone, means a
  different CSP set; an already-ACCEPTED allocation and a named Technician would have to be released or kept
  (address-to-install step 02 §1–3). Cancelling the connection to re-request is the customer-cancel machinery (Connection: REQUESTED
  → DEACTIVATED or PENDING_INSTALL → PENDING_DEACTIVATION, and "nothing later finishes the deactivation",
  `02-lifecycles.md` Connection), and a decline or failure leaves permanent refusals (address-to-install step 02 §3).
- **Install date:** TAS's copy of the date and the install deadline anchor on the task (address-to-install step 02 §2 action 2);
  a re-request would re-park the date (booking-fee-to-address step 02 §3).
- **Timers:** Customer booking state is per account; any re-booking path inherits the first-payment time
  (ISS-BOOKING-76); the 14-day cap counts from it (`02-lifecycles.md` Clocks).
- **Money:** the fee (polygon), the refund legs if a cancel is used (`02-lifecycles.md` Measures).
- **Other workflows:** none beyond address-to-install for this case (booking-fee-to-address core §8). Unchecked beyond the parts read.

### Q5. What's already broken or unknown nearby?
- ISS-BOOKING-03 (step 03 §6): must not reuse the location-change route or read G2_TRIGGERED as "request sent".
- ISS-BOOKING-69 (step 03 §6, step 04 §6): must not make the address save the last check before a CSP is asked; any
  new send must read the payment record, not Booking status.
- ISS-INSTALL-01 (step 04 §6; address-to-install step 01 §6): Connection Lifecycle OS takes requests and cancellations from any
  caller: must not extend those routes; so an "address change = cancel + new request" design leans on it.
- ISS-BOOKING-76, ISS-BOOKING-02 (step 01 §6; step 05 §6): must not add a re-booking path.
- ISS-BOOKING-18 (step 05 §6): must not add a cancel path without one shared refund record.
- Unknowns: the "edit address" button's mode (step 03 §7); the CSP-side address source (the folder conflict in Q2.7).

### Q10. Is this the right place to intervene?
The symptom shows at step 3's change-address branch, but the cause sits at the step 4 hand-off: a booking that has
crossed to the CSP side has no way to carry a later fact across (core §7.3; address-to-install core §7.2 "two copies of progress").
Two levers fit (`10-Wiom-Systems-Thinking.md` §2): **information flows** (the address change never reaches who
acts, and the customer is told "confirmed" whatever happened) and **rules** (the fee and coverage are decided once
and nothing owns them after a move). Removing the need for the step is possible in part: if every consumer read the
one address from the booking service live (as address-to-install says the install detail already does) the "copy" problem
disappears, leaving only zone, CSP and fee decisions.

### Options

| # | Option | Kind | Verdict |
|---|---|---|---|
| A | **Relocate the booking in place**: one governed "move address" action in the booking service that re-checks coverage for the new location, keeps the fee paid, and, if a connection exists, updates it (same zone: same connection, CSP side re-reads the address; other zone or none: a clean re-route or the honest outcome) | Rule + information flow at the step 3 / step 4 seam | **Recommended** |
| B | **Merge "change address" into cancel-and-rebook**: remove the change route; a move is a customer cancel (full refund) plus a new booking at the new address, paying that area's fee | Removes a step | Rejected: leans on ISS-BOOKING-76, -02, -18 and ISS-INSTALL-01; strains cash-flow fit (pay again, wait for the refund); breaks "a customer who moves keeps Wiom" in practice |
| C | **Capture the exact address before payment** (merge step 3 into the serviceability page), so fee, coverage and address are one fact before money moves | Different place in the journey (upstream) | Helps P1-like mismatches at booking, not a move after payment; worth it on its own merits later; does not solve this case |
| D | **CSP-side intervention**: let the CSP or Technician see and accept a "customer moved" update on the install task, or decline it like any booking | Different place in the journey (downstream) | Partial: pushes the decision onto the CSP (the CSP principles' "less to keep track of"; demand comes from the system); keep only as the notification part of A |
| E | **Tell the truth only**: on the edit path, stop sending "booking confirmed", say the fee stays and that the change is being checked | Information only | Necessary but not sufficient: the address still does not reach the right CSP |

### Recommendation: Option A, relocate the booking in place
**Changes, as rules, states, information, money and who does what:**
1. **One door, one route.** All three doors (chat "edit address", booking details pencil, cancel "wrong address")
   run one "move address" action. The location-change route stops writing G2_TRIGGERED; Booking status changes only
   if the outcome below changes the truth.
2. **Coverage is decided, and its answer read.** The new location goes through the same zone lookup the connection
   request uses (Capacity Coverage OS via Connection Lifecycle OS), not the ignored serviceability check.
3. **Outcome by case:**
   - *No connection yet* (no request sent): store the address; the normal request trigger fires (reading the payment
     record, not Booking status, per ISS-BOOKING-69).
   - *Same zone, connection REQUESTED or PENDING_INSTALL:* the connection and allocation stay; Connection Lifecycle
     OS and TAS are told the address and location changed, so every reader shows the new one; the allocated CSP's
     task shows "address changed" so the CSP can decline under normal rules if it cannot reach it. The date holds.
   - *Different zone:* the connection is re-routed in the CSP platform as a new allocation for the same booking and
     the same payment (not a customer cancel and a new booking; no refund leg runs). The date is offered again.
   - *Outside every zone:* nothing moves on the CSP side; the customer is told plainly that the new address cannot
     be served yet and chooses: keep the old address, or cancel with the full refund, the dialog telling the truth.
4. **Money rule (needs a person, Q3):** the fee paid is the booking's fee; a move neither charges nor refunds a
   difference. This is a pricing rule Wiom must make explicitly and record (so value is not silently absorbed);
   the alternative is to charge or refund the difference. Recommend "fee stays" for cash-flow fit.
5. **Told:** the customer gets a message from the outcome ("address updated, same date" / "a different team covers
   your new address; pick a date" / "we can't serve the new address yet: keep the old one or cancel with a full
   refund"), never "booking confirmed" regardless.

**Total cost and shifted burden (Q7).** Build: one booking-service action, a new "location changed" message on the
CSP platform (Connection Lifecycle OS and TAS), CSP-side display, message templates. Running: automated, no person
per move (fits tradeoffs §5, §9). Shifted burden: a CSP may lose a booking it had accepted (other-zone case) or see
an address change on an accepted task; that is the "less money on the table" friction the CSP principles allow, and
must not be counted against its quality. The Wiom CX team is relieved of calls it has no tools for (booking-fee-to-address core §7.10).
Rough judgement: moderate build, worth it if moves are a meaningful share of bookings (Q9 query).

**Outside the normal case (Q8), and who handles it.**
- Technician already named or on the way: the CSP's task shows the change; the CSP keeps or declines by normal rules;
  the decline must not count against quality. Who: the system; the CSP acts.
- Move after arrival or mid-install: refuse the move in-app ("your Technician is on site") and offer cancel; who: the
  system.
- Repeated moves or fee shopping (moving to a dearer area after paying a cheaper fee): the fee rule decides; cap the
  number of moves by a setting (value: ask; principles forbid stating thresholds).
- A booking whose payment is not yet recorded (ISS-BOOKING-69): the move must not send anything to the CSP side until
  the payment record says paid.
- New location outside every zone: the customer chooses; the case must not wait silently for the 14-day cap.
- The update message to the CSP side fails: it must be retried or surfaced; one-send-and-log is the pattern that
  causes the silent wait today (core §7.3). The implementation stage settles the mechanism.

**What else moves (Q4)** is listed above; the key movers are Connection and Allocation on a different-zone move and
the TAS install task's address and date.

**Issues touched and how it avoids leaning on them (Q5).** Does not reuse the location-change route or write
G2_TRIGGERED (ISS-BOOKING-03); reads the payment record, not Booking status (ISS-BOOKING-69); does not re-book or
cancel-and-rebook (ISS-BOOKING-76, -02, -18); does not add a new caller of the open connection request or cancel
routes, but a dedicated, authenticated "location changed" message from the booking service (ISS-INSTALL-01).

### Q6. How would we know it worked? (data queries)
- Share of paid bookings with an address change after the connection request, by group and week.
- Of those: installs completed at the new location (install task's location vs the booking's final address);
  time from change to install vs bookings with no change.
- Count of CSP declines and failure reports with reason "I couldn't understand the address" or "The cable can't
  reach this place" on tasks whose booking address changed after task creation.
- Cancels with the "wrong address" reason, before and after.
- Customer contacts about address changes (Wiom CX team).

### Q9. Known and assumed
- **The assumption that could overturn it:** that most post-payment moves stay inside the same zone (so the in-place
  update covers the bulk at low cost) *and* that the CSP side can accept a location update on a live connection
  without breaking allocation or the install task. If moves often cross zones, the re-route path dominates and its
  cost rises; if the CSP platform cannot take an update, the design becomes a re-request, with ISS-INSTALL-01 in play.
- **Queries to test it:**
  1. For bookings whose address changed after the request: distance between old and new coordinates; whether both
     resolve to the same zone in Capacity Coverage OS.
  2. Booking address-change events (location-change route calls) per week, joined to Connection state at the time.
  3. Whether the install task's address at completion equals the booking's last address (tests the folder conflict
     in Q2.7 in the field).
  4. Polygon fee for the old vs new location for those bookings: how often the fee would differ.
- **Known:** the change path, its status write, the missing request, the ignored coverage check, no money movement
  (folder, cited). **Assumed:** the CSP-side address source (conflict between folders); the edit button's mode.

**Questions for a person:** Does the booking fee follow the booking or the location on a move (pricing rule)?
Should a move after the CSP accepted count against nobody? **Implementation must confirm in code:** whether TAS's
install detail and the Technician's app read the booking's address live (address-to-install step 02 §3) or a copy (booking-fee-to-address step 03 §2);
the "edit address" template's button mode; whether Connection Lifecycle OS has any update path for a location.

### FACTS RELIED ON (P1)
1. Three doors to change the address; the chat's edit answer is sent from the address save until the Technician
   arrives; button mode UNKNOWN. booking-fee-to-address `01-actions.md` Customer: change the address; step 03 §2, §7.
2. The location-change route writes Booking status → G2_TRIGGERED over any listed status, sends "booking confirmed",
   sends no connection request; for a live group the request trigger stays blocked. booking-fee-to-address `02-lifecycles.md` Booking
   status transition row (location-change route); step 03 §2; §6 ISS-BOOKING-03.
3. The location check's serviceable answer is never read. booking-fee-to-address `01-actions.md` change the address; step 03 §3.
4. After the request, booking-fee-to-address says the CSP side keeps the old address (TAS copy). booking-fee-to-address `01-actions.md` change the address;
   step 03 §2.
5. address-to-install says the install detail reads the booking live on each open (address, landmark, map pin, voice note). address-to-install
   step 02 §3; address-to-install core §3.
6. The request goes once, latched; refusals and failures only logged. booking-fee-to-address core §7.3; step 04 §3.
7. The request carries location, address, ranked CSP list from booking time; CL resolves the zone. booking-fee-to-address step 04 §2–3;
   address-to-install step 01 §2–3.
8. Fee for a location from polygon at booking (enforced row, region-and-group, default region, category, ₹10
   fallback). booking-fee-to-address step 01 §3.
9. No money moves at the address step or the request. booking-fee-to-address step 03 §3; step 04 §3.
10. Customer cancel refunds the booking fee in full; the dialog says it won't be refunded. booking-fee-to-address `02-lifecycles.md`
    Measures; step 05 §3; `01-actions.md` cancel the booking.
11. Customer booking state is per account and keeps the first-payment time (ISS-BOOKING-76); a booking create for the
    same mobile number overwrites a live booking (ISS-BOOKING-02). booking-fee-to-address `02-lifecycles.md` Customer booking state;
    step 01 §6.
12. Every live group pays, then picks a date, then gives the address. booking-fee-to-address core §4; step 02 §1.
13. Re-saving from booking details resends the confirmation card and "finding an engineer". booking-fee-to-address step 03 §2;
    `01-actions.md` view the booking details.
14. Decline before acceptance is permanent for that connection and CSP. address-to-install step 02 §3.

### Files read (P1)
- `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`
- booking-fee-to-address: `00-core.md` (all), `01-actions.md` (all), `02-lifecycles.md` (all), `steps/03-address.md`,
  `steps/04-connection-request.md` (router steps 3, 4), `steps/02-install-date.md` (upstream of step 3),
  `steps/01-booking-fee-paid.md` (gap: how the fee is set for a location), `steps/05-cancellation.md` (gap: the
  cancel-and-rebook option and the "wrong address" reason)
- address-to-install (sibling, frozen): `00-core.md`, `steps/01-connection-request.md` (the hand-off), `steps/02-csp-allocation.md`
  (gap: what the CSP side reads of the address)
- Global: `00-global-context/00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`;
  `01-solution-context/10-Wiom-Systems-Thinking.md`, `11-Wiom-Customer-OS-Principles-WIP.md`,
  `12-Wiom-CSP-OS-Principles-WIP.md` (§1–4, the start of §5, the end of §6 to §11), `15-Wiom-Evidence-Principles-WIP.md`
- `03-interdependence-context/README.md` (not built)

---

## P2. Wiom CX team user cannot tell whether a weeks-old booking has reached the CSP side

### The reporter's claims, checked

| Claim | What the folders say | Verdict |
|---|---|---|
| "My screen doesn't tell me whether his booking has been passed on to the CSP side" | Wiom Hub has two screens that do show part of it: **Booking Detail** shows "the CSP's name and identifier (from Connection Lifecycle OS's newest connection)"; **Installation Journey** shows "the newest connection, each install task on it with its CSP and Technician, and each task's moves with reason and actor" (address-to-install `01-actions.md` Wiom CX team). | Partly wrong: a connection and its install tasks are visible. But "newest connection" is per customer, not per booking, and nothing shows a request that was refused or never landed, so the screens cannot separate "not yet sent", "sent and lost" and "an older connection". |
| "Still waiting before that point" vs "about to be installed any day" are the two possibilities | A booking "several weeks back" with no install has most likely already been **ended by the system**: the 14-day cap cancels any booking below NETBOX_CONFIGURED counted from the account's first-payment time, and the request expiry ends a connection still REQUESTED after 7 days (code default) (booking-fee-to-address `02-lifecycles.md` Clocks; step 05 §2 table). The cap's "install under way" deferral never applies because nothing writes WORK_UNDER_WAY (`02-lifecycles.md` Customer booking state). | Missing a third, likely possibility: the booking is already cancelled and refunded (or refund pending), and the screen hides it. |

### Q1. Where does this problem live?
- **Actor and actions:** Wiom CX team; `Wiom Hub: search a booking` (booking-fee-to-address `01-actions.md` Wiom CX
  team), `Wiom Hub: view the booking detail` and `Wiom Hub: view the installation journey` (address-to-install
  `01-actions.md` Wiom CX team).
- **Step where the fact is lost:** booking-fee-to-address step 4, the hand-off: the request is sent once and "its
  answer reaches nobody"; the booking service "keeps no record of whether the request landed" (core §7.3; step 04
  §2–3; address-to-install step 01 §1 "Owners of the truth here").
- **Step where it is hidden:** step 5 (a cancel stores a reason code and time, but no screen shows the reason, and
  Hub's cancel time reads "N/A" for every system cancel) and step 6 (Hub's labels) (step 05 §2 action 2; step 06 §3
  "What staff see").
- **Records:** Booking status, Booking payment status, Customer booking state (booking service); Connection
  (Connection Lifecycle OS); Allocation (Demand Allocation OS); Install task (TAS). The router rows used: "Where a
  booking's history is" and "What Wiom CX teams can see of past bookings and refunds" (core §5), and address-to-install
  core §5 "Where a booking's or install's history is".

### Q2. Why does it happen?
1. **No record of the hand-off on the booking.** Customer booking state moves to AWAITING_CSP_ACTION "whatever
   Connection Lifecycle OS answers"; a refused (outside every zone) or failed request leaves Booking status at
   CUSTOMER_SLOT_CONFIRMED with no connection (step 04 §1–2; `02-lifecycles.md` Connection "Stays in step").
2. **Booking status does not mean one thing.** CUSTOMER_SLOT_CONFIRMED means "paid, maybe no date" for zero-deposit
   groups, "paid and dated" for the deposit group, and can be written with no payment (core §7.2; ISS-BOOKING-69).
3. **The Hub shows the customer's newest connection, not this booking's.** Booking Detail and Installation Journey
   both read "the newest connection"; "older connections of the customer are not shown" (address-to-install
   `01-actions.md` Wiom CX team). A returning customer whose new request was refused would show the old connection.
   *Inferred:* the folders do not say whether the connection carries a booking reference; the cancellation "takes
   the customer's newest connection when none is named" (`02-lifecycles.md` Connection), which suggests not.
4. **Two copies of progress.** The date and its confirmation in Booking Detail come "from the booking's own copy, not
   TAS"; a CSP date change or a changed Technician is not stored on the booking (address-to-install core §7.2–3).
   A CSP-wide deactivation ends the install and "the booking service is not told" (address-to-install core §8).
5. **The cancel is filed misleadingly.** A system cancel leaves Booking payment status at BOOKING_AMOUNT_VERIFIED until
   the legacy payment service answers, so the search card reads "Booking / Booking Fee Paid"; a refunded booking also
   reads "Booking Fee Paid"; status values show as bare numbers; the cancel reason is stored but never shown; the
   cancel wipes address, date and event times the screen reads (booking-fee-to-address `01-actions.md` Wiom CX team
   "search a booking"; step 05 §2 action 2; step 06 §3; address-to-install `01-actions.md` "view the booking detail").
6. **No tools to act.** No Hub screen cancels a booking, reassigns its CSP, changes its date, or refunds a booking
   fee (core §7.10; address-to-install `01-actions.md` Wiom CX team intro). So even the right answer leaves the
   CX user with nothing to do but tell the customer.
7. **The customer phones because his own screen is not true either.** The banner reads "Booking done" once the
   address has a street, whatever happened to the request; after a system cancel it falls back to "Booking pending";
   nothing tells him a CSP dropped out (booking-fee-to-address `01-actions.md` read the chat banner;
   address-to-install `01-actions.md` Customer banner row).

### Q3. What can change, and what can't?
- **Hard limits** (`00-Wiom-Company-Context.md` §5): nothing here strains cash-flow fit or the platform test. The CX
  view must not let staff steer which CSP takes a booking (neutral rules, `02-Wiom-Strategic-Tradeoffs.md` §7).
- **Settled positions:** automation over headcount (§9) and low per-customer cost (§5): the answer cannot be "train
  staff to piece it together"; a design that needs a person's judgement per call fails it.
- **Customer principles** (binding §9 of `11-...`): the two the decision turns on are *one fact, one owner* (the
  connection's state is Connection Lifecycle OS's; the booking may hold a reference to it, never its own version) and
  *states say what is true now* (downstream work may not invent states of its own). So the fix is a **view derived
  from the owners**, not a new stored "stage" status. Adding a value to Booking status for "request refused" would
  change what counts as a state: escalate to a person rather than decide it here.
- **Can change:** what the booking service records about the request's outcome; what Wiom Hub shows and how.
  **Can't (without a person):** new Booking status values; a staff cancel or reassign tool (that is a rules change
  with refund hazards, ISS-BOOKING-18).

### Q4. What else moves if I change it?
- Showing more on Wiom Hub moves no state. Recording the request's outcome on the booking touches the request trigger
  (step 04) and its latch.
- **Wiom Hub exposure:** routes are mounted for any signed-in user, the search carries the Handshake code and Wi-Fi
  password, and Installation Journey reads a CSP gateway route that needs no sign-in (ISS-INSTALL-12). Any new view
  sits on these.
- **Customer side:** the same derived stage could drive the chat banner and the "booking details" page (Option B),
  which moves what every customer is told.
- **Other workflows:** address-to-install (connection, allocation, install task are read, not written). No other
  hand-off (booking-fee-to-address core §8). Unchecked beyond the parts read.

### Q5. What's already broken or unknown nearby?
- ISS-INSTALL-12 (step 06 §6): must not widen what the booking search shows; the new view must be permissioned and
  must not carry the Handshake code or Wi-Fi password.
- ISS-BOOKING-69 (step 04 §6): must not read CUSTOMER_SLOT_CONFIRMED as "paid" or as "sent".
- ISS-BOOKING-03 (step 03 §6): must not read G2_TRIGGERED as "request sent".
- ISS-BOOKING-76 (step 05 §6): Customer booking state is per account and can carry the last booking's values; must
  not use it as this booking's stage.
- ISS-INSTALL-17 (step 06 §6): one booking can be closed twice; the view must show the first cancel, not the last.
- ISS-BOOKING-18 (step 05 §6): not touched as long as no staff cancel is added.
- Unknowns: prod values of the cap and the request expiry (core §9); who works stuck cases (core §9 last row; step
  04 §7 "Whether a team works out-of-zone paid bookings").

### Q10. Is this the right place to intervene?
The symptom shows at the Wiom CX team's screen; the problem starts at the step 4 hand-off, where the request's
outcome is dropped, and is amplified at step 5 where the cancel's reason is stored but not shown. The lever is
**information flows** (`10-Wiom-Systems-Thinking.md` §4): the facts mostly exist, in the wrong places, unseen by
whoever acts; and the "repeated manual effort" of CX staff piecing it together is the marker of a missing loop
(§ "The one that governs the rest"). Removing the need for the call is the stronger move (the customer's own screen
telling the truth), but it needs the same derived stage first, so building the stage once serves both.

### Options

| # | Option | Kind | Verdict |
|---|---|---|---|
| A | **Record the hand-off's outcome on the booking, and show one derived "where is this booking" line in Wiom Hub** composed from the owners | Information flow at the step 4 hand-off + the Hub view | **Recommended** |
| B | **Remove the call**: drive the customer's banner and booking-details page from the same derived stage, so the customer sees "with a CSP, Technician not yet named" or "cancelled on <date>, refund <state>" himself | Removes a step (the call to the Wiom CX team); different place (the customer's screen) | Strong follow-on; depends on A's derivation; touches every customer's wording, so heavier |
| C | **Upstream: make the limbo state impossible**: retry a failed request and hand a refused one to a defined outcome (tell the customer, offer cancel with full refund) at once instead of waiting for the 14-day cap | Different place (step 4) | Right on its own merits (it is P3's and core §7.3's root too), but on its own it does not give the CX user a view of all the other stages |
| D | **CX script only**: teach staff to read Installation Journey ("a task exists = with a CSP") and the status number | Parameter / training | Rejected: leans on "newest connection" and "Booking Fee Paid" mislabels; needs judgement per call (fails tradeoffs §5, §9) |
| E | **Give CX a staff tool to cancel or re-route** | Rules | Out of scope for the stated problem; adds a cancel door with ISS-BOOKING-18; needs a person to decide |

### Recommendation: Option A
**Changes:**
1. **Information (record):** when the booking service sends the connection request, it records the outcome on the
   booking as a fact with its time: the connection's identifier when accepted, or "refused: outside every zone", or
   "send failed". Not a new Booking status value (escalate if one is wanted). This also gives every later reader the
   booking-to-connection link instead of "the customer's newest connection".
2. **Information (show):** Wiom Hub's booking detail gets one plain-language line at the top, derived at read time
   from the owners, in this order of precedence:
   - *Cancelled*: from the booking's stored cancel reason code and time (already stored, step 05 §2), on every cancel
     path, including system cancels; with the refund state per leg as far as it is known (Booking payment status,
     with "no answer from the payment service" shown as such after a setting's worth of time).
   - *Not yet handed to the CSP side*: paid? date? address? (booking service), and which one is missing.
   - *Handed over but not accepted*: the recorded refusal or failure, or Connection: REQUESTED with Allocation
     UNASSIGNED or ASSIGNED ("being offered to CSPs").
   - *With a CSP*: Connection: PENDING_INSTALL; the CSP; Technician named or not; the date on the install task
     (TAS), not the booking's copy.
   - *Installed*: Connection: ACTIVE.
   Plus "what the customer was last told" (the latest chat message, already readable in Customer Chat).
3. **Who does what:** the Wiom CX team reads one line instead of three screens; no new staff action. Cases the line
   shows as stuck (refused, failed, no CSP findable and not yet closed) are listed for an owner to be named (question
   for a person).
4. **Labels fixed where they lie:** the search card stops filing system-cancelled and refunded bookings as "Booking
   Fee Paid".

**Total cost and shifted burden (Q7).** Build: a small change at the request trigger (store the outcome), a read-time
composition in Wiom Hub across the booking service, Connection Lifecycle OS, Demand Allocation OS and TAS (TAS and
the connection are already read by Installation Journey), and label fixes. Running: none. Burden shifts off the
Wiom CX team (fewer wrong promises and repeat calls) and onto nobody, except that stuck cases become visible and
someone must own them, which is the honest cost (`10-Wiom-Systems-Thinking.md` "repeated manual effort marks a
missing loop"). Rough judgement: low to moderate cost, clear benefit; Option B later multiplies it.

**Outside the normal case (Q8).**
- A returning customer with an old connection: the recorded connection identifier picks the right one; bookings made
  before this change have no record, so the line must say "connection link unknown" rather than guess (no default).
- Two bookings on one account (ISS-BOOKING-76): the line reads this booking's fields, never Customer booking state.
- A CSP-wide deactivation ended the install and the booking was not told (address-to-install core §8): the line reads
  the connection and the task, so it shows the truth even when the booking does not.
- A booking closed twice (ISS-INSTALL-17), or a refund sent twice: show the first cancel and every refund result.
- PENDING_DEACTIVATION that never finishes (`02-lifecycles.md` Connection): show "cancelled, connection still being
  ended", not "with a CSP".
- A payment not recorded (ISS-BOOKING-69): show "payment not recorded" even if Booking status reads
  CUSTOMER_SLOT_CONFIRMED.
- The customer wants to act: the CX user can only tell him he may cancel in the app for a full refund (and that the
  app's warning about losing the fee is wrong, step 05 §3). Who handles stuck cases: UNKNOWN today (core §9).

**What else moves (Q4)** and **issues touched (Q5)** as above: the view is permissioned and carries no Handshake
code or password (ISS-INSTALL-12); it never reads CUSTOMER_SLOT_CONFIRMED or G2_TRIGGERED as "sent" (ISS-BOOKING-69,
-03); it never reads Customer booking state as this booking's stage (ISS-BOOKING-76).

### Q6. How would we know it worked? (data queries)
- Calls to the Wiom CX team about "is my install coming", per paid booking, and repeat calls from the same mobile
  number within a week, before and after.
- Share of bookings whose derived line reads "handed over but not accepted" for longer than a setting, by cause
  (refused, failed, no CSP): this becomes measurable for the first time.
- Disagreement rate: Booking status vs Connection state for the same booking (e.g. booking not negative while the
  connection is DEACTIVATED).

### Q9. Known and assumed
- **The assumption that could overturn it:** that a booking can be tied to its own connection reliably. If the
  connection carries no booking reference and the booking service cannot store the connection identifier at the
  request (because Connection Lifecycle OS returns an existing open connection for the customer, step 04 §1), the
  line could show the wrong connection and mislead staff exactly as today.
- **Queries to test it:**
  1. Customers with more than one connection in Connection Lifecycle OS, and how many of their bookings fall after the
     older connection: the size of the "newest connection is the wrong one" risk.
  2. For bookings older than the 14-day cap and not installed: distribution of (Booking status, Booking payment status,
     newest Connection state, cancel reason code). Tests the claim that "several weeks old" usually means already
     cancelled, and how many are in limbo.
  3. Paid bookings with an address saved and no connection created after the booking payment time: the refused or
     lost requests the Hub cannot show today.
- **Known:** what each Hub screen reads and mislabels (folders, cited). **Assumed:** whether a connection references a
  booking (inferred from "newest connection" and the cancellation's default).

**Questions for a person:** Who owns stuck paid bookings (refused or lost requests) today? Is "request refused" a
fact to record on the booking or a new state? **Implementation must confirm in code:** the response of Connection
Lifecycle OS's request (does it return the connection identifier, and a refusal reason?); whether the connection
stores any booking reference; what Installation Journey's route returns for connection state.

### FACTS RELIED ON (P2)
1. Booking Detail shows the CSP from Connection Lifecycle OS's newest connection; date from the booking's own copy;
   status as bare numbers; BOOKING_CANCELLED always "cancelled by customer"; cancel wipes the fields it reads.
   address-to-install `01-actions.md` Wiom CX team, "view the booking detail".
2. Installation Journey shows the newest connection, its install tasks with CSP and Technician, and moves; older
   connections not shown; reads an unauthenticated gateway route. address-to-install `01-actions.md` Wiom CX team.
3. No Hub screen cancels, reassigns, changes a date, or refunds a booking fee. booking-fee-to-address core §7.10;
   address-to-install `01-actions.md` Wiom CX team intro.
4. The request is sent once; a refusal or failure is only logged; Customer booking state → AWAITING_CSP_ACTION
   whatever the answer; no record whether the request landed. booking-fee-to-address step 04 §1–3; core §7.3;
   address-to-install step 01 §1, §3.
5. CUSTOMER_SLOT_CONFIRMED has several meanings and can be written unpaid. booking-fee-to-address core §7.2;
   `02-lifecycles.md` Booking status.
6. The 14-day cap cancels from the account's first-payment time, below NETBOX_CONFIGURED; WORK_UNDER_WAY never
   written; request expiry 7 days code default. booking-fee-to-address `02-lifecycles.md` Clocks and Customer booking
   state; step 05 §2.
7. Every cancel stores a reason code and time; no screen shows the reason; Hub cancel time "N/A" for system cancels.
   booking-fee-to-address step 05 §2 action 2.
8. Search card: "Booking Fee Paid" for refunded bookings; system cancel reads "Booking Amount Verified" until the
   payment service answers. booking-fee-to-address `01-actions.md` Wiom CX team; step 06 §3; `02-lifecycles.md`
   Booking payment status "Stays in step by".
9. Booking side not told of a CSP-wide deactivation; two copies of progress. address-to-install core §7.2, §8.
10. The cancellation takes the customer's newest connection when none is named. booking-fee-to-address
    `02-lifecycles.md` Connection.
11. Banner "Booking done" checks only the address; falls back to "Booking pending" after a system cancel.
    booking-fee-to-address `01-actions.md` read the chat banner.
12. ISS-INSTALL-12, -17; ISS-BOOKING-03, -18, -69, -76 as cited in booking-fee-to-address steps 03–06 §6.

### Files read (P2)
In addition to those listed under P1 (all of which informed this answer):
- booking-fee-to-address `steps/06-refund.md` (router step for "What Wiom CX teams can see of past bookings and
  refunds")
- address-to-install `01-actions.md`, Wiom CX team and Wiom staff sections (lines 150–198), plus the Customer banner
  row and address rows found by search (gap: what Booking Detail and Installation Journey show)
- address-to-install `steps/02-csp-allocation.md` (router step 2 of "Where a booking's or install's history is")

---

## P3. A Technician calls, says the lane is not his, hangs up; the customer hears nothing more

### The reporter's claims, checked

| Claim | What the folders say | Verdict |
|---|---|---|
| "I was told a CSP would be sent" | The "finding an engineer" message goes at the address save to every slot-first booking, whether the request was accepted, refused or failed (booking-fee-to-address `01-actions.md` save the address). Here a Technician did call, so a CSP did accept: naming a Technician is the acceptance on the main path (Allocation: ASSIGNED → ACCEPTED; Connection: REQUESTED → PENDING_INSTALL; Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED; the customer is told the Technician's name and number) (address-to-install step 04 §2, action 1). | True; the booking did reach a CSP. |
| "He was confused why he'd been given the job" | The Technician does not choose: the CSP owner or an Admin names any active member; tapping "Send to team" without choosing assigns the person tapping; TAS does not check the member belongs to the CSP (address-to-install `01-actions.md` "assign or change the Technician"; step 04 §3; ISS-INSTALL-03). Nothing tells the CSP that naming is the acceptance and stops the acceptance window (same row). Routing picks from the zone's CSPs, filtered by the ranked list, sorted by quality tier and utilisation; distance ranking is off (code default) (address-to-install step 02 §3, §4). | Plausible on the folder: a CSP can be offered a lane it does not reach, and can accept it by naming a Technician without looking. |
| "Does a different CSP pick this up, or has it gone nowhere?" | The Technician's app "offers no decline, failure report, on-site cancel, date change or reassignment" (address-to-install `01-actions.md` Technician intro). Only the CSP can report failure; then the connection reroutes while tries remain, and **the customer is not told** (step 07 §2 table; core §7.10). If the CSP does nothing, the date passes (a breach message repeating the same Technician's name and number, cancel popup hidden), then the install deadline cancels the task and reroutes (step 04 §2 branch; step 07 table). The 14-day cap or a closure ends it with a full refund (booking-fee-to-address step 05 §2). | Both can happen; neither is told to the customer until a closure. It does not "go nowhere" forever, but it can go silent for days. |
| "Nobody told me I can ask for it back" | The customer can cancel in the app at any stage with a full refund of the booking fee; but the cancel dialog says "₹{fee} won't be refunded", contradicting the checkout's "No net installed, ₹{fee} comes back" (booking-fee-to-address step 05 §3; `01-actions.md` cancel the booking). | True in effect: the app tells him the opposite of the rule. |

### Q1. Where does this problem live?
The symptom crosses the hand-off (booking-fee-to-address core §8, "Out: address-to-install, the connection request";
"In: cancels and closures after the request"; "Shared: the customer's cancel").
- **Where it starts:** address-to-install step 2 (allocation: which CSP is offered the connection) and step 4 (the
  CSP's naming of a Technician, which is the acceptance) (address-to-install core §7.1; step 02 §2–3; step 04 §2–3).
- **Where it goes silent:** address-to-install step 4 → step 7 (no Technician action; the CSP's report, or the
  install deadline, reroutes silently).
- **Where the money question lands:** booking-fee-to-address step 5 (the cancel and its dialog) and step 6 (refund).
- **Actors and actions:** CSP owner/Admin: `CSP app: assign or change the Technician`, `CSP app: decline or report it
  cannot be done`; Technician: `Technician's app: open a named install`, `Technician's app: call the customer`;
  Customer: `Customer app: read the chat banner`, `Customer app: cancel the booking` (address-to-install
  `01-actions.md`; booking-fee-to-address `01-actions.md`).
- **Records:** Allocation (ACCEPTED), Install task (TECHNICIAN_ASSIGNED), Connection (PENDING_INSTALL), Booking
  status (INSTALLATION_ROHIT_ASSIGNED), Customer booking state (AWAITING_CSP_ACTION, per account).

### Q2. Why does it happen?
1. **Reach is judged by the CSP at run time, after allocation by zone.** Routing does not prefer nearer CSPs
   (distance ranking off, code default) and the zone, not the lane, is the unit (address-to-install step 02 §3–4;
   booking-fee-to-address step 04 §2). The decline reason "The cable can't reach this place" shows the system expects
   the CSP to catch reach itself (address-to-install `01-actions.md` decline row).
2. **Acceptance is a side effect of naming a Technician**, and nothing tells the CSP so; on the legacy screens (the
   default) the push has one button, "Assign technician" (address-to-install core §7.1; `01-actions.md` open a new
   booking, assign). A CSP racing the acceptance window names someone before checking the lane.
3. **The Technician has no move.** No decline, report or hand-back in the Technician's app; "Help" dials the Wiom PTL
   team's Trustline; no event tells the owner what the Technician found (address-to-install `01-actions.md`
   Technician intro and "open a named install").
4. **The customer hears nothing when the CSP side changes.** Nothing tells the customer when a CSP declines, fails or
   times out and the booking reroutes; the banner stays "Booking done"; the booking service refuses a second
   Technician naming, so the customer keeps the first Technician's name and number even after a reroute
   (address-to-install `01-actions.md` Customer banner row; step 04 §2 branches; core §7.3, §7.10).
5. **The money message is wrong.** The cancel dialog says the fee is lost; the rule refunds it in full
   (booking-fee-to-address core §7.8; step 05 §3).
6. **Timers act on stale pictures.** The breach message at the end of the date repeats the first Technician's name;
   the 14-day cap counts from the account's first payment and can end the booking mid-reroute (address-to-install
   core §7.9; booking-fee-to-address ISS-BOOKING-76).

### Q3. What can change, and what can't?
- **Hard limits** (`00-Wiom-Company-Context.md` §5, §7): the CSP does not own the customer; the fix must not have the
  Technician or CSP "sort it out" with the customer directly. Cash-flow fit: the customer's money must be visibly
  safe while he waits.
- **Settled positions:** CSPs do not choose which connections they take (`12-...` §8 "Let them choose which
  connections they take. No."); so the fix must not become a per-booking choice for the CSP. Neutral rules
  (`02-...` §7): routing by the same rules for every CSP. Automation over headcount (§9).
- **CSP principles (binding §11 of `12-...`), the ones under pressure:** *never left looking small* (a Technician on
  the phone to a customer, not knowing why he has the job, is exactly that) and *discretion is a design signal*: a
  CSP judging reach per booking at run time says the routing rule is wrong for everyone. All four gate tests must
  hold; see the recommendation.
- **Customer principles (binding §9 of `11-...`):** *truth before convenience* (he must be told what is true now)
  and *cooperation matters more than completion* (a reroute we caused must not cost him anything).
- **Can change:** what each actor is told; a Technician-to-owner signal; routing settings (distance ranking, the
  acceptance rollout) and, with a person, the routing rule for reach. **Can't without a person:** making zones
  lane-level (Capacity Coverage OS, Wiom Ops team).

### Q4. What else moves if I change it?
- **Customer messages** at reroute, Technician change and closure: the booking service's naming guard must change,
  which touches ISS-INSTALL-04 (Technician-assigned writes over a cancelled booking) (address-to-install step 04 §6).
- **CSP side:** a Technician's "not my area" signal reaches the owner through TAS and the notification service; the
  owner's report "The cable can't reach this place" after acceptance spends one of the customer's tries and leaves a
  permanent refusal (address-to-install step 07 §2; step 02 §3). Quality OS counts reported failures only for its
  counted reasons; reach reasons are not among the seeded ones (`01-actions.md` decline row).
- **Allocation settings:** distance ranking and the acceptance rollout change every CSP's offers and the screens they
  see; the rollout and the CSP app's booking-decision flag must move together or every customer-dated booking leaves
  at the window (address-to-install step 02 §3).
- **Money:** no new refund path; the customer's cancel and every closure already refund in full
  (booking-fee-to-address `02-lifecycles.md` Measures).
- **Other workflows:** `install-decline-exit`, `lead-allocation`, `technician-job-execution` (inventory slugs, no
  folders) share the decline, allocation and Technician's app (address-to-install core §8). Unchecked.

### Q5. What's already broken or unknown nearby?
- ISS-INSTALL-03: TAS does not check the named Technician belongs to the CSP; must not use the named Technician as
  proof of who acted (address-to-install step 04 §6). A Technician's signal must be checked against the assignee.
- ISS-INSTALL-04: Technician-assigned and arrival messages write over a cancelled booking (step 04 §6); lifting the
  naming guard must not revive a cancelled booking.
- ISS-INSTALL-05: a re-pick after a breach splits the date (step 04 §6); must not tell the customer a date TAS does
  not hold.
- ISS-INSTALL-02: Demand Allocation OS's manual accept/decline ignore the caller (step 02 §6).
- ISS-BOOKING-76, ISS-BOOKING-18, ISS-INSTALL-17: the cap can end a booking mid-reroute; no new cancel or refund path
  (booking-fee-to-address step 05 §6; address-to-install step 07 §6).
- Unknowns: the live acceptance rollout mode, booking-decision flag and acceptance window; which TAS events become
  pushes (campaign config); prod install tries and install deadline (address-to-install core §9; step 02 §7).

### Q10. Is this the right place to intervene?
The symptom shows as a phone call at step 4; it starts at step 2 (a CSP offered a lane it does not reach) and is made
worse at step 7 (a silent reroute). Two levers fit (`10-Wiom-Systems-Thinking.md` §2): **information flows** (the
Technician cannot tell his owner, the customer is told nothing, the cancel dialog says the opposite of the rule) and
**balancing loops** (each "cable can't reach" report is written to Demand Allocation OS's exit record with zone and
reason, but routing reads only the per-connection refusal, so the system never learns which lanes a CSP cannot
reach; address-to-install step 02 §3). Removing the step where the CSP judges reach (routing that already knows
reach) would remove the need for the call, but it needs evidence that reach misses are common.

### Options

| # | Option | Kind | Verdict |
|---|---|---|---|
| A | **Tell the truth at every CSP-side change, and give the Technician a way to hand back**: the customer is told on reroute, Technician change and closure, with the refund rule stated truthfully; the Technician's app gets "not my area", which goes to his owner (not a decline) | Information flow (steps 4 and 7, and booking-fee-to-address step 5's dialog) | **Recommended, part 1** |
| B | **Close the loop on reach**: a CSP's "cable can't reach this place" (before or after acceptance) is fed to routing as an area-level exclusion for that CSP, decaying by a setting, so the next booking in that lane goes to a CSP that reaches it. It also makes the CSP app's existing promise ("connections near this place will not be sent to you") true | Balancing loop / rule at step 2 (a different place in the journey) | **Recommended, part 2, gated on data** (Q9) |
| C | **Remove the reach judgement**: routing uses lane-level coverage per CSP (Capacity Coverage OS), so a CSP is only offered connections it reaches; the CSP's reach decline and the Technician's call disappear | Removes a step (the CSP's run-time reach check) | Strongest, heaviest; owned by Wiom Ops team (zones); take to a person if B's data shows zone-wide misses |
| D | **Split acceptance from naming**: turn on the acceptance rollout (explicit accept with map, landmark, voice note, "Didn't understand the address?") with the booking-decision flag, so the owner checks the lane before any Technician is involved | Setting change at step 2 | Cheap lever, but risks drifting into CSPs choosing bookings (settled "no") and the two switches must move together; keep as an option for a person |
| E | **Auto-cancel and refund when a visit fails** | Rule | Rejected: penalises the customer for our miss when another CSP may serve him (cooperation over completion) |

### Recommendation: A now, B once the data says reach misses recur
**Part A, changes:**
1. **Customer, information:** when the CSP side reroutes (a failure report, the install deadline, a decline or a
   timeout), the customer gets a message saying the first team could not take the job, another is being found, the
   date may change, and his booking fee is safe. When a new Technician is named, the customer is told the new name;
   the booking service's naming guard is changed to accept a later naming on a live booking (never on a cancelled
   one, ISS-INSTALL-04). On a closure, the message says the full refund is on its way (already sent; keep).
2. **Customer, money truth:** the cancel dialog states the rule (the booking fee is refunded in full on his own
   cancel), matching the checkout's promise. No rule changes; only what he is told (booking-fee-to-address core §7.8).
3. **Technician to owner, information:** the Technician's app gets one action, "not my area / can't reach", which
   tells his CSP owner and Admins at once (through TAS's events and the notification service) and shows the
   Technician a plain line that the owner will reassign or hand the job back. It moves no state and is not a
   decline; the owner keeps the decision (reassign within the CSP, or "The cable can't reach this place").
4. **Owner, information:** the CSP app's push and card say that naming a Technician accepts the booking (one line,
   address-to-install core §7.10).

**Part B, changes (after the Q9 query):** routing reads the existing exit record's reach reasons ("The cable can't
reach this place", "I couldn't understand the address") as an area exclusion for that CSP, with the area size and
how long it lasts as settings; and a report after acceptance for a reach reason does not count against the
customer's tries if the first CSP should never have been offered the lane (question for a person).

**Gate tests (CSP principles §2, all four):** customer as volume grows: holds (automated). Customer across CSPs:
improves (fewer bad offers). Taking part: B narrows offers only where the CSP itself said it cannot reach, so its
real work is unchanged; watch "enough work" in thin zones. Standing: the Technician no longer stands on a call
without an answer, and the CSP app's promise becomes true. None needs run-time discretion by Wiom staff.

**Total cost and shifted burden (Q7).** Part A: message templates and triggers in the booking service, a change to
its naming guard, one Technician's app action with an event to the owner, one line of CSP app copy, the cancel
dialog's copy. Low to moderate. Part B: a routing rule reading data that already exists; moderate. Burden shifts:
the owner must act on the Technician's signal (it was always his to act on, now he knows); the Wiom CX team gets
fewer "where is my install" calls (no tool exists for them anyway, booking-fee-to-address core §7.10). Nothing new
lands on the customer.

**Outside the normal case (Q8), and who handles it.**
- The owner ignores the Technician's signal: the task runs to the date breach and the install deadline as today, but
  the breach message no longer names a Technician who declined, and the reroute is told to the customer. Who: the
  system.
- A Technician uses "not my area" to dodge work: it is only a signal to his own owner; no state, no quality effect;
  the owner is accountable. Watch its rate per Technician (data).
- The CSP has no other Technician: the owner reports "The cable can't reach this place"; reroute; customer told.
- Tries exhausted, or no CSP findable: closure with full refund (existing); customer told plainly. If Part B's data
  shows the lane is outside every CSP's reach, the case belongs to coverage (Wiom Ops team) and to
  `serviceability-waitlist` (no folder), not to more reroutes.
- The 14-day cap fires mid-reroute (ISS-BOOKING-76): it cancels with a full refund; the message must say why. The
  cap's account clock is not changed here (question for implementation).
- The customer cancels meanwhile: full refund, now stated truthfully; the named Technician still gets no cancel event
  (address-to-install step 07 §3): include him in the cancel event.
- The masked call failed or reached the wrong person: out of scope; note for implementation.

**What else moves (Q4)** and **issues touched (Q5)** as listed: the naming guard change avoids ISS-INSTALL-04 by
refusing a naming on a cancelled booking; the Technician's signal is checked against the assignee (ISS-INSTALL-03);
no new cancel or refund path (ISS-BOOKING-18, ISS-INSTALL-17); dates in messages come from TAS, not the booking's
copy (ISS-INSTALL-05).

### Q6. How would we know it worked? (data queries)
- Time from a Technician being named to a reroute or arrival, for tasks that end in a reach-reason failure.
- Share of reroutes followed by a customer message (should go from none to all).
- Customer cancels within a few days after a failed or rerouted install, and repeat customer contacts.
- Exit records with reach reasons per zone and per CSP, week on week (Part B should push repeats down).
- Rate of "not my area" signals per Technician and per CSP, and what the owner did next.

### Q9. Known and assumed
- **The assumption that could overturn it:** that another CSP in the zone can reach this lane, so a quick, told
  reroute solves the customer's case. If the lane is reached by no CSP (the zone is drawn wider than any CSP's
  cable), Part A only makes the failure faster and more honest, and the real fix is coverage (Option C, a person's
  decision, Wiom Ops team).
- **Queries to test it:**
  1. Demand Allocation OS exit records with reasons "The cable can't reach this place" or "I couldn't understand the
     address": count by zone, by CSP, before and after acceptance; and how many distinct CSPs failed the same
     connection.
  2. For connections closed as tries exhausted or no CSP findable: whether any installed connection lies within a
     short distance of the location (is the lane served by anyone).
  3. Install tasks where the named Technician changed, or the task was rerouted, and whether the customer received
     any message between the first naming and the closure or install (expected: none today).
  4. How often the CSP names a Technician within minutes of the task's creation (racing the window) vs later.
- **Known:** the Technician has no hand-back; reroutes are silent; the naming guard; the cancel dialog's wording
  (folders, cited). **Assumed:** that the Technician in this case was named by his owner without a lane check (could
  also be a reassignment, or an address changed after the task was made: see P1's folder conflict).

**Questions for a person:** Should a reach-reason failure after acceptance spend one of the customer's tries? Is an
area exclusion for a CSP that says it cannot reach a lane consistent with "CSPs do not choose connections"? Who owns
lanes that no CSP reaches? **Implementation must confirm in code:** whether TAS can emit a Technician-raised event to
the owner; what the booking service's naming guard protects; which TAS events the push provider sends today.

### FACTS RELIED ON (P3)
1. "Finding an engineer" sent at the address save whatever the request's fate. booking-fee-to-address
   `01-actions.md` save the address; step 04 §2.
2. Naming a Technician is the acceptance (Allocation ASSIGNED → ACCEPTED, Connection REQUESTED → PENDING_INSTALL,
   Booking status → INSTALLATION_ROHIT_ASSIGNED, customer told name and number). address-to-install step 04 §2–3;
   core §7.1.
3. Any active member can be named; "Send to team" without choosing assigns the tapper; TAS does not check membership.
   address-to-install `01-actions.md` assign row; step 04 §3; ISS-INSTALL-03.
4. Nothing tells the CSP naming is acceptance. address-to-install `01-actions.md` assign row; core §7.10.
5. Routing: ranked list filters the zone's CSPs, sorted by quality tier and utilisation; distance ranking off (code
   default). address-to-install step 02 §3–4.
6. The Technician's app has no decline, report, cancel, date change or reassignment; "Help" dials the Trustline.
   address-to-install `01-actions.md` Technician intro.
7. A CSP failure report reroutes while tries remain; the customer is not told; the install deadline (72 hours after
   the date, code default) cancels and reroutes; the fourth failure (code default) closes with a full refund.
   address-to-install step 07 §2 and table; step 04 §2, §4; step 07 §4.
8. The booking service refuses a second naming once Booking status reads INSTALLATION_ROHIT_ASSIGNED; the customer
   keeps the first Technician. address-to-install step 04 §2 branches; §4 levers.
9. Banner stays "Booking done"; nothing tells the customer of a decline, failure or timeout. address-to-install
   `01-actions.md` Customer banner row.
10. Cancel dialog says the fee won't be refunded; customer cancel refunds in full; checkout promises it back.
    booking-fee-to-address step 05 §3; `02-lifecycles.md` Measures.
11. Every decline, timeout and failure is written to Demand Allocation OS's exit record with reason and zone; routing
    reads only the permanent-refusal mark, per connection; the CSP app claims "connections near this place will not
    be sent to you". address-to-install step 02 §3; `01-actions.md` decline row.
12. The 14-day cap counts from the account's first payment and runs even mid-install. booking-fee-to-address
    `02-lifecycles.md` Clocks; address-to-install step 07 table.
13. The named Technician gets no cancel event. address-to-install step 07 §3; `01-actions.md` cancel row.
14. The acceptance rollout and booking-decision flag must move together. address-to-install step 02 §3.

### Files read (P3)
In addition to those listed under P1 and P2:
- address-to-install `01-actions.md` Customer, CSP owner, Admin and Technician sections (lines 1–149) (actor
  sections for the router rows "Paid, told confirmed, and no CSP ever came" and "A CSP got the booking but nobody
  named a Technician")
- address-to-install `steps/04-technician-and-arrival.md`, `steps/07-failure-and-cancellation.md` (router steps;
  step 02 already read)
