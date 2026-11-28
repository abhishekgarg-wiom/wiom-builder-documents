# Flows across repos

Index date: 27 Nov 2026 (flows last checked 17 Oct 2026; CSP repo split since then is applied). Use a flow when the input is about a journey, not one screen or one rule. Every repo in the flow is a candidate "other repo". The step where the change lands is the main repo.

Contents:
1. Booking to install
2. Recharge (renewal) payment
3. Refund (booking fee and customer deposit)
4. Device swap, return and custody
5. Service ticket (complaint to fix)
6. How the two sides connect

## 1. Booking to install

A paid booking becomes a live connection.

Order: `customer-app-kotlin` -> `booking-service-java` -> `payments-service` (booking payment) -> `booking-service-java` -> `installation` (old task system, still told) and `csp-os-yaml/csp-connection-lifecycle-service` (crosses to the CSP side over HTTP) -> `csp-os-yaml/csp-demand-allocation-service` (picks a CSP) -> `csp-os-yaml/csp-tas-service` (install task) -> `wiom-csp-app-apr09` and `Technician-App` (via `csp-os-yaml/csp-gateway-service`) -> `csp-asset-custody-service` (device bound) -> `csp-customer-access-service` -> back to `booking-service-java` (status by RabbitMQ).

Also touch: `partner-slot` (slots), `polygon` (booking fee), `genie-serviceability` (can we serve), `customer-internet-service` (new booking journey being built).

## 2. Recharge (renewal) payment

A customer pays a renewal and the CSP side gives access.

Order: `customer-app-kotlin` -> `wiom-payment` (old payment service; renewals are here, not `payments-service`) -> `customer-java` -> `csp-bridge-service` -> `csp-os-yaml/csp-crv-service` -> `csp-customer-access-service` -> `csp-os-yaml/csp-rv-service` -> `csp-os-yaml/csp-connection-lifecycle-service` and `csp-compensation-service` (CSP credit). Supply recharge goes `csp-customer-access-service` -> `csp-os-yaml/csp-tas-service`. `installation` also hears about renewals (ISP recharge reminders).

Watch: two different "recharge confirmed" steps (CRV is the customer paid; RV is the CSP side validated).

## 3. Refund (booking fee and customer deposit)

Order (booking fee): a cancel or closure in `booking-service-java` (closures come from `csp-os-yaml/csp-connection-lifecycle-service` or `csp-os-yaml/csp-tas-service`) -> `payments-service` or `wiom-payment` -> back to `booking-service-java`.

Order (customer deposit): router pickup done in `customer-java` -> `customer-profile-service` -> `payments-service` -> `customer-java`.

## 4. Device swap, return and custody

Order (swap): `wiom-csp-app-apr09` -> `csp-os-yaml/csp-gateway-service` -> `csp-os-yaml/csp-support-resolution-service` -> `csp-asset-custody-service` -> `csp-os-yaml/csp-tas-service`.

Order (return and custody): `csp-os-yaml/csp-connection-lifecycle-service` or `csp-os-yaml/csp-tas-service` -> `csp-asset-custody-service`. Warehouse returns: `inventory-service` -> `csp-bridge-service` -> `csp-asset-custody-service`. Then `csp-asset-custody-service` -> `csp-os-yaml/csp-payment-settlement-service` and `csp-compensation-service` (device loss money).

Also touch: `integration-gateway-service` (warehouse callbacks), `wiom-router` (old router records).

## 5. Service ticket (complaint to fix)

Order: a ticket in `ticket-service-java` (or older `tickets-service-net`, which still takes Kapture tickets moved to the partner), or one raised by `booking-service-java` or `customer-java` -> `csp-os-yaml/csp-support-resolution-service` -> `csp-os-yaml/csp-tas-service` (restore task) -> `csp-os-yaml/csp-notification-service` -> `csp-quality-service` (complaint counts toward CSP quality) -> `csp-asset-custody-service` (if a swap is needed). Fix check (STV) goes back to `ticket-service-java` and on to `customer-java`.

Also touch: `router-outage-detection` (internet-down gate), `ivr-service`, `message-orchestrator-service`.

## 6. How the two sides connect

- CSP side talks by events through `csp-routing-registry-service`. Customer side talks by RabbitMQ (plus Azure Service Bus and AWS SQS). The two are not linked.
- The bridge between them is plain HTTP: `customer-java` and `booking-service-java` call CSP services directly, and `csp-bridge-service` carries a few messages across.
- So a feature that spans both sides needs at least one repo from each side.
- Partner apps go through `csp-os-yaml/csp-gateway-service`. Staff tools go through `internal-user-service`. The customer app goes through `customer-gateway-service` and also calls many services directly.
