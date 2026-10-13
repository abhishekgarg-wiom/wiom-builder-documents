# Interfaces — booking-fee-to-address — Customer app (`CustomerApp-KOTLIN`)

Pointer rows. Rows marked "(staging)" were copied from `booking-to-install/_maintainer/interfaces/customer-app-1.md`
(2026-10-09) and rewritten in the reader layout; rows marked "(added)" were added by the author. Paths are relative
to `CustomerApp-KOTLIN/` unless a repo is named. The staging file's Installation bill, the two group-H first-plan
summaries and the Chat row went to `address-to-install`.

## Rows

### Interface: Customer app — Booking details (staging)
- **Reached from:** chat CTA `OpenBookingDetails` (`feature/chat/.../navigation/ChatNavGraph.kt:494-496`); composable `feature/booking/.../navigation/BookingNavGraph.kt:2578-2606`.
- **Shows, and what decides it:** task id, full address, Wi-Fi name, paid booking fee, deposit row only when `sdAmount > 0` (`feature/booking/.../ui/BookingDetailsScreen.kt:91-246`), loaded by `BookingViewModel.loadSavedBookingData` (`viewmodel/BookingViewModel.kt:1349`).
- **Actions: button → handler → call:** edit address → `ChatRoute.SaveAddress(isFromEditLocation = false)` (save route); edit Wi-Fi name → `WifiNameSelection`; "Cancel booking" → `ChatRoute.CancellationReason()` (`BookingNavGraph.kt:2595-2603`).
- **Defaults and ranges:** none.
- **Messages:** `BookingStrings.kt:633` / `:920` "Cancel booking"; other labels in `LocalBookingStrings`.
- **Failure and status screens; polling:** none.
- **Ends as:** action: Customer app: view the booking details

### Interface: Customer app — Pay-at-install checkout (staging)
- **Reached from:** `BookingRoute.PaymentMethod` for the pay-at-install arms (`usesPayAtInstallCheckout`, `feature/booking/.../navigation/SduiBookingActions.kt:200-202`; `BookingNavGraph.kt:3737-4138`).
- **Shows, and what decides it:** itemised bill with Netbox, setup, deposit and offers at ₹0 and the booking fee (`ui/PayAtInstallCheckoutScreen.kt:250-345`); install address card.
- **Actions: button → handler → call:** "Pay ₹N" → `createTransaction(bookingFee, skipUpiIntent = true)` or `updateTransaction(APP)` → Juspay (`PayAtInstallCheckoutScreen.kt:409-429`); "No UPI or card" → QR payment; back → dismissible leave dialog (`:470-481`).
- **Defaults and ranges:** non-fee amounts are the literal `₹0` (`:504`).
- **Messages:** `strings/PayAtInstallCheckoutStrings.kt:97-100` / `:125-128` — "To reserve your spot", "No net installed, ₹{fee} comes back" (states what the system will do), "On install day you pay only for the recharge you pick".
- **Failure and status screens; polling:** loader while the transaction is created; failures route to the payment screens below.
- **Ends as:** action: Customer app: pay the booking fee

### Interface: Customer app — Payment method (plain checkout) (added)
- **Reached from:** `BookingRoute.PaymentMethod` for the deposit and plan-at-booking arms (`BookingNavGraph.kt:4041-4071`); an already-paid booking skips to `navigateAfterBookingPayment` (`:3933-3938`).
- **Shows, and what decides it:** the amount from `checkoutAmountFor` (`viewmodel/BookingViewModel.kt:3143-3148`).
- **Actions: button → handler → call:** pay → `createTransaction(amount, skipUpiIntent = true)` → `POST api/AddOnPayment/CreateTransaction` on the legacy payment service with queue `booking.fifo` and key `BOOKING_CAPTURE_PAYMENT` (`ui/PaymentMethodScreen.kt:215-220`; `core/data/.../repository/BookingRepository.kt:1037-1064`; `core/network/.../PaymentApiService.kt:17-37`; `core/network/.../AppConfig.kt:159,182`).
- **Defaults and ranges:** none.
- **Messages:** checkout strings.
- **Failure and status screens; polling:** see the processing row.
- **Ends as:** action: Customer app: pay the booking fee

