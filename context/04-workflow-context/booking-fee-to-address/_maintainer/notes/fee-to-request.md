# Pointer notes: booking fee paid → install date → address → connection request

Snapshot: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Paths below are relative to it.
Abbreviations used in paths only. App = `CustomerApp-KOTLIN`; BVM = `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/viewmodel/BookingViewModel.kt`.

## 1. Customer app payment of the booking fee

### Backend the app pays through
- `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/PaymentApiService.kt:17-37` — Retrofit: `POST api/AddOnPayment/CreateTransaction`, `GET api/wiomapi/checkPaymentStatus?transactionId&planType=1&pg=100`, `POST api/PGDirectAPIWorks/InitiateUPIPayment`, `POST api/AddOnPayment/UpdateTransaction`.
- `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/di/NetworkModule.kt:296-297` — PaymentApiService built on `env.payments`.
- `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/AppConfig.kt:93,96` — `QA_GATEWAY = "https://customer-gateway-service-qa.i2e1agents.in"`, `PROD_GATEWAY = "https://customer-gateway-service.i2e1.in"`.
- `.../AppConfig.kt:159,182` — `payments = "$QA_GATEWAY/payment-old-service/"` / `"$PROD_GATEWAY/payment-old-service/"`.
- `.../AppConfig.kt:165,188` — `paymentsUpi = ".../payment-new-service/"`; only used by `RenewalRepository.kt:62,389` (verifyVpa), not by booking payment.
- `.../AppConfig.kt:170,193` — `bookingQueue` = `https://sqs.ap-south-2.amazonaws.com/099219084111/booking.fifo` (QA) / `https://sqs.ap-south-1.amazonaws.com/780604660019/booking.fifo` (prod).
- `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/BookingRepository.kt:1037-1064` — `createTransaction(mobile, amount, extraData, queue = AppConfig.current.bookingQueue, queueKeyName = "BOOKING_CAPTURE_PAYMENT")`; sends `CreateTransactionRequest(mobile, amount, queue, queueKeyName, extraData + hyperSdkVersion)`.
- `.../BookingRepository.kt:1074-1092` — `updateTransaction(...)` always sends `amount = 0`, `udfParams(flow = "Booking", pay_via)`.
- `.../BookingRepository.kt:1094-1100` — `checkPaymentStatus` returns `response.data?.status`.
- `.../BookingRepository.kt:1102-1110` — `getUpiIntentUrl(orderId)` → `InitiateUPIPayment` → `pgIntentUrl`.
- `payments-service/src/main/java/com/wiom/payments/adapter/rest/controller/PaymentController.java:22-45` — class comment: "Replaces the legacy `POST /api/AddOnPayment/CreateTransaction`"; maps `/api/payments` (`/initiate`, `/{transactionId}/upi-intent`, `/status/{transactionId}`). No reference to `/api/payments` in the app's booking code (grep of `api/payments` in App: none).

### BookingViewModel payment methods
- BVM:2482-2578 — `createTransaction(amount, skipUpiIntent)`: `payVia = if (skipUpiIntent) APP else QR`; `ExtraData(pay_via, appVersion, planId/planAmount/planDuration only when isVariantEF, groupName = state.costBreakdownVariant.key)`; amount = `amount ?: state.bookingFee`; if not skipUpiIntent fetches UPI intent URL; stores transactionId, orderId, sdkPayload, qrPaymentLink, qrShortUrl (`jusPayResponse.paymentLinks.shortUrl ?: web`).
- BVM:2580-2610 — `updateTransaction(payVia)`: for APP rewrites sdkPayload `payload.udf4 = "APP"` and sets `paymentMode="online"`; fire-and-forget server patch.
- BVM:2614-2657 — `checkPaymentStatus(txnId, keepPollingOnPending)`: loop `while (isActive && pollCount <= 40)`, `delay(5000)`; terminal = `SUCCESS|CHARGED|FAILED|AUTHENTICATION_FAILED|FAILURE`, plus `PENDING_VBV|PENDING` when `!keepPollingOnPending`; on SUCCESS/CHARGED calls `persistPaymentSuccess()`; after the loop ends sets `paymentStatus = "FAILED"`.
- BVM:2665-2678 — `checkPaymentStatusOnce()` single poll.
- BVM:2681-2696 — `startPendingPaymentTimer()`: cancels quick poll, saves start time, persists transactionId into saved BookingData, `paymentPendingSecondsLeft = 300`.
- BVM:2698-2717 — `resumePendingPaymentTimer()`: resumes from saved start time, `remaining = 300 - elapsed`.
- BVM:2731-2756 — `launchPendingPoll()`: `delay(10_000)` per poll while seconds left > 0; terminal set excludes PENDING.
- BVM:2759-2772 — `persistPaymentSuccess()`: tracks `SLOT_CONFIRMED_FIRST_PLAN_PAID` for variant G; saves `paymentStatus = 6` into BookingData; `markNewBookingCycle()`.
- BVM:2775-2783 — `clearPendingPaymentState()`.
- BVM:2855-2869 — `onJuspayCompleted()` / `onJuspayFailed()` and resets (flags only).
- BVM:2895-2915 — `resetPaymentTransaction()` cancels in-flight createTransaction job.

### Screens (paths under `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/`)
- `navigation/SduiBookingActions.kt:200-202` — `usesPayAtInstallCheckout` = J4N, J4R, J5N, J5R (itemised PayAtInstallCheckoutScreen); all other arms get PaymentMethodScreen.
- `navigation/BookingNavGraph.kt:3737-4138` — `composable<BookingRoute.PaymentMethod>`; 3929 `ensureBookingCreatedCore()`; 3932 `checkoutAmountFor`; 3933-3938 if `booking?.paymentStatus == 6` → `navigateAfterBookingPayment` (already paid); 3954-3961 `onJuspayReady` → `JuspayPayment(amount)`, `onQrPayment` → `setPaymentMode("qr")` + `QrPayment(amount)`; 3964-3974 back = `resetPaymentTransaction()`; 4041-4071 picks PayAtInstallCheckoutScreen vs PaymentMethodScreen.
- `ui/PaymentMethodScreen.kt:109-112` — LaunchedEffect opens Juspay when `sdkPayload` set and `paymentMode == "online"`; `:215` reuse → `updateTransaction(PayVia.APP)`; `:220` new → `createTransaction(amount, skipUpiIntent = true)`; `:299` QR exit.
- `ui/PayAtInstallCheckoutScreen.kt:144-147` — same Juspay hand-off; `:421` `updateTransaction(APP)`; `:426` `createTransaction(bookingFee, skipUpiIntent = true)`; `:449` QR exit.
- `ui/JuspayPaymentScreen.kt:56-74` — Juspay `process_result`: `!isRequestComplete` → `onJuspayFailed()`; `charged` → completed; `pending_vbv`/`authorizing` → completed (status carried); else failed. `:126` → `onPaymentInitiated(txnId, amount, juspayStatus)`; `:133` → `onPaymentFailed()`.
- `navigation/BookingNavGraph.kt:4183-4219` — Juspay success → `PaymentProcessing(txnId, amount, juspayStatus)`; failure → `PaymentFailed(amount)`.
- `ui/QrPaymentScreen.kt:68-76` — creates transaction (pay_via QR) if none; `:79-99` polls `checkPaymentStatusOnce()` every 5 s with no cap; SUCCESS/CHARGED → onSuccess; FAILED/AUTHENTICATION_FAILED/FAILURE → `onBack()`.
- `ui/QrWhatsAppWaitingScreen.kt:88-91` — `checkPaymentStatusOnce()`; SUCCESS/CHARGED → onSuccess.
- `navigation/BookingNavGraph.kt:4222-4294` — QR and QR-WhatsApp onSuccess → `navigateAfterBookingPayment`.
- `ui/PaymentProcessingScreen.kt:51-60` — polls `checkPaymentStatus(txnId, keepPollingOnPending = true)` unless juspayStatus == "charged"; `:62-93` charged → 5 s then onSuccess; else waits up to `30_000` ms for terminal; timeout → `authorizing` ⇒ onPending, otherwise onFailure; minimum 5 s on screen.
- `navigation/BookingNavGraph.kt:4297-4338` — Processing: success → `navigateAfterBookingPayment`; failure → `PaymentFailed`; pending → `PaymentPending(txnId, amount)`.
- `ui/PaymentPendingScreen.kt:40-68` — start/resume 5-min timer (300 s) + 10 s poll; SUCCESS/CHARGED → onSuccess; FAILED variants → onFailure; timer ≤ 0 → `onTimerExpired`.
- `navigation/BookingNavGraph.kt:4341-4382` — Pending: success → `navigateAfterBookingPayment`; failure and timer expiry both → `PaymentFailed(amount)`.
- `ui/PaymentSuccessScreen.kt:56-92` — Lottie then `dwellMs` hold, no CTA, then `onContinue()`; `navigation/SduiBookingActions.kt:332` `PAYMENT_SUCCESS_DWELL_MS = 2_000L`.
- `navigation/BookingNavGraph.kt:4385-4447` — Success title: `isZeroSdFlow` ⇒ `rechargeSuccessTitle`, else `paymentSuccessTitle`; amount `"₹${route.amount}"`; onContinue → `DynamicSduiScreen(screenId = J2Screens.SLOT_SELECTION, postPayment = true)` for postPaymentPicksInstallDate arms, else ChatScreen.
- `ui/PaymentFailedScreen.kt:44-52,77,112,118` — `onTryAgain` button (`s.paymentFailedRetry`), title, subtitle; back = onBack.
- `navigation/BookingNavGraph.kt:4450-4497` — Failed: retry and back → `resetTransactionCreated()` then pop to existing PaymentMethod or navigate new `PaymentMethod(amount)`; support-chat icon provided.

