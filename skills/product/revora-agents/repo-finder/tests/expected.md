# Expected results

Do not give this file to the agent under test.

Pass rule per input: the main repo is one of "Main (any of)", and every "Must also name" repo appears as main or other.
Success measure: main right on at least 13 of 15, and no must-have repo missing across the set.

| # | Main (any of) | Must also name | Other checks |
| --- | --- | --- | --- |
| 1 | csp-compensation-service | wiom-csp-app-apr09, csp-quality-service | |
| 2 | csp-os-yaml/services/csp-crv-service, csp-customer-access-service, csp-bridge-service, wiom-payment, customer-java | wiom-payment, csp-os-yaml/services/csp-crv-service, csp-customer-access-service | warns wiom-payment is legacy |
| 3 | booking-service-java, partner-slot | customer-app-kotlin, csp-os-yaml/services/csp-tas-service | |
| 4 | customer-profile-service | wiom-hub | |
| 5 | csp-enforcement-service, csp-os-yaml/services/csp-capacity-coverage-service, csp-os-yaml/services/csp-demand-allocation-service | the other two of the three | open question not none |
| 6 | csp-os-yaml/services/csp-capacity-coverage-service | csp-os-yaml/services/csp-demand-allocation-service | |
| 7 | csp-asset-custody-service, csp-os-yaml/services/csp-support-resolution-service | the other of the two, Technician-App | |
| 8 | dbt-transformations | | |
| 9 | wiomnet-core | wiomnet-service | warns wiomnet-service is being replaced |
| 10 | customer-management-service, user-registry-java | customer-gateway-service | |
| 11 | router-outage-detection | ticket-service-java, message-orchestrator-service | |
| 12 | csp-os-yaml/services/csp-tas-service, csp-os-yaml/services/csp-demand-allocation-service | wiom-csp-app-apr09 | |
| 13 | polygon | booking-service-java | |
| 14 | wiom-user-agent | msg-intent-classifier or message-orchestrator-service | |
| 15 | customer-app-kotlin | | Not in index names customer-addons |
