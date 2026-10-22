# Round 5 grade: service-task-to-resolution

Grader run 2026-10-15. Rubric: `skills/product/workflow-context/RUBRIC.md`. Folder graded:
`context/04-workflow-context/service-task-to-resolution/` (core, actions, lifecycles, steps, terminology; not
`_maintainer/`), at commit 2016d37 (`git diff --stat HEAD` on the folder is empty). Sibling folders: the frozen copies
at commit 2016d37. Ground truth: code snapshots under `~/Claude/.workflow-context-runs/2026-10-08/src/`.

Path prefixes used below (all under `src/`):
- `SRS` = `csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/`
- `TAS` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/`
- `Q` = `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/`
- `NOTIF` = `csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/`
- `TSN` = `tickets-service-net/i2e1-tickets/Tickets/`
- `IVR` = `ivr-service/src/main/java/com/wiom/`
- `TECH` = `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/`
- `CSPAPP` = `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/`

Verdicts: **Right**, **Partly**, **False**. "r1 to r4-checked" means an earlier round's grader read that code under the
condition named there; it is not re-opened unless said. Facts the solver took from OS specs, global files or sibling
folders are not graded. The problems file numbers them N1 to N3; the solver's P1 = N1, P2 = N2, P3 = N3. All three are
new problems (no regression problem: round 4 passed).

---

## P1 (N1) · Technician: sent out, the internet is already working, nothing to fix and nothing to show for it

### Premise

Holds. Nothing re-reads the Netbox between intake and the visit, and the Technician App's only close is Resolve
("Have you fixed it?"); no outcome means "working when I arrived", and nothing records a visit.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. The Technician App's only close is Resolve, "Have you fixed it?", then the celebration screen with an unpaid ₹20 line | Right (r2/r3-checked; CTA and sheet re-seen). Wiom Hub's "Tasks & Incentives" reads a per-user incentive ledger from the partner service (outside the snapshot) keyed by numeric legacy task ids, so it does not cover restore tasks | `TECH/restore/RestoreDrilldownScreen.kt:543-610`; `TECH/restore/RestoreDrilldownViewModel.kt:169-191`; `wiom-hub/src/api/partner.ts:581-616` | actions Technician "Technician App: Resolve" |
| 2. Proof steps refused; start work, diagnose and the customer check not live in either app | Right. The Technician App posts `PROOF_STEP_<id>`, which TAS's action enum rejects; its start step is removed ("Start-Work step removed"); the CSP app's start-work callback is a never-wired default and its `RestoreViewModel` is unused; the customer check is allowed only from IN_PROGRESS, which no live app reaches | `TECH/restore/RestoreDrilldownViewModel.kt:193-211`; `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:139-145`; `TAS/restore/domain/model/CandidateAction.java`; `TECH/restore/RestoreDrilldownScreen.kt:603-610`; `CSPAPP/ui/TaskDrilldownScreen.kt:157`; `TAS/restore/domain/service/RestoreCandidateStateMachine.java:82-86` | actions Technician "tap a proof step"; step 3 §3 "Not live in the apps" |
| 3. Unresolved close: ten reasons, limited to the three direct-close subtypes, no live sender; no reason means "found working" | Right. The CSP app's only `SUBMIT_RESOLUTION` is the shifting request | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:877-903`; `TAS/restore/domain/service/RestoreCandidateGuards.java:86-99`; `TAS/restore/domain/model/UnresolvedReasonCode.java`; `wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:1628-1631` | lifecycles Restore task (unresolved close row); step 4 §2 |
| 4. Resolve allowed from PENDING_ACCEPTANCE; any token of the CSP can act | Right | `TAS/restore/domain/service/RestoreCandidateStateMachine.java:104-107`; `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:716-725` (CSP check only) | step 3 §3, §6; step 4 §3 |
| 5. Every close labelled system verified; the connection check runs only for the two no-internet subtypes; any result resolves | Right | `SRS/application/impl/VerificationServiceImpl.java:57-60, 336-433, 512-533`; `SRS/application/impl/ResolutionFinalizer.java:102-104` | step 4 §3; lifecycles Service task, System check result |
| 6. The customer-check route TAS calls does not exist; the customer is never asked | Right. TAS posts to `/srs/api/complaints/{id}/verification/customer`; Support Resolution OS exposes only `/verification/system` and `/verification-response` | `TAS/restore/infrastructure/adapter/HttpSrOsAdapter.java:48`; `SRS/api/ComplaintController.java:56-67` | lifecycles Customer check result |
| 7. TAS records the resolver; the CSP and every Technician get the completed push | Right (resolver from the token at Resolve; push fan-out r1-checked) | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:189-197`; `NOTIF/config/EventRoleMappingProperties.java:41-46`; `NOTIF/translate/EventTranslator.java:226-233` | lifecycles Restore task → COMPLETED |
| 8. The Netbox's ping is read by the chat gate, the IVR and Wiom Hub, never for the restore task or in either app | Right. TAS's enrichment reads only the device id and the ISP identifier (no status); neither app's restore drilldown has a Netbox status field. (The helpline half-record carries the last ping time, status and ping delay towards Kapture, which is not the restore task.) | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:753-791`; `TAS/restore/application/port/RouterApiPort.java:5-10`; `TECH/restore/ConnectionDetailsSection.kt:25-60`; `IVR/customer/inbound/application/dto/InBoundCallTicketRequest.java:87-101` | step 1 §2, §3; actions Wiom CX team "run network diagnostics" |
| 9. Router outage detection works per CSP and tells only customers; the incident card is unused | Right (r3/r4-checked) | — | step 1 §2; step 2 §5; core §8 |
| 10. Wiom Hub's switches and swap tell nobody | Right (r3/r4-checked) | — | actions Wiom CX team |
| 11. PAUSED connection resumes on a confirmed ISP renewal; service while paused UNKNOWN | Sibling; not graded | — | — |
| 12. Drilldown loads once; a cancelled task shows as resolved; a refused Resolve is only logged | Right (r1/r2-checked; the fire-and-forget Resolve re-seen) | `TECH/restore/RestoreDrilldownViewModel.kt:169-191` | actions Technician |
| 13. Tier 0 cancels the card at the first-response window on any unresolved task | Right. TAS publishes the first-response event to nothing (no listener in its outbox sender), so Support Resolution OS's tier 0 finds no stamp, escalates and auto-reassigns with no executor; TAS cancels the card. Both sides read | Sender: `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:205-217`; `TAS/restore/infrastructure/messaging/EventSender.java:19-99`. Receiver: `SRS/application/impl/EscalationServiceImpl.java:98-176, 415-453`; `TAS/restore/application/impl/InboundEventProcessingServiceImpl.java:231-240` | step 5 §3; core §7 item 4 |
| 14. A CSP Resolve never moves the legacy record; the customer is not told | Right (r1-checked) | — | core §7 items 1, 10; step 4 §1 |
| 15. A reopen is a new linked task; Quality OS ignores the lineage | Right (r2/r4-checked) | — | step 7 §3; lifecycles Measures and clocks |
| 16. No per-task payout; quality through the resolution score row | Right (r3-checked) | — | core §7 item 7; step 4 §3 |
| 17. SR OS resolution types, verification model; happy code as a canonical term | OS spec and global terminology; not graded | — | — |

