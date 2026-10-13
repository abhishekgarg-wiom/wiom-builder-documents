# Booking to Install · round 4 answers

Solving agent, 2026-10-09. Guide followed: `02-workflow-context/USING-WORKFLOW-CONTEXT.md`. Paths below are relative
to `context/02-workflow-context/booking-to-install/` unless they start with `00-`, `01-` or `03-`.
Interdependence context (`03-interdependence-context/README.md`) is **not built**, so every effect across workflows
below comes from core §8 only and is **unchecked**.

---

## P1 · Ops user: two refund entries for one cancelled booking in the Attention Centre

### Parts read, and why

- `00-core.md` in full. Router (§5) rows matched: "Wiom Hub status or labels don't match what happened" (Wiom Ops
  user; Booking status, Booking payment status; steps 8, 1) and "A refund paid twice" (Wiom CX user; Booking payment
  status; step 8).
- `01-actions.md` §Wiom Ops user and §Wiom CX user (router), §Customer rows "cancel the booking", "check refund
  status", "pay the booking fee" (needed to know what the customer was told before escalating).
- `02-lifecycles.md` §Booking status and §Booking payment status (router); §Customer booking state (to check whether
  the cancel path leaves a second "live" picture).
- `steps/08-cancellation-and-refund.md` and `steps/01-booking-fee-paid.md` (router; step 1 is upstream of step 8 and
  holds the fee-by-location rule).
- Terminology: `00-global-context/Wiom-System-Terminology.md` (Attention event, Bell inbox, Home feed) to settle what
  "Attention Centre" holds.

### Checking the reporter's beliefs against the folder

| Reporter's belief | What the folder says | Source |
|---|---|---|
| A booking-fee refund is processed (approved) from the Attention Centre | The Attention Centre manages **CSP feed items** (attention-framework bell inbox and pushes). It does not touch bookings or money. **No Wiom Hub tool cancels a booking or refunds a booking fee.** | `01-actions.md` §Wiom Ops user row "manage CSP feed items"; §Wiom CX user row "raise or approve a plan refund"; `Wiom-System-Terminology.md` (attention event, bell inbox, home feed belong to the Attention framework) |
| Searching by phone shows two entries for one address, each a booking with its own refund amount | The booking service keeps **one booking record per mobile number**. Booking Detail Search reads that one record and **never shows a refund amount**. So two "bookings" with two refund amounts is not something any described screen produces. What the two entries are is UNKNOWN (see Q9) | `02-lifecycles.md` §Booking intro; `01-actions.md` §Wiom Ops user row "search a booking" |
| The refund still needs someone to approve it | Every cancel path already sends refund requests to the payment system by itself. A customer cancel at a serviceable location refunds the booking fee, installation payment and deposit in full, and writes Booking payment status: COMPLETED_REFUND **at once, before any refund exists** | `steps/08` §2 table "ten paths", §3 "Refund records"; `02-lifecycles.md` §Booking payment status row BOOKING_AMOUNT_VERIFIED → COMPLETED_REFUND |
| One of the two amounts is "the real one" and the fee varies by location | True that the fee varies: per-region fee if set, else category base fee, else ₹10 (code default); per-region fees have no Hub screen. Also, for the plan-at-booking group the booking payment **includes the first plan**, so a booking transaction can carry more than the fee | `steps/01` §3 "The fee for a location", groups table; `02-lifecycles.md` §Booking payment status BOOKING_AMOUNT_VERIFIED meaning |

### Q1 · Where does this problem live?

- **Step:** 8 (Cancellation, failure and refund), with its money set in step 1 (booking fee paid).
- **Actors:** Wiom Ops user (and the Wiom CX user who escalated); the customer upstream.
- **Actions:** `Customer app: cancel the booking` → automatic refund requests; `Chat: check refund status`;
  `Wiom Hub: search a booking` (read only); `Wiom Hub: manage CSP feed items` (the screen the Ops user is in, which
  cannot refund); `Wiom Hub: raise or approve a plan refund` (CX; the only refund tool staff have, and it refunds
  a plan transaction, not the booking fee).
- **Records:** Booking payment status (booking service); the payment system's transactions and refunds (code not in
  the snapshot); attention-framework feed items (Attention Centre).
- The problem is not "which entry to approve". It is that **no record anywhere says, per payment, what was paid,
  which refund was asked by which path, and whether it went out**, and staff are working a refund by hand in a place
  that cannot do it.
- Sources: core §2 actors, §3 systems map (`BS -- refund requests --> PAY`, `HUB -- booking search --> BS`,
  `HUB -- plan refunds --> CB`), §7 driver 8; `01-actions.md` §Wiom Ops user, §Wiom CX user; `steps/08` §1–2.

### Q2 · Why does it happen?

1. **Refunds have many doors and no ledger.** Ten paths cancel; each sends refunds; none checks an earlier cancel
   (ISS-BOOKING-18). Core §7 driver 8; `steps/08` §2, §6.
2. **The status field lies about money.** The customer cancel writes COMPLETED_REFUND before any refund; the payment
   system's refund-started message flips it back to INITIATED_REFUND, then forward again. Deposit-leg starts are
   dropped; the installation-payment leg is never recorded. So Booking payment status cannot tell staff whether money
   left. `02-lifecycles.md` §Booking payment status rows to COMPLETED_REFUND and INITIATED_REFUND; `steps/08` §3
   "Refund records".
3. **The customer is told contradictory things, which produces the escalation.** The app warns "₹X will not be
   refunded" before cancel, though the customer cancel refunds in full; the chat's refund-status reply says
   "completed" at once, then "initiated", then "completed"; the amount can read ₹0 or the deposit alone.
   `01-actions.md` §Customer rows "cancel the booking", "check refund status"; core §7 driver 10.
4. **Staff screens show neither amount nor transaction.** Booking Detail Search never shows the refund amount, shows
   "Booking Fee Paid" for a refunded booking, and a cancel wipes the address and event times it reads.
   `01-actions.md` §Wiom Ops user row "search a booking".
5. **No staff tool owns the case.** No Hub screen cancels or refunds a booking; who handles a customer phoning about
   a cancel is UNKNOWN. So staff improvise from whatever screen lists the customer, and the only money button they
   have (CX plan refund) can refund the booking-fee transaction a second time for grouped bookings (ISS-BOOKING-22).
   `01-actions.md` §Wiom CX user; `steps/08` §7; core §9.
6. **Same-number overwrite and double pay are possible upstream.** A repeat booking create for the same mobile
   number resets the booking (ISS-BOOKING-02); the app calls a pending payment failed and offers a retry, so a
   customer can pay twice (ISS-BOOKING-58). Either can leave two booking-fee transactions behind one booking record.
   `steps/01` §6; `02-lifecycles.md` §Booking payment status row BOOKING_AMOUNT_VERIFIED → BOOKING_AMOUNT_PENDING.

### Q3 · What can change, and what can't?

- **Can't:** Wiom collects payment and owns the customer relationship, including disputes (company context §7;
  tradeoff 2). So the fix stays with Wiom systems, never a CSP. Neutral rules: no per-case refund deals (tradeoff 7).
- **Binding customer principles** (`11-…` §9, using §3 and §5): *one fact, one owner* (C1) and *states say what is
  true now* (C3) are what this turns on: Booking payment status says "refund completed" when nothing has moved, and
  two screens disagree. *Value is never silently absorbed* (P7) and the governing line: a booking fee owed back must
  end as a recorded decision, not a person's guess. A duplicate charge is a **financial** obligation, returned as
  money (§6).
- **Automation over headcount** (tradeoff 9; company context §4 "Operational"): a fix that adds a per-case approval
  queue goes the wrong way.
- **Can change:** booking-service refund handling, Hub read screens, chat wording, cancel-popup wording. Adding a new
  *kind* of record (a refund record) is an architectural change by `11-…` §4 and §9.3, so it goes to a person.

### Q4 · What else moves if I change it?

- **Payment system:** owns the money and every refund; its duplicate-refund behaviour is UNKNOWN (core §9;
  `steps/08` §7). Any refund record must be fed by its started/completed messages.
