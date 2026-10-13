# Booking to Install · Sources

**As of:** 2026-10-08. Every path is relative to the run snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`
(csp-os-yaml@15ca74fcf; booking-service-java@0d7b57e63; CustomerApp-KOTLIN@57883948b; wiom-csp-app@7c2a78e3f;
Technician-App@da3d45530; wiom-hub@3b7a4ec84; customer-java@609ac097e; payments-service@6fdd43387;
polygon@fafe8370f; ivr-service@22187a196; customer-profile-service@a4643b840; installation@ddc5a2170;
partner-slot@c525cef31; genie-serviceability@577eac05f; csp-attention-framework-service@f6a317ffa).

Abbreviations used below: `BS/` = `booking-service-java/src/main/java/com/wiom/`; `BSR/` =
`booking-service-java/src/main/resources/`; `TI/` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/`;
`TR/` = `csp-os-yaml/services/csp-tas-service/src/main/resources/`; `CL/` =
`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/`; `CLR/` its
resources; `DA/` = `csp-os-yaml/services/csp-demand-allocation-service/src/main/java/io/wiom/csp/demand_allocation/`;
`DAR/` its resources; `AC/` = `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/`;
`CO/` = `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/`; `CAPP/` =
`CustomerApp-KOTLIN/`; `CSPAPP/` = `wiom-csp-app/`; `TAPP/` = `Technician-App/`; `HUB/` = `wiom-hub/src/`.

## 02-lifecycles.md

### Booking status
- Field and values: `BS/domain/constants/ApplicationConstants.java:50-83` (LeadStatus); stored on the booking row
  `BSR/db/migration/postgres/V1__create_dynamodb_migration_tables.sql:32-121`; full-row save
  `BS/repository/postgres/BookingRepository.java:40-158`, `BS/dao/dynamodb/MBookingDao.java:59-100`.
- NO_STATUS writers: `BS/service/impl/CreateBookingService.java:102, 388`; `BS/service/impl/BookingService.java:112, 363`.
- → VERIFIED: `BS/service/impl/QueueConsumerService.java:376-386` (guards), booking payment handler `:306-347`.
- → SLOT_CONFIRMED_RECHARGE_PENDING: `BS/service/impl/SlotConfirmationHandler.java:100-127` (defer rules, groups excluded `:119`).
- SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED: `QueueConsumerService.java:482-555` (group G and zero-deposit
  `:483-497`; deposit slot-first `:541-555`); `BS/service/impl/SdPaymentService.java:120-145`.
- → ADDRESS_PENDING: `BookingService.java:1130-1131`.
- → G2_TRIGGERED: `BS/service/impl/AddressService.java:128-149, 772, 942-954`; `BookingService.java:1485`; location check
  skips serviceability `BS/service/impl/ServiceabilityService.java:122-124`; change route request commented out
  `AddressService.java:795-805`.
- Slot-first allocation trigger (status unchanged): `AddressService.java:1122-1176`.
- → ZERO_PARTNER_INTEREST: `BS/service/impl/PartnerDelayedService.java:77`; NO_ACTIVE_INTEREST guard `:284-295`.
- → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED: `BS/service/impl/SlotService.java:816-844`.
- → CUSTOMER_SLOT_CONFIRMED on accept: `SlotConfirmationHandler.java:201`; IVR `BS/service/impl/IvrQueueMessageHandler.java:120-153`;
  Hub callback `BS/controller/SlotController.java:172-201`.
- Breach timers: `PartnerDelayedService.java:121-131, 184-187, 229-232`; scheduling `SlotService.java:300-322, 897-915, 987-1002`;
  routing of the confirmed-date check `BS/service/impl/EventExecutionService.java:94-96`.
- → INSTALLATION_ROHIT_ASSIGNED: `SlotService.java:84-85, 150-160`; consumer `QueueConsumerService.java:1078-1131`.
- → INSTALLATION_ROHIT_ARRIVED: `BookingService.java:2136-2148`; dispatch `QueueConsumerService.java:123-131`.
- → DEVICE_ALLOTED: `BS/service/impl/AddHomeRouterService.java:221-229`; create-account handler `BS/service/impl/CreateAccountService.java:61-191`.
- → NETBOX_CONFIGURED: `BS/service/impl/CreatePlanService.java:190-216`.
- → PARTNER_RATED: `BS/service/impl/RatingService.java:41-110`.
- Cancels: `BookingService.java:1605-1846` (shared cancel, status choice `:1823-1830`); customer cancel
  `BS/service/impl/CancelBookingService.java:57-94, 141-182, 225-256`.
- Never written: −100, −9, −5, −4, −3, −2, −1, 1, 18, 19, 26 (no writer found by search of `BS/`); auto-confirm no-op
  `BS/service/impl/SlotAutoConfirmService.java:20-24`; retired all-declined `BS/service/impl/AllPartnerDeclinedService.java:28-51`.
- Any-value route: `BS/controller/BookingController.java:470`; `BookingService.java:1946-1997`.

### Booking payment status
- Field and values: `BS/domain/enums/LeadPaymentStatus.java:7-14`.
- BOOKING_AMOUNT_VERIFIED: `QueueConsumerService.java:388`; zero-fee `CreateBookingService.java:220, 262-270`.
- INSTALLATION_PAYMENT_RECEIVED: `QueueConsumerService.java:628-718`; `SdPaymentService.java:84-117`;
  zero-deposit arrival `BookingService.java:2274-2283`; key override `QueueConsumerService.java:282-301`.