Solver faults: none that matter.

### Leads

**P1-L1** | Q4, Q10 | `steps/04-resolve-and-close.md`; `steps/03-csp-works-task.md` | step 4 §5 "Precedents" (names install verification's review window and the ping completion check); step 3 §5 "Precedents" (names the install module's member check) | Names no precedent for proving a visit with the customer's word. The install task already has one: the task completion handshake (happy code), which the customer reads to the Technician in person and the Technician enters in the Technician App | TAS's install module issues and verifies a customer code per install task, behind its own permissions; the booking service owns the code (made when the customer saves the Wi-Fi password, so one per booking, not per visit); the sibling address-to-install folder holds the detail, including its weak point (the booking service's 24-hour auto-verify lets any code pass, ISS-INSTALL-10) | `TAS/install/api/OtpController.java:24-45` (issue and verify routes); `TAS/install/application/OtpService.java`; sibling address-to-install `01-actions.md` "Technician App: enter the happy code". One side read (TAS); the booking service's side is the sibling's | Searched the folder for "OTP", "happy code", "handshake", "completion" | minor (precedent missed) | Same recommendation (A + B). B's handshake is partly built: the implementation question "whether the install task's handshake exists and can be reused" is answered (it exists in TAS and the Technician App, but its code is per booking, so a restore visit needs its own issue step), and Q8 would add the install handshake's known bypass (auto-verify letting any code pass) as a hazard the restore version must not copy.

---

## P2 (N2) · Wiom Ops user: take a stalled service task over now, or leave it with the CSP

### Premise

Partly false, and the solver said so. No interface shows a service task to Wiom staff (Wiom Hub has no service-task
page; its CSP pages read the attention framework's event types and TAS's ISP renewal candidates only; Kapture shows the
legacy record), and no staff action takes a case over: takeover is a timer, and the only staff close is Kapture's.
"Still sitting with the CSP" is usually untrue past the first-response window: tier 0 has already cancelled the card
and the case is ASSIGNED to the same CSP with nobody holding it.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. Wiom Hub has no service-task page; Kapture shows nothing of the service task, restore task, Technician or escalation | Right. Searched `wiom-hub/src` for complaint, restore, escalation and the Support Resolution OS and TAS restore routes: only the attention framework's event-type pages and TAS's ISP renewal and install routes. Kapture panel r1-checked | `wiom-hub/src/api/csp.ts:124-180`; `wiom-hub/src/api/csp-tas-service.ts:47-153, 330-332` | actions Wiom CX team intro and closing note |
| 2. Support Resolution OS's escalation and verification logs show nowhere | Right as stated. But Support Resolution OS has its own read routes (one task; a list by connection and status) carrying status, tier, executor and deadline, with no caller (P2-L1) | `SRS/api/ComplaintController.java:40-54` | lifecycles Service task intro |
| 3. The legacy record stays OPEN after a CSP Resolve | Right (r1-checked) | — | core §7 item 1 |
| 4. Tier 0 fires on any unresolved task; auto-reassignment cancels the card and names no one; with the code-default hand-off limit takeover is unreachable; the ladder ends ASSIGNED, no open assignment, card cancelled | Right, traced under the code defaults (limit 3, windows 4 h and 2 h, maximum 3): tier 0 moves the reassignment count 0 → 1, the tier-0 hand-off 1 → 2, tier 1 escalates, the tier-1 hand-off 2 → 3 and returns the case to ASSIGNED; each hand-off fires once (idempotency key per action and tier) and only tiers 0 and 1 are armed. With a limit of 2 the tier-1 hand-off takes over. TAS cancels on the reassignment and creates a replacement only for a CSP executor type, which is never sent | `SRS/application/impl/EscalationServiceImpl.java:48-92, 98-176, 280-349, 415-453`; `SRS/application/impl/ComplaintServiceImpl.java:537-542`; `SRS/infrastructure/config/SupportResolutionParameters.java:72, 101, 104, 108`; `TAS/restore/application/impl/InboundEventProcessingServiceImpl.java:231-262` | step 5 §2, §3; core §7 item 4; actions Platform executor |
| 5. First response is stamped inside TAS only; both ends are built; only TAS's outbox listener is missing | Right. Support Resolution OS's handler stamps the task and tier 0 skips on the stamp; it also emits a first-response-received signal that nothing in the snapshot subscribes to, so wiring it moves nothing in Quality OS | Sender: `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:205-217`; `TAS/restore/infrastructure/messaging/EventSender.java`. Receiver: `SRS/application/impl/InboundEventProcessingServiceImpl.java:465-500`; `SRS/application/impl/EscalationServiceImpl.java:108-115`; searched all repos for `SR_FIRST_RESPONSE_RECEIVED` | step 3 §3 |
| 6. Kapture: resolve resolves the service task at the agent's time, completes the card and shows "Customer says internet is working" | Right (r1/r2-checked; TAS's agent-closure branch re-seen) | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:273-305` | actions Wiom CX team "Kapture: resolve"; actions CSP owner "open the restore task" |
| 7. The CSP gets no push for escalation, breach, reassignment, takeover or cancellation | Right. Only TAS consumes the first-response-missed, escalated, auto-reassigned and takeover events (searched every repo); it bumps the unread count or cancels; the notification service's role list has none of them; the attention framework seeds no restore or complaint event types | `TAS/restore/application/impl/InboundEventProcessingServiceImpl.java:68-113, 228-283`; `NOTIF/config/EventRoleMappingProperties.java:41-46`; `csp-attention-framework-service/alembic/versions/` (searched) | actions CSP owner "Pushes"; step 5 §3 |
| 8. An open task costs the CSP nothing without the breach signal; the callback scheduler is off by `code default`; platform-executor tasks are excluded | Right (r2-checked; platform skip re-seen) | `Q/application/impl/InboundEventProcessingServiceImpl.java:99-102` | step 5 §3; lifecycles Measures and clocks |
| 9. The reclassification route exists with no caller; its quality correction keeps a breach | Right. Searched every repo for `/reclassify`: only Support Resolution OS's own controller | `SRS/api/TaskController.java:62`; quality side r2-checked | lifecycles Service task → RECLASSIFIED_TO_PLATFORM; step 5 §2 |
| 10. An exiting CSP gets no card | Right (r1-checked; guard re-seen) | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:60` | step 2 §2; lifecycles Restore task (new) row |
| 11. The timer routes accept any caller | Right (r1-checked) | — | step 5 §6 |
| 12. Router outage detection keeps a per-CSP Netbox list | Right (r3-checked) | — | step 1 §2, §5 |
| 13. SR OS invariants, parameters; Company Context; Operational Terminology | Not graded | — | — |

