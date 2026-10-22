# recharge-to-isp-renewal · round 3 grade

Grader, 2026-10-08. Ground truth: code snapshots under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`
(paths below are relative to it). The answers file was complete and readable for all three problems.

Lead format: `question | file | section (or diagram) | what the folder says or lacks | what the code shows | code
location | what you searched | severity | why it does or doesn't change the design`

---

## P1 · CSP Admin: no record of the ISP renewals they finished

### Facts checked

| # | Solver's fact (folder source) | Verdict |
|---|---|---|
| 1 | Tasks one per supply obligation, batched per CSP (life §ISP renewal task) | Right (`csp-tas-service/.../recharge/application/impl/InboundEventProcessingServiceImpl.java` ~l.150–175: `batchKey = cspId + ":RECHARGE"`) |
| 2 | New-task push Owner, Manager Plus, Manager; payout push Owner and Manager Plus only (actions §CSP owner, §Admin) | Right (`csp-notification-service/src/main/resources/application.yml`: `ES_RECHARGE_CANDIDATE_CREATED: [OWNER, MANAGER_PLUS, MANAGER]`, `COMP_CONNECTION_CREDIT_ISSUED: [OWNER, MANAGER_PLUS]`) |
| 3 | No role check on the ISP renewal screens (`inferred`) | Not contradicted: no role gate found in `wiom-csp-app/feature/recharge`. But see lead P1-1: the wallet, where the paid record lives, *is* role-gated |
| 4 | Payout credited to the CSP named in the claim | Right |
| 5 | Successful claim shows nothing; list reloads after 2 s; home when none pending | Right (`wiom-csp-app/feature/recharge/.../ui/RechargeCustomerListScreen.kt` l.90–104 `delay(2000L)`, l.291–297 "No UI — the 'commission released' acknowledgement popup was removed") |
| 6 | Promise dialog before the claim, its only exit | Right (`RechargeViewModel.kt` `onClaimCommission` → `releaseCommission` → `recharge/csp-app-confirmed/batch`) |
| 7 | "Total earnings till today" is a session sum | Not re-derived |
| 8 | ₹300 shown vs Compensation OS base rate | Right as far as checked (TAS calculate route) |
| 9 | RESOLVED covers supply restored and customer expired | Right |
| 10 | ACTION_REQUIRED with DISBURSED occurs | Not re-derived |
| 11 | Automation success without collect leaves the window unrenewed | Right (collect is the only claim on that flow) |
| 12 | Tasks for ended connections stay open | Right (cancel subscriptions unregistered, earlier rounds) |
| 13 | Window row stores CSP and reference | Right |
| 14 | Claim names the CSP from the session; batch is one transaction | Right. The claim body is `RechargeWebhookRequest(connectionId, cspId, rechargeReferenceId, windowStart, windowEnd, detectionSource)` (`csp-rv-service/.../domain/model/RechargeWebhookRequest.java`): no user field. The folder's step 7 §2 action 3 lists the fields completely, so the solver's "whether the acting user is stored is UNKNOWN" was answerable from the folder (solver fault, doesn't count) |
| 15 | Older Wiom Hub ISP renewal tracking pages removed | Right (`wiom-hub/src/routes/ExternalModuleRoutes.tsx`: `ISP_RENEWAL_TRACKING` routes commented out) |
| — | "No closed-task view exists in the app" (Q2, Q10; option 3 "per-connection payout lines in the wallet" offered as a new build) | The open list is the only *task* view, but the app already has a per-connection paid record (lead P1-1) |

### Leads

**P1-1** · Q1, Q10 (also Q4) | `01-actions.md` | §CSP owner interfaces line ("… Connections view, wallet") and §Admin;
`steps/08-isp-renewal-outcome.md` §1 exit "ISP renewal succeeded" ("earnings takes over") | The wallet is named as a
CSP owner interface but no row says what it shows for this workflow's payout, and §Admin says Admins use "the CSP app
and pushes, as the CSP owner" with no difference in what they can open | The CSP app's wallet ledger has a
"Recharge" filter (`ledger.filter.payout` = "Recharge"; home "View recharge transactions") listing every ISP renewal
payout credit (BASE_PAYOUT, not INSTALL) by month, each row showing time, the connection's device ID and a masked
phone. So a per-connection, dated record of every *paid* ISP renewal already exists in the app. It is shown only to
OWNER and MANAGER_PLUS: the drawer's wallet entry is gated `rawRole in ("OWNER","MANAGER_PLUS")`; a Manager (team
permission "Installation & Service" without "Payment & Wallet") cannot open it. It shows no claimant, no refused or
uncollected claim, and nothing for a task closed as customer expired | `wiom-csp-app/feature/wallet/.../ui/WalletLedgerScreen.kt`
l.135–147 (filters); `.../ui/components/TransactionSecondaryLine.kt` (device ID + masked phone on BASE_PAYOUT rows);
`wiom-csp-app/core/common/.../composables/WiomDrawer.kt` l.92–97 (`showWallet`); `core/data/.../RealTeamRepository.kt`
l.161–169 (MANAGER_PLUS = wallet permission); `app/src/main/assets/wallet_labels_v1.2_hi_en.json`, `home_labels_hi_en.json`;
`csp-os-yaml/services/csp-payment-settlement-service/.../WalletLedgerQueryServiceImpl.java` l.203–268 (recharge vs
installation split on BASE_PAYOUT by reference) | grep of the folder (all files, not `_maintainer/`) for "wallet",
"ledger", "passbook", "history", "Manager": wallet appears only as an interface name, an earnings hand-off and the
ISP-portal wallet; nothing on the ledger or on wallet role gating | major | The reporter's question is "where can I
go back and check". The answer today is: the Owner and a Manager Plus can, for paid ISP renewals, in the wallet's
Recharge filter; a plain Manager cannot. That moves the right place to intervene (Q10) from "build a closed-work view"
to "extend the existing ledger with the claimant and the unpaid outcomes, or open it to the Manager", and it changes
who the problem actually affects. Attribution note: the wallet belongs to earnings (core §8 "Out" row), but the folder
names it as this actor's interface and the record is this workflow's own outcome, so the omission is counted.