- INSTALLATION_PAYMENT_VERIFIED: `AddHomeRouterService.java:224`.
- COMPLETED_REFUND at cancel: `CancelBookingService.java:239-243`.
- INITIATED_REFUND, COMPLETED_REFUND from the payment system: `QueueConsumerService.java:851-915`;
  `BookingService.java:2682-2706`; dropped key `QueueConsumerService.java:225-231`, `BS/domain/enums/BookingQueueKey.java:7-41`.
- Never written: 2, 7 (search of `BS/`); pending amount reads 7 `BS/service/impl/PaymentService.java:100-105`.

### Customer booking state
- Field and values: `BS/domain/enums/BookingLifecycleState.java:12-90`; table
  `BSR/db/migration/postgres/V7__add_lifecycle_fields_to_booking.sql:6-21`.
- Writers: `BS/service/impl/BookingLifecycleService.java:85 (T0a), 115 (T0b), 198 (day 5), 306/321 (zero-action),
  404/412 (unreachable), 523 (closure), 591 (installed), 647 (breach, variant :871-888), 702-749 (cap, guard
  :702-723, dead deferral :725-733)`.
- Callers: `QueueConsumerService.java:327, 340`; `AddressService.java:1088, 1170`; `BookingService.java:728`;
  closure `QueueConsumerService.java:1332-1371`.
- Timers and defaults: `BSR/booking-configuration.yml:79-98`; `BS/config/booking/LifecycleConfiguration.java:22-84`;
  scheduler `BS/service/impl/LifecycleEventScheduler.java:30-62`.

### Booking install marker
- Field: `BS/domain/enums/BookingIntegrationPoints.java` (seven named values); free-text writes
  `BookingService.java:708, 1838, 2145, 2528`; `SlotService.java:158, 622-627, 841`;
  `CreateSignalService.java:199`; `AddHomeRouterService.java:229`; `BS/service/impl/BookingCallDetailsService.java:117`.
- Customer app reading: `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:1273-1334`.

### Booking refund timer
- Field and values: `BS/domain/enums/BookingRefundTriggerStates.java:10-139`; writer
  `BS/service/impl/EventSchedulerService.java:279-280`; callers `QueueConsumerService.java:427, 944, 967, 1087`,
  `BS/controller/bookingV2/AddressControllerV2.java:31, 40`, `SlotService.java:894`; retired handler
  `BS/service/impl/RefundService.java:296-312`.

### Slot confirmation call
- Field and values: `BS/domain/enums/IvrCallScheduleStatus.java`; default `BS/domain/entity/sql/postgres/IvrCallScheduleEntity.java:59`.
- Writers: `BS/service/impl/IvrCallSchedulerService.java:48-80, 126-134, 200-243, 298-316`; `SlotService.java:891, 972-981`;
  cancels `QueueConsumerService.java:688, 972`, `SdPaymentService.java:169`, `CancelBookingService.java:443`;
  callback `IvrQueueMessageHandler.java:84-112, 192`; tries `BSR/handshake-config.yml:20`, `BSR/application-prod.yml:36, 48-52`.

### Slot callback request
- Field and values: `CallStatus` enum used by `BS/service/impl/BookingCallDetailsService.java:93, 223, 237`;
  accept from app `SlotConfirmationHandler.java:282`; Hub screen commented `HUB/routes/ExternalModuleRoutes.tsx:58, 301-320`,
  `HUB/constants/Menus.tsx:888`.

### Cancel call request
- `BS/domain/entity/sql/postgres/CancelBookingCallRequestEntity.java:37-38`; route `BS/controller/bookingV2/BookingControllerV2.java:341-346`;
  no reader (search of `BS/` for the repository).

### Connection
- Field and values: `CL/domain/model/ConnectionState.java:3-13`; machine `CL/domain/service/ConnectionStateMachine.java:18-63`.
- (new) → REQUESTED: `CL/api/InboundEventController.java:28-46`; `CL/application/impl/InboundEventProcessingServiceImpl.java:75-227`.
- REQUESTED → PENDING_INSTALL: `InboundEventProcessingServiceImpl.java:255-287`.
- PENDING_INSTALL → ACTIVE and the unbound branch: `InboundEventProcessingServiceImpl.java:308-403`;
  `CL/infrastructure/adapter/HttpAcsBindingAdapter.java:40-66`.
- Failure retry and exhaustion: `InboundEventProcessingServiceImpl.java:456-523, 1369-1422`.
- User cancellation: `InboundEventProcessingServiceImpl.java:1006-1122`; public routes `CLR/public-endpoints.yml:43-46`.
- Request expiry: `CL/application/impl/SchedulingServiceImpl.java:41-52`; `InboundEventProcessingServiceImpl.java:938-985`;
  timer `CL/infrastructure/scheduling/ConnectionTimeoutScheduler.java:46, 79, 116-144`.
- Defaults: `CL/infrastructure/config/ConnectionLifecycleParameters.java:23-60`; env vars `CLR/application.yml:164-172`.
- Closure wire: `CL/domain/model/BookingClosureReason.java:26-35`; `CL/infrastructure/messaging/rabbit/BookingClosureSignalEmitter.java:63-99`;
  `CLR/application-prod.yml:35-48`.

