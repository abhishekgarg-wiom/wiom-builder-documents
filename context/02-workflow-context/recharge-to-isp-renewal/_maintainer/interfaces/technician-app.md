# Interface reading: technician-app (recharge-to-isp-renewal)

Source: `Technician-App` candidates list at
`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/interfaces/parts/recharge-to-isp-renewal-technician-app.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/Technician-App/`.

## Rows

### Interface: Technician app — Customer Details (S11, install wizard)
- **Reached from:** Install wizard route `s11` (`InstallationScreen.kt:14`), positioned right before
  `s15` in the fixed `flowOrder` (`InstallationScreen.kt:39-43`). No role gating in this file beyond
  being on the active install task.
- **Shows, and what decides it:** customer name param, falling back to label "कस्टमर"/"Customer"
  (`CustomerDetailsScreen.kt:84`); mobile from `vm.customerMobile` (sourced from
  `savedStateHandle["customerMobile"]`, `InstallationViewModelNew.kt:129`), row hidden when blank
  (`CustomerDetailsScreen.kt:148-159`); address from `vm.taskDetail?.streetHomeAddress()`
  (`:163-175`); speed row shows the literal text `"100 Mbps"` — not read from any server field or
  config (`:177-193`); Aadhaar front/back images resolved via a presigned view-url GET
  `/file-upload/csp/{cspId}/view-url?key=…`, minted by `vm.resolveAadhaarViewUrls()`
  (`InstallationViewModelNew.kt:1218-1262`; comment at `CustomerDetailsScreen.kt:89-108`).
- **Actions:** "ISP अकाउंट बनायें"/"Create ISP Account" button → sets `showIspEducation = true`,
  opening the next row's screen as a full-screen overlay in place
  (`CustomerDetailsScreen.kt:276-301`); its `onNext` closes the overlay and calls the host `onNext`,
  which per the doc-comment opens "the ISP method bottom sheet on this screen"
  (`:66-76,295-298` — that bottom sheet/S16 `IspForm` was not a seed-matched candidate and was not
  opened). Aadhaar-download icon → `AadhaarDownloader.downloadAadhaarToDeviceStorage`
  (`:221-236`), unrelated to this workflow.
- **Defaults and ranges:** none tied to recharge/ISP; the "100 Mbps" speed text is a hard-coded
  literal, not a default pulled from config (`:181`).
- **Messages:** `"ISP अकाउंट बनायें" / "Create ISP Account"` (`CustomerDetailsScreen.kt:278`) —
  describes the action about to be taken (create the ISP account), not a completed-action message.
- **Failure and status screens; polling:** none on this screen itself.
- **Ends as:** not design-level: an install wizard step owned by address-to-install

### Interface: Technician app — ISP Recharge Brief (S15, install wizard, "PayG education #2")
- **Reached from:** Opened as an overlay by the previous row's "Create ISP Account" CTA
  (`CustomerDetailsScreen.kt:279,291-301`); also a standalone wizard route `s15`
  (`InstallationScreen.kt:18`, ordered right after `s11` at `:40-41`). `RouteScreenMapper` names this
  route `install_isp_recharge_audio` for analytics (`RouteScreenMapper.kt:81`).
- **Shows, and what decides it:** plays a bundled asset MP3 `img/isp_recharge.mp3` via `MediaPlayer`
  (`IspRechargeAudioScreen.kt:70-87`); a progress bar is driven off the MediaPlayer's real duration
  and its `onCompletionListener`, not a fixed timer (`:62-97`); title text is the hard-coded literal
  "कस्टमर का 30 दिन, 100 Mbps का ISP रिचार्ज करें" / "Recharge the connection's 30-day, 100 Mbps ISP
  plan" (`:120-127`) — the "30-day / 100 Mbps" plan terms are literals in this screen, not read from
  any server field, product config, or the view model (both `vm` and `customerName`/`customerMobile`
  params are unused — `@Suppress("UNUSED_PARAMETER")`, `:56-58`).
- **Actions:** "ठीक है"/"Got it" tertiary button, revealed only once `audioComplete` is true (set by
  the MediaPlayer completion callback, never by a timeout) → `onNext` (`:154-168`), which (per the
  caller, `CustomerDetailsScreen.kt:295-298`) closes this overlay and proceeds to the ISP account
  method step. `BackHandler`/`onClose` also wired (`:99`).
- **Defaults and ranges:** `audioDurationMs` defaults to `10_000f` until the real MediaPlayer
  duration is read (`:65,85`).
