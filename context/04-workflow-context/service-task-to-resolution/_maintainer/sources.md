# Service Task to Resolution · Evidence sources

As of 2026-10-14 (revise at the 2026-10-08 snapshot; new and changed facts are under "Revise 2026-10-14" at the end). Read-only snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/` at: csp-os-yaml@15ca74fcf;
booking-service-java@0d7b57e63; CustomerApp-KOTLIN@57883948b; wiom-csp-app@7c2a78e3f (development);
customer-java@609ac097e; ivr-service@22187a196; message-orchestrator-service@630c1cad1;
msg-intent-classifier@bb3ae6247; router-outage-detection@e3c124982; tickets-service-net@abd00372c;
Technician-App@da3d45530; wiom-hub@3b7a4ec84; csp-attention-framework-service@f6a317ffa; installation@ddc5a2170.

Path prefixes (all relative to `src/`):
- `SRS` = `csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/`; `SRSR` = its `src/main/resources/`
- `TAS` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/`; `TASR` = `csp-os-yaml/services/csp-tas-service/src/main/resources/`
- `ACS` = `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/`; `ACSR` = its resources
- `CLJ` = `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/`
- `GW` = `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/`
- `Q` = `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/`
- `NS` = `csp-os-yaml/services/csp-notification-service/src/main/`
- `AUTH` = `csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/`
- `ENUMS` = `csp-os-yaml/services/shared-libs/csp-event-contracts/src/main/java/com/wiom/event/contracts/enums/`
- `TSN` = `tickets-service-net/i2e1-tickets/Tickets/`
- `BSJ` = `booking-service-java/src/main/java/com/wiom/`; `BSR` = `booking-service-java/src/main/resources/`
- `APP` = `CustomerApp-KOTLIN/`; `CSPA` = `wiom-csp-app/`; `TECH` = `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/`
- `IVR` = `ivr-service/src/main/java/com/wiom/`
- `CJ` = `customer-java/src/main/java/com/wiom/`

Facts marked "(report)" were read by a research agent in this run and spot-checked where noted; the rest were read
directly.

## 02-lifecycles.md

### Service task · Support Resolution OS
- Status field: `SRS/infrastructure/persistence/ComplaintEntity.java:37-38` (`status`, string). Values: `SRS/domain/model/ComplaintStatus.java:3-14`. Default INTAKE: `SRSR/db/migration/V1__create_complaints_table.sql:7`.
- (new) → INTAKE → CLASSIFIED/REDIRECTED → ASSIGNED: `SRS/application/impl/ComplaintServiceImpl.java:148-375` (intake), `:399-546` (classify and raise task); request class redirect `:329-339`; CAEO hard-coded enabled `:325-326`; CAEO redirect and supply override unreachable `:341-362`.
- Latest connection, any state: `SRS/infrastructure/client/ConnectionLifecycleClient.java:108-133`; `CLJ/infrastructure/persistence/ConnectionRepository.java:24-25` (report).
- Minimal (customer only) path = call centre, full path = field: `ComplaintServiceImpl.java:156-195`, `:795-806`.
- De-duplication skipped for call centre: `ComplaintServiceImpl.java:213-225`; window `:851-871`.
- Reopen lineage: `ComplaintServiceImpl.java:227-249`, `:879-894`; live-task-per-record guard `:270-280`.
- Title to problem type: `SRS/application/KaptureProblemMapper.java:38-93`; registry seeds `SRSR/db/migration/V19__create_ticket_type_registry.sql:27-30`; class maps `ComplaintServiceImpl.java:69-143`.
- Executor and platform sentinel: `ComplaintServiceImpl.java:450-473`; assignment created `:475-500`.
- Timers armed: tier 0 `:536-537`, tier 1 `:539-543`, breach `:502-514`; breach pairs `SRS/infrastructure/config/SupportResolutionParameters.java:136-146`.
- ASSIGNED → ESCALATED (tier 0) and auto-reassign: `SRS/application/impl/EscalationServiceImpl.java:98-176`, `:415-450`; tier 1/2 `:183-273`; hand-off `:280-346`; platform task `:352-409`; active statuses `:483-487`; max count no-op `:195-200`.
- Reassignment event has no executor type: `SRS/domain/event/outbound/TaskAutoReassignedEvent.java:6-11`; TAS creates a replacement only for executor type CSP: `TAS/application/impl/InboundEventProcessingServiceImpl.java:231-267`.
- → RESOLVED by system check: `SRS/application/impl/VerificationServiceImpl.java:336-431` (in-scope subtypes `:57-60`, not run `:403-421`, verdict maps `:512-529`); finaliser `SRS/application/impl/ResolutionFinalizer.java:68-180` (no assignment close).
- → RESOLVED by restore task completed: `SRS/application/impl/InboundEventProcessingServiceImpl.java:312-457`.
- → RESOLVED by direct close: `InboundEventProcessingServiceImpl.java:642-789`; unresolved `:797-868`; subtypes `:81-85`.
- → RESOLVED by Kapture closure: `SRS/application/impl/KaptureClosureSyncServiceImpl.java:107-185` (closing time from the caller `:169-178`).
- → RESOLVED by swap commit, no guard: `SRS/application/impl/DeviceSwapServiceImpl.java:268-297`.
- RESOLVED → CLOSED and → UNRESOLVABLE on delivery: `SRS/infrastructure/messaging/TerminalStateGate.java:27-51`; called from `SRS/infrastructure/messaging/RoutingOutboxHandler.java:57-60`.
- Connection deactivated → unresolvable intent: `InboundEventProcessingServiceImpl.java:91-222`.
- PENDING_VERIFICATION: set only in `SRS/application/impl/ComplaintTaskServiceImpl.java:80-162`; route `SRS/api/TaskController.java:37-47`; no caller (repository-wide search for the route). Verification response `SRS/api/ComplaintController.java:67-78`; `ComplaintServiceImpl.java:593-784`.
- RECLASSIFIED_TO_PLATFORM: `ComplaintTaskServiceImpl.java:168-287`; route `TaskController.java:62-73`; no caller.
- Title change: `SRS/application/impl/TicketTitleSyncServiceImpl.java:107-287`; guards `SRS/domain/model/TicketTitleChangeGuards.java:25-63`.
- Shifting branch: `ComplaintServiceImpl.java:988-1139`; shifting unresolvable `EscalationServiceImpl.java:251-266`.
- Code defaults (production configuration is out of scope, TEMPLATE rule (4)): `SRSR/application.yml:261` (task scheduler on), `:273` (callback scheduler off), `:158-184` (per-subtype deadlines, no default), `:186` (shadow mode: bound with no fallback; the field is a plain boolean, so its `code default` is false, `SRS/infrastructure/config/SupportResolutionParameters.java:48`); reopen 48 hours `SupportResolutionParameters.java:98`; swap values told to the apps `:116-117`; shadow-mode branch `KaptureProblemMapper.java:85-92`.
- Task scheduler gate: `SRS/infrastructure/config/EventBridgeTaskScheduler.java:25-61`; callback scheduler gate `SRS/infrastructure/config/EventBridgeCallbackScheduler.java:50-55`.
- Parameter defaults: `SupportResolutionParameters.java:26-123`.

### Assignment · Support Resolution OS
- Field: `SRS/infrastructure/persistence/ComplaintTaskEntity.java:38-39`; values `SRS/domain/model/TaskStatus.java:3-9`; default OPEN `SRSR/db/migration/V2__create_complaint_tasks_table.sql:8`.
- Writes: OPEN `ComplaintServiceImpl.java:486`, `EscalationServiceImpl.java:372`, `ComplaintTaskServiceImpl.java:250`; REASSIGNED `EscalationServiceImpl.java:433`; CLOSED_BY_ESCALATION `EscalationServiceImpl.java:226`, `InboundEventProcessingServiceImpl.java:161,820`; RESOLVED `InboundEventProcessingServiceImpl.java:408,741`, `VerificationServiceImpl.java:269`; DIAGNOSED_NOT_CSP `ComplaintTaskServiceImpl.java:220`.

### Swap mirror · Support Resolution OS
- Field: `ComplaintEntity.java:121-122`. Writes: REQUESTED `DeviceSwapServiceImpl.java:159`; COMMITTED `:284`; FAILED `:313`. PROVISIONAL read only: `DeviceSwapServiceImpl.java:83`, `ComplaintTaskServiceImpl.java:102-109`.

### Restore task · TAS (report, spot-checked)
- Field: `TAS/infrastructure/persistence/ExecutionCandidateEntity.java:39`; values `TAS/domain/model/CandidateState.java:4-14`; database check `TASR/db/migration/V008__create_restore_execution_candidates_table.sql:38`.
- Transitions: `TAS/domain/service/RestoreCandidateStateMachine.java:101-141`; actions `TAS/application/impl/RestoreCandidateServiceImpl.java:139-251`; CSP match `:716-725`; no member check (no read of the acting member in restore).
- Creation: `RestoreCandidateServiceImpl.java:58-135`; executor must be CSP; exit list in memory `TAS/infrastructure/adapter/InMemoryExitStateAdapter.java:12-22`.
- Completion on service task resolved: `TAS/application/impl/InboundEventProcessingServiceImpl.java:116-159`; `RestoreCandidateServiceImpl.java:286-351`.
- Cancellations: `InboundEventProcessingServiceImpl.java:82-91, 209-227, 231-267, 271-297`; `RestoreCandidateServiceImpl.java:255-282`.
- Return to IN_PROGRESS on tier 1 while verifying: `RestoreCandidateServiceImpl.java:355-393`.
- System check call: `TAS/infrastructure/adapter/HttpSrOsAdapter.java:37-43` (read directly); missing routes `:21-34`, `:46-52`.
- Direct close: `RestoreCandidateServiceImpl.java:161-172, 852-902`; no live app sends it (search of both apps for the action name: shifting only).
- First response never dispatched: `RestoreCandidateServiceImpl.java:210-231`; `TAS/infrastructure/messaging/EventSender.java:19-89` (no listener).
- Subscriptions: `TASR/application.yml:638-673`.

### Restore urgency, System check result, Customer check result · TAS (report)
- `threshold_state` `ExecutionCandidateEntity.java:73`; values `TAS/domain/model/ThresholdState.java:4-6`; check `V008…sql:41`; writes `RestoreCandidateServiceImpl.java:464,498` only.
- `system_verification_result` `:116`; values `TAS/domain/model/VerificationResult.java:4-9`; check widened `TASR/db/migration/V071…sql:10-11`; coercion `InboundEventProcessingServiceImpl.java:30-31,126-134`.
- `customer_verification_result` `:119`; check `TASR/db/migration/V040__restore_v1_2_schema_changes.sql:19-20`.
- Timer values: `TAS/infrastructure/config/EsRestoreParameters.java:26-29` (urgent buffer `Duration.ofHours(1)`, Overdue Time Buffer `Duration.ZERO`, `Duration` fields with no unit annotation); `TASR/application.yml:543-546, 680-683` (buffers bound with no fallback). Read by `TAS/application/impl/RestoreCandidateServiceImpl.java:113-120` (creation) and `:377-389` (return to IN_PROGRESS: overdue at once when the deadline has passed, else the timers re-armed); marks written in `:446-509`, guarded on PENDING_ACCEPTANCE or a working state.

### Legacy service record · legacy tickets service (report, spot-checked)
- Status values: `TSN/Models/Ticket.cs:97-102` (read). Types `:131-139`; subtypes `:141-156`; assignees `:111-129`.
- Create via API: `TSN/Controllers/v1/TicketController.cs:36-123`; booking body `BSJ/client/ticket/dto/CreateTicketRequest.java:26-68`.
- Create via Kapture webhook: `TSN/Controllers/v1/KaptureTicketController.cs:247-491`.
- Intake notice: `TSN/Utilities/Utils.cs:376-386, 533-609`; eligibility `:543-555` (read); reopen notice `:615-656`.
- Resolve via Kapture: `KaptureTicketController.cs:579-663` (no notice to Support Resolution OS).
- Close on rating: `TicketController.cs:892-939`; `TSN/Services/TicketService.cs:2212-2286`.
- Reopen: `TicketService.cs:1360-1518`; window `:1388-1399`; sources `TSN/Constants/Constants.cs:532-541`.
- Kapture codes: `TSN/Models/KaptureTicket.cs:708-746` (read).
- Turnaround and breach message: `Utils.cs:414-529`; `TSN/Services/KaptureBootstrapImplementations/TicketType3Or4TatBreachHandler.cs:47-86`.

### Chat session · booking service (report)
- Steps: `BSJ/domain/enums/ComplaintFlowStep.java:7-22`; record `BSJ/domain/model/complaint/ComplaintFlowSession.java:25-57`; life `BSR/application.yml:292` (code default).
- Gates: `BSJ/service/complaint/impl/ComplaintGateOrchestrationService.java:77-302`; entry `BSJ/service/enhancedchat/WorkflowDispatchService.java:164-181`; version gate `BSR/version-gates.yml:7`.
- Create and reopen: `BSJ/service/complaint/impl/ComplaintCallbackService.java:67-158`; `ComplaintTicketCreationService.java:37-93` (session deleted on success `:61, :91`).
- Ping: `BSJ/service/complaint/impl/ComplaintPingService.java:25-65`; `BSJ/client/routeroutage/RouterOutageDetectionClient.java:16-31`; ping mode and windows `BSR/application.yml:291-295` (code defaults).

