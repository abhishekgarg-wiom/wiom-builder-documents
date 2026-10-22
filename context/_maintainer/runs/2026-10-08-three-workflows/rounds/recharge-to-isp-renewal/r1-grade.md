# recharge-to-isp-renewal · round 1 · grade

Grader: 2026-10-08. Ground truth: read-only snapshots under `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`
(paths below are relative to that root). Folder paths are relative to
`context/02-workflow-context/recharge-to-isp-renewal/`. Judged only what the folder contributed to Q1, Q2, Q4 and Q10.

Lead format: `question | file | section (or diagram) | what the folder says or lacks | what the code shows | code
location | what you searched | severity | why it does or doesn't change the design`

---

## P1 · Customer recharged early; "still shows the same days left"

**Scores:** Q1 3 · Q2 1 · Q4 3 · Q10 2

### Facts checked against code

| Solver fact | Verdict | Code |
|---|---|---|
| 1. App shows no current plan, expiry, days left; only the banner | **Partly wrong**: payment history shows each recharge's bill period, queued plans included (lead P1-L1) | see L1 |
| 2. Banner "Live" through expiry day | Not contradicted (not re-derived) | — |
| 3. Success screen 3 s after kit says charged, before server/plan | Right | `CustomerApp-KOTLIN/feature/renewal/.../ui/RenewalPaymentProcessingScreen.kt:58,74`; `RenewalPaymentViewModel.kt:228-256` polls payment status only |
| 4/5. Early recharge queues; start = latest plan end if ahead, else now | Right | `customer-java/.../service/handler/CustomerFunctions.java:586-588` (start = wgPolicy expiry); `InternetPlanProcessor.java:207-208`; expiry from `CoreCustomerService.java:2123-2131` |
| 6. App sends own advance-pay flag | Right; the flag only adds the plan price to the pending amount in the wallet policy, not the start (`CoreCustomerService.java:195-197`). Solver left it open; no design effect | — |
| 7. Plan rows, timeline move, deposit close, legacy task, payment-success text | Right in substance | `InternetPlanProcessor.java:589-640` |
| 8. Captured but lost: exception swallowed, acknowledged | Right | `CustomerFunctions.java:101-105, 263-266` |
| 9. Older app versions make no plan | Right | `CustomerFunctions.java:85-88` and the fallback's comment |
| 10. Every slice cancels and reschedules timeline from new end | Right | `InternetPlanProcessor.java:631-632, 651-667, 718-721` |
| 11. Day-15 check reads wallet-policy status, queued plans count | Right | `customer-java/.../service/processor/CustomerEventR15Processor.java:73-90` |
| 14. No duplicate check | Right: `isPaymentDuplicate` always returns false | `CustomerFunctions.java:467-482` |
| 15-18 | Hazard ids and "nothing switches internet" not contradicted by anything read | — |

### Leads

**P1-L1** | Q2, Q10 | `01-actions.md` | §Customer intro ("Outside payment history (past bill periods)…") and row "Customer app: view payment history" ("Bill periods and receipts"; differs-from-truth column: "A missing payment status shows as pending; refunded rows are hidden") | Says payment history holds *past* bill periods, so the only plan state the customer can see is the banner. Lacks that the history shows the dates each recharge bought, and that it shows dates for a payment that made no plan | The customer backend's purchase history returns one row per plan group with its start and end, queued future plans included, and the app prints "Bill period: <start> - <end>" on each row. For a renewal payment from the last 15 days with no plan row, the backend builds a projected period from the latest plan and the transaction's plan id, so a captured-but-lost payment also shows a bill period | `customer-java/src/main/java/com/wiom/service/impl/CustomerPlanHistoryService.java:109-210` (groups, `processRecentTransactions`), `:424-460` (`fetchNextPlanDurationBasedOnLatestPlan`), `:55` (15 days); `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PaymentHistoryScreen.kt:279-287`; route `core/network/.../CustomerApiService.kt:90` (`WgPolicy/GetCustomerPlanPurchaseHistory`) | Folder (not `_maintainer/`) for "payment history", "bill period", "history": only the two places quoted | major | The solver's cause 1 ("nothing shows the plan end") and Option D ("payment history shows per payment the plan dates it bought") rest on this: D already exists, and an early recharge's new dates are already on screen. Worse for the design, the same screen shows a period for a payment that made no plan, so it cannot serve as the customer's or CX's evidence that "days were added", and any reconciliation (Option C) must not trust it |

