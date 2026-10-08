# Step 7 · Handshake and completion

Workflow step 7 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Install task: AWAITING_CUSTOMER_OTP; Booking status: NETBOX_CONFIGURED; the Handshake code made
([step 6](06-on-site-install.md)).

| Exit | Install task (TAS) | Connection | Netbox custody | Customer booking state | Next |
|---|---|---|---|---|---|
| Installed and rated | CONNECTION_ACTIVE | ACTIVE | DEPLOYED | INSTALLED | `recharge-to-isp-renewal`, `earnings` |
| Handshake passed, not yet rated | RATING_PENDING | ACTIVE | DEPLOYED | INSTALLED | waits; no timer |
| Netbox read as unbound | RATING_PENDING | REQUESTED | DEPLOYED | INSTALLED | request expiry in 7 days (step 8) |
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
    end
    Note over BS: the "installed" stage goes out on every try, right or wrong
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
    TAS->>QO: install outcome CONNECTION_ACTIVE
    TAS->>RA: install verification request
    TAS->>TAS: Install verification: (new) → PENDING
    alt reviewed, released on timeout, or skipped
        RA->>TAS: Install verification: PENDING → VERIFIED
        RA->>RV: install seed
        RV->>CO: recharge confirmed, install gate
        CO->>CO: install payout credited to the CSP
    end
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
   (new) → CAEO_STATE_BLOCKED, opened by the first plan's recharge confirmation in `recharge-to-isp-renewal`.
5. TAS starts the install verification; once it ends, the Renewal Validator seeds the install gate and Compensation
   OS credits the install payout (hand-off to `earnings`).
6. The CSP or Technician rates the customer: Install task: RATING_PENDING → CONNECTION_ACTIVE.

Business branches:
- **Wrong code.** Three tries per issue (code default); a resend resets the count without a new code. The app shows
  a generic error and no count.
- **The booking side auto-verifies.** 24 hours after the Wi-Fi password (or the first plan, for customer-picked
  slots), with no act by anyone, the booking service writes INSTALLED. TAS does not hear of it; the Technician's next
  code, whatever it is, passes.
- **A slot-first customer has not named the Wi-Fi.** The code is held after the rating and sent when the name is set.
- **The Netbox reads unbound** at installation confirmed: Connection: PENDING_INSTALL → REQUESTED. Nothing else moves;
  the request expiry later deactivates the connection and refunds the customer ([step 8](08-cancellation-and-refund.md)).
- **A cancel after the Handshake.** From RATING_PENDING, a customer cancel, an on-site cancel or an upstream cancel
  still closes the install task, though the connection is active and the payout chain has started.
- **Nobody rates the customer.** RATING_PENDING has no timer; the CSP app shows "installation complete" and offers no
  action.

## 3. Rules, timers and money

- **The Handshake rests on a 4-digit code** that never changes, that the booking service checks with no try limit,
  and that it treats as passed once its own flag is set. The CSP app titles the code screen with the retired
  Technician bonus.
- **Two ratings.** The customer rates the visit (booking service; stored nowhere; gates the code). The CSP or
  Technician rates the customer (TAS; closes the task; feeds an install incentive no service reads).
- **Completion order.** Netbox custody, Connection and Customer booking state move at the Handshake; the install task
  closes at the CSP's rating; the payout follows the verification. "Install complete" by system:
  [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).
- **Install payout.** Compensation OS's base payout per install, ₹300 (code default; prod UNKNOWN), credited after the
  verification ends and the Renewal Validator seeds the install gate. The CSP app shows the amount the CSP gateway
  sends. Correction debts are not deducted (ISS-BOOKING-16).
- **What the customer hears next.** A "Netbox ready" or connect message, welcome messages, timed nudges from the
  customer backend at days 3, 7 and 25, and an IVR welcome call.
- **Conditions** for each move: [02-lifecycles.md](../02-lifecycles.md#install-task).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Handshake tries per issue; code length | 3; 4 digits (code default) | Engineering | How guessable the Handshake is |
| Handshake auto-verify | 24 hours (code default) | Engineering | Whether the booking side completes without the customer |
| When the code is sent | after the customer's rating, and after naming for slot-first groups | Engineering | What the customer must do before the Handshake |
| Install verification | on (configuration default) | Engineering | Whether the payout waits for a review |
| Install payout rate | ₹300 (code default; prod UNKNOWN) | Engineering (Compensation OS settings) | What the CSP earns per install |
| Install incentive rule | rating 4 or more and optical power in range | Engineering | Nothing today: nobody reads it |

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

- ISS-BOOKING-13 · the 4-digit code can be guessed across resends and the booking-side check has no limit · must not
  treat a passed code as the customer's confirmation.
- ISS-BOOKING-14 · after the 24-hour auto-verify any code passes · must not treat the booking's flag or TAS's success
  as a Handshake.
- ISS-BOOKING-15 · the install can be cancelled after the connection is active and the payout started · must not read
  a cancelled install as unpaid or uninstalled.
- ISS-BOOKING-16 · the install payout clears correction debt without deducting it · must not rely on install payouts
  to recover debts.
- ISS-BOOKING-10 · an unbound reading sends a working connection back to REQUESTED and later refunds it · must not
  rely on Connection: ACTIVE following the Handshake.
- ISS-BOOKING-09 · a deployed Netbox can be deployed again at another connection · must not treat custody as
  one-to-one.
- ISS-BOOKING-23 · Wiom Hub keeps the Handshake code in the browser · must not show the code to anyone but the
  customer.

## 7. Unknowns

- How many installs complete by auto-verify rather than a Technician's code. Settles: booking data.
- Whether the install verification is on in prod, and how long reviews take. Settles: TAS settings; Recharge
  automation data.
- How many installs stay at RATING_PENDING. Settles: TAS data.
