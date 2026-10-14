# Interface reading: csp-app-5 (service-task-to-resolution)

Source: `wiom-csp-app` candidates list at
`/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/inventory/parts/service-task-to-resolution-csp-app-5.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`.

## Rows

### Interface: CSP app — Home, Task feed
- **Reached from:** app launch / bottom nav "Home". No role gating beyond being logged in as a CSP.
- **Shows, and what decides it:** one ordered feed merging individual task cards, batch group
  cards and incident cards by the server's `sort_index` (`HomeScreen.kt:571-584`). A RESTORE or
  SHIFTING ticket renders as a `TaskCard` (`HomeScreen.kt:593-599`, component at
  `feed/TaskCard.kt:222-591`): identity line is `{type label} · {customer name or #id}`
  (`TaskCard.kt:352-362`), the status line is either a countdown (install-only) or the server's
  `reason_display_template` resolved through `WiomLabels`, tinted by `thresholdState`
  (`TaskCard.kt:440-586`), and the trailing mark is a count while `unseenCount>0` else a dot while
  `isCspActionable`, never both (`TaskCard.kt:174-187,207-218`). NETBOX_PICKUP tasks are instead
  always folded into a group (`NbrecGroupCard`/`FeedEntry.NbrecGroup`, `HomeScreen.kt:557-569,
  601-609`) — out of scope here (netbox-recovery, see "Not this workflow"). A RESTORE/SHIFTING
  (and any other non-pickup) batch renders as `BatchBlockCard` (`feed/BatchBlockCard.kt:76-265`):
  header icon by `taskFamily` (`BatchBlockCard.kt:68-73`), one status line — the server's
  `reasonLabelKey`/params if present else the earliest member deadline (`:164-186`) — and, for any
  family not in the three explicitly collapsed ones (RECHARGE, NETBOX_RETURN, NETBOX_PICKUP,
  `:237-240`), an inline accordion of up to 6 member rows (locality · #id · deadline + a per-row CTA
  chip, `:267-317`) or, above 6, a "view" nav row to the family's own drilldown.
- **Actions:** task card body tap → `onCardBodyClick` → sets `selectedTask`, then a
  `LaunchedEffect` navigates to the full-screen drilldown via
  `AppRoutes.taskDrilldown(id, taskFamily, currentState)`, except `taskFamily=="NETBOX_RETURN"`
  which instead opens `pickup_flow/{id}` directly (outside this workflow, `HomeScreen.kt:1045-1059`).
  Batch card tap → family-specific: RECHARGE/NETBOX_RETURN/NETBOX_PICKUP route elsewhere
  (`HomeScreen.kt:625-648`); anything else (incl. RESTORE/SHIFTING) falls to
  `viewModel.onBatchDrilldown(clickedBatch)` (`:649`, not opened — outside this candidate set).
  Batch item-row CTA chip tap → `viewModel.onBatchItemCtaClick(batch, item)`, dispatching the
  item's server-sent `primaryAction` directly (`HomeScreen.kt:614-617`, `BatchBlockCard.kt:307-315`).
- **Defaults and ranges:** none specific to this workflow beyond the thresholds above.
- **Messages:** card/batch text is entirely server-driven templates resolved through
  `WiomLabels` (see "Shows"); no literal copy owned by this screen for RESTORE/SHIFTING.
- **Failure and status screens; polling:** none on the feed itself; a failed drilldown load is
  handled by the drilldown screen, not here.
- **Ends as:** action: CSP app: open the restore task

### Interface: CSP app — Task Drilldown host (routing, overflow menu, resolve dialog, swap entry)
- **Reached from:** Home feed task-card tap, for `taskFamily` RESTORE / SHIFTING / NETBOX_PICKUP /
  NETBOX_RETURN (`TaskDrilldownScreen.kt:122-242`, dispatch at `:797-1121`). This file is the shared
  host: it renders the title bar, the overflow (kebab) menu, debug-icon affordances and several
  dialogs/sheets common to every family, then delegates the body to
  `RestoreDrilldownContent`/`ShiftingDrilldownContent`/`PickupDrilldownContent` (pickup is netbox-recovery,
  out of scope) or `InstallDrilldownContent` (address-to-install, out of scope).
