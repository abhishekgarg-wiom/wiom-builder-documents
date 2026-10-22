# Step 3 · The install date after the request

Workflow step 3 of 7 · Status: DRAFT · As of: 2026-10-09

New bookings pick their own date in `booking-fee-to-address`, usually before the connection request. This step holds
what can still set or move a date once the request has gone: a live-group date that arrives after the request, the
CSP's date change, TAS's automatic re-dates, the breach timers, and the legacy path where the CSP proposes the date
and the customer confirms it.

## 1. Boundary

**Entry.** Main path: a date on the install task (Install task: AWAITING_TECHNICIAN_ASSIGNMENT or TECHNICIAN_ASSIGNED,
before arrival). Live booking without a date: Install task: AWAITING_SLOT_PROPOSAL. Legacy path: Install task:
AWAITING_SLOT_PROPOSAL and Booking status: G2_TRIGGERED ([step 2](02-csp-allocation.md)).

| Exit | Install task (TAS) | Booking status | Next |
|---|---|---|---|
| Live date arrives after the request | AWAITING_TECHNICIAN_ASSIGNMENT | CUSTOMER_SLOT_CONFIRMED (unchanged) | [step 4](04-technician-and-arrival.md) |
| CSP moved the date | unchanged | unchanged, still on the old date | step 4 |
| Legacy: date agreed | AWAITING_TECHNICIAN_ASSIGNMENT | CUSTOMER_SLOT_CONFIRMED | step 4 |
| Legacy: group G agreed, first plan unpaid | AWAITING_CUSTOMER_SLOT_CONFIRMATION | SLOT_CONFIRMED_RECHARGE_PENDING | the customer pays, then as above |
| Legacy: proposal never answered | CANCELLED_BY_UPSTREAM at the install deadline | SLOT_PROPOSED_DATE_BREACHED | [step 7](07-failure-and-cancellation.md), then step 2 |

**Feeds it:** the install task from step 2; the customer's date from `booking-fee-to-address`.

**Owners of the truth here.** TAS owns the date on the task and the install deadline. The booking service owns the
customer's confirmation, the IVR calls and the breach timers, and keeps its own copy of the date, which can differ.

## 2. Flow

Main path, the CSP moves a date:

```mermaid
sequenceDiagram
    participant CSP as CSP or Admin
    participant APP as CSP app
    participant TAS
    participant BS as Booking service
    participant CU as Customer
    CSP->>APP: CSP app: change the date
    APP->>TAS: new date and one of four reasons
    Note over TAS: no state change; TAS's date and the install deadline move
    TAS->>BS: date moved, with the new date
    BS->>CU: date-changed message with the new date
    Note over BS: the booking's own date and breach timers stay on the old date
    opt a Technician is already named
        TAS->>BS: Technician-assigned message again, with the new date
        BS-->>TAS: refused (status already INSTALLATION_ROHIT_ASSIGNED), error swallowed
    end
    opt end of the old date
        BS->>BS: Booking status: CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED
        BS->>CU: breach message naming the old date
    end
```

Legacy path, the CSP proposes:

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
    TAS->>TAS: Install task: AWAITING_SLOT_PROPOSAL → SLOT_SELECTED → AWAITING_CUSTOMER_SLOT_CONFIRMATION
    TAS->>BS: slot proposal
    BS->>BS: Booking status: G2_TRIGGERED → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED
    BS->>CAPP: chat card with the date
    BS->>IVR: Slot confirmation call: (new) → ACTIVE, up to 6 tries
    alt customer confirms in the app, picks another date, or presses 1
        CU->>CAPP: Customer app: confirm the proposed date
        CAPP->>BS: date accepted
        BS->>BS: Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED
        BS->>TAS: slot-confirmed message with the customer's date
        TAS->>TAS: Install task: AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER → AWAITING_TECHNICIAN_ASSIGNMENT
    else customer presses 9
        IVR->>BS: callback
        BS->>BS: Slot callback request: (new) → SCHEDULED
        Note over BS: nobody calls back
    else no answer by the end of the proposed day
        BS->>BS: Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_PROPOSED_DATE_BREACHED
        BS->>CAPP: breach message, date moved one day
        Note over TAS: the task waits; the install deadline later cancels it (step 7)
    end
