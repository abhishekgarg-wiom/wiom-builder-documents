# Step 2 · Install date, address and the connection request

Workflow step 2 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Live groups ([step 1](01-booking-fee-paid.md)): paid, with the install-date page open; Booking status:
VERIFIED (deposit group) or CUSTOMER_SLOT_CONFIRMED with no date (plan-at-booking and pay-at-install groups).
Legacy: Booking status: VERIFIED or ADDRESS_PENDING (standard bookings), CUSTOMER_SLOT_CONFIRMED (a released held
date) or NO_STATUS (groups G and H). Customer booking state: PAID_NOT_CONFIRMED.

| Exit | Booking status | Connection (Connection Lifecycle OS) | Customer booking state | Next |
|---|---|---|---|---|
| Live group: date and address in, request sent | CUSTOMER_SLOT_CONFIRMED | REQUESTED | AWAITING_CSP_ACTION | step 3 (the date reaches TAS with the booking) |
| Legacy: address in, request sent | G2_TRIGGERED | REQUESTED | AWAITING_CSP_ACTION (save route only) | step 3, then step 4 for a date |
| Location outside every zone | unchanged | none | AWAITING_CSP_ACTION | step 8, at the 14-day cap |
| No address within 5 days | unchanged | none | CANCELLED_REFUND_INITIATED | step 8 |

**Feeds it:** step 1's paid booking and group; the ranked CSP list Genie serviceability returned at booking.

**Owners of the truth here.** The booking service owns the date and address. Connection Lifecycle OS owns the
connection and, through Capacity Coverage OS, whether the location sits in a zone.

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant APP as Customer app
    participant BS as Booking service
    participant TAS
    participant MO as Message orchestrator
    participant CL as Connection Lifecycle OS
    participant CC as Capacity Coverage OS
    participant DA as Demand Allocation OS
    CU->>APP: Customer app: pick an install date
    APP->>BS: date accepted
    BS->>BS: Booking status: VERIFIED → CUSTOMER_SLOT_CONFIRMED (deposit group; the others already read it)
    BS->>TAS: slot confirmed with the date (parked until a task exists)
    MO->>APP: address request in chat
    CU->>APP: Chat: save the address
    APP->>BS: house, street, locality, landmark, voice note, location
    Note over BS: no serviceability check here; the request goes once the status reads CUSTOMER_SLOT_CONFIRMED and an address exists
    BS->>BS: Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION
    BS->>MO: booking confirmed message
    BS->>CL: connection request with the ranked CSP list, sent once, failures only logged
    CL->>CC: which zone holds this location?
    alt inside a zone
        CC-->>CL: zone
        CL->>CL: Connection: (new) → REQUESTED
        CL->>DA: connection requested
        DA->>DA: Allocation: (new) → UNASSIGNED
    else outside every zone
        CC-->>CL: none
        CL-->>BS: refused, only logged
        Note over CU: the customer has been told the booking is confirmed
    end
