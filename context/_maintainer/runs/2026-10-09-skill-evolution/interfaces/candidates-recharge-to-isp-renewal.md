# Interface candidates

Seeds: recharge, isp renewal, isprecharge, es-recharge, renewal, autopay, mandate, expiry, validity, recharge-proof, rechargeproof, wallet, payout, portal, automation, coupon, extra internet, firstrecharge, first_recharge, planpurchasehistory, billperiod, claim, datausage, usage

Machine output from `scripts/interfaces.py`. Each candidate holds at least one seed. Interface readers open each one; a row in `_maintainer/interfaces/` ends as an action row or "not design-level: <reason>".

## Customer app (`CustomerApp-KOTLIN`)

37 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | Experiments | recharge, claim | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt` |
| assignment | AppRemoteConfig | recharge | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/AppRemoteConfig.kt` |
| assignment | ExperimentConfig | (always listed) | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/ExperimentConfig.kt` |
| assignment | FeatureFlags | recharge | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/config/FeatureFlags.kt` |
| assignment | RemoteConfigManager | recharge | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/RemoteConfigManager.kt` |
| assignment | SduiRemoteConfigLoader | (always listed) | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/repository/SduiRemoteConfigLoader.kt` |
| screen | OfferPlansScreen | recharge, renewal, validity, coupon, claim | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/OfferPlansScreen.kt` |
| screen | CouponsScreen | recharge, renewal, expiry, coupon | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponsScreen.kt` |
| screen | AutoPayScreen | renewal, autopay, claim | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/AutoPayScreen.kt` |
| screen | BillSummaryScreen | recharge, renewal, coupon | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/BillSummaryScreen.kt` |
| screen | ChatScreen | recharge, renewal, wallet | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt` |
| screen | CouponBlockedDialog | recharge, renewal, coupon | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponBlockedDialog.kt` |
| screen | CouponOfferDialog | recharge, renewal, coupon | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponOfferDialog.kt` |
| screen | FreeTrialCarouselScreen | recharge, renewal, coupon | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/FreeTrialCarouselScreen.kt` |
| screen | ManageScreen | renewal, autopay, coupon | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ManageScreen.kt` |
| screen | MyRewardsScreen | renewal, wallet, claim | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/MyRewardsScreen.kt` |
| screen | PaymentHistoryScreen | recharge, renewal, billperiod | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PaymentHistoryScreen.kt` |
| screen | PlansScreen | renewal, validity, coupon | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PlansScreen.kt` |
| screen | SecurityDepositSummaryScreen | recharge, renewal, validity | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositSummaryScreen.kt` |
| screen | VipMembershipScreen | recharge, renewal, coupon | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/VipMembershipScreen.kt` |
| screen | BookingOffersScreen | recharge, claim | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/offers/BookingOffersScreen.kt` |
| screen | FirstRechargePaymentSummaryScreen | recharge, firstrecharge | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargePaymentSummaryScreen.kt` |
| screen | FirstRechargeSelectionScreen | recharge, firstrecharge | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargeSelectionScreen.kt` |
| screen | FirstRechargeSummaryScreen | recharge, firstrecharge | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargeSummaryScreen.kt` |
| screen | NightRechargeBottomSheet | recharge, renewal | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/NightRechargeBottomSheet.kt` |
| screen | OfferCards | recharge, validity | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/offers/OfferCards.kt` |
| screen | PlanListScreen | recharge, claim | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/plans/PlanListScreen.kt` |
| screen | PlanSelectionScreenF | recharge, renewal | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PlanSelectionScreenF.kt` |
| screen | SduiScreenViewModel | recharge, validity | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/viewmodel/SduiScreenViewModel.kt` |
| screen | StopAutoPayReasonScreen | renewal, autopay | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/StopAutoPayReasonScreen.kt` |
| screen | SupportChatPlansRevealScreen | recharge, validity | `CustomerApp-KOTLIN/feature/support_chat/src/main/java/com/wiom/feature/supportchat/ui/SupportChatPlansRevealScreen.kt` |


## CSP app (`wiom-csp-app`)

