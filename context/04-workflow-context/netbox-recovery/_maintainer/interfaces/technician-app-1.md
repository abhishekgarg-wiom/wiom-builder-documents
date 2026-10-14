# Interfaces — netbox-recovery — Technician App, part 1 (feature flags, label files, Swap-module screens)

Candidates from `inventory/parts/netbox-recovery-technician-app-1.md`. Code paths are relative to
`Technician-App/` under the snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`. Every candidate in
this file turned out to belong to a different feature (the NetBox Swap flow, a fault-driven device
replacement started from a RESTORE ticket) or to be a shared/generic or dead asset — none is a
netbox-recovery (pickup after plan lapse, return, or exit; custody/loss; carry fee; security-deposit
refund) screen. No rows are written.

## Rows

None. See "Not this workflow" below for every candidate and why.

## Not this workflow

- **`feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapIntroScreen.kt`,
  `NetBoxSwapBridgeScreen.kt`, `NetBoxSwapCameraScreen.kt`, `NetBoxSwapErrorScreen.kt`,
  `NetBoxSwapHostScreen.kt`, `NetBoxSwapNotVerifiedScreen.kt`, `NetBoxSwapPhotoConfirmScreen.kt`,
  `NetBoxSwapPhotoEduScreen.kt`, `DevicePickerSheet.kt`, `ManualEntrySheet.kt`** — all part of the
  **NetBox Swap** flow, confirmed from `NetBoxSwapViewModel.kt:17-27` ("Drives the NetBox Swap flow:
  INTRO → SCAN_NEW → gate check → confirm physical → VERIFYING (poll S4) → SUCCESS / NOT_VERIFIED /
  FAILED") and the switchboard `NetBoxSwapHostScreen.kt:44-166`, which routes every `SwapStep` to these
  same files. This flow replaces a **faulty** Net Box with a new one during diagnosis — it carries an
  old/new device id pair, a fault reason, and a gate check (`checkGate`,
  `NetBoxSwapViewModel.kt:292-318`) — not a pickup after plan lapse, return or exit. It is entered only
  from the **Service (Restore) ticket's** drilldown overflow menu: `RestoreDrilldownScreen.kt:149-159`
  ("3-dot overflow menu shown on every SERVICE (RESTORE) ticket's top bar. Its single item starts the
  NetBox swap flow") calling `onSwapNetBox`, gated by `RestoreDrilldownViewModel.kt:64`
  (`isSwapEnabled`). Every label key these ten screens read is `swap.*`
  (`app/src/main/assets/netbox_swap_labels_hi_en.json`, confirmed by `grep` across all ten files —
  only two keys outside that prefix: `device.action.swapBox` and `overflow.moreOptions`, both also
  Swap-flow UI text). None reads any `nbrec.*` key.
- **`core/common/src/main/java/com/wiom/technician/core/common/composables/DrilldownSection.kt`,
  `DrilldownTopBar.kt`** — generic, business-logic-free shared composables (a bordered top bar with a
  back arrow; a titled, dividered section). `grep` across the repo shows them used by the install,
  shifting and restore drilldown screens and by the **real** netbox-recovery drilldown
  (`NetboxDrilldownScreen.kt`, `NetboxReviewScreen.kt` — outside this candidate set, covered under
  `technician-app-2`) — but **not** by any of the ten Swap-flow files above, despite being grouped with
  them here. They carry no netbox-recovery-specific content themselves.
- **`core/network/.../ivr/IvrFeatureFlag.kt`** (two byte-identical copies, one in
  `core/network/src/main/java/com/wiom/technician/core/network/ivr/`, one in
  `feature/installation/src/main/java/com/wiom/technician/feature/installation/ivr/`) — a Firebase
  Remote Config-backed flag (`isIvrOn`, default `true`, `IvrFeatureFlag.kt:28-29`) consumed only by each
  module's own `IvrService` (`core/network/.../ivr/IvrService.kt:21,101`;
  `feature/installation/.../ivr/IvrService.kt:35,126`) for masked-call/IVR gating on installation and
  general calling — unrelated to Net Box pickup or return.
- **`core/network/.../featureflags/SwapFeatureFlag.kt`, `SwapFeatureFlagModule.kt`** — Remote
  Config-backed flag `isSwapEnabled` (**code default `false`**, `SwapFeatureFlag.kt:28-29`; a live
  remote value is out of scope here). `grep` shows its only consumer is
  `RestoreDrilldownViewModel.kt:64` / `RestoreDrilldownScreen.kt:157`, gating the Swap-flow entry point
  on the Service (Restore) ticket described above — not a netbox-recovery screen.
- **`app/src/main/assets/netbox_swap_labels_hi_en.json`** — backs the ten Swap-flow screens above
  (confirmed by key lookup), not netbox-recovery.
- **`app/src/main/assets/netbox_recovery_labels_hi_en.json`** (`nbrec.*`, 90+ keys: pickup banners,
  drilldown, camera/review, OCR-style scan, "report unable to recover", carry-fee-adjacent reward
  copy) — this **is** the netbox-recovery label file, but every key it defines backs screens outside
  this candidate set: `drilldown.title.netbox_pickup` is read at `NetboxDrilldownScreen.kt:183`, and the
  `nbrec.*` keys back `NbrecOcrScanScreen.kt` / `NetboxCameraScreen.kt` / `NetboxReviewScreen.kt`
  (confirmed by `grep`) — all covered under `netbox-recovery-technician-app-2.md`, not here.
- **`app/src/main/assets/technician_labels_hi_en.json`** — its `netbox.*` keys (pickup/camera/review
  copy, a second, parallel label set to `nbrec.*`) are read by the same three screens
  (`NbrecOcrScanScreen.kt`, `NetboxReviewScreen.kt`, `NetboxCameraScreen.kt` — confirmed by `grep`),
  also covered under `technician-app-2`. Its `restore.*`/`fault.*`/`diagnose.*` keys belong to the
  Service (Restore) ticket / Swap-flow diagnosis step, not netbox-recovery.
- **`app/src/main/assets/home_labels_hi_en.json`** — contains netbox-shaped keys
  (`drilldown.title.netbox`, `menu.netbox`, `batch.netbox.pickup.title`, `batch.netbox_pickup.title`,
  `batch.netbox.return.title`, `batch.netbox_return.title`, `reason.NETBOX_PICKUP_OVERDUE`,
  `reason.NETBOX_RETURN_OVERDUE`, `task.type.netbox`, `task.type.netbox_pickup`,
  `task.type.netbox_return`), but a repo-wide `grep` for every one of these exact keys (plain and as
  `WiomLabels.get(...)` calls) finds **zero** call sites — they are unused/dead in this app. (The home
  feed's actual netbox-pickup card title comes from `netbox_recovery_labels_hi_en.json`'s
  `drilldown.title.netbox_pickup`, read only by `NetboxDrilldownScreen.kt`, not by a home-feed card
  file in this candidate set.)
- **`app/src/main/assets/pickup_labels_v1.0_hi_en.json`** (`pickup.*`, 77 keys — pickup banner, "Do you
  have the Net Box?", scan, front/back photo, "what happened") — a repo-wide `grep` for
  `WiomLabels.*("pickup.` finds **zero** call sites. This is a dead/superseded label set: the same
  concepts (pickup banner, scan, front/back photo, "unable to recover") are the ones actually wired up
  under the `nbrec.*` keys in `netbox_recovery_labels_hi_en.json`.
- **`app/src/main/assets/wallet_labels_v1.2_hi_en.json`** — carries netbox-recovery-shaped ledger/deposit
  entries (`ledger.type.CARRY_FEE`, `ledger.detail.netbox`, `deposit.type.DEVICE_RETURN_CREDIT`,
  `deposit.type.LOSS_RECOVERY`, `deposit.restriction.info` "Deposit is NetBox collateral only — cannot
  be withdrawn. Returns when NetBox is returned."), but a repo-wide `grep` for every one of these keys
  finds **zero** call sites. The Technician's own wallet screen that does exist
  (`feature/wallet/.../WalletHomeScreen.kt`) only reads generic `wallet.*`/`ledger.filter.*` keys
  (balance, Credit/Debit filter chips, `ledger.filter.credit`/`debit` at
  `WalletHomeScreen.kt:140-153,334`) and renders each transaction's type as a raw server-supplied
  `tx.remarkType` string (`WalletHomeScreen.kt:358-369`), never through a per-type label key — so no
  interface shows these carry-fee/device-return/loss-recovery distinctions by label lookup.
- **`app/src/main/assets/netbox_labels_v1.2_hi_en.json`** (`device.state.*`, `order.state.*`,
  `device.carryFee.*`, `device.costBlock.title` "Carry fee", `device.outcome.carryFee/damageClaim/
  lossRecovery/writeOff/returnCredit`, `device.action.acceptReturn` "Take back NetBox",
  `device.action.reportCondition`, `device.action.requestNew`, `return.*`, `condition.*`, `request.*`,
  `inventory.*` — CSP-side device-custody/order/return/carry-fee vocabulary) — a repo-wide `grep` for
  every one of these keys finds **zero** call sites anywhere in `Technician-App`. Entirely unused in
  this app; reads as a device-custody label set for a different surface (bundled here but not wired to
  any screen).

## Not read

None — every candidate file was opened in full, and each screen's immediate caller
(`NetBoxSwapHostScreen.kt`, `RestoreDrilldownScreen.kt`/`RestoreDrilldownViewModel.kt`,
`IvrService.kt` ×2) was opened to confirm where it is reached from and what gates it.

## Experiment arms and remote config

None that decide a netbox-recovery screen — no row in this file reached one. For completeness:
`SwapFeatureFlag.isSwapEnabled` (Firebase Remote Config key `netbox_swap_enabled`, **code default
`false`**, `SwapFeatureFlag.kt:29,44-45`) gates only the Swap-flow entry point on the Service (Restore)
ticket's overflow menu, not a netbox-recovery interface. `IvrFeatureFlag.isIvrOn` (Remote Config key
`ivr_enable`, code default `true`) gates only IVR/masked-calling, also not netbox-recovery.
