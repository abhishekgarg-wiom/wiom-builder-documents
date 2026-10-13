# Interface inventory: csp-app-2 (service-task-to-resolution)

Repo snapshot read: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app`. All paths below are
relative to that root.

## Rows

### Interface: CSP app · Diagnose device issue (bottom sheet)

- **Reached from:** `RestoreDrilldownContent` declares an `onDiagnoseClick: () -> Unit` parameter
  (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt:90`),
  which `TaskDrilldownScreen.kt` wires to `showDiagnoseSheet = true`
  (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:1181-1184`). But
  `onDiagnoseClick` is never invoked inside `RestoreDrilldownContent.kt` — a repo-wide search for
  "diagnos" in that 935-line file returns only the parameter declaration at line 90, no call site. As
  coded, this sheet has no live button to open it from the restore drilldown.
- **Shows, and what decides it:** Title, a free-text "Device ID" field (`OutlinedTextField`, no
  picker/scanner — comment calls it "simplified — mock sets a default",
  `.../drilldowns/restore/DiagnoseFaultSheet.kt:83-97`), and four fault-code radio options
  (`DEVICE_MALFUNCTION`, `POWER_FAILURE`, `PHYSICAL_DAMAGE`, `FIRMWARE_ISSUE` —
  `feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreModels.kt:73-79`,
  listed at `DiagnoseFaultSheet.kt:53-58`). Doc comment: "Device ID + fault code (radio). Both
  required. System verifies independently. Within P_SR_RECLASS_WINDOW only."
  (`DiagnoseFaultSheet.kt:36-40`) — `P_SR_RECLASS_WINDOW` appears only in this comment; no config key
  or gate by that name exists anywhere else in the repo.
- **Actions:** "Submit diagnosis" button (`WiomButton`, `DiagnoseFaultSheet.kt:138-149`), enabled only
  when both device ID and a fault are set (`isValid`, line 60). On click it calls
  `onSubmitTracked(fault.name)` then `onSubmit(deviceId, fault)` (lines 141-144). In
  `TaskDrilldownScreen.kt:1387-1392`: `onSubmitTracked` fires
  `onRestoreFaultDiagnosedTracked(task.authorityEntityId, faultCode)` (analytics only); `onSubmit` is
  `{ _, _ -> showDiagnoseSheet = false }` — it discards the device ID and fault code and only closes
  the sheet. The sheet is dismissible (`onDismissRequest = onDismiss`, line 63) with no confirm step.
  A fully-built, unreached handler exists: `RestoreViewModel.onDiagnosisSubmitted(deviceId, faultCode)`
  (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreViewModel.kt:299-318`,
  commented "§1.6 Diagnose Fault — server-confirmed (gateway). outcome = CONFIRMED → RECLASSIFIED.
  DENIED → toast + stay.") which calls `restoreRepo.diagnoseFault(taskId, deviceId, faultCode.name)`,
  hitting `POST service-resolution/{task_id}/diagnose-fault`
  (`core/network/src/main/java/com/wiom/csp/core/network/service/RestoreApiService.kt:70-75`,
  body `DiagnoseFaultRequest`/`ActionRequest.diagnosisDeviceId`/`diagnosisFaultCode` at
  `RestoreApiService.kt:88-104`). A repo-wide search for `onDiagnosisSubmitted` finds only its own
  definition — no call site anywhere.
- **Defaults and ranges:** Device ID starts empty; no fault pre-selected. No numeric range. No config
  key found for a `P_SR_RECLASS_WINDOW` time window.
- **Messages:** `diagnose.title: "Diagnose device issue"` (`restore_labels_v1.0_hi_en.json:230-232`),
  `diagnose.device_label: "Device:"` (`:510-512`),
  `diagnose.device_placeholder: "Enter device ID"` (`:386-388`),
  `diagnose.system_will_verify: "System will verify"` (`:250-252`) — states what the system will do;
  `cta.submit_diagnosis: "Submit diagnosis"` (`:198-200`). Fault option labels:
  `fault.DEVICE_MALFUNCTION: "Device malfunction"`, `fault.POWER_FAILURE: "Power failure"`,
  `fault.PHYSICAL_DAMAGE: "Physical damage"`, `fault.FIRMWARE_ISSUE: "Firmware issue"`
  (`restore_labels_v1.0_hi_en.json:234-249`).
- **Failure and status screens; polling:** None rendered by the sheet itself — `onSubmit` just closes
  it (see Actions). No loading/error state wired. No polling.
- **Ends as:**

### Interface: CSP app · NetBox swap — intro (`NetBoxSwapIntroScreen`)

- **Reached from:** Overflow menu item "NetBox बदलना है" (`overflow.swap_netbox`) on the restore task
  drilldown, shown only when `swapEnabled` (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:749-765`).
  Tapping it calls `onNavigateToSwap(task.swapTaskId ?: task.authorityEntityId, task.deviceId)`
  (line 762), which `AppNavGraph.kt:494` turns into
  `navController.navigate(AppRoutes.netboxSwapFlow(taskId, oldDeviceId))`
  (`app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:488-494`), landing on route
  `netbox_swap_flow/{taskId}?oldDeviceId={oldDeviceId}`
  (`core/common/src/main/java/com/wiom/csp/core/common/navigation/AppRoutes.kt:106-110`), rendered by
  `NetBoxSwapHostScreen` (`AppNavGraph.kt:1425-1439`) which shows `NetBoxSwapIntroScreen` when
  `state.step == SwapStep.INTRO`
  (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapHostScreen.kt:43-57`).
  Gating: `swapEnabled = homeViewModel.isSwapEnabled && liveTask.taskFamily == "RESTORE"`
  (`AppNavGraph.kt:497`). Also reached by tapping the "resolve the service ticket" CTA when a swap is
  already in progress: `onContinueSwap = { onNavigateToSwap(...) }` on the restore drilldown
  (`TaskDrilldownScreen.kt:1209-1210`), gated by `swapInProgress` (computed from
  `liveTask.swapTaskId ?: liveTask.authorityEntityId) in activeSwapTaskIds`, `AppNavGraph.kt:496`) —
  that path resumes mid-flow via `NetBoxSwapSession`, not necessarily at INTRO.
  Role gating: restricted to the task's assigned CSP, same as the rest of the restore drilldown; no
  separate role check in this screen.
- **Shows, and what decides it:** `SwapProgressIndicator(step)` at SCAN_NEW/ACTIVE
  (`NetBoxSwapIntroScreen.kt:96`, cell logic in `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/SwapModels.kt:61-97`),
  a placeholder router illustration (`IllustrationCircle`, lines 157-176 — comment: "Placeholder for
  the Figma router illustration ... designers can swap this for the real SVG asset later"), heading
  and subtitle.
- **Actions:** "मदद" (Help) text button → `onHelp` → `viewModel.trackCallInitiated()`
  (analytics only, no actual call; `NetBoxSwapHostScreen.kt:53`). Close (X) icon → `onClose` →
  tracks `trackSwapFailureReported("exited")` then `onExit()` (pops back to the drilldown,
  `NetBoxSwapHostScreen.kt:49-52`). Primary CTA "Start NetBox swap" → `onStart` →
  `viewModel::openReasonSheet` (`NetBoxSwapHostScreen.kt:54`), which opens `SwapReasonSheet` only
  if `step == INTRO && !isBusy`
  (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/NetBoxSwapViewModel.kt:106-113`).
- **Defaults and ranges:** None (no numeric input on this screen).
- **Messages:** `swap.intro.heading: "Swap NetBox"`, `swap.intro.subtitle: "Complete this process step
  by step"`, `swap.intro.cta: "Start NetBox swap"` (`app/src/main/assets/netbox_swap_labels_hi_en.json:10-20`);
  `swap.help: "Help"` (`:6-8`); `swap.scan.cancel: "Cancel"` (used as the close icon's content
  description, `:146-148`).
- **Failure and status screens; polling:** None on this screen; no polling.
- **Ends as:**

### Interface: CSP app · NetBox swap — reason picker (`SwapReasonSheet`)

- **Reached from:** Opened over `NetBoxSwapIntroScreen` when `state.showReasonSheet` is true
  (`NetBoxSwapIntroScreen.kt:147-154`), itself set by `openReasonSheet()`
  (`NetBoxSwapViewModel.kt:106-113`) from the intro screen's primary CTA.
- **Shows, and what decides it:** Title and subtitle, then one row per `SwapReason` from
  `_state.value.reasons`, populated in `init {}` from `repository.getSwapReasons()`
  (`NetBoxSwapViewModel.kt:62-71`); each row's label is a `WiomLabels` key resolved via
  `WiomLabels.tryResolve(reason.label)` (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/SwapReasonSheet.kt:126-134`).
  Reason ids map 1:1 to `DiagnosisFaultType` (`DEVICE_HARDWARE`, `DEVICE_SOFTWARE`,
  `DEVICE_CONNECTIVITY`, `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/SwapModels.kt:99-107,123-132`)
  — the id doubles as the API value sent in the gate check (`diagnosisFaultType`).
- **Actions:** Tapping a row calls `onReasonClick(reason)` → `onReasonSelected`
  (`NetBoxSwapHostScreen.kt:55`), which highlights the row immediately
  (`_state.value.copy(selectedReasonId = reason.id)`) then after a 250 ms feedback delay
  (`REASON_TAP_FEEDBACK_MS`, `NetBoxSwapViewModel.kt:124-138,683`) sets `confirmedReasonId`, closes the
  sheet and advances `step = SwapStep.SCAN_NEW` (`NetBoxSwapViewModel.kt:130-136`). The sheet is
  dismissible via drag-down/scrim tap → `onDismiss` → `dismissReasonSheet()`, which cancels the
  pending advance and clears the selection (no state change) — `NetBoxSwapViewModel.kt:115-122`.
- **Defaults and ranges:** No reason pre-selected (`selectedReasonId = null` until tapped,
  `SwapReasonSheet.kt` doc comment lines 44-45).
- **Messages:** `swap.reason.sheetTitle: "Choose a reason for the swap"`,
  `swap.reason.sheetSubtitle: "Pick one so we can start the process"`
  (`netbox_swap_labels_hi_en.json:22-28`); reason labels `swap.reason.deviceHardware: "Device hardware
  fault"`, `swap.reason.deviceSoftware: "Device software issue"`,
  `swap.reason.deviceConnectivity: "Device connectivity issue"` (`:30-40`) — these three are the
  labels the backend's placeholder reason list currently resolves to (`SwapReason.label` keys).
- **Failure and status screens; polling:** None. If `repository.getSwapReasons()` fails, it falls back
  to an empty list (`.getOrDefault(emptyList())`, `NetBoxSwapViewModel.kt:63`) — the sheet would render
  with no rows and no error message.
- **Ends as:**

### Interface: CSP app · NetBox swap — bridge/acknowledgement screen (`NetBoxSwapBridgeScreen`)

- **Reached from:** Nothing. `NetBoxSwapHostScreen`'s `when (state.step)` block
  (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapHostScreen.kt:42-175`)
  never calls `NetBoxSwapBridgeScreen`, and a repo-wide search for `NetBoxSwapBridgeScreen(` finds only
  its own `fun` definition (`.../ui/swap/NetBoxSwapBridgeScreen.kt:56`) — no caller anywhere. Its doc
  comment says it is kept generic "so this screen can be reused for any future bridge step (e.g. a
  future 'scan old → OTP' bridge)" (lines 52-54), confirming it is unreached by design today, not a
  broken wire-up.
- **Shows, and what decides it:** Would show, per its parameters: a captured-device-ID chip
  (`capturedDeviceLabelKey` + `capturedDeviceId`), a router illustration, and a heading/subtitle pair —
  all passed in by the (absent) caller. The matching label strings exist in the bundle regardless:
  `swap.bridge.toNew.label: "Old NetBox"`, `swap.bridge.toNew.heading: "Now scan the new NetBox"`,
  `swap.bridge.toNew.subtitle: "Scan the new device you are about to install for the customer"`
  (`app/src/main/assets/netbox_swap_labels_hi_en.json:70-80`) — also unreferenced by any `.kt` caller.
- **Actions:** Close (X) → `onClose`; "मदद" → `onHelp`; primary CTA → `onAcknowledge`
  (`NetBoxSwapBridgeScreen.kt:62-64`) — all caller-supplied callbacks with no current caller.
- **Defaults and ranges:** None.
- **Messages:** `swap.bridge.cta: "OK"` (`netbox_swap_labels_hi_en.json:82-84`); `swap.scan.cancel:
  "Cancel"` (close icon description).
- **Failure and status screens; polling:** None.
- **Ends as:**

### Interface: CSP app · NetBox swap — scan new device (camera) (`NetBoxSwapCameraScreen`)

- **Reached from:** `NetBoxSwapHostScreen` renders this when `state.step == SwapStep.PHOTO_CAPTURE`
  (`.../NetBoxSwapHostScreen.kt:129-135`) — the manual-entry photo fallback path, reached after
  `onManualEntryConfirmed` sets `step = SwapStep.PHOTO_EDU` → user taps continue on
  `NetBoxSwapPhotoEduScreen` → `step = SwapStep.PHOTO_CAPTURE`
  (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/NetBoxSwapViewModel.kt:254-266`).
  Note the *main* new-device scan (SCAN_NEW step) uses a different composable,
  `DeviceScannerScreen` (`NetBoxSwapHostScreen.kt:59-85`), not this one — this screen is only the
  fallback camera for photographing the device label.
- **Shows, and what decides it:** Live `CameraPreviewView` full-bleed with a 350dp square capture-frame
  guide (`CAPTURE_FRAME_SIZE`, `.../ui/swap/NetBoxSwapCameraScreen.kt:53,103-112`); requests
  `Manifest.permission.CAMERA` on entry if not already granted (lines 71-83).
- **Actions:** Close (X) → `onClose` → `onExit` (`NetBoxSwapHostScreen.kt:130`). Shutter (72dp circle)
  → `onCaptured(previewView?.bitmap)` → in the host, stores the bitmap and calls
  `viewModel.onPhotoCaptured()`, advancing `step = SwapStep.PHOTO_CONFIRM`
  (`NetBoxSwapViewModel.kt:268-272`; host wiring `NetBoxSwapHostScreen.kt:131-134`). If permission was
  denied, a "Grant Permission" button re-requests it instead of showing the shutter (lines 163-186).
- **Defaults and ranges:** None (capture is a single square frame; no zoom/exposure controls).
- **Messages:** `swap.camera.instruction: "Keep the NetBox centered in the frame — the number must be
  clear"` (`app/src/main/assets/netbox_swap_labels_hi_en.json:390-392`);
  `pickup.scan.cameraPermissionRequired: "Camera permission is required to scan"`
  (`app/src/main/assets/pickup_labels_v1.0_hi_en.json:1052-1054`);
  `pickup.scan.grantPermission: "Grant Permission"` (`:776-778`).
- **Failure and status screens; polling:** Permission-denied state shown inline (see Actions); no
  retry/backoff beyond re-requesting the OS permission dialog. No polling.
- **Ends as:**

### Interface: CSP app · NetBox swap — photo review (`NetBoxSwapPhotoConfirmScreen`)

- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.PHOTO_CONFIRM`
  (`.../NetBoxSwapHostScreen.kt:136-141`), after a photo is captured on the camera screen.
- **Shows, and what decides it:** The captured bitmap (`photo` param) rendered 1:1-cropped in a
  square tile, or a router-icon placeholder if `photo == null` ("mock grabbed no frame",
  `.../ui/swap/NetBoxSwapPhotoConfirmScreen.kt:101-127`). A small discard (X) chip sits on the photo
  and does the same thing as Retake.
- **Actions:** "Retake photo" (secondary button, and the X chip on the photo) → `onRetake` →
  `viewModel.onPhotoRetake()`, which sets `step = SwapStep.PHOTO_CAPTURE` only if currently at
  `PHOTO_CONFIRM` (`NetBoxSwapViewModel.kt:274-278`). "Submit" (primary) → `onSubmit` →
  `viewModel.onPhotoSubmit()`, which reads `state.manualDeviceId` (set earlier in the manual-entry
  sheet, not from the photo itself), tracks `trackDevicePhotoCaptured(0)`, and calls
  `onNewDeviceScanned(deviceId)` — i.e. the photo is never actually parsed or uploaded by this submit
  path; it advances the flow using the manually-typed device ID
  (`NetBoxSwapViewModel.kt:280-284,339-349`).
- **Defaults and ranges:** None.
- **Messages:** `swap.photoConfirm.heading: "Is this photo OK?"`,
  `swap.photoConfirm.subtitle: "Check that the NetBox ID and QR are clearly visible"`
  (`app/src/main/assets/netbox_swap_labels_hi_en.json:394-400`); `swap.photoConfirm.retake: "Retake
  photo"` (`:406-408`); `swap.photoConfirm.submit: "Submit"` (`:402-404`).
- **Failure and status screens; polling:** None on this screen; no polling.
- **Ends as:**

### Interface: CSP app · NetBox swap — photo education (`NetBoxSwapPhotoEduScreen`)

- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.PHOTO_EDU`
  (`.../NetBoxSwapHostScreen.kt:124-128`), entered via `onManualEntryConfirmed(deviceId)` from the
  manual device-ID entry sheet (`NetBoxSwapViewModel.kt:254-260`), itself reached after
  `MAX_SCAN_ATTEMPTS` (3, `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/SwapModels.kt:48`)
  failed scans open the device picker (`onScanFailed`, `NetBoxSwapViewModel.kt:156-177`) →
  "enter manually" → `ManualEntrySheet` (not in this candidate set).
- **Shows, and what decides it:** A heading and two side-by-side example tiles (good/bad), each with a
  status badge and caption; images are static drawables
  (`R.drawable.swap_photo_example_good` / `_bad`,
  `.../ui/swap/NetBoxSwapPhotoEduScreen.kt:112-128`), not server-driven.
- **Actions:** Close (X) → `onClose` → `onExit`. "मदद" → `onHelp` → `trackCallInitiated()`
  (`NetBoxSwapHostScreen.kt:124-128`). "Take a clear NetBox photo" CTA → `onContinue` →
  `viewModel.onPhotoEducationContinue()`, advancing `step = SwapStep.PHOTO_CAPTURE` only if currently
  at `PHOTO_EDU` (`NetBoxSwapViewModel.kt:262-266`).
- **Defaults and ranges:** None.
- **Messages:** `swap.photoEdu.heading: "Verify the NetBox ID and QR with a photo"`
  (`app/src/main/assets/netbox_swap_labels_hi_en.json:374-376`);
  `swap.photoEdu.goodCaption: "Show the NetBox ID and QR clearly"` (`:378-380`);
  `swap.photoEdu.badCaption: "The NetBox ID and QR shouldn't be cut off or blurry"` (`:382-384`);
  `swap.photoEdu.cta: "Take a clear NetBox photo"` (`:386-388`) — note the CTA key name reads like a
  heading but its text is the button label.
- **Failure and status screens; polling:** None.
- **Ends as:**

### Interface: CSP app · NetBox swap — processing (`NetBoxSwapProcessingScreen`)

- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.PROCESSING`
  (`.../NetBoxSwapHostScreen.kt:114`), entered from `onPhysicalSetupAcknowledged()` ("मैंने नेट बॉक्स
  बदल दिया है" on the physical-setup screen, not in this candidate set) which sets
  `step = PROCESSING` and calls `performGateCheck()`
  (`NetBoxSwapViewModel.kt:358-363`).
- **Shows, and what decides it:** `SwapProgressIndicator(step)` (VERIFY cell ACTIVE) plus a spinner,
  title and subtitle; purely a wait screen with no user input
  (`.../ui/swap/NetBoxSwapProcessingScreen.kt:44-77`).
- **Actions:** None — no buttons. The view model auto-advances: `performGateCheck()` calls
  `repository.checkGate(taskId, oldDeviceId, newDeviceId, diagnosisFaultType = confirmedReasonId,
  diagnosisOutcome)` (`NetBoxSwapViewModel.kt:367-392`); on failure it routes to `step = ERROR` with
  `errorReturnStep = PHYSICAL_SETUP` (lines 379-387); on success it calls `confirmPhysicalSwap()`
  (`repository.confirmPhysical(taskId)`), which on failure routes to `step = FAILED`
  (non-retryable, lines 398-406) or on success sets `step = VERIFYING` and starts the poll countdown
  (lines 408-420).
- **Defaults and ranges:** None shown; the backend-returned `SwapConfig` (max retries, countdown
  seconds) is consumed on the next screen, not here.
- **Messages:** `swap.processing.title: "Initiating swap"`, `swap.processing.subtitle: "Running gate
  checks and device validation. Don't close the app."` (`app/src/main/assets/netbox_swap_labels_hi_en.json:302-308`).
- **Failure and status screens; polling:** This screen itself has no failure UI (failures route away
  to `ERROR`/`FAILED`, see Actions). No polling on this screen; it is a one-shot wait during the gate
  check + confirm-physical calls.
- **Ends as:**

### Interface: CSP app · NetBox swap — verifying / countdown (`NetBoxSwapVerifyingScreen`)

- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.VERIFYING`
  (`.../NetBoxSwapHostScreen.kt:115-123`), entered from `confirmPhysicalSwap()` after the swap is
  initiated server-side (`NetBoxSwapViewModel.kt:395-420`), or resumed directly on process restart if
  the saved session was mid-verification (`NetBoxSwapViewModel.kt:97-101`).
- **Shows, and what decides it:** `SwapProgressIndicator`; a summary card with old/new device IDs
  (`oldDeviceId`, `newDeviceId` params); a circular countdown (`remainingSeconds`/`totalSeconds`) with
  `mm:ss` text in the center, progress = `(total - remaining) / total`
  (`.../ui/swap/NetBoxSwapVerifyingScreen.kt:60-65,148-161`).
- **Actions:** Close (X) → `onClose` → `onExit`. "मदद" → `onHelp` → `trackCallInitiated()`
  (`NetBoxSwapHostScreen.kt:121-122`). No other buttons — this screen has no retry/confirm action
  itself. The view model drives it: `startPollingLoop` counts the countdown down 1s at a time, then
  polls `repository.getVerificationStatus(taskId)` every 5s (`POLL_INTERVAL_MS`,
  `NetBoxSwapViewModel.kt:425-485,684`). On `state == "COMMITTED"` or `vlResult == "CONFIRMED"` →
  `step = SUCCESS` (lines 441-456); on `state == "FAILED"` → `step = FAILED` (lines 457-465); on
  `vlResult == "NOT_CONFIRMED"` or `"NO_DATA"` → `enterNotVerified(outcome)` (lines 466-479); any other
  status (`PENDING`/`REQUESTED`/`PROVISIONAL`) just continues polling (line 480).
- **Defaults and ranges:** Countdown starts from the backend's `config.firstCheckDelaySeconds`
  (default `600` in the local `SwapConfig` fallback,
  `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/SwapModels.kt:160-169`); poll interval
  fixed at 5000 ms client-side (`POLL_INTERVAL_MS`).
- **Messages:** `swap.verifying.title: "Verifying swap…"` (`app/src/main/assets/netbox_swap_labels_hi_en.json:206-208`);
  `swap.confirm.oldLabel: "Old NetBox:"`, `swap.confirm.newLabel: "New NetBox:"` (`:86-92`).
- **Failure and status screens; polling:** Polling runs every 5s after the initial countdown and
  continues "until terminal state" (`startPollingLoop` comment, `NetBoxSwapViewModel.kt:423-424`);
  it stops on `COMMITTED`/`CONFIRMED` (→ SUCCESS), `FAILED` (→ FAILED), or
  `NOT_CONFIRMED`/`NO_DATA` (→ NOT_VERIFIED). No visible failure state on this screen itself; all
  terminal outcomes navigate away to another step.
- **Ends as:**

### Interface: CSP app · NetBox swap — scan success (transient) (`NetBoxSwapScanSuccessScreen`)

- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.SCAN_NEW_SUCCESS`
  (`.../NetBoxSwapHostScreen.kt:102-105`), with `messageKey = "swap.scanSuccess.new"` hardcoded at the
  call site. The transition into and out of this step is timer-driven by the view model
  ("the auto-advance ... lives in NetBoxSwapViewModel so the timing is controlled by the state
  machine, not the composable", `.../ui/swap/NetBoxSwapScanSuccessScreen.kt:48-51`) — however, no
  code in `NetBoxSwapViewModel.kt` sets `step = SwapStep.SCAN_NEW_SUCCESS` or transitions away from
  it; `onNewDeviceScanned` goes straight from `SCAN_NEW` to `PHYSICAL_SETUP`
  (`NetBoxSwapViewModel.kt:339-349`). This screen's `SCAN_NEW_SUCCESS` branch in the host is
  consequently unreachable in the current wiring, despite the composable and enum state existing.
- **Shows, and what decides it:** An animated green check in a circle plus a centered message, no
  progress indicator by design ("the success moment is its own beat", lines 42-47).
- **Actions:** None — no buttons; purely an animated acknowledgement.
- **Defaults and ranges:** None.
- **Messages:** `swap.scanSuccess.new: "New NetBox is ready for swap"`
  (`app/src/main/assets/netbox_swap_labels_hi_en.json:62-64`) — states what the system has determined
  (device is ready), though as noted above this screen is not currently reached.
- **Failure and status screens; polling:** None; no polling.
- **Ends as:**

### Interface: CSP app · NetBox swap — not verified (`NetBoxSwapNotVerifiedScreen`)

- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.NOT_VERIFIED`
  (`.../NetBoxSwapHostScreen.kt:150-160`), entered from `enterNotVerified(outcome)` when the VL poll
  on the verifying screen returns `NOT_CONFIRMED` or `NO_DATA`
  (`NetBoxSwapViewModel.kt:466-479,494-514`); also restored directly on process restart if the saved
  session was at this step (lines 93-96).
- **Shows, and what decides it:** An amber alert icon, title, and one of two body messages chosen by
  `outcome`: `SwapValidationOutcome.NO_DATA` → `swap.notVerified.body.noData`; else →
  `swap.notVerified.body.notConfirmed`
  (`.../ui/swap/NetBoxSwapNotVerifiedScreen.kt:49-53`).
- **Actions:** Close (X) → `onClose` → tracks `trackSwapFailureReported("not_verified_exit")` then
  `onExit()` (`NetBoxSwapHostScreen.kt:154-157`). Primary CTA is either "Try again" (`onRetry`) or
  "Done from my side" (`onSelfConfirm`), switched by `canSelfConfirm`
  (`.../NetBoxSwapNotVerifiedScreen.kt:128-137`). Retry → `viewModel.onNotVerifiedRetry()` → calls
  `repository.retryValidation(taskId)`; on success resumes polling immediately at `step = VERIFYING`
  with no countdown; on failure (e.g. "409 MAX_RETRIES_REACHED") flips `canSelfConfirm = true` without
  changing the step (`NetBoxSwapViewModel.kt:586-611`). Self-confirm →
  `viewModel.onNotVerifiedSelfConfirm()` → calls `repository.selfConfirm(taskId, attestation =`
  `"I confirm the customer's internet is working even though Wiom can't validate it."` (the literal
  attestation string, `NetBoxSwapViewModel.kt:538-569,686-687`) → on success, `step = SUCCESS`; on
  failure, `step = ERROR` with `errorReturnStep = NOT_VERIFIED`
  (`NetBoxSwapViewModel.kt:560-568`). Both CTAs are disabled while `isBusy`
  (`NetBoxSwapNotVerifiedScreen.kt:135`).
- **Defaults and ranges:** `canSelfConfirm` flips to true once
  `notVerifiedRetryCount >= (swapConfig?.maxRetries ?: 3)` OR the time since first reaching this screen
  exceeds `(swapConfig?.exhaustCapSeconds ?: 1200) * 1000` ms — i.e. default 3 retries or 1200 s (20
  minutes) (`enterNotVerified`, `NetBoxSwapViewModel.kt:494-514`); an escalation timer
  (`startEscalationTimer`) also flips it automatically once the exhaust window elapses even without a
  manual retry (lines 516-532).
- **Messages:** `swap.notVerified.title: "Swap not verified"`
  (`app/src/main/assets/netbox_swap_labels_hi_en.json:234-236`);
  `swap.notVerified.body.notConfirmed: "The new NetBox isn't online yet, or the old one is still on."`
  (`:238-240`); `swap.notVerified.body.noData: "Couldn't get device data. Check the network and both
  devices."` (`:242-244`); `swap.notVerified.retryCta: "Try again"` (`:246-248`);
  `swap.notVerified.selfConfirmCta: "Done from my side"` (`:250-252`) — this CTA's label and the
  attestation string it submits both state that the CSP is personally vouching the connection works,
  even though the system could not confirm it.
- **Failure and status screens; polling:** This is itself the "pending/failed verification" status
  screen reached from the verifying screen's poll. It does not poll on its own; "Try again" triggers
  one retry call, not a loop. Forward-only per the `SwapStep.NOT_VERIFIED` doc comment (no path back
  to `VERIFYING`'s countdown; a retry re-enters polling at `VERIFYING` directly).
- **Ends as:**

### Interface: CSP app · NetBox swap — error (blocking, full-screen) (`NetBoxSwapErrorScreen`)

- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.ERROR`
  (`.../NetBoxSwapHostScreen.kt:167-174`). Entered from: the gate check failing on the processing
  screen (`errorReturnStep = PHYSICAL_SETUP`, `NetBoxSwapViewModel.kt:379-387`), or self-confirm
  failing on the not-verified screen (`errorReturnStep = NOT_VERIFIED`, lines 560-568).
- **Shows, and what decides it:** A red alert icon plus a title/body pair selected by the `error`
  (`SwapError`) value — one of `NewDeviceInvalid`, `TicketNotActionable`, `InvalidFaultType`,
  `ReplacementInvalid`, `DeviceNotLinked`, `SwapInProgress`, `Generic`, or `SwapFailed` (which reuses
  the Generic copy) (`.../ui/swap/NetBoxSwapErrorScreen.kt:50-67`). These map to backend gate codes
  G7 (ticket not ASSIGNED/ESCALATED), G9 (invalid `diagnosisFaultType`), G2/G3 (replacement device
  state/ownership), G4/G5 (old device not linked), R3 (another swap already in progress) — per the
  `SwapError` doc comments (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/SwapModels.kt:134-153`).
- **Actions:** Close (X) only (no help link — "no help link on a dead-end error", line 79) → `onClose`
  → tracks `trackSwapFailureReported("error_exit")` then `onExit()`
  (`NetBoxSwapHostScreen.kt:169-172`). "Try again" → `onRetry` → `viewModel.onErrorRetry()`, which
  returns to `errorReturnStep` (default `INTRO` if none recorded) and, if that target is `PROCESSING`,
  re-runs `performGateCheck()`; if `NOT_VERIFIED`, restarts the escalation timer
  (`NetBoxSwapViewModel.kt:572-580`).
- **Defaults and ranges:** None.
- **Messages:** `swap.error.generic.title: "Something went wrong"`,
  `swap.error.generic.body: "Couldn't swap the device right now. Try again in a bit."`
  (`app/src/main/assets/netbox_swap_labels_hi_en.json:310-316`, used for both `Generic` and
  `SwapFailed`); `swap.error.newInvalid.title: "This NetBox cannot be used"` / body `"This device is
  either already mapped to another customer or is not in your inventory."` (`:158-164`);
  `swap.error.ticketNotActionable.title: "Ticket not actionable"` / body `"This service ticket is not
  in ASSIGNED or ESCALATED state. Please check the ticket status."` (`:166-172`);
  `swap.error.invalidFaultType.title: "Invalid fault type"` / body `"The selected reason is not valid
  for a device swap. Please choose a valid reason."` (`:174-180`);
  `swap.error.replacementInvalid.title: "Replacement invalid"` / body `"The new device is either not
  in the right state or does not belong to your CSP account."` (`:182-188`);
  `swap.error.deviceNotLinked.title: "Device not linked to this connection"` / body `"The old device
  does not match the connection on this service ticket. Scan the correct device."` (`:190-196`);
  `swap.error.swapInProgress.title: "Swap in progress"` / body `"A swap is already being processed for
  this ticket. Please wait for it to complete."` (`:198-204`); `swap.error.retryCta: "Try again"`
  (`:318-320`).
- **Failure and status screens; polling:** This is itself the blocking error screen; no polling; retry
  is a single re-attempt of whichever step failed (see Actions), not a loop.
- **Ends as:**

### Interface: CSP app · NetBox swap — success (`NetBoxSwapSuccessScreen`)

- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.SUCCESS`
  (`.../NetBoxSwapHostScreen.kt:142-149`), entered either from the verifying screen's poll returning
  `COMMITTED`/`CONFIRMED` (`NetBoxSwapViewModel.kt:441-456`) or from a successful self-confirm on the
  not-verified screen (lines 538-569).
- **Shows, and what decides it:** `SwapProgressIndicator` with all 4 cells complete; a summary card of
  old/new device IDs; a large green check with title/subtitle; a reminder card about returning the old
  box to the office (`.../ui/swap/NetBoxSwapSuccessScreen.kt:100-177`).
- **Actions:** Close (X) and the primary "Open service ticket" CTA are wired to the same callback:
  `onClose = onSwapCompleted` and `onDone = onSwapCompleted`
  (`NetBoxSwapHostScreen.kt:146-148`), which in `AppNavGraph.kt:1430-1438` calls
  `homeViewModel?.onDismissTaskDrilldown()`, `homeViewModel?.onPullToRefresh()`, then
  `navController.popBackStack(AppRoutes.HOME, inclusive = false)` — i.e. it pops all the way to Home
  and dismisses the drilldown rather than reopening the service ticket, despite the CTA's label.
  "मदद" → `onHelp` → `trackCallInitiated()`.
- **Defaults and ranges:** None.
- **Messages:** `swap.success.title: "NetBox swapped!"`,
  `swap.success.subtitle: "The new NetBox is live. Now resolve the service ticket."` — states what the
  CSP must still do; `swap.success.returnReminder: "Don't forget to return the old NetBox to the
  office"`; `swap.success.cta: "Open service ticket"` (`app/src/main/assets/netbox_swap_labels_hi_en.json:438-452`)
  — this label states an action ("open service ticket") that the wired handler does not perform (see
  Actions: it closes the drilldown and returns to Home instead).
- **Failure and status screens; polling:** None; terminal screen.
- **Ends as:**

### Interface: CSP app · NetBox swap — resume banner (`NetBoxSwapResumeBanner`)

- **Reached from:** Nothing. A repo-wide search for `NetBoxSwapResumeBanner` finds only its own `fun`
  definition (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapResumeBanner.kt:41`)
  — no call site in `NetBoxHomeScreen.kt`, `NetBoxHomeV2Screen.kt`, or anywhere else. Its own doc
  comment says it is meant for "the NetBox home when an incomplete swap exists (spec §4.2)" (lines
  31-33), but that wiring does not exist in this snapshot.
- **Shows, and what decides it:** A brand-tinted card with a swap icon, a one-line title and subtitle
  (both `maxLines = 1`, ellipsized), and a chevron — would be clickable in full
  (`.../ui/swap/NetBoxSwapResumeBanner.kt:45-93`).
- **Actions:** Tapping anywhere on the row → `onResume` (caller-supplied; no current caller).
- **Defaults and ranges:** None. Comment notes a "48 hr badge has been retired here" (lines 36-38) —
  no remaining-time window is shown even though one exists server-side for resumable swaps.
- **Messages:** `swap.resumeBanner.title: "NetBox swap in progress"`,
  `swap.resumeBanner.subtitle: "Tap here to finish the process"`
  (`app/src/main/assets/netbox_swap_labels_hi_en.json:410-416`).
- **Failure and status screens; polling:** None.
- **Ends as:**

## Not this workflow

- **`DrilldownData.kt`** (`core/model/src/main/java/com/wiom/csp/core/model/DrilldownData.kt`) — a
  shared model file, not a screen. Its "complaint"/"resolve" hits are `ConnectionIdentity.resolved`
  (identity lookup, line 325) and `QualityMetric.complaintsClosedInTime` (a CSP quality-score input,
  line 361) — both feed the Quality/Earnings/Exposure drilldowns, not an individual customer service
  task's diagnosis/resolution.
- **`EscalationNoticeScreen.kt`** (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/EscalationNoticeScreen.kt`) —
  fully read. It is "F7 · W7 — Risk-triggered Escalation Notice" for unresolved security-deposit dues
  exceeding a threshold (lines 47-53), part of the custody/wallet dues flow, not a customer complaint
  or service task escalation.
- **`ExposureDrilldown.kt`** (`feature/home/.../strip/drilldowns/ExposureDrilldown.kt`, 2448 lines) —
  the device-ordering/capacity-exposure drilldown. Grepped for "swap"/"resolve"/"complaint"/"diagnos"/
  "escalat": every hit is incidental ("swapping the mock fixture", "the resolver" as a capacity-gate
  variable name, "the gateway resolves the instrument" in a payment-method comment) — none concern a
  customer service task.
- **`FinalStepScreens.kt`** (`feature/installation/.../FinalStepScreens.kt`, 1482 lines) — install-flow
  router-configuration screens. "resolve"/"swap" hits are a location-permission-reprompt callback name
  (`onResolved`) and a comment about swapping a CTA to "Open app settings" — unrelated to fault
  diagnosis or restore/resolution.
- **`ImpactedConnectionsSheet.kt`** (`core/common/.../ImpactedConnectionsSheet.kt`) — a quality-drilldown
  component listing connections behind a CSP quality metric (M2-M6); "complaint"/"resolved" refer to
  complaint-count quality metrics and hardcoded sample rows (`WBOX-8821` etc., lines 326-337), not an
  individual service task's resolution.
- **`OrderPaymentScreen.kt`** (`feature/netbox/.../OrderPaymentScreen.kt`) — its own header comment
  says: "PARKED: not registered in NetBoxNavGraph and not reachable from any screen" (lines 53-60); it
  is the device-order payment summary, unrelated to service-task resolution even when live.
- **`PickupDrilldownContent.kt`** (`feature/home/.../drilldowns/pickup/PickupDrilldownContent.kt`) — the
  NBREC netbox-pickup/recovery drilldown (a different task family, `NETBOX_PICKUP`, with its own
  `RESOLVED` terminal state at lines 305,485). "restore" appears only in two comments noting it reuses
  the Restore screen's banner-mapping *pattern* (lines 122,392) — it is a separate workflow, not
  service-task-to-resolution.
- **`WalletLedgerScreen.kt`** (`feature/wallet/.../WalletLedgerScreen.kt`) — wallet ledger. "swap" is a
  code comment ("swapped the ledger for another ... type"); "resolved" is a local variable from label
  lookup (`WiomLabels.get`, lines 474-475). Unrelated to service tasks.
- **`WebViewConfiguringContent.kt`** (`feature/installation/.../WebViewConfiguringContent.kt`) — install
  flow: router web-portal login during setup. "resolve" refers to resolving a login plan from an SSH
  firmware read, "diagnos" appears only in a comment about diagnostic viewport logging — neither is
  about diagnosing or resolving a customer-reported fault.

## Not read

(none — every candidate was opened in full, or grepped in full for the seed terms and confirmed
incidental; see "Not this workflow" above for the grep-based determinations.)

## Experiment arms and remote config

- **`netbox_swap_enabled`** (Firebase Remote Config key, cached in `SharedPreferences` under
  `wiom_swap_flag`) — gates both the overflow "NetBox बदलना है" menu item and the whole swap entry
  point (`swapEnabled = homeViewModel.isSwapEnabled && liveTask.taskFamily == "RESTORE"`,
  `app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:497`). Default when unset/unfetched:
  `false` (`prefs.getBoolean(KEY_SWAP_ENABLE, false)`,
  `core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt:29-30,45`) — i.e. a
  new case sees no NetBox-swap path unless this flag has been fetched and activated true.
