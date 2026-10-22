# Interface reading: csp-app-1 (service-task-to-resolution)

Source: `wiom-csp-app` candidates list at
`/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/inventory/parts/service-task-to-resolution-csp-app-1.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`.

## Rows

### Interface: CSP app — Home, Archive ("work older than 7 days")
- **Reached from:** the foot-of-feed `ArchiveEntryRow` on Home, below every live card
  (`HomeScreen.kt:663-676`, label `archive.cta`) → `AppRoutes.ARCHIVE`
  (`AppNavGraph.kt:658-677`). No role gating beyond being logged in.
- **Shows, and what decides it:** every one of the three feed card types (task, batch,
  incident — any `taskFamily`, including RESTORE) that has aged out of the inline feed window,
  from `GET /home/v2/archive` (`HomeApiService.kt:57-61`, `CachingTaskRepository.kt:1233-1255`).
  Age-based, not close-based: a still-live stale card (kept its count, dot, accent) renders next
  to a greyed terminal one, decided purely by `is_terminal` on the ordinary `TaskCard`
  (`ArchiveScreen.kt:52-61,154-170`). Server-ordered; the client never re-sorts across pages
  (`ArchiveScreen.kt:60`, comment "INV-H-01").
- **Actions: button → handler → call:** row tap → `onCardClick` → `homeViewModel.onCardBodyClick(task,
  entrySource="archive")` (`AppNavGraph.kt:677`) — opens the same drilldown route the live feed
  uses. Batch card tap → `onBatchClick`, routed by `taskFamily` (RECHARGE branch shown;
  `AppNavGraph.kt:678-684`). "और देखें"/`archive.loadMore` button or auto-scroll-to-tail → `onLoadMore`
  → `loadMoreArchive(trigger)` → `GET /home/v2/archive?cursor=...` (`HomeViewModel.kt:5401-5406,5411`).
- **Defaults and ranges:** none — first page has no cursor; re-opening the screen does not refetch
  if a page is already cached (`HomeViewModel.kt:5390-5395`, re-entrant guard).
- **Messages:** `archive.title` "Older work" (`home_labels_hi_en.json:826-829`);
  `archive.cta` "See work older than 7 days" (`:822-825`); `archive.empty` "No older work"
  (`:834-837`); `archive.error` "Couldn't load older work" (`:838-841`); `archive.retry` "Try again"
  (`:842-845`); `archive.loadMore` "See more" (`:830-833`).
- **Failure and status screens; polling:** first-page spinner only while `isLoading && entries
  empty` (`ArchiveScreen.kt:124-129`); a page that fails mid-scroll keeps already-loaded rows and
  shows a retry row rather than clearing the list (`ArchiveScreen.kt:201-222`,
  `HomeViewModel.kt:5445-5450`). No client polling. The archive is deliberately not cached
  (`CachingTaskRepository.kt:1229-1231`). A code comment records the gateway does not yet read the
  `cursor`/`limit` query params — today it always answers one full page with `has_more=false`
  (`HomeApiService.kt:53-56`).
- **Ends as:** action: CSP app: see older work

### Interface: CSP app — Home, Banner Tasks screen ("the cards behind a counting banner")
- **Reached from:** tapping a counting banner (on Home or inside the All Banners sheet) whose
  `opensTaskList` is true (`deepLink == null && executionCandidateIds.isNotEmpty()`,
  `BannerData.kt:29-30`) → `onBannerOpen` returns `BannerDestination.TaskList` →
  `AppRoutes.bannerTasks(banner.id)` (`HomeScreen.kt:131-147`, `AppNavGraph.kt:596-601`).
- **Shows, and what decides it:** the feed cards named by the banner's
  `execution_candidate_ids`, resolved out of the feed already in memory
  (`HomeViewModel.kt:6185-6230`, `bannerTaskList`). Only `TAS_BATCH_LARGE` is family-scoped (to
  RECHARGE, `BANNER_FAMILY_SCOPE = mapOf("TAS_BATCH_LARGE" to "RECHARGE")`,
  `HomeViewModel.kt:5263`); the other TAS counting banners seen in code
  (`TAS_OVERDUE_EXISTS`, `TAS_HIGH_UNSEEN`, cited in the file's own doc comment,
  `BannerTasksScreen.kt:37`) carry no family restriction, so an overdue/unseen RESTORE task can
  appear in this list — no restore-specific logic exists in this screen; it reuses the plain
  `TaskCard` for whatever family resolves (`BannerTasksScreen.kt:30-32,104-113`).
  `missingCount` is every id that resolved to no card in the feed or in batch members
  (`HomeViewModel.kt:6185-6230`).
