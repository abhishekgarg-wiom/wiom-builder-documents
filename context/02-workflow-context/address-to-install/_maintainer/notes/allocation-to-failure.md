# Pointer notes — allocation to failure (address-to-install)

Snapshot: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Paths below are relative to that root.
`CLOS` = `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle`.
`BKG` = `booking-service-java/src/main/java/com/wiom`.

## 1. Connection request intake

### Connection Lifecycle OS
- `CLOS/api/InboundEventController.java:28-46` — `POST /events/connection-request`; `@CheckPermission` is commented out (TODO "once customer-app sends Authorization header"); returns `{connectionId}` with 200. Headers X-Correlation-Id etc. are optional on this route only (other routes require them, e.g. :55-60).
- `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/resources/public-endpoints.yml:41-46` — `/events/connection-request` and `/events/user-cancellation` listed as public (no auth), with the same TODO comment. :26-39 also lists the `/internal/task/process-*` timer callbacks as public.
- `CLOS/domain/event/inbound/ConnectionRequest.java:17-44` — fields: eventId, eventType, timestamp, sourceOs, sourceSurface, eventVersion, customerId, optional zoneId, serviceAddress map, planId, bookingFeeConfirmed, required lat/lng (range-validated), optional candidateCsps (partner ids), optional candidateCspsWithRadius.
- `CLOS/application/impl/InboundEventProcessingServiceImpl.java:62-64` — in-flight set = {REQUESTED, PENDING_INSTALL}.
- `…InboundEventProcessingServiceImpl.java:70-99` — handler: event-id idempotency (keyed on eventId+customerId), source guard `sourceSurface == CUSTOMER_APP`, advisory lock on customerId, then if the customer already has a REQUESTED/PENDING_INSTALL connection it returns that existing connectionId (200) and creates nothing.
- `…:101-113` — zone resolved from lat/lng via Capacity Coverage port (`resolveZone`); no zone → `UnserviceableLocationException`; a supplied zoneId that differs from the resolved one → `ZoneMismatchException`.
- `…:115-145` — creates connection in REQUESTED with retryCount 0, copies lat/lng into serviceAddress JSON, records history + idempotency, emits internal `ConnectionStateChanged(null→REQUESTED)` (which arms the request-expiry timer, see below).
- `…:147-208` — candidateCsps converted from LCO partner ids to CSP ids through the gateway resolver; unresolved ids are dropped (all dropped if resolver returns empty). Same re-keying for candidateCspsWithRadius.
- `…:210-216` — best-effort `seedEligibility` call to Capacity Coverage for the resolved candidate CSPs.
- `…:218-227` — emits `CL_CONNECTION_REQUESTED` carrying zone, address, planId, request type "NEW", candidate lists (consumed by Demand Allocation OS).
- `CLOS/infrastructure/scheduling/ConnectionTimeoutScheduler.java:53-71` — AFTER_COMMIT listener on state change: cancels the timer of the state left, schedules the timer of the state entered (EventBridge one-shot). Failures logged only.
- `…ConnectionTimeoutScheduler.java:74-79,138` — only REQUESTED arms a timer (`cl-p75` → `/internal/task/process-request-expiry`). PENDING_INSTALL (P74), PAUSED (P76) and PENDING_DEACTIVATION (P77) mappings are commented out (de-wired), :80-137.
- `CLOS/infrastructure/config/ConnectionLifecycleParameters.java:23-27` — Java defaults: P74 install window 72h, P75 request expiry 7 days, P77 deactivation timeout 30 days, P78 install retry max 3.
- `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/resources/application.yml:164-168` — P74/P75/P77/P78 bound from env vars `${P75_REQUEST_EXPIRY}`, `${P78_INSTALL_RETRY_MAX}` etc. with no default in yml. NOT SETTLED: deployed P75/P78 values — no env/helm file for them in the snapshot outside PRD yaml (PRD not used).

### Booking service — sender
- `BKG/service/impl/CspConnectionService.java:36-52` — `sendConnectionRequest`: Feign call to CLOS inside try/catch; any exception is logged as warn and swallowed ("fire-and-forget… booking will continue"). No retry, no persisted marker of failure.
- `BKG/service/impl/CspConnectionService.java:62-95` — `sendUserCancellationEvent`: builds USER_CANCELLATION with customerId = booking accountId, sourceOs/sourceSurface constants, deactivationSource default USER_INITIATED; also fire-and-forget.
- `BKG/service/impl/AddressService.java:1200-1288` — `sendConnectionRequestEventForG2`: resolves/creates accountId (customerId); if both rank-order lists missing and booking has coordinates, back-fills from Genie `/get-promise` (:1216-1232); candidateCsps = `booking.rankOrderPartners`, radius per partner from `rankOrderPartnersRadius` (:1234-1249); serviceAddress = line1/city/postalCode (:1251-1260); planId = PAYG constant, `bookingFeeConfirmed(false)` hard-coded (:1262-1278).
- `BKG/service/impl/AddressService.java:183-209` — `handleG2TriggerRouting`: Redis `setIfAbsent` lock `idem:g2-trigger:<mobile>` 60s blocks duplicates; on Redis failure proceeds; then sends the connection request and publishes booking verification events.
- `BKG/service/impl/AddressService.java:85-111,128-138` — path A (`updateBookingAddressWithG2Trigger`): fires when status < G2_TRIGGERED and the request passes `parseAndCheckShouldGinieTrigger`, and (group G/H, or payment status BOOKING_AMOUNT_VERIFIED); sets status G2_TRIGGERED.
- `BKG/service/impl/AddressService.java:922-978` — path B (`saveCustomerAddress`): fires when address has street + booking has coordinates + (group G/H or booking amount verified) + status not already ≥ G2_TRIGGERED; then `triggerG2AfterAddressSubmission` (:1059-1094) which also sends BOOKING_CONFIRMED comms, schedules zero-partner-interest / no-active-interest checks and calls `bookingLifecycleService.onBookingConfirmed`.
- `BKG/service/impl/AddressService.java:1120-1180` — `triggerJGroupAllocationIfReady` (slot-first groups only, `isSlotFirst`): requires status CUSTOMER_SLOT_CONFIRMED (27) or CX_CONFIRMED_BUT_SLOT_BREACHED (22), address street present, `g2TriggeredTime == null` (latch), coordinates present; then ensures rank order, calls `handleG2TriggerRouting`, sets `g2TriggeredTime`, publishes booking-confirmed event, calls `onBookingConfirmed`. Whole method swallows exceptions (`J_ALLOCATION_TRIGGER_FAILED`).
- Callers of the J-group trigger: `BKG/service/impl/AddressService.java:114,978` (address saves), `BKG/service/impl/QueueConsumerService.java:532,556` ("payment_confirmed"), `BKG/service/impl/SlotConfirmationHandler.java:252` ("accept_after_payment").
- `BKG/service/impl/AddressService.java:985-1054` — slot-first address save also sends address-ack, booking-confirmed info card (date, booking fee, sdAmount, free plan days), support-number and "finding engineer" chat messages.

## 2. Routing (Demand Allocation OS)

`DAS` = `csp-os-yaml/services/csp-demand-allocation-service/src/main/java/io/wiom/csp/demand_allocation`.

### States
- `DAS/domain/model/AllocationState.java:3-12` — UNASSIGNED, ASSIGNED, DECLINED, ACCEPTED, ACTIVE, REALLOCATION_PENDING, REASSIGNED, RELEASED.
- `DAS/domain/service/AllocationStateMachine.java:15-23` — allowed transitions: UNASSIGNED→ASSIGNED; ASSIGNED→ACCEPTED/DECLINED/UNASSIGNED; DECLINED→UNASSIGNED; ACCEPTED→ACTIVE/REALLOCATION_PENDING/RELEASED; ACTIVE→REALLOCATION_PENDING/RELEASED; REALLOCATION_PENDING→REASSIGNED; REASSIGNED→ACTIVE/RELEASED. (The CL-retry handler and CL-deactivated handler set states directly without calling this validator — see below.) NOT SETTLED: no `CandidateState` type exists in DAS; the candidate state enum lives in TAS (section 3).

### Intake
- `DAS/application/impl/InboundEventProcessingServiceImpl.java:43-73` — on `CL_CONNECTION_REQUESTED`: creates allocation row UNASSIGNED / NEW_DEMAND, stores candidateCsps and a cspId→radius map.
- `…:76-107` — runs routing; on success → ASSIGNED, stamps assignedAt and `p41DeadlineAt` (calculator), emits `ALLOCATION_ASSIGNED` (connection, csp, allocation id, zone, deadline, radius, event type) and `AcceptanceWindowOpened` (arms the P41 timer). Comment: "No auto-accept: dwell in ASSIGNED until the CSP proposes a slot or P41 elapses."
- `…:108-123` — on failure: retryCount+1; at ≥ P50 emits `ALLOC_STATE_ROUTING_FAILURE` with flag RETRY_EXHAUSTED and `cspEverAssigned = assignedAt != null`; otherwise emits `AllocationHeld` (per-connection held-allocation timer).

### Routing engine — candidate order
- `DAS/application/impl/RoutingEngineServiceImpl.java:62-86` — stage 1 zone classification; stage 2 mode (EMERGENCY if active override, CONTINUITY if ≤1 eligible CSP in zone, else NORMAL — :503-520); continuity mode kills routing if the sole provider is SUSPENDED or FPV_FLAGGED (:530-534).
- `…:88-104` — stage 3: booking's candidate list is used as an **allow-list filter** over zone exposure rows (`findByZoneId`); null or empty list → whole zone. The booking's rank order is not used as a sort key anywhere in the pipeline.
- `…:106-109` — loads the set of permanently suppressed CSPs for this connection (`findSuppressedCspIds`).
- `…:111-160` — stage 3.5 distance band (only if `distanceBandingEnabled`, not already widened, and some radius supplied): near band = radius < cutoff (default 50 m) or unknown; if no near CSP passes the gate and far CSPs exist, re-runs the gate over all and marks the allocation widened (one-way).
- `…:343-395` — eligibility gate per CSP, in order: permanent suppression → PERMANENT_REFUSAL; exposure/guard ineligibility → INELIGIBLE_EXPOSURE_BAND; P51 cooldown → P51_COOLDOWN; P195 same-connection cap → P195_PING_PONG; else eligible. `allExhausted` = every candidate suppressed or P195-capped.
- `DAS/domain/service/AllocationGuards.java:152-168` — `isEligible`: exposure band eligible, CSP not in exit, not suspended, not FPV-flagged, below P46 cap (NORMAL) or continuity cap (CONTINUITY), abort cool-off not active.
- `RoutingEngineServiceImpl.java:198-229` — no eligible CSP → failure "No eligible CSP in zone", flag LOOP_EXHAUSTED if allExhausted. Comment :188-196: the single-CSP continuity fallback was removed; a single-CSP zone where the CSP is excluded produces routing failure until CL's P75 expiry.
- `…:231-262` — stage 4 sort by quality tier rank; stage 4.5 distance within tier only if `distanceRankingEnabled` (nulls last); stage 5 load ratio (utilisation); existing-CSP preference within the top tier (:550-564); stage 6 tiebreak onboarding date ascending. First element selected.
- `…:536-548` — tier from exposure band: ELIGIBLE_FULL→TIER_1; ELIGIBLE_REDUCED+AT_RISK→TIER_2; ELIGIBLE_BASELINE→TIER_3; else TIER_4.
- `…:580-592` — P51 cooldown: CSP's latest `declinedAt` in `decline_cooldown_csp_ids` within P51 hours.
- `…:660-680` — P195: per-CSP assignment count on this connection ≥ limit.

