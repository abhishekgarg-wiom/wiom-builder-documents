# Step 6 · Refund

Workflow step 6 of 6 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** A cancel from step 5 has sent refund requests. Booking payment status reads COMPLETED_REFUND (customer
cancel at a served location) or is unchanged (every other path).

| Exit | Booking payment status | What the customer has | Next |
|---|---|---|---|
| Booking-fee refund started | INITIATED_REFUND | A refund-initiated answer in chat, on asking | waits |
| Booking-fee refund completed | COMPLETED_REFUND | A "refund completed" message and notification | end |
| No answer from the legacy payment service | unchanged | Nothing more | nobody holds the case |

**Owners of the truth here.** The legacy payment service (code not in the snapshot) moves the money and is the only
record of whether each refund happened. The booking service keeps one field, Booking payment status, for all legs.

## 2. Flow

```mermaid
sequenceDiagram
    participant BS as Booking service
    participant PAY as Legacy payment service
    participant MO as Message orchestrator
    participant APP as Customer app
    participant CX as Wiom CX team
    participant HUB as Wiom Hub
    BS->>PAY: booking-fee leg: full or partial refund of the booking (or re-booking) transaction
    BS->>PAY: installation-payment leg, if paid: full
    BS->>PAY: deposit leg, if paid and the refund is full
    PAY->>BS: refund started (booking-fee leg)
    BS->>BS: Booking payment status: COMPLETED_REFUND → INITIATED_REFUND
    PAY->>BS: refund started (other legs): a key the booking service drops
    PAY->>BS: refund completed (booking-fee or deposit transaction)
    BS->>BS: Booking payment status: INITIATED_REFUND → COMPLETED_REFUND
    BS->>MO: "refund completed" with the amount
    MO->>APP: chat message and notification
    APP->>BS: Chat: check refund status
    BS-->>APP: initiated or completed, with an amount
    CX->>HUB: Wiom Hub: search a booking
    HUB-->>CX: payment status and refund label
```

