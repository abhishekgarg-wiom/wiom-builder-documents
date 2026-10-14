# Step 6 · Task completion handshake

Workflow step 6 of 7 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

**Entry.** Install task: AWAITING_CUSTOMER_OTP; Booking status: NETBOX_CONFIGURED; the happy code made when the
customer saved the Wi-Fi password ([step 5](05-on-site-setup.md)).

| Exit | Install task (TAS) | Connection | Netbox custody | Customer booking state | Next |
|---|---|---|---|---|---|
| Installed and rated | CONNECTION_ACTIVE | ACTIVE | DEPLOYED | INSTALLED | `recharge-to-isp-renewal`; the Installation ISP Renewal Payout (earnings, no folder) |
| Task completion handshake passed, not yet rated | RATING_PENDING | ACTIVE | DEPLOYED | INSTALLED | waits; no timer |
| Netbox read as unbound | RATING_PENDING | REQUESTED, then DEACTIVATED at the request expiry | DEPLOYED | INSTALLED | no refund while the install marker still reads VERIFY_HAPPY_CODE; the connection record ends while the customer has internet |
| Third wrong code | AWAITING_CUSTOMER_OTP, locked | PENDING_INSTALL | unchanged | unchanged, until the auto-verify | stuck: no app can unlock it |
| Booking side auto-verified first | AWAITING_CUSTOMER_OTP | PENDING_INSTALL | unchanged | INSTALLED | the Technician's next code, whatever it is, passes |

"Install complete" differs by system; the table of who reads what is in
[02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).

**Feeds it:** the happy code from step 5; the customer's chat; the Netbox on the task.

**Owners of the truth here.** The booking service owns the happy code and decides whether a code matches. TAS
owns the install task and the lock. Connection Lifecycle OS owns the connection; Asset Custody OS the Netbox;
Compensation OS the Installation ISP Renewal Payout; the recharge automation service the install verification.

## 2. Flow

The task completion handshake:

```mermaid
sequenceDiagram
    participant CU as Customer
    participant CAPP as Customer app
    participant BS as Booking service
    participant TECH as Technician
    participant TAPP as Technician App
    participant TAS
    participant ACO as Asset Custody OS
    participant CL as Connection Lifecycle OS
    CU->>CAPP: Customer app: rate the visit
    CAPP->>BS: rating
    BS->>BS: Booking status: NETBOX_CONFIGURED → PARTNER_RATED
    BS->>CAPP: the happy code, in chat (or the naming ask if still unnamed)
    CU->>TECH: In person: read the happy code to the Technician
    TECH->>TAPP: Technician App: enter the happy code
    TAPP->>TAS: code
    TAS->>BS: does this code match?
    alt match, or the booking side already verified
        BS->>BS: Customer booking state: AWAITING_CSP_ACTION → INSTALLED
        BS-->>TAS: verified
        TAS->>TAS: Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING
        TAS->>ACO: installation signal (when a Netbox is on the task)
        ACO->>ACO: Netbox custody: IDLE → DEPLOYED
        TAS->>CL: installation confirmed
        CL->>CL: Connection: PENDING_INSTALL → ACTIVE, if the Netbox reads bound
    else wrong code, or the booking service did not answer
        BS-->>TAS: not verified
        TAS->>TAS: Install task: AWAITING_CUSTOMER_OTP → AWAITING_CUSTOMER_OTP
        Note over TAS: after the third, TAS refuses every code until a resend, a route no app calls
    end
    BS->>BS: installed stage sent to IVR, on a wrong code too
```

