# Interface candidates

Seeds: booking, slots, install/candidates, installcandidate, happy, otp/verify, security-deposit, securitydeposit, booking-fee, bookingfee, refund, executor, assign-technician, mark-arrived, speed-test, speedtest, ssid, address/save, partnerdelayed, bookinggroup, install_

Machine output from `scripts/interfaces.py`. Each candidate holds at least one seed. Interface readers open each one; a row in `_maintainer/interfaces/` ends as an action row or "not design-level: <reason>".

## Customer app (`CustomerApp-KOTLIN`)

68 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | Experiments | booking, security-deposit, bookingfee, ssid | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt` |
| assignment | AppRemoteConfig | booking, refund | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/AppRemoteConfig.kt` |
| assignment | ExperimentConfig | booking, bookingfee | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/ab/ExperimentConfig.kt` |
| assignment | FeatureFlags | booking, slots | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/config/FeatureFlags.kt` |
| assignment | RemoteConfigManager | booking, refund | `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/config/RemoteConfigManager.kt` |
| assignment | SduiRemoteConfigLoader | (always listed) | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/repository/SduiRemoteConfigLoader.kt` |
| screen | BookingCostScreen | booking, securitydeposit, booking-fee, refund | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/netboxintro/BookingCostScreen.kt` |
| screen | CostBreakdownScreenModel | booking, security-deposit, refund, ssid | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/viewmodel/CostBreakdownScreenModel.kt` |
| screen | PayAtInstallCheckoutScreen | booking, bookingfee, refund, install_ | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PayAtInstallCheckoutScreen.kt` |
| screen | SduiScreen | booking, slots, executor, ssid | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/ui/SduiScreen.kt` |
| screen | BookingDetailsScreen | booking, bookingfee, ssid | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/BookingDetailsScreen.kt` |
| screen | BookingFeeScreen | booking, securitydeposit, bookingfee | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/netboxintro/BookingFeeScreen.kt` |
| screen | CallRequestScreen | booking, bookingfee, refund | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/CallRequestScreen.kt` |
| screen | CancelBookingReasonScreen | booking, bookingfee, refund | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/CancelBookingReasonScreen.kt` |
| screen | ChatScreen | booking, refund, ssid | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt` |
| screen | InstallDateSelectionScreen | booking, slots, install_ | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/InstallDateSelectionScreen.kt` |
| screen | OtherCancelReasonScreen | booking, bookingfee, refund | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/OtherCancelReasonScreen.kt` |
| screen | PlanSelectionScreenF | booking, booking-fee, bookingfee | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/PlanSelectionScreenF.kt` |
| screen | SduiScreenViewModel | booking, executor, ssid | `CustomerApp-KOTLIN/core/common/src/main/java/com/wiom/core/common/sdui/viewmodel/SduiScreenViewModel.kt` |
| screen | SecurityDepositSummaryScreen | booking, securitydeposit, refund | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositSummaryScreen.kt` |
| screen | SupportChatScreen | booking, bookingfee, ssid | `CustomerApp-KOTLIN/feature/support_chat/src/main/java/com/wiom/feature/supportchat/ui/SupportChatScreen.kt` |
| screen | VoiceRecordingScreen | booking, booking-fee, bookingfee | `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/VoiceRecordingScreen.kt` |
| screen | BookingOffersScreen | booking, bookingfee | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/offers/BookingOffersScreen.kt` |
| screen | ExistingConnectionScreen | booking, ssid | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/ExistingConnectionScreen.kt` |
| screen | FirstRechargePaymentSummaryScreen | booking, refund | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargePaymentSummaryScreen.kt` |
| screen | FirstRechargeSummaryScreen | booking, refund | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargeSummaryScreen.kt` |
| screen | J2NativeScreens | booking, bookingfee | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/navigation/J2NativeScreens.kt` |
| screen | JuspayPaymentScreen | booking, happy | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/JuspayPaymentScreen.kt` |
| screen | LoginPhoneScreen | booking, ssid | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LoginPhoneScreen.kt` |
| screen | LoginSsidScreen | booking, ssid | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/LoginSsidScreen.kt` |
| screen | ManageScreen | refund, ssid | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ManageScreen.kt` |
| screen | NoBookingNoAccountScreen | booking, ssid | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/NoBookingNoAccountScreen.kt` |
| screen | OneTapLoginScreen | booking, ssid | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/OneTapLoginScreen.kt` |
| screen | PasswordSavedScreen | booking, ssid | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/PasswordSavedScreen.kt` |
| screen | RechargePlansSheet | booking, booking-fee | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/netboxintro/RechargePlansSheet.kt` |
| screen | RouterPickupSummaryScreen | securitydeposit, refund | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterPickupSummaryScreen.kt` |
| screen | RouterRecoveryScreen | securitydeposit, refund | `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterRecoveryScreen.kt` |
| screen | SecurityDepositFailedScreen | booking, securitydeposit | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositFailedScreen.kt` |
| screen | WifiConnectScreen | booking, ssid | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/WifiConnectScreen.kt` |
| screen | WifiCredentialsScreen | booking, ssid | `CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/ui/WifiCredentialsScreen.kt` |
| screen | WifiNameConfirmedScreen | booking, ssid | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/WifiNameConfirmedScreen.kt` |
| screen | WifiNameSelectionScreen | booking, ssid | `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/ui/WifiNameSelectionScreen.kt` |


## CSP app (`wiom-csp-app`)

75 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | CallLogFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/calllog/CallLogFeatureFlag.kt` |
| assignment | ExitFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlag.kt` |
| assignment | ExitFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlagModule.kt` |
| assignment | IvrFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | (always listed) | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/SwapFeatureFlagModule.kt` |
| label file | install_labels_v1.4_hi_en.json | booking, slots, happy, executor, ssid, install_ | `wiom-csp-app/app/src/main/assets/install_labels_v1.4_hi_en.json` |
| label file | home_labels_hi_en.json | booking, slots, executor, install_ | `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json` |
| label file | assurance_strip_labels_v1.0_hi_en.json | booking, refund, install_ | `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json` |
| label file | install_labels_v1.4_hi_en.json | slots, executor, install_ | `wiom-csp-app/docs/features/install-flow/install_labels_v1.4_hi_en.json` |
| label file | netbox_labels_v1.2_hi_en.json | happy, refund, executor | `wiom-csp-app/app/src/main/assets/netbox_labels_v1.2_hi_en.json` |
| screen | FinalStepScreens | happy, speedtest, ssid, install_ | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/FinalStepScreens.kt` |
| screen | InstallDrilldownContent | booking, slots, executor, install_ | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallDrilldownContent.kt` |
| screen | TaskDrilldownScreen | booking, slots, executor, mark-arrived | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt` |
| screen | DeviceDetailScreen | happy, refund, executor | `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt` |
| screen | ExecutorAssignmentSheet | booking, executor, install_ | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignmentSheet.kt` |
| screen | HomeDebugScreen | booking, happy, install_ | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/HomeDebugScreen.kt` |
| screen | HomeScreen | booking, slots, executor | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt` |
| screen | InstallStateBanner | booking, executor, install_ | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/InstallStateBanner.kt` |
| screen | TaskCard | executor, assign-technician, install_ | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt` |
| screen | AadhaarCaptureScreen | executor, install_ | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/AadhaarCaptureScreen.kt` |
| screen | AssuranceDebugScreen | happy, install_ | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/AssuranceDebugScreen.kt` |
| screen | BookingFlowContent | booking, executor | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/booking/BookingFlowContent.kt` |
| screen | CtPageName | security-deposit, install_ | `wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/notifications/CtPageName.kt` |
| screen | ExecutorAssignedScreen | executor, install_ | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignedScreen.kt` |
| screen | InstallationScreen | happy, speedtest | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/navigation/InstallationScreen.kt` |
| screen | IspFormScreen | ssid, install_ | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/IspFormScreen.kt` |
| screen | NetboxWizardControlPanelScreen | slots, happy | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/debug/NetboxWizardControlPanelScreen.kt` |
| screen | PhotoCaptureScreen | executor, install_ | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/PhotoCaptureScreen.kt` |
| screen | RestoreDebugScreen | executor, install_ | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/debug/RestoreDebugScreen.kt` |
| screen | RouteScreenMapper | happy, install_ | `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/analytics/RouteScreenMapper.kt` |
| screen | SelfieCameraScreen | executor, install_ | `wiom-csp-app/feature/installation/src/main/java/com/wiom/csp/feature/installation/ui/screens/SelfieCameraScreen.kt` |
| screen | SlotProposalSheet | slots, install_ | `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/SlotProposalSheet.kt` |


