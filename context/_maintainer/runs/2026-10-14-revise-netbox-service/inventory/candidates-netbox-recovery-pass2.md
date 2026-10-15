# Interface candidates

Seeds: router, netbox, pickup, nbrec, recovery, custody, refund, upi, return, self drop, selfdrop, carry fee, rescue, mark lost

Machine output from `scripts/interfaces.py`. Each candidate holds at least one seed. Interface readers open each one; a row in `_maintainer/interfaces/` ends as an action row or "not design-level: <reason>".

## Customer app (`CustomerApp-KOTLIN`)

47 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | RemoteConfigManager | refund, return | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/RemoteConfigManager.kt` |
| assignment | AppRemoteConfig | refund | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/AppRemoteConfig.kt` |
| assignment | ExperimentConfig | return | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/ExperimentConfig.kt` |
| assignment | Experiments | return | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt` |
| assignment | FeatureFlags | return | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/config/FeatureFlags.kt` |
| assignment | SduiRemoteConfigLoader | return | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/repository/SduiRemoteConfigLoader.kt` |
| screen | RouterRecoveryScreen | router, pickup, recovery, refund, upi, return … | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterRecoveryScreen.kt` |
| screen | RouterPickupSummaryScreen | router, pickup, recovery, refund, upi, return | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterPickupSummaryScreen.kt` |
| screen | ManageScreen | router, recovery, refund, return | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ManageScreen.kt` |
| screen | RouterRecoveryUpiScreen | router, recovery, upi, selfdrop | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterRecoveryUpiScreen.kt` |
| screen | ChatScreen | netbox, refund, return | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt` |
| screen | PayAtInstallCheckoutScreen | refund, upi, return | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PayAtInstallCheckoutScreen.kt` |
| screen | AutoPayScreen | upi, return | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/AutoPayScreen.kt` |
| screen | BookingCostScreen | netbox, refund | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/netboxintro/BookingCostScreen.kt` |
| screen | FirstRechargeSummaryScreen | refund, return | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargeSummaryScreen.kt` |
| screen | NetBoxExplainerScreen | router, netbox | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/netboxintro/NetBoxExplainerScreen.kt` |
| screen | PaymentMethodScreen | upi, return | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentMethodScreen.kt` |
| screen | PaymentProcessingScreen | upi, return | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentProcessingScreen.kt` |
| screen | RechargeSliderScreen | netbox, return | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/netboxintro/RechargeSliderScreen.kt` |
| screen | SecurityDepositQrPaymentScreen | upi, return | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositQrPaymentScreen.kt` |
| screen | SecurityDepositSummaryScreen | netbox, refund | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositSummaryScreen.kt` |
| screen | WhereToSubmitRouterScreen | router, recovery | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/WhereToSubmitRouterScreen.kt` |


## CSP app (`wiom-csp-app`)

