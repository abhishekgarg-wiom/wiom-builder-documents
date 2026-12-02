# Repo index

Index date: 27 Nov 2026. 57 repos in GitHub org `wiom-tech`. Each entry was last checked on the date shown; older dates are more likely to be out of date.

Contents:
1. CSP platform (partner network): `csp-os-yaml` and 9 split-out repos
2. Customer side
3. Customer OS (new customer services)
4. Mobile apps
5. Internal and admin
6. Payments and wallets
7. Router, device and telemetry
8. Public WiFi (Wiom NET, captive portal)
9. Support, chat and calls
10. Data and reports

How to read an entry:
- **Owns**: what the repo is the source of truth for.
- **Search words**: words people use for it. Match the input against these first.
- **Status**: `live`, `legacy` (old code, still running, prefer the newer repo), `being replaced by X`, `replacing X`, `early build` (little or no business logic yet).
- **Works with**: repos it often calls or is called by. Use these for "other repos to explore".
- **Folder**: only for repos that hold several services.

---

## 1. CSP platform (partner network)

A CSP is the local partner who runs the network and installs connections. Most CSP code is in `csp-os-yaml` plus 9 repos split out of it in Oct to Nov 2026. CSP services talk to each other by events, routed through `csp-routing-registry-service`. Partner apps reach them through `csp-gateway-service`.

### csp-os-yaml
- Area: CSP platform
- Owns: the CSP platform monorepo. Holds 13 services, 2 shared libraries, the business specs (`os/`) and the machine specs (`yaml-prd/`) the service code is generated from.
- Search words: CSP platform, csp monorepo, partner platform, operating spec, OS doc, PRD yaml, codegen
- Status: live. 9 services moved out to their own repos in Oct to Nov 2026 (below); do not look for them here.
- Last checked: 27 Nov 2026
- Folders (name the folder, not just the repo):

| Folder | Owns | Search words |
| --- | --- | --- |
| `services/csp-gateway-service` | CSP and partner app entry point: CSP login by OTP, tokens, CSP accounts, app versions, and many pass-through endpoints that the CSP app calls | CSP login, CSP onboarding, partner gateway, app version |
| `services/csp-tas-service` | Doing the work of a task: new install (slots, technician, OTP, fee, install checks, reminders), restore and shifting, device pickup (NBREC), ES recharge tasks, customer migration, IVR calling. Largest service | TAS, install task, restore, shifting, netbox pickup, NBREC, technician assign, install OTP, task feed |
| `services/csp-demand-allocation-service` | Which CSP gets a new connection: allocation, zone exposure, taper tiers, acceptance deadline, reallocation on decline or timeout | allocation, assign to CSP, lead routing, taper, reallocation, P41 |
| `services/csp-capacity-coverage-service` | Zones, CSP zone eligibility, capacity caps, coverage, holds, remediation | zone, capacity, coverage, serviceability (CSP side), zone eligibility |
| `services/csp-connection-lifecycle-service` | The connection state: activation, pause, deactivation, CSP reassignment, booking closure | connection state, activation, deactivation, pause, reassignment |
| `services/csp-payment-settlement-service` | CSP wallet, security deposit and top-up, bank KYC, withdrawals, TDS and tax, dues, reconciliation | CSP wallet, withdrawal, security deposit, SD, KYC, TDS, payout to bank |
| `services/csp-recharge-automation-service` | Renewing on ISP portals by robot (H8, Elxire, Jaze and others) and install proof review (dominance) | ISP portal, auto renewal, portal recharge, install verification, dominance |
| `services/csp-crv-service` | Customer-paid recharge confirmed or reversed, and plan expiry | CRV, recharge confirmed, payment reversed, plan expiry |
| `services/csp-rv-service` | Recharge window and expiry sweeps, recharge gates, plan catalog, dominance consent and payout settings | RV, recharge window, expiry sweep, dominance, plan catalog |
| `services/csp-support-resolution-service` | Customer complaint on the CSP side: intake, tasks, escalation, TAT and SLA, shifting complaints, device swap, service task check (STV) | complaint, CSP ticket, escalation, TAT, SLA breach, STV, reopen |
| `services/csp-notification-service` | Sends CSP push and profile updates to CleverTap from platform events | CSP notification, CleverTap, push to CSP |
| `services/csp-banner-service` | In-app banners in the CSP app: when to show or hide | banner, in-app alert, CSP app banner |
| `services/csp-visibility-service` | Read-only views for ops, strategy and CSPs, change notices, audit trail | visibility, ops view, read model, audit trail |
| `services/shared-libs/csp-event-contracts` | The shape of every CSP platform event | event schema, event contract, payload |
| `services/shared-libs/csp-auth-service` | Permission checks for CSP endpoints | permission, access control, Permit.io |