Actions:
1. The cancel routine sends one refund request per leg to the legacy payment service's queue
   ([02-lifecycles.md](../02-lifecycles.md#measures-and-clocks) has the per-leg rules).
2. For the booking-fee leg the legacy payment service reports "refund started": Booking payment status moves to
   INITIATED_REFUND, from whatever it was.
3. When a refund completes for the booking, re-booking or deposit transaction, the booking service writes
   COMPLETED_REFUND, stores the amount and sends "refund completed". The installation payment's results never match
   and are dropped.
4. The customer can ask "check refund status" in chat ([01-actions.md](../01-actions.md#customer)); a Wiom CX team
   can read the booking in Wiom Hub ([01-actions.md](../01-actions.md#wiom-cx-team)).

Business branches:
- **Customer cancel at a served location.** Booking payment status already reads COMPLETED_REFUND from the cancel;
  the chat says completed at once, then initiated when the refund starts, then completed again.
- **A second cancel or closure on the same booking.** Each sends its refund requests again; the older 14-day entry
  does so whenever the first refund's started message has not landed; a booking that found no CSP stays REQUESTED after its first closure, so the request expiry closes it again
  if the booking service's cancellation never reached Connection Lifecycle OS (ISS-INSTALL-17). Whether the legacy payment service refuses the second is UNKNOWN.
- **Group H.** The refund targets a made-up transaction the booking service wrote in place of the real one.
- **After the first plan exists** (from the install day on, `address-to-install`): the first plan carries the
  booking transaction, so a Wiom Hub plan refund for the customer's active plan, or by that transaction, can refund
  the booking payment the cancel also refunds. Plan refunds and refund disputes belong to `recharge-to-isp-renewal`.
- **No answer ever comes.** Nothing re-sends or alerts; the booking keeps whatever status it had. **Nobody** holds the
  case: Wiom Hub's Refund Requests queue never lists a booking-fee refund, and no Hub screen re-sends one.

## 3. Rules, timers and money

- **One field for every leg.** Booking payment status records only refunds of the booking, re-booking and deposit
  transactions, last result wins; the stored refund amount is overwritten by each result, a deposit leg's included.
  The installation payment's refund is never recorded. The deposit refund amount is written on every cancel of a
  booking with a deposit, sent or not.
- **What the customer is told.** The cancel message gives the amount the cancel computed (step 5). The chat's
  refund-status answer reads Booking payment status and quotes the stored refund amount, else the deposit amount,
  else ₹0. Each matching "refund completed" result sends another message. What the app promised about the fee
  before the cancel: [step 5](05-cancellation.md).
- **What the Wiom CX team sees.** Wiom Hub's booking search files a refunded booking as "Booking Fee Paid"; it shows "Completed
  Refund" right after a customer cancel and "Refund not eligible" whenever the stored refund amount is zero. The
  booking detail tab's Refund section is the only Wiom Hub view labelled as a booking-fee refund: its status reads
  Booking payment status ("Completed Refund", "Initiated Refund", "Refund not eligible" or "N/A"), and its refund
  time shows only when the payment status is negative and the event map holds the older 14-day entry's queue key,
  which only that entry's older queue path writes; entries are now scheduled through EventBridge, whose handler does
  not write it, so for current bookings the time reads "N/A" on every path, and the cancel itself wipes the event map. The tab's other sections are `address-to-install`'s.
- **Who holds the case.** The legacy payment service moves the money; nobody watches it. A customer who phones has no
  Wiom Hub tool for a booking-fee refund.
- **Money.** Refunds of the booking payment, the installation payment and the customer security deposit, by the
  legacy payment service. The payments service in the snapshot has a refund route with a per-transaction cap, but
  nothing in this workflow calls it.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Where refunds go | the legacy payment service's queue (code) | Engineering | Which system's duplicate and cap checks apply |
| Reply keys per leg | booking-fee leg understood; deposit and installation legs dropped (code) | Engineering | Whether the booking ever records those refunds |
| Refund record | one payment-status field (code) | Engineering | Whether a second refund can be stopped |
| Refund-status answer | reads Booking payment status (booking service) | Engineering | What the customer is told |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 5's cancels, including the closures `address-to-install` hands over.
- **Why it exists:** the checkout promises the fee back if no net is installed, and a cancel owes it.
- **Depends on it:** the customer's trust in the fee; any report of refunds.
- **Systems touched:** booking service, legacy payment service, message orchestrator, customer app, Wiom Hub,
  customer backend (plan refunds).
- **Other workflows:** `recharge-to-isp-renewal` owns plan refunds and their Wiom Hub queue; `address-to-install`
  owns the customer security deposit refund when an install fails, through this same routine.
- **Precedents.** The customer backend's plan-refund queue keeps one pending or approved request per transaction:
  the only refund de-duplication in the code read.

## 6. Design hazards

- ISS-BOOKING-18 · refunds sent again by every cancel path, with no shared refund record · must not add a refund path
  without one idempotent record per transaction.
- ISS-BOOKING-22 · group H refunds a made-up transaction, and the booking transaction can be refunded from Wiom Hub
  as a plan · must not refund the booking payment from two systems.
- ISS-INSTALL-13 · deposit refunds recorded but not sent, and their results dropped · must not read the stored
  deposit refund as money sent.
- ISS-INSTALL-17 · a booking that found no CSP can be closed, and refunded, twice · must not assume one closure
  per booking.
- ISS-INSTALL-12 · Wiom Hub's booking search carries the happy code and Wi-Fi password to any signed-in user ·
  must not widen what that search shows.

## 7. Unknowns

- Whether the legacy payment service refuses a second refund of one transaction, and whether it refunds a payment
  the app called failed. Settles: its code and refund records.
- How many refunds never get a result. Settles: payment records joined to booking data.
- Who handles a customer whose refund did not arrive. Settles: Wiom CX team.