82 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | CallLogFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/calllog/CallLogFeatureFlag.kt` |
| assignment | ExitFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlag.kt` |
| assignment | ExitFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlagModule.kt` |
| assignment | IvrFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | netbox | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlagModule.kt` |
| label file | netbox_labels_v1.2_hi_en.json | router, netbox, pickup, recovery, custody, refund … | `wiom-csp-app/app/src/main/assets/netbox_labels_v1.2_hi_en.json` |
| label file | assurance_strip_labels_v1.0_hi_en.json | router, netbox, pickup, recovery, refund, upi … | `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json` |
| label file | wallet_labels_v1.2_hi_en.json | router, netbox, pickup, recovery, refund, upi … | `wiom-csp-app/app/src/main/assets/wallet_labels_v1.2_hi_en.json` |
| label file | home_labels_hi_en.json | netbox, pickup, nbrec, recovery, custody, return | `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json` |
| label file | netbox_recovery_labels_hi_en.json | netbox, pickup, nbrec, recovery, return, rescue | `wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json` |
| label file | pickup_labels_v1.0_hi_en.json | router, netbox, pickup, refund, upi, return | `wiom-csp-app/app/src/main/assets/pickup_labels_v1.0_hi_en.json` |
| label file | custody_labels_hi_en.json | netbox, pickup, recovery, custody, return | `wiom-csp-app/app/src/main/assets/custody_labels_hi_en.json` |
| label file | netbox_labels_v1.2_hi_en.json | netbox, pickup, recovery, return, carry fee | `wiom-csp-app/docs/features/netbox-module/netbox_labels_v1.2_hi_en.json` |
| label file | home_labels_hi_en.json | netbox, pickup, return | `wiom-csp-app/docs/features/home-shell/home_labels_hi_en.json` |
| label file | netbox_swap_labels_hi_en.json | netbox, recovery, return | `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json` |
| label file | install_labels_v1.4_hi_en.json | router, netbox | `wiom-csp-app/app/src/main/assets/install_labels_v1.4_hi_en.json` |
| label file | restore_labels_v1.0_hi_en.json | router, netbox | `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json` |
| screen | DeviceDetailScreen | router, netbox, pickup, recovery, custody, refund … | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt` |
| screen | HomeScreen | router, netbox, pickup, nbrec, custody, upi … | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt` |
| screen | NetBoxHomeV2Screen | netbox, pickup, recovery, custody, upi, return … | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxHomeV2Screen.kt` |
| screen | CustodyScanScreen | netbox, pickup, nbrec, recovery, custody, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyScanScreen.kt` |
| screen | DeductionNoticeScreen | router, netbox, pickup, recovery, return, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeductionNoticeScreen.kt` |
| screen | NbrecDrilldownContent | router, netbox, pickup, nbrec, recovery, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecDrilldownContent.kt` |
| screen | NbrecOcrScanScreen | router, netbox, pickup, nbrec, recovery, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt` |
| screen | NetBoxDebugScreen | netbox, pickup, recovery, custody, return, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxDebugScreen.kt` |
| screen | NetBoxStateBanner | router, netbox, pickup, recovery, return, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxStateBanner.kt` |
| screen | BatchBlockCard | router, netbox, pickup, nbrec, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/BatchBlockCard.kt` |
| screen | EarningsDrilldown | netbox, pickup, recovery, return, carry fee | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/EarningsDrilldown.kt` |
| screen | HomeDebugScreen | router, netbox, pickup, nbrec, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/HomeDebugScreen.kt` |
| screen | NbrecCameraScreen | netbox, pickup, nbrec, recovery, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecCameraScreen.kt` |
| screen | PickupDrilldownContent | router, pickup, nbrec, recovery, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt` |
| screen | TaskDrilldownScreen | netbox, pickup, nbrec, recovery, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt` |
| screen | AssuranceDebugScreen | pickup, recovery, return, carry fee | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/AssuranceDebugScreen.kt` |
| screen | DeductionBreakdownScreen | netbox, pickup, recovery, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeductionBreakdownScreen.kt` |
| screen | DepositDetailScreen | netbox, custody, upi, return | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DepositDetailScreen.kt` |
| screen | DrilldownData | pickup, recovery, return, carry fee | `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/DrilldownData.kt` |
| screen | ExposureDrilldown | router, netbox, upi, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ExposureDrilldown.kt` |
| screen | GrowthIntentScreen | router, netbox, custody, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/GrowthIntentScreen.kt` |
| screen | NbrecGroupCard | router, netbox, pickup, nbrec | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/NbrecGroupCard.kt` |
| screen | NbrecListScreen | netbox, pickup, nbrec, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/NbrecListScreen.kt` |
| screen | NetBoxHomeScreen | netbox, custody, return, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxHomeScreen.kt` |
| screen | ReportUnableSheet | netbox, nbrec, recovery, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/ReportUnableSheet.kt` |
| screen | RouteScreenMapper | netbox, pickup, nbrec, return | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/analytics/RouteScreenMapper.kt` |
| screen | ScannerScreen | router, netbox, pickup, return | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/ScannerScreen.kt` |
| screen | TaskCard | router, netbox, pickup, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt` |
| screen | TicketScreen | netbox, pickup, upi, return | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/TicketScreen.kt` |
| screen | WalletHomeScreen | router, netbox, custody, return | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletHomeScreen.kt` |
| screen | AcceptReturnScreen | netbox, pickup, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/AcceptReturnScreen.kt` |
| screen | AddFundsFlowScreen | netbox, upi, return | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/AddFundsFlowScreen.kt` |
| screen | AgentVisitSheet | netbox, recovery, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/AgentVisitSheet.kt` |
| screen | ArchiveScreen | pickup, nbrec, upi | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/ArchiveScreen.kt` |
| screen | BatchSelectScreen | router, netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/BatchSelectScreen.kt` |
| screen | CtPageName | netbox, pickup, custody | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/notifications/CtPageName.kt` |
| screen | CustodyOutcomeScreen | netbox, custody, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyOutcomeScreen.kt` |
| screen | DeductionDetailsCard | netbox, recovery, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/DeductionDetailsCard.kt` |
| screen | DeliveryConfirmScreen | router, netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeliveryConfirmScreen.kt` |
| screen | ExecutorAssignmentSheet | pickup, nbrec, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignmentSheet.kt` |
| screen | ExitSettlementScreen | netbox, recovery, refund | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/ExitSettlementScreen.kt` |
| screen | FinalStepScreens | router, recovery, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/FinalStepScreens.kt` |
| screen | InstallDrilldownContent | netbox, return, rescue | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallDrilldownContent.kt` |
| screen | IspFormScreen | router, netbox, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/IspFormScreen.kt` |
| screen | LossFeedScreen | netbox, recovery, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/LossFeedScreen.kt` |
| screen | MarkLostConfirmSheet | netbox, recovery, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/MarkLostConfirmSheet.kt` |
| screen | NbrecManualPhotoPrimerScreen | netbox, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecManualPhotoPrimerScreen.kt` |
| screen | NbrecReviewScreen | netbox, nbrec, recovery | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecReviewScreen.kt` |
| screen | NetBoxSwapHostScreen | netbox, pickup, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapHostScreen.kt` |
| screen | PickupExecutorSheet | netbox, pickup, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/PickupExecutorSheet.kt` |
| screen | RecoveryListScreen | netbox, nbrec, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/RecoveryListScreen.kt` |
| screen | SdProfileScreen | netbox, custody, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/SdProfileScreen.kt` |
| screen | SettlementDetailScreen | netbox, recovery, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/SettlementDetailScreen.kt` |
| screen | WebViewConfiguringContent | router, recovery, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/WebViewConfiguringContent.kt` |
| screen | AadhaarCaptureScreen | netbox, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/AadhaarCaptureScreen.kt` |
| screen | CarryFeeDetailScreen | netbox, carry fee | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/CarryFeeDetailScreen.kt` |
| screen | ConditionScreen | netbox, pickup | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/ConditionScreen.kt` |
| screen | ConnectionsDrilldown | pickup, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ConnectionsDrilldown.kt` |
| screen | CustodyConfirmSheet | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyConfirmSheet.kt` |
| screen | CustodyHostScreen | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyHostScreen.kt` |
| screen | CustodySuccessScreen | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodySuccessScreen.kt` |
| screen | DepositHistoryScreen | netbox, return | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DepositHistoryScreen.kt` |
| screen | DevicePhotoScreens | netbox, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/DevicePhotoScreens.kt` |
| screen | ImpactedConnectionsSheet | netbox, return | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/ImpactedConnectionsSheet.kt` |
| screen | InstallStateBanner | return, rescue | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallStateBanner.kt` |
| screen | InstallationCreditDialog | netbox, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/InstallationCreditDialog.kt` |
| screen | InstallationScreen | netbox, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/navigation/InstallationScreen.kt` |
| screen | InventoryScreen | netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/InventoryScreen.kt` |
| screen | LedgerExportScreen | router, return | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/LedgerExportScreen.kt` |
| screen | NetBoxBottomSheet | netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/NetBoxBottomSheet.kt` |
| screen | NetBoxConfirmSheet | router, netbox | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/NetBoxConfirmSheet.kt` |
| screen | NetBoxDeclineAssistSheet | router, netbox | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/booking/NetBoxDeclineAssistSheet.kt` |
| screen | NetBoxSwapBridgeScreen | router, netbox | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapBridgeScreen.kt` |
| screen | NetBoxSwapCameraScreen | netbox, pickup | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapCameraScreen.kt` |
| screen | NetBoxSwapErrorScreen | netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapErrorScreen.kt` |
| screen | NetBoxSwapFailedScreen | netbox, custody | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapFailedScreen.kt` |
| screen | NetBoxSwapIntroScreen | router, netbox | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapIntroScreen.kt` |
| screen | NetBoxSwapNotVerifiedScreen | netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapNotVerifiedScreen.kt` |
| screen | NetBoxSwapPhotoConfirmScreen | router, netbox | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhotoConfirmScreen.kt` |
| screen | NetBoxSwapPhotoEduScreen | router, netbox | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhotoEduScreen.kt` |
| screen | NetBoxSwapSuccessScreen | netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapSuccessScreen.kt` |
| screen | OnboardingSdPromptScreen | netbox, upi | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OnboardingSdPromptScreen.kt` |
| screen | OrderDetailScreen | netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/OrderDetailScreen.kt` |
| screen | OtpScreen | pickup, refund | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/OtpScreen.kt` |
| screen | PaygAcceptanceScreen | netbox, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PaygAcceptanceScreen.kt` |
| screen | PaymentChecklistScreen | netbox, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PaymentChecklistScreen.kt` |
| screen | PhotoCaptureScreen | netbox, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PhotoCaptureScreen.kt` |
| screen | PickupCohortScreen | netbox, pickup | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/PickupCohortScreen.kt` |
| screen | PowerUpTimerScreen | netbox, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PowerUpTimerScreen.kt` |
| screen | PreflightDialogs | router, return | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/PreflightDialogs.kt` |
| screen | ProofCameraScreen | nbrec, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/capture/ProofCameraScreen.kt` |
| screen | QualityDrilldown | recovery, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/QualityDrilldown.kt` |
| screen | RechargeAutomationInProgressScreen | router, return | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationInProgressScreen.kt` |
| screen | RecoverySuccessScreen | netbox, recovery | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/RecoverySuccessScreen.kt` |
| screen | RestoreDrilldownContent | netbox, return | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt` |
| screen | ReturnFlowScreen | netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/ReturnFlowScreen.kt` |
| screen | SdTopUpScreen | netbox, upi | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/SdTopUpScreen.kt` |
| screen | SwapReasonSheet | netbox, return | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/SwapReasonSheet.kt` |
| screen | VerificationPendingScreen | pickup, return | `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/screens/VerificationPendingScreen.kt` |
| screen | WalletDebugScreen | netbox, return | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletDebugScreen.kt` |
| screen | WalletLedgerScreen | recovery, return | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletLedgerScreen.kt` |


## Technician App (`Technician-App`)

35 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/ivr/IvrFeatureFlag.kt` |
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | netbox | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlagModule.kt` |
| label file | wallet_labels_v1.2_hi_en.json | netbox, recovery, refund, upi, return, carry fee | `Technician-App/app/src/main/assets/wallet_labels_v1.2_hi_en.json` |
| label file | netbox_labels_v1.2_hi_en.json | netbox, pickup, recovery, return, carry fee | `Technician-App/app/src/main/assets/netbox_labels_v1.2_hi_en.json` |
| label file | home_labels_hi_en.json | netbox, pickup, recovery, return | `Technician-App/app/src/main/assets/home_labels_hi_en.json` |
| label file | netbox_recovery_labels_hi_en.json | netbox, pickup, nbrec, recovery | `Technician-App/app/src/main/assets/netbox_recovery_labels_hi_en.json` |
| label file | netbox_swap_labels_hi_en.json | netbox, recovery, return | `Technician-App/app/src/main/assets/netbox_swap_labels_hi_en.json` |
| label file | pickup_labels_v1.0_hi_en.json | router, netbox, pickup | `Technician-App/app/src/main/assets/pickup_labels_v1.0_hi_en.json` |
| label file | install_labels_v1.4_hi_en.json | router, netbox | `Technician-App/app/src/main/assets/install_labels_v1.4_hi_en.json` |
| label file | restore_labels_v1.0_hi_en.json | router, netbox | `Technician-App/app/src/main/assets/restore_labels_v1.0_hi_en.json` |
| label file | technician_labels_hi_en.json | netbox, pickup | `Technician-App/app/src/main/assets/technician_labels_hi_en.json` |
| screen | NetboxDrilldownScreen | router, netbox, pickup, nbrec, recovery, return | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt` |
| screen | NetboxDrilldownViewModel | netbox, pickup, nbrec, recovery, return | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownViewModel.kt` |
| screen | NetboxDrilldownRepository | netbox, pickup, nbrec, return | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownRepository.kt` |
| screen | RouteScreenMapper | netbox, nbrec, upi, return | `Technician-App/app/src/main/java/com/wiom/technician/analytics/RouteScreenMapper.kt` |
| screen | FinalStepScreens | router, recovery, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/FinalStepScreens.kt` |
| screen | IspFormScreen | router, netbox, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/IspFormScreen.kt` |
| screen | NetboxCameraScreen | netbox, nbrec, return | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxCameraScreen.kt` |
| screen | AadhaarCaptureScreen | netbox, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/AadhaarCaptureScreen.kt` |
| screen | CtPageName | netbox, pickup | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/notifications/CtPageName.kt` |
| screen | DebugScreen | netbox, return | `Technician-App/app/src/main/java/com/wiom/technician/debug/DebugScreen.kt` |
| screen | DevicePhotoScreens | netbox, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/DevicePhotoScreens.kt` |
| screen | InstallationScreen | netbox, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/navigation/InstallationScreen.kt` |
| screen | LotterySunsetScreen | netbox, pickup | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/LotterySunsetScreen.kt` |
| screen | NbrecManualPhotoPrimerScreen | netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NbrecManualPhotoPrimerScreen.kt` |
| screen | NbrecOcrScanScreen | netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NbrecOcrScanScreen.kt` |
| screen | NetBoxSwapBridgeScreen | router, netbox | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapBridgeScreen.kt` |
| screen | NetBoxSwapErrorScreen | netbox, return | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapErrorScreen.kt` |
| screen | NetBoxSwapFailedScreen | netbox, custody | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapFailedScreen.kt` |
| screen | NetBoxSwapIntroScreen | router, netbox | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapIntroScreen.kt` |
| screen | NetBoxSwapNotVerifiedScreen | netbox, return | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapNotVerifiedScreen.kt` |
| screen | NetBoxSwapPhotoConfirmScreen | router, netbox | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhotoConfirmScreen.kt` |
| screen | NetBoxSwapScannerScreen | netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapScannerScreen.kt` |
| screen | NetBoxSwapSuccessScreen | netbox, return | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapSuccessScreen.kt` |
| screen | NetboxReviewScreen | netbox, nbrec | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxReviewScreen.kt` |
| screen | PaygAcceptanceScreen | netbox, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/PaygAcceptanceScreen.kt` |
| screen | PhotoCaptureScreen | netbox, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/PhotoCaptureScreen.kt` |
| screen | PowerUpTimerScreen | netbox, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/PowerUpTimerScreen.kt` |
| screen | PreflightDialogs | router, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/components/PreflightDialogs.kt` |
| screen | RestoreDrilldownRepository | netbox, return | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownRepository.kt` |
| screen | RestoreDrilldownScreen | netbox, return | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownScreen.kt` |
| screen | UpiSetupScreen | upi, return | `Technician-App/feature/wallet/src/main/java/com/wiom/technician/feature/wallet/UpiSetupScreen.kt` |
| screen | WalletHomeScreen | upi, return | `Technician-App/feature/wallet/src/main/java/com/wiom/technician/feature/wallet/WalletHomeScreen.kt` |
| screen | WebViewConfiguringContent | router, return | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/WebViewConfiguringContent.kt` |


