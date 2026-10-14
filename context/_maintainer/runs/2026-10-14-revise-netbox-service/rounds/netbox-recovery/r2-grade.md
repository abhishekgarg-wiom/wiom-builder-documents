# Round 2 grade: netbox-recovery

Grader, round 2, 2026-10-15. Problems N1 to N3 (`r2-problems.md`), answered as P1 to P3 (`r2-answers.md`). N1 is
round 1's N3 re-asked word for word (regression, testing the fix of round 1's lead P3-L1).
Folder read: `00-core.md` in full; `steps/07-customer-refund.md` in full; `01-actions.md` Customer section in full and
other rows by search; `02-lifecycles.md`, `steps/01`, `03`, `06`, `08` by section; terminology by search.
Ground truth: the snapshots under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`.

Code paths below are relative to that `src/` root, with these short forms:

| Short form | Path |
|---|---|
| `TAS/` | `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/` |
| `ACO/` | `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/` |
| `COMP/` | `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/` |
| `PSO/` | `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/` |
| `EXO/` | `csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit/` |
| `NOTIF/` | `csp-os-yaml/services/csp-notification-service/` |
| `CJ/` | `customer-java/src/main/java/com/wiom/` |
| `CPS/` | `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/` |
| `INV/` | `inventory-service/src/main/java/com/wiom/inventory/` |

Every fact marked Right or False below was re-read in code by this grader in this round, unless the row says
"confirmed round 1" (round 1's grader read it; the condition it was read under is stated) or "not re-read".
No helper-agent claim is used.

---

## P1 (N1, regression). Customer returned the Netbox; no deposit refund, nothing to show

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | One start writes four records; nothing compares them | Right (confirmed round 1, every door); the order is written only when the customer has a deposit or is migrated | `CJ/service/impl/RouterPickupService.java:103-139` (order only if `sdAmount != 0` or migrated; legacy ticket queued regardless; deactivation request sent) | core §7.1; step 1 §1 "Records written, by door" |
| 2 | Two release doors: legacy close as picked, and the picked route; whether the registry routes TAS's event there is UNKNOWN; no subscription in code | Right. Both doors run the same account-wide release and swallow the refund call's error | Legacy: `CJ/service/impl/TicketService.java:287-346`; picked route: `CJ/service/impl/RouterPickupCompletionService.java:39-84`; TAS publishes through the registry (`csp-tas-service/src/main/resources/application.yml:121`, routes resolved at dispatch). The only subscriber list in the repo is a QA seed (`csp-os-yaml/docs/qa-seed-data/01-routing-registry.sql:289`, Asset Custody OS only), a doc, not production | core §7.10, §9; step 7 §1, §4 "Routing of TAS's customer-addressed recovery event" |
| 3 | TAS emits the customer-addressed recovery event on every move to Pickup task: COMPLETED, before custody acts | **Partly** (lead P1-L1). Emitted on every completion: Right. "Before custody acts" holds for the CSP or Technician scan and the Wiom Hub approval; for a custody scan and a warehouse return TAS completes and emits only after Asset Custody OS has moved custody and told it | Scan: `TAS/application/impl/CandidateCommandServiceImpl.java:187-222`; Hub approval: `TAS/application/impl/VerificationCallbackServiceImpl.java:105-127` (calls the same `deviceRecoveryConfirmed`); custody-originated: `TAS/application/impl/InboundEventProcessingServiceImpl.java:198-227` (RETURNED), `:237-266` (Asset Custody OS's recovery confirmation), emission `:276-290` | 02-lifecycles Pickup task → COMPLETED row, Guards cell "TAS completes before custody acts"; step 3 §3 "Order of records" |
| 4 | Accept a self-drop: RETRIEVAL_PENDING, no payout, task open, nothing emitted until a warehouse return | Right (confirmed round 1); TAS ignores the RETRIEVAL_PENDING move and closes only on RETURNED | `TAS/application/impl/InboundEventProcessingServiceImpl.java:172-196` | 01-actions CSP owner "accept a self-drop"; step 3 §2; step 7 §5 |
| 5 | A refused or failed payout request rolls back; order still CREATED; nothing recorded; the account is still removed and archived | Right | `CPS/service/impl/SecurityDepositServiceImpl.java:334-431` (`@Transactional`, FAILED then throw); the customer backend removes, frees, revokes and schedules archival before calling, and catches the error: `TicketService.java:298-344`, `RouterPickupCompletionService.java:51-80` | 02-lifecycles CREATED → PROCESSING; step 7 §2 business branches |
| 6 | A failed payout result → FAILED, no retry, no message | Right (confirmed round 1) | `SecurityDepositServiceImpl.java:1431-1481` (`updateOrderStatus`) | step 7 §3 "Result" |
| 7 | Any plan activation, including a bulk outage-compensation plan, closes the order whatever its status | Right for any activation (confirmed round 1, `CJ/service/impl/InternetPlanProcessor.java:591-597` → `SecurityDepositServiceImpl.java:938-960`); the bulk-plan route not re-read | as stated | 02-lifecycles → CLOSED row; 01-actions Customer "recharge" |
| 8 | Release side effects are account-wide | Right | `TicketService.java:298-330`; `RouterPickupCompletionService.java:51-75` | 02-lifecycles Legacy pickup record, Customer status |
| 9 | Customer never told whether a CSP is coming; no amount or date; detached Netbox and no open order reads complete | Right | `CJ/service/impl/CustomerServiceV2.java:1063-1110` (`isNasDeviceDetached`: no result = detached, error = attached; `resolveDetachedDeviceStatus`: null or CLOSED order → ROUTER_REFUND_ORDER_COMPLETED) | core §7.11; 01-actions Customer "check the refund" |
| 10 | Scan proof is a blank one-pixel image; the older flow's 4-digit code is unchecked | Right (confirmed round 1, both apps) | as round 1 P3 #12 | step 3 §3 "Proof" |
| 11 | A CSP-exit start, or a lapse with no deposit and not migrated, opens no order | Right | `RouterPickupService.java:103-139`; a CSP exit starts through Connection Lifecycle OS and Asset Custody OS only, never the customer backend | step 1 §1; step 7 §1 |
| 12 | Kapture resolve as picked releases; retained releases nothing | Right for the customer backend side (`TicketService.java:296`, only `ROUTER_PICKED`); Kapture and the legacy tickets service not re-read | as stated | 01-actions Wiom CX team |
| 13 | Wiom Hub shows ROUTER_PICKED_BUT_NO_UPI as "Not started"; "CSP collected" from the legacy chain | Right (confirmed round 1, Hub side) | as round 1 P3 #11 | 01-actions Wiom Hub user with customer permissions |
| 14 | Payouts keyed per order; re-release pays nothing; new order pays again | Right (confirmed round 1) | as round 1 P3 #14 | step 7 §3 |
| 15 | Precedents: by-customer route returns the breakdown; wallet withdrawal retries once on another rail; harden the existing TAS-event door | Right | `SecurityDepositServiceImpl.java:722-750`; `PSO/application/RazorpayWebhookService.java:26-140` (one NEFT retry per withdrawal); door as #2 | step 7 §5 "Precedents" |
| 16 | Install tasks bind the Technician to a server-checked doorstep code; pickups have none | Right as far as read (the install code exists in TAS's install module: `csp-tas-service/.../install/application/impl/OtpServiceImpl.java`, `StepSubmissionServiceImpl.java`); address-to-install's fact | — | step 3 §5 "Precedents" |
| 17 | Nothing gives the Wiom Ops team a queue | Right (confirmed round 1) | — | core §7.11 |

Claims-table facts also from the folder: "three UPI ID entries silently re-add the pickup charge" (Right on a
self-drop order: `SecurityDepositServiceImpl.java:108-133` re-adds the charge whenever a request carries self-drop off
against a self-drop order); "a FAILED order takes no new UPI ID" (Right, `:437-470`, only CREATED or
ROUTER_PICKED_BUT_NO_UPI); "a lapse order parks in ROUTER_PICKED_BUT_NO_UPI with one message" (Right, `:344-376`).

**Regression check.** Round 1's lead P3-L1 (the folder said only the legacy close releases the refund) is fixed: core
§1, §4 diagram, §7.10, §9; step 7 §1, §2, §3, §4, §5, §6, §7; 01-actions Customer "open the pickup summary" now
state two release doors, the picked route's contract and its hazards (best-effort customer id, success status on
failure, no caller, proof or custody check). The solver built on it correctly: it no longer proposes a second
trigger beside the existing door, and names "settle the routing, harden the door" (O2) as the delivery route.

### Leads

**P1-L1**

`Q2, Q10 | 02-lifecycles.md | Pickup task, row "PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED", Guards cell | Says "TAS completes before custody acts" for every trigger in the row, including Asset Custody OS's recovery confirmation (custody scan) and the warehouse return | For the CSP or Technician scan and the Wiom Hub approval TAS completes and emits first, and Asset Custody OS moves custody afterwards only if the Netbox is still CUSTOMER_RECOVERY_PENDING. For a custody scan and a warehouse return the order is the reverse: Asset Custody OS moves custody first, then TAS completes on its signal and emits the customer-addressed event. The Netbox custody row CUSTOMER_RECOVERY_PENDING → IDLE in the same file already states this correctly ("TAS first for a scan; on Asset Custody OS's signal for a custody scan") | Sender and receiver read: TAS/application/impl/CandidateCommandServiceImpl.java:187-222 and VerificationCallbackServiceImpl.java:105-127 (TAS first); TAS/application/impl/InboundEventProcessingServiceImpl.java:198-227, 237-290 (TAS after Asset Custody OS); ACO/application/impl/CustodyStateServiceImpl.java:440-452 (warehouse return emits the recovery confirmation after writing RETURNED) | Searched the folder for "before custody", "TAS first", "Order of records" | minor | Same recommendation (O1 through O2). Re-ordering the trigger onto custody's acceptance is already true for two of the four completion routes; the work is confined to the scan and Hub-approval routes.`

