# Customer recharge and refund — pointer notes

Code root: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (read-only snapshot, read 2026-10-10).
Path prefixes: `CA/` = `CustomerApp-KOTLIN/`; `REN/` = `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/`;
`CJ/` = `customer-java/`; `HUB/` = `wiom-hub/`.

---

## A. Customer app — renewal payment path (after Bill Summary "Pay")

### A0. Entry from Bill Summary
- Pay button calls `onProceedToPayment(uiState.totalAmount)` — `REN/ui/BillSummaryScreen.kt:488`.
- NavGraph: if `viewModel.shouldShowHighRiskWarning()` → NightRechargeBottomSheet, else `navigate(RenewalRoute.RenewalPaymentMethod(amount))` — `REN/navigation/RenewalNavGraph.kt:704-716`.
- `shouldShowHighRiskWarning()` returns hard-coded `false` (real check commented out) — `REN/viewmodel/BillSummaryViewModel.kt:388-393`. So the night sheet is never shown today.
- Route args: `RenewalPaymentMethod(amount: Int)`, `RenewalPaymentProcessing(transactionId, amount, juspayStatus="")`, `RenewalJuspayPayment(amount)`, `RenewalQrPayment(amount)`, `RenewalQrWhatsAppWaiting(amount)`, `RenewalPaymentSuccess(amount, transactionId="")`, `RenewalPaymentFailed(amount)`, `RenewalPaymentPending(transactionId, amount)` — `CA/core/common/src/main/java/com/wiom/core/common/navigation/RenewalRoutes.kt:39-46`.

### A1. View model shared across screens
- `RenewalPaymentViewModel` is created on the RenewalPaymentMethod back-stack entry; Juspay, Processing, QR and QR-WhatsApp screens reuse that entry's instance (`hiltViewModel(paymentMethodEntry)`) — `REN/navigation/RenewalNavGraph.kt:770-773, 810-813, 852-855, 891-894`.
- Success, Failed and Pending screens each take a fresh `hiltViewModel()` (not the payment-method instance) — `REN/navigation/RenewalNavGraph.kt:917, 955, 987`.
- UI state defaults: `paymentPendingSecondsLeft = 300`, `paymentStatus = null`, `isTransactionCreated=false` — `REN/viewmodel/RenewalPaymentViewModel.kt:32-49`.
- On init: `planDays = selectedPlan.timeLimit / 86400` (selected plan looked up from `renewalDataStore` recommendedPlans + payGPlans by `selectedPlanId`); `txnDate` = device date now, format `dd MMM yyyy`; `wifiName` = `data.wifiDetails?.ssid`; `mobile` = `sessionManager.userMobile`; `planValue` = "`$days days`" / "`$days दिन`" — `REN/viewmodel/RenewalPaymentViewModel.kt:80-103`.

### A2. Create-transaction request (`createTransaction`)
- Method: `REN/viewmodel/RenewalPaymentViewModel.kt:105-226`.
- Endpoint: `POST api/AddOnPayment/CreateTransaction` — `CA/core/network/src/main/java/com/wiom/core/network/PaymentApiService.kt:17-20`; base URL `payments` = `$PROD_GATEWAY/payment-old-service/` (QA: `$QA_GATEWAY/payment-old-service/`) — `CA/core/network/src/main/java/com/wiom/core/network/AppConfig.kt:159,182`; wired at `CA/core/network/src/main/java/com/wiom/core/network/di/NetworkModule.kt:296-297`.
- Body = `CreateTransactionRequest(mobile, amount, queue, queueKeyName, extraData)` with `extraData.hyperSdkVersion` overwritten by build constant — `CA/core/data/src/main/java/com/wiom/core/data/repository/BookingRepository.kt:1037-1064`.
- `queue = AppConfig.current.renewalQueue` (prod `https://sqs.ap-south-1.amazonaws.com/780604660019/customer.fifo`, QA `https://sqs.ap-south-2.amazonaws.com/099219084111/customer.fifo`) — `REN/viewmodel/RenewalPaymentViewModel.kt:151`; `AppConfig.kt:171,194`.
- `queueKeyName = "RENEWAL_CAPTURE_PAYMENT"` — `REN/viewmodel/RenewalPaymentViewModel.kt:152`.
- `extraData` fields set (`REN/viewmodel/RenewalPaymentViewModel.kt:153-174`):
  - `paymentKey = null`; `pay_via = APP` if `skipUpiIntent` else `QR` (line 108); `flow = "Renewal"`; `nasid = sessionManager.nasId`; `planId = selectedPlan.id`;
  - `advancePay`: `false` if plan days < 28, else `isRechargeBeforeExpiry(activePlan.expiryTime, daysThreshold = 2)` = true when (expiry date − now) in whole days > 2; false on null/parse error (lines 114-120, 422-434);
  - `wiomMember = false`; `subscription = false` (autopay flag is always false on this path);
  - `couponIds = "[<id>]"` or `""`; `couponCode = "['<code>']"` or `""`; `couponDiscount` = coupon.discount, capped at ceil(price × percentage/100) when `percentage > 0` (price = `onlinePayableAmount ?: price`) — lines 122-127, 436-449;
  - `mobile`; `appVersion`; `offerPlanRewardId = data.appliedOfferRewardId`; `offerId = data.appliedOfferId` (read from store, not re-resolved; null off the offer rail) — lines 166-173.
- `ExtraData` defaults that are also serialized: `isEligibleForPaygMigration = true`, `planAmount=null`, `groupName=null`, `planDuration=null` — `CA/core/model/src/main/java/com/wiom/core/model/SendOtpRequest.kt:187-220`; Json has `encodeDefaults = true` — `CA/core/network/src/main/java/com/wiom/core/network/di/NetworkModule.kt:157-162`.
- `amount` sent = the route `amount` (Bill Summary `totalAmount`) — `REN/navigation/RenewalNavGraph.kt:704,714`; `RenewalPaymentMethodScreen.kt:160`.
- On success: when not `skipUpiIntent`, also calls `POST api/PGDirectAPIWorks/InitiateUPIPayment` (`orderId`) for a `upi://` intent URL → `qrPaymentLink`; `qrShortUrl` = `jusPayResponse.paymentLinks.shortUrl ?: .web`; stores `transactionId`, `orderId`, `sdkPayload` — `RenewalPaymentViewModel.kt:176-220`; `PaymentApiService.kt:29-32`; `BookingRepository.kt:1102-1110`.
- On failure: `isLoading=false, isTransactionCreated=false, error=e.message` — `RenewalPaymentViewModel.kt:221-224`. No error UI was found on the payment-method screen reading `error` (screen file has no reference to `uiState.error`) — `REN/ui/RenewalPaymentMethodScreen.kt:61-277`.
- `updateTransaction(payVia)`: only if a transaction exists; for APP rewrites `sdkPayload.payload.udf4 = "APP"`; sends `POST api/AddOnPayment/UpdateTransaction` with `amount = 0`, `udfParams{flow="Renewal", pay_via}` — `RenewalPaymentViewModel.kt:360-384`; `BookingRepository.kt:1066-1092`; `PaymentApiService.kt:34-37`.

