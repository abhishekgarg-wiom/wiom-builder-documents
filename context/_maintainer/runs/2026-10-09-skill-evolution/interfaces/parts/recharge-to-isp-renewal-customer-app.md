# Candidates for customer-app (recharge-to-isp-renewal)

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| — | **Customer app (`CustomerApp-KOTLIN`)** | | |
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
