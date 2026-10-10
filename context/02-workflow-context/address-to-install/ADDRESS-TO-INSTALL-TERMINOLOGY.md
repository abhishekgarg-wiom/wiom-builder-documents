# Address to Install: terminology

Status: DRAFT · As of: 2026-10-09 · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values. Words owned by `booking-fee-to-address` (the booking fee, its refund,
the booking payment, the address and the request trigger) are defined in that folder's terminology file; the rows
below repeat only the ones this folder uses.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|
| acceptance window | Time a CSP has to act on an allocation before it moves to another CSP (Demand Allocation OS); 2 hours, code default, at any hour | `P41`, `CL_SYSTEM_ACCEPTANCE_TIMEOUT`, cancel reason `TIMEOUT_P41`; working-hours gating `p41-working-hours-gating` |
| acceptance rollout | Per-CSP TAS setting that adds an explicit accept step before any work; modes off, pilot, all (code default off) | `CspAcceptanceRolloutMode` `OFF`, `PILOT`, `ALL`; cohorts `LEGACY`, `ROLLOUT`; table `install_csp_acceptance_rollout` |
| rollout decline cohort | Per-task flag the CSP app reads to choose which decline, dismiss and coverage sheets it shows | `isRolloutDeclineCohort`, `csp_acceptance_cohort` |
| booking decision screens | CSP app switch for the accept, date and acknowledgement screens on a customer-dated booking | remote flag `booking_decision`; `bookingDecisionEnabled` |
| install deadline, Handshake follow-up clock | TAS clocks from the end of the confirmed date (or task creation before a date). The first fails the install if the connection-info step is not done. The second (off by default) raises the badge and emits an internal follow-up issue, which nothing subscribes to, when no Handshake has passed 24 hours later | `P74` Clock A, `p74.config-grace-hours`, cancel reason `TIMEOUT_P74`, subreason `CSP_NO_SHOW`; Clock B `confirm-clock-enabled`, `confirm-buffer-hours`, issue event `ES_INSTALL_ISSUE_REPORTED_INTERNAL` reason `P74_HAPPY_CODE_TIMEOUT` |
| install tries | Install failures Connection Lifecycle OS allows before it ends the connection; 3, code default | `P78` |
| request expiry | Connection Lifecycle OS ends a connection still REQUESTED after 7 days (code default) and sends the booking service a closure | `P75`, `CL_DEACTIVATION_P75`, `REQUEST_EXPIRED` |
| decline cooldown, same-connection limit, routing failure limit, held retry | Demand Allocation OS routing rules after a decline or timeout | `P51`, `P195`, `P50`, `P191` |
| permanent refusal | Demand Allocation OS's record that a CSP will not be offered this connection again, written for a decline or a CSP-reported failure | `allocation_csp_exit` with `suppressing = true`; exit types `DECLINE`, `CSP_REPORTED_FAILURE` |
| zero-action window | Booking service check 48 hours after the connection request | `LIFECYCLE_ZERO_ACTION_WINDOW` (`C-01`) |
| zero-interest timer | Two days after the address with no change (legacy groups) | `ZERO_PARTNER_INTEREST_48H` |
| breach timers | End of working hours on the date (21:00 India time, code default): proposed date unconfirmed; confirmed date with no Technician; Technician never arrived | `SLOT_PROPOSED_DATE_BREACHED`, `ROHIT_ASSIGNED_DATE_BREACHED`, `ROHIT_ARRIVED_DATE_BREACHED`; `HANDSHAKE_WORKING_HOURS_END` |
| date-day check-ins | Messages at 09:00 and 15:00 on the date | `LIFECYCLE_SLOT_DAY_MORNING`, `LIFECYCLE_SLOT_DAY_AFTERNOON` |
| 14-day cap, day-5 auto-close | Booking service cancels with a full refund; owned by `booking-fee-to-address` | `LIFECYCLE_CAP_CLOSURE` (`C-05`), `PAID_NOT_CONFIRMED_AUTO_CLOSE` (`C-09`) |
| Handshake auto-verify | The booking service marks the Handshake done 24 hours (code default) after the Wi-Fi password or the first plan | `AUTO_VERIFY_HAPPY_CODE_24H`, `autoVerifyHappyCodeMinutesAfterCreateSignal` |
| Handshake tries | Wrong codes TAS allows per issue; 3, code default; only a resend resets it (TAS route, exposed by the CSP gateway, called by no app; it keeps the same code) | `otpMaxAttemptsPerIssuance`, `OTP_MAX_ATTEMPTS`, guard `GUARD-ES-INSTALL-14` |
| install-day reminder | A daily TAS run (9 in the morning, India time, per a configuration comment; the schedule itself lives outside the code) that counts each CSP's and each named Technician's installs dated today, from the date confirmed to the Handshake, and sends the counts to the notification service | `ES_INSTALL_DAY_REMINDER_SUMMARY`, `ES_INSTALL_DAY_EXECUTOR_SUMMARY`; `install-day-reminder-states`, `install-day-reminder-hour`, route `/internal/task/install-day-reminders` |
| install badges | TAS reminders that raise Install badge to URGENT | `SLOT_PROPOSAL_URGENT`, `TECHNICIAN_ASSIGNMENT_URGENT`, `ARRIVED_AT_SITE_URGENT`, `HAPPY_CODE_SUBMIT_URGENT` |
| task expiry | A TAS timer that would end an on-site install; never scheduled | `TIMER_TASK_EXPIRED`, `TASK_EXPIRED`, `task-expiry-days` |
| CSP date change limit | One CSP date change per install, to a day from tomorrow to 3 days after the current date | `cspRescheduleMax`, `dateChangesMax` |
| automatic re-date | TAS moves a dead date (past, or today after the same-day cutoff) on, at most twice per connection | `BOOKING_SLOT_AUTO_REDATED`, `staleMaxAutoRedates`, cutoff 16:00 |
| IVR slot-call tries | Calls the booking service places to confirm a proposed date; 4 in prod config | `HANDSHAKE_ATTEMPTS_MAX` |
| rating and optical-power check | TAS check at the Technician's rating: rating of 4 or more and optical power from −25 to −8 dBm; read by nothing | `ES_INSTALL_INCENTIVE_EVALUATED`, `customerRatingEligibilityMin` |
| install verification switch | TAS switch that sends each install to the recharge automation service for the ISP renewal photo check before the payout; configuration default on | `ES_INSTALL_VERIFICATION_ENABLED` |
| verification list | The recharge automation service's list of CSPs whose install payout waits for an ISP renewal photo; "verify all opted-out CSPs" off | enabled-CSP list, `verify-all-opt-out` |
| closure switch | Connection Lifecycle OS switch for the two newer closures (tries exhausted, no CSP findable); default on | `EXHAUSTION_CLOSURE_SIGNAL_ENABLED` |
| optical-power range | The range the apps require before the speed test: −25 to −8 dBm | `optical.min`, `optical.max` |
| extra-internet-days count | The extra internet days the install screens state (owner ruling: `freeInternetForDays` is extra internet days): 14 for the older deposit groups, 2 for every other group (CSP gateway constant) | `freeInternetForDays` |
| deposit pending countdown | The customer app's 5-minute wait on an unconfirmed install-day payment, after which it shows "failed" | `SecurityDepositPending` timer (300 seconds) |