**P1-2** · Q10 | `steps/07-csp-isp-renewal.md` | §5 Precedents | Lists the install proof and portal automation as
precedents; nothing on a history screen | The CSP app contains an "ISP Recharge" hub with a "Recharge History" screen
(per connection: customer, portal, date, Success/Failed/Pending, ₹300). It renders hard-coded mock rows, its API
(`GET /api/es-recharge/automation/history`) is marked TODO, and its only entry point (the drawer item) is commented
out, so no CSP reaches it | `wiom-csp-app/feature/recharge-automation/.../ui/manage/IspRechargeHistoryScreen.kt`
(`MOCK_HISTORY`, TODO comment); `.../navigation/IspRechargeNavGraph.kt` l.70–80; `core/common/.../WiomDrawer.kt`
l.126–129 | grep of the folder for "history", "hub", "Recharge History" | minor | Unreachable, so nothing a CSP sees
changes; it is a design precedent (and a trap: mock data must not ship) the solver could have reused.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 2 | 3 | 1 |

Q1 and Q2: step, actor, actions and the information gap at the claim are right; the existing paid record and its role
gate are missing. Q4: the systems named are right. Q10: the existing ledger is the obvious place to intervene and the
folder does not show it.

---

## P2 · Customer: extra days told as a paid recharge, no countdown, internet stopped without warning

### Facts checked