## Technician app (`Technician-App`)

21 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/ivr/IvrFeatureFlag.kt` |
| assignment | IvrFeatureFlag | (always listed) | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ivr/IvrFeatureFlag.kt` |
| assignment | SwapFeatureFlag | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlag.kt` |
| assignment | SwapFeatureFlagModule | (always listed) | `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/featureflags/SwapFeatureFlagModule.kt` |
| label file | install_labels_v1.4_hi_en.json | slots, happy, executor, ssid, install_ | `Technician-App/app/src/main/assets/install_labels_v1.4_hi_en.json` |
| label file | home_labels_hi_en.json | slots, executor, install_ | `Technician-App/app/src/main/assets/home_labels_hi_en.json` |
| screen | FinalStepScreens | happy, speedtest, ssid | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/screens/FinalStepScreens.kt` |
| screen | InstallDrilldownScreen | booking, mark-arrived, install_ | `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/install/InstallDrilldownScreen.kt` |
| screen | InstallationScreen | happy, speedtest | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/navigation/InstallationScreen.kt` |
| screen | NetboxWizardControlPanelScreen | slots, happy | `Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/ui/debug/NetboxWizardControlPanelScreen.kt` |
| screen | RouteScreenMapper | happy, install_ | `Technician-App/app/src/main/java/com/wiom/technician/analytics/RouteScreenMapper.kt` |


## Wiom Hub (`wiom-hub`)

54 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| menu entry | key: "booking-fee-config", | booking, booking-fee | `wiom-hub/src/constants/Menus.tsx:1025` |
| menu entry | key: "booking-refund-config", | booking, refund | `wiom-hub/src/constants/Menus.tsx:1035` |
| menu entry | path: RoutesConstant.BOOKING_REFUND_CONFIG, | booking, refund | `wiom-hub/src/constants/Menus.tsx:1037` |
| menu entry | text: "Booking Refund Config", | booking, refund | `wiom-hub/src/constants/Menus.tsx:1034` |
| page or component | BookingDetailContent.tsx | booking, slots, securitydeposit, bookingfee, refund | `wiom-hub/src/containers/user-search/customer/booking-detail/BookingDetailContent.tsx` |
| page or component | ExternalModuleRoutes.tsx | booking, booking-fee, bookingfee, refund | `wiom-hub/src/routes/ExternalModuleRoutes.tsx` |
| page or component | appPermissions.ts | booking, refund, ssid, install_ | `wiom-hub/src/constants/appPermissions.ts` |
| page or component | customerhelper.ts | booking, slots, refund, install_ | `wiom-hub/src/containers/user-search/customer/customerhelper.ts` |
| page or component | BookingSearch.tsx | booking, bookingfee, refund | `wiom-hub/src/containers/user-search/booking-search/BookingSearch.tsx` |
| page or component | Menus.tsx | booking, booking-fee, refund | `wiom-hub/src/constants/Menus.tsx` |
| page or component | routes.ts | booking, booking-fee, refund | `wiom-hub/src/constants/routes.ts` |
| page or component | BookingFeeConfig.tsx | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/BookingFeeConfig.tsx` |
| page or component | BookingFeeConfigFilter.tsx | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/BookingFeeConfigFilter.tsx` |
| page or component | BookingFeeConfigTable.tsx | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/BookingFeeConfigTable.tsx` |
| page or component | BookingFeeGroupsFilter.tsx | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/BookingFeeGroupsFilter.tsx` |
| page or component | BookingFeeGroupsTable.tsx | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/BookingFeeGroupsTable.tsx` |
| page or component | BookingRefundConfig.tsx | booking, refund | `wiom-hub/src/containers/booking-refund-config/BookingRefundConfig.tsx` |
| page or component | BookingRefundConfigTable.tsx | booking, refund | `wiom-hub/src/containers/booking-refund-config/BookingRefundConfigTable.tsx` |
| page or component | ChangeSlotDialog.tsx | booking, slots | `wiom-hub/src/containers/callback-requests/ChangeSlotDialog.tsx` |
| page or component | CreateBookingFeeDialog.tsx | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/CreateBookingFeeDialog.tsx` |
| page or component | CreateBookingFeeGroupDialog.tsx | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/CreateBookingFeeGroupDialog.tsx` |
| page or component | CreateEditRefundConfigDialog.tsx | booking, refund | `wiom-hub/src/containers/booking-refund-config/CreateEditRefundConfigDialog.tsx` |
| page or component | CustomerInfo.tsx | ssid, install_ | `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerInfo.tsx` |
| page or component | EditBookingFeeDialog.tsx | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/EditBookingFeeDialog.tsx` |
| page or component | EditBookingFeeGroupDialog.tsx | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/EditBookingFeeGroupDialog.tsx` |
| page or component | NetBoxReturnRequests.tsx | securitydeposit, refund | `wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx` |
| page or component | PlanAndBilling.tsx | booking, refund | `wiom-hub/src/containers/user-search/customer/customer-detail/PlanAndBilling.tsx` |
| page or component | helper.ts | booking, bookingfee | `wiom-hub/src/containers/booking-fee-config/helper.ts` |


