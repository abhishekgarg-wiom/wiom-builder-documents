# Scout: booking-to-install

Read-only scouting by an Explore agent, 2026-10-08, against the run's snapshot. **Leads for the author, not facts:**
the author re-derives everything from code. Paths under `~/Claude/.workflow-context-runs/2026-10-08/src/`:
BS = `booking-service-java/src/main/java/com/wiom/`; TAS = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/`;
CL = `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/`;
DAS = `csp-os-yaml/services/csp-demand-allocation-service/src/main/java/io/wiom/csp/demand_allocation/`.

The booking key is the customer's **mobile number** (`MBooking.getById(mobile)`); the CSP platform calls it
`booking_id` = `accountId`. The booking's **group** (E, F, G, H, I, I1, I3, J1–J5, J4N, J4R, J5N, J5R;
`BookingGroupName.java:9`) changes the journey and the money model — a design-level fact.

## 1. Likely workflow steps
1. **Booking fee lands → booking verified:** payment → SQS `BOOKING_CAPTURE_PAYMENT` → booking `status` VERIFIED,
   `payment_status` BOOKING_AMOUNT_VERIFIED; arms the 14-day refund entry and lifecycle PAID_NOT_CONFIRMED
   (BS `service/impl/QueueConsumerService.java:303-340, 357-414`). Payment (.NET `payment.i2e1.in`), booking service,
   polygon (booking fee config).
2. **Details, address, location → allocation trigger:** address save sets G2_TRIGGERED, then CONNECTION_REQUEST to
   Connection Lifecycle OS (BS `AddressService.java:128-149, 179-208, 1200-1290`). The serviceability re-check at
   allocation is skipped and the location marked serviceable (`ServiceabilityService.java:123-124`). Genie
   (`/get-promise` rank order), polygon.
3. **Allocation to a CSP and reallocation:** connection REQUESTED; Demand Allocation OS assigns; TAS creates a
   candidate AWAITING_CSP_ACCEPTANCE; decline or timeout → reroute (DECLINE_REROUTE / TIMEOUT_REROUTE); budgets
   exhausted → closure (CL `BookingClosureReason.java:29-35`).
4. **Slot:** CSP accepts and proposes (AWAITING_SLOT_PROPOSAL → SLOT_SELECTED → AWAITING_CUSTOMER_SLOT_CONFIRMATION),
   customer confirms in app, by IVR, or auto-confirm; or slot-first groups (I, I1, I3, J*) where the customer picks.
   For I and I1 the slot reaches the CSP only after the customer security deposit is paid (`SdPaymentService.java:116-145`).
5. **Technician assigned and arrives** (TAS `InstallationStateMachine.java:302-313`); TAS bridges slot assign and
   arrival to the booking service.
6. **On-site wizard:** selfie → Aadhaar → customer security deposit (FEE_COLLECTION_PENDING, paid in the customer app)
   → connection info (bind) → device photo → speed test → recharge-education screen → happy code → rating (TAS state
   machine :325-359; Technician-App `InstallationScreen.kt:5-47`).
7. **Ends:** completed (TAS CONNECTION_ACTIVE, connection ACTIVE, booking NETBOX_CONFIGURED / PARTNER_RATED,
   lifecycle INSTALLED); failed (a TAS terminal); or cancelled with refund (booking BOOKING_CANCELLED /
   UNSERVICEABLE_V2, payment status −1 / −2).

## 2. Stored status fields (candidates for lifecycles)
- **Booking `status`** (int; `BookingEntity.java:48-49`; names `ApplicationConstants.java:50-83`): INSTALL_COMPLETED_BY_SYSTEM
  −100, BOOKING_CANCELLED −10, BOOKING_AUTO_CANCELLED −9, UNSERVICEABLE_V2 −6, UNSERVICEABLE −5,
  REJECTED_BY_INSTALLATION_AGENT −4, NUMBER_CHANGED −3, HIDDEN −2, LCO_REJECTED −1, NO_STATUS 0, UNVERIFIED 1,
  VERIFIED 2, ADDRESS_PENDING 10, G2_TRIGGERED 15, ZERO_PARTNER_INTEREST 16, NO_ACTIVE_INTEREST 17,
  ALL_DECLINE_CYCLE_1 18, ALL_DECLINE_CYCLE_2 19, CX_CONFIRMED_BUT_SLOT_BREACHED 22, SLOT_PROPOSED_DATE_BREACHED 23,
  SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED 25, CUSTOMER_SLOT_AUTO_CONFIRMED 26, CUSTOMER_SLOT_CONFIRMED 27,
  SLOT_CONFIRMED_RECHARGE_PENDING 28, ROHIT_ASSIGNED_BUT_SLOT_BREACHED 29, INSTALLATION_ROHIT_ASSIGNED 30,
  INSTALLATION_ROHIT_ARRIVED 40, DEVICE_ALLOTED 41, NETBOX_CONFIGURED 50 (`CreatePlanService.java:216`), PARTNER_RATED 60
  (`RatingService.java:71`). Integers with named constants: use the names (WRITING-RULES "States").
- **Booking `payment_status`** (int; `LeadPaymentStatus.java:7-14`): COMPLETED_REFUND −2, INITIATED_REFUND −1,
  BOOKING_AMOUNT_PENDING 0, BOOKING_AMOUNT_REQUESTED 2, BOOKING_AMOUNT_VERIFIED 6, INSTALLATION_PAYMENT_REQUESTED 7,
  INSTALLATION_PAYMENT_RECEIVED 8 (used for the customer security deposit), INSTALLATION_PAYMENT_VERIFIED 9.
- **Booking `booking_state`** (text; `BookingRefundTriggerStates.java:12-139`), **`lead_squared_state`** (BookingStage,
  pushed to LeadSquared), **`group_name`**, **`cancel_reason`** — judge each: state or attribute?
- **`booking_lifecycle.lifecycle_state`** (`BookingLifecycleEntity.java:27`; `BookingLifecycleState.java:15-57`):
  PAID_NOT_CONFIRMED, AWAITING_CSP_ACTION, SLOT_OFFERED_AWAITING_CONFIRMATION, SLOT_CONFIRMED_AWAITING_TECHNICIAN,
  TECHNICIAN_ASSIGNED, TECHNICIAN_ARRIVED, WORK_UNDER_WAY, NO_CSP_ACTION_YET_DELAYED, NO_CSP_WORKING_NOW_DELAYED,
  BREACHED_SLOT_OFFERED_NOT_CONFIRMED, BREACHED_SLOT_CONFIRMED_NO_TECHNICIAN, BREACHED_TECHNICIAN_ASSIGNED_NOT_ARRIVED,
  CANCELLED_REFUND_INITIATED, CANCELLED_REFUNDED, INSTALLED. Five never written: SLOT_OFFERED…, TECHNICIAN_ASSIGNED,
  TECHNICIAN_ARRIVED, WORK_UNDER_WAY, CANCELLED_REFUNDED.
- **`ivr_call_schedule.status`**: Active, Completed, Cancelled, Rescheduled, Callback, AutoConfirmed.
- **TAS `execution_candidate.current_state`** (`ExecutionCandidateEntity.java:68`; `CandidateState.java:28-84`):
  ASSIGNED (transient), ACCEPTED (deprecated), AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL,
  AWAITING_CUSTOMER_SCHEDULE, SLOT_SELECTED, AWAITING_CUSTOMER_SLOT_CONFIRMATION, SLOT_CONFIRMED_BY_CUSTOMER,
  SLOT_AUTO_CONFIRMED, AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE,
  INSTALLATION_IN_PROGRESS_PRE_FEE, FEE_COLLECTION_PENDING, INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP,
  RATING_PENDING; terminal CONNECTION_ACTIVE, INSTALLATION_CANCELLED_ONSITE, INSTALLATION_REPORTED_FAILED,
  CANCELLED_BY_CUSTOMER, CANCELLED_BY_UPSTREAM, INSTALLATION_EXPIRED, DECLINED. Also `task_status` OPEN, COMPLETED,
  CANCELLED; `security_fee_status` NOT_APPLICABLE, PENDING, PAID; `slot_confirmation_source`; `threshold_state` NORMAL,
  URGENT, OVERDUE; `verification_status` (text, only PENDING written locally).
- **Connection `current_state`** (CL `ConnectionEntity.java:43`; `ConnectionStateMachine.java:22-62`): REQUESTED,
  PENDING_INSTALL, ACTIVE, PAUSED, PENDING_DEACTIVATION, DEACTIVATED (shared with netbox-recovery and recharge).
- **Allocation `allocation_state`** (DAS `ConnectionAllocationEntity.java:42-56`; `AllocationStateMachine.java:15-23`):
  UNASSIGNED, ASSIGNED, DECLINED, ACCEPTED, ACTIVE, REALLOCATION_PENDING, REASSIGNED, RELEASED.
- **Netbox custody** → DEPLOYED on the installation signal (ACS `InboundEventProcessingServiceImpl.java:403`).
- **payments-service** TransactionStatus and RefundStatus — not proven that booking refunds use it (booking service
  sends REFUND_TRANSACTION to the payment FIFO queue, `CancelBookingService.java:367-375`).
- **polygon** `booking_fee_experiment.status`; deposit config (amounts).
- **customer-profile-service `SecurityDepositOrder.status`** — the refund side, netbox-recovery's.
- **Display or derived, not states:** `BookingWorkflowState` (computed for chat); Wiom Hub's stale `LEAD_STATUS` map;
  TAS terminal-state event payloads.

## 3. Interfaces by actor
- **Customer** (CustomerApp-KOTLIN): payment success / booking confirmed, confirm location, unserviceable, install date
  selection, schedule booking, first recharge screens (`feature/booking/…/ui/`); chat-driven journey (save address,
  landmark, cancel reason, call request); install: slot selection, customer security deposit payment screens, Wi-Fi
  credentials, congratulations (`feature/installation/…/ui/`); happy code shown from `FetchBookingResponse.otp`; IVR call
  for slot confirmation.
- **CSP owner / Admin** (wiom-csp-app): home feed and full-page push; drilldowns accept, propose date, date changed,
  executor assigned, decline confirmed; actions accept, propose-slot, assign-technician, mark-arrived, reschedule,
  report-installation-failed (also decline), cancel-onsite, call (`HomeApiService.kt:206-279, 1681-1690`); bell inbox.
- **Technician** (Technician-App and the CSP app wizard): wizard routes s3–s33 incl. payment checklist (polls the
  deposit), recharge info s30, happy code s32, rate customer s33 (`InstallationNavGraph.kt:122-660`).
- **Wiom Ops** (wiom-hub): booking search with detail (shows OTP and Wi-Fi password), installation journey and timeline,
  booking fee config, booking refund config (edits refund days), CX refund requests, mark unserviceable, partner-slot
  decline requests and slot config, G1/G2 config.
- **Others:** LeadSquared, CleverTap, message orchestrator, masked calling (TAS `ivr_calling/api/CallController.java`).

## 4. Cross-service flows (leads)
Payment → booking service (paymentKey BOOKING_PAYMENT, INSTALLATION_PAYMENT, SECURITY_DEPOSIT_PAYMENT,
BOOKING_WITH_SD_PAYMENT). Booking service → Connection Lifecycle OS (`/events/connection-request`,
`/events/user-cancellation`). Connection Lifecycle → Demand Allocation → TAS (allocation assigned creates the candidate;
decline and timeout reroute). TAS → booking service on `booking-installation.events` (slot proposal, slot assign,
arrived, Aadhaar verified, wiring done, create account at speed test, slot auto-redated, task cancelled); Connection
Lifecycle sends closure exhausted. Booking service → TAS: customer slot confirmed; deposit paid → FEE_PAID. Happy code:
TAS calls booking service `VerifyHappyCode`; on success TAS publishes the installation signal (custody DEPLOYED),
installation confirmed (connection ACTIVE), terminal CONNECTION_ACTIVE (quality), then the Renewal Validator
installation seed. Account and first plan: create account → add home router → create plan → customer-java
`POST /ActivateInternet` (`CreateAccountService.java:88-191`; `CreatePlanService.java:190-216`).
`customer.installation.success` carries only timeline events; it does not create the account or plan.

## 5. Hand-offs
- **recharge-to-isp-renewal (the first plan):** `ActivateInternet{firstRecharge=true, payableAmount=0}` with the
  group's plan: group E a 2-day plan priced at the booking fee; I, I1, I3 a 14-day free plan; other groups the plan
  paid inside the booking payment. The Renewal Validator creates gate `INSTALL:<suffix>`. Recharge-nudge arming is
  disabled.
- **netbox-recovery:** bind (custody current connection); DEPLOYED at happy code; deposit amount from polygon,
  recorded on the booking; refunds in customer-profile `SecurityDepositOrder`.
- **service:** connection ACTIVE; timeline events.
- **earnings:** install payout `BASE_PAYOUT_CREDIT` with `recharge_event_ref LIKE '%INSTALL%'`; install incentive
  evaluated at rating.

## 6. Terminology conflicts
"Lead" (LEAD_ALLOCATED description, Hub "lead-detail"); "Rohit"; "Partner"; "installer"; "booking deposit"; "security
fee" or bare "SD" for the customer security deposit (collides with the CSP's Security Deposit); deposit tracked under
INSTALLATION_PAYMENT_*; "lottery" (deprecated); "rating" unqualified (Technician rates the customer); "G2" vs the
canonical two G1 checks; "booking confirmed" fires at allocation (vs canonical Confirm); "happy code" and "OTP"
undefined ("OTP check" banned in favour of Handshake); "NetBox", "router"; `ActivationSource.RENEWAL`.

## 7. Possible defects and unknowns (leads for the register; verify each)
1. Happy code brute-forceable: 4 digits, never regenerated; resend resets attempts; a Technician could complete an
   install without the customer.
2. No CSP-ownership check on steps, OTP and rating (`OtpServiceImpl.java:321`, `RatingServiceImpl.java:178`,
   `StepSubmissionServiceImpl.java:589`); Technician guard passes when ids are blank; gateway passes through.
3. Two terminal events for one install (CONNECTION_ACTIVE at OTP while the candidate is RATING_PENDING and can still be
   cancelled).
4. The 14-day cap closure can refund an install under way (WORK_UNDER_WAY never written; status 30–41 cancellable with
   full refund of booking fee, deposit and first recharge).
5. Refund recorded as completed before money moves (`CancelBookingService.java:241`), later regressed.
6. Redelivered booking-payment event can roll a booking back (no progress guard, `QueueConsumerService.java:386-388`).
7. J-group deposit payments dropped with no refund (`SdPaymentService.java:86-96`).
8. Lifecycle cancellations recorded as unserviceable.
9. CONNECTION_REQUEST can be lost (fire-and-forget after G2_TRIGGERED; Redis lock blocks retries).
10. Cancel writes not atomic (delete then insert).
11. Wrong breach handler for technician-assigned breach.
- **Unsettled:** which system defines "install complete" (booking service happy code + 24h auto-verify without TAS;
  TAS CONNECTION_ACTIVE at rating; connection ACTIVE at OTP); timer values (environment variables); a kill-switch on
  the task-cancelled bridge; CANCEL_ONSITE and INSTALLATION_EXPIRED may never reach the booking service; the Technician's
  customer rating decides incentive eligibility; J candidates stamped PAID with zero deposit; legacy partner-slot and
  `installation` roles; trust in `extraData.groupName` from the payment.
