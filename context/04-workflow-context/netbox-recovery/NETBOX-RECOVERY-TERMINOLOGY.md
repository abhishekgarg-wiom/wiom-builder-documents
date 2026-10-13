# Netbox Recovery: terminology

Status: DRAFT · As of: 2026-10-07 · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|
| day-15 lapse check | Fires at plan expiry plus 15 days and raises a pickup unless the customer status reads paid | `CUSTOMER_TIMELINE_R15` |
| day-25 lapse check | An older lapse check that honours a hold date; only events queued before the day-15 check replaced it | `CUSTOMER_TIMELINE_R25` |
| day-20 lapse event | Starts the day-25 chain; no code schedules it | `CUSTOMER_TIMELINE_R20` |
| day-7 and day-11 reminders | Re-arm the day-15 lapse check; armed only for monthly recharges with autopay on the version-two offering | `CUSTOMER_TIMELINE_R7`, `CUSTOMER_TIMELINE_R11` |
| autopay reminder event | Scheduled on monthly recharges; arms the day-7 reminder | `CUSTOMER_TIMELINE_T24` |
| day-16 and day-19 lapse messages | Messages that quote a late fee | `PAYG_RENEWAL_POST_EXPIRY_R16_NEW_USER_EVENT`, `PAYG_RENEWAL_POST_EXPIRY_R19_NEW_USER_EVENT` (and the old-user pair) |
| version-two offering | An offering value on the customer's plan policy | `V2` |
| Wiom Net coupon event | Monthly; pays the home customer a share of Wiom Net sales on their Netbox | `CUSTOMER_TIMELINE_T18` |
| late-fee step-up | Raises a lapse order's late fee to the next tier | `LATE_FEE_EVENT` |
| archival | Archives the customer after a close as picked | `CUSTOMER_ARCHIVAL` |
| pickup deadline | Recovery start plus the pickup window (TAS) | — |
| payout cut-off | 30 days from recovery start (Compensation OS) | — |
| loss deadline | Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST, at recovery start plus the window (Asset Custody OS) | `RECOVERY_MAX_WINDOW_SECONDS` |
| hand-back window | Netbox custody: RETRIEVAL_PENDING → LOST, at hand-back start plus the window (Asset Custody OS) | `MAX_RETRIEVAL_WINDOW_DAYS` |
| write-off window | Netbox custody: RETRIEVAL_PENDING → WRITTEN_OFF (Asset Custody OS) | `WRITE_OFF_WINDOW_DAYS` |
| loss sweep, hand-back sweep, write-off sweep | Asset Custody OS runs that move every Netbox past its window | `evaluate-customer-recovery-timeout` and siblings |
| collection run | Payment Settlement OS's run that collects dues on a collection date | — |
| non-recovery value | The ₹200 Asset Custody OS stamps and TAS shows | `CUSTOMER_NON_RECOVERY_SD_DEDUCTION_PAISE` |
| recovery payout amount | Compensation OS's payout rate | `RECOVERY_PAYOUT_AMOUNT_PAISE` |
| mark-lost states | The custody states Wiom Ops may mark lost | `OPS_CUSTODY_LOSS_STATES` |
| carry-fee grace | Days in IDLE before carry fee starts | `IDLE_THRESHOLD_DAYS` |
| Path B | A flat loss charge from the Security Deposit, for not recovered from customer | — |
| Path A | An age-band loss price, wallet first, for any other loss reason | — |
| rescue gate | Connection Lifecycle OS's checks before a rescue: PENDING_DEACTIVATION, a rescue-eligible reason, a prior customer-access state | — |
| customer request, pause exceeded | Connection deactivation reasons (Connection Lifecycle OS); the two a rescue accepts. Customer request is stored for every start the customer backend sends, lapses included | `USER_DEACTIVATION_REQUEST`, `PAUSE_DURATION_EXCEEDED` |
| not recovered from customer, hand-back timeout, Wiom Ops loss, CSP custody loss | Loss reasons on a LOST Netbox (Asset Custody OS); the first prices Path B, the others Path A | `NOT_RECOVERED_FROM_CUSTOMER`, `RETRIEVAL_TIMEOUT`, `OPS_MARKED_LOST`, `CSP_CUSTODY_LOST` |
| rescued, CSP reported unable | Pickup task cancel reasons (TAS); a supersede also writes rescued | `RESCUED`, `CSP_REPORTED_UNABLE` |
| CSP-started return, system return | Who started a hand-back (Asset Custody OS); only a CSP-started return can be cancelled | `CSP`, `SYSTEM` |
| not actionable by the CSP | A flag TAS sets at the final photo rejection | — |
| resolution picked, retained | Resolution types on a closed legacy pickup record; only picked releases the refund | `ROUTER_PICKED`, `RECOVERED` |

## 2. Business branches and actions

