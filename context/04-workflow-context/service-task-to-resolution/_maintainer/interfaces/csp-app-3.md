# Interface reading: csp-app-3 (service-task-to-resolution)

Source: candidates list at
`/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/inventory/parts/service-task-to-resolution-csp-app-3.md`
(31 rows — `ExecutorAssignedScreen` through `OtpScreen`). Code read from
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`. Paths below are file basenames;
all are under that snapshot root (module paths given once in "Not this workflow").

## Rows

### Interface: CSP app — Home feed, Incident block card
- **Reached from:** not navigated to — rendered inline as one row of the merged Home feed list for any
  entry the server sends as an "incident" (`FeedOrder.kt:67,74` → `FeedEntry.Incident`), between task and
  batch cards (`HomeScreen.kt:654-659`); the same card renders read-only inside the Archive list for an
  identical entry type (`ArchiveScreen.kt:163-166`). `IncidentBlockData` is the wire shape for `SC §1.1
  IncidentBlock — GAP G-13 (always [] today)` (`IncidentBlockData.kt:4`, `HomeApiService.kt:916,1123`): no
  backend path observed in this snapshot ever populates the `incidents` array, so no instance of this card
  renders in production today.
- **Shows, and what decides it:** title from the server's `titleKey`, resolved via `WiomLabels.get`
  (`IncidentBlockCard.kt:86`); a second line formats `incident.affected` with the server's `affectedCount`
  and appends " · " plus `WiomLabels.get("issue." + primaryClass.uppercase())`, where `primaryClass` is a
  server field documented as one of `SERVICE_ISSUE | INSTALLATION_DEFECT | SYSTEM_ANOMALY | REQUEST`
  (`IncidentBlockCard.kt:97-104`, `IncidentBlockData.kt:11`). `cta.details` is always the CTA label — the
  field default and the only value ever sent (`IncidentBlockData.kt:12`, `HomeApiService.kt:1133`).
  `readOnly=true` (Archive) hides the whole CTA/chevron row (`IncidentBlockCard.kt:52,110-128`).
- **Actions: button → handler → call:** the CTA row + chevron (hidden when `readOnly`) → `onCtaClick`
  (incident) → in Home, `HomeViewModel.trackCiOpened(incident.incidentKey)`
  (`HomeScreen.kt:657-659`, `HomeViewModel.kt:3811-3819`) — an analytics call only
  (`Events.CI_OPENED`, tagged `EventProps.MODULE = Module.NBREC` even though this card is not a NBREC
  surface); no navigation call follows it, so despite the code comment "always DRILLDOWN_REQUIRED"
  (`IncidentBlockCard.kt:108`, `HomeApiService.kt:1133`) tapping the card's CTA opens no drilldown. In
  Archive, `onCtaClick` is not supplied at all (`ArchiveScreen.kt:163-166`), so the row is inert there too.
- **Defaults and ranges:** none; `sortIndex` (`IncidentBlockData.kt:16`) only places the card among tasks
  and batches in the server's queue order (`FeedOrder.kt`).
- **Messages:** `incident.affected` "{n} connections affected" (`home_labels_hi_en.json:874-877`);
  `cta.details` "View details" (`:714-717`); `issue.SERVICE_ISSUE` "Service issue" (`:30-33`);
  `issue.INSTALLATION_DEFECT` "Installation defect" (`:34-37`). No `issue.SYSTEM_ANOMALY` or
  `issue.REQUEST` entry exists anywhere in the label set, so for those two `primaryClass` values the
  second line's class half resolves through `WiomLabels.get`'s missing-key path
  (`WiomLabels.kt:119-128,244-249`): `"[issue.SYSTEM_ANOMALY]"` in a debug build, or the release fallback
  `"—"` in a release build — `isNotEmpty()` is true either way (`IncidentBlockCard.kt:98-101`), so the
  fallback marker is shown, not suppressed. Mock payloads in this snapshot use `titleKey` values
  (`incident.network_outage`, `incident.service_disruption`, `incident.resolved` —
  `feed__full_load.json:442`, `feed__with_incidents.json:70,77`) that likewise have no label entry; a repo
  comment at `maestro/flows/home/home_feed_with_incidents_mock.yaml:14` notes this directly.
- **Failure and status screens; polling:** none on the card itself — it has no loading or error state; it
  simply never appears while the feed's `incidents` array stays empty (GAP G-13, above).
- **Ends as:** not design-level: the server never fills the incident list, so the card never renders and its tap only logs analytics; the built grouping is a precedent in step 2 §5 and a line in CSP app: open the restore task

### Interface: CSP app — NetBox swap, Manual ID entry sheet
- **Reached from:** nothing today — unreachable in the live flow. The swap host screen
  (`NetBoxSwapHostScreen.kt`) reads `state.manualEntrySheetVisible` only to fold it into `hasOverlay`
  (`:67-69`), which is passed to the scanner as `showingDialog` (`:70-74`); it never calls the
  `ManualEntrySheet` composable. The real fallback the host renders after
  `MAX_SCAN_ATTEMPTS` (= 3, `SwapModels.kt:48`) failed scans is `DevicePickerSheet`, a searchable list of
  replacement NetBoxes (`NetBoxSwapHostScreen.kt:89-99`), not manual ID entry.
  `manualEntrySheetVisible` can still be set `true` by two ViewModel functions:
  `openManualEntryFromPicker()` (`NetBoxSwapViewModel.kt:243-248`), which is itself never called from
  anywhere in this snapshot (repo-wide search), and `onScannerUnavailable()`
  (`NetBoxSwapViewModel.kt:286-288`), which **is** reachable — it fires when the on-device ML Kit
  barcode/OCR module fails to become ready (`ScannerScreen.kt:181-189`), at which point the scanner stops
  its camera preview (`cameraActive = false`) and the host's `hasOverlay`/`showingDialog` flips true, which
  hides the scanner screen's own bottom-sheet footer (`ScannerScreen.kt:420-421,660-661`). Since
  `ManualEntrySheet` is never mounted, this path leaves the CSP on a blank scanner screen with no camera
  preview, no footer CTA, and no way to type a device ID by hand.
- **Shows, and what decides it:** (as coded, were it ever shown) a sheet title, a free-text field, and a
  Confirm button; no server data — purely local UI state (`ManualEntrySheet.kt:48-121`).
- **Actions: button → handler → call:** text field, auto-capitalised, Done IME action
  (`ManualEntrySheet.kt:76-84`); Confirm → `onConfirm(deviceId.trim())`, enabled only once the trimmed
  entry reaches `MIN_DEVICE_ID_LENGTH` (`ManualEntrySheet.kt:39,54,110-116`) — wired (if the sheet were
  mounted) to `NetBoxSwapViewModel.onManualEntryConfirmed`, which advances the flow to `PHOTO_EDU`
  (`NetBoxSwapViewModel.kt:254-260`, `SwapModels.kt:27-29`). The sheet has no close icon; `onDismissRequest`
  (outside-tap / back) is the only dismiss, wired to `dismissManualEntrySheet()`
  (`ManualEntrySheet.kt:56-61`, `NetBoxSwapViewModel.kt:250-252`).
- **Defaults and ranges:** `MIN_DEVICE_ID_LENGTH = 4` characters minimum before Confirm enables
  (`ManualEntrySheet.kt:39,54`).
- **Messages:** `swap.manualSheet.title` "NetBox isn't scanning" (`netbox_swap_labels_hi_en.json:362-365`);
  `swap.manualSheet.placeholder` "Enter NetBox ID" (`:366-369`); `swap.manualSheet.cta` "Confirm"
  (`:370-373`). All three keys resolve fine; the sheet's non-appearance is a wiring gap, not a missing-label
  one.
- **Failure and status screens; polling:** none on the sheet itself; the dead end it leaves behind (no
  camera, no sheet, no visible way forward) is described under "Reached from" above.
- **Ends as:** action: CSP app: start a Netbox swap

## Not this workflow

All in `wiom-csp-app/feature/<module>/src/main/java/com/wiom/csp/feature/<module>/...` unless noted.

- `ExecutorAssignedScreen` (`home/ui/drilldowns/install/ExecutorAssignedScreen.kt`) — dead code: imported
  by `TaskDrilldownScreen.kt:83` but never called; `maestro/flows/installation/install_assign_executor_mock.yaml:72`
  and `docs/CHANGELOG_2026-04-27.md:12` record it as removed 2026-04-27. Was install-task assignment ack,
  not restore.
- `ExecutorAssignmentSheet` (`home/ui/drilldowns/install/ExecutorAssignmentSheet.kt`) — both live call
  sites are for `taskFamily == "INSTALL"` (`HomeScreen.kt:1248`, `TaskDrilldownScreen.kt:1272`) and for
  `NETBOX_PICKUP` (`TaskDrilldownScreen.kt:1414`, titled `nbrec.executor.title`). RESTORE tasks use a
  different component, `RestoreExecutorSheet` (`TaskDrilldownScreen.kt:1395`), not this one.
- `ExitInitiateScreen`, `ExitStatusScreen` (`home/ui/`) — the CSP's own voluntary exit from the Wiom
  partnership (`csp-exit-journey` / `platform-initiated-exit`, hand-off row in `00-core.md` §8), offboarding
  states S1-S6; not a customer service task.
- `ExitReasonSheet` (`home/ui/drilldowns/install/ExitReasonSheet.kt`) — "Decline / Install-Failure Reason
  Sheet", wired to `exitSheetVisible`/`cancellationReasons` for declining an INSTALL task
  (`TaskDrilldownScreen.kt:1318-1348`); address-to-install's domain, not restore.
- `ExitSettlementScreen` (`netbox/ui/ExitSettlementScreen.kt`) — "F11 · W8 — Exit Settlement", the CSP's
  security-deposit reconciliation on leaving the partnership; same `csp-exit-journey` hand-off as above.
- `F1OpportunityCard` (`home/ui/strip/drilldowns/F1OpportunityCard.kt`) — capacity/zone-exposure
  opportunity card (allocation), routes to NetBox GrowthIntent; demand-allocation territory.
- `FpvStatusScreen`, `FpvUnderReviewScreen` (`home/ui/`) — Enforcement OS integrity/FPV contest surfaces;
  a different owner-ruled acronym (FPV) and a different workflow (CSP integrity review).
- `GrowthIntentScreen` (`netbox/ui/GrowthIntentScreen.kt`) — "F1 · W2 — Growth Capacity Intent", CSP
  requesting more connections/NetBoxes; `netbox-stock-order`, not swap-for-restore.
- `HelpScreens` (`pickup/screens/HelpScreens.kt`) — `pickup.legacy.help.*` scan-fail / sticker-photo help
  for NetBox pickup (NBREC); `netbox-recovery` folder's territory per `00-core.md` §8 ("Shared").
- `InventoryScreen` (`netbox/ui/InventoryScreen.kt`) — "Surface 1b — Inventory", all-NetBox lifecycle
  listing; custody/inventory management, not swap-for-restore.
- `IspAccountMethodSheet`, `IspFormScreen`, `IspRechargeAudioScreen`
  (`installation/ui/screens/*.kt`) — install-wizard steps S11/S15/S16 (ISP account creation, PPPoE/Static
  IP/DHCP config, recharge brief) during a new INSTALL task; address-to-install's domain.
- `LedgerExportScreen` (`wallet/ui/LedgerExportScreen.kt`) — old wallet transaction history export; wallet
  feature, unrelated to service-task resolution.
- `LogoutConfirmDialog` (`home/ui/LogoutConfirmDialog.kt`) — generic app-wide logout confirmation, not
  specific to any workflow.
- `LossFeedScreen` (`netbox/ui/LossFeedScreen.kt`) — "F2 + F9 · W3/W4/W12", custody-loss/non-recovery/late-
  recovery dispute cards; NetBox custody loss tracking, not swap-for-restore.
- `MissingNetBoxScreen` (`netbox/ui/MissingNetBoxScreen.kt`) — "गुम हुए नेटबॉक्स" lost/about-to-be-marked
  cohort list; custody-loss tracking over time, not a service-task-triggered swap.
- `NbrecGroupCard` (`home/ui/feed/NbrecGroupCard.kt`), `NbrecListScreen` (`home/ui/NbrecListScreen.kt`) —
  home-feed grouping and list for `NETBOX_PICKUP` tasks; `netbox-recovery` folder's territory.
- `NetBoxConfirmSheet` (`home/ui/drilldowns/install/NetBoxConfirmSheet.kt`) — "NetBox-held interstitial"
  shown when declining an INSTALL task for `DEVICE_UNAVAILABLE` while holding NetBoxes; install decline,
  not restore/swap.
- `NetBoxHomeScreen` (`netbox/ui/NetBoxHomeScreen.kt`) — "Surface 1 — NetBox Home", the general custody/
  order/inventory hub; not specific to a service-task-triggered swap.
- `NetBoxStateBanner` (`netbox/ui/NetBoxStateBanner.kt`) — per-device custody-lifecycle status banner
  (IDLE/CUSTODIED/DEPLOYED/LOST/…) shown on the generic device drilldown; custody lifecycle, not the
  swap-for-restore flow.
- `NotServiceableSheet` (`home/ui/drilldowns/shifting/NotServiceableSheet.kt`) — "Not Serviceable" reason
  sheet on the Shifting drilldown (BR-07); `shifting-flow` is listed as a *separate*, Shared workflow in
  `00-core.md` §8, outside this folder's covered slugs.
- `OnboardingSdPromptScreen`, `OnboardingSdSuccessScreen` (`netbox/ui/*.kt`) — "F10 · W1", the CSP's
  one-time ₹20,000 partnership security-deposit onboarding right after `CSP_REGISTERED`; CSP onboarding,
  not restore.
- `OrderDetailScreen` (`netbox/ui/OrderDetailScreen.kt`) — "Surface 8", NetBox device order/shipment
  tracking; `netbox-stock-order` territory.
- `OtpScreen` (`pickup/screens/OtpScreen.kt`, composable `OtpVerificationScreen`) — `pickup.legacy.otp.*`
  OTP verification for a NetBox pickup; `netbox-recovery` territory.

## Not read

(none — all 31 candidates were opened in full, plus their call sites.)

## Experiment arms and remote config

None found. Neither row above is chosen between by an experiment arm or remote-config value: the Incident
block card's absence is a backend data gap (GAP G-13, no array ever populated), and the Manual ID entry
sheet's absence is a UI wiring gap (the composable is never invoked), not a flag-gated choice.