### A3. Payment method screen (`RenewalPaymentMethodScreen`)
- Title `strings.paymentMethodTitle(amount)`: hi "₹$amount के भुगतान का तरीका चुनें" `REN/strings/RenewalStrings.kt:522`; en "Choose payment method for ₹$amount" `:863`.
- Card (shown only once Juspay SDK `isInitiated`, shimmer before) — `REN/ui/RenewalPaymentMethodScreen.kt:73,135-215`. Labels: hi "UPI / ऑनलाइन भुगतान" / "UPI, क्रेडिट/डेबिट कार्ड..." `RenewalStrings.kt:523-524`; en "UPI / Online payment" / "UPI, Credit/Debit Card..." `:864-865`.
- Card tap: sets `onlinePaymentRequested=true`; if not loading: if a transaction already exists with sdkPayload → `updateTransaction(APP)`, else `createTransaction(amount, skipUpiIntent=true)` — `RenewalPaymentMethodScreen.kt:147-163`. When `sdkPayload` non-empty and online requested → `onJuspayReady()` → navigate `RenewalJuspayPayment` — `:86-90`; `RenewalNavGraph.kt:747-749`.
- 30 s safety net: 30 000 ms after sdkPayload set, `clearSdkPayload()` — `RenewalPaymentMethodScreen.kt:92-98`.
- Link "I don't have UPI/card" (hi "मेरे पास UPI/कार्ड नहीं है" `RenewalStrings.kt:525`; en `:866`) → `onQrPayment()` → navigate `RenewalQrPayment` — `RenewalPaymentMethodScreen.kt:228-238`; `RenewalNavGraph.kt:750-760`.
- Back (system or top bar) → `resetSdkPayloadAndTransaction()` then pop — `RenewalPaymentMethodScreen.kt:76-79,116-119`.
- Loader overlay while `isLoading || sdkPayload != null` and online requested — `:261-275`.
- On entry: reset Juspay completed/failed, cancel status polling — `RenewalNavGraph.kt:727-731`.

### A4. Juspay (online payment kit) screen (`RenewalJuspayPaymentScreen`)
- Shows only a spinner — `REN/ui/RenewalJuspayPaymentScreen.kt:143-154`.
- Calls `juspayService.process(sdkPayload)` once SDK initiated and payload present; exception in process → `onJuspayCompleted()` — `:95-108`.
- `process_result` handling — `:53-81`:
  - `isRequestComplete == false` → `onJuspayFailed()`;
  - status `charged` → `juspayResultStatus="charged"`, `onJuspayCompleted()`;
  - status `pending_vbv` or `authorizing` → status stored, `onJuspayCompleted()`;
  - anything else → `onJuspayFailed()`.
- Completed (and transactionId non-empty) → navigate `RenewalPaymentProcessing(transactionId, amount, juspayStatus)` popping Juspay — `:122-126`; `RenewalNavGraph.kt:785-795`.
- Failed → navigate `RenewalPaymentFailed(amount)` popping Juspay — `:129-133`; `RenewalNavGraph.kt:796-802`.
- Back: forwarded to SDK `onBackPressed()`; if not handled → `onJuspayFailed()` — `:47-50`.
- 30 s safety net clearing sdkPayload — `:111-116`.

### A5. Processing screen (`RenewalPaymentProcessingScreen`)
- Decision logic — `REN/ui/RenewalPaymentProcessingScreen.kt:49-81`:
  - If `juspayStatus == "charged"`: **no server call**; waits 3 000 ms then `onSuccess()` (lines 50, 57-59).
  - Else: starts `checkPaymentStatus(transactionId, keepPollingOnPending=true)`, waits up to 30 000 ms for a terminal status (SUCCESS/CHARGED/FAILED/AUTHENTICATION_FAILED/FAILURE).
    - Timeout: `juspayStatus == "authorizing"` → `onPending()`; otherwise → `onFailure()` (line 71). (So `pending_vbv` or empty status on timeout → Failed screen.)
    - Terminal: minimum 3 s display, then SUCCESS/CHARGED → `onSuccess()`, else `onFailure()`.
- Status endpoint: `GET api/wiomapi/checkPaymentStatus?transactionId=…&planType=1&pg=100` on payment-old-service; app reads `response.data.status` — `PaymentApiService.kt:22-27`; `BookingRepository.kt:1094-1100`.
- `checkPaymentStatus` poll: every 5 000 ms, up to 41 attempts (`while (paymentPollCount <= 40)`); terminal = SUCCESS, CHARGED, FAILED, AUTHENTICATION_FAILED, FAILURE (PENDING/PENDING_VBV also terminal only when `keepPollingOnPending=false`); network errors logged to Crashlytics and polling continues; after the loop ends sets `paymentStatus="FAILED"` — `RenewalPaymentViewModel.kt:228-260`.
- Navigation: success → `RenewalPaymentSuccess(amount, transactionId)` with `popUpTo<PlansScreen>{inclusive}`; failure → `RenewalPaymentFailed`; pending → `RenewalPaymentPending(transactionId, amount)` — `RenewalNavGraph.kt:823-844`.
- Back: `DefaultBackHandler` (pops if still on top) — `RenewalNavGraph.kt:808`; `CA/core/common/src/main/java/com/wiom/core/common/navigation/DefaultBackHandler.kt:28-37`.
- Copy: hi "धैर्य रखें" / "भुगतान की स्थिति जाँची जा रही है" / "भुगतान पूरा होने तक यह स्क्रीन बंद न करें।" `RenewalStrings.kt:528-530`; en "Please wait" / "Checking payment status" / "Do not close this screen until payment is complete." `:869-871`.

### A6. Pending screen (`RenewalPaymentPendingScreen`)
- On start: `startPendingPaymentTimer` (or `resumePendingPaymentTimer` when the app launched into this route) — `REN/ui/RenewalPaymentPendingScreen.kt:41-47`.
- Timer 300 s; start time, txnId, amount persisted to session (`saveRenewalPaymentPending`) — `RenewalPaymentViewModel.kt:268-275`; `BookingRepository.kt:1512-1516`. Resume computes `300 − elapsed` — `RenewalPaymentViewModel.kt:277-287`.
- Countdown display `m:ss` — `RenewalPaymentPendingScreen.kt:97-103`.
- Poll: every 10 000 ms `checkPaymentStatus`; stops on SUCCESS/CHARGED/FAILED/AUTHENTICATION_FAILED/FAILURE or when seconds left ≤ 0 — `RenewalPaymentViewModel.kt:301-319`.
- Outcome: SUCCESS/CHARGED → clear pending state → Success; FAILED/AUTHENTICATION_FAILED/FAILURE → Failed; timer reaching 0 → clear → `onTimerExpired` → **Failed screen** — `RenewalPaymentPendingScreen.kt:49-67`; `RenewalNavGraph.kt:1005-1023`.
- App relaunch: if a pending start time exists, elapsed < 5 min and txnId non-empty → start destination `RenewalPaymentPending`; else cleared — `CA/app/src/main/java/com/wiom/app/AppViewModel.kt:319-332`; `CA/app/src/main/java/com/wiom/app/MainActivity.kt:285-288`; `isResuming` flag `RenewalNavGraph.kt:990`.
- Back: `DefaultBackHandler` — `RenewalNavGraph.kt:985`.
- Copy: hi "इसमें थोड़ा समय लग रहा है" / "बेफ़िक्र रहें, भुगतान कन्फर्म होते ही आपको सूचित कर दिया जाएगा।" `RenewalStrings.kt:533-534`; en "Payment may take a few more minutes" / "Please rest assured, we'll notify you once the payment is confirmed." `:874-875`. (No code in this screen sends a notification; not traced further.)

