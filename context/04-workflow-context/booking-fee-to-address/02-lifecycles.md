# Booking fee to address · Lifecycles

**Status:** DRAFT · **As of:** 2026-10-09 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The back-end view: each record this workflow moves, each stored status field on it, its states exactly as the code
stores them, and the transitions this workflow makes or reacts to. Actions are in [01-actions.md](01-actions.md);
steps join the two in time. Step numbers refer to the files in `steps/`. Booking groups (what is paid when, who
picks the date) are in [step 01](steps/01-booking-fee-paid.md).

The booking's later moves (date proposals, Technician, arrival, install-day payment, Handshake, failures) are made
in `address-to-install`, which lists the same lifecycles with its own transitions. This file lists every value of
each field and marks the ones only that workflow reaches.

## Booking

One booking record per customer mobile number, owned by the booking service. Most writes read the whole record and
write it all back; a cancel deletes and re-inserts it. The CSP platform knows the booking only through the
connection request and, later, the install task.

### Booking status · booking service

The main lifecycle. A whole number with a named constant per value. It drives Wiom Hub's labels and the
booking service's own routing. For a new booking the path in this workflow is short: the booking payment moves it
from NO_STATUS to VERIFIED, and on to CUSTOMER_SLOT_CONFIRMED either in the same handler (the zero-deposit live
groups) or at the date pick (the deposit group). The address and the connection request leave it at
CUSTOMER_SLOT_CONFIRMED; `address-to-install` moves it on. For the zero-deposit live groups CUSTOMER_SLOT_CONFIRMED
does not mean a date exists, and for every live group it does not mean the booking was paid (ISS-BOOKING-69).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| INSTALL_COMPLETED_BY_SYSTEM | Stored as −100. Nothing writes it; Wiom Hub counts it as installed | Yes | none |
| BOOKING_CANCELLED | Stored as −10. Cancelled by the customer, or by a Wiom-side cancel that is not marked unserviceable | Yes | 5 |
| BOOKING_AUTO_CANCELLED | Stored as −9. Nothing writes it; the customer app reads it as "service suspended" | Yes | none |
| UNSERVICEABLE_V2 | Stored as −6. Every system cancel writes it, whatever the cause; so does a customer cancel on a booking marked unserviceable, a flag nothing in the code read sets | Yes | 5 |
| UNSERVICEABLE | Stored as −5. Nothing writes it | Yes | none |
| REJECTED_BY_INSTALLATION_AGENT | Stored as −4. Nothing writes it | Yes | none |
| NUMBER_CHANGED | Stored as −3. Nothing writes it | Yes | none |
| HIDDEN | Stored as −2. Nothing writes it | Yes | none |
| LCO_REJECTED | Stored as −1. Nothing writes it | Yes | none |
| NO_STATUS | Stored as 0. Created, booking payment not recorded | No | 1, 2 |
| UNVERIFIED | Stored as 1. Nothing writes it | No | none |
| VERIFIED | Stored as 2. Booking payment recorded; for the deposit group and legacy groups, no date yet | No | 1, 2, 3 |
| ADDRESS_PENDING | Stored as 10. Legacy: the Wi-Fi name was saved before the address | No | 3 |
| G2_TRIGGERED | Stored as 15. Legacy: address saved and the connection request sent; also written by address routes that send nothing | No | 3, 4 |
| ZERO_PARTNER_INTEREST | Stored as 16 | No | reached in other workflows |
| NO_ACTIVE_INTEREST | Stored as 17. Never produced | No | none |
| ALL_DECLINE_CYCLE_1 | Stored as 18. Nothing writes it | No | none |
| ALL_DECLINE_CYCLE_2 | Stored as 19. Nothing writes it | No | none |
| CX_CONFIRMED_BUT_SLOT_BREACHED | Stored as 22. The confirmed date ended with no Technician named; also reached by a booking whose request was refused. The request trigger reads it as "paid" | No | 4 |
| SLOT_PROPOSED_DATE_BREACHED | Stored as 23 | No | reached in other workflows |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED | Stored as 25 | No | reached in other workflows |
| CUSTOMER_SLOT_AUTO_CONFIRMED | Stored as 26. Nothing writes it | No | none |
| CUSTOMER_SLOT_CONFIRMED | Stored as 27. Zero-deposit live groups: booking payment recorded, date maybe not yet picked. Deposit group: paid and date picked. The request trigger reads it as "paid" | No | 1, 2, 3, 4 |
| SLOT_CONFIRMED_RECHARGE_PENDING | Stored as 28. A date was picked before the booking payment was recorded and is held back from the CSP side until a payment lands: the deposit group (a live path when the app moves on before the server records the payment) and older paths | No | 1, 2 |
| ROHIT_ASSIGNED_BUT_SLOT_BREACHED | Stored as 29 | No | reached in other workflows |
| INSTALLATION_ROHIT_ASSIGNED | Stored as 30. A Technician is named (the code word names the Technician) | No | reached in other workflows |
| INSTALLATION_ROHIT_ARRIVED | Stored as 40 | No | reached in other workflows |
| DEVICE_ALLOTED | Stored as 41 | No | reached in other workflows |
| NETBOX_CONFIGURED | Stored as 50. First plan active. The cancel timers stop at this value | No | reached in other workflows |
| PARTNER_RATED | Stored as 60. The customer rated the visit | No | reached in other workflows |

