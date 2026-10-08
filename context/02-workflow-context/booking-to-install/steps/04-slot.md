# Step 4 · Date agreed

Workflow step 4 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Two paths, set by the booking group ([step 1](01-booking-fee-paid.md)):
- **The CSP proposes** (standard bookings, groups G and H): Install task: AWAITING_SLOT_PROPOSAL.
- **The customer picked the date** (slot-first groups): the date reached TAS in steps 1 or 2, and the install task is
  created at AWAITING_TECHNICIAN_ASSIGNMENT, or parks the date at AWAITING_CSP_ACCEPTANCE ([step 3](03-csp-allocation.md)).

| Exit | Install task (TAS) | Booking status | Next |
|---|---|---|---|
| Date agreed | AWAITING_TECHNICIAN_ASSIGNMENT | CUSTOMER_SLOT_CONFIRMED | step 5 |
| Group G agreed, first plan unpaid | AWAITING_CUSTOMER_SLOT_CONFIRMATION | SLOT_CONFIRMED_RECHARGE_PENDING | the customer pays, then as above |
| Proposal never answered | CANCELLED_BY_UPSTREAM at the install deadline | SLOT_PROPOSED_DATE_BREACHED | step 3 (reroute) via step 8 |

**Feeds it:** the accepted (or not yet accepted) install task from step 3.

**Owners of the truth here.** TAS owns the CSP's date and the install deadline. The booking service owns the
customer's confirmation, the IVR calls and the breach timers. The two keep separate copies of the date.

## 2. Flow

```mermaid
sequenceDiagram
    participant CSP as CSP or Admin
    participant APP as CSP app
    participant TAS
    participant BS as Booking service
    participant IVR
    participant CU as Customer
    participant CAPP as Customer app
    CSP->>APP: CSP app: propose a date (today or tomorrow)
    APP->>TAS: proposal
    TAS->>TAS: Install task: AWAITING_SLOT_PROPOSAL → SLOT_SELECTED
    TAS->>TAS: Install task: SLOT_SELECTED → AWAITING_CUSTOMER_SLOT_CONFIRMATION
    TAS->>BS: slot proposal
    BS->>BS: Booking status: G2_TRIGGERED → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED
    BS->>CAPP: chat card with the date
    BS->>IVR: Slot confirmation call: (new) → ACTIVE, up to 4 tries
    alt customer confirms in the app or presses 1
        CU->>CAPP: Customer app: confirm the proposed date
        CAPP->>BS: date accepted
        BS->>BS: Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED
        BS->>TAS: slot confirmed
        TAS->>TAS: Install task: AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER
        TAS->>TAS: Install task: SLOT_CONFIRMED_BY_CUSTOMER → AWAITING_TECHNICIAN_ASSIGNMENT
        Note over TAS: install deadline anchored on the slot day
    else customer presses 9
        IVR->>BS: callback
        BS->>BS: Slot callback request: (new) → SCHEDULED
        Note over BS: nobody calls back
    else no answer by the end of the proposed day
        BS->>BS: Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_PROPOSED_DATE_BREACHED
        BS->>CAPP: breach message, date moved one day
        Note over TAS: task waits; the install deadline from creation later cancels it (step 8)
    end
```