- **Messages:** `"ठीक है" / "Got it"` (`:163`) — a dismissal label, asserts no system action.
- **Failure and status screens; polling:** MediaPlayer setup is wrapped in `runCatching`
  (`:71-84`); if it throws, `mp` is `null`, the completion listener never fires, `audioComplete`
  stays `false`, and the "Got it" CTA never appears — no explicit error UI, retry, or timeout
  fallback for this case (`:70-88,132-169`).
- **Ends as:** action: Technician's app: play the ISP renewal brief

### Interface: Technician app — Restore ticket drilldown, Connection-details section (service ticket)
- **Reached from:** Home task-list card tap on a RESTORE/service ticket → route
  `restore_drilldown/{taskId}/{unseenCount}` (`TechnicianNavHost.kt:84,117`); named
  `restore_drilldown` for analytics (`RouteScreenMapper.kt:28,56`). No extra role gating seen beyond
  being the assigned technician. Traced here from the `restore_labels_v1.0_hi_en.json` candidate via
  its one confirmed consumer, `ConnectionDetailsSection.kt`, embedded in `RestoreDrilldownScreen.kt`.
- **Shows, and what decides it:**
  - §3 Briefing issue-type text: dynamic key `"issue.$issueTypeEnum"`, where `issueTypeEnum` =
    `connectionInfo.secondarySubtype` (home-drilldown API) falling back to `detail.issueType`
    (restore API) (`RestoreDrilldownScreen.kt:260-266,324-335`). When the ticket's subtype is
    `RECHARGE_DONE_NO_INTERNET` this resolves to restore_labels' `"Recharge Done, No Internet."`
    (`restore_labels_v1.0_hi_en.json:674-676`) — the customer's recharge succeeded but service is
    still down, which is this workflow's lapse/restore path. If the label lookup fails, the raw
    `detail.issueType` string is shown instead (`:263-264,330-332`).
  - §4c Connection-details section (`ConnectionDetailsSection.kt:24-60`): device id and masked
    customer phone, plus **one** ISP-portal identifier row chosen by `ispIdentifierType` from the
    home-drilldown API — `USERNAME`→"Username", `MAC_ID`→"MAC ID", `IP_ADDRESS`→"IP Address", else
    the generic "ISP ID" label with an empty value (`:29-37`). Field source priority: home-drilldown
    `connectionInfo` first, restore-API `detail` as fallback (`:26-30`, repository wiring in
    `RestoreDrilldownRepository.kt:58-68`). Blank values render as the placeholder
    "Not available yet — refreshing" (`ConnectionDetailsSection.kt:64`, label
    `restore_labels_v1.0_hi_en.json` `connection.value.pending`, ~line 659).
- **Actions:** none specific to the ISP-identifier rows — `ConnectionRow` is a static display, no
  tap handler (`ConnectionDetailsSection.kt:62-85`). The section's own label file (`connection.hint`,
  `restore_labels_v1.0_hi_en.json` ~lines 663-664) describes "Tap the copy icon to copy" and a
  "Copied to clipboard" toast (`connection.copy.toast`), but neither `connection.hint` nor
  `connection.copy.toast` nor `connection.call.label` is referenced anywhere in the Kotlin source —
  no copy icon exists in the composable that was read; the hint/toast text is unused dead label data
  describing an affordance that isn't wired up in this snapshot.
  Sticky-CTA for the whole drilldown (same screen, not specific to this section): state-driven
  resolve action → `ResolveConfirmSheet` → `viewModel.triggerVerification()`
  (`RestoreDrilldownScreen.kt:543-584`, `RestoreDrilldownViewModel.kt:174-191`).
- **Defaults and ranges:** none.
- **Messages:** `issue.RECHARGE_DONE_NO_INTERNET`: "Recharge Done, No Internet."
  (`restore_labels_v1.0_hi_en.json:674-676`) — states a completed customer action (recharge done)
  and a current system/connectivity state (no internet), both as diagnostic context, not as a
  confirmation of what the app itself did. `connection.value.pending`: "Not available yet —
  refreshing" (~line 659).
- **Failure and status screens; polling:** `getConnectionInfo` swallows any exception and returns an
  empty `ConnectionInfo()` (`RestoreDrilldownRepository.kt:50-99`), so a home-drilldown-API failure
  silently blanks every row in this section (shown as the "Not available yet" placeholder) rather
  than surfacing an error; no retry and no polling for this section specifically.
- **Ends as:** not design-level: a restore task screen owned by service-task-to-resolution