| # | Solver's fact (folder source) | Verdict |
|---|---|---|
| 1 | Technician brief "N days of net starting now", N from the install task, 2 if missing | Right (`Technician-App/feature/installation/.../ui/screens/PaygSystemInfoScreen.kt` l.65 `val days = freeInternetForDays ?: 2`, l.165–166). Note the field is named free internet days |
| 2 | First plan by booking group; length from the plan catalogue | Right as far as checked (`booking-service-java/.../service/impl/CreatePlanService.java` two-day plan for E, fourteen-day for I, `applyGroupPlanDetails`) |
| 3 | First plan created as a first recharge, nothing to pay, *recharge paid* amount 0; booking service then sends the free-days message | Partly: the activation call is `firstRecharge(true)`, `payableAmount(0)` (CreatePlanService l.192–202), but the folder leaves out what the customer is told at that moment (lead P2-1) |
| 4 | Booking offer reward makes a free plan that runs step 2 actions 4–6 | Partly wrong: action 6 (the chat message) does not run for it (lead P2-3) |
| 5 | Step 2 actions 5–6 send a payment-success text and chat message | Right for a captured payment. The text (action 5) runs for **every** plan slice, including the install's first plan, which the folder does not say (lead P2-1) |
| 6 | App shows no current plan end, days left or countdown | Right: no plan-end display found outside payment history, bill and receipt (`CustomerApp-KOTLIN/feature/renewal`, `feature/chat`) |
| 7 | Banner "Live" through the expiry day, "Net inactive" after | Right (`customer-java/.../service/impl/CustomerServiceV2.java` `GetCustomerStatus`: dates truncated to the day; `CustomerApp-KOTLIN/feature/chat/.../ui/ChatScreen.kt` l.783–785) |
| 8 | Reminder offsets 2 and 1 days before, 4 h before, at end, days 1, 2, 5, 8 after | Partly wrong for short plans (lead P2-2) |
| 9 | Executor UNKNOWN; pushes dropped while app open; texts UNKNOWN | Correctly marked UNKNOWN (not a gap) |
| 10 | Days start at activation at the speed-test step | Right (`customer-java/.../InternetActivationService.java` `setPlanStartTime(LocalDateTime.now())`) |
| 11 | No call at expiry to the session service; block signal has no subscriber | Not contradicted |
| 12 | Due chain only for plans ≥ 28 days | Right (`isMonthlyRecharge` gate in `InternetPlanProcessor.ScheduleTimeLineEvents`) |
| 13 | ISS-RECHARGE-12, -33, -34, -35 | Not re-derived |
| 14 | PayG migration free-trial carousel | Not re-derived |
| — | Solver's inference: "for a 2-day first plan the '2 days before' reminder falls at or before activation" | Wrong, and the folder could not have told it otherwise (lead P2-2) |

### Leads

**P2-1** · Q1, Q2 (also Q10) | `steps/01-first-plan-at-install.md` | §2 "The first plan" diagram and actions 3–4; §3 "First
plan by booking group" ("These are the **extra internet days** the customer is told about"); `01-actions.md` §Technician
| The first plan is drawn as plan rows, timeline events, the legacy task, *recharge paid* amount 0 and the booking
service's "free-days message"; no text from the customer backend; every first plan is framed as free extra internet
days with "nothing to pay" | (a) The install's first plan goes through the same plan processor as a paid recharge
(`ActivateInternet` → `ProcessInternetPlanOnline` → `ProcessSingleActivation` → `ExecutePostActivationSteps`), which
sends the SMS template `PAYMENT_SUCCESS` (parameters: amount paid, plan days, start date) to the customer for every
plan slice: so every new customer gets a "payment success" text for ₹0 at install. The payment-success **chat**
workflow (`renewal_payment_success`) runs only on a captured payment, not here. (b) The booking service's activation
message carries `FIRST_RECHARGE_DAYS` for every grouped booking except groups I, I1 and I3 (which get
`FREE_PLAN_DAYS`), so for most groups the activation message speaks of first-recharge days, not free days. (c) For
every group in `PLAN_ACTIVATION_GROUPS` (E through J5R) the first plan is the booking's plan, activated against the
booking's payment transaction id; on the pay-at-install arms (J4N, J4R, J5N, J5R) the customer app's install bill
shows it as a recharge line ("N days - unlimited") with "+M days of free net = T days … Already added to this
recharge". Meanwhile the Technician's brief reads the install task's `freeInternetForDays`. So the code itself tells
the customer two different stories | `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java`
l.620–633 (`ExecutePostActivationSteps` → `SendNotificationToCustomer`), l.882–899 (template `PAYMENT_SUCCESS`);
`customer-java/.../service/handler/CustomerFunctions.java` l.215–250 (chat workflow only on captured payment);
`booking-service-java/.../service/impl/CreatePlanService.java` l.192–202, `applyGroupPlanDetails`, `triggerFreePlanDays`
l.276–306; `booking-service-java/.../domain/enums/BookingGroupName.java` l.78, l.185;
`CustomerApp-KOTLIN/feature/installation/.../strings/InstallationStrings.kt` l.326–328, l.506–510;
`.../ui/SecurityDepositSummaryScreen.kt` l.201–212 | grep of the folder for "payment-success", "PAYMENT_SUCCESS",
"free-days message", "first recharge", "FIRST_RECHARGE_DAYS" (only the terminology file names both variables, with no
rule for which groups get which; step 1 and actions say nothing of the text) | major | This is the reporter's
symptom ("read like I had already paid for a recharge"). The folder sent the solver to a booking-reward branch and a
data question; the code shows the "paid" framing reaches every new customer by SMS and, for most booking groups, by the
activation message, and that for many groups the first plan *was* bought with the booking payment. That changes which
teller is wrong (perhaps the Technician's "free" brief, not the message), and the fix point (the customer backend's
template choice on the first-plan path, and the booking message variant), not only "zero-amount reward plans".

