# Interface reading: csp-app-4 (service-task-to-resolution)

Source: `wiom-csp-app` candidates list at
`/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/inventory/parts/service-task-to-resolution-csp-app-4.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`.

Of the 31 candidates, almost all are either the new-install wizard (a different workflow,
already mapped under `address-to-install`) or the NetBox custody/recovery/pickup domain
(device delivery confirmation, SD/settlement, pickup, recovery — the sibling `netbox-recovery`
workflow in this same run). Two candidates are genuinely part of this workflow: the RESTORE
task's executor-assignment sheet, and the device scanner shared between the Netbox swap flow
and the (out-of-scope) Netbox pickup flow.

## Rows

### Interface: CSP app — Restore Drilldown — Executor Assignment Sheet
- **Reached from:** the RESTORE task drilldown's primary CTA
  (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:1122-1161`),
  dispatched by `RestoreState` (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreModels.kt:6-21`):
  PENDING_ACCEPTANCE/RESPOND_NOW with more than one executor on the team (`hasTeam = restoreExecutors.size > 1`),
  ACCEPTED when the CSP hasn't explicitly picked themselves in team mode, and ASSIGNED_TECHNICIAN
  when the current executor isn't the CSP themselves (`TaskDrilldownScreen.kt:1134-1160`). Not
  offered in WORKING/ESCALATED_CSP_ACTIVE/CUSTOMER_DENIED (those route straight to "resolve") nor
  while a swap is in progress for this ticket (the drilldown's CTA is overridden to "continue
  swap" instead — `RestoreDrilldownContent.kt:486-494`). No separate Home-feed shortcut: unlike
  the Install drilldown, grep of `HomeScreen.kt` finds no `RestoreExecutorSheet`/`restoreExecutors`
  reference — this sheet only opens from inside the drilldown.
- **Shows, and what decides it:** a radio list of `executors` passed in as
  `restoreExecutors.map { RestoreExecutorData(it.id, it.name, it.isSelf) }`
  (`TaskDrilldownScreen.kt:1396`); pre-selection order is the task's current executor
  (`currentExecutorId = task.executor?.id`) if it matches a row, else self, else the first row
  (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreExecutorSheet.kt:62-64`).
  Self row always shows the fixed label `executor.self`, not the CSP's real name
  (`RestoreExecutorSheet.kt:113-117`).
- **Actions: button → handler → call:** row tap selects
  (`RestoreExecutorSheet.kt:96-119`); "+ नया मेंबर जोड़ें" (only rendered when
  `onAddTechnicianClick` is non-null) dismisses this sheet and asks the drilldown to open the
  Add-Technician sheet instead (`RestoreExecutorSheet.kt:122-133`,
  `TaskDrilldownScreen.kt:1404-1407`); primary CTA — label is `cta.assign_self` ("मैं ठीक करूँगा")
  when self is selected, else `cta.assign` ("टीम को भेजें") (`RestoreExecutorSheet.kt:137-146`) —
  always enabled, calls `onAssign(selected)` →
  `HomeViewModel.onRestoreExecutorAssigned(cardId, executorId, executorName, isSelf)`
  (`feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:2683`). That
  handler reads the pre-morph `sourceState` first (reading it after the optimistic morph would
  always see the post-morph value) and dispatches by branch: self-pick from
  ASSIGNED_TECHNICIAN → `restoreRepository.recallTask` (a genuine take-back, tracked distinctly);
  self-pick from PENDING_ACCEPTANCE → accept the task; self-pick from ACCEPTED → no call, state
  already correct (`HomeViewModel.kt:2708-2755`). Assigning someone else morphs the card to
  ASSIGNED_TECHNICIAN optimistically, then calls `ASSIGN_TECHNICIAN` — preceded by `ACCEPT_TASK`
  if coming from PENDING_ACCEPTANCE (this stamps `first_response_at`, which suppresses a Tier-0
  FRM penalty in Quality OS — the comment calls this "must NOT be skipped") or by `RECALL_TASK`
  if reassigning from one technician to another (`HomeViewModel.kt:2756-2812`). Sheet itself can
  be dismissed (`onDismissRequest = onDismiss`).
- **Defaults and ranges:** none beyond the pre-selection order above.
- **Messages:** `executor.title` "कौन ठीक करेगा?" / "Who will fix?"
  (`app/src/main/assets/restore_labels_v1.0_hi_en.json:202-205`); `executor.self` "मैं खुद करूँगा" /
  "I'll do it myself" (`restore_labels_v1.0_hi_en.json:206-209`, identical text also defined in
  `install_labels_v1.4_hi_en.json:738-741` — no conflict); `cta.assign` "टीम को भेजें" / "Send to
  team" (`restore_labels_v1.0_hi_en.json:222-225`, same text as `install_labels_v1.4_hi_en.json:302-305`);
  `cta.assign_self` "मैं ठीक करूँगा" / "I'll fix it" (`restore_labels_v1.0_hi_en.json:226-229`);
  `executor.add_new` "+ नया मेंबर जोड़ें" / "+ Add new member"
  (`app/src/main/assets/home_labels_hi_en.json:462-465`). On success for a non-self assignment,
  `toast.executor_assigned` "व्यक्ति तय हो गया" / "Executor assigned"
  (`restore_labels_v1.0_hi_en.json:366-369`) — **states what the system did**, fired only after
  the morph, not gated on the API call's own result. On any dispatch failure,
  `toast.action_failed` "कार्रवाई विफल — फिर कोशिश करें" / "Action failed — try again"
  (`restore_labels_v1.0_hi_en.json:526-529`), and the repository is told to refresh from source
  (`HomeViewModel.kt:2806-2812`).
- **Failure and status screens; polling:** no loading/disabled state on the sheet's own Assign
  button while the API call is in flight (it is always `enabled`, same gap as the Install
  drilldown's `ExecutorAssignmentSheet`); the sheet has already closed by the time the result is
  known (`onAssign` dismisses synchronously at the call site). No polling.
- **Ends as:** action: CSP app: send to team, picking self; action: CSP app: send to team, picking a member; action: CSP app: change the member; action: CSP app: add a team member

### Interface: CSP app — Netbox Swap — Scan the new NetBox
- **Reached from:** a RESTORE task's overflow (⋮) menu item "NetBox बदलना है"
  (`overflow.swap_netbox`), shown only when the Remote Config flag `netbox_swap_enabled` is on for
  this install and the task's family is RESTORE
  (`app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:497`,
  `feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:749-765`); tapping
  it calls `onNavigateToSwap(task.swapTaskId ?: task.authorityEntityId, task.deviceId)` →
  `navController.navigate(AppRoutes.netboxSwapFlow(taskId, oldDeviceId))` (`AppNavGraph.kt:493-495`),
  which mounts `NetBoxSwapHostScreen`
  (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapHostScreen.kt:29-187`).
  This screen is the `SwapStep.SCAN_NEW` step of that host — reached after the intro/reason sheet
  (`SwapStep.INTRO`), before physical setup (`NetBoxSwapHostScreen.kt:59-101`). If the CSP leaves
  mid-swap and returns, the Restore drilldown's primary CTA becomes "cta.continue_swap" (while
  `task.swapTaskId ?: task.authorityEntityId` is in `activeSwapTaskIds`) and re-enters the same
  host (`RestoreDrilldownContent.kt:486-494`, `AppNavGraph.kt:496`) — not necessarily back at this
  step; the resume target wasn't traced further (`SwapResumeViewModel.kt`/`NetBoxSwapResumeBanner.kt`
  exist but weren't opened — outside this candidate). **The scanner composable
  (`DeviceScannerScreen`, in file `feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/ScannerScreen.kt:73-114`)
  is shared** with the Netbox Pickup flow's device-scan step
  (`feature/pickup/src/main/java/com/wiom/csp/feature/pickup/PickupFlow.kt:174`) — that caller is
  the sibling `netbox-recovery` workflow and is out of scope here.