- **Shows, and what decides it:** title = `"{type label} - #{idSuffix}"`, with the full device id
  shown instead of a hash for NETBOX_PICKUP/RESTORE (`:243-264`). A debug-only bug-report icon
  appears for RESTORE in `BuildConfig.DEBUG` builds, opening `RestoreDebugScreen`
  (`:538-545`, see its own row). The overflow kebab is always present; it carries, among
  family-specific items: a "NetBox बदलना है" swap entry gated by the `swapEnabled` parameter
  (default `false`, `:231`, rendered at `:750-765`); "Resolve" for a RESTORE ticket delegated to a
  non-self team member (`showRestoreResolveInOverflow`, `:461-468,717-732`); and "शिफ्टिंग पूरी हो
  गई" for a SHIFTING ticket assigned to a non-self team member
  (`showShiftingCompleteInOverflow`, `:477-479,733-748`).
- **Actions: button → handler → call:** Kebab → "NetBox बदलना है" →
  `onNavigateToSwap(task.swapTaskId ?: task.authorityEntityId, task.deviceId)` (`:762`, navigates to
  the swap graph — see `NetBoxSwapHostScreen` row). RESTORE primary CTA dispatch
  (`onCtaClick` at `:1127-1161`): in `PENDING_ACCEPTANCE`/`RESPOND_NOW` a solo CSP opens the resolve
  dialog directly (`pendingResolveTaskId = taskId`) while a team CSP opens the executor picker
  (`onRestoreAssignClick`); `ACCEPTED` opens resolve only once the self-pick was explicit or the CSP
  is solo, else re-opens the picker; `ASSIGNED_TECHNICIAN`/`WORKING`/`ESCALATED_CSP_ACTIVE`/
  `CUSTOMER_DENIED` (self) open the resolve dialog. The resolve dialog's "हाँ, ठीक कर दिया" →
  `onRestoreResolve(cardId)` (`ResolveConfirmDialog`, `:1772-1848`, button at `:1839-1844`); it can be
  dismissed by back-press or outside-tap (`DialogProperties(dismissOnClickOutside=true,
  dismissOnBackPress=true)`, `:1806-1811`). SHIFTING primary CTA → `onShiftingSubmitResolution` (set
  in the SHIFTING branch at `:1085-1087`, content choice is inside `ShiftingDrilldownContent` — see
  its row).
- **Defaults and ranges:** `swapEnabled` default `false` (`:231`); `restoreSelfExplicitlyPicked`
  default `false` (`:130`); `hasTeam` passed as `restoreExecutors.size > 1` (`:1133,1202`) — a server
  omission of `is_self_assigned` is treated as "not team" via this size check, not a boolean flag.
