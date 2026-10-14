# Step 1 · Booking fee paid

Workflow step 1 of 6 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** The customer has a booking (Booking status: NO_STATUS, Booking payment status: BOOKING_AMOUNT_PENDING),
made in `customer-acquisition-booking` with the group the customer app settled, and is on the checkout. Every new
booking today runs one of the live groups below (I3, J3, J4N, J4R, J5N, J5R) and pays before it picks a date.

| Exit | Booking status | Booking payment status | Customer booking state | Next |
|---|---|---|---|---|
| Live J group paid | CUSTOMER_SLOT_CONFIRMED, with no date yet | BOOKING_AMOUNT_VERIFIED | PAID_NOT_CONFIRMED | step 2 |
| I3 paid | VERIFIED | BOOKING_AMOUNT_VERIFIED | PAID_NOT_CONFIRMED | step 2 |
| Group C to H paid | VERIFIED, or CUSTOMER_SLOT_CONFIRMED when a held date is released | BOOKING_AMOUNT_VERIFIED | PAID_NOT_CONFIRMED | step 3 |
| Zero-fee location | NO_STATUS | BOOKING_AMOUNT_VERIFIED (no payment) | none | step 2 or 3 |

**Feeds it:** the booking and its group from booking creation; the fee for the location from the polygon service;
the payment result from the legacy payment service.

**Owners of the truth here.** The legacy payment service (code not in the snapshot) owns the money and posts the
result. The booking service owns the booking, its group and both status fields. The polygon service owns the fee.
The customer app settles the group and tells the legacy payment service what the payment is for.

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant APP as Customer app
    participant PAY as Legacy payment service
    participant BS as Booking service
    participant MO as Message orchestrator
    participant TAS
    CU->>APP: Customer app: pay the booking fee
    APP->>PAY: transaction: amount, purpose "booking payment", group, reply queue
    APP->>PAY: status check every 5 seconds
    PAY-->>APP: charged, pending or failed
    Note over APP: success screen, then the date page; the phone marks the booking paid
    PAY->>BS: booking-payment message
    BS->>BS: Booking status: NO_STATUS → VERIFIED
    BS->>BS: Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED
    Note over BS: group and plan from the message overwrite the booking's; older 14-day refund entry armed
    alt live J groups
        BS->>BS: Booking status: VERIFIED → CUSTOMER_SLOT_CONFIRMED
        BS->>TAS: slot confirmed, no date yet (dropped)
        BS->>MO: payment-confirmed message (group template may not exist)
        BS->>BS: request trigger (fires only if an address already exists)
    else I3
        Note over BS: no message; status stays VERIFIED until the date pick
    else a date was held for this payment (I3, G or J2)
        BS->>BS: Booking status: SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED
        BS->>TAS: slot confirmed with the date
        BS->>MO: address request
    end
    BS->>BS: Customer booking state: (new) → PAID_NOT_CONFIRMED
    Note over BS: reminders, day-5 auto-close and 14-day cap armed from the first payment
    MO->>APP: chat messages
