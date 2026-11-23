# Interface inventory: netbox-recovery, csp-app-1

Snapshot: `~/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app`. Candidates from
`inventory/parts/netbox-recovery-csp-app-1.md`. All labels load from `app/src/main/assets/*_hi_en.json`,
merged by `WiomLabels.init` (`core/common/src/main/java/com/wiom/csp/core/common/labels/WiomLabels.kt:43-62`)
into one flat key→value map (every `*_hi_en.json` file found in `context.assets.list("")`), so a key's
"home" file is not load-bearing for which screen can use it.

## Rows

### Interface: CSP app — Connections drilldown (closing-connection pickup row)
- **Reached from:** Home feed's "Connections" chip opens a bottom sheet
  (`feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt:715-756`). No role gating seen.
- **Shows, and what decides it:** Groups by `ConnectionGroup.name` (`status.active/paused/pending_install/pending_deactivation`);
  `status.deactivated` is hidden unconditionally (`ConnectionsDrilldown.kt:178`). In the `status.pending_deactivation`
  group, a row shows the "नेट-बॉक्स पिकअप" CTA only when `row.taskId != null` (`ConnectionsDrilldown.kt:412-418`);
  otherwise the row renders with `onClick = {}` (not navigable, comment at line 422).
- **Actions: button → handler → call:** Tapping a pending-deactivation row with a task id →
  `onPickupTicketClick(row)` → `HomeScreen.kt:739-745` → `viewModel.onPickupConnectionClick(row)`
  (`HomeViewModel.kt:3181-3209`): calls `nbrecRepository.getCandidateByConnection(row.id)`
  (`GET /nbrec/candidates/by-connection/{id}`, per comment at `ConnectionsDrilldown.kt:550-551` and
  `HomeScreen.kt:741-743`); on a candidate id, emits `_pickupNav` → `AppRoutes.taskDrilldown(candidateId,
  "NETBOX_RETURN", state)` (state defaults to `"PENDING_PICKUP"` if the response's state is blank,
  `HomeViewModel.kt:3189`); else falls back to matching a feed task by `taskId`/`connectionId`; else
  emits an overlay toast "इस कनेक्शन के लिए पिकअप टिकट नहीं मिला" (`HomeViewModel.kt:3207`, not a
  label-file string — a literal in code).
- **Defaults and ranges:** None device/money-specific on this sheet itself.
- **Messages:** `chip.connections.label`, `connections.subtitle.status.pending_deactivation`,
  `connections.pickup_pending` (`ConnectionsDrilldown.kt:309-313,585`), `empty.no_connections`,
  `connections.summary.total`. Key text not resolved in this pass (not in this candidate's label
  files); see `_maintainer/sources.md` follow-up.
- **Failure and status screens; polling:** No candidate/task found → toast only, sheet stays open
  (`HomeViewModel.kt:3205-3208`); no retry button, no polling.
- **Ends as:** action: CSP app: open the Connections list

### Interface: CSP app — NetBox batch return ("Surface 4 — Batch Selection")
- **Reached from:** `NetBoxHomeScreen`/`NetBoxHomeV2Screen` "Batch Return" CTA → `NetBoxRoutes.BATCH_SELECT`
  (`NetBoxHomeScreen.kt:150`, `NetBoxHomeV2Screen.kt:1410`); also reached when a task's family is
  `"NETBOX_RETURN"` from `AppNavGraph.kt:689` (`navController.navigate(AppRoutes.NETBOX_BATCH_SELECT)`).
  File: `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/BatchSelectScreen.kt`.
- **Shows, and what decides it:** List of `batchState.availableDevices` = the CSP's own actionable
  devices filtered to `"RETURN" in it.allowedActions` (`NetBoxViewModel.kt:1052-1055`, server-declared
  per device). Each row shows device id, a state badge, and a daily carry-fee line only when
  `dailyRate != null && != "0"` (`BatchSelectScreen.kt:178-184`).
- **Actions: button → handler → call:** Checkbox toggles `viewModel.toggleBatchSelection(deviceId)`
  (`NetBoxViewModel.kt:1320-1328`). "चुने हुए नेटबॉक्स वापस करें" enabled only once
  `selectedCount >= MIN_BATCH_SIZE` (hardcoded `3`, `BatchSelectScreen.kt:72,88`, `code default` — no
  server override seen) → opens a confirm bottom sheet → "व्योम को वापस भेजें" →
  `viewModel.executeBatchReturn()` (`NetBoxViewModel.kt:1332-1365`) → `repository.executeBatchReturn`
  → `api.batchReturn` (`RealNetBoxRepository.kt:359-382`, dedicated batch endpoint, comment notes it
  replaced a per-device loop, `APP-BUG-NB-01`). Partial-failure toast offers "फिर कोशिश करें" →
  `viewModel.retryBatchSubset(failedIds)` (`BatchSelectScreen.kt:202-207`, `NetBoxViewModel.kt:1385-1407`).
  `ModalBottomSheet` is `skipPartiallyExpanded = true`; its `onDismissRequest` resets batch state.
- **Defaults and ranges:** Minimum batch size 3 (`code default`, in-code constant
  `BatchSelectScreen.kt:72`, not server-sent).
