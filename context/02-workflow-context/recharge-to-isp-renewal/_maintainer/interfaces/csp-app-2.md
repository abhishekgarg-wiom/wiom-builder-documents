# Interface reading: csp-app-2 (recharge-to-isp-renewal)

Source: `wiom-csp-app` (CSP app) candidates list at
`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/interfaces/parts/recharge-to-isp-renewal-csp-app-2.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`.

## Rows

### Interface: CSP app — Payment Checklist (S12)
- **Reached from:** Installation wizard, after Aadhaar capture (s8/s8c) and before the net box
  configuration form (s16) — `InstallationNavGraph.kt:319-339` (`composable(InstallationScreen.PaymentChecklist.route)`).
  No separate role gate beyond being inside the install wizard.
- **Shows, and what decides it:** a 2- or 3-row stepper. Copy and row count are picked from the
  drilldown's `group_name` via `paymentChecklistVariantFor` (`PaymentChecklistScreen.kt:94-117`):
  `SECURITY_DEPOSIT` (groups I/I1/I3, "Security fee checklist"), `RECHARGE` (groups J4R/J4N,
  "Recharge checklist" — drops the WiFi-naming row), `ALREADY_PAID` (groups J1/J2/J3, "already paid"
  copy, 3-row stepper), `DEFAULT` (every other/unrecognised group, generic "pay" copy). The money
  figure (`sdAmount`, from `vm.taskDetail?.sdAmount`) never falls back to a hardcoded amount — if
  null, the figure is just omitted (`PaymentChecklistScreen.kt:182-184`). The third row's state comes
  from polling `GET /home/tasks/{id}` for `drilldown.install_details.security_fee_status == "PAID"`
  (`InstallationViewModelNew.kt:749-772`, `PaymentChecklistScreen.kt:137-144,216-222`).
