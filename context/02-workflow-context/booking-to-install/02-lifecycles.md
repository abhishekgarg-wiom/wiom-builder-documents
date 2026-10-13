# Booking to Install · Lifecycles

**Status:** DRAFT · **As of:** 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The back-end view: each entity this workflow moves, each stored status field on it, its states (exactly as the
code stores them) and its transitions. Actions are in [01-actions.md](01-actions.md); steps join the two in time.
Step numbers refer to the files in `steps/`. Booking groups (who picks the date, what is paid when) are in
[step 01](steps/01-booking-fee-paid.md).

## Booking

One booking record per customer mobile number, owned by the booking service. Every write reads the whole record and
writes it all back. The CSP platform knows the booking only through the
connection request and the install task.

### Booking status · booking service

The main lifecycle. A whole number with a named constant per value; the names below are the code's. The booking
status drives CSP-side routing and Wiom Hub's labels. For new bookings the main path is NO_STATUS → VERIFIED →
CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED →
NETBOX_CONFIGURED → PARTNER_RATED; the G2_TRIGGERED and proposal values belong to the legacy groups. It has **no "installed" value**: completion lives in
Customer booking state: INSTALLED and in the Handshake-code flag (see [step 07](steps/07-handshake-and-completion.md)).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| INSTALL_COMPLETED_BY_SYSTEM | Stored as −100. Nothing writes it; Wiom Hub counts it as installed | Yes | none |
| BOOKING_CANCELLED | Stored as −10. Cancelled at a serviceable location (customer, Wiom-side cancel route, or a cancel message) | Yes | 8 |
| BOOKING_AUTO_CANCELLED | Stored as −9. Nothing writes it; the customer app reads it as "service stopped" | Yes | none |
| UNSERVICEABLE_V2 | Stored as −6. Cancelled by a system path or at an unserviceable location; every system cancel writes this, whatever the cause | Yes | 8 |
| UNSERVICEABLE | Stored as −5. Nothing writes it | Yes | none |
| REJECTED_BY_INSTALLATION_AGENT | Stored as −4. Nothing writes it | Yes | none |
| NUMBER_CHANGED | Stored as −3. Nothing writes it | Yes | none |
| HIDDEN | Stored as −2. Nothing writes it | Yes | none |
| LCO_REJECTED | Stored as −1. Nothing writes it | Yes | none |
| NO_STATUS | Stored as 0. Created, booking fee not paid | No | reached in other workflows |
| UNVERIFIED | Stored as 1. Nothing writes it | No | none |
| VERIFIED | Stored as 2. Booking fee paid; no address or date yet | No | 1, 2 |
| ADDRESS_PENDING | Stored as 10. Wi-Fi name saved before the address | No | 2 |
| G2_TRIGGERED | Stored as 15. Address and location saved; the connection request sent (only on some save paths) | No | 2, 3 |
| ZERO_PARTNER_INTEREST | Stored as 16. No CSP acted within two days of G2_TRIGGERED | No | 3 |
| NO_ACTIVE_INTEREST | Stored as 17. Its timer requires the value it would write, so it is never produced | No | none |
| ALL_DECLINE_CYCLE_1 | Stored as 18. The all-declined path is retired; nothing writes it | No | none |
| ALL_DECLINE_CYCLE_2 | Stored as 19. As above | No | none |
| CX_CONFIRMED_BUT_SLOT_BREACHED | Stored as 22. The customer confirmed a date and no Technician was assigned by the end of that day | No | 4, 5 |
| SLOT_PROPOSED_DATE_BREACHED | Stored as 23. The CSP proposed a date and the customer had not confirmed by the end of that day | No | 4 |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED | Stored as 25. The CSP proposed a date; waiting for the customer | No | 4 |
| CUSTOMER_SLOT_AUTO_CONFIRMED | Stored as 26. Auto-confirm is a no-op; nothing writes it | No | none |
| CUSTOMER_SLOT_CONFIRMED | Stored as 27. Date agreed and sent to the CSP side | No | 2, 4 |
| SLOT_CONFIRMED_RECHARGE_PENDING | Stored as 28. Date chosen, held back from the CSP until a payment lands | No | 1, 4 |
| ROHIT_ASSIGNED_BUT_SLOT_BREACHED | Stored as 29. A Technician was assigned and had not arrived by the end of the slot day | No | 5 |
| INSTALLATION_ROHIT_ASSIGNED | Stored as 30. A Technician is assigned (the code word names the Technician) | No | 5 |
| INSTALLATION_ROHIT_ARRIVED | Stored as 40. The Technician confirmed arrival, or the Aadhaar step passed | No | 5, 6 |
| DEVICE_ALLOTED | Stored as 41. The customer account exists and the Netbox is mapped to it | No | 6 |
| NETBOX_CONFIGURED | Stored as 50. The first plan is active on the Netbox | No | 6, 7 |
| PARTNER_RATED | Stored as 60. The customer rated the visit (not a CSP rating) | No | 7 |

