# Address to Install · Sources

**As of:** 2026-10-09. Every path is relative to the run snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`
(csp-os-yaml@15ca74fcf; booking-service-java@0d7b57e63; CustomerApp-KOTLIN@57883948b; wiom-csp-app@7c2a78e3f
(development); Technician-App@da3d45530; wiom-hub@3b7a4ec84; customer-java@609ac097e; ivr-service@22187a196;
message-orchestrator-service@630c1cad1; csp-attention-framework-service@f6a317ffa).

Pointer notes written by two helpers in this pass, with `path:line` for each fact, are in `notes/on-site-install.md`
and `notes/allocation-to-failure.md`. Lines marked **(read)** were opened by the author in this pass; lines marked
**(note)** come from a helper's pointer and were spot-checked where a claim rests on them; lines marked **(carried)**
come from the 2026-10-08 `booking-to-install` sources and were not re-opened.

Abbreviations: `BS/` = `booking-service-java/src/main/java/com/wiom/`; `BSR/` = `booking-service-java/src/main/resources/`;
`TI/` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/`; `TR/` its resources; `CL/` =
`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/`; `CLR/` its
resources; `DA/` = `csp-os-yaml/services/csp-demand-allocation-service/src/main/java/io/wiom/csp/demand_allocation/`;
`AC/` = `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/`; `CO/` =
`csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/`; `GW/` =
`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/`; `CAPP/` = `CustomerApp-KOTLIN/`;
`CSPAPP/` = `wiom-csp-app/`; `TAPP/` = `Technician-App/`; `HUB/` = `wiom-hub/src/`.

## 02-lifecycles.md

### Booking status
- Field and values: `BS/domain/constants/ApplicationConstants.java:49-84` **(read)**; full-row save
  `BS/repository/postgres/BookingRepository.java:40-158` (carried).
- G2_TRIGGERED → ZERO_PARTNER_INTEREST: `BS/service/impl/PartnerDelayedService.java:47-91` **(note)**.
- → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED: `BS/service/impl/SlotService.java:798-874` (ignored for a customer-proposed
  booking `:862-874`) **(note)**; chat, IVR and breach timer `:940-1014` **(note)**.
- → CUSTOMER_SLOT_CONFIRMED on accept, no status guard: `BS/service/impl/SlotConfirmationHandler.java:60-274`
  **(note)**; IVR `BS/service/impl/IvrQueueMessageHandler.java:117-157` (eligible only below status 30, `MBooking.java:746-748`)
  **(note)**; Hub callback `BS/controller/SlotController.java:172-201` (carried).
- SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED on a deposit payment: `BS/service/impl/SdPaymentService.java:120-145`
  **(read)**; group G on the booking payment `BS/service/impl/QueueConsumerService.java:482-555` (carried).
- Breach timers: `PartnerDelayedService.java:102-258` **(note)**; routing `BS/service/impl/EventExecutionService.java:81-100`
  **(note)**; armed `QueueConsumerService.java:1078-1132` **(read)**, `SlotService.java:883-929` **(note)**.
- → INSTALLATION_ROHIT_ASSIGNED: `SlotService.java:75-98, 150-160, 225-242` **(read)**; guard
  `BS/domain/entity/dynamodb/MBooking.java:751-754` **(read)**; consumer `QueueConsumerService.java:1078-1132` **(read)**.
- → INSTALLATION_ROHIT_ARRIVED: `BS/service/impl/BookingService.java:2134-2152` **(read)**; zero-deposit payment mark
  `:2274-2286` **(read)**.
- → DEVICE_ALLOTED: `BS/service/impl/AddHomeRouterService.java:74, 221-229, 434-440` **(read)**.
- → NETBOX_CONFIGURED: `BS/service/impl/CreatePlanService.java:190-216, 242-308` (carried, **note** for the message).
- → PARTNER_RATED: `BS/service/impl/RatingService.java:41-118` **(note)**.
- Cancels: shared cancel `BookingService.java:1604-1846` **(read)**; closure handler
  `BS/service/impl/BookingLifecycleService.java:480-545` **(read)**; deactivation handler
  `BS/service/impl/ConnectionDeactivatedService.java:38-125` **(read)**; customer cancel `CancelBookingService.java:57-231` **(note)**.
- Never written: −100, −9, −5, −4, −3, −2, −1, 1, 18, 19, 26 (carried search); auto-confirm no-op
  `BS/service/impl/SlotAutoConfirmService.java:30-34` **(note)**.

### Booking payment status
- Field and values: `BS/domain/enums/LeadPaymentStatus.java:6-14` **(read)**.
- → INSTALLATION_PAYMENT_RECEIVED: deposit `SdPaymentService.java:74-170` **(read)** (J groups refused
  `:84-96`); installation payment `QueueConsumerService.java:628-700` **(read)**; key override `:262-302` **(read)**;
  arrival `BookingService.java:2274-2286` **(read)**.
