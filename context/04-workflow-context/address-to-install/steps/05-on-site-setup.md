# Step 5 · On-site setup and the install-day payment

Workflow step 5 of 7 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

* *Entry.** Install task: ARRIVED_AT_SITE; Booking status: INSTALLATION_ROHIT_ARRIVED ([step
  4](04-technician-and-arrival.md)).

| Exit | Install task (TAS) | Install deposit (TAS) | Booking status | Booking payment status | Next |
|---|---|---|---|---|---|
| Set up, first plan active | AWAITING_CUSTOMER_OTP | PAID | NETBOX_CONFIGURED | INSTALLATION_PAYMENT_VERIFIED | [step 6](06-handshake-and-completion.md) |
| Customer does not pay | FEE_COLLECTION_PENDING | PENDING | INSTALLATION_ROHIT_ARRIVED | BOOKING_AMOUNT_VERIFIED | [step 7](07-failure-and-cancellation.md) (report failed, or the install deadline) |
| CSP reports it cannot be done before payment | INSTALLATION_REPORTED_FAILED | PENDING | unchanged | unchanged | step 7 |

**Feeds it:** the arrival; the booking's group and deposit amount (read by TAS when the task was made); the Netbox in
the CSP's stock.

**Owners of the truth here.** TAS owns the setup steps and whether the install-day payment is in. The legacy payment
service holds the money; the booking service records it. Asset Custody OS owns the Netbox. The customer backend owns
the first plan once created.

## 2. Flow

```mermaid
sequenceDiagram
    participant TECH as Technician
    participant TAPP as Technician App
    participant TAS
    participant CU as Customer
    participant CAPP as Customer app
    participant PAY as Legacy payment service
    participant BS as Booking service
    participant ACO as Asset Custody OS
    participant CB as Customer backend
    TECH->>TAPP: Technician App: take the selfie, then capture Aadhaar
    TAS->>TAS: Install task: ARRIVED_AT_SITE → INSTALLATION_IN_PROGRESS_PRE_FEE → FEE_COLLECTION_PENDING
    TAS->>TAS: Install deposit: NOT_APPLICABLE → PENDING
    CU->>CAPP: Customer app: pay the deposit or installation payment
    CAPP->>PAY: transaction, with the payment's purpose and amount from the phone
    PAY->>BS: payment message
    BS->>BS: Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED
    BS->>TAS: fee paid
    TAS->>TAS: Install task: FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE
    Note over TAPP: the payment page asks TAS every 10 seconds until paid
    BS->>CAPP: naming ask, if the Wi-Fi has no name yet
    CU->>CAPP: Customer app: name the Wi-Fi and set the password
    TECH->>TAPP: Technician App: choose how the ISP account is made
    TECH->>TAPP: Technician App: set up and bind the Netbox
    TAS->>ACO: Netbox bound to the connection (no custody state moves)
    TECH->>TAPP: Technician App: take Netbox photos, then run the speed test
    TAS->>TAS: Install task: INSTALLATION_IN_PROGRESS_POST_FEE → AWAITING_CUSTOMER_OTP
    TAS->>BS: create account
    BS->>BS: Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED
    BS->>CB: activate the first plan, no charge
    BS->>BS: Booking status: DEVICE_ALLOTED → NETBOX_CONFIGURED
    BS->>CAPP: Netbox ready message; name and password pushed towards the Netbox
    Note over BS: live groups: the 24-hour happy code auto-verify starts here (step 6)
    TECH->>CU: Technician App: show the recharge information
```