### A7. QR / scan-to-pay screen (`RenewalQrPaymentScreen`)
- On entry, if no transaction exists → `createTransaction(amount)` (skipUpiIntent=false → `pay_via="QR"`, fetches UPI intent URL) — `REN/ui/RenewalQrPaymentScreen.kt:64-68`.
- QR bitmap generated from `qrPaymentLink` (the `upi://` intent URL); shimmer while null — `:92-94, 296-304`.
- Polls `checkPaymentStatusOnce()` every 5 000 ms, **no attempt cap** (`while(true)`): SUCCESS/CHARGED → `onSuccess()` (→ Success screen, popUpTo PlansScreen); FAILED/AUTHENTICATION_FAILED/FAILURE → `onBack()` (pops back to the payment-method screen; no Failed screen); other values keep polling — `:70-90`; `RenewalNavGraph.kt:876-884`.
- "Share on WhatsApp" row (shown when `qrShortUrl` non-null): `updateTransaction(LINK)`, navigates to WhatsApp-waiting, opens WhatsApp share (fallback chooser) with message body — `:124-193`.
- Back: top bar `onBack`; system back `DefaultBackHandler` — `:102`; `RenewalNavGraph.kt:850`.
- Copy (hi `RenewalStrings.kt:546-558`, en `:887-899`): title "अगर आपके पास UPI/Card नहीं है" / "If you don't have UPI or a card"; step 1 "उन्हें यह QR code दिखाएँ" / "Show them this QR code"; step 2 "इस QR पर ₹$amount का भुगतान करवा दें" / "Ask them to make a ₹$amount payment using this QR."; "आपकी प्रक्रिया आगे बढ़ जाएगी।" / "Your process will move forward."; amount "अमाउंट ₹$amount" / "Amount ₹$amount"; WhatsApp label "WhatsApp पर शेयर करें" / "Share on WhatsApp" (`:634`, `:975`); WhatsApp body en "Namaste 🙏 … I'm paying for my Wiom Net recharge. Recharge amount is ₹$amount. … I'll return the amount to you later via cash or UPI." (`:899`).

### A8. QR WhatsApp-waiting screen (`RenewalQrWhatsAppWaitingScreen`)
- No polling. Button "भुगतान पूरा होने पर यह बटन दबाएँ" / "Click here after payment is done" (`RenewalStrings.kt:562`, `:903`) → one `checkPaymentStatusOnce()`; SUCCESS/CHARGED → Success screen; anything else → pending dialog — `REN/ui/RenewalQrWhatsAppWaitingScreen.kt:84-97`; `RenewalNavGraph.kt:905-909`.
- Title "अपने दोस्त के भुगतान पूरा करने का इंतजार करें" / "Wait for friend to complete the payment" (`:561`, `:902`).
- Pending dialog: `Dialog(onDismissRequest = { showPendingDialog = false })` (default properties → dismissable by back and outside tap); text "भुगतान अभी तक बाकी है!" / "Payment is still pending!"; button "ठीक है" / "OK" only closes the dialog, sends nothing — `:130-165`; strings `:563-564`, `:904-905`.
- Back (system and top bar) → `updateTransaction(QR)` then pop to QR screen — `:59-73`.

### A9. Success screen (`RenewalPaymentSuccessScreen`)
- Reached only after: Juspay `charged` + 3 s (no server check) or server status SUCCESS/CHARGED (Processing, Pending, QR, WhatsApp-waiting) — see A5–A8.
- Shows (`REN/ui/RenewalPaymentSuccessScreen.kt:67-94, 166-259`):
  - title hi "भुगतान सफल हुआ!" / en "Payment successful!" (`RenewalStrings.kt:542`, `:883`);
  - "अमाउंट: ₹X" / "Amount: ₹X" — X = route `amount` (the amount the app sent, not a server value);
  - account card: WiFi name (`renewalDataStore.wifiDetails.ssid`), mobile (session);
  - transaction card: Plan = "`N days`"/"`N दिन`" from selected plan `timeLimit/86400`; Transaction date = **device date at view-model creation** (`dd MMM yyyy`); Transaction ID = route `transactionId` — labels `REN/strings/PaymentSuccessStrings.kt:12-24`; values `RenewalPaymentViewModel.kt:80-103`.
  - No plan start/end date and no server-provided value is shown.
- CTA "चैट मे जानकारी देखें" / "View details in the chat" → navigate `ChatRoute.ChatScreen` with `popUpTo(0){inclusive}` — `PaymentSuccessStrings.kt:16,23`; `RenewalNavGraph.kt:944-948`.
- No BackHandler on this destination — `RenewalNavGraph.kt:915-951`.
- Analytics on load incl. `trackMigrationPaymentSuccess(payable = amount)` — `RenewalNavGraph.kt:922-933`.

### A10. Failed screen and retry (`RenewalPaymentFailedScreen`)
- Copy: hi "भुगतान असफल रहा!" / "डेबिट की गई कोई भी राशि 4-7 दिनों के अंदर वापस आ जाएगी।" / button "दुबारा भुगतान करें" (`RenewalStrings.kt:537-539`); en "Payment failed!" / "Any amount if debited will get refunded within 4-7 days." / "Retry payment" (`:878-880`). Content + button appear after the Lottie animation finishes — `REN/ui/RenewalPaymentFailedScreen.kt:51-55, 66-93`.
- Retry: `resetTransactionCreated()` on the Failed screen's own (fresh) view model, then navigate `RenewalPaymentMethod(amount)` popping Failed — `RenewalNavGraph.kt:968-979`. The new PaymentMethod entry gets a new view model (`isTransactionCreated=false`), so tapping the card calls `createTransaction` again → **a new transaction** — `RenewalPaymentMethodScreen.kt:156-161`.
- No BackHandler on this destination — `RenewalNavGraph.kt:953-982`.

---

## B. Customer app — RechargeOptionsScreen (first recharge, pay-at-install arms)

Note: the file is at `CA/feature/booking/src/main/java/com/wiom/feature/booking/ui/recharge/RechargeOptionsScreen.kt` (not `ui/plans/`).

- Who reaches it: only the chat CTA action `seeRechargeOptions` (`ACTION_SEE_RECHARGE_OPTIONS`) → `ChatNavigationEvent.OpenRechargeOptions` → `navigate(BookingRoute.RechargeOptions)` — `CA/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:1907-1914, 3533`; `CA/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:550-552`. No app-side condition on the action (any message carrying it opens the page). The route KDoc names it the "pay-at-install arms' … page" — `CA/core/common/src/main/java/com/wiom/core/common/navigation/BookingRoutes.kt:322-337`; the PaymentKeys doc names the arms J4R and J4N — `CA/core/model/src/main/java/com/wiom/core/model/SendOtpRequest.kt:172-178`. Which arms' chat scripts send the CTA is decided server-side (not in app code).
- Separate from `FirstRechargeSelection` (G/H flows, actions `openFirstRechargePage_g` / `openFirstRechargePage_h` / `confirmFirstRechargePage_h`) — `BookingRoutes.kt:317-320, 333-335`; `ChatViewModel.kt:1895-1924`.
- On entry: `loadSavedBookingData()`, `ensureVariantFromBooking(refreshAnchorPlan=false)`, `fetchPlans()` (plans-by-location catalog), then `j2ViewModel.loadVisibleOffer(lat,lng,mobile)` (errors → no offer) — `CA/feature/booking/src/main/java/com/wiom/feature/booking/navigation/BookingNavGraph.kt:3358-3395`.
- What it shows — `RechargeOptionsScreen.kt:111-197, 217-437`:
  - Title hi "अपना पहला रिचार्ज चुनें" / en "Choose your first recharge" — `CA/feature/booking/src/main/java/com/wiom/feature/booking/ui/recharge/RechargeOptionsStrings.kt:41-42`.
  - Rows = catalog capped at `J2SduiStateMapper.MAX_PLANS`; one row open at a time; price `₹{plan.price}` shown in open row; offer chip when `offerFreeDays(plan, offer) > 0`; "best offer" row badge — `RechargeOptionsScreen.kt:124-130, 233-234, 291, 300-301`.
  - Button inside open row: hi "₹$price का रिचार्ज चुनें" / en "Choose the ₹$price recharge" — `RechargeOptionsStrings.kt:51-52`; `RechargeOptionsScreen.kt:380-381`.
  - Empty catalog: "रिचार्ज के दाम नहीं आए" / "Recharge prices didn't load" + "दोबारा कोशिश करें" / "Try again" (re-calls `fetchPlans`) — `RechargeOptionsStrings.kt:74-78`; `BookingNavGraph.kt:3500`.