### Interface: Customer app — Juspay payment (staging)
- **Reached from:** `onJuspayReady()` → `BookingRoute.JuspayPayment(amount)` (`BookingNavGraph.kt:4183-4219`).
- **Shows, and what decides it:** a spinner under the payment library's sheet (`ui/JuspayPaymentScreen.kt:136-147`).
- **Actions: button → handler → call:** library result `charged`, `pending_vbv` or `authorizing` → completed; anything else → failed (`:56-73`); back → library, else failed.
- **Defaults and ranges:** 30-second safety timer (`:112-117`).
- **Messages:** none.
- **Failure and status screens; polling:** completed → `PaymentProcessing`; failed → `PaymentFailed`.
- **Ends as:** action: Customer app: pay the booking fee

### Interface: Customer app — Payment processing, pending, failed and success (added)
- **Reached from:** the Juspay and QR screens (`BookingNavGraph.kt:4222-4447`).
- **Shows, and what decides it:** processing polls `checkPaymentStatus` every 5 s unless the library said `charged`; after `charged` waits 5 s and succeeds with no server check; else waits 30 s for a definite result, then pending (`authorizing`) or failed (`ui/PaymentProcessingScreen.kt:51-93`; `viewmodel/BookingViewModel.kt:2614-2657`). Pending: 5-minute countdown, 10 s poll (`ui/PaymentPendingScreen.kt:40-68`; `BookingViewModel.kt:2681-2756`). Success: "Recharge successful!" for zero-deposit arms, "Payment successful!" otherwise, with the amount (`BookingNavGraph.kt:4385-4447`). `persistPaymentSuccess` marks the booking paid on the phone (`BookingViewModel.kt:2759-2772`).
- **Actions: button → handler → call:** failed → "Retry Payment" → new transaction (`BookingNavGraph.kt:4450-4497`); success → post-payment date page for I3/J3/J4N/J4R/J5N/J5R, else chat (`:4425-4445`; `SduiBookingActions.kt:320-326`).
- **Defaults and ranges:** 30 s, 300 s, 5 s, 10 s as above.
- **Messages:** `strings/BookingStrings.kt:374-384, 585-596, 872-883` — "We're checking your payment status"; "Payment may take a few more minutes… we'll notify you once the payment is confirmed" (says what the system will do); "Payment Failed! Any amount if debited will get refunded within 4-7 days." (says what the system will do; no Wiom code does it); "Payment successful!" / "Recharge successful!".
- **Failure and status screens; polling:** pending timer expiry → failed (`BookingNavGraph.kt:4369-4373`).
- **Ends as:** action: Customer app: pay the booking fee

### Interface: Customer app — QR payment (added)
- **Reached from:** "No UPI or card" (`BookingNavGraph.kt:3952-3955`).
- **Shows, and what decides it:** a payment code; polls `checkPaymentStatusOnce()` every 5 s with no cap (`ui/QrPaymentScreen.kt:68-99`; `ui/QrWhatsAppWaitingScreen.kt:88-91`).
- **Actions: button → handler → call:** success → `navigateAfterBookingPayment`; failed → back.
- **Defaults and ranges:** none.
- **Messages:** QR labels.
- **Failure and status screens; polling:** as above.
- **Ends as:** action: Customer app: pay the booking fee

### Interface: Customer app — Mandatory install-date pick (native) (staging)
- **Reached from:** after the booking payment when `needsInstallDatePick()` (older deposit arms; `BookingNavGraph.kt:5969-5972`; `viewmodel/BookingViewModel.kt:675-701`).
- **Shows, and what decides it:** date tiles from `GET Booking/{mobile}/slots` (`viewmodel/InstallDateViewModel.kt:82-109`).
- **Actions: button → handler → call:** tap → select; "Confirm" → `PUT Booking/{mobile}/slots/accept` (`InstallDateViewModel.kt:119-148`).
- **Defaults and ranges:** no back affordance (`ui/InstallDateSelectionScreen.kt:58-60`).
- **Messages:** `LocalBookingStrings.installDate`.
- **Failure and status screens; polling:** "Something went wrong" + refresh (`InstallDateViewModel.kt:42-51,150-153`).
- **Ends as:** action: Customer app: pick an install date

