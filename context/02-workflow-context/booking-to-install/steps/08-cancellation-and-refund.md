# Step 8 · Cancellation, failure and refund

Workflow step 8 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Any open booking from steps 1 to 7. Ten paths end a booking or an install. The customer's cancel in the app
runs its own routine in the booking service; every Wiom-side and system path shares a second one. They differ in what
they refund and what they tell the other systems.

| Exit | Booking status | Booking payment status | Connection | Install task | Next |
|---|---|---|---|---|---|
| Cancelled, refund asked | BOOKING_CANCELLED or UNSERVICEABLE_V2 | unchanged until the legacy payment service answers, except the customer cancel | DEACTIVATED (before acceptance) or PENDING_DEACTIVATION (after) | CANCELLED_BY_CUSTOMER or CANCELLED_BY_UPSTREAM | refund by the legacy payment service |
| Refund done | as above | COMPLETED_REFUND | as above | as above | end |
| Install failed, tries left | unchanged | unchanged | REQUESTED | INSTALLATION_REPORTED_FAILED or CANCELLED_BY_UPSTREAM | step 3 (another CSP) |

**Feeds it:** a customer's cancel, a CSP's failure report, and the timers of steps 1 to 5.

**Owners of the truth here.** The booking service decides the refund and records it. The legacy payment service (code not in
the snapshot) moves the money. Connection Lifecycle OS decides retry or closure after a failure.

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant CAPP as Customer app
    participant CSP as CSP app
    participant TAS
    participant CL as Connection Lifecycle OS
    participant DA as Demand Allocation OS
    participant BS as Booking service
    participant PAY as Legacy payment service
    alt customer cancels
        CU->>CAPP: Customer app: cancel the booking
        CAPP->>BS: cancel with a reason
        BS->>BS: Booking status: CUSTOMER_SLOT_CONFIRMED → BOOKING_CANCELLED
        BS->>BS: Booking payment status: BOOKING_AMOUNT_VERIFIED → COMPLETED_REFUND
        BS->>CL: customer cancellation
        CL->>CL: Connection: PENDING_INSTALL → PENDING_DEACTIVATION
        CL->>TAS: deactivation started, by the customer
        TAS->>TAS: Install task: AWAITING_TECHNICIAN_ASSIGNMENT → CANCELLED_BY_CUSTOMER
    else CSP reports it cannot do the install
        CSP->>TAS: CSP app: decline or report it cannot be done
        TAS->>TAS: Install task: TECHNICIAN_ASSIGNED → INSTALLATION_REPORTED_FAILED
        TAS->>CL: install failed
        alt tries left
            CL->>CL: Connection: PENDING_INSTALL → REQUESTED
            CL->>DA: retry
            DA->>DA: Allocation: ACCEPTED → UNASSIGNED, reroute (step 3)
            TAS->>BS: task cancelled, further attempts expected
        else tries already at the limit (the fourth failure, code default)
            CL->>CL: Connection: PENDING_INSTALL → PENDING_DEACTIVATION
            CL->>BS: closure, attempts exhausted
            BS->>BS: Booking status: INSTALLATION_ROHIT_ASSIGNED → UNSERVICEABLE_V2
        end
    else a booking service timer fires (day 5, 14-day cap)
        BS->>BS: Booking status: VERIFIED → UNSERVICEABLE_V2
        BS->>BS: Customer booking state: PAID_NOT_CONFIRMED → CANCELLED_REFUND_INITIATED
        BS->>CL: customer cancellation, system source
    end
    BS->>PAY: refund requests: booking fee, installation payment, deposit
    PAY->>BS: refund started, then completed (booking-fee leg only)
    BS->>BS: Booking payment status: INITIATED_REFUND → COMPLETED_REFUND
    BS->>CAPP: refund completed message
