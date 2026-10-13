# recharge-to-isp-renewal · round 2 grade

Grader, 2026-10-08. Ground truth: code snapshots under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`
(paths below are relative to it). The answers file was complete and readable for all three problems.

Lead format: `question | file | section (or diagram) | what the folder says or lacks | what the code shows | code
location | what you searched | severity | why it does or doesn't change the design`

---

## P1 · CSP: three automation runs failed with an unclear error card

### Facts checked

| # | Solver's fact (folder source) | Verdict |
|---|---|---|
| 1 | One connection per run; app polls 2 min (step 7 §3) | Right: 24 polls × 5 s (`wiom-csp-app/feature/recharge-automation/.../ui/agentic/AgenticViewModel.kt` `startPollingInternal`) |
| 2 | Five failure screens incl. low balance "with how many customer recharges are stuck" (actions "run automation") | Five screens right; the stuck count is wrong (lead P1-3) |
| 3 | Technical-issue screen promises earnings later; nothing retries (actions) | Right: label `recharge.agentic.progress.error.system.body`; no scheduler or retry in recharge automation |
| 4 | No-plan tick "Yes, I have selected a plan and recharged" only starts another run (actions) | Right (`recharge_labels_v1.0_hi_en.json`; `RechargeAutomationInProgressScreen.kt` `onPlanSelected` → `triggerRenewalAndPoll`) |
| 5 | Portal run states; ~30 sub-statuses are reasons (life §Portal run) | Right (`csp-recharge-automation-service/.../model/enums/ExecutionStatus.java`, `ExecutionSubStatus.java`) |
| 6 | Every non-success run → claim FAILED; FAILED can run again (life §ISP renewal payout claim) | Backend right (`csp-tas-service/.../RenewalCallbackServiceImpl.java`, `RenewalTriggerServiceImpl.java`); what the app lets the CSP re-run is not (lead P1-2) |
| 7 | Login found by portal id alone; ISS-RECHARGE-06 | Right (`IspRenewalService.processRenewalRequest` → `resolveCredentialByPortalId`) |
| 8 | Portal success confirms nothing until collect | Right |
| 9 | "ISP plan did not need renewing → success" | Right, and it is a pre-pay check: the engine reads the portal's current and future expiry and returns RENEWAL_NOT_REQUIRED before renewing when it already reaches the requested expiry, which TAS sets to the customer entitlement end (`RenewalExecutionEngine.java` ~l.193–245; `RenewalTriggerServiceImpl` `getEntitlementEnd`). The folder does not name the comparison target; minor, not a lead |
| 10 | Automation reads the subscriber's plan expiry (step 7 §5) | Right |
| 11 | CSP pays the ISP from its own portal wallet | Right |
| 12 | "Wallet" means the Wiom wallet (OPTERM) | Global file, not graded. Note: the screen's own copy says "Insufficient ISP wallet balance" / "Please recharge your ISP wallet", so the word is qualified on screen |
| 13–17 | Customer not told; pause effects UNKNOWN; missed window → PAUSED; run on a closed task; open task list | Right as far as checked (TAS trigger checks only `commissionStatus`) |
| — | "Login failure is PARTNER_ACTION_REQUIRED with no screen of its own … most likely technical issue (`inferred`)" | The solver's inference is right; the folder states the opposite (lead P1-1) |

### Leads

