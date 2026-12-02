# Word index

Index date: 27 Nov 2026. Everyday words and short forms, mapped to the repo (and folder) that owns them. `csp-os-yaml/<svc>` means folder `services/<svc>` in repo `csp-os-yaml`.

Contents:
1. Short forms and terms
2. Words to repo (A to Z)
3. Words that mean more than one thing (see also `gaps.md`, Names that mislead)

## 1. Short forms and terms

| Term | Meaning | Where |
| --- | --- | --- |
| CSP | Connectivity Service Provider: the local partner who runs the network and installs connections | CSP platform repos |
| TAS | Tenant App Spec: the service that runs install, restore and pickup tasks | `csp-os-yaml/csp-tas-service` |
| DAS | Demand and Allocation Service | `csp-os-yaml/csp-demand-allocation-service` |
| CRV | Customer Recharge Validator | `csp-os-yaml/csp-crv-service` |
| RV | Recharge Validator | `csp-os-yaml/csp-rv-service` |
| CAEO | Customer Access and Entitlement Obligation | `csp-customer-access-service` |
| FPV | Fraud or policy breach case against a CSP | `csp-enforcement-service` |
| NBREC, netbox | Netbox is the device at the customer's home; NBREC is getting it back | `csp-os-yaml/csp-tas-service` (task), `csp-asset-custody-service` (custody) |
| STV | Service task verification: checking a complaint fix with the customer | `csp-os-yaml/csp-support-resolution-service`, `ticket-service-java` |
| SD | Security deposit. CSP SD and customer SD are different things | CSP: `csp-os-yaml/csp-payment-settlement-service`. Customer: `customer-profile-service`, `customer-java` |
| CVS | Connection Validation Service: a telemetry check | `csp-os-yaml/csp-support-resolution-service` |
| UAF | Unified Attention Framework (CSP app bell) | `csp-attention-framework-service` |
| SPR | Service Parameter Repository: runtime settings. Not on the main branch; no repo | none (say so) |
| OS (a `*_LOCKED.md` file) | Operating Spec, a business spec. Not an operating system | `csp-os-yaml/os/` |
| PRD YAML | machine spec CSP code is generated from | `csp-os-yaml/yaml-prd/` |
| BDO | Business development officer (field sales) | `lead-service` |
| RTO | Return to origin (failed delivery) | `inventory-service` |
| TAT | Turnaround time | `csp-os-yaml/csp-support-resolution-service`, `ticket-service-java` |
| Kapture | Outside ticketing tool | `ticket-service-java`, `tickets-service-net` |
| CleverTap | Outside push and analytics tool | customer: `message-orchestrator-service`; CSP: `csp-os-yaml/csp-notification-service` |
| Pyrops, ShipRocket | Outside warehouse and shipping | `csp-asset-custody-service`, `inventory-service`, `integration-gateway-service` |
| LeadSquared | Outside sales CRM | `lead-service` |
| i2e1 | Wiom's old company name, seen in web addresses | none |
| pod | a business team grouping in report folders | `dbt-transformations` |
| Wiom NET, secondary signal | public or secondary WiFi product | Public WiFi repos |
| PM WANI | government public WiFi rules | `wiomnet-core` |
| Ghar ka Net | customer app name | `customer-app-kotlin`, `customer-app-ios` |
| WF-01, WF-02 | customer OS workflow ids: App Login, Booking | `customer-management-service`, `customer-internet-service` |
| dominance | a CSP program with install proof and plan consent | `csp-os-yaml/csp-rv-service`, `csp-os-yaml/csp-recharge-automation-service` |
| GX id | a router device id (GX and PNM prefixes), not a ticket number | router repos |

## 2. Words to repo

