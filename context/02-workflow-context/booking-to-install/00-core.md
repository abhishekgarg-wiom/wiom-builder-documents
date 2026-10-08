# Booking to Install · Core

**Status:** DRAFT · **As of:** 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`.

## 1. Purpose and outcomes

Booking to Install takes a customer whose booking fee has landed to a working connection: the customer's own
install date and address, one CSP who takes the booking by naming a Technician, the Technician at the home, the
install-day payment (customer security deposit or first plan, by group), the Netbox set up with a first plan, and
the Handshake in which the customer gives the Technician a code. It ends when the install task completes or fails,
or when the booking is cancelled and the booking fee refunded.

The booking's **group** decides what is paid when and the first plan ([step 1](steps/01-booking-fee-paid.md)).
Every new booking today gets one of the live groups, pays first and picks its date after paying. Older bookings and
older app builds still run legacy groups in which the CSP proposes the date ([step 4](steps/04-slot.md)).

Two worlds meet here. The **booking service** holds the customer's booking, money and chat; the **CSP platform**
(Connection Lifecycle OS, Demand Allocation OS, TAS) holds the connection and the install task. They talk by
one-way messages, each keeps its own copy of progress, and nothing reconciles them.

**Working looks like:** the customer pays once, is told one date and keeps it, pays the deposit on the day in the
app, reads the code to the Technician and has internet that day. One CSP accepts quickly, names a Technician, is
paid the install payout, and is never charged for a customer's change of mind. Every system agrees the install
happened.

**Failing looks like:** a paid booking that reaches no CSP and waits 14 days for a refund; a CSP that misses the
acceptance window by not naming a Technician; a Technician waiting on a payment TAS dropped, or locked out after
three wrong codes; an install "complete" in one system and cancelled or ended in another; a refund promised and not
sent, or sent twice.

## 2. Actors

What each actor can do, when, and what they are told: [01-actions.md](01-actions.md).

| Actor | Interfaces | What they gain or lose |
|---|---|---|
| [Customer](01-actions.md#customer) | Customer app (payment, install-date page, chat, address, cancel, bill, Wi-Fi, rating); chat messages; IVR calls (legacy groups) | Gains internet and a first plan (free extra internet days for the deposit group); pays the booking fee (with the first plan for one group), then the deposit or the first plan on install day, by group; gets money back on cancel, less a charge on some paths, and loses the deposit on others |
| [CSP owner](01-actions.md#csp-owner) | CSP app (full-page push, home feed, bell inbox, install detail, on-site steps, masked calls) | Gains a connection and the install payout; loses the booking on a decline or timeout. A decline adds a permanent refusal for that connection; a timeout adds none and does not count in Quality OS |
| [Admin](01-actions.md#admin) (Manager, Manager Plus) | CSP app | None of its own: acts for the owner |
| [Technician](01-actions.md#technician) | Technician's app | No per-install money record; the app shows fixed per-task copy |
| [Wiom Ops user](01-actions.md#wiom-ops-user) | Wiom Hub (Booking Detail Search, Installation Journey, Booking Fee Config, Booking Refund Config, Attention Centre, message workflows, Supply Chain Tasks) | — |
| [Customer records user](01-actions.md#customer-records-user) (Wiom Hub user, team UNKNOWN) | Wiom Hub (Customer Detail, Refund Requests) | — |

## 3. Systems and interfaces

```mermaid
flowchart LR
  CU([Customer]) --> CAPP[Customer app]
  CU -- "date answer, legacy" --> IVR[IVR]
  CSP([CSP or Admin]) --> CSPAPP[CSP app]
  TECH([Technician]) --> TAPP[Technician's app]
  OPS([Wiom Ops user]) --> HUB[Wiom Hub]
  CX([Customer records user]) --> HUB

  CAPP -- "booking fee, deposit, install-day plan" --> PAY[Legacy payment service]
  PAY -- "payment landed, refund started and completed" --> BS[Booking service]
  CAPP -- "date, address, Wi-Fi name, cancel, rating" --> BS
  CAPP -- "chat replies" --> MO[Message orchestrator]
  BS -- "chat messages, Handshake code" --> MO
  MO -- "chat" --> CAPP
  CAPP -- "fee for the location" --> POLY[Polygon service]
  BS -- "ranked CSP list at booking" --> GENIE[Genie serviceability]
  BS -- "date calls, legacy" --> IVR
  IVR -- "press 1, 2 or 9" --> BS
  BS -- "connection request, customer cancellation" --> CL[Connection Lifecycle OS]
  CL -- "zone lookup" --> CC[Capacity Coverage OS]
  CL -- "connection requested, retry" --> DA[Demand Allocation OS]
  DA -- "allocation assigned, acceptance timeout" --> TAS[TAS]
  TAS -- "read the booking at task creation and on each detail open" --> BS
  TAS -- "accepted, declined, slot selected, Technician assigned" --> DA
  DA -- "allocation accepted" --> CL
  CL -- "deactivation started, retry" --> TAS
  BS -- "slot confirmed, fee paid" --> TAS
  TAS -- "slot proposal, Technician assigned, arrival, create account, task cancelled" --> BS
  CL -- "closure, connection deactivated" --> BS
  CSPAPP --> GW[CSP gateway]
  TAPP --> GW
  GW -- "commands and steps" --> TAS
  TAS -- "does this Handshake code match?" --> BS
  TAS -- "bind, installation signal" --> ACO[Asset Custody OS]
  TAS -- "installation confirmed, install failed" --> CL
  CL -- "connection activated" --> CAEO[Customer Access Entitlement OS]
  CL -- "connection activated" --> DA
  TAS -- "install outcome" --> QO[Quality OS]
  TAS -- "install verification" --> RA[Recharge automation]
  RA -- "install seed" --> RV[Renewal Validator]
  RV -- "ISP renewal confirmed, first ISP renewal window" --> COMP[Compensation OS]
  BS -- "account, first plan" --> CB[Customer backend]
  CB -- "first plan recharge success" --> BR[Bridge service]
  BR -- "recharge paid" --> CRV[Customer Recharge Validator]
  CRV -- "customer recharge confirmed, before any access record exists" --> CAEO
  BS -- "account installed" --> UR[User registry]
  BS -- "installed stage" --> IVR
  BS -- "refund requests" --> PAY
  TAS -- "new booking, reminders" --> ATT[Attention framework]
  ATT -- "pushes, bell inbox" --> CSPAPP
  GW -- "home feed, from TAS" --> CSPAPP
  HUB -- "booking search" --> BS
  HUB -- "installation journey" --> GW
  HUB -- "fee tables" --> POLY
  HUB -- "plan refunds" --> CB
  CB -- "plan refund" --> PAY
```

## 4. Journey

```mermaid
flowchart TD
  START([Booking fee lands]) --> J1[1 Booking fee paid]
  J1 --> J2[2 Install date, address and the connection request]
  J2 -->|no address in 5 days| J8
  J2 -->|outside every zone| WAIT([Waits for the 14-day cap]) --> J8
  J2 --> J3[3 Allocation to a CSP]
  J3 -->|decline or window passes| J3
  J3 -->|no CSP findable| J8
  J3 -->|customer's date on file| J5[5 Technician assigned and arrival]
  J5 -->|CSP reports it cannot| J8
  J5 --> J6[6 On-site setup and install-day payment]
  J6 -->|unpaid, deadline or report| J8
  J6 --> J7[7 Handshake and completion]
  J7 -->|three wrong codes| STUCK([Install stuck])
  J7 -->|Netbox read as unbound| EXP([Connection ends at request expiry, no refund])
  J7 --> DONE([Install task completed, connection active])
  J7 -.->|auto-verify after 24 hours| DONE
  J8[8 Cancellation, failure and refund] -->|install failed, retries left| J3
  J8 --> CANCEL([Cancelled, refund asked])
  J1 -.->|customer cancels at any step| J8
  DONE --> NEXT([First plan: recharge-to-isp-renewal; payout: earnings])
  LEG([Legacy groups and older app builds]) -.-> J2
  J3 -.->|legacy: no date on file| J4[4 Date changes and CSP-proposed dates]
  J4 -.->|never answered, deadline| J8
  J4 -.-> J5
  J5 -.->|CSP moves the date| J4
```

Solid lines are the path every new booking takes; dashed lines are legacy groups, date changes and branches.

## 5. Problem router

| If the problem is about… | Actor section | Lifecycle | Read steps |
|---|---|---|---|
| Paid, told "confirmed", and no CSP ever called | [Customer](01-actions.md#customer) | Connection, Customer booking state | 2, 3, 8 |
| The customer's chosen date, or the date page after paying | [Customer](01-actions.md#customer) | Booking status, Install task | 2, 1 |
| The customer can't tell what is happening or when | [Customer](01-actions.md#customer) | Customer booking state, Booking install marker | 2, 3, 5 |
| A CSP got the booking but nobody named a Technician; it moved to another CSP | [CSP owner](01-actions.md#csp-owner) | Allocation, Install task | 3, 5 |
| CSPs keep declining, or bookings bounce between CSPs | [CSP owner](01-actions.md#csp-owner) | Allocation, Install task | 3, 8 |
| A date moved without the other side agreeing | [CSP owner](01-actions.md#csp-owner) | Install task | 4, 2 |
| Older bookings: a proposed date nobody confirmed; IVR calls; callbacks | [Customer](01-actions.md#customer) | Slot confirmation call, Slot callback request, Install task | 4 |
| Technician late, or the day passed with no one | [Technician](01-actions.md#technician) | Install task, Booking status | 5, 4 |
| Customer paid on install day but the Technician's screen still waits | [Technician](01-actions.md#technician) | Install deposit, Booking payment status | 6 |
| Wrong deposit or install-day amount shown or charged | [Customer](01-actions.md#customer) | Booking payment status, Install deposit | 6, 1 |
| The Handshake code: not received, rejected, locked out, or anyone could pass it | [Technician](01-actions.md#technician) | Install task, Customer booking state | 7, 6 |
| One system says installed, another says pending, cancelled or ended | [Wiom Ops user](01-actions.md#wiom-ops-user) | Install task, Connection, Customer booking state | 7, 8 |
| A new customer reads blocked, or has no entitlement, right after install | [Customer](01-actions.md#customer) | Customer access | 7, 6 |
| A working customer was cancelled, refunded or ended | [Customer](01-actions.md#customer) | Connection, Booking status | 7, 8 |
| Refund not received, wrong, or charged | [Customer](01-actions.md#customer) | Booking payment status | 8 |
| A refund paid twice | [Customer records user](01-actions.md#customer-records-user) | Booking payment status | 8 |
| CSP not paid for an install, or paid the wrong amount | [CSP owner](01-actions.md#csp-owner) | Install task verification, Install task | 7 |
| Netbox shows at two homes, or the first plan doubled | [Technician](01-actions.md#technician) | Netbox custody | 6, 7 |
| Wiom Hub status or labels don't match what happened | [Wiom Ops user](01-actions.md#wiom-ops-user) | Booking status, Booking payment status | 8, 1 |
| A customer phones to cancel or reschedule and nobody can act | [Customer records user](01-actions.md#customer-records-user) | Cancel call request, Slot callback request | 8, 4 |
| Group or price behaves differently than expected | [Customer](01-actions.md#customer) | Booking status, Booking payment status | 1, 6 |
| An Admin or the owner doing the install themself | [Admin](01-actions.md#admin) | Install task | 5, 6 |
| Booking refund config or fees in Wiom Hub have no effect | [Wiom Ops user](01-actions.md#wiom-ops-user) | Booking refund timer | 1 |

## 6. Entities and their states

States, transitions and measures: [02-lifecycles.md](02-lifecycles.md).

| Entity | Status fields (owning system) | Steps |
|---|---|---|
| Booking | [Booking status](02-lifecycles.md#booking) · Booking payment status · Customer booking state · Booking install marker · Booking refund timer (booking service) | 1 to 8 |
| Slot confirmation call | [Slot confirmation call](02-lifecycles.md#slot-confirmation-call) (booking service) | 4, 5, 6, 8 |
| Slot callback request | [Slot callback request](02-lifecycles.md#slot-callback-request) (booking service) | 4, 8 |
| Cancel call request | [Cancel call request](02-lifecycles.md#cancel-call-request) (booking service) | 8 |
| Connection | [Connection](02-lifecycles.md#connection) (Connection Lifecycle OS) | 2 to 8 |
| Allocation | [Allocation](02-lifecycles.md#allocation) (Demand Allocation OS) | 2, 3, 7, 8 |
| Install task | [Install task](02-lifecycles.md#install-task) · Install task status · Install deposit · Install badge · Install task verification (TAS) | 3 to 8 |
| Netbox | [Netbox custody](02-lifecycles.md#netbox) (Asset Custody OS) | 6, 7 |
| Customer access record | [Customer access](02-lifecycles.md#customer-access-record) · Connection copy (Customer Access Entitlement OS) | 7 |

## 7. What drives behaviour

1. **The booking group sets the money; every new booking pays first and picks its own date.** The group decides what
   is paid at booking and on install day and the first plan; a payment can change the group. The CSP-proposed date
   survives only on older bookings. See [step 01](steps/01-booking-fee-paid.md).
2. **Two copies of progress, joined by one-way messages.** The booking service and the CSP platform each keep their
   own state; each side sends its messages once and only logs a failure, and nothing reconciles. The 14-day cap is the
   only backstop. See [step 02](steps/02-address-and-request.md).
3. **After payment, nobody checks serviceability, and the request waits for status and address, not the date.** The
   booking service tells a paid customer outside every zone "confirmed", and the booking waits for the 14-day cap.
   See [step 02](steps/02-address-and-request.md).
4. **Naming a Technician is the acceptance.** Outside the acceptance rollout (default off), a customer-dated task
   starts waiting for a Technician, and only the CSP's first act accepts it; the acceptance window runs at any hour
   until then. A decline is permanent for that connection. See [step 03](steps/03-csp-allocation.md).
5. **The customer's first date sets the task; a later re-pick splits the record.** TAS takes the customer's date
   only while no date is confirmed on the task; once the task waits for a Technician or later, a re-picked date is
   dropped by TAS while the booking service keeps it and resets its status. The CSP can move a confirmed date once. The date pages offer up to four days for a new
   booking, and only the CSP's day or tomorrow on the legacy path, both set by booking service settings. On the
   legacy path, nothing confirms an unanswered proposal. See [step 02](steps/02-address-and-request.md) and
   [step 04](steps/04-slot.md).
6. **Money before setup, paid in the customer app.** The Technician collects no cash and cannot set up until TAS hears
   the install-day payment landed; TAS drops a payment that arrives early. See [step 06](steps/06-on-site-install.md).
7. **The Handshake is weak, and "complete" means something different in every system.** A 4-digit code that never
   changes; the booking side's check has no try limit and passes any code after its own 24-hour auto-verify; through
   the apps, three wrong codes lock the install for good. The connection activates at the code; the task closes at
   the CSP's rating; for listed CSPs the payout waits on a photo of the CSP's ISP renewal; the access record starts
   blocked. See
   [step 07](steps/07-handshake-and-completion.md).
8. **Refunds have many doors and no ledger.** Ten paths cancel; each sends refunds; none checks an earlier cancel;
   the booking service records deposit refunds it does not always send; the customer app warns that the fee will not
   be refunded. See [step 08](steps/08-cancellation-and-refund.md).
9. **Timers act on stale pictures.** The booking service's delay messages and 14-day cap read its own fields, which
   never record that a CSP is working, so live installs get delay messages and the cap can stop them. See
   [step 08](steps/08-cancellation-and-refund.md).
10. **Information gaps.** The chat's refund-status reply reads Booking payment status, which says completed before any
    refund and then drops back; nothing tells the customer a CSP dropped out,
    and the app warns of a lost fee the booking service refunds; it can show "payment successful" before any server
    knows. The CSP app's colours come from the CSP gateway (red once the slot day ends, unless already amber), its
    change sheet defaults to the person tapping, and nothing tells the CSP that naming a Technician is the acceptance,
    or what the customer pays. Wiom Hub can read a booking but cannot cancel it, reassign it or
    change its date. Details: [01-actions.md](01-actions.md).

## 8. Hand-offs with other workflows

`netbox-recovery`, `recharge-to-isp-renewal` and `service-task-to-resolution` have folders; other rows name inventory slugs.

| Direction | Other workflow | What crosses | Record and owner | Step |
|---|---|---|---|---|
| In | `customer-acquisition-booking` | The booking, its group (drawn by the customer app), fee, deposit amount, the pre-payment serviceability check and the ranked CSP list | Booking (booking service); ranked list (Genie serviceability) | 1, 2 |
| In | `csp-exit-journey`, `platform-initiated-exit` | A CSP-wide deactivation ends the exiting CSP's open installs (Connection: REQUESTED, PENDING_INSTALL → PENDING_DEACTIVATION); the booking service is not told and the booking waits for the 14-day cap | Connection (Connection Lifecycle OS); Install task (TAS) | 8 |
| In | `serviceability-waitlist` | Nothing: a paid booking outside every zone is not handed over | — | 2 |
| Shared | `lead-allocation`, `install-slot-scheduling`, `install-task-lifecycle` | This workflow's allocation, date and install task, under their inventory names | Allocation (Demand Allocation OS); Install task (TAS) | 3, 4, 5 |
| Shared | `install-execution-wizard`, `technician-job-execution` (install part), `fpn-overlay` | The on-site steps in both apps; the CSP app's full-page push | Install task (TAS) | 3, 5, 6, 7 |
| Shared | `install-security-fee-payment` | The install-day payment: the customer security deposit, or the pay-at-install groups' first plan | Booking payment status (booking service); Install deposit (TAS) | 6 |
| Shared | `install-decline-exit` | Decline, failure report, reroute and closure | Install task; Connection; Allocation | 3, 8 |
| Out | `recharge-to-isp-renewal` | The first plan (paid at booking, paid on install day, or extra internet days, by group) activated at the speed test, and the after-install chat's plan-status answers, whose recharge confirmation reaches Customer Access Entitlement OS before the access record exists and is dropped; the Customer access record created blocked at the Handshake with no entitlement end (ISS-BOOKING-54); the Renewal Validator's first ISP renewal window. The recharge-information screen stays in this workflow | Plan (customer backend); first ISP renewal window (Renewal Validator); Customer access (Customer Access Entitlement OS) | 6, 7 |
| Out | `recharge-to-isp-renewal` | For CSPs on the verification list, the install payout waits for a photo of the CSP's ISP renewal for this connection and a person's acceptance; no timer releases it | Install verification and Proof review (recharge automation); Install task verification (TAS copy) | 7 |
| Out | `earnings` (no slug confirmed) | The install payout after that verification; the unread rating and optical-power check. The correction-debt defect (ISS-BOOKING-16) is shared with ISP renewal payouts | Compensation OS entry; Install verification (TAS) | 7 |
| Out | `netbox-recovery` | The bound and deployed Netbox; the deposit amount copied to the customer record, refunded at exit; a bind that cancels a pickup | Netbox custody (Asset Custody OS); customer record (customer backend) | 6, 7 |
| Out | Quality (no slug) | The install's final outcome and on-time flag, sent at the Handshake | Install outcome (Quality OS) | 7, 8 |
| Out | `service-task-to-resolution` | After install, "net not working" in chat starts the service-request intake, which raises a request in the tickets service; the chat's after-install view and its no-reply trap | Service request (tickets service) | 7 |
| Out | Welcome journey (no slug) | Day-3, 7 and 25 events that send nothing today; a staff welcome-call list | Customer backend timers; IVR | 7 |

## 9. Unknowns, and where reality may differ

Two older systems still run beside the new ones: the legacy payment service (code not in the snapshot), which takes every
payment and refund, and the legacy task service, which still sends booking messages. Several key settings live in a
parameter store the repos do not show.

| Unknown | What it would change | Who or what settles it |
|---|---|---|
| Live acceptance rollout mode, acceptance window, install deadline, install tries | When a CSP must act; when bookings move or end | TAS and Demand Allocation OS parameter stores |
| The live groups' shares (code default sends every new booking to one pay-at-install family) and how many legacy bookings remain | Which money model and journey most customers run | Customer app remote config; booking data by group |
| Whether the legacy payment service refuses duplicate refunds and checks payment purpose | Whether the refund and payment-purpose hazards cost money | Legacy payment service code and records |
| How many installs complete by the 24-hour auto-verify | How often the Handshake is skipped | Booking data |
| Which CSPs are on the install verification list in prod | Whose install payout waits for an ISP-renewal photo | Recharge automation settings |
| How many paid bookings never get a connection | The size of the silent-wait problem | Booking data joined to Connection Lifecycle OS |
| Who answers customers who phone to cancel or reschedule | Whether a team works call and callback requests outside the code | Wiom CX team |
| Whether the legacy task service still sends booking messages | Whether two writers move the booking | Its deployment and logs |
| Install payout rate in prod | What the CSP earns per install | Compensation OS settings |
| Whether anything acts on Customer access: CAEO_STATE_BLOCKED for a new customer | Whether new customers lose internet after install | Platform subscriptions; Netbox-side services |
