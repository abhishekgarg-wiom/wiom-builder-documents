# Interfaces — address-to-install — Technician app (`Technician-App`): drilldown and wizard S26–S33

Copied 2026-10-09 from the staging inventory `booking-to-install/_maintainer/interfaces/technician-app.md` (rows on this side of the split only), rewritten in the interface-reader row layout. Code paths are relative to the repo named in the staging file, under the snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`. A row is a pointer, not a fact; **Ends as** names the action row in `01-actions.md` it became.

## Rows

### Interface: Technician app — Install task drilldown
- **Reached from:** home task list → install card (taskId + unseenCount nav args, `InstallDrilldownScreen.kt:38-39`). No role gate in this file.
- **Shows, and what decides it:** (`InstallDrilldownScreen`, `feature/home/.../install/InstallDrilldownScreen.kt:100-166`) `TaskDrilldownApiResponse` from `InstallDrilldownViewModel.loadDetailAndAutoAccept()` → `repository.getTaskDetail(taskId)` (`InstallDrilldownViewModel.kt:73-104`). `InstallState.fromString(detail.currentState)` maps the server state string to the enum, **falling back to `DELEGATED_NOT_STARTED` for any unrecognized value** (`InstallState.kt:24-27`) — an unknown state is shown as "new task", not as an error. Banner per state: `bannerFor()` (`InstallDrilldownScreen.kt:348-359`); CTA per state: `ctaFor()`, label `cta.start_installation`/`cta.resume_installation` chosen by `completedStep >= 1` (`:370-385`). §3 address: `AddressLocationBody` — landmark pill (`detail.landmarkName`/`landmarkType`), `detail.serviceAddress`, recorded voice note if `detail.addressAudioUrl` non-blank, map row if lat/lng or address present; all four parts independently optional (`:412-467`). §5 schedule: picks the `CONFIRMED` slot from `slot1`/`slot2`, else both dates, else whichever exists, else "not decided" (`:267-291`). §4 contact: callable (shows "Call Customer" + IVR PIN) unless state is in `closureStates` = {INSTALL_SUBMITTED, VERIFICATION_PENDING, RESOLVED, INSTALLATION_REPORTED_FAILED} (`:202-213`).
- **Actions: button → handler → call:** "Call Customer" (`contact.call_action`) → requests `CALL_PHONE` permission → `onIvrCallClick` → VM picks masked IVR number if `ivrService.isIvrEnabled` and a PIN was fetched, else falls back to the raw `customerMobile` via `ivrService.customerMobileFor` (`InstallDrilldownViewModel.kt:157-182`) → `ACTION_CALL` intent (`InstallDrilldownScreen.kt:112-120`). Sticky CTA ("Start/Resume Installation") → if `isRefreshing`, shows toast `drilldown.refreshing` and does **not** dispatch (stale-state guard, comment cites CSP `TaskDrilldownScreen.kt:377`) → else `onLaunchWizard(WizardLaunchData(...))` navigates into the install wizard at its current `completedStep` (`:316-341`). Location row → opens Google Maps app intent, falls back to maps web URL on `ActivityNotFoundException` (`:603-660`). Debug-only (`BuildConfig.DEBUG`): "अगली स्थिति →" text → `onDebugAdvance` → VM `debugAdvanceState()` → plain re-fetch, not a real state transition (`:153-155`, `:302-310`).
- **Defaults and ranges:** none config-driven; `closureStates` and banner/CTA mappings are hardcoded enums above.
- **Messages:** `mock.install` (title, `technician_labels_hi_en.json:60`) · `drilldown.location_question`/`contact_question`/`schedule_question`/`briefing_question`, `drilldown.refreshing`, `drilldown.slot_label`, `drilldown.play_address_audio`, `drilldown.location_short`, `contact.call_action`, `contact.ivr_code_hint`, `contact.not_available`, `contact.completed`, `schedule.not_decided`, `location.not_available` (all `install_labels_v1.4_hi_en.json`, see grep lines above) · `banner.new_task`/`new_task_sub`, `banner.in_progress`/`in_progress_sub`, `banner.overdue`/`overdue_sub`, `banner.arrived`, `banner.submitted`, `banner.verification`, `banner.completed`, `cta.start_installation`, `cta.resume_installation` — all actually resolved from **`technician_labels_hi_en.json:33-47,254-258`**, not from the `install_labels_v1.4` file the install state banners look like they belong to. States asserting what happened: `banner.completed` ("पूरा हो गया"/"Completed"), `banner.arrived` ("Site पर पहुँचे"/"Arrived at site"), `banner.submitted` ("जमा हो गया"/"Submitted").
- **Failure and status screens; polling:** `DrilldownUiState.Error` shows `e.message` in plain body text, no retry button (`InstallDrilldownScreen.kt:142-144`). No periodic polling; re-fetches once on `ON_RESUME` only (skips the very first resume since init already loaded) (`:122-129`, `InstallDrilldownViewModel.kt:54-57,113-127`).
- **Ends as:** action: Technician's app: open a named install

### Interface: Technician app — Install wizard step map
- **Reached from:** —
- **Shows, and what decides it:** (`InstallationScreen.kt`, `feature/installation/.../navigation/InstallationScreen.kt:1-50`) — not a screen itself, the route table the wizard screens below are addressed by. 29 routes `s3`…`s33` (s7/s9/s10 reserved) in `flowOrder`; `nextAfter(current)` returns the next route or loops to `s3` if not found (`:38-48`). Reached from the drilldown's `onLaunchWizard`.
- **Actions: button → handler → call:** —
- **Defaults and ranges:** —
- **Messages:** —
- **Failure and status screens; polling:** —
- **Ends as:** not design-level: a route table, not a screen; the order it sets is in the Technician rows of 01-actions.md

### Interface: Technician app — Install wizard: Provisioning Loading (S26)
- **Reached from:** wizard step after NetBox/wiring photos close (route `s26`).
- **Shows, and what decides it:** (`ProvisioningLoadingScreen`, `feature/installation/.../ui/screens/FinalStepScreens.kt:106-283`) `vm.configPhase` (IDLE/SCANNING_WIFI/FAILED/…), `vm.configProgressText`, `vm.configCountdown`, `vm.isInternetReady`, `vm.locationPermissionMissing`, `vm.twoMinPhase`, `vm.webViewActive` — all driven by `launchRouterConfig()` (`InstallationViewModelNew.kt:1809-1900+`), which is idempotent (no-op if already running/finished) and starts a per-second countdown from `RouterConfigOrchestrator.BUDGET_SECONDS` (298 s cited in a comment) ticking regardless of outcome. On no-op (`inventoryModel == null`, i.e. device not verified at S16) it force-sets success and skips config entirely (`:1824-1829`).
- **Actions: button → handler → call:** on `ACCESS_FINE_LOCATION` revoked mid-flow → blocking `LocationPermissionReprompt` dialog (`FinalStepScreens.kt:1412-1491`), **not dismissible** (`onDismissRequest` empty, `dismissOnBackPress/dismissOnClickOutside = false`): grant → `onResolved` → `vm.clearLocationPermissionMissing()` + retry `launchRouterConfig()`; permanently denied (rationale false after a decline) → button swaps to "Open app settings" → `ACTION_APPLICATION_DETAILS_SETTINGS` intent. On `ConfigPhase.FAILED` → CTA "Enter ISP details on browser" → `vm.enterWebViewFallback()`.
- **Defaults and ranges:** countdown starts at `RouterConfigOrchestrator.BUDGET_SECONDS` (value not in this file).
- **Messages:** bilingual inline strings via `WiomLabels.pick(hi, en)`, not key lookups — e.g. "कॉन्फ़िगरेशन विफल"/"Configuration failed", "इंटरनेट वेरीफाई हो गया"/"Internet verified" (states what happened), "नेट बॉक्स तैयार किया जा रहा है..."/"Getting the Net Box ready…" (`:198,234,256`).
- **Failure and status screens; polling:** `FAILED` phase shows the failure text + fallback CTA, no automatic retry. `internetReady` auto-advances after a 1 s (or 0.5 s if already true on first composition) delay via `LaunchedEffect` (`:141-153`) — this is the "polling" stop condition.
- **Ends as:** action: Technician's app: set up and bind the Netbox

### Interface: Technician app — Install wizard: Provisioning Success (S27)
- **Reached from:** —
- **Shows, and what decides it:** (`ProvisioningSuccessScreen`, `FinalStepScreens.kt:288-336`) static success state (green check, "नेट बॉक्स चालू हो गया है"/"Net Box is on" — states what happened).
- **Actions: button → handler → call:** "Check Optical Power" → `onNext` (no API call in this screen).
- **Defaults and ranges:** —
- **Messages:** `:321` as above.
- **Failure and status screens; polling:** —
- **Ends as:** action: Technician's app: set up and bind the Netbox

### Interface: Technician app — Install wizard: Optical Power Check (S28)
- **Reached from:** —
- **Shows, and what decides it:** (`OpticalPowerScreen`, `FinalStepScreens.kt:343-633`) `vm.opticalPowerReading` / `vm.isReadingOpticalPower` → local `OpticalPhase` {CHECKING, IN_RANGE, OUT_OF_RANGE}, decided by `reading.failed`/`reading.inRange` (`:347-352`). Read triggered once per entry by `vm.startOpticalPowerRead()` (`InstallationViewModelNew.kt:2334-2399`), which resolves device type from cached `inventoryModel` or a stored `device_id`, persists the dBm value on success (`optical_power_dbm`), and on failure maps to error codes `-100/-101/-102` for display.
- **Actions: button → handler → call:** IN_RANGE → "Now Check Net Speed" → `onNext`. OUT_OF_RANGE → remediation checklist: **2 items** if `currentPower > -8` dBm (HIGH), **6 items** if ≤ -8 (LOW) (`:492-513`); "Check Optical Power Again" only renders once every checklist box is ticked (`retryEnabled = checklistChecked.all { it }`, `:522,618-630`) → `vm.startOpticalPowerRead()` again. Repeat-failure variant additionally shows "Call Office for Help" → `dialTrustline(context)` (dials a fixed office number).
- **Defaults and ranges:** valid optical power band is **-8 dBm to -25 dBm** (shown to the operator, `:565-567`); HIGH/LOW branch split at **-8 dBm** (`:492`).
- **Messages:** `optical.high.checklist.1-2`, `optical.low.checklist.1-6` (`install_labels_v1.4_hi_en.json:854-882`); inline failure/instruction copy via `WiomLabels.pick`.
- **Failure and status screens; polling:** no automatic retry; checklist gate described above is the only way back to a re-read. No timeout shown.
- **Ends as:** action: Technician's app: set up and bind the Netbox

### Interface: Technician app — Install wizard: Speed Test (S29)
- **Reached from:** —
- **Shows, and what decides it:** (`SpeedTestScreen` + `SpeedTestResultSheet`, `FinalStepScreens.kt:684-965`) `vm.speedTestPhase` (IDLE/TESTING_DOWNLOAD/COMPLETE/FAILED) drives an animated counter — warmup ramp caps at 60 Mbps while testing (`:728-738`), then animates to `vm.downloadSpeedMbps` over 800 ms once COMPLETE, but **only if `downloadSpeedMbps > 0`** — a 0 Mbps reading does not animate, specifically to avoid implying the link is broken (`:745-748`). A result bottom sheet latches visible on first COMPLETE/FAILED and never auto-hides (`resultSheetShown`, `:762-768`).
- **Actions: button → handler → call:** sheet is non-dismissable (`confirmValueChange` blocks swipe/scrim, `shouldDismissOnBackPress = false`, `:872-884`) — only its two buttons act. Not-failed: "हाँ"(Yes)/"नहीं"(No) → Yes = `onPrimary` → `vm.submitSpeedTest(onNext)`; failed: "आगे बढ़ें"(Submit anyway)/"दोबारा करें"(Retry) → Retry = `onSecondary` → `vm.retrySpeedTest()` (resets phase/speeds and re-runs). `submitSpeedTest` → `repository.closeStep(taskId, SPEED_TEST, {measured_download_mbps})`; on success clears six task-scoped cached prefs (device_id, router_mac, router_bssid, ssid, ping_success, device_photo_path, three_pin_photo_path, wiring_photo_path) since SPEED_TEST is the last router-side step (`InstallationViewModelNew.kt:2545-2600`); on failure sets `speedTestPhase = FAILED` and a toast with the raw exception message.
- **Defaults and ranges:** —
- **Messages:** sheet title/subtitle/button text all inline `WiomLabels.pick` strings, e.g. "स्पीड टेस्ट विफल"/"Speed test failed" (`:890-909`).
- **Failure and status screens; polling:** closeStep failure keeps the sheet up in FAILED state (retry or submit-anyway); no separate error screen.
- **Ends as:** action: Technician's app: run the speed test

### Interface: Technician app — Install wizard: ISP Recharge Info audio (S30)
- **Reached from:** —
- **Shows, and what decides it:** (`RechargeInfoScreen`, `FinalStepScreens.kt:970-1094`) a bundled MP3 plays automatically on entry — `img/mixer_voxbox_1783698652551.mp3` if `freeInternetForDays == 14`, else `img/recharge_info.mp3` (default `freeInternetForDays = 2`, `:976-977`). No backend call; progress bar is driven off `MediaPlayer` elapsed time vs its reported duration.
- **Actions: button → handler → call:** Back press → treated as `onNext` (`BackHandler { onNext() }`, `:1011`) — cannot be used to go back. "समझ गया"/"Got It" button appears only once audio completes → `onNext`.
- **Defaults and ranges:** —
- **Messages:** "The connection can use the internet for the next {days} days", "After that, the connection recharges whenever they want" (`:1037-1052`) — states a system fact (free-days window) but is not sourced from the server in this screen; `sdAmount`/`freeInternetForDays` are passed in as params, source not in this file.
- **Failure and status screens; polling:** —
- **Ends as:** action: Technician's app: show the recharge information

### Interface: Technician app — Install wizard: Happy Code hand-off (S31)
- **Reached from:** —
- **Shows, and what decides it:** (`HappyCodeRatingScreen`, `FinalStepScreens.kt:1099-1143`) static hand-off screen, no close button for help (`showHelp = false`).
- **Actions: button → handler → call:** "अब हैप्पी कोड डालें"/"Now Enter Happy Code" → `onNext`.
- **Defaults and ranges:** —
- **Messages:** —
- **Failure and status screens; polling:** —
- **Ends as:** action: Technician's app: enter the Handshake code

### Interface: Technician app — Install wizard: Happy Code OTP entry (S32)
- **Reached from:** —
- **Shows, and what decides it:** (`OtpEntryScreen`, `FinalStepScreens.kt:1148-1296`) 4 OTP boxes fed by a hidden, invisible `BasicTextField` that drives the system numeric keypad (`:1200-1220`); keystrokes are swallowed while `vm.isSubmitting` so a slow verify can't double-fire (`:1206`).
- **Actions: button → handler → call:** on reaching 4 digits, auto-submits after a 500 ms debounce → `vm.submitHappyCode(code, onCodeComplete)` → `repository.closeStep(taskId, OTP_VERIFIED, {otp, cx_mobile})` (comment: `cx_mobile` is extra per "install-api-contract §4.2", dropped by the repository mapper) (`InstallationViewModelNew.kt:2601-2627`); on failure the code field is cleared and a generic toast is shown (intentionally generic — "a transient 3rd-party blip and a wrong code look the same", `:2619-2624`).
- **Defaults and ranges:** —
- **Messages:** title "इंस्टॉलेशन पूरा करने के लिए हैप्पी कोड डालें"/"Enter the Happy Code to complete the installation" (`:1184-1189`); error toast key `otp.error.verification_failed`; hint pill "कस्टमर से उनकी ऐप में आए हैप्पी कोड को मांगे"/"Ask the connection for the Happy Code in their app" (`:1286-1292`).
- **Failure and status screens; polling:** inline error text under the OTP boxes while `vm.toastMessage` is set, cleared on next keystroke; no retry limit visible in this file.
- **Ends as:** action: Technician's app: enter the Handshake code

### Interface: Technician app — Install wizard: Rate Customer (S33)
- **Reached from:** —
- **Shows, and what decides it:** (`RateCustomerScreen`, `FinalStepScreens.kt:1306-1396`) 5-star tappable rating; CTA only appears once `rating > 0` (`AnimatedVisibility`).
- **Actions: button → handler → call:** "रेटिंग सबमिट करें"/"Submit Rating" → `vm.updateRating(rating)` then `vm.submitRating(onComplete)` → `repository.closeStep(taskId, RATING, {rating})`; on success fires `Events.RATING_SUBMITTED` and `Events.INSTALLATION_COMPLETED`, clears the resume cache, then `onComplete()` exits the wizard (`InstallationViewModelNew.kt:2651-2683`). On failure, toast with raw exception message, screen stays.
- **Defaults and ranges:** —
- **Messages:** —
- **Failure and status screens; polling:** —
- **Reader note:** Conflict worth flagging to the author: the file header comment above these screens says *"(S33 Lottery removed per user directive — S32 exits wizard.)"* (`FinalStepScreens.kt:100`), but the code that follows still fully implements S33 as `RateCustomerScreen`, and `InstallationScreen.kt`'s `flowOrder` still lists `"s33"` as the last step (`InstallationScreen.kt:36,42`). The comment and the shipped code disagree on whether the wizard ends at S32 or S33. Conflict: the file header comment above these screens says *"(S33 Lottery removed per user directive — S32 exits wizard.)"* (`FinalStepScreens.kt:100`), but the code that follows still fully implements S33 as `RateCustomerScreen`, and `InstallationScreen.kt`'s `flowOrder` still lists `"s33"` as the last step (`InstallationScreen.kt:36,42`). The comment and the shipped code disagree on whether the wizard ends at S32 or S33.
- **Ends as:** action: Technician's app: rate the customer

### Interface: Technician's app — Home task feed — added 2026-10-10 (fix pass 1)
- **Reached from:** app start.
- **Shows, and what decides it:** the CSP gateway's feed for this person (`feature/home/.../TaskFeedRepository.kt:20-35`), one card per task with type, locality, reason line and accent (`TaskCard.kt:55-61, 100-225`). The timer colour never shows: the gateway sends `timer_state` in lowercase (`csp-gateway-service/.../feed/service/HomeFeedService.java:487, 680-686`) and the app maps only `"URGENT"`/`"OVERDUE"` (`TaskFeedRepository.kt:77-81`), so every task reads NORMAL; amber comes only from the accent TAS derives from URGENT (`csp-tas-service/.../aggregation/service/AggregationEngine.java:387-393`). Corrected 2026-10-10, fix pass 2.
- **Actions: button → handler → call:** tap a card → the install drilldown above.
- **Defaults and ranges:** none
- **Messages:** gateway reason lines.
- **Failure and status screens; polling:** refresh on open.
- **Ends as:** action: Technician's app: open a named install

### Interface: Technician's app — pushes: push-provider notifications and the full-screen overlay — added 2026-10-10 (fix pass 1)
- **Reached from:** a push (`app/src/main/java/com/wiom/technician/TechnicianFirebaseMessagingService.kt:106-160`).
- **Shows, and what decides it:** a push-provider push (for example the Technician-assigned or install-day events) is drawn as a plain notification (`:106-122`). Only a message with `jsData = rohit_new_install` opens the full-screen overlay with an assignment card and a due-date line "Today (14 Apr)" or "Tomorrow" (`fpn/FpnPayload.kt:15-100`; `fpn/FpnOverlayContent.kt`); its only sender in the snapshot is the older installation service (`installation/I2E1-WEB/Tasks/Services/Impl/LeadAllocationService.cs`, grep).
- **Actions: button → handler → call:** tap or the overlay's button opens the app on the task (`MainActivity.kt:205-258`).
- **Defaults and ranges:** none
- **Messages:** campaign words (outside the code) or the overlay's payload.
- **Failure and status screens; polling:** a logged-out Technician's pushes are dropped (`TechnicianFirebaseMessagingService.kt:88-104`).
- **Ends as:** action: Technician's app: open a named install

## Not this workflow

- `NetboxWizardControlPanelScreen` (`feature/installation/.../ui/debug/NetboxWizardControlPanelScreen.kt`) — a developer-only panel that jumps directly into any of the 31 wizard screens, bypassing all real state/navigation; its own doc comment calls out that jumping skips state a real screen would depend on ("will land on a stub with empty state"). Not an actor-facing step in the booking-to-install journey.
- `RouteScreenMapper` (`app/src/main/java/com/wiom/technician/analytics/RouteScreenMapper.kt`) — maps nav routes to analytics screen-name strings for dashboards; it renders nothing and decides nothing a user sees. (Useful only as a cross-check of the full screen-id list, reproduced inline above where relevant.)

## Not read

Staging reader's list (the author's follow-up is in the rows above and in `added-rows` notes):

- `InstallationViewModelNew.kt` (2688 lines) — not itself a listed candidate; opened only the specific methods backing the screens above (`launchRouterConfig`, `startOpticalPowerRead`, `retrySpeedTest`/`submitSpeedTest`, `submitHappyCode`, `updateRating`/`submitRating`). Earlier steps of the same wizard (S3–S25: PayG acceptance, arrival/selfie, Aadhaar, payment checklist, NetBox/3-pin/wiring photos) live in this same view model and in screen files not included in the candidate set for this interface — their rows are not covered here.


**Author follow-up (2026-10-09):** the S3–S25 screens are rowed in `technician-app-2.md`; the exit dialog has an added row there.

## Experiment arms and remote config

- **IVR calling** — `IvrFeatureFlag.isIvrOn`, default **true**, SharedPreferences-cached, refreshed from Firebase Remote Config key `ivr_enable` (`core/network/.../ivr/IvrFeatureFlag.kt:28-29`). Declared **twice** verbatim in two different packages/modules — `core/network/.../ivr/IvrFeatureFlag.kt` and `feature/installation/.../ivr/IvrFeatureFlag.kt` — same interface name, same prefs key, same RC key; which one `InstallDrilldownViewModel`'s injected `IvrService` resolves to is not visible in either file. Governs whether the drilldown's "Call Customer" action uses a masked IVR number or falls back to the raw customer mobile.
- **NetBox swap** — `SwapFeatureFlag.isSwapEnabled`, default **false**, RC key `netbox_swap_enabled` (`core/network/.../featureflags/SwapFeatureFlag.kt:28-29`), bound via Hilt in `SwapFeatureFlagModule.kt:11-16`. Not observed being read by any screen in this candidate set.

Rows written: 13 (drilldown, route map, S26–S33 incl. the location-permission dialog folded into S26). Candidates not read as full rows: 2 (debug panel, route mapper) — reasons above. Not finished: the pre-S26 wizard screens (S3–S25) aren't in this interface's candidate list, so their rows are absent; flagged under "Not read." One cross-file conflict flagged under S33 (Lottery-removal comment vs. shipped code/route table). One cross-file oddity flagged under the drilldown row (its banner/CTA labels resolve from `technician_labels_hi_en.json`, not the `install_labels_v1.4` file the candidate list points at, because `WiomLabels` merges all label files into one namespace).
