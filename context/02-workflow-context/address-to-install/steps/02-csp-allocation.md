# Step 2 · Allocation to a CSP

Workflow step 2 of 7 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** Connection: REQUESTED and Allocation: UNASSIGNED ([step 1](01-connection-request.md)), or Allocation:
ACCEPTED → UNASSIGNED after an install failure ([step 7](07-failure-and-cancellation.md)).

| Exit | Allocation | Install task (TAS) | Connection | Next |
|---|---|---|---|---|
| Customer's date on the booking (live groups) | ASSIGNED until the CSP names a Technician, then ACCEPTED | AWAITING_TECHNICIAN_ASSIGNMENT | REQUESTED, then PENDING_INSTALL | [step 4](04-technician-and-arrival.md) |
| No date on the booking | ASSIGNED, then ACCEPTED at the CSP's first act | AWAITING_SLOT_PROPOSAL | REQUESTED, then PENDING_INSTALL | [step 3](03-install-date.md) |
| CSP declined or let the window pass | UNASSIGNED, then ASSIGNED to another CSP | DECLINED or CANCELLED_BY_UPSTREAM | REQUESTED | step 2 again |
| No CSP found after the routing limit | UNASSIGNED | none open | REQUESTED | [step 7](07-failure-and-cancellation.md) (closure and refund) |

For CSPs in the acceptance rollout (code default off) the install task first waits at AWAITING_CSP_ACCEPTANCE, and the
CSP's accept picks one of the first two rows.

**Feeds it:** the connection and ranked list from step 1; the booking, which TAS reads when it creates the task.

**Owners of the truth here.** Demand Allocation OS owns which CSP the connection is offered to. TAS owns the install
task. Connection Lifecycle OS owns the connection.

## 2. Flow

```mermaid
sequenceDiagram
    participant DA as Demand Allocation OS
    participant TAS
    participant BS as Booking service
    participant CSPAPP as CSP app
    participant CSP as CSP or Admin
    participant CL as Connection Lifecycle OS
    DA->>DA: Allocation: UNASSIGNED → ASSIGNED, acceptance window armed
    DA->>TAS: allocation assigned
    TAS->>BS: read the booking: name, address, group, deposit amount, date
    alt date on the booking, CSP not in the rollout
        TAS->>TAS: Install task: (new) → AWAITING_TECHNICIAN_ASSIGNMENT
    else no date, CSP not in the rollout
        TAS->>TAS: Install task: (new) → AWAITING_SLOT_PROPOSAL
    else CSP in the acceptance rollout
        TAS->>TAS: Install task: (new) → AWAITING_CSP_ACCEPTANCE
    end
    TAS->>CSPAPP: new-task event via the notification service and push provider (full-page push); home-feed card
    CSP->>CSPAPP: CSP app: open a new booking
    alt CSP acts: names a Technician, proposes a date, or accepts
        CSPAPP->>TAS: CSP app: assign or change the Technician (step 4)
        TAS->>DA: Technician assigned
        DA->>DA: Allocation: ASSIGNED → ACCEPTED
        DA->>CL: allocation accepted
        CL->>CL: Connection: REQUESTED → PENDING_INSTALL
    else CSP declines
        CSPAPP->>TAS: CSP app: decline or report it cannot be done
        TAS->>TAS: Install task: AWAITING_TECHNICIAN_ASSIGNMENT → DECLINED
        TAS->>DA: declined
        DA->>DA: Allocation: ASSIGNED → UNASSIGNED, permanent refusal, reroute
        TAS->>BS: task cancelled, further attempts expected (logged only)
    else acceptance window passes
        DA->>TAS: acceptance timeout
        TAS->>TAS: Install task: AWAITING_TECHNICIAN_ASSIGNMENT → CANCELLED_BY_UPSTREAM
        TAS->>DA: cancelled upstream
        DA->>DA: Allocation: ASSIGNED → UNASSIGNED, reroute
    end
```