```

Actions:
1. The customer picks an install date on the page after payment ([01-actions.md](../01-actions.md#customer)). The
   booking service moves Booking status: VERIFIED → CUSTOMER_SLOT_CONFIRMED for the deposit group (the other live
   groups already read it) and sends the date to TAS.
2. The chat asks for the address. The customer saves it with the location.
3. Once the status reads CUSTOMER_SLOT_CONFIRMED and an address exists, the booking service moves Customer booking
   state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION, tells the customer the booking is confirmed, and sends the
   connection request once. Whichever of date and address comes last fires it.
4. Connection Lifecycle OS checks the zone and creates Connection: (new) → REQUESTED; Demand Allocation OS creates
   Allocation: (new) → UNASSIGNED → [step 3](03-csp-allocation.md).

Business branches:
- **Address before date** (plan-at-booking and pay-at-install groups). The status already reads
  CUSTOMER_SLOT_CONFIRMED from the payment, so the address alone sends the request, with no date on the booking. The
  install task then starts waiting for a date ([step 3](03-csp-allocation.md)) and takes the date when the customer
  picks it.
- **Legacy standard bookings, groups G and H.** No date page. Saving the address moves Booking status: VERIFIED,
  ADDRESS_PENDING → G2_TRIGGERED (G and H with nothing paid) and sends the request; the CSP proposes a date later
  ([step 4](04-slot.md)). Only the save route moves Customer booking state; three other address routes do not, and
  two of them send no request.
- **Legacy: the Wi-Fi name comes first.** Naming at any status below G2_TRIGGERED writes Booking status: VERIFIED →
  ADDRESS_PENDING, then the address.
- **Location outside every zone.** Connection Lifecycle OS refuses the request; the booking service only logs it.
  The customer has already been told "confirmed". Nothing moves until the zero-action messages at 48 hours and the
  14-day cap's cancel and refund → [step 8](08-cancellation-and-refund.md).
- **No address within 5 days.** The day-5 auto-close cancels with a full refund → step 8.
- **The customer changes the address** (from the cancel reasons): the change route sends no connection request.

## 3. Rules, timers and money

- **Dates offered.** The booking service builds the list, the same for every location: from today (before 12:00 India
  time) or tomorrow (after), up to today plus 3 days (picker planning days 2 plus buffer days 1, code default). It
  marks every date available, so nothing is greyed. Once a booking has a date, any later date page uses the
  narrower legacy window ([step 4](04-slot.md)).
- **No serviceability check after payment.** The booking service marks the location serviceable; the only check is
  Connection Lifecycle OS's zone lookup, and its refusal reaches nobody.
- **One send.** The connection request is sent once and its failure is only logged. The 14-day cap is the only
  backstop.
- **The request checks status and address, not the date.** For the live groups it waits for CUSTOMER_SLOT_CONFIRMED
  (or CX_CONFIRMED_BUT_SLOT_BREACHED) and a street; the plan-at-booking and pay-at-install groups reach that status at
  payment.
- **The request** carries the ranked CSP list and a fixed plan number; the booking-fee flag it carries is never read.
- **The confirmed message** is sent when the request goes, before any CSP sees the booking. It is not the canonical
  Confirm.
- **Timers.** The zero-action window starts here; values in
  [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Money.** None moves.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Install dates offered on the live groups' page | today or tomorrow (12:00 India time cutoff) to today + 3: picker planning days 2 and buffer days 1 (code default, environment variables; prod UNKNOWN) | Engineering | How far ahead a customer can book |
| Serviceability re-check after payment | skipped in the booking service | Engineering | Whether an out-of-zone paid booking is caught here |
| Zones | Capacity Coverage OS | Wiom Ops team (other workflows) | Which requests Connection Lifecycle OS accepts |
| Ranked CSP list | Genie serviceability's promise at booking; Wiom Hub's radius screen for it is out of the menu | Engineering | Which CSPs routing considers |
| What the request waits for | status and address, not the date (booking service code) | Engineering | Whether a CSP can get a booking with no date |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 1's payment and group; booking creation's ranked CSP list.
- **Why it exists:** the CSP side needs a located, dated connection to route.
- **Depends on it:** every later step; without a REQUESTED connection nothing reaches a CSP. TAS reads the booking
  (address, group, deposit, date) when it creates the install task.
- **Systems touched:** customer app, booking service, TAS, message orchestrator, Connection Lifecycle OS, Capacity
  Coverage OS, Demand Allocation OS, user registry (the account made at this point).
- **Other workflows:** `install-slot-scheduling` (the customer's date); `serviceability-waitlist` would own a paid
  booking outside every zone; no code here hands it over.

## 6. Design hazards

- ISS-BOOKING-05 · Connection Lifecycle OS takes connection requests and cancellations from any caller · must not
  extend those routes or read a request as the customer's own.
- ISS-BOOKING-03 · the date and address routes write over a cancelled status · must not read Booking status:
  CUSTOMER_SLOT_CONFIRMED or G2_TRIGGERED as a live booking, or CUSTOMER_SLOT_CONFIRMED as a date agreed.

## 7. Unknowns

- How many paid bookings sit with no connection, and why (zone refusals, lost sends). Settles: booking data joined to
  Connection Lifecycle OS data.
- How often the request goes before the date. Settles: booking and TAS data.
- Whether a team works out-of-zone paid bookings before the 14-day cap. Settles: Wiom Ops team.
