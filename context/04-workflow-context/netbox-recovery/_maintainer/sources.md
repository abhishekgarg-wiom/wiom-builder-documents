# Netbox Recovery · Evidence sources

> **Production configuration is out of scope (owner, 2026-10-14; `TEMPLATE.md` rule (4)).** Older sections of this file quoted production and QA profile files, production task definitions and Parameter Store values. On 2026-10-14 those quotes were cut or restated as the code and its code default, and their citations now point at the base config (`application.yml`). Quote the code and its code default. ISS-NBREC-01 and ISS-NBREC-127 are withdrawn on this ruling.

*v4 restructure (2026-10-03):* `stages/` is now `steps/` (same file names); `issues.md` is split into `issues/NN-<step>.md`. Section headings below follow the new paths; older line numbers predate the moves.

**Generated:** 2026-10-02 10:10:34

Citations removed from the main documentation and archived here for maintainer reference.

---

## 00-core.md

**Line 184:** | Shared | `carry-fee-accrual` | Restarts on recovered stock; awaiting recovery pauses it; a carry-fee cap recall moves CSP stock to awaiting hand-back [[src: csp-os-yaml/services/csp-asset-custody...
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/NetboxCustodyStateMachine.java:199-204`

## issues/ (was issues.md; line numbers refer to the pre-v4 file; each id now lives in issues/NN-<step>.md, see the v4 map in builder-notes.md)

*2026-10-02 merge pass:* ISS-NBREC-128 now lives in ISS-NBREC-55 (the "Line 171" citations below back its Cause), ISS-NBREC-232 in ISS-NBREC-125, ISS-NBREC-215 in ISS-NBREC-29, ISS-NBREC-212 in ISS-NBREC-44, and ISS-NBREC-249 in ISS-NBREC-03. Line numbers below predate the merge. ISS-NBREC-55's flag write and carry-fee open were re-read at csp-os-yaml main@13c9695a6: `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:936-955`; the internal-team methods: `.../asset_custody/domain/model/RecoveryMethod.java:11-14`.

**Line 165:** - **Cause:** Compensation OS pays after checking only the return method and the 30-day window (code default) [[src: csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensat...
**Line 166:** - **Effect:** Wiom credits ₹50 per Netbox (code default [[src: csp-os-yaml/services/csp-compensation-service/src/main/resources/application.yml:172]]) to a CSP whose exit settlement a...
**Line 171:** - **Cause:** Asset Custody OS moves the Netbox from awaiting recovery to idle under the same CSP, marks "CSP never had custody" for the internal-team methods, then opens carry-fee tracking [[src: c...
**Line 177:** - **Cause:** Wiom Hub shows the menu to a user holding any one of six permissions, including the general CSP list [[src: wiom-hub/src/constants/Menus.tsx:827-840]]. The route carries no permission ...
**Line 183:** - **Cause:** the customer profile service stores the config id on the order when it creates it [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/Securi...
**Line 189:** - **Cause:** the customer profile service adds the pickup charge only when the order's self-drop flag is off, at creation and at each step-up [[src: customer-profile-service/src/main/java/com/wiom/...
**Line 195:** - **Cause:** the customer profile service looks up the deduction config only when the deposit is above ₹0 and a config id exists [[src: customer-profile-service/src/main/java/com/wiom/plan_recommon...
**Line 534:** - **Cause:** the customer profile service subtracts the late fee and the pickup charge from the customer security deposit with no lower bound, at creation and at each step-up [[src: customer-profil...
**Line 535:** - **Effect:** the customer gets no refund and no message after the Netbox is back. The order stays open with no failure on record. The creation and step-up messages carry the negative amount [[src:...
**Line 804:** - **Cause:** in reconciliation, Payment Settlement OS sends the top-up request before it tries the deduction, whatever the outcome [[src: csp-os-yaml/services/csp-payment-settlement-service/src/mai...
**Line 997:** | ISS-NBREC-123 | 08-after-recovery | Asset Custody OS prices a write-off and, when the CSP scans the Netbox back, reports that amount as cleared. Payment Settlement OS books a write-off at ₹0 and ...
**Line 998:** | ISS-NBREC-126 | 06-csp-money | Compensation OS pays the ₹50 Netbox-recovery payout only when Asset Custody OS confirms a Netbox out of awaiting recovery: a CSP scan, a completed pickup, or a ware...
**Line 999:** | ISS-NBREC-127 | 06-csp-money | Tax withholding on the ₹50 recovery credit depends on two remote flags (register on credit, withholding batch). Both are off by code default and the prod values are...
**Line 1000:** | ISS-NBREC-129 | 06-csp-money | When Connection Lifecycle OS can't supply a CSP's free-holding allowance and Asset Custody OS holds none, Asset Custody OS leaves that CSP's idle Netboxes uncharged...
**Line 1001:** | ISS-NBREC-131 | 06-csp-money | When a CSP scans back a lost Netbox whose charge was collected, the CSP sees a penalty reversal with its amount and pocket, but no date. Asset Custody OS reads a cr...
**Line 1002:** | ISS-NBREC-133 | 03-field-recovery | After a CSP takes a Netbox back from a live home, the CSP app shows it in the CSP's stock with a return option. Asset Custody OS has already put it into a retu...
**Line 1003:** | ISS-NBREC-134 | 08-after-recovery | Asset Custody OS emits *Netbox return requested* on 3 of the 9 code paths that put a Netbox into awaiting retrieval (`RETRIEVAL_PENDING`), and no service subsc...
**Line 1004:** | ISS-NBREC-137 | 07-customer-refund | Wiom Hub limits a Wiom CX user to one "add your UPI ID" reminder per customer per 12 hours, but only in that browser's storage. The customer profile service s...
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:911-955`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/CarryFeeEligibility.java:17-28`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/EpisodeServiceImpl.java:100,167; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/DeviceOrderServiceImpl.java:375`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:203; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:215,296-304; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/api/InboundEventController.java:159-167`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1005-1097`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:94,207,520,660,881,961`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:810-870; csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/WalletServiceImpl.java:788-815`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:239-240`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:340-344`
  - `wiom-hub/src/constants/Menus.tsx:827-840`
  - `wiom-hub/src/routes/ExternalModuleRoutes.tsx:129-132; wiom-hub/src/containers/dashboard/Dashboard.tsx:408-410`
  - `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTickets.tsx:161; wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:322,335; wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/RaiseBlockedPickupDialog.tsx:344`
  - `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/infra/controller/InternalNbrecController.java:34-45`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:366-380,538-553`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/infrastructure/config/PaymentSettlementParameters.java:99`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:305-315,372-374,545-547`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:581-596`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:185,384,545,562`
  - `csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:364-372`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:216-223,822-831`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:453-460,535-560`
  - `customer-java/src/main/java/com/wiom/controller/RouterPickupController.java:43,77; customer-java/src/main/java/com/wiom/service/impl/RouterPickupCompletionService.java:40,78`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:198-214`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:215-223`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:798-803`
  - `customer-java/src/main/java/com/wiom/controller/SecurityDepositController.java:55-58,88-90`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:235`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:787-815`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:798-803`
  - `customer-java/src/main/java/com/wiom/controller/SecurityDepositController.java:55-91`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:215-223,822-831`
  - `polygon/src/main/resources/db/migration/V3__Security_Deposit_Configuration.sql:26-31; polygon/src/main/resources/db/migration/V4__Late_Fee_Tier_Configuration.sql:14`
  - `payments-service/src/main/java/com/wiom/payments/application/usecase/PayoutValidationService.java:62-79`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:334-336,381-433`
  - `csp-os-yaml/services/csp-compensation-service/src/main/resources/application.yml:172`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:296,844`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:680-708,1648-1698; csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:229-253,1077-1095; wiom-csp-app/app/src/main/assets/custody_labels_hi_en.json:194-205`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:446-452,1310-1314,1372-1375,1581,1016-1072; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:981-984; csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/domain/model/RecoveryMethod.java:7-21`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/infrastructure/config/PaymentSettlementParameters.java:192-226; csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:170-171; csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:856-870`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CarryFeeAccrualServiceImpl.java:279-281,356-370; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/FreeAllowanceServiceImpl.java:154-167; csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:186`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/infrastructure/client/LiabilityProvisioningClient.java:82-112; csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/api/LiabilityController.java:77-87; wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/custody/CustodyModels.kt:60`
  - `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/viewmodel/NetBoxViewModel.kt:1518-1537; wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxHomeV2Screen.kt:555-580; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java:1619-1622; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1016-1072`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:283-307,978-999,1044-1070,1133,2013; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:289,346,571; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/DeviceSwapSagaServiceImpl.java:369; csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:57-100`
  - `wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:40-44,209-215,252-263; customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:1359-1381`

## steps/01-pickup-raised.md

**Line 7:** - **Entry:** Connection Lifecycle OS holds the connection as active (`ACTIVE`) or paused (`PAUSED`); Asset Custody OS holds its Netbox as deployed (`DEPLOYED`). [[src: csp-os-yaml/services/csp-conn...
**Line 8:** - **Doors in:** a return request from the customer app or chat; an R15 lapse; the legacy pickup-created message; a CSP exit. [[src: customer-java/src/main/java/com/wiom/controller/SecurityDepositCo...
**Line 9:** - **Exit (normal):** Connection Lifecycle OS moves the connection to pending deactivation (`PENDING_DEACTIVATION`). Asset Custody OS moves the Netbox to awaiting recovery (`CUSTOMER_RECOVERY_PENDIN...
**Line 10:** - **Exit (no task):** Asset Custody OS drops the start when the Netbox is unlinked or not deployed. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/app...
**Line 11:** - **Exit (CSP exit offboarding, S5):** Asset Custody OS moves the exiting CSP's deployed or idle Netboxes to awaiting hand-back (`RETRIEVAL_PENDING`), with no pickup task; stage 8 follows. [[src: c...
**Line 12:** - **Lookalike:** booking cancel and install retry exhaustion move never-installed connections to pending deactivation; with no Netbox deployed, no task follows. A Wiom Hub customer exit is not a do...
**Line 19:** 1. The customer picks self-drop or home pickup and gives a UPI ID; the app checks it. [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/RouterRecoveryUpiVie...
**Line 20:** 2. The customer profile service updates an open order, raising nothing. With none open, it asks the customer backend to raise the pickup, then builds a customer SD order as created (`CREATED`). [[s...
**Line 21:** 3. The customer backend queues a legacy pickup record keyed by NAS ID, then sends Connection Lifecycle OS a customer-keyed deactivation request. [[src: customer-java/src/main/java/com/wiom/service/...
**Line 22:** 4. Connection Lifecycle OS moves the customer's one active or paused connection to pending deactivation, storing the reason customer request (`USER_DEACTIVATION_REQUEST`) and the connection's CSP. ...
**Line 23:** 5. Asset Custody OS fails any Netbox swap in flight. For a deployed Netbox, it moves it to awaiting recovery, stamps a ₹200 non-recovery value, asks for a loss timer (Asset Custody OS's scheduler flag, on by code default, ISS-NBREC-...
**Line 26:** 1. At each recharge, the customer backend schedules R15 for 15 days after the customer's plan ends. [[src: customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:864-875]]
**Line 27:** 2. When R15 fires and the customer is not "paid", the customer backend runs steps 3 to 5, asking for an order. [[src: customer-java/src/main/java/com/wiom/service/processor/CustomerEventR15Processo...
**Line 28:** 3. With no open order, the profile service raises the pickup through the customer backend before it builds the order. R15's own deactivation then arrives second; Connection Lifecycle OS refuses it,...
**Line 30:** **CSP exit:** Exit OS sends one CSP-wide deactivation when an integrity exit starts (B2, S1) and at the S3 reallocation timeout. [[src: csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/c...
**Line 36:** | Before R15 | Customer | Messages quoting the R15 date [[src: customer-java/src/main/java/com/wiom/util/WorkflowHelpers.java:210-221]] | Recharge | R15 acts unless the status reads "paid" | Lookup...
**Line 37:** | Return option | Customer | Offered with a deposit, active or grace period status, and no open order [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewM...
**Line 38:** | Save fails | Customer | Told the UPI ID is invalid [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/RouterRecoveryUpiViewModel.kt:106-111]] | Retry | The...
**Line 39:** | Save succeeds | Customer | A self-drop or pickup message [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:261-285]];...
**Line 40:** | R15 fires | Customer | With a new order: amounts and a late-fee date (text UNKNOWN); else nothing [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/S...
**Line 41:** | After start | Customer | A state read from the legacy record [[src: customer-java/src/main/java/com/wiom/service/impl/CustomerStateService.java:210-217]] | — | A CSP task may not exist | ISS-NBRE...
**Line 42:** | Connection closes | CSP, Admin (Technician: nothing) | The connection counted as closing; a pickup prompt once a task exists [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/ho...
**Line 44:** | Disposition | Wiom CX user | The legacy record, in Kapture | Create a legacy pickup record [[src: tickets-service-net/i2e1-tickets/Tickets/Helpers/KaptureHelper.cs:280-289]] | — | Reaching the CS...
**Line 45:** | Customer exit | Wiom Hub user | A warning to collect the Netbox first | Approve one exit or a bulk sheet | Customer archived, Netbox freed in the Netbox remote service [[src: customer-java/src/main/java/...
**Line 52:** - **Connection check:** Connection Lifecycle OS refuses a customer-keyed request when the customer has none or several active or paused connections (ISS-NBREC-171). [[src: csp-os-yaml/services/csp-...
**Line 53:** - **Custody check:** Asset Custody OS answers "accepted" to an unlinked Netbox, so the sender never retries. It logs a non-deployed one as "queued for reconciliation", a queue that does not exist. ...
**Line 54:** - **Stored reason:** Connection Lifecycle OS stores customer request for every customer-side start, R15 included. [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/...
**Line 55:** - **Which CSP:** the one on the connection; Asset Custody OS ignores its own holder. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/I...
**Line 56:** - **R15 timing:** plan-end date (UTC) at the recharge's time of day, plus 15 days. [[src: customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:865-869]] R25 honours a custom...
**Line 57:** - **Customer SD order:** the customer backend asks for one on R15 and R25 alone (the app path builds its own), if the customer has a deposit or is migrated. R15 writes self-drop false. The profile ...
**Line 58:** - **Order of calls:** order, legacy record, deactivation, each best effort; nothing retries. [[src: customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:137-179]]
**Line 59:** - **Money:** Asset Custody OS stamps the non-recovery value (a deploy setting with no code default). Stage 6 decides the charge. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:254]]
**Line 60:** - **Duplicates:** one open order per customer, by check then insert (ISS-NBREC-68). One open legacy record per NAS ID under 50 days old; the legacy tickets service closes an older one as `RECOVERED` (ISS-NB...
**Line 67:** | Customer-keyed reason | Always customer request (code default) | Code change | Rescue eligibility | `accidental` (a comment expects system-raised pickups refused on cancel, yet none is stored so;...
**Line 69:** | `recovery-max-window-seconds` | No code default [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:216]] | Asset Custody config | When the Netb...
**Line 70:** | `AWS_SCHEDULER_ENABLED` (Asset Custody) | true (code default) [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:272]] | Deployment config | Whether the loss timer arms |
**Line 71:** | Pause timer | Removed in code [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/infrastructure/scheduling/ConnectionTimeoutScheduler.java...
**Line 80:** - **No NAS ID:** the legacy tickets service drops the record; the customer cannot cancel (ISS-NBREC-84). [[src: tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:301-305]]
**Line 82:** - **Zone supply exhausted (no id yet; extends ISS-NBREC-46):** Exit OS sends a zone-wide deactivation naming no connection or CSP; Connection Lifecycle OS refuses it. `accidental` (an Exit OS comme...
**Line 83:** - **CSP exit at S5:** Asset Custody OS skips Netboxes awaiting recovery (ISS-NBREC-37). [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/...
**Line 84:** - **Abuse:** the customer-keyed deactivation has no source check (ISS-NBREC-62). [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/applicat...
**Line 85:** - **Mid-swap:** Asset Custody OS fails a swap in flight but keeps the old Netbox on the connection, so the pickup can name the Netbox already removed (ISS-NBREC-196). [[src: csp-os-yaml/services/cs...
**Line 86:** - **No name in the app:** the profile service refuses the blank name the app sends when its session holds none, before raising anything; that customer cannot start a return and is told the UPI ID i...
**Line 101:** - **Precedents:** TAS install re-drives a dropped start with a scheduled retry job that caps attempts and alerts at the cap. [[src: csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/ta...
  - `csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit/application/impl/ExitServiceImpl.java:179-183,351-355`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:806-875`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:706,749-757`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/NetboxCustodyStateMachine.java:65-69`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1673-1688`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/api/GlobalExceptionHandler.java:58`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:62-66`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:106-109`
  - `customer-java/src/main/java/com/wiom/controller/SecurityDepositController.java:116`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:133`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/validation/ValidationUtils.java:37`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:211-219,252-254`
  - `customer-java/src/main/java/com/wiom/controller/SecurityDepositController.java:108-116`
  - `customer-java/src/main/java/com/wiom/service/processor/CustomerEventR15Processor.java:77-89`
  - `customer-java/src/main/java/com/wiom/service/handler/ticket/RouterPickupTicketEventHandler.java:36`
  - `csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit/application/impl/ExitServiceImpl.java:182,355`
  - `customer-java/src/main/java/com/wiom/service/processor/CustomerEventR25Processor.java:84-99`
  - `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:875`
  - `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:307-322`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:48,85`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1673-1688`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:62-69`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:338-363`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:50-66`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:69-70,108-112`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:106-155`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1022,1221-1247`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:59-60`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/DeviceSwapSagaServiceImpl.java:325-332`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:254`
  - `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:301-305`
  - `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/RouterRecoveryUpiViewModel.kt:86-91`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/controller/SecurityDepositController.java:35`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:137-179`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/ParkedBookingSlotConfirmationRetryJob.java:27-71`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/application/impl/CustomerEnrichmentRetryJob.java:17-37`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/TasApplication.java:16`
  - `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:865-869`
  - `customer-java/src/main/java/com/wiom/service/processor/CustomerEventR25Processor.java:86-96`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:773`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/domain/service/ConnectionGuards.java:29-30`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:83,108-110`
  - `csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit/application/impl/ExitServiceImpl.java:773-779`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:815-819`
  - `csp-os-yaml/services/csp-exit-service/src/main/resources/application.yml:150`
  - `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:864-875`
  - `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/RouterRecoveryUpiViewModel.kt:72-92`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:73-172,229-247`
  - `customer-java/src/main/java/com/wiom/service/processor/CustomerEventR15Processor.java:77-89`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:91-98,154-175`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:76-172`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:749-801`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:57-112`
  - `customer-java/src/main/java/com/wiom/service/impl/CustomerStateService.java:210-217`
  - `customer-java/src/main/java/com/wiom/util/WorkflowHelpers.java:210-221`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ConnectionsDrilldown.kt:412-424`
  - `customer-java/src/main/java/com/wiom/service/impl/CustomerExitService.java:131-158`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:193-195`
  - `tickets-service-net/i2e1-tickets/Tickets/Helpers/KaptureHelper.cs:280-289`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/infrastructure/scheduling/ConnectionTimeoutScheduler.java:96-114`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:286-306`
  - `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:79-95`
  - `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:2169-2185`
  - `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/RouterRecoveryUpiViewModel.kt:106-111`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:166-181`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:261-285`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:272`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:216`

## steps/02-pickup-assignment.md

**Line 8:** - **Entry:** TAS receives *Netbox entered recovery* from Asset Custody OS (stage 1, or the Wiom Ops team's Blocked pickup correction): Netbox, CSP, last connection, recovery start and a ₹200 warnin...
**Line 9:** - **First check:** TAS drops a repeat signal for the same Netbox and connection. It cancels (`CANCELLED`) an open task for the same Netbox on another connection, reason `RESCUED` (here: the Netbox ...
**Line 10:** - **Opens:** TAS opens one pickup task in *pending* (`PENDING_PICKUP`) for the CSP the signal names, badge *normal* (`NORMAL`), no member named. [[src: csp-os-yaml/services/csp-tas-service/.../netb...
**Line 11:** - **Exit (normal):** someone at the CSP acknowledges, and TAS moves the task to *under way* (`IN_PROGRESS`). [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/service/Candidate...
**Line 12:** - **Exit (no field work):** TAS cancels on rescue, supersede, or report unable from pending. [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingS...
**Line 16:** 1. TAS looks up the customer once, best effort, through Connection Lifecycle OS and the customer backend; on failure the place is "UNKNOWN". [[src: csp-os-yaml/services/csp-tas-service/.../netbox_r...
**Line 17:** 2. TAS opens the task with the deadline and the ₹200 line from the signal, marked unseen. [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServ...
**Line 18:** 3. TAS emits *pickup task created*. The CSP notification service pushes it through CleverTap to the CSP's Owner, Manager Plus and Manager users. [[src: csp-os-yaml/services/csp-notification-service...
**Line 19:** 4. TAS asks for urgent and overdue badge timers. Its scheduler flag is off by code default, so it skips them. [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEvent...
**Line 20:** 5. The CSP or an Admin opens the pickup; TAS clears the unseen mark for the whole CSP. [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/api/AttentionAckController.java:31-44]]
**Line 21:** 6. They take it: the CSP app acknowledges, then opens the scan. [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3219-3246]] Or they name a member...
**Line 22:** 7. The CSP notification service pushes to the named member alone. [[src: csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/inbound/InboundEventProcessingService.j...
**Line 28:** | Task opens | CSP, Admins | One push per pickup: no deadline, no Do Not Disturb bypass [[src: csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTr...
**Line 30:** | (c) Before acting | CSP, Admins | Customer, place, deadline, a recovery payout and a ₹200 Security Deposit warning [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/dril...
**Line 31:** | (a) Self or delegate | CSP, any Admin | Every active CSP member, any role | Keep it or name one | TAS stores any member sent, unchecked [[src: csp-os-yaml/services/csp-tas-service/.../netbox_reco...
**Line 34:** | Stuck pickups | Wiom Ops user | Wiom Hub list: Netbox, CSP, created date, state, photo status [[src: wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTicketsTable.tsx:27-124]] ...
**Line 35:** | (d) Blocked pickup | Wiom Ops user | Eligibility result | Confirm | Asset Custody OS moves a lost or written-off Netbox back to *awaiting recovery* and re-raises, with a fresh recovery start [[sr...
**Line 36:** | Rescue or supersede | CSP, member | No push; the pickup leaves the open list | Nothing | Cancelled, `RESCUED`; of CSP-platform services, only Asset Custody OS hears, and it ignores this reason [[...
**Line 40:** - **One open task per Netbox.** Supersede is `deliberate`: a code comment says the old task blocked later recoveries. [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/imp...
**Line 41:** - **TAS sets the task's CSP once,** from the signal; nothing moves it (ISS-NBREC-36). [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceI...
**Line 42:** - **Who may act.** TAS checks only that the request path's CSP id matches the task. [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/service/CandidateGuards.java:41-45]] The C...
**Line 43:** - **Naming a member** changes no state; TAS allows it in pending or under way and counts reassignments. [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/CandidateCom...
**Line 44:** - **Acknowledgement** works only from pending, records no acting member (ISS-NBREC-210), and its event has no subscriber (ISS-NBREC-153). [[src: csp-os-yaml/services/csp-tas-service/.../netbox_reco...
**Line 45:** - **Two clocks:** the deadline runs from the recovery start, badge timers from task creation (ISS-NBREC-96). [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/infrastructure/schedulin...
**Line 46:** - **The 30-day loss** belongs to Asset Custody OS, whose scheduler flag is on by code default; its batch entry point has no known caller (stage 6). [[src: csp-os-yaml/services/csp-asset-custody-service/...
**Line 47:** - **Money.** None moves here. The non-recovery line is Asset Custody OS's value (a deploy setting with no code default), which TAS copies as sent. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/resources/app...
**Line 48:** - **Report unable** (pending or under way) makes Asset Custody OS move the Netbox to *lost* at once, not after 30 days. [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/i...
**Line 54:** | Recovery window (`recovery-window-days`) | no config fallback, so the 7-day field value does not apply (`inferred`) [[src: csp-os-yaml/services/csp-tas-service/src/main/resources/ap...
**Line 55:** | Urgent and overdue thresholds | no config fallback, so the 120 h and 168 h field values do not apply (`inferred`) [[src: csp-os-yaml/services/csp-tas-service/src/main/resources/appl...
**Line 56:** | TAS scheduler (`AWS_SCHEDULER_ENABLED`) | false (code default) [[src: csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:536]] |
**Line 57:** | Push recipients | New pickup: Owner, Manager Plus, Manager; naming: the member only [[src: csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:225; csp-os-yaml/servic...
**Line 66:** - **Half done.** If the acknowledge succeeds and the naming fails, the task is under way with no member. [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewM...
**Line 68:** - **Blocked pickup refused** unless the Netbox is lost or written off and its connection pending deactivation; also when a task exists or the customer or CSP differs. [[src: csp-os-yaml/services/cs...
**Line 74:** - **Wiom Ops team:** no queue for pending or overdue pickups. TAS's list accepts any state; the Hub offers no pending choice. [[src: csp-os-yaml/services/csp-tas-service/.../netbox_recovery/api/Int...
**Line 75:** - **Standing:** in the CSP platform, only Asset Custody OS and the CSP notification service subscribe to pickup events, so lateness touches no quality or allocation record (`inferred`). [[src: csp-...
**Line 84:** - *Task delegation* (`task-delegation`): install and restore share the roster and member push. [[src: csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:122-131]]
**Line 86:** - *TAS install-day reminder:* a daily EventBridge cron makes TAS scan open install tasks and push one summary per CSP, outside the per-task scheduler flag. [[src: csp-os-yaml/services/csp-tas-servi...
**Line 87:** - *Support Resolution OS platform takeover* moves a stalled task to platform ownership; NBREC has nothing like it. [[src: csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/c...
**Line 88:** - *Restore escalation ladder* (`restore-escalation-ladder`): a CSP can escalate a restore task, and gets a deadline warning. [[src: csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/ta...
**Line 100:** - The member push does not need TAS's producer list: TAS's publisher and the routing registry route by subscription alone. [[src: csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/...
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:64-66`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/BlockedPickupEvaluationServiceImpl.java:55-92`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/InboundEventController.java:44; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:108; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/BlockedPickupCorrectionServiceImpl.java:133-136`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:361-390; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:98`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:179-181; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:89`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:87`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:70`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1989-2001`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:80-100, :402-417`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1989-2008`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:254; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:136-137`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3241`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:257-261`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:89-95`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:113-150; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/model/CandidateState.java:9-23`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:135; csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:466`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:157-164; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:788-816`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:149, :161; csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:80, :126`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:116`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/event/inbound/CustodyStateChanged.java:44-45`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:272; csp-os-yaml/services/csp-asset-custody-service/.../api/BatchTriggerController.java:100`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/infrastructure/scheduling/EventBridgeThresholdTimerScheduler.java:39-50`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/ThresholdTimerServiceImpl.java:54-56, :71-73`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/service/CandidateGuards.java:41-45`
  - `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/NbrecController.java:183-187`
  - `csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:38-66, :75-90`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/service/CandidateGuards.java:70-102; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:91`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/api/InternalNbrecQueryController.java:46-53; wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/helper.ts:52-57`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/application/impl/RestoreCandidateServiceImpl.java:664-680; csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:448`
  - `csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/application/impl/EscalationServiceImpl.java:276-321`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/api/InternalTaskController.java:105-116; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/InstallDayReminderServiceImpl.java:48-57`
  - `csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:122-131`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/HttpRoutingPublisher.java:37-46; csp-os-yaml/services/csp-routing-registry-service/src/main/java/com/wiom/registryservice/service/RegistryService.java:98-104; csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:79-95`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:105-108, :130`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:113-150`
  - `csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:80, :225; csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/inbound/InboundEventProcessingService.java:241-245`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:168-169; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/scheduling/EventBridgeTaskScheduler.java:50-53; csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:536`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/api/AttentionAckController.java:31-44`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3219-3246`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:251-283`
  - `csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/inbound/InboundEventProcessingService.java:83-104`
  - `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/service/HomeFacadeService.java:123-126`
  - `csp-os-yaml/services/csp-tas-service/.../netbox_recovery/domain/service/CandidateGuards.java:108-119`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:155-170`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/infrastructure/persistence/NetboxCustodyRepository.java:265-268`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/BlockedPickupCorrectionServiceImpl.java:76-87`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/api/BlockedPickupController.java:47-52`
  - `csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:225; csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/inbound/InboundEventProcessingService.java:86-90`
  - `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:466; csp-os-yaml/services/csp-tas-service/src/test/resources/application-test.yml:73-75`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:161; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:788-793`
  - `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTicketsTable.tsx:27-124`
  - `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/helper.ts:52-57`
  - `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:536`
  - `csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:151-166`
  - `csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:171-178`
  - `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:460-461; csp-os-yaml/services/csp-tas-service/.../netbox_recovery/infrastructure/config/NbrecParameters.java:29-30`

## steps/03-field-recovery.md

**Line 7:** **Entry.** A pickup task is pending (`PENDING_PICKUP`) or under way (`IN_PROGRESS`), owned by the CSP or delegated to a Technician (card 2). [[src: csp-tas-service/…/netbox_recovery/domain/model/Ca...
**Line 15:** [[src: csp-tas-service/…/domain/service/CandidateStateMachine.java:73-99; csp-tas-service/…/application/impl/CandidateCommandServiceImpl.java:96-101; csp-asset-custody-service/…/application/impl/In...
**Line 17:** Side exits (§6): custody scan, self-drop, loss declaration. A rescue or supersede (card 5) can cancel the task here. [[src: CandidateStateMachine.java:84-92]]
**Line 21:** 1. The CSP (owner or Admin) or Technician calls the customer on the number the calling service returns. [[src: wiom-csp-app/feature/home/…/viewmodel/HomeViewModel.kt:1168-1176]]
**Line 22:** 2. The CSP visits. The task holds no slot, customer confirmation or visit record. [[src: csp-tas-service/…/api/CandidateCommandController.java:31-89]]
**Line 23:** 3. On start, the CSP app acknowledges if its copy still shows pending; TAS moves the task to under way. [[src: HomeViewModel.kt:3219-3236; CandidateCommandServiceImpl.java:60-70]]
**Line 24:** 4. The app reads the task's Netbox id from barcode or label text, in 7-second attempts with no cap. [[src: wiom-csp-app/…/netbox_recovery/NbrecOcrScanScreen.kt:102, 221-243]] A matching barcode pas...
**Line 25:** 5. On a match the app uploads a proof image and posts recovery confirmation. [[src: NbrecOcrViewModel.kt:62-87]] TAS moves the task to completed and emits *recovery confirmed*. [[src: CandidateComm...
**Line 26:** 6. If scans keep failing, the CSP sends two photos (card 4). [[src: CandidateCommandServiceImpl.java:87-147]]
**Line 27:** 7. If the CSP gives up, they pick one of five reasons. TAS cancels the task, Asset Custody OS moves the Netbox to lost, Compensation OS charges a flat amount. [[src: csp-tas-service/…/api/dto/Repor...
**Line 29:** A delegated Technician runs the same steps from the Technician App with the same commands; TAS logs none of its scans. [[src: Technician-App/feature/home/…/netbox/data/api/NbrecApiService.kt:12-4...
**Line 35:** | (a) Call | CSP, Technician | A call action, not whether the bridge hides their number | Call from own phone | The calling service bridges only under the global flag (a deploy setting with no code default) or for IV...
**Line 37:** | (b) Visit | CSP | Name and address copied at task creation | Go or not | No slot, arrival or location on the task | Only CleverTap holds the member's location, kept off Wiom backends by design [[...
**Line 38:** | (c) Scan | CSP, Technician | Match, or one "try again" for every cause | Retry, send photos, give up | TAS logs CSP-app attempts with 7-day frame links; Technician attempts leave nothing [[src: S...
**Line 39:** | (c) Result | CSP, Technician | Success; the CSP app adds an amount (₹50 if none sent) | Leave | TAS may have refused, or completed after the app gave up [[src: NbrecOcrViewModel.kt:80-108; wiom-c...
**Line 40:** | (d) Report unable | CSP | The deduction (when sent); a promise that a Wiom team takes over; "closed" before TAS answers [[src: wiom-csp-app/…/netbox_recovery/ReportUnableSheet.kt:145-156; HomeVie...
**Line 41:** | (d) Report unable | Technician | No amount; a failed submit just goes back | Submit | The charge lands on the CSP [[src: Technician-App/…/netbox/NetboxDrilldownViewModel.kt:119-135]] | Nothing as...
**Line 42:** | (e) Credit | CSP, Technician | Nothing | — | TAS matches only the path's CSP id to the task's; the gateway prefers path to token; no member check [[src: CandidateCommandController.java:23-25; csp...
**Line 47:** - **Acknowledge:** only from pending, once. [[src: CandidateCommandServiceImpl.java:64-66]] **Photos:** only under way, below the attempt cap. [[src: CandidateGuards.java:51-62]]
**Line 48:** - **Recovery confirmation:** from any active state, photo review included; proof optional; TAS checks only the path CSP id and the Netbox id. [[src: CandidateStateMachine.java:84-87; CandidateComma...
**Line 49:** - **Order:** TAS looks the customer up synchronously, then commits completion and its event. Asset Custody OS checks later and refuses unless the Netbox awaits recovery. [[src: CandidateCommandServ...
**Line 50:** - **Report unable:** only from pending or under way, `deliberate` per a code comment. [[src: CandidateStateMachine.java:95-99; CandidateCommandServiceImpl.java:153-158]] TAS keeps the optional text...
**Line 51:** - **Money:** ₹200 non-recovery charge (**code default**), category `CUSTOMER_NONRECOVERY`, against the CSP's Security Deposit. [[src: csp-compensation-service/…/infrastructure/config/...
**Line 59:** | Non-recovery charge | ₹200 code default | Engineering | Cost of giving up | `deliberate`: a comment calls it "operational friction, not replacement economics" [[src: CompensationEve...
**Line 60:** | `MAX_VERIFICATION_ATTEMPTS` | no code default [[src: csp-tas-service/src/main/resources/application.yml:463]] | Engineering (env) | Photo tries; once spent, the CSP app also blocks ...
**Line 61:** | `IVR_USER_CONNECTION_ENABLED`, IVR cohort; app IVR flag | global flag: a deploy setting with no code default; app flag is a remote flag [[src: ivr-service/src/main/resource...
**Line 62:** | Label-text check | 25% of 27 words; build flag | App release | Rejects matched barcodes | `deliberate` (anti-fraud comment); the custody scanner's comment rejects it [[src: RouterTextVerifier.kt:...
**Line 63:** | CSP id source | path over token | Engineering | Who can act | intent unknown: class and method comments conflict [[src: NbrecController.java:32-33, 183]] |
**Line 64:** | Assignee check | written, never called | Engineering | Would bind commands to the member | `accidental`: no command calls it [[src: CandidateGuards.java:64-100; CandidateCommandServiceImpl.java:9...
**Line 70:** - **Right Netbox, failing scan** (ISS-NBREC-204): pushed into photo review. A third of the label words are Hindi, which the Latin-only reader misses (`inferred`). [[src: RouterTextVerifier.kt:17-45...
**Line 72:** - **Rescue lands first** (card 5): a later scan exits silently. [[src: NbrecOcrScanScreen.kt:144-146]] **Who handles it:** nobody.
**Line 74:** - **Netbox-tab custody scan:** label check only on ids read from text. From awaiting recovery it confirms recovery (payout, task closed); from lost or written off it restores CSP stock and reverses...
**Line 75:** - **Self-drop accepted:** pays nothing; the task stays open until a warehouse return (ISS-NBREC-09). [[src: CustodyStateServiceImpl.java:1016]]
**Line 76:** - **Loss declaration** on a recovering Netbox: priced as a custody loss; the task stays open (ISS-NBREC-10). [[src: CustodyStateServiceImpl.java:231]]
**Line 77:** - **Second door** (ISS-NBREC-44, was ISS-NBREC-212): the CSP app's older pickup flow sends the same commands, uploads the real frame and offers no report unable. [[src: wiom-csp-app/feature/pickup/…/PickupFlowViewMo...
**Line 78:** - **Abuse that works today:** the Critical issues in §9, and closing one's own pickups for the payout without the Netbox, since the stored proof is a blank image (ISS-NBREC-41). [[src: NbrecOcrScan...
**Line 98:** - `install-execution-wizard`: a server-checked doorstep code and a per-task call-attempt log, both proof of a visit, and the code binds the acting Technician; pickup tasks have none. [[src: csp-tas...
**Line 99:** - `swap-self-attestation-escape`: after three failed retries the CSP self-confirms, recorded as an override. [[src: csp-support-resolution-service/…/api/NetboxSwapController.java:73-76]]
  - `csp-tas-service/…/netbox_recovery/domain/model/CandidateState.java:9-23`
  - `csp-asset-custody-service/…/domain/service/NetboxCustodyStateMachine.java:52-53`
  - `NbrecOcrScanScreen.kt:184-185`
  - `CandidateCommandServiceImpl.java:64-66`
  - `CandidateGuards.java:51-62`
  - `CustodyStateServiceImpl.java:231`
  - `csp-compensation-service/…/infrastructure/config/CompensationParameters.java:150-152; CompensationEventProcessingServiceImpl.java:1161-1164`
  - `csp-compensation-service/src/main/resources/application.yml:172; application-local.yml:43`
  - `csp-asset-custody-service/…/application/impl/CustodyStateServiceImpl.java:1279-1383; NetboxCustodyStateMachine.java:90-96, 113-116`
  - `CustodyStateServiceImpl.java:1784-1802`
  - `CandidateCommandServiceImpl.java:211-218; InboundEventProcessingServiceImpl.java:921-925`
  - `csp-tas-service/…/infrastructure/adapter/HttpCustomerEnrichmentAdapter.java:23-25, 48-120; csp-tas-service/…/install/infrastructure/config/RestClientConfiguration.java:25-28`
  - `CandidateStateMachine.java:84-87; CandidateCommandController.java:71-73; CandidateCommandServiceImpl.java:191-198`
  - `CandidateStateMachine.java:95-99; CandidateCommandServiceImpl.java:153-158`
  - `CandidateCommandServiceImpl.java:165, 175-182`
  - `InboundEventProcessingServiceImpl.java:787-848`
  - `NbrecOcrScanScreen.kt:144-146`
  - `RouterTextVerifier.kt:17-45; DeviceIdAnalyzer.kt:48`
  - `wiom-csp-app/feature/pickup/…/PickupFlowViewModel.kt:76-90, 141-185`
  - `CustodyStateServiceImpl.java:1016`
  - `csp-tas-service/…/install/application/impl/OtpServiceImpl.java:94-106; csp-tas-service/…/install/application/impl/CandidateWorkflowServiceImpl.java:2129-2177`
  - `csp-support-resolution-service/…/api/NetboxSwapController.java:73-76`
  - `wiom-csp-app/feature/home/…/viewmodel/HomeViewModel.kt:1168-1176`
  - `csp-tas-service/…/api/CandidateCommandController.java:31-89`
  - `HomeViewModel.kt:3219-3236; CandidateCommandServiceImpl.java:60-70`
  - `wiom-csp-app/…/netbox_recovery/NbrecOcrScanScreen.kt:102, 221-243`
  - `wiom-csp-app/feature/pickup/…/scanner/DeviceIdAnalyzer.kt:98-151; RouterTextVerifier.kt:47`
  - `wiom-csp-app/…/viewmodel/NbrecOcrViewModel.kt:154-205; csp-tas-service/…/application/impl/ScanAttemptLogServiceImpl.java:59`
  - `NbrecOcrViewModel.kt:62-87`
  - `CandidateCommandServiceImpl.java:189-222`
  - `InboundEventProcessingServiceImpl.java:911-987`
  - `CandidateCommandServiceImpl.java:87-147`
  - `csp-tas-service/…/api/dto/ReportUnableReasonCode.java:10-16; InboundEventProcessingServiceImpl.java:787-826; csp-compensation-service/…/CompensationEventProcessingServiceImpl.java:1153-1164`
  - `Technician-App/feature/home/…/netbox/data/api/NbrecApiService.kt:12-45; NetboxDrilldownViewModel.kt:101-116; NetboxPhotoViewModel.kt:119`
  - `CandidateStateMachine.java:84-92`
  - `csp-tas-service/…/domain/service/CandidateStateMachine.java:73-99; csp-tas-service/…/application/impl/CandidateCommandServiceImpl.java:96-101; csp-asset-custody-service/…/application/impl/InboundEventProcessingServiceImpl.java:787-826, 921-935`
  - `ivr-service/…/service/impl/CallServiceImpl.java:57-62, 115-124; ivr-service/src/main/resources/application.yml:199`
  - `wiom-csp-app/core/data/…/location/PartnerLocationSnapshot.kt:34-35`
  - `NbrecOcrViewModel.kt:80-108; wiom-csp-app/core/data/…/NbrecRepository.kt:152-166; HomeViewModel.kt:3238-3241`
  - `ScanAttemptLogServiceImpl.java:30-31`
  - `wiom-csp-app/…/netbox_recovery/ReportUnableSheet.kt:145-156; HomeViewModel.kt:3257-3273`
  - `CandidateCommandServiceImpl.java:165-173`
  - `Technician-App/…/netbox/NetboxDrilldownViewModel.kt:119-135`
  - `CandidateCommandController.java:23-25; csp-gateway-service/…/home/controller/NbrecController.java:183-188; csp-tas-service/…/domain/service/CandidateGuards.java:41-45`
  - `csp-os-yaml/services/shared-libs/csp-auth-service/…/security/PermissionAspect.java:43-66`
  - `CandidateGuards.java:64-100; CandidateCommandServiceImpl.java:91`
  - `NbrecController.java:32-33, 183`
  - `RouterTextVerifier.kt:5-10; wiom-csp-app/feature/netbox/…/custody/CustodyScanAnalyzer.kt:119-127`
  - `CompensationEventProcessingServiceImpl.java:1161`
  - `ivr-service/src/main/resources/application.yml:199`
  - `CallServiceImpl.java:58-61; wiom-csp-app/core/data/…/ivr/IvrService.kt:168-170`
  - `csp-tas-service/src/main/resources/application.yml:463`
  - `HomeViewModel.kt:3210-3217`

## steps/04-photo-review.md

**Line 8:** **Entry.** The CSP, or a Technician working the task, sends two photos of the Netbox instead of a scan match. [[src: csp-tas-service/.../netbox_recovery/api/CandidateCommandController.java:39-53]] ...
**Line 12:** | Wiom Ops approves | Wiom Ops user in Wiom Hub | TAS completes it at once and asks Asset Custody OS to confirm recovery [[src: csp-tas-service/.../netbox_recovery/application/impl/VerificationCall...
**Line 13:** | Verifier approves | external photo verifier | stays under review; only the photo check reads approved [[src: csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.j...
**Line 14:** | Rejected, tries left | verifier, Wiom Ops user, or the timeout | back to under way [[src: csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:82]] | card 3 |
**Line 15:** | Rejected at the cap | same | under way, not actionable by the CSP [[src: csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:206-223]] | none |
**Line 16:** | Outside event | Asset Custody OS, CAEO | rescue or supersede cancels; 30-day loss fails; custody scan or warehouse return completes [[src: csp-tas-service/.../netbox_recovery/domain/service/Candi...
**Line 18:** TAS refuses report unable while the task is under review. [[src: csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:95-99]]
**Line 22:** 1. The CSP takes a front and a back photo; the CSP app uploads both, then submits. [[src: wiom-csp-app/feature/home/.../viewmodel/NbrecPhotoViewModel.kt:165-209]]
**Line 23:** 2. TAS counts the attempt now, records it, and marks the task not actionable by the CSP. [[src: csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:110-130]]
**Line 24:** 3. TAS posts the Netbox id, both photos and the attempt number to the external verifier, ignores any error, and arms a verdict timeout. [[src: csp-tas-service/.../netbox_recovery/infrastructure/ada...
**Line 25:** 4. A verdict comes from a verifier callback, a Wiom Ops decision in Wiom Hub, or the timeout filing a rejection. [[src: csp-tas-service/.../netbox_recovery/api/InboundEventController.java:72-77]] [...
**Line 26:** 5. **Wiom Ops approves:** TAS completes the task and emits *recovery confirmed*. [[src: csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:199-218]] Asset Custody...
**Line 27:** 6. **Rejection:** TAS moves the task back to under way and stores the reason. [[src: csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:220-235]] With tries l...
**Line 35:** | Photos sent | CSP; Technician | photos under check; no deadline, no promised time [[src: wiom-csp-app/feature/home/.../pickup/PickupDrilldownContent.kt:92-94,471-476]] [[src: Technician-App/featu...
**Line 36:** | Under review | Wiom Ops user | in Wiom Hub: CSP, Netbox id, attempt count, latest two photos, creation time [[src: wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-det...
**Line 38:** | (a) Verifier approves | CSP | Netbox verified; no payout, no action [[src: csp-gateway-service/.../home/service/NbrecStateSynthesizer.java:57-59]] [[src: wiom-csp-app/feature/home/.../pickup/Pick...
**Line 39:** | (a) Verifier approves | Technician; Wiom Ops user | Technician: recovery complete [[src: Technician-App/feature/home/.../netbox/NetboxDrilldownScreen.kt:118]]; Wiom Ops: approved, no decision off...
**Line 41:** | (a)(b)(c) Rejected, tries left | CSP | the stored reason; generic text for a blank verifier reason; a raw code for a timeout [[src: wiom-csp-app/feature/home/.../pickup/PickupDrilldownContent.kt:...
**Line 42:** | Rejected, delegated | CSP owner; Technician | owner: Technician still working; Technician: retry with reason [[src: csp-gateway-service/.../home/service/NbrecStateSynthesizer.java:46-48]] [[src: ...
**Line 43:** | Rejected at cap | CSP | verification failed, with the reason; no next step [[src: wiom-csp-app/feature/home/.../pickup/PickupDrilldownContent.kt:426-433]] | photos and scan blocked from the task ...
**Line 44:** | Rejected at cap | Technician; Wiom Ops user | Technician: ordinary task with its scan [[src: Technician-App/feature/home/.../netbox/NetboxDrilldownScreen.kt:116]]; Wiom Ops: rejected, no action |...
**Line 45:** | Any verdict | CSP, Technician | no push from the CSP notification service [[src: csp-notification-service/.../translate/EventTranslator.java:56,152]] | — | — | Learns only by opening the app |
**Line 49:** - **Attempts.** TAS counts an attempt at submission and calls a rejection final when attempts reach the cap. [[src: csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceI...
**Line 50:** - **Verdict intake.** TAS drops repeated callbacks and discards a verdict once the task has left review. [[src: csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl....
**Line 51:** - **Who rejected.** TAS records SYSTEM only when it fills a blank verifier reason; every other rejection, timeout included, reads OPS. [[src: csp-tas-service/.../netbox_recovery/application/impl/Ve...
**Line 52:** - **Wiom Ops decision.** TAS accepts it only while the photo check reads pending, on an open task. [[src: csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:1...
**Line 53:** - **Timeout.** The verdict timer needs the TAS scheduler, which is off by code default. [[src: csp-tas-service/src/main/resources/application.yml:536]] [[src: csp-tas-service/.../install/infrast...
**Line 60:** | Attempt cap | no config default; 2 in an unused field [[src: csp-tas-service/src/main/resources/application.yml:463]] | deploy setting | retry or final | `deliberate`: a comment rec...
**Line 61:** | Verdict timeout | no config default; 48 h unused field [[src: csp-tas-service/src/main/resources/application.yml:462]] | deploy setting | automatic rejection | `intent unknown` |
**Line 62:** | TAS scheduler | off (code default) [[src: csp-tas-service/src/main/resources/application.yml:536]] | deploy setting | whether timeouts exist | `deliberate`: a comment waits on infrastructu...
**Line 63:** | Reject reason length | 10–500, code default [[src: csp-tas-service/src/main/resources/application.yml:464-465]] | deploy setting | Wiom Ops reject refused | `deliberate` |
**Line 64:** | Verifier address and key | local fallback, empty key (code default) [[src: csp-tas-service/src/main/resources/application.yml:482-483]] | deploy setting | whether a verifier exists ...
**Line 65:** | Verifier approval is advisory | rule | code change | approval never completes | `deliberate`: a comment gives completion to custody [[src: csp-tas-service/.../netbox_recovery/domain/service/Candi...
**Line 66:** | Wiom Ops approval completes at once | rule | code change | skips custody's confirmation | `deliberate`: a comment says custody's event "may never arrive" [[src: csp-tas-service/.../netbox_recover...
**Line 67:** | Scan blocked after a final rejection | rule | app release | CSP's task-level exit | `accidental`: the guard's comment names the photo wizard, yet it blocks the scan [[src: wiom-csp-app/feature/ho...
**Line 68:** | No capture location | rule | app release | fraud checks | `deliberate`: a comment forbids wiring it [[src: wiom-csp-app/feature/home/.../viewmodel/NbrecPhotoViewModel.kt:143-149]] |
**Line 69:** | OCR flag never sent | rule | app release | verifier input | `accidental`: the app's request builder has no slot for it [[src: wiom-csp-app/core/data/.../repository/NbrecRepository.kt:71-87]] |
**Line 73:** - **Verifier absent or down.** TAS swallows submission errors. [[src: csp-tas-service/.../netbox_recovery/infrastructure/adapter/HttpVerificationProviderAdapter.java:49-53]] With the scheduler off,...
**Line 74:** - **Approved but stuck.** Only outside events close it: custody scan, warehouse return, rescue. [[src: csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:17...
**Line 76:** - **Overturned approval.** A later rejection reopens the task while its attempt record still reads approved. [[src: csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceI...
**Line 78:** - **Records that disagree.** After Wiom Ops approval, TAS can say completed while custody says lost. After a custody scan or warehouse return closes the task, TAS sends *recovery confirmed* back, a...
**Line 79:** - **Half-done.** An upload failure sends nothing. [[src: wiom-csp-app/feature/home/.../viewmodel/NbrecPhotoViewModel.kt:193-196]] A mid-review closure leaves the photo check pending, so Wiom Hub st...
**Line 80:** - **Abuse that works today.** Any photo of the right label can pass a reviewer who sees no place, time or customer (`inferred`). Neither the CSP gateway nor TAS checks the Wiom Hub user. [[src: csp...
**Line 85:** - **Wiom Ops team** (`inferred`): every photo completion needs a person. Wiom Hub lists newest-created first, so nothing orders by wait. [[src: csp-tas-service/.../netbox_recovery/api/InternalNbrec...
**Line 102:** - **Precedents.** Install verification review in Wiom Hub has fault reason codes, scrutiny depth, a pass-to-admin step and a review window. [[src: wiom-hub/src/api/verificationReview.ts:17-44]] Res...
  - `csp-tas-service/.../netbox_recovery/api/CandidateCommandController.java:39-53`
  - `csp-tas-service/.../netbox_recovery/domain/service/CandidateGuards.java:51-62`
  - `csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:97-109`
  - `csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:925-928`
  - `csp-gateway-service/.../config/SecurityConfig.java:25`
  - `csp-tas-service/src/main/resources/public-endpoints.yml:63-64`
  - `csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:89`
  - `csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:176-270`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:206`
  - `wiom-csp-app/feature/home/.../viewmodel/NbrecPhotoViewModel.kt:193-196`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:111-113,147`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:229-235`
  - `wiom-hub/src/api/verificationReview.ts:17-44`
  - `csp-tas-service/.../restore/domain/service/RestoreCandidateStateMachine.java:21-23`
  - `csp-payment-settlement-service/.../infrastructure/persistence/RecoverableDueEntity.java:79-81`
  - `csp-tas-service/.../netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:225,267`
  - `csp-tas-service/src/main/resources/application.yml:536`
  - `csp-tas-service/.../install/infrastructure/scheduling/EventBridgeTaskScheduler.java:50-52`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:73-89`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:81`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:262-265`
  - `csp-tas-service/.../netbox_recovery/infrastructure/adapter/HttpVerificationProviderAdapter.java:49-53`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:201-202`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:111-113,147`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:183-199`
  - `csp-tas-service/.../netbox_recovery/api/InternalNbrecQueryController.java:30-33`
  - `csp-tas-service/.../netbox_recovery/api/InternalNbrecQueryController.java:89`
  - `wiom-csp-app/feature/home/.../viewmodel/NbrecPhotoViewModel.kt:165-209`
  - `csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:110-130`
  - `csp-tas-service/.../netbox_recovery/infrastructure/adapter/HttpVerificationProviderAdapter.java:34-53`
  - `csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:139-144`
  - `csp-tas-service/.../netbox_recovery/api/InboundEventController.java:72-77`
  - `csp-tas-service/.../netbox_recovery/api/InternalNbrecQueryController.java:108-132`
  - `csp-tas-service/.../netbox_recovery/application/impl/ThresholdTimerServiceImpl.java:79-86`
  - `csp-tas-service/.../netbox_recovery/application/impl/CandidateCommandServiceImpl.java:199-218`
  - `csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:925-935`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:220-235`
  - `wiom-csp-app/feature/home/.../viewmodel/HomeViewModel.kt:3243-3247`
  - `wiom-csp-app/feature/home/.../ui/TaskDrilldownScreen.kt:449-450`
  - `csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:95-99`
  - `csp-gateway-service/.../home/service/NbrecStateSynthesizer.java:57-59`
  - `wiom-csp-app/feature/home/.../pickup/PickupDrilldownContent.kt:478-482`
  - `Technician-App/feature/home/.../netbox/NetboxDrilldownScreen.kt:118`
  - `wiom-hub/.../netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:319`
  - `wiom-csp-app/feature/home/.../pickup/PickupDrilldownContent.kt:542-545`
  - `wiom-csp-app/feature/home/.../ui/TaskDrilldownScreen.kt:449-450`
  - `wiom-csp-app/feature/home/.../pickup/PickupDrilldownContent.kt:124`
  - `csp-notification-service/.../translate/EventTranslator.java:56,152`
  - `csp-tas-service/src/main/resources/application.yml:463`
  - `csp-tas-service/.../netbox_recovery/infrastructure/config/NbrecParameters.java:32`
  - `wiom-csp-app/feature/home/.../viewmodel/NbrecPhotoViewModel.kt:143-149`
  - `wiom-csp-app/core/data/.../repository/NbrecRepository.kt:71-87`
  - `csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:85-92`
  - `wiom-csp-app/feature/home/.../pickup/PickupDrilldownContent.kt:92-94,471-476`
  - `Technician-App/feature/home/.../netbox/NetboxDrilldownScreen.kt:117`
  - `csp-tas-service/src/main/resources/application.yml:464-465`
  - `wiom-csp-app/feature/home/.../pickup/PickupDrilldownContent.kt:426-433`
  - `wiom-csp-app/feature/home/.../viewmodel/HomeViewModel.kt:3213-3217`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:255-258`
  - `Technician-App/feature/home/.../netbox/NetboxDrilldownScreen.kt:116`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:206-223`
  - `csp-gateway-service/.../home/service/NbrecStateSynthesizer.java:46-48`
  - `Technician-App/feature/home/.../netbox/NetboxDrilldownScreen.kt:111`
  - `csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:82`
  - `wiom-csp-app/feature/home/.../viewmodel/HomeViewModel.kt:3210-3217`
  - `csp-tas-service/src/main/resources/application.yml:536`
  - `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:126-316`
  - `csp-tas-service/src/main/resources/application.yml:462`
  - `csp-tas-service/src/main/resources/application.yml:482-483`
  - `csp-tas-service/.../netbox_recovery/domain/service/CandidateStateMachine.java:27-30`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:146-166`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:119-123`
  - `csp-tas-service/.../netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:117-124`

## steps/05-pickup-called-off.md

**Line 9:** - **Exit, rescued:** Connection Lifecycle OS moves the connection to active (`ACTIVE`) or paused (`PAUSED`). [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/c...
**Line 10:** - **Exit, bind or supersede:** TAS cancels the task the same way; the connection stays put. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application...
**Line 16:** 1. The customer pays. The customer backend creates the plan and closes any open customer SD order. [[src: customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:592-598]] [[sr...
**Line 17:** 2. The customer backend asks the legacy ticket service to close the legacy record as `RECOVERED` (here: the customer kept the service). [[src: customer-java/src/main/java/com/wiom/service/impl/Task...
**Line 18:** 3. The platform bridge passes the recharge to CRV, which picks the customer's newest connection in any state. [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/...
**Line 19:** 4. CAEO sends a rescue intent only if it holds a record for that connection, the recharge is not stale, and its copy reads pending deactivation. [[src: csp-os-yaml/services/csp-customer-access-serv...
**Line 20:** 5. Connection Lifecycle OS checks the gates (§4) and moves the connection to active or paused. [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_life...
**Line 21:** 6. Asset Custody OS moves the Netbox to deployed and emits 'Netbox rescued'. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEv...
**Line 22:** 7. TAS cancels the pickup task. [[src: csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:361-389]]
**Line 23:** 8. Payment Settlement OS reverses any loss due; Capacity Coverage OS restores the zone count. [[src: csp-os-yaml/services/csp-capacity-coverage-service/src/main/java/io/wiom/csp/capacity_coverage/a...
**Line 26:** 1. The customer confirms a cancel. [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:136-142]]
**Line 27:** 2. The customer backend needs an open legacy record, then checks whether the plan has ended. [[src: customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:196-204]]
**Line 28:** 3. **Plan active:** Connection Lifecycle OS needs exactly one pending-deactivation connection, stored as a customer request. [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/ja...
**Line 29:** 4. **Plan inactive:** the customer backend only sends a message. [[src: customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:269-278]]
**Line 31:** **C. Technician bind.** Asset Custody OS rejects a bind when the install's CSP does not hold the Netbox. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custod...
**Line 33:** **D. Supersede.** When a new recovery arrives for a Netbox whose open task names an older connection, TAS cancels the old task as `RESCUED` and opens a new one. [[src: csp-os-yaml/services/csp-tas-...
**Line 39:** | Order created | Customer | A cancel offer, any plan state [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:87-95]] | Cancel or recharg...
**Line 40:** | Cancel answered | Customer | Success on any reply [[src: CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:539-545]] | Nothing more | Failure may sit i...
**Line 41:** | Recharge paid | Customer | The usual recharge message, nothing on the pickup (`inferred`) [[src: customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:631-633]] | — | Order...
**Line 42:** | Task called off | CSP and Admin | No push; the task drops off, one cancelled state for every cause [[src: csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/applic...
**Line 43:** | CSP scans after a rescue | CSP or Technician | A failed scan, then failed photos (`inferred`) [[src: wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/PickupFlow.kt:75-79]] [[...
**Line 44:** | Charge reversed | CSP | Nothing | Nothing | Credited back [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProc...
**Line 45:** | Bind | Technician | A cancelled task with no step [[src: Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:108-121]] | Finish the install ...
**Line 47:** | Recovery called off | Wiom Ops team | Nothing (no Wiom Hub call found) | Nothing | Only the customer backend calls the staff cancel [[src: csp-os-yaml/services/csp-connection-lifecycle-service/sr...
**Line 54:** - **Rescue gate.** Connection Lifecycle OS needs pending deactivation, a stored reason of `USER_DEACTIVATION_REQUEST` or `PAUSE_DURATION_EXCEEDED`, and an open prior CAEO state. [[src: csp-os-yaml/...
**Line 55:** - **Landing state.** Connection Lifecycle OS asks the Renewal Validator for the ISP renewal window [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_...
**Line 56:** - **Paused landing opens CSP work.** CAEO moves the customer to blocked by supply (`CAEO_STATE_BLOCKED_BY_SUPPLY`) [[src: csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/...
**Line 57:** - **CSP match.** A mismatch errors on the rescue route; the recharge route skips it silently. Either way the Netbox's state, charge and any open pickup stay. [[src: csp-os-yaml/services/csp-asset-c...
**Line 58:** - **Money on reversal.** Payment Settlement OS cancels an uncollected due outright. [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/applicati...
**Line 59:** - **No recovery payout.** Compensation OS pays only on recovery confirmation, which a rescue never sends. [[src: csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation...
**Line 60:** - **Bind money.** An install from lost requests a reversal; from written off, none. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/In...
**Line 66:** | Rescue-eligible reasons | Two, in code [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/domain/service/ConnectionGuards.java:29-30]] | E...
**Line 67:** | No time limit | Removed in code [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java...
**Line 68:** | Active vs paused by window | Code [[src: csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.ja...
**Line 69:** | CSP match on restore | Code [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:705-708]] | Engin...
**Line 70:** | Plan check on cancel | Code; a lookup error counts as ended [[src: customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:306-322]] | Engineering | Who can cancel | accidental...
**Line 71:** | Order close on recharge, any status | Code [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:942-955]] | Engineering ...
**Line 72:** | Written-off reversal | Code [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:872-875]] | Engin...
**Line 77:** - The bridge drops a CRV rejection with a warning, including a recharge with no payment reference. [[src: csp-os-yaml/services/csp-crv-service/src/main/java/io/wiom/csp/customer_recharge_validator/...
**Line 78:** - CAEO has no record, sees a stale recharge, or never saw the pending deactivation. [[src: csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/app...
**Line 82:** - **Rescue after the scan.** Asset Custody OS leaves a Netbox in CSP stock alone. The connection revives with no Netbox until a warehouse return ends it (ISS-NBREC-07). [[src: csp-os-yaml/services/...
**Line 84:** - **Due under review.** A disputed or manual-review due stays charged, and nothing re-sends the reversal. [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/paymen...
**Line 85:** - **Cancel closes cash collection.** The cancel reuses the recharge close, so the legacy ticket service also closes any open cash-collection record unpaid. [[src: tickets-service-net/i2e1-tickets/T...
**Line 114:** - **Precedents:** recharge reclaim (Feature 1005) restores written-off Netboxes. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/Inbou...
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:483`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:503-521`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:89-103`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:449-458`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:656-660`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:729-734`
  - `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:267-283`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1208-1212`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:510-521`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1309`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:879-881`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:375-379`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:237-268`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/infrastructure/adapter/HttpRechargeWindowQueryAdapter.java:48-67`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/RechargeWindowQueryPort.java:20-23`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1304-1320`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1227-1235`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1237-1252`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1007-1014`
  - `csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:375-391`
  - `csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:401-410`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:703-708`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/NetboxCustodyGuards.java:145-160`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:629-636`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/domain/service/ConnectionGuards.java:29-30`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/domain/service/ConnectionGuards.java:183-186`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/ConnectionRescueServiceImpl.java:51-71`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:721`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:773`
  - `csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:461-481`
  - `csp-os-yaml/services/csp-crv-service/src/main/java/io/wiom/csp/customer_recharge_validator/domain/model/PaymentConfirmedWebhookRequest.java:15`
  - `csp-os-yaml/services/csp-bridge-service/src/main/java/io/wiom/csp/csp_bridge_service/infrastructure/rabbitmq/PaymentConfirmedConsumer.java:58`
  - `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:136-142`
  - `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:592-598`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:939-955`
  - `customer-java/src/main/java/com/wiom/service/impl/TaskExecutionService.java:520-535`
  - `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:267-273`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:196-204`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/ConnectionRescueServiceImpl.java:36-58`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/ConnectionRescueServiceImpl.java:66-75`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:237-288`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/api/CspConnectionQueryController.java:233`
  - `csp-os-yaml/services/csp-crv-service/src/main/java/io/wiom/csp/customer_recharge_validator/infrastructure/client/ConnectionLifecycleClientImpl.java:35`
  - `csp-os-yaml/services/csp-crv-service/src/main/java/io/wiom/csp/customer_recharge_validator/domain/service/CustomerRechargeGuards.java:94-102`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:269-278`
  - `csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement/application/impl/InboundEventProcessingServiceImpl.java:459-491`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1279-1320`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:663-684`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:693-698`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:897-902`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:361-389`
  - `csp-os-yaml/services/csp-capacity-coverage-service/src/main/java/io/wiom/csp/capacity_coverage/application/impl/InboundEventProcessingServiceImpl.java:559-562`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1298-1309`
  - `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:108-121`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:705-708`
  - `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/PickupFlow.kt:75-79`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:925-928`
  - `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:539-545`
  - `customer-java/src/main/java/com/wiom/controller/SecurityDepositController.java:143-149`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1267-1280`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1282-1287`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:942-955`
  - `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:87-95`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:213-271`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:306-322`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:206-209`
  - `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:631-633`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/api/InternalConnectionActionController.java:27`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:225`
  - `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/domain/service/ConnectionGuards.java:29-30`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:426-438`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:500-505`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:872-875`

## steps/06-csp-money.md

**Line 10:** - Asset Custody OS moves the Netbox from awaiting recovery (`CUSTOMER_RECOVERY_PENDING`) to in CSP stock (`IDLE`) or returned (`RETURNED`) and emits *recovery confirmed*. Compensation OS then decid...
**Line 11:** - Asset Custody OS moves the Netbox to lost (`LOST`) with reason not recovered from customer: **Path B**, a flat charge (`CUSTOMER_NONRECOVERY`). [[src: csp-os-yaml/services/csp-compensation-servic...
**Line 12:** - Any other loss reason: **Path A**, an age-band price (`CUSTODY_LOSS`). [[src: csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/Compens...
**Line 13:** - A lost Netbox is found, rescued or reinstalled: a reversal. [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventPr...
**Line 14:** - The CSP's exit reaches S4 or S5. [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:34...
**Line 16:** **Exit:** Payment Settlement OS credits the payout, or Compensation OS decides ₹0. Each charge becomes a due in Payment Settlement OS, in one of six states: open (`PENDING`), disputed (`DISPUTED_PE...
**Line 21:** 1. **Asset Custody OS** confirms the Netbox recovery and names a method. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventP...
**Line 22:** 2. **Compensation OS** pays for a CSP pickup, a customer return or a warehouse return. Internal-team and unknown methods get ₹0. [[src: csp-os-yaml/services/csp-compensation-service/src/main/java/i...
**Line 23:** 3. **Payment Settlement OS** credits the wallet, then deducts from it what the CSP still owes. [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlemen...
**Line 24:** 4. **Path B.** Compensation OS prices ₹200. Payment Settlement OS opens a due and dates it to the first collection date after its cool-off. [[src: csp-os-yaml/services/csp-payment-settlement-servic...
**Line 25:** 5. On that date Payment Settlement OS takes the whole ₹200 from the Security Deposit, or takes nothing and moves the date to the next one. [[src: csp-os-yaml/services/csp-payment-settlement-service...
**Line 26:** 6. **Path A.** Payment Settlement OS takes the price from the wallet. Any rest becomes a loss excess, which it takes from later credits. [[src: csp-os-yaml/services/csp-payment-settlement-service/s...
**Line 35:** | Pickup open | CSP | Reward amount and the ₹200 consequence [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:150-170]] | Reco...
**Line 36:** | Report unable | CSP | ₹200 warning, and that Wiom will handle it [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/ReportUnableSheet.kt:145-15...
**Line 37:** | Scan matches | CSP | Hears that ₹50 is in the wallet [[src: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3241]] [[src: csp-os-yaml/services/csp-gat...
**Line 38:** | Photos approved | CSP | Hears that the amount is in the wallet [[src: wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:566-568]] | Nothing | No payout until Asset Custody OS con...
**Line 39:** | Payout decided | CSP | A wallet credit; a push for the pickup method only [[src: csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.jav...
**Line 40:** | Pickup done | Technician | Pickup complete, no amount [[src: Technician-App/app/src/main/assets/netbox_recovery_labels_hi_en.json:474-489]] | Nothing | Compensation OS credits the CSP, never a Te...
**Line 41:** | Due open | CSP | Only dues that collect on the next date [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/LiabilityServiceI...
**Line 42:** | Collection date | CSP | One push per path per run; top-up requests [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/Reconci...
**Line 43:** | Mark lost | Wiom Ops user | Path A quote; a manual-review notice when type or date is missing [[src: wiom-hub/src/containers/csp-asset/asset-ledger/helper.ts:91-100]] | Confirm with a remark [[sr...
**Line 44:** | Reversal | CSP | A push on the scan route only [[src: csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:654-693]] | Nothing | Ref...
**Line 49:** - **Payout gates.** Method first. Compensation OS checks the window when the recovery start time comes with the event, and skips it otherwise. [[src: csp-os-yaml/services/csp-compensation-service/s...
**Line 50:** - **No posture check.** The recovery payout skips the exited-CSP check that the connection credit runs. [[src: csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_s...
**Line 51:** - **Once per event.** Compensation OS pays once per event, not once per Netbox (ISS-NBREC-115). [[src: csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/a...
**Line 52:** - **Path A price.** Full cost × age-band rate, with a ₹300 floor (code default). [[src: csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/do...
**Line 53:** - **Collection.** Payment Settlement OS collects a Path A or Path B due only in a run on a collection date, once the due's own date has come, after go-live and the cool-off. [[src: csp-os-yaml/serv...
**Line 54:** - **Go-live.** With no go-live date, Payment Settlement OS leaves the due open and undated. It marks a due created before go-live never collectable. [[src: csp-os-yaml/services/csp-payment-settleme...
**Line 55:** - **Two reversal routes.** The scan route takes the newest open or collected due for that Netbox, for any CSP or category, including an earlier reversal's own collected record (ISS-NBREC-16). [[src...
**Line 56:** - **Dispute and review block a reversal.** [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl...
**Line 57:** - **Exit.** At S4 Payment Settlement OS moves the wallet to settling and pays out its balance. [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlemen...
**Line 58:** - **Carry fee.** When Asset Custody OS moves a recovered Netbox to in CSP stock, it opens a fresh carry-fee spell for any Netbox ever deployed, whatever the method (ISS-NBREC-55, -128). [[src: csp-...
**Line 64:** | Recovery payout | no fallback; local ₹50 [[src: csp-os-yaml/services/csp-compensation-service/src/main/resources/application.yml:172]] | Engineering | Payout and reward line | inten...
**Line 65:** | Payout window | 30 days, code default [[src: csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/infrastructure/config/CompensationParameters.java:155]] |...
**Line 66:** | Path B charge | ₹200, code default [[src: csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/infrastructure/config/CompensationParameters.java:152]] | En...
**Line 67:** | Path B shown | no code default [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:254]] | Engineering | Amount shown (ISS-NBREC-53) | intent unknown |
**Line 68:** | Cool-offs, collection dates | no fallback [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:178-180]] | Engineering | When dues collect |...
**Line 69:** | Path A rates, full costs | no fallback [[src: csp-os-yaml/services/csp-compensation-service/src/main/resources/application.yml:196-205]] | Engineering | Path A amount | deliberate |
**Line 70:** | Deposit minimum | ₹20,000, code default [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:186]] | Engineering | Top-up trigger | delibera...
**Line 71:** | CSP go-live date | per CSP, direct database update [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceIm...
**Line 72:** | Collection-run schedule | on (code default) [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:215]] | Engineering | Whether dues collect at all | ...
**Line 73:** | 30-day loss sweep | scheduler flag on (code default) [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:272]] | Engineering | Whether timed Path B starts | intent unkn...
**Line 74:** | Tax register flags | off, code default [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:170-171]] | Wiom Ops team, after the Wiom Financ...
**Line 75:** | States Wiom Ops can mark lost | no fallback [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/resources/applica...
**Line 80:** - **Exceptions.** For a deposit under ₹200, Payment Settlement OS moves the due to each next date, with no cap or escalation (ISS-NBREC-50). [[src: csp-os-yaml/services/csp-payment-settlement-servi...
**Line 82:** - **Half-done.** A Blocked-pickup correction re-opens recovery but requests no reversal of the first charge (ISS-NBREC-11). [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wi...
**Line 84:** - **Failure.** If nothing calls the collection run or the loss sweep, no timed Path B starts and no due collects. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/ass...
**Line 85:** - **Who handles what's left.** Manual-review dues: code flags them for the Wiom Finance team, but no tool exists. [[src: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/cs...
**Line 102:** - **Precedents:** `installation-payout-credit` checks posture; the recovery payout does not. `wallet-posture-ladder` holds money on fraud; this payout skips it. `liability-dispute` names a dispute ...
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/infrastructure/persistence/RecoverableDueEntity.java:81`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/db/migration/V70__loss_settlement_cadence_and_recovery_fields.sql:28`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1004`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:954-955`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:432-443`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:55`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:517`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:428-430`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1208-1212`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/infrastructure/persistence/RecoverableDueEntity.java:81`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:581-597`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:562`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1173-1180`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/WalletServiceImpl.java:1415-1440`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:187-193`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:354-362`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/api/BatchTriggerController.java:100`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/api/TaskController.java:39`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1022-1048`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:999-1015`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/BlockedPickupCorrectionServiceImpl.java:131-142`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:94`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1013`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/domain/service/CustodyLossPricingCalculator.java:54-58`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1039-1050`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1338`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:943`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:281`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1103-1114`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/infrastructure/persistence/RecoverableDueRepository.java:97-100`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1124-1146`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1140`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/api/AdhocAdjustmentProgramRefController.java:26-40`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1081`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:1166`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1167-1188`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:980-984`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:448-452`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1161-1166`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:349-362`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:980-984`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/domain/model/RecoveryMethod.java:19-21`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1022-1036`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/WalletServiceImpl.java:809-838`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/InboundEventProcessingServiceImpl.java:982-1015`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:557-597`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:456-502`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:272`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:232-234`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:643-665`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:215`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:178-180`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:186`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/LiabilityServiceImpl.java:207-215`
  - `wiom-hub/src/containers/csp-asset/asset-ledger/helper.ts:91-100`
  - `wiom-hub/src/api/csp-asset-custody-service.ts:78-86`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1503-1505`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1181-1187`
  - `csp-os-yaml/services/csp-compensation-service/src/main/resources/application.yml:196-205`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/infrastructure/config/CompensationParameters.java:152`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:254`
  - `csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:288-290`
  - `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/infrastructure/config/CompensationParameters.java:155`
  - `wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:566-568`
  - `Technician-App/app/src/main/assets/netbox_recovery_labels_hi_en.json:474-489`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:150-170`
  - `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/service/NbrecRecoveryRewardEnricher.java:44-52`
  - `csp-os-yaml/services/csp-compensation-service/src/main/resources/application.yml:172`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/ReportUnableSheet.kt:145-156`
  - `wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:218-221`
  - `csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:654-693`
  - `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3241`
  - `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:573`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:325`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:170-171`

## steps/07-customer-refund.md

**Line 9:** - **Entry:** the customer profile service creates a customer SD order as created (`CREATED`). [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/Securit...
**Line 10:** - **Order states** (customer profile service): created; waiting for UPI (`ROUTER_PICKED_BUT_NO_UPI`); processing (`PROCESSING`); paid (`SUCCESSFUL`); failed (`FAILED`); closed (`CLOSED`). [[src: cu...
**Line 11:** - **Exit, paid:** the legacy pickup record closes as picked (`ROUTER_PICKED`), then the payout succeeds. [[src: customer-java/src/main/java/com/wiom/service/impl/TicketService.java:297-343; custome...
**Line 13:** - In repo config, recovery on the CSP platform (cards 3, 4, 8) does not feed it. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:148-151; customer-java/src/...
**Line 19:** 1. The customer chooses home pickup or self-drop and gives a UPI ID; the app checks it with the payments service. [[src: CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/Ren...
**Line 20:** 2. The customer profile service has the customer backend raise the pickup (card 1), then builds the order and schedules late-fee step-ups. [[src: customer-profile-service/src/main/java/com/wiom/pla...
**Line 22:** 4. The legacy pickup record closes as picked, from the legacy task side or a Wiom CX user's Kapture resolution. [[src: tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:12...
**Line 23:** 5. The customer backend frees the Netbox in the Netbox remote service, revokes autopay, marks the customer `REMOVED`, schedules archival, and calls the refund step, ignoring its failure. [[src: customer...
**Line 24:** 6. With no UPI ID, the customer profile service moves the order to waiting for UPI and sends an add-UPI message. [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/s...
**Line 25:** 7. The customer backend relays the payout result from the payments service. [[src: payments-service/src/main/java/com/wiom/payments/application/webhook/RazorpayWebhookHandler.java:115-120, 255-262;...
**Line 33:** | Return request | Customer | Deposit, charges, refund; self-drop promises the full deposit [[src: CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/strings/RenewalStrings.k...
**Line 35:** | Step-up | Customer | A step-up message | Nothing new | Fee from the customer's current config [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/Secur...
**Line 37:** | Kapture resolution | Wiom CX user | The Kapture copy of the legacy record | Resolve as `Router Picked`, `Customer Recovered` or unresolved [[src: tickets-service-net/i2e1-tickets/Tickets/Controll...
**Line 38:** | Picked, no UPI ID | Customer | An add-UPI message; the app shows an open return and offers recharge [[src: customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1121-1123, 1145...
**Line 39:** | Payout requested, then paid | Customer | Refund started, then paid [[src: CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:709-710]] | Nothing; once ...
**Line 40:** | Payout failed | Customer | Nothing; internet shown active [[src: CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:705-712]] | Nothing; the backend re...
**Line 41:** | Detached, no open order | Customer | Refund shown completed; recharge blocked [[src: customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1117-1120]] | Nothing | Nothing paid ...
**Line 42:** | Hub review | Wiom Hub user (team UNKNOWN) | Amounts, UPI flag, order status, legacy "CSP collected" flag [[src: wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.t...
**Line 48:** - **Amount:** deposit − late fee − pickup charge; self-drop removes the pickup charge. [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDeposi...
**Line 49:** - **Late fee:** starts at 0 unless a tier starts at day 0. [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:211-212, 9...
**Line 50:** - **Payout:** above ₹0 and at most ₹500, unsplit (ISS-NBREC-23). [[src: payments-service/src/main/java/com/wiom/payments/application/usecase/PayoutValidationService.java:62-79]] The payments servic...
**Line 51:** - **Order writes:** the refund step and payout results overwrite the order whatever its status (ISS-NBREC-25, ISS-NBREC-64). [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondati...
**Line 52:** - **Closing:** every successful plan activation closes any open order, paid or not. [[src: customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:592-598; customer-profile-ser...
**Line 53:** - **Release:** in the customer backend, only a close as picked releases the refund. [[src: customer-java/src/main/java/com/wiom/service/impl/TicketService.java:297]] `RECOVERED` (here: the customer...
**Line 54:** - **Caller checks:** the customer profile service checks no caller identity, and only a UPI ID's format (ISS-NBREC-146); protection rests on the customer gateway (UNKNOWN). [[src: customer-profile-...
**Line 60:** | Pickup charge, late-fee tiers | Polygon config [[src: polygon/src/main/java/com/wiom/polygon/polygon_service/entities/SecurityDepositConfig.java:29-56]] | Polygon config API; caller...
**Line 61:** | Payout cap | ₹500 (code default, a constant) | Code release | The payments service refuses larger amounts | Cap `deliberate` (a comment calls it a business decision); value `intent unknown` [[src...
**Line 62:** | Per-customer payout checks | Removed in code (ISS-NBREC-69 (Critical)) | Code release | Wiom can pay one customer twice | `intent unknown` [[src: payments-service/src/main/java/com/wiom/payments/...
**Line 63:** | Closing rules | Any plan activation closes; an active-plan cancel closes with no refund | Code release | A recharge forfeits an owed refund | Both `deliberate` (code comments); `intent unknown` f...
**Line 64:** | Detached-Netbox rule | Lookup error = attached; no result = detached | Code release | Drives the refund-completed status | Error path `deliberate` (a comment); no-result path `intent unknown` [[s...
**Line 65:** | Archival delay | 30 min (code default) | Config | When the customer backend archives the customer; the effect on add-UPI is UNKNOWN | `intent unknown` [[src: customer-java/src/main/...
**Line 71:** - **No payable order.** The customer profile service raises the pickup before building the order; a failed build strands the pickup (ISS-NBREC-32 (Critical)). [[src: customer-profile-service/src/ma...
**Line 72:** - **Picked doesn't arrive.** A recovery only the CSP platform sees refunds nobody and leaves the customer not `REMOVED` (ISS-NBREC-27). A failed legacy Netbox lookup skips all picked handling (ISS-...
**Line 73:** - **Payout failure.** A refused request writes failed, then the transaction rolls it back; on the add-UPI path it loses the new UPI ID too (ISS-NBREC-24). [[src: customer-profile-service/src/main/j...
**Line 74:** - **Clashing updates:** a late result reopens a closed order (ISS-NBREC-64); the lapse path reprices a self-drop (ISS-NBREC-30 (Critical)) [[src: customer-profile-service/src/main/java/com/wiom/pla...
**Line 82:** - **CSP:** no work or money here, though a self-drop still raises a CSP pickup at the CSP's address (ISS-NBREC-80). [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_servic...
**Line 84:** - **Audit:** the order keeps no status history or waiver author; its paid time survives a flip to failed. [[src: customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/...
**Line 96:** - **Card 1** creates the order. On the lapse path, two services each send a pickup and a deactivation request; the legacy tickets service keeps one open record. [[src: customer-java/src/main/java/com/wiom/s...
**Line 97:** - **Cards 3, 4, 8:** TAS emits a customer-addressed recovery event on all three completion paths; in repo config only Asset Custody OS subscribes. [[src: csp-os-yaml/services/csp-tas-service/src/ma...
**Line 101:** - **Install security fee payment** picks the deposit config by location; the refund reads the config id on the customer. [[src: customer-java/src/main/java/com/wiom/client/polygon/PolygonClient.jav...
**Line 102:** - **CSP wallet withdrawal** retries a failed payout once (code default on), then reverses the debit with a reason; the refund does neither. [[src: csp-os-yaml/services/csp-payment-set...
**Line 103:** - **Asset Custody OS's recovery-confirmed event** fires when the Netbox reaches CSP stock and names the connection, not the customer. [[src: csp-os-yaml/services/csp-asset-custody-service/src/main/...
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:216-223`
  - `polygon/src/main/java/com/wiom/polygon/polygon_service/entities/SecurityDepositConfig.java:36-43`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:198-214`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/event/outbound/DeviceRecoveryConfirmed.java:8-25`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:917-920, 1459-1478`
  - `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/RazorpayWebhookService.java:114-118, 206-235; csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:238`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:165-167, 241-244`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/controller/SecurityDepositController.java:19-164; customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/validation/ValidationUtils.java:42-52`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:138-175; customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:166-167; tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:306-320`
  - `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:211-218; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:271-291; csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:148-151`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupCompletionService.java:39-84`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:111-138`
  - `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:243`
  - `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:592-598; customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:937-955`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:105-155, 186-283`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:225-247`
  - `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/CustomerProfileApiService.kt:25-28`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:105-145; customer-java/src/main/java/com/wiom/service/processor/CustomerEventR15Processor.java:89; customer-java/src/main/java/com/wiom/service/processor/CustomerEventR25Processor.java:99`
  - `customer-java/src/main/java/com/wiom/service/impl/TicketService.java:297-343; customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:1459-1468`
  - `customer-java/src/main/java/com/wiom/client/polygon/PolygonClient.java:81-83; customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:184-205`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:211-212, 989-997`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:95, 767-786`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:888-919`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:165-181`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:132; customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/validation/ValidationUtils.java:37`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/repository/SecurityDepositOrderRepository.java:17-18`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/enums/SecurityDepositStatus.java:3-10`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:335-341, 1457-1478`
  - `payments-service/src/main/java/com/wiom/payments/application/webhook/RazorpayWebhookHandler.java:217-222, 258-261`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:426-433, 465-513`
  - `payments-service/src/main/java/com/wiom/payments/application/usecase/PayoutValidationService.java:62-79`
  - `payments-service/src/main/java/com/wiom/payments/application/usecase/PayoutService.java:71-77, 93-124`
  - `customer-java/src/main/java/com/wiom/service/impl/TicketService.java:290-294`
  - `customer-java/src/main/java/com/wiom/service/impl/TicketService.java:297`
  - `tickets-service-net/i2e1-tickets/Tickets/Services/TicketService.cs:83, 2212-2232, 2294-2305; tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:353-355`
  - `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:148-151; customer-java/src/main/java/com/wiom/controller/RouterPickupController.java:25`
  - `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:388-389`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:165-259, 1096-1163`
  - `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:130-138`
  - `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:121-123; tickets-service-net/i2e1-tickets/Tickets/Controllers/v1/KaptureTicketController.cs:1333-1346; tickets-service-net/i2e1-tickets/Tickets/Services/TicketService.cs:1110-1113, 1160-1175`
  - `customer-java/src/main/java/com/wiom/service/impl/TicketService.java:297-343`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:343-377`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:380-418`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:465-515`
  - `payments-service/src/main/java/com/wiom/payments/application/webhook/RazorpayWebhookHandler.java:115-120, 255-262; customer-java/src/main/java/com/wiom/config/RabbitMQConsumerConfig.java:105-131`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:1459-1478`
  - `customer-java/src/main/java/com/wiom/config/CustomerConfigurationProperties.java:55`
  - `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:592; customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:237-238`
  - `customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1117-1120`
  - `customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1091-1107`
  - `wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:350-479`
  - `wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:377-425`
  - `wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:75-80, 290-294, 350`
  - `tickets-service-net/i2e1-tickets/Tickets/Controllers/v1/KaptureTicketController.cs:1292, 1335-1346`
  - `tickets-service-net/i2e1-tickets/Tickets/Controllers/v1/KaptureTicketController.cs:1333-1334, 1352`
  - `payments-service/src/main/java/com/wiom/payments/domain/model/PayoutPolicy.java:8, 19-24`
  - `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:705-712`
  - `CustomerApp-KOTLIN/core/model/src/main/java/com/wiom/core/model/RenewalModels.kt:279-284; customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:452-460`
  - `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:709-710`
  - `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:2030-2036`
  - `payments-service/src/main/java/com/wiom/payments/application/usecase/PayoutValidationService.java:48-51`
  - `customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1121-1123, 1145-1147; CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:705-709; CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:186-187`
  - `customer-java/src/main/java/com/wiom/service/impl/CustomerStateService.java:205-207; CustomerApp-KOTLIN/core/model/src/main/java/com/wiom/core/model/RenewalModels.kt:272-273; CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:238-243`
  - `polygon/src/main/java/com/wiom/polygon/polygon_service/entities/SecurityDepositConfig.java:29-56`
  - `polygon/src/main/java/com/wiom/polygon/polygon_service/controller/securitydeposit/SecurityDepositConfigController.java:65; polygon/src/main/java/com/wiom/polygon/polygon_service/services/securitydeposit/SecurityDepositConfigService.java:134-201, 341-344`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:963-966`
  - `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/strings/RenewalStrings.kt:921`
  - `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:80-95`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:216-223`
  - `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterPickupSummaryScreen.kt:53`
  - `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:788-815`

## steps/08-after-recovery.md

**Line 7:** **Entry.** The Netbox has left awaiting recovery (`CUSTOMER_RECOVERY_PENDING`). Asset Custody OS holds it in one of four states. [[src: csp-asset-custody-service/.../domain/service/NetboxCustodySta...
**Line 8:** - **In CSP stock (`IDLE`):** a scan or a Wiom Ops photo approval completed the pickup (stages 3, 4). [[src: csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:65-66]]
**Line 9:** - **Awaiting hand-back (`RETRIEVAL_PENDING`):** raised by the CSP, a carry-fee cap recall, a self-drop accept, or exit offboarding. [[src: csp-asset-custody-service/.../application/impl/CustodyStat...
**Line 10:** - **Lost (`LOST`)** or **written off (`WRITTEN_OFF`)**. [[src: csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:627-639, :669-686]]
**Line 13:** - **Returned (`RETURNED`, terminal).** The warehouse logs a return; the bridge relays it per Netbox; Asset Custody OS accepts it from any state. [[src: csp-bridge-service/.../rabbitmq/InventoryDevi...
**Line 14:** - **Redeployed.** An install on a new connection moves the Netbox to deployed (`DEPLOYED`). [[src: csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:372-412]] Th...
**Line 15:** - **Late handover.** Asset Custody OS calls move a lost Netbox to late-recovery hold (`RECOVERY_HOLD`), then returned, closing no connection; no readable code makes them (ISS-NBREC-163). [[src: csp...
**Line 19:** 1. **Asset Custody OS** holds the recovered Netbox in CSP stock and opens a carry-fee spell where eligible. [[src: csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.j...
**Line 20:** 2. **The CSP** redeploys, holds, or raises a return. **Asset Custody OS** moves a return to awaiting hand-back, marks the CSP as starter, and pauses carry fee. [[src: csp-asset-custody-service/.../...
**Line 21:** 3. **Asset Custody OS** emits return-requested. No readable service consumes it. [[src: csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:305-307]]
**Line 22:** 4. **A collector** takes the Netbox. The CSP app calls them a "Wiom agent"; who they are and who schedules them is UNKNOWN. [[src: wiom-csp-app/feature/netbox/.../ui/components/AgentVisitSheet.kt:8...
**Line 23:** 5. **The warehouse** logs it as by-CSP (`RETURNED_BY_PARTNER`) or by-RA (`RETURNED_BY_RA`). **The inventory system** clears its links and sets `IN_WAREHOUSE`. [[src: inventory-service/.../services/...
**Line 24:** 6. **The inventory system** publishes one message per batch; **the bridge** calls Asset Custody OS once per Netbox. [[src: inventory-service/.../services/impl/InventoryServiceImpl.java:457, :512; c...
**Line 25:** 7. **Asset Custody OS** moves the Netbox to returned, sets the returner, flags anomalies, closes carry fee and the custody episode. [[src: csp-asset-custody-service/.../application/impl/CustodyStat...
**Line 26:** 8. **Asset Custody OS** emits device-returned for the current, else last, connection. **Connection Lifecycle OS** deactivates it from any state. [[src: csp-asset-custody-service/.../application/imp...
**Line 27:** 9. **Asset Custody OS** can re-dispatch a returned Netbox on a stock order, in a new episode (via `WIOM_INVENTORY`). [[src: csp-asset-custody-service/.../application/impl/DeviceOrderServiceImpl.jav...
**Line 33:** | (a) Netbox lands in stock | CSP, Admin | Stock, shown like never-installed stock [[src: csp-gateway-service/.../netbox/service/NetboxStateProjection.java:27-28, :41-43]] | Redeploy, hold, return,...
**Line 34:** | (a) CSP raises a return | CSP | Days left on the custody window; a loss warning [[src: wiom-csp-app/feature/netbox/.../ui/DeviceDetailScreen.kt:1069-1086; csp-asset-custody-service/.../applicatio...
**Line 35:** | Cap recall | CSP | A date 7 days from start, no days left [[src: csp-gateway-service/.../netbox/service/NetboxFacadeService.java:876-881, :1170-1174]] | Nothing | Loss clock is the custody window...
**Line 36:** | (c) Exit S5 | CSP | An exit-stage push [[src: csp-notification-service/.../inbound/InboundEventController.java:778-781]]; Netboxes look like plain returns | Cancel, where stale data allows (ISS-N...
**Line 38:** | (b) Return logged | CSP | No push, even for an awaiting-recovery payout [[src: csp-compensation-service/.../impl/CompensationEventProcessingServiceImpl.java:1059-1060; csp-notification-service/.....
**Line 40:** | (d) Hand-back timeout | CSP | Nothing until the deduction posts [[src: csp-notification-service/.../inbound/InboundEventController.java:940-944]] | Revert, or scan | Lost, Path A | Learns at dedu...
**Line 41:** | Any time | Wiom Ops team | Asset Ledger: Netbox, CSP, state, days in state [[src: wiom-hub/src/containers/csp-asset/asset-ledger/AssetLedgerTable.tsx:34-98]] | Mark lost [[src: wiom-hub/src/conta...
**Line 45:** - **Accept-all.** Asset Custody OS accepts a return from every state but returned; it flags, never rejects. [[src: csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:137-154]]
**Line 46:** - **Returner.** By-CSP means the CSP; by-RA means a third-party logistics returner (`3PL`); a missing or unknown type counts as the CSP. [[src: csp-asset-custody-service/.../application/impl/Custod...
**Line 47:** - **Disposition and flags.** A CSP return closes the episode as returned, a 3PL return as lost. [[src: csp-asset-custody-service/.../domain/model/LiabilityDisposition.java:25-31]] 3PL from lost fla...
**Line 48:** - **Money.** From awaiting recovery, Compensation OS pays the recovery payout if inside the recovery window (30 days, code default), whoever returned it. [[src: csp-asset-custody-service/.../applic...
**Line 49:** - **Inventory system.** By-CSP raises the CSP's eligible stock limit when the earlier status allows; by-RA logs a loss against the CSP. [[src: inventory-service/.../services/impl/InventoryServiceIm...
**Line 50:** - **Hand-back timeout (d).** A sweep moves Netboxes past the window to lost, reason `RETRIEVAL_TIMEOUT`, priced Path A. It checks state and start date only. [[src: csp-asset-custody-service/.../app...
**Line 51:** - **Write-off.** A second sweep picks the same Netboxes on its own window. [[src: csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:669-676]] Payment Settlement OS posts a...
**Line 52:** - **Cancel.** A CSP can cancel a CSP-started return while awaiting hand-back; Asset Custody OS checks the starter type, not which CSP, then restores the earlier state and resumes carry fee. [[src: ...
**Line 53:** - **Cap recall.** At the carry-fee cap, Asset Custody OS recalls stock as a system return; a paused CSP return reaching the cap becomes one too. [[src: csp-asset-custody-service/.../application/imp...
**Line 54:** - **Exit (c).** At S5, Asset Custody OS moves every Netbox with a legal move, deployed included, to awaiting hand-back. It skips awaiting recovery, lost and written off. [[src: csp-asset-custody-se...
**Line 55:** - **Connection end.** Connection Lifecycle OS's timer finaliser: removed in code. Its completion route accepts one type, which nothing sends. [[src: csp-connection-lifecycle-service/.../infrastruct...
**Line 56:** - **Free stock.** At 10 in-stock Netboxes of a type (prod yml), ordering puts the CSP on the hoarding path. [[src: csp-asset-custody-service/.../application/impl/ProvisioningEngineImpl.java:92, :12...
**Line 62:** | Hand-back window `max-retrieval-window-days` | no code default [[src: csp-asset-custody-service/src/main/resources/application.yml:209]] | Engineering | Hand-back → lost | intent un...
**Line 63:** | Write-off window `write-off-window-days` | no code default [[src: csp-asset-custody-service/src/main/resources/application.yml:205]] | Engineering | Hand-back → written off | intent...
**Line 64:** | Shown date `retrieval-deadline-days` | 7, code default [[src: csp-gateway-service/src/main/resources/application.yml:291]] | Engineering | Recall date shown | intent unknown |
**Line 65:** | Carry Fee Idle Days Threshold `idle-threshold-days` | 7, code default [[src: csp-asset-custody-service/src/main/resources/application.yml:171]] | Engineering | When stock costs | deliberate |
**Line 66:** | Carry-fee cap `carry-fee-hard-cap` | 25, code default [[src: csp-asset-custody-service/src/main/resources/application.yml:172]] | Engineering | Cap, then recall | deliberate |
**Line 67:** | Free-stock threshold | per type, no code default [[src: csp-asset-custody-service/src/main/resources/application.yml:243-245]] | Engineering | Hoarding path | deliberate |
**Line 68:** | Unknown returner = CSP | rule [[src: csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:493]] | Engineering | Payout, disposition | deliberate (comment: "defensive") |
**Line 69:** | No charge reversal on return | rule [[src: csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:145]] | Engineering | Charges stand | deliberate for 3PL; accidental for CSP...
**Line 70:** | Retrieval only at S5 | rule [[src: csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:328]] | Engineering | Exit hand-back start | deliberate (comment) |
**Line 74:** - **Exceptions.** A Netbox redeployed before a return leaves its old connection pending deactivation forever. A recharge revives a recovered connection; a later return cuts it (ISS-NBREC-07). A Net...
**Line 75:** - **Abuse that works today.** A past holder can start a return of another CSP's Netbox; nothing compares caller and holder (ISS-NBREC-191). [[src: csp-asset-custody-service/.../application/impl/Cus...
**Line 76:** - **Half-done states.** The bridge and the inventory system's publish both log and drop a failure, no retry. [[src: csp-bridge-service/.../rabbitmq/InventoryDeviceReturnedConsumer.java:35-37; inven...
**Line 78:** - **Failure and recovery.** A dropped return needs a manual confirm-return; no Hub screen calls it. [[src: csp-asset-custody-service/.../api/CustodyStateController.java:150-158]] If nothing calls t...
**Line 79:** - **Who handles what's left.** Collection visits: UNKNOWN. A wrongful-pickup cut of live service: **nobody**; only a log line claims a follow-up. [[src: csp-connection-lifecycle-service/.../applica...
  - `csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:58-79, :90-96, :113-116`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:277-280; csp-gateway-service/.../netbox/service/NetboxFacadeService.java:1263-1268`
  - `csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:137-154`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:277-292, :1041-1052, :2003-2017; csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:326-347`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:2363-2385`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:1993-2017, :2072-2084`
  - `csp-connection-lifecycle-service/.../infrastructure/scheduling/ConnectionTimeoutScheduler.java:116-135; csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:890-891`
  - `csp-asset-custody-service/.../domain/model/LiabilityDisposition.java:25-31`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:501-512`
  - `csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:342-344`
  - `csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:338-345`
  - `csp-payment-settlement-service/.../impl/InboundEventProcessingServiceImpl.java:353-362; csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:195-210`
  - `csp-asset-custody-service/.../api/CustodyStateController.java:150-158`
  - `csp-asset-custody-service/.../application/impl/ProvisioningEngineImpl.java:92, :122-124; csp-asset-custody-service/src/main/resources/application.yml:243-245`
  - `csp-bridge-service/.../rabbitmq/InventoryDeviceReturnedConsumer.java:35-37; inventory-service/.../application/MessageProducer.java:27-33`
  - `inventory-service/.../application/InventoryRequestDomainEventListener.java:69-72; csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:339-343`
  - `csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:166-169`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:627-655`
  - `csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:65-66`
  - `inventory-service/.../services/impl/InventoryServiceImpl.java:445-455, :492-510`
  - `inventory-service/.../services/impl/InventoryServiceImpl.java:601-624`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:1163-1170, :1193-1236; csp-asset-custody-service/.../api/CustodyStateController.java:191-210`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:627-639, :669-686`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:445-452; csp-compensation-service/.../impl/CompensationEventProcessingServiceImpl.java:1039-1047`
  - `csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:145`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:382, :690, :2024; csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:352, :412`
  - `csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:372-412`
  - `csp-connection-lifecycle-service/.../infrastructure/scheduling/ConnectionTimeoutScheduler.java:116-135`
  - `csp-bridge-service/.../rabbitmq/InventoryDeviceReturnedConsumer.java:32-37; csp-asset-custody-service/.../api/CustodyStateController.java:150-158; csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:120-123, :148-154`
  - `csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:1417-1462`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:478-495`
  - `csp-bridge-service/.../adapter/csp/AssetCustodyClient.java:83-92; csp-bridge-service/.../rabbitmq/InventoryDeviceReturnedConsumer.java:26; inventory-service/.../application/Event.java:30`
  - `csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:1484-1488`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:669-676`
  - `csp-payment-settlement-service/.../impl/InboundEventProcessingServiceImpl.java:244-253; csp-payment-settlement-service/.../impl/DepositServiceImpl.java:229-255`
  - `csp-asset-custody-service/.../api/BatchTriggerController.java:75-89`
  - `csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:946-955`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:277-296`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:305-307`
  - `wiom-csp-app/feature/netbox/.../ui/components/AgentVisitSheet.kt:84-85`
  - `inventory-service/.../services/impl/PyropsServiceImpl.java:100-113; inventory-service/.../services/impl/InventoryServiceImpl.java:536-556`
  - `inventory-service/.../services/impl/InventoryServiceImpl.java:457, :512; csp-bridge-service/.../rabbitmq/InventoryDeviceReturnedConsumer.java:32-37`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:345-468`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:367-369, :439-443; csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:1430-1462`
  - `csp-asset-custody-service/.../application/impl/DeviceOrderServiceImpl.java:305-312; csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:104-108, :156-170`
  - `wiom-csp-app/feature/netbox/.../ui/DeviceDetailScreen.kt:1069-1086; csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:2336-2342`
  - `csp-gateway-service/.../netbox/service/ActionWindowBuilder.java:117-125`
  - `csp-gateway-service/.../netbox/service/NetboxStateProjection.java:27-28, :41-43`
  - `csp-asset-custody-service/.../persistence/NetboxCustodyRepository.java:295-296`
  - `csp-compensation-service/.../impl/CompensationEventProcessingServiceImpl.java:1059-1060; csp-notification-service/.../translate/EventTranslator.java:286-291`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:811-814`
  - `csp-notification-service/.../inbound/InboundEventController.java:778-781`
  - `csp-notification-service/.../inbound/InboundEventController.java:940-944`
  - `wiom-hub/src/containers/csp-asset/asset-ledger/AssetLedgerTable.tsx:34-98`
  - `wiom-hub/src/containers/csp-asset/asset-ledger/helper.ts:11`
  - `csp-gateway-service/.../netbox/service/NetboxFacadeService.java:876-881, :1170-1174`
  - `csp-asset-custody-service/src/main/resources/application.yml:172`
  - `csp-asset-custody-service/src/main/resources/application.yml:171`
  - `csp-asset-custody-service/src/main/resources/application.yml:243-245`
  - `csp-asset-custody-service/src/main/resources/application.yml:209`
  - `csp-asset-custody-service/.../domain/service/NetboxCustodyStateMachine.java:145`
  - `csp-asset-custody-service/.../application/impl/InboundEventProcessingServiceImpl.java:328`
  - `csp-gateway-service/src/main/resources/application.yml:291`
  - `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:493`
  - `csp-asset-custody-service/src/main/resources/application.yml:205`

## Round 2 (2026-10-02) · evidence for new and changed claims

Paths under the snapshot `src/`. CPS = customer-profile-service/src/main/java/com/wiom/plan_recommondation_service.

- **ISS-NBREC-250 (caller checks):** CPS pom.xml (no security starter); CPS controller/SecurityDepositController.java:27-54, 72-85, 213-223; CPS service/impl/SecurityDepositServiceImpl.java:465-513, 381-398; CPS validation/ValidationUtils.java:25-55; customer-java/src/main/java/com/wiom/controller/RouterPickupController.java:25-51; customer-java/.../service/impl/RouterPickupCompletionService.java:40-84; customer-java/.../config/WebConfig.java:46-92; CustomerApp-KOTLIN/core/network/.../AppConfig.kt:93-96, NetworkModule.kt:197-199.
- **ISS-NBREC-251 (exit starts):** csp-os-yaml/services/csp-exit-service/.../application/impl/ExitServiceImpl.java:182, 355, 858; csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:806-874, 1290; ConnectionGuards.java:26, 29-30; csp-asset-custody-service/.../InboundEventProcessingServiceImpl.java:46-112; customer-java/.../service/impl/RouterPickupService.java:76-182 (only writer of legacy record and order).
- **ISS-NBREC-54 (mismatch sources):** csp-asset-custody-service/.../InboundEventProcessingServiceImpl.java:656-660, 703-736, 886-900; NetboxCustodyMigrationService.java:33, 61; csp-connection-lifecycle-service ConnectionMigrationService.java:28-31, 50; CL InboundEventProcessingServiceImpl.java:1144, 1304-1340.
- **ISS-NBREC-63 (member check scope):** csp-tas-service/.../netbox_recovery/domain/service/CandidateGuards.java:41-131; application/impl/CandidateCommandServiceImpl.java:62, 89-93, 152, 191, 237-254.
- **ISS-NBREC-72 / 147:** CustomerApp-KOTLIN/feature/chat/.../navigation/ChatNavGraph.kt:186, 231-246; customer-java/.../service/impl/CustomerServiceV2.java:76-80, 1014-1156; CPS SecurityDepositServiceImpl.java:112-138, 529-548.
- **ISS-NBREC-70 / 85 (step-up scope):** CustomerApp-KOTLIN RouterRecoveryUpiViewModel.kt:74-92; core/data/.../RenewalRepository.kt:510-523; CPS SecurityDepositServiceImpl.java:212, 237, 753-865; customer-java RouterPickupService.java:130-138.
- **ISS-NBREC-140:** CPS SecurityDepositServiceImpl.java:175-185, 789-807; customer-java/.../controller/SecurityDepositController.java:38-106; CoreTrumService.java:106-135.
- **ISS-NBREC-142:** customer-java RouterPickupController.java:43, 77-78; TicketService.java:287-347; tickets-service-net TicketService.cs:1117-1175.
- **ISS-NBREC-69 / 64 / 25 / 66:** CPS SecurityDepositServiceImpl.java:73-162, 335-434, 937-961, 1432-1480; payments-service .../PayoutValidationService.java:41-52; .../PayoutService.java:60-137; customer-java InternetPlanProcessor.java:592-598; TicketService.java:290-336; ChatNavGraph.kt:186-187; ChatViewModel.kt:2030-2037.
- **ISS-NBREC-10 / 191 (declare loss):** csp-gateway-service .../NetboxController.java:251-258, 312-322; NetboxFacadeService.java:1479-1513; csp-asset-custody-service CustodyStateServiceImpl.java:84-121, 229-273, 932-938; csp-compensation-service CompensationEventProcessingServiceImpl.java:1140, 1160-1204; TAS InboundEventProcessingServiceImpl.java:176-195.
- **ISS-NBREC-11 / 112 (Blocked pickup):** csp-asset-custody-service BlockedPickupCorrectionServiceImpl.java:72-142, 174-191; CustodyStateServiceImpl.java:1334-1384, 1581-1646; infrastructure/client/TasProvisioningClient.java:45-61; infrastructure/config/EventBridgeTaskScheduler.java:25-28; application.yml:272.
- **ISS-NBREC-55 (latent):** csp-asset-custody-service CarryFeeLifecycleServiceImpl.java:35-51; InboundEventProcessingServiceImpl.java:930-955; InboundEventController.java:160-168; application.yml:149-151.
- **Report unable charges the holder:** csp-asset-custody-service InboundEventProcessingServiceImpl.java:783-852 (cspId from entity at :805; no lost actor); CustodyStateServiceImpl.java:252, 642, 1523, 1944.
- **ISS-NBREC-123 / card 5 write-off reversal:** csp-payment-settlement-service .../InboundEventProcessingServiceImpl.java:244-253, 1078, 1090-1095; DepositServiceImpl.java:229-271.
- **Manual review tag:** csp-payment-settlement-service InboundEventProcessingServiceImpl.java:1136-1147, 1279-1293.
- **ISS-NBREC-188 (exit money race):** csp-asset-custody-service InboundEventProcessingServiceImpl.java:305-394; CustodyStateServiceImpl.java:627-665; csp-payment-settlement-service ReconciliationServiceImpl.java:187-192; WalletServiceImpl.java:1456-1479.
- **ISS-NBREC-115:** csp-compensation-service CompensationEventProcessingServiceImpl.java:1012-1013; application.yml:141-143; csp-asset-custody-service InboundEventProcessingServiceImpl.java:925-928; NetboxCustodyEntity.java:226.
- **Gateway batch routes:** csp-gateway-service/src/main/resources/application.yml:80-120, 337-344, 362-366; InternalTaskAuthFilter.java:35-61; csp-asset-custody-service api/BatchTriggerController.java:83, 100-121.
- **Timer bindings (four clocks):** csp-asset-custody-service AssetCustodyParameters.java:139, 187, 198-202; application.yml:205, 209, 215-216; csp-tas-service application.yml:466; NbrecParameters.java:40; csp-compensation-service CompensationParameters.java:153-155; CompensationEventProcessingServiceImpl.java:1039-1049.
- **Photo completion:** csp-tas-service VerificationCallbackServiceImpl.java:91-166; CandidateStateMachine.java:78-87; InternalNbrecQueryController.java:108-131.
- **IVR flag:** ivr-service/src/main/resources/application.yml:198-199 (no fallback).
- **ISS-NBREC-78 (skipped ids published):** inventory-service .../InventoryServiceImpl.java:426-520, 536-566, 601+; csp-asset-custody-service CustodyStateServiceImpl.java:327-420, 2163-2166.
- **Visibility OS projection:** csp-visibility-service application.yml:146-158; api/InboundEventController.java:174-187; application/impl/InboundEventProcessingServiceImpl.java:205-229, 350-377; CspViewController.java:50-55; OpsViewController.java:31-90.
- **R15 re-arm:** customer-java InternetPlanProcessor.java:848-876; CustomerEventT24Processor.java:85-116; CustomerEventR7Processor.java:74-97; CustomerEventR11Processor.java:74-103; EventSchedulerService.java:37-61.

## Round 3 (2026-10-02)

- **ISS-NBREC-93 / card 02 §3 (b):** wiom-csp-app feature/home/.../ui/drilldowns/pickup/PickupDrilldownContent.kt:251-268, 276-299; .../ui/TaskDrilldownScreen.kt:449-458; HomeViewModel.kt:3202-3249; gateway home/service/HomeFacadeService.java:460-464; NbrecStateSynthesizer.java:37-51; TAS CandidateGuards.java:116.
- **ISS-NBREC-178 / ISS-NBREC-100 (fifth decider):** gateway feed/service/HomeFeedService.java:305-330, 487, 530-566, 681-686; TAS TasParameters.java:30; Technician-App core/network/.../HomeApiService.kt:17; wiom-csp-app core/network/.../HomeApiService.kt:34.
- **Card 02 §1 (ISS-NBREC-238):** wiom-csp-app HomeViewModel.kt:1988-1990; TAS CandidateCommandServiceImpl.java:261.
- **ISS-NBREC-176 / card 05 (retention, labels):** csp-tas-service application.yml:471; NbrecParameters.java:61; TasCandidatesServiceImpl.java:69-77; wiom-csp-app app/src/main/assets/netbox_recovery_labels_hi_en.json:350-361; app/src/test/.../NbrecStateLabelCoverageTest.kt.
- **Card 01 closing list:** gateway assurance/service/AssuranceStripFacadeService.java:270-325, 379, 458-462; wiom-csp-app ConnectionsDrilldown.kt:412-418; CachingTaskRepository.kt:227.
- **Card 01 precedent:** csp-tas-service install/application/impl/ParkedBookingSlotConfirmationRetryJob.java:50, 71, 167-175; TasApplication.java:16.
- **ISS-NBREC-174 / ISS-NBREC-41:** csp-tas-service netbox_recovery/domain/event/outbound/EsNbrecDeviceRecoveryConfirmed.java:9-20; csp-asset-custody-service api/InboundEventController.java:145-158; api/dto/RecoveryConfirmRequest.java:9-13; InboundEventProcessingServiceImpl.java:981-984; CustodyStateServiceImpl.java:448-451, 1372-1375; wiom-csp-app NbrecOcrViewModel.kt:70-84; NbrecRepository.kt:143-150.
- **ISS-NBREC-221:** csp-tas-service VerificationCallbackServiceImpl.java:107-128, 153-161; CandidateCommandServiceImpl.java:189-221; CandidateCommandController.java:65-74.
- **ISS-NBREC-246:** csp-compensation-service CompensationEventProcessingServiceImpl.java:1053-1093; InboundEventFilter.java:24; EntitlementLedgerEntryRepository.java:97, 104, 211, 240; csp-asset-custody-service HttpRoutingPublisher.java:70; EventSender.java:70-73; csp-payment-settlement-service InboundEventProcessingServiceImpl.java:775-783, 825-826, 843-852.
- **ISS-NBREC-180 (5xx):** csp-bridge-service .../rabbitmq/PaymentConfirmedConsumer.java:42, 53-60; application.yml:52-56, 88-94.
- **ISS-NBREC-252:** customer-profile-service SecurityDepositServiceImpl.java:252-258, 753-760, 1096-1166; CustomerSecurityDepositClient.java:21, 81-97; customer-java EventSchedulerController.java:76-87; LateFeeEventProcessor.java:48-72; MCustomerDao.java:83; WgCustomerDao.java:211; RouterPickupCompletionService.java:64 (sibling keeps the full id).

## Round 4 (2026-10-02)

- **Scan-attempt log (card 03 §3 c, §7, §10; core §11; ISS-NBREC-204):** csp-tas-service netbox_recovery/application/impl/ScanAttemptLogServiceImpl.java:33-85; wiom-csp-app feature/home/.../viewmodel/NbrecOcrViewModel.kt:156-205; feature/pickup/.../PickupFlow.kt:204-215; NbrecOcrScanScreen.kt:187-196; scanner/DeviceIdAnalyzer.kt:122-133.
- **Camera permission (card 03 §6):** wiom-csp-app NbrecOcrScanScreen.kt:124-133, 266, 390, 579 (photo link only in the fail modal).
- **Scan timing (card 03 §2):** wiom-csp-app feature/pickup/.../screens/ScannerScreen.kt:194, 203, 227.
- **Custody scan as main action (card 03 §6):** wiom-csp-app feature/netbox/.../DeviceDetailScreen.kt:576-608, 795-830.
- **Report-unable analytics (ISS-NBREC-39, card 03):** wiom-csp-app HomeViewModel.kt:4280-4291; Technician-App NetboxDrilldownViewModel.kt:121-128.
- **Damaged report precedent (cards 03, 08):** csp-gateway-service NetboxFacadeService.java:1478-1512; wiom-csp-app DeviceDetailScreen.kt:850-866.
- **Path B charge surfaces (card 06 §3, §10; core §6):** csp-notification-service EventTranslator.java:740-760; DeductionBreakdownService.java:47-48; csp-gateway-service NetboxController.java:74, 139-152; NetboxFacadeService.java:1735-1760; LiabilityController.java:124-185; wiom-csp-app NetBoxViewModel.kt:428-441.
- **No reversal on any return (card 08 §5):** csp-asset-custody-service domain/service/NetboxCustodyStateMachine.java:136-147; CustodyStateServiceImpl.java:313-330.
- **Accept-return carry fee (card 08 §2):** csp-asset-custody-service CustodyStateServiceImpl.java:1036-1058.

## v4 fix pass 1 (2026-10-03)

- **Technician photo send (steps/04 §3, §6; steps/03 §2):** Technician-App feature/home/.../netbox/NetboxPhotoViewModel.kt:95-145; NetboxReviewScreen.kt:80-94; data/repository/RealNbrecRepository.kt:49-74; csp-tas-service netbox_recovery/application/impl/CandidateCommandServiceImpl.java:101-128; CandidateGuards.java:56-58; NbrecGlobalExceptionHandler.java:49-75.
- **ISS-NBREC-253 (fixed photo key):** Technician-App RealNbrecRepository.kt:131-135; wiom-csp-app core/data/.../NbrecRepository.kt:213; csp-tas-service file_upload/application/impl/PhotoUploadServiceImpl.java:26-29; S3ImageStorageAdapter.java:50-52.
- **Old-bucket photos (ISS-NBREC-174, steps/04 §6):** csp-tas-service S3ImageStorageAdapter.java:60-66; csp-gateway-service InternalNbrecController.java:189-198.
- **ISS-NBREC-94, steps/04 §3 (Hub filters):** wiom-hub csp-asset/netbox-pickup-tickets/helper.ts:27-32; NetboxPickupTicketsFilters.tsx:32-94; csp-gateway-service InternalNbrecController.java:93-101.
- **observables §4 (photo analytics):** Technician-App NetboxPhotoViewModel.kt:127-131.
- **steps/07 §3, §4, §7; ISS-NBREC-147, ISS-NBREC-66:** customer-java CustomerServiceV2.java:1131-1153; CustomerApp-KOTLIN ChatViewModel.kt:700-711; ManageViewModel.kt:80-98; customer-profile-service SecurityDepositServiceImpl.java:216-223, 335-377, 722-749.
- **ISS-NBREC-176, steps/05 §3 (no exit cancel):** csp-tas-service domain/event/inbound/CustodyStateChanged.java:44-46; db/migration V088 (reason list); csp-asset-custody-service domain/event/outbound/CustodyStateChanged.java:8-31.
- **steps/02 §6 (exit does not hide tasks):** csp-gateway-service NetboxFacadeService.java:256; csp-tas-service TasCandidatesServiceImpl.java:38-78.
- **steps/05 §2 D (exit supersede):** csp-connection-lifecycle-service InboundEventProcessingServiceImpl.java:800-826; csp-tas-service netbox_recovery InboundEventProcessingServiceImpl.java:77-101, 402-417.
- **steps/06 §4, ISS-NBREC-52 (post-S5 Path B):** csp-compensation-service CompensationEventProcessingServiceImpl.java:1133-1166; csp-payment-settlement-service InboundEventProcessingServiceImpl.java:354-363; ReconciliationServiceImpl.java:187-193.
- **ISS-NBREC-37 (dead single-Netbox exit retrieval):** csp-asset-custody-service InboundEventProcessingServiceImpl.java:270-322 (handler); no sender in csp-exit-service.

## v4 fix pass 2 (2026-10-03)

- **Bind and install-form check (steps/05 §2 C, §3, §6; steps/04 §1; core §3; observables §5):** wiom-csp-app core/data/.../RealInstallationRepository.kt:59, 320-365; Technician-App feature/installation/.../RealInstallationRepository.kt:59, 336-368; IspFormViewModel.kt:233-266; csp-gateway-service NetboxFacadeService.java:635-645; csp-tas-service install/application/impl/StepSubmissionServiceImpl.java:292-299, 420-432; csp-asset-custody-service InboundEventProcessingServiceImpl.java:463-512.
- **Rescue rebinding to the old connection (steps/05 §6):** csp-asset-custody-service InboundEventProcessingServiceImpl.java:618-668, 877-905; NetboxCustodyRepository.java:94-98.
- **Netbox Risk Exposure (steps/08 §8, §10; steps/02 §3; observables §6):** csp-asset-custody-service domain/service/NetboxCustodyStateMachine.java:186-193; NetboxCustodyRepository.java:263-269; CustodyStateServiceImpl.java:421-435; DepositSummaryServiceImpl.java:19-40; csp-payment-settlement-service InboundEventProcessingServiceImpl.java:881-912; wiom-csp-app feature/wallet/.../DepositDetailScreen.kt:237-247.
- **Recovery-confirmed analytics (observables §3, ISS-NBREC-181):** wiom-csp-app feature/home/.../NbrecOcrViewModel.kt:80-97; core/data/.../NbrecRepository.kt:140-166.
- **ISS-NBREC-221 (manual-override on verification approved):** csp-tas-service VerificationCallbackServiceImpl.java:115-123, 148-152; CandidateCommandServiceImpl.java:186-220.

## v5 restructure (2026-10-06) · 00-core.md diagrams and tables

Systems map (§3) edges and the systems table:
- "return request, cancel, recharge" (customer app → customer backend) → CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/CustomerApiService.kt:116; customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:76-182
- "UPI ID, self-drop choice" (customer app → customer profile service) → CustomerApp-KOTLIN/core/network/.../CustomerProfileApiService.kt:25; customer-profile-service/.../controller/SecurityDepositController.java:27-54
- "customer deactivation request" (customer backend → Connection Lifecycle OS) → customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:161-167
- "legacy pickup record" (customer backend → legacy tickets service) → customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:102
- "build, close, refund the order" (customer backend → customer profile service) → customer-java RouterPickupService.java:130-138, 240; customer-java TicketService.java:333-336
- "payment confirmed" → CRV, "rescue intent" → Connection Lifecycle OS → csp-os-yaml/services/csp-bridge-service/.../rabbitmq/PaymentConfirmedConsumer.java:18, 54; csp-connection-lifecycle-service/src/main/resources/application.yml:133
- "deactivation started, rescue" (Connection Lifecycle OS → Asset Custody OS) → csp-asset-custody-service/src/main/resources/application.yml:129
- "Netbox entered recovery, rescued" (Asset Custody OS → TAS) → csp-tas-service/src/main/resources/application.yml:253, 260
- CSP apps and Wiom Hub → CSP gateway → TAS and Asset Custody OS → csp-gateway-service .../NbrecController.java:108-188; NetboxFacadeService.java:1479-1513; InternalNbrecController.java:93-101
- "recovery confirmed, task cancelled" (TAS → Asset Custody OS) → csp-asset-custody-service/src/main/resources/application.yml:149, 161
- "recovery confirmed, Netbox lost" (Asset Custody OS → Compensation OS) → csp-compensation-service/src/main/resources/application.yml:141; csp-asset-custody-service InboundEventProcessingServiceImpl.java:981
- "payout credit, loss due" (Compensation OS → Payment Settlement OS) → csp-payment-settlement-service/src/main/resources/application.yml:115
- "warehouse return" (inventory system → Asset Custody OS, via the bridge) → csp-bridge-service .../rabbitmq/InventoryDeviceReturnedConsumer.java:29; AssetCustodyClient.java:79
- "Netbox returned" (Asset Custody OS → Connection Lifecycle OS) → csp-connection-lifecycle-service/src/main/resources/application.yml:140
- "close as picked" (Kapture → legacy tickets service → customer backend) → tickets-service-net TicketService.cs:1117-1175; customer-java/src/main/java/com/wiom/service/handler/CustomerFunctions.java:771-792
- "UPI payout", "payout result" → customer-profile-service SecurityDepositServiceImpl.java:385-398; customer-java/src/main/java/com/wiom/config/RabbitMQConsumerConfig.java:105-137
- "CSP-wide deactivation", "offboarding stage" (Exit OS) → csp-exit-service .../ExitServiceImpl.java:775, 858; csp-asset-custody-service/src/main/resources/application.yml:123-126
- "payout and deduction pushes" → csp-notification-service .../config/EventRoleMappingProperties.java:72; EventTranslator.java:740-760

Journey (§4) branches and end states: see each step's v5 sources section; "no deployed Netbox → no pickup task" → csp-asset-custody-service InboundEventProcessingServiceImpl.java:46-112; "legacy record closed as picked → refund" → customer-java TicketService.java:287-345.
States (§6) and four clocks: as in the steps/ sections above and "Round 2 · Timer bindings (four clocks)".

## v5 restructure (2026-10-06) · step diagrams and claims

Each line: a diagram message, branch, state or claim in the v5 step file → repo/path:line in the pinned snapshot (refs as in provenance).

### steps/01-pickup-raised.md (v5)

#### Sources · steps/01-pickup-raised.md (v5, 2026-10-06)

Checked in the snapshot `scratchpad/src` (csp-os-yaml main 13c9695a6; customer-java 6799ce2fc; customer-profile-service a4643b840; CustomerApp-KOTLIN 6905e1155; wiom-csp-app 8b27cdebe; tickets-service-net abd00372c; wiom-hub 3b7a4ec84). While the snapshot was empty, the same files were first read with `git show <pinned sha>:<path>` from the local clones; line numbers agree.
Short prefixes: CB = customer-java/src/main/java/com/wiom; CPS = customer-profile-service/src/main/java/com/wiom/plan_recommondation_service; CL = csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle; ACO = csp-os-yaml/services/csp-asset-custody-service; EXO = csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit; TAS = csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; APP = CustomerApp-KOTLIN/feature.

##### §1 Boundary

- "Entry: active or paused … deployed" → CL/application/impl/InboundEventProcessingServiceImpl.java:1673-1688 (customer lookup filters ACTIVE, PAUSED); ACO/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:50-66 (linked device, DEPLOYED only)
- "Four doors: return request (Manage page or a chat link)" → APP/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:87-95; APP/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:2169-2185
- "an R15 lapse" → CB/service/processor/CustomerEventR15Processor.java:73-89
- "the legacy pickup-created message" → CB/service/handler/ticket/RouterPickupTicketEventHandler.java:28-36
- "a CSP exit" → EXO/application/impl/ExitServiceImpl.java:179-183, 352-356, 858-872
- "R25 … only from R25 events queued before R15 replaced it: no code schedules the R20 event" → CB/service/processor/CustomerEventR25Processor.java:84-99; CB/service/impl/InternetPlanProcessor.java:875 ("Changed from R25 to R15"); CB/enums/TtlEventName.java:20 (R20 declared; repo-wide grep for `TIMELINE_R20` finds no scheduleEvent call, only CustomerEventR20Processor.java:43 getEventName); CustomerEventR20Processor.java:120 → R23; CustomerEventR23Processor.java:119 → R25
- "Exit: pending deactivation … awaiting recovery … emits Netbox entered recovery" → CL/application/impl/InboundEventProcessingServiceImpl.java:768-775; ACO/.../application/impl/InboundEventProcessingServiceImpl.java:69-70, 108-112
- "Records written, by door: return request writes legacy record and order" → CPS/service/impl/SecurityDepositServiceImpl.java:166-172, 229-247; CB/service/impl/RouterPickupService.java:100-103, 154
- "R15 and R25 write both when deposit or migrated, else only the legacy record" → CB/service/impl/RouterPickupService.java:106-109, 143-146, 154
- "The legacy message writes only the legacy record" → RouterPickupTicketEventHandler.java:36 (createSecurityOrder=false); RouterPickupService.java:106
- "A CSP exit writes neither" → EXO/application/impl/ExitServiceImpl.java:858-872 (only SYSTEM_DEACTIVATION); grep for DEACTIVATION_INITIATED / SYSTEM_DEACTIVATION in customer-java, customer-profile-service, CustomerApp-KOTLIN, tickets-service-net: no match
- "booking cancel … never-installed connection" → CL/application/impl/InboundEventProcessingServiceImpl.java:1015-1022 (PENDING_INSTALL only)
- "install retry exhaustion" → CL/application/impl/InboundEventProcessingServiceImpl.java:1230-1236 (PENDING_INSTALL only)
- "Wiom Hub customer exit archives the customer and frees the Netbox in the Netbox remote service" → CB/service/impl/CustomerExitService.java:131-158
- "At exit offboarding (S5) … awaiting hand-back with no pickup task" → ACO/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:324-364
- "R15 timer owned by the customer backend" → CB/service/impl/InternetPlanProcessor.java:651-657, 865-875

##### §2 Diagram A

- Note "Return row shows only with a deposit, active or grace period status, and no open order" → APP/renewal/.../viewmodel/ManageViewModel.kt:80-95 (showRouterRecovery: canRaiseRouterReturn && deposit != 0 && ACTIVE/GRACE)
- "picks self-drop or home pickup, enters UPI ID" / "checks the UPI ID is valid" → APP/renewal/.../viewmodel/RouterRecoveryUpiViewModel.kt:72-85
- "return request with choice and UPI ID" → RouterRecoveryUpiViewModel.kt:86-92; CPS/controller/SecurityDepositController.java:27-46
- alt "an open customer SD order exists" / "updates choice and UPI ID on that order, raises nothing" → CPS/controller/SecurityDepositController.java:37-43; CPS/service/impl/SecurityDepositServiceImpl.java:438-460, 518-560 (CREATED), 73-163 (other open orders: update, return without raising)
- else "raise a pickup for this customer" → CPS/service/impl/SecurityDepositServiceImpl.java:165-172; CB/controller/SecurityDepositController.java:108-116
- "legacy pickup record keyed by NAS ID" → CB/service/impl/RouterPickupService.java:91-103, 154
- "deactivation request for the customer" → CB/service/impl/RouterPickupService.java:157-174 (customerId, USER_DEACTIVATION_REQUEST)
- "builds customer SD order, pickup charge unless self-drop, late-fee clock starts" → CPS/service/impl/SecurityDepositServiceImpl.java:203-213, 217-220, 229-247 (status CREATED 234), 252-254 (late-fee events from createdAt)
- "saved" / Note "confirmation … No date or visit window" → RouterRecoveryUpiViewModel.kt:92-105 (success dialog); the order and request carry no date fields: CPS/service/impl/SecurityDepositServiceImpl.java:229-245
- opt "pickup created for this customer" / "legacy pickup record" / "deactivation request, no order" → CB/service/handler/ticket/RouterPickupTicketEventHandler.java:28-36; RouterPickupService.java:58-72, 154-174
- "one active or paused connection to pending deactivation, reason customer request" → CL/application/impl/InboundEventProcessingServiceImpl.java:749-775, 1673-1688
- "deactivation started, with the CSP of the connection" → CL/application/impl/InboundEventProcessingServiceImpl.java:784-791 (connection.getCspId())
- "fails any Netbox swap in flight" → ACO/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:57-60; ACO/.../application/impl/DeviceSwapSagaServiceImpl.java:325
- alt "Netbox linked and deployed" / "Netbox to awaiting recovery, stamps ₹200 value, asks for a loss timer" → ACO/.../InboundEventProcessingServiceImpl.java:62-75, 87-94
- "Netbox entered recovery" → ACO/.../InboundEventProcessingServiceImpl.java:106-112
- else "no linked deployed Netbox" / "starts nothing" → ACO/.../InboundEventProcessingServiceImpl.java:50-55 (unlinked: exception), 62-66 (not DEPLOYED: return)

##### §2 Diagram B

- "at each recharge, arms R15 for plan expiry plus 15 days" → CB/service/impl/InternetPlanProcessor.java:651-657, 865-875
- Note "Messages quote the R15 date" → CB/util/WorkflowHelpers.java:210-222
- "on an unpaid lapse, R7 then R11 re-arm R15" → CB/service/processor/CustomerEventT24Processor.java:99-105 (R7 at expiry date + 7 days); CustomerEventR7Processor.java:74-80 (R11, +4 days); CustomerEventR11Processor.java:74, 95-100 (R15, +4 days)
- "R15 fires and reads the customer status" / alt "status reads paid" / "does nothing" → CB/service/processor/CustomerEventR15Processor.java:73-77, 90
- "not paid" / opt "customer has a deposit or is migrated" → CustomerEventR15Processor.java:77-89; CB/service/impl/RouterPickupService.java:106-109
- "customer SD order, home pickup, no UPI ID" → RouterPickupService.java:130-138 (selfDrop false, no upiId key); CB/client/customerprofile/CustomerProfileServiceClient.java:27-28; CPS/controller/SecurityDepositController.java:56-67
- alt "rewrites the order to home pickup, adds the pickup charge back" → CPS/service/impl/SecurityDepositServiceImpl.java:73-84 (skips only SUCCESSFUL), 112-138
- else "raise a pickup, then builds the order" → CPS/service/impl/SecurityDepositServiceImpl.java:165-172, 229-247
- "legacy pickup record" / "deactivation request for the customer" (R15) → RouterPickupService.java:154-174
- opt "CSP-wide deactivation at an integrity exit start or the reallocation timeout" → EXO/application/impl/ExitServiceImpl.java:179-183 (B2), 335-356 (S3 timeout), 858-872 (CSP-level, no connectionId)
- "all live and not-yet-installed connections of that CSP to pending deactivation, exit reason" → CL/application/impl/InboundEventProcessingServiceImpl.java:800-826 (REQUESTED, PENDING_INSTALL, ACTIVE, PAUSED; one @Transactional call 804-806), 853 (event's reason)
- Note "Told nothing. No order, no legacy record." → grep (see §1 "A CSP exit writes neither")
- "deactivation started, per connection" → CL/application/impl/InboundEventProcessingServiceImpl.java:863-870
- "as in diagram A, then Netbox entered recovery to TAS" → ACO/.../InboundEventProcessingServiceImpl.java:44-112 (one handler for every reason)

##### §2 Actions and business branches

- Actions 1-6 → as diagram A lines above; "created (`CREATED`)" → SecurityDepositServiceImpl.java:234; "`USER_DEACTIVATION_REQUEST` with the connection's CSP" → CL/.../InboundEventProcessingServiceImpl.java:773, 788
- "Self-drop … TAS never hears it" → TAS/netbox_recovery/domain/event/inbound/DeviceEnteredCustomerRecovery.java:19-30 (no self-drop field); ACO/src/main/java/io/wiom/csp/asset_custody/domain/event/outbound/DeviceEnteredCustomerRecovery.java:19-29
- "Second request with an order open … no second pickup" → CPS/service/impl/SecurityDepositServiceImpl.java:76-163 (returns before 165-172)
- "R15 lapse … rewrites any open order" → as diagram B
- "R25 with a hold date … re-arms" → CB/service/processor/CustomerEventR25Processor.java:84-96
- "No deposit, not migrated → no order" → RouterPickupService.java:109, 143-146
- "CSP exit … exit reason that the rescue refuses" → EXO/application/impl/ExitServiceImpl.java:182, 355 (ENFORCEMENT_TERMINAL_ACTION, EXIT_REALLOCATION_FAILURE); CL/domain/service/ConnectionGuards.java:29-30
- "No linked deployed Netbox → starts nothing" → as diagram A

##### §3 What each actor sees

- "messages quote the R15 date; acts unless 'paid'" → CB/util/WorkflowHelpers.java:210-222; CustomerEventR15Processor.java:77
- "chat actions open the return and UPI pages directly" → APP/chat/.../viewmodel/ChatViewModel.kt:2169-2185
- "Connection Lifecycle OS moves the connection at once" → RouterPickupService.java:157-174 (sent in the same call as the legacy record)
- "nothing tells the customer that the order now reads home pickup" → CPS/service/impl/SecurityDepositServiceImpl.java:112-162 (existing-order path saves and returns; no workflow trigger)
- "state from the legacy record … 'pickup pending'" → CB/service/impl/CustomerStateService.java:210-217
- "on a CSP exit: told nothing; no order" → EXO/application/impl/ExitServiceImpl.java:858-872; grep in §1
- "the pickup action appears only once TAS has a task" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ConnectionsDrilldown.kt:412-424
- "The task carries no start reason and no self-drop flag" → TAS/netbox_recovery/domain/event/inbound/DeviceEnteredCustomerRecovery.java:19-30; TAS/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:133 (reason code RECOVERY_TASK_ASSIGNED)
- "Wiom Hub user … warning … approval starts no recovery" → wiom-hub/src/containers/customer-exit/RaiseExitRequest.tsx:166-168; CB/service/impl/CustomerExitService.java:131-158

##### §4 Rules, timers and money

- "One connection" → CL/application/impl/InboundEventProcessingServiceImpl.java:1673-1688
- "Netbox check" → ACO/.../InboundEventProcessingServiceImpl.java:50-66
- "Stored reason … R15 and R25 included" → CB/service/impl/RouterPickupService.java:167; CL/.../InboundEventProcessingServiceImpl.java:773 (hard-coded); "exit keeps Exit OS's reason" → :853; "rescue accepts only … pause exceeded" → CL/domain/service/ConnectionGuards.java:29-30
- "Which CSP: the connection's" → CL/.../InboundEventProcessingServiceImpl.java:788; ACO/.../InboundEventProcessingServiceImpl.java:83, 100, 109 (event.cspId())
- "R15 timing (UTC) … R7 … R11 … one R15 per customer" → CB/service/impl/InternetPlanProcessor.java:865-875; CustomerEventT24Processor.java:102-105; CustomerEventR7Processor.java:78-80; CustomerEventR11Processor.java:98-100; CB/service/impl/EventSchedulerService.java:38-61 (upsert by account and event name)
- "R15 ignores a hold date; R25 honours it" → CustomerEventR15Processor.java:73-89 (no hold check); CustomerEventR25Processor.java:85-96
- "R15 and R25 ask for one only when deposit or migrated, home pickup, no UPI ID" → RouterPickupService.java:106-138
- "refuses a blank name" → CPS/validation/ValidationUtils.java:37
- "pickup charge from the deposit config, dropped on self-drop" → CPS/service/impl/SecurityDepositServiceImpl.java:203-220
- "late-fee clock when it creates the order" → SecurityDepositServiceImpl.java:211-212, 252-254
- "changes an open order instead of creating one … rewrites any open order that is not yet paid" → SecurityDepositServiceImpl.java:73-84
- "Legacy record: one open per NAS ID under 50 days; older closed as retained; opens a fresh one" → tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:307-325
- "Pause … removed in code" → CL/infrastructure/scheduling/ConnectionTimeoutScheduler.java:96-114
- "non-recovery value (no code default)" → ACO/src/main/resources/application.yml:254; ACO/.../InboundEventProcessingServiceImpl.java:75

##### §5 Levers

- "R15 offset" → CB/service/impl/InternetPlanProcessor.java:869-870
- "R7 and R11 re-arm gaps 4 days" → CustomerEventR7Processor.java:80; CustomerEventR11Processor.java:100
- "Reason stored … both services" → RouterPickupService.java:167; CL/.../InboundEventProcessingServiceImpl.java:773
- "Order on a lapse" → RouterPickupService.java:109
- "Non-recovery value, no code default" → ACO/src/main/resources/application.yml:254
- "Loss deadline: no config fallback; unused field 30 days" → ACO/src/main/resources/application.yml:216 (`${RECOVERY_MAX_WINDOW_SECONDS}`, no default); ACO/src/main/java/io/wiom/csp/asset_custody/infrastructure/config/AssetCustodyParameters.java:202 (2592000)
- "Asset Custody scheduler on by code default" → ACO/src/main/resources/application.yml:272
- "Pause timer removed in code" → ConnectionTimeoutScheduler.java:96-114
- "Legacy record window 50 days" → BootsStrapServices.cs:314

##### §6 Upstream, downstream and interfaces

- "Fed by … legacy message (sender UNKNOWN)" → RouterPickupTicketEventHandler.java:22-36 (consumer only; no readable repo publishes it)
- "Only the customer backend writes to both chains" → RouterPickupService.java:154 (legacy queue), 170 (Connection Lifecycle OS)
- "Precedent: Exit OS raises system-started pickups under its own reason, which the rescue refuses" → EXO/application/impl/ExitServiceImpl.java:858-872; CL/.../InboundEventProcessingServiceImpl.java:853; CL/domain/service/ConnectionGuards.java:29-30

##### §7 Design hazards

- ISS-NBREC-30 → CPS/service/impl/SecurityDepositServiceImpl.java:112-138; RouterPickupService.java:133 (register entry)
- ISS-NBREC-81 → RouterPickupService.java:167; CL/.../InboundEventProcessingServiceImpl.java:773 (register entry)
- ISS-NBREC-250 → CPS/controller/SecurityDepositController.java:27-46, 56-67 (account id from the request body); CB/controller/SecurityDepositController.java:108-116 (account id from a query parameter) (register entry; gateway binding UNKNOWN)

##### §8 Unknowns

- "it ignores the extra fields Exit OS sends" → csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit/domain/event/outbound/SystemDeactivation.java:5-18 (exitState, correlationId, causationId); CL/domain/event/inbound/SystemDeactivation.java:8-21 (no such fields); CL/infrastructure/config/JacksonConfiguration.java:23 (unknown properties ignored). v4's "no test covers Exit OS's extra fields" dropped: CL has SystemDeactivationCspFanoutTest for the fan-out.

### steps/02-pickup-assignment.md (v5)

#### Sources · steps/02-pickup-assignment.md (v5, 2026-10-06)

Checked in the snapshot `scratchpad/src` (csp-os-yaml main 13c9695a6; wiom-csp-app 8b27cdebe; wiom-hub 3b7a4ec84). While the snapshot was empty, the same files were first read with `git show <pinned sha>:<path>` from the local clones; line numbers agree.
Short prefixes: TASN = csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery; TAS = csp-os-yaml/services/csp-tas-service; ACO = csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody; ACOR = csp-os-yaml/services/csp-asset-custody-service/src/main/resources; NS = csp-os-yaml/services/csp-notification-service; GW = csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway; APP = wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home; HUB = wiom-hub/src.

##### §1 Boundary

- "naming the Netbox, the CSP, the last connection, the recovery start and the ₹200 value" → ACO/domain/event/outbound/DeviceEnteredCustomerRecovery.java:19-29; TASN/domain/event/inbound/DeviceEnteredCustomerRecovery.java:19-30 (entered_at read as recovery_pending_since)
- "from step 1 or from a Wiom Ops user's Blocked pickup correction" → ACO/application/impl/InboundEventProcessingServiceImpl.java:108-112; ACO/application/impl/BlockedPickupCorrectionServiceImpl.java:131-136
- "one pickup task, pending (`PENDING_PICKUP`)" → TASN/domain/service/CandidateStateMachine.java:43-45; TASN/application/impl/InboundEventProcessingServiceImpl.java:125
- "for the CSP the signal names" → TASN/application/impl/InboundEventProcessingServiceImpl.java:116
- "badge normal (`NORMAL`), no member named" → InboundEventProcessingServiceImpl.java:139 (no assignee set in 113-149)
- "deadline is the recovery start plus the pickup window " → InboundEventProcessingServiceImpl.java:135; TAS/src/main/resources/application.yml:466 (`${RECOVERY_WINDOW_DAYS}`, no default)
- "acknowledges → under way (`IN_PROGRESS`)" → TASN/application/impl/CandidateCommandServiceImpl.java:60-69; CandidateStateMachine.java:70
- "rescue or supersede cancels (`CANCELLED`, `RESCUED`)" → TASN/application/impl/InboundEventProcessingServiceImpl.java:361-389, 402-417; CandidateStateMachine.java:91
- "report unable cancels it from pending" → CandidateStateMachine.java:98-99; CandidateCommandServiceImpl.java:150-185
- "timed loss fails it (`FAILED`)" → InboundEventProcessingServiceImpl.java:179-181; CandidateStateMachine.java:89
- "warehouse return or custody scan completes it (`COMPLETED`) even from pending" → CandidateStateMachine.java:84-87 (any active state); InboundEventProcessingServiceImpl.java:203-215; CandidateCommandServiceImpl.java:189-201
- "Compensation OS (the payout the task shows)" → GW/home/service/HomeFacadeService.java:157-161; GW/home/service/NbrecRecoveryRewardEnricher.java:44-51

##### §2 Diagram A

- "Netbox entered recovery" → ACO/application/impl/InboundEventProcessingServiceImpl.java:108-112
- alt "open task for the same Netbox and connection" / "drops the repeat" → TASN/application/impl/InboundEventProcessingServiceImpl.java:77-88
- else "open task … on another connection" / "cancels the old task as rescued, then goes on" → InboundEventProcessingServiceImpl.java:89-103, 402-417
- "looks up customer and place once, best effort" → InboundEventProcessingServiceImpl.java:105-108 (fallback locality "UNKNOWN"), 130
- "opens pending task, deadline is recovery start plus window" → InboundEventProcessingServiceImpl.java:113-151, 135
- "pickup task created" → InboundEventProcessingServiceImpl.java:157-166; NS/src/main/resources/application.yml:80-82
- "one push to Owner, Manager Plus and Manager users" → NS/src/main/resources/application.yml:225; NS/src/main/java/io/wiom/csp/notification/inbound/InboundEventProcessingService.java:240-247
- "asks for urgent and overdue badge timers, skipped while its scheduler is off" → InboundEventProcessingServiceImpl.java:168-169; TASN/infrastructure/scheduling/EventBridgeThresholdTimerScheduler.java:38-50; TAS/src/main/java/io/wiom/csp/tas/install/infrastructure/scheduling/EventBridgeTaskScheduler.java:50-53; TAS/src/main/resources/application.yml:536
- "opens the pickup" / "task detail" → GW/home/service/HomeFacadeService.java:117-129
- "payout amount" (gateway → Compensation OS) → HomeFacadeService.java:157-161 (compensationClient.getLossValuationParams)
- "customer, place, deadline, payout line, ₹200 warning" → APP/ui/drilldowns/pickup/PickupDrilldownContent.kt:155-170 (payout and ₹200 lines), 173-174 (place), 241-248 (deadline)
- Note "Payout line shows until the deadline passes" → GW/home/service/NbrecRecoveryRewardEnricher.java:44-51
- alt "take it" / "acknowledge" / "pending to under way" / "opens the scan, step 3" → APP/viewmodel/HomeViewModel.kt:3219-3236, 3242-3247; CandidateCommandServiceImpl.java:60-69
- else "name a member" / "acknowledge, if still pending" / "name the member" → HomeViewModel.kt:1988-2001; CandidateCommandServiceImpl.java:226-259
- "task assigned" → CandidateCommandServiceImpl.java:270-283; NS/src/main/resources/application.yml:126-128
- "push to the named member only" → NS/src/main/java/io/wiom/csp/notification/inbound/InboundEventProcessingService.java:82-104 (TEAM_MEMBER only)
- Note "A Technician sees only pickups named to them" → GW/home/service/HomeFacadeService.java:121-127
- else "report unable" / "task cancelled, CSP reported unable" / "Netbox to lost at once, step 6" → CandidateCommandServiceImpl.java:150-183; ACO/application/impl/InboundEventProcessingServiceImpl.java:782-830; ACOR/application.yml:161
- else Note "Deadline passes. Badge stays normal. Nothing escalates." → InboundEventProcessingServiceImpl.java:139 (NORMAL), 168-169 (only the badge timers; nothing keyed to the deadline); TAS application.yml:536

##### §2 Diagram B

- opt "Netbox rescued" → ACO/application/impl/InboundEventProcessingServiceImpl.java:518, 682, 759 (DeviceRescued emitted)
- "cancels the task as rescued" → TASN/application/impl/InboundEventProcessingServiceImpl.java:361-389
- Note "No push. The pickup leaves the open list." → NS/src/main/resources/application.yml:80, 126 (the only pickup events the CSP notification service takes; no cancelled event)
- opt "Netbox id" / "check eligibility" → HUB/containers/csp-asset/netbox-pickup-tickets/RaiseBlockedPickupDialog.tsx:19, 79-178; HUB/api/csp-asset-custody-service.ts:50-52
- "connection state" → ACO/application/impl/BlockedPickupEvaluationServiceImpl.java:60-71
- "open task for this Netbox" → BlockedPickupEvaluationServiceImpl.java:80-83
- "eligible or the reason not" → BlockedPickupEvaluationServiceImpl.java:55-100
- "confirm" / "confirm, with the user email as operator" → RaiseBlockedPickupDialog.tsx:155-159 (getLoggedInUserEmail()); ACO/api/BlockedPickupController.java:36-54 (self-asserted operatorId)
- "lost or written off to awaiting recovery, fresh recovery start" → ACO/application/impl/BlockedPickupCorrectionServiceImpl.java:60-94 (87: stamped now)
- "Netbox entered recovery, as in diagram A" → BlockedPickupCorrectionServiceImpl.java:131-136

##### §2 Actions and business branches

- Actions 1-5 → as diagram A lines above
- "Supersede … opens a new task for the new episode" → InboundEventProcessingServiceImpl.java:89-103 (falls through to create)
- "Name a member … under way with the member named" → HomeViewModel.kt:1988-2001; CandidateCommandServiceImpl.java:253-256
- "Report unable (pending or under way) … lost at once" → CandidateStateMachine.java:98-99; ACO/application/impl/InboundEventProcessingServiceImpl.java:803-816
- "Let it sit … open until rescue, warehouse return, custody scan or timed loss" → CandidateStateMachine.java:84-93
- "Rescue" → InboundEventProcessingServiceImpl.java:361-389
- "Blocked pickup correction … connection still waits to close" → BlockedPickupEvaluationServiceImpl.java:68-77
- "CSP exits with tasks open: TAS keeps them … no code moves them" → TASN/domain/event/inbound/CustodyStateChanged.java:44-46 (exit cancel waits for retrieval reason EXIT_DURING_RECOVERY); grep for EXIT_DURING_RECOVERY in csp-asset-custody-service/src/main: no match; no TAS code updates a candidate's cspId after InboundEventProcessingServiceImpl.java:116

##### §3 What each actor sees

- "one push per pickup, with no deadline in it, while a restore push carries its deadline" → NS/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:151-166 (no deadline), 171-178 (deadline_at)
- "The Technician and the customer hear nothing" → NS/src/main/resources/application.yml:225 (no TECHNICIAN role for created)
- "payout line disappears once the deadline passes, yet Compensation OS still pays until its own cut-off" → GW/home/service/NbrecRecoveryRewardEnricher.java:48-50; csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1039-1042; .../infrastructure/config/CompensationParameters.java:153-155
- "counts in Netbox Risk Exposure while it waits, and still counts once recovered into CSP stock" → ACO/infrastructure/persistence/NetboxCustodyRepository.java:263-269 (CUSTOMER_RECOVERY_PENDING and IDLE both counted)
- "the list offers every active member of the CSP, any role" → APP/viewmodel/HomeViewModel.kt:2015-2016, 1611-1631; GW/home/controller/HomeController.java:61-68; GW/home/service/HomeFacadeService.java:222 (status ACTIVE only)
- "A pickup named to an Admin reads as someone else's" → APP/ui/drilldowns/pickup/PickupDrilldownContent.kt:90 (self = executor.isSelf), 258-263, 285-299 (start action only when self-assigned) — carried from v4 (ISS-NBREC-233 register entry)
- "A Technician removed from the task hears nothing; taking it back yourself sends no push" → NS/src/main/java/io/wiom/csp/notification/inbound/InboundEventProcessingService.java:86-90
- "the CSP app shows it" (deadline) → PickupDrilldownContent.kt:241-248
- "overdue display needs TAS's overdue badge" → GW/home/service/NbrecStateSynthesizer.java:37-51
- "no timer sets [it] while the scheduler is off" → EventBridgeTaskScheduler.java:50-53; TAS/src/main/resources/application.yml:536
- "no push; leaves the open list; every cancel looks alike" → NS application.yml:80, 126; TASN/application/impl/InboundEventProcessingServiceImpl.java:375-378 (template cancelled_rescued), 402-406
- "Wiom Hub lists pickups by Netbox, CSP, date added, state and photo status" → HUB/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTicketsTable.tsx:27-103
- "no pending filter" → HUB/containers/csp-asset/netbox-pickup-tickets/helper.ts:52-57
- "no Wiom Hub tool reassigns or takes over" → HUB/containers/csp-asset/netbox-pickup-tickets/ (actions: Blocked pickup, photo review only) — carried from v4
- "records the email Wiom Hub sends as the operator, unchecked" → RaiseBlockedPickupDialog.tsx:159; ACO/api/BlockedPickupController.java:48-54

##### §4 Rules, timers and money

- "One open task per Netbox: a database rule" → TAS/src/main/resources/db/migration/V013__create_nbrec_execution_candidates_table.sql:75-78
- "repeat drops; new connection supersedes" → InboundEventProcessingServiceImpl.java:77-103
- "TAS sets the CSP once … nothing moves it" → InboundEventProcessingServiceImpl.java:116
- "cancel path for an exit, but no Asset Custody OS code sends the reason" → TASN/domain/event/inbound/CustodyStateChanged.java:44-46; InboundEventProcessingServiceImpl.java:183-185; grep EXIT_DURING_RECOVERY in asset custody main: no match
- "TAS checks only that the CSP id … matches" → TASN/domain/service/CandidateGuards.java:41-45; CandidateCommandServiceImpl.java:62, 152, 191, 238
- "The CSP gateway takes that id from the request path before the token" → GW/home/controller/NbrecController.java:183-188
- "named-permission check is removed in code" → csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:36-66
- "only member-aware check, for photo sends, has no caller" → CandidateGuards.java:70-102; CandidateCommandServiceImpl.java:91-92 (the four-argument guard is called)
- "acknowledge, name, report unable and confirm have none" → CandidateCommandServiceImpl.java:60-63, 150-153, 189-192, 237-238
- "Technician scope" → GW/home/service/HomeFacadeService.java:121-127
- "Naming: pending or under way; changes no state; counts reassignments" → CandidateGuards.java:108-119; CandidateCommandServiceImpl.java:249-262
- "Acknowledgement: only from pending, no acting member" → CandidateCommandServiceImpl.java:60-83
- "no service listens for its event" → TAS/src/main/resources/application.yml:81 (producer list); repo-wide grep of `ES_NBREC_` in *.yml outside TAS: NS application.yml:80, 126, 225 and ACOR/application.yml:149, 161 only
- "Two clocks" → InboundEventProcessingServiceImpl.java:135 (deadline from recovery start); EventBridgeThresholdTimerScheduler.java:40, 47 (Instant.now())
- "Badges send no push" → NS/src/main/resources/application.yml (grep for threshold, urgent, overdue: no match; no badge event subscribed)
- "With TAS's scheduler off (code default), no badge timer arms" → TAS/src/main/resources/application.yml:536; EventBridgeTaskScheduler.java:50-53
- "Timed loss … Asset Custody OS" → ACO/application/impl/InboundEventProcessingServiceImpl.java:87-94; ACOR/application.yml:272
- "Blocked pickup accepts only lost or written-off, connection pending deactivation, no open task, same customer and CSP" → BlockedPickupEvaluationServiceImpl.java:55-93
- "stamps a fresh recovery start and the ₹200 value, and arms no loss timer" → BlockedPickupCorrectionServiceImpl.java:84-94, 138-142 (only the correction-window check is scheduled)
- "The first loss charge stays" → BlockedPickupCorrectionServiceImpl.java:60-145 (no reversal request) — ISS-NBREC-11 register entry
- "TAS copies the non-recovery value as Asset Custody OS sent it (no code default)" → InboundEventProcessingServiceImpl.java:136-137; ACOR/application.yml:254

##### §5 Levers

- "Pickup window … unused field holds 7 days" → TAS/src/main/resources/application.yml:466; TASN/infrastructure/config/NbrecParameters.java:40
- "Badge thresholds … unused fields 120 h and 168 h" → TAS application.yml:460-461; NbrecParameters.java:29-30
- "TAS scheduler off by code default" → TAS/src/main/resources/application.yml:536
- "New-pickup push recipients" → NS/src/main/resources/application.yml:225
- "Member push: named member only" → NS InboundEventProcessingService.java:86-90
- "Who may act: CSP id match only" → CandidateGuards.java:41-45
- "Payout line cut-off: the pickup deadline" → NbrecRecoveryRewardEnricher.java:48-50
- "Blocked pickup check window: no config fallback" → ACOR/application.yml:252; ACO/infrastructure/config/AssetCustodyParameters.java:277-282

##### §6 Upstream, downstream and interfaces

- "Who listens to pickup events: only Asset Custody OS and the CSP notification service" → ACOR/application.yml:149, 161; NS/src/main/resources/application.yml:80, 126
- "task-delegation (shared member roster)" → HomeViewModel.kt:2015-2016 (pickup roster = install roster); NS application.yml:122-131
- "Precedent: install-day reminder, daily job outside the per-task scheduler flag, one summary per CSP" → TAS/src/main/java/io/wiom/csp/tas/install/application/impl/InstallDayReminderServiceImpl.java:46-60; TAS/src/main/java/io/wiom/csp/tas/install/api/InternalTaskController.java:105-116 (per v4 sources)
- "Support Resolution OS hands a stalled task to the platform" → csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/application/impl/EscalationServiceImpl.java:249-267
- "restore task lets a CSP escalate and pushes its deadline" → TAS/src/main/java/io/wiom/csp/tas/restore/application/impl/RestoreCandidateServiceImpl.java:665-670; EventTranslator.java:171-178

##### §7 Design hazards

- ISS-NBREC-18 → NbrecController.java:183-188; CandidateGuards.java:41-45 (register entry)
- ISS-NBREC-19 → PermissionAspect.java:36-66, 75-90 (register entry)
- ISS-NBREC-63 → CandidateGuards.java:70-102; CandidateCommandServiceImpl.java:60-63, 91-92, 150-153, 189-192 (register entry)
- ISS-NBREC-11 → BlockedPickupCorrectionServiceImpl.java:76-142 (register entry)

### steps/03-field-recovery.md (v5)

#### Sources · steps/03-field-recovery.md (v5, 2026-10-06)

Checked against the restored snapshot `scratchpad/src` (pinned refs in `_maintainer/provenance.md` §1). Each line: claim → file:line.

##### §1 Boundary
- "pending (`PENDING_PICKUP`) or under way (`IN_PROGRESS`)" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/model/CandidateState.java:11-13
- "awaiting recovery (`CUSTOMER_RECOVERY_PENDING`)" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/NetboxCustodyStateMachine.java:65-69
- "Scan matches · completed · in CSP stock" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:199-201; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:925-935
- "Photos sent · under review" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:96-101
- "CSP reports unable · cancelled · lost, not recovered from customer" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:98-99; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:788-817
- "Custody scan · completed · in CSP stock" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1311, 1336, 1372-1374; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:240-269
- "Customer hands the Netbox to the CSP · open · awaiting hand-back" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1016-1058; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:176-196 (RETRIEVAL_PENDING not handled)
- "Pickup called off · cancelled · deployed" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:361-375; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:518, 682, 759
- "Loss deadline passes · failed · lost" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1930-1965; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:308-330
- "Compensation OS owns the payout and the charge" → csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1052, 1161-1164

##### §2 Diagram 1 (visit and the three outcomes)
- "every app request passes through the CSP gateway" → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/NbrecController.java:52-60; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/ivrcalling/controller/IvrCallingController.java:27, 69
- "tap call on the pickup" / "app IVR flag on and call PIN loaded" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:1138, 1158-1160, 1168-1173; 4920-4925; 5135-5136
- "masked call request" → wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrService.kt:139-163; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/ivrcalling/client/IvrCallingClient.java:55-64; ivr-service/src/main/java/com/wiom/userconnection/infra/CspCallController.java:24-26
- "bridge number, or the real number if the CSP has no SIM record or is outside the IVR cohort" → ivr-service/src/main/java/com/wiom/userconnection/application/service/impl/CallServiceImpl.java:114-128
- "customer number request" / "the customer real number" → wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrService.kt:168-171; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/ivrcalling/controller/IvrCallingController.java:69-84
- "acknowledge pickup, only if the app copy still shows pending" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3202, 3219-3226
- "task under way" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:60-73; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:70
- "scan path: barcode or label text matches the task Netbox" → wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/scanner/DeviceIdAnalyzer.kt:69-79, 102-119, 168, 218
- "recovery confirmation with a proof image link" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecOcrViewModel.kt:54-85; wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/NbrecRepository.kt:140-151
- "task completed" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:199-209
- "recovery confirmed, method CSP pickup" (TAS to ACO) → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:203, 215-218; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/api/InboundEventController.java:145-157
- "Netbox to in CSP stock, only from awaiting recovery" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:924-935
- "recovery confirmed" (ACO to COMP) → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:981-984
- "recovery payout to the CSP" → csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1032, 1052
- "success sheet with the payout amount the task carries" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3241; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecOcrViewModel.kt:47-48; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:144, 415-418
- "photo path: scans keep failing" / "two photos" / "photos sent" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:109, 402-411; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecPhotoViewModel.kt:165-209
- "under review (step 4)" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:96-101
- "one of five reasons, optional text" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/dto/ReportUnableReasonCode.java:10-16; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:161-165
- "task cancelled, CSP reported unable" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:150-170
- "pickup cancelled by the CSP" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:175-181; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/api/InboundEventController.java:170-181
- "Netbox to lost, not recovered from customer" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:788-817
- "Netbox lost" (ACO to COMP) → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:826-834
- "₹200 non-recovery charge on the CSP" → csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1161-1164; csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/infrastructure/config/CompensationParameters.java:152

##### §2 Diagram 2 (leaving without a scan attempt)
- "scan the Netbox and add a where-found note" / "custody confirm" → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/controller/NetboxCustodyController.java:36, 52-57; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1279-1300
- "Netbox to in CSP stock" (custody scan) → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1311, 1334-1340
- "recovery confirmed" (ACO to TAS) / "task completed" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1372-1374; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:240-269
- "recovery confirmed for the CSP that scanned" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1372-1374 (cspId of the caller)
- "accept customer return" / "accept return" → wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/NetBoxApiService.kt:45; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/controller/NetboxController.java:276-282; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java:1617-1622
- "Netbox to awaiting hand-back, no payout" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1016-1058 (no recovery-confirmed event)
- "task stays open until a warehouse return closes it" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:176-196, 203-227
- "customer recharges or cancels, or a new install binds the Netbox" / "Netbox back in service" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:518, 682, 759
- "task cancelled (step 5)" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:361-375
- "loss deadline passes" / "Netbox lost" / "task failed" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1930-1965; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:176-180, 308-330; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/event/inbound/CustodyStateChanged.java:48-49

##### §2 Actions and branches
- "TAS holds no visit slot, arrival or customer confirmation" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/CandidateCommandController.java:31-89 (no visit or slot command)
- "7-second attempts with no cap" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:102, 221, 402-406
- "passes only if enough label words also show" → wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/scanner/DeviceIdAnalyzer.kt:102-133; wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/scanner/RouterTextVerifier.kt:17-47
- "uploads a proof image, then sends recovery confirmation" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecOcrViewModel.kt:62-85
- "TAS ... emits recovery confirmed" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:215-218
- "A delegated Technician does the same in the Technician App" → Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/data/api/NbrecApiService.kt:15-38
- "five reasons: customer unreachable, customer refused, address not found, Netbox damaged, other" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/dto/ReportUnableReasonCode.java:10-16

##### §3 What each actor sees
- "IVR service can hand back the customer's real number" → ivr-service/src/main/java/com/wiom/userconnection/application/service/impl/CallServiceImpl.java:114-128; ivr-service/src/main/resources/application.yml:199
- "nothing in the code read tells the customer when the visit will be" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/CandidateCommandController.java:31-89 (no visit or customer message command)
- "same 'try again' as a wrong Netbox ... next exit offered is photos" → wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/scanner/DeviceIdAnalyzer.kt:121-133; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecOcrViewModel.kt:113-117; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:400-411
- "or ₹50 when the task carries none" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3241; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecOcrViewModel.kt:47-48
- "shows success for any confirmation failure except a refusal for identity or state" → wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/NbrecRepository.kt:152-166; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecOcrViewModel.kt:81-104
- "shows the deduction when the server sends it, and says Wiom will handle the pickup" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/ReportUnableSheet.kt:59-63, 145-150; wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:218-220
- "Nothing in the code read hands the case to a Wiom team" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:788-850 (only state, exposure, timer)
- "says the report went through before TAS answers" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3257-3262
- "Technician: the report-unable action shows no amount" → Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownViewModel.kt:119-133
- "TAS writes the reason code to a log line only and keeps the optional text as a note" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:164-165, 172-173; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/event/outbound/EsNbrecCandidateCancelled.java:21-31

##### §4 Rules, timers and money
- "Acknowledge. TAS accepts it only from pending." → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:64-66
- "accepts it from any active state, under review included" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:84-87
- "checks that the request's CSP id equals the task's CSP and that the Netbox id matches" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:191-197; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateGuards.java:41-45
- "The proof link is optional" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/CandidateCommandController.java:71-72
- "completes the task and emits first ... Asset Custody OS then moves the Netbox only if it still awaits recovery" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:199-218; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:924-928
- "a failed lookup sends the event with no customer" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:211-213; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/infrastructure/adapter/HttpCustomerEnrichmentAdapter.java:67, 116, 124
- "Asset Custody OS passes no proof link onward" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:981-984 (proof argument null); csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/api/InboundEventController.java:153-155
- "TAS allows it only from pending or under way" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:157-159
- "Asset Custody OS acts only on this cancellation reason" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:780, 788-792
- "records in CSP stock as the state to restore, stops carry fee, cancels the loss timer and lowers Netbox Risk Exposure by one" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:814-818, 838-840, 844
- "charges the CSP that Asset Custody OS records as holder" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:805, 826-834
- "The reason chosen does not change the charge" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/event/outbound/EsNbrecCandidateCancelled.java:21-31 (no reason code); csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1161-1164
- "needs a where-found note and a state token from its own resolve call" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1294, 1299-1300
- "It pays the CSP named on the request" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1372-1374
- "finds the Netbox by id, moves it from awaiting recovery through in CSP stock to awaiting hand-back, marks the return system-started" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1016-1021, 1040-1044; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/NetboxCustodyStateMachine.java:50, 65-69
- "TAS ignores this move" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:176-196
- "TAS checks only the CSP id; no member check on these commands" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateGuards.java:41-45, 70-102; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:62, 89-92, 152, 191
- "CSP gateway takes the CSP id from the request path when the path carries one, else from the token" → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/NbrecController.java:184-188
- "Recovery payout ₹50 (local config)" → csp-os-yaml/services/csp-compensation-service/src/main/resources/application.yml:172; csp-os-yaml/services/csp-compensation-service/src/main/resources/application-local.yml:43
- "paid only for CSP pickup, customer return or warehouse return" → csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/domain/model/RecoveryMethod.java:19-21; csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1032
- "Non-recovery charge ₹200 (code default)" → csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/infrastructure/config/CompensationParameters.java:152
- "Compensation OS credits and charges the CSP, never the Technician" → csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1007-1010, 1052 (keyed on the event's cspId)
- "TAS sets no timer on the visit itself" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:168-169 (urgent and overdue timers set at task creation only)

##### §5 Levers
- "Masked-calling global flag, no code default" → ivr-service/src/main/resources/application.yml:199; cohort check ivr-service/src/main/java/com/wiom/userconnection/application/service/impl/CallServiceImpl.java:121
- "CSP app IVR flag, remote flag" → wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/ivr/IvrService.kt:35; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:837
- "25% of 27 label words, constant" → wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/scanner/RouterTextVerifier.kt:17-45, 47
- "7 seconds, no cap" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:102, 405
- "request path over token" → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/NbrecController.java:184-188
- "Member check on photo sends, written, never called" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateGuards.java:70-102; only caller of the 4-argument form: csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:91
- "pending, under way (rule in TAS)" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:98-99

##### §6 Upstream, downstream and interfaces
- "older pickup flow sends the same commands ... uploads the real camera frame and offers no report unable" → wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/PickupFlowViewModel.kt:81, 147, 159-171 (no report-unable call in file)
- "Install tasks bind the acting Technician to a server-checked doorstep code" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/OtpServiceImpl.java:94-104
- "A Netbox swap lets the CSP self-confirm after three failed retries, recorded as an override" → csp-os-yaml/services/csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/api/NetboxSwapController.java:73-76
- "Reporting a held Netbox damaged turns into a return" → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java:1480-1511

##### §7 Design hazards (code behind each line)
- ISS-NBREC-18 → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/NbrecController.java:184-188; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/CandidateCommandController.java:23-25
- ISS-NBREC-19 → csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:39-67
- ISS-NBREC-63 → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateGuards.java:41-45, 70-102
- ISS-NBREC-20 → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/api/InboundEventController.java:145-157; csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:911-930
- ISS-NBREC-47 → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:943, 984; csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1039-1040
- ISS-NBREC-60 → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1279-1311, 1372-1374
- ISS-NBREC-21 → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1016-1021; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java:1617-1622
- ISS-NBREC-22 → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/ivrcalling/controller/IvrCallingController.java:69-94
- ISS-NBREC-175 → ivr-service/src/main/java/com/wiom/userconnection/application/service/impl/CallServiceImpl.java:114-128

##### §8 Unknowns
- "Subscriptions register at run time" → csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:85-91 (event types registered with the routing registry; no subscriber list in code)

### steps/04-photo-review.md (v5)

#### Sources · steps/04-photo-review.md (v5, 2026-10-06)

Checked against the restored snapshot `scratchpad/src` (pinned refs in `_maintainer/provenance.md` §1). Each line: claim → file:line.

##### §1 Boundary
- "TAS accepts them only while the task is under way and its attempts sit below the cap" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateGuards.java:51-62; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:91-92
- "under review (`VERIFICATION_PENDING`)" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:96-101; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:73, 76
- "Wiom Ops approves · completed at once; recovery runs as after a scan" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:117-125; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:189-218
- "Verifier approves · stays under review; only the photo check reads approved" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:146-166; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:27-30, 78-82
- "Rejected, tries left · back to under way" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:82; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:206-223
- "Rejected at the cap · under way, not actionable by the CSP" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:206-213, 221-223
- "no receiver in code" → only TAS lists the final rejection event: csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:87-88; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/event/outbound/EsNbrecVerificationRejected.java (no consumer found in any service under csp-os-yaml/services)
- "Outside event · cancelled, failed, or completed" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:84-92; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:203-227, 240-269, 308-330, 361-375
- "TAS refuses report unable while the task is under review" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:95-99; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:157-159
- "Wiom Hub shows TAS's records and owns none" → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/infra/controller/InternalNbrecController.java:93-142

##### §2 Diagram and actions
- "front and back photos" / "photos sent, through the CSP gateway" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecPhotoViewModel.kt:165-209; csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/NbrecController.java:65-74; Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxPhotoViewModel.kt:104-140
- "attempt counted, task under review, not actionable by the CSP" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:96-114
- "both photos for checking, errors ignored" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:139-142; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/infrastructure/adapter/HttpVerificationProviderAdapter.java:34-53
- "verdict timer set, only if the TAS scheduler runs" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:144; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/infrastructure/scheduling/EventBridgeThresholdTimerScheduler.java:52-57; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/scheduling/EventBridgeTaskScheduler.java:50-52; csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:510; csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:536
- "photos submitted, verification in progress, no deadline" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:471-476; wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:46-52
- "verifier approves" / "approved" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/InboundEventController.java:72-77; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:91-92
- "photo check approved, task stays under review" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:146-166
- "CSP app shows Netbox verified" → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/service/NbrecStateSynthesizer.java:57-59; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:478-482; wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:526
- "Technician App shows recovery complete" → Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:118, 255
- "approve" (Wiom Ops user in Wiom Hub) → wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:55-66, 319-321
- "approve, with no user identity" → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/infra/controller/InternalNbrecController.java:34-39, 72-85
- "approved" (gateway to TAS) → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/InternalNbrecQueryController.java:120-132
- "task completed" / "recovery confirmed, method CSP pickup" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:124; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:199-218
- "Netbox to in CSP stock, only from awaiting recovery" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:924-935
- "recovery confirmed" (ACO to COMP) / "recovery payout" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:981-984; csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1007, 1032, 1052
- "rejected, or a Wiom Ops reject, or the verdict timer fires" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:93-94, 126; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/ThresholdTimerServiceImpl.java:79-84
- "task back to under way, reason stored" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:217-235
- "reason shown, start work reopens photos, not the scan" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:436-441, 544; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3242-3247
- "task under way, not actionable by the CSP, final rejection emitted" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:206-213, 223, 239-244
- "CSP app shows verification failed and that Wiom will follow up" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:425-433, 559-560; wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:34-40
- "Netbox back in service, lost, or recovered by custody scan or warehouse return" / "task cancelled, failed or completed" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:176-196, 203-227, 240-269, 308-330, 361-375
- "the app uploads both, then sends them" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecPhotoViewModel.kt:180-205
- "The CSP app offers only report unable on the task" (at the cap) → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:96-101; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:449-458; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3210-3217
- "The Technician App still offers its scan, which TAS accepts" → Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:116; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:84-87

##### §3 What each actor sees
- "no sign when nothing is checking them" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/infrastructure/adapter/HttpVerificationProviderAdapter.java:49-53; csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:536
- "Wiom Hub shows approved with no decision offered" → wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:319 (buttons only while pending)
- "lists pickups newest-created first with the CSP, Netbox id, attempt count and latest two photos" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/InternalNbrecQueryController.java:89; wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:91-92, 156, 178, 232-236
- "no customer, address or capture place" → wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx (no such fields rendered); wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecPhotoViewModel.kt:143-150 (capture location never set)
- "nothing alerts the user when photos arrive" → csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:55, 151, 292 (no proof-submitted translation)
- "a verdict timer rejection shows the same way as a reviewer's verdict" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/ThresholdTimerServiceImpl.java:84; wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:544
- "the CSP app shows the Technician still working" → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/service/NbrecStateSynthesizer.java:46-48
- "Nothing in the code read handles the final rejection" → csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:87-88 (producer list only)
- "nothing pushes the verdict; the only push is the payout push" → csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:55, 151, 292

##### §4 Rules, timers and money
- "TAS counts an attempt when the photos arrive" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:110
- "A rejection is final when attempts reach the cap" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:206
- "drops repeat callbacks and any verdict on a task that has left review ... checks the task state only" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:73-89
- "source as system only when it fills a blank verifier reason" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:53-59, 201-202
- "accepts it only while the photo check is pending" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:111-113
- "reason of 10 to 500 characters" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:189-199; csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:464-465
- "TAS records no approver" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:107, 115-118; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/InternalNbrecQueryController.java:120-132
- "A verifier approval never completes the task; it only cancels the verdict timer" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:146-166
- "A Wiom Ops approval completes it at once through the same path as a scan, with no proof link" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:124
- "The verdict timer needs the TAS scheduler, which is off by code default. When it fires, it files a rejection." → csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:536; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/ThresholdTimerServiceImpl.java:79-84
- "keeps the latest photo pair on the task and one record per attempt" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:103-104, 117-128
- "Asset Custody OS never receives the photos" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/api/InboundEventController.java:145-157 (no photo fields)

##### §5 Levers
- "Attempt cap ... no config default" → csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:463; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/infrastructure/config/NbrecParameters.java:32
- "Verdict timeout ... no config default" → csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:462; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/infrastructure/config/NbrecParameters.java:31
- "TAS scheduler off by code default" → csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:510
- "Verifier address and key: local address and empty key" → csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:482-483
- "Reject reason length 10 to 500" → csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:464-465
- "Verifier approval is advisory" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateStateMachine.java:27-30, 78-82
- "Wiom Ops approval completes at once" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:117-125
- "Retry reopens photos, not the scan" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3242-3247
- "Start work blocked after a final rejection" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3210-3217

##### §6 Upstream, downstream and interfaces
- "the CSP app's older pickup flow sends photos on the same task" → wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/PickupFlowViewModel.kt:287-296
- "Install verification review ... fault reason codes, a pass-to-admin decision and a review window" → wiom-hub/src/api/verificationReview.ts:17-35, 44
- "Restore's verification callbacks move the restore task to completed or back to under way" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/restore/domain/service/RestoreCandidateStateMachine.java:21-23

##### §7 Design hazards (code behind each line)
- ISS-NBREC-59 → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/infra/controller/InternalNbrecController.java:34-39, 72-85; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/InternalNbrecQueryController.java:31-33, 120-132
- ISS-NBREC-136 → wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:319-321 (screen-only permission button); csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/infra/controller/InternalNbrecController.java:38
- ISS-NBREC-47 → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:943, 984; csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1039-1040
- ISS-NBREC-18 → csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/NbrecController.java:65-74, 184-188
- ISS-NBREC-63 → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/service/CandidateGuards.java:70-102; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:89-92
- ISS-NBREC-19 → csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:39-67; csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/CandidateCommandController.java:40

##### §8 Unknowns
- "A code comment reports that every provider rejection carried a blank reason" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:47-53
- "Subscriptions register at run time" → csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:78-95

### steps/05-pickup-called-off.md (v5)

#### Sources · steps/05-pickup-called-off.md (v5, 2026-10-06)

Checked in the snapshot `scratchpad/src` (csp-os-yaml main 13c9695a6; customer-java 6799ce2fc; customer-profile-service a4643b840; CustomerApp-KOTLIN 6905e1155; wiom-csp-app 8b27cdebe; Technician-App da3d45530; tickets-service-net abd00372c). Before the snapshot was restored, the same lines were first read with `git show <pinned sha>:<path>` from the local clones; line numbers agree. CL = csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle; ACO = csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody; TAS = csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas; CAEO = csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement; PSO = csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement.

##### Diagram 1 · Recharge or cancel reaches Connection Lifecycle OS

- "pays for a plan" / "payment captured, through the payment queue" → customer-java/src/main/java/com/wiom/service/handler/CustomerFunctions.java:64-100 (RENEWAL_CAPTURE_PAYMENT handler); customer-java/src/main/java/com/wiom/service/handler/CustomerSqsHandler.java:103-104
- "close the customer SD order, any status" → customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:592-598; customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:939-955 (finds any non-closed order, sets CLOSED)
- "close the legacy pickup record as retained" → customer-java/src/main/java/com/wiom/service/handler/CustomerFunctions.java:97-100; customer-java/src/main/java/com/wiom/service/impl/TaskExecutionService.java:521-535; tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:255-274 (ROUTER_PICKUP and CASH_COLLECTION closed, ROUTER_PICKUP as RECOVERED)
- "recharge paid" (customer backend → platform bridge) → customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:904-911, 1044-1050 (RENEWAL_CAPTURE_PAYMENT on RabbitMQ)
- "recharge paid" (bridge → CRV) → csp-os-yaml/services/csp-bridge-service/src/main/java/io/wiom/csp/csp_bridge_service/infrastructure/rabbitmq/PaymentConfirmedConsumer.java:41-60
- "picks the customer's newest connection, any state" → csp-os-yaml/services/csp-crv-service/src/main/java/io/wiom/csp/customer_recharge_validator/application/impl/CustomerRechargeValidationServiceImpl.java:178-181; .../domain/service/CustomerRechargeGuards.java:94-102 (first row); CL/api/CspConnectionQueryController.java:231-233 (ordered by createdAt desc, no state filter)
- "recharge confirmed for that connection" / opt "CAEO knows the connection, its copy reads pending deactivation, recharge not stale" / "rescue intent" → CAEO/application/impl/InboundEventProcessingServiceImpl.java:455-491 (no record → no-op 461-463; stale guard 468-474; PENDING_DEACTIVATION and not CLOSED 480-487)
- Note "cancel offered while the order is still created" → CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:80-95 (showCancelRouterReturn = refundOrderCreated; no plan-state check)
- "confirms cancel" / "cancel the pickup" → ManageViewModel.kt:136-142; CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/CustomerApiService.kt:116-119
- "needs an open legacy record, then checks the plan end" → customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:196-204
- alt "Plan still running" / "staff cancel of the pending deactivation" → RouterPickupService.java:213-235
- Note "needs one pending deactivation stored as a customer request" → CL/application/impl/ConnectionRescueServiceImpl.java:36-58
- "close the order, no refund" → RouterPickupService.java:237-245
- "close the legacy pickup record" → RouterPickupService.java:247-268 (queues CUSTOMER_RECHARGED_V2, the same close as recharge)
- else "Plan ended or lookup failed" / "cancel message only" → RouterPickupService.java:269-288, 306-322 (lookup error returns false)
- "reply" / Note "shows success whatever the reply says" → customer-java/src/main/java/com/wiom/controller/SecurityDepositController.java:142-149; customer-java/src/main/java/com/wiom/controller/CoreController.java:97-99 (failure sent as HTTP 200 body); CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:539-545 (body ignored)

##### Diagram 2 · Rescue, bind and supersede

- "checks state, stored reason and prior CAEO state" → CL/application/impl/InboundEventProcessingServiceImpl.java:1279-1293; CL/domain/service/ConnectionGuards.java:29-30, 183-186
- "ISP renewal window" / "window end, or none so CLO uses its own copy" → CL InboundEventProcessingServiceImpl.java:1298-1307; CL/infrastructure/adapter/HttpRechargeWindowQueryAdapter.java:47
- alt "Window in the future" → "connection active" → CL InboundEventProcessingServiceImpl.java:1307-1309, 1338-1347
- else "connection paused, pause clock reset" → CL InboundEventProcessingServiceImpl.java:1309, 1316-1320
- "rescued, landed paused" / "blocked by supply, supply obligation if entitlement remains" → CAEO InboundEventProcessingServiceImpl.java:317, 375-410
- "connection rescued" (to Capacity Coverage OS) / "zone count back up" → csp-os-yaml/services/csp-capacity-coverage-service/src/main/java/io/wiom/csp/capacity_coverage/application/impl/InboundEventProcessingServiceImpl.java:532, 559-562
- "connection rescued" (to Asset Custody OS) → CL InboundEventProcessingServiceImpl.java:1329-1336; ACO/application/impl/InboundEventProcessingServiceImpl.java:617-636
- alt "Same connection and same CSP as the Netbox record" → ACO InboundEventProcessingServiceImpl.java:650-660
- "Netbox deployed on its last connection" → ACO InboundEventProcessingServiceImpl.java:663, 877-892
- "Netbox rescued" → ACO InboundEventProcessingServiceImpl.java:681-684
- "cancels the open pickup task as rescued" → TAS/netbox_recovery/application/impl/InboundEventProcessingServiceImpl.java:361-389; TAS/netbox_recovery/infrastructure/persistence/ExecutionCandidateRepository.java:87-90 (active = not completed, cancelled or failed)
- opt "Netbox was lost or written off" / "loss reversal request" → ACO InboundEventProcessingServiceImpl.java:894-902
- else "CSP differs" / Note "refuses, nothing restored" → ACO InboundEventProcessingServiceImpl.java:656-660 (throws CSP_MISMATCH before restore)
- "install form names the Netbox" → wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/RealInstallationRepository.kt:59, 331-354
- "Netbox bound to the new connection" → TAS/install/application/impl/StepSubmissionServiceImpl.java:292-299, 420-432
- alt "Install's CSP holds the Netbox" / else "bind refused" → ACO InboundEventProcessingServiceImpl.java:475-483
- "records the new connection, state unchanged" → ACO InboundEventProcessingServiceImpl.java:485-506
- opt "Netbox awaiting recovery" / "Netbox rescued" → ACO InboundEventProcessingServiceImpl.java:510-521
- "cancels the open task as rescued, even under photo review" → TAS netbox_recovery InboundEventProcessingServiceImpl.java:361-389; ExecutionCandidateRepository.java:87-90 (VERIFICATION_PENDING counts as active)
- "install completed on the customer's code" → TAS/install/application/impl/OtpServiceImpl.java:94, 160; ACO/src/main/resources/application.yml:145-147
- "Netbox deployed on the new connection" → ACO InboundEventProcessingServiceImpl.java:372, 394-403
- opt "Netbox was lost" / "loss reversal request" → ACO InboundEventProcessingServiceImpl.java:449-458
- alt "Supersede" / "Netbox entered recovery for a newer connection" / "cancels the task naming the older connection as rescued" / "opens a new pickup task" → TAS netbox_recovery InboundEventProcessingServiceImpl.java:69-103, 402-417

##### Boundary, actions, branches and states

- States connection active/paused/pending deactivation; Netbox awaiting recovery/lost/written off/deployed; task cancelled with `RESCUED` → CL InboundEventProcessingServiceImpl.java:1309; ACO InboundEventProcessingServiceImpl.java:644-645, 879-880; TAS netbox_recovery InboundEventProcessingServiceImpl.java:375-379
- "`RECOVERED`, here: the customer kept the service" → tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:270-274
- "adds the Netbox back to Netbox Risk Exposure" → ACO InboundEventProcessingServiceImpl.java:693-698
- Branch "Customer cancels, plan running … skips CAEO" → CL/application/impl/ConnectionRescueServiceImpl.java:62-75 (synthetic prior state ADMIN_RESCUE, calls the rescue handler directly)
- Branch "Supersede … A CSP exit's deactivation can trigger this" → CL InboundEventProcessingServiceImpl.java:806-826 (CSP-level fan-out); TAS netbox_recovery InboundEventProcessingServiceImpl.java:77-101
- Branch "Exit-started pickup … Exit OS's reasons fail the rescue gate" → csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit/application/impl/ExitServiceImpl.java:775-779, 858-872 (DeactivationReason values); CL InboundEventProcessingServiceImpl.java:853; ConnectionGuards.java:29-30
- "customer backend holds no order or legacy record to close" (exit) → customer-java RouterPickupService.java:196-199 (cancel needs an open legacy record); earlier evidence: _maintainer/sources.md Round 2, ISS-NBREC-251 (RouterPickupService.java:76-182 is the only writer)

##### §3 What each actor sees

- Customer cancel offer, any plan state → ManageViewModel.kt:80-95
- Failed cancel shown as success → SecurityDepositController.java:142-149; CoreController.java:97-99; RenewalRepository.kt:539-545
- Recharge closes the order even when a refund is owed, nothing tells the customer (`inferred`) → SecurityDepositServiceImpl.java:939-955; InternetPlanProcessor.java:631-633 (only the usual recharge notification)
- No push when a pickup is called off → csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java:55, 151 (only pickup assigned and created are translated)
- Every cancel cause reads "Pickup cancelled" → wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:350-361
- Reversal on rescue or reinstall route sends no push → EventTranslator.java:654-700 (pushes only for the custody-reconfirmed route)
- Installer: Netbox stays awaiting recovery after bind → ACO InboundEventProcessingServiceImpl.java:503-506 (state unchanged), 510-516
- Technician App refuses at install form as already in use → Technician-App/feature/installation/src/main/java/com/wiom/technician/feature/installation/data/RealInstallationRepository.kt:59, 342, 367; Technician-App/app/src/main/assets/install_labels_v1.4_hi_en.json:822-824
- Wiom Ops user has no cancel tool; only the customer backend calls the staff cancel route → CL/api/InternalConnectionActionController.java:27-37; grep for cancel-deactivation finds callers only in customer-java (RouterPickupService.java:225, client/csplifecycle/CspConnectionLifecycleClient.java), none in wiom-hub/src or csp-gateway-service
- Wiom CX user sees only the legacy record → earlier evidence _maintainer/sources.md steps/05 line 47 and ISS-NBREC-75 (Kapture reopen moves nothing else); not re-checked (Kapture not readable)

##### §4 Rules, timers and money

- Rescue gate → CL InboundEventProcessingServiceImpl.java:1279-1293; ConnectionGuards.java:29-30, 183-186
- "time limit on rescue is removed in code" → CL InboundEventProcessingServiceImpl.java:1282-1287 (commented out)
- Staff cancel route rules → ConnectionRescueServiceImpl.java:36-58, 66-75
- Plan check on cancel → RouterPickupService.java:301-322
- CRV takes the newest connection → CustomerRechargeGuards.java:94-102; CspConnectionQueryController.java:233
- Landing state, pause clock and count → CL InboundEventProcessingServiceImpl.java:1298-1320
- Restore match (last connection and CSP) → ACO InboundEventProcessingServiceImpl.java:629, 650-660; ACO/infrastructure/persistence/NetboxCustodyRepository.java:98
- Restore on later activation, CSP mismatch skipped → ACO InboundEventProcessingServiceImpl.java:703-734
- What a restore resets, liability zeroed, reversal requested → ACO InboundEventProcessingServiceImpl.java:877-902
- No recovery payout on rescue or bind → csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1005-1007 (payout only from DEVICE_RECOVERY_CONFIRMED); ACO emits it only at InboundEventProcessingServiceImpl.java:981 and CustodyStateServiceImpl.java:448, 1372
- Bind checks (CSP app five states, Technician App two, ACO holder check) → wiom-csp-app RealInstallationRepository.kt:59; Technician-App RealInstallationRepository.kt:59; ACO InboundEventProcessingServiceImpl.java:483, 492-501
- Bind money (lost → reversal, written off → none) → ACO InboundEventProcessingServiceImpl.java:449-458
- Cancel closes order with no refund; recharge closes in any status → RouterPickupService.java:237-245; InternetPlanProcessor.java:592-598; SecurityDepositServiceImpl.java:939-955

##### §5 Levers (sources as in §4)

- Write-off reversal "requests it on rescue, not on bind" and "Payment Settlement OS holds no due for a write-off" → ACO InboundEventProcessingServiceImpl.java:449-458, 872-875, 897-902; PSO/application/impl/InboundEventProcessingServiceImpl.java:1182-1191 (finds only CUSTODY_LOSS / CUSTOMER_NONRECOVERY dues), PSO/infrastructure/persistence/RecoverableDueRepository.java:97-100

##### §6 Precedents and interfaces

- "recharge reclaim restores written-off Netboxes on any activation" → ACO InboundEventProcessingServiceImpl.java:703-773
- "Install cancels and restore recalls send the CSP a push" → EventTranslator.java:118, 128, 191
- "a paused landing hands ISP renewal work to the CSP" → CAEO InboundEventProcessingServiceImpl.java:401-410 (reactive supply obligation)

##### §7 Design hazards

- ISS-NBREC-54 → ACO InboundEventProcessingServiceImpl.java:656-660, 729-734; register entry ISS-NBREC-54 (Critical)
- ISS-NBREC-81 → CL InboundEventProcessingServiceImpl.java:721, 773 (hard-coded USER_DEACTIVATION_REQUEST); register entry ISS-NBREC-81 (Critical)

##### Not verified in code this pass

- Wiom CX user's Kapture reopen (Kapture not readable); carried from v4.
- Whether any customer message mentions a forfeited refund (message orchestrator templates not readable): written as `inferred` and listed in §8.

### steps/06-csp-money.md (v5)

#### Sources · steps/06-csp-money.md (v5, 2026-10-06)

Checked in the snapshot `scratchpad/src` (csp-os-yaml main 13c9695a6; wiom-csp-app 8b27cdebe; Technician-App da3d45530; wiom-hub 3b7a4ec84). ACO = csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody; COMP = csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service; PSO = csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement; NS = csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/translate/EventTranslator.java.

##### Diagram 1 · Payout and loss charges

- "recovery confirmed, with CSP and method" → ACO/application/impl/InboundEventProcessingServiceImpl.java:978-984; ACO/application/impl/CustodyStateServiceImpl.java:448-451 (warehouse), 1372 (custody scan)
- alt "CSP pickup, customer return or warehouse return" / else "Internal team or unknown method" → "₹0, no ledger row" → COMP/domain/model/RecoveryMethod.java:7-21; COMP/application/impl/CompensationEventProcessingServiceImpl.java:1020-1037 (log and markAsProcessed only)
- alt "Start time sent and confirmed after the cut-off" → "₹0, late" / else "Within the cut-off, or no start time sent" → CompensationEventProcessingServiceImpl.java:1039-1049
- "recovery payout" → CompensationEventProcessingServiceImpl.java:1051-1094
- "credits the wallet, then takes what the CSP owes" → PSO/application/impl/InboundEventProcessingServiceImpl.java:808-854 (applyCredit "with liability auto-adjust", 844)
- "payout issued" / opt "CSP pickup method" / "payout push" → NS EventTranslator.java:285-300 (only RECOVERY_PICKUP); COMP CompensationEventProcessingServiceImpl.java:1059-1060
- opt "Wiom Ops marks it lost" / "mark lost after a Path A quote" → wiom-hub/src/api/csp-asset-custody-service.ts:78-86; ACO CustodyStateServiceImpl.java:1495-1523 (reason OPS_MARKED_LOST, states from config at 1499)
- "Netbox lost, with reason" → ACO InboundEventProcessingServiceImpl.java:828-834 (report unable); CustodyStateServiceImpl.java:248, 265, 1522
- alt "Not recovered from customer" → "Path B charge of ₹200" → CompensationEventProcessingServiceImpl.java:1161-1166; COMP/infrastructure/config/CompensationParameters.java:150-152
- else "Any other reason, Netbox type known" → "Path A age-band price" → CompensationEventProcessingServiceImpl.java:1181-1195; COMP/domain/service/CustodyLossPricingCalculator.java:54-58
- else "Any other reason, Netbox type unknown" → "no charge" → CompensationEventProcessingServiceImpl.java:1173-1179
- "opens a due dated to the first collection date after the cool-off" → PSO InboundEventProcessingServiceImpl.java:954-1018
- Note "no go-live date leaves it undated, before go-live makes it never collectable" → PSO InboundEventProcessingServiceImpl.java:991-1006
- Note "collection run on a collection date" → PSO/application/impl/ReconciliationServiceImpl.java:440-444, 526-528
- alt "Path A due" → "takes the price from the wallet, the rest becomes loss excess" → ReconciliationServiceImpl.java:428-503
- else "Path B due, deposit holds the whole ₹200" / else "deposit short" → "takes nothing, moves the date" → ReconciliationServiceImpl.java:517-606 (all-or-nothing 557-595)
- opt "Deposit below its minimum after the charge" / "top-up needed" / "top-up request" → ReconciliationServiceImpl.java:541-555; NS EventTranslator.java:364
- "deductions this run" / "one push per path, with amounts" → ReconciliationServiceImpl.java:509-514, 577-580, 633-651; NS EventTranslator.java:723, 743

##### Diagram 2 · Reversal and exit

- "confirms custody of a lost Netbox" / "custody confirmed" / "Netbox back to CSP stock" → ACO CustodyStateServiceImpl.java:1570-1636 (LOST → restore, T10)
- "custody reconfirmed" (to Payment Settlement OS and to the CSP notification service) → CustodyStateServiceImpl.java:1629-1633; ACO/infrastructure/messaging/EventSender.java:202
- "picks the newest open or collected due for the Netbox, any CSP or kind" → PSO InboundEventProcessingServiceImpl.java:1081-1114
- "reversal push" → NS EventTranslator.java:654-700
- else "Rescued or reinstalled" / "loss reversal request" → ACO InboundEventProcessingServiceImpl.java:449-458, 894-902
- "picks the newest loss due for this CSP and Netbox" → PSO InboundEventProcessingServiceImpl.java:1179-1193; PSO/infrastructure/persistence/RecoverableDueRepository.java:97-100
- alt "Due under dispute or manual review" → "leaves it as it is" → PSO InboundEventProcessingServiceImpl.java:1103-1106 (scan route reads only PENDING/SETTLED), 1208-1212 (request route no-op)
- else "Nothing collected yet" → "cancels the due" → PSO InboundEventProcessingServiceImpl.java:1124 (credit 0 falls through to REVERSED), 1226-1235
- else "Collected from the wallet or the deposit" → "refunds it to where it came from" → PSO InboundEventProcessingServiceImpl.java:1125-1134, 1267-1284
- else "Collected from an unknown source" → "manual review, no refund" → PSO InboundEventProcessingServiceImpl.java:1135-1147, 1285-1294
- "CSP exit at S4" / "wallet settling, pays out the balance, collection runs skip this CSP" → PSO InboundEventProcessingServiceImpl.java:348-353; PSO/application/impl/WalletServiceImpl.java:1402-1445; ReconciliationServiceImpl.java:187-193
- "CSP exit at S5" / "releases the deposit balance without netting open dues, closes the wallet" → PSO InboundEventProcessingServiceImpl.java:354-363; WalletServiceImpl.java:1470-1479

##### Boundary, actions and branches

- Entry outcomes (in CSP stock or returned; Path B reason; Path A otherwise; found, rescued, reinstalled; exit S4/S5) → ACO InboundEventProcessingServiceImpl.java:933-935; CustodyStateServiceImpl.java:440-451; CompensationEventProcessingServiceImpl.java:1153-1196; PSO InboundEventProcessingServiceImpl.java:348-363
- Due outcomes (collected, reversed, held, never collectable) → PSO InboundEventProcessingServiceImpl.java:1004; ReconciliationServiceImpl.java:476-500, 601-605; PSO InboundEventProcessingServiceImpl.java:1151, 1229, 1245, 1291
- Branch "Late confirmation on the custody-scan or warehouse route" / "main pickup route sends no start time" → ACO CustodyStateServiceImpl.java:1338, 1349, 1372 (start captured before clearing); CustodyStateServiceImpl.java:448-451 (enteredRecoveryAt); ACO InboundEventProcessingServiceImpl.java:943, 981-984 (cleared before the event reads it)
- Branch "Warehouse return … pays the recovery payout" → CustodyStateServiceImpl.java:445-451; RecoveryMethod.java:12-20
- Branch "Wiom Ops marks a Netbox lost … from the states the mark-lost setting allows" → CustodyStateServiceImpl.java:1441, 1499; ACO/src/main/resources/application.yml:322-327
- Branch "No go-live date" → PSO InboundEventProcessingServiceImpl.java:996-1006
- Branch "Blocked pickup correction … lost or written-off Netbox back to awaiting recovery with no reversal" → ACO/application/impl/BlockedPickupCorrectionServiceImpl.java:57, 74-84, 125-136 (no reversal request in the confirm path)
- Branch "CSP exits" → as Diagram 2 exit lines

##### §3 What each actor sees

- Reward line and ₹200 consequence → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/pickup/PickupDrilldownContent.kt:150-170 (carried from v4 sources; not re-opened this pass)
- "hears the amount (₹50 when no amount is set) is in the wallet" → wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3238-3241; wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:566-568
- "a push comes for the pickup method only, and nothing says why a payout was ₹0" → NS EventTranslator.java:285-291; COMP CompensationEventProcessingServiceImpl.java:1031-1048 (₹0 paths emit nothing)
- Technician "pickup complete with no amount" → Technician-App/app/src/main/assets/netbox_recovery_labels_hi_en.json:474-489; COMP CompensationEventProcessingServiceImpl.java:1063-1077 (ledger row on cspId only)
- Upcoming-charge list shows only dues collecting on the next collection date → PSO/application/impl/LiabilityServiceImpl.java:198-220
- One push per path per run; top-up request again on each date → ReconciliationServiceImpl.java:541-555, 633-651
- Wiom Ops quote or manual-review notice → wiom-hub/src/containers/csp-asset/asset-ledger/helper.ts:91-100
- Scan-route push says a refund is scheduled even when review follows; rescue route silent → NS EventTranslator.java:668-700 (reversal kind decided by Asset Custody OS); PSO InboundEventProcessingServiceImpl.java:1135-1147; ACO CustodyStateServiceImpl.java:1629-1645

##### §4 Rules, timers and money

- Payout gates, cut-off 30 days → CompensationEventProcessingServiceImpl.java:1031-1049; CompensationParameters.java:153-155
- One payout per spell → ACO InboundEventProcessingServiceImpl.java:924-935 (only from CUSTOMER_RECOVERY_PENDING, moves to IDLE); COMP CompensationEventProcessingServiceImpl.java:1012-1014 (dedup per event)
- No exit check on payouts → CompensationEventProcessingServiceImpl.java:1005-1098 (no posture lookup); earlier evidence _maintainer/sources.md steps/06 line 50
- Path A price, ₹300 floor, unknown type no charge, unknown date first band → CustodyLossPricingCalculator.java:45-58; CompensationParameters.java:123; CompensationEventProcessingServiceImpl.java:1168-1195
- Path B ₹200 flat → CompensationParameters.java:150-152; CompensationEventProcessingServiceImpl.java:1161-1166
- Collection rules; Path A before Path B; Path A never deposit, Path B never wallet → ReconciliationServiceImpl.java:195-206, 428-445, 517-529
- Go-live; self-heal re-dating → PSO InboundEventProcessingServiceImpl.java:991-1016; ReconciliationServiceImpl.java:232-240
- Top-up and Top Up Deadline → ReconciliationServiceImpl.java:541-555; PSO/src/main/resources/application.yml:186
- Two reversal routes → PSO InboundEventProcessingServiceImpl.java:1081-1160, 1164-1257; RecoverableDueRepository.java:97-100
- Dispute and review untouched; no code sets disputed or ends review → PSO InboundEventProcessingServiceImpl.java:1103-1106, 1208-1212; earlier evidence _maintainer/sources.md steps/06 line 56 and ISS-NBREC-243 (grep for writers not repeated this pass)
- Write-off reversal moves no money → PSO InboundEventProcessingServiceImpl.java:1077-1095; RecoverableDueRepository.java:97-100
- Exit → PSO InboundEventProcessingServiceImpl.java:348-363; WalletServiceImpl.java:1402-1479; ReconciliationServiceImpl.java:187-193; CompensationEventProcessingServiceImpl.java:1132-1166 (no exit check before pricing)
- Carry fee on recovery to in CSP stock → ACO InboundEventProcessingServiceImpl.java:954-955; ACO/application/impl/CarryFeeLifecycleServiceImpl.java:34-51

##### §5 Levers

- Recovery payout amount → COMP/src/main/resources/application.yml:171-172; application-local.yml:43
- Payout cut-off → CompensationParameters.java:153-155
- Path B charge → CompensationParameters.java:150-152
- Path B amount shown → ACO/src/main/resources/application.yml:254 (no fallback)
- Path A rates and full costs → COMP/src/main/resources/application.yml:196-205
- Path A floor → CompensationParameters.java:123
- Cool-offs and collection dates → PSO/src/main/resources/application.yml:176-180 (no fallback)
- Deposit minimum → PSO/src/main/resources/application.yml:183-186
- CSP go-live date by direct database update → ReconciliationServiceImpl.java:232-234 (comment: "a direct SQL UPDATE with no application hook")
- Schedulers → PSO/src/main/resources/application.yml:215; ACO/src/main/resources/application.yml:272 (both on by code default)
- Tax register flags → PSO/src/main/resources/application.yml:170-171; PSO InboundEventProcessingServiceImpl.java:832-837, 856
- States Wiom Ops can mark lost → ACO/src/main/resources/application.yml:322-327; CustodyStateServiceImpl.java:1499

##### §6 Precedents

- `installation-payout-credit` and `wallet-posture-ladder` → carried from v4 sources (steps/06 line 102); not re-opened this pass
- Adjustment batch → COMP/api/AdhocAdjustmentProgramRefController.java:35

##### §7 Design hazards

- ISS-NBREC-11 → BlockedPickupCorrectionServiceImpl.java:74-84, 125-136; register (Critical)
- ISS-NBREC-13 → CustodyStateServiceImpl.java:445-451; RecoveryMethod.java:12-20; register (Critical)
- ISS-NBREC-16 → PSO InboundEventProcessingServiceImpl.java:1103-1114; register (Critical)
- ISS-NBREC-18 → register (Critical), home step 03; charge path ACO InboundEventProcessingServiceImpl.java:784-834
- ISS-NBREC-20 → register (Critical), home step 03; ACO InboundEventProcessingServiceImpl.java:911-936
- ISS-NBREC-47 → ACO InboundEventProcessingServiceImpl.java:943, 981-984; CompensationEventProcessingServiceImpl.java:1039-1040
- ISS-NBREC-52 → PSO InboundEventProcessingServiceImpl.java:354-363; ReconciliationServiceImpl.java:187-193; register (Critical)
- ISS-NBREC-55 → ACO InboundEventProcessingServiceImpl.java:946-955; CarryFeeLifecycleServiceImpl.java:34-51; register (Critical)
- ISS-NBREC-59 → register (Critical), home step 04
- ISS-NBREC-60 → register (Critical), home step 03
- ISS-NBREC-61 → register (Critical); ACO CustodyStateServiceImpl.java:1570-1636
- ISS-NBREC-79 → register (Critical), home step 08

##### Not verified in code this pass

- The CSP app reward line and ₹200 consequence (PickupDrilldownContent.kt:150-170), the posture-check precedents, and "no CSP-platform code sets a due to disputed": carried from v4 sources, not re-opened.
- Hazards ISS-NBREC-18, -59, -60, -79 are cited from the register; their code was checked in earlier rounds, not this one.

### steps/07-customer-refund.md (v5)

#### Sources · steps/07-customer-refund.md (v5)

Checked in the SRC snapshot (pinned refs). CPS = customer-profile-service/src/main/java/com/wiom/plan_recommondation_service. CJ = customer-java/src/main/java/com/wiom. CA = CustomerApp-KOTLIN. TK = tickets-service-net/i2e1-tickets/Tickets. PAY = payments-service/src/main/java/com/wiom/payments.

##### §1 Boundary
- "holds a customer SD order in created (`CREATED`)" → customer-profile-service/…/enums/SecurityDepositStatus.java:3-10; CPS/service/impl/SecurityDepositServiceImpl.java:229-247
- "An app return request … opens it" → CA/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:510-523; CA/core/network/src/main/java/com/wiom/core/network/CustomerProfileApiService.kt:25-28; CPS/controller/SecurityDepositController.java:27-50
- "a lapse at R15 or R25 opens it" → CJ/service/processor/CustomerEventR15Processor.java:89; CJ/service/processor/CustomerEventR25Processor.java:99; CJ/service/impl/RouterPickupService.java:106-142
- "A pickup started by a CSP exit opens no order" → CJ/service/impl/RouterPickupService.java:76-183 (only writer of legacy record and order; exit starts go through csp-exit-service, see sources.md Round 2 ISS-NBREC-251)
- "Exits: paid; failed; waiting for UPI; processing; closed" → CPS/enums/SecurityDepositStatus.java:3-10
- "A close as picked (`ROUTER_PICKED`) releases the refund" → CJ/service/impl/TicketService.java:298-344
- "A close as retained (`RECOVERED`) releases nothing" → CJ/service/impl/TicketService.java:298 (only ROUTER_PICKED handled); TK/Controllers/v1/KaptureTicketController.cs:1336-1341
- [superseded by Fix pass 3, 2026-10-15: two release doors] "No TAS task outcome and no Asset Custody OS state reaches the order" → csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:148-151; customer-java/src/main/java/com/wiom/controller/RouterPickupController.java:25-43
- "Polygon service's config owns the pickup charge and late-fee tiers" → polygon/src/main/java/com/wiom/polygon/polygon_service/entities/SecurityDepositConfig.java:29-56

##### §2 Diagram 1 (opening the order)
- "choose home pickup or self-drop, give a UPI ID" → CA/core/data/…/RenewalRepository.kt:510-523
- "APP->>PAY: check the UPI ID" → CA/core/data/…/RenewalRepository.kt:388-389; CA/core/network/src/main/java/com/wiom/core/network/PaymentsUpiApiService.kt:9; payments-service/…/adapter/rest/controller/PayoutController.java:60
- "APP->>CPS: return request with UPI ID and choice" → CA/core/network/…/CustomerProfileApiService.kt:25-28; CPS/controller/SecurityDepositController.java:27-50
- "CPS->>CB: raise the pickup (step 1)" → CPS/service/impl/SecurityDepositServiceImpl.java:166-172; customer-java/src/main/java/com/wiom/controller/SecurityDepositController.java:108-116
- "open order: deposit less pickup charge, late fee usually 0" → CPS/service/impl/SecurityDepositServiceImpl.java:203-223
- "Note: sees deposit, charges and refund before submitting" → CA/feature/renewal/src/main/java/com/wiom/feature/renewal/ui/RouterPickupSummaryScreen.kt:51-54, 132-175
- "CB->>CPS: return request, no UPI ID, self-drop off" → CJ/service/impl/RouterPickupService.java:130-138
- "open order with the pickup charge" → CPS/service/impl/SecurityDepositServiceImpl.java:217-220
- "CPS-->>C: message quoting the refund" (lapse) → CPS/service/impl/SecurityDepositServiceImpl.java:286-306
- "schedule late-fee step-ups, counted from the day the order opened" → CPS/service/impl/SecurityDepositServiceImpl.java:252-259, 1141-1153; CJ/controller/EventSchedulerController.java:74-90
- "opt A step-up event fires, order still created with no UPI ID" → CPS/service/impl/SecurityDepositServiceImpl.java:767-786
- "CB->>CPS: raise the late fee" → CJ/service/processor/LateFeeEventProcessor.java:48-68
- "message with the lower refund" → CPS/service/impl/SecurityDepositServiceImpl.java:839-857
- "self-drop switched on or off, or a UPI ID added" / "remove or add back the pickup charge, keep the late fee" → CPS/service/impl/SecurityDepositServiceImpl.java:89-153, 523-572
- "waive the late fee, once, while created or waiting for UPI" → CPS/service/impl/SecurityDepositServiceImpl.java:888-930; wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:227-232
- "send an add-UPI reminder, if no UPI ID" → CPS/service/impl/SecurityDepositServiceImpl.java:1359-1380; wiom-hub/…/NetBoxReturnRequests.tsx:252-259
- "until the pickup closes the app shows active or grace period by plan dates, with recharge and cancel" → CJ/service/impl/CustomerServiceV2.java:76-80, 1128-1143; CA/feature/renewal/…/viewmodel/ManageViewModel.kt:80-95

##### §2 Diagram 2 (release and payout)
- "Legacy task side reports the Netbox recovered" / "close as picked" → TK/StartUpClass/BootsStrapServices.cs:114-123
- "Wiom CX user resolves the case in Kapture" / "resolve as picked or as retained" → TK/Controllers/v1/KaptureTicketController.cs:1292-1301, 1331-1349
- "LEG->>CB: pickup record closed, with its resolution" → TK/Services/TicketService.cs:1116-1176; CJ/service/handler/CustomerFunctions.java:778-788
- "Closed as retained: nothing is released" → CJ/service/impl/TicketService.java:298
- "free the Netbox in the Netbox remote service, stop autopay, mark the customer removed, schedule archival" → CJ/service/impl/TicketService.java:298-330
- "CB->>CPS: release the refund" → CJ/service/impl/TicketService.java:332-344
- "order to waiting for UPI" / "add-UPI message" → CPS/service/impl/SecurityDepositServiceImpl.java:343-377
- "C->>APP: add a UPI ID" / "APP->>CPS: UPI ID" → CPS/controller/SecurityDepositController.java:37-42; CPS/service/impl/SecurityDepositServiceImpl.java:465-513
- "order to processing" → CPS/service/impl/SecurityDepositServiceImpl.java:379-382
- "one UPI payout, keyed on the order" → CPS/service/impl/SecurityDepositServiceImpl.java:387-398; PAY/application/usecase/PayoutService.java:71-77
- "refund started message" → CPS/service/impl/SecurityDepositServiceImpl.java:401-418
- "PAY->>CB: payout succeeded or failed" → payments-service/…/application/webhook/RazorpayWebhookHandler.java:255-262
- "CB->>CPS: payout result" → CJ/config/RabbitMQConsumerConfig.java:105-131
- "order to paid" / "refund paid message" → CPS/service/impl/SecurityDepositServiceImpl.java:1459-1473
- "order to failed" / "told nothing, and nothing retries" → CPS/service/impl/SecurityDepositServiceImpl.java:1474-1479
- "The customer recharges at any point" / "close the order (step 5)" → CJ/service/impl/InternetPlanProcessor.java:592-598; CPS/service/impl/SecurityDepositServiceImpl.java:937-961

##### §2 Actions and branches
- "ignoring any failure of that last call" → CJ/service/impl/TicketService.java:333-343
- "Self-drop chosen → no pickup charge; a CSP pickup is still raised" → CPS/service/impl/SecurityDepositServiceImpl.java:166-172, 217-220
- "a UPI ID added in the app reruns action 6" → CPS/service/impl/SecurityDepositServiceImpl.java:465-513
- "Closed as retained → nothing on this path closes the order" → CJ/service/impl/TicketService.java:298; CPS close callers: CJ/service/impl/InternetPlanProcessor.java:594, CJ/service/impl/RouterPickupService.java:240
- "Payout fails → order failed; it ends there" → CPS/service/impl/SecurityDepositServiceImpl.java:1474-1479 (no retry path in CPS or customer-java)

##### §3 What each actor sees
- "the app's summary works out its own late charge and refund from the deposit details" → CA/feature/renewal/…/ui/RouterPickupSummaryScreen.kt:51-54; CPS/service/impl/SecurityDepositServiceImpl.java:655-662
- "the app reads only the order's status and UPI flag" → CA/core/model/src/main/java/com/wiom/core/model/RenewalModels.kt:265-288; CPS/service/impl/SecurityDepositServiceImpl.java:721-748
- "shows active or grace period with recharge and cancel" → CJ/service/impl/CustomerServiceV2.java:1128-1143; CA/feature/chat/…/viewmodel/ChatViewModel.kt:705-712; CA/feature/renewal/…/ManageViewModel.kt:80-95
- "waiting for UPI: … the app still offers recharge" → CJ/service/impl/CustomerServiceV2.java:1121-1123, 1145-1147; CA/feature/chat/…/ChatViewModel.kt:705-708
- "the payments service answers the repeat as a success … second refund-started message" → PAY/application/usecase/PayoutService.java:93-124; CPS/service/impl/SecurityDepositServiceImpl.java:396-418
- "payout failed: … chat view falls back to net active" → CPS/service/impl/SecurityDepositServiceImpl.java:1412-1414; CA/feature/chat/…/ChatViewModel.kt:705-712
- "the order takes no new UPI ID" → CPS/service/impl/SecurityDepositServiceImpl.java:452-460, 146-153
- "Netbox detached with no open order: refund complete and refuses recharge" → CJ/service/impl/CustomerServiceV2.java:1040-1045, 1091-1106, 1117-1120; CA/feature/chat/…/ChatViewModel.kt:2030-2037
- "CSP, Technician: … completion does not release it" → csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:148-151
- "Wiom CX user: no custody check; fixed system id" → TK/Controllers/v1/KaptureTicketController.cs:1331-1349

##### §4 Rules, timers and money
- "refund = deposit − late fee − pickup charge; self-drop removes the pickup charge" → CPS/service/impl/SecurityDepositServiceImpl.java:216-223
- "The payout sends the amount stored on the order" → CPS/service/impl/SecurityDepositServiceImpl.java:387-394
- "reads the pickup charge and tiers only when … deposit config id with a deposit above ₹0" → CPS/service/impl/SecurityDepositServiceImpl.java:198-214
- "tiers count days since the order opened; starts at ₹0 unless a tier starts at day 0" → CPS/service/impl/SecurityDepositServiceImpl.java:211-212, 963-997
- "A step-up applies only while created, no UPI ID, no waiver" → CPS/service/impl/SecurityDepositServiceImpl.java:767-786
- "App orders carry a UPI ID" → CA/core/data/…/RenewalRepository.kt:510-523
- "Each step-up reprices from the customer's config at that moment" → CPS/service/impl/SecurityDepositServiceImpl.java:788-815
- "switching self-drop removes or adds back the pickup charge and leaves the late fee" → CPS/service/impl/SecurityDepositServiceImpl.java:95-138, 529-572
- "A lapse re-raise sends self-drop off" → CJ/service/impl/RouterPickupService.java:133
- "above ₹0 and at most ₹500 (code constant)" → PAY/application/usecase/PayoutValidationService.java:62-79; PAY/domain/model/PayoutPolicy.java:24
- "keys the payout on the order: a repeat … replays the stored status" → PAY/application/usecase/PayoutService.java:71-77, 93-124
- "per-customer duplicate checks are removed in code" → PAY/application/usecase/PayoutValidationService.java:48-51
- "A close-all message … writes closed as picked without that report" → TK/StartUpClass/BootsStrapServices.cs:345-357; TK/Services/TicketService.cs:2294-2305, 2212-2260
- "success marks paid and sends a message; failure marks failed, sends nothing" → CPS/service/impl/SecurityDepositServiceImpl.java:1459-1479
- "any plan activation closes the open order, whatever its status" → CJ/service/impl/InternetPlanProcessor.java:592-598; CPS/service/impl/SecurityDepositServiceImpl.java:937-961
- "archives the customer 30 minutes later (code default)" → CJ/service/impl/TicketService.java:319-330
- "neither … checks who calls" → customer-profile-service/pom.xml (no security starter); sources.md Round 2 ISS-NBREC-250
- "UPI check is format only: an '@' and 5 to 100 characters" → CPS/validation/ValidationUtils.java:47, 51

##### §5 Levers
- "Polygon config API; an edit makes a new config" → polygon/src/main/java/com/wiom/polygon/polygon_service/services/securitydeposit/SecurityDepositConfigService.java:156-187
- "an open order keeps its stored config id" → CPS/service/impl/SecurityDepositServiceImpl.java:235
- "Detached-Netbox rule: lookup error = attached; no result = detached" → CJ/service/impl/CustomerServiceV2.java:1091-1106

##### §6 Upstream, downstream and interfaces
- "TAS emits a customer-addressed recovery event when a pickup task completes" → csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:215; …/InboundEventProcessingServiceImpl.java:285; …/domain/event/outbound/EsNbrecDeviceRecoveryConfirmed.java:9-20
- "in repo config only Asset Custody OS subscribes" → csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:149 (sole subscriber in any service's application.yml)
- [superseded by Fix pass 3, 2026-10-15: the route's request is TAS's event; routing is registry data] "picked route has no readable caller" → customer-java/src/main/java/com/wiom/controller/RouterPickupController.java:25
- [superseded by Fix pass 3, 2026-10-15: a warehouse return with an open task makes TAS emit the customer-addressed event] "A warehouse return does not reach the order" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:436-452
- "CSP wallet withdrawal retries once on another rail, then reverses" → csp-os-yaml/services/csp-payment-settlement-service/…/RazorpayWebhookService.java:26-29, 85-92; csp-payment-settlement-service/src/main/resources/application.yml:238-239
- "by-customer route already returns deposit, late fee, pickup charge and refund" → CPS/service/impl/SecurityDepositServiceImpl.java:721-748
- "recovery-confirmed event names the connection, not the customer" → csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:448-451

##### §7 Design hazards
- ISS-NBREC-69, -72, -30, -140, -143, -252, -250: wording from _maintainer/issues-register.md (Critical section); code spots re-checked: PAY/application/usecase/PayoutValidationService.java:48-51; CA/feature/chat/…/navigation/ChatNavGraph.kt (sources.md Round 2); CJ/service/impl/RouterPickupService.java:133 with CPS/…/SecurityDepositServiceImpl.java:112-138; CPS/…/SecurityDepositServiceImpl.java:788-815; CPS/…/SecurityDepositServiceImpl.java:203; CJ/controller/EventSchedulerController.java:87 (getLocalValue); customer-profile-service/pom.xml.

### steps/08-after-recovery.md (v5)

#### Sources · steps/08-after-recovery.md (v5)

Checked in the SRC snapshot (pinned refs). ACO = csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody. CSI = ACO/application/impl/CustodyStateServiceImpl.java. AIE = ACO/application/impl/InboundEventProcessingServiceImpl.java. INV = inventory-service/src/main/java/com/wiom/inventory/application. GW = csp-os-yaml/services/csp-gateway-service.

##### §1 Boundary
- "in CSP stock (`IDLE`), after a scan or a Wiom Ops photo approval" → ACO/domain/service/NetboxCustodyStateMachine.java:65-66; AIE:925-955
- "awaiting hand-back after a CSP return" → CSI:277-310
- "an accepted customer drop-off" → CSI:1016-1072; GW/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java (acceptCustomerReturn, EP-10); GW/…/netbox/controller/NetboxController.java:276-277
- "a carry-fee cap recall" → CSI:1990-2020
- "exit offboarding at S5" → AIE:324-368
- "lost or written off" → ACO/domain/service/NetboxCustodyStateMachine.java:90-96, 113-116
- "returned (terminal for the episode) after a warehouse return from any state" → ACO/domain/service/NetboxCustodyStateMachine.java:120-123, 148-154; CSI:345-371
- "deployed after an install on a new connection" → AIE:372-412; NetboxCustodyStateMachine.java:58-62
- "lost after the hand-back window" → CSI:627-665
- "written off after the write-off window or exit completion" → CSI:667-711; AIE:193-214
- "Asset Custody OS owns custody, the returner and the sweeps" → CSI:400-410, 627-677
- "inventory system owns physical stock and the CSP's eligible stock limit" → INV/services/impl/InventoryServiceImpl.java:445-455, 536-560
- "Connection Lifecycle OS owns the connection's end" → csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1417-1482

##### §2 Diagram 1 (warehouse return)
- "Netbox in CSP stock, a carry-fee spell opens where eligible" → AIE:954-955
- "install completed with this Netbox" / "move to deployed" → AIE:372-412
- "CSP->>APP: return this Netbox" / "return request, through the CSP gateway" → GW/…/netbox/controller/NetboxController.java:178-184; wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt:1070-1086
- "move to awaiting hand-back, CSP as starter, pause carry fee" → CSI:280-296
- "return-requested goes out, no service listens" → CSI:305-307; no DEVICE_RETURN_REQUESTED subscription in any csp-os-yaml services/*/src/main/resources/application.yml (grep)
- "sees days left and a loss warning, no collection date" → wiom-csp-app/…/DeviceDetailScreen.kt:1070-1086; CSI:2336-2342
- "cancel the return" / "restore the earlier state, resume carry fee" → CSI:2349-2398; GW/…/NetboxController.java:212
- "who collects … UNKNOWN. The CSP app calls them a Wiom agent" → wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/components/AgentVisitSheet.kt:83-85
- "WH->>INV: log the batch as returned by CSP or by RA" → INV/services/impl/PyropsServiceImpl.java:100-113
- "mark in warehouse. By CSP raises the eligible limit, by RA logs a loss against the CSP" → INV/services/impl/InventoryServiceImpl.java:445-455, 493-510, 546-556
- "INV->>BR: one returned message per batch" → INV/services/impl/InventoryServiceImpl.java:457, 512; INV/InventoryRequestDomainEventListener.java:68-72; INV/MessageProducer.java:27-33
- "BR->>ACO: confirm return, once per Netbox" → csp-os-yaml/services/csp-bridge-service/src/main/java/io/wiom/csp/csp_bridge_service/infrastructure/rabbitmq/InventoryDeviceReturnedConsumer.java:32-38
- "move to returned from any state, record returner type, flag anomalies, close carry fee and the episode" → CSI:349-383, 400-410, 456-468, 478-512
- "ACO->>CLO: Netbox returned, for its current or last connection" → CSI:367-369, 439-443
- "deactivate the connection from any state" → csp-connection-lifecycle-service/…/InboundEventProcessingServiceImpl.java:1429-1465; csp-connection-lifecycle-service/src/main/resources/application.yml:140
- "ACO->>COMP: recovery confirmed, returned to warehouse" → CSI:447-452
- "recovery payout to the holding CSP, inside the payout cut-off" → csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:1039-1066; csp-compensation-service/…/domain/model/RecoveryMethod.java:19-20
- "re-dispatch in a new custody episode" → ACO/application/impl/DeviceOrderServiceImpl.java:306-313; NetboxCustodyStateMachine.java:156-170

##### §2 Diagram 2 (hand-back without a return)
- "recall as a system return, to awaiting hand-back, carry fee ends" → CSI:1990-2020
- "turn paused CSP returns at the cap into system returns" → CSI:2066-2089
- "accept the customer's return" / "deployed to awaiting hand-back as a system return, carry fee ends" → CSI:1016-1060; GW/…/NetboxController.java:276-277
- "EXIT->>ACO: exit stage S5" → csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit/application/impl/ExitServiceImpl.java:718; ACO resources application.yml:126
- "move every Netbox with a legal move, deployed included, to awaiting hand-back" → AIE:338-364; NetboxCustodyStateMachine.java:52-62
- "EXIT->>PSO: exit stage S5" → csp-payment-settlement-service/src/main/resources/application.yml:112
- "release the Security Deposit balance and complete the exit" → csp-payment-settlement-service/…/application/impl/InboundEventProcessingServiceImpl.java:354-363; …/WalletServiceImpl.java:1456-1486
- "PSO->>ACO: exit completed" → csp-payment-settlement-service/…/WalletServiceImpl.java:1486; ACO resources application.yml:123
- "write off every Netbox awaiting hand-back" → AIE:193-214
- "ACO->>PSO: liability settled" → CSI:705-707; csp-payment-settlement-service/src/main/resources/application.yml:108
- "post a ₹0 deposit forfeiture" → csp-payment-settlement-service/…/InboundEventProcessingServiceImpl.java:244-253 (depositApplied 0L); …/DepositServiceImpl.java:229-259
- "a system return offers no cancel" → ACO/domain/service/NetboxCustodyGuards.java:156-159; GW/…/netbox/service/ActionWindowBuilder.java:123-125
- "SCH->>ACO: run the hand-back sweep" → GW/src/main/resources/application.yml:114-117; ACO/api/BatchTriggerController.java:76-79
- "move to lost, reason hand-back timeout" → CSI:627-647
- "ACO->>COMP: Netbox lost" → CSI:653-655; csp-compensation-service/src/main/resources/application.yml:148
- "price the loss as Path A" → CompensationEventProcessingServiceImpl.java:1153-1161
- "hears nothing until the deduction posts" → csp-notification-service/…/api/InboundEventController.java:940-944 (device-loss-settled push); no custody-state subscription in csp-notification-service application.yml
- "write off the same Netboxes on its own window" → CSI:667-677; ACO/api/BatchTriggerController.java:84-87

##### §2 Actions and branches
- "Returned by RA (3PL) → episode closes as lost" → ACO/domain/model/LiabilityDisposition.java:25-31; CSI:458-468
- "Return of a Netbox still awaiting recovery → Compensation OS pays the holding CSP" → CSI:447-451 (ownerCspId)

##### §3 What each actor sees
- "keeping it uses ordering room" → ACO/application/impl/ProvisioningEngineImpl.java:93-101; csp-asset-custody-service/src/main/resources/application.yml:243-245
- "days-left count runs on the hand-back window" → CSI:2336-2342
- "deadline date shown is 7 days after the hand-back started (CSP gateway code default)" → GW/…/netbox/service/NetboxFacadeService.java:1170-1174; GW/…/netbox/config/NetboxProperties.java:45; GW/src/main/resources/application.yml:291
- "exit-stage push" → csp-notification-service/src/main/resources/application.yml:149-150; …/InboundEventController.java:778-781
- "warehouse's by-CSP or by-RA choice alone decides payout, disposition and a loss log" → INV/services/impl/PyropsServiceImpl.java:100-113; CSI:478-495; LiabilityDisposition.java:25-31
- "no push for the return, and none for a payout earned by a warehouse return" → csp-notification-service/…/translate/EventTranslator.java:286-291; CompensationEventProcessingServiceImpl.java:1059-1060
- "Connection Lifecycle OS deactivates the connection; nothing tells the customer" → csp-connection-lifecycle-service/…/InboundEventProcessingServiceImpl.java:1484-1488 (log only)
- "Asset Ledger shows state, days in state and loss reason, and offers mark lost" → wiom-hub/src/containers/csp-asset/asset-ledger/AssetLedgerTable.tsx:34-167

##### §4 Rules, timers and money
- "accepts a warehouse return from every state except returned. It flags, never rejects" → ACO/domain/service/NetboxCustodyStateMachine.java:148-154; CSI:349-356
- "Only the returner type reaches it from the warehouse" → CSI:497-499; InventoryDeviceReturnedConsumer.java:24-34
- "by CSP counts as the CSP; by RA as 3PL; unknown as the CSP" → CSI:488-495
- "CSP return closes as returned; 3PL as lost" → LiabilityDisposition.java:25-31
- "flags every 3PL return and any return of a deployed Netbox" → CSI:501-512
- "No readable service reads the flags" → CSI:400-414 (written to return event and audit only)
- "pays the holding CSP's recovery payout … inside the payout cut-off (30 days, code default)" → CSI:447-451; CompensationEventProcessingServiceImpl.java:1039-1049
- "A return from any other state pays nothing and reverses no loss charge or write-off" → NetboxCustodyStateMachine.java:145; CSI:445-452
- "a spell opens when the Netbox reaches CSP stock (Carry Fee Idle Days Threshold 7, cap 25 code defaults)" → AIE:954-955; csp-asset-custody-service/src/main/resources/application.yml:167-172
- "A CSP return pauses it and a cancel resumes it" → CSI:295-296, 2375-2384
- "warehouse return, install, system return, cap recall, write-off and exit retrieval close it" → CSI:382, 1059, 690; AIE:352, 412
- "by-CSP raises the eligible stock limit when the earlier status allows; by-RA logs a loss" → INV/services/impl/InventoryServiceImpl.java:445-455, 493-510
- "check for an active plan on returns is removed in code" → INV/services/impl/InventoryServiceImpl.java:601-624
- "sweep moves … to lost, reason `RETRIEVAL_TIMEOUT`" → CSI:627-647
- "reads state and start date alone" → CSI:628-630
- "second sweep takes the same Netboxes on its own window" → CSI:667-677
- "liability to capped carry fee plus Netbox value" → CSI:683-684
- "₹0 deposit forfeiture" → csp-payment-settlement-service/…/InboundEventProcessingServiceImpl.java:244-253
- "CSP gateway routes the hand-back sweep; no route for the write-off sweep" → GW/src/main/resources/application.yml:114-117 (only evaluate-retrieval-lost)
- "cancel only a CSP-started return … checks the starter type, not which CSP" → CSI:2360-2367; NetboxCustodyGuards.java:156-159
- "at S5 … skipping awaiting recovery, lost and written off" → AIE:338-345; NetboxCustodyStateMachine.java:65-69, 90-96, 113-116
- "On the same S5, Payment Settlement OS completes the exit, and Asset Custody OS writes off" → csp-payment-settlement-service/…/InboundEventProcessingServiceImpl.java:354-363; AIE:193-214
- "deactivation timer is removed in code" → csp-connection-lifecycle-service/…/infrastructure/scheduling/ConnectionTimeoutScheduler.java:116-137
- "no readable service sends the completion" → DEACTIVATION_COMPLETE appears only inside csp-connection-lifecycle-service and csp-event-contracts (grep across SRC)
- "re-dispatches only a returned Netbox" → NetboxCustodyStateMachine.java:166-170; DeviceOrderServiceImpl.java:308-309

##### §5 Levers
- "Hand-back window / write-off window: no code default" → csp-asset-custody-service/src/main/resources/application.yml:205, 209
- "Free-stock threshold per type, no code default" → application.yml:243-245

##### §6 Upstream, downstream and interfaces
- "count of the CSP's Netboxes custodied, deployed, in stock, awaiting recovery, awaiting hand-back or in late-recovery hold" → NetboxCustodyStateMachine.java:186-193
- "a loss, return or write-off lowers it" → CSI:657-661, 421-434
- "NetBox credit" → wiom-csp-app/feature/wallet/src/main/java/com/wiom/csp/feature/wallet/ui/DepositDetailScreen.kt:244-245
- "refund never hears of a warehouse return" → CSI:436-452 (no customer-side event)
- "CSP gateway turns a 'damaged' report into a plain return request" → GW/…/netbox/service/NetboxFacadeService.java (reportCondition, EP-8: DAMAGED branch calls initiateReturn)
- "confirm-return accepts a returner type and a returner id; the warehouse message carries no id" → CSI:358-363; InventoryDeviceReturnedConsumer.java:24-34

##### §7 Design hazards
- ISS-NBREC-13, -79, -245, -191, -188, -52, -55: wording from _maintainer/issues-register.md (Critical section); code spots re-checked: CSI:447-452; InventoryDeviceReturnedConsumer.java:35-37 and INV/MessageProducer.java:30-33 (log and drop); INV/InventoryRequestDomainEventListener.java:71 (event id = return type) with CSI:339-343; AIE:338-345 and AIE:193-214; AIE:946-955.


## v5 pass 1 (2026-10-06) · changed diagrams and claims

Paths are relative to the snapshot; `ACO`, `TAS` and `CPS` abbreviate the asset custody, TAS netbox_recovery and customer profile service source roots.

### 00-core.md §3 systems map
- Customer app → customer profile service (return request, UPI ID, self-drop): `CustomerApp-KOTLIN/core/data/.../RenewalRepository.kt:510-523`
- Customer profile service → customer backend (raise, step-ups): `CPS/service/impl/SecurityDepositServiceImpl.java:166-172,198-223`
- Customer backend → bridge → CRV: `csp-bridge-service/.../PaymentConfirmedConsumer.java:41-60`
- CAEO → Connection Lifecycle OS (rescue intent): `csp-customer-access-service/.../InboundEventProcessingServiceImpl.java:461-487`
- Connection Lifecycle OS → Renewal Validator, Capacity Coverage OS: `csp-connection-lifecycle-service/.../InboundEventProcessingServiceImpl.java:1275-1295` and the rescue service
- Wiom Hub → Asset Custody OS (Blocked pickup, mark lost): `wiom-hub/src/api/csp-asset-custody-service.ts:10,50-73,135-154`; `csp-asset-custody-service/src/main/resources/public-endpoints.yml:39-63`
- Wiom Hub → customer profile service (waiver, reminder): `wiom-hub/src/api/securityDeposit.ts:52-70`; `CPS/service/impl/SecurityDepositServiceImpl.java:907-930`
- Asset Custody OS ↔ Payment Settlement OS (loss reversal, custody reconfirmed, liability settled, exit completed): `csp-payment-settlement-service/.../WalletServiceImpl.java:1485-1494`; `csp-payment-settlement-service/src/main/resources/application.yml:108,130,134`
- Payout push from Compensation OS, reversal push from Asset Custody OS: `csp-notification-service/.../translate/EventTranslator.java:288-301,654-700`
- Customer messages through the messaging orchestrator: `CPS/service/impl/SecurityDepositServiceImpl.java:273-278,309-327,367-372`; `customer-java/.../RouterPickupService.java:283-292`

### 00-core.md §4 journey and §6 states
- Report unable from pending; final rejection back to under way: `TAS/domain/service/CandidateStateMachine.java:84-99`; `TAS/application/impl/VerificationCallbackServiceImpl.java:206-226`
- Restore from lost or written off (rescue, bind): `ACO/application/impl/InboundEventProcessingServiceImpl.java:620-660,894-902`
- Accepted drop-off, refused on deployed: `ACO/application/impl/CustodyStateServiceImpl.java:1012-1059`; `ACO/domain/service/NetboxCustodyStateMachine.java:40-117`
- Custodied, damaged and late-recovery hold states; exposure count: `ACO/domain/service/NetboxCustodyStateMachine.java:40-110`; `ACO/application/impl/CustodyStateServiceImpl.java:1161-1185`
- Order closed unpaid on recharge: `customer-java/.../InternetPlanProcessor.java:592-598`; `CPS/service/impl/SecurityDepositServiceImpl.java:935-959`

### Steps
- 01 · task CSP from the signal, charge to the holder (ISS-NBREC-254): `ACO/application/impl/InboundEventProcessingServiceImpl.java:83,103-111,805-826`; reassignment-complete has consumers only (`csp-tas-service/.../install/domain/event/inbound/ReassignmentComplete.java`; no publisher in main code)
- 01 · R7 only for monthly autopay V2: `customer-java/.../InternetPlanProcessor.java:651-657`; `customer-java/.../CustomerEventT24Processor.java:84-106`
- 01 · raise repeated on a lapse: `customer-java/.../RouterPickupService.java:106-174`
- 01, 07 · raise and cancel by account query parameter: `customer-java/.../controller/SecurityDepositController.java:108-149`
- 02 · reward line only while actionable: `csp-gateway-service/.../home/service/NbrecRecoveryRewardEnricher.java:44-51`
- 02 · global loss sweep: `ACO/application/impl/CustodyStateServiceImpl.java:1930-1941`; `ACO/api/BatchTriggerController.java:100-104`
- 02, 06 · mark lost reason and TAS ignoring it: `ACO/application/impl/CustodyStateServiceImpl.java:1499-1522`; `TAS/application/impl/InboundEventProcessingServiceImpl.java:176-196`; `csp-asset-custody-service/src/main/resources/application.yml:325` (no fallback)
- 03 · success sheet from an empty commission: `csp-gateway-service/.../home/service/HomeFacadeService.java:436-437`; `wiom-csp-app/feature/home/.../viewmodel/HomeViewModel.kt:3239-3241`
- 05 · recharge with the Netbox in CSP stock restores nothing: `ACO/application/impl/InboundEventProcessingServiceImpl.java:629-636,719-724`
- 05 · ended-plan cancel answers cancelled: `customer-java/.../RouterPickupService.java:211-213,271-298`; `CustomerApp-KOTLIN/core/data/.../RenewalRepository.kt:539-545`
- 06 · install credit's only posture guard is exit: `csp-compensation-service/.../CompensationEventProcessingServiceImpl.java:88-94`; `.../domain/service/CompensationGuards.java:15-24`; wallet holds `csp-payment-settlement-service/.../WalletServiceImpl.java:283-290,1586-1594,1803-1822`
- 06 · customer return has no readable sender: `csp-compensation-service/.../domain/model/RecoveryMethod.java:7-21`; `ACO/api/InboundEventController.java:148-167`; `TAS/application/impl/CandidateCommandServiceImpl.java:203`
- 07 · three UPI entries send self-drop off: `CustomerApp-KOTLIN/feature/chat/.../ChatViewModel.kt:2175-2184`; `CustomerApp-KOTLIN/feature/renewal/.../RenewalNavGraph.kt:268-292`; `CPS/service/impl/SecurityDepositServiceImpl.java:520-575`
- 07 · payout result overwrites a close; paid-order guard: `CPS/service/impl/SecurityDepositServiceImpl.java:75-86,1445-1479`
- 08 · exit retrieval sets no starter: `ACO/application/impl/InboundEventProcessingServiceImpl.java:270-363`; `ACO/application/impl/CustodyStateServiceImpl.java:2360-2367`; `ACO/domain/service/NetboxCustodyGuards.java:156-160`

## v5 pass 2 (2026-10-06) · grader leads

- Core §8 reassignment row, §6 `REASSIGNED`, step 01 "Which CSP", ISS-NBREC-254: Connection Lifecycle OS changes a connection's CSP only on reassignment-complete, only while active or paused (`csp-connection-lifecycle-service/.../InboundEventProcessingServiceImpl.java:1118-1160`); Demand Allocation declares but never builds the event (`csp-demand-allocation-service/src/main/resources/application.yml:170`; `.../infrastructure/messaging/EventSender.java:41`; no `new ReassignmentComplete` or `new ReallocationInitiated` in main code); Asset Custody OS subscriptions omit the connection CSP change (`csp-asset-custody-service/src/main/resources/application.yml:115-165`); its reallocation handler needs deployed and a deactivated connection (`ACO/application/impl/InboundEventProcessingServiceImpl.java:124-190`; `ACO/domain/service/NetboxCustodyStateMachine.java:60-67`); separate migration loaders (`csp-connection-lifecycle-service/.../application/ConnectionMigrationService.java`; `ACO/api/NetboxCustodyMigrationService.java`).
- Step 03 "Who holds it after a scan": the recovery-confirmed handler moves the Netbox to CSP stock and opens carry fee without changing the holder (`ACO/application/impl/InboundEventProcessingServiceImpl.java:911-960`).
- Step 05 recharge close keys, step 07 branch, ISS-NBREC-257: order closed by account (`customer-java/.../InternetPlanProcessor.java:590-596`); legacy close by NAS ID (`customer-java/.../TaskExecutionService.java:520-535`; `customer-java/.../CustomerFunctions.java:96-98`; `tickets-service-net/.../BootsStrapServices.cs:255-280`); account-wide release (`customer-java/.../TicketService.java:285-336`); release needs a non-closed order (`CPS/service/impl/SecurityDepositServiceImpl.java:335-342`).

## v5 pass 3 (2026-10-06) · grader round 2 leads

- Step 03 diagram, actions 5, §4 "Proof"; ISS-NBREC-41: blank one-pixel proof in both apps (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:175-185`; `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NbrecOcrScanScreen.kt:128-134`).
- Step 03 action 4, 6, branch and §5 rows: 7-second timeout and fail screen after each miss, scan again or "Need more help?" in both apps (`Technician-App/.../netbox/NbrecOcrScanScreen.kt:79,147-156,272-281`; `wiom-csp-app/.../netbox_recovery/NbrecOcrScanScreen.kt:102,221,403-410`); Technician label check 25% (`Technician-App/.../netbox/scanner/RouterTextVerifier.kt:9,45`); "Need more help?" goes to the photo primer (`Technician-App/app/src/main/java/com/wiom/technician/navigation/TechnicianNavHost.kt:592-597`).
- Step 03 §3 Technician sheet shows no amount (`Technician-App/.../netbox/NbrecRewardSurfaces.kt:52,94,117,126`; `Technician-App/app/src/main/assets/netbox_recovery_labels_hi_en.json:470-492`).
- Step 06 §5 loss-sweep route (`csp-os-yaml/services/csp-gateway-service/src/main/resources/application.yml:100-105`; `ACO/api/BatchTriggerController.java:99-106`).
- Core §8 Wiom Net row (`customer-java/src/main/java/com/wiom/service/processor/CustomerEventT18Processor.java:147-200`; T18 scheduled only on monthly recharges, `customer-java/.../InternetPlanProcessor.java:651-657`).

## v5 pass 4 (2026-10-06) · terminology pass

- Outstanding Netbox Count: Asset Custody OS's count over six custody states, emitted as the CSP exposure-changed event (`csp-os-yaml/services/csp-asset-custody-service/.../application/impl/DeviceOrderServiceImpl.java:472-475`; the repository count used by `DepositSummaryServiceImpl.java:23`).
- Netbox credit, and no rupee Netbox Risk Exposure: Payment Settlement OS turns the Security Deposit balance into a Netbox ceiling (`csp-os-yaml/services/csp-payment-settlement-service/.../application/impl/SdProvisioningServiceImpl.java:40-79`); Asset Custody OS subtracts the count (`.../asset_custody/application/impl/DepositSummaryServiceImpl.java:18-39`). No code in the snapshot computes a rupee exposure net of the deposit (searched every repo for risk-exposure names).
- Exit stage names (execution, offboarding, exit complete) come from the stage enum's comments (`csp-os-yaml/services/csp-exit-service/.../domain/model/ExitState.java:3-11`).
- Warehouse returner types: `inventory-service/.../AppConstants.java:7-8`; Asset Custody OS's mapping to CSP and third party (`.../asset_custody/api/dto/ConfirmReturnRequest.java:12-13`).
- Lapse rule identifiers: `customer-java/.../TtlEventName.java:10-43`.

## v5 pass 5 (2026-10-07) · lifecycles and actions

Status field definitions (paths under `csp-os-yaml/services/` unless another repo is named):
- Netbox custody: `csp-asset-custody-service/.../domain/model/CustodyStatus.java` (13 values); allowed moves `.../domain/service/NetboxCustodyStateMachine.java:40-130`.
- Carry fee: `csp-asset-custody-service/.../domain/model/CarryFeeState.java`; moves `.../domain/service/CarryFeeStateMachine.java:28-62`; writes `.../application/impl/CarryFeeLifecycleServiceImpl.java:73,131,150,182,203,227,250,288`, `.../CarryFeeAccrualServiceImpl.java:331,416`.
- Pickup task: `csp-tas-service/.../netbox_recovery/domain/model/CandidateState.java`; moves `.../domain/service/CandidateStateMachine.java:55-90`; PROOF_SUBMITTED in memory only, `.../application/impl/CandidateCommandServiceImpl.java:96-101`.
- Photo check: `.../netbox_recovery/domain/model/VerificationStatus.java`; writes `InboundEventProcessingServiceImpl.java:146`, `CandidateCommandServiceImpl.java:109,202`, `VerificationCallbackServiceImpl.java:150,222`.
- Pickup badge: `.../netbox_recovery/domain/model/ThresholdState.java`; writes `InboundEventProcessingServiceImpl.java:139`, `ThresholdTimerServiceImpl.java:54,71`.
- Connection: `csp-connection-lifecycle-service/.../ConnectionState.java`; writes `.../application/impl/InboundEventProcessingServiceImpl.java:717,769,849,1312,1446-1457,1529-1540`; staff cancel `ConnectionRescueServiceImpl.java:34-45`.
- Customer security deposit order: `customer-profile-service/.../SecurityDepositStatus.java`; writes `.../service/impl/SecurityDepositServiceImpl.java:234,348,381,429,954,1461,1476`.
- Legacy pickup record: `tickets-service-net/i2e1-tickets/Tickets/Models/Ticket.cs:97-102` (status) and `:164-170` (resolution types); pickup records pass RESOLVED to CLOSED in `Services/TicketService.cs:1116-1133`; recharge close by NAS ID `StartUpClass/BootsStrapServices.cs:255-280`; Kapture status mapping `Controllers/v1/KaptureTicketController.cs:155-170`.
- CSP due: `csp-payment-settlement-service/.../infrastructure/persistence/RecoverableDueEntity.java:79-84,177-178`; writes `.../application/impl/InboundEventProcessingServiceImpl.java:970,1004,1063,1138,1151,1229,1245,1291`, `ReconciliationServiceImpl.java:256,415,476,497,602`, `WalletServiceImpl.java:897`.
- CSP exit: `csp-exit-service/.../domain/model/ExitState.java`; moves `ExitStateMachine.java:23-29`; triggers `.../application/impl/ExitServiceImpl.java:330,351,370,405,534,557,585,626,825-833`.
- Exit Netbox gate: `csp-exit-service/.../domain/model/CustodyStatus.java`; writes `ExitServiceImpl.java:239,559`.
- Customer status: `customer-java/src/main/java/com/wiom/model/WgStatus.java`; REMOVED written at `.../service/impl/TicketService.java:303-309`; the day-15 lapse check computes its own, `.../processor/CustomerEventR15Processor.java:72-77`; the app's status is computed in `.../service/impl/CustomerServiceV2.java:1019-1058`.

Netbox custody transitions (Asset Custody OS): deactivation `InboundEventProcessingServiceImpl.java:70`; Blocked pickup `BlockedPickupCorrectionServiceImpl.java:75-92`; recovery confirmed `InboundEventProcessingServiceImpl.java:911-960`; custody scan `CustodyStateServiceImpl.java:1334-1345` (from CUSTOMER_RECOVERY_PENDING), `:1595,1629` (from LOST), `:1661,1687` (from WRITTEN_OFF); report unable `InboundEventProcessingServiceImpl.java:815`; loss sweep `CustodyStateServiceImpl.java:1937`; rescue `InboundEventProcessingServiceImpl.java:620-660,719-724,880`; install `:403`; accept a self-drop `CustodyStateServiceImpl.java:1012-1059`; return `:283`; recall `:1133,2013`; exit `InboundEventProcessingServiceImpl.java:289,346`; cancel return `CustodyStateServiceImpl.java:2371`; hand-back sweep `:635`; write-off `:686`; warehouse return `:355-371`; mark lost `:1521`; late recovery and hand-over `:1170,1200`; reallocation `InboundEventProcessingServiceImpl.java:124-190`.

Custody reconfirmed deactivates the connection: emitted at `CustodyStateServiceImpl.java:1629,1687`; subscribed at `csp-connection-lifecycle-service/src/main/resources/application.yml:144`; handled at `InboundEventProcessingServiceImpl.java:1505-1540`.

Actions' "offered when" come from the claims already sourced in the v5 and pass 1–3 sections for each step (app gating, install-form states, Hub mark-lost states, cancel offer).

## v5 pass 6 (2026-10-07) · checker leads

- Custody reconfirmed carries no connection for a Netbox lost through this workflow: `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:1589-1590,1658-1659`; connection flagged deactivated at recovery start `.../InboundEventProcessingServiceImpl.java:71-75`, `BlockedPickupCorrectionServiceImpl.java:86-87`; Connection Lifecycle OS no-op `csp-connection-lifecycle-service/.../InboundEventProcessingServiceImpl.java:1494-1504`.
- Payment Settlement OS reverses on custody reconfirmed only from LOST: `csp-payment-settlement-service/.../application/impl/InboundEventProcessingServiceImpl.java:1090-1096`.
- CSP mark as lost: `wiom-csp-app/feature/netbox/.../ui/DeviceDetailScreen.kt:339-345,831-905`; `csp-gateway-service/.../netbox/service/ActionWindowBuilder.java:97-99`, `NetboxFacadeService.java:1480-1515`; `CustodyStateServiceImpl.java:231-275` (loss reason CSP custody loss, carry fee closed, count −1).
- Self-revert: `CustodyStateServiceImpl.java:2443-2529`; gateway offer `ActionWindowBuilder.java:104-111,210-212`; app uses custody scan for "found it" `DeviceDetailScreen.kt:1574-1615`.
- Wiom Ops mark lost leaves carry fee state: `CustodyStateServiceImpl.java:1520-1529`; resume without a fresh open `CarryFeeLifecycleServiceImpl.java:47-50`.
- Customer access and Connection copy: `csp-os-yaml/shared-libs/csp-event-contracts/.../enums/CaeoState.java:3-8`; writes `csp-customer-access-service/.../application/impl/InboundEventProcessingServiceImpl.java:264,305,317-385,438-440`; rescue intent gate `:478-490`.
- Deposit order replay: `customer-profile-service/.../SecurityDepositServiceImpl.java:333-337,379-433`; `payments-service/.../application/support/TransactionIdGenerator.java:76-95`, `.../application/usecase/PayoutService.java:93-124`; result handler ignores status `SecurityDepositServiceImpl.java:1433-1481`.
- Customer cancel closes the legacy record with resolution retained: `customer-java/.../RouterPickupService.java:55,246-262`; `tickets-service-net/.../BootsStrapServices.cs:255-280`.
- Pause exceeded has no sender: `csp-connection-lifecycle-service/.../InboundEventProcessingServiceImpl.java:1168-1210`.
- Netbox rescued sent on bind and activation: `csp-asset-custody-service/.../InboundEventProcessingServiceImpl.java:510-521,755-760`.

## v5 pass 7 (2026-10-07) · grader round 3 leads

- Connections list: `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/strip/drilldowns/ConnectionsDrilldown.kt:306-313,412-423`; `.../viewmodel/HomeViewModel.kt:3159-3189`; labels `wiom-csp-app/app/src/main/assets/assurance_strip_labels_v1.0_hi_en.json:6-9,22-25`; task ids stamped at load `csp-os-yaml/services/csp-gateway-service/.../assurance/service/AssuranceStripFacadeService.java:314-325`.
- Legacy photo check: `partner-slot/src/main/java/wiom/api/slotservice/enums/RouterVerificationStatus.java`; `.../controller/RouterController.java:21-33`; `.../service/impl/RouterServiceImpl.java:175-226` (PENDING-only, no approver); `.../service/impl/TaskServiceImpl.java:27-71` (verdict and force-close to the legacy task service); Wiom Hub screen `wiom-hub/src/constants/Menus.tsx:249-257`, `wiom-hub/src/api/partner.ts:114-131`.
- Kapture removes the legacy task: `tickets-service-net/i2e1-tickets/Tickets/Controllers/v1/KaptureTicketController.cs:1333-1365`.
- Hub customer detail legacy fields: `wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:290-294,469-489`.
- Chat cancel by customer state: `booking-service-java/src/main/java/com/wiom/config/workflow/CustomerStateIntentWorkflowMapping.java:51,72,94,109,121`; `.../domain/enums/CustomerWorkflows.java:65-69`.
- Carry-fee closers: `csp-asset-custody-service/.../application/impl/CustodyStateServiceImpl.java:256,382,604,645,690,1059,2024`; `InboundEventProcessingServiceImpl.java:149,295,352,412,592`.

## v5 pass 8 (2026-10-07) · grader round 4 leads

- Deduction breakdown: `csp-os-yaml/services/csp-payment-settlement-service/.../api/dto/DeductionBreakdownResponse.java:20-41`, `.../application/impl/DeductionBreakdownServiceImpl.java`; gateway `csp-gateway-service/.../netbox/controller/NetboxController.java:139-163`; app `wiom-csp-app/.../NetBoxApiService.kt:80-91`; push batch identifier and link `csp-notification-service/.../translate/EventTranslator.java:729-756`.
- Admin pickup actions: `wiom-csp-app/.../PickupDrilldownContent.kt:251-268,276-300`.
- Damage chain: `csp-asset-custody-service/.../api/CustodyStateController.java:160-166`; `csp-compensation-service/.../CompensationEventProcessingServiceImpl.java:1250-1265`; `csp-payment-settlement-service/.../ReconciliationServiceImpl.java:380-408`.
- Legacy bulk close: `tickets-service-net/i2e1-tickets/Tickets/Controllers/v1/TicketController.cs:714-720`; `Services/TicketService.cs:83,1105-1112,1160-1170`.

## Cross-folder leads pass (2026-10-09)

Code read at the 2026-10-08 snapshot (`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`). Paths under
`csp-os-yaml/services/` unless another repo is named.

- Swap commit, old Netbox DEPLOYED → RETRIEVAL_PENDING (hand-back start set; connection, last connection,
  connection copy and customer cleared; no starter or earlier state written) and new Netbox CUSTODIED, IDLE →
  DEPLOYED (takes connection and customer; carry-fee accrual zeroed by hand, no carry-fee close, so the Carry fee
  value stays): `csp-asset-custody-service/.../application/impl/DeviceSwapSagaServiceImpl.java:349-412`. Commit
  triggers: liveness check yes `:200-211`, automatic override `:224-235`, self-attest `:237-257`. Start checks
  `:83-108`, `:261-307`.
- The swap reaches the saga, not the older direct-swap handler: registry subscription
  `csp-asset-custody-service/src/main/resources/application.yml:142-144` → `.../api/SwapController.java:36-43`.
  The older handler (`.../InboundEventProcessingServiceImpl.java:530-603`, which does close carry fee at `:592`) is
  routed at `.../api/InboundEventController.java:108-116` with no subscription in the snapshot. Earlier citation
  of `:592` as a swap carry-fee closer (pass 7) is superseded.
- Carry fee opener skips when a value is already set: `csp-asset-custody-service/.../application/impl/CarryFeeLifecycleServiceImpl.java:48-51`.
- Hand-back sweep reads state and hand-back start: `.../CustodyStateServiceImpl.java:627-631`;
  `.../infrastructure/persistence/NetboxCustodyRepository.java:49`.
- Warehouse return names the current or last connection, else none: `.../CustodyStateServiceImpl.java:367-368,439-451`.
- Deactivation start fails a live swap before the custody move: `.../InboundEventProcessingServiceImpl.java:57-60`;
  `DeviceSwapSagaServiceImpl.java:323-332`.
- Deactivation start finds the Netbox by its current-connection link only: `.../InboundEventProcessingServiceImpl.java:50-55`;
  `NetboxCustodyRepository.java:59-60`.
- Install signal (any state but RETURNED and DAMAGED; DEPLOYED → DEPLOYED allowed; writes connection and customer,
  not the current-connection link; loss reversal from LOST only; exposure +1 from LOST or WRITTEN_OFF):
  `.../InboundEventProcessingServiceImpl.java:370-460`; `NetboxCustodyRepository.java:254-261`;
  `.../domain/service/NetboxCustodyStateMachine.java:57-62`. Bind (moves no state; refuses DEPLOYED; *Netbox
  rescued* only from CUSTOMER_RECOVERY_PENDING): `.../InboundEventProcessingServiceImpl.java:465-522`.
- Connection, warehouse return: REQUESTED and PENDING_DEACTIVATION straight to DEACTIVATED; ACTIVE, PAUSED,
  PENDING_INSTALL through PENDING_DEACTIVATION; emits *connection deactivated*:
  `csp-connection-lifecycle-service/.../application/impl/InboundEventProcessingServiceImpl.java:1426-1495`.
  Custody reconfirmed naming a connection, same moves: `:1504-1560`. Connection named only when not flagged ended:
  `csp-asset-custody-service/.../CustodyStateServiceImpl.java:1589-1590,1655-1656`.
- Support Resolution OS on *connection deactivated*: subscription
  `csp-support-resolution-service/src/main/resources/application.yml:109-111`; handler (shifting ends at once;
  others get the unresolvable signal, terminal state on delivery)
  `.../support_resolution/application/impl/InboundEventProcessingServiceImpl.java:93-222`.
- Customer access start: `csp-customer-access-service/.../application/impl/InboundEventProcessingServiceImpl.java:81-110`
  (created CAEO_STATE_BLOCKED, no entitlement end, Connection copy ACTIVE); recharge confirmed with no record is
  dropped `:453-466`. *Deactivation started* tracks the Connection copy only `:282-311`; *connection deactivated*
  closes the record and moves no obligation `:414-450`.
- ISP renewal task cancel on *deactivation started* is never subscribed: handler
  `csp-tas-service/.../tas/recharge/application/impl/InboundEventProcessingServiceImpl.java:297-313`; listed only in
  `es-recharge.registry-service.subscriptions` (`csp-tas-service/src/main/resources/application.yml:750-753`),
  which `.../recharge/infrastructure/config/RechargeRegistryProperties.java` binds and no code registers (only
  `RechargeHttpRoutingPublisher` reads it); the registered block has supply renewal needed only (`application.yml:295-296`).
- Every plan closes the deposit order: `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:592-597`.
  Recharge closes legacy pickup and cash-collection records for its NAS ID:
  `customer-java/.../service/handler/CustomerFunctions.java:97-100`; `customer-java/.../service/impl/TaskExecutionService.java:521-535`;
  `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:255-287`.

## Cross-folder fix pass (2026-10-10)
- ISS-NBREC-196 raised to Critical (matches ISS-SERVICE-42): deactivation handler finds the Netbox by current connection and fails any in-flight swap before the state check, `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:44-70`; the failure only marks the swap FAILED and emits it (no remote reversal, no custody move), `.../application/impl/DeviceSwapSagaServiceImpl.java:325-331, 420-437`; the custody flip happens only at commit, `DeviceSwapSagaServiceImpl.java:346-383`; remote replace before PROVISIONAL, `:136-144`.
- Connection meanings (REQUESTED until *allocation accepted*, then PENDING_INSTALL): `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:239-270`.
- A booking cancel moves REQUESTED → DEACTIVATED and PENDING_INSTALL → PENDING_DEACTIVATION: same file `:1026-1124`. Core §8 and step 1 name booking-fee-to-address (the cancel) and address-to-install (install failures, the bind, the deposit amount on the customer record), per those folders' §8 rows; ISS-INSTALL-07 is "formerly ISS-BOOKING-09" in `address-to-install/_maintainer/issues-register.md:68`.

## Owner rulings pass (2026-10-14)

Read from the 2026-10-08 snapshot (`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`).
- Grace period defaults (step 1 lever and unknown; ISS-NBREC-260): `customer-java/src/main/java/com/wiom/util/Constants.java:24-25` (15);
  `customer-java/src/main/java/com/wiom/util/PlanConstants.java:9` (21, no reader anywhere in the repo);
  `customer-java/src/main/java/com/wiom/service/impl/CustomerStateService.java:109-114`, `CustomerServiceV2.java:1096-1101`,
  `CoreCacheHelper.java:302-305` (per plan, else 15); `customer-java/src/main/java/com/wiom/entity/shard/PlanSpecsEntity.java:45-46` (no zone).
- Home screen and task banners (01-actions "CSP app: open the home screen"; step 2 §3 and levers; core §3 and §8):
  `csp-attention-framework-service/homefeed.py:12-31, 72-104, 132-219` (families, overdue by badge only, unseen rollup, ISP renewal batches to the pending-items banner only);
  `csp-attention-framework-service/services.py:1562-1574, 1661-1680` (read on every banner load; overdue above 0, unseen above `banner_unseen_threshold`);
  `csp-attention-framework-service/config.py:61-65` (switch default off, threshold 10);
  `csp-attention-framework-service/alembic/versions/c8e2f5a1b6d4_seed_tas_derived_banner_types.py:30-90` (copy, severity, dismissible);
  `csp-attention-framework-service/API_GUIDE.md:116-167` (dismissal by counted set);
  `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/attention/controller/AttentionController.java:48-60`, `attention/client/AttentionClient.java:61-79` (token forwarded);
  `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:77-93, 718-813` (pickup group; member badge passed through, not promoted);
  `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/NbrecBatchLineComposer.java:144-176` (group line: badge OVERDUE or deadline past);
  `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt:118-135, 520-540` (one banner, "+N more", counting banner opens its cards).

## Production-configuration pass (2026-10-14)

Read from the 2026-10-08 snapshot (`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`). Claims restated as code
and code defaults (core §7 item 3 and §8; 01-actions home screen; 02-lifecycles Pickup badge and the four clocks;
steps 1, 2, 3, 4, 6, 7, 8 levers; issues ISS-NBREC-01, -04, -06, -34, -43, -89, -100, -112, -127, -256 and others):
- TAS scheduler flag, off by code default: `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:535-536`;
  timers skipped when off: `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/scheduling/EventBridgeTaskScheduler.java:50-53`.
- Asset Custody OS scheduler flag, on by code default: `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:271-272`;
  the Blocked pickup follow-up uses it: `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/infrastructure/config/EventBridgeTaskScheduler.java:23-27`,
  `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/BlockedPickupCorrectionServiceImpl.java:138-142`.
- Payment Settlement OS scheduler flag, on by code default: `csp-os-yaml/services/csp-payment-settlement-service/src/main/resources/application.yml:214-215`;
  schedules set up at start-up only when on, the reconciliation run first: `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/SchedulingServiceImpl.java:30-42, 56-68`;
  loss dues collected inside that run on a cadence date: `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/ReconciliationServiceImpl.java:427-445`.
- Deploy settings with no code default: Asset Custody OS non-recovery value, free-stock thresholds, recovery window,
  Blocked pickup window, mark-lost states, swap wait cap `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:215, 220, 243-245, 252-254, 325`;
  TAS pickup thresholds and recovery window `csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:486-493`;
  IVR bridge flag `ivr-service/src/main/resources/application.yml:199`.
- Unified Attention Framework task-banner switch, off by code default; unseen threshold 10:
  `csp-attention-framework-service/config.py:58-65`.

## Revise 2026-10-14 (2026-10-08 snapshot; refs as in the run's author prompt)

Paths are relative to `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Each claim new or changed in this
revise, with the lines read. Interface pointer rows are in `_maintainer/interfaces/`; their **Ends as** lines map each
row to the action below.

**Code moved since the provenance refs (2026-10-01 → 2026-10-08):** diffed with `git diff` in the local clones
(`~/Claude/csp-os-yaml`, `~/Claude/.wiom-map-repos/customer-java`, `~/Claude/CustomerApp-KOTLIN`,
`~/Claude/wiom-csp-app-apr09`, `~/Claude/.wiom-map-repos/ivr-service`). None changes a fact in this folder:
- Connection Lifecycle OS: an ISP-plan expiry event on a connection that is not ACTIVE (PENDING_DEACTIVATION
  included) is now a recorded no-op, not a refusal (`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:561-575`). recharge-to-isp-renewal's subject.
- TAS: outbound HTTP clients now time out (`csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:10-34`);
  a duplicate ISP renewal candidate is a no-op (`.../tas/recharge/application/impl/InboundEventProcessingServiceImpl.java:98-109`).
- Customer backend: SQL Server tables retired; archival now marks the customer record's status `Archive` in the
  customer store instead of suffixing the mobile (`customer-java/src/main/java/com/wiom/service/processor/CustomerArchivalProcessor.java:113-121`,
  `customer-java/src/main/java/com/wiom/dao/dynamodb/MCustomerDao.java:155-220`); the customer-exit "already exited" check
  reads that status (`customer-java/src/main/java/com/wiom/service/impl/CustomerExitService.java:417-428`). Plan refunds
  (recharge-to-isp-renewal) lost their auto-approval. Timing and effects of archival in this folder are unchanged.
- CSP app: the install full-page push bubble (address-to-install); no pickup screen changed.

**01-actions.md (rebuilt from the interface inventory)**
- Customer Manage menu gates (deposit above ₹0, status active or grace, recovery-info flag failing open, order lookup
  deciding): `CustomerApp-KOTLIN/feature/renewal/.../ManageViewModel.kt:80-98`, `ManageScreen.kt:181-244`; cancel dialog,
  snackbar on a failed call: `ManageScreen.kt:95-119`, `ManageViewModel.kt:137-157`; the reply body is never read:
  `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:539-556`,
  `CustomerApp-KOTLIN/core/network/src/main/java/com/wiom/core/network/CustomerApiService.kt:117-119`.
- Return-method page amounts, ₹0 on a failed lookup: `RouterRecoveryViewModel.kt:18-68`, `RouterRecoveryScreen.kt:164-222,362-382,541-584`;
  self-drop note: `RenewalStrings.kt:923`. Pickup summary from chat only, its late line and refund:
  `ChatViewModel.kt:2175-2179`, `RouterPickupSummaryScreen.kt:44-87,150-203`. UPI ID page: four senders, save after
  the check, non-dismissible success, any failure shown as invalid: `ChatViewModel.kt:2181-2185`,
  `RouterRecoveryUpiViewModel.kt:63-136`, `RouterRecoveryUpiScreen.kt:137-166,219-235,335-348`. "Where to submit" has
  no sender: `ChatViewModel.kt:362,2088-2097`. Chat banner: `ChatViewModel.kt:705-712`, `ChatScreen.kt:778,786`.
- CSP app pickup group always grouped; client card's rotating line: `wiom-csp-app/feature/home/.../ui/HomeScreen.kt:557-608`,
  `NbrecGroupCard.kt:129` (and csp-app-4's row). Pickups never archived: `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:246-263`.
- Pickup list (server order, open count, search): `wiom-csp-app/feature/home/.../ui/NbrecListScreen.kt:53-102,203`.
- Live pickup detail: banners, shared reward and warning lines, tries-left footnote commented out, CTA bar:
  `wiom-csp-app/feature/home/.../drilldowns/pickup/PickupDrilldownContent.kt:124,150-170,251-301,394-545`; label text:
  `wiom-csp-app/app/src/main/assets/netbox_labels_v1.2_hi_en.json:1182-1186`.
- Start: possession question, acknowledge-then-scan, retry to photos, attempts guard, acknowledge failure toast:
  `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3218-3265`;
  overflow "resolve": `.../ui/TaskDrilldownScreen.kt:449-458,706-714`.
- Name a member: preselection and rollback: `.../drilldowns/install/ExecutorAssignmentSheet.kt:79-102`,
  `TaskDrilldownScreen.kt:1413-1432`, `HomeViewModel.kt:1947-2015`.
- Scan: 7-second window, blank one-pixel frame, ₹50 fallback, refusal handling, ignored failure Result:
  `.../drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:102,140-185`, `.../viewmodel/NbrecOcrViewModel.kt:40-110`,
  `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/NbrecRepository.kt:140-168`; TAS route:
  `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/api/CandidateCommandController.java:65-73`;
  gateway empty commission for pickups: `HomeFeedService.java:573`, `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/service/HomeFacadeService.java:436-443`.
- Report unable: overflow gate, sheet, toast before the call, error toast: `TaskDrilldownScreen.kt:449-450,681-684,1468-1469`,
  `.../drilldowns/netbox_recovery/ReportUnableSheet.kt:56-122`, `HomeViewModel.kt:3272-3290`; display states that hide it
  (team-member pickups, self pickups in progress past overdue): `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/service/NbrecStateSynthesizer.java:36-70`;
  label text: `wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:66,190,218,622`.
- Older pickup flow: doors `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:447-449,1115-1165`,
  `HomeViewModel.kt:3181-3209`, `wiom-csp-app/feature/netbox/.../ui/DeviceDetailScreen.kt:576-611`; steps, scan
  confirm and fallback to photos: `wiom-csp-app/feature/pickup/src/main/java/com/wiom/csp/feature/pickup/PickupFlow.kt:60-110,170-240,280-342`;
  4-digit code made on the phone: `.../pickup/PickupState.kt:34,40`; reward ₹50 fallback: `PickupFlow.kt:336-340`;
  TAS family `NETBOX_RETURN` has no TAS sender (grep of `csp-os-yaml/services/csp-tas-service/src/main`: no match).
- Accept a self-drop's live door and its local morph; walk-in screen without entry: `DeviceDetailScreen.kt:800-826`,
  `wiom-csp-app/feature/netbox/.../viewmodel/NetBoxViewModel.kt:1747-1776`, `NetBoxHomeV2Screen.kt:555-580,1409`,
  `NetBoxHomeScreen.kt:135,453,483` (no caller of the older home, csp-app-4 row).
- Custody scan entries, windows, messages: csp-app-1, -4, -5 rows; `wiom-csp-app/app/src/main/assets/custody_labels_hi_en.json`;
  gateway consequence key: `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/CustodyLabelKeys.java:16-33`.
- Netbox tab cards and agent strip text: `NetBoxHomeV2Screen.kt:188-189,333-354,1511-1515`; labels
  `netbox_labels_v1.2_hi_en.json:2682,2690,3166` and the agent sheet subtitle.
- Netbox detail per state: `DeviceDetailScreen.kt:780-981,1574-1617`; gateway allowed actions per state:
  `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/ActionWindowBuilder.java:92-114`,
  `NetboxFacadeService.java:996-1012`; history reasons: `NetboxTimelineLabels.java:9-36`; labels
  `netbox_labels_v1.2_hi_en.json:1246-1276`.
- Mark as lost: `DeviceDetailScreen.kt:445-470,836-883`, `NetBoxViewModel.kt:2025-2069`; condition report:
  `ConditionReportScreen.kt:86-118`; damaged → return: `NetboxFacadeService.java:1488-1504`.
- Cancel the return preview and too-late: `DeviceDetailScreen.kt:1802-1986`, `NetBoxViewModel.kt:1851-1866,2083-2142`.
- Daily deduction notice: `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/DeductionEducationFlag.kt:15-33,70-80`,
  `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/netbox/DeductionNoticeGate.kt:91-98,121-157,184-228`.
- Wallet: deposit history's Netbox-credit tab commented out: `wiom-csp-app/feature/wallet/.../DepositHistoryScreen.kt:61-63,78-86,100-102`.
- Technician App: report-unable dialog never opened, bodies never drawn; surfaces; final rejection shows the start
  CTA for delegated pickups: `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:86-122,236-354,671-693`;
  acknowledge and report unable ignore failures: `.../NetboxDrilldownViewModel.kt:88-135`; scan refusals close silently:
  `.../NbrecOcrScanScreen.kt:110-121`; pay notice after photos: `Technician-App/app/src/main/java/com/wiom/technician/navigation/TechnicianNavHost.kt:705-737`.
- Wiom Hub pickups list filters, detail, Blocked pickup polling, Asset Ledger, mark lost, return requests tab:
  rows in `_maintainer/interfaces/wiom-hub.md` (each with its `path:line`); state filter options
  `wiom-hub/src/containers/csp-asset/netbox-pickup-tickets/helper.ts:52-57`; polling constants
  `RaiseBlockedPickupDialog.tsx:35-36,116-135`; refund status labels `NetBoxReturnRequests.tsx:73-87`.

**Issues register:** ISS-NBREC-208 withdrawn and ISS-NBREC-261 added (Technician App lines above); ISS-NBREC-262:
`HomeFeedService.java:571-597,690-703,734,792-820`, `wiom-csp-app/feature/home/.../ui/feed/TaskCard.kt:551-554`,
`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/aggregation/service/CandidateCollector.java:316-317`,
app label `wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:2198-2201`; Technician App reads the older feed:
`Technician-App/core/network/src/main/java/com/wiom/technician/core/network/service/HomeApiService.kt:17`;
the CSP app's fallback: `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/CachingTaskRepository.kt:1263`.
ISS-NBREC-263: lines in the mark-as-lost bullet above.

**02-lifecycles.md:** report unable now names the CSP app alone (Technician App lines above). Every state list re-checked
against its enum: `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/domain/model/CandidateState.java`,
`csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/model/CustodyStatus.java:3-16`; unchanged.

**Exit OS timers (units):** the restriction, execution and offboarding timers bind `Duration` fields from environment
values with no fallback, so a bare number set there reads as milliseconds; the folder states no value for them, and
the offboarding absolute cap's empty default keeps an exit at S5 (`csp-os-yaml/services/csp-exit-service/src/main/resources/application.yml:140-147`,
`.../exit/infrastructure/config/ExitParameters.java:20-29`, `.../exit/application/impl/ExitServiceImpl.java:560-578`,
`.../exit/application/impl/ExitTimerSweepService.java:60-90`).

## Fix pass 1 (2026-10-15) · checker leads (`runs/2026-10-14-revise-netbox-service/leads/checker-netbox-recovery.md`)

Paths relative to `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Both sides read for each lead that crosses a boundary.

- **Lead 1 · Path B LOST Netbox detail (01-actions "CSP app: open a Netbox's detail"; ISS-NBREC-264).** App: failed-pickup copy only on loss reason `PICKUP_FAILED`: `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxStateBanner.kt:55,322-371`, `.../ui/DeviceDetailScreen.kt:909-950` (LOST footer), `:1574-1617` (`lostCtaPlan`), `:1645-1657` (guidance); lost-pending branch reads only the wallet loss-recovery outcome: `DeviceDetailScreen.kt:703-745`; field mapping: `wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/NetBoxApiService.kt:836-844`, `wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/repository/RealNetBoxRepository.kt:291`. Gateway: reason passed through `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java:935`; no Path B collection status and self-revert kept: `:715-720,892-894,996-1006`; deduction date from custody-loss dues only: `:670-680,1653`; Path B outcome card `NetboxOutcomesBuilder.java:99-111`; actions on LOST `ActionWindowBuilder.java:111`. Writer: `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:816`, `CustodyStateServiceImpl.java:1941`; every lost-reason writer (`:248,639,1522,1941`, inbound `:816`); grep of `csp-asset-custody-service/src` for `PICKUP_FAILED`: no match. Text: `wiom-csp-app/app/src/main/assets/netbox_labels_v1.2_hi_en.json:186,1146-1164,1246-1276`.
- **Lead 2 · order release rollback (02 order rows, step 7; ISS-NBREC-24).** `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:333-433` (`@Transactional`, FAILED saved at :428-431, throw at :432), `:465-513` (UPI ID added late, same transaction, rethrown); caller `controller/SecurityDepositController.java:82`; client throws on any non-2xx: `client/BaseClient.java:84-102`, `client/PaymentClient.java:27-42`; refusals `payments-service/src/main/java/com/wiom/payments/application/usecase/PayoutValidationService.java:62-79`. Refund-started workflow only after an accepted request: `SecurityDepositServiceImpl.java:398-421`.
- **Lead 3 · report unable, Technician.** `Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:250,276-286,671-693` (flag never set; bodies never called).
- **Lead 4 · app links.** `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:178-191,231-246`; `CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/deeplink/DeepLinkManager.kt:19-39`; chat UPI button `ChatNavGraph.kt:506-508`.
- **Lead 5 · start by reason (ISS-NBREC-266).** `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:449-458,697-714`; `wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:451-453`; `.../viewmodel/HomeViewModel.kt:3219-3266`; display states `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/service/NbrecStateSynthesizer.java:20-72`; TAS `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:60-71,112`, `VerificationCallbackServiceImpl.java:212-225`; toast text `wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json:594-597`, `pickup_labels_v1.0_hi_en.json:558-561`.
  Handler × state (overflow "Resolve ticket"): PENDING_PICKUP → acknowledged; IN_PROGRESS (reason acknowledged or photo-rejected) → no acknowledge, scan or photos open; VERIFICATION_PENDING (reason photos uploaded, display VERIFICATION_PENDING or VERIFIED) → acknowledge refused, toast; CANCELLED, FAILED → refused (terminal guard), toast; COMPLETED (display RESOLVED) → item hidden.
- **Lead 6 · wallet credit.** `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/WalletServiceImpl.java:800-905` (carry-fee overflow dues only; then liability auto-adjust on the liability ledger, `LiabilityServiceImpl.java:392-425`).
- **Lead 7 · reversal push.** `csp-os-yaml/services/csp-notification-service/src/main/java/io/wiom/csp/notification/inbound/InboundEventProcessingService.java:708-747`; `.../translate/EventTranslator.java:654-712`; kind from Payment Settlement OS: `CustodyStateServiceImpl.java:1581-1648` (LOST), `:1651-1700` (WRITTEN_OFF, always liability cleared).
- **Lead 8 · lapse chain.** `customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:651-660` (day-24 event on monthly recharges); `.../service/processor/CustomerEventT24Processor.java:85-117`; `CustomerEventT26Processor.java:230-245`; `CustomerEventT28Processor.java:223-226`; `CustomerEventR3Processor.java:74-87`; `CustomerEventR7Processor.java:74-96`; `CustomerEventR11Processor.java:74-103`.
- **Lead 9 · verdicts after a verifier approval.** `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:69-128` (verifier route checks state only; manual override needs status PENDING), `:146-166` (approval cancels the verdict timer).
- **Lead 10 · exit reallocation timeout.** `csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit/application/impl/ExitServiceImpl.java:179-189,335-357,505-512`; `.../infrastructure/config/ExitParameters.java:23`; `src/main/resources/application.yml:143`; sweep `ExitTimerSweepService.java:62-66`, `ExitRecordRepository.java:59`; only two deactivation emits (`ExitServiceImpl.java:182,355`). An internal-task route also reaches the timeout handler (`api/InternalTaskController.java:48-56`); its caller is outside the code read.
- **Lead 11 · plans given without payment.** `customer-java/src/main/java/com/wiom/service/impl/PayGMigrationOrchestrationService.java:125-186,261-322,488-546`; only caller `controller/PortalController.java:68-120` (bulk); grep of `customer-java/src/main` for the two single claims: no caller. Same activation publishes the bridge's event: `InternetPlanProcessor.java:100-160,174,333-345,1043-1050`; bridge binding `csp-os-yaml/services/csp-bridge-service/src/main/resources/application.yml:52-56,88-94`, `.../rabbitmq/PaymentConfirmedConsumer.java:25-60`; Customer Recharge Validator accepts ₹0 `csp-os-yaml/services/csp-crv-service/src/main/java/io/wiom/csp/customer_recharge_validator/domain/service/CustomerRechargeGuards.java:20-55`; order close `InternetPlanProcessor.java:592-597`.
- **Lead 12 · swap rows.** `context/04-workflow-context/service-task-to-resolution/02-lifecycles.md` Netbox swap and Netbox custody rows (read-only).
- **Lead 13 · warehouse return from any state.** `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/domain/service/NetboxCustodyStateMachine.java:121-154`.
- **Lead 14 · earlier state on loss (ISS-NBREC-265).** `CustodyStateServiceImpl.java:247,638,1403-1411,1474-1561,1581-1612,2452-2480`; `InboundEventProcessingServiceImpl.java:814`.
- **Lead 15 · cancel-return preview.** `CustodyStateServiceImpl.java:2413-2441`.
- **Lead 16 · FAILED from any status.** `payments-service/src/main/java/com/wiom/payments/application/webhook/RazorpayWebhookHandler.java:200-264`; `domain/model/TransactionStatus.java:55-71`; `SecurityDepositServiceImpl.java:1430-1480`.
- **Lead 17 · Wiom Hub customer exit.** `wiom-hub/src/api/customerExit.ts:4-5,106-191`; `customer-java/src/main/java/com/wiom/service/impl/CustomerExitService.java:131-158`.

## Fix pass 2 (2026-10-15) · cross-folder leads (`runs/2026-10-14-revise-netbox-service/leads/cross-folder.md`, "Leads for netbox-recovery")

Paths relative to `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Both sides read for each lead that crosses a boundary.

- **Wiom Hub swap (core §3 edges "Netbox swap", "change the Netbox"; core §8 swap row; step 1 §5 "Which Netbox the pickup names"; step 3 §5; 01-actions "Wiom Hub: change the customer's Netbox"; Netbox custody DEPLOYED → CUSTOMER_RECOVERY_PENDING condition; ISS-NBREC-195).** Sender: `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerInfo.tsx:416-421` (open), `:430-466` (field checks, confirm dialog), `:454-490` (confirm → call; toasts), `:940-945` (button: `PERMISSIONS.CUSTOMER_MODULE_CHANGE_DEVICE`, hidden when archived); `wiom-hub/src/api/customer.ts:434-437` (inventory swap route; customer id in the partner path slot). Receiver: `inventory-service/src/main/java/com/wiom/inventory/infra/controller/PartnerDeviceController.java:64-68` (path id unused, empty 200 body); `inventory-service/src/main/java/com/wiom/inventory/application/services/DeviceSwapService.java:38-89` (checks :41-65, in-use checks commented out :48-50,59-61; Netbox remote service call :67-75; ledger :77-78 via `domain/service/DeviceSwapDomainService.java:8-13`; audit :80-88; *device swapped* :89); remote host `inventory-service/src/main/resources/application.yml:105-106`. Only consumer of *device swapped*: `installation/I2E1-WEB/Tasks/Constants/Constants.cs:474` (queue in `installation/I2E1-WEB/Tasks/appsettings.json:90`); no consumer in `csp-os-yaml` (repository-wide search). Custody side: Asset Custody OS's swap saga is called only by Support Resolution OS (`csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/DeviceSwapSagaServiceImpl.java:346-389`); recovery start picks the Netbox by current connection (`.../application/impl/InboundEventProcessingServiceImpl.java:50-79`).
- **ISS-NBREC-196 withdrawn for ISS-SERVICE-42 (step 1 §6).** Handler: `InboundEventProcessingServiceImpl.java:46-79` (fails any live swap at :59-60, then DEPLOYED → CUSTOMER_RECOVERY_PENDING at :68-79). Swap failure: `DeviceSwapSagaServiceImpl.java:310-332` (`failSwap`, `failActiveSwapForDevice` → `markFailed`; no remote reversal, no custody move). Counterpart entry read: `context/04-workflow-context/service-task-to-resolution/_maintainer/issues-register.md` ISS-SERVICE-42.
- **ISS-NBREC-147 withdrawn for ISS-RECHARGE-29 (01-actions "Customer app: ask for a return", "add or change the UPI ID"; register ISS-NBREC-72 cause).** Status route: `customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1021-1025` (no plan → grace), `:1034-1040` (grace period end computed), `:1043-1046` (error → grace), `:1094-1101` (per-plan days, else 15), `:1116-1131` (attached check never compares today with the end). App gate: `CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:80-94`; chat link `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:186`. Owner ruling TP-Q2 puts the defect in recharge-to-isp-renewal.
- **Customer status INTERNET_STOPPED and DISCONNECTED (02-lifecycles Customer status).** Values: `customer-java/src/main/java/com/wiom/model/WgStatus.java:7-15`. Every store write (search of `customer-java/src/main` for `UpdateWgStatus(`, `setWgStatus(`, `.wgStatus(`): DUE_ON `service/processor/CustomerEventT26Processor.java:258`; OVERDUE `CustomerEventT28Processor.java:234`; OVERDUE_INTEREST `CustomerEventR7Processor.java:96`; DISCONNECTED `CustomerEventR23Processor.java:136`; PAID on plan creation `service/impl/InternetPlanProcessor.java:785`; REMOVED `service/impl/TicketService.java:307` and `service/impl/RouterPickupCompletionService.java:56`. INTERNET_STOPPED: no writer and no computed use. The day-23 lapse event is scheduled only by the day-20 lapse event (`CustomerEventR20Processor.java:119-121`), which nothing schedules (`CUSTOMER_TIMELINE_R20` appears only in `enums/TtlEventName.java:20` and its own processor :43). DISCONNECTED values computed in `service/impl/CoreCustomerService.java:2183,2377,2391`, `PlanService.java:476` and `CustomerServiceV2.java:439` are returned, not stored. The close writes REMOVED whatever the earlier value: `TicketService.java:303-309`.
- **Terminology "grace period days" (link to recharge-to-isp-renewal).** `customer-java/src/main/java/com/wiom/util/Constants.java:25` (15); `util/PlanConstants.java:9` (21, no reader); readers `service/impl/CustomerStateService.java:109-116`, `CustomerServiceV2.java:1094-1101`; the day-15 lapse check's fixed 15 days `service/impl/InternetPlanProcessor.java:864-875`. Home row read: `context/04-workflow-context/recharge-to-isp-renewal/RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md` "grace period days".
- **Terminology "deactivation started, connection deactivated" (link to recharge-to-isp-renewal).** Uses in this folder: 02-lifecycles Netbox custody, Connection and Customer access rows; core §8. Meaning here: `InboundEventProcessingServiceImpl.java:46-79` (Asset Custody OS); Connection: → DEACTIVATED rows already sourced under "v5 pass 5" and "Revise 2026-10-14".
- **Non-recovery value on recovery start (02-lifecycles Netbox custody DEPLOYED → CUSTOMER_RECOVERY_PENDING; the row said ₹200).** `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:254` (no fallback); `.../infrastructure/config/AssetCustodyParameters.java:371`; stamped at `InboundEventProcessingServiceImpl.java:75`. Matches step 1 §3 and step 6 §4.

## Fix pass 3 (2026-10-15) · round 1 grader leads (`runs/2026-10-14-revise-netbox-service/rounds/netbox-recovery/r1-grade.md`)

Paths relative to `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. TASN = csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery. CJ = customer-java/src/main/java/com/wiom.

### P3-L1 · two refund-release doors (step 07 §1, §2, §3, §4, §5, §6, §7; core §1, §3, §4, §7.10, §9, router; 02-lifecycles Pickup task → COMPLETED, Customer security deposit order, Legacy pickup record intro, Customer status; 01-actions Customer pickup summary, CSP scan; steps 01 §5, 03 §5 §6, 04 §5, 05 branches, 08 §5; terminology "recovery confirmed", "picked route", "resolution picked")
- Receiver, the picked route: CJ/controller/RouterPickupController.java:25-51 (route, customer id checks, failure answers), :53-82 (request fields event_id, correlation_id, causation_id, execution_candidate_id, device_id, csp_id, customer_id, recovery_method, confirmed_at); CJ/service/impl/RouterPickupCompletionService.java:40-49 (customer and NAS ID lookups, throw), :51 (Netbox freed by the call's device id), :53 (autopay revoked), :55-59 (whole account REMOVED), :61 (plan removal on the customer's NAS ID), :66-75 (archival, 30 minutes code default), :77-81 (refund call, failure only logged). Every answer is a success status: CJ/controller/CoreController.java:97-99 (`ResponseEntity.ok`). No security filter or interceptor in customer-java/src/main/java (searched HandlerInterceptor, OncePerRequestFilter, SecurityFilterChain, addInterceptors: none).
- Legacy door for comparison, same release: CJ/service/impl/TicketService.java:286-346 (ROUTER_PICKED only; Netbox id from the Netbox remote service's NAS details, not from the call).
- Sender, TAS's customer-addressed recovery event: TASN/domain/event/outbound/EsNbrecDeviceRecoveryConfirmed.java:9-21 (fields incl. customerId); serialised snake_case: csp-os-yaml/services/csp-tas-service/src/main/resources/application.yml:70-71. Emitted on every move to COMPLETED: scan TASN/application/impl/CandidateCommandServiceImpl.java:187-222 (publish :215-218); Wiom Ops approval TASN/application/impl/VerificationCallbackServiceImpl.java:105-125 (calls the scan command, :124); warehouse return TASN/application/impl/InboundEventProcessingServiceImpl.java:203-227 (:225); custody scan :238-268 (:267); helper :279-291. All writers of COMPLETED: TASN/domain/service/CandidateStateMachine.java:87 (one trigger), reached only from the three methods above (search of TASN for CandidateState.COMPLETED).
- Customer id: TASN/application/impl/CandidateCommandServiceImpl.java:211-213 and InboundEventProcessingServiceImpl.java:281-283 (`.orElse(null)`); TASN/infrastructure/adapter/HttpCustomerEnrichmentAdapter.java:48-71 (customer id from Connection Lifecycle OS's connection, failure logged), :122-125 (empty when no zone, name or address).
- Dispatch: TASN/infrastructure/messaging/NbrecEventSender.java:61-71 (outbox); TASN/domain/event/DomainEvent.java:12 (shares install's handler); csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/RoutingOutboxHandler.java:26-41; .../install/infrastructure/messaging/HttpRoutingPublisher.java:37-46 (routes from the registry; none → skip), :52-64 (retry only on an exception), :83-94 (`retrieve()`: an error status throws, a success status with a failure body does not).
- Who subscribes in code: csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:148-151; registered at start-up by csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/infrastructure/messaging/RegistryAutoRegistrar.java:30-32. customer-java has no registry registration (search of the snapshot for ProcessRouterPicked: the controller, plus a test fixture in csp-attention-framework-service/tests/test_datadog_schema_discovery.py:15-29, not code truth). A seed file under csp-os-yaml/docs is a doc, not used.
- Handler × state table, the picked route (receiver: what it does by the account's state):

| Account / order state when called | What the route does |
|---|---|
| customer id missing, blank, not a number, or parses to 0 | failure body, success status; nothing moves |
| customer not found, or no NAS ID | failure body, success status; nothing moves |
| customer found, any customer status | Netbox freed, autopay revoked, status REMOVED whatever it was, plan removal, archival scheduled, then the refund call |
| order CREATED with a UPI ID / without | release as the legacy door: PROCESSING / ROUTER_PICKED_BUT_NO_UPI (customer-profile-service SecurityDepositServiceImpl.java:333-431) |
| order PROCESSING, SUCCESSFUL or FAILED (a second release) | payout replayed for the same order key, nothing paid (ISS-NBREC-25) |
| no open order (all CLOSED) | refund call fails, failure only logged; removal and archival already done |
| any exception after a side effect | earlier side effects stay; failure body, success status |

### P1-L1 · the report-unable reason is never stored (step 03 §3; 01-actions CSP owner "report unable"; terminology "report-unable reasons")
- App sends a code, and text only for "other": wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/ReportUnableSheet.kt:94-100 (five codes), :270-277 (confirm); labels wiom-csp-app/app/src/main/assets/netbox_recovery_labels_hi_en.json (nbrec.report_unable.*). Analytics copy: wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:4300-4309; bound to the push provider: wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/analytics/AnalyticsModule.kt:17-20.
- Gateway forwards: csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/NbrecController.java:80-88; .../home/client/NbrecClient.java:179-181.
- TAS: TASN/api/CandidateCommandController.java:61; TASN/api/dto/ReportUnableReasonCode.java (five values); TASN/application/impl/CandidateCommandServiceImpl.java:164-165 (fixed reason, note = text), :168 (reason code field = CSP_REPORTED_UNABLE), :172-173 (chosen code to a log line), :175-181 (event: fixed reason and note).

### P2-L1 · the charge lists (01-actions CSP owner "open the Netbox tab", "open a Netbox's detail"; step 06 §5 precedent; terminology "missing-Netbox charge list, pickup charge list")
- App: wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/NetBoxApiService.kt:112,119; wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/viewmodel/NetBoxViewModel.kt:338-358 (missing list, pending tab filter), :363-384 (pending tab hidden unless the server allows pending deductions, both lists), :2496-2497; wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/CohortListScreen.kt:284-295 (row label: server's first, else by row kind).
- Gateway: csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/controller/NetboxController.java:68-77; .../netbox/service/NetboxFacadeService.java:1653-1684 (tabs per path; the pickup list's charged tab carries the upcoming row label), :1730-1751 (two dues calls per screen), :1753-1780 (rows: Netbox id and amount only), :1782-1810 (header: date and total on the upcoming tab).
- Payment Settlement OS: csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/application/impl/LiabilityServiceImpl.java:200-250 (pending filtered to the next collection date; settled rows report the collected amount); the due's loss category and detection time: .../infrastructure/persistence/RecoverableDueEntity.java:76-77, 134-136.
- Copy (English): wiom-csp-app/app/src/main/assets/netbox_labels_v1.2_hi_en.json keys netbox.missing.tab.aboutToMark ("Deduction upcoming - {n}"), netbox.missing.tab.lost and netbox.pickup.tab.failed ("Deducted - {n}"), netbox.missing.upcoming.title ("{amt} will be deducted on {date},", line 750), netbox.pickup.upcoming.body ("Collect these from the customer now so no money is deducted", line 798), netbox.pickup.failed.body ("Find and scan them to get the deducted security deposit back", line 806), netbox.missing.row.upcoming ("{amt} upcoming"), netbox.missing.row.charged ("{amt} charged so far").


### Orchestrator note (2026-10-15) · ISS-SERVICE-66 cited
- Cited where this folder says a connection deactivation ends open service tasks: 02-lifecycles Connection PENDING_DEACTIVATION → DEACTIVATED "Also moves"; step 08 §6; terminology "deactivation started, connection deactivated"; core §8 (already cited). Defect home and evidence: service-task-to-resolution `_maintainer/issues-register.md` ISS-SERVICE-66.

## Fix pass 4 (2026-10-15) · round 2 grader leads (`runs/2026-10-14-revise-netbox-service/rounds/netbox-recovery/r2-grade.md`)

Paths below are relative to `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. TAS = `csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/`; ACO = `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/`; PSO = `csp-os-yaml/services/csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/`; EXO = `csp-os-yaml/services/csp-exit-service/src/main/java/io/wiom/csp/exit/`; COMP = `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/`.

### P1-L1 · order of records on Pickup task → COMPLETED (02-lifecycles Pickup task row, Condition and Also moves; step 03 §3 "Order of records")
- Scan route, TAS first: TAS/application/impl/CandidateCommandServiceImpl.java:187-222 (`deviceRecoveryConfirmed`: CSP and Netbox checks, COMPLETED, emits the customer-addressed event). Wiom Hub approval calls the same command: TAS/application/impl/VerificationCallbackServiceImpl.java:105-127.
- Receiver of TAS's event, custody after: ACO/application/impl/InboundEventProcessingServiceImpl.java:909-987 (`handleRecoveryConfirmed`: throws unless CUSTOMER_RECOVERY_PENDING; moves to IDLE; then emits its own recovery confirmation, which TAS no-ops because the task is no longer active: TAS/application/impl/InboundEventProcessingServiceImpl.java:240-255).
- Custody scan, custody first: ACO/application/impl/CustodyStateServiceImpl.java:1334-1383 (`confirmCustomerRecoveryPending`: moves to IDLE, emits recovery confirmation); TAS/application/impl/InboundEventProcessingServiceImpl.java:240-266 (completes the active task found by Netbox alone, no CSP check), emission :279-290.
- Warehouse return, custody first: ACO/application/impl/CustodyStateServiceImpl.java:420-452 (RETURNED written, then *Netbox returned*, then recovery confirmation when the Netbox was CUSTOMER_RECOVERY_PENDING); TAS/application/impl/InboundEventProcessingServiceImpl.java:175-227 (completes on the RETURNED custody change, by Netbox alone).

### P3-L1 · collection after exit (02-lifecycles CSP exit S3 → S4, S4 → S5; step 06 §2 branch, §3 "Exit", "After exit", diagram; 01-actions CSP owner "check the wallet and dues"; ISS-NBREC-270)
- Roster takes every CSP with a pending due: PSO/application/impl/ReconciliationServiceImpl.java:126-131. Skip only while SETTLING: :186-193. Wallet SETTLING at S4: PSO/application/impl/WalletServiceImpl.java:1402-1452; CLOSED at S5: :1456-1495; CLOSED is terminal: PSO/domain/service/WalletStateMachine.java:23-29.
- Deposit emptied at S5: PSO/application/impl/DepositServiceImpl.java:274-302 (release of the whole ledger balance), mirrored into the wallet's deposit balance at :708-713.
- Path A after exit: wallet then loss excess, ReconciliationServiceImpl.java:430-507. Path B: top-up event on each run where the deposit is short, deadline set once: :509-555; rolled date on failure: :584-592. Breach after the deadline, deadline cleared: :304-315. Top Up Deadline 14 days: PSO/infrastructure/config/PaymentSettlementParameters.java:99 (`int`, days).
- Pushes: csp-os-yaml/services/csp-notification-service/src/main/resources/application.yml:139-143 (subscriptions), :236-237 (owner, Manager Plus); csp-notification-service/src/main/java/io/wiom/csp/notification/inbound/InboundEventProcessingService.java:467, :476. No other service subscribes to either event (grep of `*/src/main/resources/application.yml`).
- Exit-settled posture at S5: EXO/application/impl/ExitServiceImpl.java:548-575 (S5 sends the tranche-1 settlement trigger); COMP/application/impl/CompensationEventProcessingServiceImpl.java:871-935 (posture SETTLED). Settled guard on connection credits :94, carry-fee charges :520, and others :207, :660, :961; none on the recovery payout :1007-1100 or the loss pricing :1134-1225. Guard throws: COMP/domain/service/CompensationGuards.java:20-24.
- Exit-stage pushes: csp-notification-service application.yml:146-151, :241-242; translate/EventTranslator.java:496-506 (stage only).

### P3-L2 · exit financial status (02-lifecycles new "Exit financial status · Exit OS", CSP exit S4 → S5 and S5 → S6 rows; step 06 §3; step 08 §3 "Exit completion"; 01-actions CSP owner "open the exit status"; core §6; ISS-NBREC-271)
- Field and values: EXO/domain/model/ExitFinancialStatus.java (CLEAN, RESIDUAL_DUE, WRITTEN_OFF). Written once at S6: EXO/application/impl/ExitServiceImpl.java:580-600 (CLEAN when gate RESOLVED and settlement COMPLETE; forced: RESIDUAL_DUE when residualDue > 0, else WRITTEN_OFF). No setter of residualDue in EXO (grep `setResidualDue`: none). Exit Netbox gate set PENDING at S5 :559, RESOLVED only on an exit-release custody confirmation :219-255, which Asset Custody OS never sends (Exit Netbox gate sources above).
- Sender: PSO/application/impl/InboundEventProcessingServiceImpl.java:354-363 (residual = liability balance), PSO/application/impl/LiabilityServiceImpl.java:55-65 (latest liability ledger balance), PSO/domain/model/LiabilityLedgerEntryType.java (liability entry kinds); WalletServiceImpl.java:1456-1495 (CLEAN or RESIDUAL_DUE, sent on exit completed).
- Receiver drops it: EXO/application/impl/ExitServiceImpl.java:729-743 (sets settlement COMPLETE only); EXO/domain/event/inbound/ExitCompletedEvent.java (fields carried).
- Readers: EXO/api/ExitController.java:83-94 (app status, any exit not at S0) and EXO/api/status/ExitStatusViewMapper.java:18-24 (final status at S6); csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/exit/status/ExitStatusRenderer.java:35-38, 70-79 (Hindi lines); CSP app wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/ExitStatusScreen.kt:99-105; entries wiom-csp-app/app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:811-890, wiom-csp-app/core/common/src/main/java/com/wiom/csp/core/common/navigation/DeepLinkRouter.kt:405-414, flag wiom-csp-app/core/data/src/main/java/com/wiom/csp/core/data/featureflags/ExitFeatureFlag.kt (default false). Re-entry liability check reads residualDue: EXO/application/impl/ExitServiceImpl.java:451-459; route EXO/api/ExitController.java:153-159.

### P3-L3 · half-built exit path for Netboxes in recovery (step 08 §3; 02-lifecycles Pickup task new CANCELLED row; step 02 §3; terminology "exit escalation, exit during recovery"; ISS-NBREC-37)
- Per-Netbox exit retrieval: ACO/application/impl/InboundEventProcessingServiceImpl.java:270-322 (transition throws for CUSTOMER_RECOVERY_PENDING; would cancel the loss timer :303-308); subscription csp-asset-custody-service/src/main/resources/application.yml:135-137; no sender: grep `EXIT_TRIGGERED_RETRIEVAL` under csp-os-yaml outside csp-asset-custody-service finds only `yaml-prd/` spec files.
- State rules: ACO/domain/service/NetboxCustodyStateMachine.java:65-69 (CUSTOMER_RECOVERY_PENDING → IDLE, LOST, DEPLOYED only). S5 fan-out uses `isValidTransition` and skips: InboundEventProcessingServiceImpl.java:326-370.
- TAS side: TAS/application/impl/InboundEventProcessingServiceImpl.java:176-196, :332-354 (exit escalation cancel); TAS/domain/event/inbound/CustodyStateChanged.java:24-35 (reads `retrieval_reason`), :44-46 (predicate); TAS/domain/service/CandidateStateMachine.java:88.
- Custody's event has no retrieval-reason field: ACO/domain/event/outbound/CustodyStateChanged.java (fields: condition, transitionTrigger, lostReason and RETURNED fields only); both exit moves send their trigger name as the transition trigger: InboundEventProcessingServiceImpl.java:316-321, :352-357. No `EXIT_DURING_RECOVERY` in csp-asset-custody-service/src/main.
- Not taken from the lead: the custody record's "CSP never had custody" field is set by an internal-team recovery confirmation (InboundEventProcessingServiceImpl.java:946-950, in `handleRecoveryConfirmed` :911), not by any exit path.

### Handler × state: Pickup task completion by route
| Route | Who moves first | TAS's check | Task states TAS completes from |
|---|---|---|---|
| Scan (CSP app, Technician App) | TAS | CSP and Netbox match | PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING (`enforceNotTerminal`) |
| Wiom Hub approve photos | TAS | Photo check: PENDING; then as scan | VERIFICATION_PENDING (photo check pending) |
| Custody scan | Asset Custody OS | Active task for the Netbox; no CSP check | any active state |
| Warehouse return | Asset Custody OS | Active task for the Netbox; no CSP check | any active state |

## Fix pass 5 (2026-10-15) · leads from service-task-to-resolution's fix 5 (`runs/2026-10-14-revise-netbox-service/prompts/fix5-netbox-recovery-narrow.md`)

`ACO` = `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody`; `INV` = `inventory-service/src/main/java/com/wiom/inventory`.

### L1 · Wiom Hub swap and carry fee (02-lifecycles Carry fee intro, PENDING_CADENCE → CARRY_FEE_ACTIVE, CARRY_FEE_ACTIVE → HARD_CAP_REACHED; step 08 §3 "Carry fee", §6; core §7 item 4; ISS-SERVICE-65 (Critical, service-task-to-resolution))
- Sender: `wiom-hub/src/api/customer.ts:437` posts to the inventory system's swap route, `INV/infra/controller/PartnerDeviceController.java:64-67`. `INV/application/services/DeviceSwapService.java:38-90`: status checks on both Netboxes commented out (:48-50, :59-61); it changes only the inventory system's own device rows (:77-78), writes an audit row (:80-88) and publishes *device swapped* (:89).
- Receiver side: no file under `csp-os-yaml/services` names `device-swapped`, `DEVICE_SWAPPED` or `device.swapped`; the bridge service binds only dispatched, approved, quality rollup, returned and recharge keys (`csp-os-yaml/services/csp-bridge-service/src/main/resources/application.yml:59-93`). So Asset Custody OS still holds the new Netbox IDLE or CUSTODIED.
- Carry-fee run picks by custody state alone: `ACO/application/impl/CarryFeeAccrualServiceImpl.java:79-81` (IDLE, plus CUSTODIED only with the custodied switch), query `ACO/infrastructure/persistence/NetboxCustodyRepository.java:118-129` (status, ever-deployed for IDLE, last charge date); eligibility `ACO/domain/service/CarryFeeEligibility.java:17-27` (status, ever deployed, threshold, below cap). Nothing reads a location.
- Cap recall: `CarryFeeAccrualServiceImpl.java:129-131, 200-205` → `ACO/application/impl/CustodyStateServiceImpl.java:1985-2025` (IDLE or CUSTODIED → RETRIEVAL_PENDING, system return, never cancellable).
- Handler × state for "the run never checks where the Netbox is": every custody state the run reads (IDLE ever deployed; CUSTODIED with the switch on) is selected on status alone; no other state is selected.

### L2 · CARRY_FEE_ACTIVE charges daily (02-lifecycles Carry fee states PENDING_CADENCE, CARRY_FEE_ACTIVE, rows WITHIN_THRESHOLD, EXEMPT → PENDING_CADENCE and PENDING_CADENCE → CARRY_FEE_ACTIVE; step 08 §3 "Carry fee", §4; terminology "charge dates", "missed-run catch-up window")
- Charge date opens the gate on the first run on or after it, and the first unit charges the same run: `CarryFeeAccrualServiceImpl.java:313-337`. Charge date set on or after today (`:420-424`), strictly after for a displaced Netbox (`:388-401`), and on the age limit (`:298-310`, `:359-362`).
- Once CARRY_FEE_ACTIVE, every run charges: `:216-249` (gate open for CARRY_FEE_ACTIVE; units = days since last charge, capped by the catch-up window, never past the cap; older days written off). The query re-reads a Netbox each day its last charge date is before today (`NetboxCustodyRepository.java:120`).
- Values: `csp-os-yaml/services/csp-asset-custody-service/src/main/resources/application.yml:178` (charge dates `1,16`), `:179` (catch-up window 3), `:200` (custodied switch false), `:186` (age limit, no fallback).
- HARD_CAP_REACHED stored only on the paused path: the cap recall closes carry fee in the same pass (`CustodyStateServiceImpl.java:2024` → `ACO/application/impl/CarryFeeLifecycleServiceImpl.java:140-163`, value cleared), after `markCapReached` (`:201-205`); the paused path keeps it (`CarryFeeLifecycleServiceImpl.java:270-293`; `CustodyStateServiceImpl.java:2068-2093` changes only the starter). The earlier "a cap recall leaves it at HARD_CAP_REACHED" was wrong and is fixed in the Carry fee "Stays in step by" line and states table.

### L3 · free allowance and custodied switch (terminology §1 "free allowance", "custodied carry-fee switch"; 02-lifecycles (new) → WITHIN_THRESHOLD; terminology "carry-fee spell")
- Free allowance: `ACO/application/impl/FreeAllowanceServiceImpl.java:34-38, 133-164` (per-CSP number, monthly job or first use); decision `CarryFeeAccrualServiceImpl.java:356-412`; one pool across IDLE and CUSTODIED `NetboxCustodyRepository.java:131-141`.
- Switch: `ACO/infrastructure/config/AssetCustodyParameters.java:72-78`; candidate set `CarryFeeAccrualServiceImpl.java:79-81`; open rule `CarryFeeLifecycleServiceImpl.java:35-42` (IDLE needs ever deployed; CUSTODIED doesn't).
