# Interface reading: csp-app-6 (netbox-recovery) — follow-up

Follow-up read per the orchestrator's note: siblings `csp-app-1.md` … `csp-app-5.md` already row the Netbox
home, device detail, custody, pickup, NBREC and earnings screens. This file adds only what those rows lack —
handlers, the calls they make, failure handling, polling — and does not repeat a fact already stated there.

Candidates (`inventory/parts/netbox-recovery-csp-app-6.md`): `NetBoxViewModel.kt`, `CustodyViewModel.kt`,
`PickupFlowViewModel.kt`, `InventoryScreen.kt`, `EarningsDrilldown.kt`, all under
`~/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`.

**`CustodyViewModel.kt`** (384 lines) was read in full and yields no new row: `resolve()`, `dispatch()`,
`onConfirm()` and `handleConfirmFailure()` — including every failure branch (`isNoteRequired`,
`isNotYourDevice`, `isSessionExpired`, `requiresRescan`, the generic-error fallback) and the absence of any
polling — already match, line for line, what csp-app-4's two "Confirm Device Custody" rows state. Not
repeated here.

## Rows

### Interface: CSP app — Device Detail (NetBox, recovery-relevant states): handlers — return / skip-setup / revert-condition / cancel-return
- **Reached from:** Same screen as csp-app-4's "Device Detail" row. This row covers the `NetBoxViewModel`
  handlers and sheets behind four of its CTAs that sibling row named but did not trace into: "वापस करें"
  (`onReturn`/`onInitiateReturn` → `ReturnFlowBottomSheet`), the overflow's "रिटर्न रद्द करें"/Cancel Return
  (`loadCancelReturnPreview` + `CancelReturnBottomSheet`, `DeviceDetailScreen.kt:252-258,479-498`), and two
  CTAs not named in any sibling row at all — "Skip setup" (`device.action.skipSetup`,
  `DeviceDetailScreen.kt:844`) and "Revert condition" (`device.action.revertCondition`, `:967`), each opening
  its own confirm sheet (`showSkipSetupSheet`/`showRevertSheet`, `:532-571`).
