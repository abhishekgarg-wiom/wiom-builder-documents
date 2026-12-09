# Address to Install · Lifecycles

**Status:** DRAFT · **As of:** 2026-10-09 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The back-end view: each entity this workflow moves, each stored status field on it, its states (exactly as the
code stores them) and its transitions. Actions are in [01-actions.md](01-actions.md); steps join the two in time.
Step numbers refer to the files in `steps/`. The booking groups (what the customer pays when) are defined in
`booking-fee-to-address`; the install-day side of each group is in [step 5](steps/05-on-site-setup.md).

## Booking

One booking record per customer mobile number, owned by the booking service. `booking-fee-to-address` creates it,
takes the booking fee and the address, and sends the connection request; this workflow takes it from there. Every
write reads the whole record and writes it all back. The CSP platform knows the booking only through the connection
request, the install task's read of it, and the messages below.

### Booking status · booking service

The main lifecycle. A whole number with a named constant per value; the names below are the code's. Booking status
drives the booking service's chat, its timers and Wiom Hub's labels. After the connection request the main path is
CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED →
NETBOX_CONFIGURED → PARTNER_RATED. G2_TRIGGERED and the proposal values belong to groups C to H. It has **no
"installed" value**: completion lives in Customer booking state: INSTALLED and in the happy code flag ([step
6](steps/06-handshake-and-completion.md)).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| INSTALL_COMPLETED_BY_SYSTEM | Stored as −100. Nothing writes it; Wiom Hub counts it as installed | Yes | none |
| BOOKING_CANCELLED | Stored as −10. Cancelled by the customer, or by a Wiom-side cancel route, on a booking marked serviceable (every new booking) | Yes | 7 |
| BOOKING_AUTO_CANCELLED | Stored as −9. Nothing writes it; the customer app reads it as "service stopped" | Yes | none |
| UNSERVICEABLE_V2 | Stored as −6. Every system cancel writes this, whatever the cause; also a customer cancel on a booking marked unserviceable (older records only: the current allocate route always marks a booking serviceable) | Yes | 7 |
| UNSERVICEABLE | Stored as −5. Nothing writes it | Yes | none |
| REJECTED_BY_INSTALLATION_AGENT | Stored as −4. Nothing writes it | Yes | none |
| NUMBER_CHANGED | Stored as −3. Nothing writes it | Yes | none |
| HIDDEN | Stored as −2. Nothing writes it | Yes | none |
| LCO_REJECTED | Stored as −1. Nothing writes it | Yes | none |
| NO_STATUS | Stored as 0. Created, nothing paid | No | reached in other workflows |
| UNVERIFIED | Stored as 1. Nothing writes it | No | none |
| VERIFIED | Stored as 2. Booking fee paid; no address yet | No | reached in other workflows |
| ADDRESS_PENDING | Stored as 10. Wi-Fi name saved before the address | No | reached in other workflows |
| G2_TRIGGERED | Stored as 15. Address saved and the connection request sent (groups C to H) | No | 1, 2, 3 |
| ZERO_PARTNER_INTEREST | Stored as 16. Two days after G2_TRIGGERED with no change | No | 2 |
| NO_ACTIVE_INTEREST | Stored as 17. Its timer requires the value it would write, so it is never produced | No | none |
| ALL_DECLINE_CYCLE_1 | Stored as 18. Nothing writes it | No | none |
| ALL_DECLINE_CYCLE_2 | Stored as 19. Nothing writes it | No | none |
| CX_CONFIRMED_BUT_SLOT_BREACHED | Stored as 22. The customer's date passed with no Technician named | No | 3, 4 |
| SLOT_PROPOSED_DATE_BREACHED | Stored as 23. The CSP's proposed date passed unconfirmed | No | 3 |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED | Stored as 25. The CSP proposed a date; waiting for the customer | No | 3 |
| CUSTOMER_SLOT_AUTO_CONFIRMED | Stored as 26. Auto-confirm is a no-op; nothing writes it | No | none |
| CUSTOMER_SLOT_CONFIRMED | Stored as 27. A date is agreed and sent to the CSP side. For group J3 and the J4 and J5 groups it is written at payment, before any date exists | No | 1, 3 |
| SLOT_CONFIRMED_RECHARGE_PENDING | Stored as 28. A date is chosen and held back from the CSP side until a payment lands | No | 3 |
| ROHIT_ASSIGNED_BUT_SLOT_BREACHED | Stored as 29. A Technician was named and had not arrived by the end of the date | No | 4 |
| INSTALLATION_ROHIT_ASSIGNED | Stored as 30. A Technician is named (the code word names the Technician) | No | 4 |
| INSTALLATION_ROHIT_ARRIVED | Stored as 40. The Technician confirmed arrival, or the identity step passed | No | 4, 5 |
| DEVICE_ALLOTED | Stored as 41. The customer account exists and the Netbox is mapped to it | No | 5 |
| NETBOX_CONFIGURED | Stored as 50. The first plan is active | No | 5, 6 |
| PARTNER_RATED | Stored as 60. The customer rated the visit (not a CSP rating) | No | 6 |

