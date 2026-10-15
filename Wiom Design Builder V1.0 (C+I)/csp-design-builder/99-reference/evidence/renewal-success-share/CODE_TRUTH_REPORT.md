# Code Truth — renewal-success-share (stage 0)

Probed: `wiom-csp-app-jul28` local copy (Aug 27, 2026). Recorded by the operator from the stage-0 evidence probe.

## Verdict
"Renewal" in this app = renewing a CUSTOMER connection's plan on the CSP's third-party ISP portal — not the CSP's own account. Two shipped flows exist; the manual one (this scenario) ends in a dialog today because a full-screen success page was deliberately deleted in design review. Share mechanics exist; an acknowledgement artifact does not.

## Evidence
| claim | status | evidence (file:line) |
|---|---|---|
| Manual flow = batch commission claim: CSP confirms "I collected money"; BE releases commission. Explicitly "not renewing plans" in-app — the renewal itself happens on the portal | CONFIRMED | docs/features/recharge-batch-flow/ISP_Recharge_Visual_Spec_v1.1_LOCKED.md:54; feature/recharge/.../RechargeApiService.kt:13-26 |
| Agentic flow exists separately: BE logs into CSP's saved portal, triggers renewal, polls ticket | CONFIRMED | feature/recharge-automation/.../RechargeAutomationResponses.kt:82-152 (POST …/renewal/trigger, GET isp/api/v1/renewal/ticket/{ticketId}); RechargeAutomationRepository.kt:80 |
| Flow routing: home feed `renewal_flow_type` — STANDARD_FLOW (manual) vs AUTO_RECHARGE_FLOW | CONFIRMED | feature/home/.../HomeScreen.kt:237,466; HomeUiState.kt:23; HomeViewModel.kt:959 |
| A full-screen recharge success screen (CommissionReleasedScreen) was built and DELETED in design review 2026-04-14 as redundant; terminal surface today = CommissionSuccessDialog (green check + "बढ़िया!" + amount) | CONFIRMED | docs/features/recharge-batch-flow/FEATURE_STATUS.md ("Full-screen success removed"); feature/recharge/.../RechargeCustomerListScreen.kt:283,408 |
| Automation success = in-flow SUCCESS step with ConfettiOverlay GIF + SuccessBottomBar (count + commission) | CONFIRMED | RechargeAutomationInProgressScreen.kt:85,345-357,364-416,1084-1103 (R.raw.recharge_success_confetti) |
| Full-screen success precedents elsewhere: RecoverySuccessScreen, OnboardingSdSuccessScreen, DeliveryConfirmScreen (API-driven success animation) | CONFIRMED | feature/netbox/.../RecoverySuccessScreen.kt; DeliveryConfirmScreen.kt:100-130 |
| Share mechanisms: direct WhatsApp intent (ACTION_SEND image+text, setPackage com.whatsapp, FileProvider, clipboard fallback) in installation; wa.me universal link + branded WhatsAppShareButton in pathshala. No system share sheet; no compose-to-bitmap screenshot share | CONFIRMED | feature/installation/.../IspAccountActions.kt:88-158; feature/pathshala/.../PathshalaScreen.kt:163,465-494; greps: ACTION_SEND/createChooser/wa.me/screenshot |
| Server schema knows renewal: Constitution defines RENEWAL_DUE / RENEWAL_OVERDUE task states; renewal = priority Level 3 "continuity maintenance", never suppressed; Batch Block card type; Renewal/रिन्यूअल icon in Component Registry | CONFIRMED | docs/features/foundation/Constitution_v2.1.md:317-318,45-69,183,202; CSP_App_Component_Registry_v1_1.md:354 |
| Acknowledgement/receipt artifact: none. No transaction ID rendered on any success surface; no PDF/receipt/share-receipt code. `rechargeTicketId` and `rechargeReferenceId` exist in the DATA layer only, never surfaced | ABSENT | greps receipt/transactionId/txn/invoice/pdf — only NetBox confirm-receipt (different concept); RechargeAutomationResponses.kt:20-191 (ticket id data-only); SuccessBottomBar renders count+amount only |
| Portal link-out precedent: installation S11 opens portal URL via ACTION_VIEW (placeholder URL!), dialer, or WhatsApp-details path | CONFIRMED / DORMANT (placeholder) | feature/installation/.../IspAccountActions.kt:40 (DEFAULT_PORTAL_URL = google.com placeholder), 51-69 |

