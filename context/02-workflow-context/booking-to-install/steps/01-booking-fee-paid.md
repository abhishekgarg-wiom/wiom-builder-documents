# Step 1 · Booking fee paid

Workflow step 1 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** The customer has a booking (Booking status: NO_STATUS, Booking payment status: BOOKING_AMOUNT_PENDING),
made in `customer-acquisition-booking`, with a booking group the customer app assigned. Every new booking today
gets one of the live groups below and pays before choosing a date. Older bookings keep a legacy group: group G and
group H pay nothing first and enter at [step 2](02-address-and-request.md); an older date-before-payment booking may
hold a date (Booking status: SLOT_CONFIRMED_RECHARGE_PENDING).

| Exit | Booking status | Booking payment status | Customer booking state | Next |
|---|---|---|---|---|
| Deposit group paid | VERIFIED | BOOKING_AMOUNT_VERIFIED | PAID_NOT_CONFIRMED | step 2 (date page) |
| Plan-at-booking or pay-at-install group paid | CUSTOMER_SLOT_CONFIRMED, with no date yet | BOOKING_AMOUNT_VERIFIED | PAID_NOT_CONFIRMED | step 2 (date page) |
| Legacy standard booking paid | VERIFIED | BOOKING_AMOUNT_VERIFIED | PAID_NOT_CONFIRMED | step 2 (address) |
| Legacy held date released | CUSTOMER_SLOT_CONFIRMED | BOOKING_AMOUNT_VERIFIED | PAID_NOT_CONFIRMED | step 2 (address) |
| Zero-fee location | VERIFIED | BOOKING_AMOUNT_VERIFIED | none | step 2 |

**Feeds it:** the booking and its group from booking creation; the fee for the location from the polygon service;
the payment result from the legacy payment service.

**Owners of the truth here.** The legacy payment service (code not in the snapshot) owns the money. The booking service owns
the booking, its group and both status fields. The polygon service owns the fee for a location. The customer app
owns the group draw.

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
    APP->>PAY: create transaction with the payment key, amount, group and the booking queue
    PAY-->>APP: payment result (the app asks every 5 seconds)
    PAY->>BS: booking-payment message
    BS->>BS: Booking status: NO_STATUS → VERIFIED
    BS->>BS: Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED
    Note over BS: group and plan from the message overwrite the booking's; 14-day refund entry armed
    BS->>BS: Customer booking state: (new) → PAID_NOT_CONFIRMED, reminders and day-5 auto-close armed
    alt plan-at-booking and pay-at-install groups
        BS->>BS: Booking status: VERIFIED → CUSTOMER_SLOT_CONFIRMED, though no date exists yet
        BS->>TAS: slot confirmed with no date (TAS drops it)
        APP->>CU: install-date page (step 2)
    else deposit group
        APP->>CU: install-date page (step 2)
    else legacy: a date was held for this payment
        BS->>BS: Booking status: SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED
        BS->>TAS: slot confirmed
        BS->>MO: booking confirmed message, address request
    else legacy standard bookings
        BS->>MO: next chat prompt
    end
    MO->>APP: chat messages