## Server presenters (`booking-service-java`)

11 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | BookingEntityMapper.java | booking, happy, bookingfee, refund, ssid | `booking-service-java/src/main/java/com/wiom/dao/dynamodb/BookingEntityMapper.java` |
| presenter | PreLoginPageIntentWorkflowMapping.java | booking, securitydeposit, bookingfee, refund, install_ | `booking-service-java/src/main/java/com/wiom/config/workflow/PreLoginPageIntentWorkflowMapping.java` |
| presenter | BookingStateIntentWorkflowMapping.java | booking, happy, refund, ssid | `booking-service-java/src/main/java/com/wiom/config/workflow/BookingStateIntentWorkflowMapping.java` |
| presenter | WorkflowIntent.java | booking, refund, ssid | `booking-service-java/src/main/java/com/wiom/domain/enums/WorkflowIntent.java` |
| presenter | CustomerStateIntentWorkflowMapping.java | refund, ssid | `booking-service-java/src/main/java/com/wiom/config/workflow/CustomerStateIntentWorkflowMapping.java` |
| presenter | IvrQueueMessageHandler.java | booking, slots | `booking-service-java/src/main/java/com/wiom/service/impl/IvrQueueMessageHandler.java` |


## Server presenters (`csp-os-yaml/services/csp-gateway-service`)

1 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | HomeFeedResponse.java | executor, install_ | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/HomeFeedResponse.java` |
| presenter | HomeFeedService.java | executor, install_ | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java` |
| presenter | TasQueueCardUpstream.java | booking, executor | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/upstream/TasQueueCardUpstream.java` |
| presenter | TaskCardResponse.java | booking, executor | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/TaskCardResponse.java` |


## Server presenters (`message-orchestrator-service`)

2 more held fewer than 2 seeds and are left out (lower --min-hits to see them).

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| presenter | SuggestionIntent.java | booking, refund | `message-orchestrator-service/src/main/java/com/wiom/message_orchestrator/enums/SuggestionIntent.java` |


Candidates: 125 (left out by --min-hits 2: 232)