```mermaid
stateDiagram-v2
  G2_TRIGGERED --> ZERO_PARTNER_INTEREST : two days, no change
  G2_TRIGGERED --> SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED : CSP proposes a date
  ZERO_PARTNER_INTEREST --> SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED : CSP proposes a date
  SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED --> CUSTOMER_SLOT_CONFIRMED : customer confirms
  SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED --> SLOT_CONFIRMED_RECHARGE_PENDING : group G confirms
  SLOT_CONFIRMED_RECHARGE_PENDING --> CUSTOMER_SLOT_CONFIRMED : group G pays the first plan
  SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED --> SLOT_PROPOSED_DATE_BREACHED : day ends unconfirmed
  CUSTOMER_SLOT_CONFIRMED --> CX_CONFIRMED_BUT_SLOT_BREACHED : day ends, no Technician
  CUSTOMER_SLOT_CONFIRMED --> INSTALLATION_ROHIT_ASSIGNED : Technician named
  CX_CONFIRMED_BUT_SLOT_BREACHED --> INSTALLATION_ROHIT_ASSIGNED : Technician named
  ROHIT_ASSIGNED_BUT_SLOT_BREACHED --> INSTALLATION_ROHIT_ASSIGNED : Technician changed after the breach
  INSTALLATION_ROHIT_ASSIGNED --> ROHIT_ASSIGNED_BUT_SLOT_BREACHED : day ends, no arrival
  ROHIT_ASSIGNED_BUT_SLOT_BREACHED --> CUSTOMER_SLOT_CONFIRMED : customer re-picks, TAS keeps old date
  INSTALLATION_ROHIT_ASSIGNED --> INSTALLATION_ROHIT_ARRIVED : arrival or identity step
  ROHIT_ASSIGNED_BUT_SLOT_BREACHED --> INSTALLATION_ROHIT_ARRIVED : arrival or identity step
  INSTALLATION_ROHIT_ARRIVED --> DEVICE_ALLOTED : account created at the speed test
  DEVICE_ALLOTED --> NETBOX_CONFIGURED : first plan active
  NETBOX_CONFIGURED --> PARTNER_RATED : customer rates the visit
  CUSTOMER_SLOT_CONFIRMED --> BOOKING_CANCELLED : customer cancels
  INSTALLATION_ROHIT_ASSIGNED --> UNSERVICEABLE_V2 : system cancel
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| G2_TRIGGERED → ZERO_PARTNER_INTEREST | Two-day timer armed at the address save | booking service | Not refunded, not an I or J group booking, serviceable, status still G2_TRIGGERED | A delay message to the customer | 2 |
| G2_TRIGGERED, ZERO_PARTNER_INTEREST → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED | TAS's slot-proposal message after CSP app: propose a date | booking service | Ignored for a booking already at CUSTOMER_SLOT_CONFIRMED or SLOT_CONFIRMED_RECHARGE_PENDING (no chat card, no IVR call, no breach timer). No other status guard, so it also writes over later or cancelled statuses (ISS-INSTALL-04) | Slot confirmation call: (new) → ACTIVE; the proposed-date breach timer armed; Install marker: (new) → BOOKING_SLOT_PROPOSAL | 3 |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED | Customer app: confirm the proposed date; IVR call: press 1; Wiom Hub: change a slot from a callback (removed in code) | booking service | No status guard | Slot-confirmed message sent to TAS (Install task: AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER); Slot confirmation call: ACTIVE → COMPLETED; the confirmed-date breach timer armed | 3 |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_CONFIRMED_RECHARGE_PENDING | The same confirm, for group G | booking service | Group G: the CSP side hears of the date only after the first plan is paid | — | 3 |
| SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED | Group G's first-plan payment (the booking-payment handler, in `booking-fee-to-address`); or a deposit payment for an older deposit booking holding a date | booking service | A deposit payment releases the date only when it is today or later; otherwise it clears the date and the legacy CSP-proposal path takes over | Slot-confirmed message sent to TAS | 3 |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_PROPOSED_DATE_BREACHED | Timer at the end of working hours on the proposed date | booking service | Not refunded, no Technician, status below CUSTOMER_SLOT_AUTO_CONFIRMED | Moves the stored date one day on; a breach message to the customer with that next day; Customer booking state: AWAITING_CSP_ACTION → BREACHED_SLOT_OFFERED_NOT_CONFIRMED | 3 |
| CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED | Timer at the end of working hours on the date | booking service | Not refunded; status below INSTALLATION_ROHIT_ASSIGNED; no cancel guard | A breach message repeating the original date; Customer booking state: AWAITING_CSP_ACTION → BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN | 3 |
| CUSTOMER_SLOT_CONFIRMED, CX_CONFIRMED_BUT_SLOT_BREACHED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED → INSTALLATION_ROHIT_ASSIGNED | TAS's Technician-assigned message after CSP app: assign or change the Technician | booking service | Refused only when the install marker is set and the status is already INSTALLATION_ROHIT_ASSIGNED or later; a cancel clears the marker and leaves a negative status, so a cancelled booking passes (ISS-INSTALL-04) | Install marker: BOOKING_SLOT_PROPOSAL, BOOKING_CALLING_DETAILS_SCHEDULED → BOOKING_INSTALLATION_SLOT_ASSIGNED; Booking refund timer: SLOT_CONFIRMED_BY_CUSTOMER → ROHIT_ASSIGNED; a masked-calling link to the Technician; the no-arrival breach timer armed; the customer is told the Technician's name and number | 4 |
| CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED → CUSTOMER_SLOT_CONFIRMED | Customer app: choose another date (offered in chat after a confirmed-date or no-arrival breach) | booking service | No status check | Stores the new date and re-arms the breach timer on it; the slot confirmation sent to TAS is dropped because the task already has a date, so TAS, the CSP and the Technician keep the old date (ISS-INSTALL-05) | 3, 4 |
| INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED | Timer at the end of working hours on the date | booking service | Not refunded; status below INSTALLATION_ROHIT_ARRIVED; no cancel guard | A breach message repeating the original date with the Technician's name and number, cancel popup hidden; nothing to the CSP; Customer booking state: AWAITING_CSP_ACTION → BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED | 4 |
| INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED → INSTALLATION_ROHIT_ARRIVED | TAS's arrival message (CSP app or Technician App: confirm arrival) or its identity-step message | booking service | No guard | Install marker: BOOKING_INSTALLATION_SLOT_ASSIGNED → BOOKING_ROHIT_ARRIVED or BOOKING_AADHAR_VERIFIED; Slot confirmation call: ACTIVE → CANCELLED; for group J3, Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED with no money | 4, 5 |
| INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED | TAS's create-account message at the speed-test step | booking service | Booking payment status reads INSTALLATION_PAYMENT_RECEIVED exactly | Booking payment status: INSTALLATION_PAYMENT_RECEIVED → INSTALLATION_PAYMENT_VERIFIED; the customer backend's customer record, with the deposit amount and transaction; then the create-plan message | 5 |
| DEVICE_ALLOTED → NETBOX_CONFIGURED | The create-plan message: the booking service asks the customer backend to activate the first plan | booking service | The customer backend's activation call returns; no guard | First plan created (hand-off to `recharge-to-isp-renewal`); a "Netbox ready" chat message; the 24-hour happy code auto-verify armed for an I or J group booking with a date | 5 |
| NETBOX_CONFIGURED → PARTNER_RATED | Customer app: rate the visit | booking service | First rating only; no lower bound, so any status turns PARTNER_RATED (ISS-INSTALL-04) | Reveals the happy code in chat, unless held (no code yet, or a live-group booking not yet named) | 6 |
| G2_TRIGGERED, ZERO_PARTNER_INTEREST, SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED, SLOT_PROPOSED_DATE_BREACHED, CUSTOMER_SLOT_CONFIRMED, SLOT_CONFIRMED_RECHARGE_PENDING, CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ARRIVED, DEVICE_ALLOTED, NETBOX_CONFIGURED, PARTNER_RATED → BOOKING_CANCELLED | Customer app: cancel the booking on a booking marked serviceable, which every new booking is (an action of `booking-fee-to-address`); a Wiom-side cancel route or cancel message | booking service | No guard on the current status | Refund requests (the booking fee in `booking-fee-to-address`; the installation payment and deposit here); the customer cancellation to Connection Lifecycle OS (Connection: REQUESTED → DEACTIVATED or PENDING_INSTALL → PENDING_DEACTIVATION); clears address, date, Wi-Fi name, group and install marker | 7 |
| G2_TRIGGERED, ZERO_PARTNER_INTEREST, SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED, SLOT_PROPOSED_DATE_BREACHED, CUSTOMER_SLOT_CONFIRMED, SLOT_CONFIRMED_RECHARGE_PENDING, CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ARRIVED, DEVICE_ALLOTED → UNSERVICEABLE_V2 | Connection Lifecycle OS's closure (tries exhausted, or no CSP findable); a final task-cancelled message from TAS; the connection-deactivated message (request expiry); the 14-day cap or the day-5 auto-close (`booking-fee-to-address`) | booking service | Each forces a full refund. The closure handler skips a negative or NETBOX_CONFIGURED-or-later status; the deactivation handler skips only a negative payment status or an install marker reading VERIFY_HAPPY_CODE, and that marker can move back after a task completion handshake (ISS-INSTALL-17) | Customer booking state: → CANCELLED_REFUND_INITIATED (closure paths); refund requests for every leg; a system cancellation to Connection Lifecycle OS; a cancel message quoting the refund amount | 7 |

Any value can also be written by an open status-update route (ISS-BOOKING-20, in `booking-fee-to-address`).

### Booking payment status · booking service

A second status field on the booking: what money has landed or gone back. A whole number with named values. This
workflow moves it for the install-day payment and for refunds of install-day money; the booking-fee legs are in
`booking-fee-to-address`.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| COMPLETED_REFUND | Stored as −2. A refund completed, or a customer cancel wrote it before any refund | No | 7 |
| INITIATED_REFUND | Stored as −1. The payment service started a refund of the booking-fee transaction | No | reached in other workflows |
| BOOKING_AMOUNT_PENDING | Stored as 0. Nothing paid | No | reached in other workflows |
| BOOKING_AMOUNT_REQUESTED | Stored as 2. Nothing writes it | No | none |
| BOOKING_AMOUNT_VERIFIED | Stored as 6. The booking payment landed; for group J3 (and the older group J2) that payment is its first plan | No | 1, 5 |
| INSTALLATION_PAYMENT_REQUESTED | Stored as 7. Nothing writes it | No | none |
| INSTALLATION_PAYMENT_RECEIVED | Stored as 8. The customer security deposit, or the J4 and J5 groups' installation payment, landed; also written with no money at arrival for group J3 | No | 4, 5 |
| INSTALLATION_PAYMENT_VERIFIED | Stored as 9. The account was created after that payment | No | 5 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED | The deposit-payment message after Customer app: pay the deposit or installation payment | booking service | The booking service refuses it for the J groups and records the payment nowhere (ISS-INSTALL-14); the booking service reads a J4 or J5 group's deposit key as an installation payment. No status guard: it also writes over a refund status (ISS-INSTALL-04) | The fee-paid message to TAS (Install deposit: PENDING → PAID; Install task: FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE); the IVR calls cancelled; the deposit amount stored is the amount paid | 5 |
| BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED | The installation-payment message after Customer app: pay the deposit or installation payment (J4 and J5 groups) | booking service | No group or status guard | As above; the installation payment amount and transaction stored | 5 |
| BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED | TAS's arrival message | booking service | Groups J1, J2 and J3 only; never the J4 and J5 groups | No money; no fee-paid message (TAS already stamped the deposit paid) | 4 |
| INSTALLATION_PAYMENT_RECEIVED → INSTALLATION_PAYMENT_VERIFIED | Account creation at the speed-test step | booking service | — | Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED | 5 |
| INSTALLATION_PAYMENT_RECEIVED, INSTALLATION_PAYMENT_VERIFIED → COMPLETED_REFUND | The payment service's refund-completed message for the deposit transaction | booking service | The transaction matches the booking's deposit transaction. The "refund started" answer for the deposit and installation legs uses a key the booking service drops (ISS-INSTALL-13); an installation-payment transaction never matches | Refund date and amount stored; a "refund completed" chat message | 7 |

**Stays in step by:** nothing; it sits on the same record as Booking status and different handlers write the two. They
can disagree: a system-cancelled booking keeps BOOKING_AMOUNT_VERIFIED until the payment service answers.

### Customer booking state · booking service

A second record keyed by the customer account: what the customer is told. The booking service's delay messages,
breach messages and closures read it; the customer app does not. Its timers are in
[Measures and clocks](#measures-and-clocks).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PAID_NOT_CONFIRMED | Paid, address not submitted; the day-5 auto-close is armed. A booking payment recorded after the connection request writes it again | No | 1, 7 |
| AWAITING_CSP_ACTION | Booking sent to the CSP side | No | 1, 2 |
| SLOT_OFFERED_AWAITING_CONFIRMATION | Nothing writes it | No | none |
| SLOT_CONFIRMED_AWAITING_TECHNICIAN | Written only on an install-failure path no caller reaches | No | none |
| TECHNICIAN_ASSIGNED | Nothing writes it | No | none |
| TECHNICIAN_ARRIVED | Nothing writes it | No | none |
| WORK_UNDER_WAY | Nothing writes it, so the 14-day cap's "install under way" deferral never applies | No | none |
| NO_CSP_ACTION_YET_DELAYED | Two days since the request with no CSP action ever recorded | No | 2 |
| NO_CSP_WORKING_NOW_DELAYED | Two days since the request; a CSP acted once, none is acting now | No | 2 |
| BREACHED_SLOT_OFFERED_NOT_CONFIRMED | Proposed date passed, unconfirmed | No | 3 |
| BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN | Confirmed date passed, no Technician | No | 3 |
| BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED | Technician named, did not arrive on the day | No | 4 |
| CANCELLED_REFUND_INITIATED | Cancelled by a closure path, refund asked for | Yes | 7 |
| CANCELLED_REFUNDED | Nothing writes it; refund results never update this record | Yes | none |
| INSTALLED | Happy code verified, by the Technician's entry or the 24-hour auto-verify | Yes | 6 |

```mermaid
stateDiagram-v2
  PAID_NOT_CONFIRMED --> AWAITING_CSP_ACTION : connection request sent
  AWAITING_CSP_ACTION --> NO_CSP_ACTION_YET_DELAYED : two days, no action
  AWAITING_CSP_ACTION --> NO_CSP_WORKING_NOW_DELAYED : two days, none acting
  AWAITING_CSP_ACTION --> BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN : date ends
  AWAITING_CSP_ACTION --> BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED : date ends
  AWAITING_CSP_ACTION --> BREACHED_SLOT_OFFERED_NOT_CONFIRMED : proposed day ends
  AWAITING_CSP_ACTION --> CANCELLED_REFUND_INITIATED : closure
  AWAITING_CSP_ACTION --> INSTALLED : Happy code verified
  AWAITING_CSP_ACTION --> PAID_NOT_CONFIRMED : booking payment recorded late
  PAID_NOT_CONFIRMED --> CANCELLED_REFUND_INITIATED : day-5 auto-close
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION | The booking service's connection-request trigger (the address save in `booking-fee-to-address`) | booking service | Only the save route and the live groups' request trigger call it; three other address routes skip it | Cancels the address reminder only; the day-5 auto-close stays armed and does nothing while the record reads anything but PAID_NOT_CONFIRMED. Arms the two-day zero-action window, the 14-day cap if not yet armed, and the slot-day check-ins | 1 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED, BREACHED_SLOT_OFFERED_NOT_CONFIRMED, BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN, BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED, CANCELLED_REFUND_INITIATED, INSTALLED → PAID_NOT_CONFIRMED | The booking-payment message (`booking-fee-to-address`), recorded after the connection request went, or a new booking on the account | booking service | No check on the current value (recorded as a High issue in `booking-fee-to-address`); the first-payment time is kept, so a new booking's timers count from the old payment (ISS-BOOKING-76 there) | Re-arms the reminders, the day-5 auto-close and the 14-day cap. Nothing in this workflow moves the record back: CSP acceptance, Technician naming and arrival write no Customer booking state | 1 |
| PAID_NOT_CONFIRMED → CANCELLED_REFUND_INITIATED | The day-5 auto-close (`booking-fee-to-address`) | booking service | Still PAID_NOT_CONFIRMED; Booking status not negative and below NETBOX_CONFIGURED. Nothing checks whether the request went or a Technician is named | Booking status: → UNSERVICEABLE_V2 with a full refund; a system cancellation (Connection: REQUESTED → DEACTIVATED or PENDING_INSTALL → PENDING_DEACTIVATION; the open install task cancelled, even mid-install); the auto-cancel message quoting the total paid | 7 |
| AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED | Two-day zero-action window | booking service | Booking status not negative; no CSP action ever recorded; not breached. It cannot see a named Technician or a configured Netbox | A delay message, sent only when the window ends between 09:00 and 21:00 India time (code default); outside those hours it is logged as deferred and never sent | 2 |
| AWAITING_CSP_ACTION → NO_CSP_WORKING_NOW_DELAYED | The same window | booking service | A CSP acted once and the booking reads no live action | A delay message, sent only when the window ends between 09:00 and 21:00 India time (code default); outside those hours it is logged as deferred and never sent | 2 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED → BREACHED_SLOT_OFFERED_NOT_CONFIRMED | Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_PROPOSED_DATE_BREACHED | booking service | Not final, not already breached | None of its own | 3 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED → BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN | Booking status: CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED | booking service | As above | None of its own | 3 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED → BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED | Booking status: INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED | booking service | As above | None of its own | 4 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED, BREACHED_SLOT_OFFERED_NOT_CONFIRMED, BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN, BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED → CANCELLED_REFUND_INITIATED | Connection Lifecycle OS's closure, or a final task-cancelled message from TAS; or the 14-day cap (`booking-fee-to-address`) | booking service | Not final; Booking status not negative and below NETBOX_CONFIGURED | Booking status: → UNSERVICEABLE_V2 with a full refund; a system cancellation (Connection: PENDING_INSTALL → PENDING_DEACTIVATION; Install task: → CANCELLED_BY_UPSTREAM, even mid-install) | 7 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED, BREACHED_SLOT_OFFERED_NOT_CONFIRMED, BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN, BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED → INSTALLED | The booking service's happy code check passes (TAS on the Technician's entry, or the 24-hour auto-verify) | booking service | Runs after the happy code flag is saved; if an earlier step fails, it never runs. The auto-verify reads no Booking status, so it also runs on a booking cancelled after the timer was armed, unless a closure path already wrote CANCELLED_REFUND_INITIATED | Cancels the pre-install timers; the customer account marked installed in the legacy user registry; any Acquisition Offer redeemed | 6 |

**Stays in step by:** nothing. Customer and Wiom-side cancels never write it, so a cancelled booking can still read
AWAITING_CSP_ACTION. A later booking payment can move it back to PAID_NOT_CONFIRMED (`booking-fee-to-address`). It can
disagree with Booking status in every direction.

### Install marker · booking service

A free-text field on the booking naming the last install signal. The customer app reads one value of it:
VERIFY_HAPPY_CODE switches the chat banner to "internet on". The booking service's deactivation handler reads the same
value as its only proof of an install. Slot messages from the CSP side write whatever value they carry. No writer
checks the current value, so even VERIFY_HAPPY_CODE can move back; the happy code flag, which only the happy code check
sets, does not.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| BOOKING_SLOT_PROPOSAL | The CSP proposed a date | No | 3 |
| BOOKING_CALLING_DETAILS_SCHEDULED | A callback was booked from an IVR call | No | 3 |
| BOOKING_INSTALLATION_SLOT_ASSIGNED | A Technician was named | No | 4 |
| BOOKING_INSTALLATION_SLOT_RE_ASSIGNED | Defined for a reassignment; written only if a sender puts it in a message | No | none |
| BOOKING_INSTALLATION_SLOT_REJECTED | Defined for a rejected slot; written only if a sender puts it in a message | No | none |
| BOOKING_MARK_INTEREST | Defined for a CSP marking interest; written only if a sender puts it in a message | No | none |
| BOOKING_INSTALLATION_STARTED | Installation-started message | No | 4 |
| BOOKING_ROHIT_ARRIVED | Technician arrival | No | 4 |
| BOOKING_AADHAR_VERIFIED | Identity step passed | No | 5 |
| BOOKING_CREATE_SIGNAL | The Wi-Fi password was saved with the Netbox linked | No | 5 |
| BOOKING_CREATE_ACCOUNT | The customer account was created | No | 5 |
| VERIFY_HAPPY_CODE | Happy code verified | No: a later password save or Netbox-side signal moves it back | 6 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → BOOKING_SLOT_PROPOSAL | TAS's slot-proposal message | booking service | As for Booking status | — | 3 |
| BOOKING_SLOT_PROPOSAL → BOOKING_CALLING_DETAILS_SCHEDULED | IVR call: answer the date call (press 9) | booking service | — | Slot callback request: (new) → SCHEDULED | 3 |
| BOOKING_SLOT_PROPOSAL, BOOKING_CALLING_DETAILS_SCHEDULED → BOOKING_INSTALLATION_SLOT_ASSIGNED | TAS's Technician-assigned message | booking service | — | Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED | 4 |
| BOOKING_INSTALLATION_SLOT_ASSIGNED → BOOKING_ROHIT_ARRIVED | TAS's arrival message | booking service | — | Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED | 4 |
| BOOKING_INSTALLATION_SLOT_ASSIGNED, BOOKING_ROHIT_ARRIVED → BOOKING_AADHAR_VERIFIED | TAS's identity-step message | booking service | — | Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED if not already; identity images stored | 5 |
| BOOKING_AADHAR_VERIFIED, BOOKING_ROHIT_ARRIVED → BOOKING_CREATE_ACCOUNT | Account creation at the speed-test step | booking service | — | Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED; links the Netbox to the booking | 5 |
| BOOKING_CREATE_ACCOUNT → BOOKING_CREATE_SIGNAL | Customer app: name the Wi-Fi and set the password, once the Netbox is linked; or the Netbox-side signal that re-sends a password saved earlier | booking service | Before the Netbox is linked, the password save only stores the password and makes the happy code, and the marker stays | The happy code made if none exists; a push of the name and password towards the Netbox, with no acknowledgement. Only the customer's own save with the Netbox linked arms the 24-hour auto-verify (a slot-first booking with a date is armed at the first plan instead) | 5 |
| BOOKING_CREATE_SIGNAL, BOOKING_CREATE_ACCOUNT → VERIFY_HAPPY_CODE | The booking service's happy code check passes (TAS on the Technician's entry, or the 24-hour auto-verify) | booking service | The auto-verify reads no Booking status: it also writes this value on a booking cancelled after the timer was armed, whose marker the cancel had cleared | Customer booking state: → INSTALLED; the customer app shows internet on | 6 |
| VERIFY_HAPPY_CODE → BOOKING_CREATE_SIGNAL | The Netbox-side signal (its sender is outside the snapshot), or Customer app: name the Wi-Fi and set the password with the Netbox linked | booking service | Neither writer checks the current value. The customer app routes its naming button elsewhere once it reads VERIFY_HAPPY_CODE, so its path needs a screen opened before the task completion handshake (inferred) | The customer app's banner drops from "Live" to "Setup pending"; the deactivation handler no longer sees an install, so a later request expiry cancels with a full refund | 6, 7 |