### Strings (`strings/BookingStrings.kt`)
- `:374-376` (hi) / `:382-384` (en) — `paymentSuccessTitle` "भुगतान सफल हुआ!" / "Payment successful!"; `rechargeSuccessTitle` "रिचार्ज सफल हुआ!" / "Recharge successful!"; `paymentSuccessAmount` "अमाउंट: " / "Amount: ".
- `:585-587` (hi) / `:872-874` (en) — processing: "धैर्य रखें" / "Please wait"; "₹$amount भुगतान की स्थिति जाँची जा रही है" / "We're checking your payment status"; "भुगतान पूरा होने तक इस स्क्रीन को बंद न करें" / "Don't close this screen until the payment is done".
- `:590-591` (hi) / `:877-878` (en) — pending: "इसमें थोड़ा समय लग रहा है" / "Payment may take a few more minutes"; "बेफ़िक्र रहें, भुगतान कन्फर्म होते ही आपको सूचित कर दिया जाएगा।" / "Please rest assured, we'll notify you once the payment is confirmed."
- `:594-596` (hi) / `:881-883` (en) — failed: "भुगतान असफल रहा!" / "Payment Failed!"; "डेबिट की गई कोई भी राशि 4-7 दिनों के अंदर वापस आ जाएगी।" / "Any amount if debited will get refunded within 4-7 days."; retry "दोबारा प्रयास करें" / "Retry Payment".

### Next screen after payment
- `navigation/BookingNavGraph.kt:5917-5978` — `navigateAfterBookingPayment`: clears pre-login safe state and journey payable amount, `trackBookingFeeCapturedAtPayment()`, `endSduiJourney()`; if `j2PaymentCompletedInSession(isSduiJourney, userMobile)`: arms in `postPaymentPicksInstallDate` → `PaymentSuccess(amount)`, else (J2) → `ChatScreen`; otherwise `needsInstallDatePick()` → native `InstallDateSelection`, else `ChatScreen`.
- `navigation/SduiBookingActions.kt:167-168` — `j2PaymentCompletedInSession = isSduiJourney && userMobile.isNotEmpty()`.
- `navigation/SduiBookingActions.kt:320-326` — `postPaymentPicksInstallDate` = I3, J3, J4N, J4R, J5N, J5R.
- BVM:675-701 — `isSlotFirstBooking()`, `chosenInstallDate()`, `needsInstallDatePick() = isSlotFirstBooking() && chosenInstallDate() == null`.
- `navigation/BookingNavGraph.kt:6014-6034` — relaunch destinations `InstallDateSelection` (native) and `JourneyInstallDateSelection` → `DynamicSduiScreen(SLOT_SELECTION, postPayment = true)`.

## 2. Which arm/group a new booking gets

E = `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt`.
- E:38-133 — `sealed class CostBreakdownFlow(key)`: C, D, E, F, G, H, I, I1, J2, I3, J3, J4N, J4R, J5N, J5R.
- E:147-148 — `isSduiJourney` = J2, I3, J3, J4N, J4R, J5N, J5R.
- E:160 — `isZeroSdFlow` = J2, J3, J4N, J4R, J5N, J5R (I3 not zero-SD).
- E:186 — `isPayAtInstallFunnel` predicate = J4N, J4R, J5N, J5R; E:194 `isJ5Family`.
- E:217-237 — `fromOrNull` recognises all 15 keys; E:260-261 `from(key) = fromOrNull(key) ?: J5N`.
- E:349-409 — `Configs.COST_BREAKDOWN_FLOW`: `key = "cost_breakdown_flow"`, E:363 `defaultVariantKey = J5N`, E:364-365 `RemoteConfigSplit(weightsKey = SplitKey.BOOKING_FLOW)`, E:382-406 `allowedVariantKeys` = I3, J3, `J4`, J4N, J4R, `J5`, J5N, J5R; E:407 `deepLinkParam = WIOM_FLOW_PARAM`.
- E:441-447 — `canonicalBookingFlowKey`: uppercase, apply `RETIRED_ARM_FOLD`, keep only allowed keys.
- E:461-471 — `isLiveBookingFlowArm` (families J4/J5 return false).
- E:498, 504 — `BOOKING_FLOW_FAMILY_J4 = "J4"`, `BOOKING_FLOW_FAMILY_J5 = "J5"`.
- E:518-521 — `deepLinkBookingFlowKey`: unrecognised non-blank deeplink → `J5`.
- E:550-561 — `expandBookingFlowArm`: J4 → J4R if existing customer else J4N; J5 → J5R / J5N.
- E:576-587 — `resolveV4GroupName`: J4N/J4R → `J4`, J5N/J5R → `J5`.
- E:589-593 — `RETIRED_ARM_FOLD`: I → I3, I1 → I3, J2 → J3.
- E:622-637 — `decideBookingFlow`: order deepLink → resolveV4 → remoteConfig → `defaultVariantKey`, then expand family.
- E:269-345 (KDoc) — says live arms "I3 / J3 / J4N / J4R" and "default this compiled **J4N**"; code at E:261 and E:363 says J5N.
- `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/RemoteConfigManager.kt:124-149` — parses RC key `BOOKING_FLOW_SPLIT_I3J4J5` (example in comment `{"I3":0,"J4":0,"J5":100}`); non-positive weights dropped; absent/malformed → empty map.
- `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/AppRemoteConfig.kt:45-59` — `bookingFlowSplit` default `emptyMap()` (KDoc says session runs on compiled default "(I)").
- `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/AbManager.kt:465` — `SplitKey.BOOKING_FLOW -> remoteConfigManager.current.bookingFlowSplit`.
- BVM:437-514 — `applyResolvedVariant`, `resolveVariant`, `settledVariantKey`, `variantWithJourneyLatch`, `resolveV4GroupNameParam()` (settled ?: RC ?: default, collapsed to family).
- BVM:535-545 — `finalizeBookingFlowVariant` uses `canonicalBookingFlowKey(data.bookingFeeResolutionParams?.groupName)`; logs `AB_FINAL` when resolveV4 groupName ignored after settle.
- BVM:627-647 — `armAfterServerGroup(serverGroup)`.
- `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/BookingRepository.kt:274-384` — `overrideCostBreakdownVariantFromBooking`: adopts fetched booking `groupName` (paid only; blocked if arm settled or SDUI journey latch live); `:372` `sessionManager.setAbVariant("cost_breakdown_flow", groupName)`.

### Where the group goes to the server
- BVM:1100-1104 — `repository.resolveBookingFee(..., groupName = resolveV4GroupNameParam())` → polygon `GET api/v1/booking-fee/resolveV4` (`CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/PolygonApiService.kt:11-12`).
- BVM:1318 (`ensureBookingCreatedCore`, called at checkout entry `BookingNavGraph.kt:3929`) — `CreateBookingRequest(groupName = state.costBreakdownVariant.key, ...)` → `POST Booking` (`BookingApiService.kt:72-73`). BVM:1441 and BVM:1516 are inside `submitUserDetails()` (BVM:1409), whose KDoc (BVM:1401-1407) says "No call sites left in the app".
- BVM:1745-1749 — `saveGroupPlanLocation(groupName = costBreakdownVariant.key)` → `PATCH booking/group-plan-location` (`BookingApiService.kt:202`).
- BVM:2523 — `createTransaction` `ExtraData.groupName = state.costBreakdownVariant.key` (payment transaction).