- Select tap (`BookingNavGraph.kt:3441-3499`): guarded against double tap; loader caption "आपको पेमेंट पेज पे ले जा रहे हैं..." / "Taking you to the payment page..." (`RechargeOptionsStrings.kt:66-68`); calls `recordFirstRechargePlanInfo(plan, offer)`.
  - `recordFirstRechargePlanInfo`: sets selection, resolves mobile (state → saved booking → session), builds `{planId, planAmount, planDuration (plan.timeLimit seconds, else days×86400)}`, adds `offerPlanRewardId = offer.offerPlanRewardIdFor(plan.id)`; returns false on no mobile / incomplete plan / request failure — `CA/feature/booking/src/main/java/com/wiom/feature/booking/viewmodel/BookingViewModel.kt:3538-3560, 2015-2030`.
  - Request: `PATCH booking/plan-info` body `UpdatePlanInfoRequest(mobile, planId, planAmount, planDuration, offerPlanRewardId)` on the booking-service base URL — `CA/core/network/src/main/java/com/wiom/core/network/BookingApiService.kt:186-190`; `CA/core/data/src/main/java/com/wiom/core/data/repository/BookingRepository.kt:1200-1218`.
  - Failure → stays on page, snackbar "कुछ गड़बड़ हो गई, दोबारा कोशिश करें" / "Something went wrong, please try again" — `BookingNavGraph.kt:3457-3468`; `RechargeOptionsStrings.kt:61-63`.
  - Success → navigate `InstallationRoute.SecurityDepositSummary(amount = plan.price, planId, planAmount = plan.price, planDays, freeDays, offerEligible, offerId, paymentKey = "installationPayment", groupName = costBreakdownVariant.key)` — `BookingNavGraph.kt:3469-3496`. The comment states no deposit is added on these arms (`:3472-3475`).

---

## C. Customer app — chat sticky banner, recharge CTAs, pushes

### C1. Server source of the status
- Endpoint: `GET WgPolicy/GetCustomerStatus?accountId=<accountId>` — `CA/core/network/src/main/java/com/wiom/core/network/CustomerApiService.kt:75-78`, base URL `env.customer` = `$PROD_GATEWAY/customer-service/customer/` — `CA/core/network/src/main/java/com/wiom/core/network/AppConfig.kt:183` (QA `:160`); `CA/core/network/src/main/java/com/wiom/core/network/di/NetworkModule.kt:300-302`.
- Called inside `RenewalRepository.loadAllRenewalData()` in parallel with 10 other calls (recommended plans, mandate, active plan, wifi details, coupons, migration eligibility, security deposit, recovery info, customer state, basic info) — `CA/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:71-122`.
- Stored as `CustomerStatus.fromString(data)`; on call failure / null data the previous stored value is kept — `RenewalRepository.kt:203`. Unknown strings → `UNKNOWN` — `CA/core/model/src/main/java/com/wiom/core/model/RenewalModels.kt:9-22`.
- App enum values: ACTIVE, GRACE, ROUTER_REFUND_ORDER_CREATED, ROUTER_REFUND_ORDER_PROCESSING, ROUTER_REFUND_ORDER_FAILED, ROUTER_REFUND_ORDER_COMPLETED, UNKNOWN("") — `RenewalModels.kt:9-16`.
- If plans, active-plan and status calls all fail, `loadAllRenewalData` throws ("सभी ज़रूरी डेटा लोड नहीं हो सके — कृपया दोबारा कोशिश करें"); chat only logs this — `RenewalRepository.kt:177-179`; `ChatViewModel.kt:690-692`.
- Also re-read after `cancelRefundOrderCreated()` (blank status ignored) — `RenewalRepository.kt:539-556`.

### C2. Mapping status → ChatStickyState (renewal customers)
- `CA/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:705-712`:
  - ACTIVE → NET_ACTIVE
  - GRACE → INTERNET_INACTIVE
  - ROUTER_REFUND_ORDER_CREATED → INTERNET_INACTIVE
  - ROUTER_REFUND_ORDER_PROCESSING → REFUND_IN_PROCESS
  - ROUTER_REFUND_ORDER_COMPLETED → SERVICE_STOPPED
  - anything else (ROUTER_REFUND_ORDER_FAILED, UNKNOWN) → NET_ACTIVE
- Override: on the install-completion transition (booking `integrationPoint == VERIFY_HAPPY_CODE`) the override NET_ACTIVE wins — `ChatViewModel.kt:620-629, 635-641`.
- Booking (non-renewal) customers use `computeStickyState(bookingData)` from the booking record instead (status −9/−10 → SERVICE_STOPPED; VERIFY_HAPPY_CODE → NET_ACTIVE; group/address rules → SETUP_PENDING / BOOKING_ADDRESS_PENDING / BOOKING_DONE) — `ChatViewModel.kt:1273-1334`.
- Banner text — `CA/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt:765-801`: "घर का नेट: <ssid>" / "Ghar ka Net: <ssid>"; status: SERVICE_STOPPED "सेवा बंद कर दी गई है"/"Service suspended"; NET_ACTIVE "चालू है"/"Live"; INTERNET_INACTIVE "नेट रुका हुआ है"/"Net inactive"; REFUND_IN_PROCESS "रिफंड प्रक्रिया में है"/"Refund in process"; BOOKING_DONE "बुकिंग हो गई ✓"; SETUP_PENDING "सेटअप बाकी है"; BOOKING_*_PENDING "बुकिंग अधूरी है". CTA only for INTERNET_INACTIVE: "रिचार्ज करें"/"Recharge".
- Banner CTA tap: INTERNET_INACTIVE → `onRecharge()`, every other state → `onCompleteBooking()` (but only INTERNET_INACTIVE has a CTA label) — `ChatScreen.kt:308-314`. `onRecharge`: MIGRATION_ELIGIBLE → FreeTrialCarousel; NOT_ELIGIBLE → `PlansScreen(fromOffer = hasVisibleOffer)` — `ChatNavGraph.kt:644-653`.

