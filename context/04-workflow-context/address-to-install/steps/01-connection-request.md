# Step 1 · The connection request reaches the CSP side

Workflow step 1 of 7 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** `booking-fee-to-address` sends the connection request once the address is in: Booking status:
G2_TRIGGERED (legacy groups) or CUSTOMER_SLOT_CONFIRMED (live groups, with or without a date on the booking), and
Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION in the same moment.

**Booking Confirmed.** Payment complete, install date selected and address entered; the booking is then sent as the
connection request, and the code treats the send as Booking Confirmed. It never checks the date: for the legacy
groups the CSP proposes the date after the request ([step 3](03-install-date.md)), and for groups J3, J4N, J4R,
J5N and J5R a booking whose address is on file before the date pick is sent with no date. Where the code
differs, and why: `booking-fee-to-address`, step 4.

| Exit | Connection (Connection Lifecycle OS) | Allocation (Demand Allocation OS) | Next |
|---|---|---|---|
| Request accepted | (new) → REQUESTED | (new) → UNASSIGNED, routed at once | [step 2](02-csp-allocation.md) |
| An open connection already exists for the customer | the open one, unchanged | unchanged | wherever that connection is |
| Location outside every zone, or the send failed | none | none | nothing moves until the 14-day cap in `booking-fee-to-address` |

**Feeds it:** the booking's address, location, ranked CSP list and customer account from `booking-fee-to-address`.

**Owners of the truth here.** Connection Lifecycle OS owns the connection and, through Capacity Coverage OS, whether
the location sits in a zone. The booking service owns the booking and keeps no record of whether the request landed.

## 2. Flow

```mermaid
sequenceDiagram
    participant BS as Booking service
    participant CL as Connection Lifecycle OS
    participant CC as Capacity Coverage OS
    participant GW as CSP gateway
    participant DA as Demand Allocation OS
    participant CU as Customer
    BS->>BS: Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION
    BS->>CU: booking-confirmed message (sent by booking-fee-to-address)
    BS->>CL: connection request with location and ranked CSP list, sent once
    CL->>CL: source must read the customer app; reuse any open connection
    CL->>CC: which zone holds this location?
    alt inside a zone
        CC-->>CL: zone
        CL->>GW: turn the ranked list's partner numbers into CSP identifiers
        CL->>CL: Connection: (new) → REQUESTED, request expiry armed
        CL->>DA: connection requested, with the ranked list
        DA->>DA: Allocation: (new) → UNASSIGNED, then routing (step 2)
    else outside every zone
        CC-->>CL: none
        CL-->>BS: refused; the booking service only logs it
        Note over CU: sent "booking confirmed"; nothing changes until the 14-day cap
    end
    Note over BS: zero-action window (48 hours) and date-day check-ins armed
```

Actions:
1. `booking-fee-to-address`'s request trigger moves Customer booking state to AWAITING_CSP_ACTION and sends the
   connection request once, logging any failure.
2. Connection Lifecycle OS checks the zone and creates Connection: (new) → REQUESTED. It re-keys the ranked CSP
   list to CSP identifiers, dropping any it cannot resolve.
3. Demand Allocation OS creates Allocation: (new) → UNASSIGNED and routes at once → [step 2](02-csp-allocation.md).

Business branches:
- **A date picked before any task exists.** For the live groups the date can come after the request. The booking
  service sends it to TAS anyway; TAS parks it and retries until a task exists ([step 3](03-install-date.md)).
- **Outside every zone.** The request is refused and the refusal reaches nobody. The customer has been sent the
  "booking confirmed" message; the booking waits for the 48-hour delay message (sent only inside working hours) and the
  14-day cap's cancel and refund.
- **The send fails.** The same as outside every zone: nothing retries it.
- **A second request** for a customer with an open connection returns that connection and creates nothing.

## 3. Rules, timers and money

- **One send, no retry.** The request is a single call whose failure is only logged; the booking service has no
  marker that it landed. The 14-day cap in `booking-fee-to-address` is the only backstop.
- **The ranked list filters, it does not rank.** Demand Allocation OS uses it only to limit the zone's CSPs
  ([step 2](02-csp-allocation.md)). If none of its partners resolve, the whole zone is eligible.
- **The request carries** the location, the address line, a fixed plan number and a booking-fee flag that nothing
  reads.
- **Timers that start here:** the request expiry (7 days, code default), the zero-action window (48 hours) and the
  date-day check-ins; values in [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Money.** None moves.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Request expiry | 7 days (code default; prod UNKNOWN) | Engineering | How long a connection can wait for a CSP before it ends with a refund |
| Zones | Capacity Coverage OS | Wiom Ops team (other workflows) | Which requests are accepted |
| Retry of a failed request | none in code | Engineering | Whether a lost request is ever re-sent |

## 5. Upstream, downstream and interfaces

- **Feeds it:** `booking-fee-to-address` (the request trigger, the address, the ranked list from Genie
  serviceability).
- **Why it exists:** the CSP platform needs a located connection before it can offer the booking to a CSP.
- **Depends on it:** every later step; without a REQUESTED connection nothing reaches a CSP. TAS reads the booking
  live when it creates the install task ([step 2](02-csp-allocation.md)).
- **Systems touched:** booking service, Connection Lifecycle OS, Capacity Coverage OS, CSP gateway (identifier
  lookup), Demand Allocation OS.
- **Other workflows:** `serviceability-waitlist` would own a paid booking outside every zone; no code hands it over.

## 6. Design hazards

- ISS-INSTALL-01 · Connection Lifecycle OS takes connection requests and cancellations from any caller · must not
  extend those routes or read a request as the customer's own.

## 7. Unknowns

- How many requests are refused or lost, and how long those customers wait. Settles: booking data joined to
  Connection Lifecycle OS data.
- The request expiry value in prod. Settles: Connection Lifecycle OS's parameter store.
