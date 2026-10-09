# Round 1 answers: booking-fee-to-address (solver, 2026-10-10)

Folder abbreviations used in citations: **core** = `booking-fee-to-address/00-core.md`; **actions** = `01-actions.md`;
**lifecycles** = `02-lifecycles.md`; **S1–S6** = `booking-fee-to-address/steps/0N-*.md`. Sibling folder
(frozen copy, commit d3cdaeb): **A2I core**, **A2I actions**, **A2I lifecycles**, **A2I S1**, **A2I S7** =
`address-to-install/…`. Global: **CO** = `00-Wiom-Company-Context.md`, **TR** = `02-Wiom-Strategic-Tradeoffs.md`,
**ST** = `10-Wiom-Systems-Thinking.md`, **CP** = `11-Wiom-Customer-OS-Principles-WIP.md`, **CSPP** =
`12-Wiom-CSP-OS-Principles-WIP.md`, **PER** = `14-Customer-Persona.md`, **EV** = `15-Wiom-Evidence-Principles-WIP.md`.
The interdependence context is **not built** (`03-interdependence-context/README.md`): every effect across workflows
below is checked only against the hand-off tables (core §8, A2I core §8) and the sibling parts named; the rest is
unchecked.

---

## P1. "I paid five days ago, gave my address, nothing has moved; was my address even accepted?"

### Checking the reporter's claims first

| Claim | What the folder says |
|---|---|
| "No date" after paying and giving the address | Every live group picks the date on a page right after the payment success screen, before the chat asks for the address, with no skip (S2 §1; actions, "pick an install date"). A live-group customer who reached the address had a date. "No date" therefore means one of: a **legacy group** (no date page; the CSP proposes the date after the connection request, S2 §1, S1 branch "Legacy bookings"), or the customer means no *confirmed install / Technician*, not no date. Which one is a data question (Q9). |
| "Was my address even accepted?" | There is nothing that accepts an address in a coverage sense at the address step: the address pages do not check coverage (core §7.4; S3 §3). The only check is Connection Lifecycle OS's zone lookup when the request goes; a refusal or a failed call is **only logged** (S4 §2–3). The customer is sent the acknowledgement, the confirmation card and "finding an engineer" whether the request went, was refused or failed (actions, "Chat: save the address"; S3 §3 Messages), and the banner reads "Booking done" once the address has a house and a street (actions, banner row). So her doubt is well-founded: nothing she can see distinguishes the cases. |
| "Nothing has moved, no new message" | Depends on the branch. If the request went, the paid-not-confirmed reminders stop (S3 §3) and the next scheduled message is the zero-action delay message at 48 hours (A2I lifecycles, AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED); its wording is outside the code (core §9). Nothing tells the customer when a CSP declines, times out or the booking reroutes (A2I actions, banner row). |
| "I'll lose the booking fee if the address was wrong" | Not as built: every system path (day-5 auto-close, 14-day cap, request expiry, closures) refunds the booking payment **in full** (lifecycles, Measures: "Every system path … is a full refund"; S5 table). Her fear is reasonable, though: the cancel dialog tells her the fee "won't be refunded" (S5 §3), contradicting the checkout's "No net installed, ₹{fee} comes back" (S1 §3). |

### Q1. Where does this problem live?

- **Step:** S4 (connection request), with its messages sent at S3 (address). The symptom shows after the hand-off,
  in `address-to-install` A2I S1–S2, but the information gap is created at S3/S4.
