# Interface reading: csp-app-2 (service-task-to-resolution)

Source: `wiom-csp-app` candidates list at
`/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/inventory/parts/service-task-to-resolution-csp-app-2.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`.

## Rows

### Interface: CSP app — NetBox swap: pick a replacement NetBox
- **Reached from:** the swap flow is a top-level route, `AppRoutes.NETBOX_SWAP_FLOW`
  (`netbox_swap_flow/{taskId}?oldDeviceId={oldDeviceId}`, `core/common/.../AppRoutes.kt:108-110`),
  opened from the RESTORE task drilldown's `onNavigateToSwap(taskId, oldDeviceId)`
  (`app/.../AppNavGraph.kt:493-494`), gated by `swapEnabled = homeViewModel.isSwapEnabled &&
  liveTask.taskFamily == "RESTORE"` (`AppNavGraph.kt:497`) — i.e. only a RESTORE service ticket, and
  only when the remote-config flag is on (see "Experiment arms" below). Inside the swap flow,
  `NetBoxSwapHostScreen` renders `DevicePickerSheet` as a full-height bottom-sheet overlay on top
  of the new-device scanner screen while `state.devicePickerVisible == true`
  (`feature/netbox/.../swap/NetBoxSwapHostScreen.kt:89-99`). That flag is set only after the CSP's
  new-device scan fails for the 3rd time (`MAX_SCAN_ATTEMPTS = 3`,
  `feature/netbox/.../swap/SwapModels.kt:48`; checked in
  `feature/netbox/.../swap/NetBoxSwapViewModel.kt:156-167`). No separate role gating beyond being
  the CSP already inside this RESTORE ticket's swap flow.