## 3. Where the payment result reaches the booking service

### Who posts the message
- App sends the queue itself inside the create-transaction call: `queue = bookingQueue` (SQS `booking.fifo`), `queueKeyName = "BOOKING_CAPTURE_PAYMENT"` — `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/BookingRepository.kt:1041-1042`. The service behind `payment-old-service/api/AddOnPayment/CreateTransaction` is NOT in the snapshot (searched `payments-service`, `booking-service-java`, `customer-java` for `AddOnPayment`/`CreateTransaction`: only a comment in `payments-service/.../PaymentController.java:26` and docs html).
- `CustomerApp-KOTLIN/core/model/src/main/java/com/wiom/core/model/SendOtpRequest.kt:159-185` — `PaymentKeys`: `BOOKING = "bookingPayment"`, `SECURITY_DEPOSIT = "securityDepositPayment"`, `BOOKING_WITH_SD = "bookingWithSDPayment"`, `INSTALLATION = "installationPayment"`.
- `.../SendOtpRequest.kt:188-191` — `ExtraData(paymentKey = "bookingPayment" default, pay_via, flow = "Booking", ...)`; BVM:2515-2525 does not override paymentKey for the booking fee.
- `payments-service/src/main/java/com/wiom/payments/adapter/messaging/PaymentEventPublisher.java:35-86` — payments-service publishes payment success/failure/refund over RabbitMQ (`RoutingKeyResolver.java:13-17` maps `source` → routing key); no reference to `booking.fifo` or `BOOKING_CAPTURE_PAYMENT` in payments-service `src/main` (grep: none).

### Booking-service consumers (paths under `booking-service-java/src/main/`)
- `java/com/wiom/listeners/SqsBookingListener.java:24-28` — `@SqsListener("${app.booking.sqs-queue-name}")` → `queueConsumerService.handleMessage`.
- `resources/booking-configuration.yml:7` — `sqs-queue-name: "booking.fifo"`; `resources/application.yml:67-69` SQS endpoint `.../booking.fifo`, `enabled: ${SQS_ENABLED:false}`; `resources/application-qa.yml:114`, `resources/application-prod.yml:122` `SQS_ENABLED: true`.
- `java/com/wiom/listeners/TaskQueueListener.java:12-21` — `microMessageConsumer` (RabbitMQ) also → `handleMessage`; bound `resources/application.yml:141-145` (`booking-installation.events` / `booking-installation.queue`) and `:242-249` routing key `${DEPLOYED_ON}.booking.installation.success`.

### QueueConsumerService (Q = `booking-service-java/src/main/java/com/wiom/service/impl/QueueConsumerService.java`)
- Q:91-101 — switch on `BookingQueueKey`; `BOOKING_CAPTURE_PAYMENT` → `handleBookingCapturePayment`. Q:211-232 unknown key → null (dropped, logged); null payload throws.
- Q:236-280 — reads `extraData.paymentKey`, `payableAmount`, `transactionId`, `paymentMode` (default "online"); Q:264 `overridePaymentKeyForJ4SdBug`; `bookingPayment` → `handleBookingPayment`; `installationPayment` → `handleInstallationPayment`; SD keys → `sdPaymentService.handleSdPayment`; else error log.
- Q:287-304 — SECURITY_DEPOSIT_PAYMENT on J4R/J4N/J5R/J5N booking → treated as INSTALLATION_PAYMENT.
- Q:306-348 — `handleBookingPayment` order: `scheduleRefund` → `updateBooking` → `publishBookingFeeCaptured` → `incrementBookingCounter` → `sendBookingFeeCaptureCt` → LSQ `BookingStage.BOOKED` → `triggerWorkflow` → `welcomeOfferRewardService.creditOnRecharge` → `journeyGuardianService.onBookingPaymentLanded` → `bookingLifecycleService.onFirstPaymentReceived` (try/catch, "best-effort").
- Q:350-356 — booking log `BOOKING_FEE_CAPTURED` with plan_id, offering, offer_applied.
- Q:358-415 — `updateBooking`: throws if no booking; guards `slotFirstDepositParked` (I/I1/I3 and status == 28 `SLOT_CONFIRMED_RECHARGE_PENDING`) and `slotFirstAlreadyReleased` (slot-first and status ≥ 26); otherwise `status = VERIFIED (2)`; always `paymentStatus = BOOKING_AMOUNT_VERIFIED (6)`, `bookedServiceCharge = 15`; `isRebooking` → rebooking txn/amount else booking txn/amount; `offering`; Q:402 `applyPlanFieldsFromExtraData`; Q:410 `g1PromiseService.ensureRankOrderForJGroup(booking, "payment_verified")`; Q:413 `mBookingDao.update`.
- Q:417-428 — `scheduleRefund`: inserts `RefundBookingEntry` with `expiryEpoch = now + 14 days`; then `refundService.updateBookingStateAndScheduleRefundEvent(mobile, BOOKING_FEE_PAID)`.
- Q:438-474 — `applyPlanFieldsFromExtraData`: `planId` → planId + `bookingFee = amount`; `groupName` overwrite unless switching to a customer-slot-proposer group after a deposit was collected (logs `group_switch_to_j_rejected_sd_collected`); `enforceZeroDepositForCustomerSlotProposerGroups()`; `planDuration` (days × 86400); `planAmount`.
- Q:476-491 — CleverTap `booking_fee_captured_ct`.
- Q:493-534 — `triggerWorkflow`, branch `shouldDeferCspPublishUntilRecharge` (G, J2, J3, J4, J4N, J4R, J5, J5N, J5R): `status = CUSTOMER_SLOT_CONFIRMED (27)`; `slotConfirmationHandler.publishSlotConfirmationToCSP`; sends `GroupWorkflowNameResolver.resolve("recharge_done_booking_confirmed", group)` with first-recharge days, SD amount, recharge amount, confirmed install date (`prefInstDate`); Q:522-526 sends `customer_input_address_submit_requested` only for J1/J2 (J3/J4*/J5* excluded) when no street; Q:532 `addressService.triggerJGroupAllocationIfReady(booking, "payment_confirmed")`.
- Q:541-575 — branch `shouldDeferCspPublishUntilSdPayment` (I, I1, I3): if status == 28 → `status = 27`, publish slot to CSP, address ask if no street, `triggerJGroupAllocationIfReady(booking, "payment_confirmed")`; else I1 → `ssid_requested` (group-resolved), others log `SLOT_FIRST_PAYMENT_NO_PARKED_SLOT`.
- Q:577-602 — H skip; other slot-first suppressed; legacy app-version gate `MIN_APP_VERSION_SSID_REQUESTED`; legacy `ssid_requested`.
- Q:609-616 — `hasAddressStreet` = `addressObject.street` has text.

