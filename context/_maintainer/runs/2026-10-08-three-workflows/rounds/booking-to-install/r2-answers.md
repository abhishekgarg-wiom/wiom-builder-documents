# Booking to Install · round 2 · solver answers

Solver: solving agent, 2026-10-08. Sources: the workflow guide, the `booking-to-install` folder (core, actions,
lifecycles, steps as listed per problem) and the global files the guide names. No code, no data. The
interdependence context is a placeholder (`03-interdependence-context/README.md`: "NOT BUILT"), so **every effect
across workflows below is unchecked**.

Short refs: `core` = `booking-to-install/00-core.md`; `actions` = `01-actions.md`; `lc` = `02-lifecycles.md`;
`sN` = `steps/0N-*.md`; `CO` = `00-global-context/00-Wiom-Company-Context.md`; `TR` =
`00-global-context/02-Wiom-Strategic-Tradeoffs.md`; `CuP` = `01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md`;
`CsP` = `01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md`; `ST` = `01-solution-context/10-Wiom-Systems-Thinking.md`;
`EV` = `01-solution-context/15-Wiom-Evidence-Principles-WIP.md`; personas `13-CSP-Persona.md`, `14-Customer-Persona.md`.

---

## P1 · Customer: partial refund, app says "processing", Netbox worry

### Route taken
Router row "Refund not received, wrong, or charged" → Customer actor section, Booking payment status, step 8
(core §5). I also read **step 1**, because the customer says they may have been "charged for something I don't
recognise" and what was paid depends on the booking group, whose only home is s1 §3; and **step 5** as the step
upstream of the cancel ("nobody ever came": the date passing with no Technician lives there). Lifecycles read:
Booking status, Booking payment status, Customer booking state, Cancel call request, Measures and clocks.

### Checking the reporter's claims against the folder
| Claim | What the folder says | Verdict |
|---|---|---|
| "Told the fee would be refunded within five working days" | No 5-working-day figure exists in the folder. Before paying the app promises the money back if internet is not installed; before cancelling it warns "₹X will not be refunded"; a failed or pending payment screen says 4 to 7 days (actions, Customer: pay the booking fee; cancel the booking). Chat wording is edited in Wiom Hub, outside the code (actions, Wiom Ops user: edit booking messages) | Source UNKNOWN; possibly a chat template or a person. The refund's timing belongs to the payment system, whose code is not in the snapshot (core §9) |
| "The app shows my refund as processing" | "The customer app never shows a refund status" (core §7.10); "No screen shows a refund status"; "No banner covers a booking refund" (actions, Customer: cancel; read the chat banner) | **Conflicts with the folder.** The word likely comes from a bank/UPI app or payment page, or from a chat message. Implementation must confirm |
| "Only part of what I paid came back" | Several mechanisms can produce a partial credit (Q2) | Plausible; which one applies needs data |
| "Do I have to send the Netbox back first?" | No Netbox is bound before step 6, and no visit happened. The live groups pay the deposit only on install day (s1 §3 group table; s6 §2). The deposit refund that waits on a Netbox belongs to `netbox-recovery` "at a later exit, not here" (s8 §5) | **No.** Nothing in the cancel path waits on a Netbox |
| "Asking may undo the refund I already got" | Nothing in the folder claws back money the payment system has sent. But records can be overwritten (Q2, Q8) | Money: no. Record: yes, in some cases |

### Q1 · Where does this problem live?
- **Step 8, Cancellation and refund**, path "Customer cancel, serviceable" if the customer's own cancel went
  through; possibly a "Wiom-side cancel" or a system path if it did not (s8 §2 path table).
- **Actor and action:** Customer, `Customer app: cancel the booking`; afterwards nothing the customer can act on
  (actions, Customer).
- **Records:** Booking payment status (booking service) and the refund legs sent to the payment system
  (lc, Booking payment status; s8 §2 diagram, `BS->>PAY: refund requests: booking fee, installation payment,
  deposit`). Booking status: → BOOKING_CANCELLED (lc, Booking status).
- **Upstream origin:** step 5 or step 3. The customer cancelled because nobody came: the date passes with no
  Technician (Booking status: CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED), the customer gets a breach
  message that repeats the old date, and "Nobody sets a new date" (s5 §2 branches; lc, Booking status). Nothing tells
  the customer that a CSP dropped out (core §7.10; s8 §3).

### Q2 · Why does it happen?
1. **Refunds have many doors and no ledger** (core §7.8). The shared cancel sends separate refund requests per leg
   (booking fee, installation payment, deposit). **Only the booking-fee leg reports back** in a form the booking
   service reads; deposit and installation legs "are never confirmed on the booking" (s8 §3 "Refund records"; lc,
   Booking payment status: → INITIATED_REFUND condition). So no record anywhere says "this is everything you are
   owed and this is what has gone back".