55 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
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
| screen | DeviceDetailScreen | wallet, claim | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt` |
| screen | DrilldownData | recharge, payout | `wiom-csp-app/core/model/src/main/java/com/wiom/csp/core/model/DrilldownData.kt` |
| screen | FpvStatusScreen | mandate, wallet | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/FpvStatusScreen.kt` |
| screen | FpvUnderReviewScreen | wallet, payout | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/FpvUnderReviewScreen.kt` |
| screen | InstallationCreditDialog | wallet, claim | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/components/InstallationCreditDialog.kt` |
| screen | InstallationScreen | recharge, isprecharge | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/navigation/InstallationScreen.kt` |
| screen | IspRechargeAudioScreen | recharge, isprecharge | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/IspRechargeAudioScreen.kt` |
| screen | LedgerExportScreen | wallet, payout | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/LedgerExportScreen.kt` |
| screen | NetBoxDebugScreen | wallet, payout | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxDebugScreen.kt` |
| screen | NetBoxSwapPhysicalSetupScreen | portal, claim | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/swap/NetBoxSwapPhysicalSetupScreen.kt` |
| screen | PaymentChecklistScreen | recharge, claim | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PaymentChecklistScreen.kt` |
| screen | ProofCameraScreen | recharge, expiry | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/capture/ProofCameraScreen.kt` |
| screen | RechargeAutomationCommissionScreen | recharge, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationCommissionScreen.kt` |
| screen | RechargeAutomationIntroDialog | recharge, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/agentic/RechargeAutomationIntroDialog.kt` |
| screen | RechargeAutomationProgressScreen | recharge, automation | `wiom-csp-app/feature/recharge-automation/src/main/java/com/wiom/csp/feature/rechargeautomation/ui/progress/RechargeAutomationProgressScreen.kt` |
| screen | RechargeCustomerListScreen | recharge, claim | `wiom-csp-app/feature/recharge/src/main/java/com/wiom/csp/feature/recharge/ui/RechargeCustomerListScreen.kt` |
| screen | RechargeEducationScreen | recharge, isprecharge | `wiom-csp-app/feature/recharge/src/main/java/com/wiom/csp/feature/recharge/ui/RechargeEducationScreen.kt` |
| screen | RestoreDrilldownContent | recharge, portal | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/restore/RestoreDrilldownContent.kt` |
| screen | RouteScreenMapper | recharge, wallet | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/analytics/RouteScreenMapper.kt` |
| screen | SheetAnalyticsViewModel | recharge, wallet | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/analytics/SheetAnalyticsViewModel.kt` |
| screen | TdsHistoryScreen | wallet, payout | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/TdsHistoryScreen.kt` |
| screen | WalletDebugScreen | wallet, payout | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletDebugScreen.kt` |
| screen | WalletHomeScreen | wallet, payout | `wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/WalletHomeScreen.kt` |


## Technician app (`Technician-App`)