### IVR PIN · IVR service (report)
- Field: `IVR/userconnection/domain/entity/PinRegistryEntity.java:21-70`; values written `IVR/.../PinRegistryServiceImpl.java:151,165,251`; database check in migration V27.
- Resolve and fall-back chain: `PinRegistryServiceImpl.java:397-457`; flag `ivr-service/src/main/resources/application.yml:199` (no default); flag or cohort `PinRegistryServiceImpl.java:104`.

### Netbox swap, Swap check result · Asset Custody OS (report)
- `ACSR/db/migration/V19__create_device_swap_table.sql:21-56`; `V20…:5-7`.
- `ACS/domain/model/SwapState.java:8-13`; `ACS/domain/service/DeviceSwapStateMachine.java:24-41`; `ACS/domain/model/VlResult.java:7-18`; `ACS/domain/model/SwapCommitReason.java:7-11`.
- Saga: `ACS/application/impl/DeviceSwapSagaServiceImpl.java:63-437` (guards `:84-108`; provisional `:143-159`; checks `:168-222`; self-attest `:239-257`; auto-confirm `:226-235`; commit `:349-418`; fail `:420-437`).
- Liveness check: `ACS/infrastructure/client/ValidationLayerClient.java:22-87`.
- Swap timers: `ACSR/application.yml:217-222` (no defaults), `:277` (callback scheduler, off by default); `ACS/infrastructure/config/AssetCustodyParameters.java:152-177`. App timer from the reported cap: `CSPA/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/NetBoxSwapViewModel.kt:503, 522`. Swap flag default off: `CSPA/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt:29-30`.
- TAS urgency: `TASR/application.yml:543` (restore scheduler on), `:680-683`; defaults `TAS/infrastructure/config/EsRestoreParameters.java:26-27`.
- Fail on deactivation start: `ACS/application/impl/InboundEventProcessingServiceImpl.java:50-81`.

### Netbox custody, Connection
- `ACS/domain/model/CustodyStatus.java:3-17`; `ACS/domain/service/NetboxCustodyStateMachine.java:45-62` (report).
- `CLJ/domain/model/ConnectionState.java:3-13`; deactivated emit sites `CLJ/application/impl/InboundEventProcessingServiceImpl.java:891-1566` (report).

### Measures and clocks
- Working clock: `SRS/domain/model/ClockBasis.java`; `SupportResolutionParameters.java:121-123`.
- Within turnaround time: `SRS/domain/model/WithinTatGuard.java:25-34`.
- Quality: `Q/application/impl/InboundEventProcessingServiceImpl.java:85-173, 221-257, 688-731`; metrics `Q/application/impl/DailyMetricSnapshotServiceImpl.java:373-433`; thresholds `csp-os-yaml/services/csp-quality-service/src/main/resources/application.yml:195-249` (report).

## 01-actions.md
- Customer app chat actions: `APP/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:2187-2476`; rating `APP/feature/renewal/.../viewmodel/RatingViewModel.kt:22-40` (report).
- Open-record message and contact card: `TSN/Services/IvrPinService.cs:50-128`; `TSN/Utilities/PartnerUtils.cs:63-86` (report).
- CSP app restore display: `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreModels.kt:6-50`; live actions `CSPA/feature/home/.../viewmodel/HomeViewModel.kt:2644-3073`; drilldown `CSPA/feature/home/.../ui/TaskDrilldownScreen.kt:1127-1846`; labels `CSPA/app/src/main/assets/restore_labels_v1.0_hi_en.json` (report).
- Gateway restore facade: `GW/restore/service/RestoreFacadeService.java:52-309`; public paths `csp-os-yaml/services/csp-gateway-service/src/main/resources/public-endpoints.yml:84-90`; raw number `GW/home/service/HomeFacadeService.java:404-409` (report).
- Technician App: `TECH/RestoreDrilldownViewModel.kt:77-204`; `TECH/RestoreState.kt:3-38`; celebration `Technician-App/app/src/main/java/com/wiom/technician/navigation/TechnicianNavHost.kt:456-465` (report).
- Pushes: `NS/resources/application.yml:77-136`; translator in the CSP notification service (report).
- Kapture panel fields: `TSN/Helpers/KaptureTicketHelper.cs:59-215` (report).

## steps/
- Step 1: as Chat session and Legacy service record above; chat intent `BSJ/client/intentclassifier/IntentClassifierClient.java:17`; outage notices `router-outage-detection/src/main/java/in/wiom/rod/` (report).
- Step 2: as Service task above; push on creation `NS/resources/application.yml:77` (report).
- Step 3: as Restore task above; calls `CSPA/.../HomeViewModel.kt:1140-1190` (report).
- Step 4: system check and finaliser above; Quality OS ledger above; compensation `CJ/service/impl/TicketService.java:86-164` (extension commented out `:147-151`).
- Step 5: escalation above; no CSP push for escalation events `NS/resources/application.yml:77-136`.
- Step 6: gate check `SRS/application/impl/DeviceSwapServiceImpl.java:89-128`; confirm `:134-182`; proxies `:221-242`; controller `SRS/api/NetboxSwapController.java:23-94`; apps `CSPA/feature/netbox/.../swap/NetBoxSwapViewModel.kt` (report).
- Step 7: reopen and rating above.

