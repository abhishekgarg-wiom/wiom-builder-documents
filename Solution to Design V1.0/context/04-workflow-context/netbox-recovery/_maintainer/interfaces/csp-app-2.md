# Interface reading: csp-app-2 (netbox-recovery)

Source: `wiom-csp-app` candidates list at
`/Users/dmw/Claude/wiom-builder-documents-revise/context/_maintainer/runs/2026-10-14-revise-netbox-service/inventory/parts/netbox-recovery-csp-app-2.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`.

## Rows

### Interface: CSP app — NetBox pickup: scan-failed help (step 1)
- **Reached from:** `DevicePickupFlow` (the ported `DevicePickupFlow`, `feature/pickup/.../PickupFlow.kt:56-377`) renders `HelpInfoScreen` when `state.currentStep == PickupStep.HELP_INFO`
  (`PickupFlow.kt:261-264`). The only path into `HELP_INFO` is `ScanFailedDialog`'s "help" button,
  shown after repeated scan failures (`PickupFlow.kt:355-365`: `onHelp` sets `isHelpFlow = true` and
  navigates to `HELP_INFO`). `DevicePickupFlow` itself has three entry points, all gated to a pickup
  task: (1) the Home `NETBOX_RETURN` task card, route `pickup_flow/{ticketId}?customerName=...`
  (`app/.../AppNavGraph.kt:1115-1165`) — the customer's Netbox pickup after plan lapse/exit; (2) the
  NetBox "Accept Return" walk-in path, same route, with `customerName` passed as a nav arg because
  there is no `TaskDetail` to resolve (`AppNavGraph.kt:1117-1123,1138-1142`); (3) an overlay inside
  `DeviceDetailScreen` after `DevicePickupConfirmSheet`'s "yes" (`feature/netbox/.../DeviceDetailScreen.kt:580-606`).
  No separate role gating beyond being the CSP already inside a pickup task.
- **Shows, and what decides it:** shared pickup top bar title `pickup.title` and a 2-step progress
  bar at step 0 (`feature/pickup/.../screens/HelpScreens.kt:42-43`). Headline
  `pickup.legacy.help.scanFailTitle` "Scan didn't work? No worries" (`HelpScreens.kt:46-51`;
  `app/src/main/assets/pickup_labels_v1.0_hi_en.json:410-413`), subtitle
  `pickup.legacy.help.takePhotoForVerify` (`HelpScreens.kt:54-59`; `:414-417`), and three numbered
  instructions `instruction1`/`2`/`3` (`HelpScreens.kt:62-64`; `:418-429`). Nothing here is
  server-driven — the whole screen is static copy plus local nav state.
- **Actions: button → handler → call:** "Take a clear photo of the Net Box" CTA →
  `onTakePhoto` → `PickupFlow.kt:261-264` navigates to `PickupStep.HELP_CAMERA_1`, which opens
  `NetBoxCameraScreen`; the captured frame is stored as `state.helpPhotoUri1` and the flow advances
  to `HELP_ADDITIONAL` (`PickupFlow.kt:266-272`). No network call from this screen itself. Back
  (top-bar `onBack`) → `navigateTo(PickupStep.SCANNER)` (`PickupFlow.kt:144,262`), i.e. back to the
  scanner, not to the fail dialog.
- **Defaults and ranges:** none — no numeric config on this screen. (The scan-fail threshold that
  gates entry, `MAX_SCAN_ATTEMPTS`, lives upstream in the scanner, not read by this file.)
- **Messages:** `pickup.legacy.help.scanFailTitle`: "Scan didn't work? No worries"
  (`pickup_labels_v1.0_hi_en.json:410-413`); `pickup.legacy.help.takePhotoForVerify`: "Take a clear
  photo of the Net Box so we can verify the ID" (`:414-417`); `instruction1`: "Sticker ID on top of
  the Net Box must be clearly visible" (`:418-421`); `instruction2`: "The full Net Box should be in
  the photo" (`:422-425`); `instruction3`: "Photo should not be blurry or taken in the dark"
  (`:426-429`); `pickup.legacy.help.takeClearPhoto` (CTA): "Take a clear photo of the Net Box"
  (`:430-433`). None state that the system has done or will do anything.
- **Failure and status screens; polling:** none on this screen — it has no network call and no
  loading/failure state of its own.
- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — NetBox pickup: sticker-ID help (step 2)
- **Reached from:** same `DevicePickupFlow` host; rendered when `state.currentStep ==
  PickupStep.HELP_ADDITIONAL`, reached only from the previous screen's camera capture
  (`PickupFlow.kt:274-278`: after `HELP_CAMERA_1` returns a photo, `helpPhotoUri1` is set and the
  flow navigates here). Back → `navigateTo(PickupStep.HELP_INFO)` (`PickupFlow.kt:145,276`).