- → INSTALLATION_PAYMENT_VERIFIED: `AddHomeRouterService.java:221-229` **(read)**.
- Refund results: `QueueConsumerService.java:850-915` (matched to booking, re-booking or deposit transaction) **(read)**;
  dropped "refund started" key for deposit and installation legs `BookingService.java:1734-1771` and
  `BS/domain/enums/BookingQueueKey.java:12-13` **(read)**.

### Customer booking state
- Field and values: `BS/domain/enums/BookingLifecycleState.java:12-57` **(read)**.
- Writers: `BookingLifecycleService.java:106-144` (request), `268-335` (zero-action), `342-424` (install failure; the
  non-closure branch has no caller, see the handler table below), `480-545` (closure), `567-610` (installed),
  `618-` (breach) **(read and note)**.

### Install marker
- Values: `BS/domain/enums/BookingIntegrationPoints.java`, `InstallationIntegrationPoints.java`,
  `InstallationCompletionIntegrationPoints.java` **(read)**; free-text writes `BookingService.java:708, 2145`
  **(read)**, `CreateSignalService.java:199`, `AddHomeRouterService.java:229` **(read)**.
- Customer app reading: `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:1273-1333` **(note)**.

### Booking refund timer
- Values `BS/domain/enums/BookingRefundTriggerStates.java:10-139`; retired handler `BS/service/impl/RefundService.java:296-312` (carried);
  ROHIT_ASSIGNED write `QueueConsumerService.java:1087` **(read)**.

### Slot confirmation call, Slot callback request
- `BS/domain/enums/IvrCallScheduleStatus.java`; `BS/service/impl/IvrCallSchedulerService.java:258-317` (AutoConfirmed
  after max tries) **(note)**; cancels `SdPaymentService.java:166-170` **(read)**, `QueueConsumerService.java:686-692`
  **(read)**; callback `IvrQueueMessageHandler.java:160-204` **(note)**; tries `BSR/handshake-config.yml:20` (code default 6; the Java field default 4 is overridden) **(read)**.
- Callback screen removed in code: `HUB/routes/ExternalModuleRoutes.tsx:58, 301-304`; `HUB/constants/Menus.tsx:887-898` (staging inventory row).

### Connection
- Values `CL/domain/model/ConnectionState.java`; machine `CL/domain/service/ConnectionStateMachine.java:18-63` **(read)**.
- (new) → REQUESTED: `CL/application/impl/InboundEventProcessingServiceImpl.java:62-227` **(note)**; public route
  `CLR/public-endpoints.yml:41-46` **(read)**; `CL/api/InboundEventController.java:28-31` **(read)**.
- REQUESTED → PENDING_INSTALL: `:243-290` **(note)**.
- PENDING_INSTALL → ACTIVE and the unbound branch: `:308-403`; `CL/infrastructure/adapter/HttpAcsBindingAdapter.java:40-66` (carried).
- Failure retry and exhaustion: `:441-524, 1384-1422` **(note)**.
- User cancellation: `:991-1125` **(read 995-1100)**.
- CSP-wide deactivation: `:817-885` **(note)**.
- Request expiry: `:938-985` **(note)**; timer mapping `CL/infrastructure/scheduling/ConnectionTimeoutScheduler.java:53-138` **(note)**.
- Closures: `CL/infrastructure/messaging/rabbit/BookingClosureSignalEmitter.java:20-101` **(read)**; routing-failure
  closure `:1614-1671` **(note)**; switch `CLR/application.yml:181` **(read)**.
- Defaults: `CL/infrastructure/config/ConnectionLifecycleParameters.java:23-27` **(note)**.

### Allocation
- Values `DA/domain/model/AllocationState.java:3-12` **(read)**; machine `DA/domain/service/AllocationStateMachine.java:15-23` **(note)**.
- Intake and routing: `DA/application/impl/InboundEventProcessingServiceImpl.java:43-123` **(note)**; routing order
  `DA/application/impl/RoutingEngineServiceImpl.java:62-262, 343-395, 536-592, 660-680` **(note)** (the ranked list is a
  filter, `:88-104`).
- Accept anchors: `DA/application/impl/AllocationServiceImpl.java:69-181` **(note)**; manual accept `:47-55` **(read)**.
- Decline: `AllocationServiceImpl.java:268-312` **(read 265-295)**; exits `DA/domain/model/CspExitType.java:11-53` **(note)**.
- Timeout: `DA/application/impl/SchedulingServiceImpl.java:70-120`; `AllocationServiceImpl.java:203-246` **(note)**.
- Retry intake: `DA/application/impl/InboundEventProcessingServiceImpl.java:474-614` **(note)**.
- Deactivated releases: `:431-468` **(note)**.
- Defaults: `DA/infrastructure/config/DemandAllocationParameters.java:34-204` **(note)**.

