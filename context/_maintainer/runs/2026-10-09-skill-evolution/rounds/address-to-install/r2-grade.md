# Round 2 grade: address-to-install (grader, 2026-10-10)

Rubric: `skills/product/workflow-context/RUBRIC.md` (current). Folder read: `00-core.md`, `01-actions.md`,
`02-lifecycles.md`, the terminology file, `steps/04`, `steps/06` (and the rows of `steps/05`, `steps/07` the solver
cited). `_maintainer/` was not needed for the extra duties: there are no critical or major leads to tag. Code: the run
snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`. Path abbreviations as in round 1: `TAS/` =
`csp-os-yaml/services/csp-tas-service/src/main/`; `TASJ/` = `TAS/java/io/wiom/csp/tas/install/`; `CL/` =
`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/`; `GW/` =
`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/`; `NS/` =
`csp-os-yaml/services/csp-notification-service/src/main/`; `BS/` = `booking-service-java/src/main/java/com/wiom/`;
`CSPAPP/` = `wiom-csp-app/`; `TAPP/` = `Technician-App/`; `CAPP/` = `CustomerApp-KOTLIN/`; `HUB/` = `wiom-hub/src/`.

"Right" means the code says what the folder says and the solver used it as the folder meant. "Not re-opened" means the
fact did not bear on the recommendation enough to re-read, and is not graded. Facts the solver took from sibling
folders (`booking-fee-to-address`, `netbox-recovery`) are marked "sibling" and not graded against this folder.

---

## P1. (regression of r1 P2) Technician: red "time has run out" at the gate, no arrival button

**Premise:** true. As in round 1, the only red "समय निकल गया" an install can show in the Technician's app is the
INSTALLATION_REPORTED_FAILED banner, which has no button.

### Regression verdict: the round 1 major fix (lead P2-1) HELD

Round 1's P2-1 said the folder did not state that the red "time has run out" banner is INSTALLATION_REPORTED_FAILED,
that it has no button, and that the gateway's computed red never reaches the Technician's app; the solver then assumed a
live, late task. The folder now states all three in `01-actions.md` (Technician, "open a named install"; CSP owner,
"read the home-feed card", which now says the Technician's app does not show these colours) and in `02-lifecycles.md`
(Install badge preamble). Re-checked against code below (not carried over from round 1). The solver this round read the
screen correctly as a closed task the CSP reported failed, and its recommendation (Option B: tell the named Technician
and the customer at the moment of the report, with A's corrected screen as the landing page, plus consequences on the
CSP's report sheet) is exactly the counterfactual round 1 named. No new lead on this problem.

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Red "समय निकल गया" with no button only for INSTALLATION_REPORTED_FAILED | Right. `bannerFor` gives the red "overdue" banner to INSTALLATION_REPORTED_FAILED and to DELEGATED_OVERDUE; no install state reaches DELEGATED_OVERDUE (the string exists only in the gateway's Netbox-pickup synthesiser and the pickup feed lines); `ctaFor` returns null for both | `TAPP/feature/home/.../install/InstallState.kt:3-27`; `InstallDrilldownScreen.kt:178, 348-361, 372-387`; `TAPP/app/src/main/assets/technician_labels_hi_en.json:36-38`; `GW/home/service/NbrecStateSynthesizer.java`, `GW/feed/service/HomeFeedService.java:564, 658-666` (pickup only) | actions, Technician "open a named install" |
| 2 | A late live task never turns red in the Technician's app (lowercase timer state) | Right (same snapshot as round 1's check: `GW/feed/service/HomeFeedService.java:487, 680-686` vs `TAPP/feature/home/.../TaskFeedRepository.kt:57, 77-81`) | as cited | actions, Technician row; lifecycles, Install badge |
| 3 | Install deadline cancels to CANCELLED_BY_UPSTREAM, which the app shows as "New task" with start | Right: deadline (Clock A) → `failBySystemTimeout` → CANCELLED_BY_UPSTREAM; that string is not in `InstallState`, so `fromString` falls to DELEGATED_NOT_STARTED, banner "New task", start button | `TASJ/application/impl/CandidateWorkflowServiceImpl.java:2907-2955, 2351-2420`; `InstallState.kt:23-26`; `InstallDrilldownScreen.kt:350, 374-385` | lifecycles, Install task CANCELLED_BY_UPSTREAM row; actions, Technician row |
| 4 | Failure report from TECHNICIAN_ASSIGNED: → INSTALLATION_REPORTED_FAILED (final), status CANCELLED; Connection → REQUESTED or → PENDING_DEACTIVATION at the fourth | Right. TAS: TECHNICIAN_ASSIGNED accepts REPORT_INSTALLATION_FAILED; INSTALLATION_REPORTED_FAILED has no exits. CL: retry max 3 | `TASJ/domain/service/InstallationStateMachine.java` (TECHNICIAN_ASSIGNED trigger set; terminal block "no transitions out"); `CL/java/.../infrastructure/config/ConnectionLifecycleParameters.java:27`; `CL/java/.../application/impl/InboundEventProcessingServiceImpl.java:456` | lifecycles, Install task row; Connection |
| 5 | The CSP app offers the report while the Technician is named | Right: the exit CTA allow-list includes TECHNICIAN_ASSIGNED and ARRIVED_AT_SITE; PRE_FEE and FEE_COLLECTION_PENDING only while the fee is unpaid | `CSPAPP/feature/home/.../ui/TaskDrilldownScreen.kt:422-448`; `HomeViewModel.kt:2238-2270` | actions, CSP owner "decline or report" |
| 6 | Reporting CSP gets a permanent refusal for the connection | Right (round 1 check of DA's retry intake, CSP-reported condition) | round 1 P1 row "after acceptance" | lifecycles, Allocation ACCEPTED → UNASSIGNED |
| 7 | No event tells the Technician of a failure report or cancel; the report sends no event to the notification service | Right, both sides: NS subscribes to no reported-failed event; its customer and upstream cancels map to OWNER, MANAGER_PLUS, MANAGER only | `NS/resources/application.yml:49-131, 203-216` | actions, Technician row; CSP owner "read a notification"; step 7 §3 |
| 8 | With further attempts the booking service only logs the task-cancelled message; the customer is not told | Right, both sides: TAS reads CL's flag and sends it; BS dispatches `true` to `onSilentDecline` | sender `TASJ/infrastructure/messaging/BookingInstallationEventBridge.java:328-366`; receiver `BS/service/impl/QueueConsumerService.java:1324-1352` | step 7 §3 |
| 9 | A missing further-attempts value reads as further attempts | Right, on the TAS side (fail-open to true when CL omits it); a missing field at the booking service would read false, but TAS always sends a boolean | `BookingInstallationEventBridge.java:348-356`; `QueueConsumerService.java:1340` | step 7 §3 |
| 10 | The booking service refuses a second naming, so the customer keeps the first name | Right, under the condition the folder gives (no breach first; round 1 check) | `BS/domain/entity/dynamodb/MBooking.java:750-754` | step 4 §2; lifecycles, Booking status |
| 11 | Arrival only from TECHNICIAN_ASSIGNED; steps in strict order | Right | `InstallationStateMachine.java` (MARK_ARRIVED only in TECHNICIAN_ASSIGNED) | lifecycles, Install task |
| 12 | Technician's app offers no decline, report, cancel, date change, reassignment; Help dials the Trustline | Right (round 1) | `InstallDrilldownScreen.kt:372-387` | actions, Technician preamble |
| 13 | A deposit already paid carries over to the rerouted task | Right (TAS comment and pre-paid bypass on the new task) | `CandidateWorkflowServiceImpl.java:2392-2398` | lifecycles, Install task preamble |
| 14 | Failure reports refused from POST_FEE on | Right | `InstallationStateMachine.java` (POST_FEE, OTP, RATING trigger sets lack REPORT_INSTALLATION_FAILED) | step 5 §3; lifecycles |
| 15 | No Wiom Hub screen reassigns a CSP or re-dates; nothing lets the Trustline release a task | Not re-opened (inventory-based, round 1) | — | actions, Wiom CX team |
| 16 | Legacy report shows "Exit confirmed"; the CSP is not told the last failure ends the booking | Not re-opened | — | actions, CSP owner "decline or report" |
| 17 | TAS already sends several install events through NS; push sending is campaign config | Right; NS also has an assignee-targeted path (the Technician-assigned event, the executor install-day summary), which is the plumbing Option B needs | `NS/resources/application.yml:59-66, 117-119` | core §7.10, §9; actions, Technician row |

### Leads

None. (Searched the folder for "Overdue", "समय निकल", "no button", "lowercase", "named Technician gets", "furtherAttempts".)
Note, not a lead: NS already fans a restore completion out to the assigned TECHNICIAN to stop wasted trips
(`NS/resources/application.yml`, ES_RESTORE_CANDIDATE_COMPLETED mapping). That precedent belongs to the restore task,
not this workflow, and does not change Option B.

---

## P2. Ops: install tasks "under way" for days; CSPs say "happening now"; same names each week

**Premise:** partly checkable. No Wiom Hub screen lists open install tasks across CSPs (the Hub's TAS client reads
recharge candidates only: `HUB/api/csp-tas-service.ts`), so the reporter's list is an export outside the code read; what
it calls "under way" is unknown. The solver said so. The rest of the premise (tasks staying open for days after their
date) is consistent with code.

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Install deadline: 72 h after the end of the date (or creation before a date); cancels unless the connection-info step is done; second clock off | Right. Clock A on by default, skips when `completedStep >= CONNECTION_INFO`; CL's own install timeout is de-wired; provisional arming at creation; Clock B off by default | `TASJ/application/impl/CandidateWorkflowServiceImpl.java:2883-2885, 2907-2955, 2805-2839`; `TAS/resources/application.yml:419-441`; `TASJ/infrastructure/config/InstallationParameters.java:212-239` | lifecycles, Measures and clocks; Install task CANCELLED_BY_UPSTREAM row; terminology "install deadline" |
| 2 | Failure reports refused from POST_FEE on | Right | `TASJ/domain/service/InstallationStateMachine.java` (POST_FEE trigger set) | step 5 §3; lifecycles |
| 3 | RATING_PENDING has no timer; the CSP app shows it complete | Right: no reminder type targets it; TAS reports it terminal on the feed surface though the machine keeps it open | `TASJ/domain/model/ReminderType.java`; `TASJ/application/impl/TasCandidateQueryServiceImpl.java:200-216` | step 6 §1, §2; actions, CSP owner "do the install itself" |
| 4 | At the Handshake: Connection ACTIVE, Netbox DEPLOYED, Quality outcome, payout chain; task closes only at the rating | Right (TAS side read: `OtpServiceImpl` success branch emits the terminal-outcome and verification events; the CL and custody receivers were round 1/folder facts, not re-opened) | `TASJ/application/impl/OtpServiceImpl.java:105-262` | step 6 §2; lifecycles |
| 5 | Three wrong codes lock the task; no app sends the resend; the deadline no longer applies | Right as stated. TAS's verify guard refuses at the limit; the resend resets the count. The resend route exists in TAS **and the gateway** and is declared in both apps' clients, with no caller | `OtpServiceImpl.java:95-100, 268-292, 296-315`; `GW/install/controller/InstallController.java:326-330`; `CSPAPP/core/network/.../InstallationApiService.kt:333`; `TAPP/core/network/.../InstallationApiService.kt:176` (grep: no callers) | step 6 §2; actions "enter the Handshake code" → lead P2-1 |
| 6 | Booking-side auto-verify after 24 h; TAS never hears; any code then passes | Not re-opened (round 1 folder fact; not the hinge of the recommendation) | — | step 6 §2; ISS-INSTALL-10 |
| 7 | The rating check's result is read by nothing | Not re-opened | — | step 6 §3-4 |
| 8 | Arrival is the Technician's word; nothing checks location | Right: `markArrived` checks executor, not-terminal and a named member only | `CandidateWorkflowServiceImpl.java:1648-1662` | step 4 §3 |
| 9 | Date and deadline move with CSP date changes and re-dates | Right (P74 re-anchors on a slot change) | `CandidateWorkflowServiceImpl.java:2798-2820` | step 3; lifecycles |
| 10 | 14-day cap cancels mid-install while Booking status is below NETBOX_CONFIGURED | Right: the cap skips `isStatusInstallationCompletedOrCrossed`; its "install under way" deferral never applies (the folder says nothing writes that state) | `BS/service/impl/BookingLifecycleService.java:691-740` | lifecycles, Customer booking state → CANCELLED_REFUND_INITIATED |
| 11 | NETBOX_CONFIGURED at the speed test | Not re-opened | — | lifecycles, Booking status |
| 12 | No Hub screen lists open installs | Right | `HUB/api/csp-tas-service.ts` (recharge routes only) | actions, Wiom CX team / staff |
| 13 | Red card from the date only; Handshake badge at 4 h | Right | `TAS/resources/application.yml:395`; `InstallationParameters.java:125` | lifecycles, Install badge; clocks |
| 14 | Upstream cancel can close RATING_PENDING | Right (structural loop adds CANCELLED_BY_UPSTREAM to every non-terminal state) | `InstallationStateMachine.java` (loop after the terminal block) | step 6 §2; ISS-INSTALL-11 |
| 15 | An on-site cancel exists in TAS but no app sends it; it moves neither connection nor allocation | Right: TAS and gateway routes exist; the CSP app declares the call and never makes it | `TASJ/api/CandidateCommandController.java:214-225`; `GW/install/controller/InstallController.java:233-238`; `CSPAPP/core/network/.../HomeApiService.kt:265` (no callers); `CandidateWorkflowServiceImpl.java:2052-2100` | lifecycles, Install task INSTALLATION_CANCELLED_ONSITE row; terminology |
| 16 | Task expiry is never scheduled and does nothing | Right | `CandidateWorkflowServiceImpl.java:2662-2678` | lifecycles, INSTALLATION_EXPIRED row |
| 17 | A connection ended before install looks like nothing to recover in `netbox-recovery` | sibling | — | netbox-recovery core §8 |

### Leads

**P2-1** · Q4/Q10 | `steps/06-handshake-and-completion.md` §2 "Wrong code"; `01-actions.md` Technician "enter the
Handshake code"; `02-lifecycles.md` AWAITING_CUSTOMER_OTP → RATING_PENDING | "TAS refuses every code until a resend, and
neither app sends one"; "there is no resend" | The resend is built end to end except the button: TAS's resend route resets
the try count (the code itself does not change; the TAS-side issue is a no-op because the booking service owns the
code), the gateway exposes it, and both apps already declare the client call with no caller | TAS
`TASJ/application/impl/OtpServiceImpl.java:296-315`, `TASJ/infrastructure/adapter/I2e1BookingHappyCodeOtpAdapter.java:27, 50-51`;
gateway `GW/install/controller/InstallController.java:326-330`, `GW/install/client/TasInstallClient.java:239-240`; apps
`CSPAPP/core/network/.../InstallationApiService.kt:333`, `TAPP/core/network/.../InstallationApiService.kt:176` (grep
`resendOtp`: declarations only) | grep "resend", "unlock", "gateway" in the folder | minor, precedent missed | Same Option 3, cheaper: the unlock is an app button on an existing route; only "a new code" needs new booking-service work, and the solver's guard (each reissue invalidates the old code) still holds because today's resend does not change the code.

**P2-2** · Q4 | `02-lifecycles.md` Measures and clocks, Install deadline ("a second Handshake clock is off"); terminology
"install deadline" | Names the second clock as off, nothing more | Clock B fires at date + 72 h + 24 h when no Handshake
has passed (any open state, pausing at an unpaid FEE_COLLECTION_PENDING), bumps the CSP's card to URGENT and emits an
internal "CS follow-up required" issue event that no service subscribes to; it is off because that escalation has no
consumer | `TASJ/application/impl/CandidateWorkflowServiceImpl.java:2963-3030`; `TAS/resources/application.yml:429-441`;
`TASJ/infrastructure/config/InstallationParameters.java:230-239` | grep "Clock B", "second Handshake clock", "escalat" in
the folder | minor, precedent missed | Same recommendation (2 + 3 + 1); Option 3's "Handshake clock alerts the CSP" and Option 1's Ops reading of classes B-D can reuse this clock and its event by adding a subscriber.

---

## P3. Customer: asked for ₹300 "customer security deposit" on install day after a booking fee

**Premise:** true for the deposit group and legacy groups; the Technician's app quotes ₹300 whatever the group.

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Groups and what each pays on install day | sibling for the group definitions; this folder's mapping (deposit group I3 collects on site; J2 and J3 stamped with nothing to collect; J1 and others collect on site) is Right | `TASJ/domain/model/CustomerScheduledGroups.java` (J2, J3); `CandidateWorkflowServiceImpl.java:244-256` | step 5 §2; terminology rows 98-104, 113 |
| 2 | Checkout copy per group | sibling | — | booking-fee-to-address actions |
| 3 | Deposit amount in the chat card and booking details | sibling | — | booking-fee-to-address actions |
| 4 | Technician's app: fixed "₹300 security fee; no other payment" whatever the group; after the identity step the task's amount, ₹300 when none | Right. Fixed copy on the PAYG and payment-checklist pages; the info page shows `sdAmount ?: 300`, and TAS stores the booking's amount, 0 for J2/J3, 300 when the booking omits it | `TAPP/feature/installation/.../ui/screens/PaygAcceptanceScreen.kt:139-175`; `PaymentChecklistScreen.kt:300-301`; `PaygSystemInfoScreen.kt:58-66`; `navigation/InstallationNavGraph.kt:203-210`; `TASJ/application/impl/CandidateWorkflowServiceImpl.java:125, 244-256` | actions, Technician "confirm arrival", "capture Aadhaar", "wait for the customer's payment"; step 5 §3 |
| 5 | CSP sees no amount; nobody sees the booking's recorded amount | Not re-opened | — | step 5 §3 |
| 6 | Technician collects no cash; the customer pays in the customer app | Right (the Technician's app only polls TAS for `security_fee_status`) | `TAPP/feature/installation/.../viewmodel/InstallationViewModelNew.kt:757-770` | step 5 §2; core §7.5 |
| 7 | No ISP account step until the deposit is PAID | Right: FEE_COLLECTION_PENDING exits forward only on FEE_PAID | `InstallationStateMachine.java` (FEE_COLLECTION_PENDING set) | step 5 §3 |
| 8 | Plan-at-booking group stamped PAID at creation, payment pages skipped | Right | `CustomerScheduledGroups.java`; `CandidateWorkflowServiceImpl.java:244-256, 371` | step 5 §2; lifecycles, Install deposit |
| 9 | Pending turns to failed with a retry (ISS-INSTALL-16) | Right on the app side (pending timer expiry routes to the failed screen, whose button re-opens checkout); "no Wiom code refunds the first payment" one side read | `CAPP/feature/installation/.../navigation/InstallationNavGraph.kt:1241-1290, 1296-1342` | actions, Customer "pay the deposit or installation payment" |
| 10 | Payment before the CSP's first act is dropped | Not re-opened | — | step 5 §2; lifecycles, Install deposit |
| 11 | Deposit refund rule at exit | sibling | — | netbox-recovery core §1-2 |
| 12 | Deposit amount copied to the customer record and read by `netbox-recovery` | Not re-opened | — | step 5 §3; core §8 |
| 13 | Deposit amount per location from polygon config | Not re-opened | — | step 5 §4 |
| 14 | Wiom Hub Booking Detail shows the deposit amount (used in "What to tell this customer now" to find what is owed) | Partly: it shows an amount only once a deposit payment transaction exists ("N/A" before), and it shows no booking group | `HUB/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:243-250` (grep "group": none) | actions, Wiom CX team "view the booking detail" → lead P3-1 |
| 15 | Group weights are customer-app remote config | sibling | — | booking-fee-to-address step 1 §3-4 |
| 16 | Customer cancel refunds the deposit; partial refunds record but do not send it | Not re-opened | — | step 7 §3 |

### Leads

**P3-1** · Q4 | `01-actions.md` | Wiom CX team, "view the booking detail" | "the deposit amount and time", read as the amount
owed | The amount appears only when a deposit payment transaction exists; before payment the field reads "N/A"; the screen
shows no booking group, so a CX agent cannot tell from it what a customer owes on install day | `HUB/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:243-250` | grep "Booking Detail", "group", "deposit amount" in the folder | minor | Same A + B; only the interim CX script changes (the agent cannot look up the group in Hub, which strengthens A's point that one server-owned amount must be shown).

---

## Totals (current rubric)

| Severity | Count | Leads |
|---|---|---|
| critical | 0 | — |
| major | 0 | — |
| minor | 3 | P2-1, P2-2, P3-1 (all "precedent missed" or a slip the design survives) |

**Regression (P1 = r1 P2):** the round 1 major fix held; re-checked in code this round; no lead.

**Extra duties:** inventory-status and root-cause tags apply to critical and major leads only; there are none.

**Pass rule (lint ignored):** no critical and at most one major → **the round passes.** With round 1 also passing,
this is the second passing round in a row, provided the orchestrator's lint check on the tested folder reported 0 errors.
