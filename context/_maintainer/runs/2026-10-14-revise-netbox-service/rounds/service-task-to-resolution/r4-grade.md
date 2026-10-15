# Round 4 grade: service-task-to-resolution

Grader run 2026-10-15. Rubric: `skills/product/workflow-context/RUBRIC.md`. Folder graded:
`context/04-workflow-context/service-task-to-resolution/` (core, actions, lifecycles, steps, terminology; not
`_maintainer/`), unchanged since commit 2fd8288 (`git diff --stat 2fd8288 HEAD` on the folder is empty). Sibling
folders: the frozen copies at commit 2fd8288. Ground truth: code snapshots under
`~/Claude/.workflow-context-runs/2026-10-08/src/`.

Path prefixes used below (all under `src/`):
- `SRS` = `csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/`
- `TAS` = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/`
- `ACS` = `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/`
- `COMP` = `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/`
- `Q` = `csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/`
- `INV` = `inventory-service/src/main/java/com/wiom/inventory/`
- `TSN` = `tickets-service-net/i2e1-tickets/Tickets/`
- `IVR` = `ivr-service/src/main/java/com/wiom/customer/inbound/`

Verdicts: **Right**, **Partly**, **False**. "r1/r2/r3-checked" means an earlier round's grader read that code under the
condition named there; it is not re-opened unless said. Facts the solver took from OS specs, global files or sibling
folders are not graded. The problems file numbers them N1 to N3; the solver's P1 = N1, P2 = N2, P3 = N3. **N1 is the
regression problem**: round 3's failing problem (its P2, critical lead P2-L1) re-asked word for word.

---

## P1 (N1, regression) · CSP owner: the wallet dips after service work, nothing says which task cost what

### Regression check: round 3 P2-L1 (critical)

**Fixed.** Round 3 found that the folder stated a Wiom Hub swap's money effect as none, while carry fee keeps charging
the CSP for the Netbox now at the home and the cap recall starts a hand-back the CSP cannot meet. The folder now states
it in step 6 (§1 "A second swap, outside the apps", the exits table, the business branch and its second sequence
diagram, §3 "Custody" and "Money", §4 levers for the custodied switch, threshold and cap, §5 other workflows, §6 hazard
ISS-SERVICE-65), core §2 CSP owner row, §5 router row, §7 items 7 and 8, §8 netbox-recovery Shared row and
`netbox-stock-order, carry-fee-accrual` row, 01-actions "Wiom Hub: swap the Netbox", and 02-lifecycles Netbox swap and
Netbox custody intros. Re-read against code under these conditions: the new Netbox IDLE and ever deployed, and
CUSTODIED with the custodied carry-fee switch at its `code default` (off) and on.

- Hub side: the inventory route calls the Netbox remote service, moves its own device records, writes the swap
  audit and publishes *device swapped*; nothing calls Asset Custody OS (`INV/application/services/DeviceSwapService.java:38-89`).
  The only subscriber to *device swapped* in the snapshot is the legacy installation service (searched every repo
  for `device-swapped|INVENTORY_DEVICE_SWAPPED|DeviceSwapped`: `installation/I2E1-WEB/Tasks/Utilities/RabbitMq/RabbitMqListenerService.cs`
  and its config only). Asset Custody OS's older `/events/asset-custody/device-swap` handler takes Support Resolution
  OS's DEVICE_SWAP only and is marked dead (`ACS/api/InboundEventController.java:108-117`; `csp-asset-custody-service/docs/os/csp-asset-custody-service-agent-decisions.md:273`).
- Carry-fee side: the daily run selects by custody status alone, IDLE needing `wasEverDeployed`, CUSTODIED only while
  `carry-fee-custodied-enabled` is on (`ACS/application/impl/CarryFeeAccrualServiceImpl.java:79-81, 106-148`;
  `ACS/infrastructure/persistence/NetboxCustodyRepository.java:122-129`; `ACS/domain/service/CarryFeeEligibility.java`;
  `csp-asset-custody-service/src/main/resources/application.yml:171-172, 200`); the free allowance and displacement
  are as step 6 says (`CarryFeeAccrualServiceImpl.java:356-418`); at the cap the recall moves IDLE or CUSTODIED to
  RETRIEVAL_PENDING with initiator SYSTEM, "never cancellable" (`ACS/application/impl/CustodyStateServiceImpl.java:1985-2045`);
  the hand-back sweep reads status and retrieval start date only and emits LOST (`CustodyStateServiceImpl.java:627-663`).
  Receiver: Compensation OS's carry-fee debit (r3-checked, `COMP/application/impl/CompensationEventProcessingServiceImpl.java:508-560`).
  Both sides read.

One residue: the core states the Hub-swap carry fee without the condition step 6 carries (P1-L1, minor).

### Premise

Partly false, and the solver said so. No service task carries a payout or charge (Compensation OS's inputs re-seen:
`COMP/application/CompensationEventProcessingService.java:13-50`; it also prices a damage classification, but that
route has no caller, which the sibling netbox-recovery folder holds). The dips the owner sees can come from a Hub
swap's carry fee and recall, a removed Netbox's hand-back lapsing to LOST, or a Bonus that never arrives.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. No payout or charge per service task; Compensation OS reads no service-task, restore or swap event | Right (r3-checked; inputs re-seen) | `COMP/application/CompensationEventProcessingService.java:13-50` | core §2, §7.7; step 3 §3; step 4 §3; step 6 §3 "Money" |
| 2. Technician App promises ₹20 per task, which nothing pays | Right (r2/r3-checked) | — | actions Technician "Resolve" |
| 3. App swap entry is a remote flag off by `code default`; the Hub swap is the only swap on the main path | Right (r3-checked) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt:29-39` | core §7.8; step 6 §1 |
| 4. Hub swap moves no custody, swap, service-task or restore record; writes the swap audit; emits *device swapped*, read only by the legacy installation service; checks neither Netbox's status; tells nobody | Partly. All right except "checks neither Netbox's status": the route refuses a new Netbox in transit (a status check); only the "in use" checks on both Netboxes are commented out, so a typed identifier can still act on another home's Netbox (P1-L2) | `INV/application/services/DeviceSwapService.java:41-62` (in-transit check `:56-58`; commented checks `:48-50, 59-61`), `:63-89` | actions Wiom CX team "Wiom Hub: swap the Netbox" (its truth column; its own refusal list names "a new one in transit"); step 6 §2 branch |
| 5. After a Hub swap carry fee charges the new Netbox as stock past the threshold (7 days), takes a free-allowance slot or a unit a day as a wallet debit; at the cap (25) the recall to RETRIEVAL_PENDING the CSP cannot cancel; the sweep then LOST and Path A; nothing names the swap | Partly. Right for an IDLE new Netbox that was ever deployed, and for a CUSTODIED one only while the custodied switch is on. A CUSTODIED new Netbox (stock received and never installed) is neither charged nor recalled under the `code default`, so it costs the CSP nothing. Step 6 §3 says this; the core rows the solver also cited do not (P1-L1). After the threshold the first charge waits for a cadence date (`CarryFeeAccrualServiceImpl.java:313-336`), which is netbox-recovery's to state | see the regression check above | step 6 §3 "Money" (conditional); core §2 CSP owner row and §7.8 (unconditional) |
| 6. App swap commit: old DEPLOYED → RETRIEVAL_PENDING, new CUSTODIED/IDLE → DEPLOYED; DEPLOYED never charged; the new Netbox's carry-fee state left in place | Right | `ACS/application/impl/DeviceSwapSagaServiceImpl.java:349-395`; the accrual query excludes DEPLOYED (`NetboxCustodyRepository.java:122-129`) | lifecycles Netbox custody; step 6 §3 "Custody" |
| 7. Hand-back sweep: RETRIEVAL_PENDING → LOST past the window, read from state and start date alone | Right on the custody side; the Path A price is the sibling's | `CustodyStateServiceImpl.java:627-663` | lifecycles Netbox custody row; step 6 §3 |
| 8. Path A from the wallet after a cool-off; Path B from the Security Deposit | Sibling (netbox-recovery); not graded | — | — |
| 9. Deduction breakdown, Netbox tab charge lists, daily deduction notice behind a remote flag | Sibling; not graded | — | — |
| 10. Quality screen shows counts only; restore screens show no earnings or quality impact | Right (r2-checked) | — | actions CSP owner "see the quality status", "open the restore task" |
| 11. An open task counts only once a breach signal makes its row; the TAT breach timer is on the callback scheduler, off by `code default` | Right (r2-checked) | — | lifecycles Measures and clocks; step 5 §3 |
| 12. A deactivation's unresolvable end counts as a long-open breach unless excluded | Right (r2-checked) | — | lifecycles Measures and clocks |
| 13. Ratings credited to the customer's current CSP, every post counted | Right (r1/r2-checked) | — | actions Customer "rate the resolution" |
| 14. One failing metric loses the Bonus; verdict reaches Compensation OS only with the emission switch on; verdicts and Bonuses final | Right (r2-checked) | — | lifecycles "Quality verdict", "Bonus hand-off" |
| 15. Outstanding Netbox Count's states; Netbox credit | Sibling; not graded | — | — |
| 16. Reversal by the scan route picks the newest due for any CSP or kind | Sibling; not graded | — | — |
| Q4 "Quality OS: a committed swap updates the connection's Netbox type" | Right | `Q/api/InboundEventController.java:241-247` (swap-committed route) | lifecycles Netbox swap PROVISIONAL → COMMITTED |

