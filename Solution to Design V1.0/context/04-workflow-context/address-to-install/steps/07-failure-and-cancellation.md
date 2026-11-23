# Step 7 · Failure, cancellation and the deposit refund

Workflow step 7 of 7 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** Any open install from steps 2 to 6. A CSP's failure report or the install deadline ends the install task;
Connection Lifecycle OS then retries with another CSP or closes the booking. A cancel from the customer or the booking
service ends the connection and the task. `booking-fee-to-address` owns the booking fee and its refund on every
cancellation; this step owns what a failure or cancel does to the connection, the task and the install-day money.

| Exit | Install task | Connection | Booking status | Next |
|---|---|---|---|---|
| Install failed, tries left | INSTALLATION_REPORTED_FAILED or CANCELLED_BY_UPSTREAM | REQUESTED | unchanged | [step 2](02-csp-allocation.md) (another CSP) |
| Tries exhausted, or no CSP findable | as above, or none | PENDING_DEACTIVATION, or REQUESTED | UNSERVICEABLE_V2 | refunds; end |
| Request expired | none open | DEACTIVATED | UNSERVICEABLE_V2, unless the install marker reads VERIFY_HAPPY_CODE | refunds; end |
| Customer cancelled | CANCELLED_BY_CUSTOMER | DEACTIVATED (before acceptance) or PENDING_DEACTIVATION (after) | BOOKING_CANCELLED or UNSERVICEABLE_V2 | refunds (`booking-fee-to-address` for the fee); end |
| Booking service's own cancel (the 14-day cap) | CANCELLED_BY_UPSTREAM | DEACTIVATED or PENDING_DEACTIVATION | UNSERVICEABLE_V2 | refunds; end |
| CSP exits the platform | CANCELLED_BY_UPSTREAM | PENDING_DEACTIVATION | unchanged until the 14-day cap | the cap's cancel and refund |

**Feeds it:** a CSP's failure report, the install deadline, a customer's cancel, the booking service's timers, Exit
OS.

**Owners of the truth here.** Connection Lifecycle OS decides retry or closure after a failure. The booking service
decides and records refunds. The legacy payment service (code not in the snapshot) moves the money.

## 2. Flow

```mermaid
sequenceDiagram
    participant CSP as CSP app
    participant TAS
    participant CL as Connection Lifecycle OS
    participant DA as Demand Allocation OS
    participant BS as Booking service
    participant PAY as Legacy payment service
    participant CU as Customer
    alt CSP reports it cannot do the install, or the install deadline passes
        CSP->>TAS: CSP app: decline or report it cannot be done
        TAS->>TAS: Install task: TECHNICIAN_ASSIGNED → INSTALLATION_REPORTED_FAILED
        TAS->>CL: install failed
        TAS->>BS: task cancelled, with "further attempts" read from Connection Lifecycle OS
        alt tries left
            CL->>CL: Connection: PENDING_INSTALL → REQUESTED
            CL->>DA: retry
            DA->>DA: Allocation: ACCEPTED → UNASSIGNED, reroute (step 2)
            Note over BS,CU: logged only; nothing tells the customer
        else tries exhausted (the fourth failure, code default)
            CL->>CL: Connection: PENDING_INSTALL → PENDING_DEACTIVATION
            CL->>BS: closure, attempts exhausted
            BS->>BS: Booking status: INSTALLATION_ROHIT_ASSIGNED → UNSERVICEABLE_V2
            BS->>BS: Customer booking state: AWAITING_CSP_ACTION → CANCELLED_REFUND_INITIATED
        end
    else no CSP findable
        DA->>CL: routing failure
        CL->>BS: closure, no CSP findable (connection stays REQUESTED)
        Note over CL,BS: 7 days later the request expiry sends a second closure
    end
    BS->>PAY: refund requests: booking fee (booking-fee-to-address), installation payment, deposit
    BS->>CU: cancel message quoting the refund amount
    PAY->>BS: deposit refund completed (its "started" answer is dropped)
    BS->>BS: Booking payment status: INSTALLATION_PAYMENT_RECEIVED → COMPLETED_REFUND
```

Cancels from the customer or the booking service:

```mermaid
sequenceDiagram
    participant CU as Customer
    participant BS as Booking service
    participant CL as Connection Lifecycle OS
    participant TAS
    participant DA as Demand Allocation OS
    participant CSPAPP as CSP app
    alt customer cancels (booking-fee-to-address's action)
        CU->>BS: Customer app: cancel the booking
        BS->>CL: customer cancellation, customer source
    else the 14-day cap or another booking service closure
        BS->>BS: Booking status: INSTALLATION_ROHIT_ARRIVED → UNSERVICEABLE_V2
        BS->>CL: customer cancellation, system source
    end
    alt connection still REQUESTED (main path before the Technician is named)
        CL->>CL: Connection: REQUESTED → DEACTIVATED
        CL->>DA: connection deactivated
        DA->>DA: Allocation: ASSIGNED → RELEASED
        CL->>TAS: connection deactivated, with the source
    else connection PENDING_INSTALL
        CL->>CL: Connection: PENDING_INSTALL → PENDING_DEACTIVATION
        CL->>TAS: deactivation started, with the source
    end
    TAS->>TAS: Install task: FEE_COLLECTION_PENDING → CANCELLED_BY_CUSTOMER, or → CANCELLED_BY_UPSTREAM for a system source
    TAS->>CSPAPP: cancel event via the CSP notification service and push provider; the card turns to a closed state
```

