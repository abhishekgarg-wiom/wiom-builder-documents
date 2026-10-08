# Service Task to Resolution · Round 1 · Grade

Grader: GRADER, 2026-10-08. Judges only what the folder contributed to Q1, Q2, Q4 and Q10. Ground truth: the
read-only snapshots under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (code locations below are
relative to that root). No fixes proposed.

Lead format: `question | file | section | what the folder says or lacks | what the code shows | code location |
what I searched | severity | why it does or doesn't change the design`.

---

## P1 · Customer: same drop three times a month, told "fixed" before confirming

### Facts checked (solver's FACTS RELIED ON) and verdict

| # | Fact | Verdict |
|---|---|---|
| 1 | Resolve resolves whatever the check says; check only for NO_INTERNET / RECHARGE_DONE_NO_INTERNET | Correct. `VerificationServiceImpl.runCvsVerification` (CVS_IN_SCOPE_SUBTYPES; any verdict → `ResolutionFinalizer.finalizeResolvedSystemVerified`) |
| 2 | Every close labelled SYSTEM_VERIFIED / NOT_REQUIRED | Correct. `ResolutionFinalizer.java` ~L97-101; `CustomerVerificationOutcomeResolver` L20 |
| 3 | PENDING_VERIFICATION, its route and timers have no live caller; denial → tier 2 | Correct as far as it goes (TAS calls `/complaints/{id}/resolution`, which does not exist; SRS route is `/tasks/{id}/resolution`). But the folder omits what the dormant path actually contains: see lead P1-L2 |
| 4 | CSP Resolve doesn't move the legacy record; nothing tells the customer | Consistent with code read: only TAS subscribes to COMPLAINT_RESOLVED; no SRS→legacy path in `tickets-service-net`. Folder correctly keeps the newer record service as UNKNOWN (core §9) |
| 5 | Kapture resolve → "resolved" message, rating link, apology for service type | Consistent (`TicketService.UpdateTicketStatus` → CUSTOMER_TICKET_NOTIF TICKET_RESOLVED; `customer-java TicketService.processTicketBenefits`) |
| 6 | Reopen = new service task, linked only within 48 h for same connection+class+subtype; minutes from first intake | Correct in SRS (`ComplaintServiceImpl.findReopenCandidate` L879-893; prod `REOPEN_LINEAGE_WINDOW: PT48H`; lineage-root minutes in `ResolutionFinalizer`). What Quality does with it is wrong in the folder: lead P1-L1 |
| 7 | Chat "same issue?" only within 48 h; direct reopen button has no window | First half correct (`ComplaintGateOrchestrationService` gate C, 48 h). Second half wrong: lead P1-L3 |
| 8 | Legacy record OPEN → chat shows it, no new record | Correct (gate B) |
| 9 | Frequent disconnection: others type, 24 calendar h, outside the check | Correct (`application-prod.yml` SR_SLA_FREQUENT_DISCONNECTION PT24H CALENDAR) |
| 10 | Compensation follows the legacy record; customer backend's plan extension commented out | Correct (`customer-java/.../service/impl/TicketService.java` L146-150) |
| 11 | Quality uses timeliness, long-open, rating; ledger gets a reopen row with a reopen flag | First part correct; reopen flag wrong: lead P1-L1 |
| 12 | Committed swap resolves the task | Correct (ResolutionFinalizer shared with swap path) |
| 13 | Restore task AWAITING_VERIFICATION → IN_PROGRESS exists | Correct, and the folder correctly says it is reached only after a failed system-check call; solver's reuse of it is the solver's choice |
| 14 | Hazards ISS-SERVICE-01/02/03/04/07/09 | Consistent with code read |

### Leads

