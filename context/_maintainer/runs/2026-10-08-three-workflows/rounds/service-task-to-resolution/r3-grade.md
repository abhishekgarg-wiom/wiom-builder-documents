# service-task-to-resolution · round 3 · grade

Grader: 2026-10-08. Folder graded: `context/02-workflow-context/service-task-to-resolution/` (`00-core.md`,
`01-actions.md`, `02-lifecycles.md`, terminology, `steps/`). Ground truth: code snapshots under
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (paths below are relative to that root). Only Q1, Q2, Q4
and Q10 are graded, and only for what the folder contributed. Facts already confirmed against code in rounds 1 and 2
(scheduler settings, swap timers, quality metrics, compensation commented out, first response never leaving TAS) were
re-read only where this round's answers leaned on them differently.

Lead format: `question | file | section (or diagram) | what the folder says or lacks | what the code shows | code
location | what was searched | severity | why it does or doesn't change the design`.

---

## P1 · Helpline promise, nobody came, chat starts over

### Facts checked (folder → code)

| Fact the solver took from the folder | Verdict |
|---|---|
| 1. Helpline call → half-record in the newer record service; whether it reaches Support Resolution OS UNKNOWN | Incomplete in a way that matters: see lead P1-1 |
| 2. Chat open-record gate reads only the legacy system's newest record, service or others type, two internet subtypes (title fallback when no subtype) | Right: booking-service-java `ComplaintGateOrchestrationService.gateB` (`fetchOpenTicket` by account, `isServiceTicket`, `isOpenStatus`, `isInternetComplaintTicket`) |
| 3. Gate order A → B → C → D → E, stops at first message | Right: same class, header comment and `gateB` returning false after the open-record message |
| 4. Chat-created records carry no contact number; nothing says who comes or when | Right: tickets-service-net `Utils.cs` creation message: the chat branch (`COMPLAINT_TICKET_TYPE_3_OR_4_CREATED`) omits `ASSIGNEE_MOBILE_NUMBER`, which the other branches send |
| 5. No visit or slot concept on the restore task | Right: no slot, appointment or scheduled-visit field in TAS restore or Support Resolution OS; "slot" in ivr-service and tickets-service-net belongs to install bookings only |
| 6–7. Escalation timers on the task scheduler (off); TAT breach on the callback scheduler (on) | Right (confirmed round 2) |
| 8. Customer TAT breach message once, from the legacy record | Right: `Utils.ScheduleTatBreachCheck` after the creation message; `TicketType3Or4TatBreachHandler` sends only if still OPEN. It is scheduled for every type 3/4 record created, not only chat records |
| 9. Call-centre intake never de-duplicated | Right: `ComplaintServiceImpl.submitComplaint` ("CALL_CENTER skips dedup"); minimal Kapture path sets `IntakeChannel.CALL_CENTER` |
| 10. A new task gets its own deadline | Right |
| 11. Compensation follows the legacy record; extension commented out | Right: customer-java `TicketService.processTicketBenefits` |
| 12. Calling codes off in prod config except test cohort | Not contradicted (confirmed round 1) |
| 13. Intake routes by newest connection in any state | Right: `ConnectionLifecycleClient` `/api/connections/customer/{id}/latest` ("latest connection (any state)") |
| 14. Recharge closes open legacy records | Not re-checked; not contradicted |
| 15. ISS-SERVICE-09, -02, -10 | Not contradicted |

### Leads