Solver faults: none that matter. The solver applied the unconditional core wording ("carry fee charges the CSP daily
for the Netbox now at the home") in Q2.2 and FACTS 5, which is the core's slip (P1-L1), not a misreading.

### Leads

**P1-L1** | Q2, Q4 | `00-core.md` | §2 CSP owner row ("a Wiom Hub swap made for the case leaves it paying carry fee for the Netbox at the home and facing a recall it cannot meet"); §7 item 8 ("so carry fee charges the CSP daily for the Netbox at the home, the carry-fee cap recall sends it to a hand-back…"); §8 `netbox-stock-order, carry-fee-accrual` row ("so carry fee charges it and the cap recall takes it") | States the Hub swap's carry fee and recall as following every Hub swap. Step 6 §3 carries the condition; the core, which a solver reads in full first, drops it | Carry fee and the cap recall reach the Netbox now at the home only when custody holds it IDLE and it was ever deployed (a Netbox back in stock after an earlier install), or CUSTODIED while the custodied carry-fee switch is on (off by `code default`). A Hub swap using never-installed stock costs the CSP nothing under the `code default`; its harm is only the wrong Netbox in custody and a later pickup of the removed one | Sender: `ACS/infrastructure/persistence/NetboxCustodyRepository.java:122-129` (`n.status <> 'IDLE' OR n.wasEverDeployed = true`); `ACS/application/impl/CarryFeeAccrualServiceImpl.java:79-81` (CUSTODIED only with the flag); `ACS/domain/service/CarryFeeEligibility.java`; `csp-asset-custody-service/src/main/resources/application.yml:200`. Receiver: `COMP/application/impl/CompensationEventProcessingServiceImpl.java:508-560` (r3-checked). Hub side: `INV/application/services/DeviceSwapService.java:38-89`. Both sides read | Searched core, actions, lifecycles and step 6 for "IDLE", "ever deployed", "CUSTODIED", "custodied switch": the condition is in step 6 §3 and §4 only | minor (the design survives: the solver's recommendation fixes every Hub swap's custody whatever the new Netbox's state) | Same recommendation (B: merge the swaps, plus cause lines and the per-task quality line). Q9's overturning assumption and the first data query would split Hub swaps by the new Netbox's custody state at the swap (IDLE ever deployed against CUSTODIED), since only the first kind is charged under the `code default`, and the one-time correction's money scope would be limited to those Netboxes (and to CUSTODIED ones for any period the switch was on).

