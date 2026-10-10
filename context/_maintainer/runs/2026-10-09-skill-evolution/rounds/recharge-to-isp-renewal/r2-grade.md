# Round 2 grade: recharge-to-isp-renewal (grader, 2026-10-10)

Rubric: `skills/product/workflow-context/RUBRIC.md` (current). Code: run snapshot
`~/Claude/.workflow-context-runs/2026-10-08/src/`. Path prefixes as in the folder's `_maintainer/sources.md` (`CJ/`
customer-java `src/main/java/com/wiom/`, `CAPP/`, `CSPA/` wiom-csp-app, `TECH/` Technician-App, `HUB/` wiom-hub `src/`,
`OS/` csp-os-yaml/services, `TASR/` csp-tas-service `.../tas/recharge/`, `RA/` csp-recharge-automation-service
`.../com/wiom/isp/`, `GW/` csp-gateway-service `src/main/java/in/wiom/gateway/`, IEP = Customer Access Entitlement
OS's inbound processor). Every method named below was read whole unless marked "sources" (taken from the folder's
sources file or round 1's grade, with the condition it was checked under). Sibling folders read at the frozen copy
(commit cc4b7ad).

Regression: none this round (`r2-problems.md`: three new problems; round 1 had no failing problem).

---

## P1. Technician: sent on a restore task; the customer's plan had already ended