2. **The status lies early.** The customer cancel writes Booking payment status: COMPLETED_REFUND at once, "before
   any refund exists" (lc, Booking payment status; s8 §3). Wiom Hub reads that field, so a CX user sees "refunded"
   while the customer sees part of the money (actions, Wiom Hub: search a booking: "a 'refunded' may be the customer
   cancel's own write"; "the refund amount is never shown").
3. **Candidate causes of a partial credit** (each a hypothesis to test, Q9):
   - **a. Wiom-side cancel rule.** If the cancel was not the customer's in-app act (a cancel route or cancel
     message), the booking fee is refunded "less a ₹15 charge (code default) unless 3 days past the preferred
     date" (s8 §2 path table, §3 "Full or partial"). "Nobody came" makes it likely the date had passed; if fewer than
     3 days had passed, the charge applies. Note that the in-app reason "delay" leads to a call request, not a
     cancel (actions, Customer: cancel the booking), so a customer who wanted to cancel *because of delay* may have
     been routed elsewhere.
   - **b. A second, unrecorded payment.** The app calls a pending payment "failed" and offers a retry; "no Wiom
     code refunds it, so a retry can charge twice" (actions, Customer: pay the booking fee; ISS-BOOKING-58, s1 §6).
     The refund then covers only the payment the booking holds. This also fits "charged for something I don't
     recognise".
   - **c. The booking payment includes the first plan.** For the plan-at-booking group (and older date-before-payment
     bookings) the booking payment "includes the first plan" (lc, Booking payment status: BOOKING_AMOUNT_VERIFIED;
     s1 §3). Whether the payment system refunds the whole transaction as one leg is not in the folder (UNKNOWN).
   - **d. Unserviceable location.** A customer cancel at an unserviceable location writes UNSERVICEABLE_V2 and refunds
     no deposit (s8 §2). Not relevant unless a deposit was paid (legacy groups only, s1 §3).
4. **The refund may have been sent by a different door than the customer thinks.** "The app ignores the reply's
   body, so a cancel the booking service refused looks done" (actions, Customer: cancel). A system path (14-day cap,
   request expiry, tries exhausted) would then cancel later with its own refund (s8 §2). The credit dated "yesterday"
   (day 11 after the cancel) fits either a slow payment-system leg or a later system cancel.
5. **Nobody can answer the customer.** No screen shows a refund status (core §7.10); Wiom Hub never shows the refund
   amount (actions, Wiom Hub: search a booking); no Wiom Hub tool cancels a booking or refunds a booking fee, and
   who handles a phoned-in cancel is UNKNOWN (actions, Wiom CX user; s8 §7); a "request a call" from the cancel
   screen is worked by nobody (lc, Cancel call request). The customer's fear of asking is rational: asking reaches
   no one with an answer.
6. **What could actually be disturbed by asking** (records, not money): a later booking-payment message rewrites
   Booking payment status from a refund status back to BOOKING_AMOUNT_VERIFIED (lc, Booking payment status;
   ISS-BOOKING-03); a repeat booking create for the same mobile number resets the booking (ISS-BOOKING-02, s1 §6). If
   "asking" leads to re-booking on the same number, the refund history on the booking is lost. A CX "Initiate
   refund" on the plan bill can refund the booking-fee transaction a second time (ISS-BOOKING-22; actions, Wiom CX
   user).

### Q4 · What else moves if I change it?
- **Inside this workflow:** every one of the ten cancel paths shares the cancel routine (s8 §1-2), so a change to
  refund recording touches the customer cancel, Wiom-side cancel, day-5 auto-close, 14-day cap, no-CSP closure,
  tries exhausted, request expiry and final task-cancelled paths. Booking payment status is also written by the
  booking-payment handler (lc). Wiom Hub's labels read it (actions, Wiom Ops user).
- **Other systems:** payment system (sends and reports legs; code not in snapshot, core §9); Connection Lifecycle OS
  receives the customer cancellation (s8 §2); customer backend plan refunds (core §3 `HUB -- plan refunds --> CB`,
  `CB -- plan refund --> PAY`).
- **Other workflows (unchecked):** `netbox-recovery` refunds the deposit at a later exit from the amount copied at
  account creation (core §8; s6 §3). A per-booking refund record must not double-count that leg once a booking has
  been installed. `customer-acquisition-booking` creates the booking and its group (core §8), which decides the legs.

### Q10 · Is this the right place to intervene?
The pain shows at step 8 but is made of two parts: (1) **the refund itself has no single truth** (step 8, a rules and
information-flow problem: ST §4 "Information flows", "Rules"); (2) **the reason the customer had to cancel** starts
upstream at steps 3 and 5, where a passed date produces a message that repeats the old date and nothing else (s5 §2).
Fixing (2) reduces how many refunds there are; it does not make any refund truthful. Removing the need for the refund
step altogether would mean not taking a booking fee before a CSP is found, which reverses the reason step 1 exists
("the fee commits the customer before a CSP is asked", s1 §5) and is a product decision for a person. Per ST §7 rule
"repeated manual effort is a locator for a missing loop": every refund question becomes a manual CX effort because no
loop confirms legs back. The right place is the refund record in step 8, with the copy fix at step 1 and the upstream
silence (step 5) as a second, separate intervention.

### Q3 · What can change, and what can't?
- **Hard limits** (CO §5): cash-flow fit leads. A customer with uneven cash flow who is missing part of a fee for 11+
  days with no status is the case the test protects. Platform test: unaffected (no CSP role in refunds). Structural
  boundary: the CSP does not collect payment (CO §5, §7); nothing here changes that.