```

Actions:
1. The customer pays on the checkout ([01-actions.md](../01-actions.md#customer)). The app names the payment's
   purpose, amount, group and reply queue itself.
2. The legacy payment service posts the booking-payment message. The booking service moves Booking status:
   NO_STATUS → VERIFIED and Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED, and arms the
   older 14-day refund entry.
3. For the live J groups the same handler moves Booking status: VERIFIED → CUSTOMER_SLOT_CONFIRMED at
   once, asks for a payment-confirmed chat message and runs the request trigger. The message resolves to a group
   template the code says may not exist yet, in which case the customer gets nothing (UNKNOWN which).
4. Last, it writes Customer booking state: (new) → PAID_NOT_CONFIRMED and arms the reminders, the day-5
   auto-close and the 14-day cap. The app has meanwhile opened the date page → [step 2](02-install-date.md).

Business branches:
- **Payment recorded after the date or the address.** The app opens the date page as soon as its own check says paid,
  so the server can record the payment after the date pick and even after the address. Live J groups: the
  request already went at the address save (as if paid, step 4); the late payment re-sends the date to TAS. I3: the
  date was held at SLOT_CONFIRMED_RECHARGE_PENDING; the late payment releases it and, with the address in,
  sends the request. In both, and for any booking whose address came first, action 4 then writes PAID_NOT_CONFIRMED
  over AWAITING_CSP_ACTION and arms the day-5 auto-close, which cancels the booking five days later even if a CSP is
  working it → [step 5](05-cancellation.md).
- **A new booking on an account that booked before.** Customer booking state is one record per account and keeps
  the first booking's first-payment time, so the new booking's day-5 auto-close and 14-day cap count from the old
  payment (ISS-BOOKING-76) → step 5.
- **Groups C to H.** No date page; the chat asks for the address → [step 3](03-address.md); the CSP proposes the
  date later (`address-to-install`).
- **Zero-fee location.** Booking creation marks the booking paid with a made-up transaction, on the app's word that
  the area charges nothing: no payment, no refund entry, no Customer booking state → step 2.
- **The payment carries another group.** The booking takes it, unless a deposit was already collected and the new
  group is a J group (no deposit).
- **The payment never settles, or settles late.** The app shows "failed" after 30 seconds, or after a 5-minute
  pending countdown, and offers a retry; a late success still lands as above.

## 3. Rules, timers and money

**Booking groups.** The group decides what is paid when, who picks the date and the first plan. One home: this
table. What each group code does is in the terminology file.

| Group | New bookings today? | Paid at booking | Who picks the date | Paid on install day | First plan |
|---|---|---|---|---|---|
| I3 | Yes | Booking fee | The customer, right after paying | Customer security deposit | Free: the Acquisition Offer, given as extra internet days |
| J3 | Yes | Its first plan: the payment is the price of the plan the customer picks, with the booking fee at 0; the booking service stores that amount as the fee, and the first plan is later activated on the same transaction (owner ruling 2026-10-10: the code governs) | The customer, right after paying | Nothing; TAS treats the install-day payment as made | The plan picked at booking |
| J4N, J4R, J5N, J5R (J4R and J5R for existing customers) | Yes; J5N is the compiled default | Booking fee | The customer, right after paying | The first plan, picked on the day | The plan paid on install day |
| J2 (July to August 2026 bookings only; folded into J3, no longer assigned) | No | Its first plan (the booking payment is the first recharge, as for group G) | The customer, before paying; the date is held until the payment lands | Nothing | The plan paid at booking |
| Groups C to H (and no group) | Older bookings and app builds only | Booking fee; G and H nothing | The CSP proposes | Customer security deposit; G also pays its first plan once the date is agreed, H pays the deposit and first plan together | By group |

- **Which group a new booking gets.** The customer app settles it at the serviceability page (the stage-G1
  serviceability check) from four sources in order: a link's forced group, the polygon service's answer, the
  remote-config weights, then the compiled default (J5N). The remote-config default is empty, so with no weights every
  new booking runs the default. Retired groups are folded onto their live counterpart (J2 onto J3; I and I1 onto I3).
- **The fee for a location** comes from the polygon service: an enforced region row, a region-and-group row, a
  default-region row, the base category fee, else ₹10 (code default).
- **Timers armed here:** the older 14-day refund entry at every booking payment; the reminders, the day-5 auto-close
  and the 14-day cap from the first payment time stored on the customer account's record (the account's first-ever
  booking payment, not this booking's), only when the booking has a customer account. Values: [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Money.** The legacy payment service holds the booking payment. An Acquisition Offer chosen at booking (an
  entitlement extension given as extra internet days) is credited on this payment and redeemed when the first plan
  is activated (customer offer service). For a booking with no group, nothing in the code read commits extra days at
  booking: only the messages after install quote the activated first plan's days, in the value the code names free
  plan days; their wording is outside the code read (`address-to-install`).
  The first plan's refund is `recharge-to-isp-renewal`'s.
- **What the customer is told.** The checkout promises the fee back if no net is installed; the success screen says
  "Recharge successful!" to every J group, J4N, J4R, J5N and J5R included, though they paid only the booking fee.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Group weights | customer app remote config, default empty; compiled default J5N | Engineering (remote config) | Which money model and journey new bookings run |
| Booking fee per location | polygon tables; ₹10 fallback (code default) | Wiom CX team (categories and groups); region rows: engineering (no screen) | The price of entry |
| Payment purpose, amount and group | set by the customer app | Engineering | What the booking service records the payment as |
| Day-5 auto-close; 14-day cap; reminders | values in [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks) (code default) | Engineering | When an unfinished booking is cancelled and refunded |
| Retired refund timers | Wiom Hub's Booking Refund Config | Wiom CX team | None today |

## 5. Upstream, downstream and interfaces

- **Feeds it:** booking creation in `customer-acquisition-booking` (the stage-G1 serviceability check, the group settle, the
  ranked CSP list from Genie serviceability).
- **Why it exists:** the payment commits the customer before a CSP is asked.
- **Depends on it:** every later step; the cancel timers of step 5; the refunds of step 6.
- **Systems touched:** customer app, legacy payment service, booking service, polygon service, message orchestrator,
  customer offer service, TAS.
- **Precedents.** Groups G and H reached a CSP with nothing paid; every live group pays first.

## 6. Design hazards

- ISS-BOOKING-76 · the cancel timers count from the account's first-ever payment, not this booking's · must not add a
  re-booking path or rely on the day-5 and 14-day timers as a per-booking backstop.
- ISS-BOOKING-02 · a booking create or lookup for the same mobile number overwrites a live booking · must not treat
  the mobile number as a safe key for a new booking.
- ISS-BOOKING-03 · a repeat payment message writes VERIFIED or CUSTOMER_SLOT_CONFIRMED over later statuses · must not
  read Booking status as moving only forward.
- ISS-BOOKING-04 · the payment's purpose, amount and group, and the zero-fee flag, come from the app · must not trust
  them for price, group or paid status.
- ISS-BOOKING-58 · the app calls a pending payment failed and offers a retry · must not treat the app's "failed" as no
  payment.
- ISS-BOOKING-69 · the app moves on before the server records the payment, and the date page marks the booking paid ·
  must not read CUSTOMER_SLOT_CONFIRMED as paid.
- ISS-INSTALL-15 · a capture-installation-payment message blanks the whole booking · must not route a payment through
  that handler.

## 7. Unknowns

- What the legacy payment service checks before it posts a payment (amount, purpose, duplicates), and whether it
  refunds a payment the app called failed. Settles: its code and records.
- Whether anything outside the code (a push campaign on the payment event) tells an I3 customer the payment
  landed. Settles: the push tool's campaigns.
