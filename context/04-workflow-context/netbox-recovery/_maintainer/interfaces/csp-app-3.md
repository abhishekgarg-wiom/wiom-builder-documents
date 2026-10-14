# Interface reading: csp-app-3 (netbox-recovery)

Source: candidates list at
`/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/inventory/parts/netbox-recovery-csp-app-3.md`
(32 rows — `NetBoxSwapPhotoEduScreen` through `WalletDebugScreen`). Code read from
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`. Paths below are relative to
that snapshot root.

## Rows

### Interface: CSP app — Netbox pickup, OTP screen
- **Reached from:** the pickup module's single-composable flow `DevicePickupFlow`
  (`feature/pickup/src/main/java/com/wiom/csp/feature/pickup/PickupFlow.kt`), rendered as an overlay
  (not its own nav route) inside the `pickup_flow/{ticketId}` route
  (`app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:1121-1165`). Two entry points reach that
  route: the Home `NETBOX_RETURN` task card, and a separate "NetBox Accept Return" screen for a
  customer walk-in (`AppNavGraph.kt:1115-1120`, comment only — no role check in this file). Within the
  flow, `PickupStep.OTP` is reached only from `CONDITION`'s `onNext` (`PickupFlow.kt:299-306`), i.e.
  only on the manual-photo path (`PHOTO_INFO` → `CAMERA` → `PHOTO_REVIEW` → `CONDITION`); a successful
  scan or the OCR help path never reaches OTP — both jump straight to `VERIFICATION_PENDING`
  (`PickupFlow.kt:180-190`, `PickupFlow.kt:280-297`).
- **Shows, and what decides it:** a 4-digit code generated on the device, not sent by the server —
  `PickupState.otpCode = generateOtp()`, `(1000..9999).random()` (`PickupState.kt:34,40`), rendered as
  one box per digit (`OtpScreen.kt:59-75`). Title `pickup.title`, progress bar at step 3 of 4
  (`OtpScreen.kt:40-41`). Share-instruction text `pickup.legacy.otp.shareInstruction` and
  `pickup.legacy.otp.refundInfo` (`OtpScreen.kt:49,80`). A spinner shows only while `isSubmitting` is
  true (`OtpScreen.kt:88-95`), which is set from `PickupFlowViewModel.submitResult` Loading
  (`PickupFlow.kt:85-102`).
- **Actions: button → handler → call:** the one CTA, `pickup.legacy.otp.customerEntered` ("Customer ne
  OTP daal diya"), disabled while `isSubmitting` (`OtpScreen.kt:98-103`) → `onVerified` →
  `PickupFlow.kt:308-326`: first `viewModel.trackOtpVerified(ticketId)`, an analytics-only call
  (`Events.OTP_VERIFIED`, `PickupFlowViewModel.kt:240-249`); then, only if a photo was captured
  (`state.photoUri != null`), `viewModel.submitPickup(...)` (`PickupFlowViewModel.kt:64-129`), which
  POSTs `api/netbox-recovery/csp/{cspId}/candidates/{id}/submit-proof`
  (`core/network/.../PickupApiService.kt:33-38`) with the uploaded front/back photo URLs and
  `isOcrVerified=false`. On success it calls `morphProofSubmitted` (optimistic home-feed morph to
  `currentState="PROOF_SUBMITTED"`, `isCspActionable=false` — `PickupFlowViewModel.kt:300-316`) and
  fires `Events.PICKUP_COMPLETED` (`PickupFlowViewModel.kt:101-109`). If no photo was captured
  (`state.photoUri == null`, i.e. no `viewModel` or a dev/mock run), `onVerified`'s else branch instead
  calls `navigateTo(PickupStep.SUCCESS)` directly (`PickupFlow.kt:322-324`), skipping the network call
  entirely. There is no back/close icon on this screen in the code shown; `PickupFlow.goBackInternal()`
  maps OTP's back to `CONDITION` (`PickupFlow.kt:149`), but `OtpScreen`'s composable signature takes an
  `onBack` it never wires to a visible control (`OtpScreen.kt:36`).
- **Defaults and ranges:** OTP code is always 4 digits, range 1000–9999, generated client-side with no
  server round-trip (`PickupState.kt:34,40`) — nothing on this screen checks it against anything the
  customer actually sees or types; verification is "customer said it was entered", not an OTP compare.
- **Messages:** `pickup.title` "Net Box Pickup" (`app/src/main/assets/pickup_labels_v1.0_hi_en.json:10-13`);
  `pickup.legacy.otp.shareInstruction` "Share this OTP and ask the customer to enter it in the app"
  (`:390-393`); `pickup.legacy.otp.refundInfo` "Once OTP is verified, customer will get NetBox security
  refund information" (`:394-397`) — states what the system will do (that a refund notice follows OTP
  verification); `pickup.legacy.otp.customerEntered` "Customer has entered the OTP" (`:398-401`).
- **Failure and status screens; polling:** no error UI on this screen at all. `PickupState.submitError`
  is written on a `submitPickup` failure (`PickupFlow.kt:96-99`) but no composable in
  `feature/pickup/` ever reads `state.submitError` (repo-wide search of the module). If `submitPickup`
  fails after OTP is tapped, `isSubmitting` simply flips back to `false` (`PickupFlow.kt:96-99`) and the
  CSP is left on the OTP screen with the spinner gone and no message; re-tapping the same CTA re-fires
  `onVerified` → `submitPickup` again, since `state.photoUri` is unchanged. No polling.
- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Netbox pickup, Verification pending screen
- **Reached from:** `PickupStep.VERIFICATION_PENDING` in `DevicePickupFlow`, entered three ways:
  (1) immediately on a scanner match, before the OCR confirm call even returns
  (`PickupFlow.kt:180-190`); (2) from the manual-photo path's `PHOTO_INFO.onConfirm`, navigated to
  before `submitPickup` is called (`PickupFlow.kt:223-236`); (3) from the help-flow's second photo
  capture, likewise navigated to before `submitPickup` (`PickupFlow.kt:280-297`); and (4) from OTP's
  `onVerified` once `submitResult` turns `Success` (`PickupFlow.kt:91-95`). In cases (1)–(3) the screen
  is shown **while the upload/submit call is still in flight**, not after it succeeds. `goBackInternal()`
  for this step calls `onComplete(task.taskId)` — "can't go back after submit" (`PickupFlow.kt:150`).
- **Shows, and what decides it:** a fixed success tick and the line `pickup.verification.pendingInfo`
  (`VerificationPendingScreen.kt:85-113`); no reference to ticket id, device id, or any server field — a
  static screen, documented in its own comment as "read-only wait screen" with no ViewModel dependency
  (`VerificationPendingScreen.kt:41-49`).
- **Actions: button → handler → call:** a Close (X) icon top-right and a bottom CTA
  `pickup.verification.close`, both wired to the same `onClose` → `onComplete(task.taskId)`
  (`VerificationPendingScreen.kt:51,67-73,116-127`; `PickupFlow.kt:328-330`), which routes back to Home
  (or, for the Accept-Return entry with no Home graph, simply pops back — `AppNavGraph.kt:1154-1164`).
  No `onDismissRequest` applies (this is a full screen, not a sheet/dialog).
- **Defaults and ranges:** none.
- **Messages:** `pickup.verification.pendingInfo` "Net Box pickup completed" (`app/src/main/assets/pickup_labels_v1.0_hi_en.json:578-581`) —
  states that the pickup **is completed**, while the candidate's actual state at this point is at most
  `PROOF_SUBMITTED` / pending verification (set by `morphProofSubmitted`, `PickupFlowViewModel.kt:306-314`);
  the real verification/photo-review outcome is not represented on this screen at all.
  `pickup.verification.close` "See other work" (`:582-585`).
- **Failure and status screens; polling:** none. The screen does not observe `submitResult`,
  `ocrResult`, or `submitError` at all — if the in-flight `submitPickup`/`confirmOcrRecovery` call that
  was started before navigating here later fails, nothing on this screen changes; the CSP keeps seeing
  "Net Box pickup completed" with no retry and no error. The file's own comment says polling at "~60s
  interval while foregrounded" was considered but "not implemented here"; the state is only refreshed
  when the user leaves and the next `/home/feed` call lands (`VerificationPendingScreen.kt:44-48`); a
  second comment marks the real fix as pending — "TODO A2-G08/A3-Q15: switch to FCM-push-triggered
  refresh" (`VerificationPendingScreen.kt:46`).
- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Netbox pickup, Success screen (no-photo / mock path)
- **Reached from:** `PickupStep.SUCCESS` — reached only from two `else` branches that fire when either
  no `viewModel` is supplied or no photo was captured: OTP's `onVerified` (`PickupFlow.kt:322-324`) and
  `PHOTO_INFO`'s `onConfirm` (`PickupFlow.kt:233-235`). The code comment on `DevicePickupFlow` names
  this a dev-portal convenience: "When [viewModel] is null, the flow skips photo upload and goes
  directly to SUCCESS (useful for dev portal jump targets)" (`PickupFlow.kt:48-49`). There is no path
  from a real submit-proof success to this screen — a successful submit goes to
  `VERIFICATION_PENDING`, not `SUCCESS` (`PickupFlow.kt:91-95`).
  `goBackInternal()` for this step also calls `onComplete(task.taskId)` (`PickupFlow.kt:151-152`).
- **Shows, and what decides it:** a green check animation and the line `pickup.legacy.success.title`
  (`SuccessScreen.kt:46-93`); progress bar at step 4. No server data read.
- **Actions: button → handler → call:** none to tap — the screen auto-advances after a fixed 1200ms
  delay to `PickupStep.REWARD` via `onDone` (`SuccessScreen.kt:51-56`; `PickupFlow.kt:332-334`). The top
  bar's back icon also calls `onDone`, i.e. the same forced advance (`SuccessScreen.kt:59`).
- **Defaults and ranges:** the 1200ms auto-advance delay is a literal in this composable
  (`SuccessScreen.kt:54`), not a named constant or config value.
- **Messages:** `pickup.legacy.success.title` "Net Box pickup\ncompleted" (`app/src/main/assets/pickup_labels_v1.0_hi_en.json:402-405`) —
  states the pickup is completed, on a path where (per "Reached from") no actual submission to the
  server occurred.
- **Failure and status screens; polling:** none; there is no failure path into this screen.
- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Netbox pickup, Reward screen
- **Reached from:** `PickupStep.REWARD`, auto-entered from the Success screen above after its 1200ms
  delay (`PickupFlow.kt:332-334`). This is the actual terminal screen shown after either a real
  submit-proof success is acknowledged via Verification Pending → Home, or the no-photo mock path — the
  code does not route a real submit-proof success through REWARD at all; REWARD is only reachable via
  SUCCESS, which (per the row above) is itself the no-photo/mock path. `goBackInternal()` also maps this
  step to `onComplete(task.taskId)` (`PickupFlow.kt:152`).
- **Shows, and what decides it:** a pink card showing `task.commissionDisplay`, or the literal fallback
  `"₹50"` when the task payload has none (`PickupFlow.kt:336-340`); a code comment on that fallback
  reads: "TODO(backend): commissionDisplay is backend-driven — the API response should include the
  earned commission amount... '₹50' is a mock fallback only" (`PickupFlow.kt:336-338`). Subtitle
  `pickup.reward.subtitle` (`SuccessScreen.kt:169-174`).
- **Actions: button → handler → call:** one CTA, `pickup.reward.ok` ("ठीक है") → `onDone` →
  `onComplete(task.taskId)` (`SuccessScreen.kt:186-189`; `PickupFlow.kt:339-342`) — routes back to Home
  or pops back, same as the other terminal screens.
- **Defaults and ranges:** commission amount defaults to the literal `"₹50"` whenever
  `task.commissionDisplay` is null or blank (`PickupFlow.kt:340`) — not a server-sourced figure on this
  path.
- **Messages:** `pickup.reward.subtitle` "For successful pickup" (`app/src/main/assets/pickup_labels_v1.0_hi_en.json:566-569`);
  `pickup.reward.ok` "OK" (`:570-573`).
- **Failure and status screens; polling:** none.
- **Ends as:** action: CSP app: work a pickup in the older pickup flow

## Not this workflow

All paths below are under `feature/<module>/src/main/java/com/wiom/csp/feature/<module>/...` unless
noted; module path given once per group.

- `NetBoxSwapPhotoEduScreen`, `NetBoxSwapPhysicalSetupScreen`, `NetBoxSwapProcessingScreen`,
  `NetBoxSwapResumeBanner`, `NetBoxSwapScanSuccessScreen`, `NetBoxSwapSuccessScreen`,
  `NetBoxSwapVerifyingScreen`, `SwapReasonSheet` (all `netbox/ui/swap/*.kt`) — all eight belong to the
  single-device **swap** flow driven by `SwapStep` (INTRO, SCAN_NEW, SCAN_NEW_SUCCESS, PHYSICAL_SETUP,
  PROCESSING, VERIFYING, PHOTO_EDU, PHOTO_CAPTURE, PHOTO_CONFIRM, SUCCESS, NOT_VERIFIED, FAILED, ERROR —
  `netbox/ui/swap/NetBoxSwapHostScreen.kt:42-167`), replacing one live device with another ("old ID, new
  ID" summary card — `NetBoxSwapSuccessScreen.kt:46-59`) via on-device physical cutover and VL
  verification. Per `00-core.md` §8, this is `service-task-to-resolution`'s `netbox-swap`; only the
  *hand-back of the old Netbox after a committed swap* crosses into this workflow, not the swap UI
  itself.
- `OnboardingSdSuccessScreen` (`netbox/ui/OnboardingSdSuccessScreen.kt`) — "F10 · W1 — SD Onboarding
  Success" (`:42-46`), the CSP's own one-time partnership security-deposit onboarding; a different
  Security Deposit from the customer's, and CSP onboarding, not recovery.
- `OrderDetailScreen`, `OrderPaymentScreen`, `components/OrderTrackerCard.kt` (`netbox/ui/*.kt`) —
  "Surface 8 — Order Detail" (`OrderDetailScreen.kt:47-48`) and "Surface 6b — Order Payment Summary"
  (`OrderPaymentScreen.kt:50-51`): ordering new NetBox stock and tracking its shipment. Per `00-core.md`
  §8 this is the `netbox-stock-order` hand-off ("Out", no folder yet), not recovery.
- `RequestNewScreen`, `components/RequestNewSheet.kt`, `components/RequestSuccessDialog.kt`
  (`netbox/ui/*.kt`) — "Surface 6 — Request New NetBox" (`RequestNewScreen.kt:51-52`), with
  `request.payDeposit` CTA (`RequestNewScreen.kt:211`); the request-new-stock half of the same
  `netbox-stock-order` hand-off as the Order screens above.
- `RestoreDebugScreen` (`home/ui/debug/RestoreDebugScreen.kt`) — a developer-only "Restore Debug Panel"
  (`:50`) for the service-task **restore** drilldown's scenarios/timers/executors
  (`:85-156`); `service-task-to-resolution`'s territory, and dev tooling, not a CSP-facing screen.
- `ReturnFlowScreen` (`netbox/ui/ReturnFlowScreen.kt`) — "Surface 3 — Return Flow (single device)"
  (`:46`), reached from `NetBoxRoutes.RETURN_FLOW`
  (`netbox/navigation/NetBoxNavGraph.kt:219-233`). Its handler, `NetBoxViewModel.initiateReturn`, moves a
  device the CSP already holds from `IDLE`/`CUSTODIED` to `RETRIEVAL_PENDING`
  (`netbox/viewmodel/NetBoxViewModel.kt:1282-1313`) — the CSP voluntarily returning stock to the
  warehouse, the `netbox-warehouse-return` hand-off ("Out" in `00-core.md` §8), not a customer's Netbox
  coming back through `CUSTOMER_RECOVERY_PENDING`.
- `RolloutCoverageAssistSheet`, `RolloutDeclineReasonSheet`, `SlotProposalSheet`,
  `UnreachableQualityWarningSheet` (`home/ui/drilldowns/install/*.kt`) — capacity/coverage rollout assist
  (`coverage.rollout.*` keys, `RolloutCoverageAssistSheet.kt:90-171`), an install-decline reason set
  (`decline.rollout.*`, `RolloutDeclineReasonSheet.kt:47,99-229`), an install date-slot picker
  (`slot.datepicker.*`, `SlotProposalSheet.kt:161-164`), and a `CUSTOMER_UNREACHABLE` quality-loss
  warning on declining an install (`UnreachableQualityWarningSheet.kt:31-36`) — all address-to-install
  territory.
- `SectionCard` (`home/ui/drilldowns/install/SectionCard.kt`) — a thin wrapper delegating to
  `core/common`'s `DrilldownSection`/`IconBadge` (`:1-37`); a shared presentational component, not a
  screen of any one workflow.
- `SheetAnalyticsViewModel` (`core/data/src/main/java/com/wiom/csp/core/data/analytics/SheetAnalyticsViewModel.kt`) —
  a shared helper ViewModel for firing `sheet_opened`/`pickup_confirmed`/etc. analytics events from any
  feature's bottom sheets (`:7-39`); not itself a screen. Its `trackPickupConfirmed` is called from
  `feature/home/.../drilldowns/pickup/PickupDrilldownContent.kt:349`, outside this candidate set.
- `SimInfoDebugScreen` (`home/ui/debug/SimInfoDebugScreen.kt`) — no mention of netbox, pickup, recovery
  or custody anywhere in the file (checked directly); a SIM-diagnostics debug panel, included in this
  candidate list only because another file in the same debug module matched a seed term.
- `TdsDrilldownScreen`, `TdsHistoryScreen`, `TransferFlowScreen` (`wallet/ui/*.kt`) — no mention of
  netbox, pickup, recovery or custody anywhere in any of the three files (checked directly); general
  wallet TDS/TCS breakdown, TDS history and inter-wallet transfer screens, included only because another
  file in the wallet module matched a seed term.
- `WalletDebugScreen` (`wallet/ui/WalletDebugScreen.kt`) — a developer-only "Wallet Debug Panel" (`:49`)
  that switches the wallet-home screen between mocked JSON scenarios, including a `DUES_LOSS` chip
  labelled "Dues (loss + damage)" for lost-Netbox dues (`:112-118`); dev tooling for exercising the real
  Wallet home screen's Dues card (not itself in this candidate set), not a production interface.
- `QualityDrilldown` (`home/ui/strip/drilldowns/QualityDrilldown.kt`) — every "recovery" hit in this file
  is the CSP quality/evaluation cycle's `RECOVERY` composite tier state (`:102,252,257,694-726,921,949`),
  a false-positive seed match unrelated to Netbox recovery.

## Not read

(none — all 32 candidates were opened, plus the view models, repositories and API services they call
into.)

## Experiment arms and remote config

None found. No row above is chosen between by an experiment arm or remote-config value. The one
decision point that does gate which screen a case sees — `DevicePickupFlow`'s `viewModel == null` /
`photoUri == null` branch sending OTP and Photo-Info confirmation to `SUCCESS`/`REWARD` instead of
`VERIFICATION_PENDING` (`PickupFlow.kt:233-235,322-324`) — is plain Kotlin null-checking on a
caller-supplied parameter (the dev-portal jump-target path, `PickupFlow.kt:48-49`), not a flag read from
remote config.
