# Netbox Recovery (NBREC) — Workflow Context

> **STALE (2026-10-15).** This is an older derived copy. The current folder is `context/04-workflow-context/netbox-recovery/` (revised and passed its test on 2026-10-15). Don't rely on this copy; regenerate it from the folder.


| | |
|---|---|
| **Status** | DRAFT, for human review. Not LOCKED. |
| **As of** | 2026-09-28 |
| **Scope** | Retrieving a Wiom Netbox from a customer after their connection ends: how the recovery starts, the CSP pickup task, Netbox custody, CSP payout and penalty, and the customer security deposit refund. It also covers the legacy pickup system that still runs alongside the new flow. |
| **Code read at** | csp-os-yaml `main@f53871cbe` (Connection Lifecycle, Asset Custody, TAS, Compensation, Payment Settlement, Exit, gateway, notification and bridge services) · CustomerApp-KOTLIN `main@6dcc4d5a` · CSP app (wiom-csp-app) `development@3c405b97` · customer-java `@ab45128` · customer-profile-service `@a4643b8` · polygon `origin/main@68e848c` · tickets-service-net `origin/main@abd0037` · message-orchestrator-service `@630c1ca`. The following were also read, but their SHAs were not recorded in the findings: booking-service-java, payments-service, inventory-service, partner-slot, ivr-service, wiom-hub, and the Technician's app (repo `Technician-App`). |
| **Not readable** | ticket-service-java, the legacy task service, csp-attention-framework-service, and the installation (.NET) service. Values held in AWS Parameter Store or Secrets Manager (prod SSM) could not be read either. |

## How to use this file

- **What it is.** This file describes what is **implemented in code today**. It does not describe what the specs say. Where a spec and the code differ, the spec's version is labelled **SPEC-ONLY**. Where the code does not settle a fact, the file says **UNKNOWN** and adds an item to §17.
- **Deployed values are mostly unknown.** Most timers and amounts are read from environment variables or Parameter Store at runtime, so the numbers in this file are **code defaults**. Treat every default as unconfirmed until §17 is answered. Anything below marked "(prod yml)" was read from a production config file inside the repo.
- **Two flags may disable the timers in production.** The in-repo prod config turns off the AWS scheduler in both TAS and Asset Custody (§9.6). If that holds in production, the URGENT, OVERDUE and verification-timeout timers never fire, and neither does the 30-day "not recovered, mark LOST" timer. Check this before reasoning about any time-based behaviour. Note that the 30-day "timer" is really a trigger for a global sweep (§4.1).
- **Two pickup systems run side by side.** One is the new CSP-platform flow, NBREC: Connection Lifecycle, then Asset Custody, then a TAS pickup task. The other is a legacy pickup record in the ticket service, with its own task and verification chain. The customer's view is driven by the legacy record, and the CSP's view by NBREC (§14). A change to one does not propagate to the other.
- **The words used here.** Vocabulary follows *Wiom Operational Terminology* and *Wiom System Terminology*. Identifiers (events, enums, parameters, API fields, UI copy) are quoted verbatim, even when they contain retired words such as "ticket", "router" or "partner". Two different deposits appear in this workflow:
  - **customer SD** is the customer security deposit, owned by the customer profile service;
  - **CSP Security Deposit** is the CSP's own deposit, owned by Payment Settlement OS.

  Never merge the two.
- **Framing principles.** Designs that change this workflow are governed by the CSP OS principles and the Customer OS principles. The most relevant here are "Risk follows control" (P4, CSP side) and "Value is never silently absorbed" (P7, customer side). Several gaps in §15 are exactly those failure modes.
- **Where the evidence is.** File-level evidence for every section is in Appendix A.

---

## 1. Summary

When a customer's connection ends, the Wiom-owned Netbox at their home has to come back. A recovery starts in one of four ways:
- the customer asks to return the Netbox in the customer app;
- customer-java's **R15** timer fires 15 days after plan expiry and the customer has not recharged;
- a legacy "pickup Netbox" ticket-created event arrives;
- a CSP exits, and Exit OS deactivates all of that CSP's connections.

Every customer-side route runs through one customer-java routine. That routine does three things: it raises a legacy `ROUTER_PICKUP` record, optionally creates a **customer SD refund order**, and asks **Connection Lifecycle OS** to move the connection to `PENDING_DEACTIVATION`.

**Asset Custody OS** then moves the Netbox from `DEPLOYED` to `CUSTOMER_RECOVERY_PENDING` and stamps a flat "₹200 CSP Security Deposit deduction if not recovered" display value on it. It also arms a 30-day timer. **TAS** creates a `NETBOX_PICKUP` pickup task for the CSP that serves the connection, with a 7-day display deadline.

**How the CSP completes the pickup.** In the CSP app, the CSP starts the pickup, which also acknowledges it. They then either scan the Netbox or photograph it:
- An OCR or barcode scan match completes the task at once.
- Photos go to an external verifier. Only a manual approval by the Wiom Ops team in Wiom Hub completes a photo-path task; an automated approval does not.

**What each outcome means for the CSP.**
- **Recovered.** The Netbox moves to `IDLE` in the CSP's own stock, and Compensation credits a flat **₹50** (default) to the CSP wallet.
- **CSP reports it cannot recover, or 30 days pass.** The Netbox is marked `LOST`, and a flat **₹200** (default) is deducted from the CSP Security Deposit on the next settlement cadence date. The deduction is reversible if the Netbox turns up later.
- **Customer recharges or cancels the return during the window.** The Netbox goes back to `DEPLOYED` and the task is cancelled.

**What happens to the connection.** After a successful recovery, nothing in the CSP platform moves the connection on from `PENDING_DEACTIVATION` (§4.3).

**The customer SD refund** is computed as deposit − pickup charge (not charged for self-drop) − late fee. It is paid by UPI through Razorpay, with a hard ₹500 cap per payout. It is triggered by a "Netbox picked" signal. The legacy pickup-record path is the only confirmed source of that signal. The route from NBREC completion to the refund exists in code, but no caller for it was found (§14.3).

### 1.1 End-to-end flow

```mermaid
flowchart TD
  C1["Customer app: Return net-box<br/>self-drop or home pickup + verified UPI"] --> CPS["Customer profile service<br/>customer SD order CREATED"]
  CPS --> SINK["customer-java pickup routine"]
  R15["customer-java R15 timer<br/>plan end + 15 days, not PAID"] --> SINK
  R15 -. "creates SD order" .-> CPS
  TKE["ticket.created.pickup-netbox event"] --> SINK
  SINK --> LEG["Legacy ticket service<br/>ROUTER_PICKUP record"]
  SINK --> CL["Connection Lifecycle OS<br/>ACTIVE or PAUSED to PENDING_DEACTIVATION"]
  EXIT["Exit OS SYSTEM_DEACTIVATION<br/>all connections of an exiting CSP"] --> CL
  CL -- "CL_DEACTIVATION_INITIATED" --> AC["Asset Custody OS<br/>DEPLOYED to CUSTOMER_RECOVERY_PENDING<br/>Rs 200 display stamped, 30-day timer"]
  BP["Wiom Ops team: Blocked pickup<br/>Netbox LOST or WRITTEN_OFF"] --> AC
  AC -- "DEVICE_ENTERED_CUSTOMER_RECOVERY" --> TAS["TAS pickup task<br/>PENDING_PICKUP, deadline +7 days"]
  TAS --> APP["CSP app or Technician's app<br/>assign, start, scan or photograph"]
  APP -- "scan match" --> DONE["Task COMPLETED, CSP_PICKUP"]
  APP -- "photos" --> VER["External verifier / Wiom Ops in Hub"]
  VER -- "Ops approve" --> DONE
  VER -- "reject, attempts left" --> APP
  APP -- "report unable" --> LOST["Netbox LOST<br/>NOT_RECOVERED_FROM_CUSTOMER"]
  AC -- "30 days elapsed" --> LOST
  DONE -- "ES_NBREC_DEVICE_RECOVERY_CONFIRMED" --> IDLE["Netbox IDLE in CSP stock"]
  IDLE -- "DEVICE_RECOVERY_CONFIRMED" --> COMP["Compensation: +Rs 50"]
  COMP --> WAL["Payment Settlement: wallet credit"]
  LOST --> LIAB["Compensation: Rs 200 liability"]
  LIAB --> SDD["Payment Settlement: CSP Security Deposit<br/>deduction on cadence date"]
  IDLE --> WH["Redeploy or return to warehouse<br/>carry fee accrues while idle"]
  LEG -- "closed ROUTER_PICKED" --> RES["customer-java: Netbox freed, customer REMOVED"]
  RES --> REF["Customer profile service resolve<br/>UPI payout, max Rs 500"]
  DONE -. "ProcessRouterPicked, caller UNKNOWN" .-> RES
  RCH["Customer recharge or cancel"] -. "rescue" .-> AC
```

### 1.2 State diagrams

Netbox custody on the recovery leg (Asset Custody OS):

```mermaid
stateDiagram-v2
  [*] --> DEPLOYED
  DEPLOYED --> CUSTOMER_RECOVERY_PENDING: CL_DEACTIVATION_INITIATED
  LOST --> CUSTOMER_RECOVERY_PENDING: Blocked pickup (written directly, reported as to DEPLOYED)
  WRITTEN_OFF --> CUSTOMER_RECOVERY_PENDING: Blocked pickup (written directly, reported as to DEPLOYED)
  CUSTOMER_RECOVERY_PENDING --> IDLE: recovery confirmed or CSP custody scan
  CUSTOMER_RECOVERY_PENDING --> RETURNED: warehouse return
  CUSTOMER_RECOVERY_PENDING --> DEPLOYED: rescue or recharge
  CUSTOMER_RECOVERY_PENDING --> LOST: 30-day timeout, report unable, CSP loss declaration
  CUSTOMER_RECOVERY_PENDING --> RETRIEVAL_PENDING: accept-customer-return via IDLE
  IDLE --> DEPLOYED: redeploy
  IDLE --> RETRIEVAL_PENDING: CSP return or carry-fee cap recall
  RETRIEVAL_PENDING --> RETURNED: warehouse handover
  RETRIEVAL_PENDING --> LOST: retrieval window elapsed
  RETRIEVAL_PENDING --> DAMAGED: damage
  LOST --> DEPLOYED: recharge, rescue or reinstall
  LOST --> IDLE: CSP scan or self-revert
  LOST --> RETURNED: warehouse return
  RETURNED --> [*]
  DAMAGED --> [*]
```

The two Blocked-pickup edges are not state-machine edges. Blocked-pickup confirm checks two legal hops (LOST or WRITTEN_OFF to DEPLOYED, then DEPLOYED to CUSTOMER_RECOVERY_PENDING) but saves only CUSTOMER_RECOVERY_PENDING. The custody-change event and audit row it emits say the Netbox moved from LOST or WRITTEN_OFF **to DEPLOYED**, with trigger `BLOCKED_PICKUP_RECOVERY_CONFIRMED`. Downstream consumers therefore never see a move into CUSTOMER_RECOVERY_PENDING.

The pickup task (TAS):

```mermaid
stateDiagram-v2
  [*] --> PENDING_PICKUP: DEVICE_ENTERED_CUSTOMER_RECOVERY
  PENDING_PICKUP --> IN_PROGRESS: acknowledge
  IN_PROGRESS --> VERIFICATION_PENDING: submit photos, via transient PROOF_SUBMITTED
  VERIFICATION_PENDING --> IN_PROGRESS: rejected or verification timeout
  PENDING_PICKUP --> COMPLETED: recovery confirmed
  IN_PROGRESS --> COMPLETED: recovery confirmed
  VERIFICATION_PENDING --> COMPLETED: recovery confirmed or Ops approve
  PENDING_PICKUP --> CANCELLED: report unable, rescued, superseded
  IN_PROGRESS --> CANCELLED: report unable, rescued, superseded
  VERIFICATION_PENDING --> CANCELLED: rescued, superseded
  PENDING_PICKUP --> FAILED: Netbox declared LOST
  IN_PROGRESS --> FAILED: Netbox declared LOST
  VERIFICATION_PENDING --> FAILED: Netbox declared LOST
  COMPLETED --> [*]
  CANCELLED --> [*]
  FAILED --> [*]
```

---

## 2. Actors and surfaces

| Actor | Surface | What they do in this workflow |
|---|---|---|
| **Customer** | Customer app (Manage screen, chat CTAs, deeplinks) | Asks to return the Netbox and chooses **self-drop** or home pickup. Enters and verifies a UPI ID. Can cancel the return. Receives workflow messages. Has no reason picker. |
| **CSP** (owner) | CSP app: Home feed pickup group card, pickup detail screen, "NetBox" tab | Receives the pickup task. Assigns it to self or to a Technician. Starts the pickup, which also acknowledges it. Scans or photographs the Netbox. Can use "wiom को वापस भेजें" (return to Wiom), which is report-unable. Calls the customer through masked calling. Can accept a walk-in return, scan to confirm custody, declare a loss, or return the Netbox to the warehouse. |
| **Admin** (roles `MANAGER`, `MANAGER_PLUS`) | CSP app | Receives the pickup-created, loss-deduction and Netbox-found pushes. `MANAGER` does **not** receive several pushes that go only to `OWNER` and `MANAGER_PLUS`: the ₹50 payout push, the Path A wallet-deduction push, the CSP Security Deposit top-up pushes and the carry-fee push (§12.1). The allowed-actions list that TAS returns on task cards marks every action with permission `"ANY"`. The command endpoints themselves are guarded by specific Permit.io actions on resource `NBREC_COMMAND` (§9.5); which roles hold them is UNKNOWN. |
| **Technician** | The Technician's app (repo `Technician-App`) | Sees `NETBOX_PICKUP` tasks. Has an explicit "पिकअप शुरू करें" (Start pickup) button, which acknowledges the task. Photographs or scans, reports unable, and sees a reward dialog. There is no member-level check: any caller from the same CSP can act on any of that CSP's tasks. |
| **Wiom Ops team** | Wiom Hub: "Netbox Pickup Tickets" (NBREC), "Pickup Tickets" (legacy), Asset Ledger | Approves or rejects photo proof, and an approval completes the task. Raises a "Blocked pickup" for a Netbox stuck in LOST or WRITTEN_OFF. Marks CSP-held Netboxes lost. Which custody states allow this is set in Parameter Store and is UNKNOWN for prod; QA allows IDLE, CUSTODIED and RETRIEVAL_PENDING, which excludes `CUSTOMER_RECOVERY_PENDING`. |
| **Wiom Hub user with customer-module permissions** (which team holds these is not established) | Customer detail → "Net Box Return Requests" tab | Views the customer SD amounts, **waives the late fee**, and sends a UPI reminder. There is no button to raise a pickup, retry a payout, edit the UPI ID, or close the order. |
| **External photo verifier** | HTTP provider called by TAS | Returns APPROVED or REJECTED. An APPROVED verdict is advisory only. Who operates it, and whether it is live in prod, is UNKNOWN. |
| **Warehouse / 3PL** (Pyrops → inventory-service → bridge) | Warehouse systems | Records a physical return ("Return By Partner" or "Return By RA"). Asset Custody accepts every return, whatever custody state the Netbox is in. |
| **Systems** | — | customer-java (the R-timeline, the pickup routine, customer state); customer profile service (customer SD order); Connection Lifecycle OS; Exit OS; Asset Custody OS; TAS (the `netbox_recovery` module, self-named `es-netbox-recovery-service`); Compensation OS; Payment Settlement OS; csp-gateway (BFF); csp-notification-service (CleverTap); message orchestrator (customer workflows); payments-service (UPI verify and payout); polygon service (customer SD config); legacy ticket service, task service and partner-slot. |

---

## 3. Triggers

### 3.1 Summary

| # | Trigger | Initiator | Creates customer SD order? | Reaches CSP pickup task? | Status |
|---|---|---|---|---|---|
| T-A | Customer "Return net-box" (UPI flow) | Customer | Yes, in customer profile service, **before** the pickup is created | Yes, if the Connection Lifecycle connection is ACTIVE or PAUSED and the Netbox custody is DEPLOYED and linked | LIVE |
| T-B | customer-java `CUSTOMER_TIMELINE_R15` | System (plan end + 15 days) | Yes (`createSecurityOrder=true`), if `sdAmount != 0` or the customer is migrated | Same conditions as T-A | LIVE. The only automatic lapse trigger that runs. |
| T-C | RabbitMQ `ticket.created.pickup-netbox` (`ticketType=ROUTER_PICKUP`) | Legacy ticket-service-java (producer UNKNOWN) | No | Same conditions as T-A | LIVE consumer. Producer UNKNOWN. |
| T-D | `POST /SecurityDeposit/CreateRouterPickupTicket` | customer profile service (on T-A); other callers UNKNOWN | No | Same conditions as T-A | LIVE |
| T-E | Exit OS `SYSTEM_DEACTIVATION` for a whole CSP (reasons `ENFORCEMENT_TERMINAL_ACTION`, `EXIT_REALLOCATION_FAILURE`) | System | No | Yes, for the **exiting** CSP's connections whose Netbox is DEPLOYED | LIVE |
| T-F | Blocked Pickup Recovery (Wiom Hub) | Wiom Ops team | No | Yes. It re-injects `DEVICE_ENTERED_CUSTOMER_RECOVERY`. | LIVE |
| — | R25 (pickup with `holdTill` honoured) | System | Yes | — | **Dormant**. Nothing schedules R18 or R20, so R23 and R25 are never reached. |
| — | P76 "paused 90 days" (`PAUSE_DURATION_EXCEEDED`) | System | — | — | **De-wired**. The timer is no longer armed. |
| — | U2 zone auto-deactivation (`ZONE_SUPPLY_EXHAUSTED`) | System | — | — | **Inert**. `U2_MAX_DAYS` is empty, and the payload would fail in Connection Lifecycle anyway. |
| — | Customer exit or archival (Hub "Customer Exit") | Wiom Hub user | — | **No**. Sends `USER_CANCELLATION` with a random connection id, then marks the Netbox free. | Does not start a recovery. |
| — | `USER_DEACTIVATION_REQUEST` keyed by connection id | — | — | — | Handler is live. No producer found. |

