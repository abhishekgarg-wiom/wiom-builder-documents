# Interface candidates

Seeds: pickup, netbox, nbrec, recovery, router pickup, routerpickup, custody, mark lost, lost device, deposit refund, refund order, upi, carry fee, rescue, device return, return request, accept return

Machine output from `scripts/interfaces.py`. Each candidate holds at least one seed. Interface readers open each one; a row in `_maintainer/interfaces/` ends as an action row or "not design-level: <reason>".

## Customer app (`CustomerApp-KOTLIN`)

13 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | AppRemoteConfig | (always listed) | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/AppRemoteConfig.kt` |
| assignment | ExperimentConfig | (always listed) | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/ExperimentConfig.kt` |
| assignment | Experiments | (always listed) | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt` |
| assignment | FeatureFlags | (always listed) | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/config/FeatureFlags.kt` |
| assignment | RemoteConfigManager | (always listed) | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/RemoteConfigManager.kt` |
| assignment | SduiRemoteConfigLoader | (always listed) | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/repository/SduiRemoteConfigLoader.kt` |
| module screen | AutoPayScreen | upi, (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/AutoPayScreen.kt` |
| module screen | BillSummaryScreen | upi, (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/BillSummaryScreen.kt` |
| module screen | ChangePasswordScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ChangePasswordScreen.kt` |
| module screen | ChangePhoneNumberScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ChangePhoneNumberScreen.kt` |
| module screen | ChangePhoneOtpScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ChangePhoneOtpScreen.kt` |
| module screen | ChangeSsidScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ChangeSsidScreen.kt` |
| module screen | CouponBlockedDialog | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponBlockedDialog.kt` |
| module screen | CouponOfferDialog | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponOfferDialog.kt` |
| module screen | CouponsScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponsScreen.kt` |
| module screen | FreeTrialCarouselScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/FreeTrialCarouselScreen.kt` |
| module screen | HelpScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/HelpScreen.kt` |
| module screen | ManageScreen | recovery, (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ManageScreen.kt` |
| module screen | MorningReminderScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/MorningReminderScreen.kt` |
| module screen | MyRewardsScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/MyRewardsScreen.kt` |
| module screen | NightRechargeBottomSheet | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/NightRechargeBottomSheet.kt` |
| module screen | OfferPlansScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/OfferPlansScreen.kt` |
| module screen | PasswordChangedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PasswordChangedScreen.kt` |
| module screen | PaymentHistoryScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PaymentHistoryScreen.kt` |
| module screen | PhoneNumberChangedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PhoneNumberChangedScreen.kt` |
| module screen | PlansScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PlansScreen.kt` |
| module screen | QrCodeScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/QrCodeScreen.kt` |
| module screen | RatingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RatingScreen.kt` |
| module screen | RenewalJuspayPaymentScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalJuspayPaymentScreen.kt` |
| module screen | RenewalPaymentFailedScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentFailedScreen.kt` |
| module screen | RenewalPaymentMethodScreen | upi, (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentMethodScreen.kt` |
| module screen | RenewalPaymentPendingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentPendingScreen.kt` |
| module screen | RenewalPaymentProcessingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentProcessingScreen.kt` |
| module screen | RenewalPaymentSuccessScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalPaymentSuccessScreen.kt` |
| module screen | RenewalQrPaymentScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalQrPaymentScreen.kt` |
| module screen | RenewalQrWhatsAppWaitingScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RenewalQrWhatsAppWaitingScreen.kt` |
| module screen | SsidChangedSuccessScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/SsidChangedSuccessScreen.kt` |
| module screen | StopAutoPayReasonScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/StopAutoPayReasonScreen.kt` |
| module screen | VipMembershipScreen | (same module), (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/VipMembershipScreen.kt` |
| module screen | WhereToSubmitRouterScreen | recovery, (module), (module) | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/WhereToSubmitRouterScreen.kt` |
| screen | RouterPickupSummaryScreen | pickup, recovery, routerpickup, upi | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterPickupSummaryScreen.kt` |
| screen | RouterRecoveryScreen | pickup, recovery, routerpickup, upi | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterRecoveryScreen.kt` |
| screen | RouterRecoveryUpiScreen | recovery, upi | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterRecoveryUpiScreen.kt` |


## CSP app (`wiom-csp-app`)

25 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | CallLogFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/calllog/CallLogFeatureFlag.kt` |
| assignment | ExitFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlag.kt` |
| assignment | ExitFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlagModule.kt` |
| assignment | IvrFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | netbox | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlagModule.kt` |
| label file | netbox_labels_v1.2_hi_en.json | pickup, netbox, recovery, custody, deposit refund, upi … | `wiom-csp-app/app/src/main/assets/netbox_labels_v1.2_hi_en.json` |
| label file | assurance_strip_labels_v1.0_hi_en.json | pickup, netbox, recovery, upi, carry fee, return request | `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json` |
| label file | home_labels_hi_en.json | pickup, netbox, nbrec, recovery, custody, device return | `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json` |
| label file | wallet_labels_v1.2_hi_en.json | pickup, netbox, recovery, router pickup, upi, carry fee | `wiom-csp-app/app/src/main/assets/wallet_labels_v1.2_hi_en.json` |
| label file | netbox_recovery_labels_hi_en.json | pickup, netbox, nbrec, recovery, rescue | `wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json` |
| label file | custody_labels_hi_en.json | pickup, netbox, recovery, custody | `wiom-csp-app/app/src/main/assets/custody_labels_hi_en.json` |
| label file | netbox_labels_v1.2_hi_en.json | pickup, netbox, recovery, carry fee | `wiom-csp-app/docs/features/netbox-module/netbox_labels_v1.2_hi_en.json` |
| label file | pickup_labels_v1.0_hi_en.json | pickup, netbox, router pickup, upi | `wiom-csp-app/app/src/main/assets/pickup_labels_v1.0_hi_en.json` |
| label file | home_labels_hi_en.json | pickup, netbox | `wiom-csp-app/docs/features/home-shell/home_labels_hi_en.json` |
| label file | netbox_swap_labels_hi_en.json | netbox, recovery | `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json` |
| module screen | AddBankFlowScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/AddBankFlowScreen.kt` |
| module screen | BankAccountScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/BankAccountScreen.kt` |
| module screen | BannerData | (same module), (module), (module) | `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/BannerData.kt` |
| module screen | BannerSheets | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/BannerSheets.kt` |
| module screen | BannerTasksScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/BannerTasksScreen.kt` |
| module screen | BatchSelectScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/BatchSelectScreen.kt` |
| module screen | BonusGatesSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/BonusGatesSheet.kt` |
| module screen | BookingCancelConfirmSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/BookingCancelConfirmSheet.kt` |
| module screen | CiDetailScreen | recovery, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/CiDetailScreen.kt` |
| module screen | CohortListScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/CohortListScreen.kt` |
| module screen | ConditionReportScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/ConditionReportScreen.kt` |
| module screen | ConnectionsDrilldown | pickup, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ConnectionsDrilldown.kt` |
| module screen | CoverageAssistSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/CoverageAssistSheet.kt` |
| module screen | CustomerCancelledConfirmSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/CustomerCancelledConfirmSheet.kt` |
| module screen | CustomerUnreachableConfirmSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/CustomerUnreachableConfirmSheet.kt` |
| module screen | DeactivateBankSheet | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DeactivateBankSheet.kt` |
| module screen | DeclineConfirmedScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/DeclineConfirmedScreen.kt` |
| module screen | DeliveryConfirmScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeliveryConfirmScreen.kt` |
| module screen | DeliveryConfirmedScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeliveryConfirmedScreen.kt` |
| module screen | DepositHistoryScreen | netbox, (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DepositHistoryScreen.kt` |
| module screen | DepositTxnDetailScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DepositTxnDetailScreen.kt` |
| module screen | DepreciationRatesSheet | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/DepreciationRatesSheet.kt` |
| module screen | DevicePickerSheet | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/DevicePickerSheet.kt` |
| module screen | DisputeFormScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DisputeFormScreen.kt` |
| module screen | DisputePendingScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DisputePendingScreen.kt` |
| module screen | EscalationNoticeScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/EscalationNoticeScreen.kt` |
| module screen | ExecutorAssignedScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignedScreen.kt` |
| module screen | ExitInitiateScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/ExitInitiateScreen.kt` |
| module screen | ExitReasonSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExitReasonSheet.kt` |
| module screen | ExitStatusScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/ExitStatusScreen.kt` |
| module screen | F1OpportunityCard | netbox, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/F1OpportunityCard.kt` |
| module screen | FpvStatusScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/FpvStatusScreen.kt` |
| module screen | FpvUnderReviewScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/FpvUnderReviewScreen.kt` |
| module screen | HelpScreens | pickup, (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/HelpScreens.kt` |
| module screen | IncidentBlockCard | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/IncidentBlockCard.kt` |
| module screen | InstallStateBanner | rescue, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallStateBanner.kt` |
| module screen | InventoryScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/InventoryScreen.kt` |
| module screen | LedgerExportScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/LedgerExportScreen.kt` |
| module screen | LogoutConfirmDialog | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/LogoutConfirmDialog.kt` |
| module screen | LowBalanceDialog | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/LowBalanceDialog.kt` |
| module screen | ManualEntrySheet | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/ManualEntrySheet.kt` |
| module screen | MissingNetBoxScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/MissingNetBoxScreen.kt` |
| module screen | NetBoxConfirmSheet | netbox, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/NetBoxConfirmSheet.kt` |
| module screen | NetBoxSwapBridgeScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapBridgeScreen.kt` |
| module screen | NetBoxSwapErrorScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapErrorScreen.kt` |
| module screen | NetBoxSwapIntroScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapIntroScreen.kt` |
| module screen | NetBoxSwapNotVerifiedScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapNotVerifiedScreen.kt` |
| module screen | NetBoxSwapPhotoConfirmScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhotoConfirmScreen.kt` |
| module screen | NetBoxSwapPhotoEduScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhotoEduScreen.kt` |
| module screen | NetBoxSwapPhysicalSetupScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhysicalSetupScreen.kt` |
| module screen | NetBoxSwapProcessingScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapProcessingScreen.kt` |
| module screen | NetBoxSwapResumeBanner | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapResumeBanner.kt` |
| module screen | NetBoxSwapScanSuccessScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapScanSuccessScreen.kt` |
| module screen | NetBoxSwapSuccessScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapSuccessScreen.kt` |
| module screen | NetBoxSwapVerifyingScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapVerifyingScreen.kt` |
| module screen | OnboardingSdSuccessScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OnboardingSdSuccessScreen.kt` |
| module screen | OrderDetailScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OrderDetailScreen.kt` |
| module screen | OrderPaymentScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OrderPaymentScreen.kt` |
| module screen | OrderTrackerCard | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/OrderTrackerCard.kt` |
| module screen | OtpScreen | pickup, (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/OtpScreen.kt` |
| module screen | QualityDrilldown | recovery, (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/QualityDrilldown.kt` |
| module screen | RequestNewScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/RequestNewScreen.kt` |
| module screen | RequestNewSheet | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/RequestNewSheet.kt` |
| module screen | RequestSuccessDialog | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/RequestSuccessDialog.kt` |
| module screen | RestoreDebugScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/RestoreDebugScreen.kt` |
| module screen | ReturnFlowScreen | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/ReturnFlowScreen.kt` |
| module screen | RolloutCoverageAssistSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/RolloutCoverageAssistSheet.kt` |
| module screen | RolloutDeclineReasonSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/RolloutDeclineReasonSheet.kt` |
| module screen | SectionCard | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/SectionCard.kt` |
| module screen | SheetAnalyticsViewModel | pickup, (module), (module) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/analytics/SheetAnalyticsViewModel.kt` |
| module screen | SimInfoDebugScreen | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/SimInfoDebugScreen.kt` |
| module screen | SlotProposalSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/SlotProposalSheet.kt` |
| module screen | SuccessScreen | pickup, (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/SuccessScreen.kt` |
| module screen | SwapReasonSheet | netbox, (module), (module) | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/SwapReasonSheet.kt` |
| module screen | TdsDrilldownScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/TdsDrilldownScreen.kt` |
| module screen | TdsHistoryScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/TdsHistoryScreen.kt` |
| module screen | TransferFlowScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/TransferFlowScreen.kt` |
| module screen | UnreachableQualityWarningSheet | (same module), (module), (module) | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/UnreachableQualityWarningSheet.kt` |
| module screen | VerificationPendingScreen | pickup, (module), (module) | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/VerificationPendingScreen.kt` |
| module screen | WalletDebugScreen | netbox, (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletDebugScreen.kt` |
| module screen | WalletLedgerScreen | recovery, (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletLedgerScreen.kt` |
| module screen | WithdrawFlowScreen | (same module), (module), (module) | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WithdrawFlowScreen.kt` |
| screen | NetBoxHomeV2Screen | pickup, netbox, recovery, custody, upi, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxHomeV2Screen.kt` |
| screen | CustodyScanScreen | pickup, netbox, nbrec, recovery, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyScanScreen.kt` |
| screen | DeviceDetailScreen | pickup, netbox, recovery, custody, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt` |
| screen | HomeScreen | pickup, netbox, nbrec, custody, upi | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt` |
| screen | NetBoxDebugScreen | pickup, netbox, recovery, custody, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxDebugScreen.kt` |
| screen | DeductionNoticeScreen | pickup, netbox, recovery, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeductionNoticeScreen.kt` |
| screen | EarningsDrilldown | pickup, netbox, recovery, carry fee | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/EarningsDrilldown.kt` |
| screen | NbrecCameraScreen | pickup, netbox, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecCameraScreen.kt` |
| screen | NbrecDrilldownContent | pickup, netbox, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecDrilldownContent.kt` |
| screen | NbrecOcrScanScreen | pickup, netbox, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt` |
| screen | NetBoxHomeScreen | netbox, custody, carry fee, accept return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxHomeScreen.kt` |
| screen | NetBoxStateBanner | pickup, netbox, recovery, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxStateBanner.kt` |
| screen | TaskDrilldownScreen | pickup, netbox, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt` |
| screen | ArchiveScreen | pickup, nbrec, upi | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/ArchiveScreen.kt` |
| screen | AssuranceDebugScreen | pickup, recovery, carry fee | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/AssuranceDebugScreen.kt` |
| screen | BatchBlockCard | pickup, netbox, nbrec | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/BatchBlockCard.kt` |
| screen | CtPageName | pickup, netbox, custody | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/notifications/CtPageName.kt` |
| screen | DeductionBreakdownScreen | pickup, netbox, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeductionBreakdownScreen.kt` |
| screen | DepositDetailScreen | netbox, custody, upi | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DepositDetailScreen.kt` |
| screen | DrilldownData | pickup, recovery, carry fee | `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/DrilldownData.kt` |
| screen | HomeDebugScreen | pickup, netbox, nbrec | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/HomeDebugScreen.kt` |
| screen | LossFeedScreen | netbox, recovery, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/LossFeedScreen.kt` |
| screen | NbrecGroupCard | pickup, netbox, nbrec | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/NbrecGroupCard.kt` |
| screen | NbrecListScreen | pickup, netbox, nbrec | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/NbrecListScreen.kt` |
| screen | NbrecManualPhotoPrimerScreen | netbox, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecManualPhotoPrimerScreen.kt` |
| screen | NbrecReviewScreen | netbox, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecReviewScreen.kt` |
| screen | PickupDrilldownContent | pickup, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt` |
| screen | PickupExecutorSheet | pickup, netbox, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/PickupExecutorSheet.kt` |
| screen | RecoveryListScreen | netbox, nbrec, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/RecoveryListScreen.kt` |
| screen | ReportUnableSheet | netbox, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/ReportUnableSheet.kt` |
| screen | RouteScreenMapper | pickup, netbox, nbrec | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/analytics/RouteScreenMapper.kt` |
| screen | SettlementDetailScreen | netbox, recovery, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/SettlementDetailScreen.kt` |
| screen | TicketScreen | pickup, netbox, upi | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/TicketScreen.kt` |
| screen | AcceptReturnScreen | pickup, netbox | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/AcceptReturnScreen.kt` |
| screen | AddFundsFlowScreen | netbox, upi | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/AddFundsFlowScreen.kt` |
| screen | AgentVisitSheet | netbox, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/AgentVisitSheet.kt` |
| screen | CarryFeeDetailScreen | netbox, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/CarryFeeDetailScreen.kt` |
| screen | ConditionScreen | pickup, netbox | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/ConditionScreen.kt` |
| screen | CustodyConfirmSheet | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyConfirmSheet.kt` |
| screen | CustodyHostScreen | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyHostScreen.kt` |
| screen | CustodyOutcomeScreen | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyOutcomeScreen.kt` |
| screen | CustodySuccessScreen | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodySuccessScreen.kt` |
| screen | DeductionDetailsCard | netbox, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/DeductionDetailsCard.kt` |
| screen | ExecutorAssignmentSheet | pickup, nbrec | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignmentSheet.kt` |
| screen | ExitSettlementScreen | netbox, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/ExitSettlementScreen.kt` |
| screen | ExposureDrilldown | netbox, upi | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ExposureDrilldown.kt` |
| screen | GrowthIntentScreen | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/GrowthIntentScreen.kt` |
| screen | InstallDrilldownContent | netbox, rescue | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallDrilldownContent.kt` |
| screen | MarkLostConfirmSheet | netbox, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/MarkLostConfirmSheet.kt` |
| screen | NetBoxBottomSheet | netbox, accept return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/NetBoxBottomSheet.kt` |
| screen | NetBoxSwapCameraScreen | pickup, netbox | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapCameraScreen.kt` |
| screen | NetBoxSwapFailedScreen | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapFailedScreen.kt` |
| screen | NetBoxSwapHostScreen | pickup, netbox | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapHostScreen.kt` |
| screen | OnboardingSdPromptScreen | netbox, upi | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OnboardingSdPromptScreen.kt` |
| screen | PickupCohortScreen | pickup, netbox | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/PickupCohortScreen.kt` |
| screen | RecoverySuccessScreen | netbox, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/RecoverySuccessScreen.kt` |
| screen | ScannerScreen | pickup, netbox | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/ScannerScreen.kt` |
| screen | SdProfileScreen | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/SdProfileScreen.kt` |
| screen | SdTopUpScreen | netbox, upi | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/SdTopUpScreen.kt` |
| screen | TaskCard | pickup, netbox | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt` |
| screen | WalletHomeScreen | netbox, custody | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletHomeScreen.kt` |


## Technician App (`Technician-App`)

21 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/ivr/IvrFeatureFlag.kt` |
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | netbox | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlagModule.kt` |
| label file | wallet_labels_v1.2_hi_en.json | netbox, recovery, upi, carry fee, device return | `Technician-App/app/src/main/assets/wallet_labels_v1.2_hi_en.json` |
| label file | netbox_labels_v1.2_hi_en.json | pickup, netbox, recovery, carry fee | `Technician-App/app/src/main/assets/netbox_labels_v1.2_hi_en.json` |
| label file | netbox_recovery_labels_hi_en.json | pickup, netbox, nbrec, recovery | `Technician-App/app/src/main/assets/netbox_recovery_labels_hi_en.json` |
| label file | home_labels_hi_en.json | pickup, netbox, recovery | `Technician-App/app/src/main/assets/home_labels_hi_en.json` |
| label file | pickup_labels_v1.0_hi_en.json | pickup, netbox, router pickup | `Technician-App/app/src/main/assets/pickup_labels_v1.0_hi_en.json` |
| label file | netbox_swap_labels_hi_en.json | netbox, recovery | `Technician-App/app/src/main/assets/netbox_swap_labels_hi_en.json` |
| label file | technician_labels_hi_en.json | pickup, netbox | `Technician-App/app/src/main/assets/technician_labels_hi_en.json` |
| module screen | DevicePickerSheet | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/DevicePickerSheet.kt` |
| module screen | DrilldownSection | (same module), (module), (module) | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/DrilldownSection.kt` |
| module screen | DrilldownTopBar | (same module), (module), (module) | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/DrilldownTopBar.kt` |
| module screen | ManualEntrySheet | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/ManualEntrySheet.kt` |
| module screen | NetBoxSwapBridgeScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapBridgeScreen.kt` |
| module screen | NetBoxSwapCameraScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapCameraScreen.kt` |
| module screen | NetBoxSwapErrorScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapErrorScreen.kt` |
| module screen | NetBoxSwapHostScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapHostScreen.kt` |
| module screen | NetBoxSwapIntroScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapIntroScreen.kt` |
| module screen | NetBoxSwapNotVerifiedScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapNotVerifiedScreen.kt` |
| module screen | NetBoxSwapPhotoConfirmScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhotoConfirmScreen.kt` |
| module screen | NetBoxSwapPhotoEduScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhotoEduScreen.kt` |
| module screen | NetBoxSwapPhysicalSetupScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhysicalSetupScreen.kt` |
| module screen | NetBoxSwapProcessingScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapProcessingScreen.kt` |
| module screen | NetBoxSwapResumeBanner | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapResumeBanner.kt` |
| module screen | NetBoxSwapScanSuccessScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapScanSuccessScreen.kt` |
| module screen | NetBoxSwapSuccessScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapSuccessScreen.kt` |
| module screen | NetBoxSwapVerifyingScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapVerifyingScreen.kt` |
| module screen | StateBanner | (same module), (module), (module) | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/StateBanner.kt` |
| module screen | SwapReasonSheet | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/SwapReasonSheet.kt` |
| module screen | SwapSummaryCard | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/SwapSummaryCard.kt` |
| module screen | SwapTerminalScreen | netbox, (module), (module) | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/SwapTerminalScreen.kt` |
| screen | NetboxDrilldownScreen | pickup, netbox, nbrec, recovery | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt` |
| screen | NetboxDrilldownViewModel | pickup, netbox, nbrec, recovery | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownViewModel.kt` |
| screen | NetboxDrilldownRepository | pickup, netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownRepository.kt` |
| screen | RouteScreenMapper | netbox, nbrec, upi | `Technician-App/app/src/main/java/com/wiom/technician/analytics/RouteScreenMapper.kt` |
| screen | CtPageName | pickup, netbox | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/notifications/CtPageName.kt` |
| screen | LotterySunsetScreen | pickup, netbox | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/LotterySunsetScreen.kt` |
| screen | NbrecManualPhotoPrimerScreen | netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NbrecManualPhotoPrimerScreen.kt` |
| screen | NbrecOcrScanScreen | netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NbrecOcrScanScreen.kt` |
| screen | NetBoxSwapFailedScreen | netbox, custody | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapFailedScreen.kt` |
| screen | NetBoxSwapScannerScreen | netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapScannerScreen.kt` |
| screen | NetboxCameraScreen | netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxCameraScreen.kt` |
| screen | NetboxReviewScreen | netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxReviewScreen.kt` |


## Wiom Hub (`wiom-hub`)

29 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_EVALUATE_TICKET, | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:836` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_CHANGE_STATUS, | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:800` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_CHANGE_STATUS, | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:835` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_CONFIRM, | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:837` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_LIST, | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:799` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_LIST, | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:834` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_RESULT | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:838` |
| menu entry | key: "csp-netbox-pickup-tickets", | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:829` |
| menu entry | path: RoutesConstant.CSP_ASSET_NETBOX_PICKUP_TICKETS, | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:831` |
| menu entry | text: "Netbox Pickup Tickets", | pickup, netbox | `wiom-hub/src/constants/Menus.tsx:828` |
| page or component | NetBoxReturnRequests.tsx | pickup, netbox, recovery, routerpickup, upi, return request | `wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx` |
| page or component | MarkLostDialog.tsx | netbox, recovery, custody, mark lost | `wiom-hub/src/containers/csp-asset/asset-ledger/MarkLostDialog.tsx` |
| page or component | NetboxPickupTickets.tsx | pickup, netbox, recovery, router pickup | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTickets.tsx` |
| page or component | RaiseBlockedPickupDialog.tsx | pickup, netbox, recovery, custody | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/RaiseBlockedPickupDialog.tsx` |
| page or component | appPermissions.ts | pickup, netbox, custody, upi | `wiom-hub/src/constants/appPermissions.ts` |
| page or component | helper.ts | pickup, netbox, recovery, custody | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/helper.ts` |
| page or component | Menus.tsx | pickup, netbox, upi | `wiom-hub/src/constants/Menus.tsx` |
| page or component | NetboxPickupTicketDetail.tsx | pickup, netbox, router pickup | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx` |
| page or component | helper.ts | netbox, recovery, custody | `wiom-hub/src/containers/csp-asset/asset-ledger/helper.ts` |
| page or component | AssetLedger.tsx | netbox, custody | `wiom-hub/src/containers/csp-asset/asset-ledger/AssetLedger.tsx` |
| page or component | CustomerDetails.tsx | netbox, return request | `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerDetails.tsx` |
| page or component | ExternalModuleRoutes.tsx | pickup, netbox | `wiom-hub/src/routes/ExternalModuleRoutes.tsx` |
| page or component | NetboxPickupTicketsFilters.tsx | pickup, netbox | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTicketsFilters.tsx` |
| page or component | NetboxPickupTicketsTable.tsx | pickup, netbox | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTicketsTable.tsx` |
| page or component | PickupTicketsTable.tsx | pickup, netbox | `wiom-hub/src/containers/pickup-tickets/PickupTicketsTable.tsx` |
| page or component | helper.ts | netbox, recovery | `wiom-hub/src/containers/enforcement/helper.ts` |
| page or component | routes.ts | pickup, netbox | `wiom-hub/src/constants/routes.ts` |


## Server presenters (`csp-os-yaml/services/csp-gateway-service`)

3 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | CustodyLabelKeys.java | pickup, netbox, recovery, custody | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/CustodyLabelKeys.java` |
| presenter | HomeFeedService.java | pickup, netbox, nbrec, upi | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java` |
| presenter | CapacityOfferLabels.java | netbox, custody, upi | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/CapacityOfferLabels.java` |
| presenter | TasQueueCardUpstream.java | pickup, netbox, nbrec | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/upstream/TasQueueCardUpstream.java` |
| presenter | TaskCardResponse.java | pickup, netbox, nbrec | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/TaskCardResponse.java` |
| presenter | WalletLabelKeyTranslator.java | pickup, netbox, recovery | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/wallet/service/WalletLabelKeyTranslator.java` |
| presenter | CustodyLossRateCardUpstreamResponse.java | netbox, custody | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/dto/upstream/CustodyLossRateCardUpstreamResponse.java` |
| presenter | NetboxTimelineLabels.java | netbox, custody | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxTimelineLabels.java` |
| presenter | TaskFamilyLabels.java | pickup, netbox | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/TaskFamilyLabels.java` |


## Server presenters (`csp-attention-framework-service`)

No candidates.


## Server presenters (`customer-java`)

2 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

No candidates.


## Server presenters (`message-orchestrator-service`)

No candidates.


Candidates: 283 (left out by --min-hits 2: 93)
