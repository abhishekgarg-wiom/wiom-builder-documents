# Round 1 grade: recharge-to-isp-renewal (grader, 2026-10-10)

Rubric: `skills/product/workflow-context/RUBRIC.md` (current) for the main verdict; the 2026-10-08 rubric
(`ee14b87`) in its own section at the end. Code: run snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`.
Path prefixes as in the folder's `_maintainer/sources.md` (`CJ/` customer-java, `CAPP/` CustomerApp-KOTLIN, `CSPA/`
wiom-csp-app, `OS/` csp-os-yaml/services, `IEP` = Customer Access Entitlement OS's
`application/impl/InboundEventProcessingServiceImpl.java`, `TASR/` = csp-tas-service `.../tas/recharge/`, `RA/` =
csp-recharge-automation-service `.../com/wiom/isp/`, `RV/`, `COMP/`). Every method named below was read whole.

---

## P1. Customer: does recharging early throw away the days I have left?

Premise: the reporter's fear is false as built (the server stacks); the folder said so and the solver checked it.

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | A recharge starts at the latest end of any plan row if still ahead, else now | Right | Start = wallet-policy `EXPIRY_TIME` (`CJ/service/handler/CustomerFunctions.java:586-589`), which is the latest `planEndTime` of the Netbox's plan rows (`CJ/service/impl/CoreTrumService.java:91-147`, via `CoreCustomerService.java:2107-2144`); clamped to now if past (`InternetPlanProcessor.java:184-209`) | `02-lifecycles.md` Measures and clocks "Plan rows"; `steps/02-customer-recharge.md` §3 "Start of the new plan", branch "Recharge before the end" |
| 2 | The day-15 lapse check counts queued plans as paid | Right | `CustomerEventR15Processor.java:50-91` acts only when the wallet-policy status is not PAID, computed from that same latest end | `steps/05-expiry-grace-lapse.md` §3 |
| 3 | The end sent to the CSP platform is plan start plus the full plan; CAEO keeps the later end | Right. Both sides read: sender `InternetPlanProcessor.java:334-345` (`customerPlanExpiry = planStartTime + planTimeLimit`, start already stacked); receiver IEP:453-509 (staleness guard, then overwrite) | | `steps/04-recharge-validated.md` §3 |
| 4 | No customer screen shows plan end, days left or a grace countdown | Right | The app holds `activePlanInfo.expiryTime` but uses it only for the bill range and the advance-pay flag (`BillSummaryViewModel.kt:469-485`, `RenewalPaymentViewModel.kt:116-120`); payment history shows bill periods | `01-actions.md` Customer intro |
| 5 | The bill's range is the app's; the app sends its own advance-pay flag; the created plan can differ | **Partly** | The range is the app's (`BillSummaryViewModel.kt:469-485`, same rule as the server, day granularity). The flag does **not** touch the start: it only adds the plan price to the wallet-policy pending amount (`CoreCustomerService.java:195-197`, `:427-429`); the start comes from `EXPIRY_TIME` alone. The app sets it true only for plans of 28 days or more within 2 days of the end (`RenewalPaymentViewModel.kt:113-120`) | `01-actions.md` "pick a plan and see the bill" (Where that differs); `steps/02-customer-recharge.md` §3 → lead P1-L1 |
| 6 | Success screen shows "Plan: N days", the phone's date, before any plan exists | Right | `RenewalPaymentViewModel.kt:80-93` (`txnDate` = `Date()` on the phone) | `01-actions.md` "pay online…" |
| 7 | Payment-success chat message carries the new plan end; texts not in repos | Right | `CustomerFunctions.java:236-256` (`buildExpiryVarsWithPlanDuration(expiryInstant…)`) | `01-actions.md` "read the recharge messages" |
| 8 | Payment history shows bill periods, queued plans included | Right (not re-opened beyond the folder's sources; no contrary code met) | `CJ/service/impl/CustomerPlanHistoryService.java:109-210` (sources) | `01-actions.md` "view payment history" |
| 9 | Recharge offers reach customers whose plan ended N days ago; the form says days until the end; so an early recharger can never get offer days | **Partly** | `OfferVisibilityServiceImpl.java:104-134`: `rDays = DAYS.between(planEndTime, now)`, negative while the plan runs. Neither the publish guard (`PublishGuard.java:41-58`, only start < end and no overlap) nor the Wiom Hub form (`CreateOfferDialog.tsx:125-126`, only "is a number") refuses negative values, so a window such as −3…−1 reaches customers with days left. "Can never" is false; whether it happens is live data | `02-lifecycles.md` Recharge offer intro; `steps/02-customer-recharge.md` §3; terminology "audience window" → lead P1-L2 |
| 10 | Banner "Live" through the expiry day, grace from the next | Right (sources; not contradicted) | `CustomerServiceV2.java:1002-1145`; `ChatViewModel.kt:705-712` | `01-actions.md` banner row |
| 11 | Autopay only for plans ≥ 28 days; opt-in always off; restart has no route | Right | `RenewalPaymentViewModel.kt:165` (`subscription = false`); autopay rows per sources | `01-actions.md` autopay rows |
| 12 | Every plan slice moves the timeline events | Right (sources) | `InternetPlanProcessor.java:631,651-667` | `02-lifecycles.md` Timeline event |
| 13 | What stops internet at expiry is UNKNOWN | Not a gap (correctly UNKNOWN) | — | `00-core.md` §9 |
| 14 | Older app versions make no plan | Right | `CustomerFunctions.java:85-90` (no `extra_data` → fallback, "plan is created on the payment side") | step 2 branch |
| 15 | First plan's days start at activation; three tellers differ | Right (sources; not load-bearing) | — | `steps/01-first-plan-at-install.md` §3 |

Solver notes (not folder faults): Q8 says "the plan end is per customer account, so show it per account". Plan rows
are keyed by the Netbox (`CoreTrumService.java:106`, `homeRouterPlanDao.getAllByNasId`), and the folder says so
(terminology "plan row … keyed by Netbox network and time"). The solver's "assumption that could overturn it" (the
advance-pay flag starting the plan now) is refuted by code; see P1-L1.

### Leads

**P1-L1** · Q2 | `01-actions.md` | Customer, "pick a plan and see the bill", Where that differs ("The created plan can
differ: the app sends its own advance-pay flag"); `steps/02-customer-recharge.md` §3 "Start of the new plan" ("sends its
own advance-pay flag, which the customer backend also reads") | Ties a possible difference between the bill and the
created plan to the app's advance-pay flag, without saying what the flag does | The flag changes only the wallet-policy
pending amount; the plan start is the latest plan end or now whatever the flag says. The app sends it true only for
plans of 28 days or more within 2 days of the end | `CAPP/feature/renewal/.../viewmodel/RenewalPaymentViewModel.kt:113-120,159` (sender); `CJ/service/handler/CustomerFunctions.java:130-147,586-589`, `CJ/service/impl/CoreCustomerService.java:195-197,427-429`, `InternetPlanProcessor.java:184-209` (receiver) | Folder for "advance-pay" (2 hits, both above) | **minor** | With the fact the recommendation is the same (A); the solver's "assumption that could overturn it" and its code question disappear.

**P1-L2** · Q2 | `02-lifecycles.md` | Recharge offer intro; also `steps/02-customer-recharge.md` §3 "Recharge offers" and
terminology "audience window" | Says an offer reaches customers "whose plan ended between its audience window's start
and end days ago", i.e. only after the end | The service counts signed days since the end; nothing refuses a negative
window, so an offer can target customers whose plan has not ended yet | `customer-offer-service/.../application/OfferVisibilityServiceImpl.java:113-120`; `.../domain/service/PublishGuard.java:41-58`; `wiom-hub/src/containers/offer-engine/CreateOfferDialog.tsx:125-126,219-231,665-669` | Folder for "days ago", "days since", "negative" | **minor** | The solver built option C ("stop rewarding the lapse") and Q2.5 ("an early recharger can never receive offer free days") on it. With the fact, C becomes a data check of the live offers' window values; the recommendation (A, with C put to the offer owner) is unchanged.

P1 folder contribution: Q1 and Q4 right; Q2 right on everything load-bearing (stacking, the missing plan end, the
success screen); Q10 right.

---

## P2. CSP: the customer says they already recharged, but the connection is still on my ISP renewal list

Premise: true as reported (rows look alike; nothing tells the CSP of a recharge). The reporter's link between a
customer recharge and the ISP renewal is false, and the folder carried that.

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Recharge and ISP renewal are different events on two clocks | Right | Customer plan end (customer backend) vs window rows (`RV/.../RechargeValidationServiceImpl.java:49-150`) | `00-core.md` §1 |
| 2 | Proactive obligation only if entitlement end is after the window end, connection not deactivating, none open; stores window end | Right | IEP:744-807 | `02-lifecycles.md` Supply obligation; step 6 §3 |
| 3 | A late recharge re-sends "window approaching"; a recharge on a paused connection opens a reactive obligation | Right. Both sides: CAEO emits refreshed (IEP:498-505, 570-575); RV re-emits only if approaching already sent (`RechargeValidationServiceImpl.java:279-347`); reactive IEP:516-543, 905-943 | | step 4 action 5 and branches |
| 4 | List row shows name, masked phone, Netbox id, speed, address; countdown moves nothing | Right | `CSPA/feature/recharge/.../ui/components/RechargeComponents.kt:109-160`; deadline advisory `TASR/application/impl/InboundEventProcessingServiceImpl.java:160-171,224-226` | `01-actions.md` "open the ISP renewal list" |
| 5 | Nothing tells the CSP a customer recharged | Right | Legacy task's silent push (`CJ/service/impl/UserService.java:326-373`) sends data "recharge" with no handler found in `CSPA/app/.../WiomFirebaseMessagingService.kt` | `01-actions.md` "view connections by group"; `00-core.md` §7.8 |
| 6 | CSP app calls ISP renewals "recharge" and the payout "commission" | Right (labels per sources) | `recharge_labels_v1.0_hi_en.json` | CSP owner rows |
| 7 | Payout follows the claim even when the customer lapsed meanwhile | Right for the case the folder states (reactive task, connection still PAUSED). The solver's "mostly not so" leaves out the two cases the folder also states: after the day-15 lapse check the claim is refused (`RechargeGuards` via `RechargeValidationServiceImpl.java:76-80`, ACTIVE or PAUSED only) and the batch fails; a proactive task dissolved by the expiry leaves the list | | step 8 branch; step 7 §1 Exit refused; step 8 §1 Exit customer gone |
| 8 | Skipped renewal → pause → blocked by supply → reactive task | Right (needs a sweep; folder says so) | CLI:530-608; IEP:240-279 | step 8 §2 |
| 9 | CANCELLED handlers exist, events never delivered; suppression cache empty | Right | `OS/csp-tas-service/src/main/resources/application.yml:286-302` (registered: needed, resolved, credit only) vs `:738-768` (`es-recharge`, unregistered); install routes dispatch to the install processor (`tas/install/api/InboundEventController.java:98-128`) | `02-lifecycles.md` ISP renewal task |
| 10 | Reactive obligation not dissolved by expiry; proactive only if the poll runs | Right | IEP:636-641 (only ENABLED), 676-680 | `02-lifecycles.md` Supply obligation |
| 11 | Obligation reason is a condition, not a state | Right; and TAS stores it on the task as a reason code (`TASR/.../InboundEventProcessingServiceImpl.java:151-158`), which the folder's terminology lists ("ISP renewal task reasons"). The solver's "the reason would have to be carried onto the task, a new field" is a solver miss | | `02-lifecycles.md` Supply obligation intro |
| 12 | Paused connection's complaint becomes an unlinked restore task to the same CSP | Sibling folder (holds it: `service-task-to-resolution/00-core.md` §8, Shared row) | — | `00-core.md` §8 Shared row |
| 13 | Uncollected automation success leaves the window unrenewed; the row looks done | Right | `CSPA/feature/recharge-automation/.../RechargeAutomationConnectionListScreen.kt:480-499` (SUCCESS and CLAIMED same green border) | step 7 branch |
| 14 | A claim after the claim window writes a window already over | Not graded beyond the label: marked `inferred` in the folder, and the code paths agree (claim window fixed at creation `TASR/...InboundEventProcessingServiceImpl.java:172-173`; RV takes the claimed start as now `RechargeValidationServiceImpl.java:49-55`) | | step 8 "Late success" |
| 15 | Migrated connections have no window until their first claim | Right (sources) | | step 6 branch |
| 16 | Who calls the sweeps and the poll is UNKNOWN | Not a gap | — | `00-core.md` §9 |

Solver notes (not folder faults): (a) the escalation of an open proactive obligation to reactive is resent with the
same obligation ref, which TAS drops (`TASR/...InboundEventProcessingServiceImpl.java:99-107`), so a task keeps its
proactive reason after the pause; the folder shows the drop ("a repeat is dropped there"). A row label read from the
reason code would say "ISP plan ends <date>" on a paused connection. (b) The CSP app already receives the claim window
on every row (`TasCandidateQueryV2ServiceImpl.java:131-137`, `planActivationDate`/`planExpiryDate`); the folder implies
it (step 7: the app sends the claim window back). (c) The recommended "Renewed until <date>" from the claim window runs
into ISS-RECHARGE-02, which the folder states (step 7 §6: "must not read the window as the ISP plan's validity").

### Leads

None. Searched the folder for the task's reason ("reason", terminology §ISP renewal task reasons), the claim window
in the app ("claim window", step 7 §2–3) and the lapse refusal (step 7 §1, step 8 §1) before attributing each miss to
the solver.

P2 folder contribution: Q1, Q2, Q4, Q10 right.

---

## P3. Wiom Finance: ISP renewal payouts that were "failed" and then "paid"

Premise: Finance is not an actor here, and the payout release is earnings' (no folder). The "failed then paid" the
reporter sees matches TAS's payout claim field shown in Wiom Hub; the folder says so.

### Facts checked

| # | Fact the solver relied on | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | DISBURSED is set on every open (else every resolved) task of the connection; TAS ignores the credit's reference and CSP | Right. Both sides: sender `COMP/.../CompensationEventProcessingServiceImpl.java:173-186` (credit with connection and reference); receiver `TASR/.../InboundEventProcessingServiceImpl.java:415-450` | | `02-lifecycles.md` ISP renewal payout claim; ISS-67 |
| 2 | FAILED from any non-success run; SUCCESS includes the bypass; result overwrites except SUCCESS | Right | `TASR/.../RenewalCallbackServiceImpl.java:21-58`; `RA/service/RenewalOrchestrationService.java:205-259` | `02-lifecycles.md` payout claim, Portal run |
| 3 | After the technical-issue screen the CSP cannot run again; nothing retries | Right | `CSPA/.../RechargeAutomationInProgressScreen.kt:146-200` (FAILED → error detail; other sub-statuses → system screen); no retry route in `RA/controller/` | step 7 branch; `01-actions.md` run automation |
| 4 | Re-runs only from low balance, no plan, suspended | Right | same screen; `TASR/.../RenewalTriggerServiceImpl.java:43-63` (FAILED may restart) | `01-actions.md` "fix it and run again" |
| 5 | RV checks no CSP, task, caller or proof; batch is one transaction | Right | `RechargeValidationServiceImpl.java:49-173` ("Authenticated caller + valid payload = confirmation") | step 7 §3 |
| 6 | Window rows: one per confirmation with start, end, CSP named, reference | Right (also stores a detection source and confirmation time) | `RechargeValidationServiceImpl.java:96-109` | `02-lifecycles.md` Measures and clocks |
| 7 | Compensation credits per confirmation, full amount, clears correction debt, dedupes by event id, refuses a settled CSP | Right | `CompensationEventProcessingServiceImpl.java:77-123` (ledger `amount = baseAmount`; `netAmount` unused) | step 8 §3 |
| 8 | Older release route confirms with no RV check | Right | `TASR/.../CommissionServiceImpl.java:79-174` | step 7 branch; ISS-03 |
| 9 | "No renewal needed" success is collectable and paid in full | Right | `RenewalOrchestrationService.java:134-171` (RENEWAL_NOT_REQUIRED kept as SUCCESS) → callback SUCCESS → collect | step 7 branch |
| 10 | Automation reads the subscriber's plan expiry and could serve as proof | **Partly**: it already **stores** it per run, with the post-run expiry and renewed / not-required flags | `RA/service/RenewalExecutionPersistenceService.java:97-130` (`extracted_data`: currentPlanExpiry, futurePlanExpiry, renewed, renewalNotRequired, balance; `customer_plan_expiry` column); `RenewalOrchestrationService.java:540-560`; TAS keeps the latest run's id, status and sub-status on the task (`RenewalCallbackServiceImpl.java:40-45`) | step 7 §5 Precedents → lead P3-L1 |
| 11 | Wiom Hub's ISP renewal history shows the claim window and payout claim field | Right | `wiom-hub/.../PlanAndBilling.tsx:297-306` (`status: item.commission_status`) | `01-actions.md` "view plan and billing"; ISS-57 |
| 12 | The ISP portal owns whether the ISP plan was renewed | Right (framing) | — | step 7 §1 |
| 13 | Install proof is the only evidence step | Partly: it is the only step that **asks** for evidence; automation runs keep an ISP-side reading (fact 10) | — | `00-core.md` §7.5 |
| 14 | The confirmation resumes a paused connection | Right | CLI:614-705 | step 8 §2 |
| 15 | Payout release and wallet are earnings' work | Right (hand-off) | — | `00-core.md` §8 |
| 16 | Nothing records which Admin claimed | Right | `RealRechargeRepository.kt:85-100` (CSP id from session only) | `01-actions.md` Admin |

Also checked: the credit's reference is stored on the Compensation ledger entry (`CompensationEventProcessingServiceImpl.java:126`,
`setRechargeEventRef`), which the folder carries (terminology "ISP renewal payout entry … with the window's reference");
the solver's implementation question on it is answered by the folder.

### Leads

**P3-L1** · Q2, Q10 | `steps/07-csp-isp-renewal.md` | §5 Precedents ("portal automation already reads the subscriber's
plan expiry from the portal and could serve as proof"); `02-lifecycles.md` Portal run | Says the run reads the expiry;
does not say each run stores the portal's reading (current and post-run expiry, renewed, renewal-not-required) or that
TAS keeps the latest run's id, status and sub-status on the task | Every completed run writes `extracted_data` with
`currentPlanExpiry`, `futurePlanExpiry`, `renewed`, `renewalNotRequired`, `balance`, and the `customer_plan_expiry`
column; the task stores `executionId`, `renewalExecutionStatus` and `renewalExecutionSubStatus` | `RA/service/RenewalExecutionPersistenceService.java:97-130`; `RA/service/RenewalOrchestrationService.java:540-590`; `OS/csp-recharge-automation-service/src/main/resources/db/migration/V1__create_renewal_execution_tables.sql:15-25`; `TASR/application/impl/RenewalCallbackServiceImpl.java:40-45` | Folder for "could serve as proof", "reads the subscriber", "plan expiry", "extracted", "reading" | **minor, precedent missed** | With the fact the recommendation is the same set (A with D now, B next, F as direction), but B's "store the portal's expiry before and after each run" is already built: Finance could class automation-collected payouts by evidence now, from stored runs joined through the task reference, and B shrinks to the collect rules for bypass and not-required runs.

P3 folder contribution: Q1, Q2, Q4, Q10 right on every load-bearing fact (the per-connection DISBURSED, the bypass,
the unchecked claim, the older route, the debt-forgiving credit).

---

## Verdict (current rubric)

| Severity | P1 | P2 | P3 | Total |
|---|---|---|---|---|
| critical | 0 | 0 | 0 | 0 |
| major | 0 | 0 | 0 | 0 |
| minor | 2 | 0 | 1 | 3 |

No critical leads and no major lead: **the round passes the rubric's lead condition** (the lint condition is the
orchestrator's to check).

Inventory and root-cause tags apply to critical and major leads; there are none under the current rubric. P3-L1 is
tagged below because it is major under the 2026-10-08 rubric.

---

## Under the 2026-10-08 rubric

Read with `git show ee14b87:skills/product/workflow-context/RUBRIC.md`. Differences that matter here: no
"precedent missed" downgrade (major = "a fact that changes the design was missing or wrong"); critical also covers
"misled the design on a fact that matters"; "out of scope" includes field-level detail; no sibling attribution
category (siblings count as out of scope).

| Lead | Current | 2026-10-08 | Why |
|---|---|---|---|
| P1-L1 advance-pay flag | minor | minor | The design survives; the start rule's owner is design-relevant, so not out of scope |
| P1-L2 negative audience windows | minor | minor | The recommendation survives; only option C's framing changes |
| P3-L1 stored portal reading | minor (precedent missed) | **major** | Without the downgrade, it changes the recommendation's phasing: evidence classes for automation collects are available now, not after B. Not field-level: it decides whether an ISP-side evidence record exists at all |

Totals under the 2026-10-08 rubric: 0 critical, 1 major, 2 minor. **The round passes under it too** (at most one
major). Diagnostic scores (2026-10-08 only): P1 Q1 3, Q2 2, Q4 3, Q10 3; P2 3, 3, 3, 3; P3 3, 2, 3, 2.

### Tags for P3-L1 (major under the 2026-10-08 rubric)

- **Inventory status: `server`.** No interface is involved: the reading is written by recharge automation's
  persistence service and the TAS callback; no screen in `_maintainer/interfaces/` shows it.
- **Root cause: `A` (known but left out).** `_maintainer/sources.md` cites
  `RA/service/RenewalExecutionPersistenceService.java:55-71; complete :97-133` (the method that writes
  `extracted_data`) and step 7 §5 records that automation reads the expiry, so the author opened the code that
  stores the reading and wrote only that it is read.
