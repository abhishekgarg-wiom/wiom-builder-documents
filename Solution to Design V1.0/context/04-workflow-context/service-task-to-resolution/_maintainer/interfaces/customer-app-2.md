# Interfaces — service-task-to-resolution — Customer app (`CustomerApp-KOTLIN`), reader 2

All 34 candidates opened in full (file + the view model each one reads from, where it had one).
None belongs to this workflow — see reasons below. No rows written.

## Rows

None.

## Not this workflow

All candidates are booking, login, renewal-payment, or install-onboarding screens from the
`feature/booking`, `feature/renewal`, `feature/installation` and `feature/chat` modules, pulled in
by module-level seed expansion (the inventory's "Seeds found" column shows `(same module)`/`(module)`
for all of them, meaning the hit was elsewhere in their module, not in the file itself). None shows a
customer-raised internet problem, a service task, CSP/Technician work on one, escalation, platform
takeover, or a Netbox swap.

- `JuspayPaymentScreen.kt`, `PaymentFailedScreen.kt`, `PaymentPendingScreen.kt`,
  `PaymentProcessingScreen.kt`, `PaymentSuccessScreen.kt` (`feature/booking/.../ui/`) — the
  booking-fee Juspay payment funnel (initiate → process → poll → success/fail). Pure payment-rail
  screens, no service task involved.
- `LoginPhoneScreen.kt`, `LoginOtpVerificationScreen.kt`, `LoginSsidScreen.kt`,
  `LoginAttemptBlockerDialog.kt`, `OneTapLoginScreen.kt`, `OtpVerificationScreen.kt`,
  `NumberVerifiedScreen.kt`, `NoBookingNoAccountScreen.kt` (`feature/booking/.../ui/`) — the
  login/OTP/SSID-login funnel for booking or existing-customer sign-in. `LoginPhoneScreen`'s only
  "resolve"-adjacent text is unrelated UI copy; no complaint or ticket handling anywhere in the file.
- `LocationCheckLoadingScreen.kt`, `LocationDeniedScreen.kt`,
  `LocationPermissionDeniedPermanentlyScreen.kt`, `LocationSearchBottomSheet.kt`
  (`feature/booking/.../ui/`) — location-permission and address-search screens in the booking funnel
  (serviceability check before a new connection), not a service task against an existing connection.
- `LandmarkScreen.kt`, `LandmarkTypeScreen.kt` (`feature/chat/.../ui/`) — landmark/nearby-place
  capture used to refine a booking address (including the "wrong address" correction path), driven by
  `ChatViewModel.fetchNearbyPlaces`/`updateLandmarkInput`. This sets up where to install, not a
  problem report on a live connection.
- `OtherCancelReasonScreen.kt` (`feature/chat/.../ui/`) — the "other reason" free-text screen for
  **cancelling a booking** (`onCancelConfirmed`, booking-fee refund dialogs), not cancelling or
  escalating a service task.
- `ManageScreen.kt` (`feature/renewal/.../ui/`) — the account "Manage" settings screen (autopay,
  coupons, SSID/password change, payment history, router-recovery entry point, logout). Its
  `onHelpClick`/`onRouterRecoveryClick` are navigation hand-offs to other features (chat / the
  separate netbox-recovery workflow) but this screen itself shows no service-task data or actions.
- `MorningReminderScreen.kt`, `NightRechargeBottomSheet.kt`, `MyRewardsScreen.kt`,
  `PaymentHistoryScreen.kt`, `PlansScreen.kt`, `PasswordChangedScreen.kt`, `PhoneNumberChangedScreen.kt`
  (`feature/renewal/.../ui/`) — renewal/recharge reminders, rewards wallet, payment history, plan
  selection, and account-detail-changed confirmations. All renewal/account-management, not a raised
  connectivity problem or its resolution. `PaymentHistoryScreen` has a "call support" row
  (`8880322222`) but no service-task state.
- `PasswordSavedScreen.kt`, `PasswordSharedScreen.kt`, `QrCodeScreen.kt` (installation variant),
  `QrCodeScreen.kt` (renewal variant) — post-install/post-password-change Wi-Fi-credential sharing and
  QR-join screens. Onboarding/credential UX, not a service task.
- `PlanSelectionScreenF.kt` (`feature/booking/.../ui/`) — first-recharge plan picker (variant F),
  part of the paid-booking funnel, not a service task.
- `OfferCards.kt` (`feature/booking/.../ui/offers/`) — a pure data/model helper (`OfferCard`,
  `OfferCards.build`/`offeredPlans`) for the booking-offers screen's reward math; no UI, no service
  task.

## Not read

None — all 34 listed candidates were opened in full.

## Experiment arms and remote config

None found in these files bearing on this workflow. (`PlanSelectionScreenF` is gated behind a
not-yet-wired booking-flow variant per its own TODO, and `LoginOtpVerificationScreen`/`OtpVerificationScreen`/
`NumberVerifiedScreen` reference the J5/variant-F booking funnel, but none of this decides which
service-task-to-resolution screen a case sees — that workflow has no footprint in this file set.)