```

Actions:
1. A cancel arrives from the customer, a CSP failure, Connection Lifecycle OS or a booking service timer.
2. The booking service cancels: Booking status: → BOOKING_CANCELLED (customer at a serviceable location, Wiom-side
   cancel) or → UNSERVICEABLE_V2 (every system path, and a customer at an unserviceable location). It clears the
   address, date, Wi-Fi name, group and marker.
3. The booking service sends refund requests to the legacy payment service and tells Connection Lifecycle OS, which ends or
   parks the connection; TAS closes the install task.
4. The legacy payment service reports the booking-fee refund started and completed; the booking service records Booking
   payment status and sends a "refund completed" chat message.

Business branches (the ten paths):

| Path | Starts it | Booking status | Refund | Connection |
|---|---|---|---|---|
| Customer cancel, serviceable | Customer app: cancel the booking | BOOKING_CANCELLED | Booking fee and installation payment in full, deposit if paid; payment status written refunded at once | REQUESTED → DEACTIVATED, or PENDING_INSTALL → PENDING_DEACTIVATION |
| Customer cancel, unserviceable | The same, at an unserviceable location | UNSERVICEABLE_V2 | Booking fee and installation payment; **no deposit** | as above |
| Wiom-side cancel | A cancel route or cancel message; no Wiom Hub screen sends it | BOOKING_CANCELLED | Booking fee less a ₹15 charge (code default) unless 3 days past the preferred date; installation payment in full; deposit only on a full refund | as above |
| Day-5 auto-close | No address within 5 days of the booking payment ([step 2](02-address-and-request.md)); never for group H | UNSERVICEABLE_V2 | Full | as above |
| 14-day cap, older 14-day refund entry | 14 days after the booking payment; never for group H. The cap stops an install under way: its system cancellation ends the install task | UNSERVICEABLE_V2 | Full: booking payment, installation payment, deposit | as above |
| No CSP findable | Routing failure limit while REQUESTED ([step 3](03-csp-allocation.md)) | UNSERVICEABLE_V2 | Full | stays REQUESTED |
| Install tries exhausted | A failure when the try count is already at the limit: the fourth failure (code default); an unbound reading also counts | UNSERVICEABLE_V2 | Full | PENDING_INSTALL → PENDING_DEACTIVATION |
| Request expiry | 7 days at REQUESTED | UNSERVICEABLE_V2 | Full, unless the Handshake is recorded: after an unbound Handshake ([step 7](07-handshake-and-completion.md)) the booking service skips the cancel and refund | REQUESTED → DEACTIVATED |
| Task cancelled, final | A task-cancelled message without the further-attempts flag | UNSERVICEABLE_V2 | Full | unchanged |
| Install deadline | Passes with the connection-info step not done ([step 5](05-technician-and-arrival.md)) | unchanged while tries remain | none; a reroute | PENDING_INSTALL → REQUESTED |

- **Cancel on site** has no sender in any app; if sent, it would leave the connection and allocation as they were.
- **A customer asks for a call** instead of cancelling: Cancel call request: (new) → REQUESTED; nobody works it.

## 3. Rules, timers and money

- **Full or partial.** The Wiom-side and system routine refunds the booking fee in full when the location is unserviceable, when the
  preferred date is 3 or more days past, or when the caller forces it (every lifecycle and closure path); otherwise
  less a ₹15 service charge (code default). The installation payment is refunded in full every time. The deposit is
  refunded only on a full refund. The customer cancel follows its own rules (table above).
- **What the customer is told.** Before cancelling, the app warns that the fee will not be refunded; before paying,
  the app promised it would be. After a customer cancel a chat message gives the refund amount. On request the chat
  answers "check refund status" from Booking payment status, so it says completed at once, then initiated when the
  legacy payment service starts the refund, then completed again; a second message arrives when the booking-fee refund
  completes. A lifecycle closure message quotes the total
  paid, which can differ from what is refunded.
- **What the CSP is told.** A final install stays on the CSP app's home feed as a greyed card for 7 days, then in the
  archive up to 30; a system cancel reads "Booking cancelled by the system", with no reason line. The Technician's app may still show it as a new
  task.
- **Refund records.** The customer cancel writes Booking payment status: COMPLETED_REFUND at once, before any
  refund exists, so the field does not mean money returned. Results for the booking-fee and deposit transactions are
  recorded when they match; the deposit leg's started message uses a key the booking service drops, and the
  installation-payment leg is never recorded. Customer booking state is moved only by lifecycle paths,
  never by a customer or Wiom-side cancel, and never reaches CANCELLED_REFUNDED.
- **After a failure** Connection Lifecycle OS clears the CSP and Demand Allocation OS reroutes with a cooldown; the
  customer is not told a CSP dropped out.
- **Conditions** for each move: [02-lifecycles.md](../02-lifecycles.md#booking).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Service charge on a partial refund | ₹15 (code default) | Engineering | What a Wiom-side cancel keeps |
| Full-refund rule | unserviceable, 3 days past the preferred date, or forced (code) | Engineering | Who gets money back |
| Deposit on a partial or unserviceable refund | not refunded (code) | Engineering | Whether the customer loses the deposit |
| Install tries | retries allowed before the connection ends: [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks) | Engineering | How many CSPs can fail before the booking ends |
| 14-day cap; day-5 auto-close; request expiry | 14 days; 5 days; 7 days (code default) | Engineering | When an unfinished booking is ended |

## 5. Upstream, downstream and interfaces

- **Feeds it:** every earlier step's timers and the CSP's failure reports.
- **Why it exists:** the booking fee is refundable if internet is not installed.
- **Depends on it:** the legacy payment service's refunds; Connection Lifecycle OS and Demand Allocation OS's counts (a
  PENDING_DEACTIVATION connection never finishes, so its allocation never releases); Quality OS's install outcomes.
- **Systems touched:** customer app, CSP app, booking service, legacy payment service, Connection Lifecycle OS, Demand
  Allocation OS, TAS, message orchestrator, Wiom Hub (read only), customer backend (plan refunds).
- **Other workflows:** `install-decline-exit`; `netbox-recovery` refunds the deposit at a later exit, not here.

## 6. Design hazards

- ISS-BOOKING-18 · several cancel paths each send a refund with no already-cancelled guard · must not add a cancel or
  refund path without one shared refund record.
- ISS-BOOKING-20 · an open route fires the cap closure and another writes any status · must not rely on either.
- ISS-BOOKING-21 · deposit refunds are recorded but not sent, and never sent on an unserviceable cancel · must not
  read the stored deposit refund as paid.
- ISS-BOOKING-22 · group H's refund targets a made-up transaction, and, once the first plan exists, a plan refund can
  refund the booking-fee transaction again · must not refund the booking fee from two systems.
- ISS-BOOKING-05 · anyone can send Connection Lifecycle OS a customer cancellation · must not treat it as the
  customer's act.

## 7. Unknowns

- Whether the legacy payment service refuses a second refund of the same transaction. Settles: its code and refund records.
- How many cancels each path produces, and how many refunds complete. Settles: booking and payment data.
- Who handles a customer who phones to cancel, since no Wiom Hub tool cancels a booking. Settles: Wiom CX team.