## 2. Business branches and actions

| Plain name | Who acts | Meaning | Identifier |
|---|---|---|---|
| connection request | Booking service | Asks Connection Lifecycle OS for a connection, with the ranked CSP list (sent by `booking-fee-to-address`) | `CONNECTION_REQUEST`, `/events/connection-request` |
| customer cancellation | Booking service | Tells Connection Lifecycle OS a booking was cancelled; its source decides whether TAS records a customer or a system cancel | `USER_CANCELLATION`, `USER_INITIATED`, `SYSTEM_INITIATED` |
| allocation assigned, allocation accepted | Demand Allocation OS | The offer to a CSP; the CSP's first act on it | `ALLOCATION_ASSIGNED`, `ALLOCATION_ACCEPTED` |
| routing failure | Demand Allocation OS | No CSP found after the limit | `ALLOC_STATE_ROUTING_FAILURE` |
| accepted, declined, slot selected, Technician assigned | TAS, from the CSP app | The install task events Demand Allocation OS reads | `ES_INSTALL_ACCEPTED`, `ES_INSTALL_DECLINED`, `ES_INSTALL_SLOT_SELECTED`, `ES_INSTALL_TECHNICIAN_ASSIGNED` |
| decline, report failed | CSP or Admin | One CSP app action; TAS treats it as a decline before acceptance and a failure after | `DECLINE`, `REPORT_INSTALLATION_FAILED`; reasons from `/decline-reasons` |
| "the customer said no", "customer unreachable" | CSP or Admin | Two exit reasons after acceptance that open extra sheets for rollout CSPs | `CUSTOMER_CANCELLED`, `CUSTOMER_UNREACHABLE` |
| counted reasons | Quality OS | The reported-failure reasons Quality OS counts against a CSP; seeded with "No one free to install it" only, editable without a release | table `ref_install_attributable_reasons` |
| new-task, cancel and date events | TAS to the notification service | Install task events the notification service passes to the push provider for the owner, Manager Plus and Manager: a new task, a customer cancel, an upstream cancel (acceptance window, reallocation, supersede, routing failure, deactivation, enforcement, exit; not the install deadline), a customer-confirmed date; also the slot-selected event above. The Technician-assigned event above goes to the named person, except one who named themself | `ES_INSTALL_CANDIDATE_CREATED`, `ES_INSTALL_CANCELLED_BY_CUSTOMER`, `ES_INSTALL_CANCELLED_BY_UPSTREAM`, `ES_INSTALL_CUSTOMER_SLOT_CONFIRMED`; push-provider events `install_task_created`, `install_task_assigned`, `install_cancelled_by_customer`, `install_cancelled_by_upstream`, `install_slot_selected`, `install_customer_slot_confirmed`, `install_day_reminder`, `install_day_executor_reminder` |
| install payout push | Compensation OS, through the notification service | The push to the owner and Manager Plus after the install payout is credited, carrying the credited amount; the CSP app shows it as a notification that opens the wallet | push type of the same name as the install payout event below |
| Netbox-side signal | A sender outside the snapshot (the Netbox side) | A queue message that makes the booking service re-push the saved Wi-Fi name and password and set the install marker | queue key of the same name as the Wi-Fi password saved marker; handler `bookingCreateSignal` |
| Technician's full-screen push | The older installation service | A full-screen overlay in the Technician's app for a new install; push-provider pushes are shown as plain notifications instead | `rohit_new_install`, `FpnPayload.Type.NEW_INSTALL` |
| coverage assist | CSP app | A second sheet for some decline reasons, listing the CSP's nearby connections and splitters before it confirms | `triggersCoverageAssist`, `CoverageAssistSheet`, `RolloutCoverageAssistSheet` |
| cancel on site | Nobody (no app sends it) | Ends an install at the home | `CANCEL_ONSITE` |
| supersede | TAS | A new install task on a connection cancels the open one | reason `REASSIGNED_…` |
| CSP date change | CSP or Admin | Moves a date on the task | `rescheduleSlot`, `ES_INSTALL_SLOT_AUTO_REDATED` with `CSP_RESCHEDULE` |
| slot proposal, slot confirmed | TAS; booking service | The CSP's date to the booking service; the agreed date back to TAS | `BOOKING_SLOT_PROPOSAL`; `BOOKING_SLOT_CONFIRMED` |
| Technician assigned, Technician changed, arrival, identity step, wiring done messages | TAS to booking service | Install progress for the booking record | `INSTALLATION_SLOT_ASSIGN`, `INSTALLATION_ROHIT_REASSIGN`, `BOOKING_ROHIT_ARRIVED`, `BOOKING_AADHAR_VERIFIED`, `BOOKING_WIRING_DONE` |
| identity step | Technician | Photos of the customer's Aadhaar card | step `AADHAR`, trigger `AADHAR_SUBMITTED` |
| ISP account step | Technician | The Technician chooses how the customer's ISP account is made (portal, or sent to the office by WhatsApp or call) | step `SHARED` |
| connection-info step | Technician | Netbox identifier, PPPoE ID or static network details, optical power | step `CONNECTION_INFO` |
| deposit payment | Customer | Customer security deposit paid in the customer app | payment key `securityDepositPayment` |
| installation payment | Customer | The pay-at-install groups' first plan, paid on install day; the app forces this key for those groups and the booking service rewrites a deposit key from them | `installationPayment` |
| deposit and first plan payment | Customer, group H | One payment for both | `bookingWithSDPayment` |
| fee-paid message | Booking service | Tells TAS an install-day payment landed | `SUCCESSFULL_PAYMENT_EVENT`, trigger `FEE_PAID` |
| pre-paid flag | TAS | Lets the identity step move straight past the payment step | `pre_paid_bypass_applied`, reason `PRE_PAID_BYPASS` |
| Wi-Fi ready flag | Booking service, read live by TAS | Whether the customer has named the Wi-Fi and, for the live groups, set its password; the CSP app holds the setup at the payment step while it reads false | `customer_wifi_ready`, `customerWifiReady` |
| naming ask | Booking service | A chat message asking the customer to name the Wi-Fi: at arrival, after the deposit or installation payment, or at the rating, by group | `NETBOX_NAMING_ASK` |
| create account, create plan | TAS, then booking service | At the speed-test step: the customer account, then the first plan | `BOOKING_CREATE_ACCOUNT`, `BOOKING_CREATE_PLAN`, first-plan call `ActivateInternet` |
| Wi-Fi password saved | Customer | Makes the Handshake code and can arm the auto-verify | `BOOKING_CREATE_SIGNAL` |
| Netbox ready message | Booking service | Chat message after the first plan, with a connect button | `NETBOX_READY_CONNECT`, `NETBOX_CONFIGURATION_COMPLETED` |
| task-cancelled message | TAS to booking service | An install ended; a missing "further attempts" flag reads as final | `BOOKING_INSTALL_TASK_CANCELLED`, `furtherAttemptsExpected` |
| closure | Connection Lifecycle OS to booking service | Close the booking with a full refund | `BOOKING_INSTALL_CLOSURE_EXHAUSTED`, `BOOKING_CONNECTION_DEACTIVATED`; reasons `CL_CLOSURE_ATTEMPTS_EXHAUSTED`, `CL_CLOSURE_NO_CSP_FINDABLE` |
| bind | CSP or Technician (connection-info step) | Names the Netbox on the connection | `DEVICE_BOUND_TO_CONNECTION`; from a Netbox under recovery, `DEVICE_RESCUED` |
| installation confirmed, installation signal | TAS, at the Handshake | Activates the connection; deploys the Netbox | `CUSTOMER_INSTALLATION_CONFIRMED`, `CUSTOMER_INSTALLATION_SIGNAL` |
| Netbox not bound | Connection Lifecycle OS | Sends the connection back to REQUESTED | `BINDING_FAILURE` |
| install outcome | TAS to Quality OS | The install's final outcome for quality, with an on-time flag | `TAS_INSTALL_TERMINAL`, `ON_TIME_ACTIVE`, `LATE_ACTIVE` |
| install verification, install seed, ISP renewal confirmed, install payout | TAS; recharge automation; Renewal Validator; Compensation OS | The chain that pays the CSP for an install; for listed CSPs it waits on a photo of the CSP's ISP renewal | `ES_INSTALL_VERIFICATION_REQUESTED`; window reference `INSTALL:<task>`; `RECHARGE_CONFIRMED`; `BASE_PAYOUT_CREDIT`, `COMP_CONNECTION_CREDIT_ISSUED` |
| installed stage | Booking service | Announces "installed" to IVR; sent even on a wrong code | `VERIFY_HAPPY_CODE_DONE` |
| IVR answers | Customer | Press 1 to accept, 2 for another try, 9 for a callback | `CUSTOMER_HANDSHAKE_COMPLETED`; `YES`, `NO`, `RESCHEDULE` |
| welcome offer redemption | Booking service | At the Handshake, asks the customer offer service to redeem the booking's offer as a further plan of extra internet days | `redeemAfterActivation` |
| dominance | CSP | A CSP scheme that changes the install payout shown and paid | `DOMINANCE`, `dominanceOptedIn`; review tracks `DOMINANCE`, `BAU_FLAGGED` |

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|
| booking group | Booking service; drawn by the customer app | The variant a booking runs; defined in `booking-fee-to-address`. Here it decides the install-day payment and which naming and payment screens run | `group_name`; app experiment `cost_breakdown_flow`, split key `BOOKING_FLOW_SPLIT_I3J4J5`, app default `J5N` |
| deposit group | Booking service | Live group that pays a customer security deposit on install day | `I3`; older bookings `I`, `I1` |
| plan-at-booking group | Booking service | Live group whose booking payment is its first plan (booking fee 0; owner ruling 2026-10-10: code governs); no deposit; TAS stamps its deposit paid | `J3` |
| July 2026 journey | Booking service | An older group, July to August 2026 bookings only, folded into the plan-at-booking group and no longer assigned; the booking service treats it like group G (the booking payment is the first plan; owner ruling 2026-10-10). In this folder it runs as the plan-at-booking group does: TAS stamps its deposit paid | `J2` |
| pay-at-install groups | Booking service | Live groups: booking fee at booking, first plan as an installation payment on install day, no deposit | `J4N`, `J4R`, `J5N`, `J5R` (families `J4`, `J5`) |
| legacy standard bookings | Booking service | Older bookings: booking fee, then the CSP proposes the date | no group, `C`, `D`, `E`, `F` |
| group G, group H | Booking service | Older bookings with no booking fee; the CSP proposes the date. G pays its first plan after the date; H pays deposit and first plan together | `G`, `H` |
| customer-slot groups | Booking service | Groups whose customer picks the date and that never record a deposit | `J1` to `J5R` (`isCustomerSlotProposer`; `J1` has no live bookings) |
| slot-first groups | Booking service | Groups where the customer picks the date; some booking service rules still use this set | `I`, `I1`, `I3`, `J1` to `J5R` |
| Handshake code | Booking service | The 4-digit code the customer reads to the Technician; the apps call it the happy code | `otp`, flag `is_verify_happy_code` |
| install task | TAS | The CSP's install work for one allocation | execution candidate |
| Booking install marker | Booking service | The last install signal on the booking | `integration_point` |
| Booking refund timer | Booking service | The stage that last armed a refund timer whose handler does nothing | `booking_state` |
| Customer booking state | Booking service | What the customer is told | `lifecycle_state` |
| ranked CSP list | Booking service, from Genie serviceability | The CSPs the connection request names; Demand Allocation OS uses it only as a filter | `rankOrderPartners`, `candidateCsps` |
| payout line | CSP gateway | The install payout amount the CSP app shows | `commission_display`; ₹750 fallback `payout_amount_paise` |
| deposit amount | TAS | The deposit the install task carries: the booking's, 0 for the plan-at-booking group, ₹300 when the booking has none | `sd_amount`, `DEFAULT_SD_AMOUNT` |
| total paid | Booking service | Booking payment plus deposit plus first-plan amount, quoted at closure | — |
| red card | CSP gateway | The CSP app card shown overdue once the task's deadline passes, worked out at each read; the Technician's app, matching only uppercase, never shows it | `timer_state` `overdue` |

