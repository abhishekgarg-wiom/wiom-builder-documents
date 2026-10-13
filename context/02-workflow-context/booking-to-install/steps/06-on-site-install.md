# Step 6 · On-site setup and the customer security deposit

Workflow step 6 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Install task: ARRIVED_AT_SITE; Booking status: INSTALLATION_ROHIT_ARRIVED ([step 5](05-technician-and-arrival.md)).

| Exit | Install task (TAS) | Install deposit (TAS) | Booking status | Booking payment status | Next |
|---|---|---|---|---|---|
| Set up, first plan active | AWAITING_CUSTOMER_OTP | PAID | NETBOX_CONFIGURED | INSTALLATION_PAYMENT_VERIFIED | step 7 |
| Customer does not pay | FEE_COLLECTION_PENDING | PENDING | INSTALLATION_ROHIT_ARRIVED | BOOKING_AMOUNT_VERIFIED | step 8 (report failed, or the deadline) |
| CSP reports it cannot be done before payment | INSTALLATION_REPORTED_FAILED | PENDING | unchanged | unchanged | step 8 |

**Feeds it:** the arrival; the booking's group and deposit amount; the Netbox in the CSP's stock.

**Owners of the truth here.** TAS owns the setup steps and whether the install-day payment is in. The legacy payment service
holds the money; the booking service records it. Asset Custody OS owns the Netbox. The customer backend owns the
first plan once created.

## 2. Flow

```mermaid
sequenceDiagram
    participant TECH as Technician
    participant TAPP as Technician's app
    participant TAS
    participant CU as Customer
    participant CAPP as Customer app
    participant PAY as Legacy payment service
    participant BS as Booking service
    participant ACO as Asset Custody OS
    participant CB as Customer backend
    participant RS as Netbox remote service
    TECH->>TAPP: Technician's app: take the selfie, then capture Aadhaar
    TAS->>TAS: Install task: ARRIVED_AT_SITE → INSTALLATION_IN_PROGRESS_PRE_FEE
    TAS->>TAS: Install task: INSTALLATION_IN_PROGRESS_PRE_FEE → FEE_COLLECTION_PENDING
    TAS->>TAS: Install deposit: NOT_APPLICABLE → PENDING
    CU->>CAPP: Customer app: pay the deposit or install-day payment
    CAPP->>PAY: transaction, amount from the phone's copy
    PAY->>BS: deposit-payment message
    BS->>BS: Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED
    BS->>TAS: fee paid
    TAS->>TAS: Install task: FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE
    Note over TAPP: the payment screen asks TAS every 10 seconds until paid
    TECH->>TAPP: Technician's app: set up and bind the Netbox
    TAS->>ACO: Netbox bound to the connection (no custody state moves)
    TECH->>TAPP: Technician's app: take Netbox photos, then run the speed test
    TAS->>TAS: Install task: INSTALLATION_IN_PROGRESS_POST_FEE → AWAITING_CUSTOMER_OTP
    TAS->>BS: create account
    BS->>BS: Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED
    BS->>CB: activate the first plan, no charge
    BS->>BS: Booking status: DEVICE_ALLOTED → NETBOX_CONFIGURED
    BS->>CAPP: Netbox ready message
    BS->>RS: push the customer's network name and password, no acknowledgement
    CU->>CAPP: Customer app: name the Wi-Fi and set the password
    BS->>RS: push name and password again, once the Netbox is linked
    Note over BS: the Handshake code is made; the 24-hour auto-verify may start (step 7)
    TECH->>CU: Technician's app: show the recharge information
```