### csp-routing-registry-service
- Area: CSP platform
- Owns: which service gets which CSP event (the event routing list).
- Search words: event routing, who subscribes, pub/sub, event registry
- Status: live (split out 28 Oct 2026)
- Works with: every CSP service
- Last checked: 27 Nov 2026

### csp-bridge-service
- Area: CSP platform
- Owns: the link between CSP services and older or outside systems: device dispatch and return to the old router system, partner telemetry rollups to quality, renewal payments to CRV.
- Search words: bridge, legacy sync, RabbitMQ inbound, CBS
- Status: live (split out 4 Nov 2026)
- Works with: csp-os-yaml (csp-crv-service), csp-quality-service, wiom-router, customer-java, inventory-service
- Last checked: 27 Nov 2026

### csp-compensation-service
- Area: CSP platform
- Owns: what a CSP earns: payout per recharge, bonus tiers, assurance bonus, entitlement ledger, manual adjustments, device loss charges, carry fee settings, FPV holds, recovery payouts, install support earnings.
- Search words: CSP payout, earnings, bonus, incentive, compensation, entitlement ledger, adjustment, carry fee
- Status: live (split out 12 Nov 2026)
- Works with: csp-asset-custody-service, csp-quality-service, csp-os-yaml (csp-payment-settlement-service, csp-rv-service), internal-user-service
- Last checked: 27 Nov 2026

### csp-quality-service
- Area: CSP platform
- Owns: CSP quality scoring: SLA state, install quality, service reliability and stability, customer experience, evaluation cycles and verdicts, tier bands, complaint ledger.
- Search words: CSP quality, rating, SLA, score, verdict, tier band, evaluation cycle, install quality
- Status: live (split out 12 Nov 2026)
- Works with: csp-bridge-service, telemetry-quality-service, csp-os-yaml (csp-support-resolution-service, csp-demand-allocation-service), customer-java
- Last checked: 27 Nov 2026

### csp-enforcement-service
- Area: CSP platform
- Owns: action against a CSP: restriction, pre-exit, FPV (fraud or policy breach) cases, appeals and reinstatement, money holds and releases.
- Search words: enforcement, restriction, suspension, penalty, FPV, fraud, appeal, contest
- Status: live (split out 12 Nov 2026)
- Works with: csp-capability-intervention-svc, csp-compensation-service, csp-asset-custody-service, wiom-hub
- Last checked: 27 Nov 2026

### csp-asset-custody-service
- Area: CSP platform
- Owns: devices held by CSPs: netbox custody, device orders and dispatch, device swap, returns and pickups, carry fee, device loss and liability.
- Search words: netbox, device custody, device order, device return, swap, device loss, carry fee, warehouse return
- Status: live (split out mid Nov 2026)
- Works with: csp-os-yaml (csp-tas-service, csp-support-resolution-service, csp-connection-lifecycle-service, csp-payment-settlement-service), csp-compensation-service, integration-gateway-service, csp-bridge-service, inventory-service
- Last checked: 27 Nov 2026

### csp-capability-intervention-svc
- Area: CSP platform
- Owns: plans to help CSPs that perform badly: intervention plans, routing taper, support money, relapse tracking, exit advice.
- Search words: intervention, underperforming CSP, capability, relapse, support plan
- Status: live (split out mid Nov 2026)
- Works with: csp-enforcement-service, csp-os-yaml (csp-banner-service, csp-demand-allocation-service), csp-exit-service
- Last checked: 27 Nov 2026

### csp-customer-access-service
- Area: CSP platform
- Owns: whether a customer's connection should have access (CAEO), and supply recharge needs.
- Search words: customer access, entitlement, CAEO, supply recharge
- Status: live (split out mid Nov 2026)
- Works with: csp-os-yaml (csp-crv-service, csp-rv-service, csp-tas-service, csp-connection-lifecycle-service)
- Last checked: 27 Nov 2026

### csp-exit-service
- Area: CSP platform
- Owns: a CSP leaving the network: exit stages, exit risk, re-entry, settlement on exit, exit timers.
- Search words: CSP exit, offboarding, exit risk, re-entry, deactivation timer
- Status: live (split out mid Nov 2026)
- Works with: csp-os-yaml (csp-demand-allocation-service, csp-payment-settlement-service), csp-capability-intervention-svc
- Last checked: 27 Nov 2026