- **Messages:** `return.batch.selectTitle` ("Select to return", `netbox_labels_v1.2_hi_en.json:322`),
  `return.batch.minRequired` ("Select at least 3", `:1002`), `device.action.batchReturn` (`:330`),
  `device.batch.selected` (`:334`), `device.carryFee.daily` (`:78`), `return.batch.confirm.subtitle`
  (`:994`), `return.batch.success.detail` — "Pickup will be completed in 3 days" (`:998`, states what
  will happen), `return.success.done` (`:290`), `return.action.send` (`:990`),
  `return.batch.sectionSent`/`sectionFailed` (`:1006,1010`), `return.batch.partial.stats` (`:1014`),
  `return.batch.partial.toastRetry` (`:1018`), `return.retry` (`:286`), `return.result.failure` (`:302`),
  `return.result.success` (`:298`), `return.batch.success`/`partialSuccess` (`:310,314`).
- **Failure and status screens; polling:** All-fail → `WiomToast` type Error with retry calling
  `onConfirm` again (`BatchSelectScreen.kt:313-324`); the failure message key the ViewModel sets on a
  thrown exception is the literal `"return.batch.error"` (`NetBoxViewModel.kt:1372,1405`), which has
  **no entry in any label asset file read** — `WiomLabels.get` on a missing key returns `[key]` in
  debug / `"—"` in release per `WiomLabels.kt:14-17`. No polling.
- **Ends as:** not design-level: no live entry: the Netbox home's batch-return button is commented out, the older home screen has no caller, and TAS never sends the task family whose group card opens it; a single return is CSP app: return this Netbox

### Interface: CSP app — Report device condition ("Surface 5 — Condition Report")
- **Reached from:** Device Detail screen's `"REPORT_CONDITION"` server-declared action (label
  `device.action.reportCondition` or `device.action.markLost` for a lost-netbox entry point,
  `DeviceDetailScreen.kt:850-881`, `MarkLostEntry.kt:6`) → `NetBoxRoutes.conditionReport(deviceId)`
  (`NetBoxRoutes.kt:105`) → `ConditionReportScreen.kt`.
- **Shows, and what decides it:** Device id; two fixed options "खराब है"/DAMAGED, "गुम हो गया"/LOST
  (`ConditionReportScreen.kt:134-146`, comment "2 options only, Decision 28").
- **Actions: button → handler → call:** Tap an option → `viewModel.selectCondition(...)`
  (local state only). "पुष्टि करें" (enabled once a condition is picked) →
  `viewModel.submitConditionReport()` (`NetBoxViewModel.kt:1420-1449`) → `repository.submitConditionReport`.
  On success, applies a local state transition (`Any → DAMAGED` or `Any → LOST`, newActions =
  `["REVERT_CONDITION"]` for LOST only, `NetBoxViewModel.kt:1433-1449`) and tracks
  `Events.CONDITION_REPORT_SUBMITTED`. Back button calls `viewModel.resetConditionState()`.
- **Defaults and ranges:** None (binary choice; no amount/date entry on this screen).
- **Messages:** `condition.title` ("Report condition", `netbox_labels_v1.2_hi_en.json:338`),
  `condition.damaged`/`condition.lost` (`:342,346`), `condition.confirm.template` (`:350`, states the
  choice being made — "{device} marked {condition}"), `device.action.confirm` (`:694`),
  `condition.result.success` (`:354`, states what happened — shown for 1.5s then auto pops back,
  `ConditionReportScreen.kt:111-115`).
- **Failure and status screens; polling:** On `submitConditionReport` failure, `actionResult` is set to
  `Failure(e.message ?: "condition.error")` (`NetBoxViewModel.kt:1458`), but the screen's `when` only
  branches on `InProgress`/`Success` (`ConditionReportScreen.kt:89-116`) — a `Failure` state falls into
  the `else` branch, i.e. **the form simply redraws with no error shown at all**; `"condition.error"`
  has no entry in the label files read. No retry affordance, no polling.
- **Ends as:** action: CSP app: mark as lost

### Interface: CSP app — Confirm Device Custody: scan
- **Reached from:** NetBox Home V2's custody CTA and Device Detail screen both navigate to
  `NetBoxRoutes.CUSTODY_SCAN` (`NetBoxHomeV2Screen.kt:1437`, `DeviceDetailScreen.kt:180,402`) →
  `CustodyHostScreen` → `CustodyScanScreen` (`feature/netbox/.../custody/CustodyScanScreen.kt`).
- **Shows, and what decides it:** Live camera viewfinder with a dotted reticle; a status pill shows
  hint / "resolving" / error text depending on `isScanning`/`isResolving`/`outcome`
  (`CustodyScanScreen.kt:286-298`). `outcome` (`CustodyScanOutcome.Retry` or `.Exhausted`, with
  `attemptsRemaining`/`attemptsAllowed`) is **entirely server-decided** — the app "never derives this"
  (doc comment, `:105-109`); scanning itself uses `CustodyScanAnalyzer`, a different analyzer from the
  NBREC/Swap scanners because it must resolve an *unknown* device id (`:96-98`).