- **Customer backend plan refunds** (CX "Initiate refund", Refund Requests): for grouped bookings the first plan
  carries the booking-fee transaction, so a booking refund record must also see plan refunds of that transaction
  (ISS-BOOKING-22). Core §3 `HUB -- plan refunds --> CB`, `CB -- plan refund --> PAY`.
- **Customer app and chat:** the cancel warning, the refund-status reply and the "refund completed" message all read
  Booking payment status today. `01-actions.md` §Customer.
- **Connection Lifecycle OS and TAS:** every cancel path also tells them; unchanged by a refund record, but the
  refund record must not become a new cancel path (ISS-BOOKING-18). `steps/08` §2.
- **Other workflows (unchecked):** `netbox-recovery` refunds the deposit at a later exit (core §8; `steps/08` §5);
  `recharge-to-isp-renewal` owns the first plan whose transaction a plan refund touches.

### Q5 · What's already broken or unknown nearby?

- ISS-BOOKING-18 (no already-cancelled guard), ISS-BOOKING-21 (deposit refunds recorded but not sent),
  ISS-BOOKING-22 (booking fee refundable from two systems), ISS-BOOKING-03 (statuses written backwards),
  ISS-BOOKING-02 (same-number overwrite), ISS-BOOKING-58 (double pay on retry), ISS-BOOKING-23 (any Hub user can clear
  or push CSP feed items from the Attention Centre). `steps/08` §6; `steps/01` §6; `01-actions.md` §Wiom Ops user.
- Unknowns: whether the payment system refuses a second refund of a transaction; how many refunds complete; who
  handles phone cancels. `steps/08` §7; core §9.
- **How the design avoids leaning on them:** it adds no cancel or refund path (18); it reads refund truth from the
  payment system's own results, never from Booking payment status (03, 21); it keys refunds by **transaction**, not
  mobile number (02); it treats plan refunds of the booking-fee transaction as the same money (22); it removes, not
  adds, a staff money action in the Attention Centre (23).

### Q6 · How would we know it worked?

Data queries (no data access; to run):
- Per booking-fee transaction: count of refund requests and of completed refunds; target zero transactions with two
  completed refunds (booking cancel + plan refund, or two cancel paths).
- Per mobile number: count of booking-fee transactions in a booking's life; how many cancelled bookings carry two.
- Time from cancel to refund completed, by cancel path; share still not completed at 7 days.
- Share of cancelled bookings whose chat refund-status reply changed value after first being shown.
- Count of CX escalations tagged booking-fee refund, before and after (source: CX tooling; metric name UNKNOWN; ask
  where it lives).

### Q7 · Is the benefit worth the total cost? (recommendation below)

Rough judgement: one new booking-side record and two read screens, against a recurring per-case manual effort and
real money paid twice. Worth it. Cost shifts **off** Ops/CX (they stop deciding refunds) and **onto** engineering
once, plus the booking service carrying a guard on every cancel path.

### Q8, Q9, Q10: see the recommendation and the sections below.

### Q10 · Is this the right place to intervene?

No, not at the Attention Centre and not at the moment of approval. The symptom shows at a staff screen after a CX
escalation, but it starts **upstream at step 8's refund write** (status written before money; no shared record) and
**at the customer cancel screen** (a warning and a chat reply that contradict the money), and before that at step 1
(same-number overwrite and double pay). By `10-Wiom-Systems-Thinking.md` §2 this is an **information flows** problem
(staff and customer cannot see what money moved) with a **rules** gap (no guard against a second refund). The
"governs the rest" line there applies directly: a person hand-picking between two refund entries is the locator of a
missing loop. Removing the need for the manual step beats making it easier.

### Options