```mermaid
stateDiagram-v2
  NO_STATUS --> VERIFIED : booking fee paid
  NO_STATUS --> SLOT_CONFIRMED_RECHARGE_PENDING : legacy, date chosen before paying
  SLOT_CONFIRMED_RECHARGE_PENDING --> CUSTOMER_SLOT_CONFIRMED : booking payment or deposit lands
  VERIFIED --> CUSTOMER_SLOT_CONFIRMED : same payment, plan-at-booking and pay-at-install groups
  VERIFIED --> ADDRESS_PENDING : Wi-Fi name saved first
  VERIFIED --> G2_TRIGGERED : address saved
  ADDRESS_PENDING --> G2_TRIGGERED : address saved
  VERIFIED --> CUSTOMER_SLOT_CONFIRMED : deposit group picks the date
  G2_TRIGGERED --> ZERO_PARTNER_INTEREST : two days, no CSP action
  G2_TRIGGERED --> SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED : CSP proposes a date
  ZERO_PARTNER_INTEREST --> SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED : CSP proposes a date
  SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED --> CUSTOMER_SLOT_CONFIRMED : customer confirms
  SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED --> SLOT_CONFIRMED_RECHARGE_PENDING : group G confirms
  SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED --> SLOT_PROPOSED_DATE_BREACHED : day ends unconfirmed
  CUSTOMER_SLOT_CONFIRMED --> CX_CONFIRMED_BUT_SLOT_BREACHED : day ends, no Technician
  CUSTOMER_SLOT_CONFIRMED --> INSTALLATION_ROHIT_ASSIGNED : Technician assigned
  CX_CONFIRMED_BUT_SLOT_BREACHED --> INSTALLATION_ROHIT_ASSIGNED : Technician assigned
  ROHIT_ASSIGNED_BUT_SLOT_BREACHED --> CUSTOMER_SLOT_CONFIRMED : customer re-picks, TAS keeps old date
  INSTALLATION_ROHIT_ASSIGNED --> ROHIT_ASSIGNED_BUT_SLOT_BREACHED : day ends, no arrival
  INSTALLATION_ROHIT_ASSIGNED --> INSTALLATION_ROHIT_ARRIVED : arrival or Aadhaar step
  ROHIT_ASSIGNED_BUT_SLOT_BREACHED --> INSTALLATION_ROHIT_ARRIVED : arrival or Aadhaar step
  INSTALLATION_ROHIT_ARRIVED --> DEVICE_ALLOTED : account created at speed test
  DEVICE_ALLOTED --> NETBOX_CONFIGURED : first plan activated
  NETBOX_CONFIGURED --> PARTNER_RATED : customer rates the visit
  VERIFIED --> BOOKING_CANCELLED : customer or Wiom-side cancel
  INSTALLATION_ROHIT_ARRIVED --> UNSERVICEABLE_V2 : system cancel
  CUSTOMER_SLOT_CONFIRMED --> UNSERVICEABLE_V2 : system cancel
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| NO_STATUS → VERIFIED | The legacy payment service's booking-payment message after Customer app: pay the booking fee | booking service | Skipped for an older deposit booking held at SLOT_CONFIRMED_RECHARGE_PENDING and for a slot-first booking already at CUSTOMER_SLOT_AUTO_CONFIRMED or later. For other bookings no guard: a repeat message also writes VERIFIED over any later status (ISS-BOOKING-03) | Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED; Customer booking state: (new) → PAID_NOT_CONFIRMED; Booking refund timer: (new) → BOOKING_FEE_PAID; arms the older 14-day refund entry; a group and plan from the payment's extra data overwrite the booking's. Plan-at-booking and pay-at-install groups go straight on to CUSTOMER_SLOT_CONFIRMED in the same handler | 1 |
| NO_STATUS → SLOT_CONFIRMED_RECHARGE_PENDING | Customer app: pick an install date, before paying | booking service | Legacy only: an older date-before-payment booking, or an older deposit booking with nothing paid. New bookings pick the date after paying | The date is stored but not sent to the CSP side | 1, 4 |
| SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED | The booking-payment message (group G's first plan, older date-before-payment and deposit bookings); or the deposit-payment message (older deposit bookings) | booking service | A deposit payment releases only when the held date is today or later; otherwise it clears the date and the CSP proposes instead | Sends slot confirmed to TAS; with an address on file, the connection request (Connection: (new) → REQUESTED) | 1 |
| NO_STATUS, UNVERIFIED, VERIFIED → ADDRESS_PENDING | Customer app: name the Wi-Fi, before the address | booking service | Any status below G2_TRIGGERED, including a cancelled one | — | 2 |
| VERIFIED, ADDRESS_PENDING → G2_TRIGGERED | Customer app: save the address and location (chat address flow or the location check) | booking service | Booking fee paid, or group G or H; a valid address; status below G2_TRIGGERED on the save route. The change routes skip the status check and send no connection request | Connection: (new) → REQUESTED on the save and location-check routes; Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION on the save route only; two-day zero-interest timer armed | 2 |
| VERIFIED → CUSTOMER_SLOT_CONFIRMED | The booking-payment message itself, for group G and the plan-at-booking and pay-at-install groups (no date needed, no status check); or Customer app: pick an install date, after paying (deposit group) | booking service | For the plan-at-booking and pay-at-install groups the value does not mean a date exists; a later date pick leaves it unchanged and re-sends the date | Slot confirmed sent to TAS (dropped by TAS when it carries no date); Slot confirmation call: ACTIVE → COMPLETED if one exists; once the status reads CUSTOMER_SLOT_CONFIRMED and an address exists, the connection request | 1, 2 |
| G2_TRIGGERED → ZERO_PARTNER_INTEREST | Two-day timer from G2_TRIGGERED | booking service | Not refunded, not slot-first, serviceable, status still G2_TRIGGERED | A delay message | 3 |
| G2_TRIGGERED, ZERO_PARTNER_INTEREST → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED | TAS's slot-proposal message after CSP app: propose a date | booking service | Not a slot-first booking already at CUSTOMER_SLOT_CONFIRMED or SLOT_CONFIRMED_RECHARGE_PENDING (for those the proposal is ignored: no chat card, no IVR call, no breach timer); booking fee paid or group G or H. No other status guard, so it also writes over later or cancelled statuses (ISS-BOOKING-03) | Slot confirmation call: (new) → ACTIVE; the proposed-date breach timer armed | 4 |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED | Customer app: confirm the proposed date; IVR call: press 1; Wiom Hub: callback screen (hidden) | booking service | No status guard | Slot confirmed sent to TAS (Install task: AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER); Slot confirmation call: ACTIVE → COMPLETED; the confirmed-date breach timer armed | 4 |
| CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED → CUSTOMER_SLOT_CONFIRMED | Customer app: choose another date (offered in chat after a confirmed-date or no-arrival breach) | booking service | No status check | Stores the new date and re-arms the breach timer on it; the slot confirmation sent to TAS is dropped, because the task already has a confirmed date, so TAS, the CSP and the Technician keep the old date (ISS-BOOKING-68) | 4, 5 |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_CONFIRMED_RECHARGE_PENDING | The same confirm, for group G | booking service | Group G: the CSP hears of the date only after the first plan is paid | — | 4 |
| SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_PROPOSED_DATE_BREACHED | Timer at the end of working hours on the proposed date | booking service | Not refunded, no Technician, status below CUSTOMER_SLOT_AUTO_CONFIRMED | Moves the stored date one day on; a breach message to the customer with that next day as the new date; Customer booking state: → BREACHED_SLOT_OFFERED_NOT_CONFIRMED | 4 |
| CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED | Timer at the end of working hours on the slot date | booking service | Not refunded; status below INSTALLATION_ROHIT_ASSIGNED; no cancel guard | A breach message to the customer with the original confirmed date (no new date); Customer booking state: → BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN; for a slot-first booking, a later address save re-sends the connection request | 4 |
| CUSTOMER_SLOT_CONFIRMED, CX_CONFIRMED_BUT_SLOT_BREACHED → INSTALLATION_ROHIT_ASSIGNED | TAS's Technician-assigned message after CSP app: assign a Technician (also a CSP reschedule) | booking service | Refused only when an integration marker is set and status is already INSTALLATION_ROHIT_ASSIGNED or later; a cancel clears the marker, so a cancelled booking passes (ISS-BOOKING-03) | Booking install marker: → BOOKING_INSTALLATION_SLOT_ASSIGNED; Booking refund timer: → ROHIT_ASSIGNED; a masked-calling link to the Technician; the no-arrival breach timer armed | 5 |
| INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED | Timer at the end of working hours on the slot day | booking service | Not refunded; status below INSTALLATION_ROHIT_ARRIVED; no cancel guard | A breach message to the customer with the original confirmed date and the Technician's name and number, with the cancel popup hidden; no new date; nothing to the CSP; Customer booking state: → BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED | 5 |
| INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED → INSTALLATION_ROHIT_ARRIVED | TAS's arrival message (CSP app or Technician's app: confirm arrival) or its Aadhaar-verified message | booking service | No guard | Booking install marker: → BOOKING_ROHIT_ARRIVED or BOOKING_AADHAR_VERIFIED; Slot confirmation call: ACTIVE → CANCELLED; for the plan-at-booking group, Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED with no money | 5, 6 |
| INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED | TAS's create-account message at the speed-test step | booking service | Booking payment status reads INSTALLATION_PAYMENT_RECEIVED exactly | Booking payment status: INSTALLATION_PAYMENT_RECEIVED → INSTALLATION_PAYMENT_VERIFIED; the customer backend's customer record, with the deposit amount and transaction; then the create-plan message | 6 |
| DEVICE_ALLOTED → NETBOX_CONFIGURED | The create-plan message: the booking service asks the customer backend to activate the first plan | booking service | The customer backend's activation succeeds; no guard | First plan created (hand-off to `recharge-to-isp-renewal`); plan dates on the booking; a "Netbox ready" chat message; the 24-hour Handshake auto-verify armed for customer-picked slots | 6 |
| NETBOX_CONFIGURED → PARTNER_RATED | Customer app: rate the visit | booking service | First rating only; no lower bound, so any status turns PARTNER_RATED (ISS-BOOKING-03) | Reveals the Handshake code in chat, unless a live-group booking is not yet named or has no code (then held). A repeat rating sends the code again, except for the deposit group | 7 |
| VERIFIED, ADDRESS_PENDING, G2_TRIGGERED, ZERO_PARTNER_INTEREST, SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED, SLOT_PROPOSED_DATE_BREACHED, CUSTOMER_SLOT_CONFIRMED, SLOT_CONFIRMED_RECHARGE_PENDING, CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ARRIVED, DEVICE_ALLOTED → BOOKING_CANCELLED | Customer app: cancel the booking (serviceable location); a Wiom-side cancel route or cancel message | booking service | No guard on the current status, so it also runs from NETBOX_CONFIGURED, PARTNER_RATED or an already-cancelled booking (ISS-BOOKING-18) | Refund requests; the customer cancel also writes Booking payment status: BOOKING_AMOUNT_VERIFIED, INSTALLATION_PAYMENT_RECEIVED → COMPLETED_REFUND at once; the customer cancellation to Connection Lifecycle OS; clears address, date, Wi-Fi name, group and marker | 8 |
| VERIFIED, ADDRESS_PENDING, G2_TRIGGERED, ZERO_PARTNER_INTEREST, SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED, SLOT_PROPOSED_DATE_BREACHED, CUSTOMER_SLOT_CONFIRMED, SLOT_CONFIRMED_RECHARGE_PENDING, CX_CONFIRMED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ASSIGNED, ROHIT_ASSIGNED_BUT_SLOT_BREACHED, INSTALLATION_ROHIT_ARRIVED, DEVICE_ALLOTED → UNSERVICEABLE_V2 | The day-5 auto-close, the 14-day cap, the older 14-day refund entry, a final task-cancelled or closure-exhausted message from the CSP side, the connection-deactivated message, a mark-unserviceable message; or Customer app: cancel the booking at an unserviceable location | booking service | System paths force a full refund. The cap needs Booking status not negative and below NETBOX_CONFIGURED and Customer booking state not final, so it cannot fire after a cancel; the others have no status guard | Customer booking state: → CANCELLED_REFUND_INITIATED (lifecycle paths only); refund requests; the customer cancellation to Connection Lifecycle OS | 8 |

Any value can also be written by the open status-update route (ISS-BOOKING-20).

### Booking payment status · booking service

A second status field on the booking: what money has landed or gone back. A whole number with named values.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| COMPLETED_REFUND | Stored as −2. A refund completed, or a customer cancel wrote it before any refund | No | 8 |
| INITIATED_REFUND | Stored as −1. The legacy payment service started a refund of a transaction the booking holds | No | 8 |
| BOOKING_AMOUNT_PENDING | Stored as 0. Nothing paid | No | reached in other workflows |
| BOOKING_AMOUNT_REQUESTED | Stored as 2. Nothing writes it | No | none |
| BOOKING_AMOUNT_VERIFIED | Stored as 6. Booking payment landed: the booking fee, which for the plan-at-booking group (and group G and older date-before-payment bookings) includes the first plan | No | 1 |
| INSTALLATION_PAYMENT_REQUESTED | Stored as 7. Nothing writes it | No | none |
| INSTALLATION_PAYMENT_RECEIVED | Stored as 8. Customer security deposit, or the pay-at-install groups' first plan, landed; also written with no money at arrival for the plan-at-booking group | No | 5, 6 |
| INSTALLATION_PAYMENT_VERIFIED | Stored as 9. Account created after that payment | No | 6 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED | The booking-payment message; or booking create at a zero-fee location | booking service | The zero-fee path arms no refund clock and no Customer booking state | See Booking status: NO_STATUS → VERIFIED | 1 |
| BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED | The deposit-payment or installation-payment message after Customer app: pay the deposit or install-day payment; or TAS's arrival message (plan-at-booking group, no money) | booking service | A deposit payment for a zero-deposit group is refused and nothing records it (ISS-BOOKING-11); the app's deposit key from a pay-at-install group is read as an installation payment. No guard otherwise; it also writes over a refund status (ISS-BOOKING-03) | The fee-paid message to TAS (Install task: FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE); IVR calls cancelled; an older deposit booking held at SLOT_CONFIRMED_RECHARGE_PENDING is released | 6 |
| INSTALLATION_PAYMENT_RECEIVED → INSTALLATION_PAYMENT_VERIFIED | Account creation at the speed-test step | booking service | — | Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED | 6 |
| BOOKING_AMOUNT_VERIFIED, INSTALLATION_PAYMENT_RECEIVED → COMPLETED_REFUND | Customer app: cancel the booking at a serviceable location | booking service | Written with the cancel, before any refund | — | 8 |
| BOOKING_AMOUNT_VERIFIED, INSTALLATION_PAYMENT_RECEIVED, INSTALLATION_PAYMENT_VERIFIED, COMPLETED_REFUND → INITIATED_REFUND | The legacy payment service's refund-started message for the booking-fee leg | booking service | The transaction must match the booking, re-booking or deposit transaction; no check on the current value, so a customer cancel's early COMPLETED_REFUND goes back to INITIATED_REFUND, then forward again on completion. The deposit and installation legs ask for a started key the booking service drops; the installation-payment transaction never matches | The chat's refund-status reply flips from "completed" to "initiated" for the same cancel | 8 |
| INITIATED_REFUND, COMPLETED_REFUND → COMPLETED_REFUND | The legacy payment service's refund-completed message | booking service | Transaction match as above | Refund date and amount stored; a "refund completed" chat message (a deposit refund's result overwrites the stored amount and sends a second message) | 8 |
| INITIATED_REFUND → COMPLETED_REFUND | The same message | booking service | As above | As above | 8 |
| INITIATED_REFUND, COMPLETED_REFUND → BOOKING_AMOUNT_VERIFIED | A later booking-payment message | booking service | No guard (ISS-BOOKING-03) | — | 1 |
| BOOKING_AMOUNT_VERIFIED → BOOKING_AMOUNT_PENDING | A repeat booking create for the same mobile number | booking service | No guard (ISS-BOOKING-02) | Booking status: → NO_STATUS | 1 |

**Stays in step by:** nothing; it sits on the same record as Booking status and different handlers write the two.
They can disagree: a cancelled booking keeps BOOKING_AMOUNT_VERIFIED until the legacy payment service answers.

### Customer booking state · booking service

A second record keyed by the customer account: what the customer is told. The booking service's messages and
closures read it; the customer app does not (it reads Booking status, Booking payment status and the install
marker). Its timers are in [Measures and clocks](#measures-and-clocks).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PAID_NOT_CONFIRMED | Paid, address not submitted; reminders run and the day-5 auto-close is armed | No | 1 |
| AWAITING_CSP_ACTION | Booking confirmed and sent to the CSP side | No | 2, 3 |
| SLOT_OFFERED_AWAITING_CONFIRMATION | Nothing writes it | No | none |
| SLOT_CONFIRMED_AWAITING_TECHNICIAN | Written only on a path no caller reaches | No | none |
| TECHNICIAN_ASSIGNED | Nothing writes it | No | none |
| TECHNICIAN_ARRIVED | Nothing writes it | No | none |
| WORK_UNDER_WAY | Nothing writes it, so the cap's "install under way" deferral never applies | No | none |
| NO_CSP_ACTION_YET_DELAYED | Two days since confirmation with no CSP action ever recorded | No | 3 |
| NO_CSP_WORKING_NOW_DELAYED | Two days since confirmation; a CSP acted once, none is acting now | No | 3 |
| BREACHED_SLOT_OFFERED_NOT_CONFIRMED | Proposed date passed, unconfirmed | No | 4 |
| BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN | Confirmed date passed, no Technician | No | 4 |
| BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED | Technician assigned, did not arrive on the day | No | 5 |
| CANCELLED_REFUND_INITIATED | Cancelled by a lifecycle closure, refund asked for | Yes | 8 |
| CANCELLED_REFUNDED | Nothing writes it; refund results never update this record | Yes | none |
| INSTALLED | Handshake code verified, by the Technician's entry or the 24-hour auto-verify | Yes | 7 |

```mermaid
stateDiagram-v2
  [*] --> PAID_NOT_CONFIRMED : booking payment
  PAID_NOT_CONFIRMED --> AWAITING_CSP_ACTION : address saved or slot-first allocation
  AWAITING_CSP_ACTION --> PAID_NOT_CONFIRMED : later booking payment
  AWAITING_CSP_ACTION --> NO_CSP_ACTION_YET_DELAYED : two days, no action
  AWAITING_CSP_ACTION --> NO_CSP_WORKING_NOW_DELAYED : two days, none acting
  AWAITING_CSP_ACTION --> BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN : slot day ends
  AWAITING_CSP_ACTION --> BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED : slot day ends
  AWAITING_CSP_ACTION --> BREACHED_SLOT_OFFERED_NOT_CONFIRMED : proposed day ends
  PAID_NOT_CONFIRMED --> CANCELLED_REFUND_INITIATED : day-5 auto-close
  AWAITING_CSP_ACTION --> CANCELLED_REFUND_INITIATED : closure or 14-day cap
  AWAITING_CSP_ACTION --> INSTALLED : Handshake code verified
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PAID_NOT_CONFIRMED | The booking-payment message | booking service | Needs a customer account on the booking | Reminders every 6 working hours, the day-5 auto-close and the 14-day cap armed | 1 |
| AWAITING_CSP_ACTION → PAID_NOT_CONFIRMED | A booking-payment message after confirmation | booking service | No check on the current value: when the payment completes a slot-first or group G booking it confirms first, then this overwrites it | Re-arms the reminders and the day-5 auto-close | 1 |
| PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION | Customer app: save the address (save route); or, for the live groups, the request trigger once the status reads CUSTOMER_SLOT_CONFIRMED and an address exists | booking service | Three other address routes skip it | Cancels the reminders and day-5 auto-close; arms the two-day zero-action window and the slot-day check-ins | 2 |
| AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED | Two-day zero-action window | booking service | Booking status not negative; no CSP action ever recorded; not breached. It cannot see a Technician or a configured Netbox | A delay message | 3 |
| AWAITING_CSP_ACTION → NO_CSP_WORKING_NOW_DELAYED | The same window | booking service | A CSP acted once and the booking reads no live action | A delay message | 3 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED → BREACHED_SLOT_OFFERED_NOT_CONFIRMED | Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → SLOT_PROPOSED_DATE_BREACHED | booking service | Not final, not already breached | None of its own: the message goes with the Booking status move | 4 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED → BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN | Booking status: CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED | booking service | As above | As above | 4 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED → BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED | Booking status: INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED | booking service | As above | As above | 5 |
| PAID_NOT_CONFIRMED → CANCELLED_REFUND_INITIATED | Day-5 auto-close | booking service | Still PAID_NOT_CONFIRMED; Booking status not negative and below NETBOX_CONFIGURED | Booking status: → UNSERVICEABLE_V2 with a full refund | 8 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED, BREACHED_SLOT_OFFERED_NOT_CONFIRMED, BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN, BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED, PAID_NOT_CONFIRMED → CANCELLED_REFUND_INITIATED | A final task-cancelled or closure-exhausted message from the CSP side; or the 14-day cap | booking service | The cap needs Booking status not negative and below NETBOX_CONFIGURED, and this state not final; WORK_UNDER_WAY would defer it, but nothing writes it | Booking status: → UNSERVICEABLE_V2 with a full refund; a system cancellation that moves Connection: PENDING_INSTALL → PENDING_DEACTIVATION and ends the install task, even mid-install; a closure message quoting the total paid | 8 |
| AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED, BREACHED_SLOT_OFFERED_NOT_CONFIRMED, BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN, BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED, PAID_NOT_CONFIRMED → INSTALLED | The booking service's Handshake-code check passes (TAS on the Technician's entry, or the 24-hour auto-verify) | booking service | Runs after the Handshake-code flag is saved; if an earlier step fails, it never runs | Cancels the pre-install timers; the customer account marked installed in user registry | 7 |

