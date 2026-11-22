# Original implementation — draft design package

**Conditional prototype; final acceptance pending.** User-selected endpoint: Interactive prototype + guidance. Original substantive lanes were executed with equivalent-input and procedural gates marked ADAPTED. This is not strict original-package SHIP, not an APK, not app runtime evidence and not an APK-derived handoff.

Open [interactive prototype](prototype.html), [all-state board](visuals/final/index.html), [proposed Hindi](OUTPUT.md), [engineering guidance](ENGINEERING_GUIDANCE.md), [source baseline](SHIPPED_BASELINE.md), and [executed checks](evidence/check-results.json). First complete pre-repair prototype and source artifacts are preserved in first-draft/. Phone crops in evidence/ are actual local HTML renders.

## Approved brief and concept
> Synthetic case, not a verified production defect: a CSP finishes an installation and taps Complete; a slow response leaves them uncertain whether the work was recorded or another action is required. Objective: confident completion with a correct installation record.

— shared/TRIAL.md. Common code concretisation: final rating closeStep(RATING), existing Home-labelled write-then-navigation action. No original JTBD/diagnosis interview or gate freeze fabricated.

> Keep completion in the existing install task. After the CSP submits, let the task explain whether Wiom has confirmed the result, whether the result is still unknown, or whether a specific action is needed. Preserve the submission across leaving and reopening the app. Resolve uncertain results through the backend before asking the CSP to repeat an action. Repeated delivery must produce one logical completion and no duplicate downstream effects.

— shared/SELECTED_CONCEPT.md Recommendation.

## Stage record and limitations
I0 equivalent-input ADAPTED; I1 independent journey (v1 preserved, v2 narrowed to common final-rating scope); I1b independent code truth; I2 hierarchy; I3 components; I4 operator motion under skill; I5 independent spec drafts; I6 static structure; Gate L ADAPTED trial-proposal progression; I7 independent proposed Hindi (strict production copy FAIL explicitly retained); I8 static final + requested interactive simulator; measurement independent. I9 values repaired and rechecked: conditional proposal pass (W02/W04closed, W01/W03carried). I10 independent targeted QA: PASS FOR REVIEW for the conditional prototype; strict original package HOLD. Status/assembly housekeeping QA07 closed by final update. Gate V pending. I11/I12 outside user endpoint.

Original independent lane files are assembled below verbatim. No stage-owner output silently edited. Flags remain in each source section and notebook; no production capability closed by the mock.

The first executable browser pass found the exit-sheet scrim intercepting clicks. First version is preserved. Rendering repair lifts the existing sheet above its scrim; this changes no design decisions. Final local recheck passed47/47 assertions at 2026-11-21T13:32:19.567Z; see CHECKS.md. No claimed human comprehension session or server idempotency proof.

## Strict-package and visual limitations
No Android captures: baseline is source-derived. Original static render demands captured baseline, while endpoint excludes app runtime; strict VR-C7 unavailable. Existing source components/tokens retained where original UI lane gives baseline precedence over vendored DS; conflicting static icon rules flagged. Existing exit is documented by hierarchy/components but lacks a separate Journey screen-id; supplementary board illustrates it without asserting complete formal inventory. Accessible HTML body overflow prevents clipping at larger text, but current Android Column parity is not claimed and must be resolved before implementation. App documentation now routes new specs through Figma/PRD, so original I5 drafts are trial artifacts, not new app canon. Model billing usage unknown.

## Open flags
All original flags are retained in the inlined sources and MISSION_NOTEBOOK. Material blockers: backend same-attempt identity/result/replay, side-effect deduplication, authorization/freshness ordering, resolver continuity; deliberate Home resume suppression amendment; no runtime baseline or deployment proof; proposed copy not human tested/locked; visual/DS conflicts; final owner acceptance. No retry on uncertain outcomes or terminal rejection in prototype.

## Final internal review outcome
QA-05 rejection-on-reopen bug found by independent original QA, repaired in simulator result lookup, and regression tested on terminal/correctable reload. Firstdraft, root review-submitted-v1 and source-owner v1 records remain preserved. QA04formal inherited-exit inventory and strict input/lock/capture limitations remain; no actionable prototype blocker remained in the targeted final check. Final acceptance belongs to Satya.

## External-review repair checkpoint
Current51proposed labels and SC/resultslot mapping include storage-read/write and online-unsent truth. Local focused fixes and verification: EXTERNAL_REPAIRS.md (14/14targeted +47/47main). Priorfinal version preserved; root external targetedrecheck pending. Original I9/I10 reports are their timestamped reviews, not a claim they reran after this scoped repair.

---
## Source artifact: JOURNEY_MAP.md

# Journey Map — install-execution-wizard rating completion

Status: **PROPOSAL / ADAPTED input**, 21 November 2026. Applies only to the approved local prototype. Concept selection is authorized through MISSION_NOTEBOOK §5; historical concept status is superseded only for that selection. Backend capabilities and final design acceptance remain unestablished.

Revision 2: common trial scope maps the hypothetical Complete action to final `closeStep(RATING)` from existing `RateCustomerScreen`; its current Home-labelled action writes before navigation. This is a trial scope concretisation, not production owner acceptance. Happy code remains a neighbouring prerequisite only.

Sources: PERSONA_BRIEF §5 read first; MISSION_NOTEBOOK §3; DIAGNOSIS; SOLUTION_CONCEPT (Recommendation, Mechanism 1–7, Boundaries, Decisive unknowns); shared/TRIAL and CONCEPT_SOURCES. Boundary Map routes to UX skill, workflow inventory and profiles (`install-task-lifecycle`, `install-execution-wizard`) and workflow-funnel finding aid §§2–3. Inventory is September descriptive evidence, not current runtime authority; its merges are not adopted. Binding structural rules cited here are journey-agent R1–R5 and its output contract. UX skill's calm, benefit-before-ask and escape guidance is advisory; its optimistic reassurance examples cannot override the selected concept's truth requirements.

## 1. Entry points

| Entry | Trigger and destination | Authority / limitation |
|---|---|---|
| Existing Home install task | Authorized CSP opens task; continuation to `install-execution-wizard-rating` is conditional on J-RATING amendment and authorized route | Inventory's canonical task entry; J-ATTENTION to attention-agent for current Home ruling. Preserve existing ordering; no new card type. |
| Existing wizard | CSP reaches actual final action or returns from required setup → same completion decision | Prior customer, binding and on-site gates remain; intended action mapping J-ACTION. |
| Reopen or foreground | Previously captured attempt exists → same task, read-only reconciliation first | Conditional durability and authorized rediscovery requirement J-RECOVERY; never automatic mutation. |
| Existing deep link / CT push / FPN | Existing task-targeted entry resolves authorized task, then same decision | Inventory reports `/task/install/{taskId}`, INSTALL_TASK_DRILLDOWN and incoming assignment FPN, not new completion notifications. J-ATTENTION / J-ROUTES for code verification. |
| Existing help return | User returns from help → same task, refresh authorized status | J-HELP: actual help destination remains unverified. |

Bell is not admitted as a new install entry; task inventory explicitly excludes it despite the wizard profile mentioning a route-shaped bell model. Banner/CT in-app are not new completion entry mechanisms. No new notification, home overlay, queue or routine call. Existing channels remain outside this change; their route/ruling verification is not assumed complete.

## 2. Screen inventory

A screen-id here is a stable decision boundary, not a container selection. Existing Home, existing help and existing prerequisites are external boundary nodes, not newly designed screens.

| screen-id | Purpose | Merge test | Concept trace |
|---|---|---|---|
| `install-execution-wizard-rating` | CSP submits the final rating and establishes its recorded result and permitted next action. | Merge input, submission, receipt, uncertainty, rejection and authoritative result into existing RateCustomerScreen: one logical action and context, no extra completion screen. Existing Home/task detail and prior wizard stages are external boundaries. | Mechanism 1–7, candidate presentation table, reopen narrative, boundaries; final-action mapping approved for this trial. |

**J-CE-FORMAT:** selected concept has no §6 CE-id ledger. References above preserve its actual headings/numbered mechanism; they are not invented CE identifiers. All app mechanism obligations map to the same rating surface’s states and edges. Coordinator may attach a trace ledger as an adapted artifact, without rewriting concept authority.

## 3. Flow graph

- Existing running wizard → `install-execution-wizard-rating` `default`: preceding requirements satisfied and server permits rating, **forward**.
- Existing Home/task entry → same rating surface: authorized resume **forward**, only after explicit J-RATING amendment/route verification. Baseline suppression is preserved as evidence, not silently removed.
- Rating `default` → `loading`: user explicitly submits selected rating using existing final action, **forward**. Preserve rating and one operation identity before delivery; navigate only by user's deliberate escape or verified result handling.
- Rating `loading` → `receipt-pending`, `unknown`, `error`, `partial`, `success`, `blocked`: returned authoritative disposition or local transport observation, **forward**. Receipt is not success.
- Rating `unknown`, `receipt-pending`, `offline`, `stale`, `unavailable` → `loading`: supported read-only result check after authorization/connectivity permits, **forward**; no submit invocation.
- Rating `error` → `default`: server permits correction, **back**; replay remains gated by safe contract and current authorization.
- Rating `partial` / `blocked` → existing required step: authoritative requirement plus supported route, **forward**, never an automatic replay of happy code. If route missing, retain blocked disposition with help/escape.
- Rating `success` → existing Home/work: ordinary navigation, **forward**; no extra compulsory acknowledgement.
- Every rating state → existing task/work: user Back/return, **escape**; retain unresolved operation. System Back follows this same escape and must not submit, cancel or clear uncertainty.
- Every unresolved/failure/blocked state → existing permitted task help: deliberate request, **escape**; route remains J-HELP, never auto-call.
- Reopen → authorized task/operation lookup → same rating disposition, **forward**; conditional recovery contract and reopened entry amendment required.

Physical site departure is not a graph edge. Identify any still-required customer/on-site work before navigation. Navigating away is neither installation cancellation nor permission to depart.

## 4. State space

State names below are presentation contract proposals, **not new backend enums**. All rows inherit the navigation escape in §3. Server state, operation result, freshness and local delivery observation remain distinct fields. No deadline or status can be inferred from elapsed client time.

### install-execution-wizard-rating

| State / category | Cause and permitted next |
|---|---|
| `default` / ready | Existing prerequisites and role permit final rating submission → explicit submit, existing prerequisites if needed, or escape. |
| `loading` / loading | Initial read, read-only reconciliation or explicit submission in flight. Distinguish operation kind; do not keep an indefinite spinner as the only outcome → returned disposition, `unknown`, `offline`, `unavailable`, or escape. |
| `empty` / empty | Authorized task lookup returns no usable task/result → existing work, scoped help; do not create a replacement completion attempt. |
| `receipt-pending` / partial information | Backend acknowledges receipt but supplies no authoritative business result → supported read-only check, help or escape. Never success. |
| `unknown` / uncertainty | Delivery/result ambiguous, including lost response → read-only lookup/help/escape. No actionable retry without safe contract. |
| `offline` / offline | Cannot check or deliver. Preserve whether no send was possible versus already uncertain; neither implies server rejection → reconnect then authorized lookup, help where usable, escape. No background-send promise. |
| `stale` / freshness | Source explicitly STALE → preserve last known provenance; read-only refresh/help/escape. Cannot authorize replay or overwrite newer confirmed result. |
| `unavailable` / freshness | Source UNAVAILABLE or supported lookup unavailable → help/escape or later read-only check. No false rejection. |
| `error` / proven rejection | Authoritative rejection of the precise action → permitted correction or safe retry only when established, help, escape. Terminal rejection has no retry. |
| `blocked` / blocked | Expired authorization, reassignment, cancellation, unknown schema, unverified route or unmet mandatory prerequisite → latest permitted disposition, supported prerequisite/auth recovery or help/escape. No other assignee's data. |
| `partial` / partial completion | Authoritative rating action recorded but a separate required step remains → supported prerequisite route, or blocked-with-help if absent. Never whole-task success. |
| `success` / success | Authoritative result confirms this rating recorded; broader task completion is claimed only if separately attested by its owner → ordinary existing work navigation. No compulsory extra acknowledgement. Does not imply customer confirmation, working access, activation or credited payout. |

Partial downstream side-effect failure is **not an invented actionable state**: if source cannot express it, retain unresolved disposition and J-RESULT; owning systems reconcile. Do not replay installation to fix payout, plan, binding, refund or messages.

## 5. Exits & escapes

Every applicable state has ordinary navigation escape; all nonterminal states additionally retain permitted help or read-only recovery. Success navigation does not assert operational closure of any other system. Abandoning the screen retains uncertainty; cancelling the actual installation is a separate governed action and is never attached to Back. Existing service help remains reachable when internet does not work even if task completion is recorded.

Navigation escape is not a resolution terminal. **J-RESOLVER (feasibility blocker):** mechanism 7 requires the owning resolver and authorized recovery access after closure/reassignment before prolonged unresolved cases have an honest terminal. This is an explicit conditional concept dependency, not a contradiction in the selected mechanism. Do not mark this gap solved by the existence of a help link. Prototype illustrates the boundary; production build remains blocked on the authority contract.

## 6. Edge cases & recovery

- Interrupted/killed/reopened: recover same task and operation identity before deciding whether any write is legal. No local timestamp can establish acceptance.
- Repeated tap/device delivery: remain on same logical attempt; backend deduplication must cover downstream side effects, not only UI controls.
- Timeout: not rejection. A status check must never enter happy-code validation or consume its attempts. Do not retain sensitive happy-code values as the recovery identity.
- Cancellation/reassignment/permission loss: withdraw stale writes immediately upon authoritative observation; preserve only authorized unresolved-result access. Late success requires server version/order resolution.
- Out-of-order/stale result: never erase a newer confirmed result or manufacture a replacement operation. Version/freshness arbitration belongs to server contract.
- Required rating/customer/on-site work: do not announce full completion or departure permission; if reopening cannot reach rating, expose blocked disposition and help rather than restarting previous steps.
- No new fee, refund, first-plan, binding, payout or customer-message mutation may be caused by checking/reopening. Financial uncertainties require an existing human/help escape, not a repayment or duplicate-install action.

## 7. Renderer notes

Task eligibility, authoritative outcomes, remaining steps, legal actions, role scoping, freshness and next business destination must be schema-driven. Local input capture, transport observation, navigation and durable identity are presentation/plumbing candidates; **J-CLIENT-LOGIC** requires architecture review of every persisted attempt/resume mapping and any client-derived decision.

Baseline HEAD is 1f4e642c386470c9febd0cb378f1312c0f473739. `docs/CLAUDE.md`, opening “What This App Is” and Non-Negotiable Rules, supplies renderer authority: schema and data own next business actions; no client-side business computation. The former android-rendering skill tree was removed according to that document, so J-NO-SCHEMA-DOC is closed; missing historical path is not missing doctrine. Actual proposed recovery schema support remains unverified.

Targeted evidence: `InstallationViewModelNew.kt:3282` separately invokes RATING; OTP_VERIFIED at 3219 is a neighbour. `InstallDrilldownBody.kt:99–105` has a RATING_PENDING handler, but `InstallDrilldownContent.kt:181–192` explicitly withholds its reopened entry and primary rendering is gated at 333/365. A handler alone is not a reachable action. Restoring authorized access to unresolved/final rating is an explicit scoped amendment proposal requiring workflow/renderer owner acceptance before production; it is simulated only in this trial. Parent code-truth pass validates complete chain. No backend interface, runtime or device outcome verified.

## 8. Hand-off notes

- `install-execution-wizard-rating` answers PERSONA §5 uncertain recording through receipt/unknown/result distinction; repeated manual work through preserved rating and identity; wrong site departure through remaining-step continuity; losing recovery through authorized rediscovery. Hierarchy places these meanings and carries exact state names; copy lane proposes Hindi. No layout prescribed here.
- Final rating is the sole changed decision. Happy code/customer confirmation and earlier wizard stages remain prerequisites/neighbours, never auto-replayed for reconciliation. Do not imply reopened rating is shipped.
- Admin permissions stay server-owned, emotional detail provisional. Technician behavior is outside this CSP proposal.
- Attention/comms: no new outbound completion messages. Existing urgent service attention retains its priority.

## 9. Open flags

| Flag | Owner / closing evidence |
|---|---|
| J-ACTION — trial resolved | Coordinator common scope identifies final RATING command. Production owner acceptance and authoritative completion wording remain pending. |
| J-CE-FORMAT | Operator: retain adapted concept-heading trace, without invented confirmed CE ledger. |
| J-ATTENTION / J-ROUTES | Attention + code-truth: rule and verify existing Home/CT/FPN/deep-link entries; no new interruption approved. |
| J-RESULT / J-RECOVERY | Platform/task/visibility: result taxonomy, durable identity, safe replay, freshness, side-effect deduplication and retrieval across closure/devices. |
| J-RATING | Workflow/code-truth: verify running and reopened rating path; no route capability assumed. |
| J-HELP | Task owner: actual scoped help route and availability, including money failure and offline conditions. |
| J-RESOLVER | Task/resolution owner: establish terminal authority and continuity required by conditional mechanism 7. Feasibility blocker, no fictional resolution promise. No concept contradiction established. |
| J-CLIENT-LOGIC | Architecture/code-truth: actual schema/resume/persistence capability; renderer doctrine found in docs/CLAUDE.md. |
| J-SOURCE-CONFLICT | Code-truth: September inventory's RATING_PENDING resume claim versus selected October workflow's missing reopened action; current code takes evidentiary precedence once fully checked. |

No production-ready verdict follows from this map. These gaps remain visible in the prototype and engineering handoff.



---
## Source artifact: SHIPPED_BASELINE.md

# Shipped Baseline — final installation rating

Evidence class: **CODE-DERIVED / CODE ONLY**. Read-only baseline `master` @ `1f4e642c386470c9febd0cb378f1312c0f473739`, commit 18 November 2026 18:30:54 +05:30; inspected 21 November 2026. This is the supplied baseline, not proof of the deployed build. Every abbreviated citation below resolves through the source index and is at this SHA. No network, app execution, APK or screenshots.

## install-execution-wizard-rating — RateCustomerScreen, F:1276

