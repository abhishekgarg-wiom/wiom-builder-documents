# Interfaces — service-task-to-resolution — Technician App (`Technician-App`), set 1

Code paths are relative to `Technician-App/` under the read-only snapshot
`~/Claude/.workflow-context-runs/2026-10-08/src/`. A row is a pointer, not a fact; **Ends as** is left for the author.

**Candidate-generation conflict, for the author:** this candidate set's `DevicePickerSheet`/`ManualEntrySheet` are
also listed, verbatim, in the **netbox-recovery** run's own candidate files
(`netbox-recovery-technician-app-1.md`), alongside the *entire* NetBox-swap screen set
(`NetBoxSwapHostScreen`, Intro, Camera, Error, NotVerified, PhotoConfirm, PhotoEdu, PhysicalSetup, Processing,
ScanSuccess, Success, Verifying, Scanner, Failed, ScanFailModal, SwapReasonSheet, SwapSummaryCard,
SwapTerminalScreen — `netbox-recovery-technician-app-1.md` and `-2.md`). Code says otherwise: the swap flow's
only live entry point is the Restore drilldown's "नेट बॉक्स बदलना है" overflow action
(`TechnicianNavHost.kt:452-453,601-628`; confirmed in this workflow's own companion file,
`_maintainer/interfaces/technician-app-2.md`, row "NetBox swap: scan new device"), and `NetboxDrilldownScreen`
(the NBREC/pickup screen) is never wired with a swap callback (`technician-app-2.md`, "Not this workflow",
`NetboxDrilldownViewModel.kt`). The two sheets below are rowed here, in this workflow's folder, on that basis.

## Rows

### Interface: Technician App — NetBox swap: device picker
- **Reached from:** the 3rd failed scan on the swap flow's scanner screen (`SwapStep.SCAN_NEW`) —
  `NetBoxSwapViewModel.onScanFailed` fetches `repository.getReplacementDevices()` and sets
  `devicePickerVisible = true` (`NetBoxSwapViewModel.kt:171-190`). Rendered as a `ModalBottomSheet` overlay on top
  of the scanner screen, inside `NetBoxSwapHostScreen`'s `SCAN_NEW` branch, only while
  `state.devicePickerVisible` (`NetBoxSwapHostScreen.kt:78-85`). No role gate in this file.
- **Shows, and what decides it:** (`DevicePickerSheet.kt:61-211`) the full-height sheet lists
  `state.availableDevices` (`List<ReplacementDevice>`), fetched once on open from
  `SwapRepository.getReplacementDevices()`. The real implementation calls `api.getInventory(bucket = "WITH_ME",
  limit = 100)` and maps each item to `id = netboxId`, **`label = dto.state`** — the device's raw inventory-state
  code, not a human-written description (`RealSwapRepository.kt:65-76`). A search field (`BasicTextField`)
  narrows the list client-side by a case-insensitive substring match against `id` or `label`
  (`DevicePickerSheet.kt:67-81`); there is no server-side search. Each row shows a checkbox, the device id and
  its label (`DeviceRow`, `:213-249`).
- **Actions: button → handler → call:** tap a device row → toggles selection; only one device can be selected at
  a time (re-tapping the selected row clears it) — purely local state, no call
  (`DevicePickerSheet.kt:161-172,214-218`). "यह नेट बॉक्स चुनें" (`swap.devicePicker.cta`) appears only once a
  device is selected (`AnimatedVisibility`, `:186-196`) → `onDevicePicked(deviceId)` →
  `viewModel.onDevicePickedFromList`: hides the picker and calls `onNewDeviceScanned(deviceId)` directly — a
  picked device is treated exactly like a successful camera scan and advances straight to
  `SwapStep.PHYSICAL_SETUP`, with no photo-proof step before it (`NetBoxSwapViewModel.kt:208-211,268-275`). "ID
  खुद डालें या फोटो लें" (`swap.devicePicker.manualEntry`), always visible below the list → `onManualEntry` →
  `viewModel.openManualEntryFromPicker`: closes this sheet and opens the manual-entry sheet below
  (`NetBoxSwapViewModel.kt:213-218`). Dismissing the sheet (swipe down, tap the scrim, or back — the
  `ModalBottomSheet` default; no `confirmValueChange` override here) → `onDismiss` →
  `viewModel.dismissDevicePicker`: hides the picker and bumps `scanRetryKey` so the scanner screen re-arms for
  another scan attempt (`NetBoxSwapViewModel.kt:200-206`).