Premise: true. The Technician's app shows no plan state on a restore task (no plan-state field in
`TECH/core/network/.../HomeApiService.kt` task detail; restore Resolve sends `TRIGGER_SYSTEM_VERIFICATION`,
`TECH/feature/home/.../restore/RestoreDrilldownViewModel.kt:181`). Most of this problem lives in the sibling
`service-task-to-resolution`; the facts it took from that folder are attributed to it and not graded here.

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Chat intake has a plan-active gate; expired → recharge prompt, no record | Sibling (holds it) | — | S-step 1 §2; R-core §8 "In" row |
| 2 | Helpline and Kapture records pass no plan gate | Sibling (holds it) | — | S-step 1 branches |
| 3 | Intake takes the newest connection, reads access as enabled; a PAUSED connection becomes a restore task beside the ISP renewal task | Sibling (holds it); this folder's Shared row says the same | — | S-step 2 §3; R-core §8 Shared row |
| 4 | Restore task live actions: send to team, call, Resolve, swap | Sibling (holds it). Spot check: both apps' Resolve send system verification (`TECH/.../RestoreDrilldownViewModel.kt:181`; `CSPA/feature/home/.../drilldowns/restore/RestoreViewModel.kt:196-215`) | — | S-step 3 |
| 5 | Recharge-expired subtype has a direct close and an unresolved close in TAS; no live app sends them; excluded from scoring | Right on the close (sibling holds it). TAS offers both on IN_PROGRESS recharge-expired tasks (`OS/csp-tas-service/.../restore/domain/service/AllowedActionsResolver.java:46-90`); neither app sends them (search of both apps for `SUBMIT_RESOLUTION`/`SUBMIT_UNRESOLVED_RESOLUTION`: only shifting uses it). **Left out by both folders:** the CSP app shows "Customer's recharge has expired — visit anyway" on those tasks → lead P1-L1 | `GW/restore/service/IssueTypeLabels.java:29-41`; `GW/restore/service/RestoreFacadeService.java:180-186`; `CSPA/feature/home/.../restore/RestoreDrilldownContent.kt:247-258`; label `CSPA/app/src/main/assets/restore_labels_v1.0_hi_en.json:462-469` | R-core §8 "In" row (service-task-to-resolution); S-step 4 branches |
| 6 | Resolve resolves whatever the check says; labelled system verified | Sibling (holds it) | — | S-step 4 |
| 7 | CSP resolve does not move the legacy record or tell the customer | Sibling (holds it) | — | S-core §7.1 |
| 8 | TAT breach and long-open feed the quality verdict | Sibling (holds it) | — | S-life Measures |
| 9 | Deadlines 4 working hours / 24 calendar hours | Sibling (holds it) | — | S-life Measures |
| 10 | Nothing read cuts internet at expiry; the block signal has no subscriber | Not a gap (folder marks UNKNOWN). Code agrees as far as the repos go: the plan row is written to the plan table and the session service is called once, at plan write (`CJ/service/impl/UserService.java:300-325`, `wifidogClient.upgradeUserSession`); the session service is outside the repos, so whether it enforces the stored end is not settled by code | `CJ/service/impl/UserService.java:300-325` | R-step 5 §1, §3; R-core §7.7, §9 |
| 11 | Server status reads live through expiry day, grace after with no end | Right (sources; round 1 P1 fact 10) | `CJ/service/impl/CustomerServiceV2.java:1002-1145`; `CAPP/.../ChatViewModel.kt:705-712` | R-step 5 §3; R-actions banner row |
| 12 | Four status computations; stored status lags; a new rule must name one | Right (sources) | `CJ/service/impl/CoreCustomerService.java:1011,1032-1060`; `InternetPlanProcessor.java:785,801-802` | R-core §7.9; R-life Customer status; R-step 5 §5 |
| 13 | No customer screen shows plan end or days left | Right (round 1 P1 fact 4) | `CAPP/.../BillSummaryViewModel.kt:469-485` | R-actions Customer intro |
| 14 | Wallet-policy status counts queued plans and is what the lapse check reads | Right (round 1 P1 fact 2) | `CJ/service/processor/CustomerEventR15Processor.java:50-91` | R-step 5 §3 |
| 15 | Recharge after the end starts now; a recharge while PAUSED raises a reactive ISP renewal task | Right. Start rule round 1 P1 fact 1; reactive path round 1 P2 fact 3, checked for a connection Connection Lifecycle OS reports PAUSED when asked live (IEP:516-543, 905-943) | — | R-step 2 §3; R-life Customer access row |
| 16 | A captured recharge can be lost; payment history projects a bill period for it | Right (sources; not re-opened) | `CJ/service/impl/CustomerPlanHistoryService.java:109-210` | R-step 2 §1; R-actions "view payment history" |
| 17 | Technician has nothing recorded; ₹20 shown, not paid | Sibling (holds it) | — | S-core §2 |
| 18 | Ping gate reads the Netbox's last ping | Sibling (holds it) | — | S-step 1 |
| 19 | Network diagnostics (daily data use, ping, speed test) on Wiom Hub | Right | `HUB/containers/user-search/customer/customer-detail/NetworkDiagnostics.tsx:6,106-140` | R-actions Wiom CX team "view network diagnostics" |

Solver notes (not folder faults): none load-bearing. The solver's "the assumption that could overturn it" (whether
plan end cuts service) rests on a correctly marked UNKNOWN.

### Leads

