# Interface candidates

Seeds: restore, complaint, service task, servicetask, swap, netboxswap, escalat, resolve, restore/candidates, diagnos

Machine output from `scripts/interfaces.py`. Each candidate holds at least one seed. Interface readers open each one; a row in `_maintainer/interfaces/` ends as an action row or "not design-level: <reason>".

## Customer app (`CustomerApp-KOTLIN`)

15 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | AppRemoteConfig | restore, resolve | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/AppRemoteConfig.kt` |
| assignment | ExperimentConfig | resolve | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/ExperimentConfig.kt` |
| assignment | Experiments | resolve | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt` |
| assignment | FeatureFlags | (always listed) | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/config/FeatureFlags.kt` |
| assignment | RemoteConfigManager | resolve | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/RemoteConfigManager.kt` |
| assignment | SduiRemoteConfigLoader | (always listed) | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/repository/SduiRemoteConfigLoader.kt` |
| screen | BookingOffersScreen | restore, resolve | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/offers/BookingOffersScreen.kt` |
| screen | ChatScreen | restore, resolve | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt` |
| screen | OfferPlansScreen | swap, resolve | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/OfferPlansScreen.kt` |
| screen | PayAtInstallCheckoutScreen | restore, resolve | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PayAtInstallCheckoutScreen.kt` |
| screen | PaymentMethodScreen | restore, resolve | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PaymentMethodScreen.kt` |
| screen | PreSelectedPlanScreenE | swap, resolve | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PreSelectedPlanScreenE.kt` |
| screen | SduiScreen | swap, resolve | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/ui/SduiScreen.kt` |
| screen | SduiScreenViewModel | swap, resolve | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/viewmodel/SduiScreenViewModel.kt` |
| screen | SpecialOfferDialogE | swap, resolve | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/SpecialOfferDialogE.kt` |
| screen | WifiCredentialsScreen | restore, resolve | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/WifiCredentialsScreen.kt` |


## CSP app (`wiom-csp-app`)