- **Defaults and ranges:** the device list is capped at the inventory call's `limit = 100`
  (`RealSwapRepository.kt:67`, a call-site argument, not a sheet-level constant). The sheet is reached only after
  3 failed scans — `MAX_SCAN_ATTEMPTS = 3` (`SwapModels.kt:51`, `code default`; cited again here, already in the
  companion `technician-app-2.md` scanner row).
- **Messages:** `swap.devicePicker.title`, `.subtitle`, `.searchHint`, `.cta`, `.empty`, `.manualEntry`
  (`netbox_swap_labels_hi_en.json:278-301`). None of these state that the system has done anything; they are all
  prompts or a title.
- **Failure and status screens; polling:** an empty filtered list shows `swap.devicePicker.empty` ("कोई नेट
  बॉक्स नहीं मिला" / "No NetBox found") in place of the list (`DevicePickerSheet.kt:151-159`); there is no retry
  or refetch control on the sheet itself — the only way back to a fresh fetch is dismissing it and failing a
  scan again. No polling.
- **Ends as:** action: Technician App: start a Netbox swap

### Interface: Technician App — NetBox swap: manual device-ID entry
- **Reached from:** two paths, both from the swap flow's `SCAN_NEW` step — (1) the device picker's "ID खुद डालें
  या फोटो लें" link, above (`NetBoxSwapViewModel.kt:213-218`); (2) no camera permission on the scanner screen →
  `viewModel.onScannerUnavailable()` opens this sheet directly, bypassing the picker entirely
  (`NetBoxSwapViewModel.kt:258-260`; same scanner screen documented in `technician-app-2.md`). Rendered as a
  `ModalBottomSheet` overlay inside `NetBoxSwapHostScreen`'s `SCAN_NEW` branch while
  `state.manualEntrySheetVisible` (`NetBoxSwapHostScreen.kt:86-91`). No role gate in this file.
- **Shows, and what decides it:** (`ManualEntrySheet.kt:46-116`) a single free-text device-ID field
  (`BasicTextField`, keyboard forced to character capitalization). "कन्फर्म करें" (`swap.manualSheet.cta`) is
  enabled only once the trimmed entry reaches `MIN_DEVICE_ID_LENGTH = 4` characters
  (`ManualEntrySheet.kt:38,51`, `code default`) — no server round-trip validates the id at entry time.
- **Actions: button → handler → call:** "कन्फर्म करें" → `onConfirm(deviceId.trim())` →
  `viewModel.onManualEntryConfirmed(deviceId)`: stores it as `manualDeviceId`, closes the sheet, and advances to
  `SwapStep.PHOTO_EDU` — **not** `PHYSICAL_SETUP` (`NetBoxSwapViewModel.kt:227-233`). A manually-typed device id
  must still pass through the photo-education and photo-capture/confirm steps before
  `onPhotoSubmit()` finally calls `onNewDeviceScanned(manualDeviceId)` and reaches `PHYSICAL_SETUP`
  (`NetBoxSwapViewModel.kt:253-256`) — so a manual entry is proved by a photo where a camera scan or a
  device-picker pick is not. Dismissing the sheet (swipe/scrim/back, no override) → `onDismiss` →
  `viewModel.dismissManualEntrySheet`: hides it and bumps `scanRetryKey` to re-arm the scanner
  (`NetBoxSwapViewModel.kt:220-225`).
- **Defaults and ranges:** minimum device-id length to enable "कन्फर्म करें" = 4 characters
  (`MIN_DEVICE_ID_LENGTH`, `ManualEntrySheet.kt:38`, `code default`).
- **Messages:** `swap.manualSheet.title`, `.placeholder`, `.cta` (`netbox_swap_labels_hi_en.json:302-312`). None
  state that the system has done anything.
- **Failure and status screens; polling:** no validation feedback on this sheet beyond the length-gated CTA; the
  actual device-id check happens later, in the swap flow's gate check (documented as the "blocking error" screen
  in `technician-app-2.md`), not here. No polling.