- **Actor:** Customer (actions, "Chat: save the address"; "read the chat banner").
- **Action:** Chat: save the address → request trigger → connection request (S4 §2 sequence diagram).
- **Records:** Customer booking state (PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION, written "whatever Connection Lifecycle
  OS answers", lifecycles, Customer booking state row 3; S4 Actions 2); Connection (Connection Lifecycle OS): (new) →
  REQUESTED only when the location resolves to a zone (lifecycles, Connection).
- At five days a paid booking with an address can be in one of five branches (S4 §1 exit table; A2I S1 §1; A2I S7
  table): (a) request never sent (no coordinates → alert logged, nothing sent, S3 §3) — Customer booking state still
  PAID_NOT_CONFIRMED, so the **day-5 auto-close fires about now** (lifecycles, Clocks); (b) refused outside every zone;
  (c) the call failed — (b) and (c) sit at AWAITING_CSP_ACTION with no connection until the 14-day cap; (d) Connection:
  REQUESTED and no CSP has named a Technician, rerouting silently until a no-CSP closure or the request expiry (7 days,
  code default); (e) a legacy group waiting for the CSP's date proposal.

### Q2. Why does it happen?

1. **The request goes once and its answer reaches nobody** (core §7.3; S4 §3 "One send"). The booking service keeps no
   record of whether the request landed (A2I S1 §1 Owners). So no system can tell the customer whether her address
   was accepted, because the one fact that answers it is held in Connection Lifecycle OS and in a log line.
2. **Messages run off the address, not the outcome.** "Confirmed", the card and "finding an engineer" go to every
   slot-first booking once the address has a street (S3 §3; actions). The banner's "Booking done" checks only the
   address (actions, banner row). What the customer is told differs from the truth exactly in branches (b)–(d).
3. **No coverage check after payment** (core §7.4); the location check on the wrong-address path ignores its answer
   (S3 §3).
4. **Timers stand in for reconciliation** (core §7.5): the only things that will ever move a refused or failed request
   are the 14-day cap (S4 branch "Outside every zone") and, for an accepted one, the request expiry or a no-CSP
   closure (A2I S7 table). The customer first learns anything when the cancel message arrives.
5. **Downstream silence:** nothing tells the customer when a CSP declines, fails or times out (A2I actions, banner
   row; A2I S7 §3 "What the customer is told").

### Q3. What can change, and what can't?

- Hard limits (CO §5): **cash-flow fit** leads — a customer of uneven cash flow has a booking fee held with no service
  and no date for its return; a design that returns it sooner or tells her when it returns helps. **Platform** test is
  untouched (no change to who owns infrastructure). CSP does not own the customer (CO §5, §7): all customer messaging
  stays Wiom's.
- Settled positions (TR §9 automation over headcount; TR §5 almost no tolerance for per-customer manual handling): the
  fix must be self-serve information, not a CX call-out programme.
- Binding customer principles (CP §9): the decision turns on **states say what is true now** (C3 — "confirmed" is
  written when nothing is confirmed) and **truth before convenience** (P1). It does not change what counts as a state or
  an obligation if done as recommended below (a recorded request outcome is a fact, not a new kind of obligation), so it
  needs no architectural escalation; adding a *new customer-visible booking state* would (CP §9.3) — flagged under
  questions for a person.
- Persona (PER §4): the first-time buyer's first two questions are "does it reach my lane?" and "if not, what happens
  to my money?" — exactly the two this flow leaves unanswered after payment.

### Q4. What else moves if I change it?

- Customer booking state's AWAITING_CSP_ACTION is written at the send (lifecycles row 3); the zero-action window, the
  slot-day check-ins and the 14-day cap arm from it (lifecycles, Clocks; S4 §3). Making the send's *outcome* a recorded
  fact must not change when those timers arm unless intended.
- The request latch (S4 Actions 2): a refused request today is latched and never re-sent; any "correct your
  location" path must release it, or the new address cannot produce a request.
- Connection Lifecycle OS → Demand Allocation OS routing (A2I S1) is unaffected for accepted requests.
- TAS parks the date until a task exists (S2 §3); unaffected.
- The cancel paths (S5) and refunds (S6): a refused booking the customer cancels runs the existing customer cancel
  (full refund on every leg, lifecycles Measures) — no new refund path.
- Cross-workflow (core §8): `serviceability-waitlist` would own a paid booking outside every zone but nothing hands it
  over (core §8 last row; S4 §5). Unchecked beyond that row.

### Q5. What's already broken or unknown nearby?

Hazards the design must not rely on, extend or expose: **ISS-BOOKING-69** (S3 §6, S4 §6 — the trigger reads Booking
status as "paid"; the request outcome must not be read as "paid" either, and the address must not become the last check
before a CSP is asked); **ISS-BOOKING-03** (S3 §6 — the location-change route writes G2_TRIGGERED over any status and
sends no request; a "fix your location" path must not reuse it); **ISS-BOOKING-76** (S1 §6, S5 §6 — day-5 and 14-day
timers count from the account's first-ever payment; the design must not lean on them as the per-booking backstop);
**ISS-INSTALL-01** (S4 §6 — Connection Lifecycle OS takes requests from any caller; don't extend the route).
Unknowns: how many paid bookings never get a connection and why (S4 §7; core §9); whether a team works out-of-zone
paid bookings before the cap (S4 §7); the wording of the delay and confirmation messages (core §9).

### Q6. How would we know it worked?

No metric identifiers are known to me; the analytics layer's definitions govern (EV §4.1). Measures to define/query:
- share of paid bookings whose request outcome (accepted / refused / failed / not sent) is known within minutes of the
  address save — target: all;
- for refused/failed/not-sent bookings: time from address save to the customer being told, and to the refund (today:
  the 14-day cap or day-5 close);
- share of system cancels that are the 14-day cap on a booking with **no** connection (should fall towards zero);
- inbound "where is my booking" chat intents and calls for paid, pre-install bookings;
- conversion of told-out-of-zone customers who correct their location into an accepted request.

### Q7. Is the benefit worth the total cost?

See the recommendation below.

### Q8. What happens outside the normal case?

See the recommendation below.

### Q9. Known and assumed — see below.

### Q10. Is this the right place to intervene?

The symptom shows in `address-to-install` (no CSP came, A2I core §5 first router row), but the information gap — an
answer that reaches nobody, and "confirmed" written regardless — is created at S3/S4 (core §4 journey: J4 → WAIT "Told
confirmed; waits for the 14-day cap"). Fixing it there is an **information-flow** intervention (ST §4, Meadows 6) with a
small **rules** change (ST §4, Meadows 5: what the confirmation message requires); both are stronger than the
**parameter** option of shortening the timers (ST §4, Meadows 12), which would leave the customer just as uninformed,
only for less time. ST §6 "three questions": the "where is my booking" contact is only needed because the outcome is
hidden. Removing a step was considered (Option B: merge the coverage check into the address step) and is part of the
recommendation. One caveat: if most P1-shaped customers actually have an accepted connection that no CSP takes
(branch d), the stronger lever sits in `address-to-install` allocation (Option C) — Q9 tests it.

### Options

| # | Option | Kind |
|---|---|---|
| A | **Shorten the backstop timers** (day-5, 14-day cap, request expiry) so a lost booking is refunded sooner. | Parameter. Cheap; leaves the customer told "confirmed" and silent; leans on ISS-BOOKING-76's account-level clock. Rejected as the main fix. |
| B | **Merge the coverage decision into the address step** (removes the separate, fire-and-forget request as the customer experiences it): the address step is not finished, and nothing says "confirmed", until Connection Lifecycle OS has answered the request. Accepted → the existing confirmation messages. Refused (outside every zone) → the customer is told on the spot that this location is outside service, and offered "correct my location" (re-runs the address pages through the save route, releasing the latch) or "cancel and get my full booking fee back" (the existing customer cancel, with the dialog's wording corrected on this path). Failed call → the booking service retries and holds the confirmation ("we're confirming your address"). The outcome is stored on the booking as a fact. | Removes/merges a step; information flow + rules |
| C | **Intervene downstream, in `address-to-install`**: tell the customer the allocation's progress ("still finding an engineer", "an engineer has taken your booking", rerouted) and the date by which, if no engineer has taken it, the full fee returns automatically. | Different place in the journey (cross-workflow) |
| D | **Intervene upstream, before payment**: check the precise location against the zones on the serviceability page (`customer-acquisition-booking`) so an out-of-zone customer is never charged. | Different place; no folder, unchecked |
| E | **A reconciliation sweep**: periodically compare bookings at AWAITING_CSP_ACTION with Connection Lifecycle OS and, for any with no connection, re-send or tell the customer and cancel with a full refund. | Balancing loop |

### Recommendation: Option B, with Option C's one message as a follow-on

**What changes (rules, states, information, money, who does what):**
- *Information:* the connection request's outcome — accepted, refused (outside every zone), failed, or not sent
  (missing coordinates/street) — becomes a recorded fact on the booking, owned by the booking service as a copy of
  Connection Lifecycle OS's answer (C1: Connection Lifecycle OS owns coverage; the booking stores what it was told).
- *Rules:* the confirmation card, "finding an engineer" and the banner's "Booking done" require an accepted outcome, not
  just a street. Not sent → the customer is asked again for the location pin while still in the chat. Refused → told
  plainly, with two choices (correct location; cancel with full fee back). Failed → retried by the booking service
  until an answer; the customer sees "confirming your address" meanwhile.
- *Money:* no new refund path. A refused customer who cancels uses the existing customer cancel (full refund, every
  leg, lifecycles Measures); the cancel dialog's "won't be refunded" must not show on this path (S5 §3). A refused
  customer who does nothing still reaches the existing 14-day cap, but now knowingly.
- *Who does what:* nobody new. The customer self-serves the correction; no CX or Ops queue.
- *Follow-on (Option C, cross-workflow, unchecked):* once accepted, one dated message telling the customer what happens
  if no engineer takes the booking. Needs the request-expiry and closure rules of A2I S7 as its source; the date is a
  setting whose prod value is UNKNOWN (lifecycles Clocks; A2I S1 §4) — the design names the setting, not a number.

**Q7 — total cost and shifted burden.** Build: moderate — the booking service must keep and act on Connection Lifecycle
OS's synchronous answer, retry a failed call, release the latch for a corrected address, and condition three chat
messages and the banner on the outcome; the app needs an out-of-zone screen and a corrected cancel wording on that path.
Run: negligible. Burden shifts *away* from CX (fewer "is my booking real" contacts) and *onto* the customer only in the
refused case (correct the pin or cancel), which is work only she can do and which today she cannot do at all. Gains: no
paid customer told "confirmed" without a connection; out-of-zone fees returned at the customer's choice instead of at
day 14. Worth it on CO §5 cash-flow fit and CP C3; strains nothing on scale or automation.

**Q8 — cases outside the normal path.**
- *Corrected location still outside every zone:* told again; cancel offered; no loop beyond the customer's choice.
  Hand-off to `serviceability-waitlist` remains absent (core §8) — question for a person.
- *Connection Lifecycle OS slow or down for long:* booking held at "confirming your address"; the existing 14-day cap
  stays the last backstop. Implementation sets how long retries run (a setting, not stated here).
- *Open connection already exists* (S4 branch): Connection Lifecycle OS returns it; recorded as accepted.
- *Unpaid booking reaching the trigger* (ISS-BOOKING-69): unchanged by this design; the recorded outcome must not be
  read as payment.
- *Payment recorded after the request* (S1 branch): the late payment still resets Customer booking state and arms the
  day-5 close (S1 §2) — not fixed here; out of scope but named.
- *Customer changes the address later through the location-change route* (ISS-BOOKING-03): must not be the route for
  "correct my location"; the save route with latch release is.
- *Legacy groups:* their address save sends the request itself (S3 branch); the same outcome rule applies.
- *Abuse:* none new; the cancel is the existing one.
- *Who holds what's left:* a refused booking the customer ignores is held by the existing cap; nobody else.

**Q4 for the recommendation:** Customer booking state's write of AWAITING_CSP_ACTION and the timers armed from it (keep
or move to the accepted outcome — implementation decides, and must not leave a refused booking with no backstop);
the latch; the message templates (message orchestrator); the banner (customer app); Connection Lifecycle OS's answer
contract (unchanged route, ISS-INSTALL-01 not extended). Cross-workflow: `address-to-install` receives the same
accepted requests as today; fewer bookings reach its "waits for the 14-day cap" branch (A2I core §4).

**Q5 for the recommendation — how it avoids leaning on the issues:** does not use Booking status or the outcome as a
payment check (ISS-BOOKING-69); does not reuse the location-change route (ISS-BOOKING-03); does not rely on day-5/14-day
timers for the refused case (ISS-BOOKING-76) — the customer is told at once; adds no cancel or refund path
(ISS-BOOKING-18); does not extend Connection Lifecycle OS's open request route (ISS-INSTALL-01).

### Known and assumed (Q9)

**The assumption that could overturn it:** that a material share of "paid, address given, nothing moved" bookings have
**no connection at all** (refused, failed or never sent: branches a–c). If nearly all of them have Connection:
REQUESTED and simply no CSP taking them (branch d), Option B fixes a rare case and the real lever is Option C plus
allocation in `address-to-install`. A second, smaller one: that the customer is in a live group (if mostly legacy, the
"no date" is the CSP's unmade proposal, A2I S3).

**Data queries to test it** (tables named by owner; exact identifiers to be confirmed in the analytics layer, EV §4):
1. Paid bookings by request outcome:
   `SELECT branch, COUNT(*) FROM (paid bookings, Booking payment status = BOOKING_AMOUNT_VERIFIED, address with street, created in last 90 days) b LEFT JOIN Connection Lifecycle OS connections c ON c.customer = b.customer AND c.created >= b.payment_time GROUP BY CASE WHEN request never latched THEN 'a_not_sent' WHEN c IS NULL THEN 'b_c_refused_or_failed' WHEN c.state='REQUESTED' AND age>48h THEN 'd_no_csp' ELSE 'progressing' END`.
2. Of system cancels (Booking status UNSERVICEABLE_V2), split by path (day-5, 14-day cap, request expiry, no-CSP
   closure) and by whether a connection ever existed; days from payment to cancel.
3. Connection Lifecycle OS / booking-service logs: count of refused-outside-zone and failed request calls per week.
4. Group mix of the paid bookings in query 1 (live vs legacy) — settles the "no date" claim.
5. Whether the 48-hour delay message template exists and was sent (message orchestrator send log for
   NO_CSP_ACTION_YET_DELAYED).

**Questions for a person:** Should a paid out-of-zone booking be handed to `serviceability-waitlist` instead of only
offered a refund? Is a recorded "request outcome" a new customer-visible state (CP §9.3 escalation) or only a fact behind
the existing banner? **Implementation must confirm in code:** that Connection Lifecycle OS answers synchronously with a
distinguishable refusal; every caller of the request trigger; how the latch is set and can be released safely.

### FACTS RELIED ON

1. Every live group picks the date right after paying, before the address; legacy groups have no date page and the CSP
   proposes it after the request — S2 §1; S1 §2 branch "Legacy bookings"; actions "pick an install date".
2. The address pages do not check coverage; the only check is Connection Lifecycle OS's zone lookup — core §7.4; S3 §3.
3. The request is sent once; refusal or failure is only logged; no retry; the latch is set — S4 §2–3; core §7.3.
4. Customer booking state moves to AWAITING_CSP_ACTION when the request is sent, whatever the answer — lifecycles,
   Customer booking state transitions; S4 Actions 2.
5. Acknowledgement, confirmation card and "finding an engineer" are sent once the address has a street, whether the
   request went, was refused or failed — actions "Chat: save the address"; S3 §3.
6. The banner's "Booking done" checks only the address — actions, banner row.
7. Without coordinates the booking service logs an alert and sends nothing — S3 §3.
8. Day-5 auto-close fires while Customer booking state is PAID_NOT_CONFIRMED; 14-day cap; request expiry 7 days (code
   default; prod UNKNOWN) — lifecycles, Clocks; A2I S1 §4.
9. Every system cancel path refunds the booking payment in full — lifecycles, Measures; S5 table.
10. The cancel dialog says the fee won't be refunded; the checkout promises it back if no net — S5 §3; S1 §3.
11. A refused booking stays with no connection until the 14-day cap; `serviceability-waitlist` receives nothing — S4 §1,
    §5; core §8.
12. The 48-hour zero-action window moves AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED with a delay message — A2I
    lifecycles (Customer booking state rows); message wording UNKNOWN — core §9.
13. Nothing tells the customer when a CSP declines, fails or times out and the booking reroutes — A2I actions, banner
    row; A2I S7 §3.
14. The booking service keeps no record of whether the request landed — A2I S1 §1.
15. The location-change route writes G2_TRIGGERED and sends no request — S3 §2 branch; lifecycles Booking status row.

### Files read (P1)

Guide; core (all); actions (all); lifecycles (all); S4, S3, S5 (router: "Address saved, told confirmed, no CSP ever
called"); S2 (upstream of S3, for the "no date" claim); S1 (for the timers' clock and the legacy branch); A2I core
(hand-off, §8); A2I S1 (the part that crosses); A2I actions, Customer section (what the customer sees after the
request); A2I lifecycles, Customer booking state rows (zero-action window, by grep); `03-interdependence-context/README.md`;
CO, TR, CP, CSPP §2 and §11, ST, EV, PER.

---
## P2. CX: "She says she cancelled; my screen shows the booking heading to install. Which record do I believe before I refund?"

### Checking the reporter's claims first

| Claim | What the folder says |
|---|---|
| "If I refund her now" | **There is no such tool.** No Wiom Hub screen cancels a booking or refunds a booking fee; the Refund Requests queue never lists a booking-fee refund (actions, Wiom CX team; core §7.10; S6 §2 "No answer ever comes"). The only refund a CX user can raise is a plan refund, which — once the first plan exists — can refund the booking transaction that a cancel also refunds (ISS-BOOKING-22; actions, "review refund requests"; S6 §2 branch "After the first plan exists"). "Refunding her now" is therefore either impossible or a route to a double refund. |
| "My screen shows her booking moving toward an install, with no cancellation anywhere" | Plausible, for at least four different reasons the folder names (Q1). Which screen matters: Booking Detail reads the booking service's status and its own copy of the date, and the CSP's name from Connection Lifecycle OS's newest connection; Installation Journey reads the install tasks through the CSP gateway (A2I actions, Wiom CX team). They can disagree; nothing reconciles them (core §1; A2I core §7.2). |
| "She already cancelled" | Plausible but unverifiable on today's screens: a customer cancel **deletes and re-inserts** the booking and clears its address, date, Wi-Fi name, group, install marker and event times (lifecycles, Booking intro and BOOKING_CANCELLED row; S5 Actions 2), so the cancel leaves little history; a refused cancel **looks done** in the app because the app ignores the reply's body (actions, cancel row). |
| "A Technician may still turn up" | Real even after a successful cancel: the named Technician gets no cancel event and the Technician's app may still show the task as new (A2I actions, cancel row; A2I S7 §3 "What the CSP is told"). |
| "She wants the fee back today" | If her cancel took, refund requests for every leg were already sent at the cancel, in full (lifecycles, Measures; S5 table); timing is the legacy payment service's, which nobody watches (S6 §3). |

### Q1. Where does this problem live?

- **Steps:** S5 (cancellation) — the customer cancel routine and its record; S6 (refund) — what staff can see of the
  refund; S1 for the writers that can revive a cancelled booking. Across the hand-off: A2I S7 (what a cancel does to
  the connection, the install task and the Technician).
- **Actors:** Wiom CX team (actions, "Wiom Hub: search a booking"; A2I actions, "view the booking detail", "view the
  installation journey"); Customer (actions, "cancel the booking").
- **Records:** Booking status (BOOKING_CANCELLED) and Booking payment status (COMPLETED_REFUND) — booking service;
  Connection (REQUESTED → DEACTIVATED / PENDING_INSTALL → PENDING_DEACTIVATION) — Connection Lifecycle OS; Install task
  (→ CANCELLED_BY_CUSTOMER) — TAS (lifecycles; A2I S7).
- The four ways the folder allows "she cancelled" and "my screen shows install" to both be true:
  1. **Her cancel was refused** and the app showed it as done (actions, cancel row). Booking really is live.
  2. **Her cancel took, then something revived the booking:** a repeat booking-payment message writes VERIFIED over a
     cancelled status and BOOKING_AMOUNT_VERIFIED over a refund status (ISS-BOOKING-03; lifecycles, NO_STATUS → VERIFIED
     and INITIATED/COMPLETED_REFUND → BOOKING_AMOUNT_VERIFIED rows); naming the Wi-Fi revives BOOKING_CANCELLED to
     ADDRESS_PENDING (lifecycles); a date accept writes over any status, a cancelled one included (ISS-INSTALL-04, S2 §6);
     the open status route writes any value (ISS-BOOKING-20).
  3. **A new booking on the same mobile number overwrote the cancelled one**: one booking record per mobile number; a
     repeat create or a lookup recreates it (lifecycles, Booking intro; ISS-BOOKING-02, S1 §6). Wiom Hub searches by
     mobile number and shows one card (actions, search row).
  4. **The booking side cancelled but the CSP side did not hear:** the cancellation to Connection Lifecycle OS is a
     one-way message whose failure is only logged, and it is refused from any state but REQUESTED and PENDING_INSTALL
     (lifecycles, Connection; "Stays in step … by one-way messages only"). The Installation Journey then shows a live
     task while Booking status reads BOOKING_CANCELLED.

### Q2. Why does it happen?

- **No durable record of a cancel.** Booking status is the only cancel record; the cancel wipes the event times and the
  record can be overwritten by later writers with no guard (S5 §3 "No guard"; ISS-BOOKING-03, -18, -20; ISS-INSTALL-04).
  The Refund section's time reads "N/A" for current bookings and the cancel wipes the event map (S6 §3).
- **Two copies of progress, nothing reconciles** (core §1; A2I core §7.2). The booking service holds the cancel; TAS and
  Connection Lifecycle OS hold the install. CX sees each on a different tab.
- **The customer's view is not the record's view:** the app ignores the cancel reply (actions, cancel row); the chat's
  refund-status answer says "completed" at once after a customer cancel, before any refund (actions, refund-status row;
  S6 §2 branch).
- **Staff have no tools** (core §7.10): no cancel, no refund re-send, no single "is this booking live?" verdict. Wiom
  Hub labels mislead: a refunded booking reads "Booking Fee Paid"; "Completed Refund" may be the cancel's own write
  before any money moved; every BOOKING_CANCELLED reads "cancelled by customer" (actions, search row; A2I actions,
  booking detail row).
- **The Technician is not told** of a cancel (A2I S7 §3).

### Q3. What can change, and what can't?

- CO §5: **cash-flow fit** — a customer who cancelled is owed her fee promptly; **platform** untouched; the CSP does not
  own the customer, so the cancel's truth stays with Wiom's booking service.
- TR §9 and §5: no design that needs a CX person to adjudicate each disagreement by hand; CSPP §3/§11 "if a case needs
  someone's judgement to come out right, the rule is wrong" points the same way.
- CP §9, turning on **one fact, one owner** (C1: the booking's cancellation is the booking service's fact; the
  connection's and task's states are Connection Lifecycle OS's and TAS's — CX should never have to choose between them)
  and **value is never silently absorbed** (P7: the refund must be decided and recorded, once). A per-booking cancel
  and refund record is a record of facts the system already owns, not a new kind of obligation; whether a cancelled
  booking may ever be revived is a rule change that arguably changes what BOOKING_CANCELLED *means* (C3, CP §4) — flagged
  for a person.

### Q4. What else moves if I change it?

- The customer cancel's writes: Booking status, Booking payment status → COMPLETED_REFUND at once, refund requests for
  three legs, the cancellation to Connection Lifecycle OS, the wipe of address/date/event times (lifecycles; S5).
- Every other cancel path shares the second routine (S5 §1); nine paths in all (core §7.6).
- Connection Lifecycle OS and TAS on a cancellation: connection ended or parked; install task cancelled; allocation
  released before acceptance; CSP card closed (A2I S7 second diagram).
- Wiom Hub's search and Booking Detail (actions; A2I actions) and the chat's refund-status answer (S6).
- Writers that revive a cancelled booking (S1 payment handler; S2 date accept; the Wi-Fi naming in `address-to-install`;
  the open route).
- Cross-workflow (core §8 "Shared … the customer's cancel"; A2I core §8): `address-to-install` owns what the cancel does
  to the connection, task and CSP; `recharge-to-isp-renewal` owns plan refunds that can reach the booking transaction.
  Unchecked beyond those rows.

### Q5. What's already broken or unknown nearby?

ISS-BOOKING-18 (no already-cancelled guard; each cancel re-sends refunds — S5 §6, S6 §6), ISS-BOOKING-20 (open routes
cancel/refund or write any status — S5 §6), ISS-BOOKING-03 (repeat payment message revives a cancelled booking — S1 §6),
ISS-BOOKING-02 (mobile number as booking key — S1 §6), ISS-BOOKING-22 (booking transaction refundable as a plan from
Wiom Hub — S6 §6), ISS-INSTALL-04 (date accept writes over a cancelled status — S2 §6), ISS-INSTALL-01 (anyone can send a
customer cancellation — S5 §6), ISS-INSTALL-12 (Hub search carries the Handshake code and Wi-Fi password — S6 §6),
ISS-INSTALL-17 (double closure — S6 §6). Unknowns: whether the legacy payment service refuses a second refund (core §9;
S6 §7); who answers customers who phone to cancel (S5 §7); who sends mark-cancel messages (S5 §7).

### Q6. How would we know it worked?

- Share of CX contacts about a booking where the agent can state "cancelled at T by X / not cancelled" from one screen
  (sample-audited); handle time on cancel/refund contacts.
- Count of bookings where Booking status is cancelled but the connection is still REQUESTED/PENDING_INSTALL, or the
  install task is still open, older than a short window — target near zero.
- Count of bookings whose status moved from a negative (cancelled) value to a live one — target zero.
- Count of booking transactions refunded more than once (booking-fee leg plus any plan refund on the same transaction).
- Technician visits to bookings cancelled before the visit (TAS task events after a booking cancel).

### Q10. Is this the right place to intervene?

The symptom shows at CX (core §5 router: "Where a booking's history is" → S5, S1, S6; "Staff cannot see or act on a
booking's refund"), but it starts upstream at the cancel itself: a cancel that is not durably recorded, can be refused
silently, and can be undone by later writers. Giving CX a refund button (Option C) intervenes at the weakest point and
adds a tenth cancel/refund door on top of ISS-BOOKING-18. The leverage is **information flow** (ST §4, Meadows 6: one
recorded truth both CX and the customer read) and **rules** (Meadows 5: a cancelled booking stays cancelled; a cancel
is "done" only when recorded). ST's governing line applies: CX's repeated manual adjudication marks a missing loop.

### Options

| # | Option | Kind |
|---|---|---|
| A | **One cancellation-and-refund record per booking** (append-only, keyed by booking, not mobile number): who/what cancelled, when, by which path, the cancellation's answer from Connection Lifecycle OS, each refund leg requested and each result from the legacy payment service. Every cancel path writes it and checks it first (a second cancel finds the first and sends no new refund). Wiom Hub shows it beside the connection and install-task state with one verdict: *live*, *cancelled and ended on both sides*, or *cancelled here, still open there (re-sending)*. | Merge: one record replaces nine paths' private writes; information flow + rules |
| B | **Make the cancel truthful at the source** (different place: the customer app, S5): the app reads the cancel reply and shows refused vs done; the booking service reports "cancelled" only once it has recorded the cancel; the chat's refund-status answer reads the refund legs' real results instead of the cancel's own COMPLETED_REFUND write. | Different place in the journey |
| C | **Give CX a cancel/refund tool in Wiom Hub**, routed through the customer cancel routine with a "CX on behalf of customer" source. | Adds a path; leans on ISS-BOOKING-18/-20 unless A exists first |
| D | **A reconciliation loop**: compare Booking status with the connection and the install task; re-send a lost cancellation; alert when a cancelled booking still has an open task; tell the named Technician (cross-workflow, `address-to-install`). | Balancing loop |
| E | **Forbid reviving a cancelled booking**: once cancelled, every later writer (payment message, date accept, Wi-Fi naming, status route) is refused or starts a new booking. | Rules |

### Recommendation: Option A, with B's reply-reading and E's "no revival" rule as part of it; D's re-send folded in

**What changes:**
- *State/record:* one per-booking cancellation-and-refund record, owned by the booking service. It holds facts already
  produced today (the cancel, its source, the cancellation's answer, refund requests and results) that are now wiped or
  overwritten. It is keyed by booking, so a new booking on the same number cannot erase it (avoids ISS-BOOKING-02).
- *Rules:* every cancel path writes the record and checks it first — an existing cancel means no second refund request
  (closes the gap ISS-BOOKING-18's hazard names: "must not add a cancel path without one shared refund record"). A
  cancelled booking cannot be revived by a later write; a returning customer makes a new booking (CP P5 "facts carry,
  judgements are made again"). The cancellation to Connection Lifecycle OS is re-sent until answered; its answer is
  stored.
- *Information:* Wiom Hub's Booking Detail shows the record and the CSP-side state side by side with one verdict; the
  customer app shows whether her cancel was accepted; the chat's refund answer reads the legs' results.
- *Money:* no new refund path; CX never refunds a booking fee by hand, and the plan-refund back door to the booking
  transaction (ISS-BOOKING-22) is named as something CX must not use — implementation should close it.
- *Who does what:* CX reads one verdict and tells the customer the truth. If there is no cancel on record, her cancel
  did not take: CX tells her to cancel in the app now (full refund on every leg, lifecycles Measures). If there is one,
  CX quotes when the refund was requested and its status. No judgement call is needed.
- *Cross-workflow follow-on (unchecked, `address-to-install`):* the named Technician receives the cancel (A2I S7 §3 gap);
  without it the "Technician turns up next week" fear stays real even when every record is right.

**Q7 — total cost and shifted burden.** Build: moderate-to-large — a new record written by nine paths, a guard on each,
revival writers made to respect it, a Hub view, an app change to read the cancel reply, a re-send loop. Run: small.
Burden moves *off* CX (no adjudication, no hand refunds) and *off* the customer (no need to prove she cancelled). Gains
are also money: no double refunds through repeat cancels or the plan back door. Strains automation positively; no hard
limit strained.

**Q8 — cases outside the normal path.**
- *Cancel after the Handshake:* Connection Lifecycle OS refuses once ACTIVE, but the booking service still cancels and
  refunds today (A2I actions, cancel row; A2I S7 branch). The record shows "refused by CSP side: installed"; whether the
  booking-side cancel and refund should then stand is a rule for a person.
- *Cancel refused because the booking is already cancelled or installed* (ISS-BOOKING-18): the record answers it; the app
  says so.
- *Customer who phones and cannot use the app:* no staff cancel tool exists (S5 §7 unknown). Option C becomes safe only
  after A; question for a person.
- *Legacy payment service never answers a refund:* record shows "requested, no result"; nobody holds it today (S6 §2) —
  the record makes it visible; who chases it is a question for a person.
- *Wiom-side and system cancels* (timers, closures): they write the same record, so CX sees "cancelled by the 14-day
  cap" instead of the misleading "cancelled by customer" (A2I actions, booking detail row).
- *Abuse:* a customer falsely claiming a cancel is answered by the record; anyone can send Connection Lifecycle OS a
  cancellation (ISS-INSTALL-01) — the record must store the booking service's own cancel, not trust an inbound one.
- *Second booking on the same number after a cancel:* separate record; Hub must list bookings for the number, not one
  card.

**Q4 for the recommendation:** all nine cancel paths (S5), both cancel routines, the refund requests and results (S6),
the payment handler and date accept that revive bookings (S1, S2), the Wi-Fi naming in `address-to-install`, Wiom Hub's
search and Booking Detail, the chat's refund answer, the app's cancel screen, the cancellation message to Connection
Lifecycle OS. The 14-day cap, day-5 close and closures already skip a cancelled booking (lifecycles); the older 14-day
entry and request expiry check only payment status (lifecycles) — they must read the new record instead.

**Q5 for the recommendation:** designed to remove reliance on ISS-BOOKING-18, -03, -02 and ISS-INSTALL-04, -17 rather
than lean on them; adds no open route (ISS-BOOKING-20); does not widen the Hub search, which already leaks the Handshake
code and password (ISS-INSTALL-12) — the record view must carry neither; does not treat an inbound cancellation as the
customer's act (ISS-INSTALL-01).

### Known and assumed (Q9)

**The assumption that could overturn it:** that the disagreement CX sees comes mainly from the booking-service side
(refused cancels shown as done, revivals, overwrites by a new booking). If instead it comes mainly from cancellations
that never reach the CSP side (reason 4), the cheaper first fix is Option D's re-send and the Technician notice in
`address-to-install`, with the record second. Also assumed: that the legacy payment service does *not* reliably refuse
duplicate refunds (core §9 UNKNOWN) — if it does, the money risk of the status quo is smaller, though the CX truth problem
remains.

**Data queries:**
1. Bookings whose Booking status went from a negative value to a non-negative one (status history or event log, if any
   exists; else snapshots by day), grouped by the writer (payment message, date accept, Wi-Fi naming, status route).
2. Customer cancel requests answered with a refusal (booking-service request logs) vs those the app displayed as done.
3. `bookings WHERE Booking status IN (BOOKING_CANCELLED, UNSERVICEABLE_V2) JOIN connections ON customer WHERE connection.state IN (REQUESTED, PENDING_INSTALL) AND connection.updated < cancel_time` — cancelled here, open there; and the same joined to TAS install tasks still open.
4. Booking transactions with more than one refund request or completion (legacy payment service records joined to the
   customer backend's plan refunds on the same transaction).
5. TAS install-task arrivals or step events after the booking's cancel time.

**Questions for a person:** May a cancelled booking ever be revived, or must the customer always start a new booking?
Should a cancel after install stand on the booking side? Who chases a refund with no result? Should CX get a cancel tool
once the record exists? **Implementation must confirm in code:** every writer of Booking status and Booking payment
status; whether the cancel reply carries a refusal the app can read; whether the cancellation call returns a usable
answer.

### FACTS RELIED ON

1. No Wiom Hub screen cancels a booking or refunds a booking fee; the Refund Requests queue holds plan refunds only — actions (Wiom CX team); core §7.10; S6 §2.
2. A plan refund can refund the booking transaction once the first plan exists (ISS-BOOKING-22) — actions, refund requests row; S6 §2, §6.
3. A refused cancel looks done; the app ignores the reply — actions, cancel row; S5 §3.
4. A customer cancel deletes and re-inserts the booking and clears address, date, Wi-Fi, group, install marker and event times — lifecycles Booking intro and BOOKING_CANCELLED row; S5 Actions 2.
5. The customer cancel writes COMPLETED_REFUND at once and sends refund requests for all legs in full — lifecycles, Booking payment status row; Measures; S5 table.
6. Repeat booking-payment message writes VERIFIED over a cancelled status and BOOKING_AMOUNT_VERIFIED over refund statuses (ISS-BOOKING-03) — lifecycles; S1 §6.
7. Naming the Wi-Fi revives BOOKING_CANCELLED to ADDRESS_PENDING — lifecycles, Booking status transitions.
8. A date accept writes over any status, a cancelled one included (ISS-INSTALL-04) — S2 §6.
9. The open status route writes any value (ISS-BOOKING-20) — lifecycles; S5 §6.
10. One booking record per mobile number; a repeat create/lookup overwrites (ISS-BOOKING-02) — lifecycles Booking intro; S1 §6.
11. The cancellation to Connection Lifecycle OS is one-way, sent once, failure logged; accepted only from REQUESTED or PENDING_INSTALL — lifecycles, Connection.
12. The named Technician gets no cancel event; the Technician's app may still show the task as new — A2I actions, cancel row; A2I S7 §3.
13. Booking Detail reads booking service status and its own date, CSP from Connection Lifecycle OS's newest connection; Installation Journey reads tasks via the CSP gateway; every BOOKING_CANCELLED reads "cancelled by customer" — A2I actions, Wiom CX team.
14. Hub search labels a refunded booking "Booking Fee Paid"; "Completed Refund" may be the cancel's own write; refund time "N/A" for current bookings — actions, search row; S6 §3.
15. No cancel or refund path checks an earlier cancel; each re-sends refunds (ISS-BOOKING-18) — core §7.6; S5 §3.
16. Whether the legacy payment service refuses a second refund is UNKNOWN — core §9; S6 §7.
17. Connection Lifecycle OS refuses a cancel once ACTIVE while the booking service still cancels and refunds — A2I actions, cancel row; A2I S7.

### Files read (P2)

Guide; core; actions; lifecycles; S5, S1, S6 (router: "Where a booking's history is" and "Staff cannot see or act on a
booking's refund"); S2 (for ISS-INSTALL-04, the date accept over a cancelled status); A2I core §8; A2I actions, Customer
(cancel row) and Wiom CX team sections; A2I S7 (what a cancel does on the CSP side — the part that crosses); CO, TR, CP,
CSPP §2–3 and §11, ST, EV.

---
## P3. Ops: "Paid bookings sit for days with no install date and no explanation; were the addresses checked? Will they quietly refund and close themselves?"

### Checking the reporter's claims first

| Claim | What the folder says |
|---|---|
| Ops pulls "the list of paid bookings" | No actor in this folder is a Wiom Ops user and no screen here lists bookings (core §2 actors: Customer, Wiom CX team, Settings user). The list must come from data outside the folder's interfaces; what it filters on is unknown (Q9). |
| "No install date against them" | Every live group picks a date right after paying (S2 §1), so a paid live-group booking without a date is unusual. A paid booking with no date is one of: a **legacy group** (the CSP proposes the date after the request, S2 §1); a customer who **left the date page** (it reopens on next launch; the date reminders send nothing, S2 branch "The customer leaves"; lifecycles Clocks "journey guardian"); or a booking **already cancelled** — every cancel clears the address, date and event times (S5 Actions 2), and a system cancel leaves Booking payment status at BOOKING_AMOUNT_VERIFIED until the legacy payment service answers (lifecycles, "Stays in step by"), so it still looks paid. A further trap: CUSTOMER_SLOT_CONFIRMED does not mean a date exists for the zero-deposit live groups (lifecycles, Booking status intro; core §7.2). The list may be mixing these. |
| "Can't tell whether those addresses were ever checked and found fine" | True. The address pages never check coverage; the only check is Connection Lifecycle OS's zone lookup at the request, and a refusal or failure is only logged (core §7.4; S3 §3; S4 §2–3). The booking service keeps no record of whether the request landed (A2I S1 §1). The only trace of "checked and fine" is the existence of a connection in Connection Lifecycle OS. |
| "An address problem nobody has told the customer about" | True as built: the refusal reaches nobody and the customer was told "confirmed" (S4 branch "Outside every zone"; actions, "Chat: save the address"). |
| "The fee may already have been sent back and the booking closed on its own, without anyone deciding" | True: the day-5 auto-close, the 14-day cap, the older 14-day refund entry, the request expiry and the no-CSP closure all cancel and refund in full with no person involved (S5 table; lifecycles Clocks). Every system cancel writes UNSERVICEABLE_V2 "whatever the cause" (lifecycles, Booking status), so afterwards nobody can tell which rule closed it or why. And because the day-5 and 14-day clocks run from the **account's** first-ever payment, they can close a booking at once, never, or while a CSP is working it (ISS-BOOKING-76; S1 branches). The reporter's remedy implied — someone deciding each case — is not what the principles call for (Q3). |

### Q1. Where does this problem live?

- **Steps:** S4 (the request's outcome is not recorded), S5 (automatic closes that record no cause), with S2/S3 upstream
  (date and address that can be missing without anything acting on it).
- **Actor:** none in this folder — Ops has no interface here (core §2). The affected actors are the Customer (told
  nothing) and the Wiom CX team (sees no cause, actions Wiom CX team).
- **Records:** Customer booking state (PAID_NOT_CONFIRMED / AWAITING_CSP_ACTION / CANCELLED_REFUND_INITIATED — one per
  account, never reset, ISS-BOOKING-76; lifecycles); Booking status (UNSERVICEABLE_V2 for every system cancel);
  Connection (exists or not).
- The "silent" paid bookings split by the same branches as P1 (not sent, refused, failed, REQUESTED with no CSP,
  legacy awaiting a CSP proposal), plus the cancelled-but-looks-paid ones the list may include.

### Q2. Why does it happen?

- **Timers stand in for reconciliation** (core §7.5): there is no loop that notices "paid, address in, no connection"
  and acts on the cause; the timers act on the clock instead, on an account-level clock (ISS-BOOKING-76).
- **The cause is never recorded:** the request outcome is a log line (S4); every system cancel writes the same
  UNSERVICEABLE_V2 (lifecycles); Customer booking state is not written by the customer cancel, Wiom-side cancel, older
  14-day entry or request expiry, so it disagrees with Booking status "in every direction" (lifecycles, "Stays in step
  by").
- **Two worlds, no reconciliation** (core §1): whether an address was "found fine" lives in Connection Lifecycle OS;
  Ops' list (presumably booking-side) cannot see it.
- **Nothing tells anyone** — customer (S4), CX (actions), or a team (S4 §7 unknown: "whether a team works out-of-zone
  paid bookings before the 14-day cap").

### Q3. What can change, and what can't?

- CO §4 Operational and §5 test 5, TR §5 and §9: per-booking manual review breaks the arithmetic; a design where Ops
  decides each stuck booking fails the settled automation-over-headcount position. CSPP §3, §11 and its governing line:
  "if a case seems to need someone's judgement to come out right, the rule is wrong". CP §7 settled: "Extend the case,
  we are nearly there. No." So the answer is not "a person decides before the refund"; it is "the rule decides on the
  real cause and records it".
- CP §9, turning on **value is never silently absorbed** (P7 and the governing line: money "may continue, convert,
  return or end, but the system must choose which and record that it chose") — today the system chooses (full refund)
  but does not record why — and **states say what is true now** (C3: UNSERVICEABLE_V2 for a booking that was never
  checked for serviceability hides several meanings behind one label). Splitting UNSERVICEABLE_V2 into new statuses
  would change what counts as a state (CP §4, §9.3) — escalate; recording a *cause* beside the existing status does not.
- CO §5 cash-flow fit: an automatic full refund is the customer-friendly default and should stay; the defect is when and
  why it fires, not that it fires.

### Q4. What else moves if I change it?

- The five automatic close paths and their shared routine (S5); the refund legs (S6); the cancellation to Connection
  Lifecycle OS that each sends, which ends the connection and the install task even mid-install (lifecycles,
  Customer booking state rows; A2I S7 table).
- Customer booking state's arming of reminders, day-5 close and 14-day cap (lifecycles Clocks; S1 §3).
- `address-to-install` closures (no CSP findable, tries exhausted, request expiry, final task cancelled), which are
  handed here for refund (core §8 "In" row; A2I S7). The A2I folder also notes a CSP exit leaves bookings waiting for the
  14-day cap with the booking service never told (A2I core §8, `csp-exit-journey` row) — a further silent-paid cohort,
  unchecked here.
- The message orchestrator templates (cancel messages per path, S5 table).
- Ops' list and any dbt model behind it (outside the folder; unchecked).

### Q5. What's already broken or unknown nearby?

ISS-BOOKING-76 (account-level clock — S1 §6, S5 §6: "must not rely on these timers per booking"); ISS-BOOKING-69 (unpaid
booking reaching a CSP — S2 §6, S4 §6: "paid" must not be read off Booking status, which matters for any "paid
bookings" list); ISS-BOOKING-18 (repeat cancels re-send refunds — S5 §6); ISS-INSTALL-17 (no-CSP booking closed twice —
S6 §6, A2I S7 §6); ISS-BOOKING-03 (statuses do not only move forward — S1 §6). Unknowns: prod values of the day-5,
14-day and request-expiry timers (core §9; lifecycles Clocks); how many paid bookings never get a connection (core §9;
S4 §7); whether any team works them (S4 §7; A2I S7 §7).

### Q6. How would we know it worked?

- Every paid, uninstalled booking carries a recorded *where it is and why* (share with a known stage = all);
- every automatic close carries a recorded cause; distribution of causes per week;
- share of automatic closes that fired on a booking with an active CSP-side task (should be zero: the ISS-BOOKING-76
  failure);
- median time from "cannot proceed" (refused / not sent / no CSP) to the customer being told, and to the refund;
- Ops' weekly "silent" list shrinks to bookings whose cause is genuinely "waiting on the CSP within its window".

### Q10. Is this the right place to intervene?

The symptom shows in Ops' weekly list, downstream of everything. The obvious intervention — a review queue for Ops
before any auto-close — acts at the wrong place and in the wrong way: it adds per-booking manual handling (TR §5, §9),
and ST's governing line reads exactly this ("people have to keep intervening for something to work") as the locator of
a missing loop, not as the fix. The missing loop is at S4/S5: a **balancing loop** (ST §4, Meadows 8) that monitors
each booking's actual blocker and acts on it, fed by an **information flow** (Meadows 6) that records the cause. Removing
a step is possible too: the timers as the main mechanism can be retired in favour of cause-driven closes, keeping one
per-booking backstop.

### Options

| # | Option | Kind |
|---|---|---|
| A | **Ops review queue**: stuck paid bookings go to an Ops queue before any automatic close; a person decides refund/close/chase. | Adds a human step. Fails TR §9 / CSPP §11; not recommended. |
| B | **Record the cause, act on the cause** (balancing loop): each paid, uninstalled booking carries a derived *blocker* from owned facts — payment recorded? date? address with street and coordinates? request outcome (accepted / refused outside every zone / failed / not sent)? connection state? — and each blocker has an automatic rule: not sent → ask the customer for the missing piece; refused → tell the customer and offer correct-location or full refund (P1's design); failed → retry; accepted, no CSP → leave to `address-to-install`'s request expiry/closure. Every automatic close records its cause. The day-5/14-day timers stay only as a last backstop, counted per booking, not per account. | Information flow + balancing loop; replaces the timers as the main mechanism (removes a step's role) |
| C | **Fix the timers' clock only**: count day-5 and 14-day from this booking's payment, not the account's. | Parameter/rule; fixes premature or missing closes (ISS-BOOKING-76) but leaves causes unrecorded and customers untold |
| D | **Upstream: no out-of-zone paid bookings** — precise-location zone check before payment (`customer-acquisition-booking`, no folder). | Different place; removes one cause entirely; unchecked |
| E | **Ops visibility only**: a report joining booking-service and Connection Lifecycle OS data to label each silent booking's branch. | Information only; useful for diagnosis, but leaves the customer and the rules unchanged |

### Recommendation: Option B (with C's per-booking clock as part of it; E as the first, cheap step to size it)

**What changes:**
- *Information:* a per-booking blocker, derived from facts each system already owns (C1: the booking service stores
  the request outcome Connection Lifecycle OS gave it; it does not author coverage). Every automatic close records
  which rule fired and why, alongside the existing UNSERVICEABLE_V2 — no new status values (avoids a CP §9.3 change;
  question for a person if Ops wants distinct statuses).
- *Rules:* close and refund by cause, promptly and automatically, with the customer told the cause in plain words:
  refused outside every zone → P1's flow; not sent for a missing piece → the customer is asked for it, and only if it
  never arrives does a backstop close with a full refund; failed → retried. The remaining timers count from **this
  booking's** payment (removes reliance on ISS-BOOKING-76) and never close a booking with an active CSP-side task.
- *Money:* unchanged in amount — every automatic close stays a full refund (lifecycles Measures); what changes is that
  the system records which rule returned it (CP P7).
- *Who does what:* Ops stops triaging individual bookings; it watches the distribution of causes and owns the rule
  settings (which values — a setting, not stated here). The customer is told; CX sees the cause.

**Q7 — total cost and shifted burden.** Build: moderate-to-large (a derived blocker, a recorded cause on the shared
cancel routine, a per-booking clock, outcome-driven messages; shares most of its parts with P1's recommendation and
P2's cancel record, so the three together cost less than apart). Run: small. Burden moves off Ops (weekly manual list
and worry) and off CX (unexplained closes), onto the customer only where a missing piece is genuinely hers to supply.
The first step, Option E's report, is cheap and settles the size (Q9) before the rest is built.

**Q8 — cases outside the normal path.**
- *Late payment after the request* (S1 branch): today resets Customer booking state and arms a day-5 close against a
  booking a CSP is working. Under B the per-booking clock and "never close with an active CSP-side task" rule stop it;
  implementation must confirm Customer booking state is not the trigger.
- *Second booking on the same account* (ISS-BOOKING-76): per-booking clock; facts carry, the old clock does not (CP P5).
- *Unpaid booking that reached a CSP* (ISS-BOOKING-69): the blocker reads payment from Booking payment status, not
  Booking status; such a booking shows "payment not recorded" and is not refunded money it never paid.
- *Zero-fee and group H bookings* (S1 branches): no Customer booking state today; the blocker must not assume one.
- *A CSP exits mid-install* (A2I core §8): booking service never told; blocker reads the connection state, so the cause
  shows — cross-workflow, unchecked.
- *No-CSP double closure* (ISS-INSTALL-17): the shared cancel record from P2 prevents the second refund; without it, B
  must not add a close path (ISS-BOOKING-18).
- *Legacy payment service never answers a refund:* the cause and request are recorded; who chases is a question for a
  person (S6 §2).

**Q4 for the recommendation:** S4's outcome recording (as P1), S5's shared cancel routine (cause field and guard),
the timers and their clock (S1, lifecycles Clocks), message templates per cause, Wiom Hub's Booking Detail (cause
shown), `address-to-install`'s closures (they must pass their cause through, core §8 "In" row), and Ops' reporting.

**Q5 for the recommendation:** does not rely on the account-level timers (ISS-BOOKING-76) or on Booking status as
"paid" (ISS-BOOKING-69); adds no cancel path without the shared refund record (ISS-BOOKING-18, ISS-INSTALL-17);
does not read statuses as forward-only (ISS-BOOKING-03).

### Known and assumed (Q9)

**The assumption that could overturn it:** that Ops' "silent paid bookings" are mostly *live* bookings with a real
blocker. If the list is mostly bookings already cancelled by a system path (date and address wiped, payment status still
BOOKING_AMOUNT_VERIFIED until the refund answer), or legacy bookings legitimately waiting for a CSP proposal, the problem
is the list's definition and Option E (visibility, a corrected query) is most of the fix. Second: that automatic closes
today often fire on the wrong booking or too early (ISS-BOOKING-76) — if rare, C's clock fix drops in priority.

**Data queries:**
1. Classify Ops' list: for each "paid, no install date" booking, Booking status (negative = already cancelled),
   Booking payment status, group (live vs legacy), Customer booking state, whether a connection exists and its state:
   `SELECT status_bucket, group_family, has_connection, connection_state, COUNT(*) FROM ops_list l JOIN bookings b … LEFT JOIN connections c ON c.customer=b.customer AND c.created>=b.payment_time GROUP BY 1,2,3,4`.
2. System closes in the last 90 days by path (day-5, 14-day cap, older 14-day entry, request expiry, no-CSP closure,
   tries exhausted) — inferred from cancel message type or event logs, since Booking status is UNSERVICEABLE_V2 for all.
3. Day-5 or 14-day closes where the account's first-payment time predates this booking's payment (ISS-BOOKING-76), and
   closes where TAS had an open task with a named Technician at close time.
4. Refused/failed request log counts per week (as P1 query 3).
5. Time from payment to refund completion per path (legacy payment service results joined to the booking).

**Questions for a person:** Which list does Ops pull, and from which model? Does Ops want distinct cancelled statuses
(an architectural change) or a cause beside UNSERVICEABLE_V2? Should a paid out-of-zone booking go to a waitlist
instead of a refund? **Implementation must confirm in code:** the inputs each automatic close reads; whether every close
path can carry a cause; whether the timers can be re-keyed per booking without breaking `address-to-install`'s use of
Customer booking state (A2I lifecycles).

### FACTS RELIED ON

1. Folder actors are Customer, Wiom CX team, Settings user; no Ops interface — core §2.
2. Every live group picks the date right after paying; legacy groups get a CSP proposal after the request — S2 §1.
3. A customer who leaves the date page keeps no date; date reminders send nothing — S2 branch; lifecycles Clocks.
4. Every cancel clears address, date and event times — S5 Actions 2; lifecycles BOOKING_CANCELLED/UNSERVICEABLE_V2 rows.
5. A system cancel leaves Booking payment status at BOOKING_AMOUNT_VERIFIED until the legacy payment service answers — lifecycles, Booking payment status "Stays in step by".
6. CUSTOMER_SLOT_CONFIRMED does not mean a date (zero-deposit live groups) or payment — lifecycles Booking status intro; core §7.2.
7. No coverage check after payment; the zone lookup's refusal or a failed call is only logged — core §7.4; S3 §3; S4 §2–3.
8. The booking service keeps no record of whether the request landed — A2I S1 §1.
9. Day-5 auto-close, 14-day cap, older 14-day entry, request expiry, no-CSP closure all cancel with a full refund — S5 table; lifecycles Measures and Clocks.
10. Every system cancel writes UNSERVICEABLE_V2 whatever the cause — lifecycles, Booking status.
11. Day-5 and 14-day count from the account's first-ever payment and are re-armed by every payment (ISS-BOOKING-76) — lifecycles Clocks; S1 §3, §6; S5 §6.
12. A payment recorded after the request writes PAID_NOT_CONFIRMED over AWAITING_CSP_ACTION and arms a day-5 close against a booking a CSP may be working — S1 branch; lifecycles Customer booking state.
13. Customer booking state is not written by the customer cancel, Wiom-side cancel, older 14-day entry or request expiry, and disagrees with Booking status — lifecycles "Stays in step by".
14. The 14-day cap and closures end the connection and install task even mid-install — lifecycles Customer booking state rows; A2I S7 table.
15. A CSP exit leaves bookings waiting for the 14-day cap with the booking service not told — A2I core §8; A2I S7 table.
16. A no-CSP booking can be closed and refunded twice (ISS-INSTALL-17) — S6 §2, §6; A2I S7.
17. Whether a team works out-of-zone paid bookings before the cap is unknown — S4 §7.

### Files read (P3)

Guide; core; actions; lifecycles; S4, S3, S5 (router: "Address saved, told confirmed, and no CSP ever called"; "A
booking cancelled itself at day 5 or day 14" → S5, S1); S1; S2 (for the "no install date" claim); S6 (double closure);
A2I core (§4, §8); A2I S1; A2I S7; CO, TR, CP, CSPP §2–3 and §11, ST, EV.

---

## Files read, whole run

- `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`
- `…/booking-fee-to-address/00-core.md`, `01-actions.md`, `02-lifecycles.md`
- `…/booking-fee-to-address/steps/01` to `06` (all six; each opened for a router row or a named gap, per problem above)
- Siblings (frozen, d3cdaeb): `address-to-install/00-core.md` (in full); `steps/01-connection-request.md`;
  `steps/07-failure-and-cancellation.md`; `01-actions.md` Customer and Wiom CX team sections; `02-lifecycles.md`
  (grep for the zero-action window rows only)
- `03-interdependence-context/README.md` (placeholder: not built)
- Global: `00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `10-Wiom-Systems-Thinking.md`,
  `11-Wiom-Customer-OS-Principles-WIP.md`, `12-Wiom-CSP-OS-Principles-WIP.md` (§2–3, §11, two primitives),
  `14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`
- Not read: the folder terminology file (no word was unclear), other sibling folders (no hand-off reached them), any
  code, data or `_maintainer/` folder other than the prompt, the problems file and this output file.
