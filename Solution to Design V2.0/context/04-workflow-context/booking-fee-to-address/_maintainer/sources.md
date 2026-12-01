# Booking fee to address · Sources

**As of:** 2026-10-09. Snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/` (booking-service-java@0d7b57e63,
CustomerApp-KOTLIN@57883948b, csp-os-yaml@15ca74fcf, wiom-hub@3b7a4ec84, customer-java@609ac097e,
polygon@fafe8370f, payments-service@6fdd43387, message-orchestrator-service@630c1cad1, msg-intent-classifier@bb3ae6247).
`BS/` = `booking-service-java/src/main/java/com/wiom/`; `APP/` = `CustomerApp-KOTLIN/`; `CL/` =
`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/`; `TAS/` =
`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/`.

"Read by the author" marks lines the author opened in this pass. Helper pointer notes are in `notes/`; every claim
below was opened by the author unless marked "(helper pointer, opened)" where the author opened the cited lines
after the helper pointed to them.

## Lifecycle field definitions (read by the author)

| Lifecycle | Field and values |
|---|---|
| Booking status | `status`; `BS/domain/constants/ApplicationConstants.java:49-84` (`LeadStatus`, 30 values) |
| Booking payment status | `paymentStatus`; `BS/domain/enums/LeadPaymentStatus.java:6-14` |
| Customer booking state | `lifecycle_state`; `BS/domain/enums/BookingLifecycleState.java:12-57`; terminal `:60-64`; WORK_UNDER_WAY has no writer (grep `WORK_UNDER_WAY` in `BS/`: enum and checks only); SLOT_CONFIRMED_AWAITING_TECHNICIAN written only at `BS/service/impl/BookingLifecycleService.java:404`, reached only when `onInstallFailure(mobile, false)`, and its only caller passes `true` (`BS/service/impl/QueueConsumerService.java:1351`); CANCELLED_REFUNDED has no writer |
| Booking refund timer | `booking_state`; values `BS/domain/enums/BookingRefundTriggerStates.java:12-139`; writer `BS/service/impl/EventSchedulerService.java:263-304`; retired handler `BS/service/impl/RefundService.java:306-310` |
| Cancel call request | `call_status` default `REQUESTED`; `BS/domain/entity/sql/postgres/CancelBookingCallRequestEntity.java:17-45`; no reader (helper pointer, opened: `BS/repository/postgres/CancelBookingCallRequestRepository.java:12`) |
| Connection | `CL/domain/model/ConnectionState` (same lifecycle as netbox-recovery); request intake `CL/application/impl/InboundEventProcessingServiceImpl.java:68-233`; user cancellation `:987-1126`; request expiry `:934-982` |

## Booking status transitions

| Transition | Code |
|---|---|
| NO_STATUS → VERIFIED (payment), skip rules | `BS/service/impl/QueueConsumerService.java:358-415` (skip `:372-386`); dispatch `:91-101, 236-280`; handler order `:306-348` |
| VERIFIED → CUSTOMER_SLOT_CONFIRMED at payment | `QueueConsumerService.java:493-534`; group set `BS/domain/enums/BookingGroupName.java:160-164` |
| SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED (I groups parked) | `QueueConsumerService.java:541-575` |
| Date accept writes (CUSTOMER_SLOT_CONFIRMED or SLOT_CONFIRMED_RECHARGE_PENDING) | `BS/service/impl/SlotConfirmationHandler.java:60-265`; defer branch `:119-198`; immediate branch `:199-254`; route `BS/controller/SlotController.java:71-92` (no payment check) |
| ADDRESS_PENDING on naming | `BS/service/impl/BookingService.java:1128-1131` |
| G2_TRIGGERED, legacy save | `BS/service/impl/AddressService.java:922-1057` (`shouldTriggerG2` `:941-955`), `:1059-1094` |
| G2_TRIGGERED, location-change route (no status check, no request) | `AddressService.java:529-577, 744-776, 795-805`; routes `BS/controller/AddressController.java:68-78`, `BS/controller/bookingV2/AddressControllerV2.java:46-59` |
| BOOKING_CANCELLED / UNSERVICEABLE_V2, customer cancel | `BS/service/impl/CancelBookingService.java:57-244`; route `BS/controller/bookingV2/BookingControllerV2.java:305-316` |
| BOOKING_CANCELLED / UNSERVICEABLE_V2, shared cancel | `BS/service/impl/BookingService.java:1605-1846` (status `:1823-1846`) |
| Callers of the shared cancel | `QueueConsumerService.java:798-832` (mark-unserviceable, mark-cancel); `BS/service/impl/LifecycleCancellationHandler.java:22-27`; `BookingLifecycleService.java:184-194` (day 5), `:511-519` (closure), `:737-745` (cap); `BS/service/impl/RefundService.java:204-245, 337-379` (older 14-day entry); `BS/service/impl/ConnectionDeactivatedService.java:39-101` (request expiry); `BS/controller/BookingController.java:363-375` (open route) |
| Any status via the status route | `BS/controller/BookingController.java:470-474`; `BookingService.java:1946-1997` |

## Handler × state tables

**Booking-payment handler × Booking status** (`QueueConsumerService.java:372-386, 493-575`):

| Booking status on arrival | Group | Result |
|---|---|---|
| any below CUSTOMER_SLOT_AUTO_CONFIRMED, or any value for a group outside I and J | any | VERIFIED written (cancelled values included) |
| CUSTOMER_SLOT_AUTO_CONFIRMED or higher | I and J groups | VERIFIED skipped |
| SLOT_CONFIRMED_RECHARGE_PENDING | I, I1, I3 | VERIFIED skipped; then CUSTOMER_SLOT_CONFIRMED |
| any | G, J2, J3, J4, J4N, J4R, J5, J5N, J5R | CUSTOMER_SLOT_CONFIRMED written after, no check |
| any | all | paymentStatus BOOKING_AMOUNT_VERIFIED written (refund values included, `:388`) |

**Date accept × Booking status and payment** (`SlotConfirmationHandler.java:114-123, 199-201`): no status read
except the slot; live J groups and paid I groups → CUSTOMER_SLOT_CONFIRMED from any value;
G, J2 and unpaid I groups → SLOT_CONFIRMED_RECHARGE_PENDING from any value. Payment status is read only to
decide the I groups' branch.

**Request trigger × Booking status** (`AddressService.java:1120-1180`): fires only from CUSTOMER_SLOT_CONFIRMED or
CX_CONFIRMED_BUT_SLOT_BREACHED, I and J groups, street, coordinates, latch empty; payment status never read.
Callers: `QueueConsumerService.java:532, 556`; `SlotConfirmationHandler.java:252`; `AddressService.java:114, 343, 978`.

**Customer cancel × Booking status** (`CancelBookingService.java:57-101`): no status read; branch on
`isServiceableAtG2 == false` only.

**Shared cancel × Booking status** (`BookingService.java:1605-1646`): no status read.

**Timers × Booking status and Customer booking state:** day 5 needs PAID_NOT_CONFIRMED, status ≥ 0, status < 50
(`BookingLifecycleService.java:149-217`); cap needs non-final state, status ≥ 0, status < 50
(`:692-765`; deferral on WORK_UNDER_WAY `:726-735`); closure same (`:480-535`); older 14-day entry needs payment
status ≥ 0, not installed by marker, status < 50 (`RefundService.java:204-291`; `BS/domain/entity/dynamodb/MBooking.java:717-719`);
request-expiry handler needs payment status ≥ 0 and marker not VERIFY_HAPPY_CODE (`ConnectionDeactivatedService.java:63-74, 111-122`).

**Refund results × Booking payment status** (`QueueConsumerService.java:851-915`; `BookingService.java:2674-2733`):
no check on the current value; transaction must match booking, re-booking or deposit transaction (`:868-889`).

**User cancellation × Connection state** (`CL/application/impl/InboundEventProcessingServiceImpl.java:987-1126`):
PENDING_INSTALL → PENDING_DEACTIVATION; REQUESTED → DEACTIVATED; any other state refused by guard (`:1079`);
newest connection taken when none named (`:1003-1011`).

## Customer booking state transitions

| Transition | Code |
|---|---|
| (new) → PAID_NOT_CONFIRMED, no guard, timers | `BookingLifecycleService.java:77-101`; account needed `:1002-1008`; caller `QueueConsumerService.java:336-344` |
| → AWAITING_CSP_ACTION | `BookingLifecycleService.java:106-140`; callers `AddressService.java:1088, 1170` |
| → CANCELLED_REFUND_INITIATED | `BookingLifecycleService.java:197-200` (day 5), `:522-525` (closure), `:748-751` (cap); closure callers `QueueConsumerService.java:1332-1372` |

## Booking payment status transitions

| Transition | Code |
|---|---|
| → BOOKING_AMOUNT_VERIFIED (payment) | `QueueConsumerService.java:388` |
| → BOOKING_AMOUNT_VERIFIED (zero-fee create) | `BS/service/impl/CreateBookingService.java:169-222`; app flag `APP/feature/booking/src/main/java/com/wiom/feature/booking/viewmodel/BookingViewModel.kt:1316`, meaning `:86-95` |
| → BOOKING_AMOUNT_PENDING (create) | `CreateBookingService.java:382-392`; `BS/service/impl/BookingServiceV2.java:135-146` |
| → COMPLETED_REFUND (customer cancel) | `CancelBookingService.java:239-244` |
| → INITIATED_REFUND, → COMPLETED_REFUND | `BookingService.java:2674-2733`; keys `BS/domain/enums/BookingQueueKey.java:12-13`; dropped `REFUND_STARTED` (`QueueConsumerService.java:211-232`) |

## Refund legs and rules

- Full-refund rule, service charge, refund amount: `BookingService.java:1617-1656`; config default `BS/config/booking/BookingConfiguration.java:106` (helper pointer, opened).
- Legs: booking fee `BookingService.java:1684-1732`; installation `:1735-1752`; deposit `:1755-1771`; customer cancel `CancelBookingService.java:318-379`.
- Deposit refund amount written: `BookingService.java:1831-1833`; `CancelBookingService.java:196-200`.
- Queue `payment.fifo`: `BS/service/impl/QueueProducerService.java:279-280` (helper pointer, opened); consumer not in the snapshot.
- Group H made-up transaction: `BS/service/impl/SdPaymentService.java:103-112`.
- First plan carries the booking transaction: `BS/service/impl/CreatePlanService.java:328-340` (helper pointer, opened).
- payments-service refund route unused: `payments-service/src/main/java/com/wiom/payments/adapter/rest/controller/RefundController.java:25-54` (helper pointer, opened).

## Connection

- Intake: `CL/api/InboundEventController.java:28-46` (permission commented out); `CL/application/impl/InboundEventProcessingServiceImpl.java:68-233` (zone `:106-107`, open-connection reuse `:90-99`).
- Request expiry: `CL/infrastructure/scheduling/ConnectionTimeoutScheduler.java:79, 144`; default `CL/infrastructure/config/ConnectionLifecycleParameters.java:24`; handler `InboundEventProcessingServiceImpl.java:934-982`.
- Closures only explicit: `CL/infrastructure/messaging/rabbit/BookingDeactivationEventBridge.java` (class comment and listener); routing-failure closure leaves REQUESTED: `InboundEventProcessingServiceImpl.java:1614-1671`.
- Sender: `BS/service/impl/CspConnectionService.java:36-91` (fire-and-forget); request content `AddressService.java:1200-1291`; plan constant `ApplicationConstants.java:11-14` (helper pointer, opened).

## Customer app

- Group assignment: `APP/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt:38-133, 200-261, 349-447`; remote config default `APP/core/data/src/main/java/com/wiom/core/data/config/AppRemoteConfig.kt:45-59`.
- J3 pays the recharge: `APP/feature/booking/src/main/java/com/wiom/feature/booking/navigation/SduiBookingActions.kt:248-264, 1371-1385`; J4N, J4R, J5N and J5R charge the fee `:200-202, 231-246`.
- Payment screens: `APP/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentProcessingScreen.kt:45-93`; `navigation/BookingNavGraph.kt:4341-4447` (pending → failed; success title `:4417-4424`; date page hand-off `:4425-4440`); strings (helper pointer, opened) `strings/BookingStrings.kt:374-384, 585-596, 872-883`.
- Checkout strings: `APP/feature/booking/src/main/java/com/wiom/feature/booking/strings/PayAtInstallCheckoutStrings.kt:97-100, 125-128`.
- Date page: `SduiBookingActions.kt:884-1044`; dates `BS/service/impl/SlotService.java:669-757`; `BS/util/SlotUtil.java:31-73`; config `booking-service-java/src/main/resources/booking-configuration.yml:50-54`; accept `SlotService.java:883-929`.
- TAS parking: `TAS/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:268-309, 359-363`.
- Address pages: `APP/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:1815-1832, 2705-2786, 2973-3031, 3150-3220`; landmark required `ui/LandmarkScreen.kt:118`.
- Banner: `ChatViewModel.kt:1273-1335`; labels `ui/ChatScreen.kt:776-786`.
- Cancel: `ui/CancelBookingReasonScreen.kt:96-187`; strings `strings/ChatStrings.kt:205-259` (Hindi), `:323-377` (English); `ChatViewModel.kt:3054-3131`.
- Messages after the address: `AddressService.java:982-1055`.

## Wiom Hub

- Booking search: `wiom-hub/src/containers/user-search/booking-search/BookingSearch.tsx:102-153`; `containers/user-search/customer/customerhelper.ts:57-86, 242-305`.
- Refund Requests and plan refunds: helper pointers in `notes/cancel-and-refund.md` §8, opened: `wiom-hub/src/constants/Menus.tsx:447-455`; `customer-java/src/main/java/com/wiom/service/impl/PlanRefundService.java:146-152, 541-622, 908-933`; `wiom-hub/src/containers/user-search/customer/customer-detail/PlanAndBilling.tsx:800-829`.
- Fee and refund configs: rows in `interfaces/wiom-hub.md`.

## Polygon fee resolution

`polygon/src/main/java/com/wiom/polygon/polygon_service/services/bookingfee/BookingFeeResolutionService.java:272-281, 345-426`; `constants/BookingFeeConstants.java:17-30` (helper pointer, opened).

## Diagrams

Every message in the step sequence diagrams maps to the transition rows above; the systems map's edges map to:
payment `BookingRepository.kt:1037-1064`; booking-payment message `QueueConsumerService.java:236-280`; dates and
accept `SlotController.java:39-92`; address `AddressControllerV2.java:27-59`; cancel `BookingControllerV2.java:305-316`;
call request `BookingControllerV2.java:343-350`; messages `BS/service/impl/MessageOrchestratorService.java:26-102`;
offer credit `QueueConsumerService.java:332`; Genie `BS/service/impl/G1PromiseService.java:203-253`; account
`AddressService.java:1297-1314`; slot confirmed `SlotConfirmationHandler.java:372-397`; request and cancellation
`CspConnectionService.java`; zone `CL/infrastructure/adapter/HttpCapacityCoverageAdapter.java:49-80`; connection
requested `InboundEventProcessingServiceImpl.java:219-227`; closures `QueueConsumerService.java:1332-1372`,
`ConnectionDeactivatedService.java:39-101`; refunds `BookingService.java:1684-1771`, results
`QueueConsumerService.java:851-915`; Hub calls `wiom-hub/src/api/booking.ts:25-37, 137-141`, `api/bookingFee.ts`,
`api/refund.ts`; plan refunds `PlanRefundService.java:908-933`.

## Fix pass 1 (2026-10-10): code read per lead

| Lead | Claim and code read (both sides) |
|---|---|
| 1 (fixed, ISS-BOOKING-76) | Record per account and never reset: `BS/service/impl/BookingLifecycleService.java:77-101, 106-140, 937-947, 973-979`; `BS/repository/postgres/BookingLifecycleRepository.java:26-43, 53-54, 101-103` (delete has no caller); cancels keep the account: `BS/service/impl/BookingService.java:1823-1846`, `BS/service/impl/CancelBookingService.java:246-257`; re-booking on the same row: `BS/service/impl/QueueConsumerService.java:390-397`; scheduler: `BS/service/impl/LifecycleEventScheduler.java:35-67`, `BS/service/impl/SchedulerService.java:17-29`, `BS/service/impl/EventBridgeSchedulerService.java:33-108` (one-time `at()`, rethrows; past time behaviour outside the code); account per mobile from the user registry: `BS/service/impl/CreateBookingService.java:90-108, 277-284`, `BS/service/impl/UserRegWrapper.java:463-487` (registry outside the snapshot); carried flags `BookingLifecycleService.java:119-121, 302, 541-548, 650-653, 673, 783, 833` |
| 2 (fixed, ISS-BOOKING-24 widened) | Handler order `QueueConsumerService.java:306-345`; status kept `:372-386`; re-publish and trigger `:493-534, 541-560`; I-group hold before payment `BS/service/impl/SlotConfirmationHandler.java:114-125`; flags only `BookingLifecycleService.java:541-562` (callers `QueueConsumerService.java:950, 1097-1103`); auto-close guards `:149-200`; app moves on before the server `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentProcessingScreen.kt:62-93` |
| 3 (fixed, seam) | `wiom-hub/src/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:148-166, 200-260, 332-345`; event map writer `QueueConsumerService.java:1196-1230`; EventBridge path `BS/controller/EventExecutionController.java:103-148`, `BS/dao/dynamodb/RefundBookingEntryDao.java:17-40`; cancel clears the event map `BookingService.java:1838` |
| 4 (fixed) | Writers of `booking_state`: `QueueConsumerService.java:427, 944, 967, 1087`; `BS/controller/bookingV2/AddressControllerV2.java:31, 40`; `BS/controller/BookingController.java:346`; `BS/service/impl/SlotService.java:894`; `BS/service/impl/EventSchedulerService.java:263-304` |
| 5 (fixed: conflict recorded) | Owner ruling in the author prompt; code `QueueConsumerService.java:438-474` (plan in extra data sets the fee to the amount); `BS/service/impl/CreatePlanService.java:328-340`; app `SduiBookingActions.kt:1371-1385` |
| 6 (fixed) | `BS/service/impl/RefundService.java:204-291` (re-arm once with metadata), `:337-379` (second firing cancels unless installed or signal) |
| 7 (fixed) | `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:338-342`; `.../install/application/impl/ParkedBookingSlotConfirmationRetryJob.java:71, 108, 167-173`; task creation reads the booking's date `.../install/application/impl/CandidateWorkflowServiceImpl.java:630-700` |
| 8 (fixed) | `BS/util/GroupWorkflowNameResolver.java:70-75`; `QueueConsumerService.java:500-510` |
| 9 (partly) | `BS/config/workflow/BookingStateIntentWorkflowMapping.java:36, 132, 157, 183, 218, 243, 257, 283, 313, 339, 360, 383, 409` (no edit-address entry for ROHIT_ARRIVED and later); button mode is template content |
| 10 (fixed) | TAS final task-cancelled `QueueConsumerService.java:1332-1352`; Connection Lifecycle OS guard `CL/application/impl/InboundEventProcessingServiceImpl.java:1079`; expiry `:934-982`; routing failure leaves REQUESTED `:1614-1671` |
| 11 (fixed) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/CancelBookingReasonScreen.kt:96-113`; `BS/service/impl/PartnerDelayedService.java:250-256` |
| 12 (fixed, ISS-BOOKING-77) | `BookingService.java:1632-1656, 1684-1700`; zero-fee create `CreateBookingService.java:211-222`; `polygon/.../constants/BookingFeeConstants.java:25` |
| 13 (fixed) | Timer values now only in `02-lifecycles.md` Clocks; date window only in step 2 §3; full-refund rule only in step 5 §3; fee-promise contradiction only in step 5 §3 |
| 14 (fixed) | `BS/service/impl/BookingService.java:1128-1131` |