```mermaid
stateDiagram-v2
  NO_STATUS --> VERIFIED : booking payment
  VERIFIED --> CUSTOMER_SLOT_CONFIRMED : same payment, zero-deposit live groups
  VERIFIED --> CUSTOMER_SLOT_CONFIRMED : deposit group picks the date
  NO_STATUS --> CUSTOMER_SLOT_CONFIRMED : date picked, payment not recorded
  NO_STATUS --> SLOT_CONFIRMED_RECHARGE_PENDING : deposit group, payment not yet recorded
  SLOT_CONFIRMED_RECHARGE_PENDING --> CUSTOMER_SLOT_CONFIRMED : booking payment
  VERIFIED --> ADDRESS_PENDING : legacy, Wi-Fi name first
  BOOKING_CANCELLED --> ADDRESS_PENDING : Wi-Fi name on a cancelled booking
  VERIFIED --> G2_TRIGGERED : legacy address save
  ADDRESS_PENDING --> G2_TRIGGERED : legacy address save
  CUSTOMER_SLOT_CONFIRMED --> G2_TRIGGERED : location-change address route
  CUSTOMER_SLOT_CONFIRMED --> BOOKING_CANCELLED : customer cancel
  CUSTOMER_SLOT_CONFIRMED --> UNSERVICEABLE_V2 : system cancel
  VERIFIED --> UNSERVICEABLE_V2 : day-5 auto-close
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| NO_STATUS → VERIFIED | The booking-payment message from the legacy payment service, after Customer app: pay the booking fee | booking service | Skipped for a slot-first booking already at CUSTOMER_SLOT_AUTO_CONFIRMED or later and for a deposit-group booking held at SLOT_CONFIRMED_RECHARGE_PENDING. Otherwise no guard, so a repeat message writes VERIFIED over a later or cancelled status (ISS-BOOKING-03) | Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED; Customer booking state: (new) → PAID_NOT_CONFIRMED; Booking refund timer: (new) → BOOKING_FEE_PAID; the older 14-day refund entry; the group and plan from the payment's extra data overwrite the booking's; a welcome offer credited (customer offer service) | 1 |
| VERIFIED → CUSTOMER_SLOT_CONFIRMED | The same booking-payment handler, at once | booking service | The zero-deposit live groups, group G and the July 2026 journey. No status check and no date needed | The slot-confirmed message to TAS (TAS drops one with no date); a payment-confirmed chat message whose group template may not exist; the request trigger, which sends the connection request only if an address already exists | 1 |
| VERIFIED → CUSTOMER_SLOT_CONFIRMED | Customer app: pick an install date | booking service | The deposit group, booking payment recorded | The slot-confirmed message to TAS with the date; the deposit group's date-confirmed chat message; the address request if no address; the request trigger | 2 |
| CUSTOMER_SLOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED | Customer app: pick an install date | booking service | The zero-deposit live groups, already at this value from the payment; also a later re-pick from any status (`address-to-install` owns re-picks, ISS-INSTALL-04) | The date stored; the slot-confirmed message to TAS with the date; the address request if no address; the request trigger | 2 |
| NO_STATUS → CUSTOMER_SLOT_CONFIRMED | Customer app: pick an install date, on a zero-deposit live booking whose payment is not recorded | booking service | No payment check (ISS-BOOKING-69) | As the row above; the request trigger then treats the booking as paid | 2 |
| NO_STATUS → SLOT_CONFIRMED_RECHARGE_PENDING | Customer app: pick an install date before the booking payment is recorded | booking service | The deposit group with no deposit collected and Booking payment status below BOOKING_AMOUNT_VERIFIED: reached on the live path whenever the app opens the date page before the server records the payment; also group G and the July 2026 journey | The date stored, not sent to the CSP side | 2 |
| SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED | The booking-payment message | booking service | A held date exists | The slot-confirmed message to TAS with the date; the address request if no address; the request trigger, which sends the request if the address is already in; then Customer booking state is written PAID_NOT_CONFIRMED over AWAITING_CSP_ACTION | 1 |
| BOOKING_CANCELLED, UNSERVICEABLE_V2, NO_STATUS, UNVERIFIED, VERIFIED → ADDRESS_PENDING | Naming the Wi-Fi before the address (legacy groups; the naming action belongs to `address-to-install`) | booking service | Any status below G2_TRIGGERED, so every cancelled value is revived to a live-looking status (ISS-BOOKING-03) | — | 3 |
| NO_STATUS, VERIFIED, ADDRESS_PENDING → G2_TRIGGERED | Chat: save the address (legacy groups), or the older location-allocation call | booking service | Status below G2_TRIGGERED; booking payment recorded, or group G or H; a street and a location | Connection: (new) → REQUESTED (sent once); Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION; the "booking confirmed" message; the legacy two-day partner-interest timers | 3, 4 |
| VERIFIED, ADDRESS_PENDING, CUSTOMER_SLOT_CONFIRMED, CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ARRIVED, UNSERVICEABLE_V2 → G2_TRIGGERED | Customer app: change the address with its location (the location-change route) | booking service | Booking payment status reads BOOKING_AMOUNT_VERIFIED, or group G or H, and the address has a street; no status check (ISS-BOOKING-03) | The "booking confirmed" message; no connection request; for a live group the request trigger stays blocked until a later date pick writes CUSTOMER_SLOT_CONFIRMED | 3 |
| NO_STATUS, VERIFIED, ADDRESS_PENDING, G2_TRIGGERED, SLOT_CONFIRMED_RECHARGE_PENDING, CUSTOMER_SLOT_CONFIRMED, CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ARRIVED, DEVICE_ALLOTED, NETBOX_CONFIGURED, PARTNER_RATED → BOOKING_CANCELLED | Customer app: cancel the booking; or a Wiom-side cancel (the open cancel route, or a mark-cancel message) | booking service | No guard on the current status, so it also runs on an installed or already-cancelled booking (ISS-BOOKING-18) | The customer cancel also writes Booking payment status: → COMPLETED_REFUND at once; refund requests; the cancellation to Connection Lifecycle OS (customer source for the customer, system source for the rest); clears address, date, Wi-Fi name and password, group, install marker and event times; stores the cancel reason (the customer's reason text, or the sender's) and the cancel time; publishes a cancel analytics event (who started it, reason, refund amount) | 5 |
| NO_STATUS, VERIFIED, ADDRESS_PENDING, G2_TRIGGERED, SLOT_CONFIRMED_RECHARGE_PENDING, CUSTOMER_SLOT_CONFIRMED, CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ARRIVED, DEVICE_ALLOTED → UNSERVICEABLE_V2 | Customer app: cancel the booking on a booking marked unserviceable (older records only); the day-5 auto-close; the 14-day cap; the older 14-day refund entry; a closure from Connection Lifecycle OS or a final task-cancelled message from TAS (raised in `address-to-install`); the request-expiry deactivation; a mark-unserviceable message | booking service | The cap, the day-5 auto-close and the closures skip a cancelled booking (status below zero); the older 14-day entry and the request-expiry handler check only a negative payment status, so they can run again on a system-cancelled booking and a booking at NETBOX_CONFIGURED or later; the customer cancel and the message paths have no guard | Refund requests; the cancellation to Connection Lifecycle OS; clears the same fields and stores the cancel reason (one code per system path: day-5 auto-close, cap, closure, older 14-day entry, request expiry, or the message sender's text) and the cancel time; the lifecycle paths also move Customer booking state to CANCELLED_REFUND_INITIATED | 5 |
| CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED | The confirmed-date breach timer, armed at the date pick for the end of working hours on the date | booking service | No Technician named, no refund started, not held at SLOT_CONFIRMED_RECHARGE_PENDING; nothing checks that a connection exists, so a booking whose request was refused reaches it too | Customer booking state → BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN; a delay message with the cancel popup hidden. A later date pick moves it back to CUSTOMER_SLOT_CONFIRMED; the latched request trigger then sends nothing. `address-to-install` owns this move for requested bookings | 4 |

`address-to-install` moves Booking status from CUSTOMER_SLOT_CONFIRMED and G2_TRIGGERED onwards. Any value can also
be written by the open status route (ISS-BOOKING-20).

### Booking payment status · booking service

A second status field on the booking: what money has landed or gone back. A whole number with named values. It is
the only refund record the booking service keeps.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| COMPLETED_REFUND | Stored as −2. A refund-completed message matched the booking, or a customer cancel wrote it before any refund | No | 6 |
| INITIATED_REFUND | Stored as −1. The legacy payment service reported a refund started for the booking-fee transaction | No | 6 |
| BOOKING_AMOUNT_PENDING | Stored as 0. Nothing paid | No | 1 |
| BOOKING_AMOUNT_REQUESTED | Stored as 2. Nothing writes it | No | none |
| BOOKING_AMOUNT_VERIFIED | Stored as 6. The booking payment landed, or booking creation marked a zero-fee location paid | No | 1 |
| INSTALLATION_PAYMENT_REQUESTED | Stored as 7. Nothing writes it | No | none |
| INSTALLATION_PAYMENT_RECEIVED | Stored as 8. The install-day payment landed | No | reached in other workflows |
| INSTALLATION_PAYMENT_VERIFIED | Stored as 9. Account created after that payment | No | reached in other workflows |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED | The booking-payment message; or booking creation when the app says the location charges no fee | booking service | The zero-fee path takes the app's flag (or, when the flag is missing and the fee is 0, the polygon service's answer), stores a made-up transaction and arms no refund entry and no Customer booking state (ISS-BOOKING-04) | See Booking status: NO_STATUS → VERIFIED | 1 |
| BOOKING_AMOUNT_VERIFIED → BOOKING_AMOUNT_PENDING | A repeat booking create, or a lookup that recreates the booking | booking service | No guard (ISS-BOOKING-02) | Booking status: → NO_STATUS | 1 |
| BOOKING_AMOUNT_VERIFIED, INSTALLATION_PAYMENT_RECEIVED, INSTALLATION_PAYMENT_VERIFIED → COMPLETED_REFUND | Customer app: cancel the booking | booking service | Written with the cancel, before any refund | — | 5 |
| BOOKING_AMOUNT_VERIFIED, INSTALLATION_PAYMENT_RECEIVED, INSTALLATION_PAYMENT_VERIFIED, COMPLETED_REFUND → INITIATED_REFUND | The legacy payment service's refund-started message for the booking-fee leg | booking service | Only the booking-fee leg's answer lands: the deposit and installation-payment legs ask for their answer under a key the booking service does not know, so it is dropped (ISS-INSTALL-13), though the transaction filter would accept the deposit transaction. No check on the current value, so a customer cancel's early COMPLETED_REFUND goes back to INITIATED_REFUND | The chat's refund-status answer changes | 6 |
| BOOKING_AMOUNT_VERIFIED, INSTALLATION_PAYMENT_RECEIVED, INSTALLATION_PAYMENT_VERIFIED, INITIATED_REFUND, COMPLETED_REFUND → COMPLETED_REFUND | The legacy payment service's refund-completed message | booking service | Transaction match as above; each matching message runs again, a deposit leg's result included | Refund date and amount stored (the amount overwritten by each message); a "refund completed" chat message and a notification | 6 |
| INITIATED_REFUND, COMPLETED_REFUND → BOOKING_AMOUNT_VERIFIED | A later booking-payment message | booking service | No guard (ISS-BOOKING-03) | — | 1 |

**Stays in step by:** nothing; it sits on the booking beside Booking status and different handlers write the two.
A system cancel leaves it as it was, so a cancelled booking reads BOOKING_AMOUNT_VERIFIED until the legacy payment
service answers. `address-to-install` moves it from BOOKING_AMOUNT_VERIFIED to the installation values.

### Customer booking state · booking service

A second record, one per customer account, not per booking: what the customer is told, and the clock for the
timers that cancel. Nothing deletes or resets it, so a customer's next booking on the same account starts from
the record the last one left, its first-payment time included (ISS-BOOKING-76). The booking service's timer
messages and closures read it; the customer app does not.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PAID_NOT_CONFIRMED | Booking payment recorded; the day-5 auto-close is armed. Usually the request has not gone yet, but a payment recorded after the request writes it too | No | 1, 3, 5 |
| AWAITING_CSP_ACTION | The connection request was sent ("booking confirmed") | No | 4 |
| SLOT_OFFERED_AWAITING_CONFIRMATION | Nothing writes it | No | none |
| SLOT_CONFIRMED_AWAITING_TECHNICIAN | Written only on a path no caller reaches | No | none |
| TECHNICIAN_ASSIGNED | Nothing writes it | No | none |
| TECHNICIAN_ARRIVED | Nothing writes it | No | none |
| WORK_UNDER_WAY | Nothing writes it, so the 14-day cap's "install under way" deferral never applies | No | none |
| NO_CSP_ACTION_YET_DELAYED | Two days after the request, no CSP action ever recorded | No | reached in other workflows |
| NO_CSP_WORKING_NOW_DELAYED | Two days after the request, a CSP acted once and none is acting now | No | reached in other workflows |
| BREACHED_SLOT_OFFERED_NOT_CONFIRMED | A proposed date passed unconfirmed | No | reached in other workflows |
| BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN | A confirmed date passed with no Technician; also a booking whose request was refused | No | 4 |
| BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED | A named Technician did not arrive on the day | No | reached in other workflows |
| CANCELLED_REFUND_INITIATED | Cancelled by a timer or a closure; refund asked for. Final for that booking; the account's next booking payment or request writes over it | Yes | 5 |
| CANCELLED_REFUNDED | Nothing writes it; refund results never update this record | Yes | none |
| INSTALLED | Handshake verified. Final for that booking, as above | Yes | reached in other workflows |

```mermaid
stateDiagram-v2
  [*] --> PAID_NOT_CONFIRMED : first booking payment on the account
  [*] --> AWAITING_CSP_ACTION : request sent, no payment recorded
  PAID_NOT_CONFIRMED --> AWAITING_CSP_ACTION : connection request sent
  AWAITING_CSP_ACTION --> PAID_NOT_CONFIRMED : booking payment recorded after the request
  CANCELLED_REFUND_INITIATED --> PAID_NOT_CONFIRMED : the account's next booking payment
  PAID_NOT_CONFIRMED --> CANCELLED_REFUND_INITIATED : day-5 auto-close
  AWAITING_CSP_ACTION --> CANCELLED_REFUND_INITIATED : 14-day cap or closure
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PAID_NOT_CONFIRMED | The booking-payment message, on an account with no record | booking service | The timers are armed only when the booking has a customer account | The first-payment time stored; reminders every 6 working hours, the day-5 auto-close and the 14-day cap armed from it | 1 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED, BREACHED_SLOT_OFFERED_NOT_CONFIRMED, BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN, BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED, CANCELLED_REFUND_INITIATED, INSTALLED → PAID_NOT_CONFIRMED | The booking-payment message | booking service | No check on the current value. Two cases: the payment is recorded after the connection request went (the address came first, the app moved on before the server recorded the payment, or a deposit-group date held for the payment); or the account's earlier booking ended and this is a new booking. The first-payment time is kept if one is stored, so a new booking's timers count from the old payment (ISS-BOOKING-76) | Re-arms the reminders, the day-5 auto-close and the 14-day cap. Nothing moves the record back to AWAITING_CSP_ACTION (CSP acceptance, Technician naming and arrival set only flags), so the day-5 auto-close later cancels a booking a CSP may be working | 1 |
| PAID_NOT_CONFIRMED, CANCELLED_REFUND_INITIATED, INSTALLED → AWAITING_CSP_ACTION | The request trigger sends the connection request (address save, date pick or payment, whichever completes the set); or the legacy address save | booking service | Written when the request is sent, whatever Connection Lifecycle OS answers; no check on the current value | Cancels the reminders; arms the two-day zero-action window, the slot-day check-ins and, if a first-payment time is stored, the 14-day cap | 4 |
| (new) → AWAITING_CSP_ACTION | The request trigger, on an account with no record | booking service | A booking that never ran the booking-payment handler: a zero-fee location, group H, or a booking whose payment is not yet recorded (ISS-BOOKING-69). No first-payment time, so no 14-day cap until a payment is recorded | As above | 4 |
| PAID_NOT_CONFIRMED → CANCELLED_REFUND_INITIATED | The day-5 auto-close | booking service | Still PAID_NOT_CONFIRMED; Booking status not negative and below NETBOX_CONFIGURED. Nothing checks whether the request went or a Technician is named | Booking status: → UNSERVICEABLE_V2 with a full refund; the system cancellation to Connection Lifecycle OS; the auto-cancel message quoting the total paid | 5 |
| PAID_NOT_CONFIRMED, AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED, BREACHED_SLOT_OFFERED_NOT_CONFIRMED, BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN, BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED → CANCELLED_REFUND_INITIATED | The 14-day cap; or a closure from Connection Lifecycle OS (tries exhausted, no CSP findable) or a final task-cancelled message from TAS, both raised in `address-to-install` | booking service | Not already final; Booking status not negative and below NETBOX_CONFIGURED | Booking status: → UNSERVICEABLE_V2 with a full refund; the system cancellation to Connection Lifecycle OS, which ends the install task even mid-install; the cancel message quoting the refund amount | 5 |