Renderer selection: running wizard OTP success navigates to Rating (N:648–654); Rating route invokes this composable (N:658–678). No feature flag in this route. Captured build value: N/A, not run. `completed_step=7` maps to s33 (V:1197), but Home suppresses the RATING_PENDING primary action (C:191–217).

Frame: full-screen flat Column with bgScreen; light header, body weighted to fill remaining space, bottom CTA (F:1283–1339). Body horizontal gutter `lg=16dp`; vertical arrangement `md=12dp` with an additional md spacer between explanation and stars (F:1295–1316; K:430–432). No card container is present in this function.

| # | Element | Component / citation | Title key | Visibility / contents |
|---|---|---|---|---|
| 1 | Close and Help | LightTopBarWithTitle T:42–98 | Inline bilingual Close / Help | Close 48dp box with 24dp icon; Help 48dp box; system Back invokes same close handler |
| 2 | Heading | Text inside header T:102–117; F:1287–1290 | Inline `WiomLabels.pick`, no named key | “अब आप भी अपना अनुभव रेट करें”; headingLg |
| 3 | Scale explanation | Text F:1302–1309 | Inline pick | “5 यानी अच्छा, 1 यानी बुरा”; bodyLg / textSecondary |
| 4 | Five stars | Row + StarOption F:1313–1324,1343–1364 | None | 1–5; 64dp tap boxes, 56dp icons; selected through local rating, warning tint versus strokeSecondary |
| 5 | Conditional bottom bar | AnimatedVisibility + WizardCtaBar F:1327–1337 | Inline pick | Appears with fadeIn only after rating > 0 |

Bottom bar: one full-width Primary Standard WiomButton, “होम पेज पर जाएँ”, calls updateRating then submitRating before navigation (F:1329–1335; W:77–85). Standard height 52dp (W:104; K:523). WizardCtaBar applies navigation insets and lg/md/lg/xl padding, values 16/12/16/16dp (B:31–42; K:430–432). It passes neither loading nor enabled override; defaults are loading=false, enabled=true (W:83–85). Current function has no dedicated receipt/uncertainty/result region (F:1276–1340).

Captures: **none — CD-NO-CAPTURE**. No visual-parity, accessibility, layout-fit or live behavior verdict.

## Existing exit sheet — ExitDialog, E:41

CODE ONLY at same SHA. X/system Back sets showExitDialog, RenderDialogs opens ExitDialog (N:677,688–705; T:48). ModalBottomSheet, fully expanded, dialogBg and dialog top corners; xxl gutters, xl spacing (E:45–57).

| # | Element | Component / citation | Key / content |
|---|---|---|---|
| 1 | Warning | Box + WarningAmber E:59–71 | 56dp circle / 28dp icon |
| 2 | Heading and body | centered Text E:74–89 | exit_dialog.title, exit_dialog.body |
| 3 | Stay | full-width Primary WiomButton E:99–104 | exit_dialog.stay; dismisses sheet |
| 4 | Exit | full-width Tertiary WiomButton E:106–111 | exit_dialog.confirm; invokes exitSetup and pops wizard |

Exit persists current route and releases router config resources (V:1201–1213); this is route continuity, not demonstrated durable rating-command continuity. No new sheet is established by the proposal baseline. Help launches an external phone dialer (D:27–39), whose UI is outside this app baseline. Captures: none, CD-NO-CAPTURE.

## Source index

