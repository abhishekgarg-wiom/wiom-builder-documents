# Notes: resolve, call the customer, notices (RESTORE task)

Code root: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. All paths below are relative to it.
Pointer notes only.

Path shorthands used below (expanded in full on first use in each section):
- HVM = `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt`
- TDS = `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt`
- RR = `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/RestoreRepository.kt`
- SM = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/domain/service/RestoreCandidateStateMachine.java`
- RCS = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/application/impl/RestoreCandidateServiceImpl.java`
- CSP labels: `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json` (RL) and `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json` (HL)

---

## 1. CSP app Resolve (`onRestoreResolve`)

### Entry points (UI)
- Resolve fires only from `ResolveConfirmDialog.onConfirm`, which calls `onRestoreResolveTracked(cardId)` then `onRestoreResolve(cardId)` — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:1376-1386`
- Wired to the ViewModel at `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:438`
- Primary CTA branch by state (`RestoreState.fromString(task.currentState)`): PENDING_ACCEPTANCE/RESPOND_NOW → resolve dialog if `!hasTeam`, else `onRestoreAssignClick()`; ACCEPTED → resolve dialog if `isSelf && (!hasTeam || restoreSelfExplicitlyPicked)` else picker; ASSIGNED_TECHNICIAN → resolve dialog only `if (isSelf)` else picker; WORKING / ESCALATED_CSP_ACTIVE / CUSTOMER_DENIED → resolve dialog — TDS:1127-1160
- `hasTeam = restoreExecutors.size > 1` — TDS:1133
- When a non-self executor holds the task, Resolve lives in the overflow menu: `showRestoreResolveInOverflow = task.taskFamily == "RESTORE" && task.executor != null && task.executor!!.isSelf.not() && task.currentState in listOf("ASSIGNED_TECHNICIAN","DELEGATED_NOT_STARTED","DELEGATED_IN_PROGRESS","DELEGATED_OVERDUE")` — TDS:459-468
- Overflow item label `cta.resolve`, onClick sets `pendingResolveTaskId` (opens the same confirm dialog) — TDS:717-730
- App maps backend `"IN_PROGRESS" -> WORKING`, `"AWAITING_VERIFICATION" -> VERIFICATION_PENDING`, unknown → `VERIFICATION_PENDING` — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreModels.kt:28-50`