### Parameters
- `DAS/infrastructure/config/DemandAllocationParameters.java:34-36` P41 acceptance window default 2h; `:46-47` timer tolerance 60s; `:55` working-hours gating default false; `:81-83` P50 max routing attempts default 5; `:85-87` P51 decline cooldown default 4h; `:126-129` P195 same-connection limit default 1 (comment: a CSP that fails/declines/times out is excluded from that connection); `:109-115` P191 held-allocation max age 168h; `:187,193,204` distance ranking/banding default off, cutoff 50 m.
- `csp-os-yaml/services/csp-demand-allocation-service/src/main/resources/application.yml:56,63,77,79,104` — P41, P50, P51, P195 bound from env with no yml default (working-hours gating defaults false). NOT SETTLED: deployed values.
- `DAS/application/impl/P41DeadlineCalculator.java:30-36` — deadline = assignedAt + P41 hours, or working-hours projection from the gateway when gating is on.

### Acceptance window timer
- `DAS/infrastructure/scheduling/AcceptanceTimeoutScheduler.java:42,52,64` — one-shot EventBridge task `da-p41-<connectionId>` armed on window opened, cancelled on window closed.
- `DAS/application/impl/SchedulingServiceImpl.java:70-120` — on fire: no-op unless still ASSIGNED and deadline (minus tolerance) passed; does not change its own state; emits `CL_SYSTEM_ACCEPTANCE_TIMEOUT` (reason TIMEOUT_P41) to TAS and waits for TAS's echo.
- `DAS/application/impl/InboundEventProcessingServiceImpl.java:785-804` — on `ES_INSTALL_CANCELLED_BY_UPSTREAM`: only reason TIMEOUT_P41 triggers `applyAcceptanceTimeoutReroute`; other reasons no-op.
- `DAS/application/impl/AllocationServiceImpl.java:203-246` — timeout reroute: only if still ASSIGNED; → UNASSIGNED, cspId cleared, P51 cooldown + P195 increment for the timed-out CSP, exit recorded as TIMEOUT_P41 (non-suppressing), DECLINE_PATTERN(TIMEOUT) emitted, then `rerouteAllocation`.
- `DAS/application/impl/BatchTriggerServiceImpl.java:34` — `runAllocationTimeoutSweep` cron backstop; `:100` `runHeldAllocationSweep`.
- `DAS/application/impl/SchedulingServiceImpl.java:43-66` — held-allocation timer: reroutes only if UNASSIGNED and retryCount < P50.

### Reroute and routing-failure limit
- `DAS/application/impl/AllocationServiceImpl.java:353-418` — `rerouteAllocation`: success → ASSIGNED with fresh P41 deadline + `ALLOCATION_ASSIGNED` + window opened; failure → retryCount+1, at ≥ P50 emits `ALLOC_STATE_ROUTING_FAILURE` (flag from engine or RETRY_EXHAUSTED, `cspEverAssigned = assignedAt != null`), else `AllocationHeld`.
- `CLOS/application/impl/InboundEventProcessingServiceImpl.java:1614-1671` — CL on routing failure: audit-only, no state change; closure only if connection still REQUESTED; reason = ATTEMPTS_EXHAUSTED_AFTER_CSP_FAILURES if `cspEverAssigned` (fallback retryCount>0) else NO_CSP_FINDABLE (wire `CL_CLOSURE_NO_CSP_FINDABLE`). Connection stays REQUESTED, so P75 expiry later fires a second closure (comment `BookingClosureSignalEmitter.java:27-40`).

### Decline
- `DAS/application/impl/InboundEventProcessingServiceImpl.java:730-775` — on `ES_INSTALL_DECLINED`: if allocation not ASSIGNED → no-op, recorded as DECLINE_AFTER_REROUTE (non-suppressing) unless RELEASED; else `declineAllocation` with reason (default CSP_DECLINED).
- `DAS/application/impl/AllocationServiceImpl.java:268-312` — decline: validates ASSIGNED→DECLINED but stores **UNASSIGNED** directly (DECLINED is never persisted), clears cspId, adds P51 cooldown, increments P195 count, records exit DECLINE (suppressing = permanent refusal for this connection), emits DECLINE_PATTERN(DECLINE) to Quality/Enforcement, closes P41 window, reroutes immediately.
- `DAS/domain/model/CspExitType.java:11-53` — suppressing exits: DECLINE and CSP_REPORTED_FAILURE only. DECLINE_AFTER_REROUTE, TIMEOUT_P41, SYSTEM_TIMEOUT do not suppress.
- `DAS/application/impl/CspExitRecorder.java:45-81` — writes `allocation_csp_exit` row with `suppressing` flag; skipped when cspId null; idempotent per source event.
- `DAS/infrastructure/persistence/AllocationCspExitRepository.java:22-24` — suppressed set = rows with `suppressing = true` for the connection.

### Install-failure retry intake
- `DAS/application/impl/InboundEventProcessingServiceImpl.java:474-614` — on `CL_STATE_CHANGED` with entryReason RETRY, PENDING_INSTALL→REQUESTED: rejects if REALLOCATION_PENDING/RELEASED; otherwise sets UNASSIGNED (no state-machine validation), previousCspId, P51 cooldown + P195 increment for failed CSP, exit recorded as CSP_REPORTED_FAILURE (suppressing) only when `exitActor == CSP`, else SYSTEM_TIMEOUT; then routes (same success/failure/P50 handling).

### Acceptance anchors
- `DAS/application/impl/AllocationServiceImpl.java:69-124` — three anchors share `acceptOn`: SLOT_PROPOSAL (`ES_INSTALL_SLOT_SELECTED`, no CSP check), EXPLICIT_ACCEPT (`ES_INSTALL_ACCEPTED`, CSP must equal allocation CSP), TECHNICIAN_ASSIGNMENT (`ES_INSTALL_TECHNICIAN_ASSIGNED`, CSP must equal allocation CSP). All no-op unless still ASSIGNED.
- `…:157-181` — `doAccept`: ACCEPTED, acceptance timestamp, emits `ALLOCATION_ACCEPTED` (→ CL T1 REQUESTED→PENDING_INSTALL, `CLOS/…/InboundEventProcessingServiceImpl.java:243-290`), closes P41 window.
- `DAS/application/impl/InboundEventProcessingServiceImpl.java:631-720` — handlers for the three ES events (skip when connectionId missing; idempotent).
- `CLOS/application/impl/InboundEventProcessingServiceImpl.java:273-287` — CL T1 emits `CL_STATE_CHANGED` with a display P74 deadline = entry + P74 (comment: CL no longer enforces it; TAS re-stamps).

### Manual controller
- `DAS/api/AllocationController.java:31-39` — `POST /api/demand-allocation/csps/{cspId}/accept`, `@CheckPermission(ACCEPT_ALLOCATION)`; calls `acceptAllocation(connectionId, cspId)`.
- `DAS/application/impl/AllocationServiceImpl.java:47-55` — manual accept validates the state transition only; the `cspId` path variable is used only in the log — it is not compared with the allocation's CSP.
- `DAS/api/AllocationController.java:41-58` — `POST …/csps/{cspId}/decline` marked `@Deprecated` (does not notify TAS; candidate may orphan); calls `declineAllocation` with the path cspId, which is recorded as the decliner without checking it equals the allocation CSP.

### CL deactivation effects on allocation
- `DAS/application/impl/InboundEventProcessingServiceImpl.java:348-375` — `CL_DEACTIVATION_INITIATED` records timestamp only, no release.
- `…:431-468` — `CL_CONNECTION_DEACTIVATED` releases the allocation from any non-RELEASED state (including an open ASSIGNED offer).

## 3. TAS install task creation and outbound signals

