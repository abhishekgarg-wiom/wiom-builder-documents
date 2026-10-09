# Booking fee to address · Core

**Status:** DRAFT · **As of:** 2026-10-09 · Read with `../USING-WORKFLOW-CONTEXT.md`.

## 1. Purpose and outcomes

Booking fee to address takes a customer whose booking payment has just succeeded to the moment the booking service
asks the CSP platform for a connection: the install date (picked right after paying, for every live group), the
address, and the connection request. It also owns the booking fee's refund whenever the customer, a timer or a closure cancels the
booking, before or after that request; a cancel or closure raised in `address-to-install` hands its refund back here.

The booking's **group** decides what the customer pays at booking and on install day ([step 1](steps/01-booking-fee-paid.md)).
Every new booking runs a live group, pays first and picks its date after paying; older bookings and app builds
still run legacy groups, in which the CSP proposes the date after the request.

Two worlds meet at the end of this workflow. The **booking service** holds the booking, its money record and the
chat; the **CSP platform** (Connection Lifecycle OS onward) holds the connection. One message crosses, once, and
nothing reconciles the two.

**Working looks like:** the customer pays once, sees the payment confirmed, picks a date, gives an address, and
Connection Lifecycle OS accepts the request the same minute. If they cancel, the app tells them the truth about the fee
and the legacy payment service refunds it once, and both they and Wiom staff can see where the refund is.

**Failing looks like:** a payment the app calls failed that still lands, or lands twice; a customer told "booking
confirmed" and "finding an engineer" while no connection exists, until a cancel at day 14; a booking that reaches a
CSP with no payment recorded; a cancel warning that the fee is lost while the booking service refunds it; a refund
recorded as completed before it starts, sent twice, or never followed up by anyone.

## 2. Actors

What each actor can do, when, and what they are told: [01-actions.md](01-actions.md).