### Call sequence per source state (`onRestoreResolve`, HVM:3028-3073)
- Offline guard first: `if (!offlineGuard.checkOrToast()) return` — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3029`; offline toast key `toast.offline.blocked` — `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/connectivity/OfflineGuard.kt:46-51`; English "Offline — this will work when connected" — HL:786-789
- Source state read from `_selectedTask.value?.currentState`, else feed card — HVM:3031-3032
- `needsAcceptFirst = sourceState in listOf("PENDING_ACCEPTANCE", "RESPOND_NOW")` — HVM:3033
- `needsRecallFirst = sourceState == "ASSIGNED_TECHNICIAN"` — HVM:3034
- PENDING_ACCEPTANCE / RESPOND_NOW: `acceptRestoreTask(cardId, entrySource = "resolve")` (ACCEPT_TASK) → `triggerSystemVerification` — HVM:3038-3046, HVM:3058-3059
- ACCEPTED: TRIGGER_SYSTEM_VERIFICATION only (neither flag true) — HVM:3033-3034, HVM:3058-3059
- ASSIGNED_TECHNICIAN: `recallRestoreTaskToSelf(cardId)` (RECALL_TASK) → TRIGGER_SYSTEM_VERIFICATION — HVM:3047-3059
- WORKING / IN_PROGRESS (and any other state): TRIGGER_SYSTEM_VERIFICATION only — HVM:3058-3059
- All four calls go to `POST restore/candidates/{id}/actions/{actionId}` — `wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/RestoreApiService.kt:36-43`; ACCEPT_TASK RR:132-141, TRIGGER_SYSTEM_VERIFICATION with `ActionRequest(technicianId = technicianId)` RR:163-176, RECALL_TASK RR:197-206
- Each repository action calls `refreshFeed()` (→ `taskRepo.refreshFromSource()`) only on success; on exception it logs and returns `Result.failure` — RR:132-141, RR:163-176, RR:197-206, RR:358-364
- `technicianId` passed to TRIGGER is `_selectedTask.value?.executor?.id` — HVM:3058; no line in HVM:3028-3058 modifies `_selectedTask`
- Server: TRIGGER_SYSTEM_VERIFICATION is a valid trigger from PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN and IN_PROGRESS (all → AWAITING_VERIFICATION) — SM:55-89, SM:106-107, SM:114-115, SM:125-126, SM:130-131
- App KDoc says "TRIGGER_SYSTEM_VERIFICATION is valid only from IN_PROGRESS. From ASSIGNED_TECHNICIAN ... the only valid transition is RECALL_TASK" — HVM:3020-3023 (contrast SM:71-76, SM:125-126)
- Server `context.technicianId()` is written only for ASSIGN_TECHNICIAN in the generic path; RECALL_TASK sets `assignedTechnicianId(null)` — RCS:183-188
- On TRIGGER_SYSTEM_VERIFICATION server sets `systemVerificationResult = PENDING` and resolved-by actor from JWT — RCS:192-195; SR OS P98 call failure is caught and only logged (request still succeeds) — RCS:233-240

### What the screen shows, and when
- No optimistic morph in `onRestoreResolve`: no `morphCard` / `_selectedTask` copy anywhere in HVM:3028-3073 (contrast `onRestoreRecallTask` HVM:2900-2909 and `onRestoreStartWork` HVM:2942-2949, which morph and toast `toast.work_started` before the call)
- Success toast after TRIGGER succeeds: `toast.resolve_submitted`, then `repository.refreshFromSource()` and `fetchRestoreDetail(cardId, silent = true)` — HVM:3060-3066
- `toast.resolve_submitted` English: RL "Resolution submitted — verifying" — `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:346-349`; HL "Resolution submitted" — `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:1030-1033`
- `toast.work_started` English "Work started" — HL:1042-1045
- Same key in two files: loader merges every `*_hi_en.json` from `context.assets.list("")` into one map, later file overwriting (`combined[key] = ...`) — `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/labels/WiomLabels.kt:47-60`. Which file wins: not settled: code relies on `assets.list("")` order, no explicit sort.

### Failure of each call
- ACCEPT_TASK fails: log, toast `toast.action_failed`, `fetchRestoreDetail(cardId)` (non-silent), `return@launch` — HVM:3040-3045. Nothing earlier to roll back.
- RECALL_TASK fails: log, toast `toast.action_failed`, `fetchRestoreDetail(cardId)`, `return@launch` (TRIGGER not called) — HVM:3051-3056
- TRIGGER_SYSTEM_VERIFICATION fails: log, toast `toast.action_failed`, `fetchRestoreDetail(cardId)` — HVM:3067-3071
- No failure branch calls any reverse action (no ASSIGN_TECHNICIAN re-assign after a successful RECALL, nothing after a successful ACCEPT) — HVM:3036-3072
- Failure branches do not call `repository.refreshFromSource()`; only the drilldown detail is re-fetched (`fetchRestoreDetail` → `restoreRepository.getTaskDetail`, sets `_selectedTask` if still open) — HVM:3040-3071, HVM:4533-4590. Feed was already refreshed by the earlier successful call's `refreshFeed()` — RR:135, RR:200
- Non-silent `fetchRestoreDetail` sets `DrilldownLoadState.Loading` first — HVM:4535; on fetch failure with state not VERIFICATION_PENDING/AWAITING_VERIFICATION/verificationStatus PENDING it sets `DrilldownLoadState.Error` — HVM:4596-4609
- `toast.action_failed` English: RL "Action failed — try again" — `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:526-529`; HL "Something went wrong, please try again" — `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:1026-1029` (which wins: not settled, see above)

### Technician-named task: RECALL succeeds, TRIGGER fails
- Path is the overflow Resolve (executor not self, ASSIGNED_TECHNICIAN) — TDS:459-468, TDS:717-730 → `needsRecallFirst` — HVM:3034
- RECALL_TASK from ASSIGNED_TECHNICIAN → `CandidateState.ACCEPTED` on the server (comment "v1.7-DIFF-A2 (was IN_PROGRESS)") — `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/domain/service/RestoreCandidateStateMachine.java:119-120`
- App comments still say RECALL lands IN_PROGRESS: RR:195, HVM:2894
- RECALL clears `assignedTechnicianId` — `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/application/impl/RestoreCandidateServiceImpl.java:186-188`; reason code `TASK_RECALLED_FROM_TECHNICIAN` — RCS:802
- RECALL success records analytics `TECHNICIAN_ASSIGNED` with `ASSIGNEE_TYPE_SELF` — HVM:2881-2891
- TRIGGER failure branch: toast `toast.action_failed`, detail re-fetch, no re-assign — HVM:3067-3071
- So per lines: task left server-side in ACCEPTED with no assigned technician (if the RECALL transaction committed), and the CSP sees only `toast.action_failed` ("Action failed — try again" / "Something went wrong, please try again"). No message mentions the recall.
- Next primary-CTA tap from ACCEPTED: resolve dialog only if `isSelf && (!hasTeam || restoreSelfExplicitlyPicked)`, else `onRestoreAssignClick()` — TDS:1145-1148. What `executor`/`isSelf` the gateway returns for ACCEPTED with null technician: not settled: did not trace gateway detail mapping for this question.

---

## 2. "Customer's recharge has expired — visit anyway" notice

### Gateway (csp-gateway-service)
- Static map `PLAN_INACTIVE_NOTICE = Map.of("RECHARGE_EXPIRED", "notice.plan_inactive")` — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/service/IssueTypeLabels.java:29-31`
- `KIT_REQUIRED = Map.of("ADAPTER", List.of("kit.adapter", "kit.netbox"))` — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/service/IssueTypeLabels.java:25-27`
- `planInactiveNotice(issueType)` returns null for null or unmapped issueType; `kitRequired` returns empty list — IssueTypeLabels.java:33-41
- Keyed by `issueType` = TAS `secondary_subtype` (class KDoc) — IssueTypeLabels.java:6-8
- Set on the drilldown detail in `assembleTaskDetail`: `issueType = (String) candidate.get("secondary_subtype")`, `planInactiveNotice = IssueTypeLabels.planInactiveNotice(issueType)`, passed into `new TaskDetail(...)` — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/service/RestoreFacadeService.java:180-186`, RestoreFacadeService.java:228-229
- Served by `GET /service-resolution/{taskId}/detail` — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/controller/ServiceResolutionController.java:31-36`; `getTaskDetail` — RestoreFacadeService.java:105
- Field `String planInactiveNotice` on the `TaskDetail` record — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/dto/response/TaskDetail.java:75-78`; gateway Jackson is `property-naming-strategy: SNAKE_CASE` (so wire name `plan_inactive_notice`) — `csp-os-yaml/services/csp-gateway-service/src/main/resources/application.yml:15`
- Home feed: no reference to `planInactive` anywhere in gateway `src/main` outside IssueTypeLabels, RestoreFacadeService and restore TaskDetail (grep `planInactive|plan_inactive|PlanInactive`). Feed carries only `issue_type` = `card.secondarySubtype()` for RESTORE — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:647-648`; `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/TaskCardResponse.java:90-93`

### wiom-csp-app
- Wire field `@SerialName("plan_inactive_notice") val planInactiveNotice: JsonElement? = null` — `wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/RestoreApiService.kt:263`
- Mapped `planInactiveNoticeKey = planInactiveNotice.toPlanInactiveNoticeKey()` — `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/RestoreRepository.kt:426` (only assignment in app `src/main` per grep)
- Normaliser: string → trimmed string used as key; `true` → `DEFAULT_PLAN_INACTIVE_NOTICE_KEY = "restore.notice.plan_inactive"`; false/null/blank/other → `""` — RestoreRepository.kt:472-485
- Model field `val planInactiveNoticeKey: String = ""` — `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/TaskDetail.kt:117-119`
- Rendered in the briefing section (`drilldown.briefing_question`), under the issue-type line: `if (task.planInactiveNoticeKey.isNotEmpty())` → `Text(text = WiomLabels.get(task.planInactiveNoticeKey), style = WiomTextStyle.body, color = WiomColors.textSecondary)` — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt:235-258`
- `notice.plan_inactive` English "Customer's recharge has expired — visit anyway" (Hindi "ग्राहक का रिचार्ज खत्म है — फिर भी विज़िट करनी है") — `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:466-469`
- Alias `restore.notice.plan_inactive` with identical text — `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:462-465`; KDoc explains the alias — RestoreRepository.kt:459-471
- Kit list rendered right after, from `task.kitRequiredLabelKeys` — RestoreDrilldownContent.kt:259-262