**P1-L2** | Q2 | `steps/02-customer-recharge.md` | §2 action 5 ("sends the payment-success text"), §7 ("The text of the success … messages" UNKNOWN); core §9 | Names one message, the payment-success text, and treats its content as unknown. Lacks the second message the capture sends and what both carry | Besides the per-slice SMS (`PAYMENT_SUCCESS` with amount, plan days and the slice's **start** date), the capture handler triggers the `RenewalPaymentSuccess` message workflow with `NewPlanExpiry` (queued start + plan length) and `PlanDuration`. That trigger sits after plan processing returns and does not check that a plan was made | `customer-java/src/main/java/com/wiom/service/handler/CustomerFunctions.java:236-256`; `util/WorkflowHelpers.java:44-49, 98-102`; `service/impl/InternetPlanProcessor.java:882-898` | Folder for "message", "text", "workflow", "expiry" in steps 2 and 5 and 01-actions | minor | The template wording is unknown, so the design survives, but Option A ("the payment-success text states paid till <date>") is smaller than the solver thought: the new end is already handed to the message system. The solver's inference "if it is Wiom's payment-success text, the plan rows very likely exist" holds for the SMS only |

### Scores, why

- **Q1 3:** step 2's exits, the actor, the action and the records were all right.
- **Q2 1:** one design fact wrong (P1-L1): the screen the customer may be reading does show dates, and shows them even for a lost payment.
- **Q4 3:** what a plan slice moves (timeline, deposit order, legacy task, pickup records, *recharge paid*) matches code.
- **Q10 2:** step 2's exit plus a reconciliation is still the right place; the information-flow half is partly closed already, and the history display itself is a place the folder did not offer.

---
## P2 · CSP marked a batch done, told "payout on its way", wallet empty after two days

**Scores:** Q1 1 · Q2 0 · Q4 2 · Q10 1

### Facts checked against code

| Solver fact | Verdict | Code |
|---|---|---|
| 1. Mark done: no state change; TAS returns a fixed amount per connection; "₹X commission will be transferred in some time" with a claim button | No state change and the fixed amount: right. The screen: **the "claim button" is the dialog's only exit, labelled "Recharge Now" / "Check Other Tasks"** (lead P2-L1) | `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/recharge/application/impl/TasCandidateQueryV2ServiceImpl.java:181-211` (read only, `basePayoutPerRechargePaise`) |
| 2. Claim is a separate action; success shows "Recharge Successful · You earned ₹X" | **Wrong** (lead P2-L1) | see L1 |
| 3. One failure fails the batch, "Could not release commission" | Right | `csp-rv-service/.../application/impl/RechargeValidationServiceImpl.java:164-173` (one `@Transactional` loop); app label `recharge.error.release` |
| 4. Renewal Validator checks; no CSP, task, caller or proof check | Not contradicted | `RechargeWebhookController.java:44-51` |
| 7-9. Base rate not the shown amount; full credit clears correction debt; settled CSP refused | Right | `csp-compensation-service/.../application/impl/CompensationEventProcessingServiceImpl.java:91-123` |
| 11/12. Payout claim field untouched by the manual claim; resolved tasks drop off | Not contradicted; the app reloads the list 2 s after a successful claim | `wiom-csp-app/feature/recharge/.../ui/RechargeCustomerListScreen.kt:94-104` |
| 10, 13-17 | Not contradicted by anything read | — |
| Solver's open question: "whether any history screen exists" | An `IspRechargeHistoryScreen` exists but renders hard-coded mock rows, and nothing navigates to its graph (`AppRoutes.ISP_RECHARGE_GRAPH` is registered, never navigated to). No real history: the folder's silence changes no design, so no lead | `wiom-csp-app/feature/recharge-automation/.../ui/manage/IspRechargeHistoryScreen.kt:55-100`; `app/.../navigation/AppNavGraph.kt:1357` |

### Leads

**P2-L1** | Q1, Q2, Q10 | `01-actions.md` | §CSP owner flowchart (`MD → CL → PAID`), rows "CSP app: mark ISP renewals done" ("with a claim button and the count still pending") and "CSP app: claim the ISP renewal payout" (offered "After marking done"; sees "Recharge Successful · You earned ₹X"); §Admin flowchart; `steps/07-csp-isp-renewal.md` §2 manual-flow diagram (`Note over CSPA: "Recharge Successful · You earned ₹X"`) and actions 2-3 | Two separate CSP actions: mark done (shows the money promise, records nothing), then a deliberate claim whose success screen says "Recharge Successful · You earned ₹X" | After "Did you recharge N connections?", the app shows a **non-dismissable** dialog "Great! ₹X commission will be transferred in some time." Its only button, labelled "Recharge Now" when other rows are pending or "Check Other Tasks" when none are, sends the batch claim. On success **nothing is shown**: the "Recharge Successful" popup was removed, the list reloads after 2 s and the app goes home when nothing is pending. On failure: "Something went wrong · Could not release commission. Please try again." So the promise screen is the last thing a CSP who *did* claim sees, and the claim is made by a button that does not say it claims | `wiom-csp-app/feature/recharge/src/main/java/com/wiom/csp/feature/recharge/ui/RechargeCustomerListScreen.kt:90-104` (no UI on release), `:280-297` (dialog states, comment "acknowledgement popup was removed"), `:405-480` (`CommissionSuccessDialog`: `onDismissRequest` no-op, CTA → `onClaim`); `viewmodel/RechargeViewModel.kt:132-205`; labels `app/src/main/assets/recharge_labels_v1.0_hi_en.json` (`recharge.commission.*`, `recharge.released.*` unused, `recharge.error.release`) | Folder for "claim", "Recharge Successful", "commission will be transferred", "claim button": the rows and diagram quoted; nothing says the claim CTA is the dialog's only exit or that success is silent | critical | The solver's whole P2 design rests on it: Q1 places the problem "between mark done and claim"; Q2 cause 1 ("promise before commitment … the tasks are never confirmed"); the key assumption "this CSP stopped at mark-done (their words match that screen)"; and the lead recommendation, Option A "merge mark-done and claim", which code already does in effect. In code the CSP almost certainly claimed. The live questions are different: the claim succeeded silently (then the gap is base rate, debt offset, settled refusal, push recipient and no record), or it failed as a batch; and the button that claims is labelled "Recharge Now", inviting a CSP to tap it before renewing on the portal (ISS-RECHARGE-07 exposure is already at today's level, not raised by a merge) |

### Scores, why

- **Q1 1:** right steps (7, 8) and records, but the problem was placed at a two-tap boundary that does not exist.
- **Q2 0:** misled: the first and governing cause is the folder's wrong two-step model; the other causes (batch refusal, base rate vs ₹300, debt offset, settled refusal, push roles, no trail) are right.
- **Q4 2:** what a claim moves is right; the solver's "merging moves all of it earlier and for more connections" follows from the wrong model.
- **Q10 1:** "what the CSP sees after the claim" was the right place; the folder pointed the solver at removing a step that is already gone.

---
## P3 · Technician at a pickup; the customer shows a payment screen

**Scores:** Q1 3 · Q2 3 · Q4 3 · Q10 3

### Facts checked against code

| Solver fact | Verdict | Code |
|---|---|---|
| 1. Pickup starts at the day-15 check unless the wallet-policy status reads paid; queued plans count | Right | `customer-java/src/main/java/com/wiom/service/processor/CustomerEventR15Processor.java:73-90`; scheduled from each slice's end, `service/impl/InternetPlanProcessor.java:651-657, 865-875` |
| Deactivation request labelled a customer request | Right (`USER_DEACTIVATION_REQUEST`) | `service/impl/RouterPickupService.java:159-175` |
| 3. *Recharge confirmed* while the copy reads PENDING_DEACTIVATION sends a rescue intent (stores the end first) | Right | `csp-os-yaml/services/csp-customer-access-service/.../application/impl/InboundEventProcessingServiceImpl.java:478-492` |
| 4-6. Rescue lands ACTIVE or PAUSED; custody → DEPLOYED and the open pickup task cancelled | Right as far as this workflow reaches; TAS's `DEVICE_RESCUED` subscription sits in the registered `registry-service.subscriptions` block, so the cancel is delivered | `csp-tas-service/src/main/resources/application.yml:286-288`; `csp-tas-service/.../netbox_recovery/api/InboundEventController.java:58-61` |
| 7. Legacy pickup records closed on a recharge | Right: the capture handler queues `CUSTOMER_RECHARGED_V2` once per payment | `customer-java/.../service/handler/CustomerFunctions.java:96-99`; `RouterPickupService.java:55` |
| 8. Every plan closes the deposit order | Right | `InternetPlanProcessor.java:592-598` |
| 9. Customer Recharge Validator takes the newest connection, any state | Right (`connections().get(0)`) | `csp-crv-service/.../domain/service/CustomerRechargeGuards.java:94-102` |
| 12. Success screen precedes the server | Right | see P1 |
| 2, 10, 11, 13-16 | Not contradicted by anything read | — |

### Out of scope (not leads)

- The customer backend has a cancel-device-pickup path (`RouterPickupService.CancelRouterPickupByAccountId`,
  `customer-java/.../service/impl/RouterPickupService.java:186-300`, called from `SecurityDepositController.java:143`)
  that, while the customer's plan is active, asks Connection Lifecycle OS to cancel the pending deactivation, closes the
  deposit order and the pickup ticket. It is a precedent for the solver's Option A, but it belongs to netbox-recovery,
  which the core's hand-offs table names for the pickup, and that folder carries it (`netbox-recovery/steps/05-pickup-called-off.md`).
- What the Technician's pickup task shows, the rescue gate and which pickup record the Technician works from:
  netbox-recovery, as the solver said.

### Leads

None.

### Scores, why

- **Q1 3:** steps 4, 2 and 5, the branch, the actors and the records were all right, and the netbox-recovery boundary was drawn where the code draws it.
- **Q2 3:** each break in the chain the solver listed (no plan, dropped message, wrong connection, stale copy, timing, two pickup records, nothing told to the CSP side) is in code or correctly marked unknown.
- **Q4 3:** what a rescue moves, the deposit-order loss and the reactive ISP renewal task on a PAUSED landing match code.
- **Q10 3:** the folder carried enough to place the fix upstream of the doorstep.

---

## Round summary

| Problem | Q1 | Q2 | Q4 | Q10 | Critical | Major | Minor |
|---|---|---|---|---|---|---|---|
| P1 | 3 | 1 | 3 | 2 | 0 | 1 | 1 |
| P2 | 1 | 0 | 2 | 1 | 1 | 0 | 0 |
| P3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 |
| **Total** | | | | | **1** | **1** | **1** |

- **Critical, P2-L1:** the CSP manual flow is drawn as two taps with a "Recharge Successful · You earned ₹X" screen; in
  code the money-promise dialog cannot be dismissed, its only button (labelled "Recharge Now" / "Check Other Tasks")
  sends the claim, and a successful claim shows nothing.
- **Major, P1-L1:** payment history is described as past bill periods only; it shows every recharge's bill period,
  queued plans included, and shows a projected period for a recent payment that made no plan.
- **Minor, P1-L2:** the capture also triggers a `RenewalPaymentSuccess` message carrying the new plan expiry; the SMS
  carries the slice's start date.

**Pass rule (lint condition left to the orchestrator):** **FAIL**: one critical lead (the rule allows none). The
major count (1) is within the limit.