- `F` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/FinalStepScreens.kt`
- `V` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/viewmodel/InstallationViewModelNew.kt`
- `N` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/navigation/InstallationNavGraph.kt`
- `R` = `APP_BASELINE/core/data/src/main/java/com/wiom/csp/core/data/repository/RealInstallationRepository.kt`
- `A` = `APP_BASELINE/core/network/src/main/java/com/wiom/csp/core/network/service/InstallationApiService.kt`
- `H` = `APP_BASELINE/feature/home/src/main/java/com/wiom/csp/feature/home/ui/InstallDrilldownBody.kt`
- `C` = `APP_BASELINE/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallDrilldownContent.kt`
- `T` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/LightTopBar.kt`
- `B` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/WizardCtaBar.kt`
- `E` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/ExitDialog.kt`
- `D` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/util/TrustlineDialer.kt`
- `W` = `APP_BASELINE/core/common/src/main/java/com/wiom/csp/core/common/composables/WiomButton.kt`
- `K` = `APP_BASELINE/core/common/src/main/java/com/wiom/csp/core/common/theme/WiomTokens.kt`



---
## Source artifact: SCREEN_HIERARCHY.md

# Screen Hierarchy — install-execution-wizard rating completion

Status: PROPOSAL / ADAPTED; 21 November 2026. Interactive prototype + guidance only. Concept selection is authorized by MISSION_NOTEBOOK §5; specs, copy and final acceptance are not locked. One changed screen, final closeStep(RATING). This document specifies English intent, never product strings or component choices.

## Authority and evidence

Read hierarchy-agent in the supplied original package verbatim; MISSION_NOTEBOOK §3, PERSONA_BRIEF §5, DIAGNOSIS, SOLUTION_CONCEPT, JOURNEY_MAP revision 2, SHIPPED_BASELINE, CODE_TRUTH_REPORT and shared/TRIAL. Boundary Map was read as an index; routed sources are wiom-design-ux SKILL.md (principles 4, 6, 9–12 and Character Limits), design-rules.md and writing-playbook.md. Binding ordering constraints are hierarchy-agent R1–R8. UX skill prose is advisory; illustrative optimistic reassurance never licenses an unsupported claim. Customer-app doctrine is not applicable to this CSP surface.

Baseline is CODE ONLY at 1f4e642c386470c9febd0cb378f1312c0f473739. No screenshot, deployed-build parity, runtime or measured fold fit is claimed. Flat rating structure remains; no new app-wide attention surface. All uncertain-result protocol and reopened access are conditional proposals, not current capabilities.

## Shared ordering contract

Existing order is preserved: Close/Help → rating heading → scale explanation → five-star rating → conditional bottom action. New benefit, result and remaining-step slots are inserted without reordering those baseline sections. The heading retains its rating purpose; it is not replaced by a generic completion heading. The scale explanation and star row remain recognizable, including after submission, with the existing selected value where authorized and available. A missing authorized rating value is not fabricated. Input is editable only when authoritative eligibility permits it; otherwise its role is retained context.

All slots target above-fold in a 360×720 review frame. This is a budget to verify, not a capture: preserve header, scale and stars; restrict each inserted meaning to one concise microcopy unit, and avoid developer details or an additional result page. Do not silently shrink, restack or remove baseline content to fit. H-FOLD requires downstream rendered Hindi and large-text review. Optional engineering provenance stays outside the product screen.

There is at most one primary-action location. Its meaning varies by permitted state and it is absent when there is no permitted operation. Header Help remains the sole help location; do not duplicate it beside the primary. Close/system Back preserves the existing exit confirmation boundary; no direct silent exit is introduced. H-OVERLOADED carries the literal max-two-actions conflict with baseline Close + Help + primary rather than hiding that conflict.

## install-execution-wizard-rating (state: default)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Provide the benefit of giving the customer-experience rating and establish the final action will record it | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | No result claim before submission | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Only identify authoritative remaining on-site requirements, if present | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Explicitly submit selected rating once; visible only after valid selection and eligibility | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: loading)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Preserve the selected rating and explain what the user is waiting to establish | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Distinguish local submission in flight from a read-only result lookup; neither establishes server receipt | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Retain any known required on-site work; navigating away does not authorize departure | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | No additional primary action while the current operation is in flight; ordinary header escape remains | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: empty)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain that the authorized task or result cannot currently be found without inventing another attempt | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Absence of a lookup result does not prove completion or rejection | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Do not infer that requirements vanished with an empty lookup | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Return to existing work through established navigation; never create a replacement attempt | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: receipt-pending)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain that obtaining the result avoids repeating the same work | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Server receipt exists; business outcome is not yet confirmed | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Keep separately required work visible without implying site departure | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Read-only result check only if supported and currently available; no write retry | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: unknown)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain the value of recovering the existing result before repeating work | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Submission outcome remains unknown, including after lost response | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Keep known customer/on-site requirements visible; navigation is not clearance to leave | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Supported authorized read-only result check; no mutation retry | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: offline)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Retain the selected work where available and explain checking can resume when connectivity permits | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Distinguish known no-send from an already uncertain delivery; offline is not server rejection | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Keep known remaining requirements; no background-send or completion promise | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Read-only result check only when connectivity and authorization permit; otherwise absent | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: stale)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Help the CSP recognize that current confirmation is still needed | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Identify source-declared stale information; preserve newer confirmed results and last-known provenance | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Only show authorized known requirements; do not derive completion or replay permission from stale data | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Supported read-only refresh; no resubmit | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: unavailable)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Keep the unresolved work identifiable without making a resolution promise | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Current result source is unavailable; do not call the action rejected | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Retain known requirements and the distinction between screen navigation and site departure | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Later supported read-only check when available; otherwise absent and retain existing help/escape | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: error)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain the verified problem without blame and preserve reusable entered work where permitted | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Specific authoritative rejection of this action; distinguish correctable from terminal | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Show any required prerequisite before a permitted correction | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | One authorized correction or proven safe replay action; terminal rejection has no retry | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: blocked)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Explain the authorized limitation without revealing another assignee’s data | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Show current permitted disposition for reassignment, cancellation, permission loss, missing route or unknown schema | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Name an authoritative missing prerequisite only if permitted; no client inference | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | One supported prerequisite or authorization recovery route if supplied; otherwise absent with existing help/escape | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: partial)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Make the recorded action useful by showing exactly what still needs doing | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Only the rating action is confirmed recorded; whole task completion is not established | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Identify the separate required step before its action; missing route yields blocked disposition | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Use the existing supported required-step route; no replay of happy-code or rating | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## install-execution-wizard-rating (state: success)

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.close | secondary-action | Existing Close and equivalent system Back enter preserved exit confirmation | above-fold | always |
| 2 | install-execution-wizard-rating.help | help | Existing user-initiated dialer access; no promise of case assignment or resolution | above-fold | always |
| 3 | install-execution-wizard-rating.headline | headline | Preserve existing customer-experience rating purpose | above-fold | always |
| 4 | install-execution-wizard-rating.scale | support | Preserve explanation of the existing five-point rating direction | above-fold | always |
| 5 | install-execution-wizard-rating.benefit | benefit | Allow ordinary continuation after a trustworthy action result | above-fold | always |
| 6 | install-execution-wizard-rating.rating | input | Preserve five-star row and authorized selected value; editable only when permitted | above-fold | always |
| 7 | install-execution-wizard-rating.result | status | Confirm only this rating recorded; task completion only when separately attested | above-fold | always except default has no result claim |
| 8 | install-execution-wizard-rating.remaining | support | Show any separately attested requirements; never infer access, activation, payout, customer confirmation or site departure | above-fold | when applicable; never hidden behind help |
| 9 | install-execution-wizard-rating.primary | primary-action | Ordinary existing work navigation; not a compulsory acknowledgement or another submission | above-fold | only when permitted as specified |

Ordering rationale: baseline heading, scale, stars and bottom action keep their order (R8). Benefit precedes input (R4; UX principle 9); result and remaining requirements precede the action to answer uncertain recording and wrong-site-departure fears in PERSONA §5 and Journey §8. F-pattern prioritizes recognition at the top, while the compact result stays adjacent to the existing selected work; no second action region is added.

## Existing exit boundary — preserved, not a new screen-id

H-EXIT-ID: Journey §3 escape must explicitly retain the baseline ExitDialog and assign its inventory treatment. Hierarchy does not create an immutable screen-id. The following subordinate slots belong to the existing rating exit boundary and apply whenever Close/system Back opens it, from every state above. No new screen or new decision is introduced.

| # | slot-id | role | intent (NOT copy) | priority | disclosure |
|---|---|---|---|---|---|
| 1 | install-execution-wizard-rating.exit-warning | status | Preserve existing caution before leaving the wizard | above-fold | on-demand |
| 2 | install-execution-wizard-rating.exit-heading | headline | Preserve exit decision context | above-fold | on-demand |
| 3 | install-execution-wizard-rating.exit-body | support | Explain screen exit and any known required work; no implied cancellation, confirmed completion or permission to leave site | above-fold | on-demand |
| 4 | install-execution-wizard-rating.exit-stay | primary-action | Dismiss exit boundary and retain current rating disposition | above-fold | on-demand |
| 5 | install-execution-wizard-rating.exit-confirm | secondary-action | Existing deliberate navigation exit; proposed unresolved-operation continuity remains a backend/persistence dependency | above-fold | on-demand |

Ordering rationale: preserve warning → heading/body → stay → exit exactly as baseline. Two actions only within the exit boundary; parent actions are not simultaneously interactive. The support slot answers wrong departure and lost-recovery fears before the navigation decision. Existing route persistence is not proof of durable command recovery.

## Shipped departures (screens that already ship)

| shipped section (SHIPPED_BASELINE row) | kept / moved / removed | where the new slots sit | ruling or H-SHIPPED-DEPARTURE |
|---|---|---|---|
| Rating 1 Close and Help | kept | Existing header; no duplicate help | H-OVERLOADED: baseline action-count conflict |
| Rating 2 Heading | kept | Existing header, rating intent retained | None |
| Rating 3 Scale explanation | kept | Before benefit insertion and stars | None |
| Rating 4 Five stars | kept | After inserted benefit, before result/remaining | None; read-only presentation after submit is proposed behavior |
| Rating 5 Conditional bottom bar | kept | Existing last action location, after result/remaining | State-specific legal action proposal; no baseline structural departure |
| Exit 1 Warning | kept | First within existing exit boundary | None |
| Exit 2 Heading and body | kept | After warning, before both actions | Proposed body meaning needs copy review |
| Exit 3 Stay | kept | First exit action | None |
| Exit 4 Exit | kept | Last exit action | None; operation persistence remains conditional |

No baseline section moved, merged, removed or restacked. Additions are benefit before rating, result and applicable remaining requirements after rating. No approval to redraw the flat baseline as grouped containers follows from these slots.

## Hand-off notes

- headline: existing rating purpose; UX screen-header envelope 40–50 characters. Do not substitute new completion copy merely to fit.
- scale, benefit, result and remaining: each is microcopy, max 50 characters under UX Character Limits. A state needing more truth than fits triggers H-FOLD/copy revision, not omitted uncertainty or requirements. Default result has no visible claim.
- rating: preserve existing scale and selection mechanics; no new text input or feedback survey. PERSONA fear of repeated work is answered by retained authorized value; actual persistence requires J-RECOVERY.
- primary, close, help, exit-stay and exit-confirm: short action 2–3 words, descriptive 4–5 words maximum; exact values belong to copy-agent. Primary must name actual next operation, especially submission versus read-only check versus navigation.
- exit-heading: dialog title 30–40 characters; exit-body: 80–100 characters. These envelopes are source guidance, not a fabricated current label-key lock.
- uncertain recording is owned by result; repeated work by rating + benefit; wrong site departure by remaining + exit-body; lost recovery by result + exit-body, with no unsupported persistence assurance. PERSONA §7 capabilities were not supplied: Hindi literacy and large-text needs require review, not invented research.
- UI-elements chooses existing components and token mappings; copy-agent supplies proposed Hindi and semantics without modifying slot order. Journey owns screen ids/routes; server owns legal next action. No payment or money input exists here, so a new money trust-signal is not applicable; do not add payout guarantees.

## Open flags

| Flag | Owner / closing evidence |
|---|---|
| H-OVERLOADED | Journey/decider: literal R3 max-two-actions and design-rules CTAs conflict with preserved Close + Help + primary. Keep baseline pending ruling; do not silently drop an escape or help, or call this fully compliant. |
| H-EXIT-ID | Journey: explicitly inventory inherited exit boundary and its all-state escape behavior; no new screen-id invented here. |
| H-FOLD | UI/render/copy: verify all proposed state meanings at 360×720 with actual Hindi and enlarged text; source-only baseline cannot prove fit or parity. Escalate a needed baseline move under H-SHIPPED-DEPARTURE. |
| H-ERROR-PATTERN | Decider: design-rules Error & No-Internet Pages and Empty States describe full-page illustrations; single retained rating surface and R8 prohibit introducing those replacements unilaterally. This proposal follows selected concept and preservation scope; discrepancy remains explicit. |
| H-PERSONA | Research/operator: no capability §7 supplied; no validated comprehension or literacy claims. |
| H-CONTRACT | Platform/workflow: carry J-RESULT, J-RECOVERY, J-RATING, J-RESOLVER and code-truth CD-SERVER/CD-REOPEN; no hierarchy can prove safe replay, durable continuity, terminal resolution or reopened eligibility. |

## Verification and accounting

Checked all 12 Journey §4 state names, stable slot ids, one primary location, baseline row completeness and named fear owners. Read app docs/CLAUDE.md: renderer ownership/no client business inference applies to this proposal. Rules 1–12 and pre-build, post-build, post-edit test, regression and APK gates are N/A because this lane writes documentation only and changes no app code. No build, device, network, screenshots or live milestones run. Final visual/behavior acceptance remains pending.

Accounting: targeted source read plus one documentation write and structural check; no human questions or external/environment waits. Tool-visible source output was approximately 50k tokens including duplicated concatenation and truncated material; this is output-volume accounting, not billing or a claim that truncated text was fully read. First completed artifact and validation timestamps are reported to operator from filesystem/tool output.



---
## Source artifact: COMPONENT_SPEC.md

# Component Spec — install-execution-wizard rating completion

Status: PROPOSAL / ADAPTED · 21 November 2026. Interactive prototype + guidance only. No final lock, app modification or build. Notebook §3 and shared/TRIAL govern scope. Supplied concept selection is accepted under notebook §5; production contracts remain unverified.

## Sources and precedence

Read original ui-elements-agent and Boundary Map verbatim; current hierarchy, journey, baseline, code truth, persona, diagnosis, concept and notebook supplied by operator. Baseline source index F/T/B/E/W/K in SHIPPED_BASELINE.md is incorporated by reference at SHA `1f4e642c386470c9febd0cb378f1312c0f473739`. Inspected complete F:1276–1365, E:41–115, T:42–120 and W:77 onward; no captures exist. Evidence is CODE ONLY, not deployed parity. Source prefix below uses that index, not a second source version.

Vendored DS foundations, Compose layout rules, CTA and bottom-sheet skills consulted under `02-implementation-design-agent/skills/wiom-design-system/skills/` at library revision `f745f15917336f63b041d5d383319f42d10ec629`. Shipped realization wins over DS for this existing screen under ui-elements Doctrine and R9. No new status card, banner, badge or full-page error replacement is introduced. Added text reuses the existing flat body Text treatment; it is new content in a shipped section, not a new component type. DS skills are conflict checks, not authority to replace the baseline.

## Containers

| Surface | Decision and source |
|---|---|
| install-execution-wizard-rating, all 12 states | Existing full-screen flat Column F:1283–1339, bgScreen; preserve shipped container under Doctrine/R9. Journey identifies one final-rating decision and in-place result recovery. No toast can carry persistent uncertain/confirmed result. No new modal or success page. |
| Existing exit boundary, all 12 parent states | Existing fully expanded ModalBottomSheet E:45–57, drawn above current rating screen. Preserve shipped container under Doctrine/R9; H-EXIT-ID remains Journey inventory flag, not a new screen id. CTA skill §6 bottom-sheet dominant + soft-dismiss pairing supports stacked Primary then Tertiary. Underlying screen is inert while open. |
| Help | Existing dialer boundary T:86–89; outside app surface specification. No new help container. |

## install-execution-wizard-rating (states: default, loading, empty, receipt-pending, unknown, offline, stale, unavailable, error, blocked, partial, success)

Every row below is instantiated exactly once in order in every named state. Visibility/interaction matrix below refines rows, never reorders them. Full slot prefix is `install-execution-wizard-rating.`.

| slot-id | component / shipped source | variant / props | tokens | notes |
|---|---|---|---|---|
| install-execution-wizard-rating.close | LightTopBarWithTitle T:42–78 | Existing close icon and system Back handler | WiomSpacing.xs; WiomColors.textPrimary | Preserve source asset/target; U-SHIPPED-VS-DS. Opens existing exit sheet. |
| install-execution-wizard-rating.help | LightTopBarWithTitle T:82–98 | showHelp=true; existing dialer callback | WiomTextStyle.labelMd; WiomColors.brandPrimary | Existing target, no second help slot. |
| install-execution-wizard-rating.headline | LightTopBarWithTitle Text T:102–117 | Existing rating-purpose title | WiomTextStyle.headingLg; WiomColors.textPrimary; WiomSpacing.lg/sm | Remains in header, not moved into body/result. |
| install-execution-wizard-rating.scale | RateCustomerScreen Text F:1302–1309 | Existing flat explanatory Text | WiomTextStyle.bodyLg; WiomColors.textSecondary | Retain five-point meaning. |
| install-execution-wizard-rating.benefit | Existing body Text treatment F:1302–1309 reused in same Column | New content, existing shipped home; wrapping text, no surface | WiomTextStyle.bodyLg; WiomColors.textSecondary | One concise meaning; no decorative icon or card. |
| install-execution-wizard-rating.rating | Row + StarOption F:1313–1324,1343–1364 | Existing five stars; selection retained only when authorized; interaction gated below | WiomColors.stateWarning / WiomColors.strokeSecondary | Source sizes/assets preserved as baseline exceptions, not invented tokens. Read-only is proposal interaction gating; do not dim retained evidence or replace row with score pill. |
| install-execution-wizard-rating.result | Existing body Text treatment F:1302–1309 reused in same Column | New content, existing shipped home; ordinary wrapping text | WiomTextStyle.bodyLg; WiomColors.textSecondary | Same neutral text treatment in every state, including success/error. Meaning comes from copy, not green/red fill or a new icon. No default claim. |
| install-execution-wizard-rating.remaining | Existing body Text treatment F:1302–1309 reused in same Column | New content, existing shipped home; ordinary wrapping text | WiomTextStyle.bodyLg; WiomColors.textSecondary | Only applicable authorized requirements; cannot be hidden behind Help. |
| install-execution-wizard-rating.primary | AnimatedVisibility + WizardCtaBar + WiomButton F:1327–1337; B:31–42; W:77–104,158–172 | Primary, Standard, fillMaxWidth; no icons; enabled when visible and permitted; loading=false because loading state has no action | WiomColors.brandPrimary/textOnBrand; WiomTextStyle.cta; WiomRadius.cta; WiomComponent.ctaHeight; WiomSpacing.lg/md/xl | Preserve bottom location. Change operation by authoritative state; no implicit write on navigation. |

### State and visibility matrix

Close, Help, headline, scale and benefit stay visible in all states. Stars stay visible in all states; if selected value is unavailable or unauthorized, show no fabricated selection. Retained authorized value is context, not evidence of server receipt. Remaining is visible exactly when an authorized requirement exists, except partial requires that meaning explicitly. Missing action or unknown eligibility means **absent**, not a disabled fake retry. Hidden rows consume no text height or gap. Header escape remains available during loading.

| State | rating interaction | result row | primary operation / visibility |
|---|---|---|---|
| default | Editable only when eligible, not already submitted | Absent | Submit once, only valid selected rating + eligibility; otherwise absent |
| loading | Read-only | Visible; distinguish submission in flight from read-only lookup | Absent |
| empty | Read-only | Visible; missing result is not rejection/success | Existing work navigation if available |
| receipt-pending | Read-only | Visible; receipt only | Read-only check iff supported/available/authorized |
| unknown | Read-only | Visible; outcome unknown | Read-only check iff supported/available/authorized; no mutation retry |
| offline | Read-only while disposition unresolved | Visible; distinguish known no-send from uncertain send | Absent until connectivity and authorized read-only check permit it |
| stale | Read-only | Visible; stale provenance without downgrading newer confirmation | Supported authorized read-only refresh |
| unavailable | Read-only | Visible; source unavailable | Absent until supported read-only check is available |
| error | Editable only if an authoritative correction specifically permits rating edit | Visible; authoritative rejection only | One authorized correction or proven safe replay; terminal rejection has no retry |
| blocked | Read-only | Visible; permitted scoped limitation | Supported authorized prerequisite/recovery route, otherwise absent |
| partial | Read-only | Visible; rating recorded only | Existing supported required-step route; missing route yields blocked |
| success | Read-only | Visible; rating recorded, other outcomes only independently attested | Existing work navigation, not resubmit/compulsory acknowledgement |

Read-only star appearance is the shipped row with tap handling suppressed, not a new visual disabled variant. Prototype must label simulation outside the product frame. A loading transition removes the action immediately; repeated activation must not create a second logical attempt. Component mapping does not establish backend idempotency or durable recovery.

### Layout

Retain full-width header, weighted body Column and bottom WizardCtaBar. Body owns horizontal WiomSpacing.lg and inter-child WiomSpacing.md. Retain original additional WiomSpacing.md spacer before stars; insert benefit before that spacer, keeping scale and star order. Result and remaining follow stars at the same parent-owned md rhythm. No nested gutter, fixed-height text, borders, shadows or extra surface padding on added rows. Bottom bar keeps navigation insets and lg/md/lg/xl padding from B:31–42. Header retains T's own xs chrome padding and lg/sm title padding. Text wraps intrinsically; do not shrink text or remove baseline elements to force fit. H-FOLD remains a rendered Hindi and enlarged-text check. This is a placement specification, not measured fit.

## Existing exit boundary (all parent states)

| slot-id | component / shipped source | variant / props | tokens | notes |
|---|---|---|---|---|
| install-execution-wizard-rating.exit-warning | Existing Box + WarningAmber E:59–71 | Existing warning circle and asset | WiomColors.bgWarningLegacy; WiomColors.stateWarning | Preserve; raw source dimensions remain baseline exception |
| install-execution-wizard-rating.exit-heading | Text E:74–82 | Centered, wrapping | WiomTextStyle.headingLg; WiomColors.textPrimary | Existing title purpose |
| install-execution-wizard-rating.exit-body | Text E:83–89 | Centered, wrapping | WiomTextStyle.body; WiomColors.textSecondary | New meaning cannot promise durable recovery/site clearance |
| install-execution-wizard-rating.exit-stay | WiomButton E:99–104 | Primary Standard full-width | WiomColors.brandPrimary/textOnBrand; WiomTextStyle.cta; WiomRadius.cta; WiomComponent.ctaHeight | Dismiss, restore same disposition |
| install-execution-wizard-rating.exit-confirm | WiomButton E:106–111 | Tertiary Standard full-width, stacked below Stay | WiomColors.brandPrimary; WiomTextStyle.cta; WiomRadius.cta; WiomComponent.ctaHeight | Existing explicit navigation exit |

Sheet keeps WiomColors.dialogBg, WiomRadius.dialog top corners, WiomSpacing.xxl gutters/bottom, xl outer gaps, sm heading/body gap, xs spacer, md button gap. Source already owns modal scrim/handle through ModalBottomSheet defaults; do not invent replacements. All text remains content-height. No extra destructive CTA.

## GAPs

- GAP-SOURCE-SIZES → ds-steward: shipped StarOption and exit warning use literal dimensions/assets without named token coverage in their source; nearest foundation icon sizes are not permission to substitute. Preserve source baseline for prototype, flag as unresolved DS migration. No new component GAP is required: all new meanings fit the existing flat body Text home.
- GAP-COPY-LIMIT → spec-author/copy: shipped Text and WiomButton expose no hard character-count enforcement. Do not invent a component hard maximum. Carry hierarchy's review envelopes below and verify rendered Hindi. A copy overflow triggers review, not truncation of uncertainty/required work.

## Hand-off notes

| Slots (full rating prefix above) | Surface type | Hard component limit / inherited review envelope |
|---|---|---|
| headline | Header Text | No component hard count; hierarchy 40–50 characters |
| scale, benefit, result, remaining | Flat body Text | No component hard count; hierarchy max 50 characters each |
| close, help, primary, exit-stay, exit-confirm | Existing action/icon accessibility label | No component hard count; hierarchy 2–3 words, descriptive 4–5 maximum |
| rating | Existing five-star control | Five positions; no new text input or component copy |
| exit-warning | Existing decorative warning icon | No visible string |
| exit-heading | Sheet Text | No component hard count; hierarchy 30–40 characters |
| exit-body | Sheet Text | No component hard count; hierarchy 80–100 characters |

These are declared limits, with the hard-limit absence explicit; spec-author must not promote review envelopes into a locked measured component fact. Copy values remain copy-agent's ownership. Renderer consumes original source token values via SHIPPED_BASELINE's index; it must not replace source stars with Unicode glyphs or invent icon approximations. Build integration remains future work; app/schema ownership in docs/CLAUDE.md applies.

## Open flags

- U-SHIPPED-VS-DS → ds-steward: baseline uses Icons.Filled, source literals for star/warning size, legacy color namespaces, headingLg exit title and xxl sheet gutters, versus vendored foundations/Compose icon, token and bottomsheet conventions. Preserve all under baseline-first rule. W uses min-height token while generic Compose guidance prefers intrinsic sizing; no unilateral migration.
- U-ACTION-COUNT → Journey/decider: carries H-OVERLOADED (Close + Help + primary). No removal authorized.
- U-EXIT-ID → Journey: carries H-EXIT-ID; existing boundary explicitly mapped without creating another screen.
- U-FOLD → render/copy: carries H-FOLD; target and large-text fit unverified, no app capture.
- U-ERROR-PATTERN → decider: carries H-ERROR-PATTERN; flat preserved surface overrides replacing screen with generic error illustration under this scoped proposal.
- U-CONTRACT → platform: carries CD-SERVER/CD-REOPEN/J-RECOVERY and unknown protocol/authorization. Read-only/visibility state bindings proposed, not current app functionality.

## Verification and accounting

Mapped nine unique rating slots × twelve named states using one shared ordered table plus complete state matrix; mapped five inherited exit slots. No slot reordered, omitted, invented or merged. No new container, asset, copy value or component type. Documentation-only; pre-build, app tests, APK and device checks N/A. Visual fit, Hindi wrap and runtime verification pending downstream. Only COMPONENT_SPEC.md written. No human question, network, device or environment wait. Source reads included truncation: approximately 30–40k visible tool-source tokens, not billing, and no assertion truncated portions were fully inspected. Targeted rereads cover source realization and state mappings; original agent contract/Boundary Map read in full. Artifact word count and completion timestamp reported to operator after write.



---
## Source artifact: MOTION_SPEC.md

# Motion Spec — final rating recovery
PROPOSAL / ADAPTED. Operator applied original wiom-motion SKILL.md in full, §9; inputs JOURNEY_MAP revision2, SCREEN_HIERARCHY and COMPONENT_SPEC current. All motion below governed by package wiom-motion §§2–6; prototype can disable motion without changing meaning. No app motion verified.

## 1. Transitions (Journey §3)
| Edge | Container change | Pattern | Tokens | Authority |
|---|---|---|---|---|
| Running wizard → rating default | Existing in-route wizard step | Forward slide/fade, mirrored exit | motion.page / ease.standard | §5 step-change; §2 |
| Home/task → rating via conditional resume | Nav destination | Symmetric crossfade | motion.page / ease.standard | §3.1–3.3 |
| default → loading | None | Immediate state replacement | motion.instant | §2; §6.6 |
| loading → receipt-pending/unknown/error/partial/success/blocked | None | Immediate semantic data update | motion.instant | §2; §6.6; no delayed truth |
| unknown/receipt-pending/offline/stale/unavailable → loading read | None | Immediate state replacement | motion.instant | §2; §6.6 |
| correctable error → default | None | Immediate data replacement | motion.instant | §6.6 |
| partial/blocked → existing required step | Existing wizard step if supported | Forward slide/fade, mirrored return | motion.page / ease.standard | §5 step-change |
| success → Home/work | Nav destination | Symmetric crossfade | motion.page / ease.standard | §3.1–3.3 |
| Every state → work via deliberate escape | Existing exit sheet then nav | Sheet enter/exit then page crossfade | motion.surface / ease.standard; motion.page / ease.standard | §4; §3 |
| Every unresolved state → external dialer | External app | OS-owned; no bespoke app animation | N/A OS-owned | §1 scope; preserve existing route |
| Reopen → lookup → recovered rating disposition | Same restored context | Immediate data update after platform restoration | motion.instant | §2; §6.6 |

## 2. State changes
| State/slot | Change | Idiom | Tokens | Authority |
|---|---|---|---|---|
| default rating selection | Existing selection color | Color state change; no count animation | Default spring, named §5 idiom | §5 value/color |
| primary appears after selection/eligible next action; disappears on submission/permission loss | Reveal/withdraw | Paired fade/expand entrance and exit; never delay guard activation | spring.settle | §5 reveal; G-5 |
| loading submission vs lookup | Result text replaces prior observation | Immediate, no indefinite looping animation | motion.instant | §2; §6.2–6.3 |
| empty, receipt-pending, unknown, offline, stale, unavailable, error, blocked, partial, success | Data/result text update in retained body | Immediate; no moving feed or rearrangement | motion.instant | §6.6 |
| result/remaining conditional presence | Authoritative data change | Immediate; no animated layout size | motion.instant | §6.6; §1.3 |
| success | Final rating is commit/step completion | Classified confirmation, never celebration; no added icon/motif surface because Component Spec supplies ordinary text only | motion.instant text; if later source adds confirmation motif it requires component amendment | §5 D-4; §6.4 |
| existing exit sheet open / stay / confirm | Existing modal boundary | Slide up/down with paired scrim fade | motion.surface / ease.standard | §4 |

## 3. Component-internal motion — deferred
No loader component is specified. Existing button press/ripple remains component-owned (app WiomButton baseline). No new spinner, shimmer, progress fill or success animation is invented. External dialer animation is OS-owned.

## 4. No-motion declarations
All ordinary result/freshness/permission text updates and restored data use motion.instant. Static I6/I8 boards do not animate, per visual-render§7. Interactive simulator uses the specified page/sheet transitions only when available and disables all CSS motion under prefers-reduced-motion; reduced-motion keeps identical text, actions and ordering. No automatic timed navigation or delayed receipt. Prototype data response delay is a simulator event, never a production timeout promise.

## 5. Open flags
- M-EXIT-INVENTORY: H-EXIT-ID/U-EXIT-ID inherited; existing exit sheet supported by baseline but absent explicit Journey inventory. Motion maps inherited boundary without creating a new screen.
- M-STEP-TIMING: §5 wizard-step idiom does not name a dedicated duration; §2 motion.page used provisionally for its fade/slide tween. Human/source-owner ruling needed before app implementation, no invented raw duration.
- M-BASELINE: baseline shipped primary reveal has enter-only fade; planned paired exit follows locked G-5 rather than preserving the known motion defect. No app change made.



---
## Source artifact: VS_DRAFT.md

DRAFT — NOT LOCKED

# Visual Spec — retained final rating surface

Trial v1, PROPOSAL / ADAPTED. Sources: JOURNEY_MAP revision 2; SCREEN_HIERARCHY; COMPONENT_SPEC; MOTION_SPEC; code-only SHIPPED_BASELINE at `1f4e642c386470c9febd0cb378f1312c0f473739`; MISSION_NOTEBOOK §3/§5. No app capture or deployed parity claimed. Schema determines action availability and state meanings; SC_DRAFT §4 supplies exact state→key binding, SLOT_KEY_MAP supplies all textual slots. No preview strings authored.

## §1 Layout and realization

## Containers

| Surface | Decision and source |
|---|---|
| install-execution-wizard-rating, all 12 states | Existing full-screen flat Column F:1283–1339, bgScreen; preserve shipped container under Doctrine/R9. Journey identifies one final-rating decision and in-place result recovery. No toast can carry persistent uncertain/confirmed result. No new modal or success page. |
| Existing exit boundary, all 12 parent states | Existing fully expanded ModalBottomSheet E:45–57, drawn above current rating screen. Preserve shipped container under Doctrine/R9; H-EXIT-ID remains Journey inventory flag, not a new screen id. CTA skill §6 bottom-sheet dominant + soft-dismiss pairing supports stacked Primary then Tertiary. Underlying screen is inert while open. |
| Help | Existing dialer boundary T:86–89; outside app surface specification. No new help container. |

## install-execution-wizard-rating (states: default, loading, empty, receipt-pending, unknown, offline, stale, unavailable, error, blocked, partial, success)

Every row below is instantiated exactly once in order in every named state. Visibility/interaction matrix below refines rows, never reorders them. Full slot prefix is `install-execution-wizard-rating.`.

| slot-id | component / shipped source | variant / props | tokens | notes |
|---|---|---|---|---|
| install-execution-wizard-rating.close | LightTopBarWithTitle T:42–78 | Existing close icon and system Back handler | WiomSpacing.xs; WiomColors.textPrimary | Preserve source asset/target; U-SHIPPED-VS-DS. Opens existing exit sheet. |
| install-execution-wizard-rating.help | LightTopBarWithTitle T:82–98 | showHelp=true; existing dialer callback | WiomTextStyle.labelMd; WiomColors.brandPrimary | Existing target, no second help slot. |
| install-execution-wizard-rating.headline | LightTopBarWithTitle Text T:102–117 | Existing rating-purpose title | WiomTextStyle.headingLg; WiomColors.textPrimary; WiomSpacing.lg/sm | Remains in header, not moved into body/result. |
| install-execution-wizard-rating.scale | RateCustomerScreen Text F:1302–1309 | Existing flat explanatory Text | WiomTextStyle.bodyLg; WiomColors.textSecondary | Retain five-point meaning. |
| install-execution-wizard-rating.benefit | Existing body Text treatment F:1302–1309 reused in same Column | New content, existing shipped home; wrapping text, no surface | WiomTextStyle.bodyLg; WiomColors.textSecondary | One concise meaning; no decorative icon or card. |
| install-execution-wizard-rating.rating | Row + StarOption F:1313–1324,1343–1364 | Existing five stars; selection retained only when authorized; interaction gated below | WiomColors.stateWarning / WiomColors.strokeSecondary | Source sizes/assets preserved as baseline exceptions, not invented tokens. Read-only is proposal interaction gating; do not dim retained evidence or replace row with score pill. |
| install-execution-wizard-rating.result | Existing body Text treatment F:1302–1309 reused in same Column | New content, existing shipped home; ordinary wrapping text | WiomTextStyle.bodyLg; WiomColors.textSecondary | Same neutral text treatment in every state, including success/error. Meaning comes from copy, not green/red fill or a new icon. No default claim. |
| install-execution-wizard-rating.remaining | Existing body Text treatment F:1302–1309 reused in same Column | New content, existing shipped home; ordinary wrapping text | WiomTextStyle.bodyLg; WiomColors.textSecondary | Only applicable authorized requirements; cannot be hidden behind Help. |
| install-execution-wizard-rating.primary | AnimatedVisibility + WizardCtaBar + WiomButton F:1327–1337; B:31–42; W:77–104,158–172 | Primary, Standard, fillMaxWidth; no icons; enabled when visible and permitted; loading=false because loading state has no action | WiomColors.brandPrimary/textOnBrand; WiomTextStyle.cta; WiomRadius.cta; WiomComponent.ctaHeight; WiomSpacing.lg/md/xl | Preserve bottom location. Change operation by authoritative state; no implicit write on navigation. |

### State and visibility matrix

Close, Help, headline, scale and benefit stay visible in all states. Stars stay visible in all states; if selected value is unavailable or unauthorized, show no fabricated selection. Retained authorized value is context, not evidence of server receipt. Remaining is visible exactly when an authorized requirement exists, except partial requires that meaning explicitly. Missing action or unknown eligibility means **absent**, not a disabled fake retry. Hidden rows consume no text height or gap. Header escape remains available during loading.

| State | rating interaction | result row | primary operation / visibility |
|---|---|---|---|
| default | Editable only when eligible, not already submitted | Absent | Submit once, only valid selected rating + eligibility; otherwise absent |
| loading | Read-only | Visible; distinguish submission in flight from read-only lookup | Absent |
| empty | Read-only | Visible; missing result is not rejection/success | Existing work navigation if available |
| receipt-pending | Read-only | Visible; receipt only | Read-only check iff supported/available/authorized |
| unknown | Read-only | Visible; outcome unknown | Read-only check iff supported/available/authorized; no mutation retry |
| offline | Read-only while disposition unresolved | Visible; distinguish known no-send from uncertain send | Absent until connectivity and authorized read-only check permit it |
| stale | Read-only | Visible; stale provenance without downgrading newer confirmation | Supported authorized read-only refresh |
| unavailable | Read-only | Visible; source unavailable | Absent until supported read-only check is available |
| error | Editable only if an authoritative correction specifically permits rating edit | Visible; authoritative rejection only | One authorized correction or proven safe replay; terminal rejection has no retry |
| blocked | Read-only | Visible; permitted scoped limitation | Supported authorized prerequisite/recovery route, otherwise absent |
| partial | Read-only | Visible; rating recorded only | Existing supported required-step route; missing route yields blocked |
| success | Read-only | Visible; rating recorded, other outcomes only independently attested | Existing work navigation, not resubmit/compulsory acknowledgement |

Read-only star appearance is the shipped row with tap handling suppressed, not a new visual disabled variant. Prototype must label simulation outside the product frame. A loading transition removes the action immediately; repeated activation must not create a second logical attempt. Component mapping does not establish backend idempotency or durable recovery.

### Layout

Retain full-width header, weighted body Column and bottom WizardCtaBar. Body owns horizontal WiomSpacing.lg and inter-child WiomSpacing.md. Retain original additional WiomSpacing.md spacer before stars; insert benefit before that spacer, keeping scale and star order. Result and remaining follow stars at the same parent-owned md rhythm. No nested gutter, fixed-height text, borders, shadows or extra surface padding on added rows. Bottom bar keeps navigation insets and lg/md/lg/xl padding from B:31–42. Header retains T's own xs chrome padding and lg/sm title padding. Text wraps intrinsically; do not shrink text or remove baseline elements to force fit. H-FOLD remains a rendered Hindi and enlarged-text check. This is a placement specification, not measured fit.

## Existing exit boundary (all parent states)

| slot-id | component / shipped source | variant / props | tokens | notes |
|---|---|---|---|---|
| install-execution-wizard-rating.exit-warning | Existing Box + WarningAmber E:59–71 | Existing warning circle and asset | WiomColors.bgWarningLegacy; WiomColors.stateWarning | Preserve; raw source dimensions remain baseline exception |
| install-execution-wizard-rating.exit-heading | Text E:74–82 | Centered, wrapping | WiomTextStyle.headingLg; WiomColors.textPrimary | Existing title purpose |
| install-execution-wizard-rating.exit-body | Text E:83–89 | Centered, wrapping | WiomTextStyle.body; WiomColors.textSecondary | New meaning cannot promise durable recovery/site clearance |
| install-execution-wizard-rating.exit-stay | WiomButton E:99–104 | Primary Standard full-width | WiomColors.brandPrimary/textOnBrand; WiomTextStyle.cta; WiomRadius.cta; WiomComponent.ctaHeight | Dismiss, restore same disposition |
| install-execution-wizard-rating.exit-confirm | WiomButton E:106–111 | Tertiary Standard full-width, stacked below Stay | WiomColors.brandPrimary; WiomTextStyle.cta; WiomRadius.cta; WiomComponent.ctaHeight | Existing explicit navigation exit |

Sheet keeps WiomColors.dialogBg, WiomRadius.dialog top corners, WiomSpacing.xxl gutters/bottom, xl outer gaps, sm heading/body gap, xs spacer, md button gap. Source already owns modal scrim/handle through ModalBottomSheet defaults; do not invent replacements. All text remains content-height. No extra destructive CTA.


## §2 Shipped departures


| shipped section (SHIPPED_BASELINE row) | kept / moved / removed | where the new slots sit | ruling or H-SHIPPED-DEPARTURE |
|---|---|---|---|
| Rating 1 Close and Help | kept | Existing header; no duplicate help | H-OVERLOADED: baseline action-count conflict |
| Rating 2 Heading | kept | Existing header, rating intent retained | None |
| Rating 3 Scale explanation | kept | Before benefit insertion and stars | None |
| Rating 4 Five stars | kept | After inserted benefit, before result/remaining | None; read-only presentation after submit is proposed behavior |
| Rating 5 Conditional bottom bar | kept | Existing last action location, after result/remaining | State-specific legal action proposal; no baseline structural departure |
| Exit 1 Warning | kept | First within existing exit boundary | None |
| Exit 2 Heading and body | kept | After warning, before both actions | Proposed body meaning needs copy review |
| Exit 3 Stay | kept | First exit action | None |
| Exit 4 Exit | kept | Last exit action | None; operation persistence remains conditional |

No baseline section moved, merged, removed or restacked. Additions are benefit before rating, result and applicable remaining requirements after rating. No approval to redraw the flat baseline as grouped containers follows from these slots.


## §3 Motion

Carry MOTION_SPEC §§1–4 unchanged: semantic updates use motion.instant; navigation motion.page/ease.standard; inherited exit sheet motion.surface/ease.standard; primary reveal/withdraw spring.settle, guards immediate. No spinner, celebration, automatic timed navigation or animated result layout. Reduced motion preserves identical information/actions. M-STEP-TIMING and M-BASELINE remain unresolved/current-departure disclosures.

## §4 Copy envelopes


| Slots (full rating prefix above) | Surface type | Hard component limit / inherited review envelope |
|---|---|---|
| headline | Header Text | No component hard count; hierarchy 40–50 characters |
| scale, benefit, result, remaining | Flat body Text | No component hard count; hierarchy max 50 characters each |
| close, help, primary, exit-stay, exit-confirm | Existing action/icon accessibility label | No component hard count; hierarchy 2–3 words, descriptive 4–5 maximum |
| rating | Existing five-star control | Five positions; no new text input or component copy |
| exit-warning | Existing decorative warning icon | No visible string |
| exit-heading | Sheet Text | No component hard count; hierarchy 30–40 characters |
| exit-body | Sheet Text | No component hard count; hierarchy 80–100 characters |

These are declared limits, with the hard-limit absence explicit; spec-author must not promote review envelopes into a locked measured component fact. Copy values remain copy-agent's ownership. Renderer consumes original source token values via SHIPPED_BASELINE's index; it must not replace source stars with Unicode glyphs or invent icon approximations. Build integration remains future work; app/schema ownership in docs/CLAUDE.md applies.


## §5 Review status

All twelve states share the nine-slot layout plus existing five-slot exit boundary. Nine-slot order and baseline sections are preserved. Character envelopes are review guidance, not hard component maxima. Render Hindi plus enlarged text before claiming fit; never truncate uncertainty/remaining work. Existing literal source sizes and icon assets remain baseline exceptions, not new token inventions. No runtime or pixel parity established. Carries upstream component/hierarchy/motion flags and SC dependency flags; final human acceptance pending.



---
## Source artifact: SC_DRAFT.md

DRAFT — NOT LOCKED

# Surface Contract — final rating recovery

Version: trial proposal 1. Audience: CSP. Scope: interactive prototype + guidance. User-approved concept selection and procedural reuse are ADAPTED through MISSION_NOTEBOOK §5; final acceptance remains pending. This is a comparison deliverable, not new app canon. App docs/CLAUDE.md now routes new work through Figma + PRD, unlike original spec-author doctrine; SA-UPSTREAM-FORMAT remains recorded.

## §1 Response JSON — grouped by CSP question

| CSP question | Verified interface or dependency | Evidence |
|---|---|---|
| Can I record this rating? | Existing POST `/install/candidates/{id}/rating`, body `{"rating": 4.0}`, returns Unit | CODE_TRUTH A:126–128,341–345; R:303–319 |
| Was my precise action recorded? | SA-ENDPOINT-NEEDED: authorized typed result/receipt lookup and identity contract; no route invented | CODE_TRUTH current DTO/Unit limitation; Concept mechanisms 2–4 |
| What remains / may I act now? | SA-ENDPOINT-NEEDED: current assignment, eligibility, requirements, ordering/freshness and safe action schema | Journey §4–6; CD-SERVER |
| Can I recover after reopen or reassignment? | SA-ENDPOINT-NEEDED: durable authorized rediscovery and terminal resolver; Home resume amendment also needed | CD-REOPEN; J-RESOLVER |

The following JSON is **proposed simulator view data**, not an existing response, backend enum or promised route. All fields beyond verified rating request need owner contract approval. Local delivery observations are separate from business authority. Keys resolve through §2; no product string values here.

```json
{
  "task_ref": "fixture-task",
  "operation_ref": "fixture-same-attempt",
  "presentation": "unknown",
  "local_delivery": "uncertain",
  "inflight_kind": null,
  "authority": {
    "result": null,
    "version": null,
    "freshness": "UNAVAILABLE",
    "rating_editable": false,
    "remaining_step": null,
    "permitted_action": null
  },
  "labels": {
    "benefit": "install.rating.benefit.unknown",
    "result": "install.rating.result.unknown"
  }
}
```

Mapping decisions: presentation names mirror Journey's twelve states, not business states. Receipt is distinct from business result. Business eligibility/CTA visibility comes from authoritative schema; local transport may immediately withdraw duplicate activation, but cannot grant replay. Unknown/unsupported schema fails closed on writes while retaining escape. No direct OS-store projection, automatic polling, timing, callback or background-send commitment.

## §2 Label Key Registry

All keys below are proposed, not verified shipped label names. Copy-agent owns Hindi values. Placeholders are typed context: `position` one of the five rating positions, `selected` accessible selection state; `required_step` approved localized name of the actual authoritative on-site/customer requirement. No raw endpoint/schema identifiers enter product text.

| Key | Semantic intent | Placeholders | Register hint | Source |
|---|---|---|---|---|
| `install.rating.close` | Open inherited exit confirmation | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `close`; Journey §4–6 |
| `install.rating.help` | Open existing user-initiated dialer | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `help`; Journey §4–6 |
| `install.rating.headline` | Existing customer-experience rating purpose | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `headline`; Journey §4–6 |
| `install.rating.scale` | Existing five-point rating direction | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `scale`; Journey §4–6 |
| `install.rating.rating.accessibility` | Accessible rating position and selection | {position}, {selected} | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `rating`; Journey §4–6 |
| `install.rating.benefit.default` | Benefit of recording customer-experience rating | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.loading` | Retain selected work while its result is established | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.empty` | Locate authorized existing work without a replacement attempt | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.receipt-pending` | Obtain the existing result without repeating work | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.unknown` | Recover existing result before repetition | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.offline` | Retain work; checking can resume when connectivity permits | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.stale` | Current confirmation is still needed | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.unavailable` | Keep unresolved work identifiable without resolution promises | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.error` | Understand permitted correction of the precise action | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.blocked` | Understand current permitted action boundary | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.partial` | Distinguish recorded action from separately required work | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.benefit.success` | Recognize the precisely recorded rating | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `benefit`; Journey §4–6 |
| `install.rating.result.loading.submit` | Local submission in flight; no server receipt claim | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.loading.lookup` | Read-only result lookup in flight; no mutation | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.empty` | No usable authorized task/result; not rejection or completion | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.receipt-pending` | Receipt acknowledged; business result pending | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.unknown` | Outcome unknown, including lost response | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.offline.not-sent` | Known no-send while offline; no background-send promise | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.offline.uncertain` | Offline with uncertain earlier delivery; no rejection claim | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.stale` | Source-declared stale information; preserve newer confirmation | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.unavailable` | Current result source unavailable; not rejection | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.error.correctable` | Authoritative rejection with permitted correction | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.error.terminal` | Authoritative terminal rejection; no retry | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.permission` | Current permission prevents action; only authorized disposition | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.reassigned` | Assignment changed; no next-assignee details | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.cancelled` | Task cancellation observed; no claim about installation or payment reversal | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.prerequisite` | Required prerequisite prevents action | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.blocked.unsupported` | Schema or supported route cannot establish permitted action | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.partial` | Rating recorded; separate required work remains | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.result.success` | This rating authoritatively recorded; no wider success inference | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `result`; Journey §4–6 |
| `install.rating.remaining.on-site` | Name authoritative required customer/on-site step; screen exit does not grant departure | {required_step} | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `remaining`; Journey §4–6 |
| `install.rating.action.submit` | Submit chosen rating once | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.check` | Read-only check of existing result | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.refresh` | Read-only refresh of stale result | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.correct` | Return to authorized rating correction | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.safe-replay` | Replay only under established safe contract | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.required-step` | Open supported authorized required step | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.recovery` | Open supported authorized prerequisite/permission recovery | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.action.work` | Navigate to existing work without a write | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `primary`; Journey §4–6 |
| `install.rating.exit.heading` | Confirm leaving this screen | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `exit-heading`; Journey §4–6 |
| `install.rating.exit.body` | Screen exit does not cancel operation, establish completion, or grant site departure; do not promise unverified durable recovery | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `exit-body`; Journey §4–6 |
| `install.rating.exit.stay` | Dismiss sheet and retain same state | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `exit-stay`; Journey §4–6 |
| `install.rating.exit.confirm` | Deliberately navigate to existing work | — | CSP execution; neutral, concise, respectful; no blame or celebration | Hierarchy `exit-confirm`; Journey §4–6 |

