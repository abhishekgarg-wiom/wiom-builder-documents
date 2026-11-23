# Interfaces — address-to-install — Customer app (`CustomerApp-KOTLIN`), reader 1 (rows on this side of the split)

Copied 2026-10-09 from the staging inventory `booking-to-install/_maintainer/interfaces/customer-app-1.md` (rows on this side of the split only), rewritten in the interface-reader row layout. Code paths are relative to the repo named in the staging file, under the snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`. A row is a pointer, not a fact; **Ends as** names the action row in `01-actions.md` it became.

## Rows

### Interface: Customer app — Installation bill (security-deposit / first-recharge summary, on-site)
- **Reached from:** `InstallationRoute.SecurityDepositSummary`, opened from the install-day flow with `amount`, `planAmount`, `planDays`, `freeDays`, `groupName` on the route (`feature/installation/.../navigation/InstallationNavGraph.kt:802-905`)
- **Shows, and what decides it:** Recharge line (only if `planAmount > 0`, with the green free-days strip when `freeDays > 0`) and/or the net-box deposit line (only if `amount - planAmount > 0`, with its refund note) and the total — all amounts are the `amount`/`planAmount`/`planDays`/`freeDays` route params (`feature/installation/.../ui/SecurityDepositSummaryScreen.kt:60-180`). On the pay-at-install arms this bill reports the J4 funnel's recharge step instead of the deposit step, decided by `CostBreakdownFlow.fromOrNull(route.groupName)?.isPayAtInstallFunnel` (`InstallationNavGraph.kt:827-829,833-848`)
- **Actions: button → handler → call:** "Pay ₹N" → `onProceed` → (J4 and J5 arms only) tracks `FIRST_PLAN_PAY_CLICKED`, then `navigate(InstallationRoute.SecurityDepositPaymentMethod(amount, paymentKey, planId, planAmount, groupName, planDuration, offerEligible, offerApplied, offerId))` (`InstallationNavGraph.kt:862-898`). Back arrow → `popBackStack()`
- **Defaults and ranges:** None
- **Messages:** `s.sdSummaryTitle/sdSummaryRechargeName/sdSummaryNetBox/sdSummaryRefund/sdSummaryTotal/sdSummaryPayButton/sdSummaryFreeNet/sdSummaryFreeNetNote` from `LocalInstallationStrings` — string-table file not opened
- **Failure and status screens; polling:** None drawn on this screen; the payment method/Juspay/QR/processing/success/failed/pending screens that follow (`InstallationRoute.SecurityDeposit{PaymentMethod,JuspayPayment,QrPayment,QrWhatsAppWaiting,Processing,Success,Failed,Pending}`, `InstallationNavGraph.kt:908-1340`) are wired in the same nav graph but are not candidates in this part and were not opened
- **Ends as:** action: Customer app: pay the deposit or installation payment

### Interface: Customer app — H-variant first-recharge billing summary
- **Reached from:** `BookingRoute.FirstRechargeSummary(planId, planDays, planAmount, sdAmount)` (`feature/booking/.../navigation/BookingNavGraph.kt:5244-5270`)
- **Shows, and what decides it:** Plan row, security-deposit row + refund note, total — all from route params; `s.firstRechargeBillSummaryTitle/firstRechargePlanRowLabel/firstRechargeSdLabel/firstRechargeSdRefundNote/firstRechargeSummaryTotalLabel` (`feature/booking/.../ui/FirstRechargeSummaryScreen.kt:44-176`)
- **Actions: button → handler → call:** CTA (`s.firstRechargeSummaryCta`) → `viewModel.saveFirstRechargePlan(planId, planAmount, sdAmount, noOfPlanDays = planDays)` (`FirstRechargeSummaryScreen.kt:90-102`); on `uiState.isSaved` the screen calls `onSaved()` → `navigate(ChatRoute.ChatScreen) { popUpTo<BookingNavGraphRoute>{inclusive=true} }` (`BookingNavGraph.kt:5262-5266`). Back → `popBackStack()`
- **Defaults and ranges:** None
- **Messages:** Error text shown inline from `uiState.error` when `saveFirstRechargePlan` fails (`FirstRechargeSummaryScreen.kt:80-89`); not polled
- **Failure and status screens; polling:** CTA disabled while `uiState.isLoading`
- **Ends as:** action: Customer app: pick and pay the first plan (groups G and H)

### Interface: Customer app — H "confirm first recharge" payment summary
- **Reached from:** `BookingRoute.FirstRechargePaymentSummary(planId, planDays, planAmount, sdAmount)` (`BookingNavGraph.kt:5272-5302`)
- **Shows, and what decides it:** Plan row + security-deposit row/refund note + total, from route params (`feature/booking/.../ui/FirstRechargePaymentSummaryScreen.kt:39-142`)
- **Actions: button → handler → call:** "Pay ₹N" CTA → tracks `CONFIRM_FIRST_PLAN_PAY_CLICKED`, `navigate(InstallationRoute.SecurityDepositPaymentMethod(amount = planAmount+sdAmount, paymentKey = BOOKING_WITH_SD, planId, planAmount, groupName = uiState.costBreakdownVariant.key, planDuration = planDays))` (`BookingNavGraph.kt:5285-5299`). Back → `popBackStack()`
- **Defaults and ranges:** None
- **Messages:** None beyond the plan/deposit labels (same key family as the sibling screen above); string-table file not opened
- **Failure and status screens; polling:** None on this screen
- **Ends as:** action: Customer app: pick and pay the first plan (groups G and H)

### Interface: Customer app — Chat (main booking-to-install conversation surface)
- **Reached from:** Landing point after booking-fee payment for most arms (`navigateAfterBookingPayment` → `ChatRoute.ChatScreen`, `BookingNavGraph.kt:5964-5967,5973-5976`) and after the install-date pick; also reopened from many sub-screens' "back to chat" exits
- **Shows, and what decides it:** Sticky status banner: WiFi name (`uiState.selectedSsid`) + a status word mapped from `uiState.stickyState: ChatStickyState` — `SERVICE_STOPPED→"Service suspended"`, `BOOKING_ADDRESS_PENDING/BOOKING_SERVICEABILITY_PENDING→"Booking pending"`, `BOOKING_DONE→"Booking done ✓"`, `SETUP_PENDING→"Setup pending"`, `NET_ACTIVE→"Live"`, `INTERNET_INACTIVE→"Net inactive"`, `REFUND_IN_PROCESS→"Refund in process"` (`feature/chat/.../ui/ChatScreen.kt:777-801`). Message list from `uiState.chatItems` (dedup'd, reversed for newest-at-bottom), server-driven messages with CTAs (`ChatMessageBubble`, rendered by `ChatMessageItem`, `:892-984`). Typing indicator on `uiState.isWiomTyping`. Rewards gift icon in the app bar, gated on `uiState.isRewardsIconVisible`/`hasUnseenReward` (`:682-694`)
- **Actions: button → handler → call:** Sticky-banner CTA → tracks `STATE_HEADER_CTA_CLICKED`; `INTERNET_INACTIVE` → `onRecharge()`, else → `onCompleteBooking()` (`:303-315`). Any message CTA → `onCtaClick(action,label,messageId,contextVars)` → `viewModel.onCtaClick(...)`; an `http(s)://` action also opens it as a browser Intent (`:434-441`). Send button → `viewModel.sendChatMessage()` (`:500-503`). Mic press-and-hold → `viewModel.startMicRecording()`/`stopVoiceRecording()`, gated on `RECORD_AUDIO` permission (`:504-519`). Contact-save CTA on a message → opens `SaveContactBottomSheet` (dismissable) → `saveContact(...)` then a `SuccessDialog` (`:552-584`). Hamburger (manage) icon, gated on `uiState.isManageMenuEnabled` → `onManageClick` (out of this workflow — see Manage screen, Not this workflow) (`:709-720`)
- **Defaults and ranges:** None
- **Messages:** Chat message text and CTA labels are server-driven (not static string-table keys) — out of reach of this file; static chrome strings ("Wiom"/"Online", mic/voice-permission toasts) are inlined at `ChatScreen.kt:660-668,172-176`
- **Failure and status screens; polling:** Voice-recording error shown as a toast and cleared (`:181-186`); 30s recording safety timeout (`:189-194`); pagination loads more history when scrolled near the top (`:221-233`); no other failure state drawn on this screen itself
- **Ends as:** action: Customer app: read the chat banner