What follows a passed task completion handshake:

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
    Note over CA: the first plan's recharge confirmation came at the speed test, before this record, and was dropped
    TAS->>QO: install outcome, on time if activated by the confirmed date
    TAS->>RA: install verification request
    TAS->>TAS: Install task verification: (new) → PENDING
    alt CSP not on the verification list
        RA->>TAS: Install task verification: PENDING → SKIPPED
        RA->>RV: install seed
    else CSP on the list: ISP renewal photo accepted by the Wiom Ops team (recharge-to-isp-renewal)
        RA->>TAS: Install task verification: PENDING → VERIFIED
        RA->>RV: install seed
    end
    RV->>CO: ISP renewal confirmed for the first ISP renewal window
    CO->>CO: Installation ISP Renewal Payout credited to the CSP
    CSP->>TAS: Technician App: rate the customer
    TAS->>TAS: Install task: RATING_PENDING → CONNECTION_ACTIVE
```

Actions:
1. The customer rates the visit in the customer app. The booking service moves Booking status: NETBOX_CONFIGURED →
   PARTNER_RATED and sends the happy code in chat ([01-actions.md](../01-actions.md#customer)).
2. The customer reads the code to the Technician, who enters it ([01-actions.md](../01-actions.md#technician)). TAS
   asks the booking service whether it matches.
3. On a match the booking service writes Customer booking state: → INSTALLED, marks the account installed, sends the
   "code submitted" and installation-completed messages, redeems any Acquisition Offer, and schedules the customer-timeline
   events on days 3, 7 and 25 after install. TAS moves Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING and signals the install.
4. Asset Custody OS moves the Netbox to DEPLOYED; Connection Lifecycle OS moves Connection: PENDING_INSTALL → ACTIVE;
   Demand Allocation OS moves Allocation: ACCEPTED → ACTIVE; Customer Access Entitlement OS creates Customer access:
   (new) → CAEO_STATE_BLOCKED; Quality OS records the install outcome.
5. TAS asks the recharge automation service for the install verification. For a CSP not on its list it is skipped at
   once. For a listed CSP the Installation ISP Renewal Payout waits until the CSP uploads a photo of its ISP renewal
   for this connection and a person accepts it, in `recharge-to-isp-renewal`. Then the Renewal Validator opens the
   first ISP renewal window and confirms it, and Compensation OS credits the Installation ISP Renewal Payout.
6. The CSP or Technician rates the customer: Install task: RATING_PENDING → CONNECTION_ACTIVE.

Business branches:
- **Wrong code.** TAS allows three tries per issue (code default); a booking service that does not answer also counts
  as a wrong try. The apps show a generic error and no count. After the third, TAS refuses every code until a resend.
  TAS's resend route resets the count and the CSP gateway exposes it, but neither app calls it, and it would not
  change the code ([01-actions.md](../01-actions.md#technician)). The install stays at AWAITING_CUSTOMER_OTP: the
  connection stays PENDING_INSTALL, the Netbox is not deployed, no Installation ISP Renewal Payout starts, and the
  install deadline no longer applies. Only the booking side's auto-verify, which TAS never hears of, moves anything.
- **The booking side auto-verifies.** 24 hours after the first plan (live groups and other slot-first bookings with a
  date) or after the password is saved with the Netbox linked (others), with no act by anyone, the booking service
  writes INSTALLED and sends its own "auto-confirmed" message. TAS does not hear of it; the Technician's next code,
  whatever it is, passes. The timer reads no Booking status and no cancel disarms it or clears the code, so a booking
  cancelled after it was armed is still completed 24 hours later: marker VERIFY_HAPPY_CODE, the account marked
  installed, the completion messages and any Acquisition Offer redeemed (an entitlement extension, given as a further
  plan of extra internet days).
- **The customer has not named the Wi-Fi.** The rating brings the naming ask instead of the code; the code follows
  the naming.
- **The customer rates again.** The booking service sends the code again on every repeat rating, except for
  group I3.
- **No Netbox identifier on the task.** TAS skips the installation signal; the Netbox is not deployed.
- **The Netbox reads unbound** at installation confirmed: Connection: PENDING_INSTALL → REQUESTED and one more install
  try counted; nothing else moves. Seven days later the request expiry deactivates the connection and releases the
  allocation. The booking service's deactivation handler skips its cancel and refund only while the install marker
  reads VERIFY_HAPPY_CODE; it reads neither Booking status nor the happy code flag. The customer keeps internet on a
  connection that reads DEACTIVATED.
- **The install marker moves back.** A Netbox-side signal (its sender is outside the snapshot) or a password save
  with the Netbox linked writes Booking install marker: VERIFY_HAPPY_CODE → BOOKING_CREATE_SIGNAL, with no check. The
  customer app's banner drops to "Setup pending". If the Netbox had read unbound, the request expiry then cancels the
  booking as UNSERVICEABLE_V2 and refunds the booking fee, installation payment and deposit to a served customer.
  Whether the signal arrives after the task completion handshake is UNKNOWN.
- **An upstream cancel after the task completion handshake.** From RATING_PENDING, a newer task on the connection, an
  exit, an enforcement or a system deactivation still closes the install task as CANCELLED_BY_UPSTREAM, though the
  connection is active and the Installation ISP Renewal Payout chain has started. A customer cancel cannot reach the
  connection (Connection Lifecycle OS refuses it once ACTIVE), and no app sends an on-site cancel.
- **Nobody rates the customer.** RATING_PENDING has no timer; the CSP app shows "installation complete" and offers no
  action.

## 3. Rules, timers and money

- **The task completion handshake rests on the happy code,** a 4-digit code that never changes, that the booking
  service checks with no try limit, and that it treats as passed once its own flag is set. The CSP app's code screen
  promises a "lottery".
- **Two ratings.** The customer rates the visit (booking service; stored nowhere; gates the code). The CSP or
  Technician rates the customer (TAS; closes the task; feeds a rating and optical-power check whose result nothing
  reads).
- **Completion order.** Wiom Hub's "installed" (the customer's rating) comes before the task completion handshake.
  Netbox custody, Connection, Allocation, Quality OS's outcome and Customer booking state move at the task completion
  handshake; the install task closes at the CSP's rating; the Installation ISP Renewal Payout follows the verification.
- **Quality.** TAS's install outcome counts as on time when the connection went live by the confirmed date, late
  otherwise.
- **Installation ISP Renewal Payout.** Compensation OS pays its base rate per install, ₹300 (code
  default), or a pilot rate, credited after the Renewal Validator confirms the first ISP renewal window. The CSP app
  shows the review's figure (₹750 for the dominance pilot, ₹300 otherwise). After the credit, Compensation OS's credit
  event goes to the push provider for the owner and Manager Plus with the credited amount
  ([01-actions.md](../01-actions.md#csp-owner)). For a listed CSP the wait has no timer, and a rejected photo sends
  the CSP back to upload again. Correction debts are forgiven, not deducted (ISS-RECHARGE-48).
- **What the customer hears next.** Installation-completed and code-submitted messages; any Acquisition Offer, an
  entitlement extension given as extra internet days in a further plan (whether its recharge confirmation reaches
  Customer Access Entitlement OS after the access record exists is UNKNOWN); an entry on IVR's post-install call list (also
  on a wrong code; whether that list is in use is UNKNOWN). The customer-timeline events on days 3, 7 and 25 after
  install send nothing to the customer. The chat then switches to the
  after-install view ([01-actions.md](../01-actions.md#customer)).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Happy code tries per issue; code length | 3; 4 digits (code default) | Engineering | How guessable the task completion handshake is |
| Happy code auto-verify | 24 hours (code default) | Engineering | Whether the booking side completes without the customer |
| Happy code follow-up clock | off (code default); 24 hours after the install deadline's anchor plus 72 hours | Engineering | When on, raises the CSP's badge and emits an internal follow-up issue when no task completion handshake has passed; nothing subscribes to that issue today ([02-lifecycles.md](../02-lifecycles.md#measures-and-clocks)) |
| When the code is sent | after the customer's rating, and after naming | Engineering | What the customer must do before the task completion handshake |
| Install verification switch (TAS) and verification list (recharge automation) | switch on (code default); the list in the recharge automation service's records; "verify all opted-out CSPs" off (code default) | Engineering; the list in `recharge-to-isp-renewal` | Which CSPs' Installation ISP Renewal Payouts wait for an ISP renewal photo and a person |
| Installation ISP Renewal Payout rate | ₹300 base (code default) or a pilot rate | Engineering (Compensation OS settings) | What the CSP earns per install |
| Rating and optical-power check | rating 4 or more and optical power in range | Engineering | Nothing today: nobody reads it |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 5's setup and first plan.
- **Why it exists:** the task completion handshake is the customer's confirmation that the install happened.
- **Depends on it:** the CSP's Installation ISP Renewal Payout (earnings, no folder); the first plan's access
  (`recharge-to-isp-renewal`); Netbox custody (`netbox-recovery`); Quality OS's install outcome; the after-install
  chat (`service-task-to-resolution` for internet problems).
- **Systems touched:** customer app, Technician App, CSP app, booking service, TAS, Asset Custody OS, Connection
  Lifecycle OS, Demand Allocation OS, Customer Access Entitlement OS, Quality OS, recharge automation, Renewal
  Validator, Compensation OS, legacy user registry, IVR, customer backend, customer offer service, CSP notification
  service and push provider (the Installation ISP Renewal Payout push).
- **Precedent.** Pickup tasks have no customer code; a Netbox swap lets the CSP confirm itself after failed tries.

## 6. Design hazards

- ISS-INSTALL-09 · the 4-digit code never changes, the booking-side check has no try limit and takes direct calls,
  and repeat ratings re-send it · must not treat a passed code as the customer's confirmation.
- ISS-INSTALL-10 · after the 24-hour auto-verify any code passes · must not treat the booking's flag or TAS's success
  as a task completion handshake.
- ISS-INSTALL-11 · an upstream cancel can close the install after the connection is active and the Installation ISP
  Renewal Payout chain started ·
  must not read a cancelled install as unpaid or uninstalled.
- ISS-INSTALL-08 · an unbound reading sends a working connection back to REQUESTED and later to DEACTIVATED · must
  not rely on Connection: ACTIVE following the task completion handshake.
- ISS-INSTALL-07 · a deployed Netbox can be deployed again at another connection of the same CSP · must not treat
  custody as one-to-one.
- ISS-INSTALL-12 · Wiom Hub keeps the happy code in the browser · must not show the code to anyone but the
  customer.
- ISS-RECHARGE-12 (`recharge-to-isp-renewal`) · Customer access starts blocked with no customer entitlement end, because the
  first plan's confirmation arrives before the record exists · must not rely on the first plan opening access.
- ISS-RECHARGE-48 (`recharge-to-isp-renewal`) · each ISP renewal payout credit forgives the CSP's correction debt and
  still pays in full · must not rely on correction balances to recover wrong Installation ISP Renewal Payouts.

## 7. Unknowns

- How many installs complete by auto-verify rather than a Technician's code. Settles: booking data.
- Whether the Netbox-side signal can arrive after the task completion handshake, moving the install marker back; if it
  can, the request expiry pays a full refund to a served customer. Settles: the sender's code (Netbox remote service)
  and booking data.
- Whether a customer or Wiom-side cancel is reachable after the booking service arms the auto-verify and before the
  task completion handshake; if it is, the booking service completes a refunded booking and redeems its Acquisition
  Offer. Settles: the chat templates' cancel buttons and the Wiom-side cancel routes' callers.
- Which CSPs are on the verification list, and how long a review takes. Settles: the recharge automation service's
  records and data.
- How many installs stay at RATING_PENDING, or locked after three wrong codes. Settles: TAS data.
- Whether IVR's post-install call list is in use, and which team calls it. Settles: the owner and the Wiom CX team.
- Whether anything acts on the block-access signal Customer Access Entitlement OS sends (no consumer in the
  snapshot). Settles: the platform's subscriptions and the Netbox-side services.
- Whether Connection Lifecycle OS's binding check passes when the Netbox identifier was already on the task before
  the connection-info step, so no bind was sent. Settles: Asset Custody OS's other writers of the connection link.