| `install.rating.result.blocked.storage-read` | Local prior-operation record unreadable or mismatched; block mutations, retain scoped help; never infer unsent | — | CSP execution; neutral, concise, respectful | Coordinator-authorized external-review repair; OUTPUT scoped additions |
| `install.rating.result.blocked.storage-write` | Durable local save failed before any send; explicitly unsent; block mutation and retain help | — | CSP execution; neutral, concise, respectful | Coordinator-authorized external-review repair; OUTPUT scoped additions |
| `install.rating.result.not-sent` | Online, known unsent; no authoritative rejection; reconcile before explicit same-attempt submit | — | CSP execution; neutral, concise, respectful | Coordinator-authorized external-review repair; OUTPUT scoped additions |

## §3 Invariants

| ID | Testable invariant | Authority |
|---|---|---|
| INV-1 | One logical rating attempt across repeated delivery/reopen; backend deduplicates all downstream effects | Concept 1–3; unverified CD-SERVER |
| INV-2 | Receipt/timeout/empty/offline never establishes business success or rejection | Journey §4 |
| INV-3 | Status check never invokes submit or happy-code validator and consumes zero happy-code attempts | Concept recovery paragraph; Journey §6 |
| INV-4 | Only current authorized schema permits writes; assignment/cancellation/permission updates withdraw stale actions | Journey §6 |
| INV-5 | Stale/late data cannot overwrite newer confirmed outcome; owning system resolves conflicts | Concept 4, boundaries |
| INV-6 | Recorded rating does not assert working internet, customer confirmation, activation, payout or whole-task closure | Journey success; Concept repository distinctions |
| INV-7 | Required on-site work remains visible when authorized; screen navigation is not site clearance or cancellation | Hierarchy remaining/exit; Journey §3 |
| INV-8 | One primary location; no retry under uncertainty or terminal rejection; no new attention/comms | Hierarchy; Component state matrix |
| INV-9 | Preserve baseline flat sections, rating context and existing exit sheet; no new result container | Component Spec |
| INV-10 | No silent loss of unresolved operation on escape/reopen; production continuity depends on verified contracts | Concept 7; J-RECOVERY/J-RESOLVER |