- **Shows, and what decides it:** same top bar, progress bar now at step 1 of 2
  (`feature/pickup/.../screens/HelpScreens.kt:81`). A green "photo saved" acknowledgement row with a
  check-mark (`pickup.legacy.help.photoSaved`, `HelpScreens.kt:84-103`; label at
  `pickup_labels_v1.0_hi_en.json:434-437`) — this only reflects that step 1's camera returned a URI
  (`capturedPhotoUri != null` is implied by reaching this step; the screen does not itself check it
  before showing the row). Headline `stickerCloseup` and subtitle `zoomSticker`
  (`HelpScreens.kt:107-120`; `:438-445`), then two side-by-side `ExampleCard`s — "correct" (green
  check) and "incorrect" (red) — built from `stickerCorrect`/`stickerIncorrect`
  (`HelpScreens.kt:124-127`; `:446-453`).
- **Actions: button → handler → call:** "Take a photo of the sticker ID" CTA
  (`takeStickerPhoto`, `:454-457`) → `onTakeStickerPhoto` → `PickupFlow.kt:280-297` navigates to
  `PickupStep.HELP_CAMERA_2`. That camera's capture (`helpPhotoUri2`) is the one that actually
  triggers the network submit: on photo-captured, the flow sets `isHelpFlow = true`, immediately
  navigates to `VERIFICATION_PENDING` (so the CSP cannot re-capture while uploading), and — only if a
  `PickupFlowViewModel` is present and `helpPhotoUri1` is non-null — calls
  `viewModel.submitPickup(ticketId, photoUri = helpPhotoUri1, backPhotoUri = helpPhotoUri2,
  isOcrVerified = false, context)` (`PickupFlow.kt:280-297`). `submitPickup`
  (`feature/pickup/.../PickupFlowViewModel.kt:64-129`) best-effort acknowledges the candidate
  (`repository.acknowledge`, swallowing 400/409 `INVALID_CANDIDATE_STATE`, `:81,296-298`), uploads
  both photos to `netbox-recovery/{ticketId}/front.jpg` / `back.jpg`
  (`PickupFlowViewModel.kt:83-91`), then calls `repository.submitPickup(ticketId, frontPhotoUrl,
  backPhotoUrl, isOcrVerified=false)` (`:93-98`). On success it optimistically morphs the home task
  card to `currentState = "PROOF_SUBMITTED"`, `isCspActionable = false`
  (`morphProofSubmitted`, `:100,306-316`) and fires the `PICKUP_COMPLETED` analytics event
  (`:101-109`); on failure it sets `SubmitResult.Error` with the parsed HTTP code (`:112-117,324-327`).
- **Defaults and ranges:** none.
- **Messages:** `pickup.legacy.help.photoSaved`: "Net Box photo saved"
  (`pickup_labels_v1.0_hi_en.json:434-437`) — this is the one message on either help screen that
  states the system has done something (saved the photo locally), though it is shown unconditionally
  on entry rather than gated on an actual save check; `stickerCloseup`: "Now take a close-up photo of
  the sticker ID" (`:438-441`); `zoomSticker`: "Zoom in on the sticker ID on the Net Box and take a
  clear photo" (`:442-445`); `stickerCorrect`/`stickerIncorrect` (`:446-453`);
  `takeStickerPhoto` (CTA): "Take a photo of the sticker ID" (`:454-457`).
- **Failure and status screens; polling:** none on this screen itself. The submit it triggers (via
  `HELP_CAMERA_2`) lands on `VerificationPendingScreen` immediately and optimistically, before the
  network call resolves; a failure surfaces later as `SubmitResult.Error` consumed by
  `DevicePickupFlow`'s `LaunchedEffect` (`PickupFlow.kt:85-99`), which sets `state.submitError` but by
  that point the CSP is already past this screen. No polling — one-shot upload + submit.
- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — NetBox: deposit history (custody/SD ledger)
- **Reached from:** Wallet Home → `WalletRoutes.DEPOSIT` CTA
  (`feature/wallet/.../WalletHomeScreen.kt:835`) → `DepositDetailScreen`'s two "View all" footers,
  one per section, which navigate to `WalletRoutes.depositHistory("credit")` or `.depositHistory("money")`
  (`feature/wallet/.../DepositDetailScreen.kt:151,154`; route pattern `wallet_deposit_history?tab={tab}`,
  `feature/wallet/.../navigation/WalletRoutes.kt:24-27`), wired in
  `feature/wallet/.../navigation/WalletNavGraph.kt:107-122` which reads the `tab` arg into
  `initialTab`. No role gating beyond being a CSP in the wallet module.