1. `Q2 (also Q1, Q10) | 01-actions.md; steps/01-problem-raised.md; 02-lifecycles.md; 00-core.md | actions Customer row "Helpline call: report no internet"; step 1 §1 exit table last row, §2 branch "Helpline call", §7; lifecycles Legacy service record (new) → OPEN condition ("IVR and CSP-side half-records go to the newer record service (not in the snapshot)"); core §3 diagram (IVR → "half-record" → newer record service) and §9; terminology "newer record service" | Presents the helpline record as living outside the legacy system, with its fate UNKNOWN. Lacks that the IVR's half-record is a Kapture ticket and that the legacy system's Kapture webhook (in the snapshot) turns any Kapture ticket, including one created through the API, into a legacy record | ivr-service raises a ticket on every routed inbound call (`CustomerIvrCallServiceImpl.handleIncomingCall` → `INBOUND_CALL_ENQUEUE` → `processHalfTicketCreation` → ticket-service `POST /api/v1/half-ticket`), carrying a `HalfTicketConfig` of Kapture fields (title, comment, folder, queue, source) from the `call_flow_queue_config` data row, and stores the returned ticket id and url on the call log; the partner variant of the same call is named a "Kapture half ticket". The legacy webhook (`KaptureTicketController.UpdateTicketChanges`) creates a legacy record on `addTicket`, `addTicketThroughApi`, or a first `dispose`/`addNotes`, ignoring only Partner dispositions and sub-tickets; it takes the record type and subtype from the disposition (unknown → OTHERS), re-routes the queue by title (`GetWhichQueueShouldGo`), and sends the intake notice to Support Resolution OS when the record is created in, or later moved to, the PARTNER (CSP) queue with an eligible type (`Utils.cs` create path → `NotifyComplaint`; queue-change path at line ~787). So a helpline call most likely becomes a legacy record like any CX-created one: whether a CSP ever gets a task depends on the half-ticket's configured title and queue and on the agent's disposition and queue move, and the chat gate misses it when its title or subtype is not one of the two internet ones, not because it lives in another system. The only gap the code leaves is ticket-service itself (not in the snapshot) | ivr-service/src/main/java/com/wiom/customer/inbound/application/service/impl/CustomerIvrCallServiceImpl.java; …/customer/inbound/domain/entity/CallFlowQueueConfig.java (`HalfTicketConfig`); …/common/infra/client/ticket/TicketClient.java; …/partner/applications/service/KaptureHalfTicketPolicy.java; tickets-service-net/i2e1-tickets/Tickets/Controllers/v1/KaptureTicketController.cs (`Webhook`, `UpdateTicketChanges`, partner-disposition and sub-ticket returns, create branch, PARTNER queue-change branch); tickets-service-net/i2e1-tickets/Tickets/Utilities/Utils.cs (create → `NotifyComplaint`); …/Utilities/KaptureTicketManagementUtil.cs (`GetWhichQueueShouldGo`) | Searched the folder for "half", "helpline", "webhook", "through api", "addTicket"; read actions Customer and Wiom CX user rows, step 1 §1–§7, lifecycles Legacy service record, core §3 and §9, terminology | major | The solver's Q2 cause 1 and its Q1 rest on "the helpline half-record lives in the newer record service, not the legacy system, so the gate finds nothing"; its option B ("one intake path: helpline no longer creates a separate half-record") and its precondition target a parallel record path that the code suggests does not exist. The real fork is at Kapture: the half-ticket's configured title and queue and the agent's disposition decide whether the record is internet-typed (visible to the chat gate) and whether it reaches the CSP queue (intake notice). That moves the lever from "merge a separate system" to "what the helpline half-ticket is titled and queued as", a different place in step 1. Recommendation A survives, since it reads Support Resolution OS directly, but Q10's placement and the data plan (query 1 targets the newer record service) change |`

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 1 | 3 | 2 |

Q1: steps, actors and the chat gate are right; the helpline record's home is mis-placed. Q2: no reconciliation, no
slot, no callback, unscored elapsed time are all right; the helpline mechanism (lead 1) is wrong in a design-relevant
way. Q4: the neighbouring systems, Quality OS duplicates, compensation and hand-offs check out. Q10: the gate-reads-
the-owner lever is sound; the "one intake path" option rests on lead 1.

---
## P2 · Swap "credit" promised, wallet deduction instead

### Facts checked (folder → code)

