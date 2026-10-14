# Interface candidates

Seeds: restore, complaint, service task, servicetask, swap, netboxswap, escalat, resolve, restore/candidates, diagnos, ivr pin, no internet, ticket

Machine output from `scripts/interfaces.py`. Each candidate holds at least one seed. Interface readers open each one; a row in `_maintainer/interfaces/` ends as an action row or "not design-level: <reason>".

## Customer app (`CustomerApp-KOTLIN`)

8 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | AppRemoteConfig | restore, resolve | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/AppRemoteConfig.kt` |
| assignment | ExperimentConfig | resolve | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/ExperimentConfig.kt` |
| assignment | Experiments | resolve | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt` |
| assignment | FeatureFlags | (always listed) | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/config/FeatureFlags.kt` |
| assignment | RemoteConfigManager | resolve | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/RemoteConfigManager.kt` |
| assignment | SduiRemoteConfigLoader | (always listed) | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/repository/SduiRemoteConfigLoader.kt` |
| module screen | AddressConfirmScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/AddressConfirmScreen.kt` |
| module screen | AutoPayScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/AutoPayScreen.kt` |
| module screen | BillSummaryScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/BillSummaryScreen.kt` |
| module screen | BookingConfirmedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/BookingConfirmedScreen.kt` |
| module screen | BookingDetailsScreen | ticket, (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/BookingDetailsScreen.kt` |
| module screen | CallRequestScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/CallRequestScreen.kt` |
| module screen | CancelBookingReasonScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/CancelBookingReasonScreen.kt` |
| module screen | ChangePasswordScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ChangePasswordScreen.kt` |
| module screen | ChangePhoneNumberScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ChangePhoneNumberScreen.kt` |
| module screen | ChangePhoneOtpScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ChangePhoneOtpScreen.kt` |
| module screen | ChangeSsidScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ChangeSsidScreen.kt` |
| module screen | ChatTransitionScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatTransitionScreen.kt` |
| module screen | ConfirmLocationLaterScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/ConfirmLocationLaterScreen.kt` |
| module screen | ConfirmLocationMapScreen | resolve, (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/ConfirmLocationMapScreen.kt` |
| module screen | ConfirmLocationScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/ConfirmLocationScreen.kt` |
| module screen | CongratulationsScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/CongratulationsScreen.kt` |
| module screen | CouponBlockedDialog | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponBlockedDialog.kt` |
| module screen | CouponOfferDialog | swap, (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponOfferDialog.kt` |
| module screen | CouponsScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponsScreen.kt` |
| module screen | ExistingConnectionScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/ExistingConnectionScreen.kt` |
| module screen | FirstRechargePaymentSummaryScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargePaymentSummaryScreen.kt` |
| module screen | FirstRechargeSelectionScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargeSelectionScreen.kt` |
| module screen | FirstRechargeSummaryScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargeSummaryScreen.kt` |
| module screen | FreeBookingProcessingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FreeBookingProcessingScreen.kt` |
| module screen | FreeTrialCarouselScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/FreeTrialCarouselScreen.kt` |
| module screen | HelpScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/HelpScreen.kt` |
| module screen | InstallDateSelectionScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/InstallDateSelectionScreen.kt` |
| module screen | InstallationRatingBottomSheet | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/InstallationRatingBottomSheet.kt` |
| module screen | JuspayPaymentScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/JuspayPaymentScreen.kt` |
| module screen | LandmarkScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/LandmarkScreen.kt` |
| module screen | LandmarkTypeScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/LandmarkTypeScreen.kt` |
| module screen | LocationCheckLoadingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LocationCheckLoadingScreen.kt` |
| module screen | LocationDeniedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LocationDeniedScreen.kt` |
| module screen | LocationPermissionDeniedPermanentlyScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LocationPermissionDeniedPermanentlyScreen.kt` |
| module screen | LocationSearchBottomSheet | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LocationSearchBottomSheet.kt` |
| module screen | LoginAttemptBlockerDialog | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LoginAttemptBlockerDialog.kt` |
| module screen | LoginOtpVerificationScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LoginOtpVerificationScreen.kt` |
| module screen | LoginPhoneScreen | resolve, (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LoginPhoneScreen.kt` |
| module screen | LoginSsidScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LoginSsidScreen.kt` |
| module screen | ManageScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ManageScreen.kt` |
| module screen | MorningReminderScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/MorningReminderScreen.kt` |
| module screen | MyRewardsScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/MyRewardsScreen.kt` |
| module screen | NightRechargeBottomSheet | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/NightRechargeBottomSheet.kt` |
| module screen | NoBookingNoAccountScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/NoBookingNoAccountScreen.kt` |
| module screen | NumberVerifiedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/NumberVerifiedScreen.kt` |
| module screen | OfferCards | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/offers/OfferCards.kt` |
| module screen | OneTapLoginScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/OneTapLoginScreen.kt` |
| module screen | OtherCancelReasonScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/OtherCancelReasonScreen.kt` |
| module screen | OtpVerificationScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/OtpVerificationScreen.kt` |
| module screen | PasswordChangedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PasswordChangedScreen.kt` |
| module screen | PasswordSavedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/PasswordSavedScreen.kt` |
| module screen | PasswordSharedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/PasswordSharedScreen.kt` |
| module screen | PaymentFailedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentFailedScreen.kt` |
| module screen | PaymentHistoryScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PaymentHistoryScreen.kt` |
| module screen | PaymentPendingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentPendingScreen.kt` |
| module screen | PaymentProcessingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentProcessingScreen.kt` |
| module screen | PaymentSuccessScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentSuccessScreen.kt` |
| module screen | PhoneNumberChangedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PhoneNumberChangedScreen.kt` |
| module screen | PlanSelectionScreenF | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PlanSelectionScreenF.kt` |
| module screen | PlansScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PlansScreen.kt` |
| module screen | QrCodeScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/QrCodeScreen.kt` |
| module screen | QrCodeScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/QrCodeScreen.kt` |
| module screen | QrPaymentScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/QrPaymentScreen.kt` |
| module screen | QrWhatsAppWaitingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/QrWhatsAppWaitingScreen.kt` |
| module screen | RatingBottomSheet | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/RatingBottomSheet.kt` |
| module screen | RatingScreen | ticket, (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RatingScreen.kt` |
| module screen | RemindMeConfirmedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/RemindMeConfirmedScreen.kt` |
| module screen | RenewalJuspayPaymentScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalJuspayPaymentScreen.kt` |
| module screen | RenewalPaymentFailedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentFailedScreen.kt` |
| module screen | RenewalPaymentMethodScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentMethodScreen.kt` |
| module screen | RenewalPaymentPendingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentPendingScreen.kt` |
| module screen | RenewalPaymentProcessingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentProcessingScreen.kt` |
| module screen | RenewalPaymentSuccessScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentSuccessScreen.kt` |
| module screen | RenewalQrPaymentScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalQrPaymentScreen.kt` |
| module screen | RenewalQrWhatsAppWaitingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalQrWhatsAppWaitingScreen.kt` |
| module screen | RouterPickupSummaryScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterPickupSummaryScreen.kt` |
| module screen | RouterRecoveryScreen | resolve, (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterRecoveryScreen.kt` |
| module screen | RouterRecoveryUpiScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterRecoveryUpiScreen.kt` |
| module screen | SaveAddressScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/SaveAddressScreen.kt` |
| module screen | ScheduleBookingConfirmedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/ScheduleBookingConfirmedScreen.kt` |
| module screen | ScheduleBookingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/ScheduleBookingScreen.kt` |
| module screen | SecurityDepositFailedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositFailedScreen.kt` |
| module screen | SecurityDepositJuspayPaymentScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositJuspayPaymentScreen.kt` |
| module screen | SecurityDepositPaymentMethodScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositPaymentMethodScreen.kt` |
| module screen | SecurityDepositPendingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositPendingScreen.kt` |
| module screen | SecurityDepositProcessingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositProcessingScreen.kt` |
| module screen | SecurityDepositQrPaymentScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositQrPaymentScreen.kt` |
| module screen | SecurityDepositQrWhatsAppWaitingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositQrWhatsAppWaitingScreen.kt` |
| module screen | SecurityDepositSuccessScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositSuccessScreen.kt` |
| module screen | SecurityDepositSummaryScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositSummaryScreen.kt` |
| module screen | SelfieCaptureScreen | resolve, (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SelfieCaptureScreen.kt` |
| module screen | SelfiePreviewScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SelfiePreviewScreen.kt` |
| module screen | SelfieSharedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SelfieSharedScreen.kt` |
| module screen | ServiceableScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/ServiceableScreen.kt` |
| module screen | SetPasswordScreen | restore, (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SetPasswordScreen.kt` |
| module screen | SlotSelectionScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SlotSelectionScreen.kt` |
| module screen | SlowInternetScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SlowInternetScreen.kt` |
| module screen | SpecialOfferDialogI | resolve, (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/SpecialOfferDialogI.kt` |
| module screen | SpeedTestVideoScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SpeedTestVideoScreen.kt` |
| module screen | SsidChangedSuccessScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/SsidChangedSuccessScreen.kt` |
| module screen | StopAutoPayReasonScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/StopAutoPayReasonScreen.kt` |
| module screen | UnavailableServiceScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/UnavailableServiceScreen.kt` |
| module screen | UnserviceableScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/UnserviceableScreen.kt` |
| module screen | VipMembershipScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/VipMembershipScreen.kt` |
| module screen | VoiceRecordingScreen | swap, (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/VoiceRecordingScreen.kt` |
| module screen | WebViewScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/WebViewScreen.kt` |
| module screen | WhereToSubmitRouterScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/WhereToSubmitRouterScreen.kt` |
| module screen | WifiConnectScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/WifiConnectScreen.kt` |
| module screen | WifiConnectedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/WifiConnectedScreen.kt` |
| module screen | WifiNameConfirmedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/WifiNameConfirmedScreen.kt` |
| module screen | WifiNameSelectionScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/WifiNameSelectionScreen.kt` |
| module screen | WifiNotConnectedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/WifiNotConnectedScreen.kt` |
| module screen | WifiReconnectFailedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/WifiReconnectFailedScreen.kt` |
| module screen | WifiReconnectSuccessScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/WifiReconnectSuccessScreen.kt` |
| module screen | WiomTvPromoSheet | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/WiomTvPromoSheet.kt` |
| module screen | WrongAddressAtHomeScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/WrongAddressAtHomeScreen.kt` |
| module screen | WrongAddressLocationCheckScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/WrongAddressLocationCheckScreen.kt` |
| screen | PaymentMethodScreen | restore, resolve, ticket | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentMethodScreen.kt` |
| screen | BookingOffersScreen | restore, resolve | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/offers/BookingOffersScreen.kt` |
| screen | ChatScreen | restore, resolve | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt` |
| screen | OfferPlansScreen | swap, resolve | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/OfferPlansScreen.kt` |
| screen | PayAtInstallCheckoutScreen | restore, resolve | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PayAtInstallCheckoutScreen.kt` |
| screen | PreSelectedPlanScreenE | swap, resolve | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PreSelectedPlanScreenE.kt` |
| screen | SduiScreen | swap, resolve | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/ui/SduiScreen.kt` |
| screen | SduiScreenViewModel | swap, resolve | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/viewmodel/SduiScreenViewModel.kt` |
| screen | SpecialOfferDialogE | swap, resolve | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/SpecialOfferDialogE.kt` |
| screen | WifiCredentialsScreen | restore, resolve | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/WifiCredentialsScreen.kt` |


## CSP app (`wiom-csp-app`)

22 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | CallLogFeatureFlag | swap | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/calllog/CallLogFeatureFlag.kt` |
| assignment | ExitFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlag.kt` |
| assignment | ExitFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlagModule.kt` |
| assignment | IvrFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | swap | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | swap | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlagModule.kt` |
| label file | home_labels_hi_en.json | restore, complaint, swap, escalat, resolve, diagnos … | `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json` |
| label file | restore_labels_v1.0_hi_en.json | restore, swap, escalat, resolve, diagnos, no internet … | `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json` |
| label file | netbox_swap_labels_hi_en.json | swap, escalat, resolve, diagnos, ticket | `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json` |
| label file | assurance_strip_labels_v1.0_hi_en.json | restore, complaint, resolve, ticket | `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json` |
| label file | restore_labels_v1.0_hi_en.json | restore, escalat, resolve, diagnos | `wiom-csp-app/docs/features/restore-flow/restore_labels_v1.0_hi_en.json` |
| label file | assurance_strip_labels_v1.0_hi_en.json | restore, complaint, resolve | `wiom-csp-app/docs/features/assurance-strip/assurance_strip_labels_v1.0_hi_en.json` |
| label file | netbox_recovery_labels_hi_en.json | escalat, resolve, ticket | `wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json` |
| label file | home_labels_hi_en.json | restore, resolve | `wiom-csp-app/docs/features/home-shell/home_labels_hi_en.json` |
| label file | install_labels_v1.4_hi_en.json | resolve, ticket | `wiom-csp-app/app/src/main/assets/install_labels_v1.4_hi_en.json` |
| label file | netbox_labels_v1.2_hi_en.json | escalat, ticket | `wiom-csp-app/app/src/main/assets/netbox_labels_v1.2_hi_en.json` |
| label file | pickup_labels_v1.0_hi_en.json | resolve, ticket | `wiom-csp-app/app/src/main/assets/pickup_labels_v1.0_hi_en.json` |
| module screen | AadhaarCaptureScreen | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/AadhaarCaptureScreen.kt` |
| module screen | AcceptReturnScreen | ticket, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/AcceptReturnScreen.kt` |
| module screen | AddBankFlowScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/AddBankFlowScreen.kt` |
| module screen | AddFundsFlowScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/AddFundsFlowScreen.kt` |
| module screen | ArchiveScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/ArchiveScreen.kt` |
| module screen | ArrivalConfirmScreen | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/ArrivalConfirmScreen.kt` |
| module screen | AssuranceDebugScreen | ticket, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/AssuranceDebugScreen.kt` |
| module screen | AutoConfirmedDialog | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/AutoConfirmedDialog.kt` |
| module screen | BankAccountScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/BankAccountScreen.kt` |
| module screen | BannerData | (same module), (module), (module) | `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/BannerData.kt` |
| module screen | BannerSheets | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/BannerSheets.kt` |
| module screen | BannerTasksScreen | resolve, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/BannerTasksScreen.kt` |
| module screen | BatchSelectScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/BatchSelectScreen.kt` |
| module screen | BonusGatesSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/BonusGatesSheet.kt` |
| module screen | BookingCancelConfirmSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/BookingCancelConfirmSheet.kt` |
| module screen | CarryFeeDetailScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/CarryFeeDetailScreen.kt` |
| module screen | ChipDrilldownSheet | restore, (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/ChipDrilldownSheet.kt` |
| module screen | CiDetailScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/CiDetailScreen.kt` |
| module screen | CohortListScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/CohortListScreen.kt` |
| module screen | ConditionReportScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/ConditionReportScreen.kt` |
| module screen | ConditionScreen | (same module), (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/ConditionScreen.kt` |
| module screen | CoverageAssistSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/CoverageAssistSheet.kt` |
| module screen | CustodyConfirmSheet | resolve, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyConfirmSheet.kt` |
| module screen | CustodyHostScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyHostScreen.kt` |
| module screen | CustodyOutcomeScreen | resolve, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyOutcomeScreen.kt` |
| module screen | CustodySuccessScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodySuccessScreen.kt` |
| module screen | CustomerCancelledConfirmSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/CustomerCancelledConfirmSheet.kt` |
| module screen | CustomerUnreachableConfirmSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/CustomerUnreachableConfirmSheet.kt` |
| module screen | DeactivateBankSheet | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DeactivateBankSheet.kt` |
| module screen | DeclineConfirmedScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/DeclineConfirmedScreen.kt` |
| module screen | DeductionBreakdownScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeductionBreakdownScreen.kt` |
| module screen | DeliveryConfirmScreen | resolve, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeliveryConfirmScreen.kt` |
| module screen | DeliveryConfirmedScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeliveryConfirmedScreen.kt` |
| module screen | DepositDetailScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DepositDetailScreen.kt` |
| module screen | DepositHistoryScreen | restore, (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DepositHistoryScreen.kt` |
| module screen | DepositTxnDetailScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DepositTxnDetailScreen.kt` |
| module screen | DevicePhotoScreens | swap, (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/DevicePhotoScreens.kt` |
| module screen | DevicePickerSheet | swap, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/DevicePickerSheet.kt` |
| module screen | DisputeFormScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DisputeFormScreen.kt` |
| module screen | DisputePendingScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DisputePendingScreen.kt` |
| module screen | DrilldownBlock | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/DrilldownBlock.kt` |
| module screen | DrilldownCard | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/DrilldownCard.kt` |
| module screen | DrilldownSection | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/DrilldownSection.kt` |
| module screen | EarningsDrilldown | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/EarningsDrilldown.kt` |
| module screen | EducationSheet | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/EducationSheet.kt` |
| module screen | ExecutorAssignedScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignedScreen.kt` |
| module screen | ExecutorAssignmentSheet | restore, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignmentSheet.kt` |
| module screen | ExitInitiateScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/ExitInitiateScreen.kt` |
| module screen | ExitReasonSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExitReasonSheet.kt` |
| module screen | ExitSettlementScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/ExitSettlementScreen.kt` |
| module screen | ExitStatusScreen | escalat, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/ExitStatusScreen.kt` |
| module screen | F1OpportunityCard | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/F1OpportunityCard.kt` |
| module screen | FpvStatusScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/FpvStatusScreen.kt` |
| module screen | FpvUnderReviewScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/FpvUnderReviewScreen.kt` |
| module screen | GrowthIntentScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/GrowthIntentScreen.kt` |
| module screen | HelpScreens | (same module), (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/HelpScreens.kt` |
| module screen | IncidentBlockCard | resolve, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/IncidentBlockCard.kt` |
| module screen | InventoryScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/InventoryScreen.kt` |
| module screen | IspAccountMethodSheet | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/IspAccountMethodSheet.kt` |
| module screen | IspFormScreen | swap, (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/IspFormScreen.kt` |
| module screen | IspRechargeAudioScreen | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/IspRechargeAudioScreen.kt` |
| module screen | LedgerExportScreen | resolve, (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/LedgerExportScreen.kt` |
| module screen | LogoutConfirmDialog | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/LogoutConfirmDialog.kt` |
| module screen | LossFeedScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/LossFeedScreen.kt` |
| module screen | ManualEntrySheet | swap, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/ManualEntrySheet.kt` |
| module screen | MissingNetBoxScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/MissingNetBoxScreen.kt` |
| module screen | NbrecGroupCard | ticket, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/NbrecGroupCard.kt` |
| module screen | NbrecListScreen | ticket, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/NbrecListScreen.kt` |
| module screen | NetBoxConfirmSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/NetBoxConfirmSheet.kt` |
| module screen | NetBoxHomeScreen | restore, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxHomeScreen.kt` |
| module screen | NetBoxStateBanner | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxStateBanner.kt` |
| module screen | NotServiceableSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/shifting/NotServiceableSheet.kt` |
| module screen | OnboardingSdPromptScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OnboardingSdPromptScreen.kt` |
| module screen | OnboardingSdSuccessScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OnboardingSdSuccessScreen.kt` |
| module screen | OrderDetailScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OrderDetailScreen.kt` |
| module screen | OtpScreen | (same module), (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/OtpScreen.kt` |
| module screen | PathshalaScreen | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/PathshalaScreen.kt` |
| module screen | PaygAcceptanceScreen | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PaygAcceptanceScreen.kt` |
| module screen | PaygSystemInfoScreen | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PaygSystemInfoScreen.kt` |
| module screen | PaymentChecklistScreen | resolve, (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PaymentChecklistScreen.kt` |
| module screen | PendingConfirmationBanner | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/PendingConfirmationBanner.kt` |
| module screen | PendingConfirmationBlockerDialog | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/PendingConfirmationBlockerDialog.kt` |
| module screen | PhotoCaptureScreen | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PhotoCaptureScreen.kt` |
| module screen | PickupCohortScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/PickupCohortScreen.kt` |
| module screen | PickupExecutorSheet | restore, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/PickupExecutorSheet.kt` |
| module screen | PowerUpTimerScreen | swap, (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PowerUpTimerScreen.kt` |
| module screen | RecoveryListScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/RecoveryListScreen.kt` |
| module screen | RecoverySuccessScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/RecoverySuccessScreen.kt` |
| module screen | RequestNewScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/RequestNewScreen.kt` |
| module screen | RestoreExecutorSheet | restore, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreExecutorSheet.kt` |
| module screen | ReturnFlowScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/ReturnFlowScreen.kt` |
| module screen | RolloutCoverageAssistSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/RolloutCoverageAssistSheet.kt` |
| module screen | RolloutDeclineReasonSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/RolloutDeclineReasonSheet.kt` |
| module screen | ScannerScreen | (same module), (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/ScannerScreen.kt` |
| module screen | SdProfileScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/SdProfileScreen.kt` |
| module screen | SdTopUpScreen | escalat, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/SdTopUpScreen.kt` |
| module screen | SectionCard | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/SectionCard.kt` |
| module screen | SelfieCameraScreen | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/SelfieCameraScreen.kt` |
| module screen | SelfieReviewScreen | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/SelfieReviewScreen.kt` |
| module screen | SettlementDetailScreen | (same module), (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/SettlementDetailScreen.kt` |
| module screen | ShiftingExecutorSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/shifting/ShiftingExecutorSheet.kt` |
| module screen | SimInfoDebugScreen | resolve, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/SimInfoDebugScreen.kt` |
| module screen | SlotProposalSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/SlotProposalSheet.kt` |
| module screen | StubScreens | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/StubScreens.kt` |
| module screen | SuccessScreen | (same module), (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/SuccessScreen.kt` |
| module screen | SwitchOnConfirmScreen | swap, (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/SwitchOnConfirmScreen.kt` |
| module screen | TaskStateBanner | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/TaskStateBanner.kt` |
| module screen | TdsDrilldownScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/TdsDrilldownScreen.kt` |
| module screen | TdsHistoryScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/TdsHistoryScreen.kt` |
| module screen | TimerAudioCheckScreen | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/TimerAudioCheckScreen.kt` |
| module screen | TransferFlowScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/TransferFlowScreen.kt` |
| module screen | TwoMinFallbackContent | (same module), (module), (module) | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/TwoMinFallbackContent.kt` |
| module screen | UnreachableQualityWarningSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/UnreachableQualityWarningSheet.kt` |
| module screen | VerificationPendingScreen | (same module), (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/VerificationPendingScreen.kt` |
| module screen | WalletDebugScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletDebugScreen.kt` |
| module screen | WiomBanner | resolve, (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/WiomBanner.kt` |
| module screen | WiomConfirmBottomSheet | (same module), (module), (module) | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/WiomConfirmBottomSheet.kt` |
| module screen | WithdrawFlowScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WithdrawFlowScreen.kt` |
| screen | HomeDebugScreen | restore, swap, escalat, resolve, diagnos, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/HomeDebugScreen.kt` |
| screen | RestoreDrilldownContent | restore, swap, escalat, resolve, diagnos, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt` |
| screen | TaskDrilldownScreen | restore, swap, escalat, resolve, diagnos, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt` |
| screen | NetBoxSwapFailedScreen | swap, netboxswap, escalat, resolve, ticket | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapFailedScreen.kt` |
| screen | ShiftingDrilldownContent | restore, swap, escalat, resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/shifting/ShiftingDrilldownContent.kt` |
| screen | TaskCard | restore, service task, swap, resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt` |
| screen | DeviceDetailScreen | restore, swap, resolve, ticket | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt` |
| screen | HomeScreen | restore, swap, resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt` |
| screen | InstallDrilldownContent | complaint, swap, resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallDrilldownContent.kt` |
| screen | QualityDrilldown | restore, complaint, resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/QualityDrilldown.kt` |
| screen | RestoreDebugScreen | restore, escalat, resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/RestoreDebugScreen.kt` |
| screen | BatchBlockCard | swap, resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/BatchBlockCard.kt` |
| screen | DrilldownData | complaint, resolve, ticket | `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/DrilldownData.kt` |
| screen | ImpactedConnectionsSheet | complaint, resolve, ticket | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/ImpactedConnectionsSheet.kt` |
| screen | NetBoxDebugScreen | restore, escalat, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxDebugScreen.kt` |
| screen | NetBoxHomeV2Screen | restore, swap, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxHomeV2Screen.kt` |
| screen | NetBoxSwapErrorScreen | swap, netboxswap, ticket | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapErrorScreen.kt` |
| screen | NetBoxSwapHostScreen | swap, netboxswap, diagnos | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapHostScreen.kt` |
| screen | NetBoxSwapPhysicalSetupScreen | swap, netboxswap, diagnos | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhysicalSetupScreen.kt` |
| screen | PickupDrilldownContent | restore, resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt` |
| screen | WalletHomeScreen | restore, swap, resolve | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletHomeScreen.kt` |
| screen | ConnectionsDrilldown | resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ConnectionsDrilldown.kt` |
| screen | CtPageName | restore, swap | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/notifications/CtPageName.kt` |
| screen | CustodyScanScreen | swap, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyScanScreen.kt` |
| screen | CustomerDetailsScreen | restore, resolve | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/CustomerDetailsScreen.kt` |
| screen | DeductionNoticeScreen | swap, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeductionNoticeScreen.kt` |
| screen | DiagnoseFaultSheet | restore, diagnos | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/DiagnoseFaultSheet.kt` |
| screen | EscalationNoticeScreen | escalat, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/EscalationNoticeScreen.kt` |
| screen | ExposureDrilldown | swap, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ExposureDrilldown.kt` |
| screen | FinalStepScreens | swap, resolve | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/FinalStepScreens.kt` |
| screen | InstallStateBanner | resolve, ticket | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallStateBanner.kt` |
| screen | NetBoxSwapBridgeScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapBridgeScreen.kt` |
| screen | NetBoxSwapCameraScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapCameraScreen.kt` |
| screen | NetBoxSwapIntroScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapIntroScreen.kt` |
| screen | NetBoxSwapNotVerifiedScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapNotVerifiedScreen.kt` |
| screen | NetBoxSwapPhotoConfirmScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhotoConfirmScreen.kt` |
| screen | NetBoxSwapPhotoEduScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhotoEduScreen.kt` |
| screen | NetBoxSwapProcessingScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapProcessingScreen.kt` |
| screen | NetBoxSwapResumeBanner | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapResumeBanner.kt` |
| screen | NetBoxSwapScanSuccessScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapScanSuccessScreen.kt` |
| screen | NetBoxSwapSuccessScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapSuccessScreen.kt` |
| screen | NetBoxSwapVerifyingScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapVerifyingScreen.kt` |
| screen | OrderPaymentScreen | restore, swap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OrderPaymentScreen.kt` |
| screen | SwapReasonSheet | swap, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/SwapReasonSheet.kt` |
| screen | TicketScreen | resolve, ticket | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/TicketScreen.kt` |
| screen | WalletLedgerScreen | swap, resolve | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletLedgerScreen.kt` |
| screen | WebViewConfiguringContent | resolve, diagnos | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/WebViewConfiguringContent.kt` |


## Technician App (`Technician-App`)

7 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/ivr/IvrFeatureFlag.kt` |
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | swap | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | swap | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlagModule.kt` |
| label file | restore_labels_v1.0_hi_en.json | restore, complaint, swap, escalat, resolve, diagnos … | `Technician-App/app/src/main/assets/restore_labels_v1.0_hi_en.json` |
| label file | netbox_swap_labels_hi_en.json | swap, escalat, resolve, diagnos, ticket | `Technician-App/app/src/main/assets/netbox_swap_labels_hi_en.json` |
| label file | technician_labels_hi_en.json | restore, service task, escalat, resolve, diagnos | `Technician-App/app/src/main/assets/technician_labels_hi_en.json` |
| label file | home_labels_hi_en.json | restore, escalat, resolve, diagnos | `Technician-App/app/src/main/assets/home_labels_hi_en.json` |
| label file | netbox_recovery_labels_hi_en.json | escalat, resolve, ticket | `Technician-App/app/src/main/assets/netbox_recovery_labels_hi_en.json` |
| module screen | AadhaarCaptureScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/AadhaarCaptureScreen.kt` |
| module screen | ArrivalConfirmScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/ArrivalConfirmScreen.kt` |
| module screen | DevicePhotoScreens | swap, (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/DevicePhotoScreens.kt` |
| module screen | DevicePickerSheet | swap, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/DevicePickerSheet.kt` |
| module screen | DrilldownSection | ticket, (module), (module) | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/DrilldownSection.kt` |
| module screen | DrilldownTopBar | (same module), (module), (module) | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/DrilldownTopBar.kt` |
| module screen | FeedScreen | (same module), (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/FeedScreen.kt` |
| module screen | IspAccountMethodSheet | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/IspAccountMethodSheet.kt` |
| module screen | IspFormScreen | swap, (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/IspFormScreen.kt` |
| module screen | IspRechargeAudioScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/IspRechargeAudioScreen.kt` |
| module screen | ManualEntrySheet | swap, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/ManualEntrySheet.kt` |
| module screen | NbrecManualPhotoPrimerScreen | (same module), (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NbrecManualPhotoPrimerScreen.kt` |
| module screen | NbrecOcrScanScreen | resolve, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NbrecOcrScanScreen.kt` |
| module screen | NetboxCameraScreen | (same module), (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxCameraScreen.kt` |
| module screen | NetboxDrilldownRepository | resolve, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownRepository.kt` |
| module screen | NetboxReviewScreen | (same module), (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxReviewScreen.kt` |
| module screen | NotServiceableSheet | resolve, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/shifting/NotServiceableSheet.kt` |
| module screen | PaygAcceptanceScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/PaygAcceptanceScreen.kt` |
| module screen | PaygSystemInfoScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/PaygSystemInfoScreen.kt` |
| module screen | PaymentChecklistScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/PaymentChecklistScreen.kt` |
| module screen | PhotoCaptureScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/PhotoCaptureScreen.kt` |
| module screen | PowerUpTimerScreen | swap, (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/PowerUpTimerScreen.kt` |
| module screen | SelfieCameraScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/SelfieCameraScreen.kt` |
| module screen | SelfieReviewScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/SelfieReviewScreen.kt` |
| module screen | StateBanner | (same module), (module), (module) | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/StateBanner.kt` |
| module screen | StubScreens | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/StubScreens.kt` |
| module screen | SwapSummaryCard | swap, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/SwapSummaryCard.kt` |
| module screen | SwapTerminalScreen | swap, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/SwapTerminalScreen.kt` |
| module screen | SwitchOnConfirmScreen | swap, (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/SwitchOnConfirmScreen.kt` |
| module screen | TimerAudioCheckScreen | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/TimerAudioCheckScreen.kt` |
| module screen | TwoMinFallbackContent | (same module), (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/TwoMinFallbackContent.kt` |
| module screen | WebViewConfiguringContent | resolve, (module), (module) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/WebViewConfiguringContent.kt` |
| screen | RestoreDrilldownScreen | restore, swap, escalat, resolve, ticket | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownScreen.kt` |
| screen | RestoreDrilldownViewModel | restore, swap, resolve, diagnos, ivr pin | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownViewModel.kt` |
| screen | LotterySunsetScreen | restore, swap, resolve, ticket | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/LotterySunsetScreen.kt` |
| screen | NetBoxSwapScannerScreen | swap, netboxswap, escalat, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapScannerScreen.kt` |
| screen | NetboxDrilldownViewModel | swap, resolve, ivr pin, ticket | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownViewModel.kt` |
| screen | RestoreDrilldownRepository | restore, swap, resolve, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownRepository.kt` |
| screen | ShiftingDrilldownScreen | restore, swap, escalat, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/shifting/ShiftingDrilldownScreen.kt` |
| screen | NetBoxSwapErrorScreen | swap, netboxswap, ticket | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapErrorScreen.kt` |
| screen | NetBoxSwapFailedScreen | swap, netboxswap, escalat | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapFailedScreen.kt` |
| screen | NetBoxSwapHostScreen | swap, netboxswap, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapHostScreen.kt` |
| screen | NetBoxSwapNotVerifiedScreen | swap, netboxswap, escalat | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapNotVerifiedScreen.kt` |
| screen | NetBoxSwapPhysicalSetupScreen | swap, netboxswap, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhysicalSetupScreen.kt` |
| screen | NetboxDrilldownScreen | restore, resolve, ticket | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt` |
| screen | ResolveConfirmSheet | restore, resolve, ticket | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/ResolveConfirmSheet.kt` |
| screen | ShiftingDrilldownViewModel | restore, resolve, ivr pin | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/shifting/ShiftingDrilldownViewModel.kt` |
| screen | SwapReasonSheet | swap, resolve, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/SwapReasonSheet.kt` |
| screen | TaskCard | restore, swap, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/TaskCard.kt` |
| screen | CustomerDetailsScreen | restore, resolve | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/CustomerDetailsScreen.kt` |
| screen | DebugScreen | swap, netboxswap | `Technician-App/app/src/main/java/com/wiom/technician/debug/DebugScreen.kt` |
| screen | DiagnoseFaultSheet | restore, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/DiagnoseFaultSheet.kt` |
| screen | FinalStepScreens | swap, resolve | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/FinalStepScreens.kt` |
| screen | NetBoxSwapBridgeScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapBridgeScreen.kt` |
| screen | NetBoxSwapCameraScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapCameraScreen.kt` |
| screen | NetBoxSwapIntroScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapIntroScreen.kt` |
| screen | NetBoxSwapPhotoConfirmScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhotoConfirmScreen.kt` |
| screen | NetBoxSwapPhotoEduScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhotoEduScreen.kt` |
| screen | NetBoxSwapProcessingScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapProcessingScreen.kt` |
| screen | NetBoxSwapResumeBanner | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapResumeBanner.kt` |
| screen | NetBoxSwapScanSuccessScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapScanSuccessScreen.kt` |
| screen | NetBoxSwapSuccessScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapSuccessScreen.kt` |
| screen | NetBoxSwapVerifyingScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapVerifyingScreen.kt` |
| screen | RouteScreenMapper | restore, resolve | `Technician-App/app/src/main/java/com/wiom/technician/analytics/RouteScreenMapper.kt` |
| screen | ShiftingDrilldownRepository | restore, escalat | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/shifting/ShiftingDrilldownRepository.kt` |


## Wiom Hub (`wiom-hub`)

72 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| page or component | EventTypeRegistry.tsx | escalat, resolve, ticket | `wiom-hub/src/containers/csp/event-type-registry/EventTypeRegistry.tsx` |
| page or component | Menus.tsx | swap, resolve, ticket | `wiom-hub/src/constants/Menus.tsx` |
| page or component | CspPendingTickets.tsx | resolve, ticket | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/CspPendingTickets.tsx` |
| page or component | DispositionForm.tsx | resolve, ticket | `wiom-hub/src/containers/partnerIVR/ivr-form/DispositionForm.tsx` |
| page or component | EventDashboard.tsx | escalat, resolve | `wiom-hub/src/containers/csp/event-dashboard/EventDashboard.tsx` |
| page or component | NetBoxReturnRequests.tsx | resolve, ticket | `wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx` |
| page or component | NetworkDiagnostics.tsx | resolve, diagnos | `wiom-hub/src/containers/user-search/customer/customer-detail/NetworkDiagnostics.tsx` |
| page or component | PilotDebugging.tsx | resolve, diagnos | `wiom-hub/src/containers/SecondarySignal/PilotDebugging/PilotDebugging.tsx` |
| page or component | WelcomeCallDispositionForm.tsx | resolve, ticket | `wiom-hub/src/containers/welcome-call-crm/disposition/WelcomeCallDispositionForm.tsx` |
| page or component | appPermissions.ts | resolve, ticket | `wiom-hub/src/constants/appPermissions.ts` |
| page or component | helper.ts | escalat, resolve | `wiom-hub/src/containers/enforcement/helper.ts` |


## Server presenters (`csp-os-yaml/services/csp-gateway-service`)

7 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | HomeFeedService.java | restore, swap, resolve, ticket | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java` |
| presenter | TasQueueCardUpstream.java | restore, resolve, ticket | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/upstream/TasQueueCardUpstream.java` |
| presenter | TaskCardResponse.java | restore, resolve, ticket | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/TaskCardResponse.java` |
| presenter | IssueTypeLabels.java | restore, resolve | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/service/IssueTypeLabels.java` |


## Server presenters (`csp-attention-framework-service`)

No candidates.


## Server presenters (`customer-java`)

3 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | UniversalMessageHandler.java | swap, ticket | `customer-java/src/main/java/com/wiom/service/handler/UniversalMessageHandler.java` |


## Server presenters (`message-orchestrator-service`)

2 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | MessageNotificationDao.java | restore, resolve | `message-orchestrator-service/src/main/java/com/wiom/message_orchestrator/dao/MessageNotificationDao.java` |


Candidates: 406 (left out by --min-hits 2: 121)