- **Shows, and what decides it:** the KDoc (`DepositHistoryScreen.kt:43-50`) describes two tabs —
  "NetBox credit" (box-count credits/debits) and "Money transactions" (cash top-ups) — both fed from
  one `/wallet/deposit` ledger (`WalletViewModel.loadDeposit()`,
  `feature/wallet/.../viewmodel/WalletViewModel.kt:552-574`) split by `DepositEntryType.isNetboxEvent`
  (`core/model/.../wallet/WalletModels.kt:415-421`: `DEVICE_ISSUED`, `DEVICE_RETURN_CREDIT`,
  `DAMAGE_CLAIM`, `LOSS_RECOVERY`, `CREDIT_USED`, `DEPOSIT_FORFEITURE`). **But the tab switcher is
  commented out** (`DepositHistoryScreen.kt:61-63,78-86`: "NetBox credit tab hidden until BE ships
  credit event computation") and the list is hard-filtered to `!it.entryType.isNetboxEvent`
  (`:100-102`) regardless of the `initialTab` the caller passed — so the "NetBox credit" view
  (device-issued/returned/damaged/lost/forfeited — the custody-and-loss events this workflow owns)
  is currently unreachable from this screen; only money-side entries (`INITIAL_DEPOSIT`,
  `SECURITY_PAID`, `SETTLEMENT_RELEASE`, `SD_RECONCILIATION_DEDUCTION`, `LOSS_CHARGE_REFUNDED`, …,
  `WalletModels.kt:399-407`) ever render. Empty state: `deposit.empty.subtitle`
  (`wallet_labels_v1.2_hi_en.json:110-113`).
- **Actions: button → handler → call:** tapping a row → `navController.navigate(WalletRoutes.depositTxn(entry.id))`
  (`DepositHistoryScreen.kt:105-107`) → `DepositTxnDetailScreen` (below). Back → `popBackStack()`
  (`:68`). No other actions; no retry affordance on the error arm (`EmptyHistory`, `:96-98,120-123`
  reuses the same empty copy for "no entries" and "load failed" — a CSP cannot tell load failure from
  a genuinely empty ledger).
- **Defaults and ranges:** `initialTab` defaults to `"credit"` (`DepositHistoryScreen.kt:55`) but, per
  above, has no observable effect since the tab UI is disabled.
- **Messages:** `deposit.history.title`: "Deposit history" (`wallet_labels_v1.2_hi_en.json:686-689`);
  `deposit.empty.subtitle`: shown for both empty and error (`:110-113`).
- **Failure and status screens; polling:** `DepositUiState.Loading` → 3 shimmer cards
  (`DepositHistoryScreen.kt:89-94`); `DepositUiState.Error` → same empty-state copy as a genuinely
  empty list, no retry CTA (`:96-98`); no polling — one `loadDeposit()` call on entry
  (`LaunchedEffect(Unit)`, `:59`).
- **Ends as:** action: CSP app: check the wallet and dues

### Interface: CSP app — NetBox: deposit transaction detail
- **Reached from:** a row tap on either the deposit-history screen above or `DepositDetailScreen`'s
  own recent-activity list (`DepositDetailScreen.kt:157`); route `wallet_deposit_txn?entryId={entryId}`
  (`WalletRoutes.kt:31`), wired at `WalletNavGraph.kt:127-139`.
- **Shows, and what decides it:** re-fetches the whole `/wallet/deposit` ledger
  (`WalletViewModel.loadDeposit()`, same call as the history screen) and finds the one entry by id
  (`DepositTxnDetailScreen.kt:79-89`); `NotFound()` if it isn't in the (paginated-less, full) list.
  Hero amount coloured by `entry.txnStatus`/`direction` (`:96-101`); type label via
  `entryTypeLabel(entry.typeLabel)` (`feature/wallet/.../components/WalletComponents.kt:1344-1347`),
  which resolves the server's own `reason_label_key` (wire field `reason_label_key` →
  `DepositEntry.typeLabel`, `core/model/.../WalletModels.kt:380`) and falls back to
  `ledger.type.UNKNOWN` if the key is unresolved or the server sent the literal `"—"`. Detail rows:
  type, date, status (money txns only), payment mode (money txns only, null for NetBox-credit rows),
  transaction id (`DepositTxnDetailScreen.kt:136-166`). Status note banner keyed off `txnStatus`
  (`SUCCESS`/`PENDING`/`FAILED`, `:194-216`).
- **Actions: button → handler → call:** none beyond back (`popBackStack`, `:61`); this is a
  read-only drilldown with no CTA.
- **Defaults and ranges:** none.
- **Messages:** `deposit.txn.detail.title`: "Transaction detail"
  (`wallet_labels_v1.2_hi_en.json:694-697`); `deposit.txn.status.{success,pending,failed}`
  (`:698-709`); `deposit.txn.note.success`: "This transaction is complete." (`:710-713`) — states a
  completed fact; `deposit.txn.note.pending`: "...will complete within 24 hours." (`:714-717`);
  `deposit.txn.note.failed`: "...no money was deducted." (`:718-721`).