```

Actions:
1. The customer pays the booking fee in the customer app ([01-actions.md](../01-actions.md#customer)). The app
   names the payment's purpose, amount and group itself.
2. The legacy payment service tells the booking service. The booking service moves Booking status: NO_STATUS → VERIFIED and
   Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED, arms two 14-day refund clocks, and
   writes Customer booking state: (new) → PAID_NOT_CONFIRMED.
3. For the plan-at-booking and pay-at-install groups, the same handler moves Booking status: VERIFIED →
   CUSTOMER_SLOT_CONFIRMED at once, whether or not a date exists. For these groups the value does not mean a date is
   agreed.
4. The customer app opens the install-date page → [step 2](02-address-and-request.md).

Business branches:
- **Legacy: a held date is released.** For an older date-before-payment booking, and for group G's first-plan
  payment after the date, the payment moves Booking status: SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED
  and sends the date to TAS → step 2 sends the connection request once the address is in.
- **Legacy standard booking.** Booking status stays VERIFIED; the chat asks for the address → step 2; the CSP
  proposes the date later ([step 4](04-slot.md)).
- **Zero-fee location.** Booking creation itself writes BOOKING_AMOUNT_VERIFIED with no payment, no refund clock
  and no Customer booking state → step 2.
- **The payment carries another group.** The booking takes it, unless that group is zero-deposit and a deposit was
  already collected.
- **The fee never lands.** The booking stays here; this workflow never starts.

## 3. Rules, timers and money

**Booking groups.** The group decides what is paid when, who picks the date, and the first plan. One home: this
table. Group names and their code values are in the terminology file.

| Group | New bookings today? | Paid at booking | Who picks the date | Paid on install day | First plan at install |
|---|---|---|---|---|---|
| Deposit group | Yes | Booking fee | The customer, on a page after paying | Customer security deposit, in the customer app | The offer plan recorded at booking; 14 free extra internet days (code default) if none |
| Plan-at-booking group | Yes | Booking fee with the first plan the customer picks | The customer, after paying | Nothing; TAS treats the install-day payment as made | The plan paid at booking |
| Pay-at-install groups (two families, each split by whether the customer is new or existing) | Yes | Booking fee only | The customer, after paying | The first plan, as an installation payment | The plan paid on install day |
| Legacy standard bookings | No: older bookings and older app builds | Booking fee | The CSP proposes; the customer confirms ([step 4](04-slot.md)) | Customer security deposit, if the booking carries one | Ungrouped: the first activation plan for the location, from the polygon service (extra internet days). One group gets 2 days priced at the booking fee if none set |
| Group G | No | Nothing | The CSP proposes before any payment | The first plan after the date is agreed; then the customer security deposit on install day | The plan paid after the date |
| Group H | No | Nothing | The CSP proposes | Deposit and first plan together | The plan in that payment |
| Older deposit and date-before-payment bookings | No: the customer app folds these groups into the deposit and plan-at-booking groups for new bookings | As their live counterparts; the date-before-payment group picked the date before paying | The customer | As their live counterparts | As their live counterparts |

- **The live groups' shares** come from the customer app's remote-config weights (prod UNKNOWN). The code default
  sends every new booking to the second pay-at-install family; the app's default group is that family's
  new-customer half.
- **The fee for a location** comes from the polygon service: a per-region fee if one is set, else the base fee for
  the location's category, else ₹10 (code default).
- **Two 14-day refund clocks and the day-5 auto-close start here,** at the booking-payment message. Group H never
  sends one (its only payment goes through the deposit handler), so none of the three protects an H booking; group G
  starts them only when its first plan is paid. All three cancel and refund in
  [step 8](08-cancellation-and-refund.md).
- **Payment conditions** for each transition: [02-lifecycles.md](../02-lifecycles.md#booking).
- **Money.** The legacy payment service holds the booking fee. A welcome offer chosen at booking is credited on this
  payment and redeemed at the Handshake ([step 7](07-handshake-and-completion.md)).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Live group weights | customer app remote config; code default: all new bookings to the second pay-at-install family | Engineering (remote config) | Which journey and money model new bookings run |
| Booking fee per location | polygon tables; per-region fees win; ₹10 fallback (code default) | Wiom Ops user (base fee, Wiom Hub); per-region fees: engineering (no screen) | The price of entry |
| Group from the payment's extra data | applied by the booking service | Engineering | A payment can switch a booking's group |
| 14-day cap; day-5 auto-close; reminders | 14 days; 5 days; 6 working hours (code default) | Engineering (booking service settings) | When an unfinished booking is cancelled and refunded |
| Retired refund timers per stage | Wiom Hub Booking Refund Config | Wiom Ops user | None today: their handler does nothing |

## 5. Upstream, downstream and interfaces

- **Feeds it:** booking creation in `customer-acquisition-booking`, including the pre-payment serviceability check,
  the group draw and the ranked CSP list from Genie serviceability's promise.
- **Why it exists:** the fee commits the customer before a CSP is asked.
- **Depends on it:** step 2's date, address and request; the refund clocks of step 8; the first plan paid here or on
  install day.
- **Systems touched:** customer app, legacy payment service, booking service, polygon service, message orchestrator,
  customer offer service, TAS.
- **Precedents.** Legacy groups G and H reached a CSP with no money paid; every live group pays first.

## 6. Design hazards

- ISS-BOOKING-01 · a capture-installation-payment message overwrites the whole booking with a blank record · must
  not reuse that handler or replace the booking row from a payment.
- ISS-BOOKING-02 · a field-officer booking, a booking create or a re-lookup for the same mobile number overwrites a
  live booking · must not treat the mobile number as a safe key for a new booking.
- ISS-BOOKING-03 · a repeat payment message writes over later booking statuses · must not read Booking status as
  moving only forward.
- ISS-BOOKING-04 · the payment's purpose, amount and group come from the app · must not trust them for price, group
  or deposit.
- ISS-BOOKING-58 · the customer app calls a pending payment failed and offers a retry, so a customer can pay twice ·
  must not treat the app's "failed" as no payment.
- ISS-BOOKING-23 · Wiom Hub keeps the Handshake code and Wi-Fi password in the browser · must not show the booking
  record to staff screens as it stands.

## 7. Unknowns

- The live group weights in prod. Settles: the customer app's remote config.
- What the legacy payment service checks before it posts a payment (amount, purpose, duplicates). Settles: its code and
  logs.
- How many older-group bookings are still open. Settles: booking data by group.
