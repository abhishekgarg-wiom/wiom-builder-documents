# Scout: service-task-to-resolution

Read-only scouting by an Explore agent, 2026-10-08, against the run's snapshot. **Leads for the author, not facts:**
the author re-derives everything from code. Paths: SRC = `~/Claude/.workflow-context-runs/2026-10-08/src`;
SRS = `SRC/csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution`;
TAS = `SRC/csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore`;
GW = `SRC/csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway`;
ACS = `SRC/csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody`;
ENUMS = `SRC/csp-os-yaml/services/shared-libs/csp-event-contracts/src/main/java/com/wiom/event/contracts/enums`.

## 1. Likely workflow steps
1. **Customer raises the problem.** Chat: msg-intent-classifier → `internetIssue`; booking-service-java runs a 5-gate
   flow (`ComplaintGateOrchestrationService.java:77-110`): A plan active? B open ticket? (show it + PIN, end) C resolved
   within 48h → "same issue?" reopen; D single-Netbox ping via router-outage-detection `/api/v1/device-data/{id}`;
   E customer picks a category. IVR: Ameyo `/api/v1/ameyo/ticket/internet-down` → "half ticket"
   (`ivr-service/.../ticket/application/service/TicketService.java:47-58`). Wiom CX team: Kapture via tickets-service
   webhooks (`KaptureTicketController.cs:787-790`).
2. **Ticket record** in tickets-service-net; PARTNER-assigned SERVICE / CASH_COLLECTION / ROUTER_PICKUP / OTHERS /
   SHIFTING_TICKET → SQS `CREATE_TASK` to the legacy TASKS queue **and** POST SRS `/srs/api/complaints`
   (`Utils.cs:370-387, 543-609`).
3. **Support Resolution OS intake:** title → problem type (`application/KaptureProblemMapper.java:39-56`);
   classify, dedupe/reopen lineage, create task OPEN, `sla_at`, tier 0/1 timers (`ComplaintServiceImpl.java:150-546`);
   `COMPLAINT_TASK_CREATED` → TAS candidate PENDING_ACCEPTANCE (`RestoreCandidateServiceImpl.java:58-135`).
4. **CSP / Admin works it** in the CSP app (accept, assign or recall a Technician, diagnose); the Technician uses
   START_WORK and Resolve in the Technician app; the customer reaches the executor by IVR PIN.
5. **Close:** "Resolve" = TRIGGER_SYSTEM_VERIFICATION → SRS CVS check → RESOLVED → TAS COMPLETED → terminal gate CLOSED
   → quality. Also direct resolve (TV_CAMERA / ADAPTER / RECHARGE_EXPIRED) and Kapture closure by a Wiom CX user.
6. **Escalation ladder:** tier 0 (first-response miss) → ESCALATED + auto-reassign; tier 1 at `sla_at`; hand-off
   exhaustion → PLATFORM task, candidate cancelled with PLATFORM_TAKEOVER (`EscalationServiceImpl.java:98-409`).
7. **Netbox swap during a service task:** gate check → physical confirm → VL polling/retry → self-attest (CSP_OVERRIDE)
   or AUTO_OVERRIDE → SWAP_COMMITTED; flips custody and resolves the task (`DeviceSwapServiceImpl.java:89-297`; ACS
   `DeviceSwapSagaServiceImpl.java:226-395`).
8. **After close:** customer reopen (Gate C / rating screen) → ReOpenTicket → SRS reopen lineage; connection
   deactivation → UNRESOLVABLE.

## 2. Stored status fields (candidates for lifecycles)
- **SRS `complaints`** (`infrastructure/persistence/ComplaintEntity.java`): `status` INTAKE, CLASSIFIED, ASSIGNED,
  ESCALATED, PENDING_VERIFICATION, RESOLVED, CLOSED, UNRESOLVABLE, REDIRECTED, RECLASSIFIED_TO_PLATFORM
  (`domain/model/ComplaintStatus.java:3-14`). Other columns (mostly conditions/attributes, check each): `primary_class`
  (SERVICE_ISSUE, INSTALLATION_DEFECT, SYSTEM_ANOMALY, REQUEST + off-enum "SHIFTING" `ComplaintServiceImpl.java:1067`),
  `secondary_subtype` (18 values), `intake_channel` (CUSTOMER_APP, CALL_CENTER, TELEMETRY, SOCIAL, FIELD),
  `executor_type` (CSP, PLATFORM), `resolution_outcome`, `unresolvable_reason` (10), `verification_method`
  (SYSTEM_VERIFIED, CUSTOMER_CONFIRMED, TIMEOUT_AUTO_RESOLVED + off-enum CVS_SHIFTING), `customer_verification_outcome`,
  `device_swap_state` (string mirror REQUESTED, COMMITTED, FAILED; PROVISIONAL read, never written), `commit_reason`,
  `within_tat`.