### C3. When the status is (re)loaded
- Chat view-model init: renewal path if stored installation status == "INSTALLED" or saved booking `integrationPoint == "VERIFY_HAPPY_CODE"` → `initRenewalFlow()` → `loadRenewalSession()` (whoAmI, then `loadAllRenewalData`) — `ChatViewModel.kt:506-520, 584-607, 642-733`.
- Mid-flow switch from booking to renewal on VERIFY_HAPPY_CODE (booking fetch at init and after new messages are revealed) — `ChatViewModel.kt:1135-1145, 1169-1183`.
- After payment success the Success CTA navigates to `ChatRoute.ChatScreen` with `popUpTo(0){inclusive}` (`REN/navigation/RenewalNavGraph.kt:944-948`) — a fresh chat destination, so a new ChatViewModel init runs the load above (inference from nav scoping; not separately verified at runtime).
- ON_RESUME only re-reads saved booking data; for renewal flow the sticky is left unchanged (`stickyState = if (isRenewalFlow) it.stickyState else …`) — `ChatNavGraph.kt:346-369`; `ChatViewModel.kt:1214-1222`.
- No polling of `GetCustomerStatus` was found (only callers: `RenewalRepository.kt:86, 548`). `loadAllRenewalData` is also called from Manage and Plans view models — `REN/viewmodel/ManageViewModel.kt:121`; `REN/viewmodel/PlansViewModel.kt:160`.

### C4. Chat CTA actions that lead to plans / recharge (`onCtaClick`, `ChatViewModel.kt:1792-2573`)
- `"openPlanPage"`, `"plansPage"` — `ChatViewModel.kt:2030-2086`:
  - if stored status == ROUTER_REFUND_ORDER_COMPLETED → saves the reply and triggers workflow `recharge_service_not_available` (`CA/core/model/src/main/java/com/wiom/core/model/WorkFlows.kt:37`); no navigation;
  - else MIGRATION_ELIGIBLE → FreeTrialCarousel; NOT_ELIGIBLE → for `plansPage` with a VIP coupon (`vipOfferCoupon != null`) and no visible offer → VipMembership; otherwise → `PlansScreen(fromOffer = hasVisibleOffer)` — `ChatViewModel.kt:448-460, 2060-2083`; `ChatNavGraph.kt:453-464, 518-520`.
- `seeRechargeOptions` → RechargeOptions (section B) — `ChatViewModel.kt:1910-1914`.
- `"openFirstRechargePage_g"`, `"openFirstRechargePage_h"` → `FirstRechargeSelection()`; `"confirmFirstRechargePage_h"` → fetches booking `planId` then `FirstRechargeSelection(preSelectedPlanId)` — `ChatViewModel.kt:1895-1924`; `ChatNavGraph.kt:542-548`. (The literal strings `chooseFirstRecharge` / `confirmFirstRecharge` appear only in comments/KDoc, not as case labels — e.g. `CA/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargeSelectionScreen.kt:59,76-78`.)
- `"viewRewardsPage"` (`CTA_VIEW_REWARDS_PAGE`) → MyRewards; KDoc calls it the `seeOfferRewards` CTA — `ChatViewModel.kt:105, 374, 2122-2127`. Literal `"seeOfferRewards"` is not a case label.
- `"openPaymentPage"` → installation payment with saved `sdAmount` — `ChatViewModel.kt:1991-1999`.
- `"paymentHistoryPage"` → PaymentHistory; `"myCouponsPage"` → Coupons — `ChatViewModel.kt:2110-2120`.
- No case label named `"recharge"` exists; unknown actions: `send_message_<wf>` → saves reply + triggers workflow `<wf>`; others only save the reply — `ChatViewModel.kt:2537-2571`.

### C5. Pushes and plan-page links
- FCM: `onMessageReceived` returns immediately when the app process is foreground (`IMPORTANCE_FOREGROUND`) — **push dropped, no notification created**; otherwise, if data non-empty, CleverTap `CTFcmMessageHandler().createNotification` — `CA/app/src/main/java/com/wiom/app/WiomFirebaseMessagingService.kt:25-41`.
- Deep link parsing: route = `utm_campaign` param or last path segment, lower-cased, accepted only if in `{planpage, returnboxpage, addupipage}` — `CA/core/data/src/main/java/com/wiom/core/data/deeplink/DeepLinkManager.kt:161-190, 282-285, 333`. Intents parsed in `MainActivity` (onNewIntent and launch) and Branch callbacks — `CA/app/src/main/java/com/wiom/app/MainActivity.kt:201-210, 399-413, 470-503, 568-605`.
- Consumption in chat after chat data loads (`isChatLoading == false`) — `ChatNavGraph.kt:179-245`:
  - `planpage`: only if status ∈ {ACTIVE, GRACE, ROUTER_REFUND_ORDER_CREATED} (`canRecharge`) → MIGRATION_ELIGIBLE → FreeTrialCarousel, NOT_ELIGIBLE → `PlansScreen(fromOffer = hasVisibleOffer)`; else stays on chat (log only).
  - `returnboxpage`: status ∈ {ACTIVE, GRACE} and no pickup ticket → RouterRecovery.
  - `addupipage`: deposit ≠ 0 and pickup ticket exists and no UPI → RouterRecoveryUpi(selfDrop = canRenew).

---

## D. Customer app — Manage screen (autopay row, payment history) and mandate routes

### D1. Autopay row and "Active" badge
- `showAutoPay = mandateInfo != null && activePlanInfo != null && !activePlan.isRemoved() && mandate.everOptedAutoPay` — `REN/viewmodel/ManageViewModel.kt:69-75`; `isRemoved()` = `wgStatus == "REMOVED"` — `CA/core/model/src/main/java/com/wiom/core/model/RenewalModels.kt:125`.
- `isAutoPayActive = showAutoPay && mandate.mandateStatus == "ACTIVE" && !mandate.revokeStatus` — `ManageViewModel.kt:76-78`.
- Row shown only when `!isRouterRefundCompleted` (status ≠ ROUTER_REFUND_ORDER_COMPLETED) and `showAutoPay`; badge text when active: hi "एक्टिव है" / en "Active"; row title "ऑटो-पे" / "Autopay" — `REN/ui/ManageScreen.kt:189-198`; `REN/strings/RenewalStrings.kt:401-402, 743-744`.
- Mandate data source: `GET WgPolicy/GetMandateInfo?accountId=` (customer-service) in `loadAllRenewalData` — `CA/core/network/src/main/java/com/wiom/core/network/CustomerApiService.kt:65-68`; `RenewalRepository.kt:79-81, 201`; server `CJ/src/main/java/com/wiom/controller/CustomerController.java:37-40`.
- Manage loads the renewal store itself if not yet loaded — `ManageViewModel.kt:118-126`.

### D2. Payment history
- Row "भुगतान की जानकारी" / "Payment History" always shown — `ManageScreen.kt:218-223`; `RenewalStrings.kt:406, 748`.
- App call: `GET WgPolicy/GetCustomerPlanPurchaseHistory?mobile=&nasId=` — `CustomerApiService.kt:90-94`; `RenewalRepository.kt:262-269`.
- App mapping: rows with `refundStatus == 1` (refunded) or `0` (refund pending) are **dropped**; `paymentStatus == 1` → SUCCESS, anything else → PENDING; list keeps SUCCESS and PENDING only — `RenewalRepository.kt:558-591, 268`.
- Server: `CJ/src/main/java/com/wiom/controller/CustomerController.java:91-101` → `CustomerPlanHistoryService.GetCustomerPlanPurchaseHistory` — payment-service transactions (`GET /api/OnlineTxnApi/GetTransactionList?mobile=` via Feign `payment`, base `${app.client.config.payment.base-url}`) from the last 15 days with paymentStatus ≠ 0, merged with `HomeRouterPlan` rows by NAS (36-month window) — `CJ/src/main/java/com/wiom/service/impl/CustomerPlanHistoryService.java:55-56, 68-76, 109-178, 325-333`; `CJ/src/main/java/com/wiom/client/payment/PaymentClient.java:23-28, 57-58`.

