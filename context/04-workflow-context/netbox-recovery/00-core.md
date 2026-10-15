# Netbox Recovery · Core

**Status:** DRAFT · **As of:** 2026-10-14 · Read with `../USING-WORKFLOW-CONTEXT.md`.

## 1. Purpose and outcomes

Netbox Recovery brings a Wiom-owned Netbox back from a home whose connection is ending, pays or charges the CSP,
and refunds the customer security deposit by UPI ID. Two pickup systems run side by side, and nothing
reconciles them: the CSP-platform chain (Connection Lifecycle OS → Asset Custody OS → a TAS pickup task) and a
legacy pickup record, which drives what the customer sees and whose close as picked releases the refund. The one
link in code, TAS's customer-addressed recovery event to the customer backend's picked route, which also releases
the refund, has unknown wiring.

**Working looks like:** the customer asks once (or lapses), hands over or self-drops the Netbox, and gets the
customer security deposit back less the charges shown; a customer who recharges or cancels keeps service. The CSP gets one pickup
task for a Netbox really at that home, earns for bringing it back, and pays only for losses it controls. Every
record ends in agreement.

**Failing looks like:** a Netbox sits at a home or in CSP stock with no clock running; the customer loses the
refund, untold; the CSP pays for a Wiom-side delay or earns for someone else's return; the records disagree.

## 2. Actors

What each actor can do, when, and what they are told: [01-actions.md](01-actions.md).