**P2-2** · Q2 | `02-lifecycles.md` | §Measures and clocks, row "Pre-expiry, expiry and post-expiry messages" (also step 5
§2 action 2) | "2 and 1 days before, 4 hours before, at the end, days 1, 2, 5 and 8 after", with no condition | The
two pre-expiry reminders are scheduled only when the plan lasts more than 2 days (`durationDays > 2`), and fire at
00:00 UTC (05:30 IST) of that day. A 2-day first plan gets no 2-day or 1-day reminder at all: the first warning is
the one 4 hours before the end | `customer-java/.../service/impl/InternetPlanProcessor.java`
`scheduleRenewalPreExpiryEvent` (`if (durationDays > 2)`), `scheduleRenewalR0BeforeExpiryEvent` (minus 4 h) | grep of
the folder for "pre-expiry", "2 and 1 days", "durationDays" | minor | Explains "no warning at all" for 2-day first
plans better than the solver's inference; the solver's remedy (guarantee a warning for short first plans) survives.

**P2-3** · Q2 | `steps/02-customer-recharge.md` | §2 Business branches, "Reward redeemed … a free plan, which runs actions 4
to 6" | Action 6 (payment-success chat message) is said to run for reward plans | The chat workflow
`renewal_payment_success` is triggered only in the payment-captured handler; reward plans (`ActivateRewardPlan`, and
booking rewards through `ActivateInternet`) go straight to the plan processor, which sends the SMS of action 5 but not
the chat message | `customer-java/.../service/handler/CustomerFunctions.java` l.244–250;
`customer-java/.../service/impl/InternetActivationService.java` `ActivateRewardPlan` (`setPayableAmount(0.0)`, l.109
`ProcessInternetPlanOnline`) | read of step 2 §2 and the Reward lifecycle rows | minor | The solver's "path (b)" still
holds through the SMS; only the chat half is wrong.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 1 | 2 | 2 |

Q1: step 1 and the records are right; the text that carries the symptom sits on the first-plan path, which the
folder does not show. Q2: the main cause of "read like I paid" is missing (P2-1); the app-side facts (no end date,
banner timing) are right. Q4: the customer backend's first-plan messaging and the booking message variant are moves
the folder does not list. Q10: the upstream framing (booking group, booking payment) is only partly visible.

---

## P3 · Wiom Ops: refund dispute, customer says paid with no internet, CSP says ISP renewal done

### Facts checked