**Stays in step by:** nothing. The customer cancel, the Wiom-side cancel, the older 14-day refund entry and the
request-expiry deactivation never write it, so a cancelled booking can still read PAID_NOT_CONFIRMED or
AWAITING_CSP_ACTION. It can disagree with Booking status in every direction, and it can carry one booking's values
into the next on the same account.

### Booking refund timer · booking service

A text field naming the stage that last armed a configurable refund timer. Wiom Hub's Booking Refund Config sets the
days per stage, but the timer's handler is retired: **when it fires, nothing happens**. The field is typed by an
enum it shares with the names of every other booking timer; only the six stages below are ever written to it, so
the other names (the day-5 auto-close, the 14-day cap, the breach timers and the rest) are not values of this field.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| BOOKING_FEE_PAID | Written at the booking payment | No | 1 |
| ADDRESS_VERIFIED | Written at an address save (the save route and the older update routes) | No | 3 |
| PARTNER_MARK_INTEREST | Written when a CSP marks interest | No | reached in other workflows |
| SLOT_CONFIRMED_BY_CUSTOMER | Written at a date pick | No | 2 |
| ROHIT_ASSIGNED | Written at Technician assignment | No | reached in other workflows |
| ROHIT_ARRIVED | Written at arrival | No | reached in other workflows |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → BOOKING_FEE_PAID | The booking-payment message | booking service | — | A retired refund timer armed, if Wiom Hub has days for the stage | 1 |
| BOOKING_FEE_PAID, ADDRESS_VERIFIED → SLOT_CONFIRMED_BY_CUSTOMER | Customer app: pick an install date | booking service | — | As above | 2 |
| BOOKING_FEE_PAID, SLOT_CONFIRMED_BY_CUSTOMER → ADDRESS_VERIFIED | Chat: save the address | booking service | — | As above | 3 |