### Interface: Customer app — SDUI dynamic screen: post-payment date page (staging)
- **Reached from:** the success screen for the live arms → `DynamicSduiScreen(SLOT_SELECTION, postPayment = true)`, stack cleared (`BookingNavGraph.kt:4425-4440`); relaunch destination `JourneyInstallDateSelection` (`:6014-6034`). The same renderer's pre-payment screens (`sdui_j2_cost`, `sdui_j2_edu1/2`, `location_home`, `sdui_j2_payment`) come before this workflow.
- **Shows, and what decides it:** up to four date rows (`feature/booking/src/main/assets/sdui_j2_slot_selection.json:154-600`) from the server list only; unavailable dates kept and shown full (`SduiBookingActions.kt:884-963`); the server marks every date available (`booking-service-java/.../service/impl/SlotService.java:669-757`).
- **Actions: button → handler → call:** row → select (full rows inert); "Confirm day" → `acceptSlot` → `PUT Booking/{mobile}/slots/accept`, success → chat with the stack cleared, failure → error line, stay (`SduiBookingActions.kt:964-1044`).
- **Defaults and ranges:** window today (before 12:00 IST) or tomorrow to today + 3 (`SlotService.java:707-719`; `booking-configuration.yml:51-54`).
- **Messages:** `sdui_j2_slot_selection.json:22-35` — "Choose a net setup date", "Confirm day", "Slot full", "Something went wrong, please try again".
- **Failure and status screens; polling:** load failure shows the error line, no fallback.
- **Ends as:** action: Customer app: pick an install date

### Interface: Customer app — Save address pages: house and street, landmark type, landmark (added)
- **Reached from:** chat action `openAddressScreen` (save route) or `addressScreen` (edit mode, location-change route) (`feature/chat/.../viewmodel/ChatViewModel.kt:1815-1832`; `navigation/ChatNavGraph.kt:800-856`).
- **Shows, and what decides it:** house, street, locality (and name for some groups) with the phone's location (`ui/SaveAddressScreen.kt:61-234`); landmark type; landmark, required (`ui/LandmarkScreen.kt:118`).
- **Actions: button → handler → call:** first page → `saveHomeAddress()` → `PUT Booking/address/save` without a street (`ChatViewModel.kt:2705-2786`); after the voice step `saveFullAddress()` with `street = landmark` → `PUT Booking/address/save`, or `PATCH Booking/address/change` in edit mode (`ChatViewModel.kt:2973-3031`).
- **Defaults and ranges:** landmark length capped.
- **Messages:** "पता कन्फर्म करें" (`strings/ChatStrings.kt:162,192`); failure "पता सेव करने में विफल".
- **Failure and status screens; polling:** inline error; retry by re-submitting.
- **Ends as:** action: Chat: save the address

### Interface: Customer app — Voice recording (landmark description) (staging)
- **Reached from:** `ChatRoute.VoiceRecording` in the address step (`ChatNavGraph.kt:1008-1068`).
- **Shows, and what decides it:** idle, recording, recorded and playing phases (`ui/VoiceRecordingScreen.kt:99-178`).
- **Actions: button → handler → call:** "Skip" → continue without audio; "Confirm" → `requestPresignedUrlAndStartUpload()` (background upload, failures only logged, `ChatViewModel.kt:2867-2899`; `VoiceUploadWorker.kt:25-70`) → `saveFullAddress()` or, from the wrong-address path, `AddressConfirm`.
- **Defaults and ranges:** 30-second maximum (`VoiceRecordingScreen.kt:101`).
- **Messages:** `LocalChatStrings` voice labels.
- **Failure and status screens; polling:** permission and recording toasts; a blocking dialog while saving.
- **Ends as:** action: Chat: save the address