### csp-attention-framework-service
- Area: CSP platform
- Owns: what the CSP is asked to pay attention to: push rules, bell inbox, home feed, plus the backend of the CSP admin portal.
- Search words: attention, bell, inbox, home feed, push rules, CSP notification inbox
- Status: live (Python)
- Works with: csp-os-yaml (csp-gateway-service), wiom-hub
- Last checked: 21 Nov 2026

---

## 2. Customer side

The older customer services. They talk by RabbitMQ messages, not CSP events, and reach the CSP platform over plain HTTP.

### customer-java
- Area: Customer side
- Owns: the customer account and its life: plans, pay-as-you-go billing, coupons, renewals and win-back, moving a customer between partners, mandates, security deposits, router state.
- Search words: customer account, plan, billing, renewal, win-back, migration, mobile number change, customer backend
- Status: live
- Works with: booking-service-java, csp-os-yaml, csp-quality-service, customer-profile-service, customer-offer-service, payments-service, wiom-payment, message-orchestrator-service
- Last checked: 21 Nov 2026

### booking-service-java
- Area: Customer side
- Owns: a customer's booking for a new connection: create and track it, install scheduling, IVR handshake, slot and address, serviceability check, booking chat and rating, booking payment status.
- Search words: booking, new connection, install booking, slot, address, booking fee, booking cancel
- Status: live. `customer-internet-service` is being built to replace it.
- Works with: payments-service, polygon, customer-profile-service, customer-offer-service, csp-os-yaml (csp-connection-lifecycle-service, csp-tas-service), installation, partner-slot, message-orchestrator-service, router-outage-detection, tickets-service-net
- Last checked: 21 Nov 2026

### lead-service
- Area: Customer side
- Owns: leads, zone eligibility by map area, sales staff (BDO) attendance and tasks, LeadSquared sync.
- Search words: lead, zone check, BDO, LeadSquared, lead campaign
- Status: live
- Works with: booking-service-java, customer-java, internal-user-service
- Last checked: 20 Aug 2026

### partner-slot
- Area: Customer side
- Owns: install slot setup and availability, partner router pickup, plan expiry for network users, partner task interests, risk of partners bypassing Wiom.
- Search words: slot, slot availability, router pickup, disintermediation
- Status: live
- Works with: booking-service-java, inventory-service, customer-java
- Last checked: 20 Aug 2026

### customer-offer-service
- Area: Customer side
- Owns: welcome and renewal offers, who qualifies, rewards on recharge, redemption, customer segments.
- Search words: offer, welcome offer, reward, bonus days, segment, win-back offer
- Status: live
- Works with: booking-service-java, customer-java, polygon
- Last checked: 21 Nov 2026

### customer-profile-service
- Area: Customer side
- Owns: plan suggestions by segment, customer usage metrics, security deposit (create, close, late fee, waive, refund, pickup).
- Search words: plan recommendation, security deposit, late fee, segment rules
- Status: live
- Works with: customer-java, payments-service, polygon, message-orchestrator-service
- Last checked: 23 Aug 2026

### polygon
- Area: Customer side
- Owns: service area shapes on the map, booking fee by location and test group, security deposit settings per area, plans per area.
- Search words: polygon, service area, booking fee, location pricing, group flow
- Status: live
- Works with: booking-service-java, customer-profile-service, customer-offer-service
- Last checked: 21 Nov 2026

### genie-serviceability
- Area: Customer side
- Owns: can we serve this location and by when ("promise"), nearby partners, scoring model, decision settings. Main code in `apps/promise-maker/`.
- Search words: serviceability, Genie, promise, nearest partner, coverage check
- Status: live (Python)
- Works with: csp-os-yaml (csp-gateway-service), booking-service-java, customer-internet-service, dbt-transformations
- Last checked: 07 Nov 2026

### inventory-service
- Area: Customer side
- Owns: router stock held in warehouses and by partners: stock requests, dispatch, delivery, returns to origin, device records, partner stock limits. Not CSP-held device custody (that is `csp-asset-custody-service`).
- Search words: inventory, warehouse stock, router dispatch, RTO, stock limit
- Status: live
- Works with: csp-bridge-service, wiom-router, internal-user-service, partner-slot
- Last checked: 26 Sep 2026