Actions:
1. A failure arrives from the CSP (a report after acceptance) or from TAS's install deadline. TAS ends the task and
   tells Connection Lifecycle OS and the booking service.
2. Connection Lifecycle OS retries with another CSP while tries remain, or moves the connection to
   PENDING_DEACTIVATION and sends the booking service a closure.
3. On a closure the booking service cancels with a full refund: Booking status: → UNSERVICEABLE_V2; refund requests
   for every leg it holds a transaction for; a cancel message to the customer quoting the refund amount (booking payment, installation payment and deposit).
4. A cancel from the customer or the booking service ends the connection and the task; the refund of the booking fee
   is `booking-fee-to-address`'s, the installation payment and deposit refunds are this step's.

Business branches (the paths that end an install or a booking after the request):

| Path | Starts it | Install task | Connection | Booking and refund |
|---|---|---|---|---|
| CSP failure report, tries left | CSP app: decline or report it cannot be done, after acceptance | INSTALLATION_REPORTED_FAILED | PENDING_INSTALL → REQUESTED | none; reroute; the customer is not told |
| Install deadline | 72 hours after the end of the date, with the connection-info step not done | CANCELLED_BY_UPSTREAM | as above | as above; counts as a no-show in Quality OS once a Technician was named |
| Tries exhausted | A failure when the count is already at the limit; an unbound task completion handshake also counts | as above | PENDING_INSTALL → PENDING_DEACTIVATION | UNSERVICEABLE_V2, full refund |
| No CSP findable | Routing failure limit while REQUESTED | none open | stays REQUESTED | UNSERVICEABLE_V2, full refund; a second closure 7 days later (ISS-INSTALL-17) |
| Request expiry | 7 days at REQUESTED | none open | REQUESTED → DEACTIVATED | full refund unless the payment status is already negative or the install marker reads VERIFY_HAPPY_CODE; a marker that moved back after a task completion handshake no longer counts ([step 6](06-handshake-and-completion.md)) |
| Task cancelled, final | A task-cancelled message that says no further attempts | — | unchanged | UNSERVICEABLE_V2, full refund |
| Customer cancel | `booking-fee-to-address`'s cancel, at any status | CANCELLED_BY_CUSTOMER | REQUESTED → DEACTIVATED, or PENDING_INSTALL → PENDING_DEACTIVATION | BOOKING_CANCELLED (deposit refunded) or UNSERVICEABLE_V2 on a booking marked unserviceable, older records only (no deposit refund) |
| 14-day cap | `booking-fee-to-address`'s timer, even mid-install | CANCELLED_BY_UPSTREAM | as for a customer cancel | UNSERVICEABLE_V2, full refund |
| Day-5 auto-close | `booking-fee-to-address`'s timer, which the connection request leaves armed; it acts once a booking payment recorded after the request moves Customer booking state back to PAID_NOT_CONFIRMED, even with a Technician named, while Booking status is below NETBOX_CONFIGURED (ISS-BOOKING-76 in that folder covers its clock) | CANCELLED_BY_UPSTREAM | as for a customer cancel | UNSERVICEABLE_V2, full refund |
| Wiom-side cancel | A cancel route or message; no Wiom Hub screen sends it | CANCELLED_BY_UPSTREAM | as above | BOOKING_CANCELLED; the fee less a ₹15 charge unless 3 days past the preferred date; the deposit recorded but not sent on that partial refund (ISS-INSTALL-13) |
| CSP exits the platform | Exit OS's CSP-wide deactivation | CANCELLED_BY_UPSTREAM | REQUESTED, PENDING_INSTALL → PENDING_DEACTIVATION | nothing until the 14-day cap |

- **Cancel on site** has no sender in any app; if sent, it would leave the connection and allocation as they were.
- **A cancel after the task completion handshake.** Connection Lifecycle OS refuses a cancellation once the connection
  is ACTIVE; the booking service has already cancelled and refunded by then.

## 3. Rules, timers and money

- **Who owns which refund.** The booking-fee refund on every path is `booking-fee-to-address`'s. This step owns the
  install-day money: the customer security deposit and the J4 and J5 groups' installation payment.
- **The deposit refund.** On a full refund (every system path, and the customer's own cancel on every booking but
  older ones marked unserviceable) the booking service asks the payment service to refund the deposit transaction.
  On a partial refund it
  records the deposit refund amount and sends nothing (ISS-INSTALL-13). The payment service's "refund started" answer
  for the deposit uses a key the booking service drops; its "refund completed" answer is recorded when the transaction
  matches.