### D3. Restart mandate — `customerApi.restartMandate`
- App: `POST WgPolicy/DeleteJobCancelMandate` body `{mobile}` on customer-service; on any non-exception response sets `revokeStatus=false` locally; response body (JsonObject) not inspected — `CustomerApiService.kt:111-114`; `RenewalRepository.kt:446-452`; `CA/core/model/src/main/java/com/wiom/core/model/RenewalModels.kt:395-397`; caller `REN/viewmodel/AutoPayViewModel.kt:79-90`.
- customer-java: **no controller route found** for `DeleteJobCancelMandate`. `CustomerController` is `@RequestMapping("/WgPolicy")` and has no such mapping (`CJ/src/main/java/com/wiom/controller/CustomerController.java:23`); grep over `CJ/src/main` finds the name only in the service interface/impl (`CJ/src/main/java/com/wiom/service/IScheduledJobService.java:14`; `CJ/src/main/java/com/wiom/service/impl/ScheduledJobService.java:208`), which no controller calls. No `server.servlet.context-path` in `CJ/src/main/resources/application.yml:238-239`.

### D4. Cancel mandate (Stop autopay) — `ScheduleJobCancelMandate`
- App: `POST ScheduleJobCancelMandate` body `{accountId, reasons (JSON string), otherReason}`; on any non-exception response sets `revokeStatus=true` locally (response not inspected) — `CustomerApiService.kt:106-109`; `RenewalRepository.kt:395-407`; `RenewalModels.kt:388-392`; caller `REN/viewmodel/StopAutoPayReasonViewModel.kt:75-84`.
- Server route: `CJ/src/main/java/com/wiom/controller/HomeController.java:167-180` (`@RequestMapping("/")`, `:29`).
  - Branch: if `mobile != null && mobile.isEmpty()` → `ScheduleJobCancelMandate(mobile, reasons)`; else → `ScheduleJobCancelMandateV2(accountId, reasons)` (`:170-175`). The app sends no `mobile`, so V2 runs.
  - V2 returns `false` when accountId null, mandate null or status ≠ ACTIVE, or on exception; else returns `taskExecutionServiceV2.revokeMandateStatus(accountId, false, mandate)` (which informs Juspay REVOKED when mandate ACTIVE) — `CJ/src/main/java/com/wiom/service/impl/ScheduledJobService.java:168-205`; `CJ/src/main/java/com/wiom/service/impl/TaskExecutionServiceV2.java:43-61`.
  - On `false`: `dotNetJson(FAILURE, false)` → **HTTP 200** with body `{status: 1, msg: "", data: false}` — `HomeController.java:176-178`; `CJ/src/main/java/com/wiom/controller/CoreController.java:93-95`; `CJ/src/main/java/com/wiom/model/ResponseStatus.java:8-9`.
  - Combined with D4 app handling: an HTTP-200 failure body is treated by the app as success.

---

## E. customer-java — `GET /WgPolicy/GetCustomerStatus` (banner source)

- Controller: `CJ/src/main/java/com/wiom/controller/CustomerController.java:215-225`; returns `{status:0, data:<string>}`; if the service throws → `{status:1, msg:"An error occurred while getting customer status", data:null}` (HTTP 200). The service itself catches all exceptions (below), so this branch is reached only if exceptions escape it.
- Service: `CJ/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1001-1048`:
  1. accountId null or 0 → `ACTIVE` (log text says ROUTER_REFUND_ORDER_COMPLETED but returns ACTIVE) — `:1005-1008`.
  2. NAS id not resolvable from customer record → `ROUTER_REFUND_ORDER_COMPLETED` — `:1011-1015, 1050-1063`.
  3. `orderStatus` = customer-profile-service `GET /plan-recommendations/api/security-deposit/order-status?accountId=` (null on error/empty) — `:1018, 1065-1077`; `CJ/src/main/java/com/wiom/client/customerprofile/CustomerProfileServiceClient.java:36-37`. That endpoint maps the latest SD order: CREATED→`ROUTER_REFUND_ORDER_CREATED`, PROCESSING→`ROUTER_REFUND_ORDER_PROCESSING`, FAILED→`ROUTER_REFUND_ORDER_FAILED`, SUCCESSFUL→`ROUTER_REFUND_ORDER_COMPLETED`, others (CLOSED, ROUTER_PICKED_BUT_NO_UPI) → enum name; no order → null — `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:1386-1428`.
  4. No plan found for the NAS (`getPlanExpiryByDeviceLimit` not found / no homeRouterPlanUser) → `GRACE` — `:1022-1026`.
  5. NAS device detached (inventory lookup returns null; lookup exception = treated as attached) → `resolveDetachedDeviceStatus`: orderStatus null or CLOSED → `ROUTER_REFUND_ORDER_COMPLETED`; ROUTER_PICKED_BUT_NO_UPI → `ROUTER_REFUND_ORDER_CREATED`; else orderStatus passed through — `:1029-1033, 1079-1094, 1105-1113`.
  6. Device attached → `resolveAttachedDeviceStatus` — `:1036-1042, 1116-1140`:
     - orderStatus ∈ {null, CLOSED, ROUTER_REFUND_ORDER_CREATED, ROUTER_PICKED_BUT_NO_UPI} (`PLAN_WINDOW_STATUSES` `:76-80`, `:1142-1144`): today (UTC day) ≤ expiry day → `ACTIVE`; today > expiry → `GRACE`. (`gracePeriodEnd` = expiry + plan `routerPickupDaysAfterExpiry` or default, `:1038, 1096-1102`, is computed and passed but not used in any comparison inside `resolveAttachedDeviceStatus`.)
     - otherwise ROUTER_PICKED_BUT_NO_UPI → CREATED (unreachable after the first block), null → CREATED (unreachable), else orderStatus passed through (i.e. `ROUTER_REFUND_ORDER_PROCESSING` / `_FAILED` / `_COMPLETED`).
  7. Any exception → `GRACE` — `:1044-1047`.
- Possible returned values therefore: ACTIVE, GRACE, ROUTER_REFUND_ORDER_CREATED, ROUTER_REFUND_ORDER_PROCESSING, ROUTER_REFUND_ORDER_FAILED, ROUTER_REFUND_ORDER_COMPLETED (server enum also has EXPIRED, PICKUP_INITIATED, PICKUP_COMPLETED, ROUTER_PICKED_BUT_NO_UPI, CLOSED — `CJ/src/main/java/com/wiom/enums/CustomerStatus.java:7-19` — none of which this method returns from the paths above). App maps ROUTER_REFUND_ORDER_FAILED → NET_ACTIVE (C2).

---

## F. Wiom Hub — refunds, diagnostics, chat; customer-java PlanRefundService

Paths below: `HUB/src/...`; server `CJ/src/main/java/com/wiom/...`.

