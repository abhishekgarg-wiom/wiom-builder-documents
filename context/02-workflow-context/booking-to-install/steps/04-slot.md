# Step 4 · Date changes and CSP-proposed dates

Workflow step 4 of 8 · Status: DRAFT · As of: 2026-10-08

New bookings pick their own date in [step 2](02-address-and-request.md). This step holds what can still move a date:
the CSP's date change (any booking), and the legacy path where the CSP proposes the date and the customer confirms
it (older bookings in the legacy groups, and older app builds).

## 1. Boundary

**Entry.** Main path: a confirmed date and Install task: AWAITING_TECHNICIAN_ASSIGNMENT or TECHNICIAN_ASSIGNED,
before arrival. Legacy path: Install task: AWAITING_SLOT_PROPOSAL with no date ([step 3](03-csp-allocation.md)).

| Exit | Install task (TAS) | Booking status | Next |
|---|---|---|---|
| CSP moved the date | unchanged | unchanged | step 5 |
| Legacy: date agreed | AWAITING_TECHNICIAN_ASSIGNMENT | CUSTOMER_SLOT_CONFIRMED | step 5 |
| Legacy: group G agreed, first plan unpaid | AWAITING_CUSTOMER_SLOT_CONFIRMATION | SLOT_CONFIRMED_RECHARGE_PENDING | the customer pays, then as above |
| Legacy: proposal never answered | CANCELLED_BY_UPSTREAM at the install deadline | SLOT_PROPOSED_DATE_BREACHED | step 3 (reroute) via step 8 |

**Feeds it:** the install task from step 3.

**Owners of the truth here.** TAS owns the confirmed date and the install deadline. The booking service owns the
customer's confirmation, the IVR calls and the breach timers, and keeps its own copy of the date.

## 2. Flow

Legacy path, where the CSP proposes:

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
    alt customer confirms in the app, picks another date, or presses 1
        CU->>CAPP: Customer app: confirm the proposed date
        CAPP->>BS: date accepted
        BS->>BS: Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED
        BS->>TAS: slot confirmed with the customer's date
        TAS->>TAS: Install task: AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER
        TAS->>TAS: Install task: SLOT_CONFIRMED_BY_CUSTOMER → AWAITING_TECHNICIAN_ASSIGNMENT
        Note over TAS: the customer's date becomes the confirmed date; the install deadline anchors on it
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

Main path, where the CSP moves a confirmed date:

```mermaid
sequenceDiagram
    participant CSP as CSP or Admin
    participant APP as CSP app
    participant TAS
    participant BS as Booking service
    CSP->>APP: CSP app: change the date
    APP->>TAS: new date and one of four reasons
    Note over TAS: no state change; the confirmed date and install deadline move
    TAS->>BS: date re-set message with the new date
    BS->>BS: date-changed chat message to the customer, with the new date
    opt a Technician is already named
        TAS->>BS: Technician assigned message again, with the new date
    end
```