Actions:
1. The Technician takes the selfie and captures Aadhaar ([01-actions.md](../01-actions.md#technician)). TAS moves
   Install task: ARRIVED_AT_SITE → INSTALLATION_IN_PROGRESS_PRE_FEE → FEE_COLLECTION_PENDING and Install deposit:
   NOT_APPLICABLE → PENDING.
2. The customer pays the deposit (or the group's install-day payment) in the customer app
   ([01-actions.md](../01-actions.md#customer)). The Technician collects no cash. The booking service records Booking
   payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED and tells TAS, which moves Install task:
   FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE.
3. The Technician sets up the Netbox: ISP account, Netbox and PPPoE ID, optical power; the bind links the Netbox to
   the connection. The Technician sets no Wi-Fi name or password: TAS accepts a password field on this step but only
   checks its length and keeps nothing, and the app joins the Netbox as an open network. Then photos and the speed test: Install task: INSTALLATION_IN_PROGRESS_POST_FEE →
   AWAITING_CUSTOMER_OTP.
4. TAS asks the booking service to create the account. The booking service moves Booking status:
   INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED, then asks the customer backend for the first plan and moves
   DEVICE_ALLOTED → NETBOX_CONFIGURED. The first plan is the hand-off to `recharge-to-isp-renewal`.
5. The customer names the Wi-Fi and sets the password; the booking service makes the Handshake code. The customer's
   name and password are the only Wi-Fi credentials. The booking service pushes them towards the Netbox, through a
   remote service outside the snapshot, when the password is saved after account creation has linked the Netbox
   (Booking install marker: BOOKING_CREATE_ACCOUNT → BOOKING_CREATE_SIGNAL), and again at first-plan activation. No
   push is acknowledged, and the "Netbox ready" message goes out before the activation push and whatever its result
  .
6. The Technician shows the customer the recharge information (Technician's app only) → [step 7](07-handshake-and-completion.md).

Business branches:
- **What is paid on install day depends on the group** ([step 1](01-booking-fee-paid.md)). The deposit group (and
  the legacy standard bookings and group G) pay the customer security deposit. The pay-at-install groups pay their
  first plan as an installation payment; the CSP app labels it a recharge. Group H pays deposit and first plan
  together.
- **Nothing to pay on install day: the plan-at-booking group.** TAS stamps Install deposit: NOT_APPLICABLE → PAID at
  task creation for it (and for older date-before-payment bookings), and the booking service marks its payment
  received at arrival with no money. The Aadhaar step then moves straight to INSTALLATION_IN_PROGRESS_POST_FEE. A
  third zero-deposit group with no live bookings gets the booking service's mark but not TAS's stamp, so its install
  would wait at FEE_COLLECTION_PENDING.
- **Paid before the CSP acted.** The fee-paid message finds no connection waiting for install and is dropped; the
  Technician waits on a paid customer.
- **The customer does not pay.** The CSP can still report it cannot be done, until the payment lands
  ([step 8](08-cancellation-and-refund.md)); otherwise the install deadline
  cancels the task, because the connection-info step cannot come before payment.
- **The Netbox was under recovery at another home.** The bind cancels its pickup task (`netbox-recovery`).
- **The customer has not named the Wi-Fi.** For the live groups the chat asks on install day; the Handshake code
  waits for it.

## 3. Rules, timers and money

- **The customer security deposit** amount is set on the booking at booking time (the app reads it from the polygon
  service's deposit config for the location) and paid in the customer app through the legacy payment service. The booking
  service stores what was paid as the deposit. At account creation it is copied to the customer backend's customer
  record, where `netbox-recovery`'s refund order later reads it.
- **What each person sees about the deposit.** The customer: the amount on the phone, 0 when missing. The
  Technician's app: a fixed ₹300 on the pay-as-you-go screen before arrival; the server's deposit amount (₹300
  fallback) after the identity step; a fixed "₹300 security fee" card once payment is detected. The CSP app: no
  amount. Nobody sees the booking's recorded amount.
- **No payment, no setup.** TAS refuses the setup steps until Install deposit reads PAID. Failure reports follow the
  task state, not the deposit: TAS accepts them up to FEE_COLLECTION_PENDING, even when the deposit already reads
  PAID, and refuses them from INSTALLATION_IN_PROGRESS_POST_FEE on. The CSP app hides the report once the deposit
  reads PAID.
- **First plan by group** ([step 1](01-booking-fee-paid.md)): activation passes the plan on the booking and a
  payment transaction, at no charge (the money, where any, was paid at booking or on install day).
- **Account creation needs the install-day payment recorded** (Booking payment status: INSTALLATION_PAYMENT_RECEIVED
  exactly).
- **Badges.** Two hours after arrival with the deposit unpaid, Install badge: NORMAL → URGENT (code default).
- **Conditions** for each move: [02-lifecycles.md](../02-lifecycles.md#install-task).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Deposit amount per location | polygon deposit config | Engineering (no Wiom Hub screen) | What the customer pays on install day |
| Which groups pay what on install day | booking group rules (code) | Product and engineering | Deposit, installation payment, or nothing |
| Payment before setup | TAS step rule | Engineering | Whether a Technician can set up an unpaid home |
| Extra internet days | 14 days, plan in code | Product and engineering | The free first plan for the deposit group when no plan is set |
| Recharge information screen | shown in the Technician's app; removed in code in the CSP app | App release | Whether the customer is taught to recharge at install |
| Free days the install screens state | CSP gateway constant: 14 for the older deposit groups, 2 otherwise | Engineering | What the customer is told about when to recharge |
| Optical-power range that blocks setup | −25 to −8 dBm, fixed in the Technician's app; TAS only records it | App release | Whether a Technician can finish on a weak line |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 5's arrival; step 1's group; the CSP's Netbox stock (`netbox-stock-order`).
- **Why it exists:** setup, money and the first plan must all be in before the customer confirms.
- **Depends on it:** step 7; `recharge-to-isp-renewal` (first plan); `netbox-recovery` (deposit refund, the bound
  Netbox); `earnings` (install payout, step 7).
- **Systems touched:** Technician's app, CSP app, customer app, legacy payment service, booking service, TAS, Asset Custody OS,
  customer backend, user registry, message orchestrator.
- **Other workflows:** `install-execution-wizard`, `install-security-fee-payment`.

## 6. Design hazards

- ISS-BOOKING-09 · a Netbox already deployed at one home can be installed at a second without ending the first ·
  must not treat a DEPLOYED Netbox as tied to one connection.
- ISS-BOOKING-10 · a bind Asset Custody OS silently ignores later sends a working, paid customer's connection back to
  REQUESTED and then DEACTIVATED, with no refund · must not rely on a bind having landed.
- ISS-BOOKING-11 · a deposit payment from a zero-deposit group is taken and recorded nowhere · must not assume every
  captured payment is on the booking.
- ISS-BOOKING-12 · first-plan activation has no stable key, so a retry can make a second plan · must not retry it
  without one.
- ISS-BOOKING-04 · the deposit amount and payment purpose come from the app · must not trust them.
- ISS-BOOKING-58 · the deposit screens call a pending payment failed and offer a retry · must not treat the app's
  "failed" as no payment.
- ISS-BOOKING-08 · setup steps have no CSP ownership check · must not treat a completed step as the assigned CSP's
  work.

## 7. Unknowns

- Whether customers pay before the Technician arrives, and how often that payment is lost. Settles: payment records
  joined to TAS data.
- The live deposit amounts by location. Settles: polygon deposit config.
- Whether the legacy payment service refunds a deposit taken from a zero-deposit booking. Settles: its code and records.