- **Shows, and what decides it:** live CameraX preview behind an ML Kit barcode/OCR analyzer
  (`DeviceIdAnalyzer`, 8-second timeout per attempt, `ScannerScreen.kt:190-230`), title override
  `swap.scanner.title` "नेट बॉक्स स्कैन" / "NetBox Scan" and instruction
  `swap.scanner.instruction` "नया नेट बॉक्स स्कैन करें" / "Scan the new NetBox" passed in by the
  swap host (`NetBoxSwapHostScreen.kt:75-76`,
  `app/src/main/assets/netbox_swap_labels_hi_en.json:454-460`); for this candidate,
  `expectedDeviceId = null` — any scanned device ID is accepted, since this is picking a *new*
  replacement device, not verifying a known one (`NetBoxSwapHostScreen.kt:71`). A scan-result box
  below the preview cycles ready/scanning/success/fail states
  (`ScannerScreen.kt:337-406`); the placeholder line under it is hardcoded to the Pickup-flow key
  `pickup.legacy.scanner.placeInCenter` ("नेटबॉक्स ID को स्कैनर के बीच में रखें") even on the
  swap path, although a swap-specific `swap.scanner.placeInCenter` key exists unused in the same
  labels file (`ScannerScreen.kt:326-332`, `netbox_swap_labels_hi_en.json:462` — not called from
  here). In debug builds, `ScanMode` can be forced to `ALWAYS_FAIL`/`AUTO` via
  `debugCfg.useMockScanner`/`forceScanFail` (`NetBoxSwapHostScreen.kt:60-66`); in release it is
  always `ScanMode.REAL`.