- **Actions: button → handler → call:** "start scan" (or, after a `Retry` verdict, the same CTA) sets
  `isScanning = true` and (on retry) calls `onRetry()` first (`:335-348`); a label read triggers
  `onFrameRead(deviceId, scanPhoto)` which the host wires to the ViewModel to resolve the device.
  Read window is a 5s local timeout (`READ_WINDOW_MS = 5_000L`, `code default`, `:518`) after which
  `onAttemptTimedOut()` fires. On `Exhausted`, the only CTA is "custody.exhausted.supportCta" →
  `onContactSupport`. Close (✕) → `onClose`.
- **Defaults and ranges:** Read window 5000 ms (`code default`, local camera-loop timeout, not attempt
  policy, comment `:513-517`). Attempt budget (how many scans allowed) is **server policy, no app
  default** (comment `:358-363`).
- **Messages:** `custody.scanner.hint`, `custody.scanner.resolving`, `custody.scanError.title`,
  `custody.exhausted.scanNote` (format with `{max}` = `outcome.attemptsAllowed`, `:311-316`),
  `custody.exhausted.supportCta`, `custody.scanner.startCta`. A server-sent `errorLabelKey` renders via
  `serverLabel(key, "custody.error.generic")` (`:294-298`, `CustodyDisplay.kt:78-82`) — falls back to
  the generic key only if the server key fails to resolve, so a gateway can send an error string newer
  than this build without the app crashing.
- **Failure and status screens; polling:** `Exhausted` is terminal — only "contact support" shown,
  whatever the camera is doing (`:322-328`). No polling; a dead read reports once via
  `onAttemptTimedOut`.
- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody: confirm sheet
- **Reached from:** Rendered on the Device Detail route itself (not the scan route) once
  `CustodyViewModel.uiState` is `CustodyUiState.Confirm` (`NetBoxNavGraph.kt:197-203`; comment at
  `CustodyHostScreen.kt:46-48` explains the sheet "belongs to the device screen" so the scan session
  survives the scan→detail navigation).
- **Shows, and what decides it:** Title is one of three server-driven strings keyed off
  `consequence?.type`: `"END_CUSTOMER_SERVICE"` → `custody.confirm.title.endService`, `"CLOSE_PICKUP"` →
  `custody.confirm.title.closePickup`, anything else (incl. LOST/WRITTEN_OFF) → `custody.confirm.title`
  (`CustodyDisplay.kt:45-50`). Device id + its state label (`custodyStateLabelKey`, `:21-29`). The
  "what will happen" line and any bonus preview are entirely server text
  (`state.prompt.consequence?.labelKey`, `state.prompt.bonusPreview`, `CustodyConfirmSheet.kt:81,111,118-121`).
- **Actions: button → handler → call:** Free-text "where found" note field (`R6b — free text, no
  options list, ever`, `:125`) → `onNoteChange`. "रद्द करें"/cancel → `onDismiss`
  (`custodyViewModel::onDismissConfirm`); disabled while `state.isSubmitting`. "पुष्टि करें"/confirm →
  `onConfirm` (`custodyViewModel::onConfirm`), also disabled while submitting (visible double-tap
  guard; server enforces the real guard via an idempotency token, comment `:171-173`). Sheet has no
  explicit `onDismissRequest` override beyond `onDismiss` — standard swipe-to-dismiss applies.
- **Defaults and ranges:** None numeric; note field has no character limit visible in this file.
- **Messages:** `custody.confirm.noteLabel`, `custody.confirm.notePlaceholder`, `custody.confirm.noteError`
  (shown when `state.noteMissing`), `custody.confirm.cancelCta`, `custody.confirm.confirmCta`. Fallback
  keys when the server omits a field: `custody.consequence.default`, `custody.reversal.default`,
  `custody.bonus.default` (`CustodyConfirmSheet.kt:251-253`).
- **Failure and status screens; polling:** A server `errorLabelKey` renders inline below the note field
  via `serverLabel(key, "custody.error.generic")` (`:146-152`); sheet stays open, no auto-retry, no
  polling.
- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody: success
- **Reached from:** Same Device Detail route, when `CustodyUiState.Success`
  (`NetBoxNavGraph.kt:204-209`).
- **Shows, and what decides it:** One of two detail lines, chosen by what the server sent, never
  guessed locally (`CustodySuccessScreen.kt:106-109`): if `result.reversal != null` →
  `custody.success.verifyNote` ("a verification is coming, not an amount yet" — doc comment `:49-50`);
  else if `result.newState != null` → `custody.success.deviceLine` naming the device's new state via
  `custodyStateLabelKey(newState)`; else no detail line. Deliberately shows no cascade/money-amount
  progress — "there is no field for cascade progress here, deliberately" (`:44-45`, ties to issue
  `T14, AC-FAIL-2` referenced in the comment, not traced further in this pass).
- **Actions: button → handler → call:** "custody.success.cta" → `onDone` →
  `custodyViewModel.onSuccessAcknowledged()` then `netBoxViewModel.loadDeviceDetail(deviceId)`
  (`NetBoxNavGraph.kt:204-209`) — re-reads the device so the screen behind doesn't show the stale
  pre-confirm state.