## §4 Behavioral Assertions

In each row, result suffix is under `install.rating.result.` and action suffix under `install.rating.`. Benefit uses `install.rating.benefit.<state>`. Every state retains close/help/headline/scale, five-star context and any authorized remaining requirement; no result in default. Selected rating is retained only if available and authorized. Only eligible default or specifically authorized correction permits editing.

| State | Result key suffix | Sole primary action |
|---|---|---|
| default | none | action.submit, valid selection and current eligibility only |
| loading | loading.submit OR loading.lookup | none |
| empty | empty | action.work if existing navigation available |
| receipt-pending | receipt-pending | action.check if supported/authorized/available |
| unknown | unknown | action.check if supported/authorized/available |
| offline | offline.not-sent OR offline.uncertain | none until supported authorized read-only lookup possible |
| stale | stale | action.refresh if authorized/supported |
| unavailable | unavailable | none until authorized supported check available |
| error | error.correctable OR error.terminal | action.correct OR action.safe-replay only if expressly authorized; terminal has no retry |
| blocked | blocked.permission / blocked.reassigned / blocked.cancelled / blocked.prerequisite / blocked.unsupported | action.required-step OR action.recovery only with supported authorized route; otherwise none |
| partial | partial | action.required-step if supported; else blocked |
| success | success | action.work; never submit |

BA-13: Every state Close/system Back opens existing exit boundary; Stay/dismiss returns to same state. Explicit exit navigates without submitting, cancelling or clearing unresolved work. Underlying screen is inert while sheet is open. A server result arriving during the sheet updates underlying truth without timed navigation.

BA-14: Lost response + reopen restores authorized same-attempt lookup before any mutation; simulated recovery is not proof of shipped Home reachability. Cancellation, reassignment and permission fixtures show distinct keys and never expose another assignee's data. No-send and ambiguous-send offline fixtures are distinguishable. Partial and all applicable states carry required-step meaning before navigation. Unsupported required-step route becomes blocked, not a dead CTA.

BA-15: Repeated taps during submit produce one simulator operation; app/server verification still required. Terminal rejection offers no retry. Correctable rejection permits only expressly authorized correction/safe replay. Result checking causes no financial, message, binding or happy-code side effects.

Conformance status: key/slot/state completeness mechanically checked; runtime, backend, Hindi fit and final acceptance PENDING. SA-ENDPOINT-NEEDED and SA-RENDERER-CONFLICT route to platform/renderer owners; no current payload supports this full schema. Carries H-OVERLOADED, H-EXIT-ID, U-SHIPPED-VS-DS, H-FOLD, CD-NO-CAPTURE, CD-REOPEN, J-HELP/J-RESOLVER and M-STEP-TIMING. App build gates N/A: documentation only, no device/network/app edits.

## Scoped external-review repair — proposal revision 2

Coordinator-authorized bounded repair; original draft retained as SC_DRAFT.v1.md. No lock or full-chain acceptance. The three registry additions above reuse `install-execution-wizard-rating.result` and match copy-owner OUTPUT.md. They are fixture presentation substates, not new backend enums, routes, containers or business states.

- Unreadable or mismatched local persisted operation record uses `install.rating.result.blocked.storage-read`, blocks all mutation and retains existing help/escape. Do not treat absent readable evidence as proof of no send.
- Storage-write failure known to occur before delivery uses `install.rating.result.blocked.storage-write`; it truthfully establishes unsent locally and blocks submission until persistence is safe. No server rejection is implied.
- Connectivity restored with known-unsent work uses `install.rating.result.not-sent`, retaining the same attempt. Perform authorized read-only reconciliation first; explicit same-attempt submit may then be enabled only with safe persistence, current authorization/eligibility and reconciliation establishing that submission is legal. No automatic replay, new attempt or happy-code invocation. This refines BA-14/BA-15 and INV-1–4, not their authority requirements.
- A confirmed rating remains a historical fact if freshness later degrades. The existing flat result slot may render two keyed text parts: `install.rating.result.success` plus `install.rating.result.stale` or `install.rating.result.unavailable`, with no fabricated timestamp. The qualifier states limits of current retrieval; it does not withdraw the confirmed rating or authorize replay. INV-5/6 apply. No new result slot or container.

Storage read/write wording exceeds the existing single-body 50-character review envelope per OUTPUT PC-COPY-STORAGE-FIT. This is a flagged fit review exception, not permission to truncate truth or a changed hard component limit. Hindi stays copy-owner controlled; render/large-text verification and final human acceptance remain pending.



---
## Source artifact: MODULE_TEMPLATE_DRAFT.md

DRAFT — NOT LOCKED

# Module Template — final rating recovery

Trial v1 / ADAPTED. This is the original copy-lane consumed-section draft, not an app module creation. No new feature module or endpoint approved. The wallet SC cites module-design.md Template v1.5, but that file is absent in the supplied clone and no module-template precedent was found in docs. **SA-UPSTREAM-TEMPLATE:** exact historical format unverifiable; operator/source owner to supply precedent before canonical lock. Required consumed sections are explicit below.

## §0E — Surface constraints

Audience: CSP owner/operator and permitted admin. Surface class: CSP app task execution, not customer-read comms. One retained final customer-experience rating screen, nine slots; inherited exit sheet, five slots. Scope is final closeStep(RATING), not happy-code submission. Preserve flat baseline, one main action, header help and inherited exit boundary. Concept approval/procedural gates adapted; specs/copy remain proposals and Gate V pending.

Truth constraints: distinguish tap, receipt and recorded rating. Show uncertainty without blame. Do not infer installation, access, customer confirmation, payout, cancellation reversal or site departure. No promises of background send, timed repair, callback, polling, guaranteed persistence or resolver availability. Required on-site step remains explicit. Existing dialer is user-initiated and does not establish a resolver. No new interruption, message or escalation policy.

## §3.2 — Copy inputs and register

SC_DRAFT §2 is exhaustive proposed key registry; SLOT_KEY_MAP binds it to slots; VS_DRAFT §4 supplies unchanged Component Spec envelopes. Values belong only to copy-agent output, with proposed status. Register: calm, respectful, concise CSP execution, no celebration, blame or technical implementation detail. Cross-module terminology is language-agent ownership; unresolved org glossary precedence must be flagged, never silently decided here. Persona inputs are hypothetical; comprehension not established.

No hard character maximum is claimed by the shipped components. Review envelopes: headline 40–50 characters; scale/benefit/result/remaining each max 50; actions 2–3 words, descriptive 4–5 maximum; exit heading 30–40 characters and exit body 80–100. Render fit must preserve all truth. If a requirement name cannot fit, flag for hierarchy/copy review rather than truncation or removal.

## §3.3 — State and action discipline

All 12 states and exact variants are SC_DRAFT §4: default, loading, empty, receipt-pending, unknown, offline, stale, unavailable, error, blocked, partial, success. Distinct keys exist for submission vs lookup loading; offline known no-send vs uncertain delivery; permission/reassignment/cancellation/prerequisite/unsupported blockage; correctable vs terminal rejection. Remaining-step parameter must be an approved localized authoritative requirement; never a guessed operational step. One state-dependent primary location names submission, read-only check/refresh, permitted correction/replay, required step/recovery or existing-work navigation accurately.

Exit body must distinguish screen exit from actual site departure and cancellation without guaranteeing unverified recovery. Copy may not change routes, invent action eligibility or merge distinct truth states. Any new intent/key is returned to spec-author; changed slots to hierarchy; changed terms to language-agent. No shipped label values are established by these drafts.

## Verification limits

Original spec-author contract and Boundary Map read; actual docs/CLAUDE architecture consulted. Referenced android-rendering skill tree was removed per current docs/CLAUDE; current renderer law governs architecture, prototype is a simulation only. No production implementation, app build/test/device/network milestones. Backend and reopen/terminal-resolution contracts remain blockers for production, not claims established by a prototype.



---
## Source artifact: SLOT_KEY_MAP.md

DRAFT — NOT LOCKED

# Slot → key map

One row per original Hierarchy slot, including decorative no-text exception. Full slot prefix is `install-execution-wizard-rating.`. All key variants are registry members; state conditions are SC §4.

| Slot-id | SC/VS label key(s) |
|---|---|
| `install-execution-wizard-rating.close` | `install.rating.close` |
| `install-execution-wizard-rating.help` | `install.rating.help` |
| `install-execution-wizard-rating.headline` | `install.rating.headline` |
| `install-execution-wizard-rating.scale` | `install.rating.scale` |
| `install-execution-wizard-rating.benefit` | `install.rating.benefit.default`, `install.rating.benefit.loading`, `install.rating.benefit.empty`, `install.rating.benefit.receipt-pending`, `install.rating.benefit.unknown`, `install.rating.benefit.offline`, `install.rating.benefit.stale`, `install.rating.benefit.unavailable`, `install.rating.benefit.error`, `install.rating.benefit.blocked`, `install.rating.benefit.partial`, `install.rating.benefit.success` |
| `install-execution-wizard-rating.rating` | `install.rating.rating.accessibility` |
| `install-execution-wizard-rating.result` | `install.rating.result.loading.submit`, `install.rating.result.loading.lookup`, `install.rating.result.empty`, `install.rating.result.receipt-pending`, `install.rating.result.unknown`, `install.rating.result.offline.not-sent`, `install.rating.result.offline.uncertain`, `install.rating.result.stale`, `install.rating.result.unavailable`, `install.rating.result.error.correctable`, `install.rating.result.error.terminal`, `install.rating.result.blocked.permission`, `install.rating.result.blocked.reassigned`, `install.rating.result.blocked.cancelled`, `install.rating.result.blocked.prerequisite`, `install.rating.result.blocked.unsupported`, `install.rating.result.partial`, `install.rating.result.success`, `install.rating.result.blocked.storage-read`, `install.rating.result.blocked.storage-write`, `install.rating.result.not-sent` |
| `install-execution-wizard-rating.remaining` | `install.rating.remaining.on-site` |
| `install-execution-wizard-rating.primary` | `install.rating.action.submit`, `install.rating.action.check`, `install.rating.action.refresh`, `install.rating.action.correct`, `install.rating.action.safe-replay`, `install.rating.action.required-step`, `install.rating.action.recovery`, `install.rating.action.work` |
| `install-execution-wizard-rating.exit-warning` | None: existing decorative icon; no copy |
| `install-execution-wizard-rating.exit-heading` | `install.rating.exit.heading` |
| `install-execution-wizard-rating.exit-body` | `install.rating.exit.body` |
| `install-execution-wizard-rating.exit-stay` | `install.rating.exit.stay` |
| `install-execution-wizard-rating.exit-confirm` | `install.rating.exit.confirm` |

Scoped revision 2: coordinator-authorized external-review repair, no lock. Three added result keys preserve the existing slot. Confirmed rating with degraded freshness composes existing `install.rating.result.success` and `install.rating.result.stale` or `install.rating.result.unavailable` as two keyed text parts in that same flat result slot; no timestamp or container added. See SC_DRAFT scoped repair note. Prior map preserved as SLOT_KEY_MAP.v1.md.



---
## Source artifact: OUTPUT.md

# Proposed Hindi strings — final rating recovery

DRAFT — NOT LOCKED. ADAPTED comparison trial only. Strict production copy FAIL/K0b because source drafts lack LOCKED/PASS status. These 51 values are proposals for interactive review, not accepted or ship-cleared copy. SC §2 owns meaning; VS owns placement. Three coordinator-authorized keys were added in the affected refinement below; no policy added.

## Resolved Labels

Every row below is PROPOSED, including retained baseline wording.

| Key | Register | English meaning | Hindi string | Context | Notes |
|---|---|---|---|---|---|
| `install.rating.close` | CSP (SC §2 section audience) | Open inherited exit confirmation | बंद करें | `close`; VS §1; MT §0E | PROPOSED; 8 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.help` | CSP (SC §2 section audience) | Open existing user-initiated dialer | मदद | `help`; VS §1; MT §0E | PROPOSED; 3 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.headline` | CSP (SC §2 section audience) | Existing customer-experience rating purpose | अब आप भी अपना अनुभव रेट करें | `headline`; VS §1; MT §0E | PROPOSED; 28 code points; CSP comprehension heuristic applied, human review untested; exact baseline value |
| `install.rating.scale` | CSP (SC §2 section audience) | Existing five-point rating direction | 5 यानी अच्छा, 1 यानी बुरा | `scale`; VS §1; MT §0E | PROPOSED; 25 code points; CSP comprehension heuristic applied, human review untested; exact baseline value |
| `install.rating.rating.accessibility` | CSP (SC §2 section audience) | Accessible rating position and selection | 5 में से {position} {selected} | `rating`; VS §1; MT §0E | PROPOSED; 30 code points; CSP comprehension heuristic applied, human review untested; typed substitution, runtime fit required |
| `install.rating.benefit.default` | CSP (SC §2 section audience) | Benefit of recording customer-experience rating | आपका अनुभव भी दर्ज किया जा सकेगा | `benefit`; VS §1; MT §0E | PROPOSED; 32 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.loading` | CSP (SC §2 section audience) | Retain selected work while its result is established | इसी रेटिंग का परिणाम आना बाकी है | `benefit`; VS §1; MT §0E | PROPOSED; 32 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.empty` | CSP (SC §2 section audience) | Locate authorized existing work without a replacement attempt | इसी काम की जानकारी चाहिए | `benefit`; VS §1; MT §0E | PROPOSED; 24 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.receipt-pending` | CSP (SC §2 section audience) | Obtain the existing result without repeating work | इसी रेटिंग का परिणाम चेक करना है | `benefit`; VS §1; MT §0E | PROPOSED; 32 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.unknown` | CSP (SC §2 section audience) | Recover existing result before repetition | दोहराने से पहले इसी रेटिंग का परिणाम चाहिए | `benefit`; VS §1; MT §0E | PROPOSED; 42 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.offline` | CSP (SC §2 section audience) | Retain work; checking can resume when connectivity permits | इंटरनेट आने पर परिणाम चेक कर सकते हैं | `benefit`; VS §1; MT §0E | PROPOSED; 37 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.stale` | CSP (SC §2 section audience) | Current confirmation is still needed | अभी की जानकारी से पुष्टि बाकी है | `benefit`; VS §1; MT §0E | PROPOSED; 32 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.unavailable` | CSP (SC §2 section audience) | Keep unresolved work identifiable without resolution promises | इसी रेटिंग का परिणाम अभी नहीं मिला | `benefit`; VS §1; MT §0E | PROPOSED; 34 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.error` | CSP (SC §2 section audience) | Understand permitted correction of the precise action | इसी रेटिंग में क्या बदल सकते हैं, यह जानें | `benefit`; VS §1; MT §0E | PROPOSED; 42 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.blocked` | CSP (SC §2 section audience) | Understand current permitted action boundary | अभी इस रेटिंग पर आगे नहीं बढ़ सकते | `benefit`; VS §1; MT §0E | PROPOSED; 34 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.partial` | CSP (SC §2 section audience) | Distinguish recorded action from separately required work | रेटिंग के अलावा जरूरी काम बाकी है | `benefit`; VS §1; MT §0E | PROPOSED; 33 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.benefit.success` | CSP (SC §2 section audience) | Recognize the precisely recorded rating | सिर्फ इस रेटिंग के दर्ज होने की पुष्टि है | `benefit`; VS §1; MT §0E | PROPOSED; 41 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.loading.submit` | CSP (SC §2 section audience) | Local submission in flight; no server receipt claim | रेटिंग भेजी जा रही है | `result`; VS §1; MT §0E | PROPOSED; 21 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.loading.lookup` | CSP (SC §2 section audience) | Read-only result lookup in flight; no mutation | परिणाम चेक हो रहा है | `result`; VS §1; MT §0E | PROPOSED; 20 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.empty` | CSP (SC §2 section audience) | No usable authorized task/result; not rejection or completion | इस काम की जानकारी नहीं मिली | `result`; VS §1; MT §0E | PROPOSED; 27 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.receipt-pending` | CSP (SC §2 section audience) | Receipt acknowledged; business result pending | रेटिंग पहुँच गई · परिणाम बाकी है | `result`; VS §1; MT §0E | PROPOSED; 32 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.unknown` | CSP (SC §2 section audience) | Outcome unknown, including lost response | रेटिंग दर्ज हुई या नहीं, अभी पता नहीं | `result`; VS §1; MT §0E | PROPOSED; 37 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.offline.not-sent` | CSP (SC §2 section audience) | Known no-send while offline; no background-send promise | इंटरनेट नहीं है · रेटिंग नहीं भेजी गई | `result`; VS §1; MT §0E | PROPOSED; 37 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.offline.uncertain` | CSP (SC §2 section audience) | Offline with uncertain earlier delivery; no rejection claim | इंटरनेट नहीं है · रेटिंग पहुँची या नहीं, पता नहीं | `result`; VS §1; MT §0E | PROPOSED; 49 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.stale` | CSP (SC §2 section audience) | Source-declared stale information; preserve newer confirmation | यह जानकारी पुरानी है | `result`; VS §1; MT §0E | PROPOSED; 20 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.unavailable` | CSP (SC §2 section audience) | Current result source unavailable; not rejection | अभी परिणाम चेक नहीं हो पा रहा | `result`; VS §1; MT §0E | PROPOSED; 29 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.error.correctable` | CSP (SC §2 section audience) | Authoritative rejection with permitted correction | रेटिंग मंजूर नहीं हुई · बदलाव कर सकते हैं | `result`; VS §1; MT §0E | PROPOSED; 41 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.error.terminal` | CSP (SC §2 section audience) | Authoritative terminal rejection; no retry | रेटिंग मंजूर नहीं हुई · दोबारा नहीं भेज सकते | `result`; VS §1; MT §0E | PROPOSED; 44 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.blocked.permission` | CSP (SC §2 section audience) | Current permission prevents action; only authorized disposition | अभी रेटिंग भेजने की अनुमति नहीं है | `result`; VS §1; MT §0E | PROPOSED; 34 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.blocked.reassigned` | CSP (SC §2 section audience) | Assignment changed; no next-assignee details | यह काम अब आपके नाम पर नहीं है | `result`; VS §1; MT §0E | PROPOSED; 29 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.blocked.cancelled` | CSP (SC §2 section audience) | Task cancellation observed; no claim about installation or payment reversal | इंस्टॉलेशन का यह काम कैंसिल हो गया है | `result`; VS §1; MT §0E | PROPOSED; 37 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.blocked.prerequisite` | CSP (SC §2 section audience) | Required prerequisite prevents action | रेटिंग से पहले जरूरी स्टेप बाकी है | `result`; VS §1; MT §0E | PROPOSED; 34 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.blocked.unsupported` | CSP (SC §2 section audience) | Schema or supported route cannot establish permitted action | अभी आगे का सही रास्ता पता नहीं चल रहा | `result`; VS §1; MT §0E | PROPOSED; 37 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.partial` | CSP (SC §2 section audience) | Rating recorded; separate required work remains | रेटिंग दर्ज हो गई · जरूरी काम बाकी है | `result`; VS §1; MT §0E | PROPOSED; 37 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.result.success` | CSP (SC §2 section audience) | This rating authoritatively recorded; no wider success inference | यह रेटिंग दर्ज हो गई | `result`; VS §1; MT §0E | PROPOSED; 20 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.remaining.on-site` | CSP (SC §2 section audience) | Name authoritative required customer/on-site step; screen exit does not grant departure | यहाँ से जाने से पहले बाकी: {required_step} | `remaining`; VS §1; MT §0E | PROPOSED; 42 code points; CSP comprehension heuristic applied, human review untested; typed substitution, runtime fit required |
| `install.rating.action.submit` | CSP (SC §2 section audience) | Submit chosen rating once | रेटिंग सबमिट करें | `primary`; VS §1; MT §0E | PROPOSED; 17 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.action.check` | CSP (SC §2 section audience) | Read-only check of existing result | परिणाम चेक करें | `primary`; VS §1; MT §0E | PROPOSED; 15 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.action.refresh` | CSP (SC §2 section audience) | Read-only refresh of stale result | ताजा परिणाम चेक करें | `primary`; VS §1; MT §0E | PROPOSED; 20 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.action.correct` | CSP (SC §2 section audience) | Return to authorized rating correction | रेटिंग में बदलाव करें | `primary`; VS §1; MT §0E | PROPOSED; 21 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.action.safe-replay` | CSP (SC §2 section audience) | Replay only under established safe contract | रेटिंग दोबारा सबमिट करें | `primary`; VS §1; MT §0E | PROPOSED; 24 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.action.required-step` | CSP (SC §2 section audience) | Open supported authorized required step | जरूरी स्टेप खोलें | `primary`; VS §1; MT §0E | PROPOSED; 17 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.action.recovery` | CSP (SC §2 section audience) | Open supported authorized prerequisite/permission recovery | अगला रास्ता खोलें | `primary`; VS §1; MT §0E | PROPOSED; 17 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.action.work` | CSP (SC §2 section audience) | Navigate to existing work without a write | अपने काम देखें | `primary`; VS §1; MT §0E | PROPOSED; 14 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.exit.heading` | CSP (SC §2 section audience) | Confirm leaving this screen | इस स्क्रीन से बाहर जाना है? | `exit-heading`; VS §1; MT §0E | PROPOSED; 27 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.exit.body` | CSP (SC §2 section audience) | Screen exit does not cancel operation, establish completion, or grant site departure; do not promise unverified durable recovery | स्क्रीन छोड़ने से काम कैंसिल या पूरा नहीं होता। ग्राहक के पास काम पूरा है या नहीं, यह अलग है। | `exit-body`; VS §1; MT §0E | PROPOSED; 93 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.exit.stay` | CSP (SC §2 section audience) | Dismiss sheet and retain same state | यहीं रहें | `exit-stay`; VS §1; MT §0E | PROPOSED; 9 code points; CSP comprehension heuristic applied, human review untested |
| `install.rating.exit.confirm` | CSP (SC §2 section audience) | Deliberately navigate to existing work | अपने काम देखें | `exit-confirm`; VS §1; MT §0E | PROPOSED; 14 code points; CSP comprehension heuristic applied, human review untested |