- **Settled positions:** "Automation over headcount" and "Low revenue per customer" (TR §9, §5): a fix that relies on
  CX staff answering each refund question "breaks the arithmetic". The customer belongs to Wiom (TR §2): Wiom, not the
  CSP, owes the customer a clear answer.
- **Binding customer principles** (CuP §9): the decision turns on **C1 One fact, one owner** (the payment system owns
  "money returned"; the booking service redefines it by writing COMPLETED_REFUND early) and **P7 Value is never
  silently absorbed** (legs that are recorded but never sent or confirmed). CuP §3 (C4, "The failure") literally names
  "asking us to confirm a refund before returning the Netbox" as an obligation not met. CuP §9.3: adding a refund
  record that represents "what is owed back, per leg" changes **what the system treats as something owed** → an
  architectural change: **escalate to a person** rather than settle it here. No thresholds stated (§9.4).

### Q5 · What's already broken or unknown nearby?
- s8 §6: ISS-BOOKING-18 (no already-cancelled guard; "must not add a cancel or refund path without one shared refund
  record"), ISS-BOOKING-20 (open routes write any status), ISS-BOOKING-21 (deposit refunds recorded but not sent),
  ISS-BOOKING-22 (two systems can refund the booking-fee transaction), ISS-BOOKING-05 (anyone can send a customer
  cancellation).
- s1 §6: ISS-BOOKING-58 (double charge after "failed"), ISS-BOOKING-02 / -03 (record overwrites), ISS-BOOKING-04
  (amount and purpose come from the app).
- Unknowns: whether the payment system refuses a second refund of a transaction (s8 §7; core §9); how many refunds
  complete (s8 §7); who handles phoned-in cancels (s8 §7).

### Options
| # | Option | Where in the journey | Kind |
|---|---|---|---|
| A | **One refund record per booking (merge the refund sends of all ten paths).** The shared cancel routine is the only place a refund is decided. It writes one record listing each leg the booking holds (transaction, amount paid, amount owed back, the rule applied, e.g. "full: date passed" or "₹ charge: Wiom-side cancel"), refuses a second decision for the same leg, and takes every leg's result back from the payment system (started, completed, failed). Booking payment status stops being written at cancel time. The customer app and Wiom Hub read this record | Step 8 | **Merges** ten refund senders into one decision + one record |
| B | **Show today's refund fields to the customer** (a refund card fed by Booking payment status and the stored refund amount) | Step 8, information only | Cheap, but it would display COMPLETED_REFUND written before any money and deposit legs never confirmed: it leans on ISS-BOOKING-21 and C1. Rejected on its own |
| C | **Stop the cancel from being needed: act when a date passes with no Technician.** At the breach (step 5) the customer is told what happened and gets a new date or a reroute, instead of a message repeating the passed date | Steps 3 and 5 (**different place**) | Reduces volume; does nothing for refund truth |
| D | **Make the promise match the rule at payment and at cancel.** One statement of what is refundable and when, shown before paying and at cancel, replacing the "₹X will not be refunded" warning that contradicts the full refund the customer cancel actually gives | Step 1 and the cancel screen (**different place**) | Copy and rule alignment; small |
| E | **A Wiom Hub refund lookup for CX** that queries the payment system per leg | Wiom Hub | Moves the burden to people; strains TR §9 |

### Recommendation: A, with D, and C as a separate follow-on
**Rules.** One refund decision per booking, made only by the shared cancel routine, guarded against a second decision
for the same leg (meets the ISS-BOOKING-18 condition). The rule per path stays as today (s8 §3) unless product
decides otherwise; what changes is that the rule applied is recorded.
**States.** A refund record per leg with states that say what is true now (owed, sent, started, completed, failed),
set only by the payment system's answer (C1, C3). Booking payment status: COMPLETED_REFUND is no longer written at
cancel. This is a new kind of truth → **escalate** (CuP §9.3).
**Information flow.** The payment system must report every leg under a key the booking service reads (today deposit
and installation legs are dropped, lc, Booking payment status). The customer app shows: what you paid, what comes
back, per leg, and its status; whether anything is withheld and why. Wiom Hub shows the same to CX. The cancel
confirmation says plainly that no Netbox return is needed before installation.
**Money.** No change in who gets what; the record makes withheld money (e.g. the ₹15 charge) an explicit, recorded
decision (P7).
**Who does what.** The customer self-serves the answer; CX handles only failed legs.
**Total cost and shifted burden (Q7).** Moderate: booking service record and guard, payment-system leg reporting
(effort UNKNOWN: its code is not in the snapshot), a customer-app card, a Hub panel. Burden shifts **off** CX and the
customer and **onto** the payment-system integration. Worth it: every partial or slow refund today becomes a contact
nobody can answer, against TR §5 and §9.
**Outside the normal path (Q8), and who handles it.**
- A leg fails or bounces (closed account): record shows failed; CX re-issues through the same routine (no second
  door).
- A duplicate payment not on the booking (ISS-BOOKING-58): it never appears in a per-booking record. Needs the payment
  system to attach every captured transaction to the booking, or a payment-side sweep; owner: payments, flag to
  implementation.
- The customer re-books on the same mobile number (ISS-BOOKING-02): the refund record must survive the booking reset
  (keyed to the person, CuP P10), or history is lost.
- A system path fires after the customer cancel (the 14-day cap reads Customer booking state, which a customer cancel
  never moves, lc Customer booking state "Stays in step by"; *inferred* that the cap can still fire): the guard turns
  this into a no-op instead of a second refund.
- CX "Initiate refund" on a grouped booking's first-plan bill (ISS-BOOKING-22): must go through the same record or be
  blocked for booking-fee transactions.
- Group H's made-up transaction (ISS-BOOKING-22): legacy; the record shows the leg as unrefundable-by-key, CX handles.
- A booking already installed and later exited: the deposit leg belongs to `netbox-recovery` (core §8); the record
  marks it "handled at exit" (cross-workflow, unchecked).
**What else moves (Q4).** All ten cancel paths, Wiom Hub booking search labels, the customer backend plan refund path,
the payment system's callbacks; `netbox-recovery`'s deposit refund (unchecked).
**Issues touched and how it avoids leaning on them (Q5).** Does not read COMPLETED_REFUND or the stored deposit refund
as paid (ISS-21); adds no new refund door, it replaces the doors with one guarded record (ISS-18); refuses booking-fee
refunds from the plan side (ISS-22); does not treat a cancellation message as the customer's act (ISS-05): the record
stores which path decided.
**D** (aligning the promise and the warning) is cheap and should ship with A. **C** is the right response to "nobody
came" but is a different problem (P3 overlaps) and does not change refund truth.

### Known and assumed (Q9)
- **Known (folder):** legs are sent separately; only the booking-fee leg confirms back; COMPLETED_REFUND is written at
  cancel; no refund screen exists; the Wiom-side cancel keeps ₹15 unless 3 days past the date.
- **The assumption that could overturn it:** that the missing part is **something the booking service decides or
  records** (a Wiom-side charge, a leg the booking holds). If instead the shortfall is a **payment captured but never
  on the booking** (a retry double-charge, ISS-BOOKING-58) or a payment-system-side split, a booking-side record cannot
  see it, and the fix moves to the payment system's capture-to-booking link.
- **Data queries (write, not run):**
  1. For bookings cancelled in the last 90 days: per booking, sum of captured payments in the payment system for that
     mobile number/booking in the booking window vs sum of refunds completed; bucket the gap (0; = ₹15; = a plan
     amount; = a whole duplicate payment; other).
  2. Count of mobile numbers with two or more captured booking payments within 30 minutes, and how many of the
     second payments are attached to a booking.
  3. Cancels by path (Booking status BOOKING_CANCELLED vs UNSERVICEABLE_V2; Wiom-side vs customer) × days past the
     preferred date at cancel (to size the ₹15 rule).
  4. Time from cancel to each leg's refund completion, by leg type and group.
  5. Bookings with a customer cancel followed by a second refund request from another path (cap, expiry).
  6. Customer cancel attempts whose server reply was a refusal (app event vs booking-service log).
  7. Contacts about refunds per 100 cancels (support tool; source UNKNOWN).
- **Questions for a person:** where the "five working days" promise comes from (chat template? IVR? CX script?); who
  answers a phoned-in cancel today; whether product accepts a new "refund owed" record (architectural).
- **Implementation must confirm in code:** where "processing" is shown; whether the payment system dedupes refunds;
  which key the deposit/installation legs report under.

### FACTS RELIED ON (P1)
1. Ten paths cancel; each sends refunds; none checks an earlier cancel — core §7.8; s8 §1, §6 (ISS-BOOKING-18).
2. The customer cancel refunds booking fee, installation payment and deposit in full at a serviceable location — s8 §2
   path table; actions, Customer: cancel the booking.
3. Wiom-side cancel: booking fee less ₹15 (code default) unless 3 days past the preferred date — s8 §2 table, §3, §4.
4. Unserviceable customer cancel: no deposit refund — s8 §2 table; s8 §3.
5. Customer cancel writes Booking payment status: COMPLETED_REFUND at once, before any refund — lc, Booking payment
   status transitions; s8 §3.
6. Only the booking-fee leg reports back; deposit and installation legs report under a key the booking service drops —
   lc, Booking payment status (→ INITIATED_REFUND row); s8 §3.
7. No screen shows a refund status; no banner covers a refund — core §7.10; actions, Customer (cancel; chat banner).
8. Before cancelling the app warns "₹X will not be refunded"; before paying it promises money back — actions, Customer
   (pay the booking fee; cancel); s8 §3.
9. "Delay" as a cancel reason leads to a call request; nobody works call requests — actions, Customer: cancel; lc,
   Cancel call request.
10. The app ignores the cancel reply's body, so a refused cancel looks done — actions, Customer: cancel.
11. Pending payment shown as failed with retry; no Wiom code refunds it; can charge twice — actions, Customer: pay the
    booking fee; s1 §6 ISS-BOOKING-58.
12. Plan-at-booking group's booking payment includes the first plan — lc, Booking payment status
    (BOOKING_AMOUNT_VERIFIED); s1 §3.
13. Live groups pay the deposit on install day; no Netbox before step 6; the deposit's exit refund is `netbox-recovery`'s,
    not step 8's — s1 §3; s6 §2-3; s8 §5.
14. Wiom Hub never shows the refund amount; a "refunded" may be the customer cancel's own write; no Hub tool cancels a
    booking or refunds a booking fee — actions, Wiom Ops user (search) and Wiom CX user.
15. CX plan refund can refund the booking-fee transaction again — actions, Wiom CX user; s8 §6 ISS-BOOKING-22.
16. A later booking-payment message rewrites a refund status; a repeat booking create resets the booking — lc, Booking
    payment status; s1 §6 ISS-BOOKING-02/-03.
17. Date passing with no Technician: breach message repeats the old date; nobody sets a new date; customer not told a
    CSP dropped out — s5 §2; core §7.10; s8 §3.
18. Customer booking state is never moved by a customer cancel; the cap's condition reads it — lc, Customer booking
    state ("Stays in step by"; cap row). The cap firing after a customer cancel is my inference.
19. The payment system's code is not in the snapshot; its duplicate-refund behaviour is UNKNOWN — core §9; s8 §7.

### Files read (P1)
`USING-WORKFLOW-CONTEXT.md`; `booking-to-install/00-core.md` (full); `01-actions.md` (full: Customer, CSP owner, Wiom Ops
user, Wiom CX user); `02-lifecycles.md` (Booking: all five fields; Slot confirmation call; Slot callback request; Cancel
call request; Install task family; Netbox; Customer access; Measures and clocks); steps `08` (router), `01` (gap: what
was paid by group), `05` (upstream: the missed date). Global: CO, TR, CuP (§3, §5, §9), ST, EV, `14-Customer-Persona.md`,
`03-interdependence-context/README.md`.

---
## P2 · CSP: install done nine days ago, no payout, a deduction on another connection

### Route taken
Router row "CSP not paid for an install, or paid the wrong amount" → CSP owner actor section, Install verification and
Install task lifecycles, step 7 (core §5). Upstream step read: **step 6** (where the deposit lands and the Netbox is
bound; the bind is where ISS-BOOKING-10 starts, which can change what step 7 does). The "deduction on a connection
from last month" is not covered by any step: it belongs to `earnings` (no folder; core §8) and possibly
`netbox-recovery`. I did not open other folders (not allowed); those effects are **unchecked**.

### Checking the reporter's claims against the folder
| Claim | What the folder says | Verdict |
|---|---|---|
| "The customer paid the deposit in front of me" | Deposit group pays in the customer app; the Technician collects no cash (s6 §2) | Consistent |
| "I submitted everything, the task shows resolved" | The CSP app shows "installation complete" at Install task: RATING_PENDING; after rating it says "installation submitted, Wiom is checking", **but the next server step waits for the CSP's own proof upload** (actions, CSP owner: do the install itself; lc, Measures and clocks "CSP app" row) | "Resolved" on the CSP app is not "payout due". The CSP may not have done the one step the payout waits on |
| "Wallet shows no payout" | The payout is credited by Compensation OS only after Install verification ends (VERIFIED, RELEASED_UNVERIFIED or SKIPPED) and the Renewal Validator seeds the install gate (s7 §2 second diagram; lc, Install verification). The CSP app's "Credited" label comes from the CSP gateway before Compensation OS writes, with a different amount (actions, CSP owner: see the install payout) | Plausible: chain not finished, or finished and mislabelled |
| "A connection I never touched shows a deduction against the same customer's name" | No deduction mechanism is described in this folder. Nearby facts only: one booking record per mobile number, overwritten on re-booking (lc, Booking; ISS-BOOKING-02); a Netbox can be deployed at a second connection without ending the first (ISS-BOOKING-09); the install payout clears correction debt without deducting it (ISS-BOOKING-16) | Outside the folder. Cannot confirm a mix-up; record as a question for `earnings` |
| "I got nothing in writing when I called about money" | The CSP sees only gateway labels; no record of the payout chain is shown; nothing in the folder gives the CSP a reference for a query (actions, CSP owner) | Consistent with the folder's information gaps |

### Q1 · Where does this problem live?
- **Step 7, the payout chain after the Handshake** (s7 §2 second diagram: TAS → Recharge automation → Renewal
  Validator → Compensation OS).
- **Actor and actions:** CSP owner (or Admin): `CSP app: do the install itself` / Technician's work, then `CSP app:
  upload install proof` (offered while Install verification: PENDING, within 48 hours) and `CSP app: see the install
  payout` (actions, CSP owner).
- **Records:** Install verification (TAS): (new) → PENDING at the Handshake, then VERIFIED / RELEASED_UNVERIFIED /
  SKIPPED (lc, Install verification). Install task: RATING_PENDING → CONNECTION_ACTIVE (lc, Install task). The
  Compensation OS credit (owned by `earnings`; core §8).
- **Upstream:** step 6, where the Netbox is bound. An ignored bind sends the connection back to REQUESTED at the
  Handshake (ISS-BOOKING-10; s6 §6; s7 §2 branches).

### Q2 · Why does it happen?
Candidate mechanisms, most to least consistent with "task shows resolved, nine days, no payout":
1. **The payout waits on a step the CSP was told was done.** After the rating the CSP app says "installation
   submitted, Wiom is checking", but the server waits for the CSP's proof upload; the upload is offered for 48 hours
   (actions, CSP owner: do the install itself; upload install proof). Without proof, the verification stays PENDING
   until a reviewer acts or the review window passes (lc, Install verification: PENDING → RELEASED_UNVERIFIED "Review
   window passed"). The window's length and whether verification is on in prod are UNKNOWN (core §9; s7 §7).
   Install verification has **no rejected state** in the folder: what happens to a failed review is not described.
2. **Verification ended but the credit did not follow.** The credit needs the Renewal Validator's install seed and its
   "recharge confirmed, install gate" message to Compensation OS (core §3 map; s7 §2). What that gate checks is outside
   this folder (UNKNOWN; `earnings`).
3. **The Netbox read unbound at the Handshake** (ISS-BOOKING-10): Connection: PENDING_INSTALL → REQUESTED, one more try
   counted, then DEACTIVATED at request expiry, 7 days later (s7 §2 branches; lc, Measures and clocks). Nine days is
   past that. The payout chain still started at the Handshake (lc, Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING
   "Also moves"); whether Compensation OS refuses a payout for a deactivated connection is UNKNOWN.
4. **An upstream cancel after the Handshake** (ISS-BOOKING-15) closes the install task as CANCELLED_BY_UPSTREAM though
   the payout chain started. The CSP's card would then read "Booking cancelled by the system" (s8 §3), which does not
   match "resolved"; less likely.
5. **The Handshake never passed in TAS** (three wrong codes lock it; or the booking side auto-verified and TAS never
   heard, ISS-BOOKING-14). No payout chain starts (s7 §2 branches). The CSP app would not show "installation
   complete"; least likely given the report.
- **Why the CSP cannot tell which:** the CSP app's amount comes from Recharge automation with a ₹750 fallback in the CSP
  gateway, while the wallet credit is Compensation OS's own rate (₹300 code default, prod UNKNOWN); "Credited" shows
  before Compensation OS writes (actions, CSP owner: upload proof; see the install payout; s7 §3). Every label the CSP
  sees is a second copy, not the owner's fact.
- **The deduction.** Not explained by this folder. Two facts make a cross-connection mix-up *possible but unproven*:
  the booking is one record per mobile number (a returning customer reuses it, ISS-BOOKING-02) and the Netbox custody
  record can be overwritten by a second deployment (ISS-BOOKING-09). Whether Compensation OS keys deductions by
  connection, CSP or customer is an `earnings` question. ISS-BOOKING-16 (correction debt cleared without being
  deducted) shows the payout handler and debts already meet in one place.

### Q4 · What else moves if I change it?
- **Inside:** Install verification feeds Recharge automation (review), the Renewal Validator (install seed), and
  Compensation OS (s7 §2). The same Compensation handler books ISP renewal payouts (s7 §3; ISS-BOOKING-16), so a change
  to how the install credit is booked touches ISP renewal payouts (`recharge-to-isp-renewal`).
- **On-site steps (step 6):** Netbox photos, bind, optical power and speed test are already captured by TAS (s6 §2;
  actions, Technician). Using them as proof changes what the Technician's app must capture and when.
- **Quality OS:** receives the install outcome at the Handshake (s7 §2); unaffected unless verification feeds quality.
- **Other workflows (unchecked):** `earnings` (credit, deductions, wallet), `netbox-recovery` (bound Netbox, loss
  reversal when a LOST Netbox is installed: lc, Netbox custody LOST → DEPLOYED "Also moves"), `recharge-to-isp-renewal`
  (first plan; Renewal Validator's install gate).

### Q10 · Is this the right place to intervene?
The problem shows in the wallet (`earnings`) but starts in step 7: a review step that needs a separate act from the CSP
after the CSP has been told the job is done, and money labels that are not the owner's figure. Could removing the step
work better? **Removing review entirely** (treat every Handshake as proof) leans on a weak Handshake (ISS-BOOKING-13,
-14: a fixed 4-digit code, auto-verify after 24 hours). **Merging** the proof into the on-site steps removes the
CSP's extra act without trusting the code alone: the evidence (photos, bind, optical power, speed test) is already
captured at the home (s6 §2). ST lenses: **information flows** (the CSP cannot see which stage the payout is at, so he
calls) and **delays** (a 48-hour upload window the CSP does not know about turns into a nine-day silence). Per ST §7,
the CSP's calls are repeated manual effort marking a missing loop.

### Q3 · What can change, and what can't?
- **Hard limits** (CO §5): platform test intact; the CSP does not collect payment, and nothing here changes that. The
  customer paid in the app (s6), which is the model.
- **Settled positions:** the CSP gets "a fixed earning per customer cycle" and "no collection burden" (CO §7); the
  install payout is part of what makes taking part worthwhile. Neutral rules (TR §7): the fix must be one rule for all
  CSPs, not a case-by-case release. CSPs are heard, Wiom decides (TR §8): the CSP's query channel must leave a record.
- **CSP gate tests** (CsP §2, §11.1), all four: (1) customer as volume grows: unaffected; (2) customer across CSPs:
  unaffected; (3) **taking part: strained** today — a payout that silently waits is worse than the CSP's own cash
  business; (4) **standing: fails** today — the CSP cannot show anyone what is owed or why. The recommendation must
  pass all four.
- **Principles under pressure:** **P4 Risk follows control** (CsP §5): a payout withheld for a step the system hid, or a
  deduction on a connection the CSP did not touch, moves exposure onto the CSP for something they cannot influence.
  **P8 They see their own work** — enough to correct themselves and trust it is fair, **not customer names or payment
  data**: the deduction line "against the customer's name" should name the connection and the event instead. CsP §11.4:
  a case that needs a support call to come out fair means the rule is wrong. No commercial values stated (§11.6).

### Q5 · What's already broken or unknown nearby?
- s7 §6: ISS-BOOKING-13 and -14 (weak Handshake; auto-verify), -15 (upstream cancel after the Handshake), -16 (debt
  cleared without deduction), -10 (unbound reading ends a working connection), -54 (access starts blocked), -09
  (Netbox deployed twice), -23 (Handshake code in Hub).
- s6 §6: ISS-BOOKING-08 (setup steps have no CSP ownership check: a completed step is not proof of the assigned CSP's
  work), -11, -12, -04, -58.
- Unknowns: whether verification is on in prod and how long reviews take (s7 §7; core §9); install payout rate in prod
  (core §9); how many installs complete by auto-verify (s7 §7).

### Options
| # | Option | Where | Kind |
|---|---|---|---|
| A | **Merge the proof upload into the on-site steps.** The photos, bind, optical-power reading and speed test captured in step 6, plus the Handshake, are the verification evidence. Verification starts at the Handshake with evidence attached; no separate 48-hour upload by the CSP. Review or release on timeout follows, ending in a stated date | Steps 6 and 7 | **Merges** a step |
| B | **Skip review for clean installs** (TAS Handshake passed, Netbox bound, deposit paid) → SKIPPED; review only exceptions | Step 7 | **Removes** a step, but treats the Handshake as proof (ISS-13/-14). Rejected unless the Handshake is hardened first |
| C | **One payout record the CSP sees, per connection.** For each install: verification stage, what (if anything) is needed from the CSP and by when, the release date, and the Compensation OS credit with its real amount; the gateway's early "Credited" and fallback amounts go. Every deduction line names the connection and the event that caused it, with a reference the CSP can quote | Step 7 → `earnings` (**different place**: the wallet) | Information flow |
| D | **A reconciliation loop.** Any install whose Handshake passed and that has no credit after the release window raises an automatic item to the payout owner, not to the CSP | `earnings` (**different place**) | Balancing loop |
| E | **Support tickets with a written reply** for payout queries | CSP support | Manual; fails CsP §11.4 and TR §9 |

### Recommendation: A + C, with D as the safety net
**Rules.** Proof is captured at the home as part of the install; the CSP has no separate post-install act for the
payout. Verification ends in a definite outcome on a stated date; a failed review must be a named outcome with a
reason (today no such state exists: escalate to define it). One rule for every CSP (TR §7).
**States.** Install verification keeps its states; add the missing "not passed, with reason" outcome (a new kind of
truth → take to a person, CuP §9.3 / CsP §11.1). The CSP-facing payout line reads Compensation OS's credit, not the
gateway's label (C1).
**Information flow.** The CSP app shows, per connection: done at the home → under check (until date X) → credited ₹
(Compensation's figure) or not passed (reason). Deductions show the connection, the event and a reference, not the
customer's name (CsP P8). This answers the persona's fears in order: "will the earning definitely arrive, and when",
"where is the proof" (`13-CSP-Persona.md` §3, §5, §6.2).
**Money.** No change to rates. The payout stops depending on an extra act the CSP was not told about.
**Who does what.** The Technician's app captures evidence (already does). Reviewers review the same evidence. The
payout owner gets D's items; the CSP does nothing extra.
**Total cost and shifted burden (Q7).** Moderate: TAS/Recharge automation change to take on-site evidence; a CSP app
payout view fed by Compensation OS (crosses into `earnings`); a reconciliation job. Burden moves off the CSP (calls,
uploads) and off support, onto engineering once and onto reviewers (same volume, earlier). Worth it: payout trust is
what keeps a CSP taking part (gate test 3) and is part of standing (gate test 4).
**Outside the normal path (Q8).**
- Handshake locked after three wrong codes, or completed only by the booking side's auto-verify (ISS-13/-14): no
  payout chain starts. The CSP view must show "install not confirmed: Wiom is resolving" and D must catch it; owner:
  the install-stuck path (P2 does not fix it).
- Netbox read unbound (ISS-10): connection back to REQUESTED, then DEACTIVATED. The payout view must not show "not
  passed" for a working install; rule needed on whether the payout stands (question for `earnings`).
- Upstream cancel after the Handshake (ISS-15): must not read as unpaid.
- Owner or Admin did the install: payout lands on the CSP; no change (actions, Admin).
- Technician from another CSP named (ISS-08): on-site evidence must be tied to the assigned CSP before it counts.
- Evidence reused from another install: review sample, owner: reviewers.
- The deduction on last month's connection: route to `earnings` with the question below; until answered, the CSP view
  shows the event and connection behind it so the CSP can contest it with a reference.
**What else moves (Q4).** Technician's app on-site capture, TAS verification start, Recharge automation review, the
Renewal Validator's install gate, Compensation OS and the shared ISP-renewal payout handler (unchecked), the CSP
gateway's labels.
**Issues touched and how it avoids leaning on them (Q5).** Does not treat a passed code as proof (ISS-13/-14): review
still runs; does not read a cancelled install as unpaid (ISS-15); does not rely on payouts to recover debts (ISS-16):
deductions are shown separately; does not treat a completed step as the assigned CSP's work (ISS-08): evidence must
match the assigned CSP.

### Known and assumed (Q9)
- **Known (folder):** the payout waits for verification and the Renewal Validator seed; the CSP app says "Wiom is
  checking" while the server waits for proof; labels are not Compensation OS's figures.
- **The assumption that could overturn it:** that unpaid installs like this one sit at **Install verification:
  PENDING** (waiting for proof or review). If data shows verification already ended (VERIFIED, RELEASED_UNVERIFIED,
  SKIPPED) and still no credit, the break is downstream (the Renewal Validator's gate or Compensation OS) and the fix
  moves to `earnings`; A would then add nothing, and C + D carry the weight.
- **Data queries (write, not run):**
  1. Installs with Install task reaching RATING_PENDING in the last 60 days: Install verification state now, proof
     uploaded (yes/no, time), time to VERIFIED / RELEASED_UNVERIFIED / SKIPPED, and Compensation OS credit (yes/no,
     time, amount).
  2. Among installs with verification ended > 2 days ago and no credit: the Renewal Validator install-seed state, and
     the Connection state (ACTIVE vs REQUESTED/DEACTIVATED, to size ISS-10).
  3. Share of installs whose CSP app showed "Credited" (gateway) before Compensation OS wrote a credit; amount shown vs
     amount credited.
  4. Deductions on connections where the deducted CSP never had an install task in TASK states beyond
     AWAITING_TECHNICIAN_ASSIGNMENT for that connection; and deductions on connections whose customer mobile number
     has another, newer connection.
  5. Installs at AWAITING_CUSTOMER_OTP with booking-side Customer booking state: INSTALLED (auto-verify, no payout).
  6. CSP payout-related support contacts per 100 installs (source UNKNOWN).
- **Questions for a person:** is install verification on in prod, and what is the review window; what happens to a
  failed review; what the Renewal Validator's install gate checks; how Compensation OS keys deductions.
- **Implementation must confirm in code:** the proof-upload requirement and its effect on release; whether a
  deactivated connection blocks the credit.

### FACTS RELIED ON (P2)
1. CSP app shows "installation complete" at RATING_PENDING; after rating says "installation submitted, Wiom is
   checking"; the next server step waits for the CSP's own proof upload — actions, CSP owner: do the install itself;
   lc, Measures and clocks.
2. Proof upload offered while Install verification: PENDING, within 48 hours; "claim ₹X"; result "within 48 hours" —
   actions, CSP owner: upload install proof; lc, Install verification.
3. Install verification states PENDING, VERIFIED, RELEASED_UNVERIFIED, SKIPPED; no rejected state — lc, Install
   verification.
4. Payout chain: Handshake → verification → Renewal Validator install seed → Compensation OS credit — s7 §2 second
   diagram, Actions 5; core §3 map.
5. "Credited" label from the CSP gateway before Compensation OS writes; amounts differ; ₹750 fallback; Compensation
   base payout ₹300 code default, prod UNKNOWN — actions, CSP owner (upload proof; see the install payout); s7 §3; core
   §9.
6. Verification on by configuration default; prod UNKNOWN; review time UNKNOWN — s7 §4, §7; core §9.
7. Unbound reading: Connection back to REQUESTED, DEACTIVATED at request expiry 7 days later — s7 §2 branches; lc,
   Measures and clocks; ISS-BOOKING-10.
8. Upstream cancel after Handshake closes the task CANCELLED_BY_UPSTREAM after the payout chain started — s7 §2
   branches; ISS-BOOKING-15.
9. Three wrong codes lock the install; auto-verify completes only the booking side; no payout chain — s7 §2 branches;
   ISS-BOOKING-13/-14.
10. Deposit paid in the customer app; Technician collects no cash; setup only after TAS hears it — s6 §2-3.
11. One booking record per mobile number; a repeat create resets it — lc, Booking; s1 §6 ISS-BOOKING-02.
12. A DEPLOYED Netbox can be deployed again at another connection; custody overwrites customer and connection — lc,
    Netbox custody; ISS-BOOKING-09.
13. Install payout clears correction debt without deducting it; same handler books ISP renewal payouts — s7 §3, §6
    ISS-BOOKING-16; core §8.
14. Setup steps have no CSP ownership check; the named member is not checked against the CSP — s6 §6, s5 §6
    ISS-BOOKING-08.
15. Earnings has no folder; effects across workflows unchecked — core §8; `03-interdependence-context/README.md`.

### Files read (P2)
As P1, plus step `07` (router) and step `06` (upstream). Global: CO, TR, CsP (§2, §5 P4, P8, §7, §11), ST,
EV, `13-CSP-Persona.md`.

---