## Implications routed
- journey-agent: the deleted-success-screen precedent means this page must earn existence through the share-acknowledgement job, or fold into the existing dialog + share action.
- journey-agent: two renewal flows share the moment "renewal completed" — scope which flow(s) this page serves (STANDARD_FLOW manual return is the stated scenario).
- ui-elements-agent: no receipt/acknowledgement card component exists anywhere — expect a GAP.
- motion-agent: shipped confetti on the automation success conflicts with wiom-motion A6.4/D-4 (celebration motif on money surfaces) — flag, don't copy.
- spec-author-agent: `rechargeTicketId` already flows through DTOs — an acknowledgement reference number needs no new backend field, only surfacing.
- comms-agent: WhatsApp direct-intent and wa.me patterns both shipped; image+text share (FileProvider) is the richest precedent for an acknowledgement.

## Open flags
- CD-STALE: probe ran on the jul28 local copy; remote main may have moved (~1 month). Re-verify file:line anchors before build.

## Pre-build verification (Aug 31)

Verified against **origin/main @ a6713d12** (2026-08-27, "Merge pull request #602 … constitution-v2-2-cancel-rule"), fetched 2026-08-31 in the `wiom-csp-app-jul28` clone. Staleness proof: `git diff --name-only 4979bd21..a6713d12` touches only 3 CI workflow YAMLs + `docs/features/foundation/Constitution_v2.1.md` — **zero `.kt` files** — and the jul28 working tree is clean at 4979bd21, so every Kotlin citation below is byte-identical on origin/main. Docs verified via `git show origin/main:<path>` directly. **CD-STALE: CLOSED** for this pass.

### Verdicts

| item | verdict | one-line evidence |
|---|---|---|
| 1. CD-STALE anchor refresh | **CONFIRMED** (2 doc-line shifts, 1 shape precision — below) | diff 4979bd21..a6713d12 = CI + Constitution only; all Kotlin anchors re-read in place |
| 2. Help destination (support module) | **CONFIRMED — viable** | `SUPPORT_GRAPH_ROUTE = "support_graph"` SupportNavGraph.kt:11; registered AppNavGraph.kt:938; cross-feature navigations exist today |
| 3. CM-ROUTE (E2 batch-card tap + deep link) | **CONFIRMED** for tap + CT-push path; one dropped-route behavior on the external-URI path | HomeScreen.kt:463-472 tap → `recharge_graph`; MainActivity.kt:229-234 external PageName → falls to HOME |
| 4. ME-EVENT-TRUTH-1 (push analytics) | **CONFIRMED — the spec's flag is accurate** (`pn_delivered` CT-path-only; BSN path fires nothing) | WiomFirebaseMessagingService.kt:690 raw pushEvent, reachable only behind `ctInfo.fromCleverTap` :141 |

### 1. Anchor refresh detail (all @ a6713d12 unless noted)

