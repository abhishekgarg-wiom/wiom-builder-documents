# Address to Install: terminology

Status: DRAFT · As of: 2026-10-14 · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values. `booking-fee-to-address`, the upstream folder, defines each word the two
folders share; the row here says "see `booking-fee-to-address` terminology" and adds what this workflow does with
it. This folder writes booking groups by their codes, and sets of them by the set names in §3, each defined by the
codes it contains.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|
| acceptance window | Time a CSP has to act on an allocation before it moves to another CSP (Demand Allocation OS); 2 hours, code default, at any hour | `P41`, `CL_SYSTEM_ACCEPTANCE_TIMEOUT`, cancel reason `TIMEOUT_P41`; working-hours gating `p41-working-hours-gating` |
| acceptance rollout | Per-CSP TAS setting that adds an explicit accept step before any work; modes off, pilot, all (code default off) | `CspAcceptanceRolloutMode` `OFF`, `PILOT`, `ALL`; cohorts `LEGACY`, `ROLLOUT`; table `install_csp_acceptance_rollout` |
| rollout decline cohort | Per-task flag the CSP app reads to choose which decline, dismiss and coverage sheets it shows | `isRolloutDeclineCohort`, `csp_acceptance_cohort` |
| booking decision screens | CSP app switch for the accept, date and acknowledgement screens on a customer-dated booking | remote flag `booking_decision`; `bookingDecisionEnabled` |
| install deadline, happy code follow-up clock | TAS clocks from the end of the confirmed date (or task creation before a date). The first fails the install if the connection-info step is not done. The second (off by default) raises the badge and emits an internal follow-up issue, which nothing subscribes to, when no task completion handshake has passed 24 hours later | `P74` Clock A, `p74.config-grace-hours`, cancel reason `TIMEOUT_P74`, subreason `CSP_NO_SHOW`; Clock B `confirm-clock-enabled`, `confirm-buffer-hours`, issue event `ES_INSTALL_ISSUE_REPORTED_INTERNAL` reason `P74_HAPPY_CODE_TIMEOUT` |
| install tries | Install failures Connection Lifecycle OS allows before it ends the connection; 3, code default | `P78` |
| request expiry | see `booking-fee-to-address` terminology. Here it ends a connection still REQUESTED after 7 days (`code default`) | `P75`, `CL_DEACTIVATION_P75`, `REQUEST_EXPIRED` |
| decline cooldown, same-connection limit, routing failure limit, held retry | Demand Allocation OS routing rules after a decline or timeout | `P51`, `P195`, `P50`, `P191` |
| permanent refusal | Demand Allocation OS's record that a CSP will not be offered this connection again, written for a decline or a CSP-reported failure | `allocation_csp_exit` with `suppressing = true`; exit types `DECLINE`, `CSP_REPORTED_FAILURE` |
| zero-action window | see `booking-fee-to-address` terminology. It fires in this workflow, 48 hours (`code default`) after the connection request | `LIFECYCLE_ZERO_ACTION_WINDOW` (`C-01`) |
| zero-interest timer | Two days after the address with no change (groups C to H) | `ZERO_PARTNER_INTEREST_48H` |
| breach timers | End of working hours on the date (21:00 India time, code default): proposed date unconfirmed; confirmed date with no Technician; Technician never arrived | `SLOT_PROPOSED_DATE_BREACHED`, `ROHIT_ASSIGNED_DATE_BREACHED`, `ROHIT_ARRIVED_DATE_BREACHED`; `HANDSHAKE_WORKING_HOURS_END` |
| slot-day check-ins | see `booking-fee-to-address` terminology | `LIFECYCLE_SLOT_DAY_MORNING`, `LIFECYCLE_SLOT_DAY_AFTERNOON` |
| 14-day cap, day-5 auto-close | see `booking-fee-to-address` terminology | `LIFECYCLE_CAP_CLOSURE` (`C-05`), `PAID_NOT_CONFIRMED_AUTO_CLOSE` (`C-09`) |
| happy code auto-verify | The booking service marks the happy code verified, and so the task completion handshake done, 24 hours (code default) after the Wi-Fi password or the first plan | `AUTO_VERIFY_HAPPY_CODE_24H`, `autoVerifyHappyCodeMinutesAfterCreateSignal` |
| happy code tries | Wrong codes TAS allows per issue; 3, code default; only a resend resets it (TAS route, exposed by the CSP gateway, called by no app; it keeps the same code) | `otpMaxAttemptsPerIssuance`, `OTP_MAX_ATTEMPTS`, guard `GUARD-ES-INSTALL-14` |
| install-day reminder | A daily TAS run (9 in the morning, India time, per a configuration comment; the schedule itself lives outside the code) that counts each CSP's and each named Technician's installs dated today, from the date confirmed to the task completion handshake, and sends the counts to the CSP notification service | `ES_INSTALL_DAY_REMINDER_SUMMARY`, `ES_INSTALL_DAY_EXECUTOR_SUMMARY`; `install-day-reminder-states`, `install-day-reminder-hour`, route `/internal/task/install-day-reminders` |
| install badges | TAS reminders that raise Install badge to URGENT | `SLOT_PROPOSAL_URGENT`, `TECHNICIAN_ASSIGNMENT_URGENT`, `ARRIVED_AT_SITE_URGENT`, `HAPPY_CODE_SUBMIT_URGENT` |
| task expiry | A TAS timer that would end an on-site install; never scheduled | `TIMER_TASK_EXPIRED`, `TASK_EXPIRED`, `task-expiry-days` |
| CSP date change limit | One CSP date change per install, to a day from tomorrow to 3 days after the current date | `cspRescheduleMax`, `dateChangesMax` |
| automatic re-date | TAS moves a dead date (past, or today after the same-day cutoff) on, at most twice per connection | `BOOKING_SLOT_AUTO_REDATED`, `staleMaxAutoRedates`, cutoff 16:00 |
| IVR slot-call tries | Calls the booking service places to confirm a proposed date; 6 (code default) | `HANDSHAKE_ATTEMPTS_MAX` |
| rating and optical-power check | TAS check at the Technician's rating: rating of 4 or more and optical power from −25 to −8 dBm; read by nothing | `ES_INSTALL_INCENTIVE_EVALUATED`, `customerRatingEligibilityMin` |
| install verification switch | TAS switch that sends each install to the recharge automation service for the ISP renewal photo check before the Installation ISP Renewal Payout; configuration default on | `ES_INSTALL_VERIFICATION_ENABLED` |
| verification list | see `recharge-to-isp-renewal` terminology, which owns the proof review (owner rulings OQ-R1, OQ-R2). Here: the CSPs whose Installation ISP Renewal Payout waits for an ISP renewal photo; "verify all opted-out CSPs" off | enabled-CSP list, `verify-all-opt-out` |
| closure switch | Connection Lifecycle OS switch for the two newer closures (tries exhausted, no CSP findable); default on | `EXHAUSTION_CLOSURE_SIGNAL_ENABLED` |
| optical-power range | The range the apps require before the speed test: −25 to −8 dBm | `optical.min`, `optical.max` |
| extra-internet-days count | The extra internet days the install screens state (owner ruling: `freeInternetForDays` is extra internet days): 14 for groups I and I1, 2 for every other group, I3 included (CSP gateway constant). For groups I, I1 and I3 the free first plan is the Acquisition Offer; this count is a constant, not that plan's length | `freeInternetForDays` |
| deposit pending countdown | The customer app's 5-minute wait on an unconfirmed install-day payment, after which it shows "failed" | `SecurityDepositPending` timer (300 seconds) |