### Allocation
- Field and values: `DA/domain/model/AllocationState.java:3-12`; machine `DA/domain/service/AllocationStateMachine.java:15-23`.
- Assign: `DA/application/impl/InboundEventProcessingServiceImpl.java:43-126`; routing `DA/application/impl/RoutingEngineServiceImpl.java:62-282`.
- Accept anchors: `InboundEventProcessingServiceImpl.java:631-720`; `DA/application/impl/AllocationServiceImpl.java:97-181`.
- Decline and timeout: `InboundEventProcessingServiceImpl.java:730-804`; `AllocationServiceImpl.java:203-312`;
  `DA/application/impl/SchedulingServiceImpl.java:70-120`; backstop `DA/application/impl/BatchTriggerServiceImpl.java:34-80`.
- Retry intake: `InboundEventProcessingServiceImpl.java:481-610`; activated `:379-410`; deactivated `:348-375, 431-468`.
- Defaults: `DA/infrastructure/config/DemandAllocationParameters.java:36-165`; `DAR/application.yml:56-122`.

### Install task and its secondary fields
- Field and values: `TI/domain/model/CandidateState.java:23-124`; machine `TI/domain/service/InstallationStateMachine.java:117-377`.
- Creation routing: `TI/application/impl/CandidateWorkflowServiceImpl.java:177-643` (cohort `:284-293`, supersede `:323-335`,
  fee carry-over `:345-399`, in-transaction walk `:633-641`); rollout default `TI/infrastructure/config/InstallationParameters.java:46`,
  `TR/application.yml:370`.
- Commands: `TI/api/CandidateCommandController.java:35-241`; `CandidateWorkflowServiceImpl.java:708-866 (accept),
  876-1041 (reschedule), 1059-1154 (propose), 1583-1640 (assign), 1648-1730 (arrive), 1745-1872 (failed), 1918-2050 (decline),
  2056-2121 (cancel on site), 2351-2571 (system timeout), 2612 (customer cancel)`.
- Steps: `TI/api/StepSubmissionController.java:30-124`; `TI/application/impl/StepSubmissionServiceImpl.java:96-629`.
- Handshake: `TI/api/OtpController.java:24-61`; `TI/application/impl/OtpServiceImpl.java:71-316`;
  `TI/infrastructure/adapter/I2e1BookingHappyCodeOtpAdapter.java:41-72`; `TI/infrastructure/client/BookingServiceClient.java:41-70`.
- Rating: `TI/api/RatingController.java:21-40`; `TI/application/impl/RatingServiceImpl.java:58-184`.
- Customer cancel from Connection Lifecycle OS: `TI/application/impl/InboundEventProcessingServiceImpl.java:314-340, 474-500`.
- Fee paid: `TI/infrastructure/messaging/rabbit/consumer/SuccessfulPaymentEventListener.java:52-158`;
  `TI/application/impl/InboundEventProcessingServiceImpl.java:841-951`.
- Slot confirmed: `TI/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:62-171`;
  `InboundEventProcessingServiceImpl.java:649-820`.
- Task status: `TI/infrastructure/persistence/ExecutionCandidateEntity.java:73`; writers `RatingServiceImpl.java:82`,
  `CandidateWorkflowServiceImpl.java:1798, 1975, 2073, 2234, 2426, 2612`.
- Install deposit: `ExecutionCandidateEntity.java:298`; `StepSubmissionServiceImpl.java:156-221`; `CandidateWorkflowServiceImpl.java:383-399`.
- Install badge: `ExecutionCandidateEntity.java:146`; `TI/application/impl/AttentionServiceImpl.java:107-115`;
  `CandidateWorkflowServiceImpl.java:2688-2745`.
- Install verification: `OtpServiceImpl.java:223-263`; `InboundEventProcessingServiceImpl.java:1051-1083`;
  values `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/verification/domain/enums/VerificationStatus.java:3-8`;
  flag `InstallationParameters.java:186`, `TR/application.yml:418`.
- Timers: `InstallationParameters.java:62-239`; `TR/application.yml:309-440`; dead handlers `TI/api/InternalTaskController.java:93-132`;
  expiry no-op `CandidateWorkflowServiceImpl.java:2674-2679`; Clock A `:2805-2961`.
- Messages to the booking service: `TI/infrastructure/messaging/rabbit/publisher/BookingInstallationPublisher.java:23-35`;
  `TI/infrastructure/messaging/BookingInstallationEventBridge.java:69-458`; `TR/application-prod.yml:55-56`.

### Netbox custody
- Values: `AC/domain/model/CustodyStatus.java:3-17`; edges into DEPLOYED `AC/domain/service/NetboxCustodyStateMachine.java:45-116`.
- Bind: `AC/application/impl/InboundEventProcessingServiceImpl.java:465-524`.
- Installation signal: `AC/application/impl/InboundEventProcessingServiceImpl.java:372-459`;
  `AC/infrastructure/persistence/NetboxCustodyRepository.java:260-261`; guards `AC/domain/service/NetboxCustodyGuards.java:107-126`.

### Customer access and connection copy
- `csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:53-110`
  (first activation creates CAEO_STATE_BLOCKED, copy ACTIVE); subscriptions `.../csp-customer-access-service/src/main/resources/application.yml:81-105`.