### installation
- Area: Customer side
- Owns: older install and field task system ("Tasks"): task allocation, router pickup checks, tickets, incentives.
- Search words: tasks, old install system, field ops, router pickup check
- Status: legacy (.NET)
- Works with: booking-service-java, customer-java, telemetry-service-java, tickets-service-net
- Last checked: 20 Aug 2026

---

## 3. Customer OS (new customer services)

New services built in 2026 from a shared template. Some are early builds.

### customer-gateway-service
- Area: Customer OS
- Owns: the customer app's entry point: routes calls to backend services, login hand-off, customer token checks.
- Search words: customer gateway, customer login, customer API entry
- Status: live
- Works with: customer-app-kotlin, customer-app-ios, user-registry-java, customer-java, payments-service, customer-offer-service, customer-profile-service, ticket-service-java, message-orchestrator-service
- Last checked: 21 Nov 2026

### customer-management-service
- Area: Customer OS
- Owns: new customer login backend: OTP login, sessions and tokens, moving accounts from the old system one at a time.
- Search words: customer login, OTP, session, App Login, WF-01, customer OS
- Status: live, new (login built Nov 2026)
- Works with: customer-gateway-service, customer-internet-service
- Last checked: 21 Nov 2026

### customer-internet-service
- Area: Customer OS
- Owns: new customer booking journey: start or resume a booking, serviceability verdict, booking fee, checkout, payment check.
- Search words: new booking journey, WF-02, customer booking service, booking fee
- Status: replacing booking-service-java (in progress)
- Works with: genie-serviceability, payments-service, customer-management-service, booking-service-java
- Last checked: 07 Nov 2026

### customer-continuity-service
- Area: Customer OS
- Owns: nothing yet. Shell only; the continuity domain is not written.
- Search words: customer continuity
- Status: early build
- Works with: none yet
- Last checked: 24 Oct 2026

---

## 4. Mobile apps

### customer-app-kotlin
- Area: Mobile apps
- Owns: the Android customer app: booking, plans and WiFi name, payments, support chat, install tracking. GitHub name may show as `CustomerApp-KOTLIN`.
- Search words: customer app, Android app, Wiom app, Ghar ka Net
- Status: live
- Works with: customer-gateway-service, booking-service-java, payments-service, wiom-payment, customer-offer-service, customer-profile-service, polygon, message-orchestrator-service
- Last checked: 21 Nov 2026

### customer-app-ios
- Area: Mobile apps
- Owns: the iPhone customer app, a copy of the Android app's journeys.
- Search words: iOS app, iPhone app
- Status: live
- Works with: customer-app-kotlin, customer-gateway-service, message-orchestrator-service
- Last checked: 21 Nov 2026

### wiom-csp-app-apr09
- Area: Mobile apps
- Owns: the Android app for CSPs (partners): installs, restores, tasks. Screens come from the server; the app holds no business rules.
- Search words: CSP app, partner app, field agent app
- Status: live
- Works with: csp-os-yaml (csp-gateway-service and the services behind it)
- Last checked: 21 Nov 2026

### Technician-App
- Area: Mobile apps
- Owns: the Android app for technicians who do tasks a CSP hands them: install, restore, netbox pickup and swap.
- Search words: technician app, installer app, field app
- Status: live
- Works with: csp-os-yaml (csp-gateway-service, csp-tas-service), wiom-csp-app-apr09
- Last checked: 20 Aug 2026

---

## 5. Internal and admin

### wiom-hub
- Area: Internal and admin
- Owns: the staff admin website ("service portal") for partners, customers, CSPs, tickets, stock, bookings.
- Search words: hub, admin panel, service portal, ops console, internal tool
- Status: live
- Works with: internal-user-service, csp-os-yaml, csp-enforcement-service, csp-asset-custody-service, csp-attention-framework-service
- Last checked: 21 Nov 2026

### internal-user-service
- Area: Internal and admin
- Owns: staff login, roles and permissions, and the gateway that routes admin calls to about 40 services.
- Search words: admin login, staff roles, permissions, RBAC, internal gateway
- Status: live
- Works with: wiom-hub and most backend services
- Last checked: 07 Nov 2026

### integration-gateway-service
- Area: Internal and admin
- Owns: entry point for outside partners' callbacks. Today carries one: the Pyrops warehouse callback.
- Search words: webhook, partner callback, Pyrops
- Status: live
- Works with: csp-asset-custody-service
- Last checked: 21 Nov 2026