`TAS` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install`. `CWS` = `TAS/application/impl/CandidateWorkflowServiceImpl.java`.

### States and transitions
- `TAS/domain/model/CandidateState.java:23-84` — 17 in-flight + 7 terminal. Pre-arrival: ASSIGNED (transient, never persisted), ACCEPTED (deprecated), AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE, SLOT_SELECTED, AWAITING_CUSTOMER_SLOT_CONFIRMATION, SLOT_CONFIRMED_BY_CUSTOMER, SLOT_AUTO_CONFIRMED, AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED. Terminal: CONNECTION_ACTIVE, INSTALLATION_CANCELLED_ONSITE, INSTALLATION_REPORTED_FAILED, CANCELLED_BY_CUSTOMER, CANCELLED_BY_UPSTREAM, INSTALLATION_EXPIRED, DECLINED. The class javadoc :34-38 says "Every candidate is created here" for AWAITING_CSP_ACCEPTANCE, but creation code (below) only does so for the enrolled cohort.
- `TAS/domain/model/CandidateState.java:99-103` — decline/report-failure blocked only in INSTALLATION_IN_PROGRESS_POST_FEE, AWAITING_CUSTOMER_OTP, RATING_PENDING.
- `TAS/domain/service/InstallationStateMachine.java:229-240` — ASSIGNED edges: AUTO_ADVANCE→AWAITING_SLOT_PROPOSAL, HOLD_FOR_CUSTOMER_SCHEDULE→AWAITING_CUSTOMER_SCHEDULE, HOLD_FOR_CSP_ACCEPTANCE→AWAITING_CSP_ACCEPTANCE.
- `…InstallationStateMachine.java:251-256` — AWAITING_CSP_ACCEPTANCE: ACCEPT_WITH_SLOT→AWAITING_TECHNICIAN_ASSIGNMENT, ACCEPT_WITHOUT_SLOT→AWAITING_SLOT_PROPOSAL, DECLINE→DECLINED, REPORT_INSTALLATION_FAILED, CANCELLED_BY_UPSTREAM, CANCELLED_BY_CUSTOMER.
- `…:259-306` — AWAITING_SLOT_PROPOSAL/AWAITING_CUSTOMER_SCHEDULE/AWAITING_TECHNICIAN_ASSIGNMENT accept DECLINE; SLOT_SELECTED, AWAITING_CUSTOMER_SLOT_CONFIRMATION, SLOT_CONFIRMED_BY_CUSTOMER, SLOT_AUTO_CONFIRMED and TECHNICIAN_ASSIGNED do **not** have a DECLINE edge (only REPORT_INSTALLATION_FAILED / cancels).
- `…:284-286` — AWAITING_CUSTOMER_SLOT_CONFIRMATION: CUSTOMER_CONFIRM_SLOT→SLOT_CONFIRMED_BY_CUSTOMER, SLOT_AUTO_CONFIRM→SLOT_AUTO_CONFIRMED, CUSTOMER_RESCHEDULE→AWAITING_SLOT_PROPOSAL.
- `…:302,309-322` — ASSIGN_TECHNICIAN: AWAITING_TECHNICIAN_ASSIGNMENT→TECHNICIAN_ASSIGNED; self-loop (reassign) in TECHNICIAN_ASSIGNED and every on-site state through RATING_PENDING.
- `…:325-368` — on-site: CANCEL_ONSITE allowed from ARRIVED_AT_SITE through RATING_PENDING; TIMER_TASK_EXPIRED edges exist for post-arrival states. `…:375` CANCELLED_BY_UPSTREAM merged onto every non-terminal state.

### Acceptance rollout setting
- `TAS/infrastructure/config/InstallationParameters.java:35-46` — `cspAcceptanceRolloutMode` default OFF (comment: needs restart; enabling is explicit).
- `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:362-370` — `csp-acceptance-rollout-mode: ${ES_INSTALL_CSP_ACCEPTANCE_ROLLOUT_MODE:OFF}`; OFF/PILOT/ALL meanings in comment. NOT SETTLED: deployed value per env (Parameter Store, not in snapshot).
- `TAS/domain/model/CspAcceptanceRolloutMode.java:12-29` — OFF, PILOT (table `install_csp_acceptance_rollout`), ALL.
- `TAS/domain/service/CspAcceptanceRolloutPolicy.java:41-61` — OFF→false, ALL→true, PILOT→`rolloutRepository.isEnrolled(cspId)`; blank cspId or lookup error → false (legacy path).
- Migration `csp-os-yaml/services/csp-tas-service/src/main/resources/db/migration/V099__install_csp_acceptance_rollout.sql` creates the enrolment table.

### onAllocationAssigned (creation)
- `CWS:177-201` — idempotent on event id; guard one active candidate per (allocation, CSP).
- `CWS:207-213` — reads CL connection detail (customerId) and locality; CL failure → customerId null, locality = zoneId.
- `CWS:215-236` — booking read `GET /v2/Booking?accountId=` (only if customerId known): name, address, ssid, mobile, groupName; event values are fallbacks; groupName stays null on outage.
- `TAS/infrastructure/client/BookingServiceClient.java:82-97` — any RestClientException → `Optional.empty()` (logged warn).
- `TAS/infrastructure/client/dto/BookingDetailsResponse.java:14-36` — fields: accountId, name, mobile, address, ssid, lat, lng, sdAmount, groupName, status, slotDetails (raw JSON), customerWifiReady.
- `CWS:243-256` — `customerScheduled = groupName ∈ {J2, J3}` (`TAS/domain/model/CustomerScheduledGroups.java:38-52`); sdAmount = 0.0 for J2/J3, else booking sdAmount or `DEFAULT_SD_AMOUNT = 300.0` (`CWS:125`) on null/outage.
- `CWS:258-266,663-698` — slot presence = `slotDetails.slotStartTime` parsed to a date; unparseable/absent → null (slotless).
- `CWS:284-293` — cohort fork: enrolled → HOLD_FOR_CSP_ACCEPTANCE (AWAITING_CSP_ACCEPTANCE); else slot present → HOLD_FOR_CUSTOMER_SCHEDULE (then walked to AWAITING_TECHNICIAN_ASSIGNMENT at :633-641); slot absent → AUTO_ADVANCE (AWAITING_SLOT_PROPOSAL).
- `CWS:323-335` — supersedes any open candidate on a different allocation for the same connection via `cancelByUpstream(…, "REASSIGNED_<eventType>")`, except an accepted prior on a CL_RETRY_REROUTE.
- `CWS:345-399` — fee carry-forward: if any prior candidate on the connection has a paid security fee, copy paid-at/txn and set pre-paid bypass; J2/J3 also stamped `SecurityFeeStatus.PAID` + `prePaidBypassApplied=true` (per candidate, not per connection).
- `CWS:407-413` — stale-redate count carried forward connection-wide.
- `CWS:437-457` — enrolled + slot: stale-date guard runs at birth; date parked on `confirmed_slot_date` and `slot_date` (no `confirmed_slot_at`).
- `CWS:461-470` — `deadline_at = null`; `p41_deadline_at` copied from DAS event; `p74_deadline_at = now + p74InstallWindow` (72h) as provisional.
- `CWS:481-482` — attention reason "Customer scheduled" vs "Candidate created".
- `CWS:527-531` — legacy slotless only: arms SLOT_PROPOSAL_URGENT (1h).
- `CWS:556-560` — P74 clocks: enrolled + live slot → anchored on slot end; else provisional on creation time.
- `CWS:562-598` — publishes `ES_INSTALL_CANDIDATE_CREATED` only. Comment :564-582: `ES_INSTALL_ACCEPTED` is deliberately not published at creation for either cohort.
- `CWS:633-641` — legacy + slot: calls `customerProposeAndConfirmSlot` in the same transaction → SLOT_CONFIRMED_BY_CUSTOMER → AWAITING_TECHNICIAN_ASSIGNMENT, arms reminders, anchors P74, publishes customer-slot-confirmed.

### Install deadline (P74 Clock A, TAS-owned)
- `TAS/infrastructure/config/InstallationParameters.java:209-247` and `application.yml:435-441` — Clock A `config-grace-hours` 72h, enabled true; Clock B (confirm) default false.
- `CWS:139-142` — anchor = slot day end (Asia/Kolkata, DAY_END).
- `CWS:2805-2875` — `scheduleP74GraceClocks` cancels and re-arms Clock A at slot-end + 72h and restamps `p74_deadline_at`; provisional arming anchored on creation (`:2837-2839`).
- `CWS:2907-2961` — Clock A fire: skips terminal or config-submitted (completedStep ≥ CONNECTION_INFO); no security-fee guard (comment :2931-2935); else `failBySystemTimeout(TIMEOUT_P74, CSP_NO_SHOW, SYSTEM, origin TAS_GRACE_CLOCK)`.
- `CLOS/application/impl/SchedulingServiceImpl.java:72-115` — CL's own P74 handler is an inert no-op.

### What TAS emits, and which DAS treats as acceptance
- Accept (enrolled): `CWS:847-856` `ES_INSTALL_ACCEPTED` → DAS EXPLICIT_ACCEPT.
- Slot proposed: `CWS:1136-1150` `ES_INSTALL_SLOT_SELECTED` → DAS SLOT_PROPOSAL anchor; also bridged to booking as `BOOKING_SLOT_PROPOSAL` (`TAS/infrastructure/messaging/BookingInstallationEventBridge.java:69-116`).
- Technician assigned: `CWS:1627-1636` `ES_INSTALL_TECHNICIAN_ASSIGNED` → DAS TECHNICIAN_ASSIGNMENT anchor; bridged as `INSTALLATION_SLOT_ASSIGN` (bridge :120-219).
- Declined: `CWS:1994-2009` `ES_INSTALL_DECLINED` → DAS decline (not acceptance) + `InstallTaskCancelled(CSP_DECLINED)` → booking `BOOKING_INSTALL_TASK_CANCELLED`.
- Customer slot confirm (legacy pull at creation): publishes customer-slot-confirmed, not an acceptance anchor for DAS (DAS handlers: `DAS/application/impl/InboundEventProcessingServiceImpl.java:631-720` only cover the three events above).
- `TAS/domain/model/TaskCancellationTrigger.java:5-11` — four triggers reaching the booking service: CSP_DECLINED, TIMEOUT_P41, INSTALLATION_REPORTED_FAILED, TIMEOUT_P74.

## 4. CSP app booking flow (`wiom-csp-app`)

`UI` = `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui`. `HVM` = `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt`. `BK` = `UI/drilldowns/install/booking`. Labels: `wiom-csp-app/app/src/main/assets/*.json`.

### Flags and their sources — (d)
- `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/TaskDetail.kt:324-326` — `isCustomerScheduled` = groupName ∈ {J1, J2, J3} OR `slotConfirmationSource == CUSTOMER_PROPOSED` (client-derived; TAS's own customer-scheduled set is J2/J3 only, `TAS/domain/model/CustomerScheduledGroups.java:38`).
- `…TaskDetail.kt:336-337` — `isRolloutDeclineCohort` = `cspAcceptanceCohort == "ROLLOUT"`; field read from `install_details.csp_acceptance_cohort` (`wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:1422`).
- Server source: `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/InstallCandidateDetailQueryServiceImpl.java:191,311-315` — cohort resolved **live on each read** from `CspAcceptanceRolloutPolicy.isEnabledFor(cspId)` (OFF→LEGACY), not from the candidate's creation path; passed through by gateway `csp-gateway-service/src/main/java/in/wiom/gateway/home/dto/response/InstallDetails.java:48-53`.
- Same file `:189-190` — served `acceptance_received` = raw flag OR state ≠ AWAITING_CSP_ACCEPTANCE (so legacy candidates read as accepted). `:166-170` — `p41_deadline_at` served only in AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, or AWAITING_TECHNICIAN_ASSIGNMENT with raw flag false.
- `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/BookingDecisionFlag.kt:34-43,58-68` — `bookingDecisionEnabled` = Firebase Remote Config key `booking_decision` JSON `{global_enable, csp_list}`; true if global_enable or the CSP id is in csp_list; missing/unparseable → false (default false). Cached in SharedPreferences; refresh failure keeps the cache (:45-54).
- `UI/TaskDrilldownScreen.kt:232-233` — drilldown param `bookingDecisionEnabled` default false; wired from `HVM:191` via `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:498`.

### Drilldown — (a)
- `UI/TaskDrilldownScreen.kt:507-518` — booking-flow entry: INSTALL and (state AWAITING_CSP_ACCEPTANCE, with no RC gate; or `bookingDecisionEnabled && isCustomerScheduled && executor == null`; or same with an ack name pending). Latched; unlatched when executor set, ack dismissed and acceptanceReceived.
- `UI/TaskDrilldownScreen.kt:521-523` — the header (and so the kebab ⋮ menu) is rendered only when **not** in the booking flow.
- `UI/TaskDrilldownScreen.kt:610-659` — CONFIRMED: Help / Change day / Can't install items render only when `taskFamily == INSTALL && isCustomerScheduled && isRolloutDeclineCohort`. Help → `onSupportClick`; Change day → `BookingViewModel.requestDateChange()`; Can't install → `BookingCancelConfirmSheet`.
- `UI/TaskDrilldownScreen.kt:660-676` — non-ROLLOUT customer-scheduled tasks get only a "Can't install" item that opens the exit sheet directly.
- Labels `booking_labels_hi_en.json:282-293` — "कनेक्शन नहीं लगा सकता" / "दिन बदलें" / "मदद".
- `UI/TaskDrilldownScreen.kt:437-448` — separate "exit" kebab item only in DELEGATED_NOT_STARTED / DELEGATED_OVERDUE with fee not PAID.
- `UI/TaskDrilldownScreen.kt:1299-1317` — `BookingCancelConfirmSheet` (nudge copy): change-date → `requestDateChange`; confirm → `onRequestExitSheet()`.
- `UI/TaskDrilldownScreen.kt:1318-1348` — exit sheet: ROLLOUT → `RolloutDeclineReasonSheet`, else `ExitReasonSheet`; both call `onExitConfirmed`.
- `UI/TaskDrilldownScreen.kt:891-902` — legacy drilldown CTA: AWAITING_SLOT_PROPOSAL → slot sheet; AWAITING_TECHNICIAN_ASSIGNMENT → executor sheet, blocked with "accept first" toast only when `isCustomerScheduled && !acceptanceReceived && bookingDecisionEnabled`.

### Unused / confirmation screens — (b), (c)
- `BK/NetBoxDeclineAssistSheet.kt:39` — composable defined; CONFIRMED no Kotlin caller (only mentioned in `docs/features/booking-decision/*.md`).
- `UI/drilldowns/install/RolloutCoverageAssistSheet.kt:55-179` — shown for the coverage reason in ROLLOUT (`UI/TaskDrilldownScreen.kt:1354-1361`): title "You already have N connection(s) near this place", subtitle "only {distance} away", list of nearby points (address + distance), yellow notice, primary "Can't install here" → `onCoverageAssistConfirm`, tertiary "OK, I will do the connection" → `onCoverageAssistReconsider`. Notice text (`install_labels_v1.4_hi_en.json:562-565`): "If you still cancel, you will not get connections near this place". DAS suppression is keyed per connection only (`DAS/infrastructure/persistence/AllocationCspExitRepository.java:22-24`); no area-level exclusion found in DAS routing.
- `HVM:2477-2510` — coverage confirm submits the exit with `exitMetadata` (points shown, all marked rejected) and routes to DeclineConfirmed with preAccept=true. `HVM:2512-2541` — reconsider/dismiss only close the sheet and track; the KDoc at :2516-2518 says ROLLOUT pre-accept "also accepts the booking", but no accept call is made.
- `UI/drilldowns/install/DeclineConfirmedScreen.kt:62` — full screen; route `AppRoutes.DECLINE_CONFIRMED` in `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:570-589`; title "The connection has been removed" (pre-accept) / "This connection has been taken back" (post-accept); note pre-accept "Now connections near this place will not be sent to you", post-accept "We will talk to the customer. If the reason is right, your service status will not be affected" (`install_labels_v1.4_hi_en.json:574-596`). Reached from `HVM:2276-2288` (any ROLLOUT exit) and `HVM:2497-2500`.

### Exit submission and sheet promises — (f)
- `HVM:2169-2210` — `onExitConfirmed`: coverage reason → assist sheet; ROLLOUT: DEVICE_UNAVAILABLE → NetBox count check, CUSTOMER_CANCELLED → customer-cancelled sheet, CUSTOMER_UNREACHABLE → unreachable sheet; else submit.
- `HVM:2251-2270` — every exit submit calls `repository.reportInstallationFailed` → `POST install/candidates/{id}/actions/report-installation-failed` (`HomeApiService.kt:222`). The app has no call to `/actions/decline`; TAS redirects pre-acceptance reports to decline (`CWS:1766-1774`).
- `HVM:2093-2098` — customer-cancelled sheet "Cancel" → same `submitExit`. Sheet copy (`install_labels_v1.4_hi_en.json:438-449`): "We'll talk to the customer" / "If the reason is right, your service status will not be affected". No customer-contact call or Quality-exemption flag is sent; the only payload is reason code + free text.
- `HVM:2108-2126` — unreachable "OK, I will wait": closes sheets and fires analytics event `CUSTOMER_OUTREACH_REQUESTED` only; no backend call. Copy (`…json:458-468`): "We will talk to the customer and connect you to them", "The connection will stay with you until then", "Your quality won't be affected".
- `HVM:2128-2147` — unreachable "Not installing" → quality warning ("Your quality will drop…", `…json:490-500`) → confirm → `submitExit`. `AppNavGraph.kt:548-557` — "Let Wiom talk to the customer" = wait path (analytics only, pop back).
- `HVM:2077-2083` — NetBox-held sheet: submit exit then navigate to NetBox order.
- `BK/BookingViewModel.kt:398-442` — post-accept exit: ROLLOUT → reschedule nudge ("If the day is the only problem, change the day. Your quality won't be affected." `…json:404-420`); LEGACY → free-date-change reminder or quality warning.

### Accept (full-page push, drilldown overlay)
- `UI/BookingFpnOverlay.kt:58-80,346-366` — overlay for AWAITING_CSP_ACCEPTANCE: map, landmark/address, nearby row, dominance banner, accept "I can install this connection" / decline "Can't install". No date or countdown rendered in this file. `:398-405` — dominance banner amount = payoutPaise or fallback 75000 paise (₹750).
- `wiom-csp-app/app/src/main/java/com/wiom/csp/MainActivity.kt:799-800,857-869` — push host: both accept and decline only navigate to the drilldown (`onFpnScheduleClick`); no accept/decline API call. `:897-915` — × opens dismiss sheet; "can't install" navigates to drilldown.
- `BK/BookingFlowContent.kt:89-127` — drilldown overlay: accept → `BookingViewModel.acceptBooking()`; decline → `onRequestExitSheet()`.
- `BK/BookingViewModel.kt:150-192` — `POST install/candidates/{id}/actions/accept` (`HomeApiService.kt:246`); on success optimistically sets `acceptanceReceived=true, currentState=AWAITING_TECHNICIAN_ASSIGNMENT` (also for a slotless booking, which TAS moves to AWAITING_SLOT_PROPOSAL), then refetches; terminal error → closed card.
- `BK/BookingFlowContent.kt:128-154` — after accept with no executor → `BookingDateScreen` (assign team, change date, exit); after assignment → acknowledgement screen.

### Home action-sheet shortcut
- `UI/HomeScreen.kt:1219-1262` — `ActionSheetRouter`: AWAITING_SLOT_PROPOSAL/NEEDS_RESCHEDULING → SlotProposalSheet; SLOT_CONFIRMED/AWAITING_TECHNICIAN_ASSIGNMENT → ExecutorAssignmentSheet, except customer-scheduled with `acceptanceReceived == false` → dismissed. AWAITING_CSP_ACCEPTANCE falls to the dismiss fallback. Comment `UI/TaskDrilldownScreen.kt:276-278`: feed card lacks group_name, so `isCustomerScheduled` can be false on the card.

### Executor assignment — (e)
- `UI/drilldowns/install/ExecutorAssignmentSheet.kt:54-102` — `preferSelf` default true → self row pre-selected (else first non-self). Drilldown install call (`UI/TaskDrilldownScreen.kt:1271-1297`) and Home router (`UI/HomeScreen.kt:1248-1259`) both use the default; only NBREC passes false (`UI/TaskDrilldownScreen.kt:1418`).
- `UI/TaskDrilldownScreen.kt:1287-1288` — in booking flow the CTA key is `booking.assign_team_cta` = "टीम को भेजें" / "Send to team" (`booking_labels_hi_en.json:58-60`); it calls the same `onExecutorAssigned` as the legacy CTA and then shows the ack screen.
- `HVM:1864-1945` — `onExecutorAssigned`: blocked only for customer-scheduled + not accepted + RC on; optimistic card: self → state "SCHEDULED", text `morph.executor_self` = "आज लगाना है" / "Scheduled today" regardless of slot date; other → "DELEGATED_NOT_STARTED", "{name} को दिया"; timeline "मैंने यह काम लिया"/"<name> को भेजा गया"; then `POST …/assign-technician`; failure reverts.
- Labels `home_labels_hi_en.json:1062-1068`.

### Date change — (g)
- `BK/BookingViewModel.kt:276-328` — reasons hard-coded in app: NO_INSTALLER_AVAILABLE, DEVICE_UNAVAILABLE, CUSTOMER_ASKED_OTHER_DAY, CUSTOMER_UNREACHABLE (OTHER not offered). TAS set adds OTHER: `csp-tas-service/src/main/resources/db/migration/V098__install_reason_capture_point.sql:79-90`.
- `BK/DatePickerSheet.kt:56-73` — options = current slot date +1, +2, +3 (`maxDaysAhead=3`), based on the slot date, not today; falls back to today if unparseable.
- `BK/BookingViewModel.kt:344-386` — `POST …/actions/reschedule`; error mapping for exhausted / out of range / terminal.
- TAS guard `CWS:876-1041` — needs confirmed_slot_date and confirmed_slot_at; rejects post-arrival states (`:1044-1051`); any non-terminal pre-arrival state accepted; same-date = no-op; count ≥ `cspRescheduleMax` (default 1) → 422; window [tomorrow IST .. currentSlot + `cspRescheduleWindowDays` (default 3)] → else 422; re-arms P74 off new date; emits `EsInstallSlotAutoRedated(source CSP_RESCHEDULE)`; reason not sent to booking.
- `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:376,379` — env defaults 1 and 3.

### Slot proposal — (h)
- `UI/drilldowns/install/SlotProposalSheet.kt:130-142` — only today or tomorrow selectable; initial selection today.
- `HVM:1781-1829` — sends `slot_start/slot_end = "12:00"/"12:00"`; optimistic state "AWAITING_CUSTOMER_SELECTION".
- TAS `CWS:1059-1154` — guards: not terminal; rejects AWAITING_CUSTOMER_SCHEDULE (GUARD-ES-INSTALL-24); state machine allows PROPOSE_SLOT only from AWAITING_SLOT_PROPOSAL (`InstallationStateMachine.java:259`); no date-range check on `slotDate` (`ProposeSlotRequest` has only `@NotNull`); window normalised to full day; arms CUSTOMER_CONFIRM_TIMEOUT (12h) and CUSTOMER_NUDGE (12h); emits ES_INSTALL_SLOT_SELECTED.
- Ownership: every command loads via `CWS:3040-3074` (`enforceActorOwnsCandidate`: JWT CSP must equal candidate CSP, 403 otherwise).

## 5. CSP gateway home feed and drilldown

`GW` = `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway`.

- `GW/feed/service/HomeFeedService.java:73-117` — `buildFeed` / `buildFeedV2` / `buildArchiveV2` (`GET /home/v2/archive`) all built from the TAS queue for the CSP.
- `GW/feed/service/HomeFeedService.java:239-241` and `csp-gateway-service/src/main/resources/application.yml:359-361` — inline window `gateway.feed.inline-window: 7d`, `terminal-retention: 30d`.
- `GW/feed/service/HomeFeedService.java:263,276-285` — archive predicate: `latest_attention_at` older than now − inline window, terminal or not; NETBOX_PICKUP and RECHARGE never archived; no timestamp → never archived. `:367-380` — v2 feed takes the complement.
- `GW/feed/service/HomeFeedService.java:487,681-686` — `timer_state`: upstream threshold_state passthrough; if upstream is NORMAL and the card's `deadline_at` is in the past, the gateway returns "overdue" at read time (no persisted change). For an install candidate `deadline_at` is null before acceptance/confirmation (`CWS:461`) and end-of-slot-day after (`CWS:812`).
- `GW/home/dto/response/InstallDetails.java:43-58` — `acceptance_received`, `csp_acceptance_cohort`, `reschedule_count`, `reschedule_max` passthrough from TAS (`InstallCandidateDetailQueryServiceImpl.java:189-193`).
- `GW/home/dto/response/InstallDetails.java:95-100` — `customer_wifi_ready` passthrough (null = gate open); TAS reads it from booking `customerWifiReady` (`TAS/infrastructure/client/dto/BookingDetailsResponse.java:35`).
- `GW/home/dto/response/InstallDetails.java:129-132` — `sd_amount`, `group_name` captured by TAS at creation (sdAmount 0 for J2/J3, 300 fallback — section 3).
- `GW/home/dto/response/InstallDetails.java:150-159` — `free_internet_for_days` computed in gateway: group "I" or "I1" → 14, every other group or null → 2.
- `GW/home/service/HomeFacadeService.java:379,436-443` — drilldown `commission_display`: NETBOX_PICKUP ""; INSTALL with verification PENDING/VERIFIED → verification payoutAmount or literal "750"; otherwise null.
- `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/BookingFpnOverlay.kt:404` — app-side ₹750 fallback for the dominance banner.
- `GW/home/service/HomeFacadeService.java:211-225` — `GET /home/executors?skill=INSTALL|RESTORE`: returns every csp_user of the CSP with status ACTIVE; `skill` is validated but not used to filter.
- `GW/install/service/InstallFacadeService.java:294-319` — assign-technician pre-forward check in gateway: technician exists, ACTIVE, and `user.cspId == actor CSP` (403 CSP_MISMATCH); TAS itself does not check membership (section 6).
- `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/CandidateTimelineQueryServiceImpl.java:84-120` — timeline = rows of the candidate's attention event log (paged, default 50, max 200); 403 if actor CSP ≠ candidate CSP; technician name substituted via gateway user lookup with fallback "Technician" (:51). Attention rows are written by `attentionService.incrementAttention` calls in `CWS` (e.g. "CSP accepted booking" :839, "CSP changed install date" :1011, "Technician assigned: <id>" :1624, "Slot proposed" :1133).

## 6. Technician assignment and arrival (TAS → booking service)

### TAS
- `TAS/api/CandidateCommandController.java:121-146` — `POST /api/candidates/{id}/actions/assign-technician`; `is_self_assigned` recomputed server-side as `technicianId == caller cspUserId` (client flag ignored, drift logged).
- `CWS:1583-1640` — `assignTechnician`: not terminal; GUARD-ES-INSTALL-22 rejects assigning the already-assigned technician (`TAS/domain/service/InstallationGuards.java:284-291`); transition ASSIGN_TECHNICIAN; stores `executor_id`, `is_self_assigned`; reason TECHNICIAN_ASSIGNED_AWAITING_ARRIVAL (first) or TECHNICIAN_CHANGED (self-loop); cancels TECHNICIAN_ASSIGNMENT_URGENT; emits `ES_INSTALL_TECHNICIAN_ASSIGNED`. No check in TAS that the technician belongs to the CSP; that check lives only in the gateway (`GW/install/service/InstallFacadeService.java:294-319`).
- `TAS/domain/service/InstallationStateMachine.java:302,309,317-322` — first assign only from AWAITING_TECHNICIAN_ASSIGNMENT; reassign allowed in TECHNICIAN_ASSIGNED and every on-site state up to RATING_PENDING.
- `CWS:1648-1730` — `markArrived`: technician actor must equal assigned executor (`InstallationGuards.java:306-314`); arrival requires a technician; MARK_ARRIVED from TECHNICIAN_ASSIGNED only; arms ARRIVED_AT_SITE_URGENT (2h) unless fee already paid; emits `ES_INSTALL_ARRIVED_AT_SITE`.
- Bridge to booking service, `TAS/infrastructure/messaging/BookingInstallationEventBridge.java`:
  - `:120-135,146-219` — `INSTALLATION_SLOT_ASSIGN` on every technician assign/change: skipped if `confirmed_slot_date` null; carries bookingId, assigneeName/mobile (looked up from gateway csp_user; empty on lookup miss), slot start/end (full day).
  - `:281-297` — also re-published after a CSP reschedule when a technician is already set.
  - `:384-410` — `BOOKING_ROHIT_ARRIVED` with bookingId + numeric executor userId (skipped if executor id non-numeric).
  - `:414-…` — `BOOKING_AADHAR_VERIFIED`, `BOOKING_WIRING_DONE`, `BOOKING_CREATE_ACCOUNT` from step submissions.
  - All listeners AFTER_COMMIT, failures logged and swallowed, no retry.

### Booking service
- `BKG/service/impl/QueueConsumerService.java:98-196` — dispatcher on the booking-installation queue by envelope key (INSTALLATION_SLOT_ASSIGN, BOOKING_ROHIT_ARRIVED, BOOKING_AADHAR_VERIFIED, BOOKING_SLOT_PROPOSAL, BOOKING_SLOT_AUTO_REDATED, BOOKING_INSTALL_TASK_CANCELLED, BOOKING_INSTALL_CLOSURE_EXHAUSTED …).
- `BKG/service/impl/QueueConsumerService.java:1078-1132` — slot assign: `SlotService.assignSlotAndSendNotification`, ROHIT_ASSIGNED refund-state update, cancel ROHIT_ASSIGNED_DATE_BREACHED, `markPositiveCspAction`, `onTechnicianChanged` (chat), update promised date, schedule ROHIT_ARRIVED_DATE_BREACHED at end of working hours on slot date. Whole block in one try; exceptions logged at **debug** (:1128-1130).
- `BKG/service/impl/SlotService.java:75-98` — guard: if booking has an integration point and `!isValidStatusForSlotAssign()` → "Update Failed". `BKG/domain/entity/dynamodb/MBooking.java:751-754` — valid only while `status < INSTALLATION_ROHIT_ASSIGNED (30)`. After the first assign sets status 30 (`SlotService.java:159-160`) a later INSTALLATION_SLOT_ASSIGN (technician change, CSP reschedule re-publish) returns "Update Failed" → `assignSlotAndSendNotification` throws (`:236-242`) → caught at `QueueConsumerService.java:1128`, so `onTechnicianChanged` (T8 "technician changed" chat) is not reached on that path.
- `BKG/service/impl/SlotService.java:105-123` — null slot times for slot-first groups → window derived from stored confirmed date.
- `BKG/service/impl/SlotService.java:266-293` — `triggerTechnicianAssigned`: calls `ticketService.connectToEngineerWithPin` (IVR masked-calling ticket with technician name/number); chat message is no longer sent here (comment :285).
- `BKG/service/impl/BookingLifecycleService.java:429-475` — `onTechnicianChanged`: no comms if lifecycle terminal; if `technicianNamedToCustomer` already true → TECHNICIAN_CHANGED workflow ("T8", new name only); else TECHNICIAN_ASSIGNED workflow ("T17") and sets the flag; vars technicianName, technicianNumber, confirmedInstallationDate; lifecycle state unchanged.
- `BKG/service/impl/QueueConsumerService.java:960-981` — ROHIT_ARRIVED / AADHAR_VERIFIED / INSTALLATION_STARTED: `bookingService.updateIntegrationPoint`, then `refundService.updateBookingStateAndScheduleRefundEvent(ROHIT_ARRIVED)` for all three keys; on ROHIT_ARRIVED cancels IVR/auto-confirm schedules.
- `BKG/service/impl/BookingService.java:2136-2207` — `updateIntegrationPoint`: no status guard; sets status INSTALLATION_ROHIT_ARRIVED (40) on ROHIT_ARRIVED **or** AADHAR_VERIFIED; zero-deposit payment mark on arrival; arrival → `triggerTechnicianArrived` (J slot-proposer groups get TECHNICIAN_ARRIVED_J2 chat, :2209-2226); AADHAR → ADHAR_VERIFIED_NOTIFICATION push.
- `BKG/service/impl/QueueConsumerService.java:123-127` — AADHAR also → `aadharVerificationService.handleAadharVerified` (KYC save to user registry).

## 7. Customer slot confirmation reaching TAS; breach timers; legacy proposal path

### TAS ingress
- `TAS/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:62-77` — consumes key `BOOKING_SLOT_CONFIRMED`; connection states considered REQUESTED/PENDING_INSTALL; customer-propose ingress states = ASSIGNED, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE.
- `…Listener.java:110-176` — invalid payload → DLQ; duplicate message id → ack; processing exception → nack + requeue.
- `…Listener.java:178-249` — legacy path: finds a candidate in AWAITING_CUSTOMER_SLOT_CONFIRMATION across the customer's connections (first one if several), requires a proposed time range, builds `CustomerSlotConfirmed` with payload date.
- `…Listener.java:268-309` — fallback: no install-state connection or no active candidate → **park** for retry; candidate in ASSIGNED/AWAITING_SLOT_PROPOSAL/AWAITING_CUSTOMER_SCHEDULE → `CustomerProposedSlotConfirmed`; any other state (including AWAITING_CSP_ACCEPTANCE, AWAITING_TECHNICIAN_ASSIGNMENT, TECHNICIAN_ASSIGNED) → logged "idempotent no-op" and acked. So a customer date re-pick after confirmation does not change the TAS candidate.
- `TAS/application/impl/ParkedBookingSlotConfirmationRetryJob.java:28-61,115` — retry job uses the same ingress set (AWAITING_CSP_ACCEPTANCE not included); cap `parkedSlotConfirmationMaxAttempts=288` (`InstallationParameters.java:76`).
- `TAS/application/impl/InboundEventProcessingServiceImpl.java:649-726` — `CustomerSlotConfirmed`: clears actor CSP; takes first active candidate; must be AWAITING_CUSTOMER_SLOT_CONFIRMATION else marked processed + skipped; window-echo check only for non-full-day proposals; → `customerConfirmSlot`.
- `…InboundEventProcessingServiceImpl.java:739-820` — `CustomerProposedSlotConfirmed`: AWAITING_CSP_ACCEPTANCE → parks date on `confirmed_slot_date`/`slot_date` without advancing (only if none parked); ASSIGNED/AWAITING_SLOT_PROPOSAL/AWAITING_CUSTOMER_SCHEDULE → `customerProposeAndConfirmSlot`; others → no-op. The listener never routes AWAITING_CSP_ACCEPTANCE here (see :75-77 above).
- `TAS/api/InternalTaskController.java:118-133` — reminder dispatch handles TASK_EXPIRED, the four URGENT threshold types, P74_CONFIG_GRACE, P74_CONFIRM_GRACE; CUSTOMER_CONFIRM_TIMEOUT, CUSTOMER_NUDGE and ARRIVAL_URGENT fall to the default no-op although they are scheduled (`CWS:822-823,1130-1131`). `autoConfirmSlot` and `customerReschedule` in `CWS:1448,1521` have no caller in the snapshot.

### TAS auto re-date of dead dates
- `CWS:3124-3285` — `resolveStaleDate`: dead = before today IST or today after `staleSameDayCutoff` (`CWS:3293-3296`, default 16:00 IST, `InstallationParameters.java:93-94`, yml `application.yml:360`). If count < `staleMaxAutoRedates` (default 2, `InstallationParameters.java:82`): new date = max(tomorrow, previous confirmed date on the connection), count +1 only if the date moved; BOOKING_SLOT_AUTO_REDATED published only on the creation-inheritance path with a prior date. At cap: count set to routed marker (cap+1) and the case is routed to CS call list (`STALE_DATE_EXHAUSTED`); date frozen or held at the previous promise.
- `TAS/infrastructure/messaging/BookingInstallationEventBridge.java:255-302` — `BOOKING_SLOT_AUTO_REDATED` to booking (kill-switch `staleSlotRedateBookingBridgeEnabled` default true).

### Booking service — customer confirm
- `BKG/service/impl/SlotService.java:883-929` — `slotAccepted` → `SlotConfirmationHandler.confirmSlot`, then cancels IVR schedules, refund-state SLOT_CONFIRMED_BY_CUSTOMER, cancels SLOT_PROPOSED_DATE_BREACHED, schedules ROHIT_ASSIGNED_DATE_BREACHED at end of working hours on the slot date.
- `BKG/service/impl/SlotConfirmationHandler.java:60-274` — **no current-status guard**: for slot-first groups with no slot yet, acts as propose+confirm; sets slot to 10:00–19:00 on the chosen date (:91-95); deferred groups (shouldDeferCspPublishUntilRecharge / SD pending, excluding J3/J4*/J5*) → status 28 and no CSP publish (:119-198); all others → status 26/27 (AUTO_CONFIRMED vs other source) **overwriting any later status** (e.g. 30/40), publish `BOOKING_SLOT_CONFIRMED` to CSP every time, and for slot-first groups call `triggerJGroupAllocationIfReady` (:199-253). Slot-confirmed chat deduped by `slotConfirmedCommsSent`.
- `BKG/service/impl/SlotConfirmationHandler.java:372-397` — `BOOKING_SLOT_CONFIRMED` payload: PartnerId (lcoAccountId), Mobile, TaskId, ConfirmedSlotDate, booking_id (accountId).
- `BKG/service/impl/SlotService.java:669-730` — slot pages: with an existing slot → `SlotUtil` window from max(slot date, today) to today + planning (0) + buffer (1); fresh slot-first booking → start today if before 12:00 IST else tomorrow, to today + 2 + 1. `BKG/util/SlotUtil.java:31-73` — if the min date is after the max, returns only the assigned date.
- `booking-service-java/src/main/resources/booking-configuration.yml:50-54` — `slot-partner-planning-days` 0, `slot-first-picker-planning-days` 2, `slot-buffer-days` 1. Code fallbacks if config null: 2, 2, 1 (`SlotService.java:732-743`).