| Fact the solver took from the folder | Verdict |
|---|---|
| 1. No charge or payout for the swap itself | Right: nothing in csp-payment-settlement-service or csp-compensation-service references a complaint, task, ticket or swap; the swap commit publishes `SwapCommitted` to Support Resolution OS and Quality OS only |
| 2. No payout or charge per service task; money only through the quality verdict | Right (searched payment settlement and compensation for complaint, swap, task and ticket ids: no hits). The wallet's entry types (`WalletLedgerEntryType`) have no task-keyed line |
| 3. Swap screens and their texts; the CSP picks the fault reason; no screen promises a credit | Right: wiom-csp-app `app/src/main/assets/netbox_swap_labels_hi_en.json` (reasons hardware, software, connectivity; success "The new NetBox is live. Now resolve the service ticket."; "Don't forget to return the old NetBox to the office"); no swap or restore label mentions a credit or fault attribution. The nearest text, "Router fault — platform handling" (`restore_labels_v1.0_hi_en.json`, `toast.diagnosis_confirmed`, `reason.reclassified`), sits behind a diagnose sheet whose submit only closes the sheet (`TaskDrilldownScreen.kt`) |
| 4. Commit moves custody: old DEPLOYED → RETRIEVAL_PENDING (hand-back clock); new CUSTODIED, IDLE → DEPLOYED (carry-fee flags cleared, state left, no audit row) | Right as stated: csp-asset-custody-service `DeviceSwapSagaServiceImpl.commit` sets `carryFeeActive=false`, accrual units 0, last accrual null, leaves `carryFeeState`, writes no audit row. What the stale state does is missing: lead P2-1 |
| 5. Commit on a ping, self-attest after three misses, automatic override at 20 min | Right (confirmed round 2) |
| 6. Overrides recorded as system verified; screen stops checking after first miss | Right (confirmed round 2) |
| 7. Swap commit resolves the task and sends a quality signal; late commit re-resolves | Right (confirmed rounds 1–2) |
| 8. CSP sees no earnings or quality impact on the task | Right: restore drilldown carries no money field |
| 9. Hand-offs to carry-fee-accrual, netbox-stock-order, netbox-recovery, earnings-cycle-payout | Right as named; see lead P2-1 for the carry-fee row |
| 10. Failed swap after PROVISIONAL leaves custody wrong | Not re-checked; not contradicted |
| 11. Swap steps check no ownership | Right (confirmed round 2) |

Also checked, because the solver ranked it: the CSP's Net Box credit (wallet deposit card) is the SD-backed ceiling
minus exposed devices (`DepositSummaryServiceImpl`, `countExposedDevicesByCspId`), and both swap states
(RETRIEVAL_PENDING, DEPLOYED) count as exposed, so a swap leaves it unchanged. The returned-device damage charge
(`classifyCondition` → `COMP_DAMAGE_LIABILITY`) has no caller in the snapshot (as the netbox-recovery folder says).
No code path explains a deduction "against the service task"; the folder was right to offer none.

### Leads

1. `Q2 (also Q4) | steps/06-netbox-swap.md; 02-lifecycles.md; 00-core.md | step 6 §3 Custody ("its carry-fee state is left as it was"); lifecycles Netbox custody CUSTODIED, IDLE → DEPLOYED ("clears the carry-fee flags but not the carry-fee state"); core §8 row netbox-stock-order, carry-fee-accrual | States the stale carry-fee state three times as a hand-off fact but never says what it does, which invites reading it as a live charge on the deployed Netbox | Carry-fee accrual reads custody status, not the carry-fee state: the daily run selects only IDLE (and CUSTODIED when that allowance is on) devices, and the exempt-set counts filter on IDLE, CUSTODIED, RETRIEVAL_PENDING. So a swapped-in Netbox is never charged while DEPLOYED. The stale state matters later and elsewhere: the carry-fee read model lists every device whose state is not null (so the deployed Netbox can still show on the CSP's carry-fee summary), and when that Netbox next turns idle, `openIfEligible` sees a state already set and skips opening fresh tracking, so it resumes from the stale state (for example straight into an active fee) instead of starting a new grace period | csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CarryFeeAccrualServiceImpl.java (candidate statuses IDLE, CUSTODIED); …/infrastructure/persistence/NetboxCustodyRepository.java (`findUndeployedDevicesDueForAccrual`, `countExemptByCsp`, `findAllExemptDevices`, `findByCspIdAndCarryFeeStateIsNotNull`); …/application/impl/CarryFeeLifecycleServiceImpl.java (`openIfEligible`: "tracking already open — skipping"); …/application/impl/CarryFeeSummaryServiceImpl.java; …/DeviceSwapSagaServiceImpl.java (`commit`) | Searched the folder for "carry", "accru", "carry-fee state"; read step 6 §3 and §5, lifecycles Netbox custody, core §8 | minor | The solver ranked "carry fee on the new Netbox" first as the cause of an immediate deduction and wrote a Q6 measure ("new Netboxes in DEPLOYED that still accrue carry fee") that will always read zero. The code rules that cause out for a same-day deduction. The recommendation itself (align the carry-fee state at commit) survives and is right for a different reason (the next idle spell skips its grace period), and that downstream effect belongs to carry-fee-accrual, which core §8 names. So the design holds; Q2's ranking and one measure were misled |`

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 2 | 2 | 3 |