| Plain name | Who acts | Meaning | Identifier |
|---|---|---|---|
| report unable | CSP, Admin or Technician | Gives up a pickup; Netbox custody turns LOST at once | `CSP_REPORTED_UNABLE` |
| rescue | Customer, through a recharge or cancel | Moves the connection back to ACTIVE or PAUSED and the Netbox back to DEPLOYED | `CL_CONNECTION_RESCUED`, `DEVICE_RESCUED` |
| bind | Installer | Names a Netbox under recovery on a new install | `DEVICE_BOUND_TO_CONNECTION` |
| supersede | TAS | A new recovery start for the same Netbox cancels the older task | — |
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
| Netbox entered recovery | Asset Custody OS | The signal that opens a pickup task | `DEVICE_ENTERED_CUSTOMER_RECOVERY` |
| recovery confirmed | TAS, then Asset Custody OS | The signal that pays a recovery payout | `ES_NBREC_DEVICE_RECOVERY_CONFIRMED`, `DEVICE_RECOVERY_CONFIRMED` |
| loss reversal request, liability settled | Asset Custody OS | Ask Payment Settlement OS to reverse or close a loss charge | `CUSTODY_LOSS_LIABILITY_REVERSAL_REQUESTED`, `ASSET_LIABILITY_SETTLED` |
| CSP pickup, self-drop, warehouse return, internal team | Recovery method · Asset Custody OS | How a Netbox left CUSTOMER_RECOVERY_PENDING; the first three can pay | `CSP_PICKUP`, `CUSTOMER_RETURN`, `RETURNED_TO_WAREHOUSE`, `INTERNAL_TEAM`, `INTERNAL_TEAM_DIRECT` |
| by CSP, by third party | Warehouse returner type · inventory system and Asset Custody OS | Who handed the Netbox in | `RETURNED_BY_PARTNER` and `CSP`; `RETURNED_BY_RA` and `3PL` |
| recharge closing | Customer backend | Closes the order by account and the legacy record by NAS ID after a plan activation | `CUSTOMER_RECHARGED_V2` |

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|
| legacy pickup record | Legacy system | The older pickup record that drives what the customer sees and releases the refund | record type `ROUTER_PICKUP` |
| customer security deposit order | Customer profile service | One customer's refund: deposit, late fee, pickup charge, UPI ID, self-drop choice | — |
| CSP due | Payment Settlement OS | One loss charge to collect from a CSP | — |
| Outstanding Netbox Count | Asset Custody OS | The CSP's Netboxes in six custody states: CUSTODIED, DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING, RECOVERY_HOLD | `CSP_EXPOSURE_CHANGED` |
| Netbox credit | Asset Custody OS | Ordering room: the Netboxes the Security Deposit covers, less the Outstanding Netbox Count | `sd_backed_device_ceiling` |
| recovery start | Asset Custody OS | When the Netbox entered CUSTOMER_RECOVERY_PENDING; starts the deadline, the loss clock and the payout cut-off | — |
| reward line | CSP gateway | The payout the CSP sees on an open pickup | — |
| carry-fee spell | Asset Custody OS | One period of carry fee on a Netbox in IDLE | — |
| loss excess | Payment Settlement OS | The part of a Path A price the wallet couldn't cover, taken from later credits | — |
| custody episode | Asset Custody OS | One spell of a Netbox with a CSP, from dispatch to return | — |
| Wiom Net coupon | Customer backend | Half of a month's Wiom Net sales on the Netbox above a discount | coupon type `pmwani` |
| compensation posture | Compensation OS | The CSP's payout standing, moved in other workflows; a frozen payout posture holds the wallet, and an exit-settled CSP gets no new credits | `COMP_STATE_PAYOUT_FROZEN`, `COMP_STATE_SETTLED` |
| custody episode close record | Asset Custody OS | Written once when an episode ends, with a liability disposition (lost for a third-party return) | — |

## 4. Words that clash

A code word that means something else in this workflow, or two codes for one thing.

| Code word | What it means here | Write |
|---|---|---|
| `RECOVERED` (legacy resolution) | The customer kept the service, not the Netbox coming back | resolution retained |
| `CUSTOMER_RETURN` (recovery method) | A self-drop; "customer return" is banned | self-drop method |
| "retrieval" in identifiers | The Netbox going back to the warehouse | hand-back |
| `RESCUED` on a supersede | A newer start, not a customer staying | rescued (and say when a supersede caused it) |
| "exposure" in `CSP_EXPOSURE_CHANGED` | A count of Netboxes, not money | Outstanding Netbox Count |
| `SD` in identifiers | The CSP's Security Deposit | Security Deposit |

## 5. Proposed terms

Words that belong in a global terminology file, waiting for the owner. Each also goes in the run's provenance.

| Term | Meaning | For which file | Status |
|---|---|---|---|
| Outstanding Netbox Count | The number of Netboxes a CSP holds in six custody states (custodied, deployed, in CSP stock, awaiting recovery, awaiting hand-back, late-recovery hold). Netbox Risk Exposure turns it into rupees, net of the Security Deposit. | Wiom-Operational-Terminology.md | Ruled by the owner 2026-10-06; not yet added |
| UPI ID | The customer's Unified Payments Interface address, where the customer security deposit refund is paid. A canonical term, like NAS ID. | Wiom-Operational-Terminology.md | Ruled by the owner 2026-10-06; not yet added |
| IVR | The system that places masked calls between a CSP and a customer. Never expanded. | Wiom-System-Terminology.md | Ruled by the owner 2026-10-06; not yet added |
| Customer Access Entitlement OS | The system that owns the customer's access and sends the rescue intent after a recharge. Settles the System Terminology file's open expansion of `CAEO`. | Wiom-System-Terminology.md | Ruled by the owner 2026-10-06; not yet added |
| Bridge service, CSP notification service | The bridge between the customer side and the CSP platform; the service that sends CSP pushes from domain events. Neither has a System Terminology entry. | Wiom-System-Terminology.md | Owner agreed 2026-10-06 that entries are needed; names not yet ruled |
| CSP exit stages (execution, offboarding, exit complete) | Names taken from the Exit OS code comments for the stored stages S4, S5 and S6 (see the CSP exit lifecycle), which System Terminology leaves unnamed | Wiom-System-Terminology.md | Accepted for now by the owner 2026-10-06; canonical names pending |
| Slot service, legacy task service | The service holding the legacy photo attempts that Wiom Hub's older Pickup Tickets screen approves; the older task service it forwards verdicts to (code not in the snapshot). Neither has a System Terminology entry | Wiom-System-Terminology.md | Proposed 2026-10-07 |