Actions:
1. Demand Allocation OS routes the connection and moves Allocation: UNASSIGNED → ASSIGNED. The acceptance window
   starts.
2. TAS reads the booking and creates the install task. With a date on the booking (the main path) it starts at
   AWAITING_TECHNICIAN_ASSIGNMENT and the install deadline anchors on that date.
3. TAS's new-task event goes through the notification service to the push provider for the owner, Manager Plus and
   Manager; the CSP app shows it as the full-page push. Whether the push provider sends it is campaign config
   (UNKNOWN). The CSP also sees a home-feed card ([01-actions.md](../01-actions.md#csp-owner)).
4. The CSP's first act accepts the booking: on the main path, naming a Technician
   ([step 4](04-technician-and-arrival.md)). It moves Allocation: ASSIGNED → ACCEPTED and Connection: REQUESTED →
   PENDING_INSTALL, and closes the window.

Business branches:
- **No date on the booking.** The task starts at AWAITING_SLOT_PROPOSAL. A legacy booking's CSP proposes a date; a
  live booking's own date moves the task on when it arrives ([step 3](03-install-date.md)).
- **CSP in the acceptance rollout.** The task waits at AWAITING_CSP_ACCEPTANCE; CSP app: accept the booking moves it
  to AWAITING_TECHNICIAN_ASSIGNMENT (date on file) or AWAITING_SLOT_PROPOSAL (none).
- **CSP declines.** Before acceptance every "cannot do it" is a decline: Install task: → DECLINED, a permanent refusal
  for this connection, a cooldown, and a reroute to the next CSP. The CSP app's exit always sends a failure report;
  TAS turns it into a decline before acceptance.
- **The acceptance window passes.** Install task: → CANCELLED_BY_UPSTREAM and a reroute; TAS's upstream-cancel event
  goes to the push provider for the owner and Admins. On the main path the CSP
  must name a Technician within the window, since nothing else accepts.
- **No CSP can be found** after the routing limit: TAS cancels any open task and Connection Lifecycle OS closes the
  booking ("no CSP findable") while the connection stays REQUESTED → [step 7](07-failure-and-cancellation.md).
- **Reroute after an install failure** comes back here with Allocation: ACCEPTED → UNASSIGNED; the new task carries
  over a deposit already paid on the connection.
- **The customer waits.** At 48 hours the booking service sends a delay message, if the 48 hours end between 09:00
  and 21:00 India time (Customer booking state:
  AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED); legacy bookings also move Booking status: G2_TRIGGERED →
  ZERO_PARTNER_INTEREST.

## 3. Rules, timers and money

- **Routing order.** The ranked list filters the zone's CSPs; the rest are filtered by permanent refusal, exposure
  band, cooldown and the same-connection limit, then sorted by quality tier and utilisation
  ([02-lifecycles.md](../02-lifecycles.md#allocation)).
- **The acceptance window** runs at any hour (working-hours gating off, code default); values in
  [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Two kinds of CSP.** The acceptance rollout is a TAS setting (off, pilot list, all; code default off), read again
  on every detail view, so a CSP's screens follow the current setting rather than how the task was made. The CSP
  app's booking-decision remote flag (code default off; global or a CSP list) adds the date screen after acceptance and
  blocks naming a Technician before acceptance on customer-dated bookings. The two must move together. For a CSP the
  flag covers and the rollout leaves out, TAS creates the task waiting for a Technician with no acceptance recorded,
  the app shows an empty booking screen, both assign paths answer "accept first", and no accept is possible, so every
  customer-dated booking leaves at the acceptance window.
- **The booking read at creation** decides the task's first state, its deposit amount and whether the deposit is
  stamped paid (the plan-at-booking group). If the booking service does not answer, TAS falls back to a ₹300 deposit
  and no date. TAS keeps the address it copied at creation, and the install detail also reads the booking again on
  every open; the apps mix the two. The map pin and the voice note are live in both apps, and the house line and the
  landmark type are live in the CSP app. The street number, the locality and the landmark name come from the creation
  copy: TAS looks for a landmark key that the booking's address never holds, so the CSP app falls back to the copy's
  street. The Technician's app takes the whole address line and landmark from the copy. So after the customer moves the
  address, both apps show a new pin beside the old landmark, street number and locality. Connection Lifecycle OS keeps
  its own copy, written only at creation (and by a migration tool).
- **A decline is permanent** for that connection and CSP, and so, in effect, is a timeout: both add to the
  same-connection count, whose limit of 1 (code default) bars the CSP from this connection for good; only a decline is
  also written as a permanent refusal. The CSP app's screens say bookings near this place will no longer be sent;
  Demand Allocation OS refuses only this connection. Quality OS only logs the decline-pattern signal for a decline or a
  timeout, and no other system receives it. Every decline, timeout and failure is written to an exit record with the
  zone, task and customer, and for a decline the app's reason and notes ([02-lifecycles.md](../02-lifecycles.md#allocation)).
- **What the CSP is told.** The area, address, landmark, voice note and date; a payout line only for CSPs in the
  dominance scheme; nothing about the customer's group or what the customer pays. TAS's new-task, upstream-cancel and
  slot-selected events reach the push provider for the owner and Admins; which become pushes, and their words, is
  campaign config ([01-actions.md](../01-actions.md#csp-owner)).
- **What the customer is told.** Nothing from the CSP side until a Technician is named; a delay message at 48 hours
  from the booking service's own clock, which cannot see a named Technician or a configured Netbox. The message goes
  only when the 48 hours end inside working hours (09:00 to 21:00 India time, code default); a request sent in the
  evening or at night gets no delay message at all, since nothing re-sends the deferred one.
- **Money.** None moves.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Acceptance window; working-hours gating | 2 hours, gating off (code default; prod UNKNOWN) | Engineering | How long a CSP holds an offer |
| Acceptance rollout mode | off, pilot, all (code default off; prod UNKNOWN) | Engineering | Whether accepting is an explicit act, and which decline screens the CSP sees |
| CSP app booking-decision flag | remote flag, global or a CSP list, code default off (prod UNKNOWN) | Engineering | Date screen after acceptance; assignment blocked before it. On for a CSP outside the acceptance rollout, it stops that CSP taking any customer-dated booking |
| Decline cooldown; same-connection limit; routing failure limit | 4 hours; 1; 5 (code default) | Engineering | How fast a booking finds the next CSP, and when it gives up |
| Distance ranking and banding | off (code default) | Engineering | Whether nearer CSPs are preferred |
| Zero-action window | 48 hours (code default) | Engineering | When the customer hears of a delay |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 1's connection; enforcement and exit decisions that bar CSPs (other workflows).
- **Why it exists:** a booking needs one accountable CSP before a Technician.
- **Depends on it:** step 4 (main path) and step 3 (no date); the CSP's exposure band and decline record
  (`lead-allocation`).
- **Systems touched:** Demand Allocation OS, TAS, booking service (the read at creation), CSP gateway (feed, detail),
  notification service and push provider (the new-task and cancel events), attention framework (bell items), CSP app,
  Connection Lifecycle OS.
- **Precedent.** Pickup and service tasks reach the CSP the same way through TAS, the gateway's feed and the
  attention framework.

## 6. Design hazards

- ISS-INSTALL-02 · Demand Allocation OS's manual accept and decline ignore which CSP calls · must not read an
  allocation decline as the CSP's own act.
- ISS-INSTALL-03 · TAS's commands check almost nothing about the caller · must not count TAS permissions as access
  control.

## 7. Unknowns

- The live acceptance rollout mode and pilot list, the booking-decision flag, and the acceptance window in prod.
  Settles: the TAS and Demand Allocation OS parameter stores and the CSP app's remote config.
- How often bookings end as "no CSP findable", and how long the customer waited. Settles: Connection Lifecycle OS
  closure data.