### Measures and clocks
- Install payout: `CO/application/impl/CompensationEventProcessingServiceImpl.java:77-190`;
  `CO/infrastructure/config/CompensationParameters.java:36`; Renewal Validator seed
  `csp-os-yaml/services/csp-rv-service/src/main/java/io/wiom/csp/recharge_validator/application/impl/RechargeValidationServiceImpl.java:177-250`.
- Quality outcome: `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/application/impl/InboundEventProcessingServiceImpl.java:539-608`.
- Hub "installed": `HUB/containers/user-search/customer/customerhelper.ts:61-70`.
- CSP app RATING_PENDING banner: `CSPAPP/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallStateBanner.kt:475-479`.
- Total paid: `BookingLifecycleService.java:1009-1025`.
- Working hours end: `BS/util/HandShakeUtil.java:110-115`; `BSR/handshake-config.yml:10`.
- Handshake auto-verify: `BSR/booking-configuration.yml:66`; `CreateSignalService.java:133-163`; `CreatePlanService.java:339-362`;
  `BookingService.java:856-880`.

## 01-actions.md

### Customer
- Payment polling and local paid: `CAPP/feature/booking/src/main/java/com/wiom/feature/booking/viewmodel/BookingViewModel.kt:2622-2654, 2759-2771`.
- Payment request fields: `CAPP/core/model/src/main/java/com/wiom/core/model/SendOtpRequest.kt:138-189`;
  `CAPP/core/data/src/main/java/com/wiom/core/data/repository/BookingRepository.kt:1037-1063`.
- Date pages: `CAPP/feature/booking/src/main/java/com/wiom/feature/booking/navigation/BookingNavGraph.kt:4140-4180`;
  `CAPP/feature/booking/src/main/java/com/wiom/feature/booking/navigation/SduiBookingActions.kt:884-1040`;
  `CAPP/core/data/src/main/java/com/wiom/core/data/ab/SlotUpfrontPlacement.kt:29-128`;
  `CAPP/feature/booking/src/main/java/com/wiom/feature/booking/sdui/J2SduiStateMapper.kt:258-263`.
- Address flow: `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:763-1104`; `ChatViewModel.kt:2438-2466, 2583-2626, 2724-2773, 2973-3034`.
- Confirm a proposed date: `ChatViewModel.kt:2211-2242`; other date `:1985-1989`.
- Cancel: `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/ui/CancelBookingReasonScreen.kt:104-177, 247`;
  copy `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/strings/ChatStrings.kt:231, 349`;
  pre-payment promise `CAPP/feature/booking/src/main/java/com/wiom/feature/booking/strings/PayAtInstallCheckoutStrings.kt:98`;
  after cancel `ChatViewModel.kt:3098-3117`.
- Call request: `ChatViewModel.kt:3074-3092`.
- Deposit payment: `CAPP/feature/installation/src/main/java/com/wiom/feature/installation/viewmodel/InstallationViewModel.kt:113, 215-351`;
  `CAPP/feature/installation/src/main/java/com/wiom/feature/installation/navigation/InstallationNavGraph.kt:813-1346`.
- Wi-Fi naming and password: `ChatViewModel.kt:1833-1893`; `CAPP/feature/installation/src/main/java/com/wiom/feature/installation/viewmodel/WifiConnectViewModel.kt:218-289, 414-449`.
- Rating: `CAPP/core/data/src/main/java/com/wiom/core/data/repository/InstallationRepository.kt:169-185`.
- Banner: `ChatViewModel.kt:1273-1334`; `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt:766-799`;
  default group `CAPP/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt:260-261, 363`.
- IVR keys: `BS/domain/enums/IvrDecision.java:7-10`; `ivr-service/src/main/java/com/wiom/customer/handshake/infra/controller/BroadcastCallWebhook.java:22-32`.

### CSP owner and Admin
- Sign-in roles: `CSPAPP/core/data/src/main/java/com/wiom/csp/core/data/repository/AuthRepository.kt:57-60`.
- Push and booking card: `CSPAPP/app/src/main/java/com/wiom/csp/MainActivity.kt:799-915`; payout fallback
  `CSPAPP/feature/home/src/main/java/com/wiom/csp/feature/home/ui/BookingFpnOverlay.kt:404`; flags
  `CSPAPP/core/data/src/main/java/com/wiom/csp/core/data/featureflags/BookingDecisionFlag.kt:33-68`, `DominanceBannerFlag.kt:35-69`.
- Accept: `CSPAPP/core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:246`; `.../install/booking/BookingViewModel.kt:159-187`.
- Decline or failure: `HomeApiService.kt:221-229, 1681-1763`; `CSPAPP/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:2149-2464`.
- Propose: `HomeApiService.kt:206, 1665-1673`; `HomeViewModel.kt:1790-1826`; sheet `.../install/SlotProposalSheet.kt:126-143`.
- Date change: `HomeApiService.kt:250`; `BookingViewModel.kt:276-382`; `.../install/booking/DatePickerSheet.kt:59-73`.
- Assign: `HomeApiService.kt:161, 212`; `HomeViewModel.kt:1696-1701, 1876-1944`.
- Call: `HomeViewModel.kt:1170-1176`; `CSPAPP/core/network/src/main/java/com/wiom/csp/core/network/service/IvrApiService.kt:29-50`.
- On-site steps: `CSPAPP/feature/installation/src/main/java/com/wiom/csp/feature/installation/navigation/InstallationNavGraph.kt:73-706`
  (recharge information removed `:609-625`); payment screen `.../ui/screens/PaymentChecklistScreen.kt:84-118, 217-364`;
  Handshake screen `.../ui/screens/FinalStepScreens.kt:1129-1151`.
