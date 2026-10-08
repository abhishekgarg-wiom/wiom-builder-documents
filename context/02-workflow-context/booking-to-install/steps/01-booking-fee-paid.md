# Step 1 · Booking fee paid

Workflow step 1 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** The customer has a booking (Booking status: NO_STATUS, Booking payment status: BOOKING_AMOUNT_PENDING),
made in `customer-acquisition-booking`. A slot-first customer may already hold a date (Booking status:
SLOT_CONFIRMED_RECHARGE_PENDING). Groups G and H have no booking fee and enter at
[step 2](02-address-and-request.md).

| Exit | Booking status | Booking payment status | Customer booking state | Next |
|---|---|---|---|---|
| Fee landed, no date held | VERIFIED | BOOKING_AMOUNT_VERIFIED | PAID_NOT_CONFIRMED | step 2 |
| Fee landed, held date released | CUSTOMER_SLOT_CONFIRMED | BOOKING_AMOUNT_VERIFIED | PAID_NOT_CONFIRMED | step 2 (the request goes once the address is in) |
| Zero-fee location | VERIFIED | BOOKING_AMOUNT_VERIFIED | none | step 2 |

**Feeds it:** the booking and its group from booking creation; the fee for the location from the polygon service;
the payment result from the payment system.

**Owners of the truth here.** The payment system (code not in the snapshot) owns the money. The booking service owns
the booking, its group and both status fields. The polygon service owns the fee for a location.

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant APP as Customer app
    participant PAY as Payment system
    participant BS as Booking service
    participant MO as Message orchestrator
    participant TAS
    CU->>APP: Customer app: pay the booking fee
    APP->>PAY: create transaction with the payment key, amount, group and the booking queue
    loop every 5 seconds, about three and a half minutes
        APP->>PAY: payment result?
    end
    Note over APP: on success the app marks the booking paid on the phone
    PAY->>BS: booking-payment message
    BS->>BS: Booking status: NO_STATUS → VERIFIED
    BS->>BS: Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED
    Note over BS: group and plan from the message overwrite the booking's; 14-day refund entry armed
    BS->>BS: Customer booking state: (new) → PAID_NOT_CONFIRMED, reminders and day-5 auto-close armed
    alt a date was held for this payment
        BS->>BS: Booking status: SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED
        BS->>TAS: slot confirmed (held and retried until the install task exists)
        BS->>MO: booking confirmed message, address request
    else deposit slot-first group, no date yet
        APP->>CU: install-date page (step 2)
    else other bookings
        BS->>MO: next chat prompt
    end
    MO->>APP: chat messages