- **Ends as:** action: Technician App: start a Netbox swap

### Interface: Technician App — Home task feed
- **Reached from:** app start / the `HOME` nav route (`TechnicianNavHost.kt:250-339`); also re-entered (and
  force-refreshed) on returning from a completed NetBox swap, via a `feed_needs_refresh` saved-state flag the
  swap flow sets on exit (`TechnicianNavHost.kt:265-276` — this ties the feed back into this workflow's swap
  step). No role gate in this file.
- **Shows, and what decides it:** (`FeedScreen.kt:62-195`, state from `FeedViewModel.kt`) a `FeedUiState`
  (Loading/Error/Success) drives a spinner, an error line, or the list. `observeCache()` renders whatever
  `TaskFeedRepository.observeTasks()` (a Room `TaskDao` flow) already has, while `refreshOnOpen()` calls
  `homeApi.getFeed()` in parallel and upserts the result (`FeedViewModel.kt:87-111`, `TaskFeedRepository.kt:24-39`).
  Each card (`TaskCard.kt:50-228`) is a `TaskDetail` whose **card-level fields are all server strings**, mapped
  straight through `TaskFeedRepository`'s DTO→entity→domain conversion with no further decoding
  (`TaskFeedRepository.kt:49-91`): `typeIconName`/`typeLabelKey` (resolved via `WiomLabels.get`, icon chosen by a
  fixed string switch — `home`/`healing`,`build`/`router`/`bolt`/`warning`/`shifting`,`swap` —
  `TaskCard.kt:87-95`), `accentType` (`default`/`warning`/`negative` → a border/background colour,
  `TaskCard.kt:55-61`), and `thresholdState` (`"URGENT"`/`"OVERDUE"` strings, anything else → `NORMAL`,
  `TaskFeedRepository.kt:77-81`) → text/background colour (`TaskCard.kt:149-153`). For this workflow specifically,
  a `RESTORE`-family task's type label resolves to `task_type_restore` = "सर्विस"/"Service"
  (`technician_labels_hi_en.json:62`). `reasonDisplayTemplate` is one composed string the client only
  substitutes into (`{name}` from `executorName`, `{time}`/`{remaining}` from `deadlineAt` via `WiomTimestamp`) —
  never split into separate fields (`TaskCard.kt:166-207`). Cards are de-duplicated client-side by
  `authorityEntityId` with a comment citing a specific Crashlytics issue of duplicate ids from the server
  (`FeedScreen.kt:160-170`).
- **Actions: button → handler → call:** tap a card body → `onTaskClick(task)`; for `task.taskFamily == "RESTORE"`
  this navigates to the Service ticket drilldown row documented in `technician-app-2.md`
  (`TechnicianNavHost.kt:319-324`; other families route to their own drilldowns, out of scope here). Pull to
  refresh → `viewModel.onPullToRefresh()` → `repository.refreshFromSource()`, tracked as `Events.FEED_REFRESHED`
  (`FeedViewModel.kt:159-170`). Drawer (hamburger icon) → wallet / bank-setup / language / logout / debug items
  (`FeedScreen.kt:197-265`) — none of these are service-task actions. A push/FPN event for a `RESTORE` task
  (`event.taskFamily == "RESTORE"`) auto-navigates straight to the Service ticket drilldown and shows an overlay
  CTA for the same (`FeedViewModel.kt:113-157`); the FPN payload's own parsing/notification plumbing is in
  `TechnicianFirebaseMessagingService.kt`, not opened here (not a candidate in this set). A CleverTap deep-link
  with `page_name = RESTORE_TASK_DRILLDOWN` and an `execution_id` does the same (`FeedViewModel.kt:185-238`,
  `CtPageName.kt:19-36`); a missing `execution_id` logs a warning and stays on Home.
- **Defaults and ranges:** none hardcoded for the `RESTORE` family on this screen; all type/accent/threshold
  values are server-sent strings.
