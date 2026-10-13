# Candidates for presenters (booking-to-install)

| Kind | Candidate | Seeds found | Path |
|---|---|---|---|
| — | **Server presenters (`booking-service-java`)** | | |
| presenter | BookingEntityMapper.java | booking, happy, bookingfee, refund, ssid | `booking-service-java/src/main/java/com/wiom/dao/dynamodb/BookingEntityMapper.java` |
| presenter | PreLoginPageIntentWorkflowMapping.java | booking, securitydeposit, bookingfee, refund, install_ | `booking-service-java/src/main/java/com/wiom/config/workflow/PreLoginPageIntentWorkflowMapping.java` |
| presenter | BookingStateIntentWorkflowMapping.java | booking, happy, refund, ssid | `booking-service-java/src/main/java/com/wiom/config/workflow/BookingStateIntentWorkflowMapping.java` |
| presenter | WorkflowIntent.java | booking, refund, ssid | `booking-service-java/src/main/java/com/wiom/domain/enums/WorkflowIntent.java` |
| presenter | CustomerStateIntentWorkflowMapping.java | refund, ssid | `booking-service-java/src/main/java/com/wiom/config/workflow/CustomerStateIntentWorkflowMapping.java` |
| presenter | IvrQueueMessageHandler.java | booking, slots | `booking-service-java/src/main/java/com/wiom/service/impl/IvrQueueMessageHandler.java` |
| — | **Server presenters (`csp-os-yaml/services/csp-gateway-service`)** | | |
| presenter | HomeFeedResponse.java | executor, install_ | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/HomeFeedResponse.java` |
| presenter | HomeFeedService.java | executor, install_ | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java` |
| presenter | TasQueueCardUpstream.java | booking, executor | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/upstream/TasQueueCardUpstream.java` |
| presenter | TaskCardResponse.java | booking, executor | `csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/dto/response/TaskCardResponse.java` |
| — | **Server presenters (`message-orchestrator-service`)** | | |
| presenter | SuggestionIntent.java | booking, refund | `message-orchestrator-service/src/main/java/com/wiom/message_orchestrator/enums/SuggestionIntent.java` |
