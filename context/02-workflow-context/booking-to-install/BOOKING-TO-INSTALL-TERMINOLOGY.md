# Booking to Install: terminology

Status: DRAFT · As of: 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|
| acceptance window | Time a CSP has to act on an allocation before it moves to another CSP (Demand Allocation OS); 2 hours, code default | `P41`, `CL_SYSTEM_ACCEPTANCE_TIMEOUT`, cancel reason `TIMEOUT_P41` |
| acceptance rollout | Per-CSP switch in TAS that adds an explicit accept step before any work; modes off, pilot, all (default off) | `OFF`, `PILOT`, `ALL`; CSP app remote flag `booking_decision` |
| install deadline | TAS clock from the end of the confirmed day; fails the install if the connection-info step is not done | `P74` (Clock A), cancel reason `TIMEOUT_P74`; a second clock, Clock B, is off by default |
| install tries | Install failures Connection Lifecycle OS allows before it ends the connection; 3, code default | `P78` |
| request expiry | Connection Lifecycle OS ends a connection still REQUESTED after 7 days (code default) and sends the booking service a refund closure | `P75`, `CL_DEACTIVATION_P75` |
| decline cooldown, same-connection limit, routing failure limit, held retry | Demand Allocation OS routing rules after a decline or timeout | `P51`, `P195`, `P50`, `P191` |
| paid-not-confirmed reminders, day-5 auto-close | Booking service reminders every 6 working hours while no address is in, and the cancel-with-refund at day 5 | `PAID_NOT_CONFIRMED_REMINDER` (`C-08`), `PAID_NOT_CONFIRMED_AUTO_CLOSE` (`C-09`) |
| zero-action window | Booking service check 48 hours after the booking is confirmed | `LIFECYCLE_ZERO_ACTION_WINDOW` (`C-01`) |
| 14-day cap | Booking service cancel with full refund 14 days after the first payment | `LIFECYCLE_CAP_CLOSURE` (`C-05`) |
| older 14-day refund entry | A second 14-day cancel-with-refund the booking payment arms; re-arms by 24 hours while an install is in progress | refund booking entry, `AUTOMATIC_REFUND` |
| zero-interest timer | Two days after the address with no CSP action | `ZERO_PARTNER_INTEREST_48H` |
| breach timers | End of working hours on the slot day (21:00 India time, code default): proposed date unconfirmed; confirmed date with no Technician; Technician never arrived | `SLOT_PROPOSED_DATE_BREACHED`, `ROHIT_ASSIGNED_DATE_BREACHED` (routed to the confirmed-date check), `ROHIT_ARRIVED_DATE_BREACHED`; `HANDSHAKE_WORKING_HOURS_END` |
| slot-day check-ins | Messages at 09:00 and 15:00 on the slot day | `LIFECYCLE_SLOT_DAY_MORNING`, `LIFECYCLE_SLOT_DAY_AFTERNOON` |
| Handshake auto-verify | The booking service marks the Handshake done 24 hours (code default) after the Wi-Fi password or the first plan | `AUTO_VERIFY_HAPPY_CODE_24H`, `AUTO_VERIFY_HAPPY_CODE_MINUTES_AFTER_CREATE_SIGNAL` |
| Handshake tries | Wrong codes TAS allows per issue; 3, code default; a resend resets it | `otpMaxAttemptsPerIssuance` |
| install badges | TAS reminders that raise Install badge to URGENT | `SLOT_PROPOSAL_URGENT`, `TECHNICIAN_ASSIGNMENT_URGENT`, `ARRIVED_AT_SITE_URGENT`, `HAPPY_CODE_SUBMIT_URGENT` |
| CSP date change limit | One CSP date change per install, to a day from tomorrow to 3 days after the current date | `cspRescheduleMax` |
| IVR slot-call tries | Calls the booking service places to confirm a proposed date; 4 in prod config | `HANDSHAKE_ATTEMPTS_MAX` |
| rating and optical-power check | TAS check at the customer rating: rating of 4 or more and optical power from −25 to −8 dBm; evaluated, read by nothing | `ES_INSTALL_INCENTIVE_EVALUATED` |
| retired refund timers | Configurable refund timers per stage, set in Wiom Hub's Booking Refund Config; their handler does nothing | `handleConfigurableRefunds` |