### Booking service — legacy CSP proposal path
- `BKG/service/impl/SlotService.java:798-854` — `bookingSlotProposal` (from TAS `BOOKING_SLOT_PROPOSAL`): ignored if the booking is customer-proposed (slot-first with proposedBy CUSTOMER or status 27/28, :862-874); requires booking fee verified unless group G/H; sets status SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED.
- `…SlotService.java:940-1014` — sends PARTNER_SLOT_SELECTED chat with proposed date, schedules IVR call (`IvrCallSchedulerService.scheduleIvrCall`), schedules SLOT_PROPOSED_DATE_BREACHED at end of working hours on the slot date.
- `BKG/service/impl/IvrQueueMessageHandler.java:84-200` — IVR YES → `slotAccepted(source IVR)` only if `isProcessingIvrEligible` (status < 30, `MBooking.java:746-748`); RESCHEDULE → schedules a booking call-back and cancels IVR schedules; NO → `updateIvrSchedule`.
- `BKG/service/impl/IvrCallSchedulerService.java:258-317` — after `maxAttempts` (default 4, `config/handshake/HandshakeConfiguration.java:61`) with no response → `handAutoConfirmed` marks schedule AutoConfirmed and calls `SlotAutoConfirmService.autoConfirmSlot`.
- `BKG/service/impl/SlotAutoConfirmService.java:30-34` — auto-confirm is a no-op ("disabled globally").