45 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | CallLogFeatureFlag | swap | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/calllog/CallLogFeatureFlag.kt` |
| assignment | ExitFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlag.kt` |
| assignment | ExitFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlagModule.kt` |
| assignment | IvrFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | swap | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | swap | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlagModule.kt` |
| label file | home_labels_hi_en.json | restore, complaint, swap, escalat, resolve, diagnos | `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json` |
| label file | restore_labels_v1.0_hi_en.json | restore, swap, escalat, resolve, diagnos | `wiom-csp-app/app/src/main/assets/restore_labels_v1.0_hi_en.json` |
| label file | netbox_swap_labels_hi_en.json | swap, escalat, resolve, diagnos | `wiom-csp-app/app/src/main/assets/netbox_swap_labels_hi_en.json` |
| label file | restore_labels_v1.0_hi_en.json | restore, escalat, resolve, diagnos | `wiom-csp-app/docs/features/restore-flow/restore_labels_v1.0_hi_en.json` |
| label file | assurance_strip_labels_v1.0_hi_en.json | restore, complaint, resolve | `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json` |
| label file | assurance_strip_labels_v1.0_hi_en.json | restore, complaint, resolve | `wiom-csp-app/docs/features/assurance-strip/assurance_strip_labels_v1.0_hi_en.json` |
| label file | home_labels_hi_en.json | restore, resolve | `wiom-csp-app/docs/features/home-shell/home_labels_hi_en.json` |
| label file | netbox_recovery_labels_hi_en.json | escalat, resolve | `wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json` |
| screen | HomeDebugScreen | restore, swap, escalat, resolve, diagnos | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/HomeDebugScreen.kt` |
| screen | RestoreDrilldownContent | restore, swap, escalat, resolve, diagnos | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt` |
| screen | TaskDrilldownScreen | restore, swap, escalat, resolve, diagnos | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt` |
| screen | NetBoxSwapFailedScreen | swap, netboxswap, escalat, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapFailedScreen.kt` |
| screen | ShiftingDrilldownContent | restore, swap, escalat, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/shifting/ShiftingDrilldownContent.kt` |
| screen | TaskCard | restore, service task, swap, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt` |
| screen | DeviceDetailScreen | restore, swap, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt` |
| screen | HomeScreen | restore, swap, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt` |
| screen | InstallDrilldownContent | complaint, swap, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallDrilldownContent.kt` |
| screen | NetBoxDebugScreen | restore, escalat, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxDebugScreen.kt` |
| screen | NetBoxHomeV2Screen | restore, swap, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxHomeV2Screen.kt` |
| screen | NetBoxSwapHostScreen | swap, netboxswap, diagnos | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapHostScreen.kt` |
| screen | NetBoxSwapPhysicalSetupScreen | swap, netboxswap, diagnos | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhysicalSetupScreen.kt` |
| screen | QualityDrilldown | restore, complaint, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/QualityDrilldown.kt` |
| screen | RestoreDebugScreen | restore, escalat, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/RestoreDebugScreen.kt` |
| screen | WalletHomeScreen | restore, swap, resolve | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletHomeScreen.kt` |
| screen | BatchBlockCard | swap, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/BatchBlockCard.kt` |
| screen | CtPageName | restore, swap | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/notifications/CtPageName.kt` |
| screen | CustodyScanScreen | swap, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/custody/CustodyScanScreen.kt` |
| screen | CustomerDetailsScreen | restore, resolve | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/CustomerDetailsScreen.kt` |
| screen | DeductionNoticeScreen | swap, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeductionNoticeScreen.kt` |
| screen | DiagnoseFaultSheet | restore, diagnos | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/DiagnoseFaultSheet.kt` |
| screen | DrilldownData | complaint, resolve | `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/DrilldownData.kt` |
| screen | EscalationNoticeScreen | escalat, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/EscalationNoticeScreen.kt` |
| screen | ExposureDrilldown | swap, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ExposureDrilldown.kt` |
| screen | FinalStepScreens | swap, resolve | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/FinalStepScreens.kt` |
| screen | ImpactedConnectionsSheet | complaint, resolve | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/composables/ImpactedConnectionsSheet.kt` |
| screen | NetBoxSwapBridgeScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapBridgeScreen.kt` |
| screen | NetBoxSwapCameraScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapCameraScreen.kt` |
| screen | NetBoxSwapErrorScreen | swap, netboxswap | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapErrorScreen.kt` |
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
| screen | PickupDrilldownContent | restore, resolve | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt` |
| screen | SwapReasonSheet | swap, resolve | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/SwapReasonSheet.kt` |
| screen | WalletLedgerScreen | swap, resolve | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletLedgerScreen.kt` |
| screen | WebViewConfiguringContent | resolve, diagnos | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/WebViewConfiguringContent.kt` |


## Technician app (`Technician-App`)

17 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/ivr/IvrFeatureFlag.kt` |
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | swap | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | swap | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlagModule.kt` |
| label file | restore_labels_v1.0_hi_en.json | restore, complaint, swap, escalat, resolve, diagnos | `Technician-App/app/src/main/assets/restore_labels_v1.0_hi_en.json` |
| label file | technician_labels_hi_en.json | restore, service task, escalat, resolve, diagnos | `Technician-App/app/src/main/assets/technician_labels_hi_en.json` |
| label file | home_labels_hi_en.json | restore, escalat, resolve, diagnos | `Technician-App/app/src/main/assets/home_labels_hi_en.json` |
| label file | netbox_swap_labels_hi_en.json | swap, escalat, resolve, diagnos | `Technician-App/app/src/main/assets/netbox_swap_labels_hi_en.json` |
| label file | netbox_recovery_labels_hi_en.json | escalat, resolve | `Technician-App/app/src/main/assets/netbox_recovery_labels_hi_en.json` |
| screen | NetBoxSwapScannerScreen | swap, netboxswap, escalat, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapScannerScreen.kt` |
| screen | RestoreDrilldownRepository | restore, swap, resolve, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownRepository.kt` |
| screen | RestoreDrilldownScreen | restore, swap, escalat, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownScreen.kt` |
| screen | RestoreDrilldownViewModel | restore, swap, resolve, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/RestoreDrilldownViewModel.kt` |
| screen | ShiftingDrilldownScreen | restore, swap, escalat, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/shifting/ShiftingDrilldownScreen.kt` |
| screen | LotterySunsetScreen | restore, swap, resolve | `Technician-App/core/common/src/main/java/com/wiom/technician/core/common/composables/LotterySunsetScreen.kt` |
| screen | NetBoxSwapFailedScreen | swap, netboxswap, escalat | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapFailedScreen.kt` |
| screen | NetBoxSwapHostScreen | swap, netboxswap, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapHostScreen.kt` |
| screen | NetBoxSwapNotVerifiedScreen | swap, netboxswap, escalat | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapNotVerifiedScreen.kt` |
| screen | NetBoxSwapPhysicalSetupScreen | swap, netboxswap, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhysicalSetupScreen.kt` |
| screen | SwapReasonSheet | swap, resolve, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/SwapReasonSheet.kt` |
| screen | TaskCard | restore, swap, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/TaskCard.kt` |
| screen | CustomerDetailsScreen | restore, resolve | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/CustomerDetailsScreen.kt` |
| screen | DebugScreen | swap, netboxswap | `Technician-App/app/src/main/java/com/wiom/technician/debug/DebugScreen.kt` |
| screen | DiagnoseFaultSheet | restore, diagnos | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/DiagnoseFaultSheet.kt` |
| screen | FinalStepScreens | swap, resolve | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/FinalStepScreens.kt` |
| screen | NetBoxSwapBridgeScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapBridgeScreen.kt` |
| screen | NetBoxSwapCameraScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapCameraScreen.kt` |
| screen | NetBoxSwapErrorScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapErrorScreen.kt` |
| screen | NetBoxSwapIntroScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapIntroScreen.kt` |
| screen | NetBoxSwapPhotoConfirmScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhotoConfirmScreen.kt` |
| screen | NetBoxSwapPhotoEduScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapPhotoEduScreen.kt` |
| screen | NetBoxSwapProcessingScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapProcessingScreen.kt` |
| screen | NetBoxSwapResumeBanner | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapResumeBanner.kt` |
| screen | NetBoxSwapScanSuccessScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapScanSuccessScreen.kt` |
| screen | NetBoxSwapSuccessScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapSuccessScreen.kt` |
| screen | NetBoxSwapVerifyingScreen | swap, netboxswap | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/swap/ui/NetBoxSwapVerifyingScreen.kt` |
| screen | NetboxDrilldownScreen | restore, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt` |
| screen | NetboxDrilldownViewModel | swap, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownViewModel.kt` |
| screen | ResolveConfirmSheet | restore, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/restore/ResolveConfirmSheet.kt` |
| screen | RouteScreenMapper | restore, resolve | `Technician-App/app/src/main/java/com/wiom/technician/analytics/RouteScreenMapper.kt` |
| screen | ShiftingDrilldownRepository | restore, escalat | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/shifting/ShiftingDrilldownRepository.kt` |
| screen | ShiftingDrilldownViewModel | restore, resolve | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/shifting/ShiftingDrilldownViewModel.kt` |


## Wiom Hub (`wiom-hub`)

32 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| page or component | EventDashboard.tsx | escalat, resolve | `wiom-hub/src/containers/csp/event-dashboard/EventDashboard.tsx` |
| page or component | EventTypeRegistry.tsx | escalat, resolve | `wiom-hub/src/containers/csp/event-type-registry/EventTypeRegistry.tsx` |
| page or component | Menus.tsx | swap, resolve | `wiom-hub/src/constants/Menus.tsx` |
| page or component | NetworkDiagnostics.tsx | resolve, diagnos | `wiom-hub/src/containers/user-search/customer/customer-detail/NetworkDiagnostics.tsx` |
| page or component | PilotDebugging.tsx | resolve, diagnos | `wiom-hub/src/containers/SecondarySignal/PilotDebugging/PilotDebugging.tsx` |
| page or component | helper.ts | escalat, resolve | `wiom-hub/src/containers/enforcement/helper.ts` |


Candidates: 122 (left out by --min-hits 2: 109)