Actions (legacy path):
1. The CSP proposes today or tomorrow ([01-actions.md](../01-actions.md#csp-owner)); TAS moves Install task:
   AWAITING_SLOT_PROPOSAL → SLOT_SELECTED → AWAITING_CUSTOMER_SLOT_CONFIRMATION, and the first such act accepts the
   allocation (Allocation: ASSIGNED → ACCEPTED).
2. The booking service moves Booking status: G2_TRIGGERED → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED, shows the date in
   chat and starts IVR calls.
3. The customer confirms in the app, picks another date, or presses 1 ([01-actions.md](../01-actions.md#customer)).
   The booking service moves Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED and sends
   the customer's date to TAS, which moves the task to AWAITING_TECHNICIAN_ASSIGNMENT → [step 5](05-technician-and-arrival.md).

Business branches:
- **The customer picks a different date** from the CSP's. The choice is narrow: the date page offers the CSP's
  proposed date (or today, if that has passed) up to tomorrow (today plus planning days 0 plus buffer days 1,
  code default), and only the proposed date when it lies beyond that. The CSP can propose only today or tomorrow, so
  a "tomorrow" proposal shows one date and a "today" proposal shows two. While the task waits for this confirmation,
  TAS stores whatever the customer accepts as the confirmed date and anchors the install deadline on it; nothing
  compares it with the CSP's proposal or asks the CSP.
- **The CSP changes a confirmed date** (main or legacy path, before arrival, one change, to a day from tomorrow to 3
  days after the current date; the app offers the three days after the current date): the date and deadline move;
  no state changes. The customer gets a date-changed chat message with the new date (booking service setting, on by
  default); the CSP's reason is not passed on.
- **Group G confirms**: Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_CONFIRMED_RECHARGE_PENDING;
  the date reaches TAS only after the customer pays the first plan (Booking status: SLOT_CONFIRMED_RECHARGE_PENDING →
  CUSTOMER_SLOT_CONFIRMED).
- **The customer presses 9**: a callback request nobody works.
- **Nobody answers**: nothing confirms the date. At the end of the proposed day the booking reads
  SLOT_PROPOSED_DATE_BREACHED and the customer is told a new date; TAS keeps waiting until the install deadline
  cancels the task and the connection reroutes ([step 8](08-cancellation-and-refund.md)).
- **A past or late date is moved on automatically**, at most twice. When the customer's confirmation lands for a
  date already past, or for today after 16:00, TAS moves its own date to tomorrow without telling anyone: the
  customer's chat still states the date they accepted. A re-date on a new task made from an earlier one sends the
  date-changed message.
- **The date passes with no Technician**: Booking status: CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED
  and a breach message ([step 5](05-technician-and-arrival.md)).

## 3. Rules, timers and money

- **TAS takes the customer's date once.** TAS applies a slot confirmation only while the task has no confirmed date
  (AWAITING_CUSTOMER_SLOT_CONFIRMATION, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE); later it logs the message
  and keeps its own date. The booking service applies every accept with no status check, writes the new date and moves
  Booking status back to CUSTOMER_SLOT_CONFIRMED, even from INSTALLATION_ROHIT_ASSIGNED. So a later re-pick leaves two
  dates: the customer's and the booking's breach timers on the new one, TAS, the CSP and the Technician on the old one
  (ISS-BOOKING-68). A breach also moves only the booking's date.
- **No auto-confirm exists.** TAS's confirm timeout and nudge have no handler; the booking service's auto-confirm is a
  no-op; after the last IVR try the call record reads AUTOCONFIRMED while nothing is confirmed.
- **The install deadline** runs from the end of the confirmed day, or from task creation before a date; if the
  connection-info step is not done by then, TAS cancels the task and reports an install failure
  ([step 8](08-cancellation-and-refund.md)). Value: [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Who is told what.** On the legacy path the customer sees the date in chat and gets IVR calls naming the day; the
  CSP sees "waiting for the customer" and is never told about calls, callbacks or breaches.
- **Conditions** for each move: [02-lifecycles.md](../02-lifecycles.md#install-task) and
  [Booking status](../02-lifecycles.md#booking).
- **Money.** Group G's first plan is paid here.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Dates the CSP app offers a proposal | today or tomorrow, noon (app code) | App release | How soon a legacy install can be |
| Dates the customer can pick instead of a proposal, or when changing a date already set | the proposed date (or today) to today + planning days 0 + buffer days 1 (code default, environment variables; prod UNKNOWN) | Engineering | Whether "choose another date" is a real choice: today it offers at most the proposed day and tomorrow |
| Date-changed message to the customer | booking service setting, on by default | Engineering | Whether the customer hears of a CSP date change |
| CSP date changes | 1, within 3 days (code default) | Engineering | CSP flexibility on any confirmed date |
| Customer date accepted without the CSP | TAS slot-confirmed rule | Engineering | Whether the customer can move a CSP's date alone |
| IVR tries and spacing | 4 tries (prod config) | Engineering | How hard a legacy customer is chased |
| Customer confirm timeout | 12 hours armed, no handler (code default) | Engineering | Would end an unanswered proposal |
| Automatic re-dates | 2, same-day cutoff 16:00 (code default) | Engineering | What happens to a date already past |
| Working hours end | 21:00 India time (code default) | Engineering | When breach timers fire |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 3's task; the customer's own date from step 2.
- **Why it exists:** the date is the commitment the turnaround time attaches to.
- **Depends on it:** the install deadline, the breach messages and Quality OS's on-time outcome.
- **Systems touched:** CSP app, TAS, booking service, IVR, customer app, message orchestrator, Wiom Hub (the
  callback screen is out of the menu).
- **Other workflows:** `install-slot-scheduling`.

## 6. Design hazards

- ISS-BOOKING-68 · after a date is confirmed on the task, a customer's re-pick changes the booking's date and status but
  not TAS's · must not treat the booking's date or Booking status as the task's.
- ISS-BOOKING-07 · IVR's acceptance webhook and Wiom Hub's callback update confirm a date with no proof · must not
  treat an IVR or callback confirmation as the customer's act.
- ISS-BOOKING-03 · a slot proposal or accept writes over a cancelled or later booking status · must not read the
  booking's date statuses as live.

## 7. Unknowns

- How many legacy bookings still run the CSP-proposed path. Settles: booking data by group.
- What the IVR call says and how many customers answer. Settles: IVR provider flow and call records.
- How often proposals are never answered and end at the install deadline. Settles: TAS data.
