# Recharge to ISP Renewal: terminology

Status: DRAFT · As of: 2026-10-14 · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values.

**The line this folder never crosses:** a customer **recharge** (the customer pays Wiom for a plan) and a CSP's
**ISP renewal** (the CSP renews the ISP plan for one connection) are different events. The code uses "renewal" for
customer recharges and "recharge" for ISP renewals in many identifiers; section 4 lists them. Prose here keeps the
canonical words.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|
| I, I1, I3 | Booking groups whose first plan is the free 14-day plan when the booking carries none (the booking service's "free plan days" groups); those days are the Acquisition Offer, given as extra internet days (owner ruling, 2026-10-14). What else each does: see `booking-fee-to-address` terminology | `I`, `I1`, `I3` |
| E | An older booking group whose first plan is the 2-day plan when the booking carries none | `E` |
| J2 | An older group (July to August 2026 bookings), folded into J3; as in J3, its booking payment is the first plan's price, booking fee 0 (owner rulings OQ-R3, OQ-R4). See `booking-fee-to-address` terminology; `address-to-install` says how its install runs | `J2` |
| J3 | The live group whose booking payment is the price of the first plan the customer picks, booking fee 0, with no deposit. See `booking-fee-to-address` terminology; `address-to-install` says how its install runs | `J3` |
| J4N, J4R, J5N, J5R | The pay-at-install booking groups: the customer picks and pays the first plan during the install (address-to-install). See `booking-fee-to-address` terminology | `J4N`, `J4R`, `J5N`, `J5R` |
| zero-deposit booking groups | Booking groups with no customer security deposit. In J2 and J3 the booking payment is the first plan's price, booking fee 0 (owner ruling OQ-R4, 2026-10-10); in the others the whole booking payment is the booking fee and the first plan is separate (owner ruling, 2026-10-09). See `booking-fee-to-address` terminology | — |
| plan slice | The customer backend splits a plan into slices of up to 28 days, one plan row each | `NORMAL_PLAN_DAYS_COUNT` |
| queued plan | A recharge before expiry starts at the current plan end; after expiry it starts now | — |
| timeline event | A scheduled message or check per customer account, fired by an outside executor through an internal route | `/internal/events/scheduled/execute` |
| pre-expiry messages | Two and one days before plan end, for plans longer than 2 days | `RENEWAL_PRE_EXPIRY_EVENT`, `RENEWAL_PRE_EXPIRY_DAYS` |
| expiry-eve message | Four hours before plan end | `RENEWAL_R0_BEFORE_EXPIRY_EVENT` |
| expiry message | At plan end; reschedules itself while a queued plan pushes the end out | `RENEWAL_EXPIRY_EVENT` |
| post-expiry messages | Scheduled days 1 to 10 after the end; sent only on the days in a database setting (default 1, 2, 5, 8). A second half is never scheduled | `RENEWAL_FIRST_HALF_POST_EXPIRY_EVENT`, `FIRST_HALF_POST_EXPIRY`, `RENEWAL_SECOND_HALF_POST_EXPIRY_EVENT` |
| PayG lapse messages | Days 0, 11, 15, 16 and 19 after the end, for PayG plans; new-user and migrated-user versions | `PAYG_RENEWAL_R0_EXPIRED_NEW_USER_EVENT`, `PAYG_RENEWAL_POST_EXPIRY_R11_NEW_USER_EVENT` and the `R15`, `R16`, `R19` and `OLD_USER` versions |
| day-15 lapse check | Fires 15 days after the plan-end date, a number written in the code (not the grace period days); unless the computed status reads paid, starts netbox recovery | `CUSTOMER_TIMELINE_R15` |
| day-24 event | Day 24 of a plan of 28 days or more; starts the autopay debit, or the due chain | `CUSTOMER_TIMELINE_T24` |
| day-18 coupon event | Day 18 of a long plan; a Wiom Net coupon | `CUSTOMER_TIMELINE_T18` |
| day-26 reminder | Two days before the end; writes due | `CUSTOMER_TIMELINE_T26` |
| day-28 event | At the end with no bill paid; writes overdue | `CUSTOMER_TIMELINE_T28` |
| day-3, day-7 and day-11 lapse events | After the end; day 7 writes overdue with interest; day 11 re-arms the day-15 lapse check | `CUSTOMER_TIMELINE_R3`, `CUSTOMER_TIMELINE_R7`, `CUSTOMER_TIMELINE_R11` |
| day-20, day-23 and day-25 lapse events | Never reached: nothing schedules day 18 or day 20 | `CUSTOMER_TIMELINE_R18`, `CUSTOMER_TIMELINE_R20`, `CUSTOMER_TIMELINE_R23`, `CUSTOMER_TIMELINE_R25` |
| install-success events | Days 3, 7 and 25 after install; nothing in the repos read sends their trigger | `CUSTOMER_TIMELINE_T3`, `CUSTOMER_TIMELINE_T7`, `CUSTOMER_TIMELINE_T25`, `customer.installation.success` |
| plan-expiry analytics event | At plan end; cancelled in the same request that schedules it | `CUSTOMER_PLAN_EXPIRY_EVENT` |
| autopay debit | The customer backend asks the payment service to debit the mandate, 37 hours before the end | `CUSTOMER_START_AUTOPAY_PROCESS` |
| queued autopay cancel | A cancel the customer backend holds on the mandate | `CUSTOMER_CANCEL_AUTOPAY_EXECUTION` (never scheduled), `JOB_ID` |
| archival | Archives the customer after the Netbox comes back | `CUSTOMER_ARCHIVAL` |
| ISP coverage flag | The customer backend's own guess that the CSP's ISP plan needs renewing, 30 days at a time | `rechargeISP`, `expiryForInernetFromISP`, `ISP_DAYS_COUNT` |
| grace period days | The customer backend's grace period length: a per-plan value, else 15 (`code default`). It sets only the grace period end the customer backend computes for its status and the customer state; the day-15 lapse check never reads it, so it does not move the pickup start (ISS-NBREC-260 (Medium)). The code also declares a second default of 21 and reads it nowhere. `netbox-recovery` links here | `ROUTER_PICKUP_DAYS_AFTER_EXPIRY`, `routerPickupDaysAfterExpiry`, `DEFAULT_ROUTER_PICKUP_DAYS` |
| access cut-off delay setting | The setting behind Customer Access Entitlement OS's access cut-off delay (Operational Terminology §5.2). Meant as a day; its `code default` is 86400 with no unit, which the code reads as 86,400 milliseconds, 86 seconds | `GRACE_WINDOW` |
| window approaching lead | How long before the ISP renewal window end the Renewal Validator warns | `RV_RECHARGE_PROACTIVE_WINDOW` |
| default window length | The Renewal Validator's window when none is sent: a 30-day period, and an end 29 days after the start | `RV_RECHARGE_WINDOW_DAYS`, `RV_DEFAULT_WINDOW_END_DAYS` |
| claim window | TAS's window for a new ISP renewal, fixed when the task is made (offsets in `02-lifecycles.md`, Measures and clocks) | `ES_RECHARGE_OBLIGATION_WINDOW_START_OFFSET_DAYS`, `ES_RECHARGE_OBLIGATION_WINDOW_END_OFFSET_DAYS` |
| claim countdown | Two working hours from task creation, shown on the card | `claimDeadlineWorkingHours`, `deadline_at` |
| shown ISP renewal payout | The amount TAS tells the CSP per ISP renewal | `ES_RECHARGE_BASE_PAYOUT_PAISE` |
| base payout rate | What Compensation OS credits per ISP renewal confirmed, when the event carries no rate | `BASE_PAYOUT_RATE_PAISE` |
| install plan codes | The first window's plan: standard (30 days), 90-day and 120-day pilot plans, with their payout rates | `STANDARD`, `BOOST_90`, `BOOST_120` |
| proof card amount and first window | Amount shown on the install card: the dominance plan's rate from the Renewal Validator, else ₹300 (the dominance setting is never read); first window activation plus 89 or 29 days | `VERIFICATION_PAYOUT_BAU_FLAGGED`, `VERIFICATION_PAYOUT_DOMINANCE` (unread), `VERIFICATION_PLAN_VALIDITY_DAYS` |
| install verification switch | See `address-to-install` terminology | `ES_INSTALL_VERIFICATION_ENABLED` |
| verify all opted-out CSPs | Also asks proof from CSPs off the verification list | `VERIFICATION_VERIFY_ALL_OPT_OUT` |
| automatic approval | Accepts a top-confidence photo reading for listed CSPs | `VERIFICATION_AUTONOMOUS_ENABLED`, `VERIFICATION_AUTONOMOUS_CSP_IDS` |
| verification timeout | The removed 48-hour release; its deadline field is always empty | `VERIFICATION_TIMEOUT_HOURS`, `verification_window_end` |
| scrutiny depth | A proof review's depth; only the admin and automatic values are ever written, so Wiom Hub treats every proof as full scrutiny | `scrutiny_depth`, `FULL`, `REDUCED`, `ADMIN_REVIEW`, `ADMIN_APPROVED`, `ADMIN_REJECTED`, `AI_AUTONOMOUS` |
| audience window | A recharge offer's range of days since the customer's plan end, negative before it | `cohort_window_start_days`, `cohort_window_end_days` |
| payment check | The customer app's check of a payment's status with the legacy payment service, every 5 seconds | `checkPaymentStatus` |
| window sweeps | The Renewal Validator's runs that send window approaching and window expired | `trigger-approaching-sweep`, `trigger-expired-sweep` |
| expiry poll | Customer Recharge Validator's run that sends customer entitlement expired | `trigger-expiry-poll` |
| TAS scheduler | TAS's own flag for the timer service its badges need; off by `code default`. A different thing from Support Resolution OS's flag of the same name, on by `code default` (`service-task-to-resolution` terminology) | `AWS_SCHEDULER_ENABLED` |
| batch banner threshold | Pending ISP renewal tasks at which the home feed shows a banner | `banner_batch_threshold` |
| rescue gate | Connection Lifecycle OS's checks before a rescue (netbox-recovery) | — |

## 2. Business branches and actions

| Plain name | Who acts | Meaning | Identifier |
|---|---|---|---|
| payment captured | Legacy payment service | The message that turns a customer's payment into a plan; a customer recharge despite its name | `RENEWAL_CAPTURE_PAYMENT`, `customer.payment.renewal` |
| autopay opt-in | Customer, through a payment | The payment flag that creates a mandate; the current app always sends it off | `subscription` |
| autopay result | Payment service | The debit's outcome | `CUSTOMER_AUTOPAY_EVENTS`, `AUTOPAY_EXECUTION_SUCCESS`, `AUTOPAY_NOTIFICATION_FAILURE` |
| recharge paid | Customer backend | Sent once per payment after the plan is made, install and reward plans included | `successful.customer.recharge` |
| legacy ISP reminder | Customer backend | Sent per plan slice; nothing subscribes | `renewal.capture.payment.success` |
| legacy first-recharge release | Customer backend | Asks the legacy incentive service to pay the CSP on a first plan of 30 days or less | `CALCULATE_AND_RELEASE_COMMISSION` |
| ISP integration commit | Customer backend | Removed in code | `COMMIT_RECHARGE` |
| legacy record close on recharge | Customer backend | Asks the legacy tickets service to close open cash-collection and pickup records, pickups as retained | `CUSTOMER_RECHARGED_V2` |
| create account, create plan | TAS, then booking service | See `address-to-install` terminology | `BOOKING_CREATE_ACCOUNT`, `BOOKING_CREATE_PLAN`, `ActivateInternet` |
| first-plan days message | Booking service | Tells the new customer the first plan's days: the Acquisition Offer's extra internet days for I, I1 and I3; with no group, extra internet days announced only after install (not committed at booking in the code read, so not the Acquisition Offer); first-recharge days for the other groups | `FREE_PLAN_DAYS`, `FIRST_RECHARGE_DAYS` |
| reward plan | Customer offer service | Asks the customer backend for a free plan | `ActivateRewardPlan` |
| lapse deactivation request | Customer backend | Sent at the day-15 lapse check, with the reason customer request and the source customer app | `CUSTOMER_DEACTIVATION_REQUEST` |
| customer request | Customer backend; stored by Connection Lifecycle OS | The deactivation reason and source every lapse carries. See `netbox-recovery` terminology | `USER_DEACTIVATION_REQUEST`, `CUSTOMER_APP` |
| recharge confirmed | Customer Recharge Validator | A customer recharge on the CSP platform | `CUSTOMER_RECHARGE_CONFIRMED` |
| customer entitlement expired | Customer Recharge Validator | Sent by the expiry poll | `CUSTOMER_RECHARGE_EXPIRED` |
| payment reversed | Customer Recharge Validator | No caller | `CUSTOMER_PAYMENT_REVERSED` |
| customer entitlement refreshed | Customer Access Entitlement OS | A later customer entitlement end, sent to the Renewal Validator | `CAEO_ENTITLEMENT_REFRESHED` |
| rescue intent | Customer Access Entitlement OS | Asks Connection Lifecycle OS to rescue a connection pending deactivation | `CAEO_RESCUE_INTENT` |
| block-access and enable-access signals | Customer Access Entitlement OS | Sent; nothing subscribes | `CAEO_TRIGGER_BLOCK_ACCESS`, `CAEO_TRIGGER_ENABLE_ACCESS` |
| access changed | Customer Access Entitlement OS | Read by the visibility and support services | `CAEO_ACCESS_STATE_CHANGED` |
| ISP renewal needed, ISP renewal no longer needed | Customer Access Entitlement OS | Open the CSP's ISP renewal task when a supply obligation opens; close it when Customer Access Entitlement OS resolves or dissolves the obligation | `SUPPLY_RECHARGE_NEEDED`, `SUPPLY_RECHARGE_RESOLVED` |
| bulk obligation route | Any caller | Forces records to blocked by supply | `/internal/obligations/bulk-create` |
| ISP renewal window approaching | Renewal Validator | 48 hours before the window end | `RECHARGE_WINDOW_APPROACHING` |
| ISP renewal window expired | Renewal Validator | At the window end; also the stored pause reason. A different thing from the service task subtype of the same name, a customer's expired recharge (`service-task-to-resolution` terminology) | `RECHARGE_EXPIRED` |
| ISP renewal confirmed | Renewal Validator (also forged by TAS's older release route) | An ISP renewal accepted for a connection | `RECHARGE_CONFIRMED` |
| install seed requested | Recharge automation | Asks the Renewal Validator to open the first window | `INSTALLATION_SEED_REQUESTED`, `/recharge/installation-seed` |
| install verification requested | TAS | Sent at the install's task completion handshake (happy code). See `address-to-install` terminology | `ES_INSTALL_VERIFICATION_REQUESTED` |
| verification status update | Recharge automation | Tells TAS the proof state for the install card | `VERIFICATION_STATUS_UPDATE` |
| connection activated (first, resume, ISP renewal) | Connection Lifecycle OS | Carries its source | `CL_CONNECTION_ACTIVATED`, `INITIAL`, `RESUME`, `RENEWAL` |
| connection paused | Connection Lifecycle OS | After an ISP renewal window expired | `CL_CONNECTION_PAUSED` |
| rescue | Connection Lifecycle OS | A pending deactivation reversed. See `netbox-recovery` terminology | `CL_CONNECTION_RESCUED` |
| deactivation started, connection deactivated | Connection Lifecycle OS | Sent when Connection Lifecycle OS starts a deactivation and when it completes one (`service-task-to-resolution` links here) | `CL_DEACTIVATION_INITIATED`, `CL_CONNECTION_DEACTIVATED` |
| ISP renewal task created, resolved, cancelled | TAS | — | `ES_RECHARGE_CANDIDATE_CREATED`, `ES_RECHARGE_CANDIDATE_RESOLVED`, `ES_RECHARGE_CANDIDATE_CANCELLED` |
| inactivity flag | TAS | Never fires | `ES_RECHARGE_CSP_INACTIVITY_FLAGGED` |
| payout credit issued | Compensation OS | One per base payout credit; for the install's credit, see `address-to-install` terminology | `COMP_CONNECTION_CREDIT_ISSUED`, `CONNECTION_ENTITLEMENT` |
| manual claim | CSP or Admin | Mark connections renewed, see the amount, claim; sent to the Renewal Validator in a batch | `/v2/es-recharge/csp/{cspId}/candidates`, `commission/calculate`, the Renewal Validator's batch confirm route |
| older release route | Any caller | TAS's release that confirms straight to Connection Lifecycle OS and Compensation OS | `/es-recharge/csp/{cspId}/commission/release` |
| automation run | CSP or Admin | TAS starts a portal run; the result comes back to TAS only | `renewal/trigger`, `RENEWAL_TRIGGER`, `/es-recharge/internal/renewal/callback` |
| suspended-customer retry | CSP or Admin | Re-runs a portal run, allowing a customer the ISP portal shows as suspended or inactive | `allowSuspendedRenewal` |
| collect | CSP or Admin | After a portal run succeeds, sends the claim for that connection | — |
| manual claim flow, automation flow | CSP gateway | Which ISP renewal screens a CSP gets; set per CSP outside the code | `STANDARD_FLOW`, `AUTO_RECHARGE_FLOW`, `renewal_flow_type` |
| customer migration into TAS | Other Wiom staff | Inserts ISP renewal tasks for migrated customers | TAS's recharge migration route |
| proof actions | Wiom Ops team | Confirm and fault; pass to an admin is never offered (no review is marked reduced); admin approve and reject exist with no page | `confirm`, `fault`, `pass`, `admin-approve`, `admin-reject` |
| proof attention reasons | TAS | Raise the install card when a proof is faulted or accepted | `VERIFICATION_PROOF_REJECTED`, `VERIFICATION_PROOF_APPROVED` |
| recharge offer, booking offer | Other Wiom staff | The two offer types; reward credit types say how the reward's extra internet days land (at once, by the customer, or after install) | `RENEWAL`, `BOOKING`, `AUTO_REDEEM`, `MANUAL_REDEEM`, `BOOKING_REDEEM` |
| win-back message | Customer backend | Tells the customer the offer's extra internet days and the new end; the offer-expired version is not wired | `WinBackOfferApplied`, `win_back_offer_expired` |
| payment kit result | Payment kit on the phone | The online payment's own result, read by the app before any server check | `charged`, `authorizing`, `pending_vbv` |
| proof fault reasons | Wiom Ops team | Photo unreadable, field missing, wrong page, wrong connection, duration too short, already claimed | `PHOTO_UNREADABLE`, `FIELD_MISSING`, `WRONG_PAGE`, `WRONG_CONNECTION`, `DURATION_SHORT`, `ALREADY_CLAIMED` |
| recharge refund | Wiom CX team | Raise a refund for the active plan, or by payment, then approve or reject | `RequestRefund`, `ApproveRefund`, `RejectRefund` |
| plan refund by transaction | Wiom CX team | Wiom Hub's per-bill refund on Plan & Billing, raised as a recharge refund. It can refund any plan payment, including a booking payment that carries the first plan. This folder is its home (owner, 2026-10-14: plan refunds belong to recharge); `booking-fee-to-address` links here | `RefundByTransaction` |
| refund message | Customer backend | What an approved recharge refund sends to the legacy payment service. The booking service sends the same message type for booking refunds, which `booking-fee-to-address` calls the refund request; here it is not the Recharge refund request record | `REFUND_TRANSACTION`, `CUSTOMER_PARTIAL_REFUND` |

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|
| plan row | Customer backend | One plan slice with start and end, keyed by Netbox network and time | — |
| first-recharge flag | Customer backend | True when the first-recharge date equals the plan start date | `firstRecharge`, `firstRechargeTime` |
| payout-eligible flag | Customer backend | On every plan row; never set false | `isCommissionEligible` |
| server status | Customer backend | The status the customer app reads: live, the grace status (meant as the grace period, but it never ends), refund order created, refund order completed (service ended), and raw deposit-order values | `GetCustomerStatus`, `ACTIVE`, `GRACE`, `ROUTER_REFUND_ORDER_CREATED`, `ROUTER_REFUND_ORDER_COMPLETED` |
| computed customer statuses | Customer backend | The wallet-policy status, the active-plan status and the customer state, computed on read | `GetWgPolicy`, `GetActivePlanInfo`, `GetStateByAccountId` |
| customer entitlement end | Customer Access Entitlement OS | The end the latest recharge confirmed carried | `entitlement_end` |
| expiry row | Customer Recharge Validator | One per recharge confirmed; the expiry poll reads it | `expired_emitted`, `superseded` |
| ISP renewal window | Renewal Validator | One per confirmation per connection: start, end, CSP, reference, two flags | `approaching_emitted`, `expired_emitted`, `recharge_reference_id` |
| install reference | Renewal Validator | Marks the first window and its payout as an install's | `INSTALL:` |
| detection source | Renewal Validator | Who reported the ISP renewal: the CSP, or telemetry (no caller) | `CSP`, `TELEMETRY` |
| window copy | Connection Lifecycle OS | The latest window end it has been told | `latest_recharge_window_end` |
| pause reasons | Connection Lifecycle OS | ISP renewal window expired, rescue; nothing reads them | `RESCUE` (and the window-expired identifier above) |
| obligation reasons | Customer Access Entitlement OS | Proactive (window approaching), reactive (access blocked by supply) | `PROACTIVE`, `REACTIVE` |
| resolution reasons | Customer Access Entitlement OS | Supply restored, customer expired, proactive ISP renewal confirmed | `SUPPLY_RESTORED`, `CUSTOMER_EXPIRED`, `PROACTIVE_RENEWAL_CONFIRMED` |
| ISP renewal task reasons | TAS | Proactive, reactive, urgent, overdue, inactive, supply restored, customer expired, reactivated, CSP exited, reassigned, deactivated, claimed | `SUPPLY_RECHARGE_NEEDED_PROACTIVE`, `SUPPLY_RECHARGE_NEEDED_REACTIVE`, `URGENT_WINDOW_APPROACHING`, `OVERDUE_WINDOW_PASSED`, `CSP_INACTIVE_ON_OVERDUE_RECHARGE`, `CONNECTION_REACTIVATED`, `CSP_EXITED`, `CSP_REASSIGNED`, `CONNECTION_DEACTIVATED`, `COMMISSION_CLAIMED` |
| portal run reasons | Recharge automation | About 30 sub-statuses: wallet balance too low, customer not found, customer inactive on the portal, plan choice needed, ISP plan did not need renewing, ISP renewal skipped on an unknown portal, login failed… | `INSUFFICIENT_WALLET_BALANCE`, `USER_NOT_FOUND`, `SUBSCRIBER_INACTIVE`, `USER_NOT_ACTIVE`, `PLAN_SELECTION_REQUIRED`, `PLAN_NOT_AVAILABLE`, `RENEWAL_NOT_REQUIRED`, `RENEWAL_SKIPPED_DUE_TO_ERROR`, `INVALID_CREDENTIALS` |
| saved ISP portal login | Recharge automation | A CSP's ISP portal address, user name and stored password | `portalId` |
| verification list | Recharge automation | CSPs whose installs need photo proof | `enabled-csps` |
| verification tracks | Recharge automation | A proof review's track: dominance (opted in and listed) or flagged standard (listed, not opted in). Not the dominance pilot itself | `DOMINANCE`, `BAU_FLAGGED` |
| release paths | Recharge automation | Why an install verification ended; a fault sends a reason on the event only | `OPT_OUT`, `OPT_IN`, `REVIEW_CONFIRMED`, `ADMIN_APPROVED`, `AI_AUTO_CONFIRMED`, `TIMEOUT`, `REVIEW_FAULTED`, `ADMIN_REJECTED` |
| install card proof status | Recharge automation, through the CSP gateway | The CSP app's view of the latest proof review: under review, confirmed, rejected | `recharge_proof.state`, `UNDER_REVIEW`, `CONFIRMED` |
| payout line | CSP gateway | The amount on the install card. See `address-to-install` terminology | `commission_display` |
| ISP renewal payout entry | Compensation OS | A base payout credit with the window's reference. The Installation ISP Renewal Payout's entry is the same kind: see `address-to-install` terminology | `BASE_PAYOUT_CREDIT` |
| Advance-month ISP renewal | Compensation OS | Defined in Operational Terminology §5.4. Here: for an install on a dominance plan (90 or 120 days), one record per later 30-day month (months 2–3 or 2–4); each counts as one ISP renewal in the bonus of the cycle its month falls in. The Installation ISP Renewal Payout is paid once, at the plan's rate | `dominance_recharge`, `DominanceRechargeStatus`, `PREPAID_MONTH_UNIT_DAYS` |
| legacy ISP renewal task | Customer backend | Older CSP task row per plan slice | `RECHARGE_ISP` |
| batch key | TAS | Groups a CSP's ISP renewal tasks into one home card | `batch_key` |

## 4. Words that clash

| Code word | What it means here | Write |
|---|---|---|
| `RENEWAL_CAPTURE_PAYMENT`, `renewal-payment`, `RENEWAL_*` timeline events, `RenewalRoutes`, `isp.renewal.request.queue` | A **customer recharge** | recharge |
| `RECHARGE_CONFIRMED`, `RECHARGE_EXPIRED`, `RECHARGE_WINDOW_APPROACHING`, `SUPPLY_RECHARGE_NEEDED`, `es-recharge`, `RECHARGE_ISP` | A CSP's **ISP renewal** (or its task or window) | ISP renewal, ISP renewal task, ISP renewal window |
| `ISP Recharge`, `Recharge Done`, `Recharge Proof`, `recharge_ticket_id` (CSP app and Technician App labels) | The CSP's ISP renewal | ISP renewal |
| `ISP Recharge History`, `ISP Recharge Date`, `ISP Expiry Date`, `Customer Recharge Time`, `Visible From` (Wiom Hub Plan & Billing panel) | The panel of a connection's ISP renewal tasks; the dates are the claim window, not an ISP renewal | ISP renewal history panel |
| `Ticket Created Date`, `Blocked Payout Amount` (Wiom Hub CSP pending tab) | An ISP renewal task's creation date; TAS's shown payout | task creation date; shown payout |
| `Recharge` (CSP app wallet filter), `Recharge earnings` | ISP renewal payouts | ISP renewal payouts |
| `commission`, `incentive`, `fixed_incentive` | The ISP renewal payout (owner ruling); never the Bonus | ISP renewal payout |
| `CONFIRMED`, `UNDER_REVIEW` (install card proof status) | The CSP app's names for Proof review: ACCEPTED and PENDING | the Proof review state |
| `Pending ISP Tickets`, `Marked — Payout in Process` (Wiom Hub CSP tab) | A CSP's open ISP renewal tasks; a payout claim field of CLAIMED or DISBURSED | open ISP renewal tasks |
| `Cohort Window` (Wiom Hub offer form) | The audience window, counted in days since the plan end (negative before it) | audience window |
| `Renewal` offer type (Wiom Hub offer engine) | A recharge offer for customers, not an ISP renewal | recharge offer |
| `Recharge Validator` (the code's name for the Renewal Validator) | The Renewal Validator, supply side | Renewal Validator |
| `Customer Recharge Validator` | Customer side; checks customer recharges | Customer Recharge Validator |
| `entitlement`, `CAEO_ENTITLEMENT_REFRESHED`, `CONNECTION_ENTITLEMENT` | The first two: the customer entitlement. The third: a Compensation OS credit type | customer entitlement; payout credit |
| `subscription` | Autopay | autopay |
| `dominance_recharge`, `PREPAID_MONTH_UNIT_DAYS`, "prepaid month" (code comments) | An Advance-month ISP renewal: an ISP renewal counted for a month the install's multi-month ISP renewal already covers; not a customer recharge and not a PayG plan | Advance-month ISP renewal |
| `SUBSCRIBER_INACTIVE`, `allowSuspendedRenewal` | A customer the ISP portal shows as inactive or suspended | customer inactive on the portal |
| `PAYG` | The PayG plans | PayG |
| `FREE_PLAN_DAYS`, `freeInternetForDays` | Extra internet days on the first plan (owner ruling); for I, I1 and I3 they are the Acquisition Offer (owner ruling, 2026-10-14) | extra internet days; Acquisition Offer |
| `extraInternetInHours` | Entitlement extension, a service-failure compensation, not extra internet days | entitlement extension |
| `GRACE`, `gracePeriodEnd` (customer backend) vs `GRACE_WINDOW`, `graceWindow` (Customer Access Entitlement OS) | The customer backend's grace status is meant as the grace period (its computed end, plan end plus the grace period days, is never used, so the status never ends); Customer Access Entitlement OS's grace window is the access cut-off delay | grace period; access cut-off delay |
| `Welcome Offers`, `WelcomeOffers`, `welcome-offers` (Wiom Hub offer engine page) | The list of recharge offers and booking offers | offer engine |
| `ES_RECHARGE_CANDIDATE_*`, `candidates`, `executionCandidateId` | TAS's record of one ISP renewal task (or install task) | ISP renewal task; install task |
| `customer` on CSP screens | A connection | connection |
| `PAID` in the stored and computed customer statuses | The stored value lags; the computed one is recomputed per read | name which one |
| `wgSubs`, `cusSubs`, `wgMand` | Payment sources marking autopay debits; only `cusSubs` is treated as autopay on the recharge path | autopay debit |

## 5. Proposed terms

None open. All six terms proposed here are now in the global files (owner, 2026-10-13): ISP renewal window,
Installation ISP renewal proof, dominance pilot and Installation ISP Renewal Payout (Operational Terminology §5.3,
§5.4); supply obligation and portal run (System Terminology §3). The Installation ISP Renewal Payout is a kind of
ISP renewal payout: the one on a new connection's first ISP renewal, at install.
