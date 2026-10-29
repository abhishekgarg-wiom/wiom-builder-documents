# Step 4 · Connection request

Workflow step 4 of 6 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** For an I or J group, the moment the booking holds Booking status: CUSTOMER_SLOT_CONFIRMED (or
CX_CONFIRMED_BUT_SLOT_BREACHED), an address with a street, coordinates, and no earlier request: whichever of the
payment (step 1), the date pick (step 2) or the address save (step 3) completes the set fires it. For groups C to H,
the address save with Booking status below G2_TRIGGERED and the payment recorded.

**Booking Confirmed.** A booking is Booking Confirmed when its payment is complete, its install date selected and
its address entered; it is then sent as the connection request. The code marks that moment here, on both paths: the
booking service treats sending the request as Booking Confirmed and moves Customer booking state to
AWAITING_CSP_ACTION. The order of payment, date and address, and whether the date comes before the request, differ
by booking flow: a design choice of the flow; may change. How each flow reaches the request:
- **Payment.** The request trigger stands in for "payment complete" by reading Booking status, not Booking payment
  status, so a booking can be sent with its payment unrecorded (ISS-BOOKING-69).
- **Date, live J groups (J3, J4N, J4R, J5N, J5R).** The trigger does not wait for a date: a design choice of the
  flow; may change. These groups reach
  CUSTOMER_SLOT_CONFIRMED at the payment, so a booking whose address is on file before the date pick is sent at the
  payment (or the address save) with no date; the date follows later and TAS parks it until a task exists. I3
  reaches CUSTOMER_SLOT_CONFIRMED only at the date pick, so its request always carries a date.
- **Date, groups C to H.** No date is selected before the request: the legacy address gate sends it at the address
  save, and the CSP proposes the date afterwards (`address-to-install`). A design choice of the flow; may change.
- **The "booking confirmed" message** can go without a request (terminology file §4).

| Exit | Connection | Customer booking state | Next |
|---|---|---|---|
| Accepted | (new) → REQUESTED | PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION | `address-to-install` (allocation) |
| An open request or install already exists for the customer | the open connection is returned; nothing new | as above | `address-to-install` |
| Refused: outside every zone | none | AWAITING_CSP_ACTION all the same; delay and breach messages follow on the date | step 5, at the 14-day cap |
| The call fails | none | AWAITING_CSP_ACTION all the same | step 5, at the 14-day cap |

This is the hand-off: from here the booking belongs to `address-to-install`, except its refunds (step 6).

**Owners of the truth here.** The booking service decides when to ask. Connection Lifecycle OS owns the connection
and, through Capacity Coverage OS, whether the location is in a zone.

## 2. Flow

```mermaid
sequenceDiagram
    participant BS as Booking service
    participant GS as Genie serviceability
    participant CL as Connection Lifecycle OS
    participant CC as Capacity Coverage OS
    participant DA as Demand Allocation OS
    participant MO as Message orchestrator
    BS->>BS: request trigger: status, street, coordinates, not yet sent
    opt no ranked CSP list on the booking
        BS->>GS: promise for the location
        GS-->>BS: ranked CSP list
    end
    BS->>CL: connection request: customer, address, location, ranked CSPs
    BS->>BS: request latched (sent once)
    BS->>BS: Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION
    Note over BS: zero-action window and slot-day check-ins armed; reminders cancelled
    CL->>CC: which zone holds this location?
    alt inside a zone
        CC-->>CL: zone
        CL->>CL: Connection: (new) → REQUESTED, request expiry armed
        CL->>DA: connection requested, with the ranked CSP list
        Note over DA: allocation and routing (address-to-install)
    else outside every zone
        CC-->>CL: none
        CL-->>BS: refused
        Note over BS: only logged; nothing tells the customer
    end
    BS->>MO: acknowledgement, confirmation card, "finding an engineer" (sent at the address save either way)
```

