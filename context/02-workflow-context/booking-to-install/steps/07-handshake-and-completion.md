# Step 7 · Handshake and completion

Workflow step 7 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Install task: AWAITING_CUSTOMER_OTP; Booking status: NETBOX_CONFIGURED; the Handshake code made
([step 6](06-on-site-install.md)).

| Exit | Install task (TAS) | Connection | Netbox custody | Customer booking state | Next |
|---|---|---|---|---|---|
| Installed and rated | CONNECTION_ACTIVE | ACTIVE | DEPLOYED | INSTALLED | `recharge-to-isp-renewal`, `earnings` |
| Handshake passed, not yet rated | RATING_PENDING | ACTIVE | DEPLOYED | INSTALLED | waits; no timer |
| Netbox read as unbound | RATING_PENDING | REQUESTED, then DEACTIVATED at request expiry | DEPLOYED | INSTALLED | no refund; the connection record ends while the customer has internet |
| Third wrong code | AWAITING_CUSTOMER_OTP, locked | PENDING_INSTALL | unchanged | unchanged, until the auto-verify | stuck: no app can unlock it |
| Booking side auto-verified | AWAITING_CUSTOMER_OTP | PENDING_INSTALL | unchanged | INSTALLED | the Technician's next code passes |

"Install complete" differs by system; the table of who reads what is in
[02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).

**Feeds it:** the code from step 6; the customer's chat; the bound Netbox.

**Owners of the truth here.** The booking service owns the Handshake code and decides whether a code matches. TAS
owns the install task. Connection Lifecycle OS owns the connection; Asset Custody OS the Netbox; Compensation OS the
install payout.

## 2. Flow

The Handshake:

```mermaid
sequenceDiagram
    participant CU as Customer
    participant CAPP as Customer app
    participant BS as Booking service
    participant TECH as Technician
    participant TAPP as Technician's app
    participant TAS
    participant ACO as Asset Custody OS
    participant CL as Connection Lifecycle OS
    CU->>CAPP: Customer app: rate the visit
    CAPP->>BS: rating
    BS->>BS: Booking status: NETBOX_CONFIGURED → PARTNER_RATED
    BS->>CAPP: the Handshake code, in chat
    CU->>TECH: In person: read the Handshake code to the Technician
    TECH->>TAPP: Technician's app: enter the Handshake code
    TAPP->>TAS: code
    TAS->>BS: does this code match?
    alt match, or the booking side already verified
        BS->>BS: Customer booking state: AWAITING_CSP_ACTION → INSTALLED
        BS-->>TAS: verified
        TAS->>TAS: Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING
        TAS->>ACO: installation signal
        ACO->>ACO: Netbox custody: IDLE → DEPLOYED
        TAS->>CL: installation confirmed
        CL->>CL: Connection: PENDING_INSTALL → ACTIVE, if the Netbox reads bound
    else wrong code
        BS-->>TAS: not verified
        TAS->>TAS: Install task: AWAITING_CUSTOMER_OTP → AWAITING_CUSTOMER_OTP
        Note over TAS: after the third wrong code TAS refuses every code until a resend no app sends
    end
```

What follows a passed Handshake:

```mermaid
sequenceDiagram
    participant CL as Connection Lifecycle OS
    participant DA as Demand Allocation OS
    participant CA as Customer Access Entitlement OS
    participant TAS
    participant QO as Quality OS
    participant RA as Recharge automation
    participant RV as Renewal Validator
    participant CO as Compensation OS
    participant CSP as CSP or Technician
    CL->>DA: connection activated
    DA->>DA: Allocation: ACCEPTED → ACTIVE
    CL->>CA: connection activated
    CA->>CA: Customer access: (new) → CAEO_STATE_BLOCKED
    Note over CA: the first plan's recharge confirmation arrived at the speed test, before this record existed, and was dropped
    TAS->>QO: install outcome CONNECTION_ACTIVE, with the on-time flag
    TAS->>RA: install verification request
    TAS->>TAS: Install task verification: (new) → PENDING
    alt CSP not on the verification list
        RA->>TAS: Install task verification: PENDING → SKIPPED
        RA->>RV: install seed
    else CSP on the list: ISP-renewal photo accepted by a person (recharge-to-isp-renewal)
        RA->>TAS: Install task verification: PENDING → VERIFIED
        RA->>RV: install seed
    end
    RV->>CO: ISP renewal confirmed for the first ISP renewal window
    CO->>CO: install payout credited to the CSP
    CSP->>TAS: Technician's app: rate the customer
    TAS->>TAS: Install task: RATING_PENDING → CONNECTION_ACTIVE
```

