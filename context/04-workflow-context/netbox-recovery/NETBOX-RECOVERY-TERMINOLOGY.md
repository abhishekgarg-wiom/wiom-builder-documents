# Netbox Recovery: terminology

Status: DRAFT · As of: 2026-10-14 (terminology pass and the owner's rulings of 2026-10-14, global files v0.7) · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values.

Words this folder uses that the global files now define (v0.7), so they have no row here. Operational:
**Outstanding Netbox Count**, **UPI ID**, **grace period**, **IVR PIN**, **Technician App**, **Carry Fee Idle Days
Threshold** (`IDLE_THRESHOLD_DAYS`), **Top Up Deadline** (`topup_grace_deadline`). System: **IVR**,
**Customer Access Entitlement OS**, **bridge service**, **CSP notification service**, **Netbox remote service**, the
CSP exit stage names, **Unified Attention Framework** (UAF), **Home feed**, and the legacy systems in its section 9: **legacy tickets service** (which this folder used to
call "the legacy system"), **slot service**, **legacy task service**.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|
| day-15 lapse check | see `recharge-to-isp-renewal` terminology. Here: it raises a pickup unless the customer status reads paid | `CUSTOMER_TIMELINE_R15` |
| day-25 lapse event | see `recharge-to-isp-renewal` terminology. Here: an older lapse check that honours a hold date; only events queued before the day-15 lapse check replaced it | `CUSTOMER_TIMELINE_R25` |
| day-20 lapse event | see `recharge-to-isp-renewal` terminology. Here: it starts the day-25 chain, and no code schedules it | `CUSTOMER_TIMELINE_R20` |
| day-7 and day-11 lapse events | see `recharge-to-isp-renewal` terminology. Here: they re-arm the day-15 lapse check for any monthly recharge left unpaid; the day-24 event leads to them straight away for autopay on the version-two offering, and through the due chain for every other monthly recharge | `CUSTOMER_TIMELINE_R7`, `CUSTOMER_TIMELINE_R11` |
| day-24 event | see `recharge-to-isp-renewal` terminology. Here: scheduled on monthly recharges, it leads to the day-7 lapse event, directly or through the due chain | `CUSTOMER_TIMELINE_T24` |
| day-16 and day-19 lapse messages | Messages that quote a late fee | `PAYG_RENEWAL_POST_EXPIRY_R16_NEW_USER_EVENT`, `PAYG_RENEWAL_POST_EXPIRY_R19_NEW_USER_EVENT` (and the old-user pair) |
| version-two offering | An offering value on the customer's plan policy | `V2` |
| day-18 coupon event | see `recharge-to-isp-renewal` terminology. Here: monthly, it pays the home customer a share of Wiom Net sales on their Netbox | `CUSTOMER_TIMELINE_T18` |
| late-fee step-up | Raises a lapse order's late fee to the next tier | `LATE_FEE_EVENT` |
| archival | see `recharge-to-isp-renewal` terminology. Here: it follows a close as picked | `CUSTOMER_ARCHIVAL` |
| pickup deadline | Recovery start plus the pickup window (TAS) | — |
| payout cut-off | 30 days from recovery start (Compensation OS) | — |
| loss deadline | Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST, at recovery start plus the window (Asset Custody OS) | `RECOVERY_MAX_WINDOW_SECONDS` |
| hand-back window | Netbox custody: RETRIEVAL_PENDING → LOST, at hand-back start plus the window (Asset Custody OS) | `MAX_RETRIEVAL_WINDOW_DAYS` |
| write-off window | Netbox custody: RETRIEVAL_PENDING → WRITTEN_OFF (Asset Custody OS) | `WRITE_OFF_WINDOW_DAYS` |
| loss sweep, hand-back sweep, write-off sweep | Asset Custody OS runs that move every Netbox past its window | `evaluate-customer-recovery-timeout` and siblings |
| collection run | Payment Settlement OS's run that collects dues on a collection date | — |
| non-recovery value | The amount Asset Custody OS stamps on the Netbox and TAS shows (a deploy setting with no code default); not Compensation OS's ₹200 Path B charge | `CUSTOMER_NON_RECOVERY_SD_DEDUCTION_PAISE` |
| recovery payout amount | Compensation OS's payout rate | `RECOVERY_PAYOUT_AMOUNT_PAISE` |
| mark-lost states | The custody states Wiom Ops may mark lost | `OPS_CUSTODY_LOSS_STATES` |
| grace period days | see `recharge-to-isp-renewal` terminology. Here: a per-plan value, else 15 days (`code default`), with a second default of 21 declared and read nowhere; it sets the grace period the customer backend reports, never when the pickup starts, which the day-15 lapse check fixes at plan expiry plus 15 days | `routerPickupDaysAfterExpiry`, `ROUTER_PICKUP_DAYS_AFTER_EXPIRY`, `DEFAULT_ROUTER_PICKUP_DAYS` |
| Path B | A flat loss charge from the Security Deposit, for not recovered from customer | — |
| Path A | An age-band loss price, wallet first, for any other loss reason | — |
| rescue gate | Connection Lifecycle OS's checks before a rescue: PENDING_DEACTIVATION, a rescue-eligible reason, a prior customer-access state | — |
| customer request, pause exceeded | Connection deactivation reasons (Connection Lifecycle OS); the two a rescue accepts. Connection Lifecycle OS stores customer request for every start the customer backend sends, lapses included. The stored reason, not the request: the lapse deactivation request that carries it is in `recharge-to-isp-renewal` terminology | `USER_DEACTIVATION_REQUEST`, `PAUSE_DURATION_EXCEEDED` |
| not recovered from customer, hand-back timeout, Wiom Ops loss, CSP custody loss | Loss reasons on a LOST Netbox (Asset Custody OS); the first prices Path B, the others Path A | `NOT_RECOVERED_FROM_CUSTOMER`, `RETRIEVAL_TIMEOUT`, `OPS_MARKED_LOST`, `CSP_CUSTODY_LOST` |
| failed-pickup loss reason | The loss-reason value the CSP app's Netbox detail waits for before it shows its Security Deposit copy; the CSP gateway also reads it as Path B. Nothing in Asset Custody OS writes it | `PICKUP_FAILED` |
| rescued, CSP reported unable | Pickup task cancel reasons (TAS); a supersede also writes rescued | `RESCUED`, `CSP_REPORTED_UNABLE` |
| exit escalation, exit during recovery | A Pickup task cancel reason (TAS), and the custody retrieval reason TAS waits for to write it. Asset Custody OS's custody change event has no retrieval-reason field, so neither is ever written | `EXIT_ESCALATION`, `EXIT_DURING_RECOVERY` |
| CSP-started return, system return | Who started a hand-back (Asset Custody OS); only a CSP-started return can be cancelled | `CSP`, `SYSTEM` |
| not actionable by the CSP | A flag TAS sets at the final photo rejection | — |
| resolution picked, retained | Resolution types on a closed legacy pickup record; a close as picked, reported to the customer backend, is one of its two refund-release doors (the picked route is the other); retained releases nothing | `ROUTER_PICKED`, `RECOVERED` |
| report-unable reasons | The five reasons the CSP app offers on report unable: customer unreachable, customer refused, address not found, Netbox damaged, other. The same code values name install decline reasons in `address-to-install`, a different thing | `CUSTOMER_UNREACHABLE`, `CUSTOMER_REFUSED`, `ADDRESS_NOT_FOUND`, `DEVICE_DAMAGED`, `OTHER` |
| free allowance | How many Netboxes a CSP may hold in stock with no carry fee, computed monthly per CSP; one pool across IDLE and CUSTODIED. When it is full the oldest pays, and a Netbox leaves it at the age limit (set at deployment, no `code default`). Its states are the Carry fee lifecycle. This folder is its home; service-task-to-resolution uses it for a Netbox a Wiom Hub swap moved into a home | `FreeAllowanceService`; age limit `CARRY_FEE_MAX_UNDEPLOYED_DAYS` |
| custodied carry-fee switch | Asset Custody OS's switch that adds CUSTODIED Netboxes to the daily carry-fee run and its cap recall; off by `code default`, so the run charges only IDLE Netboxes that were ever deployed. This folder is its home | `CARRY_FEE_CUSTODIED_ENABLED` |
| charge dates | The days of the month on which Asset Custody OS starts charging a Netbox in PENDING_CADENCE: the 1st and 16th (`code default`). They only start charging; from then on, each daily carry-fee run charges it | `CADENCE_DAYS_OF_MONTH` |
| missed-run catch-up window | How many missed days one daily carry-fee run may still charge, 3 (`code default`); older missed days are never charged | `MISSED_RUN_CATCHUP_WINDOW_DAYS` |
| daily deduction notice | The CSP app's once-a-day warning of money about to be deducted, behind a remote flag (off by code default); its carry-fee line uses a remote-config daily rate (200 paise, code default) | `deduction_education_show`, `deduction_education_daily_carry_fee_paise` |

## 2. Business branches and actions

| Plain name | Who acts | Meaning | Identifier |
|---|---|---|---|
| report unable | CSP or Admin (TAS would take it from a Technician, but nothing in the Technician App opens its dialog) | Gives up a pickup; Netbox custody turns LOST at once | `CSP_REPORTED_UNABLE` |
| rescue | Customer, through a recharge or cancel | Moves the connection back to ACTIVE or PAUSED and the Netbox back to DEPLOYED. Connection Lifecycle OS's event is *rescued* in `recharge-to-isp-renewal` terminology. Asset Custody OS sends the same Netbox signal for a second purpose, a bind of a Netbox under recovery (bind in `address-to-install` terminology); TAS cancels the pickup on either | `CL_CONNECTION_RESCUED`, `DEVICE_RESCUED` |
| bind | CSP or Technician | see `address-to-install` terminology. Here: naming a Netbox under recovery on a new install cancels its pickup | `DEVICE_BOUND_TO_CONNECTION` |
| supersede | TAS | A new recovery start for the same Netbox cancels the older pickup task. Not the install supersede in `address-to-install` terminology, which cancels an install task | — |
| Blocked pickup correction | Wiom Ops user | Reopens a LOST or WRITTEN_OFF Netbox for recovery | `blocked-pickup` evaluate and confirm |
| mark lost | Wiom Ops user | Moves a Netbox to LOST at a Path A quote | `OPS_MARKED_LOST` |
| mark as lost | CSP | The CSP declares a Netbox in its stock or on hand-back lost; priced Path A on the CSP | `CSP_CUSTODY_LOST` (report-condition, lost) |
| self-revert | CSP, through the CSP gateway | Moves a LOST Netbox back to its earlier state with no scan, before any deduction; no readable app calls it | revert-condition |
| accept a self-drop | CSP | Takes a Netbox the customer brought; sends it to RETRIEVAL_PENDING as a system return | `CSP_CUSTOMER_RETURN_ACCEPTED` |
| custody scan | CSP | Confirms custody of a Netbox from the Netbox tab | `DEVICE_CUSTODY_RECONFIRMED` |
| hand-back | CSP or Asset Custody OS | Sends a Netbox from IDLE or CUSTODIED towards the warehouse | `DEVICE_RETURN_REQUESTED` |
| staff cancel | Customer backend | Cancels a pending deactivation for the customer, skipping the customer-access checks | — |
| carry-fee cap recall | Asset Custody OS | Sends a Netbox to hand-back when its carry fee reaches the cap | — |
| exit retrieval | Asset Custody OS, at CSP exit: S5 | Sends an exiting CSP's Netboxes to hand-back | `EXIT_STAGE_CHANGED`, `EXIT_TRIGGERED_RETRIEVAL` |
| deactivation started, connection deactivated | Connection Lifecycle OS | see `recharge-to-isp-renewal` terminology. Here: *deactivation started* fails any live Netbox swap, then sends the connection's Netbox into recovery; Connection Lifecycle OS sends *connection deactivated* when a warehouse return, or a custody scan that names the connection, ends it; it closes the customer access record, makes open service tasks on it unresolvable (ISS-SERVICE-66 (Critical, service-task-to-resolution)) and ends an open shifting request | `CL_DEACTIVATION_INITIATED`, `CL_CONNECTION_DEACTIVATED` |
| Netbox entered recovery | Asset Custody OS | The signal that opens a pickup task | `DEVICE_ENTERED_CUSTOMER_RECOVERY` |
| recovery confirmed | TAS, then Asset Custody OS | The signal that pays a recovery payout. TAS's version, which this folder calls TAS's customer-addressed recovery event, goes out on every move to Pickup task: COMPLETED and carries the customer id when TAS's lookup finds one; its fields match the picked route's request. Asset Custody OS's version names the connection, not the customer | `ES_NBREC_DEVICE_RECOVERY_CONFIRMED` (TAS), `DEVICE_RECOVERY_CONFIRMED` (Asset Custody OS) |
| picked route | Customer backend | The customer backend's second refund-release door: given a customer id and a Netbox, it frees the Netbox, revokes autopay, marks the whole account removed, schedules archival and releases the refund, the same release as a close as picked. It never reads or closes the legacy pickup record, checks no caller, and answers every failure with a success status. No subscription to it is in the code read | `POST /RouterPickup/ProcessRouterPicked` |
| loss reversal request, liability settled | Asset Custody OS | Ask Payment Settlement OS to reverse or close a loss charge | `CUSTODY_LOSS_LIABILITY_REVERSAL_REQUESTED`, `ASSET_LIABILITY_SETTLED` |
| CSP pickup, self-drop, warehouse return, internal team | Recovery method · Asset Custody OS | How a Netbox left CUSTOMER_RECOVERY_PENDING; the first three can pay | `CSP_PICKUP`, `CUSTOMER_RETURN`, `RETURNED_TO_WAREHOUSE`, `INTERNAL_TEAM`, `INTERNAL_TEAM_DIRECT` |
| by CSP, by third party | Warehouse returner type · inventory system and Asset Custody OS | Who handed the Netbox in | `RETURNED_BY_PARTNER` and `CSP`; `RETURNED_BY_RA` and `3PL` |
| bulk outage-compensation plan | Staff (team UNKNOWN), through the customer backend | A staff route that gives listed customers a free plan as outage compensation, through the same plan activation as a recharge, so it closes the order and the legacy record and runs the rescue chain. The free-trial and free-plan claims beside it have no caller in the code read | `bulkClaimFreeTrial` (`claimFreeTrial`, `claimFreePlan`) |
| legacy record close on recharge | Customer backend | see `recharge-to-isp-renewal` terminology. Here: after a plan activation it closes the legacy record by NAS ID, while the order closes by customer account | `CUSTOMER_RECHARGED_V2` |
| older pickup flow | CSP or Admin | The CSP app's earlier pickup screens (details, scanner, photos, condition, a 4-digit code, a waiting screen), still reached from the Connections list's pickup button and from a Netbox's detail; it sends to the same TAS routes as the pickup detail | app-side task family `NETBOX_RETURN`, which TAS never sends |

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|
| legacy pickup record | Legacy tickets service | The older pickup record that drives what the customer sees; its close as picked releases the refund | record type `ROUTER_PICKUP` |
| missing-Netbox charge list, pickup charge list | CSP gateway, from Payment Settlement OS's dues | The CSP app's two lists behind the Netbox tab's missing-Netbox and Netbox pickup cards, one per loss path (Path A, Path B). Each has a "Deduction upcoming" tab (dues collecting on the next collection date, each Netbox with its amount, under "{amt} will be deducted on {date}") and a "Deducted" tab (dues already collected) | `GET /netbox/missing`, `GET /netbox/pickup-cohorts` |
| customer security deposit order | Customer profile service | One customer's refund: deposit, late fee, pickup charge, UPI ID, self-drop choice | — |
| CSP due | Payment Settlement OS | One loss charge to collect from a CSP | — |
| Netbox credit | Asset Custody OS | Ordering room: the Netboxes the Security Deposit covers, less the Outstanding Netbox Count | `sd_backed_device_ceiling` |
| recovery start | Asset Custody OS | When the Netbox entered CUSTOMER_RECOVERY_PENDING; starts the deadline, the loss clock and the payout cut-off | — |
| reward line | CSP gateway | The payout the CSP sees on an open pickup | — |
| carry-fee spell | Asset Custody OS | One period of carry fee on a Netbox in IDLE, or in CUSTODIED while the custodied carry-fee switch is on | — |
| loss excess | Payment Settlement OS | The part of a Path A price the wallet couldn't cover, taken from later credits | — |
| custody episode | Asset Custody OS | One spell of a Netbox with a CSP, from dispatch to return | — |
| Wiom Net coupon | Customer backend | Half of a month's Wiom Net sales on the Netbox above a discount | coupon type `pmwani` |
| compensation posture | Compensation OS | The CSP's payout standing, moved in other workflows; a frozen payout posture holds the wallet; an exit-settled CSP (from CSP exit: S5) gets no new connection credits or carry-fee charges, though the recovery payout and loss pricing still run | `COMP_STATE_PAYOUT_FROZEN`, `COMP_STATE_SETTLED` |
| custody episode close record | Asset Custody OS | Written once when an episode ends, with a liability disposition (lost for a third-party return) | — |
| Netbox pickup group | CSP gateway, from TAS | The home feed's one card holding all the CSP's pickups, with a line counting them by what is due | task family `NETBOX_PICKUP` |
| overdue banner | Unified Attention Framework | Home-screen banner "{count} tasks overdue"; counts pickups whose Pickup badge reads OVERDUE | `TAS_OVERDUE_EXISTS` |
| unseen-updates banner | Unified Attention Framework | Home-screen banner "{count} unseen updates"; adds the Netbox pickup group's unseen count | `TAS_HIGH_UNSEEN` |
| task banners switch, unseen threshold | Unified Attention Framework | Turn the two banners on; the count the unseen-updates banner must pass | `DERIVED_TASK_BANNERS_ENABLED`, `banner_unseen_threshold` |

## 4. Words that clash

A code word that means something else in this workflow, or two codes for one thing.

| Code word | What it means here | Write |
|---|---|---|
| `RECOVERED` (legacy resolution) | The customer kept the service, not the Netbox coming back | resolution retained |
| `CUSTOMER_RETURN` (recovery method) | A self-drop; "customer return" is banned | self-drop method |
| "retrieval" in identifiers | The Netbox going back to the warehouse | hand-back |
| `RESCUED` on a supersede | A newer start, not a customer staying | rescued (and say when a supersede caused it) |
| "exposure" in `CSP_EXPOSURE_CHANGED` | A count of Netboxes in six custody states (CUSTODIED, DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING, RECOVERY_HOLD), not money | Outstanding Netbox Count |
| `GRACE` (customer status) | The customer backend's status after plan expiry while the Netbox is attached. Meant to last the grace period; in code it never ends | grace period status |
| "grace" in carry-fee and top-up identifiers | A wait before a CSP charge, not the customer's grace period | Carry Fee Idle Days Threshold; Top Up Deadline |
| `SD` in identifiers | The CSP's Security Deposit | Security Deposit |

## 5. Proposed terms

None open. The owner ruled every earlier proposal on 2026-10-06, 2026-10-07 and 2026-10-13; each is now in a global
file (see the list at the top).