### Install task and its secondary fields
- Values `TI/domain/model/CandidateState.java:23-124` **(read)**; machine `TI/domain/service/InstallationStateMachine.java`
  whole file **(read)**: valid triggers `:117-214`, next states `:216-377`.
- Creation: `TI/application/impl/CandidateWorkflowServiceImpl.java:177-643` **(read)** (rollout fork `:284-293`,
  supersede `:323-335`, fee carry-over `:345-399`, stamped deposit `:383-388`, legacy in-transaction walk `:633-641`);
  no-deposit set `TI/domain/model/CustomerScheduledGroups.java:31-53` **(read)**; rollout modes
  `TI/domain/model/CspAcceptanceRolloutMode.java` **(read)**, policy `TI/domain/service/CspAcceptanceRolloutPolicy.java:41-61` **(note)**.
- Upstream cancels: `TI/application/impl/InboundEventProcessingServiceImpl.java:149-262, 268-405, 414-501` **(read)**.
- Slot-confirmed message: `TI/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:62-77, 178-309`
  **(read 262-312)**; retry `TI/application/impl/ParkedBookingSlotConfirmationRetryJob.java:71`, `TR/application.yml:341-342` **(read)**.
- Commands: accept `CandidateWorkflowServiceImpl.java:708-866`; reschedule `:876-1041`; propose `:1059-1154`; assign
  `:1583-1640`; arrive `:1648-1730`; report failed `:1745-1872`; decline `:1918-2048`; on-site cancel `:2056-2121`;
  system timeout `:2351-2571`; customer cancel `:2579-2660` **(note)**.
- Steps: `TI/application/impl/StepSubmissionServiceImpl.java:92-629` **(note)**.
- Task completion handshake: `TI/application/impl/OtpServiceImpl.java:69-316` **(note)**; guard `TI/domain/service/InstallationGuards.java:151-158` **(note)**;
  booking client `TI/infrastructure/client/BookingServiceClient.java:41-73` **(note)**.
- Rating: `TI/application/impl/RatingServiceImpl.java:56-173` **(note)**.
- Fee paid: `TI/infrastructure/messaging/rabbit/consumer/SuccessfulPaymentEventListener.java:48-170` **(note)**;
  `InboundEventProcessingServiceImpl.java:841-1014` **(note)**.
- Install task status `TI/domain/model/TaskStatus.java` **(read)**; Install deposit `TI/domain/model/SecurityFeeStatus.java` **(read)**;
  Install badge `TI/domain/model/ThresholdState.java` **(read)**; Install task verification text values and update
  `InboundEventProcessingServiceImpl.java:100-101, 1051-1102` **(read)**, written `OtpServiceImpl.java:219-263` **(note)**.
- Timers: `TI/api/InternalTaskController.java:65-134`; expiry no-op `CandidateWorkflowServiceImpl.java:2662-2679`; badges
  `:2688-2745`; Clock A `:2805-2961` **(note)**; values `TR/application.yml:318-441` **(note)**.
- Messages to the booking service: `TI/infrastructure/messaging/BookingInstallationEventBridge.java:69-458` **(note;
  read 250-305)**.

### Netbox custody
- Values and edges: `AC/domain/service/NetboxCustodyStateMachine.java:45-77` **(read by grep)**; bind `AC/application/impl/InboundEventProcessingServiceImpl.java:465-524`
  **(read)**; installation signal `:372-459` **(read)**; repository `AC/infrastructure/persistence/NetboxCustodyRepository.java:254-261` **(read)**;
  ownership guard `AC/domain/service/NetboxCustodyGuards.java:134-138` **(read)**.

### Customer access and connection copy
- `csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:53-110, 455-466` (carried; sibling folders agree).

### Measures and clocks
- Installation ISP Renewal Payout: `CO/application/impl/CompensationEventProcessingServiceImpl.java:77-190` **(read 60-130, 170-182)**; base rate
  `CO/infrastructure/config/CompensationParameters.java:36` **(note)**; Renewal Validator seed
  `csp-os-yaml/services/csp-rv-service/src/main/java/io/wiom/csp/recharge_validator/application/impl/RechargeValidationServiceImpl.java:177-250` **(note)**;
  review payout figures `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/verification/application/VerificationPayoutService.java:31-60` **(note)**.
- Quality outcome and attribution: `TI/application/impl/TasInstallTerminalV2Deriver.java:94-135` **(note)**;
  `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/application/impl/InboundEventProcessingServiceImpl.java:325-336, 539-645` **(note)**;
  `.../domain/service/InstallAttributionService.java:33-60` **(note)**; reason seed `V41__ref_install_attributable_reasons.sql:20-33` **(note)**.
- Working hours end, auto-verify: `BS/util/HandShakeUtil.java:110-115`; `BSR/booking-configuration.yml:50-66` (carried);
  `BookingService.java:854-881` **(read)**.