Actions:
1. The customer rates the visit in the customer app. The booking service moves Booking status: NETBOX_CONFIGURED →
   PARTNER_RATED and sends the Handshake code in chat ([01-actions.md](../01-actions.md#customer)).
2. The customer reads the code to the Technician, who enters it ([01-actions.md](../01-actions.md#technician)). TAS
   asks the booking service whether it matches.
3. On a match the booking service writes Customer booking state: → INSTALLED, marks the account installed and sends
   welcome messages. TAS moves Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING and signals the install.
4. Asset Custody OS moves the Netbox to DEPLOYED; Connection Lifecycle OS moves Connection: PENDING_INSTALL → ACTIVE;
   Demand Allocation OS moves Allocation: ACCEPTED → ACTIVE; Customer Access Entitlement OS creates Customer access:
   (new) → CAEO_STATE_BLOCKED; Quality OS records the install outcome. The first plan's recharge confirmation reached
   Customer Access Entitlement OS at the speed test, when no record existed, and was dropped; the record starts
   blocked with no entitlement end and stays so until a later recharge (ISS-BOOKING-54).
5. TAS asks the Recharge automation service for the install verification. For a CSP not on its verification list it
   is skipped at once. For a listed CSP the payout waits until the CSP uploads a photo of its ISP renewal for
   this connection and a person accepts it; that check and its loop live in `recharge-to-isp-renewal`. Then the
   Renewal Validator opens the first ISP renewal window and confirms it and Compensation OS credits the install payout (hand-off to `earnings`).
6. The CSP or Technician rates the customer: Install task: RATING_PENDING → CONNECTION_ACTIVE.

Business branches:
- **Wrong code.** TAS allows three tries per issue (code default); the apps show a generic error and no count.
  After the third, TAS refuses every code until a resend, and neither app sends one. The install stays at
  AWAITING_CUSTOMER_OTP: the connection stays PENDING_INSTALL, the Netbox is not deployed, no payout starts. The
  install deadline no longer applies once the connection-info step is done. Only the booking side's auto-verify, which
  TAS never hears of, moves anything.
- **The booking side auto-verifies.** 24 hours after the Wi-Fi password reaches the linked Netbox (any booking but a
  slot-first one with a date on file) or after the first plan (slot-first bookings with a date on file), with no act
  by anyone, the booking service writes INSTALLED. TAS does not hear of it; the Technician's next code, whatever it
  is, passes.
- **The customer has not named the Wi-Fi.** For the live groups the code is held after the rating and sent when the
  name is set.
- **The customer rates again.** The booking service sends the code again on every repeat rating, except for the
  deposit group.
- **The Netbox reads unbound** at installation confirmed: Connection: PENDING_INSTALL → REQUESTED and one more
  install try counted. Nothing else moves. Seven days later the request expiry deactivates the connection and
  releases the allocation; the booking service skips its refund because the Handshake is recorded. The customer keeps
  internet on a connection that reads DEACTIVATED.
- **An upstream cancel after the Handshake.** From RATING_PENDING, a reallocation, enforcement, exit or system
  deactivation still closes the install task as CANCELLED_BY_UPSTREAM, though the connection is active and the payout
  chain has started. A customer cancel cannot reach it (Connection Lifecycle OS refuses a cancellation once the
  connection is ACTIVE), and no app sends an on-site cancel.
- **Nobody rates the customer.** RATING_PENDING has no timer; the CSP app shows "installation complete" and offers no
  action.

## 3. Rules, timers and money

- **The Handshake rests on a 4-digit code** that never changes, that the booking service checks with no try limit,
  and that it treats as passed once its own flag is set. The CSP app titles the code screen with the retired
  Technician bonus.
- **Two ratings.** The customer rates the visit (booking service; stored nowhere; gates the code). The CSP or
  Technician rates the customer (TAS; closes the task; feeds a check on rating and optical power whose result no
  service reads).
- **Completion order.** Wiom Hub's "installed" (the customer's rating) comes before the Handshake. Netbox custody,
  Connection, Allocation, Quality OS's outcome and Customer booking state move at the Handshake; the install task
  closes at the CSP's rating; the payout follows the ISP-renewal verification. "Install complete" by system:
  [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Install payout.** Compensation OS's base payout per install, ₹300 (code default; prod UNKNOWN), credited after the
  Renewal Validator opens the first ISP renewal window and confirms it. For a CSP on the verification list that waits on the CSP's own ISP plan
  renewal for the connection being photographed and accepted by a person: no timer releases it, and a rejected photo
  sends the CSP back to upload again. So the install payout is tied to the CSP's first ISP renewal, in
  `recharge-to-isp-renewal`. The CSP app shows the amount the CSP gateway
  sends. Correction debts are not deducted (ISS-BOOKING-16); the same handler books ISP renewal payouts.
- **What the customer hears next.** A "Netbox ready" or connect message and welcome messages. For a booking with a
  welcome offer, the booking service asks the customer offer service to redeem it, which grants the offer's free
  days as a further plan through the customer backend; whether that plan's confirmation reaches Customer Access
  Entitlement OS after the access record exists (and so opens access) is UNKNOWN. The customer backend
  schedules day-3, day-7 and day-25 events, but the day-3 and day-25 sends are commented out and day 7 only uploads
  usage data; nothing reaches the customer. The installed stage puts the customer on a staff list for an outbound
  welcome call, also on a wrong code. The chat then switches to the after-install view
  ([01-actions.md](../01-actions.md#customer)).
- **Conditions** for each move: [02-lifecycles.md](../02-lifecycles.md#install-task).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Handshake tries per issue; code length | 3; 4 digits (code default) | Engineering | How guessable the Handshake is |
| Handshake auto-verify | 24 hours (code default) | Engineering | Whether the booking side completes without the customer |
| When the code is sent | after the customer's rating, and after naming for the live groups | Engineering | What the customer must do before the Handshake |
| Install verification switch (TAS) and verification list (Recharge automation) | TAS switch on (configuration default); list and "verify all opted-out CSPs" (off) in Recharge automation settings, prod UNKNOWN | Engineering; the list in `recharge-to-isp-renewal` | Which CSPs' install payouts wait for an ISP-renewal photo and a person |
| Install payout rate | see §3 | Engineering (Compensation OS settings) | What the CSP earns per install |
| Rating and optical-power check | rating 4 or more and optical power in range | Engineering | Nothing today: nobody reads it |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 6's setup and first plan.
- **Why it exists:** the Handshake is the customer's confirmation that the install happened.
- **Depends on it:** the CSP's install payout (`earnings`); the first plan's access (`recharge-to-isp-renewal`);
  Netbox custody (`netbox-recovery`); Quality OS's install outcome; the customer's welcome journey.
- **Systems touched:** customer app, Technician's app, CSP app, booking service, TAS, Asset Custody OS, Connection
  Lifecycle OS, Demand Allocation OS, Customer Access Entitlement OS, Quality OS, Recharge automation, Renewal
  Validator, Compensation OS, user registry, IVR, customer backend.
- **Precedent.** Pickup tasks have no customer code; a Netbox swap lets the CSP confirm itself after failed tries.

## 6. Design hazards

- ISS-BOOKING-13 · the 4-digit code never changes, the booking-side check has no try limit and takes direct calls,
  and repeat ratings re-send it · must not treat a passed code as the customer's confirmation.
- ISS-BOOKING-14 · after the 24-hour auto-verify any code passes · must not treat the booking's flag or TAS's success
  as a Handshake.
- ISS-BOOKING-15 · an upstream cancel can close the install after the connection is active and the payout started ·
  must not read a cancelled install as unpaid or uninstalled.
- ISS-BOOKING-16 · each payout credit forgives the CSP's correction debt and still pays in full · must not rely on
  correction balances to recover wrong payouts.
- ISS-BOOKING-10 · an unbound reading sends a working connection back to REQUESTED and later to DEACTIVATED · must
  not rely on Connection: ACTIVE following the Handshake.
- ISS-BOOKING-54 · Customer access starts blocked with no entitlement end, because the first plan's confirmation
  arrives before the record exists · must not rely on the first plan opening access.
- ISS-BOOKING-09 · a deployed Netbox can be deployed again at another connection · must not treat custody as
  one-to-one.
- ISS-BOOKING-23 · Wiom Hub keeps the Handshake code in the browser · must not show the code to anyone but the
  customer.

## 7. Unknowns

- How many installs complete by auto-verify rather than a Technician's code. Settles: booking data.
- Which CSPs are on the verification list in prod, and how long a person takes to review. Settles: Recharge
  automation settings and data.
- How many installs stay at RATING_PENDING, or locked after three wrong codes. Settles: TAS data.
- Whether anything acts on the block-access trigger Customer Access Entitlement OS sends (no consumer in the
  snapshot). Settles: the platform's subscriptions and the Netbox-side services.
