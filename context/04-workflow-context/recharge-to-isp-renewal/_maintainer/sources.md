# Recharge to ISP Renewal · Sources

**As of:** 2026-10-09. Code locations behind the folder's claims, states, transitions and diagram messages. Paths are
relative to the run snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/` (csp-os-yaml@15ca74fcf;
customer-java@609ac097e; booking-service-java@0d7b57e63; CustomerApp-KOTLIN@57883948b; wiom-csp-app@7c2a78e3f;
Technician-App@da3d45530; wiom-hub@3b7a4ec84; customer-offer-service@e8a302731; customer-profile-service@a4643b840;
payments-service@6fdd43387; csp-attention-framework-service@f6a317ffa; inventory-service@bc0b020c9;
tickets-service-net@abd00372c; installation@ddc5a2170).

Prefixes: `OS/` = `csp-os-yaml/services/`; `CJ/` = `customer-java/src/main/java/com/wiom/`; `CJR/` =
`customer-java/src/main/resources/`; `BS/` = `booking-service-java/src/main/java/com/wiom/`; `CAPP/` =
`CustomerApp-KOTLIN/`; `CSPA/` = `wiom-csp-app/`; `RV/` = `OS/csp-rv-service/src/main/java/io/wiom/csp/recharge_validator/`;
`TASR/` = `OS/csp-tas-service/src/main/java/io/wiom/csp/tas/recharge/`; `RA/` =
`OS/csp-recharge-automation-service/src/main/java/com/wiom/isp/`; `CAEO/` =
`OS/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/` (IEP = its
`application/impl/InboundEventProcessingServiceImpl.java`); `CL/` =
`OS/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/` (CLI = its
`application/impl/InboundEventProcessingServiceImpl.java`); `CRV/` =
`OS/csp-crv-service/src/main/java/io/wiom/csp/customer_recharge_validator/`; `COMP/` =
`OS/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/`; `GW/` =
`OS/csp-gateway-service/src/main/`.

## 02-lifecycles.md

### Customer status · customer backend
- Field and values: `CJ/entity/dynamodb/MCustomerEntity.java:49,255-262`; `CJ/model/WgStatus.java:8-14`.
- Writers: `CJ/service/impl/CoreCustomerService.java:1032-1052` (overwrite, any prior value); first fill `CJ/service/impl/CustomerService.java:530-541`, `CoreCustomerService.java:1056-1060`; raw copy `CJ/controller/MCustomerController.java:47-58`.
- DUE_ON: day-26 `CJ/service/processor/CustomerEventT26Processor.java:258` (schedules day-28 at :240); day-24 scheduling `CustomerEventT24Processor.java:64-117`.
- OVERDUE: `CustomerEventT28Processor.java:234` (schedules day-3 at :223).
- OVERDUE_INTEREST: day-7 `CustomerEventR7Processor.java:96` (day-11 at :78); day-3 schedules day-7 `CustomerEventR3Processor.java:85`; day-24 autopay branch schedules day-7 `CustomerEventT24Processor.java:89-96`.
- DISCONNECTED: day-23 `CustomerEventR23Processor.java:136`; nothing schedules day-18 or day-20 (search of every `scheduleEvent(` call).
- REMOVED: `CJ/service/impl/RouterPickupCompletionService.java:55-59`; `TicketService.java:300-310`.
- PAID never saved on recharge: `CJ/service/impl/InternetPlanProcessor.java:785,801-802`; merge keeps the old value `CoreCustomerService.java:1011`.
- INTERNET_STOPPED: no writer (search).

### Autopay mandate · customer backend
- Field and values: `CJ/entity/master/MandateInfoEntity.java:17,39-40`; `CJ/model/MandateStatus.java:9-15`; writes through `CJ/dao/master/MandateInfoDao.java:62-95`.
- (new) / REVOKED / EXPIRED → ACTIVE: `CJ/service/handler/CustomerFunctions.java:488-565` (:499-511, :1141).
- Open route: `CJ/controller/MandateController.java:52-80`.
- ACTIVE → REVOKED: `CJ/service/impl/TaskExecutionServiceV2.java:43-101`; callers `CustomerFunctions.java:447-464` (queued cancel on recharge), `:744-756` (gateway revoked or paused), `CJ/service/impl/ScheduledJobService.java:70-158,168-198` (customer stop), `RouterPickupCompletionService.java:53`, `TicketService.java:303`, `CustomerService.java:944-948`.
- ACTIVE → EXPIRED: `CustomerFunctions.java:757-767`; `CoreMandateService.java:380-410` has no caller.
- App opt-in always off: `CAPP/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/RenewalPaymentViewModel.kt:163`.

### Timeline event · customer backend
- Field and values: `CJ/entity/dynamodb/ScheduledEvent.java:107,122-150`; `CJ/enums/ScheduledEventStatus.java:7-10`; names `CJ/enums/TtlEventName.java:8-44`.
- (new)/INACTIVE → ACTIVE: `CJ/service/impl/EventSchedulerService.java:33-96` (:59, :91).
- ACTIVE → INACTIVE: `EventSchedulerService.java:107-111` with exclusions :47-51; called per slice `InternetPlanProcessor.java:631,719-721`; PayG invalidation `EventSchedulerService.java:152` via `CJ/controller/EventSchedulerController.java:40`; cancel-mandate delete `ScheduledJobService.java:208-285`.
- Executor route and skip rule: `CJ/controller/EventExecutionController.java:31-132` (:54-65).
- Schedule set per slice: `InternetPlanProcessor.java:651-667`; pre-expiry :1094-1111 (`CJ/util/Constants.java:26`, `RenewalPreExpiryEventProcessor.java:99-128`); expiry-eve :1134-1141; expiry :1117-1126; post-expiry :1147-1160 (`Constants.java:27-28`, `RenewalPostExpiryEventProcessor.java:95`); day-15 :865-876; day-24/day-18 :831-859; PayG :673-713 (`PaygRenewalNewUserEventProcessors.java:50-89`); plan-expiry analytics :609-611 then cancelled :631.

### Recharge refund request and payout · customer backend
- Values (text): `CJ/service/impl/PlanRefundService.java:49-54`.
- (new) → PENDING: `PlanRefundService.java:130-190` (`RefundByTransaction`), :79-128 (`RequestRefund`); route `CJ/controller/PlanRefundController.java:36-116`.
- PENDING → APPROVED and payout INITIATED: `PlanRefundService.java:339-394`; refund message :908-933.
- PENDING → REJECTED: `PlanRefundService.java:396-420`.
- INITIATED → SUCCESS on read: `PlanRefundService.java:735-760` (sync).
- Wiom Hub: `wiom-hub/src/api/refund.ts:104-185`; `wiom-hub/src/containers/user-search/customer/customer-detail/PlanAndBilling.tsx:667-668,809-827`; menu `wiom-hub/src/constants/Menus.tsx:447-456`.
- Refund-started reply key not handled: handler list `CJ/service/handler/CustomerSqsHandler.java:56-142`.

### Reward · customer offer service
- Values: `customer-offer-service/src/main/java/com/wiom/offer/domain/model/AccountRewardStatus.java`; credit types `RewardCreditType.java`.
- (new) → CREDITED and automatic redeem: `customer-offer-service/src/main/java/com/wiom/offer/application/AccountRewardServiceImpl.java:54-106`.
- CREDITED → REDEEMED: :109-127 (booking), :201-230 (customer), apply :160-178 (reward plan via customer backend).
- Expiry and recovery jobs commented out: `customer-offer-service/src/main/java/com/wiom/offer/infrastructure/scheduling/ExpiryJob.java:21`, `RecoveryJob.java:40`.
- Customer backend offer call: `CJ/service/handler/CustomerFunctions.java:274-339`; reward plan route `CJ/controller/InternetActivationController.java:74`, `CJ/service/impl/InternetActivationService.java:87-148`.

### Customer security deposit order
- Close on every slice: `CJ/service/impl/InternetPlanProcessor.java:593-598` → `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/controller/SecurityDepositController.java:146-163`. States as in netbox-recovery's sources.

### Customer access and Connection copy · Customer Access Entitlement OS
- Field: `OS/csp-customer-access-service/src/main/resources/db/migration/V4__create_customer_access_states_table.sql:9,13,22-23`; values `OS/shared-libs/csp-event-contracts/.../enums/CaeoState.java:3-8`; machine `CAEO/domain/service/CaeoStateMachine.java:13-30`.
- (new) → CAEO_STATE_BLOCKED: IEP:83-109. Early recharge dropped: IEP:461-463.
- BLOCKED → ENABLED on recharge: IEP:559-576; on activation (no expired window obligation): IEP:194-234.
- BLOCKED_BY_SUPPLY → ENABLED on activation: IEP:114-145; on recharge: IEP:546-558; rescue ACTIVE: IEP:337-361.
- BLOCKED_BY_SUPPLY → BLOCKED: IEP:146-162.
- ENABLED, BLOCKED → BLOCKED_BY_SUPPLY on pause: IEP:240-279; rescue PAUSED: IEP:375-410; on recharge while paused: IEP:511-543.
- Bulk route: IEP:840-900; `CAEO/api/AdminObligationController.java:29-30`.
- ENABLED → BLOCKED on expiry: IEP:625-681; guard `CAEO/domain/service/CaeoGuards.java:22-28`; early return IEP:660-665; access cut-off delay `OS/csp-customer-access-service/src/main/resources/application.yml:113`, `CAEO/infrastructure/config/CaeoParameters.java:21`.
- Reversal: IEP:687-740; no caller (search).
- → CLOSED: IEP:417-449.
- No-state-change paths: refresh IEP:498-509; rescue intent IEP:480-491; ISP renewal activation resolves IEP:167-173; resume resolves IEP:177-190; staleness IEP:469-474; fail-open drop IEP:587-591,515-516.
- Block and enable signals unsubscribed: `CAEO/infrastructure/messaging/EventSender.java:19-71`; `HttpRoutingPublisher.java:38-39`; producers `application.yml:68-78`.
- Connection copy: `V9__add_cl_state_column.sql:5-6`; writes IEP:95,119,341 (ACTIVE), :264,377,883 (PAUSED), :305 (PENDING_DEACTIVATION), :440 (DEACTIVATED).

### Supply obligation · Customer Access Entitlement OS
- Table and values: `OS/csp-customer-access-service/src/main/resources/db/migration/V8__create_supply_recharge_obligations_table.sql:6-22`; `CAEO/domain/model/ObligationStatus.java:3-7`, `ObligationReason.java:3-6`, `ResolutionReason.java:3-7`.
- Proactive create: IEP:746-807. Reactive create IEP:922-941; escalate IEP:911-921. Resolve/dissolve IEP:955-966.

### Connection · Connection Lifecycle OS
- Field and values: `OS/csp-connection-lifecycle-service/src/main/resources/db/migration/V001__create_connections_table.sql:29-31`; `CL/domain/model/ConnectionState.java:3-10`.
- PENDING_INSTALL → ACTIVE: CLI:296-406.
- ACTIVE → PAUSED: CLI:530-608 (stale guard, pause reason :587).
- PAUSED → ACTIVE and ACTIVE window update: CLI:614-705; source guard `CL/domain/service/ConnectionGuards.java:81-85`.
- → PENDING_DEACTIVATION (lapse): CLI:707-; request from `CJ/service/impl/RouterPickupService.java:160-176`.
- Rescue: CLI:1279-1365; gate `ConnectionGuards.java:29-30,173-187`.
- Pause timer removed: `CL/infrastructure/scheduling/ConnectionTimeoutScheduler.java:96-114`; handler CLI:1183-1215.
- Window copy: `V009` migration; CLI:635-640,672-676.

### Netbox custody
- Rescue only; see netbox-recovery sources. Trigger `CL_CONNECTION_RESCUED` subscription `OS/csp-asset-custody-service/src/main/resources/application.yml:153`.

### Install verification and Proof review · recharge automation
- Values: `RA/verification/domain/enums/VerificationStatus.java`, `ReviewState.java`, `VerificationTrack.java`; tables `OS/csp-recharge-automation-service/src/main/resources/db/migration/V3__create_install_verifications.sql`, `V4__create_verification_reviews.sql`, payouts `V7__add_payout_amount_to_install_verifications.sql`, list `V8__create_verification_enabled_csps.sql`.
- (new) → PENDING / SKIPPED: `RA/verification/application/VerificationOrchestratorService.java:48-170` (decision :70-103; validity :123-127; seed when skipped :160-163; no timeout :165-167).
- RELEASED_UNVERIFIED: `VerificationOrchestratorService.java:174-198`; route commented out `RA/verification/api/VerificationTimeoutController.java:25-58`.
- Proof submit, supersede: `RA/verification/application/VerificationProofService.java:70-120`.
- Confirm, auto-confirm, fault, pass, admin approve/reject: `RA/verification/application/VerificationReviewService.java:481-517,521-550,657-668,857-889,891-911,913-946,948-980`; seed window :1115-1135.
- Autonomous off by default: `OS/csp-recharge-automation-service/src/main/resources/application.yml:130-132`; config :106-117.
- TAS request at the task completion handshake and the direct seed: `OS/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/OtpServiceImpl.java:220-262`; switch `OS/csp-tas-service/src/main/resources/application.yml:418`.
- Wiom Hub: `wiom-hub/src/constants/Menus.tsx:408-446`; `wiom-hub/src/api/verificationReview.ts:154-197`; dialog `wiom-hub/src/containers/isp-verification/review-detail/ReviewActionDialog.tsx:22-86`; permissions `wiom-hub/src/constants/appPermissions.ts:683-700`.

### Dominance choice · Renewal Validator
- Field: `OS/csp-rv-service/src/main/resources/db/migration/V5__add_dominance_consent_and_config.sql:6-14`; `V6__hub_dominance_optin.sql`.
- Writers: `RV/application/impl/DominanceConsentServiceImpl.java:42-92`; `RV/application/impl/HubEnrolmentServiceImpl.java:131-206`; seed V5 :18-41.
- Plan resolution: `RV/domain/service/PilotTermsResolver.java:33-69`; `RV/infrastructure/config/PilotEnrollmentConfig.java` has no reader.

### ISP renewal task, payout claim and badge · TAS
- Table and checks: `OS/csp-tas-service/src/main/resources/db/migration/V027__create_recharge_execution_candidates.sql:3-55`; `V034__create_recharge_enum_reference_tables.sql`; `V039__recharge_add_commission_columns.sql`; `V066__recharge_add_renewal_execution_columns.sql`; enums `TASR/domain/model/CandidateState.java`, `CommissionStatus.java`; machine `TASR/domain/service/RechargeStateMachine.java:53-72`.
- (new) → ACTION_REQUIRED: `TASR/application/impl/InboundEventProcessingServiceImpl.java:84-227` (CSP :89-91, suppression :94-95, repeat :99-107, deadline :160-171, window :172-173, timers left as to-do :224-226).
- → RESOLVED: same file :233-256; activation fallback :275-293. → CANCELLED handlers :299-399.
- Registration gap: `OS/csp-tas-service/src/main/resources/application.yml:286-302` (registered) vs :738-768 (`es-recharge.registry-service`, unregistered); `OS/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/RegistryAutoRegistrar.java:43`; `TASR/infrastructure/config/RechargeRegistryProperties.java:15`.
- Payout claim: IN_PROGRESS `TASR/application/impl/RenewalTriggerServiceImpl.java:43-100`; callback mapping `TASR/application/impl/RenewalCallbackServiceImpl.java:21-58`; DISBURSED `InboundEventProcessingServiceImpl.java:410-450`; CLAIMED never written (search).
- Badge: `TASR/domain/service/RechargeAttentionEngine.java:59-60`; `TASR/application/impl/TimerCallbackServiceImpl.java`; scheduler switch off by code default `OS/csp-tas-service/src/main/resources/application.yml:536`.
- Migration insert: `TASR/api/RechargeMigrationService.java`.
- Push roles: `OS/csp-notification-service/src/main/resources/application.yml:74-76,224,234`.

### Portal run · recharge automation
- Field: `OS/csp-recharge-automation-service/src/main/resources/db/migration/V1__create_renewal_execution_tables.sql` (default PROCESSING); values `RA/model/enums/ExecutionStatus.java`; sub-status `RA/model/enums/ExecutionSubStatus.java:12-46`.
- Create: `RA/service/RenewalExecutionPersistenceService.java:55-71`; complete :97-133; executors write SUCCESS, FAILED, PARTNER_ACTION_REQUIRED, SYSTEM_ACTION_REQUIRED (counts by search of `ExecutionStatus.`); ISP renewal not required is SUCCESS `RA/service/RenewalOrchestrationService.java:137-159`.
- Login by portal id: `RA/service/CredentialResolutionService.java:77-85`; `RA/service/IspRenewalService.java:84-101`.
- Callback to TAS: `RA/service/TasCallbackService.java:17-33`.

### Legacy ISP renewal task · customer backend
- Values: `CJ/model/SupportTicket.java:41-49`; written `CJ/service/impl/UserService.java:327-339`; silent push :341-373; legacy resolver type mismatch `tickets-service-net/.../PaymentHandler.cs:356-362`.

### Advance-month ISP renewal · Compensation OS
- Values `COMP/domain/model/DominanceRechargeStatus.java`; create `COMP/application/impl/DominanceRechargeScheduler.java:52-87`; called `COMP/application/impl/CompensationEventProcessingServiceImpl.java:147-157`.

### Measures and clocks
- Plan rows and start: `CJ/service/impl/UserService.java:300-385`; `CJ/service/handler/CustomerFunctions.java:586-589`; `InternetPlanProcessor.java:207-209,512-539`.
- ISP renewal window record: `OS/csp-rv-service/src/main/resources/db/migration/V1__init_schema.sql:56-75`; `V2__add_plan_catalog_and_gate_columns.sql:9-25`; rates `V5:48-49`.
- Payout entry: `COMP/application/impl/CompensationEventProcessingServiceImpl.java:77-191`; base rate `OS/csp-compensation-service/src/main/resources/application.yml:159`; Bonus count :750-755.
- Autopay timing: `CJ/service/processor/CustomerEventT24Processor.java:89-96`; `InternetPlanProcessor.java:797-799`.
- Window approaching lead: `RV/infrastructure/config/RvParameters.java:30`; `OS/csp-rv-service/src/main/resources/application.yml:94-103`.
- Claim window offsets and shown payout: `OS/csp-tas-service/src/main/resources/application.yml` (`es-recharge.parameters`); countdown `TASR/infrastructure/config/RechargeParameters.java:49`.

## 01-actions.md

- Customer app hosts: `CAPP/core/network/src/main/java/com/wiom/core/network/AppConfig.kt:96,182-194`.
- Chat banner and mapping: `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt:303-314,769-801`; `.../viewmodel/ChatViewModel.kt:516-520,642-733,705-712,897-910`; server status `CJ/service/impl/CustomerServiceV2.java:1002-1145`.
- Chat buttons: `ChatViewModel.kt:2030-2127`; plan-page link `CAPP/feature/chat/.../navigation/ChatNavGraph.kt:184-227`; foreground pushes dropped `CAPP/app/src/main/java/com/wiom/app/WiomFirebaseMessagingService.kt:25-32`.
- Plans: `CAPP/core/network/.../CustomerProfileApiService.kt:15-18`; offers `CustomerOfferApiService.kt:65-68`; carousel `CAPP/feature/renewal/.../viewmodel/FreeTrialViewModel.kt:58-70`.
- Bill: `CAPP/feature/renewal/.../viewmodel/BillSummaryViewModel.kt:113-173,258-296,388-393,469-485`.
- Payment: `CAPP/core/network/.../PaymentApiService.kt:17-27`; `RenewalPaymentViewModel.kt:105-175,190-259,268-319,422-449`; screens `RenewalPaymentProcessingScreen.kt:49-81`, `RenewalPaymentPendingScreen.kt:48-66`, `RenewalJuspayPaymentScreen.kt:52-80`, `RenewalQrPaymentScreen.kt:64-90`; retry `RenewalNavGraph.kt:968-979`.
- Rewards: `MyRewardsViewModel.kt:141-170,222-243`.
- Autopay: `CAPP/core/network/.../CustomerApiService.kt:65-68,106-114`; `CAPP/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:395-407,446-452`; `CJ/controller/HomeController.java:167-179`; restart has no route (`CJ/service/impl/ScheduledJobService.java:208` only).
- History: `RenewalRepository.kt:262-269,558-591`.
- CSP app manual flow: `CSPA/feature/recharge/src/main/java/com/wiom/csp/feature/recharge/data/remote/RechargeApiService.kt:13-25`; `.../data/repository/RealRechargeRepository.kt:85-106`; `.../viewmodel/RechargeViewModel.kt:125-203`; success flag `CSPA/core/model/src/main/java/com/wiom/csp/core/model/recharge/RechargeModels.kt:100-106`; labels `CSPA/app/src/main/assets/recharge_labels_v1.0_hi_en.json`.
- CSP app automation: `CSPA/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/data/api/RechargeAutomationApiService.kt:65-142`; `.../ui/agentic/AgenticViewModel.kt:171-290`; `.../ui/agentic/RechargeAutomationInProgressScreen.kt:183-197,385-404`.
- Home fork: `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt:620-640,725-740,1058-1072`; flow setting `GW/java/in/wiom/gateway/domain/entity/CspAccount.java:134-139`, `GW/resources/db/migration/V25__add_renewal_flow_type_to_csp_account.sql`, feed `GW/java/in/wiom/gateway/feed/service/HomeFeedService.java:263,440-451,632-637`; drawer entry commented `CSPA/core/common/src/main/java/com/wiom/csp/core/common/composables/WiomDrawer.kt:127`; hub graph never navigated `CSPA/core/common/src/main/java/com/wiom/csp/core/common/navigation/AppRoutes.kt:54`.
- Connections groups: `GW/java/in/wiom/gateway/assurance/service/AssuranceStripFacadeService.java:75,367-378`.
- Installation ISP renewal proof: `CSPA/core/network/src/main/java/com/wiom/csp/core/network/service/InstallationApiService.kt:408-421`; labels `CSPA/app/src/main/assets/home_labels_hi_en.json` (`proof.*`).
- Technician App: `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/PaygSystemInfoScreen.kt:65-67,165-166`; `IspRechargeAudioScreen.kt:121-123`.
- Wiom Hub refund, plan setting, migration, removed pages: `wiom-hub/src/api/customer.ts:472-497,643-645`; `wiom-hub/src/routes/ExternalModuleRoutes.tsx:354-370`; `wiom-hub/src/constants/Menus.tsx:844-865,934-951`.

## Steps

### steps/01-first-plan-at-install.md
- Account and plan chain: `OS/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/BookingInstallationEventBridge.java:414-453,482-530`; `BS/service/impl/CreateAccountService.java:61-63,163-192,197-280`; `BS/service/impl/QueueConsumerService.java:132-139`; `BS/controller/bookingV2/InstallationsController.java:43-49`.
- First plan by group: `BS/service/impl/CreatePlanService.java:36-39,53-125,196-216,276-308,328-340`; groups `BS/domain/enums/BookingGroupName.java:9,78,185`; ungrouped `CJ/service/impl/InternetActivationService.java:172-197,306-332`; start now :252-255.
- Legacy first-recharge release: `CJ/service/impl/InternetPlanProcessor.java:963-995`.
- Install seed and confirmation: `RV/application/impl/RechargeValidationServiceImpl.java:177-250`; route `RV/api/RechargeWebhookController.java:82-88`; event subscriptions `OS/csp-rv-service/src/main/resources/application.yml:77-83`.
- Installation ISP Renewal Payout and pilot rate: `COMP/application/impl/CompensationEventProcessingServiceImpl.java:99-139`.

### steps/02-customer-recharge.md
- Intake: `CJ/service/listener/CustomerSqsListener.java:32-54`; `CJ/service/handler/CustomerSqsHandler.java:56-142`; `CJ/config/RabbitMQConsumerConfig.java:59-75`; `CJ/service/handler/UniversalMessageHandler.java:36-100`; base config `CJR/application.yml:55,114-115,192-196,258-260`.
- Handler: `CJ/service/handler/CustomerFunctions.java:72-266,341-464`; record close `CJ/service/impl/TaskExecutionService.java:521-539`.
- Post-activation: `CJ/service/impl/InternetPlanProcessor.java:100-352,566-645,882-912,1043-1051`; ISP coverage flag :262-297.
- Older app path: `CustomerFunctions.java:341-444`.

### steps/03-autopay.md
- `CJ/service/processor/AutopayPaymentProcessor.java:84-300`; results `CustomerFunctions.java:640-664`; `CJ/service/impl/TaskExecutionService.java:85-146,149-488`; autopay source refund `CustomerFunctions.java:185-197`; migration job `CJ/scheduler/ExpiredAutopayPaygMigrationJob.java:30-34`.

### steps/04-recharge-validated.md
- Bridge: `OS/csp-bridge-service/src/main/java/io/wiom/csp/csp_bridge_service/infrastructure/rabbitmq/PaymentConfirmedConsumer.java:24-62`; `OS/csp-bridge-service/src/main/resources/application.yml:52-56,88-94`.
- Validator: `CRV/api/CustomerRechargeWebhookController.java:23-41`; `CRV/application/impl/CustomerRechargeValidationServiceImpl.java:39-113`; `CRV/domain/service/CustomerRechargeGuards.java:21-56,94-103`; `OS/csp-crv-service/src/main/resources/db/migration/V1__init_schema.sql:36-62`.
- Renewal Validator refresh: `RV/application/impl/RechargeValidationServiceImpl.java:279-378`.
- Inventory: `inventory-service/src/main/resources/application.yml:190-195`.
- Gateway customer-recharge route: `GW/java/in/wiom/gateway/recharge/controller/CrvPaymentConfirmedController.java:12-45`.

### steps/05-expiry-grace-period-lapse.md
- Expiry poll: `CRV/application/impl/ExpiryPollServiceImpl.java:41-97`; public route `OS/csp-crv-service/src/main/resources/public-endpoints.yml:26-27`.
- Lapse check: `CJ/service/processor/CustomerEventR15Processor.java:50-91`; `CJ/service/impl/RouterPickupService.java:76-180`.
- Computed statuses: `CJ/service/impl/CoreCustomerService.java:72-480,2107-2290`; `CJ/service/impl/PlanService.java:426-480`; `CJ/service/impl/CustomerStateService.java:89-247`; grace period days `CJ/util/Constants.java:24-25`.
- Session service only at start: `CJ/service/impl/UserService.java:318-323`.

### steps/06-isp-renewal-task.md
- Sweeps: `RV/application/impl/RechargeSweepServiceImpl.java:47-138`; scheduler commented `RV/infrastructure/config/RechargeSweepScheduler.java:1-22`; public `OS/csp-rv-service/src/main/resources/public-endpoints.yml:26-30`; gateway `GW/java/in/wiom/gateway/recharge/controller/RechargeConfirmController.java:55-71`.
- UAF name mismatch: `csp-attention-framework-service/registry.py:11-12`; seeds `csp-attention-framework-service/alembic/versions/c4e5f6a7b8c9_seed_attention_event_types.py:26-38`, `b2c4d6e8f0a1_seed_customer_recharge_confirmed_event_type.py:26-38`; banner threshold `csp-attention-framework-service/config.py:69`.
- Gateway task routes public: `GW/resources/public-endpoints.yml:80-83`; controllers `GW/java/in/wiom/gateway/recharge/controller/CandidatesController.java`, `CandidatesV2Controller.java`; TAS V2 query `TASR/application/impl/TasCandidateQueryV2ServiceImpl.java:101-213`; internal token default `OS/csp-tas-service/src/main/resources/application.yml:850-851`.

### steps/07-csp-isp-renewal.md
- Claim: `GW/java/in/wiom/gateway/recharge/controller/RechargeConfirmController.java:25-47`; `RV/api/RechargeWebhookController.java:34-51`; `RV/application/impl/RechargeValidationServiceImpl.java:49-173`; `RV/domain/service/RechargeGuards.java:19-84`.
- Older release: `GW/java/in/wiom/gateway/recharge/controller/CommissionController.java:32-44`; `TASR/application/impl/CommissionServiceImpl.java:79-177`; clients `TASR/infrastructure/client/ConnectionLifecycleEventClient.java:35`, `CompensationEventClient.java:36`.
- Automation trigger: `GW/java/in/wiom/gateway/recharge/controller/EsRechargeController.java:13-81`; TAS `TASR/api/RenewalTriggerController.java`; `RenewalTriggerServiceImpl.java:43-100`.
- Portal families: `OS/csp-recharge-automation-service/src/main/resources/db/migration/V1__create_renewal_execution_tables.sql` (seeded families); executors `RA/executor/`.

### steps/08-isp-renewal-outcome.md
- `CLI:530-705`; `IEP:69-190,240-279`; `TASR/application/impl/InboundEventProcessingServiceImpl.java:233-256,410-450`; `COMP/application/impl/CompensationEventProcessingServiceImpl.java:77-191`; guard against customer events `COMP/domain/service/CompensationGuards.java:148-153`.
- Shared permission check: `OS/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:38-91`; service security `RV/infrastructure/config/SecurityConfig.java`, `GW/java/in/wiom/gateway/config/SecurityConfig.java:25`.

## Issues register

| Id | Main locations |
|---|---|
| 01 | `RV/application/impl/RechargeValidationServiceImpl.java:89-110`; `GW/java/in/wiom/gateway/recharge/controller/RechargeConfirmController.java:36-47`; `COMP/application/impl/CompensationEventProcessingServiceImpl.java:77-139` |
| 02 | `RechargeValidationServiceImpl.java:50-55,83-87` |
| 03 | `TASR/application/impl/CommissionServiceImpl.java:79-177`; `GW/resources/public-endpoints.yml:80-83`; `CL/domain/service/ConnectionGuards.java:81-85` |
| 04 | `GW/java/in/wiom/gateway/recharge/controller/CrvPaymentConfirmedController.java:23-55`; `CRV/infrastructure/config/SecurityConfig.java:18-19`; `CRV/domain/service/CustomerRechargeGuards.java:21-56` |
| 05 | `GW/resources/public-endpoints.yml:80-83`; `TASR/application/impl/TasCandidateQueryV2ServiceImpl.java:129-163`; `OS/csp-tas-service/src/main/resources/application.yml:850-851` |
| 06 | `TASR/application/impl/RenewalTriggerServiceImpl.java:43-100`; `RA/service/CredentialResolutionService.java:77-85`; `RA/service/IspRenewalService.java:84-101` |
| 07 | `CSPA/feature/recharge/.../data/remote/RechargeApiService.kt:42-50`; `RechargeValidationServiceImpl.java:89-90` |
| 08 | IEP:840-900 |
| 09 | `PermissionAspect.java:38-91`; `RV/api/RechargeWebhookController.java:70-127`; `CRV/api/CustomerRechargeWebhookController.java:37-41` |
| 10 | `RV/infrastructure/config/RechargeSweepScheduler.java:1-22` |
| 11 | `CRV/application/impl/ExpiryPollServiceImpl.java:41-97`; IEP:660-665; `CaeoParameters.java:21`; code default `OS/csp-customer-access-service/src/main/resources/application.yml:113` (`${GRACE_WINDOW:86400}`) |
| 12 | IEP:461-463,83-109 |
| 13 | `CRV/domain/service/CustomerRechargeGuards.java:94-103` |
| 14 | `RA/verification/api/VerificationTimeoutController.java:25-58`; `VerificationOrchestratorService.java:165-167`; `wiom-hub/src/api/verificationReview.ts:154-197` |
| 15 | `OS/csp-tas-service/src/main/resources/application.yml:738-768`; IEP:417-449 |
| 16 | `RA/service/TasCallbackService.java:17-33`; `RenewalCallbackServiceImpl.java:21-58` |
| 17 | `CAEO/infrastructure/messaging/HttpRoutingPublisher.java:38-39` |
| 18 | `RenewalPaymentProcessingScreen.kt:49-71`; `RenewalPaymentPendingScreen.kt:61-66`; `RenewalNavGraph.kt:968-979` |
| 19 | `RenewalRepository.kt:395-407,446-452`; `CJ/controller/HomeController.java:167-179` |
| 20 | `ChatViewModel.kt:705-712`; `CJ/enums/CustomerStatus.java:17` |
| 21 | `PaymentConfirmedConsumer.java:42,57-60`; IEP:587-591 |
| 22 | IEP:146-162 |
| 23 | `TASR/application/impl/InboundEventProcessingServiceImpl.java:410-450` |
| 24 | `TasCandidateQueryV2ServiceImpl.java:181-213`; `CompensationEventProcessingServiceImpl.java:99-111` |
| 25 | `RechargeValidationServiceImpl.java:164-173` |
| 26 | `TASR/application/impl/InboundEventProcessingServiceImpl.java:224-226` |
| 27 | `csp-attention-framework-service/registry.py:11-12` |
| 28 | `BillSummaryViewModel.kt:284,469-485`; `RenewalPaymentViewModel.kt:114-120`; `BookingRepository.kt:1053-1062`; `RenewalQrPaymentScreen.kt:81-84` |
| 29 | `CJ/service/impl/CustomerServiceV2.java:1002-1047` (no plan → grace :1022-1026; error → grace :1044-1047; grace end computed :1036-1038), `:1096-1102` (pickup days, else `Constants.java:25`, 15), `:1116-1145` (grace end never compared; plan-window order values :76-80); app reader `CustomerApp-KOTLIN/.../ChatViewModel.kt:705-712` |
| 30 | `OS/csp-tas-service/src/main/resources/application.yml` (offsets); `RechargeValidationServiceImpl.java:105` |
| 31 | `BillSummaryViewModel.kt:388-393`; `CouponsScreen.kt:128-135`; `FreeTrialViewModel.kt:58-70` |
| 32 | `ExpiryJob.java:21`; `RecoveryJob.java:40` |
| 33 | `CJ/util/JwtManager.java:112`; `CJ/controller/InternetActivationController.java:30,74`; `MandateController.java:52-80`; `EventExecutionController.java:31-132`; `CJR/application.yml:329,359` |
| 34 | `CustomerFunctions.java:185-188,467-482`; `UserService.java:313-317`; `CustomerSqsHandler.java:138-141`; `RabbitMQConsumerConfig.java:71-73` |
| 35 | `InternetActivationService.java:87-148`; `InternetPlanProcessor.java:187-189,217-218,963-995` |
| 36 | `CustomerFunctions.java:262-265` |
| 37 | `InternetPlanProcessor.java:111-112,196-205`; `InternetActivationService.java:267-274`; `CreatePlanService.java:332-334` |
| 38 | `InternetPlanProcessor.java:785,801-802` |
| 39 | `RouterPickupService.java:160-176` |
| 40 | `UserService.java:327-339`; `SupportTicket.java:41` |
| 41 | `InternetPlanProcessor.java:523-538,633-643` |
| 42 | `InternetPlanProcessor.java:651-660`; `TaskExecutionService.java:149-425`; `CustomerFunctions.java:744-756` |
| 43 | `CoreCustomerService.java:72-480`; `PlanService.java:426-480`; `CustomerStateService.java:89-247`; `CustomerServiceV2.java:1002-1145` |
| 44 | `CRV/api/CustomerRechargeWebhookController.java:30-35` (no caller) |
| 45 | `InternetPlanProcessor.java:609-611,631`; `EventSchedulerService.java:47-51,107` |
| 46 | `RenewalPreExpiryEventProcessor.java:99`; `InternetPlanProcessor.java:317-320,593-598` |
| 47 | IEP:337-361,911-921 |
| 48–53 | see "Fix pass 1" above |

## Fix pass 1 (2026-10-08)

- Correction debt forgiven (ISS-48): `COMP/application/impl/CompensationEventProcessingServiceImpl.java:100-121,177`; `updateCorrectionBalance` :1511-1524.
- Settled CSP throws (ISS-53): `CompensationEventProcessingServiceImpl.java:91-94`; `COMP/domain/service/CompensationGuards.java:20-23`.
- Suppression and allocation cache never fed (ISS-49): `TASR/application/impl/InboundEventProcessingServiceImpl.java:89-95,340-396`; `OS/csp-tas-service/src/main/resources/application.yml:224-275` (registered, install handlers) vs :738-768 (unregistered); `OS/csp-tas-service/src/main/java/io/wiom/csp/tas/install/api/InboundEventController.java:115-128`; `TASR/api/InboundEventController.java:70-90`.
- Expiry acts only on enabled records (ISS-50): IEP:630-643.
- First plan before the task completion handshake: `OS/csp-tas-service/src/main/java/io/wiom/csp/tas/install/domain/model/InstallStepName.java:6-13`; `BookingInstallationEventBridge.java:414-453`; `BS/service/impl/CreateAccountService.java:61-63,164-196`; `QueueConsumerService.java:132-139`; `CRV/domain/service/CustomerRechargeGuards.java:94-103`; IEP:461-463.
- Claim window fixed at creation, past windows re-paused (ISS-51): `TASR/application/impl/InboundEventProcessingServiceImpl.java:160-173`; `RV/application/impl/RechargeValidationServiceImpl.java:49-55,80-85`; `RV/infrastructure/persistence/RechargeGateRepository.java:30-37`; CLI:552-560,614-660.
- Gateway sweep and poll triggers open: `GW/java/in/wiom/gateway/recharge/controller/RechargeConfirmController.java:55-71`; `CrvPaymentConfirmedController.java:29-33`; `GW/java/in/wiom/gateway/infra/security/UserAuthContextWebFilter.java` (filter: no bearer header passes); `GW/resources/application.yml:305-330`.
- Payout line (install card amount): `RA/verification/application/VerificationPayoutService.java:31-50`; first window start `RV/application/impl/RechargeValidationServiceImpl.java:192-198`.
- Portal mapping only when none: `RA/service/CredentialResolutionService.java:138-162`.
- Rescue landing ACTIVE on the copy: IEP:337-341.
- Legacy release cutoff (30 days): `CJ/service/impl/InternetPlanProcessor.java:639-641,967`; `CJ/model/PDOPlan.java:57-58`.
- Refund sync on list only: `CJ/service/impl/PlanRefundService.java:443-444,740-748`.
- Banner mapping incl. refund in process: `CAPP/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:705-712`; server refund-order statuses `CJ/service/impl/CustomerServiceV2.java:1104-1140`.
- Payment timeout rule: `CAPP/feature/renewal/.../ui/RenewalPaymentProcessingScreen.kt:49-80`; automation timeout screen `CSPA/feature/recharge-automation/.../ui/agentic/RechargeAutomationInProgressScreen.kt:188-198`.
- Review queue tabs: `wiom-hub/src/containers/isp-verification/ReviewQueue.tsx:18-21,112-135`.
- Run on a closed task (ISS-52): `TASR/application/impl/RenewalTriggerServiceImpl.java:43-66`.
- Intake config (ISS-34), base config only: `CJR/application.yml:55,114-115,192-196,258-260`.

## Fix pass 2 (2026-10-08)

- Payout dialog and silent success: `CSPA/feature/recharge/src/main/java/com/wiom/csp/feature/recharge/ui/RechargeCustomerListScreen.kt:88-104,280-297,405-480` (`onDismissRequest` no-op, button → claim); labels `recharge.commission.*`, `recharge.released.*` (unused), `recharge.error.*` in `CSPA/app/src/main/assets/recharge_labels_v1.0_hi_en.json`.
- Automation screens: `CSPA/feature/recharge-automation/.../ui/agentic/RechargeAutomationInProgressScreen.kt:124-140,289-370,385-404`; commission screen `RechargeAutomationCommissionScreen.kt:80-110`; labels `recharge.agentic.progress.*`, `recharge.agentic.commission.totalEarnings`.
- Payment history rows and projected periods: `CJ/service/impl/CustomerPlanHistoryService.java:55,109-210,424-460`; `CAPP/feature/renewal/.../ui/PaymentHistoryScreen.kt:279-287`.
- Payment-success message with the new end: `CJ/service/handler/CustomerFunctions.java:236-256`; `CJ/util/WorkflowHelpers.java:44-49,98-102`; per-slice text `InternetPlanProcessor.java:882-898`.

## Pass 3 (2026-10-08)

- ISS-RECHARGE-12 ordering, confirmed: `CJ/service/impl/InternetPlanProcessor.java:334-345,1043-1047`; `CRV/application/impl/CustomerRechargeValidationServiceImpl.java:41-112`; `CRV/domain/service/CustomerRechargeGuards.java:94-103`; IEP:83-110,455-466; speed test before the one-time-password step `OS/csp-tas-service/src/main/java/io/wiom/csp/tas/install/domain/model/InstallStepName.java:6-13`; create-account on the speed test `BookingInstallationEventBridge.java:414-453`.

## Fix pass 3 (2026-10-08)

- Bypass success (ISS-54): `RA/service/RenewalOrchestrationService.java:114-260` (scenarios 3 and 4, mapping saved only on a real ISP renewal); `RA/model/enums/ExecutionSubStatus.java` ("renewal skipped due to error"); `RA/service/PortalConfigResolverService.java` (`hasPortalMapping`); TAS mapping `TASR/application/impl/RenewalCallbackServiceImpl.java:51-58`.
- Not-needed check against the customer entitlement end: `RA/service/execution/RenewalExecutionEngine.java:193-245`; `TASR/application/impl/RenewalTriggerServiceImpl.java:72-81`.
- Failure screens and reruns (ISS-55): `CSPA/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationInProgressScreen.kt:146-197,289-370`; `.../domain/model/RechargeAutomationModels.kt:112-126`; `.../ui/agentic/RechargeAutomationConnectionListScreen.kt:305-322`; mock-only balances `CSPA/core/data/src/main/java/com/wiom/csp/core/data/repository/RechargeAgenticSessionState.kt:46-52,81,177-191`.
- AutoPay display (ISS-56): `CAPP/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/AutoPayViewModel.kt:21-73`; `ui/AutoPayScreen.kt:207-363`; `ui/ManageScreen.kt:190-195`; date `CJ/service/impl/CustomerServiceV2.java:197-201,725-750`.
- Silent autopay stops: `CJ/service/impl/TaskExecutionService.java:105-140` (:133); `CJ/service/processor/AutopayPaymentProcessor.java:112-138,299`.
- PayG move of expired or revoked mandates: `CJ/scheduler/ExpiredAutopayPaygMigrationJob.java`; `CJ/service/impl/PaygSettingMigrationService.java:191-272`.


## Fix pass 4 (2026-10-08)

- Hub ISP renewal history panel (ISS-57): `wiom-hub/src/containers/user-search/customer/customer-detail/PlanAndBilling.tsx:277-316,1096-1200`; plan status fields :503-565; `wiom-hub/src/api/csp-tas-service.ts:7-57`; claim window `TASR/application/impl/InboundEventProcessingServiceImpl.java:159-172`.
- Hub customer detail tabs: `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerDetails.tsx:16-23,80-98`; network diagnostics `NetworkDiagnostics.tsx:41-60,106-145`; usage source `wiom-hub/src/api/customer.ts:596-600`; coupons `CouponsAndExtensions.tsx:134,238` and `wiom-hub/src/api/customer.ts:632`; chat `CustomerChat.tsx`.
- Hub CSP pending tab (ISS-59): `wiom-hub/src/containers/user-search-csp/partner/partner-detail/CspPendingTickets.tsx:95-104,166-167,317-345`; route `TASR/api/InternalRechargeQueryController.java:62-90`.
- CSP app wallet: `CSPA/core/common/src/main/java/com/wiom/csp/core/common/composables/WiomDrawer.kt:92-97`; `CSPA/feature/wallet/.../ui/WalletLedgerScreen.kt:135-147`; `TransactionSecondaryLine.kt`; labels `CSPA/app/src/main/assets/wallet_labels_v1.2_hi_en.json` (`ledger.filter.payout`, `wallet.label.cycleBasePayout`); Manager permission `CSPA/core/data/.../RealTeamRepository.kt:161-169`; ledger split `OS/csp-payment-settlement-service/.../WalletLedgerQueryServiceImpl.java:203-268`.
- Mock history screen: `CSPA/feature/recharge-automation/.../ui/manage/IspRechargeHistoryScreen.kt`; `IspRechargeNavGraph.kt:70-80`; `WiomDrawer.kt:126-129`.
- Install messages (ISS-58): `CJ/service/impl/InternetPlanProcessor.java:620-633,882-899`; `BS/service/impl/CreatePlanService.java:192-202,276-306`; `BS/domain/enums/BookingGroupName.java:78,185`; chat workflow only on capture `CJ/service/handler/CustomerFunctions.java:215-256`; install bill `CAPP/feature/installation/.../strings/InstallationStrings.kt:326-328,506-510`.
- Pre-expiry only for plans longer than 2 days: `InternetPlanProcessor.java:1094-1111`; expiry-eve :1134-1141.
- Reward plans skip the chat message: `CJ/service/impl/InternetActivationService.java:87-109`.

## Cross-folder pass (2026-10-09)

- Recharge closes legacy records in the legacy tickets service, pickups as retained: `CJ/service/impl/TaskExecutionService.java:521-535`; `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:255-287`.
- Bulk route on CLOSED: IEP:813-890.
- Paused rescue opens reactive obligation: IEP:369-409.

## Revise pass (2026-10-09 scope, written 2026-10-10)

Helpers' pointer notes: `notes/customer-recharge-and-refund.md`, `notes/isp-renewal-proof-and-csp-screens.md`. Lines
below were opened by the author unless marked "(notes)".

### Recharge offer · customer offer service (new lifecycle)
- Field and values: `customer-offer-service/src/main/java/com/wiom/offer/domain/model/OfferStatus.java` (DRAFT, PUBLISH_BLOCKED, LIVE, ENDED); default DRAFT `.../infrastructure/persistence/OfferEntity.java:72`.
- Publish and end: `.../application/OfferAdminServiceImpl.java:191-233`; guards `.../domain/service/PublishGuard.java:22-89`; edit only while DRAFT or PUBLISH_BLOCKED `:79-100`.
- Wiom Hub callers: `wiom-hub/src/api/offer.ts:281-284` (end), `wiom-hub/src/containers/offer-engine/WelcomeOffers.tsx:93,117-126`; permissions `wiom-hub/src/constants/appPermissions.ts:327-336`.
- Audience window counts days since the plan end: `.../application/OfferVisibilityServiceImpl.java:104-134` (`rDays = DAYS.between(planEndTime, now)`); Wiom Hub text "plan expires within this window, in days from now" `wiom-hub/src/containers/offer-engine/CreateOfferDialog.tsx:219-230` (ISS-62).
- Reward refused when the offer is not live at capture: `.../application/AccountRewardServiceImpl.java:145-160`; customer backend logs and returns 0 days `customer-java/src/main/java/com/wiom/service/handler/CustomerFunctions.java:274-318` (comment "win_back_offer_expired to be wired when template ready" `:305`); win-back message `:320-339` (ISS-61).

### Customer app (payment and chat; notes A–E, lines spot-opened)
- Processing decision `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentProcessingScreen.kt:49-81`; pending `ui/RenewalPaymentPendingScreen.kt:49-67`; scan-to-pay poll with no cap `ui/RenewalQrPaymentScreen.kt:64-90`; transaction body `viewmodel/RenewalPaymentViewModel.kt:105-226` (notes); success screen values `viewmodel/RenewalPaymentViewModel.kt:80-103` (notes); retry `navigation/RenewalNavGraph.kt:968-979` (notes).
- Coupon rules on the bill `viewmodel/BillSummaryViewModel.kt:84-296` (only the migration reward auto-applies `:149-173`; offer bill has no coupons `:241-296`); coupon dialog text `RenewalOfferStrings.kt:129-142` (inventory row) (ISS-60).
- Night sheet off `viewmodel/BillSummaryViewModel.kt:388-393`.
- Status banner mapping `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:705-712`; server status `customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1001-1144` (notes E).
- Plan-page link gate `CustomerApp-KOTLIN/feature/chat/.../navigation/ChatNavGraph.kt:179-245` (notes C5).
- Stop autopay failure answered 200: `customer-java/src/main/java/com/wiom/controller/HomeController.java:167-180`; `ScheduledJobService.java:168-205` (notes D4). Restart has no route: `customer-java/src/main/java/com/wiom/controller/CustomerController.java:23` (no mapping) (notes D3).
- Pay-at-install first recharge: `CustomerApp-KOTLIN/feature/booking/.../ui/recharge/RechargeOptionsScreen.kt`; `BookingNavGraph.kt:3441-3499` (notes B).

### Plan refunds (notes F; approval lines opened)
- Raise by payment `customer-java/src/main/java/com/wiom/service/impl/PlanRefundService.java:129-188,230-318` (six months `:58,276-288`; one open request `:147-152`); preview by Netbox network `wiom-hub/src/api/refund.ts:106-116`; `PlanRefundController.java:185-210` (ISS-64).
- Approve: `PlanRefundService.java:338-393` (status set after `initiateRefund` whatever it returns `:376-388`); send `:908-933`; `customer-java/src/main/java/com/wiom/client/payment/PaymentClientService.java:40-64` (returns null on failure) (ISS-65).
- Sync only on list `PlanRefundService.java:439-448,740-786` (notes).
- Wiom Hub entries: `wiom-hub/src/containers/cx-module/refund-requests/RefundByTransactionModal.tsx:107-162`; customer search "Customer Refund" `wiom-hub/src/containers/user-search/customer/Customer.tsx:242-255,441-445`; `RaiseRefundModal.tsx:126-150`; list `RefundRequests.tsx:182-187`.

### Install verification and Proof review (notes A–D; key lines)
- Decision and empty deadline `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/verification/application/VerificationOrchestratorService.java:47-171` (`windowEnd = null` `:119-120`).
- Review actions `.../verification/application/VerificationReviewService.java:480-512` (confirm), `:856-888` (fault), `:890-910` (pass), `:912-979` (admin), `:520-549,622-669` (automatic).
- Scrutiny values written only `:535,897,926,963`; Wiom Hub branches `wiom-hub/src/containers/isp-verification/review-detail/ReviewDetail.tsx:102-107,328-363`.
- No permission check: `csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:38-67`; dispatcher filter skipped without a token `.../infrastructure/config/VerificationDispatcherFilter.java:38-67`; reviewer from unsigned token `.../infrastructure/security/CurrentActorResolver.java:16-33`; gateway proof proxy `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/VerificationProofProxyController.java:15-50`; Enable CSPs switch `wiom-hub/src/containers/isp-verification/EnabledCspsTable.tsx:87-92` (ISS-63).
- Queue lists verifications, status PENDING by default `wiom-hub/src/api/verificationReview.ts:143-158`; `ReviewQueue.tsx:18-21,35-58,107-135`; "Fallback in" `ReviewQueueTable.tsx:95-115`.
- CSP app: proof state mapping `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/CachingTaskRepository.kt:2504-2518` (opened); CTA rules `.../ui/drilldowns/install/InstallDrilldownContent.kt:242-276` (notes); ₹750 fallback `csp-gateway-service/.../home/service/HomeFacadeService.java:436-443` (notes); "you can still get ₹750" `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:1942-1945` (opened).
- No push for proof events: `csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:50-173` (subscriptions; no verification event).
- Release marker never written (`disbursed_at`) and Wiom Hub chip: notes A, C (ISS-66).

### CSP app and gateway (other)
- Manual list dialogs `wiom-csp-app/feature/recharge/src/main/java/com/wiom/csp/feature/recharge/ui/RechargeCustomerListScreen.kt:80-105,232-485` (opened); claim body `.../data/repository/RealRechargeRepository.kt:85-106` (opened); `viewmodel/RechargeViewModel.kt:125-203` (opened).
- Flow setting default and no writer: `csp-os-yaml/services/csp-gateway-service/src/main/resources/db/migration/V25__add_renewal_flow_type_to_csp_account.sql:1-4`; `HomeFeedService.java:440-451` (opened) (notes F).
- No role reference in the ISP renewal features: search of `wiom-csp-app/feature/recharge` and `feature/recharge-automation` for role names (none).
- Wallet: drawer `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/WiomDrawer.kt:92` (opened); install card link `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:499-503` (opened); recharge filter excludes install references `csp-os-yaml/services/csp-payment-settlement-service/.../WalletLedgerQueryServiceImpl.java:202-218` (notes E); chip copy `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:628`.
- Wiom Hub CSP pending tab status: `csp-tas-service/.../recharge/application/impl/TasCandidateQueryV2ServiceImpl.java:136-177` (CLAIMED or DISBURSED).
- Orphans: `RechargeAutomationProgressScreen` has no caller (search); CSP app S15 pass-through `wiom-csp-app/feature/installation/.../navigation/InstallationNavGraph.kt:367-371` (notes D); Technician App PayG brief `Technician-App/feature/installation/.../ui/screens/PaygSystemInfoScreen.kt:58-70,160-170`, route `.../navigation/InstallationNavGraph.kt:202-211` (opened).

### Booking seam
- Create plan call for grouped bookings names the booking payment, nothing paid: `booking-service-java/src/main/java/com/wiom/service/impl/CreatePlanService.java:186-200,309-332` (opened).

## Fix pass 1 (2026-10-10)

- Credit marks tasks by connection (ISS-67): `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/recharge/application/impl/InboundEventProcessingServiceImpl.java:413-450`; `.../recharge/infrastructure/persistence/RechargeCandidateRepository.java:39`; sender `csp-compensation-service/.../application/impl/CompensationEventProcessingServiceImpl.java:161-186` (one credit event per *ISP renewal confirmed*, connection and reference, no task); subscription `csp-tas-service/src/main/resources/application.yml:296-302`; trigger skips DISBURSED `.../recharge/application/impl/RenewalTriggerServiceImpl.java:43-63`.
- Collect stays offered: `wiom-csp-app/feature/recharge-automation/.../ui/agentic/RechargeAutomationConnectionListScreen.kt:299-326,478-500`; `.../ui/agentic/RechargeAutomationInProgressScreen.kt:146-171`.
- Run paid with nothing bought (ISS-68): `csp-tas-service/.../RenewalTriggerServiceImpl.java:70-95`; `csp-recharge-automation-service/.../service/RenewalOrchestrationService.java:130-160`; `csp-tas-service/.../RenewalCallbackServiceImpl.java:51-57`.
- Newest connection (ISS-13): `csp-crv-service/.../application/impl/CustomerRechargeValidationServiceImpl.java:40-55,170-185`; receiver `csp-customer-access-service/.../application/impl/InboundEventProcessingServiceImpl.java:455-495`.
- Refund keeps days (ISS-44): `customer-java/.../service/impl/PlanRefundService.java:338-393,908-933`; no refund-started handler `customer-java/.../service/handler/CustomerSqsHandler.java:56-142` (checker; consistent with notes F4).
- Migration: `csp-tas-service/.../customer_migration/application/impl/CustomerMigrationServiceImpl.java:206-301`; receivers `csp-connection-lifecycle-service/.../api/ConnectionMigrationController.java:24-26`, `csp-customer-access-service/.../api/CustomerAccessMigrationController.java:14-18`; bulk window import referenced only in `csp-rv-service/.../api/RechargeWebhookController.java` (search).
- Dominance read at seed: `csp-rv-service/.../application/impl/RechargeValidationServiceImpl.java:177-198`.
- Photo reading: `csp-recharge-automation-service/.../verification/domain/enums/AiReadStatus.java`; writers `.../application/VerificationReviewService.java:562-596,622-669`; `.../application/AiReadOrchestrator.java:58-110`; switch `application.yml:118-119`; migration `V10__add_ai_read_columns.sql`.

## Cross-folder fix pass (2026-10-10)

- First plan on the booking transaction (ISS-69): `booking-service-java/src/main/java/com/wiom/service/impl/CreatePlanService.java:309-332`; `customer-java/src/main/java/com/wiom/service/impl/InternetActivationService.java:167-218`; refund paths `customer-java/.../PlanRefundService.java:230-275,541-615`; Plan & Billing hides the oldest row `wiom-hub/.../PlanAndBilling.tsx:800-828`; booking-fee-to-address ISS-BOOKING-22.
- Lapse reason trusted by gates (ISS-39): `csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:703-732`; `.../application/impl/ConnectionRescueServiceImpl.java:51-56`.
- Direct close of a recharge-expired restore task has no live sender: `csp-tas-service/.../restore/domain/model/CandidateAction.java:8-20`, `AllowedActionsResolver.java:46-65`; the CSP app's restore resolve calls system verification `wiom-csp-app/feature/home/.../drilldowns/restore/RestoreViewModel.kt:196-215`.

## Fix pass 2 (2026-10-10)

- Advance-pay flag (P1-L1): sender `CustomerApp-KOTLIN/feature/renewal/.../viewmodel/RenewalPaymentViewModel.kt:113-120,159`; receiver `customer-java/src/main/java/com/wiom/service/handler/CustomerFunctions.java:128-150,584-590` (start from the current plan end), `customer-java/src/main/java/com/wiom/service/impl/CoreCustomerService.java:194-197,426-429` (pending amount only).
- Negative audience windows (P1-L2): `customer-offer-service/.../application/OfferVisibilityServiceImpl.java:104-134`; `.../domain/service/PublishGuard.java:41-58`; `wiom-hub/src/containers/offer-engine/CreateOfferDialog.tsx:125-126,219-231`.
- Stored portal evidence (P3-L1): `csp-recharge-automation-service/.../service/RenewalExecutionPersistenceService.java:97-130`; table `.../db/migration/V1__create_renewal_execution_tables.sql:10-30`; bypass responses carry no reading `.../service/RenewalOrchestrationService.java:208-252`; TAS keeps the run on the task `csp-tas-service/.../recharge/application/impl/RenewalCallbackServiceImpl.java:30-46`.
- Owner rulings 2026-10-10 applied: R8 (ISS-68 withdrawn; payout per window covered, step 7 §3), R9 (ISS-57 High), R10 (ISS-44 High), R2 (Wiom Ops team works Enable CSPs and Dominance Opt-In), R6 (install-day first-plan refund is address-to-install's), R1 (Install verification kept).

## Fix pass 3 (2026-10-10)

- Restore notice: `csp-gateway-service/.../restore/service/IssueTypeLabels.java:29-41`, `RestoreFacadeService.java:180-186`; CSP app `core/model/.../TaskDetail.kt:117-119`, `RestoreDrilldownContent.kt:244-258`, label `notice.plan_inactive`; no such field in `Technician-App` (search).
- Low balance by family: `csp-recharge-automation-service/.../executor/weebo/v1/WeeboV1RenewalExecutor.java:134-147,282-292`; app mapping by sub-status `RechargeAutomationInProgressScreen.kt:186-195`.
- Refund reasons and dates: `wiom-hub/src/containers/cx-module/refund-requests/helper.ts:1-9`; `customer-java/.../PlanRefundService.java:296-305,653-682`; `RefundRequestDetail.tsx:227-228`.

## Rulings pass (2026-10-14)
- Production configuration removed (TEMPLATE rule (4)); code defaults cited instead: base payout rate has no code default `OS/csp-compensation-service/src/main/resources/application.yml:159` (`${BASE_PAYOUT_RATE_PAISE}`); dispatcher token empty by default `OS/csp-recharge-automation-service/src/main/resources/application.yml:117`.
- Q4, first plan with no group: `booking-service-java/src/main/java/com/wiom/service/impl/CreatePlanService.java:212` (message sent after activation), `:276-300` (`FREE_PLAN_DAYS` for no group); `booking-service-java/src/main/java/com/wiom/domain/enums/BookingGroupName.java:14-22,83-91,191-199` (null group: not grouped, no plan activation); polygon plan `customer-java/src/main/java/com/wiom/service/impl/InternetActivationService.java:172-197`. The app read always sends a group (compiled default J5N, `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt:363`): `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/viewmodel/BookingViewModel.kt:503-514`.

## Cross-folder fix pass (2026-10-15)

- Pickup start versus grace period days (step 5 §3, §4; terminology "grace period days", "day-15 lapse check"; Measures and clocks): the day-15 lapse check is armed at the plan-end date plus a literal 15 days for every recharge, monthly or not, `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:650-658,865-876`; the day-11 lapse event re-arms it at now plus a literal 4 days only while the wallet-policy status is not paid, `customer-java/src/main/java/com/wiom/service/processor/CustomerEventR11Processor.java:69-100`; the day-11 lapse event's only scheduler is the day-7 lapse event, `CustomerEventR7Processor.java:79`. Neither reads the plan or a zone (no zone read in `InternetPlanProcessor.java`). Grace period days: per plan, else 15, read only by the server status `CustomerServiceV2.java:1036-1040,1096-1102` and the customer state `CustomerStateService.java:108-116,181,201-268`; fallback `customer-java/src/main/java/com/wiom/util/Constants.java:25`; the 21 `customer-java/src/main/java/com/wiom/util/PlanConstants.java:9`, no reader (search of `customer-java/src/main`). Other side: netbox-recovery ISS-NBREC-110, ISS-NBREC-260.
- ISS-RECHARGE-39 withdrawn for netbox-recovery's ISS-NBREC-81: lapse request reason `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:157-170`; Connection Lifecycle OS's customer-keyed start hard-codes the reason `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:756-785`; rescue gate `.../ConnectionRescueServiceImpl.java:52`.
- Free outage-compensation plan (step 2 business branch; step 4 entry; Customer security deposit order → CLOSED): route `customer-java/src/main/java/com/wiom/controller/PortalController.java:33,40,64-128` (shared-password header); `customer-java/src/main/java/com/wiom/service/impl/PayGMigrationOrchestrationService.java:258-327` (plan code `outage_free_plan`, payable 0, plan activation, then the legacy record close); plan activation closes the deposit order, schedules the timeline and publishes *recharge paid* `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:100-345,594,632,1043-1050`; a paid recharge's legacy close sits in the payment-captured handler `customer-java/src/main/java/com/wiom/service/handler/CustomerFunctions.java:97-100`.
- Core §8 recharge-expired row split (In: plan-expired gate; Out: the recharge-expired subtype, records stay in service-task-to-resolution): subtype from the problem type, no plan check `csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/application/impl/ComplaintServiceImpl.java:84-88,100-116`; mirror rows in service-task-to-resolution `00-core.md` §8 (Out: plan-expired gate; In: recharge-expired subtype).
- Netbox custody: DAMAGED is not an end state: generic machine blocks it `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/NetboxCustodyStateMachine.java:121-133`, warehouse return accepts it `:136-153`, caller `.../application/impl/CustodyStateServiceImpl.java:356` behind the confirm-return route `.../api/CustodyStateController.java:152-156`. Home: netbox-recovery `02-lifecycles.md`.