### Technician-App
- grep `planInactive|plan_inactive|PlanInactive` over Technician-App `*.kt` and `*.json`: no hits. grep for `"...notice..."` keys in `Technician-App/app/src/main/assets/*.json`: no hits.
- Technician detail DTO `RestoreDetailResponse` (from `GET service-resolution/{task_id}/detail`) declares no `plan_inactive_notice` field (fields: id, task_type, current_state, locality, service_address, issue_type, deadline_display, customer_phone, customer_phone_masked, connection_id, masked_call_available, device_id, isp_identifier_*, proof_steps, resolve_enabled, diagnose_available, timeline, past_issues) — `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/service/RestoreApiService.kt:16-17`, RestoreApiService.kt:57-78; JSON `ignoreUnknownKeys = true` — `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/di/NetworkModule.kt:49`
- Technician briefing section renders issue label (`"issue.${issueTypeEnum}"`, from `connectionInfo.secondarySubtype` else `detail.issueType`) then proof steps; no notice row — `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownScreen.kt:323-345`
- So the Technician drilldown neither reads nor shows the plan-inactive notice (per the above greps and DTO).

### TAS secondary subtypes
- TAS stores `secondarySubtype` as a String copied from the inbound event (`entity.setSecondarySubtype(event.secondarySubtype())`) — RCS:87; resync `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/application/impl/InboundEventProcessingServiceImpl.java:60`
- TAS comment lists RESTORE subtypes added by issue #1286 "TV_CAMERA/ADAPTER/RECHARGE_EXPIRED/INCOMPLETE_INSTALLATION" — `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/aggregation/model/TasCandidate.java:77-79`; "INCOMPLETE_INSTALLATION (A3) and all pre-existing subtypes pass through unchanged" — `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/api/dto/CandidateResponse.java:53-56`
- No subtype enum in TAS (grep `enum .*Subtype` in csp-tas-service: none). The enum lives upstream in support-resolution: NO_INTERNET, SLOW_INTERNET, INTERMITTENT_DROPS, FREQUENT_DISCONNECTION, DROPS_IN_SPECIFIC_AREA, INCOMPLETE_INSTALLATION, POOR_SIGNAL_QUALITY, DEVICE_NOT_CONFIGURED, CABLE_ISSUE, NETWORK_OUTAGE, TELEMETRY_THRESHOLD_BREACH, PLATFORM_DEGRADATION, SUPPLY_BLOCKED, RECHARGE_DONE_NO_INTERNET, OPTICAL_POWER_OUT_OF_RANGE, TV_CAMERA, ADAPTER, RECHARGE_EXPIRED — `csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/domain/model/SecondarySubtype.java:3-24`
- Kapture agent text seed: `'others | recharge expired (service issue)'` → `RECHARGE_EXPIRED` (also TV_CAMERA, ADAPTER) — `csp-os-yaml/services/csp-support-resolution-service/src/main/resources/db/migration/V19__create_ticket_type_registry.sql:26-29`
- TAS direct-resolve subtypes `Set.of("TV_CAMERA", "ADAPTER", "RECHARGE_EXPIRED")` — `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/domain/service/RestoreCandidateGuards.java:27`; `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/domain/service/AllowedActionsResolver.java:46`
- `RECHARGE_EXPIRED` is the only key in the gateway notice map; it maps to no kit (kit map has only ADAPTER) — IssueTypeLabels.java:25-31