- **Messages:** `ResolveConfirmDialog` title is `restore.resolve_confirm.title_self` /
  `_title_team`, built from the issue name via `resolveIssueTypeLabel` with fallback to
  `task.statusLabel` then `task.reasonDisplayTemplate` (`:1786-1798`) — this title states nothing
  about what the system has done, only asks the CSP to confirm. `overflow.swap_netbox` ("NetBox
  बदलना है" per inline comment, `:754`), `pickup.overflow.resolve`, `cta.resolve`,
  `shifting.cta.completed` — label-file path:line not opened in this candidate batch (the `*.json`
  label files were not part of csp-app-5's candidates).
- **Failure and status screens; polling:** none in this host file; failures are shown inside the
  family-specific content composable it hosts.
- **Ends as:** action: CSP app: Resolved; action: CSP app: start a Netbox swap; action: CSP app: open Help from the task

### Interface: CSP app — Restore Drilldown
- **Reached from:** Task Drilldown host for `taskFamily=="RESTORE"` (`RestoreDrilldownContent.kt`,
  wired at `TaskDrilldownScreen.kt:1122-1212`).
- **Shows, and what decides it:** a 4-colour state banner keyed off `RestoreState.fromString
  (task.currentState)` (`RestoreStateBanner`, `:640-703`): e.g. `PENDING_ACCEPTANCE`/`RESPOND_NOW` →
  WARNING; `ACCEPTED`/`WORKING`/`ASSIGNED_TECHNICIAN`/`DELEGATED_IN_PROGRESS`/`RECLASSIFIED` → INFO;
  `ESCALATED_CSP_ACTIVE`/`ESCALATED_PLATFORM_TAKEOVER`/`CUSTOMER_DENIED`/`DELEGATED_OVERDUE` →
  NEGATIVE; `RESOLVED` → POSITIVE. A timeline section (always rendered, §2, `:225-232,714-820`) lists
  server events newest-first, paginated 5-at-a-time by `onLoadMoreTimeline`. A briefing card (§3)
  shows the resolved `issue_type` label, a server-gated "visit despite lapsed plan" notice
  (`task.planInactiveNoticeKey`, sent only for `RECHARGE_EXPIRED` per inline comment, `:247-258`), a
  server-driven "what to carry" list (`task.kitRequiredLabelKeys`, `:259-276`), a guided proof flow
  (hidden once the ticket is `VERIFICATION_PENDING`/`RESOLVED`/`RECLASSIFIED`/
  `ESCALATED_PLATFORM_TAKEOVER`, `:277-298`) and a collapsible past-issues block. §4 shows a
  structured FPN-style address with a "view on map" link; §4b hides the IVR call CTA in the same
  four closure states; §4c always shows device/plan/ISP-identifier details, even after closure. §5
  hides the deadline clock in closure states. §6 (executor) reads "no pick yet" only while
  `restoreState` is `PENDING_ACCEPTANCE`/`RESPOND_NOW` (`:366-369`); once any pick lands it shows
  the executor name regardless of whether it was a real team pick or a server default — the
  `needsMemberPick` flag (`:181-184`) catches the one case where that default was never a real
  choice (team mode, `ACCEPTED`, self-assigned, not explicitly picked) and instead shows "आपने अभी
  तक कोई टीम मेम्बर ऐड नहीं किया" with no "बदलें" link.
- **Actions: button → handler → call:** §2 "और देखें" → `onLoadMoreTimeline` (paginates by 5,
  `:772-816`). §4 "मैप पर देखें" → opens Google Maps via `geo:` intent, falling back to the maps web
  URL if no maps app exists (`:596-619`). §6 "बदलें"/"टीम मेम्बर चुनें" → `onAssignClick` (opens the
  executor sheet hosted by the parent screen, `:407-414`); "मेम्बर जोड़ें" inline link (solo CSP
  only) → `onAddMemberClick` (`:415-418`); call-executor icon → `onCallExecutorClick` (`:419-422`).
  Primary CTA bar: label and target state are computed in this file (`:448-473`) but the actual
  dispatch (open resolve dialog vs. executor sheet) lives in the host — see its row. While
  `swapInProgress` is true (a NetBox swap for *this* ticket is mid-flow), the CTA is overridden to
  "continue swap" → `onContinueSwap` regardless of restore state (`:486-505`), because resolving
  would fail verification while the swap is unfinished.
- **Defaults and ranges:** `hasTeam` default `true`, `selfExplicitlyPicked` default `false`
  (`:111,116`); swap-in-progress override applies to every restore state uniformly.
- **Messages:** `restore.banner.*.title/subtitle` per state (`:641-696`); `cta.resolve`,
  `cta.send_to_team`, `executor.choose_team_member_prompt`, `cta.continue_swap` (`:452-491`);
  `executor.add_member_inline`, `executor.no_member_chosen` (`:401,406`); label-file path:line not
  opened (outside this candidate batch). None of these banner/CTA strings assert a completed system
  action except `restore.banner.resolved.*`, which only renders once the server has already set
  `currentState=RESOLVED`.
- **Failure and status screens; polling:** `DrilldownLoadState.Error` shows a generic
  "error.load_failed" message with a retry button calling `onRetryLoad` (`:126-146`); no automatic
  retry or polling.
- **Ends as:** action: CSP app: open the restore task; action: CSP app: call the customer; action: CSP app: call the executor; action: CSP app: leave or continue the swap; action: CSP app: add a team member

### Interface: CSP app — Help page, from the task drilldown's menu (row added by the author, fix pass 1, 2026-10-14)
- **Reached from:** the task drilldown's menu, last item ("Help" / "Support" in two label files) for every family
  but a rollout install booking (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:766-783`);
  `onSupportClick` navigates to the support graph (`wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:481`).
- **Shows, and what decides it:** two rows (`wiom-csp-app/feature/support/src/main/java/com/wiom/csp/feature/support/ui/SupportHomeScreen.kt:78-97`):
  "Talk to Trust Line" and "Report a problem" (`wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:146-153`).
- **Actions: button → handler → call:** "Talk to Trust Line" → the phone dialler with the PTL support number
  (`wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/WiomConstants.kt:4`); "Report a problem" → a web
  view of a hosted complaint page (`wiom-csp-app/feature/support/src/main/java/com/wiom/csp/feature/support/navigation/SupportNavGraph.kt:23-39`),
  outside the code read. Nothing passes the task.
- **Ends as:** action: CSP app: open Help from the task

### Interface: CSP app — Service Status (quality) drilldown, from the home strip (row added by the author, fix pass 4, 2026-10-15)
- **Reached from:** the quality chip on the home strip (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt:486-493`, chip label `chip.quality` "Service Status"), opening `QualityDrilldown` when the quality data has loaded (`HomeScreen.kt:820-835`). No role gate in the app. Listed under "Not this workflow" below by the reader; it holds this workflow's two time metrics, so it is a row.
- **Shows, and what decides it:** data from `GET assurance/quality` (`wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:120-121`) → CSP gateway (`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/assurance/controller/AssuranceStripController.java:66-71`, CSP from the token; `.../assurance/service/AssuranceStripFacadeService.java:550-617`) → Quality OS's latest daily snapshot (`csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/api/QualityQueryController.java:45-91`, data date = snapshot date − 1 `:65`). The verdict card and failing metrics (`QualityDrilldown.kt:322-357`, card `:906`); data-as-of date (`:466-479`); per-metric rows with a details link, on (`VIEW_DETAILS_ENABLED = true` `:119`; `:640-655`, `:1027`). Details sheet for resolution timeliness and long-open: counts only, no list (`wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/ImpactedConnectionsSheet.kt:224-310`; label-key mapping `:88-97`, gateway keys `AssuranceStripFacadeService.java:2076-2085`). Top-bar cycle dates from the last verdict to the next verdict day (`AssuranceStripFacadeService.java:603-615`). Verdict explanation table (`QualityDrilldown.kt:1529-1535`; text `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:1934-1972`).
- **Actions: button → handler → call:** help badges open explanation sheets; the details link opens the counts sheet; no action reaches any service task.
- **Messages:** long-open note "Close every ticket within 48 hours. These tickets should be 2 or fewer."; resolution note "To improve on-time resolution, resolve every complaint within the committed time." (`assurance_strip_labels_v1.0_hi_en.json`, keys `quality.impacted.m4.note`, `quality.impacted.m3.note`).
- **Ends as:** action: CSP app: see the quality status

### Interface: CSP app — Shifting Drilldown
- **Reached from:** Task Drilldown host for `taskFamily=="SHIFTING"`
  (`ShiftingDrilldownContent.kt`, wired at `TaskDrilldownScreen.kt:1080-1121`).
- **Shows, and what decides it:** `ShiftingState` is derived from `task.isTerminal` first (mapped
  to the neutral `CLOSED`, regardless of a possibly-stale `currentState` the feed kept serving,
  `:117-126`) else from `ShiftingState.fromString(currentState)` (`:565-585`). Banner (§1) keys off
  that state, or a local "declined" banner once the CSP has just submitted Not-Serviceable
  (`:163-172,479-526`). §2 briefing shows the subtype (`WITHIN_PREMISES` vs `NEW_PREMISES`) and, if
  `escalationTier>0`, the tier number in warning colour. §3 is connection details (separate
  composable, not opened — outside this file). §4a shows the current/service address always, and —
  only for `NEW_PREMISES` — a second "new address" card; a `NEW_PREMISES` ticket missing every new-
  address subfield is flagged `isMissingAddress` (`:134-140`) and suppresses the CTA bar entirely.
  §4c hides the IVR contact row once the ticket is in a closure state. §5 (executor) and §6
  (deadline) are both hidden in closure states.
- **Actions: button → handler → call:** CTA bar is absent once closed/declined/missing-address
  (`:307`). No executor yet → "व्यक्ति चुनें" → opens the executor sheet (`onAssignClick`,
  `:309-319`). Self-assigned → primary "शिफ्टिंग पूरी हो गई" → `onCtaClick` (→ host's
  `onShiftingSubmitResolution`, `:320-327`) plus a secondary tertiary "सर्विस न हो पाए" →
  opens the local `NotServiceableSheet` (`:329-337,355-365`). Team-member-assigned (not self) → only
  the "सर्विस न हो पाए" tertiary is offered, no completion CTA from this surface (primary moves to
  the host's overflow menu, `:339-350`). `NotServiceableSheet` confirm → sets local `isDeclined=true`
  and calls `onNotServiceableConfirm(reasonCode, reasonText)` (`:356-363`).
- **Defaults and ranges:** none beyond the state/subtype gating above.
- **Messages:** `shifting.banner.*` per state (`:484-519`); `shifting.cta.completed`,
  `shifting.cta.not_serviceable`, `cta.assign_executor`; `shifting.address_unavailable`;
  `shifting.escalation_tier`. Label-file path:line not opened (outside this candidate batch). The
  resolved-state banner (`shifting.banner.resolved`) is the only one asserting a completed outcome,
  and only renders once `currentState` is actually `RESOLVED` or `isTerminal`.
- **Failure and status screens; polling:** `DrilldownLoadState.Error` → generic retry, same pattern
  as Restore (`:94-113`); no polling.
- **Ends as:** not design-level: the shifting task family, a shared hand-off with no folder (core §8); this folder carries only the intake and lifecycles it shares

### Interface: CSP app — NetBox Swap, Physical Setup step
- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.PHYSICAL_SETUP`
  (`NetBoxSwapHostScreen.kt:106-113`), reached after the newly-scanned replacement device passes an
  availability check (comment, `NetBoxSwapPhysicalSetupScreen.kt:40-47`).
- **Shows, and what decides it:** four fixed numbered instructions (`swap.physicalSetup.step1..4`,
  `:125-131`) plus a free-text field (`diagnosisOutcome`, bound to
  `onDiagnosisOutcomeChanged`) for the CSP to record what they found, min 2 / max 4 lines
  (`:135-143`). A shared `SwapProgressIndicator` renders the step position (`:98`, not opened).
- **Actions: button → handler → call:** Close (X) → `onClose` (exits the whole swap flow,
  `:79-85`). "help" text button → `onHelp` (tracks a call-initiated event only; does not itself
  place a call — see host wiring, `:87-93`, `NetBoxSwapHostScreen.kt:110`). Bottom CTA
  `swap.physicalSetup.ackCta` → `onAcknowledge` → advances the step machine
  (`NetBoxSwapViewModel.onPhysicalSetupAcknowledged`, not opened — outside this candidate set,
  `:156-161`).
- **Defaults and ranges:** diagnosis text field: 2–4 lines (`:141-142`); no character-count limit
  visible in this file.
- **Messages:** `swap.physicalSetup.heading`, `.subtitle`, `.step1..4`, `.diagnosisOutcome`,
  `.ackCta`, `swap.help`, `swap.scan.cancel`. Label-file path:line not opened (outside this
  candidate batch).
- **Failure and status screens; polling:** none on this screen.
- **Ends as:** action: CSP app: confirm the Netbox is swapped; action: CSP app: ask for help during a swap

### Interface: CSP app — NetBox Swap, Error screen
- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.ERROR`
  (`NetBoxSwapHostScreen.kt:167-174`) — a blocking, non-retryable-in-place failure: new-device
  invalid, several named gate-check rejections (G7/G9/G2-G3/G4-G5/R3 per comment,
  `NetBoxSwapErrorScreen.kt:38-43`), or a generic backend failure. Seven `SwapError` values map to
  six title/body pairs (`SwapFailed` reuses the generic copy, `:50-67`).
- **Shows, and what decides it:** a red error icon, a title and body selected purely by the
  `SwapError` enum value passed in (`:50-67,120-131`) — no server-sent text on this screen itself.
- **Actions: button → handler → call:** Close (X) → `onClose` (also calls
  `viewModel.trackSwapFailureReported("error_exit")` from the host, `NetBoxSwapHostScreen.kt:169-172`).
  "फिर कोशिश करें" (retry CTA) → `onRetry` → `NetBoxSwapViewModel.onErrorRetry`, which the file
  comment says "returns to whichever step failed" (`:41-43,173`, retry logic not opened).
- **Defaults and ranges:** none.
- **Messages:** `swap.error.{newInvalid|ticketNotActionable|invalidFaultType|replacementInvalid|
  deviceNotLinked|swapInProgress|generic}.title/.body`, `swap.error.retryCta`. Label-file path:line
  not opened (outside this candidate batch).
- **Failure and status screens; polling:** this screen is itself the failure/terminal surface for
  the swap flow's hard-stop errors; no polling, no auto-retry.
- **Ends as:** action: CSP app: confirm the Netbox is swapped; action: CSP app: self-attest

### Interface: CSP app — NetBox Swap, Failed screen
- **Reached from:** `NetBoxSwapHostScreen` when `state.step == SwapStep.FAILED`
  (`NetBoxSwapHostScreen.kt:161-166`) — distinct from the Error screen above: comment says it is for
  "post-confirm failures (Remote swap failed, custody commit failed, connection deactivated)"
  (`NetBoxSwapFailedScreen.kt:34-37`), where the swap has already been confirmed server-side and
  cannot be retried from the app; it is escalated to Wiom ops and the service ticket stays
  unresolved.
- **Shows, and what decides it:** fixed title/body (`swap.failed.title`/`.body`,
  `:93-104`) — no server-sent reason surfaced on this screen; no retry CTA at all, only a close
  button (comment, `:36-37`).
- **Actions: button → handler → call:** Close (X, top) and "ठीक है"/close CTA
  (`swap.failed.closeCta`, bottom) both call `onClose` (`:59-65,116-122`), which the host also wires
  to `trackSwapFailureReported("failed_exit")` (`NetBoxSwapHostScreen.kt:162-165`).
- **Defaults and ranges:** none.
- **Messages:** `swap.failed.title`, `swap.failed.body`, `swap.failed.closeCta`,
  `swap.scan.cancel`. Label-file path:line not opened (outside this candidate batch). This screen's
  copy implicitly concedes the swap outcome is unresolved and has moved to Wiom ops — no "resolved"
  or "fixed" wording is used.
- **Failure and status screens; polling:** this is the dead-end failure surface itself (no retry,
  no polling) — the ticket's own resolution is left pending Wiom-side follow-up.
- **Ends as:** action: CSP app: confirm the Netbox is swapped

### Interface: CSP app — NetBox Swap, step host/controller
- **Reached from:** `TaskDrilldownScreen`'s kebab "NetBox बदलना है" item (`onNavigateToSwap`, see
  the Task Drilldown host row) and the Restore Drilldown's "continue swap" CTA while
  `swapInProgress` is true. `NetBoxSwapHostScreen` is the single nav destination; it switches on
  `viewModel.state.step` (a `SwapStep` enum) to render one of 13 child screens
  (`NetBoxSwapHostScreen.kt:42-175`): `INTRO → SCAN_NEW → SCAN_NEW_SUCCESS → PHYSICAL_SETUP →
  PROCESSING → VERIFYING → PHOTO_EDU → PHOTO_CAPTURE → PHOTO_CONFIRM → SUCCESS`, with `NOT_VERIFIED`,
  `FAILED` and `ERROR` as off-path terminals. Only `PHYSICAL_SETUP`, `FAILED` and `ERROR` are in this
  candidate batch and have their own rows above; `INTRO`, `SCAN_NEW` (device scanner + fail
  modal/device-picker/manual-entry overlays), `SCAN_NEW_SUCCESS`, `PROCESSING`, `VERIFYING`,
  `PHOTO_EDU`, `PHOTO_CAPTURE`, `PHOTO_CONFIRM`, `SUCCESS` and `NOT_VERIFIED` are referenced here but
  defined in files outside this batch (not opened).
- **Shows, and what decides it:** system back is always intercepted to call `onExit` (`BackHandler`,
  `:39`). A debug-only `SwapDebugPanel` overlay (bug icon, top-right) appears only in
  `BuildConfig.DEBUG` builds (`:177-185`). The `SCAN_NEW` step's scanner mode is `REAL` in
  production; in debug builds it is `ALWAYS_FAIL` or `AUTO` depending on
  `debugCfg.useMockScanner`/`forceScanFail` (`:60-66`) — a debug-only override, not a production
  remote-config value.
- **Actions: button → handler → call:** every child screen's callbacks route back onto
  `NetBoxSwapViewModel` methods (`onReasonSelected`, `onNewDeviceScanned`, `onPhysicalSetupAcknowledged`,
  `onPhotoCaptured`, `onPhotoSubmit`, `onNotVerifiedRetry`, `onNotVerifiedSelfConfirm`,
  `onErrorRetry`, etc., `:55-173`) — none of that view-model logic was opened (outside this
  candidate batch). `onSwapCompleted` (defaults to `onExit`) fires from the `SUCCESS` step's close/
  done actions (`:142-149`).
- **Defaults and ranges:** `onSwapCompleted` defaults to `onExit` when the caller doesn't supply a
  distinct completion callback (`:31`).
- **Messages:** none owned by this file directly; each child screen owns its own copy (see their
  rows / "Not read").
- **Failure and status screens; polling:** `VERIFYING` carries a `remainingSeconds`/
  `totalSeconds` countdown passed straight through from view-model state (`:115-123`) — the actual
  polling/timeout logic lives in the view-model, not opened. `NOT_VERIFIED`, `FAILED` and `ERROR`
  are the three terminal-failure steps this host can land on.
- **Ends as:** action: CSP app: leave or continue the swap

### Interface: CSP app — Home Debug Panel (not design-level)
- **Reached from:** a debug-build-only bug icon on Home (`BuildConfig.DEBUG`, not shown to real
  CSPs); opens `HomeDebugScreen`.
- **Shows, and what decides it:** chip pickers that swap the whole mocked feed to a named scenario
  (`HomeDebugScreen.kt:155-179`), including RESTORE-relevant chips such as `"WITH_INCIDENTS"` and a
  `"Partner category"` scenario exercising the four partner-category ticket types plus an
  unlabelled-issue-type fifth card (comment, `:166-170`); "Trigger Events" include `AddRestoreTask`,
  `RemoveTopTask`, `BannerAppearsMidSession`, `IncidentEscalates` (`:638-656`). None of this reaches
  a production build.
- **Actions:** chip taps mutate local scenario state; "Apply & Return to Home" writes a
  `HomeDebugConfig` into the ViewModel and navigates back (`:660-717`).
- **Defaults and ranges:** n/a (dev tool).
- **Messages:** dev-facing chip labels only, not user-facing copy.
- **Failure and status screens; polling:** n/a.
- **Ends as:** not design-level: debug builds only

### Interface: CSP app — Restore Debug Panel (not design-level)
- **Reached from:** the bug-report icon on the Restore drilldown's header, `BuildConfig.DEBUG`
  only (`TaskDrilldownScreen.kt:538-545`); opens `RestoreDebugScreen`.
- **Shows, and what decides it:** a Solo/Team override (Auto/Force Solo/Force Team) that applies
  immediately and flips which mock feed/executor-list variant the drilldown reads
  (`RestoreDebugScreen.kt:60-81`); a full set of named RESTORE drilldown scenarios covering every
  state this workflow uses, including the escalation and platform-takeover states
  (`"ESCALATED_CSP"`, `"ESCALATED_PLATFORM"`, `:111-126`) and the four partner-category ticket types
  (`:133-147`); and trigger-event buttons (customer-denied, auto-resolve, backend reassigns executor,
  timer-escalates-to-overdue, reclassification-confirmed, proof-step-auto-completes, `:151-170`).
- **Actions:** scenario chip taps set local state only; trigger-event buttons call
  `viewModel.triggerRestoreDebugEvent` immediately; "Apply & Return to Restore" writes a
  `RestoreDebugConfig` and navigates back (`:174-194`).
- **Defaults and ranges:** Solo/Team override defaults to `null` (Auto, i.e. use the feed as-is,
  `:47`).
- **Messages:** dev-facing chip labels only.
- **Failure and status screens; polling:** n/a.
- **Ends as:** not design-level: debug builds only

## Not this workflow
- `DeviceDetailScreen.kt` — the NetBox custody/device-lifecycle screen (LOST / CUSTODIED / IDLE /
  RETRIEVAL_PENDING / RETURNED / carry fee / mark-lost / depreciation), reached from NetBox Home,
  not from any service ticket. Its only cross-link into this workflow is `onViewPickupTicket`
  opening a `NETBOX_PICKUP` drilldown (netbox-recovery), not the swap-during-restore flow covered
  above. Belongs to netbox-recovery.
- `NetBoxDebugScreen.kt` — debug panel for NetBox inventory/custody/order scenarios (carry fee,
  pickup cohorts, device condition, SD waterfall, order cap). No restore/swap content; "swap" is
  mentioned nowhere.
- `NetBoxHomeV2Screen.kt` — NetBox custody home list; `grep -i swap` on the whole 1548-line file
  hits only one unrelated comment ("swaps the card's state line", line 1327). Belongs to
  netbox-recovery.
- `PickupDrilldownContent.kt` — the NETBOX_PICKUP / NETBOX_RETURN "NBREC" device-recovery drilldown
  (pending pickup → in progress → proof submitted → verified/resolved, with its own reward/reject
  banners). This is the CSP returning or recovering a *lost/held* NetBox, not the "swap a faulty
  NetBox during a service ticket" flow documented above. Belongs to netbox-recovery.
- `QualityDrilldown.kt` and `ImpactedConnectionsSheet.kt` — the CSP's own service-quality /
  bonus-eligibility scorecard (installation, recharge, complaint-ratio and rating metrics feeding
  bonus tiers). Seed overlap is only the generic words "resolve"/"complaint"/"ticket" inside metric
  descriptions (e.g. "tat_resolution", "unresolved_complaints"); the screen itself is the CSP's
  quality report, not a service-task drilldown. Belongs to the quality/compensation domain.
- `DrilldownData.kt` — model classes for the Connections/Earnings/Quality/Exposure "assurance
  strip" drilldowns (none is a service-task entity; no `TaskDetail`-shaped data at all).
- `TdsDrilldownScreen.kt`, `TdsHistoryScreen.kt`, `TransferFlowScreen.kt`, `WalletDebugScreen.kt`,
  `WithdrawFlowScreen.kt` — wallet/TDS/transfer screens; no service-ticket content, seed overlap is
  module co-location only.
- `WiomBanner.kt`, `WiomConfirmBottomSheet.kt` — generic shared composables (the Home banner
  renderer; a reusable confirm-sheet pattern used for logout and other destructive confirms). They
  carry no service-task-specific text or logic of their own; the swap/restore screens above use
  their own purpose-built banners and dialogs instead of these.
- `VerificationPendingScreen.kt` (`feature/pickup`) — the NBREC pickup "verification pending" wait
  screen; belongs to netbox-recovery, not this workflow's swap flow.
- `UnreachableQualityWarningSheet.kt` — install-decline quality warning ("आपकी क्वालिटी गिर
  जाएगी..."); belongs to address-to-install.
- `TimerAudioCheckScreen.kt`, `TwoMinFallbackContent.kt` — install-wizard steps (audio/photo
  placement checks, post-install 2-minute connectivity fallback); belong to address-to-install.
- `InstallDrilldownContent.kt` — the INSTALL-family drilldown (booking/slot/technician-assignment
  states). The one piece of it that brushed this workflow's seeds — the ISP-renewal recharge-proof
  claim banner — is a recharge-to-isp-renewal fact (already the subject of its own row in that
  workflow's `csp-app-1` interface read) rather than a service-task-resolution fact; everything
  else in the file is address-to-install states.

## Not read
- `NetBoxSwapHostScreen`'s off-candidate child screens: `NetBoxSwapIntroScreen`,
  `DeviceScannerScreen` (+ `ScanFailModal`/`DevicePickerSheet`), `NetBoxSwapScanSuccessScreen`,
  `NetBoxSwapProcessingScreen`, `NetBoxSwapVerifyingScreen`, `NetBoxSwapPhotoEduScreen`,
  `NetBoxSwapCameraScreen`, `NetBoxSwapPhotoConfirmScreen`, `NetBoxSwapSuccessScreen`,
  `NetBoxSwapNotVerifiedScreen`, `SwapDebugPanel` — each referenced only by name/call-site in
  `NetBoxSwapHostScreen.kt`; none was in this candidate batch.
- `NetBoxSwapViewModel` — the swap flow's state machine (every `on*` handler the screens above
  call into); not in this candidate batch, so transition conditions and the `SwapStep` sequencing
  are reported only as the host screen's `when` wiring shows them.
- All `*_labels_*.json` label files — none was in this candidate batch, so every message above is
  reported by its key (and, where a Hindi string literally appears in a code comment, by that
  text) rather than with a label-file `path:line`.
- `RestoreDrilldownContent.kt`'s `ConnectionDetailsSection`, `ScheduleSection`, `ExecutorSection`,
  `ContactSection` and `ShiftingDrilldownContent.kt`'s `ShiftingConnectionDetailsSection` — shared
  composables imported from `core.common.composables`; only their call sites and the props passed
  in are reported, not their own internals (outside this candidate batch).

## Experiment arms and remote config
- `swapEnabled` (constructor parameter on `TaskDrilldownScreen`, default `false`,
  `TaskDrilldownScreen.kt:231`) — decides whether the kebab menu's "NetBox बदलना है" swap entry
  shows at all (`:750-765`). The actual remote-config flag that feeds this parameter was not opened
  in this batch (a `SwapFeatureFlag`/`SwapFeatureFlagModule` pair exists in the repo per another
  workflow's interface notes, but is outside csp-app-5's candidate list).
- `NetBoxSwapHostScreen`'s scanner mode (`NetBoxSwapHostScreen.kt:60-66`) is `REAL` whenever
  `BuildConfig.DEBUG` is false (every production build); `ALWAYS_FAIL`/`AUTO` mock modes exist only
  in debug builds via `debugCfg.useMockScanner`/`forceScanFail` and are not a production
  configuration value.
