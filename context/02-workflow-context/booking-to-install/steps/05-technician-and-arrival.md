# Step 5 · Technician assigned and arrival

Workflow step 5 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Install task: AWAITING_TECHNICIAN_ASSIGNMENT with an agreed date; Booking status:
CUSTOMER_SLOT_CONFIRMED ([step 3](03-csp-allocation.md); [step 4](04-slot.md) on the legacy path).

| Exit | Install task (TAS) | Booking status | Next |
|---|---|---|---|
| Technician arrived | ARRIVED_AT_SITE | INSTALLATION_ROHIT_ARRIVED | step 6 |
| CSP reports it cannot be done | INSTALLATION_REPORTED_FAILED | unchanged | step 8 |
| Install deadline passes | CANCELLED_BY_UPSTREAM | unchanged | step 8, then step 3 |
| Customer cancels | CANCELLED_BY_CUSTOMER | BOOKING_CANCELLED | step 8 |

**Feeds it:** the task and the customer's date from steps 2 and 3 (or step 4 on the legacy path); the CSP's active members.

**Owners of the truth here.** TAS owns who is named and the arrival. The booking service keeps its own status copy,
fed by TAS's messages.

## 2. Flow

```mermaid
sequenceDiagram
    participant CSP as CSP or Admin
    participant APP as CSP app
    participant TAS
    participant DA as Demand Allocation OS
    participant BS as Booking service
    participant CU as Customer
    participant TECH as Technician
    participant TAPP as Technician's app
    CSP->>APP: CSP app: assign or change the Technician
    APP->>TAS: assign
    TAS->>TAS: Install task: AWAITING_TECHNICIAN_ASSIGNMENT → TECHNICIAN_ASSIGNED
    TAS->>DA: Technician assigned (accepts the allocation if still offered)
    TAS->>BS: Technician assigned
    BS->>BS: Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED
    BS->>CU: chat message naming the Technician; masked-calling link set up
    TAS->>TAPP: push to the named Technician
    TECH->>TAPP: Technician's app: call the customer
    TECH->>CU: visit on the date
    TECH->>TAPP: Technician's app: confirm arrival
    TAPP->>TAS: arrived
    TAS->>TAS: Install task: TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE
    TAS->>BS: arrived
    BS->>BS: Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED
    BS->>BS: Slot confirmation call: ACTIVE → CANCELLED
    BS->>CU: Technician arrived message
    opt end of the slot day with no arrival
        BS->>BS: Booking status: INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED
        BS->>CU: breach message with the original date and the Technician's name and number
    end
```

Actions:
1. The CSP (owner or Admin) names a Technician or themself ([01-actions.md](../01-actions.md#csp-owner)). TAS
   moves Install task: AWAITING_TECHNICIAN_ASSIGNMENT → TECHNICIAN_ASSIGNED; the booking service moves Booking
   status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED and tells the customer.
2. The Technician gets a push and calls the customer, masked when IVR is on ([01-actions.md](../01-actions.md#technician)).
3. At the home the Technician confirms arrival. TAS moves Install task: TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE; the
   booking service moves Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED, stops IVR calls,
   and tells the customer → [step 6](06-on-site-install.md).

Business branches:
- **The owner does it.** A self-assigned owner runs the same steps in the CSP app; the CSP app shows the on-site steps
  only to the person named.
- **The CSP changes the Technician**, at any point up to the final state, including mid-install; TAS keeps the state.
  The change sheet opens with the person tapping pre-selected, so "Send to team" without a choice makes that person
  the doer ([01-actions.md](../01-actions.md#csp-owner)). The customer gets a "Technician changed" message with the
  new name and number.
- **The date passes with no Technician** (Booking status: CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED)
  or **with no arrival** (Booking status: INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED): at 21:00
  the customer gets a breach message that repeats the original date; for no arrival it also carries the
  Technician's name and number, and the cancel popup is hidden. Nobody sets a new date or prompts for one. If the
  customer asks in chat to choose another slot, the chat answers with a re-pick workflow. A date picked through the
  slot page does not reach the task: TAS drops a slot confirmation once the task waits for a Technician or later,
  while the booking service stores the new date and moves Booking status back to CUSTOMER_SLOT_CONFIRMED. The
  customer then holds one date and the Technician another (ISS-BOOKING-68). No such path exists after a
  proposed-date breach. The booking service tells the
  CSP nothing; on the CSP app the card turns red (below).
- **The CSP reports it cannot be done** → [step 8](08-cancellation-and-refund.md); the connection reroutes to another
  CSP while tries remain.
- **The install deadline passes** before the connection-info step → TAS
  cancels and reports a failure → step 8.

## 3. Rules, timers and money

- **Accepting by assigning.** For CSPs outside the acceptance rollout, naming a Technician is what accepts a
  customer-dated booking: Allocation: ASSIGNED → ACCEPTED and Connection: REQUESTED → PENDING_INSTALL happen here.
- **Who can be named.** Any active member of the CSP (the CSP gateway returns them all); TAS does not check that the
  member belongs to the CSP.
- **Badges and the red card.** One hour without a Technician raises Install badge: NORMAL → URGENT (amber on the
  CSP's card, code default). Red is not a TAS value: the CSP gateway shows a card red when the badge still reads
  NORMAL and the slot day has ended, and the red card counts down to the install deadline's removal. A card already
  amber stays amber. What the card shows: [01-actions.md](../01-actions.md#csp-owner).
- **Calling.** Masked through IVR when the app's flag is on (default on) and a calling code exists; otherwise the
  CSP gateway hands over the real number.
- **Arrival** is the Technician's word; nothing checks location. The apps move on even if TAS refused it.
- **Conditions** for each move: [02-lifecycles.md](../02-lifecycles.md#install-task).
- **Money.** None moves. No screen shows the Technician a per-install amount.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Assignment badge timer | 1 hour (code default) | Engineering | When the CSP's card turns urgent |
| Masked calling | CSP and Technician app remote flag, default on | Engineering | Whether numbers are hidden |
| Install deadline | [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks) | Engineering | When a stalled install is taken away |
| Breach timers | end of working hours, 21:00 India time (code default) | Engineering | When the customer hears of a missed day |

## 5. Upstream, downstream and interfaces

- **Feeds it:** the customer's date from step 2 (or the legacy date agreed in step 4).
- **Why it exists:** one named person is accountable on the day.
- **Depends on it:** step 6's on-site work; Quality OS's on-time outcome; the arrival message that marks some
  zero-deposit bookings paid ([step 6](06-on-site-install.md)).
- **Systems touched:** CSP app, Technician's app, TAS, Demand Allocation OS, booking service, IVR, and the older
  calling service the booking service asks for the customer-to-Technician calling code.
- **Other workflows:** `technician-job-execution` (the Technician's app), `task-delegation`.

## 6. Design hazards

- ISS-BOOKING-68 · a re-pick after a breach moves the booking's date and resets its status while TAS keeps the old
  date · must not tell the customer a date the Technician does not hold.
- ISS-BOOKING-08 · TAS does not check that the named Technician belongs to the CSP, and the shared permission check
  passes any token · must not rely on the named Technician as proof of who did the work.
- ISS-BOOKING-03 · the Technician-assigned and arrival messages write over a cancelled booking · must not read these
  booking statuses as a live install.

## 7. Unknowns

- How often CSPs name themselves versus a Technician. Settles: TAS data.
- Whether customers use the masked number to reach the Technician. Settles: IVR call records.
