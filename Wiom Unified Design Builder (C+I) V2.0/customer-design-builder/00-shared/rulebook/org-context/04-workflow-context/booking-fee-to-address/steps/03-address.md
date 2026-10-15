# Step 3 · Address

Workflow step 3 of 6 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** The chat's address request: after the date pick (live groups), or after the payment (groups C to H and
older paths). Booking status: CUSTOMER_SLOT_CONFIRMED (live groups), VERIFIED or ADDRESS_PENDING (groups C to H); Customer
booking state: PAID_NOT_CONFIRMED.

| Exit | Booking status | Address | Next |
|---|---|---|---|
| Live group: address with a landmark saved | CUSTOMER_SLOT_CONFIRMED | house, street, locality, landmark (stored as the street), location, optional voice note | step 4 (the request trigger) |
| Groups C to H: address saved | G2_TRIGGERED | as above | step 4 |
| No address before the day-5 auto-close fires | unchanged | none | step 5 |

**Feeds it:** the address request message; the phone's location. **Owners of the truth here.** The booking service
owns the address. The location's coverage is decided later, by Connection Lifecycle OS's zone lookup (step 4).

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant APP as Customer app
    participant BS as Booking service
    participant MO as Message orchestrator
    MO->>APP: address request with a button
    CU->>APP: Chat: save the address
    APP->>BS: address save: house, street, locality, location (no landmark yet)
    Note over BS: no street yet, so nothing else runs
    CU->>APP: landmark type, landmark, optional voice note
    APP->>BS: address save again, landmark as the street
    BS->>BS: Booking refund timer: → ADDRESS_VERIFIED
    alt live groups
        BS->>BS: request trigger (step 4)
        BS->>MO: acknowledgement, confirmation card, support number, "finding an engineer"
    else groups C to H
        BS->>BS: Booking status: VERIFIED → G2_TRIGGERED
        BS->>BS: connection request (step 4)
        BS->>MO: booking-confirmed message
    end
    MO->>APP: chat messages
    APP->>CU: banner reads "Booking done"
```

Actions:
1. The customer opens the address pages from the chat button ([01-actions.md](../01-actions.md#customer)) and
   enters house, street and locality with the phone's location. The app saves this first part at once.
2. The customer picks a landmark type and types the landmark (required), then records a voice note or skips it. The
   app saves the full address; the landmark becomes the address's street. The voice note uploads in the background.
3. With a street on file, the booking service runs the request trigger → [step 4](04-connection-request.md) and sends
   the I and J groups their acknowledgement, confirmation card, support number and "finding an engineer" message.

Business branches:
- **Groups C to H.** The save moves Booking status: VERIFIED, ADDRESS_PENDING → G2_TRIGGERED when the booking is
  paid (or group G or H) and sends the request itself; the Wi-Fi name may have come first (Booking status: VERIFIED →
  ADDRESS_PENDING, through `address-to-install`'s naming action).
- **The customer changes the address** — the "wrong address" cancel reason, or the chat's answer to "edit address",
  which the booking service sends in every state up to the Technician's arrival (its button's mode is template content). The app saves through the location-change route: with a location and a recorded payment it moves
  Booking status to G2_TRIGGERED over any status, sends "booking confirmed" and sends no connection request; for a
  live group the request trigger cannot fire again unless a later date pick writes CUSTOMER_SLOT_CONFIRMED back. The location check's answer is not read, so the flow goes on at
  an unserviceable location. Once a request has gone, after the connection request, nothing tells the CSP side the address moved, but TAS re-reads the booking each time the install detail opens: the CSP app shows the new house line, landmark type, pin and voice note beside the street number, locality and landmark name copied when the task was made, and the Technician App shows the copied address line with the new pin. The connection's zone, its CSP and its stored location stay the old ones, so a move across zones silently sends the allocated CSP to a pin its zone may not hold (`address-to-install` owns those screens).
- **The customer re-saves from the booking details page.** The save route runs again; the request is latched, but
  the acknowledgement, card and "finding an engineer" are sent again.
- **No address.** Reminders every 6 working hours; the day-5 auto-close cancels → [step 5](05-cancellation.md).

## 3. Rules, timers and money

- **What counts as an address.** The request trigger and the legacy gate need a street, which is the landmark; the
  banner needs a house and a street. Coordinates are needed for the request; without them the booking service logs
  an alert and sends nothing.
- **No stage-G2 serviceability check here.** The address pages do not check coverage. The location check on the
  wrong-address path calls the booking service's serviceability check in its stage-G1 form and ignores its answer.
- **Messages.** The confirmation card carries the date, the booking fee, the deposit amount and the first plan's days
  (for group I3, the Acquisition Offer's extra internet days); its wording is outside the code read. It is the
  "booking confirmed" message, meant to mark Booking Confirmed, but it goes whether or not a request was sent or
  accepted.
- **Timers.** The address save cancels the address reminder ladder (which sends nothing anyway). The paid-not-confirmed
  reminders stop only when the request is sent.
- **Money.** None moves.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Landmark required | app (landmark page) | Engineering | Without it no street, so no request |
| Coverage check at the address | none | Engineering | Whether an out-of-zone address is caught before the request |
| Which save route the edit and wrong-address flows use | the location-change route (app) | Engineering | Whether an address change reaches the CSP side or blocks the request |
| Messages after the save | sent to every I and J group booking with a street | Engineering | Whether the customer is told "booking confirmed" before the request is accepted |

## 5. Upstream, downstream and interfaces

- **Feeds it:** the date pick's address request (step 2), or the payment (groups C to H).
- **Why it exists:** the CSP side needs a located address to route and install.
- **Depends on it:** step 4's request; TAS copies the address when it creates the install task and re-reads the booking's live address each time the install detail opens.
- **Systems touched:** customer app, booking service, message orchestrator, storage for the voice note.

## 6. Design hazards

- ISS-BOOKING-03 · the location-change route writes G2_TRIGGERED over any status · must not reuse that route for an
  address change, or read G2_TRIGGERED as "request sent".
- ISS-BOOKING-69 · once the address is in, the request trigger sends an unpaid booking whose status reads
  CUSTOMER_SLOT_CONFIRMED · must not make the address the last check before a CSP is asked.

## 7. Unknowns

- Whether the chat's "edit address" answers carry the edit-mode button (location-change route) or the plain one.
  Settles: the message orchestrator's templates.
- How often voice-note uploads fail. Settles: upload logs.