### Interface: Customer app — Wrong-address location check, at-home check and address confirm (added)
- **Reached from:** cancel reason "wrong address" (`ChatNavGraph.kt:1139, 1254-1360`).
- **Shows, and what decides it:** a location check whose `serviceable` answer is not read (`ChatViewModel.kt:3150-3172`); then the address pages; then a confirm page (`ui/AddressConfirmScreen.kt:86-115`).
- **Actions: button → handler → call:** confirm → `saveAddressWithLocation` → `PATCH Booking/address/change` (`ChatViewModel.kt:3182-3220`) → `AddressService.updateBookingAddressWithLocation` (`booking-service-java/.../service/impl/AddressService.java:529-577`).
- **Defaults and ranges:** none.
- **Messages:** "You can easily update your address, your booking will be completely safe" (`strings/ChatStrings.kt:223, 341`) — says what the system will do.
- **Failure and status screens; polling:** inline address error.
- **Ends as:** action: Customer app: change the address

### Interface: Customer app — Cancellation reason (staging)
- **Reached from:** Booking details "Cancel booking", or chat action `cancelBooking` (`ChatViewModel.kt:1926-1932`; `ChatNavGraph.kt:1106-1172`).
- **Shows, and what decides it:** reasons from `GET Booking/cancellation-reasons` by booking state (`ChatViewModel.kt:3054-3072`; `booking-service-java/.../domain/constants/CancellationReasonConstants.java:58-132`).
- **Actions: button → handler → call:** price, delay, unclear → call request; other → free text; wrong address → change-or-cancel dialog; else confirm dialog → `PATCH Booking/cancel` (`ui/CancelBookingReasonScreen.kt:96-187`; `ChatViewModel.kt:3098-3117`). All dialogs dismissible.
- **Defaults and ranges:** none.
- **Messages:** "If you cancel this booking, ₹{fee} won't be refunded, Do you still want to cancel?" when the fee is paid (`strings/ChatStrings.kt:231, 349`; `CancelBookingReasonScreen.kt:169-184`) — says what the system will do, and it does not; "Do you really want to cancel the booking?" otherwise.
- **Failure and status screens; polling:** loader while reasons load; a failed cancel only hides the loader.
- **Ends as:** action: Customer app: cancel the booking

### Interface: Customer app — Cancellation reason with the cancel popup hidden (added)
- **Reached from:** a chat cancel button on a message sent with the hide-popup flag, such as the no-arrival breach message (`booking-service-java/.../service/impl/PartnerDelayedService.java:250-256`; `ChatViewModel.kt:1926-1932`).
- **Shows, and what decides it:** the same reason list.
- **Actions: button → handler → call:** unclear, price, delay → call request; other → free text; wrong address → the change-address path; unavailable date → nothing; any other reason → `PATCH Booking/cancel` at once, with no confirmation and no fee warning (`feature/chat/.../ui/CancelBookingReasonScreen.kt:96-113`); the call-request page's cancel also skips the dialog (`ui/CallRequestScreen.kt:137`).
- **Defaults and ranges:** none.
- **Messages:** none before the cancel.
- **Failure and status screens; polling:** as the reason screen.
- **Ends as:** action: Customer app: cancel the booking

### Interface: Customer app — Direct cancel popup from chat (added)
- **Reached from:** chat action `cancelBookingPopup` (`ChatViewModel.kt:1934-1940`; `ChatNavGraph.kt:484-492, 700-720`).
- **Shows, and what decides it:** the same fee-paid or generic confirm dialog; with `hideCancelPopup` the app cancels at once with reason "other".
- **Actions: button → handler → call:** confirm → `PATCH Booking/cancel`; dismiss → `triggerCancelBookingBackWorkflow`.
- **Defaults and ranges:** none.
- **Messages:** as the reason screen.
- **Failure and status screens; polling:** none.
- **Ends as:** action: Customer app: cancel the booking

### Interface: Customer app — Other cancellation reason (staging)
- **Reached from:** reason "other" (`ChatNavGraph.kt:1174-1199`).
- **Shows, and what decides it:** a free-text box (`ui/OtherCancelReasonScreen.kt:44-124`).
- **Actions: button → handler → call:** "Cancel" (enabled at 50+ characters) → same confirm dialog → `cancelBookingWithReason(reason, "other")` (`:135-176`).
- **Defaults and ranges:** `MIN_REASON_CHARS = 50`.
- **Messages:** as the reason screen.
- **Failure and status screens; polling:** inline length error.
- **Ends as:** action: Customer app: cancel the booking