**Stays in step by:** nothing reads it but its own scheduler.

## Cancel call request

### Cancel call request · booking service

Made when the customer, on the cancel screen, asks for a call instead (reasons: price, delay, an unclear process).
Stored as text.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | Stored as `REQUESTED`; the only value, and nothing changes it | No | 5 |

```mermaid
stateDiagram-v2
  [*] --> REQUESTED : customer asks for a call
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → REQUESTED | Customer app: request a call instead of cancelling | booking service | Every request makes a new record | A "call request submitted" chat message. **Nothing reads the record** in the code read | 5 |

## Connection

### Connection · Connection Lifecycle OS

The same lifecycle as in `netbox-recovery` and `address-to-install`. This workflow creates the connection, and its
cancels end it before install. Every other move is `address-to-install`'s.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | Booked; not yet accepted by a CSP | No | 4, 5 |
| PENDING_INSTALL | A CSP accepted; not yet installed | No | 5 |
| ACTIVE | Serving the customer | No | reached in other workflows |
| PAUSED | Held | No | reached in other workflows |
| PENDING_DEACTIVATION | A deactivation started; nothing finishes it | No | 5 |
| DEACTIVATED | Ended | Yes | 5 |

```mermaid
stateDiagram-v2
  [*] --> REQUESTED : connection request
  REQUESTED --> DEACTIVATED : cancellation or request expiry
  PENDING_INSTALL --> PENDING_DEACTIVATION : cancellation or tries exhausted
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → REQUESTED | The booking service's connection request (the request trigger, or the legacy address save) | Connection Lifecycle OS | The location resolves to a zone (Capacity Coverage OS); no REQUESTED or PENDING_INSTALL connection exists for the customer (else the open one is returned and nothing new is made); the source field reads "customer app" | Demand Allocation OS opens an allocation and starts routing (`address-to-install`); the request-expiry timer armed | 4 |
| REQUESTED → DEACTIVATED | The booking service's cancellation (customer or system source), after any cancel; or the request expiry (7 days, code default) | Connection Lifecycle OS | The cancellation takes the customer's newest connection when none is named; it is accepted only from REQUESTED (this row) or PENDING_INSTALL (next row) and refused from every other state | The allocation released; the expiry also sends the booking service a closure, which cancels and refunds unless the payment status is already negative or the Handshake is recorded | 5 |
| PENDING_INSTALL → PENDING_DEACTIVATION | The booking service's cancellation; or an install failure with tries exhausted (`address-to-install`), which also sends the booking service a closure | Connection Lifecycle OS | As above | TAS cancels the install task (customer source: cancelled by the customer; system source: cancelled upstream); nothing later finishes the deactivation | 5 |