| Actor | Interfaces | What they gain or lose |
|---|---|---|
| [Customer](01-actions.md#customer) | Customer app (checkout and payment screens, the post-payment date page, address pages, booking details, cancel screens); the chat with its banner and buttons | Pays the booking fee (for the plan-at-booking group, the price of the first plan) to reserve an install; gains a date and a place in the CSP queue; gets the payment back on cancel, in full on the customer's own cancel, less a service charge on some Wiom-side cancels |
| [Wiom CX team](01-actions.md#wiom-cx-team) | Wiom Hub (Booking Detail Search; Refund Requests) | No money of its own; answers customers about bookings and refunds, with no tool that cancels a booking or refunds a booking fee |
| [Settings user](01-actions.md#settings-user) (team UNKNOWN) | Wiom Hub (Booking Fee Config; Booking Refund Config) | No money of its own; sets the fee for locations |

## 3. Systems and interfaces

```mermaid
flowchart LR
  CU([Customer]) --> CAPP[Customer app]
  CX([Wiom CX team]) --> HUB[Wiom Hub]
  HU([Settings user]) --> HUB

  CAPP -- "fee for the location, group" --> POLY[Polygon service]
  CAPP -- "booking payment: amount, purpose, group" --> PAY[Legacy payment service]
  PAY -- "payment status" --> CAPP
  PAY -- "booking-payment message" --> BS[Booking service]
  CAPP -- "date, address, cancel, call request" --> BS
  BS -- "dates, booking, refund status" --> CAPP
  BS -- "chat messages" --> MO[Message orchestrator]
  MO -- "chat" --> CAPP
  BS -- "welcome offer credit" --> OFF[Customer offer service]
  BS -- "ranked CSP list" --> GENIE[Genie serviceability]
  BS -- "customer account" --> UR[User registry]
  BS -- "date (slot confirmed)" --> TAS[TAS]
  BS -- "connection request, cancellation" --> CL[Connection Lifecycle OS]
  CL -- "zone lookup" --> CC[Capacity Coverage OS]
  CL -- "connection requested" --> DA[Demand Allocation OS]
  CL -- "closure, request expired" --> BS
  TAS -- "final task cancelled" --> BS
  BS -- "refund requests" --> PAY
  PAY -- "refund started, refund completed" --> BS
  HUB -- "booking search, refund config" --> BS
  HUB -- "fee tables" --> POLY
  HUB -- "plan refund requests" --> CB[Customer backend]
  CB -- "plan refunds" --> PAY
```

## 4. Journey

```mermaid
flowchart TD
  START([Booking payment succeeds]) --> J1[1 Booking fee paid]
  J1 --> J2[2 Install date]
  J1 -.->|legacy groups| J3
  J2 --> J3[3 Address]
  J2 -.->|address already on file| J4
  J1 -.->|address before payment| J4
  J3 --> J4[4 Connection request]
  J4 --> HANDOFF([Connection REQUESTED: address-to-install])
  J4 -->|outside every zone or the call fails| WAIT([Told confirmed; waits for the 14-day cap])
  WAIT --> J5
  J2 -->|no date, no address for 5 days| J5[5 Cancellation]
  J3 -->|no address for 5 days| J5
  J1 -.->|customer cancels at any step| J5
  HANDOFF -.->|cancel or closure after the request| J5
  J5 --> J6[6 Refund]
  J5 -->|customer asks for a call instead| CALL([Call request; nobody calls])
  J6 --> END([Refund completed])
  J6 --> LOST([No result; nobody holds the case])
```

Solid lines are the path every new booking takes; dashed lines are legacy groups, other orders and branches.

## 5. Problem router

| If the problem is about… | Actor section | Lifecycle | Read steps |
|---|---|---|---|
| Paid, but the app said failed, or the customer was charged twice | [Customer](01-actions.md#customer) | Booking payment status | 1, 6 |
| "Recharge successful" shown, or the wrong amount charged at booking | [Customer](01-actions.md#customer) | Booking payment status | 1 |
| The group, the price or what is paid later is not what the customer expected | [Customer](01-actions.md#customer) | Booking status | 1, 2 |
| The date page offered days no CSP could serve, or no date was picked | [Customer](01-actions.md#customer) | Booking status | 2, 4 |
| Address saved, told "confirmed", and no CSP ever called | [Customer](01-actions.md#customer) | Connection, Customer booking state | 4, 3, 5 |
| A booking reached a CSP with no payment recorded | [Customer](01-actions.md#customer) | Booking status, Booking payment status | 2, 4, 1 |
| The customer changed the address and the CSP kept the old one, or the booking stalled | [Customer](01-actions.md#customer) | Booking status | 3, 4 |
| A booking cancelled itself at day 5 or day 14, or a customer who booked before was cancelled at once | [Customer](01-actions.md#customer) | Customer booking state | 5, 1 |
| Told the fee would not be refunded, or a cancel did not take | [Customer](01-actions.md#customer) | Booking status | 5 |
| Asked for a call instead of cancelling; nobody called | [Customer](01-actions.md#customer) | Cancel call request | 5 |
| Refund not received, wrong amount, or "completed" with no money | [Customer](01-actions.md#customer) | Booking payment status | 6, 5 |
| A refund paid twice | [Wiom CX team](01-actions.md#wiom-cx-team) | Booking payment status | 6, 5 |
| Staff cannot see or act on a booking's refund | [Wiom CX team](01-actions.md#wiom-cx-team) | Booking payment status | 6, 5 |
| Booking fee or refund-timer settings in Wiom Hub have no effect | [Settings user](01-actions.md#settings-user) | Booking refund timer | 1 |
| What the customer can see of their own booking and its past | [Customer](01-actions.md#customer) | Booking status | 3, 5 |
| What Wiom CX teams can see of past bookings and refunds | [Wiom CX team](01-actions.md#wiom-cx-team) | Booking payment status | 6 |
| What a Wiom Hub user can see of past fee settings | [Settings user](01-actions.md#settings-user) | Booking refund timer | 1 |
| Where a booking's history is (a cancel wipes its address, date and event times) | [Wiom CX team](01-actions.md#wiom-cx-team) | Booking status, Booking payment status, Customer booking state | 5, 1, 6 |
| Where a connection's history is | [Customer](01-actions.md#customer) | Connection | 4, 5 |

## 6. Entities and their states

States, transitions and measures: [02-lifecycles.md](02-lifecycles.md).

| Entity | Status fields (owning system) | Steps |
|---|---|---|
| Booking | [Booking status](02-lifecycles.md#booking) · [Booking payment status](02-lifecycles.md#booking) · [Customer booking state](02-lifecycles.md#booking) · [Booking refund timer](02-lifecycles.md#booking) (booking service) | 1 to 6 |
| Cancel call request | [Cancel call request](02-lifecycles.md#cancel-call-request) (booking service) | 5 |
| Connection | [Connection](02-lifecycles.md#connection) (Connection Lifecycle OS) | 4, 5 |

## 7. What drives behaviour

1. **The group sets the money, and every new booking pays before it picks a date.** Which group a booking runs is
   decided in the customer app, with a compiled default when no weights are set. See [step 01](steps/01-booking-fee-paid.md).
2. **Booking status is neither a payment record nor a date record.** The zero-deposit groups reach
   CUSTOMER_SLOT_CONFIRMED at payment with no date; the date pick writes it with no payment check; the request
   trigger reads it as "paid". See [step 02](steps/02-install-date.md).
3. **The request goes once, and its answer reaches nobody.** It waits for a status, a street and coordinates; a
   refusal or failure is only logged, and the customer has already been told "confirmed" and "finding an engineer".
   See [step 04](steps/04-connection-request.md).
4. **No coverage check after payment.** The address pages never check coverage; Connection Lifecycle OS's zone lookup
   is the only one. See [step 03](steps/03-address.md).
5. **Timers stand in for reconciliation, on a clock that belongs to the account.** The day-5 auto-close, the 14-day
   cap and the older 14-day refund entry are the only backstop for a lost request. The first two count from the
   customer account's first-ever booking payment and re-arm on every payment, so a payment recorded after the
   request, or a second booking on the same account, can cancel a booking a CSP is working. See
   [step 01](steps/01-booking-fee-paid.md) and [step 05](steps/05-cancellation.md).
6. **Many cancel doors, two routines, no guard.** Nine paths cancel; none checks an earlier cancel; each sends its
   refunds again. See [step 05](steps/05-cancellation.md).
7. **One field records every refund.** Booking payment status carries the booking-fee and deposit results, last
   result wins; the customer cancel writes "completed" before any refund; the chat and Wiom Hub read it. See
   [step 06](steps/06-refund.md).
8. **The customer is told three things about the fee.** The checkout promises it back if no net is installed; the
   cancel dialog says it will not be refunded; the booking service refunds it. See [step 05](steps/05-cancellation.md).
9. **The money lives outside the code.** The legacy payment service takes every payment and refund; whether it stops
   duplicates is UNKNOWN. See [step 06](steps/06-refund.md).
10. **Staff have no tools here.** No Wiom Hub screen cancels a booking or refunds a booking fee; the Refund Requests
    queue never lists one; call requests are read by nothing. See [01-actions.md](01-actions.md#wiom-cx-team).

## 8. Hand-offs with other workflows

`address-to-install`, `recharge-to-isp-renewal` and `netbox-recovery` have folders; other rows name inventory slugs.

| Direction | Other workflow | What crosses | Record and owner | Step |
|---|---|---|---|---|
| In | `customer-acquisition-booking` (no folder) | The booking, its group, the fee for the location and the ranked CSP list | Booking (booking service) | 1 |
| Out | `address-to-install` | The connection request; the date (slot-confirmed message, parked by TAS until a task exists); the address, read by TAS when it creates the install task | Connection (Connection Lifecycle OS); Booking (booking service) | 4, 2, 3 |
| In | `address-to-install` | Cancels and closures that end a booking after the request (no CSP findable, tries exhausted, final task cancelled, request expiry), each running this workflow's cancel and refund | Booking status, Booking payment status (booking service) | 5, 6 |
| Shared | `address-to-install` | The customer's cancel at any stage: this folder owns the action and its refund; `address-to-install` owns what it does to the connection, the install task and the CSP | Booking (booking service); Connection; install task (TAS) | 5 |
| Shared | `address-to-install` | The customer security deposit refund on a failed install, sent by this workflow's cancel routine | Booking payment status (booking service) | 6 |
| Out | `recharge-to-isp-renewal` | The plan-at-booking group's first plan, paid at booking (the pay-at-install groups' first plan is paid on install day, through `address-to-install`), and its refunds; the welcome offer credited at payment; Wiom Hub's plan refunds, which can reach the booking transaction once the first plan exists | Plan and Recharge refund request (customer backend); Reward (customer offer service) | 1, 6 |
| Out | `netbox-recovery` | Nothing here: a deposit paid on install day is refunded at a later exit there | Customer security deposit order (customer profile service) | 6 |
| In | `serviceability-waitlist` (no folder) | Nothing: a paid booking outside every zone is not handed over | — | 4 |

## 9. Unknowns, and where reality may differ

The legacy payment service (code not in the snapshot) takes every payment and refund. Message wording and several
settings live in databases and environments the repos do not show.

| Unknown | What it would change | Who or what settles it |
|---|---|---|
| Whether the legacy payment service refuses a second refund of one transaction, and refunds a payment the app called failed | Whether the refund hazards cost money | Its code and refund records |
| The live group weights in prod (the code default sends every new booking to one pay-at-install family) | Which money model most customers run | The customer app's remote config |
| The wording of every chat message the booking service sends | What customers are told at payment, address, cancel and refund | The message orchestrator's templates |
| Prod values of the date window, the day-5 and 14-day timers, and the request expiry | When bookings are dated, cancelled or expired | Booking service and Connection Lifecycle OS environments |
| How many paid bookings never get a connection, and how many reach a CSP unpaid | The size of the silent-wait and unpaid-request problems | Booking data joined to Connection Lifecycle OS data |
| Who sends the mark-cancel and mark-unserviceable messages | Whether staff can cancel through them | Queue producers outside the snapshot |
| Who answers customers who phone to cancel or chase a refund, and who works call requests | Whether a team covers the missing tools | Wiom CX team |
| The owner ruled (2026-10-09) that the plan-at-booking group's whole booking payment is the booking fee and the first plan is separate; the code prices that payment at the first plan and activates the first plan on its transaction. Which one a design follows is open | Which record a refund treats as refunded, and whether a Wiom Hub plan refund can reach the booking payment | The owner, against the code |