| claim | status | evidence (file:line @ a6713d12) |
|---|---|---|
| Release endpoint + request DTOs unchanged | CONFIRMED | feature/recharge/src/main/java/com/wiom/csp/feature/recharge/data/remote/RechargeApiService.kt:11-26 (`releaseCommissionBatch` :23-26 returns raw `ResponseBody`) |
| **Release response shape — weaker than the VS §8.5 paraphrase**: client parses NOTHING. Repo stringifies the whole body into `ReleaseCommissionResult(message = r.string())`; `totalAmountPaise` defaults to 0 and is never populated from the response; `isSuccess` is hardcoded `true` (any HTTP 200 = success) | CONFIRMED (precision) | RealRechargeRepository.kt:101-105; core/model/.../RechargeModels.kt:100-106 (`val isSuccess: Boolean get() = true`) |
| `rechargeTicketId` / `rechargeReferenceId` in DTOs, data-layer only | CONFIRMED | RechargeApiService.kt:33,46,63-64; RechargeModels.kt:14,37,114,117; feature/recharge-automation/.../data/dto/RechargeAutomationResponses.kt:20,113,129,164,191 (full path now pinned: `data/dto/`) |
| CommissionSuccessDialog = terminal surface | CONFIRMED | RechargeCustomerListScreen.kt:283 (render), :408 (definition); comments :91, :295 state it is "the last user-facing" surface |
| `renewal_flow_type` routing — client string-compares `"AUTO_RECHARGE_FLOW"`, defaults `"STANDARD_FLOW"`; **no Kotlin enum exists** (QA-3 context: the design docs' enum framing is a doc convention, not code) | CONFIRMED | HomeScreen.kt:237,466 (held) + additional branch sites :544 (drilldown), :761 (push/CTA effect); HomeUiState.kt:23; HomeViewModel.kt:959 |
| Constitution anchors after v2.2 merge: RENEWAL_DUE/RENEWAL_OVERDUE **moved 317-318 → 318-319**; Batch Block :45, Level 3 continuity :183, never-suppressed :202 unchanged; new §12 guardrails block at :396-419; v2.2 history row :483 | MOVED (one anchor) | `git show origin/main:docs/features/foundation/Constitution_v2.1.md` — file header now "CONSTITUTION v2.2" :1 (filename unchanged) |
| Component Registry :354 (Renewal icon) | CONFIRMED (file untouched by the diff) | docs/features/recharge-batch-flow/CSP_App_Component_Registry_v1_1.md:354 |

QA-3 enum normalization of the stage-0 table (statuses restated on the closed list, per-claim ref = jul28 local copy at 4979bd21, re-verified equal to a6713d12):
- Row 19 "Acknowledgement/receipt artifact: none" — status **CONFIRMED** (absence claim; searches: `receipt|transactionId|txn|invoice|pdf` repo-wide, only NetBox confirm-receipt hits; ticket ids data-only per the row above) @ a6713d12.
- Row 20 "Portal link-out precedent" — status **DORMANT** (code path exists and is reachable, but `DEFAULT_PORTAL_URL` is a google.com placeholder — IspAccountActions.kt:40) @ a6713d12.

### 2. Help destination (gate ruling row 12: help taps → existing support module)

- Module: `feature/support` — 4 files. Route constants: `SUPPORT_GRAPH_ROUTE = "support_graph"` (SupportNavGraph.kt:11), start destination `SupportRoutes.HOME = "support_home"` (SupportRoutes.kt:4).
- App wiring: `supportNavGraph(navController)` registered in app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:938.
- Reachable from other features **today**: AppNavGraph.kt:354 (`onSupportClick = { navController.navigate("support_graph") }`), :441 (`onSupportLink`, launchSingleTop); feature/netbox/.../DeviceDetailScreen.kt:170,228 navigate by raw string from a feature module (the exact pattern a recharge surface would use); DeepLinkRouter.kt:112 maps `"support"` → `Screen("support_graph")`.
- Recharge side: `rechargeNavGraph` receives the `NavController` (RechargeNavGraph.kt:20), so a success/failure surface can call `navigate("support_graph")` with **only an onHelp callback added — no new route, no new module dependency** (netbox precedent uses the raw string, no compile-time dep on feature/support).
- Factual notes for the ship-condition owner: (a) SupportHomeScreen is a **single dial-out surface** — `ACTION_DIAL tel:$PTL_SUPPORT_PHONE` (SupportHomeScreen.kt:64-65); no FAQ/chat/ticket. (b) Sibling precedent of unwired help: NetBoxSwapHostScreen.kt:49,97,109,113,134 — five `onHelp = { /* TODO: route to support_graph when help/FAQ surface ships */ }` stubs.

### 3. CM-ROUTE — E2 batch-card tap + deep-link/push paths

- **Tap (wired)**: HomeScreen.kt:463-472 — `BatchBlockCard onCardClick`, `taskFamily == "RECHARGE"` → `AppRoutes.RECHARGE_GRAPH` (`"recharge_graph"`, AppRoutes.kt:36) when `renewalFlowType != "AUTO_RECHARGE_FLOW"`, else `RECHARGE_AUTOMATION_GRAPH` (:37). Graph registered AppNavGraph.kt:866; `startDestination = RechargeRoutes.EDUCATION` with a prefs-gated jump straight to `CUSTOMER_LIST` (RechargeNavGraph.kt:24-26, gating LaunchedEffect below :45). Note `navController?.navigate` — nullable receiver, silent no-op when null (preview usage; prod nullness UNVERIFIED but no null call site found).
- **CT push (wired end-to-end)**: `page_name=RECHARGE_CUSTOMER_LIST` → MainActivity.kt:313-327 `parsePageNameFromIntent` → PendingRouteBus → HOME savedStateHandle `"pending_page_route"` (MainActivity.kt:215-221) → HomeScreen.kt:201-202 → `HomeViewModel.openPage` :2259, `"RECHARGE_CUSTOMER_LIST"` branch :2272-2274 sets `navigateToRecharge` → HomeScreen.kt:758-767 navigates per `renewalFlowType`. `CtPageName.RECHARGE_CUSTOMER_LIST` exists (CtPageName.kt:25).
- **Banner tap (wired)**: HomeScreen.kt:808-816 passes `openPage`/`openChip` into `DeepLinkRouter.handleResult` — PageName results route correctly (the old banner-drop precedent is fixed on this path).
- **Dropped-route behavior ALIVE on the external App-Link path**: MainActivity.kt:229-234 calls `DeepLinkRouter.handleResult` **without** `openPage`/`openChip`; the PageName branch (DeepLinkRouter.kt:181-187) then logs a warning and falls back `navigate(HOME)`. Net: an external URI `…/recharge/customers` (→ `PageName("RECHARGE_CUSTOMER_LIST")`, DeepLinkRouter.kt:115) **lands Home today**; `…/recharge` (→ `Screen("recharge_graph")`, :116) navigates correctly. Same drop applies to all PageName + Chip results on the external path.

### 4. ME-EVENT-TRUTH-1 — push-path analytics truth

- `pn_delivered`: fired **only** at WiomFirebaseMessagingService.kt:690 as a **raw-string** `CleverTapAPI.pushEvent("pn_delivered", …)` inside `recordCtPushAnalytics` (:669), whose only callers are :222 (`handleCtInstallFpn`), :552 (`handleInstallCreditPush`), :656 (`showCtNotification`) — all inside the `if (ctInfo.fromCleverTap)` branch (:141). The spec's cite "141,690" holds exactly.
- **BSN/non-CT data path fires nothing**: :157-174 dispatches `FpnPayload` → NEW_INSTALL/GENERAL FPN handlers or `handleTaskNotification` (:446) — no `pn_delivered` on any of these. FPN overlays fire `fpn_delivered` (:265-274), a different event.
- Non-CT notification tap is also event-dead and route-dead: `showTaskNotification`'s content intent carries **only `task_id`** (:468-471) — no `page_name` (so `pn_clicked` cannot fire: MainActivity.kt:313 returns early), no URI data (so `parseDeepLinkFromIntent` no-ops, MainActivity.kt:373-374).
- `pn_clicked`: MainActivity.kt:342-361, raw `pushEvent("pn_clicked", …)` :358 — fires only inside `parsePageNameFromIntent`, i.e. only when the launching intent has a `page_name` extra (CT payload shape). Unverified-for-BSN framing in the spec is now RESOLVED: for the current BSN payload shape it demonstrably cannot fire.
- No `RECHARGE_CONFIRM_RECORDED`-class handler exists: `grep -rn "RECHARGE_CONFIRM" --include="*.kt" --include="*.json"` @ a6713d12 → **zero hits**.
- Constants: `Events.PN_IGNORED_LOGGED_OUT` exists and fires on the logged-out drop (AnalyticsTracker.kt:189; WiomFirebaseMessagingService.kt:118-131). `PN_DELIVERED`/`PN_CLICKED` are **not** promoted to `Events` (only doc-comment mentions, AnalyticsTracker.kt:232,298) — the measurement spec's "promote to const" work item is real.

### Implications routed (this pass)

- **spec-author-agent**: the release response is an opaque string client-side — `isSuccess` hardcoded true on HTTP 200, `totalAmountPaise` never parsed from the body (RealRechargeRepository.kt:101-105; RechargeModels.kt:100-106). Any `confirm_batch_id` / amount echo (ME-DENOMINATOR-1, SA-ENDPOINT rows) requires replacing the `ResponseBody`-string parse with a typed DTO — a client contract change, not just a backend field.
- **comms-agent + measurement-agent**: if any M2/E3 leg is specified as an external URI to `/recharge/customers` instead of a CT `page_name` push, it lands Home today (MainActivity.kt:229-234 PageName drop). The CT `page_name=RECHARGE_CUSTOMER_LIST` push path is the one that works end-to-end.
- **orchestrator (ship condition rows 24/35/69/76)**: the help route is wirable in one callback, but the destination surface is dial-only (SupportHomeScreen.kt:64-65) — factual input to the "truthful today" framing of gate ruling 12.
- **measurement-agent**: R2/R3 remain unclaimable as specced — confirmed no delivery/click event exists on the BSN path and no recharge-class payload handler exists; the "to-be-built handler" premise of MEASUREMENT_SPEC §2.2 stands.

### Open flags (this pass)

- CD-STALE: **CLOSED** at a6713d12 (2026-08-31 fetch). Re-open on next main movement touching `feature/recharge*`, `feature/home`, `feature/support`, `app/src/main/java/com/wiom/csp/` (MainActivity / WiomFirebaseMessagingService / navigation), or `core/common/.../DeepLinkRouter.kt`.
- CD-UNVERIFIED-1: prod nullness of `navController` at the HomeScreen batch-card call sites — no null-passing prod call site found (greps over HomeScreen invocations), but not exhaustively proven for every host.