## 2. Business branches and actions

| Plain name | Who acts | Meaning | Identifier |
|---|---|---|---|
| connection request | Booking service | see `booking-fee-to-address` terminology (the word: Operational Terminology §7.2) | `CONNECTION_REQUEST`, `/events/connection-request` |
| customer cancellation | Booking service | see `booking-fee-to-address` terminology | `USER_CANCELLATION`, `USER_INITIATED`, `SYSTEM_INITIATED` |
| allocation assigned, allocation accepted | Demand Allocation OS | The offer to a CSP; the CSP's first act on it | `ALLOCATION_ASSIGNED`, `ALLOCATION_ACCEPTED` |
| routing failure | Demand Allocation OS | No CSP found after the limit | `ALLOC_STATE_ROUTING_FAILURE` |
| accepted, declined, slot selected, Technician assigned | TAS, from the CSP app | The install task events Demand Allocation OS reads | `ES_INSTALL_ACCEPTED`, `ES_INSTALL_DECLINED`, `ES_INSTALL_SLOT_SELECTED`, `ES_INSTALL_TECHNICIAN_ASSIGNED` |
| decline, report failed | CSP or Admin | One CSP app action; TAS treats it as a decline before acceptance and a failure after | `DECLINE`, `REPORT_INSTALLATION_FAILED`; reasons from `/decline-reasons` |
| "the customer said no", "customer unreachable" | CSP or Admin | Two exit reasons after acceptance that open extra sheets for rollout CSPs | `CUSTOMER_CANCELLED`, `CUSTOMER_UNREACHABLE` |
| counted reasons | Quality OS | The reported-failure reasons Quality OS counts against a CSP; seeded with "No one free to install it" only, editable without a release | table `ref_install_attributable_reasons` |
| new-task, cancel and date events | TAS to the CSP notification service | Install task events the CSP notification service passes to the push provider for the owner, Manager Plus and Manager: a new task, a customer cancel, an upstream cancel (acceptance window, reallocation, supersede, routing failure, deactivation, enforcement, exit; not the install deadline), a customer-confirmed date; also the slot-selected event above. The Technician-assigned event above goes to the named person, except one who named themself | `ES_INSTALL_CANDIDATE_CREATED`, `ES_INSTALL_CANCELLED_BY_CUSTOMER`, `ES_INSTALL_CANCELLED_BY_UPSTREAM`, `ES_INSTALL_CUSTOMER_SLOT_CONFIRMED`; push-provider events `install_task_created`, `install_task_assigned`, `install_cancelled_by_customer`, `install_cancelled_by_upstream`, `install_slot_selected`, `install_customer_slot_confirmed`, `install_day_reminder`, `install_day_executor_reminder` |
| Installation ISP Renewal Payout push | Compensation OS, through the CSP notification service | The push to the owner and Manager Plus after the Installation ISP Renewal Payout is credited, carrying the credited amount; the CSP app shows it as a notification that opens the wallet | push type of the same name as the Installation ISP Renewal Payout event below |
| Netbox-side signal | A sender outside the snapshot (the Netbox side) | A queue message that makes the booking service re-push the saved Wi-Fi name and password and set the install marker | queue key of the same name as the Wi-Fi password saved marker; handler `bookingCreateSignal` |
| Technician App FPN | The legacy installation service | The FPN the Technician App shows for a new install; its only sender is the legacy installation service, and push-provider pushes are shown as plain notifications instead | `rohit_new_install`, `FpnPayload.Type.NEW_INSTALL` |
| coverage assist | CSP app | A second sheet for some decline reasons, listing the CSP's nearby connections and splitters before it confirms | `triggersCoverageAssist`, `CoverageAssistSheet`, `RolloutCoverageAssistSheet` |
| cancel on site | Nobody (no app sends it) | Ends an install at the home | `CANCEL_ONSITE` |
| supersede | TAS | A new install task on a connection cancels the open one | reason `REASSIGNED_…` |
| CSP date change | CSP or Admin | Moves a date on the task | `rescheduleSlot`, `ES_INSTALL_SLOT_AUTO_REDATED` with `CSP_RESCHEDULE` |
| slot proposal | TAS | The CSP's date to the booking service | `BOOKING_SLOT_PROPOSAL` |
| slot-confirmed message | Booking service | see `booking-fee-to-address` terminology. Here it carries the agreed date to TAS | `BOOKING_SLOT_CONFIRMED` |
| Technician assigned, Technician changed, arrival, identity step, wiring done messages | TAS to booking service | Install progress for the booking record | `INSTALLATION_SLOT_ASSIGN`, `INSTALLATION_ROHIT_REASSIGN`, `BOOKING_ROHIT_ARRIVED`, `BOOKING_AADHAR_VERIFIED`, `BOOKING_WIRING_DONE` |
| identity step | Technician | Photos of the customer's Aadhaar card | step `AADHAR`, trigger `AADHAR_SUBMITTED` |
| ISP account step | Technician | The Technician chooses how the customer's ISP account is made (portal, or sent to the office by WhatsApp or call) | step `SHARED` |
| connection-info step | Technician | Netbox identifier, PPPoE ID or static network details, optical power | step `CONNECTION_INFO` |
| deposit payment | Customer | Customer security deposit paid in the customer app | payment key `securityDepositPayment` |
| installation payment | Customer | The J4 and J5 groups' first plan, paid on install day; the app forces this key for those groups and the booking service rewrites a deposit key from them | `installationPayment` |
| deposit and first plan payment | Customer, group H | see `booking-fee-to-address` terminology | `bookingWithSDPayment` |
| fee-paid message | Booking service | Tells TAS an install-day payment landed | `SUCCESSFULL_PAYMENT_EVENT`, trigger `FEE_PAID` |
| pre-paid flag | TAS | Lets the identity step move straight past the payment step | `pre_paid_bypass_applied`, reason `PRE_PAID_BYPASS` |
| Wi-Fi ready flag | Booking service, read live by TAS | Whether the customer has named the Wi-Fi and, for the live groups, set its password; the CSP app holds the setup at the payment step while it reads false | `customer_wifi_ready`, `customerWifiReady` |
| naming ask | Booking service | A chat message asking the customer to name the Wi-Fi: at arrival, after the deposit or installation payment, or at the rating, by group | `NETBOX_NAMING_ASK` |
| create account, create plan | TAS, then booking service | At the speed-test step: TAS's create-account message, then the booking service's create-plan message, with which the booking service asks the customer backend to activate the first plan | `BOOKING_CREATE_ACCOUNT`, `BOOKING_CREATE_PLAN`, first-plan call `ActivateInternet` |
| Wi-Fi password saved | Customer | Makes the happy code and can arm the auto-verify | `BOOKING_CREATE_SIGNAL` |
| Netbox ready message | Booking service | Chat message after the first plan, with a connect button. For a booking with no group it, and the code-submitted message, carry the activated first plan's days in the free-plan-days value; nothing in the code read commits those days at booking, so the code only announces them after install | `NETBOX_READY_CONNECT`, `NETBOX_CONFIGURATION_COMPLETED` |
| task-cancelled message | TAS to booking service | see `booking-fee-to-address` terminology | `BOOKING_INSTALL_TASK_CANCELLED`, `furtherAttemptsExpected` |
| closure | Connection Lifecycle OS to booking service | see `booking-fee-to-address` terminology | `BOOKING_INSTALL_CLOSURE_EXHAUSTED`, `BOOKING_CONNECTION_DEACTIVATED`; reasons `CL_CLOSURE_ATTEMPTS_EXHAUSTED`, `CL_CLOSURE_NO_CSP_FINDABLE` |
| bind | CSP or Technician (connection-info step) | Names the Netbox on the connection | `DEVICE_BOUND_TO_CONNECTION` |
| rescue | Asset Custody OS | Here: a bind of a Netbox under recovery, which cancels its pickup. `netbox-recovery` uses the same word and event for a customer's recharge or cancel that keeps the Netbox | `DEVICE_RESCUED` |
| installation confirmed, installation signal | TAS, at the task completion handshake | Activates the connection; deploys the Netbox | `CUSTOMER_INSTALLATION_CONFIRMED`, `CUSTOMER_INSTALLATION_SIGNAL` |
| Netbox not bound | Connection Lifecycle OS | Sends the connection back to REQUESTED | `BINDING_FAILURE` |
| install outcome | TAS to Quality OS | The install's final outcome for quality, with an on-time flag | `TAS_INSTALL_TERMINAL`, `ON_TIME_ACTIVE`, `LATE_ACTIVE` |
| install verification requested | TAS | Sent at the task completion handshake: the first link of the chain that pays the CSP the Installation ISP Renewal Payout; for listed CSPs the chain waits on a photo of the CSP's ISP renewal | `ES_INSTALL_VERIFICATION_REQUESTED` |
| install seed | Recharge automation | Asks the Renewal Validator to open the first ISP renewal window for the install | window reference `INSTALL:<task>` |
| ISP renewal confirmed | Renewal Validator | see `recharge-to-isp-renewal` terminology. Here: the first ISP renewal window confirmed at install, which Compensation OS pays | `RECHARGE_CONFIRMED` |
| ISP renewal payout entry | Compensation OS | The base payout credit for the window; at install it is the Installation ISP Renewal Payout | `BASE_PAYOUT_CREDIT` |
| payout credit issued | Compensation OS | One per base payout credit; its push tells the CSP | `COMP_CONNECTION_CREDIT_ISSUED` |
| installed stage | Booking service | Announces "installed" to IVR; sent even on a wrong code | `VERIFY_HAPPY_CODE_DONE` |
| IVR answers | Customer | Press 1 to accept, 2 for another try, 9 for a callback | `CUSTOMER_HANDSHAKE_COMPLETED`; `YES`, `NO`, `RESCHEDULE` |
| Acquisition Offer redemption | Booking service | At the task completion handshake, asks the customer offer service to redeem the booking's Acquisition Offer: an entitlement extension given as a further plan of extra internet days | `redeemAfterActivation` |
| dominance pilot | CSP | The global term; here it changes the Installation ISP Renewal Payout the CSP app shows and Compensation OS pays | `dominanceOptedIn` |
| verification tracks | Recharge automation | see `recharge-to-isp-renewal` terminology. Here: which review an install's ISP renewal photo gets | `DOMINANCE`, `BAU_FLAGGED` |

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|
| booking group | Booking service; drawn by the customer app | The global term; the codes: see `booking-fee-to-address` terminology. Here a group decides the install-day payment and which naming and payment screens run | `group_name`; app experiment `cost_breakdown_flow`, split key `BOOKING_FLOW_SPLIT_I3J4J5`, app default `J5N` |
| I3 | Booking service | see `booking-fee-to-address` terminology. Here it pays the customer security deposit on install day | `I3` |
| I1 | Booking service | see `booking-fee-to-address` terminology (I and I1). Here they run as I3 does, except that the install screens state 14 extra internet days | `I`, `I1` |
| J3 | Booking service | see `booking-fee-to-address` terminology. Here TAS stamps its deposit paid | `J3` |
| J2 | Booking service | see `booking-fee-to-address` terminology. Here it runs as group J3 does: TAS stamps its deposit paid | `J2` |
| J4N, J4R, J5N, J5R (families J4, J5) | Booking service | see `booking-fee-to-address` terminology. Here they pay the first plan as an installation payment on install day | `J4N`, `J4R`, `J5N`, `J5R` (families `J4`, `J5`) |
| J1 | Booking service | see `booking-fee-to-address` terminology: declared, with no live booking. Here it collects on site as groups C to H do | `J1` |
| group G, group H | Booking service | see `booking-fee-to-address` terminology | `G`, `H` |
| happy code record | Booking service | The happy code as the booking service keeps it: 4 digits, made when the customer saves the Wi-Fi password; the flag records that the booking service's check passed | `otp`, flag `is_verify_happy_code` |
| install task record | TAS | TAS's record of one install task, for one allocation | execution `candidate` |
| install marker | Booking service | see `booking-fee-to-address` terminology. Its lifecycle here is Install marker, in `02-lifecycles.md` | `integration_point` |
| Booking refund timer | Booking service | see `booking-fee-to-address` terminology | `booking_state` |
| Customer booking state | Booking service | see `booking-fee-to-address` terminology | `lifecycle_state` |
| ranked CSP list | Booking service, from Genie serviceability | see `booking-fee-to-address` terminology. Here Demand Allocation OS uses it as a filter, not as a ranking | `rankOrderPartners`, `candidateCsps` |
| payout line | CSP gateway | The Installation ISP Renewal Payout amount the CSP app shows on the install card: the stored display amount, or ₹750 when none | `commission_display`; ₹750 fallback `payout_amount_paise` |
| deposit amount | TAS | The deposit the install task carries: the booking's, 0 for group J3, ₹300 when the booking has none | `sd_amount`, `DEFAULT_SD_AMOUNT` |
| total paid | Booking service | see `booking-fee-to-address` terminology. Not quoted at a closure: the closure's cancel message carries the refund amount | — |
| red card | CSP gateway | The CSP app card shown overdue once the task's deadline passes, worked out at each read; the Technician App, matching only uppercase, never shows it | `timer_state` `overdue` |

