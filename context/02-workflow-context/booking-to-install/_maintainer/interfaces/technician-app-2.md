# Interfaces: Technician app — booking-to-install (pre-S26 install-wizard screens)

Candidates read from `Technician-App/feature/installation/` (snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/Technician-App/`):
the install wizard's S3–S25 screens, which `technician-app.md` (the first reader, same folder) did not cover — it
only read the drilldown, the route map and S26–S33. Route order is `InstallationScreen.kt:39-43` (`flowOrder`).
Wiring for every screen (who calls `onNext`, what backend call fires, what route comes next) is in
`InstallationNavGraph.kt` — opened in full alongside each screen file and `InstallationViewModelNew.kt` /
`IspFormViewModel.kt` for the handlers they call. Label lookups resolve through `WiomLabels` exactly as described in
`technician-app.md:3` (all `*_hi_en.json` files merge into one namespace).

## Rows

Interface: name | Reached from | Shows, and what decides it | Actions: button → handler → call | Defaults and ranges | Messages | Failure and status screens; polling | Ends as

---

**Technician app — Install wizard: PayG Acceptance (S3)** (`PaygAcceptanceScreen`, `ui/screens/PaygAcceptanceScreen.kt:49-181`)
- Reached from: wizard entry router (`InstallationNavGraph.kt:94-103`) reads `vm.getResumeTarget()` and lands here on a fresh start. No role gate in this file.
- Shows: nothing server-driven. If `vm.paygAccepted` is already true (persisted to prefs from an earlier visit this install or a prior session, `PaygAcceptanceScreen.kt:56-65`), the screen renders nothing and calls `onNext()` immediately — skips the 10-second audio/checkbox entirely.
- Actions: no button until the 10 s `img/payg_acceptance.mp3` clip's progress bar fills (`:85-96`); then a latch-once checkbox (`WizardCheckboxRow`, `:166-179`) appears — tapping it calls `vm.acceptPayg()` (sets `paygAccepted = true`, persists to prefs, fires analytics event `PAYG_ACKNOWLEDGED`, `InstallationViewModelNew.kt:818-823`), waits 450 ms, then `onNext()` → navigates to `s4b` (`InstallationNavGraph.kt:122-129`). System back → `onClose` → `vm.showExitDialog = true` (shared exit dialog, see bottom). No close (X) button on this screen by design (`:107-110`).
- Defaults and ranges: audio duration hardcoded 10 s (`:88`); checkbox is latch-once (cannot be unchecked).
- Messages: inline strings (not `WiomLabels` key lookups) — "PayG सेटअप में सिर्फ ₹300 सिक्योरिटी फीस होती है"/"PayG setup has only a ₹300 security fee" (`:138-141`), "कस्टमर सिर्फ ₹300 सिक्योरिटी फीस ही पे करता है..."/"The connection only pays the ₹300 security fee..." (`:149-153`), checkbox label "मैंने समझ लिया है..."/"I understand..." (`:173-176`).
- Failure and status screens; polling: none — no network call on this screen.
- Ends as:

---

**Technician app — Install wizard: Arrival Confirm (S4b)** (`ArrivalConfirmScreen`, `ui/screens/ArrivalConfirmScreen.kt:67-266`)
- Reached from: S3 checkbox tap. Rendered as two stacked modal-style dialogs over a dark scrim (Box overlay, not `Dialog()`) — not a page. No `RenderDialogs` composable call here; this screen renders its own overlay (`InstallationNavGraph.kt:133-134` comment).
- Shows: dialog 1 (3-pin plug reminder) appears on `ON_RESUME` if the 3-pin checkbox isn't yet checked (`:76-84`); dialog 2 ("Reached home?") appears 400 ms after dialog 1's checkbox locks (`:86-92`). Nothing server-driven.
- Actions: dialog 1's checkbox (latch-once) → `threePinChecked = true`. Dialog 2's single CTA "हाँ, पहुँच गया हूँ"/"Yes, I've arrived" → `onArrivalConfirmed`, wired in the nav graph to `vm.markArrivedAtSite { navigateTo(... "s5") }` — fires `POST` via `taskRepository.markArrived(taskId)` (`InstallationViewModelNew.kt:829-848`) to advance the backend state `TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE` (comment: without this, the SELFIE step close at S5 is rejected with `INVALID_TRANSITION` under the new install-service state machine). The call is treated as idempotent — a failure or a repeat-call 400 (`GUARD-ES-INSTALL-07`) is logged but `onSuccess()` (navigation) always runs regardless (`:837-847`). System back → `onBack` → `navController.popBackStack()` (not the shared exit dialog — this screen has its own `BackHandler`, `:94`).
- Defaults and ranges: none.
- Messages: "नेट बॉक्स के साथ 3-पिन प्लग लगाना भी ज़रूरी है"/"A 3-pin plug is required with the Net Box" (`:163-166`), warning "3-पिन के बिना सेट अप अधूरा रहेगा"/"Setup will be incomplete without a 3-pin plug" (`:188-191`), checkbox "मैंने 3-पिन प्लग रख लिया है"/"I have the 3-pin plug ready" (`:216-219`), "क्या आप कस्टमर के घर पर हैं?"/"Are you at the connection's home?" (`:250-253`).
- Failure and status screens; polling: `markArrivedAtSite` failure is swallowed — nothing is shown to the technician; navigation proceeds either way (design hazard-adjacent: the technician cannot tell if the backend state actually advanced).
- Ends as:

---

**Technician app — Install wizard: Selfie Camera (S5)** (`SelfieCameraScreen`, `ui/screens/SelfieCameraScreen.kt:63-226`)
- Reached from: S4b "Yes, I've arrived" tap (after `markArrivedAtSite`).
- Shows: live mirrored front-camera preview. No server data.
- Actions: flash toggle (top-right) flips `ImageCapture.flashMode` — no-op on cameras without a flash unit but the icon still reflects intent (`:70-137`). Shutter button → captures to cache dir, corrects EXIF + mirrors the saved image, sets `vm.selfieData`, calls `vm.uploadSelfie(context, bitmap)` (a warm/optional presigned-URL upload — fire-and-forget, re-submitted idempotently at the real close on S6, `InstallationViewModelNew.kt:1065-1068`), then always calls `onCapture()` → navigates to `s6`, even on an `ImageCaptureException` (`:182-199`). Close (X, top-left) → `onClose` → shared exit dialog.
- Defaults and ranges: none.
- Messages: "व्योम एक्सपर्ट टी-शर्ट पहने हुए एक अच्छी सी सेल्फी लीजिए"/"Take a clear selfie wearing your Wiom Expert t-shirt" (`:150-153`).
- Failure and status screens; polling: capture error is silent — the technician is still advanced to the review screen and can retake there; no toast or error state on this screen itself.
- Ends as:

---

**Technician app — Install wizard: Selfie Review (S6)** (`SelfieReviewScreen`, `ui/screens/SelfieReviewScreen.kt:50-182`)
- Reached from: S5 shutter tap.
- Shows: `vm.selfieData` bitmap, or a 📸 placeholder emoji if null (`:127-148`).
- Actions: retake (small circular X on the image) → `onRetake` → nav graph sets `vm.selfieData = null` and navigates back to `s5` (`InstallationNavGraph.kt:163-166`). "मदद"/"Help" (top-right) → `dialTrustline(context)` (dials a fixed office number). Primary CTA "कस्टमर के आधार कार्ड की फोटो लें"/"Take a photo of the connection's Aadhaar card" → `onNext` → nav graph calls `vm.submitSelfie(context) { navigateTo(... "s8") }`. `submitSelfie` requires a non-null `vm.selfieData` (toast "Selfie missing — please recapture" and aborts if not, `InstallationViewModelNew.kt:1071-1076`); on success it predicts the S3 photo URL synchronously, fires the real upload in a background `launch`, and closes `InstallationStepType.SELFIE` with that predicted `image_url` (`:1085-1104`) — the close does not wait for the actual S3 PUT to finish.
- Defaults and ranges: none.
- Messages: "आप तो बिलकुल रॉकस्टार लग रहे हैं"/"You look like a rockstar!" (`:109-112`).
- Failure and status screens; polling: `submitSelfie` failure path is not visible in this file (not reached in the excerpt read); no polling.
- Ends as:

---

**Technician app — Install wizard: Aadhaar Capture + Review (S8)** (`AadhaarCaptureScreen`, `ui/screens/AadhaarCaptureScreen.kt:88-239`)
- Reached from: S6 CTA, after `submitSelfie` succeeds. (S7 is a reserved route slot that immediately redirects to S8, `InstallationNavGraph.kt:177-180`.)
- Shows: an internal state machine (`FlowState`: FRONT_PROMPT → FRONT_CAPTURED → BOTH_CAPTURED) over two camera sub-screens (front/back, rear camera with a dashed cutout guide) and a captured-card review for each side (`:94-239`). Title text changes once both sides are captured (`:164-171`).
- Actions: each "+ फोटो लें"/"+ Capture photo" prompt card → opens the camera sub-screen for that side; its shutter → captures, decodes, stores on `vm.aadhaarState` (front/back flags + bitmaps, `:137-144`), returns to FLOW. Each captured card's retake icon clears that side's bitmap and `vm.aadhaarState` flag, reverting the flow state (`:193-221`). Once both sides are captured, "डिटेल्स चेक करें"/"Details check karein" → `onNext` → nav graph calls `vm.submitAadhaar(context) { nextRoute -> navigateTo(... nextRoute) }`. `submitAadhaar` requires both bitmaps (toast + abort if either is null, `InstallationViewModelNew.kt:1134-1139`); it predicts both S3 URLs synchronously, fires both uploads in background `launch`es, and closes `InstallationStepType.AADHAR` with `aadhar_front`/`aadhar_back` (`:1140-1172`). On close success it re-fetches the drilldown detail and branches the *next route*: `state == "INSTALLATION_IN_PROGRESS_POST_FEE" && feeStatus == "PAID"` → `"s14"` (skips S8c/S12/S13 — the pre-paid bypass); `state == "FEE_COLLECTION_PENDING"` → `"s8c"`; any other value also defaults to `"s8c"` "until BE ships security_fee_status" (`:1180-1192`). Close (X) → shared exit dialog.
- Defaults and ranges: none.
- Messages: "कस्टमर से आधार कार्ड मांगे और उसकी एक अच्छी सी फोटो लें"/"Ask the connection for their Aadhaar card and take a clear photo" (pre-capture title, `:166-171`); "आधार कार्ड की फोटो"/"Aadhaar photo" (post-capture title); hint text per side "आधार कार्ड की आगे/पीछे की साइड इस क्षेत्र में रखें"/"Place the front/back side of the Aadhaar card in this area" (`:104-111`).
- Failure and status screens; polling: `submitAadhaar` failure shows a toast with the server error message or a generic fallback, stays on screen (`InstallationViewModelNew.kt:1196-1200`); camera capture errors silently fall through to the next flow state (no retry prompt, `:149-153`).
- Ends as:

---

**Technician app — Install wizard: PayG System Info (S8c)** (`PaygSystemInfoScreen`, `ui/screens/PaygSystemInfoScreen.kt:58-250`)
- Reached from: S8's branch when Aadhaar closes and `submitAadhaar`'s branch picks `"s8c"` (the common case — see S8 above).
- Shows: `sdAmount` and `freeInternetForDays`, both passed in from `vm.taskDetail?.sdAmount` / `?.freeInternetForDays` at the nav-graph call site (`InstallationNavGraph.kt:198-203`) — default `300`/`2` if either is null (`PaygSystemInfoScreen.kt:65-66`). The audio asset played is `img/mixer_voxbox_1783698652551.mp3` if `freeInternetForDays == 14`, else `img/payg_precheck.mp3` (`:67`).
- Actions: no button until the audio finishes (driven by the real `MediaPlayer` duration, not a fixed guess, `:72-99`); then tertiary CTA "ठीक है"/"Got it" → `onNext` → navigates to `s12`. Close → shared exit dialog.
- Defaults and ranges: `sdAmount` default ₹300, `freeInternetForDays` default 2 days (both **code default**; server value preferred when present).
- Messages: "PayG – सिस्टम जानकारी"/"PayG – System Info" (`:127`); "₹$amount सिर्फ़ सिक्योरिटी फीस है"/"Only ₹$amount security fee" (`:132-135`); tag "अब से $days दिन का नेट मिलेगा"/"$days days of net starting now" (`:164-167`) — states what the system will do; body "सेटअप के बाद $days दिन का नेट मिलता है"/"You get $days days of net after setup" and "इसके बाद रिचार्ज कस्टमर अपनी मर्ज़ी से करता है"/"After that, the connection recharges whenever they need" (`:190-202`).
- Failure and status screens; polling: none — no network call.
- Ends as:

---

**Technician app — Install wizard: Payment Checklist (S12)** (`PaymentChecklistScreen`, `ui/screens/PaymentChecklistScreen.kt:68-179`)
- Reached from: S8c CTA.
- Shows: a 3-row animated stepper driven by a local `state` int (0→5) on a fixed delay schedule (0.8s/0.6s/0.6s) up through state 3 ("Processing payment"), where it **holds** (`:84-88`) until `vm.pollUntilSecurityFeePaid()` returns. That call polls `GET /home/tasks/{taskId}` at a fixed 10-second interval (default) and returns only when the drilldown's `security_fee_status == "PAID"` (`InstallationViewModelNew.kt:757-777`) — no cap on duration or attempts; the only exits are PAID or the coroutine being cancelled (composable leaving composition). Once PAID, the screen plays state 4 (PayG info card reveal) and state 5 (payment done) on further fixed delays, then calls `onComplete` after 1 s (`:98-104`).
- Actions: no buttons — fully automatic. `onComplete` wired in the nav graph to `vm.onPaymentChecklistConfirmed()` (an analytics-only call, `trackFunnel(Events.PAYMENT_CHECKLIST_CONFIRMED)`, `InstallationViewModelNew.kt:80` — no backend step closes here) then navigates to `s13`. Close (X, top of light top bar) → shared exit dialog — abandons the poll (coroutine cancelled on leaving composition).
- Defaults and ranges: poll interval 10 000 ms (**code default**, parameter on `pollUntilSecurityFeePaid`); animation delays 800/600/600/800/1400/1000 ms (all hardcoded, `:84-104`).
- Messages: title "$nameHi से व्योम ऐप द्वारा पेमेंट करने को कहें"/"Ask $nameEn to pay through the Wiom app" (`:108-111`, customer name falls back to "कस्टमर"/"the customer" if blank); "WiFi का नाम रख दिया"/"WiFi name set"; "आधार कार्ड और प्लग तैयार हैं"/"Aadhaar card and plug ready"; "पेमेंट करें"→"पेमेंट हो गयी"/"Make payment"→"Payment done" (states what the system detected). PayG info card: "₹300 सिक्योरिटी फीस होती है"/"₹300 security fee", "इसके अलावा कोई भी पेमेंट की अनुमति नहीं है"/"No other payments are permitted", "कस्टमर अपनी ऐप में QR कोड से भी पेमेंट कर सकता है"/"The connection can also pay via the QR code in their app" (`:298-321`).
- Failure and status screens; polling: a failed `/home/tasks` fetch during polling is logged and swallowed — the loop just retries after the interval (`InstallationViewModelNew.kt:763-776`); nothing is shown to the technician while waiting, and there is no visible indication of how many attempts have run or any way to cancel the wait except leaving the screen.
- Ends as:

---

**Technician app — Install wizard: Power-Up Timer (S13)** (`PowerUpTimerScreen`, `ui/screens/PowerUpTimerScreen.kt:51-166`)
- Reached from: S12 polling success.
- Shows: a 328dp hero image (`netbox_power_masked.webp`) plus a countdown seeded from the real duration of `img/power_on.mp3` (rounded up to the next whole second, `:66`), ticking down once per second while the audio plays.
- Actions: no buttons. Auto-advances 500 ms after the audio's `onCompletionListener` fires (`:92-97`) → `onNext` → nav graph fires `onNext = { navigateTo(... "s14") }` (no VM call). Close → shared exit dialog.
- Defaults and ranges: countdown length = actual `img/power_on.mp3` duration (not a fixed number); auto-advance delay 500 ms (code default).
- Messages: "व्योम नेट बॉक्स को स्विच ऑन करें"/"Switch on the Wiom Net Box" (`:105-108`); "इसमें 1-2 मिनट का समय लग सकता है"/"This can take 1–2 minutes" (`:156-159`).
- Failure and status screens; polling: none visible — if the MediaPlayer fails to prepare (`runCatching`, `:57`), `seconds` stays 0 and `audioComplete` never flips, so the screen **never auto-advances** and shows no error (silent stall).
- Ends as:

---

**Technician app — Install wizard: Switch-On Confirm (S14)** (`SwitchOnConfirmScreen`, `ui/screens/SwitchOnConfirmScreen.kt:43-95`)
- Reached from: S13 auto-advance, **or** directly from S8's Aadhaar-close branch when the pre-paid bypass fires (`state == INSTALLATION_IN_PROGRESS_POST_FEE && feeStatus == PAID`) — in that case S8c/S12/S13 are skipped entirely.
- Shows: the same hero image as S13 (visual continuity — the comment at `:33-40` says the s13→s14 transition is designed to read as one screen with the bottom affordance swapping from countdown to checkbox).
- Actions: latch-once checkbox "नेट बॉक्स ऑन कर दिया है"/"Net Box is switched on" → 600 ms delay → `onNext` → nav graph calls `vm.onSwitchOnConfirmed()` (analytics-only, `trackFunnel(Events.SWITCHON_CONFIRMED)`, `InstallationViewModelNew.kt:83` — no backend step closes) then navigates to `s11`. Close → shared exit dialog.
- Defaults and ranges: none.
- Messages: same title as S13; checkbox "नेट बॉक्स ऑन कर दिया है"/"Net Box is switched on" (`:88-91`).
- Failure and status screens; polling: none.
- Ends as:

---

**Technician app — Install wizard: Customer Details (S11)** (`CustomerDetailsScreen`, `ui/screens/CustomerDetailsScreen.kt:78-303`)
- Reached from: S14 checkbox (or the pre-paid-bypass path's S14).
- Shows: a customer info card (name, mobile from `vm.customerMobile` if non-blank, address via shared `streetHomeAddress` helper if non-blank, a hardcoded "100 Mbps" speed label, `:134-193`) and an Aadhaar section rendering the front/back images — preferring BE-resolved presigned HTTPS view URLs (`vm.aadhaarFrontViewUrl`/`aadhaarBackViewUrl`, refreshed via `vm.resolveAadhaarViewUrls()` on a `snapshotFlow` over the two URL fields, `:88-108`) and falling back to the in-memory capture bitmaps when the view URL hasn't resolved yet (e.g. after process death).
- Actions: download icon on the Aadhaar card header → `AadhaarDownloader.downloadAadhaarToDeviceStorage` (saves to device storage, preferring bitmaps then falling back to the resolved URLs, `:216-236`). Primary CTA "ISP अकाउंट बनायें"/"Create ISP Account" → sets local `showIspEducation = true`, which slides in **this same screen's own embedded copy** of `IspRechargeAudioScreen` as a full-screen overlay (`:285-301`). That overlay's own "ठीक है" CTA calls `{ showIspEducation = false; onNext() }` — and the nav-graph's `onNext` for S11 is wired not to a route navigation but to `{ sheetStep = IspAccountSheetStep.Method }` (`InstallationNavGraph.kt:280`), opening the `IspAccountMethodSheet` bottom sheet in place. **Conflict worth flagging to the author**: picking a method in that sheet (Self-via-portal / WhatsApp / Call) then calls `vm.submitShared { ...; navigateTo(... "s15") }` (`InstallationNavGraph.kt:287-326`), and route `s15` renders `IspRechargeAudioScreen` again as a full navigation screen (see S15 row below) — so the technician is shown the identical PayG/ISP-recharge audio-and-badge screen twice in a row: once as S11's own inline overlay, then again as the dedicated S15 route immediately after. Sheet 1 → "ऑफिस भेजकर"/"Send to office" opens sheet 2, whose "WhatsApp से"/"WhatsApp" or "कॉल कर के"/"Call" are the two office channels (`IspAccountMethodSheet` / `StubScreens`-adjacent file `IspAccountMethodSheet.kt:53-94`). Sheet is dismissible by outside-tap/back (`onDismissRequest = onDismiss`, no `dismissOnBackPress/ClickOutside` override, so default dismissible = true). "Self" path → `vm.submitShared { IspAccountActions.launchPortalChrome(context); navigateTo(...) }`; "WhatsApp" path → shares customer details (name, mobile, address, plan speed, both Aadhaar images/URLs) via `IspAccountActions.shareCustomerDetailsOnWhatsApp` on the Activity's `lifecycleScope` (survives the screen leaving composition, deliberately not `rememberCoroutineScope()` — comment at `InstallationNavGraph.kt:244-250`) before navigating; "Call" path → `IspAccountActions.launchDialer(context)`. `vm.submitShared` closes `InstallationStepType.SHARED` — but short-circuits (skips the API call entirely) if `completedStep >= 3` is already true server-side, to avoid a 400 `GUARD-ES-INSTALL-10` step-ordering error on a resume (`InstallationViewModelNew.kt:1264-1270`).
- Defaults and ranges: hardcoded "100 Mbps" speed shown regardless of the actual plan (`:181`, not sourced from server in this screen).
- Messages: "कस्टमर डिटेल्स"/"Connection details" (`:113`); "ISP अकाउंट बनायें"/"Create ISP Account" (`:278`); sheet titles "ISP अकाउंट कैसे बनाना चाहते हैं?"/"How do you want to create the ISP account?" and "ऑफिस कैसे भेजना चाहते हैं?"/"How do you want to send it to office?" (`IspAccountMethodSheet.kt:102-105,139-142`).
- Failure and status screens; polling: `submitShared` failure shows toast key `share.error.failed` via `WiomLabels.get`, stays on screen (`InstallationViewModelNew.kt:1279-1283`).
- Ends as:

---

**Technician app — Install wizard: ISP Recharge Audio (S15)** (`IspRechargeAudioScreen`, `ui/screens/IspRechargeAudioScreen.kt:55-171`) — second rendering of the same composable also embedded inline in S11 (see conflict noted there).
- Reached from: as a dedicated route, reached after S11's ISP-method sheet closes (Self/WhatsApp/Call path), **after** the technician already saw this same content as S11's inline overlay.
- Shows: same badge image as S3/S8c; plays `img/isp_recharge.mp3`, driven by the real `MediaPlayer` duration (not a guessed timer, `:70-88`) — `vm`, `customerName`, `customerMobile` parameters are accepted but marked `@Suppress("UNUSED_PARAMETER")` (unused in this screen's body, `:56-58`).
- Actions: no button until audio completes; tertiary "ठीक है"/"Got it" → `onNext` → navigates to `s16`. Close/system-back → shared exit dialog.
- Defaults and ranges: audio duration from the real file.
- Messages: "कस्टमर का 30 दिन, 100 Mbps का ISP रिचार्ज करें"/"Recharge the connection's 30-day, 100 Mbps ISP plan" (`:121-126`) — hardcoded 30-day/100 Mbps text regardless of the actual plan.
- Failure and status screens; polling: none.
- Ends as:

---

**Technician app — Install wizard: ISP Form (S16)** (`IspFormScreen`, `ui/screens/IspFormScreen.kt:114-995`, state in `IspFormViewModel.kt`)
- Reached from: S15 CTA.
- Shows: a progressive-reveal form, each section gated on the previous being valid (`AnimatedVisibility`, `:202-226`): (1) Net Box ID (9-digit serial) with an inline 3-state validator (idle→spinner→check) calling `repository.verifyDevice(deviceId)` (`IspFormViewModel.kt:233-264`) — on success stores the returned `InventoryModel` and reveals the device-class branch; (2) a VLAN dropdown (UNTAG default / TAG reveals a 1–4094 VLAN-ID field) shown for every device regardless of class — the code comment notes this **intentionally diverges** from the Flutter reference, which gated VLAN on ONT devices only (`IspFormScreen.kt:195-200`); (3) for `DeviceClass.ROUTER`, a Connection Type radio (Fiber/Copper); (4) ISP Type radios (PPPoE default / Static IP / DHCP); (5) the matching body — PPPoE (Username with its own inline verify-exists check via `repository.verifyUsername`, Password with show/hide, optional Service Name) / Static IP (IP/Subnet/Gateway with IPv4 + cross-field subnet validation) / DHCP (no fields, an informational strip only).
- Actions: Net Box ID inline arrow → `onVerifyDevice` → `repository.verifyDevice`; verified state shows a green check + "बदलें"/edit link (`vm.onEditDevice`) that wipes the whole downstream branch (connection type / VLAN / ISP type / PPPoE / Static IP) so stale validation doesn't carry over to a different device (`IspFormViewModel.kt:200-232` comment). PPPoE username inline arrow → `onVerifyPppoeUsername` → `repository.verifyUsername`; if the username already exists server-side, opens `UsernameExistsDialog` with server-supplied message text (falls back to hardcoded Figma copy if absent, `IspFormUiState.kt:52-56`) instead of marking verified. Primary CTA "नेट बॉक्स तैयार करें"/"Ready the device" (visible only once `state.ctaEnabled`) → `ispVm.onSubmitCta { showWifiDialog = true }` → opens a system-style `AlertDialog` ("WiFi से कनेक्ट करें"/"Connect to WiFi") whose "कनेक्ट करें"/"Connect" button pushes the form's credentials onto the shared VM (`vm.setConnectionCredentials(...)`) and calls `vm.readyTheDevice(inventory, ispType)` (`IspFormScreen.kt:268-286`). `readyTheDevice` runs up to 3 attempts of `repository.validateMac` with an 11 s delay + WiFi re-scan between retries (`InstallationViewModelNew.kt:1603-1660`+), surfaced on-screen as a non-dismissable `ValidateMacOverlay` ("डिवाइस वेरिफाई हो रहा है…"/"Verifying device…", showing "Attempt N/3" after the first retry, `IspFormScreen.kt:916-947`). On the 3rd failure, a `NoSignalDialog` ("नेट बॉक्स सिग्नल नहीं मिला"/"No Net Box signal") offers "दोबारा कोशिश करें"/"Try again", which resets and retries the same `readyTheDevice` call (`:950-980`). On success, the screen's own `LaunchedEffect` requires **both** `validateMacPhase == SUCCESS` **and** `vm.isRouterWifiConnected` before calling `onNext()` (`:141-156`) — wired in the nav graph to `vm.onIspFormSubmitted()` + `vm.onWifiConnectConfirmed()` (both analytics-only) then navigation to `s17` (`InstallationNavGraph.kt:375-384`). A B6 preflight WiFi gate (phone's WiFi radio off / on a non-Wiom SSID / empty scan) can block `validateMac` before it starts, surfacing a separate `PreflightDialogHost` dialog instead (`IspFormScreen.kt:161-170`).
- Defaults and ranges: VLAN default UNTAG, VLAN ID range 1–4094 when TAG; ISP Type default none-selected with PPPoE listed first; `validateMac` max attempts = 3, retry delay 11 s (code default, `InstallationViewModelNew.kt` comment).
- Messages: "ISP डिटेल्स भरें"/"Enter ISP details" (`:182`); "नेट बॉक्स तैयार करें"/"Ready the device" vs mid-submit "भेजा जा रहा है…"/"Submitting…" (`:247-250`); "DHCP पर कुछ भरने की ज़रूरत नहीं है..."/"DHCP needs no extra fields..." (`:620-627`).
- Failure and status screens; polling: `verifyDevice`/`verifyUsername` failures show inline `isError` + helper text under the field (server error message or a generic fallback) — retriable by re-tapping the inline validate arrow. `validateMac`'s overlay is non-dismissable by design (`dismissOnBackPress/dismissOnClickOutside = false`, `IspFormScreen.kt:912-915`) — the technician cannot cancel mid-retry.
- Ends as:

---

**Technician app — Install wizard: Placement Check / NetBox Camera / NetBox Review (S17–S19)** (`PlacementCheckScreen`, `NetboxCameraScreen`, `NetboxReviewScreen`, `ui/screens/DevicePhotoScreens.kt:71-129`, shared scaffold at `:264-400`; camera/review bodies shared with 3-Pin and Wiring in `ui/screens/PhotoCaptureScreen.kt:73-301`)
- Reached from: S16 CTA success.
- Shows (S17, `DevicePhotoCheckScaffold`): a composite "right placement" reference image, plays `netbox_placement.mp3`, and ticks down a **shared** budget `vm.devicePhotoTimerSeconds` (seeded at 60, `InstallationViewModelNew.kt:339`) that the three Check screens (S17/S20/S23) all draw from and pause on — each visit decrements only while its own audio plays, so the next Check screen resumes from wherever the shared counter was left (`DevicePhotoScreens.kt:256-261` comment). Checkbox reveals only once audio completes; no auto-advance on timer alone. (S18, `PhotoCaptureScreen` shared body): live rear-camera preview, title "नेट बॉक्स की फोटो लें"/"Capture Net Box photo". (S19, `PhotoReviewScreen` shared body): captured bitmap full-bleed, retake icon top-right.
- Actions: S17 checkbox "नेट बॉक्स सही जगह पर लगाया गया है"/"Net Box placed in the right spot" → 450 ms delay → `onNext` → nav graph calls `vm.onPlacementCheckSubmitted()` (analytics-only) then `InstallationScreen.nextAfter("s17")` → `s18`. S18 shutter → captures, sets `vm.netboxPhotoData`, calls `vm.cacheDevicePhotoFile(context, bmp, DEVICE)` (writes a JPEG to cache dir now so the eventual upload at S29 doesn't need the bitmap in memory, `DevicePhotoScreens.kt:99-104`), then `vm.onDevicePhotoCaptured("netbox")` (analytics-only) → `nextAfter("s18")` → `s19`. S19 "Continue" → `vm.releaseDevicePhotoBitmap(DEVICE)` (frees the bitmap; the on-disk file from S18 is what S29 reads) → `nextAfter("s19")` → `s20`; retake → `vm.discardDevicePhoto(DEVICE)` (deletes bitmap + on-disk file) → `navController.popBackStack()` (back to S18, not forward).
- Defaults and ranges: shared `devicePhotoTimerSeconds` seeded at 60 (code default).
- Messages: "पक्का करें कि नेट बॉक्स किसी सही जगह रखा है"/"Make sure the Net Box is placed in the right spot" (`:74-77`); "फ्रिज, टीवी और मेटल के सामान जैसे अलमारी से दूर है"/"Away from fridges, TVs and metal items like cupboards" (`:78-81`); "इसमें 1-2 मिनट का समय लग सकता है"/"This can take 1–2 minutes" (shared with S13's phrasing).
- Failure and status screens; polling: camera capture error (`ImageCaptureException`) is silent — no retry prompt surfaces (`PhotoCaptureScreen.kt:200-202`).
- Ends as:

---

**Technician app — Install wizard: 3-Pin Info / Camera / Review (S20–S22)** (`ThreepinInfoScreen`, `ThreepinCameraScreen`, `ThreepinReviewScreen`, `DevicePhotoScreens.kt:134-190`)
- Reached from: S19 "Continue".
- Shows: same `DevicePhotoCheckScaffold` pattern as S17, playing `threepin_instructions.mp3`, continuing the same shared 60 s budget.
- Actions: checkbox "3-पिन प्लग सही से लगा दिया है"/"3-pin plug connected correctly" → `vm.onThreepinAcknowledged()` (analytics-only) → `nextAfter("s20")` → `s21`. S21 shutter → `vm.threepinPhotoData` + `vm.cacheDevicePhotoFile(..., THREE_PIN)` → `vm.onDevicePhotoCaptured("threepin")` → `s22`. S22 Continue → `vm.releaseDevicePhotoBitmap(THREE_PIN)` → `s23`; retake → `vm.discardDevicePhoto(THREE_PIN)` → pop back to S21.
- Defaults and ranges: same shared timer budget as S17/S23.
- Messages: "फोटो में व्योम वाला 3 पिन साफ दिखना चाहिए"/"Wiom's 3-pin plug must be clearly visible in the photo" (`:137-140`); "नेट बॉक्स का एडाप्टर हमेशा व्योम वाले 3 पिन में ही लगाएं..."/"Always plug the Net Box adapter into the Wiom 3-pin..." (`:141-144`).
- Failure and status screens; polling: same as S17–19 (silent capture failure).
- Ends as:

---

**Technician app — Install wizard: Wiring Check / Camera / Review (S23–S25)** (`WiringCheckScreen`, `WiringCameraScreen`, `WiringReviewScreen`, `DevicePhotoScreens.kt:195-246`)
- Reached from: S22 "Continue".
- Shows: same scaffold, no subtitle this time (`subtitle = null`, `:202`), plays `wiring_instructions.mp3`.
- Actions: checkbox "वायरिंग सही तरीके से की गयी है"/"Wiring done correctly" → `nextAfter("s23")` → `s24` (no VM call — unlike S17/S20, there is no `onWiringCheckSubmitted`-style analytics call wired at this transition). S24 shutter → `vm.wiringPhotoData` + `vm.cacheDevicePhotoFile(..., WIRING)` → `vm.onDevicePhotoCaptured("wiring")` → `s25`. S25 Continue → `vm.releaseDevicePhotoBitmap(WIRING)` then `vm.submitDevicePhotos(context) { navigateTo(... nextAfter("s25")) }` → `s26`. **`submitDevicePhotos` does not close any backend step here** — it only caches router MAC/SSID to prefs (as a safety net in case the VM is rebuilt before S29) and calls `onSuccess()` immediately; the comment explains the actual `DEVICE_PHOTO` step close and the three photo uploads are deferred to S29 (SpeedTest) entry, after the SSH ping succeeds, to avoid a WiFi-binding race (`InstallationViewModelNew.kt:1383-1401`). Retake on S25 → `vm.discardDevicePhoto(WIRING)` → pop back to S24.
- Defaults and ranges: same shared timer.
- Messages: "फोटो लेने से पहले पक्का करें कि वायरिंग सही से की है"/"Before taking the photo, make sure the wiring is done correctly" (`:198-201`); "वायरिंग + नेट बॉक्स की फोटो लें"/"Capture wiring + Net Box photo" (`:218`).
- Failure and status screens; polling: none new; the real DEVICE_PHOTO-close failure (if any) would only surface later, on S29 entry, not here — a technician who exits after S25 has no indication whether the photos actually reached the backend.
- Ends as:

---

**Technician app — Install wizard: S26 two-minute fallback overlay** (`TwoMinFallbackContent`, `ui/screens/TwoMinFallbackContent.kt:48-169`) — rendered by `ProvisioningLoadingScreen` (S26, already covered in `technician-app.md`) once `vm.twoMinPhase` leaves `Idle`; confirmed wired at `FinalStepScreens.kt:160-161`. Adds detail the first reader did not open.
- Reached from: S26, automatically, after the 298 s router-config budget (`RouterConfigOrchestrator.BUDGET_SECONDS`) expires without success.
- Shows: `vm.twoMinPhase` (a `StateFlow`) — `Running(secondsRemaining)` shows a green spinner + "डिवाइस तैयार हो रहा है…"/"Device is getting ready…" + an mm:ss countdown; `Expired` shows a red ✕ + "कनेक्ट नहीं हो सका"/"Could not connect" + a "फिर से जाँचें"/"Check Again" CTA; `InternetOk`/`Idle` render nothing (host's existing `LaunchedEffect` on S26 auto-advances once `isInternetReady` flips).
- Actions: close (X, top-right) and system back both set `vm.showExitDialog = true` — opens the shared "Stop installation?" sheet rather than popping navigation directly; confirming there exits the wizard and cancels the 120 s timer (`vm.exitSetup()` → `twoMinController.cancel`, comment at `:52-57`). "फिर से जाँचें"/"Check Again" (only in `Expired`) → `vm.enterWebViewFallback()` → opens the manual WebView config screen (below).
- Messages: as above; "मैन्युअल कॉन्फ़िगरेशन के लिए \"फिर से जाँचें\" टैप करें"/"Tap \"Check Again\" to configure manually" (`:137-141`).
- Failure and status screens; polling: `Expired` is itself the failure state; no automatic retry, only the manual CTA.
- Ends as:

---

**Technician app — Install wizard: S26 manual WebView configuration** (`WebViewConfiguringContent`, `ui/screens/WebViewConfiguringContent.kt:65-256`) — also rendered by S26's `ProvisioningLoadingScreen` once `vm.webViewActive` is true (`FinalStepScreens.kt:155-156`). Adds detail the first reader did not open.
- Reached from: the two-minute fallback's "Check Again" CTA, or the WebView's own "Try again" on a WiFi-reconnect failure.
- Shows: an embedded `WebView` loading the router's admin page at `vm.resolvedLoginPlan.baseUrl` (null while a live SSH firmware read resolves the plan — body shows a spinner meanwhile). Auto-fills credentials via injected JS on every page load, **except** for TP-Link devices (`deviceType == "tp"`), which rely on HTTP basic auth instead (`:70-76`, mirroring a Flutter-side special case). `vm.webViewStatus == WifiFailed` replaces the WebView with an explicit error + retry.
- Actions: Close (X) → `vm.showExitDialog = true` (same shared sheet as the two-minute fallback; comment confirms it also cancels the 120 s timer / drops the router-WiFi binding via `exitSetup`). "जारी रखें"/"Continue" (top-right) → `vm.onWebViewContinue()` — re-enters the two-minute fallback flow. On `WifiFailed`, "दोबारा कोशिश करें"/"Try again" → `vm.enterWebViewFallback()` again.
- Messages: "राउटर WiFi से दोबारा कनेक्ट नहीं हो पाया। कृपया राउटर के पास जाएँ और दोबारा कोशिश करें।"/"Couldn't reconnect to the router WiFi. Move closer to the router and try again." (`:223-226`).
- Failure and status screens; polling: `onReceivedError`/`onReceivedHttpError`/`onReceivedHttpAuthRequest` are all logged (`WiomLog`) but none of them change `pageLoaded` or surface a UI error for a bad page load — only the `WifiFailed` VM status produces a visible error screen; a WebView page that fails to load for another reason (DNS, cleartext-blocked, timeout) shows an indefinite spinner with no on-screen error.
- Ends as:

---

## Not this workflow

- `StubScreens.kt` (`ui/screens/StubScreens.kt`) — defines a private, unused `StubScreen` composable. Its own trailing comment (`:97-98`) says S17–S25 and S26–S32 are all ported as real files elsewhere; no other file in this candidate set calls `StubScreen(`. Dead code, not a reachable screen.
- `InstallDrilldownRepository.kt`, `InstallDrilldownViewModel.kt` (`feature/home/.../install/`) — these back the Install Drilldown screen (S0, the task detail page before the wizard launches), already fully covered by `technician-app.md`'s drilldown row. Opened here only to confirm `markArrivedAtSite`'s call site and `WiomLabels` merge behaviour; no new rows needed.
- `TimerAudioCheckScreen.kt` (`ui/screens/TimerAudioCheckScreen.kt`) — a generic "play audio → progress bar → right/wrong comparison cards → checkbox" composable with a doc comment claiming it backs S17/S20/S23. `grep` for `TimerAudioCheckScreen(` across `feature/installation/src/main/java/` finds no call site outside its own definition — S17/S20/S23 are actually served by `DevicePhotoScreens.kt`'s own `DevicePhotoCheckScaffold` (documented above), which duplicates the same pattern independently. Dead code with a stale comment, not a reachable screen.

## Not read

- `IspFormViewModel.kt` beyond the sections cited above (full file ~600+ lines) — opened the Device ID / PPPoE username verify methods and the `IspFormUiState` validity getters; the Static-IP field-level validators (`onStaticIpAddressChange` etc., lines ~460-545) were not individually traced, only referenced via the `StaticIpForm` composable's bindings.
- `InstallationViewModelNew.kt` (full file, 2600+ lines) — not itself a listed candidate for this reader; opened only the specific methods backing the screens above (`acceptPayg`, `markArrivedAtSite`, `uploadSelfie`/`submitSelfie`, `submitAadhaar`, `resolveAadhaarViewUrls`, `submitShared`, `pollUntilSecurityFeePaid`, `onPaymentChecklistConfirmed`/`onSwitchOnConfirmed`/`onPlacementCheckSubmitted`/`onThreepinAcknowledged`/`onIspFormSubmitted`/`onWifiConnectConfirmed`/`onDevicePhotoCaptured` (all analytics-only), `cacheDevicePhotoFile`/`releaseDevicePhotoBitmap`/`discardDevicePhoto`, `submitDevicePhotos`, `scanWifiEarly`, `readyTheDevice`). The `validateMac` retry loop's body past the attempt-counting shown here, and `preflightWifi()`'s exact gating conditions, were not traced line-by-line.
- `InstallationNavGraph.kt` — read in full (all 769 lines); this is the controller for every screen above.

## Experiment / remote-config

None found specific to S3–S25. The two flags already recorded in `technician-app.md` (`IvrFeatureFlag.isIvrOn`, `SwapFeatureFlag.isSwapEnabled`) are declared outside this candidate set and are not read by any S3–S25 screen.