- Proof and payout: `.../drilldowns/install/InstallDrilldownContent.kt:250-276`; `InstallStateBanner.kt:377-388`;
  credit popup removed `CSPAPP/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:1455-1490`.
- Cancel on site never called: `HomeApiService.kt:264-269`.

### Technician
- Sign-in role: `TAPP/feature/auth/.../AuthRepository.kt:47`; state fallback
  `TAPP/feature/home/src/main/java/com/wiom/technician/feature/home/install/InstallState.kt:3-26`.
- Arrival: `TAPP/feature/installation/src/main/java/com/wiom/technician/feature/installation/viewmodel/InstallationViewModelNew.kt:838-857`.
- Payment screen and fixed amount: `TAPP/feature/installation/.../ui/screens/PaymentChecklistScreen.kt:57-87, 170-175, 300`;
  `PaygAcceptanceScreen.kt:139-175`.
- Recharge information active: `TAPP/feature/installation/.../navigation/InstallationNavGraph.kt:~613-620`.
- Handshake and rating: `TAPP/feature/installation/.../ui/screens/FinalStepScreens.kt:826, 1185, 1356-1366`;
  per-task copy `TAPP/core/common/.../composables/LotterySunsetScreen.kt:120-150, 222-235`.

### Wiom Ops user and Wiom CX user
- Booking search: `HUB/api/booking.ts:52-73, 137-141`; `HUB/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:129-346`;
  `HUB/containers/user-search/booking-search/BookingSearch.tsx:102-123`.
- Installation Journey: `HUB/api/csp-gateway-service.ts:585-649`; `HUB/containers/installation-journey/InstallationJourney.tsx:280-340`.
- Booking Fee Config: `HUB/api/bookingFee.ts:4-110`; resolution `polygon/src/main/java/com/wiom/polygon/polygon_service/services/bookingfee/BookingFeeResolutionService.java:56-430`.
- Booking Refund Config: `HUB/api/booking.ts:25-37`; `HUB/containers/booking-refund-config/CreateEditRefundConfigDialog.tsx:175-177`.
- Supply Chain Tasks: `HUB/api/supplyChain.ts:78-83, 150-160`; no matching action `installation/I2E1-WEB/Tasks/Controllers/v1/LeadAllocationController.cs:65-737`.
- Plan refunds: `HUB/api/refund.ts:4-187`; `customer-java/src/main/java/com/wiom/service/impl/PlanRefundService.java:376-388, 601-616, 908-932`.
- Route guard: `HUB/routes/RouteGuards.tsx:5-14`; `HUB/containers/dashboard/Dashboard.tsx:408`.

## steps/

- Step 1 group table: `BS/domain/enums/BookingGroupName.java:9-200`; first plans `CreatePlanService.java:94-124, 296, 325-337`;
  welcome offer credit `QueueConsumerService.java:332`; fee fallback `polygon/.../constants/BookingFeeConstants.java:25`.
- Step 2 connection request contents: `AddressService.java:1200-1290` (fixed plan number and fee flag `:1272-1273`);
  fire-and-forget `BS/service/impl/CspConnectionService.java:33-37, 78-82`; zone lookup `CL/application/impl/InboundEventProcessingServiceImpl.java:106-113`.
- Step 3 acceptance window and gating: `DemandAllocationParameters.java:36-55`; CSP app latch
  `CSPAPP/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:507-517`.
- Step 4 no auto-confirm: `CandidateWorkflowServiceImpl.java:1128-1131, 2829-2830`; `InternalTaskController.java:118-132`.
- Step 5 masked-calling link: `SlotService.java:289-297`.
- Step 6 deposit copied to the customer record: `AddHomeRouterService.java:141, 330-341`; account needs payment 8
  `AddHomeRouterService.java:432-438`.
- Step 7 Handshake code reveal: `RatingService.java:84-110`; `BookingService.java:1225-1250`; installed stage
  `BookingService.java:790-806`; IVR welcome call `ivr-service/src/main/java/com/wiom/customer/outbound/infra/listener/CustomerInstallationUpdateListener.java:25-55`;
  day 3/7/25 nudges `customer-java/src/main/java/com/wiom/service/handler/UniversalMessageHandler.java:77-90`.
- Step 8 full or partial refund: `BookingService.java:1617-1700, 1733-1765`; customer cancel `CancelBookingService.java:149-243, 325-375, 409-416`;
  connection deactivated `BS/service/impl/ConnectionDeactivatedService.java:44-115`; 14-day entry `RefundService.java:198-283`;
  task cancelled flag `QueueConsumerService.java:1332-1371`.

## 00-core.md

- Systems map edges: as cited above per message; attention framework install items
  `csp-attention-framework-service/main.py:462-922`; payments-service not wired (no caller of its routes in
  `BS/` or `CAPP/`; prod routing keys absent `payments-service/src/main/resources/application-prod.properties`).
- Legacy task service still sends booking keys: `installation/I2E1-WEB/Tasks/Constants/Constants.cs:23-36, 468`.

