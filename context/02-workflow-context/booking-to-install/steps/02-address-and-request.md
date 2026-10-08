# Step 2 · Address, date and the connection request

Workflow step 2 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Booking status: VERIFIED or ADDRESS_PENDING (standard bookings), CUSTOMER_SLOT_CONFIRMED (slot-first
groups with a date), or NO_STATUS (groups G and H, which pay nothing first). Customer booking state:
PAID_NOT_CONFIRMED.

| Exit | Booking status | Connection (Connection Lifecycle OS) | Customer booking state | Next |
|---|---|---|---|---|
| Request sent (standard, G, H) | G2_TRIGGERED | REQUESTED | AWAITING_CSP_ACTION (save route only) | step 3 |
| Request sent (slot-first) | CUSTOMER_SLOT_CONFIRMED | REQUESTED | AWAITING_CSP_ACTION | step 3 |
| Location outside every zone | G2_TRIGGERED | none | AWAITING_CSP_ACTION | step 8, at the 14-day cap |
| No address within 5 days | VERIFIED | none | CANCELLED_REFUND_INITIATED | step 8 |

**Feeds it:** step 1's paid booking and group; the date the customer picked (slot-first groups); the ranked CSP
list Genie serviceability returned at booking.

**Owners of the truth here.** The booking service owns the address and date. Connection Lifecycle OS owns the
connection and, through Capacity Coverage OS, whether the location sits in a zone.

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant APP as Customer app
    participant BS as Booking service
    participant MO as Message orchestrator
    participant CL as Connection Lifecycle OS
    participant CC as Capacity Coverage OS
    participant DA as Demand Allocation OS
    opt slot-first groups
        CU->>APP: Customer app: pick an install date
        APP->>BS: date accepted
        BS->>BS: Booking status: VERIFIED → CUSTOMER_SLOT_CONFIRMED
    end
    MO->>APP: address request in chat
    CU->>APP: Chat: save the address
    APP->>BS: house, street, locality, landmark, voice note, location
    Note over BS: no serviceability check here; the location is marked serviceable
    alt standard bookings, groups G and H
        BS->>BS: Booking status: VERIFIED, ADDRESS_PENDING → G2_TRIGGERED
    else slot-first groups
        Note over BS: status stays CUSTOMER_SLOT_CONFIRMED; the request waits for date, payment and address
    end
    BS->>BS: Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION (save route and slot-first only)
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
1. A slot-first customer picks the install date in the customer app; the booking service moves Booking status:
   VERIFIED → CUSTOMER_SLOT_CONFIRMED and sends the date to TAS ([step 4](04-slot.md) has the date rules).
2. The chat asks for the address. The customer saves it with the location ([01-actions.md](../01-actions.md#customer)).
3. The booking service moves Booking status: VERIFIED, ADDRESS_PENDING → G2_TRIGGERED (not for slot-first groups),
   moves Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION, and tells the customer the booking is
   confirmed.
4. The booking service sends the connection request. Connection Lifecycle OS checks the zone and creates
   Connection: (new) → REQUESTED; Demand Allocation OS creates Allocation: (new) → UNASSIGNED → [step 3](03-csp-allocation.md).

Business branches:
- **Location outside every zone.** Connection Lifecycle OS refuses the request; the booking service only logs it.
  The customer has already been told "confirmed". Nothing moves until the zero-action messages at 48 hours and the
  14-day cap's cancel and refund → [step 8](08-cancellation-and-refund.md).
- **No address within 5 days.** The day-5 auto-close cancels with a full refund → step 8.
- **The customer changes the address** (from the cancel reasons): the change route moves the status but sends no
  connection request.
- **The Wi-Fi name comes first** (older standard flow): Booking status: VERIFIED → ADDRESS_PENDING, then the
  address.
- **Groups G and H** save the address before any payment; the request goes then, and payment follows the date
  ([step 4](04-slot.md)).

## 3. Rules, timers and money

- **No serviceability check after payment.** The booking service marks the location serviceable at this step; the
  only check is Connection Lifecycle OS's zone lookup, and its refusal reaches nobody.
- **One send.** The connection request is sent once and its failure is only logged; two of the address routes never
  send it. The 14-day cap is the only backstop.
- **Slot-first groups** send the request only when date, payment and address are all present, and only once.
- **The request** carries the ranked CSP list and a fixed plan number; the booking-fee flag it carries is never read.
- **The confirmed message** is sent when the request goes, before any CSP sees the booking. It is not the canonical
  Confirm.
- **Timers.** The zero-action window (48 hours) and the zero-interest timer start here; values in
  [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Money.** None moves.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Serviceability re-check after payment | skipped in the booking service | Engineering | Whether an out-of-zone paid booking is caught here |
| Zones | Capacity Coverage OS | Wiom Ops team (other workflows) | Which requests Connection Lifecycle OS accepts |
| Ranked CSP list | Genie serviceability's promise at booking; Wiom Hub's radius screen for it is out of the menu | Engineering | Which CSPs routing considers |
| Day-5 auto-close | 5 days (code default) | Engineering | When a booking with no address ends |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 1's payment and group; booking creation's ranked CSP list.
- **Why it exists:** the CSP side needs a located connection to route.
- **Depends on it:** every later step; without a REQUESTED connection nothing reaches a CSP.
- **Systems touched:** customer app, booking service, message orchestrator, Connection Lifecycle OS, Capacity
  Coverage OS, Demand Allocation OS, user registry (the account made at this point).
- **Other workflows:** `serviceability-waitlist` would own a paid booking outside every zone; no code here hands it
  over.

## 6. Design hazards

- ISS-BOOKING-05 · Connection Lifecycle OS takes connection requests and cancellations from any caller · must not
  extend those routes or read a request as the customer's own.
- ISS-BOOKING-03 · the address routes write over a cancelled status · must not read Booking status: G2_TRIGGERED as
  a live booking.

## 7. Unknowns

- How many paid bookings sit with no connection, and why (zone refusals, lost sends). Settles: booking data joined to
  Connection Lifecycle OS data.
- Whether a team works out-of-zone paid bookings before the 14-day cap. Settles: Wiom Ops team.