**Stays in step with the booking by:** one-way messages only. The request and the cancellation are each sent once and
a failure is only logged; a refused request (outside every zone) leaves the booking at CUSTOMER_SLOT_CONFIRMED or
G2_TRIGGERED with no connection, and nothing reconciles the two.

## Measures and clocks

**Total paid** (booking service): booking payment plus customer security deposit plus first-plan amount, quoted in
the day-5 auto-cancel message. It can differ from the refund requested.

**Refund requested on a cancel** (booking service), per leg:

| Leg | Customer cancel | Customer cancel, booking marked unserviceable (older records) | Wiom-side and system cancels |
|---|---|---|---|
| Booking payment | In full | In full | In full when unserviceable, forced, or 3 or more days past the preferred date; otherwise the booking payment less a ₹15 service charge (code default), with no floor: a fee under ₹15 asks for a negative amount, and a zero-fee booking's cancel fails after it is saved |
| Installation payment | In full | In full | In full, every time |
| Customer security deposit | In full, if paid | Never | Only on a full refund |

Every system path (timers, closures, request expiry, mark-unserviceable) is a full refund.

**Clocks** (code default unless marked; prod values UNKNOWN unless marked). This table is the one home of the
timer values; other files link here:

| Clock | Owner | Runs from | Moves | Value |
|---|---|---|---|---|
| Paid-not-confirmed reminders | booking service | Each booking payment, then each reminder | A reminder message while Customer booking state: PAID_NOT_CONFIRMED | Every 6 working hours (09:00 to 21:00 India time) |
| Day-5 auto-close | booking service | The first-payment time on the customer account's record: the account's first-ever booking payment, kept across bookings (ISS-BOOKING-76); re-armed by every booking payment | Customer booking state: PAID_NOT_CONFIRMED → CANCELLED_REFUND_INITIATED | 5 days |
| 14-day cap | booking service | The same first-payment time; re-armed by every booking payment and every request | Customer booking state: → CANCELLED_REFUND_INITIATED; Booking status: → UNSERVICEABLE_V2 | 14 days |
| Older 14-day refund entry | booking service | Every booking payment | Booking status: → UNSERVICEABLE_V2 with a full refund. If the install marker shows the install under way, it re-arms once for 24 hours; the second firing cancels with a full refund unless the install is done or the Netbox signal exists (then it stops for good) | 14 days, then 24 hours once |
| Zero-action window | booking service | The connection request | Customer booking state delay values (`address-to-install`) | 48 hours |
| Slot-day check-ins | booking service | The connection request, when a date exists | Messages only | 09:00 and 15:00 India time on the date |
| Request expiry | Connection Lifecycle OS | Connection: REQUESTED | Connection: REQUESTED → DEACTIVATED and a closure | 7 days (code default; the prod setting has no default in config) |
| Retired refund timers | booking service | Each Booking refund timer stage | Nothing | Days per stage from Wiom Hub |
| Address and date reminders ("journey guardian") | booking service | Payment without an address; address without a date | Nothing: the send is removed in code | 60 minutes, 6 hours, 24 hours for the live groups |