### Interface: Technician app — PayG brief (install wizard) (added by the author, 2026-10-10)
- **Reached from:** the install wizard's PayG step before the payment checklist (`InstallationNavGraph.kt:202-211`).
- **Shows, and what decides it:** an audio brief and "{N} days of net starting now", N from the install task's free-internet days, 2 if missing; the deposit amount, ₹300 if missing (`PaygSystemInfoScreen.kt:58-70,160-170`).
- **Actions: button → handler → call:** "Got it" after the audio → the payment checklist.
- **Defaults and ranges:** 2 days and ₹300 (code defaults).
- **Messages:** "N days of net starting now" — **states what the system does**; the first plan's length comes from the booking service, not this field.
- **Failure and status screens; polling:** none.
- **Ends as:** action: Technician's app: play the PayG brief

## Not this workflow
- `IvrFeatureFlag.kt` (`core/network/.../ivr/IvrFeatureFlag.kt` and
  `feature/installation/.../ivr/IvrFeatureFlag.kt` — two separate interfaces/impls, one used by
  `feature/installation`'s own `IvrService`, the other by `feature/home`'s drilldown view models
  including `RestoreDrilldownViewModel`) and `SwapFeatureFlag.kt`/`SwapFeatureFlagModule.kt`: these
  are remote-config gates, not screens. Listed under remote config below.
- `InstallationScreen.kt`: a route-id enum + fixed `flowOrder` list, not a screen itself — it only
  supplies step ids (`s11`, `s15`) and ordering used as evidence in the rows above.
- `RouteScreenMapper.kt`: an analytics route→screen-name lookup table, not a screen — used above only
  to confirm `s15`'s analytics name.
- `home_labels_hi_en.json` — the specific recharge/renewal/wallet/payout/claim keys this file was
  matched on (`reason.RENEWAL_DUE`, `reason.RENEWAL_OVERDUE`, `reason.INSTALL_CLAIM_EXPIRING`,
  `cta.claim`, `batch.recharge.title`, `task.type.recharge`, `menu.wallet`,
  `ci.support.per_recharge`) have **zero** matches anywhere in the app's Kotlin source, including
  for generic dynamic-key patterns (`"reason.$x"`, `"task.type.$x"`, `"batch.$x"`, `"menu.$x"`,
  `"cta.$x"`). No screen in this snapshot renders them — they read as unused/unshipped label entries.
- `wallet_labels_v1.2_hi_en.json`: its recharge/wallet/payout/claim keys (e.g.
  `wallet.label.cycleBasePayout` = "Recharge earnings") describe the **technician's own earnings
  wallet** (withdrawals, bank account, payout ledger, bonus badges) — the CSP's compensation for
  completed work, not the customer's recharge or the connection's ISP renewal. Out of scope for this
  workflow.

## Not read
- `IspFormScreen` (wizard step `s16`, "Enter ISP Details"), the screen that `CustomerDetailsScreen`'s
  CTA chain actually opens after the S15 education overlay, was not a seed-matched candidate for this
  interface and so was not opened — its content (the ISP account/plan form itself) is undetermined
  here.
- `RestoreDrilldownScreen.kt`/`RestoreDrilldownViewModel.kt`/`RestoreDrilldownRepository.kt` were read
  only for the parts needed to source the Connection-details row above (issue-type resolution,
  connection-info fetch, the sticky resolve CTA); the rest of the screen (banners, timeline, proof
  steps, location, contact/IVR, schedule) is outside this workflow and was not analysed in full.

## Experiment arms / remote config
- `ivr_enable` (Firebase Remote Config key, cached in SharedPreferences `wiom_ivr`, default `true`
  when unset) — two independent copies of the same flag
  (`core/network/.../ivr/IvrFeatureFlag.kt:28-46`, `feature/installation/.../ivr/IvrFeatureFlag.kt:28-46`).
  Both read the same RC key name, so in practice they track together, but they are fetched/cached
  separately per module. Gates whether IVR masked-calling is offered on drilldown screens such as the
  Restore ticket drilldown in this workflow (via `RestoreDrilldownViewModel.fetchIvrPin`/
  `onIvrCallClick`, `RestoreDrilldownViewModel.kt:138-164`).
- `netbox_swap_enabled` (Firebase Remote Config key, cached in SharedPreferences `wiom_swap_flag`,
  default `false` when unset) — `SwapFeatureFlag.kt:28-46`, bound via `SwapFeatureFlagModule.kt`.
  Gates the "नेट बॉक्स बदलना है" overflow-menu item on the Restore ticket drilldown row above
  (`RestoreDrilldownScreen.kt:155-157,197-234`).