15 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/ivr/IvrFeatureFlag.kt` |
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlagModule.kt` |
| label file | home_labels_hi_en.json | recharge, renewal, wallet, payout, claim | `Technician-App/app/src/main/assets/home_labels_hi_en.json` |
| label file | wallet_labels_v1.2_hi_en.json | recharge, wallet, payout, claim | `Technician-App/app/src/main/assets/wallet_labels_v1.2_hi_en.json` |
| label file | restore_labels_v1.0_hi_en.json | recharge, portal | `Technician-App/app/src/main/assets/restore_labels_v1.0_hi_en.json` |
| screen | CustomerDetailsScreen | recharge, isprecharge | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/CustomerDetailsScreen.kt` |
| screen | InstallationScreen | recharge, isprecharge | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/navigation/InstallationScreen.kt` |
| screen | IspRechargeAudioScreen | recharge, isprecharge | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/IspRechargeAudioScreen.kt` |
| screen | RouteScreenMapper | recharge, wallet | `Technician-App/app/src/main/java/com/wiom/technician/analytics/RouteScreenMapper.kt` |


## Wiom Hub (`wiom-hub`)

116 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| menu entry | //       key: "isp-recharge-proof", | recharge, recharge-proof | `wiom-hub/src/constants/Menus.tsx:935` |
| menu entry | //       text: "ISP Renewal Tracking", | isp renewal, renewal | `wiom-hub/src/constants/Menus.tsx:944` |
| page or component | ExternalModuleRoutes.tsx | recharge, isprecharge, renewal, recharge-proof, rechargeproof, payout … | `wiom-hub/src/routes/ExternalModuleRoutes.tsx` |
| page or component | Menus.tsx | recharge, isp renewal, renewal, recharge-proof, wallet, payout … | `wiom-hub/src/constants/Menus.tsx` |
| page or component | appPermissions.ts | recharge, renewal, payout, portal, automation, coupon … | `wiom-hub/src/constants/appPermissions.ts` |
| page or component | CreateOfferDialog.tsx | recharge, renewal, expiry, wallet, claim | `wiom-hub/src/containers/offer-engine/CreateOfferDialog.tsx` |
| page or component | CspPendingTickets.tsx | recharge, expiry, payout, claim | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/CspPendingTickets.tsx` |
| page or component | FilterKeys.ts | recharge, isprecharge, renewal, rechargeproof | `wiom-hub/src/constants/FilterKeys.ts` |
| page or component | ISPRenewalTracking.tsx | isp renewal, renewal, portal, automation | `wiom-hub/src/containers/isp-renewal-tracking/ISPRenewalTracking.tsx` |
| page or component | PlanAndBilling.tsx | recharge, isprecharge, autopay, expiry | `wiom-hub/src/containers/user-search/customer/customer-detail/PlanAndBilling.tsx` |
| page or component | env.ts | recharge, automation, datausage, usage | `wiom-hub/src/config/env.ts` |
| page or component | helper.ts | recharge, renewal, expiry, wallet | `wiom-hub/src/containers/offer-engine/helper.ts` |
| page or component | helper.ts | recharge, expiry, rechargeproof, portal | `wiom-hub/src/containers/isp-recharge-proof/helper.ts` |
| page or component | routes.ts | recharge, renewal, recharge-proof, payout | `wiom-hub/src/constants/routes.ts` |
| page or component | DominanceEnrolConfirmDialog.tsx | recharge, validity, payout | `wiom-hub/src/containers/isp-verification/DominanceEnrolConfirmDialog.tsx` |
| page or component | DominanceOptIn.tsx | recharge, validity, payout | `wiom-hub/src/containers/isp-verification/DominanceOptIn.tsx` |
| page or component | ISPRechargeProof.tsx | recharge, isprecharge, rechargeproof | `wiom-hub/src/containers/isp-recharge-proof/ISPRechargeProof.tsx` |
| page or component | ISPRechargeProofFilters.tsx | recharge, isprecharge, rechargeproof | `wiom-hub/src/containers/isp-recharge-proof/ISPRechargeProofFilters.tsx` |
| page or component | ISPRechargeProofTable.tsx | recharge, isprecharge, rechargeproof | `wiom-hub/src/containers/isp-recharge-proof/ISPRechargeProofTable.tsx` |
| page or component | ISPRenewalTrackingDialog.tsx | isp renewal, renewal, expiry | `wiom-hub/src/containers/isp-renewal-tracking/ISPRenewalTrackingDialog.tsx` |
| page or component | RechargeProofViewDialog.tsx | recharge, expiry, rechargeproof | `wiom-hub/src/containers/isp-recharge-proof/RechargeProofViewDialog.tsx` |
| page or component | helper.ts | recharge, payout, claim | `wiom-hub/src/containers/isp-verification/helper.ts` |
| page or component | helper.ts | recharge, isp renewal, renewal | `wiom-hub/src/containers/csp-customer-migration/helper.ts` |
| page or component | helper.ts | wallet, payout, portal | `wiom-hub/src/containers/enforcement/helper.ts` |
| page or component | BankAndStatement.tsx | wallet, portal | `wiom-hub/src/containers/user-search-csp/partner/partner-detail/BankAndStatement.tsx` |
| page or component | BatchActionDialog.tsx | wallet, payout | `wiom-hub/src/containers/finops/csp-payout-book/BatchActionDialog.tsx` |
| page or component | CouponsAndExtensions.tsx | expiry, coupon | `wiom-hub/src/containers/user-search/customer/customer-detail/CouponsAndExtensions.tsx` |
| page or component | CustomerMigrationForm.tsx | isp renewal, renewal | `wiom-hub/src/containers/csp-customer-migration/CustomerMigrationForm.tsx` |
| page or component | FinanceQueue.tsx | wallet, payout | `wiom-hub/src/containers/finops/csp-payout-book/FinanceQueue.tsx` |
| page or component | ISPRenewalTrackingFilters.tsx | renewal, portal | `wiom-hub/src/containers/isp-renewal-tracking/ISPRenewalTrackingFilters.tsx` |
| page or component | ISPRenewalTrackingTable.tsx | renewal, portal | `wiom-hub/src/containers/isp-renewal-tracking/ISPRenewalTrackingTable.tsx` |
| page or component | OfferDetailDialog.tsx | renewal, expiry | `wiom-hub/src/containers/offer-engine/OfferDetailDialog.tsx` |
| page or component | ProgramRefs.tsx | wallet, payout | `wiom-hub/src/containers/finops/csp-payout-book/ProgramRefs.tsx` |
| page or component | RefundRequestDetail.tsx | recharge, expiry | `wiom-hub/src/containers/cx-module/refund-requests/RefundRequestDetail.tsx` |
| page or component | ResolveFpvDialog.tsx | wallet, portal | `wiom-hub/src/containers/enforcement/ResolveFpvDialog.tsx` |
| page or component | ReviewActionDialog.tsx | recharge, payout | `wiom-hub/src/containers/isp-verification/review-detail/ReviewActionDialog.tsx` |
| page or component | ReviewDetail.tsx | recharge, payout | `wiom-hub/src/containers/isp-verification/review-detail/ReviewDetail.tsx` |
| page or component | pilotDebuggingHelper.tsx | expiry, usage | `wiom-hub/src/containers/SecondarySignal/PilotDebugging/pilotDebuggingHelper.tsx` |


