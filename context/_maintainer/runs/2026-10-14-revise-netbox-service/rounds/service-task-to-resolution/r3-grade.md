# Round 3 grade: service-task-to-resolution

Grader run 2026-10-15. Rubric: `skills/product/workflow-context/RUBRIC.md`. Folder graded:
`context/04-workflow-context/service-task-to-resolution/` (core, actions, lifecycles, steps, terminology; not
`_maintainer/`). Sibling folders: the frozen copies at commit d8b33fa. Ground truth: code snapshots under
`~/Claude/.workflow-context-runs/2026-10-08/src/`.

Path prefixes used below (all under `src/`):
- `SRS` = `csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/`
- `TAS` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/`
- `Q` = `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/`
- `COMP` = `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/`
- `ACS` = `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/`
- `GW` = `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/`
- `ROD` = `router-outage-detection/src/main/java/in/wiom/rod/`
- `CSPA` = `wiom-csp-app/`; `TSN` = `tickets-service-net/i2e1-tickets/Tickets/`; `INV` = `inventory-service/src/main/java/com/wiom/inventory/`

Verdicts: **Right**, **Partly**, **False**. "r1-checked" / "r2-checked" means an earlier round's grader read that
code, under the condition named there; the fact is not re-opened unless said. Facts the solver took from OS specs,
global files or sibling folders are not graded except where noted. All three problems are new this round (no
regression problem: round 2 had no failing problem).

---

## P1 · CSP Admin: the same kind of service task across many connections in one zone, worked house by house

### Premise

Holds. Every record becomes its own service task and its own restore card; nothing in the code read groups tasks
across connections, and nothing tells the CSP, the Wiom CX team or the customer that an area problem is known.
Router outage detection does detect multi-Netbox drops, but per CSP (not per zone) and only to message customers
(P1-L2).

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. No gate reads an outage; router outage detection only sends customers a WhatsApp notice | Right. Outage detection runs every 15 minutes per CSP (`partnerId`) and publishes an event that its own consumer turns into a WhatsApp template message to each impacted customer; the booking service's ping client reads only `lastPingTime`; the legacy tickets service fetches a device-status `outage` field and never uses it. The detection unit is the CSP's whole set of Netboxes, not a zone (P1-L2) | `ROD/service/impl/AggregationService.java:91, 296, 443`; `ROD/service/impl/CleverTapEventService.java:44, 116`; `booking-service-java/src/main/java/com/wiom/client/routeroutage/dto/RouterDeviceDataResponse.java` (only `lastPingTime`); `TSN/Services/TicketService.cs:2640-2718` (`outage` read into a map, unused: no other reference in `TSN`) | step 1 §2 "Outage hand-off"; core §8 `outage-flow` row |
| 2. No title or sender produces the system-anomaly class; the platform executor has no surface | Right. `network_outage` and `telemetry_threshold_breach` map to the system-anomaly class only as a problem type, which no sender sends | `SRS/application/impl/ComplaintServiceImpl.java:79-80, 107-108, 130` (maps); `:174-176, 190-192` (problem type taken only when sent); platform surface r1/r2-checked | step 2 §3 "Class from title"; actions Platform executor |
| 3. De-duplication covers field intake only; call-centre intake is not checked | Right | `SRS/application/impl/ComplaintServiceImpl.java:213-217` (`CALL_CENTER` skips dedup) | step 2 §3; lifecycles Service task `(new) → INTAKE` |
| 4. The CSP feed is one list ordered by most recent attention; the quality screen shows counts only | Right as stated. The feed also has an **incident card** type, built end to end and never fed (P1-L1) | `GW/feed/service/HomeFeedService.java:392-425` (TAS's order, "most-recent attention and nothing else"); quality screen r2-checked (`QualityDrilldown.kt`, `ImpactedConnectionsSheet.kt`) | actions CSP owner "open the restore task", "see the quality status" |
| 5. The drilldown's earlier-problems block stays empty | Right (r2-checked) | — | lifecycles Restore task intro |
| 6. Kapture shows nothing of the service task and no outage flag | Right: the only `outage` value in the legacy tickets service is read into a dictionary and never used | `TSN/Services/TicketService.cs:2707`; Kapture panel r1-checked | actions Wiom CX team, closing paragraph |
| 7. Resolve closes on the CSP's word; the check runs for two subtypes | Right (r1-checked) | — | core §7.2; step 4 §3 |
| 8. Diagnosis is not live and has only four Netbox fault codes | Right (r2-checked) | — | step 3 §3 "Not live in the apps" |
| 9. Reopen window 48 hours; a reopen is a new task with its own deadline; Quality OS ignores lineage | Right (r2-checked; reopen lineage re-seen at `SRS/application/impl/ComplaintServiceImpl.java:227-250`) | — | step 7 §3; lifecycles Measures and clocks |
| 10. Long-open reads only resolution time; a breach is never removed; rows can count in several verdicts; verdicts never re-taken | Right (r2-checked, P1-L1 of round 2 fixed in the folder) | — | lifecycles Measures and clocks |
| 11. Under code defaults open tasks have no row and no verdict reaches Compensation OS | Right (r2-checked) | — | lifecycles Measures and clocks; step 5 §3 |
| 12. Ratings credit the customer's current CSP, counted per post | Right (r1/r2-checked) | — | step 7 §3 |
| 13. Tier 0 fires on any unresolved task; auto-reassignment cancels the card and names nobody | Right (r2-checked) | — | core §7.4; step 5 §3 |
| 14. Customer-backend compensation counts service-type records per plan cycle | Right (r2-checked) | — | step 7 §3 |
| 15. Bulk outage-compensation plan closes the deposit order and runs the rescue | Sibling folder (netbox-recovery); spot-checked in round 2; not counted | — | netbox-recovery core §8 |
| 16. A Wiom Hub swap leaves custody on the removed Netbox | Right: the inventory system's swap calls the Netbox remote service, writes its own records and audit, and publishes *device swapped*, which only the legacy installation service subscribes to; Asset Custody OS has no listener for it | `INV/application/services/DeviceSwapService.java:38-89`; receiver side searched: `installation/I2E1-WEB/Tasks/Utilities/RabbitMq/RabbitMqListenerService.cs:234-243` is the only subscriber; nothing in `csp-asset-custody-service` or `csp-bridge-service` | step 6 §1; ISS-SERVICE-65 |
| 17. An exiting CSP gets no restore task | Right (r2 partly checked) | — | step 2 business branches |
| Q4 "Restore task state enum shared with the shifting family" | Right | `TAS/restore/domain/model/TaskFamily.java` (RESTORE, SHIFTING in one module); `TAS/restore/domain/event/inbound/ComplaintTaskCreated.java:26` | lifecycles Restore task intro |
| Q2.1 / Recommendation: the zone-level area signal "exists only on paper" | Partly. No sender, as the folder says; but more of the receiving side is built than the folder shows: every service task stores its zone, TAS can group cards under an incident key into one incident card that the CSP app renders, and Quality OS declares a per-CSP, per-zone complaint-volume anomaly flag that nothing produces (P1-L1) | see P1-L1 | step 2 §3; core §8 `outage-flow` |

Solver faults: none that matter. The solver's trigger (a) for the area case ("router outage detection reports an
active multi-connection outage for that zone") assumes a zone key the detector does not have; the folder does not
say what the detector's unit is (P1-L2), so this is not counted against the solver.

### Leads

**P1-L1** | Q2, Q4 | `01-actions.md`; `02-lifecycles.md`; `steps/02-service-task-created.md` | actions CSP owner "open the restore task" ("The feed is one list across every task family … and nothing else"); lifecycles Service task intro (fields held) and Restore task intro; step 2 §3 | Lists the feed's task families and orders, and the service task's fields, but says nothing of an area or incident grouping anywhere on the CSP side, so the reader concludes every area piece must be built new | The grouping pieces are built and unfed. TAS has an OUTAGE task family whose cards aggregate as INCIDENT: one card per incident key with an affected count, and restore cards that carry the same incident key fold into it when the CSP cannot act on them, or show incident context when it can. The restore candidate has an `incident_key` column that nothing sets. The CSP gateway maps INCIDENT queue cards to an incident block (title and primary class still gaps), and the CSP app renders it in the feed as an incident card. Every service task stores its zone. Quality OS declares a per-CSP, per-zone *complaint volume anomaly flag* event and its sender listener, but no code constructs it | `TAS/aggregation/service/TasGuards.java:20-31` (OUTAGE → INCIDENT); `TAS/aggregation/service/AggregationEngine.java:197-238`; `TAS/restore/infrastructure/persistence/ExecutionCandidateEntity.java:65-66` (no setter call in `TAS`); `GW/feed/service/HomeFeedService.java:266, 425, 824-833`; `CSPA/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/IncidentBlockCard.kt:48`, `CSPA/feature/home/.../ui/HomeScreen.kt:655`; `SRS/infrastructure/persistence/ComplaintEntity.java:28`; `Q/domain/event/outbound/ComplaintVolumeAnomalyFlag.java`, `Q/infrastructure/messaging/EventSender.java:100` (searched `new ComplaintVolumeAnomalyFlag`: none). TAS to gateway to app read on all three sides; no producer exists, so there is no other side to read | Searched the folder for "incident", "OUTAGE", "area", "zone", "group", "anomaly" (core, actions, lifecycles, steps 1 to 3, terminology); only `_maintainer/` mentions the incident card | minor (precedent missed) | Same recommendation (option 1, the linked area case), cheaper: stage 2's "one area card listing the connections" would set the restore candidates' incident key and reuse TAS's incident aggregation, the gateway's incident block and the app's incident card, instead of a new card type; the design would also have to say whether linked house cards fold away (TAS's built rule for non-actionable members) or stay. Detection could live in Quality OS's declared anomaly flag, keyed by CSP and zone.

**P1-L2** | Q2 | `steps/01-problem-raised.md`; `00-core.md` | step 1 §2 business branch "Outage hand-off" ("Router outage detection finds multi-connection outages and sends customers a WhatsApp notice"); core §8 `outage-flow` row | Does not say what unit an outage is detected on, who is told, or what the detector keeps | Outage detection is per CSP: every 15 minutes it compares the CSP's pinging Netboxes with 15 minutes earlier and raises an incident when at least 10 drop (a CSP with up to 50 Netboxes) or at least 10% drop (above 50). It stores the incident and the impacted Netbox list, messages each impacted customer on WhatsApp at detection and again at recovery, and marks the incident resolved when 90% recover. It has no zone, and the CSP is not told. Its device-status route (called by Wiom Hub and the legacy tickets service) returns an `outage` flag per Netbox that no caller acts on | `ROD/service/impl/AggregationService.java:91-131, 296-324, 443-460`; `ROD/service/impl/OutageDetectionService.java:42-48`; `ROD/entity/PartnerOutageAlert.java`; `ROD/service/impl/CleverTapEventService.java:44-140`; callers: `wiom-hub/src/api/customer.ts:508-527`, `TSN/Services/TicketService.cs:2684-2708`. Sender read; the receivers read (they ignore the flag) | Searched the folder for "outage", "partner", "WhatsApp", "incident" | minor (the detector belongs to `outage-flow`, which has no folder; the lead is on this folder's step 1 branch and hand-off row) | Same recommendation. Trigger (a) of the area case would key on the CSP's incident and its impacted Netbox list rather than a zone, and the "two CSPs in one zone" case would fall out naturally (the detector is already per CSP). The implementation-stage question "what router outage detection emits per outage" would be answered.

---
## P2 · CSP owner: cannot tell what service work costs or earns, task by task

### Premise

Holds. No payout or charge is tied to a service task, and nothing on the CSP's screens joins a wallet entry to a
task or a house. One premise the folder misses: a Wiom Hub swap made during a service case starts charging the CSP
carry fee for the Netbox now serving the home, with nothing naming the swap (P2-L1). So "losing money on service
work" has a direct, staff-caused path the folder does not show.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. No payout or charge per service task; money flows only through quality | Partly. Right for the service task: Compensation OS consumes no service-task, restore or swap event (its inputs are recharge confirmed, enforcement posture, FPV, healthy cycle, carry fee, cycle closed, exit, CI disbursement, device recovery, custody state and condition), and enforcement's response to quality verdicts also lands only on the Bonus (`BONUS_SUSPENDED`). Wrong for a Wiom Hub swap made for the case: it leaves the new Netbox in the CSP's stock in custody, where carry fee charges it (P2-L1) | `COMP/application/CompensationEventProcessingService.java:13-51`; `csp-enforcement-service/.../application/impl/InboundEventProcessingServiceImpl.java:46-88`; `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1299-1325, 1394`; carry fee: see P2-L1 | step 3 §3, step 4 §3 "Money"; core §7.7; step 6 §3 "Money" |
| 2. The CSP's earning is fixed per customer cycle; ISP renewal payout counts toward the Bonus | Global file and sibling folder; not graded | — | — |
| 3. Credits clear correction debt | Sibling folder; not graded | — | — |
| 4. One failing metric loses the cycle's Bonus; verdicts final; rows in more than one verdict; verdict not sent under the code default | Right (r2-checked) | — | lifecycles Measures and clocks |
| 5. The quality screen shows counts, never tasks; deactivation ends are in the breached count | Right (r2-checked) | — | actions CSP owner "see the quality status" |
| 6. Restore screens show no earnings or quality impact | Right (r2-checked) | — | actions CSP owner "open the restore task" |
| 7. A committed app swap moves the old Netbox to RETRIEVAL_PENDING and starts its hand-back clock; the new Netbox's carry-fee state is left | Right: the commit sets the old Netbox RETRIEVAL_PENDING with a retrieval start date and clears its links; the new Netbox goes DEPLOYED, its carry-fee active flag and units are reset, and its `carry_fee_state` is not touched | `ACS/application/impl/DeviceSwapSagaServiceImpl.java:349-395`; `ACS/infrastructure/persistence/NetboxCustodyEntity.java:56-60, 142` | step 6 §3 "Custody"; lifecycles Netbox custody rows |
| 8, 9, 10. Hand-back sweep, Path A and Path B amounts, collection dates, money lists | Sibling folder (netbox-recovery); not graded | — | — |
| 11. The app swap entry is a remote flag off by `code default`; Wiom Hub's swap is the only swap on the main path and moves no custody | Right. The CSP app reads the flag from preferences with `false` until remote config answers; whether production turns it on is out of scope. Hub swap side as P1 fact 16 | `CSPA/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt:29-39`; `CSPA/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:497`; `INV/application/services/DeviceSwapService.java:38-89` | step 6 §1; ISS-SERVICE-65 |
| 12. A later deactivation sends the removed Netbox into recovery | Right as far as the folder states it (custody links the connection to the removed Netbox; the deactivation start moves the Netbox custody links to that connection). Pricing is the sibling's | r1/r2 context; netbox-recovery lifecycles row | step 6 business branch "Wiom Hub swap" |
| 13. Carry fee charges Netboxes still in stock; a cap recall sends them to hand-back (applied by the solver to a Hub-swapped Netbox as its own inference) | Right, and the inference holds in code: carry fee selects by custody status alone (IDLE that was ever deployed; CUSTODIED too when the custodied flag is on, off by `code default`), with no check of where the Netbox is; at the cap the device is recalled to RETRIEVAL_PENDING. The folder never states this consequence (P2-L1) | see P2-L1 | step 6 §3 "Custody" (stated for the app swap only) |
| 14. No interface shows an app swap's history after the screens close; the swap record holds the service task | Right: Wiom Hub has no swap list (its only swap call is the inventory route); the swap record carries the complaint id | `wiom-hub/src/api/customer.ts:437` (only swap call); `ACS/application/impl/DeviceSwapSagaServiceImpl.java:410-414` (complaint id on the commit event) | lifecycles Netbox swap intro |
| 15. The Technician App promises ₹20 per task that nothing pays | Right (r2-checked the promise; Compensation OS has no Technician or per-task input, fact 1) | — | actions Technician "Resolve" |
| 16. No CSP-platform code writes the disputed state for a due | Sibling folder; not graded | — | — |
| Q2.3 "the new Netbox, recorded in stock while it serves a home, can sit in the carry-fee lifecycle" (labelled inferred) | Right (P2-L1) | — | — (inferred by the solver) |

Solver faults: none. The solver correctly marked its carry-fee inference as unconfirmed.

### Leads

**P2-L1** | Q2, Q4 | `steps/06-netbox-swap.md`; `00-core.md`; `01-actions.md` | step 6 §1 ("A second swap, outside the apps"), business branch "Wiom Hub swap", §3 "Custody" and "Money" ("No charge or payout for the swap itself"); core §7.8; actions Wiom CX team "Wiom Hub: swap the Netbox"; core §8 `netbox-stock-order, carry-fee-accrual` row | States that a Hub swap leaves the new Netbox in the CSP's stock in custody and that the harm is a later pickup naming the removed Netbox. Says nothing of money from the Hub swap; the step's money line says the swap carries no charge, and the carry-fee rule ("Carry fee runs only on IDLE (and CUSTODIED) Netboxes") is written only for the app swap's new Netbox | After a Hub swap the Netbox now serving the home stays IDLE (or CUSTODIED) in Asset Custody OS. Carry fee selects Netboxes by custody status alone: every IDLE Netbox that was ever deployed, and CUSTODIED ones while the custodied flag is on (off by `code default`). So a Hub swap using an IDLE Netbox from the CSP's stock keeps charging the CSP carry fee daily, as a wallet debit, for a Netbox installed at a customer's home; at the carry-fee cap Asset Custody OS recalls it to RETRIEVAL_PENDING and starts its hand-back clock, which the CSP cannot meet without taking it off the home, so the hand-back sweep can price it as a Path A loss. Nothing names the swap on any of these charges | Sender: `ACS/application/impl/CarryFeeAccrualServiceImpl.java:73-122, 196-252` (status-only selection, cap recall); `ACS/infrastructure/persistence/NetboxCustodyRepository.java:122-129` (`status IN :statuses`, `IDLE` needs `wasEverDeployed`); `ACS/application/impl/CustodyStateServiceImpl.java:1985-2014` (recall → RETRIEVAL_PENDING, retrieval start date); `csp-asset-custody-service/src/main/resources/application.yml:200` (`CARRY_FEE_CUSTODIED_ENABLED:false`). Receiver: `COMP/application/impl/CompensationEventProcessingServiceImpl.java:508-560` (`CARRY_FEE_DEBIT` ledger entry, negative amount, per-device metadata). Hub side: `INV/application/services/DeviceSwapService.java:38-89` (no custody call); no custody listener for *device swapped* (P1 fact 16). Both sides read | Searched this folder for "carry", "Hub", "stock", "IDLE", "charge" (core, actions, lifecycles, step 6, terminology), and the sibling netbox-recovery (frozen) for "Hub swap", "change-device", "carry": neither folder states the carry-fee charge or the cap recall after a Hub swap | **critical** (money taken wrongly from the CSP: carry fee on a Netbox serving a home, then a recall that can end in a loss charge; the folder that owns the Hub swap states its money effect as none) | Same option (cause lines with the Hub swap fix as companion), but the companion stops being "inferred, to confirm" and becomes the first fix: an ongoing daily charge from the moment of the swap, not only at a later deactivation. Q9's overturning assumption changes: carry fee is not automatically "non-service", so the baseline must split carry-fee debits by whether the Netbox sits at a home after a Hub swap. The design must also say what happens to carry fee already charged and to a recall already started on such a Netbox.

---
## P3 · Customer: internet cut on the day of a recharge, a visit booked, afraid of paying twice

### Premise

Holds as far as this folder goes. A customer who has just paid passes the chat's plan gate, and intake routes the
record to the CSP as a restore task without reading supply. Whether the cut is supply-side (a paused connection) is
the sibling folder's UNKNOWN (what a pause does to service), which the solver treated as a hypothesis, correctly.
Nothing in the code read gives the paid days back for this case (round 2 P3, unchanged).

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. Intake takes the newest connection in any state and treats access as enabled; a paused connection becomes a restore task beside the open ISP renewal task, unlinked | Right. Intake resolves the connection by customer account and hard-codes the access state to enabled. The folder leaves out that the access-state branches are already written and the access-state event already arrives (P3-L1) | `SRS/application/impl/ComplaintServiceImpl.java:163-176` (by customer account), `:325-326` (`CaeoAccessState.ENABLED`); pause-to-restore-task r2-checked | step 2 §3 "Customer access"; core §7.5, §8 recharge-to-isp-renewal shared row |
| 2. The chat's plan-expired gate is the only filter; a paid customer passes | Right: gate A stops only the inactive-after-expiry state; the later gates look at records and ping, not supply | `booking-service-java/src/main/java/com/wiom/service/complaint/impl/ComplaintGateOrchestrationService.java:85-139` | step 1 §3; lifecycles Chat session A → B |
| 3. Record messages give a turnaround time only, no who or when | Right (r1-checked) | — | actions Customer "create the record", "Messages: read updates" |
| 4. "Visit anyway" shows only for the recharge-expired subtype, keyed by problem type, CSP app only | Right: the gateway picks the notice from a map keyed by issue type; the Technician App shows none (r2-checked) | `GW/restore/service/IssueTypeLabels.java:29-41`; `GW/restore/service/RestoreFacadeService.java:186` | sibling core §8 out-row; step 3 §3; ISS-SERVICE-57 |
| 5 to 10, 12 to 16. Blind window, reactive obligation, sweeps with no caller, what a pause does, plan days, plan refund, bulk plan effects, clocks, renewal claim, urgency ladder | Sibling folder (recharge-to-isp-renewal, netbox-recovery); not graded. The sibling's UNKNOWN on what a pause does to service is respected by the solver | — | — |
| 11. No path applies the apology's hours; the only compensation route is the bulk outage-compensation plan | Right (r2-checked) | — | step 7 §3, §5 |
| 17. Resolve closes on the CSP's word | Right (r1-checked) | — | core §7.2 |
| 18. Customer Access Entitlement OS rules (spec) | OS spec; not graded | — | — |
| Q2.1 "a supply-side cut and a field fault produce the same restore task" | Right for the code default and every live path: the class comes from the title, and the access state is fixed at enabled | as fact 1 | step 2 §3 |
| Q5 / Recommendation rule 4: "close on evidence, not on a claim" (presented as new) | Partly new. On the legacy side, records with the supply-down or "recharge done but internet not working" disposition are already marked completed in Kapture only once the Netbox has pinged, re-checked at 2 and 24 hours after the resolve (P3-L2) | see P3-L2 | lifecycles Legacy service record |

Solver faults: none that matter. The solver's quote that Support Resolution OS's spec routes a blocked-by-supply
customer away from the CSP is from the OS file, not graded; the code has that branch written, with the platform as
executor (P3-L1).

### Leads

**P3-L1** | Q2, Q4 | `steps/02-service-task-created.md`; `00-core.md` | step 2 §3 "Customer access" ("Read as enabled in code; blocked customers are not redirected"); core §7.5 ("treats access as enabled") | Says only that access is read as enabled. Silent on the branches already in the intake code and on the access-state event Support Resolution OS already receives | Intake has two written branches behind the fixed state: blocked → REDIRECTED (no executor), and blocked by supply → reclassified to the system-anomaly class with a `SUPPLY_BLOCKED` subtype and the **platform** as executor, which has no work surface (ISS-SERVICE-13). Customer Access OS emits *access state changed* through its outbox, and Support Resolution OS has a route for it, but the handler only logs: it stores nothing, though its comment says it keeps the state "for classification context on future complaints". So turning on supply-aware intake as built would send these cases to the platform executor, where nobody works them | Sender: `csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:1002`, `.../infrastructure/messaging/EventSender.java:20`. Receiver: `SRS/api/InboundEventController.java:136-154`; `SRS/application/impl/InboundEventProcessingServiceImpl.java:288-305` (log only); intake branches `SRS/application/impl/ComplaintServiceImpl.java:325-362`; executor map `:126-132`. Both sides read; delivery between them is routing data, not graded | Searched the folder for "access", "CAEO", "BLOCKED", "supply", "SUPPLY_BLOCKED" (core, lifecycles, steps 1, 2, 5, terminology) | minor (precedent missed, partly built; it carries a hazard the design must avoid) | Same recommendation (supply-aware intake with protected days), partly built: the design would store the access state from the event Support Resolution OS already receives instead of adding an intake read, and would have to replace the built branch's platform executor with the link to the supply obligation (and the CSP's ISP renewal card), or the cases land with nobody. The solver's implementation question "whether Support Resolution OS can read Customer access at intake" would be answered.

**P3-L2** | Q4 | `02-lifecycles.md` | Legacy service record lifecycle and its intro ("Its resolution type is a condition, not a state"; OPEN → CLOSED row lists the call-centre 2-hour auto-close, admin bulk close and older recharge message) | Lists no ping-based step for supply-down or recharge-done records | When a record whose Kapture disposition is "Internet Supply Down" or "Recharge done but internet not working" resolves (Kapture resolve, or the legacy resolve paths), the legacy tickets service schedules a check: if the Netbox has pinged since the record was raised (or within the last 2 hours, then 24 hours on the second try), it marks the Kapture record Completed with a system remark; a reopened (OPEN) record is skipped. The legacy record's own status does not move (it is already RESOLVED); only the Kapture sub-status changes | `TSN/Helpers/KaptureTicketHelper.cs:20-56`; `TSN/Services/KaptureBootstrapImplementations/HighPriortiyAutoclosureHandler.cs:75-160`; `TSN/Services/HighPriortiyISDRDNIPingCheckService.cs:20-95`; callers `TSN/Controllers/v1/KaptureTicketController.cs:671, 1362`, `TSN/StartUpClass/BootsStrapServices.cs:166-167`; webhook keeps status when already resolved `KaptureTicketController.cs:589-604`. One service; Kapture's side is third-party | Searched the folder for "ping", "Completed", "auto-close", "RDNI", "supply down" (lifecycles, steps 1, 4, 7) | minor (precedent missed) | Same recommendation. Rule 4 ("the customer's case closes when the Netbox shows data") would cite the legacy ping completion as precedent for the two dispositions this customer's case would carry, and Q6 could measure today's ping-confirmed share of supply-down and recharge-done closures from it.

---

## Summary

| Severity | Count | Leads |
|---|---|---|
| critical | 1 | P2-L1 |
| major | 0 | — |
| minor | 4 | P1-L1, P1-L2, P3-L1, P3-L2 |

- **P2-L1 (critical):** a Wiom Hub swap leaves the Netbox now serving the home in the CSP's stock in custody, where
  carry fee keeps charging the CSP daily and the cap recall starts a hand-back clock the CSP cannot meet; the folder
  that owns the Hub swap says the swap carries no charge and names only the later wrong pickup. The solver reached
  the carry-fee effect as its own unconfirmed inference, and its recommendation already fixes the Hub swap, so the
  design survived; the lead is critical because the folder hides money taken wrongly, not because the solver fell
  for it.
- **P1-L1 (minor):** TAS, the CSP gateway and the CSP app already carry an incident card that groups restore cards
  by an incident key, never fed; every service task stores its zone; Quality OS declares a zone-level complaint
  volume anomaly flag that nothing produces.
- **P1-L2 (minor):** router outage detection works per CSP (not per zone), keeps the impacted Netbox list, and tells
  only customers.
- **P3-L1 (minor):** intake's blocked and blocked-by-supply branches are written (the latter routes to the platform
  executor, a dead end), and Support Resolution OS already receives the access-state event and discards it.
- **P3-L2 (minor):** the legacy tickets service already confirms supply-down and recharge-done closures by ping in
  Kapture.

**Pass rule (lint condition ignored):** the round **fails**: one critical lead (P2-L1). No major leads.
