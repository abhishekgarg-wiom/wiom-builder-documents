# Address to Install · Core

**Status:** DRAFT · **As of:** 2026-10-09 · Read with `../USING-WORKFLOW-CONTEXT.md`.

## 1. Purpose and outcomes

Address to Install takes a paid booking from the moment the booking service sends the connection request (after the
customer's address) to a working connection: one CSP who takes the booking by naming a Technician, the install date,
the Technician at the home, the install-day payment (customer security deposit, or the first plan, by booking group),
the Netbox set up with a first plan, and the task completion handshake, in which the customer gives the Technician the
happy code. It ends when the install completes and the Installation ISP Renewal Payout is triggered, or when the
install fails and the booking closes.

The workflow before it, `booking-fee-to-address`, owns the booking fee, the address, the customer's first date pick
and every booking-fee refund. This workflow owns the CSP side, the install-day money and its refund when an install
fails. The Installation ISP Renewal Payout's verification and release belong to earnings (no folder); the first plan's
life belongs to `recharge-to-isp-renewal`.

Two worlds meet here. The **booking service** holds the customer's booking, money and chat; the **CSP platform**
(Connection Lifecycle OS, Demand Allocation OS, TAS) holds the connection and the install task. They talk by one-way
messages, each keeps its own copy of progress (status, date, Technician), and nothing reconciles them.

**Working looks like:** one CSP takes the booking quickly and names a Technician; the customer is told who is coming
and when, and the date holds; the customer pays on the day in the app, reads the happy code to the Technician and has
internet that day; the CSP is paid the Installation ISP Renewal Payout; every system agrees the install happened.

**Failing looks like:** a booking that reaches no CSP and waits for a refund; a CSP that misses the acceptance window
by not naming a Technician; a customer told one date or one Technician while the CSP side holds another; a Technician
waiting on a payment TAS never heard of, or locked out after three wrong codes; an install "complete" in one system
and cancelled or ended in another; a deposit refund recorded and never sent.

## 2. Actors

What each actor can do, when, and what they are told: [01-actions.md](01-actions.md).

| Actor | Interfaces | What they gain or lose |
|---|---|---|
| [Customer](01-actions.md#customer) | Customer app (chat and banner, Wi-Fi naming, install-day bill and payment, connect page, rating sheet); chat messages; IVR calls (legacy groups) | Gains internet and a first plan; pays the install-day payment by group; gets install-day money back when an install fails, less on some paths |
| [CSP owner](01-actions.md#csp-owner) | CSP app (pushes, among them the FPN for a new booking; home feed, bell inbox, install detail, on-site steps, masked calls) | Gains a connection and the Installation ISP Renewal Payout; loses the booking on a decline, a timeout or a failure. A decline or a reported failure adds a permanent refusal for that connection |
| [Admin](01-actions.md#admin) (Manager, Manager Plus) | CSP app | None of its own: acts for the owner |
| [Technician](01-actions.md#technician) | Technician App (home feed of their own tasks, install detail, on-site steps, notifications) | No per-install money record; the app shows fixed per-task copy |
| [Wiom CX team](01-actions.md#wiom-cx-team) | Wiom Hub (Booking Detail, Customer Details' install photos and chat, Installation Journey) | No money of its own; answers customers about install-day refunds with no screen that shows or re-sends them |
| [Wiom staff (team UNKNOWN)](01-actions.md#wiom-staff-team-unknown) | Wiom Hub (Attention Centre, Supply Chain Tasks) | — |

The Wiom Ops team reviews the CSP's ISP renewal photo that releases a listed CSP's Installation ISP Renewal Payout;
that review is in `recharge-to-isp-renewal`.

## 3. Systems and interfaces

```mermaid
flowchart LR
  CU([Customer]) --> CAPP[Customer app]
  CU -- "date answer, legacy" --> IVR[IVR]
  CSP([CSP or Admin]) --> CSPAPP[CSP app]
  TECH([Technician]) --> TAPP[Technician App]
  HU([Wiom CX team or other Wiom staff]) --> HUB[Wiom Hub]

  BS[Booking service] -- "connection request, cancellations" --> CL[Connection Lifecycle OS]
  CL -- "zone lookup" --> CC[Capacity Coverage OS]
  CL -- "connection requested, retry" --> DA[Demand Allocation OS]
  DA -- "allocation assigned, acceptance timeout, routing failure" --> TAS[TAS]
  TAS -- "read the booking at creation and on each detail open" --> BS
  TAS -- "accepted, declined, slot selected, Technician assigned" --> DA
  DA -- "allocation accepted" --> CL
  TAS -- "new task, cancels, date events, Technician assigned, install-day reminder" --> NOTIF[CSP notification service]
  COMP -- "Installation ISP Renewal Payout credited" --> NOTIF
  NOTIF -- "events for the owner, Admins or the named person" --> PP[Push provider]
  PP -- "pushes, by campaign; the new-task one as the FPN" --> CSPAPP
  PP -- "pushes, by campaign" --> TAPP
  TAS -- "install events" --> ATT[Unified Attention Framework, UAF]
  ATT -- "bell inbox" --> CSPAPP
  CSPAPP --> GW[CSP gateway]
  TAPP --> GW
  GW -- "commands and steps" --> TAS
  GW -- "home feed and detail, from TAS" --> CSPAPP
  TAS -- "slot proposal, Technician assigned, arrival, identity step, create account, task cancelled, date moved" --> BS
  BS -- "slot confirmed, fee paid" --> TAS
  BS -- "date calls, legacy" --> IVR
  IVR -- "press 1, 2 or 9" --> BS
  CAPP -- "install-day payment" --> PAY[Legacy payment service]
  PAY -- "payment landed, refund completed" --> BS
  CAPP -- "Wi-Fi name and password, rating, date answers" --> BS
  BS -- "chat messages, happy code" --> MO[Message orchestrator]
  MO -- "chat" --> CAPP
  BS -- "account, first plan" --> CB[Customer backend]
  BS -- "account marked installed" --> UR[Legacy user registry]
  BS -- "Acquisition Offer redeemed" --> OFFER[Customer offer service]
  NBS[Netbox side, outside the snapshot] -- "Netbox-side signal" --> BS
  BS -- "Wi-Fi name and password" --> RS[Netbox remote service]
  TAS -- "does this happy code match?" --> BS
  TAS -- "bind, installation signal" --> ACO[Asset Custody OS]
  TAS -- "installation confirmed, install failed" --> CL
  CL -- "connection activated" --> CAEO[Customer Access Entitlement OS]
  CL -- "connection activated, deactivated" --> DA
  CL -- "closure, connection deactivated" --> BS
  CL -- "deactivation, retry" --> TAS
  TAS -- "install outcome" --> QO[Quality OS]
  TAS -- "install verification" --> RA[Recharge automation]
  RA -- "install seed" --> RV[Renewal Validator]
  TAS -- "install seed, when its verification switch is off" --> RV
  RV -- "ISP renewal confirmed, first window" --> COMP[Compensation OS]
  BS -- "installed stage" --> IVR
  BS -- "refund requests" --> PAY
  HUB -- "booking detail" --> BS
  HUB -- "installation journey" --> GW
  HUB -- "feed items" --> ATT
  HUB -- "install photos" --> TAS
  HUB -- "customer chat" --> MO
```

## 4. Journey

```mermaid
flowchart TD
  START([Connection request sent by booking-fee-to-address]) --> J1[1 The connection request reaches the CSP side]
  J1 -->|outside every zone or lost| WAIT([Waits for the 14-day cap in booking-fee-to-address])
  J1 --> J2[2 Allocation to a CSP]
  J2 -->|decline or window passes| J2
  J2 -->|no CSP findable| J7
  J2 -->|date on the task| J4[4 Technician named and arrival]
  J2 -.->|no date yet, or legacy group| J3[3 The install date after the request]
  J3 -.-> J4
  J4 -.->|CSP moves the date, or a breach| J3
  J4 -->|CSP reports it cannot, or the deadline passes| J7
  J4 --> J5[5 On-site setup and the install-day payment]
  J5 -->|unpaid, deadline or report| J7
  J5 --> J6[6 Task completion handshake]
  J6 -->|three wrong codes| STUCK([Install stuck])
  J6 -->|Netbox read as unbound| EXP([Connection ends at request expiry, no refund])
  J6 --> DONE([Install task completed, connection active, Installation ISP Renewal Payout chain started])
  J6 -.->|auto-verify after 24 hours| DONE
  J7[7 Failure, cancellation and the deposit refund] -->|tries left| J2
  J7 --> CLOSED([Booking closed, refunds asked])
  CANCEL([Customer or booking service cancels, any step]) -.-> J7
  DONE --> NEXT([First plan: recharge-to-isp-renewal; Installation ISP Renewal Payout: earnings; internet problems: service-task-to-resolution])
```

Solid lines are the path a live-group booking takes; dashed lines are the date branches, the legacy groups and
cancels.

## 5. Problem router

| If the problem is about… | Actor section | Lifecycle | Read steps |
|---|---|---|---|
| Paid, sent "booking confirmed", and no CSP ever came | [Customer](01-actions.md#customer) | Connection, Allocation, Customer booking state | 1, 2, 7 |
| A CSP got the booking but nobody named a Technician; it moved to another CSP | [CSP owner](01-actions.md#csp-owner) | Allocation, Install task | 2, 4 |
| CSPs keep declining, or bookings bounce between CSPs | [CSP owner](01-actions.md#csp-owner) | Allocation, Install task | 2, 7 |
| The customer and the CSP hold different install dates | [Customer](01-actions.md#customer) | Install task, Booking status | 3, 4 |
| The customer was told the wrong Technician, or no Technician | [Customer](01-actions.md#customer) | Booking status, Install task | 4 |
| Older bookings: a proposed date nobody confirmed; IVR calls; callbacks | [Customer](01-actions.md#customer) | Slot confirmation call, Slot callback request, Install task | 3 |
| Technician late, or the day passed with no one | [Technician](01-actions.md#technician) | Install task, Booking status | 4, 3 |
| Customer paid on install day but the Technician's screen still waits | [Technician](01-actions.md#technician) | Install deposit, Booking payment status | 5 |
| Wrong deposit or install-day amount shown, charged or refunded | [Customer](01-actions.md#customer) | Booking payment status, Install deposit | 5, 7 |
| The happy code: not received, rejected, locked out, or anyone could pass it | [Technician](01-actions.md#technician) | Install task, Customer booking state | 6, 5 |
| One system says installed, another says pending, cancelled or ended | [Wiom CX team](01-actions.md#wiom-cx-team) | Install task, Connection, Customer booking state | 6, 7 |
| A new customer reads blocked, or has no customer entitlement, right after install | [Customer](01-actions.md#customer) | Customer access | 6, 5 |
| CSP not paid for an install, or paid the wrong amount | [CSP owner](01-actions.md#csp-owner) | Install task verification, Install task | 6 |
| Netbox shows at two homes, or the first plan doubled | [Technician](01-actions.md#technician) | Netbox custody | 5, 6 |
| A failed or cancelled install: refund missing, doubled or partial, or the Wiom CX team cannot see it | [Customer](01-actions.md#customer); [Wiom CX team](01-actions.md#wiom-cx-team) | Booking payment status, Booking status | 7, 5 |
| A CSP was told Wiom would call the customer, and nobody did; or told its quality would drop | [CSP owner](01-actions.md#csp-owner) | Install task | 7, 2 |
| The CSP or Technician was not told of a new booking, a cancel, a date or today's installs; bell items cleared or pushed by hand | [CSP owner](01-actions.md#csp-owner); [Technician](01-actions.md#technician); [Wiom staff (team UNKNOWN)](01-actions.md#wiom-staff-team-unknown) | Install task | 2, 4, 7 |
| An Admin or the owner doing the install themself | [Admin](01-actions.md#admin) | Install task | 4, 5 |
| A customer's own history: what they were told about the CSP, date and Technician | [Customer](01-actions.md#customer) | Customer booking state, Booking install marker | 4, 3 |
| A CSP's own past installs, or a Technician's tasks | [CSP owner](01-actions.md#csp-owner); [Technician](01-actions.md#technician) | Install task, Install task status | 2, 6 |
| Where a booking's or install's history is | [Wiom CX team](01-actions.md#wiom-cx-team) | Booking status, Install task, Connection, Allocation, Netbox custody | 2, 7 |

## 6. Entities and their states

States, transitions and measures: [02-lifecycles.md](02-lifecycles.md).

| Entity | Status fields (owning system) | Steps |
|---|---|---|
| Booking | [Booking status](02-lifecycles.md#booking) · Booking payment status · Customer booking state · Booking install marker · Booking refund timer (booking service) | 1 to 7 |
| Slot confirmation call | [Slot confirmation call](02-lifecycles.md#slot-confirmation-call) (booking service) | 3, 4, 5, 7 |
| Slot callback request | [Slot callback request](02-lifecycles.md#slot-callback-request) (booking service) | 3, 7 |
| Connection | [Connection](02-lifecycles.md#connection) (Connection Lifecycle OS) | 1 to 7 |
| Allocation | [Allocation](02-lifecycles.md#allocation) (Demand Allocation OS) | 1, 2, 6, 7 |
| Install task | [Install task](02-lifecycles.md#install-task) · Install task status · Install deposit · Install badge · Install task verification (TAS) | 2 to 7 |
| Netbox | [Netbox custody](02-lifecycles.md#netbox) (Asset Custody OS) | 5, 6 |
| Customer access record | [Customer access](02-lifecycles.md#customer-access-record) · Connection copy (Customer Access Entitlement OS) | 6 |

## 7. What drives behaviour

1. **Naming a Technician is the acceptance.** With the acceptance rollout off (code default), a dated task waits for a
   Technician and only the CSP's first act accepts it; the acceptance window runs at any hour until then. A decline is
   permanent for that connection. See [step 2](steps/02-csp-allocation.md).
2. **Two copies of progress, joined by one-way messages.** The booking service and the CSP platform each keep their
   own status, date and Technician; each side sends once, logs failures, and nothing reconciles. See
   [step 1](steps/01-connection-request.md).
3. **The booking service accepts the CSP side's date and Technician only once.** TAS drops a re-picked date; in the
   booking's record, a CSP date change and an automatic re-date are never stored, and a changed Technician is refused
   unless a no-arrival breach came first, so the customer's messages run on stale facts. See
   [step 3](steps/03-install-date.md) and [step 4](steps/04-technician-and-arrival.md).
4. **The booking group sets the install-day money.** Group I3 pays a customer security deposit, the
   J4 and J5 groups their first plan, group J3 nothing; TAS stamps only the last as paid. See
   [step 5](steps/05-on-site-setup.md).
5. **Money before setup, paid in the customer app.** The Technician collects no cash and cannot set up until TAS hears
   the payment landed; a payment before the CSP's first act is dropped. See [step 5](steps/05-on-site-setup.md).
6. **The task completion handshake is weak, and "complete" means something different in every system.** The happy code
   is 4 digits and never changes; the booking side's check has no try limit and passes any code after its own 24-hour
   auto-verify; through the apps, three wrong codes lock the install for good. See
   [step 6](steps/06-handshake-and-completion.md).
7. **The Installation ISP Renewal Payout waits on the CSP's own ISP renewal.** For CSPs on the verification list it
   waits for a photo of the CSP's ISP renewal and a person's acceptance, with no timer. See
   [step 6](steps/06-handshake-and-completion.md).
8. **Refunds of install-day money have many doors and no ledger.** Every closure path refunds again; Connection
   Lifecycle OS can close one booking twice; deposit refunds are recorded but not always sent. See
   [step 7](steps/07-failure-and-cancellation.md).
9. **Timers act on stale pictures.** The booking service's delay and breach messages read its own fields, which do not
   see a named Technician or a moved date. See [step 2](steps/02-csp-allocation.md) and
   [step 3](steps/03-install-date.md).
10. **Information gaps.** Nothing tells the customer that a CSP dropped out or the Technician changed; nothing tells
    the CSP that naming a Technician is the acceptance, that letting the window pass bars it from that connection (the
    card says only that it will be removed), or what the customer pays; the CSP's exit screens promise customer
    outreach nobody makes, and a quality fall the scoring does not make; the CSP card's colour comes from the
    CSP gateway. TAS already emits new-task, cancel, date, Technician-assigned and install-day events to the push
    provider; which become pushes is campaign config outside the code. Details: [01-actions.md](01-actions.md).

## 8. Hand-offs with other workflows

`booking-fee-to-address`, `netbox-recovery`, `recharge-to-isp-renewal` and `service-task-to-resolution` have folders;
other rows name inventory slugs.

| Direction | Other workflow | What crosses | Record and owner | Step |
|---|---|---|---|---|
| In | `booking-fee-to-address` | The connection request after the address: the booking with its group, deposit amount, date (if picked), address, location and ranked CSP list; Customer booking state: AWAITING_CSP_ACTION | Booking (booking service); Connection (Connection Lifecycle OS) | 1 |
| In | `booking-fee-to-address` | A date the customer picks after the request reaches TAS as slot confirmed | Booking (booking service); Install task (TAS) | 3 |
| Out | `booking-fee-to-address` | Every cancellation after the request (the customer's cancel, the 14-day cap, closures) refunds the booking fee there; this folder refunds the deposit and installation payment | Booking payment status (booking service) | 7 |
| In | `booking-fee-to-address` | The customer's cancel, the 14-day cap, and the day-5 auto-close after a late booking payment end the connection and the install task, even mid-install | Connection; Install task; Customer booking state (booking service) | 7 |
| In | `csp-exit-journey`, `platform-initiated-exit` | A CSP-wide deactivation ends the exiting CSP's open installs; the booking service is not told and the booking waits for the 14-day cap | Connection (Connection Lifecycle OS); Install task (TAS) | 7 |
| Shared | `lead-allocation`, `install-slot-scheduling`, `install-task-lifecycle` | This workflow's allocation, date and install task, under their inventory names | Allocation (Demand Allocation OS); Install task (TAS) | 2, 3, 4 |
| Shared | `install-execution-wizard`, `technician-job-execution` (install part), `fpn-overlay` | The on-site steps in both apps; the FPN in both apps | Install task (TAS) | 2, 4, 5, 6 |
| Shared | `install-security-fee-payment` | The install-day payment: the customer security deposit, or the J4 and J5 groups' first plan | Booking payment status (booking service); Install deposit (TAS) | 5 |
| Out | `recharge-to-isp-renewal` | Refunds: this folder owns refunding the install-day payment, including the J4 and J5 groups' first plan when an install fails or is cancelled (owner ruling, 2026-10-10); `recharge-to-isp-renewal` owns every later plan refund and links here for this one. Group J3's booking payment is its first plan, refunded with the booking fee in `booking-fee-to-address` | Booking payment status (booking service) | 7 |
| Shared | `install-decline-exit` | Decline, failure report, reroute and closure | Install task; Connection; Allocation | 2, 7 |
| Out | `recharge-to-isp-renewal` | The first plan (paid at booking, paid on install day, or, for group I3, free: the Acquisition Offer, given as extra internet days) activated at the speed test, and the after-install chat's plan-status answers; the first plan's recharge confirmation reaches Customer Access Entitlement OS before the access record exists and is dropped (ISS-RECHARGE-12); the Customer access record created blocked at the task completion handshake; the Renewal Validator's first ISP renewal window | Plan (customer backend); Customer access (Customer Access Entitlement OS); first ISP renewal window (Renewal Validator) | 5, 6 |
| Out | `recharge-to-isp-renewal` | For CSPs on the verification list, the Installation ISP Renewal Payout waits for a photo of the CSP's ISP renewal and the Wiom Ops team's acceptance; no timer releases it | Install verification and Proof review (recharge automation); Install task verification (TAS copy) | 6 |
| Out | earnings (no slug confirmed; no folder) | The Installation ISP Renewal Payout, triggered at the task completion handshake; its verification and release; the rating and optical-power check, which nothing reads | Compensation OS entry; Install verification (recharge automation) | 6 |
| Out | `netbox-recovery` | The bound and deployed Netbox; the deposit amount copied to the customer record, refunded at exit; a bind that cancels a pickup | Netbox custody (Asset Custody OS); customer record (customer backend) | 5, 6 |
| Out | Quality (no slug) | The install's final outcome with its on-time flag, and no-shows after the install deadline | Install outcome (Quality OS) | 6, 7 |
| Out | `service-task-to-resolution` | After install, "net not working" in chat starts the service-request intake; when the customer-status lookup fails the chat sends no reply. Per `service-task-to-resolution`, installation defects exist as a class with a 24-hour deadline, but no title maps to it today | Legacy service record (legacy tickets service); chat session (booking service) | 6 |
| Out | Welcome journey (no slug; no folder) | The day-3, 7 and 25 events, which send nothing today; a staff welcome-call entry in IVR | Customer backend timers; IVR | 6 |

## 9. Unknowns, and where reality may differ

Two older systems still run beside the new ones: the legacy payment service (code not in the snapshot), which takes
every payment and refund, and the Netbox remote service, which receives the Wi-Fi credentials. Several key settings
live in parameter stores the repos do not show. The CSP app was read at its `development` snapshot; production builds
from `master`.

| Unknown | What it would change | Who or what settles it |
|---|---|---|
| The live acceptance rollout mode and pilot list, the CSP app's booking-decision flag, the acceptance window, the install deadline and install tries | When a CSP must act, which screens it sees, and when bookings move or end; the flag on for a CSP outside the rollout stops it taking customer-dated bookings | TAS and Demand Allocation OS parameter stores; CSP app remote config |
| The live groups' shares (the app's code default sends every new booking to J5N) | Which install-day money model most customers run | Customer app remote config; booking data by group |
| Whether the legacy payment service refuses duplicate refunds, and which message it sends for an on-site payment | Whether the double-refund hazards cost money; whether on-site payments reach TAS | Legacy payment service code and records |
| How many installs complete by the 24-hour auto-verify | How often the task completion handshake is skipped | Booking data |
| Which CSPs are on the verification list in prod | Whose Installation ISP Renewal Payout waits for an ISP renewal photo | Recharge automation settings |
| How many requests are refused or lost before any CSP sees them | The size of the silent-wait problem | Booking data joined to Connection Lifecycle OS |
| Installation ISP Renewal Payout rate in prod | What the CSP earns per install | Compensation OS settings |
| Whether anything acts on Customer access: CAEO_STATE_BLOCKED for a new customer | Whether new customers lose internet after install | Platform subscriptions; Netbox-side services |
| The words of the chat messages and the IVR calls | What the customer is told at each step | Message orchestrator templates (edited in Wiom Hub); the IVR provider's flow |
| Quality OS's no-show go-live setting, and its counted reasons | Whether an install deadline miss, or an "unreachable" exit, counts against the CSP | Quality OS settings and its reason table |
| Which of the CSP notification service's events the push provider turns into pushes, and their words | Whether the CSP and Technician hear of cancels, dates, assignment, today's installs and the Installation ISP Renewal Payout credit | Push provider campaigns |
| Whether the Netbox-side signal can arrive after the task completion handshake | Whether the booking service cancels and refunds an installed customer at the request expiry | The Netbox remote service's code; booking data |
| Whether a cancel is reachable once the booking service arms the 24-hour auto-verify | Whether the booking service completes a refunded booking and redeems its Acquisition Offer | Chat templates' cancel buttons; callers of the Wiom-side cancel routes |
