# Step 3 · Allocation to a CSP

Workflow step 3 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Connection: REQUESTED and Allocation: UNASSIGNED ([step 2](02-address-and-request.md)).

| Exit | Allocation (Demand Allocation OS) | Install task (TAS) | Connection | Next |
|---|---|---|---|---|
| Customer's date on file (every live group) | ASSIGNED until the CSP names a Technician, then ACCEPTED | AWAITING_TECHNICIAN_ASSIGNMENT | REQUESTED, then PENDING_INSTALL | step 5 |
| No date on file (legacy groups; a live booking whose address came first) | ASSIGNED, then ACCEPTED at the CSP's first act | AWAITING_SLOT_PROPOSAL | REQUESTED, then PENDING_INSTALL | step 4 (legacy) or the customer's date (live) |
| CSP declined or let the window pass | UNASSIGNED, then ASSIGNED to another CSP | DECLINED or CANCELLED_BY_UPSTREAM | REQUESTED | step 3 again |
| No CSP found | UNASSIGNED | none | REQUESTED | step 8 (closure and refund) |

For CSPs in the acceptance rollout (default off), the install task first waits at AWAITING_CSP_ACCEPTANCE and the
CSP's accept picks one of the two first rows.

**Feeds it:** the connection and its ranked CSP list from step 2; the booking record, which TAS reads when it
creates the task.

**Owners of the truth here.** Demand Allocation OS owns which CSP is offered the connection. TAS owns the install
task. Connection Lifecycle OS owns the connection.

## 2. Flow

```mermaid
sequenceDiagram
    participant DA as Demand Allocation OS
    participant TAS
    participant BS as Booking service
    participant APP as CSP app
    participant CSP as CSP or Admin
    participant CL as Connection Lifecycle OS
    DA->>DA: Allocation: UNASSIGNED → ASSIGNED, acceptance window armed
    DA->>TAS: allocation assigned
    TAS->>BS: read the booking: address, name, group, deposit amount, date
    alt customer's date on file, CSP not in the rollout
        TAS->>TAS: Install task: (new) → AWAITING_TECHNICIAN_ASSIGNMENT
    else no date, CSP not in the rollout
        TAS->>TAS: Install task: (new) → AWAITING_SLOT_PROPOSAL
    else CSP in the acceptance rollout
        TAS->>TAS: Install task: (new) → AWAITING_CSP_ACCEPTANCE
    end
    TAS->>APP: full-page push and home-feed card
    CSP->>APP: CSP app: open a new booking
    alt CSP acts: names a Technician, proposes a date or accepts
        APP->>TAS: CSP app: assign or change the Technician (step 5)
        TAS->>DA: Technician assigned
        DA->>DA: Allocation: ASSIGNED → ACCEPTED
        DA->>CL: allocation accepted
        CL->>CL: Connection: REQUESTED → PENDING_INSTALL
    else CSP declines
        APP->>TAS: CSP app: decline or report it cannot be done
        TAS->>TAS: Install task: AWAITING_TECHNICIAN_ASSIGNMENT → DECLINED
        TAS->>DA: declined
        DA->>DA: Allocation: ASSIGNED → UNASSIGNED, refusal and cooldown, reroute
        TAS->>BS: task cancelled, further attempts expected
    else acceptance window passes
        DA->>TAS: acceptance timeout
        TAS->>TAS: Install task: AWAITING_TECHNICIAN_ASSIGNMENT → CANCELLED_BY_UPSTREAM
        TAS->>DA: cancelled upstream
        DA->>DA: Allocation: ASSIGNED → UNASSIGNED, reroute
    end
```

Actions:
1. Demand Allocation OS picks a CSP from the booking's ranked list and moves Allocation: UNASSIGNED → ASSIGNED. The
   acceptance window starts.
2. TAS reads the booking and creates the install task. With the customer's date on file (the main path), it starts at
   AWAITING_TECHNICIAN_ASSIGNMENT, with the install deadline anchored on that date.