| `install.rating.result.blocked.storage-read` | CSP (coordinator-authorized SC §2 addition, owner sync required) | Prior submission result cannot be read locally; no repeat send; help | इस डिवाइस पर पिछला परिणाम नहीं पढ़ पाए। दोबारा न भेजें। मदद लें। | `result`; existing VS §1; MT §0E | PROPOSED; 64 code points; same slot; scoped fixture only; human comprehension untested |
| `install.rating.result.blocked.storage-write` | CSP (coordinator-authorized SC §2 addition, owner sync required) | Local rating save failed before any send; known unsent; help | इस डिवाइस पर रेटिंग सेव नहीं हुई। भेजी नहीं गई। मदद लें। | `result`; existing VS §1; MT §0E | PROPOSED; 56 code points; same slot; scoped fixture only; human comprehension untested |
| `install.rating.result.not-sent` | CSP (coordinator-authorized SC §2 addition, owner sync required) | Connectivity restored; known unsent rating awaits explicit submission; no rejection | रेटिंग अभी भेजी नहीं गई है | `result`; existing VS §1; MT §0E | PROPOSED; 26 code points; same slot; scoped fixture only; human comprehension untested |

## PC Requests

- PC-COPY-PATTERN: `action.work`, `exit.confirm`, `exit.stay`, `action.required-step`, `action.recovery`, and `help` at their exact same-named mapped slots use natural navigation/dismissal language rather than universal verb+करें. Propose accepting glossary-style navigation labels; do not manufacture a policy ruling. Ordinary header/body/a11y text has no exact R1–R11 surface type: propose field-label/neutral-state/consequence analogues, not reclassifying as badges/toasts. Production C2 remains unresolved.
- PC-COPY-RECOVERY: `install.rating.action.recovery` at primary has only generic prerequisite/permission intent, no approved route-specific name. Proposed “अगला रास्ता खोलें” remains a comprehension risk; owner must specify route before production. No resolver claim.
- PC-COPY-REMAINING: `install.rating.remaining.on-site` at remaining requires authoritative localized `{required_step}`; do not invent it. Parent may use an externally labelled simulator fixture. Preserve departure distinction and wrap, never truncate; fixture/runtime expansion must be fit-tested.
- PC-COPY-A11Y: `install.rating.rating.accessibility` at rating requires typed localized `{selected}` and numeric `{position}` (1–5). Parent can supply accessible selected/unselected state through platform semantics; do not leave raw template tokens visible. Exact platform wording remains integration-owned.
- PC-COPY-COMPREHENSION: all values need human spoken-comprehension review; proposed result शब्द परिणाम follows glossary but familiarity untested. Preservation of headline/scale is instructed, not fresh user testing. No fabricated participant verdict.
- PC-COPY-AUTHORITY: production source locks, missing separately titled locked Copy/Text Guidelines, and terminology precedence remain owner questions. Trial adaptation permits review only.

No overrides: each key has one value. Repeated work-navigation values represent the same navigation intent, not merged business states. Customer-read/message keys absent; no W-10 ship claim or COMMS envelope required.

## Simulator fixture guidance — not product policy

Illustrative substitution for `{required_step}`: “ग्राहक के पास बाकी स्टेप”. This names a generic on-site requirement only; it does not assert a real required activity, entitlement, verification or policy. Label this fixture outside the phone. Runtime named requirements remain authoritative contract inputs. Resulting text may exceed the short review envelope; wrap and flag rather than truncate or conceal departure meaning.

For accessibility `{selected}` may be an empty string when ARIA checked/selected semantics expose state. `{position}` is 1–5; the exact template contains a space, no separator to remove. This is typed substitution, not a new UI key. If platform supplied localized state text is used instead, validate it separately.

## I9 proposed copy repair — 2026-11-21T13:15:11.478285+00:00

W-02/W-04 revision only; values remain proposed. Previous complete copy is OUTPUT.v1.md. W-01 and all source/production flags remain open.

- `install.rating.exit.body`: स्क्रीन छोड़ने से काम कैंसिल या पूरा नहीं होता। ग्राहक के पास काम पूरा है या नहीं, यह अलग है। (93 code points).
- `install.rating.benefit.default`: आपका अनुभव भी दर्ज किया जा सकेगा (32 code points).
- `install.rating.benefit.error`: इसी रेटिंग में क्या बदल सकते हैं, यह जानें (42 code points).

## Authorized affected refinement — 2026-11-21T13:36:47.806148+00:00

Three coordinator-supplied keys added to the existing result slot only. Original 48 values unchanged (51 proposed rows total). Owning SC/VS registry synchronization is required; this addition does not invent a lock. Prior version: OUTPUT.v2.md.

PC-COPY-STORAGE-FIT: storage-read and storage-write contain multiple short sentences but exceed the 50-character single-body review guidance. Semantic fidelity requires preserving local scope, known/unknown send distinction and help. Wrap without truncation; renderer must verify fit. No new text slot is implied.



---
## Source artifact: LOG.md

# Original copy lane log — I7

Status: ADAPTED PROPOSALS ONLY. Strict production conformance FAIL/K0b: SC_DRAFT, VS_DRAFT and MODULE_TEMPLATE_DRAFT are not LOCKED/PASS. No original strict PASS asserted; proposed OUTPUT is emitted solely under user adaptation, MISSION_NOTEBOOK §5 and supplied procedural approval.

## Decisions recorded before output
- STRUCTURAL AUTHORITY: SC_DRAFT §2/§4, VS_DRAFT §1/§4, SLOT_KEY_MAP and Module Template §0E/§3.2/§3.3: retain all 48 keys, declared section-wide CSP register and existing slots. No new keys, layout, message surfaces, backend claims or policy choices.
- STRUCTURAL AUTHORITY: user-approved endpoint Interactive prototype + guidance and notebook §5 authorize proposed strings despite production lock failure. Human judgments remain PC proposals, never treated as settled.
- STRUCTURAL AUTHORITY: SHIPPED_BASELINE F:1287–1309 preserves exact heading and scale. Remaining requirement is typed localized input; simulator fixtures must be labelled outside product frame. Selection accessibility retains typed position/selected tokens, never literal English product copy.
- STYLISTIC: copy-agent CSP rules override advisory playbook celebration examples per recorded persona standing resolution. Neutral facts; rating दर्ज is distinct from submission reaching its receiver. Receipt never uses रसीद (glossary reserves money proof). Result uses glossary परिणाम; check uses चेक; cancel uses कैंसिल. No guaranteed persistence, polling, response time, support availability or departure permission.
- STYLISTIC: semantic fidelity wins over compressing words to a misleading success claim. Body units target ≤50 Unicode code points; exit is one supplied slot with multiple short sentences, not extra layout semantics. Dynamic value fit is renderer responsibility and requires review.

## Input and reference record
Run-time answers supplied by parent: all input paths present; glossary yes/current package; CSP register; OUTPUT.md + LOG.md; procedural gates reused; draft-only adaptation. Sources read: full copy-agent.md; current package csp-personas.md v2.0; glossary.md; writing-playbook.md; Boundary Map README; SC_DRAFT, VS_DRAFT, MODULE_TEMPLATE_DRAFT, SLOT_KEY_MAP, PERSONA_BRIEF, SOLUTION_CONCEPT, MISSION_NOTEBOOK §3/§5, SHIPPED_BASELINE; structure HTML inspected. Operational/System Terminology v0.7 read flag-only. No separate locked document titled Wiom Copy/Text Guidelines located; playbook is available routed source, not falsely identified as that missing locked document. Historical optional LOCAL_PATH_REDACTED companion not supplied.

Terminology flag O-COPY-TERM: Operational Terminology §3 deprecates persona nickname and §5 distinguishes customer recharge from ISP renewal; glossary Usage Rule 7/persona retain earlier framing. No such term enters proposed product values; precedence remains owner-owned. System Terminology Exit means platform exit; product copy specifies this screen, avoiding collision. Do not rename required Module Template artifact under system terminology.


## C1–C37 check ledger
C1 PASS mechanical 48/48; C2 FLAG/strict unresolved pattern mapping PC; C3 PASS exact registry; C4 PASS prohibited strings absent; C5 PASS no Latin text after excluding typed placeholders; C6 PASS distinct states retained; C7 N/A no overrides; C8 PASS key/slot/MT trace in every row; C9 FLAG परिणाम glossary spoken familiarity requires review; C10 PASS no advice/should; C11 PASS no celebration; C12 PASS no new badge/banner, action labels only; C13 PASS; C14 PASS; C15 PASS all action phrases ≤5 words; C16 PASS PCs registered; C17 PASS placement explicit, recovery meaning PC retained; C18 PASS glossary-first; C19 N/A glossary present; C20/C21 review envelopes checked as code points, not invented hard limits, expanded placeholders pending; C22 FAIL/K0b source locks absent; C23 current file hashes logged below, no modifications by this lane; C24 PASS no human judgment settled; C25 PASS only OUTPUT/LOG written in run directory; C26 PASS authority recorded before output; C27 ADAPTED typed placeholders permitted by SC/user (not judgment answers); C28 FLAG per-row heuristic recorded, actual human test unperformed; C29 PASS explicit section CSP; C30 PASS CSP machinery retained, strict exceptions separately disclosed; C31–C37 N/A no customer/message/server-composed slots.

## Per-key audit
All 48 table rows: mentally read as short spoken CSP execution facts/actions; one intent and no emotional/financial reassurance. This is an agent heuristic, not a human Annu Bhaiya test. Review recovery wording and outcome terminology in particular. Every row records this limitation. Values scanned against ban list and Latin text, CTA word counts checked. No string pretends confirmed server behavior exists today: state fixture authorizes that result within simulation only.

Final: ADAPTED PROPOSALS COMPLETE; ORIGINAL STRICT FAIL; human acceptance/fit and source governance unresolved. No production/app/device/network tests run.


Input hashes at completion:
- SC_DRAFT.md: 7ce6019bec7f1b261e3bd350fa8c65e72440721b271258cfabb0e3ba877ceaf6
- VS_DRAFT.md: ef2ce784eb3d31d120072711b2b1d3fe6a90426500193c2f6c15104748662425
- MODULE_TEMPLATE_DRAFT.md: cd09cb5fded637e66d8d4910670c9f3af177134d6d9ab99d3644bb42139385c6
- SLOT_KEY_MAP.md: 4d6d541d8e3b221bcfecdf6a91d086783c4cb20c9831c03d1c1a0b64d0e1f4d5

Parent requested simulator-only illustrative required_step and empty selected with ARIA. AUTHORITY: parent user-adaptation message; SC typed placeholders. Added guidance without replacing canonical placeholder or declaring a real requirement. Required-step fixture expansion may exceed 50 code points; fit review flagged. A11y template revised to omit separator, meaning unchanged.

## I9 owning-lane repair — 2026-11-21T13:15:11.478285+00:00
Authority: parent requested W-02/W-04 revision under current proposal adaptation; WIOMS_WAY_SCORECARD W-02/W-04 and SC §2 unchanged. Preserved OUTPUT.v1.md and LOG.v1.md before editing. No policy decision, new key, new slot, eligibility, backend promise or final acceptance. W-01 PC retained. Exit now distinguishes navigation from actual on-site completion, without universal denial of departure. Default expresses opportunity to record experience; error states the practical question of permitted correction. Only three values changed.
- install.rating.exit.body: “स्क्रीन छोड़ने से काम कैंसिल या पूरा नहीं होता। ग्राहक के पास काम पूरा है या नहीं, यह अलग है।” (93 code points).
- install.rating.benefit.default: “आपका अनुभव भी दर्ज किया जा सकेगा” (32 code points).
- install.rating.benefit.error: “इसी रेटिंग में क्या बदल सकते हैं, यह जानें” (42 code points).
Quick checks: three replacement values contain no forbidden vocabulary or Latin text. Default/error ≤50 code points; exit body 93 within 80–100 review envelope. Its two sentence units are 45 and 47 code points. Registry table remains 48 rows, no changed placeholders. No render or human comprehension claim.

## Authorized storage/unsent refinement — 2026-11-21T13:36:47.806148+00:00
AUTHORITY: parent relayed coordinator authorization for exactly three affected semantic additions to SC/result slot; key names supplied explicitly, not invented by copy lane. Existing copy and logs archived as v2 before additions. PROPOSED only, no locks or backend capability claim. Owning spec lane must add the same keys, audience and conditions to SC/VS before consistency check; copy lane does not edit SC. Same flat result slot, no new surface.
Storage-read means previously submitted result cannot be read on this device; it does not mean server rejection or missing receipt. Storage-write branch is valid ONLY when failure occurs before any send; never use for uncertain delivery. Not-sent branch means connected but still unsent, explicit submit still needed; no automatic send promise. Help refers solely to existing help action, no availability/resolver promise.
- install.rating.result.blocked.storage-read: “इस डिवाइस पर पिछला परिणाम नहीं पढ़ पाए। दोबारा न भेजें। मदद लें।”; 64 code points; sentence units [39, 15, 8].
- install.rating.result.blocked.storage-write: “इस डिवाइस पर रेटिंग सेव नहीं हुई। भेजी नहीं गई। मदद लें।”; 56 code points; sentence units [33, 13, 8].
- install.rating.result.not-sent: “रेटिंग अभी भेजी नहीं गई है”; 26 code points; sentence units [27].
Checks: all three new strings no banned vocabulary/Latin words; all sentences ≤50 characters. Two combined strings exceed 50-character review guidance, flagged rather than stripped. Read instruction no-repeat is specifically authorized safety meaning, not generic advisory addition. 51 proposed rows; original 48 unchanged. Registry alignment deferred to owning spec edit; no strict PASS asserted.