### Booking service — breach timers (`BKG/service/impl/PartnerDelayedService.java`)
- Mapping `BKG/service/impl/EventExecutionService.java:81-100`: ZERO_PARTNER_INTEREST_48H → `:47-91`; SLOT_PROPOSED_DATE_BREACHED → `:102-148`; CX_CONFIRMED_SLOT_DATE_BREACHED and ROHIT_ASSIGNED_DATE_BREACHED → `:151-205`; ROHIT_ARRIVED_DATE_BREACHED → `:212-258`.
- `:47-91` — zero partner interest: skipped for slot-first groups, refunds, not serviceable, status already > 16, status < G2_TRIGGERED; else status ZERO_PARTNER_INTEREST (16) + DELAY_ZERO_PARTNER_INTEREST chat.
- `:102-148` — slot proposed not confirmed: skip if refunded, slot allocated, or status ≥ slot-confirmed; calls `onPromisedDateBreached`; status SLOT_PROPOSED_DATE_BREACHED; moves stored slot start +1 day; DELAY_SLOT_BREACHED_PARTNER_CONFIRMED_CUSTOMER_NOT chat with next-day date.
- `:151-205` — confirmed, no technician: skip if refunded, status ≥ ROHIT_ASSIGNED, or status 28 for J/I groups; `onPromisedDateBreached`; status CX_CONFIRMED_BUT_SLOT_BREACHED (22); DELAY_SLOT_BREACHED_CUSTOMER_CONFIRMED_ROHIT_NOT_ASSIGNED chat (hide cancel popup).
- `:212-258` — technician assigned, not arrived: skip if status ≥ ROHIT_ARRIVED; `onPromisedDateBreached`; status ROHIT_ASSIGNED_BUT_SLOT_BREACHED; DELAY_SLOT_BREACHED_ROHIT_ASSIGNED_NOT_ARRIVED chat with technician name/number/date.
- `:266-309` — no-active-interest 48h after confirmation: only when status is NO_ACTIVE_INTEREST already; DELAY_PARTNER_DECLINED_TO_NO_ACTIVE_INTEREST chat.
- `:315-318` — 3-day no-recharge auto-cancel retired (no-op).
- None of the breach handlers sends anything to TAS/CLOS.