3. The CSP sees a full-page push and a home-feed card ([01-actions.md](../01-actions.md#csp-owner)).
4. The CSP's first act accepts the booking: naming a Technician ([step 5](05-technician-and-arrival.md)) on the main
   path. It moves Allocation: ASSIGNED → ACCEPTED and Connection: REQUESTED → PENDING_INSTALL.

Business branches:
- **No date on file.** The task starts at AWAITING_SLOT_PROPOSAL. For a legacy booking the CSP proposes a date
  ([step 4](04-slot.md)). For a live booking whose address came before its date, the customer's date moves Install
  task: AWAITING_SLOT_PROPOSAL → SLOT_CONFIRMED_BY_CUSTOMER when they pick it. If the CSP proposes a date first, TAS
  moves the task to AWAITING_CUSTOMER_SLOT_CONFIRMATION but the booking service ignores the proposal (the booking
  already reads CUSTOMER_SLOT_CONFIRMED): the customer gets no card, no IVR call and no breach timer, and the task
  waits for the install deadline unless the customer picks a date on their own.
- **CSP in the acceptance rollout.** The task waits at AWAITING_CSP_ACCEPTANCE; CSP app: accept the booking moves it
  to AWAITING_TECHNICIAN_ASSIGNMENT (date on file) or AWAITING_SLOT_PROPOSAL (none).
- **CSP declines** (before acceptance every "cannot do it" is a decline) → Install task: → DECLINED, Allocation:
  ASSIGNED → UNASSIGNED with a permanent refusal for this connection and a cooldown, and a reroute to the next CSP.
- **Acceptance window passes** → Install task: → CANCELLED_BY_UPSTREAM and a reroute. On the main path the CSP must
  name a Technician within the window, since nothing else accepts.
- **No CSP can be found** after the routing-failure limit → Connection Lifecycle OS closes the booking as "no CSP
  findable"; the booking service cancels with a full refund → [step 8](08-cancellation-and-refund.md).
- **Reroute after an install failure** comes back here from step 8 with Allocation: ACCEPTED → UNASSIGNED.
- **The customer waits.** At 48 hours the booking service sends a delay message (Customer booking state:
  AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED); legacy standard bookings also move Booking status: G2_TRIGGERED →
  ZERO_PARTNER_INTEREST.

## 3. Rules, timers and money

- **Routing order.** The booking's ranked CSP list, then zone, permanent refusals, Demand Exposure Band, cooldown,
  the same-connection limit, quality tier, distance and utilisation. Conditions:
  [02-lifecycles.md](../02-lifecycles.md#allocation).
- **The acceptance window** runs at any hour; working-hours gating is off (code default). Values:
  [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Two kinds of CSP.** The acceptance rollout is a TAS setting per CSP (off, pilot, all; default off). The CSP app
  shows its accept and decline screens whenever a task reads AWAITING_CSP_ACCEPTANCE. A separate CSP app remote flag
  (default off) adds a date screen after acceptance and blocks naming a Technician before acceptance on
  customer-dated bookings.
- **The booking read at creation** decides the task's first state and its install-day payment posture, and stores
  the address line. If the booking service does not answer, TAS falls back to the default deposit and no date.
- **The install detail also reads the booking live,** on every open: the current address fields, map pin, landmark
  and the customer's voice note on directions. So what the customer recorded reaches every CSP and Technician, on any
  task. The Technician's app builds the address line from the stored copy and uses the live fields only when that is
  empty, so a changed address can show a new pin under an old line.
- **A decline is permanent** for that connection and CSP; the same-connection limit stops a re-offer.
- **What the CSP is told.** The area, address, landmark, voice note and date; a payout line per connection only behind a remote flag
  (default off), with a ₹750 fallback; nothing about the customer's group or what the customer pays.
- **What the customer is told.** Nothing from the CSP side until a Technician is named; delay messages from the
  booking service's own clock, which cannot see CSP work.
- **Money.** None moves.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Acceptance window; working-hours gating | [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks); gating off (code default) | Engineering | How long a CSP holds an offer |
| Acceptance rollout mode | off, pilot, all (default off; prod UNKNOWN) | Engineering | Whether accepting is an explicit act |
| CSP app booking flag | remote flag, default off | Engineering | Date screen after acceptance; assignment blocked before it |
| Decline cooldown; same-connection limit; routing failure limit | [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks) | Engineering | How fast a booking finds the next CSP, and when it gives up |
| Zero-action window | 48 hours (code default) | Engineering | When the customer hears of a delay |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 2's connection, ranked list and booking record; enforcement and exit decisions that bar CSPs
  (other workflows).
- **Why it exists:** a booking needs one accountable CSP before a Technician.
- **Depends on it:** step 5 (main path) and step 4 (no date); the CSP's Demand Exposure Band and decline record
  (`lead-allocation`).
- **Systems touched:** Demand Allocation OS, TAS, booking service (the read at creation), CSP app, attention
  framework (feed and pushes), Connection Lifecycle OS.
- **Precedent.** Pickup and service tasks reach the CSP the same way through TAS and the attention framework.

## 6. Design hazards

- ISS-BOOKING-06 · Demand Allocation OS's manual accept and decline ignore which CSP calls · must not read an
  allocation decline as the CSP's own act.
- ISS-BOOKING-08 · TAS's commands check almost nothing about the caller · must not count TAS permissions as access
  control.

## 7. Unknowns

- The live acceptance rollout mode, the CSP app flag, and the acceptance window in prod. Settles: the parameter store
  and remote config.
- How often bookings end as "no CSP findable", and how long the customer waited. Settles: Connection Lifecycle OS
  closure data.