- **Actions: button → handler → call:** card tap → `onCardClick` → `onCardBodyClick(task,
  entrySource="banner_tasks")` (`AppNavGraph.kt:626-628`) — same drilldown route as the feed. No
  other controls on this screen.
- **Defaults and ranges:** none.
- **Messages:** title is the banner's own `textOverride`/`title` text, not a fixed label
  (`BannerTasksScreen.kt:74`); `banner.tasks.missing` "{n} more not showing right now"
  (`home_labels_hi_en.json:250-253`) shown only when `missingCount > 0`
  (`BannerTasksScreen.kt:116-132`).
- **Failure and status screens; polling:** none — list is a view over the feed state already
  held; it is recomputed whenever the home feed refreshes underneath it
  (`AppNavGraph.kt:603-606`). An empty resolved list draws nothing, not an empty-state message
  (`BannerTasksScreen.kt:99-104`, by design per its own doc comment).
- **Ends as:** action: CSP app: open the restore task

### Interface: CSP app — Home, All Banners sheet / Banner Detail sheet
- **Reached from:** All Banners sheet — the "+N more" tap on the Home runtime-banner slot or the
  assurance-strip banner row → `onBannerMoreTap` → `showAllBannersSheet=true`
  (`HomeScreen.kt:1170-1185`, `HomeViewModel.kt:6149-6152`). Banner Detail sheet — a banner whose
  deep-link action resolves to `OPEN_DETAIL` (routing not in this candidate set; sheet itself at
  `HomeScreen.kt:1160-1166`).
- **Shows, and what decides it:** All Banners — every current banner (`runtimeBanner` plus
  `uiState.allBanners`, `HomeScreen.kt:123-126`), each row's icon from `banner.severity`
  (WARNING/INFO/CRITICAL, server-owned) and its trailing control from `banner.isCritical`
  (priority tier ≤3 → chevron if it has a destination, else a dismiss "✕";
  `BannerSheets.kt:166-249`, `BannerData.kt:33-42`). Banner Detail — the tapped banner's own
  `textOverride`/`title` and `subtitle` verbatim (`BannerSheets.kt:77-89`). No restore- or
  escalation-specific banner type is hard-coded anywhere in this file or in
  `HomeViewModel.runtimeBannerFor`/`BANNER_FAMILY_SCOPE` — the only named `eventTypeId`s in code
  are `OFFLINE_BANNER`, a stale-data case, and the three `TAS_*` counting banners above
  (`HomeViewModel.kt:1254-1264,5263`); whether the server ever sends a RESTORE/escalation banner
  through this generic channel is not settled by this file.
- **Actions: button → handler → call:** row tap (critical banner with a destination) →
  `onBannerClick` → closes the sheet, then `openBanner` → `onBannerTap` (analytics) → if
  `opensTaskList`, `onBannerOpen` routes to the recharge flow or `bannerTasks(id)`
  (`HomeScreen.kt:131-147,1174-1180`). Dismiss "✕" (non-critical banner only) →
  `onDismissBanner`/`onDismissBannerFromSheet` — sheet stays open after a dismiss
  (`BannerSheets.kt:240-247`, comment at `HomeScreen.kt:1181-1184`). Both sheets are standard
  `ModalBottomSheet`s with default `onDismissRequest` (backdrop/back dismiss, no guard).