**P1-1** · Q2 | `steps/07-csp-isp-renewal.md` and `01-actions.md` | step 7 §2 "Business branches" (first bullet); actions §CSP
owner rows "run automation on a connection" and "fix it and run again" | Step 7 says "Low ISP wallet balance, customer
not found, plan choice needed, login failed → PARTNER_ACTION_REQUIRED … The CSP fixes it and runs again." Actions lists
five failure screens but not which reasons reach which screen, so a reader takes login failure as a CSP-fixable case |
The app maps only USER_NOT_FOUND, SUBSCRIBER_INACTIVE/USER_NOT_ACTIVE, INSUFFICIENT_WALLET_BALANCE and
PLAN_SELECTION_REQUIRED/PLAN_NOT_AVAILABLE to their screens; every other reason, including the CSP-side
INVALID_CREDENTIALS, ACCOUNT_LOCKED, ACCOUNT_DISABLED, PORTAL_NOT_REGISTERED, INVALID_PORTAL_URL, MULTIPLE_RECORDS and
EXPIRY_NOT_FOUND (thrown as PARTNER_ACTION_REQUIRED), lands on the technical-issue screen, which says "Please wait, once
the issue is resolved, the recharge will be done and your earnings will be credited" and offers only "OK". There is
no re-enter-login path from any failure screen | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationInProgressScreen.kt`
l.186–195 (`when (detail?.errorSubStatus)`), `domain/model/RechargeAutomationModels.kt` `enum class ErrorSubStatus`
(no credential values); `csp-os-yaml/services/csp-recharge-automation-service/.../model/enums/ExecutionSubStatus.java`;
`.../service/execution/RenewalExecutionEngine.java` ~l.213–220 | grep of the folder for "login", "credential",
"technical issue", "INVALID_CREDENTIALS" (found only in the terminology list and the step-7 branch) | major | This is
the reporter's exact case ("not telling me whether I need to log in again"). The folder's branch says the CSP can fix
a login failure; in fact the app tells the CSP to wait for Wiom. The solver reached the right reading only by
inferring against the folder.

**P1-2** · Q2 | `01-actions.md` | §CSP owner rows "run automation on a connection" (Offered when) and "fix it and run
again" (Change portal) | "Offered when: ISP renewal payout claim: UNCLAIMED or FAILED"; "Change portal: back to the
list to pick another portal" | Tapping a FAILED row opens the progress screen, which for status FAILED only fetches the
error detail and shows the same failure card; it never starts a run. A new run from a failed connection starts only
from the low-balance tick, the no-plan tick or "Recharge on this portal" (suspended). The technical-issue card has
only "OK". "Change portal" / "Recharge on other portal" returns to the list, the CSP picks a portal, and the progress
screen opens again on the still-FAILED row, so it shows the error again instead of running. So a failure on the
technical-issue screen (which includes the login reasons, P1-1) can never be retried by the CSP from the app | `RechargeAutomationInProgressScreen.kt`
l.146–170 (`LaunchedEffect(connectionId)`: FAILED → `fetchErrorDetail`); `RechargeAutomationConnectionListScreen.kt`
l.315–318 (FAILED → progress) and l.135–200, 375–390 (portal change → `onProceedToRecharge`);
`navigation/RechargeAutomationNavGraph.kt` l.104–112 | searched actions, step 7 and life §ISP renewal payout claim
for "retry", "run again", "FAILED" | major | P1's question is "will trying again fix it". The folder presents
retry from FAILED as open to the CSP; in the app most failed runs are a dead end with a promise that nothing keeps. It
changes Q2 (why the CSP is stuck) and makes the solver's Wiom-side retry the only path, not an addition.

**P1-3** · Q1 | `01-actions.md` | §CSP owner "run automation on a connection" (What the actor sees next) | The
low-balance screen shows "how many customer recharges are stuck on that ISP" | The live low-balance card shows "Insufficient
ISP wallet balance", the portal URL and login username, the customer's name, "Please recharge your ISP wallet and try
again" and the tick. The "{count} customer recharges are stuck on this ISP" sheet, with current and minimum balance,
and the list's "ISP: {name} low balance" pill read `RechargeAgenticSessionState.portalBalances`, which only the
unused `applyScenario` fills ("Mock-only"), so they never show | `RechargeAutomationInProgressScreen.kt`
`WalletBalanceErrorCard` (~l.715–805); `core/data/src/main/java/com/wiom/csp/core/data/repository/RechargeAgenticSessionState.kt`
l.46–52, 81, 177–191 (no caller of `applyScenario`); labels `recharge.agentic.lowBalance.*` | searched actions for
"stuck" | minor | The solver's Option A builds on the count as "already counted"; the design survives (the count must
be built, and the screen already names the portal).

**Cross-reference:** a portal run can report SUCCESS without renewing (lead P2-1). It bears on P1's Q4 (a Wiom-side
retry of system failures can turn into an unearned success) but is counted once, under P2.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 2 | 1 | 2 | 2 |

Q1: step, actor, records right; the screen content slightly wrong (P1-3). Q2: the reasons-to-screens mapping and the
retry paths, the heart of this problem, are stated wrongly or left out (P1-1, P1-2). Q4: states and hand-offs right;
missing the bypass success (P2-1). Q10: journey and upstream right.

---

## P2 · Finance: recharge revenue does not reconcile with ISP renewal payouts

### Facts checked

| # | Solver's fact (folder source) | Verdict |
|---|---|---|
| 1–4 | Recharge and ISP renewal are separate events; no CSP money on a recharge except the legacy release; nothing reconciles the two sides | Folder framing consistent with code read; global-file facts not graded |
| 5 | Claim window fixed at task creation (old window end +1/+29 days, or creation time for reactive); late claim writes a window already over | Right: `csp-tas-service/.../InboundEventProcessingServiceImpl.java` l.169–172 and `application.yml` l.705–706; the automation collect sends the same fields (`AgenticViewModel.releaseCommission` → `TasCandidateQueryV2ServiceImpl` l.135–136). The re-pause is correctly marked `inferred` |
| 6 | Renewal Validator checks: fields, reference unused, connection ACTIVE/PAUSED, no window after the claimed start; no CSP, task or proof check; batch is one transaction | Right (`csp-rv-service/.../RechargeValidationServiceImpl.java` `processRechargeConfirmation`, "Gate 3 … No additional check"; batch `@Transactional`) |
| 7 | Compensation OS pays per *ISP renewal confirmed*, dedupes only by event id, pays in full and clears correction debt | Right (`csp-compensation-service/.../CompensationEventProcessingServiceImpl.java` `handleRechargeConfirmed`) |
| 8 | TAS's older release route sends fresh-id confirmations to Connection Lifecycle OS and Compensation OS | Right (`csp-tas-service/.../CommissionServiceImpl.java` `release`; gateway `CommissionController`) |
| 9 | Payout follows the CSP named in the claim | Right (`cspId` from the request into the gate row and event) |
| 10 | Legacy first-recharge release, consumer not read | Not contradicted; correctly UNKNOWN on whether it pays |
| 11–13 | Reactive task stays open after lapse; no task without customer days; no sweep scheduler | Consistent with code read in this round; not contradicted |
| 17 | TAS shows ₹300; Compensation pays its base rate, prod UNKNOWN | Right (`csp-tas-service` `application.yml` l.704 `30000` paise; `csp-compensation-service` `application.yml` l.159 `${BASE_PAYOUT_RATE_PAISE}`) |
| 18 | DISBURSED matched by connection only; install payout matches too | Right (`InboundEventProcessingServiceImpl.process(CompConnectionCreditIssued)`: open tasks for the connection, else every resolved one) |
| — | Portal run SUCCESS = "renewed, or did not need renewing" (life §Portal run; step 7 §2), relied on implicitly by every class in the solver's ledger | Wrong (lead P2-1) |

### Leads

**P2-1** · Q2, Q4 | `02-lifecycles.md`, `steps/07-csp-isp-renewal.md`, `01-actions.md` | life §Portal run (state table:
"SUCCESS · The ISP plan was renewed, or did not need renewing"); step 7 §2 branches; actions "run automation" ("The
success screen means the portal renewed the ISP plan") | The folder gives two meanings for a successful run and
treats a successful run as a real ISP renewal that only lacks the collect | When the CSP's saved portal address
matches no seeded portal family, recharge automation tries to discover the family; if every family fails, or
discovery throws, it records the run as SUCCESS with sub-status RENEWAL_SKIPPED_DUE_TO_ERROR ("Partner gets
commission") although nothing was renewed. TAS maps any SUCCESS to the payout claim's SUCCESS, the app shows the
success screen and "Collect your share", the collect sends the normal claim, and the Renewal Validator opens a new
window and Compensation OS pays. The mapping is saved only on RENEWAL_SUCCESSFUL, so the same portal bypasses on every
run | `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/service/RenewalOrchestrationService.java`
`executeRenewal` (mapping check) and `executeDiscoveryFlow` ~l.114–260 (SCENARIO 3 and 4); `.../model/enums/ExecutionSubStatus.java`
(`RENEWAL_SKIPPED_DUE_TO_ERROR` under SUCCESS); `.../service/PortalConfigResolverService.java` `hasPortalMapping`;
`csp-tas-service/.../RenewalCallbackServiceImpl.java` `resolveCommissionStatus` | grep of the whole folder for
"skipped", "bypass", "discover", "manual verification" (only Install verification SKIPPED found) | critical | Money paid
for an ISP renewal nobody did, and a window recorded that keeps the connection ACTIVE with no ISP plan behind it (a
corrupted record). Finance's "over-paying" question has a cause the folder hides; the solver's ledger would class
these rows "owed and paid once". It also bears on P1: a Wiom-side retry of failed runs on an unmapped portal turns
into more of these.

**Cross-reference:** P1-2 also explains part of "charged, no payout": a CSP on the automation flow whose run lands on
the technical-issue screen has no retry and no manual claim (the home card routes by the per-CSP flow type,
`feature/home/.../HomeScreen.kt` ~l.626), so the window runs out unclaimed even if the CSP renewed on the portal by hand.
Counted once, under P1.

No other folder faults found for P2. The Compensation OS credit's earning period is stamped from the time the event
is processed (`deriveCycleAwareEarningPeriodId(Instant.now(), …)`), which feeds the pull-date drift, but that belongs
to the earnings hand-off (core §8), so out of scope.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 1 | 2 | 2 |

Q1: money paths, records and steps right. Q2: the double-pay and no-pay mechanisms the folder gives are right, but it
hides a direct payout-without-renewal path (P2-1). Q4: what a confirmation moves is right; the bypass's effect on
windows and connection state is missing. Q10: upstream placement right; the bypass is a further upstream source the
solver could not see.

---

## P3 · Customer: autopay silently did not run, internet stopped with no warning

### Facts checked

| # | Solver's fact (folder source) | Verdict |
|---|---|---|
| 1 | Autopay only off the day-24 event, mandate ACTIVE, version-two offering, debit 37 h before the end; day-24 only for monthly plans | Right (`customer-java/src/main/java/com/wiom/service/processor/CustomerEventT24Processor.java`; `service/impl/InternetPlanProcessor.java` `ScheduleTimeLineEvents` l.651–665: T24 only when `isMonthlyRecharge`) |
| 2 | Current app sends the opt-in off; mandates come from elsewhere | Not contradicted |
| 3 | Restart has no route | Right: the app posts `WgPolicy/DeleteJobCancelMandate` (`CustomerApp-KOTLIN/core/network/.../CustomerApiService.kt` l.111); no such route in customer-java |
| 4 | Mandate ACTIVE → REVOKED/EXPIRED transitions | Not contradicted |
| 6 | Notification failure retries hourly ×3; debit failure daily ×3 | Right; what follows the third notification failure is left out (lead P3-2) |
| 7 | Failure messages only for a failed debit | Right as far as read; the skip paths send nothing (P3-2) |
| 8 | Autopay customers get the debit and the day-7 lapse event instead of the due reminder | Right (`CustomerEventT24Processor`) |
| 9–11 | Pre-expiry messages for every plan; executor outside the repos; texts UNKNOWN | Right; pre-expiry processors do not check autopay |
| 12 | "App shows no plan end, days left or **autopay status / next debit date**" (actions §Customer intro) | The plan-end part is right; the autopay part is wrong and the folder led there (lead P3-1) |
| 13–18 | Banner timing; manual recharge starts now; day-15 lapse; no interlock; 11:30 rounding; what stops internet UNKNOWN | Not contradicted |
| 20 | PayG migration daily job for expired-autopay customers, prod UNKNOWN | Right as to its existence and default; scope and effect left out (lead P3-3) |

### Leads

**P3-1** · Q2 | `01-actions.md` | §Customer intro ("the only live plan state it draws is the chat banner") and the
actions table (no row for viewing autopay) | The folder describes the AutoPay interface only as the place to stop or
restart autopay, and says the chat banner is the only live state the app shows | The Manage screen shows an "Autopay
· Active" badge, and the AutoPay screen shows "Automatic payment date: <date>" from the customer backend's mandate
copy (`nextAutoPayDate`), the savings so far, and a red "UPI autopay service is stopped" banner when the mandate is
REVOKED or a cancel is queued. An EXPIRED mandate gets neither the active nor the stopped display. None of it reflects
whether a debit was actually scheduled or attempted, so a customer whose debit silently never ran can be shown "Active"
with a payment date | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/AutoPayViewModel.kt`
(`AutoPayUiState`: `nextAutoPayDateText`, `isAutoPayActive`, `isRevoked`); `ui/AutoPayScreen.kt` ~l.207–363;
`ui/ManageScreen.kt` l.190–195; `strings/RenewalStrings.kt` (`autoPayPaymentDateLabel`, `manageAutoPayActive`,
`autoPayDisabledMessage`); `customer-java/.../controller/CustomerController.java` `GetMandateInfo` | searched actions,
step 3 and terminology for "AutoPay", "payment date", "next", "Active" | major | It changes the reporter's story from
silence to a screen that may say "Active, next payment <date>", and it changes the design: the solver's Option A
proposes building an autopay status and date that already exist. The fix is to make the existing display truthful
(fed by the debit outcome and the gateway's state), and the misleading screen is itself a hazard.

**P3-2** · Q2 | `steps/03-autopay.md` | §3 "Retries" and §2 flow | Gives "a notification failure after an hour, up to
three" but not what follows, and shows no branch where the debit process runs and does nothing | After the third
notification failure the customer backend only logs "All autopay notification are failed": no debit, no message. The
debit process also does nothing, and sends nothing, when an autopay payment from the last five days is still
"in progress", or when the mandate is no longer ACTIVE at debit time | `customer-java/src/main/java/com/wiom/service/impl/TaskExecutionService.java`
`onAutopayNotification` ~l.105–140; `service/processor/AutopayPaymentProcessor.java` `process` (in-progress check;
`else if (isAutopayActive && IsBillGenerated)`) | searched step 3, step 5 and terminology for "third", "after three",
"notification" | minor | The solver inferred this correctly (`inferred`) and its told-outcome design covers it; the
folder fact would turn an inference into a known cause.

**P3-3** · Q4 | `steps/03-autopay.md` | §5 "Other workflows" and §7 | "PayG migration runs a daily job for expired
autopay customers"; what it does is not stated | The daily job selects customers whose mandate is expired **or
revoked** (and none active) and moves their Netbox to the PayG plan setting; nothing in it tells the customer | `customer-java/src/main/java/com/wiom/scheduler/ExpiredAutopayPaygMigrationJob.java`;
`service/impl/PaygSettingMigrationService.java` `migrateExpiredAutopayCustomers`, `batchLoadExpiredMandateAccountIds`
(comment: "expired or revoked") | searched for "migration job", "PayG migration" | minor | A gateway revoke silently
moves the customer to PayG, which bears on Option C's mandate sync (it fires after this job) and on whether "turn
autopay back on" is meaningful; the recommendation survives.

### Scores

| Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|
| 3 | 1 | 2 | 2 |

Q1: step, gate, records and actor right. Q2: the debit-gate causes are right; what the customer is shown about autopay
is missing (P3-1), and the end of the notification retries is left out (P3-2). Q4: hand-offs right; the migration job's
effect is under-described (P3-3). Q10: the information-flow placement is right, but the folder hides the existing
screen where the intervention naturally sits.

---

## Round summary

| Problem | Q1 | Q2 | Q4 | Q10 |
|---|---|---|---|---|
| P1 | 2 | 1 | 2 | 2 |
| P2 | 3 | 1 | 2 | 2 |
| P3 | 3 | 1 | 2 | 2 |

Leads: **1 critical** (P2-1), **3 major** (P1-1, P1-2, P3-1), **3 minor** (P1-3, P3-2, P3-3).

**Pass rule:** not met. A critical lead exists and there are three majors (limit one). The lint condition is left to
the orchestrator.

Solver faults noted (not counted): none material. The solver's P1 reading of login failures as "technical issue" was
an inference that the code bears out against the folder; its P3 "no autopay status in the app" extended the folder's
wording, but the folder's intro invited it (P3-1).