```

Actions (main path):
1. The CSP changes the date ([01-actions.md](../01-actions.md#csp-owner)). TAS moves its date and re-anchors the
   install deadline; the customer gets a date-changed message with the new day.
2. The booking service does not store the new date. Its breach timer fires at the end of the old day and tells the
   customer the date passed.

Business branches:
- **A live-group date that arrives after the request.** The date reaches TAS as the *slot-confirmed message*. A task still waiting
  for a date (Install task: AWAITING_SLOT_PROPOSAL) moves to SLOT_CONFIRMED_BY_CUSTOMER and on to
  AWAITING_TECHNICIAN_ASSIGNMENT. If no task exists yet, TAS parks the message and retries every 5 minutes, up to 288
  tries (about a day; code default). A rollout task still at AWAITING_CSP_ACCEPTANCE drops a date that arrives later
  as a no-op, so after the accept the task waits for a date that never comes.
- **The customer re-picks after a breach** (Customer app: choose another date). The booking stores the new date and
  moves back to CUSTOMER_SLOT_CONFIRMED; TAS drops it because its task already has a date. The record splits
  (ISS-INSTALL-05).
- **The legacy customer picks a different date** from the CSP's proposal: the page offers the proposed date (or
  today) up to tomorrow; TAS takes the customer's choice as the confirmed date without asking the CSP.
- **Group G confirms**: Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_CONFIRMED_RECHARGE_PENDING; the
  date reaches TAS only after the first plan is paid.
- **Nobody answers a proposal**: nothing confirms it. The booking reads SLOT_PROPOSED_DATE_BREACHED and the customer
  is told the next day as a new date; TAS keeps waiting until the install deadline cancels the task.
- **A dead date is moved on automatically.** A date already past, or today after 16:00, is moved to tomorrow (or the
  connection's previous date) by TAS, at most twice per connection; past that, TAS freezes it and routes the case to
  a call list. The date-moved message reaches the customer only when the move happens at task creation.
- **A CSP proposal on a live booking** (a task at AWAITING_SLOT_PROPOSAL whose booking already reads
  CUSTOMER_SLOT_CONFIRMED) moves TAS on, but the booking service ignores it: no chat card, no call, no breach timer.

## 3. Rules, timers and money

- **TAS takes the customer's date only while its task has none.** From AWAITING_TECHNICIAN_ASSIGNMENT on it logs a
  *slot-confirmed message* and keeps its own date. The booking service applies every accept with no status check.
- **The booking service takes TAS's date only through the Technician-assigned message**, which it refuses once a
  Technician is named; a CSP date change and an automatic re-date never update the booking's stored date.
- **No auto-confirm exists.** TAS's confirm timeout and nudge have no handler; the booking service's auto-confirm does
  nothing; after the last IVR try the call record reads AUTOCONFIRMED while nothing is confirmed.
- **The install deadline** runs from the end of the date on the task, or from task creation before a date; if the
  connection-info step is not done 72 hours after that, TAS cancels the task and reports an install failure
  ([step 7](07-failure-and-cancellation.md)).
- **Who is told what.** The customer sees the date in chat, a date-changed message after a CSP change, breach messages
  from the booking's own date, and IVR calls on the legacy path. The CSP sees its own date and is never told about
  calls, callbacks or breaches. A proposed date and the customer's confirmation are TAS events the CSP notification
  service passes to the push provider for the owner and Admins; a CSP date change and an automatic re-date send it
  nothing ([01-actions.md](../01-actions.md#csp-owner)).
- **Money.** Group G's first plan is paid here (legacy).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| CSP date changes | 1 change, to a day from tomorrow to 3 days after the current date (code default) | Engineering | CSP flexibility on any date |
| Date-changed message to the customer | booking service setting, on (code default) | Engineering | Whether the customer hears of a CSP date change |
| Dates the CSP app offers a proposal | today or tomorrow, noon (app code) | App release | How soon a legacy install can be |
| Dates the customer can pick instead of a proposal | the proposed date (or today) to today + 0 planning days + 1 buffer day (code default) | Engineering | Whether "choose another date" is a real choice |
| Automatic re-dates | 2 per connection, same-day cutoff 16:00 (code default) | Engineering | What happens to a date already past |
| IVR tries | 6 (code default) | Engineering | How hard a legacy customer is chased |
| Working hours end | 21:00 India time (code default) | Engineering | When breach timers fire |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 2's task; the customer's own date from `booking-fee-to-address`.
- **Why it exists:** the date is the commitment the install deadline, the breach messages and Quality OS's on-time
  outcome attach to.
- **Depends on it:** the install deadline and on-time outcome (step 6); the breach messages; the CSP's red card.
- **Systems touched:** CSP app, TAS, booking service, IVR, customer app, message orchestrator, Wiom Hub (the callback
  screen is removed in code).
- **Other workflows:** `install-slot-scheduling`.

## 6. Design hazards

- ISS-INSTALL-05 · after a date is on the task, a customer's re-pick changes the booking's date and status but not
  TAS's · must not treat the booking's date or Booking status as the task's.
- ISS-INSTALL-06 · IVR's acceptance webhook and Wiom Hub's callback update confirm a date with no proof · must not
  treat an IVR or callback confirmation as the customer's act.
- ISS-INSTALL-04 · a slot proposal or accept writes over a cancelled or later booking status · must not read the
  booking's date statuses as live.

## 7. Unknowns

- How many legacy bookings still run the CSP-proposed path. Settles: booking data by group.
- What the IVR call and the date-changed message say. Settles: the IVR provider's flow and the message templates.
- How often proposals are never answered and end at the install deadline. Settles: TAS data.