No other folder fault found for P1.

---

## P2 (N2). Wiom Ops: the same Netbox reads differently in different places

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Four records per start, nothing compares them; an inventory ledger keeps its own Netbox status; legacy chain's live state UNKNOWN | Right; the inventory system sets its own status IN_WAREHOUSE and clears the partner on every return | `INV/application/services/impl/InventoryServiceImpl.java:536-566` | core §7.1, §9 |
| 2 | Wiom Hub's four views and what each reads | Right (confirmed round 1 for Netbox Pickup Tickets, Asset Ledger, customer detail); the older Pickup Tickets screen not re-read | — | 01-actions Wiom Ops user; Wiom Hub user with customer permissions |
| 3 | Warehouse return accepted from every state but RETURNED, flags, never rejects; flags unread; only returner type reaches custody; unknown counts as CSP | Right | `ACO/application/impl/CustodyStateServiceImpl.java:327-470` (accept-all, `classifyReturnAnomaly`, `resolveReturnedByType`); no Wiom Hub code reads an anomaly field (`wiom-hub/src` has no "anomaly") | 02-lifecycles → RETURNED row; step 8 §3 |
| 4 | A third-party return closes the custody episode as lost and logs a loss against the CSP in the inventory system | Right | Episode: `CustodyStateServiceImpl.java:455-466` (`LiabilityDisposition.fromReturnedByType`); inventory: `InventoryServiceImpl.java:469-512` (`PartnerInventoryLostLog`, next status LOST, "Returned by RA") | step 8 §3 "Disposition and flags", "Inventory system" |
| 5 | A failed inventory → bridge → custody hand-off is dropped (ISS-NBREC-79); a second return of the same type is dropped (ISS-NBREC-245) | Right, both sides read | Sender: `INV/application/InventoryRequestDomainEventListener.java:68-72` (message id = the return type's name, a constant); bridge `csp-bridge-service/.../infrastructure/rabbitmq/InventoryDeviceReturnedConsumer.java:21-45` (logs and drops a failed call); receiver `CustodyStateServiceImpl.java:336-343` (dedup on that id plus the Netbox) | step 8 §6 |
| 6 | TAS ignores custody moves other than recovery confirmations, rescues, not-recovered loss and RETURNED; mark lost leaves an open task open | Right. Wiom Ops's mark lost writes lost reason OPS_MARKED_LOST, which TAS does not act on; whether CUSTOMER_RECOVERY_PENDING is markable is an environment setting (out of scope) | `TAS/application/impl/InboundEventProcessingServiceImpl.java:172-196`; `ACO/application/impl/CustodyStateServiceImpl.java:1474-1560`; `csp-asset-custody-service/src/main/resources/application.yml:323-327` | 02-lifecycles Pickup task → FAILED row; Netbox custody → LOST rows |
| 7 | Accept a self-drop leaves the task open and checks nothing about holding | Right (confirmed round 1) | as round 1 P1 #12 | 01-actions CSP owner "accept a self-drop"; step 3 §6 |
| 8 | Exit S5 fans out to deployed Netboxes, then writes them off | Right | `ACO/application/impl/InboundEventProcessingServiceImpl.java:326-370` (every Netbox with a legal move, DEPLOYED included); `:193-214` (exit completed writes off every RETRIEVAL_PENDING); exit completed is published by Payment Settlement OS in the same S5 handler: `PSO/application/impl/InboundEventProcessingServiceImpl.java:354-363`, `PSO/application/impl/WalletServiceImpl.java:1456-1495` | step 8 §3 "Exit"; 02-lifecycles exit rows |
| 9 | Wiom Hub's change-device swap never reaches custody | Right (confirmed round 1) | as round 1 P1 #10 | 01-actions; service-task-to-resolution |
| 10 | Task CSP and recorded holder can differ; charges go to the holder | Right (confirmed round 1) | as round 1 P1 #15 | step 1 §3 |
| 11 | The legacy photo check never follows TAS or custody; a Hub approval there moves no task or custody | Not re-read (legacy slot and task services; the folder marks the legacy task service's live state UNKNOWN) | — | 02-lifecycles Legacy photo check |
| 12 | Connection: PENDING_DEACTIVATION outlasts a scan; the Connections list claims a pickup is needed | Right as far as read: Connection Lifecycle OS subscribes to the warehouse-return and custody-reconfirmed events, not to a scan's move to IDLE; the copy exists | `csp-connection-lifecycle-service/src/main/resources/application.yml:140-147`; `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:24` | 01-actions CSP owner "open the Connections list" |
| 13 | Blocked pickup correction reopens LOST or WRITTEN_OFF with no reversal | Right | `ACO/application/impl/BlockedPickupCorrectionServiceImpl.java:56-150` | 01-actions Wiom Ops user; step 6 §6 |
| 14 | Mark lost: Path A, reads state and a fresh quote only | Right | `CustodyStateServiceImpl.java:1426-1560` (state list, Netbox type, quote freshness; no pickup-task or warehouse check) | 01-actions Wiom Ops user "mark lost" |
| 15 | The hand-back sweep reads state and start date alone | Right (confirmed round 1) | as round 1 P2 #11 | step 8 §3 |
| 16 | The Asset Ledger shows no anomaly flags; no Ops queue | Right | `wiom-hub/src/containers/csp-asset/asset-ledger/*` (no anomaly field anywhere in `wiom-hub/src`) | 01-actions Wiom Ops user "browse the Asset Ledger"; core §7.11 |
| 17 | A warehouse return of a CUSTOMER_RECOVERY_PENDING Netbox pays the holder; a warehouse return ends the connection | Right | `CustodyStateServiceImpl.java:445-452` (recovery confirmation with the owner's CSP id, whoever returned it); `:440-442` (*device returned* to Connection Lifecycle OS) | step 8 §3 "Money"; core §8 |
| 18 | Scan route takes the newest due for the Netbox, any CSP or kind; MANUAL_REVIEW_REQUIRED has no tool | Right (confirmed round 1) | as round 1 P2 #16, #17 | 02-lifecycles CSP due; 01-actions Wiom Finance team |
| 19 | Outstanding Netbox Count moves with LOST, RETURNED, WRITTEN_OFF | Right | `ACO/infrastructure/persistence/NetboxCustodyRepository.java:268-269` (counts CUSTODIED, DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING, RECOVERY_HOLD) | 02-lifecycles "Measures and clocks" |
| 20 | Whether a third-party return should clear a charge is unset policy | Not a gap (correctly open) | — | step 6 §7 |

Claims-table and class-table facts also from the folder (D1 to D9) rest on the rows above; each mechanism holds in
code. D7's "unknown" is the folder's correctly marked UNKNOWN.

### Leads

No folder fault found for P2. Searched the folder for a custody reconciliation or correction route before accepting
the solver's "no correction path" reading; none exists in Asset Custody OS's code either (no reconciliation service;
the only forward corrections are the custody scan, the Blocked pickup correction and the warehouse return).

---

## P3 (N3). CSP owner leaving, with lapse pickups not yet collected

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | A voluntary or system-viability exit sends no CSP-wide deactivation on the main path; an integrity exit does | Right | `EXO/application/impl/ExitServiceImpl.java:36-82` (voluntary: none), `:128-190` (deactivation only for B2), `:335-357` (and at the reallocation timeout, armed only when `S3_REALLOCATION_TIMEOUT` is set: `csp-exit-service/src/main/resources/application.yml:143`, empty default) | step 1 §2; 02-lifecycles Connection CSP-wide deactivation row |
| 2 | Lapse pickups are stored as customer requests, rescuable with no time limit; exit starts never are | Right | Lapse sends `USER_DEACTIVATION_REQUEST` (`CJ/service/impl/RouterPickupService.java:145-157`); rescue allows only that reason and pause-exceeded, no time gate: `csp-connection-lifecycle-service/.../domain/service/ConnectionGuards.java:28-30, 160-176` | core §7.2; step 1 §6 |
| 3 | S3 → S4: wallet balance paid out; collection runs then skip the CSP | **Partly** (lead P3-L1). Paid out: Right. The skip holds only while the wallet is SETTLING, i.e. from S4 to S5; from S5 the wallet is CLOSED and collection runs pick the CSP up again | `PSO/application/impl/WalletServiceImpl.java:1404-1452`; `PSO/application/impl/ReconciliationServiceImpl.java:186-193` (skip on SETTLING only) | 02-lifecycles CSP exit S3 → S4; step 6 §3 "Exit" |
| 4 | S4 → S5: exit retrieval moves IDLE, CUSTODIED, DEPLOYED and skips CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF; Security Deposit released without netting; wallet closes; *exit completed* writes off every RETRIEVAL_PENDING Netbox | Right | `ACO/application/impl/InboundEventProcessingServiceImpl.java:326-370` with `ACO/domain/service/NetboxCustodyStateMachine.java` (no CUSTOMER_RECOVERY_PENDING → RETRIEVAL_PENDING edge); `PSO/application/impl/InboundEventProcessingServiceImpl.java:354-363`; `PSO/application/impl/DepositServiceImpl.java:276-302`; `ACO/.../InboundEventProcessingServiceImpl.java:193-214` | 02-lifecycles CSP exit S4 → S5; step 8 §3 "Exit" |
| 5 | S5 → S6: the gate cannot pass; only forced closure, armed only when the cap is set; bare number read as milliseconds | Right, both sides read. Asset Custody OS's custody confirmation carries no custody type, so Exit OS discards it | Receiver `EXO/application/impl/ExitServiceImpl.java:219-255, 622-639, 548-579`; sender `ACO/application/impl/CustodyStateServiceImpl.java` `checkAndEmitCustodyConfirmed` and `ACO/domain/event/outbound/CustodyConfirmed.java:14-21` (no type field); `EXO/infrastructure/config/ExitParameters.java:26` (Duration, no unit) | 02-lifecycles CSP exit S5 → S6, Exit Netbox gate |
| 6 | Compensation OS prices a later Path B with no exit check; collection then finds nothing | **Partly** (lead P3-L1). No exit check: Right (the loss handler has no settled-posture guard, unlike the credit handlers). "Finds nothing": the run finds no deposit, and on each collection date sends the exited CSP a top-up request and, after the grace, an SD-minimum-breach notice | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1134-1225` (no `guardCspNotSettled`; compare `:94, :207, :520, :660, :881, :961`); `PSO/application/impl/ReconciliationServiceImpl.java:126-160, 304-315, 531-555` | step 6 §3 "Exit" |
| 7 | The recovery payout skips the exited-CSP check | Right | `COMP/.../CompensationEventProcessingServiceImpl.java:1007-1100` (no settled-posture guard) | step 6 §3 "No exit check on payouts" |
| 8 | No code reassigns a connection or moves a Netbox in recovery to another CSP | Right as far as read: no CUSTOMER_RECOVERY_PENDING → REASSIGNED edge; the reassignment handler starts from DEPLOYED | `NetboxCustodyStateMachine.java` (DEPLOYED → REASSIGNED only) | core §8 CSP reassignment row |
| 9 | The Blocked pickup correction needs the same customer and CSP | Right as far as read (the correction re-raises to the recorded holder: `BlockedPickupCorrectionServiceImpl.java:105-135`; the eligibility service not re-read) | — | 02-lifecycles LOST, WRITTEN_OFF → CUSTOMER_RECOVERY_PENDING |
| 10 | Report unable promises Wiom will handle it; no team does | Right (confirmed round 1) | as round 1 P1 #4 | 01-actions CSP owner; core §7.7 |
| 11 | Deployed Netboxes on live connections are written off at exit | Right (as #4) | — | step 8 §3, §6 |
| 12 | A third-party return of a CUSTOMER_RECOVERY_PENDING Netbox pays the holder | Right (P2 #17) | — | step 8 §3, §6 |
| 13 | The CSP sees one exit-stage push, at S5 | **Partly**, solver fault. The folder says "at CSP exit: S5, an exit-stage push", not "only"; in code the CSP notification service forwards *exit initiated* and every *exit stage changed* (S1 to S6 and the offboarding extension) to the owner, Manager Plus and Manager, each carrying only the stage. The exit's own communications are `csp-exit-journey`'s (no folder). Changes no design: none of those pushes names a Netbox or money | `NOTIF/src/main/resources/application.yml:145-151, 240-242`; `NOTIF/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:496-506` | 01-actions CSP owner "check the wallet and dues" |
| 14 | How exit money reaches a bank account is UNKNOWN; whether exit should net open dues is unset | Not a gap (correctly open) | — | step 6 §7 |
| 15 | Exiting CSPs still get ISP renewal tasks | Sibling folder's fact (recharge-to-isp-renewal §8) | — | sibling |
| 16 | Support Resolution OS still assigns service tasks to an exiting CSP | Sibling folder's fact (service-task-to-resolution §8) | — | sibling |
| 17 | A lapse or return start opens an order and a legacy record; a CSP-exit start neither | Right (P1 #1, #11) | — | step 1 §1 |
| 18 | Who collects Netboxes and how many exits sit at S5 are UNKNOWN | Not a gap | — | step 8 §7 |

Q3 divergence the solver drew from the folder's silence: "the Security Deposit is released … with no financial status
or recoverable due recorded". **Partly** (lead P3-L2).

### Leads

**P3-L1**

`Q2, Q4 | steps/06-csp-money.md | §3 "Exit" (also §2 "CSP exits" branch; 02-lifecycles.md CSP exit S3 → S4 row) | Says collection runs skip the CSP from S4, and that a Path B priced after exit leaves "collection then finds nothing to take" | The skip is keyed on the wallet being SETTLING, which holds only from S4 to S5. At S5 Payment Settlement OS closes the wallet, and the next collection run selects every CSP with a pending due, exited or not. For an exited CSP's Path B due the deposit is empty, so each collection date sends a top-up request (Top Up Deadline 14 days out, set once) and, once that deadline passes, an SD-minimum-breach event; the CSP notification service forwards both as pushes to the owner and Manager Plus. A Path A due books its whole price as loss excess on the liability ledger. So a CSP that has left keeps being asked to top up a deposit for a Netbox it can no longer collect | Sender and receiver read: PSO/application/impl/ReconciliationServiceImpl.java:126-160 (roster), 186-193 (SETTLING-only skip), 304-315, 531-555 (top-up and breach); PSO/application/impl/WalletServiceImpl.java:1470-1477 (CLOSED at S5); NOTIF/src/main/resources/application.yml:139-143, 236-237 | Searched the folder for "top-up", "CLOSED", "after exit", "exited", "skip" | minor | Same recommendation (O5, O2 at S4 with O3's removal, O1). O3's "no Path B on a CSP past S4" already removes the cause; with the fact, O1's exit statement would also have to stop collection runs and top-up requests for a CSP past S5, and the reporter's "money I can't chase" is in code also "Wiom keeps chasing me".`

**P3-L2**

`Q4, Q10 | 02-lifecycles.md | CSP exit, rows S4 → S5 and S5 → S6 (also steps/06-csp-money.md §3 "Exit") | Silent on any financial status: S5 → S6 "Also moves" is "—", and the S5 description stops at "releases the Security Deposit balance without netting open dues, closes the wallet and sends exit completed" | At S5 Payment Settlement OS works out a financial status itself: CLEAN, or RESIDUAL_DUE with a residual equal to the liability-ledger balance (loss excess, carry-fee overflow and similar lots; open Path A and Path B dues are separate records and are not counted), and sends both on *exit completed*. Exit OS reads that event only to mark settlement complete and drops the status and residual. The exit record has its own financial-status field (CLEAN, RESIDUAL_DUE, WRITTEN_OFF), written at S6 and shown on the CSP app's exit-status route; since only the forced closure reaches S6 and nothing sets the residual it reads, every completed exit records WRITTEN_OFF. Compensation OS also moves the CSP's posture to SETTLED at S5, which blocks connection credits but not the recovery payout or loss pricing | Both sides read: PSO/application/impl/InboundEventProcessingServiceImpl.java:354-363 and WalletServiceImpl.java:1456-1495 (sender); EXO/application/impl/ExitServiceImpl.java:729-743 (receiver drops the status), 581-620 (status at S6; residualDue never set: no setter call in EXO); EXO/api/status/ExitStatusViewMapper.java:22-23; COMP/application/impl/CompensationEventProcessingServiceImpl.java:871-935 | Searched the folder for "financial status", "RESIDUAL", "residual", "CLEAN", "posture", "SETTLED" | minor (precedent missed) | Same recommendation. O1's "carried on the exit as its financial status (INV-EX-14)" is partly built: the field, the S6 write and a residual computation exist; the design needs Exit OS to keep Payment Settlement OS's status and a residual that counts open Netbox dues, not a new record. The solver's divergence "no financial status recorded" should read "a status is recorded, always WRITTEN_OFF".`

**P3-L3**

`Q2, Q10 | steps/08-after-recovery.md | §3 "Exit" (also 02-lifecycles.md Netbox custody exit rows; the terminology row "exit retrieval") | Says exit retrieval skips CUSTOMER_RECOVERY_PENDING; does not say that a half-built path for exactly those Netboxes exists and is dead | Three pieces exist for a Netbox in CUSTOMER_RECOVERY_PENDING at exit: Asset Custody OS's per-Netbox exit-triggered retrieval handler, which cancels the loss timer when the Netbox was CUSTOMER_RECOVERY_PENDING; TAS's handler that cancels the pickup with reason EXIT_ESCALATION on a move to RETRIEVAL_PENDING with retrieval reason EXIT_DURING_RECOVERY; and the episode's csp_never_had_custody field. None runs: no code sends EXIT_TRIGGERED_RETRIEVAL, the state machine has no CUSTOMER_RECOVERY_PENDING → RETRIEVAL_PENDING edge (the handler would throw), and Asset Custody OS never writes the EXIT_DURING_RECOVERY reason (its exit moves use EXIT_STAGE_CHANGED and EXIT_TRIGGERED_RETRIEVAL) | Both sides read: ACO/application/impl/InboundEventProcessingServiceImpl.java:268-315 (handler), csp-asset-custody-service/src/main/resources/application.yml:135 (subscribed; no sender anywhere in csp-os-yaml/services); ACO/domain/service/NetboxCustodyStateMachine.java (CUSTOMER_RECOVERY_PENDING exits: IDLE, LOST, DEPLOYED); TAS/application/impl/InboundEventProcessingServiceImpl.java:176-180, 331-354 and TAS/domain/event/inbound/CustodyStateChanged.java:44-50 | Searched the folder for "escalation", "during recovery", "exit-triggered", "EXIT_TRIGGERED" (found only in the terminology's identifier list) | minor (precedent missed) | Same recommendation (O2 at S4). The transfer at S4 is partly built: the custody move, the timer cancel and TAS's exit-reason cancel exist and need a state edge, a sender and a matching reason, not a new design.`

No other folder fault found for P3. The facts the recommendation's core rests on (exit and pickups never meet,
CUSTOMER_RECOVERY_PENDING skipped at S5, the unnetted release, the gate that never passes, Path B priced with no
exit check) hold in code.

---

## Round summary

| Severity | Count | Leads |
|---|---|---|
| critical | 0 | — |
| major | 0 | — |
| minor | 4 | P1-L1 (the Pickup task → COMPLETED guard says TAS completes before custody on every route; true for scan and Hub approval only); P3-L1 (after S5 collection runs resume on the exited CSP and send top-up and breach pushes); P3-L2 (an exit financial status and residual already exist, and Exit OS drops Payment Settlement OS's); P3-L3 (a dead, half-built exit-during-recovery path for CUSTOMER_RECOVERY_PENDING Netboxes) |

Facts checked: 55 relied-on facts across P1 to P3. False: none. Partly: five (P1 #3; P3 #3, #6, #13, and the Q3
divergence), of which one (P3 #13) is the solver's over-reading. Not a gap: P2 #20, P3 #14, #18. Sibling: P3 #15,
#16. Not re-read: P2 #11.

**Regression (N1):** round 1's major lead P3-L1 is fixed in every place it named, and the re-asked problem produced
no major or critical lead.

**Pass rule (lint excluded):** no critical leads and no major lead across the three problems, so this round
**passes** the rubric's lead condition. Round 1 also passed it, so if both rounds' lints were at 0 errors this is
the second passing round in a row.