### Interface: Customer app — Install rating sheet (`InstallationRatingBottomSheet`) — added 2026-10-09
- **Reached from:** A chat button after setup (`feature/chat/.../ui/InstallationRatingBottomSheet.kt:57-77`; `viewmodel/ChatViewModel.kt:3140`).
- **Shows, and what decides it:** Five stars; for 1 to 3 stars a list of what went wrong and a comment box.
- **Actions: button → handler → call:** Submit → `rateInstallationFromChat` → the booking service's rating route; dismissible (`onDismissRequest`).
- **Defaults and ranges:** No star pre-selected.
- **Messages:** Title and options from `LocalChatStrings`; the happy code arrives afterwards as a server chat message whose words are in the message orchestrator's templates (not in the snapshot).
- **Failure and status screens; polling:** none
- **Ends as:** action: Customer app: rate the visit; action: In person: read the happy code to the Technician

### Interface: Customer app — Chat after install (recharge side: the app's `renewal` module) — added 2026-10-09
- **Reached from:** The same chat once the booking reads the net live (`feature/chat/.../viewmodel/ChatViewModel.kt:611-629, 700-715`).
- **Shows, and what decides it:** The banner from the customer backend's status; replies from the customer-state workflows.
- **Actions: button → handler → call:** Typed text and chips route through the customer-state workflow mapping; "net not working" starts the service-request intake.
- **Defaults and ranges:** none
- **Messages:** Server-driven; templates not in the snapshot
- **Failure and status screens; polling:** When the customer-status lookup fails, the booking rail answers with no message (`booking-service-java/src/main/java/com/wiom/service/workflow/CustomerWorkflowRoutingService.java:173, 213-256`).
- **Ends as:** action: Customer app: use the chat after install