- **Defaults and ranges:** none.
- **Messages:** `banner.all_banners_title` "All notices" (`home_labels_hi_en.json:254-257`);
  `banner.dismiss` "Dismiss" (`:246-249`, used as the dismiss icon's content description).
- **Failure and status screens; polling:** none — sheets render whatever banner state Home
  already holds.
- **Ends as:** not design-level: a generic banner channel; no restore or escalation banner is coded, and its counting banners lead to the card list rowed as an entry to opening the restore task

## Not this workflow
- `AadhaarCaptureScreen.kt` — install wizard step S06/S07 (Aadhaar front/back capture during
  install); no restore/swap/escalation content (`AadhaarCaptureScreen.kt:70-88`).
- `ArrivalConfirmScreen.kt` — install wizard step S04b (3-pin plug reminder + "reached home?"
  dialogs before the install visit); install-only (`ArrivalConfirmScreen.kt:55-74`).
- `AssuranceDebugScreen.kt` — a `BuildConfig.DEBUG` scenario picker for Connections/Quality/
  Earnings/exposure/capacity-expansion (F1) states; no restore, escalation, swap or NBREC scenario
  among its chip lists (`AssuranceDebugScreen.kt:62-259`).
- `AutoConfirmedDialog.kt` — "Inventory State case 3" acknowledgement for a NetBox lot that was
  auto-confirmed during an install because the CSP used a device from it without manually
  confirming the lot; asset-custody/inventory, not a restore-triggered swap
  (`AutoConfirmedDialog.kt:29-36`).
- `AddBankFlowScreen.kt`, `AddFundsFlowScreen.kt`, `BankAccountScreen.kt` — wallet bank-account
  onboarding and wallet top-up (to fund a NetBox *order*, i.e. device purchase, not a
  fault-triggered swap); no restore/escalation/swap/ticket/diagnos seeds found
  (`AddFundsFlowScreen.kt:62,178-186` is the only NetBox mention, in the context of funding a
  device order).
- `AcceptReturnScreen.kt` — "Surface 7, Accept Customer Return (no ticket)": CSP picks any
  currently-*deployed* device the customer physically returned, from `getDeployedDevices()`
  (`NetBoxViewModel.kt:1145-1156`), with no family/swap/restore linkage; routes to a
  `NETBOX_PICKUP` drilldown only if the picked device already carries a `pickupTicketId`
  (`AcceptReturnScreen.kt:278-298`).
- `BatchSelectScreen.kt` — "Surface 4, Batch Selection": bulk return of ≥3 deployed devices with
  no ticket context; general asset-custody bulk return, not swap/restore-specific
  (`BatchSelectScreen.kt:72-88`).
- `BonusGatesSheet.kt` — the धाँसू-नेटवर्क-बोनस (bonus) explanation sheet showing the
  service-status and network-health gates behind bonus eligibility, served by `bonus.gates`;
  Compensation/Quality OS territory, not the service-task record itself
  (`BonusGatesSheet.kt:36-57`).
- `CallLogFeatureFlag.kt` — remote-config gate (`csp_call_log_permission`, default `false`) for
  whether the call-log permission dialog is ever shown; governs call-log sync, unrelated to
  masked/IVR calling or any restore/swap action (`CallLogFeatureFlag.kt:15-32`).
- `ExitFeatureFlag.kt`, `ExitFeatureFlagModule.kt` — remote-config gate (`isExitEnabled`, default
  `false`) for the CSP-exit/FPV flow; a different workflow (`ExitFeatureFlag.kt:12,29`).
- `BannerData.kt` — not a screen; the model backing the two Banner rows above (`BannerSheets.kt`,
  `BannerTasksScreen.kt`). No conclusion drawn beyond what those rows state.
- `docs/features/restore-flow/restore_labels_v1.0_hi_en.json`,
  `docs/features/assurance-strip/assurance_strip_labels_v1.0_hi_en.json`,
  `docs/features/home-shell/home_labels_hi_en.json` — doc-tree copies. `WiomLabels.init` loads
  every `*_hi_en.json` only from `context.assets.list("")`, i.e. the packaged
  `app/src/main/assets/` tree (`WiomLabels.kt:46-62`); these `docs/features/` copies are not app
  assets and are never loaded. Every key cited in the rows above is quoted from the real
  `app/src/main/assets/home_labels_hi_en.json`.

## Not read
- `netbox_swap_labels_hi_en.json` (`app/src/main/assets/`, 119 keys, e.g.
  `device.action.swapBox`, `swap.intro.*`, `swap.reason.sheetTitle`) — real netbox-swap
  vocabulary, but no screen in this candidate batch reads it; the swap flow itself
  (`AppRoutes.netboxSwapFlow`, wired from `TaskDrilldownScreen.kt:226-231,750-762,1209-1210`,
  outside this candidate set) is presumably covered elsewhere.
- `restore_labels_v1.0_hi_en.json` (`app/src/main/assets/`, 172 keys, e.g.
  `restore.banner.respond_now.*`, `restore.past_issues.*`, `restore.fix_by`) — real restore
  vocabulary (`RestoreDrilldownContent.kt`'s own `RestoreStateBanner`, lines 641-694 of that file,
  is the confirmed reader, per a grep cross-check); that file is not in this candidate batch.
- `netbox_recovery_labels_hi_en.json` (`app/src/main/assets/`, 158 keys, e.g.
  `nbrec.banner.pending_pickup.*`, `nbrec.banner.dns_self.*`, `nbrec.banner.in_progress.*`) — NBREC
  (netbox recovery) vocabulary; no screen reading it is in this candidate batch.
- `pickup_labels_v1.0_hi_en.json` (`app/src/main/assets/`, 146 keys, e.g. `pickup.banner.*`,
  `pickup.drilldown.title`, `pickup.cta.resolve`) — pickup-ticket vocabulary; no screen reading it
  is in this candidate batch, and whether its "pickup" is this workflow's netbox-pickup or a
  separate pickup-ticket workflow is not settled here.
- `install_labels_v1.4_hi_en.json` (`app/src/main/assets/`, 337 keys, e.g.
  `drilldown.briefing_question`, `contact.call_action`, `contact.ivr_code_hint`) — some keys read
  generically ("drilldown"/"contact") rather than install-specific; whether any are shared with the
  restore drilldown is not settled by this candidate batch, since the drilldown screen itself
  isn't in it.
- `netbox_labels_v1.2_hi_en.json` (`app/src/main/assets/`, 800 keys, e.g. `device.state.custodied`,
  `device.state.deployed`, `device.state.retrievalPending`) — general device-state vocabulary
  shared across custody/swap/pickup flows; no screen reading it is in this candidate batch.
- `assurance_strip_labels_v1.0_hi_en.json` (`app/src/main/assets/`, 668 keys, e.g.
  `connections.pending_recharge`, `connections.pickup_pending`,
  `connections.subtitle.status.*`) — Home's connections-chip vocabulary; no screen reading it is
  in this candidate batch.
- All seven files above are flat key→{hi,en} maps (confirmed via key count only); not read
  top-to-bottom since no screen in this batch cites a specific key from them.

## Experiment arms and remote config
- `netbox_swap_enabled` (Firebase Remote Config via `SwapFeatureFlag`/`RcSwapFeatureFlag`, cache
  key `KEY_SWAP_ENABLE`, **code default `false`**, `SwapFeatureFlag.kt:29-30,45`). Read as
  `HomeViewModel.isSwapEnabled` (`HomeViewModel.kt:188`) and combined with
  `liveTask.taskFamily == "RESTORE"` to compute `swapEnabled` passed into the task drilldown
  (`AppNavGraph.kt:497`); that flag is what shows or hides the "Swap NetBox" action on a RESTORE
  task's drilldown (consuming code at `TaskDrilldownScreen.kt:226-231,750-762,1209-1210`, outside
  this candidate set, confirmed only by this cross-reference).
- `ivr_enable` (Firebase Remote Config via `IvrFeatureFlag`/`RcIvrFeatureFlag`, cache key
  `KEY_IVR_ENABLE`, **code default `true`**, `IvrFeatureFlag.kt:29-30,45`). Read by
  `IvrService.isIvrEnabled`/`ivrPinFor` (`IvrService.kt:35,203-208`), which documents `ticketType`
  as `INSTALL | RESTORE | NBREC` — i.e. it gates the masked-call/IVR-PIN path for RESTORE and
  NBREC cases in this workflow, not only install. When off, `ivrPinFor` fails and (per
  `IvrService.kt:166-168`) the app is meant to fall back to `customerMobileFor` (direct mobile
  number) instead of a masked call.
- No restore/escalation/swap-specific experiment arm or remote-config flag beyond the two above
  was found among this batch's candidates; `CallLogFeatureFlag`/`ExitFeatureFlag` gate unrelated
  features (see "Not this workflow").