## Fix pass 1 (2026-10-08): new and corrected facts

- Live groups and the fold (step 01 table, core §1, §4, §7): `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt:36-194`
  (arms, money axis `isZeroSdFlow` :150-166, pay-at-install :170-186, J5 deferred location :188-194), `:355-447`
  (default arm J5N, `allowedVariantKeys`, retired-arm fold in `canonicalBookingFlowKey`);
  `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/RemoteConfigManager.kt:118-130` (split key and code default).
- I3 plan recorded at booking, J3 picks its plan, J4/J5 pick none: `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/navigation/SduiBookingActions.kt:95-106, 248-264`.
- J4/J5 first plan as installation payment: `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/viewmodel/InstallationViewModel.kt:113-148`;
  booking service waits for it `booking-service-java/src/main/java/com/wiom/service/impl/BookingService.java:2262-2289`.
- Payment writes CUSTOMER_SLOT_CONFIRMED with no date for G and J2–J5: `booking-service-java/src/main/java/com/wiom/service/impl/QueueConsumerService.java:482-534`;
  `BookingGroupName.java` (`shouldDeferCspPublishUntilRecharge`); J3–J5 excluded from the park `SlotConfirmationHandler.java:113-119`;
  request trigger checks status and address, not date `AddressService.java:1120-1176`; trigger callers `QueueConsumerService.java:532, 556`,
  `SlotConfirmationHandler.java:252`, `AddressService.java:114, 343, 978`.
- TAS stamps J2 and J3 paid at creation: `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/domain/model/CustomerScheduledGroups.java`;
  `CandidateWorkflowServiceImpl.java:238-256, 383-388`; TAS reads the booking at creation `:200-266`.
- Group G pays a deposit on install day: `Experiments.kt:150-166` (only J arms are zero-deposit); `BookingService.java:2225-2239`.
- TAS stores the customer's date as confirmed: `.../tas/install/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:178-221`;
  `.../tas/install/application/impl/InboundEventProcessingServiceImpl.java:645-726`; `CandidateWorkflowServiceImpl.java:1162-1221`.
- CSP date change on any confirmed date: `CandidateWorkflowServiceImpl.java:894-972, 1044-1050`; app window
  `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/booking/DatePickerSheet.kt:66-72`;
  what TAS sends `.../tas/install/infrastructure/messaging/BookingInstallationEventBridge.java:255-301`.
- Handshake lock after three wrong codes: `.../tas/install/domain/service/InstallationGuards.java:150-158`; resend never called
  `wiom-csp-app/core/network/.../InstallationApiService.kt:333-334`, `Technician-App/core/network/.../InstallationApiService.kt:176-177`;
  deadline exempt after connection info `CandidateWorkflowServiceImpl.java:2878-2885`.
- Request-expiry refund skipped after a Handshake: `booking-service-java/src/main/java/com/wiom/service/impl/ConnectionDeactivatedService.java:60-75, 116-122`;
  `booking-service-java/src/main/java/com/wiom/domain/enums/InstallationCompletionIntegrationPoints.java`.
- Fourth failure ends the connection; unbound adds a try: `.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:336-375, 452-491`.
- Customer cancel refused once ACTIVE: `.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1024-1076`.
- Password signal needs the Netbox linked; auto-verify rule: `booking-service-java/src/main/java/com/wiom/service/impl/CreateSignalService.java:55-150`;
  `CreatePlanService.java:339-362`.
- Repeat rating re-sends the code: `RatingService.java:62-110`.
- First plan's confirmation dropped at Customer access: `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:334-345, 1038-1050`;
  `csp-os-yaml/services/csp-bridge-service/src/main/resources/application.yml:52-56`;
  `csp-os-yaml/services/csp-crv-service/src/main/java/io/wiom/csp/customer_recharge_validator/application/impl/CustomerRechargeValidationServiceImpl.java:41-112`;
  `.../domain/service/CustomerRechargeGuards.java:90-103`;
  `csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:53-110, 448-466`.
- Quality outcome at the Handshake: `.../tas/install/application/impl/OtpServiceImpl.java:186-217`.
- Technician list is every active member: `csp-os-yaml/services/csp-gateway-service/.../HomeFacadeService.java:211-225`.
- CSP app booking flag: `wiom-csp-app/core/data/.../featureflags/BookingDecisionFlag.kt:34-43`; `TaskDrilldownScreen.kt:504-510, 896`; countdown on the card only `TaskCard.kt:411-441`.
- Technician app accept call does nothing: `Technician-App/feature/home/.../install/InstallDrilldownViewModel.kt:129-134`; ₹300 screens
  `Technician-App/feature/installation/.../InstallationScreen.kt:5-11, 39-43`, `PaygSystemInfoScreen.kt:66`, `PaymentChecklistScreen.kt:98-103, 170-176, 300`.
- Customer app payment screens: `CustomerApp-KOTLIN/feature/booking/.../ui/PaymentProcessingScreen.kt:51-89`; `BookingViewModel.kt:2614-2740`; `PaymentPendingScreen.kt:63-66`.
- Group H gets no booking-payment clocks: `SdPaymentService.java:73-200`; `QueueConsumerService.java:306-347`; `BookingLifecycleService.java:79-140`.
- Install payout handler books every recharge-confirmed payout: `CO/application/impl/CompensationEventProcessingServiceImpl.java:100-112, 158-176`.

