# Candidates for presenters (recharge-to-isp-renewal)

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| — | **Server presenters (`customer-java`)** | | |
| presenter | CustomerPlanHistoryService.java | recharge, renewal, autopay, expiry, planpurchasehistory | `customer-java/src/main/java/com/wiom/service/impl/CustomerPlanHistoryService.java` |
| presenter | MPaymentHistory.java | recharge, autopay, mandate, coupon, firstrecharge | `customer-java/src/main/java/com/wiom/client/payment/dto/MPaymentHistory.java` |
| presenter | SuccessfulRechargeMessage.java | recharge, expiry, firstrecharge | `customer-java/src/main/java/com/wiom/model/SuccessfulRechargeMessage.java` |
| presenter | UniversalMessageHandler.java | renewal, autopay | `customer-java/src/main/java/com/wiom/service/handler/UniversalMessageHandler.java` |
| — | **Server presenters (`csp-os-yaml/services/csp-gateway-service`)** | | |
| presenter | HomeFeedService.java | recharge, renewal, rechargeproof, payout, automation, claim | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java` |
| presenter | WalletLabelKeyTranslator.java | wallet, payout, claim | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/wallet/service/WalletLabelKeyTranslator.java` |
| presenter | TaskCardResponse.java | recharge, claim | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/TaskCardResponse.java` |
| — | **Server presenters (`message-orchestrator-service`)** | | |
| presenter | SuggestionIntent.java | recharge, usage | `message-orchestrator-service/src/main/java/com/wiom/message_orchestrator/enums/SuggestionIntent.java` |
| — | **Server presenters (`csp-os-yaml/services/csp-recharge-automation-service`)** | | |
| presenter | RenewalErrorMessages.java | renewal, expiry, portal | `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/constants/RenewalErrorMessages.java` |
| presenter | IspFamilyStepMapping.java | renewal, portal | `csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/model/entity/IspFamilyStepMapping.java` |