---
## Source artifact: CODE_TRUTH_REPORT.md

# Code Truth — final rating completion

Evidence class: **CODE-DERIVED / CODE ONLY**. Read-only baseline `master` @ `1f4e642c386470c9febd0cb378f1312c0f473739`, commit 18 November 2026 18:30:54 +05:30; inspected 21 November 2026. This is the supplied baseline, not proof of the deployed build. Every abbreviated citation below resolves through the source index and is at this SHA. No network, app execution, APK or screenshots.

## Verdict

The final Home-labelled button submits rating before leaving. The client treats non-throwing POST completion as success, emits rating/completion analytics, clears resume cache and exits. The running wizard has a rating route; Home's RATING_PENDING action handler is not a reachable primary action because explicit suppression wins even with completed progress. Existing help opens a user-confirmed dialer. No inspected client contract establishes the proposed durable same-attempt result protocol. Backend behavior remains UNVERIFIED.

## Evidence

| Claim | Status | Evidence at baseline SHA |
|---|---|---|
| Selected action is rating, separate from happy-code verification | CONFIRMED | F:1331–1333; V:3280–3283; R:297–306 |
| Rating body contains rating only; POST returns Unit | CONFIRMED | A:126–128,341–345; R:303–319 |
| Rating success emits rating submitted and INSTALLATION_COMPLETED, clears cache, then callback | CONFIRMED | V:3285–3301. Event name is not independent proof of activation, access or payout |
| Rating failure routes parsed exception message to global toast | CONFIRMED | R:315–319; V:3303–3306,1265–1271 |
| submitRating has no in-flight guard; button has no loading/disable binding | CONFIRMED scoped absence | Complete function V:3272–3310 only guards ratingStars==0; complete button F:1329–1336. Search/read `isSubmitting`, `enabled`, `loading` in these ranges: no guard/binding. Concurrent calls are possible in this code; backend duplicate effects are not established |
| Selected stars are initially remember(0), separately copied into VM on tap | CONFIRMED | F:1281,1320,1332; V:3265–3269. No rememberSaveable or durable rating write appears in these ranges |
| Existing completed-step restore can select s33 | CONFIRMED | V:1000–1016,1197; graph-scoped VM and preference initialization N:759–777 |
| Home RATING_PENDING handler opens wizard, but primary eligibility suppresses it | CONFIRMED | H:97–104; C:181–217,318–333. Handler presence alone cannot establish reachability |
| Close saves current screen, not a rating operation receipt | CONFIRMED limited claim | V:1201–1204; N:692–704. Exact mutation recovery after process death is UNVERIFIED |
| Help callback tracks call event AND header opens Trustline dialer | CONFIRMED | F:1292; V:915–924; T:86–89; D:27–39. ACTION_DIAL asks user to place call; no resolver assignment or call completion is established |
| Rating completion does not directly trigger incentive popup | CONFIRMED client routing | N:667–675; comment assigns credit popup to credit-issued push, whose end-to-end path was not inspected |
| Authoritative receipt/result identity, freshness, safe replay and deduplicated side effects | UNVERIFIED | Current rating DTO/method A:126–128,341–345 carries neither identity nor typed result; R:312–319 reduces result to Unit or failure. No backend supplied |

Absence scope: inspected entire RateCustomerScreen and submitRating plus rating DTO/endpoint/repository branch; searched `rating|idempot|operationId|receipt` in InstallationViewModelNew and rating API references in core/network. No operation identity/receipt protocol appears in those exact rating paths. This is not a repository-wide or server absence claim. Shared interceptors/server implementation were not examined for deduplication.

## Current capability versus proposed dependency — routed, not designed

- Journey/renderer owner: running s33 and step-7 mapping exist; restored Home entry conflicts with explicit suppression (C:181–217). Prototype reopen is a proposed amendment, not shipped reachability. Workflow inventory's broad resume description cannot override this code.
- Platform/task/visibility owners: typed result, receipt distinction, durable identity, ordering/freshness, authorization changes, safe replay and downstream deduplication remain contract dependencies; Unit/error conversion does not provide them (A:341–345; R:312–319).
- Hierarchy/UI owners: the source is a flat rating surface and a separate existing exit sheet, not stacked bordered cards (F:1283–1339; E:45–111). Pending/unknown/partial/result surfaces are proposed additions.
- Help/resolution owner: a dialer route exists (D:27–39); task context transmission, offline call availability, completed-call outcome and terminal resolver are not proven. A help link alone cannot close J-RESOLVER.
- Measurement owner: existing completion event fires on rating API success (V:3290–3297); proposed ambiguity/recovery events and outcome measurements are not verified instrumentation.
- Architecture owner: docs/CLAUDE.md renderer and no-client-business-logic rules remain applicable; proposed schema-owned outcomes are not supplied by the inspected rating DTO.

## Documentation checked and limits

Read scoped docs/CLAUDE.md, install-flow/FEATURE_STATUS.md, relevant install Visual Spec v2.2.0 and foundation Component Registry v1.1. Status file describes older v3 drilldown/API-next history alongside later amendments; current API code takes precedence for this finding. Visual spec opening identifies a release-01 historical baseline; it is not runtime proof of this master SHA. Registry §§2.1/2.2 informed component lookup, not inference that the screen complies. Boundary Map and workflow inventory used as finding aids; actual source verified the rating/resume claims. No AGENTS.md was found in the scoped tracked file search. No broad deep-link/FPN/CT inventory undertaken; those routes remain J-ROUTES, outside this bounded final-rating proof.

## Open flags

- CD-NO-CAPTURE: no app/device run; CODE ONLY, no baseline PNGs.
- CD-SERVER: backend result/receipt/deduplication/authorization/freshness contracts unverified; backend source and approved contract evidence required.
- CD-REOPEN: code proves explicit Home suppression, not a working reopened route; owner amendment and later runtime verification required for proposal.
- CD-HELP: dialer exists; resolver and operational availability unverified.
- CD-DEPLOYED: supplied master dated November 18; deployed version and changes after this commit unverified. No remote fetch authorized.

## Milestones verified

Static evidence only: source chain from rating tap to POST and callback, Home suppression, step-7 mapping, dialer launch implementation established above. No observable runtime milestone verified.

## Failed / skipped

- Runtime/device/logcat, APK, screenshots: NOT RUN — endpoint explicitly interactive prototype + guidance, with no shared devices or production/network calls.
- Prebuild/compile/test gates: N/A — no app code changed and no build produced.
- Backend mutation/replay and downstream effects: NOT RUN / UNVERIFIED.

## Source index

- `F` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/FinalStepScreens.kt`
- `V` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/viewmodel/InstallationViewModelNew.kt`
- `N` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/navigation/InstallationNavGraph.kt`
- `R` = `APP_BASELINE/core/data/src/main/java/com/wiom/csp/core/data/repository/RealInstallationRepository.kt`
- `A` = `APP_BASELINE/core/network/src/main/java/com/wiom/csp/core/network/service/InstallationApiService.kt`
- `H` = `APP_BASELINE/feature/home/src/main/java/com/wiom/csp/feature/home/ui/InstallDrilldownBody.kt`
- `C` = `APP_BASELINE/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallDrilldownContent.kt`
- `T` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/LightTopBar.kt`
- `B` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/WizardCtaBar.kt`
- `E` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/ExitDialog.kt`
- `D` = `APP_BASELINE/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/util/TrustlineDialer.kt`
- `W` = `APP_BASELINE/core/common/src/main/java/com/wiom/csp/core/common/composables/WiomButton.kt`
- `K` = `APP_BASELINE/core/common/src/main/java/com/wiom/csp/core/common/theme/WiomTokens.kt`



---
## Source artifact: MEASUREMENT_SPEC.md

# Measurement Spec — final rating, same-attempt uncertain result

Status: PROPOSAL, prototype + guidance only. No measured user outcomes, locked metrics, tracking implementation or production readiness claim. Entry uses MISSION_NOTEBOOK §5's explicit adapted concept selection; original confirmation package is not manufactured. Sources: SOLUTION_CONCEPT, Cost/evidence criteria; DIAGNOSIS; PERSONA_BRIEF §5/§8; notebook §3; JOURNEY_MAP §§3–6; SC_DRAFT §3/§4; CODE_TRUTH_REPORT (baseline SHA 1f4e642c386470c9febd0cb378f1312c0f473739). No frozen leading-metric proof was supplied; definitions below preserve concept proposals, not a new locked leading metric.

## 1. Success definition

Production cohort C: each distinct logical final-rating intent at its first locally captured submit, before network outcome, keyed to authorized install task + business attempt. Repeated taps, delivery retries, reopen and cross-device delivery remain one member. Offline, unknown, restarted, cancelled and reassigned cases remain in C. Identity mapping and durable local capture/upload are unverified (ME-DENOMINATOR); missing telemetry must be reported as missing, not retrospectively excluded.

| Proposed measure | Numerator / denominator or observation set | Interpretation |
|---|---|---|
| Safe resolution | C members with verified correct terminal disposition and no duplicate effects / all C at declared cut | Requires backend audit joined to attempt; client success event insufficient |
| Recorded rating share | C members authoritatively recorded once / all C | Separately report valid cancellation, reassignment/supersession, verified rejection, unresolved/unknown and incorrect/duplicate effects; reconcile categories under owner taxonomy |
| Unresolved share | C members without verified terminal disposition / all C | Escape is not resolution; retention/observation cut must be declared before exposure |
| Comprehension | Unprompted participant-scenarios with correct status AND permitted next action AND correct on-site-work interpretation / all assigned participant-scenarios | Separately report not completed/unassessable scenarios, never silently drop them; owner-operator and Admin strata |
| Time to correct understanding | First tap to independently assessed correct interpretation/action across all assigned participant-scenarios | Report unresolved/censored cases and count alongside duration distribution; no success-only timing claim |
| Burden diagnostics | Re-submission actions and routine status/help requests per C member; age distribution for all unresolved C members | Distinguish read-only checks from mutations, dialer launch from completed call |

Baseline, sample size, observation cut/window, effect target, named study/analytics owner and read date: UNKNOWN, to be set before any study. Match app version, role, network condition and booking group; record incoming mix. Operational attribution needs suitable controlled exposure, not a prototype or before/after anecdote.

## 1b. Guardrails

| Guardrail | Metric and denominator | Proposed stop-line / status |
|---|---|---|
| False success | Incorrect recorded-success displays / all result displays, with affected intents / C | Any observed false-success stops candidate for repair, carried from concept; ME-STOPLINE pending decider confirmation |
| Duplicate downstream effects | Intents with duplicate plan/payout/refund/message effects / C | Any duplicate financial mutation stops candidate, carried from concept; other thresholds unknown, ME-STOPLINE |
| Lost or unauthorized work | Lost captured intents, unauthorized replays, or wrong-assignee disclosures / C, each separately | No numeric tolerance invented; ownership and cut unknown |
| Status-check safety | Checks causing mutations or happy-code-attempt consumption / all status checks | Proposed zero allowed by SC INV-3; engineering invariant, not an observed rate |
| Remaining work/service protection | Participant-scenarios wrongly implying site departure / assigned scenarios; intents with blocked usable service or urgent-work interruption / C | No baseline or acceptable swing established; ME-STOPLINE |

## 2. Proposed funnel, not a currently observable production funnel

All proposed events below are ME-EVENT-TRUTH until implemented and verified. Use branch-specific rates; do not force unknown/rejection/partial into a success-only linear path. No wizard `screen_viewed` assumption.

| Journey state/edge | Entry definition | Proposed event / element under observation |
|---|---|---|
| default → loading | Explicit eligible final-rating submit locally captured | `rating_submit_requested` / primary submit |
| loading → receipt/unknown/offline/error/partial/success/blocked | A new disposition is actually presented | `rating_result_presented` / result slot; transport observation kept distinct from authoritative outcome |
| unknown/receipt/offline/stale/unavailable → loading | User requests supported authorized read-only reconciliation | `rating_result_check_requested` / primary check or refresh |
| reopen → lookup → disposition | Same authorized attempt recovered without mutation | `rating_attempt_resumed`, then result event / resumed result surface |
| any state → exit sheet → work or Stay | Deliberate escape or dismissal | `rating_exit_chosen` / existing exit boundary; does not close C |
| error → correction/safe replay; partial/blocked → required step | Supported authorized next action selected | `rating_next_action_selected` / sole primary location |

Each row identifies a design element to investigate. Loss between events alone cannot attribute causality to that element: telemetry loss, network and backend faults are competing explanations. ME-ATTRIBUTION remains open until research and system evidence distinguish them; no redesign to manufacture attribution.

## 3. Event/property contracts

Naming extends `AnalyticsTracker.kt:187–192` “Install funnel — Phase 2 completion gaps + mid-step actions”; existing `INSTALLATION_COMPLETED` is at line 155. English snake_case values, uppercase constants, scalar String/Int/Long/Boolean properties. No rename proposed; do not change legacy semantics silently.

Common proposed contract P: `event_id:String:durable emitter`, `attempt_id:String:agreed opaque logical-attempt mapping`, `task_ref:String:authorized opaque task mapping`, `schema_version:String:contract`, `app_version:String:build`, `role:String:authorized context`, `entry_source:String:navigation`, `operation_kind:String:submit/lookup/navigation`, `occurred_at_ms:Long:device clock with provenance`, `result_version:String:authoritative response when present`. Keep unavailable fields explicitly unknown; never manufacture identity or server timestamps. Preserve registry screen/module/funnel context only when actually populated; verify exact keys before wiring. Do not send names, phone numbers, happy codes or free-text server errors.

| Event | Status; properties beyond P | Fire point / tracker evidence |
|---|---|---|
| `rating_submitted` | Existing; current payload must be retained and inventoried before extension | CODE_TRUTH_REPORT V:3285–3301 confirms source call on non-throwing rating POST; runtime delivery unverified |
| `installation_completed` | Existing; current payload must be retained and inventoried before extension | Same source block; not independent evidence of task authority, activation, working service or payout |
| `rating_submit_requested` | New; `stars:Int:local selection`, `delivery_observation:String:transport` | Durable first capture before send; repeated taps tracked separately without new C member |
| `rating_result_presented` | New; `presentation_state:String:SC state`, `truth_kind:String:receipt/result/local_observation`, `freshness:String:source`, `disposition:String:authorized source`, `required_step_present:Boolean:schema` | After actual render of changed disposition, including uncertain and terminal; dedup by event_id, retain meaningful state changes |
| `rating_result_check_requested` | New; `check_trigger:String:user/reopen`, `write_permitted:Boolean:source` | Immediately before read-only lookup; never counts as submit |
| `rating_attempt_resumed` | New; `recovery_origin:String:authorized recovery source` | Only after same attempt identity recovered; failed recovery emits result unavailable/blocked without invented identity |
| `rating_exit_chosen` | New; `choice:String:stay/leave/dismiss`, `presentation_state:String:current state` | Existing exit boundary action; navigation only |
| `rating_next_action_selected` | New; `action:String:correct/safe_replay/required_step/work/help`, `authorization_basis:String:source code` | Actual selected permitted action; help launch not call completion |

Proposed contracts serve CleverTap and Firebase-compatible scalar types. Neither tracker console was inspected; dual delivery is NOT established. The funnel doctrine's FN-05 finding aid warns that historical DI bound CleverTap only and Firebase was dormant; verify current binding before asserting either sink. Source event calls establish code wiring only. Backend correctness ledger is a separate required instrument: join opaque attempt, canonical terminal disposition/version and each side-effect identity/result; analytics ingestion must never control replay or reconciliation.

## 4. Comprehension gate

Proposed moderated study: slow response, receipt-only, lost response/reopen, offline ambiguous-send, correctable versus terminal rejection, partial required on-site work, stale/conflicting response, cancellation/reassignment. Use Hindi small-screen presentation and stratify owner-operators/Admins; no actual participants tested.

Research ledger events (study records, not new app screens): `rating_scenario_exposed` establishes Reach; `rating_interpretation_assessed` records unprompted status/next-action/on-site-work answers against the fixture truth; `rating_scenario_action_observed` records correct permitted behavior. Completion, quiz completion, taps and dwell never establish understanding. A scenario passes only if all three meanings are correct without prompting; ambiguous or missing answers do not pass. CCR = passing participant-scenarios / all assigned participant-scenarios, with unassessable count separate. The agent contract's Samajh ≥90% is a proposed comprehension review gate here, not a baseline-derived target, product lock or result. Decider/research owner must ratify protocol, sample and gate before use. No comprehension quiz is added to the production flow.

## 5. Instrument-before-ship checklist — future guidance only

- [ ] Verify current event registry payloads, DI bindings and console arrival for every intended tracker; verifier: operator.
- [ ] Establish durable first-submit cohort identity, capture/upload and deduplication across offline/restart/device cases; verify missing-event accounting; verifier: operator.
- [ ] Demonstrate proposed events on every Journey branch without `screen_viewed` reliance; preserve legacy event continuity; verifier: operator.
- [ ] Join same-attempt backend dispositions and downstream effect ledger; prove lookup consumes no happy-code attempt and performs no mutation; verifier: operator.
- [ ] Verify cancellation, assignment loss, stale/late result and closed-Home recovery authorization against real app/backend; verifier: operator.
- [ ] Ratify study protocol, baseline, window, target/stop-lines, named owners and shared test calendar before exposure; verifier: operator.
- [ ] Collect unprompted comprehension and permitted-action observations, with all assigned scenarios accounted for; verifier: operator.

Prototype checks can establish simulator transitions, disabled repeats, escape behavior and fixture consistency. They cannot establish durable production identity, backend deduplication, actual Home reachability, tracker delivery, working service, real comprehension or operational lift.

## 6. Open flags and accounting