| # | Option | Kind | Verdict |
|---|---|---|---|
| A | **Booking refund record, no manual step.** One record per payment transaction on the booking (amount paid, from the payment system's own message; refunds asked, by which path; started; completed; amount). Every cancel path and the CX plan refund check it before asking for a refund. The manual "approve a booking refund" step is removed: there is nothing for Ops to approve, because the cancel already asked. Staff see the record read-only on Booking Detail Search | **Removes a step**; rules + information | **Recommended** |
| B | **Fix what the customer is told at cancel.** Correct the cancel warning to the refund the path actually gives; stop writing COMPLETED_REFUND at cancel; the chat's refund-status reply reads the refund's real started/completed state and amount | **Different place in the journey** (the customer's cancel in step 8, before any escalation) | Recommended as part of A; alone it leaves staff blind and the double refund in place |
| C | **Show staff more on Booking Detail Search.** Add paid transactions and refund results to the existing read screen; keep everything else | Information only | Partial: cheap, but staff still lack a rule that stops a second refund, and the status field stays wrong |
| D | **A refund approval queue in Wiom Hub** with duplicate detection by mobile number | Adds a step | Rejected: adds a refund path without a shared record (ISS-BOOKING-18 forbids), keys on mobile number (ISS-BOOKING-02), adds per-case headcount (tradeoff 9) |
| E | **Upstream: stop the second transaction existing.** Booking create refuses to overwrite a paid booking for the same mobile number; the app treats "pending" as pending, not failed, and blocks a retry while a payment can still settle | Different place (step 1) | Worth doing; addresses one cause of two entries, but not refunds that are already wrong |

### Recommendation: A with B (E queued behind)

**Rules.**
- A refund is asked for **per transaction**, once. Before any path (customer cancel, Wiom-side cancel, system closure,
  CX plan refund) asks the payment system to refund a transaction, it checks the refund record; if a refund is already
  asked or completed for that transaction, it does not ask again.
- No staff action approves a booking-fee refund. Staff never pick between amounts; the amount is the transaction's
  paid amount less the path's governed charge (the ₹15 Wiom-side charge stays a code default; no new threshold).
- A transaction found paid twice for one booking (double pay, overwrite) is a **financial obligation**: the extra one
  is refunded as money by the same rule, recorded on the same record.

**States.**
- The refund record carries its own states per transaction: asked → started → completed, or failed. Booking payment
  status stops being the refund truth: the cancel no longer writes COMPLETED_REFUND; screens and chat read the record.
  This is a new kind of truth, so it goes to a person (`11-…` §9.3).

**Information flow.**
- Customer: cancel popup states what this path refunds; chat refund-status reads the record (asked, started,
  completed, amount, date). One answer, which does not flip.
- Ops and CX: Booking Detail Search shows, per transaction, paid amount, refund asked (path, date), started,
  completed, amount. The Attention Centre is not involved.

**Money.** The payment system still moves all money. No new money path is created.

**Who does what.** The booking service owns the record and the guard. Ops/CX read and explain; they act only on a
refund the record shows **failed or not completed after the payment system's window**, which goes to the payments
owner (Q8). The customer does nothing new.

**What else moves (Q4).** Every cancel path in the booking service; CX plan refunds in the customer backend for
grouped bookings (must check the record); the chat refund-status reply and cancel popup; Booking Detail Search. Across
workflows (unchecked): `netbox-recovery` deposit refund at exit should read the same record so a deposit is not
refunded twice; `recharge-to-isp-renewal` plan refunds.

**Cost and shifted burden (Q7).** Build: moderate (one record, a guard in each cancel path, two read surfaces, copy
changes). Run: low. Burden moves off Ops/CX (no per-case decisions) and off the customer (no escalating to learn the
status). One new burden: engineering must route every future refund path through the record.

**Outside the normal case (Q8).**
- Payment system refund fails or never answers → record stays "asked" or "failed"; a named payments owner works a
  daily list of these (who: UNKNOWN; question for a person).
- Two transactions for one booking (double pay or overwrite) → both on the record; extra one refunded by rule.
- A plan refund raised by CX for a grouped booking's first plan after the booking was cancelled → blocked by the
  guard; CX sees why.
- A customer cancels, then rebooks the same number → the new booking's transactions are separate rows; the old
  refund stays visible (needs ISS-BOOKING-02 handled, or the overwrite erases history; implementation must confirm).
- Deposit refunds that are recorded but never sent (ISS-BOOKING-21) → shown as "asked, not started", not as paid.

**Issues touched (Q5) and how it avoids leaning on them.** See Q5: no new cancel path; truth from payment results,
not from Booking payment status; keyed by transaction, not mobile number; plan refunds included.

### Known and assumed (Q9)

- **Known (folder):** Attention Centre cannot refund; no Hub booking-fee refund tool; one booking record per mobile;
  customer cancel already requests full refunds and writes COMPLETED_REFUND early; ten cancel paths with no guard;
  plan refunds can hit the booking-fee transaction.
- **The assumption that could overturn it:** that the "two entries with two amounts" are an artefact of staff screens
  and refund records (two transactions, a plan-fee transaction plus a fee transaction, or two CSP feed items for a
  rerouted booking), **not** two genuine bookings the booking service tracks separately. If they are two real
  bookings, the overwrite bug (ISS-BOOKING-02) is the lead problem and option E comes first. A second hypothesis to
  test: the Attention Centre entries are two **attention-framework items for two install tasks** (one per CSP after a
  reroute), and the amounts are CSP payout lines, not refunds (inferred; the folder does not say what an Attention
  Centre item displays).
- **Queries to test it:**
  1. For the customer's mobile number: all payment-system transactions with purpose booking fee, deposit or
     installation payment, with amounts, and all refunds against each.
  2. Attention-framework items for that number or connection: how many, from which install tasks, and what amount
     field each carries.
  3. Install tasks for the connection (TAS) and CSPs on each (Wiom Hub: installation journey).
  4. Estate-wide: booking records whose booking-fee transaction id changed during their life (overwrite), and
     mobile numbers with two booking-fee transactions inside 7 days (double pay).
  5. Estate-wide: transactions with more than one completed refund, by the pair of paths that asked.

### Questions for a person; what implementation must confirm

- Person: who owns a refund the payment system failed or never answered? Who answers customers who phone about a
  cancel (core §9)? Approve the refund record as a new kind of truth (`11-…` §9.3).
- Implementation must confirm in code: whether the payment system refuses a duplicate refund; what the Attention
  Centre item shows (amount field); where the re-booking transaction comes from; whether the plan refund in the
  customer backend can see the booking's transactions.

### FACTS RELIED ON

1. The Attention Centre deactivates or pushes attention-framework items (bell inbox, pushes); it does not touch
   install cards or bookings. `01-actions.md` §Wiom Ops user row "manage CSP feed items".
2. No Wiom Hub screen cancels a booking, reassigns its CSP or changes its date; no Hub tool cancels a booking or
   refunds a booking fee. `01-actions.md` §Wiom Ops user intro; §Wiom CX user row "raise or approve a plan refund".
3. One booking record per customer mobile number. `02-lifecycles.md` §Booking intro.
4. Booking Detail Search searches by mobile, never shows the refund amount, shows "Booking Fee Paid" on a refunded
   booking, and a cancel wipes fields it reads. `01-actions.md` §Wiom Ops user row "search a booking".
5. Customer cancel at a serviceable location refunds booking fee, installation payment and deposit in full and
   writes COMPLETED_REFUND at once. `01-actions.md` §Customer row "cancel the booking"; `02-lifecycles.md` §Booking
   payment status; `steps/08` §2.
6. Ten cancel paths, each sending refunds, none checking an earlier cancel (ISS-BOOKING-18). Core §7 driver 8;
   `steps/08` §1, §6.
7. Refund-started flips COMPLETED_REFUND back to INITIATED_REFUND; deposit-leg start dropped; installation-payment leg
   never recorded. `02-lifecycles.md` §Booking payment status; `steps/08` §3.
8. Chat refund-status reply reads Booking payment status, can show ₹0 or deposit alone. `01-actions.md` §Customer row
   "check refund status".
9. Cancel popup warns the fee will not be refunded. `01-actions.md` §Customer row "cancel the booking"; `steps/08` §3.
10. Fee per location: per-region, else category base, else ₹10 (code default); per-region fees have no screen.
    `steps/01` §3; `01-actions.md` §Wiom Ops user row "set booking fees".
11. Plan-at-booking group's booking payment includes the first plan. `steps/01` §3 groups table;
    `02-lifecycles.md` §Booking payment status BOOKING_AMOUNT_VERIFIED.
12. CX plan refund can refund the booking-fee transaction for grouped bookings (ISS-BOOKING-22). `01-actions.md`
    §Wiom CX user; `steps/08` §6.
13. Repeat booking create for same mobile resets the booking (ISS-BOOKING-02); app retry can charge twice
    (ISS-BOOKING-58). `steps/01` §6; `02-lifecycles.md` §Booking payment status last row.
14. Payment system's duplicate-refund behaviour UNKNOWN. Core §9; `steps/08` §7.
15. Wiom Hub mounts every route for any signed-in user; any Hub user can clear or push CSP feed items
    (ISS-BOOKING-23). `01-actions.md` §Wiom Ops user.
16. Booking payment status can disagree with Booking status; nothing keeps them in step. `02-lifecycles.md` §Booking
    payment status "Stays in step by".

### Files read for P1

`02-workflow-context/USING-WORKFLOW-CONTEXT.md`; `00-core.md`; `01-actions.md` (§Customer, §Wiom Ops user, §Wiom CX
user); `02-lifecycles.md` (§Booking: Booking status, Booking payment status, Customer booking state, Booking install
marker, Booking refund timer); `steps/01-booking-fee-paid.md`; `steps/08-cancellation-and-refund.md`;
`00-global-context/00-Wiom-Company-Context.md`; `00-global-context/02-Wiom-Strategic-Tradeoffs.md`;
`00-global-context/Wiom-System-Terminology.md` (grep for Attention terms);
`01-solution-context/10-Wiom-Systems-Thinking.md`; `11-Wiom-Customer-OS-Principles-WIP.md`;
`12-Wiom-CSP-OS-Principles-WIP.md`; `15-Wiom-Evidence-Principles-WIP.md`; `03-interdependence-context/README.md`.

---

## P2 · Technician: the date jumped to today, the address is stale, the masked call rang out

### Parts read, and why

- `00-core.md` (already read). Router (§5) rows matched: "A date moved without the other side agreeing" (CSP owner;
  Install task; steps 4, 2) and "Technician late, or the day passed with no one" (Technician; Install task, Booking
  status; steps 5, 4). The address half has no router row of its own; step 2 (address) is in the first row's list.
- `01-actions.md` §Technician (router), §CSP owner rows "change the date", "call the customer", "assign or change
  the Technician", "decline or report it cannot be done", "open an install already assigned"; §Customer rows "choose
  another date", "pick an install date", "cancel the booking" (the only described ways a date or address moves).
- `02-lifecycles.md` §Install task (router), §Connection and §Allocation (to see what an address change would need to
  move), §Measures and clocks (install deadline, CSP date-change window).
- `steps/04-slot.md`, `steps/02-address-and-request.md`, `steps/05-technician-and-arrival.md` (router; step 2 and
  step 3 are upstream of 4 and 5). `steps/03-csp-allocation.md` read for P3 but used here for "TAS reads the booking at
  task creation".
- Personas: `13-CSP-Persona.md` says Technician work is "a separate app and a separate person" outside its scope.
  **No Technician persona exists**; reasoning about the Technician below is mine, marked as such.

### Checking the reporter's beliefs against the folder

| Reporter's belief | What the folder says | Source |
|---|---|---|
| The install list "changed overnight": tomorrow's visit is now today's | Only one described path moves a confirmed date **earlier**: the customer re-picking a date. The window when changing a date already set runs from the proposed date (or today) to today + 1 (code default); TAS stores whatever date the customer last accepted and re-anchors the deadline, **without asking the CSP**, and "nothing tells the CSP the date moved except the changed date on the task". A CSP change can only go to tomorrow or later; automatic re-dates only move later. A second reading: nothing changed and the calendar day turned (yesterday's "tomorrow" is today's "today"). Which one happened is UNKNOWN | `01-actions.md` §Customer row "choose another date"; `steps/04` §2 branches, §3, §4 levers; `02-lifecycles.md` §Measures and clocks "CSP date changes" |
| The address on the task is the old one the customer gave | TAS reads the booking (address, name, group, deposit, date) **once, when it creates the install task**. The customer's address-change route sends no connection request and skips the status check; the folder describes **no message that carries a later address change to TAS** (inferred: the task keeps the address read at creation). If the customer only *told* someone they were shifting lanes, no system holds the new lane at all | core §3 (`TAS -- read the booking at task creation --> BS`); `steps/03` §2, §3 "The booking read at creation"; `steps/02` §2 branch "The customer changes the address"; `02-lifecycles.md` §Booking status row VERIFIED, ADDRESS_PENDING → G2_TRIGGERED |
| A masked call should reach the customer | Masked through IVR when the app flag is on (default on) and a calling code exists; otherwise the real number. Nothing tells the caller whether the number was masked; whether customers answer or use the masked number is UNKNOWN | `01-actions.md` §Technician row "call the customer", §CSP owner row "call the customer"; `steps/05` §3, §7 |
| Calling the CSP office is the only other move | Correct. The Technician's app offers no decline, failure report, cancel on site, date change or reassignment; only call the customer, confirm arrival and the on-site steps. Only the CSP can report "cannot be done" | `01-actions.md` §Technician intro and rows |

### Q1 · Where does this problem live?

- **Steps:** 4 (date changes) and 5 (Technician named, call, arrival), fed by 2 (address) and 3 (the booking read at
  task creation).
- **Actors:** Technician (shows the symptom); customer (moves the date, holds the true address); CSP owner or Admin
  (the only one who can act on the task).
- **Actions:** `Customer app: choose another date` / pick an install date (moves TAS's date); the customer's address
  change (cancel reason "wrong address"); `Technician's app: call the customer` (masked); `Technician's app: open a
  named install`; `CSP app: decline or report it cannot be done` (what follows a wasted visit).
- **Records:** Install task (TAS) and its confirmed date and install deadline; the booking's date and address (booking
  service), which the task copied once at creation.
- Sources: core §3, §4; `01-actions.md` §Technician, §Customer; `02-lifecycles.md` §Install task;
  `steps/04` §1–2; `steps/05` §1–2.

### Q2 · Why does it happen?

1. **The customer's date wins and nobody on the CSP side is told.** TAS stores the date the customer last accepted
   and re-anchors the deadline; the change goes to the booking service (customer chat) and, if a Technician is named,
   TAS re-sends the Technician-assigned message **to the booking service**. Nothing in the folder pushes the change to
   the named Technician or the CSP. Core §7 driver 5; `steps/04` §2 (main-path diagram), §3; `01-actions.md` §Customer
   row "choose another date" ("Nothing tells the CSP the date moved").
2. **The address is a copy taken at task creation.** Two systems hold it (booking service owns, TAS copied), with no
   update path described. Core §7 driver 2 ("two copies of progress… nothing reconciles"); `steps/03` §3.
3. **No address re-check after payment.** The only zone check is at the connection request; an address change sends
   no request, so a move to another lane is never re-checked against the zone or the CSP. `steps/02` §3 "No
   serviceability check after payment", §2 branch "The customer changes the address".
4. **The Technician's only verification tool is a phone call**, masked, with no answer guaranteed and no fallback.
   `steps/05` §3 "Calling", §7.
5. **The Technician has no lever and carries the consequence through the CSP.** No Technician-side action exists; the
   CSP's card goes red after the slot day ends and the 72-hour removal clock runs; the customer gets a 21:00 breach
   message naming the Technician; Quality OS takes an on-time flag anchored on the date. Moving the date earlier
   shortens all of these. `01-actions.md` §CSP owner row "read the home-feed card"; `02-lifecycles.md` §Booking status
   row INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED, §Measures and clocks; `steps/04` §5.
6. **A wasted visit has unclear consequences.** If the house is vacated, the CSP's only move is "report it cannot be
   done": a failure that reroutes and uses one of the install tries (the fourth ends the booking with a refund). Quality
   OS counts it against the CSP only for listed reasons (most go unscored in code, inferred). `01-actions.md` §CSP owner
   row "decline or report"; `steps/08` §2.
7. **Social cost (my reasoning, no Technician persona).** The Technician hesitates to call the CSP office because it
   reads as not managing his own list; the CSP persona's fear of "looking slow" and the S1 constraint point the same
   way. `13-CSP-Persona.md` §3; `12-…` §7 S1.

### Q3 · What can change, and what can't?

- **Can't:** the customer stays Wiom's (company context §7; tradeoff 2): the CSP or Technician must not become the
  owner of the customer's address or date by negotiating it; Wiom keeps the relationship. Where customer and CSP
  interests conflict, the customer wins and the CSP's cost is named (tradeoffs, "The one that governs the rest").
- **Customer principles (`11-…`):** *one fact, one owner* (C1) is what this turns on: the address has an owner (booking
  service) and a stale copy (TAS). *Auto-confirm a slot if they do not reply* is settled **no** (§7), so a silent
  customer must not be treated as confirming.
- **CSP principles (`12-…` §11, all four gate tests):** *risk follows control* (P4): a CSP must not lose a slot or
  quality standing for a date or address the customer moved; *no changes out of the blue* (E1); *never left looking
  small* (S1); *their effort is not how we grow* (F3): a design that relies on the Technician chasing the customer
  fails it.
- **Can change:** who is told of a change, whether the task's address is read live, a customer-side confirmation,
  how a wasted visit is attributed.

### Q4 · What else moves if I change it?

- **TAS:** the install task's date, address and install deadline; the home-feed card (gateway red/amber); badges.
  `02-lifecycles.md` §Install task, §Install badge.
- **Booking service:** owns address and date; breach timers (21:00) and slot-day check-ins (09:00, 15:00, messages
  only) read its own copy. `02-lifecycles.md` §Measures and clocks.
- **Connection Lifecycle OS / Capacity Coverage OS / Demand Allocation OS:** a new lane may sit in another zone or
  suit another CSP; re-checking an address would touch the connection and allocation. `02-lifecycles.md` §Connection
  row (new) → REQUESTED, §Allocation.
- **Quality OS:** the on-time flag anchored on the date; failure attribution. `steps/04` §5; `01-actions.md` §CSP
  owner row "decline or report".
- **Attention framework / CSP gateway:** where a push to the Technician and CSP would go. Core §3.
- **IVR:** masked calling. **Other workflows (unchecked):** `install-slot-scheduling`, `technician-job-execution`,
  `install-decline-exit` (core §8).

### Q5 · What's already broken or unknown nearby?

- ISS-BOOKING-03 (date, address, Technician-assigned and arrival messages write over a cancelled status; a slot
  accept re-confirms to TAS with no status check), ISS-BOOKING-05 (Connection Lifecycle OS takes requests from any
  caller), ISS-BOOKING-07 (IVR/callback confirmations are not proof of the customer's act), ISS-BOOKING-08 (TAS does not
  check the named Technician belongs to the CSP). `steps/02` §6, `steps/04` §6, `steps/05` §6.
- Unknowns: whether customers answer masked calls; how often CSPs self-name; the live date window (prod UNKNOWN).
  `steps/05` §7; `steps/04` §4.
- **How the design avoids leaning on them:** a customer confirmation must be the customer's own act in the app, never
  an IVR press (07); address changes do not create a new connection request through the open route (05); messages
  carrying the change are not read as proof the booking is live (03); the notice goes to the task's current assignee
  as TAS holds it, without treating that name as proof of who works (08).

### Q6 · How would we know it worked?

Queries to run (no data access):
- Install tasks whose confirmed date moved **earlier** after a Technician was named: count, who moved it, outcome
  (arrived same day, red card, reported failed, rerouted).
- Install tasks whose booking address changed after task creation: count; outcome; failure reasons on those.
- Reported-failed reasons "customer not available / wrong address" (exact codes from TAS) per 100 installs, before
  and after.
- Masked calls per install task before arrival: attempts, answered share (IVR call records).
- Share of installs where the customer confirmed on the day (new signal) and arrival rate on those vs unconfirmed.

### Q7 · Is the benefit worth the total cost? (see recommendation)

A wasted visit costs a CSP slot, a reroute (an install try) and a customer delay; the fix is mostly information
routing plus one customer tap. Worth it. Burden moves off the Technician (chasing) and the CSP office (fielding calls)
onto the customer (one confirmation, in the app they already use) and engineering once.

### Q10 · Is this the right place to intervene?

The symptom shows at the Technician's departure (step 5), but it starts **at step 4's rule that the customer's date
wins silently** and **at step 3's one-time copy of the address**, and the information that settles it (where the
customer is, today) sits with the customer, not the Technician. By `10-Wiom-Systems-Thinking.md` §2 this is
**information flows** (the person who acts cannot see the change) plus **rules** (a stale copy is allowed to stand).
Removing the need for the Technician's verification call beats making the call work better.

### Options

| # | Option | Kind | Verdict |
|---|---|---|---|
| A | **Change notice to the named Technician and the CSP.** When the date or address changes after a Technician is named, TAS pushes it to the assignee and the CSP's feed with old → new and "changed by the customer"; the task carries a "changed" marker until opened | Information, at steps 4–5 | Part of recommendation |
| B | **One live address.** The task reads the address and location from the booking service rather than a copy; an address change after task creation re-checks the zone, keeps the CSP if the zone and CSP still fit, and re-routes **as a non-failure** (no install try used, nothing counted against the CSP) if not | Rules + information | Part of recommendation |
| C | **Customer confirms on install day; the verification call goes away.** On the install day morning the customer app asks the customer to confirm "home today at this address" (with the map pin), or change it. The answer shows on the Technician's task as confirmed / changed / not answered. The Technician's "is this still right?" call is no longer needed | **Removes a step** (the verification call), and **intervenes at a different place in the journey** (the customer, before the Technician leaves) | **Recommended core** |
| D | **Earlier dates need the CSP's yes.** A customer may move a date later freely; a move earlier than the current date, once a Technician is named, waits for the CSP's acceptance, otherwise the old date stands | Rules, at step 4 | Not recommended now: adds a negotiation the customer sees, and the folder cannot tell how often earlier moves happen (Q9). Revisit if data shows earlier moves cause failed visits |
| E | **A Technician "can't confirm the customer" button** that sends Wiom a request to reach the customer | New human queue | Rejected: no team works call requests today (`steps/08` §2, §7); adds headcount (tradeoff 9); promises an action that doesn't exist, which the CSP app already does ("we will talk to the customer") |

### Recommendation: C, with A and B

**Rules.**
- The address and date the Technician sees are always the owners' current values: address from the booking service,
  date from TAS. No stale copy may stand.
- An address change after allocation re-checks the zone. Same zone, CSP still fits: the task keeps its CSP and
  Technician, and gets the notice. Otherwise: a re-route that **does not count as an install failure** and is not
  scored against the CSP (the customer moved, so the CSP had no control).
- A visit wasted because the customer moved, or was not at the address they confirmed that morning, is recorded with
  a reason that is never attributed to the CSP.
- Silence is not confirmation (settled, `11-…` §7). An unanswered morning check leaves the task "not confirmed"; it
  does not cancel or move anything.

**States / information.**
- The install task shows a day-of confirmation value from the customer: confirmed, changed, or not answered (a new
  field; implementation decides whether this is a state or an attribute, and a new kind of truth goes to a person,
  `11-…` §9.3).
- Change notices (A) to the named assignee and the CSP: what changed, from what to what, by whom (the customer).
- The customer's morning prompt reuses the slot-day check-in moment that already exists (09:00, messages only) and
  makes it answerable; its words are for the design lane.

**Money.** None moves. The CSP payout is not affected by a customer-caused re-route.

**Who does what.** The customer confirms or changes in the app; the system routes the change; the Technician reads
one screen and goes, or doesn't; the CSP office is told rather than asked; nobody at Wiom handles a call queue.

**What else moves (Q4).** TAS task date/address reads and a new day-of field; the booking service's address-change
route (zone re-check; must not use the open request route); Demand Allocation OS (non-failure re-route); Quality OS
(reason not attributed); attention framework (the notice); customer app (the morning prompt). Across workflows,
unchecked: `install-slot-scheduling`, `technician-job-execution`, `install-decline-exit`.

**Cost and shifted burden (Q7).** Build: moderate (one customer prompt, one TAS field, one notice, the address read,
the zone re-check and a non-failure re-route reason). Run: none. Burden: off the Technician (no chasing, no
embarrassing call to the office), off the CSP office; onto the customer, one tap on install day.

**Outside the normal case (Q8).**
- Customer doesn't answer the morning prompt **and** the masked call → task shows "not confirmed"; the Technician
  decides; if the visit is wasted, it is recorded with the non-attributed reason and the date re-pick goes to the
  customer (no human queue). Whether the CSP still gets a later slot is for implementation.
- Customer changes to an address outside the zone → booking follows the existing "outside every zone" handling
  (today: waits for the 14-day cap; that defect stays, see core §7 driver 3); flag as a gap for the
  `serviceability-waitlist` hand-off.
- Customer moves the date earlier after the Technician has planned elsewhere → the notice arrives; the CSP may move
  the date once (existing rule) if it cannot make it; not counted as late against the CSP if the move came inside the
  same day (implementation to settle the on-time anchor).
- Customer confirms and still isn't home → recorded as such; repeated cases are a signal about the confirmation, not a
  reason to penalise the customer (C4, attribution from evidence).
- Old app builds without the prompt → task shows "not answered"; behaviour as today.

**Issues touched (Q5).** See Q5: customer's own act only (07); no new open request route (05); not reading booking
statuses as live (03).

### Known and assumed (Q9)

- **Known (folder):** the customer's date wins without asking the CSP; no change notice to the CSP or Technician is
  described; TAS reads the booking at task creation; the address-change route sends no request; masked calling has no
  fallback; the Technician has no actions beyond calling and the on-site steps.
- **Inferred:** that a later address change never reaches TAS (the folder describes no path; it doesn't state the
  negative outright).
- **The assumption that could overturn it:** that the date and address actually changed **in the system**. If the
  "overnight change" was the calendar day turning, and the lane change was only said aloud and never entered, then
  options A and B fix nothing; C alone (the customer's own day-of confirmation) still holds and becomes the whole
  answer.
- **Queries to test it:**
  1. For this task: TAS's confirmed-date history (values, times, source), and the booking's date history.
  2. For this booking: address-change events after the install task was created, and the address TAS holds now.
  3. Estate-wide: share of install tasks with a confirmed date moved earlier after a Technician was named.
  4. Estate-wide: share of install tasks whose booking address differs from the task's address at arrival or failure.
  5. IVR: masked calls per task before arrival, answered share.

### Questions for a person; what implementation must confirm

- Person: should a customer-caused wasted visit carry any consequence for the customer (it should not by `11-…`
  P4/C4; confirm)? Who owns a Technician's experience, given no Technician persona exists?
- Implementation must confirm in code: whether TAS ever refreshes the address from the booking; what the Technician's
  app shows for a date change; whether a customer can reach the date page before any breach on the live groups (the
  folder shows the window but not every entry point); what the slot-day check-in messages say.

### FACTS RELIED ON

1. TAS reads the booking (address, name, group, deposit, date) when it creates the install task. Core §3; `steps/03`
   §2 diagram, §3.
2. The customer's address-change route sends no connection request; change routes skip the status check.
   `steps/02` §2 branches; `02-lifecycles.md` §Booking status row VERIFIED, ADDRESS_PENDING → G2_TRIGGERED.
3. No serviceability re-check after payment; the only check is the zone lookup on the connection request.
   `steps/02` §3.
4. TAS stores whatever date the customer last accepted, anchors the deadline on it, and asks no one; nothing tells
   the CSP except the changed date. `steps/04` §2 branches, §3; `01-actions.md` §Customer row "choose another date".
5. The date window when changing a date already set: proposed date (or today) to today + 0 + 1 (code default; prod
   UNKNOWN). `steps/04` §4; `steps/02` §3.
6. CSP date change: once, to tomorrow through current + 3; the app offers the three days after the current date.
   `01-actions.md` §CSP owner row "change the date"; `02-lifecycles.md` §Measures and clocks.
7. Automatic re-dates move a past or late date to tomorrow, at most twice. `steps/04` §2 branches, §4.
8. On a CSP date change the customer gets a chat message; TAS re-sends the Technician-assigned message to the booking
   service. `steps/04` §2 main-path diagram.
9. The Technician's app offers no decline, failure report, cancel on site, date change or reassignment.
   `01-actions.md` §Technician intro.
10. Calls are masked through IVR when the flag is on and a calling code exists; the caller isn't told if masked;
    whether customers use the masked number is UNKNOWN. `01-actions.md` §Technician, §CSP owner "call the customer";
    `steps/05` §3, §7.
11. The CSP gateway shows a card red once the slot day ends (badge NORMAL), counting down the 72-hour install
    deadline. `01-actions.md` §CSP owner "read the home-feed card"; `02-lifecycles.md` §Measures and clocks.
12. At 21:00 on the slot day with no arrival, the customer gets a breach message with the Technician's name and
    number; nothing goes to the CSP. `02-lifecycles.md` §Booking status row INSTALLATION_ROHIT_ASSIGNED →
    ROHIT_ASSIGNED_BUT_SLOT_BREACHED; `steps/05` §2.
13. A CSP-reported failure reroutes and uses an install try; the fourth failure ends the connection with a refund;
    Quality OS scores only listed reasons with a Technician assigned. `01-actions.md` §CSP owner "decline or report";
    `02-lifecycles.md` §Connection row PENDING_INSTALL → REQUESTED; `steps/08` §2.
14. Slot-day check-ins at 09:00 and 15:00 are messages only. `02-lifecycles.md` §Measures and clocks.
15. Quality OS's on-time outcome depends on the date. `steps/04` §5.
16. The "we will talk to the customer" copy in the CSP app has no code behind it; nobody works call requests.
    `01-actions.md` §CSP owner "decline or report"; `steps/08` §2.

### Files read for P2

Same guide and global files as P1, plus: `01-actions.md` §Technician, §CSP owner; `02-lifecycles.md` §Connection,
§Allocation, §Install task (with Install task status, Install deposit, Install badge), §Measures and clocks;
`steps/02-address-and-request.md`; `steps/03-csp-allocation.md`; `steps/04-slot.md`;
`steps/05-technician-and-arrival.md`; `01-solution-context/13-CSP-Persona.md`; `14-Customer-Persona.md`.

---

## P3 · Customer: the installer changed three times in ten days, each starts over, nobody says why

### Parts read, and why

- `00-core.md` (already read). Router (§5) rows matched: "The customer can't tell what is happening or when"
  (Customer; Customer booking state, Booking install marker; steps 2, 3, 5) and "CSPs keep declining, or bookings
  bounce between CSPs" (CSP owner; Allocation, Install task; steps 3, 8).
- `01-actions.md` §Customer (rows "read the chat banner", "request a call", "cancel the booking", "chat: save the
  address"), §CSP owner rows "assign or change the Technician", "open a new booking", "decline or report", "open an
  install already assigned".
- `02-lifecycles.md` §Customer booking state, §Booking install marker (router), §Allocation, §Install task, §Connection,
  §Measures and clocks (14-day cap, install tries, acceptance window).
- `steps/03-csp-allocation.md`, `steps/05-technician-and-arrival.md`, `steps/08-cancellation-and-refund.md`,
  `steps/02-address-and-request.md` (router; step 2 is upstream of 3). No extra step needed.
- `14-Customer-Persona.md` (the first-time buyer's question order); `13-CSP-Persona.md` (why an Admin taps "Change").

### Checking the reporter's beliefs against the folder

| Reporter's belief | What the folder says | Source |
|---|---|---|
| Each name change means the job moved to someone new | Two different mechanisms produce a new name and number in the customer's chat: **(a) a reroute to another CSP** (decline, acceptance window passing, CSP-reported failure, install deadline), which creates a new install task for a new CSP whose Technician is then named; **(b) a change of Technician inside the same CSP**, allowed at any point up to the final state, including the Admin trap where opening "Change" and tapping "Send to team" assigns the person tapping. Each assignment sends the customer the new name and number | `02-lifecycles.md` §Install task intro ("one install task per allocation offer"), rows TECHNICIAN_ASSIGNED → TECHNICIAN_ASSIGNED; `01-actions.md` §CSP owner row "assign or change the Technician"; `steps/05` §2 branches |
| Nobody has said why | Correct for reroutes: "When a CSP declines, fails or times out and the booking reroutes, no message reaches the customer and the banner does not change." The decline/failure reason is never passed to the customer. The Booking install marker value for a re-assignment exists but is written only if a sender puts it in a message | `01-actions.md` §Customer row "read the chat banner"; `steps/08` §3 "After a failure"; `02-lifecycles.md` §Booking install marker BOOKING_INSTALLATION_SLOT_RE_ASSIGNED |
| Something may be wrong with my lane | Not established. A decline adds a permanent refusal for **this connection** with this CSP, not the area; reroutes also come from timeouts (the CSP did not name a Technician within the window) that say nothing about the lane. The reason mix is UNKNOWN for this booking | `01-actions.md` §CSP owner row "decline or report" ("The refusal is for this one connection, not the area"); `steps/03` §2 branches |
| "I'll be sent back to the start if it happens again" | Partly true. The 14-day cap, counted from the booking payment, cancels and refunds even mid-install, and the fourth install failure ends the booking with a refund; either way the customer would have to book again. At day 10 the cap is 4 days away (code default) | `02-lifecycles.md` §Measures and clocks (14-day cap, install tries); `steps/08` §2 rows "14-day cap", "Install tries exhausted" |
| Each new person calls as if starting over | Consistent with the folder: a new task is created from the booking record (address, name, group, deposit, date); the CSP app's "Updates" timeline is built per task, and the next CSP sees only area, address and date. Nothing carries what an earlier Technician learned. What the callers actually ask is outside the folder (inferred) | `steps/03` §2, §3 "What the CSP is told"; `01-actions.md` §CSP owner row "open an install already assigned" |
| "I don't know who to ask" | Correct. "Request a call" creates a Cancel call request **nobody works**; the chat banner shows "booking done" whatever the CSP side is doing; delay messages come from the booking service's own 48-hour clock, which cannot see CSP work | `01-actions.md` §Customer rows "request a call", "read the chat banner"; `steps/03` §3 "What the customer is told"; `02-lifecycles.md` §Customer booking state |

### Q1 · Where does this problem live?

- **Steps:** 3 (allocation and reroute) and 5 (Technician named or changed), with 8 (CSP-reported failure, reroute,
  the 14-day cap) and 2 (the "confirmed" message and the booking record every new task copies).
- **Actors:** the customer (symptom); CSP owner or Admin (decline, timeout, Technician change); the system's routing.
- **Actions:** `CSP app: assign or change the Technician`; `CSP app: decline or report it cannot be done`; the
  acceptance window passing; `Customer app: read the chat banner`; `Customer app: request a call`.
- **Records:** Allocation (Demand Allocation OS) and Install task (TAS): where the moves happen; Customer booking
  state and Booking install marker (booking service): what the customer is told, which never record a reroute.
- Sources: core §2, §4 (J3 ↔ J8 loop), §5; `01-actions.md` §Customer, §CSP owner; `02-lifecycles.md` §Allocation,
  §Install task, §Customer booking state; `steps/03` §1–2; `steps/05` §1–2.

### Q2 · Why does it happen?

1. **Naming a Technician is the acceptance, and nothing tells the CSP.** Outside the acceptance rollout (default off)
   the CSP must name a Technician within the acceptance window (2 hours, code default, at any hour); if not, the task
   is cancelled and the connection reroutes. CSPs who don't know this lose bookings to timeouts. Core §7 driver 4;
   `steps/03` §2 branches, §3; `01-actions.md` §CSP owner row "assign or change the Technician".
2. **The change sheet makes accidental reassignments.** It opens with the signed-in user pre-selected; "Send to team"
   with no choice makes an Admin who opened "Change" to look the doer, and the customer gets a new name and number.
   `01-actions.md` §CSP owner row "assign or change the Technician"; `steps/05` §2 branches.
3. **Reroutes are silent towards the customer.** Two copies of progress; the booking service never records that a CSP
   dropped out; the banner and Customer booking state don't move; Booking install marker's re-assign value is never
   sent. Core §7 drivers 2, 10; `02-lifecycles.md` §Customer booking state "Stays in step by", §Booking install
   marker.
4. **Each new task starts from the booking record, not from what was learned.** One install task per allocation
   offer; the next CSP sees area, address, date; the "Updates" timeline is per task. `02-lifecycles.md` §Install task
   intro; `steps/03` §3.
5. **Timers act on stale pictures.** The 48-hour delay message cannot see a Technician; the 14-day cap can stop a live
   install (WORK_UNDER_WAY, which would defer it, is never written). Core §7 driver 9; `02-lifecycles.md` §Customer
   booking state rows, §Measures and clocks.
6. **No one answers the customer.** Call requests are not worked; Wiom Hub cannot reassign or re-date a booking; who
   handles a phoning customer is UNKNOWN. `01-actions.md` §Customer "request a call", §Wiom Ops user intro; core §9.
7. **What the customer reads into silence** (`14-Customer-Persona.md` §2, §4): the first-time buyer's first two
   questions are "does it reach my lane?" and "if not, what happens to my money?". Silence plus repeated new callers
   answers both the wrong way.

### Q3 · What can change, and what can't?

- **Can't:** Wiom owns the customer relationship (company context §7; tradeoff 2), so Wiom, not each CSP, must tell
  the customer what is happening. CSPs can't choose connections (`12-…` §8 settled); routing stays the system's.
- **Customer principles (`11-…`):** *states say what is true now* (C3) and *cooperation matters more than completion*
  (P4: "a customer is never penalised because we failed to finish something") are what this turns on: the 14-day cap
  refunding and sending a cooperative customer back to the start, because CSPs failed, is the P4 tension. Settled:
  customers see **what is happening and what to do**, never our internal classification of them or of a CSP (§7 "Tell
  them they are at risk… No").
- **CSP principles (`12-…`):** P8 *they see their own work*: the next CSP may get facts the customer gave, not a
  record of the previous CSP's performance. S2/E1: no blame language when a booking moves on. Gate test 2 (customer
  experience consistent across CSPs) directly fails today.
- **Can change:** what the customer is told on reroute and reassignment, what the next task carries, the change-sheet
  default, whether the cap reads CSP-side progress. Changing what counts as a state of the booking goes to a person
  (`11-…` §9.3).

### Q4 · What else moves if I change it?

- **TAS:** install task creation (what it copies), the Technician-assigned message, the attention log.
  `02-lifecycles.md` §Install task.
- **Demand Allocation OS / Connection Lifecycle OS:** reroute events (decline, timeout, failure) would become a source
  for customer messages. `02-lifecycles.md` §Allocation, §Connection.
- **Booking service and message orchestrator:** Customer booking state, Booking install marker, banner, chat messages;
  the 14-day cap and 48-hour delay messages. `02-lifecycles.md` §Customer booking state, §Measures and clocks.
- **CSP app:** the change sheet; what the next CSP sees. `01-actions.md` §CSP owner.
- **Quality OS:** reroute reasons (timeouts excluded from its install measure). `02-lifecycles.md` §Install task row
  → CANCELLED_BY_UPSTREAM.
- **Other workflows (unchecked):** `lead-allocation`, `install-task-lifecycle`, `install-decline-exit` (core §8).

### Q5 · What's already broken or unknown nearby?

- ISS-BOOKING-03 (Technician-assigned messages write over a cancelled booking; must not read these statuses as a live
  install), ISS-BOOKING-06 (manual accept/decline ignore the caller; must not read a decline as the CSP's own act),
  ISS-BOOKING-08 (the named Technician is not checked against the CSP), ISS-BOOKING-18 (cancel paths without a guard,
  relevant if the cap is touched). `steps/03` §6; `steps/05` §6; `steps/08` §6.
- Unknowns: live acceptance rollout mode, window and CSP app flag; how often CSPs self-name; reroute counts per
  booking. `steps/03` §7; `steps/05` §7; core §9.
- **How the design avoids leaning on them:** customer messages come from TAS/Demand Allocation OS events (who owns
  the move), never from booking statuses (03); the message never names a reason that blames a CSP, so a decline that
  may not be the CSP's own act (06) is not asserted as one; the Technician name is shown as the system holds it, not
  as proof of who will come (08); no new cancel path is added (18).

### Q6 · How would we know it worked?

Queries to run (no data access):
- Per connection: number of install tasks before activation, and number of distinct Technicians named across them.
- Reroute causes per 100 bookings: decline, acceptance-window timeout, CSP-reported failure, install deadline.
- Within one task: Technician changes, and the share made by the person who then became the assignee (the change-sheet
  trap).
- Bookings cancelled by the 14-day cap after at least one Technician was named.
- Customer cancels with reason "delay" and Cancel call requests, per booking with ≥2 reroutes vs 0.
- Days from booking payment to Connection: ACTIVE, split by reroute count.

### Q7 · Is the benefit worth the total cost? (see recommendation)

Yes: the customer harm (fear, repeated questions, cancellations and refunds at the cap) is large against
mostly-messaging changes and two small rule fixes. Burden moves off the customer (no chasing, no repeating) and off
each new Technician (no re-asking); nothing new lands on Wiom staff.

### Q10 · Is this the right place to intervene?

The symptom is in the customer's chat, but the causes sit upstream: **step 3's acceptance rule** (timeouts because
naming a Technician is the hidden acceptance), **step 5's change-sheet default** (accidental reassignments), and the
**two-copies-of-progress design** that keeps reroutes out of the booking service. By `10-Wiom-Systems-Thinking.md` §2:
**information flows** (the customer and the next CSP cannot see what happened) and a **reinforcing loop**: each
silent reroute adds a new caller, which raises doubt and cancel risk, while the cap's clock keeps running. Telling the
customer more without reducing bounces would treat the symptom; reducing bounces without telling the customer leaves
the remaining ones silent. Both are needed, and the cheapest bounce reducers are rule fixes, not new steps.

### Options

| # | Option | Kind | Verdict |
|---|---|---|---|
| A | **Tell the customer on every move, from the owner of the move.** When an allocation moves to a new CSP, or a task's Technician changes, the customer's chat says what is true now in plain terms ("your installation is now with a different team; your date stays X; your booking fee is safe; you don't need to do anything"), with no reason that blames anyone. The banner reads from the CSP-side state, not "booking done" | Information, at the customer | Part of recommendation |
| B | **Announce the Technician once, not on every change.** Stop sending a new name and number at each assignment; send the Technician's name when the task is set for the day (a Technician named and the date is today or tomorrow), and only re-announce if that person changes after it | **Removes a step** (the repeated introductions the customer experiences) | Part of recommendation |
| C | **Carry the facts forward.** A new install task for the same connection carries what the customer already gave and what an earlier Technician confirmed (address confirmed, landmark, voice note, best time), as facts about the connection, never as a judgement about a CSP | Information across tasks | Part of recommendation |
| D | **Fewer bounces, upstream.** The change sheet opens with nothing pre-selected and needs an explicit choice; the CSP is told, on the booking push and card, that naming a Technician within the window is what keeps the booking. (Turning on the explicit acceptance rollout is the bigger version; prod mode UNKNOWN) | **Different place in the journey** (step 3 / step 5, CSP side) | Part of recommendation |
| E | **The cap does not send a cooperative customer back to the start.** When the 14-day cap fires on a booking that has rerouted (the delay is ours), the customer is offered to keep the booking (fee kept, still routed) or take the refund, rather than an automatic cancel | Rules, at step 8 | Escalate, not recommended here: it changes what the system owes and touches every refund path without the shared refund record (ISS-BOOKING-18, P1). Raise to a person |
| F | **A Wiom CX queue for bookings with ≥2 reroutes** | Human queue | Rejected: tradeoff 9; no one works call requests today; manual effort would mark the missing loop, not close it (`10-…` "governs the rest") |

### Recommendation: D + A + B + C as one design ("one install story per booking")

**Rules.**
- Fewer bounces: the change sheet requires an explicit choice (no default to the person tapping); the CSP is told
  plainly that naming a Technician within the window keeps the booking. No change to the window itself (a setting;
  `11-…` §4 says reach for settings first, and the folder shows no reason the value is wrong).
- The customer is told about a move **because a named thing happened** on the CSP side (reroute, Technician change),
  never because a booking-service clock guessed.
- No reason that attributes fault is shown to the customer (`11-…` C4, §7; `12-…` S2).
- The Technician introduction goes once, when a person is set for the day; later re-announcements only if that person
  changes.

**States / information flow.**
- The booking service records the CSP-side moves it currently drops: reroute (new team) and Technician change (it
  already has a value for re-assignment, never sent). The banner reads the live CSP-side picture ("finding a team",
  "team set, date X", "Technician set for today") rather than "booking done". Making these real states is an
  architectural change: take to a person (`11-…` §9.3).
- The customer's chat always answers "is someone coming?" from that live picture: who (if set for the day), when, and
  "you don't need to do anything".
- Facts the customer gave and facts a Technician confirmed travel with the connection to any new task (C).

**Money.** None moves. The booking fee stays held; the refund rules are unchanged (E goes to a person).

**Who does what.** CSP: one explicit choice on the change sheet. System: routes, records, tells. Customer: nothing
new. Wiom staff: nothing new.

**What else moves (Q4).** TAS task creation (carry facts), the change sheet in the CSP app, Demand Allocation OS and
TAS events as message sources, booking service banner and messages, message orchestrator content. Across workflows
(unchecked): `lead-allocation` (reroute behaviour), `install-task-lifecycle`, `install-decline-exit`.

**Cost and shifted burden (Q7).** Build: moderate (event-to-message wiring, banner source, carried facts, a CSP app
default change and a copy line). Run: none. Burden moves off the customer and each new Technician; the CSP gains one
deliberate tap on the change sheet.

**Outside the normal case (Q8).**
- **The 14-day cap fires mid-reroute** → today: cancel with full refund, customer starts over. This design does not
  change it; escalate E to a person, and the customer must at least be told before it fires what happens to the money
  (P7: value never silently absorbed; it is refunded, so say so).
- **Fourth install failure ends the booking** → same as above: refund, told plainly.
- **No CSP findable** → closure and full refund; the customer is told it is not a judgement on them; whether
  `serviceability-waitlist` should take it is a cross-workflow gap.
- **Reroute to a CSP who then times out repeatedly** → the customer sees "finding a team" without new names until a
  Technician is set for the day (B), so silence is not filled with churn.
- **Accidental reassignment still happens on old app builds** → the customer still gets only the day-of
  introduction (B), which absorbs it.
- **The customer cancels out of doubt** → existing customer cancel, full refund; call requests still unworked (a
  known gap, out of scope here).

**Issues touched (Q5).** See Q5: messages sourced from TAS/Demand Allocation OS, not booking statuses (03); no blame
asserted (06); names shown as held, not as proof (08); no new cancel path (18).

### Known and assumed (Q9)

- **Known (folder):** reroutes create new tasks and are silent to the customer; every assignment sends the customer a
  new name and number; the change sheet defaults to the person tapping; naming a Technician is the hidden acceptance;
  call requests go unworked; the 14-day cap and the fourth failure end the booking with a refund.
- **Inferred:** that the callers "start over" because nothing carries across tasks (the folder shows what the next CSP
  sees, not what a Technician asks).
- **The assumption that could overturn it:** that the three name changes were **reroutes between CSPs**. If they were
  reassignments inside one CSP (the change-sheet trap or an owner shuffling people), A and C matter less and D's
  change-sheet fix plus B carry nearly the whole answer. If they were reroutes driven by **declines naming the
  area**, the customer's fear about the lane may be right, and the honest message is about serviceability, which
  hands the problem to `serviceability-waitlist` and zone coverage.
- **Queries to test it:**
  1. For this connection: all install tasks with CSP, created time, final state and reason (TAS; or Wiom Hub
     installation journey), and allocation moves (Demand Allocation OS).
  2. For each task: assignee-change history with the actor (to spot self-assignment on "Change").
  3. For this booking: messages sent naming a Technician, with times.
  4. Estate-wide: distribution of install tasks per connection before activation; share of reroutes by cause; share
     of Technician changes where actor = new assignee.
  5. Estate-wide: bookings hit by the 14-day cap that had a Technician named at least once.

### Questions for a person; what implementation must confirm

- Person: should the 14-day cap (and the fourth-failure closure) offer a cooperative customer to keep the booking
  when the delay is Wiom's (option E)? Approve recording reroute and reassignment as booking states. Is the
  acceptance rollout on in prod?
- Implementation must confirm in code: what the Technician-assigned message to the booking service carries on a
  same-task change versus a new task; whether TAS can carry facts from a previous task on the same connection (it
  already carries a deposit payment over, `02-lifecycles.md` §Install deposit, so a precedent exists); what the
  customer's chat shows today after a reroute.

### FACTS RELIED ON

1. One install task per allocation offer; a reroute creates a new task and cancels the open one.
   `02-lifecycles.md` §Install task intro.
2. Reroute causes: decline (permanent refusal for this connection), acceptance window (2 hours, code default) passing,
   CSP-reported failure, install deadline (72 hours). `02-lifecycles.md` §Allocation rows, §Measures and clocks;
   `steps/03` §2.
3. Naming a Technician is the acceptance outside the rollout (default off); nothing tells the CSP. Core §7 driver 4;
   `01-actions.md` §CSP owner row "assign or change the Technician".
4. The change sheet pre-selects the person tapping; "Send to team" with no choice assigns them; the customer gets the
   new name and number on every assignment. `01-actions.md` §CSP owner row "assign or change the Technician";
   `steps/05` §2 branches.
5. Technician change allowed in every non-final state from TECHNICIAN_ASSIGNED on, including mid-install.
   `02-lifecycles.md` §Install task row TECHNICIAN_ASSIGNED → TECHNICIAN_ASSIGNED.
6. On a reroute no message reaches the customer and the banner doesn't change. `01-actions.md` §Customer row "read
   the chat banner"; `steps/08` §3.
7. Booking install marker BOOKING_INSTALLATION_SLOT_RE_ASSIGNED is written only if a sender puts it in a message.
   `02-lifecycles.md` §Booking install marker.
8. Customer booking state never records CSP work; TECHNICIAN_ASSIGNED, WORK_UNDER_WAY are never written; the 48-hour
   delay message cannot see a Technician. `02-lifecycles.md` §Customer booking state.
9. The 14-day cap cancels with full refund even mid-install; the fourth install failure ends the connection with a
   refund. `02-lifecycles.md` §Measures and clocks; `steps/08` §2.
10. The next CSP is told area, address and date only; TAS reads the booking at task creation. `steps/03` §2, §3.
11. The CSP app's "Updates" timeline is built from TAS's attention log per task. `01-actions.md` §CSP owner row "open
    an install already assigned".
12. "Request a call" creates a Cancel call request nobody works. `01-actions.md` §Customer row "request a call";
    `steps/08` §2.
13. The banner reads "booking done" once an address exists, whatever the CSP side does. `01-actions.md` §Customer row
    "read the chat banner".
14. Wiom Hub cannot cancel, reassign or re-date a booking. `01-actions.md` §Wiom Ops user intro.
15. A decline's refusal is for one connection, not the area. `01-actions.md` §CSP owner row "decline or report".
16. TAS carries a deposit payment over from an earlier task on the same connection (precedent for carrying facts).
    `02-lifecycles.md` §Install deposit row NOT_APPLICABLE → PAID.

### Files read for P3

Same guide and global files as P1, plus: `01-actions.md` §Customer, §CSP owner; `02-lifecycles.md` §Customer booking
state, §Booking install marker, §Connection, §Allocation, §Install task (with Install deposit), §Measures and clocks;
`steps/02-address-and-request.md`; `steps/03-csp-allocation.md`; `steps/05-technician-and-arrival.md`;
`steps/08-cancellation-and-refund.md`; `01-solution-context/13-CSP-Persona.md`; `14-Customer-Persona.md`.
Not opened: `steps/06`, `steps/07`, `03-Wiom-Platform-Overview.md`. The folder's terminology file and
`Wiom-Operational-Terminology.md` were only searched (grep for "Attention Centre" and related words, no hits); not read.