- Total paid and the closure's cancel message (sweep 2026-10-14, **read**): total paid
  `BookingLifecycleService.java:1010-1025`, sent only in the day-5 auto-cancel message (`:201-206`); the closure and the
  14-day cap only log it (`:527-531`, `:753-757`). The cancel message on a full refund carries the refund amount,
  booking payment plus installation payment plus the deposit when a deposit transaction exists
  (`BookingService.java:1648-1656, 1773-1778`).

## Handler × state tables (for "always", "never", "only" claims)

**TAS's slot-confirmed listener** (`BookingSlotConfirmedListener.java:178-309`; processor `InboundEventProcessingServiceImpl.java:649-820`):

| Install task state when the message lands | What happens |
|---|---|
| no connection REQUESTED or PENDING_INSTALL, or no open task | parked; retried every 5 minutes up to 288 times |
| ASSIGNED, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE | applied: → SLOT_CONFIRMED_BY_CUSTOMER → AWAITING_TECHNICIAN_ASSIGNMENT |
| AWAITING_CUSTOMER_SLOT_CONFIRMATION with a proposal on file | applied as the customer's confirmation |
| AWAITING_CSP_ACCEPTANCE | logged no-op (the creation read is the only date it keeps) |
| AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED and every later open state | logged "idempotent no-op"; TAS keeps its date |

**Booking service's slot accept** (`SlotConfirmationHandler.java:60-274`): no Booking status check in any state; for
the deferred groups it writes SLOT_CONFIRMED_RECHARGE_PENDING, otherwise CUSTOMER_SLOT_CONFIRMED, over any value,
including INSTALLATION_ROHIT_ASSIGNED, INSTALLATION_ROHIT_ARRIVED and negative cancelled values.

**Booking service's Technician-assigned handler** (`SlotService.java:75-98`; `MBooking.java:751-754`):

| Install marker | Booking status | What happens |
|---|---|---|
| empty (new, or cleared by a cancel) | any | applied: → INSTALLATION_ROHIT_ASSIGNED, customer told, breach timer armed |
| set | below 30 (including 22, 27 and 29) | applied as above |
| set | 30 or above | refused; the consumer swallows the error; nothing else runs |

**Booking service's task-cancelled handler** (`QueueConsumerService.java:1332-1353`; `BookingLifecycleService.java:354-366`):
further attempts true → log only, in every state; false or missing → the closure handler in every state. The
install-failure branch below the closure (`BookingLifecycleService.java:368-424`) has no caller.

**Booking service's closure handler** (`BookingLifecycleService.java:480-545`): skips when Customer booking state is
final, Booking status is negative, or Booking status is NETBOX_CONFIGURED or later; otherwise cancels with a full refund.

**Booking service's deactivation handler** (`ConnectionDeactivatedService.java:64-125`): skips only when Booking
payment status is negative or the install marker reads VERIFY_HAPPY_CODE; reads neither Booking status nor Customer
booking state nor the happy code flag (re-checked 2026-10-10). Its only sender is Connection Lifecycle OS's request
expiry (`CL InboundEventProcessingServiceImpl.java:938-982`, `BookingClosureSignalEmitter.java:63-78`,
`BookingDeactivationPublisher.java:85-110`: every other closure uses a different key).

| Install marker when the message arrives | What happens |
|---|---|
| VERIFY_HAPPY_CODE | skipped |
| BOOKING_CREATE_SIGNAL after a task completion handshake (a later password save or Netbox-side signal) | full-refund cancel of a served customer (ISS-INSTALL-56) |
| any other value, or cleared | full-refund cancel, unless payment status is negative |