**P1-L1** | Q2, Q4 | `steps/07-reopen-and-after.md` | §3 "Quality" (also `02-lifecycles.md` Measures and clocks, deadline note) | Says "The resolved task's ledger row stays; a reopen adds a new row with the reopen flag", and that a reopen's "resolution minutes count from the first task's intake", without saying that Quality never uses either | Quality OS's ledger upsert writes no reopen, lineage or minutes field. The `reopen_of_complaint_id` column exists but nothing sets it; the inbound signal's `lineageId`, `isReopen`, `reopenCount` and `complaintResolutionMinutes` are received and ignored. Scoring reads only `within_tat`, which SRS computes against the reopen's **own** `sla_at` (`WithinTatGuard`: `resolvedAt <= slaAt`), not from the first intake. So Quality cannot tell a recurrence from a new fault at all | `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/application/impl/InboundEventProcessingServiceImpl.java` L119-160 (`upsertComplaintLedger`); `.../infrastructure/persistence/ComplaintResolutionLedgerEntity.java` L75-76; `.../domain/event/inbound/ComplaintResolutionSignal.java` L28-30; `csp-support-resolution-service/.../domain/model/WithinTatGuard.java` L21-33 | grep `reopen\|lineage` across csp-quality-service main (only the unused column, migration V30 and the inbound record); read the ledger repository queries | **major** | The solver built on it: P1 Q2 §4 ("the ledger carries a reopen flag"), Q9 query 7 (uses "the reopen flag"), recommendation §6 ("the folder already counts reopen minutes from the first intake", so recurrences "count against the first resolution's timeliness"). In code nothing in scoring sees lineage, so the quality-rule change is a new Quality OS build (write and read lineage), not an extension; Q4 under-states what moves. The same fault misled P3 (see P3) and is counted once, here |

**P1-L2** | Q4, Q10 | `02-lifecycles.md` | Service task, rows "ASSIGNED, ESCALATED → PENDING_VERIFICATION" ("Arms the telemetry and customer-verification timers") and "PENDING_VERIFICATION → RESOLVED"; `steps/04-resolve-and-close.md` §2 "Customer verification" | Presents the dormant verification path as a loop with a telemetry check and a customer-verification step that only lacks a caller | The telemetry step is a stub: "v1: telemetry always inconclusive (SA-SR-06)", it only writes TELEMETRY_INCONCLUSIVE; the "customer verification prompt" is a log line, nothing is sent to the customer; the customer-verification timeout auto-resolves as TIMEOUT_AUTO_RESOLVED / CUSTOMER_UNVERIFIED (silence = resolved). Both timers ride the same EventBridge task scheduler that prod config disables (`AWS_SCHEDULER_ENABLED: false`; `EventBridgeTaskScheduler` no-ops when disabled), so turning this path on means turning on the scheduler, which also turns on the tier-0 ladder that cancels CSP cards (step 5) | `csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/application/impl/ComplaintTaskServiceImpl.java` L114-155; `.../application/impl/VerificationServiceImpl.java` L125-190 (telemetry stub, log-only prompt), L195-232 (timeout auto-resolve); `.../infrastructure/config/EventBridgeTaskScheduler.java` L26, L64, L90; `src/main/resources/application-prod.yml` L19 | read both verification services in full; grep the folder for "inconclusive", "telemetry", "scheduler" near PENDING_VERIFICATION (only "Arms the telemetry and customer-verification timers"; the clocks table does not list them) | **major** | The solver's recommendation B rests on "switching on an existing commitment" (Q3) and "a modest build, because the states and timers already exist" (Q7). There is no telemetry check and no customer channel to switch on, and the default outcome of the existing loop is "resolve on silence". The scheduler coupling is a Q4 interaction the design must handle (switching on verification timers also switches on tier 0) |