### F1. Hub API client (`HUB/src/api/refund.ts`)
- Base `getBaseUrl('customer') + '/PlanRefund'` — `:4-5`. Calls: `GET PreviewRefundDates?nasId&refundFromDate&refundToDate` (`:106-116`, sends **nasId only**, no transactionId); `POST RequestRefund` (`:118-124`); `GET ListRefundRequests?status&mobile&nasId&page&size` (`:126-140`); `GET GetRefundRequest/{id}` (`:142-147`); `POST ApproveRefund/{id}` (`:149-158`); `POST RejectRefund/{id}` (`:160-169`); `POST RefundByTransaction` body `{transactionId, refundFromDate, refundToDate, requestedBy, remarks}` (`:15-21, 171-179`); `GET DownloadRefundRequests?fromDate&toDate` (`:181-187`).

### F2. Refund Requests LIST page (`HUB/src/containers/cx-module/refund-requests/`)
- Container `RefundRequests.tsx`: title "Refund Requests" / "View and manage plan refund requests" (`:182-187`); page size default 50, options 50/100/150/200 (`:28-29`); API page = UI page + 1 (`:61`); filters persisted in localStorage (`:86-98`); `status !== 0` → toast `response.msg || 'Failed to fetch refund requests'` (`:64-71`); row "View Details" → `/admin` + `CX_REFUND_REQUEST_DETAIL` (`:122-124`); Refresh button re-fetches (`:106-108, 198-202`); no auto-polling.
- "Download CSV" dialog: From/To date required, From ≤ To ("From Date cannot be later than To Date"); downloads `refund_requests_<from>_to_<to>.csv`; error toast "Failed to download refund requests CSV. Please try again." — `RefundRequests.tsx:139-176, 224-290`. Dialog `onClose={handleCloseDownloadDialog}` (blocked while downloading) — `:134-137, 224`.
- Filters `RefundRequestsFilters.tsx`: Mobile text, Status select (All / Pending / Approved / Rejected from `REFUND_STATUSES`) — `:72-91`; `helper.ts:13`. No refundStatus filter in UI (server accepts one — `CJ/controller/PlanRefundController.java:150`).
- Columns `RefundRequestsTable.tsx:25-139`: Request ID (`id`), Mobile, Plan (`planName` or 'N/A'), Remarks, Refund Amount (`₹refundAmount`), Requested On (`requestedTime`, IST format), Requested By, Status chip, Refund Status chip, Actions (eye icon, permission `REFUND_REQUEST_VIEW_DETAILS`).
- Label helpers `HUB/src/containers/cx-module/refund-requests/helper.ts`:
  - `getStatusLabel(status)` (`:38-45`): PENDING→"Pending", APPROVED→"Approved", REJECTED→"Rejected", else raw value or "Unknown". Field = server `status`.
  - `getRefundStatusLabel(refundStatus)` (`:55-61`): INITIATED→"Initiated", SUCCESS→"Success", else raw value or "N/A". Field = server `refundStatus`.
  - Refund scenarios list (`:1-9`): "Shifting beyond 200m", "Poor CSP service / customer dissatisfaction", "RDNI (Never Activated)", "RDNI ( Later Activated)", "CSP unable to provide service", "Permanent technical issue", "Others".

### F3. RefundByTransactionModal (from Plan & Billing bill row)
- Opened from `HUB/src/containers/user-search/customer/customer-detail/PlanAndBilling.tsx:172-175, 1082-1094`. Refund icon (permission `CUSTOMER_MODULE_REFUND_BY_TRANSACTION`) shown when the bill has no existing refund request, is **not the last row** (oldest bill, commented as the booking) and `bill.price` is truthy; a bill with an existing request shows chip "Refund Requested" — `PlanAndBilling.tsx:800-828`. "Existing request" = bill `transactionId` found in `ListRefundRequests?nasId=&page=1&size=100` — `:207-230`.
- Modal `HUB/src/containers/cx-module/refund-requests/RefundByTransactionModal.tsx`:
  - Dismiss: `Dialog onClose={handleClose}`; `handleClose` does nothing while preview/submit is busy, else resets and closes (backdrop click / Esc / X / Cancel all go through it) — `:69-73, 165, 177, 290`.
  - Step 1 fields: Transaction ID (read-only), Refund Scenario * (list above), Remarks * only when "Others", Refund From Date *, Refund To Date * — `:183-275`. Validation messages: "Please select a refund scenario", "Please enter remarks for the selected scenario", "Please select refund from date", "Please select refund to date", "Refund From Date cannot be later than Refund To Date" — `:75-105`.
  - "Preview" → `previewRefundDates(nasId, from, to)` — **keyed by NAS, not by transaction** (`:107-127`; `refund.ts:106-116`). Server: no transactionId → `previewRefundDates(nasId, …)` = active-plan calculation (`CJ/controller/PlanRefundController.java:185-210`; `CJ/service/impl/PlanRefundService.java:466-486`).
  - Step 2 shows `RefundPreviewDetails`: "Review the refund details below before raising the request." + Transaction ID, Refund Scenario, Plan Name, Refund From/To Date, Eligible Refund Days, Max Eligible Days, Recharge Amount (`totalPaidAmount`), Per Day Amount, Refund Amount, Refund Percentage — `RefundPreviewDetails.tsx:17-52`; `RefundByTransactionModal.tsx:277-283`.
  - "Back" clears preview; "Initiate Refund" → `POST RefundByTransaction {transactionId, refundFromDate: preview.refundFromDate, refundToDate: preview.refundToDate, requestedBy: localStorage userInfo email/username/name, remarks: scenario or Others text}` — `:129-162`; `helper.ts:94-105`.
  - Success (`status === 0`): toast `response.msg || 'Refund initiated successfully'` (server msg is "" so the fallback shows), close, re-fetch bills (+ transactions) — `:144-148`; `PlanAndBilling.tsx:1087-1093`. Failure: toast `response.msg || 'Failed to initiate refund'` — `:149-158`.

### F4. Server — `PlanRefundService` (`CJ/src/main/java/com/wiom/service/impl/PlanRefundService.java`)
- **RefundByTransaction** (`:129-188`) via `computeRefundByTransaction` (`:230-318`):
  - Resolves the payment by `transactionId` from payment service `getTransactionDetailsById`; if not found and id ends `_<n>`, retries with the base id (`:836-853, 792-800`). Requires `payableAmount > 0` (`:241-244`).
  - NAS from payment record, else customer by txn mobile (active then archive) (`:864-884`).
  - Plan window from DynamoDB `HomeRouterPlan` rows whose transactionId = base or starts with `base_`: start = earliest start, expiry = latest end (`:257-274`).
  - Age check: payment date (`txn.createDate`, else plan created/start) older than 6 months (UTC) → "Plan is older than 6 months and is not eligible for refund" (`:58, 276-288`).
  - `planTotalDays` = inclusive calendar days start→expiry (`:292-294`).
  - `computeEligibility` (`:653-682`): from ≤ to; both within plan start/expiry dates else "Selected date range must fall within the validity period of the plan"; eligibleDays = inclusive days in the range; max = `planTotalDays` (the today-based cap is commented out, `:669-671`) else "Refund days cannot exceed the remaining eligible plan duration (N days)".
  - Amounts: `perDayAmount = payable / planTotalDays`; `refundAmount = round2(perDay × eligibleDays)`; `refundPercent = round2(eligibleDays/planTotalDays × 100)` (`:305-307`).
  - One active request per base transaction: existing PENDING/APPROVED → "A refund request for this plan already exists with status: …" (`:147-152`; `CJ/src/main/java/com/wiom/repository/postgres/PlanRefundRequestRepository.java:59-66`).
  - Saves a `t_plan_refund_request` row with `status = PENDING`, `planName = null`, `refundStatus` unset (`:154-187`). **No `initiateRefund` call in this method** — despite the comment "raises AND initiates in a single step" (`:179`) and controller KDoc (`CJ/src/main/java/com/wiom/controller/PlanRefundController.java:83-89`).
