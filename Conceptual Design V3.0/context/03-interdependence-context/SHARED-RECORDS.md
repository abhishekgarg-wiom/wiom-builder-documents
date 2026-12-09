# Shared records and owners

Ownership below follows [System Terminology §2](../00-global-context/Wiom-System-Terminology.md#2-ownership-map); implementation interactions come from the hand-off sources in [HANDOFFS](HANDOFFS.md) and the linked lifecycles below. This is not a field-level read/write or locking contract. Multiple workflows describing a record do not mean each can write it directly. Exact code states remain in their source lifecycles.

| Record/concept | Owning system or distinct representations | Workflows / edges to inspect | Required distinction |
|---|---|---|---|
| Booking, date, payment/refund status | Booking service; slot crosses booking service and TAS | Booking, install, recharge: H01–H03 | Booking fee, customer security deposit and first-plan payment can take different refund paths; never collapse them |
| Connection and CSP reassignment | Connection Lifecycle OS; allocation is owned by Demand Allocation OS | All five: H01, H03–H09 | Task completion, connection state and access are not one state; OS allocation rules do not prove implemented reassignment delivery |
| Allocation, zone/capacity and install task | Demand Allocation OS; Capacity Coverage OS; TAS respectively | Booking and install: H01/H03/H06 | Ranked CSP input, allocation decision, technician assignment and slot are separate concepts |
| Plan/recharge, customer access and supply obligation | Customer backend/CRV; Customer Access Entitlement OS | Install, recharge, service, recovery: H03/H07/H08 | A paid/created plan need not mean enabled access or completed ISP renewal |
| Netbox custody, device swap and hand-back | Asset Custody OS; inventory system has separate device/audit records in the documented Wiom Hub path | Install, service, recovery: H06/H09 | Physical device at home, inventory binding and custody may disagree; no automatic reconciliation is established |
| Customer security deposit order and refund | Customer profile service owns the deposit; amount is also copied to customer record; legacy pickup/payment paths participate | Install, recharge, recovery: H06/H07 | Closing an order, closing a pickup and paying a refund are distinct events; customer money is not CSP Security Deposit |
| Pickup task and legacy pickup record | TAS versus legacy tickets service | Recovery, recharge, service: H07/H09 | Two representations; linking/wiring is not proven by this map |
| Service task, restore task and legacy service record | Support Resolution OS, TAS and legacy tickets service respectively | Service, recharge, recovery: H04/H08/H09 | Three records; source says no reconciliation. Assignment, resolution, customer notification and reopen need separate checks |
| ISP renewal window, task, proof and payout | Renewal Validator; TAS; recharge automation; Compensation OS; wallet in Payment Settlement OS | Install and recharge, affected by service/recovery: H03/H07/H08 | Renewal work, proof acceptance, payout entitlement and wallet credit are not interchangeable |
| Quality and monetary consequences | Quality OS owns scoring/verdict; Compensation OS owns CSP entitlement; Payment Settlement OS owns wallet/dues | Service outcomes, install outcomes and recovery losses; external endpoints in GAPS | Source-documented signals do not prove live flags, cycle timing or settlement execution |
| Attention across task families | UAF owns attention; TAS has task/badge state; banner service is separately named in terminology | Install, restore, pickup and ISP renewal | Assess competing tasks/actions and suppression; do not invent a single reconciled inbox |

## Source lifecycles

- [Booking](../04-workflow-context/booking-fee-to-address/02-lifecycles.md)
- [Install](../04-workflow-context/address-to-install/02-lifecycles.md)
- [Recharge/ISP renewal](../04-workflow-context/recharge-to-isp-renewal/02-lifecycles.md)
- [Service](../04-workflow-context/service-task-to-resolution/02-lifecycles.md)
- [Recovery](../04-workflow-context/netbox-recovery/02-lifecycles.md)

## Governing specifications

Use the terminology ownership map and [context index](../context-index.md) to select the relevant spec, including [Demand Allocation](../02-os-context/01-csp-os/Demand_Allocation_OS_v2.md), [Connection Lifecycle](../02-os-context/01-csp-os/Connection_Lifecycle_OS_v2.md), [Asset Custody](../02-os-context/01-csp-os/Asset_Custody_OS_v2.md), [Customer Access Entitlement](../02-os-context/01-csp-os/Customer_Access_Entitlement_OS_v2.md) and [Support Resolution](../02-os-context/01-csp-os/Support_Resolution_OS_v2.md). This map routes to these rules; it does not restate or amend them. Inline pending amendments and human-review markers stay unresolved.

Customer-side OSs are governance specifications with the WIP status declared by the index. Do not infer a deployed event bridge from a customer-side OS name to one of the implementation records above. CSP-side Quality OS and customer Service Quality Driver are distinct owners.