## Fix pass 2 (2026-10-08): app-side facts

- Date windows: `booking-service-java/src/main/java/com/wiom/service/impl/SlotService.java:669-757`; `booking-service-java/src/main/java/com/wiom/util/SlotUtil.java:31-73`; `booking-service-java/src/main/resources/booking-configuration.yml:50-54`; legacy page `CustomerApp-KOTLIN/feature/installation/.../SlotSelectionScreen.kt:116-145`, `InstallationStrings.kt:308-314`; live page bundled `CustomerApp-KOTLIN/core/common/.../config/FeatureFlags.kt:59-64`, `SduiBookingActions.kt:884-1043`.
- Red card: `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:670-686, 512-522`; deadline anchor `CandidateWorkflowServiceImpl.java:136-142, 812`; card `wiom-csp-app/feature/home/.../ui/feed/TaskCard.kt:243-252, 411-462, 492-531`; labels `app/src/main/assets/home_labels_hi_en.json:1786-1809`; feed window `GW feed/config/FeedWindowProperties.java:33-60`; retention `TasParameters.java:75`.
- Install detail: `wiom-csp-app/feature/home/.../drilldowns/install/InstallDrilldownContent.kt:142-349, 472-808`; `InstallStateBanner.kt:216-485`; timeline `csp-tas-service/.../CandidateTimelineQueryServiceImpl.java:108-198, 332-350`.
- Change sheet default: `ExecutorAssignmentSheet.kt:54-101`; `TaskDrilldownScreen.kt:931-939, 1271-1288`; self = caller `csp-gateway-service/.../home/service/HomeFacadeService.java:211-235`; optimistic card `HomeViewModel.kt:1900-1930`.
- Breach messages: `booking-service-java/src/main/java/com/wiom/service/impl/PartnerDelayedService.java:85-306` (no-arrival :222-256); lifecycle breach sends nothing `BookingLifecycleService.java:618-660`.
- Date-changed message: `CandidateWorkflowServiceImpl.java:1009-1029`; `BookingInstallationEventBridge.java:255-301`; `SlotService.java:464-488`; `booking-configuration.yml:58-60`.
- Cancel reasons served: `booking-service-java/.../domain/constants/CancellationReasonConstants.java:25-110` (not-available reason commented out); app dialogs `CancelBookingReasonScreen.kt:102-187`; cancel reply ignored `ChatViewModel.kt:3098-3117`, `BookingControllerV2.java:305-317`.
- Payment screens: `BookingNavGraph.kt:4375-4379, 4450-4497`; `BookingViewModel.kt:2614-2772`; `InstallationViewModel.kt:263-291`.
- Wait screen and exit: `Technician-App/feature/installation/.../PaymentChecklistScreen.kt:84-164, 257-325`; `LightTopBar.kt:78-93`; `InstallationNavGraph.kt:669-689`; `InstallationViewModelNew.kt:88-96, 1008-1022`.
- Failure report by state: `CandidateState.java:99-103`; `InstallationGuards.java:118-138`.
- Technician app screens: `PaygAcceptanceScreen.kt:137-176`; `PaygSystemInfoScreen.kt:65-205`; free days constant `csp-gateway-service/.../home/dto/response/InstallDetails.java:150-159`; optical block `FinalStepScreens.kt:343-633`, server `StepSubmissionServiceImpl.java:340-358`; speed threshold unread `csp-tas-service/src/main/resources/application.yml:383`; rating meaning `RatingServiceImpl.java:57-75`; post-rating notice `LotterySunsetScreen.kt:120-237`; unknown-state fallback `InstallState.kt:25-26`.
- CSP app promises: exit sheets `HomeViewModel.kt:2109-2147`, `AppNavGraph.kt:513-555`, `DeclineConfirmedScreen.kt:116-156`; quality counting `TasInstallTerminalV2Deriver.java:107-109`; push accept `MainActivity.kt:860-869`; dismiss copy `BookingFlowContent.kt:172-221`; proof and payout `InstallDrilldownContent.kt:250-276`, `HomeFeedService.java:578-600`, `VerificationPayoutService.java:31-58`; change-date link rule `InstallDrilldownContent.kt:571`, reasons `BookingViewModel.kt:281-327`, picker `DatePickerSheet.kt:59-158`.
- Wiom Hub: `wiom-hub/src/containers/csp/event-dashboard/EventDashboard.tsx:46, 94-104`; `manual-send/ManualSend.tsx`; `csp-attention-framework-service/admin_routes.py:52-57`; booking detail labels `customerhelper.ts:62-70, 290-295`, `BookingDetailContent.tsx:212-289`; plan refund one-step `PlanRefundService.java:179`.

## Fix pass 3 (2026-10-09)

