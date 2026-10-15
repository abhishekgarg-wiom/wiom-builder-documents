# Service Task to Resolution: terminology

Status: DRAFT · As of: 2026-10-14 (revised at the 2026-10-08 snapshot) · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|
| deadline | When a service task should be resolved: intake plus its subtype's window; copied to the restore task | `sla_at`; windows `SR_SLA_<SUBTYPE>` with `_BASIS`, `RESOLUTION_SLA_STANDARD`, `RESOLUTION_SLA_INSTALLATION` |
| working hours | The clock some deadlines count on: 11:00 to 21:00 India time, every day | `WORKING`, `CALENDAR` (clock basis); `WORKING_WINDOW_OPEN`, `WORKING_WINDOW_CLOSE` |
| within turnaround time | Resolved at or before the deadline; Quality OS takes it as given | `within_tat` (signal field `within_tat`; resolution score row field `resolved_within_tat`) |
| first-response window | Time from intake to the first-response check (tier 0) | `FIRST_RESPONSE_SLA` (`P_SR_RESPONSE_WINDOW`) |
| first-response stamp | When the CSP first acted, as Support Resolution OS records it | `first_response_at` |
| hand-off window, hand-off limit | Time from an escalation to the hand-off check; reassignments allowed before the platform takes over | `ESCALATION_HANDOFF_WINDOW`; `MAX_AUTO_REASSIGNMENT_ATTEMPTS` (`P_SR_MAX_HANDOFF_COUNT`) |
| maximum escalation count | Escalations after which a deadline timer does nothing | `MAX_ESCALATION_COUNT` |
| tier 0, tier 1, tier 2 | Escalation tiers: a first-response miss; the deadline reached; a tier that hands the case to the platform (reached only through a customer denial of a task already at tier 1) | `escalation_tier` |
| intervention window | Time after a customer denial before the escalation check at the new tier: 4 hours (`code default`) | `ESCALATION_INTERVENTION_WINDOW` |
| de-duplication window | Time within which a field intake for the same connection, class and subtype returns the earlier task | `INTAKE_DEDUP_WINDOW` |
| reopen window | Time after a resolution within which a new intake for the same connection, class and subtype is a reopen | `REOPEN_LINEAGE_WINDOW` (`P_SR_REOPEN_WINDOW`) |
| reclassification window | Time after assignment within which a CSP may move a case to the platform | `RECLASSIFICATION_WINDOW` |
| TAT breach timer | Fires at the deadline for seven class and subtype pairs and sends the breach signal to Quality OS | `COMPLAINT_SLA_BREACHED`; pairs `breachCohort` |
| task scheduler | Support Resolution OS's scheduler for escalation, hand-off, verification and swap-timeout timers; on by `code default`. The same variable name also switches TAS's per-task scheduler, a different setting, off by `code default`: see `recharge-to-isp-renewal` terminology ("TAS scheduler"). TAS's restore timers do not read it; they run on the restore scheduler | `AWS_SCHEDULER_ENABLED` |
| restore scheduler | TAS's own switch for the restore task's urgent, overdue and nudge timers; on by `code default`. Not the TAS scheduler (off by `code default`) that recharge-to-isp-renewal's badges and netbox-recovery's pickup badges need: a reader of those folders meets "TAS's scheduler: off" for those tasks and "restore scheduler: on" here, and both are right | `RESTORE_SCHEDULER_ENABLED` (`aws.scheduler.restore-enabled`) |
| callback scheduler | Support Resolution OS's and Asset Custody OS's second scheduler: the TAT breach timer and the swap timers | `CALLBACK_SCHEDULER_ENABLED` |
| shadow mode | While on, an unknown title becomes the request class; while off (its `code default`), intake refuses it with a "ticket type not registered" error and writes nothing | `DIRECT_RESOLUTION_REGISTRY_SHADOW_MODE`; `UNREGISTERED_TICKET_TYPE` |
| title map, partner-category title list | The title map is Support Resolution OS's fixed list of Kapture titles and problem names that set a class and subtype; the partner-category title list is its database list of Kapture titles for the three direct-close subtypes, read after the title map | `ticket_type_registry` (the list); `WOULD_REJECT_UNREGISTERED_TICKET_TYPE` (the shadow-mode log line) |
| urgent buffer | The time before the deadline at which TAS marks a restore task urgent; read with no unit, so a bare number is milliseconds | `URGENT_BUFFER_HOURS` |
| Overdue Time Buffer | Defined in Operational Terminology §4 (v0.7): the time past the deadline before TAS marks a restore task overdue; read with no unit, so a bare number is milliseconds. Never "grace" | `OVERDUE_GRACE_HOURS` |
| nudges | TAS's 30-minute (still pending) and 15-minute (working) reminders on the card | `PENDING_ACCEPTANCE_NUDGE_30MIN`, `WORKING_NUDGE_15MIN` |
| deadline warning push | A push to the CSP 30 minutes before the deadline | `restore_sla_warning` |
| liveness check | Asset Custody OS's check that the connection pinged after a swap (it checks the connection, not the new Netbox) | `VL` (validation layer); `SWAP_VL_FIRST_CHECK_DELAY`, `SWAP_VL_PING_CADENCE`, `SWAP_VL_PING_LOOKBACK` (unused) |
| swap retries, exhaust cap | Checks missed before self-attestation unlocks; time after which the swap commits with no check | `SWAP_MAX_RETRIES`, `SWAP_EXHAUST_CAP` |
| swap timeout | Support Resolution OS's timer that only logs a swap with no outcome | `SWAP_COMPLETION_TIMEOUT` |
| chat session life | How long the chat session lives after its last update | `COMPLAINT_FLOW_SESSION_TTL_MINUTES` |
| recently-resolved window | How far back, counted from the record's last update, the chat looks for a resolved record to offer "same issue?" | `COMPLAINT_RESOLVED_TICKET_WINDOW_HOURS` |
| ping recency | How recent the Netbox's last ping must be for the chat to skip "is the Netbox on?" | `ping-recency-threshold-minutes`; `ping-mode` |
| chat version gate | The lowest customer app version that gets the chat problem flow | `VERSION_GATE_INTERNET_COMPLAINT` |
| customer-facing turnaround time | 4 hours (service type) or 24 hours (others type) shown to the customer and checked once by the legacy tickets service | `tatEndDate_Time_Stamp`; `TICKET_TAT_BREACH_CHECK` |
| IVR connection flag | The IVR service's switch: while on, or for a CSP in the test cohort, IVR PINs are shown and sent and CSP calls are bridged; off by `code default`, so other CSPs' IVR PINs read back empty and their calls go to the customer's own number | `IVR_USER_CONNECTION_ENABLED`; `ivr_csp_cohort` |
| app IVR flag | The CSP app's and the Technician App's switch for fetching an IVR PIN and asking for a masked number before a call; on by `code default` | `ivr_enable` |
| masked number flag | The customer app's switch for masked calls to the executor | `MASKED_NUMBER_ENABLED` |
| swap flag | Shows the Netbox swap entry in the restore drilldown's menu of the CSP app and the Technician App; a remote flag, off by `code default` | `netbox_swap_enabled` |
| enhanced chat | The booking service's chat pipeline that classifies free text with a language model before the problem flow; on by `code default` | `ENHANCED_CHAT_ENABLED` |
| older-work window | Cards whose last update is older than this leave the CSP app's feed for its archive: 7 days (`code default`). TAS keeps closed restore tasks in the list for 30 days (`code default`) | `gateway.feed.inline-window`; `tas.parameters.terminal-retention` |
| resolution timeliness, long-open, customer rating | The three Quality OS metrics fed by service tasks and their ratings, with their pass marks | `QU_M03_TAT_PASS_THRESHOLD`, `QU_M03_MIN_DUE_TICKETS` (also long-open's floor); `QU_M3_BREACH_HOURS`, `QU_M3_BREACH_THRESHOLD`; `QU_M4_RATING_CAP`, `QU_M4_MAX_AGE_MONTHS`, `QU_M4_MIN_RATINGS`, `CE_RATING_THRESHOLD`; domains `SERVICE_RESOLUTION`, `COMPLAINT_EXPERIENCE` |
| quality verdict, verdict days | Quality OS's verdict from the four metrics (compliant, at risk, non-compliant, in recovery), taken on the days configured for verdicts from that day's metric snapshot; a verdict other than compliant or in recovery sets the tier band to none | `CompositeSlaState`; `QU_VERDICT_PASS_COMPLIANT_MIN`, `QU_VERDICT_PASS_AT_RISK_MIN`, `QU_INSUFFICIENT_DATA_DEFAULT`; `QU_CYCLE_BOUNDARY_DAYS`; daily snapshot `daily_metric_snapshots`; tier band `tier_band` (`NONE`); Compensation OS's `BONUS_ELIGIBLE_VERDICTS` |
| metric lookback | How far back from each daily snapshot resolution timeliness and long-open count rows; configured in days, no `code default`; not the cycle's dates | `QU_M2_RESOLUTION_LOOKBACK_DAYS`, `QU_M3_BREACH_LOOKBACK_DAYS` |
| scoring exclusion list | Subtypes whose resolution score rows Quality OS marks excluded from scoring: television camera, adapter, recharge expired (`code default`) | `QU_EXCLUSION_SUBTYPES`; `excluded_from_scoring` |
| one verdict per date | Quality OS's guards that make a verdict final: one daily run per date, and one verdict per CSP per date | `evaluation_cycle_run_lock`; cycle id `DECIDER-<date>-<cspId>` |
| cycle-closed emission switch | Quality OS's switch for sending the cycle's verdict and tier band to Compensation OS; a remote flag, off by `code default` (the base config binds it with no fallback; the source value is off) | `QU_EMIT_CYCLE_CLOSED_EVENTS`; `EVALUATION_CYCLE_CLOSED` |
| one Bonus per earning period | Compensation OS ignores a cycle verdict for a CSP and earning period that already has a Bonus credit, and records every outcome as a final entitlement | `existsBonusCreditForPeriod`; `BONUS_CREDIT`; `EntitlementStatus.FINAL` |
| ping completion check | The legacy tickets service's check after a supply-down or recharge-done legacy service record resolves: once the Netbox has pinged (at resolve, then 2 and 24 hours later), it marks the Kapture status completed | `HIGH_PRIORITY_RDNI_ISD_AUTOCLOSURE`; `HighPriortiyISDRDNIPingCheckService`; Kapture dispositions "Internet Supply Down", "Recharge done but internet not working" |
| Outage check | Router outage detection's run every 15 minutes, per CSP: compares the CSP's pinging Netboxes with an earlier window and records an Outage at a drop of at least 10 Netboxes (a CSP with at most 50 in the earlier window) or at least 10% (more than 50), when the earlier window holds at least 10; the Outage ends when 90% of its Netboxes recover. All literals in the source, the `code default` | `PartnerOutageAlert` (`alertStatus`), `ImpactedDevice`; `smallPortfolioThreshold`, `smallPortfolioDropThreshold`, `pingDropThresholdPercent`, `minPingCountForComparison`, `incidentResolutionThreshold`; WhatsApp templates `OUTAGE_DETECTION`, `OUTAGE_RESOLUTION` |
| custodied carry-fee switch | See `netbox-recovery` terminology. Here: whether carry fee charges and recalls a CUSTODIED Netbox now at a home after a Wiom Hub swap | `CARRY_FEE_CUSTODIED_ENABLED` |
| free allowance | See `netbox-recovery` terminology. Here: a Netbox at a home after a Wiom Hub swap can take a slot a Netbox really in stock then lacks | `FreeAllowanceService`; age limit `CARRY_FEE_MAX_UNDEPLOYED_DAYS` |
| carry-fee cap recall, hand-back sweep, Path A | See `netbox-recovery` terminology. Here: what a Wiom Hub swap leads to for the Netbox at the home | retrieval reasons `IDLE_CARRYFEE_CAP`, `CUSTODIED_CARRYFEE_CAP` |
| helpline call flow | The IVR service's routing of a call from a customer whose install is complete: a fixed order of checks (CSP blocked, inside the install grace period of 5 days, high-pain routing, plan inactive, Netbox pinging, Outage flag, open record raised by IVR or by an agent, before or after a 240-minute follow-up time) ends at a stage; the stage picks the queue config, which by call count picks the call queue and the half-record settings. Values are literals in the IVR service's call-flow config (`code default`); any failed lookup routes the call as an unregistered caller's (ISS-SERVICE-68 (Medium)) | `InstallationCompletedCallFLow`; stages `CallFlowStatus` (`PLAN_INACTIVE`, `PING_ACTIVE`, `OUTAGE`, `IVR_TICKET`, `CALL_AFTER_TICKET_FOLLOW_UP_DURATION`, `CALL_BEFORE_TICKET_FOLLOW_UP_DURATION`, `UNREGISTERED` and the rest); `call_flow_queue_config`; `installationGracePeriodDays`, `ticketFollowUpDueTimeMin` |
| high-pain routing | The helpline call flow's check, after the install grace period and before every other branch, that sends a repeat caller to its own stage: the caller's latest record still open past the high-pain age (an environment value with no `code default`), a fifth call today, or a fifth distinct call day from the start of the day a week back (thresholds 5, `code default`; the current call is the fifth, counted against four earlier ones). It counts per calling number, in the IVR service's own call log, calls only | `HighPainQueue`; stages `HIGH_PAIN`, `OPEN_TICKET_EXCEEDS_THRESHOLD_TIME`, `HIGH_CALL_VOLUME_SAME_DAY`, `HIGH_CALL_VOLUME_LOOKBACK_PERIOD`; `highPainTicketResolveTimeInMin`, `highPainSameDayCallThreshold`, `highPainLookbackCallThreshold`, `highPainLookbackMin`; call log `customer_inbound_call_log` |
| resolution bucket | The customer backend's table from resolution hours to extra internet hours and an apology coupon | `t_ticket_resolution_bucket`, `extra_internet_in_hours` |

## 2. Business branches and actions

| Plain name | Who acts | Meaning | Identifier |
|---|---|---|---|
| internet problem (chat) | Customer | The chat intent that starts the chat session | `internetIssue` |
| plan-active gate, open-record gate, recently-resolved gate, ping gate, problem choice | Booking service | The chat's five checks, in order | steps `A`–`E`; workflows `complaint_recharge_prompt`, `complaint_open_ticket_found`, `complaint_resolved_ticket_found`, `complaint_ping_failed_ask_netbox_on`, `complaint_wiom_connected` |
| create the record | Customer, in chat | Creates the legacy service record | `complaint/createTicket`; action `complaint_ticket_type_3_or_4_created` |
| same issue (reopen) | Customer, in chat | Reopens a record resolved in the last 48 hours | `complaint/reopenTicket`; action `complaint_resolved_ticket_reopened` |
| direct reopen | Customer, in chat | A second reopen action that calls the legacy tickets service directly, with no source | action `reopenTicket`; `ReOpenTicket` |
| rate the resolution | Customer | Rates and then closes the legacy record | `Rating/RatePartner`, `CloseTicket` |
| IVR PIN trigger | Booking service, legacy tickets service | Sends the customer their IVR PIN and the contact card | `ConnectToEngineerWithPin`, `TriggerIvrPin`; workflows `ivr_pin_message`, `call_technician_card` |
| internet-down conversion | A call provider (no caller in the code read), through the IVR service | Takes a call's id, finds the call's half-record id in the IVR service's call log and re-sends it to the newer record service with the first settings of the internet-supply-down queue-data row, status open, marked eligible for full conversion. No call-flow stage routes to that row | route `ameyo/ticket/internet-down` (`processInternetSupplyDownTicket`); body call id `crtId`; queue-data row `INTERNET_SUPPLY_DOWN`; sub-status `OP`; flags `isNotSendWebhook`, `eligibleForFullConversion`; newer record service route `half-ticket` |
| intake notice | Legacy tickets service | Sends a new or reopened record to Support Resolution OS | `NotifyComplaint`, `NotifyReopenComplaint` |
| Resolve | CSP or Technician | Asks Support Resolution OS for the system check; resolves the service task whatever the result | `TRIGGER_SYSTEM_VERIFICATION` |
| system check | Support Resolution OS | The Connection Validation Service's connection check, run at Resolve, only for the no-internet subtypes | `/verification/system`; `CVS`, `connection-validation-service`, `CVS_SERVICE_URL` (the Connection Validation Service); workflow `NO_INTERNET_TICKET` |
| send to team, change the member, take back | CSP owner or Admin | Accept, name a Technician, or take the task back | `ACCEPT_TASK`, `ASSIGN_TECHNICIAN`, `RECALL_TASK` |
| start work, escalate, diagnose, customer check | CSP or Technician | TAS actions no live app sends | `START_WORK`, `ESCALATE_ISSUE`, `DIAGNOSE_FAULT`, `TRIGGER_CUSTOMER_VERIFICATION` |
| direct close | CSP or Technician | Resolves, or ends as unresolved with a reason, a task of a direct-close subtype with no check | `SUBMIT_RESOLUTION`, `SUBMIT_UNRESOLVED_RESOLUTION`; reasons `UnresolvedReasonCode` |
| direct-close subtypes | — | Television or camera, adapter, recharge expired. Here `RECHARGE_EXPIRED` is Support Resolution OS's subtype for a record titled "recharge expired"; the same name in `recharge-to-isp-renewal` is a different thing, the end of a CSP's ISP renewal window | `TV_CAMERA`, `ADAPTER`, `RECHARGE_EXPIRED` |
| first-response miss | Support Resolution OS | Tier 0 escalation | `FIRST_RESPONSE_MISSED` |
| auto-reassignment | Support Resolution OS | Takes the case off the executor with no new one named | `TASK_AUTO_REASSIGNED` |
| platform takeover | Support Resolution OS | At the hand-off limit, the platform becomes the executor (tier 2 would do the same, but nothing in the code read reaches it) | `PLATFORM_TAKEOVER_INITIATED` |
| reclassify to the platform | CSP, with evidence | Moves the case to the platform; no caller in the code read | `/reclassify`; `COMPLAINT_RECLASSIFIED_TO_PLATFORM` |
| see the quality status | CSP owner or Admin | Opens the CSP app's quality screen from the home strip: the latest daily snapshot's verdict, the failing metrics and per-metric counts | `/assurance/quality`; `QualityDrilldown`, `ImpactedConnectionsSheet`; chip `chip.quality` |
| Kapture closure | Wiom CX team, through the newer record service | Resolves the service task at the agent's closing time | `KAPTURE_TICKET_CLOSED`; actor `CC_AGENT` |
| title change | Wiom CX team, through the newer record service | Re-classifies, revives or creates a service task from a new title | `TICKET_TITLE_CHANGED` |
| duplicate check, duplicate queue | Legacy tickets service | Diverts a new record in the CSP queue when another open record of the customer has a live legacy task; no intake notice | `checkIfPartnerTicketAlreadyOpen`; queue `DPT` |
| card retirement | Support Resolution OS | Asks TAS to close a card whose service task already ended; TAS does not subscribe | `SRS_CARD_RETIREMENT_REQUESTED` |
| connection deactivated | Connection Lifecycle OS | See `recharge-to-isp-renewal` terminology. Here: makes open service tasks unresolvable | `CL_CONNECTION_DEACTIVATED`; reason `CONNECTION_INACTIVE` |
| deactivation started | Connection Lifecycle OS | See `recharge-to-isp-renewal` terminology. Here: fails a live swap before custody moves | `CL_DEACTIVATION_INITIATED` |
| start a Netbox swap, confirm the Netbox is swapped, retry the check, self-attest, leave or continue the swap, ask for help during a swap | CSP or Technician | The swap steps. "Confirm the Netbox is swapped" sends the gate check and, when it passes, the swap request, in one tap. The abandon route has no caller in either app | swap steps `S1`–`S7`; gate check `/netbox-swap`, swap request `confirm-physical`, `retry`, `self-confirm`, abandon `DELETE netbox/swap/{taskId}` |
| verified, CSP override, automatic override | Asset Custody OS | Commit reasons of a swap | `VL_VALIDATED`, `CSP_OVERRIDE`, `AUTO_OVERRIDE` |
| swap request | Support Resolution OS | Starts the swap in Asset Custody OS | `DEVICE_SWAP` |
| Wiom Hub swap (swap the Netbox) | Staff with the change-device permission (team UNKNOWN) | A Netbox swap typed into Wiom Hub's customer detail page and done by the inventory system and the Netbox remote service; it never reaches Support Resolution OS or Asset Custody OS. Only the legacy installation service reads its *device swapped* event | permission `CUSTOMER_MODULE_CHANGE_DEVICE`; route `devices/swap`; remote call `ChangeRouterDevice`; event `inventory.device.swapped` (`INVENTORY_DEVICE_SWAPPED`) |
| access changed | Customer Access Entitlement OS | See `recharge-to-isp-renewal` terminology. Here: Support Resolution OS receives it and only logs it; intake's written branches for a blocked customer (redirected) and a customer blocked by supply (the system-anomaly class with a supply-blocked subtype, platform executor) sit behind an access state fixed at enabled | `CAEO_ACCESS_STATE_CHANGED`; intake's `CaeoAccessState`; subtype `SUPPLY_BLOCKED` |
| bulk outage-compensation plan | Staff, through the customer backend | See `netbox-recovery` terminology. Here: the one route in the code read that gives a customer compensation, in free plan days for an outage; it is not tied to a legacy service record or a service task | `bulkClaimFreeTrial`; plan code `outage_free_plan` |

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|
| service task | Support Resolution OS | Defined in Operational Terminology §4. Here: the case, one per problem, with lineage for reopens | `complaints`; `ComplaintStatus` |
| assignment | Support Resolution OS | One row per executor handed the case | `complaint_tasks`; `TaskStatus` |
| service-task read routes | Support Resolution OS | One service task, a list (by connection, open only; by status; both; or all) and one assignment; no caller in the code read | `GET complaints/{complaintId}`, `GET complaints`, `GET tasks/{taskId}`; permissions `VIEW_COMPLAINT`, `LIST_COMPLAINTS`, `VIEW_TASK`; `ComplaintResponse`, `TaskResponse` |
| swap mirror | Support Resolution OS | The service task's copy of the swap state | `device_swap_state` |
| restore task | TAS | Defined in Operational Terminology §4 (v0.6), under service task: TAS's copy, the card and drilldown. Never for: the service task itself | `restore_execution_candidates`; `CandidateState` |
| restore urgency | TAS | Urgent or overdue mark on the restore task | `threshold_state` |
| system check result, customer check result | TAS | Results copied onto the restore task | `system_verification_result`, `customer_verification_result` |
| resolver | TAS | Who resolved: owner, Technician, other, or the Wiom CX team | `resolved_by_actor_type` |
| legacy service record | Legacy tickets service | The older record the customer and Kapture see | `Ticket` with type `SERVICE` or `OTHERS`, subtype `INTERNET_SUPPLY_DOWN` or `FREQUENT_DISCONNECTION`, assignee `PARTNER` |
| chat session | Booking service | The customer's chat problem flow | `ComplaintFlowSession`, `COMPLAINT_SESSION:{accountId}` |
| IVR PIN | IVR service | Defined in Operational Terminology §7.5 (v0.7). Here: six digits; one pair per restore task, the customer's and the CSP side's | `ivr_pin_registry`, `pin_status` |
| Netbox swap | Asset Custody OS | One swap of a customer's Netbox | `device_swap`; `SwapState` |
| swap check result | Asset Custody OS | The last liveness check | `last_vl_result` |
| plan-inactive notice, kit list | CSP gateway | Lines the CSP app's restore drilldown shows from a fixed map by subtype: "Customer's recharge has expired — visit anyway" for recharge expired; an adapter and a Netbox to carry for adapter. The Technician App shows neither | `planInactiveNotice` (`notice.plan_inactive`), `kitRequired` |
| celebration screen | Technician App | The two-page screen the Technician App opens on every Resolve tap | `LOTTERY_SUNSET_VIEWED` (its analytics event) |
| older work (archive) | CSP gateway | The CSP app's list of cards past the older-work window, live or closed | `/home/v2/archive` |
| class | Support Resolution OS | Service issue, installation defect, system anomaly, request; shifting stored outside the enum | `primary_class`: `SERVICE_ISSUE`, `INSTALLATION_DEFECT`, `SYSTEM_ANOMALY`, `REQUEST`, `SHIFTING` |
| subtype | Support Resolution OS | The problem within the class (no internet, slow speed and others) | `secondary_subtype` (`SecondarySubtype`) |
| executor | Support Resolution OS | Who holds the case: the connection's CSP, or the platform | `executor_type`: `CSP`, `PLATFORM`; `executor_id` |
| intake channel | Support Resolution OS | Inferred from the payload: call centre or field | `intake_channel` |
| call-centre queue, call-centre auto-close | Legacy tickets service | The Kapture queue for records the Wiom CX team holds; a record the Kapture webhook created there with Kapture status new, open or unassigned and an existing-customer disposition: the legacy tickets service closes it 2 hours later if all three still hold | queue `CC`; message `CC_TICKET_AUTO_CLOSURE` (`CheckAndScheduleCCTicketClosure`, `CCTicketAutoClosureHandler`); Kapture statuses `NE`, `OP`, `US`; disposition `Primary\|Existing` (`PRIMARY_EXISTINGCUSTOMER`) |
| verification method | Support Resolution OS | How a resolution was checked; "system verified" also labels closes with no check | `verification_method`: `SYSTEM_VERIFIED`, `CUSTOMER_CONFIRMED`, `TIMEOUT_AUTO_RESOLVED` |
| quality signal | Support Resolution OS | The resolution message Quality OS scores | `COMPLAINT_RESOLUTION_SIGNAL` |
| resolution score row | Quality OS | One row per service task, created by the quality signal or the TAT breach signal and rewritten by any later signal for the task; the rows the resolution-timeliness and long-open metrics count. A plain description until the owner names it (the code's word clashes with the wallet's Ledger, §4) | `complaint_resolution_ledger` |
| still-open-at-cycle-end correction | Support Resolution OS's message, at a health-window evaluation, naming each open task; Quality OS sets a flag on its resolution score row that no live metric reads | `COMPLAINT_STILL_OPEN_AT_CYCLE_END`; `still_open_at_48h` |
| reopen lineage | Support Resolution OS | Links a reopen to its first task and its parent | `lineage_id`, `reopen_of_complaint_id` |
| reopen count, submission count | Support Resolution OS | Per service task: the reopen count is the earlier task's plus one along the lineage, sent in the quality signal and unread by Quality OS; the submission count rises by one each time de-duplication returns the task for a new intake (field intake only) | `reopen_count`, `submission_count` |
| legacy reopen count | Legacy tickets service | Per legacy service record: how often it was reopened, with each reopen's source and time; written into a system comment that is not sent to Kapture | `extra_data` keys `reopen_count`, `reopen_source_<n>`, `reopen_timestamp_<n>` |
| Kapture status | Legacy tickets service | Kapture's own status codes, mirrored on the legacy record | `sub_status`; codes `OP`, `RS`, `CO`, `CL`, `NE`, `US`, `ROC`, `IP` |
| incident card, incident key | TAS, CSP gateway, CSP app | TAS's queue folds the cards that share an incident key into one card with an affected count: cards the CSP cannot act on fold in, the others carry the incident as context. The CSP gateway and the CSP app render it; its "Details" tap only records an analytics event. Only a task family for Outages makes such cards, and no sender creates one; nothing sets a restore task's incident key | aggregation `INCIDENT`; task family `OUTAGE`; `incident_key`; `incident_block_data`, `IncidentBlockCard` |
| service-task volume flag | Quality OS | A per-CSP, per-zone count of service tasks in a window, declared with its sender; nothing in the code read creates it | `COMPLAINT_VOLUME_ANOMALY_FLAG` (`ComplaintVolumeAnomalyFlag`) |
| carry-fee debit | Compensation OS | One day's carry-fee charge for a CSP: the day's units times the per-day rate (no `code default`), listing the Netboxes charged; sent on to Payment Settlement OS for the wallet | `CARRY_FEE_DEBIT`; `CARRY_FEE_RATE_PAISE_PER_DAY` |
| inventory system | — | The customer-side service holding Netbox stock records, warehouse returns and the Wiom Hub swap route, with its own swap audit. Not Asset Custody OS. Plain name as in `netbox-recovery`; System Terminology §8 lists warehouse inventory as out of scope, though the code read calls it (owner question) | `inventory-service`; swap audit `device_swap_audit` (`DeviceSwapAudit`) |
| newer record service | Not in the snapshot | The legacy tickets service's active successor (System Terminology §9; Support Resolution OS's code names it as the sender): sends title changes and Kapture closures to Support Resolution OS and passes IVR half-records on to Kapture. Name kept by owner ruling (2026-10-14) until it has a canonical one | `ticket-service-java` |