**Stays in step by:** nothing; it is a last-write marker. A cancel clears it. Arrival and the identity step can land
in either order.

### Booking refund timer · booking service

A text field naming the stage that last armed a configurable refund timer. Wiom Hub's Booking Refund Config
(`booking-fee-to-address`) sets the days per stage, but the timer's handler does nothing when it fires. The same type
also names every other booking timer (the day-5 auto-close, the 14-day cap, the breach timers, the happy code
auto-verify and the rest); those names are not values of this field.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| BOOKING_FEE_PAID | Written at the booking payment | No | reached in other workflows |
| ADDRESS_VERIFIED | Written at an address save | No | 1 |
| PARTNER_MARK_INTEREST | Written when the legacy installation service sends a CSP-interest message | No | 2 |
| SLOT_CONFIRMED_BY_CUSTOMER | Written at a slot accept | No | 3 |
| ROHIT_ASSIGNED | Written at Technician assignment | No | 4 |
| ROHIT_ARRIVED | Written at arrival, installation start or the identity step | No | 4 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| BOOKING_FEE_PAID → ADDRESS_VERIFIED | The address save that sends the connection request | booking service | — | A refund timer armed that does nothing | 1 |
| ADDRESS_VERIFIED → PARTNER_MARK_INTEREST | A CSP-interest message from the legacy installation service | booking service | — | Records a CSP action for Customer booking state | 2 |
| ADDRESS_VERIFIED, PARTNER_MARK_INTEREST → SLOT_CONFIRMED_BY_CUSTOMER | Customer app: confirm the proposed date, or the live groups' date pick | booking service | — | As above | 3 |
| SLOT_CONFIRMED_BY_CUSTOMER → ROHIT_ASSIGNED | TAS's Technician-assigned message | booking service | — | As above | 4 |
| ROHIT_ASSIGNED → ROHIT_ARRIVED | TAS's arrival or identity-step message | booking service | — | As above | 4 |