- **SRS `complaint_tasks`** (`ComplaintTaskEntity.java`): `status` OPEN, CLOSED_BY_ESCALATION, DIAGNOSED_NOT_CSP,
  RESOLVED, REASSIGNED; `task_type` RESTORE, DIAGNOSTIC_CHECK, INSTALLATION_REVIEW + off-enum RESOLUTION.
- **SRS `verification_logs`**: `cvs_verdict` YES / NO / UNAVAILABLE; `verification_method` + TELEMETRY_INCONCLUSIVE.
- **TAS `restore_execution_candidates`** (`ExecutionCandidateEntity.java`): `state` PENDING_ACCEPTANCE, ACCEPTED,
  ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION, COMPLETED, CANCELLED (CHECK `V008…sql:38`); `task_family`
  RESTORE, SHIFTING (shared enum: mark SHIFTING "reached in other workflows"); `threshold_state` NORMAL, URGENT,
  OVERDUE; `system_verification_result` NOT_RUN, PENDING, PASS, FAIL, UNAVAILABLE, TIMEOUT;
  `customer_verification_result` NOT_RUN, PENDING, PASS, FAIL; `resolved_by_actor_type` CSP, TECHNICIAN, CC_AGENT,
  OTHER.
- **ACS `device_swap`** (`V19…sql`): `state` REQUESTED, PROVISIONAL, COMMITTED, FAILED; `last_vl_result` PENDING,
  CONFIRMED, NOT_CONFIRMED, NO_DATA. Netbox custody statuses touched: DEPLOYED, RETRIEVAL_PENDING, CUSTODIED, IDLE.
- **tickets-service-net `Ticket`** (`Tickets/Models/Ticket.cs`): `status` OPEN, RESOLVED, CLOSED (C#: uppercase the
  code's names per WRITING-RULES); `assigned_to`, `ticket_type`, `sub_ticket_type`, `resolution_type` (RECOVERED,
  ROUTER_PICKED, CUSTOMER_MIGRATED, SHIFTING_COMPLETED), Kapture `sub_status` codes CO, OP, RS, NE, CL, US, ROC.
- **booking-service `ComplaintFlowSession`** (Redis, 15-minute life): `currentStep` A … COMPLETED, KILLED;
  `pingResult`; `troubleshootOutcome`. Judge whether a Redis session counts as a stored status field (it is stored,
  short-lived).
- **ivr-service `PinRegistryEntity`**: `pin_status` ALLOCATED / DEALLOCATED.
- **Display enums, not states:** CSP app `RestoreState` (14 values incl. ESCALATED_*, CUSTOMER_DENIED, DELEGATED_*;
  maps CANCELLED → RESOLVED; no backend emits ESCALATED_*; `wiom-csp-app/feature/home/.../restore/RestoreModels.kt:6-49`);
  ProofResult; FaultCode (also in Technician-App).

## 3. Interfaces by actor
- **Customer:** customer app chat (`ChatViewModel.kt ~2194-2420`: intake start, ticket created, reopen, troubleshoot,
  still facing issue); `/complaint/{createTicket,reopenTicket,pingStatus,restart}` (`CustomerUserChatApiService.kt:46-60`);
  rating screen → close or reopen (`TicketApiService.kt:10-16`); Ameyo IVR internet-down menu; IVR PIN call to the
  executor, with an escalation chain to manager and owner.
- **CSP owner / Admin** (CSP app, `RestoreApiService.kt:31-79` via the gateway): home feed card, restore drilldown,
  timeline; accept, assign Technician, recall, Resolve (= trigger system verification, `RestoreViewModel.kt:199-214`),
  diagnose fault; masked call is a stub (`GW/restore/service/RestoreFacadeService.java:69-70`); Netbox swap screens
  (`feature/netbox/swap/*`).
- **Technician:** Technician app restore drilldown: START_WORK, trigger verification (`RestoreDrilldownViewModel.kt:167,181`),
  diagnose, swap; `home/tasks/{id}/actions/submit-resolution` (`HomeApiService.kt:32`).
- **Wiom CX team:** Kapture (create, retitle, close); Kapture customer panel shows an outage flag
  (`TicketService.cs:2640-2707`). No Wiom Hub service-task page (only pickup tickets).
- **Wiom Ops:** no surface found for PLATFORM-executor tasks (executor id = zone id, `EscalationServiceImpl.java:369`).
- **Wiom PTL team:** partner IVR raise ticket (`/partner/v1/{callId}/ticket`), CSP side.