## 2. Business branches and actions

| Plain name | Who acts | Meaning | Identifier |
|---|---|---|---|
| booking payment | Customer | The payment at booking; what it holds depends on the group ([step 1](steps/01-booking-fee-paid.md)) | payment key `bookingPayment`, queue key `BOOKING_CAPTURE_PAYMENT` |
| deposit payment | Customer | Customer security deposit paid in the customer app | `securityDepositPayment` |
| deposit and first plan payment | Customer, group H | One payment for both | `bookingWithSDPayment` |
| installation payment | Customer | The pay-at-install groups' first plan, paid on install day; the app forces this key for those groups | `installationPayment` |
| fee-paid message | Booking service | Tells TAS the install-day payment landed | `SUCCESSFULL_PAYMENT_EVENT`, trigger `FEE_PAID` |
| connection request | Booking service | Asks Connection Lifecycle OS for a connection, with the ranked CSP list | `CONNECTION_REQUEST`, ranked list `rankOrderPartners` |
| customer cancellation | Booking service | Tells Connection Lifecycle OS the booking was cancelled; its source decides whether TAS records a customer or a system cancel | `USER_CANCELLATION`, `USER_INITIATED`, `SYSTEM_INITIATED` |
| allocation assigned, allocation accepted | Demand Allocation OS | The offer to a CSP; the CSP's first action on it | `ALLOCATION_ASSIGNED`, `ALLOCATION_ACCEPTED` |
| routing failure | Demand Allocation OS | No CSP found after the limit | `ALLOC_STATE_ROUTING_FAILURE` |
| accept, decline, slot selected, Technician assigned | TAS, from the CSP app | The install task events Demand Allocation OS reads | `ES_INSTALL_ACCEPTED`, `ES_INSTALL_DECLINED`, `ES_INSTALL_SLOT_SELECTED`, `ES_INSTALL_TECHNICIAN_ASSIGNED` |
| decline, report failed | CSP or Admin | One CSP app action; TAS treats it as a decline before acceptance and a failure after | `DECLINE`, `REPORT_INSTALLATION_FAILED` |
| cancel on site | Nobody (no app sends it) | Ends an install at the home | `CANCEL_ONSITE` |
| supersede | TAS | A new install task on a connection cancels the open one | — |
| CSP date change | CSP or Admin | Moves a confirmed date | `ES_INSTALL_SLOT_AUTO_REDATED` with `CSP_RESCHEDULE` |
| automatic re-date | TAS | Moves a stale date, at most twice | `BOOKING_SLOT_AUTO_REDATED` |
| slot proposal, slot confirmed | TAS; booking service | The CSP's date to the booking service; the agreed date back to TAS | `BOOKING_SLOT_PROPOSAL`; `BOOKING_SLOT_CONFIRMED` |
| Technician assigned, arrival, Aadhaar, wiring done messages | TAS to booking service | Install progress for the booking record | `INSTALLATION_SLOT_ASSIGN`, `BOOKING_ROHIT_ARRIVED`, `BOOKING_AADHAR_VERIFIED`, `BOOKING_WIRING_DONE` |
| create account, create plan | TAS, then booking service | At the speed-test step: the customer account, then the first plan | `BOOKING_CREATE_ACCOUNT`, `BOOKING_CREATE_PLAN`, first-plan call `ActivateInternet` |
| Wi-Fi password saved | Customer | Makes the Handshake code and arms the auto-verify | `BOOKING_CREATE_SIGNAL` |
| task-cancelled message | TAS to booking service | An install ended; a missing "further attempts" flag reads as final | `BOOKING_INSTALL_TASK_CANCELLED`, `furtherAttemptsExpected` |
| closure | Connection Lifecycle OS to booking service | Close the booking with a full refund | `BOOKING_INSTALL_CLOSURE_EXHAUSTED`, `BOOKING_CONNECTION_DEACTIVATED`; reasons `CL_CLOSURE_ATTEMPTS_EXHAUSTED`, `CL_CLOSURE_NO_CSP_FINDABLE` |
| bind | CSP or Technician (connection-info step) | Names the Netbox on the connection | `DEVICE_BOUND_TO_CONNECTION`; from a Netbox under recovery, `DEVICE_RESCUED` |
| installation confirmed, installation signal | TAS, at the Handshake | Activates the connection; deploys the Netbox | `CUSTOMER_INSTALLATION_CONFIRMED`, `CUSTOMER_INSTALLATION_SIGNAL` |
| Netbox not bound | Connection Lifecycle OS | Sends the connection back to REQUESTED | `BINDING_FAILURE` |
| install outcome | TAS to Quality OS | The install's final outcome for quality | `TAS_INSTALL_TERMINAL` |
| install verification, install seed, ISP renewal confirmed, install payout | TAS; Recharge automation; Renewal Validator; Compensation OS | The chain that pays the CSP for an install: the seed asks the Renewal Validator to open the first ISP renewal window, which it confirms; for listed CSPs it waits on a photo of the CSP's ISP renewal ([step 7](steps/07-handshake-and-completion.md)) | `ES_INSTALL_VERIFICATION_REQUESTED`; window reference `INSTALL:<task>`; `RECHARGE_CONFIRMED`; `BASE_PAYOUT_CREDIT` |
| installed stage | Booking service | Announces "installed", sent even on a wrong code | `VERIFY_HAPPY_CODE_DONE` |
| IVR answers | Customer | Press 1 to accept, 2 for another try, 9 for a callback | `CUSTOMER_HANDSHAKE_COMPLETED`; `YES`, `NO`, `RESCHEDULE` |
| request trigger for the live groups | Booking service | Sends the connection request once the status reads CUSTOMER_SLOT_CONFIRMED and an address exists, once only | `triggerJGroupAllocationIfReady`, latch `g2_triggered_time` |
| pre-paid flag | TAS | Remembers a payment that landed before the identity step | `prePaidBypass` |
| Booking Refund Config, Booking Fee Config | Wiom Ops user | Wiom Hub screens | — |

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|
| booking group | Booking service; drawn by the customer app | The variant a booking runs. What each group pays and when, and its first plan: [step 1](steps/01-booking-fee-paid.md) | `group_name`; app split key `BOOKING_FLOW_SPLIT_I3J4J5` (code default `{"I3":0,"J4":0,"J5":100}`) |
| deposit group | Booking service | Live group that pays a customer security deposit on install day | `I3`; older bookings `I`, `I1` (the app folds these into `I3` for new bookings) |
| plan-at-booking group | Booking service | Live group whose booking payment includes the first plan; no deposit | `J3`; older bookings `J2` (folded into `J3`), the date-before-payment group |
| pay-at-install groups | Booking service | Live groups: booking fee at booking, first plan as an installation payment on install day, no deposit. Two families, each split by whether the customer is new or existing; the second family also asks for the location later, before payment | `J4N`, `J4R` (family `J4`); `J5N`, `J5R` (family `J5`); app default `J5N` |
| legacy standard bookings | Booking service | Older bookings: booking fee, then the CSP proposes the date | no group, `C`, `D`, `E`, `F` |
| group G, group H | Booking service | Older bookings with no booking fee; the CSP proposes the date | `G`, `H` |
| zero-deposit groups | Booking service | Groups that never pay a customer security deposit; the booking service refuses a deposit payment from them | `J1` to `J5R` (`J1` has no live bookings) |
| slot-first groups | Booking service | Groups where the customer picks the date; some booking service rules still use this set | `I`, `I1`, `I3`, `J1` to `J5R` |
| Handshake code | Booking service | The 4-digit code the customer reads to the Technician; the apps call it the happy code | `otp`, flag `is_verify_happy_code` |
| install task | TAS | The CSP's install work for one allocation | execution candidate |
| Booking install marker | Booking service | The last install signal on the booking | `integration_point` |
| Booking refund timer | Booking service | The stage that last armed a retired refund timer | `booking_state` |
| Customer booking state | Booking service | What the customer is told | `lifecycle_state` |
| ranked CSP list | Booking service, from Genie serviceability | The CSPs the connection request offers, from the promise call | `/get-promise`, `/predict` |
| extra internet days | Booking service; customer backend | The free first plan given without a plan purchase: the deposit group's 14 days (code default) when no plan is set, and the ungrouped bookings' first activation plan for the location. Every other group's first plan is the plan it paid for | plan `15593` |
| group E first plan | Booking service | 2 days, priced at the booking fee, when no plan is set | plan `15591` |
| total paid | Booking service | Booking payment plus deposit plus first-plan amount, quoted at closure | — |
| commission display | CSP gateway | The install payout amount the CSP app shows | `commission_display`; ₹750 fallback `payout_amount_paise` |