Q1: step 6 commit, the custody moves and the hand-off out to the wallet's workflows are placed right. Q2: the
folder correctly supports "nothing here moves money per task or per swap" and "no screen promises a credit"; the
carry-fee wording mis-ranked the candidate causes (lead 1). Q4: custody, quality signal and hand-offs check out; the
carry-fee hand-off is under-described. Q10: putting the decision at commit with information back to the task is
supported by the code.

---
## P3 · Install-origin fault found on a restore visit, "handed off" to nobody

### Facts checked (folder → code)

| Fact the solver took from the folder | Verdict |
|---|---|
| 1. Installation-defect class exists, 24-hour calendar deadline, CSP executor; no title maps to it | Right: Support Resolution OS `ComplaintServiceImpl` (`incomplete_installation`, `poor_signal_quality` → INSTALLATION_DEFECT → `ExecutorType.CSP`); `KaptureProblemMapper.MAPPING` has no install text; tickets-service-net `Utils.NotifyComplaint` sends `problem_type` only for shifting. TAS builds a restore task for it like any other (it ignores the task type `INSTALLATION_REVIEW`) |
| 2. Diagnose, escalate, start work exist in TAS; no live app sends them | Right: TAS `AllowedActionsResolver` offers DIAGNOSE_FAULT and ESCALATE_ISSUE only from IN_PROGRESS; the Technician's app CTA map has no start step (`RestoreDrilldownScreen.ctaFor`: "Start-Work step removed"); `submitDiagnosis` has no UI caller; the CSP app's diagnose sheet only closes. What diagnose records is missing: lead P3-1 |
| 3. RECLASSIFIED_TO_PLATFORM and DIAGNOSED_NOT_CSP have no caller | Right: `TaskController` `/{taskId}/reclassify` exists; no caller anywhere in the snapshot |
| 4. Unresolved close with ten reasons, no live app | Right (confirmed round 2) |
| 5. A title change to a different deadline window does nothing | Right: `TicketTitleSyncServiceImpl` outcome T2 "DIFFERENT_WINDOW" returns without change; T1 updates in place only for the same window |
| 6. Platform executor has no interface; the task reads ASSIGNED | Right (confirmed rounds 1–2) |
| 7. Escalation timers on a scheduler off in prod config | Right |
| 8. Resolve resolves regardless of the check; legacy record stays OPEN; customer not told | Right (confirmed rounds 1–2). The solver's "a later report becomes a reopen" contradicts the folder's own step 7 branch (an OPEN legacy record blocks a new chat record): solver slip, not counted |
| 9. Reopen is a new task; Quality OS ignores lineage | Right (confirmed round 2) |
| 10. Resolution timeliness counts service-issue and installation-defect tasks | Right: csp-quality-service `ComplaintResolutionLedgerRepository` (`primary_class IN ('SERVICE_ISSUE','INSTALLATION_DEFECT')`) |
| 11. TAT breach at the deadline; long-open at 48 h on Quality OS's clock | Right (confirmed round 2) |
| 12. Compensation follows the legacy record; repeat buckets by plan cycle; extension commented out | Right: customer-java `TicketService.processTicketBenefits` (`getServiceTicketsInCurrentPlanCycle`, scenario 1 or 2, `extendPlanIfEligible` commented out) |
| 13. Intake routes by newest connection's CSP | Right (see P1 fact 13) |
| 14. install-task-lifecycle hand-off | Right as named; Quality OS's early-complaint metric that would have tied service tasks to install quality (old M2) is commented out (`DailyMetricSnapshotServiceImpl`), so no restore-time signal reaches install quality today, consistent with the solver's "unchecked" |