## Not this workflow

| Candidate | Reason |
|---|---|
| `BookingCostScreen.kt` | Pre-booking "security deposit" education screen in the net-box intro flow, reached before the phone number/one-time-password step and before any booking exists or any booking fee is paid; CTA continues to `BookingFeeScreen` then on to name/number entry. |
| `CostBreakdownScreenModel.kt` | Not a screen — a pure data mapper (`fromVariant`) selecting which pre-payment cost-breakdown UI fields each booking-flow arm gets. Feeds the same pre-payment education flow as `BookingCostScreen`/`BookingFeeScreen`. |
| `BookingFeeScreen.kt` | Pre-booking "booking fee" cost-summary screen in the same net-box intro flow; CTA "rejoins the shared I flow at UserDetails" (name/phone), i.e. before the booking exists. |
| `PlanSelectionScreenF.kt` | Variant-F first-recharge plan picker shown after one-time-password verification but before any booking fee is paid — selecting a plan here is what decides the amount the subsequent payment screen charges; the payment itself has not happened yet. |
| `RechargePlansSheet.kt` (`netboxintro/RechargePlansSheet.kt`) | The plan-comparison bottom sheet opened from `BookingCostScreen`'s "see plans" link — same pre-payment education flow. |
| `BookingOffersScreen.kt` (`ui/offers/BookingOffersScreen.kt`) | J4N's screen between the SDUI cost page and checkout, shown to a customer who has not yet reached the pay action — same pre-payment position as `BookingFeeScreen`. |
| `LoginPhoneScreen.kt` | Phone-number entry for login/new-connection; precedes booking creation and any payment. |
| `LoginSsidScreen.kt` | WiFi-name + password login for an existing account holder; an alternate entry path for someone who already has a connection, not a step of this booking's install. |
| `OneTapLoginScreen.kt` | One-tap re-login for a returning account on this number; precedes the booking/payment step. |
| `NoBookingNoAccountScreen.kt` | Dead-end for a verified number with neither a booking nor an account; offers routes back into login/new-booking, before any booking exists. |
| `ExistingConnectionScreen.kt` | New-connection flow's stop for a number that already has an active connection; offers login or booking on a different number — not a step of installing the booking in hand. |
| `ManageScreen.kt` (`feature/renewal/.../ui/ManageScreen.kt`) | Ongoing account management (autopay, coupons, change WiFi name/password, payment history, router recovery) for a connection that is already live — reached from chat's "Manage" menu, gated on an existing live connection, i.e. after this workflow has already ended. |
| `J2NativeScreens.kt` | Not a screen — an argument-free token registry recording which native routes (offers/plan-list/checkout) sit on the SDUI journey's resume stack, so a relaunch replays them. No UI, no button, no handler of its own. |