Actions:
1. The CSP proposes today or tomorrow ([01-actions.md](../01-actions.md#csp-owner)); TAS moves Install task:
   AWAITING_SLOT_PROPOSAL → SLOT_SELECTED → AWAITING_CUSTOMER_SLOT_CONFIRMATION, and the first such act accepts the
   allocation (Allocation: ASSIGNED → ACCEPTED).
2. The booking service moves Booking status: G2_TRIGGERED → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED, shows the date in
   chat and starts IVR calls.
3. The customer confirms in the app or presses 1 ([01-actions.md](../01-actions.md#customer)). The booking service
   moves Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED and tells TAS, which moves
   the task to AWAITING_TECHNICIAN_ASSIGNMENT → [step 5](05-technician-and-arrival.md).

Business branches:
- **The customer picked the date** (slot-first groups): no proposal. The date reaches TAS as slot confirmed; TAS
  creates the task at AWAITING_TECHNICIAN_ASSIGNMENT, or moves Install task: AWAITING_SLOT_PROPOSAL →
  SLOT_CONFIRMED_BY_CUSTOMER if the date arrives later. A date that has passed is moved on automatically, at most
  twice → step 5.
- **Group G confirms**: Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_CONFIRMED_RECHARGE_PENDING;
  the date reaches TAS only after the customer pays the first plan (Booking status: SLOT_CONFIRMED_RECHARGE_PENDING →
  CUSTOMER_SLOT_CONFIRMED).
- **The customer chooses another date** in the app: the same accept with the customer's date.
- **The customer presses 9**: a callback request nobody works.
- **Nobody answers**: nothing confirms the date. At the end of the proposed day the booking reads
  SLOT_PROPOSED_DATE_BREACHED and the customer is told a new date; TAS keeps waiting until the install deadline
  cancels the task and the connection reroutes ([step 8](08-cancellation-and-refund.md)).
- **The CSP changes a customer-picked date** (once, from tomorrow to 3 days after the current date): the date and
  deadline move; no state changes.
- **The date passes with no Technician**: Booking status: CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED
  and a breach message ([step 5](05-technician-and-arrival.md)).

## 3. Rules, timers and money

- **No auto-confirm exists.** TAS's confirm timeout and nudge have no handler; the booking service's auto-confirm is a
  no-op; after the last IVR try the call record reads AUTOCONFIRMED while nothing is confirmed.
- **The install deadline** runs from the end of the slot day once a date is confirmed, or from task creation before
  that, plus 72 hours (code default). If the connection-info step is not done by then, TAS cancels the task and
  reports an install failure ([step 8](08-cancellation-and-refund.md)).
- **Two copies of the date.** TAS holds the CSP's date; the booking service holds the customer's. A breach moves the
  booking's date one day and not TAS's.
- **Who is told what.** The customer sees the date in chat and gets IVR calls naming the day; the CSP sees "waiting
  for the customer" and is never told about calls, callbacks or breaches.
- **Conditions** for each move: [02-lifecycles.md](../02-lifecycles.md#install-task) and
  [Booking status](../02-lifecycles.md#booking).
- **Money.** Group G's first plan is paid here.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Dates the CSP app offers | today or tomorrow, noon (app code) | App release | How soon an install can be |
| IVR tries and spacing | 4 tries (prod config) | Engineering | How hard the customer is chased |
| Customer confirm timeout | 12 hours armed, no handler (code default) | Engineering | Would end an unanswered proposal |
| CSP date changes | 1, within 3 days (code default) | Engineering | CSP flexibility on customer-picked dates |
| Automatic re-dates | 2, same-day cutoff 16:00 (code default) | Engineering | What happens to a date already past |
| Working hours end | 21:00 India time (code default) | Engineering | When breach timers fire |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 3's task; the customer's own date from step 2.
- **Why it exists:** the date is the commitment the turnaround time attaches to.
- **Depends on it:** the install deadline, the breach messages and Quality OS's on-time outcome.
- **Systems touched:** CSP app, TAS, booking service, IVR, customer app, message orchestrator, Wiom Hub (the
  callback screen is out of the menu).
- **Other workflows:** `install-slot-scheduling` (this step); `customer-acquisition-booking` for slot-first dates.

## 6. Design hazards

- ISS-BOOKING-07 · IVR's acceptance webhook and Wiom Hub's callback update confirm a date with no proof · must not
  treat an IVR or callback confirmation as the customer's act.
- ISS-BOOKING-03 · a slot proposal or accept writes over a cancelled or later booking status · must not read the
  booking's date statuses as live.

## 7. Unknowns

- What the IVR call says and how many customers answer. Settles: IVR provider flow and call records.
- What TAS keeps when a customer confirms a different date from the CSP's. Settles: TAS code at the confirm path and
  data.
- How often proposals are never answered and end at the install deadline. Settles: TAS data.