- **Failure and status screens; polling:** `DepositUiState.Loading` → 2 shimmer cards (`:72-77`);
  `DepositUiState.Error` or entry-not-found → the same `NotFound()` empty copy (`:82,88,225-240`), no
  retry. No polling.
- **Ends as:** action: CSP app: check the wallet and dues

### Interface: CSP app — NetBox device detail: depreciation-rate explainer (sheet)
- **Reached from:** the "?" affordance inside `MarkLostConfirmSheet` (not itself one of this part's
  candidates), rendered by `DeviceDetailScreen` when a mark-lost preview is `Ready`
  (`feature/netbox/.../DeviceDetailScreen.kt:446-466`). The explainer is only offered
  (`onExplainDeduction` non-null) when `depreciationRates.groups.isNotEmpty()` — the KDoc on the sheet
  itself notes empty groups is "the undeployed state" and the affordance is hidden rather than shown
  empty (`DepreciationRatesSheet.kt:40-48`; `DeviceDetailScreen.kt:462-466`). Rates are fetched
  eagerly on screen entry, not on tap, via `viewModel.loadDepreciationRates()`
  (`DeviceDetailScreen.kt:138`; `NetBoxViewModel.kt:905-911`, `GET` via
  `repository.getDepreciationRates()`).
- **Shows, and what decides it:** title/body/`howMuch` headers (`DepreciationRatesSheet.kt:92-109`;
  `netbox_labels_v1.2_hi_en.json:3098-3109`), then one table per device type/group — heading
  "{type} (MRP {mrp})" (`device.depreciation.group`, formatted, `:3110-3113`), column headers "Age"/
  "Deduction" (`:3114-3121`), and one row per age band with a server-formatted amount string printed
  verbatim (`DepreciationRatesSheet.kt:149-168`). Explicitly documented as computing/re-sorting
  nothing app-side — groups and rows render in server order (`:40-46`).
- **Actions: button → handler → call:** no CTA by design (`:48`) — dismissed only by swipe or
  scrim/back (`onDismiss`, `DeviceDetailScreen.kt:467-469`).
- **Defaults and ranges:** none; every rate shown is server data, no client fallback values.
- **Messages:** `device.depreciation.sheet.title`/`.body`/`.howMuch`
  (`netbox_labels_v1.2_hi_en.json:3098-3109`); `device.depreciation.group`,
  `device.depreciation.col.age`, `device.depreciation.col.deduction` (`:3110-3121`); age-band labels
  `device.depreciation.band.0_1`/`1_2`/`2_3`/`3plus` (`:3122-3137`).
- **Failure and status screens; polling:** no loading/error state of its own — if the fetch fails
  silently (`result.onSuccess` only, no `onFailure` arm, `NetBoxViewModel.kt:906-910`) `depreciationRates`
  simply stays at its empty default and the "?" affordance that would open this sheet never appears.
  No polling.
- **Ends as:** action: CSP app: mark as lost

### Interface: CSP app — NetBox: raise a dispute (dispute form)
- **Reached from:** `NetBoxRoutes.DISPUTE_FORM` (`"netbox_dispute_form"`, no path/query args,
  `NetBoxRoutes.kt:77`), navigated to from the loss-feed cards' "dispute" CTA
  (`LossFeedScreen.kt:85-96`, both the `CUSTODY_AGE_BAND` and `NON_RECOVERY_FLAT` loss-path variants)
  and from `SettlementDetailScreen`'s "raise dispute" CTA (`SettlementDetailScreen.kt:71`). Because
  the route carries **no liability/device identifier**, the opened screen cannot know which specific
  charge the CSP is disputing (see "Shows" below) — also reachable from the debug menu
  (`NetBoxDebugScreen.kt:261`).