## 4. Words that clash

| Code word | What it means here | Write |
|---|---|---|
| `ROHIT` in states and messages | The Technician | Technician |
| `PARTNER_RATED` | The customer rated the visit, not a CSP rating | customer rated the visit |
| `LeadStatus`, `LeadPaymentStatus`, "lead" in Wiom Hub | The booking | booking |
| `SD`, `security_fee_status`, "security fee", "PayG" in apps | The customer security deposit, not the CSP's Security Deposit | customer security deposit |
| `OTP`, "happy code" | The Handshake code | Handshake code |
| `G2`, `G2_TRIGGERED` | The address saved and the connection request sent | address saved |
| `RECHARGE` in `SLOT_CONFIRMED_RECHARGE_PENDING` | Held until any qualifying payment, not only a first plan | date held for payment |
| `CONNECTION_ACTIVE` (install task) | The CSP rated the customer; not Connection: ACTIVE | Install task: CONNECTION_ACTIVE |
| "booking confirmed" message | Sent when the request goes to the CSP side, not the canonical Confirm | booking sent to the CSP side |
| `RECHARGE_CONFIRMED` (Renewal Validator) | The CSP's ISP renewal for the connection confirmed; here the first ISP renewal window at install. Not a customer recharge | ISP renewal confirmed |
| The Technician's app audio and the CSP app's proof copy that call the CSP's work a "recharge" (`isp_recharge.mp3`, "Recharge proof") | The CSP's ISP renewal of the customer's ISP account | ISP renewal |
| `CUSTOMER_SLOT_CONFIRMED` (Booking status) | For the plan-at-booking and pay-at-install groups, written at payment before any date exists | CUSTOMER_SLOT_CONFIRMED, saying whether a date exists |
| `NETBOX_CONFIGURED` | The first plan is active | first plan active |
| `DEVICE_ALLOTED` | The customer account exists and the Netbox is mapped | account created |
| "lottery" in CSP app and Technician's app copy | The retired Technician bonus | (do not use) |
| "installer", "executor" in code | Technician (the person named on the install task) | Technician |
| `UNSERVICEABLE_V2` | Every system cancel, whatever the cause | system cancel |
| "rating" | Two ratings: the customer rates the visit (booking service); the CSP or Technician rates the customer (TAS) | customer's rating of the visit; Technician's rating of the customer |
| `FPN` | The CSP app's full-page push | full-page push |
| "Technician app" | The Technician's app; the global terminology files leave it unnamed and say not to invent a name | the Technician's app (a plain description, until the owner names it) |
| "connection" in app copy for the customer ("the connection pays") | The customer | customer |