### Called from the payment handler
- `booking-service-java/src/main/java/com/wiom/domain/enums/BookingGroupName.java:9` — enum E, F, G, H, I, I1, I3, J1, J2, J3, J4, J4N, J4R, J5, J5N, J5R; `:40` G1_PROMISE_GROUPS; `:94` SLOT_FIRST_GROUPS; `:133-135` `shouldDeferCspPublishUntilSdPayment` = I, I1, I3; `:137` CUSTOMER_SLOT_PROPOSER_GROUPS = J1..J5R; `:160-164` `shouldDeferCspPublishUntilRecharge`; `:166` J4_FAMILY = J4, J4N, J4R, J5, J5N, J5R.
- `booking-service-java/src/main/java/com/wiom/domain/constants/ApplicationConstants.java:59-83` — LeadStatus: 0 NO_STATUS, 1 UNVERIFIED, 2 VERIFIED, 10 ADDRESS_PENDING, 15 G2_TRIGGERED, 26 CUSTOMER_SLOT_AUTO_CONFIRMED, 27 CUSTOMER_SLOT_CONFIRMED, 28 SLOT_CONFIRMED_RECHARGE_PENDING, 30 INSTALLATION_ROHIT_ASSIGNED, 40 …ARRIVED, 50 NETBOX_CONFIGURED, 60 PARTNER_RATED.
- `booking-service-java/src/main/java/com/wiom/domain/enums/LeadPaymentStatus.java:11` — `BOOKING_AMOUNT_VERIFIED(6)`.
- `booking-service-java/src/main/java/com/wiom/service/impl/RefundService.java:52-60` — `updateBookingStateAndScheduleRefundEvent` → EventSchedulerService; cancels `DELAYED_INSTALLATION_CHECK` only for PARTNER_MARK_INTEREST / ROHIT_ASSIGNED / SLOT_CONFIRMED_BY_CUSTOMER.
- `booking-service-java/src/main/java/com/wiom/service/impl/EventSchedulerService.java:263-304` — writes `booking.bookingState = "BOOKING_FEE_PAID"`, schedules event via `scheduleEventFromConfig`; never throws.
- `.../EventSchedulerService.java:208-245` — days from DB table `booking_status_wise_refund_config` by event name; missing/≤0 → IllegalArgumentException (caught at :299). NOT FOUND: row value for BOOKING_FEE_PAID — no seed in `src/main/resources` (grep `BOOKING_FEE_PAID` in resources: none).
- `booking-service-java/src/main/java/com/wiom/service/impl/G1PromiseService.java:203-253` — `ensureRankOrderForJGroup`: only groups that need a G1 promise AND are customer-slot-proposers; no-op if rank order present; needs coordinates; calls `createAndPersist` (Genie `/get-promise`, `:43-71`, writes `rankOrderPartners`, `isServiceableAtG1` `:121-173`); on failure logs `J_PROMISE_FILL_FAILED` "CONNECTION_REQUEST without candidateCsps".
- `booking-service-java/src/main/java/com/wiom/service/impl/JourneyGuardianService.java:87-101` — `onBookingPaymentLanded`: paymentStatus ≥ 6 → `armLadder(addressOrphan)`; `:140-159` schedules rung 1 at `now + ladder[0]`; `:170-198` on fire: `sendRung` and `scheduleNextRung` are commented out at `:196-197`.
- `booking-service-java/src/main/java/com/wiom/service/impl/JourneyGuardianPolicyRegistry.java:34-35,83-87` — ladder minutes default `[60, 1440, 2880]`, J-groups `[60, 360, 1440]` (config overrides `journeyGuardianLadderMinutes[JGroups]`).
- `booking-service-java/src/main/java/com/wiom/service/impl/BookingLifecycleService.java:77-101` — `onFirstPaymentReceived`: lifecycle state `PAID_NOT_CONFIRMED`, sets `firstPaymentTime` once; if accountId known schedules address reminder, auto-close, cap closure. (Accounts with null accountId: no timers, `:1002-1008`.)

## 4. Post-payment install-date page

### App (paths under `CustomerApp-KOTLIN/feature/booking/src/main/`)
- `assets/sdui_j2_slot_selection.json:5-19` — page-load actions: `log_event page_load`, `custom j2_load_slots`.
- `assets/sdui_j2_slot_selection.json:22-35` — strings hi/en: `slotTitle` "नेट लगवाने का दिन चुनें" / "Choose a net setup date"; `slotCta` "दिन कन्फर्म करें" / "Confirm day"; `slotFull` "स्लॉट भरा है" / "Slot full"; `slotError` "कुछ गड़बड़ हो गई, दोबारा कोशिश करें" / "Something went wrong, please try again".
- `assets/sdui_j2_slot_selection.json:154-600` — four date rows (`slot_date_0..3_visible`), each `custom j2_select_slot_date {index}`; `:740-772` CTA `proceed_btn` → `custom j2_slot_continue`.
- `java/com/wiom/feature/booking/navigation/SduiBookingActions.kt:884-963` — `j2_load_slots`: postPayment → `j2ViewModel.loadSlots(mobile)` (server list only; no local fallback; empty/failure → `INSTALL_DATE_LOAD_FAILED` + error line; unavailable dates kept and shown "full"); pre-payment → `J2SduiStateMapper.localSlotDates()`.
- `.../SduiBookingActions.kt:964-983` — `j2_select_slot_date`: ignores full dates; `setJ2SelectedSlot`.
- `.../SduiBookingActions.kt:984-1044` — `j2_slot_continue` postPayment: `j2ViewModel.acceptSlot(mobile, date)` under AppLoader; success → `INSTALL_DATE_CONFIRMED`, navigate `ChatScreen` (stack cleared); failure → `INSTALL_DATE_ACCEPT_FAILED` + error, stays on page. `:1046-1059` pre-payment path only stores date and goes to `J2Screens.PAYMENT`.
- `java/com/wiom/feature/booking/viewmodel/J2SduiViewModel.kt:157-172` — `loadSlots` → `installationRepository.getAvailableSlots`; `acceptSlot` with in-flight dedupe (null on duplicate tap).
- `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/InstallationRepository.kt:70-87` — `GET Booking/{mobile}/slots`; `PUT Booking/{mobile}/slots/accept` with `AcceptSlotRequest(slots = AcceptSlotDate.fromDate(date))` (date → LocalDateTime midnight); saves returned BookingData.
- `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/BookingApiService.kt:135-144` — the two Retrofit routes (base `booking-service/v1/`).
- Native page: `java/com/wiom/feature/booking/viewmodel/InstallDateViewModel.kt:82-148` — `loadSlots()` (`getAvailableSlots(savedMobile)`), `selectDate`, `confirmSelectedDate()` (`:134` `acceptSlot`; success → `INSTALL_DATE_CONFIRMED` + `DateConfirmed` event; failure → `INSTALL_DATE_ACCEPT_FAILED`); `navigation/BookingNavGraph.kt:4140-4180` composable, `:4160` navigates to ChatScreen.

### booking-service (paths under `booking-service-java/src/main/`)
- `java/com/wiom/controller/SlotController.java:39-52` — `GET /{mobile}/slots` → `slotService.getAvailableSlots`; null → 404.
- `java/com/wiom/controller/SlotController.java:71-92` — `PUT /{mobile}/slots/accept` → `slotService.slotAccepted(request, APP)`; BusinessException → 4xx; other → 500. `:58-65` `PUT /{mobile}/slots/change` same handler.
- `java/com/wiom/service/impl/SlotService.java:669-730` — `getAvailableSlots`: Task-service partner slot call commented out (`:679-690`); if booking has `slotStartTime` → window from that date with `slotPartnerPlanningDays`; else slot-first group → window start = now (IST) if hour < 12 (`SAME_DAY_INSTALL_CUTOFF_HOUR_IST = 12`, `:47`) else tomorrow, with `slotFirstPickerPlanningDays`; every date `isAvailable = true` (`:745-757`); exceptions → empty response.
- `java/com/wiom/service/impl/SlotService.java:732-743` — code defaults: partner planning 2, slot-first picker 2, buffer 1.
- `resources/booking-configuration.yml:50-54` — `slot-partner-planning-days: ${SLOT_PARTNER_PLANNING_DAYS:0}`, `slot-first-picker-planning-days: ${SLOT_FIRST_PICKER_PLANNING_DAYS:2}`, `slot-buffer-days: ${SLOT_BUFFER_DAYS:1}`.
- `java/com/wiom/util/SlotUtil.java:31-73` — dates from max(start, today IST) to `today + planning + buffer` inclusive; start after max → only start date.
- `java/com/wiom/service/impl/SlotService.java:883-929` — `slotAccepted`: `slotConfirmationHandler.confirmSlot`; cancel scheduled IVR calls; `updateBookingStateAndScheduleRefundEvent(SLOT_CONFIRMED_BY_CUSTOMER)` (also cancels `DELAYED_INSTALLATION_CHECK`, `RefundService.java:54-57`); cancel `SLOT_PROPOSED_DATE_BREACHED`; schedule `ROHIT_ASSIGNED_DATE_BREACHED` at end of working hours on slot date.