- **Defaults and ranges:** None.
- **Messages:** `custody.success.body`, `custody.success.verifyNote` (format `{id}`),
  `custody.success.deviceLine` (format `{id}, {state}`), `custody.success.cta`. Device id is bolded
  inside the sentence by locating the substring, not by splitting the template (`:153-159`) — a label
  that omits the id renders unemphasised rather than throwing.
- **Failure and status screens; polling:** None on this screen (it only renders a confirmed result).
- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — Confirm Device Custody: blocked (cross-CSP device)
- **Reached from:** `CustodyHostScreen` itself, when `CustodyUiState.Blocked`
  (`CustodyHostScreen.kt:50-54`) — i.e. still on the scan route, not popped to the device screen,
  because "a device mapped to another CSP is never returned by `netbox/device/{id}`" so there is no
  device payload to show (`CustodyOutcomeScreen.kt:53-55`).
- **Shows, and what decides it:** Title/body `custody.blocked.title`/`.body`; device id and a support
  reference shown only if present (`block.netboxId`, `block.supportReference`,
  `CustodyOutcomeScreen.kt:82-86`). "There is deliberately no confirm control anywhere on this screen"
  (`R3 MUST NOT a`, comment `:59-64`) — the cross-CSP flag and both CSPs' identities were already
  raised server-side at resolve time.
- **Actions: button → handler → call:** `custody.blocked.supportCta` → `onContactSupport`. Back/close
  (`ModuleHeader onBackClick`) → `onClose`.
- **Defaults and ranges:** None.
- **Messages:** `custody.blocked.title`, `custody.blocked.body`, `custody.blocked.supportCta`,
  `custody.blocked.deviceLabel`, `custody.blocked.referenceLabel`.
- **Failure and status screens; polling:** This screen *is* the terminal/failure state for that scan
  attempt; no retry, no polling.
- **Ends as:** action: CSP app: custody scan

### Interface: CSP app — "गुम हुए नेटबॉक्स" (Missing/Lost NetBoxes) cohort list
- **Reached from:** A "अभी ध्यान दें" attention card on NetBox Home V2 (`titleKey =
  "netbox.v2.lost.title"`, `NetBoxHomeV2Screen.kt:390`) → `MissingNetBoxScreen.kt`, which renders the
  shared `CohortListScreen` (`feature/netbox/.../ui/CohortListScreen.kt`).