- **The installation payment** is refunded in full on every cancel run; neither its started nor its completed answer
  is ever recorded on the booking.
- **No ledger.** Each closure path refunds again; nothing checks for an earlier cancel beyond Booking status or
  Booking payment status, depending on the handler (ISS-INSTALL-17; ISS-BOOKING-18 in `booking-fee-to-address`).
- **The further-attempts flag** on a task-cancelled message is read from Connection Lifecycle OS's count; a missing
  value reads as further attempts. With further attempts the booking service only logs it.
- **What the customer is told.** Nothing when a CSP declines, fails or times out and the booking reroutes. On a
  closure, one cancel message quoting the refund amount: the booking payment, installation payment and deposit it asks to refund.
- **What the CSP is told.** The task's card turns grey on the home feed for 7 days, then the archive up to 30; a system
  cancel reads "cancelled by the system", with no reason. TAS's customer-cancel and upstream-cancel events go to the
  push provider for the owner and Admins, with the reason code; which become pushes, and their words, is campaign
  config (UNKNOWN). The install deadline's cancel and a failure report send no such event. The named Technician gets
  none. After a failure report the Technician App shows a red "time has run out" banner with no button and no
  reason; after a cancel it may still show the task as new ([01-actions.md](../01-actions.md#technician)).
- **Who sees the install-day refunds.** By owner ruling the Wiom CX team handles refunds. Wiom Hub's Booking Detail
  shows Booking payment status under a booking-fee label, so a completed deposit refund reads as the booking fee's;
  the installation-payment refund shows nowhere; the Refund Requests queue holds plan refunds only. No Hub screen
  re-sends either refund ([01-actions.md](../01-actions.md#wiom-cx-team)).
- **After a failure** Connection Lifecycle OS clears the CSP; Demand Allocation OS writes a permanent refusal only
  when the CSP reported the failure, a cooldown, and reroutes.
- **Deactivations never finish.** Nothing moves a connection out of PENDING_DEACTIVATION in this workflow, so its
  allocation is never released.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Install tries | 3 retries, so the fourth failure ends the booking (code default) | Engineering | How many CSPs can fail before the booking ends |
| Request expiry | 7 days (code default) | Engineering | When an unrouted connection ends with a refund |
| Closure switch | on (code default) | Engineering | Whether exhaustion and no-CSP closures reach the booking service at all |
| Service charge on a partial refund | ₹15 (code default) | Engineering | What a Wiom-side cancel keeps |
| Deposit on a partial or unserviceable refund | not sent (code) | Engineering | Whether the customer loses the deposit |

## 5. Upstream, downstream and interfaces

- **Feeds it:** every earlier step's failures and timers; `booking-fee-to-address`'s cancels, 14-day cap and day-5
  auto-close; Exit OS.
- **Why it exists:** a booking that cannot be installed must end with the customer's money back.
- **Depends on it:** the legacy payment service's refunds; Demand Allocation OS's and Capacity Coverage OS's counts (a
  PENDING_DEACTIVATION connection never finishes); Quality OS's install outcomes.
- **Systems touched:** CSP app, TAS, Connection Lifecycle OS, Demand Allocation OS, booking service, legacy payment
  service, message orchestrator, CSP notification service and push provider (cancel events), Wiom Hub (read only).
- **Other workflows:** `booking-fee-to-address` (the fee refund and the cancel screens); `netbox-recovery` refunds the
  deposit at a later exit, not here; `install-decline-exit`.

## 6. Design hazards

- ISS-INSTALL-17 · a booking that found no CSP is closed twice, and each closure refunds · must not add a closure or
  refund path without one shared refund record.
- ISS-INSTALL-13 · deposit refunds are recorded but not sent on a partial refund, and their results never reach the
  booking · must not read the stored deposit refund as paid.
- ISS-BOOKING-18 (`booking-fee-to-address`) · several cancel paths each send a refund with no already-cancelled guard
  · must not add a cancel path without one shared refund record.
- ISS-BOOKING-20 (`booking-fee-to-address`) · an open route fires the cap closure and another writes any status ·
  must not rely on either.
- ISS-BOOKING-76 (`booking-fee-to-address`) · the day-5 auto-close and the 14-day cap count from the account's first
  payment, and a late or new booking payment re-arms the day-5 close after the connection request · must not rely on
  "the request went" or "a Technician is named" to keep these timers from cancelling and refunding.
- ISS-INSTALL-01 · anyone can send Connection Lifecycle OS a customer cancellation · must not treat it as the
  customer's act.

## 7. Unknowns

- Whether the legacy payment service refuses a second refund of the same transaction. Settles: its code and refund
  records.
- How many bookings end on each path, and how many refunds complete. Settles: booking and payment data.
- How the Wiom CX team learns whether a deposit or installation-payment refund arrived, with no Hub view of either.
  Settles: Wiom CX team.
- Whether a team works stranded bookings (PENDING_DEACTIVATION, an exited CSP's installs) before the 14-day cap.
  Settles: Wiom Ops team.