**Stays in step by:** nothing. Customer and Wiom-side cancels never write it, so a cancelled booking can still read
AWAITING_CSP_ACTION. It can disagree with Booking status in every direction.

### Booking install marker · booking service

A free-text field on the booking naming the last install signal. The customer app reads one value of it:
VERIFY_HAPPY_CODE switches the chat banner to "internet on". Slot messages from the CSP side write whatever value
they carry.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| BOOKING_SLOT_PROPOSAL | The CSP proposed a date | No | 4 |
| BOOKING_CALLING_DETAILS_SCHEDULED | A callback was booked from an IVR call | No | 4 |
| BOOKING_INSTALLATION_SLOT_ASSIGNED | A Technician was assigned | No | 5 |
| BOOKING_INSTALLATION_SLOT_RE_ASSIGNED | Defined for a reassignment; written only if a sender puts it in a message | No | none |
| BOOKING_INSTALLATION_SLOT_REJECTED | Defined for a rejected slot; written only if a sender puts it in a message | No | none |
| BOOKING_MARK_INTEREST | Defined for a CSP marking interest; written only if a sender puts it in a message | No | none |
| BOOKING_INSTALLATION_STARTED | Installation started message | No | 5 |
| BOOKING_ROHIT_ARRIVED | Technician arrival | No | 5 |
| BOOKING_AADHAR_VERIFIED | Aadhaar step passed | No | 6 |
| BOOKING_CREATE_SIGNAL | The Wi-Fi password was saved and the Handshake code made | No | 6 |
| BOOKING_CREATE_ACCOUNT | The customer account was created | No | 6 |
| VERIFY_HAPPY_CODE | Handshake code verified | Yes | 7 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → BOOKING_SLOT_PROPOSAL | TAS's slot-proposal message | booking service | As for Booking status | — | 4 |
| BOOKING_SLOT_PROPOSAL → BOOKING_CALLING_DETAILS_SCHEDULED | IVR call: press 9 | booking service | — | Slot callback request: (new) → SCHEDULED | 4 |
| BOOKING_SLOT_PROPOSAL, BOOKING_CALLING_DETAILS_SCHEDULED → BOOKING_INSTALLATION_SLOT_ASSIGNED | TAS's Technician-assigned message | booking service | — | Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED | 5 |
| BOOKING_INSTALLATION_SLOT_ASSIGNED → BOOKING_ROHIT_ARRIVED | TAS's arrival message | booking service | — | Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED | 5 |
| BOOKING_INSTALLATION_SLOT_ASSIGNED, BOOKING_ROHIT_ARRIVED → BOOKING_AADHAR_VERIFIED | TAS's Aadhaar-verified message | booking service | — | Identity images stored | 6 |
| BOOKING_AADHAR_VERIFIED → BOOKING_CREATE_ACCOUNT | Account creation at the speed-test step | booking service | — | Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED; links the Netbox to the booking | 6 |
| BOOKING_CREATE_ACCOUNT → BOOKING_CREATE_SIGNAL | Customer app: set the Wi-Fi password, once the Netbox is linked; or the Netbox-side signal that re-sends a password saved earlier | booking service | Before the Netbox is linked, the password save only stores the password and makes the Handshake code, and the marker stays | Handshake code made if none exists; a push of the customer's name and password towards the Netbox, with no acknowledgement. Only the customer's own save, with the Netbox linked, arms the 24-hour Handshake auto-verify (not for a slot-first booking with a date, armed at the first plan instead); the Netbox-side re-send and a password saved before the link never arm it | 6 |
| BOOKING_CREATE_SIGNAL, BOOKING_CREATE_ACCOUNT → VERIFY_HAPPY_CODE | The booking service's Handshake-code check passes | booking service | — | Customer booking state: → INSTALLED; the customer app shows internet on | 7 |