### 3.2 Customer-initiated (T-A)

**Entry points**
- **Manage screen row "Return net-box".** Shown only when all three conditions hold:
  - the refund order status is null or `CLOSED`;
  - `securityDepositAmount != 0`;
  - `customerStatus` is `ACTIVE` or `GRACE`.
- **Deeplink `returnboxpage`.** Requires ACTIVE or GRACE and no existing pickup, i.e. customer state is not 2 or 4. It has **no deposit check**.
- **Deeplink `addupipage`.** Requires deposit ≠ 0, an existing pickup, and no UPI ID yet.
- **Chat CTAs.** `dropPickupSelectionPage` / `netboxReturnMethodPage` open the method screen; `mapScreen` opens the pickup summary; `enterUPIID` opens the UPI screen; `whereToSubmitRouter` and `dontReturnRouter` trigger workflows.
- **Chat intent `createNetboxPickup`.** Maps to workflow `router_return_requested`, but only in chat states `ACTIVE_PRE_EXPIRY` and `INACTIVE_POST_EXPIRY`.

**Steps**
1. The customer chooses a method, **self-drop** ("Drop it off yourself at a nearby Wiom Care Center") or home pickup. There is no reason picker.
2. The customer enters a UPI ID. The app verifies it with payments-service and continues only if the result is `VALID`.
3. The app sends `POST security-deposit {customerAccountId, name, upiId, selfDrop}`. **Nothing reaches the backend until a VALID UPI ID is saved.**

**What the backend does (customer profile service)**
- **Validation.** `name` must be non-empty. The UPI ID must contain `@` and be 5–100 characters long. The backend does not call verify-VPA itself.
- **Existing order.** If a non-CLOSED order exists in `CREATED` or `ROUTER_PICKED_BUT_NO_UPI`, it updates the UPI ID and self-drop choice and returns. No new pickup is created.
- **No existing order.** It calls customer-java to create the pickup (T-D). **Order creation continues even if that call fails.** It then creates the order.
- **`selfDrop` is not passed to the CSP platform.** A self-drop return still creates a CSP pickup task.
- **Plan still active.** A return on an active plan moves the connection to `PENDING_DEACTIVATION` immediately.

### 3.3 Automatic (T-B, R15)

**Scheduling**
- Every successful activation or recharge cancels the account's scheduled events and schedules `CUSTOMER_TIMELINE_R15` at plan end + **15 days**, at the same time of day. The 15 is **hard-coded**. The per-plan `routerPickupDaysAfterExpiry` affects only the displayed grace window and customer state; it does not change the schedule.
- Monthly plans have a parallel chain that rewrites the same R15 slot: T24 → (R7) → R11 → R15, at +4 days each while not PAID.

**When R15 fires**
- It acts only if `WgStatus != PAID`. PAID means plan expiry is more than `planExpiryTimeInSeconds` in the future; the fallback is 10 days.
- It does **not** check for an existing open pickup, for `holdTill`, or whether the Netbox is already detached (`REMOVED` ≠ PAID, so it still fires).

**What it sends**
- Connection Lifecycle receives `deactivationReason = "USER_DEACTIVATION_REQUEST"` and source `CUSTOMER_APP`, **the same as a customer-initiated return**. So an R15 pickup is recorded as user-initiated, which makes it cancellable and rescuable (§9.3).

**Double-fire for customers with a deposit**
1. R15 asks the customer profile service to create the SD order.
2. That service calls customer-java to create the pickup, which sends the legacy record and a deactivation request.
3. R15 then sends its own legacy record and deactivation request.

The second deactivation fails in Connection Lifecycle, because no connection is ACTIVE or PAUSED any more; the failure is logged. The legacy ticket service drops a duplicate while an OPEN pickup record under 50 days old exists. That was read from a non-snapshot clone.

**Customers with no name** get no SD order on this path. customer-java sends `name ""`, which the customer profile service rejects, and the rejection is swallowed.

### 3.4 CSP exit (T-E)

Exit OS fans `SYSTEM_DEACTIVATION` out across the exiting CSP's connections. Only the source values `EXIT_OS` and `SYSTEM` are accepted.
- Connections in four states move to PENDING_DEACTIVATION: REQUESTED, PENDING_INSTALL, ACTIVE and PAUSED. Only those whose Netbox is DEPLOYED reach a pickup task, and that task is assigned to **the exiting CSP**. Nothing hands it to another CSP.
- The reasons `ENFORCEMENT_TERMINAL_ACTION` and `EXIT_REALLOCATION_FAILURE` are not rescue-eligible or cancel-eligible (§9.3).
- **A Netbox already in recovery when the CSP exits.** The exit's retrieval request (`EXIT_TRIGGERED_RETRIEVAL`) fails for a Netbox in CUSTOMER_RECOVERY_PENDING, because the state machine has no edge from there to RETRIEVAL_PENDING. That handler also never sets `retrieval_reason=EXIT_DURING_RECOVERY`, so TAS's exit-escalation path cannot fire.

### 3.5 Crossing into the CSP platform

**Connection Lifecycle**
- Finds the customer's connection in ACTIVE or PAUSED **only**.
- If there is none, it throws `ConnectionNotFound`; if there are several, it throws `MultipleActiveConnections`. customer-java swallows both errors, and the customer then gets **only** the legacy record.
- On success, the transition is ACTIVE→PENDING_DEACTIVATION (T6) or PAUSED→PENDING_DEACTIVATION (T7), and `CL_DEACTIVATION_INITIATED` is emitted with `deactivationSource="USER_INITIATED"`.

**Asset Custody**
- Finds the non-terminal custody record linked to that connection. If there is none, it throws `UNLINKED_SIGNAL` and no pickup is created. Retry behaviour is UNKNOWN.
- If the Netbox is not `DEPLOYED`, it logs "queued for reconciliation" and **does nothing**; no reconciliation code exists. This is the gap Blocked Pickup covers.
- The deactivation reason and source are **not carried forward**, so TAS cannot tell a customer return from R15 or from a CSP exit.

---

## 4. Recovery lifecycle

One recovery episode spans five parallel records. Each has its own owner, and nothing reconciles them against each other.

| Record | Owner | Recovery-relevant states |
|---|---|---|
| Connection | Connection Lifecycle OS | ACTIVE / PAUSED → PENDING_DEACTIVATION → DEACTIVATED (or rescued) |
| Netbox custody | Asset Custody OS | DEPLOYED → CUSTOMER_RECOVERY_PENDING → IDLE / LOST / RETURNED / DEPLOYED |
| Pickup task | TAS | PENDING_PICKUP → … → COMPLETED / CANCELLED / FAILED |
| Customer SD order | customer profile service | CREATED → ROUTER_PICKED_BUT_NO_UPI / PROCESSING → SUCCESSFUL / FAILED / CLOSED |
| Legacy pickup record | ticket service (legacy) | OPEN → closed with a resolution (`ROUTER_PICKED`, `RECOVERED`, `CUSTOMER_RECOVERED`, …) |

### 4.1 Netbox custody states on the recovery leg

| State | Meaning | Entered when | Exits to | Timer |
|---|---|---|---|---|
| `DEPLOYED` | Installed at a customer | Install; rescue; recharge reclaim | CUSTOMER_RECOVERY_PENDING | — |
| `CUSTOMER_RECOVERY_PENDING` | Still with the customer after the connection is deactivated; pickup expected. Counts in CSP Netbox Risk Exposure. | `CL_DEACTIVATION_INITIATED` on a DEPLOYED Netbox; Blocked pickup confirm (which stamps `recoveryPendingSince` = now) | IDLE (recovered), RETURNED (warehouse), DEPLOYED (rescue or recharge), LOST (timeout, report unable, CSP loss declaration), RETRIEVAL_PENDING via IDLE (accept-customer-return) | A one-shot per-Netbox timer `customer-recovery-timeout-<Netbox>` at entry + `recovery-max-window-seconds` (30 days). When it fires it runs a **global sweep**: every Netbox in this state whose `recoveryPendingSince` is older than the window goes LOST. Blocked-pickup entry arms no timer of its own, but such a Netbox is still swept after 30 days whenever any other Netbox's timer fires or the sweep is called. May be disabled in prod (§9.6). |
| `IDLE` | Back in the CSP's own stock after deployment | Recovery confirmed; CSP custody scan | DEPLOYED (redeploy), RETRIEVAL_PENDING (CSP return or cap recall), LOST | Carry-fee clock (§7.3) |
| `RETRIEVAL_PENDING` | Return to the warehouse raised, awaiting handover | CSP return; system recall; accept-customer-return; exit | RETURNED, DAMAGED (hard terminal), LOST (`RETRIEVAL_TIMEOUT`), WRITTEN_OFF, IDLE/CUSTODIED (cancel, CSP-initiated only) | `max-retrieval-window-days` (Java 30) |
| `LOST` | Soft terminal | Timeout; report unable; loss declaration; retrieval timeout; Wiom Ops mark-lost | DEPLOYED (recharge, rescue or reinstall), IDLE/CUSTODIED (scan or self-revert), RECOVERY_HOLD (late recover), RETURNED, WRITTEN_OFF, CUSTOMER_RECOVERY_PENDING (Blocked pickup; not a state-machine edge, §1.2) | — |
| `RETURNED` | Received at the warehouse. Hard terminal, then detached from the CSP. | Warehouse handover from any state | WIOM_INVENTORY (re-dispatch only) | — |
| `WRITTEN_OFF` | Soft terminal | Write-off sweep; `EXIT_COMPLETED` | DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING (Blocked pickup; not a state-machine edge, §1.2) | — |
| `DAMAGED` | Hard terminal | From RETRIEVAL_PENDING (the only state-machine edge into it) | terminal | — |

### 4.2 Pickup task states (TAS)

| State | Meaning | Entered when | Exits to | Timer |
|---|---|---|---|---|
| `PENDING_PICKUP` | Created; the CSP has not acknowledged yet | `DEVICE_ENTERED_CUSTOMER_RECOVERY` | IN_PROGRESS, COMPLETED, CANCELLED, FAILED | `deadline_at` = entered_at + 7 days (display only); URGENT at +120 h and OVERDUE at +168 h, **both anchored at TAS processing time** |
| `IN_PROGRESS` | The CSP is working on it; also where the task lands after a photo rejection | Acknowledge (explicit, or silent at "start" or "assign"); rejection | VERIFICATION_PENDING, COMPLETED, CANCELLED, FAILED | Same timers |
| `PROOF_SUBMITTED` | Transient; never persisted | Submit-proof | VERIFICATION_PENDING in the same transaction | — |
| `VERIFICATION_PENDING` | Photos under review, **or approved and waiting** | Submit-proof | IN_PROGRESS (reject or timeout), COMPLETED, CANCELLED, FAILED. **Not** report-unable. | Verification timeout, +48 h |
| `COMPLETED` | Recovery confirmed | CSP scan confirm; Wiom Ops approve; Asset Custody `DEVICE_RECOVERY_CONFIRMED`; Asset Custody `CUSTODY_STATE_CHANGED` to RETURNED | terminal | — |
| `CANCELLED` | Closed without recovery by this CSP | Report unable; rescue; superseded by a new connection; exit escalation (dormant) | terminal | — |
| `FAILED` | Netbox declared lost | Asset Custody `CUSTODY_STATE_CHANGED` to LOST **with** `lost_reason=NOT_RECOVERED_FROM_CUSTOMER` | terminal | — |

- Terminal states are immutable.
- At most one active task can exist per Netbox.
- Every terminal transition cancels all timers and clears the "needs action" dot.
- The URGENT and OVERDUE timers change only `threshold_state` and the attention counter. **Nothing in TAS acts when the deadline passes**: there is no reassignment, no escalation and no auto-close.

### 4.3 Terminal outcomes matrix