- **Shows, and what decides it:** title `swap.devicePicker.title` ("Select a replacement NetBox")
  and subtitle `swap.devicePicker.subtitle` ("Scan failed — pick a replacement NetBox from the
  list below") (`DevicePickerSheet.kt:120-131`). A search field for the NetBox id
  (`:137-180`, hint `swap.devicePicker.searchHint`). A list of `ReplacementDevice(id, label)` rows
  (`:192-200`, row composable `:260-296`) — `id` is the NetBox id and `label` is in fact the
  device's **state** string, not a friendly name: the mapper sets
  `ReplacementDevice(id = dto.netboxId, label = dto.state)`
  (`feature/netbox/.../swap/RealSwapRepository.kt:83-84`). The list and pagination cursor come from
  `state.availableDevices` / `state.hasMoreDevices` / `state.isLoadingMoreDevices`, all populated
  by the swap ViewModel from the search response (`NetBoxSwapHostScreen.kt:91,94-95`). An empty
  result (no match, or a failed request — see "Failure" below) shows `swap.devicePicker.empty`
  ("No NetBox found", `DevicePickerSheet.kt:224-235`).
- **Actions: button → handler → call:** Typing in the search field → `onSearchQueryChanged` →
  `NetBoxSwapViewModel.onDeviceSearchQueryChanged` (`DevicePickerSheet.kt:73,137-139`) → debounced
  300 ms (`SEARCH_DEBOUNCE_MS = 300L`, `NetBoxSwapViewModel.kt:685`, subscribed at `:76-78`) →
  `executeDeviceSearch` (`:218-236`) → `repository.searchReplacementDevices(query, cursor=null)` →
  `GET /netbox/devices/search?bucket=WITH_ME&limit=20&netboxId={query}`
  (`RealSwapRepository.kt:70-89`; contract documented at
  `feature/netbox/.../swap/SwapRepository.kt:38-47`). Scrolling within 3 rows of the list end →
  `onLoadMore` → `loadMoreDevices` (`DevicePickerSheet.kt:85-100`; `NetBoxSwapViewModel.kt:199-216`)
  → same search endpoint with the stored cursor, appending results. Tapping a row toggles local
  selection only — no network call (`DevicePickerSheet.kt:192-199`, `selectedDeviceId = if
  (isSelected) null else device.id`). The bottom CTA `swap.devicePicker.cta` ("Select this NetBox")
  is hidden until a device is selected (`AnimatedVisibility`, `:241-255`); tapping it calls
  `onDevicePicked(selectedDeviceId)` → `NetBoxSwapViewModel.onDevicePickedFromList` (`:238-241`),
  which hides the sheet and advances the swap flow straight to `SwapStep.PHYSICAL_SETUP` with
  `newDeviceId = deviceId` — no confirmation step and no network call at this point; the actual
  swap gate-check (S1) fires later, from `PHYSICAL_SETUP`. The sheet's own
  `onDismissRequest`/system back → `onDismiss` → `dismissDevicePicker` (`:183-192`), which hides the
  sheet and clears the search query, device list and cursor; it does **not** end the swap or reset
  the scan-attempt counter, so a 4th failed scan re-opens the same picker (`:160` re-checks `n >=
  MAX_SCAN_ATTEMPTS`, already true).
- **Defaults and ranges:** picker opens on the 3rd failed scan (`MAX_SCAN_ATTEMPTS = 3`,
  `SwapModels.kt:48`). Search debounce 300 ms (`NetBoxSwapViewModel.kt:685`). Page size 20, filtered
  to the partner's own `bucket=WITH_ME` inventory (`RealSwapRepository.kt:76-77`). Query defaults to
  empty (unfiltered first page) when the picker first opens (`NetBoxSwapViewModel.kt:169`).
  Keyboard capitalises input characters, matching NetBox id formatting (`DevicePickerSheet.kt:143`).
- **Messages:** `swap.devicePicker.title`: "Select a replacement NetBox"
  (`app/src/main/assets/netbox_swap_labels_hi_en.json:338-341`); `swap.devicePicker.subtitle`:
  "Scan failed — pick a replacement NetBox from the list below" (`:342-345`);
  `swap.devicePicker.searchHint`: "Search by NetBox ID" (`:346-349`); `swap.devicePicker.cta`:
  "Select this NetBox" (`:350-353`); `swap.devicePicker.empty`: "No NetBox found" (`:354-357`). None
  of these state that the system has done or will do anything — they only describe the picker
  itself. (The label file also defines `swap.devicePicker.manualEntry`: "Enter ID manually",
  `:358-361` — not referenced anywhere in `DevicePickerSheet.kt`, so this screen never shows it.)
- **Failure and status screens; polling:** there is no dedicated error state in this sheet. Both
  the initial search (on open) and every later search/page call the same repository method, and on
  failure the ViewModel swallows the error and substitutes an empty page —
  `.getOrElse { ReplacementDevicePage(emptyList(), null, false) }`
  (`NetBoxSwapViewModel.kt:163-164, 205-208, 227-228`) — so a network failure renders identically to
  a genuine zero-result search: the plain `swap.devicePicker.empty` message, with no retry
  affordance and nothing telling the CSP the request actually failed. Paging shows a small
  `CircularProgressIndicator` at the list's end while `isLoadingMore` is true
  (`DevicePickerSheet.kt:207-221`); there is no auto-refresh/polling — each search or page is a
  single one-shot call triggered by a keystroke or a scroll event.
- **Ends as:** action: CSP app: start a Netbox swap

## Not this workflow
- `BookingCancelConfirmSheet.kt` (`feature/home/.../drilldowns/install/`) — install-booking
  cancellation sheet (bonus warning + reason picker); part of the address-to-install workflow, not
  a service ticket.
- `CarryFeeDetailScreen.kt` (`feature/netbox/.../ui/`) — netbox "carry fee" (idle-device daily
  charge) cohort screen; custody/liability money, not a service ticket.
- `ChipDrilldownSheet.kt` (`core/common/.../composables/`) — generic full-screen shell shared by
  the connections/earnings/quality/exposure chip drilldowns (`:22-33`); none of those four is this
  workflow, and the component itself fetches nothing and owns no screen identity of its own.
- `CiDetailScreen.kt` (`feature/home/.../ui/`) — Capability Intervention detail screen (CSP
  performance support plan, `ci.*` strings, voluntary-exit link); belongs to a CSP-performance
  workflow, not a customer complaint/service ticket.
- `CohortListScreen.kt` (`feature/netbox/.../ui/`) — shared list surface for the "गुम हुए
  नेटबॉक्स" (lost) and "नेटबॉक्स पिकअप" (pickup-failed) cohorts (`:45-56`); both are
  custody/liability money tracking, not this workflow's swap.
- `ConditionReportScreen.kt` (`feature/netbox/.../ui/`) — "Surface 5" condition report
  (Damaged/Lost) on a recovered custody device (`:44-47`); custody liability, not a service ticket.
- `ConditionScreen.kt` (`feature/pickup/.../screens/`) — part of `pickup_flow/{ticketId}`, which is
  the ported `DevicePickupFlow` for `NETBOX_RETURN` tasks (netbox pickup after churn/no-recharge,
  `app/.../AppNavGraph.kt:1120-1138`, `feature/home/.../HomeScreen.kt:1047-1051`,
  `feature/home/.../ConnectionsDrilldown.kt:549-553`) — a Recharge→Exit workflow, not a customer
  complaint/service ticket.
- `CoverageAssistSheet.kt` (`feature/home/.../drilldowns/install/`) — install-booking coverage/exit
  assist sheet; address-to-install, not this workflow.
- `CustodyConfirmSheet.kt`, `CustodyHostScreen.kt`, `CustodyOutcomeScreen.kt`,
  `CustodySuccessScreen.kt` (`feature/netbox/.../ui/custody/`) — the "Confirm Device Custody" flow
  (scan a device the CSP physically holds to confirm custody/reverse a prior charge), reached from
  the NetBox Home scan icon (`NetBoxRoutes.kt:93-95`), not from a service ticket.
- `CustomerCancelledConfirmSheet.kt`, `CustomerUnreachableConfirmSheet.kt`,
  `DeclineConfirmedScreen.kt` (`feature/home/.../drilldowns/install/`) — install-booking
  decline/cancel confirmation sheets; address-to-install, not this workflow.
- `DeactivateBankSheet.kt`, `DepositDetailScreen.kt`, `DepositHistoryScreen.kt`,
  `DepositTxnDetailScreen.kt` (`feature/wallet/.../ui/`) — wallet/security-deposit screens; no
  connection to a service ticket.
- `DeductionBreakdownScreen.kt` (`feature/netbox/.../ui/`) — wallet deduction breakdown for lost
  netboxes / pickup-failed security deposit (`:70-90`); custody/exit money, not this workflow.
- `DeliveryConfirmScreen.kt`, `DeliveryConfirmedScreen.kt` (`feature/netbox/.../ui/`) — confirming
  receipt of a dispatched netbox **order** from the warehouse; device-ordering, not a service
  ticket.
- `DevicePhotoScreens.kt` (`feature/installation/.../ui/screens/`) — "Step Group 7" placement
  photos (NetBox/3-pin/wiring) inside `installation_graph/{taskId}/...`
  (`feature/installation/.../InstallationNavGraph.kt:74-88,409-412`), used only for fresh
  installs (`onStartInstallation`, `app/.../AppNavGraph.kt:438-441`) — address-to-install, not a
  RESTORE/swap task.
- `DisputeFormScreen.kt`, `DisputePendingScreen.kt` (`feature/netbox/.../ui/`) — "F8 · W10" dispute
  flow for a custody liability deduction (`DisputeFormScreen.kt:54-61`); custody money, not a
  service ticket.
- `DrilldownBlock.kt`, `DrilldownCard.kt`, `DrilldownSection.kt`
  (`core/common/.../composables/`) — generic shared layout primitives (card/section/expandable
  block) used across several drilldowns; not screens in their own right and not specific to this
  workflow.
- `EarningsDrilldown.kt` (`feature/home/.../strip/drilldowns/`) — CSP earnings/compensation
  drilldown; compensation workflow, not this one.
- `EducationSheet.kt` (`core/common/.../composables/`) — generic informational bottom-sheet
  primitive; not a screen of this workflow.

## Not read
None — every candidate in the inventory was opened in full, along with its view model, repository
and navigation call sites where needed to decide "Shows"/"Actions" for the one row above.

## Experiment arms and remote config
- `netbox_swap_enabled` — Firebase Remote Config boolean, cached in `SharedPreferences`
  (`core/data/.../featureflags/SwapFeatureFlag.kt:29-30,43-46`), `code default` **false** (the
  cached-pref default before any RC fetch succeeds, `:30`). Exposed as
  `HomeViewModel.isSwapEnabled` (`feature/home/.../HomeViewModel.kt:188`) and combined with
  `taskFamily == "RESTORE"` to gate the swap entry point (`AppNavGraph.kt:497`). This is the single
  switch that decides whether a RESTORE ticket can ever reach `DevicePickerSheet` at all — with it
  off, the swap flow (and this sheet) is unreachable for every case.
