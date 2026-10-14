# Interfaces — service-task-to-resolution — Customer app (`CustomerApp-KOTLIN`), reader 1

All 34 candidates opened (config/assignment files in full; each screen's whole file, plus its
imports/doc comments establishing the module and purpose). None belongs to this workflow — see
reasons below. No rows written.

## Rows

### Interface: Customer app — support-chat icon and pre-booking support chat (added by the author, 2026-10-14)
- **Reached from:** the app bar's call icon on screens that name themselves (`LocalSupportChatPageName`); all such screens are in `BookingNavGraph`. `AppBarViewModel` shows the support-chat entry when `showCallButton` is set or the screen's name is in `supportChatAvailableScreens` (`SUPPORT_CHAT_AVAILABILITY`; `code default` = the booking-screen set in `SupportChatPagesDefaultConfig`). Pointers: `notes/chat-raised-problem.md` §1 (`AppRemoteConfig.kt:9`, `SupportChatPagesDefaultConfig.kt:3-28`, `AppBarViewModel.kt:18-56`, `WiomTopAppBar.kt:63-136`, `BookingNavGraph.kt:5105-5131`).
- **Shows, and what decides it:** `SupportChatScreen` (module `feature/support_chat`), not the `ChatScreen` where installed customers raise problems; its welcome workflow is `support_chat_welcome_message`; typed text goes to booking-service `chat/send/pre-booking` with the page name.
- **Actions: button → handler → call:** its CTAs are `callRohit`, `understood`, `openQrPage`, `openPlansPage`, `loginWithSsidPassword`; no complaint or record action (`SupportChatViewModel.kt:266-328`). Installation and renewal screens and `ExistingConnectionScreen` provide no page name, so the list never shows the entry there.
- **Defaults and ranges:** the default set replaces wholesale when remote config sends the key (`RemoteConfigManager.kt:169-176`).
- **Messages:** server-sent (message orchestrator data).
- **Failure and status screens; polling:** none read.
- **Ends as:** not design-level: the remote-configured support chat is the pre-booking chat on booking screens; it has no problem flow and is not an entry to this workflow (traced for the author prompt's lead)

## Not this workflow

Six candidates are app-wide config/experiment classes, all about the **booking funnel**
(`feature/booking`'s I3/J3/J4/J5 cost-breakdown variants, SDUI screen sourcing, slot-upfront) or a
generic app-bar "support chat" toggle — none decides a service-task, CSP/Technician-work, escalation
or Netbox-swap screen. The remaining 28 are Compose screens/dialogs from `feature/booking`,
`feature/renewal`, `feature/installation` and `feature/chat` — all part of the new-connection
booking (B2I) funnel or the recharge/account-management (renewal) funnel, not a customer-raised
internet problem or its resolution.

- `AppRemoteConfig.kt` (`core/data/.../config/AppRemoteConfig.kt:1-109`) — Firebase Remote Config
  model: min app version, booking-flow split weights, J2 price-anchor catalog, Wiom TV promo,
  `supportChatAvailableScreens` (which screens show the support-chat icon). All booking-funnel or
  app-wide toggles; nothing about a service task.
- `ExperimentConfig.kt` (`core/data/.../ab/ExperimentConfig.kt:1-131`) — generic A/B-assignment
  declaration type (CleverTap vs. Remote-Config-split authority). A declaration shape, not a screen;
  its only live user (`Experiments.Configs.COST_BREAKDOWN_FLOW`) is the booking-flow split.
- `Experiments.kt` (`core/data/.../ab/Experiments.kt:1-645`) — the booking cost-breakdown
  C/D/E/F/G/H/I/I1/I3/J2/J3/J4N/J4R/J5N/J5R variant registry and the `decideBookingFlow` priority
  rule (deeplink → resolveV4 → Remote Config → compiled default `J5N`, lines 349-637). Entirely the
  new-connection booking funnel.
- `FeatureFlags.kt` (`core/common/.../config/FeatureFlags.kt:1-107`) — `DYNAMIC_UI_ENABLED`,
  `SDUI_REMOTE_CONFIG_ENABLED`, `SDUI_ASSET_ONLY_SCREENS` (`location_home`, `j2_cost`, `j2_payment`,
  `j2_slot_selection`), `CUSTOM_SERVER_SDUI_ENABLED`, `DEBUG_SKIP_SLOT_ACCEPT` — all booking-funnel
  SDUI/slot-accept switches.
- `RemoteConfigManager.kt` (`core/data/.../config/RemoteConfigManager.kt:21-178`) — fetches/parses
  `customer_kotlin_app_config[_qa]` into `AppRemoteConfig` above; same scope.
- `SduiRemoteConfigLoader.kt` (`core/common/.../sdui/repository/SduiRemoteConfigLoader.kt:29-143`) —
  loads `sdui_{screenId}` JSON for the SDUI booking screens; same scope.
- `AddressConfirmScreen.kt` (`feature/chat/.../ui/AddressConfirmScreen.kt:72-233`) — confirms the
  address captured during the booking chat flow (`ChatViewModel.saveAddressWithLocation`), with a
  voice-note/landmark review card. Sets up where a *new* connection gets installed; no service task.
- `CallRequestScreen.kt` (`feature/chat/.../ui/CallRequestScreen.kt:38-176`) — per its own comment
  (line 38-39), triggered from `CancelBookingReasonScreen` when the customer says they don't
  understand the (booking) process — offers a callback instead of cancelling the *booking*.
- `BookingDetailsScreen.kt` (`feature/booking/.../ui/BookingDetailsScreen.kt:42-275`) — booking
  summary (install task id labelled "Ticket ID" at line 93, address, SSID, cost breakdown, cancel
  CTA). The "ticket" seed hit is the install task id, not a service/complaint ticket.
- `BookingConfirmedScreen.kt` (`feature/booking/.../ui/BookingConfirmedScreen.kt:25-63`) — the
  booking-confirmed success screen in the new-connection funnel.
- `AutoPayScreen.kt` (`feature/renewal/.../ui/AutoPayScreen.kt:1-`) — renewal-module autopay
  mandate screen (icons for Cancel/CheckCircle/Schedule mandate states); recharge/billing, not a
  service task.
- `BillSummaryScreen.kt` (`feature/renewal/.../ui/BillSummaryScreen.kt:1-`) — renewal bill/coupon
  summary sheet; same scope.
- `CancelBookingReasonScreen.kt` (`feature/chat/.../ui/CancelBookingReasonScreen.kt:44-`) —
  reason-picker for **cancelling a booking** (`CancellationReasonData`), not cancelling or escalating
  a service task.
- `ChangePasswordScreen.kt`, `ChangePhoneNumberScreen.kt`, `ChangePhoneOtpScreen.kt`,
  `ChangeSsidScreen.kt` (`feature/renewal/.../ui/`) — account-settings screens (Wi-Fi password/SSID,
  phone-number change + OTP) reached from the renewal "Manage" area; account management, not a
  reported connectivity problem.
- `ChatTransitionScreen.kt` (`feature/chat/.../ui/ChatTransitionScreen.kt:33-100`) — a 2-second
  typing-animation hand-off into the booking chat (`onNavigateToChat`); no service-task content.
- `ConfirmLocationLaterScreen.kt`, `ConfirmLocationMapScreen.kt`, `ConfirmLocationScreen.kt`
  (`feature/booking/.../ui/`) — the booking funnel's pin-the-map/confirm-address steps (doc comment,
  `ConfirmLocationMapScreen.kt:66-70`), for where a *new* connection is installed.
- `CongratulationsScreen.kt` (`feature/installation/.../ui/CongratulationsScreen.kt:45-48`) —
  post-install "set your Wi-Fi password" congratulations screen in the install-onboarding funnel.
- `CouponBlockedDialog.kt`, `CouponOfferDialog.kt`, `CouponsScreen.kt` (`feature/renewal/.../ui/`) —
  renewal coupon/offer dialogs raised from the recharge bill (doc comments at
  `CouponBlockedDialog.kt:28-41`, `CouponOfferDialog.kt:29-38`); recharge offers, not a service task
  (the "swap" seed hit is unrelated prose about swapping which dialog shows).
- `ExistingConnectionScreen.kt` (`feature/booking/.../ui/ExistingConnectionScreen.kt:39-56`) — per
  its own doc comment, "the new-connection flow's stop for a number that already has an active
  connection" (log in vs. book with a new number); a new-booking guard, not a service task on the
  existing connection.
- `FirstRechargePaymentSummaryScreen.kt`, `FirstRechargeSelectionScreen.kt`,
  `FirstRechargeSummaryScreen.kt`, `FreeBookingProcessingScreen.kt` (`feature/booking/.../ui/`) —
  the first-recharge/booking-fee payment steps of the booking funnel (doc comment,
  `FirstRechargePaymentSummaryScreen.kt:31-36`: "confirmFirstRechargePage_h ... CTA opens the SD
  payment screen").
- `FreeTrialCarouselScreen.kt`, `HelpScreen.kt` (`feature/renewal/.../ui/`) — a renewal free-trial
  carousel and a renewal "call support / change phone number" screen
  (`HelpScreen.kt:37-38,41-89`: dials `8880322222`, routes to `onChangePhoneClick`); general support
  contact and account change, not a service-task screen.
- `InstallDateSelectionScreen.kt` (`feature/booking/.../ui/InstallDateSelectionScreen.kt:52-64`) —
  per its own doc comment, the mandatory install-date picker between booking-payment success and
  chat in the slot-upfront booking funnel.
- `InstallationRatingBottomSheet.kt`
  (`feature/chat/.../ui/InstallationRatingBottomSheet.kt:56-115`) — a post-installation star-rating
  sheet with feedback reasons (different_day/bad_service/late_service/misbehaviour/other); a
  satisfaction survey after the *install* visit, not raising or resolving a service task.

## Not read

None — every listed candidate was opened.

## Experiment arms and remote config

None found bearing on this workflow. The two config surfaces present in this file set —
`BOOKING_FLOW_SPLIT_I3J4J5` (`Experiments.kt`/`AppRemoteConfig.kt`, picks the I3/J3/J4N/J4R/J5N/J5R
booking-funnel arm) and `SUPPORT_CHAT_AVAILABILITY` (`AppRemoteConfig.kt:9`, which screens show the
generic support-chat icon) — govern the new-connection booking funnel and an app-wide chat
affordance respectively, not which service-task-to-resolution screen a case sees. This workflow has
no footprint in this candidate file set.