**Stays in step by:** nothing; it is a last-write marker. A cancel clears it. Arrival and Aadhaar can land in
either order.

### Booking refund timer · booking service

A text field naming the stage that last armed a configurable refund timer. Wiom Hub's Booking Refund Config sets
the days per stage, but the timer's handler is retired: **when it fires, nothing happens**. The field also types
the names of every other booking timer.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| BOOKING_FEE_PAID | Written at the booking payment | No | 1 |
| ADDRESS_VERIFIED | Written at an address save | No | 2 |
| PARTNER_MARK_INTEREST | Written when a CSP marks interest | No | 3 |
| SLOT_CONFIRMED_BY_CUSTOMER | Written at a slot accept | No | 4 |
| ROHIT_ASSIGNED | Written at Technician assignment | No | 5 |
| ROHIT_ARRIVED | Written at arrival, installation start or Aadhaar | No | 5 |
| ALL_PARTNER_DECLINES | A timer name; never stored here | No | none |
| DELAYED_INSTALLATION_CHECK | A timer name; never stored here | No | none |
| AUTO_VERIFY_HAPPY_CODE_24H | A timer name; never stored here | No | none |
| ZERO_PARTNER_INTEREST_48H | A timer name; never stored here | No | none |
| NO_ACTIVE_INTEREST_48H_AFTER_BOOKING_CONFIRMED | A timer name; never stored here | No | none |
| SLOT_PROPOSED_DATE_BREACHED | A timer name; never stored here | No | none |
| CX_CONFIRMED_SLOT_DATE_BREACHED | A timer name; never stored here | No | none |
| ROHIT_ASSIGNED_DATE_BREACHED | A timer name; never stored here | No | none |
| ROHIT_ARRIVED_DATE_BREACHED | A timer name; never stored here | No | none |
| SLOT_AUTO_CANCEL_NO_RECHARGE_3D | A timer name; never stored here | No | none |
| NETBOX_NAMING_REMINDER_10M | A timer name; never stored here | No | none |
| SD_PAYMENT_NUDGE | A timer name; never stored here | No | none |
| JOURNEY_GUARDIAN_ADDRESS_ORPHAN | A timer name; never stored here | No | none |
| JOURNEY_GUARDIAN_SLOT_ORPHAN | A timer name; never stored here | No | none |
| RECHARGE_NUDGE_HEADS_UP | A timer name; never stored here | No | none |
| RECHARGE_NUDGE_LAST_CALL | A timer name; never stored here | No | none |
| PAID_NOT_CONFIRMED_REMINDER | A timer name; never stored here | No | none |
| PAID_NOT_CONFIRMED_AUTO_CLOSE | A timer name; never stored here | No | none |
| LIFECYCLE_ZERO_ACTION_WINDOW | A timer name; never stored here | No | none |
| LIFECYCLE_CAP_CLOSURE | A timer name; never stored here | No | none |
| LIFECYCLE_SLOT_DAY_MORNING | A timer name; never stored here | No | none |
| LIFECYCLE_SLOT_DAY_AFTERNOON | A timer name; never stored here | No | none |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → BOOKING_FEE_PAID | The booking-payment message | booking service | — | A retired refund timer armed | 1 |
| BOOKING_FEE_PAID → ADDRESS_VERIFIED | Customer app: save the address | booking service | — | As above | 2 |
| ADDRESS_VERIFIED → PARTNER_MARK_INTEREST | A CSP-interest message from the older installation service | booking service | — | Records a CSP action for Customer booking state | 3 |
| ADDRESS_VERIFIED, PARTNER_MARK_INTEREST → SLOT_CONFIRMED_BY_CUSTOMER | Customer app: confirm a date | booking service | — | As above | 4 |
| SLOT_CONFIRMED_BY_CUSTOMER → ROHIT_ASSIGNED | TAS's Technician-assigned message | booking service | — | As above | 5 |
| ROHIT_ASSIGNED → ROHIT_ARRIVED | TAS's arrival or Aadhaar message | booking service | — | As above | 5 |

**Stays in step by:** nothing reads it but its own scheduler.

## Slot confirmation call

### Slot confirmation call · booking service

One record per IVR call attempt that asks the customer to confirm a CSP-proposed date. Values are stored as numbers;
the code's names are mixed case (Active, Completed, Cancelled, Rescheduled, Callback, AutoConfirmed).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ACTIVE | Stored as 0. A call is scheduled | No | 4 |
| COMPLETED | Stored as 1. The slot was accepted, by any channel | Yes | 4 |
| CANCELLED | Stored as 2. Called off by a cancel, an arrival, a payment or a Wiom Hub callback | Yes | 4, 5, 6, 8 |
| RESCHEDULED | Stored as 3. Replaced by a newer proposal's calls | Yes | 4 |
| CALLBACK | Stored as 4. The customer pressed 9 for a callback | Yes | 4 |
| AUTOCONFIRMED | Stored as 5 (AutoConfirmed). The last try passed unanswered; **the slot is not confirmed** | Yes | 4 |