## issues-register.md
- ISS-SERVICE-01: `VerificationServiceImpl.java:363-426`; `RestoreCandidateStateMachine.java:55-76`.
- ISS-SERVICE-02: `SRS/infrastructure/config/SecurityConfig.java:12-17`; `AUTH/PermissionAspect.java:36-91`; `SRSR/public-endpoints.yml`; `SRS/infrastructure/config/InternalTaskAuthenticationFilter.java:16-36`.
- ISS-SERVICE-03: `KaptureClosureSyncServiceImpl.java:169-178`; `ResolutionFinalizer.java:96-123`.
- ISS-SERVICE-04: `DeviceSwapServiceImpl.java:268-297`; `TerminalStateGate.java:28-33`.
- ISS-SERVICE-05: `DeviceSwapServiceImpl.java:134-182, 221-242, 348-358`; `DeviceSwapSagaServiceImpl.java:239-257, 401-404` (report).
- ISS-SERVICE-06: `DeviceSwapServiceImpl.java:89-128, 248-264`.
- ISS-SERVICE-07: `InboundEventProcessingServiceImpl.java:700-707` (comment), `ResolutionFinalizer.java:101-104`, `KaptureClosureSyncServiceImpl.java:161-163`.
- ISS-SERVICE-08: TAS as above; gateway public paths and timeline route `csp-os-yaml/services/csp-gateway-service/src/main/resources/application.yml:37-42` (report).
- ISS-SERVICE-09: `TSN/Controllers/v1/TicketController.cs:1189-1274`; `KaptureTicketController.cs:247-286`; `BSJ/service/complaint/impl/ComplaintCallbackService.java:98-136`; `IVR/common/infra/config/CustomCorsFilter.java:23-47` (report).
- ISS-SERVICE-10: `GW/home/service/HomeFacadeService.java:404-409`; `TSN/Utilities/PartnerUtils.cs:63-86` (report).
- ISS-SERVICE-11 (withdrawn): `EventBridgeTaskScheduler.java:25-29`; default `SRSR/application.yml:261`.
- ISS-SERVICE-12: `EscalationServiceImpl.java:415-450, 331-345`; `TAS/application/impl/InboundEventProcessingServiceImpl.java:231-267` (read).
- ISS-SERVICE-13: `EscalationServiceImpl.java:352-409`; TAS executor guard `RestoreCandidateServiceImpl.java:58-64` (report); no Wiom Hub page (report: search of `wiom-hub/src`).
- ISS-SERVICE-14: `EventSender.java:19-89`; `SRS/application/impl/InboundEventProcessingServiceImpl.java:465-499`; `EscalationServiceImpl.java:108-119`.
- ISS-SERVICE-15: `HttpSrOsAdapter.java:21-52`; `ComplaintController.java:29-78`; `TaskController.java:37-47`.
- ISS-SERVICE-16, -17: Support Resolution OS clients `SRS/infrastructure/client/` (two clients only); `KaptureTicketController.cs:579-663`; producer named in `SRSR/public-endpoints.yml` comments; measured closures in `KaptureClosureSyncServiceImpl.java:37-42`.
- ISS-SERVICE-18: `RestoreModels.kt:36, 49`; `TECH/RestoreState.kt:26, 38` (report).
- ISS-SERVICE-19: `HomeViewModel.kt:3028-3073`; `TECH/RestoreDrilldownViewModel.kt:174-191` (report).
- ISS-SERVICE-20: `NS/resources/application.yml:77-136`; `RestoreFacadeService.java:221` (report).
- ISS-SERVICE-21: `DeviceSwapSagaServiceImpl.java:151-155, 226-235, 420-437`; `ACSR/application.yml:217-222` (report).
- ISS-SERVICE-22: `ConnectionLifecycleClient.java:108-133`; `ComplaintServiceImpl.java:164-179`.
- ISS-SERVICE-23: `CJ/service/impl/TicketService.java:141-151, 251-266`; `tickets-service-net/i2e1-tickets/i2e1-core/services/CoreTicketService.cs:130-178` (report).
- ISS-SERVICE-24: `DeviceSwapSagaServiceImpl.java:379-395`; `ACS/application/impl/CarryFeeLifecycleServiceImpl.java:140-170` (report).
- ISS-SERVICE-25: `ComplaintServiceImpl.java:325-362`; `InboundEventProcessingServiceImpl.java:286-306`.
- ISS-SERVICE-26: `KaptureProblemMapper.java:66-93`; `SRSR/application.yml:186`.
- ISS-SERVICE-27: `ResolutionFinalizer.java:68-180`; `InboundEventProcessingServiceImpl.java:338-343`.
- ISS-SERVICE-28: `RestoreCandidateServiceImpl.java:852-902`; `SRS/application/impl/InboundEventProcessingServiceImpl.java:338-343, 661-666` (report).
- ISS-SERVICE-29: `Utils.cs:615-656`; `TicketService.cs:1388-1399` (report).
- ISS-SERVICE-30: `TicketService.cs:251-300`; `ComplaintGateOrchestrationService.java:349-364` (report).
- ISS-SERVICE-31: `RouterOutageDetectionClient.java:16-31` (report: no route in the snapshot).
- ISS-SERVICE-32: `TaskDrilldownScreen.kt:156-157, 1388-1392`; `HomeViewModel.kt:2715, 2900-2908, 2979-2983` (report).
- ISS-SERVICE-33: rewritten in fix pass 4; pointers under "Fix pass 4 of the revise", "Reclassification and Quality OS".
- ISS-SERVICE-34: `CLJ/application/impl/InboundEventProcessingServiceImpl.java:1428-1566`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:50-60` (report).
- ISS-SERVICE-35: `installation/I2E1-WEB/Tasks/Controllers/v1/TicketController.cs:48-52, 133-137`; `installation/I2E1-WEB/Tasks/Utilities/TaskListener.cs:50-110` (report).
- ISS-SERVICE-36: `EscalationServiceImpl.java:195-200`.
- ISS-SERVICE-37: `RestoreCandidateServiceImpl.java:464, 498`; notification warning scheduler in the CSP notification service (report).
- ISS-SERVICE-38: `ComplaintServiceImpl.java:164-195`; `Utils.cs:563-597` (report).
- ISS-SERVICE-39: `ComplaintFlowSessionService.java:120-136`; `ComplaintTicketCreationService.java:61, 91` (report).
- ISS-SERVICE-40: `InboundEventProcessingServiceImpl.java:228-280`; no sender found (report).
- ISS-SERVICE-41: `GW/qualityrating/service/QualityRatingForwardService.java:45-104` (report).

## Fix pass 1 (2026-10-08)
- ISS-SERVICE-42: `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:45-80`; `.../DeviceSwapSagaServiceImpl.java:323-331, 420-437` (no remote reversal, no custody move); remote call before provisional `:131-147`.
- ISS-SERVICE-43 and the swap-mirror rewrite: only server lock `SRS/application/impl/ComplaintTaskServiceImpl.java:99-109` (dead route); live Resolve `SRS/application/impl/VerificationServiceImpl.java:336-431` (no swap read); app lock `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:496`, `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt:486-494`, `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownScreen.kt:145-147`; in-progress list filters on Asset Custody OS state `SRS/application/impl/DeviceSwapServiceImpl.java:186-213`.
- Second confirm after commit refused: `DeviceSwapServiceImpl.java:134-182` (pair only), Asset Custody OS guards `DeviceSwapSagaServiceImpl.java:84-108`.
- Takeover unreachable at defaults: idempotency per tier `SRS/application/impl/EscalationServiceImpl.java:58-62`; hand-off `:280-346`; count `:415-436`; timer per tier `:456-468`; only tiers 0 and 1 armed `SRS/application/impl/ComplaintServiceImpl.java:535-543`; default limit `SupportResolutionParameters.java:108`.
- Customer rating metric: `customer-java/src/main/java/com/wiom/service/impl/PartnerRatingService.java:41-52` (always forwards); `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/qualityrating/service/QualityRatingForwardService.java:44-104`; `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/application/impl/DailyMetricSnapshotServiceImpl.java:439-470`; `csp-os-yaml/services/csp-quality-service/src/main/resources/application.yml:190, 250-254`.
- Return to IN_PROGRESS on any tier below 2: `TAS/application/impl/InboundEventProcessingServiceImpl.java:68-92`; synchronous call, error dropped `TAS/application/impl/RestoreCandidateServiceImpl.java:232-246`.
- Same-record guard counts REDIRECTED as live: `ComplaintServiceImpl.java:270-280`; `SRS/domain/model/TicketTitleChangeGuards.java:25-32`.
- Change-member sequence: `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:2665-2673, 2780-2806`.
- Connection: `CLJ/domain/service/ConnectionStateMachine.java:18-63`; custody reconfirm deactivates only with a connection `CLJ/application/impl/InboundEventProcessingServiceImpl.java:1506-1552`; deactivation-complete subscribed (`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/resources/application.yml:121`) with no sender in the snapshot.

## Fix pass 2 (2026-10-08)
- Quality OS ignores reopen and lineage (ISS-SERVICE-44): `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/application/impl/InboundEventProcessingServiceImpl.java:119-160`; `.../infrastructure/persistence/ComplaintResolutionLedgerEntity.java:75-76` (column never set); `.../domain/event/inbound/ComplaintResolutionSignal.java:28-30`; `SRS/domain/model/WithinTatGuard.java:21-33`.
- Dormant verification path: `SRS/application/impl/ComplaintTaskServiceImpl.java:114-155`; `SRS/application/impl/VerificationServiceImpl.java:125-190` (telemetry stub, log-only prompt), `:197-275` (timeout resolves, customer unverified); `EventBridgeTaskScheduler.java:25-29`; defaults `SupportResolutionParameters.java:78-81`.
- Duplicate check (ISS-SERVICE-45): `TSN/Controllers/v1/KaptureTicketController.cs:754-795, 1016-1060`; `TSN/Services/TicketService.cs:2592-2638` (open records; legacy task status 2 or 3 counts as not live).
- Direct reopen default source: `tickets-service-net/i2e1-tickets/Tickets/Models/ReopenTicketRequest.cs:8`; `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/TicketApiService.kt:15-18`; window `TSN/Services/TicketService.cs:1388-1397`.
- Repeat count in compensation: `CJ/service/impl/TicketService.java:96-125, 208-249`.
- First response built at both ends: `TAS/application/impl/RestoreCandidateServiceImpl.java:210-222`; `TASR/application.yml:634`; `SRSR/application.yml:128`; `SRS/application/impl/InboundEventProcessingServiceImpl.java:465-498`.
- Reassigned card line: `TAS/domain/model/ReasonCode.java:28`; `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:602-604`.
- Customer turnaround time not restarted on reopen: `TSN/Utilities/Utils.cs:415-506`; `TSN/Services/TicketService.cs:1360-1470, 2855-2921`.

## Fix pass 3 (2026-10-08)
- ISS-SERVICE-46: `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json:254-261`; `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapFailedScreen.kt:93-101`; `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/NetBoxSwapViewModel.kt:395-405, 457-465`; `Technician-App/app/src/main/assets/netbox_swap_labels_hi_en.json:206-213`; `SRS/application/impl/DeviceSwapServiceImpl.java:303-326` (log and metric only).
- ISS-SERVICE-47: polling `wiom-csp-app/.../swap/NetBoxSwapViewModel.kt:425-486` (stops at first not-confirmed or no-data `:466-478`), self-attest timer `:498-531`, refused retry `:604-610`, refused self-attest `:561-567`; `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/NetBoxSwapViewModel.kt:350-401, 501-527`; server `ACS/application/impl/DeviceSwapSagaServiceImpl.java:181-196, 239-257`; `ACS/domain/service/DeviceSwapGuards.java:76-81`.
- ISS-SERVICE-48: `Technician-App/core/common/.../composables/LotterySunsetScreen.kt:121-149, 211-234` (hard-coded); navigation on tap `Technician-App/app/src/main/java/com/wiom/technician/navigation/TechnicianNavHost.kt:456-465`; gateway wallet route with no caller `GW/wallet/controller/TechnicianWalletController.java:48-55` (sweep agent).
- ISS-SERVICE-49: `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json:438-452`; button goes home `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:1432-1437`; server resolves on commit `DeviceSwapServiceImpl.java:268-297`.
- ISS-SERVICE-50: `wiom-csp-app/feature/home/.../ui/feed/TaskCard.kt:480-481`; `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:590-593`; `csp-os-yaml/services/csp-tas-service/src/main/resources/i18n/restore-timeline-messages.properties:176-186` (read).
- ISS-SERVICE-51: `HomeViewModel.kt:3619-3621, 4533-4591, 2760-2815`; `AppNavGraph.kt:265-266, 368-373` (sweep agent).
- ISS-SERVICE-52: `TechnicianNavHost.kt:456-465` (read); `Technician-App/.../restore/RestoreDrilldownViewModel.kt:174-191`.
- ISS-SERVICE-53: `install_labels_v1.4_hi_en.json:50-57` (contact hint); `home_labels_hi_en.json:426-433`; `netbox_swap_labels_hi_en.json:234-249`; recall push `csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:191-201`; abandon with no caller (search of both apps).
- Unresolved-close reasons: `TAS/domain/model/UnresolvedReasonCode.java` (read); `SRS/domain/model/UnresolvableReason.java`.
- Long-open clock: `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/infrastructure/persistence/ComplaintResolutionLedgerRepository.java:97-110` (read).

## Fix pass 4 (2026-10-08)
- Helpline half-record is a Kapture record: `ivr-service/src/main/java/com/wiom/customer/inbound/domain/entity/CallFlowQueueConfig.java:23-54` (half-record title, folder, queue); `ivr-service/src/main/java/com/wiom/customer/inbound/application/service/impl/CustomerIvrCallServiceImpl.java:87-114`; `ivr-service/src/main/java/com/wiom/partner/applications/service/KaptureHalfTicketPolicy.java:14-23`; legacy webhook create and queue rules `TSN/Controllers/v1/KaptureTicketController.cs:247-491, 754-795`; `TSN/Utilities/KaptureTicketManagementUtil.cs:10-51`.
- Carry fee on the swapped-in Netbox: `ACS/application/impl/CarryFeeAccrualServiceImpl.java:76-81` (IDLE, CUSTODIED only); `ACS/application/impl/CarryFeeLifecycleServiceImpl.java:49` (open skipped when already set); `ACS/application/impl/CarryFeeSummaryServiceImpl.java` (report).
- Diagnose: `TAS/domain/model/DiagnosisFaultCode.java:4-7`; `TAS/domain/service/AllowedActionsResolver.java` (IN_PROGRESS); `RestoreCandidateServiceImpl.java:687-714`.
- Improper installation title: `SRSR/db/migration/V19__create_ticket_type_registry.sql:24-26` (comment); `SRS/application/KaptureProblemMapper.java:38-57` (absent); `TicketTitleSyncServiceImpl.java:179-183` (not carried).

## Fix pass 5, cross-folder (2026-10-09)
- Recharge closing: `customer-java/src/main/java/com/wiom/service/impl/TaskExecutionService.java:519-536` (sends only the second-version recharge message); `TSN/StartUpClass/BootsStrapServices.cs:241-287` (older message closes all of a type; second version closes pickup and cash-collection); no sender of the older key in the snapshot (search of all repositories).
- Paused connection to intake: `SRS/infrastructure/client/ConnectionLifecycleClient.java:108-133`; `SRS/application/impl/ComplaintServiceImpl.java:325-326`; hand-off named in `recharge-to-isp-renewal/00-core.md` §8.

## Cross-folder fix pass (2026-10-10)
- Core §8: the recharge-to-isp-renewal row split into Out (the chat's plan-expired gate, step 1) and In (recharge subtypes, the recharge message), matching that folder's §8; the after-install row names address-to-install and the legacy service record the chat creates (02-lifecycles Legacy service record, (new) → OPEN).
- Connection meanings (REQUESTED until *allocation accepted*, then PENDING_INSTALL): `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:239-270`.
- Actor renamed Wiom CX team (shared naming decision, 2026-10-10).

## Terminology rulings, part 2 (2026-10-14)
- S1, Connection Validation Service: the code's repository is `connection-validation-service`; Support Resolution OS reads its address from `CVS_SERVICE_URL` (`csp-os-yaml/services/csp-support-resolution-service/src/main/resources/application.yml:203`). The repository name now sits in the terminology file's Identifier column (owner D3, 2026-10-14).
- N1, Carry Fee Idle Days Threshold: Asset Custody OS binds it from `IDLE_THRESHOLD_DAYS`, code default 7 (`csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:171`).

## Sweep (2026-10-14)
- Urgent buffer and Overdue Time Buffer units and `code default`: as "Restore urgency" above (`EsRestoreParameters.java:26-27`; `TASR/application.yml:680-681`; `RestoreCandidateServiceImpl.java:113-120, 377-389`).
- Customer-rating pass mark 4.3: `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/infrastructure/config/QualityParameters.java:76`; bound with no fallback at `csp-os-yaml/services/csp-quality-service/src/main/resources/application.yml:190`; read in `DailyMetricSnapshotServiceImpl.java:260, 468`.
- Task scheduler and TAS's scheduler share a variable name: `SRSR/application.yml:261` (`AWS_SCHEDULER_ENABLED:true`); `TASR/application.yml:536` (`AWS_SCHEDULER_ENABLED:false`), a different setting (recharge-to-isp-renewal's "TAS scheduler"). TAS's restore timers check only `RESTORE_SCHEDULER_ENABLED` (`TASR/application.yml:543`; `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/infrastructure/scheduling/EventBridgeThresholdScheduler.java:61`).
- The swap fails on a deactivation start, not on the connection deactivated: as "Netbox swap" above (`ACS/application/impl/InboundEventProcessingServiceImpl.java:50-81`).
- Newer record service = `ticket-service-java` (System Terminology §9; owner T24, TP-S4).

## Revise 2026-10-14

Read directly by the author unless marked "(notes)": a helper's pointer notes in `notes/`, with the lines behind each
claim the folder makes opened by the author.

### Title check and shadow mode (ISS-SERVICE-26; 02-lifecycles Service task; step 2)
- Unknown title refused when shadow mode is off: `SRS/application/KaptureProblemMapper.java:66-93` (blank → "other" `:67-69`; registry `:77-82`; shadow branch `:85-88`; refusal `:89-91`); field `SRS/infrastructure/config/SupportResolutionParameters.java:46-48` (plain boolean, `code default` false); base config `SRSR/application.yml:186` (no fallback).
- Mapping runs before any write: `SRS/application/impl/ComplaintServiceImpl.java:164-195` (both paths map first), record written `:285-303`; request class redirect `:328-339`; class maps `:69-143`.
- Legacy notice logs the response and never retries: `TSN/Utilities/Utils.cs:556-609` (`NotifyComplaint`), reopen notice `:615-656`; eligible types and CSP queue `:543-555`.
- Registry seeds (three texts) and the improper-installation comment: `SRSR/db/migration/V19__create_ticket_type_registry.sql:23-30`.
- Title change maps through the same mapper: `SRS/application/impl/TicketTitleSyncServiceImpl.java:163-200` (live task), `:239-246` (no task); finished-or-out-of-model statuses `SRS/domain/model/TicketTitleChangeGuards.java:25-31` (RESOLVED, PENDING_VERIFICATION, CLOSED, UNRESOLVABLE, INTAKE, RECLASSIFIED_TO_PLATFORM).

### State machines and enums re-read (no change)
- `SRS/domain/model/ComplaintStatus.java:3-14`; `SRS/domain/model/TaskStatus.java:3-9`; `TAS/domain/model/CandidateState.java:3-15`; `TAS/domain/model/ThresholdState.java:3-7`; `TAS/domain/model/VerificationResult.java:3-10`; `TAS/domain/service/RestoreCandidateStateMachine.java:55-140`.

### Technician App restore drilldown
- No start step: `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownScreen.kt:604-610` (`ctaFor`: resolve only); `START_WORK` reachable only through `onStartWork` with no producer.
- State display map (COMPLETED and CANCELLED → resolved, unknown → verification pending): `.../restore/RestoreState.kt:19-38`.
- Load does not accept (despite the name): `.../restore/RestoreDrilldownViewModel.kt:76-115` (attention acknowledgement only).
- Resolve fire-and-forget and the celebration: `.../restore/RestoreDrilldownViewModel.kt:169-191`; `RestoreDrilldownScreen.kt:573-584`.
- Call: `.../restore/RestoreDrilldownViewModel.kt:138-164` (masked number when the app's IVR flag is on and an IVR PIN was fetched, else the customer's number).

### CSP app swap
- One tap runs the gate check and the swap request: `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/NetBoxSwapViewModel.kt:357-421` (`onPhysicalSetupAcknowledged` → `performGateCheck` → `confirmPhysicalSwap`); a missing old Netbox ID returns silently on "Initiating swap" `:373`.
- Help: `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapHostScreen.kt:53,110,122,126,147` (analytics only); screens with no Help `:114,129-140,150-174`; `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapHostScreen.kt:51,103,117,122,146` (empty handler).
- Scanner unavailable opens a sheet the CSP app never mounts: `NetBoxSwapViewModel.kt:286-288`; host `NetBoxSwapHostScreen.kt:67-99` (no manual-entry sheet); `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/ScannerScreen.kt:181-189`.
- Old Netbox ID from navigation or the swap context: `NetBoxSwapViewModel.kt:45-46, 61-70`.
- Scan-success step never set (both apps): `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/NetBoxSwapViewModel.kt:268-275` (scan goes straight to setup); only the enum and the host branch name it (repository search).

### Restore drilldown display (CSP app)
- `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreModels.kt:28-50` (COMPLETED and CANCELLED → resolved; unknown → verification pending).
- Plan-inactive notice and kit list rendered from server keys: `.../restore/RestoreDrilldownContent.kt:246-276`; proof section gated `:277-298`.
- Closure contact hint: `RestoreDrilldownContent.kt:326`; `wiom-csp-app/app/src/main/assets/install_labels_v1.4_hi_en.json:54-57` ("Installation complete").
- No CTA on the feed card: `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt:56`.

### Past work and history
- Archive: `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:96-108` (age-based, terminal or not), `:224-241` (inline window), `:263-276` (never-archived families: pickup and recharge only); window `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/config/FeedWindowProperties.java:39` (7 days) and `csp-os-yaml/services/csp-gateway-service/src/main/resources/application.yml:360`; TAS retention `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/aggregation/config/TasParameters.java:75` (30 days, no binding in the base config).
- Technician feed scoped to the member: `HomeFeedService.java:325-331`. The Technician App has no archive (repository search for "archive").
- The customer app has no list of records (repository search for ticket-list screens and calls).

### Chat entry (notes: `notes/chat-raised-problem.md`)
- Enhanced chat on by `code default`: `booking-service-java/src/main/resources/application.yml:352`; pipeline `booking-service-java/src/main/java/com/wiom/service/enhancedchat/impl/EnhancedChatService.java:44-86` (free text kills an active session `:53-57`); angry sentiment ignored for internet problems `booking-service-java/src/main/java/com/wiom/service/enhancedchat/impl/FrustrationEscalationService.java:16-27`; repetition breaker `booking-service-java/src/main/java/com/wiom/service/enhancedchat/impl/RepetitionBreakerService.java:123-152`.

### 01-actions.md rebuild (2026-10-14)
Rows built from the interface inventory (`interfaces/*.md`, each row's **Ends as**); the lines behind each claim:
- Customer chat CTAs and their server side (notes: `notes/chat-raised-problem.md` §2): `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:2187-2476` (create `:2312-2335`, direct reopen `:2244-2255`, chat reopen `:2287-2299`, still facing `:2413-2424`, create-new dialler `:2194-2198`, rating `:2468-2476`), `:3420-3448` (call card; masked number flag); flag `code default` `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/AppRemoteConfig.kt:11`; booking side `booking-service-java/src/main/java/com/wiom/service/complaint/impl/ComplaintCallbackService.java:40-174`, `ComplaintTicketCreationService.java:37-93`; create body and titles `booking-service-java/src/main/java/com/wiom/client/ticket/dto/CreateTicketRequest.java:26-68`, `booking-service-java/src/main/java/com/wiom/domain/enums/TicketSubType.java:14-15`; app reads `status` `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:595-608` against `booking-service-java/src/main/java/com/wiom/dto/complaint/CreateComplaintTicketResponse.java:13-24` (ISS-SERVICE-60); controller answers 200 `booking-service-java/src/main/java/com/wiom/controller/bookingV2/ComplaintCallbackController.java:38-44`.
- Still-facing workflow name has no handler: `tickets-service-net/i2e1-tickets/Tickets/Models/WorkflowNames.cs:16` (declared); `TSN/Services/TicketService.cs:2854-2919` (reopen workflow picks other names); search of booking, message orchestrator and customer backend for the name (ISS-SERVICE-59).
- Legacy reopen and close need only a token: `TSN/Controllers/v1/TicketController.cs:660-712` (reopen), `:890-939` (close; any status but CLOSED `TSN/Services/TicketService.cs:1078-1084`); default reopen source `TSN/Models/ReopenTicketRequest.cs:5-9` (ISS-SERVICE-09).
- Rating (notes §3): `customer-java/src/main/java/com/wiom/controller/RatingController.java:18-52`; `customer-java/src/main/java/com/wiom/service/impl/PartnerRatingService.java:41-113` (ticket identifier sent); gateway drops it `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/qualityrating/service/QualityRatingForwardService.java:45-104` (read). Resolved workflow carries the identifier `TSN/Services/TicketService.cs:1266-1295`; customer-typed rating path `booking-service-java/src/main/java/com/wiom/service/enhancedchat/WorkflowDispatchService.java:154-162, 204-233`.
- Support chat is the pre-booking chat (notes §1): `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/components/AppBarViewModel.kt:18-56`; `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/SupportChatPagesDefaultConfig.kt:3-28`; `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/navigation/BookingNavGraph.kt:5105-5131`; `CustomerApp-KOTLIN/feature/support_chat/src/main/java/com/wiom/feature/supportchat/viewmodel/SupportChatViewModel.kt:266-328`.
- Chat entry for installed customers: `CustomerApp-KOTLIN/app/src/main/java/com/wiom/app/AppViewModel.kt:334-343`; flow start and gates `booking-service-java/src/main/java/com/wiom/service/enhancedchat/WorkflowDispatchService.java:119-181`; states `booking-service-java/src/main/java/com/wiom/config/workflow/CustomerStateIntentWorkflowMapping.java:33-131`; version gate `booking-service-java/src/main/resources/version-gates.yml:6-7`.
- CSP app Resolve chain and failures (notes: `notes/resolve-and-call.md` §1): `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3028-3073` (accept or take-back first, failure toasts, no rollback); entry `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:459-468, 717-730, 1127-1160`; dialog text `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:174-181`; take-back lands ACCEPTED `TAS/domain/service/RestoreCandidateStateMachine.java:119-120` (ISS-SERVICE-55).
- Executor sheet: `HomeViewModel.kt:2683-2812` (read: optimistic morph and toast before the calls; on failure a toast and a feed refresh).
- Recharge-expired notice and kit list (notes §2): `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/service/IssueTypeLabels.java:25-41`; `RestoreFacadeService.java:180-186`; CSP app `RestoreDrilldownContent.kt:246-276` (read), text `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:462-469`; Technician App detail model without the fields `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/service/RestoreApiService.kt:57-78`; drilldown `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownScreen.kt:323-345` (ISS-SERVICE-57).
- Calls and IVR flags (notes §3): CSP app `HomeViewModel.kt:1140-1192`, flag `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrFeatureFlag.kt:29-30`; Technician App `RestoreDrilldownViewModel.kt:138-164` (read), flag `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/ivr/IvrFeatureFlag.kt:28-29`; IVR service flag `ivr-service/src/main/resources/application.yml:198-199` (no fallback) and `ivr-service/src/main/java/com/wiom/userconnection/application/config/IvrRoutingProperties.java:11` (plain boolean: `code default` off) (read); shown pair `ivr-service/src/main/java/com/wiom/userconnection/application/service/impl/PinRegistryServiceImpl.java:104, 143-200, 604-618`; bridge bypass `ivr-service/src/main/java/com/wiom/userconnection/application/service/impl/CallServiceImpl.java:51-62, 114-124` (read).
- Diagnose sheet unreachable (notes §4): `TaskDrilldownScreen.kt:282, 1181-1184, 1387-1393`; `RestoreDrilldownContent.kt:90`.
- Technician feed and drilldown checks (notes §5): `HomeFeedService.java:325-331`; `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/service/HomeFacadeService.java:96-129`; `RestoreFacadeService.java:105-128`; `TAS/application/impl/RestoreCandidateServiceImpl.java:716-725`.
- Timeline in both apps: `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownScreen.kt:302-320` (read); past-issues field sent by no gateway code (search of the CSP gateway for it).
- Service task logs: `SRS/infrastructure/persistence/EscalationLogEntity.java`, `SRS/infrastructure/persistence/VerificationLogEntity.java` (exist); no interface reads them (interface inventory; Wiom Hub search for a service-task page).
- Swap screens: interface rows in `interfaces/csp-app-2.md` to `-7.md`, `technician-app-1.md` to `-3.md`; Help and one-tap chain (notes §6) as "CSP app swap" above; Technician App manual photo always empty `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapCameraScreen.kt` (`lastBitmap` never written, interface row); photo never sent `NetBoxSwapViewModel.kt:280-284` (CSP app).

## Fix pass 1 of the revise (2026-10-14, checker leads)

All read directly by the author in the snapshot. Prefixes as at the top.

### Rating path (lead 1; ISS-SERVICE-61, ISS-SERVICE-41; 01-actions Customer: rate the resolution; 02-lifecycles Measures; step 7 §3, §6; core §7 item 7)
- Sender account, record and stars from the body; no token read: `CJ/controller/RatingController.java:26-52`. Only filters: `CJ/filter/FilterConfig.java:11-19` (path rewrite), `CJ/config/WebConfig.java:46-60` (CORS); a search of `customer-java/src` for security filter chains, interceptors and once-per-request filters finds none.
- Forward after the save whatever its result, fresh event id, current CSP from the customer record: `CJ/service/impl/PartnerRatingService.java:41-54` (forward outside the success check `:47-51`), `:89-112` (`UUID.randomUUID()` `:99`, `getLcoAccountId()` `:94-96`, record id sent `:102`); client `CJ/client/cspquality/CspQualityServiceClient.java:15-16`.
- CSP gateway: request type has no record field `GW/qualityrating/dto/ForwardRequest.java:7-13`; CSP from the CSP id, latest connection, forward `GW/qualityrating/service/QualityRatingForwardService.java:45-108`; route `GW/qualityrating/controller/QualityRatingController.java:14-26`.
- Quality OS: dedupe on event id only, one stored row per rating `Q/application/impl/InboundEventProcessingServiceImpl.java:293-325`; average of the latest 500 `Q/infrastructure/persistence/CustomerRatingRecordRepository.java:22-36`.
- App: rating screen opens for any message's record id `APP/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:2467-2476`; account from the session `APP/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:418-438`; route `APP/core/network/src/main/java/com/wiom/core/network/CustomerApiService.kt:145-148`.

### Resolution score rows (lead 2; ISS-SERVICE-62; 02-lifecycles Measures; step 5 §3, §4; core §7 item 7, §8)
- Row from the quality signal (platform excluded): `Q/application/impl/InboundEventProcessingServiceImpl.java:100-160`; row from the breach signal ("the only inbound event that fires while a complaint is still open"): `:688-725`; still-open correction needs a row: `:390-406`, and its flag is read by no live metric (fix pass 4); reclassification nulls an existing row: `:219-237`. No other creator (search of `csp-quality-service/src/main/java` for the entity's constructor and `save`).
- Every metric query reads only these rows: `Q/infrastructure/persistence/ComplaintResolutionLedgerRepository.java:56-128` (timeliness denominator `:59-73`, numerator `:76-87`, long-open `:96-109`, window count `:112-123`).
- Breach timer armed only for the cohort pairs with a CSP executor, on the callback scheduler: `SRS/application/impl/ComplaintServiceImpl.java:502-514`; `SRSR/application.yml:273` (`CALLBACK_SCHEDULER_ENABLED:false`).

### Platform executor reach (lead 3; ISS-SERVICE-13; core §1, §2, §4, §5, §7 item 4, §8; step 2 §1–§3; step 5 §2; 01-actions Platform executor; 02-lifecycles Service task)
- Title map has no outage or telemetry entry: `SRS/application/KaptureProblemMapper.java:38-57`; registry then refusal or "other": `:66-93`. Seeds: `SRSR/db/migration/V19__create_ticket_type_registry.sql:23-30`.
- Problem type used only when sent: `SRS/application/impl/ComplaintServiceImpl.java:164-195`; the class map naming the two system-anomaly problem types: `:69-92`.
- The only intake sender sends a problem type only for shifting: `TSN/Utilities/Utils.cs:556-609`; URL `:533-539`. Search of the snapshot's code (not specs) for the intake route: only `Utils.cs`; TAS's adapter calls other routes (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/infrastructure/adapter/HttpSrOsAdapter.java:25, 39, 48`).
- Reclassify route has no caller: `SRS/api/TaskController.java:62-65`; search of every snapshot repo for "reclassify" outside Support Resolution OS (none).

### Legacy compensation path (lead 4; ISS-SERVICE-23; step 7 §3, §4; core §2, §7 item 7; 01-actions Messages; 02-lifecycles Legacy service record)
- Older path on the older record model: `tickets-service-net/i2e1-tickets/i2e1-core/services/CoreTicketService.cs:28-62` (10-minute queue), `:65-128` (`VerifyTicket` → benefits for the older inactive-NAS type), `:130-175` (`assignBenefitsToCustomerAndSendNotification`), `:278-287` (queue seeded from older-model records), `:604, 788-790, 1035-1066` (`UpdateTicket` → `OnUpdation` → `OnResolution`).
- No caller: search of `tickets-service-net/i2e1-tickets/Tickets/` for `CoreTicketService` (none) and of `i2e1-core` for other callers of `UpdateTicket`/`OnResolution` (only the same file). The current record is the DynamoDB `Ticket` (e.g. `TSN/Services/TicketService.cs:797-815`).
- Customer backend's call commented out: `CJ/service/impl/TicketService.java:147-151` (`extendPlanIfEligible` commented at `:148`).

### Hand-off auto-reassigns (lead 5; ISS-SERVICE-12; step 5 §2, §3; 02-lifecycles Service task, Assignment, Restore task)
- Tier 0 needs ASSIGNED: `SRS/application/impl/EscalationServiceImpl.java:98-104`; tier 1 skips before the deadline and at the maximum, else ESCALATED from any active status `:183-200`.
- Hand-off below the limit calls the auto-reassign routine: `:280-346` (`:333-337`); the routine marks REASSIGNED from any task status, counts and emits with no executor: `:415-450`.
- TAS cancels the CSP's live restore task and creates none without a CSP executor type: `TAS/application/impl/InboundEventProcessingServiceImpl.java:229-267`.

### Help page (lead 6; 01-actions CSP owner; step 3 §2; step 6 §5; ISS-SERVICE-56; interfaces `csp-app-5.md`)
- Menu item: `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:766-783`; navigation `CSPA/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:481`; Help page `CSPA/feature/support/src/main/java/com/wiom/csp/feature/support/ui/SupportHomeScreen.kt:78-97`; graph and hosted page `CSPA/feature/support/src/main/java/com/wiom/csp/feature/support/navigation/SupportNavGraph.kt:23-39`; labels `CSPA/app/src/main/assets/home_labels_hi_en.json:2-5, 110-113, 146-153` ("Help"; the netbox label file has "Support" at `netbox_labels_v1.2_hi_en.json:1394-1397`).
- Technician App restore drilldown has no Help or support item: search of `TECH/RestoreDrilldownScreen.kt`.

### Wiom Hub customer detail tabs (lead 7; 01-actions Wiom CX team; core §2, §3, §9; step 6 §5; interfaces `wiom-hub.md`)
- Tabs: `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerDetails.tsx:80-106`.
- Network Diagnostics: `.../NetworkDiagnostics.tsx:37-39` (permissions), `:150-195` (live speed test), `:203-235` (band steering), `:241-275` (channel optimisation, eligibility); calls `wiom-hub/src/api/customer.ts:501-503, 516-518, 529-531, 543-556, 574, 588-590`.
- Customer Chat: `.../CustomerChat.tsx:67, 84, 176, 337-353`; `wiom-hub/src/api/messageOrchestrator.ts:112-118`.

### Add a team member (lead 8; 01-actions CSP owner; step 3 §2; interfaces `csp-app-4.md`, `csp-app-5.md`)
- `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1672-1712`; sheet `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreExecutorSheet.kt:56-71` (pre-select the new member), `:122-133`; drilldown inline link `.../RestoreDrilldownContent.kt:415-418` (`onAddMemberClick`); `TaskDrilldownScreen.kt:1404-1407`; repository `CSPA/core/data/src/main/java/com/wiom/csp/core/data/repository/RealTeamRepository.kt:40-48`; labels `restore_labels_v1.0_hi_en.json:218-221`, `team_labels_hi_en.json:226-229`.

### Rating closes an open record (lead 9; 02-lifecycles Legacy service record; step 7 §1, §2; 01-actions rate row)
- Close takes any status but CLOSED: `TSN/Services/TicketService.cs:1070-1084`; route `TSN/Controllers/v1/TicketController.cs:892-939`; rating opened from any message `ChatViewModel.kt:2467-2476`.

### Two 48-hour clocks (lead 10; ISS-SERVICE-63; 02-lifecycles Chat session, Measures; 01-actions; steps 1 and 7; terminology)
- Gate C from the last modified time: `BSJ/service/complaint/impl/ComplaintGateOrchestrationService.java:204-215, 366-375`. Legacy reopen from the resolution time: `TSN/Services/TicketService.cs:1388-1399`.

### Exiting CSP (lead 11; ISS-SERVICE-64; step 2 §1, §2; step 5; core §4, §8; 02-lifecycles Service task, Restore task)
- TAS refuses: `TAS/application/impl/RestoreCandidateServiceImpl.java:58-64`; handler propagates the refusal `TAS/application/impl/InboundEventProcessingServiceImpl.java:40-44`; exit list in memory `TAS/infrastructure/adapter/InMemoryExitStateAdapter.java:9-23`, filled by exit-stage changes `TAS/application/impl/InboundEventProcessingServiceImpl.java:299-310`.
- Support Resolution OS assigns before and regardless: `SRS/application/impl/ComplaintServiceImpl.java:475-500`.

### IVR PIN take-back hedge (lead 12): `ivr-service/src/main/java/com/wiom/userconnection/infra/PinRegistryController.java:98-120` (route); no subscription in `ivr-service/src/main/resources/application.yml`.

### Lead 13 (severities on cited ids), lead 14 (frequency unknowns removed from steps 2, 4, 6, 7), lead 15 (one home: shadow mode in 02-lifecycles Service task; IVR connection flag in 02-lifecycles IVR PIN; swap callback dead end in step 6 §3), lead 16 (resolution score row): no new code read beyond the above.

## Fix pass 2 of the revise (2026-10-14, cross-folder leads)

Read directly by the author. Adds `inventory-service@bc0b020c9` to the refs read. Prefix `INV` = `inventory-service/src/main/java/com/wiom/inventory/`; `HUB` = `wiom-hub/src/`.

### Wiom Hub swap (major lead; ISS-SERVICE-65; 01-actions Wiom CX team "Wiom Hub: swap the Netbox"; 02-lifecycles Netbox swap intro, Netbox custody intro; step 6 §1, §2, §3, §5, §6, §7; core §1, §2, §3, §5, §7 item 8, §8; terminology "Wiom Hub swap", "inventory system"; interfaces `wiom-hub.md` added row)
- Sender, Wiom Hub: "Change Device" beside the NAS ID field, behind permission `CUSTOMER_MODULE_CHANGE_DEVICE`, hidden for archived customers: `HUB/containers/user-search/customer/customer-detail/CustomerInfo.tsx:936-958, 1082`; permission group `HUB/constants/appPermissions.ts:42, 502`. Dialog (old Netbox typed twice, new Netbox): `CustomerInfo.tsx:416-421, 430-445, 1137-1256`; confirm dialog (fault reason, type "yes"): `:1257-1380`; handler `:454-491` (payload `fromDeviceId`, `toDeviceId`, `reason`, `swappedBy` = staff email; success toast "NAS swap completed successfully" on HTTP 200; errors show the server message). Page mount: `CustomerDetails.tsx:93` (the `customerId` prop goes into the path).
- Call: `HUB/api/customer.ts:434-445` → `POST {inventory}/api/v1/partners/{partnerId}/devices/swap` (the older direct call to the Netbox remote service is commented out at `:436`).
- Receiver, inventory system: route `INV/infra/controller/PartnerDeviceController.java:64-68` (path id unused); open route `INV/infra/security/SecurityConfig.java:40`; request `INV/application/dto/DeviceSwapRequest.java:7`. Service `INV/application/services/DeviceSwapService.java:38-89`: same-device refusal `:41-43`; both must exist `:45-54`; old-Netbox status check commented out `:48-50`; new one not in transit `:56-58`; new-Netbox status check commented out `:59-61`; same CSP `:63-65`; Netbox remote service call `:67-75` (`INV/infra/clients/wiomRouter/InventoryClient.java:35-36`, host `inventory-service/src/main/resources/application.yml:105-106`); inventory move `:77-78`, `INV/domain/service/DeviceSwapDomainService.java:8-13`, `INV/domain/entity/DeviceEntity.java:154-158, 168-173`; audit `:80-88`; event `:89` (routing key `inventory.device.swapped`, `inventory-service/src/main/resources/application.yml:204-206`; `INV/application/Event.java:47`). Unused status rules `INV/domain/enums/InventoryStatus.java:84-96`.
- Readers of *device swapped*: search of the whole snapshot for `inventory.device.swapped`, `device-swapped`, `INVENTORY_DEVICE_SWAPPED`: only the legacy installation service, `installation/I2E1-WEB/Tasks/Utilities/RabbitMq/RabbitMqListenerService.cs:234-253, 288-372` (closes an open older pickup task for the old Netbox as customer recovered), binding `installation/I2E1-WEB/Tasks/appsettings.json:87-88`, constant `installation/I2E1-WEB/Tasks/Constants/Constants.cs:474`. The bridge service binds only dispatch, approval and return: `csp-os-yaml/services/csp-bridge-service/src/main/resources/application.yml:31-90`. The customer backend's `CUSTOMER_DEVICE_SWAPPED` is a different message on its own queue (`CJ/service/handler/CustomerSqsHandler.java:127-128`), not this event.
- Other side, Asset Custody OS: its swap starts only from Support Resolution OS's swap request (`csp-os-yaml/services/csp-support-resolution-service/.../application/impl/DeviceSwapServiceImpl.java:168`; `ACS/domain/event/inbound/DeviceSwapRequest.java:9`); commit moves custody `ACS/application/impl/DeviceSwapSagaServiceImpl.java:346-389`. Recovery start picks the Netbox by current connection: `ACS/application/impl/InboundEventProcessingServiceImpl.java:46-79`. Carry fee runs on CUSTODIED and IDLE: `ACS/domain/service/NetboxCustodyStateMachine.java:195-197` (`isIdleEligible`).
- Handler × state for "the Wiom Hub swap moves no custody": the inventory system's swap reads and writes only its own device rows in every device status (status checks commented out), and no Asset Custody OS handler reads *device swapped*; so in every Netbox custody state the custody record is unchanged.

### Bulk outage-compensation plan (minor lead; core §2 Customer row, §7 item 7, §8 `outage-flow` row; step 7 §3, §5; terminology link)
- Staff portal route `CJ/controller/PortalController.java:38-40, 64-128` (shared password in code, `:39`, checked at `:168`); portal page `customer-java/src/main/resources/static/portal/index.html:283`. Plan creation `CJ/service/impl/PayGMigrationOrchestrationService.java:259-327`: plan code `outage_free_plan` by days, payable amount 0, normal online plan activation `:311`, then `CUSTOMER_RECHARGED_V2` to the ticket queue with comment "Outage compensation plan applied" `:313-324`. The legacy tickets service's handling of that message is the recharge message already cited (closes only pickup and cash-collection records). Nothing links the route to a legacy service record or a service task, and it gives plan days, not the resolution bucket's hours: ISS-SERVICE-23 (High) stands.

### DAMAGED end state (minor lead; 02-lifecycles Netbox custody)
- Generic machine: DAMAGED in the terminal set `ACS/domain/service/NetboxCustodyStateMachine.java:120-123`; warehouse return accepts every state but RETURNED `:140-153`, called from `ACS/application/impl/CustodyStateServiceImpl.java:356`. RETURNED's only exit is the re-dispatch move to WIOM_INVENTORY `:166-170`; netbox-recovery (the lifecycle's home) keeps RETURNED as an end state.

### Restore scheduler (minor lead; terminology "restore scheduler", "task scheduler"; 02-lifecycles Restore urgency, Measures; step 3 §3, §4; core §7 item 3)
- `TASR/application.yml:533-546`: `aws.scheduler.enabled` = `AWS_SCHEDULER_ENABLED` fallback false (`:536`); `aws.scheduler.restore-enabled` = `RESTORE_SCHEDULER_ENABLED` fallback true (`:543`). Binding `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/config/SchedulerProperties.java:23, 52-53`. The restore urgency, overdue and nudge timers read only the restore flag: `TAS/infrastructure/scheduling/EventBridgeThresholdScheduler.java:13-57` (create), `:61, 91` (guard); single implementation of the port, used by `TAS/application/impl/RestoreCandidateServiceImpl.java:49`.

## Fix pass 3 of the revise (2026-10-15, round 1 grader leads)

All read directly by the author in this pass. `QR` = `csp-os-yaml/services/csp-quality-service/src/main/resources/`;
`COMP` = `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/`;
`TASX` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/`.

### Unresolvable ends count as long-open (P3-L1, critical; ISS-SERVICE-66, ISS-SERVICE-62; 02-lifecycles Service task UNRESOLVABLE row and Measures and clocks; step 4 §2, §3, §4, §6; step 5 §3, §6; core §2, §5, §7 item 7, §8)
- Sender, connection deactivated: `SRS/application/impl/InboundEventProcessingServiceImpl.java:91-215` (finds every non-terminal task for the connection `:106-108`; shifting is set UNRESOLVABLE directly with no quality signal `:125-146`; otherwise outcome UNRESOLVABLE, assignment closed, quality signal with `resolvedAt` null `:182-210`, comment `:201`). Deactivation event subscribed at `SRSR/application.yml:109`, handler route `SRS/api/InboundEventController.java:47-64`; emitter `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/domain/event/outbound/ClConnectionDeactivated.java` (sender paths as in 02-lifecycles Connection).
- Sender, unresolved close: `SRS/application/impl/InboundEventProcessingServiceImpl.java:652-695` (only the three direct-close subtypes `:80-84`, `:675-682`), `:797-867` (`resolvedAt` null in the signal `:855`, though the task record stamps it `:814`). TAS limits the action to the same subtypes `TASX/restore/domain/service/RestoreCandidateGuards.java:27, 86-87`.
- Other quality-signal senders all carry a resolution time: `SRS/application/impl/InboundEventProcessingServiceImpl.java:423-450` (system check), `SRS/application/impl/ComplaintServiceImpl.java:709-736` (customer confirmed), `SRS/application/impl/VerificationServiceImpl.java:299-325` (timeout), `SRS/application/impl/ResolutionFinalizer.java:151`; recompute `SRS/application/impl/InboundEventProcessingServiceImpl.java:561-634` returns early when the task has no resolution time `:586-597`; no sender of its trigger event in the snapshot (search for `DATA_QUALITY_DIAGNOSTIC` across `csp-os-yaml/services`: only Support Resolution OS's own inbound classes).
- Receiver: `Q/application/impl/InboundEventProcessingServiceImpl.java:89-116` (platform executor skipped `:99-104`), upsert `:119-161` (row keyed by task `:138-140`; resolution time copied `:151`; turnaround flag kept only for RESOLVED `:134-136`; exclusion by subtype `:168-173`, list `QR/application.yml:249`); breach signal makes or stamps the row and the upsert never clears the stamp `:688-731`.
- Long-open query: `Q/infrastructure/persistence/ComplaintResolutionLedgerRepository.java:97-110` (`resolved_at IS NULL OR resolved_at > opened_at + 48h`; no outcome column read). Timeliness: denominator `:60-74` (unresolved rows only with a breach stamp), numerator `:77-89`. Old long-open query `:28-34` is unused (callers commented out `Q/application/impl/DailyMetricSnapshotServiceImpl.java:120, 162`). Live callers `Q/application/impl/DailyMetricSnapshotServiceImpl.java:373-433` (long-open floor 10 tasks `:428`, threshold 2 `QR/application.yml:239`, 48 hours `:241`, floor `:203`).
- Handler × state (long-open over a scored row): resolved within 48 h → not counted; resolved after 48 h → counted; no resolution time and outcome UNRESOLVABLE → counted once 48 h have passed; no resolution time, still open (breach-signal row) → counted once 48 h have passed. Excluded subtypes and platform rows → never counted.

### Verdict and tier band (P3-L2; 02-lifecycles Measures and clocks "Quality verdict"; core §2, §7 item 7, §8; steps 3, 4, 7 §3; terminology "quality verdict, verdict days")
- Verdict from metric states: `Q/application/impl/CompositeStateDerivationServiceImpl.java:39-82` (a metric short of data counts as passing `:80-82`; 4 compliant, 3 at risk `QR/application.yml:227-228`, `Q/infrastructure/config/QualityParameters.java:120-121`); recovery `Q/application/impl/EvaluationCycleServiceImpl.java:227-251`.
- Tier band: `Q/application/impl/TierEligibilityServiceImpl.java:18-28` (not compliant or recovery → none), applied at the cycle `Q/application/impl/EvaluationCycleServiceImpl.java:292-311` and in the snapshot `Q/application/impl/DailyMetricSnapshotServiceImpl.java:282-295`; event out `:319-320`.
- Reader: Compensation OS maps the tier band to the bonus tier, none for a verdict outside its configured set or a tier band of none `COMP/domain/service/QualityDerivationHelper.java:127-151`; bonus = recharges × rate for the tier `COMP/application/impl/CompensationEventProcessingServiceImpl.java:744-756`; eligible verdicts bound with no fallback `csp-os-yaml/services/csp-compensation-service/src/main/resources/application.yml:178`. Tier band read by no other service in `csp-os-yaml/services` (search for `tierBand`, `tier_band`: Quality OS, Compensation OS and the event contract only).

### When the verdict reads the rows (P3-L3; 02-lifecycles Measures and clocks; core §8)
- Daily run: `Q/api/DailyWindowController.java:40-98` (snapshot every day `:60-61`; verdict only on a configured day `:64-67`); verdict days bound with no fallback `QR/application.yml:273-274`, `Q/infrastructure/config/QualityParameters.java:237-254`; the cycle refuses any other day and reads only that day's snapshot `Q/application/impl/EvaluationCycleServiceImpl.java:113-124, 161-210`. Snapshot recomputes each window from the rows `Q/application/impl/DailyMetricSnapshotServiceImpl.java:72-133`. Rows rewritten in place: upsert above; late swap commit ISS-SERVICE-04.

### Customer denial tier (P1-L1; 02-lifecycles Service task PENDING_VERIFICATION → ESCALATED; step 5 §2; terminology "tier 0, tier 1, tier 2", "intervention window", "platform takeover")
- Sender: `SRS/application/impl/ComplaintServiceImpl.java:744-783` (tier = current + 1 `:751-752`; check armed at the new tier after the intervention window `:781-782`); window literal 4 hours `SRS/infrastructure/config/SupportResolutionParameters.java:51`, bound with no fallback `SRSR/application.yml:188`. Tiers set elsewhere: 0 at intake `ComplaintServiceImpl.java:299`, 0 at the first-response miss `SRS/application/impl/EscalationServiceImpl.java:130`, the timer's tier at an escalation check `:204`. Only callers of the escalation-check scheduler: tier 0 and tier 1 at assignment `ComplaintServiceImpl.java:537-542, 1134-1135`, and the denial `:782`, so only a denial at tier 1 reaches tier 2.
- Escalation check: `SRS/application/impl/EscalationServiceImpl.java:183-273` (tier 1 before the deadline does nothing `:188-192`; at the maximum escalation count does nothing `:195-199`; tier 2 closes an open assignment `:221-230` and creates the platform assignment `:252-268`, `:352-395`).
- Receiver: `TASX/restore/application/impl/InboundEventProcessingServiceImpl.java:69-94` (tier 2 or more cancels; AWAITING_VERIFICATION returns to IN_PROGRESS; otherwise an unread bump).

### Feed order and the restore card's deadline (P2-L1, P2-L2; ISS-SERVICE-67; 01-actions CSP owner "open the restore task")
- Order: `TASX/aggregation/service/AggregationEngine.java:24-55` (v2: most recent attention, nothing else); gateway carries it as one index across types `GW/feed/service/HomeFeedService.java:392-425`; the app merges on it and re-ranks nothing `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/FeedOrder.kt:64-80`. What moves attention on a restore task: `TASX/restore/application/impl/RestoreCandidateServiceImpl.java:202` (card actions), `:407` (bumps, including escalation), `:470, :504` (urgent, overdue), `:531, :558` (nudges), `:324` (Kapture closure only; the CSP's own resolve marks read without a bump `:319-327`), `:365, :591, :668, :696`; a cancellation moves nothing `:255-282`. Overdue banner list sorted by deadline, up to 10: `TASX/aggregation/service/QueueService.java:30, 195-204`, passed on `GW/feed/client/BannerClient.java:148`.
- Deadline on the card: gateway sends `deadline_at` only for Netbox pickup and ISP renewal cards `GW/feed/service/HomeFeedService.java:632-637`; the app keeps a deadline from the drilldown `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/CachingTaskRepository.kt:380, 2207, 2249`; line rendering cuts at "•" without one `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt:556-574`; label text `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:547-564`. The Technician App re-sorts nothing (no sort call in `Technician-App` outside its log writer).

## Fix pass 4 of the revise (2026-10-15, round 2 grader leads)

All read directly by the author in this pass. Prefixes as in fix pass 3, plus `SRSJ` =
`csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/`, `GWA` =
`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/assurance/`, `CSPA` = `wiom-csp-app/`.

### Unresolved close is never scored (P1-L2; 02-lifecycles Service task `→ UNRESOLVABLE` row and Measures "Resolution score row", "Long-open"; core §2, §7 item 7, §8; step 4 §2, §3, §4, §6; step 5 §3, §6; ISS-SERVICE-66 title and Reach)
- Sender limits: TAS `TASX/restore/domain/service/RestoreCandidateGuards.java:27` (literal set of three subtypes), `:86-92` (guard), called first in the unresolved close `TASX/restore/application/impl/RestoreCandidateServiceImpl.java:880-901`; Support Resolution OS repeats the guard `SRSJ/application/impl/InboundEventProcessingServiceImpl.java:78-84, 667-675`, then `:797-867` (signal carries the subtype `:845`, no resolution time).
- Receiver: `Q/application/impl/InboundEventProcessingServiceImpl.java:146-156` (subtype stamped, exclusion applied on every upsert), `:168-173` (excluded when the subtype is on the list); list `QR/application.yml:249` (`TV_CAMERA,ADAPTER,RECHARGE_EXPIRED` fallback). Breach-signal rows get the same exclusion `:711`.
- Every live count filters `excluded_from_scoring = false`: `Q/infrastructure/persistence/ComplaintResolutionLedgerRepository.java:60-74, 77-89, 97-110, 112-123`.
- Handler × state (scored or not, by end): unresolved close → always one of the three subtypes → excluded → never counted; deactivation of a listed subtype → excluded; deactivation of any other subtype → counted in long-open once 48 hours have passed; platform-executor signal → no row.

### Reclassification and Quality OS (P1-L3; 02-lifecycles Service task RECLASSIFIED rows and Measures "Resolution score row"; step 5 §2; ISS-SERVICE-33)
- Sender: `SRSJ/application/impl/ComplaintTaskServiceImpl.java:170-264` (task must be OPEN `:178, 293-299`; service task ASSIGNED or ESCALATED `:184-185, 313-318`; event with executor PLATFORM `:226-240`; complaint's executor set to PLATFORM `:259-263`). Outbox listener `SRSJ/infrastructure/messaging/EventSender.java:105-117`. Route has no caller in the code read (as before).
- Receiver: subscription `QR/application.yml:103-105`; route `Q/api/InboundEventController.java:66-75`; handler `Q/application/impl/InboundEventProcessingServiceImpl.java:221-257` (clears `resolvedWithinTat` and `stillOpenAt48h` only `:233-237`; no row → logged and skipped `:250-253`). Later platform resolution skipped `:99-104`. Breach-signal row has no resolution time and a breach stamp `:688-725`; timeliness denominator counts it, numerator does not (`ComplaintResolutionLedgerRepository.java:60-89`); long-open counts it (`:97-110`).
- Still-open flag: set `Q/application/impl/InboundEventProcessingServiceImpl.java:390-407`, cleared `:236`; read by no live query (only `countStillOpenAt48h` `ComplaintResolutionLedgerRepository.java:25-34`, which does not read the flag, called only from `applyM3M4` whose callers are commented out `Q/application/impl/DailyMetricSnapshotServiceImpl.java:120, 162, 241`). Sender `SRSJ/application/impl/HealthWindowServiceImpl.java:105-155`. Pipeline-health flag: set `Q/application/impl/InboundEventProcessingServiceImpl.java:210`, reset `Q/application/impl/EvaluationCycleServiceImpl.java:385`, read nowhere.

### Verdict finality, lookbacks and the Bonus hand-off (P1-L1; 02-lifecycles Measures "When the verdict reads the rows", "Bonus hand-off"; core §7 item 7, §8; step 4 §3, §4; terminology "metric lookback", "one verdict per date", "cycle-closed emission switch", "one Bonus per earning period")
- Day lock: `Q/api/DailyWindowController.java:52-58` (`tryAcquireLock`, a second call that date returns at once); snapshot every day `:60-61`; verdict only on a configured day `:64-67`; cycle id per date and CSP `:82-87`. Only caller of the cycle: `:84` (search of `csp-quality-service/src/main/java` for `triggerEvaluationCycle`).
- Cycle: refuses any other day `Q/application/impl/EvaluationCycleServiceImpl.java:119-124`; skips a repeated cycle id `:126-130`; reads that day's snapshot only `:161-170`; cycle dates reported from the previous verdict day to the day before `:676-688`; cycle stored, then the cycle-closed event `:707-741`.
- Lookbacks from the snapshot's moment: `Q/application/impl/DailyMetricSnapshotServiceImpl.java:377` (resolution timeliness), `:407` (long-open); bound with no fallback `QR/application.yml:237-238`, `Q/infrastructure/config/QualityParameters.java:170-171`.
- Emission switch: `Q/infrastructure/config/QualityParameters.java:222-226` (source value false for the cycle-closed and verdict-state categories); bound with no fallback `QR/application.yml:284-289`; category `Q/domain/model/EmissionCategory.java:9-17`; gate before the outbox `Q/infrastructure/messaging/EventSender.java:46-66, 109-112`.
- Receiver: subscription `csp-os-yaml/services/csp-compensation-service/src/main/resources/application.yml:132`; `COMP/application/impl/CompensationEventProcessingServiceImpl.java:631-660` (event dedupe `:645-649`; one Bonus per CSP and period once a Bonus credit exists `:651-657`); ineligible verdict → zero entitlement marked FINAL `:687-718` (`:714`); every other outcome FINAL `:733, 779, 854`; the only Bonus credit writer `:819`.

### CSP app quality screen (P1-L4; 01-actions CSP owner "see the quality status", "open the restore task"; core §2, §5; interface row csp-app-5 "Service Status (quality) drilldown")
- App: `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt:486-493` (strip), `:820-835` (drilldown); `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/QualityDrilldown.kt:119` (details on), `:322-357` (verdict card), `:466-479` (data date), `:640-655` (details link), `:1529-1535` (verdict table); `CSPA/core/common/src/main/java/com/wiom/csp/core/common/composables/ImpactedConnectionsSheet.kt:88-97` (metric kind), `:224-310` (counts only for these metrics; long-open "closed in time" from the snapshot's within-turnaround count). Text `CSPA/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:1590, 1626, 1934-1972`. Endpoint `CSPA/core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:120-121`.
- Gateway: `GWA/controller/AssuranceStripController.java:66-71` (CSP from the token); `GWA/service/AssuranceStripFacadeService.java:550-617` (reads Quality OS's SLA state, domain metrics, bonus parameters; cycle dates from last and next evaluation `:603-615`), metric label keys `:2076-2085`, closed-in-time passed only for the service domain `:695, 750`.
- Quality OS: `Q/api/QualityQueryController.java:45-91` (latest daily snapshot; data date = snapshot date − 1 `:65`), per-metric counts from the snapshot `:169-215`; the snapshot's long-open "closed in time" is the within-turnaround count `Q/application/impl/DailyMetricSnapshotServiceImpl.java:418-423`.


## Fix pass 5 of the revise (2026-10-15, round 3 grader leads)

Every line below was opened by the author in this pass.

### Wiom Hub swap: carry fee, cap recall, Path A (P2-L1, critical; ISS-SERVICE-65 title, Symptom, Effect, Risk; step 6 §1, §1 exit table, §2 "Wiom Hub swap" and its diagram, §3 "Custody" and "Money", §4, §5, §6; 02-lifecycles Netbox custody intro; 01-actions Wiom CX team "Wiom Hub: swap the Netbox"; core §2 CSP owner, §5 swap row, §7 items 7 and 8, §8 netbox-recovery and `carry-fee-accrual` rows; terminology "custodied carry-fee switch", "free allowance", "carry-fee cap recall, hand-back sweep, Path A", "carry-fee debit")
- Hub side (no custody move): `inventory-service/src/main/java/com/wiom/inventory/application/services/DeviceSwapService.java:38-89` re-read (checks `:41-65`, remote call `:67-75`, own rows `:77-78`, audit `:80-88`, event `:89`); search of `csp-os-yaml` for `device-swapped`, `INVENTORY_DEVICE_SWAPPED` and of `csp-bridge-service/src/main` for `swap`: no hit.
- Sender, Asset Custody OS's daily carry-fee run: `ACS/application/impl/CarryFeeAccrualServiceImpl.java:60-191`. Cap and threshold `:72-73`; candidate states `[IDLE]`, or `[IDLE, CUSTODIED]` with the custodied switch on `:79-81`; candidate query `:104-105, 151`; cap recall in the same run `:129-131` and at the top of the next `:202-205`; lazy open of a missing carry-fee state from the stock arrival date `:210-212`; cadence gate `:216-219`; eligibility `:221-223`; one unit per day since the last accrual, bounded by the catch-up window and the cap `:226-249`; per-CSP event with the Netbox list `:157-177`. Allowance decision at the threshold `:356-412` (age limit first `:359-362`, free slot `:380-386`, oldest pays `:388-411`); free Netboxes re-checked daily and leave at the age limit `:298-312`; charge date `:313-337`.
- Candidate query: `ACS/infrastructure/persistence/NetboxCustodyRepository.java:122-129` (`status IN :statuses`, IDLE needs ever deployed; no connection, customer or location term). Eligibility `ACS/domain/service/CarryFeeEligibility.java:17-28` (state, ever deployed for IDLE, stock-arrival date past the threshold, below the cap).
- Values: `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:171` (`IDLE_THRESHOLD_DAYS:7`), `:172` (`CARRY_FEE_HARD_CAP:25`), `:179` (catch-up window 3), `:186` (age limit, no fallback), `:200` (`CARRY_FEE_CUSTODIED_ENABLED:false`).
- Cap recall: `ACS/application/impl/CustodyStateServiceImpl.java:1985-2025`: re-checks IDLE or CUSTODIED and the cap `:1992-2001`; moves to RETRIEVAL_PENDING with a retrieval start date, cap reason and a system starter (never cancellable) `:2003-2018`; closes the carry-fee spell `:2024`.
- Hand-back window to LOST and Path A: netbox-recovery's step 8 ("Hand-back window passes") and step 6, not re-read here.
- Receiver, Compensation OS: `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:508-579`: amount = units × per-day rate, negative `:524-526`; ledger entry `CARRY_FEE_DEBIT` with per-Netbox metadata `:534-548, 581-600`; debit sent on as a connection credit with the Netbox list `:557-575`. Rate binding `csp-compensation-service/src/main/resources/application.yml:168` (no fallback). Wallet side: `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:498-501` (carry-fee wallet entry).
- What Compensation OS reads: `csp-compensation-service/.../application/CompensationEventProcessingService.java:13-51` (no swap, service-task or restore input); custody state changes priced only when the new state is LOST `CompensationEventProcessingServiceImpl.java:1134-1137`.
- Handler × state, "carry fee picks Netboxes by custody state alone" and "a DEPLOYED Netbox is never charged":

  | Custody state of the Netbox | Daily run selects it? | Charged? | Cap recall? |
  |---|---|---|---|
  | IDLE, ever deployed | yes | past the threshold, unless held free in the allowance | yes, at the cap |
  | IDLE, never deployed | no (query `:123`) | no | no |
  | CUSTODIED | only with the custodied switch on | as IDLE, when selected | yes, at the cap, when selected |
  | DEPLOYED and every other state | no | no | no (recall re-check `:1993-1996`) |

  No term in the query, the eligibility check or the recall reads the connection, the customer or any swap record, so a Netbox at a home after a Wiom Hub swap (custody IDLE or CUSTODIED) is handled exactly as stock.

### Outage grouping pieces (P1-L1; step 2 §5; 02-lifecycles Service task and Restore task intros; 01-actions CSP owner "open the restore task"; core §8 `outage-flow`; terminology "incident card, incident key", "service-task volume flag"; interface row csp-app-3 "Incident block card" Ends as)
- TAS: task families and aggregation types `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/aggregation/service/TasGuards.java:20-31` (OUTAGE → INCIDENT; RESTORE → INDIVIDUAL); incident key required for INCIDENT `:72-82`; aggregation `.../aggregation/service/AggregationEngine.java:197-238` (one card per incident key, affected count plus non-actionable cards folded in `:214-219`, non-actionable cards skipped and actionable ones given incident context `:224-237`, context text `:453-465`). No sender: search of `csp-tas-service/src/main` for `"OUTAGE"`: only `TasGuards.java:21, 29`. Restore candidate's column `TAS/infrastructure/persistence/ExecutionCandidateEntity.java:64-65`; no `setIncidentKey` anywhere under `TAS` (the only setter call in TAS is netbox recovery's `setIncidentKey(null)`).
- CSP gateway: rendered entity types `GW/feed/service/HomeFeedService.java:266`; incident cards collected `:417-426`; incident block with no title and no class (`null`, marked gaps) `:824-833`.
- CSP app: `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/IncidentBlockCard.kt:36-128` (title, "{n} affected" and class, "Details"); feed renders it `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt:654-660`, whose tap only calls `trackCiOpened` (`CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3811-3819`, an analytics event); wire defaults `CSPA/core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:1127-1134`; mapping `CSPA/core/data/src/main/java/com/wiom/csp/core/data/repository/CachingTaskRepository.kt:1649-1656`.
- Service task zone: `SRS/infrastructure/persistence/ComplaintEntity.java:27-28`; set from Connection Lifecycle OS's answer `SRS/application/impl/ComplaintServiceImpl.java:171, 186, 287`.
- Quality OS: `Q/domain/event/outbound/ComplaintVolumeAnomalyFlag.java:8-20` (CSP, zone, window, count); sender listener `Q/infrastructure/messaging/EventSender.java:99-102`; search of `csp-quality-service/src/main` for `new ComplaintVolumeAnomalyFlag`: none.

### Router outage detection (P1-L2; step 1 §2 "Outage hand-off", §5; core §8 `outage-flow`; terminology "Outage check")
- Run every 15 minutes `router-outage-detection/src/main/java/in/wiom/rod/service/impl/AggregationService.java:91-115`, per CSP (`partnerId`) `:296-320`; event with the impacted Netbox list `:443-460`. Thresholds `router-outage-detection/src/main/java/in/wiom/rod/service/impl/OutageDetectionService.java:42-48` and `:88-95, 100-135`; literals `router-outage-detection/src/main/java/in/wiom/rod/config/AppConfig.java:26-43` (50, 10, 10.0, 10, 0.90); no `app:` override in `router-outage-detection/src/main/resources/application.yml`. Outage record `router-outage-detection/src/main/java/in/wiom/rod/entity/PartnerOutageAlert.java:19-53` (CSP, counts, drop; no zone). Ended at 90% recovered `router-outage-detection/src/main/java/in/wiom/rod/service/impl/RecoveryProcessingService.java:720-744`.
- Who is told: `router-outage-detection/src/main/java/in/wiom/rod/service/impl/CleverTapEventService.java:44-140` (per customer of each impacted Netbox, WhatsApp template), `:196-312` (recovery notice). Outbound clients in the repo: only `client/CleverTapClient.java` (and its own queue).
- Device-status route `/api/v1/incidents/device-status`: no such mapping in the repo's controllers (`router-outage-detection/src/main/java/in/wiom/rod/controller/*.java`); callers `wiom-hub/src/api/customer.ts:507-527` (no reader of `outage` in `wiom-hub/src/containers/user-search/customer/Customer.tsx` or `.../customer-detail/NetworkDiagnostics.tsx`), `TSN/Services/TicketService.cs:2684-2708` (`outage` put in a dictionary at `:2707`; no other reference in `TSN`).

### Intake access branches (P3-L1; step 2 §3 "Customer access"; 02-lifecycles Service task INTAKE → CLASSIFIED and INTAKE → REDIRECTED rows; core §7 item 5; terminology "access changed"; ISS-SERVICE-25 Cause and Risk)
- Intake: access fixed at enabled `SRS/application/impl/ComplaintServiceImpl.java:325-326`; blocked → REDIRECTED `:341-352`; blocked by supply → system anomaly, supply-blocked subtype, platform executor `:354-362`; class to executor `:123-131`. Enum `csp-os-yaml/services/shared-libs/csp-event-contracts/src/main/java/com/wiom/event/contracts/enums/CaeoAccessState.java` (ENABLED, BLOCKED, BLOCKED_BY_SUPPLY).
- Sender: `csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:997-1002`; outbox `.../infrastructure/messaging/EventSender.java:19-25`. Receiver: route `SRS/api/InboundEventController.java:136-154`; handler `SRS/application/impl/InboundEventProcessingServiceImpl.java:286-305` (idempotency, a log line, processed-event row; nothing stored).

### Legacy ping completion check (P3-L2; 02-lifecycles Legacy service record OPEN → RESOLVED row and "Ping completion check"; 01-actions Wiom CX team "Kapture: resolve"; step 4 §5; terminology "ping completion check")
- Kapture resolve: `TSN/Controllers/v1/KaptureTicketController.cs:580-671` (Kapture sub-status completed, resolved or resolved on call → record RESOLVED, or only the sub-status when already resolved or closed `:600-660`; then the 2-hour schedule `:671`). Router-pickup records go elsewhere `:593-596, 1246-1362`.
- Schedule and condition: `TSN/Helpers/KaptureTicketHelper.cs:18-56` (dispositions "Internet Supply Down", "Recharge done but internet not working", not already completed).
- Scheduled check: `TSN/Services/KaptureBootstrapImplementations/HighPriortiyAutoclosureHandler.cs:75-160` (skips an OPEN record `:94-97`; ping inside the last 2 or 24 hours `:117-133`; Kapture completed with a system remark `:140-146`; else the 24-hour re-check `:147-151`; else nothing `:152-156`). The class at `:12-73` of the same file is the call-centre 2-hour auto-close, already cited.
- At-resolve check for the legacy installation service's resolve message: `TSN/StartUpClass/BootsStrapServices.cs:86, 155-170` (shifting skips it); `TSN/Services/HighPriortiyISDRDNIPingCheckService.cs:20-95` (ping since the record was raised `:63-67`; else the 2-hour schedule `:81-86`). Sender `installation/I2E1-WEB/Tasks/Services/Impl/TicketTaskService.cs:482-500` (resolve message to the ticket queue).
- Ping source: `TSN/Services/TicketService.cs:2680-2715` (device-status route, code not in the snapshot).

## Fix pass 6 of the revise (2026-10-15, round 4 grader leads)

All read directly by the fix-pass author.

### Wiom Hub swap: which new Netbox carry fee reaches (P1-L1; core §2 CSP owner, §5 swap row, §7 item 8, §8 netbox-recovery and `carry-fee-accrual` rows; step 3 §3 "Money"; step 6 §1, exit table, §2 branch and diagram note, §3 "Money", §5, §6; 02-lifecycles Netbox custody intro; 01-actions "Wiom Hub: swap the Netbox"; ISS-SERVICE-65 title, Symptom, Effect)
- Candidate set: `ACS/application/impl/CarryFeeAccrualServiceImpl.java:75-81` (IDLE always; CUSTODIED only with the switch on); query `ACS/infrastructure/persistence/NetboxCustodyRepository.java:122-129` (`n.status <> 'IDLE' OR n.wasEverDeployed = true`); eligibility `ACS/domain/service/CarryFeeEligibility.java` (`isCarryFeeEligible`: IDLE needs ever deployed); switch `ACSR/application.yml:200` (`${CARRY_FEE_CUSTODIED_ENABLED:false}`); cap `ACSR/application.yml:172` (25). The cap recall is reached only from the accrual loop over the selected Netboxes (`CarryFeeAccrualServiceImpl.java:130, 203`; no other caller of `recallUndeployedDevice` in the service), so a Netbox the run never selects is never recalled. Handler × state table: the one under fix pass 5 above holds.
- Receiver of the debit: as in fix pass 5 (`COMP/application/impl/CompensationEventProcessingServiceImpl.java:508-560`, r3-checked by the grader). Hub side: `inventory-service/src/main/java/com/wiom/inventory/application/services/DeviceSwapService.java:38-89`.

### Wiom Hub swap's status checks (P1-L2; 01-actions "Wiom Hub: swap the Netbox"; step 6 §2 branch; ISS-SERVICE-65 Effect)
- `inventory-service/src/main/java/com/wiom/inventory/application/services/DeviceSwapService.java:48-50` (old Netbox in-use check commented out), `:56-58` (new Netbox in transit refused), `:59-61` (new Netbox in-use check commented out); `inventory-service/src/main/java/com/wiom/inventory/domain/enums/InventoryStatus.java:84-95` (in transit = `IN_TRANSIT` only; the unused rules: old must be installed, pickup due or lost; new must be idle, pickup due or lost). Caller (Wiom Hub) unchanged from fix pass 2.

### Helpline call flow and high-pain routing (P2-L1; 01-actions Customer "Helpline call: report no internet"; step 1 §2 branch, helpline diagram, "Outage hand-off", §5, §7; core §5 router row, §8 `outage-flow`; terminology "helpline call flow", "high-pain routing"; ISS-SERVICE-68)
- Entry: `IVR/customer/inbound/application/service/impl/CustomerIvrCallServiceImpl.java:58-97`: booking by caller number `:64`; flow by booking status `:66-67`; stage starts unregistered `:60` and is set only when the flow returns `:68`; any exception keeps it `:69-73`; stage → queue config `:74-79` (`IVR/customer/inbound/domain/entity/CallFlowQueueConfig.java:58-66`, config by call count, else its last row); call log saved after routing `:80-81`; half-record event for every stage but unregistered `:83-95`; the call queue returned `:96`.
- Flow for an installed customer: `IVR/customer/inbound/application/processor/callFlow/InstallationCompletedCallFLow.java:54-143`: plan `:65-67`; CSP block `:69-74`, `:145-158`; install grace `:76-81`, `:160-167`; latest record by phone number `:84`, `:218-220` (`IVR/common/infra/client/ticket/TicketClient.java:11-12`, host `ivr-service/src/main/resources/application.yml:177-178`, an environment value); high pain `:86-94`; plan inactive with that stage's call count `:99-107`; device status `:110-112` (`IVR/common/application/impl/RouterIntegrationService.java:18-23`: empty when CSP or Netbox id is missing, which the flow turns into an error); pinging `:114-119`; Outage with today's Outage-stage count `:124-137` (`IVR/common/infra/client/router/Router.java:20-22`, tiny Outages ignored; route `IVR/common/infra/client/router/RouterClient.java:9-11`, `/api/v1/detection/v3/device-status`, no mapping in `router-outage-detection/src/main/java/in/wiom/rod/controller/*.java`); open-record branches `:169-202` (IVR-raised; agent-raised before or after the follow-up time, with a count since).
- High pain: `IVR/customer/inbound/application/dto/HighPainQueue.java:30-65` (open record older than the high-pain age `:34-40`; same-day count against threshold minus one `:52-57`; distinct call days since the start of today minus the lookback `:42-47, 59-63`); counts `IVR/customer/inbound/domain/repository/CustomerInboundCallLogRepository.java:28-45` (per `from_number`); values `ivr-service/src/main/resources/customerInboundConfig.yml:3-9` (lookback 10080 minutes, grace 5 days, high-pain age from an environment value with no fallback, follow-up 240 minutes, thresholds 5).
- Receiver: Exotel and the queue data are outside the code; the half-record's path to Kapture is the existing UNKNOWN (step 1 §7).

### Repeat counts (P2-L2; 02-lifecycles Service task intro and (new) → INTAKE row, Legacy service record intro and RESOLVED, CLOSED → OPEN row, Measures "Deadline"; step 7 §3 "Quality", §5; step 1 §5; terminology "reopen count, submission count", "legacy reopen count")
- Support Resolution OS: de-duplication skipped for call centre `SRS/application/impl/ComplaintServiceImpl.java:213-217`; submission count raised on a duplicate `:218-224`; reopen count and lineage `:227-249`; fields set on a new task `:282-300` (submission count 1); entity `SRS/infrastructure/persistence/ComplaintEntity.java:74, 86`. Shifting's own de-duplication also raises it (`:1010-1024`), outside this folder.
- Signal: sent `SRS/domain/event/outbound/ComplaintResolutionSignalEvent.java:37`, contract `csp-os-yaml/services/shared-libs/csp-event-contracts/src/main/java/com/wiom/event/contracts/support/ComplaintResolutionSignal.java:40`; received `Q/domain/event/inbound/ComplaintResolutionSignal.java:30`; no reader of the field in `csp-os-yaml/services/csp-quality-service/src/main/java` (searched `reopenCount`). Neither count read by `csp-os-yaml/services/csp-gateway-service/src/main/java` or `wiom-hub/src` (searched `reopen_count`, `submission_count`).
- Legacy record: `TSN/Services/TicketService.cs:1400-1445` (count, source, time, priority high; system comment with `skipKaputreCommentCreation: true`), comment text `:1306-1324`; the count keys the intake notice's idempotency `TSN/Utilities/Utils.cs:615-633`. The reopen message now picks its workflow by source, not count (`TSN/Services/TicketService.cs:2854-2921`).

### App swap commit: no audit, no cause on the removed Netbox (P3-L1; 02-lifecycles Netbox swap intro, Netbox custody DEPLOYED → RETRIEVAL_PENDING and CUSTODIED, IDLE → DEPLOYED rows; step 6 §3 "Custody"; ISS-SERVICE-24)
- Writer: `ACS/application/impl/DeviceSwapSagaServiceImpl.java:349-418` (old Netbox: status, hand-back start, connection and customer cleared `:367-377`; no retrieval reason, initiator or prior status; no `writeAudit`, no custody-changed event for either Netbox; only `SwapCommitted` `:407-412`). Contrast, the cap recall `ACS/application/impl/CustodyStateServiceImpl.java:2003-2032` (reason, initiator, prior status, audit, event).
- Reader: history from the audit log only `ACS/application/impl/CustodyStateServiceImpl.java:745-765`; route `ACS/api/CustodyStateController.java:34`; CSP gateway `GW/netbox/client/AcsClient.java:66-74`, `GW/netbox/service/NetboxFacadeService.java:643, 980-992, 1029` (the Netbox detail's timeline). The app screen is netbox-recovery's.
- Cancel needs a CSP-initiated hand-back: `ACS/domain/service/NetboxCustodyGuards.java:156-161`, `ACS/application/impl/CustodyStateServiceImpl.java:2363-2364`.

### Terminology repoints (orchestrator note)
- "free allowance" and "custodied carry-fee switch" now point to netbox-recovery's terminology rows (`../netbox-recovery/NETBOX-RECOVERY-TERMINOLOGY.md:54-55`), the home folder.

## Fix pass 7 of the revise (2026-10-15, round 5 grader leads)

All read directly by the fix-pass author. Prefixes as in the round 5 grade: `SRS`, `TAS`, `IVR`, `TSN`.

### Install task completion handshake as a precedent (P1-L1; step 4 §5 "Precedent for proving a visit"; step 3 §5)
- TAS side: routes `TAS/install/api/OtpController.java:24-62` (issue, verify, resend, each behind its own permission); `TAS/install/application/impl/OtpServiceImpl.java:71-90` (issue: tries reset, provider issue), `:94-292` (verify: named-Technician guard `:99-101`, terminal guard, tries guard, match → install task moves on `:109-268`, miss → tries counted `:269-291`); guard `TAS/install/domain/service/InstallationGuards.java:306-314` (refuses only a Technician token whose id differs from a named executor; a CSP token or an unnamed task passes).
- Code owner: `TAS/install/infrastructure/adapter/I2e1BookingHappyCodeOtpAdapter.java:35-82` (primary adapter; issue does nothing `:49-53`; verify asks the booking service by booking id `:56-68`); booking service `booking-service-java/src/main/java/com/wiom/controller/bookingV2/BookingV2Controller.java:30-43`, `booking-service-java/src/main/java/com/wiom/service/impl/BookingServiceV2.java:186-203` (looks the booking up and checks the code kept on it: one per booking). Auto-verify and its weakness: sibling `address-to-install` (ISS-INSTALL-10, Critical, its register).
- No restore path asks for a code: searched `TAS/restore`, `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore` and `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/restore` for `otp` and `happy` (no hits).

### Service-task read routes (P2-L1; 02-lifecycles Service task "Read routes nothing calls"; 01-actions Wiom CX team intro; terminology "service-task read routes")
- Routes: `SRS/api/ComplaintController.java:40-54` (one task, list; permissions `VIEW_COMPLAINT`, `LIST_COMPLAINTS`); `SRS/api/TaskController.java:30-35` (one assignment; `VIEW_TASK`).
- Reply: `SRS/api/dto/ComplaintResponse.java:6-45`; `SRS/api/dto/TaskResponse.java:12-27` (executor, task type, status, first-response deadline, reassignment count).
- List filters: `SRS/application/impl/ComplaintServiceImpl.java:563-590` (connection only → not CLOSED, UNRESOLVABLE or REDIRECTED, `:62-66`; status, both, or all); one task `:551-556`; assignment `SRS/application/impl/ComplaintTaskServiceImpl.java:66-74`.
- Callers: searched every snapshot repo for `srs/api` and `/complaints`: TAS `TAS/restore/infrastructure/adapter/HttpSrOsAdapter.java:25, 39, 48` (resolution and check routes, all writes); legacy tickets service `TSN/Utilities/Utils.cs:538-540` (intake); CSP gateway `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/client/SrsSwapClient.java:33-92` (swap routes only). No caller of the three read routes.

### Internet-down conversion (P3-L1; step 1 §2 branch, helpline diagram opt block, §5, §7; 01-actions Customer "Helpline call: report no internet"; core §3; terminology "internet-down conversion"; ISS-SERVICE-09 Symptom and Effect)
- Route: `IVR/ticket/infra/TicketController.java:12-24` (`POST /api/v1/ameyo/ticket/internet-down`, no identity check; the IVR service's only filter is `IVR/common/infra/config/CustomCorsFilter.java`); body `IVR/ticket/application/dto/InternetSupplyDownTicketRequest.java` (call id `crtId`, calling and called number, time).
- Handler: `IVR/ticket/application/service/TicketService.java:44-59` (call log by call id, refused when absent `:48-50`; queue-data row `INTERNET_SUPPLY_DOWN`, refused when absent `:53-54`; record id from the call log, null when none `:56`; sent to the newer record service `:57-58`).
- Request: `IVR/customer/inbound/application/dto/InBoundCallTicketRequest.java:127-138` (first config entry's half-record settings, sub-status `OP`, do-not-send-webhook false, eligible for full conversion true; no call id, queue, CSP, Netbox or plan fields). Client `IVR/common/infra/client/ticket/TicketClient.java:14-15` (`/api/v1/half-ticket`).
- Where the call log gets its record id: `IVR/customer/inbound/application/service/impl/CustomerIvrCallServiceImpl.java:109-122` (after the half-record reply, asynchronously via the enqueue event `:83-95`). No call-flow stage named `INTERNET_SUPPLY_DOWN`: `IVR/customer/inbound/domain/entity/CustomerInboundCallLog.java:120-161` (stage enum). Caller (a call provider) and receiver (the newer record service) are outside the snapshot.

### Call-centre auto-close condition (P3-L2; 02-lifecycles Legacy service record OPEN → CLOSED rows; 01-actions Wiom CX team "Kapture: create an internet-problem record", Customer "Helpline call"; step 1 §2; terminology "call-centre queue, call-centre auto-close")
- Armed: `TSN/Controllers/v1/KaptureTicketController.cs:403-487` (webhook create branch only when the legacy tickets service holds no record for the Kapture id, `:403`; arming call `:486`); condition `:1067-1078` (Kapture id, queue `CC`, sub-status `NE`/`OP`/`US`, disposition containing `Primary|Existing`); scheduled 2 hours on `:1093-1103`.
- Fired: `TSN/Services/KaptureBootstrapImplementations/HighPriortiyAutoclosureHandler.cs:12-73` (re-reads Kapture; all three must still hold `:36-48`; Kapture set completed with a system remark `:50-53`; legacy record CLOSED with the customer not notified `:56-63`, `TSN/Services/TicketService.cs:1055-1066` `isNotifyCustomer` false); handler wiring `TSN/Factories/HandleFactory.cs:36`; statuses `TSN/Models/KaptureTicket.cs:708-731` (`US` = unassigned).
- Chat records never arm it: the chat create route writes the legacy record first, so the webhook finds a record and skips the create branch (`:403`).