Also checked, not a lead: Support Resolution OS's health-window evaluation counts "stuck" tasks (non-terminal past
the installation deadline window) and sends the count in a pipeline-health event that the visibility service and
Quality OS take (`SRS/application/impl/HealthWindowServiceImpl.java:47-115, 165-200`;
`csp-visibility-service/src/main/resources/application.yml:160-165`). It names no task, so it gives the Ops user nothing
per case; the folder's terminology covers its still-open side.

Solver faults: none that matter.

### Leads

**P2-L1** | Q4, Q10 | `02-lifecycles.md`; `01-actions.md` | lifecycles Service task intro ("no interface in the inventory shows either; Kapture and Wiom Hub show nothing of the service task"); actions Wiom CX team intro ("Wiom Hub has no service-task page") | Says what no interface shows, but not that Support Resolution OS already serves the service task for reading | Support Resolution OS exposes "get one service task" and "list service tasks" (by connection, by status, or all), each behind its own permission. The response carries status, escalation tier and count, executor type and id, the deadline, assigned and intake times, intake channel, submission and reopen counts, verification method and the turnaround flag. Nothing in the snapshot calls either route (TAS calls only the verification routes) | `SRS/api/ComplaintController.java:40-54`; `SRS/api/dto/ComplaintResponse.java`; `SRS/application/impl/ComplaintServiceImpl.java:560-590`. Callers: searched every repo for `/srs/api/complaints` and `/srs/api/tasks` (only `TAS/restore/infrastructure/adapter/HttpSrOsAdapter.java:25-48` and the CSP gateway's swap client). One service | Searched the folder for "list", "read route", "GET", "query" | minor (precedent missed) | Same recommendation (A, with C). Step 4's platform queue and option B's staff view need no new read on the service-task side: a Wiom Hub page can start from the list route filtered by status (ESCALATED, or ASSIGNED with a platform executor), joined to TAS's timeline; Q7's "new staff page" is cheaper by the backend half.

---

## P3 (N3) · Customer: down two days, had to call, cannot tell whether anyone is working on it

### Premise

Holds. A call and a chat report take different paths to a CSP: the chat's type is set in code and lands in the CSP
queue; a call's record lands where the IVR stage's queue data puts it and reaches a CSP only in the CSP queue with a
mapped title. After two days the CSP's card has most likely been cancelled by tier 0, and nothing on the call path
reads the case's state back to the customer.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. The customer app has no list of past records; the support-chat icon is not an entry | Right (r1/r2-checked) | — | actions Customer intro |
| 2. Chat creates the record in the CSP queue with a code-set type | Right (r1-checked) | — | step 1 §2, §3; actions Customer "create the record" |
| 3. A helpline call is routed by the IVR's call flow in code; the stage's queue data names the call queue and the half-record's title, folder and queue; every stage but unregistered raises a half-record through the newer record service; it reaches a CSP only in the CSP queue with a mapped title | Right as far as it goes. The queue-config table has no seed rows in the snapshot (data, correctly UNKNOWN), and the legacy tickets service serves no half-record route, so the newer record service takes it. The folder leaves out a second, code-defined conversion of a call's half-record into an internet-supply-down record (P3-L1) | `IVR/customer/inbound/application/service/impl/CustomerIvrCallServiceImpl.java:58-96`; `IVR/customer/inbound/application/processor/callFlow/InstallationCompletedCallFLow.java:53-202`; `ivr-service/src/main/resources/db/migration/V18__create_table_call_flow_queue_config.sql`, `V25__alter_table_call_flow_queue_config.sql`; `IVR/common/infra/client/ticket/TicketClient.java:11-15` | actions Customer "Helpline call: report no internet"; step 1 §2, §7 |
| 4. A failed lookup raises no record | Right, and wider than a lookup: any exception in the call flow (plan, CSP, install date or Netbox lookups) leaves the stage at unregistered, so no half-record is raised; "a failed lookup" covers it | `IVR/customer/inbound/application/service/impl/CustomerIvrCallServiceImpl.java:59-73, 83` | actions Customer (ISS-SERVICE-68) |
| 5. An unknown title is refused with nothing told | Right (r1/r2-checked) | — | step 2 §2 |
| 6. The legacy duplicate check can divert a record moved to the CSP queue | Right (r4-checked) | — | lifecycles Legacy service record "Duplicate check" |
| 7. The chat's open-record check sees only two internet subtypes | Right (r1-checked) | — | actions Customer "report an internet problem" |
| 8. Call-centre intake is not de-duplicated; a live task for the same record is returned | Right (r4-checked) | — | step 2 §3; lifecycles Service task (new) → INTAKE |
| 9. Customer messages: created, one TAT breach, resolved, apology | Right. The created message and the TAT breach check skip records in the call-centre, DPT and duplicate queues, as the lifecycles row's "when assigned to the CSP queue" says; the TAT breach sends a customer message only. (The solver's "resolved only from a Kapture closure" narrows the folder's "legacy resolve paths"; harmless) | `TSN/Utilities/Utils.cs:415-470`; `TSN/Services/KaptureBootstrapImplementations/TicketType3Or4TatBreachHandler.cs` | actions Customer "Messages: read updates" |
| 10. Tier 0 cancels the card on any unresolved task; the ladder ends with no card | Right (P2 fact 4) | as P2 | step 5 §3; core §7 item 4 |
| 11. A CSP Resolve never reaches the legacy record | Right (r1-checked) | — | core §7 item 1 |
| 12. A PAUSED connection becomes a restore task beside the ISP renewal task, unlinked | Right on this folder's side (r2/r3-checked); what PAUSED does to service is the sibling's UNKNOWN | — | step 2 §3; core §8 |
| 13. Router outage detection works per CSP; the IVR's Outage stage still raises a half-record | Right (r4-checked; re-seen) | `IVR/customer/inbound/application/processor/callFlow/InstallationCompletedCallFLow.java:123-140`; `CustomerIvrCallServiceImpl.java:83-95` | step 1 §2 |
| 14. High-pain routing counts calls per number only (fifth call today, fifth call day in seven, open record past the high-pain age) | Right | `IVR/customer/inbound/application/dto/HighPainQueue.java:30-66`; `ivr-service/src/main/resources/customerInboundConfig.yml` | actions Customer "Helpline call"; terminology |
| 15. SR OS invariants and communication states; Customer OS principles | Not graded | — | — |

Solver faults: one omission that does not count. The lifecycles row Legacy service record OPEN → CLOSED carries a
call-centre auto-close at 2 hours, which bears on "will I have to call back"; the solver did not use it. The row
itself is imprecise (P3-L2).

### Leads

**P3-L1** | Q1, Q2, Q4 | `01-actions.md`; `steps/01-problem-raised.md` | actions Customer "Helpline call: report no internet" ("Whether a CSP is ever sent depends on the half-record's configured title and queue and the Wiom CX team's disposition"); step 1 §2 "Helpline call" branch and its sequence diagram (one half-record per call, nothing after) | Describes one write per call (the half-record at routing) and leaves the record's fate to queue data and an agent | The IVR service has a second route, called by the call provider with the call's id: it takes the half-record already raised for that call (the record id kept on the call log) and sends it again to the newer record service with the internet-supply-down stage's half-record settings (title, folder, queue from that config row), status open, the webhook on and the record marked eligible for full conversion. So a call can turn its own half-record into an open internet-supply-down record with no agent, by settings rather than disposition. The route takes no identity. What the newer record service does with "full conversion", and whether that config row names the CSP queue and a mapped title, are outside the snapshot | Sender: `IVR/ticket/infra/TicketController.java:14-24` (`POST /api/v1/ameyo/ticket/internet-down`); `IVR/ticket/application/service/TicketService.java:44-60`; `IVR/customer/inbound/application/dto/InBoundCallTicketRequest.java:127-138`; `IVR/common/infra/client/ticket/TicketClient.java:14-15`. Caller (the call provider) and receiver (the newer record service) are outside the snapshot: one side read | Searched the folder for "internet-down", "Ameyo", "INTERNET_SUPPLY_DOWN", "conversion", "convert" | minor (one side read; precedent missed) | Same recommendation (D, then A + B). Option A's "the helpline's no-internet stages raise the record in the CSP queue with a title from the title map, set by the call flow, not an agent" is partly built: the design would extend the internet-down conversion (and check its config row against the title map) rather than add a new path; Q9's overturning assumption and data query 1 would split calls by whether this conversion ran.

**P3-L2** | Q2, Q8 | `02-lifecycles.md` | Legacy service record, OPEN → CLOSED row ("The call-centre queue's 2-hour auto-close…", condition "—") | States the auto-close with no condition and does not say it applies to records the helpline and the Wiom CX team raise | At creation through the Kapture webhook, a record in the call-centre queue whose disposition is "Primary\|Existing customer" and whose Kapture status is new, open or unassigned gets a check 2 hours later; if it is still in that queue with that status and disposition, Kapture is marked completed and the legacy record CLOSED. No service task exists for such a record (only the CSP queue sends intake), so nothing else notices. A helpline record that stays in the call-centre queue for 2 hours is closed, and the customer's next call starts again | `TSN/Controllers/v1/KaptureTicketController.cs:470-487` (scheduled on webhook create), `:1067-1105` (conditions, 2 hours); `TSN/Services/KaptureBootstrapImplementations/HighPriortiyAutoclosureHandler.cs:22-70` (re-check and close); `TSN/Constants/Constants.cs:414-418`. One service | Searched the folder for "auto-close", "Primary", "Existing", "call-centre queue" | minor | Same recommendation. Q8 would add the case "a call record left in the call-centre queue closes at 2 hours with no CSP task", which is one concrete way a call "has to be explained again", and data query 1 would count call records closed this way; the attach rule in A must not attach a repeat call to a record that this auto-close is about to end.

---

## Summary

| Severity | Count | Leads |
|---|---|---|
| critical | 0 | — |
| major | 0 | — |
| minor | 4 | P1-L1, P2-L1, P3-L1, P3-L2 |

- **P1-L1 (minor, precedent missed):** the install task's task completion handshake (happy code, TAS's issue and
  verify routes) is the existing pattern for proving a visit with the customer's word; step 4 and step 3 precedents
  omit it.
- **P2-L1 (minor, precedent missed):** Support Resolution OS already serves the service task for reading (one task, or
  a list by connection or status, with tier, executor and deadline); nothing calls it, and the folder says only what no
  interface shows.
- **P3-L1 (minor, one side read):** the IVR service has a call-provider route that converts a call's half-record into an
  open internet-supply-down record by settings, with no agent; the folder describes one write per call.
- **P3-L2 (minor):** the legacy call-centre auto-close has a condition (existing-customer disposition, new or open, still
  in the call-centre queue at 2 hours) the lifecycles row leaves out, and it closes helpline records that never reach
  the CSP queue.

Every design-carrying fact the solver took from the folder for the three problems held against code: the ladder
(tier 0 cancelling the card, takeover unreachable under the code-default limit), the missing first-response listener,
Resolve's single meaning and its labels, the dead start, diagnose, customer-check and proof paths, and the helpline's
in-code routing.

**Pass rule (lint condition ignored):** the round **passes**: no critical lead and no major lead across the three
problems. With round 4 also passing, this is the second passing round in a row.