**P1-L2** | Q2 | `01-actions.md` | Wiom CX team, "Wiom Hub: swap the Netbox", truth column ("the server checks neither Netbox's status, so a typo can act on another home's Netbox") | Says no status is checked, while the same row's refusal list names "a new one in transit" and step 6 §2's branch says the route checks "that the new one is not in transit" | The route refuses a new Netbox whose inventory status is in transit; the checks that the old Netbox is in use and the new one is not are commented out. The hazard the row draws holds: an old identifier from another home, or a new one installed elsewhere, passes | `INV/application/services/DeviceSwapService.java:48-50, 56-58, 59-61`. One service (the inventory route); Wiom Hub's call r3-checked | Searched actions and step 6 for "transit", "status" | minor | Same recommendation. The design's guard list ("Asset Custody OS's guards refuse a Netbox not DEPLOYED on this connection") is unchanged; the Q8 case would say "today the route checks only that the new Netbox is not in transit".

---

## P2 (N2) · Wiom CX team: the same customer calls a third time this week, and nobody can tell if it is one fault

### Premise

Holds. Nothing the Wiom CX team sees ties three contacts to one case, and on the CSP platform side every legacy
notice becomes its own service task and card unless a resolved task sits inside the reopen window. One part of the
premise the folder hides: the helpline itself already counts a caller's calls and routes a caller it judges "high
pain" to its own queue (P2-L1), so "nobody above me knows" is true of the CSP platform, not of the call routing.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. Kapture panel shows address, pincode, Netbox and CSP, nothing of the service task, restore task, Technician or escalation | Right (r1-checked) | — | actions Wiom CX team, closing paragraph |
| 2. Wiom Hub's Network Diagnostics shows ping and device data; ties nothing to a record; which team uses it UNKNOWN | Right (r3-checked) | `wiom-hub/src/api/customer.ts:508-527` | actions "Wiom Hub: run network diagnostics"; core §9 |
| 3. A helpline call raises a Kapture half-record through the IVR service and the newer record service, which becomes a legacy record; it reaches the CSP only in the CSP queue with a mapped title | Right as far as it goes: every call of a registered caller is logged and published for a half-record with the queue's half-ticket config (`IVR/application/service/impl/CustomerIvrCallServiceImpl.java:58-96`). But which queue a call lands in is decided in code by the IVR's call flow, not unknown data alone (P2-L1) | as stated | actions Customer "Helpline call: report no internet"; step 1 §2 |
| 4. Call-centre intake is never de-duplicated; only field intake is | Right. Every legacy notice, new or reopen, sends a customer id and no connection, so Support Resolution OS takes the minimal path as call centre and skips the window | `TSN/Utilities/Utils.cs:557-655`; `SRS/application/impl/ComplaintServiceImpl.java:155-176, 213-217, 795-806`. Both sides read | step 2 §3 "De-duplication" |
| 5. A task is skipped only when a live task exists for the same record; a resolved task on the same connection, class and subtype inside the reopen window makes the new one a reopen | Right. The reopen candidate must be RESOLVED or CLOSED, so a task that ended UNRESOLVABLE, or one still ASSIGNED after the ladder cancelled its card, never links | `SRS/application/impl/ComplaintServiceImpl.java:227-280, 879-894` | lifecycles Service task (new) → INTAKE; Measures and clocks |
| 6. A Kapture reopen has no window and creates a new service task | Right. The 48-hour check runs only for the API and chat sources; the Kapture webhook reopens with its own source and notifies Support Resolution OS as call centre | `TSN/Services/TicketService.cs:1366-1398, 1400-1470`; `TSN/Controllers/v1/KaptureTicketController.cs:523-545`; `TSN/Utilities/Utils.cs:615-655` | actions "Kapture: reopen"; lifecycles Legacy service record RESOLVED, CLOSED → OPEN |
| 7. A reopen gets its own deadline; Quality OS ignores the reopen flag and lineage | Right (r2-checked) | — | lifecycles Measures and clocks "Deadline"; step 7 §3 |
| 8. The only repeat count in the code read is the customer backend's per-plan-cycle count of service-type records | **False.** The IVR service counts a caller's calls today and over the last 7 days and routes on them (P2-L1); Support Resolution OS stores a reopen count per lineage and a submission count per task, and the legacy record keeps its own reopen count with source and time per reopen (P2-L2) | see P2-L1, P2-L2 | step 7 §5 "Precedents" ("the only repeat-fault count in the code read") |
| 9. TAS's first response never reaches Support Resolution OS; tier 0 fires on any task still ASSIGNED; auto-reassignment cancels the card with no replacement; only TAS's outbox listener is missing | Right (r1/r2-checked) | — | step 5 §3; step 3 §3; lifecycles Restore task |
| 10. The platform executor has no interface; nothing reaches it on the main path | Right (r1/r3-checked) | — | actions Platform executor; core §7.4 |
| 11. The CSP is never told of an escalation or reassignment and sees a cancelled task as resolved | Right (r1/r2-checked) | — | core §7.10; actions CSP owner |
| 12. A CSP's Resolve never reaches the legacy record; no "resolved" message, no rating link | Right (r1-checked) | — | core §7.1; step 4 §2; step 7 §2 |
| 13. Resolve resolves whatever the connection check says; two subtypes checked | Right (r1-checked) | — | step 4 §3 |
| 14. The legacy duplicate check diverts only when another open record of the customer (same type, or both internet) has a live legacy CSP task | Right | `TSN/Controllers/v1/KaptureTicketController.cs:1016-1041`; `TSN/Services/TicketService.cs:2604-2638` | lifecycles Legacy service record "Duplicate check" |
| 15. A connection PAUSED after a missed ISP renewal becomes a restore task beside the open ISP renewal task, unlinked | Right (r2/r3-checked) | — | step 2 §3; core §8 |
| 16. Router outage detection keeps per-CSP Outages and tells only customers | Right for router outage detection (r3-checked). But the helpline does act on the per-Netbox outage flag: the IVR's call flow reads it from the same device-status route and routes an Outage call to its own stage, with a same-day call count (P2-L1) | `IVR/application/processor/callFlow/InstallationCompletedCallFLow.java:110-140`; `ivr-service/src/main/java/com/wiom/common/infra/client/router/RouterClient.java:9-11` | step 1 §2 "Outage hand-off" |
| 17. Support Resolution OS's routes accept any caller; the booking service's reopen route reopens any record for any account | Right (r1-checked) | — | step 2 §6; step 7 §6 |
| Q2.2 "a repeat while the first task is still open … the CSP gets a second card for the same home" | Right. TAS refuses a restore task only when one is live for the same service task and CSP, never per connection | `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:58-63` | lifecycles Restore task (new) → PENDING_ACCEPTANCE |