- ISP-renewal proof and its review (one home: `recharge-to-isp-renewal`): `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:1916-2064`; `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/installation/RechargeProof.kt`; `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/verification/application/VerdictInterpreterService.java:27-70`; `VerificationOrchestratorService.java:30-170` (per-CSP list, SKIPPED seeds at once); `api/VerificationTimeoutController.java:25-56` (timeout commented out); `VerificationReviewService.java:856-980` (reject keeps PENDING); `src/main/resources/application.yml:106-117`.
- TAS copy: `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/OtpServiceImpl.java:219-263`; `InboundEventProcessingServiceImpl.java:1051-1083`.
- Refund-status reply: `booking-service-java/src/main/java/com/wiom/service/impl/BookingWorkflowStateService.java:46-49, 244-254`; `config/workflow/BookingStateIntentWorkflowMapping.java:106-128`; `service/workflow/impl/CancelRefundVariableBuilder.java:30-45`; regress `BookingService.java:2673-2687`, `QueueConsumerService.java:851-880`.
- Two cancel routines: `controller/bookingV2/BookingControllerV2.java:311`; `CancelBookingService.java`; `BookingService.java:1605`.
- Cap guards: `BookingLifecycleService.java:700-711`.
- Call-request cancel button: `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/CallRequestScreen.kt:136-167`; `ChatNavGraph.kt:1233-1241`.
- Breach re-pick: `BookingStateIntentWorkflowMapping.java:216-239, 258-264`; `ChatViewModel.kt:1984-1988`; `SlotController.java:58-90`.
- CSP proposal ignored on live bookings: `SlotService.java:798-865`.

## Fix pass 4 (2026-10-09)

- Quality OS counting: `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/domain/service/InstallAttributionService.java:33-58`; `application/impl/InboundEventProcessingServiceImpl.java:620-645`; `src/main/resources/db/migration/V41__ref_install_attributable_reasons.sql:23-33`; timeout exit row `csp-demand-allocation-service/.../domain/model/CspExitType.java:34`; upstream cancel excluded `csp-quality-service/.../domain/model/InstallTerminalState.java:30-35`.
- Feed source: `csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:115-122, 354-382`; `csp-gateway-service/src/main/resources/application.yml:352-360`.
- Task-cancelled senders and flag: `CandidateWorkflowServiceImpl.java:1840, 2016, 2300-2320, 2490`; `BookingInstallationEventBridge.java:340-357`; `csp-connection-lifecycle-service/.../InternalConnectionQueryController.java:62`.
- Push overlays: `wiom-csp-app/app/src/main/java/com/wiom/csp/MainActivity.kt:799-869`; countdown `home_labels_hi_en.json:1786-1792`.
- Wi-Fi credentials: `booking-service-java/src/main/java/com/wiom/service/impl/CreateSignalService.java:64-149`; `AccountService.java:89-127`; `CreatePlanService.java:66-83, 246, 307`; TAS `StepSubmissionServiceImpl.java:278-309`; `Technician-App/.../config/WifiHelper.kt:288-303`; speed test on the Netbox `Technician-App/.../config/SshSpeedTestRunner.kt:9`.
- Auto-verify arming: `CreateSignalService.java:76-87, 133-141`; `QueueConsumerService.java:141`; `BookingService.java:2429`; `CreatePlanService.java:340-365`.
- After-install chat: `CustomerApp-KOTLIN/app/.../AppViewModel.kt:335`; `ChatViewModel.kt:272, 516, 621, 705-712, 1143-1178, 2287-2400`; `booking-service-java/.../config/workflow/CustomerStateIntentWorkflowMapping.java:55, 76, 98`; `service/complaint/impl/ComplaintGateOrchestrationService.java`; `service/workflow/CustomerWorkflowRoutingService.java:173, 213-256`.
- Welcome events: `customer-java/src/main/java/com/wiom/service/processor/CustomerEventT3Processor.java:81-87`; `CustomerEventT25Processor.java:57`; `CustomerEventT7Processor.java:115`; `ivr-service/.../CustomerInstallationUpdateListener.java:52`.

## Fix pass 5 (2026-10-09)

- Date split: `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:38-45, 268-309`; `.../application/impl/InboundEventProcessingServiceImpl.java:672-677, 767-812`; `booking-service-java/src/main/java/com/wiom/service/impl/SlotConfirmationHandler.java:60-100, 210-236, 372-397`.
- Refund Requests: `wiom-hub/src/containers/cx-module/refund-requests/RefundRequests.tsx:53-62, 196-200`; `RefundRequestsTable.tsx:35-77`; `RefundRequestsFilters.tsx:73`; `customer-java/src/main/java/com/wiom/service/impl/PlanRefundService.java:146-151, 255-268, 286-306, 339-388, 553-563, 605-617, 908-932`; `PlanAndBilling.tsx:207-232, 800-826`.
- Live address read: `csp-tas-service/.../install/application/impl/InstallCandidateDetailQueryServiceImpl.java:55-104, 176, 218-230`; `CandidateWorkflowServiceImpl.java:365`; `Technician-App/core/network/.../HomeApiService.kt:94-145`.
- First versus changed Technician message: `booking-service-java/.../BookingLifecycleService.java:429-474`.
- Newest connection: `csp-connection-lifecycle-service/.../api/InternalConnectionQueryController.java:89-99`.
- Correction debt: `CompensationEventProcessingServiceImpl.java:102-123, 177-178`.
- Exit deactivation: `csp-connection-lifecycle-service/.../domain/service/ConnectionStateMachine.java:19-36`; `InboundEventProcessingServiceImpl.java:817`.
- Welcome offer redemption: `booking-service-java/.../BookingService.java:850-852`; `WelcomeOfferRewardService.java:73-95`.
- Extra internet days scope: `SdPaymentService.java:45-56, 177-180`; `CreatePlanService.java:94-124`.