### Leads

1. `Q10 | steps/03-csp-works-task.md; 01-actions.md | step 3 §3 "Not live in the apps" ("Start work, diagnose, escalate and the customer check exist in TAS but no live app sends them"); actions Technician rows | Names a "diagnose" action without saying what it can hold or where it goes | TAS's DIAGNOSE_FAULT takes a Netbox id and one of four device fault codes (device malfunction, power failure, physical damage, firmware issue), is allowed only from IN_PROGRESS (which no live app reaches), stores the two fields, bumps attention and publishes a diagnosis-submitted event that no other service in the snapshot consumes. The CSP app's labels for it read "Diagnose device issue" and, on confirm, "Router fault — platform handling". It has no wiring or installation code and moves nothing in Support Resolution OS | csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/domain/model/DiagnosisFaultCode.java; …/restore/domain/service/AllowedActionsResolver.java (IN_PROGRESS set); …/restore/application/impl/RestoreCandidateServiceImpl.java (DIAGNOSE_FAULT handler, `EsRestoreDiagnosisSubmitted`); …/restore/infrastructure/messaging/EventSender.java (`onDiagnosisSubmitted`); wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json (`diagnose.title`, `toast.diagnosis_confirmed`) | Searched the folder for "diagnos", "fault code", "device fault"; read step 3 §3, actions Technician and CSP owner rows | minor | The solver's recommendation A rests on "TAS's diagnose action, made live" to record "fault present since install". The action is a device-fault channel built for the platform-reclassify path, with no install-origin value and no consumer, so A needs a new diagnosis kind, not just a live button. The solver already listed "TAS's diagnose action and what it stores" for implementation to confirm, and the design direction (record the diagnosis on the one task, keep the CSP) survives |`

2. `Q2 | 00-core.md; steps/02-service-task-created.md | core §8 row install-task-lifecycle ("no title maps to it today"); step 2 §3 "Class from title" | Right that no title reaches the installation-defect class, but lacks what happens to the install title Kapture is known to carry | A code comment in Support Resolution OS's ticket-type registry migration names the Kapture disposition "Others \| Improper installation" (A3) as already shipped on the hardcoded mapper path, yet `KaptureProblemMapper` has no such entry, so that title falls to "other" and, with shadow mode on, the service task is REDIRECTED with no executor; on a live task a retitle to it is "not carried" and does nothing (outcome T3) | csp-os-yaml/services/csp-support-resolution-service/src/main/resources/db/migration/V19__create_ticket_type_registry.sql (comment on A3); …/application/KaptureProblemMapper.java; …/application/impl/TicketTitleSyncServiceImpl.java (T3 "NOT_CARRIED") | Searched the folder for "improper", "installation", "install"; read core §8, step 2 §3, actions Wiom CX user "change the title" | minor | Explains how a CX "hand-off to different work" today dead-ends (a redirected task, or a retitle ignored), which sharpens Q2's "people improvise". The evidence is a comment plus the mapper's silence, and the solver already concluded the hand-off has no record, so the design is unchanged |`

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 2 | 3 | 2 |

Q1: the step, both records' states and the unrecorded hand-off are placed right. Q2: the dead-end routes, the
installation-defect class's reachability, title-change behaviour and compensation all check out; one small gap on
the Kapture side (lead 2). Q4: quality scoring of both classes, the long-open clock and compensation are right.
Q10: removing the hand-off and keeping the case with the CSP is supported; the named "diagnose" lever is weaker than
the folder implies (lead 1).

---

## Round summary

| Problem | Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|---|
| P1 | 2 | 1 | 3 | 2 |
| P2 | 3 | 2 | 2 | 3 |
| P3 | 3 | 2 | 3 | 2 |

Leads by severity: critical 0 · major 1 · minor 3.

- Major P1-1: the folder places the helpline's half-record outside the legacy system with an UNKNOWN fate, but the
  IVR half-ticket is a Kapture ticket and the legacy Kapture webhook turns any Kapture ticket into a legacy record
  that reaches the CSP only through the PARTNER queue.

Pass rule (ignoring the lint condition): no critical leads and at most one major lead across the three problems —
**met** (0 critical, 1 major).