Sets of groups the folder names. Each set is defined by the codes it contains. The codes are how flows are counted
for measurement, so a sentence about one group's behaviour names that group's code, not a set.

| Set | Codes | What they share |
|---|---|---|
| live groups | I3, J3, J4N, J4R, J5N, J5R | see `booking-fee-to-address` terminology |
| J4 and J5 groups | J4N, J4R, J5N, J5R (families J4, J5) | see `booking-fee-to-address` terminology. The first plan as an installation payment on install day; no deposit |
| J groups | J1, J2, J3, J4N, J4R, J5N, J5R, and the family keys J4, J5 (`isCustomerSlotProposer`) | see `booking-fee-to-address` terminology. Here the booking service records no deposit for them |
| I and J groups | I, I1, I3 and the J groups (`isSlotFirst`) | see `booking-fee-to-address` terminology. Some booking service rules on install day still use this set |
| groups C to H | C, D, E, F, G, H, and bookings with no group | see `booking-fee-to-address` terminology |
| legacy standard bookings | C, D, E, F, and bookings with no group | The groups C to H bookings that pay a booking fee |

## 4. Words that clash

| Code word | What it means here | Write |
|---|---|---|
| `ROHIT` in states and messages | The Technician | Technician |
| `PARTNER_RATED` | The customer rated the visit, not a CSP rating | customer rated the visit |
| `LeadStatus`, `LeadPaymentStatus`, "lead" in Wiom Hub | The booking | booking |
| `SD`, `security_fee_status`, "security fee", "PayG" in apps | The customer security deposit, not the CSP's Security Deposit | customer security deposit |
| `OTP`, `otp` | The happy code | happy code |
| `G2`, `G2_TRIGGERED` | The address saved and the connection request sent; no stage-G2 serviceability check runs there (`booking-fee-to-address` terminology) | address saved and request sent |
| `RECHARGE` in `SLOT_CONFIRMED_RECHARGE_PENDING` | See `booking-fee-to-address` terminology: held until any qualifying payment, a first plan or another | date held for payment |
| `CONNECTION_ACTIVE` (install task) | The CSP rated the customer; not Connection: ACTIVE | Install task: CONNECTION_ACTIVE |
| "booking confirmed" message | See `booking-fee-to-address` terminology (its "Words that clash"): the message is meant to mark Booking Confirmed, and sending it without a connection request is the divergence | booking-confirmed message |
| `RECHARGE_CONFIRMED` (Renewal Validator) | The CSP's ISP renewal for the connection confirmed; here the first ISP renewal window at install. Not a customer recharge | ISP renewal confirmed |
| The Technician App audio and the CSP app's proof copy that call the CSP's work a "recharge" (`isp_recharge.mp3`, "Recharge proof") | The CSP's ISP renewal of the customer's ISP account | ISP renewal |
| `CUSTOMER_SLOT_CONFIRMED` (Booking status) | For group J3 and the J4 and J5 groups, written at payment before any date exists | CUSTOMER_SLOT_CONFIRMED, saying whether a date exists |
| `NETBOX_CONFIGURED` | The first plan is active | first plan active |
| `DEVICE_ALLOTED` | The customer account exists and the Netbox is mapped | account created |
| "lottery" in CSP app and Technician App copy | The retired Technician bonus | (do not use) |
| "installer", "executor" in code | Technician (the person named on the install task) | Technician |
| `UNSERVICEABLE_V2` | See `booking-fee-to-address` terminology: every system cancel, whatever the cause | system cancel |
| "rating" | Two ratings: the customer rates the visit (booking service); the CSP or Technician rates the customer (TAS) | customer's rating of the visit; Technician's rating of the customer |
| "connection" in app copy for the customer ("the connection pays") | The customer | customer |

## 5. Proposed terms

| Term | Meaning | For which file | Status |
|---|---|---|---|
| acceptance window | The time a CSP has to act on a new allocation before it moves to another CSP | Wiom-System-Terminology.md | Proposed 2026-10-08 |

Ruled on 2026-10-13 and now in the global files, so no longer proposed here: booking group, happy code,
install-day payment (Operational Terminology); legacy payment service, legacy task service, legacy
user registry, recharge automation's Installation ISP renewal proof review, CSP gateway, CSP notification service,
push provider, Netbox remote service (System Terminology).