| Words | Main repo | Also look at |
| --- | --- | --- |
| allocation, assign connection to CSP, lead routing to CSP, taper, reallocation | `csp-os-yaml/csp-demand-allocation-service` | `csp-os-yaml/csp-capacity-coverage-service`, `csp-quality-service` |
| zone, capacity, coverage, CSP serviceability | `csp-os-yaml/csp-capacity-coverage-service` | `csp-os-yaml/csp-demand-allocation-service` |
| quality, CSP rating, SLA state, evaluation cycle, tier band | `csp-quality-service` | `telemetry-quality-service`, `csp-os-yaml/csp-support-resolution-service` |
| CSP payout, earnings, bonus, incentive, carry fee settings | `csp-compensation-service` | `csp-os-yaml/csp-payment-settlement-service`, `csp-quality-service` |
| CSP wallet, withdrawal, CSP security deposit, KYC, TDS, bank account | `csp-os-yaml/csp-payment-settlement-service` | `csp-compensation-service`, `csp-os-yaml/csp-gateway-service` |
| netbox, device custody, device order, device return, swap, device loss | `csp-asset-custody-service` | `csp-os-yaml/csp-tas-service`, `csp-os-yaml/csp-support-resolution-service`, `inventory-service` |
| warehouse stock, router dispatch, RTO, partner stock limit | `inventory-service` | `csp-asset-custody-service`, `csp-bridge-service` |
| connection state, activation, pause, deactivation, CSP reassignment | `csp-os-yaml/csp-connection-lifecycle-service` | `csp-customer-access-service`, `booking-service-java` |
| enforcement, restriction, CSP suspension, penalty, FPV, appeal | `csp-enforcement-service` | `csp-capability-intervention-svc`, `csp-compensation-service` |
| CSP exit, offboarding, exit risk, re-entry | `csp-exit-service` | `csp-capability-intervention-svc`, `csp-os-yaml/csp-payment-settlement-service` |
| intervention, underperforming CSP | `csp-capability-intervention-svc` | `csp-enforcement-service`, `csp-quality-service` |
| complaint (CSP side), escalation, TAT, SLA breach, STV | `csp-os-yaml/csp-support-resolution-service` | `ticket-service-java`, `csp-os-yaml/csp-tas-service` |
| install task, restore, shifting, technician assignment, install OTP, task feed | `csp-os-yaml/csp-tas-service` | `wiom-csp-app-apr09`, `Technician-App`, `csp-os-yaml/csp-gateway-service` |
| customer access, entitlement, supply recharge | `csp-customer-access-service` | `csp-os-yaml/csp-crv-service`, `csp-os-yaml/csp-rv-service` |
| ISP portal renewal, auto recharge on portal (H8, Elxire, Jaze) | `csp-os-yaml/csp-recharge-automation-service` | `csp-os-yaml/csp-tas-service` |
| recharge confirmation, payment reversed (CSP side) | `csp-os-yaml/csp-crv-service` | `csp-customer-access-service`, `csp-bridge-service` |
| recharge window, expiry sweep, plan catalog (CSP side) | `csp-os-yaml/csp-rv-service` | `csp-os-yaml/csp-connection-lifecycle-service` |
| CSP app banner | `csp-os-yaml/csp-banner-service` | `wiom-csp-app-apr09` |
| CSP push, bell, inbox, home feed | `csp-attention-framework-service` | `csp-os-yaml/csp-notification-service` |
| ops view, read model, audit trail (CSP) | `csp-os-yaml/csp-visibility-service` | none |
| event routing, who listens to an event | `csp-routing-registry-service` | `csp-os-yaml/shared-libs/csp-event-contracts` |
| event shape, event schema | `csp-os-yaml/shared-libs/csp-event-contracts` | each split-out repo has its own copy |
| CSP login, CSP onboarding, partner app backend | `csp-os-yaml/csp-gateway-service` | `wiom-csp-app-apr09` |
| CSP app screen | `wiom-csp-app-apr09` | `csp-os-yaml/csp-gateway-service` and the service behind it |
| technician app | `Technician-App` | `csp-os-yaml/csp-tas-service` |
| booking, new connection, slot, address, booking cancel | `booking-service-java` | `customer-internet-service`, `partner-slot`, `csp-os-yaml/csp-connection-lifecycle-service` |
| slot availability | `partner-slot` | `booking-service-java` |
| lead, zone check by map, BDO, LeadSquared | `lead-service` | `booking-service-java` |
| customer account, plan, billing, renewal, win-back, mobile number change | `customer-java` | `user-registry-java`, `wiom-payment`, `customer-offer-service` |
| offer, welcome offer, reward, segment | `customer-offer-service` | `customer-java`, `polygon` |
| plan suggestion, customer security deposit, late fee | `customer-profile-service` | `customer-java`, `payments-service` |
| booking fee, service area, price by location | `polygon` | `booking-service-java`, `customer-internet-service` |
| can we serve this address, promise, nearest partner | `genie-serviceability` | `polygon`, `csp-os-yaml/csp-capacity-coverage-service` |
| booking payment, UPI, refund, transaction history | `payments-service` | `booking-service-java`, `wiom-payment` |
| renewal payment, recharge payment, autopay | `wiom-payment` | `customer-java`, `csp-bridge-service` |
| expert wallet | `ledger-service` | none |
| customer login, OTP (customer), session | `customer-management-service` | `customer-gateway-service`, `user-registry-java` |
| staff login, roles, admin permissions | `internal-user-service` | `wiom-hub` |
| admin panel, hub, service portal | `wiom-hub` | `internal-user-service` |
| customer app (Android) | `customer-app-kotlin` | `customer-gateway-service` |
| customer app (iPhone) | `customer-app-ios` | `customer-app-kotlin` |
| support ticket, Kapture | `ticket-service-java` | `tickets-service-net`, `csp-os-yaml/csp-support-resolution-service` |
| IVR, calls, masked number, missed call | `ivr-service` | `csp-os-yaml/csp-tas-service` |
| customer message, SMS, WhatsApp, notification to customer | `message-orchestrator-service` | none |
| chat intent, sentiment | `msg-intent-classifier` | `message-orchestrator-service` |
| support bot, AI support agent | `wiom-user-agent` | `message-orchestrator-service` |
| router outage, internet down | `router-outage-detection` | `ticket-service-java`, `telemetry-service-java` |
| router ping, last seen, heartbeat | `telemetry-service-java` | `telemetry-data-consumer` |
| optical power, speed test score, faulty ONT | `telemetry-quality-service` | `csp-quality-service`, `telemetry-data-consumer` |
| data usage, bandwidth | `data-usage-aggregator` | `dbt-transformations` |
| router script, firmware upgrade, remote operation | `router-commands` | `router-api-java`, `wiom-router` |
| router record, router registry | `router-api-java` | `wiom-router` |
| captive portal, Wiom NET, secondary plan, PM WANI | `wiomnet-core` | `wiom-net-backend`, `wifidog-service-java`, `wiom-secondary-signal` |
| partner webhook, Pyrops callback | `integration-gateway-service` | `csp-asset-custody-service` |
| report, metric, dashboard, funnel | `dbt-transformations` | the repo whose data it reads |