**Stays in step by:** nothing reads it but its own scheduler, whose handler does nothing.

## Slot confirmation call

### Slot confirmation call · booking service

One record per IVR call attempt that asks the customer to confirm a CSP-proposed date (groups C to H). Values are
stored as numbers; the code's names are mixed case (Active, Completed, Cancelled, Rescheduled, Callback,
AutoConfirmed).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ACTIVE | Stored as 0. A call is scheduled | No | 3 |
| COMPLETED | Stored as 1. The date was accepted, by any channel | Yes | 3 |
| CANCELLED | Stored as 2. Called off by a cancel, an arrival or an install-day payment | Yes | 3, 4, 5, 7 |
| RESCHEDULED | Stored as 3. Replaced by a newer proposal's calls | Yes | 3 |
| CALLBACK | Stored as 4. The customer pressed 9 for a callback | Yes | 3 |
| AUTOCONFIRMED | Stored as 5 (AutoConfirmed). The last try passed unanswered; **the date is not confirmed** | Yes | 3 |

```mermaid
stateDiagram-v2
  [*] --> ACTIVE : CSP proposes a date
  ACTIVE --> RESCHEDULED : newer proposal
  ACTIVE --> COMPLETED : date accepted
  ACTIVE --> CALLBACK : customer presses 9
  ACTIVE --> CANCELLED : cancel, arrival or payment
  ACTIVE --> AUTOCONFIRMED : last try unanswered
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ACTIVE | TAS's slot-proposal message | booking service | One record per try; up to 6 tries (code default) | IVR places a broadcast call that names the day | 3 |
| ACTIVE → RESCHEDULED | A newer slot proposal | booking service | — | New tries scheduled | 3 |
| ACTIVE → COMPLETED | Any date accept: Customer app: confirm the proposed date, IVR call: answer the date call (press 1) | booking service | — | Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED | 3 |
| ACTIVE → CALLBACK | IVR call: answer the date call (press 9) | booking service | — | Slot callback request: (new) → SCHEDULED | 3 |
| ACTIVE → CANCELLED | A cancel; TAS's arrival message; a deposit or installation payment | booking service | — | — | 3, 4, 5, 7 |
| ACTIVE → AUTOCONFIRMED | The last try finds no answer | booking service | Booking status below INSTALLATION_ROHIT_ASSIGNED | Nothing: auto-confirm is a no-op | 3 |

Pressing 2 ("no") schedules another try and stores nothing new.

## Slot callback request

### Slot callback request · booking service

A request for a person to call the customer about the date, made from an IVR call. Stored as numbers; the code's
names are below.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Stored as 1. Nothing in this workflow writes it | No | none |
| SCHEDULED | Stored as 4. Waiting for a call | No | 3 |
| ACCEPTED | Stored as 8. Written only by Wiom Hub's callback screen, which is removed in code | Yes | none |
| ACCEPTED_FROM_APP | Stored as 10. The customer accepted the date in the app | Yes | 3 |
| DECLINED | Stored as 15. As ACCEPTED: only the removed screen writes it | Yes | none |
| CANCELLED | Stored as 16. Booking cancelled | Yes | 7 |
| EXPIRED | Stored as 20. An IVR run found the booking no longer eligible | Yes | 3 |

```mermaid
stateDiagram-v2
  [*] --> SCHEDULED : customer presses 9
  SCHEDULED --> ACCEPTED_FROM_APP : customer accepts in app
  SCHEDULED --> CANCELLED : booking cancelled
  SCHEDULED --> EXPIRED : booking no longer eligible
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → SCHEDULED | IVR call: answer the date call (press 9) | booking service | — | Install marker: BOOKING_SLOT_PROPOSAL → BOOKING_CALLING_DETAILS_SCHEDULED; Slot confirmation call: ACTIVE → CALLBACK | 3 |
| SCHEDULED → ACCEPTED_FROM_APP | Customer app: confirm the proposed date | booking service | — | — | 3 |
| SCHEDULED → CANCELLED | A booking cancel | booking service | — | — | 7 |
| SCHEDULED → EXPIRED | An IVR run on an ineligible booking | booking service | — | — | 3 |

**Nobody** works SCHEDULED requests in the code read: the only screen that lists them is removed in code from Wiom
Hub.

## Connection

### Connection · Connection Lifecycle OS

The same lifecycle as in `netbox-recovery` and `recharge-to-isp-renewal`. This workflow creates the connection,
moves it to PENDING_INSTALL and ACTIVE, or ends it before install. One open connection per customer: a second request
while one is REQUESTED or PENDING_INSTALL returns the open one.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | Requested, not yet accepted by a CSP. On the main path the install task already exists while the connection reads this | No | 1, 2, 6, 7 |
| PENDING_INSTALL | A CSP accepted; not yet installed | No | 2 to 7 |
| ACTIVE | Serving the customer | No | 6 |
| PAUSED | Held, for example with no ISP renewal window open | No | reached in other workflows |
| PENDING_DEACTIVATION | A deactivation started; nothing in this workflow finishes it | No | 7 |
| DEACTIVATED | Ended | Yes | 6, 7 |