**P1-L3** | Q2 | `steps/07-reopen-and-after.md` | §2 business branch "Direct reopen button → no source sent, so no window; any age of record reopens" | Says the customer app's direct reopen has no 48-hour limit | The customer app sends `{"ticket_id": N}` only; the legacy binder deserialises into `ReopenTicketRequest`, whose `source` defaults to `API_USER`, and `ReOpenTicket` applies the 48-hour window to `API_USER` and `CUSTOMER_CHAT` for SERVICE/OTHERS records. So the direct button is refused after 48 hours too (the "one internal source" in the lifecycles row is this default) | `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/TicketApiService.kt` L15-18; `CustomerApp-KOTLIN/core/model/src/main/java/com/wiom/core/model/RenewalModels.kt` L335-337; `tickets-service-net/i2e1-tickets/Tickets/Models/ReopenTicketRequest.cs` L8; `tickets-service-net/i2e1-tickets/i2e1-core/Attributes/ModelBinderAttribute.cs` ~L76 (`jObject.ToObject`); `tickets-service-net/i2e1-tickets/Tickets/Services/TicketService.cs` L1388-1397 | traced the app's reopen call to the controller and the binder | minor | Strengthens rather than changes the solver's reading (no memory past 48 h on any customer path); no design choice turned on the button |