**Install marker writers of BOOKING_CREATE_SIGNAL** (re-checked 2026-10-10): `BookingService.java:2429-2454, 2519-2535`
(Netbox-side signal, queue key at `QueueConsumerService.java:141-143`; no sender in any snapshot repo:
`grep -rn BOOKING_CREATE_SIGNAL` finds only the enum, the switch, the customer app's banner comments and a .NET
constant); `CreateSignalService.java:76-100, 193-205` (customer's password save). Neither reads the current value.

**Happy code auto-verify handler** (`EventExecutionService.java:57-60` → `BookingService.java:856-880`):

| Booking at fire time | What happens |
|---|---|
| Happy code flag set | nothing |
| no code | nothing |
| any Booking status, cancelled included, with a code and the flag unset | full completion (`BookingService.java:683-760`) |

No cancel disarms it: the timer lives in the booking-events table (`EventSchedulerService.java:95-130`), and the only
"cancel all events" call clears the scheduled-events table (`EventSchedulerService.java:134-160`;
`ConnectionDeactivatedService.java:76-80`). Cancels keep the code (`BookingService.java:1823-1846`;
`CancelBookingService.java:246-257`).

**Connection Lifecycle OS's cancellation** (`InboundEventProcessingServiceImpl.java:995-1125`):

| Connection state | What happens |
|---|---|
| REQUESTED | → DEACTIVATED; connection-deactivated event (TAS cancels open tasks by source; Demand Allocation OS releases) |
| PENDING_INSTALL | → PENDING_DEACTIVATION; deactivation-started event (TAS cancels open tasks by source) |
| ACTIVE, PAUSED, PENDING_DEACTIVATION, DEACTIVATED | refused (only REQUESTED and PENDING_INSTALL are accepted) |

**TAS's fee-paid handler** (`SuccessfulPaymentEventListener.java:150-170`; `InboundEventProcessingServiceImpl.java:841-918`):

| Connection, Install task | What happens |
|---|---|
| connection not PENDING_INSTALL | acknowledged and dropped |
| FEE_COLLECTION_PENDING | → INSTALLATION_IN_PROGRESS_POST_FEE |
| ARRIVED_AT_SITE, INSTALLATION_IN_PROGRESS_PRE_FEE, any pre-arrival open state | stored as paid with the pre-paid flag; no move |
| deposit already PAID, or INSTALLATION_IN_PROGRESS_POST_FEE and later | no-op |

**TAS's decline and failure report** (`CandidateWorkflowServiceImpl.java:1745-2048`; `CandidateState.java:96-103`):
before acceptance (states AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE,
AWAITING_TECHNICIAN_ASSIGNMENT with acceptance not latched) → decline; after acceptance → failure report in every open
state but INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP and RATING_PENDING, which refuse.

**Booking service's happy code check** (`BookingService.java:685-814`): flag already set → verified, before any
comparison; no code yet → not verified; match → verified and completion; no try counter in any branch. The installed
stage is published after both match and mismatch.

## 01-actions.md

### Customer
- Banner: `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:1273-1333`;
  `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt:766-800` **(note)**.
- Chat replies: `BS/service/workflow/BookingWorkflowRoutingService.java:104-143` (no-reply workflow `:106-110`) (staging row).
- Confirm a proposed date: `ChatViewModel.kt:2211-2242` (carried); date window `SlotService.java:669-743`,
  `BS/util/SlotUtil.java:31-73`, `BSR/booking-configuration.yml:50-54` **(note)**.
- Naming and password: `ChatViewModel.kt:1268-1271, 1833-1888`; `CAPP/feature/booking/.../navigation/BookingNavGraph.kt:4524-4739` **(note)**;
  server asks `BookingService.java:2295-2352`; `RatingService.java:87-93` **(note)**; Wi-Fi ready flag
  `BS/dto/FetchBookingResponse.java:277-287` **(read)**.
- Install-day payment: `CAPP/feature/installation/.../navigation/InstallationNavGraph.kt:802-1345`;
  `.../ui/SecurityDepositProcessingScreen.kt:48-80`; `.../viewmodel/InstallationViewModel.kt:90-351` **(note)**;
  failed screen copy `.../strings/InstallationStrings.kt:346-347, 528-529` (staging row).
- Rating sheet: `CAPP/feature/chat/.../ui/InstallationRatingBottomSheet.kt:57-228` **(read by grep)**.
- Connect: `CAPP/feature/installation/.../viewmodel/WifiConnectViewModel.kt:320-450` **(note)**.

### CSP owner and Admin
- Push: `CSPAPP/app/src/main/java/com/wiom/csp/MainActivity.kt:799-915` **(note)**; push fan-out
  `csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:49-52, 204` **(note)**; push copy
  `CSPAPP/app/src/main/assets/home_labels_hi_en.json:1318-1340`, `booking_labels_hi_en.json:303-304` **(read)**.
- Flags: rollout cohort live read `TI/application/impl/InstallCandidateDetailQueryServiceImpl.java:191, 311-315` **(note)**;
  `CSPAPP/core/data/src/main/java/com/wiom/csp/core/data/featureflags/BookingDecisionFlag.kt:34-68` **(note)**;
  `CSPAPP/core/model/src/main/java/com/wiom/csp/core/model/TaskDetail.kt:324-337` **(note)**.
- Card colour: `GW/feed/service/HomeFeedService.java:239-241, 263-285, 487, 681-686` **(note)**.
- Exits: `CSPAPP/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:2093-2147, 2169-2296, 2477-2541`
  **(read 2245-2300)**; copy `CSPAPP/app/src/main/assets/install_labels_v1.4_hi_en.json:370-377, 506-525, 574-596`,
  `home_labels_hi_en.json:1034-1037` **(read)**.
- Assign: `CSPAPP/feature/home/.../ui/drilldowns/install/ExecutorAssignmentSheet.kt:54-102`; `HomeViewModel.kt:1864-1945` **(note)**;
  gateway member check `GW/install/service/InstallFacadeService.java:294-325` **(read)**; members list
  `GW/home/service/HomeFacadeService.java:211-225` **(note)**.
- Date change: `CSPAPP/feature/home/.../install/booking/BookingViewModel.kt:276-386`; `.../DatePickerSheet.kt:56-73` **(note)**;
  booking side `QueueConsumerService.java:1157-1166`, `SlotService.java:464-490` **(read)**; switch `BS/config/booking/BookingConfiguration.java:193` **(read)**.
- Propose: `CSPAPP/feature/home/.../install/SlotProposalSheet.kt:130-142`; `HomeViewModel.kt:1781-1829` **(note)**.
- Proof and payout: `GW/home/service/HomeFacadeService.java:379, 436-443` **(note)**.

### Technician
- Wizard order and skips: `TAPP/feature/installation/.../navigation/InstallationScreen.kt:39-43`; CSP app `CSPAPP/feature/installation/.../navigation/InstallationScreen.kt:39-48` **(note)**.
- Pre-paid skip: `TAPP/feature/installation/.../viewmodel/InstallationViewModelNew.kt:1128-1205` **(note)**.
- Audio twice: `TAPP/feature/installation/.../ui/screens/CustomerDetailsScreen.kt:276-301`; `.../navigation/InstallationNavGraph.kt:251-363` **(note)**.
- Payment polling: `InstallationViewModelNew.kt:757-780`; `.../ui/screens/PaymentChecklistScreen.kt:84-104, 298-321` **(note)**.
- Exit dialog: `.../navigation/InstallationNavGraph.kt:664-690`; `InstallationViewModelNew.kt:88-96, 1008-1022` **(note)**.
- Amounts and days: `GW/home/dto/response/InstallDetails.java:129-159` **(note)**; `TAPP/.../PaygSystemInfoScreen.kt:58-67` **(note)**.
- Task completion handshake and rating: `InstallationViewModelNew.kt:2601-2687`; resend never called
  `TAPP/core/network/src/main/java/com/wiom/technician/core/network/service/InstallationApiService.kt:165-180` **(note)**.

### Wiom CX team and Wiom staff (Wiom Hub)
- Booking detail: `HUB/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:168-329` **(note)**.
- Installation journey: `HUB/containers/installation-journey/InstallationJourney.tsx:189-212`;
  `GW/customerlookup/controller/CustomerLookupController.java:14-34` **(note)**.
- Attention Centre: `HUB/containers/csp/event-dashboard/EventDashboard.tsx:46, 94-103`; `csp-attention-framework-service/admin_routes.py:52-57, 212-286` **(note)**.

## steps/ and 00-core.md

- Step 1 request contents and send: `BS/service/impl/AddressService.java:1120-1288`; `CspConnectionService.java:36-95` **(read 25-90)**.
- Step 3 automatic re-dates: `CandidateWorkflowServiceImpl.java:3124-3296` **(note)**.
- Step 5 group rules: `BS/domain/enums/BookingGroupName.java:80-200` **(read)**; payment key override `QueueConsumerService.java:262-302` **(read)**.
- Step 6 task completion handshake completion side effects: `BookingService.java:685-881` **(read)**; Acquisition Offer `BS/service/impl/WelcomeOfferRewardService.java:76-95` **(note)**.
- Step 7 cancel amounts: `BookingService.java:1604-1846` **(read)**.
- Core message templates not in the snapshot: `message-orchestrator-service/src/main/resources/db/migration/V1-V9` (tables only) **(read listing)**.

## Fix pass 1 (2026-10-10): checker leads

Paths relative to the run snapshot. NS = `csp-os-yaml/services/csp-notification-service/src/main`.

- **Notification events** (lead 2): subscriptions `NS/resources/application.yml:49-158`; role mapping
  `:203-236` (install events to OWNER, MANAGER_PLUS, MANAGER; `COMP_CONNECTION_CREDIT_ISSUED` to OWNER, MANAGER_PLUS;
  TECHNICIAN never a fan-out role); handlers `NS/java/io/wiom/csp/notification/inbound/InboundEventController.java:29-50,
  127-270`; `InboundEventProcessingService.java:69-80` (self-assignment filtered), `:210-225` (cancels); every handler
  uploads an event to the push provider, not a push (`EventTranslator.java:52, 95-135, 412`). TAS emitters:
  customer cancel `CandidateWorkflowServiceImpl.java:2626`; upstream cancel `:2206-2272`, called for acceptance
  timeout, reallocation, routing failure, connection state change, deactivation, enforcement, exit
  (`InboundEventProcessingServiceImpl.java:149-570`) and supersede (`CandidateWorkflowServiceImpl.java:332`); the
  install deadline emits only a timeout event routed to IVR (`:2344-2520`); install-day reminder
  `InstallDayReminderServiceImpl.java:53-189`, states and hour `TAS application.yml:403-414`. Produced events list
  `TAS application.yml:124-209`.
- **CSP app push handling** (leads 2, 7): `wiom-csp-app/app/src/main/java/com/wiom/csp/WiomFirebaseMessagingService.kt:152-170`
  (new-task push to the FPN, payout push, others plain), `:717-781` (payout push: amount, wallet; dialog
  commented out 2026-08-18).
- **Technician App push handling** (leads 2, 6): push-provider pushes shown as plain notifications
  `Technician-App/app/src/main/java/com/wiom/technician/TechnicianFirebaseMessagingService.kt:106-121`; full-screen
  overlay only for `rohit_new_install` (`fpn/FpnPayload.kt:29-33, 85-100`), whose only sender is the older
  installation service (`installation/I2E1-WEB/Tasks/Services/Impl/LeadAllocationService.cs`, grep). Home feed
  `feature/home/.../TaskFeedRepository.kt:20-35`.
- **Wiom Hub refunds** (lead 3): `wiom-hub/src/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:219-226,
  242, 333-342`; `customerhelper.ts:287-293`; Refund Requests reads the customer backend's plan refunds
  `wiom-hub/src/api/refund.ts:1-60, 126-140`; menu `constants/Menus.tsx:447-455`. Deposit refund result writes
  COMPLETED_REFUND: `BS/service/impl/QueueConsumerService.java:865-915`.
- **Wiom Hub install photos and chat** (lead 4): `HUB/containers/user-search/customer/customer-detail/CustomerInfo.tsx:74-78,
  493-515, 1097-1113, 1804-1860`; `HUB/api/csp-tas-service.ts:309-336`; TAS routes `CandidateImagesController.java:16-31`,
  `InternalInstallCandidateQueryController.java:48-106` (no images route); chat `CustomerDetails.tsx:90-105`,
  `CustomerChat.tsx:25-90`, `HUB/api/messageOrchestrator.ts:95-125`.
- **Booking-decision flag without the rollout** (lead 5): `TaskDrilldownScreen.kt:506-517, 893-900`;
  `HomeViewModel.kt:1874-1883`; `BookingFlowContent.kt:76-150`; `TaskDetail.kt:324-331`; `BookingDecisionFlag.kt:34-42`;
  TAS acceptance latch `InboundEventProcessingServiceImpl.java:296-306`, `CandidateWorkflowServiceImpl.java:775-790`;
  label `booking_labels_hi_en.json:322-325`.
- **Exit sheets** (lead 8): `AppNavGraph.kt:529-559`; `HomeViewModel.kt:2057-2145, 2183-2205`; labels
  `decline.customer_cancelled.*`, `decline.customer_unreachable.*`, `decline.quality_warning.*` in
  `wiom-csp-app/app/src/main/assets/*.json`; counted reasons `V41__ref_install_attributable_reasons.sql:20-33`,
  `InstallAttributionService.java:25-42`.
- **CSP app payment page** (lead 9): `PaymentChecklistScreen.kt:95-117, 180-250, 360-368`;
  `InstallationNavGraph.kt:319-336`. **Bell inbox**: `feature/bell/.../BellInboxScreen.kt:61-125`;
  `core/network/.../BellApiService.kt:14-31`.
- **Systems map edges** (lead 12): TAS direct install seed `OtpServiceImpl.java:244-262` **(read)**;
  Legacy user registry `AccountService.java:44-73`; customer offer service `WelcomeOfferRewardService.java:76-95`.
- **Auto-verify on a cancelled booking** (lead 10): see the handler table above; customer app banner
  `ChatViewModel.kt:1273-1293`.

## Cross-folder fix pass (2026-10-10)

- **Connection request and the day-5 auto-close** (major): `BS/service/impl/BookingLifecycleService.java:105-143`
  (`onBookingConfirmed` cancels only the address reminder; arms the zero-action window, the cap if missing and the
  check-ins), `:75-100` (a booking payment writes PAID_NOT_CONFIRMED with no check and re-arms the auto-close and cap),
  `:150-182` (auto-close guards: state PAID_NOT_CONFIRMED, status not negative, below NETBOX_CONFIGURED), `:933-935`.
  Recorded in `booking-fee-to-address` as ISS-BOOKING-24 (High) and ISS-BOOKING-76 (Critical).
- **Connection cancellation guard**: `CL InboundEventProcessingServiceImpl.java:1022-1080` (PENDING_INSTALL →
  PENDING_DEACTIVATION; otherwise the REQUESTED guard; all other states refused).
- **Netbox deployed twice**: `csp-asset-custody-service/.../InboundEventProcessingServiceImpl.java:50`
  (deactivation finds the Netbox by current connection), `:398-405` (install signal writes the connection field only),
  `:503` (only the bind writes the current-connection link).
- **Serviceable flag**: writers `BS/service/impl/ServiceabilityService.java:124, 293-297`; `AddressService.java:1063`
  (both true); reader `CancelBookingService.java:96-100`.

## Fix pass 2 (2026-10-10): round 1 leads and owner rulings

- **P2-1 Technician's colours and banner:** gateway `GW/feed/service/HomeFeedService.java:487, 676-686`; Technician's
  app `TAPP/core/network/.../service/HomeApiService.kt:45-60`, `TAPP/feature/home/.../TaskFeedRepository.kt:50-90`,
  `TaskCard.kt:50-62, 145-160`; TAS accent `AggregationEngine.java:379-394`; drilldown banner and buttons
  `TAPP/feature/home/.../install/InstallDrilldownScreen.kt:340-390`; states `InstallState.kt:1-30`; labels
  `technician_labels_hi_en.json:36-42`. `DELEGATED_OVERDUE` is a pickup value only (`GW/feed/service/HomeFeedService.java:564, 658-666`).
- **P1-1, P1-2 timeout and decline signal:** `DA/application/impl/AllocationServiceImpl.java:200-246, 283`;
  `DemandAllocationParameters.java:124-129`; `RoutingEngineServiceImpl.java:109, 366, 659-680`;
  `CspExitRecorder.java:40-81`; Quality OS `InboundEventProcessingServiceImpl.java:323-336` (logs only); Enforcement OS:
  no `DECLINE_PATTERN` in `csp-enforcement-service` (grep).
- **P1-3 reasons:** `TAS/resources/db/migration/V091__install_reason_catalog.sql:40-60`; `V098__install_reason_capture_point.sql:54-58`;
  `V100__install_reason_capture_point_v2.sql:19-29`; `ReasonCaptureServiceImpl.java:60-140`.
- **P1-4, P1-5 push and card:** `CSPAPP/app/src/main/java/com/wiom/csp/MainActivity.kt:785-820, 855-920`;
  `booking_labels_hi_en.json:298-313`; `home_labels_hi_en.json:1786-1793`; `feature/home/.../feed/TaskCard.kt:405-441`.
- **P3-1 delay message:** `BS/service/impl/BookingLifecycleService.java:300-331, 248-256`; `QuietHoursDispatcher.java:55-80`;
  `LifecycleConfiguration.java:50-60`.
- **Owner rulings 2026-10-10:** R3/R4 (J3's booking payment is the first plan; J2 an older group like G), R6
  (install-day first-plan refund stays here), R7 (Wiom CX team uses Booking Detail and Installation Journey):
  `context/_maintainer/runs/2026-10-09-skill-evolution/owner-questions.md`.

## Fix pass 3 (2026-10-10): round 2 leads and the landmark lead

- **Happy code resend:** TAS `OtpServiceImpl.java:294-316`; `I2e1BookingHappyCodeOtpAdapter.java:30-34` (issue no-op);
  gateway `InstallController.java:326-331`; apps declare only: `wiom-csp-app/core/network/.../InstallationApiService.kt:334`,
  `Technician-App/core/network/.../InstallationApiService.kt:177` (grep `resendOtp`: no callers).
- **Happy code follow-up clock (Clock B):** `CandidateWorkflowServiceImpl.java:2962-3030`; `TAS application.yml:427-442`;
  subscribers of the issue event: none (grep of every service's resources finds only TAS's producer list).
- **Booking Detail deposit and group:** `wiom-hub/src/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:243`
  (amount only with a deposit transaction); no group field (grep).
- **Landmark and address on the CSP side:** TAS `InstallCandidateDetailQueryServiceImpl.java:118-130` (reads `landmark`,
  which no booking address DTO has: `BS/dto/request/AddressDetailsDto.java:12-19`, `CustomerAddressDto.java:14-21`);
  CSP app `CachingTaskRepository.kt:2414-2450` (street number and locality from the creation copy; landmark name falls
  back to the copy's street); Technician App `HomeApiService.kt:99-130` (address line from the copy; pin live);
  Connection Lifecycle OS writes its address only at creation and by a migration tool
  (`ConnectionLifecycleServiceImpl.java:39-47`, `InboundEventProcessingServiceImpl.java:125`, `ConnectionMigrationService.java:52`).

## Cross-folder fix pass (2026-10-15)

- Core §8 Out · netbox-recovery, never-installed connection ends: tries exhausted `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:455-483,1240-1272`; cancel after acceptance `:1026-1076`; CSP-wide deactivation `:817-875`; each publishes *deactivation started*. Receiver: Asset Custody OS `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:46-66` (no Netbox linked: unlinked-signal error, logged; linked but not DEPLOYED: logged and returned, link kept); the bind sets the link without a state move `:465-505`.
- Netbox custody → DEPLOYED, count and reversal: `.../asset_custody/application/impl/InboundEventProcessingServiceImpl.java:437-459` (Outstanding Netbox Count up from LOST or WRITTEN_OFF; loss-charge reversal request from LOST only).
- DAMAGED not an end state: `.../asset_custody/domain/service/NetboxCustodyStateMachine.java:121-133,136-153`; caller `.../application/impl/CustodyStateServiceImpl.java:356`. Home: netbox-recovery.
- Chat banner copy: `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt:776-787` ("Net inactive"; Hindi "नेट रुका हुआ है"). Never-ending status: recharge-to-isp-renewal ISS-RECHARGE-29.
