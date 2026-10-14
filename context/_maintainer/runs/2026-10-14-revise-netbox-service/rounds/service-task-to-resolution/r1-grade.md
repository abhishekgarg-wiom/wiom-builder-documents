# Round 1 grade: service-task-to-resolution

Grader run 2026-10-15. Rubric: `skills/product/workflow-context/RUBRIC.md`. Folder graded:
`context/04-workflow-context/service-task-to-resolution/` (core, actions, lifecycles, steps, terminology).
Ground truth: code snapshots under `~/Claude/.workflow-context-runs/2026-10-08/src/`.

Path prefixes used below (all under `src/`):
- `SRS` = `csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/`
- `TAS` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/`
- `Q` = `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/`
- `GW` = `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/`
- `CSPA` = `wiom-csp-app/`; `TECH` = `Technician-App/`; `BSJ` = `booking-service-java/src/main/java/com/wiom/`;
  `CJ` = `customer-java/src/main/java/com/wiom/`

Verdicts: **Right**, **Partly**, **False**. "Not re-opened" means the grader did not re-read code for that fact
this round; it raises no lead.

---

## P1 · Repeat fault, the customer can only ask for another short visit

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| No message tells the customer a CSP resolved; only the legacy resolve paths (Kapture) send "resolved" | Right | `SRS/application/impl/ResolutionFinalizer.java:136-149` emits the resolved event; subscribers are only TAS (`TAS` `application.yml:651`); no consumer in `tickets-service-net`, `booking-service-java`, `customer-java` (searched `COMPLAINT_RESOLVED`) | actions, Customer: Messages: read updates; core §7.10 |
| Resolve allowed from PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS | Right | `TAS/restore/domain/service/RestoreCandidateStateMachine.java:106-130` | step 4 §3 "From which states"; lifecycles Restore task |
| Connection check runs only for the two no-internet subtypes; any result resolves | Right | `SRS/application/impl/VerificationServiceImpl.java:57-60, 363-431`; `ResolutionFinalizer.java:96-104` | step 4 §3; lifecycles Service task row "system check" |
| Every close recorded "system verified", customer outcome "not required" | Right | `ResolutionFinalizer.java:100-103`; `SRS/domain/model/CustomerVerificationOutcomeResolver.java:20` | step 4 §3 Labels |
| Task-resolution route (to PENDING_VERIFICATION) has no caller; telemetry step a stub; customer prompt a log line | Right | `SRS/api/TaskController.java:21,38` (`/srs/api/tasks/{id}/resolution`); only caller of `/srs/api/tasks` is the gateway's swap client (`GW/netbox/client/SrsSwapClient.java:33`); `VerificationServiceImpl.java:136-168` | lifecycles Service task, PENDING_VERIFICATION rows; step 4 §2 "Customer verification" |
| Customer denial on the verification route sends the task to tier 2, cancelling the card and creating a platform task (folder; solver's design assumed the opposite and did not engage it) | Partly | `SRS/application/impl/ComplaintServiceImpl.java:744-783`: denial sets tier = current tier + 1 and schedules an escalation check at that tier after the intervention window. From a task never escalated past tier 0 it reaches tier 1: TAS keeps the card and returns AWAITING_VERIFICATION to IN_PROGRESS (`TAS/restore/application/impl/InboundEventProcessingServiceImpl.java:82-91`). Tier 2 (card cancelled; platform task only when the tier-2 check fires: `SRS/application/impl/EscalationServiceImpl.java:183-273`) needs a task already at tier 1 | lifecycles Service task, PENDING_VERIFICATION → ESCALATED row |
| Diagnose, start work, customer check not sent by any live app; four Netbox fault codes, none for wiring | Right (codes and states); app side not re-opened | `TAS/restore/domain/model/DiagnosisFaultCode.java:3-8`; `RestoreCandidateStateMachine.java:136` (IN_PROGRESS only) | step 3 §3 "Not live in the apps" |
| Swap flag off by `code default`; Asset Custody OS callback scheduler off by `code default` | Right | `CSPA/core/data/.../featureflags/SwapFeatureFlag.kt:29-30`; `csp-asset-custody-service/src/main/resources/application.yml:277` | step 6 §1, §3 |
| Wiom Hub swap moves no custody | Not re-opened | — | step 6 §1; ISS-SERVICE-65 |
| Reclassification to the platform has no caller | Right | `TaskController.java` `/reclassify`; no caller of `/srs/api/tasks/*/reclassify` in the snapshot | lifecycles Service task |
| Reopen: new task linked inside 48 hours (same connection, class and subtype); own deadline; Quality OS ignores reopen flag and lineage | Right | `ComplaintServiceImpl.java:227-249, 879-894` (window 48 h, `SupportResolutionParameters.java:98`); deadline from the reopen's own classification `ComplaintServiceImpl.java:366-369, 434`; `Q/application/impl/InboundEventProcessingServiceImpl.java:124-159` writes the row without lineage or reopen fields | lifecycles Measures and clocks; step 7 §3 |
| Booking "same issue?" gate counts from last update; legacy reopen 48 hours from resolution | Not re-opened (booking window default 48 h confirmed: `booking-service-java/src/main/resources/application.yml:291`) | — | lifecycles Chat session C → C_ASK_SAME; ISS-SERVICE-63 |
| "Still facing the issue" reopens nothing | Not re-opened | — | actions Customer; ISS-SERVICE-59 |
| CSP resolve leaves the legacy record OPEN; a new chat report hits the open-record gate and creates nothing | Right | no consumer of the resolved event outside TAS (above); `BSJ/service/complaint/impl/ComplaintGateOrchestrationService.java:151-190` (gate B: OPEN internet record → message, IVR PIN trigger, session killed) | step 7 §2; step 1 §2 |
| Earlier-problems block in the restore drilldown is always empty | Right | `CSPA/feature/home/.../restore/RestoreDrilldownContent.kt:299-300` renders `pastIssues` only when non-empty; `TECH/core/network/.../RestoreApiService.kt:77`; the gateway has no `past_issues` field anywhere (searched `past_issues`, `pastIssues`, `PastIssue` in `GW`) | lifecycles Restore task intro |
| Technician App Resolve promises ₹20 per task; nothing pays it | Right (screen); payout absence not re-searched | `TECH/core/common/.../composables/LotterySunsetScreen.kt:123-224` | actions Technician: Resolve; ISS-SERVICE-48 |
| Only repeat-fault count in code is the customer backend's per-plan-cycle count | Right (count exists and is used for buckets) | `CJ/service/impl/TicketService.java` `processTicketBenefits` (plan-cycle ticket count, scenario 1 or 2; extension commented out) | step 7 §3, §5 |
| Tier 0 fires on any unresolved task at the first-response window and cancels the card; first response never leaves TAS | Right | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:210-231` publishes the first-response event; `TAS/restore/infrastructure/messaging/EventSender.java` has no listener for it; SRS subscribes and skips tier 0 on it (`SRS/application/impl/EscalationServiceImpl.java:108-118`); tier 0 and auto-reassign `:98-176, 415-450`; TAS cancels with no replacement `TAS/restore/application/impl/InboundEventProcessingServiceImpl.java:231-267`; window 4 h `SupportResolutionParameters.java:101` | step 5 §3; step 3 §3 |
| PAUSED connection becomes a restore task for the same CSP, unlinked to the ISP renewal task | Right (this side: access hard-coded ENABLED, latest connection) | `ComplaintServiceImpl.java:324-325`; one side read (the pause itself lives in recharge-to-isp-renewal) | core §8; step 2 §3 |
| Apology hours never applied | Right | `CJ/service/impl/TicketService.java` `processTicketBenefits`: `extendPlanIfEligible` commented out | step 7 §3; ISS-SERVICE-23 |
| Turnaround flag and quality signal feed resolution timeliness and long-open; verdict sets bonus eligibility | Partly: see lead P3-L1 (long-open also counts every UNRESOLVABLE row) and P3-L2 (the verdict also zeroes the tier band) | `Q/infrastructure/persistence/ComplaintResolutionLedgerRepository.java:59-109` | core §7.7; lifecycles Measures and clocks |
| No outage gate; system-anomaly class has no sender | Not re-opened | — | core §8 `outage-flow`; step 2 §2 |
| Exiting CSP gets no restore task | Not re-opened | — | step 2 §2; ISS-SERVICE-64 |
| "Connection deactivated during the watch: Service task → UNRESOLVABLE as today" (Q8 edge case, treated as neutral) | Partly: the move is right, but the row it leaves counts as a long-open breach against the CSP (P3-L1) | `SRS/application/impl/InboundEventProcessingServiceImpl.java:150-207` | lifecycles Connection; Service task UNRESOLVABLE row |

Solver faults (do not count): the recommendation's "a no from the customer … returns the same task to ESCALATED"
did not engage the folder's PENDING_VERIFICATION → ESCALATED row, which (wrongly, see P1-L1) said it reaches tier 2
and cancels the card; the code is in fact closer to the solver's design than the folder suggested.

### Leads

**P1-L1** | Q4 | `02-lifecycles.md` | Service task: ASSIGNED, ESCALATED → PENDING_VERIFICATION → ESCALATED row ("Customer denies … would reach tier 2, the only path to tier 2 | Tier 2 would cancel the restore task and create a platform assignment"); also `steps/05-escalation.md` §2 Business branches "Tier 2" | Says a denial reaches tier 2, cancels the card and creates a platform assignment | A denial raises the tier by one and schedules the next escalation check after the intervention window (4 h, code default). From a task at tier 0 (any task not yet past its deadline) it reaches tier 1: the CSP keeps the card, and a card in AWAITING_VERIFICATION returns to IN_PROGRESS. Only a task already at tier 1 goes to tier 2, where TAS cancels the card; the platform task is created only when the tier-2 escalation check fires later, below the maximum escalation count | `SRS/application/impl/ComplaintServiceImpl.java:744-783` (sender); `TAS/restore/application/impl/InboundEventProcessingServiceImpl.java:82-91` (receiver: tier ≥ 2 cancels, AWAITING_VERIFICATION returns to IN_PROGRESS, else bump); `SRS/application/impl/EscalationServiceImpl.java:183-273` (tier-2 check creates the platform task). Both sides read | Read the whole verification-response method and TAS's escalation handler | minor | Same recommendation (options 1 and 2 for repeats); partly built already: the existing deny path keeps a repeat with its CSP rather than sending it to the platform. Precedent missed.

No other folder fault for P1 beyond the shared lead P3-L1 (raised once, under P3).

---
## P2 · A CSP with more service work than hands, guessing which house comes first

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| The feed card's line reads "Send to team", "Fix the issue by …" or overdue; the drilldown shows the deadline | Partly | The label keys hold "Fix the issue • by {time}" and "Fix the issue soon • {remaining} remaining" (`CSPA/app/src/main/assets/restore_labels_v1.0_hi_en.json:530-570`), but the gateway sends no `deadline_at` on a restore feed card: only pickup and recharge cards carry one (`GW/feed/service/HomeFeedService.java:632-637`). The app fills `{time}`/`{remaining}` only from a deadline it cached earlier from that task's drilldown (`CSPA/core/data/.../repository/CachingTaskRepository.kt:380`); with none it cuts the line to "Fix the issue" / "Fix the issue soon" (`CSPA/feature/home/.../ui/feed/TaskCard.kt:556-574`). The drilldown carries the deadline (`GW/home/dto/response/TaskDetailResponse.java:24`) | actions, CSP owner: open the restore task |
| The folder records no ordering of the feed (solver: UNKNOWN) | Folder silent (not marked UNKNOWN): see P2-L1. Code: the feed is ordered by most-recent attention only, across every task family | `TAS/aggregation/service/AggregationEngine.java:24-55` V2_SORT (`latest_attention_at` DESC "and nothing else"); `GW/feed/service/HomeFeedService.java:392-425` (sort_index = TAS queue order); `CSPA/feature/home/.../ui/FeedOrder.kt:64-80` | — (searched "order", "sort" in every folder file) |
| No earnings or quality impact shown; screen loads once and does not refresh | Not re-opened | — | actions, CSP owner: open the restore task |
| Older-work window 7 days; a stale card is still owed | Right | `csp-gateway-service/src/main/resources/application.yml:360` (`inline-window: 7d`); `HomeFeedService.java:367-381` | actions, CSP owner: see older work |
| Technician App's countdown text arrives empty | Right as the folder states it; the solver's "the deadline is … missing for the Technician" is a misread (solver fault): the Technician drilldown shows "Fix by {time}" from the deadline and a separate countdown that can be empty | `TECH/feature/home/.../restore/RestoreDrilldownScreen.kt:502-524` | actions, Technician: open the restore task |
| URGENT at deadline less 1 h, OVERDUE at deadline plus 0 (`code default`); unitless durations; nothing writes NORMAL again | Right | `TAS/restore/infrastructure/config/EsRestoreParameters.java:26-27`; `csp-tas-service/src/main/resources/application.yml:680-681` (bound, no fallback); `RestoreCandidateServiceImpl.java:446-509` | step 3 §3; lifecycles Restore urgency |
| Deadline warning push 30 minutes before | Right | `csp-notification-service/.../slawarning/RestoreSlaWarningScheduler.java:23,43` | lifecycles clocks table |
| Deadline set at classification, in the request that assigns the CSP; per-subtype window and clock basis; working hours 11:00–21:00 | Right | `ComplaintServiceImpl.java:366-369, 427-434`; `csp-support-resolution-service/src/main/resources/application.yml:155-184, 231-232`; `SupportResolutionParameters.java:119-123` | step 2 §2; lifecycles Measures and clocks |
| Resolution timeliness passes at 80% with at least 10 due; long-open passes at 2 or fewer over 48 h from classification | Right (long-open also needs at least 10 tickets in the window to be judged, `Q/application/impl/DailyMetricSnapshotServiceImpl.java` `applyNewM3Ce`; not design-changing) | `csp-quality-service/src/main/resources/application.yml:195, 203, 239, 241` | lifecycles Measures and clocks |
| Open tasks have no score row under the code default (callback scheduler off) | Right for open tasks; but an ended UNRESOLVABLE task does count (P3-L1) | `csp-support-resolution-service/src/main/resources/application.yml` `callback-enabled: ${CALLBACK_SCHEDULER_ENABLED:false}`; `ComplaintResolutionLedgerRepository.java:59-73` | lifecycles Measures and clocks; step 5 §3 Money |
| First response never leaves TAS; both ends built, only TAS's listener missing | Right | `RestoreCandidateServiceImpl.java:210-231`; `TAS/restore/infrastructure/messaging/EventSender.java` (no listener for `EsRestoreFirstResponseRecorded`); SRS subscription `csp-support-resolution-service/src/main/resources/application.yml:128-129`, handler `SRS/api/InboundEventController.java:181`, skip `EscalationServiceImpl.java:108-118` | step 3 §3 |
| Tier 0 at 4 h (`code default`) escalates and cancels the card with no replacement | Right | `EscalationServiceImpl.java:98-176, 415-450`; `TaskAutoReassignedEvent` with no new executor; `TAS/restore/application/impl/InboundEventProcessingServiceImpl.java:231-267` | step 5 §3; lifecycles Service task ASSIGNED → ESCALATED |
| Cancelled card reads as resolved; no push for escalation, breach, reassignment or cancellation | Right | `CSPA/feature/home/.../restore/RestoreModels.kt:36` (CANCELLED → RESOLVED banner); notification service subscribes to no escalation or cancellation event (`csp-notification-service/src/main/resources/application.yml:77-135`) | actions, CSP owner; ISS-SERVICE-18, ISS-SERVICE-20 |
| No outage gate; PAUSED connection arrives as a restore task; chat create route has no one-open-record check; call-centre intake not de-duplicated | Right (de-duplication and access); outage gate and legacy create route not re-opened | `ComplaintServiceImpl.java:213-216, 324-325` | core §8; lifecycles Legacy service record; step 2 §3 |
| Delegation, urgency marks and unread counts shared with other task families | Right | `TAS/aggregation/service/QueueService.java` builds one queue across families | core §8 |
| Exiting CSP gets no restore task; direct-close subtypes excluded from scoring | Right (exclusion); exit list not re-opened | `csp-quality-service/src/main/resources/application.yml:249`; `Q/application/impl/InboundEventProcessingServiceImpl.java:166-171` | step 2 §2; step 4 §3 |

Solver faults (do not count): the recommendation says first-response wiring makes tier 0 fire "only on tasks
nobody has touched" and the work stays "on his list", with tier 1 merely escalating a touched task. The folder
states that the hand-off after tier 1 (deadline plus the 2-hour hand-off window) runs the same auto-reassignment and
cancels the card (step 5 §3 "Auto-reassignment"; lifecycles ESCALATED → ASSIGNED rows), which the code confirms
(`EscalationServiceImpl.java:280-346`). The recommendation therefore still lets a late card vanish two hours after its
deadline; the folder was right.

### Leads

**P2-L1** | Q1, Q2 | `01-actions.md` | CSP owner: open the restore task and see older work (the Technician feed order was not read); nothing in core §7.10 or step 3 | Says nothing about the order of the home feed (searched "order" and "sort" in every folder file) | The feed is a single queue across all task families, ordered by most-recent attention and nothing else; every bump (accept, naming, urgent and overdue marks, nudges, escalation unread bumps, completion) moves a card to the top. The overdue banner's card list, by contrast, is ordered by deadline | `TAS/aggregation/service/AggregationEngine.java:24-55` (`V2_SORT = BY_RECENCY`), `TAS/aggregation/service/QueueService.java:195-204` (`computeOverdueTaskIds` sorted by deadline); `GW/feed/service/HomeFeedService.java:392-425` (sort_index carries TAS's order); `CSPA/feature/home/.../ui/FeedOrder.kt:64-80` (app renders it). Both sides read | Read the queue aggregation, the gateway emit loop and the app's feed builder | minor | Same option (order restore work by deadline, show time left); precedent missed: the overdue banner list already orders by deadline, and Q4 would name that the sort key is one shared across every task family's feed.

**P2-L2** | Q2 | `01-actions.md` | CSP owner: open the restore task, "The feed card's line reads 'Send to team', 'Fix the issue by …' or overdue" | Says the card shows the fix-by time | The restore feed card carries no deadline from the gateway; the app shows the time only if it cached the deadline from an earlier drilldown open on that phone, else "Fix the issue" (and "Fix the issue soon" with no time left in the last hour) | `GW/feed/service/HomeFeedService.java:632-637` (sender: `deadline_at` only for pickup and recharge); `CSPA/feature/home/.../ui/feed/TaskCard.kt:556-574` and `CSPA/core/data/.../repository/CachingTaskRepository.kt:380` (receiver). Both sides read | Read the card builder in the gateway and the app's line renderer | minor | Same option 1; the CSP's "the list looks the same for every one" is closer to true than the solver allowed, and the build adds a gateway field.

---