Solver faults: none. Q2.6 ("Nothing aggregates contacts per connection") is right for connections; its claim
"nothing counts repeat contacts for anyone who acts" came from fact 8's folder line.

### Leads

**P2-L1** | Q1, Q2, Q4 | `01-actions.md`; `steps/01-problem-raised.md`; `steps/07-reopen-and-after.md` | actions Customer "Helpline call: report no internet" ("Whatever the call flow plays (UNKNOWN in code)"; title and queue "from its per-queue data"); step 1 §2 branch "Helpline call" and "Outage hand-off" (the outage flag read by the legacy tickets service and Wiom Hub, "never uses it"); step 1 §5 ("The chat's same-issue reopen and the open-record check are the only duplicate guards on the customer side"); step 1 §7 (half-record title and queue UNKNOWN); step 7 §5 (only repeat count) | Treats the helpline's routing as data the folder cannot see, and says nothing on the customer side counts repeats or reads the outage flag except the chat | The IVR service decides each inbound call's queue in code. For an installed customer past the 5-day install grace period it fetches the caller's latest record, then routes **high pain**: an open record older than a set time (environment value, no default), at least 5 calls today, or calls on at least 5 distinct days in the last 7 (customerInboundConfig.yml values), counted per calling number from its own call log. Otherwise it branches on plan active, Netbox ping, the per-Netbox outage flag (with a same-day call count), and an open record (raised by IVR or by an agent, before or after a 240-minute follow-up time, with a call count since). Each stage name picks the queue config, which by call count picks the Exotel queue and the half-ticket config. So repeat callers already reach a distinct queue, keyed by phone number (not connection), calls only (not chat or Kapture records), at a threshold of 5 | Sender (the routing): `IVR/application/processor/callFlow/InstallationCompletedCallFLow.java:54-202` (pain check `:86-94`, outage `:123-140`, open-record branches `:169-202`); `IVR/application/dto/HighPainQueue.java:30-66`; `IVR/domain/repository/CustomerInboundCallLogRepository.java:28-45`; `ivr-service/src/main/resources/customerInboundConfig.yml:1-9`; `IVR/application/service/impl/CustomerIvrCallServiceImpl.java:58-96` (stage → queue config → Exotel queue and half-ticket). Receiver: Exotel and the queue data are outside the snapshot (data, not graded); the half-record path to Kapture is the folder's existing UNKNOWN. One side read | Searched the folder for "pain", "call count", "call flow", "queue", "outage", "repeat" (core, actions, lifecycles, steps 1, 2, 7, terminology) | minor (precedent missed: the recommendation's repeat escalation is partly built at the helpline) | Same option (B, rule-based linking and repeat escalation, shown to the agent as in A), partly built: the design would extend or reconcile with the IVR's high-pain routing (its counts, thresholds and queue) rather than describe repeat detection as absent, would key the count per connection across chat, Kapture and calls instead of per phone number, and would answer part of "which team" by naming whoever staffs the high-pain queue (a question for a person, but no longer a team with no surface). The Outage case (Q8) would cite the IVR's existing outage branch. Q9's question on the CX team's procedure would be partly answered by the stage-to-queue routing.

**P2-L2** | Q2, Q4 | `steps/07-reopen-and-after.md`; `02-lifecycles.md` | step 7 §5 "Precedents" ("The customer backend's per-plan-cycle count of service-type records is the only repeat-fault count in the code read"); lifecycles Service task intro (fields held: "… and the reopen lineage") and (new) → INTAKE row (field-intake de-duplication: "Skipped and the earlier task returned") | Says no other repeat count exists, and does not say what de-duplication records when it joins an intake | Support Resolution OS stores on each service task a **reopen count** (one more than its parent's, along the lineage) and sends it to Quality OS in the quality signal, and a **submission count**, raised by one each time de-duplication joins an intake to a live task (field intake only, so never on the live path). The legacy record keeps its own reopen count with the source and time of each reopen, and writes a system comment with it in the legacy tickets service (not to Kapture: the comment skips Kapture) | `SRS/application/impl/ComplaintServiceImpl.java:213-249` (submission count up on a duplicate; reopen count and lineage), `:282-300` (fields set); `csp-os-yaml/services/shared-libs/csp-event-contracts/src/main/java/com/wiom/event/contracts/support/ComplaintResolutionSignal.java:40` and `Q/domain/event/inbound/ComplaintResolutionSignal.java:30` (reopen count sent and received; Quality OS's use r2-checked as none); `TSN/Services/TicketService.cs:1400-1445` (legacy reopen count, `skipKaputreCommentCreation: true`). Both sides of the signal read | Searched the folder for "submission", "reopen count", "reopen_count", "repeat", "lineage" | minor (precedent missed) | Same recommendation. Rule 2's "a new field on the service task (contact count)" would reuse the submission count, which already means "contacts joined to this task", by routing call-centre intake through the join; rule 3 could read the reopen count Support Resolution OS already keeps per lineage. Q6's first query could read both counts instead of rebuilding them.

---

## P3 (N3) · CSP Admin: after a week of service visits, the Netbox count does not match what the team holds

### Premise

Holds, with the third answer the solver found: the record can be wrong with no Netbox lost (a Hub swap, a swap
failed after the provisional step). Custody knows only the CSP as holder; nothing records a team member against a
Netbox, so "which technician still has it" cannot be read from any record.

### Facts checked

| Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|
| 1. Custody records a CSP as holder; no record names the member | Right for custody and the swap record: no member field on either; the swap record keeps the CSP and, for a self-attestation, the caller's CSP as actor; the swap routes take only the CSP header | `ACS/infrastructure/persistence/DeviceSwapEntity.java:24-100`; `SRS/api/NetboxSwapController.java:42-92`; custody holder r3/sibling | sibling netbox-recovery; lifecycles Netbox swap |
| 2. Netbox tab contents | Sibling; not graded | — | — |
| 3. No interface shows an app swap after its screens close; the new Netbox's deploy at commit writes no audit row | Right, and the gap is wider: the commit writes no audit row and emits no custody-state-changed event for **either** Netbox, and gives the removed one no retrieval reason or initiator (P3-L1) | `ACS/application/impl/DeviceSwapSagaServiceImpl.java:349-418`; history read only from the audit log: `ACS/application/impl/CustodyStateServiceImpl.java:745-765` | lifecycles Netbox swap intro; Netbox custody CUSTODIED, IDLE → DEPLOYED row |
| 4. The Netbox detail shows a history with raw reason codes | Sibling; not graded (its source, the audit log, read for P3-L1) | — | — |
| 5. App swap flag off by `code default`; the Hub swap is the only swap on the main path, never reaches Asset Custody OS, leaves the old Netbox DEPLOYED and the new one in stock; only the swap audit holds it | Right (P1 regression check) | `INV/application/services/DeviceSwapService.java:38-89` | core §7.8; step 6 §1-3 |
| 6. Wiom Hub sends typed identifiers and the server checks neither Netbox's status | Partly (P1-L2): the new Netbox must not be in transit; the in-use checks are commented out | `INV/application/services/DeviceSwapService.java:48-61` | actions "Wiom Hub: swap the Netbox" |
| 7. App swap commit: old to RETRIEVAL_PENDING (hand-back clock), new to DEPLOYED, holder unchanged | Right | `ACS/application/impl/DeviceSwapSagaServiceImpl.java:366-395` | lifecycles Netbox custody |
| 8. Commits can be self-attested or automatic, both unchecked | Right (r1/r2-checked; commit reasons re-seen) | `DeviceSwapSagaServiceImpl.java:210, 234, 255` | lifecycles Netbox swap PROVISIONAL → COMMITTED |
| 9. A swap failed after the provisional step leaves the new Netbox at the home while custody keeps it in stock; the pickup names the old Netbox | Right: a deactivation start fails the live swap and marks it FAILED without touching either Netbox's custody, then recovery takes the Netbox custody holds DEPLOYED | `ACS/application/impl/InboundEventProcessingServiceImpl.java:59`; `DeviceSwapSagaServiceImpl.java:325-332, 420-431` | step 6 §2 "Connection deactivation starts mid-swap" |
| 10. A gate rejection comes after the hardware is changed; the gate saves "device replaced" first | Right (r1/r2-checked) | — | step 6 §2; §6 |
| 11. After a Hub swap carry fee charges the Netbox at the home as stock; the recall and the sweep end in Path A | Partly, as P1 fact 5: only for an IDLE ever-deployed new Netbox under the `code default` (P1-L1) | as P1 | step 6 §3 "Money" |
| 12. Hand-back sweep: RETRIEVAL_PENDING → LOST past the window, priced Path A | Right on the custody side (P1 fact 7); price sibling | `CustodyStateServiceImpl.java:627-663` | lifecycles Netbox custody |
| 13. TAS records the named Technician and the resolver; anyone in the CSP can act on a named task | Right. TAS keeps the named member's id and, for Resolve, the resolving user's id from the token and a role type, so the solver's query 5 can compare persons; ownership r1-checked (ISS-SERVICE-08) | `TAS/restore/infrastructure/persistence/ExecutionCandidateEntity.java:131-138`; `TAS/restore/application/impl/RestoreCandidateServiceImpl.java:194-199` | lifecycles Restore task |
| 14. Outstanding Netbox Count and Netbox credit | Sibling; not graded | — | — |
| 15. The custody scan needs a live scan session and a where-found note | Sibling; not graded | — | — |
| 16. Wiom Hub's diagnostics read a Netbox's ping from router outage detection's device-status route | Right (r3-checked) | `wiom-hub/src/api/customer.ts:508-527` | step 1 §2; actions "Wiom Hub: run network diagnostics" |
| Q2.4 "nothing checks custody against the field" | Right: Asset Custody OS has no ping or telemetry read on custody (its only liveness call is the swap check); its pattern sweep counts custody failures per CSP, not field readings | searched `ACS` for "ping", "liveness", "telemetry", "reconcil"; `ACS/application/impl/CustodyPatternServiceImpl.java:88-110` | core §7.9 |

Solver faults: none that matter.

### Leads

**P3-L1** | Q2, Q4 | `02-lifecycles.md`; `steps/06-netbox-swap.md` | lifecycles Netbox custody rows: DEPLOYED → RETRIEVAL_PENDING ("Clears its connection and customer; starts the hand-back clock …") and CUSTODIED, IDLE → DEPLOYED ("… no audit row"); Netbox swap intro ("no interface in the inventory shows it once the swap screens close"); step 6 §3 "Custody" | Says only the new Netbox's deploy lacks an audit row; silent on the removed Netbox's record | At an app swap's commit Asset Custody OS writes no custody audit row and emits no custody-state-changed event for either Netbox, and sets no retrieval reason, initiator or prior status on the removed one. The CSP-facing Netbox history is built from the audit log alone, so neither Netbox's history shows the swap, and the removed Netbox appears in RETRIEVAL_PENDING with nothing saying it came from a swap, which visit, or which service task. Only the swap record (with the service task id) holds the link | Sender: `ACS/application/impl/DeviceSwapSagaServiceImpl.java:349-418` (no `writeAudit`, no `CustodyStateChanged`; compare the cap recall's audit and event at `ACS/application/impl/CustodyStateServiceImpl.java:2003-2032`). Reader: `ACS/application/impl/CustodyStateServiceImpl.java:745-765` (timeline from the audit log only). The CSP gateway and app side of the history are the sibling's and were not re-read: one side read for the screen | Searched lifecycles, step 6 and actions for "audit", "history", "retrieval reason", "timeline" | minor | Same recommendation (A and B with C's safety net). Rule 5 ("the last event per Netbox") would cover both Netboxes, not only the new one, and rule 4's "taken out at [locality] on [date] during [member]'s visit" would have to be built from the swap record joined to TAS, since the removed Netbox's own custody row carries no cause today; the solver's implementation question "the Netbox detail's history source" would be answered (the audit log).

---

## Summary

| Severity | Count | Leads |
|---|---|---|
| critical | 0 | — |
| major | 0 | — |
| minor | 5 | P1-L1, P1-L2, P2-L1, P2-L2, P3-L1 |

- **Regression (N1, round 3's P2-L1, critical): fixed.** The folder now states that a Wiom Hub swap leaves the Netbox
  at the home in the CSP's stock in custody, where carry fee can charge it and the cap recall can lead to a Path A
  loss; code agrees on both sides. The only residue is that the core drops the condition step 6 carries (P1-L1).
- **P1-L1 (minor):** the core states the Hub swap's carry fee and recall unconditionally; they apply only to an IDLE
  ever-deployed new Netbox (or CUSTODIED with the custodied switch on).
- **P1-L2 (minor):** actions says the Hub route checks neither Netbox's status; it refuses a new Netbox in transit.
- **P2-L1 (minor, precedent missed):** the IVR service routes calls in code, including a "high pain" queue for repeat
  callers (5 calls a day, calls on 5 days in 7, or an old open record) and an outage branch reading the per-Netbox
  flag; the folder calls the call flow UNKNOWN and says the chat holds the only duplicate guards.
- **P2-L2 (minor, precedent missed):** Support Resolution OS keeps a reopen count per lineage and a submission count
  per task, and the legacy record keeps a reopen count; step 7 says the customer backend's count is the only one.
- **P3-L1 (minor):** an app swap's commit writes no audit row or custody event for either Netbox and leaves the
  removed Netbox with no retrieval reason, so the CSP's Netbox history never shows the swap.

**Pass rule (lint condition ignored):** the round **passes**: no critical lead and no major lead across the three
problems. The regression problem's critical lead is fixed.
