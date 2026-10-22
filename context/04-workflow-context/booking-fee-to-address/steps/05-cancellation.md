# Step 5 · Cancellation

Workflow step 5 of 6 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** Any booking with a booking payment, at any stage: before the connection request (this workflow's span) or
after it (a cancel or closure raised in `address-to-install`, which hands the refund to this workflow). Nine paths
cancel. The customer's cancel runs its own routine in the booking service; every other path shares a second one.

| Exit | Booking status | Booking payment status | Connection | Next |
|---|---|---|---|---|
| Customer cancel, served location | BOOKING_CANCELLED | COMPLETED_REFUND, written at once | REQUESTED → DEACTIVATED, or PENDING_INSTALL → PENDING_DEACTIVATION | step 6 |
| Any other cancel | UNSERVICEABLE_V2 (or BOOKING_CANCELLED for a Wiom-side cancel not marked unserviceable) | unchanged until the legacy payment service answers | as above | step 6 |
| The customer asks for a call instead | unchanged | unchanged | unchanged | nobody acts |

**Owners of the truth here.** The booking service decides the cancel and the refund amounts. Connection Lifecycle OS
ends the connection; TAS cancels the install task (`address-to-install`).

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant APP as Customer app
    participant BS as Booking service
    participant CL as Connection Lifecycle OS
    participant TAS
    participant MO as Message orchestrator
    participant PAY as Legacy payment service
    alt customer cancels
        CU->>APP: Customer app: cancel the booking
        Note over APP: "If you cancel this booking, ₹{fee} won't be refunded"
        APP->>BS: cancel with a reason
        BS->>BS: Booking status: CUSTOMER_SLOT_CONFIRMED → BOOKING_CANCELLED
        BS->>BS: Booking payment status: BOOKING_AMOUNT_VERIFIED → COMPLETED_REFUND
        BS->>CL: customer cancellation, customer source
    else a booking service timer (day 5, 14-day cap, older 14-day entry)
        BS->>BS: Booking status: VERIFIED → UNSERVICEABLE_V2
        BS->>BS: Customer booking state: PAID_NOT_CONFIRMED → CANCELLED_REFUND_INITIATED
        BS->>CL: customer cancellation, system source
    else no CSP findable (connection still REQUESTED)
        CL->>BS: closure
        BS->>BS: Booking status: CUSTOMER_SLOT_CONFIRMED → UNSERVICEABLE_V2
        BS->>CL: customer cancellation, system source
    else tries exhausted, request expired, or TAS's final task-cancelled
        CL->>BS: closure (tries exhausted, request expired)
        TAS->>BS: task cancelled, no further attempts
        BS->>BS: Booking status: CUSTOMER_SLOT_CONFIRMED → UNSERVICEABLE_V2
        BS->>CL: customer cancellation, system source
        Note over CL: refused when the connection is already PENDING_DEACTIVATION or DEACTIVATED
    end
    CL->>CL: Connection: REQUESTED → DEACTIVATED, or PENDING_INSTALL → PENDING_DEACTIVATION
    CL->>TAS: deactivation started (when PENDING_INSTALL): TAS cancels the install task
    BS->>PAY: refund requests (step 6)
    BS->>MO: cancel message with the refund amount
    MO->>APP: chat message
```

Actions:
1. A cancel arrives: the customer's, a booking service timer, a Wiom-side call or message, or a closure from the CSP
   side.
2. The booking service writes the cancelled status, clears the address, date, Wi-Fi name and password, group,
   install marker and event times, and (customer cancel only) writes Booking payment status: → COMPLETED_REFUND. It
   keeps who, when and why: every cancel stores a cancel reason (the customer's reason, or one code per system path)
   and a cancel time on the booking, and publishes a cancel analytics event with who started it, the reason and the
   refund amount; the lifecycle paths also record their signal on the account's Customer booking state record.
   Nothing on the customer's or the Wiom CX team's screens shows the reason; Wiom Hub's booking detail shows the cancel time
   only for BOOKING_CANCELLED and BOOKING_AUTO_CANCELLED, so every system cancel (UNSERVICEABLE_V2) reads "N/A".
3. It sends the refund requests → [step 6](06-refund.md), and the customer cancellation to Connection Lifecycle OS,
   which ends or parks the connection; TAS cancels any install task.
4. It sends the customer a cancel message (by path, below).

Business branches (the nine paths, and one that is not):

| Path | Starts it | Booking status | Refund | What the customer is told |
|---|---|---|---|---|
| Customer cancel, served location | Customer app: cancel the booking | BOOKING_CANCELLED | Booking payment, installation payment, any paid deposit: in full | Before: the fee "won't be refunded". After: a cancel message with the total refund |
| Customer cancel, location marked unserviceable | The same, for a booking whose stored serviceability flag reads false; nothing in the code read writes false (both writers write true), so only older records reach it | UNSERVICEABLE_V2 | Booking payment and installation payment; no deposit | The cancel message twice, the first with a stale amount |
| Wiom-side cancel | The open cancel route or a mark-cancel message; no Wiom Hub screen sends either | BOOKING_CANCELLED, or any status the caller names | The full-refund rule (below) | A cancel notification; the chat message only when the caller forces a full refund |
| Mark-unserviceable message | Its sender is not in the snapshot | UNSERVICEABLE_V2 | Full | A notification only |
| Day-5 auto-close | Customer booking state still PAID_NOT_CONFIRMED when the timer fires (counted from the account's first-payment time); also a booking whose payment was recorded after its request (step 1) | UNSERVICEABLE_V2 | Full | An auto-cancel message quoting the total paid |
| 14-day cap | Counted from the account's first-payment time; Booking status below NETBOX_CONFIGURED | UNSERVICEABLE_V2 | Full | A cancel message with the refund amount |
| Older 14-day refund entry | 14 days after a booking payment; if the install marker shows the install under way, once more 24 hours later, cancelling then unless the install is done or the Netbox signal exists | UNSERVICEABLE_V2 | Full | A notification only |
| Closure (no CSP findable, tries exhausted) or a final task-cancelled message | `address-to-install` | UNSERVICEABLE_V2 | Full | A cancel message with the refund amount |
| Request expiry | The connection still REQUESTED after 7 days (`address-to-install`) | UNSERVICEABLE_V2 | Full, unless the payment status is already negative or the task completion handshake (happy code) is recorded | A cancel message with the refund amount |
| "The Technician asked me to cancel" | The app has a dialog for it, but the booking service serves no such reason | — | — | — |

- **The customer asks for a call instead** (price, delay, an unclear process): Cancel call request: (new) →
  REQUESTED and a "call request submitted" message. **Nobody** works these requests: nothing reads them.
- **The customer picks "wrong address"**: change the address instead ([step 3](03-address.md)) or cancel.

## 3. Rules, timers and money

- **Full or partial.** The shared routine refunds the booking payment in full when the cancel is marked
  unserviceable (every timer and closure is), when the caller forces it, or when the preferred install date is 3 or
  more days past; otherwise less the service charge, with no floor. The customer cancel refunds every leg in full,
  except the deposit on a booking marked unserviceable (older records only). Per-leg table and values:
  [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **No guard.** Neither routine checks the current status: a cancel runs on an installed or already-cancelled
  booking, and each run sends its refunds again. The timers skip a cancelled booking (status below zero); the older
  14-day entry and the request-expiry handler check only the payment status.
- **What the customer is told** (the one home of this contradiction). The checkout promised "No net installed,
  ₹{fee} comes back"; the payment-failed screen promised "refunded within 4-7 days", which no Wiom code does; the
  cancel dialog says the fee will not be refunded; the booking service refunds it. A refused cancel looks done in the app. After a system
  cancel the banner reads "Booking pending", not "Service suspended".
- **What the CSP side is told.** A cancellation (customer or system source). Connection Lifecycle OS ends a
  REQUESTED connection, or parks a PENDING_INSTALL one at PENDING_DEACTIVATION and TAS cancels the install task, even
  mid-install. The CSP app's view of it is `address-to-install`'s.
- **Records.** Customer booking state moves only on the lifecycle paths (day 5, the cap, closures); the customer and
  Wiom-side cancels, the older entry and the request expiry leave it as it was.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Service charge on a partial refund | [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks) (code default) | Engineering | What a Wiom-side cancel keeps |
| Full-refund rule | §3 (code) | Engineering | Who gets the whole fee back |
| Deposit on an unserviceable or partial refund | not refunded (code) | Engineering | Whether the customer loses the deposit |
| Day-5 auto-close; 14-day cap; older 14-day entry | [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks) (code default) | Engineering | When an unfinished booking is ended |
| The cancel warning's wording | app copy | Engineering (app) | What the customer believes about the fee |
| A cancel tool for the Wiom CX team | none in Wiom Hub | Engineering | Who can cancel for a customer who phones |

## 5. Upstream, downstream and interfaces

- **Feeds it:** every step's timers, the customer, and `address-to-install`'s closures.
- **Why it exists:** the booking fee is refundable if internet is not installed.
- **Depends on it:** step 6's refunds; Connection Lifecycle OS and Demand Allocation OS's counts (a
  PENDING_DEACTIVATION connection never finishes, `address-to-install`); the install task's end.
- **Systems touched:** customer app, booking service, legacy payment service, Connection Lifecycle OS, TAS,
  message orchestrator.
- **Other workflows:** `address-to-install` raises closures and owns the install task's cancel; `netbox-recovery`
  gets *deactivation started* for a cancel after acceptance and starts no recovery (the connection never had a Netbox installed), and
  refunds a deposit only at a later exit, not here.

## 6. Design hazards

- ISS-BOOKING-76 · a new booking on an account that booked before inherits the old first-payment time, so its day-5
  close and 14-day cap can fire at once or not at all · must not rely on these timers per booking.
- ISS-BOOKING-18 · several cancel paths each send refunds, with no already-cancelled guard · must not add a cancel
  path without one shared refund record.
- ISS-BOOKING-20 · open routes cancel and refund, or write any status · must not rely on them or expose them further.
- ISS-INSTALL-01 · anyone can send Connection Lifecycle OS a customer cancellation · must not treat it as the
  customer's act.
- ISS-INSTALL-13 · the unserviceable customer cancel keeps the deposit, and deposit refunds are recorded but not
  always sent · must not read the stored deposit refund as money sent.

## 7. Unknowns

- Who sends the mark-cancel and mark-unserviceable messages today. Settles: queue producers outside the snapshot.
- Who answers customers who phone to cancel, since no Wiom Hub tool cancels a booking. Settles: Wiom CX team.
- How many cancels each path produces. Settles: booking data.
