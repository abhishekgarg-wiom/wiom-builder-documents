# Cross-folder leads · 2026-10-14 revise run (netbox-recovery, service-task-to-resolution)

Checker: independent cross-folder checker. Ground truth: `~/Claude/.workflow-context-runs/2026-10-08/src/` (code
paths below are relative to it). Read: the five cores, terminology files, the lifecycles each core §8 names, and the
steps behind the hand-offs that touch the two revised folders (netbox-recovery steps 1, 5; service-task-to-resolution
steps 1, 6; recharge-to-isp-renewal step 5; address-to-install's after-install chat row).

**Name check.** `lint-terms.py context/04-workflow-context --review` printed `0 error(s) in 5 folder(s)` and no
`TERMSPLIT:`, `LEGACY:` or `TERMDUP:` line. The two name splits below (`ROUTER_PICKUP_DAYS_AFTER_EXPIRY`, `GRACE`)
were found by reading: the lint misses the first because netbox-recovery lists three identifiers in one cell, and
the second because both rows sit in "Words that clash" tables.

Leads are for each folder's author to re-derive from code; no replacement text. Format per lead:
`file | section | what this folder says | what the other folder says, and where | what the code shows | code location (both sides) | severity`.

## Leads for service-task-to-resolution

| file | section | what this folder says | what the other folder says, and where | what the code shows | code location (both sides) | severity |
|---|---|---|---|---|---|---|
| `00-core.md`, `steps/06-netbox-swap.md`, `02-lifecycles.md` (Netbox swap) | Core §1 (covers `netbox-swap`) and §8 shared row with netbox-recovery; step 6 §1 ("The restore drilldown is the swap's only entry in either app"), §5; Netbox swap intro ("No other record holds the swap's history") | The only swap is the CSP app / Technician App swap through Support Resolution OS and Asset Custody OS | netbox-recovery holds a second swap path only in its register: ISS-NBREC-195 (High), "Wiom Hub swap never reaches custody … a later pickup names [the old Netbox]". No netbox-recovery main file mentions it, and its core §8 swap row says the Asset Custody swap "decides which Netbox a later pickup names" | Wiom Hub's customer detail has a "Swap NAS" action that posts to the inventory service's swap route. The inventory service asks the router service to change the Netbox and publishes *device swapped*, whose only consumer is the legacy installation tasks service. Nothing tells Asset Custody OS, so custody keeps the old Netbox DEPLOYED on the connection and the new one in stock, and a later deactivation start sends the removed Netbox into recovery. Neither folder's interface inventory lists the action (only address-to-install's Wiom Hub inventory names "NAS swap", as out of its scope) | `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerInfo.tsx:454-478`; `wiom-hub/src/api/customer.ts:434-437`; `inventory-service/src/main/java/com/wiom/inventory/infra/controller/PartnerDeviceController.java:64-67`; `inventory-service/src/main/java/com/wiom/inventory/application/services/DeviceSwapService.java:38-89`; only consumer of `device-swapped`: `installation/I2E1-WEB/Tasks/Constants/Constants.cs`. Other side: Asset Custody's swap saga, whose only caller is Support Resolution OS, `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/DeviceSwapSagaServiceImpl.java:346-389`; recovery start by current connection, `…/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:46-79` | **major.** Counterfactual: with the fact, a design that trusts custody to know which Netbox is at a home after a swap, or that fixes custody after swaps (the fix for ISS-SERVICE-42), must also route Wiom Hub's swap through Asset Custody OS or read the inventory service's swap audit. Without it the recommendation covers only the app swap, and the pickup still names the removed Netbox |
| `00-core.md`, `steps/07-reopen-and-after.md` | §2 Customer row ("an apology quoting extra internet hours … which no code in the snapshot applies"); §7.7; §8 `outage-flow` row ("Nothing today") | No code applies compensation to a customer; nothing on the outage side reaches a customer | netbox-recovery terminology §2 "bulk outage-compensation plan" and step 5 business branch "A plan given without payment": a staff route gives listed customers a free plan as outage compensation, through the same plan activation as a recharge | A staff portal route takes a list of customers with days and creates a free `outage_free_plan` plan (payable amount 0) on each, through the normal plan activation. That is outage compensation in days, not the resolution bucket's extra hours, so ISS-SERVICE-23 (High) stands; but a working route that applies compensation as plan days exists | `customer-java/src/main/java/com/wiom/controller/PortalController.java:68-128`; `customer-java/src/main/java/com/wiom/service/impl/PayGMigrationOrchestrationService.java:259-300` | minor, precedent missed: a design that applies the promised service-failure compensation would reuse this route or its plan activation rather than build one (owner question 4) |
| `02-lifecycles.md` | Netbox · Netbox custody, states table | DAMAGED "End state? Yes" | netbox-recovery (the lifecycle's home, `02-lifecycles.md` Netbox custody): DAMAGED "No … Only a warehouse return moves it on", with a DAMAGED → RETURNED row | The generic state machine gives DAMAGED no exit, but the warehouse return accepts every state except RETURNED, DAMAGED included | `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/NetboxCustodyStateMachine.java:121-122, 140-153` | minor |
| `SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md`, `02-lifecycles.md`, `steps/03-csp-works-task.md` | Terminology §1 "task scheduler" row; Restore urgency "Stays in step by"; step 3 §4 "Restore scheduler" | TAS's urgency marks run on "TAS's restore scheduler (on by code default)"; the terminology names only `AWS_SCHEDULER_ENABLED` and says TAS's same-named flag is a different setting (recharge-to-isp-renewal's "TAS scheduler") | netbox-recovery step 2 and Pickup badge: "TAS arms the badge timers only while its scheduler flag is on (off by code default)"; recharge-to-isp-renewal terminology "TAS scheduler … off by `code default`" | Both right, about two TAS settings: the per-task flag (`AWS_SCHEDULER_ENABLED`, fallback false) and the restore family's own flag (`RESTORE_SCHEDULER_ENABLED`, fallback true). The restore one has no terminology row, so a reader of both folders sees "TAS's scheduler: off" and "TAS's restore scheduler: on" with nothing saying they differ | `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:536, 543` | minor |

## Leads for netbox-recovery

| file | section | what this folder says | what the other folder says, and where | what the code shows | code location (both sides) | severity |
|---|---|---|---|---|---|---|
| `00-core.md`, `steps/01-pickup-raised.md`, `steps/03-field-recovery.md` | §8 shared row with service-task-to-resolution (`netbox-swap`): "it also decides which Netbox a later pickup names"; step 1 §6; step 3 §5 | Only the Asset Custody OS swap changes which Netbox a pickup names. ISS-NBREC-195 (High), the Wiom Hub swap that never reaches custody, is in the register only; no main file cites it | service-task-to-resolution, which covers the `netbox-swap` slug, describes only the app swap (major lead above) | As in that lead: Wiom Hub's "Swap NAS" changes the Netbox through the inventory service and never tells Asset Custody OS, so a later pickup names the removed Netbox | as in the service-task-to-resolution lead | minor (the fact is in the register and its home is the swap folder; this folder's §8 row and step 1 should not read as if the app swap were the only route) |
| `_maintainer/issues-register.md`, `steps/01-pickup-raised.md` | ISS-NBREC-196 (Critical); step 1 §6 | Its own Critical entry, cited first in step 1 §6 with "(ISS-SERVICE-42 in service-task-to-resolution)" | service-task-to-resolution register ISS-SERVICE-42 (Critical, step 06-netbox-swap): the same defect. Its cause is the swap's failure handling (Netbox swap: PROVISIONAL → FAILED with no remote reversal and no custody move), which lives in the swap folder | One defect, two registers. The deactivation handler fails the swap, then sends the Netbox still linked by current connection (the old one) into recovery | `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:46-79` | minor |
| `_maintainer/issues-register.md` | ISS-NBREC-147 · Customer status reads grace period forever · Medium | Its own Medium entry for the customer backend's never-ending grace status | recharge-to-isp-renewal register ISS-RECHARGE-29 (High), logged there by owner ruling TP-Q2: the same defect, rated High | One defect, two registers, two severities. The status route computes the grace period end and never compares today with it | `customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1038, 1096-1101` | minor |
| `02-lifecycles.md` | Customer · Customer status, states table | INTERNET_STOPPED and DISCONNECTED "reached in other workflows" | recharge-to-isp-renewal `02-lifecycles.md` Customer status: INTERNET_STOPPED "Defined; nothing writes it" (steps none); DISCONNECTED "Written only by the day-23 lapse event, which nothing schedules" (steps none) | The stored status is written only by the day-26, day-28, day-7 and day-23 processors and by the close with resolution picked; nothing writes INTERNET_STOPPED | `customer-java/src/main/java/com/wiom/model/WgStatus.java:7-15`; writers `customer-java/src/main/java/com/wiom/service/processor/CustomerEventT26Processor.java:258`, `CustomerEventT28Processor.java:234`, `CustomerEventR7Processor.java:96`, `CustomerEventR23Processor.java:136`, `customer-java/src/main/java/com/wiom/service/impl/TicketService.java:307` | minor |
| `NETBOX-RECOVERY-TERMINOLOGY.md` | §1 "grace period defaults" (`routerPickupDaysAfterExpiry`, `ROUTER_PICKUP_DAYS_AFTER_EXPIRY`, `DEFAULT_ROUTER_PICKUP_DAYS`) | Defines the identifier here, as "grace period defaults" | recharge-to-isp-renewal terminology §1 "grace period days" · `ROUTER_PICKUP_DAYS_AFTER_EXPIRY`. One identifier, two plain names. recharge-to-isp-renewal is upstream (core §8: it hands the lapse to this folder), so it is the home and this row links to it | This folder's meaning is the one the code bears out (per-plan value, fallback 15; 21 declared and read nowhere); the home's meaning is wrong (major lead there) | `customer-java/src/main/java/com/wiom/util/Constants.java:25`; `customer-java/src/main/java/com/wiom/util/PlanConstants.java:9`; `customer-java/src/main/java/com/wiom/service/impl/CustomerStateService.java:109-116` | minor (TERMSPLIT) |
| `NETBOX-RECOVERY-TERMINOLOGY.md`, `01-actions.md` | §4 Words that clash, `GRACE` → "grace period status"; Customer app: ask for a return ("customer status active or grace period") | Writes "grace period status" (and "grace period" in the action row) | recharge-to-isp-renewal terminology §1 "server status … the grace status", its §4 clash row writes "grace period" for `GRACE`, and step 5 writes "the grace status". The upstream folder has no single name | — | — | minor (TERMSPLIT; owner question 2) |
| `NETBOX-RECOVERY-TERMINOLOGY.md` | §2 "rescue": "Connection Lifecycle OS's event is *rescued* in `recharge-to-isp-renewal` terminology" | Points to recharge-to-isp-renewal for the event | recharge-to-isp-renewal terminology §2 "rescue · `CL_CONNECTION_RESCUED` · A pending deactivation reversed. See `netbox-recovery` terminology": it has no "rescued" row and points back here. The two rows point at each other, so the event has no home | — | — | minor (owner question 3) |
| `NETBOX-RECOVERY-TERMINOLOGY.md`, `02-lifecycles.md` | Terminology (no row); the Connection, Netbox custody and Customer access rows that use *deactivation started* and *connection deactivated* | Uses both event names with no terminology row and no link | service-task-to-resolution terminology §2 "connection deactivated", "deactivation started": "See `recharge-to-isp-renewal` terminology"; recharge-to-isp-renewal terminology §2 "deactivation started, connection deactivated (`service-task-to-resolution` links here)". This folder hands both events to service-task-to-resolution (core §8 Out row and shared swap row), yet is the only one of the three with no row | — | — | minor |