- **Actions:** no buttons on this screen besides the top bar close (`onClose` → exit dialog) and a
  help-call icon (`vm?.trackCallInitiatedSupport()`). Advance off the screen is automatic, not a
  button: once the stepper's local 800/600/600ms animation finishes AND the backend confirms
  `security_fee_status == "PAID"`, the screen calls `onComplete()` — but only if
  `customerWifiReady != false` (`NetboxConfigGate.shouldBlockNetboxConfig`,
  `NetboxConfigGate.kt:39-43`; `null` fails open, `true` allows, `false` blocks). If blocked, a
  `NetboxNamingAskCard` prompt appears ("Ask the customer to enter the net box username and
  password... the next step opens on its own") and the screen polls `onRetry` (= `vm.retryTaskDetail()`)
  every `pollIntervalMs` (default 4000ms) until the backend flips `customer_wifi_ready` true
  (`PaymentChecklistScreen.kt:234-249`).
- **Defaults and ranges:** `pollIntervalMs = 4_000L` (code default, `PaymentChecklistScreen.kt:162`);
  security-fee poll interval `10_000L` (code default, `InstallationViewModelNew.kt:749`), uncapped —
  "No cap on total duration — the only exits are PAID or cancellation" (same file, lines 745-747).
- **Messages:** title variants (no label keys — hard-coded `WiomLabels.pick(hi, en)` pairs,
  `PaymentChecklistScreen.kt:253-270`): "Ask $name to pay deposit in the Wiom app" (SECURITY_DEPOSIT),
  "Ask $name to recharge in the Wiom app" (RECHARGE), "Ask $name to pay through the Wiom app"
  (DEFAULT), "The customer has already paid" (ALREADY_PAID). Third checklist row
  (`PaymentChecklistScreen.kt:327-343`): "Payment done" (states what the backend confirmed, only once
  `state >= 5` i.e. PAID detected), else "Ask them to pay NetBox deposit" / "Ask them to recharge" /
  "Make payment" / "Payment already done" by variant. Netbox-naming ask card
  (`PaymentChecklistScreen.kt:407-417`): "Ask the customer to enter the net box username and
  password" / "As soon as the customer does this, the next step opens on its own".
- **Failure and status screens; polling:** no explicit failure state — a failed `fetchDrilldownDetail`
  poll attempt is logged and silently retried (`InstallationViewModelNew.kt:755-768`); the screen just
  keeps showing the "in progress" stepper state. The WiFi-naming poll also never surfaces an error —
  it just keeps asking. Both polls stop only when the composable leaves composition or the awaited
  condition is met.
- **Ends as:** not design-level: an install wizard step owned by address-to-install (first plan payment at install)

### Interface: CSP app — ISP Recharge Brief (S15, "PayG audio screen")
- **Reached from:** nothing, in the shipped build. `InstallationScreen.kt` still lists the `"s15"`
  route and `InstallationNavGraph.kt:367-371` still registers a composable for it, but that composable's
  body is only `LaunchedEffect(Unit) { navigateTo(navController, vm, "s16") }` — it auto-advances
  without ever drawing `IspRechargeAudioScreen`. The only place the actual `@Composable
  IspRechargeAudioScreen(...)` is invoked is a block commented out wholesale inside
  `CustomerDetailsScreen.kt:315-337`, dated "DISABLED (2026-08-18)", whose own comment confirms: "the
  s15 destination in InstallationNavGraph has long been a pass-through that auto-advances to s16
  without drawing the screen." **Removed in code** (needs a release to restore): uncommenting that
  block plus the `showIspEducation` state and the "Create ISP Account" CTA's original `onClick` is
  what the comment says is required to bring it back.
- **Shows, and what decides it:** (as written, unreached) a PayG speaker image and the fixed line
  "Recharge the connection's 30-day, 100 Mbps ISP plan" — hard-coded `WiomLabels.pick` text, not
  server-driven (`IspRechargeAudioScreen.kt:68-75`).
- **Actions:** one CTA, "Got it" → `onNext` (`IspRechargeAudioScreen.kt:87-92`); `onClose` (back
  press) just exits.
- **Defaults and ranges:** none.
- **Messages:** `(no key) "Recharge the connection's 30-day, 100 Mbps ISP plan"` —
  `IspRechargeAudioScreen.kt:70-72`; `(no key) "Got it"` — `IspRechargeAudioScreen.kt:88`. Neither
  states anything the system did.
- **Failure and status screens; polling:** none — it is a static education screen with no backend
  call, and unreachable besides.
- **Ends as:** not design-level: removed in code in the CSP app (the Technician's app keeps it: action: Technician's app: play the ISP renewal brief)

### Interface: CSP app — ISP recharge proof camera
- **Reached from:** Install-task drilldown → "claim commission" style tap
  (`onProofClaimClick`, `TaskDrilldownScreen.kt:977-983`) branches on `task.rechargeProof?.state`:
  `CONFIRMED` → opens wallet directly; `REJECTED` → reopens the picker sheet; anything else → opens a
  `ProofEducationSheet` first, whose "proceed" leads to a `ProofPickerSheet` (camera vs. gallery), and
  choosing camera sets `showProofCamera = true` (`TaskDrilldownScreen.kt:1516-1551`). No separate role
  gate past reaching the drilldown.
- **Shows, and what decides it:** full-screen camera preview (CameraX) with a scan-area overlay (4
  corner markers) and a guidance pill. `identifierType` passed in is a display label derived from
  `task.ispIdentifierType` ("USERNAME"→"PPPoE", "MAC_ID"→"MAC", "IP_ADDRESS"→"Static IP", else the
  combined "PPPoE / Static IP / MAC") — `TaskDrilldownScreen.kt:1545-1550`, but the camera screen
  itself never displays that identifier label text (the `identifierType` parameter is accepted but not
  rendered anywhere in `ProofCameraScreen.kt`).
- **Actions:** shutter (72dp ring) → takes a photo via `ImageCapture`, on success calls
  `onPhotoCaptured(uri)` which appends to `proofBatch`, closes the camera and opens
  `ProofPreviewScreen` (`ProofCameraScreen.kt:253-271`; caller `TaskDrilldownScreen.kt:1553-1557`).
  Gallery icon → `onGalleryClick`, closes camera and launches a system picker
  (`image/jpeg`,`image/png`) (`TaskDrilldownScreen.kt:1558-1561`). Flash toggle → `cam.cameraControl
  .enableTorch`, only if `cameraInfo.hasFlashUnit()` (`ProofCameraScreen.kt:279-295`). Close (✕) →
  `onClose`; if `proofBatch` is empty it just returns to the drilldown, otherwise it opens
  `ProofPreviewScreen` with whatever was already captured (`TaskDrilldownScreen.kt:1562-1569`). The "?"
  help icon in the top bar has no click handler at all (`ProofCameraScreen.kt:175-178`) — decorative
  only.
- **Defaults and ranges:** none (no config-driven value on this screen).
- **Messages:** `proof.capture.title: "Recharge Proof"` (`home_labels_hi_en.json:2094-2096`);
  `proof.capture.guidance: "Show customer's plan details"` (`home_labels_hi_en.json:2086-2088`);
  `proof.capture.requirements: "Plan expiry date, Plan duration, and PPPoE/ Static IP/ MAC must be
  clearly visible"` (`home_labels_hi_en.json:2090-2092`); `nbrec.camera.permission_required: "Camera
  permission required"` (`netbox_recovery_labels_hi_en.json:306-308`, shown full-screen if the CAMERA
  permission is denied, `ProofCameraScreen.kt:104-113`). None of these state what the system did.
- **Failure and status screens; polling:** no polling on this screen. `ImageCapture.OnImageSavedCallback
  .onError` only logs (`ProofCameraScreen.kt:267-269`) — the shutter button gives no visible failure
  feedback and stays tappable, so a failed capture looks identical to no tap at all.
- **Ends as:** action: CSP app: send ISP renewal proof

### Interface: CSP app — Agentic recharge, "Now live" intro dialog
- **Reached from:** first entry to the automation connection-list screen
  (`RechargeAutomationConnectionListScreen`) when `!prefs.isIntroSeenSync`
  (`RechargeAutomationConnectionListScreen.kt:106-109,461-469`). Shown at most once per device —
  dismissing (tap outside, back press, or its own CTA) calls `prefs.markIntroSeen()` so it never
  shows again.
- **Shows, and what decides it:** a fixed megaphone icon, title and body — no server data, no
  variants (`RechargeAutomationIntroDialog.kt:63-92`).
- **Actions:** the only "button" is the CTA text itself, tappable via `.clickable(onClick =
  onDismiss)` (`RechargeAutomationIntroDialog.kt:94-103`). `onDismissRequest` is also wired to the same
  `onDismiss` (`dismissOnBackPress = true`, `dismissOnClickOutside = true`,
  `RechargeAutomationIntroDialog.kt:36-42`), and the caller tracks `viewModel.trackIntroAcknowledged()`
  on any dismiss path (`RechargeAutomationConnectionListScreen.kt:462-468`) — so back-press, tap-outside
  and the CTA are all indistinguishable "acknowledged" to analytics.
- **Defaults and ranges:** none.
- **Messages:** `recharge.agentic.intro.title: "Now live – 1-click recharge"`
  (`recharge_labels_v1.0_hi_en.json:306-309`); `recharge.agentic.intro.body: "ISP portal recharges now
  happen directly from Wiom — no need to log in every time"` (same file, lines 310-313);
  `recharge.agentic.intro.cta: "Got it"` (lines 314-317). The body states what the system now does
  ("recharges now happen directly from Wiom").
- **Failure and status screens; polling:** none — pure static dialog, no backend call.
- **Ends as:** action: CSP app: open the ISP renewal list

### Interface: CSP app — Agentic recharge, commission screen
- **Reached from:** `RechargeAutomationInProgressScreen`'s "take commission" action
  (`onCollectCommission`, wired in `RechargeAutomationNavGraph.kt:90-103`) once an automated recharge
  has succeeded; the caller first calls `sessionState.markRecharged(...)` then navigates here with
  `earnedAmount` = that connection's pending commission and `totalEarnings` = the session's running
  total (`RechargeAutomationNavGraph.kt:91-102`).
- **Shows, and what decides it:** a rupee-coin animated GIF, the earned amount in large text
  (`"₹$earnedAmount"`, passed straight from the nav argument — no further server call on this screen),
  and a running-total line (`recharge.agentic.commission.totalEarnings`) — `RechargeAutomationCommissionScreen.kt:83-108`.
- **Actions:** close (✕) → `onClose`, which the nav graph wires to `viewModel.trackCommissionScreenClosed()`
  then the same completion path as auto-dismiss (`RechargeAutomationNavGraph.kt:143-147` — only the
  first ~2 lines of that block were in the read window, full wiring at that call site was not traced
  further). The screen also **auto-dismisses itself after a fixed 3000ms** via
  `LaunchedEffect(Unit) { delay(3_000); onAutoDismiss() }` regardless of any tap
  (`RechargeAutomationCommissionScreen.kt:51-54`) — `onAutoDismiss` pops back to the connection list and
  refreshes it (`RechargeAutomationNavGraph.kt:135-142`).
- **Defaults and ranges:** auto-dismiss timer `3_000ms`, code default, not server-driven
  (`RechargeAutomationCommissionScreen.kt:52`).
- **Messages:** `recharge.agentic.commission.totalEarnings: "₹{amount} total earnings till today"`
  (`recharge_labels_v1.0_hi_en.json:442-445`) — states a running total the system has already
  credited.
- **Failure and status screens; polling:** none on this screen; it is only reached after the
  preceding progress screen has already resolved success.
- **Ends as:** action: CSP app: collect the payout

### Interface: CSP app — Agentic recharge, in-progress/result screen (`RechargeAutomationProgressScreen`, dead code — not the live `RechargeAutomationInProgressScreen`)
- **Reached from:** nowhere. A repo-wide search for `RechargeAutomationProgressScreen(` finds only
  its own function declaration — no caller anywhere in `wiom-csp-app`. The nav graph that wires the
  agentic flow (`RechargeAutomationNavGraph.kt:16,80`) imports and calls a *different*, similarly-named
  composable, `RechargeAutomationInProgressScreen` (not a seed-matched candidate for this pass, so not
  opened). This screen and its `RechargeAutomationProgressViewModel` are fully built but orphaned —
  **unreachable in the current build**, with no comment marking it as parked.
- **Shows, and what decides it:** (as written) a loading spinner while `Triggering`/`InProgress`; on
  `Done`, a check/error icon by `status == SUCCESS`, the customer's name, and an incentive line; a
  spinner again while `ReleasingCommission`; an error icon + generic text on `Error`
  (`RechargeAutomationProgressScreen.kt:67-184`). State is driven by
  `RechargeAutomationProgressViewModel`, which on init calls `repository.triggerRecharge(listOf(ticketId))`
  (`POST isp/api/v1/renewal/process/trigger`, `RechargeAutomationApiService.kt:94-95`), then polls
  `repository.pollPendingClaims` (`GET isp/api/v2/incentives/pending-claims`,
  `RechargeAutomationApiService.kt:35,44-45`) every 5s for up to 12 attempts (60s)
  (`RechargeAutomationProgressViewModel.kt:57-94`).
- **Actions:** "Take Commission" CTA (only shown when `isSuccess`) → `viewModel.onTakeCommission()` →
  `repository.releaseCommission(...)` (`POST recharge/csp-app-confirmed/batch` via
  `releaseCommissionBatch`, `RechargeAutomationApiService.kt:141-142`); on success moves to
  `CommissionReleased`, which triggers a `LaunchedEffect` that calls `onRechargeComplete()` and
  `navController.popBackStack()` (`RechargeAutomationProgressScreen.kt:38-51`,
  `RechargeAutomationProgressViewModel.kt:106-132`). Back arrow in the header → `navController.popBackStack()`.
- **Defaults and ranges:** poll interval `5_000ms`, max `12` attempts (60s total), both code defaults
  (`RechargeAutomationProgressViewModel.kt:59-61`).
- **Messages:** `recharge.auto.screen.title: "ISP Recharge"`; `recharge.auto.progress.loading:
  "Recharging on portal..."`; `recharge.auto.progress.done: "Recharge completed"` (states what the
  system did); `recharge.auto.progress.cta: "Take Commission"`; `recharge.auto.checking: "Checking
  details..."`; `recharge.auto.incentive_prefix: "Commission: ₹{amount}"`; `recharge.auto.error.unknown:
  "Something went wrong"` — all `recharge_labels_v1.0_hi_en.json:178-245`.
- **Failure and status screens; polling:** `Error` state on a failed trigger or failed release
  (generic text only, no retry button on this screen). If polling exhausts all 12 attempts still
  `InProgress`, the screen falls through to `Done` with `status = UNKNOWN` rather than erroring
  (`RechargeAutomationProgressViewModel.kt:95-102`) — an unknown outcome is shown with the same
  "Recharge completed" copy as a real success, since `Done`'s copy does not vary by status beyond the
  icon colour/shape.
- **Ends as:** not design-level: unreachable (no caller; the live screen is the automation progress screen)

### Interface: CSP app — Recharge customer list (manual ISP-recharge reminder + commission claim)
- **Reached from:** Home → recharge entry point → `rechargeNavGraph`'s `EDUCATION` start destination,
  which immediately redirects here once the one-time education screen has been seen
  (`RechargeNavGraph.kt:27-59`); this is the `STANDARD_FLOW` counterpart to the agentic connection list
  — routed here when the drilldown's `renewal_flow_type` is not `"AUTO_RECHARGE_FLOW"`
  (`HomeApiService.kt:911`; branch sites in `HomeScreen.kt:372,628,732,1065` and
  `AppNavGraph.kt:682,1342-1353`).
- **Shows, and what decides it:** a list of customers pending ISP recharge from
  `repository.getPendingClaims(flowType)` (`GET v2/es-recharge/csp/{cspId}/candidates`,
  `RechargeApiService.kt:13`), partitioned into a "migration" group (`speedLimit == 50`, header
  `recharge.list.title.migration`) and a "recharge" group (everything else, header
  `recharge.list.title.recharge`) — `RechargeCustomerListScreen.kt:172-185`. Each row is a
  `RechargeCustomerCard` (not itself a seed-matched candidate, not opened) with a checkbox bound to
  `viewModel.toggleCustomerSelection`.
- **Actions:** refresh icon → `viewModel.loadCustomers()`. "Select all" link in the list header →
  `viewModel.toggleSelectAll()`. Per-row checkbox → `toggleCustomerSelection(index)`. Bottom bar CTA
  (disabled until ≥1 selected): "Select connections" → (enabled) "Recharge Done (N)" →
  `viewModel.onRechargeDoneClicked()` → opens a non-dismissable-by-backdrop `Confirmation` AlertDialog
  ("Did you recharge N connection(s)? This action cannot be undone.") with Confirm ("Yes, confirm" →
  `onConfirmRecharge`) and Cancel ("Cancel" → `dismissDialog`) — both dismissible
  (`RechargeCustomerListScreen.kt:270-376`). Confirm → `POST v2/es-recharge/csp/{cspId}/commission/calculate`
  (`RechargeApiService.kt:16-17`) while showing a non-dismissable `Processing` dialog ("Processing...");
  on success shows `CommissionSuccessDialog` ("Great! ₹{amount} commission will be transferred in some
  time", plus "{count} recharges are still pending" if any remain unselected) with a single CTA —
  "Recharge Now" (if pending > 0) or "Check Other Tasks" (if none) → `viewModel.onClaimCommission()` →
  `POST recharge/csp-app-confirmed/batch` (`releaseCommissionBatch`, `RechargeApiService.kt:22-23`).
  This dialog is **not dismissable** by any other action — "user must tap CTA"
  (`RechargeCustomerListScreen.kt:407-417`). On release success, no acknowledgement popup is shown — "the
  'commission released' acknowledgement popup was removed per product decision"
  (`RechargeCustomerListScreen.kt:291-297`); instead a `LaunchedEffect` waits 2000ms, reloads the
  customer list, and — only if `pendingRechargeCount == 0` — navigates back to Home
  (`RechargeCustomerListScreen.kt:90-105`). Debug-build-only bug icon → debug screen
  (`RechargeCustomerListScreen.kt:113-123`, not opened — not a candidate).
- **Defaults and ranges:** the 2000ms post-release delay is a code default
  (`RechargeCustomerListScreen.kt:97`); no other configurable range on this screen.
- **Messages:** `recharge.screen.title: "ISP Connection List"`; `recharge.confirm.title.one/other:
  "Did you recharge {count} connection(s)?"`; `recharge.confirm.body: "This action cannot be undone."`;
  `recharge.processing: "Processing..."`; `recharge.commission.title: "Great!"`; `recharge.commission.body:
  "₹ {amount} commission will be transferred in some time."` (states what the system will do);
  `recharge.commission.pending: "{count} recharges are still pending"`; `recharge.commission.cta
  .rechargeNow: "Recharge Now"` / `.otherTasks: "Check Other Tasks"`; `recharge.cta.prompt: "Select
  connections"`; `recharge.cta.done.count: "Recharge Done ({count})"`; `recharge.select.all.action:
  "Select all"`; `recharge.error.commission: "Could not calculate commission. Please try again."`;
  `recharge.error.release: "Could not release commission. Please try again."` — all
  `recharge_labels_v1.0_hi_en.json` (lines 2,10,22,26,30,42,46,50,54,58,62,126,130,150,154,170,174).
- **Failure and status screens; polling:** no polling on this screen. `calculateCommission` failure →
  `Error("recharge.error.commission")` AlertDialog with only a "Cancel" dismiss — no retry button, the
  partner must re-tap "Recharge Done" from scratch (`RechargeViewModel.kt:166-170`,
  `RechargeCustomerListScreen.kt:236-268`). `releaseCommission` failure (either `onFailure` or a
  `release.isSuccess == false` response) → `Error("recharge.error.release")`, same dismiss-only
  behaviour (`RechargeViewModel.kt:192-199`). The list screen itself has a separate `Error` state with
  a retry button ("Tap to retry" is a listed label but was not seen wired to a Text composable in the
  read window — the retry action itself is `viewModel.trackScreenRetry(); viewModel.loadCustomers()}`,
  `RechargeCustomerListScreen.kt:155-163`).
- **Ends as:** action: CSP app: mark ISP renewals done

### Interface: CSP app — Recharge education screen (PayG / 100 Mbps, one-time)
- **Reached from:** `rechargeNavGraph`'s `EDUCATION` start destination, gated by
  `RechargeEducationViewModel.shouldShow = !prefs.hasSeen()` evaluated once at ViewModel construction;
  if already seen, a `LaunchedEffect` immediately navigates to the customer list with no flash
  (`RechargeNavGraph.kt:26-52`, `RechargeEducationViewModel.kt`). Shown at most once per install.
- **Shows, and what decides it:** PayG speaker image, a fixed headline, and an audio progress bar
  tied to playing `assets/img/recharge_payg_education.mp3`; if the asset fails to load, a fallback
  10000ms timer still reveals the CTA so "the partner is never trapped"
  (`RechargeEducationScreen.kt:49-108,202`).
- **Actions:** "Got it" CTA — only rendered once `audioComplete` is true (audio finished, or the
  fallback timer elapsed) → `onAcknowledge`, which fires a `payg_acknowledged` analytics event and
  calls `prefs.markSeen()` (`RechargeEducationScreen.kt:157-172`, `RechargeEducationViewModel.kt`'s
  `acknowledge()`), then navigates to the customer list. Back press → `onClose` → navigates Home
  (not the customer list) — `RechargeEducationScreen.kt:110`, `RechargeNavGraph.kt:29-34`.
- **Defaults and ranges:** fallback audio duration `10_000ms` (code default, used only if the asset
  fails to load or report a duration); progress-bar tick `100ms` (code default) —
  `RechargeEducationScreen.kt:202-204`.
- **Messages:** `recharge.education.title: "All 50 Mbps customers / Update to the 100 Mbps plan /
  Earn ₹300 on each recharge"` (`recharge_labels_v1.0_hi_en.json:158-161`); `recharge.education.cta:
  "Got it"` (lines 162-165). Neither states what the system has already done.
- **Failure and status screens; polling:** no backend call on this screen at all (purely local
  audio/timer state), so no failure state either — only the silent `runCatching` fallback described
  above.
- **Ends as:** action: CSP app: open the ISP renewal list

### Interface: CSP app — Payout dialog after "Recharge Done" (added by the author, 2026-10-10)
- **Reached from:** the manual list's confirmation, after TAS returns the amount (`RechargeViewModel.kt:132-172`).
- **Shows, and what decides it:** "Great!", "₹ {amount} commission will be transferred in some time." (amount from TAS's calculate call, ₹300 per row, code default) and "{count} recharges are still pending" when rows were left unselected (count worked out in the app) (`RechargeCustomerListScreen.kt:407-470`).
- **Actions: button → handler → call:** one button, "Recharge Now" or "Check Other Tasks" → `onClaimCommission()` → `POST recharge/csp-app-confirmed/batch` with, per row, the CSP from the session, the task id as reference and TAS's claim window (`RechargeViewModel.kt:174-203`; `RealRechargeRepository.kt:85-106`). `onDismissRequest` is a no-op, so the dialog cannot be dismissed (`RechargeCustomerListScreen.kt:417`).
- **Defaults and ranges:** none.
- **Messages:** the body **states what the system will do** ("will be transferred"); it is shown before the claim is sent. On success nothing is shown: 2 s later the list reloads and the app goes home if none are left (`:90-105`). On failure: "Could not release commission. Please try again." with only Cancel (`:236-268`).
- **Failure and status screens; polling:** no polling.
- **Ends as:** action: CSP app: tap the payout dialog's only button

### Interface: CSP app — Connections chip, groups (added by the author, 2026-10-10)
- **Reached from:** the home assurance strip's Connections chip (`HomeScreen.kt:725-740`).
- **Shows, and what decides it:** groups active, pending setup, pending recharge, paused, pending deactivation, deactivated; pending recharge is the count of the CSP's open TAS ISP renewal tasks, with no rows (`AssuranceStripFacadeService.java:75,355-378`).
- **Actions: button → handler → call:** the pending recharge row's button opens the manual or automation ISP renewal graph by the flow setting (`HomeScreen.kt:729-738`).
- **Defaults and ranges:** page size 20, at most 100 (`AssuranceStripFacadeService.java:70-72`).
- **Messages:** none that state a system action.
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: view connections by group

## Not this workflow
- `DeviceDetailScreen.kt` — net box custody/dispute/recovery detail; its "lapsed session" line is
  about a custody-tap scan session, not a recharge or plan-expiry state. Seeds matched only on
  "wallet"/"claim".
- `DrilldownData.kt` — a plain data class (`pendingRechargeCount`, `rechargeCount` fields consumed by
  home-screen group cards elsewhere); it is a model, not a screen, sheet, dialog, page or tab.
- `FpvStatusScreen.kt`, `FpvUnderReviewScreen.kt` — FPV (enforcement/contest) screens; seeds matched
  only on "wallet"/"mandate"/"payout". Its `contestState == "LAPSED"` is an enforcement contest state,
  unrelated to plan/recharge lapse.
- `InstallationCreditDialog.kt` — the installation-day CSP incentive credit dialog
  (`wallet.installCredit.*` labels); unrelated to customer recharge or ISP renewal. Seeds matched only
  on "wallet"/"claim".
- `InstallationScreen.kt` — a route-name `sealed class` + `flowOrder` list; not itself a screen (used
  above only as supporting evidence for the ISP Recharge Brief row).
- `LedgerExportScreen.kt` — generic CSP wallet-ledger export; no recharge/renewal-specific term in the
  file. Seeds matched only on "wallet"/"payout".
- `NetBoxDebugScreen.kt` — a debug-only panel for net box dispute/custody states; no recharge/renewal
  term in the file.
- `NetBoxSwapPhysicalSetupScreen.kt` — hands off to "the ISP web portal" but for a physical net-box
  swap setup step, not a recharge or renewal action.
- `RestoreDrilldownContent.kt` — the Netbox-pickup "Restore" ticket drilldown (a different workflow). It
  shows a server-gated "visit despite the lapsed plan" notice only for `RECHARGE_EXPIRED` and an
  "ISP-portal lookup" connection-details section, both in passing, as context for a CSP physically
  visiting — it does not drive or decide any recharge or renewal state itself.
- `RouteScreenMapper.kt` — a static route-string → analytics-module-name lookup table (confirms route
  names like `s15`→`install_isp_recharge_audio`, `s30`→`install_recharge_info`); not a screen.
- `SheetAnalyticsViewModel.kt` — shared analytics-tracking functions (`trackRechargeLinkSent`,
  `trackRechargeMethodSelected`) fired *from* other screens' dialogs; not itself a screen.
- `TdsHistoryScreen.kt` — CSP wallet tax-deducted-at-source history; about compensation tax, not
  customer recharge or ISP renewal.
- `WalletDebugScreen.kt` — empty debug screen (no recharge/renewal term; file has almost no visible
  content in the matched candidate).
- `WalletHomeScreen.kt` — general CSP earnings/wallet home; no recharge/renewal-specific term found.

## Not read
None. Every candidate in the parts list was opened; the two unreachable screens
(`IspRechargeAudioScreen`, `RechargeAutomationProgressScreen`) were still read in full and are rowed
above with their unreachability stated, per the instruction to record whether a declared surface is
actually live.

## Experiment arms / remote config
- **`renewal_flow_type`** (string field on the home/task-feed drilldown response, default
  `"STANDARD_FLOW"` — `HomeApiService.kt:911`): when the backend returns `"AUTO_RECHARGE_FLOW"`, the
  CSP app routes the ISP-recharge entry point to `rechargeAutomationNavGraph` (Agentic recharge: intro
  dialog → connection list → in-progress → commission screens, rowed above); otherwise it routes to
  `rechargeNavGraph` (manual Recharge customer list + one-time education screen, rowed above). Branch
  sites: `AppNavGraph.kt:682,1342-1353`, `HomeScreen.kt:372,628,732,1065`,
  `HomeViewModel.kt:6178`. This is the one switch that decides which whole set of CSP-app screens a
  given CSP/connection sees for this part of the workflow.
- No other `useExperiment`/feature-flag-service/remote-config read was found gating any screen read in
  this pass. `NetboxConfigGate.BLOCK_ON_UNKNOWN` (build flag, `false`,
  `NetboxConfigGate.kt:36`) and the two device-side education/intro "seen" prefs (`RechargeEducationPrefs
  .hasSeen()`, `RechargeAgenticPrefs.isIntroSeenSync`) are local, per-device switches, not
  server-controlled experiment arms.