```

Actions:
1. The customer pays the booking fee in the customer app ([01-actions.md](../01-actions.md#customer)). The app
   names the payment's purpose, amount and group itself.
2. The payment system tells the booking service. The booking service moves Booking status: NO_STATUS → VERIFIED and
   Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED, arms two 14-day refund clocks, and
   writes Customer booking state: (new) → PAID_NOT_CONFIRMED.
3. The booking service sends the chat's next prompt: the date page, the address request, or the slot release.

Business branches:
- **A held date is released.** For the date-before-payment group, and for a deposit slot-first customer who picked
  a date before paying, the payment moves Booking status: SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED
  and sends the date to TAS → [step 2](02-address-and-request.md) sends the connection request once the address is
  in.
- **Zero-fee location.** Booking creation itself writes BOOKING_AMOUNT_VERIFIED with no payment, no refund clock
  and no Customer booking state → step 2.
- **The payment carries another group.** The booking takes it, unless that group is zero-deposit and a deposit was
  already collected.
- **The fee never lands.** The booking stays here; this workflow never starts.

## 3. Rules, timers and money

**Booking groups.** The group decides who picks the date, when the CSP side hears of the booking, what the customer
pays when, and the first plan. One home: this table.

| Group family | Booking fee | Who picks the date | When the CSP side hears | Install-day payment | First plan at install |
|---|---|---|---|---|---|
| Standard bookings | Yes, by location | The CSP proposes; the customer confirms | When the address is saved (Booking status: G2_TRIGGERED) | Customer security deposit, if the booking carries one | Ungrouped: the customer backend's default for the location. Group E: 2 days priced at the booking fee if none set. Group F: the plan on the booking |
| Group G | None | The CSP proposes before any payment | When the address is saved; the agreed date only after the first plan is paid | — | The plan paid after the date |
| Group H | None | The CSP proposes | When the address is saved | Deposit and first plan together | The plan in that payment |
| Deposit slot-first groups | Yes | The customer, on a page after payment | Once date, payment and address are all in | Customer security deposit, in the customer app | Extra internet days: 14 days free (code default), if none set |
| Zero-deposit slot-first groups | The booking payment, which the code treats as the first plan for the date-before-payment group | The customer: before paying (date-before-payment group) or after | Once date, payment and address are all in | None for the no-install-day-payment groups; an installation payment for the install-day payment groups | The plan on the booking |

- **The fee for a location** comes from the polygon service: a per-region fee if one is set, else the base fee for
  the location's category, else ₹10 (code default).
- **Two 14-day refund clocks start here**: the 14-day cap and the older 14-day refund entry. Both cancel and refund
  in [step 8](08-cancellation-and-refund.md).
- **The day-5 auto-close starts here** and cancels with a full refund unless the address arrives ([step 2](02-address-and-request.md)).
- **Payment conditions** for each transition: [02-lifecycles.md](../02-lifecycles.md#booking).
- **Money.** The booking fee is held by the payment system. A welcome offer chosen at booking is credited on this
  payment.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Booking fee per location | polygon tables; per-region fees win; ₹10 fallback (code default) | Wiom Ops user (base fee, Wiom Hub); per-region fees: engineering (no screen) | The price of entry |
| Booking group per customer | set at booking by the customer app's draw (remote config) and by the payment's extra data | Product and engineering | The whole journey and money model |
| Install-date page for deposit slot-first groups | remote flag, default on | Engineering | Whether the date comes before the address |
| 14-day cap; day-5 auto-close; reminders | 14 days; 5 days; 6 working hours (code default) | Engineering (booking service settings) | When an unfinished booking is cancelled and refunded |
| Retired refund timers per stage | Wiom Hub Booking Refund Config | Wiom Ops user | None today: their handler does nothing |

## 5. Upstream, downstream and interfaces

- **Feeds it:** booking creation in `customer-acquisition-booking`, including the pre-payment serviceability check
  and the ranked CSP list from Genie serviceability's promise.
- **Why it exists:** the fee commits the customer before a CSP is asked.
- **Depends on it:** step 2's address and request; the refund clocks of step 8; the first plan chosen here or later.
- **Systems touched:** customer app, payment system, booking service, polygon service, message orchestrator,
  customer offer service, TAS (held dates).
- **Precedents.** Group G and H bookings reach a CSP with no money paid; the slot-first groups hold the CSP back
  until money lands.

## 6. Design hazards

- ISS-BOOKING-01 · a capture-installation-payment message overwrites the whole booking with a blank record · must
  not reuse that handler or replace the booking row from a payment.
- ISS-BOOKING-02 · a field-officer lead, a booking create or a re-lookup for the same mobile number overwrites a live
  booking · must not treat the mobile number as a safe key for a new booking.
- ISS-BOOKING-03 · a repeat payment message writes VERIFIED over any later status of a standard booking · must not
  read Booking status as moving only forward.
- ISS-BOOKING-04 · the payment's purpose, amount and group come from the app · must not trust them for price, group
  or deposit.
- ISS-BOOKING-23 · Wiom Hub keeps the Handshake code and Wi-Fi password in the browser · must not show the booking
  record to staff screens as it stands.

## 7. Unknowns

- What the payment system checks before it posts a payment (amount, purpose, duplicates). Settles: its code and
  logs.
- How the zero-deposit slot-first groups other than the date-before-payment group split the booking payment between
  fee and first plan. Settles: product owner; payment records.
- Which groups are live, and in what share. Settles: the app's remote config and booking data.
- Whether any booking still runs the zero-deposit group the code marks as parked. Settles: booking data.