```mermaid
stateDiagram-v2
  [*] --> ACTIVE : CSP proposes a date
  ACTIVE --> RESCHEDULED : newer proposal
  ACTIVE --> COMPLETED : slot accepted
  ACTIVE --> CALLBACK : customer presses 9
  ACTIVE --> CANCELLED : cancel, arrival or payment
  ACTIVE --> AUTOCONFIRMED : last try unanswered
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ACTIVE | TAS's slot-proposal message | booking service | One record per try; up to 4 tries (prod config) | IVR places a broadcast call that names the day | 4 |
| ACTIVE → RESCHEDULED | A newer slot proposal | booking service | — | New tries scheduled | 4 |
| ACTIVE → COMPLETED | Any slot accept: Customer app, IVR call: press 1, Wiom Hub callback screen | booking service | — | Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED | 4 |
| ACTIVE → CALLBACK | IVR call: press 9 | booking service | — | Slot callback request: (new) → SCHEDULED | 4 |
| ACTIVE → CANCELLED | A cancel; TAS's arrival message; a deposit or installation payment; the Wiom Hub callback screen | booking service | — | — | 4, 5, 6, 8 |
| ACTIVE → AUTOCONFIRMED | The last try finds no answer | booking service | Booking status below INSTALLATION_ROHIT_ASSIGNED | Nothing: auto-confirm is a no-op | 4 |

Pressing 2 ("no") schedules another try and stores nothing new.

## Slot callback request

### Slot callback request · booking service

A request for a person to call the customer about the date, made from an IVR call. Stored as numbers; the code's
names are below.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Stored as 1. Nothing in this workflow writes it | No | none |
| SCHEDULED | Stored as 4. Waiting for a call | No | 4 |
| ACCEPTED | Stored as 8. Written only by Wiom Hub's callback screen, which is out of the menu and its route commented out | Yes | none |
| ACCEPTED_FROM_APP | Stored as 10. The customer accepted the date in the app | Yes | 4 |
| DECLINED | Stored as 15. As ACCEPTED: only the hidden screen writes it | Yes | none |
| CANCELLED | Stored as 16. Booking cancelled | Yes | 8 |
| EXPIRED | Stored as 20. An IVR run found the booking no longer eligible | Yes | 4 |

```mermaid
stateDiagram-v2
  [*] --> SCHEDULED : customer presses 9
  SCHEDULED --> ACCEPTED_FROM_APP : customer accepts in app
  SCHEDULED --> CANCELLED : booking cancelled
  SCHEDULED --> EXPIRED : booking no longer eligible
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → SCHEDULED | IVR call: press 9 | booking service | — | Booking install marker: BOOKING_SLOT_PROPOSAL → BOOKING_CALLING_DETAILS_SCHEDULED; Slot confirmation call: ACTIVE → CALLBACK | 4 |
| SCHEDULED → ACCEPTED_FROM_APP | Customer app: confirm the proposed date | booking service | — | — | 4 |
| SCHEDULED → CANCELLED | A booking cancel | booking service | — | — | 8 |
| SCHEDULED → EXPIRED | An IVR run on an ineligible booking | booking service | — | — | 4 |

**Nobody** works SCHEDULED requests in the code read: the only screen that lists them is commented out of Wiom Hub.

## Cancel call request

### Cancel call request · booking service

Made when the customer, on the cancel screen, asks for a call instead (reasons such as price, delay or an unclear
process). Stored as text.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | Stored as `REQUESTED`; the only value, and nothing changes it | No | 8 |

```mermaid
stateDiagram-v2
  [*] --> REQUESTED : customer asks for a call
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → REQUESTED | Customer app: request a call from the cancel screen | booking service | — | Nothing; no code reads the record | 8 |

**Nobody** works these requests in the code read; whether a team reads the table directly is UNKNOWN.

## Connection

### Connection · Connection Lifecycle OS

The same lifecycle as in `netbox-recovery`. This workflow creates the connection and moves it to ACTIVE, or ends it
before install.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | Booked, not yet accepted by a CSP | No | 2, 3, 7, 8 |
| PENDING_INSTALL | A CSP accepted; not yet installed | No | 3 to 7 |
| ACTIVE | Serving the customer | No | 7 |
| PAUSED | Held | No | reached in other workflows |
| PENDING_DEACTIVATION | A deactivation started; nothing in this workflow finishes it | No | 8 |
| DEACTIVATED | Ended | Yes | 8 |

```mermaid
stateDiagram-v2
  [*] --> REQUESTED : connection request
  REQUESTED --> PENDING_INSTALL : allocation accepted
  PENDING_INSTALL --> ACTIVE : installation confirmed
  PENDING_INSTALL --> REQUESTED : install failed, tries left, or Netbox not bound
  PENDING_INSTALL --> PENDING_DEACTIVATION : tries exhausted or customer cancels
  REQUESTED --> DEACTIVATED : customer cancels or request expires
  REQUESTED --> PENDING_DEACTIVATION : CSP-wide deactivation at CSP exit
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → REQUESTED | The booking service's connection request (address save, or the slot-first allocation) | Connection Lifecycle OS | The location resolves to a zone; an open REQUESTED or PENDING_INSTALL connection for the customer is reused. The booking-fee flag it carries is never read | Allocation: (new) → UNASSIGNED; the request-expiry timer armed | 2 |
| REQUESTED → PENDING_INSTALL | Demand Allocation OS's *allocation accepted* (Allocation: ASSIGNED → ACCEPTED) | Connection Lifecycle OS | Still REQUESTED | Records the CSP; TAS latches acceptance on the install task | 3 |
| PENDING_INSTALL → ACTIVE | TAS's *installation confirmed* at the Handshake code (Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING) | Connection Lifecycle OS | Install window check, skipped when TAS reports the deposit paid (a read error counts as paid); Asset Custody OS says the Netbox is bound | Allocation: ACCEPTED → ACTIVE; Customer access: (new) → CAEO_STATE_BLOCKED; Connection copy: (new) → ACTIVE; an install quality signal | 7 |
| PENDING_INSTALL → REQUESTED | TAS's install failure while the try count is below the limit; or *installation confirmed* while the Netbox reads unbound | Connection Lifecycle OS | The count starts at 0 and the limit is checked before adding, so three failures retry and the fourth ends the connection (code default 3). The unbound branch counts any lookup error as unbound, adds one to the same count and does not check the limit (ISS-BOOKING-10) | Failure: clears the CSP; Allocation: ACCEPTED → UNASSIGNED and a reroute. Unbound: nothing else moves; the request expiry later moves Connection: REQUESTED → DEACTIVATED, and the booking service skips the refund because the Handshake is recorded | 3, 7 |
| PENDING_INSTALL → PENDING_DEACTIVATION | TAS's install failure with tries exhausted; or the booking service's customer cancellation | Connection Lifecycle OS | — | Exhaustion: a closure to the booking service (Booking status: → UNSERVICEABLE_V2). Cancel: TAS cancels the install task (Install task: → CANCELLED_BY_CUSTOMER). Nothing later finishes the deactivation | 8 |
| REQUESTED, PENDING_INSTALL → PENDING_DEACTIVATION | Exit OS's CSP-wide deactivation (an integrity exit start or the reallocation timeout) | Connection Lifecycle OS | Every such connection of the exiting CSP | Install task: → CANCELLED_BY_UPSTREAM; the booking service is told nothing, so the booking waits for the 14-day cap's cancel and refund; nothing later finishes the deactivation | 8 |
| REQUESTED → DEACTIVATED | The booking service's customer cancellation; or request expiry (7 days from REQUESTED, code default) | Connection Lifecycle OS | — | Allocation: UNASSIGNED, ASSIGNED → RELEASED; expiry also sends the booking service a refund closure | 8 |

## Allocation

### Allocation · Demand Allocation OS

Which CSP the connection is offered to. One record per connection.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| UNASSIGNED | Waiting for routing | No | 2, 3 |
| ASSIGNED | Offered to one CSP; the acceptance window runs | No | 3 |
| DECLINED | Checked as a move, never stored: a decline is stored as UNASSIGNED | No | none |
| ACCEPTED | The CSP acted on it | No | 3 to 7 |
| ACTIVE | The connection went live | No | 7 |
| REALLOCATION_PENDING | Moved off a CSP by enforcement or exit; nothing moves it on | No | reached in other workflows |
| REASSIGNED | Never stored | No | none |
| RELEASED | The connection ended | Yes | 8 |