### Interface: Customer app — Call request instead of cancelling (staging)
- **Reached from:** reasons price, delay, unclear (`ChatNavGraph.kt:1201-1252`).
- **Shows, and what decides it:** the customer's own number (`ui/CallRequestScreen.kt:42-123`).
- **Actions: button → handler → call:** "Request a call back" → `POST Booking/callback-request` (`ChatViewModel.kt:3074-3092`; `booking-service-java/.../controller/bookingV2/BookingControllerV2.java:343-350`); "Cancel booking anyway" → confirm dialog → cancel with the reason label.
- **Defaults and ranges:** none.
- **Messages:** "हमारी टीम आपको कॉल करके सब आसान भाषा में समझा देगी" (`strings/ChatStrings.kt:217-221`) — says what the system will do; nothing reads the record.
- **Failure and status screens; polling:** none drawn.
- **Ends as:** action: Customer app: request a call instead of cancelling

### Interface: Customer app — Support chat (in-flow help) (staging)
- **Reached from:** headset icon on several booking screens, gated by remote config `supportChatAvailableScreens` (`core/data/.../config/AppRemoteConfig.kt:9`).
- **Shows, and what decides it:** a separate help chat seeded with the booking fee and deposit (`feature/support_chat/.../ui/SupportChatScreen.kt:79-260`).
- **Actions: button → handler → call:** message CTAs (dialer, QR payment, plans, back).
- **Defaults and ranges:** none.
- **Messages:** server-driven.
- **Failure and status screens; polling:** none.
- **Ends as:** not design-level: a help channel whose answers are message content outside the code read; it moves no record

### Interface: Customer app — Chat status banner (added)
- **Reached from:** the chat's sticky banner.
- **Shows, and what decides it:** `computeStickyState` (`feature/chat/.../viewmodel/ChatViewModel.kt:1273-1335`): −9/−10 → "Service suspended"; install marker VERIFY_HAPPY_CODE → "Live"; slot-first group: status ≥ 40 or any install marker → "Setup pending", address without house or street → "Booking pending", else "Booking done ✓"; other groups use payment status and the marker. Labels `ui/ChatScreen.kt:776-786`.
- **Actions: button → handler → call:** none before install.
- **Defaults and ranges:** none.
- **Messages:** "Booking pending", "Booking done ✓", "Setup pending", "Service suspended".
- **Failure and status screens; polling:** refreshed with the booking.
- **Ends as:** action: Customer app: read the chat banner

## Not this workflow

- Pre-payment screens (`BookingCostScreen.kt`, `CostBreakdownScreenModel.kt`, `BookingFeeScreen.kt`, `PlanSelectionScreenF.kt`, `RechargePlansSheet.kt`, `BookingOffersScreen.kt`, login screens, `NoBookingNoAccountScreen.kt`, `ExistingConnectionScreen.kt`) come before the booking payment.
- `ManageScreen.kt` is after install. `J2NativeScreens.kt` is a route registry.

## Not read

- Message templates (all chat bubble text): stored in the message orchestrator's database tables, not in the snapshot.

## Experiment arms and remote config

- `cost_breakdown_flow`, remote config split `BOOKING_FLOW_SPLIT_I3J4J5` (default empty), compiled default `J5N`; arms I3, J3, J4 (J4N/J4R), J5 (J5N/J5R); retired arms folded I/I1 → I3, J2 → J3 (`core/data/.../ab/Experiments.kt:363-447, 589-637`; `config/AppRemoteConfig.kt:45-59`).
- `SLOT_UPFRONT_ENABLED` default true: the native date page for older deposit arms (`AppRemoteConfig.kt:29`).
- `SDUI_ASSET_ONLY_SCREENS` pins `j2_slot_selection` to the bundled asset (`core/common/.../config/FeatureFlags.kt:40-64`).