```mermaid
stateDiagram-v2
  [*] --> REQUESTED : connection request
  REQUESTED --> PENDING_INSTALL : allocation accepted
  PENDING_INSTALL --> ACTIVE : installation confirmed, Netbox bound
  PENDING_INSTALL --> REQUESTED : install failed with tries left, or Netbox read unbound
  PENDING_INSTALL --> PENDING_DEACTIVATION : tries exhausted, customer or system cancel
  REQUESTED --> DEACTIVATED : cancel or request expiry
  REQUESTED --> PENDING_DEACTIVATION : CSP-wide deactivation
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → REQUESTED | The booking service's connection request (sent once by `booking-fee-to-address`) | Connection Lifecycle OS | The body's source reads the customer app; the location resolves to a zone in Capacity Coverage OS (else refused, and the booking service only logs it); no open REQUESTED or PENDING_INSTALL connection for the customer. The booking-fee flag it carries is never read | Allocation: (new) → UNASSIGNED; the request-expiry timer armed; the ranked CSP list re-keyed to CSP identifiers (unresolved ones dropped) | 1 |
| REQUESTED → PENDING_INSTALL | Demand Allocation OS's *allocation accepted* (Allocation: ASSIGNED → ACCEPTED) | Connection Lifecycle OS | Still REQUESTED | Records the CSP; TAS latches acceptance on the open install task, after which a "cannot do it" is a failure, not a decline | 2 |
| PENDING_INSTALL → ACTIVE | TAS's *installation confirmed* at the task completion handshake (Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING) | Connection Lifecycle OS | Asset Custody OS says the Netbox is bound; the install window check is skipped when TAS reports the deposit paid | Allocation: ACCEPTED → ACTIVE; Customer access: (new) → CAEO_STATE_BLOCKED; Connection copy: (new) → ACTIVE; Connection Lifecycle OS's own install signal, always marked late | 6 |
| PENDING_INSTALL → REQUESTED | TAS's install failure (a CSP report or the install deadline) while the try count is below the limit; or *installation confirmed* while the Netbox reads unbound | Connection Lifecycle OS | The count starts at 0 and the limit is checked before adding, so with the code default of 3 the fourth failure ends the connection. The unbound branch counts any lookup error as unbound, adds one to the same count and does not check the limit (ISS-INSTALL-08) | Failure: clears the CSP; Allocation: ACCEPTED → UNASSIGNED and a reroute (step 2). Unbound: nothing else moves; the request expiry later moves Connection: REQUESTED → DEACTIVATED | 7, 6 |
| PENDING_INSTALL → PENDING_DEACTIVATION | TAS's install failure with tries exhausted; or the booking service's customer or system cancellation | Connection Lifecycle OS | The cancellation is refused from any state but REQUESTED or PENDING_INSTALL, so a cancel cannot reach an ACTIVE connection | Exhaustion: a closure to the booking service (Booking status: → UNSERVICEABLE_V2). Cancel: Install task: → CANCELLED_BY_CUSTOMER (customer source) or → CANCELLED_BY_UPSTREAM (system source). Nothing later finishes the deactivation | 7 |
| REQUESTED → DEACTIVATED | The booking service's customer or system cancellation; or request expiry (7 days at REQUESTED, code default) | Connection Lifecycle OS | — | Allocation: UNASSIGNED, ASSIGNED → RELEASED; an open install task (main path, before the CSP's first act): → CANCELLED_BY_CUSTOMER or → CANCELLED_BY_UPSTREAM by source; expiry also sends the booking service a closure, which it skips while the install marker reads VERIFY_HAPPY_CODE (a marker that can move back after a task completion handshake) | 7 |
| REQUESTED, PENDING_INSTALL → PENDING_DEACTIVATION | Exit OS's CSP-wide deactivation (an integrity exit start or the reallocation timeout) | Connection Lifecycle OS | Every such connection of the exiting CSP | Install task: → CANCELLED_BY_UPSTREAM; the booking service is told nothing, so the booking waits for the 14-day cap's cancel and refund; nothing later finishes the deactivation | 7 |

The routing-failure closure (no CSP findable) leaves the connection REQUESTED, so the request expiry later sends a
second closure (ISS-INSTALL-17).

## Allocation

### Allocation · Demand Allocation OS

Which CSP the connection is offered to. One record per connection.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| UNASSIGNED | Waiting for routing | No | 1, 2 |
| ASSIGNED | Offered to one CSP; the acceptance window runs | No | 2 |
| DECLINED | Checked as a move, never stored: a decline is stored as UNASSIGNED | No | none |
| ACCEPTED | The CSP acted on it | No | 2 to 6 |
| ACTIVE | The connection went live | No | 6 |
| REALLOCATION_PENDING | Moved off a CSP by enforcement or exit; nothing in this workflow moves it on | No | reached in other workflows |
| REASSIGNED | Never stored | No | none |
| RELEASED | The connection ended | Yes | 7 |

```mermaid
stateDiagram-v2
  [*] --> UNASSIGNED : connection requested
  UNASSIGNED --> ASSIGNED : routing picks a CSP
  ASSIGNED --> ACCEPTED : CSP's first act
  ASSIGNED --> UNASSIGNED : decline or acceptance window passes
  ACCEPTED --> UNASSIGNED : install failed, tries left
  ACCEPTED --> ACTIVE : connection activated
  UNASSIGNED --> RELEASED : connection ended
  ASSIGNED --> RELEASED : connection ended
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → UNASSIGNED | Connection Lifecycle OS's *connection requested* | Demand Allocation OS | — | Routing runs at once | 1 |
| UNASSIGNED → ASSIGNED | Routing picks a CSP | Demand Allocation OS | The booking's ranked CSP list only filters the zone's CSPs (an empty list means the whole zone); it never orders them. A CSP is left out for a permanent refusal on this connection, an ineligible exposure band (exit, suspension, investigation flag, cap), a decline cooldown, or the same-connection limit. The rest are sorted by quality tier, then utilisation, an existing-CSP preference within the top tier, and onboarding date; distance ranking is off (code default) | Install task: (new) → AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL or AWAITING_TECHNICIAN_ASSIGNMENT; the acceptance window armed (2 hours, code default) | 2 |
| ASSIGNED → ACCEPTED | TAS's *accepted*, *slot selected* or *Technician assigned*, whichever comes first | Demand Allocation OS | The accepted and Technician-assigned events must carry the allocation's CSP; the slot-selected event carries none, so it skips the check | Connection: REQUESTED → PENDING_INSTALL; closes the acceptance window | 2 |
| ASSIGNED → UNASSIGNED | TAS's *declined* (CSP app: decline or report it cannot be done, before acceptance); or the acceptance window passes and TAS echoes the cancel | Demand Allocation OS | Only while ASSIGNED; the timeout path has no CSP check | A decline: a permanent refusal for this connection. Both: a cooldown (4 hours, code default); the same-connection count, which at its limit of 1 (code default) bars this CSP from this connection for good, so a timeout excludes it as surely as a decline; an exit record (zone, task, customer, and for a decline the app's reason and notes); a decline-pattern signal that only Quality OS receives, and only logs (no Enforcement OS listener); an immediate reroute | 2 |
| ACCEPTED → UNASSIGNED | Connection Lifecycle OS's retry after an install failure | Demand Allocation OS | Written directly, outside the state machine | A permanent refusal only when the CSP reported the failure; a cooldown; a reroute | 7 |
| ACCEPTED → ACTIVE | Connection Lifecycle OS's *connection activated* | Demand Allocation OS | — | The CSP's active-connection count | 6 |
| UNASSIGNED, ASSIGNED → RELEASED | Connection Lifecycle OS's *connection deactivated* | Demand Allocation OS | Any state but RELEASED | — | 7 |

Routing that fails five times (code default) sends a routing-failure signal: TAS cancels any open install task
(Install task: → CANCELLED_BY_UPSTREAM) and Connection Lifecycle OS, while the connection is REQUESTED, closes the
booking as "no CSP findable" or "attempts exhausted" (ISS-INSTALL-17).

## Install task

### Install task · TAS

