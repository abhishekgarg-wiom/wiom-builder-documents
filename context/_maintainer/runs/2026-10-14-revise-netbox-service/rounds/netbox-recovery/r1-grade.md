# Round 1 grade: netbox-recovery

Grader, round 1, 2026-10-15. Problems N1 to N3 (`r1-problems.md`), answered as P1 to P3 (`r1-answers.md`).
Folder read: `00-core.md`, `01-actions.md`, `02-lifecycles.md`, steps 01, 02, 03, 06, 07, 08 in full;
terminology by search. Ground truth: the snapshots under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`.

Code paths below are relative to that `src/` root, with these short forms:

| Short form | Path |
|---|---|
| `TAS/` | `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/` |
| `ACO/` | `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/` |
| `COMP/` | `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/` |
| `PSO/` | `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/` |
| `GW/` | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/` |
| `AUTH/` | `csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/` |
| `CSPAPP/` | `wiom-csp-app/` |
| `TECH/` | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/` |
| `HUB/` | `wiom-hub/src/` |
| `CPS/` | `customer-profile-service/` |
| `CJ/` | `customer-java/` |

Every fact was re-read in the code by this grader; no helper-agent claim is used.

---

## P1. Technician can't get the Netbox (refusal, "already taken", "broken")

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Technician App has no way to give a pickup up; the report-unable dialog never opens | Right | `TECH/NetboxDrilldownScreen.kt:250` (`showReportUnableDialog` is only ever set `false`), `:276-286` (the dialog), `:671-695` (`S03Body`/`S04Body`, which hold the only `ReportUnableLink`, are never called) | 01-actions Technician "open a named pickup"; lifecycles Pickup task row PENDING_PICKUP, IN_PROGRESS → CANCELLED; step 03 §2 business branches |
| 2 | CSP app hides report unable on a pickup named to a member and on an overdue in-progress one | Right | `CSPAPP/feature/home/.../ui/TaskDrilldownScreen.kt:449-450` (shown only for display state PENDING_PICKUP or IN_PROGRESS); `GW/home/service/NbrecStateSynthesizer.java:36-50` (TEAM_MEMBER → DELEGATED_*; self + OVERDUE badge → PICKUP_OVERDUE) | 01-actions CSP owner "report unable", Offered when |
| 3 | Report unable: task → CANCELLED, custody CUSTOMER_RECOVERY_PENDING → LOST at once, ₹200 Path B on the recorded holder whatever the reason | Right | Sender `TAS/application/impl/CandidateCommandServiceImpl.java:148-186` (publishes cancelled, reason CSP_REPORTED_UNABLE; the reason code is only logged); receiver `ACO/application/impl/InboundEventProcessingServiceImpl.java:784-852` (CRP → LOST, lost reason NOT_RECOVERED_FROM_CUSTOMER, event `cspId` = `entity.getCspId()`, the holder); `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1133-1210` (flat `deviceNonrecoveryChargePaise`, 20000 default) | lifecycles Pickup task and Netbox custody rows; step 03 §3 "Who pays the charge"; core §7.7 |
| 4 | The sheet says Wiom will handle it; no Wiom team takes over; Wiom Ops never sees the reason | Right (and understated: see lead P1-L1) | `CSPAPP/app/src/main/assets/netbox_recovery_labels_hi_en.json:218-221`; TAS stores only the free text as `cancellationNote` (`CandidateCommandServiceImpl.java:165`), the reason code goes to a log line only (`:172-173`) and is not in the event | 01-actions CSP owner "report unable" |
| 5 | Wiom Hub's pickups list has no report-unable reason, no queue, no reassign or take-over tool | Right | `HUB/api/csp-gateway-service.ts:452-463` (row fields), `HUB/containers/csp-asset/netbox-pickup-tickets/*` (approve, reject, Raise Ticket only) | 01-actions Wiom Ops "browse pickups" |
| 6 | Nothing escalates at the deadline; badge timers need TAS's scheduler flag, off by code default | Right | `csp-tas-service/src/main/resources/application.yml:535-536` (`AWS_SCHEDULER_ENABLED:false`); `csp-tas-service/.../install/infrastructure/scheduling/EventBridgeTaskScheduler.java:49-53` | core §7.3; step 02 §2 "Let it sit", §3 "Two clocks" |
| 7 | The loss sweep is global, on Asset Custody OS's flag (on by code default), and moves every Netbox past the deadline to LOST with Path B | Right | `ACO/application/impl/CustodyStateServiceImpl.java:1928-1969` (`findCustomerRecoveryPendingBefore(cutoff)`, all of them); `csp-asset-custody-service/src/main/resources/application.yml:271-272` | core §7.3; step 02 §3 "Blocked pickup"; step 06 §4 |
| 8 | No money record names a member; lateness touches no quality or allocation record (`inferred`) | Right as far as read | COMP liability event carries `cspId` only (`CompensationEventProcessingServiceImpl.java:1193-1210`); no subscriber to pickup events besides ACO and the notification service in repo config | core §2; step 02 §5 |
| 9 | The updates list names the current assignee, not who acted; pickup-list rows never say who it is named to | Right for the home pickup list | `TAS/application/impl/NbrecTimelineQueryServiceImpl.java:148-152` (actor = current `assignedMemberId`). The Netbox tab's recovery list (`CSPAPP/feature/netbox/.../RecoveryListScreen.kt:186-188`) shows the member name only when the customer name is empty; not a design point | 01-actions CSP owner "open the pickup", "open the pickup list" |
| 10 | A Wiom Hub change-device swap never tells Asset Custody OS, so a later pickup names the removed Netbox | Right | `inventory-service/src/main/java/com/wiom/inventory/application/services/DeviceSwapService.java:37-90` (publishes `device-swapped`); consumers of that event in the snapshot are `customer-java` and the legacy `installation` only; no `csp-os-yaml` service subscribes | step 01 §5; 01-actions Wiom Hub user "change the customer's Netbox" |
| 11 | A deactivation start fails a live app swap and sends the old Netbox into recovery | Right | `ACO/application/impl/InboundEventProcessingServiceImpl.java:56-60` then `:66-79` | step 01 §6 (ISS-SERVICE-42); lifecycles DEPLOYED → CUSTOMER_RECOVERY_PENDING |
| 12 | Accept a self-drop → RETRIEVAL_PENDING and leaves the pickup task open until a warehouse return | Right | `GW/netbox/service/NetboxFacadeService.java:1619-1629` → `ACO/application/impl/CustodyStateServiceImpl.java:1014-1067` (CRP → IDLE → RETRIEVAL_PENDING, emits no recovery confirmation); TAS ignores those custody moves: `TAS/application/impl/InboundEventProcessingServiceImpl.java:176-196`, closes only on RETURNED (`:203-230`) | lifecycles CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → RETRIEVAL_PENDING; 01-actions "accept a self-drop" |
| 13 | The legacy pickup chain's live state and who collects returns are UNKNOWN | Not a gap (correctly UNKNOWN) | — | core §9; step 08 §7 |
| 14 | The customer is never told whether a CSP is coming; the refund is released only by a legacy close with resolution picked | Right (release: see P3) | No customer-side subscriber to `ES_NBREC_CANDIDATE_CREATED` in repo config: `csp-notification-service/src/main/resources/application.yml:80,225` (CSP roles only) | core §7.10, §7.11; 01-actions Customer; step 07 §1 |
| 15 | The task's CSP comes from the connection and is never compared with the holder | Right | `ACO/application/impl/InboundEventProcessingServiceImpl.java:106-112` (`DeviceEnteredCustomerRecovery` uses `event.cspId()`, the connection's CSP) against `entity.getCspId()` used for charges (`:824-835`) | step 01 §3 "Which CSP"; ISS-NBREC-254 |
| 16 | TAS checks only a path CSP id; the named-permission check does nothing; any member can act on another's pickup | Right | `GW/home/controller/NbrecController.java:184-188` (path id wins); `AUTH/PermissionAspect.java:38-66` (Permit call commented out; any parseable token passes); `TAS/domain/service/CandidateGuards.java` member-aware overload has no caller | step 02 §3 "Who may act", §6 |
| 17 | The Blocked pickup correction reopens a LOST Netbox without reversing the charge | Right | `ACO/application/impl/BlockedPickupCorrectionServiceImpl.java:56-150` (no reversal request; compare `restoreDeviceToDeployed` in `InboundEventProcessingServiceImpl.java:877-905`, which does request one) | step 02 §6; step 06 §6 |
| 18 | The pickup task has no state between open and recovered, cancelled or failed | Right | `TAS/domain/model/CandidateState.java` | lifecycles Pickup task |

Claims-table and Q-section facts that also came from the folder: "waiting costs nothing unless the timed loss runs,
and the timed loss charges the same Path B" (Right, `CustodyStateServiceImpl.java:1928-1969` with the COMP handler);
"a refused outcome left in CUSTOMER_RECOVERY_PENDING would still be swept to LOST" (Right, same sweep); "the five
ways the task can name a Netbox not at the home" (each of (1) to (3) Right as above; (4) UNKNOWN; (5) ISS-INSTALL-07
is address-to-install's fact and that folder holds it).

### Leads

**P1-L1**

`Q2 | 01-actions.md | CSP owner, "CSP app: report unable", "Where that differs from the truth" (and step 03 §3 "Who pays the charge") | Says "Wiom Ops never sees the reason" and "the reason chosen does not change the charge"; does not say the chosen reason is never stored | TAS writes only the free text ("other") to the task as its cancellation note; the reason code (CUSTOMER_REFUSED and the other four) goes to one log line and into no column and no event, so no record anywhere holds which of the five reasons was chosen | Sender TAS/application/impl/CandidateCommandServiceImpl.java:160-178 (setCancellationNote(reasonText); log.info(... reason_code); EsNbrecCandidateCancelled carries cancellationReason=CSP_REPORTED_UNABLE and the note only); receiver ACO/application/impl/InboundEventProcessingServiceImpl.java:784-852 (reads cancellationReason only) | Searched the folder for "reason code", "cancellation note", "reason text", "five reasons", "stored" | minor | Same recommendation (Option C). The solver's data query 1 ("report unable by the five reasons, by month") cannot be run from stored data, so the evidence for the overturning assumption must come from elsewhere.`

No other folder fault found for P1. The solver's facts on the hazards (ISS-NBREC-18, -19, -63, -254, -11, ISS-SERVICE-65,
-42) hold in code.

---

## P2. CSP owner's unexplained Netbox deductions

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Path A: age-band price, wallet first, rest as loss excess; Path B: flat ₹200 from the Security Deposit, all or nothing; A never touches the deposit, B never the wallet | Right | `PSO/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:428-515` (CUSTODY_LOSS: wallet, then LOSS_EXCESS), `:517-610` (CUSTOMER_NONRECOVERY: SD only, held PENDING when short) | step 06 §3 "Collection", "Path A price", "Path B price"; core §7.8 |
| 2 | Not recovered from customer prices Path B; hand-back timeout, Wiom Ops loss and CSP custody loss price Path A | Right | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1153-1190` (NOT_RECOVERED_FROM_CUSTOMER flat; every other reason age-band, none if the type is unknown) | terminology; step 06 §1 |
| 3 | One deduction push per path per run; the breakdown lists Netbox identifier and amount, with no pickup task, loss reason or date | Right | `PSO/.../api/dto/DeductionBreakdownResponse.java` (`Item` = `netbox_id`, amount only); `ReconciliationServiceImpl.java:650-665` (one DEVICE_LOSS_SETTLEMENT_EXECUTED per category per cycle) | 01-actions CSP owner "open a deduction breakdown", "check the wallet and dues" |
| 4 | The daily deduction notice is behind a remote flag, off by code default; its carry-fee line is the app's projection | Right | `CSPAPP/core/data/src/main/java/com/wiom/csp/core/data/featureflags/DeductionEducationFlag.kt:12-38` (`deduction_education_show` default false; ₹2/day default); `CSPAPP/core/data/.../netbox/DeductionNoticeGate.kt:85-112, 132-155` | 01-actions "see the daily deduction notice" |
| 5 | Netbox-tab money lines show only when the server allows pending deductions; the upcoming-charge list shows only dues collecting on the next date | Right | `DeductionNoticeGate.kt:91-99` (`carry_fee_pending_visible`); `PSO/.../application/impl/LiabilityServiceImpl.java:200-230` (PENDING cohort filtered to the next cadence date) | 01-actions "open the Netbox tab", "check the wallet and dues" |
| 6 | A Path B loss shows on the Netbox detail as "marked lost" with no amount, date or Security Deposit wording | Right for the Netbox detail (but see lead P2-L1 for the list that does say "security deposit") | `GW/netbox/dto/response/DeviceDetailResponse.java:97-101` (lost_reason passed verbatim, NOT_RECOVERED_FROM_CUSTOMER); `CSPAPP/feature/netbox/.../ui/NetBoxStateBanner.kt:55, 322-366` (SD variant only for `PICKUP_FAILED`) | 01-actions "open a Netbox's detail"; ISS-NBREC-264 |
| 7 | Charges go to the recorded holder, which can differ from the task's CSP; the split's source is `inferred` | Right (see P1 #15) | as P1 #15 | step 01 §3 |
| 8 | Any CSP can run report unable on another's pickup | Right (see P1 #16) | as P1 #16 | step 03 §6; step 06 §6 |
| 9 | After a scan the Netbox lands in the holder's stock with its carry fee, while the payout goes to the confirming CSP | Right | `ACO/application/impl/InboundEventProcessingServiceImpl.java:911-989` (holder unchanged; carry fee opened on the entity; event carries the caller's `cspId`); `COMP/.../CompensationEventProcessingServiceImpl.java:1006-1050` (pays `event.cspId()`) | step 03 §3 "Who holds it after a scan" |
| 10 | A Wiom Hub swap leaves custody showing the old Netbox deployed and the new one in the CSP's stock | Right (see P1 #10); carry fee on the new one is service-task-to-resolution's fact | as P1 #10 | sibling step 06 §2, §3 |
| 11 | A CSP return, accepted self-drop or cap recall makes RETRIEVAL_PENDING; nothing schedules a collector; the hand-back sweep reads state and start date alone and prices Path A | Right | `ACO/application/impl/CustodyStateServiceImpl.java:627-664` (`findByStatusAndRetrievalStartDateBefore`); DEVICE_RETURN_REQUESTED has no code subscriber in the snapshot; `GW/netbox/service/NetboxFacadeService.java:1262-1281` (return calls ACO only) | step 08 §2, §3; 01-actions "return this Netbox" |
| 12 | A failed inventory → bridge → custody hand-off is logged and dropped | Right | `csp-bridge-service/.../infrastructure/rabbitmq/InventoryDeviceReturnedConsumer.java:32-44` | step 08 §6 (ISS-NBREC-79) |
| 13 | A warehouse return reverses no loss charge | Right | `ACO/application/impl/CustodyStateServiceImpl.java:327-470` (no reversal request from LOST or WRITTEN_OFF) | core §7.8; step 08 §3, §4 |
| 14 | The return date shown is 7 days after hand-back start (gateway code default) | Right | `csp-gateway-service/src/main/resources/application.yml:291` | 01-actions "return this Netbox"; step 08 §4 |
| 15 | Carry fee charges each charge date to the cap, then recalls the Netbox into hand-back | Right | `ACO/application/impl/CustodyStateServiceImpl.java:1985-2045` `recallUndeployedDevice` (cap check, then RETRIEVAL_PENDING as SYSTEM) | lifecycles Carry fee; step 08 §2 |
| 16 | Nothing writes DISPUTED_PENDING_REVIEW; nothing moves a due out of MANUAL_REVIEW_REQUIRED; no alert | Right | `PSO/.../application/impl/InboundEventProcessingServiceImpl.java:1104-1140, 1208-1250, 1285-1295` (only writers set MANUAL_REVIEW_REQUIRED; no reader moves it) | lifecycles CSP due; step 06 §3 |
| 17 | The custody scan of a LOST Netbox reverses at once with no Wiom check and picks the newest due for the Netbox, any CSP or kind | Right | Sender `ACO/application/impl/CustodyStateServiceImpl.java:1581-1641` (`confirmLost`, emits DeviceCustodyReconfirmed); receiver `PSO/.../InboundEventProcessingServiceImpl.java:1080-1155` (`findByDeviceIdAndStatusIn(device, PENDING/SETTLED)`, max `createdAt`) | 01-actions "custody scan"; lifecycles CSP due; ISS-NBREC-16, -87 |
| 18 | After a hand-back timeout the CSP hears nothing until the deduction posts | Right | `csp-notification-service/src/main/resources/application.yml:50-175` (no subscription to the loss itself; DEVICE_LOSS_SETTLEMENT_EXECUTED is the first) | step 08 §2 |
| 19 | A loss due is dated to the first collection date after its cool-off and collected only in a run | Right | `PSO/.../InboundEventProcessingServiceImpl.java:976-1018` | lifecycles CSP due; step 06 §3 |
| 20 | Exit releases the deposit without netting open dues | Right | `PSO/.../InboundEventProcessingServiceImpl.java:333-360` (S5: current ledger balance refunded) | step 06 §3 "Exit"; ISS-NBREC-52 |

Claims-table facts: "the deduction breakdown is reached only from the push" (Right for that screen; the cohort lists in
lead P2-L1 are a second way in), "a Path A loss shows its deduction date and amount on the detail while pending"
(Right, `NetBoxStateBanner.kt:348-366`), "the scan route refunds the newest due, any CSP or kind" (Right, #17).

### Leads

**P2-L1**

`Q1, Q10 | 01-actions.md | CSP owner, "CSP app: open the Netbox tab" (and "open a Netbox's detail", "Where that differs from the truth") | Says the missing-Netbox and Netbox-pickup cards each open "a list that leads to each Netbox's detail"; says a CSP charged ₹200 from its Security Deposit "reads a wallet loss still pending". Does not say what those lists show | Each card opens a two-tab cohort screen built from the CSP's own dues, split by path (CUSTODY_LOSS = Path A, CUSTOMER_NONRECOVERY = Path B): a "Deduction upcoming - n" tab listing every Netbox whose due collects on the next collection date, each with its amount, under a header "{amt} will be deducted on {date}"; and a "Deducted - n" tab listing every Netbox already charged. The Path B screen's copy says "Collect these from the customer now so no money is deducted" and "Find and scan them to get the deducted security deposit back". So a per-Netbox, per-path, pre-collection list with a date and the stopping action exists today; what it lacks is the cause, the pickup and a per-row date. The due itself already stores loss_detected_at and loss_category | Both sides read: PSO/io/wiom/csp/payment_settlement/application/impl/LiabilityServiceImpl.java:200-245 and api/dto/DuesGroupResponse.java; GW/netbox/service/NetboxFacadeService.java:1646-1810 (getMissingCohorts, getPickupCohorts, buildTab, buildHeader); CSPAPP/feature/netbox/.../navigation/NetBoxNavGraph.kt:132-150, viewmodel/NetBoxViewModel.kt:340, 437; copy CSPAPP/app/src/main/assets/netbox_labels_v1.2_hi_en.json:742-822; due fields PSO/.../infrastructure/persistence/RecoverableDueEntity.java:76-145 | Searched the folder for "cohort", "Deducted", "upcoming", "about to be deducted", "security deposit back", "loss_detected" | minor (precedent missed) | Same recommendation (Option C), but cheaper and more precise: extend the existing cohort rows with cause, pickup and loss date rather than build a new pre-collection notice; and the claim "Path B reads as a pending wallet loss" holds for the Netbox detail only, not for the cohort list.`

No other folder fault found for P2. Every fact the recommendation's rules rest on (no warehouse check before the
hand-back loss, no reversal on a late return, the unused dispute state, the scan route's lookup) holds in code.

---

## P3. Customer returned the Netbox; no deposit refund, nothing to show

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Only Legacy pickup record: OPEN → CLOSED with resolution picked, reported to the customer backend, releases the refund; no pickup task outcome, custody state or warehouse return reaches the order | **Partly** (see lead P3-L1) | Legacy door: `CJ/src/main/java/com/wiom/service/impl/TicketService.java:287-346` (`closePickUpTicket`, ROUTER_PICKED → release). Second door, built for the pickup task's own completion event: `CJ/src/main/java/com/wiom/controller/RouterPickupController.java:25-80` + `CJ/.../service/impl/RouterPickupCompletionService.java:39-84` (same release and side effects), whose request body is TAS's `ES_NBREC_DEVICE_RECOVERY_CONFIRMED` field for field; TAS emits that event, with the customer id, on every completion: `TAS/application/impl/CandidateCommandServiceImpl.java:187-222` (scan; also Wiom Hub approval via `TAS/application/impl/VerificationCallbackServiceImpl.java:107-127`), `TAS/application/impl/InboundEventProcessingServiceImpl.java:203-230, 240-301` (warehouse return, custody scan) | step 07 §1 "What releases it", §5; core §7.10; core §4 journey (only LEGCLOSE → 7); 01-actions Customer "open the pickup summary" |
| 2 | TAS's customer-addressed recovery event has only Asset Custody OS as a subscriber; the customer backend's picked route has no readable caller | Partly: true of repo config, but the route's contract is that event's (lead P3-L1); the subscriber list lives in the routing registry's data, not in repo config | `TAS/../install/infrastructure/messaging/HttpRoutingPublisher.java:36-99` (routes read from the registry at dispatch); `csp-tas-service/src/main/resources/application.yml:71` (SNAKE_CASE, matching the receiver's field names) | step 07 §5, §7; core §9 |
| 3 | The legacy task chain's live state is UNKNOWN; the Wiom CX team resolves as picked or retained in Kapture | Not a gap (UNKNOWN) / Right | — | core §9; 01-actions Wiom CX team |
| 4 | A close-all message or admin bulk close writes picked without the report, releasing nothing | Not re-read (legacy tickets service, .NET); no contrary code found | — | lifecycles Legacy pickup record; step 07 §3 |
| 5 | A refused (> ₹500, ≤ ₹0) or failed payout request writes FAILED, throws and rolls the release back; nothing records it | Right | `CPS/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:333-431` (`@Transactional`; FAILED then `throw`); `payments-service/src/main/java/com/wiom/payments/application/usecase/PayoutValidationService.java:41-80` (≤0 and > 500 refused) | lifecycles CREATED → PROCESSING; step 07 §2; ISS-NBREC-23, -24 |
| 6 | A failed payout result ends FAILED with no message or retry; a FAILED order takes no new UPI ID | Right | `SecurityDepositServiceImpl.java:438-460` (UPI update only from CREATED or ROUTER_PICKED_BUT_NO_UPI) | step 07 §3 "Result"; 01-actions "add or change the UPI ID" |
| 7 | Any plan activation, paid or not, closes the open order whatever its status; only a payout in flight still lands | Right | `CJ/.../service/impl/InternetPlanProcessor.java:591-597` → `SecurityDepositServiceImpl.java:939-960` (any non-CLOSED → CLOSED) | lifecycles → CLOSED row; step 07 §3 "Closing"; recharge-to-isp-renewal step 02 |
| 8 | A lapse order has no UPI ID; a release goes to ROUTER_PICKED_BUT_NO_UPI with a message asking for one | Right | `SecurityDepositServiceImpl.java:344-376` (workflow `router_pickup_resolved_upi_missing`) | step 07 §2 |
| 9 | The app shows no amount or date; banners follow customer status; etc. | Right as far as read | `CustomerApp-KOTLIN/feature/chat/.../viewmodel/ChatViewModel.kt:706-711` (status → banner) | 01-actions Customer "check the refund" |
| 10 | The by-customer route already returns the breakdown; the app reads only status and UPI ID flag | Right as far as read | `SecurityDepositServiceImpl.java:722-750` | step 07 §5 "Precedents" |
| 11 | Wiom Hub's refund view takes "CSP collected" from the legacy chain and shows ROUTER_PICKED_BUT_NO_UPI as "Not started" | Right (Hub side read) | `HUB/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:75-80, 479-482` | 01-actions Wiom Hub user "see refund details" |
| 12 | The scan's proof is a blank one-pixel image; the older flow's 4-digit code is unchecked | Right | `CSPAPP/feature/home/.../netbox_recovery/NbrecOcrScanScreen.kt:184-185, 429`; `TECH/NbrecOcrScanScreen.kt:134` | step 03 §3 "Proof"; ISS-NBREC-41 |
| 13 | The release frees the Netbox, revokes autopay, marks the whole account REMOVED and archives it 30 minutes later | Right, and on both release doors | `TicketService.java:298-330`; `RouterPickupCompletionService.java:51-75` | lifecycles Legacy pickup record, Customer status; ISS-NBREC-257 |
| 14 | The payout is keyed on the order; per-customer duplicate checks are removed | Right | `PayoutValidationService.java:47-50` (checks commented out); `payments-service/.../support/TransactionIdGenerator.java:76-88` | step 07 §3 "Payout"; ISS-NBREC-69 |
| 15 | Asset Custody OS's recovery-confirmed event names the connection, not the customer | Right, but it is the wrong precedent (lead P3-L1) | `ACO/application/impl/InboundEventProcessingServiceImpl.java:981-984` | step 07 §5 "Precedents" |
| 16 | Nothing charges the customer beyond the deposit; no clock forfeits it | Right as far as read | CPS amount and late-fee code (`SecurityDepositServiceImpl.java` `calculateLateFee`) | step 07 §3 "Amount" |
| 17 | A customer cancel or recharge on a running plan closes the order and legacy record; the customer is not told | Right | `CJ/.../service/impl/RouterPickupService.java:240`; `InternetPlanProcessor.java:591-597` | 01-actions Customer "recharge", "cancel the return" |

### Leads

**P3-L1**

`Q1, Q2, Q4, Q10 | steps/07-customer-refund.md | §1 "What releases it", §5 "No link to the CSP side" and "Precedents"; also 00-core.md §7.10 and §4 journey diagram, 01-actions.md Customer "open the pickup summary" | States as a code fact that only the legacy close with resolution picked releases the refund and that "no pickup task outcome and no custody state reaches the order"; describes TAS's customer-addressed event and the customer backend's picked route separately ("in repo config only Asset Custody OS subscribes"; the route "has no readable caller"), and offers Asset Custody OS's connection-keyed event as the precedent. Core §9 at the same time marks the route's caller UNKNOWN | The two are a matched sender and receiver. The customer backend's /RouterPickup/ProcessRouterPicked takes exactly the payload of TAS's ES_NBREC_DEVICE_RECOVERY_CONFIRMED (execution_candidate_id, device_id, csp_id, customer_id, recovery_method, confirmed_at; TAS serialises snake_case) and runs the same release as the legacy picked close: refund release, Netbox freed, autopay revoked, account REMOVED, archival in 30 minutes. TAS emits that event, carrying the customer id, on every pickup completion: CSP or Technician scan, Wiom Hub photo approval, custody scan and warehouse return (a TAS code comment says it was added so "a refund system" has an addressee). Whether the routing registry routes it to the customer backend is registry data, not repo config, so "is it live" stays UNKNOWN, but "only the legacy close releases, in code" is wrong: in code there are two release doors, and the second is driven by the CSP-platform chain. Two further code facts sit on that door: TAS's customer id is best-effort (null when enrichment fails), and the receiver answers a missing or bad customer id with HTTP 200 and a failure body, so the dispatcher counts it delivered and never retries; and the receiver checks no caller | Sender: TAS/application/impl/CandidateCommandServiceImpl.java:187-222; TAS/application/impl/InboundEventProcessingServiceImpl.java:203-230, 240-301 (publishDeviceRecoveryConfirmed at 279); TAS/application/impl/VerificationCallbackServiceImpl.java:107-127; TAS/domain/event/outbound/EsNbrecDeviceRecoveryConfirmed.java; csp-tas-service/.../install/infrastructure/messaging/HttpRoutingPublisher.java:36-99; csp-tas-service/src/main/resources/application.yml:71. Receiver: CJ/src/main/java/com/wiom/controller/RouterPickupController.java:25-80; CJ/.../service/impl/RouterPickupCompletionService.java:39-84; CJ/.../controller/CoreController.java:93-99 (always 200); CPS/.../service/impl/SecurityDepositServiceImpl.java:333-431. (Outside code truth, for the implementation stage: csp-attention-framework-service/tests/test_datadog_schema_discovery.py:15-29 quotes a production log line of TAS dispatching this event to customer.i2e1.in/RouterPickup/ProcessRouterPicked on 2026-09-30.) | Searched the folder for "ProcessRouterPicked", "RouterPickup", "picked route", "customer-addressed", "recovery-completion", "customer_id", "subscrib" | major (critical-grade if the registry routes it: an unchecked CSP confirmation with a blank proof would then already release customer money and remove the whole account) | With the fact, the recommendation would not be to build a new customer-side subscription to Asset Custody OS's connection-keyed event plus a connection-to-customer map (a second trigger beside an existing one). It would be: first settle, by a registry and log query, whether TAS's event already reaches the customer backend; if it does, Q2's lead cause ("two chains, no bridge") falls, the stuck refunds come from the paths that emit no event or lose it (accepted self-drop until a warehouse return, a null customer id, the 200-on-failure reply, the payout rollback, closes on plan activation), so the solver's own Q9 flip applies and Option C leads; and the existing door must be hardened (customer-bound caller check, no account-wide removal on one Netbox, a check that custody accepted the recovery) rather than duplicated.`

---

## Round summary

| Severity | Count | Leads |
|---|---|---|
| critical | 0 | — |
| major | 1 | P3-L1: the folder says, as a code fact, that only the legacy picked close releases the refund; in code the customer backend has a second release route whose contract is TAS's customer-addressed completion event, emitted on every pickup completion (whether the registry routes it is registry data, UNKNOWN) |
| minor | 2 | P1-L1 (the report-unable reason code is never stored); P2-L1 (the CSP app's per-path cohort lists of upcoming and deducted Netbox charges, a precedent the solver's P2 design rebuilds) |

Facts checked: 55 relied-on facts across P1 to P3. False: none. Partly: two (P3 #1, #2, both from the same folder
statement). Not a gap: P1 #13, P3 #3.

**Pass rule (lint excluded):** no critical leads and one major lead across the three problems, so this round
**passes** the rubric's lead condition. Note for the orchestrator: P3-L1 would be critical-grade if the routing
registry routes TAS's event to the customer backend (production data, outside the grader's truth); a fix pass should
correct the release description on every page that states it (step 07 §1 and §5, core §4 diagram and §7.10, core
§9's framing, 01-actions Customer) whatever that data shows.