- **Shows, and what decides it:** Tabs/chips from `GET /netbox/missing`
  (`NetBoxViewModel.kt:338-358`); one tab filtered out (`MISSING_TAB_UPCOMING`) when
  `attention_counts.carry_fee_pending_visible` on `GET /netbox/home` is false
  (`hidePendingCohort()`, `:369-379`, default **not hiding** if home hasn't loaded yet, `:379`). Each
  row: device id + optional state suffix (`device.stateLabelKey`) + an amount line that prefers a
  server-sent `tab.rowLabelKey` over an app default (`netbox.missing.row.upcoming` /
  `netbox.missing.row.charged`, `CohortListScreen.kt:284-295`). Header card (purple "upcoming" or
  yellow "found") renders only when rows exist.
- **Actions: button → handler → call:** Chip tap → `onSelectTab` → `viewModel::onCohortTabSelected`
  (`NetBoxViewModel.kt:419-423`, local index only). Row tap → `onDeviceClick(id)` →
  `NetBoxRoutes.deviceDetail(deviceId)` (`MissingNetBoxScreen.kt:47-49`, "same exit every other list
  uses"). "सारे गुम नेटबॉक्स देखें" elsewhere can land here on a specific tab via
  `onMissingTabRequested(tabKey)`, honoured once per screen instance (`NetBoxViewModel.kt:392-402`).
  Error state's retry → `onRetry` → `viewModel.loadMissingNetBoxes()` again.
- **Defaults and ranges:** None numeric; tab selection coerced into range on a shortened list
  (`:349-351`).
- **Messages:** `netbox.v2.lost.title`, `netbox.cohort.error.title`/`.subtitle` (deliberately not the
  default "showing last data" copy, since nothing loaded — comment `CohortListScreen.kt:107-121`),
  `netbox.missing.empty.aboutToMark.title/.subtitle`, `netbox.missing.empty.lost.title/.subtitle`,
  `netbox.missing.row.upcoming`, `netbox.missing.row.charged`, `device.carryFee.detailBack`.
- **Failure and status screens; polling:** `GET /netbox/missing` **is 404 on QA as of 2026-09-09**
  (`NetBoxViewModel.kt:333-336`, "the repository no longer masks that with placeholder cohorts, so the
  failure arm is the live path"); unhandled before this fix, the screen stayed on `Loading` forever
  (same comment). Error screen shows a retry button (`EmptyError`), not an empty-state message. No
  polling.
- **Ends as:** action: CSP app: open the Netbox tab

### Interface: CSP app — "नेटबॉक्स पिकअप" (NetBox Pickup) cohort list
- **Reached from:** NetBox Home V2's third attention card (`titleKey = "netbox.v2.pickup.title"`,
  callback `onRecovery` → `navController.navigate(NetBoxRoutes.pickupCohorts())`,
  `NetBoxHomeV2Screen.kt:400,1406-1407`) → `PickupCohortScreen.kt`, same shared `CohortListScreen`. A
  comment at the call site notes a prior **`RecoveryListScreen`** "used to open" from this same card
  and "keeps its own labels and is still reachable by deep link; it no longer has a home entry point"
  (`:1404-1406`) — a now-orphaned-from-Home screen, not opened in this pass (see Not read).
- **Shows, and what decides it:** Same shape as the Missing-NetBox screen above, sourced from `GET
  /netbox/pickup-cohorts` (`NetBoxViewModel.kt:435-460`); one tab (`PICKUP_TAB_PENDING`) hidden by the
  same `hidePendingCohort()` gate. Kept as a **separate** state flow from the Missing screen
  deliberately — "the two screens can be on the back stack together, and sharing one flow would make
  each one's chip selection clobber the other's" (`:431-434`).
- **Actions: button → handler → call:** Chip tap → `viewModel::onPickupTabSelected`
  (`:489-493`). Row tap → `onDeviceClick(id)` → `NetBoxRoutes.deviceDetail(deviceId)`. The SD-deduction
  breakdown's "सारे नेटबॉक्स देखे" can land on the pickup-failed cohort via
  `onPickupTabRequested(tabKey)` (`:462-472`).
- **Defaults and ranges:** None beyond the shared screen's tab-index coercion.
- **Messages:** `netbox.v2.pickup.title`, same `netbox.cohort.error.*` and
  `netbox.missing.row.upcoming/charged` templates as the Missing-NetBox screen (shared composable).
- **Failure and status screens; polling:** `GET /netbox/pickup-cohorts` **is 404 on QA, same live
  failure path as Missing NetBoxes** (`NetBoxViewModel.kt:436-438`). No polling.
- **Ends as:** action: CSP app: open the Netbox tab

### Interface: CSP app — NBREC pickup group list ("{n} पिकअप")
- **Reached from:** Home feed's NBREC group card (`FeedEntry.NbrecGroup`, rendered only when
  `nbrecTasks.isNotEmpty() && !hasNbrecWrapperBatch` — i.e. when the gateway response has **no**
  `batch_items` wrapper for `NETBOX_PICKUP`; `HomeScreen.kt:569,601-608`, `FeedOrder.kt:42,72`) tap →
  `AppRoutes.NBREC_LIST` (`AppNavGraph.kt:731-749`). When the gateway *does* send a batch wrapper, the
  same family is shown instead as a generic `BatchBlockCard` (`feature/home/.../feed/BatchBlockCard.kt`,
  server-declared `titleKey`/`reasonLabelKey`, e.g. `batch.netbox_pickup.title`,
  `batch.nbrec.unassigned_today` in `home_labels_hi_en.json`) — **not traced further in this pass**;
  comment at `AppNavGraph.kt:722` ("#1268 · A1 v2 — NETBOX_PICKUP is served only as the batch card")
  suggests the batch-card path, not this list's own feed card, is now the common case.
- **Shows, and what decides it:** `NbrecListScreen.kt` — title `nbrec.group.title` with
  `openMemberCount` = count of non-terminal tasks (`NbrecListScreen.kt:60,69-72`). Rows render in
  **server order** ("rank already reaches us"; client "sorts nothing", comment `:79-84`). Search field
  (behind a toggle icon) filters client-side by device id / ticket id / connection id / locality
  substring, case-insensitive (`:86-102`).
- **Actions: button → handler → call:** Tap a row → `onCardClick(task)` →
  `homeViewModel.onCardBodyClick(task, entrySource = "nbrec_list")` (`AppNavGraph.kt:736-740`) → task
  drilldown route. List data comes from `homeViewModel.loadNbrecList(feedFallback)`
  (`HomeViewModel.kt:5671-5704`): prefers `batch_items` (stripped of terminal rows) over the v1 bridge
  `GET` via `repository.fetchGroupMembers("NETBOX_PICKUP")`, which itself falls back to
  `pickupRepository.listCandidates()` (a narrower, active-only set, comment `:5696-5698`) only if
  nothing else has filled the list yet.
- **Defaults and ranges:** None.
- **Messages:** `nbrec.group.title` (format `{count}`), `nbrec.search.hint`, `nbrec.search.empty`.
- **Failure and status screens; polling:** `pickupRepository.listCandidates()` failure is caught and
  logged only ("candidates API unavailable", `:5692`); no error UI, the list just stays as whatever it
  already had (possibly empty). No polling.
- **Ends as:** action: CSP app: open the pickup list

### Interface: CSP app — NetBox pickup / return task drilldown (live)
- **Reached from:** NBREC list row tap (above), Connections-drilldown pickup row (first row, under
  task family `"NETBOX_RETURN"`), or a direct task-card tap from the home feed — all via
  `TaskDrilldownScreen.kt`'s `when (task.taskFamily)` dispatch. `"NETBOX_PICKUP"` (line 1026) and
  `"NETBOX_RETURN"` (line 1056) **both render the same composable**,
  `PickupDrilldownContent` (`feature/home/.../drilldowns/pickup/PickupDrilldownContent.kt`), with
  different `onStartPickup` wiring (see Actions) and different header titles:
  `drilldown.title.netbox_pickup` vs `drilldown.title.netbox` (`TaskDrilldownScreen.kt:246-247`).
  **`NbrecDrilldownContent`** (`.../drilldowns/netbox_recovery/NbrecDrilldownContent.kt`) — the screen
  this label file's `nbrec.banner.*`/`action.nbrec.acknowledge` keys were apparently built for — is
  **removed in code**: its call site is commented out with the note "REVERT: To restore
  NbrecDrilldownContent for NETBOX_PICKUP, uncomment the block below" (`TaskDrilldownScreen.kt:995-1025`).
- **Shows, and what decides it:** State banner mapped directly from `task.currentState` /
  `task.isNbrecRejected` / `task.isNbrecAttemptsExhausted` (`PickupDrilldownContent.kt:394-521`, 12-way
  `when`). Device id, a recovery-reward line and its SD-deduction consequence line
  (`detail.guidance.recoveryPending`/`.consequence`, `:155-170`, both amounts server-supplied, dash
  (`MISSING_AMOUNT`) if absent — "a missing one renders as a dash so the gap is visible... rather than
  reading as not built"). Location with a "view map" link (geo intent, falling back to a Maps web URL,
  `:199-223`). Executor section: "Change" link shown only while
  `currentState in {PENDING_PICKUP, IN_PROGRESS, DELEGATED_NOT_STARTED, DELEGATED_IN_PROGRESS}`
  (`:251-257`).
- **Actions: button → handler → call:** CTA bar logic (`:276-301`): a rejected-but-retryable pickup
  shows `action.nbrec.resubmit` → `onStartPickup`; else if unassigned shows `nbrec.cta.assign_team` →
  `onAssignClick`; else if self-assigned shows `pickup.cta.startPickup` → opens
  `PickupConfirmBottomSheet` ("क्या आप नेट बॉक्स वापस ले आए?", `pickup.legacy.ticket.confirmReturn`)
  → confirm (`pickup.confirm.yes`) → `onStartPickup()`. For **`NETBOX_PICKUP`**, `onStartPickup` is
  wired to `onNbrecSubmitPhotos(id, deviceId, reasonCode)` → `homeViewModel.onNbrecStartWork(...)`
  (`AppNavGraph.kt:447-452`) which routes into the 3-screen NBREC photo wizard (not traced in this
  pass, see Not read). For **`NETBOX_RETURN`**, `onStartPickup` instead navigates to
  `"pickup_flow/$ticketId"` (`AppNavGraph.kt:447-449`), a **different**, older composable
  (`DevicePickupFlow`, `feature/pickup/`) — "Single composable with local state routing between 12
  PickupStep values... two entry points share this route: 1. Home NETBOX_RETURN task card... 2. NetBox
  Accept Return screen" (`AppNavGraph.kt:1115-1163`). "Assign team"/"Change" → opens
  `ExecutorAssignmentSheet` (title `nbrec.executor.title`) via `showNbrecExecutorSheet`
  (`TaskDrilldownScreen.kt:1413-1429`) → `onAssign` → `homeViewModel.onNbrecExecutorAssigned(...)`
  (`HomeViewModel.kt:1947-2015`): if the task was `PENDING_PICKUP`, first silently calls
  `nbrecRepository.acknowledge(cardId)` (**the "acknowledge" step the dead `NbrecDrilldownContent`
  exposed as its own CTA is folded invisibly into assigning an executor** in the live flow), then
  `nbrecRepository.assignTechnician(...)`; either failing rolls the card back optimistically and shows
  toast `nbrec.toast.assign_failed`. `RESOLVED` state shows its own bottom bar with
  `nbrec.resolved.close_cta` → `onBackClick` and a countdown note `nbrec.resolved.autoclose_note`
  (format `{hours}`, default `48` when `task.pickupAutoCloseHours` is null — `code default` literal in
  the composable, `PickupDrilldownContent.kt:304-310`).
- **Defaults and ranges:** Auto-close note default `48` hours (`code default`,
  `PickupDrilldownContent.kt:310`, "placeholder for mock" per the inline comment — labelled as a mock
  value by the author, not asserted as the real production default).
- **Messages:** `nbrec.banner.pending_pickup.title/.subtitle`, `nbrec.banner.dns_self.title/.subtitle`,
  `nbrec.banner.delegated.title/.subtitle` (format `{name}`), `nbrec.banner.delegated_overdue.*`,
  `nbrec.banner.final.title` + `nbrec.drilldown.retry_reason_prefix`/`nbrec.banner.reason_unavailable`
  (rejection reason shown **verbatim**, "nothing is translated or truncated", comment
  `PickupDrilldownContent.kt:530-545`), `nbrec.banner.retry.title`, `nbrec.banner.in_progress.title/.subtitle`,
  `nbrec.banner.delegated_in_progress_team.title/.subtitle` (format `{name}`),
  `nbrec.banner.verified.title/.subtitle`, `nbrec.banner.resolved.title`/`.title_with_amount` (format
  `{amount}` = `task.commissionDisplay`) /`.subtitle`, `nbrec.banner.cancelled.title/.subtitle`,
  fallback `nbrec.banner.unknown.title` + `pickup.banner.subtitle`. All of these **state what the
  system did or will do** (pending/in-progress/delegated/retry/resolved/cancelled) and are driven
  directly off `task.currentState` from the server, not asserted independently by the client.
- **Failure and status screens; polling:** Timeline "देखें और" / `onLoadMoreTimeline` paginates; no
  other retry affordance visible on this screen itself (drilldown load-state Loading/Error handling
  lives in the parent `TaskDrilldownScreen`, not read in this pass). No polling loop in this file.
- **Ends as:** action: CSP app: open the pickup

### Interface: CSP app — Earnings drilldown: pickup-fee / carry-fee blocks
- **Reached from:** Home feed's "Earnings" chip opens a bottom sheet (`HomeScreen.kt:757-800`) →
  `EarningsDrilldown.kt` (1957 lines total; only the pickup/carry-fee sections are in this workflow —
  see Not read for the rest of the file).
- **Shows, and what decides it:** "इस महीने की breakdown" card: a `Net-box pickup ({count})` row
  (positive, `data.pickupFeeTotalDisplay`) and a `Carry fee` row (negative,
  `data.carryFeeTotalDisplay`) among install/recharge/bonus rows (`EarningsDrilldown.kt:428-487`).
  Below that, two **collapsible** blocks: `PickupFeeBlock` (count × rate = total, plus a "how you
  earn" line, `:1097-1153`) and `CarryFeeBlock` (per-device line items, `:1155-1216`), each entry
  tappable to the wallet ledger filtered to penalties.
- **Actions: button → handler → call:** "और देखें" (`earnings.carryFee.loadMore`) pages 5 more local
  line items at a time (`CARRY_FEE_PAGE_SIZE`, not read in this pass). "कौन से devices? → देखें" /
  `earnings.carryFee.viewDetails` → `onViewCarryFeeDetail` → `HomeScreen.kt:798-810`:
  `viewModel.trackCrossLinkTapped("carry_fee_detail")`, dismiss sheet, navigate to
  `AppRoutes.netboxCarryFeeDetail(...)` (a NetBox Carry-Fee detail screen, **not in this candidate
  list — not read**). "View transactions" → `onViewTransactions(filter)` → dismiss, navigate to
  `wallet_ledger?filter=penalty` (feature/wallet ledger screen, **not read**).
- **Defaults and ranges:** None numeric; the "कैरी फी कब लगती है?" expandable FAQ states the rule in
  words only (7-day grace, then a per-day rate, stopping once a return request is raised) — these are
  **server-supplied amount/day params interpolated into a fixed template**
  (`earnings.carryFee.kabLagta.point1/.point2/.point3`), not a client-side constant.
- **Messages:** `earnings.row.pickup` (format `{count}`), `earnings.row.carryFee`, `earnings.pickup.title`,
  `earnings.pickup.detail` (format `{count},{rate},{total}`), `earnings.pickup.howEarn` (format
  `{rate}`), `earnings.carryFee.title`, `earnings.carryFee.loadMore`, `earnings.carryFee.viewDetails`,
  `earnings.carryFee.kabLagta.title/.point1/.point2/.point3`, `earnings.lastEntry.viewAll.pickup`. All
  from `app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json` despite that file's name.
- **Failure and status screens; polling:** Not determined in this pass (section only).
- **Ends as:** action: CSP app: check the wallet and dues

## Not this workflow

- **CallLogFeatureFlag / `RcCallLogFeatureFlag`** (`core/data/.../calllog/CallLogFeatureFlag.kt`) —
  remote-config gate (`csp_call_log_permission`, `code default` false) for the call-log permission ask;
  no netbox/pickup/custody reference.
- **ExitFeatureFlag / ExitFeatureFlagModule** (`core/data/.../featureflags/ExitFeatureFlag*.kt`) —
  gates `ExitInitiateViewModel`/`ExitInitiateScreen`/`ExitStatusScreen`, the CSP's own voluntary-exit
  *declaration* flow. Read those screens: no pickup/custody/deposit/carry-fee content — the actual
  netbox-side exit settlement lives in `feature/netbox/.../ExitSettlementScreen.kt`, which is **not a
  candidate in this file** (likely covered by a different `csp-app-N` reader).
- **IvrFeatureFlag** (`core/data/.../ivr/IvrFeatureFlag.kt`) — IVR/masked-calling gate, unrelated.
- **SwapFeatureFlag / SwapFeatureFlagModule** (`core/data/.../featureflags/SwapFeatureFlag*.kt`) —
  gates `HomeViewModel.isSwapEnabled`, read only at `AppNavGraph.kt:497`
  (`swapEnabled = ... && liveTask.taskFamily == "RESTORE"`): netbox **swap** for an existing RESTORE
  task (replacing a faulty router at a live customer), not recovery/pickup/custody of a device whose
  service has ended.
- **`netbox_swap_labels_hi_en.json`** — exclusively `swap.*`/`device.action.swapBox` keys for the same
  RESTORE-swap flow (`feature/netbox/.../ui/swap/*`); no pickup/recovery/custody keys found.
- **`docs/features/netbox-module/netbox_labels_v1.2_hi_en.json`** and
  **`docs/features/home-shell/home_labels_hi_en.json`** — documentation copies under `docs/`, not
  `app/src/main/assets/`; `WiomLabels.init` only reads `context.assets.list("")`
  (`WiomLabels.kt:49`), and `app/build.gradle.kts:315` fixes the assets dir at
  `app/src/main/assets`. These files are **not loaded by the running app**.
- **CiDetailScreen** (`feature/home/.../ui/CiDetailScreen.kt`) — Capability Intervention detail;
  `data.recoveryOutcomeDisplay` is the CSP's *performance* recovery (quality/SLA), confirmed by
  `CiDetailData.kt` (interventionId, triggerReason, routingTaper, financialSupport — no device/pickup
  fields). Unrelated "recovery".
- **AddBankFlowScreen, BankAccountScreen, DeactivateBankSheet** (`feature/wallet/.../ui/*.kt`) — generic
  bank-account management for the CSP's own payout account; zero netbox/pickup/custody/recovery
  mentions.
- **BannerData, BannerSheets, BannerTasksScreen** (`feature/home/.../ui/*.kt` and `core/model/.../BannerData.kt`)
  — generic in-app banner plumbing; zero matches.
- **BonusGatesSheet, CoverageAssistSheet, CustomerCancelledConfirmSheet, CustomerUnreachableConfirmSheet,
  BookingCancelConfirmSheet** (`feature/home/.../ui/drilldowns/install/*.kt` and
  `.../strip/drilldowns/BonusGatesSheet.kt`) — all install/booking-cancellation surfaces; zero matches.

## Not read

- **NBREC photo wizard** (`feature/home/.../drilldowns/netbox_recovery/NbrecCameraScreen.kt`,
  `NbrecOcrScanScreen.kt`, `NbrecReviewScreen.kt`, `NbrecManualPhotoPrimerScreen.kt`,
  `NbrecRejectionReminder.kt`, `NbrecRewardSurfaces.kt`) and **`ReportUnableSheet.kt`** (same
  package) — confirmed live consumers of this candidate's label keys (`nbrec.camera.*`,
  `nbrec.ocr.*`, `nbrec.review.*`, `nbrec.report_unable.*`) and reached from the live drilldown's
  "submit photos"/"report unable" actions, but not opened in this pass — time budget; ~2000 combined
  lines across six files.
- **`DevicePickupFlow` and `feature/pickup/`** (19 files, ~4100 lines) — the legacy NETBOX_RETURN pickup
  flow reached from `PickupDrilldownContent`'s self-assigned confirm. Confirmed it draws from
  `pickup.legacy.*` keys (a different candidate file, `pickup_labels_v1.0_hi_en.json`), not opened here.
- **`BatchBlockCard.kt`** (`feature/home/.../feed/BatchBlockCard.kt`) — the server-declared generic
  batch card that appears to be the live NETBOX_PICKUP home-feed entry point when the gateway sends a
  `batch_items` wrapper (superseding `NbrecGroupCard` for that case); not opened — which path is
  actually dominant in the current gateway response was not determined.
- **`NetBoxHomeV2Screen.kt`, `DeviceDetailScreen.kt`, `InventoryScreen.kt`, NetBox Carry-Fee detail
  screen, wallet ledger screen** — all confirmed consumers of `netbox_labels_v1.2_hi_en.json` /
  `wallet_labels_v1.2_hi_en.json` / `assurance_strip_labels_v1.0_hi_en.json` beyond the
  pickup/custody/carry-fee rows above, but these files carry the whole netbox module's and wallet
  module's UI text (3202 / 1886 / 2674 lines respectively) and most of it is outside netbox-recovery
  (allocation, zone exposure, quality/SLA, bank details, general ledger). Not traced exhaustively —
  flagging so another pass can pick up any netbox-recovery fact left in these three files.
- **`EarningsDrilldown.kt`** beyond the pickup/carry-fee blocks documented above (1957 lines total;
  install/recharge/bonus/network-health sections not read).
- **`RecoveryListScreen`** — a screen `NetBoxHomeV2Screen.kt:1404-1406`'s own comment says it "used to"
  be the home entry point for the pickup-cohort card and "is still reachable by deep link" with its
  own labels; file not located/opened in this pass.

## Experiment arms and remote config

No remote-config value or experiment arm was found, among this file's candidates, that picks between
different *screens* of this workflow. The two things that look like a switch are not remote flags:

- **`NbrecDrilldownContent` vs `PickupDrilldownContent`** for `NETBOX_PICKUP` — a commented-out call
  site (**removed in code**, `TaskDrilldownScreen.kt:995-1025`), decided at build time, not at
  runtime.
- **`NbrecGroupCard` vs `BatchBlockCard`** for the home-feed NBREC entry — decided by whether the
  gateway response includes a `batch_items` wrapper (`hasNbrecWrapperBatch`,
  `HomeScreen.kt:569`), i.e. a response-shape branch, not a flag with a default.

`SwapFeatureFlag` (`code default` false, key `netbox_swap_enabled`) and `ExitFeatureFlag` (`code default`
false, key `exit_os_enabled`) are genuine remote flags but gate screens this pass placed under "Not this
workflow" above.