```mermaid
stateDiagram-v2
  [*] --> UNASSIGNED : connection requested
  UNASSIGNED --> ASSIGNED : routing picks a CSP
  ASSIGNED --> ACCEPTED : CSP's first action
  ASSIGNED --> UNASSIGNED : decline or acceptance window passes
  ACCEPTED --> UNASSIGNED : install failed, tries left
  ACCEPTED --> ACTIVE : connection activated
  UNASSIGNED --> RELEASED : connection ended
  ASSIGNED --> RELEASED : connection ended
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → UNASSIGNED | Connection Lifecycle OS's *connection requested* | Demand Allocation OS | — | Routing runs at once | 2 |
| UNASSIGNED → ASSIGNED | Routing picks a CSP | Demand Allocation OS | Candidates are the booking's ranked CSP list; then zone, permanent refusals, Demand Exposure Band, cooldown, same-connection limit, quality tier, distance, utilisation | Install task: (new) → AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL or AWAITING_TECHNICIAN_ASSIGNMENT; the acceptance window armed (2 hours, code default) | 3 |
| ASSIGNED → ACCEPTED | TAS's *accepted*, *slot selected* or *Technician assigned*, whichever comes first | Demand Allocation OS | The event's CSP is the allocation's (the slot-selected event carries none, so it skips the check) | Connection: REQUESTED → PENDING_INSTALL; closes the acceptance window | 3 |
| ASSIGNED → UNASSIGNED | TAS's *declined* (CSP app: decline); or the acceptance window passes and TAS echoes the cancel | Demand Allocation OS | Only while ASSIGNED; the timeout path has no CSP check | A permanent refusal record for a decline; a cooldown (4 hours, code default); the same-connection counter; an immediate reroute (back to ASSIGNED for another CSP) | 3 |
| ACCEPTED → UNASSIGNED | Connection Lifecycle OS's retry after an install failure | Demand Allocation OS | Written directly, outside the state machine | Exit record (CSP-reported failure or system timeout); cooldown; reroute | 3 |
| ACCEPTED → ACTIVE | Connection Lifecycle OS's *connection activated* | Demand Allocation OS | — | The CSP's active-connection count | 7 |
| UNASSIGNED, ASSIGNED → RELEASED | Connection Lifecycle OS's *connection deactivated* | Demand Allocation OS | — | — | 8 |
| ASSIGNED → DECLINED | A decline | Demand Allocation OS | The state machine allows it; the code stores UNASSIGNED instead | — | none |
| REALLOCATION_PENDING → REASSIGNED | Reallocation | Demand Allocation OS | Nothing writes it | — | none |

Routing that fails five times (code default) sends a routing-failure signal; Connection Lifecycle OS then closes
the booking as "no CSP findable" while the connection is REQUESTED.

## Install task

### Install task · TAS

The main lifecycle: one install task per allocation offer. A reroute makes a new task for the new CSP and cancels
any open one on the connection.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ASSIGNED | Creation; never stored | No | none |
| ACCEPTED | Old creation value, kept for old rows; nothing writes it | No | none |
| AWAITING_CSP_ACCEPTANCE | Waiting for the CSP's explicit accept; only for CSPs enrolled in the acceptance rollout | No | 3 |
| AWAITING_SLOT_PROPOSAL | Waiting for the CSP to propose a date | No | 3, 4 |
| AWAITING_CUSTOMER_SCHEDULE | Waiting for the customer's own date; passed through at once in practice | No | 4 |
| SLOT_SELECTED | The CSP proposed a date; passed through at once | No | 4 |
| AWAITING_CUSTOMER_SLOT_CONFIRMATION | Waiting for the customer to confirm the CSP's date | No | 4 |
| SLOT_CONFIRMED_BY_CUSTOMER | Date confirmed; passed through at once | No | 4 |
| SLOT_AUTO_CONFIRMED | Nothing calls the auto-confirm | No | none |
| AWAITING_TECHNICIAN_ASSIGNMENT | Date agreed; no Technician | No | 3, 4, 5 |
| TECHNICIAN_ASSIGNED | A member is named | No | 5 |
| ARRIVED_AT_SITE | Arrival confirmed | No | 5, 6 |
| INSTALLATION_IN_PROGRESS_PRE_FEE | Selfie taken; identity check next | No | 6 |
| FEE_COLLECTION_PENDING | Waiting for the customer security deposit (or the group's install-day payment) | No | 6 |
| INSTALLATION_IN_PROGRESS_POST_FEE | Paid; Netbox setup, photos, speed test | No | 6 |
| AWAITING_CUSTOMER_OTP | Waiting for the Handshake code from the customer | No | 7 |
| RATING_PENDING | Handshake code passed; the connection is already ACTIVE and the payout chain started; the install can still be cancelled | No | 7 |
| CONNECTION_ACTIVE | The CSP or Technician rated the customer | Yes | 7 |
| INSTALLATION_CANCELLED_ONSITE | Cancelled at the home; no app sends it | Yes | 8 |
| INSTALLATION_REPORTED_FAILED | The CSP reported it cannot do the install | Yes | 8 |
| CANCELLED_BY_CUSTOMER | The customer cancelled | Yes | 8 |
| CANCELLED_BY_UPSTREAM | A system cancel: acceptance window, install deadline, reroute, deactivation | Yes | 3, 8 |
| INSTALLATION_EXPIRED | Task expiry; nothing schedules it | Yes | none |
| DECLINED | The CSP declined before accepting | Yes | 3 |

```mermaid
stateDiagram-v2
  [*] --> AWAITING_CSP_ACCEPTANCE : allocation assigned, enrolled CSP
  [*] --> AWAITING_SLOT_PROPOSAL : allocation assigned, no date
  [*] --> AWAITING_TECHNICIAN_ASSIGNMENT : allocation assigned, customer date
  AWAITING_CSP_ACCEPTANCE --> AWAITING_TECHNICIAN_ASSIGNMENT : accept, date on file
  AWAITING_CSP_ACCEPTANCE --> AWAITING_SLOT_PROPOSAL : accept, no date
  AWAITING_CSP_ACCEPTANCE --> DECLINED : decline
  AWAITING_SLOT_PROPOSAL --> SLOT_SELECTED : CSP proposes
  SLOT_SELECTED --> AWAITING_CUSTOMER_SLOT_CONFIRMATION : at once
  AWAITING_CUSTOMER_SLOT_CONFIRMATION --> SLOT_CONFIRMED_BY_CUSTOMER : customer confirms
  AWAITING_SLOT_PROPOSAL --> SLOT_CONFIRMED_BY_CUSTOMER : customer date arrives
  SLOT_CONFIRMED_BY_CUSTOMER --> AWAITING_TECHNICIAN_ASSIGNMENT : at once
  AWAITING_TECHNICIAN_ASSIGNMENT --> TECHNICIAN_ASSIGNED : assign
  TECHNICIAN_ASSIGNED --> ARRIVED_AT_SITE : arrival
  ARRIVED_AT_SITE --> INSTALLATION_IN_PROGRESS_PRE_FEE : selfie
  INSTALLATION_IN_PROGRESS_PRE_FEE --> FEE_COLLECTION_PENDING : identity check
  FEE_COLLECTION_PENDING --> INSTALLATION_IN_PROGRESS_POST_FEE : deposit paid
  INSTALLATION_IN_PROGRESS_POST_FEE --> AWAITING_CUSTOMER_OTP : speed test
  AWAITING_CUSTOMER_OTP --> RATING_PENDING : Handshake code passes
  RATING_PENDING --> CONNECTION_ACTIVE : rate the customer
  TECHNICIAN_ASSIGNED --> INSTALLATION_REPORTED_FAILED : report failed
  FEE_COLLECTION_PENDING --> INSTALLATION_REPORTED_FAILED : report failed
  AWAITING_TECHNICIAN_ASSIGNMENT --> CANCELLED_BY_UPSTREAM : deadline, window or reroute
  RATING_PENDING --> CANCELLED_BY_CUSTOMER : customer cancels
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → AWAITING_CSP_ACCEPTANCE | Demand Allocation OS's *allocation assigned* | TAS | The CSP is enrolled in the acceptance rollout (default off; prod UNKNOWN) | A full-page push and home-feed card; the acceptance window shows as a countdown | 3 |
| (new) → AWAITING_SLOT_PROPOSAL | *Allocation assigned* | TAS | Not enrolled; the booking has no customer-confirmed date | Home-feed card; slot-proposal badge timer | 3 |
| (new) → AWAITING_TECHNICIAN_ASSIGNMENT | *Allocation assigned* | TAS | Not enrolled; the booking already carries the customer's date. Passes through AWAITING_CUSTOMER_SCHEDULE and SLOT_CONFIRMED_BY_CUSTOMER in one transaction | Install deadline clock anchored on the slot day; assignment badge timer. The allocation stays ASSIGNED until the CSP names a Technician, so the acceptance window keeps running | 3 |
| AWAITING_CSP_ACCEPTANCE → AWAITING_TECHNICIAN_ASSIGNMENT | CSP app: accept the booking | TAS | A date on file | Allocation: ASSIGNED → ACCEPTED | 3 |
| AWAITING_CSP_ACCEPTANCE → AWAITING_SLOT_PROPOSAL | CSP app: accept the booking | TAS | No date on file | Allocation: ASSIGNED → ACCEPTED | 3 |
| AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE, AWAITING_TECHNICIAN_ASSIGNMENT → DECLINED | CSP app: decline the booking (any "can't do it" before acceptance is turned into a decline) | TAS | Refused once acceptance is latched | Allocation: ASSIGNED → UNASSIGNED and a reroute; a task-cancelled message to the booking service with further attempts expected | 3 |
| AWAITING_SLOT_PROPOSAL → SLOT_SELECTED | CSP app: propose a date | TAS | Refused while AWAITING_CUSTOMER_SCHEDULE; past dates are not refused | Allocation: ASSIGNED → ACCEPTED; Booking status: G2_TRIGGERED → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED | 4 |
| SLOT_SELECTED → AWAITING_CUSTOMER_SLOT_CONFIRMATION | The same command, at once | TAS | — | Confirm timeout and nudge timers armed; neither has a handler | 4 |
| AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER | The booking service's *slot confirmed* | TAS | — | — | 4 |
| AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE → SLOT_CONFIRMED_BY_CUSTOMER | The booking service's *slot confirmed* for a customer-picked date that arrives after creation | TAS | For an enrolled CSP's task still at AWAITING_CSP_ACCEPTANCE, the date is only parked ; from AWAITING_TECHNICIAN_ASSIGNMENT on, TAS logs the message and keeps its own date | — | 4 |
| SLOT_CONFIRMED_BY_CUSTOMER → AWAITING_TECHNICIAN_ASSIGNMENT | At once | TAS | — | Install deadline clock anchored on the slot day | 4 |
| AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_AUTO_CONFIRMED | Auto-confirm | TAS | Nothing calls it | — | none |
| SLOT_AUTO_CONFIRMED → AWAITING_TECHNICIAN_ASSIGNMENT | At once | TAS | Unreachable | — | none |
| AWAITING_CUSTOMER_SLOT_CONFIRMATION → AWAITING_SLOT_PROPOSAL | Customer reschedule | TAS | Nothing calls it | — | none |
| AWAITING_TECHNICIAN_ASSIGNMENT → TECHNICIAN_ASSIGNED | CSP app: assign a Technician | TAS | Must change the assignee; the member is not checked against the CSP (ISS-BOOKING-08) | Allocation: ASSIGNED → ACCEPTED if still ASSIGNED; Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED | 5 |
| TECHNICIAN_ASSIGNED → TECHNICIAN_ASSIGNED | CSP app: change the Technician | TAS | Allowed in every non-final state from TECHNICIAN_ASSIGNED on, including mid-install | The booking service's reassign message | 5 |
| TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE | CSP app or Technician's app: confirm arrival | TAS | A Technician-role caller must be the named one | Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED; fee badge timer if the deposit is unpaid | 5 |
| ARRIVED_AT_SITE → INSTALLATION_IN_PROGRESS_PRE_FEE | Selfie step | TAS | Steps in strict order | — | 6 |
| INSTALLATION_IN_PROGRESS_PRE_FEE → FEE_COLLECTION_PENDING | Aadhaar step | TAS | — | Install deposit: NOT_APPLICABLE → PENDING; the Aadhaar message to the booking service; if a payment already landed, the fee-paid move runs at once | 6 |
| FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE | The booking service's fee-paid message after Customer app: pay the deposit; or the pre-paid flag at the Aadhaar step | TAS | The message is matched only to a PENDING_INSTALL connection | Install deposit: PENDING → PAID | 6 |
| INSTALLATION_IN_PROGRESS_POST_FEE → INSTALLATION_IN_PROGRESS_POST_FEE | Steps: ISP account shared, connection info (Netbox and PPPoE ID), device photo | TAS | The deposit reads PAID | Connection info binds the Netbox (Asset Custody OS links the connection; no custody state moves); the device photo sends wiring done | 6 |
| INSTALLATION_IN_PROGRESS_POST_FEE → AWAITING_CUSTOMER_OTP | Speed-test step | TAS | A failed test can still be submitted | The create-account message: Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED → NETBOX_CONFIGURED (first plan); Handshake badge timer | 6 |
| AWAITING_CUSTOMER_OTP → RATING_PENDING | CSP app or Technician's app: enter the Handshake code; TAS asks the booking service | TAS | 3 tries per issue (code default), reset by a resend; the booking service passes any code once its own flag is set (ISS-BOOKING-13, ISS-BOOKING-14) | Netbox custody: CUSTODIED, IDLE, CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF, DEPLOYED → DEPLOYED (when a Netbox is bound); Connection: PENDING_INSTALL → ACTIVE; Quality OS gets the outcome CONNECTION_ACTIVE; Install task verification: (new) → PENDING or a direct seed to the Renewal Validator (install payout chain) | 7 |
| AWAITING_CUSTOMER_OTP → AWAITING_CUSTOMER_OTP | A wrong code | TAS | — | Try count rises | 7 |
| RATING_PENDING → CONNECTION_ACTIVE | CSP app or Technician's app: rate the customer | TAS | Handshake code verified | Install task status: OPEN → COMPLETED; a check on rating and optical power whose result nothing reads | 7 |
| AWAITING_SLOT_PROPOSAL, SLOT_SELECTED, AWAITING_CUSTOMER_SLOT_CONFIRMATION, SLOT_CONFIRMED_BY_CUSTOMER, AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING → INSTALLATION_REPORTED_FAILED | CSP app: can't do the install (one of the server's reasons) | TAS | After acceptance; not once the deposit is paid | Install task status: OPEN → CANCELLED; Connection: PENDING_INSTALL → REQUESTED (tries left) or PENDING_INSTALL → PENDING_DEACTIVATION (exhausted); a task-cancelled message to the booking service | 8 |
| ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING, INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP, RATING_PENDING → INSTALLATION_CANCELLED_ONSITE | Cancel on site | TAS | No app sends it | An event nobody reads; connection and allocation stay as they were | 8 |
| AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE, SLOT_SELECTED, AWAITING_CUSTOMER_SLOT_CONFIRMATION, SLOT_CONFIRMED_BY_CUSTOMER, SLOT_AUTO_CONFIRMED, AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING, INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP, RATING_PENDING → CANCELLED_BY_CUSTOMER | Connection Lifecycle OS's customer cancellation (from Customer app: cancel the booking) | TAS | The cancellation's source reads customer | Install task status: OPEN → CANCELLED | 8 |
| AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE, SLOT_SELECTED, AWAITING_CUSTOMER_SLOT_CONFIRMATION, SLOT_CONFIRMED_BY_CUSTOMER, SLOT_AUTO_CONFIRMED, AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING, INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP, RATING_PENDING → CANCELLED_BY_UPSTREAM | The acceptance window passing; the install deadline (only while the connection-info step is not done); a newer task on the connection; a system deactivation, enforcement or exit | TAS | Any non-final state | The deadline also sends an install failure to Connection Lifecycle OS (as for INSTALLATION_REPORTED_FAILED). Only the acceptance window and the deadline send the booking service a task-cancelled message; its further-attempts flag is Connection Lifecycle OS's "retries left", which a timeout does not use up, so the booking service normally only logs it. A newer task, deactivation, enforcement or exit sends nothing. Quality OS leaves CANCELLED_BY_UPSTREAM out of its install measure | 3, 8 |
| ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING, INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP → INSTALLATION_EXPIRED | Task expiry | TAS | Nothing schedules it | — | none |