| Outcome | Pickup task | Netbox custody | CSP money | Customer SD order | Connection |
|---|---|---|---|---|---|
| CSP scans and matches (OCR or barcode) | COMPLETED, `CSP_PICKUP` | IDLE (CSP stock) | +₹50 wallet credit (ledger label bug, §15) | Refund only if a "Netbox picked" signal reaches the customer profile service. The NBREC route's caller is UNKNOWN (§14.3). | **Stays PENDING_DEACTIVATION indefinitely**, and stays rescue-eligible. Nothing in the CSP platform moves it on: the deactivation-finaliser timer (P77) is de-wired, and the only remaining route to DEACTIVATED is an inbound `DEACTIVATION_COMPLETE` event that no service produces. (The exits via `ASSET_CUSTODY_DEVICE_RETURNED` and `DEVICE_CUSTODY_RECONFIRMED` were not checked.) |
| Photo proof approved by Wiom Ops in Hub | COMPLETED, `CSP_PICKUP`, null proof | IDLE | +₹50 | Same as above | Same as above |
| Photo proof approved by the automated verifier | **Stays VERIFICATION_PENDING** (display "VERIFIED"). The Ops override is then blocked. | Stays CUSTOMER_RECOVERY_PENDING | None until completed; if not completed, eventually −₹200 at the 30-day LOST | — | — |
| CSP reports unable ("wiom को वापस भेजें") | CANCELLED, `CSP_REPORTED_UNABLE` | **LOST immediately**, `NOT_RECOVERED_FROM_CUSTOMER` | −₹200 from the CSP Security Deposit on the next cadence date | Unaffected (not linked) | — |
| 30 days in CUSTOMER_RECOVERY_PENDING | FAILED, `DEVICE_DECLARED_LOST` | LOST, `NOT_RECOVERED_FROM_CUSTOMER`, actor SYSTEM | −₹200 CSP Security Deposit | Unaffected | — |
| Customer recharges, cancels the return on an active plan, or other rescue | CANCELLED, `RESCUED` | DEPLOYED (from CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF) | None. If the Netbox was LOST, the ₹200 is reversed (§7.2). | Recharge and cancel both **close** the order (`CLOSED`) | Out of PENDING_DEACTIVATION to ACTIVE **only if a recharge window is still open** (from the recharge-validation service, with the connection's own last window end as fallback). Otherwise PAUSED (`pauseReason=RESCUE`, pause count incremented), and no `CL_CONNECTION_ACTIVATED` is emitted. Custody returns to DEPLOYED either way. |
| Warehouse return while CUSTOMER_RECOVERY_PENDING | COMPLETED, `RETURNED_TO_WAREHOUSE` | RETURNED | +₹50, **even when a 3PL did the return** | Not established | Deactivated (`ASSET_CUSTODY_DEVICE_RETURNED`) |
| CSP custody scan from the "NetBox" tab | COMPLETED (via Asset Custody) | IDLE, `CSP_PICKUP` | +₹50 | Not established | Not established |
| CSP declares loss from CUSTOMER_RECOVERY_PENDING | **Stays active** (TAS fails a task only on `NOT_RECOVERED_FROM_CUSTOMER`). Code-derived. | LOST, `CSP_CUSTODY_LOST` | Age-band charge, floor ₹300, **from the wallet** (Path A), not ₹200 | — | — |
| CSP "Accept Return" (accept-customer-return) from CUSTOMER_RECOVERY_PENDING | Stays active until a warehouse return completes it as `RETURNED_TO_WAREHOUSE`. Code-derived. | IDLE → RETRIEVAL_PENDING (system-initiated, not cancellable) | **No ₹50**, and the 30-day timer is not cancelled | — | — |
| New deactivation for the same Netbox on a different connection | Old task CANCELLED `RESCUED` (superseded); new task opened | — | — | — | — |

---

## 5. CSP journey

### 5.1 How the task arrives

1. **Push notification.** `ES_NBREC_CANDIDATE_CREATED` → CleverTap `pickup_task_created`, sent to OWNER, MANAGER_PLUS and MANAGER. Deep link `PICKUP_TASK_DRILLDOWN`. The copy lives in CleverTap campaigns (UNKNOWN).
2. **Home feed.** Pickups appear only as **one group card**, "{n} नेट बॉक्स पिकअप" ({n} Netbox pickups). Closed pickups stay in the group for `pickup-terminal-retention` (default 30 days). The card shows one line, chosen by the first bucket that has any open task:

| Priority | Bucket | Copy |
|---|---|---|
| 1 | Photo rejected | "{count} पिकअप की फोटो फिर भेजें" |
| 2 | Delegated and overdue | "{count} पिकअप का समय पार — तुरंत करें" |
| 3 | Pending and overdue | "{count} पिकअप का समय पार" |
| 4 | Unassigned, due today (IST) | "{count} पिकअप आज असाइन करें" |
| 5 | Self, due today | "{count} पिकअप आज पूरे करें" |
| 6 | Unassigned, upcoming | "{count} पिकअप असाइन करें · पहला {remaining_days} दिन में" |
| 7 | Self, upcoming | "{count} पिकअप चल रहे हैं" |
| 8 | Delegated, on track | "टीम {count} पिकअप कर रही है" |
| 9 | Awaiting verification | "{count} पिकअप की जाँच हो रही है" |

The spec's tenth line, PLATFORM_TAKEOVER ("Wiom is working on {x} pickups"), is not implemented.

How tasks fall into buckets (code-derived):
- **"Unassigned" means no member id.** The composer treats any task without an assigned member id as unassigned. Every new task (default `SELF`, no member) is therefore in bucket 4 or 6 while PENDING_PICKUP, and the home line tells the CSP to **assign** it ("{count} पिकअप आज असाइन करें"), even though the detail screen treats it as self-assigned (§5.2). Buckets 5 and 7 are reached from IN_PROGRESS, or from a PENDING_PICKUP `SELF` task that carries a member id.
- **Bucket 3 is not only pending tasks.** It also covers IN_PROGRESS self tasks that are overdue.
- **Bucket 1 includes final rejections.** It matches any task whose verification status is REJECTED, including `VERIFICATION_REJECTED_FINAL`. A CSP whose photos were finally rejected is still told on the home card to "resend photos", while the detail screen and TAS block any resubmission.
- **Overdue has a fallback on the card.** For the card line a task is overdue when `threshold_state=OVERDUE` **or** `deadline_at` is past. The overdue lines (buckets 2 and 3) therefore still appear when the TAS scheduler is off. The per-task display states below use `threshold_state` only, so with timers off they never become DELEGATED_OVERDUE or PICKUP_OVERDUE. The card line and the task's display state can disagree.

3. **Card subtitle.** Examples: "पिकअप का समय शुरू हुआ · {n} दिन बाकी" (pickup window started · n days left); "जाँच हो रही है" (verification in progress); "फ़ोटो वेरिफिकेशन असफल · Wiom देख रही है" (photo verification failed · Wiom is looking into it). Days are rounded up, and zero or fewer days shows "आज ही" (today). A per-second countdown to `deadline_at` is shown until work starts.
4. **Display states.** The gateway maps TAS state to a display state:

| TAS state | Condition | Display state |
|---|---|---|
| PENDING_PICKUP | TEAM_MEMBER + OVERDUE | DELEGATED_OVERDUE |
| PENDING_PICKUP | TEAM_MEMBER | DELEGATED_NOT_STARTED |
| PENDING_PICKUP | otherwise | PENDING_PICKUP |
| IN_PROGRESS | TEAM_MEMBER | DELEGATED_IN_PROGRESS |
| IN_PROGRESS | SELF + OVERDUE | PICKUP_OVERDUE |
| IN_PROGRESS | otherwise | IN_PROGRESS |
| VERIFICATION_PENDING | APPROVED | VERIFIED |
| COMPLETED | — | RESOLVED |

   CANCELLED and FAILED pass through unchanged. Because the app acknowledges a task before delegating it, a delegated pickup practically always shows as DELEGATED_IN_PROGRESS, even when overdue.

### 5.2 The pickup detail screen (live screen: `PickupDrilldownContent`)

The richer NBREC detail screen, which has an explicit acknowledge button, an attempt counter and a report-unable link, is commented out.

**Sections on the screen**
1. **State banner.** Examples:
   - "डिवाइस वापस लेना बाकी है / समय पर पिकअप शुरू करें" (Netbox not yet recovered / start the pickup on time)
   - "फ़ोटो रिजेक्ट हुआ — कारण: …" (photo rejected — reason: …)
   - "समय सीमा पार हो गई" (deadline passed)
   - "रिकवरी पूरी हुई" (recovery complete). This banner never shows an amount, because `commission_display` is always empty.
2. **Timeline ("अपडेट").** Shows only six event types: task assigned, acknowledged, photo submitted, photo rejected, deadline approaching, deadline passed. Report-unable, completion and cancellation never appear.
3. **Netbox info.**
   - "नेट बॉक्स समय से वापस लाएं और {amount} तुरंत पाएं" (bring the Netbox back on time and get {amount} immediately). The amount is `recovery_reward_display`, ₹50 from Compensation. It is nulled once the task is not actionable **or now > `deadline_at`** (7 days).
   - "नहीं लाने पर {amount} सिक्योरिटी डिपॉज़िट से काटे जाएँगे।" ({amount} will be deducted from your security deposit if you don't bring it back). The amount is `sd_deduction_display`, ₹200, stamped at creation.
4. **Location.** Customer name and address, with a Google Maps link built from the address text.
5. **Contact.** IVR masked call keyed on the last connection id, with `call_context=PICKUP`. When the IVR kill switch is off or the CSP has no IVR PIN, the fallback returns **the customer's real mobile number** and the app dials it directly.
6. **Schedule.** Deadline and threshold colour.
7. **Executor.** "Assign" or "Change".

**Primary button**
- Attempts left after a rejection: "फोटो फिर भेजें" (resend photo).
- No executor: "टीम मेम्बर चुनें" (choose a team member).
- Self: "पिकअप शुरू करें" (start pickup).
- Delegated: none.

New tasks default to `assignee_type=SELF`, so "start pickup" shows immediately. The home card, by contrast, counts the same task as unassigned (§5.1).

**Overflow menu**
- "wiom को वापस भेजें" (send back to Wiom) runs report-unable. It is shown only in display states PENDING_PICKUP and IN_PROGRESS, so it is hidden when a task is delegated or overdue, even though TAS would accept the action.
- "Ticket resolve करें" runs the start path. It is shown in most states. From VERIFICATION_PENDING it fails with "स्वीकार नहीं हो सका…" (could not accept).

### 5.3 Assigning

1. The app acknowledges first if the task is PENDING_PICKUP.
2. It then calls assign with `SELF` or `TEAM_MEMBER`. `TEAM_MEMBER` needs both an id and a name.

Rules:
- Only the owning CSP can assign, and only in PENDING_PICKUP or IN_PROGRESS.
- Reassigning increments `reassignment_count`. It does not change state and does not bump attention.
- An assignment emits `ES_NBREC_TASK_ASSIGNED`, which produces a `pickup_task_assigned` push to the Technician (TEAM_MEMBER only). That event is missing from TAS's producer list, so whether it is delivered is UNKNOWN.
- **No assignment to a different CSP exists anywhere.**

### 5.4 Starting and completing

1. **Start.** Tapping "पिकअप शुरू करें" opens a sheet: "क्या आप नेट बॉक्स वापस ले आए? हाँ / नहीं" ("Did you bring back the Netbox? yes / no"). The question assumes the Netbox is already in hand. The start acknowledges the task silently if needed. It then routes to the photo wizard if the reason code is `VERIFICATION_REJECTED_RETRY`; otherwise it routes to the **OCR scan**.
2. **OCR or barcode scan (fast path).**
   - **How a match is decided.** The barcode must match the expected Netbox id. The frame must also pass a router-text anti-fraud check: at least 25% of 27 text patterns must be found. If text recognition itself errors, the barcode match is accepted anyway. Id matching strips separators, needs at least 4 characters, allows the id to appear inside a longer string, and corrects common OCR misreads.
   - **Time limit.** 7 seconds per attempt, with no cap on the number of attempts. On a timeout the CSP can "दोबारा स्कैन करें" (scan again) or "नेट बॉक्स की फ़ोटो अपलोड करें" (upload a Netbox photo).
   - **On a match.** The app uploads a proof image and calls `device-recovery-confirmed`. TAS moves **any active state to COMPLETED** with `CSP_PICKUP` and emits `ES_NBREC_DEVICE_RECOVERY_CONFIRMED`.
   - **What the CSP sees.** "नेटबॉक्स {id} का स्कैन सफल रहा, जिसके लिए {amount} आपके वॉलेट में आ गए हैं।" (Netbox {id} scanned successfully, and {amount} has been added to your wallet). The amount is **hard-coded ₹50**, shown before Compensation decides anything.
   - **Proof gap (code-derived).** The uploaded proof is a **1×1 blank placeholder**. The real camera frame goes only to a fire-and-forget scan-attempt log.
3. **Photo proof (fallback, and resubmission).**
   - The CSP takes a front photo and a back photo, reviews them, then taps "जांच के लिए भेजें" (send for verification).
   - The phone runs no quality check. GPS is never captured, and `is_ocr_verified` is never sent.
   - TAS requires IN_PROGRESS, attempts below the maximum (default **2**), and S3 URLs. It then moves the task to VERIFICATION_PENDING, forwards the photos to the external verifier, and starts a **48 h** timeout.
   - **Outcomes:**
     - **REJECTED, attempts left** → IN_PROGRESS with `VERIFICATION_REJECTED_RETRY`. A blank reason is replaced with "Photos unclear — please resubmit".
     - **REJECTED, attempts exhausted** → IN_PROGRESS but not actionable, `VERIFICATION_REJECTED_FINAL`. The CSP sees "फ़ोटो वेरिफिकेशन असफल · Wiom देख रही है" (photo verification failed · Wiom is looking into it). The app then hides every photo entry point, although the home card still says "resend photos" (§5.1). "wiom को वापस भेजें" (report-unable) remains available. No escalation event is emitted; only a log line is written.
     - **Timeout** → rejected with reason `VERIFICATION_SERVICE_TIMEOUT`.
     - **APPROVED (automated)** → advisory only; the task stays VERIFICATION_PENDING.
     - **Wiom Ops Approve in Hub** → completes the task immediately.

### 5.5 Report unable

- **The sheet.**
  - Heading: "पिकअप ना करने का कारण चुनें" (choose why you couldn't pick up).
  - Subtitle: "नेटबॉक्स पिकअप ना करने पर {₹200} सिक्योरिटी डिपॉज़िट से काटे जाएँगे" ({₹200} will be deducted from your security deposit if you don't pick up the Netbox).
  - Five reasons: customer unreachable, refused, address not found, Netbox damaged, other. "Other" needs at least 3 characters of text, and this is enforced by the client only. The server-side rule was removed deliberately; the request definition says so.
  - Warning: "आपके पास से पिकअप टिकट हट जाएगी और व्योम इस पर काम करेगा" (the pickup ticket moves from you to Wiom, and Wiom will work on it).
- **Behaviour.**
  - Allowed only from PENDING_PICKUP or IN_PROGRESS.
  - The success toast is shown before the API call returns.
  - TAS stores only the free text. **The reason code is logged and then dropped.** The Technician's app always sends no free text, so for a Technician report-unable nothing about the reason is stored at all.
  - Report-unable writes no timeline (attention-log) entry, which is why it never appears in the "अपडेट" timeline.
  - Asset Custody moves the Netbox **straight to LOST**, which leads to the ₹200 CSP Security Deposit deduction. No Wiom follow-up task exists in code, despite the warning copy.

### 5.6 Other CSP entry points

| Entry point | Behaviour |
|---|---|
| **Connections view, "closing" row** | Opens the task as family `NETBOX_RETURN`, wired to the older `pickup_flow`. That flow's OTP is a random 4-digit code generated on the phone, and its condition and adapter answers are never sent. Whether its completion calls `device-recovery-confirmed` (the TAS reading) or accept-customer-return (the custody reading) is disputed: two independent code readings disagree (§17, Q16). |
| **NetBox tab → "Accept Return"** (customer walks in) | If a pickup task exists, it opens the normal detail screen. Otherwise it calls accept-customer-return: no ₹50, no task close (§4.3). |
| **CSP custody scan** (`/netbox/custody/…`) | From CUSTOMER_RECOVERY_PENDING: moves the Netbox to IDLE with `CSP_PICKUP` and emits `DEVICE_RECOVERY_CONFIRMED`, which pays ₹50 and completes the task. |
| **Full-screen notification overlay for `NETBOX_RETURN`** | Routes to `pickup_flow`. |

### 5.7 Technician journey

The Technician's screen offers these steps:
1. S02: explicit accept, labelled "पिकअप शुरू करें" (Start pickup). This acknowledges the task. The label "पिकअप स्वीकार करें" (accept pickup) exists only in the CSP app's label file, not in the Technician's app.
2. S03: primary button "पिकअप पूरा करें" (Complete pickup), which leads to the camera or OCR, plus report-unable.
3. S04: retry.
4. S06: resolved, with a reward dialog that falls back to "₹50".

Report-unable from this app sends the reason code with `reason_text=null`. Whether the feed shows only tasks assigned to that Technician is UNKNOWN.

---

## 6. Customer journey

1. **Asks to return.** The customer chooses a method:
   - **self-drop** card: "Full security refund", or the full amount as "money" for migrated customers;
   - **home pickup**: refund = deposit − pickup charge.

   Migrated customers see "reward" wording instead of "refund". Self-drop needs `partnerDetails`, meaning the CSP's address and mobile, which are also stored on the customer SD order.
2. **Enters and verifies a UPI ID** (§3.2). If the name is empty, the save fails and the app shows "UPI invalid".
3. **Messages.** Message orchestrator workflows are triggered (§12). Their content is not in code.
4. **Pickup happens, or not.** The customer sees no CSP-side state. Customer state and chat state are driven by the **legacy record**:
   - `CustomerState`: `INACTIVE_PICKUP_PENDING` or `ACTIVE_PUTCREATED`.
   - Chat states: `ACTIVE_PUTCREATED` or `INACTIVE_PICKUP_CREATED`.
   - While the Netbox is attached, `GetCustomerStatus` reports `ACTIVE` before expiry and **`GRACE` indefinitely** after it.
5. **Cancelling the return.**
   - The cancel row shows only while the order is `CREATED`, and the chat cancel intent needs app version ≥ 3094.
   - Backend precondition: an **OPEN legacy `ROUTER_PICKUP` record**.
   - **Plan active:** Connection Lifecycle cancel-deactivation runs first and must succeed. Then the customer SD order is closed (best-effort), then the legacy record is closed (`CUSTOMER_RECHARGED_V2`), then workflow `cancel_netbox_pickup_plan_active`.
   - **What the cancel does on the CSP side.** Cancel-deactivation is accepted only when the deactivation reason is `USER_DEACTIVATION_REQUEST`. It is then handled as a rescue: Connection Lifecycle emits `CL_CONNECTION_RESCUED` (plus `CL_CONNECTION_ACTIVATED` if the connection goes back to ACTIVE, see §4.3). Asset Custody moves the Netbox back to DEPLOYED and emits `DEVICE_RESCUED`, and TAS cancels the pickup task as `RESCUED` (§9.3).
   - **Plan inactive:** only workflow `cancel_netbox_pickup_plan_inactive` runs. **The order, the legacy record and the CSP pickup stay open.**
   - The app treats any HTTP 2xx as success, but customer-java answers HTTP 200 even for "No open device pickup found to cancel".
6. **Refund.** Once the Netbox is confirmed picked:
   - **UPI ID present:** payout starts (`PROCESSING`), workflow `router_pickup_ticket_resolved`. On Razorpay success the status becomes `SUCCESSFUL` and `router_refund_completed` is sent. On an asynchronous failure result the status becomes `FAILED` and **no customer message is sent**. `FAILED` is saved only through that asynchronous result path.
   - **The payout request itself fails** (payments-service call errors): the service writes FAILED and then raises the error inside the same transaction, so both the PROCESSING and FAILED writes are rolled back and the order stays in its earlier state.
   - **No UPI ID:** status `ROUTER_PICKED_BUT_NO_UPI`, workflow `router_pickup_resolved_upi_missing`. There is no automatic reminder schedule; the only other prompt is the Hub "Send UPI reminder" button (12 h cooldown, browser-side only). Adding a UPI ID later triggers the payout. If that payout request fails, the newly saved UPI ID is rolled back too, and the order stays `ROUTER_PICKED_BUT_NO_UPI` with no UPI ID.
   - **Resubmitting a UPI ID does not retry a payout.** On a `FAILED` or `PROCESSING` order the update is refused, and the existing-order path only fills in a missing UPI ID.
7. **Display gaps in the customer app.**
   - The app never shows the actual late fee.
   - The self-drop card promises "Full security refund", but the backend deducts any late fee.
   - The pickup summary screen's arithmetic disagrees with the backend. With SD ₹500 and pickup charge ₹100, the screen shows a late charge of ₹300 and a refund of ₹100; the backend pays ₹400, less any real late fee.
   - The `addupipage` deeplink sends `selfDrop = canRenew`, which is true for ACTIVE or GRACE customers. That flips the order to self-drop and removes the pickup charge. Whether this is intended is UNKNOWN.

---

## 7. Money

### 7.1 CSP payout for recovery (₹50)

- **Trigger.** Asset Custody emits `DEVICE_RECOVERY_CONFIRMED`. Compensation then emits `COMP_RECOVERY_PAYOUT_ISSUED`, and Payment Settlement credits the wallet.
- **Who owns what.** Compensation OS decides the payout; Payment Settlement OS moves the money.
- **Paths that pay:**
  - the TAS pickup is confirmed (method `CSP_PICKUP`, hard-coded);
  - the CSP scans to confirm custody (`CSP_PICKUP`);
  - a warehouse return of a Netbox in CUSTOMER_RECOVERY_PENDING (`RETURNED_TO_WAREHOUSE`, which pays **even when a 3PL returned it**);
  - the internal-recovery endpoint, for which **no caller was found**.
- **The two recovery-confirmation endpoints trust the caller.** Both the TAS-facing recovery-confirmed endpoint and the internal-recovery endpoint accept any recovery method by name, including `CSP_PICKUP` and `RETURNED_TO_WAREHOUSE`, which pay ₹50. (The intended restriction of internal recovery to `INTERNAL_TEAM*` is a code comment only.) Neither checks that the CSP named in the request is the CSP holding the Netbox, and Compensation credits the CSP named in the request. Beyond a service-level permission check, the only guard is that the Netbox is in CUSTOMER_RECOVERY_PENDING.
- **Method gate.** `CSP_PICKUP`, `CUSTOMER_RETURN` and `RETURNED_TO_WAREHOUSE` pay. `INTERNAL_TEAM` and `INTERNAL_TEAM_DIRECT` get ₹0.
- **Amount.** A flat `recovery-payout-amount-paise`. The service config binds it to an environment or Parameter Store value **with no fallback**, so the Java default of 5000 (₹50) never takes effect: the value must be supplied or the service fails to start. The prod value is UNKNOWN; ₹50 is the local-config value and the gateway's display fallback. There are no tiers, no on-time vs late rates and no multiplier.
- **SLA gate.** No payout if confirmation comes more than `recovery-max-window-days` (30) after the Netbox entered recovery. **The gate is skipped when the entry timestamp is null, and it is always null on the main TAS path**, because Asset Custody clears the timestamp before emitting.
- **Other gates.** None. There is no posture, fraud-hold, enforcement or exit check.
- **Once per episode.** This is guaranteed only by Asset Custody's rule that a Netbox must be in CUSTOMER_RECOVERY_PENDING. Compensation and Payment Settlement dedupe per event, not per Netbox. A Blocked-pickup re-entry opens a new payout-eligible episode.
- **Timing.** Credited to the wallet **immediately on receipt**, but two sweeps run first:
  - the credit first settles any PENDING `CARRY_FEE_OVERFLOW` dues;
  - a liability auto-adjust (`LIABILITY_AUTO_ADJUST`) then discharges outstanding CSP liability, computed on the gross amount.
- **Ledger label.** The ledger records **every** recovery payout as `RECOVERY_RETURN` ("Recovery Payout — Customer Return"). This is a mapping bug; `RECOVERY_PICKUP` is never written.
- **Tax.** TDS section 194H applies: 2% standard, 20% on PAN failure. Two flags gate it, `tds-register-on-credit-event-enabled` and `tds-batch-enabled`. Both default to false; prod values are UNKNOWN.
- **What the CSP sees.**
  - The earnings screen groups these credits as "pickup" by calendar month.
  - The wallet filter is `recovery`, labelled "Recovery reward".
  - The push `compensation_pickup_credit_issued` is sent **only for `credit_type=RECOVERY_PICKUP`**, so customer-return and warehouse payouts get no push.
- **No ₹50 is paid for:**
  - a rescue;
  - accept-customer-return;
  - a LOST Netbox that is later found (scan or self-revert);
  - a recovery that happens after the Netbox was marked LOST.

### 7.2 CSP penalty for non-recovery (₹200, "Path B")

- **Trigger.** Asset Custody `CUSTODY_STATE_CHANGED` to LOST with `lost_reason=NOT_RECOVERED_FROM_CUSTOMER`. This happens after the 30-day timeout or on a CSP report-unable.
- **Pricing (Compensation).** A flat `deviceNonrecoveryChargePaise`, Java default 20000 (₹200). No yml binds it. Category `CUSTOMER_NONRECOVERY`. Compensation emits `COMP_DEVICE_LOSS_LIABILITY`.
- **Displayed vs charged.** The ₹200 **shown** to the CSP is a separate Asset Custody parameter, `customer-non-recovery-sd-deduction-paise` (20000 in prod yml). The two can drift apart.
- **Collection (Payment Settlement).**
  - A `recoverable_due` is created as PENDING.
  - Cool-off is `nonrecovery-cool-off-days`, default 0.
  - It settles on the first `loss-cadence-days-of-month` date (default the 1st and 16th, IST) on or after the cool-off ends.
  - It is taken **only from the CSP Security Deposit, all or nothing**. If the deposit is insufficient, the due rolls to the next cadence date; the amount is never reduced.
  - **Top-up signal.** Before the deduction, the service checks the deposit balance minus the due. If that would fall below `sd-absolute-minimum-paise` (₹20,000), `SD_TOPUP_REQUIRED` is raised with reason `NONRECOVERY` and the shortfall. It is raised even when the deduction then fails for lack of funds, so it repeats on every cadence attempt. The grace deadline (`topup-grace-days`) is set only if none exists yet.
  - **Go-live.** A due created before the CSP's `go_live_at` is `NOT_COLLECTABLE`. If the CSP has **no** `go_live_at`, the due is created PENDING with no settlement date and is never collected until Wiom Ops sets one; a self-heal pass then dates it, or marks it NOT_COLLECTABLE if it predates go-live.
  - **During exit.** Reconciliation skips every CSP whose wallet is SETTLING (mid-exit), so ₹200 dues are not collected during an exit.
  - **Order within a cycle.** CUSTODY_LOSS and DAMAGE dues settle before CUSTOMER_NONRECOVERY dues.
  - The CSP gets the push `device_loss_sd_deducted`, which bypasses DND.
- **Reversal.**
  - It is reversed if the Netbox comes back through a recharge reclaim, a rescue (including a customer cancel), a reinstall, a CSP self-revert (allowed only before the deduction runs), or a CSP custody scan of the LOST Netbox.
  - **Where the money goes depends on the route.**
    - Recharge reclaim, rescue, reinstall and self-revert raise a liability-reversal request. If nothing has been collected, the due is set to REVERSED. If it was collected from the CSP Security Deposit, it is refunded to the deposit.
    - A CSP custody scan of the LOST Netbox raises only `DEVICE_CUSTODY_RECONFIRMED`. Payment Settlement then refunds a SETTLED due's full amount **to the wallet** (as a settlement correction), even when the ₹200 came out of the CSP Security Deposit. Because it is a normal wallet credit, it is first swept by any pending carry-fee overflow dues and then by liability auto-adjust. A PENDING due is marked REVERSED with a ₹0 credit.
  - **CSP mismatch.** On the rescue route, a Netbox held by a different CSP (or bound to a different connection) makes the handler fail with an error. On the recharge route, a mismatch is a silent no-op.
  - A reversal of a WRITTEN_OFF liability is emitted but reverses nothing in Payment Settlement.
  - A Blocked-pickup correction does **not** reverse the charge.

### 7.3 Other CSP charges touching recovered Netboxes

| Charge | Rule | Default |
|---|---|---|
| **Carry fee** | A recovered Netbox sits `IDLE` with `was_ever_deployed=true`, so it is always eligible. After `idle-threshold-days` it waits for a cadence day (1st or 16th). It then accrues 1 unit per chargeable day, up to `carry-fee-hard-cap`. At the cap it is recalled to the warehouse on the next daily run. Units are converted to money at `CARRY_FEE_RATE_PAISE_PER_DAY` as a debit. A CSP-initiated return pauses the accrual. Missed runs are back-charged for at most 3 days. | Idle threshold fallback 7 days (local 30). Cap fallback 25. Rate prod UNKNOWN (local 0). |
| **Path A custody loss** (CSP declares loss, retrieval timeout, Wiom Ops mark-lost) | `max(full cost × age-band rate, ₹300 floor)`. Bands are <12, 12–23, 24–35 and ≥36 months. A missing or future commissioning date prices at band 1, the highest rate. **If the Netbox's device type is unknown or has no configured full cost, no liability is raised at all: the loss is free.** Taken from the **wallet only**; the remainder becomes `LOSS_EXCESS`, recovered from future credits. Cool-off is 7 days. | Band rates and full costs have no code or yml default, and the service fails to start without them; prod UNKNOWN (local 100/80/60/20%; ONT ₹1,888, router ₹1,062) |
| **Write-off** | Computed, but Payment Settlement applies ₹0, so write-off moves no money today. | — |
| **Damage** | MINOR (₹150) and REPAIRABLE (₹300) are capped at the age-band residual of a separate ₹1,500 full cost (bands 100/70/40/20%). NON_REPAIRABLE is uncapped and **reuses the ₹200 Path B charge parameter**, so changing the Path B charge also changes it. Unreachable today: the classify-condition endpoint has no caller. | ₹150 / ₹300 / ₹200 |

### 7.4 Customer SD refund

- **Formula.** `finalOrderAmount = securityDepositAmount − (lateFee + (selfDrop ? 0 : pickupCharge))`.
  - There is no floor at zero.
  - There are no damage, missing-accessory or partial-return deductions.
  - The pickup charge follows the customer's **choice** of method, not how the Netbox was actually recovered. The recovery method sent to customer-java is ignored.
- **Inputs.**
  - The deposit comes from the booking (`sdAmount`, `sdConfigId`).
  - For migrated customers on an active PayG plan (setting id 22), it comes instead from the polygon `MIGRATED_CUSTOMER_CONFIG`.
  - The pickup charge and late-fee tiers come from polygon config. Live values are UNKNOWN.
- **Deductions need a config id.** Late-fee tiers and the pickup charge are applied only when the order has a deposit amount above 0 and a customer SD config id. With no config id, the refund is the full deposit with no deductions.
- **Late fee.**
  - Tiers are `days_from_expiry_start` / `days_from_expiry_end`, **but the customer profile service counts days from order creation**, not from plan expiry. The order is created at about expiry + 15 on the R15 path.
  - At creation the fee is computed with day count 0. It is therefore 0 unless a tier starts at day 0, in which case a non-zero fee applies immediately.
  - Events are scheduled per tier at order creation.
  - Tiers are read from the customer's **current** config, which may differ from the one stored on the order.
  - The fee is frozen once a UPI ID exists, once it has been waived, or once the order leaves `CREATED`.
  - A Wiom Hub waiver sets it to 0, once only, in `CREATED` or `ROUTER_PICKED_BUT_NO_UPI`.
- **Payout.** payments-service sends it to Razorpay in UPI mode, using the payout id `WIOM_PAYOUT_<orderId>`.
  - **The hard-coded cap is ₹500, and the amount must be above 0.** Any amount outside (0, 500] fails on every attempt, and there is no split payout.
  - A retry with the same order id returns the old transaction (`idempotentReplay`), so a failed order can stay **stuck in PROCESSING**.
  - A payout request that fails synchronously is rolled back, not saved as FAILED (§6 step 6).
  - No retry or re-drive path exists, and resubmitting a UPI ID does not retry.
- **When the refund is forfeited or blocked.**
  - A customer recharge closes the order in **any** status, including `ROUTER_PICKED_BUT_NO_UPI` and `FAILED`. This cancels a refund that was already due.
  - A customer cancel closes the order.
  - A payout result arriving after the order was closed **reopens** it: a late success sets it to `SUCCESSFUL`, and a late failure sets it to `FAILED`. The status update has no status check.
- **No link to CSP money.** The CSP's ₹200 deduction and ₹50 payout do not feed the customer SD order, and the customer SD order does not feed them.

---

## 8. Netbox custody after recovery

- **After a normal recovery**, the Netbox is `IDLE` in the **CSP's own stock**. It keeps its `csp_id`, stays in Netbox Risk Exposure, and can accrue carry fee. From there it can go two ways:
  - **redeploy**: IDLE → DEPLOYED through an install, which closes the carry-fee spell;
  - **return to the warehouse**: IDLE → RETRIEVAL_PENDING → RETURNED.
- **Accept-customer-return from CUSTOMER_RECOVERY_PENDING** (the CSP's "Accept Return" when a customer walks in) moves the Netbox through IDLE to RETRIEVAL_PENDING. It pays no ₹50, does not close the pickup task and does not cancel the 30-day timer (§4.3). It also leaves the recovery-pending timestamp set, and it **reports the move as DEPLOYED → IDLE** in its audit row, its custody-change event and its API response, whatever the real starting state was. Downstream consumers therefore see a DEPLOYED → IDLE change that the state machine forbids.
- **CSP-initiated returns** can be cancelled while RETRIEVAL_PENDING. System-initiated returns cannot: carry-fee cap recall (`IDLE_CARRYFEE_CAP`), never-deployed recall (`CUSTODIED_TIMEOUT`), accept-customer-return, and exit.
- **If the return is not handed over** within `max-retrieval-window-days` (Java 30), the Netbox goes LOST with `RETRIEVAL_TIMEOUT` and is priced under Path A. The write-off sweep cannot fire while the retrieval window is shorter than or equal to the write-off window (local config: 30 vs 90).
- **Warehouse "Accept-All".** The warehouse accepts a return from any state.
  - The returner is inferred: `RETURNED_BY_PARTNER` means the CSP; "RA" or 3PL means 3PL.
  - Anomaly flags: `THREEPL_RECOVERY`, `THREEPL_ANOMALY`, `WRONGFUL_PICKUP` (from DEPLOYED), `NONE`.
  - The episode closes as `RETURNED_BY_CSP`/`RETURNED` or as `RETURNED_BY_3PL`/`LOST`.
  - **A warehouse return reverses no earlier charge.**
  - Bridge failures are logged and dropped, with no retry.
- **Inventory-service keeps a second ledger.** It tracks Netbox status separately (`IN_WAREHOUSE`, `TO_BE_PICKED_UP`, …), fed by a legacy `router_pickup` queue whose publisher is UNKNOWN. Nothing syncs it with Asset Custody.

---

## 9. Rules and guards

### 9.1 Eligibility
- **CSP pickup task.** Created only when all of these hold:
  - the Connection Lifecycle connection is ACTIVE or PAUSED, and there is exactly one;
  - the Netbox custody record is linked to that connection;
  - the Netbox is `DEPLOYED`.

  The only exception is a Blocked-pickup re-injection.
- **Customer SD order (automatic path).** `sdAmount != 0` or the migrated flag is set, and the customer has a non-empty name.
- **Customer app entry.** Order null or CLOSED, deposit ≠ 0, and status ACTIVE or GRACE. The deeplink skips the deposit check.
- **Two definitions of "migrated".** The order gate uses the migrated flag. The amount lookup uses "all SD fields null plus active PayG". A customer with the flag but no active PayG plan gets an order for ₹0, and the payout of ₹0 is rejected.

### 9.2 Deduplication
- **Customer SD order.** One non-CLOSED order per customer, checked in code. There is no database unique constraint, so a race can create duplicates.
- **customer-java pickup routine.** No dedup. The legacy ticket service drops duplicates while an OPEN pickup record under 50 days old exists; an older one is auto-closed as `RECOVERED` and replaced.
- **Connection Lifecycle.** A repeat request fails naturally, because the connection is no longer ACTIVE or PAUSED.
- **TAS.**
  - One active task per Netbox.
  - Same connection means a replay, which is discarded.
  - A different connection supersedes the old task (CANCELLED `RESCUED`) and opens a new one.
- **Payout.** Once per recovery episode, through the Asset Custody state guard.

### 9.3 Cancellation and rescue
- **Rescue-eligible reasons:** `USER_DEACTIVATION_REQUEST` and `PAUSE_DURATION_EXCEEDED`. Cancel-deactivation requires `USER_DEACTIVATION_REQUEST`.
- **Every customer-java-originated recovery carries `USER_DEACTIVATION_REQUEST`, including R15**, so all of them are cancellable and rescuable. Exit-originated recoveries are not.
- **Recharge during recovery.**
  - `CL_CONNECTION_ACTIVATED` fires on every recharge. Asset Custody then moves the Netbox from CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF back to DEPLOYED and emits `DEVICE_RESCUED`, and TAS cancels the task (`RESCUED`).
  - A CSP mismatch is a silent no-op.
  - Recharge also closes the customer SD order.
- **Rescue.** Connection Lifecycle moves the connection out of PENDING_DEACTIVATION (to ACTIVE if a recharge window is open, otherwise PAUSED, §4.3) and always emits `CL_CONNECTION_RESCUED`. Asset Custody moves the Netbox from CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF to DEPLOYED and emits `DEVICE_RESCUED`, and TAS cancels the task (`RESCUED`). Two differences from the recharge route:
  - a CSP or connection mismatch makes the handler fail with an error (`CSP_MISMATCH` or `CONNECTION_BINDING_MISMATCH`) rather than being silently skipped;
  - a LOST or WRITTEN_OFF Netbox also raises a liability-reversal request (§7.2).
- **Customer cancel.** Cancel-deactivation requires `USER_DEACTIVATION_REQUEST` and is then processed as a rescue (as if from an admin rescue), so it does cancel the TAS task through the chain above.
- **No time limit on rescue.** The P77 gate that used to end rescue eligibility has been removed. Because nothing moves a recovered connection to DEACTIVATED (§4.3), it stays rescue-eligible indefinitely.
- **Technician rebind.** A Technician binding the Netbox to a connection emits `DEVICE_RESCUED`, which stops the pickup.

### 9.4 Reassignment and escalation
- **No reassignment to another CSP** exists anywhere, including after the deadline or on exit.
- **No automatic escalation** exists: not at URGENT or OVERDUE, and not at `VERIFICATION_REJECTED_FINAL`, which is log-only. The only automatic closure is the Asset Custody 30-day LOST.
- **Blocked pickup** is a Wiom Ops correction for LOST or WRITTEN_OFF Netboxes whose connection is PENDING_DEACTIVATION.
  - **Checks, in order:** Netbox known → connection resolvable → connection PENDING_DEACTIVATION → custody LOST or WRITTEN_OFF → no existing task → customer match → CSP match → Netbox not RETURNED → still blocked.
  - **On confirm:** the Netbox is re-entered into CUSTOMER_RECOVERY_PENDING with a fresh recovery-pending timestamp, and a result check runs after `blocked-pickup-correction-window-minutes`. The custody-change event it emits says LOST or WRITTEN_OFF → **DEPLOYED** (§1.2).
  - **Result:** `RAISED`, `AWAITING_TASK` or `CORRECTED_BUT_NOT_RAISED`. The last one produces only a WARN log.
  - **What confirm leaves undone:** it does not arm its own 30-day timer (though the global sweep still reaches the Netbox, §4.1), reverse the loss charge, or add back to Netbox Risk Exposure.

### 9.5 Permissions
- **TAS commands.** Each command endpoint checks a specific Permit.io action on resource `NBREC_COMMAND`: `ACKNOWLEDGE_PICKUP`, `SUBMIT_PROOF`, `REPORT_UNABLE`, `DEVICE_RECOVERY_CONFIRMED`, `ASSIGN_TASK`. Which roles hold them is UNKNOWN. Separately, the allowed-actions list on task cards marks every action `"ANY"`; that is display metadata, not the enforcement.
- **Asset Custody recovery-confirmation endpoints.** Service-level permission only; no check that the named CSP holds the Netbox (§7.1).
- **Wiom Hub.**
  - NBREC screens: `CSP_ASSET_NETBOX_PICKUP_TICKET_LIST`, `_CHANGE_STATUS`, `_EVALUATE_TICKET`, `_TICKET_CONFIRM`.
  - Legacy screen: `PICKUP_TICKET_LIST` and `PICKUP_TICKET_CHANGE_STATUS`.
  - Customer tab: `CUSTOMER_MODULE_NET_BOX_RETURN_WAVE_LATE_FEE` and `_SEND_UPI_REMINDER`.
  - `CUSTOMER_MODULE_NET_BOX_RETURN_REQUEST` is defined but used on no control, so Wiom Hub has no "raise pickup" button.
- **Internal endpoints with no user JWT.** The internal NBREC and Blocked-pickup endpoints rely on network trust. The Blocked-pickup `operator_id` is self-asserted.

### 9.6 Rollout gates and flags

| Gate | Value | Effect |
|---|---|---|
| TAS `AWS_SCHEDULER_ENABLED` | **false in prod yml**, true in QA | When false, the URGENT, OVERDUE and verification-timeout timers are never created. Whether prod SSM or ECS overrides this is UNKNOWN. |
| Asset Custody `AWS_SCHEDULER_ENABLED` | **false in prod and QA yml** | When false, the 30-day recovery timeout and the Blocked-pickup result timer are never created. The timeout timer only triggers the global sweep endpoint (§4.1); no other scheduled caller of that sweep was found. |
| `version-gates.cancel-netbox-pickup-flow` | 3094 | Minimum customer app version for the chat cancel intent |
| `DEVICE_LOSS_GO_LIVE_CUTOFF_AT` (notification) and CSP `go_live_at` (Payment Settlement) | Parameter Store, no default / data | Suppress loss pushes; make pre-go-live dues NOT_COLLECTABLE, and hold dues uncollected while `go_live_at` is empty (§7.2) |
| Cohort, city or enrolled-CSP gates for NBREC | **none found** | — |

---

## 10. Configurable parameters

"Prod" means the value was read from an in-repo prod file. "SSM" means Parameter Store or Secrets Manager, not readable here. No NBREC parameter is registered in **SPR**, even though code comments call them "SPR-registered".

| Parameter | Default | Where configured | Effect |
|---|---|---|---|
| R15 offset | 15 days | Hard-coded (customer-java) | Plan end → automatic pickup |
| `ROUTER_PICKUP_DAYS_AFTER_EXPIRY` / plan `routerPickupDaysAfterExpiry` | 15 / per plan | Constant / plan data | Grace window for customer state and status only |
| `planExpiryTimeInSeconds` | 10 days (fallback) | customer-java | R15 is suppressed only when WgStatus is PAID |
| `recovery-max-window-seconds` (P_RECOVERY_MAX_WINDOW, Asset Custody) | 2,592,000 (30 days) | SSM | Time from CUSTOMER_RECOVERY_PENDING to LOST |
| `recovery-max-window-days` (Compensation) | 30 | Java only (no yml binding; applies unless a Parameter Store key with the matching name exists) | Payout SLA gate (skipped on the TAS path) |
| `recovery-window-seconds` (Asset Custody) | 604,800 (7 days) | SSM | **Not read** |
| `nbrec.parameters.recovery-window-days` | 7 | SSM (no yml default) | Task `deadline_at`; also hides the ₹50 reward display after it passes |
| `urgent-threshold-hours` | 120 | SSM | URGENT badge |
| `overdue-threshold-hours` | 168 | SSM | OVERDUE badge |
| `verification-timeout-hours` | 48 | SSM | Automatic photo rejection |
| `max-verification-attempts` | 2 | SSM | Photo submissions allowed; retry vs final rejection |
| `min/max-rejection-reason-length` | 10 / 500 | yml defaults | Wiom Ops manual reject (Hub UI only checks for non-blank) |
| `ES_NBREC_AUTO_CLOSE_HOURS` | 48 | SSM; gateway replaces 0 or null with 48 | **Display only**: "closes itself in {hours} hours"; nothing closes |
| `ES_NBREC_PICKUP_TERMINAL_RETENTION` | 30 days | yml | How long closed pickups stay in the group card |
| `nbrec.verification.provider-url` / api-key | localhost:8094 / "" | SSM | External photo verifier |
| `nbrec.photo-presign-ttl-seconds` (gateway) | 900 | env | Photo link lifetime in Wiom Hub |
| `customer-non-recovery-sd-deduction-paise` (Asset Custody) | **20000 (₹200), prod** | yml | ₹200 **display** on the task and the report-unable sheet |
| `deviceNonrecoveryChargePaise` (Compensation) | 20000 (₹200) | Java only (no yml binding; applies unless a Parameter Store key with the matching name exists) | ₹200 **actually charged**; also the NON_REPAIRABLE damage charge |
| `recovery-payout-amount-paise` (Compensation) | **None effective**: yml binds it with no fallback, so the Java 5000 never applies and startup fails if unset. Local config 5000 (₹50); gateway display fallback 5000 | SSM / env | CSP payout and reward display |
| `rate-card-version` | "v1.0" | env | Stamp on the ledger row only |
| `blocked-pickup-correction-window-minutes` | none; fails fast if unset (spec says 10, range 5–30) | SSM | Blocked-pickup result window |
| `nonrecovery-cool-off-days` (Payment Settlement) | 0 | SSM | Delay before ₹200 is chargeable |
| `custody-loss-cool-off-days` | 7 | SSM | Delay before a Path A charge |
| `loss-cadence-days-of-month` | 1, 16 (IST) | SSM | Settlement dates; must match Asset Custody's cadence |
| `sd-absolute-minimum-paise` | 2,000,000 (₹20,000) | yml | CSP Security Deposit top-up trigger |
| `recon-cycle-days` | 90 | yml | Display countdowns on dues |
| `tds-register-on-credit-event-enabled` / `tds-batch-enabled` | false / false | SSM | TDS on the recovery credit |
| `idle-threshold-days` | 7 fallback (local 30) | SSM | Carry-fee start |
| `carry-fee-hard-cap` | 25 fallback (local 1000) | SSM | Carry-fee cap and recall |
| `cadence-days-of-month` (carry fee) | 1, 16 | yml | Carry-fee start days |
| `missed-run-catchup-window-days` | 3 | yml | Maximum back-charge days |
| `CARRY_FEE_RATE_PAISE_PER_DAY` | prod UNKNOWN (local 0); yml binds it with no fallback, so it must be supplied | SSM | ₹ per carry-fee unit |
| `max-retrieval-window-days` (P20) | 30 | SSM | RETRIEVAL_PENDING → LOST |
| `write-off-window-days` | prod UNKNOWN (local 90) | SSM | RETRIEVAL_PENDING → WRITTEN_OFF |
| `LOSS_BAND1–4_RATE_PERCENT`, `DEVICE_FULL_COST_PAISE_{ONT,ROUTER}`, `custodyLossFloorPaise` | Bands and full costs: no default, startup fails if unset (local 100/80/60/20, 188800/106200); floor 30000 | SSM / Java | Path A pricing |
| `deviceFullCostPaise` and damage band rates (Compensation) | 150000 (₹1,500); 100/70/40/20% | Java | Damage cap for MINOR and REPAIRABLE (unreachable) |
| `ops.custody-loss.states` / `quote-validity` / `remark-max-length` | No default; startup fails if unset. Prod UNKNOWN. QA: IDLE, CUSTODIED, RETRIEVAL_PENDING / 300 s / 500 | SSM (`OPS_CUSTODY_LOSS_*`) | Wiom Ops mark-lost gates. Whether prod excludes CUSTOMER_RECOVERY_PENDING is not established. |
| `topup-grace-days` (Payment Settlement) | 14 | Java (no yml binding found) | Grace deadline on a CSP Security Deposit top-up request |
| Polygon `deposit_amount`, `pick_up_charge`, late-fee tiers, mapping type | data (UNKNOWN) | polygon service | Customer SD amounts |
| Polygon `auto_refund_days_from_expiry`, `self_drop_visible_days_expiry`, `partner_tat_expiry` | data | polygon service | **Read nowhere** |
| `MAX_PAYOUT_AMOUNT` | ₹500 | Hard-coded constant (payments-service) | Customer refund cap |
| `payment.payouts.verify-vpa.stubbed` | false in prod, true in QA | properties | UPI verify stub |
| `delayedArchivalDurationMinutes` | 30 | customer-java config | Customer archival after the Netbox is picked (legacy path) |
| `version-gates.cancel-netbox-pickup-flow` | 3094 | booking-service yml | Chat cancel intent |
| OCR attempt timeout | 7 s | Hard-coded (CSP app) | Per scan attempt |
| Text anti-fraud threshold (router-text check) | 25% of 27 patterns | Hard-coded (CSP app) | Scan acceptance |
| Report-unable "other" text | 3–200 characters | Hard-coded (CSP app) | Button enablement |
| Wiom Hub UPI reminder cooldown | 12 h | Browser localStorage | Not enforced by the server |
| `P76_PAUSE_MAX_DURATION` / `U2_MAX_DAYS` | 90 days / empty | CL Java / Exit yml | De-wired / inert |

---

## 11. Enums catalog

### 11.1 TAS (pickup task)

| Enum | Values |
|---|---|
| `CandidateState` | PENDING_PICKUP, IN_PROGRESS, PROOF_SUBMITTED (transient), VERIFICATION_PENDING, COMPLETED, CANCELLED, FAILED |
| `ReasonCode` | RECOVERY_TASK_ASSIGNED, PICKUP_ACKNOWLEDGED, PROOF_UPLOADED, VERIFICATION_IN_PROGRESS (never written), VERIFICATION_REJECTED_RETRY, VERIFICATION_REJECTED_FINAL, DEVICE_RECOVERED_VERIFIED, EXIT_ESCALATION, DEVICE_DECLARED_LOST, CSP_REPORTED_UNABLE, DEVICE_RESCUED |
| `CancellationReason` | EXIT_ESCALATION (dormant), SYSTEM_CANCELLED (never written), CSP_REPORTED_UNABLE, RESCUED |
| `FailureReason` | DEVICE_DECLARED_LOST |
| `VerificationStatus` | NONE, PENDING, APPROVED, REJECTED |
| `ThresholdState` | NORMAL, URGENT, OVERDUE |
| `AttentionType` | STATE_CHANGE, THRESHOLD_CROSSING, STRUCTURAL_REOPEN, OPERATIONAL (never written) |
| `AttentionReason` | RECOVERY_TASK_ASSIGNED, PICKUP_ACKNOWLEDGED, PROOF_SUBMITTED, VERIFICATION_REJECTED, DEADLINE_APPROACHING, DEADLINE_PASSED |
| `AssigneeType` | SELF, TEAM_MEMBER |
| `ReportUnableReasonCode` | CUSTOMER_UNREACHABLE, CUSTOMER_REFUSED, ADDRESS_NOT_FOUND, DEVICE_DAMAGED, OTHER (logged only, not stored) |
| `TaskFamily` / aggregation | NETBOX_PICKUP (also NETBOX_RETURN in the apps) / INDIVIDUAL only |
| Allowed CSP actions (each marked permission `"ANY"`) | PENDING_PICKUP: ACKNOWLEDGE_PICKUP, REPORT_UNABLE_TO_RECOVER · IN_PROGRESS: SUBMIT_FRONT_PHOTO, REPORT_UNABLE_TO_RECOVER; once verification attempts reach the maximum, SUBMIT_FRONT_PHOTO is removed and only REPORT_UNABLE_TO_RECOVER remains · PROOF_SUBMITTED, VERIFICATION_PENDING and terminal states: none |
| Scan logging | ScanFlow NBREC_PICKUP · MatchResult MATCH, NO_MATCH · MatchSource BARCODE, OCR, NONE · NoMatchReason NO_TEXT, ID_NOT_FOUND, LIST_MISMATCH, TEXT_VERIFY_FAILED, TIMEOUT |
| Gateway display states | PENDING_PICKUP, DELEGATED_NOT_STARTED, DELEGATED_IN_PROGRESS, DELEGATED_OVERDUE, IN_PROGRESS, PICKUP_OVERDUE, PROOF_SUBMITTED, VERIFICATION_PENDING, VERIFIED, RESOLVED, CANCELLED, FAILED |
| API error codes | CANDIDATE_NOT_FOUND (404), TERMINAL_STATE (409), VERIFICATION_ATTEMPTS_EXHAUSTED (409), CSP_MISMATCH (403), INVALID_CANDIDATE_STATE (400), INVALID_PHOTO_URL (400), INVALID_TRANSITION (422) |

### 11.2 Asset Custody and money

| Enum | Values |
|---|---|
| `CustodyStatus` | PENDING_CSP_RECEIPT, CUSTODIED, DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING, RECOVERY_HOLD, RETURNED, DAMAGED, LOST, WRITTEN_OFF, WIOM_INVENTORY (transient), REASSIGNED (transient). **In Netbox Risk Exposure:** CUSTODIED, DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING, RECOVERY_HOLD. |
| `RecoveryMethod` | CSP_PICKUP, CUSTOMER_RETURN, INTERNAL_TEAM, INTERNAL_TEAM_DIRECT, RETURNED_TO_WAREHOUSE. Paid: CSP_PICKUP, CUSTOMER_RETURN, RETURNED_TO_WAREHOUSE. |
| `lost_reason` | NOT_RECOVERED_FROM_CUSTOMER (Path B), CSP_CUSTODY_LOST, RETRIEVAL_TIMEOUT, OPS_MARKED_LOST (Path A). `PICKUP_FAILED` is recognised by the gateway but never written. |
| `LostActorType` | CSP, SYSTEM, OPS_USER (unset on report-unable) |
| `RetrievalInitiator` / `retrieval_reason` | CSP, SYSTEM / CUSTODIED_TIMEOUT, IDLE_CARRYFEE_CAP (EXIT_DURING_RECOVERY consumed by TAS, no producer) |
| `CarryFeeState` | WITHIN_THRESHOLD, PENDING_CADENCE, CARRY_FEE_ACTIVE, HARD_CAP_REACHED, PAUSED |
| `ConditionClassification` | FUNCTIONAL, DAMAGED (legacy), DAMAGE_MINOR, DAMAGE_REPAIRABLE, DAMAGE_NON_REPAIRABLE, LOST |
| `ClosingTrigger` / `OpeningTrigger` | RETURNED_BY_CSP, RETURNED_BY_3PL, DAMAGED, WRITTEN_OFF, TRANSFERRED_OUT, NEVER_RECEIVED / INITIAL, DISPATCH, RE_DISPATCH, TRANSFER_IN |
| `LiabilityDisposition` / `PhysicalOutcome` | RETURNED, LOST, DAMAGED, WRITTEN_OFF, NONE / RECOVERED_TO_WAREHOUSE, NOT_RECOVERED, TRANSFERRED |
| `AnomalyType` | NONE, CROSS_CSP_RETURN (never set), THREEPL_RECOVERY, THREEPL_ANOMALY, WRONGFUL_PICKUP |
| `ReversalKind` | CANCEL_BEFORE_CHARGE, CREDIT_SCHEDULED, LIABILITY_CLEARED |
| `CustodyOutcome` (scan) | NOT_FOUND_RETRY, NOT_FOUND_EXHAUSTED, BLOCKED_OTHER_CSP, ALREADY_IN_CUSTODY, HANDOFF, NOT_ACTIONABLE, CONFIRMABLE |
| `BlockedPickupOutcome` | NOT_RECOGNISED, NOT_ACTIONABLE, CLOSED_NOT_NEEDED, REFUSED, ELIGIBLE, AWAITING_TASK, RAISED, CORRECTED_BUT_NOT_RAISED |
| `BlockedPickupReason` | CUSTODY_NOT_TIED_TO_CONNECTION, CONNECTION_NOT_PENDING_DEACTIVATION, CUSTODY_STATE_NOT_LOST_OR_WRITTEN_OFF, PICKUP_TASK_ALREADY_EXISTS, CUSTOMER_MISMATCH, CSP_MISMATCH, DEVICE_ALREADY_BACK, CUSTOMER_PAID_AGAIN |
| `DeviceType` | ROUTER, ONT |
| Compensation | `EntitlementLedgerEntryType` RECOVERY_PAYOUT_CREDIT · `CreditType` RECOVERY_PAYOUT · `recovery_type` RECOVERY_PICKUP, RECOVERY_RETURN |
| Payment Settlement wallet | RECOVERY_PICKUP (never written, §15), RECOVERY_RETURN, LIABILITY_AUTO_ADJUST, LOSS_LIABILITY_REVERSAL_CREDIT, TAX_WITHHELD |
| Payment Settlement deposit ledger | SD_RECONCILIATION_DEDUCTION (reason RECONCILIATION_CUSTOMER_NONRECOVERY), LOSS_RECOVERY |
| Recoverable due | `loss_category` CUSTODY_LOSS, CUSTOMER_NONRECOVERY, DAMAGE, CARRY_FEE_OVERFLOW · status PENDING, SETTLED, REVERSED, NOT_COLLECTABLE, DISPUTED_PENDING_REVIEW, MANUAL_REVIEW_REQUIRED · `settlementSource` WALLET, FUTURE_PAYOUT, SD, LOSS_EXCESS |

### 11.3 Connection and Exit

| Enum | Values |
|---|---|
| CL `DeactivationReason` | CUSTOMER_CHOICE, RELOCATION, COST, SERVICE_DISSATISFACTION, OTHER, REQUEST_EXPIRED, USER_CANCELLATION, SYSTEM_DEACTIVATION, PAUSE_DURATION_EXCEEDED, RETRY_EXHAUSTION, WAREHOUSE_DEVICE_RETURN, CSP_CONFIRMED_CUSTODY. The customer path stores the string `USER_DEACTIVATION_REQUEST` instead, and never sends the "reason" values. |
| `deactivationSource` | USER_INITIATED, SYSTEM_INITIATED |
| Exit `SYSTEM_DEACTIVATION` reasons | ENFORCEMENT_TERMINAL_ACTION, EXIT_REALLOCATION_FAILURE, ZONE_SUPPLY_EXHAUSTED (inert) |

### 11.4 Customer side

| Enum | Values |
|---|---|
| `SecurityDepositStatus` (customer SD order) | CREATED, ROUTER_PICKED_BUT_NO_UPI, PROCESSING, SUCCESSFUL, FAILED, CLOSED. Exposed as ROUTER_REFUND_ORDER_CREATED/_PROCESSING/_FAILED/_COMPLETED. |
| customer-java `CustomerState` (ordinal) | ACTIVE=0, INACTIVE_GRACE=1, INACTIVE_PICKUP_PENDING=2, REMOVED=3, ACTIVE_PUTCREATED=4 |
| customer-java `CustomerStatus` | ACTIVE, GRACE, EXPIRED*, PICKUP_INITIATED*, PICKUP_COMPLETED*, ROUTER_REFUND_ORDER_CREATED/_PROCESSING/_FAILED/_COMPLETED, ROUTER_PICKED_BUT_NO_UPI, CLOSED (*never referenced) |
| Customer app status | ACTIVE, GRACE, ROUTER_REFUND_ORDER_CREATED/PROCESSING/FAILED/COMPLETED, UNKNOWN |
| Chat `CustomerWorkflowState` | ACTIVE_PRE_EXPIRY, ACTIVE_PUTCREATED, INACTIVE_POST_EXPIRY, INACTIVE_PICKUP_CREATED, REMOVED, UNKNOWN |
| `WgStatus` | PAID, DUE_ON, OVERDUE, OVERDUE_INTEREST, DISCONNECTED, REMOVED |
| `LateFeeWaiverCode` | INVALID_PHONE (never returned), USER_NOT_FOUND, NO_LATE_FEE, ALREADY_WAIVED, PAYMENT_IN_PROGRESS, PAYMENT_SUCCESSFUL, PAYMENT_FAILED, ORDER_CLOSED, plus literal INVALID_STATUS |
| Polygon mapping type | DEFAULT, OLD_CUSTOMER_CONFIG, NEW_CUSTOMER_CONFIG, MIGRATED_CUSTOMER_CONFIG |
| Dormant | `ReturnType` SELF_DROP, PICKUP; `RefundStatus` (empty) |

### 11.5 Legacy

| Enum | Values |
|---|---|
| Legacy pickup record status (Wiom Hub labels) | 0 TODO, 1 OPEN, 2 RESOLVED, 3 SEND TO WIOM |
| Legacy resolution types seen | ROUTER_PICKED, RECOVERED, CUSTOMER_RECOVERED |
| partner-slot `RouterVerificationStatus` | PENDING, REJECTED, APPROVED |
| Inventory state events | ToBePicked → TO_BE_PICKED_UP, CustomerRecovered → INSTALLED, RouterRecovered → IDLE, DeviceLost → LOST |
| `InventoryStatus` | NEW, IN_WAREHOUSE, IN_TRANSIT, IDLE, INSTALLED, TO_BE_PICKED_UP, LOST, RTO_INITIATED, DEFECTED, WRITTEN_OFF, SALE_TO_PARTNER |

---

## 12. Notifications and communications

### 12.1 To the CSP (csp-notification-service → CleverTap; copy lives in CleverTap and is UNKNOWN)

| Source event | CleverTap event | Recipients | Notes |
|---|---|---|---|
| `ES_NBREC_CANDIDATE_CREATED` | `pickup_task_created` | OWNER, MANAGER_PLUS, MANAGER | Page `PICKUP_TASK_DRILLDOWN` |
| `ES_NBREC_TASK_ASSIGNED` | `pickup_task_assigned` | The assigned Technician only | TEAM_MEMBER only; delivery is UNKNOWN (§5.3) |
| `COMP_RECOVERY_PAYOUT_ISSUED` | `compensation_pickup_credit_issued` + `wallet_credit_posted` | OWNER, MANAGER_PLUS | Only `credit_type=RECOVERY_PICKUP`; page `BELIEF_BREAK_PICKUP_50` |
| `DEVICE_LOSS_SETTLEMENT_EXECUTED` (`CUSTOMER_NONRECOVERY`) | `device_loss_sd_deducted` | OWNER, MANAGER_PLUS, MANAGER | **Bypasses DND**; go-live cutoff applies |
| `DEVICE_CUSTODY_RECONFIRMED` (a LOST Netbox found) | `device_recovered_no_refund` / `device_recovered_wallet_refund_scheduled` / `device_recovered_sd_refund_scheduled` (`pn_type=DEVICE_PICKUP_FAILED_SD_DEDUCTED`) | OWNER, MANAGER_PLUS, MANAGER | Chosen by `reversalKind` and `lost_reason` |
| `DEVICE_LOSS_SETTLEMENT_EXECUTED` (`CUSTODY_LOSS`, Path A, e.g. a CSP loss declaration from CUSTOMER_RECOVERY_PENDING) | `device_loss_wallet_deducted_batch` | OWNER, MANAGER_PLUS | **Bypasses DND**; go-live cutoff applies |
| `SD_TOPUP_REQUIRED` (a ₹200 deduction would take the CSP Security Deposit below the minimum, §7.2) | `sd_topup_required` | OWNER, MANAGER_PLUS | Repeats on every cadence attempt while the shortfall lasts |
| `SD_MINIMUM_BREACH_EXECUTED` (the top-up grace expired) | `sd_minimum_breach_executed` | OWNER, MANAGER_PLUS | — |
| `CUSTODY_CARRY_FEE_ACCRUED` (a recovered Netbox left idle) | `custody_carry_fee_accrued` | OWNER, MANAGER_PLUS | — |

`MANAGER` is therefore excluded from more than the payout push. The go-live cutoff `DEVICE_LOSS_GO_LIVE_CUTOFF_AT` has no default and must be set in Parameter Store.

- **Events with no push.** Acknowledged, proof submitted, verification approved or rejected, URGENT, OVERDUE, completed, cancelled, failed. The URGENT and OVERDUE timers only bump the in-app attention counter and the timeline.
- **Masked calling.** ivr-service `/es-nbrec-task-assigned` updates the masked-calling contact: the CSP for SELF, the Technician for TEAM_MEMBER. How the subscription is wired is UNKNOWN.

### 12.2 To the customer (message orchestrator workflows; templates and channels UNKNOWN)

| Workflow | When |
|---|---|
| `router_return_requested` | Chat intent `createNetboxPickup` |
| `router_pickup_ticket_created` | New order, home pickup, no UPI ID (the `nextSlabExpiryDate` variable is wrongly set to the current slab date) |
| `router_pickup_upi_submitted_self_drop` | Self-drop chosen (the same `nextSlabExpiryDate` bug: it is set from the current slab date) |
| `router_pickup_upi_submitted_pickup_requested` | Home pickup with UPI ID. The "late fee ≤ 0" check applies only when an existing order is updated; on a new order it is sent without a late-fee check. |
| `router_pickup_upi_submitted_late` | UPI ID present and late fee > 0. On a new order this effectively never fires, because the fee at creation is computed at day 0 (§7.4). |
| `router_pickup_no_action_slab_change` | Late-fee slab changed, no UPI ID |
| `router_pickup_resolved_upi_missing` | Netbox picked, no UPI ID |
| `removed_check_deposit_refund_status` | UPI ID added after pickup |
| `router_pickup_ticket_resolved` | Payout accepted by payments-service |
| `router_refund_completed` | Payout succeeded |
| `customer_care_triggered_addUPIID` | Wiom Hub "Send UPI reminder" |
| `cancel_netbox_pickup_plan_active` / `_inactive` | Customer cancelled the return |
| `router_pickup_self_drop_locations_shown` / `router_pickup_keep_router_selected` | Chat CTAs "where to submit" / "don't return" |
| `renewal_post_expiry_r11/r15/r16/r19_{new,old}_user` | PayG post-expiry messages quoting an expected refund. The R16 and R19 late fee is computed by **days after expiry**, unlike the order (§7.4). These create no pickups. |

No message is sent on payout `FAILED`.

---

## 13. Events

| Event | Producer → consumers | Meaning |
|---|---|---|
| `NEW_ROUTER_PICKUP_TICKET` (Azure Service Bus queue `ticket`) | customer-java → legacy ticket service | Create the legacy pickup record |
| `CUSTOMER_RECHARGED_V2` (queue `ticket`) | customer-java → legacy ticket service | Close the pickup record (recharge or cancel) |
| `ticket.created.pickup-netbox` (RabbitMQ `prod.ticketjava.topic`) | ticket-service-java (UNKNOWN) → customer-java | Legacy pickup created; customer-java re-runs its pickup routine |
| `CUSTOMER_CLOSE_TICKET` (`ROUTER_PICKED`) | tickets-service-net → customer-java | Netbox picked (legacy): free the Netbox, mark the customer REMOVED, archive, trigger the refund |
| `CUSTOMER_DEACTIVATION_REQUEST` (HTTP) | customer-java → Connection Lifecycle | Move the connection to PENDING_DEACTIVATION |
| `SYSTEM_DEACTIVATION` | Exit OS → Connection Lifecycle | Deactivate all connections of an exiting CSP |
| `CL_DEACTIVATION_INITIATED` | Connection Lifecycle → Asset Custody, TAS (install), CAEO, Capacity Coverage, Visibility, Demand Allocation (state tracking only) | Deactivation begun |
| `CL_CONNECTION_RESCUED` / `CL_CONNECTION_ACTIVATED` | Connection Lifecycle → Asset Custody | Rescue (including customer cancel) or recharge; Netbox back to DEPLOYED. A rescue always emits `CL_CONNECTION_RESCUED`, and adds `CL_CONNECTION_ACTIVATED` only when the connection returns to ACTIVE. |
| `DEACTIVATION_COMPLETE` | **No producer found** → Connection Lifecycle | The only remaining route from PENDING_DEACTIVATION to DEACTIVATED after a recovery (§4.3) |
| `CUSTODY_STATE_CHANGED` | Asset Custody → TAS, Compensation, others | Every custody transition. LOST (`NOT_RECOVERED_FROM_CUSTOMER`) fails the task and prices ₹200; RETURNED completes the task. Two emitters misreport the from/to states: Blocked-pickup confirm reports LOST/WRITTEN_OFF → DEPLOYED (§1.2), and accept-customer-return reports DEPLOYED → IDLE (§8). |
| `DEVICE_ENTERED_CUSTOMER_RECOVERY` | Asset Custody → TAS | Create the pickup task (carries `sd_deduction_display`) |
| `ES_NBREC_CANDIDATE_CREATED` | TAS → notification | Pickup task created |
| `ES_NBREC_PICKUP_ACKNOWLEDGED`, `ES_NBREC_PROOF_SUBMITTED`, `ES_NBREC_VERIFICATION_APPROVED`, `ES_NBREC_VERIFICATION_REJECTED`, `ES_NBREC_CANDIDATE_COMPLETED`, `ES_NBREC_CANDIDATE_FAILED` | TAS → **no consumer found** | Lifecycle signals |
| `ES_NBREC_TASK_ASSIGNED` | TAS → notification (delivery UNKNOWN) | Assignment |
| `ES_NBREC_CANDIDATE_CANCELLED` | TAS → Asset Custody | Only `CSP_REPORTED_UNABLE` acts: Netbox goes LOST |
| `ES_NBREC_DEVICE_RECOVERY_CONFIRMED` | TAS → Asset Custody | CSP pickup confirmed: Netbox goes IDLE. TAS also re-emits it after Asset Custody-driven closures, and Asset Custody rejects the echo. |
| `DEVICE_RECOVERY_CONFIRMED` | Asset Custody → Compensation, TAS | Payout evaluation; task close |
| `DEVICE_RESCUED` | Asset Custody → TAS | Cancel the task (`RESCUED`) |
| `COMP_RECOVERY_PAYOUT_ISSUED` | Compensation → Payment Settlement, notification | ₹50 credit instruction |
| `COMP_DEVICE_LOSS_LIABILITY` | Compensation → Payment Settlement | ₹200 (or Path A) liability |
| `DEVICE_LOSS_SETTLEMENT_EXECUTED`, `SD_TOPUP_REQUIRED` | Payment Settlement → notification | Deduction collected; CSP Security Deposit below minimum |
| `CUSTODY_LOSS_LIABILITY_REVERSAL_REQUESTED`, `DEVICE_CUSTODY_RECONFIRMED` | Asset Custody → Payment Settlement (and Connection Lifecycle for the latter) | Reverse the loss charge; Netbox found |
| `ASSET_CUSTODY_DEVICE_RETURNED` | Asset Custody → Connection Lifecycle | Warehouse return; deactivate the connection |
| `CUSTODY_CARRY_FEE_ACCRUED` | Asset Custody → Compensation | Carry-fee units, becoming CARRY_FEE_DEBIT |
| `inventory.device.returned` | inventory-service → bridge → Asset Custody confirm-return | Warehouse return |
| `payout.events.customer` (SUCCESS / FAILED) | payments-service → customer-java → customer profile service | Customer refund result |

---

## 14. Parallel and legacy paths

### 14.1 One trigger creates up to four records

The customer-java pickup routine creates two of these directly: the legacy ticket-service record and the Connection Lifecycle deactivation. That deactivation then leads to the Asset Custody custody change and the TAS pickup task. Separately, the legacy chain appears to create its own task-service task, inventory `TO_BE_PICKED_UP` status and partner-slot photo verification. Whether that legacy chain is still live end to end is UNKNOWN; no scanned app calls partner-slot. **No code reconciles any of these records.**

### 14.2 Which record drives which surface

| Surface | Driven by |
|---|---|
| Customer state and chat state | Legacy record |
| Wiom Hub customer "Net Box Return Requests" tab | Legacy record + customer SD order (never NBREC) |
| Customer cancel eligibility | Legacy record |
| Wiom Hub "Pickup Tickets" | partner-slot (legacy photo verification, max 2 attempts) |
| CSP app, the Technician's app, Wiom Hub "Netbox Pickup Tickets", CSP payout and penalty | NBREC (TAS + Asset Custody) |

Approving on one Wiom Hub screen does not affect the other.

### 14.3 Where the customer SD refund trigger comes from

There are two candidate routes:
1. **Legacy.** The pickup record closes with `ROUTER_PICKED`. That happens when the task side reports `ROUTER_RECOVERED`, when Kapture sends `Router_Picked`, or when `CLOSE_ALL_TICKETS` closes every open record for a NAS. customer-java then frees the Netbox, marks the customer REMOVED, archives after 30 minutes, and triggers the refund.
2. **NBREC.** `POST /RouterPickup/ProcessRouterPicked` has fields that mirror `ES_NBREC_DEVICE_RECOVERY_CONFIRMED`, and it does the same steps. **No caller was found.**

If only the legacy route fires, an NBREC-only recovery would neither refund the customer nor mark them REMOVED. This is UNKNOWN (§17).

Two further ways the legacy route fails to trigger a refund:
- If the NAS lookup returns nothing, the refund is skipped.
- A legacy record older than 50 days is auto-closed as `RECOVERED`, not `ROUTER_PICKED`, so it triggers no refund.

### 14.4 Customer exit or archival

- The Wiom Hub copy asks the user to ensure the Netbox has been collected, but the backend does not check this.
- Archival sends a `USER_CANCELLATION` with a random connection id, which Connection Lifecycle ignores for ACTIVE connections.
- The Netbox is then marked free in the remote system.
- No recovery starts.

---

## 15. Known gaps, inconsistencies and dormant features

### 15.1 Behaviour that may not be running in production
1. The TAS and Asset Custody schedulers are **off in the prod yml**. If that holds in production, the URGENT, OVERDUE, verification-timeout and 30-day LOST timers never fire. Photo-path tasks would then wait for verification indefinitely, and Netboxes could sit in CUSTOMER_RECOVERY_PENDING with no ₹200 charge. (When the 30-day timer does fire, it sweeps every overdue Netbox, not only its own, §4.1.)
2. The external photo verifier's URL defaults to localhost. According to a code comment, 100% of historical rejections came with no reason.

### 15.2 Flow defects (code-derived)
3. **Photo path deadlocks.**
   - An automated APPROVED leaves the task in VERIFICATION_PENDING and blocks the Wiom Ops override.
   - After `VERIFICATION_REJECTED_FINAL` the only action left is report-unable (which costs ₹200). Wiom Hub has no action and nothing escalates.
4. The **OCR proof is a 1×1 blank image**. GPS and the OCR flag are never sent.
5. The report-unable **reason code is dropped** (and for the Technician's app nothing about the reason is stored). The copy says "Wiom will work on it", but the Netbox is marked LOST immediately.
6. "Return to Wiom" is hidden in delegated and overdue display states.
7. A CSP loss declaration from CUSTOMER_RECOVERY_PENDING is priced under Path A (age band, from the wallet) instead of ₹200. The task and the 30-day timer stay active.
8. Accept-customer-return from CUSTOMER_RECOVERY_PENDING skips the payout, the task close and the timer cancel. It leaves the recovery-pending timestamp set, and reports the move as DEPLOYED → IDLE, a transition the state machine forbids. From DEPLOYED it fails, because that transition edge was removed.
9. **`selfDrop` is not passed to the CSP.** A CSP pickup task is created even when the customer chose self-drop.
10. **R15 is recorded as `USER_DEACTIVATION_REQUEST`**, so a system pickup looks user-initiated and can be cancelled or rescued. The customer-java comment claiming "system-raised → 422" cannot trigger.
11. **R15 double-fires** for customers with a deposit. R15 also has no "already returned" check and ignores `holdTill`.
12. Recoveries silently produce no CSP task in these cases: `UNLINKED_SIGNAL`, non-DEPLOYED custody, no ACTIVE or PAUSED connection, or multiple connections.
13. The URGENT and OVERDUE timers are anchored at TAS processing time, while `deadline_at` is anchored at entry. They drift apart if event delivery is delayed.
14. **Exit during recovery.** The exit retrieval request fails for a Netbox already in CUSTOMER_RECOVERY_PENDING (no edge to RETRIEVAL_PENDING), and `EXIT_DURING_RECOVERY` is never set, so the TAS task stays with the exiting CSP.
15. **Recovered connections never finish deactivating.** After a recovery, the connection stays PENDING_DEACTIVATION indefinitely and rescue-eligible: P77 is de-wired and nothing produces `DEACTIVATION_COMPLETE` (§4.3).
16. **The home card contradicts the detail screen.** A fresh self-assigned task is counted as "assign it". A finally rejected task is told to "resend photos". The card uses a deadline fallback for "overdue" that the per-task display state does not (§5.1).
17. **Blocked-pickup confirm misreports its custody change** as LOST/WRITTEN_OFF → DEPLOYED; no consumer sees the Netbox re-enter CUSTOMER_RECOVERY_PENDING.

### 15.3 Money defects
18. **Payout SLA gate never runs** on the TAS path (null timestamp).
19. **All payouts are labelled `RECOVERY_RETURN`** in the wallet ledger.
20. **The reward display disappears at 7 days**, but the payout remains earnable for 30 days.
21. **The ₹50 "added to your wallet" message is hard-coded** and shown before Compensation decides. The RESOLVED banner never shows an amount.
22. **The displayed ₹200 and the charged ₹200 come from different parameters.** The charged one also prices NON_REPAIRABLE damage.
23. **A 3PL warehouse return still pays the CSP ₹50.**
24. **A Blocked-pickup correction does not reverse an earlier ₹200.** It also does not arm its own 30-day timer, and does not add back to Netbox Risk Exposure.
25. **Write-off moves ₹0.** The write-off sweep cannot fire under local windows.
26. **The recovery-confirmation endpoints trust the caller.** Any recovery method is accepted, including paid ones, and the ₹50 goes to whichever CSP the request names, with no check against the custody record (§7.1).
27. **A ₹200 taken from the CSP Security Deposit is refunded to the wallet** when the CSP later scans the LOST Netbox, and the refund is first swept by carry-fee overflow and liability auto-adjust (§7.2).
28. **Path A is free for an unknown device type**, and a missing commissioning date prices at the highest band (§7.3).
29. **Collection edge cases.** `SD_TOPUP_REQUIRED` repeats on every failed cadence attempt. Dues are never collected while a CSP has no `go_live_at`, and are not collected during exit (§7.2).

### 15.4 Customer SD refund defects
30. **The ₹500 payout cap** blocks every refund above ₹500, and there is no split payout.
31. **A synchronous payout failure is rolled back**, not saved as FAILED; on the add-UPI-later path the new UPI ID is rolled back too. **Retries can hang in PROCESSING**, resubmitting a UPI ID does not retry, and there is no retry path.
32. **Recharge forfeits a refund already due** (`ROUTER_PICKED_BUT_NO_UPI`, `FAILED`). A payout result arriving after the order is closed reopens it as SUCCESSFUL or FAILED.
33. **The late-fee day basis differs** between the order (days since order creation) and the PayG messages (days since expiry).
34. **Customer app display errors**: the "full refund" copy for self-drop, the pickup summary arithmetic, and `addupipage` flipping the order to self-drop.
35. **A plan-inactive cancel leaves everything open.**
36. **The payout event's `amount` is off by 100×.** customer-java ignores the field, so there is no effect today.
37. **Customer workflow variable bugs.** `nextSlabExpiryDate` is set to the current slab date in both `router_pickup_ticket_created` and `router_pickup_upi_submitted_self_drop`. The late-fee workflow never fires on a new order (§12.2).

### 15.5 Dormant, unused or unreachable
38. R25, P76 and U2 do not run. The internal-recovery endpoint (intended for `CUSTOMER_RETURN` and `INTERNAL_TEAM*`) has no caller. `late-recover`, `handover-late` and damage classification have no caller. The polygon fields `auto_refund_days_from_expiry`, `self_drop_visible_days_expiry` and `partner_tat_expiry` are read nowhere.
39. These are commented out: the full NBREC detail screen, the attempt footnote, the assignee-aware proof guard, and the same-run carry-fee cap recall.
40. The PLATFORM_TAKEOVER feed line is not built. Auto-close is copy only. The older `pickup_flow` has a fake OTP and discards the condition answers.
41. Customer profile service has dormant RabbitMQ recovery events (`RouterRecoveryEvent`, `RouterRecoveryResolvedEvent`).

### 15.6 Wiom Hub mismatches
42. The Hub state filter lacks PENDING_PICKUP, PROOF_SUBMITTED and VERIFICATION_PENDING.
43. The Hub reject dialog does not enforce the 10-character minimum.
44. The waive button is hidden when the refund total is ≤ 0.

### 15.7 SPEC-ONLY divergences
- **Lapse to deactivation.** The Connection Lifecycle OS names P76 (90 days paused) as the normal lapse-to-deactivation path, and Exit OS says U2 connections auto-deactivate. In code, R15 is the only live automatic trigger.
- **The customer deactivation event.** `CUSTOMER_DEACTIVATION_REQUEST`, keyed by customer id, appears in no LOCKED OS.
- **Where the NBREC thresholds live.** The PRD puts them (for example `P_NBREC_MAX_VERIFICATION_ATTEMPTS`) and P_RECOVERY_PAYOUT in **SPR**. The code reads them from env and Parameter Store.
- **Attempts exhausted.** The PRD escalates to Wiom Ops; the code only logs.
- **Proof submission.** The PRD requires latitude, longitude and `is_ocr_verified`; the app sends none of them.
- **Reason text for OTHER.** The PRD requires at least 3 characters on the server; the server dropped the rule, and only the client enforces it.
- **Reassignment.** The PRD's "ops-driven reassignment" is not implemented.
- **Methods that earn a payout.** The Compensation OS pays only `CSP_PICKUP` and `CUSTOMER_RETURN`. The code also pays `RETURNED_TO_WAREHOUSE`.
- **Write-off.** The Asset Custody PRD says Payment OS applies a deposit offset. The code applies zero.

---

## 16. Levers for optimisation

Each lever is something the code already exposes. The "Affects" column is derived from the sections above; this is not a list of recommendations.

| Lever | Affects |
|---|---|
| R15 offset (hard-coded 15 days) and the WgStatus PAID window | How soon after expiry a Netbox recovery starts. The customer's grace experience. The customer SD late-fee clock, which runs from order creation. |
| Whether R15 is recorded as a user or system deactivation | Rescue and cancel eligibility. CSP-side analytics on why the recovery happened. |
| Passing `selfDrop` or the method to the CSP platform | Whether a CSP pickup task is created for self-drop. The pickup-charge basis. Which surface a walk-in return is recorded on. |
| `recovery-window-days` (7), `urgent-threshold-hours` (120), `overdue-threshold-hours` (168) | The CSP's displayed deadline, the badge timing, and **when the ₹50 reward stops being displayed**. |
| TAS and Asset Custody `AWS_SCHEDULER_ENABLED`, or an external sweep | Whether any time-based consequence happens at all. |
| `recovery-max-window-seconds` (30 days), with Compensation's `recovery-max-window-days` | When a Netbox becomes LOST, the ₹200 charge, and the end of payout eligibility. The two must move together. |
| `recovery-payout-amount-paise` (₹50) | CSP incentive to recover. Shown in the app and the push. The "₹50" is also hard-coded in app fallbacks and the push campaign name. |
| `deviceNonrecoveryChargePaise` and `customer-non-recovery-sd-deduction-paise` (₹200) | CSP penalty, charged and displayed separately. Change both together. |
| `nonrecovery-cool-off-days`, `loss-cadence-days-of-month`, `sd-absolute-minimum-paise` | When the ₹200 is collected, and CSP Security Deposit top-up pressure. |
| Report-unable semantics (LOST immediately, reason dropped) | CSP penalty exposure for customer-caused failure (refused or unreachable), which bears on "Risk follows control". Whether Wiom follows up. |
| `max-verification-attempts` (2), `verification-timeout-hours` (48), verifier behaviour, Wiom Ops approve | Photo-path completion rate and deadlocks. |
| OCR thresholds (7 s, 25% text match, barcode first) | Scan success rate vs fraud resistance. Whether the photo fallback is needed. |
| Cross-CSP reassignment (none today) and escalation (none) | What happens to pickups a CSP cannot or will not do, including on CSP exit. |
| Carry fee: `idle-threshold-days`, `carry-fee-hard-cap`, rate, cadence | Cost to the CSP of holding a recovered Netbox. The speed of return to the warehouse. |
| Customer SD: polygon deposit, pickup charge, late-fee tiers, `MAX_PAYOUT_AMOUNT` (₹500) | Refund amount, and whether it can be paid at all. |
| Recharge-closes-order rule; no UPI reminder schedule; no payout retry | Refunds forfeited or stuck. Customer trust. "Value is never silently absorbed". |
| The "Netbox picked" trigger (legacy close vs `ProcessRouterPicked`) | Whether and when the customer is refunded, marked REMOVED and archived after an NBREC recovery. |
| Unifying the legacy record with NBREC state | What the customer, Wiom Hub users and the CSP each see. Cancel eligibility. |
| Blocked-pickup rules and window | Coverage of the "LOST but still recoverable" cases. |
| A connection finaliser after recovery (P77 is de-wired; no `DEACTIVATION_COMPLETE` producer) | Whether recovered connections ever reach DEACTIVATED, and how long they stay rescue-eligible. |

---

## 17. Open questions

1. **Prod scheduler flags.** Do prod values override `AWS_SCHEDULER_ENABLED=false` for TAS and for Asset Custody? Does any external cron call the Asset Custody sweeps? The sweeps are customer-recovery-timeout, carry-fee accrual, retrieval-lost, write-off and custodied recall.
2. **TAS prod values.** What are the prod values of `RECOVERY_WINDOW_DAYS`, `URGENT_THRESHOLD_HOURS`, `OVERDUE_THRESHOLD_HOURS`, `VERIFICATION_TIMEOUT_HOURS`, `MAX_VERIFICATION_ATTEMPTS`, `ES_NBREC_AUTO_CLOSE_HOURS` and `VERIFICATION_PROVIDER_URL`?
3. **Asset Custody prod values.** What are the prod values of `RECOVERY_MAX_WINDOW_SECONDS`, `BLOCKED_PICKUP_CORRECTION_WINDOW_MINUTES`, idle threshold, carry-fee cap, max retrieval window, write-off window, `device-value`, and the Wiom Ops loss states (`OPS_CUSTODY_LOSS_*`, which have no default; in particular, does prod exclude CUSTOMER_RECOVERY_PENDING)?
4. **Compensation prod values.** What are the prod values of `RECOVERY_PAYOUT_AMOUNT_PAISE`, the carry-fee rate, the band rates and the full costs? Does any Parameter Store key override `recovery-max-window-days` or `device-nonrecovery-charge-paise`?
5. **Payment Settlement prod values.** What are the prod values of `NONRECOVERY_COOL_OFF_DAYS`, `LOSS_CADENCE_DAYS_OF_MONTH`, the two TDS flags and `DEVICE_LOSS_GO_LIVE_CUTOFF_AT` (no default)? How many CSPs have no `go_live_at`, so that their ₹200 dues are never collected?
6. **NBREC to customer refund.** Who calls customer-java `POST /RouterPickup/ProcessRouterPicked`? After an NBREC-only recovery, is the customer ever refunded, marked REMOVED and archived?
7. **Legacy chain.** Is the legacy chain still live end to end in prod: ticket service → task service → partner-slot → Wiom Hub "Pickup Tickets"? Who creates the partner-slot verification attempts? Who sends `ROUTER_RECOVERED`, and who publishes the inventory `router_pickup` events?
8. **Pickup-created event loop.** Who produces `ticket.created.pickup-netbox`? Can it loop with `NEW_ROUTER_PICKUP_TICKET`?
9. **`CLOSE_ALL_TICKETS`.** Who sends it? It closes every open record as `ROUTER_PICKED` and triggers refunds with no physical recovery.
10. **R15 connection state.** At plan end + 15 days, is the customer's Connection Lifecycle connection still ACTIVE or PAUSED? If it is not, does the automatic path reach a CSP at all?
11. **Missing tasks.** How many Netboxes lack a linked custody record (`UNLINKED_SIGNAL`) or are not DEPLOYED at deactivation?
12. **Retries.** How does the routing registry retry on `UNLINKED_SIGNAL`, and on Asset Custody's rejection of TAS's echoed `ES_NBREC_DEVICE_RECOVERY_CONFIRMED`?
13. **R15 as a user deactivation.** Is recording R15 pickups as `USER_DEACTIVATION_REQUEST` / `USER_INITIATED` deliberate?
14. **Self-drop on the CSP side.** Is it intended that `selfDrop` never reaches the CSP platform? Where does a self-dropped Netbox physically go ("Wiom Care Center" in the copy, but the CSP's address is stored)? How should the CSP record it?
15. **Customer cancel.** (The active-plan cancel is now settled from code: it is processed as a rescue and cancels the TAS task, §9.3.) Is it intended that a plan-inactive cancel leaves the order, the legacy record and the pickup open? Is it intended that a cancelled or rescued connection lands in PAUSED when no recharge window is open?
16. **Live CSP completion flow.** Which CSP app completion flow is live in production? Two readings disagree on whether `pickup_flow` / `DevicePickupFlow` completion calls device-recovery-confirmed or accept-customer-return. Is the "NetBox" tab "Accept Return" fallback reachable for Netboxes that have a pickup task?
17. **Connection end state.** Code shows nothing moves a recovered connection from PENDING_DEACTIVATION to DEACTIVATED (P77 de-wired, no `DEACTIVATION_COMPLETE` producer), so it stays rescue-eligible indefinitely. Is that intended, and is a replacement finaliser planned? Do the `ASSET_CUSTODY_DEVICE_RETURNED` or `DEVICE_CUSTODY_RECONFIRMED` routes close it in practice?
18. **Photo verifier.** Is the external photo verifier live? Who operates it? In practice, is every photo-path completion a Wiom Ops manual approval? How many tasks are stuck APPROVED in VERIFICATION_PENDING?
19. **Final rejection follow-up.** What is the "Wiom follow-up" after `VERIFICATION_REJECTED_FINAL`, and who does it? Should the home card keep telling the CSP to "resend photos" in that state?
20. **Blank OCR proof.** Is the 1×1 OCR proof image intended? What proof, if any, does Wiom rely on for the fast path?
21. **Report-unable outcomes.** Should a report-unable for customer-caused reasons (refused, unreachable) cost the CSP ₹200 immediately? Should the reason code be persisted? Should any outcome reach the customer's refund or the customer's state?
22. **Ledger label bug.** Does prod wallet data confirm that no `RECOVERY_PICKUP` rows are written (the label bug)?
23. **3PL returns.** Should a 3PL warehouse return of a CUSTOMER_RECOVERY_PENDING Netbox pay the CSP ₹50?
24. **Reward window.** Should the ₹50 remain earnable between day 7 and day 30, and should the app keep showing it during that time?
25. **Blocked-pickup reversal.** Is an earlier ₹200 reversed, manually or otherwise, after a Blocked-pickup correction? Do any consumers of the custody-change event mis-track the Netbox because the correction is reported as a move to DEPLOYED?
26. **Loss declaration pricing.** Is a CSP loss declaration from CUSTOMER_RECOVERY_PENDING meant to be priced under Path A and to leave the task open?
27. **Payout gates.** Should the recovery payout be gated by enforcement posture, fraud hold or exit state?
28. **Exit handover.** On CSP exit, should pending pickups move to another CSP? The `EXIT_ESCALATION` path is dormant, and the exit retrieval request fails for Netboxes already in CUSTOMER_RECOVERY_PENDING. Should ₹200 dues stay uncollected while the CSP's wallet is SETTLING?
29. **Customer SD values.** What are the live values for deposit, pickup charge and late-fee tiers? Are any deposits above ₹500, which the payout cap blocks? Were the tiers written as days since order creation or days since expiry?
30. **Payout failures.** Code shows a synchronous payout failure is rolled back (order left in its earlier state, a newly added UPI ID discarded). How many orders are stuck in PROCESSING or in that rolled-back state? Is any manual re-drive process used? Is a late payout result reopening a CLOSED order observed in data?
31. **Recharge forfeiting refunds.** Is closing a `ROUTER_PICKED_BUT_NO_UPI` or `FAILED` order on recharge meant to forfeit the refund?
32. **`addupipage` self-drop.** Is it intended that `addupipage` sends `selfDrop=true` for ACTIVE or GRACE customers, which removes the pickup charge?
33. **Unread polygon fields.** Are automatic refunds without a UPI ID, a self-drop visibility window, or a CSP turnaround time planned? The polygon fields for them exist but are read nowhere.
34. **Message copy.** What do the customer workflow templates and the CleverTap campaigns (`pickup_task_created`, `pickup_task_assigned`, `compensation_pickup_credit_issued`) actually say, and on which channels?
35. **CSP-side authorisation.** Which Permit.io roles hold the `NBREC_COMMAND` actions? Is the `cspId` in the path bound to the caller's own tenant?
36. **Technician's feed.** Does it show only the tasks assigned to that Technician? Is `ES_NBREC_TASK_ASSIGNED` actually delivered?
37. **Churned-connection lookups.** Does the IVR customer lookup (connection → customer → booking mobile) still resolve for a churned connection?
38. **Lapse triggers.** Are P76 (de-wired) and U2 (inert) intentionally off, leaving R15 as the only automatic lapse trigger? Is the dormant R25 `holdTill` path meant to return?
39. **Recovery-confirmation trust.** Which services can reach Asset Custody's recovery-confirmed and internal-recovery endpoints? Should they check that the named CSP holds the Netbox, and restrict the recovery method (internal recovery to `INTERNAL_TEAM*`)?
40. **Path A pricing gaps.** How many Netboxes have no device type or no configured full cost (so a Path A loss is free), or no commissioning date (so it prices at the highest band)?
41. **Where a reversed ₹200 goes.** Is it intended that a ₹200 taken from the CSP Security Deposit is refunded to the wallet (and swept by carry-fee overflow and auto-adjust) when the CSP scans the LOST Netbox, but back to the deposit on the rescue and recharge routes?

---

## Appendix A: Source map

Paths are relative to each repository root. CSP-platform services live under `csp-os-yaml/services/<service>/`. `NB/` = `csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/`.

| Section | Service | Key files |
|---|---|---|
| §3 Triggers (customer app) | CustomerApp-KOTLIN | `feature/renewal/.../navigation/RenewalNavGraph.kt`; `viewmodel/ManageViewModel.kt:87-97`; `viewmodel/RouterRecoveryUpiViewModel.kt:72-129`; `ui/RouterRecoveryScreen.kt`; `feature/chat/.../navigation/ChatNavGraph.kt:186-247`; `viewmodel/ChatViewModel.kt:2087-2185`; `core/model/.../RenewalModels.kt` |
| §3 Triggers (customer profile service) | customer-profile-service | `controller/SecurityDepositController.java:27-54`; `service/impl/SecurityDepositServiceImpl.java:69-332, 438+`; `validation/ValidationUtils.java:31-55`; `client/CustomerSecurityDepositClient.java` |
| §3 Triggers (customer-java) | customer-java | `service/impl/RouterPickupService.java:57-299`; `service/impl/InternetPlanProcessor.java:625-876`; `service/processor/CustomerEventR15Processor.java:50-93`, `R11`, `R25`; `service/impl/EventSchedulerService.java`; `controller/EventExecutionController.java`; `config/RabbitMQConsumerConfig.java:104-160`; `service/handler/ticket/RouterPickupTicketEventHandler.java` |
| §3 Chat intent | booking-service-java | `config/workflow/CustomerStateIntentWorkflowMapping.java:50,93`; `version-gates.yml:9` |
| §3.4–3.5 Connection Lifecycle, Exit | csp-connection-lifecycle-service, csp-exit-service | CL `application/impl/InboundEventProcessingServiceImpl.java:696-875, 1172-1218, 1417-1488, 1673-1688`; `ConnectionGuards.java`; `InboundEventProcessingServiceImpl.java:810-835` (exit fan-out states), `876-920` (T8 only via `DEACTIVATION_COMPLETE`), `1268-1354` (rescue: window branch, emits); `ConnectionRescueServiceImpl.java:30-60` (cancel = rescue); `api/InternalTaskController.java:65-87` (P77 de-wired); `ConnectionTimeoutScheduler.java:96-130`; `shared-libs/csp-event-contracts/.../DeactivationComplete.java` (contract only); Demand Allocation `resources/application.yml:244-246`; Exit `application/impl/ExitServiceImpl.java:179-183, 340-356, 758-872` |
| §4, §8 Custody | csp-asset-custody-service | `application/impl/InboundEventProcessingServiceImpl.java:46-113, 253-275 (exit retrieval), 600-716 (rescue vs activated mismatch), 860-914 (reversal, recovery confirm), 965-968`; `api/InboundEventController.java:145-168`; `api/dto/InternalRecoveryRequest.java`; `BlockedPickupCorrectionServiceImpl.java:73-125`; `infrastructure/config/OpsCustodyLossProperties.java:16-37`; `resources/application.yml:300-304`, `application-qa.yml:78-80`; `application/impl/CustodyStateServiceImpl.java` (304-499 warehouse; 604-695 sweeps; 991-1049 accept-return; 1302-1352 scan; 1549-1669 reconfirm (1597-1601 confirmLost emits only the reconfirm event); 1903-1944 timeout sweep; 1905-2041 timeout and recall; 2296-2472 cancel and revert); `domain/service/NetboxCustodyStateMachine.java`; `BlockedPickup*ServiceImpl.java`; `api/BatchTriggerController.java`; `infrastructure/config/AssetCustodyParameters.java`; `EventBridgeTaskScheduler.java`; `resources/application-prod.yml:15,58` |
| §4.2, §5 Pickup task | csp-tas-service | `NB/domain/model/*.java`; `NB/domain/service/CandidateStateMachine.java:66-102`, `CandidateGuards.java`, `NbrecCspActionableResolver.java`; `NB/application/impl/InboundEventProcessingServiceImpl.java:69-439`, `CandidateCommandServiceImpl.java:58-288`, `VerificationCallbackServiceImpl.java`, `ThresholdTimerServiceImpl.java`, `TasCandidatesServiceImpl.java:138-170` (allowed actions); `NB/api/CandidateCommandController.java:31-77` (permissions); `NB/api/dto/ReportUnableRequest.java:6-11`; `NB/infrastructure/config/NbrecParameters.java`; `NB/infrastructure/adapter/HttpVerificationProviderAdapter.java`; `NB/api/*Controller.java`; `resources/application.yml:78-96, 252-267, 457-483`; `application-prod.yml:35-40`; `db/migration/V013, V088` |
| §5 CSP app and gateway | wiom-csp-app, csp-gateway-service | App: `feature/home/.../ui/TaskDrilldownScreen.kt`, `drilldowns/pickup/PickupDrilldownContent.kt`, `drilldowns/netbox_recovery/NbrecOcrScanScreen.kt`, `viewmodel/HomeViewModel.kt` (1134-1175, 1930-1996, 3016-3090), `NbrecOcrViewModel.kt`, `NbrecPhotoViewModel.kt`, `ReportUnableSheet.kt`; `feature/pickup/.../scanner/*`, `PickupFlowViewModel.kt`; `feature/netbox/.../NetBoxViewModel.kt`, `AcceptReturnScreen.kt`; `app/src/main/assets/*labels*.json`. Gateway: `home/service/NbrecStateSynthesizer.java`, `NbrecRecoveryRewardEnricher.java`, `NbrecDetailsAutoCloseGuard.java`; `feed/service/HomeFeedService.java`, `NbrecBatchLineComposer.java`, `NbrecReasonComposer.java`; `home/controller/NbrecController.java`; `home/client/NbrecPickupCompensationClient.java`; `netbox/service/NetboxFacadeService.java`; `infra/controller/InternalNbrecController.java`; `ivrcalling/controller/IvrCallingController.java` |
| §5.7 Technician | Technician-App | `feature/home/.../netbox/NetboxDrilldownScreen.kt:276-352` (313-330 button keys; 281-284 report-unable with null text); `app/src/main/assets/netbox_recovery_labels_hi_en.json:94-100`; wiom-csp-app `app/src/main/assets/netbox_recovery_labels_hi_en.json:119`; `data/api/NbrecApiService.kt` |
| §7.1–7.2 CSP money | csp-compensation-service, csp-payment-settlement-service | Compensation: `application/impl/CompensationEventProcessingServiceImpl.java:496-497, 917-1207`; `domain/model/RecoveryMethod.java`; `infrastructure/config/CompensationParameters.java:67-155` (89-120 damage cost and bands, 152 non-recovery charge); `resources/application.yml:168-172` (payout and carry-fee rate bound with no fallback); `domain/service/CustodyLossPricingCalculator.java`; `api/LossValuationParamsController.java`. Payment Settlement: `application/impl/InboundEventProcessingServiceImpl.java:808-875, 920-1245` (991-1011 null go-live; 1111-1122 reconfirm refund to wallet; 1246-1248 SD refund); `WalletServiceImpl.java:788-925` (812-845 sweeps in applyCredit); `ReconciliationServiceImpl.java:170-260` (ordering, SETTLING skip, go-live hold and self-heal), `425-662` (535-559 top-up before deduction); `DepositServiceImpl.java`; `PaymentSettlementParameters.java`; `db/migration/V24, V37, V45, V50` |
| §7.3 Carry fee | csp-asset-custody-service | `CarryFeeAccrualServiceImpl.java:56-316`; `CarryFeeLifecycleServiceImpl.java`; `domain/service/CarryFeeStateMachine.java`, `CarryFeeEligibility.java` |
| §7.4 Customer SD refund | customer-profile-service, customer-java, payments-service, polygon | Customer profile service: `SecurityDepositServiceImpl.java` (198-247 amounts, 211-212 late fee at creation; 273-293, 591 workflow gates; 333-334, 426-513 resolve, FAILED-then-throw, UPI rollback; 968-996 deductions need config id; 1199-1200 self-drop vars; 1432-1489 update-status; 753-1008 late fee; 869-961 waive and close; 1096-1480 slabs, workflows, update-status); `enums/*`; `db/migration/V10-V17`. customer-java: `controller/SecurityDepositController.java:38-150`; `controller/RouterPickupController.java`; `service/impl/RouterPickupCompletionService.java:40-84`; `service/impl/TicketService.java:286-346`; `service/impl/CustomerServiceV2.java:411-441, 1013-1156`; `service/impl/CustomerStateService.java`. payments-service: `domain/model/PayoutPolicy.java:24`; `application/usecase/PayoutValidationService.java`, `PayoutService.java`; `adapter/gateway/razorpay/*`; `adapter/messaging/PaymentEventPublisher.java`. polygon: `resources/db/migration/V3, V4`; `SecurityDepositConfigService.java` |
| §8 Warehouse | inventory-service, csp-bridge-service | `application/services/impl/PyropsServiceImpl.java:98-113`; `InventoryServiceImpl.java:469-625`; `infra/rabbitmq/InventoryStateChangeEvent.java`; bridge `rabbitmq/InventoryDeviceReturnedConsumer.java` |
| §9.5, §14 Wiom Hub | wiom-hub | `src/constants/Menus.tsx`; `constants/appPermissions.ts:197-199, 277-311`; `containers/csp-asset/netbox-pickup-tickets/*` (incl. `RaiseBlockedPickupDialog.tsx`, `NetboxPickupTicketDetail.tsx`, `helper.ts`); `containers/pickup-tickets/*`; `containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx`; `containers/csp-asset/asset-ledger/*`; `containers/customer-exit/*`; `api/*.ts` |
| §12 Notifications | csp-notification-service, message orchestrator, ivr-service | `translate/EventTranslator.java:55-70, 151-167, 288-302, 654-757`; `inbound/InboundEventProcessingService.java`; `resources/application.yml:80-251` (role mapping 227-251); `translate/EventTranslator.java:239-244, 365-383` (carry-fee and top-up pushes); `config/DeviceLossProperties.java`; customer profile service `client/WorkflowOrchestratorClient.java`; customer-java `util/WorkflowNames.java`, `service/processor/PaygRenewalNewUserEventProcessors.java`; ivr-service `infra/PinRegistryController.java:130-140` |
| §14 Legacy | tickets-service-net (non-snapshot), partner-slot, customer-java | `Tickets/StartUpClass/BootsStrapServices.cs:121-123, 306-357`; `Tickets/Services/TicketService.cs:1160-1175`; `Controllers/v1/KaptureTicketController.cs:1339`; partner-slot `controller/RouterController.java`, `RouterServiceImpl.java`, `TaskServiceImpl.java`, `db/migration/V6__create_router.sql`; customer-java `service/impl/CustomerExitService.java`, `processor/CustomerArchivalProcessor.java` |
| §15.7 Specs (SPEC-ONLY) | csp-os-yaml | `os/Connection_Lifecycle_OS_v1_7_1_LOCKED.md`; `os/Compensation_OS_v2_5_1_LOCKED.md:105,150`; `os/Payment_Settlement_OS_v3_4_1_LOCKED.md:408`; `yaml-prd/EXECUTION_SERVICES/es-netbox-recovery-service-prd-v1.9.yaml`; `redesign/es-netbox-recovery-service-prd-v1.3-simplified.yaml:332`; `yaml-prd/asset-custody-prd-v1.3.yaml:586,2139`; `os/Amendments/NETBOXRECOVERY-RECHARGE/3_Custody_OS_v1_12_Amendment.md` |
