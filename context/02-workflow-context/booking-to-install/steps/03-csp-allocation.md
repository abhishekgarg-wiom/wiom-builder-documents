# Step 3 · Allocation to a CSP

Workflow step 3 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Connection: REQUESTED and Allocation: UNASSIGNED ([step 2](02-address-and-request.md)).

| Exit | Allocation (Demand Allocation OS) | Install task (TAS) | Connection | Next |
|---|---|---|---|---|
| CSP accepted, no date | ACCEPTED | AWAITING_SLOT_PROPOSAL | PENDING_INSTALL | step 4 |
| CSP accepted, customer's date on file | ACCEPTED | AWAITING_TECHNICIAN_ASSIGNMENT | PENDING_INSTALL | step 5 |
| CSP declined or let the window pass | UNASSIGNED, then ASSIGNED to another CSP | DECLINED or CANCELLED_BY_UPSTREAM | REQUESTED | step 3 again |
| No CSP found | UNASSIGNED | none | REQUESTED | step 8 (closure and refund) |

Without the acceptance rollout (default off), the install task starts at AWAITING_SLOT_PROPOSAL or
AWAITING_TECHNICIAN_ASSIGNMENT and Allocation stays ASSIGNED until the CSP's first real action in
[step 4](04-slot.md) or [step 5](05-technician-and-arrival.md).

**Feeds it:** the connection and its ranked CSP list from step 2; the customer's date, if any.

**Owners of the truth here.** Demand Allocation OS owns which CSP is offered the connection. TAS owns the install
task. Connection Lifecycle OS owns the connection.

## 2. Flow

```mermaid
sequenceDiagram
    participant DA as Demand Allocation OS
    participant TAS
    participant APP as CSP app
    participant CSP as CSP or Admin
    participant CL as Connection Lifecycle OS
    participant BS as Booking service
    DA->>DA: Allocation: UNASSIGNED → ASSIGNED, acceptance window armed
    DA->>TAS: allocation assigned
    alt CSP enrolled in the acceptance rollout
        TAS->>TAS: Install task: (new) → AWAITING_CSP_ACCEPTANCE
    else not enrolled, no date
        TAS->>TAS: Install task: (new) → AWAITING_SLOT_PROPOSAL
    else not enrolled, customer's date on file
        TAS->>TAS: Install task: (new) → AWAITING_TECHNICIAN_ASSIGNMENT
    end
    TAS->>APP: full-page push and home-feed card
    CSP->>APP: CSP app: open a new booking
    alt CSP accepts, or acts first (date or Technician)
        APP->>TAS: CSP app: accept the booking
        TAS->>TAS: Install task: AWAITING_CSP_ACCEPTANCE → AWAITING_SLOT_PROPOSAL
        TAS->>DA: accepted
        DA->>DA: Allocation: ASSIGNED → ACCEPTED
        DA->>CL: allocation accepted
        CL->>CL: Connection: REQUESTED → PENDING_INSTALL
    else CSP declines
        APP->>TAS: CSP app: decline or report it cannot be done
        TAS->>TAS: Install task: AWAITING_CSP_ACCEPTANCE → DECLINED
        TAS->>DA: declined
        DA->>DA: Allocation: ASSIGNED → UNASSIGNED, refusal and cooldown, reroute
        TAS->>BS: task cancelled, further attempts expected
    else acceptance window passes
        DA->>TAS: acceptance timeout
        TAS->>TAS: Install task: AWAITING_SLOT_PROPOSAL → CANCELLED_BY_UPSTREAM
        TAS->>DA: cancelled upstream
        DA->>DA: Allocation: ASSIGNED → UNASSIGNED, reroute
    end
```

Actions:
1. Demand Allocation OS picks a CSP from the booking's ranked list and moves Allocation: UNASSIGNED → ASSIGNED. The
   acceptance window starts.
2. TAS creates the install task in one of three states, by the CSP's rollout enrolment and whether the customer's
   date is on file.
3. The CSP sees a full-page push and a home-feed card ([01-actions.md](../01-actions.md#csp-owner)).
4. An enrolled CSP takes CSP app: accept the booking. Any other CSP accepts by acting: proposing a date
   ([step 4](04-slot.md)) or naming a Technician ([step 5](05-technician-and-arrival.md)). The first such act moves
   Allocation: ASSIGNED → ACCEPTED and Connection: REQUESTED → PENDING_INSTALL.

Business branches:
- **CSP declines** (before acceptance every "cannot do it" is a decline) → Install task: → DECLINED, Allocation:
  ASSIGNED → UNASSIGNED with a permanent refusal for this connection and a cooldown, and a reroute to the next CSP.
- **Acceptance window passes** → Install task: → CANCELLED_BY_UPSTREAM and a reroute. Without the rollout, a
  customer-dated task starts at AWAITING_TECHNICIAN_ASSIGNMENT, so the CSP must name a Technician within the window.
- **No CSP can be found** after the routing-failure limit → Connection Lifecycle OS closes the booking as "no CSP
  findable"; the booking service cancels with a full refund → [step 8](08-cancellation-and-refund.md).
- **Reroute after an install failure** comes back here from step 8 with Allocation: ACCEPTED → UNASSIGNED.
- **The customer waits.** At 48 hours the booking service sends a delay message (Customer booking state:
  AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED); standard bookings also move Booking status: G2_TRIGGERED →
  ZERO_PARTNER_INTEREST.

## 3. Rules, timers and money

- **Routing order.** The booking's ranked CSP list, then zone, permanent refusals, Demand Exposure Band, cooldown,
  the same-connection limit, quality tier, distance and utilisation. Conditions:
  [02-lifecycles.md](../02-lifecycles.md#allocation).
- **The acceptance window** runs 2 hours (code default) at any hour; working-hours gating is off (code default).
- **Three cohorts.** The acceptance rollout is a TAS setting per CSP (off, pilot, all; default off). The CSP app shows
  its accept and decline screens whenever a task reads AWAITING_CSP_ACCEPTANCE; a separate remote flag (default off)
  adds them for customer-dated tasks.
- **A decline is permanent** for that connection and CSP; the same-connection limit (1) stops a re-offer.
- **What the CSP is told.** A payout line per connection only behind a remote flag (default off), with a ₹750
  fallback; nothing about the customer's group, deposit or first plan.
- **What the customer is told.** Nothing from the CSP side until a date is proposed; delay messages from the booking
  service's own clock, which cannot see CSP work.
- **Money.** None moves.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Acceptance window; working-hours gating | 2 hours; off (code default; prod UNKNOWN) | Engineering | How long a CSP holds an offer |
| Acceptance rollout mode | off, pilot, all (default off; prod UNKNOWN) | Engineering | Whether accepting is an explicit act |
| CSP app booking screens for customer-dated tasks | remote flag, default off | Engineering | Whether those CSPs see accept and decline |
| Decline cooldown; same-connection limit; routing failure limit | 4 hours; 1; 5 (code default) | Engineering | How fast a booking finds the next CSP, and when it gives up |
| Zero-action window | 48 hours (code default) | Engineering | When the customer hears of a delay |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 2's connection and ranked list; enforcement and exit decisions that bar CSPs (other workflows).
- **Why it exists:** a booking needs one accountable CSP before a date or a Technician.
- **Depends on it:** steps 4 and 5; the CSP's Demand Exposure Band and decline record (`lead-allocation`).
- **Systems touched:** Demand Allocation OS, TAS, CSP app, attention framework (feed and pushes), Connection
  Lifecycle OS, booking service.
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