## Wiom Hub (`wiom-hub`)

236 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_EVALUATE_TICKET, | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:836` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_CHANGE_STATUS, | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:800` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_CHANGE_STATUS, | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:835` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_CONFIRM, | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:837` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_LIST, | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:799` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_LIST, | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:834` |
| menu entry | PERMISSIONS.CSP_ASSET_NETBOX_PICKUP_TICKET_RESULT | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:838` |
| menu entry | key: "csp-netbox-pickup-tickets", | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:829` |
| menu entry | path: RoutesConstant.CSP_ASSET_NETBOX_PICKUP_TICKETS, | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:831` |
| menu entry | text: "Netbox Pickup Tickets", | netbox, pickup | `wiom-hub/src/constants/Menus.tsx:828` |
| page or component | NetBoxReturnRequests.tsx | router, netbox, pickup, recovery, refund, upi … | `wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx` |
| page or component | appPermissions.ts | netbox, pickup, custody, refund, upi, return | `wiom-hub/src/constants/appPermissions.ts` |
| page or component | helper.ts | router, netbox, pickup, recovery, custody, return | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/helper.ts` |
| page or component | MarkLostDialog.tsx | netbox, recovery, custody, return, mark lost | `wiom-hub/src/containers/csp-asset/asset-ledger/MarkLostDialog.tsx` |
| page or component | NetboxPickupTickets.tsx | router, netbox, pickup, recovery, return | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTickets.tsx` |
| page or component | RaiseBlockedPickupDialog.tsx | netbox, pickup, recovery, custody, return | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/RaiseBlockedPickupDialog.tsx` |
| page or component | Menus.tsx | netbox, pickup, refund, upi | `wiom-hub/src/constants/Menus.tsx` |
| page or component | NetboxPickupTicketDetail.tsx | router, netbox, pickup, return | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx` |
| page or component | NetboxPickupTicketsFilters.tsx | router, netbox, pickup, return | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTicketsFilters.tsx` |
| page or component | PlanAndBilling.tsx | router, refund, upi, return | `wiom-hub/src/containers/user-search/customer/customer-detail/PlanAndBilling.tsx` |
| page or component | helper.ts | netbox, recovery, custody, return | `wiom-hub/src/containers/csp-asset/asset-ledger/helper.ts` |
| page or component | AssetLedger.tsx | netbox, custody, return | `wiom-hub/src/containers/csp-asset/asset-ledger/AssetLedger.tsx` |
| page or component | AssetLedgerFilterContent.tsx | router, recovery, return | `wiom-hub/src/containers/csp-asset/asset-ledger/AssetLedgerFilterContent.tsx` |
| page or component | BookingSearch.tsx | router, refund, return | `wiom-hub/src/containers/user-search/booking-search/BookingSearch.tsx` |
| page or component | CspPendingTickets.tsx | router, netbox, return | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/CspPendingTickets.tsx` |
| page or component | Customer.tsx | router, refund, return | `wiom-hub/src/containers/user-search/customer/Customer.tsx` |
| page or component | CustomerDetails.tsx | router, netbox, return | `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerDetails.tsx` |
| page or component | EventTypeRegistry.tsx | router, netbox, return | `wiom-hub/src/containers/csp/event-type-registry/EventTypeRegistry.tsx` |
| page or component | ExternalModuleRoutes.tsx | netbox, pickup, refund | `wiom-hub/src/routes/ExternalModuleRoutes.tsx` |
| page or component | NetboxPickupTicketsTable.tsx | netbox, pickup, return | `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTicketsTable.tsx` |
| page or component | PickupTicketDetail.tsx | router, pickup, return | `wiom-hub/src/containers/pickup-tickets/pickup-ticket-detail/PickupTicketDetail.tsx` |
| page or component | PickupTicketsFilters.tsx | router, pickup, return | `wiom-hub/src/containers/pickup-tickets/PickupTicketsFilters.tsx` |
| page or component | PickupTicketsTable.tsx | netbox, pickup, return | `wiom-hub/src/containers/pickup-tickets/PickupTicketsTable.tsx` |
| page or component | RefundRequestDetail.tsx | router, refund, return | `wiom-hub/src/containers/cx-module/refund-requests/RefundRequestDetail.tsx` |
| page or component | RefundRequests.tsx | router, refund, return | `wiom-hub/src/containers/cx-module/refund-requests/RefundRequests.tsx` |
| page or component | UserSearchUsers.tsx | router, upi, return | `wiom-hub/src/containers/user-search/partner/partner-detail/UserSearchUsers.tsx` |
| page or component | UserSearchUsers.tsx | router, upi, return | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/UserSearchUsers.tsx` |
| page or component | customerhelper.ts | netbox, refund, return | `wiom-hub/src/containers/user-search/customer/customerhelper.ts` |
| page or component | env.ts | router, custody, return | `wiom-hub/src/config/env.ts` |
| page or component | helper.ts | router, pickup, return | `wiom-hub/src/containers/pickup-tickets/helper.ts` |
| page or component | routes.ts | netbox, pickup, refund | `wiom-hub/src/constants/routes.ts` |
| page or component | App.tsx | router, return | `wiom-hub/src/App.tsx` |
| page or component | ArchivedCustomer.tsx | router, return | `wiom-hub/src/containers/user-search/customer/ArchivedCustomer.tsx` |
| page or component | AttentionCentre.tsx | router, return | `wiom-hub/src/containers/csp/attention-centre/AttentionCentre.tsx` |
| page or component | BankAndStatement.tsx | router, return | `wiom-hub/src/containers/user-search/partner/partner-detail/BankAndStatement.tsx` |
| page or component | BankAndStatement.tsx | router, return | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/BankAndStatement.tsx` |
| page or component | BdoDetail.tsx | router, return | `wiom-hub/src/containers/bdo/BdoDetail.tsx` |
| page or component | BdoTable.tsx | router, return | `wiom-hub/src/containers/bdo/BdoTable.tsx` |
| page or component | BlogManagementPage.tsx | router, return | `wiom-hub/src/containers/pathshalaBlog/BlogManagementPage.tsx` |
| page or component | BookingDetailContent.tsx | refund, return | `wiom-hub/src/containers/user-search/customer/booking-detail/BookingDetailContent.tsx` |
| page or component | BookingDetails.tsx | router, return | `wiom-hub/src/containers/user-search/customer/booking-detail/BookingDetails.tsx` |
| page or component | BookingFeeConfig.tsx | upi, return | `wiom-hub/src/containers/booking-fee-config/BookingFeeConfig.tsx` |
| page or component | BookingRefundConfig.tsx | refund, return | `wiom-hub/src/containers/booking-refund-config/BookingRefundConfig.tsx` |
| page or component | BookingRefundConfigTable.tsx | refund, return | `wiom-hub/src/containers/booking-refund-config/BookingRefundConfigTable.tsx` |
| page or component | CallDetails.tsx | router, return | `wiom-hub/src/containers/partnerIVR/CallDetails.tsx` |
| page or component | CallDetailsTable.tsx | router, return | `wiom-hub/src/containers/partnerIVR/CallDetailsTable.tsx` |
| page or component | CreateEditRefundConfigDialog.tsx | refund, return | `wiom-hub/src/containers/booking-refund-config/CreateEditRefundConfigDialog.tsx` |
| page or component | CspJanamKundali.tsx | router, return | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/CspJanamKundali.tsx` |
| page or component | CustomerInfo.tsx | router, return | `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerInfo.tsx` |
| page or component | Dashboard.tsx | router, return | `wiom-hub/src/containers/dashboard/Dashboard.tsx` |
| page or component | DeliveryDetails.tsx | pickup, return | `wiom-hub/src/containers/inventory-request/request-detail/DeliveryDetails.tsx` |
| page or component | FilterKeys.ts | pickup, refund | `wiom-hub/src/constants/FilterKeys.ts` |
| page or component | FpvCaseDetailDialog.tsx | recovery, return | `wiom-hub/src/containers/enforcement/FpvCaseDetailDialog.tsx` |
| page or component | GoogleOAuthCallback.tsx | router, return | `wiom-hub/src/containers/auth/GoogleOAuthCallback.tsx` |
| page or component | HeaderUserMenu.tsx | router, return | `wiom-hub/src/components/header-user-menu/HeaderUserMenu.tsx` |
| page or component | ISPRenewalTracking.tsx | router, return | `wiom-hub/src/containers/isp-renewal-tracking/ISPRenewalTracking.tsx` |
| page or component | InstallationJourney.tsx | router, return | `wiom-hub/src/containers/installation-journey/InstallationJourney.tsx` |
| page or component | InstallationJourneyTimeline.tsx | router, return | `wiom-hub/src/containers/installation-journey/InstallationJourneyTimeline.tsx` |
| page or component | InventoryDetailPage.tsx | router, return | `wiom-hub/src/containers/inventory/inventory-detail/InventoryDetailPage.tsx` |
| page or component | InventoryRequest.tsx | router, return | `wiom-hub/src/containers/inventory-request/InventoryRequest.tsx` |
| page or component | InventoryTable.tsx | router, return | `wiom-hub/src/containers/inventory/InventoryTable.tsx` |
| page or component | JanamKundali.tsx | router, return | `wiom-hub/src/containers/partnerIVR/ivr-form/JanamKundali.tsx` |
| page or component | LeadDetails.tsx | router, return | `wiom-hub/src/containers/user-search/customer/lead-detail/LeadDetails.tsx` |
| page or component | LoginPage.tsx | router, return | `wiom-hub/src/containers/login/LoginPage.tsx` |
| page or component | NetworkDiagnostics.tsx | router, return | `wiom-hub/src/containers/user-search/customer/customer-detail/NetworkDiagnostics.tsx` |
| page or component | OrderRequest.tsx | netbox, return | `wiom-hub/src/containers/csp-asset/order-request/OrderRequest.tsx` |
| page or component | OrderRequestTable.tsx | netbox, return | `wiom-hub/src/containers/csp-asset/order-request/OrderRequestTable.tsx` |
| page or component | PMPartnersFilters.tsx | router, return | `wiom-hub/src/containers/partner-management/pm-partners/PMPartnersFilters.tsx` |
| page or component | PageViewTracker.tsx | router, return | `wiom-hub/src/analytics/PageViewTracker.tsx` |
| page or component | PartnerDetailsInfo.tsx | router, return | `wiom-hub/src/containers/user-search/partner/partner-detail/PartnerDetailsInfo.tsx` |
| page or component | PartnerDetailsInfo.tsx | router, return | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/PartnerDetailsInfo.tsx` |
| page or component | PartnerDetailsPTL.tsx | router, return | `wiom-hub/src/containers/partnerIVR/ivr-form/PartnerDetailsPTL.tsx` |
| page or component | PartnerIVR.tsx | router, return | `wiom-hub/src/containers/partnerIVR/ivr-form/PartnerIVR.tsx` |
| page or component | PartnerIVRContent.tsx | router, return | `wiom-hub/src/containers/partnerIVR/ivr-form/PartnerIVRContent.tsx` |
| page or component | PartnerOnboarding.tsx | router, return | `wiom-hub/src/containers/partner-onboarding/PartnerOnboarding.tsx` |
| page or component | PartnerOnboardingForm.tsx | router, return | `wiom-hub/src/containers/partner-onboarding/PartnerOnboardingForm.tsx` |
| page or component | PartnerSearch.tsx | router, return | `wiom-hub/src/containers/bdo/PartnerSearch.tsx` |
| page or component | PartnerWalletUpdate.tsx | router, return | `wiom-hub/src/containers/user-search/partner/partner-detail/PartnerWalletUpdate.tsx` |
| page or component | PartnerWalletUpdate.tsx | router, return | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/PartnerWalletUpdate.tsx` |
| page or component | PartnersList.tsx | router, return | `wiom-hub/src/containers/bdo/PartnersList.tsx` |
| page or component | PartnersMap.tsx | router, return | `wiom-hub/src/containers/bdo/PartnersMap.tsx` |
| page or component | PermissionFilters.tsx | router, return | `wiom-hub/src/containers/userManagement/permissionManagement/PermissionFilters.tsx` |
| page or component | PickupTickets.tsx | pickup, return | `wiom-hub/src/containers/pickup-tickets/PickupTickets.tsx` |
| page or component | PilotDebugging.tsx | router, return | `wiom-hub/src/containers/SecondarySignal/PilotDebugging/PilotDebugging.tsx` |
| page or component | PlanExtension.tsx | refund, return | `wiom-hub/src/containers/SecondarySignal/PlanExtension.tsx` |
| page or component | ProgramRefs.tsx | recovery, return | `wiom-hub/src/containers/finops/csp-payout-book/ProgramRefs.tsx` |
| page or component | RaiseExitRequest.tsx | netbox, return | `wiom-hub/src/containers/customer-exit/RaiseExitRequest.tsx` |
| page or component | RaiseFpvDialog.tsx | recovery, return | `wiom-hub/src/containers/enforcement/RaiseFpvDialog.tsx` |
| page or component | RaiseRefundModal.tsx | refund, return | `wiom-hub/src/containers/cx-module/refund-requests/RaiseRefundModal.tsx` |
| page or component | RefundByTransactionModal.tsx | refund, return | `wiom-hub/src/containers/cx-module/refund-requests/RefundByTransactionModal.tsx` |
| page or component | RefundPreviewDetails.tsx | refund, return | `wiom-hub/src/containers/cx-module/refund-requests/RefundPreviewDetails.tsx` |
| page or component | RefundRequestsFilters.tsx | refund, return | `wiom-hub/src/containers/cx-module/refund-requests/RefundRequestsFilters.tsx` |
| page or component | RefundRequestsTable.tsx | refund, return | `wiom-hub/src/containers/cx-module/refund-requests/RefundRequestsTable.tsx` |
| page or component | RequestDetail.tsx | router, return | `wiom-hub/src/containers/inventory-request/request-detail/RequestDetail.tsx` |
| page or component | RequestFilterContent.tsx | router, return | `wiom-hub/src/containers/inventory-request/request-filter/RequestFilterContent.tsx` |
| page or component | RequestForm.tsx | router, return | `wiom-hub/src/containers/inventory-request/RequestForm.tsx` |
| page or component | RequestTable.tsx | router, return | `wiom-hub/src/containers/inventory-request/RequestTable.tsx` |
| page or component | ResolveFpvDialog.tsx | recovery, return | `wiom-hub/src/containers/enforcement/ResolveFpvDialog.tsx` |
| page or component | ReviewDetail.tsx | router, return | `wiom-hub/src/containers/isp-verification/review-detail/ReviewDetail.tsx` |
| page or component | ReviewQueue.tsx | router, return | `wiom-hub/src/containers/isp-verification/ReviewQueue.tsx` |
| page or component | RoleEditPage.tsx | router, return | `wiom-hub/src/containers/userManagement/roleAndPermission/RoleEditPage.tsx` |
| page or component | RoleListPage.tsx | router, return | `wiom-hub/src/containers/userManagement/roleAndPermission/RoleListPage.tsx` |
| page or component | RouteGuards.tsx | router, return | `wiom-hub/src/routes/RouteGuards.tsx` |
| page or component | SimpleBlogFormPage.tsx | router, return | `wiom-hub/src/containers/pathshalaBlog/SimpleBlogFormPage.tsx` |
| page or component | Timeline.tsx | router, return | `wiom-hub/src/containers/partnerIVR/ivr-form/Timeline.tsx` |
| page or component | UserCreationPage.tsx | router, return | `wiom-hub/src/containers/userManagement/accountCreation/UserCreationPage.tsx` |
| page or component | UserListPage.tsx | router, return | `wiom-hub/src/containers/userManagement/accountCreation/UserListPage.tsx` |
| page or component | UserSearchPartner.tsx | router, return | `wiom-hub/src/containers/user-search/partner/UserSearchPartner.tsx` |
| page or component | UserSearchPartner.tsx | router, return | `wiom-hub/src/containers/user-search-csp/partner/UserSearchPartner.tsx` |
| page or component | UserSearchPartnerDetail.tsx | router, return | `wiom-hub/src/containers/user-search/partner/partner-detail/UserSearchPartnerDetail.tsx` |
| page or component | UserSearchPartnerDetail.tsx | router, return | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/UserSearchPartnerDetail.tsx` |
| page or component | WelcomeCallDisposition.tsx | router, return | `wiom-hub/src/containers/welcome-call-crm/disposition/WelcomeCallDisposition.tsx` |
| page or component | WelcomeCallDispositionForm.tsx | router, return | `wiom-hub/src/containers/welcome-call-crm/disposition/WelcomeCallDispositionForm.tsx` |
| page or component | WelcomeCallTable.tsx | router, return | `wiom-hub/src/containers/welcome-call-crm/WelcomeCallTable.tsx` |
| page or component | helper.ts | router, return | `wiom-hub/src/containers/isp-verification/helper.ts` |
| page or component | helper.ts | netbox, recovery | `wiom-hub/src/containers/enforcement/helper.ts` |
| page or component | helper.ts | refund, return | `wiom-hub/src/containers/cx-module/refund-requests/helper.ts` |
| page or component | invetoryRequestHelper.ts | router, return | `wiom-hub/src/containers/inventory-request/invetoryRequestHelper.ts` |
| page or component | pilotDebuggingHelper.tsx | router, return | `wiom-hub/src/containers/SecondarySignal/PilotDebugging/pilotDebuggingHelper.tsx` |
| page or component | planExtensionHelper.tsx | refund, return | `wiom-hub/src/containers/SecondarySignal/planExtensionHelper.tsx` |


## Server presenters (`csp-os-yaml/services/csp-gateway-service`)

6 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | CustodyLabelKeys.java | netbox, pickup, recovery, custody, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/CustodyLabelKeys.java` |
| presenter | HomeFeedService.java | netbox, pickup, nbrec, upi, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java` |
| presenter | CapacityOfferLabels.java | netbox, custody, upi, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/CapacityOfferLabels.java` |
| presenter | TaskFamilyLabels.java | router, netbox, pickup, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/TaskFamilyLabels.java` |
| presenter | WalletLabelKeyTranslator.java | netbox, pickup, recovery, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/wallet/service/WalletLabelKeyTranslator.java` |
| presenter | CustodyLossRateCardUpstreamResponse.java | netbox, custody, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/dto/upstream/CustodyLossRateCardUpstreamResponse.java` |
| presenter | NetboxTimelineLabels.java | netbox, custody, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxTimelineLabels.java` |
| presenter | TasQueueCardUpstream.java | netbox, pickup, nbrec | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/upstream/TasQueueCardUpstream.java` |
| presenter | TaskCardResponse.java | netbox, pickup, nbrec | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/TaskCardResponse.java` |
| presenter | FpvFeedClient.java | netbox, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/client/FpvFeedClient.java` |
| presenter | HomeFeedController.java | pickup, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/controller/HomeFeedController.java` |
| presenter | IssueTypeLabels.java | netbox, return | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/restore/service/IssueTypeLabels.java` |


## Server presenters (`csp-attention-framework-service`)

No candidates.


## Server presenters (`customer-java`)

14 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | CustomerPlanHistoryService.java | router, refund, upi, return | `customer-java/src/main/java/com/wiom/service/impl/CustomerPlanHistoryService.java` |
| presenter | MPaymentHistory.java | refund, upi | `customer-java/src/main/java/com/wiom/client/payment/dto/MPaymentHistory.java` |
| presenter | UniversalMessageHandler.java | router, return | `customer-java/src/main/java/com/wiom/service/handler/UniversalMessageHandler.java` |


## Server presenters (`message-orchestrator-service`)

13 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | SuggestionIntent.java | refund, return | `message-orchestrator-service/src/main/java/com/wiom/message_orchestrator/enums/SuggestionIntent.java` |


Candidates: 333 (left out by --min-hits 2: 433)