- **Shows, and what decides it:** **`initiateReturn(deviceId)`** (`NetBoxViewModel.kt:1282-1313`) — CSP-raised
  return, `IDLE`/`CUSTODIED` → `RETRIEVAL_PENDING`, with `newActions = ["REPORT_CONDITION","CANCEL_RETURN"]`
  so Cancel Return is available immediately (comment cites issue #1357: an earlier version left the
  optimistic action list without it until the next refresh). **`skipSetup(deviceId)`**
  (`:1784-1810`) — `CUSTODIED → IDLE`, frees the device after a recovery with no explanatory comment beyond
  "free up the device"; reached only via the Skip-setup sheet above `device.action.skipSetup`. **`revertCondition(deviceId)`**
  (`:1815-1844`) — `DAMAGED`/`LOST → RETRIEVAL_PENDING` ("the condition was marked in error; device is fine,
  request pickup"); comment notes the backend omits `REVERT_CONDITION` from `allowed_actions` when the
  condition was set by a Wiom-run pickup rather than the CSP, so the CTA's visibility is never inferred from
  state. **`loadCancelReturnPreview(deviceId)`** (`:1851-1866`) is read-only (no `offlineGuard` check) and
  loads the catch-up carry fee before the CSP commits; **`cancelReturn(deviceId)`** (`:2083-2142`) —
  `RETRIEVAL_PENDING → IDLE` or `CUSTODIED`, restore target taken from the server's own `new_state`, never
  defaulted — "a CSP cancelling a fresh box must land back in CUSTODIED, not IDLE" (comment `:2080-2082`).
- **Actions: button → handler → call:** `CancelReturnBottomSheet` (`DeviceDetailScreen.kt:1802-1986`) is a
  single sheet with four mutually exclusive bodies chosen by `previewState`/`state`: **Success** (green,
  "cancelReturn.result.success", one "डन" button → `onDone`, which re-fetches the device); **too-late /
  not-cancellable** (`state is ActionResultState.CancelTooLate` or `preview.cancellable == false` — amber,
  "cancelReturn.result.tooLate" + subtitle, same single "डन" button, **no retry offered by design**: "the
  sheet must refresh, not retry" — a permanently-closed outcome, not a transient failure); **preview error**
  (`previewState is Error` — "cancelReturn.preview.error" + a Primary retry button → `onRetryPreview` →
  `loadCancelReturnPreview` again); **confirm** (the default arm, covers preview-loading *and* a prior
  submit failure together) — subtitle varies by `preview.restoreTo` (`"CUSTODIED"` gets its own copy), an
  amber catch-up-fee note (`cancelReturn.carryFee.note`, `{amt}`) shown only when
  `preview.catchupFeePaise > 0` ("a device in RETRIEVAL_PENDING reads ₹0 in production" — comment
  `:1945-1948`), and a primary "cancelReturn.confirm.cta" button **disabled until the preview has loaded**
  ("confirming blind would agree to a charge the CSP was never shown", `:1967-1969`) → `onConfirm` →
  `viewModel.cancelReturn(deviceId)`. A submit failure (`isFailure`) renders inline in this same arm —
  "cancelReturn.result.failure" — and the CTA simply re-enables for another tap (the sheet does not reset the
  preview). `SkipSetupBottomSheet`/`RevertConditionBottomSheet` (`:2240-2343`, `:2349-...`) are near-identical
  three-state sheets (confirm / loading / success) — confirm → `onConfirm` → `skipSetup`/`revertCondition`;
  on `isFailure` both reuse the **generic, wrongly-scoped label `"return.result.failure"`** inline (not a
  `skipSetup.*`/`revertCondition.*` key, even though each sheet's own success copy *does* use its own key —
  `skipSetup.result.success`/`revert.result.success`). All three sheets' `onDone`/`onDismiss` close the sheet,
  call `viewModel.resetReturnState()`, and reload the device.
- **Defaults and ranges:** None numeric beyond the server-sourced catch-up fee on the Cancel-Return sheet.
- **Messages:** `cancelReturn.confirm.title/.subtitle/.subtitle.custodied/.cta`, `cancelReturn.result.success/.tooLate/.tooLate.subtitle/.failure`,
  `cancelReturn.preview.error`, `cancelReturn.carryFee.note` (`{amt}`), `netbox.error.retry`,
  `skipSetup.confirm.subtitle/.result.success`, `device.action.skipSetup`, `revert.result.success`,
  `device.action.revertCondition`, `return.success.done`, `return.result.failure` (reused, mislabelled, for
  both Skip-Setup and Revert-Condition failures). Label-file `path:line` not opened in this pass (these keys
  were not candidates of any inventory part).
- **Failure and status screens; polling:** `cancelReturn`'s success path has a second, defence-in-depth
  rejection shape: the backend can answer HTTP 200 with a non-null `error_code` (`:2090-2108`) — the comment
  frames this as "the race where the device transitions while the sheet is open", not a normal validation
  failure. `error_code == ERROR_CANCEL_TOO_LATE` maps to the permanent `CancelTooLate` state above; any other
  code maps to the ordinary retryable `Failure("cancelReturn.result.failure")`. If the backend confirms but
  sends a blank `new_state`, the code deliberately **does not guess** a restore state locally and instead
  logs and waits for the next `refreshHome()` to reconcile (`:2109-2114`). No polling in any of the four
  sheets; `delayedRefreshHome()` (`NetBoxViewModel.kt:2190-2195`) is called after every one of these four
  handlers' successes — a fixed 1800 ms wait (not a poll) before `refreshHome()`, timed so the success copy
  has a moment on screen before the home payload replaces it ("fixes B4/B5/B6/B9 race condition"). `refreshHome()`
  (`:2169-2183`) also clears every in-memory `deviceOverrides` entry on each call — the same override map
  csp-app-4 already described for `loadDeviceDetail`'s anti-flicker rule — restoring the backend as
  authoritative; the comment ties this directly to issue #1357 (a stale hand-written action list used to
  shadow the server's real answer for the rest of the session).
- **Ends as:** action: CSP app: return this Netbox; action: CSP app: cancel the return

### Interface: CSP app — Device Detail (NetBox, recovery-relevant states): handlers — pickup confirmation, condition report, mark-lost confirm
- **Reached from:** Same screen. Covers the handlers behind the "यह नेटबॉक्स मैं वापस ले आया" pickup-confirm
  path, the inline condition-report sheet, and the Mark-Lost confirm sheet that csp-app-4/5 named but did not
  trace to their failure handling.
- **Shows, and what decides it:** The CTA's own sheet wiring (`DeviceDetailScreen.kt:324-325,577-611`) shows
  `onDevicePickedUp` opens **`DevicePickupConfirmSheet`** (yes/no only) → Yes → **`DevicePickupFlow`**
  overlay (the scanner→photo→condition→OTP→success→reward flow csp-app-2/3 already documented in detail) →
  its `onComplete` callback (`:602-608`) **ignores the completion parameter entirely** (`onComplete = { _ ->
  ... }`) and unconditionally calls `viewModel.confirmDevicePickedUp(device.id)` — i.e. whether the inner
  flow's actual proof submission (`submitPickup`/`confirmOcrRecovery`) succeeded, failed, or was never
  reached (the no-photo/mock `SUCCESS`→`REWARD` path csp-app-3 flagged), reaching the end of the pickup-flow
  UI is what flips the device locally to `CUSTODIED` — **a second, independent call, decoupled from the
  first one's result.** `confirmDevicePickedUp` itself (`NetBoxViewModel.kt:1748-1776`) reuses the
  `acceptReturn` endpoint ("mock: same action — CSP takes custody") and on success applies
  `CUSTOMER_RECOVERY_PENDING → CUSTODIED` with `newActions = ["SKIP_SETUP"]` — which is what then surfaces
  the Skip-Setup CTA documented in the row above. A separate, **declared-but-dead** sheet,
  `DevicePickedUpSheet` (`DeviceDetailScreen.kt:2122-2234`, its own loading/success/failure states wired to
  `recoveryPickupState`), is defined but never invoked anywhere — its backing flag
  `showDevicePickedUpSheet` (`:148`) is declared and never set `true` — so `confirmDevicePickedUp`'s own
  failure/loading states (`recoveryPickupState.actionResult`) are **not observed by any composable in this
  file**: a direct `acceptReturn` failure here would log but show nothing, since the only live caller
  (`DevicePickupFlow`'s `onComplete`) does not read `recoveryPickupState` at all.
- **Actions: button → handler → call:** The **inline** `ConditionReportBottomSheet` (`:1990-2118`, opened
  from `showConditionSheet`/`loadConditionReport(id)` at `:184-189`) is a **different composable from the
  full-screen `ConditionReportScreen.kt` csp-app-1 already documented** (reached there via
  `NetBoxRoutes.conditionReport(deviceId)`); both call the same `NetBoxViewModel.selectCondition`/
  `submitConditionReport`, but — unlike the full-screen version, whose `when` has no `Failure` arm at all
  (csp-app-1's documented swallow-bug) — **this inline sheet does render a failure line**
  (`isFailure` → `"return.result.failure"`, `:2106-2114`), another case of the generic return-domain key being
  reused rather than a `condition.*` one. `loadConditionReport(deviceId)` (`NetBoxViewModel.kt:1264-1279`)
  seeds `_conditionState` with the device before the sheet renders; a load failure here is logged only, with
  no error state set — the sheet would then render against a `null` device (the "Confirm" CTA stays disabled
  since `selectedCondition` can never be set without a device, so this degrades to inert rather than visibly
  broken). **`submitConditionReport()`** (`:1420-1462`) has a confirmed bug of its own: it defines
  `circumstances = condition` — i.e. it **always sends the condition code as its own circumstances text**,
  never whatever free-form text a CSP might enter. The only setter for that field, `updateCircumstances(text)`
  (`:1416-1418`), updates `_conditionState.circumstances` but **is never called from any UI** (`grep` across
  `feature/netbox/ui` finds zero callers) — the field exists in state and in the ViewModel but has no
  input control wired to it anywhere in the app, and `submitConditionReport()` would discard it even if one
  existed. **`confirmMarkLost(deviceId)`** (`:2025-2069`) reuses `submitConditionReport`'s own backend call
  (`repository.submitConditionReport(deviceId, "LOST", "LOST")`, "the backend transition already exists, so
  no new endpoint is needed") and shares its `_conditionState` — so a confirm-mark-lost failure sets
  `_conditionState.actionResult = Failure(...)`. But the caller, `MarkLostConfirmSheet`
  (`DeviceDetailScreen.kt:447-470`), reads **only** `conditionState.actionResult is InProgress` for its
  `isSubmitting` flag and passes no failure state into the sheet at all (confirmed against the component's
  own file, whose failure-arm note in csp-app-5 — "no explicit failure surface inside this file" — is
  therefore not just that file's choice: the caller never gives it anything to show). **A mark-lost confirm
  failure is silent end to end**: the CTA stops spinning, the sheet stays open with no error text, and
  nothing tells the CSP to retry.
- **Defaults and ranges:** None beyond what's already documented for `ConditionReportScreen`/`MarkLostConfirmSheet`.
- **Messages:** `return.result.failure` (reused for both the inline condition-report sheet's and (nowhere
  shown) mark-lost's failure); `recovery.pickedUp.success/.detail/.confirm/.subtitle` (defined for the dead
  `DevicePickedUpSheet`, unused in the live flow); `condition.damaged/.lost/.confirm.template`,
  `device.action.confirm`. Label-file `path:line` not opened in this pass.
- **Failure and status screens; polling:** As above — the full-screen `ConditionReportScreen` swallows a
  submit failure silently (csp-app-1's bug); the inline `ConditionReportBottomSheet` shows one, inconsistently
  reusing a `return.*` key; `confirmDevicePickedUp` and `confirmMarkLost` failures are each logged
  (`log.e(...)`) but have **no live observer** that renders them — `confirmDevicePickedUp`'s only state
  consumer (`DevicePickedUpSheet`) is dead code, and `confirmMarkLost`'s consumer (`MarkLostConfirmSheet`)
  is never given the failure state. No polling on any of these paths; every success calls
  `delayedRefreshHome()` (1800 ms, not a poll) as in the row above.
- **Ends as:** action: CSP app: accept a self-drop; action: CSP app: mark as lost

### Interface: CSP app — Pickup, Device scanner: handlers — `confirmOcrRecovery` (ACS fast-path)
- **Reached from:** Same screen as csp-app-5's "Pickup, Device scanner" row — a successful real-camera scan
  match there routes straight to `VERIFICATION_PENDING` and, if a frame was captured, calls
  `viewModel.confirmOcrRecovery(ticketId, deviceId, frame, context)`; that sibling row named the call but did
  not open `PickupFlowViewModel.kt` to see what it does or how its failure is handled.
- **Shows, and what decides it:** `confirmOcrRecovery` (`PickupFlowViewModel.kt:140-189`) is explicitly
  documented in its own KDoc as mirroring the **separate** `NbrecOcrViewModel.onOcrMatch` (the NETBOX_PICKUP
  task-drilldown's own OCR flow, fully documented in csp-app-4's "NBREC OCR Device Scan" row) — "the
  dedicated ACS endpoint (not submit-proof) is what BE expects when OCR has already verified the device id."
  It first calls the same best-effort `acknowledgeOrIgnore(ticketId)` as `submitPickup` (swallows 400/409
  `INVALID_CANDIDATE_STATE`), compresses the captured frame to JPEG quality 85 (the OCR fast-path's own
  compression — a different value from `ScannerScreen`'s own frame-capture quality, not checked in this
  pass), uploads it to `netbox-recovery/{ticketId}/front.jpg`, then calls
  `repository.confirmRecoveryViaOcr(ticketId, deviceId, proofUrl)` — a distinct endpoint from both
  `submitPickup`'s `submit-proof` and `NbrecOcrViewModel`'s own `device-recovery-confirmed` ACS call.
- **Actions: button → handler → call:** On success, `morphProofSubmitted(ticketId)` (same optimistic
  `PROOF_SUBMITTED`/`isCspActionable=false` morph `submitPickup` uses) and `_ocrResult.value = Success`. The
  result is observed by `DevicePickupFlow` (`PickupFlow.kt:68-82`): `OcrResult.Success` just resets the
  result and stays on `VERIFICATION_PENDING` (the screen that csp-app-3 already documented as always showing
  "pickup completed" regardless of outcome). `OcrResult.Error` — **for every failure, regardless of the
  `httpCode` the ViewModel captured** — resets the result and falls back to the manual photo flow
  (`state.currentStep = PickupStep.PHOTO_INFO`, `PickupFlow.kt:75-79`); there is no branch on 403 vs 409 vs
  anything else at this call site, even though `PickupFlowViewModel.OcrResult.Error`'s own KDoc documents
  exactly that 3-way split (`:51-55`: 403 = auth/scoping, 409 = state mismatch, other = generic transient)
  and the **sibling `NbrecOcrViewModel`/`NbrecOcrScanScreen` implementation does branch on it** (per
  csp-app-4: 403 → toast + pop to drilldown; 409 → refresh + pop to Home; other → retryable fail modal). The
  two parallel OCR-confirm paths for recovering a device therefore diverge in how a state-mismatch (409, i.e.
  "another agent already resolved this") is handled: the task-drilldown path pops to Home and refreshes;
  this legacy-ticket path quietly offers the same CSP another manual-photo attempt on a ticket that may
  already be settled.
- **Defaults and ranges:** Frame JPEG quality 85 for the OCR fast-path's upload (`code default`,
  `PickupFlowViewModel.kt:150`).
- **Messages:** None of its own — the fallback to `PHOTO_INFO` surfaces through that screen's own copy
  (csp-app-2's "sticker-ID help" rows), not a message owned by this call.
- **Failure and status screens; polling:** No polling. `logScanAttempt(...)` (`:198-237`) is a separate,
  fire-and-forget accuracy-logging call made by the scanner on every attempt (match or not) — "G1: never
  affects the scan" — wrapped in a bare `try/catch` that discards every exception silently; not observed by
  any UI, exists purely for offline analytics on scan accuracy.
- **Ends as:** action: CSP app: work a pickup in the older pickup flow

### Interface: CSP app — Earnings Drilldown (NetBox pickup-fee and carry-fee sections only): handlers — lifetime monthly history
- **Reached from:** Same screen as csp-app-1/csp-app-4's "Earnings Drilldown" rows, which both explicitly
  scoped themselves to the §1 summary row and the §2 Pickup-Fee/Carry-Fee collapsible blocks and called the
  screen's "अब तक की कमाई" (lifetime, month-by-month) card "out of scope... not detailed here." That card
  does carry netbox-recovery money, so it is rowed here.
- **Shows, and what decides it:** A header row (`earnings.tillDate.total`, cumulative net total, months-active
  count) expands to one row per month (`data.cumulativeMonthly`, `EarningsDrilldown.kt:1437-1452`); tapping a
  month row expands it again into a child breakdown (`MonthBreakdownChildContent`, `:1513-1575`) listing five
  categories — installations, recharges, **पिकअप (pickup)**, bonus, **कैरी फ़ी (carry fee)** — each a plain
  server-supplied display string (`month.pickupDisplay`/`month.carryFeeDisplay`) rendered with a dash when
  zero/empty (`dashIfZero`). Pickup renders as a positive (green `+`) row, carry fee as a negative (red `−`)
  row, same `AmountKind` convention as the §1 summary row documented in the sibling rows. All of this comes
  from the same `EarningsData` payload the rest of the drilldown already loaded — there is no separate fetch
  for the lifetime card or for any individual month.
- **Actions: button → handler → call:** Header row tap → toggles the whole list (`outerExpanded`, local
  state only). Each month row tap → toggles that month's own breakdown (`expandedIndex`, local state only,
  one expanded at a time). Neither pickup nor carry-fee line inside a month row is individually tappable —
  no `onClick`/cross-link on `ChildBreakdownRow` — unlike the §2 blocks' per-entry rows, which do cross-link
  to the wallet ledger / Carry-Fee-Detail screen.
- **Defaults and ranges:** None.
- **Messages:** `earnings.tillDate.total`, `earnings.tillDate.monthsActive` (`{months}`),
  `earnings.month.installations`, `earnings.month.recharges`, `earnings.month.pickup`,
  `earnings.month.bonus`, `earnings.month.carryFee`. Label-file `path:line` not opened in this pass.
- **Failure and status screens; polling:** None of its own — this card renders only once
  `state.earningsData != null` has already loaded for the whole drilldown (per the sibling rows' note that
  the host screen gates on data presence rather than this drilldown owning a loading/error state); an empty
  `cumulativeMonthly` list simply shows no month rows under the header, with no empty-state message. No
  polling.
- **Ends as:** action: CSP app: check the wallet and dues

## Not this workflow

- **`InventoryScreen.kt`** (`feature/netbox/.../ui/InventoryScreen.kt`, 356 lines, read in full) — "Surface
  1b," the general all-devices list across every lifecycle bucket, confirming csp-app-2's placement. Its
  `when (uiState)` has **only `Loading` and `Success` arms — no `Error` arm at all** — so a failed initial
  inventory load has no visible branch in this file (not previously noted by csp-app-2, but it changes
  nothing about scope: there is still no recovery-specific handler, filter, or failure behaviour here beyond
  the one incidental "PROBLEM" filter chip and the ordinary device-row tap to Device Detail).

## Not read

- **`NetBoxViewModel.kt`** (2497 lines) — not read cover-to-cover. This pass opened, by targeted line
  reads, every handler reachable from a CTA on the Device Detail screen that a sibling row named but did not
  trace (`initiateReturn`, `skipSetup`, `revertCondition`, `loadCancelReturnPreview`/`cancelReturn`,
  `confirmDevicePickedUp`, `loadConditionReport`/`selectCondition`/`updateCircumstances`/`submitConditionReport`,
  `loadMarkLostPreview`/`confirmMarkLost`, `confirmDeviceReceipt`, `refreshHome`/`delayedRefreshHome`), plus a
  grep sweep for any `delay(`/polling construct (none found beyond the one 1800 ms
  `delayedRefreshHome`). The ~2000 remaining lines (most `trackNetbox`/analytics-only calls, `applyTransition`/
  `applyBatchTransition`'s own internals, the batch-return/condition-report/depreciation/cohort/agent-visit/
  deduction-breakdown handlers already fully covered by siblings) were not re-read line by line.
- **`EarningsDrilldown.kt`** (1957 lines) — only the "अब तक की कमाई" lifetime/monthly-history section
  (roughly lines 1370–1620) was opened for this pass, beyond what csp-app-1/csp-app-4 already covered
  (§1 summary row, §2 Pickup-Fee/Carry-Fee blocks). The rest of the file (installation/recharge/bonus
  sections, network-health strip) remains unread, as already flagged by the sibling rows.
- **`PickupFlowViewModel.kt`** (336 lines) and **`CustodyViewModel.kt`** (384 lines) were each read in full;
  nothing in either was left unread.

## Experiment arms and remote config

None found among this file's candidates beyond what siblings already recorded. `CancelReturnBottomSheet`'s
`ActionResultState.CancelTooLate` and the `error_code`-on-HTTP-200 rejection shape it reads
(`NetBoxViewModel.kt:2090-2108`) are a backend business response, not a client flag or experiment arm, and
carry no `code default` — the client has no local opinion on cancellability without the server's answer.