Actions:
1. The booking service's request trigger finds the set complete, fills the ranked CSP list from Genie
   serviceability if the booking has none, and sends the connection request once.
2. It latches the request and moves Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION, whatever
   Connection Lifecycle OS answers.
3. Connection Lifecycle OS resolves the zone and creates Connection: (new) → REQUESTED; Demand Allocation OS starts
   routing (`address-to-install`).

Business branches:
- **Outside every zone.** Connection Lifecycle OS refuses; the booking service only logs it. The customer has been
  told "booking confirmed" and "finding an engineer". The timers armed for a sent request still run: on the install date the
  slot-day check-ins tell the customer a Technician is pending; at the end of that day the confirmed-date breach moves
  Booking status: CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED and sends a delay message (cancel popup
  hidden); at 48 hours the zero-action message. A date the chat then offers to re-pick moves the status back to
  CUSTOMER_SLOT_CONFIRMED, but the request trigger is latched, so no request follows. The 14-day cap's cancel and
  refund end it → [step 5](05-cancellation.md).
- **The call fails** (network, service down). The same as above: no retry, the latch is set.
- **An open connection exists** for the customer. Connection Lifecycle OS returns it and creates nothing.
- **Payment not recorded.** The trigger reads Booking status, not the payment: a live J group booking dated
  before its payment was recorded is sent as if paid. With no first-payment time there is no 14-day cap; if the
  payment then lands, it resets Customer booking state to PAID_NOT_CONFIRMED and arms a day-5 auto-close against the
  requested booking ([step 1](01-booking-fee-paid.md)).
- **Legacy address gate.** The same request, sent from the legacy save; it also moves Booking status to G2_TRIGGERED
  and arms the legacy two-day partner-interest timers.

## 3. Rules, timers and money

- **What the request checks.** Booking status (as "paid"), a street, coordinates, and its own latch. Not Booking
  payment status, not the date, not coverage.
- **One send.** The request is sent once; any failure or refusal is only logged. The 14-day cap is the only backstop,
  and only for bookings that ran the payment handler.
- **What the request carries.** The customer account (made in the user registry if missing), the address and
  location, the ranked CSP list from booking time (unresolved partners are dropped by Connection Lifecycle OS), and a
  fixed plan number. A "booking fee confirmed" flag goes as false and nothing reads it.
- **Timers.** Request expiry (7 days, code default) on the connection; the zero-action window (48 hours) and the
  slot-day check-ins on the booking. Values: [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Money.** None moves.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| What the request waits for | status, street, coordinates (booking service code) | Engineering | Whether an unpaid or undated booking reaches a CSP |
| Retry of a failed or refused request | none | Engineering | Whether a lost request is noticed before day 14 |
| Zones | Capacity Coverage OS | Other workflows | Which requests are accepted |
| Ranked CSP list | Genie serviceability's promise | Engineering | Which CSPs routing considers |

## 5. Upstream, downstream and interfaces

- **Feeds it:** steps 1 to 3.
- **Why it exists:** it hands the booking to the CSP platform.
- **Depends on it:** everything in `address-to-install`; without a REQUESTED connection no CSP sees the booking.
- **Systems touched:** booking service, user registry, Genie serviceability, Connection Lifecycle OS, Capacity
  Coverage OS, Demand Allocation OS, message orchestrator.
- **Other workflows:** `address-to-install` takes the connection; `serviceability-waitlist` would own a paid booking
  outside every zone, but nothing hands it over.

## 6. Design hazards

- ISS-INSTALL-01 · Connection Lifecycle OS takes connection requests from any caller · must not read a request as the
  customer's own or extend that route.
- ISS-BOOKING-69 · the request goes for a booking whose payment is not recorded · must not use the request trigger as
  a payment check.

## 7. Unknowns

- How many paid bookings never get a connection, and why (refusals, failed calls). Settles: booking data joined to
  Connection Lifecycle OS data.
- Whether a team works out-of-zone paid bookings before the 14-day cap. Settles: Wiom Ops team.