- **Shows, and what decides it:** title `dispute.form.title` "Raise a dispute"
  (`DisputeFormScreen.kt:71-76`; `netbox_labels_v1.2_hi_en.json:1970-1973`). The "what you're
  disputing" target card is **not wired to any real charge** — its body is the literal label
  `dispute.form.targetExample`, whose own key name and content ("NB-00891 · Not recovered from
  customer · ₹200") show it is placeholder/example copy, not a value substituted from a server
  response or a nav arg (`DisputeFormScreen.kt:128-150`; `netbox_labels_v1.2_hi_en.json:1974-1981`).
  Four fixed, mutually-exclusive reason radio options (`dispute.form.reason1..4`,
  `DisputeFormScreen.kt:153-179`; `:1986-2001`), defaulting to reason1 selected
  (`DisputeFormScreen.kt:68`). A free-text field below (`moreInfo`, no min/max length enforced,
  `:69,222-252`). A fixed notice stripe stating the dispute will be excluded from settlement with a
  7-day decision window (`dispute.form.notice`, `:255-279`; `:2010-2013`).
- **Actions: button → handler → call:** "Submit dispute" CTA → always enabled (no validation gate on
  reason/text) → `viewModel.trackDisputeSubmitted("", selectedReason)` (an **empty string** for the
  execution/liability id — analytics-only, no claim is actually submitted to any backend endpoint)
  → `navController.navigate(NetBoxRoutes.DISPUTE_PENDING) { popUpTo(DISPUTE_FORM) { inclusive = true } }`
  (`DisputeFormScreen.kt:81-91`). There is no repository call on this screen at all — "submit" is
  purely a client-side navigation plus an analytics event.
- **Defaults and ranges:** `selectedReason` defaults to `dispute.form.reason1` (`:68`); no min/max on
  the free-text field.
- **Messages:** `dispute.form.title`: "Raise a dispute" (`:1970-1973`); `dispute.form.targetTitle`:
  "What you're disputing" (`:1974-1977`); `dispute.form.targetExample` (placeholder, see above,
  `:1978-1981`); `dispute.form.reasonTitle`: "Why" (`:1982-1985`); `reason1`: "NetBox was recovered —
  wrong entry" (`:1986-1989`); `reason2`: "Wrong NetBox ID" (`:1990-1993`); `reason3`: "Wrong condition
  classification" (`:1994-1997`); `reason4`: "Other (describe)" (`:1998-2001`); `dispute.form.notice`:
  "Dispute will be recorded. Excluded from settlement. Decision in 7 days." (`:2010-2013`) — states
  what the system will do; `dispute.form.cta`: "Submit dispute" (`:2014-2017`).
- **Failure and status screens; polling:** none — there is no network call to fail.
- **Ends as:** not design-level: reachable only from the debug panel and from screens that are themselves reachable only from it; it sends nothing to any server and shows a fixed example charge

### Interface: CSP app — NetBox: dispute under review
- **Reached from:** lands only after `DisputeFormScreen`'s submit, with `popUpTo(DISPUTE_FORM)` so
  back from here returns past the form (`DisputeFormScreen.kt:85-87`). Route
  `NetBoxRoutes.DISPUTE_PENDING` (`NetBoxRoutes.kt:78`).
- **Shows, and what decides it:** **every value on this screen is a hardcoded literal in the
  composable or the label file — none of it reflects the dispute just submitted.** The device id row
  reads the literal string `"NB-00891"` (`DisputePendingScreen.kt:104`); the "due (held)" amount is
  the literal `"₹200"`, struck through (`:107-120`); the reason row renders the fixed label
  `dispute.pending.reasonValue` = "NetBox was recovered" regardless of which of the 4 reasons the CSP
  actually picked (`:123-126`; `netbox_labels_v1.2_hi_en.json:2038-2041`); the "filed" date is the
  fixed label `dispute.pending.filedValue` = "15 May 2026" (`:128-131`; `:2046-2049`), not today's
  date or the actual submission time. A 3-step timeline (raised → ops reviewing → decision) with
  fixed step times `step1Time`/`step2Time` ("15 May · 11:20 AM" / "15 May · 2:00 PM",
  `:2066-2069,2070-2073`) and step3 reading "Decision · by 22 May at latest" (`:2078-2081`) — a date
  that does not derive from any 7-day-from-submission computation visible in this file.
- **Actions: button → handler → call:** none — back only (`ModuleHeader.onBackClick =
  navController.popBackStack()`, `DisputePendingScreen.kt:58-60`). No retry, no cancel-dispute, no
  refresh.
- **Defaults and ranges:** none (all literals, as above).
- **Messages:** `dispute.pending.title`: "Dispute · under review" (`:2018-2021`);
  `dispute.pending.bannerTitle`: "Under review" (`:2022-2025`); `dispute.pending.deviceLabel`:
  "NetBox" (`:2026-2029`); `dispute.pending.amountLabel`: "Due (held)" (`:2030-2033`);
  `dispute.pending.statement`: "Will not be included in settlement until review completes."
  (`:2050-2053`) — states what the system will do; `dispute.pending.deadlineNote`: "Decision in 7
  days." (`:2054-2057`).
- **Failure and status screens; polling:** none — static screen, no network call, no polling for an
  updated dispute outcome.
- **Ends as:** not design-level: reached only after the debug-only dispute form; every value on it is fixed text

### Interface: CSP app — NetBox: risk-triggered escalation notice (F7 · W7)
- **Reached from:** route `NetBoxRoutes.ESCALATION_NOTICE` (`NetBoxRoutes.kt:75`). **No production
  tap-through entry point exists in this codebase** — the only call site found is the debug menu
  (`NetBoxDebugScreen.kt:260`), and the nav-graph composable's own comment says it is "Triggered by
  debug event 'Escalation triggered (W7)' or by future backend signal when unresolved dues exceed
  MAX(₹5k, MIN(50% SD, ₹10k))" (`NetBoxNavGraph.kt:325-328`) — i.e. the real trigger (a backend
  push/flag) is not yet wired.