ME-EVENT-TRUTH: all new instrumentation and all runtime delivery unverified; legacy source calls only verified through CODE_TRUTH_REPORT. ME-DENOMINATOR: canonical identity, first local capture/upload completeness and observation cut absent. ME-STOPLINE: concept-derived stop conditions and proposed comprehension gate await decider. ME-OWNER/ME-WINDOW/ME-BASELINE: named owners, baseline, target, sample and window unknown. ME-CALENDAR: no shared test calendar consulted. ME-NAMING: proposed extensions require analytics registry owner review. ME-ATTRIBUTION: events alone cannot prove one-element causality. ME-LEADING-PROOF: no frozen leading-metric artifact supplied. Carry CD-SERVER/CD-REOPEN/J-RESOLVER; measurement does not close them.

Completed: bounded measurement proposal, source-call citation, proposed event/property/funnel/comprehension/guardrail definitions. No experiment, user research, app, device, network, backend or tracker console executed. All app build rules/tests N/A: documentation only. Only MEASUREMENT_SPEC.md written; no other lane edited, no subagents spawned.

Boundary/source accounting: read `00-shared/rulebook/README.md` (Boundary Map) in full; used it as routing index only. Read workflow-inventory's install-execution-wizard entry and workflow-funnel-doctrine §5 targeted FN rows as draft finding aids. Binding measurement obligations cited here come from `02-implementation-design-agent/agents/measurement-agent.md` R1–R6 and its output contract, read verbatim. The historical tracker-binding caveat is not upgraded to current runtime fact. Customer acquisition/First Recharge spine is N/A to this CSP final-rating subflow. Baseline was the coordinator-supplied local SHA; no remote origin refresh under the explicit no-network scope.



---
## Source artifact: CHECKS.md

# Executed local checks

2026-11-21T13:16:12.698Z · 47/47 executed assertions passed after one rendering repair. Playwright Chromium headless; external routes blocked. No Android/backend runtime.

Initial first-draft test stopped at exit sheet: scrim intercepted actions. Preserved first-draft artifact and evidence. Repair set overlay bounds and sheet stacking above scrim, then complete suite reran.

Covered: normal/repeated activation, lost response/result check, reload same attempt, no-send offline/reconnect/explicit same-attempt replay, receipt-only, delayed, stale/unavailable, permission/reassignment/cancellation, required remaining work, terminal/correctable rejection, empty/prolonged unknown, offline after delivery, preserved exit, conditional reopen, old result ordering, zero happy-code validation calls, no JS errors.

Five fixtures reviewed at100% and130%: no horizontal clip, CTA overflow or body overflow recorded. These are HTML geometry assertions, not human comprehension or Android accessibility evidence. Screenshots are actual local HTML renders.

Evidence: evidence/check.cjs and check-results.json. No claim of duplicate server effects prevention; writes ledger is simulator transport count. No production delivery, payout/refund/message or customer-service effect exercised.

Affected-change run: revised3copy keys from independent values review, added corrupt-recovery fail-closed check and static12frame check;47/47passed. Four exit screenshots capture default/unknown/partial/success.

Final affected-check additions: reconnect restores read-only phone action without mutation; rejected/not-accepted results survive reload under same identity. Current final result:47/47 at 2026-11-21T13:32:19.567Z. QA independently inspected source and test records, not an independent browser rerun.


# External-review repairs — candidate Y

Completed 2026-11-21T13:46:00.287714+00:00. Root's frozen review-submitted-v1 and first-pass scores remain untouched. Previous finalized manifest/prototype/source preserved in pre-external-repair/. No original full-stage restart or human acceptance claimed.

## Finding reconciliation
- Stored-record read failure: current pre-feedback catch already blocked writes after own corruption repair; now independently-injected getItem exception was actually executed. Verified blocked storage-read with zero delivery/no new ID after attempted selection/submit. Added truthful Hindi copy from copy owner. Malformed JSON covered by main suite; mismatched local fixture scope also fails closed. Fixture scope is not production identity/authorization proof.
- Reconnect: earlier correction verified again. Known-unsent now remains unsent on reconnect/read-only lookup, never called rejected; only explicit same-attempt submission sends it.
- Terminal/correctable/empty reload: earlier typed lookup repair retained; main regressions pass for rejection cases.
- Keyboard: star activation restores focused star; Arrow keys/Home/End select with roving radio focus; Tab proceeds to primary, not star1.
- Freshness: confirmed rating remains, with separate existing stale/unavailable localized qualifier when source freshness degrades. No invented timestamp. Older outcome versions still cannot erase confirmation.
-360px viewport: removed outer phone gutter at narrow width; actual document scrollWidth≤360.
- Pre-send storage-write failure: no delivery, explicit device-save/no-send Hindi guidance.

Copy owner added3proposed keys; spec owner synchronized SC/resultslot map. Existing48labels unchanged, total51. No new container or production API.

## Actual checks
Targeted external-finding suite14/14 passed at 2026-11-21T13:38:13.980Z; main suite47/47 passed at 2026-11-21T13:38:40.560Z. Chromium headless, blocked external requests. Scripts/results in evidence/external-repairs.cjs, external-repair-results.json, check.cjs/check-results.json. Inspected actual storage-read crop; mobile/storagewrite captures preserved. This is operator-run local evidence, not root independent recheck or Android/backend proof.

## Remaining
Root targeted independent recheck pending; final human acceptance pending. Existing formal original-package HOLD and production contract/deployed/runtime/comprehension limitations unchanged. No known remaining actionable finding from this external list after targeted tests.

## Incremental accounting
Approximately11minutes since follow-up receipt (exact coordinator dispatch time not available). Visible source/tool text roughly8k–15k tokens; produced semantic code/doc/copy roughly4k–8k tokens, plus programmatic/copy repetition excluded. Copy/spec followups narrowly scoped; billing unknown. No new human question, source-repo edit, network API, device, APK or publication.



---
## Source artifact: WIOMS_WAY_SCORECARD.md

# Wiom’s Way — I9 affected-change recheck

21 November 2026. Scope: the copy-owner changes to `benefit.default`, `benefit.error` and `exit.body` only, plus actual updated HTML captures. Prior full review is preserved in WIOMS_WAY_SCORECARD.v1.md. This remains an ADAPTED prototype + guidance proposal, not strict original SHIP or accepted production copy. Unchanged findings are carried rather than claimed re-audited.

| Pillar | Verdict | Evidence and implication |
|---|---|---|
| 1. हिंदी ही हम हैं | ⚠️ Almost | Updated strings remain Hindi-primary. Default now says “आपका अनुभव भी दर्ज किया जा सकेगा”; error says “इसी रेटिंग में क्या बदल सकते हैं, यह जानें”. Both are understandable review proposals. W-01 remains: abstract result language and generic recovery route require actual spoken comprehension and route-specific owner review. |
| 2. गर्मजोशी | ✅ Wiom | Updated exit says “स्क्रीन छोड़ने से काम कैंसिल या पूरा नहीं होता। ग्राहक के पास काम पूरा है या नहीं, यह अलग है।” It explains the distinction without blanket denial of permission. Default, unknown, partial and success captures all show this calmly with deliberate Stay/work options. W-02 closed for this proposal. |
| 3. भरोसा पहले | ✅ Wiom | Exit preserves non-cancellation/non-completion and separates customer-site work; it makes no recovery promise. Earlier receipt/result and precise-rating truth assessment is carried. W-03 remains a production dependency, not proven backend behavior. |
| 4. फ़ायदा पहले | ✅ Wiom | Default now communicates that the CSP’s experience can be recorded, before asking for stars or submission. Error frames the benefit as understanding available changes, without promising earnings, resolution or permission to replay. This is a modest, supportable benefit within the existing narrow contract. W-04 closed for proposal review; terminal rejection still controls whether any change is allowed. |
| 5. कोई दोष नहीं | ✅ Wiom | Changes introduce no blame or pressure. Exit explains consequences without accusing the CSP. Earlier no-blame finding is carried. |
| 6. सकारात्मकता | ✅ Wiom | Exit removes the avoidable permission denial. Necessary negatives retain truthful consequences. No forced celebration or invented reassurance is needed on this CSP execution surface. W-02 closed. |
| 7. परिवार | ✅ Wiom | Revised exit keeps customer-site completion separate from navigation. In the partial-state capture the explicit outstanding requirement is visible behind the sheet; success still only claims the rating was recorded. Earlier customer-interest assessment is carried; actual requirement naming remains conditional. |

## W flags and routing

| Flag | Status | Owner and evidence needed |
|---|---|---|
| W-01 — Hindi clarity | OPEN / carried | copy-agent + language-agent + research owner. Carry PC-COPY-RECOVERY/COMPREHENSION: establish actual recovery-route meaning and unprompted interpretation of status, next action and departure distinction. No participant evidence or terminology authority added by this recheck. |
| W-02 — Exit agency and warmth | CLOSED for prototype proposal | Copy owner changed the exact exit key; inspected actual `exit-default.png`, `exit-lost.png`, `exit-required-step.png`, `exit-normal.png`. New wording separates screen navigation from customer-site completion without asserting unconditional refusal. Human interpretation is still part of W-01; source semantic authority remains with Journey/spec owner. |
| W-03 — Conditional trust | OPEN / carried | platform/task/visibility + code-truth; operator tracks CD-SERVER, CD-REOPEN, J-RECOVERY/J-RESOLVER and J-HELP. Authorized durable recovery, read-only lookup, terminal continuity and operational help must be established before production use. No mock proves them. |
| W-04 — Benefit before action | CLOSED for prototype proposal | Copy owner’s exact default/error strings now convey recording the CSP’s experience and understanding permitted changes. Default placement inspected in `default-phone.png`; error wording reviewed from OUTPUT only, not an error-state screenshot in this limited recheck. Do not reinterpret the error benefit as permission to change a terminally rejected rating. |

## Overall verdict

**यह Wiom है — as a conditional prototype proposal.** The affected values concerns W-02 and W-04 are addressed. W-01 and W-03 remain explicit review/integration dependencies; this verdict does not assert human comprehension, production capability, final copy acceptance or a strict SHIP pass. No customer-read/message keys were introduced, so no W-10 customer-read ship clearance is claimed.

## Accounting

Read the exact three revised OUTPUT keys and prior scorecard; visually inspected five actual local HTML captures (four exit states plus default). Coordinator reports 43/43 assertions passed; this lane did not rerun or independently audit those tests. No broad repeat audit, network, app/device run, backend access, participant study, opponent material or subagent. Only WIOMS_WAY_SCORECARD.md written; no copy/spec edits. Runtime billing/token accounting unavailable.



---
## Source artifact: QA_REPORT.md

# QA Report — final rating recovery

## Verdict: HOLD (strict original package)

Conditional prototype verdict: suitable for review after the targeted rejection-reopen defect below is repaired and checked. This is an ADAPTED interactive prototype + guidance assessment, not production acceptance, Gate V, APK verification or strict original-package SHIP. The requested bounded pass does not constitute the full doctrine audit.

## Findings

Authority root: `wiom-builder-documents/Wiom Unified Design Builder (C+I) V2.0/Implementation Design Agent/csp-design-builder/`.

| id | check | severity | finding and exact evidence | authority | owner |
|---|---|---|---|---|---|
| QA-01 | F-D/F-P | S1 strict only | Equivalent concept/persona inputs are explicitly ADAPTED. PERSONA_BRIEF contains only fears and assumptions, not nine original sections; notebook §5 does not fabricate original confirmations. User endpoint authorizes proceeding as a proposal, not claiming strict conformance. | `02-implementation-design-agent/agents/design-qa-agent.md`, F-D/F-P | implementation operator |
| QA-02 | F-C | S1 strict only | LOG.md opening records production FAIL/K0b because inputs are not LOCKED/PASS. OUTPUT is explicitly proposed. | Same QA contract F-C: recorded copy FAIL is upstream S1 | spec-author/SoT owners |
| QA-03 | F-VR/X11 | S1 strict only | SHIPPED_BASELINE says CODE ONLY and no captures. Neither HTML phone crops nor source descriptions establish shipped visual parity. | `02-implementation-design-agent/skills/visual-render/SKILL.md` §10 VR-C7; QA X11 | code-truth / visual-render |
| QA-04 | F-J/X1 | S2 | Existing exit boundary is mapped in hierarchy/components but omitted as separate Journey screen inventory; package opening and H-EXIT-ID disclose this. No claim that every formal screen set is complete. | QA F-J/X1 and design-lane output consistency contract | journey-agent |
| QA-05 | prototype state fidelity | S2, repair pending | In `visuals/simulator.js`, reopen() and recoverFromStorage() replace a permitted saved terminal/correctable rejection with unknown and call check(). check() has no rejected/not-accepted branches in the inspected version, falling through to unknown. Known rejection and its permitted action disappear after reopen. SC_DRAFT §4 explicitly distinguishes these dispositions. This is source-confirmed; no independent browser reproduction claimed. | visual-render §6/§7 fidelity to specified state, QA cross-stage consistency mandate; SC_DRAFT §4 is the artifact compared, not an independent doctrine | visual-render / simulator owner |
| QA-06 | full audit completeness | S1 strict only | This bounded review did not independently execute every full F/X check or read all cited DS/motion authorities. An exhaustive strict PASS would therefore be unsupported. | QA hard rule R3 | design-qa-agent |
| QA-07 | package freshness | S2 | DESIGN_PACKAGE opening still says I9 affected recheck and I10 pending, while current WIOMS_WAY_SCORECARD has completed the recheck. Notebook §8 also retains “baseline pending clone” despite completed code-only baseline. Refresh assembly/status before delivery. | QA X8; mission-notebook lane contract listed in closed authority item 1 | implementation operator |

## Checks run and limits

Statuses below distinguish limited inspection from full certification. NOT VERIFIED is intentionally not a fabricated PASS or N/A. I11/I12 are outside endpoint per notebook §4 and its 12:42 entry.

| Check | Result in this pass |
|---|---|
| F-D | FAIL strict: adapted equivalent inputs; QA-01 |
| F-P | FAIL strict: nine-section contract absent; QA-01 |
| F-J | Partial; known inherited exit inventory gap QA-04; full state audit NOT VERIFIED |
| F-H | Partial: inspected default slot order and single-primary contract; exhaustive state/intents audit NOT VERIFIED |
| F-U | NOT VERIFIED against every cited DS source; no invented DS verdict |
| F-SA | Partial: SC DRAFT stamp/sections and typed semantic registry inspected; full four-file trace NOT VERIFIED |
| F-AT | No artifact; attention stage not separately recorded as run in notebook §4/I1 flags. N/A to absent file per conditional check; unresolved J-ATTENTION retained |
| F-CM | No artifact; not separately run in notebook §4; N/A to absent file per conditional check |
| F-ME | Partial: denominator and source-limited proposal visible; complete event audit NOT VERIFIED |
| F-CD | Partial: SHA/code-only/capture limitations inspected; independent complete source re-forensics NOT VERIFIED |
| F-VI/F-ST | No artifacts/stages in notebook §4; N/A to absent files per conditional checks |
| F-M | Motion file present; exhaustive locked-doctrine validation NOT VERIFIED |
| F-C | FAIL strict from LOG opening; 48 proposed runtime labels and revised keys inspected |
| F-VR | FAIL strict VR-C7; three actual phone crops inspected; VR-C1–C6 full DOM audit NOT VERIFIED independently |
| F-BASE | Source baseline present with commit and section tables; missing capture explicitly CD-NO-CAPTURE (S2 under F-BASE) |
| F-W | PASS limited document-format check: seven pillars, overall conditional verdict and owned W flags present |
| X1 | Partial; known exit inventory gap QA-04 |
| X2/X3 | NOT VERIFIED exhaustively |
| X4 | NOT VERIFIED all envelopes; three inspected captures show no visible clipping |
| X5 | NOT VERIFIED entire ledger; sampled material flags are disclosed; no silent-drop allegation made |
| X6 | No TERM_RULING artifact; N/A per conditional check and notebook §4 stage scope |
| X7 | NOT VERIFIED full persona-source match |
| X8 | Status freshness issue QA-07; no claim all stage staleness rules audited |
| X9 | No ATTENTION_SPEC; N/A per conditional check and notebook §4; J-ATTENTION remains open |
| X10 | Adapted conceptual input, no fabricated confirmed CE ledger; strict trace NOT VERIFIED |
| X11 | FAIL strict capture comparison unavailable; QA-03 |

## Actual visual and semantic evidence

Viewed `evidence/default-phone.png`, `uncertain-phone.png`, and `exit-default.png`. The inspected default retains heading, scale, five-star row and one bottom CTA; uncertain state says the rating's recording is unknown and offers read-only checking; exit sheet presents stay/work choices and separates screen exit from customer-site completion. No visible clipping in these three 360×720 crops. This is HTML-only evidence, not Android or enlarged-text certification.

Read `visuals/simulator.js` and `visuals/labels.json`; the latter has 48 labels, with revised default benefit, error benefit and exit-body values matching current OUTPUT. Inspected existing `evidence/check-results.json`, timestamp 2026-11-21T13:31:35.883Z. Its passing records are operator-executed evidence, not tests rerun by this lane. Reconnect fix and new checks were being finalized during review; final artifact update must be reported separately.

## Routed to wioms-way

Current scorecard closes W-02/W-04 for proposal review and carries W-01 comprehension and W-03 production contracts. QA does not re-adjudicate warmth, values or untested participant understanding. No new values finding.

## Scope record

Read the original QA definition and Boundary Map; targeted current package/source excerpts and the three images above. No opponent material, scoring, network, device execution or subagents. No package edits: only this report. Source-token estimate unknown; no billing/token-usage claim.

## Affected-change recheck — final

QA-05 CLOSED for the local prototype: re-read `visuals/simulator.js:76–78`; explicit rejected→terminal, not-accepted→correctable (safeReplay retained), and empty→empty mappings now precede fallback unknown. Inspected refreshed `evidence/check-results.json` at 2026-11-21T13:32:19.567Z: 47/47 operator-executed assertions pass, including terminal and correctable rejection reopen tests, each retaining attempt identity and writes=1. This lane inspected those records; it did not execute them independently.

**Final conditional prototype verdict: PASS FOR REVIEW**, with disclosed production dependencies and formal original-package limitations above. No remaining actionable prototype blocker found in this targeted pass. Strict package verdict remains **HOLD**; QA-07 status/assembly refresh remains a delivery housekeeping action. The earlier QA-05 pending text is historical and superseded by this recheck.