**P1-L4** | Q2, Q10 | `steps/07-reopen-and-after.md` | §3 "Compensation" | Describes the customer backend's bucket match and coupon, but not that it counts the customer's SERVICE records in the current plan cycle and switches bucket scenario (1 = single, 2 = multiple) and coupon eligibility on that count | `processTicketBenefits` fetches SERVICE tickets in the plan cycle, sets scenario 1 or 2, and `shouldAssignCoupon` allows extra apology coupons for repeat tickets. It is the only per-customer repeat count in the code read | `customer-java/src/main/java/com/wiom/service/impl/TicketService.java` L96-125, L208-249 | grep the folder for "plan cycle", "scenario", "repeat", "recurr", "multiple" (one hit: the legacy extension's "single record in the plan cycle") | minor | A precedent for a repeat-fault signal (Q10 §5 precedents) and a money effect of recurrence; the solver's design and options do not turn on it |

Searched and found no fault: whether any service tells the customer of a CSP Resolve (only TAS consumes COMPLAINT_RESOLVED; csp-notification-service and csp-attention-framework-service have no customer or restore-cancel paths); the 48-hour SRS window and match keys; the chat gates.

### Scores (P1)

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 2 | 1 | 2 |

Q1: steps, actors and records all placed correctly. Q2: the main drivers (no gate, short memory, CSP-word close, three records) are right; the incentive account carries P1-L1's wrong reopen flag. Q4: P1-L1 and P1-L2 both understate what moves (Quality needs new lineage reading; reviving verification means switching on the scheduler and the ladder). Q10: "start at step 4" is right, but the "dormant loop to switch on" lever is overstated (P1-L2).

---
## P2 · CSP: escalated and taken away before I could close it; can't see who has it

### Facts checked (solver's FACTS RELIED ON) and verdict

| # | Fact | Verdict |
|---|---|---|
| 1 | First response recorded in TAS, never reaches SRS | Correct in effect. TAS publishes `EsRestoreFirstResponseRecorded` as a Spring event, but `EventSender` has no listener for it, so it never reaches the outbox; SRS's consumer and subscription exist and never fire. See minor lead P2-L1 on what the folder leaves out |
| 2 | Tier 0 at intake + window on any ASSIGNED task without the stamp → REASSIGNED, card cancelled, no replacement | Correct (`EscalationServiceImpl.handleFirstResponseCheck` L101-188, `autoReassignIfEligible` L415-450 sends `newExecutor = null`; TAS `handleTaskAutoReassigned` creates a replacement only for executor type CSP) |
| 3 | All escalation timers need the task scheduler, off in prod config, Parameter Store may override | Correct (`application-prod.yml` L19; aws-parameterstore import) |
| 4 | Below the limit same executor, no open assignment; takeover needs limit ≤ 2; platform has no surface | Correct: with defaults 3/3 the hand-offs after tier 0 and tier 1 raise the count to 3 only on the last one, which takes the "below limit" branch |
| 5 | No push for escalation, breach, reassignment, takeover, cancellation; cancelled drilldown reads "Issue resolved / Connection is back online" | Correct (csp-notification-service subscriptions; `RestoreModels.kt` L36 maps CANCELLED → RESOLVED banner). Card line: minor lead P2-L2 |
| 6 | TAT breach on callback scheduler, CSP executor only, seven pairs; platform excluded from scoring | Correct (`SlaBreachTimerServiceImpl`; Quality `handleComplaintResolutionSignal` excludes PLATFORM) |
| 7 | Other ways a card leaves: Kapture closure, connection ending | Correct |
| 8 | Customer sees open legacy record, contact card with CSP number, never told of escalation | Consistent with code read |
| 9 | Intake routes to the customer's newest connection's CSP | Correct (`ConnectionLifecycleClient.resolveByCustomerAccountId` → `/customer/{id}/latest` → `findFirstByCustomerIdOrderByCreatedAtDesc`) |
| 10 | Kapture panel shows none of the CSP-side state | Not contradicted by code read (gateway sends `escalationTier` null: `RestoreFacadeService.java` L221) |
| 11 | TAS urgency marks run beside the ladder | Consistent |
| 12 | Hazards ISS-SERVICE-01/02/08/10 | Consistent |

### Leads

**P2-L1** | Q10, Q4 | `steps/03-csp-works-task.md` | §3 "What first response means" (also `02-lifecycles.md` Restore task "PENDING_ACCEPTANCE → ACCEPTED", `01-actions.md` CSP owner "send to team, picking self") | Says TAS "never sends it out"; does not say that both ends of the signal are already built | TAS emits `ES_RESTORE_FIRST_RESPONSE_RECORDED` on the first move out of PENDING_ACCEPTANCE (accept, name a member, or Resolve) and declares it as a producer; SRS subscribes, stamps `first_response_at`, and tier 0 skips any task with the stamp. The only gap is the missing outbox listener in TAS's `EventSender` | `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/application/impl/RestoreCandidateServiceImpl.java` L210-222; `.../tas/restore/infrastructure/messaging/EventSender.java` (no handler for the event); `csp-tas-service/src/main/resources/application.yml` L634; `csp-support-resolution-service/src/main/resources/application.yml` L128; `.../support_resolution/application/impl/InboundEventProcessingServiceImpl.java` L465-498; `.../application/impl/EscalationServiceImpl.java` L108-118 | grep the folder for "first response" (all hits say "never sends it out" / "never leaves TAS"; none mention the built consumer) | minor | The solver already judged option A small; knowing it is one listener sharpens the lever but changes no option. It also means a Resolve from PENDING_ACCEPTANCE would stamp first response once wired, which the solver's abuse case (Q8) already anticipates |

**P2-L2** | Q2 | `01-actions.md` | CSP owner, "CSP app: open the restore task" ("its card line can say 'Platform takeover'") | Lists only "Platform takeover" as the cancelled card's line | On tier-0 auto-reassignment TAS cancels the card with reason `TASK_REASSIGNED`, whose display template is `task.restore.cancelled.reassigned` = "Reassigned" / "दूसरे को दिया गया" ("given to someone else"). The CSP is told the case went to another holder, which does not exist | `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/domain/model/ReasonCode.java` L28; `.../restore/application/impl/InboundEventProcessingServiceImpl.java` L231-239; `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json` L602 | grep the folder for "Reassigned", "someone else" (none in the actions or step 5 "What the CSP sees") | minor | Explains this CSP's "I can't see who's handling it" more exactly (the app says someone else has it), and adds one false message to the solver's list; the recommended honest-ending pushes and drilldown cover it unchanged |

Searched and found no fault: whether TAS forwards the first-response stamp (it doesn't); whether the attention framework or notification service pushes anything on escalation or cancellation (neither subscribes); whether TAS subscribes to SRS's card-retirement request (it doesn't); the hand-off arithmetic; the breach timer's guards.

### Scores (P2)

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 2 | 3 | 2 |

Q1 and Q4: placed and linked correctly, including the scheduler uncertainty, the orphan state and the scoring that stays with the CSP. Q2: right in substance; P2-L2 is a small gap in what the CSP is told. Q10: right place (steps 3 and 5); P2-L1 leaves out that the upstream fix is one missing listener.

---
## P3 · Wiom CX user: customer says still down on a closed task; reopen or fresh, TAT, owner

### Facts checked (solver's FACTS RELIED ON) and verdict

| # | Fact | Verdict |
|---|---|---|
| 1 | Kapture panel shows none of the CSP-side state | Not contradicted by code read |
| 2 | CSP Resolve doesn't move the legacy record | Consistent (see P1 #4); folder rightly keeps the newer record service UNKNOWN |
| 3 | Kapture reopen only on RESOLVED/CLOSED; priority high; SRS intake as call centre | Correct (`TicketService.ReOpenTicket` L1370-1377 no-op on OPEN; `Utils.NotifyReopenComplaint` sends `intake_channel = CALL_CENTER`) |
| 4 | Legacy 48 h window only for chat and one internal source | Correct (API_USER, CUSTOMER_CHAT); Kapture webhook reopens (WEBHOOK_KAPTURE, AUTO_REOPEN) have none |
| 5 | Reopen = new task, linked within 48 h on connection+class+subtype; old task doesn't move | Correct (and a reopen keeps the same `ticket_id`; the live-complaint guard is scoped to live states) |
| 6 | Reopen keeps own deadline; minutes from first intake | Correct in SRS; what that means for scoring is wrong in the folder (P1-L1) |
| 7 | Customer-facing TAT is the legacy record's, checked once | Correct as far as it goes; reopen behaviour not stated: minor lead P3-L2 |
| 8 | Routing to the newest connection's CSP in any state | Correct |
| 9 | Unknown title → REDIRECTED, nobody told | Correct (`KaptureProblemMapper` → "other" → REQUEST while shadow mode is on, prod `DIRECT_RESOLUTION_REGISTRY_SHADOW_MODE: true`) |
| 10 | De-dup only for field intake; live task for same record returns earlier task | Correct (`ComplaintServiceImpl` L213-218, L251-280) |
| 11 | Kapture resolve sends "resolved", rating link, apology | Consistent |
| 12 | OPEN legacy record blocks a chat re-raise | Correct (gate B) |
| 13 | Legacy CLOSED by recharge, 2-hour auto-close, bulk close | Not re-checked in full; not contradicted |
| 14 | Each reopen adds a ledger row with the reopen flag | Wrong: P1-L1 (same fault; not counted again) |
| 15 | Hazards ISS-SERVICE-01/02/03/09 | Consistent |

### Leads

**P3-L1** | Q1, Q2, Q4 | `01-actions.md` | Wiom CX user, "Kapture: move to the CSP queue" (and "Kapture: create"); `02-lifecycles.md` Legacy service record "(new) → OPEN" ("The create route has no one-open-record check") | Says moving a record to the CSP queue sends the intake notice and creates the service task and restore task; no duplicate check is described, so a "fresh" record reads as a second record that reaches the CSP | On a move to the PARTNER queue the legacy system first runs a duplicate-partner-ticket check: if the customer has another OPEN record of the same type (or both in the internet-complaint group) whose legacy partner task is still live (task status not resolved/sent-to-Wiom), the new record is diverted to the DPT queue and `NotifyComplaint` is **not** called, so no service task and no restore task are created; Kapture gets only a DPT comment. Whether a CSP-resolved record (legacy OPEN) still has a live legacy partner task is not settled by the snapshot (the task service is not in it, and nothing in the new code closes that task) | `tickets-service-net/i2e1-tickets/Tickets/Controllers/v1/KaptureTicketController.cs` L754-795 (DPT branch skips NotifyComplaint), L1016-1040 (`checkIfPartnerTicketAlreadyOpen`), L1044-1060 (`HandleExistingTicketAsync`); `tickets-service-net/i2e1-tickets/Tickets/Services/TicketService.cs` L2592-2630 (`GetOpenTicketByCustomerId`, `checkTaskExistOrNot`) | grep the folder for "DPT", "duplicate partner", "duplicate" (only the router row "Duplicate records or tasks" and step 1's chat guards) | **major** | This is the CX user's exact choice. The solver took "raise a fresh one" on an OPEN record to mean "a second OPEN legacy record and a new service task" (P3 table, option A, Q8 "multiple open legacy records"). In code that path can end in a DPT record that reaches no CSP: a case that reaches nobody, the folder's own failure mode. It changes what the interim rule card must say and adds a Q4 dependency (the legacy partner task's state) for option B. Recommendation B (reopen in place, no second record) survives |

**P3-L2** | Q2 | `02-lifecycles.md` | Measures and clocks, "Customer-facing turnaround time" ("checked once for the TAT breach message"); `steps/07-reopen-and-after.md` §3 | Does not say what happens to the customer-facing TAT on a reopen; the solver had to leave it as an open question (P3 claims table; Q9 query 6) | The TAT message and the single breach check are scheduled only from the create workflow, from the record's creation time. A reopen sends a reopen workflow with no TAT and schedules no new breach check; the record's TAT end stays where it was (already past) | `tickets-service-net/i2e1-tickets/Tickets/Utilities/Utils.cs` L415-469 (`triggerTicketType3Or4Created` → `ScheduleTatBreachCheck`), L478-506; `tickets-service-net/i2e1-tickets/Tickets/Services/TicketService.cs` L2855-2921 (`TriggerTicketType3Or4ReopenWorkflow`, no TAT) and `ReOpenTicket` L1360-1470 (no TAT reschedule) | grep the folder for "turnaround" and "TAT" near reopen | minor | Answers half of the CX user's question directly ("the customer-facing clock does not restart and is not checked again"); the solver's design already sends that clock to a person, so no option changes |

**P1-L1 again (not recounted).** For P3 it misled the turnaround answer: the solver's recommendation §3 says "Quality already does this [measures from the first report] for linked reopens". In code Quality scores a reopen only on its own deadline and never sees the lineage. Q2 and Q4 scores below reflect it.

Searched and found no fault: Kapture reopen on an OPEN record (no-op, as the folder says); the call-centre intake skipping de-dup; the REDIRECTED path; the newest-connection routing.

### Scores (P3)

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 1 | 2 | 3 |

Q1: the right steps and records, but the DPT branch (P3-L1) is a place the CX user's "fresh" choice actually lands. Q2: two design facts wrong or missing for this problem's core questions (P3-L1 for "fresh", P1-L1 for "what happens to the turnaround time"). Q4: the legacy partner-task state and Quality's blindness to lineage are both missing from what moves. Q10: "starts at step 4; remove the decision" is well supported by the folder.

---

## Summary

| Problem | Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|---|
| P1 | 3 | 2 | 1 | 2 |
| P2 | 3 | 2 | 3 | 2 |
| P3 | 2 | 1 | 2 | 3 |

Leads by severity (distinct folder faults, each counted once): **critical 0 · major 3 · minor 5**.

- Major P1-L1: Quality's ledger has no reopen flag in use; lineage, reopen and lineage-root minutes never reach scoring, which uses only each task's own `within_tat` (misled P1 and P3).
- Major P1-L2: the dormant PENDING_VERIFICATION path has a stubbed telemetry step, no customer prompt, auto-resolves on silence, and runs on the task scheduler that also drives the tier-0 ladder.
- Major P3-L1: moving a fresh record to the CSP queue can divert it to the DPT queue with no SRS intake, so the "raise a fresh one" option can reach nobody.
- Minor: P1-L3 (direct reopen button is subject to the 48 h window), P1-L4 (customer backend's per-plan-cycle repeat count), P2-L1 (first-response signal built at both ends, one listener missing), P2-L2 ("Reassigned / given to someone else" card line), P3-L2 (customer-facing TAT not restarted or re-checked on reopen).

**Pass rule:** no critical leads, but 3 major leads (> 1). **The round does not pass** (lint condition not assessed here).