Actions:
1. The Technician takes the selfie and captures Aadhaar ([01-actions.md](../01-actions.md#technician)). TAS moves
   the task to FEE_COLLECTION_PENDING and Install deposit: NOT_APPLICABLE → PENDING.
2. The customer pays the install-day payment in the customer app ([01-actions.md](../01-actions.md#customer)). The
   Technician collects no cash. The booking service records Booking payment status: BOOKING_AMOUNT_VERIFIED →
   INSTALLATION_PAYMENT_RECEIVED and tells TAS, which moves the task to INSTALLATION_IN_PROGRESS_POST_FEE.
3. The customer names the Wi-Fi and sets a password when the chat asks. The customer's name and password are the
   only Wi-Fi credentials the Netbox gets.
4. The Technician picks how the customer's ISP account is made, sets up the Netbox (Netbox identifier, PPPoE ID or
   static details, optical power), takes photos and runs the speed test. The connection-info step binds the Netbox to
   the connection.
5. At the speed test TAS asks the booking service to create the account. The booking service moves Booking status:
   INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED, asks the customer backend for the first plan and moves DEVICE_ALLOTED →
   NETBOX_CONFIGURED. The first plan is the hand-off to `recharge-to-isp-renewal`.
6. The Technician App plays the recharge-information page → [step 6](06-handshake-and-completion.md).

Business branches, by booking group (the groups are defined in `booking-fee-to-address`):
- **Group I3, legacy standard bookings, group G**: pay the customer security deposit on install day. The naming
  ask follows the deposit.
- **The J4 and J5 groups**: pay their first plan as an installation payment (the bill reads as a recharge). The
  booking service refuses to create the account until that payment lands. The naming ask follows the payment.
- **Group J3**: nothing to pay. TAS stamped Install deposit: NOT_APPLICABLE → PAID when it made the task,
  and the booking service marks Booking payment status received at arrival with no money. The identity step goes
  straight on to INSTALLATION_IN_PROGRESS_POST_FEE and both apps skip the payment pages. The naming ask came at arrival.
- **Group H**: pays deposit and first plan together.
- **Paid before the CSP's first act.** The fee-paid message finds no connection waiting for install and is dropped;
  the Technician's payment page waits on a paid customer. A payment after the CSP's first act but before the identity
  step is kept and the payment page is skipped.
- **The customer has not named the Wi-Fi** (or, for the live groups, not set its password). The CSP app holds the
  setup at the payment page and repeats the naming ask; the Technician App does not. At the rating, a still-unnamed
  live booking gets the naming ask instead of the happy code ([step 6](06-handshake-and-completion.md)).
- **The customer does not pay.** The CSP can still report it cannot be done until the payment lands
  ([step 7](07-failure-and-cancellation.md)); otherwise the install deadline cancels the task, because the
  connection-info step cannot come before payment.
- **The Netbox was under recovery at another home.** The bind cancels its pickup task (`netbox-recovery`).
- **The CSP does the install itself.** The CSP app skips the pay-as-you-go, ISP renewal audio and
  recharge-information pages.

## 3. Rules, timers and money

- **The customer security deposit** amount is set on the booking at booking time and paid in the customer app
  through the legacy payment service. The booking service stores what was paid as the deposit amount. At account
  creation it is copied to the customer backend's customer record, where `netbox-recovery`'s refund order later reads
  it.
- **What each person sees about money.** The customer: the bill's amounts from the phone. The Technician: a fixed ₹300
  on the pay-as-you-go and payment pages; the task's deposit amount (₹300 when the booking had none) and an
  extra-internet-days count of 14 or 2 after the identity step. The CSP: no amount. Nobody sees the booking's recorded
  amount.
- **No payment, no setup.** TAS refuses the ISP account step until Install deposit reads PAID. Failure reports follow
  the task state, not the deposit: TAS accepts them up to FEE_COLLECTION_PENDING and refuses them from
  INSTALLATION_IN_PROGRESS_POST_FEE on.
- **Account creation needs the install-day payment recorded**; the move to DEVICE_ALLOTED needs Booking payment status
  to read INSTALLATION_PAYMENT_RECEIVED exactly.
- **The first plan** is activated at no charge with the plan on the booking (the money, where any, was paid at booking
  or on install day). For group I3 (and the older I and I1) it is free: the Acquisition Offer, an entitlement
  extension given as extra internet days. For a booking with no group the booking service names no plan, the customer
  backend picks the first plan at activation, and the messages after install quote its days; nothing in the code read
  commits those days at booking. Its recharge confirmation reaches Customer Access Entitlement OS before the access record exists
  and is dropped (ISS-RECHARGE-12, [step 6](06-handshake-and-completion.md)).
- **Plan validity starts at the activation call, not on first ping.** The intent is that plan validity starts on
  first ping (Operational Terminology). The customer backend starts the first plan when the booking service's
  activation call runs at the speed test, before the task completion handshake and whatever the Netbox's ping, so
  the plan's days start running before the install completes.
- **Wi-Fi credentials** reach the Netbox only by a push the booking service sends when the password is saved after
  account creation, and again at first-plan activation; no push is acknowledged, and "Netbox ready" goes out before
  the activation push.
- **Badges.** Two hours after arrival with the deposit unpaid, Install badge: NORMAL → URGENT (code default).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Deposit amount per location | polygon deposit config, read at booking | Engineering (no Wiom Hub screen) | What the customer pays on install day |
| Which groups pay what on install day | booking group rules (code); TAS's no-deposit set is only group J3 | Product and engineering | Deposit, installation payment, or nothing |
| Payment before setup | TAS step rule | Engineering | Whether a Technician can set up an unpaid home |
| Wi-Fi name before setup | CSP app gate on the booking's Wi-Fi ready flag | App release | Whether the CSP can set up before the customer names the Wi-Fi |
| Extra-internet-days count shown | CSP gateway constant: 14 for groups I and I1, 2 otherwise | Engineering | What the customer is told about when to recharge |
| Optical-power range that blocks setup | −25 to −8 dBm, in both apps; TAS only records it | App release | Whether a Technician can finish on a weak line |
| Recharge-information and ISP renewal audio pages | shown in the Technician App; removed in code in the CSP app | App release | Whether the customer is taught to recharge at install |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 4's arrival; the booking's group; the CSP's Netbox stock (`netbox-stock-order`).
- **Why it exists:** setup, money and the first plan must all be in before the customer confirms.
- **Depends on it:** step 6; `recharge-to-isp-renewal` (the first plan); `netbox-recovery` (the deposit amount and the
  bound Netbox); the Installation ISP Renewal Payout (step 6).
- **Systems touched:** Technician App, CSP app, customer app, legacy payment service, booking service, TAS, Asset
  Custody OS, customer backend, message orchestrator, the Netbox remote service (outside the snapshot).
- **Other workflows:** `install-execution-wizard`, `install-security-fee-payment`.

## 6. Design hazards

- ISS-INSTALL-14 · a deposit payment from a customer-slot group is taken and recorded nowhere · must not assume every
  captured payment is on the booking.
- ISS-INSTALL-15 · the older installation-payment capture message blanks the whole booking · must not send it or
  reuse its handler.
- ISS-INSTALL-16 · the install-day payment screens call a pending payment failed and offer a retry · must not treat
  the app's "failed" as no payment.
- ISS-BOOKING-04 (`booking-fee-to-address`) · the payment's purpose and amount come from the app · must not trust
  them for the deposit either.
- ISS-RECHARGE-34 (`recharge-to-isp-renewal`) · first-plan creation has no duplicate check · must not run it twice.
- ISS-INSTALL-08 · a bind Asset Custody OS ignores later sends a working, paid connection back to REQUESTED · must not
  rely on a bind having landed.
- ISS-INSTALL-03 · setup steps have no CSP ownership check · must not treat a completed step as the named CSP's work.

## 7. Unknowns

- Whether customers pay before the CSP's first act, and how often that payment is lost. Settles: payment records
  joined to TAS data.
- Which message the legacy payment service sends for an on-site payment (only one of the two paths tells TAS).
  Settles: the legacy payment service's code.
- Whether the legacy payment service refunds a deposit taken from a customer-slot group. Settles: its code and
  records.