- **Active-plan path** `calculateRefund(nasId, …)` used by RequestRefund and the NAS-keyed preview (`:541-622`): active plan from `planService.GetActivePlanInfo`; `planTotalDays = timeLimit / 86400`; default range today → today + min(planTotalDays, days to expiry inclusive) − 1; payable from the original (month-1) transaction; same per-day formula; blocks if the plan's transaction already has a PENDING/APPROVED request (`:607-611`).
- **ApproveRefund** (`:338-393`): only from PENDING; optional date override recomputes days/amount with stored perDayAmount (`:351-374`); calls `initiateRefund` (`:376`); then sets `status=APPROVED`, `refundStatus=INITIATED`, approver, time, remarks, `refundMessageId`, `approvedRefundAmount = refundAmount` (`:378-388`) — these are set even when the send returned null (no null check).
  - `initiateRefund` (`:908-933`): FIFO message to the **PAYMENT** queue (group = mobile) with key `REFUND_TRANSACTION` when eligibleDays == planTotalDays, else `CUSTOMER_PARTIAL_REFUND` with integer `refundAmount` (rounded rupees); payload also `{mobile, queue: CUSTOMER queue URL, queueKeyName: "REFUND_STARTED", transactionId}`. `CJ/src/main/java/com/wiom/client/payment/PaymentClientService.java:40-64` (returns null on send failure).
  - No call that changes `HomeRouterPlan` rows / plan end, and no message to any CSP-platform service in this class — the only writes are `refundRequestRepository.save` and the one payment-queue send (`:92, 122, 181, 257, 388, 416, 558, 715, 747, 794, 874, 888, 915, 930-932`). No consumer for `REFUND_STARTED` was found in customer-java (grep: only `TaskExecutionService.java:50, 509` producer-side constants).
- **RejectRefund** (`:395-421`): PENDING only; remarks required; sets REJECTED + approver/time/remarks.
- **Refund-status sync** (`:439-448, 740-755`): runs **only inside `listRefundRequests`** for rows with `refundStatus == INITIATED`; calls payment `getTransactionDetailsById(transactionId)`; if `refundStatus == 1` → sets `SUCCESS`, extracts UTR from `extraParam` (`rrn` → `gateway_response.rrn` → `gateway_response.transactionReferenceId` → `arn`) and saves (`:762-786`). No `@Scheduled` job (grep for `@Scheduled` with "refund" in `CJ/src/main` returns nothing); `getRefundRequest` does not sync (`:459-464`).
- List defaults: page 1, size 20 server-side; status/refundStatus upper-cased; mobile trimmed (`CJ/controller/PlanRefundController.java:145-160`; service `:423-457`).

### F5. Customer detail tab "Network Diagnostics" (`HUB/src/containers/user-search/customer/customer-detail/NetworkDiagnostics.tsx`)
- Left "Live Network Metrics" (needs `deviceId`): `GET https://remote.i2e1.in/Remote/GetLatestDeviceData?deviceId=` (`HUB/src/api/customer.ts:14, 501-503`); empty → "Data is Older than 10 days, Contact admin if there is any issue." (`:446-450`); shows Ping Delay (from router-outage-detection `GET {routerOutageDetection}/api/v1/incidents/device-status`, `customer.ts:516-518`), 2.4 GHz / 5 GHz connected devices, Band Steering, Channel Optimisation, External IP, RX/TX Power (`:456-630`).
- Speed test: `GET remote.i2e1.in/ExternalApi/GetRouterSpeedTestData?deviceId=` on load (`:302-307`; `customer.ts:529-531`); "live" test: checks last data, device ping, `POST remote.i2e1.in/DeviceConfig/SubmitOp`, waits fixed 2 minutes, re-fetches; status texts e.g. "Waiting for speed test to complete (1-2 minutes)..." (`:153-200`; `customer.ts:543-552`).
- Right "Usage in Current Cycle": From/To date pickers, default today−7 days → today (`:19-20, 711-738`); no min/max or range limit in the UI; re-fetches on every date change (`:296-300`). Source: `fetchNasUsage` → `fetchNasUsageFromAggregator` (primary Spartan's Den call commented out) `GET {dataUsageAggregator}/v2/nas/usage?nasid&fromDate&toDate` with header `Authorization: Bearer 123456789` (`customer.ts:596-617`; `HUB/src/api/dataUsageAggregator.ts:24-41`). Server `data-usage-aggregator/src/main/java/in/wiom/datausageaggregator/controller/NasUsageController.java:65-79`: no range cap; 400 on bad date format; 503 when InfluxDB not configured; returns `[{day, data}]` (`.../model/NasDailyUsage.java:4`). Empty → "No usage data available for selected date range" (`:752-757`).

### F6. Customer detail tab "Customer Chat" (`HUB/src/containers/user-search/customer/customer-detail/CustomerChat.tsx`)
- Source: message-orchestrator `GET {messageOrchestrator}/v1/messages?accountId&page&size` (`HUB/src/api/messageOrchestrator.ts:4, 112-125`); page size 10, infinite scroll (120 px threshold), pages 0,1,2… (`:17-18, 60-117`). No polling/refresh timer.
- Shows header "Wiom Customer Chat" / "Conversation with Customer" (`:167-172`), EN/HI toggle choosing `final_message_list` entry by language (fallback first) (`:175-216, 287-289`), messages grouped by day, sender label user→"Customer", SYSTEM→"Wiom" (`:25-29`), time, quoted reply text, message text with **bold** markup, CTA buttons rendered **disabled** (read-only) (`:337-355`). No accountId → "Customer account is not available. Open a customer to view chat." (`:119-127`).

---

## Not found / not read

- No customer-java controller route for `WgPolicy/DeleteJobCancelMandate` (app's `restartMandate`) — service method exists, unrouted (D3).
- `RefundByTransaction` does not initiate the refund (no `initiateRefund` call) despite comments saying it does (F4).
- Not traced: payment-old-service / .NET side of `api/AddOnPayment/CreateTransaction`, `api/wiomapi/checkPaymentStatus` (what statuses it can return beyond those the app checks), and how `RENEWAL_CAPTURE_PAYMENT` on the `customer.fifo` queue is consumed (plan creation after renewal payment).
- Not traced: payment service handling of `REFUND_TRANSACTION` / `CUSTOMER_PARTIAL_REFUND` messages; whether anything acts on `REFUND_STARTED` on the customer queue.
- Not traced: whether any push/notification is sent when a pending renewal payment later confirms (Pending screen copy promises it, A6).
- Not read: `RefundRequestDetail.tsx` (approve/reject UI) and `RaiseRefundModal.tsx` (RequestRefund UI) in `HUB/src/containers/cx-module/refund-requests/`.
- Not read: `FirstRechargeSelectionScreen.kt` / G-H first-recharge flow beyond the chat routing lines; `OfferPlansScreen.kt`, `PlansScreen.kt`, `BillSummaryScreen.kt` beyond the Pay call.
- `isAppInForeground` drop (C5) applies to all FCM data messages; CleverTap in-app or SDK-side foreground rendering was not checked.
- Which booking arms' server scripts emit `seeRechargeOptions` is outside app code (message-orchestrator workflows not read).