SC = `booking-service-java/src/main/java/com/wiom/service/impl/SlotConfirmationHandler.java`.
- SC:60-87 — `confirmSlot`: booking must exist; `isCustomerProposedSlot` = slot-first group and no `slotStartTime`; requires a date (BusinessException "Slot date is required…"); `proposedBy = CUSTOMER`.
- SC:89-102 — `isSlotAllocated = true`; slot 10:00–19:00 on chosen date; `prefInstDate` = chosen date; `backCallTime = null`.
- SC:114-118 — `bookingPaymentAlreadyMade` (paymentStatus ≥ 6); `sdDeferPending` = I/I1/I3 and no SD and not paid.
- SC:119-198 — defer branch (G and J2 only — J3/J4/J4N/J4R/J5/J5N/J5R are excluded — or sdDeferPending): `status = 28 SLOT_CONFIRMED_RECHARGE_PENDING`; slot-confirmed comms suppressed for customer-slot-proposer groups and on re-pick (`slotConfirmedCommsSent` latch); I-family → `installation_slot_confirmed_i`, else `installation_slot_confirmed_g`; `scheduleNoRechargeAutoCancel` is a no-op (SC:281-283); `scheduleSdPaymentNudge` at `sdPaymentNudgeMinutes` default 240 (SC:290-307).
- SC:199-254 — immediate branch (all others, incl. J3/J4*/J5* and paid I-family): `status = 26 CUSTOMER_SLOT_AUTO_CONFIRMED` if source AUTO_CONFIRMED else `27 CUSTOMER_SLOT_CONFIRMED`; `publishSlotConfirmationToCSP`; `triggerSlotConfirmed` (deduped); slot-first: address ask `customer_input_address_submit_requested` when no street, then `addressService.triggerJGroupAllocationIfReady(booking, "accept_after_payment")` (SC:252).
- SC:256-265 — drop scheduled calls, slot logs, `journeyGuardianService.onSlotConfirmed` (cancels slot-orphan rung).
- SC:325-366 — `triggerSlotConfirmedComms`: returns without sending for customer-slot-proposer groups (J1–J5R); G → `installation_slot_confirmed_g`; H → `_h`; I/I1/I3 → `installation_slot_confirmed_i`; else `installation_slot_confirmed`.
- SC:372-397 — `publishSlotConfirmationToCSP`: RabbitMQ `BOOKING_SLOT_CONFIRMED` (PartnerId, Mobile, TaskId, ConfirmedSlotDate, booking_id) on `SLOT_HANDSHAKE_UPDATE`; LSQ `CUSTOMER_SLOT_CONFIRMED`; errors only logged.
- `booking-service-java/src/main/java/com/wiom/domain/constants/RmqBindingName.java:7` + `resources/application.yml:161-163,258-260` — destination `${DEPLOYED_ON}.booking.topic`, routing key `slot.handshake.update`.
- Receiver in TAS: `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:338` (parked `BOOKING_SLOT_CONFIRMED` retry, "confirm-before-allocation race"); migrations `V082__install_j2_customer_slot_ingress.sql:9`, `V083__install_awaiting_customer_schedule_state.sql:3`. NOT READ: TAS consumer class for BOOKING_SLOT_CONFIRMED (outside this slice's end point).

## 5. Address collection

### App (CV = `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt`; NG = `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt`)
- CV:1820, 1828 — chat CTA → `OpenSaveAddress(isFromEditLocation = false | true)`.
- NG:800-856 — SaveAddress route: `setEditLocationMode`; page `save_address_page`; location permission wrapper; every outcome (ready / fallthrough / denied / result) calls `saveHomeAddress()`; ready also `scanForWiomNetworks("post_booking_fee_address")`; `:816-825` on success → `LandmarkType` → `Landmark` → `VoiceRecording`.
- `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/SaveAddressScreen.kt:61-234` — name (when `collectsNameWithAddress()`), house, street, locality inputs; `:85` `fetchAddressFromLatLng`.
- CV:2705-2786 — `saveHomeAddress()`: blank house → return; optional name save; `repository.saveAddress(home, streetNumber, locality, google address/pincode/city)` → `PUT Booking/address/save`; failure text default "पता सेव करने में विफल".
- NG:1008-1068 — VoiceRecording route: normal → `saveFullAddress()`; wrong-address → `AddressConfirm(lat, lng, landmark…)`.
- `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/VoiceRecordingScreen.kt:150,171,216-221,302,326,352-355` — skip path clears file and continues; submit → `requestPresignedUrlAndStartUpload()`; `trackBookingFeeCapturedForGH()` on both.
- CV:2867-2899 — `requestPresignedUrlAndStartUpload`: `getPresignedUrl(mobile, durationSeconds, fileSizeBytes)`; if URL → `VoiceUploadWorker.enqueue(... "audio/mp4" ...)`; failure only logged; flow continues either way.
- `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/VoiceUploadWorker.kt:25-70` — uploads to S3 presigned URL, then `confirmAudioUpload`; 403 → give up.
- `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/BookingApiService.kt:166-174` — `POST audio/presigned-url`, `POST audio/confirm`; backend `booking-service-java/src/main/java/com/wiom/controller/bookingV2/AudioController.java:20-51` (`/v1/audio/presigned-url`, `/download-url`, `/confirm`).
- CV:2973-3031 — `saveFullAddress()`: AddressBody incl. `street = landmark` (≤ MAX_LANDMARK_LENGTH) and `landMarkType`; edit mode → `changeAddress` (`PATCH Booking/address/change`) else `saveAddress` (`PUT Booking/address/save`); success → `ADDRESS_CONFIRMED`, `trackBookingConfirmedOnAddressExit()`, session copy, clear safe states, `addressSaved`.
- NG:1070-1104 + `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/AddressConfirmScreen.kt:86-115` — wrong-address confirm → `saveAddressWithLocation(lat, lng)`.
- CV:3182-3220 — `saveAddressWithLocation`: lat/lng non-zero → `updateBookingAddressWithLocation` (`PATCH Booking/address/change`, `BookingApiService.kt:130-133` "deprecated older api"); else `changeAddress` (same route).
- NG:1139 — cancellation reason "wrong address" → `WrongAddressLocationCheck`; NG:1254-1310 and 1315-1360 — location check / at-home screens call `checkServiceabilityForWrongAddress`; on `serviceabilityCheckSuccess` → `SaveAddress(isFromWrongAddress = true, lat, lng)`.
- CV:3150-3172 — `checkServiceabilityForWrongAddress`: `repository.checkServiceability(lat, lng)` (`GET Booking/serviceability`); sets `serviceabilityCheckSuccess = true` on any successful response — the returned `serviceable` boolean is not read here.
- `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/BookingRepository.kt:116-136` — returns `response.serviceable`.
- CV:2577-2600 — `onLocationReceivedForG2` → `serviceabilityAllocate` (`POST Booking/serviceability/allocate`).

### booking-service routes (A = `booking-service-java/src/main/java/com/wiom/service/impl/AddressService.java`)
- `booking-service-java/src/main/java/com/wiom/controller/bookingV2/AddressControllerV2.java:20` — base `/v1/Booking/address`.
  - `:27-33` `PUT /save` → `A.saveCustomerAddress`, then `updateBookingStateAndScheduleRefundEvent(ADDRESS_VERIFIED)`.
  - `:35-44` `PATCH ""` → `A.updateBookingAddress(V2)`, then ADDRESS_VERIFIED refund event (no app caller found in `BookingApiService.kt`).
  - `:46-69` `PATCH /change` → `A.updateBookingAddressWithLocation` (both app `changeAddress` and `updateBookingAddressWithLocation` land here); no refund-event call.
- `booking-service-java/src/main/java/com/wiom/controller/BookingController.java:340-357` — legacy `PATCH /UpdateBookingAddress` → `bookingService.updateBookingAddress` + ADDRESS_VERIFIED.
- A:922-1057 — `saveCustomerAddress`: 404 if no booking; writes `address` JSON; `shouldTriggerG2` = street + coordinates + (G/H or paymentStatus == 6) + status < 15 → `status = G2_TRIGGERED (15)`; update; `journeyGuardianService.onAddressSaved`; booking log `ADDRESS_UPDATED`; if shouldTriggerG2 → `triggerG2AfterAddressSubmission`; A:978 `triggerJGroupAllocationIfReady(booking, "customer_address")`; slot-first with street → sends group-resolved `address_submitted`, `booking_confirmed_info[_days]` (date, bookingFee, sdAmount, freePlanDays), `save_support_number`, `finding_engineer` (each best-effort); A:1055 `welcomeOfferRewardService.triggerJ4OfferOnAddressSaved`.
- A:1059-1094 — `triggerG2AfterAddressSubmission` (legacy gate): `handleG2TriggerRouting(booking, true)`; `isServiceableAtG2 = true`; `g2TriggeredTime`; `booking_confirmed[_delay][_g|_h]`; schedules ZERO_PARTNER_INTEREST_48H and NO_ACTIVE_INTEREST_48H (A:591-645, `partnerResponseWorkingMinutes` default 360); `bookingLifecycleService.onBookingConfirmed`.
- A:311-345 — `updateBookingAddress(V2)`: writes address; `onAddressSaved`; street → `address_submitted` (ungrouped); A:343 `triggerJGroupAllocationIfReady(booking, "address_v2")`. No status write.
- A:529-577 — `updateBookingAddressWithLocation`: sets lat/lng (Google address when moved); `shouldTriggerGenie2` (A:744-759) = valid address + (G/H or paymentStatus == 6) → `status = G2_TRIGGERED (15)` (A:764-774) for any group; `persistBookingChanges` + `onAddressSaved`; A:795-805 Genie2 calls commented out; sends `address_updated_on_request` and `booking_confirmed`; booking_confirmed analytics. Does NOT call `triggerJGroupAllocationIfReady`.
- A:85-122 — `updateBookingAddressWithG2Trigger` (called from `ServiceabilityService.java:300-306`): legacy G2 readiness (status < 15, parsable address, G/H or paid) → status 15 + `handleG2TriggerRouting`; resolves polygon via `polygonClient.getSettingIdsV2` (A:161-176); A:114 `triggerJGroupAllocationIfReady(booking, "address_v1")`.
- A:183-200 — `handleG2TriggerRouting`: Redis `idem:g2-trigger:{mobile}` 60 s lock; `routeToCspPartner` → `sendConnectionRequestEventForG2`; LSQ `BOOKING_VERIFIED`.
- `booking-service-java/src/main/java/com/wiom/service/impl/JourneyGuardianService.java:104-120` — `onAddressSaved`: street required; cancels address-orphan rung; arms slot-orphan ladder (slot-first only, `JourneyGuardianPolicyRegistry.java:57`).

### Serviceability at this point
- `booking-service-java/src/main/java/com/wiom/controller/bookingV2/ServiceabilityController.java:17` — `/v1/booking/serviceability`.
- `booking-service-java/src/main/java/com/wiom/service/impl/ServiceabilityService.java:46-84` — `checkServiceability`: `postBookingG1` → `g1PromiseService.createAndPersist` (Genie promise) else address-service check; unserviceable reason `area` (`:95-104`, city check commented out).
- `.../ServiceabilityService.java:107-141` — `allocateServiceability`: `isAllocate=false` → `latlong_submitted_somewhere_else`; else lat/lng + `isServiceableAtG2 = true` without re-check (`:123-124`), `updateBookingAddressWithG2Trigger`, `g2TriggeredTime`, `booking_confirmed[_delay]`, partner-interest timers.
- NOT FOUND: a customer-facing "unserviceable" message on the post-payment address path in the app — `checkServiceabilityForWrongAddress` ignores the boolean (CV:3164-3167); searched CV and NG.

## 6. The connection request

### Sender side (booking-service; A = `booking-service-java/src/main/java/com/wiom/service/impl/AddressService.java`)
- A:1096-1180 — `triggerJGroupAllocationIfReady(booking, source)`: returns unless slot-first group (I, I1, I3, J1–J5R); `paid` = status == 27 `CUSTOMER_SLOT_CONFIRMED` or 22 `CX_CONFIRMED_BUT_SLOT_BREACHED` (status, not paymentStatus); `hasAddress` = address street text; latch `alreadyTriggered = g2TriggeredTime != null`; no coordinates → log `J_ALLOCATION_REJECT_NO_COORDINATES`, return; `ensureRankOrderForJGroup(booking, "allocation_bell")`; `handleG2TriggerRouting(booking, false)`; sets `g2TriggeredTime = now` and saves (status left at 27); booking_confirmed analytics; `bookingLifecycleService.onBookingConfirmed` (try/catch); outer catch logs `J_ALLOCATION_TRIGGER_FAILED`.
- Callers of `triggerJGroupAllocationIfReady` (sources): `QueueConsumerService.java:532` and `:556` ("payment_confirmed"); `SlotConfirmationHandler.java:252` ("accept_after_payment"); A:114 ("address_v1", via `updateBookingAddressWithG2Trigger`); A:343 ("address_v2"); A:978 ("customer_address", PUT /address/save).
- Other path to the same send: A:183-200 `handleG2TriggerRouting` is also called from A:1060 (`triggerG2AfterAddressSubmission`, legacy gate status < 15) and A:110 (legacy readiness in `updateBookingAddressWithG2Trigger`). Its Redis lock `idem:g2-trigger:{mobile}` TTL 60 s (A:80-82, 184-195); Redis failure → proceed.
- A:1200-1288 — `sendConnectionRequestEventForG2`: needs mobile; `resolveOrCreateAccountId` (A:1297-1314, creates home-router account via user registry if missing; null → return); if both rank lists empty and coordinates → Genie `createAndPersist` backfill; `candidateCsps = rankOrderPartners`, `candidateCspsWithRadius` from `rankOrderPartnersRadius`; `serviceAddress(line1 = address, city, postalCode = pincode)` only if address object; event: `eventType CONNECTION_REQUEST`, `sourceOs/sourceSurface = "CUSTOMER_APP"`, `eventVersion "1.5"`, `customerId = accountId`, `planId = paygPlanIdString ("22")`, `bookingFeeConfirmed(false)`, lat, lng; all exceptions caught ("fire-and-forget").
- `booking-service-java/src/main/java/com/wiom/domain/constants/ApplicationConstants.java:11-14` — `paygPlanIdString = "22"`, `CSP_SOURCE_OS = "CUSTOMER_APP"`, `CSP_SOURCE_SURFACE = "CUSTOMER_APP"`, `CSP_API_EVENT_VERSION = "1.5"`.
- `booking-service-java/src/main/java/com/wiom/service/impl/CspConnectionService.java:36-52` — `sendConnectionRequest`: Feign call; any exception logged at WARN "booking will continue"; response status/requestId only logged; nothing written back to the booking.
- `booking-service-java/src/main/java/com/wiom/client/cspconnection/CspConnectionClient.java:15-29` — Feign `POST /events/connection-request`, base `${app.client.config.csp-connection.base-url}`; `booking-service-java/src/main/resources/client-config.yml:48-49` → `${CSP_CONNECTION_SVC_BASE_URL}`; `application-qa.yml:72` `http://csp-connection-lifecycle-service.qa-ecs:8080`, `application-prod.yml:79` `http://csp-connection-lifecycle-service.prod-ecs:8080`.

### Receiver (CL = `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/`)
- CL `api/InboundEventController.java:28-46` — `POST /events/connection-request`; `@CheckPermission` commented out ("Re-enable once customer-app sends Authorization header"); returns `ConnectionRequestResponse(connectionId)`.
- CL `domain/event/inbound/ConnectionRequest.java:17-44` — fields: eventId, eventType, timestamp, sourceOs, sourceSurface, eventVersion, customerId (all required), optional `zoneId`, `@NotNull serviceAddress`, `@NotBlank planId`, `bookingFeeConfirmed`, required lat/lng (range-checked), optional `candidateCsps`, `candidateCspsWithRadius`.
- CL `application/impl/InboundEventProcessingServiceImpl.java:63-64` — `IN_FLIGHT_STATES = {REQUESTED, PENDING_INSTALL}`; `:60` idempotency TTL 7 days.
- CL `application/impl/InboundEventProcessingServiceImpl.java:68-233` — `@Transactional handleConnectionRequest`: `:75-78` duplicate eventId → returns null; `:81` `guardSourceIsCustomerApp(sourceSurface)` (CL `domain/service/ConnectionGuards.java:63-67`, else GuardFailureException); `:90-99` advisory lock on customerId, existing REQUESTED/PENDING_INSTALL connection → returns its connectionId (no new connection); `:106-107` `capacityCoveragePort.resolveZone(lat, lng)` empty → `UnserviceableLocationException`; `:110-113` supplied zoneId ≠ resolved → `ZoneMismatchException`; `:116-136` new connection `REQUESTED` with zone, serviceAddress+lat/lng, planId; `:139-145` event history, `emitStateChanged(null → REQUESTED)`, processed-event record; `:151-208` partner_id → csp_id mapping, unresolved dropped; `:212-216` best-effort `seedEligibility`; `:219-227` publish `ClConnectionRequested` (zone, customerId, address, planId, "NEW", candidate lists). `bookingFeeConfirmed` is not read in this method.
- CL `infrastructure/adapter/HttpCapacityCoverageAdapter.java:49-80` — `POST {ccs}/capacity/zones/resolve {lat,lng}`; 404 → empty (out of coverage); other errors rethrown; `:83-101` `POST /capacity/zones/{zoneId}/eligibility/seed` best-effort.
- CL `api/GlobalExceptionHandler.java:104-122` — UnserviceableLocation → 422 `UNSERVICEABLE_LOCATION` (lat, lng); ZoneMismatch → 422 `ZONE_MISMATCH`.
- On a 422 the booking-service side only logs (CspConnectionService.java:47-51); `g2TriggeredTime` was already set at A:1164 after the call returned (handleG2TriggerRouting swallows errors), so the latch is set whether or not CL accepted.
- CL `infrastructure/messaging/EventSender.java:20-26` — `ClConnectionRequested` → outbox (`BEFORE_COMMIT`), partition key per customer.
- CL `infrastructure/scheduling/ConnectionTimeoutScheduler.java:17-30,46,53-54,79,144` — AFTER_COMMIT listener on `ConnectionStateChanged`; entering REQUESTED schedules EventBridge one-shot `cl-p75` → `/internal/task/process-request-expiry` after `p75RequestExpiry`.
- CL `infrastructure/config/ConnectionLifecycleParameters.java:24` — default `p75RequestExpiry = 7 days`; `csp-connection-lifecycle-service/src/main/resources/application.yml:165` `p75-request-expiry: ${P75_REQUEST_EXPIRY}` (no default in file; `application-local.yml:43` `P7D`). NOT FOUND: QA/prod value of `P75_REQUEST_EXPIRY` (searched service resources).
- CL `application/impl/SchedulingServiceImpl.java:41-51` — P75 fire: only if still REQUESTED → `REQUEST_EXPIRED`; CL `InboundEventProcessingServiceImpl.java:934-982` REQUESTED → DEACTIVATED (`REQUEST_EXPIRED`), `raiseBookingClosure(CONNECTION_DEACTIVATED_P75)`.

## 7. Messages the customer gets in this span

### Where template text lives
- NOT FOUND: template text for any workflow below. `message-orchestrator-service` keeps templates in Postgres tables `workflow_config` / `message_template` (`message-orchestrator-service/src/main/resources/db/migration/V1__initialise_db.sql:115-133`, comment "Order from sheet for workflow config"); no seed rows or CSV with these workflow names in the snapshot (grep of the whole snapshot for `booking_incomplete_reminder`, `finding_engineer_j2`, `recharge_done_booking_confirmed` outside `.md`: only booking-service code/tests/evidence and `payments-service/docs/*.html`). `utterance_intent_mapping_v2.csv` at repo root does not contain them.
- `message-orchestrator-service/src/main/java/com/wiom/message_orchestrator/service/WorkflowTriggerService.java:74` — unknown workflow → `WorkflowNotFoundException` → 404 `WORKFLOW_NOT_FOUND` (`exception/GlobalExceptionHandler.java:24-35`).
- `booking-service-java/src/main/java/com/wiom/client/messageOrchestrator/MessageOrchestratorClient.java:65-66` — `POST workflows/trigger`; `booking-service-java/src/main/java/com/wiom/service/impl/MessageOrchestratorService.java:26-102` callers.
- No client-side copy of these bubbles in `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/strings/ChatStrings.kt` (only address-flow UI labels, e.g. `:162` "अपना पता कन्फर्म करें", `:192` "पता कन्फर्म करें").

### Name resolution
- `booking-service-java/src/main/java/com/wiom/util/GroupWorkflowNameResolver.java:133-156` — `base + "_" + suffix` only when the base is in `WORKFLOW_GROUP_MAP` (`:48-111`) for that group; `:165-174` suffix: all J groups → `j2`, I/I1/I3 → `i`, else group name. `:74` `recharge_done_booking_confirmed` for G, J1–J5R; `:80-87` `booking_confirmed_info`, `booking_confirmed_info_days`, `save_support_number`, `finding_engineer` slot-first only; `:102` `address_submitted` slot-first only; `:106-107` `journey_nudge_address` / `journey_nudge_slot`.
- Enum values: `booking-service-java/src/main/java/com/wiom/domain/enums/BookingWorkflows.java:13` address_submitted, `:14` booking_confirmed_info, `:18` booking_confirmed_info_days, `:20` save_support_number, `:22` finding_engineer, `:31` booking_confirmed, `:39-40` installation_slot_confirmed[_i], `:70` address_updated_on_request, `:193` booking_incomplete_reminder, `:195` booking_incomplete_auto_cancelled, `:237` customer_input_address_submit_requested, `:344` installation_slot_confirmed_g, `:346-350` recharge_done_booking_confirmed[_g|_j3_offer], `:415-416` journey_nudge_address/slot.

### Sends, by moment (Q = QueueConsumerService.java, SC = SlotConfirmationHandler.java, A = AddressService.java, all under `booking-service-java/src/main/java/com/wiom/service/impl/`)
- At payment, J groups: Q:511-513 `recharge_done_booking_confirmed_j2` (vars first-recharge days, SD amount, recharge amount, confirmed install date); Q:522-526 `customer_input_address_submit_requested` for J1/J2 only.
- At payment, I/I1/I3 parked at 28: Q:549-553 `customer_input_address_submit_requested` if no street; I1 POST arm: Q:561-568 `ssid_requested` (resolved name).
- At payment: CleverTap `booking_fee_captured_ct` (Q:476-491) — event, not a chat message.
- At date pick (immediate branch): SC:219-220 → SC:325-366 — no send for J groups; I-family `installation_slot_confirmed_i`; SC:241-251 `customer_input_address_submit_requested` when no street (slot-first).
- At date pick (defer branch, G/J2/unpaid I): SC:139-185 `installation_slot_confirmed_i` / `_g`, suppressed for J groups.
- At address save (`PUT /address/save`, slot-first with street): A:985-1053 `address_submitted_{j2|i}`, `booking_confirmed_info_days_{j2|i}` or `booking_confirmed_info_{j2|i}`, `save_support_number_{j2|i}`, `finding_engineer_{j2|i}`.
- At address change (`PATCH /address/change`): A:566-567 `address_updated_on_request`, `booking_confirmed` (vars IVR contact number/name, A:579-589) — any group.
- `PATCH /address` (V2): A:334-335 `address_submitted` (base name, not group-resolved).
- Reminder: `BookingLifecycleService.java:248-249` `booking_incomplete_reminder` (timer, only within working hours).
- Auto-close: `BookingLifecycleService.java:206-207` `booking_incomplete_auto_cancelled` (var `refundAmount` = bookingPayment + sdAmount + firstRechargeAmount, `:1010-1025`).
- Journey-guardian `journey_nudge_address`: not sent — `JourneyGuardianService.java:196-197` send/next-rung calls commented out.

## 8. Timers armed in this span

LS = `booking-service-java/src/main/java/com/wiom/service/impl/BookingLifecycleService.java`; LC = `booking-service-java/src/main/java/com/wiom/config/booking/LifecycleConfiguration.java`; BC = `booking-service-java/src/main/resources/booking-configuration.yml`.
- Paid-not-confirmed reminder (C-08): armed LS:95 at first payment → LS:922-931 `now + paidNotConfirmedReminderWorkingHours×60` working minutes, event `PAID_NOT_CONFIRMED_REMINDER`; fire LS:222-263 (guards: lifecycle still PAID_NOT_CONFIRMED, status ≥ 0; outside working hours → defer to next window start, LS:251-256; after send re-arms itself LS:260); cancelled LS:129 / LS:933-935 on booking confirmed. Value: LC:67 default 6; BC:92 `${LIFECYCLE_PAID_NOT_CONFIRMED_REMINDER_WORKING_HOURS:6}`. Working hours LC:54,60 / BC:89-90 9–21 IST.
- Day-5 auto-close (C-09): armed LS:96 → LS:937-941 `firstPaymentTime + paidNotConfirmedCloseDays`, event `PAID_NOT_CONFIRMED_AUTO_CLOSE`; fire LS:149-217 (guards: lifecycle PAID_NOT_CONFIRMED, status ≥ 0, not installed) → `LifecycleCancellationEvent` (reason `PAID_NOT_CONFIRMED_AUTO_CLOSE_C09`, unserviceable=true, shouldFullRefund=false), lifecycle `CANCELLED_REFUND_INITIATED`, message `booking_incomplete_auto_cancelled`, audit with `refundWindowLabel`. Value: LC:74 default 5; BC:94 `${LIFECYCLE_PAID_NOT_CONFIRMED_CLOSE_DAYS:5}`. Not cancelled explicitly on confirm; fire-time guard on lifecycle state.
- 14-day cap (C-05): armed LS:97 (and LS:133-135 at confirm) → LS:943-947 `firstPaymentTime + capDaysFromPayment`, event `LIFECYCLE_CAP_CLOSURE`; fire LS:692-765 (guards: terminal, status < 0, installed; install under way → re-check after `inProgressRecheckHours` LS:726-731) → cancellation `CAP_CLOSURE_T16_C05`, lifecycle `CANCELLED_REFUND_INITIATED`. Value: LC:42 default 14; BC:85 `${LIFECYCLE_CAP_DAYS_FROM_PAYMENT:14}`; recheck LC:48 / BC:87 24 h.
- Older 14-day refund entry: armed `QueueConsumerService.java:417-424` (`expiryEpoch = now + 14 days`, hard-coded) → `booking-service-java/src/main/java/com/wiom/dao/dynamodb/RefundBookingEntryDao.java:17-69` EventBridge one-time schedule `REFUND_BOOKING_ENTRY_EVENT_<mobile>` (replaces previous; scheduling failure throws `BusinessException`); fire `booking-service-java/src/main/java/com/wiom/controller/EventExecutionController.java:103-148` → `RefundService.handleBookingRefund` (`RefundService.java:205-250`: skip if installed / completed / cancelled; paid and in booking stage → `cancelBooking` reason `AUTO_AFTER_14_DAYS`).
- BOOKING_FEE_PAID refund-config event: `QueueConsumerService.java:427` → `EventSchedulerService.java:263-304` / `:208-245` days from DB table `booking_status_wise_refund_config` (value NOT FOUND in repo).
- Zero-action window (C-01): armed only at booking confirmed LS:131 → LS:949-953 `confirmedTime + zeroActionWindowHours`, event `LIFECYCLE_ZERO_ACTION_WINDOW`; fire LS:268-330 (no CSP action → `NO_CSP_ACTION_YET_DELAYED` + `delay_zero_partner_interest`; else `NO_CSP_WORKING_NOW_DELAYED` + `delay_partner_declined_to_no_active_interest`). Value: LC:22 48; BC:79 `${LIFECYCLE_ZERO_ACTION_WINDOW_HOURS:48}`.
- Slot-day check-ins (T18/T19): armed at booking confirmed if slot known LS:136-140 → LS:955-969 at 09:00 and 15:00 IST on the slot date (`LIFECYCLE_SLOT_DAY_MORNING` / `_AFTERNOON`); also LS:683 on promised-date update; fire LS:767-870 (`slot_day_morning_tech_assigned` / `_tech_pending` / `_slot_unconfirmed` …). Values LC:79,84; BC:96-98.
- Booking confirmed for J groups = `AddressService.triggerJGroupAllocationIfReady` → LS:106-144 (`AddressService.java:1168-1173`).
- Journey guardian address-orphan ladder: `JourneyGuardianService.java:87-101,140-159` (rung 1 at +60 min; J ladder `[60, 360, 1440]`, `JourneyGuardianPolicyRegistry.java:34-35`); rung fire sends nothing (`JourneyGuardianService.java:196-197` commented).
- At slot accept: `SlotService.java:894-895` `SLOT_CONFIRMED_BY_CUSTOMER` refund-config event; `:900-916` `ROHIT_ASSIGNED_DATE_BREACHED` at end of working hours on slot date; I-family unpaid defer: `SlotConfirmationHandler.java:290-307` `SD_PAYMENT_NUDGE` at +240 min default.
- Legacy G2 path only (not J allocation): `AddressService.java:591-645` `ZERO_PARTNER_INTEREST_48H` and `NO_ACTIVE_INTEREST_48H_AFTER_BOOKING_CONFIRMED` at +`partnerResponseWorkingMinutes` (default 360) working minutes.
- Connection side: P75 request expiry (item 6) — `ConnectionTimeoutScheduler.java:79,144`, default 7 days.
- App-side: pending-payment 300 s countdown + 10 s poll (BVM:2681-2756); processing 30 s wait (`PaymentProcessingScreen.kt:70`); poll cap 41 × 5 s (BVM:2614-2657).

## 9. The fee for a location

### polygon service (P = `polygon/src/main/java/com/wiom/polygon/polygon_service/`)
- P `controller/bookingfee/BookingFeeController.java:18,83-100` — `GET /api/v1/booking-fee/resolveV4?source&lat&lng&groupName`, header `x-app-version` → `resolveBookingFeeV4`. Older `/resolve`, `/resolveV2`, `/resolveV3` at `:34,49,64`.
- P `services/bookingfee/BookingFeeResolutionService.java:361-426` — V4: region = polygon at lat/lng (`:292-298`, none → `DEFAULT_REGION_ID -1`); `experimentEligible = regionId != bagraPolygonId`; step 1 enforced active row for region and app version (`:371-375`); step 2 enforced row on region -1 (`:378-381`); enforced → its fee/strike/plan and its own `groupName` returned as `bookingFeeResolutionParams.groupName` (`:384-390`, builder `:428-450`); no groupName → base fee (`:393-395`); unknown groupName → base fee (`:397-401`); region+group row (`:403-410`) → default-region+group row (`:412-417`, `REGION_EXPERIMENT_FEE_DEFAULT`) → base fee (`:419`); any exception → fallback (`:421-425`).
- P `services/bookingfee/BookingFeeResolutionService.java:272-281` — base fee = `feeGroupResolutionService.resolveFeeGroup` → category value/strike (`:323-343`, `NO_ACTIVE_EXPERIMENT`); BusinessException → fallback.
- P `services/bookingfee/BookingFeeResolutionService.java:345-357` — fallback `feeValue = DEFAULT_FEE_VALUE`, `resolutionType FALLBACK`.
- P `services/bookingfee/group/FeeGroupResolutionService.java:40-78` — group: region match (source "default") → default region -1 group → `FEE_RESOLUTION_ERROR`.
- P `constants/BookingFeeConstants.java` — `DEFAULT_REGION_ID = -1L` (`:17`), `DEFAULT_SOURCE = "default"` (`:19`), `DEFAULT_FEE_VALUE = 10.00` (`:25`), max 1000.00 (`:30`).
- P `enums/BookingFeeGroupName.java:6-23` — `C, D, E, F, I, I1, I3, J3, J4`; no `J5` value, so `groupName=J5` → `fromString` null → base fee path (`BookingFeeResolutionService.java:397-401`).
- P `repositories/RegionExperimentFeeRepository.java:30-50` — active rows filtered by `minAppVersion`/`maxAppVersion` (null = unbounded); enforced query ignores group.
- `polygon/src/main/resources/application.yml:19` `bagra-polygon-id: -1`; `application-qa.yml:15` 14; `application-prod.yml:15` 8.
- NOT FOUND: per-region fee rows / category values — DB data, not in repo.

### Where the app gets the fee
- `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/PolygonApiService.kt:11-17` — `GET api/v1/booking-fee/resolveV4` with `source = "CUSTOMER_APP"`, lat, lng, groupName; base `env.polygon` (`AppConfig.kt:157,180` `…/polygon-service/`).
- `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/di/NetworkModule.kt:189` — interceptor adds `X-App-Version` header.
- `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/BookingRepository.kt:185-191` — null `data` → failure "resolveV4 returned no booking-fee data".
- BVM:1079-1093 `resolveBookingCosts()` → fee then SD (`BookingRepository.kt:193-200`, SD default 300.0 when data null).
- BVM:1100-1161 — `fetchBookingFeeInternal`: `feeValue` → `bookingFee` + session cache; `strikePrice`; `planAmount`/`noOfPlanDays`/`planId` → offer fields; `finalizeBookingFlowVariant(data)` settles the arm from the returned groupName; SDUI arms get `applyJ2Anchor`; failure → `apiErrorNotifier.notifyServerError()` except J5 unserved location (`notifyOnFailure=false`).
- BVM:1399-1400 `paymentAmount` = saved booking `bookingFee` if > 0 else in-memory fee. BVM:3143-3148 `checkoutAmountFor`: route amount > 0 → it; else journey payable amount; else booking `planAmount`; else booking `bookingFee`.
- BVM:1311 — `CreateBookingRequest.bookingFee = offerPrice if isVariantEF && offerPrice > 0 else bookingFee`; `:1316` `isAreaZeroFee = bookingFeeStrike != null`.