| # | Solver's fact (folder source) | Verdict |
|---|---|---|
| 1 | Hub customer detail shows plan, bills, transactions, refund status and the connection's ISP renewal tasks from TAS (actions §Customer records user) | Partly: the panel exists, but what it shows is mislabelled in a way that answers the reporter's question wrongly (lead P3-1); and the same page has two more tabs the folder omits (leads P3-2, P3-3) |
| 2 | Older Hub ISP renewal proof and tracking pages removed | Right (`wiom-hub/src/routes/ExternalModuleRoutes.tsx` l.354–364 commented out) |
| 3 | Refund approval ends neither the plan nor the customer entitlement | Right as far as read (`customer-java/.../service/impl/PlanRefundService.java` `approveRefund`: status, approver, amount; no plan write) |
| 4 | Refund payout syncs only when the list is read | Not re-derived |
| 5 | Captured-but-lost plans; retry after "failed" makes a second plan | Not re-derived (verified in earlier rounds) |
| 6 | Recharge goes to the newest connection in any state | Right (r1 grade) |
| 7 | Recharge on PAUSED → CAEO_STATE_BLOCKED_BY_SUPPLY and a reactive obligation | Not re-derived |
| 8 | Nothing read switches internet; pause effect UNKNOWN | Correctly marked UNKNOWN for switching. But service *evidence* exists in Ops' own tool (lead P3-2) |
| 9 | Claim checks no proof, CSP or caller; claimed start as now; batch transaction | Right (`csp-rv-service/.../api/RechargeWebhookController.java`, `RechargeWebhookRequest`) |
| 10 | Claim button labelled "Recharge Now" | Right (earlier rounds) |
| 11 | Late claim writes an expired window | Right: the claim window is fixed at task creation (`csp-tas-service/.../InboundEventProcessingServiceImpl.java` l.171–172) |
| 12 | Automation success can renew nothing | Right (earlier rounds) |
| 13 | *Payment reversed* has no caller | Right: the route exists (`csp-crv-service/.../api/CustomerRechargeWebhookController.java` l.30) and only the integrated test calls it |
| 14 | Correction debt cleared in full by every credit | Not re-derived (ISS-RECHARGE-48) |
| 15 | Bridge deliveries carry new event ids | Not re-derived |
| 16 | Nothing tells the customer about the CSP's ISP renewal | Not contradicted |
| — | "The folder has no refund-to-CSP deduction path" | Fair for this workflow. Wiom Hub has a FinOps "CSP Payout Book" (ad hoc adjustment batches with a direction, maker, checker and finance queues: `wiom-hub/src/containers/finops/csp-payout-book/`); it belongs to earnings (core §8 "Out" row), so out of scope, noted only |
| — | CSP-side "Recharge Done, No Internet" | A restore issue type exists (`wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json` `issue.RECHARGE_DONE_NO_INTERNET`); service-task-to-resolution owns it (core §8 "Shared" row), so out of scope, noted only |

### Leads

**P3-1** · Q1, Q2 (also Q10) | `01-actions.md` | §Customer records user, row "Wiom Hub: view plan and billing" ("the
connection's ISP renewal tasks from TAS"; "Where that differs from the truth": only the four status computations) |
The panel is described as the connection's ISP renewal tasks, with no warning about what its columns mean | The Plan &
Billing tab's "ISP Recharge History" accordion reads TAS's internal candidates list and labels the columns:
"Customer Recharge Time" = the task's `created_at` (when TAS raised the task, not when the customer paid); "ISP
Recharge Date" / "ISP Expiry Date" = the task's `obligation_window_start` / `_end`, which TAS fixes at task creation as
the claim window (window end or now, plus 1 and plus 29 days) whether or not the CSP ever renewed or claimed; "Status"
= `commission_status` (the payout-claim field, which the manual claim never writes; it reads UNCLAIMED until a credit
lands, and SUCCESS can be the automation bypass that renewed nothing); "Visible From" = window start minus 3 days,
computed in the page. The task's own state (ACTION_REQUIRED, RESOLVED and its reason) is not shown. So every task row
displays an "ISP Recharge Date" and "ISP Expiry Date" as if an ISP renewal had happened | `wiom-hub/src/containers/user-search/customer/customer-detail/PlanAndBilling.tsx`
l.277–316 (mapping), l.1096–1200 (column headers); `wiom-hub/src/api/csp-tas-service.ts` l.7–57;
`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/recharge/application/impl/InboundEventProcessingServiceImpl.java`
l.159–172; `csp-tas-service/src/main/resources/application.yml` l.705–706 | grep of the folder for "ISP Recharge
History", "Plan & Billing", "plan and billing", "obligation window", "Visible" (only the one actions row, which
says nothing about the columns) | critical | This is the one place Ops would look to settle "did the CSP renew, and
when" before deciding a refund and a CSP deduction. The folder presents it as a faithful list of tasks; the code shows
it presents a planned claim window as an ISP renewal date and a payout-claim field as the status. A design that leans
on it (the solver counted it as partial "one place") lets Ops deny a refund or deduct a CSP on a record that proves
nothing: money decided wrongly on a misleading record. Any timeline design must replace or relabel this panel, not sit
beside it.