## Leads for recharge-to-isp-renewal

| file | section | what this folder says | what the other folder says, and where | what the code shows | code location (both sides) | severity |
|---|---|---|---|---|---|---|
| `steps/05-expiry-grace-period-lapse.md`, `RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` | Step 5 §3 "Grace period"; §4 lever "Day-15 lapse check · 15 days, code default; configurable by zone … · Engineering · When a pickup starts"; terminology "grace period days … days after plan end before it expects a pickup" | The pickup start follows a grace period value that can be configured by zone | netbox-recovery `steps/01-pickup-raised.md` §3 "Day-15 lapse check timing" and §4 levers ("Day-15 lapse check offset · Plan expiry plus 15 days (code default) · Customer backend release"; "Grace period shown · Per plan, else 15 days … no zone input · … not when the pickup starts, which the day-15 lapse check fixes"); its step 1 §7 reconciles owner ruling TP-N3 with the code | The day-15 lapse check is armed at plan expiry plus a literal 15 days, and the day-11 lapse event re-arms it at now plus a literal 4 days; neither reads the per-plan value or any zone. `ROUTER_PICKUP_DAYS_AFTER_EXPIRY` and the per-plan value feed only the grace period end the customer backend computes for its status and the customer state | `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:865-876`; `customer-java/src/main/java/com/wiom/service/processor/CustomerEventR11Processor.java:97-100`; `customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1038, 1096-1101`; `customer-java/src/main/java/com/wiom/service/impl/CustomerStateService.java:109-116` | **major.** Counterfactual: with the fact, a design that moves when a lapse becomes a pickup (per zone or per plan) needs a customer backend change that makes the day-15 lapse check and the day-11 lapse event read the grace period, not a setting change; and it must expect the shown grace period end and the pickup to differ for any plan not set to 15 (ISS-NBREC-110 (Medium)). The ruling stands as intent (owner question 1) |
| `steps/05-expiry-grace-period-lapse.md` | §3 "Grace period" and the §4 lever row | Cites "the netbox-recovery folder's issue on the configurable grace period" with no id | netbox-recovery register ISS-NBREC-260 · The grace period has no zone setting and two code defaults · Medium | — | — | minor (cite by id with severity) |
| `_maintainer/issues-register.md` | ISS-RECHARGE-39 (Critical) | Its own Critical entry; step 5 §6 already cites netbox-recovery's ISS-NBREC-81 as the hazard | netbox-recovery register ISS-NBREC-81 (Critical): the same defect; each entry names the other | One defect, two registers. The cause is Connection Lifecycle OS's customer-keyed deactivation start, which stores the customer-request reason for every start (netbox-recovery step 1's transition), and the customer backend's lapse request that sends it | netbox-recovery `_maintainer/sources.md` (ISS-NBREC-81 rows) | minor |
| `02-lifecycles.md` | Customer security deposit order, the → CLOSED row ("Every plan slice the customer backend creates (a recharge, an autopay debit, the install's first plan, a reward plan)") | Lists four plan sources | netbox-recovery `02-lifecycles.md` (same row) and step 5 business branch: a bulk outage-compensation plan staff give without payment also closes the order and the legacy pickup record and runs the rescue chain. This folder, the home of plans, never mentions that route | A staff portal route creates a free `outage_free_plan` plan through the same plan activation | `customer-java/src/main/java/com/wiom/controller/PortalController.java:68-128`; `customer-java/src/main/java/com/wiom/service/impl/PayGMigrationOrchestrationService.java:259-300` | minor (owner question 4) |
| `02-lifecycles.md` | Netbox · Netbox custody, states table | DAMAGED "End state? Yes" | netbox-recovery (home): "No … Only a warehouse return moves it on" | As in the service-task-to-resolution DAMAGED lead | `…/asset_custody/domain/service/NetboxCustodyStateMachine.java:121-122, 140-153` | minor |
| `00-core.md` | §8 "In · service-task-to-resolution (`restore-flow`)" row, second half ("a recharge-expired service task can be closed directly … 'Customer's recharge has expired — visit anyway'") | Treats the recharge-expired service task and its notice as coming in from service-task-to-resolution | service-task-to-resolution core §8 "In · recharge-to-isp-renewal": "Recharge-done and recharge-expired problems arrive as subtypes; a recharge-expired task tells the CSP app … to visit anyway". Both folders call this part "In"; the records (service task, restore task) stay in service-task-to-resolution and nothing comes back here | — | — | minor |

## Leads for address-to-install

| file | section | what this folder says | what the other folder says, and where | what the code shows | code location (both sides) | severity |
|---|---|---|---|---|---|---|
| `00-core.md` | §8 "Out · `netbox-recovery`" row | "The bound and deployed Netbox; the deposit amount …; a bind that cancels a pickup" | netbox-recovery core §8 "In · address-to-install (`install-task-lifecycle`)": "Install tries exhausted and a CSP-wide deactivation end never-installed connections the same way"; its step 1 "Not doors". This folder's own Connection row (PENDING_INSTALL → PENDING_DEACTIVATION on tries exhausted) does not name the crossing | Tries exhausted moves the connection to PENDING_DEACTIVATION and emits *deactivation started*; Asset Custody OS finds no DEPLOYED Netbox and starts no recovery (a bound, undeployed Netbox is logged and left) | `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:46-66` | minor |
| `02-lifecycles.md` | Netbox custody, the → DEPLOYED row ("from LOST, a loss-charge reversal request and the CSP's exposure count rises") | Count rises from LOST only, and is called "exposure count" | netbox-recovery `02-lifecycles.md` install row: "Outstanding Netbox Count rises by one from LOST or WRITTEN_OFF"; netbox-recovery terminology §4: "exposure" in identifiers → write Outstanding Netbox Count (a global term) | — | — | minor |
| `02-lifecycles.md` | Netbox custody, states table | DAMAGED "End state? Yes" | netbox-recovery (home): "No" | As in the service-task-to-resolution DAMAGED lead | `…/asset_custody/domain/service/NetboxCustodyStateMachine.java:121-122, 140-153` | minor |
| `01-actions.md` | "Customer app: use the chat after install", what the actor sees: "Net stopped" with a recharge button in the grace period | Quotes "Net stopped" | recharge-to-isp-renewal register ISS-RECHARGE-29 quotes the same banner as "Net inactive" | The English copy is "Net inactive"; the Hindi copy reads "net is stopped" | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt:785` | minor |

## Leads for booking-fee-to-address

| file | section | what this folder says | what the other folder says, and where | what the code shows | code location (both sides) | severity |
|---|---|---|---|---|---|---|
| `00-core.md` | §8 "Out · `netbox-recovery`" row ("Nothing here: a deposit paid on install day is refunded at a later exit there · Customer security deposit order") | Names the deposit as what crosses to netbox-recovery | netbox-recovery core §8 has no row from this folder about the deposit (its deposit row names address-to-install, `install-security-fee-payment`). Its "In · booking-fee-to-address" row is "A booking cancel after a CSP accepted ends a never-installed connection, which then looks like a closing with no Netbox to recover". This folder's Connection lifecycle has that move (PENDING_INSTALL → PENDING_DEACTIVATION on a cancel), but no hand-off row names it | The cancel moves PENDING_INSTALL → PENDING_DEACTIVATION and emits *deactivation started*; Asset Custody OS finds no DEPLOYED Netbox and starts nothing | `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1026-1076`; `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:46-66` | minor |

## Owner questions

1. **When does a lapsed customer's Netbox pickup start, and does it follow the grace period?**
   - *Today:* after a plan ends, the customer app and the customer backend's status work out a grace period end
     from the plan (15 days unless the plan says otherwise). The Netbox pickup starts 15 days after plan end
     whatever the plan says; no zone has its own value. A plan set to, say, 10 or 21 days tells the customer one
     end date while the pickup starts on another.
   - *Unclear:* your ruling of 2026-10-14 calls the grace period a configurable parameter that may differ by zone.
     netbox-recovery states the code (pickup fixed at 15 days, grace period per plan only, no zone) and records the
     ruling as intent; recharge-to-isp-renewal states the pickup start itself as "configurable by zone".
   - *Options:* (a) both folders describe the code as it is and keep the ruling as the intended direction, listing
     "per-zone grace period that also moves the pickup" as a code change (recharge-to-isp-renewal step 5 and its
     terminology change; netbox-recovery stays); (b) keep recharge-to-isp-renewal's wording, which a solver will
     read as a setting that already moves the pickup (no folder changes, the two folders keep disagreeing).
   - *Recommendation:* (a).
   - *Blocks:* no; it blocks only the recharge-to-isp-renewal fix of the major lead above.
   (`CUSTOMER_TIMELINE_R15`, `ROUTER_PICKUP_DAYS_AFTER_EXPIRY`, `routerPickupDaysAfterExpiry`, ruling TP-N3)

2. **What do the folders call the status a customer is shown from the day after the plan ends?**
   - *Today:* from the day after expiry the customer app shows the internet as inactive with a recharge button,
     and the customer backend keeps reporting that status with no end until the deposit refund order changes.
   - *Unclear:* recharge-to-isp-renewal, the home by hand-off direction, calls it "the grace status" in its
     terminology and step 5 but tells writers to write "grace period" in its clash table; netbox-recovery calls it
     "grace period status". "Grace period" alone is the global term for the 15 days, so it cannot also name the
     status.
   - *Options:* (a) "grace period status" in recharge-to-isp-renewal's terminology, netbox-recovery links to it
     (one row each changes); (b) "grace status" in both (netbox-recovery's clash row and actions row change);
     (c) leave both (two names for one value).
   - *Recommendation:* (a): it says what it is meant to mark and does not clash with the global term.
   - *Blocks:* no. (`GRACE`, server status)

3. **Which folder defines "rescue" (a recharge or cancel that calls off a pickup)?**
   - *Today:* a customer who recharges after the pickup started keeps the connection and the Netbox, and the CSP's
     pickup is cancelled.
   - *Unclear:* recharge-to-isp-renewal's row says "see netbox-recovery terminology"; netbox-recovery's row says the
     event is defined in recharge-to-isp-renewal. Each points at the other, so no row defines the event. By the
     shared-words rule the upstream folder (recharge-to-isp-renewal, which sends the recharge) would be the home,
     but the rescue's gate and effects are all netbox-recovery's step 5.
   - *Options:* (a) netbox-recovery is the home (it drops its pointer and defines the event; recharge-to-isp-renewal
     keeps its link); (b) recharge-to-isp-renewal is the home (it defines the event; netbox-recovery's row links).
   - *Recommendation:* (a): one row changes and the definition sits with the rules it names.
   - *Blocks:* no. (`CL_CONNECTION_RESCUED`, `DEVICE_RESCUED`)

4. **Where does staff's free outage plan belong?**
   - *Today:* staff can give a list of customers free plan days for an outage. Each free plan acts like a paid
     recharge: it closes the customer's deposit refund order, closes the pickup record of that connection, and
     calls off a running pickup. Separately, customers are promised extra internet hours after a service failure
     that nothing gives them.
   - *Unclear:* only netbox-recovery describes the route. It creates a plan (recharge-to-isp-renewal's subject), as
     outage compensation (service-task-to-resolution's promise and the `outage-flow` slug, which has no folder).
   - *Options:* (a) recharge-to-isp-renewal is the home (plans), netbox-recovery and service-task-to-resolution link
     to it; service-task-to-resolution names it as a precedent for the unapplied compensation; (b) leave it in
     netbox-recovery and add links from the other two; (c) wait for an `outage-flow` folder.
   - *Recommendation:* (a).
   - *Blocks:* no. (`bulkClaimFreeTrial`, plan code `outage_free_plan`)

## Hand-off pairs checked and found right

Both sides read; record, owner, moment and what crosses agree (code read where marked).

- **recharge-to-isp-renewal → netbox-recovery (lapse, rescue, plan closes the order, recharge closes the legacy
  pickup record).** recharge §8 Out ↔ netbox §8 In. The day-15 lapse check's arming (plan expiry plus 15 days, re-armed
  by the day-11 lapse event four days on, only while not paid) agrees in netbox step 1 and recharge step 5 and the
  terminology; code: `InternetPlanProcessor.java:865-876`, `CustomerEventR11Processor.java:97-100`. "The legacy
  record close on recharge closes pickup and cash-collection records of the recharged NAS ID only" agrees across
  netbox, recharge and service.
- **netbox-recovery → recharge-to-isp-renewal (a rescue landing PAUSED opens ISP renewal work; a pickup start
  closes none).** netbox §8 Out ↔ recharge §8 In; the Customer access move, the reactive supply obligation and its
  entitlement condition agree; code: `csp-customer-access-service/…/InboundEventProcessingServiceImpl.java:313-410`.
  TAS's deactivation-started cancel being unsubscribed agrees (netbox step 1 §5; recharge ISP renewal task CANCELLED row).
- **netbox-recovery ↔ service-task-to-resolution (the app swap).** Both §8 rows: a committed swap sends the old
  Netbox to Netbox custody: RETRIEVAL_PENDING with a fresh hand-back clock and clears its links; the new one goes
  DEPLOYED with carry-fee accrual zeroed and its value kept; a deactivation start fails a live swap before custody
  moves. Code: `DeviceSwapSagaServiceImpl.java:346-389`, `InboundEventProcessingServiceImpl.java:46-79`. A swapped-in
  Netbox can be rescued (the recovery start copies its current connection to the last connection, `:77`). The gap
  is the Wiom Hub swap (major lead).
- **netbox-recovery → service-task-to-resolution (warehouse return ends the connection; open service tasks become
  unresolvable).** netbox §8 Out ↔ service §8 shared row and service's Connection row; both say the paths that pass
  through PENDING_DEACTIVATION in one request send no *deactivation started* (code: Connection Lifecycle OS's
  warehouse-return handler publishes only *connection deactivated*), which service-task-to-resolution records as
  ISS-SERVICE-34 (Medium). netbox calls the row Out, service Shared; both readings fit.
- **CSP reassignment (no slug).** netbox and service-task-to-resolution both say no code sends the reallocation,
  and neither a pickup nor a service task moves.
- **address-to-install → service-task-to-resolution (after install).** address §8 Out ↔ service §8 In: the
  after-install chat starts service intake; the installation-defect class with a 24-hour deadline and no title
  mapped agrees with service's Measures and clocks.
- **service-task-to-resolution → recharge-to-isp-renewal (plan-expired gate).** service §8 Out ↔ recharge §8 In.
- **service-task-to-resolution ↔ recharge-to-isp-renewal (a connection paused for a missed ISP renewal).** Both
  shared rows agree (intake treats access as enabled; nothing links the restore task and the ISP renewal task).
- **address-to-install → netbox-recovery (the bind, the deposit amount).** address §8 Out ↔ netbox §8 In rows: the
  bind of a Netbox under recovery cancels its pickup; DEPLOYED → DEPLOYED for a second home agrees, citing
  ISS-INSTALL-07 (Critical) from netbox step 1, which resolves to a Critical, confirmed entry.
- **Exit (`csp-exit-journey`, `platform-initiated-exit`, no folder).** netbox, service, address and recharge rows
  describe different effects of one exit and do not contradict each other.

## Shared lifecycles checked and found right

- **Connection (Connection Lifecycle OS), five folders.** Same six states in every folder. Transitions that two
  folders both describe agree on trigger and condition: the customer-keyed start (exactly one ACTIVE or PAUSED
  connection; reason customer request), the rescue (ACTIVE when a window is in the future, else PAUSED), the
  warehouse return (passes through PENDING_DEACTIVATION in one request), the custody reconfirm (names no connection
  for a Netbox lost through recovery), the cancel (REQUESTED → DEACTIVATED, PENDING_INSTALL → PENDING_DEACTIVATION,
  code at `InboundEventProcessingServiceImpl.java:1026-1076` in Connection Lifecycle OS), and the pause timer
  removed in code.
- **Netbox custody (Asset Custody OS), four folders.** Same thirteen states; transitions agree (swap, deactivation
  start, rescue, install, bind). Only DAMAGED's end-state mark differs (leads above).
- **Customer access and Connection copy (Customer Access Entitlement OS), three folders.** Same states; the first
  activation, the rescue moves, the deactivation moves and "no supply obligation closes when the connection ends"
  agree.
- **Customer status (customer backend), two folders.** Same seven values; REMOVED by a close with resolution picked
  agrees (code: `TicketService.java:307`). Only netbox-recovery's step marks for INTERNET_STOPPED and DISCONNECTED
  differ (lead above).
- **Customer security deposit order (customer profile service), two folders.** Same six values; "every plan closes
  the account's order, whatever its status" agrees; CLOSED is not an end state in either.
- **Legacy pickup record and Legacy service record (legacy tickets service).** One status field on two record types;
  both folders list the same three values (OPEN, RESOLVED, CLOSED; code `tickets-service-net/i2e1-tickets/Tickets/Models/Ticket.cs:99-101`)
  and neither calls CLOSED an end state.

## Shared defects checked

Every cross-folder Critical id cited in a main file resolves to a Critical, non-withdrawn entry in its owning
register: ISS-SERVICE-42, ISS-INSTALL-07, ISS-NBREC-81, ISS-RECHARGE-12, -34, -48, ISS-BOOKING-04, -18, -20, -22,
-76, ISS-INSTALL-01, -04, -12, -13, -15, -17. Three defects sit in two registers (leads above): ISS-NBREC-196 /
ISS-SERVICE-42, ISS-NBREC-81 / ISS-RECHARGE-39, ISS-NBREC-147 (Medium) / ISS-RECHARGE-29 (High).