## 8. Failure and closure

### TAS — CSP exits
- `TAS/api/ReasonSheetController.java:38-48` — `GET /api/candidates/{id}/decline-reasons` serves the reason sheet; capture point chosen by `CWS:1880-1883` (DECLINE when pre-acceptance, else INSTALL_FAILURE_REPORT).
- `TAS/api/CandidateCommandController.java:161-212` — `report-installation-failed` and `decline` both resolve the reason first (invalid/missing reason → rejected, nothing recorded); exit metadata > 16 KB dropped to null (:256-267).
- `CWS:1898-1904` — pre-acceptance = state ∈ {AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL, AWAITING_CUSTOMER_SCHEDULE, AWAITING_TECHNICIAN_ASSIGNMENT} AND raw `acceptance_received == false`.
- `CWS:1745-1872` — report-failed: pre-acceptance → `decline()`; else not terminal, not decline-blocked (POST_FEE / OTP / RATING, `CandidateState.java:99-103`), transition REPORT_INSTALLATION_FAILED → INSTALLATION_REPORTED_FAILED; stores failure fields; cancels all reminders; emits `ES_INSTALL_REPORTED_FAILED` (exitActor CSP) → CL T3/T12; `InstallTaskCancelled(INSTALLATION_REPORTED_FAILED)` → booking; `TAS_INSTALL_TERMINAL` state FAILED → Quality.
- `CWS:1918-2048` — decline: 409 if raw `acceptance_received` true; DECLINE edge only from AWAITING_CSP_ACCEPTANCE / AWAITING_SLOT_PROPOSAL / AWAITING_CUSTOMER_SCHEDULE / AWAITING_TECHNICIAN_ASSIGNMENT (`InstallationStateMachine.java:253,263,273,303`); emits `ES_INSTALL_DECLINED` (→ DAS reroute, permanent suppression), `InstallTaskCancelled(CSP_DECLINED)`, `TAS_INSTALL_TERMINAL` DECLINED.
- Legacy-cohort note: raw `acceptance_received` is latched by CL's T1 echo (`TAS/application/impl/InboundEventProcessingServiceImpl.java:297-310`), which for legacy candidates follows the CSP's slot proposal or technician assignment; the served value differs (section 4 (d)).
- `CWS:2056-2121` — `cancelOnsite`: from ARRIVED_AT_SITE..RATING_PENDING; emits `ES_INSTALL_CANCELLED_ONSITE` and `TAS_INSTALL_TERMINAL` CANCELLED_ONSITE; does **not** emit `InstallTaskCancelled` or `ES_INSTALL_REPORTED_FAILED`. App: `wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:264-269` declares `POST …/cancel-onsite`; no Kotlin caller found in `wiom-csp-app` or `Technician-App` (NOT SETTLED whether another client calls it).