---

## 3. Calling the customer from the restore drilldown

### CSP app — handler
- Drilldown call button: `onCallClick = { toastMessage = WiomLabels.get("toast.call_connecting"); onIvrCallClick(task) }` — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:1163-1166`; `toast.call_connecting` English "Connecting call..." — `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:426-429`
- Wrapped by a call-permission guard: `onIvrCallClick = rememberIvrCallPermissionGuard(... onCallReady = homeViewModel::onIvrCallClick` — `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:473-475`
- Restore contact section: `isCallable = restoreCallable` (state not in closure set), `ivrCode = if (restoreCallable) ivrPin else null`, unavailable hint `contact.completed` / `contact.not_available` — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt:318-329`
- `onIvrCallClick(task)` — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1140-1192`:
  - blank `task.connectionId` → toast `contact.not_available`, return — HVM:1154-1159 (English "Call not available" — `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json:494-497`, `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:474-477`; install file has "Call not available right now" — `wiom-csp-app/app/src/main/assets/install_labels_v1.4_hi_en.json:22-25`)
  - `"RESTORE" -> CallContext.RESTORE` (SHIFTING also maps to RESTORE) — HVM:1160-1169
  - `val useFallback = !ivrService.isIvrEnabled || _ivrPin.value == null` — HVM:1170
  - fallback → `ivrService.customerMobileFor(connectionId, callContext)`; else `ivrService.maskedNumberFor(...)` — HVM:1172-1176
  - success → `_dialNumber.tryEmit(number)` + `CALL_INITIATED` with `CALL_METHOD = if (useFallback) "direct" else "exotel"` — HVM:1177-1189
  - failure → log only, no toast — HVM:1190
- `dialNumber` collector fires `Intent.ACTION_CALL` `tel:$number` (exception swallowed: "CALL_PHONE not granted") — `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:215-227`

### CSP app — flag `ivr_enable`
- `isIvrEnabled` = `featureFlag.isIvrOn` — `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrService.kt:35`
- `isIvrOn` = `prefs.getBoolean(KEY_IVR_ENABLE, true)` (code default `true`, SharedPreferences `wiom_ivr`) — `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrFeatureFlag.kt:29-30`, IvrFeatureFlag.kt:43-46
- `refresh()` writes `rc.getBoolean(KEY_IVR_ENABLE)` into prefs after `fetchAndActivate`; on exception keeps cached value — IvrFeatureFlag.kt:32-41
- No in-app Remote Config default for `ivr_enable` found: the only `setDefaultsAsync` is `RcLogGate.buildDefaultsMap()` (logging keys) — `wiom-csp-app/core/logging/src/main/java/com/wiom/csp/core/logging/RcLogGate.kt:51`, RcLogGate.kt:101-105. Value returned by `rc.getBoolean` when the key is absent server-side: not settled in repo code (Firebase SDK default).
- Other flags in this path: none found in `onIvrCallClick`/`fetchIvrPin` beyond `isIvrEnabled` — HVM:1140-1192, HVM:5167-5178

### CSP app — PIN and number endpoints
- PIN fetched after the restore detail loads: `fetchIvrPin(taskId, "RESTORE")` — HVM:4590; `fetchIvrPin` returns early if `!ivrService.isIvrEnabled`; sets `_ivrPin` only if the task is still selected; failure → log only — HVM:5167-5178
- `_ivrPin` cleared on drilldown dismiss — HVM:5751
- `ivrPinFor` → failure if flag off, else `ivrRepository.fetchIvrPin` — IvrService.kt:203-208; repository fails on blank pin: `check(response.pin.isNotBlank()) { "IVR pin-registry returned blank pin" }` — `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/IvrRepository.kt:117-125`
- PIN endpoint `POST api/v1/ivr/pin-registry/csp/pin` — `wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/IvrApiService.kt:50-53`; gateway proxies it to `baseUrl + "/api/v1/ivr/pin-registry/csp/pin"` — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/ivrcalling/controller/IvrPinRegistryController.java:18-30`, `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/ivrcalling/client/IvrCallingClient.java:118-121`; gateway `ivr-url: ${IVR_SERVICE_URL}` — `csp-os-yaml/services/csp-gateway-service/src/main/resources/application.yml:459-461`
- Masked number: `POST ivr-calling/csp/{cspId}/calls` — IvrApiService.kt:36-41; gateway resolves connection → customerId → mobile, then calls ivr-service `"%s/api/v1/csp/call/initiate"` — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/ivrcalling/controller/IvrCallingController.java:49-67`, IvrCallingClient.java:55-66
- Raw number: `POST ivr-calling/csp/{cspId}/customer-mobile` — IvrApiService.kt:43-48; gateway returns `new CustomerMobileResponse(info.mobile())` (same two-hop lookup, no ivr-service call) — IvrCallingController.java:69-85
- So with flag off, or with no PIN in `_ivrPin` (fetch failed / blank / 404), the CSP app dials the customer's raw mobile via `customer-mobile` — HVM:1170-1176, IvrService.kt:166-196

### Technician-App
- `onIvrCallClick(connectionId)`: blank → return; `analyticsTracker.callInitiated(...)` fires before the call; `useFallback = !ivrService.isIvrEnabled || _ivrPin.value == null`; fallback `customerMobileFor(connectionId, CallContext.RESTORE)` else `maskedNumberFor(...)`; success → `_dialNumber.tryEmit`; failure → log only — `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownViewModel.kt:138-155`
- `fetchIvrPin()` (after detail load, RestoreDrilldownViewModel.kt:105): returns if flag off; `ivrPinFor(taskId, "RESTORE")` — RestoreDrilldownViewModel.kt:157-164; blank pin → failure — `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/ivr/IvrRepository.kt:66-74`
- Flag refreshed on drilldown init: `ivrService.refreshIvrFlag()` — RestoreDrilldownViewModel.kt:72
- `IvrFeatureFlag.isIvrOn = prefs.getBoolean(KEY_IVR_ENABLE, true)` (code default `true`, key `"ivr_enable"`) — `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/ivr/IvrFeatureFlag.kt:28-29`, IvrFeatureFlag.kt:43-46; refresh writes RC value only when fetch task succeeds — IvrFeatureFlag.kt:31-41
- Endpoints: `ivr-calling/csp/{userId}/calls`, `ivr-calling/csp/{userId}/customer-mobile`, `api/v1/ivr/pin-registry/csp/pin` — `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/service/IvrApiService.kt:11-32`
- UI: call button `contact.call_action` → `triggerIvrCall` → toast `toast.call_connecting` + CALL_PHONE permission launcher → `onIvrCallClick` — `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownScreen.kt:268-284`, RestoreDrilldownScreen.kt:466-472; PIN hint shown only `if (!ivrPin.isNullOrBlank())` using `contact.ivr_code_hint` — RestoreDrilldownScreen.kt:475-489; English "Enter this code when asked on the call - {code}" — `Technician-App/app/src/main/assets/install_labels_v1.4_hi_en.json:22-25`
- `dialNumber` → `Intent.ACTION_CALL` — RestoreDrilldownScreen.kt:117-123

### ivr-service — `IVR_USER_CONNECTION_ENABLED` and cohort
- `wiom.ivr.user-connection.enabled: ${IVR_USER_CONNECTION_ENABLED}` (no fallback value in the placeholder) — `ivr-service/src/main/resources/application.yml:198-199`
- Bound to `IvrRoutingProperties.enabled` (`boolean`) — `ivr-service/src/main/java/com/wiom/userconnection/application/config/IvrRoutingProperties.java:7-12`
- At allocation: `boolean visible = ivrRoutingProperties.isEnabled() || cohortRepository.existsByCspId(request.getCspId())` — `ivr-service/src/main/java/com/wiom/userconnection/application/service/impl/PinRegistryServiceImpl.java:104`; stored as `.visible(visible)` on both CUSTOMER and CSP registry rows — PinRegistryServiceImpl.java:143-172
- `visible` also gates the tickets-portal push (`pin(visible ? customerPin : null)`, `isPinApplicable`) — PinRegistryServiceImpl.java:174-185 — and the PIN notification send (`if (visible)`) — PinRegistryServiceImpl.java:187-200
- On PIN read: `resolvePinValue` returns `""` when `!entity.isVisible() && !ivrRoutingProperties.isEnabled()` ("Hidden pins are withheld from the caller (empty string) rather than treated as not-found") — PinRegistryServiceImpl.java:612-618; `fetchCspPin` uses it — PinRegistryServiceImpl.java:604-610; controller returns 200 with that value, 404 `PIN_NOT_FOUND` only when no row — `ivr-service/src/main/java/com/wiom/userconnection/infra/PinRegistryController.java:78-96`
- Both apps treat a blank PIN as a failure → `_ivrPin` stays null → raw-number fallback (CSP IvrRepository.kt:122; Technician IvrRepository.kt:71)
- Same flag+cohort check on masked calling: `initiateCspCall` returns `request.customerNumber()` ("bypassing bridge") when `!ivrRoutingProperties.isEnabled() && !cohortRepository.existsByCspId(sim.getCspId())` — `ivr-service/src/main/java/com/wiom/userconnection/application/service/impl/CallServiceImpl.java:114-124`; similar in `storeCallerInfoAndGetMaskedNumber` — CallServiceImpl.java:51-62
- PIN resolve on the inbound IVR call path (customer keys in PIN): not settled: did not trace the Exotel webhook PIN lookup for the visible flag (searched `isEnabled()` usages: only PinRegistryServiceImpl:104, :614 and CallServiceImpl:58, :121)

### Who allocates PINs for restore tasks
- ivr-service route `POST /api/v1/ivr/pin-registry/allocate` → `pinRegistryService.allocate(request)` — PinRegistryController.java:35, :41-44; RESTORE-only PIN reuse within the same `ticketId` — PinRegistryServiceImpl.java:110-131
- Searched all repos under the code root for `pin-registry/allocate`, `pin-registry"`, `/allocate"` in java/kt/py/cs/yml/yaml/ts: no caller outside ivr-service (hits are ivr-service itself, the gateway's `/csp/pin` proxy, and unrelated `/allocate` routes in booking-service-java / CustomerApp). `.allocate(` in ivr-service is called only from the controller (PinRegistryController.java:44). No listener (`@RabbitListener/@SqsListener/@KafkaListener/@EventListener`) in ivr-service.
- csp-bridge-service defines `CSP_IVR_URL` only in profile yml (`csp-os-yaml/services/csp-bridge-service/src/main/resources/application-qa.yml:16`, `application-local.yml:15`) with no reference in its `src/main/java`; TAS's IVR client calls only `/api/v1/call/initiate` — `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/ivr_calling/infrastructure/client/HttpIvrMicroserviceAdapter.java:37`
- ivr-service docs (not code) say "Bridge service creates a new ticket candidate. It calls this endpoint" — `ivr-service/src/main/java/com/wiom/userconnection/docs/ivr-pin-registry-flow.html:513`
- not settled: the code-level caller of `/allocate` for RESTORE is not in this snapshot.

---

## 4. CSP app diagnose sheet (`showDiagnoseSheet`)

- Declared `var showDiagnoseSheet by remember { mutableStateOf(false) }` — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:282`
- Only line that sets it true: `showDiagnoseSheet = true` inside the `onDiagnoseClick = { onDiagnoseSheetTracked(...); showDiagnoseSheet = true }` lambda passed to `RestoreDrilldownContent` — TDS:1181-1184 (grep `showDiagnoseSheet` in TDS: lines 282, 1183, 1387, 1389, 1390)
- `RestoreDrilldownContent` declares the parameter `onDiagnoseClick: () -> Unit` but never invokes it: the only occurrence of `onDiagnoseClick` (or any "diagnose", case-insensitive) in that file is the parameter declaration — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt:90`
- So no button reaches TDS:1183; the lambda chain ends at an unused parameter.
- Sheet render: `if (showDiagnoseSheet) DiagnoseFaultSheet(onDismiss = { showDiagnoseSheet = false }, onSubmit = { _, _ -> showDiagnoseSheet = false }, onSubmitTracked = {...})` — `onSubmit` makes no API call — TDS:1387-1393
- A separate `RestoreViewModel.onDiagnoseClick()` sets its own `_showDiagnoseSheet` — `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreViewModel.kt:286-288`; no reference to `RestoreViewModel` outside its own file in app `src/main` (only a KDoc mention at `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/RestoreRepository.kt:248`)

---

## 5. Technician feed filter vs. detail and action endpoints

### Feed (confirmed)
- `GET /home/feed` passes `extractCspId`, `extractRole` (first value of JWT `roles` claim) and `extractCspUserId` to `buildFeed` — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/controller/HomeFeedController.java:36-44`, HomeFeedController.java:84-87
- `boolean isTechnician = "TECHNICIAN".equalsIgnoreCase(role); if (isTechnician && cspUserId != null) queue = queue.stream().filter(c -> cspUserId.equals(c.executorId())).toList();` — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:325-331`
- Filter skipped when `cspUserId` is null — HomeFeedService.java:327

### `/home/tasks/{id}` (used by Technician restore drilldown for connection info)
- Technician restore VM fetches `repository.getConnectionInfo(taskId)` "from home drilldown API" in parallel with the restore detail — `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownViewModel.kt:79-92`
- `GET /home/tasks/{executionCandidateId}`: `cspUserId` set only for TECHNICIAN role — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/HomeController.java:38-48`
- Ownership check: `if (technicianUserId != null && !technicianUserId.equals(card.executorId()))` → 403 `"TASK_NOT_ASSIGNED_TO_TECHNICIAN"`, applied on both live-queue and by-id fallback paths — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/service/HomeFacadeService.java:96-129`

### Restore drilldown detail `GET /service-resolution/{taskId}/detail`
- Controller extracts only `cspId` from the token; no role / cspUserId read — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/controller/ServiceResolutionController.java:31-38`
- `getTaskDetail(cspId, taskId, authToken)`: finds the candidate in `getCandidates(cspId)` (`/es-support-resolution/csp/{cspId}/candidates`) else falls back to `getDetailRaw(taskId)`; no executor/member comparison in the method — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/service/RestoreFacadeService.java:105-128`; client URLs `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/client/TasRestoreClient.java:35-36`, TasRestoreClient.java:101-102
- TAS by-id detail `GET /api/restore/candidates/{candidateId}/detail` takes no cspId and does `repository.findById(candidateId)` only; guarded by `@CheckPermission(action = "QUERY_CANDIDATES", resource = "RESTORE_FEED")` — `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/api/RestoreCandidateDetailController.java:25-37`
- So no technician-member check on this detail path in gateway code.

### Restore action `POST /restore/candidates/{candidateId}/actions/{actionId}`
- Gateway controller extracts only `cspId` and forwards — `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/controller/RestoreController.java:44-53`; facade passes straight to client — RestoreFacadeService.java:40-42; client path `"/api/csp/" + cspId + "/candidates/" + candidateId + "/actions/" + actionId` — TasRestoreClient.java:59-60
- TAS `CandidateCommandController.executeAction` with `@CheckPermission(action = "EXECUTE_ACTION", resource = "RESTORE_COMMAND")`; no member/executor parameter — `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/api/CandidateCommandController.java:17-52`
- TAS `loadAndValidate`: `findById`, `enforceNotTerminal`, and `if (cspId != null && !entity.getCspId().equals(cspId))` → `ACCESS_DENIED` — CSP-level only; no comparison with `assignedTechnicianId` or the caller's user id — `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/application/impl/RestoreCandidateServiceImpl.java:716-725`
- What `@CheckPermission` evaluates per role (Permit.io policy): not settled: policy data not in code root (searched only the annotation sites).
- Server records actor role on TRIGGER_*_VERIFICATION (`ResolverActorType.fromJwtRole(CorrelationFilter.currentActorRole())`) but does not gate on it — RCS:192-199

---

## 6. NetBox swap: Help, and the physical-setup CTA chain

### Help (`onHelp`) — wiom-csp-app
- Host wires `onHelp = { viewModel.trackCallInitiated() }` on INTRO, PHYSICAL_SETUP, VERIFYING, PHOTO_EDU and SUCCESS — `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapHostScreen.kt:53`, :110, :122, :126, :147
- Screens render `TextButton(onClick = onHelp)` with label `swap.help` — e.g. `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapIntroScreen.kt:85-87` (same pattern PhotoEdu :85, Success :89, PhysicalSetup :87, Verifying :92); English "Help" — `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json:6-9`
- `trackCallInitiated()` body: `trackSwap(Events.CALL_INITIATED, mapOf(EventProps.TARGET to "support"))` — `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/NetBoxSwapViewModel.kt:639-641`; `trackSwap` only calls `analytics.track(...)` with MODULE NETBOX and EXECUTION_ID — NetBoxSwapViewModel.kt:624-633
- So Help records an analytics event only; no dial, navigation or sheet in those lines.

### Help (`onHelp`) — Technician-App
- Host wires `onHelp = {}` (empty lambda) on INTRO, PHYSICAL_SETUP, VERIFYING, PHOTO_EDU, SUCCESS — `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapHostScreen.kt:51`, :103, :117, :122, :146
- Scaffolding shows the `swap.help` button whenever `onHelp != null` (`onHelp: (() -> Unit)? = null`) — `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/SwapScaffolding.kt:32`, SwapScaffolding.kt:49-57; English "Help" — `Technician-App/app/src/main/assets/netbox_swap_labels_hi_en.json:14-17`
- No `trackCallInitiated` in Technician `NetBoxSwapViewModel.kt` (grep count 0). Button is visible and does nothing.

### Physical-setup CTA — wiom-csp-app (confirmed)
- CTA `swap.physicalSetup.ackCta` ("I've swapped the NetBox") → `onClick = onAcknowledge` — `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhysicalSetupScreen.kt:156-160`; label `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json:298-300`; host `onAcknowledge = viewModel::onPhysicalSetupAcknowledged` — NetBoxSwapHostScreen.kt:112
- `onPhysicalSetupAcknowledged()`: returns unless step is PHYSICAL_SETUP; `trackSwapPhysicalAcknowledged()`; step → PROCESSING; `performGateCheck()` — NetBoxSwapViewModel.kt:358-363
- `performGateCheck()`: cancels `verificationJob`, launches one coroutine: `repository.checkGate(...)`; returns silently (`?: return@launch`) if `oldDeviceId`, `newDeviceId` or `confirmedReasonId` is null; on failure → `trackSwapFailureReported("error")`, step ERROR with `errorReturnStep = PHYSICAL_SETUP`; on success → `confirmPhysicalSwap()` in the same coroutine — NetBoxSwapViewModel.kt:367-393
- `confirmPhysicalSwap()` (suspend): `repository.confirmPhysical(taskId)`; failure → `trackSwapFailureReported("failed")`, step FAILED, `SwapError.SwapFailed` ("Post-confirm failure is non-retryable"); success → step VERIFYING, `startPollingLoop` — NetBoxSwapViewModel.kt:395-421
- Endpoints: gate `POST tasks/{taskId}/netbox-swap`, confirm `POST netbox/swap/{taskId}/confirm-physical` — `wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/SwapApiService.kt:22-31`
- `performGateCheck()` is also called from `onErrorRetry()` when the return step is PROCESSING — NetBoxSwapViewModel.kt:572-579

### Physical-setup CTA — Technician-App (confirmed)
- CTA `swap.physicalSetup.ackCta` → `onClick = onAcknowledge` — `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhysicalSetupScreen.kt:95-98`; host `onAcknowledge = viewModel::onPhysicalSetupAcknowledged` — Technician NetBoxSwapHostScreen.kt:99-106; English "I've swapped the NetBox" — `Technician-App/app/src/main/assets/netbox_swap_labels_hi_en.json:246-248`
- `onPhysicalSetupAcknowledged()`: step guard; step → PROCESSING; `performGateCheck()` (no analytics call here) — `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/NetBoxSwapViewModel.kt:284-288`
- `performGateCheck()`: same structure — `checkGate`, null-guard `return@launch`, failure → log + ERROR (`errorReturnStep = PHYSICAL_SETUP`), success → `confirmPhysicalSwap()` in same coroutine — Technician NetBoxSwapViewModel.kt:292-318
- `confirmPhysicalSwap()`: `confirmPhysical(taskId)`; failure → log + FAILED / `SwapError.SwapFailed`; success → VERIFYING + `startPollingLoop` — Technician NetBoxSwapViewModel.kt:320-346
- Endpoints `POST tasks/{taskId}/netbox-swap`, `POST netbox/swap/{taskId}/confirm-physical` — `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/data/api/SwapApiService.kt:32-40`
- Retry path: `if (target == SwapStep.PROCESSING) performGateCheck()` — Technician NetBoxSwapViewModel.kt:493