## Fix pass 2 (2026-10-10)

| Lead | Code read |
|---|---|
| L1 (fixed) | Writers `BS/service/impl/BookingService.java:1834-1835` (shared cancel), `BS/service/impl/CancelBookingService.java:233-244` (customer cancel); reasons `BookingLifecycleService.java:190, 515, 741`, `RefundService.java:241, 371`, `ConnectionDeactivatedService.java:93`, `QueueConsumerService.java:798-832`; analytics `BookingService.java:1658-1669`, `CancelBookingService.java:276-287`; reader `wiom-hub/src/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:202, 288-289` (cancel time only for −10 and −9); no Hub reader of the reason (grep `cancelReason` in `wiom-hub/src/containers`: none) |
| L2 (fixed) | Breach armed at the date pick `BS/service/impl/SlotService.java:900-916`; dispatch `BS/service/impl/EventExecutionService.java:89-95`; handler `BS/service/impl/PartnerDelayedService.java:150-204`; check-ins armed at the request whatever the answer `BookingLifecycleService.java:106-140`, fired `:767-870`; latch `AddressService.java:1137-1165` |
| R3, R4, R5 | Owner rulings applied; J2 behaviour `BS/domain/enums/BookingGroupName.java:160-164`, `QueueConsumerService.java:493-534`, `SlotConfirmationHandler.java:119-198` |

## Fix pass 3 (2026-10-10)

| Lead | Code read |
|---|---|
| L1 (fixed) | Writer: `booking-service-java/src/main/java/com/wiom/service/impl/AddressService.java:529-577, 764-776` (no CSP-side signal). Reader: `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/InstallCandidateDetailQueryServiceImpl.java:45-104, 216-236` (booking fetched by account on every detail open, live address fields and pin); CSP app mix `wiom-csp-app/.../CachingTaskRepository.kt:2415-2456` (street number and locality from the creation copy); Technician App `Technician-App/core/network/.../HomeApiService.kt:99-141` (address line from the creation copy, opened); connection zone and location at creation only `csp-connection-lifecycle-service/.../InboundEventProcessingServiceImpl.java:103-125` |

## Cross-folder fix pass (2026-10-15)

- Core §8 Out · netbox-recovery and step 5 §5: the cancel after acceptance `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1026-1076` (PENDING_INSTALL → PENDING_DEACTIVATION, publishes *deactivation started*); receiver `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:46-66` (no DEPLOYED Netbox: logged, no recovery). Other side: netbox-recovery `00-core.md` §8 "In · booking-fee-to-address".