The main lifecycle: one install task per allocation offer. A reroute makes a new task for the new CSP and cancels any
open task on the connection; a deposit already paid on the connection carries over to the new task.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ASSIGNED | Creation; never stored | No | none |
| ACCEPTED | Old creation value, kept for old rows; nothing writes it | No | none |
| AWAITING_CSP_ACCEPTANCE | Waiting for the CSP's explicit accept; only for CSPs in the acceptance rollout | No | 2 |
| AWAITING_SLOT_PROPOSAL | No date on the booking; waiting for the CSP to propose one, or for the customer's date | No | 2, 3 |
| AWAITING_CUSTOMER_SCHEDULE | Waiting for the customer's own date; passed through at once at creation | No | 2 |
| SLOT_SELECTED | The CSP proposed a date; passed through at once | No | 3 |
| AWAITING_CUSTOMER_SLOT_CONFIRMATION | Waiting for the customer to confirm the CSP's date | No | 3 |
| SLOT_CONFIRMED_BY_CUSTOMER | Date confirmed; passed through at once | No | 2, 3 |
| SLOT_AUTO_CONFIRMED | Nothing calls the auto-confirm | No | none |
| AWAITING_TECHNICIAN_ASSIGNMENT | A date is on the task; no Technician | No | 2, 3, 4 |
| TECHNICIAN_ASSIGNED | A member is named | No | 4 |
| ARRIVED_AT_SITE | Arrival confirmed | No | 4, 5 |
| INSTALLATION_IN_PROGRESS_PRE_FEE | Selfie taken; identity step next | No | 5 |
| FEE_COLLECTION_PENDING | Waiting for the install-day payment | No | 5 |
| INSTALLATION_IN_PROGRESS_POST_FEE | Paid; ISP account, Netbox setup, photos, speed test | No | 5 |
| AWAITING_CUSTOMER_OTP | Waiting for the happy code from the customer | No | 6 |
| RATING_PENDING | Happy code passed; the connection is already ACTIVE and the Installation ISP Renewal Payout chain started; no timer | No | 6 |
| CONNECTION_ACTIVE | The CSP or Technician rated the customer (not the Connection's ACTIVE) | Yes | 6 |
| INSTALLATION_CANCELLED_ONSITE | Cancelled at the home; no app sends it | Yes | 7 |
| INSTALLATION_REPORTED_FAILED | The CSP reported it cannot do the install, after acceptance | Yes | 7 |
| CANCELLED_BY_CUSTOMER | The customer cancelled | Yes | 7 |
| CANCELLED_BY_UPSTREAM | A system cancel: acceptance window, install deadline, reroute, routing failure, deactivation, enforcement, exit | Yes | 2, 7 |
| INSTALLATION_EXPIRED | Task expiry; nothing schedules it | Yes | none |
| DECLINED | The CSP declined before acceptance | Yes | 2 |

```mermaid
stateDiagram-v2
  [*] --> AWAITING_CSP_ACCEPTANCE : allocation assigned, rollout CSP
  [*] --> AWAITING_SLOT_PROPOSAL : allocation assigned, no date
  [*] --> AWAITING_TECHNICIAN_ASSIGNMENT : allocation assigned, customer date
  AWAITING_CSP_ACCEPTANCE --> AWAITING_TECHNICIAN_ASSIGNMENT : accept, date on file
  AWAITING_CSP_ACCEPTANCE --> AWAITING_SLOT_PROPOSAL : accept, no date
  AWAITING_CSP_ACCEPTANCE --> DECLINED : decline
  AWAITING_SLOT_PROPOSAL --> SLOT_CONFIRMED_BY_CUSTOMER : customer date arrives
  AWAITING_SLOT_PROPOSAL --> SLOT_SELECTED : CSP proposes
  SLOT_SELECTED --> AWAITING_CUSTOMER_SLOT_CONFIRMATION : at once
  AWAITING_CUSTOMER_SLOT_CONFIRMATION --> SLOT_CONFIRMED_BY_CUSTOMER : customer confirms
  SLOT_CONFIRMED_BY_CUSTOMER --> AWAITING_TECHNICIAN_ASSIGNMENT : at once
  AWAITING_TECHNICIAN_ASSIGNMENT --> TECHNICIAN_ASSIGNED : assign
  AWAITING_TECHNICIAN_ASSIGNMENT --> DECLINED : decline before acceptance
  TECHNICIAN_ASSIGNED --> ARRIVED_AT_SITE : arrival
  ARRIVED_AT_SITE --> INSTALLATION_IN_PROGRESS_PRE_FEE : selfie
  INSTALLATION_IN_PROGRESS_PRE_FEE --> FEE_COLLECTION_PENDING : identity step
  FEE_COLLECTION_PENDING --> INSTALLATION_IN_PROGRESS_POST_FEE : install-day payment in
  INSTALLATION_IN_PROGRESS_POST_FEE --> AWAITING_CUSTOMER_OTP : speed test
  AWAITING_CUSTOMER_OTP --> RATING_PENDING : Happy code passes
  RATING_PENDING --> CONNECTION_ACTIVE : rate the customer
  TECHNICIAN_ASSIGNED --> INSTALLATION_REPORTED_FAILED : report failed
  FEE_COLLECTION_PENDING --> INSTALLATION_REPORTED_FAILED : report failed
  AWAITING_TECHNICIAN_ASSIGNMENT --> CANCELLED_BY_UPSTREAM : window, deadline or reroute
  RATING_PENDING --> CANCELLED_BY_UPSTREAM : reroute, deactivation, exit
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → AWAITING_CSP_ACCEPTANCE | Demand Allocation OS's *allocation assigned* | TAS | The CSP is in the acceptance rollout (TAS setting off, pilot or all; code default off). A customer date on the booking is parked on the task | A home-feed card; the acceptance window shown as a countdown | 2 |
| (new) → AWAITING_SLOT_PROPOSAL | *Allocation assigned* | TAS | Not in the rollout; the booking read carries no date (or the read failed) | Home-feed card; the slot-proposal badge timer | 2 |
| (new) → AWAITING_TECHNICIAN_ASSIGNMENT | *Allocation assigned* | TAS | Not in the rollout; the booking carries a date. Passes through AWAITING_CUSTOMER_SCHEDULE and SLOT_CONFIRMED_BY_CUSTOMER in one transaction; a dead date is moved on (at most twice per connection) | Install deadline anchored on the date; the Technician-assignment badge timer. The allocation stays ASSIGNED until the CSP names a Technician, so the acceptance window keeps running | 2 |
| AWAITING_CSP_ACCEPTANCE → AWAITING_TECHNICIAN_ASSIGNMENT | CSP app: accept the booking | TAS | A date parked on the task | Allocation: ASSIGNED → ACCEPTED | 2 |
| AWAITING_CSP_ACCEPTANCE → AWAITING_SLOT_PROPOSAL | CSP app: accept the booking | TAS | No date parked | Allocation: ASSIGNED → ACCEPTED | 2 |
| AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE, AWAITING_TECHNICIAN_ASSIGNMENT → DECLINED | CSP app: decline or report it cannot be done (before acceptance every "cannot do it" is a decline) | TAS | Refused once acceptance is latched | Allocation: ASSIGNED → UNASSIGNED with a permanent refusal and a reroute; a task-cancelled message to the booking service with further attempts expected | 2 |
| AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE → SLOT_CONFIRMED_BY_CUSTOMER | The booking service's *slot-confirmed message* for a customer date that arrives after creation | TAS | TAS parks and retries a message that arrives before any task exists (every 5 minutes, up to 288 tries, code default); a rollout task at AWAITING_CSP_ACCEPTANCE logs it as a no-op and keeps only the date read at creation; from AWAITING_TECHNICIAN_ASSIGNMENT on, TAS logs the message and keeps its own date (ISS-INSTALL-05) | — | 3 |
| AWAITING_SLOT_PROPOSAL → SLOT_SELECTED | CSP app: propose a date | TAS | Refused while AWAITING_CUSTOMER_SCHEDULE; past dates are not refused | Allocation: ASSIGNED → ACCEPTED; Booking status: G2_TRIGGERED → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED | 3 |
| SLOT_SELECTED → AWAITING_CUSTOMER_SLOT_CONFIRMATION | The same command, at once | TAS | — | A confirm timeout and a nudge timer armed; neither has a handler | 3 |
| AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER | The booking service's *slot-confirmed message* | TAS | — | — | 3 |
| SLOT_CONFIRMED_BY_CUSTOMER → AWAITING_TECHNICIAN_ASSIGNMENT | At once | TAS | — | Install deadline anchored on the date | 2, 3 |
| AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_AUTO_CONFIRMED | Auto-confirm | TAS | Nothing calls it | — | none |
| SLOT_AUTO_CONFIRMED → AWAITING_TECHNICIAN_ASSIGNMENT | At once | TAS | Unreachable | — | none |
| AWAITING_CUSTOMER_SLOT_CONFIRMATION → AWAITING_SLOT_PROPOSAL | Customer reschedule | TAS | Nothing calls it | — | none |
| AWAITING_TECHNICIAN_ASSIGNMENT → TECHNICIAN_ASSIGNED | CSP app: assign or change the Technician | TAS | Must change the assignee. TAS does not check the member against the CSP; the CSP gateway does, only when the token names a CSP (ISS-INSTALL-03) | Allocation: ASSIGNED → ACCEPTED if still ASSIGNED; Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED | 4 |
| TECHNICIAN_ASSIGNED → TECHNICIAN_ASSIGNED | CSP app: assign or change the Technician | TAS | Allowed in every open state from TECHNICIAN_ASSIGNED on, including mid-install; the state stays | TAS re-sends the Technician-assigned message; the booking service refuses it while Booking status reads INSTALLATION_ROHIT_ASSIGNED or later, so the customer keeps the first Technician's name, number and masked-calling link | 4 |
| TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE | CSP app or Technician App: confirm arrival | TAS | A Technician-role caller must be the named one; TAS needs a named member on the task | Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED; the fee badge timer if the deposit is unpaid | 4 |
| ARRIVED_AT_SITE → INSTALLATION_IN_PROGRESS_PRE_FEE | Selfie step | TAS | Steps in strict order | — | 5 |
| INSTALLATION_IN_PROGRESS_PRE_FEE → FEE_COLLECTION_PENDING | Identity step | TAS | — | Install deposit: NOT_APPLICABLE → PENDING unless already PAID; the identity message to the booking service; when the pre-paid flag is set, the fee-paid move runs at once in the same call | 5 |
| FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE | The booking service's fee-paid message after Customer app: pay the deposit or installation payment; or the pre-paid flag at the identity step | TAS | The message is matched only to a PENDING_INSTALL connection | Install deposit: PENDING → PAID | 5 |
| INSTALLATION_IN_PROGRESS_POST_FEE → INSTALLATION_IN_PROGRESS_POST_FEE | Steps: ISP account shared, connection info (Netbox and PPPoE ID), Netbox photos | TAS | Install deposit reads PAID | Connection info binds the Netbox when the Netbox identifier changed (Asset Custody OS links the connection; no custody state moves) | 5 |
| INSTALLATION_IN_PROGRESS_POST_FEE → AWAITING_CUSTOMER_OTP | Speed-test step | TAS | A failed test can still be submitted; no speed threshold is checked | The create-account message: Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED, then DEVICE_ALLOTED → NETBOX_CONFIGURED (first plan); the happy code badge timer | 5 |
| AWAITING_CUSTOMER_OTP → RATING_PENDING | CSP app or Technician App: enter the happy code; TAS asks the booking service | TAS | 3 tries per issue (code default) until a resend, which TAS and the gateway offer and no app calls; the booking service passes any code once its own flag is set (ISS-INSTALL-09, ISS-INSTALL-10) | Netbox custody: CUSTODIED, IDLE, CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF, DEPLOYED → DEPLOYED (when a Netbox is on the task); Connection: PENDING_INSTALL → ACTIVE; Quality OS's install outcome; Install task verification: (new) → PENDING, or a direct seed to the Renewal Validator (Installation ISP Renewal Payout chain) | 6 |
| AWAITING_CUSTOMER_OTP → AWAITING_CUSTOMER_OTP | A wrong code | TAS | — | Try count rises; at the limit an attention item "failed three attempts" | 6 |
| RATING_PENDING → CONNECTION_ACTIVE | CSP app or Technician App: rate the customer | TAS | Task completion handshake verified and the code step done | Install task status: OPEN → COMPLETED; a rating and optical-power check whose result nothing reads | 6 |
| AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE, SLOT_SELECTED, AWAITING_CUSTOMER_SLOT_CONFIRMATION, SLOT_CONFIRMED_BY_CUSTOMER, SLOT_AUTO_CONFIRMED, AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING → INSTALLATION_REPORTED_FAILED | CSP app: decline or report it cannot be done (one of the server's reasons) | TAS | After acceptance; refused from INSTALLATION_IN_PROGRESS_POST_FEE on | Install task status: OPEN → CANCELLED; Connection: PENDING_INSTALL → REQUESTED (tries left) or PENDING_INSTALL → PENDING_DEACTIVATION (exhausted); a task-cancelled message to the booking service | 7 |
| ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING, INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP, RATING_PENDING → INSTALLATION_CANCELLED_ONSITE | Cancel on site | TAS | No app sends it | An event nobody reads; connection and allocation stay as they were | 7 |
| AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE, SLOT_SELECTED, AWAITING_CUSTOMER_SLOT_CONFIRMATION, SLOT_CONFIRMED_BY_CUSTOMER, SLOT_AUTO_CONFIRMED, AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING, INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP, RATING_PENDING → CANCELLED_BY_CUSTOMER | Connection Lifecycle OS's deactivation, with a customer source (from Customer app: cancel the booking, in `booking-fee-to-address`) | TAS | The deactivation's source reads customer | Install task status: OPEN → CANCELLED | 7 |
| AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE, SLOT_SELECTED, AWAITING_CUSTOMER_SLOT_CONFIRMATION, SLOT_CONFIRMED_BY_CUSTOMER, SLOT_AUTO_CONFIRMED, AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING, INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP, RATING_PENDING → CANCELLED_BY_UPSTREAM | The acceptance window passing; the install deadline (only while the connection-info step is not done); a newer task on the connection; a routing failure; a system deactivation (including the booking service's system cancels); enforcement or exit | TAS | Any open state | The deadline also sends an install failure to Connection Lifecycle OS (as for INSTALLATION_REPORTED_FAILED). The acceptance window and the deadline send the booking service a task-cancelled message; the others send nothing. Quality OS leaves CANCELLED_BY_UPSTREAM out of its install measure | 2, 7 |
| ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING, INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP → INSTALLATION_EXPIRED | Task expiry | TAS | Nothing schedules it, and its handler does nothing | — | none |

### Install task status · TAS

A second field on the install task: open or closed.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| OPEN | Not final | No | 2 to 6 |
| COMPLETED | Rated after the happy code | Yes | 6 |
| CANCELLED | Every other final state | Yes | 2, 7 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| OPEN → COMPLETED | Install task: RATING_PENDING → CONNECTION_ACTIVE | TAS | — | — | 6 |
| OPEN → CANCELLED | Install task: any move to DECLINED, INSTALLATION_REPORTED_FAILED, INSTALLATION_CANCELLED_ONSITE, CANCELLED_BY_CUSTOMER or CANCELLED_BY_UPSTREAM | TAS | — | — | 2, 7 |

**Stays in step by:** the same write as Install task. It never disagrees with it.

### Install deposit · TAS

A field on the install task: whether the customer's install-day payment is owed and paid.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NOT_APPLICABLE | Before the identity step | No | 2 to 5 |
| PENDING | Owed | No | 5 |
| PAID | Paid; or stamped paid at creation for group J3; or carried over from an earlier task on the connection; or a payment that landed after the CSP's first act but before the identity step | No | 2, 4, 5 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| NOT_APPLICABLE → PENDING | Identity step | TAS | Not already PAID | Install task: INSTALLATION_IN_PROGRESS_PRE_FEE → FEE_COLLECTION_PENDING | 5 |
| PENDING → PAID | The booking service's fee-paid message | TAS | Connection PENDING_INSTALL and the task at FEE_COLLECTION_PENDING | Install task: FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE | 5 |
| NOT_APPLICABLE → PAID | Task creation for group J3 (with the deposit amount set to 0); a payment carried over from an earlier task on the connection; or the fee-paid message while the task is before the identity step | TAS | The group read from the booking at creation is J3 or J2; the J4 and J5 groups and J1 (no live bookings) are not stamped. The fee-paid message needs a PENDING_INSTALL connection | Sets the pre-paid flag, so the identity step moves straight on to INSTALLATION_IN_PROGRESS_POST_FEE and the apps skip the payment screen | 2, 4, 5 |

**Stays in step by:** the booking service's fee-paid message. It can disagree with Booking payment status: a payment
before the CSP's first act is dropped and this field stays PENDING.

### Install badge · TAS

A field on the install task: the urgency TAS stores. It is not the whole of what the CSP sees: the CSP gateway passes
it to the card, but shows a NORMAL task as overdue (red) once its deadline has passed. That red is computed at each
read and never stored ([01-actions.md](01-actions.md#csp-owner)). It reaches only the CSP app: the Technician App
reads the gateway's lowercase value as NORMAL, and shows amber only through the card accent TAS derives from URGENT.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NORMAL | No reminder fired | No | 2 to 6 |
| URGENT | A reminder timer fired while its state still held | No | 2 to 6 |
| OVERDUE | Nothing writes it for installs; the red card comes from the gateway, not from this value | No | none |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| NORMAL → URGENT | The slot-proposal, Technician-assignment, fee-after-arrival or happy code reminder | TAS | The install task is still in the state that armed it; the fee reminder also skips a paid deposit | — | 2, 4, 5, 6 |

**Stays in step by:** nothing resets it to NORMAL.

### Install task verification · TAS

A text field on each install task, holding TAS's copy of whether the Installation ISP Renewal Payout may be released.
The record it copies, and its rules, live in `recharge-to-isp-renewal` (its "Install verification" and "Proof review"
lifecycles): the CSP uploads a photo of its **ISP renewal** for this connection, and a reviewer checks it. It is not
proof of the Netbox install.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Waiting for the CSP's ISP renewal photo and a person's review; a rejected photo keeps it PENDING | No | 6 |
| VERIFIED | A reviewer accepted the photo | Yes | 6 |
| RELEASED_UNVERIFIED | Release without review; the timeout is removed in code, so nothing reaches it | Yes | none |
| SKIPPED | The CSP is not on the verification list; no photo needed | Yes | 6 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING | Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING | TAS | TAS's verification switch on (code default on). When off, no value is written and TAS asks the Renewal Validator for the install seed at once | A verification request to the recharge automation service | 6 |
| PENDING → SKIPPED | The recharge automation service's status message | TAS | The CSP is not on the verification list | The recharge automation service seeds the Renewal Validator at once | 6 |
| PENDING → VERIFIED | The same message, after a reviewer accepts the photo (in `recharge-to-isp-renewal`) | TAS | No timer ends the wait | The Renewal Validator's first ISP renewal window, then Compensation OS's Installation ISP Renewal Payout | 6 |
| PENDING → RELEASED_UNVERIFIED | Verification timeout | TAS | Nothing sends it: the timeout route is removed in code | — | none |

**Stays in step by:** the recharge automation service's status messages. It can lag that record; it never moves on
its own. A rejection that arrives after the value left PENDING is ignored.

## Netbox

### Netbox custody · Asset Custody OS

The same lifecycle as in `netbox-recovery`; this workflow moves a Netbox to DEPLOYED.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING_CSP_RECEIPT | Dispatched, not yet received by the CSP; an install is refused | No | reached in other workflows |
| CUSTODIED | Received by the CSP, never installed | No | 5, 6 |
| DEPLOYED | Installed on a connection | No | 6 |
| IDLE | In the CSP's stock | No | 5, 6 |
| CUSTOMER_RECOVERY_PENDING | Still at a closing home; an install here cancels its pickup | No | 5, 6 |
| RETRIEVAL_PENDING | Going back to the warehouse; a bind is ignored | No | reached in other workflows |
| RECOVERY_HOLD | A lost Netbox found late; an install is refused | No | reached in other workflows |
| RETURNED | Back in the warehouse | Yes | reached in other workflows |
| DAMAGED | Classed damaged. Only a warehouse return moves it on, to RETURNED (netbox-recovery) | No | reached in other workflows |
| LOST | Declared lost; an install reverses the loss charge | No | 5, 6 |
| WRITTEN_OFF | Written off | No | 5, 6 |
| WIOM_INVENTORY | Parked with Wiom between custody spells | No | reached in other workflows |
| REASSIGNED | Passing between CSPs | No | reached in other workflows |

```mermaid
stateDiagram-v2
  CUSTODIED --> DEPLOYED : installation signal at the task completion handshake
  IDLE --> DEPLOYED : installation signal at the task completion handshake
  CUSTOMER_RECOVERY_PENDING --> DEPLOYED : installation signal at the task completion handshake
  LOST --> DEPLOYED : installation signal at the task completion handshake
  WRITTEN_OFF --> DEPLOYED : installation signal at the task completion handshake
  DEPLOYED --> DEPLOYED : install at a second connection
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| CUSTODIED, IDLE, CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED | TAS's *installation signal* at the task completion handshake (Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING) | Asset Custody OS | A Netbox identifier is on the install task; the installing CSP is the Netbox's custodian; not PENDING_CSP_RECEIPT or RECOVERY_HOLD | Records the customer and connection; from LOST or WRITTEN_OFF, the CSP's Outstanding Netbox Count rises by one; from LOST only, a loss-charge reversal request (none for WRITTEN_OFF); from CUSTOMER_RECOVERY_PENDING, the pickup was already cancelled at the bind | 6 |
| DEPLOYED → DEPLOYED | The same signal for a Netbox already deployed elsewhere | Asset Custody OS | Allowed for the same custodian CSP; the old connection is not ended (ISS-INSTALL-07) | Overwrites the customer and the connection field, but the bind refused DEPLOYED, so the current-connection link stays on the first connection. A deactivation start on the first connection still sends the Netbox into recovery; one on the second finds no Netbox and starts no pickup (`netbox-recovery`) | 6 |

The bind itself (the connection-info step) moves no custody state: Asset Custody OS links the connection when the
Netbox is CUSTODIED, IDLE, LOST, WRITTEN_OFF or CUSTOMER_RECOVERY_PENDING and held by the same CSP, and ignores any
other state without telling anyone (ISS-INSTALL-08). From CUSTOMER_RECOVERY_PENDING it signals a rescue that cancels the
pickup task (`netbox-recovery`).

## Customer access record

### Customer access · Customer Access Entitlement OS

The same lifecycle as in `netbox-recovery` and `recharge-to-isp-renewal`. This workflow creates it; its recharge,
pause and expiry moves are in `recharge-to-isp-renewal`.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| CAEO_STATE_ENABLED | Access open | No | reached in other workflows |
| CAEO_STATE_BLOCKED | Access blocked; the install creates it here | No | 6 |
| CAEO_STATE_BLOCKED_BY_SUPPLY | Blocked because the CSP's ISP plan lapsed | No | reached in other workflows |
| CLOSED | The connection ended | Yes | reached in other workflows |

```mermaid
stateDiagram-v2
  [*] --> CAEO_STATE_BLOCKED : first connection activation
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → CAEO_STATE_BLOCKED | Connection Lifecycle OS's first *connection activated* (Connection: PENDING_INSTALL → ACTIVE) | Customer Access Entitlement OS | No record for the connection yet; created with no customer entitlement end | Connection copy: (new) → ACTIVE; a block-access signal nobody receives. The first plan's recharge confirmation, sent at the speed test, found no record and was dropped (ISS-RECHARGE-12); only a later recharge confirmation opens access | 6 |

### Connection copy · Customer Access Entitlement OS

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ACTIVE | As Connection: ACTIVE | No | 6 |
| PAUSED | As Connection: PAUSED | No | reached in other workflows |
| PENDING_DEACTIVATION | As Connection: PENDING_DEACTIVATION | No | reached in other workflows |
| DEACTIVATED | As Connection: DEACTIVATED | Yes | reached in other workflows |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ACTIVE | The first *connection activated* | Customer Access Entitlement OS | — | Customer access: (new) → CAEO_STATE_BLOCKED | 6 |

* *Stays in step by:** Connection Lifecycle OS's events only. After an unbound task completion handshake
  (ISS-INSTALL-08) the
Connection goes back to REQUESTED, which sends no event this copy reads, so it keeps ACTIVE until the request expiry.

## Measures and clocks

**What "install complete" means, by system.** Each reads its own field; they can disagree
([step 6](steps/06-handshake-and-completion.md) has the order):

| System | Its "complete" | Set when |
|---|---|---|
| Booking service | Customer booking state: INSTALLED and the happy code flag; Install marker: VERIFY_HAPPY_CODE (the one of these that can move back) | Happy code passes, or 24 hours after the Wi-Fi password (or after the first plan, for an I or J group booking with a date) with no one acting |
| Booking service (status) | No value; NETBOX_CONFIGURED (plan active) and PARTNER_RATED (customer rated) come nearest | First plan; customer rating |
| Wiom Hub | Booking status: PARTNER_RATED or INSTALL_COMPLETED_BY_SYSTEM | The customer's rating, which comes before the task completion handshake (and turns any status, even a cancelled one, PARTNER_RATED) |
| Connection Lifecycle OS | Connection: ACTIVE | Happy code passes and the Netbox reads bound |
| Asset Custody OS | Netbox custody: DEPLOYED | Happy code passes with a Netbox on the task |
| Demand Allocation OS | Allocation: ACTIVE | Connection: PENDING_INSTALL → ACTIVE |
| Quality OS | TAS's install outcome "connection active", on time when the activation date is not after the confirmed date | Happy code passes (not the CSP's rating) |
| Customer Access Entitlement OS | Customer access: CAEO_STATE_BLOCKED, created with no customer entitlement end | Connection: PENDING_INSTALL → ACTIVE |
| TAS | Install task: CONNECTION_ACTIVE and Install task status: COMPLETED | The CSP or Technician rates the customer, after the happy code |
| CSP app | "Installation complete" from RATING_PENDING | Happy code passes |
| Customer app | "Internet on" banner | Install marker reads VERIFY_HAPPY_CODE |
| Compensation OS | Installation ISP Renewal Payout credited | After install verification and the Renewal Validator's first ISP renewal window |

**Total paid** (booking service): booking payment plus deposit plus first-plan amount, quoted only in the day-5
auto-cancel message; it can differ from the refund the booking service asks for. A closure's cancel message quotes the refund amount
instead: booking payment plus installation payment, plus the deposit when a deposit transaction exists.

**Clocks** (all code default unless marked):

| Clock | Owner | Runs from | Moves | Value |
|---|---|---|---|---|
| Acceptance window | Demand Allocation OS | Allocation: ASSIGNED | Install task: → CANCELLED_BY_UPSTREAM; Allocation: ASSIGNED → UNASSIGNED and a reroute | 2 hours, at any hour (working-hours gating off) |
| Decline cooldown; same-connection limit; routing failures | Demand Allocation OS | A decline or timeout; each routing attempt | Routing eligibility; closure after the limit | 4 hours; 1; 5 |
| Install deadline | TAS | End of the confirmed date (end of day, India time), or task creation before a date | Install task: → CANCELLED_BY_UPSTREAM and an install failure, unless the connection-info step is done | 72 hours after that anchor |
| Happy code follow-up clock | TAS | End of the confirmed date plus 72 hours plus 24 hours, while no task completion handshake has passed | Install badge: NORMAL → URGENT and an internal "follow-up required" issue event; no state change, no failure. It pauses while the deposit is unpaid at FEE_COLLECTION_PENDING. Off (code default), and its issue event has no listener in the snapshot, so turning it on today would only raise the badge | off |
| Install tries | Connection Lifecycle OS | Each install failure | Connection: PENDING_INSTALL → PENDING_DEACTIVATION when the count is already at the limit | 3 retries, so the fourth failure ends it |
| Request expiry | Connection Lifecycle OS | Connection: REQUESTED | Connection: REQUESTED → DEACTIVATED and a closure to the booking service | 7 days |
| Zero-action window | booking service | The connection request | Customer booking state: → NO_CSP_ACTION_YET_DELAYED or NO_CSP_WORKING_NOW_DELAYED | 48 hours |
| Zero-interest timer | booking service | Booking status: G2_TRIGGERED | Booking status: G2_TRIGGERED → ZERO_PARTNER_INTEREST | 48 hours |
| Breach timers | booking service | Slot proposal, accept, assignment | Booking status breach values; Customer booking state breach values | End of working hours on the date (21:00 India time) |
| Slot-day check-ins | booking service | The connection request | Messages; no state change | 09:00 and 15:00 India time |
| Happy code auto-verify | booking service | The customer's password save with the Netbox linked, or the first plan for an I or J group booking with a date; some bookings are not armed | Customer booking state: → INSTALLED; Install marker: → VERIFY_HAPPY_CODE. No cancel disarms it and it reads no Booking status | 24 hours |
| IVR slot calls | booking service | Slot proposal | Slot confirmation call values | 6 tries |
| Install badges | TAS | Slot proposal; Technician assignment; arrival with fee unpaid; speed test | Install badge: NORMAL → URGENT | 1 hour; 1 hour; 2 hours; 4 hours |
| CSP date changes | TAS | A date on the task | Allowed once, to a day from tomorrow to 3 days after the current date | 1 |
| Automatic re-dates | TAS | A dead date (past, or today after the same-day cutoff) on the task | Moves TAS's date on without telling the customer | At most 2 per connection; cutoff 16:00 |
| Happy code tries | TAS | Each code issue | Refuses further codes at the limit | 3 |

The 14-day cap and the day-5 auto-close run from the first booking payment and belong to `booking-fee-to-address`;
the cap still cancels a booking mid-install here, and so does the day-5 auto-close once a late booking payment has
moved Customer booking state back to PAID_NOT_CONFIRMED ([step 7](steps/07-failure-and-cancellation.md)).