## 4. Words that clash

| Code word | What it means here | Write |
|---|---|---|
| `complaint` in identifiers | The service task | service task |
| `ticket` in identifiers | The legacy service record | legacy service record |
| "engineer" in `ConnectToEngineerWithPin` | The executor's contact: the CSP Admin's or owner's number, or the Technician's | executor |
| `PARTNER` assignee, `Partner` dispositions | The CSP queue; CSP-side records | CSP queue |
| `CC_AGENT` | The Wiom CX team | Wiom CX team |
| "outage" in the ping client's name | A single Netbox's last ping, not an Outage | single-Netbox ping |
| `SYSTEM_VERIFIED` | Any close, checked or not | "recorded as system verified" |
| Resolve (button) | Triggers the system check, which resolves | Resolve |
| "router" | The Netbox | Netbox |
| `RESOLVED` display state in the apps | Shown for COMPLETED and for CANCELLED | say which stored state |
| "technician card" | Carries the CSP Admin's or owner's number, not a Technician's | contact card |
| `candidate` in TAS's identifiers | TAS's record of one task | restore task |
| "support chat" in the customer app | Its support-chat icon, switched per screen by remote config, opens the pre-booking support chat on booking screens; it is not the chat where an installed customer raises an internet problem | pre-booking support chat |
| `CVS` | The Connection Validation Service (System Terminology §3; code names in §3 above, "system check") | Connection Validation Service, in full; never the abbreviation |
| "grace" in `OVERDUE_GRACE_HOURS` | The time past the deadline before TAS marks a restore task overdue; not the grace period or the access cut-off delay | Overdue Time Buffer |
| "ledger" in `complaint_resolution_ledger` | Quality OS's per-task score rows; not the wallet's Ledger (Operational Terminology §5) | resolution score row |
| "hours" in `URGENT_BUFFER_HOURS`, `OVERDUE_GRACE_HOURS` | TAS reads each as a duration with no unit, so a bare number is milliseconds, not hours | the value with its unit |

## 5. Proposed terms

| Term | Meaning | For which file | Status |
|---|---|---|---|
| Platform executor | The executor Support Resolution OS names when a case leaves the CSP (system anomaly, hand-off limit, reclassification). Who works it is UNKNOWN by owner ruling 2026-10-08 | Wiom-System-Terminology.md | Proposed 2026-10-08 |