### Install task status · TAS

A second field on the install task: open or closed.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| OPEN | Not final | No | 3 to 7 |
| COMPLETED | Rated after the Handshake code | Yes | 7 |
| CANCELLED | Every other final state | Yes | 3, 8 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| OPEN → COMPLETED | Install task: RATING_PENDING → CONNECTION_ACTIVE | TAS | — | — | 7 |
| OPEN → CANCELLED | Install task: any move to DECLINED, INSTALLATION_REPORTED_FAILED, INSTALLATION_CANCELLED_ONSITE, CANCELLED_BY_CUSTOMER or CANCELLED_BY_UPSTREAM | TAS | — | — | 3, 8 |

**Stays in step by:** the same write as Install task. It never disagrees with it.

### Install deposit · TAS

A field on the install task: whether the customer's install-day payment is owed and paid.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NOT_APPLICABLE | Before the identity step | No | 3 to 6 |
| PENDING | Owed | No | 6 |
| PAID | Paid, or stamped paid for a zero-deposit booking, or carried over from an earlier task on the connection | No | 3, 6 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| NOT_APPLICABLE → PENDING | Aadhaar step | TAS | — | Install task: INSTALLATION_IN_PROGRESS_PRE_FEE → FEE_COLLECTION_PENDING | 6 |
| PENDING → PAID | The booking service's fee-paid message | TAS | Connection PENDING_INSTALL | Install task: FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE | 6 |
| NOT_APPLICABLE → PAID | Task creation for the plan-at-booking group and older date-before-payment bookings (stamped, with no deposit); or a payment from an earlier task on the same connection carried over | TAS | Not for the zero-deposit group with no live bookings, which the booking service marks paid at arrival instead | Lets the CSP app jump the payment screen | 3 |

**Stays in step by:** the booking service's fee-paid message. It can disagree with Booking payment status: a payment
before the CSP's first action is dropped and this field stays PENDING.

### Install badge · TAS