| Actor | Interfaces | What they gain or lose |
|---|---|---|
| [Customer](01-actions.md#customer) | Customer app (Manage page, return page, UPI ID page, chat); messages | Gets the customer security deposit back less a pickup charge (none on self-drop) and any late fee; loses the refund by recharging first |
| [CSP owner](01-actions.md#csp-owner) | CSP app (pickup list and detail, Connections list, scan, Netbox tab, wallet); calls | + recovery payout; − ₹200 from its Security Deposit, or an age-band loss price; carry fee on held stock; Netbox ordering room |
| [Admin](01-actions.md#admin) (Manager, Manager Plus) | CSP app | None of its own: acts for the owner's money |
| [Technician](01-actions.md#technician) | Technician App | Nothing; no money record names a member |
| [Wiom Ops user](01-actions.md#wiom-ops-user) | Wiom Hub (Netbox Pickup Tickets list and photo review, the older Pickup Tickets screen, Asset Ledger, Blocked pickup correction) | — |
| [Wiom CX team](01-actions.md#wiom-cx-team) | Kapture | — |
| [Wiom Hub user with customer permissions](01-actions.md) (team UNKNOWN) | Wiom Hub customer detail | — |
| [Wiom Finance team](01-actions.md#wiom-finance-team) | No tool | — |
| [Collector and warehouse](01-actions.md#collector-and-warehouse) | Inventory system | — |

## 3. Systems and interfaces

```mermaid
flowchart LR
  CUST([Customer]) --> CAPP[Customer app]
  CSP([CSP or Admin]) --> CSPAPP[CSP app]
  TECH([Technician]) --> TAPP[Technician App]
  OPS([Wiom Ops user]) --> HUB[Wiom Hub]
  CX([Wiom CX team]) --> KAP[Kapture]
  WH([Warehouse]) --> INV[Inventory system]

  CAPP -- "return request, UPI ID, self-drop choice" --> CPS[Customer profile service]
  CAPP -- "cancel, recharge" --> CB[Customer backend]
  CPS -- "raise the pickup, schedule step-ups" --> CB
  CB -- "customer deactivation request" --> CL[Connection Lifecycle OS]
  CB -- "legacy pickup record" --> LEG[Legacy tickets service]
  CB -- "build, close, release the order" --> CPS
  CB -- "payment confirmed" --> BR[bridge service]
  BR -- "recharge paid" --> CRV[Customer Recharge Validator]
  CRV -- "recharge confirmed" --> CAEO[Customer Access Entitlement OS]
  CAEO -- "rescue intent" --> CL
  CL -- "ISP renewal window" --> RV[Renewal Validator]
  CL -- "rescued" --> CCO[Capacity Coverage OS]
  CL -- "deactivation started, rescued, deactivated" --> CAEO
  CL -- "deactivation started, rescued" --> ACO[Asset Custody OS]
  ACO -- "Netbox entered recovery, rescued" --> TAS[TAS]
  CSPAPP --> GW[CSP gateway]
  TAPP --> GW
  HUB -- "photo verdict" --> GW
  HUB -- "Blocked pickup, mark lost" --> ACO
  HUB -- "legacy photo verdict" --> SLOT[Slot service]
  SLOT -- "verdict" --> LTS[Legacy task service]
  LTS -. "recovered, UNKNOWN" .-> LEG
  HUB -- "late-fee waiver, reminder to add a UPI ID" --> CPS
  HUB -- "customer exit approval" --> CB
  CB -- "free the Netbox" --> REM[Netbox remote service]
  HUB -- "Netbox swap" --> INV
  INV -- "change the Netbox" --> REM
  GW -- "acknowledge, name, scan, photos, report unable, verdict" --> TAS
  GW -- "custody scan, accept return, return request, mark as lost" --> ACO
  GW -- "masked call" --> IVR[IVR]
  TAS -- "photos" --> VER[Photo verifier]
  TAS -- "recovery confirmed, task cancelled" --> ACO
  ACO -- "recovery confirmed, Netbox lost" --> COMP[Compensation OS]
  COMP -- "payout credit, loss due" --> PSO[Payment Settlement OS]
  ACO -- "loss reversal, custody reconfirmed, liability settled" --> PSO
  PSO -- "exit completed" --> ACO
  INV -- "warehouse return" --> BR
  BR -- "confirm return" --> ACO
  ACO -- "Netbox returned, custody reconfirmed" --> CL
  KAP -- "close as picked" --> LEG
  LEG -- "pickup record closed" --> CB
  TAS -. "customer-addressed recovery event, routing UNKNOWN" .-> CB
  CPS -- "Unified Payments Interface payout" --> PAY[Payments service]
  PAY -- "payout result" --> CB
  CPS -- "refund messages" --> MSG[Message orchestrator]
  CB -- "cancel messages" --> MSG
  EXIT[Exit OS] -- "CSP-wide deactivation" --> CL
  EXIT -- "offboarding stage" --> ACO
  EXIT -- "offboarding stage" --> PSO
  COMP -- "payout push" --> NOTIF[CSP notification service]
  ACO -- "reversal push" --> NOTIF
  PSO -- "deduction and top-up pushes" --> NOTIF
  TAS -- "new pickup and naming pushes" --> NOTIF
  GW -- "home-screen banners" --> UAF[Unified Attention Framework]
  UAF -- "reads the home feed" --> GW
```

## 4. Journey

```mermaid
flowchart TD
  START([Return request, the day-15 lapse check or CSP exit]) --> J1[1 Pickup raised]
  J1 -->|no deployed Netbox| NOTASK([No pickup task])
  J1 --> J2[2 Pickup assignment]
  J2 --> J3[3 Visit and scan]
  J3 -->|scan matches| J8[8 Netbox back to Wiom]
  J3 -->|photos| J4[4 Photo review]
  J4 -->|rejected, tries left| J3
  J4 -->|Wiom Ops approves| J8
  J4 -->|final rejection, then report unable or a Technician scan only| J3
  J2 -->|custody scan or warehouse return| J8
  J3 -->|custody scan, warehouse return, accepted drop-off| J8
  J2 -->|report unable| LOST([Netbox lost])
  J3 -->|report unable| LOST
  J2 -->|timed loss| LOST
  J8 -->|hand-back window passes| LOST
  J2 -.->|recharge, cancel or bind| J5[5 Pickup called off]
  J3 -.->|recharge, cancel or bind| J5
  J4 -.->|recharge, cancel or bind| J5
  J1 -.->|new start for the same Netbox, a supersede| J5
  LOST -.->|rescue or bind| J5
  LOST -.->|Blocked pickup correction| J2
  J5 --> CANCEL([Task cancelled])
  LOST --> J6[6 CSP payout and charges]
  J8 -->|recovery payout| J6
  J5 -->|loss reversal| J6
  J8 --> RET([Returned to warehouse, connection closed])
  J8 -->|exit completes| WOFF([Written off])
  J1 -->|customer security deposit order| J7[7 Deposit refund]
  LEGCLOSE([Legacy record closed as picked]) --> J7
  J8 -.->|TAS completion event to the picked route, routing UNKNOWN| J7
  J5 -->|recharge or cancel closes the order| UNPAID([Order closed, unpaid])
  LEGRET([Legacy record closed as retained]) -.->|releases nothing| J7
  J7 --> PAID([Refund paid])
  J7 --> PFAIL([Payout failed, no retry])
  J7 --> NOUPI([Waiting for a UPI ID])
```

Steps 6 and 7 never link through money, and their one completion link has unknown wiring: what that lets happen
is in [step 7](steps/07-customer-refund.md).

## 5. Problem router

| If the problem is about… | Actor section | Lifecycle | Read steps |
|---|---|---|---|
| The scan "worked" and showed ₹50, but the wallet disagrees | [CSP owner](01-actions.md#csp-owner) | Pickup task, Netbox custody | 3, 6 |
| A pickup vanished from the CSP's list with no reason, or a closing connection's pickup button finds no pickup | [CSP owner](01-actions.md#csp-owner) | Pickup task, Connection | 5, 2, 1 |
| Wiom Hub shows the photos approved, but the pickup is still open | [Wiom Ops user](01-actions.md#wiom-ops-user) | Photo check, Legacy photo check, Pickup task | 4, 7 |
| A pickup's history: who acknowledged, named, scanned, sent photos or approved; a recovery with no photo; auditing payouts | [Wiom Ops user](01-actions.md#wiom-ops-user) | Pickup task, Photo check | 3, 4, 2, 6 |
| An Admin can't assign, take back or close a delegated or overdue pickup | [Admin](01-actions.md#admin) | Pickup task, Pickup badge | 2, 3 |
| Photos sent and no verdict, or rejected twice, then silence | [Technician](01-actions.md#technician) | Pickup task, Photo check | 4, 3 |
| The customer recharged, yet the CSP was sent to collect | [Customer](01-actions.md#customer) | Connection, Customer access, Connection copy, Legacy pickup record | 5, 1 |
| A return request, but no CSP pickup appeared | [Customer](01-actions.md#customer) | Connection, Netbox custody | 1, 2 |
| The deposit refund never came or nobody knows when; a refund paid twice or to someone else's UPI ID; an account removed after a collection; what the customer can see of their return and its history | [Customer](01-actions.md#customer) | Customer security deposit order, Legacy pickup record, Customer status, Pickup task | 7, 8, 3 |
| The refund amount, late fee or pickup charge looks wrong | [Wiom Hub user with customer permissions](01-actions.md) | Customer security deposit order | 7, 1 |
| The CSP was charged for a Netbox it returned, never held or couldn't reach, or full price because nobody came to collect | [CSP owner](01-actions.md#csp-owner) | Netbox custody, CSP due | 3, 6, 8 |
| A pickup open for weeks: when Wiom acts, what the deadline means | [Wiom Ops user](01-actions.md#wiom-ops-user) | Pickup task, Pickup badge | 2, 6 |
| No address on the pickup; reaching the customer; numbers exposed | [CSP owner](01-actions.md#csp-owner) | Pickup task | 2, 3 |
| One CSP or member acting on another's pickup, or paid for it | [CSP owner](01-actions.md#csp-owner) | Pickup task, Netbox custody | 3, 2, 6 |
| A CSP exits: its pickups, Netboxes and money | [CSP owner](01-actions.md#csp-owner) | CSP exit, Exit Netbox gate, Netbox custody | 8, 1, 6 |
| The scan keeps failing on the right Netbox, the camera won't open, or a Technician can't hand a pickup back | [Technician](01-actions.md#technician) | Pickup task | 3, 2 |
| The warehouse has the Netbox, but records show it out; a Netbox's history of holders, losses and returns | [Collector and warehouse](01-actions.md#collector-and-warehouse) | Netbox custody, Connection | 8, 6 |
| A carry fee on a recovered Netbox, or a recall | [CSP owner](01-actions.md#csp-owner) | Carry fee | 8 |
| Dues parked with nobody working them, or a CSP due's history | [Wiom Finance team](01-actions.md#wiom-finance-team) | CSP due | 6 |
| What a CSP, Admin or Technician can see of their own past pickups, payouts and deductions | [CSP owner](01-actions.md#csp-owner) | Pickup task, CSP due | 2, 6, 3 |

## 6. Entities and their states

States, transitions and measures: [02-lifecycles.md](02-lifecycles.md).

| Entity | Status fields (owning system) | Steps |
|---|---|---|
| Netbox | [Netbox custody](02-lifecycles.md#netbox) (Asset Custody OS) · Carry fee (Asset Custody OS) | 1 to 8 |
| Pickup task | [Pickup task](02-lifecycles.md#pickup-task) · Photo check · Pickup badge (TAS) | 2 to 5, 8 |
| Connection | [Connection](02-lifecycles.md#connection) (Connection Lifecycle OS) | 1, 5, 8 |
| Customer security deposit order | [Customer security deposit order](02-lifecycles.md#customer-security-deposit-order) (customer profile service) | 1, 5, 7 |
| Legacy pickup record | [Legacy pickup record](02-lifecycles.md#legacy-pickup-record) (legacy tickets service) · Legacy photo check (slot service) | 1, 4, 5, 7 |
| CSP due | [CSP due](02-lifecycles.md#csp-due) (Payment Settlement OS) | 5, 6 |
| CSP exit | [CSP exit](02-lifecycles.md#csp-exit) · Exit Netbox gate · Exit financial status (Exit OS) | 1, 6, 8 |
| Customer | [Customer status](02-lifecycles.md#customer) (customer backend) | 7 |
| Customer access record | [Customer access](02-lifecycles.md#customer-access-record) · Connection copy (Customer Access Entitlement OS) | 1, 5, 8 |

## 7. What drives behaviour

1. **One start writes four records, and nothing compares them.** The customer backend, customer profile service,
   Connection Lifecycle OS and Asset Custody OS each write their own, so a start can leave an order with no task
   or a task with no order. See [step 01](steps/01-pickup-raised.md).
2. **Every customer-side start is stored as a customer request**, so lapses stay rescuable with no time limit,
   and exit starts never are (ISS-NBREC-81). See [step 05](steps/05-pickup-called-off.md).
3. **Clocks sit behind scheduler flags.** TAS arms badge and photo-verdict timers only while its scheduler flag is
   on (off by code default). Asset Custody OS's per-Netbox loss timer and Payment Settlement OS's collection run
   sit behind the same kind of flag, on by code default, and each loss timer sweeps every Netbox past its loss
   deadline. At the pickup deadline nothing escalates or moves the pickup. See [step 02](steps/02-pickup-assignment.md).
4. **Recovering costs the CSP ordering room and carry fee;** waiting costs nothing unless the timed loss runs.
   Carry fee and its cap recall go by custody state, so they also hit a Netbox that a Wiom Hub swap moved into a
   home (ISS-SERVICE-65 (Critical, service-task-to-resolution)). See [step 08](steps/08-after-recovery.md).
5. **Completion rests on the caller's word.** TAS completes a pickup on any confirmation naming the right CSP,
   proof optional, before custody checks; permission checks don't run (ISS-NBREC-18, ISS-NBREC-19). See
   [step 03](steps/03-field-recovery.md).
6. **Only a Wiom Ops verdict completes a photo review;** a verifier approval leaves Pickup task: VERIFICATION_PENDING, and a
   final rejection hands the case to nobody. See [step 04](steps/04-photo-review.md).
7. **Report unable is an immediate ₹200 loss** for the recorded holder, whatever the reason, and that holder can
   be a different CSP from the one holding the task (ISS-NBREC-254); no Wiom team takes over. See [step 03](steps/03-field-recovery.md).
8. **Two loss prices, two reversal routes.** Path B is a flat ₹200 from the Security Deposit, all or nothing;
   Path A is an age-band price, wallet first. A warehouse return reverses nothing. See [step 06](steps/06-csp-money.md).
9. **Thin payout gates.** A warehouse return of a Netbox still in Netbox custody: CUSTOMER_RECOVERY_PENDING pays the holder, third-party
   returns included (ISS-NBREC-13), and
   the main route skips the payout cut-off (ISS-NBREC-47). See [step 06](steps/06-csp-money.md).
10. **The refund has two release doors.** A legacy close as picked releases it. So does the customer backend's
    picked route, built for TAS's completion event, which rests on the caller's word; whether the routing registry
    sends that event there is UNKNOWN (ISS-NBREC-27). A recharge closes the open order whatever its status; only a payout already
    in flight still lands. A refused payout request (above ₹500, say) rolls back and leaves the order looking
    unreleased, with no failure recorded. See [step 07](steps/07-customer-refund.md).
11. **Information gaps.** The customer is never told whether a CSP is coming, or why a refund stalled. The CSP is
    not told why a pickup started or ended, and is shown a fixed credit at success, whatever Compensation OS decides. A Technician is
    shown success on a failed scan, and has no way to give a pickup up. Nothing gives the Wiom Ops team a queue or an alert. [01-actions.md](01-actions.md) holds the
    detail.

## 8. Hand-offs with other workflows

booking-fee-to-address, address-to-install, recharge-to-isp-renewal and service-task-to-resolution have folders: their rows name the folder,
then the inventory slugs it covers here. The other workflows have no folder yet; their rows name inventory slugs.

| Direction | Other workflow | What crosses | Record and owner | Step |
|---|---|---|---|---|
| In | CSP reassignment (no slug) | Nothing today. Connection Lifecycle OS moves a connection to another CSP only while ACTIVE or PAUSED, and no code sends the reassignment or reallocation event. Asset Custody OS ignores a connection's CSP change and cannot reassign a Netbox in CUSTOMER_RECOVERY_PENDING. So a reassignment neither strands a pickup nor moves the recorded holder | Connection (Connection Lifecycle OS); custody | 1 |
| In | recharge-to-isp-renewal (`renewal-recharge-habit`) | The day-15 lapse check starts a pickup and an order; a recharge rescues. Every plan the customer backend creates (recharge, autopay, first plan, reward plan) closes the open deposit order, and a recharge closes that NAS ID's legacy pickup record as retained. A bulk outage-compensation plan that staff give without payment does the same and runs the same rescue | Plan (customer backend); connection; customer access record; Customer security deposit order (customer profile service); legacy pickup record (legacy tickets service) | 1, 5, 7 |
| Out | recharge-to-isp-renewal (ISP renewal) | A rescue that lands PAUSED opens ISP renewal work. A pickup start closes no open ISP renewal work: the CSP can still be asked to renew the ISP plan of a connection whose Netbox it is collecting | Customer access record; supply obligation (Customer Access Entitlement OS); ISP renewal task (TAS) | 1, 5 |
| In | booking-fee-to-address (`customer-acquisition-booking`) | A booking cancel after a CSP accepted ends a never-installed connection, which then looks like a closing with no Netbox to recover | Connection (Connection Lifecycle OS) | 1 |
| In | address-to-install (`install-task-lifecycle`) | Install tries exhausted and a CSP-wide deactivation end never-installed connections the same way; a new install's bind cancels a pickup | Connection; install task (TAS); custody | 1, 5 |
| In | address-to-install (`install-security-fee-payment`) | The customer security deposit amount, copied to the customer record at install, that step 7 refunds | Customer record (customer backend) | 7 |
| In | `csp-exit-journey`, `platform-initiated-exit` | Pickups started by an integrity exit (or by the reallocation timeout, which Exit OS arms only when an environment sets it: empty `code default`); a voluntary or system-viability exit starts none on the main path; offboarding hand-back; write-off at exit end | Exit case (Exit OS); custody | 1, 8 |
| Shared | service-task-to-resolution (`netbox-swap`) | A committed swap sends the old Netbox to hand-back with a fresh hand-back clock, so the hand-back sweep's Path A loss and the write-off reach the CSP; that commit decides which Netbox a later pickup names. A deactivation start fails a live swap first. Wiom Hub's change-device action (through the inventory system) swaps the Netbox at the home without telling custody, so a later pickup names the removed one (ISS-SERVICE-65 (Critical, service-task-to-resolution)) | Custody (Asset Custody OS) | 1, 3, 8 |
| Out | service-task-to-resolution (`restore-flow`) | A warehouse return ends the connection, and *connection deactivated* makes every open service task on it unresolvable, each a long-open breach against the CSP (ISS-SERVICE-66 (Critical), service-task-to-resolution) | Connection (Connection Lifecycle OS); service task (Support Resolution OS) | 8 |
| Out | `shifting-flow` | The same connection: an open shifting request survives a pickup start and ends only on *connection deactivated* | Connection; shifting service task (Support Resolution OS) | 1, 8 |
| Shared | Wiom Net (no slug; Wiomnet core) | Each Netbox also sells Wiom Net. A monthly recharge schedules a coupon for the home customer worth half the month's Wiom Net sales on their Netbox above a discount (₹150 code default), paid only while the home plan is active. A customer who keeps a Netbox without a plan earns nothing from it; a recovered Netbox stops selling | Coupon (customer backend) | 1, 7 |
| Shared | `task-delegation`, `threshold-attention-ladder` | Naming a member; badges, and the Unified Attention Framework's home-screen banners that count pickups by them | Pickup task (TAS); banners (Unified Attention Framework) | 2 |
| Shared | `device-pickup-return`; `technician-job-execution` (pickup part; its install part is in address-to-install, its service part in service-task-to-resolution) | The CSP app's older pickup flow; the Technician App | Pickup task (TAS) | 3, 4 |
| Shared | `device-loss-liability`, `carry-fee-accrual` | Loss price, payout, reversals; carry fee on held stock | Entitlement (Compensation OS); dues; custody | 6, 8 |
| Out | `netbox-warehouse-return`, `netbox-stock-order` | Hand-back and the warehouse return; free stock and ordering room | Custody; inventory system | 2, 8 |
| Out | `reconciliation-settlement`, `exit-settlement`, `csp-wallet-withdrawal`, `sd-top-up` | Due collection; deposit release at exit; wallet credits; top-ups | CSP due; wallet; Security Deposit | 6 |

## 9. Unknowns, and where reality may differ

Two pickup systems run side by side: the legacy record's own task chain (the legacy task service, with its own photo
review in the slot service), whose live state is UNKNOWN, and
an inventory ledger that keeps its own Netbox status beside custody.

| Unknown | What it would change | Who or what settles it |
|---|---|---|
| Do late-fee step-ups land? (ISS-NBREC-252) | What lapse customers lose | Scheduler logs |
| Does the routing registry send TAS's customer-addressed recovery event to the customer backend's picked route? No subscription to it is in the code read | Whether a recovery only the CSP platform records refunds the customer, and removes and archives the account on an unchecked confirmation (ISS-NBREC-27 (Critical)), or never refunds | The registry's list of routes for the event |
| Is the legacy task service live, does anything still send legacy photo attempts, and does an approval on Wiom Hub's older Pickup Tickets screen lead to a close with resolution picked? | Whether a second Hub approval can release a refund and remove an account while custody reads CUSTOMER_RECOVERY_PENDING | Legacy task service code and logs; slot service records |
| Who collects returns, and which return type the warehouse logs | Delay charged to CSPs; third-party payouts | Warehouse data |
| Does a return request cut access before plan end? | What a return costs the customer | Session data |