- **Messages:** `feed.empty` ("कोई काम नहीं है"/"No tasks assigned", `technician_labels_hi_en.json:14`);
  drawer: `auth.title`, `wallet.title`, `profile.bank`, `profile.language`, `profile.logout`
  (`technician_labels_hi_en.json:2,16,21-23`) — `auth.title` is **also** defined in
  `auth_labels_hi_en.json:2` (not a candidate in this set); `WiomLabels.init()` merges every `*_hi_en.json` file
  in asset-listing order with last-write-wins and no explicit sort
  (`core/common/.../labels/WiomLabels.kt:44-61`), so which file's copy actually renders is not fixed by this
  code. Card reason/issue copy for this workflow's own task family lives in `home_labels_hi_en.json`
  (`reason.delegated*`, `issue.SERVICE_ISSUE`, …) and `technician_labels_hi_en.json` (`task_type_restore`); none
  of the feed's own strings assert a completed system action — that is in the drilldown screens, not here.
- **Failure and status screens; polling:** `FeedUiState.Error` shows the raw exception message as plain body
  text, no retry button (`FeedScreen.kt:139-150`); the only way to retry is pull-to-refresh once the list is
  non-empty, or leaving and re-entering Home. No periodic polling — refresh happens on open, on pull, on an FPN
  event, and on the `feed_needs_refresh`/`ack_task_id` saved-state signals above.
- **Ends as:** action: Technician App: open the restore task

## Not this workflow

- `restore_labels_v1.0_hi_en.json` — the Restore drilldown's own label file; its backing screen
  (`RestoreDrilldownScreen.kt`) is not a candidate in this file. It's covered in the companion
  `_maintainer/interfaces/technician-app-2.md`, whose Restore-drilldown row cites different label files for the
  same screen's messages (`restore.*` keys) without naming this specific file by path — not opened fully here to
  avoid rowing a screen that isn't mine; flagged for the author to confirm which file backs which `restore.*`
  key.
- `netbox_recovery_labels_hi_en.json` — backs the NBREC (NetBox-recovery pickup-task) screens: `nbrec.*`,
  `netbox.review.*`, `netbox.camera.*` keys match `NbrecOcrScanScreen.kt`, `NetboxCameraScreen.kt`,
  `NetboxReviewScreen.kt`, `NbrecManualPhotoPrimerScreen.kt` (all below). That flow is a device pickup from a
  *departed/churning* connection, the subject of the separate **netbox-recovery** workflow folder — confirmed by
  that folder's own `01-actions.md` ("Technician App: scan the Netbox" / "send photos") describing the identical
  action sequence, and by `netbox-recovery-technician-app-2.md`'s candidate list independently naming these same
  files.
- `AadhaarCaptureScreen.kt` (S06/S07), `ArrivalConfirmScreen.kt` (S04b) — confirmed by call-site search
  (`AadhaarCaptureScreen(`, `ArrivalConfirmScreen(`) to be called only from
  `feature/installation/.../navigation/InstallationNavGraph.kt` — the INSTALL wizard (workflow
  `address-to-install`), not this workflow. No "swap"/"restore"/"escalat" text appears in either file; they were
  listed here only by same-module proximity to real candidates.
- `DevicePhotoScreens.kt` (`NetboxCameraScreen`/`NetboxReviewScreen`/other functions in
  `feature/installation/.../ui/screens/`) — a **same-named but different** `NetboxCameraScreen`/`NetboxReviewScreen`
  pair from the ones in `feature/home/.../netbox/` (different package: `com.wiom.technician.feature.installation`
  vs `com.wiom.technician.feature.home.netbox`). This file is the INSTALL wizard's S17-S25 NetBox/3-pin/wiring
  placement-photo triplets, called only from `InstallationNavGraph.kt`. Its one "swap" hit is a code comment
  ("swaps the timer for the checkbox row", `:353`), not NetBox-swap.
- `IspAccountMethodSheet.kt`, `IspFormScreen.kt`, `IspRechargeAudioScreen.kt` — called only from
  `InstallationNavGraph.kt`/`CustomerDetailsScreen.kt` (the INSTALL wizard). `IspFormScreen.kt`'s one "swap" hit
  is a comment about swapping PPPoE entry methods (`:475`), unrelated to NetBox swap.