A field on the install task: the urgency TAS stores. It is not the whole of what the CSP sees: the CSP gateway
passes it to the card, but shows a NORMAL task as overdue (red) once its deadline, the end of the slot day, has
passed. That red is computed at each read and never stored ([01-actions.md](01-actions.md#csp-owner)).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NORMAL | No reminder fired | No | 3 to 7 |
| URGENT | A reminder timer fired while its state still held | No | 4 to 7 |
| OVERDUE | Nothing writes it for installs; the red card comes from the gateway, not from this value | No | none |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| NORMAL → URGENT | The slot-proposal, Technician-assignment, fee-after-arrival or Handshake timer | TAS | The install task is still in the state that armed it | — | 4, 5, 6, 7 |

**Stays in step by:** nothing resets it to NORMAL.

### Install task verification · TAS

A text field on each install task, holding TAS's copy of whether the install payout may be released. The record it copies,
and its rules, live in `recharge-to-isp-renewal` (its "Install verification" and "Proof review" lifecycles): the CSP
uploads a photo of its **ISP renewal** for this connection, and a reviewer checks that it matches the
connection's PPPoE ID or fixed network address and runs long enough. It is not proof of the Netbox install.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Waiting for the CSP's ISP-renewal photo and a person's review; a rejected photo keeps it PENDING | No | 7 |
| VERIFIED | A reviewer accepted the photo | Yes | 7 |
| RELEASED_UNVERIFIED | Release without review; the timeout is removed in code, so nothing reaches it | Yes | none |
| SKIPPED | The CSP is not on the verification list; no photo needed | Yes | 7 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING | Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING | TAS | TAS's verification switch on (configuration default on; prod UNKNOWN). When off, no field is written and TAS asks the Renewal Validator for the install seed at once | A verification request to the Recharge automation service | 7 |
| PENDING → SKIPPED | The Recharge automation service's status message | TAS | The CSP is not on the verification list (and the "verify all opted-out CSPs" switch is off, its code default) | The Recharge automation service seeds the Renewal Validator at once | 7 |
| PENDING → VERIFIED | The same message, after Wiom Hub: confirm proof (in `recharge-to-isp-renewal`) | TAS | A person accepted the photo; no timer ends the wait | The Renewal Validator's first ISP renewal window, then Compensation OS's install payout | 7 |
| PENDING → RELEASED_UNVERIFIED | Verification timeout | TAS | Nothing sends it: the timeout route is commented out and no timer is created | — | none |

**Stays in step by:** the Recharge automation service's status messages. It can lag that record; it never moves on
its own.

## Netbox

### Netbox custody · Asset Custody OS

The same lifecycle as in `netbox-recovery`; this workflow moves a Netbox to DEPLOYED.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING_CSP_RECEIPT | Dispatched, not yet received by the CSP; an install is refused | No | reached in other workflows |
| CUSTODIED | Received by the CSP, never installed | No | 6, 7 |
| DEPLOYED | Installed on a connection | No | 7 |
| IDLE | In the CSP's stock | No | 6, 7 |
| CUSTOMER_RECOVERY_PENDING | Still at a closing home; an install here cancels its pickup | No | 6, 7 |
| RETRIEVAL_PENDING | Going back to the warehouse; an install is refused | No | reached in other workflows |
| RECOVERY_HOLD | A lost Netbox found late; an install is refused | No | reached in other workflows |
| RETURNED | Back in the warehouse | Yes | reached in other workflows |
| DAMAGED | Classed damaged | Yes | reached in other workflows |
| LOST | Declared lost; an install reverses the loss charge | No | 6, 7 |
| WRITTEN_OFF | Written off | No | 6, 7 |
| WIOM_INVENTORY | Parked with Wiom between custody spells | No | reached in other workflows |
| REASSIGNED | Passing between CSPs | No | reached in other workflows |

```mermaid
stateDiagram-v2
  CUSTODIED --> DEPLOYED : install signal at Handshake code
  IDLE --> DEPLOYED : install signal at Handshake code
  CUSTOMER_RECOVERY_PENDING --> DEPLOYED : install signal at Handshake code
  LOST --> DEPLOYED : install signal at Handshake code
  WRITTEN_OFF --> DEPLOYED : install signal at Handshake code
  DEPLOYED --> DEPLOYED : install at a second connection
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| CUSTODIED, IDLE, CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED | TAS's *installation signal* at the Handshake code (Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING) | Asset Custody OS | A Netbox was bound at the connection-info step; the installing CSP holds it | Records the customer and connection; from LOST, a loss reversal request and the Outstanding Netbox Count rises; from CUSTOMER_RECOVERY_PENDING, the pickup was already cancelled at bind | 7 |
| DEPLOYED → DEPLOYED | The same signal for a Netbox already deployed elsewhere | Asset Custody OS | Allowed; the old connection is not ended (ISS-BOOKING-09) | Overwrites customer and connection | 7 |

The bind itself (connection-info step) moves no custody state: Asset Custody OS links the connection when the
Netbox is CUSTODIED, IDLE, LOST, WRITTEN_OFF or CUSTOMER_RECOVERY_PENDING and silently ignores any other state. From
CUSTOMER_RECOVERY_PENDING it signals a rescue that cancels the pickup task (`netbox-recovery`).

## Customer access record

### Customer access · Customer Access Entitlement OS

The same lifecycle as in `netbox-recovery`. This workflow creates it.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| CAEO_STATE_ENABLED | Access open | No | reached in other workflows |
| CAEO_STATE_BLOCKED | Access blocked; the install creates it here | No | 7 |
| CAEO_STATE_BLOCKED_BY_SUPPLY | Blocked because the CSP's ISP plan lapsed | No | reached in other workflows |
| CLOSED | The connection ended | Yes | reached in other workflows |

```mermaid
stateDiagram-v2
  [*] --> CAEO_STATE_BLOCKED : first connection activation
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → CAEO_STATE_BLOCKED | Connection Lifecycle OS's first *connection activated* (Connection: PENDING_INSTALL → ACTIVE) | Customer Access Entitlement OS | No record for the connection yet | A block-access trigger (no consumer in the snapshot). No entitlement end is set: the first plan's recharge confirmation, which the Customer Recharge Validator sent at the speed test, found no record and was dropped (ISS-BOOKING-54). Only a later recharge confirmation opens access | 7 |

### Connection copy · Customer Access Entitlement OS

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ACTIVE | As Connection: ACTIVE | No | 7 |
| PAUSED | As Connection: PAUSED | No | reached in other workflows |
| PENDING_DEACTIVATION | As Connection: PENDING_DEACTIVATION | No | reached in other workflows |
| DEACTIVATED | As Connection: DEACTIVATED | Yes | reached in other workflows |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ACTIVE | *Connection activated* | Customer Access Entitlement OS | — | Customer access: (new) → CAEO_STATE_BLOCKED | 7 |

**Stays in step by:** Connection Lifecycle OS's events only.

## Measures and clocks

**What "install complete" means, by system.** Each reads its own field; they can disagree (step 7 has the order):

| System | Its "complete" | Set when |
|---|---|---|
| Booking service | Customer booking state: INSTALLED and the Handshake-code flag; Booking install marker: VERIFY_HAPPY_CODE | Handshake code passes, or 24 hours after the Wi-Fi password (or after the first plan, for customer-picked slots) with no one acting |
| Booking service (status) | No value; NETBOX_CONFIGURED (plan active) and PARTNER_RATED (customer rated) come nearest | First plan; customer rating |
| Wiom Hub | Booking status: PARTNER_RATED or INSTALL_COMPLETED_BY_SYSTEM | Customer rating, which comes before the Handshake (and turns any status, even a cancelled one, PARTNER_RATED) |
| Connection Lifecycle OS | Connection: ACTIVE | Handshake code passes and the Netbox reads bound |
| Asset Custody OS | Netbox custody: DEPLOYED | Handshake code passes with a bound Netbox |
| Demand Allocation OS | Allocation: ACTIVE | Connection: PENDING_INSTALL → ACTIVE |
| Quality OS | Install outcome CONNECTION_ACTIVE, with the on-time flag | Handshake code passes (not the CSP's rating) |
| Customer Access Entitlement OS | Customer access: CAEO_STATE_BLOCKED, created with no entitlement end | Connection: PENDING_INSTALL → ACTIVE |
| TAS | Install task: CONNECTION_ACTIVE and Install task status: COMPLETED | The CSP or Technician rates the customer, after the Handshake code |
| CSP app | Shows "installation complete" at RATING_PENDING | Handshake code passes |
| Customer app | "Internet on" banner | Booking install marker reads VERIFY_HAPPY_CODE |
| Compensation OS | Install payout credited | After install verification and the Renewal Validator's first ISP renewal window |

**Total paid** (booking service): booking payment plus deposit plus first-plan amount, quoted in closure messages; it
can differ from what is refunded.

**Clocks** (all code default unless marked; prod values UNKNOWN unless marked):

| Clock | Owner | Runs from | Moves | Value |
|---|---|---|---|---|
| Acceptance window | Demand Allocation OS | Allocation: ASSIGNED | Install task: → CANCELLED_BY_UPSTREAM; Allocation: ASSIGNED → UNASSIGNED and reroute | 2 hours |
| Decline cooldown; same-connection limit; routing failures | Demand Allocation OS | A decline or timeout | Routing eligibility; closure after 5 failures | 4 hours; 1; 5 |
| Install deadline | TAS | End of the slot day, or task creation | Install task: → CANCELLED_BY_UPSTREAM and an install failure, unless the connection-info step is done | 72 hours |
| Install tries | Connection Lifecycle OS | Each install failure | Connection: PENDING_INSTALL → PENDING_DEACTIVATION when the count is already at the limit | 3 retries, so the fourth failure ends it |
| Request expiry | Connection Lifecycle OS | Connection: REQUESTED | Connection: REQUESTED → DEACTIVATED and a refund closure | 7 days |
| Paid-not-confirmed reminders and auto-close | booking service | First booking payment | Customer booking state: PAID_NOT_CONFIRMED → CANCELLED_REFUND_INITIATED | every 6 working hours; day 5 |
| Zero-action window | booking service | Booking confirmed | Customer booking state: → NO_CSP_ACTION_YET_DELAYED or NO_CSP_WORKING_NOW_DELAYED | 48 hours |
| Zero-interest timer | booking service | Booking status: G2_TRIGGERED | Booking status: G2_TRIGGERED → ZERO_PARTNER_INTEREST | 48 hours |
| 14-day cap, and the older 14-day refund entry | booking service | First booking payment | Cancel with full refund (the older entry re-arms 24 hours while an install is in progress) | 14 days |
| Breach timers | booking service | Slot proposal, accept, assignment | Booking status breach values; Customer booking state breach values | End of working hours on the slot day (21:00 India time) |
| Slot-day check-ins | booking service | Booking confirmed | Messages only | 09:00 and 15:00 India time |
| Handshake auto-verify | booking service | The customer's password save with the Netbox linked, or the first plan for a slot-first booking with a date; some bookings are never armed (Booking install marker rows above) | Customer booking state: → INSTALLED | 24 hours |
| IVR slot calls | booking service | Slot proposal | Slot confirmation call values | 4 tries (prod config) |
| Install badges | TAS | Slot proposal; Technician assignment; arrival with fee unpaid; speed test | Install badge: NORMAL → URGENT | 1 hour; 1 hour; 2 hours; 4 hours |
| CSP date changes | TAS | Confirmed date | Allowed once, to a day from tomorrow to 3 days after the current date | 1 |