## 4. Cross-service flows (leads)
tickets → SRS (and reopen notify); a ticket-service-java (not in snapshot) calls `/srs/events/ticket-title-changed`
and `/srs/events/kapture-ticket-closed`. SRS → Connection Lifecycle OS (resolve CSP by customer account); SRS emits
received / classified / task created / redirected; TAS creates and enriches the candidate; notification service
consumes. TAS emits accepted / technician assigned / work started / recalled / first response recorded (IVR PIN
registry consumes assigned and recalled; SRS consumes first response). Close: TAS → SRS `/verification/system` → CVS;
SRS emits resolved + resolution signal; TAS completes; quality ledger. Direct resolve: TAS emits both candidate
completed and resolution submitted. Escalation events: first response missed, escalated, auto reassigned, platform
takeover, SLA breached. Swap: SRS → ACS device swap; ACS → SRS swap committed / failed (also to quality). Into SRS:
connection deactivated, reallocation initiated, access state changed (no-op).

## 5. Hand-offs
- netbox-recovery: a swap commit puts the old Netbox in RETRIEVAL_PENDING (ACS `DeviceSwapSagaServiceImpl.java:368-377`).
- Quality / earnings: resolution signal `within_tat` → quality ledger; PLATFORM tasks excluded; swap commit resets carry
  fee on the new Netbox.
- recharge-to-isp-renewal: Gate A sends inactive customers to recharge; RECHARGE_EXPIRED and RECHARGE_DONE_NO_INTERNET
  subtypes; connection deactivation → UNRESOLVABLE.
- Outage (out of scope): Gate D ping; NETWORK_OUTAGE → SYSTEM_ANOMALY → PLATFORM executor.
- booking-to-install: INSTALLATION_DEFECT / INSTALLATION_REVIEW.
- Shifting shares the pipeline (task family SHIFTING) — no folder.
- Customer compensation: `t_ticket_resolution_bucket.extra_internet_in_hours` (customer-java).
- CSP reassignment: SRS moves the executor but TAS ignores REALLOCATION_INITIATED, so the card stays with the old CSP.

## 6. Terminology conflicts
Inventory names use "service ticket", "complaint escalation", "NetBox". Code and copy use "engineer"
(`ConnectToEngineerWithPin`), "Rohit" (`callRohit`), "Partner", CC_AGENT / "call-centre agent" (canonical: Wiom CX user),
"router" for Netbox, "outage" for a single-Netbox ping (canonical Outage is multi-connection). The "Resolve" button
triggers verification. The inventory says no Technician surface and SUBMIT_RESOLUTION as the CSP close; code differs.
"PLATFORM" executor has no canonical owner (Wiom Ops or Wiom CX team?).

## 7. Possible defects and unknowns (leads for the register; verify each)
1. Every CSP "Resolve" closes the service task even when the check fails (`VerificationServiceImpl.java:380,426`;
   trust-based close :403-420); TAS completes on any resolved event; verification allowed from PENDING_ACCEPTANCE →
   quality and TAT credit for unfixed faults.
2. Dead verification paths: TAS calls a non-existent `/verification/customer` (`HttpSrOsAdapter.java:46-51`), error
   swallowed → candidate stuck in AWAITING_VERIFICATION; nothing calls `/verification-response`; CUSTOMER_DENIED and
   tier 2 unreachable.
3. Auto-reassign orphans the task (new executor null, `EscalationServiceImpl.java:433-447`; TAS needs
   `newExecutorType`); hand-off sets ESCALATED → ASSIGNED with no open task; max escalation has no end state.
4. Permission gaps: `PermissionAspect` Permit check commented out; SRS `SecurityConfig.java:16` permits all; public
   `POST /srs/api/complaints` and the Kapture closure/title events (caller-supplied `closedAt` sets `within_tat`);
   internal task token skipped if unset; gateway `/restore/**` public and `GET /restore/csp/{cspId}/candidates` uses the
   path CSP id (other CSPs' customer data); TAS checks the CSP, not the assigned Technician; swap steps don't check the
   caller's CSP owns the task; ACS self-attest doesn't compare actor with swap CSP.
5. Corrupted records: gate check persists DEVICE_REPLACED before the status check; resolution finalizer has no status
   guard (late swap commit re-resolves); overrides and Kapture closure recorded as SYSTEM_VERIFIED; direct-resolve race
   can lose `replacement_recorded`.
6. Gateway returns empty proof steps and null escalation tier (`RestoreFacadeService.java:219-221`).
7. Unsettled: who works PLATFORM tasks; who closes the Kapture ticket on resolution and who consumes the legacy TASKS
   queue (ticket-service-java not in snapshot); timer values (environment variables); whether SRS's public host is
   internet-exposed; TAS exit state in memory; access state hard-coded ENABLED (`ComplaintServiceImpl.java:326`).