- **Actions: button → handler → call:** close (✕) → `onBack` → exits the whole swap flow
  (`NetBoxSwapHostScreen.kt:77`, tracked as `trackSwapFailureReported("exited")` by the caller at
  the INTRO step, not here). "स्कैनिंग शुरू करें"/"फिर से स्कैन करें" → starts/restarts the
  camera+analyzer. A successful scan (`onMatch` in the analyzer) → `onScanSuccess(deviceId, bitmap)`
  → `NetBoxSwapViewModel.onNewDeviceScanned(deviceId)`, which advances the flow straight to
  `SwapStep.PHYSICAL_SETUP` with `newDeviceId = deviceId` — no server validation at this step;
  that's deferred to a later gate check
  (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/NetBoxSwapViewModel.kt:335-349`).
  "आगे बढ़ें" after a success → `onScanSuccess` again (same handler; the CTA is just the confirm
  step of the same result).
- **Defaults and ranges:** up to `MAX_SCAN_ATTEMPTS = 3` failed attempts before falling back
  (`feature/netbox/src/main/java/com/wiom/csp/feature/netbox/swap/SwapModels.kt:48`); each
  individual attempt times out at 8 seconds (`ScannerScreen.kt:201-230`).
- **Messages:** `swap.scanner.title`/`swap.scanner.instruction` as above;
  `pickup.legacy.scanner.scanning` ("verifying…"), `pickup.legacy.scanner.scanFailed`,
  `pickup.legacy.common.proceed` ("आगे बढ़ें") and `pickup.scan.scanAgain`/`pickup.scan.startScanning`
  — all drawn from the shared Pickup-flow namespace rather than a swap-specific one
  (`ScannerScreen.kt:362,402,435,438`, `app/src/main/assets/pickup_labels_v1.0_hi_en.json`).
- **Failure and status screens; polling:** attempts 1–2 of `MAX_SCAN_ATTEMPTS` call
  `onScanFail`/show a `ScanFailModal` overlay (file not opened — not a candidate); on the 3rd
  failed attempt `onShowFailDialog` fires instead, which the swap host turns into a device-picker
  bottom sheet (`DevicePickerSheet`, not opened) listing replacement devices from
  `repository.searchReplacementDevices()` so the CSP can pick one without scanning
  (`NetBoxSwapViewModel.kt:156-177`). If ML Kit's barcode/OCR module isn't ready,
  `onScannerUnavailable` opens a manual device-ID entry sheet instead of the camera
  (`ScannerScreen.kt:181-189`, `NetBoxSwapViewModel.kt:286-288`). Every scan attempt — matched or
  not — is logged fire-and-forget to the backend with a captured camera frame
  (`logScanAttempt`/`NbrecScanAttemptRequest`, `NetBoxSwapViewModel.kt:294-331`); a logging
  failure never blocks the scan itself. No polling once a result (success or final failure) is
  reached.
- **Ends as:** action: CSP app: start a Netbox swap

## Not this workflow

New-install wizard (same workflow already mapped as `address-to-install`; these screens carry
S-numbers from that wizard and are unreachable from a RESTORE/service-task context):
- `feature/installation/.../screens/PaygAcceptanceScreen.kt` — S03, PayG security-fee acceptance.
- `feature/installation/.../screens/PaygSystemInfoScreen.kt` — S08C.
- `feature/installation/.../screens/PaymentChecklistScreen.kt` — S12, "payment received" + WiFi-saved gate.
- `feature/installation/.../screens/PhotoCaptureScreen.kt` — shared capture/review for S18/21/24 (NetBox/3-pin/wiring photos), called only from `DevicePhotoScreens.kt` inside the install wizard.
- `feature/installation/.../screens/PowerUpTimerScreen.kt` — S13.
- `feature/installation/.../screens/SelfieCameraScreen.kt` — S05, wired only from `InstallationNavGraph.kt`.
- `feature/installation/.../screens/SelfieReviewScreen.kt` — S06, same nav graph.
- `feature/installation/.../screens/StubScreens.kt` — dead stub scaffold; its own comment says S17-S32 are now real files elsewhere.
- `feature/installation/.../screens/SwitchOnConfirmScreen.kt` — S14.
- `feature/home/.../drilldowns/install/RolloutCoverageAssistSheet.kt` — ROLLOUT install-decline coverage-assist sheet (nearby connections), already rowed under `address-to-install`'s csp-app files.
- `feature/home/.../drilldowns/install/RolloutDeclineReasonSheet.kt` — ROLLOUT install-decline reason sheet, same.
- `feature/home/.../drilldowns/install/SlotProposalSheet.kt` — install slot-date picker, already rowed in `address-to-install/_maintainer/interfaces/csp-app.md`.
- `feature/home/.../drilldowns/install/SectionCard.kt` — a backward-compat delegate to `core/common`'s `DrilldownSection`, scoped to the install drilldown package; no content of its own.

NetBox custody / recovery / pickup / exit domain (the sibling `netbox-recovery` workflow in this
run, or plain device-custody surfaces with no link to a specific complaint/service task):
- `core/common/.../composables/PendingConfirmationBanner.kt` and `PendingConfirmationBlockerDialog.kt` — the 48-hour "confirm you received the delivered NetBox" reminder/blocker on Home; both route to `AppRoutes.NETBOX_DELIVERY_CONFIRM` (`feature/home/.../ui/HomeScreen.kt:457-463,496-516`), device-delivery custody, not a service task.
- `feature/netbox/.../ui/PickupCohortScreen.kt` — "नेटबॉक्स पिकअप" cohort list; shares rendering with "गुम हुए नेटबॉक्स" (lost-device cohorts) via `CohortListScreen`.
- `feature/netbox/.../ui/PickupExecutorSheet.kt` — "for CUSTOMER_RECOVERY_PENDING state" per its own doc comment; label key `recovery.executor.title`.
- `feature/netbox/.../ui/RecoveryListScreen.kt` — reads the `/nbrec/candidates` API (NBREC = the Netbox-recovery flow, per the platform glossary).
- `feature/netbox/.../ui/RecoverySuccessScreen.kt` — same recovery family (by package and naming; not fully read beyond its imports/header once the family was established).
- `feature/netbox/.../ui/RequestNewScreen.kt` — "Surface 6 — Request New NetBox", a standalone device-inventory request against the CSP's wallet, not tied to any task.
- `feature/netbox/.../ui/ReturnFlowScreen.kt` — "Surface 3 — Return Flow (single device)", device-custody return.
- `feature/netbox/.../ui/SdProfileScreen.kt` — "सुरक्षा राशि (SD Profile)", security-deposit hub for settlement/exit/top-up/legacy-migration.
- `feature/netbox/.../ui/SdTopUpScreen.kt` — same SD family, standalone top-up.
- `feature/netbox/.../ui/SettlementDetailScreen.kt` — same SD family, settlement-dues detail.
- `feature/pickup/.../screens/ScannerScreen.kt`'s *other* caller, `feature/pickup/PickupFlow.kt` (`PickupStep.SCANNER`) — the pickup-side use of the same `DeviceScannerScreen`/`ScanFailedDialog` composables rowed above for the swap side.
- `feature/pickup/.../screens/SuccessScreen.kt` (`PickupSuccessScreen`) — pickup-flow completion celebration, called only from `PickupFlow.kt`.

Other task families / tools that are not this workflow's complaint→resolution path:
- `feature/home/.../drilldowns/shifting/ShiftingExecutorSheet.kt` — the SHIFTING task family (CSP-initiated connection relocation), a distinct drilldown/state machine from RESTORE; not a customer-reported fault.
- `feature/home/.../ui/debug/SimInfoDebugScreen.kt` — DEBUG-only SIM/call-log diagnostics tool, no task or complaint content.
- `core/common/.../composables/PathshalaScreen.kt` — a WebView wrapper for the Wiom Pathshala training blog; unrelated to service tasks.
- `core/common/.../composables/TaskStateBanner.kt` — a generic presentational banner (severity/icon/title/subtitle all caller-supplied). Used by the in-scope Restore drilldown (`RestoreDrilldownContent.kt`) as well as three out-of-scope drilldowns (Shifting, Pickup, Netbox-recovery — `ShiftingDrilldownContent.kt`, `PickupDrilldownContent.kt`, `NbrecDrilldownContent.kt`); it carries no workflow-specific fact of its own, so it is not rowed separately — its Restore usage is a detail of the Restore Drilldown screen (not itself a candidate here).

## Not read

None — every candidate was opened and placed above.

## Experiment arms and remote config

- `netbox_swap_enabled` (Firebase Remote Config key, cached in `SharedPreferences`, **default
  `false`**) — `core/data/.../featureflags/SwapFeatureFlag.kt:29-30,45`. Gates the RESTORE-task
  overflow item "NetBox बदलना है" that starts the swap flow
  (`TaskDrilldownScreen.kt:497,749-765` via `AppNavGraph.kt:497`). The same flag also gates an
  unrelated kebab item on the Install drilldown (recorded in `address-to-install`'s interface
  file) — one flag, two different task families' menus.