- **Shows, and what decides it:** title `escalation.title` "Notice" (`EscalationNoticeScreen.kt:81-84`;
  `netbox_labels_v1.2_hi_en.json:1918-1921`). All copy below is static (no server-fed fields on this
  composable) — a negative banner ("Capacity expansion paused" / "Outstanding dues exceed the
  threshold", `:122-162`; `:1922-1929`), a "what happened" card interpolating a fixed string `"15,000"`
  into `escalation.whatHappenedBody` (`EscalationNoticeScreen.kt:174-179`: `WiomLabels.format(...,
  mapOf("n" to "15,000"))` — the amount is a hardcoded literal, not a bound value), a "what's still
  running" card (3 fixed status rows, 2 positive/1 negative, `:184-200`), and a "what's next" card
  (`:202-225`).
- **Actions: button → handler → call:** primary CTA "Top up now" → `onTopUpClick` →
  `viewModel.trackEscalationTopupTapped("")` (empty-string arg, analytics only) → navigate to
  `NetBoxRoutes.SD_TOPUP` (`EscalationNoticeScreen.kt:61-65,89-94`). Secondary CTA "View settlement
  details" → `onSettlementClick` → `viewModel.trackEscalationSettlementTapped("")` → navigate to
  `NetBoxRoutes.SETTLEMENT_DETAIL` (`:66-69,96-101`). Both only navigate; neither fetches or submits
  anything from this screen.
- **Defaults and ranges:** the "₹15,000" dues figure and the "MAX(₹5k, MIN(50% SD, ₹10k))" threshold
  are design-time constants in the KDoc/copy, not read from any config or response on this screen.
- **Messages:** `escalation.title`: "Notice"; `escalation.bannerTitle`: "Capacity expansion paused";
  `escalation.bannerSub`: "Outstanding dues exceed the threshold"; `escalation.whatHappenedBody`:
  "Over the last 30 days your outstanding dues hit ₹{n}, above the safety threshold. New NetBoxes
  can't be sent right now." (states a system fact, with `{n}` always "15,000" here);
  `escalation.row1`/`2`: "All existing connections continue" / "Commission and payouts continue"
  (positive, states system behaviour); `escalation.row3`: "New NetBox orders are paused" (negative,
  states system behaviour); `escalation.nextBody`: "Top up within 15 days or run early settlement to
  clear dues. SD may be touched at settlement." (all at `netbox_labels_v1.2_hi_en.json:1918-1969`).
- **Failure and status screens; polling:** none — static screen, no network call, no polling.
- **Ends as:** not design-level: reachable only from the debug panel; its figures are fixed text

### Interface: CSP app — NetBox: missing netboxes (गुम हुए नेटबॉक्स cohort list)
- **Reached from:** the NetBox Home "lost" attention card, `onLost` →
  `navController.navigate(NetBoxRoutes.missingNetbox())`
  (`feature/netbox/.../NetBoxHomeV2Screen.kt:1403`), and from the deduction-breakdown screen's "see
  all lost netboxes" link, landing on the `LOST` tab specifically
  (`DeductionBreakdownScreen.kt:316`, using `NetBoxRoutes.MISSING_TAB_LOST`). The home card itself is
  gated on `attention_counts.lost_recovery_pending` (`lostCount`,
  `NetBoxHomeV2Screen.kt:213-214,273,288`) being > 0, and the "upcoming" (about-to-be-marked-lost)
  cohort tab is further hidden unless `attention_counts.carry_fee_pending_visible` is true
  (`NetBoxViewModel.kt:359-375`, `hidePendingCohort()`).
- **Shows, and what decides it:** title `netbox.v2.lost.title` "Missing netboxes"
  (`MissingNetBoxScreen.kt:40`; `netbox_labels_v1.2_hi_en.json:2678-2681`), rendered by the shared
  `CohortListScreen` (`feature/netbox/.../ui/CohortListScreen.kt:63-150+`): a row of tab chips (one
  per server-declared cohort, each with its own live count) above a list of device rows for the
  active tab; row label, empty-title and empty-subtitle all travel as server-sent label keys per
  `CohortTab` (`CohortListScreen.kt:50-58`). Loaded via `viewModel.loadMissingNetBoxes()` →
  `repository.getMissingNetBoxes()` (`GET /netbox/missing`) (`NetBoxViewModel.kt:338-358`). **`GET
  /netbox/missing` is 404 on QA as of 2026-09-09**, and the KDoc on `loadMissingNetBoxes()` notes the
  repository "no longer masks that with placeholder cohorts" — the failure arm is the live path on
  QA today (`NetBoxViewModel.kt:332-336`).
- **Actions: button → handler → call:** tapping a chip → `onSelectTab` → `viewModel.onCohortTabSelected(index)`
  (`MissingNetBoxScreen.kt:43`; `NetBoxViewModel.kt:419-423`) — local tab switch, no new network
  call (all tabs' devices arrive in the one `getMissingNetBoxes()` response). Tapping a device row →
  `onDeviceClick` → `navController.navigate(NetBoxRoutes.deviceDetail(deviceId))`
  (`MissingNetBoxScreen.kt:47-49`) — same device-detail exit every other NetBox list uses, per
  `CohortListScreen`'s own doc comment (`CohortListScreen.kt:60`). A deep-linked `initialTabKey`
  (e.g. from the deduction-breakdown link) selects the landing tab once per screen instance via
  `onMissingTabRequested` (`MissingNetBoxScreen.kt:33-35`; `NetBoxViewModel.kt:392-398,406-417`) —
  honoured once, so popping back from a device row does not undo a tab the CSP chose by hand.
- **Defaults and ranges:** landing tab defaults to "the server's first cohort" when no `initialTabKey`
  is supplied (`MissingNetBoxScreen.kt:25-26`); an unrecognised requested tab key logs an error and
  keeps the current default rather than guessing (`NetBoxViewModel.kt:413-416`).
- **Messages:** `netbox.v2.lost.title`: "Missing netboxes" (`:2678-2681`); error-arm copy
  `netbox.cohort.error.title`: "Could not load this list" and `.subtitle`: "Please try again in a
  moment" (`netbox_labels_v1.2_hi_en.json:3150-3157`) — deliberately not the default "showing last
  data" empty copy, because (per `CohortListScreen.kt:116-124`) there is no last data to fall back to.
- **Failure and status screens; polling:** `CohortListUiState.Loading` → centred spinner
  (`CohortListScreen.kt:103-110`); `CohortListUiState.Error` → `EmptyError` with a retry CTA →
  `onRetry` → `viewModel.loadMissingNetBoxes()` again (`CohortListScreen.kt:113-125`;
  `MissingNetBoxScreen.kt:44`) — the comment at `CohortListScreen.kt:116-118` states this is "the arm
  a tester hits" since both cohort endpoints 404 on QA today. No polling — one fetch per screen
  entry/retry.
- **Ends as:** action: CSP app: open the Netbox tab

### Interface: CSP app — Exit status (timeline) — added by the author, 2026-10-15
- **Reached from:** route `EXIT_STATUS` (`wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:860-890`): from the voluntary-exit entry when an exit is already in progress or just declared (`AppNavGraph.kt:811-856`; that entry sits behind the remote flag `exit_os_enabled`, false by code default, `core/data/.../featureflags/ExitFeatureFlag.kt`), or the deep link `exit/status` (`core/common/.../navigation/DeepLinkRouter.kt:405-414`), which no flag gates. Listed under "Not this workflow" by the pass-1 reader; added because at S6 it states what happened to the CSP's money (round 2 grade lead P3-L2).
- **Shows, and what decides it:** class, headline, the S0–S6 timeline and, at S6, a final-status line (`feature/home/.../ui/ExitStatusScreen.kt:87-125`). All text is server-rendered: Exit OS's app status (`csp-exit-service/.../api/ExitController.java:89-94`, any exit not at S0; `api/status/ExitStatusViewMapper.java:18-24`, final status only at S6) rendered by the CSP gateway from fixtures (`csp-gateway-service/src/main/java/in/wiom/gateway/exit/status/ExitStatusRenderer.java:35-38, 70-79`; `src/main/resources/exit-status/EXIT_COMPLETE.json`): CLEAN "फाइनल स्टेटस: क्लीन", RESIDUAL_DUE "फाइनल स्टेटस: बकाया", WRITTEN_OFF "फाइनल स्टेटस: माफ" (waived); the S6 step note "आप सिस्टम से हटा दिए गए हैं · हिसाब-किताब जारी रह सकता है" (removed from the system; accounts may continue).
- **Actions: button → handler → call:** abort, only while the exit is abortable (`ExitStatusScreen.kt:132-138, 263-277`), an exit-workflow action; back.
- **Defaults and ranges:** none.
- **Messages:** the final-status line; Exit OS writes WRITTEN_OFF for every exit that completes today (`csp-exit-service/.../application/impl/ExitServiceImpl.java:580-600`).
- **Failure and status screens; polling:** a not-found answer (no exit, or aborted) sends the CSP back or home (`AppNavGraph.kt:866-882`). No polling read.
- **Ends as:** action: CSP app: open the exit status

## Not this workflow
- `DeclineConfirmedScreen.kt` (`feature/home/.../drilldowns/install/`) — install-booking
  decline/cancel confirmation ("S4 · Exit recorded" for a booking, not a device); address-to-install,
  not netbox-recovery.
- `DeliveryConfirmScreen.kt`, `DeliveryConfirmedScreen.kt` (`feature/netbox/.../ui/`) — confirming
  receipt of a newly **dispatched** netbox order from the warehouse (device ordering, inbound stock);
  the opposite direction from this workflow's pickup/return.
- `DevicePickerSheet.kt`, `ManualEntrySheet.kt`, `NetBoxSwapBridgeScreen.kt`,
  `NetBoxSwapErrorScreen.kt`, `NetBoxSwapIntroScreen.kt`, `NetBoxSwapNotVerifiedScreen.kt`,
  `NetBoxSwapPhotoConfirmScreen.kt` (`feature/netbox/.../ui/swap/`) — all screens of the NetBox
  **swap** flow for an active `RESTORE` service ticket (replacing a faulty device while the
  connection continues); this is device custody mid-service, not the end-of-service pickup/return/
  loss/carry-fee/SD-refund this workflow covers.
- `ExecutorAssignedScreen.kt` (`feature/home/.../drilldowns/install/`) — install-task executor
  assignment acknowledgement; address-to-install.
- `ExitInitiateScreen.kt`, `ExitStatusScreen.kt` (`feature/home/.../ui/`) — the CSP's own voluntary
  **platform exit** (Exit OS S0–S6 offboarding, abort window, timeline). A CSP exit is one of the
  triggers this workflow's pickup task can follow, but these two screens show only the exit process
  itself (consequences, double opt-in, S0–S6 timeline, abort) — no netbox/pickup content appears on
  either. (Author, 2026-10-15: `ExitStatusScreen` is now a row above, for its S6 final-status line.)
- `ExitReasonSheet.kt` (`feature/home/.../drilldowns/install/`) — despite the name, this is the
  install-booking **decline-reason** sheet (`GET /install/candidates/{id}/decline-reasons`), not a
  CSP-exit or netbox screen.
- `F1OpportunityCard.kt` (`feature/home/.../strip/drilldowns/`) — new-connection capacity/opportunity
  card (demand-allocation) plus its companion `NetBoxAvailabilityCard`/`DepositTopUpCard` for
  **ordering new** boxes to grow; growth/device-ordering, not recovery.
- `FpvStatusScreen.kt`, `FpvUnderReviewScreen.kt` (`feature/home/.../ui/`) — Integrity/FPV
  enforcement-contest surfaces (Enforcement OS Part B); a different wallet "dues" reason
  (`FPV_OVERFLOW`) from this workflow's `NETBOX_SECURITY_OVERFLOW`/`CARRY_FEE_OVERFLOW`/
  `NETBOX_LOSS_OVERFLOW`, and a separate workflow.
- `IncidentBlockCard.kt` (`feature/home/.../ui/feed/`) — generic home-feed incident banner (any
  batch of blocked tasks), not specific to netbox custody/loss.
- `InstallStateBanner.kt` (`feature/home/.../drilldowns/install/`) — install-task status banner;
  address-to-install.
- `InventoryScreen.kt` (`feature/netbox/.../ui/`) — "Surface 1b", the general all-devices inventory
  list across every lifecycle bucket (most buckets are not recovery-related); the one `PROBLEM`
  (lost/damaged) filter chip is incidental to an otherwise general-purpose screen, and the
  recovery-specific cohort views live in the separate `CohortListScreen`/`MissingNetBoxScreen` kept
  above.
- `LedgerExportScreen.kt` (`feature/wallet/.../ui/`) — legacy/old wallet money-transaction history
  (search + export of the pre-ledger wallet feed); general wallet history, not custody/loss-specific.
- `LogoutConfirmDialog.kt` (`feature/home/.../ui/`) — generic app logout confirmation.
- `LowBalanceDialog.kt` (`feature/netbox/.../ui/components/`) — insufficient-wallet-balance dialog
  for placing a **new** netbox order; device ordering, not recovery.
- `NetBoxConfirmSheet.kt` (`feature/home/.../drilldowns/install/`) — "NetBox-held" interstitial shown
  when a CSP declines an install job for `DEVICE_UNAVAILABLE` while already holding boxes;
  address-to-install, not recovery.

## Not read
None — every one of the 32 candidates in the inventory part was opened in full, along with the
relevant ViewModel(s) (`NetBoxViewModel`, `WalletViewModel`, `PickupFlowViewModel`), navigation
graphs (`AppNavGraph.kt`, `NetBoxNavGraph.kt`, `WalletNavGraph.kt`), route tables (`NetBoxRoutes.kt`,
`WalletRoutes.kt`), models (`WalletModels.kt`), and label files, to decide each row above or its
exclusion reason.

## Experiment arms and remote config
None found in this candidate set. The one gate that decides whether a screen is reachable at all —
`attention_counts.carry_fee_pending_visible` for the Missing-Netbox "upcoming" cohort tab
(`NetBoxViewModel.kt:359-375`) — is a server response field, not a client experiment flag or remote
config value, so it carries no client-side `code default`. The escalation-notice trigger
(`NetBoxNavGraph.kt:325-328`) is described as a future backend signal with no client flag yet wired.