### TAS — install deadline and upstream closes
- `CWS:2907-2961` — Clock A miss → `failBySystemTimeout(origin TAS_GRACE_CLOCK)`.
- `CWS:2351-2571` — `failBySystemTimeout`: for CL_CASCADE origin skips candidates with acceptance not received; → CANCELLED_BY_UPSTREAM with failure fields; TAS_GRACE_CLOCK origin also emits `ES_INSTALL_REPORTED_FAILED` (failureReason TIMEOUT_P74, subreason CSP_NO_SHOW, exitActor SYSTEM) → CL T3; always emits `InstallTaskCancelled(TIMEOUT_P74)`, `ES_INSTALL_TIMEOUT_FAILED`, `TAS_INSTALL_TERMINAL` (CANCELLED_BY_UPSTREAM).
- `CWS:2206-2321` — `cancelByUpstream`: any non-terminal state; `InstallTaskCancelled(TIMEOUT_P41)` only when reason is TIMEOUT_P41.
- `TAS/application/impl/InboundEventProcessingServiceImpl.java:149-180` — `CL_SYSTEM_ACCEPTANCE_TIMEOUT` (from DAS) cancels every active candidate with TIMEOUT_P41 (echo goes back to DAS).
- `…:235-262` — `ALLOC_STATE_ROUTING_FAILURE` cancels active candidates ("ROUTING_FAILURE"); `…:186-213` REALLOCATION_PENDING likewise.
- `…:312-405` — `CL_STATE_CHANGED`: user-cancellation triggers + PENDING_DEACTIVATION → `cancelByCustomer`; upstream retry triggers → `cancelByUpstream`; T3 with SYSTEM subreason → `failBySystemTimeout` for accepted candidates (described in code as now mostly the echo of TAS's own Clock A).
- `…:414-501` — `CL_DEACTIVATION_INITIATED` and `CL_CONNECTION_DEACTIVATED`: `deactivationSource == USER_INITIATED` → `cancelByCustomer`; anything else → `cancelByUpstream` (reason passed through, default "DEACTIVATION").
- `CWS:2579-2660` — `cancelByCustomer`: CANCELLED_BY_CUSTOMER, emits `ES_INSTALL_CANCELLED_BY_CUSTOMER` + terminal; no `InstallTaskCancelled`.

### CLOS
- `CLOS/application/impl/InboundEventProcessingServiceImpl.java:441-524` — install failed (only from PENDING_INSTALL): if `retryCount ≥ P78` (default 3) → PENDING_DEACTIVATION, retryExhausted, `CL_DEACTIVATION_INITIATED` (RETRY_EXHAUSTION), closure ATTEMPTS_EXHAUSTED_AFTER_CSP_FAILURES; else → REQUESTED, retryCount+1, cspId cleared, `CL_STATE_CHANGED` T3/RETRY carrying failed CSP, exit actor, metadata (→ DAS reroute).
- `…:1384-1422` — `ES_INSTALL_REPORTED_FAILED` translated to INSTALLATION_FAILED; unknown reasons mapped to CSP_REPORTED_FAILURE.
- `…:1232-1273` and `CLOS/application/impl/SchedulingServiceImpl.java:131-146` — separate retry-exhaustion path (timer `/internal/task/process-retry-exhaustion`), same outcome.
- `…:938-985` — P75 request expiry (REQUESTED only) → DEACTIVATED, `CL_CONNECTION_DEACTIVATED` (REQUEST_EXPIRED, PRE_INSTALL), closure CONNECTION_DEACTIVATED_P75.
- `CLOS/infrastructure/messaging/rabbit/BookingClosureSignalEmitter.java:63-99` and `…/publisher/BookingDeactivationPublisher.java:59-105` — P75 closure goes on the deactivation routing key with event key default `BOOKING_CONNECTION_DEACTIVATED` (always sent); exhaustion closures (ATTEMPTS_EXHAUSTED / NO_CSP_FINDABLE) go on the closure routing key with event key `BOOKING_INSTALL_CLOSURE_EXHAUSTED` (`csp-connection-lifecycle-service/src/main/resources/application.yml:275-291`), behind kill-switch `exhaustion-closure-signal-enabled` (default true, :181). No dedupe — a booking can receive both.
- `…InboundEventProcessingServiceImpl.java:817-885` — `SYSTEM_DEACTIVATION` with no connectionId but `exitCspId` (Exit OS) fans out to every connection of that CSP in REQUESTED/PENDING_INSTALL/ACTIVE/PAUSED → PENDING_DEACTIVATION + `CL_DEACTIVATION_INITIATED` (SYSTEM_INITIATED). No booking closure is raised on this path (`raiseBookingClosure` not called).
- `…:891-932` — DEACTIVATION_COMPLETE requires completionType TIMEOUT_P77. `CLOS/api/InternalTaskController.java:82-88` — P77 timer endpoint is a 202 no-op (de-wired); arming commented out (`ConnectionTimeoutScheduler.java:116-137`). NOT SETTLED: any live sender of DEACTIVATION_COMPLETE besides the de-wired timer (not traced).
- `…:991-1125` — USER_CANCELLATION (source must be CUSTOMER_APP): PENDING_INSTALL → PENDING_DEACTIVATION + `CL_DEACTIVATION_INITIATED` (reason USER_CANCELLATION or CANCEL_BY_CUSTOMER_BACKEND, actor from payload, default SYSTEM_INITIATED); REQUESTED → DEACTIVATED + `CL_CONNECTION_DEACTIVATED`; any other state fails the REQUESTED guard. Neither path raises a booking closure.

### Booking service reactions
- `BKG/service/impl/QueueConsumerService.java:1332-1353` — `BOOKING_INSTALL_TASK_CANCELLED`: `furtherAttemptsExpected == true` → `onSilentDecline` (log only, no state change, no message); false → `onInstallFailure(mobile, true)` which immediately calls `onClosureSignal` (`BookingLifecycleService.java:362-366`). The non-closure T2/T3/T4 branch (`:368-424`) has no other caller.
- `TAS/infrastructure/messaging/BookingInstallationEventBridge.java:348-357` — `furtherAttemptsExpected` read from CL connection detail; null → true.
- `BKG/service/impl/QueueConsumerService.java:1359-1371` — `BOOKING_INSTALL_CLOSURE_EXHAUSTED` → `onClosureSignal`.
- `BKG/service/impl/BookingLifecycleService.java:480-536` — `onClosureSignal`: no-op if lifecycle terminal, status < 0, or installation completed; else `LifecycleCancellationEvent` (cancel with full refund, reason CSP_CLOSURE_SIGNAL_T9), lifecycle CANCELLED_REFUND_INITIATED.
- `BKG/listeners/ConnectionDeactivatedListener.java:13-39` + `BKG/service/impl/ConnectionDeactivatedService.java:38-101` — P75 `BOOKING_CONNECTION_DEACTIVATED`: resolve booking by accountId; skip if payment status < BOOKING_AMOUNT_PENDING (already cancelled/refunded) or integrationPoint == VERIFY_HAPPY_CODE (`BKG/domain/enums/InstallationCompletionIntegrationPoints.java`); else cancel all scheduled events, delete 14-day refund entry, `cancelBooking(reason CL_DEACTIVATION_P75, unserviceable, full refund)`. Does not check `isStatusInstallationCompletedOrCrossed` (the other closure handlers do).
- `BKG/service/impl/BookingService.java:1605-1821` — shared `cancelBooking`:
  - `:1616,1823-1846` status set (leadStatus or UNSERVICEABLE_V2 −6 / BOOKING_CANCELLED −10); if SD already paid, `sdRefundAmount = sdAmount` is recorded regardless of refund type; clears integration point, address, slot, g2TriggeredTime, groupName, wifi creds.
  - `:1617-1629` full refund if unserviceable, or pref install date + 3 days ≤ today, or `shouldFullRefund`.
  - `:1631-1636` service charge default 15 deducted from booking payment when not full refund.
  - `:1649-1656` computed amount = booking + installation payment (− charge) + SD only when full refund and SD txn id present.
  - `:1684-1732` booking payment refund message (`REFUND_TRANSACTION` or `CUSTOMER_PARTIAL_REFUND`) only if booking payment txn id present.
  - `:1735-1752` installation payment refund if its txn id present.
  - `:1755-1771` SD refund message only when full refund **and** `sdTxnId` present — a paid SD without txn id, or a partial refund, is recorded in `sdRefundAmount` (:1831-1833) but no refund message is sent.
  - `:1774-1779` full-refund path sends UNSERVICEABLE_BACKEND_CANCELLED chat with amount.
  - `:1788-1791` always sends USER_CANCELLATION to CLOS (USER_INITIATED if `isCustomer`, else SYSTEM_INITIATED) — including when the cancel was triggered by a CLOS closure (connection already DEACTIVATED/PENDING_DEACTIVATION, so CLOS rejects it; sender swallows errors).
- `BKG/service/impl/CancelBookingService.java:57-94` — customer cancel API: reason ENGINEER_REQUESTED only sends a chat (no cancel); other reasons cancel. No booking-status guard.
  - `:141-183` unserviceable-at-G2: refunds booking + installation payment (SD not included), USER_CANCELLATION USER_INITIATED.
  - `:188-231` serviceable: full refund of booking + installation payment + SD (SD refund message only if `sdTxnId` present, :325-341), status BOOKING_CANCELLED, USER_CANCELLATION USER_INITIATED (:413-418).
- `BKG/service/impl/BookingLifecycleService.java:77-101,937-953` — at first payment: schedules C-08 address reminder, C-09 auto-close at first payment + `paid-not-confirmed-close-days` (5), C-05 cap at first payment + `cap-days-from-payment` (14) (`booking-configuration.yml:77-94`).
- `…BookingLifecycleService.java:149-217` — C-09 day-5 auto-close: only if lifecycle still PAID_NOT_CONFIRMED, status ≥ 0, install not complete; cancel (shouldFullRefund=false, unserviceable=true → full refund via `:1617`), BOOKING_INCOMPLETE_AUTO_CANCELLED chat.
- `…:692-762` — C-05 14-day cap: no-op if terminal/cancelled/installed; if install under way → re-check after `in-progress-recheck-hours` (24); else cancel + full refund (CAP_CLOSURE_T16).
- `…:106-144,268-335` — on booking confirmed: lifecycle AWAITING_CSP_ACTION, schedule C-01 zero-action window at +48h (`zero-action-window-hours`); at fire, if no positive CSP action ever → NO_CSP_ACTION_YET_DELAYED + DELAY_ZERO_PARTNER_INTEREST chat; if there was one but none now → NO_CSP_WORKING_NOW_DELAYED + DELAY_PARTNER_DECLINED_TO_NO_ACTIVE_INTEREST chat; no-op if CSP actively working or breached. `markPositiveCspAction` is called on technician assignment (`QueueConsumerService.java:1097`).
- `BKG/service/impl/QueueConsumerService.java:417-428` — 14-day `RefundBookingEntry` TTL created at booking fee payment; `BKG/service/impl/RefundService.java:205-291` — on expiry: skip if installed / completed / cancelled; paid and (no integration point or booking stage) → `cancelBooking(AUTO_AFTER_14_DAYS, unserviceable)` + `onCapClosureFired`; paid and in installation stage → re-check in 24h.

## 9. Quality OS — install outcome attribution

`QS` = `csp-os-yaml/services/csp-quality-service/src/main`.

- `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/TasInstallTerminalV2Deriver.java:95-135` — TAS outcome per terminal site: REPORTED_FAILED → REPORTED_FAILED if slot confirmed else DECLINED; CANCELLED_ONSITE → CANCELLED_ONSITE; CANCELLED_BY_UPSTREAM → UPSTREAM_CANCEL_POST/PRE_CONFIRM; P74 timeout → NO_SHOW_TIMEOUT if a technician was assigned, else UPSTREAM_CANCEL_POST/PRE_CONFIRM; CANCELLED_BY_CUSTOMER → CUSTOMER_CANCELLED; DECLINED → DECLINED; activation → ON_TIME_ACTIVE / LATE_ACTIVE vs confirmed slot date (IST).
- `QS/java/io/wiom/csp/quality/domain/model/InstallTerminalOutcome.java:8-43` — scoring: ON_TIME_ACTIVE +1/+1; LATE_ACTIVE 0/+1; CANCELLED_ONSITE 0/+1 (counts against); UPSTREAM_CANCEL_*, CUSTOMER_CANCELLED, DECLINED excluded; REPORTED_FAILED and NO_SHOW_TIMEOUT decided by classification.
- `QS/java/io/wiom/csp/quality/application/impl/InboundEventProcessingServiceImpl.java:569-608` — `TAS_INSTALL_TERMINAL` ingestion into the install maturation ledger; first classification is frozen (GUARD-04, :579-587).
- `…InboundEventProcessingServiceImpl.java:615-645` — REPORTED_FAILED: looks up `event.failureReason()` in `ref_install_attributable_reasons` by primary key; NO_SHOW_TIMEOUT: by technician-assigned and go-live instant (`qu-m1-attribution-go-live-instant` env, `QS/resources/application.yml:236`, no default).
- `QS/java/io/wiom/csp/quality/domain/service/InstallAttributionService.java:33-60` — reported failure: reason not found/unknown → UNSCORED; no technician ever assigned → UNSCORED; attributable → COUNTED; else EXCLUDED. No-show: no technician → EXCLUDED; ended at/after go-live → COUNTED_AS_NO_SHOW; else EXCLUDED.
- `QS/resources/db/migration/V41__ref_install_attributable_reasons.sql:20-33` — seed keyed by **English display text**: only "No one free to install it" = TRUE; "The customer said no", "The cable can't reach this place", "I couldn't understand the address", "I don't have a device right now", "Another reason", and three retired texts = FALSE. "Couldn't reach the customer" (CUSTOMER_UNREACHABLE, TAS `V098__install_reason_capture_point.sql:75`) has no row → UNSCORED.
- What TAS sends as `failureReason`: `reason.displayText()` = English catalog copy (`CWS:1861-1863`, `TAS/domain/model/ResolvedReason.java:10`); English texts in `csp-tas-service/src/main/resources/db/migration/V091__install_reason_catalog.sql:45-72`. For P74 the reason field is the subreason code (`CWS:2562`).
- TAS post-acceptance report-failure reasons (`csp-tas-service/src/main/resources/db/migration/V100__install_reason_capture_point_v2.sql:19-28`): CUSTOMER_CANCELLED, CUSTOMER_UNREACHABLE, DEVICE_UNAVAILABLE, OTHER; decline set: COVERAGE_NOT_FEASIBLE, DEVICE_UNAVAILABLE, OTHER. NOT SETTLED: whether the running reason sheet reads the V100 table or the V098 one (service query not traced).
- So, from code: a post-acceptance report with a technician assigned is COUNTED only for "No one free to install it" (NO_INSTALLER_AVAILABLE, which is not in the V100 report set); a P74 miss after a technician was assigned is COUNTED_AS_NO_SHOW after go-live; CANCELLED_ONSITE always enters the denominator; declines and customer/upstream cancels are excluded.
- `QS/java/io/wiom/csp/quality/application/impl/InboundEventProcessingServiceImpl.java:325-336` — `DECLINE_PATTERN` from DAS (decline and P41 timeout) is logged and marked processed only; no metric change.
- `…:261-281` — `CL_INSTALLATION_QUALITY_SIGNAL` increments installation-integrity rework metric when `reworkRequired`.

## 10. Wiom Hub, attention framework and new-lead push

### Wiom Hub — Booking Detail
- `wiom-hub/src/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:168-197` — "CSP & Slot" accordion lazily calls CL `GET /api/connections/customer/{accountId}` (`wiom-hub/src/api/csp-connection-lifecycle-service.ts:27-31`), takes `connections[0].csp_id`, then gateway partners list for the name.
- `…BookingDetailContent.tsx:232-239,296-314` — fields: CSP LCO ID, CSP Name, Slot Confirmation Status, Slot Confirmation Pending By, "Slot Day Given By CSP" (slot time when not allocated), "New Slot Given By Customer" (slot date when allocated, else event-map BOOKING_NEW_SLOT). All slot values come from booking `slotDetails`, not TAS.
- `wiom-hub/src/containers/user-search/customer/customerhelper.ts:317-336` — status: no slot → "Not confirmed"; `isSlotAllocated` → "Confirmed"; else "Pending". Pending-by: no flag → "CSP", true → "None", false → "Customer".
- `…BookingDetailContent.tsx:243-252,318-329` — "Security Deposit" accordion: amount shown only when `sdTxnId` present (else "N/A"); timestamp from payment API, `sdTimestamp`, or event-map BOOKING_SD; txn id.
- `…BookingDetailContent.tsx:203` — "cancelled" colouring only for status −10/−9 (not −6 UNSERVICEABLE_V2 used by the closure/cap cancels).

### Wiom Hub — Installation Journey
- `wiom-hub/src/containers/installation-journey/InstallationJourney.tsx:189-212` — search by mobile → `GET {gateway}/public/installation/by-mobile` (`wiom-hub/src/api/csp-gateway-service.ts:645-650`).
- `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/customerlookup/controller/CustomerLookupController.java:14-34` — unauthenticated (`/public/**`); `…/service/CustomerLookupFacadeService.java:49-71` — mobile → customerId via booking service → CL latest connection → TAS candidates on that connection → executor names from csp_user. Only the latest connection is shown.
- `wiom-hub/src/containers/installation-journey/InstallationJourneyTimeline.tsx:67` — per-candidate CSP name via partners list.

### Wiom Hub — Attention Centre
- `wiom-hub/src/containers/csp/attention-centre/AttentionCentre.tsx:20-93` — tabs: Event Type Registry, Event Dashboard, System Config, Manual Send, Stats, Audit Log.
- `wiom-hub/src/containers/csp/event-dashboard/EventDashboard.tsx:46,94-103,289-290` — `canDeactivate = hasPermission(CSP_EVENT_DEACTIVATE) || true` (always true); deactivate → `PATCH /admin/events/{id}/deactivate` (`wiom-hub/src/api/csp.ts:287-289`); tooltip says "PERMANENT_GUIDANCE only".
- `csp-attention-framework-service/admin_routes.py:212-215` + `services.py:1201-1231` — deactivate allowed for any lifetime class except BELIEF_BREAK; only ACTIVE events; sets RESOLVED and archives the bell item. No call to TAS/CL — the install candidate is unaffected.
- `wiom-hub/src/containers/csp/manual-send/ManualSend.tsx:343,368-380` — create → `POST /admin/manual-send`; stop batch → `POST /admin/manual-send/{id}/deactivate` (`wiom-hub/src/api/csp.ts:455-500`); `csp-attention-framework-service/admin_routes.py:254-286`.

### Attention framework and push for install events
- `csp-attention-framework-service/registry.py:10-31` — subscribes to ES_INSTALL_ACCEPTED, SLOT_SELECTED, CUSTOMER_SLOT_CONFIRMED, SLOT_AUTO_CONFIRMED, TECHNICIAN_ASSIGNED, ARRIVED_AT_SITE, FEE_PAYMENT_CONFIRMED, OTP_ISSUED, CUSTOMER_INSTALLATION_CONFIRMED and the six terminal ES_INSTALL events; **not** ES_INSTALL_CANDIDATE_CREATED.
- `csp-attention-framework-service/alembic/versions/a5b6c7d8e9f0_es_install_terminal_types_permanent_guidance.py:17-40` — the six terminal install types set to PERMANENT_GUIDANCE.
- `csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:49-52,204` — notification service subscribes to ES_INSTALL_CANDIDATE_CREATED and fans out to OWNER/MANAGER_PLUS/MANAGER; `…/translate/EventTranslator.java:88` deep link INSTALL_TASK_DRILLDOWN. (This is the new-booking push path; the full-page push handling in the app is in section 4.)

---

## Open items (NOT SETTLED)
- Deployed values of P75 (request expiry), P78 (install retries), P41 (acceptance window), P50, P51, P195, `ES_INSTALL_CSP_ACCEPTANCE_ROLLOUT_MODE`, Remote Config `booking_decision` — only code defaults/env bindings are in the snapshot.
- Whether the running TAS reason sheet reads `install_reason_capture_point` (V098) or `install_reason_capture_point_v2` (V100).
- Any live sender of CL `DEACTIVATION_COMPLETE` after the P77 de-wire.
- Any client that calls TAS `cancel-onsite` (none in `wiom-csp-app` or `Technician-App`).