- `DrilldownSection.kt`, `DrilldownTopBar.kt` — shared, content-free composables (an accordion-style section
  header and a top app bar), not themselves a screen. `DrilldownSection`'s one "ticket" hit is a code-review
  comment ("to match the CSP ticket", `:39`), an engineering ticket, not a customer complaint ticket. Both are
  used by screens across several workflows (install, restore, netbox-pickup, shifting); their content is already
  captured wherever each real screen is rowed (the Restore drilldown row, `technician-app-2.md`, already covers
  what `DrilldownTopBar`/`DrilldownSection` render inside it).
- `NbrecOcrScanScreen.kt` (S11 — OCR device scan), `NbrecManualPhotoPrimerScreen.kt` (S12 — manual-photo primer),
  `NetboxCameraScreen.kt` and `NetboxReviewScreen.kt` (both in `feature/home/.../netbox/`, front/back pickup
  photo capture + review), `NetboxDrilldownRepository.kt` (`getTaskDetail`/`ackAttention`/`acknowledge`/
  `reportUnable` for `taskFamily = "NETBOX_PICKUP"`) — all back the NBREC pickup-task drilldown
  (`NetboxDrilldownScreen.kt`, not itself a candidate here), the subject of the **netbox-recovery** workflow
  folder. `NetboxDrilldownRepository.kt`'s one "ticket" hit is a doc-comment cross-reference to an SC section
  number, not a service ticket.

## Not read

None of the above required a partial read; every candidate was opened in full (plus, for the two rowed sheets,
`NetBoxSwapViewModel.kt`, `SwapModels.kt`, `NetBoxSwapHostScreen.kt`, `RealSwapRepository.kt`,
`SwapRepository.kt`, and `TechnicianNavHost.kt` for "Reached from"; for the feed row, `FeedViewModel.kt`,
`TaskCard.kt`, `TaskFeedRepository.kt`, `TaskDetail.kt`, `CtPageName.kt`, `FpnEvent.kt`, and `TechnicianNavHost.kt`'s
`HOME` composable).

## Experiment arms and remote config

- `netbox_swap_enabled` (Firebase Remote Config, default **`false`**, SharedPreferences `wiom_swap_flag`) —
  `SwapFeatureFlag`/`RcSwapFeatureFlag`, `core/network/.../featureflags/SwapFeatureFlag.kt:28-29,45`, bound via
  `SwapFeatureFlagModule.kt:11-16`. Gates the swap entry point entirely (the Restore drilldown's overflow item;
  see `technician-app-2.md`), so with it off neither sheet above is reachable. Already noted in the companion
  `technician-app-2.md`'s "Experiment arms" section — restated here since both flag files are literal candidates
  in this set too.
- `ivr_enable` (Firebase Remote Config, default **`true`**, SharedPreferences `wiom_ivr`) — declared **twice**,
  verbatim (same interface name, same prefs key, same RC key), in two different packages:
  `core/network/.../ivr/IvrFeatureFlag.kt:28-29,45` and `feature/installation/.../ivr/IvrFeatureFlag.kt:28-29,45`.
  Neither file in this candidate set shows which one any given screen's injected `IvrService` resolves to. Not
  read by the two sheets rowed here; relevant to this workflow via the Restore drilldown's call button
  (documented in `technician-app-2.md`).

Rows written: 3 (device picker, manual device-ID entry, home task feed). Candidates placed under "Not this
workflow": 11 (2 duplicate `IvrFeatureFlag` files + `SwapFeatureFlag`/`SwapFeatureFlagModule` moved to
"Experiment arms" instead, not counted here; 1 install-wizard pair, 1 install-wizard file with 9 functions, 3
install-wizard ISP screens, 2 shared content-free composables, 5 NBREC/netbox-recovery files, 1 label file). 1
label file (`restore_labels_v1.0_hi_en.json`) flagged for the author rather than placed in either list, since its
backing screen isn't a candidate here. No candidate was left unread.