## 4. Words that clash

| Code word | What it means here | Write |
|---|---|---|
| `ROHIT` in states and messages | The Technician | Technician |
| `PARTNER_RATED` | The customer rated the visit (a Cx rating), not a CSP rating | customer rated the visit |
| `LeadStatus`, `LeadPaymentStatus`, "lead" in Wiom Hub | The booking | booking |
| `SD`, `SECURITY_DEPOSIT`, `security_fee_status`, "security fee" in apps | The customer security deposit, not the CSP's Security Deposit | customer security deposit |
| `OTP`, "happy code" | The Handshake code | Handshake code |
| `G2`, `G2_TRIGGERED`, Wiom Hub `G1/G2 config` | The address-and-location check that sends the connection request | address saved (see owner questions) |
| `RECHARGE` in SLOT_CONFIRMED_RECHARGE_PENDING | Held until any qualifying payment, not only a first plan | date held for payment |
| `CONNECTION_ACTIVE` (install task) | The CSP rated the customer; not the same as Connection: ACTIVE | Install task: CONNECTION_ACTIVE |
| "booking confirmed" message | Sent when the CSP side gets the booking, not the canonical Confirm | booking sent to the CSP side |
| `RECHARGE_CONFIRMED` (Renewal Validator) | The CSP's ISP renewal for the connection confirmed; here the first ISP renewal window at install. Not a customer recharge | ISP renewal confirmed |
| `CUSTOMER_SLOT_CONFIRMED` (Booking status) | For the plan-at-booking and pay-at-install groups, written at payment before any date exists | CUSTOMER_SLOT_CONFIRMED, saying whether a date exists |
| `NETBOX_CONFIGURED` | The first plan is active | first plan active |
| `DEVICE_ALLOTED` | The customer account exists and the Netbox is mapped | account created |
| "lottery" in CSP and Technician app copy | The retired Technician bonus | (do not use) |
| "installer" in code comments | Technician | Technician |
| `UNSERVICEABLE_V2` | Every system cancel, whatever the cause | system cancel |
| "rating" | Two ratings: the customer rates the visit (booking service); the CSP or Technician rates the customer (TAS) | customer's rating of the visit; Technician's rating of the customer |
| `FPN` | The CSP app's full-page push | full-page push |

## 5. Proposed terms

| Term | Meaning | For which file | Status |
|---|---|---|---|
| booking group | The variant a booking runs: who picks the install date, what the customer pays when, and the first plan. Each booking carries one; it can change before install | Wiom-Operational-Terminology.md | Proposed 2026-10-08 |
| Handshake code | The 4-digit code the customer reads to the Technician to complete the install Handshake; the apps call it the happy code | Wiom-Operational-Terminology.md | Proposed 2026-10-08 (owner ruled the Handshake; the code's name is open) |
| acceptance window | The time a CSP has to act on a new allocation before it moves to another CSP | Wiom-System-Terminology.md | Proposed 2026-10-08 |
| Legacy payment service, legacy task service, user registry | The older payment service the apps pay through (code not in the snapshot); the older installation task service, still sending booking messages; the customer account registry. None has a System Terminology entry | Wiom-System-Terminology.md | Proposed 2026-10-08 (legacy task service also named in `netbox-recovery`) |
| Recharge automation | Also runs the review of the CSP's ISP-renewal photo that releases the install payout | Wiom-System-Terminology.md | Proposed 2026-10-08 |