### user-registry
- Area: Internal and admin
- Owns: older login for customers, staff and partners: OTP, tokens, account, address and KYC records.
- Search words: login, OTP, auth, WhoAmI, account
- Status: legacy (.NET), being replaced by user-registry-java
- Works with: booking-service-java, lead-service, installation, wiom-payment
- Last checked: 23 Aug 2026

### user-registry-java
- Area: Internal and admin
- Owns: Java rewrite of user-registry: OTP, tokens, accounts, KYC, mobile number change, TV login, removing a customer's identity.
- Search words: login, OTP, change mobile number, identity
- Status: replacing user-registry (in progress)
- Works with: customer-gateway-service, booking-service-java, customer-java, message-orchestrator-service
- Last checked: 14 Nov 2026

---

## 6. Payments and wallets

### payments-service
- Area: Payments and wallets
- Owns: newer customer payments: starting a payment, UPI, refunds, payouts, gateway webhooks, account transaction history. Used for booking payments.
- Search words: payment, UPI, refund, payout, transaction history, webhook
- Status: live
- Works with: booking-service-java, customer-java, customer-profile-service, customer-internet-service
- Last checked: 24 Oct 2026

### wiom-payment
- Area: Payments and wallets
- Owns: older customer payment and wallet service: payments, Juspay and Razorpay, renewals, refunds, autopay. Renewal (recharge) payments still go here.
- Search words: renewal payment, recharge payment, autopay, wallet, old payment
- Status: legacy (.NET). A Java rewrite exists but is not live.
- Works with: customer-app-kotlin, customer-java, booking-service-java, wiom-net-backend
- Last checked: 31 Oct 2026

### ledger-service
- Area: Payments and wallets
- Owns: the "Expert Wallet": per-user wallet, balance, history, UPI checks and payouts.
- Search words: expert wallet, wallet, UPI payout, withdrawal
- Status: live
- Works with: csp-os-yaml (csp-gateway-service)
- Last checked: 14 Nov 2026

---

## 7. Router, device and telemetry

### wiom-router
- Area: Router and telemetry
- Owns: older backend that routers call for scripts, health and settings, plus router stock endpoints.
- Search words: router remote, router script, router health, router inventory
- Status: legacy (.NET), being replaced by router-api-java and router-commands
- Works with: router-api-java, router-commands, csp-bridge-service, inventory-service
- Last checked: 21 Nov 2026

### router-api-java
- Area: Router and telemetry
- Owns: Java rewrite of wiom-router: router records, router stock, remote operations.
- Search words: router api, router registry, remote operation
- Status: replacing wiom-router (in progress)
- Works with: wiom-router, router-commands, telemetry-service-java, internal-user-service
- Last checked: 21 Nov 2026

### router-commands
- Area: Router and telemetry
- Owns: scripts routers pull for pending operations, daily operations, firmware upgrade.
- Search words: router commands, router script, firmware upgrade, daily op
- Status: replacing part of wiom-router
- Works with: router-api-java, wiom-router
- Last checked: 21 Nov 2026

### telemetry-service-java
- Area: Router and telemetry
- Owns: router ping intake, device setting changes, last ping time.
- Search words: router ping, heartbeat, telemetry, last seen
- Status: live
- Works with: router-api-java, telemetry-data-consumer, installation
- Last checked: 21 Nov 2026

### telemetry-data-consumer
- Area: Router and telemetry
- Owns: storing router ping and metrics data, optical power reads, session sync to Snowflake.
- Search words: router metrics, optical power, telemetry store
- Status: live
- Works with: telemetry-service-java, dbt-transformations
- Last checked: 07 Nov 2026

### telemetry-quality-service
- Area: Router and telemetry
- Owns: daily quality score per CSP from telemetry (optical and speed tests), impacted connections list for the CSP app.
- Search words: telemetry score, optical, speed test, impacted connections, faulty ONT
- Status: live
- Works with: csp-quality-service, csp-os-yaml (csp-gateway-service)
- Last checked: 21 Nov 2026

### router-outage-detection
- Area: Router and telemetry
- Owns: spotting internet outages from router pings, tracking recovery, sending alerts.
- Search words: outage, internet down, connectivity, ping drop
- Status: live
- Works with: booking-service-java, ticket-service-java, ivr-service, wiom-user-agent
- Last checked: 23 Aug 2026

### data-usage-aggregator
- Area: Router and telemetry
- Owns: data usage per router and user per hour, daily usage export.
- Search words: data usage, bandwidth, session, usage report
- Status: live
- Works with: dbt-transformations
- Last checked: 11 Sep 2026

---

