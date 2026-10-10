# Step 4 · Technician named and arrival

Workflow step 4 of 7 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** Install task: AWAITING_TECHNICIAN_ASSIGNMENT with a date on the task; Booking status:
CUSTOMER_SLOT_CONFIRMED ([step 2](02-csp-allocation.md); [step 3](03-install-date.md) for dates set later). On the
main path the allocation is still ASSIGNED and the acceptance window is running.

| Exit | Install task (TAS) | Booking status | Next |
|---|---|---|---|
| Technician arrived | ARRIVED_AT_SITE | INSTALLATION_ROHIT_ARRIVED | [step 5](05-on-site-setup.md) |
| CSP reports it cannot be done | INSTALLATION_REPORTED_FAILED | unchanged | [step 7](07-failure-and-cancellation.md) |
| Install deadline passes | CANCELLED_BY_UPSTREAM | unchanged | step 7, then step 2 |
| Customer cancels | CANCELLED_BY_CUSTOMER | BOOKING_CANCELLED | step 7 |

**Feeds it:** the task and its date; the CSP's active members.

**Owners of the truth here.** TAS owns who is named and the arrival. The booking service keeps its own status copy,
fed by TAS's messages, and it alone tells the customer who is coming.

## 2. Flow

```mermaid
sequenceDiagram
    participant CSP as CSP or Admin
    participant APP as CSP app
    participant GW as CSP gateway
    participant TAS
    participant DA as Demand Allocation OS
    participant BS as Booking service
    participant CU as Customer
    participant TAPP as Technician's app
    CSP->>APP: CSP app: assign or change the Technician
    APP->>GW: assign (the gateway checks the member belongs to the CSP)
    GW->>TAS: assign
    TAS->>TAS: Install task: AWAITING_TECHNICIAN_ASSIGNMENT → TECHNICIAN_ASSIGNED
    TAS->>DA: Technician assigned
    DA->>DA: Allocation: ASSIGNED → ACCEPTED (the booking is now accepted)
    TAS->>BS: Technician assigned, with name, number and date
    BS->>BS: Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED
    BS->>CU: chat message naming the Technician; masked-calling link set up
    TAS->>TAPP: the task appears for the named Technician
    TAPP->>TAS: Technician's app: confirm arrival
    TAS->>TAS: Install task: TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE
    TAS->>BS: arrived
    BS->>BS: Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED
    BS->>BS: Slot confirmation call: ACTIVE → CANCELLED
    BS->>CU: Technician arrived message (with the naming ask for the plan-at-booking group)
    opt end of the date with no arrival
        BS->>BS: Booking status: INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED
        BS->>CU: breach message with the original date and the Technician's name and number
    end
```