## Server presenters (`customer-java`)

3 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | CustomerPlanHistoryService.java | recharge, renewal, autopay, expiry, planpurchasehistory | `customer-java/src/main/java/com/wiom/service/impl/CustomerPlanHistoryService.java` |
| presenter | MPaymentHistory.java | recharge, autopay, mandate, coupon, firstrecharge | `customer-java/src/main/java/com/wiom/client/payment/dto/MPaymentHistory.java` |
| presenter | SuccessfulRechargeMessage.java | recharge, expiry, firstrecharge | `customer-java/src/main/java/com/wiom/model/SuccessfulRechargeMessage.java` |
| presenter | UniversalMessageHandler.java | renewal, autopay | `customer-java/src/main/java/com/wiom/service/handler/UniversalMessageHandler.java` |


## Server presenters (`csp-os-yaml/services/csp-gateway-service`)

6 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | HomeFeedService.java | recharge, renewal, rechargeproof, payout, automation, claim | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java` |
| presenter | WalletLabelKeyTranslator.java | wallet, payout, claim | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/wallet/service/WalletLabelKeyTranslator.java` |
| presenter | TaskCardResponse.java | recharge, claim | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/TaskCardResponse.java` |


## Server presenters (`message-orchestrator-service`)

3 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | SuggestionIntent.java | recharge, usage | `message-orchestrator-service/src/main/java/com/wiom/message_orchestrator/enums/SuggestionIntent.java` |


## Server presenters (`csp-os-yaml/services/csp-recharge-automation-service`)

5 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | RenewalErrorMessages.java | renewal, expiry, portal | `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/constants/RenewalErrorMessages.java` |
| presenter | IspFamilyStepMapping.java | renewal, portal | `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/model/entity/IspFamilyStepMapping.java` |


Candidates: 148 (left out by --min-hits 2: 240)
