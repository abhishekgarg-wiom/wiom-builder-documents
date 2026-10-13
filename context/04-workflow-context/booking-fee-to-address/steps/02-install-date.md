# Step 2 · Install date

Workflow step 2 of 6 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** The app shows the date page right after the payment success screen, for every live group. Booking status
reads CUSTOMER_SLOT_CONFIRMED (zero-deposit live groups) or VERIFIED (deposit group), if the booking service has
recorded the payment by then; NO_STATUS if it has not.

| Exit | Booking status | What the CSP side holds | Next |
|---|---|---|---|
| Date confirmed, no address yet (the usual order) | CUSTOMER_SLOT_CONFIRMED | Nothing yet; TAS parks the date until a connection and an install task exist | step 3 |
| Date confirmed, address already on file | CUSTOMER_SLOT_CONFIRMED | The connection request goes now | step 4 |
| The customer leaves the page | unchanged | Nothing; the app returns to the page on the next launch | step 2, or the cancel timers of step 5 |

Legacy groups skip this step: the CSP proposes a date after the connection request (`address-to-install`).

**Feeds it:** step 1's payment and group. **Owners of the truth here.** The booking service owns the date and the
date list. TAS, later, keeps its own copy of the date.

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant APP as Customer app
    participant BS as Booking service
    participant MO as Message orchestrator
    participant TAS
    APP->>BS: list the dates
    BS-->>APP: today (before 12:00) or tomorrow, to today + 3, all open
    CU->>APP: Customer app: pick an install date
    APP->>BS: date accept
    alt zero-deposit live groups
        BS->>BS: Booking status: CUSTOMER_SLOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED, date stored
    else deposit group
        BS->>BS: Booking status: VERIFIED → CUSTOMER_SLOT_CONFIRMED
        BS->>MO: date-confirmed message
    else payment not yet recorded (zero-deposit live groups)
        BS->>BS: Booking status: NO_STATUS → CUSTOMER_SLOT_CONFIRMED
    end
    BS->>BS: Booking refund timer: → SLOT_CONFIRMED_BY_CUSTOMER
    BS->>TAS: slot confirmed with the date
    Note over TAS: no connection yet: TAS parks the date and retries
    alt no address yet
        BS->>MO: address request
    else address already on file
        BS->>BS: request trigger sends the connection request (step 4)
    end
    MO->>APP: chat messages
    APP->>CU: the chat
```

Actions:
1. The app loads the date list from the booking service. Nothing is pre-selected.
2. The customer taps a date and confirms ([01-actions.md](../01-actions.md#customer)). The booking service stores a
   10:00 to 19:00 slot on that date and the preferred install date, writes CUSTOMER_SLOT_CONFIRMED (see
   [02-lifecycles.md](../02-lifecycles.md#booking)) and sends the date to TAS.
3. With no address on file, the booking service asks for it in chat → [step 3](03-address.md). With an address on
   file, the request trigger sends the connection request → [step 4](04-connection-request.md).

Business branches:
- **The accept fails.** The page shows "Something went wrong, please try again" and stays; nothing is stored.
- **The customer leaves.** The booking stays without a date; the app reopens the date page on the next launch. The
  date reminder ladder sends nothing. If no connection request goes before the day-5 auto-close fires (counted from the account's first-payment
  time, [step 1](01-booking-fee-paid.md)), it cancels →
  [step 5](05-cancellation.md).
- **Payment not yet recorded.** The app shows this page as soon as its own check says paid. A deposit-group date
  picked before the server records the payment is held at SLOT_CONFIRMED_RECHARGE_PENDING and not sent to TAS until
  the payment lands ([step 1](01-booking-fee-paid.md)); a zero-deposit live group's date goes through as above.
- **Older deposit bookings and older builds.** A native page with the same list.
- **A later re-pick** (offered in chat after a missed date) runs the same accept; what TAS keeps then is
  `address-to-install`'s (ISS-INSTALL-04).

## 3. Rules, timers and money

- **Dates offered.** The booking service builds the list from the calendar alone: from today (before 12:00 India
  time) or tomorrow, to today + 3 (picker planning days 2 plus buffer days 1, code default, environment variables).
  It marks every date open, so the "full" style never shows. No CSP's capacity is consulted.
- **What the date pick does not check.** It does not check that the booking payment was recorded. For the
  zero-deposit live groups it writes CUSTOMER_SLOT_CONFIRMED whatever the status, and the request trigger reads that
  value as "paid".
- **What reaches TAS.** The slot-confirmed message carries the date. TAS drops one with no date (the one the payment
  sends for the zero-deposit live groups) and parks one that arrives before any connection exists, retrying every 5
  minutes for 288 tries (about 24 hours, code default) and then giving up. A date that waits longer still reaches
  the task, because TAS reads the booking's date when it creates the install task.
- **Messages.** The deposit group gets a date-confirmed chat message once per booking; the zero-deposit live groups
  get none. The address request follows when no address has a street.
- **Timers.** The date pick cancels any legacy proposed-date breach timer and arms the confirmed-date breach check at
  the end of working hours on the date (it fires in `address-to-install`).
- **Money.** None moves.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Install dates offered | the window in §3 (code default, environment variables) | Engineering | How soon and how far ahead a customer can book |
| Capacity on the date page | none: every date open | Engineering | Whether a customer can pick a day no CSP can serve |
| Payment check on the date pick | none | Engineering | Whether an unpaid booking can be dated and reach a CSP |
| Order of date and address | date first in the app for live groups | Engineering (app) | Whether the request goes at the address save or at the date pick |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 1's payment success screen.
- **Why it exists:** the customer, not the CSP, picks the date for every live group; the CSP-proposes path survives
  only for legacy bookings.
- **Depends on it:** the install task's first state and its install deadline, set from this date when TAS creates
  the task (`address-to-install`); the slot-day check-ins.
- **Systems touched:** customer app, booking service, message orchestrator, TAS.
- **Other workflows:** `install-slot-scheduling` (the inventory slug for the date), owned after the request by
  `address-to-install`.

## 6. Design hazards

- ISS-BOOKING-69 · the date pick writes CUSTOMER_SLOT_CONFIRMED without checking payment, and the request trigger
  reads it as paid · must not use Booking status as the payment check.
- ISS-INSTALL-04 · the date accept writes over any status, a cancelled one included · must not treat a date accept as
  proof the booking is live.

## 7. Unknowns

- The prod values of the picker planning and buffer days. Settles: the booking service's environment.
- How often customers leave the date page and come back. Settles: app analytics.
- How long TAS keeps retrying a parked date in prod (code default: every 5 minutes, 288 tries, about 24 hours). Settles:
  TAS environment.