## 3. Words that mean more than one thing

These words name several flows. List each candidate as a separate "other repo" with its meaning, and write the open question in the output.

| Word | Possible meanings |
| --- | --- |
| suspended (CSP) | zone eligibility (`csp-os-yaml/csp-capacity-coverage-service`), enforcement state (`csp-enforcement-service`), exposure band (`csp-os-yaml/csp-demand-allocation-service`). In the hub, `TEMP_SUSPENDED` is a partner status (`wiom-hub`) |
| exit | CSP exit (`csp-exit-service`), enforcement pre-exit or FPV (`csp-enforcement-service`), intervention exit advice (`csp-capability-intervention-svc`) |
| recharge, renewal | customer pays (`wiom-payment`, `customer-java`), CSP side confirms (`csp-os-yaml/csp-crv-service`, `csp-os-yaml/csp-rv-service`), ISP portal renewal (`csp-os-yaml/csp-recharge-automation-service`), ES recharge task (`csp-os-yaml/csp-tas-service`), Wiom NET plan (`wiomnet-core`) |
| security deposit | CSP deposit (`csp-os-yaml/csp-payment-settlement-service`) or customer deposit (`customer-profile-service`, `customer-java`) |
| wallet | CSP wallet (`csp-os-yaml/csp-payment-settlement-service`), customer wallet (`wiom-payment`), expert wallet (`ledger-service`) |
| ticket, complaint | customer ticket (`ticket-service-java`, `tickets-service-net`) or CSP-side complaint task (`csp-os-yaml/csp-support-resolution-service`) |
| lead | sales lead (`lead-service`) or, in the CSP app, an install booking pushed to the CSP (`csp-os-yaml/csp-tas-service`, `wiom-csp-app-apr09`) |
| inventory, device | warehouse stock (`inventory-service`) or CSP-held devices (`csp-asset-custody-service`) |
| offline, online (router) | customer ping threshold, partner ping-drop alert, phone connection check, or a screen field. Name the surface first |
| serviceability | customer-side check (`genie-serviceability`, `polygon`, `lead-service`) or CSP zone eligibility (`csp-os-yaml/csp-capacity-coverage-service`) |
| gateway | CSP (`csp-os-yaml/csp-gateway-service`), admin (`internal-user-service`), customer (`customer-gateway-service`), partner webhooks (`integration-gateway-service`) |
| login, OTP | customer (`customer-management-service`, `user-registry-java`, `user-registry`), CSP (`csp-os-yaml/csp-gateway-service`), staff (`internal-user-service`), captive portal (`wiomnet-core`) |
| notification | customer (`message-orchestrator-service`), CSP push (`csp-os-yaml/csp-notification-service`), CSP bell and feed (`csp-attention-framework-service`) |
| booking | old booking service (`booking-service-java`) or new journey (`customer-internet-service`) |
| which API triggers X | could be an HTTP route, an incoming CSP event, or a timer. Name all three kinds of entry in the open question |