Actions:
1. The CSP (owner or Admin) names a Technician or themself ([01-actions.md](../01-actions.md#csp-owner)). TAS moves
   Install task: AWAITING_TECHNICIAN_ASSIGNMENT → TECHNICIAN_ASSIGNED. On the main path this is the CSP's first act,
   so Demand Allocation OS accepts the allocation and Connection Lifecycle OS moves Connection: REQUESTED →
   PENDING_INSTALL. The booking service moves Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED and
   tells the customer who is coming.
2. The Technician sees the task on their home feed. TAS's Technician-assigned event goes through the notification
   service to the named person, unless they named themself; the Technician's app shows such a push as a plain
   notification (whether it is sent is campaign config, UNKNOWN). The Technician can call the customer, masked when the
   IVR flag is on ([01-actions.md](../01-actions.md#technician)).
3. At the home the Technician confirms arrival → [step 5](05-on-site-setup.md).

Business branches:
- **The owner does it.** A self-named owner or Admin runs the same steps in the CSP app; the on-site steps show only
  to the person named.
- **The CSP changes the Technician**, at any point up to the final state, including mid-install; TAS keeps the
  state. The sheet opens with the person tapping pre-selected. The booking service refuses the second naming while
  Booking status reads INSTALLATION_ROHIT_ASSIGNED or later, so the customer is never told: the chat and the
  masked-calling link keep the first Technician, and no new breach timer is armed. Only after a no-arrival breach has
  moved the status down does a change get through.
- **A new CSP after a failure.** The reroute's new task gets a new Technician the same way, and the booking service
  refuses it for the same reason; the customer still holds the failed CSP's Technician.
- **The date passes with no Technician** (Booking status: CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED) or
  **with no arrival** (Booking status: INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED): at 21:00 the
  customer gets a breach message that repeats the original date; for no arrival it also carries the Technician's name
  and number and hides the cancel popup. Nobody sets a new date or tells the CSP; the CSP's card turns red. A re-pick
  offered in chat after the breach splits the record ([step 3](03-install-date.md)).
- **The CSP reports it cannot be done** → [step 7](07-failure-and-cancellation.md); the connection reroutes while
  tries remain.
- **The install deadline passes** before the connection-info step → TAS cancels the task and reports a failure →
  step 7. After a Technician was named, Quality OS counts it against the CSP as a no-show once its
  go-live setting has passed (prod value UNKNOWN).

## 3. Rules, timers and money

- **Accepting by naming.** For CSPs outside the acceptance rollout, naming a Technician is what accepts a dated
  booking: Allocation: ASSIGNED → ACCEPTED and Connection: REQUESTED → PENDING_INSTALL happen here, and a decline
  turns into a failure report from now on.
- **Who can be named.** Any active member of the CSP; the CSP gateway checks the member belongs to the CSP only when
  the caller's token names a CSP, and TAS does not check it.
- **Badges and the red card.** One hour with no Technician raises Install badge: NORMAL → URGENT (amber, code
  default). Red is not a TAS value: the CSP gateway shows a card red when the badge still reads NORMAL and the end of
  the date has passed; a card already amber stays amber. The red shows only in the CSP app; the Technician's app never
  colours a late task red, and its only red install banner is for a task the CSP reported failed. What each card shows:
  [01-actions.md](../01-actions.md#csp-owner) and [01-actions.md](../01-actions.md#technician).
- **Calling.** Masked through IVR when the app's flag is on (code default on) and a calling code exists; otherwise
  the gateway hands over the real number.
- **The install-day reminder.** Each day TAS counts every CSP's installs dated today, from the date confirmed to the
  Handshake, and each named Technician's, and sends the counts to the notification service for the owner, Admins and
  each Technician (9 in the morning per a configuration comment; the schedule lives outside the code; campaign
  UNKNOWN).
- **Arrival** is the Technician's word; nothing checks location. Both apps move on even if TAS refused it.
- **Money.** None moves. No screen shows the Technician a per-install amount; the Technician's app arrival page says
  the customer pays only a ₹300 security fee, whatever the group.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Assignment badge timer | 1 hour (code default) | Engineering | When the CSP's card turns amber |
| Masked calling | CSP app and the Technician's app remote flag, code default on | Engineering | Whether numbers are hidden |
| Install deadline | 72 hours after the end of the date (code default) | Engineering | When a stalled install is taken away |
| Breach timers | end of working hours, 21:00 India time (code default) | Engineering | When the customer hears of a missed day |
| Booking service's naming guard | refuses a second naming once Booking status reads INSTALLATION_ROHIT_ASSIGNED | Engineering | Whether the customer learns of a changed Technician |

## 5. Upstream, downstream and interfaces

- **Feeds it:** the date from steps 2 and 3.
- **Why it exists:** one named person is accountable on the day, and on the main path naming is the acceptance.
- **Depends on it:** step 5's on-site work; Quality OS's on-time outcome and no-show count; the arrival message that
  marks the plan-at-booking group paid ([step 5](05-on-site-setup.md)).
- **Systems touched:** CSP app, Technician's app, CSP gateway, TAS, Demand Allocation OS, Connection Lifecycle OS,
  booking service, IVR (the masked-calling link), notification service and push provider (the Technician-assigned
  event and the install-day reminder).
- **Other workflows:** `technician-job-execution` (the Technician's app), `task-delegation`.

## 6. Design hazards

- ISS-INSTALL-05 · a re-pick after a breach moves the booking's date and resets its status while TAS keeps the old
  date · must not tell the customer a date the Technician does not hold.
- ISS-INSTALL-03 · TAS does not check that the named Technician belongs to the CSP, and the shared permission check
  passes any token · must not rely on the named Technician as proof of who did the work.
- ISS-INSTALL-04 · the Technician-assigned and arrival messages write over a cancelled booking · must not read these
  booking statuses as a live install.

## 7. Unknowns

- How often CSPs name themselves rather than a Technician, and how often they change the Technician. Settles: TAS
  data.
- Whether customers use the masked number to reach the Technician. Settles: IVR call records.