**P1-L1** · Q1, Q2, Q10 | `00-core.md` | §8, row "In | service-task-to-resolution (`restore-flow`)" ("a
recharge-expired service task can be closed directly and kept out of CSP scoring, but no live app sends that close") |
Names the recharge-expired task's unused close but not the rule the CSP is shown on that task today: the drilldown
tells the CSP to visit anyway. The Technician's app shows no such notice | For restore tasks whose subtype is recharge
expired, the CSP gateway sends a notice key and the CSP app draws "Customer's recharge has expired — visit anyway"
in the task's briefing; the notice is keyed by the problem subtype, not by the plan's real state, and the Technician's
app has no field for it | Sender `GW/restore/service/IssueTypeLabels.java:29-41`, `GW/restore/service/RestoreFacadeService.java:180-186`; receiver `CSPA/core/network/.../RestoreApiService.kt:263`, `CSPA/core/model/.../TaskDetail.kt:117-119`, `CSPA/feature/home/.../restore/RestoreDrilldownContent.kt:247-258`; Technician app: no `plan_inactive` field (search of `Technician-App`) | This folder for "visit anyway", "plan_inactive", "plan inactive", "lapsed"; the sibling `service-task-to-resolution` (all files outside `_maintainer/`) for the same words and "recharge expired": the sibling names the subtype and its direct close only | **minor** (hand-off row incomplete; the fact is the sibling's, and the **sibling folder does not hold it either**, so the orchestrator may want it routed there, where by the counterfactual it would weigh as major) | With the fact, the recommendation is still 1 + 3, but option 1 ("no restore task when the plan ended") reverses a rule already shipped to CSPs for the recharge-expired category and must say so and take it to the owner (Q3); option 3's "plan ended" card notice is partly built (server-driven, by subtype, CSP app only).

P1 folder contribution: Q1, Q2, Q4 and Q10 right on everything this folder carries (the UNKNOWN on what stops
service, the four status computations, no plan end shown, the reactive task on a paused connection).

---

## P2. CSP Admin: an ISP renewal fails mid-batch for low ISP wallet balance; the owner is unreachable

Premise: true for the automation flow only; on the manual flow Wiom never sees a balance. The folder says so and the
solver used it.

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Low ISP wallet balance → Portal run: PROCESSING → PARTNER_ACTION_REQUIRED; payout claim IN_PROGRESS → FAILED; the tick starts a new run | **Partly.** Most portal families write PARTNER_ACTION_REQUIRED, and discovery treats the sub-status as a partner stop. The Weebo family writes SYSTEM_ACTION_REQUIRED with the same sub-status. TAS sets FAILED either way and the app picks the low-balance screen by sub-status, so the Admin sees the same screen → lead P2-L1 | `RA/executor/weebo/v1/WeeboV1RenewalExecutor.java:136-147,283-292`; other families e.g. `RA/executor/h8/v1/H8V1RenewalExecutor.java:206-208`, `RA/executor/jaze/v1/JazeV1RenewalExecutor.java:184`; discovery `RA/service/discovery/PortalFamilyDiscoveryService.java:53-63,165-180`; TAS `TASR/application/impl/RenewalCallbackServiceImpl.java:21-58`; app `CSPA/feature/recharge-automation/.../ui/agentic/RechargeAutomationInProgressScreen.kt:183-196,320-338`; rerun from FAILED `TASR/application/impl/RenewalTriggerServiceImpl.java:43-99` | R-step 7 branches; R-life Portal run; R-actions "run automation", "fix it and run again" |
| 2 | Automation runs one connection at a time; app polls 2 minutes | Right | Trigger takes one `executionCandidateId` (`TASR/api/dto/RenewalTriggerRequest.java`; `RenewalTriggerServiceImpl.java:33-41`) | R-step 7 §3 |
| 3 | The manual claim batch is one transaction; refusals come from the Renewal Validator's checks | Right (round 1 P3 fact 5) | `OS/csp-rv-service/.../RechargeValidationServiceImpl.java:49-173` | R-step 7 §1, §3 |
| 4 | On the manual flow the ISP renewal happens on the portal outside Wiom | Right | — | R-step 7 §2 |
| 5 | Flow per CSP: manual by default; no code writes automation | Right (sources) | nav gate `CSPA/feature/recharge-automation/.../navigation/RechargeAutomationNavGraph.kt:19-20` | R-actions CSP owner intro; R-step 7 §4 |
| 6 | The CSP pays the ISP from its own portal wallet | Right | — | R-step 7 §3; R-core §7.6 |
| 7 | ISP renewal screens check no role; nothing records which Admin claimed or ran; payout goes to the CSP named | Right. No role reference in either feature (search); the run stores the CSP and candidate, no member (`RenewalTriggerServiceImpl.java:83-96`); the collect sends the session's CSP id (`CSPA/.../data/repository/RealRechargeAutomationRepository.kt:195-214`); server permission checks are no-ops (`OS/shared-libs/csp-auth-service/.../PermissionAspect.java:24-55`) | — | R-actions Admin |
| 8 | New-task push to Owner, Manager Plus, Manager; payout push to Owner and Manager Plus | Right | `OS/csp-notification-service/src/main/resources/application.yml:224,234` | R-actions push row; R-step 6 action 5 |
| 9 | Low-balance pill reads test-mode data only; countdown moves nothing | Right | `CSPA/core/data/.../RechargeAgenticSessionState.kt:45-53,148-162` ("Mock-only"); countdown round 1 P2 fact 4 | R-actions "open the ISP renewal list"; R-step 6 §3 |
| 10 | Warning 48 hours before window end; claim window fixed at creation | Right (round 1 P2 facts 2, 14) | `TASR/.../InboundEventProcessingServiceImpl.java:172-173` | R-step 6 §1, §3; R-life Measures |
| 11 | Missed window → PAUSED, blocked by supply, reactive obligation if the customer has days | Right (round 1 P2 fact 8; needs a sweep, as the folder says) | CLI:530-608; IEP:240-279 | R-step 8 §2 |
| 12 | A claim after the claim window writes a window already over (inferred) | Right as labelled (round 1 P2 fact 14); the automation collect sends the task's claim window like the manual claim (`RealRechargeAutomationRepository.kt:195-214`) | — | R-step 7 §3; R-step 8 "Late success" |
| 13 | Sweep caller UNKNOWN | Not a gap (UNKNOWN) | — | R-step 6; R-step 8 §7 |
| 14 | Technical-issue screen promises Wiom will finish; nothing does | Right (round 1 P3 fact 3) | `RechargeAutomationInProgressScreen.kt:369-382`; no retry in `RenewalCallbackServiceImpl.java` | R-actions "run automation" |
| 15 | Admin authority split | Global context (G13), not the folder | — | — |

Also checked: nothing notifies anyone of a failed portal run (the callback only writes the task row,
`RenewalCallbackServiceImpl.java:21-49`; the notification service subscribes only to task creation for this family,
`application.yml:74-75`). The folder implies this; the solver's "nothing reaches the owner" holds.

### Leads

**P2-L1** · Q2 | `02-lifecycles.md` | Portal run, row "PROCESSING → PARTNER_ACTION_REQUIRED" and the reason list in the
section intro; also `steps/07-csp-isp-renewal.md` branch "Low ISP wallet balance or no plan selected → Portal run:
PROCESSING → PARTNER_ACTION_REQUIRED" | Says a low ISP wallet balance is always a partner-action result | One portal
family (Weebo) records the low balance as SYSTEM_ACTION_REQUIRED ("Wiom must act") with the same sub-status; TAS and
the CSP app treat both alike (FAILED; low-balance screen by sub-status) | `RA/executor/weebo/v1/WeeboV1RenewalExecutor.java:136-147,283-292`; TAS `TASR/application/impl/RenewalCallbackServiceImpl.java:51-58`; app `RechargeAutomationInProgressScreen.kt:189-195` | Folder for "low ISP wallet balance", "PARTNER_ACTION_REQUIRED", "SYSTEM_ACTION_REQUIRED", "balance" | **minor** | With the fact the recommendation is the same (option 1 with option 3; trigger on the sub-status, which the solver already chose); a design that keyed on the run's status would miss Weebo portals.

P2 folder contribution: Q1, Q2, Q4 and Q10 right on every load-bearing fact (automation-only visibility, per-row
runs, no owner signal, no role check, the advisory countdown, the real deadline being the window end).

---

## P3. Wiom CX team: a customer wants money back on a plan they have used for a few days

Premise: true. The tool refunds by day; nothing in code decides whether anything is owed.

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Amount = paid ÷ plan days × days refunded; dates inside the plan; ≤ six months; one open request per payment | **Partly.** All four hold. Left out: the range may include days already used, up to the whole plan; the today-based cap is commented out, so "a part refund of unused days" is the solver's reading, not the code → lead P3-L2 | `CJ/service/impl/PlanRefundService.java:230-318` (by transaction), `:541-600` (active plan), `:653-682` (`computeEligibility`, cap commented out at `:669-671`, max = plan days) | R-step 2 §3 "Refunds"; R-life Recharge refund request |
| 2 | Refund rules are code values owned by Engineering | Right | as above | R-step 2 §4 |
| 3 | Raise by payment (Plan & Billing) or for the active plan (customer search); preview and saved amount can differ | Right. Preview sends only the Netbox network (active plan), save sends the transaction (`HUB/containers/cx-module/refund-requests/RefundByTransactionModal.tsx:107-162`; `PlanRefundService.java:467-486` vs `:130-185`) | — | R-actions "refund a recharge" |
| 4 | Approval saved APPROVED with payout INITIATED even if the send failed | Right | `PlanRefundService.java:371-388` (status set after `initiateRefund` whatever it returns); `CJ/client/payment/PaymentClientService.java:40-64` (null on failure) | R-actions "approve"; R-life |
| 5 | Payout INITIATED → SUCCESS only when the queue is listed | Right | `PlanRefundService.java:424-457` (list syncs), `:460-464` (get does not), `:740-760` | R-actions "work the queue"; R-life payout |
| 6 | Approval changes no plan row and tells the CSP platform nothing | Right. The refund-started reply key has no consumer in the customer backend (search: only the sender and the older task path); Customer Recharge Validator's payment-reversed route has no caller in the repos read | `PlanRefundService.java:908-933`; `OS/csp-crv-service/.../api/CustomerRechargeWebhookController.java:30-35` | R-actions "approve"; R-step 2 branch; R-life |
| 7 | A plan refund changes nothing for the CSP | Right | — | R-step 2 §3 |
| 8 | Legacy payment service's refund handling UNKNOWN | Not a gap (UNKNOWN) | — | R-core §9; R-step 2 §7 |
| 9 | Offer days refused untold; success omits offer days; coupon text mostly untrue | Right (sources; round 1 P1 checked the bill and success rows) | — | R-actions Customer rows |
| 10 | A captured payment can make no plan, or two | Right (sources) | — | R-step 2 §1, §3 |
| 11 | Grouped booking's first plan refunds the booking payment; pay-at-install first plan is address-to-install's | Right (sources; booking side not re-opened) | `PlanRefundService.java:230-275` | R-step 2 §6; R-core §8 |
| 12 | Plan & Billing, chat and network diagnostics are the CX member's evidence | Right | P1 fact 19 | R-actions Wiom CX team |
| 13 | Timeline events move with each plan; lapse check from the plan end | Right (round 1 P1 fact 12) | — | R-life Timeline event |
| 14 | Customer entitlement end overwritten by each recharge confirmed; payment reversed clears it, nothing calls it | Right | fact 6; IEP:453-509 (round 1) | R-life Customer access |
| 15 | A proactive obligation dissolves only on an expiry from the poll; payout stands after a confirmed claim | Right (round 1 P2 fact 10, checked for a record in CAEO_STATE_ENABLED: IEP:636-641) | — | R-life Supply obligation; R-step 8 |
| 16 | New plans start at the latest end, or now | Right (round 1 P1 fact 1) | — | R-step 2 §3 |

Solver notes (not folder faults): the claims table's "a part refund of unused days exists" reads more into "dates
inside the plan" than the folder says; the folder is silent, which is P3-L2.

### Leads

**P3-L1** · Q2, Q10 | `01-actions.md` | Wiom CX team, "Wiom Hub: refund a recharge", What the actor sees next ("A
refund scenario, refund dates, then a preview") | Mentions a scenario but not what the list holds or that it decides
nothing | Both refund dialogs require one of seven fixed reasons: shifting beyond 200 m, poor CSP service or customer
dissatisfaction, never activated, activated late, CSP unable to provide service, permanent technical issue, others
(free text). The choice is saved only as the request's remarks; no rule, amount or approval reads it; no reason fits
"changed my mind" or "not what I expected" except the dissatisfaction or others entries | `HUB/containers/cx-module/refund-requests/helper.ts:1-9`; `RefundByTransactionModal.tsx:75-105,137-143`; `RaiseRefundModal.tsx:71-80,131`; server stores `remarks` only `CJ/service/impl/PlanRefundService.java:79-128,130-185` | Folder for "scenario" (one hit, above), "reason", "remarks" | **minor, precedent missed** | With the fact the recommendation is the same (option 1 with parts of option 4), but option 1's "a reason from a short fixed list" is partly built: the list exists and is captured on every request, so the change is to give it obligation kinds and a rule, and to add the missing preference reason; the six-month refund history can be grouped by it now (Q6, Q9 query 5).

**P3-L2** · Q2, Q4 | `01-actions.md` | Wiom CX team, "refund a recharge" (Where that differs: "dates outside the plan
… are refused") and "work the Refund Requests queue" ("a request page with the plan's dates, days used and left");
`steps/02-customer-recharge.md` §3 "Refunds" ("dates inside the plan") | Gives the date check but not that it allows
days the customer already used; reports "days used" as if it were usage | Any range inside the plan's window is
accepted up to the whole plan, past days included (the cap from today is commented out), so a fully used plan can be
refunded in full while its days stay live. The request page's "Days Consumed" is plan days minus the refunded range,
not days used, and "Days Remaining" is the refunded days | `CJ/service/impl/PlanRefundService.java:653-682` (`:669-671` commented out; `maxEligibleDays = planTotalDays`); `:301-303`, `:597-599` (`daysConsumed = planTotalDays − eligibleDays`); `HUB/containers/cx-module/refund-requests/RefundRequestDetail.tsx:227-228`; no minimum date on either dialog's date fields (`RefundByTransactionModal.tsx:234-274`) | Folder for "consumed", "used", "already used", "from today", "past" | **minor** | With the fact the recommendation is the same option; its rule must fix days by date against today (the tool does not), and the evidence panel must not show "Days Consumed" as use. The "not delivered" path (refunding past days) is already possible, which supports the solver's restorative branch.

P3 folder contribution: Q1, Q2, Q4 and Q10 right on every load-bearing fact (refund by day, the send failure saved
as approved, the list-only sync, preview against the active plan, days left live, the CSP untouched).

---

## Verdict

| Severity | P1 | P2 | P3 | Total |
|---|---|---|---|---|
| critical | 0 | 0 | 0 | 0 |
| major | 0 | 0 | 0 | 0 |
| minor | 1 | 1 | 2 | 4 |

No critical lead and no major lead: **the round passes the rubric's lead condition** (the lint condition is the
orchestrator's to check). Round 1 also passed, so with a clean lint this is the second passing round in a row.

## This run's extra duties

1. **Inventory status (critical and major leads):** none to tag. For the record, on the minors: P1-L1 — the notice is
   on the CSP app's restore drilldown, which `_maintainer/interfaces/csp-app-2.md:314` names as another workflow's
   screen and does not end (`absent` as a row of this folder); P2-L1 `server`; P3-L1 and P3-L2 — the refund dialogs
   and request page are rows in `_maintainer/interfaces/wiom-hub-3.md` (`:59`, `:136`) that end as actions
   (`action row`).
2. **Root cause (critical and major leads):** none to tag. On the minors: P1-L1 **S** (seam: the inventory routed the
   restore drilldown to the sibling, which did not pick up the notice); P2-L1 **E** (the executors were counted by
   search, `sources.md:129`, not read per family); P3-L1 and P3-L2 **A** (known but left out: both are in
   `_maintainer/notes/customer-recharge-and-refund.md:251,270`, including the commented-out cap).
3. **Regression:** no regression problem this round; nothing to report.