## Not read

Staging reader's list (the author's follow-up is in the rows above and in `added-rows` notes):

None — every candidate file in `booking-to-install-customer-app-1.md` was opened in full, along with the view model, repository call or nav-graph wiring that supplies its data, except where noted inline above (string-table files and the SDUI JSON templates are not part of this candidate set and were not opened).

## Experiment arms and remote config

- **`cost_breakdown_flow`** (key `Experiments.Configs.COST_BREAKDOWN_FLOW`, `core/data/.../ab/Experiments.kt:349-409`) — the booking-flow arm (I3/J3/J4N/J4R/J5N/J5R) assigned per device/booking. Decides whether the checkout screen is the itemised `PayAtInstallCheckoutScreen` (J4N/J4R/J5N/J5R) or the plain `PaymentMethodScreen` (I3/J3), and whether a security deposit is charged at all (`isZeroSdFlow`, `Experiments.kt:159-168`). Default when unresolved: `J5N` (`Experiments.kt:363`). Assignment source: on-device weighted draw from Remote Config key `BOOKING_FLOW_SPLIT_I3J4J5` (`AppRemoteConfig.kt:46-59`, parsed at `RemoteConfigManager.kt:124-149`), overridable by a `wiom_flow` deep-link param (`Experiments.kt:24,407`).
- **`slotUpfrontEnabled`** (`AppRemoteConfig.kt:29`, RC key `SLOT_UPFRONT_ENABLED`, parsed `RemoteConfigManager.kt:101`) — default `true`. Makes the "Mandatory install-date pick" screen (`InstallDateSelectionScreen`) a required step between booking-fee payment and chat for the I/I1 arms.
- **`DEBUG_SKIP_SLOT_ACCEPT`** (`core/common/.../config/FeatureFlags.kt:93-106`) — default `true` in this snapshot. When the customer slot-accept call fails, the J2 flow proceeds to the recharge screen anyway rather than blocking; marked for removal once the QA backend branch is live.
- **`SDUI_ASSET_ONLY_SCREENS`** (`FeatureFlags.kt:40-64`) — deny-list `{location_home, j2_cost, j2_payment, j2_slot_selection}` that always loads from the bundled asset regardless of Remote Config/custom-server settings; `j2_payment` and `j2_slot_selection` are the two SDUI screen ids that fall inside this workflow (see the SDUI row above).
- **`SDUI_REMOTE_CONFIG_ENABLED`** / **`CUSTOM_SERVER_SDUI_ENABLED`** (`FeatureFlags.kt:15-80`) — defaults `true`/`false`. Control whether any non-pinned SDUI screen (including ones this workflow might add later) is sourced from Firebase Remote Config or a custom Node server before falling back to the bundled asset.
