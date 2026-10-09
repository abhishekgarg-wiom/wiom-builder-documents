# Candidates for csp-app-1 (recharge-to-isp-renewal)

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| — | **CSP app (`wiom-csp-app`)** | | |
| assignment | CallLogFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/calllog/CallLogFeatureFlag.kt` |
| assignment | ExitFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlag.kt` |
| assignment | ExitFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlagModule.kt` |
| assignment | IvrFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlagModule.kt` |
| label file | home_labels_hi_en.json | recharge, isp renewal, isprecharge, renewal, expiry, validity … | `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json` |
| label file | home_labels_hi_en.json | recharge, renewal, wallet, claim | `wiom-csp-app/docs/features/home-shell/home_labels_hi_en.json` |
| label file | wallet_labels_v1.2_hi_en.json | recharge, wallet, payout, claim | `wiom-csp-app/app/src/main/assets/wallet_labels_v1.2_hi_en.json` |
| label file | assurance_strip_labels_v1.0_hi_en.json | recharge, wallet, payout | `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json` |
| label file | netbox_labels_v1.2_hi_en.json | wallet, payout, claim | `wiom-csp-app/app/src/main/assets/netbox_labels_v1.2_hi_en.json` |
| label file | recharge_labels_v1.0_hi_en.json | recharge, wallet, portal | `wiom-csp-app/app/src/main/assets/recharge_labels_v1.0_hi_en.json` |
| label file | assurance_strip_labels_v1.0_hi_en.json | recharge, payout | `wiom-csp-app/docs/features/assurance-strip/assurance_strip_labels_v1.0_hi_en.json` |
| label file | netbox_labels_v1.2_hi_en.json | wallet, claim | `wiom-csp-app/docs/features/netbox-module/netbox_labels_v1.2_hi_en.json` |
| screen | HomeScreen | recharge, isprecharge, renewal, wallet, payout, automation | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt` |
| screen | RechargeAutomationInProgressScreen | recharge, renewal, wallet, portal, automation, claim | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationInProgressScreen.kt` |
| screen | IspRechargeHistoryScreen | recharge, isprecharge, es-recharge, portal, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/manage/IspRechargeHistoryScreen.kt` |
| screen | IspRechargeManageScreen | recharge, isprecharge, es-recharge, portal, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/manage/IspRechargeManageScreen.kt` |
| screen | RechargeAutomationConnectionListScreen | recharge, wallet, portal, automation, claim | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationConnectionListScreen.kt` |
| screen | TaskDrilldownScreen | recharge, expiry, rechargeproof, wallet, claim | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt` |
| screen | HomeDebugScreen | recharge, wallet, payout, claim | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/HomeDebugScreen.kt` |
| screen | InstallDrilldownContent | recharge, renewal, rechargeproof, claim | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallDrilldownContent.kt` |
| screen | RechargeAutomationLowBalanceBottomSheet | recharge, wallet, portal, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationLowBalanceBottomSheet.kt` |
| screen | EarningsDrilldown | recharge, wallet, payout | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/EarningsDrilldown.kt` |
| screen | InstallStateBanner | recharge, rechargeproof, claim | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallStateBanner.kt` |
| screen | IspRechargeHubScreen | recharge, isprecharge, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/manage/IspRechargeHubScreen.kt` |
| screen | ProofEducationSheet | recharge, expiry, portal | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/sheets/ProofEducationSheet.kt` |
| screen | RechargeAutomationCredsBottomSheet | recharge, portal, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationCredsBottomSheet.kt` |
| screen | RechargeAutomationErrorScreen | recharge, wallet, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/error/RechargeAutomationErrorScreen.kt` |
| screen | RechargeAutomationSavedPortalsBottomSheet | recharge, portal, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationSavedPortalsBottomSheet.kt` |
| screen | WalletLedgerScreen | recharge, wallet, payout | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletLedgerScreen.kt` |
| screen | AssuranceDebugScreen | recharge, wallet | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/AssuranceDebugScreen.kt` |
| screen | BonusAssuranceDrilldownScreen | recharge, payout | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/bonus/BonusAssuranceDrilldownScreen.kt` |
| screen | CtPageName | recharge, wallet | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/notifications/CtPageName.kt` |
| screen | CustomerDetailsScreen | recharge, isprecharge | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/CustomerDetailsScreen.kt` |