**P3-2** · Q1, Q2, Q10 | `01-actions.md` | §Customer records user (interfaces line: "customer detail (plan and billing),
Refund Requests and CSP Customer Migration"); core §9 "What stops or restores a customer's internet" | The folder
lists only the plan-and-billing part of the customer detail and treats whether the customer had service as unknowable
from records | The same Wiom Hub customer detail has a "Network Diagnostics" tab (hidden for archived customers): a
daily data-usage chart (MB per day) for the customer's NAS over a chosen date range, from the data-usage aggregator,
plus the device's latest status (ping delay), connected devices per band and a router speed test. That is
per-connection evidence of whether internet was used after a recharge, already in Ops' hands | `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerDetails.tsx`
l.16–23, l.80–98; `.../NetworkDiagnostics.tsx` l.41–60, l.316–355, l.452–500; `wiom-hub/src/api/customer.ts` l.516–524
(`router-outage-detection` device status), l.596–616 (`fetchNasUsageFromAggregator`) | grep of the folder for
"diagnostic", "usage", "data usage", "session", "Network" (only "the Netbox's session service" in step 5 §3) | major |
The solver's assumption that "could overturn it" (whether a per-connection service signal exists) is answered by code
in this actor's own interface. It changes the design: the customer's remedy can be decided from usage evidence that
exists today, and the timeline need not wait on network owners. Switching itself stays correctly UNKNOWN.

**P3-3** · Q4 | `01-actions.md` | §Customer records user (interfaces and table) | No remedy action other than a refund | The
customer detail's "Coupons & Extensions" tab lets a Hub user with the permission give the customer a coupon
(`assignCoupon` behind a `PermissionButton`) from the available coupon list | `wiom-hub/src/containers/user-search/customer/customer-detail/CouponsAndExtensions.tsx`
l.16–17, l.49–90, l.237–258 | grep of the folder for "coupon" under §Customer records user (coupons appear only on the
customer's side) | minor | An existing restorative lever for Ops; the solver's "restorative (days back)" option would
reuse it, but the design survives without knowing it.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 1 | 1 | 2 | 1 |

Q1: the records and owners are right, but the actor's interface is described incompletely and its one ISP renewal
view wrongly. Q2: the claim-is-not-proof facts are right; the misleading Hub panel, itself a cause of the dispute, is
missing. Q4: owners and money are right; the Hub panel and coupon lever are not listed. Q10: the existing panel (to be
fixed) and the usage evidence change where to intervene.

---

## Summary

| Problem | Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|---|
| P1 | 2 | 2 | 3 | 1 |
| P2 | 2 | 1 | 2 | 2 |
| P3 | 1 | 1 | 2 | 1 |

Leads by severity: critical 1 (P3-1), major 3 (P1-1, P2-1, P3-2), minor 4 (P1-2, P2-2, P2-3, P3-3).

Critical and major leads:
- **P3-1 (critical):** Wiom Hub's "ISP Recharge History" panel shows each TAS task's claim window as "ISP Recharge
  Date / ISP Expiry Date" and the payout-claim field as "Status", so it looks like proof of an ISP renewal; the folder
  describes it as plain TAS tasks.
- **P1-1 (major):** the CSP app's wallet ledger already lists every paid ISP renewal per connection ("Recharge"
  filter, device ID), visible to the Owner and Manager Plus only; the folder never says what the wallet shows or that a
  Manager cannot open it.
- **P2-1 (major):** every first plan sends the customer a `PAYMENT_SUCCESS` SMS (₹0) and most booking groups get a
  "first recharge days" activation message for a plan bought with the booking payment; the folder frames all first
  plans as free extra internet days told by a free-days message.
- **P3-2 (major):** Wiom Hub's customer detail has a Network Diagnostics tab with daily per-NAS data usage, i.e.
  service evidence; the folder omits it and treats service as unknowable from records.

**Pass rule:** fails (one critical lead and three major leads; the rule allows no critical and at most one major).
The lint condition is the orchestrator's to check.

Search note: every "missing" call above names the folder grep behind it; `_maintainer/` was not read.