## 8. Public WiFi (Wiom NET, captive portal)

A separate product from home internet: paid public or secondary WiFi through a login page.

### wiomnet-core
- Area: Public WiFi
- Owns: captive portal backend: user check, plans, payment, OTP login, device login, PM WANI rules.
- Search words: Wiom NET, captive portal, secondary plan, PM WANI, public WiFi
- Status: replacing wiomnet-service (in progress)
- Works with: wiomnet-service, ivr-service, internal-user-service, payments-service
- Last checked: 21 Nov 2026

### wiomnet-service
- Area: Public WiFi
- Owns: older secondary plan service: get and extend plans, config.
- Search words: secondary plan, plan extension
- Status: being replaced by wiomnet-core
- Works with: wiomnet-core, wiom-hub
- Last checked: 23 Aug 2026

### wiom-net-backend
- Area: Public WiFi
- Owns: Wiom NET plan purchase and activation for home routers and secondary users.
- Search words: Wiom NET, plan activation, secondary signal
- Status: legacy (.NET)
- Works with: wiom-payment, wiom-secondary-signal, wifidog-service-java
- Last checked: 31 Oct 2026

### wiom-secondary-signal
- Area: Public WiFi
- Owns: older login website for the captive portal: OTP login, plan purchase, router self-registration.
- Search words: captive login, DIY registration, secondary plan
- Status: legacy (.NET)
- Works with: wiom-net-backend, wiomnet-core, wifidog-service-java
- Last checked: 21 Nov 2026

### wifidog-service-java
- Area: Public WiFi
- Owns: router login checks for the captive portal, live user sessions, session usage records.
- Search words: wifidog, captive auth, session
- Status: live (Java rewrite of an older C# service)
- Works with: wiom-net-backend, wiom-secondary-signal
- Last checked: 31 Oct 2026

---

## 9. Support, chat and calls

### ticket-service-java
- Area: Support
- Owns: customer support tickets: create, assign, resolve, reopen, comments, TAT checks, Kapture sync, the ticket side of service task checks (STV).
- Search words: ticket, support ticket, complaint, Kapture, TAT
- Status: replacing tickets-service-net (the older listeners are turned off)
- Works with: csp-os-yaml (csp-support-resolution-service), customer-java, message-orchestrator-service, router-outage-detection
- Last checked: 07 Nov 2026

### tickets-service-net
- Area: Support
- Owns: older support tickets and Kapture sync.
- Search words: ticket, Kapture
- Status: legacy (.NET), being replaced by ticket-service-java
- Works with: csp-os-yaml (csp-support-resolution-service), booking-service-java, installation
- Last checked: 20 Aug 2026

### ivr-service
- Area: Support
- Owns: phone calls in and out for customers and partners, call outcomes, masked numbers, device PINs.
- Search words: IVR, call, phone, masked number, welcome call, missed call
- Status: live
- Works with: csp-os-yaml (csp-tas-service, csp-gateway-service), customer-java, wiomnet-core, router-outage-detection, partner-slot
- Last checked: 24 Oct 2026

### message-orchestrator-service
- Area: Support
- Owns: customer messages: templates, message flows, chat suggestions, CleverTap events.
- Search words: customer message, notification, SMS, WhatsApp, CleverTap, chat suggestion
- Status: live
- Works with: booking-service-java, customer-java, user-registry-java, wiom-user-agent
- Last checked: 21 Nov 2026

### msg-intent-classifier
- Area: Support
- Owns: reading a customer's chat message and naming what they want and how they feel.
- Search words: intent, chat classification, sentiment
- Status: live (Python)
- Works with: booking-service-java, customer-gateway-service
- Last checked: 21 Nov 2026

### wiom-user-agent
- Area: Support
- Owns: AI customer support agent that reads the customer's state and decides a reply.
- Search words: support bot, AI agent, customer chat agent
- Status: early build (Release 1 in progress)
- Works with: message-orchestrator-service, router-outage-detection, booking-service-java
- Last checked: 14 Nov 2026

---

## 10. Data and reports

### dbt-transformations
- Area: Data
- Owns: every report, metric, funnel and dashboard number, built as dbt models on Snowflake. Folders by team (`csp_pod`, `customer_pod`). Do not extend `deprecated_models/`.
- Search words: report, metric, dashboard, funnel, Snowflake, dbt, analytics
- Status: live. Not a service other code calls; point here only for data and reporting questions.
- Works with: any repo whose data the report reads
- Last checked: 21 Nov 2026