## 5. Proposed terms

| Term | Meaning | For which file | Status |
|---|---|---|---|
| booking group | The variant a booking runs: who picks the install date, what the customer pays when, and the first plan | Wiom-Operational-Terminology.md | Proposed 2026-10-08 (shared with `booking-fee-to-address`) |
| Handshake code | The 4-digit code the customer reads to the Technician to complete the install Handshake; the apps call it the happy code | Wiom-Operational-Terminology.md | Proposed 2026-10-08 |
| acceptance window | The time a CSP has to act on a new allocation before it moves to another CSP | Wiom-System-Terminology.md | Proposed 2026-10-08 |
| legacy payment service, legacy task service, user registry | The older payment service the apps pay through (code not in the snapshot); the older installation task service; the customer account registry | Wiom-System-Terminology.md | Proposed 2026-10-08 |
| recharge automation | Also runs the review of the CSP's ISP renewal photo that releases the install payout | Wiom-System-Terminology.md | Proposed 2026-10-08 |
| install-day payment | The payment the customer makes on install day: the customer security deposit, or the pay-at-install groups' first plan | Wiom-Operational-Terminology.md | Proposed 2026-10-09 |
| CSP gateway | The CSP platform's edge for the CSP app and the Technician's app: it builds the home feed and install detail from TAS, checks members on assignment, and passes commands to TAS | Wiom-System-Terminology.md | Proposed 2026-10-09 (used in `booking-to-install` too) |
| notification service | The CSP platform service that passes TAS's and Compensation OS's events to the push provider for the CSP's owner, Manager Plus and Manager, or for one named person | Wiom-System-Terminology.md | Proposed 2026-10-09; meaning widened 2026-10-10 |
| push provider | The outside service (CleverTap) that receives the notification service's events; its campaigns, set outside the code, decide which events become pushes and their words | Wiom-System-Terminology.md | Proposed 2026-10-10 |
| Netbox remote service | The service outside the snapshot that receives the booking service's Wi-Fi name and password pushes for a Netbox | Wiom-System-Terminology.md | Proposed 2026-10-09 |
