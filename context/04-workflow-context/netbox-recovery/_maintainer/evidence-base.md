# Netbox Recovery (NBREC) — Workflow Context

> **Production configuration is out of scope (owner, 2026-10-14; `TEMPLATE.md` rule (4)).** Older sections of this file quote production profile files (`application-prod.yml`, production task definitions), Parameter Store values and "off/on in prod config". Those are kept as a record of earlier passes only: they are not facts for the folder, back no current claim, and must not be copied forward. Quote the code and its code default instead. ISS-NBREC-01 and ISS-NBREC-127 are withdrawn on this ruling.

| | |
|---|---|
| **Status** | DRAFT, for human review. Not LOCKED. |
| **As of** | 2026-10-01 |
| **Scope** | Retrieving a Wiom Netbox from a customer after their connection ends: how the recovery starts, the CSP pickup task, Netbox custody, the CSP recovery payout and the non-recovery deduction from the CSP Security Deposit, and the customer security deposit (customer SD) refund. It also covers the legacy pickup system that still runs alongside the new flow. It excludes install, service tasks, ISP Plan Renewal and the general carry-fee and exit workflows, except where they touch a Netbox on the recovery leg. |
| **Code read at** | csp-os-yaml `main@13c9695a6` (Connection Lifecycle, Asset Custody, TAS, Compensation, Payment Settlement, Customer Access, CRV, Exit, Support Resolution (SRS), routing registry, gateway, notification and bridge services) · CustomerApp-KOTLIN `main@6905e1155` · CSP app (wiom-csp-app) `development@8b27cdebe` · booking-service-java `main@0aa6793b9` · customer-java `main@6799ce2fc` · customer-profile-service `main@a4643b840` · inventory-service `main@bc0b020c9` · ivr-service `main@37723bf7b` · wiom-hub `main@3b7a4ec84` · Technician-App `main@da3d45530` · partner-slot `main@c525cef31` · payments-service `main@6fdd43387` · polygon `main@68e848c08` · message-orchestrator-service `main@630c1cad1` · tickets-service-net `main@abd00372c` |
| **Not readable** | ticket-service-java, the legacy task service, csp-attention-framework-service, customer-gateway-service (seen only through the customer app's routing config), the installation (.NET) service, partner-service (the legacy partner record behind the self-drop address), internal-user-service (the internal-hub proxy in front of every Wiom Hub call) and Kapture (the third-party CX tool). `es-netbox-recovery-service` is not a separate repo: it is the self-declared name of TAS's `netbox_recovery` module, which was read. Also not readable: values held in AWS Parameter Store, Secrets Manager or ECS task environments (prod SSM/env); routing-registry subscription rows; CleverTap campaign copy and campaign channels; message orchestrator workflow template rows; polygon config rows; the Kapture flags `ENABLE_KAPTURE` / `ENABLE_KAPTURE_WEBHOOK`; `IVR_USER_CONNECTION_ENABLED`; external schedulers that call internal task endpoints. |
| **Verification** | Last verified 2026-10-01 against the refs above (mode: verify) · 642 claims checked · 150 corrections applied, 1 rejected on second opinion · 194 issues in the Known Issues Register (§17) · evaluation: **FAIL** after round 5 of 5; D7 stayed at 1 in every round (Appendix B) |

## How to use this file

- **What it is.** This file describes what is **implemented in code today**. It does not describe what the specs say. Where a spec and the code differ, the spec's version is labelled **SPEC-ONLY** and recorded as an issue. Where the code does not settle a fact, the file says **UNKNOWN** and adds an item to §19.
- **Start with §0, then §17.** §0 is a self-contained brief. §17 (the Known Issues Register) lists every defect once, with a "Do not compound" instruction. The body describes behaviour and points to issues as `→ ISS-NBREC-NN`; it does not re-argue them.
- **Deployed values are mostly unknown, and many code defaults never apply.** Many NBREC keys are bound in config with **no fallback**. That covers the TAS timers, verification attempts and recovery window; Asset Custody's recovery windows; and Compensation's ₹50 recovery payout. For those keys the numbers quoted here are field initialisers or local-config values that never take effect in a deployed service: a missing key stops the service at startup, so the real value is whatever Parameter Store or the environment holds, which is UNKNOWN (§19 Q2–Q5). Labels used: **(prod yml)** means read from a production config file in the repo; **code default** means a value that applies unless something overrides it; **local** means read from a local-profile file only. Two amounts are genuine code defaults because no config binds them: the ₹200 that Compensation charges for non-recovery and the 30-day recovery-payout window. The ₹200 shown to the CSP comes from a separate Asset Custody value set to 20000 paise (prod yml).
- **Timers may not fire in production.** The in-repo prod config turns off the AWS scheduler in both TAS and Asset Custody (§11.6). If that holds in production, the URGENT, OVERDUE and verification-timeout timers never fire, and neither does the 30-day "not recovered, mark LOST" timer (→ ISS-NBREC-01). Check this before reasoning about any time-based behaviour. The 30-day "timer" is really a trigger for a global sweep (§4.1, → ISS-NBREC-34).
- **Two pickup systems run side by side.** One is the new CSP-platform flow, NBREC: Connection Lifecycle OS, then Asset Custody OS, then a TAS pickup task. The other is a legacy pickup record in the legacy ticket service (tickets-service-net), with its own task and verification chain. The customer's view is driven by the legacy record, and the CSP's view by NBREC (§16). A change to one does not propagate to the other (→ ISS-NBREC-75).
- **The words used here.** Vocabulary follows *Wiom Operational Terminology*, then *Wiom System Terminology*, with the owner rulings in the template (TAS is always "TAS"; SPR is the System Parameter Registry; RV is the Renewal Validator; "recharge" is customer-side only). Identifiers (events, enums, parameters, API fields, endpoints, UI copy) are quoted verbatim, even when they contain retired words such as "ticket", "router", "device" or "partner". Two different deposits appear in this workflow:
  - **customer SD** is the customer security deposit, owned by the customer profile service;
  - **CSP Security Deposit** is the CSP's own deposit, owned by Payment Settlement OS.

  Never merge the two.
- **Framing principles.** Designs that change this workflow are governed by the CSP OS principles and the Customer OS principles. The most relevant here are "Risk follows control" (P4, CSP side) and "Value is never silently absorbed" (P7, customer side). Many issues in §17 are exactly those failure modes.
- **Where the evidence is.** File-level evidence for every section is in Appendix A.1; evidence for every issue is in Appendix A.2.

---
## 0. Agent brief

**What this is.** Netbox Recovery (NBREC) brings a Wiom Netbox back from a customer whose connection has ended. A CSP gets a pickup task, is paid for recovering the Netbox and charged for failing to, and the customer gets their customer security deposit (customer SD) back by UPI. Two systems run side by side and are never reconciled: the CSP-platform NBREC chain and a legacy pickup record that drives what the customer sees.

**The flow.**
1. A recovery starts when the customer asks to return the Netbox in the app, when customer-java's R15 timer fires about 15 days after plan expiry for a customer who is not PAID, when a legacy "pickup created" event arrives, or on some CSP exits (§3.4).
2. On the customer routes, customer-java raises a legacy `ROUTER_PICKUP` record and asks Connection Lifecycle OS to move the connection to PENDING_DEACTIVATION. The customer profile service creates the pickup first, then the refund order.
3. Asset Custody OS moves a DEPLOYED Netbox to CUSTOMER_RECOVERY_PENDING, stamps a ₹200 display value and, only if its scheduler is on, arms a 30-day timer.
4. TAS creates a `NETBOX_PICKUP` task for the serving CSP with a 7-day display deadline.
5. The CSP (or a Technician they delegate to) acknowledges, then scans the Netbox or photographs it.
6. A scan completes the task at once. Photos go to an external verifier; only a Wiom Ops approval in Hub, given while verification is still PENDING, completes a photo task.
7. On completion the Netbox goes IDLE in the CSP's stock and Compensation pays ₹50 to the wallet.
8. If the CSP reports it cannot recover, or 30 days pass and the sweep runs, the Netbox goes LOST and ₹200 is taken from the CSP Security Deposit on a later cadence date.
9. A customer recharge or cancel during the window rescues the connection, returns the Netbox to DEPLOYED and cancels the task.
10. The customer SD refund is triggered by the legacy record closing as `ROUTER_PICKED` (from the legacy task side or a Kapture "Router Picked", with no custody check); the NBREC route to the refund has no known caller.

**Actors.** Customer (customer app); CSP and Admins (CSP app); Technician (the Technician's app, delegated tasks only); Wiom Ops team (Wiom Hub); Wiom CX user (Kapture, legacy record only); external photo verifier; the "Wiom agent" who collects returns from the CSP (role UNKNOWN); warehouse and 3PL; the services in §2.

**Rules that bind any design.**
- A CSP task exists only if the connection was ACTIVE or PAUSED (exactly one) and the Netbox was DEPLOYED and linked. Many pickups never produce one (§3.5).
- The connection is not finalised after recovery; it stays PENDING_DEACTIVATION, and rescue-eligible, until the Netbox reaches the warehouse.
- Every customer-side recovery, including R15, is recorded as `USER_DEACTIVATION_REQUEST`, so all are cancellable and rescuable.
- Report-unable sends the Netbox straight to LOST and the ₹200 charge, whatever the reason; the reason is not stored.
- Only `DEVICE_RECOVERY_CONFIRMED` pays ₹50, and only on leaving CUSTOMER_RECOVERY_PENDING to IDLE or RETURNED.
- The ₹200 is all-or-nothing from the CSP Security Deposit, on the first cadence date strictly after the base date; uncollectable before go-live.
- Customer SD refund = deposit − pickup charge (unless self-drop) − late fee, paid in one payout of at most ₹500.
- Many timers and amounts have no fallback: code defaults never apply; prod values are UNKNOWN.
- No pickup can move to another CSP, and nothing escalates at OVERDUE.
- Recovery leaves Netbox Risk Exposure, and so device-ordering room, unchanged; a warehouse return or LOST frees room. A recovered IDLE Netbox also counts as free stock for ordering (§10, → ISS-NBREC-187).
- A same-CSP home move already exists (Kapture → SRS → TAS shifting task, §16.5). A relocation design must extend or reconcile with it, not add a parallel request. A recovery does not close an open shifting request (→ ISS-NBREC-182).
- Service requests live in a legacy `SERVICE` record and, for partner-assigned ones, an SRS service request keyed by connection. Neither links to a pickup, and status alone does not prove a fix (§16.7).

**Money.**

| Effect | Amount | From → to | Decided by |
|---|---|---|---|
| Recovery payout | ₹50 (local value; prod UNKNOWN) | Wiom → CSP wallet | Compensation OS |
| Non-recovery deduction (Path B) | ₹200 (code default) | CSP Security Deposit → Wiom | Compensation OS; collected by Payment Settlement OS |
| Custody loss (Path A) | age band × full cost, ₹300 floor | CSP wallet, then future credits | Compensation OS |
| Carry fee on a recovered IDLE Netbox | units × rate, after the Carry Fee Idle Days Threshold and the free allowance | CSP wallet | Asset Custody OS, Compensation OS |
| Customer SD refund | deposit − charges, ≤ ₹500 | Wiom → customer UPI | customer profile service, payments-service |

**Top issues** (§17).
- **ISS-NBREC-01** — The prod yml turns off the TAS and Asset Custody schedulers, so no URGENT, OVERDUE, verification-timeout or 30-day LOST timer may fire. *Do not assume any NBREC timer fires in prod.*
- **ISS-NBREC-02** — An automated photo approval leaves the task stuck, and the Wiom Ops override is then refused. *Do not treat APPROVED or "VERIFIED" as completion or a payout trigger.*
- **ISS-NBREC-03** — After a final photo rejection the app also blocks the scan, and nothing escalates. *Do not assume `VERIFICATION_REJECTED_FINAL` triggers any Wiom follow-up.*
- **ISS-NBREC-05** — Report-unable says "Wiom will handle it" but is an immediate LOST and ₹200. *Do not describe report-unable as a handoff to Wiom.*
- **ISS-NBREC-07** — Recovered connections stay PENDING_DEACTIVATION; a later recharge revives them. *Do not treat PENDING_DEACTIVATION as transient or wait for a deactivation event after recovery.*
- **ISS-NBREC-18 / 19** — Permission checks in TAS and Asset Custody enforce nothing, and the CSP id in NBREC paths is caller-supplied; recoveries need no proof. *Do not treat the path CSP id or the permission checks as authentication, or a COMPLETED task as proof of physical recovery.*
- **ISS-NBREC-27** — The NBREC route to the customer refund has no known caller. *Do not assume an NBREC recovery refunds the customer; the legacy close is the only confirmed trigger.*
- **ISS-NBREC-12 / 13** — A warehouse return reverses no earlier charge, yet pays ₹50 even when a 3PL returned the Netbox. *Do not treat RETURNED as "charge cleared" or `RETURNED_TO_WAREHOUSE` as a CSP recovery.*
- **ISS-NBREC-23 / 24 / 25** — Refunds above ₹500 always fail; a failed request leaves no FAILED record; retries only replay. *Do not use order status as the refund truth or retry on the same order id.*
- **ISS-NBREC-26** — A recharge closes the refund order even after pickup, forfeiting the refund. *Do not read CLOSED as "refund settled".*
- **ISS-NBREC-75** — The legacy record and the NBREC chain disagree. *Every new pickup action must name each record it closes.*
- **ISS-NBREC-08** — Many customer pickup requests produce no CSP task. *Do not count TAS tasks as the pickup-request denominator.*
- **ISS-NBREC-22 / 175** — The customer-mobile and "masked" call endpoints can return the customer's real number to any authenticated CSP. *Do not describe customer contact as masked.*
- **ISS-NBREC-195 / 196** — Hub or legacy swaps, and a deactivation mid-swap, leave custody naming the swapped-out Netbox (§16.6). *Do not assume the task's Netbox is the one at the home.*
- **ISS-NBREC-180** — A paid recharge can be dropped or applied to the wrong connection before CAEO sees it, so no rescue fires. *Do not assume every paid recharge during recovery rescues the connection.*
- **ISS-NBREC-183** — The retrieval timeout charges Path A even when collection waits on a Wiom agent visit. *Do not use RETRIEVAL_TIMEOUT as a CSP-accountability backstop for a system-initiated return.*
- **ISS-NBREC-188 / 189 / 190** — At exit S5 the retrieval is followed by a mass write-off; Exit ignores the residual, and its custody gate never passes. *Do not treat the S5 retrieval as a recovery window, or assume Exit waits for Netbox resolution.*

**Top levers** (§18). The R15 offsets; TAS deadline and threshold values; the scheduler flags; the custody 30-day window with Compensation's payout window (move together); the ₹50 and the two ₹200 values (shown and charged); cadence, cool-off and go-live for the ₹200; report-unable semantics; Carry Fee Idle Days Threshold, free allowance and age limit; the ordering free-stock threshold; customer SD deposit, pickup charge, late-fee tiers and the ₹500 cap; the "Netbox picked" trigger.

**UNKNOWNs that change design decisions** (§19). Whether prod schedulers run (Q1); every prod value bound with no fallback (Q2–Q5); who calls the NBREC refund route (Q6); whether the legacy chain still runs (Q7); whether the photo verifier is live (Q18); network reach and the internal-hub proxy (Q43); live customer SD amounts (Q29); whether the Kapture webhook is on in prod (Q50); who schedules Wiom agent visits and how their returns are recorded (Q55).

For anything beyond this brief, read the section cited.

---
## 1. Summary and diagrams

When a customer's connection ends, the Wiom-owned Netbox at their home has to come back. A recovery starts in one of four ways:
- the customer asks to return the Netbox in the customer app;
- customer-java's **R15** timer fires about 15 days after plan expiry and the customer has not recharged;
- a legacy "pickup Netbox" created event arrives;
- a CSP exits under an integrity termination, or its exit reallocation times out, and Exit OS deactivates all of that CSP's connections (other exits deactivate nothing, §3.4).

Every customer-side route runs through one customer-java pickup routine. That routine raises a legacy `ROUTER_PICKUP` record and asks **Connection Lifecycle OS** to move the connection to `PENDING_DEACTIVATION`. On the app route and the R15 route the customer profile service also creates a **customer SD refund order**, but it creates the pickup **first** and the order only afterwards (§3.2).

**Asset Custody OS** then moves the Netbox from `DEPLOYED` to `CUSTOMER_RECOVERY_PENDING` and stamps a flat "₹200 CSP Security Deposit deduction if not recovered" display value on it. On this entry, and only when its AWS scheduler is on, it also arms a 30-day timer (→ ISS-NBREC-01). A Blocked-pickup re-entry into the same state arms only a short result-check timer, never the 30-day one; such a Netbox reaches LOST only if another Netbox's timer, or an external call, runs the global sweep (→ ISS-NBREC-11, ISS-NBREC-34). **TAS** creates a `NETBOX_PICKUP` pickup task for the CSP that serves the connection, with a 7-day display deadline.

**How the CSP completes the pickup.** In the CSP app the task is acknowledged in three ways: by starting it, by assigning it (the app acknowledges before it assigns), or, on the older home feed, by tapping the individual card's "पिकअप करें" (pick up) button. The CSP then either scans the Netbox or photographs it:
- **Scan.** On an OCR or barcode match, the app calls the recovery-confirmed command and TAS completes the task. The server does not verify the match: it accepts the command from any active state, with an optional body and an optional proof reference. Its only checks are that the CSP in the request path owns the task and that the Netbox id matches. Completion therefore rests on the app's claim that it read the Netbox (→ ISS-NBREC-18, ISS-NBREC-41, ISS-NBREC-42).
- **Photos.** Photos go to an external verifier. An automated approval is advisory and does not complete the task. The Wiom Ops team can approve or reject in Wiom Hub, but only while the verification status is still PENDING. Once the verifier has returned APPROVED, the Wiom Ops override is refused, and the task can complete only through a recovery-confirmed signal (for example a custody scan from the Netbox tab) or a warehouse return. Otherwise it waits for the 30-day LOST, which fails it (→ ISS-NBREC-02).

**What each outcome means for the CSP.**
- **Recovered.** The Netbox moves to `IDLE` in the CSP's own stock, and Compensation credits a flat **₹50** (local value; the deployed amount is UNKNOWN) to the CSP wallet. The ₹50 has two gates. It is paid only for the methods `CSP_PICKUP`, `CUSTOMER_RETURN` and `RETURNED_TO_WAREHOUSE`. And when the event carries the time the Netbox entered recovery, it is paid only if confirmation comes within 30 days (code default) of that time (→ ISS-NBREC-47). A recovered `IDLE` Netbox then enters the carry-fee rules, where it may be fee-free (`EXEMPT`) under the CSP's free allowance (§9.3).
- **CSP reports it cannot recover, or 30 days pass.** The Netbox is marked `LOST`, and a flat **₹200** (code default) is deducted from the CSP Security Deposit. It settles on the first cadence date (1st or 16th, values UNKNOWN in prod) **strictly after** the later of the date it became chargeable and the date the due was created, in IST. Settlement is all or nothing from the CSP Security Deposit: if the balance is too low, the attempt is logged as insufficient and rolls to the next cadence date, with no partial take and no wallet fallback (→ ISS-NBREC-50). A CSP with no go-live date holds the due with no settlement date; a due created before go-live is never collected (→ ISS-NBREC-51).
- **The Netbox turns up later.** Only some routes reverse the deduction (§9.2). A CSP custody scan of the LOST Netbox reverses it, and so do a rescue, a recharge, a reinstall and a CSP self-revert. If nothing was collected, the due is simply REVERSED. If it was collected from the CSP Security Deposit, it is refunded to the CSP Security Deposit. If it was collected from an unknown source or a future payout, the due goes to manual review and no money moves. A warehouse return of a LOST Netbox does **not** reverse the deduction, and neither does a CSP "accept customer return" (→ ISS-NBREC-12, ISS-NBREC-21).
- **Customer recharges or cancels the return during the window.** The Netbox goes back to `DEPLOYED` and the task is cancelled (§11.3).

**What happens to the connection.** After a successful recovery the connection stays `PENDING_DEACTIVATION`, and stays rescue-eligible, until the warehouse records a return of the same Netbox. That warehouse return deactivates the connection. If the Netbox is redeployed to another connection first, or never reaches the warehouse, the old connection is never closed (→ ISS-NBREC-07).

**The customer SD refund** is computed as deposit − pickup charge (not charged for self-drop) − late fee. It is paid by UPI through Razorpay, with a hard ₹500 cap per payout (→ ISS-NBREC-23). It is triggered by a "Netbox picked" signal. The legacy pickup-record close is the only confirmed source of that signal. The route from NBREC completion to the refund exists in code, but no caller for it was found (§16.3, → ISS-NBREC-27).

### 1.1 End-to-end flow

```mermaid
flowchart TD
  C1["Customer app: Return net-box<br/>self-drop or home pickup + verified UPI"] --> CPS["Customer profile service<br/>calls the pickup routine first"]
  CPS --> SINK["customer-java pickup routine"]
  SINK -. "then, if the call returned" .-> ORD["Customer profile service<br/>customer SD order CREATED"]
  R15["customer-java R15 timer<br/>plan-end date + 15 days, not PAID"] --> CPS
  R15 --> SINK
  TKE["ticket.created.pickup-netbox event"] --> SINK
  SINK --> LEG["Legacy ticket service<br/>ROUTER_PICKUP record"]
  SINK --> CL["Connection Lifecycle OS<br/>ACTIVE or PAUSED to PENDING_DEACTIVATION"]
  EXIT["Exit OS SYSTEM_DEACTIVATION<br/>B2 at S1 or S3 reallocation timeout only<br/>one CSP-level event, CL fans out"] --> CL
  CL -- "CL_DEACTIVATION_INITIATED" --> AC["Asset Custody OS<br/>DEPLOYED to CUSTOMER_RECOVERY_PENDING<br/>Rs 200 display stamped, 30-day timer if scheduler on"]
  BP["Wiom Ops team: Blocked pickup<br/>Netbox LOST or WRITTEN_OFF"] --> AC
  AC -- "DEVICE_ENTERED_CUSTOMER_RECOVERY" --> TAS["TAS pickup task<br/>PENDING_PICKUP, deadline +7 days"]
  TAS --> APP["CSP app or Technician's app<br/>assign, start, scan or photograph"]
  APP -- "scan match" --> DONE["Task COMPLETED, CSP_PICKUP"]
  APP -- "photos" --> VER["External verifier / Wiom Ops in Hub"]
  VER -- "Wiom Ops approve, only while PENDING" --> DONE
  VER -- "reject, attempts left" --> APP
  APP -- "report unable" --> LOST["Netbox LOST<br/>NOT_RECOVERED_FROM_CUSTOMER"]
  AC -- "30 days elapsed, global sweep" --> LOST
  DONE -- "ES_NBREC_DEVICE_RECOVERY_CONFIRMED" --> IDLE["Netbox IDLE in CSP stock"]
  IDLE -- "DEVICE_RECOVERY_CONFIRMED" --> COMP["Compensation: +Rs 50, method and 30-day gates"]
  COMP --> WAL["Payment Settlement: wallet credit"]
  LOST --> LIAB["Compensation: Rs 200 liability"]
  LIAB --> SDD["Payment Settlement: CSP Security Deposit<br/>all-or-nothing, cadence date strictly after base date"]
  IDLE --> WH["Redeploy, return to warehouse,<br/>or carry fee: EXEMPT under free allowance or charged"]
  WH -- "warehouse return" --> CLD["Connection DEACTIVATED<br/>WAREHOUSE_DEVICE_RETURN"]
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
  LOST --> CUSTOMER_RECOVERY_PENDING: Blocked pickup (saved directly, reported as to DEPLOYED)
  WRITTEN_OFF --> CUSTOMER_RECOVERY_PENDING: Blocked pickup (saved directly, reported as to DEPLOYED)
  CUSTOMER_RECOVERY_PENDING --> IDLE: recovery confirmed or CSP custody scan
  CUSTOMER_RECOVERY_PENDING --> RETURNED: warehouse return
  CUSTOMER_RECOVERY_PENDING --> DEPLOYED: rescue, recharge or install completion
  CUSTOMER_RECOVERY_PENDING --> LOST: 30-day sweep, report unable, CSP loss declaration
  CUSTOMER_RECOVERY_PENDING --> RETRIEVAL_PENDING: accept-customer-return via IDLE
  IDLE --> DEPLOYED: redeploy
  IDLE --> RETRIEVAL_PENDING: CSP return or carry-fee cap recall
  IDLE --> LOST: CSP loss declaration or Wiom Ops mark-lost
  RETRIEVAL_PENDING --> RETURNED: handed to the Wiom agent, warehouse return recorded later
  RETRIEVAL_PENDING --> LOST: retrieval window elapsed
  RETRIEVAL_PENDING --> WRITTEN_OFF: write-off sweep or exit completion
  RETRIEVAL_PENDING --> IDLE: return cancelled (CSP-initiated only)
  RETRIEVAL_PENDING --> DAMAGED: damage
  LOST --> DEPLOYED: recharge, rescue or reinstall
  LOST --> IDLE: CSP scan or self-revert
  LOST --> RETRIEVAL_PENDING: accept-customer-return via IDLE
  WRITTEN_OFF --> RETRIEVAL_PENDING: accept-customer-return via IDLE
  LOST --> RETURNED: warehouse return
  RETURNED --> [*]
  DAMAGED --> [*]
```

Notes on the custody diagram:
- **Blocked-pickup edges are not state-machine edges.** Blocked-pickup confirm checks two legal hops (LOST or WRITTEN_OFF to DEPLOYED, then DEPLOYED to CUSTOMER_RECOVERY_PENDING) but saves only CUSTOMER_RECOVERY_PENDING. Its custody-change event and audit row say the Netbox moved **to DEPLOYED**, with trigger `BLOCKED_PICKUP_RECOVERY_CONFIRMED`. The same call also emits `DEVICE_ENTERED_CUSTOMER_RECOVERY`, so TAS does learn of the re-entry (→ ISS-NBREC-49).
- **Accept-customer-return** runs X → IDLE → RETRIEVAL_PENDING in one transaction. It is legal from CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF and RETRIEVAL_PENDING, and fails from DEPLOYED. Its audit row, event and API response report the move as from DEPLOYED, whatever the real source state (→ ISS-NBREC-09, ISS-NBREC-21).
- **LOST → WRITTEN_OFF** is legal in the state machine, but no code path writes it, because the write-off sweep selects only RETRIEVAL_PENDING (→ ISS-NBREC-122).
- **LOST → RECOVERY_HOLD → RETURNED** (late recovery) exists in code, but no caller reaches it (→ ISS-NBREC-163).
- RETRIEVAL_PENDING can also return to CUSTODIED on a cancel, for a Netbox that was never deployed.

The pickup task (TAS):

```mermaid
stateDiagram-v2
  [*] --> PENDING_PICKUP: DEVICE_ENTERED_CUSTOMER_RECOVERY
  PENDING_PICKUP --> IN_PROGRESS: acknowledge
  IN_PROGRESS --> VERIFICATION_PENDING: submit photos, via transient PROOF_SUBMITTED
  VERIFICATION_PENDING --> IN_PROGRESS: rejected or verification timeout
  PENDING_PICKUP --> COMPLETED: recovery confirmed or warehouse return
  IN_PROGRESS --> COMPLETED: recovery confirmed or warehouse return
  VERIFICATION_PENDING --> COMPLETED: recovery confirmed, warehouse return, or Wiom Ops approve while PENDING
  PENDING_PICKUP --> CANCELLED: report unable, rescued, superseded, exit escalation
  IN_PROGRESS --> CANCELLED: report unable, rescued, superseded, exit escalation
  VERIFICATION_PENDING --> CANCELLED: rescued, superseded, exit escalation
  PENDING_PICKUP --> FAILED: Netbox declared LOST
  IN_PROGRESS --> FAILED: Netbox declared LOST
  VERIFICATION_PENDING --> FAILED: Netbox declared LOST
  COMPLETED --> [*]
  CANCELLED --> [*]
  FAILED --> [*]
```

Notes on the task diagram:
- **Warehouse return.** A custody change to RETURNED moves any active task to COMPLETED with recovery method `RETURNED_TO_WAREHOUSE`, and TAS then emits `ES_NBREC_DEVICE_RECOVERY_CONFIRMED` (→ ISS-NBREC-45).
- **Exit escalation** (`EXIT_ESCALATION` → CANCELLED from every active state) is wired but dormant, because nothing produces the retrieval reason that triggers it (→ ISS-NBREC-36).
- **Superseding** a task reuses the `RESCUED` cancellation reason, so a superseded task and a rescued task cannot be told apart in data.
- **"Netbox declared LOST"** means LOST with reason `NOT_RECOVERED_FROM_CUSTOMER` only. Other LOST reasons leave the task active (→ ISS-NBREC-10).

---

## 2. Actors and surfaces

| Actor | Surface | What they do in this workflow |
|---|---|---|
| **Customer** | Customer app (Manage screen, chat CTAs, deeplinks) | Asks to return the Netbox and chooses **self-drop** or home pickup. Enters and verifies a UPI ID. Can cancel the return. Receives workflow messages. Has no reason picker. |
| **CSP** (owner) | CSP app: Home feed pickup group card, pickup detail screen, Netbox tab (including the pickup cohort list) | Receives the pickup task. Assigns it to self or to a Technician. Starts the pickup, which also acknowledges it. Scans or photographs the Netbox. Can use "wiom को वापस भेजें" (send back to Wiom), which is report-unable. Calls the customer through masked calling. Can accept a walk-in return, scan to confirm custody, or return the Netbox to the warehouse. |
| **Admin** (roles `MANAGER`, `MANAGER_PLUS`) | CSP app | Receives the pickup-created, loss-deduction and Netbox-found pushes. `MANAGER` does **not** receive several pushes that go only to `OWNER` and `MANAGER_PLUS` (§14.1, → ISS-NBREC-151). The allowed-actions list that TAS returns on task cards marks every action `"ANY"`; that is display metadata (→ ISS-NBREC-135). The command endpoints carry named permission checks, but those checks enforce nothing today (§11.5, → ISS-NBREC-19). |
| **Technician** | The Technician's app (repo `Technician-App`) | Sees only the `NETBOX_PICKUP` tasks delegated to them. Photographs or scans, reports unable, and sees a reward dialog. Because the CSP app acknowledges before delegating, a delegated task reaches the Technician already IN_PROGRESS (§6). There is no member-level check: any caller who names the CSP can act on any of that CSP's tasks (→ ISS-NBREC-63). |
| **Wiom Ops team** | Wiom Hub: "Netbox Pickup Tickets" (NBREC), "Pickup Tickets" (legacy), Asset Ledger | Approves or rejects photo proof while verification is still PENDING; an approval then completes the task (→ ISS-NBREC-02). Raises a "Blocked pickup" for a Netbox stuck in LOST or WRITTEN_OFF. Marks CSP-held Netboxes lost from the Asset Ledger; Wiom Hub offers this only for IDLE, CUSTODIED and RETRIEVAL_PENDING, never CUSTOMER_RECOVERY_PENDING (→ ISS-NBREC-155). See §8. |
| **Wiom Hub user with customer-module permissions** (which team holds these is not established) | Customer detail → "Net Box Return Requests" tab | Views the customer SD amounts, **waives the late fee**, and sends a UPI reminder (→ ISS-NBREC-95, ISS-NBREC-137, ISS-NBREC-170). |
| **Wiom CX user** (in Kapture, a third-party CX tool) | Kapture record mirrored from the legacy `ROUTER_PICKUP` record | Sees the legacy pickup record only, never NBREC. Resolving it as "Router Picked" closes the legacy record as `ROUTER_PICKED` and notifies customer-java, which runs the full completion: frees the Netbox, marks the customer REMOVED, schedules archival and starts the customer SD refund. No custody or NBREC evidence is checked. Resolving it as "Customer Recovered" closes the legacy record as `RECOVERED`, which customer-java receives but ignores (it acts only on `ROUTER_PICKED`). Works only when `ENABLE_KAPTURE` and `ENABLE_KAPTURE_WEBHOOK` are both true; prod values UNKNOWN (§16.3, §19 Q50). **Two further Kapture routes touch this workflow.** (1) Dispositions under "SHIFTING REQUEST" create the shifting request that SRS and TAS execute (§16.5). (2) Dispositions such as "ROUTER PICKUP\|SERVICE NOT AVAILABLE IN NEW AREA (SHIFTING)" and "REMOVE CONNECTION\|MOVING HOUSES - OUTSIDE PARTNER ZONE" create a legacy `ROUTER_PICKUP` record directly in the legacy ticket service, a further legacy pickup trigger for customers who moved (§3.1). |
| **External photo verifier** | HTTP provider called by TAS | Returns APPROVED or REJECTED. An APPROVED verdict is advisory only. Who operates it, and its prod address, are UNKNOWN; code comments indicate it has delivered callbacks in at least one environment (→ ISS-NBREC-43). |
| **"Wiom agent"** (the CSP app's term, "व्योम एजेंट"; which team or role this is, and who schedules the visits, is UNKNOWN, §19 Q55) | None in readable code; seen only through CSP app copy | Collects RETRIEVAL_PENDING Netboxes from the CSP. The CSP app's Netbox home lists them under "Agent visit" with days left to return, and warns that a Netbox not handed to the agent will be marked lost and its amount deducted (§10, → ISS-NBREC-183, ISS-NBREC-184). |
| **Warehouse / 3PL** (Pyrops → inventory-service → bridge) | Warehouse systems | Records a physical return ("Return By Partner" or "Return By RA"). Which of the two an agent-collected CSP return carries is UNKNOWN (→ ISS-NBREC-184). Asset Custody accepts every return, whatever custody state the Netbox is in (→ ISS-NBREC-12, ISS-NBREC-13, ISS-NBREC-79). |
| **Systems** | — | customer-java (the R-timeline, the pickup routine, customer state); customer profile service (customer SD order); Connection Lifecycle OS; Customer Access Entitlement OS (CAEO, rescue intent on recharge); CRV (Customer Recharge Validator, a support service that turns the legacy paid-recharge message into `CUSTOMER_RECHARGE_CONFIRMED`, reached through csp-bridge, §11.3); Exit OS; Asset Custody OS; TAS (the `netbox_recovery` module, self-named `es-netbox-recovery-service`); Compensation OS; Payment Settlement OS; csp-gateway (BFF; it reads Connection Lifecycle (connections by id and by customer) and Asset Custody (Netbox state) synchronously, plus Exit OS, Enforcement posture, Payment Settlement, Compensation and TAS in its Netbox module (§11.5); it has no CAEO client and no client for SRS service requests). customer-java's Connection Lifecycle client has only three calls: send the customer deactivation request (`POST /events/customer-deactivation-request`), cancel a deactivation (`POST /internal/connections/cancel-deactivation`) and a health check. It has no connection read, so customer-java never learns the connection id, and customer-java has no TAS client; a customer-java check of the connection, or a customer-java command to TAS, would each need a new client; csp-notification-service (CleverTap); message orchestrator (customer workflows); payments-service (UPI verify and payout); polygon service (customer SD config); Renewal Validator (RV, recharge window); legacy ticket service, task service and partner-slot. **Customer app transport:** in QA and prod, the customer app reaches customer-java, the customer profile service, payments, polygon, booking, the message orchestrator and the ticket service through customer-gateway-service as path-prefixed routes; only SQS queues and static web URLs stay on direct hosts. This changes no workflow logic. |

---
## 3. Triggers

### 3.1 Summary

| # | Trigger | Initiator | Creates customer SD order? | Reaches CSP pickup task? | Status |
|---|---|---|---|---|---|
| T-A | Customer "Return net-box" (UPI flow) | Customer | Yes, in the customer profile service, **after** it has created the pickup through T-D (§3.2) | Yes, if the Connection Lifecycle connection is ACTIVE or PAUSED and the Netbox custody is DEPLOYED and linked | LIVE |
| T-B | customer-java `CUSTOMER_TIMELINE_R15` | System (plan-end date + 15 days) | Yes (`createSecurityOrder=true`), if `sdAmount != 0` or the customer is flagged migrated | Same conditions as T-A | LIVE. The only automatic lapse trigger that runs. |
| T-C | RabbitMQ `ticket.created.pickup-netbox` (`ticketType=ROUTER_PICKUP`) | Legacy ticket-service-java (producer not readable) | No (`createSecurityOrder=false`) | Same conditions as T-A | LIVE consumer. Producer UNKNOWN (→ ISS-NBREC-150). |
| T-D | `POST /SecurityDeposit/CreateRouterPickupTicket` | The customer profile service, on T-A and on the R15 path (T-B) when no non-CLOSED order exists. The T-C consumer runs the same routine with `createSecurityOrder=false`. Other callers UNKNOWN. | No | Same conditions as T-A | LIVE |
| T-E | Exit OS `SYSTEM_DEACTIVATION` for a whole CSP. Emitted at only two points: at S1 of a B2 integrity termination (`ENFORCEMENT_TERMINAL_ACTION`), and when the S3 reallocation timeout forces S4 (`EXIT_REALLOCATION_FAILURE`). A VOLUNTARY or B1 exit that reaches S4 by the restriction timer or a manual step emits none (§3.4). | System | No | Yes, for the **exiting** CSP's connections whose Netbox is DEPLOYED | LIVE |
| — | Kapture disposition that creates a legacy `ROUTER_PICKUP` record directly (for example "ROUTER PICKUP\|SERVICE NOT AVAILABLE IN NEW AREA (SHIFTING)", "REMOVE CONNECTION\|MOVING HOUSES - OUTSIDE PARTNER ZONE") | Wiom CX user | No | Not established. The record is created in the legacy ticket service, not by customer-java; whether it reaches customer-java's pickup routine (through T-C) is UNKNOWN (§19 Q56) | LIVE when Kapture is on (§19 Q50) |
| T-F | Blocked Pickup Recovery (Wiom Hub) | Wiom Ops team | No | Yes. It re-emits `DEVICE_ENTERED_CUSTOMER_RECOVERY`. | LIVE |
| — | R25 (pickup with `holdTill` honoured) | System | Yes | — | **DORMANT**. Nothing in customer-java schedules R18 or R20, so R23 and R25 are reached only by events queued before the change (→ ISS-NBREC-46). The only writer of `holdTill` is customer-java's queue handler `CUSTOMER_HOLD_ROUTER`, which also issues a festive coupon for the payable amount; its producer is UNKNOWN (→ ISS-NBREC-83). |
| — | P76 "paused 90 days" (`PAUSE_DURATION_EXCEEDED`) | System | — | — | **DORMANT** (de-wired). The timer is no longer armed (→ ISS-NBREC-46). |
| — | U2 zone auto-deactivation (`ZONE_SUPPLY_EXHAUSTED`) | System | — | — | **INERT**. `U2_MAX_DAYS` is empty, and the payload would fail in Connection Lifecycle anyway (→ ISS-NBREC-46). |
| — | Customer exit or archival (Hub "Customer Exit") | Wiom Hub user | — | **No** (§16.4) | Does not start a recovery (→ ISS-NBREC-33). |
| — | `USER_DEACTIVATION_REQUEST` keyed by connection id | — | — | — | Handler is live. No producer found (→ ISS-NBREC-166). |

### 3.2 Customer-initiated (T-A)

**Entry points**
- **Manage screen row "Return net-box".** Shown only when all three conditions hold:
  - the refund order status is null or `CLOSED` (a failed recovery-info fetch also counts as "no order", so the row still shows);
  - `securityDepositAmount != 0`;
  - `customerStatus` is `ACTIVE` or `GRACE`.
- **Deeplink `returnboxpage`.** Requires ACTIVE or GRACE and no existing pickup (customer state is not 2 or 4). It has **no deposit check** (→ ISS-NBREC-149).
- **Deeplink `addupipage`.** Requires deposit ≠ 0, an existing pickup, and no UPI ID yet. It sends `selfDrop = canRenew` (→ ISS-NBREC-72).
- **Chat CTAs.** `dropPickupSelectionPage` / `netboxReturnMethodPage` open the method screen; `mapScreen` opens the pickup summary; `enterUPIID` opens the UPI screen; `whereToSubmitRouter` and `dontReturnRouter` trigger workflows. None of them checks deposit, status, order or pickup (→ ISS-NBREC-149).
- **Chat intent `createNetboxPickup`.** Maps to workflow `router_return_requested`, but only in chat states `ACTIVE_PRE_EXPIRY` and `INACTIVE_POST_EXPIRY`; in other states it falls back.

**Steps**
1. The customer chooses a method, **self-drop** ("Drop it off yourself at a nearby Wiom Care Center") or home pickup. There is no reason picker.
2. The customer enters a UPI ID. The app verifies it with payments-service and continues only if the result is `VALID`.
3. The app sends `POST security-deposit {customerAccountId, name, upiId, selfDrop}`. **Nothing reaches the backend until a VALID UPI ID is saved.**

**What the backend does (customer profile service)**
- **Validation.** `name` must be non-empty and `selfDrop` must be non-null, or the request is rejected before any order is read. There is therefore no "leave self-drop unchanged" value: every caller, including R15 and R25, must send true or false (→ ISS-NBREC-30). A UPI ID is optional on the backend; when present it must contain `@` and be 5–100 characters long. The backend does not call verify-VPA itself (→ ISS-NBREC-31, ISS-NBREC-146).
- **Existing non-CLOSED order.** No new pickup is created. What happens depends on its status:
  - **CREATED:** the UPI ID is overwritten when one is supplied, and self-drop is toggled. Turning self-drop on removes the pickup charge; turning it off re-adds the charge from the refund config. Either change alters the refund amount. The self-drop, pickup-requested or late-fee workflow then fires.
  - **ROUTER_PICKED_BUT_NO_UPI with a UPI ID in the request:** the UPI ID is set, workflow `removed_check_deposit_refund_status` fires, and the payout starts immediately (→ ISS-NBREC-24).
  - **PROCESSING, FAILED, or ROUTER_PICKED_BUT_NO_UPI without a UPI ID:** the request falls through to the recovery-initiation routine. It removes the pickup charge only when self-drop is turned on and a UPI ID is present, re-adds it when self-drop is turned off, fills the UPI ID only if the order has none, and returns the existing order.
  - **SUCCESSFUL:** returned untouched.
- **No existing order.** The service first calls customer-java to create the pickup (T-D), which synchronously sends the legacy record and the Connection Lifecycle deactivation. **A failure of that call is logged and swallowed, and order creation continues.** Only after that does it fetch the deposit amount and save the order (→ ISS-NBREC-32, ISS-NBREC-67).
- **`selfDrop` is not passed to the CSP platform.** A self-drop return still creates a CSP pickup task (→ ISS-NBREC-80).
- **Plan still active.** A return on an active plan moves the connection to `PENDING_DEACTIVATION` immediately. As far as the readable code shows, that does not end the customer's access: the pickup routine sends only the legacy record and the Connection Lifecycle request and changes no plan or WG state, and CAEO only records the connection state as PENDING_DEACTIVATION (it closes only on `CL_CONNECTION_DEACTIVATED`). Access therefore continues until plan expiry. Whether the network edge (RADIUS) reacts to PENDING_DEACTIVATION is UNKNOWN (§19 Q51).

### 3.3 Automatic (T-B, R15)

**Scheduling**
- Every successful activation or recharge cancels the account's scheduled events and schedules `CUSTOMER_TIMELINE_R15`. The time is the plan-end **date** (UTC) combined with the wall-clock time at which the activation or recharge was processed, plus **15 days**. It is not the plan-end instant plus 15 days, so it can fire up to almost a day before or after that instant. The 15 is **hard-coded**. The per-plan `routerPickupDaysAfterExpiry` affects only the displayed grace window and customer state; it does not change the schedule (→ ISS-NBREC-110).
- **The monthly-plan chain.** T24 is scheduled only for monthly recharges, and acts only when plan expiry is within 10 days:
  - autopay active and offering V2: T24 schedules R7;
  - otherwise: T24 schedules T26;
  - expiry 10 or more days away: T24 schedules nothing.

  Then:
  - **R7** fires at the expiry date's 00:00 UTC + 7 days. R3 can also schedule R7, at +4 days.
  - **R11** fires 4 days after R7 runs, if not PAID.
  - **R15** fires 4 days after R11 runs, if not PAID. It overwrites the plan-end R15 row, because the scheduler keeps one row per account and event name. Whichever runs last sets the R15 time.

**When R15 fires**
- It acts only if the customer's WG status is not `PAID`. The status comes from a calculation that hard-codes a 2-day margin: the status stays PAID unless (expiry − 2 days) is before now. The status is `REMOVED` (so R15 acts) in two further cases: any exception in the calculation, and a failed lookup of the Netbox, the account or the plan (→ ISS-NBREC-83).
- It does **not** check for an existing open pickup, for `holdTill`, or whether the Netbox is already detached (→ ISS-NBREC-83).
- When the WG calculation fails, the NAS id is missing from the legacy pickup request, so no legacy record is created while the Connection Lifecycle deactivation still goes out (→ ISS-NBREC-84).

**What it sends**
- Connection Lifecycle receives `deactivationReason = "USER_DEACTIVATION_REQUEST"` and source `CUSTOMER_APP`, **the same as a customer-initiated return**. Connection Lifecycle also stores `USER_DEACTIVATION_REQUEST` as the connection's reason whatever the payload says (§3.5). So an R15 pickup is recorded as user-initiated, which makes it cancellable and rescuable (§11.3, → ISS-NBREC-81).

**Double send for customers with a deposit** (→ ISS-NBREC-82)
1. When the customer has a deposit (non-zero or flagged migrated) and no open order, R15 asks the customer profile service to create the SD order.
2. That service calls customer-java's T-D endpoint, which sends one legacy pickup request and one deactivation request.
3. R15 then sends its own legacy pickup request and a second deactivation request.

The second deactivation finds no ACTIVE or PAUSED connection; Connection Lifecycle rejects it, and customer-java logs and swallows the error. The legacy ticket service drops a duplicate while an OPEN pickup record under 50 days old exists **for the same NAS id** (the check is per NAS, not per customer). A message with no NAS id is dropped with only an error log. The outcome is a possible duplicate legacy record plus a silently failed deactivation call, not a second CSP task.

**Customers with no name** get no SD order on this path, but the pickup and the deactivation still go out (→ ISS-NBREC-31).

**Messages scheduled separately from R15.** For PayG plans, the same activation or recharge also schedules the PayG post-expiry message events at 0, 11, 15, 16 and 19 days after plan end, as separate scheduler events. They do not depend on R15: deferring or suppressing R15 leaves them firing, and the day-16 and day-19 messages quote a refund, a late fee and a pickup charge (§14.2).

### 3.4 CSP exit (T-E)

**Exit stages that matter to NBREC.** Exit OS names seven stages. Abort back to S0 is legal only before S4, and a B2 integrity termination can never be aborted. VOLUNTARY and B1 exits are therefore still revocable at S1–S3, and the first irrevocable point for them is **S4 entry** (for B2 it is S1). Any "irrevocable cut-off" an NBREC design keys on must be S4 entry, or S1 for B2.

| Stage | Name | Who acts on it in this workflow |
|---|---|---|
| S0 | ACTIVE | — |
| S1 | EXIT_DECLARED | Exit OS: for B2 only, emits the CSP-level `SYSTEM_DEACTIVATION` (`ENFORCEMENT_TERMINAL_ACTION`) and moves straight to S3. Demand Allocation: any stage from S1 marks the CSP's zones ineligible for new routing. |
| S2 | NOTICE_PERIOD | — |
| S3 | ROUTING_RESTRICTED | Demand Allocation: moves the CSP's ASSIGNED, ACCEPTED and ACTIVE allocations to reallocation (also at S4 and S5, §11.4). Exit OS: if the S3 reallocation timeout fires first, forces S4 and emits `SYSTEM_DEACTIVATION` (`EXIT_REALLOCATION_FAILURE`); if the restriction timer or a manual step moves it to S4, nothing is deactivated. |
| S4 | EXECUTION | Payment Settlement: first tranche, wallet to SETTLING; reconciliation then skips the CSP (→ ISS-NBREC-52). |
| S5 | OFFBOARDING | Asset Custody: retrieval fan-out. Payment Settlement: second tranche refunds the whole deposit, closes the wallet and emits `EXIT_COMPLETED` at once; Asset Custody then writes off every RETRIEVAL_PENDING Netbox of the CSP (→ ISS-NBREC-188). |
| S6 | EXIT_COMPLETE | Reached only by the P36 forced closure (→ ISS-NBREC-190). |

TAS's install, ISP Plan Renewal (`recharge`) and restore modules consume `EXIT_STAGE_CHANGED`; the NBREC module does not (§11.4). Asset Custody acts on `EXIT_STAGE_CHANGED` only at S5 and stores no exit stage, so it cannot tell an exiting CSP before S5. The gateway can read a CSP's exit stage synchronously from Exit OS (§11.5), but its two existing exit checks never fire, and the read fails open (→ ISS-NBREC-194).

**When the exit raises pickups.** Exit OS emits a **single CSP-level** `SYSTEM_DEACTIVATION` (no connection id; the exiting CSP's id set; source `EXIT_OS`; trigger `ENFORCEMENT_OS` for both reasons), and only at the two points above. Whether an exit raises pickups therefore depends on exit type and on which of the two S3 timers fires first; the prod values of the routing-restriction and S3 reallocation timers are UNKNOWN (§19 Q57). Connection Lifecycle does the fan-out over that CSP's connections in REQUESTED, PENDING_INSTALL, ACTIVE and PAUSED, and moves them to PENDING_DEACTIVATION. Only the source values `EXIT_OS` and `SYSTEM` are accepted.
- Only connections whose Netbox is DEPLOYED reach a pickup task, and that task is assigned to **the exiting CSP**. Nothing hands it to another CSP (→ ISS-NBREC-36).
- The reasons `ENFORCEMENT_TERMINAL_ACTION` and `EXIT_REALLOCATION_FAILURE` are not rescue-eligible or cancel-eligible (§11.3).

**The S5 retrieval.** At S5 Asset Custody moves every non-terminal Netbox of the CSP that has a legal move to RETRIEVAL_PENDING into that state. **That includes DEPLOYED Netboxes** at customers whose custody still names the exiting CSP. Code gives no reason to expect these to be rare: a connection Demand Allocation reallocates on exit keeps its custody under the exiting CSP, because the only custody-reassignment path has no producer (§11.4). Payment Settlement handles the same S5 change independently and emits `EXIT_COMPLETED`, on which Asset Custody writes off every RETRIEVAL_PENDING Netbox of the CSP (₹0, → ISS-NBREC-48). `EXIT_COMPLETED` is Payment Settlement's event, emitted on S5 entry, not at exit completion. If custody processes S5 first, the Netboxes it just moved are written off within one event hop; otherwise they wait for the retrieval-timeout sweep and Path A (→ ISS-NBREC-188, ISS-NBREC-183). The exiting CSP has no real retrieval window.
- **A Netbox already in recovery when the CSP exits.** The S5 fan-out silently skips any Netbox with no legal move to RETRIEVAL_PENDING, which includes CUSTOMER_RECOVERY_PENDING. Nothing fails: the Netbox stays in recovery under the exiting CSP's pickup task. No service in the CSP platform produces `EXIT_TRIGGERED_RETRIEVAL`; Asset Custody only subscribes to it. Neither path sets `retrieval_reason=EXIT_DURING_RECOVERY`, which only TAS reads, so TAS's exit-escalation path cannot fire (→ ISS-NBREC-37, ISS-NBREC-40).

**The exit's own custody gate is dead.** Exit OS gates S5 → S6 on settlement completion plus a `CUSTODY_CONFIRMED` whose custody type is `EXIT_RELEASE`. Asset Custody emits `CUSTODY_CONFIRMED` only when every Netbox of the CSP is terminal (so a CUSTOMER_RECOVERY_PENDING Netbox would hold the gate open if it worked), with a resolution summary but no custody-type field, and no service produces `EXIT_RELEASE`. Exit ignores every such event, so exits reach S6 only through the P36 forced closure, run when an external timer sweep calls it, and record WRITTEN_OFF (→ ISS-NBREC-190). Exit also ignores the residual that Payment Settlement reports on `EXIT_COMPLETED` (→ ISS-NBREC-189).

### 3.5 Crossing into the CSP platform

**Connection Lifecycle**
- Finds the customer's connection in ACTIVE or PAUSED **only**.
- If there is none, or several, it rejects the request. customer-java swallows both errors, and the customer then gets **only** the legacy record (→ ISS-NBREC-08).
- On success, the transition is ACTIVE→PENDING_DEACTIVATION (T6) or PAUSED→PENDING_DEACTIVATION (T7), and `CL_DEACTIVATION_INITIATED` is emitted with `deactivationSource="USER_INITIATED"`.
- The customer-id-keyed request skips the source and state guards that the connection-id-keyed request applies, and its replay check runs after the state lookup (→ ISS-NBREC-62, ISS-NBREC-171).
- **What is stored versus what is sent.** Both deactivation endpoints (customer-keyed and connection-keyed) store `USER_DEACTIVATION_REQUEST` as the connection's reason whatever the payload says; that stored value is what gates cancel and rescue. The emitted `CL_DEACTIVATION_INITIATED` carries the payload's own `deactivationReason`, so Asset Custody already receives whatever reason was sent. The connection-keyed endpoint also rejects any source other than `CUSTOMER_APP`, so a Wiom CX or Hub request sent through it would be refused (→ ISS-NBREC-81).
- **What a connection holds.** A connection carries `customerId`, `zoneId` and a service address, all set when the connection is created; no code path updates the address afterwards. A new connection request is turned back (the existing connection id is returned) only when the customer already has a connection in REQUESTED or PENDING_INSTALL, so a second connection can be created while an older one is ACTIVE or PAUSED. After that, if both are ACTIVE or PAUSED, customer-keyed deactivations reject the customer for having several (→ ISS-NBREC-08, ISS-NBREC-171), and CRV applies recharges to the newest one (→ ISS-NBREC-180). The existing shifting flow keeps the same connection id and records the new address only on the SRS shifting request and the TAS shifting task (§16.5).

**Asset Custody**
- Finds the non-terminal custody record whose current connection is that connection. If there is none, it rejects the signal (`UNLINKED_SIGNAL`, answered as HTTP 202) and no pickup is created. Redelivery behaviour is UNKNOWN (→ ISS-NBREC-08).
- Any in-flight custody swap on the Netbox is failed **before** the state check, with reason `CONNECTION_DEACTIVATED`. A swap still in flight at that point is PROVISIONAL, which means the network replacement of the old Netbox (A) by the new one (B) has already been done; custody moves A off the connection and puts B on it only when the swap commits. Failing it leaves custody naming A: A enters recovery and gets the pickup task, while B, the Netbox at the home, stays IDLE or CUSTODIED (§16.6, → ISS-NBREC-196).
- **Custody's DEPLOYED Netbox may not be the one at the home.** Swaps made from Wiom Hub through inventory-service, or recorded by customer-java from the legacy swap message, never reach Asset Custody (§16.6, → ISS-NBREC-195).
- **Zone.** `CL_DEACTIVATION_INITIATED` carries the connection's zone id (Connection Lifecycle fills it from the connection on every emit path). Asset Custody reads it but stores no zone, and the custody record has no zone field. A Blocked-pickup re-entry has no Connection Lifecycle event, so it has no zone source; it would need a Connection Lifecycle lookup by last connection id.
- If the Netbox is not `DEPLOYED`, it logs "queued for reconciliation" and **does nothing**: it does not record the event as processed, and no reconciliation code exists (→ ISS-NBREC-08, ISS-NBREC-111). Blocked Pickup covers only a narrow part of this gap. It acts only when custody is LOST or WRITTEN_OFF, the last connection resolves, that connection is PENDING_DEACTIVATION, and the customer and CSP match. A Netbox that is IDLE, CUSTODIED, RETRIEVAL_PENDING, REASSIGNED or PENDING_CSP_RECEIPT at deactivation gets no pickup task, unless its custody later moves to LOST or WRITTEN_OFF.
- The deactivation reason and source are **not carried forward**, so TAS cannot tell a customer return from R15 or from a CSP exit (→ ISS-NBREC-109).

---
## 4. Lifecycle

One recovery episode spans five parallel records. Each has its own owner, and nothing reconciles them against each other (→ ISS-NBREC-75). "Recovery episode" in this file means that five-record view of one recovery spell; no record carries an id for it.

**Do not confuse it with Asset Custody's custody episode.** Asset Custody already has an `episode_id`: one per Netbox × CSP tenure. It is opened only at device-order dispatch (opening trigger INITIAL, DISPATCH or RE_DISPATCH) and closed only at a warehouse return (closing trigger RETURNED_BY_CSP or RETURNED_BY_3PL); it is stamped on the live custody record and on custody audit rows. Rescue, re-churn and Blocked-pickup re-entry all stay inside the same custody episode, so one custody episode can contain several CUSTOMER_RECOVERY_PENDING spells. Its `loss_liability_ref` and `recovery_credit_ref` columns are never set by any code, and the transfer triggers `TRANSFERRED_OUT` and `TRANSFER_IN` are never written, so a CSP-to-CSP custody move neither closes nor opens a custody episode (§11.4). No per-recovery-spell id exists anywhere; a per-pickup id would need a new, distinct name (→ ISS-NBREC-115).

| Record | Owner | Recovery-relevant states |
|---|---|---|
| Connection | Connection Lifecycle OS | ACTIVE / PAUSED → PENDING_DEACTIVATION → DEACTIVATED (on a later warehouse return) or rescued |
| Netbox custody | Asset Custody OS | DEPLOYED → CUSTOMER_RECOVERY_PENDING → IDLE / LOST / RETURNED / DEPLOYED |
| Pickup task | TAS | PENDING_PICKUP → … → COMPLETED / CANCELLED / FAILED |
| Customer SD order | customer profile service | CREATED → ROUTER_PICKED_BUT_NO_UPI / PROCESSING → SUCCESSFUL / FAILED / CLOSED |
| Legacy pickup record | legacy ticket service | OPEN → CLOSED with a resolution (`ROUTER_PICKED`, `RECOVERED`, …) |

Two further records sit beside these: the inventory-service Netbox status (§10, → ISS-NBREC-78) and the CSP's loss dues in Payment Settlement (§9.2).

### 4.1 Netbox custody states on the recovery leg

| State | Meaning | Entered when | Exits to | Timer |
|---|---|---|---|---|
| `DEPLOYED` | Installed at a customer | Install; rescue; recharge reclaim | CUSTOMER_RECOVERY_PENDING | — |
| `CUSTOMER_RECOVERY_PENDING` | Still with the customer after the connection is deactivated; pickup expected. Counts in CSP Netbox Risk Exposure (the count of the CSP's custody rows in the exposed states, by custody `csp_id`), so recovery itself changes neither Netbox Risk Exposure nor device-ordering room (§10). Does not count as free stock for ordering. | `CL_DEACTIVATION_INITIATED` on a DEPLOYED Netbox; Blocked pickup confirm (which stamps `recoveryPendingSince` = now) | IDLE (recovered), RETURNED (warehouse), DEPLOYED (rescue, recharge or install completion), LOST (sweep, report unable, CSP loss declaration), RETRIEVAL_PENDING via IDLE (accept-customer-return) | On entry from `CL_DEACTIVATION_INITIATED` only, and only when the AWS scheduler is on: a one-shot timer `customer-recovery-timeout-<Netbox>` at entry + `recovery-max-window-seconds` (bound with no fallback; local 30 days; prod UNKNOWN). When it fires it runs a **global sweep**: every Netbox in this state whose `recoveryPendingSince` is older than the window goes LOST (→ ISS-NBREC-01, ISS-NBREC-34). Blocked-pickup entry arms no 30-day timer (→ ISS-NBREC-11). A Technician bind leaves the Netbox here and keeps the clock running (→ ISS-NBREC-06). |
| `IDLE` | Back in the CSP's own stock after deployment | Recovery confirmed; CSP custody scan; return cancelled | DEPLOYED (redeploy), RETRIEVAL_PENDING (CSP return, cap recall, accept-customer-return), LOST (CSP loss declaration or Wiom Ops mark-lost) | Carry fee: grace, then the free-allowance decision (§9.3) |
| `RETRIEVAL_PENDING` | Return to the warehouse raised, awaiting handover to the Wiom agent (warehouse return recorded later via inventory, §10) | CSP return; carry-fee cap recall; accept-customer-return; exit S5 fan-out (including DEPLOYED, → ISS-NBREC-188) | RETURNED, DAMAGED (hard terminal), LOST (`RETRIEVAL_TIMEOUT`), WRITTEN_OFF (write-off sweep or exit completion), IDLE/CUSTODIED (cancel, CSP-initiated only; §10) | `max-retrieval-window-days` (bound with no fallback; local 30; prod UNKNOWN). The timeout ignores who initiated the return and whether an agent visited (→ ISS-NBREC-183). |
| `LOST` | Soft terminal | Sweep; report unable; loss declaration; retrieval timeout; Wiom Ops mark-lost | DEPLOYED (recharge, rescue or reinstall), IDLE/CUSTODIED (scan or self-revert), RETRIEVAL_PENDING via IDLE (accept-customer-return), RECOVERY_HOLD (late recover, no caller), RETURNED, CUSTOMER_RECOVERY_PENDING (Blocked pickup; not a state-machine edge). WRITTEN_OFF is legal but never written. | — . The custody record has no LOST timestamp (only `updated_at`), its `pre_lost_status` is IDLE when the source was CUSTOMER_RECOVERY_PENDING, and `recovery_pending_since` stays set after a sweep or report-unable LOST. So the record alone cannot say when, or from which state, a Netbox went LOST. Use the custody audit log (from-state, to-state, time) or the loss due's `loss_detected_at`; audit rows written by Blocked-pickup confirm and accept-customer-return misreport their states (→ ISS-NBREC-49, ISS-NBREC-09). The 30-day sweep writes an audit row with reason `P_RECOVERY_MAX_WINDOW_ELAPSED`, triggered by `system`, whatever the TAS task state; it is the per-Netbox signal of a time-based loss, including for Netboxes whose task was already cancelled (for example by a Technician bind, → ISS-NBREC-06). |
| `RETURNED` | Received at the warehouse. Hard terminal, then detached from the CSP. | Warehouse return recorded from any state | WIOM_INVENTORY (re-dispatch only) | — |
| `WRITTEN_OFF` | Soft terminal | Write-off sweep; `EXIT_COMPLETED` | DEPLOYED, IDLE, RETRIEVAL_PENDING via IDLE (accept-customer-return), CUSTOMER_RECOVERY_PENDING (Blocked pickup; not a state-machine edge) | — |
| `DAMAGED` | Hard terminal | From RETRIEVAL_PENDING (the only state-machine edge into it) | terminal | — |

### 4.2 Pickup task states (TAS)

| State | Meaning | Entered when | Exits to | Timer |
|---|---|---|---|---|
| `PENDING_PICKUP` | Created; the CSP has not acknowledged yet | `DEVICE_ENTERED_CUSTOMER_RECOVERY` | IN_PROGRESS, COMPLETED, CANCELLED, FAILED | `deadline_at` = the event's `entered_at` + `recovery-window-days` (display only). `entered_at` is Asset Custody's processing time of the deactivation, which TAS stores as its own `recovery_pending_since`. It is **not** custody's `recovery_pending_since`, which is the `CL_DEACTIVATION_INITIATED` timestamp and is what the 30-day LOST sweep uses; the two differ by event latency, or by more on replay or redelivery, so a backfill of the LOST clock must use custody's value. URGENT at +`urgent-threshold-hours` and OVERDUE at +`overdue-threshold-hours`, anchored at TAS processing time (→ ISS-NBREC-96). Defaults 7 days / 120 h / 168 h are field initialisers that never apply: each key is bound with no fallback, so prod values are UNKNOWN (§12). The timers exist only if the TAS scheduler is on (→ ISS-NBREC-01). |
| `IN_PROGRESS` | The CSP is working on it; also where the task lands after a photo rejection | Acknowledge; rejection | VERIFICATION_PENDING, COMPLETED, CANCELLED, FAILED | Same timers |
| `PROOF_SUBMITTED` | Transient; never persisted | Submit-proof | VERIFICATION_PENDING in the same transaction | — |
| `VERIFICATION_PENDING` | Photos under review, **or approved and waiting** | Submit-proof | IN_PROGRESS (reject or timeout), COMPLETED, CANCELLED, FAILED. **Not** report-unable. | Verification timeout, `verification-timeout-hours` (field default 48 h; bound with no fallback; prod UNKNOWN) |
| `COMPLETED` | Recovery confirmed | CSP recovery-confirmed command; Wiom Ops approve (only while verification is PENDING); Asset Custody `DEVICE_RECOVERY_CONFIRMED`; Asset Custody custody change to RETURNED (`RETURNED_TO_WAREHOUSE`) | terminal | — |
| `CANCELLED` | Closed without recovery by this CSP | Report unable; rescue; superseded by a new connection (reason `RESCUED`); exit escalation (dormant) | terminal | — |
| `FAILED` | Netbox declared lost | Asset Custody custody change to LOST **with** `lost_reason=NOT_RECOVERED_FROM_CUSTOMER` | terminal | — |

**Where each time and reason is recorded.** The task record has no acknowledged-at column. Read APIs today expose few of these: the internal list used by Wiom Hub returns only state, verification status, attempts, photos and creation time.

| Fact | Where TAS records it |
|---|---|
| Acknowledged | Only in the NBREC attention event log (reason `PICKUP_ACKNOWLEDGED`, with its time) |
| Assigned | Task: `assigned_at`, `assignee_type`, member id and name, `reassignment_count` (overwritten on each change; the timeline records no assignment, → ISS-NBREC-98) |
| Proof submitted | One verification record per attempt: attempt number, `submitted_at` (always set), photo links; the task also keeps the latest photo-capture time |
| Verdict | Verification record: status, `rejection_reason`, `rejection_reason_source` (OPS or SYSTEM), `verified_at`; task: `verification_attempts`, verification status |
| Deadline and recovery start | Task: `deadline_at`, `recovery_pending_since` (TAS's copy is Asset Custody's processing time, not custody's own recovery start; see the PENDING_PICKUP row) |
| Attention (what is new) | Task: `latest_attention_at`, `latest_attention_version`, `latest_attention_type`, `latest_attention_reason`, `acked_attention_version`. Unseen = latest − acked, computed on read, never stored. The ack is held on the task, so it is shared by every user of the CSP (§5.1). |
| Closed | Task: `updated_at` at the terminal transition, plus `cancellation_reason`, `cancellation_note`, `failure_reason`, `recovery_method`. No dedicated closed-at column. |
| Customer and location | Task: `last_connection_id`, `customer_name`, `customer_address` (raw text), `google_address_id`, `customer_status`, `is_migrated_customer`. Written once at creation by a best-effort two-hop lookup (Connection Lifecycle connection by id → customer id and zone id; then customer-java's customer-by-account lookup → name, address, address id, status, migrated flag); null when the lookup fails, and never refreshed. **No `customer_id`** (it is carried only on `ES_NBREC_CANDIDATE_CREATED`, and completion re-resolves it, §15) and **no customer mobile** (fetched, then dropped by a PII decision). No CSP name and no Technician name beyond the assigned member's name. |
| Zone and locality | Task: `zone_id` (the connection's zone id) and `locality`, which is that zone id, or the literal `UNKNOWN` when the lookup fails. The connection's zone id is never null, so `UNKNOWN` means a failed lookup. It is a zone id, not a place name (§5.1, → ISS-NBREC-185). The Hub internal list does not return either field (§8). |

- **Lookups that exist.** TAS can find the active task for a last connection id plus CSP; the gateway exposes it only CSP-scoped from the token, for the connections view's "closing" row (§5.6). No customer-scoped read of pickup tasks exists. The detail endpoint returns zone id, locality, address, name and address id; the active-list endpoint carries the customer name and last connection id but not the address or locality.

- **Acknowledgement happens in the client, not in TAS.** Before "start" the CSP app calls acknowledge. Before "assign" it calls acknowledge and aborts the assign if that fails. TAS's assign command itself makes no state change, so any other caller of assign leaves the task in PENDING_PICKUP.
- Terminal states are immutable.
- At most one active task can exist per Netbox.
- Every terminal transition cancels all timers and clears the "needs action" dot.
- The URGENT and OVERDUE timers change only `threshold_state` and the attention counter. **Nothing in TAS acts when the deadline passes**: there is no reassignment, no escalation and no auto-close (→ ISS-NBREC-35).

### 4.3 Terminal outcomes matrix

| Outcome | Pickup task | Netbox custody | CSP money | Customer SD order | Connection |
|---|---|---|---|---|---|
| CSP scans and matches (OCR or barcode) | COMPLETED, `CSP_PICKUP` | IDLE (CSP stock) | +₹50 wallet credit, subject to the method and 30-day gates (ledger label → ISS-NBREC-116) | Refund only if a "Netbox picked" signal reaches the customer profile service. The NBREC route's caller is UNKNOWN (§16.3, → ISS-NBREC-27). | Stays PENDING_DEACTIVATION, and rescue-eligible, until the warehouse records a return of the **same** Netbox (after the CSP hands it to the Wiom agent, §10). Then `ASSET_CUSTODY_DEVICE_RETURNED` (carrying the Netbox's current, else last, connection id) moves it to DEACTIVATED with reason `WAREHOUSE_DEVICE_RETURN`, from whatever non-DEACTIVATED state it is in, including ACTIVE after a recharge revived it. If the Netbox is redeployed first, or never reaches the warehouse, the old connection is never closed (→ ISS-NBREC-07). |
| Photo proof approved by Wiom Ops in Hub (verification still PENDING) | COMPLETED, `CSP_PICKUP`, null proof | IDLE | +₹50 | Same as above | Same as above |
| Photo proof approved by the automated verifier | **Stays VERIFICATION_PENDING** (display "VERIFIED"). The Wiom Ops override is then refused. | Stays CUSTOMER_RECOVERY_PENDING | None until completed; if not completed, eventually −₹200 at the 30-day LOST (→ ISS-NBREC-02) | — | — |
| CSP reports unable ("wiom को वापस भेजें") | CANCELLED, `CSP_REPORTED_UNABLE` | **LOST immediately**, `NOT_RECOVERED_FROM_CUSTOMER` | −₹200 from the CSP Security Deposit on a later cadence date (→ ISS-NBREC-05) | Unaffected (not linked) | Stays PENDING_DEACTIVATION |
| 30 days in CUSTOMER_RECOVERY_PENDING (sweep runs) | FAILED, `DEVICE_DECLARED_LOST` | LOST, `NOT_RECOVERED_FROM_CUSTOMER`, actor SYSTEM | −₹200 CSP Security Deposit | Unaffected | Stays PENDING_DEACTIVATION |
| Customer recharges, cancels the return on an active plan, or other rescue | CANCELLED, `RESCUED` | DEPLOYED (from CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF) | None. If the Netbox was LOST, the ₹200 is reversed (§9.2). | Recharge and cancel both **close** the order (`CLOSED`) (→ ISS-NBREC-26) | Out of PENDING_DEACTIVATION to ACTIVE **only if a recharge window is still open** (from the Renewal Validator, with the connection's own last window end as fallback). Otherwise PAUSED (`pauseReason=RESCUE`, pause count incremented), and no `CL_CONNECTION_ACTIVATED` is emitted (→ ISS-NBREC-108). Custody returns to DEPLOYED either way. |
| Warehouse return while CUSTOMER_RECOVERY_PENDING | COMPLETED, `RETURNED_TO_WAREHOUSE` | RETURNED | +₹50, **even when a 3PL did the return** (→ ISS-NBREC-13) | Not established | DEACTIVATED (`ASSET_CUSTODY_DEVICE_RETURNED`) |
| Warehouse return of a LOST Netbox | Already closed | RETURNED | The earlier ₹200 or Path A charge is **not** reversed (→ ISS-NBREC-12) | Not established | DEACTIVATED from any non-DEACTIVATED state (ACTIVE, PAUSED and PENDING_INSTALL via PENDING_DEACTIVATION), including a connection revived by recharge (→ ISS-NBREC-07) |
| CSP custody scan from the Netbox tab | COMPLETED (via Asset Custody `DEVICE_RECOVERY_CONFIRMED`) | IDLE, `CSP_PICKUP` | +₹50 | Not established | Stays PENDING_DEACTIVATION. The scan emits only a custody change and `DEVICE_RECOVERY_CONFIRMED`, neither of which Connection Lifecycle consumes. Only a later warehouse return of the same Netbox closes it. |
| CSP declares loss from CUSTOMER_RECOVERY_PENDING (direct API call; the app offers no button for this state) | **Stays active** (TAS fails a task only on `NOT_RECOVERED_FROM_CUSTOMER`) | LOST, `CSP_CUSTODY_LOST` | Path A age-band charge (floor ₹300 code default) from the wallet first, not ₹200 (→ ISS-NBREC-10) | — | — |
| CSP "accept customer return" from CUSTOMER_RECOVERY_PENDING | Stays active until a warehouse return completes it as `RETURNED_TO_WAREHOUSE` | IDLE → RETRIEVAL_PENDING (system-initiated, not cancellable) | **No ₹50**, now or at the later warehouse return (→ ISS-NBREC-09) | — | — |
| Technician binds the Netbox to a connection | CANCELLED, `RESCUED` (via `DEVICE_RESCUED`) | Stays CUSTOMER_RECOVERY_PENDING until install completion moves it to DEPLOYED; the 30-day clock keeps running (→ ISS-NBREC-06) | Possible −₹200 if the sweep reaches it first | — | — |
| New deactivation for the same Netbox on a different connection | Old task CANCELLED `RESCUED` (superseded); new task opened | — | — | — | — |
| A shifting request is open for the same connection when the recovery starts | Pickup task opened; the TAS shifting task **stays open** beside it | CUSTOMER_RECOVERY_PENDING | — | — | PENDING_DEACTIVATION. The shifting request closes only on `CL_CONNECTION_DEACTIVATED`, which after a recovery arrives only at a warehouse return (→ ISS-NBREC-182) |
| Exit S5 retrieval followed by Payment Settlement's `EXIT_COMPLETED` | Any open pickup stays with the exiting CSP | DEPLOYED, IDLE and CUSTODIED → RETRIEVAL_PENDING → WRITTEN_OFF (or LOST by timeout); CUSTOMER_RECOVERY_PENDING skipped | ₹0 on write-off; Path A if it times out instead | — | — (→ ISS-NBREC-188) |

---
## 5. CSP journey

### 5.1 How the task arrives

1. **Push notification.** `ES_NBREC_CANDIDATE_CREATED` → CleverTap `pickup_task_created`, sent to OWNER, MANAGER_PLUS and MANAGER, with page `PICKUP_TASK_DRILLDOWN`. **The CSP app has no route for that page:** a tap logs "unknown page" and stays on Home, where pickups appear only inside the group card, so even a delivered and tapped push leaves the CSP to find the pickup in the feed (→ ISS-NBREC-192). Whether a CleverTap campaign overrides the page is UNKNOWN. The copy lives in CleverTap campaigns (UNKNOWN). The push carries no deadline, no count and no customer data, and its CleverTap event time is the Netbox's recovery start, not the task's creation (§14.1, → ISS-NBREC-193).
2. **Home feed.** The current CSP app calls the v2 home feed. There, while the CSP has **at least one open pickup**, pickups appear only as **one group card**, "{n} नेट बॉक्स पिकअप" ({n} Netbox pickups); the gateway hides the individual open-pickup cards whenever the group exists. Closed pickups stay listed only while their **last attention time** is within `pickup-terminal-retention` (default 30 days); the window is not counted from the close. TAS updates the attention time only on creation, acknowledge, proof submission, a verification rejection and the URGENT/OVERDUE timers (which need the scheduler, → ISS-NBREC-01); no terminal transition updates it. So a closed pickup stays visible for 30 days minus the age of its last attention, and one whose last attention is 30 or more days old (for example an old, never-acknowledged task closed by report-unable or by a Netbox-tab custody scan) leaves the group the moment it closes (→ ISS-NBREC-176). Once every pickup is closed there is no group, and the retained closed pickups show as separate greyed cards. `NETBOX_PICKUP` is never moved to the archive.
   - **The v1 feed is different.** It has no group card and drops closed cards, so it shows each open pickup as its own card. The Technician's app uses v1, and the CSP app uses it only as a fallback when v2 fails. On v1, an individual card whose call-to-action is `ACKNOWLEDGE_PICKUP` ("पिकअप करें", pick up) acknowledges the task on tap. A PENDING_PICKUP card carries two actions, so a tap on the card body opens the detail screen instead.

   The group card shows one line, chosen by the first bucket that has any open task:

| Priority | Bucket | Copy |
|---|---|---|
| 1 | Photo rejected | "{count} पिकअप की फोटो फिर भेजें" (resend photos for {count} pickups) |
| 2 | Delegated and overdue | "{count} पिकअप का समय पार — तुरंत करें" ({count} pickups past time — do now) |
| 3 | Pending and overdue | "{count} पिकअप का समय पार" ({count} pickups past time) |
| 4 | Unassigned, due today (IST) | "{count} पिकअप आज असाइन करें" (assign {count} pickups today) |
| 5 | Self, due today | "{count} पिकअप आज पूरे करें" (complete {count} pickups today) |
| 6 | Unassigned, upcoming | "{count} पिकअप असाइन करें · पहला {remaining_days} दिन में" (assign {count} pickups · first in {remaining_days} days) |
| 7 | Self, upcoming | "{count} पिकअप चल रहे हैं" ({count} pickups under way) |
| 8 | Delegated, on track | "टीम {count} पिकअप कर रही है" (team is doing {count} pickups) |
| 9 | Awaiting verification | "{count} पिकअप की जाँच हो रही है" ({count} pickups being verified) |

   The spec's tenth line, PLATFORM_TAKEOVER, is not implemented (→ ISS-NBREC-161).

   How tasks fall into buckets:
   - **"Unassigned" means no member id.** Every new task (default `SELF`, no member) is in bucket 4 or 6 while PENDING_PICKUP, so the home line tells the CSP to **assign** a task the detail screen treats as self-assigned (→ ISS-NBREC-90).
   - **Bucket 3 is not only pending tasks.** It also covers IN_PROGRESS self tasks that are overdue.
   - **Bucket 1 includes final rejections** (→ ISS-NBREC-91).
   - **Bucket 9 includes approved photos** still waiting for completion (→ ISS-NBREC-103).
   - **Overdue has a fallback on the card.** For the card line, and for the per-task state on the feed, a task is overdue when `threshold_state=OVERDUE` **or** `deadline_at` is past. The task detail screen uses `threshold_state` only (→ ISS-NBREC-100). A delegated IN_PROGRESS task counts as "delegated and overdue" on the card but never shows as overdue on its own row (→ ISS-NBREC-101).

   **The group drill-down list.** Tapping the group card opens a list built from the wrapper card's member items, in TAS's order (latest attention time, newest first, ties broken by task id), closed members included. The group is a presentation wrapper made in TAS's aggregation projection (`wrapper-batch-families` = NETBOX_PICKUP); each task stays INDIVIDUAL (§11.7). TAS caps the inline member list at `max-batch-inline-size` (100, code default) and flags when there are more; the app reads the inline list as the complete membership. When the feed call fails, the app falls back to the TAS candidates list.
   - **Each row** is the same task card as the feed: type · customer name, then Netbox id · locality. On v2 the gateway turns locality into a Capacity Coverage zone name only for an all-digit id of up to 7 characters that Capacity Coverage knows; other values pass through unchanged. The app then hides any locality that is all digits, contains "zone", or is `UNKNOWN`, so in those cases the row shows no place at all (→ ISS-NBREC-185).
   - **Search.** A search box matches Netbox id, task id, connection id and locality. On the candidates-list fallback the locality is blank, so a locality search matches nothing there (→ ISS-NBREC-185).
   - The customer address, phone and deadline are shown only on the detail screen (§5.2). Nothing sorts or groups the list by locality; that is the nearest existing mechanism for a locality round, and it would belong in TAS's projection or the gateway (§11.7).

   **Attention marks (the "new" badge).** TAS already tracks what is new on each task: unseen = `latest_attention_version` − `acked_attention_version` (§4.2). A pickup is created at version 1 with nothing acked, so every new pickup counts as 1 unseen.
   - **Group card.** Its badge is the **sum** of the members' unseen counts, drawn as a brand-coloured count; when nothing is unseen but work is still owed it shows a dot instead.
   - **Rows.** Each drill-down row (and each individual card) carries the same count-or-dot mark for its own task.
   - **Ack.** Opening a pickup's detail screen acks that task (the per-task attention ack). The CSP app deliberately does **not** ack the whole group when the group card is tapped (it does that only for ISP Plan Renewal groups), so the badge keeps showing which pickups are new. TAS also has a group ack endpoint, which the app does not call for pickups.
   - **Scope.** The acked version is stored on the task, so the ack is per CSP, not per user: one Admin opening a pickup clears its mark for everyone at that CSP.
   - **Order.** The v2 feed sorts cards by latest attention time, newest first, and the group card takes the latest time of its members, so a new pickup moves the group card to the top of the feed. Members are listed in the same order.

   This badge is the existing "new pickup" signal; a separate "seen" flag or first-seen column would duplicate it. Re-sorting the drill-down by deadline would put new arrivals, which have the latest deadlines, at the bottom.

3. **Card subtitle.** Examples: "पिकअप का समय शुरू हुआ · {n} दिन बाकी" (pickup window started · n days left); "जाँच हो रही है" (verification in progress); "फ़ोटो वेरिफिकेशन असफल · Wiom देख रही है" (photo verification failed · Wiom is looking into it). While a pickup with a deadline has not started, a per-second countdown to `deadline_at` **replaces** the subtitle; the two never show together. The "{n} दिन बाकी" line therefore effectively never appears on a PENDING_PICKUP card. "Not started" includes the overdue and delegated display states, so the countdown or overdue tag keeps running on overdue IN_PROGRESS self tasks. Where the subtitle does render, days are rounded up and zero or fewer days shows "आज ही" (today), so an overdue task reads "today" rather than "deadline passed". **Closed pickups:** the subtitle comes from the task's display template. A report-unable cancel is composed by the gateway as "यह काम बंद हुआ" (this task is closed). Every other cancellation (rescue, supersede, exit escalation) passes its key through and the app resolves it to "पिकअप रद्द हो गया" (pickup cancelled). Neither line says why the pickup was cancelled.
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

   CANCELLED and FAILED pass through unchanged (→ ISS-NBREC-92). Because the app acknowledges a task before delegating it, a delegated pickup practically always shows as DELEGATED_IN_PROGRESS, even when overdue (→ ISS-NBREC-101). The Technician's app maps only some of these display states to a screen; DELEGATED_OVERDUE and PICKUP_OVERDUE open a screen with no actions (§6, → ISS-NBREC-178).

### 5.2 The pickup detail screen

The dormant NBREC-specific detail screen, which had an explicit acknowledge button and an attempt counter, and defines a report-unable link that is never rendered, is commented out, and the live screen is the generic pickup detail (→ ISS-NBREC-162).

**Sections on the screen**
1. **State banner.** Examples:
   - "डिवाइस वापस लेना बाकी है / समय पर पिकअप शुरू करें" (Netbox not yet recovered / start the pickup on time)
   - "फ़ोटो रिजेक्ट हुआ — कारण: …" (photo rejected — reason: …). A verifier timeout shows the raw code as the reason (→ ISS-NBREC-04).
   - "समय सीमा पार हो गई" (deadline passed)
   - "रिकवरी पूरी हुई" (recovery complete). This banner never shows an amount (→ ISS-NBREC-119).
   - "पिकअप रद्द हो गया / यह टास्क बंद किया गया" (pickup cancelled / this task has been closed) for CANCELLED. The copy is the same for every cancellation reason: report-unable, rescue, supersede and Technician bind. The detail response already carries `cancellation_reason`, `cancellation_note`, `failure_reason` and `recovery_method`, but the app does not read them for the banner.
   - For FAILED there is no banner of its own: the screen falls back to "स्थिति अज्ञात" (status unknown) (→ ISS-NBREC-92).
   - **Passive states.** PROOF_SUBMITTED, VERIFICATION_PENDING, VERIFIED, RESOLVED and CANCELLED hide the action bar and the deadline. FAILED is not in that set, which is why its buttons stay live (→ ISS-NBREC-92).
2. **Timeline ("अपडेट", updates).** Shows only six entry types: task created (titled "नया नेटबॉक्स पिकअप मिला", new Netbox pickup received), acknowledged, photo submitted, photo rejected, deadline approaching, deadline passed. Report-unable, completion, approval, cancellation and assignment never appear. The "X को भेजा गया" (sent to X) row the app shows after assigning is a local optimistic row that the server timeline replaces on the next load (→ ISS-NBREC-98).
3. **Netbox info.**
   - "नेट बॉक्स समय से वापस लाएं और {amount} तुरंत पाएं" (bring the Netbox back on time and get {amount} immediately). The amount is `recovery_reward_display`: the gateway reads `recoveryPayoutAmountPaise` from Compensation's loss-valuation params endpoint, the same parameter Compensation pays from. Display and payout can still differ. The gateway fails open: on any error from that endpoint (timeout, server error, unreadable body) it substitutes a hard-coded 5000 paise (₹50) and logs only a warning, and nothing in the response marks the value as a fallback (→ ISS-NBREC-198). The value is also read live on each request, so a parameter change between display and confirmation makes them differ too. A second reward line, on the Netbox tab's Netbox detail, uses a different window (§5.6, → ISS-NBREC-199). That endpoint also returns the Path A rate card and its `rateCardVersion`, but not the Path B charge, which is why the ₹200 shown comes from Asset Custody instead (§9.2). It is null once the task is not actionable **or now > `deadline_at`** (7 days) (→ ISS-NBREC-89). It is also null while photos are under review (submitting proof makes the task not actionable) and after a final rejection. When it is null the app shows a hyphen instead of hiding the line: "नेट बॉक्स समय से वापस लाएं और - तुरंत पाएं".
   - "नहीं लाने पर {amount} सिक्योरिटी डिपॉज़िट से काटे जाएँगे।" ({amount} will be deducted from your security deposit if you don't bring it back). The amount is `sd_deduction_display`, ₹200, stamped at creation (→ ISS-NBREC-53).
4. **Location.** Customer name and address, with a Google Maps link built from the address text. Both come from the snapshot stored on the TAS task at creation (`customer_name`, `customer_address`, `google_address_id`), not from a live lookup; they are null when that lookup failed and are never refreshed (§4.2).
5. **Contact.** The app sends the last connection id, `user_type`, `request_id` and `call_context=PICKUP` to the gateway's masked-call endpoint.
   - **Which numbers are dialled.** The gateway resolves the number live at call time from customer-java's customer-by-account lookup: the registered mobile plus `additionalNumbers`, falling back to booking-service. When ivr-service bridges the call, the destination list it serves to the telephony provider is the registered number followed by every alternate number. When it bypasses the bridge (below), it returns the registered number only. Whether the provider dials the list in sequence is UNKNOWN (§19 Q58).
   - **Who writes the alternate numbers.** A Wiom Hub user with `CUSTOMER_MODULE_UPDATE_ADDITIONAL_NUMBERS` adds them on the customer detail screen, through customer-java `PUT /WgPolicy/UpdateAdditionalNumbers` (removal through `DELETE /WgPolicy/RemoveAdditionalNumbers`). customer-java allows at most `maxAlternateNumbers` alternates (1, code default). The customer app cannot edit them. A number added there is dialled live on the CSP's next masked call through the ivr-service bridge, after the registered number; on the bypass path only the registered number is returned, so an alternate is never handed to the CSP as a real number (§8, §18).
   - **What the server keeps.** The gateway reads only the connection id, to look up the customer's number, and drops the other three fields. ivr-service receives only the CSP user id (taken from the request path), the customer number and alternate numbers. It stores no record when a call starts. Its call logs, written from the telephony provider's callbacks, are keyed by call id and from/to numbers, with no connection, task or context. Its PIN registry is keyed per task (execution candidate) with a task type that includes NBREC; whether PIN-routed calls can be joined to a pickup is UNKNOWN (§19 Q52). **No per-pickup record of call attempts exists** (→ ISS-NBREC-179).
   - **"Masked" depends on enrolment.** ivr-service returns the customer's **real number** as the "masked" number when the CSP user id has no active SIM inventory, when the global flag `IVR_USER_CONNECTION_ENABLED` is off and the CSP is not in the IVR cohort (prod value UNKNOWN, §19 Q53), or when the SIM list is empty. The gateway checks neither that the path id matches the token nor that the connection belongs to the CSP (→ ISS-NBREC-175).
   - **Fallback.** When the IVR kill switch is off or the CSP has no IVR PIN, the app calls the customer-mobile endpoint, which returns **the customer's real mobile number**, and dials it directly (→ ISS-NBREC-22).
6. **Schedule.** Deadline and threshold colour.
7. **Executor.** "Assign" or "Change".

**Primary button**
- Attempts left after a rejection: "फोटो फिर भेजें" (resend photo).
- No executor: "टीम मेम्बर चुनें" (choose a team member).
- Self: "पिकअप शुरू करें" (start pickup).
- Delegated: none.

New tasks default to `assignee_type=SELF`, so "start pickup" shows immediately. The home card, by contrast, counts the same task as unassigned (→ ISS-NBREC-90).

**RESOLVED.** For a completed pickup the screen shows "यह टिकट {hours} घंटे में अपने आप बंद हो जाएगा।" (this ticket will close automatically in {hours} hours) and a "ठीक है" (OK) button that only goes back. `{hours}` comes from `ES_NBREC_AUTO_CLOSE_HOURS`; the gateway uses 48 when the value is 0 or missing, and the app uses 48 when it is null. Nothing auto-closes the task: it is already COMPLETED, and the value is only displayed. The completed pickup stays visible, inside its group while any pickup is open and as a greyed card otherwise, only while its last attention time is within `pickup-terminal-retention`; that can be anything from 0 to 30 days after completion (§5.1, → ISS-NBREC-160, ISS-NBREC-176).

**Overflow menu**
- "wiom को वापस भेजें" (send back to Wiom) runs report-unable. It is shown only when the display state is exactly PENDING_PICKUP or IN_PROGRESS. It is therefore hidden for delegated tasks and for an overdue IN_PROGRESS self task (PICKUP_OVERDUE), even though TAS would accept the action. An overdue PENDING_PICKUP self or unassigned task still shows as PENDING_PICKUP, so the item stays visible there (→ ISS-NBREC-93).
- "Ticket resolve करें" (resolve ticket) runs the start path. It is shown whenever the display state is not RESOLVED and attempts are not exhausted, which includes VERIFIED, CANCELLED and FAILED (→ ISS-NBREC-99).

### 5.3 Assigning

1. The app acknowledges first if the task is PENDING_PICKUP, and aborts if that fails.
2. It then calls assign with `SELF` or `TEAM_MEMBER`. `TEAM_MEMBER` needs both an id and a name.

Rules:
- TAS accepts assign only in PENDING_PICKUP or IN_PROGRESS, and only when the CSP id in the request path equals the task's CSP. It does not check the caller's identity (→ ISS-NBREC-18, ISS-NBREC-63). The same applies to acknowledge, submit-proof, report-unable and recovery-confirmed.
- `reassignment_count` goes up only when the task had already been assigned once; the first assignment does not count. Assignment does not change state and does not bump attention.
- A `SELF` request on a task that is not `TEAM_MEMBER` does nothing: it records no assignment time and emits no event. TAS stores `SELF` with no member id; the app treats such a task as self-assigned only through its own fallback.
- An assignment emits `ES_NBREC_TASK_ASSIGNED`. csp-notification-service sends `pickup_task_assigned` only for `TEAM_MEMBER`, so a Technician who is removed (TEAM_MEMBER → SELF, or replaced by another Technician) is never told (→ ISS-NBREC-106). The event is missing from TAS's producer registration list, so whether it is delivered at all is UNKNOWN (§19 Q36).
- **No assignment to a different CSP exists anywhere** (→ ISS-NBREC-36).

**Compared with install delegation.** The install task in the same service delegates differently, and that pattern already exists in code:
- Install has explicit assignment states (AWAITING_TECHNICIAN_ASSIGNMENT → TECHNICIAN_ASSIGNED), and a change of Technician is logged as a TECHNICIAN_CHANGED entry in its transition log.
- Install computes "self-assigned" on the server from the caller's token (`cspUserId`), not from the app's flag, and binds a Technician's on-site actions to the assigned executor (guard GUARD-ES-INSTALL-23), §11.5.
- The gateway rewrites an install task held by another member to an "assigned to other" reason line.
- The CSP app has separate assign handlers for install and NBREC; only the NBREC handler acknowledges before assigning.

NBREC has none of these: no assignment state, no assignment timeline entry and no actor binding (→ ISS-NBREC-63, ISS-NBREC-98). There is no install workflow context file yet to point to.
- **Doorstep handshake.** Install ends with a live, server-checked doorstep code, the "happy code": a code stored on the booking is read from the customer and typed into the CSP app's numeric entry screen (S32). The app sends it to TAS's install OTP-verify command, which counts attempts and calls booking-service's happy-code check. booking-service compares it with the booking's code, treats a repeat as already done, marks the install complete and publishes the CleverTap event `booking_otp_verified`. The direction is customer → field worker. A TAS code comment says the customer app shows the code, but the readable customer-app code reads only the "verified" marker (`VERIFY_HAPPY_CODE`), so how the customer receives it is UNKNOWN (§19 Q59). NBREC has no equivalent: its only pickup code is the dead, phone-generated 4-digit code of the older flow (→ ISS-NBREC-44).

### 5.4 Starting and completing

1. **Start.** Tapping "पिकअप शुरू करें" opens a sheet: "क्या आप नेट बॉक्स वापस ले आए? हाँ / नहीं" (Did you bring back the Netbox? yes / no). "नहीं" (no) only closes the sheet. "हाँ" (yes) acknowledges the task if needed, then routes to the photo wizard if the reason code is `VERIFICATION_REJECTED_RETRY`, or otherwise to the **OCR scan** (→ ISS-NBREC-104). Whether to acknowledge is decided from the reason code, not the state (→ ISS-NBREC-99). Once photo attempts are exhausted, start is blocked altogether, including the scan, with "कोशिशें पूरी — नई फ़ोटो नहीं भेज सकते" (attempts used up — cannot send new photos) (→ ISS-NBREC-03).
2. **OCR or barcode scan (fast path).**
   - **How a match is decided.** The barcode must match the expected Netbox id. The frame must also pass a text check: at least 25% of 27 text patterns must be found. The recogniser reads Latin script only, so the 9 Hindi patterns can never match. If text recognition itself errors, the barcode match is accepted anyway (→ ISS-NBREC-42). Id matching strips separators, needs at least 4 characters, allows the id to appear inside a longer string, and corrects common OCR misreads.
   - **Time limit.** 7 seconds per attempt, with no cap on the number of attempts. (The Netbox-tab custody scan is a different recogniser with a per-session attempt cap, §5.6.) On a timeout the CSP can "दोबारा स्कैन करें" (scan again) or "नेट बॉक्स की फ़ोटो अपलोड करें" (upload a Netbox photo).
   - **On a match.** The app uploads a proof image and calls the recovery-confirmed command. TAS moves **any active state to COMPLETED** with `CSP_PICKUP` and emits `ES_NBREC_DEVICE_RECOVERY_CONFIRMED`. TAS commits COMPLETED before Asset Custody validates the event (→ ISS-NBREC-38). Inside the same transaction, before commit, the command makes two synchronous calls to resolve the customer id: Connection Lifecycle (connection by id), then customer-java's external customer-by-account lookup. Failures there do not block the command, but they add latency, so "the client timed out but TAS committed" is a realistic case; a retry then gets 409, which the app handles silently.
   - **What the CSP sees.** "नेटबॉक्स {id} का स्कैन सफल रहा, जिसके लिए {amount} आपके वॉलेट में आ गए हैं।" (Netbox {id} scanned successfully, and {amount} has been added to your wallet). The amount falls back to a hard-coded ₹50 and is shown before Compensation decides anything (→ ISS-NBREC-118).
   - **What recovery-confirmed can return.** 

     | Outcome | Cause | CSP app |
     |---|---|---|
     | 200 | Task completed | Success sheet |
     | 403 `CSP_MISMATCH` | Path CSP id is not the task's CSP | Error toast, back to the task |
     | 409 `TERMINAL_STATE_WRITE` | Task already closed (for example by a rescue) | Silent refresh, back to Home |
     | 404 `CANDIDATE_NOT_FOUND` | Unknown task id | **Swallowed; success sheet shown** |
     | 400 `INVALID_ARGUMENT` | Netbox id in the request differs from the task's. NBREC's own error mapping has no entry for this case, so TAS's install-wide error handler answers it | **Swallowed; success sheet shown** |
     | 5xx, network, timeout | — | **Swallowed; success sheet shown** |

     `INVALID_CANDIDATE_STATE` and `INVALID_TRANSITION` cannot occur on this command: the closed-task check runs first, and every active state moves to COMPLETED.
   - **How the app reads the result.** 403 → an error toast and back to the task. 409 (the task is already terminal, for example because a rescue landed first) → the feed is silently refreshed and the app returns Home, with no message. In that "collected after rescue" case the CSP leaves holding a Netbox that custody records as DEPLOYED at the customer, and the custody scan cannot record it, because it is offered only for CUSTOMER_RECOVERY_PENDING (§11.3). **Any other failure** (other 4xx, 5xx, network or timeout) is swallowed, and the app still shows the success sheet above and logs the analytics event `DEVICE_RECOVERY_CONFIRMED`, while the task stays active and custody stays CUSTOMER_RECOVERY_PENDING (→ ISS-NBREC-181). That analytics event goes to the app's analytics tracker with module NBREC, `execution_id` (the task id), `device_id` (the Netbox id) and `flow_used=ocr_scan`, so it can be joined to a task, but it is logged whether or not TAS accepted the command. A failed proof-image upload still reaches the retryable failure screen. The Technician's app has the same defect (→ ISS-NBREC-186).
   - **Proof.** The uploaded proof is a 1×1 blank placeholder (→ ISS-NBREC-41). It is stored only on the TAS task; Asset Custody never receives it (→ ISS-NBREC-174).
   - **The scan-attempt log is a log line, not a record.** Each scan attempt (the separate real camera frame) is written by TAS as one structured log line (`nbrec_scan_attempt_logged`). Its fields include the task id (`scan_execution_candidate_id`), scan session and attempt number, CSP id, the expected Netbox id (`scan_expected_device_id`), the id read (`scan_device_id_read`, empty when nothing matched), the raw barcode text (`scan_barcode_text`) and OCR text (`scan_ocr_text`), match result, match source, no-match reason (§13.1), app version and phone model, and a presigned photo view link that expires after 7 days. The task scanner accepts only a barcode or OCR text that matches the expected Netbox id; a non-matching barcode is kept only as raw barcode text. So an "expected A, read B" pair can already be recovered from the barcode or OCR text of failed attempts, subject to log retention, and mismatch volume can be estimated from it; nothing in the app classifies "a different valid Netbox" as its own result. TAS stores no table for it, so nothing is queryable as a record; how long the log lines are kept depends on log retention, which is UNKNOWN (§19 Q60).
3. **Photo proof (fallback, and resubmission).**
   - The CSP takes a front photo and a back photo, reviews them, then taps "जांच के लिए भेजें" (send for verification).
   - The phone runs no quality check. GPS is never captured, and `is_ocr_verified` is never sent (→ ISS-NBREC-107).
   - TAS requires IN_PROGRESS, attempts below `max-verification-attempts`, and S3 URLs. Each submission writes a verification record (attempt number, submission time, verdict time, status, rejection reason and its source), so the time of every photo submission is already stored (§4.2). It then moves the task to VERIFICATION_PENDING, forwards the photos to the external verifier without waiting, and starts a timeout of `verification-timeout-hours`. The field defaults (2 attempts, 48 h) never apply: the keys are bound with no fallback and no profile or deployment file in the repo sets them, so the deployed values are UNKNOWN (§19 Q2).
   - **Outcomes:**
     - **REJECTED, attempts left** → IN_PROGRESS with `VERIFICATION_REJECTED_RETRY`. A blank reason is replaced with "Photos unclear — please resubmit" (→ ISS-NBREC-43).
     - **REJECTED, attempts exhausted** → IN_PROGRESS but not actionable, `VERIFICATION_REJECTED_FINAL`. The CSP sees "फ़ोटो वेरिफिकेशन असफल · Wiom देख रही है" (photo verification failed · Wiom is looking into it). TAS still publishes `ES_NBREC_VERIFICATION_REJECTED`, but nothing subscribes to it. The app hides every photo entry point and also blocks the scan; "wiom को वापस भेजें" (report-unable) remains available (→ ISS-NBREC-03).
     - **Timeout** → rejected with the literal reason `VERIFICATION_SERVICE_TIMEOUT`, shown verbatim to the CSP as "कारण: VERIFICATION_SERVICE_TIMEOUT"; the timed-out submission still counts as an attempt (→ ISS-NBREC-04).
     - **APPROVED (automated)** → advisory only; the task stays VERIFICATION_PENDING and the Wiom Ops override is then refused (→ ISS-NBREC-02).
     - **Wiom Ops Approve in Hub, while verification is PENDING** → completes the task immediately.

### 5.5 Report unable

- **The sheet.**
  - Heading: "पिकअप ना करने का कारण चुनें" (choose why you couldn't pick up).
  - Deduction line, shown only when the backend supplies `sd_deduction_display`: "नेटबॉक्स पिकअप ना करने पर {₹200} सिक्योरिटी डिपॉज़िट से काटे जाएँगे" ({₹200} will be deducted from your security deposit if you don't pick up the Netbox).
  - Five reasons: customer unreachable, refused, address not found, Netbox damaged, other. "Other" needs 3–200 characters of text, enforced by the CSP app only (→ ISS-NBREC-173).
  - Warning (Hindi) "आपके पास से पिकअप टिकट हट जाएगी और व्योम इस पर काम करेगा"; English label "Pickup ticket will be removed from you and Wiom will handle it" (→ ISS-NBREC-05).
- **Behaviour.**
  - Allowed only from PENDING_PICKUP or IN_PROGRESS.
  - The success toast "जानकारी भेजी गई — यह काम बंद हुआ" (information sent — this task has been closed) is shown before the API call returns (→ ISS-NBREC-97). On success the app removes the card locally and then refreshes the feed; whether the closed pickup reappears in the group depends on its last attention time (§5.1, → ISS-NBREC-176).
  - TAS stores only the optional free text, and the CSP app sends free text only for "other". The reason code is logged and dropped (→ ISS-NBREC-39).
  - Report-unable writes no timeline entry (→ ISS-NBREC-98).
  - Asset Custody moves the Netbox **straight to LOST**, which leads to the ₹200 CSP Security Deposit deduction. No Wiom follow-up task exists in code (→ ISS-NBREC-05).

### 5.6 Other CSP entry points

| Entry point | Behaviour |
|---|---|
| **Connections view, "closing" row** | Resolves the task by connection id and opens the pickup detail screen as family `NETBOX_RETURN`. Its start button opens the older pickup flow, which finishes with TAS submit-proof (photo) or the TAS recovery-confirmed command (scan); nothing in that flow calls accept-customer-return. With no back photo, it sends the front photo as the back photo as well (→ ISS-NBREC-44). |
| **Netbox tab → "Accept Return"** (customer walks in) | The list contains only CUSTOMER_RECOVERY_PENDING Netboxes that have a pickup task; tapping one opens the pickup detail screen. Its accept-customer-return fallback is unreachable from this list (→ ISS-NBREC-133). |
| **Netbox tab → Netbox detail → "I have collected this NetBox"** (secondary button, shown for a CUSTOMER_RECOVERY_PENDING Netbox with a pickup task) | Runs the older pickup flow without a view model, so the scan itself calls nothing. When the CSP closes the "verification pending" screen, the app calls accept-customer-return: no ₹50 and no task close (→ ISS-NBREC-09, ISS-NBREC-44). |
| **CSP custody scan** (Netbox tab, "confirm custody") | Offered for every CUSTOMER_RECOVERY_PENDING Netbox. Moves the Netbox to IDLE with `CSP_PICKUP` and emits `DEVICE_RECOVERY_CONFIRMED`, which pays ₹50 and completes the task from any active state. This is the only in-app way to finish after an automated approval or a final rejection (→ ISS-NBREC-02, ISS-NBREC-03, ISS-NBREC-60). **It is a separate recogniser** from the task's OCR/barcode scan, with its own frame analyser, label check and Netbox-id extraction, so a CSP whose task scan fails may or may not succeed here. It runs inside a server scan session, one open session per CSP, capped at `custody-scan-attempts` and lapsing after `custody-session-lapse-minutes` (both bound with no fallback; prod UNKNOWN). **It has no expected Netbox.** The app sends whatever id it extracts from the label, and Asset Custody resolves that id against custody, first by the caller's CSP, then by custody state (outcomes by state in §13.2). Scanning a different Netbox from a CUSTOMER_RECOVERY_PENDING Netbox's detail screen therefore resolves the scanned Netbox, not the one whose screen was open. An unresolved read (no read, or an id custody does not know) spends an attempt and returns NOT_FOUND_RETRY, then NOT_FOUND_EXHAUSTED. A Netbox mapped to another CSP returns BLOCKED_OTHER_CSP and writes a cross-CSP flag record (Netbox, scanning CSP, mapped CSP, scan photo, a support reference "CXF-<Netbox>-<date>", reviewed = false) plus `CROSS_CSP_FLAG_RAISED`; nothing reads or reviews these flags (→ ISS-NBREC-197). On success for a recovering Netbox the confirm sheet shows the consequence `CLOSE_PICKUP` and no amount: the bonus preview and the bonus are always empty. An exhausted or lapsed session is not reused: the next scan mints a fresh session with a full allowance, so the cap limits attempts per session, not per Netbox. The scan photo is kept only in the custody audit log (→ ISS-NBREC-174). |
| **Netbox tab → pickup cohort list** (PENDING and FAILED tabs) | Opens from the Netbox home pickup card, and from the "सारे नेटबॉक्स देखे" (view all Netboxes) link on the pickup-failed deduction breakdown, which lands on the FAILED tab. **It is not a task list.** It is backed by Payment Settlement's ₹200 dues (`CUSTOMER_NONRECOVERY`). The PENDING tab ("about to be charged") shows only PENDING dues that will settle on the next cadence date, by the same rule the settlement run uses; dues with no settlement date (no go-live), dues dated beyond the next cadence date and NOT_COLLECTABLE dues are left out. The FAILED tab ("already charged") shows SETTLED dues. REVERSED and MANUAL_REVIEW_REQUIRED dues appear on neither. Each row carries the Netbox id, amount, `scheduled_settlement_date` or `settled_at`; the group carries `next_deduction_date`. Completed, rescued and reversed pickups never appear, and a report-unable or swept Netbox appears only through its ₹200 due. |
| **Netbox tab → Netbox detail, for a CUSTOMER_RECOVERY_PENDING Netbox (reward line)** | A second reward promise, separate from the pickup detail's (§5.2). Guidance line `detail.guidance.recoveryPending`: "नेट बॉक्स समय से वापस लाएं और {amount} तुरंत पाएं" (Return the NetBox on time and get {amount} instantly), filled from this screen's own `recovery_reward_display`. Its window is the TAS task's `deadline_at` only while the task is CSP-actionable. Otherwise (photos under review, after a final rejection, or no task found) it is custody's `recovery_pending_since` + 30 days, a number hard-coded in the gateway; with no deadline at all, the reward is shown. It is null for every other custody state. So during photo review or after a final rejection, the pickup detail shows "-" while this line still promises ₹X. Neither surface reads Compensation's `recovery-max-window-days` (→ ISS-NBREC-199, ISS-NBREC-89). The amount has the same ₹50 fail-open fallback (→ ISS-NBREC-198). |
| **Netbox tab → Netbox detail, for a LOST Netbox** | The one per-Netbox record a CSP can open. The gateway assembles it from Asset Custody (with its timeline), TAS, Payment Settlement and Compensation. The banner is chosen by `lost_reason` and by whether the `REVERT_CONDITION` action is present. The deduction date is looked up only in PENDING `CUSTODY_LOSS` (Path A) dues. For a Path B Netbox (report-unable or 30-day sweep) this means: the app's "नेटबॉक्स पिकअप नहीं कर पाए / {amount} सिक्योरिटी डिपॉज़िट से काटा गया" (couldn't pick up the Netbox / {amount} deducted from Security Deposit) banner never shows, because it keys on `PICKUP_FAILED`, which is never written; the app always shows the amber "नेटबॉक्स गुम मार्क किया गया" (Netbox has been marked lost) with no amount and no date, before and after the ₹200 is taken; and a "मिल गया" (found it) revert stays on offer that Asset Custody rejects once the due is settled (→ ISS-NBREC-177). |
| **Full-screen notification overlay for `NETBOX_RETURN`** | Routes to the older pickup flow. |
| **Loss declaration from CUSTOMER_RECOVERY_PENDING** | The app offers no button for this state (only confirm-custody, plus "view pickup task" when one exists). The gateway's report-condition endpoint has no state guard, so a direct API call still reaches it (→ ISS-NBREC-10). |
| **Netbox tab → report condition DAMAGED** | Not a condition record. For DAMAGED the gateway only calls Asset Custody's initiate-return, so the result is a plain CSP-initiated return (IDLE → RETRIEVAL_PENDING, cancellable, carry fee paused); the condition is neither stored nor sent to Asset Custody. The app also drops the DAMAGED option for IDLE, RETRIEVAL_PENDING and CUSTODIED Netboxes, which open the mark-lost sheet instead. So no way exists to record the condition of a Netbox the CSP holds. Its only guard, like initiate-return's, is the CSP-scoped state read, which also serves past holders, and Asset Custody does not compare the caller with the custodian, so a past holder can move the current holder's Netbox to RETRIEVAL_PENDING (→ ISS-NBREC-191). |
| **How the Netbox-tab screens find the pickup** | Netbox-tab views are keyed by the custody `csp_id`. For a CUSTOMER_RECOVERY_PENDING Netbox the gateway looks up the TAS task by last connection id **plus the custody CSP**. If the task and custody ever named different CSPs, the original CSP's screen would find no task (and fall back to URGENT with no deadline), and the other CSP's Netbox tab would never list the Netbox. Task and custody CSP must agree for these screens to show the pickup. |

---

## 6. Technician journey

- **What the Technician sees.** The Technician's app calls the v1 home feed. For the Technician role the gateway keeps only the cards whose executor is the caller, and for NBREC the executor is the assigned member. A Technician therefore sees only the pickups delegated to them. A task reassigned away from them simply disappears from the feed; opening it by id returns an error (→ ISS-NBREC-106).
- **Screens.**
  1. **S02**, an explicit accept labelled "पिकअप शुरू करें" (Start pickup), which acknowledges the task. Because the CSP app acknowledges before delegating, a delegated pickup reaches the Technician already IN_PROGRESS (display DELEGATED_IN_PROGRESS) and opens on S03. S02 is practically reachable only for PENDING_PICKUP tasks assigned some other way. The label "पिकअप स्वीकार करें" (accept pickup) exists only in the CSP app's label file.
  2. **S03**, primary button "पिकअप पूरा करें" (complete pickup), which leads to the camera or OCR, plus report-unable.
  3. **S04**, retry, also with report-unable.
  4. **S06**, resolved, with a reward dialog. The app passes an amount (falling back to "₹50"), but neither of its templates uses it: the dialog reads "नेटबॉक्स {netboxId} की पिकअप पूरी हो गई — कोई और काम बाकी नहीं।" (Netbox {netboxId} pickup complete — nothing more to do), and the scan-success sheet "नेटबॉक्स {netboxId} की पिकअप पूरी हो गई।" (Netbox {netboxId} pickup complete). Labels load only from files bundled in the app, so no remote copy changes this. A Technician never sees an amount or a wallet credit.
- **Which screen opens.** The app picks the screen from the gateway display state (§5.1) and the reason code, from a fixed list:

| Display state | Reason code | Screen | Actions |
|---|---|---|---|
| PENDING_PICKUP, DELEGATED_NOT_STARTED | any | S02 | Accept only; **no** report-unable |
| IN_PROGRESS, DELEGATED_IN_PROGRESS | `PICKUP_ACKNOWLEDGED` | S03 | Complete pickup; report-unable |
| IN_PROGRESS, DELEGATED_IN_PROGRESS | `VERIFICATION_REJECTED_RETRY` | S04 | Retry; report-unable |
| DELEGATED_IN_PROGRESS | any other | S03 | Complete pickup; report-unable |
| PROOF_SUBMITTED, VERIFICATION_PENDING | any | S05 | None (passive) |
| RESOLVED, VERIFIED | any | S06 | OK |
| Anything else, including DELEGATED_OVERDUE, PICKUP_OVERDUE, CANCELLED, FAILED, and a self IN_PROGRESS task with another reason code | — | UNKNOWN | No bottom button and no banner |

  The gateway emits DELEGATED_OVERDUE for a delegated PENDING_PICKUP task that is OVERDUE, so such a task would open as a dead screen. Today that is practically unreachable, because the CSP app acknowledges before assigning (→ ISS-NBREC-101) and OVERDUE needs the scheduler (→ ISS-NBREC-01) (→ ISS-NBREC-178).
- **Report-unable** from this app sends the reason code with no free text, including for "other" (→ ISS-NBREC-39, ISS-NBREC-173).
- **Scan completion.** The Technician's app OCR confirm has the same swallowed-failure defect as the CSP app: only 403 and 409 reach a failure state, and every other failure still shows the scan-success reward sheet. It also uploads a blank 1×1 image as proof, and when the Netbox id is missing from the screen's navigation it sends the task id as the Netbox id. The scanner then accepts any plausible id, TAS rejects the command with 400 (Netbox mismatch), and the app swallows that too and reports the pickup complete (→ ISS-NBREC-186).
- **No member-level guard.** TAS does not check that the caller is the assigned member (→ ISS-NBREC-63). The identity needed for one is already available: the gateway token carries `cspUserId`, `userId` and `roles`, the gateway forwards it to TAS, and TAS decodes the caller's `cspUserId` and Technician role on every request; the install task already uses them (§5.3, §11.5). The NBREC commands do not read them, and NBREC's own assignee-aware guard (GUARD-ES-NBREC-03) is written but not called (§11.5).

---
## 7. Customer journey

1. **Asks to return.** The customer chooses a method:
   - **self-drop** card: "Full security refund", or the full amount as "money" for migrated customers (→ ISS-NBREC-85);
   - **home pickup**: refund = deposit − pickup charge.

   Migrated customers see "reward" wording instead of "refund". Self-drop needs `partnerDetails`, meaning the CSP's address and mobile, which are also stored on the customer SD order; the copy says "Wiom Care Center" (→ ISS-NBREC-80). The source is the legacy partner-service (not readable; prod base URL `partner-service.i2e1.in`), looked up by the customer's partner account id (`lcoAccountId`); customer-java uses the same lookup when it creates the order. Only a free-text address and a mobile number are read: no coordinates and no opening hours, and the map link is always empty. If the lookup fails, the address and mobile stored on the order are used.
2. **Enters and verifies a UPI ID** (§3.2). If the name is empty, the save fails and the app shows that the UPI ID is invalid (→ ISS-NBREC-31).
3. **Messages.** Message orchestrator workflows are triggered (§14.2). Their content is not in code.
4. **Pickup happens, or not.** The customer sees no CSP-side state. Customer state and chat state are driven by the **legacy record**:
   - `CustomerState`: `INACTIVE_PICKUP_PENDING` or `ACTIVE_PUTCREATED`.
   - Chat states: `ACTIVE_PUTCREATED` or `INACTIVE_PICKUP_CREATED`.
   - **`GetCustomerStatus`** answers by the plan window (ACTIVE before expiry, GRACE after it) only when the order status is null, CLOSED, ROUTER_REFUND_ORDER_CREATED or ROUTER_PICKED_BUT_NO_UPI. While the Netbox is attached in that case it returns GRACE indefinitely after expiry (→ ISS-NBREC-147). With an order in ROUTER_REFUND_ORDER_PROCESSING, _FAILED or _COMPLETED, an attached Netbox returns that order status instead. A detached Netbox with a null or CLOSED order returns ROUTER_REFUND_ORDER_COMPLETED, even if no refund was paid. "Detached" means the NAS is not returned by the legacy remote-service lookup (`remote.i2e1.in`); it is **not** inventory-service, so writing inventory-service changes nothing here, and a lookup error counts as attached. The status moves off GRACE only when the order leaves the plan-window set (for example the `ROUTER_PICKED` close) or the NAS drops out of that remote lookup; so does a customer whose NAS id cannot be resolved (→ ISS-NBREC-88). With no plan found, or on any exception, it returns GRACE.
5. **Cancelling the return.**
   - The cancel row shows only while the order is `CREATED`, and the chat cancel intent needs app version ≥ 3094.
   - Backend precondition: an **OPEN legacy `ROUTER_PICKUP` record**.
   - **Plan active:** Connection Lifecycle cancel-deactivation runs first and must succeed. Then the customer SD order is closed (best-effort), then the legacy record is closed (`CUSTOMER_RECHARGED_V2`), then workflow `cancel_netbox_pickup_plan_active`.
   - **What the cancel does on the CSP side.** Cancel-deactivation is accepted only when the deactivation reason is `USER_DEACTIVATION_REQUEST`. It is then handled as a rescue: Connection Lifecycle emits `CL_CONNECTION_RESCUED` (plus `CL_CONNECTION_ACTIVATED` if the connection goes back to ACTIVE, §4.3). Asset Custody moves the Netbox back to DEPLOYED and emits `DEVICE_RESCUED`, and TAS cancels the pickup task as `RESCUED` (§11.3).
   - **Plan inactive** (including when the plan lookup fails): only workflow `cancel_netbox_pickup_plan_inactive` runs, and the response still says cancelled. **The order, the legacy record and the CSP pickup stay open** (→ ISS-NBREC-73).
   - **Every failure is answered with HTTP 200** and a failure body, including "No open device pickup found to cancel" and a failed CSP-side cancel-deactivation. The app treats any HTTP 2xx as success and clears its local order status before refreshing, so the cancel row disappears even when the cancel failed (→ ISS-NBREC-74).
6. **Refund.** Once the Netbox is confirmed picked (§16.3):
   - **UPI ID present:** payout starts (`PROCESSING`), workflow `router_pickup_ticket_resolved`. On Razorpay success the status becomes `SUCCESSFUL` and `router_refund_completed` is sent.
   - **Asynchronous failure.** customer-java maps every payout result that is not SUCCESS to FAILED. payments-service publishes a failure for `PAYOUT_REVERSED`, and also for a `PAYOUT_FAILED` that its own guard rejected after success. The order update has no status check, so a SUCCESSFUL order can later flip to FAILED. **No customer message is sent on FAILED.** If customer-java's call to the customer profile service fails, the update is lost and the order stays PROCESSING (→ ISS-NBREC-65, ISS-NBREC-66).
   - **The payout request itself fails** (payments-service returns an error): the service writes FAILED and then raises the error inside the same transaction, so both the PROCESSING and FAILED writes are rolled back and the order stays in its earlier state (→ ISS-NBREC-24).
   - **No UPI ID:** status `ROUTER_PICKED_BUT_NO_UPI`, workflow `router_pickup_resolved_upi_missing`. There is no recurring reminder schedule; the only other prompt is the Hub "Send UPI reminder" button (→ ISS-NBREC-137). Adding a UPI ID later first sends `removed_check_deposit_refund_status` and then triggers the payout. If that payout request fails, the new UPI ID is rolled back too, but the message has already gone (→ ISS-NBREC-24).
   - **Resubmitting a UPI ID does not retry a payout.** On a `FAILED` or `PROCESSING` order the update is refused, and the existing-order path only fills in a missing UPI ID (→ ISS-NBREC-25).
7. **Display gaps in the customer app.**
   - The app never shows the actual late fee (→ ISS-NBREC-85).
   - The pickup summary screen's arithmetic disagrees with the backend (→ ISS-NBREC-86).
   - The `addupipage` deeplink can flip the order to self-drop (→ ISS-NBREC-72).

---

## 8. Wiom Ops team journey

The Wiom Ops team acts on this workflow only through Wiom Hub. Every internal endpoint behind these screens relies on network trust: no user token is verified and the actor is self-asserted (→ ISS-NBREC-59, ISS-NBREC-136).

**How Wiom Hub reaches the CSP platform.**
- Every Hub call goes through the internal-hub proxy (`internal-hub.i2e1.in/<service>`): csp-gateway, TAS and Asset Custody included. The proxy is internal-user-service, which is not readable.
- The Hub sends its own login token as `Authorization: Bearer`.
- csp-gateway permits every request at its security chain and knows only its own CSP token. Its token filter returns 401 for any Bearer token it cannot parse as its own, so how Hub calls pass it (the proxy removing or replacing the Hub token, or a shared key) is UNKNOWN (§19 Q43).
- The only existing pattern for a Hub actor inside the CSP platform (Compensation, RV, Recharge Automation) is an `X-User-Token` header decoded **without** signature verification, plus `X-User-Roles` "injected by the hub proxy". No CSP-platform service holds a key or issuer to verify a Hub token (→ ISS-NBREC-59).

| Screen | What the Wiom Ops team can do | Notes |
|---|---|---|
| CSP Asset → **Netbox Pickup Tickets** (NBREC) | List pickup tasks; filter by state, verification status, CSP (id or name) and Netbox id; rows carry the CSP name; open a task to see the front and back verification photos (links valid for `nbrec.photo-presign-ttl-seconds`; not the scan proof reference); **approve or reject** photo proof. | Approve completes the task immediately. Both work only while verification status is PENDING (→ ISS-NBREC-02). The state filter offers no PENDING_PICKUP, although TAS's list accepts any task state (→ ISS-NBREC-94). The reject dialog checks only for a non-blank reason; the server needs 10–500 characters (→ ISS-NBREC-169). **Backing reads:** gateway `/api/internal/nbrec/router-tickets` → TAS `/api/internal/nbrec/candidates` (filters CSP, Netbox id, verification status, state; returns task id, CSP, Netbox id, state, verification status, attempts, the front and back verification photo URLs and creation time, but not the scan `proof_reference`, `recovery_method`, `deadline_at`, `recovery_pending_since`, `updated_at`, reason code, assignee, zone id, locality or closure fields). Asset Custody's `/api/internal/netbox-custody` (filters Netbox id, CSP, multi-value custody status, Netbox type), which the Hub already calls directly for the Asset Ledger, is the existing custody-led list. |
| Same screen → **"Raise Ticket"** (Blocked pickup) | Evaluate a Netbox stuck in LOST or WRITTEN_OFF whose connection is PENDING_DEACTIVATION, then confirm. Confirm re-enters the Netbox into CUSTOMER_RECOVERY_PENDING and re-raises the pickup task. | §11.4; → ISS-NBREC-11, ISS-NBREC-49, ISS-NBREC-112 |
| CSP Asset → **Asset Ledger** → "Mark as lost" | Quote and confirm a loss for a CSP-held Netbox. | Offered only for IDLE, CUSTODIED and RETRIEVAL_PENDING (→ ISS-NBREC-155). Priced under Path A (§9.3). |
| **Pickup Tickets** (legacy) | Approve or reject partner-slot router-verification rows. | A different store from the NBREC screen; neither affects the other (→ ISS-NBREC-77). Whether rows are still produced is UNKNOWN (→ ISS-NBREC-76). |
| Customer → **Net Box Return Requests** | See the customer SD amounts; **waive the late fee** (once, in CREATED or ROUTER_PICKED_BUT_NO_UPI); send a UPI reminder. | No control to raise a pickup, retry a payout, edit the UPI ID or close the order (→ ISS-NBREC-95). The whole refund block is hidden when the refund total is ≤ 0 (→ ISS-NBREC-170). |
| Customer → customer detail: alternate numbers and home address | Add or remove the customer's alternate numbers (`CUSTOMER_MODULE_UPDATE_ADDITIONAL_NUMBERS`; at most 1 by default); edit the home address (`CUSTOMER_MODULE_UPDATE_CUSTOMER_ADDRESS`, customer-java `PATCH /WgPolicy/UpdateCustomerAddress`). | Alternates are dialled by the CSP's next masked call (§5.2). The address edit changes customer-java's record only; a TAS pickup task keeps the address snapshot it took at creation (§4.2). |
| Customer → customer detail: swap Netbox ("NAS swap") | Swap a faulty Netbox for another through inventory-service (§16.6). | Asset Custody is never told, so custody keeps the old Netbox on the connection (→ ISS-NBREC-195). |
| Customer exit | Raise and approve a customer exit. | Starts no recovery (→ ISS-NBREC-33). |
| **Kapture** (third-party CX tool, used by Wiom CX users, not Wiom Hub) | See the legacy `ROUTER_PICKUP` record; resolve it as "Router Picked" or "Customer Recovered". | Legacy record only, never NBREC. "Router Picked" closes it as `ROUTER_PICKED` and triggers the full customer-java completion and the customer SD refund, with no custody check (§2, §16.3). Needs `ENABLE_KAPTURE` and `ENABLE_KAPTURE_WEBHOOK`; prod UNKNOWN (§19 Q50). |

What the Wiom Ops team cannot do anywhere: move a pickup task to another CSP (→ ISS-NBREC-36); act on a task after an automated approval or a final rejection (→ ISS-NBREC-02, ISS-NBREC-03); record a customer-returned or internally recovered Netbox through a screen (→ ISS-NBREC-163); see or review the cross-CSP flags raised when a CSP scans a Netbox mapped to another CSP (→ ISS-NBREC-197).

---
## 9. Money

| Money effect | Decided by | Moved by | Amount | From / to |
|---|---|---|---|---|
| Recovery payout | Compensation OS | Payment Settlement OS | ₹50 (local value; prod UNKNOWN) | Wiom → CSP wallet |
| Non-recovery deduction (Path B) | Compensation OS | Payment Settlement OS | ₹200 (code default) | CSP Security Deposit → Wiom |
| Custody loss (Path A) | Compensation OS | Payment Settlement OS | Age band × full cost, floor ₹300 | CSP wallet, then future credits |
| Carry fee | Asset Custody OS (units), Compensation OS (rate) | Payment Settlement OS | Units × rate (prod UNKNOWN) | CSP wallet |
| Customer SD refund | customer profile service | payments-service (Razorpay) | Deposit − charges, ≤ ₹500 | Wiom → customer UPI |

**Service tasks carry no payout.** Compensation subscribes to no SRS service-request or service-task event, so resolving a service request pays the CSP nothing. A CSP's earnings on a connection come from recharge credits (`RECHARGE_CONFIRMED`) and healthy-cycle confirmation; service-request handling affects quality scoring and TAT (through SRS's resolution signal), and reaches money only indirectly through quality evaluation, which was not traced here. On a lapsed connection the CSP earns again only when the customer recharges (§16.7).

### 9.1 CSP payout for recovery (₹50)

- **Trigger.** Asset Custody emits `DEVICE_RECOVERY_CONFIRMED`. Compensation then emits `COMP_RECOVERY_PAYOUT_ISSUED`, and Payment Settlement credits the wallet.
- **Who owns what.** Compensation OS decides the payout; Payment Settlement OS moves the money.
- **Paths that pay:**
  - the TAS pickup is confirmed (method `CSP_PICKUP`);
  - the CSP scans to confirm custody (`CSP_PICKUP`);
  - a warehouse return of a Netbox in CUSTOMER_RECOVERY_PENDING (`RETURNED_TO_WAREHOUSE`), which pays **even when a 3PL returned it** (→ ISS-NBREC-13);
  - the internal-recovery endpoint, for which **no caller was found** (→ ISS-NBREC-163).
- **The recovery-confirmation endpoints trust the caller.** They accept any recovery method by name, do not check that the named CSP holds the Netbox, and Compensation credits the CSP named in the request. The only guard is that the Netbox is in CUSTOMER_RECOVERY_PENDING (→ ISS-NBREC-20, ISS-NBREC-18, ISS-NBREC-60).
- **Method gate.** `CSP_PICKUP`, `CUSTOMER_RETURN` and `RETURNED_TO_WAREHOUSE` pay. `INTERNAL_TEAM`, `INTERNAL_TEAM_DIRECT` and unknown methods get ₹0. An unknown method is logged, marked processed and paid nothing, so the event cannot be replayed later: a new paid method that Asset Custody emits before Compensation knows it pays nothing, permanently. A new unpaid method needs no Compensation change.
- **₹0 outcomes leave only a log line.** An unknown method, an internal-team method or an SLA breach writes no ledger row and emits no event; the event is just marked processed.
- **Proof.** `DEVICE_RECOVERY_CONFIRMED` never carries a proof: Asset Custody's recovery-confirmed request has no proof field, and all three emitters set it to null (→ ISS-NBREC-174).
- **Amount.** A flat `recovery-payout-amount-paise`. Config binds it with **no fallback**, so the field default of 5000 (₹50) never applies; the service fails to start without it. The prod value is UNKNOWN; ₹50 is the local-config value and the gateway's display fallback, used whenever the gateway's read of Compensation fails (→ ISS-NBREC-58, ISS-NBREC-198). There are no tiers, no on-time vs late rates and no multiplier.
- **SLA gate.** When the event carries the time the Netbox entered recovery, no payout is made if confirmation comes more than `recovery-max-window-days` (30, code default) after it. **The gate is skipped when that time is null, and it is null on the main TAS route and the internal-recovery route** (→ ISS-NBREC-47).
- **Other gates.** None. There is no posture, fraud-hold, enforcement or exit check (→ ISS-NBREC-125).
- **Once per recovery spell** is guaranteed only by Asset Custody's rule that a Netbox must be in CUSTOMER_RECOVERY_PENDING. Compensation and Payment Settlement dedupe per event, not per Netbox. A Netbox that re-enters CUSTOMER_RECOVERY_PENDING (rescue then re-churn, or a Blocked-pickup correction) can earn again (→ ISS-NBREC-115). No per-spell id exists to key on: Asset Custody's custody episode spans dispatch to warehouse return and can hold several recovery spells (§4).
- **Timing.** Credited to the wallet **immediately on receipt**. A liability auto-adjust (`LIABILITY_AUTO_ADJUST`) then discharges outstanding CSP liability, computed on the gross amount. The pre-credit sweep of carry-fee overflow dues always finds nothing, because carry-fee overflow lives in the liability ledger, not in loss dues (→ ISS-NBREC-130).
- **Ledger label.** The wallet records **every** recovery payout as `RECOVERY_RETURN` ("Recovery Payout — Customer Return"); `RECOVERY_PICKUP` is never written (→ ISS-NBREC-116).
- **Tax.** TDS section 194H applies: 2% standard, 20% on PAN failure. Two flags gate it, `tds-register-on-credit-event-enabled` and `tds-batch-enabled`. Both default to false; prod values are UNKNOWN (→ ISS-NBREC-127).
- **What the CSP sees.**
  - **Earnings screen** (gateway assurance strip → Compensation's current-period summary and earnings breakdown, not Payment Settlement): the gross `RECOVERY_PAYOUT_CREDIT` rows of Compensation's entitlement ledger, grouped by month (the first seven characters of the earning period id). Every paid method (`CSP_PICKUP`, `CUSTOMER_RETURN`, `RETURNED_TO_WAREHOUSE`) falls in one "pickup" section, with a rate breakdown of amount × count.
  - **Wallet** (Payment Settlement): the credit under the `RECOVERY_RETURN` label (→ ISS-NBREC-116), followed by any `LIABILITY_AUTO_ADJUST` debit with the same reference id. The wallet filter is `recovery`, labelled "Recovery reward". So the earnings figure (gross) and the wallet effect (net of auto-adjust) can legitimately differ for the same pickup, and fixing the wallet label does not change the earnings screen.
  - The push `compensation_pickup_credit_issued` is sent **only for `credit_type=RECOVERY_PICKUP`**. For customer-return and warehouse payouts the companion `wallet_credit_posted` CleverTap event is dropped too, so those credits produce no CleverTap event at all (→ ISS-NBREC-117).
- **Traceability by Netbox.** A paid recovery writes a Compensation entitlement-ledger row carrying the Netbox id (also as its program reference). The wallet entry's remarks carry the connection id (when known), the Netbox id and a field named `recovery_confirmed_at`, which actually holds Compensation's payout issue time (when Compensation processed the event), not custody's confirmation time; custody's time is the `confirmedAt` on `DEVICE_RECOVERY_CONFIRMED` and in the custody audit log, and the gateway's wallet ledger exposes `netbox_id` and `device_id`. So paid credits can be traced per Netbox. There is **no per-task or per-Netbox payout read** in Compensation; the gateway's client for one is an unwired stub that always returns an empty amount.
- **No ₹50 is paid for** a rescue, accept-customer-return, a LOST Netbox that is later found (scan or self-revert), or a recovery after the Netbox was marked LOST (→ ISS-NBREC-126).

### 9.2 CSP deduction for non-recovery (₹200, "Path B")

- **Trigger.** Asset Custody custody change to LOST with `lost_reason=NOT_RECOVERED_FROM_CUSTOMER`. This happens after the 30-day sweep or on a CSP report-unable.
- **Pricing (Compensation).** A flat `deviceNonrecoveryChargePaise`, code default 20000 (₹200). No yml binds it, so the code default applies unless Parameter Store overrides it. Category `CUSTOMER_NONRECOVERY`. Compensation emits `COMP_DEVICE_LOSS_LIABILITY`.
- **Displayed vs charged.** The ₹200 **shown** to the CSP is a separate Asset Custody value, `customer-non-recovery-sd-deduction-paise` (20000, prod yml) (→ ISS-NBREC-53). Compensation's loss-valuation params endpoint, which keeps the ₹50 display equal to the payout (§5.2), does not return the Path B charge, so no display-equals-charge link exists for the ₹200.
- **Collection (Payment Settlement).**
  - A `recoverable_due` is created as PENDING. `chargeable_from` is the loss time plus `nonrecovery-cool-off-days`.
  - It settles on the first `loss-cadence-days-of-month` date **strictly after** the base date. The base date is the later of `chargeable_from` and the due's creation date, both in IST. A due never settles on the day it is created or becomes chargeable, so a due whose base date falls on a cadence date waits for the next one (about 15 days with a 1st/16th cadence).
  - The cool-off and cadence keys are bound with **no fallback**; the Java defaults (0 days; 1st and 16th) never apply. QA sets the cool-off in yml; prod reads both from Parameter Store, so prod values are UNKNOWN. The cadence must match Asset Custody's separate carry-fee cadence, and only a comment enforces that (→ ISS-NBREC-159).
  - It is taken **only from the CSP Security Deposit, all or nothing**. If the deposit balance is too low, nothing is deducted, the attempt is logged as `INSUFFICIENT_DEPOSIT`, and the due rolls to the next cadence date on or after tomorrow, with no attempt cap (→ ISS-NBREC-50).
  - **Top-up signal.** Before the deduction, the service checks the deposit balance minus the due. If that would fall below `sd-absolute-minimum-paise` (₹20,000), `SD_TOPUP_REQUIRED` is raised with reason `NONRECOVERY` and the shortfall. It is raised even when the deduction then fails, so it repeats on every cadence attempt (→ ISS-NBREC-124).
  - **Go-live.** A due created before the CSP's `go_live_at` is `NOT_COLLECTABLE`. If the CSP has **no** `go_live_at`, the due is created PENDING with no settlement date. When the Wiom Ops team later sets `go_live_at`, a self-heal pass dates the due, or marks it NOT_COLLECTABLE if it predates go-live (→ ISS-NBREC-51).
  - **During exit.** Reconciliation skips every CSP whose wallet is SETTLING, and the final deposit refund does not net open dues (→ ISS-NBREC-52). Even if Payment Settlement reported a residual, Exit OS would ignore it: it never stores the residual, so its financial status and its re-entry liability check cannot reflect Netbox dues (→ ISS-NBREC-189).
  - **Order within a cycle.** CUSTODY_LOSS and DAMAGE dues settle before CUSTOMER_NONRECOVERY dues.
  - **Projected date.** Each due already carries its `scheduled_settlement_date`. The only endpoint that projects a date before a charge exists (the mark-lost preview params) covers `CUSTODY_LOSS` only: now + custody-loss cool-off, then the next cadence date strictly after. No equivalent exists for a Path B due; one would need `nonrecovery-cool-off-days` with the same cadence resolver.
- **What the CSP sees.** The push `device_loss_sd_deducted` (page `LOSS_BATCH_SUMMARY`, `pn_type=DEVICE_PICKUP_FAILED_SD_DEDUCTED`) bypasses DND. The pickup-failed deduction breakdown in the Netbox tab adds a subline when at least one Netbox is listed: "If you bring the Netbox back, scan it to get your deducted security deposit refunded." It also adds a "सारे नेटबॉक्स देखे" (view all Netboxes) link to the pickup cohort list on the FAILED tab. That list is a list of ₹200 dues, not of pickup tasks (§5.6). The per-Netbox detail screen for a Path B LOST Netbox never shows the ₹200, its date or that it was collected, and keeps offering a revert that fails after collection (§5.6, → ISS-NBREC-177).
- **Reversal.** The deduction is reversed only on some routes:
  - **A CSP custody scan of the LOST Netbox** (`DEVICE_CUSTODY_RECONFIRMED`). Payment Settlement acts only when the source state is LOST, on the latest PENDING or SETTLED due. A PENDING due is set to REVERSED with no money moved. A collected due is refunded **to the pocket it came from**: a WALLET or LOSS_EXCESS due is credited to the wallet as a settlement correction (swept by liability auto-adjust); an SD due, which is always the case for Path B, goes back to the CSP Security Deposit as a deposit-ledger row `LOSS_CHARGE_REFUNDED` (reason `LOSS_CHARGE_REVERSAL`), which is not swept. Any other source sends the due to `MANUAL_REVIEW_REQUIRED`, with no money moved and no reversal (→ ISS-NBREC-15, ISS-NBREC-16, ISS-NBREC-87).
  - **A rescue, recharge reclaim, reinstall or CSP self-revert** (self-revert is allowed only before the deduction runs). These raise a liability-reversal request. If nothing was collected, the due is REVERSED. If it was collected from the CSP Security Deposit, it is refunded there as a durable `LOSS_CHARGE_REFUNDED` row. A WALLET-sourced due is refunded as `LOSS_LIABILITY_REVERSAL_CREDIT` with no sweep; a LOSS_EXCESS due discharges the outstanding amount and refunds only the cash collected. An unknown source goes to `MANUAL_REVIEW_REQUIRED`. A NOT_COLLECTABLE or under-review due is left untouched.
  - **Not reversed by:** a warehouse return of the LOST Netbox (→ ISS-NBREC-12); a CSP accept-customer-return from LOST (→ ISS-NBREC-21); a Blocked-pickup correction (→ ISS-NBREC-11); a reversal of a WRITTEN_OFF liability, which is emitted but reverses nothing in Payment Settlement (→ ISS-NBREC-123).
  - **CSP mismatch.** If the event's CSP differs from the Netbox's CSP, the rescue route fails with an error and the recharge route skips silently; neither restores the Netbox or reverses the charge (→ ISS-NBREC-54). A self-revert by a past holder reverses nothing for the real holder (→ ISS-NBREC-61).

### 9.3 Other CSP charges touching recovered Netboxes

| Charge | Rule | Default |
|---|---|---|
| **Carry fee** | A recovered Netbox sits `IDLE` with `was_ever_deployed=true`, so it is always **eligible**, but it is not automatically **charged** (→ ISS-NBREC-55). When the Carry Fee Idle Days Threshold (`idle-threshold-days`) ends, Asset Custody decides in this order: (1) if the Netbox has been undeployed for at least the age limit **Y** (`carry-fee-max-undeployed-days`, counted from its idle start, i.e. the recovery date), it is queued for the fee with reason `AGE_LIMIT`; (2) if the CSP's free allowance **V** cannot be resolved, nothing is written and it is retried next run (→ ISS-NBREC-129); (3) if V = 0, it is queued with reason `GRACE_CLEARED`; (4) if the CSP's exempt set has room, it becomes `EXEMPT` (no fee, no notice, no progress toward the cap; re-checked daily; leaves EXEMPT at age Y); (5) if the set is full, the oldest of the set plus this Netbox is queued with reason `ALLOWANCE_EXCEEDED`. The set is ranked by first receipt, so a recovered Netbox usually ranks oldest and is the one charged (→ ISS-NBREC-56). V = ceil(D × (L + safety days)), with D from velocity tiers, recomputed by a monthly job that trims EXEMPT Netboxes as `ALLOWANCE_REDUCED`. The rollout flag `carry-fee-custodied-enabled` gates only the CUSTODIED population, not V or Y (→ ISS-NBREC-57). Once queued, the fee starts on a cadence date; the first charge is always 1 unit, then 1 unit per chargeable day, up to `carry-fee-hard-cap`. In the run that reaches the cap, the Netbox is recalled to the warehouse as a system recall (`IDLE_CARRYFEE_CAP` or `CUSTODIED_CARRYFEE_CAP`), which cannot be cancelled. A CSP-initiated return pauses the charging, but paused days still count toward the cap; at the cap the return becomes a system recall. Missed runs are back-charged up to `missed-run-catchup-window-days`, but only once the fee is already active; days missed before the first charge are not back-charged. Units are converted to money at `CARRY_FEE_RATE_PAISE_PER_DAY`. | Carry Fee Idle Days Threshold fallback 7 days (local 30). Cap fallback 25 (local 1000). Catch-up fallback 3 days. Rate bound with no fallback and validated to at least 1 paise, so the local 0 would stop the service; prod UNKNOWN (→ ISS-NBREC-58). Y, safety days, L and the velocity tiers are bound with no fallback (local Y 45, safety 3, L 5). |
| **Path A custody loss** (CSP declares loss, retrieval timeout, Wiom Ops mark-lost) | The retrieval timeout charges Path A whoever initiated the return, including system returns that wait on a Wiom agent visit (→ ISS-NBREC-183). `max(full cost × age-band rate, ₹300 floor)`. Bands are <12, 12–23, 24–35 and ≥36 months. A missing or future commissioning date prices at band 1. An unknown device type raises no charge at all (→ ISS-NBREC-14). Band boundaries differ from the damage path (→ ISS-NBREC-121). Taken from the **wallet**; the remainder becomes `LOSS_EXCESS`, recovered from future credits. Cool-off `custody-loss-cool-off-days`, bound with no fallback (QA 7; prod UNKNOWN). | Band rates and full costs have no default; the service fails to start without them; prod UNKNOWN (local 100/80/60/20%; ONT ₹1,888, router ₹1,062). Floor 30000 paise (code default). |
| **Write-off** | Computed by Asset Custody, but Payment Settlement applies ₹0, so a write-off moves no money today (→ ISS-NBREC-48, ISS-NBREC-123). | — |
| **Damage** | MINOR (₹150) and REPAIRABLE (₹300) are capped at the age-band residual of a separate ₹1,500 full cost (bands 100/70/40/20%). NON_REPAIRABLE is uncapped and reuses the Path B charge value (→ ISS-NBREC-120). Unreachable today: the classify-condition endpoint has no caller (→ ISS-NBREC-163). | ₹150 / ₹300 / ₹200 |

### 9.4 Customer SD refund

- **Formula.** `finalOrderAmount = securityDepositAmount − (lateFee + (selfDrop ? 0 : pickupCharge))`.
  - There is no floor at zero, and no upper bound before the payout cap (→ ISS-NBREC-141).
  - There are no damage, missing-accessory or partial-return deductions.
  - The pickup charge follows the customer's **choice** of method, not how the Netbox was actually recovered; the recovery method sent to customer-java is dropped (→ ISS-NBREC-142).
- **Inputs.**
  - customer-java reads `sdAmount` and `sdConfigId` from the customer record. A missing customer returns `sdAmount` 0.
  - "Migrated" is defined, for the amount lookup, as `sdConfigId`, `sdAmount` and `sdTxnId` all null. For those customers on PayG (combined setting id 22), the polygon `MIGRATED_CUSTOMER_CONFIG` is looked up at the address coordinates, or at (0,0) when there is no usable address. A lookup failure silently keeps `sdAmount` 0 (→ ISS-NBREC-71).
  - The pickup charge and late-fee tiers come from polygon config. Live values are UNKNOWN.
- **Deductions need a config id.** Late-fee tiers and the pickup charge are applied only when the order has a deposit amount above 0 and a customer SD config id. With no config id, the refund is the full deposit with no deductions (→ ISS-NBREC-143).
- **Late fee.**
  - Tiers are `days_from_expiry_start` / `days_from_expiry_end`, but the customer profile service counts days **from order creation**, not from plan expiry. The order is created at about expiry + 15 on the R15 path (→ ISS-NBREC-70).
  - At creation the fee is computed at day 0, so it is 0 unless a tier starts at day 0 (→ ISS-NBREC-139).
  - Events are scheduled per tier at order creation.
  - Each scheduled step-up reads the tiers of the customer's **current** config, not the one stored on the order (→ ISS-NBREC-140).
  - The fee is frozen once a UPI ID exists, once it has been waived, or once the order leaves `CREATED`.
  - A Wiom Hub waiver sets it to 0, once only, in `CREATED` or `ROUTER_PICKED_BUT_NO_UPI`.
- **Payout.** payments-service sends it to Razorpay in UPI mode, with payout id `WIOM_PAYOUT_<orderId>`.
  - **The hard-coded cap is ₹500, and the amount must be above 0.** Any amount outside (0, 500] fails on every attempt, and there is no split payout (→ ISS-NBREC-23).
  - A retry with the same order id returns the old transaction (`idempotentReplay`), so an order can stay stuck in PROCESSING, and a FAILED payout can never be retried (→ ISS-NBREC-25).
  - Per-customer duplicate guards are disabled; only the per-order id prevents paying twice (→ ISS-NBREC-69).
  - A payout request that fails synchronously is rolled back, not saved as FAILED (→ ISS-NBREC-24).
  - The payout event's amount field is off by 100× (→ ISS-NBREC-144).
- **When the refund is forfeited or blocked.**
  - A plan activation (recharge) closes the order in **any** status, including `ROUTER_PICKED_BUT_NO_UPI` and `FAILED` (→ ISS-NBREC-26).
  - A customer cancel closes the order.
  - A payout result arriving after the order was closed reopens it as SUCCESSFUL or FAILED; the status update has no status check (→ ISS-NBREC-64).
- **No link to CSP money.** The CSP's ₹200 deduction and ₹50 payout do not feed the customer SD order, and the customer SD order does not feed them.

---
## 10. Netbox custody after recovery

- **After a normal recovery**, the Netbox is `IDLE` in the **CSP's own stock**. It keeps its `csp_id`, stays in Netbox Risk Exposure, and goes through the free-allowance decision when the Carry Fee Idle Days Threshold passes (§9.3): it may become EXEMPT or be queued for the carry fee. The CSP app cannot tell a recovered IDLE Netbox from never-installed stock, because the gateway shows CUSTODIED as IDLE. From there it can go three ways:
  - **redeploy**: IDLE → DEPLOYED through an install, which closes the carry-fee spell;
  - **return to the warehouse**: IDLE → RETRIEVAL_PENDING → RETURNED. The warehouse return also deactivates the connection found by the Netbox's current, else last, connection id, from any non-DEACTIVATED state, so a connection revived by recharge is deactivated too (§4.3, → ISS-NBREC-07);
  - **loss**: IDLE → LOST through a CSP loss declaration or a Wiom Ops mark-lost.

  A former custodian of the same Netbox can also start a return of it through the gateway (initiate-return or report-condition DAMAGED), because those actions admit past holders and Asset Custody does not compare the caller with the custodian (→ ISS-NBREC-191).
- **What Netbox Risk Exposure gates.** Netbox Risk Exposure is the live count of the CSP's Netboxes in CUSTODIED, DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING and RECOVERY_HOLD, counted by custody `csp_id`. It feeds two things:
  - **device ordering, Stage 3 (affordability):** room = the CSP Security Deposit-backed Netbox ceiling (from Payment Settlement) − this count. If room is below the target, ordering is SOFT_BLOCKED (with a top-up amount quoted) or AFFORDABILITY_BLOCKED;
  - **the CSP's wallet deposit card:** `netbox_credit_display` = max(0, ceiling − count), and `netbox_liability_display` = the count of LOST and DAMAGED Netboxes.

  The count does not change at recovery (CUSTOMER_RECOVERY_PENDING and IDLE both count). It falls only at RETURNED, LOST, WRITTEN_OFF or DAMAGED, so a LOST Netbox frees ordering room and a recovered IDLE Netbox keeps using it until the warehouse return. Payment Settlement keeps only a projection of the count, overwritten by each exposure-change event and read by nothing; ordering and the deposit card query Asset Custody live.
- **A recovered Netbox counts as free stock for device ordering.** Ordering Stage 2 counts free stock per Netbox type as IDLE + CUSTODIED; CUSTOMER_RECOVERY_PENDING does not count. At or above `free-device-threshold-by-type` (10 for each type, prod yml) the CSP is on the hoarding path: stock gap = `target-buffer-days` (15, prod yml) × install pace − free stock, and a pace or gap of zero or less returns HOARDING_BLOCKED; otherwise the order quantity is the gap, rounded down, with no cap. Below the threshold the quantity is `max-order-quantity-by-type` (20 each, prod yml). So each completed recovery adds one unit of free stock and can push a CSP into the hoarding block, while leaving the Netbox at the customer keeps it out of the count. Carry fee is therefore not the only cost a recovered IDLE Netbox puts on the CSP (→ ISS-NBREC-187).
- **How a return is physically collected.** The CSP hands RETRIEVAL_PENDING Netboxes to a visiting "Wiom agent"; the CSP does not drop them at the warehouse. In the CSP app:
  - the Netbox detail banner reads "व्योम एजेंट को सौंपें" (hand over to the Wiom agent), and the guidance reads "Hand over this Netbox to the Wiom agent. The return will be completed once you hand it over.";
  - the Netbox home has an "एजेंट विज़िट" (agent visit) section that lists RETRIEVAL_PENDING Netboxes with "{days} days left to return", and warns "If not returned to the agent, they will be marked as lost and the amount will be deducted."

  Collection therefore depends on a visit the CSP cannot schedule. Who schedules the visits, whether they are guaranteed inside `max-retrieval-window-days`, and which return type the warehouse records for an agent-collected CSP return are UNKNOWN (§19 Q55, → ISS-NBREC-183, ISS-NBREC-184).
- **Accept-customer-return** (the CSP's "Accept Return" when a customer walks in) runs X → IDLE → RETRIEVAL_PENDING in one transaction, with `retrieval_initiator=SYSTEM`, so the return cannot be cancelled. Carry-fee tracking opens and closes at once (`AUTO_RETURN_COMPLETE`). It is legal from CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF and RETRIEVAL_PENDING, and fails from DEPLOYED. It pays no ₹50, does not close the pickup task, leaves the recovery-pending timestamp and any `lost_reason` set, and reverses no loss charge. Its two custody-change events and its API response report the starting state as DEPLOYED, and the app then shows the Netbox as CUSTODIED, which matches neither. Nothing checks that the calling CSP holds the Netbox (→ ISS-NBREC-09, ISS-NBREC-21, ISS-NBREC-133).
- **Cancelling a return.** A CSP-initiated return can be cancelled while RETRIEVAL_PENDING, which restores the state the Netbox had before the return. There is one exception: while a CSP-initiated return waits, its carry fee is paused, and a daily sweep counts the paused days toward `carry-fee-hard-cap`. Once the cap is reached, the return is converted to a system return (no longer cancellable) with `retrieval_reason` `IDLE_CARRYFEE_CAP` or `CUSTODIED_CARRYFEE_CAP`.
- **System-initiated returns cannot be cancelled.** Today there is one system recall: the carry-fee cap recall for IDLE or CUSTODIED, in the same accrual run that crosses the cap. The older never-deployed recall (`CUSTODIED_TIMEOUT`) has been removed; that value survives only on historical rows, which the gateway still shows as `MAX_HOLD`. Accept-customer-return is also system-initiated.
- **Exit retrieval** stamps no initiator, reason or prior state, and the initiator is never cleared, so whether an exit return can be cancelled depends on leftover data (→ ISS-NBREC-40). The S5 fan-out also pulls DEPLOYED Netboxes, and Payment Settlement's `EXIT_COMPLETED` on the same stage change writes off every RETRIEVAL_PENDING Netbox of the CSP, so the exiting CSP gets no real retrieval window (§3.4, → ISS-NBREC-188).
- **If the return is not handed over** within `max-retrieval-window-days` (bound with no fallback; local 30; prod UNKNOWN), the Netbox goes LOST with `RETRIEVAL_TIMEOUT`, actor SYSTEM, and is priced under Path A. The sweep selects by state and start date only: it does not check who initiated the return, its reason, any agent visit or inventory, so system-initiated returns (cap recall, accept-customer-return, exit) are charged too (→ ISS-NBREC-183). The write-off sweep cannot fire while the retrieval window is shorter than the write-off window (local config: 30 vs 90) (→ ISS-NBREC-122).
- **Warehouse "Accept-All".** The warehouse accepts a return from any state.
  - The returner is inferred. An explicit returner type (CSP or 3PL) wins. Otherwise `RETURNED_BY_PARTNER` or CSP means the CSP, and `RETURNED_BY_RA` or 3PL means 3PL. **A missing or unrecognised return type is treated as CSP** (a defensive default), so a gate of "returner = CSP" also admits returns with no returner data (→ ISS-NBREC-13). A 3PL return from any state other than LOST is flagged `THREEPL_ANOMALY` and closes the custody episode with a LOST disposition. Which type an agent-collected CSP return carries is UNKNOWN; if it is RA, normal CSP returns are logged as anomalies (→ ISS-NBREC-184).
  - Anomaly flags: `THREEPL_RECOVERY`, `THREEPL_ANOMALY`, `WRONGFUL_PICKUP` (from DEPLOYED), `NONE`.
  - The custody episode (§4) closes as `RETURNED_BY_CSP`/`RETURNED` or as `RETURNED_BY_3PL`/`LOST`. This is the only place a custody episode closes.
  - Every return that still references a connection emits `ASSET_CUSTODY_DEVICE_RETURNED`, which deactivates that connection from any non-DEACTIVATED state (§15).
  - A warehouse return reverses no earlier charge (→ ISS-NBREC-12) and pays ₹50 from CUSTOMER_RECOVERY_PENDING even for a 3PL (→ ISS-NBREC-13).
  - Bridge failures are logged and dropped, with no retry (→ ISS-NBREC-79).
- **Inventory-service keeps a second ledger.** It tracks Netbox status separately (`IN_WAREHOUSE`, `TO_BE_PICKED_UP`, …), fed by a legacy `router_pickup` queue whose publisher is UNKNOWN. Nothing syncs it with Asset Custody (→ ISS-NBREC-78).

---

## 11. Rules and guards

### 11.1 Eligibility
- **CSP pickup task.** Created only when all of these hold:
  - the Connection Lifecycle connection is ACTIVE or PAUSED, and there is exactly one;
  - the Netbox custody record is linked to that connection;
  - the Netbox is `DEPLOYED`.

  The only exception is a Blocked-pickup re-entry (→ ISS-NBREC-08).
- **Customer SD order (automatic path).** `sdAmount != 0` or the migrated flag is set, and the customer has a non-empty name (→ ISS-NBREC-31).
- **Customer app entry.** Order null or CLOSED (a failed recovery-info fetch counts as no order), deposit ≠ 0, and status ACTIVE or GRACE. The deeplink and chat CTAs skip some or all of these checks (→ ISS-NBREC-149).
- **Two definitions of "migrated".** The order gate uses the migrated flag. The amount lookup uses "all SD fields null plus PayG". A customer with the flag who fails the second test gets an order for ₹0, and the payout of ₹0 is rejected (→ ISS-NBREC-71).

### 11.2 Deduplication
- **Customer SD order.** One non-CLOSED order per customer, checked in code. There is no database unique constraint, so a race can create duplicates (→ ISS-NBREC-68).
- **customer-java pickup routine.** No dedup of its own. The legacy ticket service, keyed by NAS id rather than by customer, drops a duplicate while an OPEN pickup record under 50 days old exists for that NAS; an older one is closed as `RECOVERED` and a new record is created. A message without a NAS id creates no legacy record, but the Connection Lifecycle deactivation is still sent (→ ISS-NBREC-84).
- **Connection Lifecycle.** A repeat request fails naturally, because the connection is no longer ACTIVE or PAUSED (→ ISS-NBREC-62).
- **Asset Custody.** The replay check for `CL_DEACTIVATION_INITIATED` never matches, so a replay ends as an unlinked signal (→ ISS-NBREC-111).
- **TAS.**
  - One active task per Netbox. Event-id dedup (the processed-events table) runs first and is separate.
  - If an **active** task exists for the Netbox: the same connection means a replay, which is discarded; a different connection supersedes the old task (CANCELLED `RESCUED`) and opens a new one.
  - A closed task (COMPLETED, CANCELLED or FAILED) never blocks: a new `DEVICE_ENTERED_CUSTOMER_RECOVERY` for the same connection opens a fresh task. This is how a Blocked pickup reaches RAISED, and it means no TAS change is needed for a re-raise after a cancelled task.
- **Payout.** Once per recovery episode, through the Asset Custody state guard only (→ ISS-NBREC-115).
- **Shifting versus pickup.** Nothing dedupes a pickup against an open shifting request for the same connection, in either direction. SRS closes a shifting request only on `CL_CONNECTION_DEACTIVATED`, and neither SRS nor TAS's restore/shifting module subscribes to `CL_DEACTIVATION_INITIATED`; neither TAS's pickup module nor Asset Custody checks for an open shifting request before raising a pickup. So a CSP can hold "move this Netbox" and "collect this Netbox" for the same connection at once (§16.5, → ISS-NBREC-182).

### 11.3 Cancellation and rescue
- **Rescue-eligible reasons:** `USER_DEACTIVATION_REQUEST` and `PAUSE_DURATION_EXCEEDED`. Cancel-deactivation requires `USER_DEACTIVATION_REQUEST`.
- **Every customer-java-originated recovery carries `USER_DEACTIVATION_REQUEST`, including R15**, so all of them are cancellable and rescuable. Exit-originated recoveries are not (→ ISS-NBREC-81).
- **Recharge during recovery.** During a recovery the connection is PENDING_DEACTIVATION. There, the Renewal Validator's `RECHARGE_CONFIRMED` fails Connection Lifecycle's PAUSED-state guard and emits nothing; a recharge emits `CL_CONNECTION_ACTIVATED` directly only when the connection is ACTIVE (renewal) or PAUSED. A customer recharge during recovery reaches custody through Customer Access instead. The chain starts on the customer side:
  1. customer-java's legacy RabbitMQ message `RENEWAL_CAPTURE_PAYMENT` (routing key `successful.customer.recharge`) reaches csp-bridge.
  2. csp-bridge calls CRV's payment-confirmed endpoint synchronously.
  3. CRV looks up the customer's connections in Connection Lifecycle, takes the **most recently created** one whatever its state, and emits `CUSTOMER_RECHARGE_CONFIRMED` for it.
  4. CAEO emits `CAEO_RESCUE_INTENT` only if it has a record for that connection, its stored entitlement end is not newer than the event's, it has recorded the connection as PENDING_DEACTIVATION, and the record is not CLOSED.

  Where it breaks (→ ISS-NBREC-180): a CRV rejection (422 when no connection is found; 400 for a missing customer id, amount, entitlement dates or payment reference, start ≥ end, or any other guard) is logged by csp-bridge as a warning and dropped, with no retry and no dead-letter queue. A customer with a newer connection than the one in recovery has the recharge applied to the newer one, so no rescue fires. A 503 from CRV (Connection Lifecycle unavailable) is thrown back to the consumer and retried by the message binder's defaults.

  When the chain completes, Connection Lifecycle processes `CAEO_RESCUE_INTENT` as a rescue. That always emits `CL_CONNECTION_RESCUED`, and also emits `CL_CONNECTION_ACTIVATED` if a recharge window is open. Asset Custody restores the Netbox from whichever event it handles first, and TAS cancels the task (`RESCUED`). Recharge also closes the customer SD order (→ ISS-NBREC-26).
- **Rescue and recharge restore the same way.** Both routes call the same restore step, which moves the Netbox from CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF to DEPLOYED, emits `DEVICE_RESCUED`, and requests a liability reversal for a LOST or WRITTEN_OFF Netbox (§9.2). The only difference: on the rescue route a state, connection-binding or CSP mismatch fails with `INVALID_STATE`, `CONNECTION_BINDING_MISMATCH` or `CSP_MISMATCH`; on the recharge route a CSP mismatch is skipped silently (→ ISS-NBREC-54).
- **Rescue target state.** The connection goes to ACTIVE if a recharge window is open, otherwise PAUSED (→ ISS-NBREC-108).
- **Collected after a rescue.** If the CSP scans a Netbox after a rescue has already cancelled the task, TAS answers 409 and the CSP app silently returns Home. Custody still records the Netbox as DEPLOYED at the customer, and no in-app action can record that the CSP holds it (§5.4).
- **Customer cancel.** Cancel-deactivation requires `USER_DEACTIVATION_REQUEST` and is then processed as a rescue, so it cancels the TAS task through the chain above (§7 step 5).
- **No time limit on rescue.** The P77 gate that used to end rescue eligibility has been removed. A recovered connection stays PENDING_DEACTIVATION, and rescue-eligible, until a warehouse return of the same Netbox (→ ISS-NBREC-07).
- **Technician bind.** `DEVICE_RESCUED` is emitted for a Technician bind only when the Netbox was in CUSTOMER_RECOVERY_PENDING. The bind records the connection but leaves custody in CUSTOMER_RECOVERY_PENDING until install completion moves it to DEPLOYED; the 30-day clock is not stopped (→ ISS-NBREC-06).

### 11.4 Reassignment and escalation
- **No reassignment to another CSP** exists anywhere, including after the deadline or on exit (→ ISS-NBREC-36).
- **TAS cannot see a CSP's exit stage for pickups.** TAS's install, ISP Plan Renewal (`recharge`) and restore modules already consume Exit OS's `EXIT_STAGE_CHANGED`; the NBREC module has no such subscription. Blocking or redirecting NBREC actions on exit would be a new subscription in a service that already receives the event.
- **Exit reallocation moves allocations, not custody or pickups.** Demand Allocation reacts to `EXIT_STAGE_CHANGED` at S3, S4 and S5 by moving the exiting CSP's ASSIGNED, ACCEPTED and ACTIVE allocations to REALLOCATION_PENDING (trigger source EXIT), so only live connections are rerouted; successor choice is Demand Allocation's routing pipeline, not an NBREC rule. Connection Lifecycle's `CL_CSP_CHANGED` goes only to Visibility: Asset Custody and TAS do not consume it, so a reallocated customer's Netbox custody keeps the exiting CSP's `csp_id` (which is why the S5 fan-out can reach DEPLOYED Netboxes, §3.4).
- **Existing CSP-to-CSP custody moves (none reachable on the recovery leg).** Asset Custody has two, and neither is wired:
  - `REALLOCATION_INITIATED` (routed at its reallocation endpoint): DEPLOYED → REASSIGNED → CUSTODIED, sets `csp_id` to the new CSP, resets receipt and tenure, closes the carry-fee spell, and requires the connection to be marked deactivated. SRS also subscribes to it. **No service in csp-os-yaml produces it**, so it is dormant; do not build on it without a producer.
  - Custody transfer authorised (`T_TRANSFER`): accepts DEPLOYED only, checks the "from" CSP against `csp_id` (`CSP_MISMATCH`), changes `csp_id`, emits `CUSTODY_TRANSFERRED` and two `CSP_EXPOSURE_CHANGED` events (−1 and +1). It has **no HTTP route and no producer**.

  Neither accepts CUSTOMER_RECOVERY_PENDING or IDLE, and neither writes the custody-episode triggers `TRANSFERRED_OUT` / `TRANSFER_IN` (§4). Moving a pickup, or custody of a recovering or recovered Netbox, to another CSP needs a new transition. Netbox Risk Exposure needs no separate decrement and increment: it is recounted from custody `csp_id` on every change (§10).
- **No automatic escalation** exists: not at URGENT or OVERDUE (→ ISS-NBREC-35), and not at `VERIFICATION_REJECTED_FINAL`, whose event has no subscriber (→ ISS-NBREC-03).
- **Closures without CSP action.** The only time-based closure is the Asset Custody 30-day LOST. Events also close tasks: a warehouse return completes the task as `RETURNED_TO_WAREHOUSE`; `DEVICE_RESCUED` cancels it; a CSP exit during recovery would cancel it as `EXIT_ESCALATION` (dormant); and a new `DEVICE_ENTERED_CUSTOMER_RECOVERY` for a different connection supersedes the stale task.
- **Blocked pickup** is a Wiom Ops correction for LOST or WRITTEN_OFF Netboxes whose connection is PENDING_DEACTIVATION.
  - **Checks, in order:** Netbox known → connection resolvable → connection PENDING_DEACTIVATION → custody LOST or WRITTEN_OFF → no existing task → customer match → CSP match → Netbox not RETURNED → still blocked.
  - **On confirm:** the Netbox is re-entered into CUSTOMER_RECOVERY_PENDING with a fresh recovery-pending timestamp. The `sd_deduction_paise` value is stamped again (20000, prod yml) and sent with `DEVICE_ENTERED_CUSTOMER_RECOVERY`, so the new task again shows a ₹200 deduction while the earlier loss charge stays in place. A result check runs after `blocked-pickup-correction-window-minutes`, only if the scheduler is on. The custody-change event says LOST or WRITTEN_OFF → **DEPLOYED** (→ ISS-NBREC-49).
  - **Result:** `RAISED`, `AWAITING_TASK` or `CORRECTED_BUT_NOT_RAISED`. The last one produces only a WARN log (→ ISS-NBREC-112).
  - **What confirm leaves undone:** it does not arm the 30-day timer, reverse the loss charge, or add back to Netbox Risk Exposure (→ ISS-NBREC-11).

### 11.5 Permissions
- **TAS commands.** Each command endpoint carries a named permission (`ACKNOWLEDGE_PICKUP`, `SUBMIT_PROOF`, `REPORT_UNABLE`, `DEVICE_RECOVERY_CONFIRMED`, `ASSIGN_TASK` on resource `NBREC_COMMAND`), **but these checks enforce nothing**. In the shared authorisation library TAS uses, the Permit.io check is commented out: the check only requires a bearer header whose middle segment decodes to JSON, verifies no signature, and always proceeds. The TAS security chain permits every request. Which roles hold the actions is therefore moot (→ ISS-NBREC-19).
- **CSP ownership in TAS** is checked by comparing the task's CSP with the CSP id in the request **path**, not with a token claim. The gateway serves a short path (CSP id from the token) and a long path (`/api/netbox-recovery/csp/{cspId}/…`); on the long path it uses the caller-supplied CSP id whenever one is present. The CSP app and the Technician's app use the long path (→ ISS-NBREC-18, ISS-NBREC-63).
- **Asset Custody recovery-confirmation endpoints** (`/recovery-confirmed`, `/internal-recovery`) carry a service-level permission that is equally a no-op, and Asset Custody's security chain permits every request. Any network caller with any bearer-shaped header can confirm a recovery and trigger the ₹50 (→ ISS-NBREC-19, ISS-NBREC-20).
- **Real enforcement exists only at the csp-gateway edge**, which verifies token signatures. Several gateway and Asset Custody actions still skip ownership checks (→ ISS-NBREC-21, ISS-NBREC-22, ISS-NBREC-60, ISS-NBREC-61, ISS-NBREC-175, ISS-NBREC-191). No gateway Netbox action compares the token's CSP with the custody record's current `csp_id`: the strongest existing guard is the CSP-scoped state read, which admits past holders (ISS-NBREC-10, ISS-NBREC-61, ISS-NBREC-191).
- **Caller identity is already available to TAS.** The gateway token carries `cspId`, `cspUserId`, `userId` and `roles`. The gateway verifies the signature of any Bearer token on every path, public ones included, and answers 401 to a bad one. The NBREC routes forward the Authorization header to TAS. TAS decodes the caller's CSP id, `cspUserId` and whether the roles include Technician on every non-event request, **without checking the signature** (it relies on the gateway for that). The install task uses these values (server-computed self-assignment; Technician actions bound to the assigned executor by GUARD-ES-INSTALL-23, §5.3). NBREC commands do not read them; only the NBREC timeline reads the caller's CSP id (→ ISS-NBREC-63).
- **NBREC's own member guard exists but is not called.** GUARD-ES-NBREC-03 is an assignee-aware proof-submission guard in TAS's NBREC module. On a `SELF` task it requires the calling app to be the CSP field app and the token's CSP id to match the task's. On a `TEAM_MEMBER` task it requires the calling app to be the team-member app and the token's member id to equal the assigned member id, so **the owner's CSP app is blocked from acting on a delegated task** (`CSP_BLOCKED_WHILE_MEMBER_ASSIGNED`, or `MEMBER_MISMATCH`; both 403). Submit-proof calls a simpler guard (state and attempts only) instead. Wiring GUARD-ES-NBREC-03 is the NBREC-native route to member binding; GUARD-ES-INSTALL-23 is the precedent for reading `cspUserId` from the token (→ ISS-NBREC-63).
- **What the gateway can read synchronously.** Connection Lifecycle (a connection by id; connections by customer, newest first) and Asset Custody (Netbox state). The Netbox state read is scoped to the calling CSP: the current holder gets the live record, a past holder gets its own past tenure, and only a CSP that never held the Netbox is refused. In its Netbox module the gateway also reads Exit OS (`GET /exit/csp/{cspId}/status`: `exit_state` S1–S5 for an active exit, or `NONE`, plus `exit_type`; any error becomes an empty answer), Enforcement posture, Payment Settlement, Compensation (the loss-valuation params, which fail open to ₹50, → ISS-NBREC-198) and TAS. It has no CAEO client and no client for SRS service requests (its only SRS client is for device swaps). The gateway's two existing exit checks (the device-order gate `CSP_IN_EXIT`, and an "is exiting" flag on the Netbox home that nothing uses) compare `exit_state` with "ACTIVE", which Exit never returns, so neither ever fires (→ ISS-NBREC-194).
- **Wiom Hub.**
  - NBREC screens: `CSP_ASSET_NETBOX_PICKUP_TICKET_LIST`, `_CHANGE_STATUS`, `_EVALUATE_TICKET`, `_TICKET_CONFIRM`. `CSP_ASSET_NETBOX_PICKUP_TICKET_RESULT` also exists but only gates the menu entry. The menu entry "Netbox Pickup Tickets" is also opened by the generic `CSP_LIST` permission, and the page route itself has no guard (→ ISS-NBREC-136).
  - Legacy screen: `PICKUP_TICKET_LIST` and `PICKUP_TICKET_CHANGE_STATUS`.
  - Customer tab: `CUSTOMER_MODULE_NET_BOX_RETURN_WAVE_LATE_FEE` and `_SEND_UPI_REMINDER`.
  - `CUSTOMER_MODULE_NET_BOX_RETURN_REQUEST` and `CUSTOMER_MODULE_NET_BOX_RETURN_TICKET_DETAILS` are defined but used on no control (→ ISS-NBREC-95).
- **Internal endpoints with no user token.** The internal NBREC, Blocked-pickup and Wiom Ops mark-lost endpoints rely on network trust, with self-asserted or absent actors (→ ISS-NBREC-59).
- **Wiom Hub tokens.** Hub calls reach these services through the internal-hub proxy with the Hub token in `Authorization`. No CSP-platform service can verify a Hub token today, and the only Hub-actor pattern in the platform (`X-User-Token` / `X-User-Roles`) does no signature check. What the proxy itself verifies is UNKNOWN (§8, §19 Q43).

### 11.6 Rollout gates and flags

| Gate | Value | Effect |
|---|---|---|
| TAS `AWS_SCHEDULER_ENABLED` | **false (prod yml)**, true in QA, default false | When false, the URGENT, OVERDUE and verification-timeout timers are never created. Whether the prod environment overrides this is UNKNOWN (→ ISS-NBREC-01). |
| Asset Custody `AWS_SCHEDULER_ENABLED` | **false (prod yml)** and in QA yml, default true | When false, the 30-day recovery timeout and the Blocked-pickup result timer are never created. The separate `CALLBACK_SCHEDULER_ENABLED=true` (prod yml) gates a generic, reusable per-record callback dispatcher; swap auto-confirm and recheck are its first users, and its config says future timer features should reuse it. It does not gate recovery. No in-repo scheduled caller of the sweep exists; an external one may (→ ISS-NBREC-01). |
| Notification `AWS_SCHEDULER_ENABLED` | **false (prod yml)** (`csp-notification-service/src/main/resources/application-prod.yml:24`), default true (`application.yml:268`) | Gates the restore SLA warning: `RestoreSlaWarningScheduler.schedule` returns early when disabled (`slawarning/RestoreSlaWarningScheduler.java:39-41`), so restore SLA warnings are likely not sent in prod unless the environment overrides it. A reminder built on this precedent inherits the gate. (Added 2026-10-01, revision round 3.) |
| `carry-fee-custodied-enabled` (Asset Custody) | default false | Adds CUSTODIED Netboxes to carry-fee accrual. It does **not** gate the free allowance V or the age limit Y, which apply to recovered IDLE Netboxes from deploy (→ ISS-NBREC-57). |
| Carry-fee accrual `POST /internal/task/asset-custody/emit-carry-fee-accrual` | externally scheduled; schedule UNKNOWN | A code comment cites a prod trace of about 84 calls in 30 days, about 40 of which failed on an optimistic-lock error that has since been fixed. So the accrual does run in prod; its schedule and its failure rate since the fix are UNKNOWN (§19 Q1). |
| Monthly `POST /internal/task/asset-custody/compute-free-allowance` | externally scheduled; prod schedule UNKNOWN | Recomputes V and trims EXEMPT Netboxes. Returns 409 on the 1st until that day's accrual has finished. |
| TAS `INSTALL_SCHEDULER_ENABLED` | default true; own credentials | Install-only kill switch, independent of `AWS_SCHEDULER_ENABLED`, which gates NBREC timers; restore timers have their own gate, `RESTORE_SCHEDULER_ENABLED` (default true, own credentials and target), and ignore the shared flag. A config comment saying the shared flag "also gates restore" is stale; the code checks only the restore gate. Install and restore timers can therefore run while NBREC timers are off. |
| TAS internal-task surface `/internal/task/*` | bearer token checked by TAS, except three open paths (`/internal/task/reminder`, `/internal/task/install-day-reminders`, `/internal/task/restore-threshold`), which rely on network controls | The endpoints an external scheduler calls. The gateway exposes `/tas/internal/task/install-day-reminders`, protected by its internal-task API-key filter. |
| Install-day reminder cron | daily EventBridge cron at `ES_INSTALL_INSTALL_DAY_REMINDER_HOUR` (9 IST, code default); prod rule UNKNOWN (§19 Q62) | The existing daily-summary precedent (§14.1) |
| `version-gates.cancel-netbox-pickup-flow` | 3094 | Minimum customer app version for the chat cancel intent |
| `DEVICE_LOSS_GO_LIVE_CUTOFF_AT` (csp-notification-service) | Parameter Store, no default | Drops loss and reconfirm pushes older than the cutoff (§14.1) |
| CSP `go_live_at` (Payment Settlement data) | set by direct database update | Pre-go-live dues are NOT_COLLECTABLE; dues are held undated while it is empty (→ ISS-NBREC-51) |
| TDS flags | default false; prod UNKNOWN | TDS on recovery and other credits (→ ISS-NBREC-127) |
| Cohort, city or enrolled-CSP gates for NBREC | **none found** | — |

### 11.7 Aggregation and grouping

- **Pickup tasks are fixed as INDIVIDUAL.** TAS's guard GUARD-TAS-08 requires `NETBOX_PICKUP` = INDIVIDUAL, and a migration converted the original BATCH pickup rows to INDIVIDUAL and added a database check that `batch_key` is always empty. Re-typing pickups as BATCH cards keyed on locality is therefore blocked twice.
- **The "{n} नेट बॉक्स पिकअप" group is a presentation wrapper.** TAS builds it in its aggregation projection for the families in `wrapper-batch-families` (NETBOX_PICKUP); candidate rows are not changed. TAS's own parameter notes say grouping for presentation belongs in that projection, not in a migration.
- So any grouping of pickups by locality (a "round") must be added in TAS's aggregation projection or in the gateway, not by re-typing tasks; and TAS's locality is a zone id, not a place name (§5.1, → ISS-NBREC-185).

---
## 12. Configurable parameters

How to read the "Default" column:
- **no fallback** — config binds the key to an environment or Parameter Store value with no default. The Java field initialiser never applies, a missing value stops the service at startup, and the deployed value is UNKNOWN. A value marked "local" comes from a local-profile file only.
- **code default** — no config binds the key, so the value in code applies unless a Parameter Store key with the matching name overrides it.
- **(prod yml)** — read from a production config file in the repo.

No NBREC parameter is registered in the **System Parameter Registry (SPR)**, even though code comments call them "SPR-registered" (→ ISS-NBREC-172).

| Parameter | Default | Where configured | Effect |
|---|---|---|---|
| R15 offset | 15 days, hard-coded; plus the R11 + 4 days reschedule | customer-java | Plan-end date → automatic pickup (§3.3) |
| `ROUTER_PICKUP_DAYS_AFTER_EXPIRY` / plan `routerPickupDaysAfterExpiry` | 15 / per plan | Constant / plan data | Displayed grace period and customer state only (→ ISS-NBREC-110, ISS-NBREC-260) |
| WG "PAID" margin | 2 days, hard-coded | customer-java | R15 is suppressed only while the WG status is PAID |
| `recovery-max-window-seconds` (P_RECOVERY_MAX_WINDOW, Asset Custody) | no fallback; local 2,592,000 (30 days) | SSM | Time from CUSTOMER_RECOVERY_PENDING to LOST (via the sweep) |
| `recovery-max-window-days` (Compensation) | 30, code default | Java | Payout SLA gate (skipped when the entry time is null, → ISS-NBREC-47) |
| `recovery-window-seconds` (Asset Custody) | no fallback; local 604,800 (7 days) | SSM | **Read by nothing**; only blocks startup if missing (→ ISS-NBREC-158) |
| `nbrec.parameters.recovery-window-days` | no fallback; field 7 | SSM | Task `deadline_at`; also hides the ₹50 reward display after it passes |
| `urgent-threshold-hours` | no fallback; field 120 | SSM | URGENT badge |
| `overdue-threshold-hours` | no fallback; field 168 | SSM | OVERDUE badge |
| `verification-timeout-hours` | no fallback; field 48 | SSM | Automatic photo rejection |
| `max-verification-attempts` | no fallback; field 2 | SSM | Photo submissions allowed; retry vs final rejection |
| `min/max-rejection-reason-length` | 10 / 500, overridable | env / SSM | Wiom Ops manual reject (Hub checks only for non-blank, → ISS-NBREC-169) |
| `ES_NBREC_AUTO_CLOSE_HOURS` | no fallback; field 48 | SSM | **Display only**: "closes itself in {hours} hours". The 48 is only the gateway's substitute for 0 or null; nothing closes (→ ISS-NBREC-160). |
| `ES_NBREC_PICKUP_TERMINAL_RETENTION` | 30 days | yml | Closed pickups stay on the home feed while their **last attention time** is within this window. It is not counted from the close: terminal transitions do not update the attention time, so a pickup whose last attention is 30 or more days old vanishes on close (→ ISS-NBREC-176). Zero restores active-only. |
| `nbrec.verification.provider-url` / api-key | localhost:8094 / "" fallback | SSM | External photo verifier (→ ISS-NBREC-43) |
| `nbrec.photo-presign-ttl-seconds` (gateway) | 900 | env | Photo link lifetime in Wiom Hub |
| `customer-non-recovery-sd-deduction-paise` (Asset Custody) | **20000 (₹200) (prod yml)** | yml | ₹200 **display** on the task and the report-unable sheet; also re-stamped by Blocked-pickup confirm |
| `deviceNonrecoveryChargePaise` (Compensation) | 20000 (₹200), code default | Java | ₹200 **actually charged**; also the NON_REPAIRABLE damage charge (→ ISS-NBREC-53, ISS-NBREC-120) |
| `recovery-payout-amount-paise` (Compensation) | no fallback; field 5000 never applies; local 5000 (₹50); gateway display fallback 5000, used on any error reading Compensation | SSM / env | CSP payout and reward display (→ ISS-NBREC-58, ISS-NBREC-198) |
| `rate-card-version` | no fallback; field "v1.0" | env | Stamp on the ledger row; also returned, with the Path A rate card and the payout amount, by Compensation's loss-valuation params endpoint, which the gateway reads for the reward display (§5.2). It is a single free-text env label with no stored history: Compensation keeps no table of versions or their amounts and cannot resolve an amount by version, and nothing requires the label to change when `RECOVERY_PAYOUT_AMOUNT_PAISE` or any other parameter changes. The ledger row stamps whatever label is current. Not usable as a quote key without versioned storage. The gateway's fallback stamps "default" (→ ISS-NBREC-198). |
| `custody-scan-attempts` (Asset Custody) | no fallback; prod UNKNOWN | SSM / env | Attempts per custody-scan session; an exhausted session is replaced by a fresh one on the next scan (§5.6) |
| `custody-session-lapse-minutes` (Asset Custody) | no fallback; prod UNKNOWN | SSM / env | Custody-scan session lifetime |
| `blocked-pickup-correction-window-minutes` | no fallback; must be ≥ 1 (spec says 10, range 5–30) | SSM | Blocked-pickup result window (→ ISS-NBREC-157) |
| `nonrecovery-cool-off-days` (Payment Settlement) | no fallback; field 0 never applies; QA 0 | SSM | Delay before ₹200 is chargeable |
| `custody-loss-cool-off-days` | no fallback; field 7 never applies; QA 7 | SSM | Delay before a Path A charge |
| `loss-cadence-days-of-month` | no fallback; field 1, 16 never applies | SSM | Loss settlement dates: the first cadence date **strictly after** the base date, in IST (§9.2). Must match Asset Custody's cadence, by comment only (→ ISS-NBREC-159) |
| `sd-absolute-minimum-paise` | 2,000,000 (₹20,000) | yml | CSP Security Deposit top-up trigger |
| `recon-cycle-days` | 90, code default (no yml binding) | Java | Stamped onto each due at creation as its countdown; changing it later does not change existing dues |
| `topup-grace-days` (Payment Settlement) | 14, code default (no yml binding found) | Java | Top Up Deadline on a CSP Security Deposit top-up request (→ ISS-NBREC-124) |
| `tds-register-on-credit-event-enabled` / `tds-batch-enabled` | false / false | env / SSM | TDS on income credits (→ ISS-NBREC-127) |
| `idle-threshold-days` | 7 fallback (local 30) | SSM | End of the Carry Fee Idle Days Threshold; then the free-allowance decision (§9.3) |
| `carry-fee-max-undeployed-days` (Y) | no fallback; local 45; must exceed `idle-threshold-days` | SSM | Age limit: past it, the Netbox is charged whatever V says |
| `CARRY_FEE_SAFETY_DAYS`, `CARRY_FEE_DEFAULT_RESTOCK_LEAD_DAYS` (L) | no fallback; local 3 / 5 | SSM | Free allowance V = ceil(D × (L + safety days)) |
| `CARRY_FEE_VELOCITY_TIER_MEDIUM_MIN` / `_HIGH_MIN`, `_LOW_D` / `_MEDIUM_D` | no fallback; local 1.0 / 2.0, 0.5 / 1.5; startup requires HIGH_MIN > MEDIUM_MIN and LOW_D > 0 | SSM | The D in V |
| `carry-fee-lookback-days` | falls back to `max-lookback-days` (30, prod yml) | yml | Velocity look-back window |
| `carry-fee-custodied-enabled` | false | yml / env | Adds CUSTODIED to accrual; does not gate V or Y (→ ISS-NBREC-57) |
| `carry-fee-hard-cap` | 25 fallback (local 1000) | SSM | Carry-fee cap; the cap recall runs in the same accrual run |
| `cadence-days-of-month` (carry fee) | 1, 16 fallback | yml / SSM | Carry-fee start days |
| `missed-run-catchup-window-days` | 3 fallback; prod UNKNOWN | yml | Maximum back-charge days, once the fee is active |
| `CARRY_FEE_RATE_PAISE_PER_DAY` | no fallback; must be ≥ 1; prod UNKNOWN | SSM | ₹ per carry-fee unit (→ ISS-NBREC-58) |
| `max-retrieval-window-days` (P20) | no fallback; local 30 | SSM | RETRIEVAL_PENDING → LOST |
| `write-off-window-days` | no fallback; local 90 | SSM | RETRIEVAL_PENDING → WRITTEN_OFF (→ ISS-NBREC-122) |
| `LOSS_BAND1–4_RATE_PERCENT`, `DEVICE_FULL_COST_PAISE_{ONT,ROUTER}`, `custodyLossFloorPaise` | Bands and full costs: no fallback (local 100/80/60/20, 188800/106200); floor 30000 code default | SSM / Java | Path A pricing (→ ISS-NBREC-14) |
| `deviceFullCostPaise` and damage band rates (Compensation) | 150000 (₹1,500); 100/70/40/20%, code defaults | Java | Damage cap for MINOR and REPAIRABLE (→ ISS-NBREC-121) |
| `ops.custody-loss.states` / `quote-validity` / `remark-max-length` | no fallback; QA: IDLE, CUSTODIED, RETRIEVAL_PENDING / 300 s / 500; prod UNKNOWN | SSM (`OPS_CUSTODY_LOSS_*`) | Wiom Ops mark-lost gates; Wiom Hub hard-codes its own list (→ ISS-NBREC-155) |
| `device-loss.go-live-cutoff-at` (`DEVICE_LOSS_GO_LIVE_CUTOFF_AT`, csp-notification-service) | no default | SSM | Drops loss and reconfirm pushes for events older than the cutoff |
| Polygon `deposit_amount`, `pick_up_charge`, late-fee tiers, mapping type | data (UNKNOWN) | polygon service | Customer SD amounts |
| Polygon `auto_refund_days_from_expiry`, `self_drop_visible_days_expiry`, `partner_tat_expiry` | data | polygon service | **Read nowhere** (→ ISS-NBREC-164) |
| `MAX_PAYOUT_AMOUNT` | ₹500 | Hard-coded constant (payments-service); a code change, not config | Customer refund cap (→ ISS-NBREC-23) |
| `payment.payouts.verify-vpa.stubbed` | false (prod properties), true in QA | properties | UPI verify stub (→ ISS-NBREC-146) |
| `delayedArchivalDurationMinutes` | 30, code default (no override found) | customer-java config | Customer archival after the Netbox is picked (legacy path) |
| `version-gates.cancel-netbox-pickup-flow` | 3094 | booking-service yml | Chat cancel intent |
| OCR attempt timeout | 7 s | Hard-coded (CSP app) | Per scan attempt |
| Text check threshold | 25% of 27 patterns (9 of them unmatchable) | Hard-coded (CSP app) | Scan acceptance (→ ISS-NBREC-42) |
| Report-unable "other" text | 3–200 characters | Hard-coded (CSP app only) | Button enablement (→ ISS-NBREC-173) |
| Wiom Hub UPI reminder cooldown | 12 h | Browser storage | Not enforced by the server (→ ISS-NBREC-137) |
| `P76_PAUSE_MAX_DURATION` / `U2_MAX_DAYS` | 90 days / empty | CL Java / Exit yml | De-wired / inert (→ ISS-NBREC-46) |
| `free-device-threshold-by-type` (Asset Custody) | ROUTER 10, ONT 10 **(prod yml)** | yml | Free stock (IDLE + CUSTODIED) at or above this puts the CSP on the ordering hoarding path; a recovered IDLE Netbox counts (§10, → ISS-NBREC-187) |
| `target-buffer-days` (Asset Custody) | 15 **(prod yml)** | yml | Hoarding-path stock gap = this × install pace − free stock; ≤ 0 is HOARDING_BLOCKED |
| `max-lookback-days` (Asset Custody) | 30 **(prod yml)** | yml | Install-pace window for ordering (also the carry-fee look-back fallback) |
| `max-order-quantity-by-type` (Asset Custody) | ROUTER 20, ONT 20 **(prod yml)** | yml | Order quantity off the hoarding path |
| `go-live-date` (Asset Custody ordering) | 2026-07-16 **(prod yml)** | yml | Earliest start of the install-pace window |
| `tas.parameters.max-batch-inline-size` | 100, code default | Java | Members carried inline on the pickup group wrapper; beyond this the wrapper flags more members (§5.1) |
| `tas.parameters.wrapper-batch-families` | NETBOX_PICKUP, code default | Java | Families shown as one group wrapper card (§11.7) |
| `tas.parameters.wrapper-batch-keep-members-inline` | true, code default | Java | Whether wrapped members also stay as individual cards in the TAS feed |

---
## 13. Enums catalog

### 13.1 TAS (pickup task)

| Enum | Values |
|---|---|
| `CandidateState` | PENDING_PICKUP, IN_PROGRESS, PROOF_SUBMITTED (transient), VERIFICATION_PENDING, COMPLETED, CANCELLED, FAILED |
| `ReasonCode` | RECOVERY_TASK_ASSIGNED, PICKUP_ACKNOWLEDGED, PROOF_UPLOADED, VERIFICATION_IN_PROGRESS (never written), VERIFICATION_REJECTED_RETRY, VERIFICATION_REJECTED_FINAL, DEVICE_RECOVERED_VERIFIED, EXIT_ESCALATION, DEVICE_DECLARED_LOST, CSP_REPORTED_UNABLE, DEVICE_RESCUED |
| `CancellationReason` | EXIT_ESCALATION (dormant), SYSTEM_CANCELLED (never written), CSP_REPORTED_UNABLE, RESCUED (also used for superseded tasks) |
| `FailureReason` | DEVICE_DECLARED_LOST |
| `VerificationStatus` | NONE, PENDING, APPROVED, REJECTED |
| `ThresholdState` | NORMAL, URGENT, OVERDUE |
| `AttentionType` | STATE_CHANGE, THRESHOLD_CROSSING, STRUCTURAL_REOPEN, OPERATIONAL (never written by NBREC) |
| `AttentionReason` | RECOVERY_TASK_ASSIGNED, PICKUP_ACKNOWLEDGED, PROOF_SUBMITTED, VERIFICATION_REJECTED, DEADLINE_APPROACHING, DEADLINE_PASSED |
| `AssigneeType` | SELF, TEAM_MEMBER. Held in three places that must change together for a new value: the column's CHECK constraint, the seeded reference table of assignee types, and the column default `SELF` (all from the task-assignment migrations). |
| Display templates (`reasonDisplayTemplate`) for closed tasks | `task.nbrec.completed`; `task.nbrec.cancelled_by_csp` (report-unable); `task.nbrec.cancelled_rescued` (rescue, Technician bind, supersede); `task.nbrec.cancelled` (exit escalation); `task.nbrec.failed` (LOST). The gateway composes only `cancelled_by_csp` and `completed`; the others pass through to the app, which shows "पिकअप रद्द हो गया" for every cancelled key (§5.1). |
| `ReportUnableReasonCode` | CUSTOMER_UNREACHABLE, CUSTOMER_REFUSED, ADDRESS_NOT_FOUND, DEVICE_DAMAGED, OTHER. Every reason code is logged only, never stored; only the optional free text is stored. The rule that OTHER needs at least 3 characters is in a code comment only. |
| `TaskFamily` / aggregation | NBREC writes only NETBOX_PICKUP. TAS's task-family guard and the restore table's family check also accept RESTORE, INSTALL, RECHARGE, OUTAGE and **SHIFTING** (added by a later migration; the restore module's own family enum is RESTORE, SHIFTING; §16.5). The apps also use NETBOX_RETURN. Aggregation: INDIVIDUAL is the only value NBREC writes, and GUARD-TAS-08 plus a database check enforce it; the pickup group card is a wrapper made in TAS's projection (§11.7) |
| Allowed CSP actions (each marked permission `"ANY"`) | PENDING_PICKUP: ACKNOWLEDGE_PICKUP, REPORT_UNABLE_TO_RECOVER · IN_PROGRESS: SUBMIT_FRONT_PHOTO, REPORT_UNABLE_TO_RECOVER; once verification attempts reach the maximum, SUBMIT_FRONT_PHOTO is removed and only REPORT_UNABLE_TO_RECOVER remains · PROOF_SUBMITTED, VERIFICATION_PENDING and terminal states: none. Two ids differ from the permission names (→ ISS-NBREC-135). |
| Scan logging (log fields only; no table, §5.4) | ScanFlow NBREC_PICKUP · MatchResult MATCH, NO_MATCH · MatchSource BARCODE, OCR, NONE · NoMatchReason: NO_TEXT, ID_NOT_FOUND (a frame was read but no barcode or text matched the expected Netbox id; this is what the CSP app sends for every non-matching read, including a different valid Netbox), LIST_MISMATCH (swap flow only; never set on NBREC), TEXT_VERIFY_FAILED, TIMEOUT. No value means "a different valid Netbox"; telling that apart needs new app logic. |
| Gateway display states | PENDING_PICKUP, DELEGATED_NOT_STARTED, DELEGATED_IN_PROGRESS, DELEGATED_OVERDUE, IN_PROGRESS, PICKUP_OVERDUE, PROOF_SUBMITTED, VERIFICATION_PENDING, VERIFIED, RESOLVED, CANCELLED, FAILED |
| API error codes | CANDIDATE_NOT_FOUND (404), TERMINAL_STATE_WRITE (409), VERIFICATION_ATTEMPTS_EXHAUSTED (409), DUPLICATE_ACTIVE_CANDIDATE (409), VERIFICATION_NOT_PENDING (409; blocks the Wiom Ops override after an automated approval), CSP_MISMATCH (403), MEMBER_MISMATCH (403), CSP_BLOCKED_WHILE_MEMBER_ASSIGNED (403), INVALID_CANDIDATE_STATE (400), INVALID_PHOTO_URL (400), ASSIGNMENT_BLOCKED_INVALID_STATE (400), REJECTION_REASON_REQUIRED / _TOO_SHORT / _TOO_LONG (400), INVALID_ATTENTION_ACK (400), INVALID_TRANSITION (422), REJECTION_NOT_RECORDED (500). NBREC's error mapping has no entry for an invalid-argument error, so one raised by an NBREC command (for example a Netbox mismatch on recovery-confirmed) is answered by TAS's install-wide handler as 400 `INVALID_ARGUMENT` (§5.4). |

### 13.2 Asset Custody and money

| Enum | Values |
|---|---|
| `CustodyStatus` | PENDING_CSP_RECEIPT, CUSTODIED, DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING, RECOVERY_HOLD (no caller reaches it), RETURNED, DAMAGED, LOST, WRITTEN_OFF, WIOM_INVENTORY (transient), REASSIGNED (transient). **In Netbox Risk Exposure:** CUSTODIED, DEPLOYED, IDLE, CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING, RECOVERY_HOLD; what the count gates is in §10. **Free stock for ordering:** IDLE, CUSTODIED. |
| `RecoveryMethod` | CSP_PICKUP, CUSTOMER_RETURN, INTERNAL_TEAM, INTERNAL_TEAM_DIRECT, RETURNED_TO_WAREHOUSE. Paid: CSP_PICKUP, CUSTOMER_RETURN, RETURNED_TO_WAREHOUSE. |
| `lost_reason` | NOT_RECOVERED_FROM_CUSTOMER (Path B), CSP_CUSTODY_LOST, RETRIEVAL_TIMEOUT, OPS_MARKED_LOST (Path A). `PICKUP_FAILED` is recognised by the gateway but never written (→ ISS-NBREC-167). |
| `LostActorType` | CSP, SYSTEM, OPS_USER (left unset on report-unable, → ISS-NBREC-113) |
| `RetrievalInitiator` | CSP, SYSTEM |
| `retrieval_reason` | Written today: IDLE_CARRYFEE_CAP, CUSTODIED_CARRYFEE_CAP (both with initiator SYSTEM). CUSTODIED_TIMEOUT survives only on historical rows (shown as MAX_HOLD). EXIT_DURING_RECOVERY is read by TAS but has no producer. |
| `CarryFeeState` | WITHIN_THRESHOLD, EXEMPT, PENDING_CADENCE, CARRY_FEE_ACTIVE, HARD_CAP_REACHED, PAUSED. EXEMPT can move only to PENDING_CADENCE or PAUSED. |
| `PendingCadenceReason` | GRACE_CLEARED, ALLOWANCE_EXCEEDED, AGE_LIMIT, ALLOWANCE_REDUCED |
| `ConditionClassification` | FUNCTIONAL, DAMAGED (legacy), DAMAGE_MINOR, DAMAGE_REPAIRABLE, DAMAGE_NON_REPAIRABLE, LOST |
| `ClosingTrigger` / `OpeningTrigger` | RETURNED_BY_CSP, RETURNED_BY_3PL, DAMAGED, WRITTEN_OFF, TRANSFERRED_OUT (never written), NEVER_RECEIVED / INITIAL, DISPATCH, RE_DISPATCH, TRANSFER_IN (never written) (→ ISS-NBREC-167) |
| `LiabilityDisposition` / `PhysicalOutcome` | RETURNED, LOST, DAMAGED, WRITTEN_OFF, NONE / RECOVERED_TO_WAREHOUSE, NOT_RECOVERED, TRANSFERRED |
| `AnomalyType` | NONE, CROSS_CSP_RETURN (never set), THREEPL_RECOVERY, THREEPL_ANOMALY, WRONGFUL_PICKUP |
| `ReversalKind` | CANCEL_BEFORE_CHARGE, CREDIT_SCHEDULED, LIABILITY_CLEARED |
| `CustodyOutcome` (scan) | NOT_FOUND_RETRY, NOT_FOUND_EXHAUSTED, BLOCKED_OTHER_CSP, ALREADY_IN_CUSTODY, HANDOFF, NOT_ACTIONABLE, CONFIRMABLE. The scan carries no expected Netbox; the scanned id is resolved in this order: **no read or unknown id** → NOT_FOUND_RETRY, then NOT_FOUND_EXHAUSTED (spends an attempt) · **custody names another CSP** → BLOCKED_OTHER_CSP (checked before state; writes a cross-CSP flag, → ISS-NBREC-197) · **IDLE, CUSTODIED** → ALREADY_IN_CUSTODY (writes a `csp-scan` audit row) · **PENDING_CSP_RECEIPT, RETRIEVAL_PENDING** → HANDOFF · **DEPLOYED, DAMAGED, RECOVERY_HOLD, RETURNED** (and the transient states) → NOT_ACTIONABLE · **CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF** → CONFIRMABLE. There is no "mismatch" outcome. |
| Cross-CSP flag record | Netbox, scanning CSP, mapped CSP, scan photo link, `photo_missing`, `support_reference` ("CXF-<Netbox>-<yyyyMMdd>"), raised time, `reviewed` (always false; nothing sets it), reviewed time. Event `CROSS_CSP_FLAG_RAISED`, no consumer (→ ISS-NBREC-197). |
| Custody swap (`SwapState` / `SwapCommitReason`) | REQUESTED, PROVISIONAL, COMMITTED, FAILED / VL_VALIDATED, CSP_OVERRIDE, AUTO_OVERRIDE. Active = REQUESTED or PROVISIONAL (§16.6). |
| `BlockedPickupOutcome` | NOT_RECOGNISED, NOT_ACTIONABLE, CLOSED_NOT_NEEDED, REFUSED, ELIGIBLE, AWAITING_TASK, RAISED, CORRECTED_BUT_NOT_RAISED (computed live, never stored) |
| `BlockedPickupReason` | CUSTODY_NOT_TIED_TO_CONNECTION, CONNECTION_NOT_PENDING_DEACTIVATION, CUSTODY_STATE_NOT_LOST_OR_WRITTEN_OFF, PICKUP_TASK_ALREADY_EXISTS, CUSTOMER_MISMATCH, CSP_MISMATCH, DEVICE_ALREADY_BACK, CUSTOMER_PAID_AGAIN |
| `DeviceType` | ROUTER, ONT |
| Compensation | Ledger entry type RECOVERY_PAYOUT_CREDIT · `CreditType` RECOVERY_PAYOUT · `recovery_type` / credit sub-type RECOVERY_PICKUP, RECOVERY_RETURN |
| Payment Settlement wallet | RECOVERY_PICKUP (never written, → ISS-NBREC-116), RECOVERY_RETURN, LIABILITY_AUTO_ADJUST, LOSS_LIABILITY_REVERSAL_CREDIT, SETTLEMENT_CORRECTION (wallet refund on a CSP scan of a LOST Netbox, WALLET or LOSS_EXCESS source), LOSS_DEDUCTION (Path A wallet deduction), CARRY_FEE (carry-fee debit), TAX_WITHHELD. SETTLEMENT_CORRECTION, LOSS_DEDUCTION and LOSS_LIABILITY_REVERSAL_CREDIT fall under no wallet history filter chip. |
| Payment Settlement deposit ledger | SD_RECONCILIATION_DEDUCTION (reason RECONCILIATION_CUSTOMER_NONRECOVERY for Path B; RECONCILIATION_SD_BACKSTOP for the DAMAGE backstop), LOSS_CHARGE_REFUNDED (reason LOSS_CHARGE_REVERSAL; the SD refund of a loss charge, shown in the app as a loss refund), LOSS_RECOVERY (legacy rows only; no writer) |
| Recoverable due | `loss_category` CUSTODY_LOSS, CUSTOMER_NONRECOVERY, DAMAGE, CARRY_FEE_OVERFLOW (never written as a category) · status PENDING, SETTLED, REVERSED, NOT_COLLECTABLE, DISPUTED_PENDING_REVIEW (read in one guard, never written), MANUAL_REVIEW_REQUIRED (reached from both reversal routes on an unknown source) · `settlementSource` WALLET, FUTURE_PAYOUT (DAMAGE waterfall only), SD (always for Path B), LOSS_EXCESS. Path A is WALLET or LOSS_EXCESS. Reversal credit rows are extra SETTLED rows with `reversed_due_id` set, created only by the rescue / recharge / reinstall / self-revert route (→ ISS-NBREC-16, ISS-NBREC-17). |

### 13.3 Connection and Exit

| Enum | Values |
|---|---|
| CL `DeactivationReason` | CUSTOMER_CHOICE, RELOCATION, COST, SERVICE_DISSATISFACTION, OTHER, REQUEST_EXPIRED, USER_CANCELLATION, SYSTEM_DEACTIVATION, PAUSE_DURATION_EXCEEDED, RETRY_EXHAUSTION, WAREHOUSE_DEVICE_RETURN, CSP_CONFIRMED_CUSTODY. The customer path stores the string `USER_DEACTIVATION_REQUEST`, which is not in the enum, and never sends the "reason" values (→ ISS-NBREC-167). |
| `deactivationSource` | USER_INITIATED, SYSTEM_INITIATED |
| Exit `SYSTEM_DEACTIVATION` reasons | ENFORCEMENT_TERMINAL_ACTION (B2, at S1), EXIT_REALLOCATION_FAILURE (S3 reallocation timeout), ZONE_SUPPLY_EXHAUSTED (inert) |
| Exit stages (`ExitState`) | S0 ACTIVE, S1 EXIT_DECLARED, S2 NOTICE_PERIOD, S3 ROUTING_RESTRICTED, S4 EXECUTION (point of no return), S5 OFFBOARDING, S6 EXIT_COMPLETE. Abort to S0 only before S4; B2 never abortable (§3.4). |
| Exit custody status / custody type | PENDING, RESOLVED (written only on a `CUSTODY_CONFIRMED` with custody type `EXIT_RELEASE`, which nothing produces, → ISS-NBREC-190) |

### 13.4 Customer side

| Enum | Values |
|---|---|
| `SecurityDepositStatus` (customer SD order) | CREATED, ROUTER_PICKED_BUT_NO_UPI, PROCESSING, SUCCESSFUL, FAILED, CLOSED. Only CREATED, PROCESSING, FAILED and SUCCESSFUL are exposed as ROUTER_REFUND_ORDER_CREATED/_PROCESSING/_FAILED/_COMPLETED; CLOSED and ROUTER_PICKED_BUT_NO_UPI pass through as raw names. customer-java then remaps ROUTER_PICKED_BUT_NO_UPI to ROUTER_REFUND_ORDER_CREATED, and detached + CLOSED to ROUTER_REFUND_ORDER_COMPLETED. |
| customer-java `CustomerState` (ordinal) | ACTIVE=0, INACTIVE_GRACE=1, INACTIVE_PICKUP_PENDING=2, REMOVED=3, ACTIVE_PUTCREATED=4 |
| customer-java `CustomerStatus` | ACTIVE, GRACE, EXPIRED*, PICKUP_INITIATED*, PICKUP_COMPLETED*, ROUTER_REFUND_ORDER_CREATED/_PROCESSING/_FAILED/_COMPLETED, ROUTER_PICKED_BUT_NO_UPI, CLOSED (*never referenced) |
| Customer app status | ACTIVE, GRACE, ROUTER_REFUND_ORDER_CREATED/PROCESSING/FAILED/COMPLETED, UNKNOWN |
| Chat `CustomerWorkflowState` | ACTIVE_PRE_EXPIRY, ACTIVE_PUTCREATED, INACTIVE_POST_EXPIRY, INACTIVE_PICKUP_CREATED, REMOVED, UNKNOWN |
| `WgStatus` | PAID (0), DUE_ON (1), OVERDUE (2), OVERDUE_INTEREST (3), INTERNET_STOPPED (4), DISCONNECTED (5), REMOVED (6) |
| `LateFeeWaiverCode` | INVALID_PHONE (never returned), USER_NOT_FOUND, NO_LATE_FEE, ALREADY_WAIVED, PAYMENT_IN_PROGRESS, PAYMENT_SUCCESSFUL, PAYMENT_FAILED, ORDER_CLOSED (also returned when no non-closed order exists), plus a literal INVALID_STATUS that no status can reach |
| Polygon mapping type | DEFAULT, OLD_CUSTOMER_CONFIG, NEW_CUSTOMER_CONFIG, MIGRATED_CUSTOMER_CONFIG |
| Dormant | `ReturnType` SELF_DROP, PICKUP (on a table never read or written); `RefundStatus` (empty) |

### 13.5 Legacy

| Enum | Values |
|---|---|
| Legacy pickup record status | The legacy ticket service's own values are the strings OPEN, RESOLVED and CLOSED; a `ROUTER_PICKUP` record ends in CLOSED. Wiom Hub hard-codes labels for a numeric status: 0 TODO, 1 OPEN, 2 RESOLVED, 3 SEND TO WIOM. CLOSED has no Hub label, and which API feeds the numeric value is UNKNOWN. |
| Legacy resolution type | RECOVERED, ROUTER_PICKED, CUSTOMER_MIGRATED, SHIFTING_COMPLETED. Task-side inputs `CUSTOMER_RECOVERED` and `ROUTER_RECOVERED` are rewritten to RECOVERED and ROUTER_PICKED. SHIFTING_COMPLETED is written when the legacy task service resolves a record with resolution type `SHIFTING_COMPLETED` in its task data (the task service is not readable); such a Kapture-linked shifting record also skips the auto-closure check on resolve (§16.5). Kapture inputs are "Router Picked" and "Customer Recovered". |
| Legacy ticket type (Kapture disposition mapping) | `SHIFTING_TICKET` (dispositions under "SHIFTING REQUEST"; §16.5); `ROUTER_PICKUP` (including "ROUTER PICKUP\|SERVICE NOT AVAILABLE IN NEW AREA (SHIFTING)" and "REMOVE CONNECTION\|MOVING HOUSES - OUTSIDE PARTNER ZONE") |
| partner-slot `RouterVerificationStatus` | PENDING, REJECTED, APPROVED |
| Inventory state events | ToBePicked → TO_BE_PICKED_UP, CustomerRecovered → INSTALLED, RouterRecovered → IDLE, DeviceLost → LOST |
| `InventoryStatus` | NEW, IN_WAREHOUSE, IN_TRANSIT, IDLE, INSTALLED, TO_BE_PICKED_UP, LOST, RTO_INITIATED, DEFECTED, WRITTEN_OFF (label "Written off"; declared, but no inventory-service code path sets it; only LOST is written, from `DeviceLost`), SALE_TO_PARTNER |

**What "written off" can mean.** Three different things carry the name: custody LOST priced as a loss (Path B ₹200 or Path A age band, §9.2–9.3); custody WRITTEN_OFF, which moves ₹0 today (→ ISS-NBREC-48); and inventory-service WRITTEN_OFF, which nothing writes. A Wiom Ops team metric of "written off" must say which one it counts.

### 13.6 Service requests (SRS)

| Enum | Values |
|---|---|
| `ComplaintStatus` | INTAKE, CLASSIFIED, ASSIGNED, ESCALATED, PENDING_VERIFICATION, RESOLVED, CLOSED, UNRESOLVABLE, REDIRECTED, RECLASSIFIED_TO_PLATFORM. Terminal: CLOSED, UNRESOLVABLE, REDIRECTED (meanings in §16.7). |
| `UnresolvableReason` | CUSTOMER_UNREACHABLE and INFRASTRUCTURE_UNAVAILABLE (written only when a CSP closes a direct-resolve subtype as unresolved, which accepts any value), CONNECTION_INACTIVE, MAX_ESCALATION_REACHED (SHIFTING only), CUSTOMER_NOT_HOME, CUSTOMER_REFUSED, NOT_TODAY, AREA_NOT_SERVICEABLE, OTHER (shifting not-serviceable), DEVICE_NOT_COMPATIBLE |
| `SecondarySubtype` | NO_INTERNET, SLOW_INTERNET, INTERMITTENT_DROPS, FREQUENT_DISCONNECTION, DROPS_IN_SPECIFIC_AREA, INCOMPLETE_INSTALLATION, POOR_SIGNAL_QUALITY, DEVICE_NOT_CONFIGURED, CABLE_ISSUE, NETWORK_OUTAGE, TELEMETRY_THRESHOLD_BREACH, PLATFORM_DEGRADATION, SUPPLY_BLOCKED (reachable only through the CAEO branch, which never runs, → ISS-NBREC-200), RECHARGE_DONE_NO_INTERNET, OPTICAL_POWER_OUT_OF_RANGE, TV_CAMERA, ADAPTER, RECHARGE_EXPIRED. Direct-resolve subtypes (closed on the CSP's own decision): TV_CAMERA, ADAPTER, RECHARGE_EXPIRED. |
| Verification method | SYSTEM_VERIFIED (also written by direct resolves, committed swaps and Kapture closure sync), CUSTOMER_CONFIRMED, TIMEOUT_AUTO_RESOLVED; shifting closures write the literal `CVS_SHIFTING` |

---
## 14. Notifications and communications

### 14.1 To the CSP (csp-notification-service → CleverTap; copy lives in CleverTap and is UNKNOWN)

Recipients are chosen per event from a fixed event-to-role map; a Parameter Store override of that map is possible but not visible (→ ISS-NBREC-151).

| Source event | CleverTap event | Recipients | Notes |
|---|---|---|---|
| `ES_NBREC_CANDIDATE_CREATED` | `pickup_task_created` | OWNER, MANAGER_PLUS, MANAGER | Page `PICKUP_TASK_DRILLDOWN`, which the CSP app does not route: a tap stays on Home (→ ISS-NBREC-192). Payload sent: task id (`execution_id`), Netbox id, connection id, state, attention version and type, task family, aggregation type, batch key and `recovery_pending_since`. **No `deadline_at`, no count and no customer data**: the translator drops the customer id and mobile the event carries, and the event itself has no deadline and no creation time. CleverTap `ts` = `recovery_pending_since`, not the creation time that the install, ISP Plan Renewal and restore task-created pushes use, so a late or replayed creation is backdated; how CleverTap treats a backdated live-trigger event is UNKNOWN (→ ISS-NBREC-193, §19 Q63). A date or count in the copy needs a TAS event change plus a translator change; recomputing a date in CleverTap from `recovery_pending_since` would hard-code a window whose prod value is UNKNOWN. Coalescing pickups into one push needs new batching, because the service sends one push per event. The restore translator already sends `deadline_at`. |
| `ES_NBREC_TASK_ASSIGNED` | `pickup_task_assigned` | The assigned Technician only | TEAM_MEMBER only; delivery UNKNOWN (§5.3, → ISS-NBREC-106). Page `PICKUP_TASK_DRILLDOWN`, not routed by the CSP app (→ ISS-NBREC-192); the Technician's app does route it to the task. |
| `COMP_RECOVERY_PAYOUT_ISSUED` | `compensation_pickup_credit_issued` + `wallet_credit_posted` | OWNER, MANAGER_PLUS | Only `credit_type=RECOVERY_PICKUP`; otherwise both are dropped (→ ISS-NBREC-117). Page `BELIEF_BREAK_PICKUP_50`, which the CSP app logs as "not yet implemented" and stays on Home (→ ISS-NBREC-192) |
| `DEVICE_LOSS_SETTLEMENT_EXECUTED` (`CUSTOMER_NONRECOVERY`) | `device_loss_sd_deducted` | OWNER, MANAGER_PLUS, MANAGER | `pn_type=DEVICE_PICKUP_FAILED_SD_DEDUCTED`, page `LOSS_BATCH_SUMMARY`. **Bypasses DND**; go-live cutoff applies |
| `DEVICE_CUSTODY_RECONFIRMED` (a LOST Netbox found) | `device_recovered_no_refund` / `device_recovered_wallet_refund_scheduled` / `device_recovered_sd_refund_scheduled` | OWNER, MANAGER_PLUS, MANAGER | Dropped when the event is older than the go-live cutoff, when the source state is WRITTEN_OFF, or when `reversalKind=LIABILITY_CLEARED`. `CANCEL_BEFORE_CHARGE` sends the no-refund push. `CREDIT_SCHEDULED` sends the SD push when `lost_reason=NOT_RECOVERED_FROM_CUSTOMER` and the wallet push otherwise. Any other kind is logged and dropped. The SD refund push has no `pn_type` and opens page `DEVICE_DETAIL` (→ ISS-NBREC-87, ISS-NBREC-132). |
| `DEVICE_LOSS_SETTLEMENT_EXECUTED` (`CUSTODY_LOSS`, Path A) | `device_loss_wallet_deducted_batch` | OWNER, MANAGER_PLUS | **Bypasses DND**; go-live cutoff applies |
| `SD_TOPUP_REQUIRED` | `sd_topup_required` | OWNER, MANAGER_PLUS | Repeats on every cadence attempt while the shortfall lasts (→ ISS-NBREC-124) |
| `SD_MINIMUM_BREACH_EXECUTED` | `sd_minimum_breach_executed` | OWNER, MANAGER_PLUS | — |
| `CUSTODY_CARRY_FEE_ACCRUED` | `custody_carry_fee_accrued` | OWNER, MANAGER_PLUS | — |

The go-live cutoff `DEVICE_LOSS_GO_LIVE_CUTOFF_AT` belongs to csp-notification-service, has no default and must be set in Parameter Store.

- **Events with no push.** Acknowledged, proof submitted, verification approved or rejected, URGENT, OVERDUE, completed, cancelled, failed. The URGENT and OVERDUE timers only bump the in-app attention counter and the timeline (→ ISS-NBREC-153). A **liability-reversal request** (`CUSTODY_LOSS_LIABILITY_REVERSAL_REQUESTED`, raised by a rescue, recharge reclaim, reinstall or CSP self-revert) has no subscriber or role mapping in csp-notification-service, so a ₹200 or Path A reversal by those routes is silent; only the custody-scan route (`DEVICE_CUSTODY_RECONFIRMED`) pushes.
- **Reusable notification precedents (not used by NBREC).** (1) **Daily per-CSP summary:** TAS's install-day reminder, a daily EventBridge cron (§11.6) on `POST /internal/task/install-day-reminders`, bumps attention on each matching task and emits a per-CSP `ES_INSTALL_DAY_REMINDER_SUMMARY` (registered in TAS's producer list) and a per-executor summary; csp-notification-service sends the CSP summary to OWNER, MANAGER_PLUS and MANAGER. Whether the cron rule exists in prod is UNKNOWN (§19 Q62). (2) **Pre-deadline one-shot warning:** csp-notification-service's own `/notification/internal/task/restore-sla-warning` callback, which sends `RESTORE_SLA_WARNING` to the same three roles. (2) is scheduled by the notification service itself from the restore-created event's `deadlineAt` (one-shot timer 30 minutes before, cancelled on completed or recalled; `inbound/InboundEventProcessingService.java:260,278,295`, `slawarning/RestoreSlaWarningScheduler.java:38-43`), needs no producer event, and bypasses Do Not Disturb (`translate/EventTranslator.java:447-453`); its scheduler flag is off in prod yml (`application-prod.yml:24`), so restore SLA warnings are likely not sent. A pickup summary or pre-deadline warning would extend one of these rather than need a new path; for (2), `ES_NBREC_CANDIDATE_CREATED` already carries `recovery_pending_since` (`EventTranslator.java:163`), so TAS would need no new event.
- **Masked calling.** ivr-service `/es-nbrec-task-assigned` updates the masked-calling contact: the CSP for SELF, the Technician for TEAM_MEMBER. How the subscription is wired is UNKNOWN.

### 14.2 To the customer (message orchestrator workflows; template text and CleverTap channels UNKNOWN)

**Delivery.** Each workflow template is a database row in the message orchestrator. Triggering a workflow writes the message, in each language, to the customer's in-app chat history and publishes one CleverTap event keyed on the customer's mobile number (fire-and-forget). Whether CleverTap then fans out to SMS, WhatsApp or push, and so whether a customer who has removed the app is reached, is CleverTap campaign configuration (UNKNOWN, §19 Q34).

| Workflow | When |
|---|---|
| `router_return_requested` | Chat intent `createNetboxPickup`, only in chat states ACTIVE_PRE_EXPIRY and INACTIVE_POST_EXPIRY |
| `router_pickup_ticket_created` | New order, home pickup, no UPI ID (→ ISS-NBREC-145) |
| `router_pickup_upi_submitted_self_drop` | Self-drop chosen (→ ISS-NBREC-145) |
| `router_pickup_upi_submitted_pickup_requested` | Home pickup with UPI ID. The "late fee ≤ 0" check applies only when an existing order is updated (→ ISS-NBREC-139). |
| `router_pickup_upi_submitted_late` | UPI ID present and late fee > 0. On a new order this effectively never fires (→ ISS-NBREC-139). |
| `router_pickup_no_action_slab_change` | Late-fee slab changed, no UPI ID (→ ISS-NBREC-145) |
| `router_pickup_resolved_upi_missing` | Netbox picked, no UPI ID (one-shot) |
| `removed_check_deposit_refund_status` | UPI ID added after pickup (sent before the payout attempt, → ISS-NBREC-24). Chat also returns it for intent checkRefundStatus in state REMOVED. |
| `router_pickup_ticket_resolved` | Payout accepted by payments-service |
| `router_refund_completed` | Payout succeeded |
| `customer_care_triggered_addUPIID` | Wiom Hub "Send UPI reminder" |
| `cancel_netbox_pickup_plan_active` / `_inactive` | Customer cancelled the return. Chat also returns these names for the cancel intent in states ACTIVE_PRE_EXPIRY and INACTIVE_POST_EXPIRY, where no pickup exists. |
| `cancel_netbox_pickup_plan_active_chat` / `cancel_netbox_pickup_plan_inactive_chat` | Chat cancel intent in ACTIVE_PUTCREATED / INACTIVE_PICKUP_CREATED |
| `cancel_netbox_pickup_removed_inform`, `inactive_check_pickup_status`, `inactive_check_deposit_refund_status`, `inactive_pickup_unknown_fallback` | Other chat workflows on this journey. Below app version 3094 the cancel intent is redirected to a fallback intent (default configurable as `VERSION_GATE_CANCEL_NETBOX_PICKUP`). |
| `router_pickup_self_drop_locations_shown` / `router_pickup_keep_router_selected` | Chat CTAs "where to submit" / "don't return" |
| `renewal_post_expiry_r11/r15/r16/r19_{new,old}_user` | PayG post-expiry messages quoting an expected refund. Only the **new-user** R16 and R19 messages compute a late fee, by days after expiry (→ ISS-NBREC-70); old-user R16 and R19 carry refund and pickup charge only. Old-user messages take the refund from the polygon config's deposit amount (falling back to the customer's `sdAmount`); new-user messages take it from the customer's `sdAmount`. These create no pickups. The `renewal_r0_expired_{new,old}_user` workflows are in the same family but quote no refund. **Scheduling:** for PayG plans, every activation or recharge schedules all of them at once, as separate scheduler events at 0, 11, 15, 16 and 19 days after plan end. They are independent of `CUSTOMER_TIMELINE_R15`, so deferring or suppressing R15 does not stop them, and the day-16 and day-19 messages would still quote a refund, a late fee and a pickup charge. Any change to R15 timing must also cancel or re-word these; a call to invalidate the new-user set already exists (§3.3). |

No message is sent on payout `FAILED` (→ ISS-NBREC-66).

**Other channel (not used by NBREC).** customer-java has its own direct channel: a communication service that sends SMS or WhatsApp through Gupshup, or a push to the customer's FCM tokens, by template code. It already does "push, then SMS when the push fails or there are no FCM tokens" for notifications about a customer's support records, sends SMS for autopay reminders, and sends WhatsApp in the T26 renewal step. No NBREC message uses it. It is the existing route to a customer who has removed the app (§18, §19 Q34).

---

## 15. Events

**How CSP-platform events are delivered.** CSP-platform services publish events to the URLs registered in the routing registry: each subscription is a service, an event type, a URL and an HTTP method, and the outbox delivers by HTTP. A customer-side consumer of a CSP-platform event (for example customer-java's `ProcessRouterPicked`, whose request fields match a registry subscriber endpoint) would therefore be a registry subscription to a customer-java HTTP endpoint, not a RabbitMQ or SQS hop. Subscription rows are not readable (§19 Q6, Q12).

| Event | Producer → consumers | Meaning |
|---|---|---|
| `NEW_ROUTER_PICKUP_TICKET` (Azure Service Bus queue `ticket`) | customer-java → legacy ticket service | Create the legacy pickup record (dedup per NAS id) |
| `CUSTOMER_RECHARGED_V2` (queue `ticket`) | customer-java → legacy ticket service | Close the pickup record (recharge or cancel) |
| `ticket.created.pickup-netbox` (RabbitMQ `prod.ticketjava.topic`) | ticket-service-java (not readable) → customer-java | Legacy pickup created; customer-java re-runs its pickup routine (→ ISS-NBREC-150) |
| `CUSTOMER_CLOSE_TICKET` (`ROUTER_PICKED`) | tickets-service-net → customer-java | Netbox picked (legacy): free the Netbox, mark the customer REMOVED, archive, trigger the refund. Sent only by a status update, not by `CLOSE_ALL_TICKETS` (§16.3). |
| `CUSTOMER_DEACTIVATION_REQUEST` (HTTP) | customer-java → Connection Lifecycle | Move the connection to PENDING_DEACTIVATION (→ ISS-NBREC-171) |
| `SYSTEM_DEACTIVATION` | Exit OS → Connection Lifecycle | One CSP-level event; Connection Lifecycle fans it out over the exiting CSP's connections |
| `CL_DEACTIVATION_INITIATED` | Connection Lifecycle → Asset Custody, TAS (install and recharge modules), CAEO, Capacity Coverage, Visibility, Demand Allocation | Deactivation begun. Payload: event, correlation and causation ids, connection id, timestamp, initiated-at, previous and new state, CSP id, **zone id** (filled from the connection on every emit path), triggering event id, deactivation reason, deactivation source, hold flags at deactivation. Asset Custody reads the zone id but stores it nowhere (§3.5). |
| `RENEWAL_CAPTURE_PAYMENT` (RabbitMQ, routing key `successful.customer.recharge`) | customer-java → csp-bridge | A customer paid a recharge. csp-bridge calls CRV's payment-confirmed endpoint synchronously; a CRV 4xx is logged and dropped (§11.3, → ISS-NBREC-180) |
| `CUSTOMER_RECHARGE_CONFIRMED` | CRV → CAEO | Recharge confirmed for the customer's **newest** connection, whatever its state (→ ISS-NBREC-180) |
| `CAEO_RESCUE_INTENT` | CAEO → Connection Lifecycle | Customer recharge while CAEO records the connection as PENDING_DEACTIVATION; processed as a rescue |
| `CL_CONNECTION_RESCUED` | Connection Lifecycle → Asset Custody, CAEO, Capacity Coverage | Rescue (including customer cancel); Netbox back to DEPLOYED. Always emitted on rescue. |
| `CL_CONNECTION_ACTIVATED` | Connection Lifecycle → Asset Custody, Demand Allocation, Capacity Coverage, CAEO, Quality, Visibility, TAS (install and recharge) | Connection ACTIVE. On a rescue, emitted only when a recharge window is open. |
| `DEACTIVATION_COMPLETE` | **No producer found** → Connection Lifecycle | Accepted only with completion type `TIMEOUT_P77`, which is de-wired |
| `ASSET_CUSTODY_DEVICE_RETURNED` | Asset Custody → Connection Lifecycle | Warehouse return of any Netbox that still references a connection. Moves the connection found by the Netbox's current, else last, connection id to DEACTIVATED (reason `WAREHOUSE_DEVICE_RETURN`) from any non-DEACTIVATED state: ACTIVE, PAUSED and PENDING_INSTALL via PENDING_DEACTIVATION; REQUESTED and PENDING_DEACTIVATION directly. A no-op only when already DEACTIVATED. A connection revived by recharge is therefore force-deactivated (→ ISS-NBREC-07). |
| `CUSTODY_STATE_CHANGED` | Asset Custody → TAS, Compensation, Payment Settlement (no-op), Capacity Coverage, Visibility, others | Every custody transition. LOST (`NOT_RECOVERED_FROM_CUSTOMER`) fails the task and prices ₹200; LOST with other reasons prices Path A; RETURNED completes the task. Two emitters misreport the from/to states (→ ISS-NBREC-49, ISS-NBREC-21). |
| `DEVICE_ENTERED_CUSTOMER_RECOVERY` | Asset Custody → TAS | Create the pickup task (carries `sd_deduction_display`; carries no deactivation reason, → ISS-NBREC-109, and no customer id, although the custody record holds one, set at install) |
| `ES_NBREC_CANDIDATE_CREATED` | TAS → notification | Pickup task created. Carries `customer_id` (and customer mobile), which TAS resolves best-effort from the last connection id through Connection Lifecycle, then customer-java; null when that lookup fails. **Neither is stored on the task** (§4.2): completion re-resolves the customer id, and any later consumer that needs the customer must call the lookup again or add a column. It carries no creation time and no `deadline_at`; its only time is `recovery_pending_since` (§14.1, → ISS-NBREC-193). |
| `ES_NBREC_PICKUP_ACKNOWLEDGED`, `ES_NBREC_PROOF_SUBMITTED`, `ES_NBREC_VERIFICATION_APPROVED`, `ES_NBREC_VERIFICATION_REJECTED`, `ES_NBREC_CANDIDATE_COMPLETED`, `ES_NBREC_CANDIDATE_FAILED` | TAS → **no consumer found** in readable repos | Lifecycle signals (→ ISS-NBREC-153) |
| `ES_NBREC_TASK_ASSIGNED` | TAS → notification, ivr-service (delivery UNKNOWN) | Assignment |
| `ES_NBREC_CANDIDATE_CANCELLED` | TAS → Asset Custody | Only `CSP_REPORTED_UNABLE` acts: Netbox goes LOST |
| `ES_NBREC_DEVICE_RECOVERY_CONFIRMED` | TAS → Asset Custody | A command: CSP pickup confirmed, Netbox goes CUSTOMER_RECOVERY_PENDING → IDLE. Carries `customer_id`, resolved best-effort through Connection Lifecycle by last connection id (null on failure), and the proof reference on the command path. TAS also re-emits it, with a customer id and no proof, after Asset Custody-driven closures (custody scan, internal recovery, warehouse return). Asset Custody is its only routed subscriber; no customer-side subscriber exists in readable repos, and Asset Custody rejects the echo, so the TAS outbox retries it and gives up (→ ISS-NBREC-45). |
| `DEVICE_RECOVERY_CONFIRMED` | Asset Custody → Compensation, TAS | Payout evaluation; task close. Carries no customer id. `proof_reference` is always null: Asset Custody's recovery-confirmed request has no proof field, and the custody-scan photo is written only to the custody audit log (→ ISS-NBREC-174). |
| `DEVICE_RESCUED` | Asset Custody → TAS | Cancel the task (`RESCUED`) |
| `COMP_RECOVERY_PAYOUT_ISSUED` | Compensation → Payment Settlement, notification | ₹50 credit instruction |
| `COMP_DEVICE_LOSS_LIABILITY` | Compensation → Payment Settlement | ₹200 (or Path A) liability |
| `DEVICE_LOSS_SETTLEMENT_EXECUTED`, `SD_TOPUP_REQUIRED`, `SD_MINIMUM_BREACH_EXECUTED` | Payment Settlement → notification | Deduction collected; CSP Security Deposit below minimum; breach enforced |
| `CUSTODY_LOSS_LIABILITY_REVERSAL_REQUESTED` | Asset Custody → Payment Settlement | Reverse the loss charge (rescue, recharge, reinstall, self-revert) |
| `DEVICE_CUSTODY_RECONFIRMED` | Asset Custody → Payment Settlement, Connection Lifecycle, csp-notification-service | A LOST or WRITTEN_OFF Netbox found by a CSP scan. Payment Settlement acts only on source state LOST and refunds by the due's settlement source (§9.2). Connection Lifecycle gets a connection id only when custody has not already marked the connection deactivated, which after recovery entry it always has. Notification picks the push by `reversalKind` and `lost_reason` (§14.1). The push wording and the refunded pocket are therefore decided by different fields. |
| `CUSTODY_CARRY_FEE_ACCRUED` | Asset Custody → Compensation, notification, Visibility | Carry-fee units, becoming a carry-fee debit |
| `ASSET_LIABILITY_SETTLED` | Asset Custody → Payment Settlement | Write-off liability; Payment Settlement applies ₹0 (→ ISS-NBREC-48) |
| `inventory.device.returned` | inventory-service → bridge → Asset Custody confirm-return | Warehouse return (→ ISS-NBREC-79) |
| `EXIT_STAGE_CHANGED` | Exit OS → Payment Settlement, Asset Custody, Demand Allocation, TAS (install, recharge, restore; **not** NBREC) | Exit stage change; S5 drives the custody retrieval fan-out and Payment Settlement's second tranche (§3.4). Asset Custody ignores every stage other than S5. |
| `CROSS_CSP_FLAG_RAISED` | Asset Custody → **no consumer** | A CSP's custody scan resolved a Netbox mapped to another CSP; a cross-CSP flag record was written (→ ISS-NBREC-197) |
| `SWAP_COMMITTED`, `SWAP_FAILED` | Asset Custody → SRS | Custody swap committed (old Netbox to RETRIEVAL_PENDING, new one DEPLOYED on the connection) or failed. On failure SRS clears the swap Netbox ids on its service request (§16.6, → ISS-NBREC-196) |
| `inventory.device.swapped` (`INVENTORY_DEVICE_SWAPPED`) | inventory-service → **no consumer** in readable repos | A legacy Netbox swap was made through inventory-service (→ ISS-NBREC-195) |
| `CUSTOMER_DEVICE_SWAPPED` (SQS / universal handler) | producer not readable → customer-java | Rewrites only the Netbox id on customer-java's customer record (→ ISS-NBREC-195) |
| `CAEO_ACCESS_STATE_CHANGED` | CAEO → SRS (and others) | SRS logs it and stores nothing (→ ISS-NBREC-200) |
| `EXIT_COMPLETED` | Payment Settlement → Asset Custody, Exit OS | Emitted on S5 entry after the second tranche and wallet close, not at exit completion. Asset Custody writes off every RETRIEVAL_PENDING Netbox of the CSP; Exit OS records settlement complete and ignores the residual it carries (→ ISS-NBREC-188, ISS-NBREC-189) |
| `CUSTODY_CONFIRMED` | Asset Custody → Exit OS | All of the CSP's Netboxes are terminal. Carries no custody type, so Exit ignores it (→ ISS-NBREC-190) |
| `SRS_SHIFTING_COMPLAINT_TERMINAL`, `ES_SHIFTING_NOT_SERVICEABLE_REPORTED` | SRS → TAS; TAS → SRS | Shifting request closed; CSP reported not serviceable. tickets-service closes the Kapture-linked record on a separate `HANDLE_SHIFTING_NOT_SERVICEABLE` queue message whose producer was not traced (§16.5) |
| `payout.events.customer` (SUCCESS / FAILED) | payments-service → customer-java → customer profile service | Customer refund result (→ ISS-NBREC-65, ISS-NBREC-144) |

---

## 16. Parallel and legacy paths

### 16.1 One trigger creates up to four records

The customer-java pickup routine creates two records directly: the legacy ticket-service record and the Connection Lifecycle deactivation. That deactivation then leads to the Asset Custody custody change and the TAS pickup task, a chain that is event-linked and reconciles within itself. The legacy record starts its own chain: the legacy ticket service sends a create-task message to the legacy task service. Whether that chain is still live end to end (task service, partner-slot photo verification, inventory `TO_BE_PICKED_UP`) is UNKNOWN; no scanned app creates partner-slot rows (→ ISS-NBREC-76). Between the legacy record and the NBREC chain only partial bridges exist (→ ISS-NBREC-75):
- an active-plan cancel closes the deactivation, the customer SD order and the legacy record;
- a recharge closes the legacy record through `CUSTOMER_RECHARGED_V2`;
- NBREC completion (`ProcessRouterPicked`) frees the Netbox, marks the customer REMOVED and updates the customer SD order, but never closes the legacy record or its task;
- a plan-inactive cancel closes nothing.

### 16.2 Which record drives which surface

| Surface | Driven by |
|---|---|
| Customer state and chat state | Legacy record |
| Wiom Hub customer "Net Box Return Requests" tab | Legacy record + customer SD order (never NBREC) |
| Customer cancel eligibility | Legacy record (the app's cancel row uses the customer SD order instead, → ISS-NBREC-74) |
| Wiom Hub "Pickup Tickets" | partner-slot (legacy photo verification) |
| Kapture record view (Wiom CX users) | Legacy record only, never NBREC; resolving it can close the legacy record and trigger the refund (§16.3) |
| CSP app, the Technician's app, Wiom Hub "Netbox Pickup Tickets", CSP payout and deduction | NBREC (TAS + Asset Custody) |
| Warehouse and partner inventory counts | inventory-service (→ ISS-NBREC-78) |

Approving on one Wiom Hub screen does not affect the other (→ ISS-NBREC-77).

### 16.3 Where the customer SD refund trigger comes from

There are two candidate routes:
1. **Legacy.** The pickup record closes with `ROUTER_PICKED` through a status update. That happens when the task side reports `ROUTER_RECOVERED`, or when a Wiom CX user resolves the mirrored Kapture record as "Router Picked". The Kapture webhook maps that to `ROUTER_PICKED` and calls the same status update with customer notification on by default; it checks no custody or NBREC state, and it runs only when `ENABLE_KAPTURE` and `ENABLE_KAPTURE_WEBHOOK` are both true (prod UNKNOWN, §19 Q50). Only a status update sends `CUSTOMER_CLOSE_TICKET` to customer-java, which then frees the Netbox, revokes the mandate, marks the customer REMOVED, schedules archival after `delayedArchivalDurationMinutes` (30, code default), and triggers the refund. The refund call is best-effort: an exception is logged and swallowed.
2. **NBREC.** `POST /RouterPickup/ProcessRouterPicked` has fields that mirror `ES_NBREC_DEVICE_RECOVERY_CONFIRMED`, and it does the same steps. **No caller was found** (→ ISS-NBREC-27). The customer-addressed NBREC signal already exists: TAS's `ES_NBREC_DEVICE_RECOVERY_CONFIRMED` carries `customer_id` (best-effort) on both the CSP command path and the custody-driven echo. It has no customer-side subscriber. Because CSP-platform events are delivered by HTTP to registry URLs (§15), wiring it would be a routing-registry subscription pointing at this customer-java endpoint, not a message-queue bridge; subscription rows are not readable (§19 Q6).

If only the legacy route fires, an NBREC-only recovery neither refunds the customer nor marks them REMOVED. This is UNKNOWN (§19 Q6).

Ways the legacy route fails to trigger a refund:
- **NAS lookup fails.** The whole `ROUTER_PICKED` handling is skipped, not only the refund: no Netbox free, no mandate revoke, no REMOVED, no archival and no refund (→ ISS-NBREC-28).
- **`CLOSE_ALL_TICKETS`.** It closes open records for a NAS, writing `ROUTER_PICKED` on `ROUTER_PICKUP` records, but never sends `CUSTOMER_CLOSE_TICKET`, so customer-java frees nothing and no refund is triggered (→ ISS-NBREC-29).
- **The 50-day close.** There is no timed sweep. It runs only when a new pickup request arrives for the same NAS: open pickup records older than 50 days are closed as `RECOVERED` and a new record is created. No Netbox was picked on the stale record, so no refund is lost there.

### 16.4 Customer exit or archival

- The Wiom Hub copy asks the user to ensure the Netbox has been collected, but the backend does not check this, and approve-exit skips the `REMOVED` check that scheduled archival applies (→ ISS-NBREC-33).
- Archival always reports success, even when parts of it fail.
- Archival sends `USER_CANCELLATION` to a gateway path that has no route. The deployed base URL is UNKNOWN. Even if the request reached Connection Lifecycle it would fail: it carries a random connection id, so no connection is found, whatever its state. The failure is swallowed, and no connection is ever moved.
- The Netbox is then marked free in the legacy remote system, unless the NAS or Netbox id cannot be found.
- No recovery starts.

### 16.5 Adjacent workflow: Shifting (SRS and TAS shifting family)

A live workflow already records "this customer is moving" and has the **current CSP move the same connection**. A relocation design must extend it or reconcile with it rather than add a parallel request. The SRS record is called a "complaint" in code (`primaryClass` SHIFTING); this file calls it a **shifting request**.

- **Intake: Kapture only.** A Wiom CX user records a Kapture disposition under "SHIFTING REQUEST". The legacy ticket service maps it to a `SHIFTING_TICKET` record and resolves the subtype: "OUTSIDE PREMISES", "OUTSIDE PREMISES - UNDER 500M" and "SHIFT TO NEW ADDRESS" are NEW_PREMISES (with new-address fields: address, pincode, landmark); every other shifting disposition is WITHIN_PREMISES. When the record is assigned to the CSP, the legacy ticket service notifies SRS. The customer app has no shifting entry point.
- **The shifting request (SRS).** SRS creates it with primary class SHIFTING and subtype WITHIN_PREMISES or NEW_PREMISES, and stores the new address. A NEW_PREMISES request without an address is rejected. Repeat requests for the same connection and subtype within `INTAKE_DEDUP_WINDOW_SHIFTING` (PT24H, prod yml) are counted on the existing request. The resolution SLA is PT96H on a calendar clock for both subtypes (prod yml). It never emits a resolution signal for quality.
- **Executor.** Always the connection's current CSP, on the **same connection**; no new booking or connection is created. TAS creates a task of family `SHIFTING` (in its restore module) and stores the new address on it. The CSP app and the Technician's app have a shifting drill-down.
- **CSP actions.** Two: submit resolution (sent for system verification), or report not serviceable with one of five reasons, `CUSTOMER_NOT_HOME`, `CUSTOMER_REFUSED`, `NOT_TODAY`, `AREA_NOT_SERVICEABLE` or `OTHER` (a note is meaningful only for OTHER). Not serviceable cancels the TAS task and emits `ES_SHIFTING_NOT_SERVICEABLE_REPORTED`; SRS then marks the request UNRESOLVABLE with that reason and emits `SRS_SHIFTING_COMPLAINT_TERMINAL`, which TAS consumes. tickets-service closes the Kapture record with "[System]: Shifting request closed — not serviceable at requested address." (on a queue message whose producer was not traced).
- **How it ends otherwise.** A successful move ends in the legacy record resolving as `SHIFTING_COMPLETED` (§13.5). SRS also closes an open shifting request on `CL_CONNECTION_DEACTIVATED`, as UNRESOLVABLE with reason `CONNECTION_INACTIVE`, closing its tasks and emitting `SRS_SHIFTING_COMPLAINT_TERMINAL`. It does **not** react to `CL_DEACTIVATION_INITIATED`, so a recovery leaves the shifting task open beside the pickup (→ ISS-NBREC-182).
- **Not serviceable at the new address leads nowhere on the CSP platform.** The not-serviceable path only cancels the TAS task and closes the request; it raises no pickup and no deactivation. The pickup for a customer who moved out of reach is raised separately: a Kapture "ROUTER PICKUP\|SERVICE NOT AVAILABLE IN NEW AREA (SHIFTING)" disposition creates a legacy `ROUTER_PICKUP` record (§3.1), and Wiom Hub's refund reasons include "Shifting beyond 200m".

### 16.6 Adjacent workflow: Netbox swap

A Netbox at a customer's home can be replaced by another one. Three code paths do this, and **only one of them updates Asset Custody**. So custody's DEPLOYED Netbox on a connection, which is the Netbox a pickup task names, may not be the one physically at the home.

| Path | Who starts it | What it writes | Reaches Asset Custody? |
|---|---|---|---|
| **Custody swap saga** (Asset Custody) | SRS, from a service request; the CSP app reaches it through the gateway's swap client | A custody swap record (swap id, the SRS service request's id, old and new Netbox ids, CSP id, connection id, state, commit reason, failure reason, timestamps); calls the legacy remote service to replace the Netbox; on commit, the custody flip below | **Yes**, only on commit |
| **inventory-service partner swap** | Wiom Hub customer detail, "NAS swap" (§8) | Calls the legacy remote service's Netbox change (`/router/ChangeRouterDevice`); rewrites inventory-service's own Netbox rows; writes an inventory swap audit record (from and to Netbox, partner, reason, swapped by, swapped at); publishes `inventory.device.swapped` | **No.** No readable service consumes the event (→ ISS-NBREC-195) |
| **customer-java `CUSTOMER_DEVICE_SWAPPED`** | A queue message whose producer is not readable | Rewrites only the Netbox id on customer-java's customer record | **No.** It reacts to a swap made elsewhere; it is not a swap path of its own |

**The custody saga.**
- **Guards (G1–G5).** The old Netbox (A) must be bound to the connection and DEPLOYED; the new Netbox (B) must be IDLE or CUSTODIED and not DEPLOYED elsewhere; both must be held by the requesting CSP. Neither Netbox, nor the service request, may already be in an active swap (REQUESTED or PROVISIONAL).
- **Order of steps, in one transaction.** Save REQUESTED → call the legacy remote service to replace A with B → on failure, FAILED; on success, PROVISIONAL. So once the transaction commits, an active swap is PROVISIONAL with the network swap already done.
- **Commit.** By a validation-layer check, a CSP override, or an automatic confirm at `SWAP_EXHAUST_CAP` after the start (PT20M, prod yml; needs the callback scheduler, which is on in prod yml). Commit moves A to RETRIEVAL_PENDING and clears its connection, customer and last-connection links, and moves B to DEPLOYED on the connection. Only then does custody change.
- **Failure.** Sets FAILED with a reason, cancels the auto-confirm and emits `SWAP_FAILED`. It does not roll back the remote replacement and does not change custody. FAILED rows are kept.
- **Deactivation during a swap.** `CL_DEACTIVATION_INITIATED` fails any active swap on the Netbox with reason `CONNECTION_DEACTIVATED`, before the custody state check (§3.5). Custody still names A, so A enters recovery and gets the pickup task, while B, which is at the home, stays IDLE or CUSTODIED. SRS reacts to `SWAP_FAILED` by clearing the old and new Netbox ids and swap time on its service request; its "flagged for ops" step is a log line and a counter only (→ ISS-NBREC-196). The custody swap record keeps both ids.

**Records that can tie a found Netbox to a connection.** These already exist, with these keys:
- the custody swap record: by old or new Netbox id (active-swap lookups exist), with the connection id stored on the row. **No lookup by connection exists** today;
- the inventory swap audit record: by from or to Netbox id, plus partner;
- customer-java's customer record: its current Netbox id, as rewritten by `CUSTOMER_DEVICE_SWAPPED`.

The saga's guard set is the existing definition of a legal same-CSP swap (both Netboxes under the same CSP; the new one free stock; the old one deployed on that connection). Whether the legacy remote service holds a connection-to-Netbox mapping usable as independent evidence is UNKNOWN (§19 Q65).

### 16.7 Adjacent workflow: service requests (legacy SERVICE record → SRS service request → TAS service task)

A customer's internet fault report lives in up to two records, and **nothing links either to a pickup**. The SRS record is called a "complaint" in code; this file calls it a **service request**, and the CSP's work on it a **service task** (TAS `RESTORE` family).

- **Intake.** A customer fault report is a legacy record of type `SERVICE` in the legacy ticket service (tickets-service-net), mirrored to Kapture. Only when that record is assigned to `PARTNER` does the legacy ticket service also send it to SRS (customer id, record id and title), together with a legacy create-task message. The same forwarding applies to partner-assigned `CASH_COLLECTION`, `ROUTER_PICKUP`, `OTHERS` and `SHIFTING_TICKET` records. Records not assigned to a partner never reach SRS.
- **The SRS service request.** SRS resolves the customer's latest connection (any state) through Connection Lifecycle `GET /api/connections/customer/{customerAccountId}/latest`, and maps the record title to a problem type: for example "Internet Issues \| Internet Supply Down" → `no_internet`, "Internet Issues \| Slow Speed/Range Issues" → `slow_internet`. Internet problems get primary class `SERVICE_ISSUE`. A title in neither the built-in map nor SRS's type registry maps to `other` (class REQUEST) while `DIRECT_RESOLUTION_REGISTRY_SHADOW_MODE` is true (prod yml), and is rejected when it is false. The record is keyed by connection id and holds status, intake time, resolved time, closed time, CSP id, customer id, the legacy record id, primary class and subtype.
- **Execution.** `SERVICE_ISSUE` goes to the connection's CSP as a TAS service task (`RESTORE`), with a TAT and escalation. Escalation first tries an automatic handoff to another CSP and, once the handoff cap is reached, a platform task (`PLATFORM_TAKEOVER_INITIATED`); a SHIFTING request goes UNRESOLVABLE instead.
- **Read API.** SRS `GET /srs/api/complaints?connectionId=&status=` lists service requests by connection and one status. **The gateway has no client for it** (its only SRS client is for device swaps), so no CSP-side pickup screen can see a service request today.
- **CAEO is ignored at intake.** SRS treats every connection's access as enabled, so service requests on blocked or supply-blocked connections are classified as if access were on (→ ISS-NBREC-200).
- **Recovery and service requests.** A recovery does not close an open service request: SRS closes every open request on a connection only on `CL_CONNECTION_DEACTIVATED` (UNRESOLVABLE, `CONNECTION_INACTIVE`), which after a recovery arrives only at the warehouse return (§4.3). Partner-assigned `ROUTER_PICKUP` records also enter SRS and, mapping to `other`, end as REDIRECTED.
- **Money.** Resolving a service request pays the CSP nothing (§9).

**What a status means.**

| Status | Meaning for "was the fault fixed?" |
|---|---|
| INTAKE, CLASSIFIED, ASSIGNED, ESCALATED, PENDING_VERIFICATION | Open. |
| RESOLVED | Transient: SRS moves it to CLOSED once its resolution signal is delivered. **Not on its own evidence of a fix.** The recorded verification method is `SYSTEM_VERIFIED` for a completed service task, a committed device swap, a direct resolve of the subtypes `TV_CAMERA`, `ADAPTER` or `RECHARGE_EXPIRED` (closed on the CSP's own decision), and a Kapture closure sync; `CUSTOMER_CONFIRMED` when the customer confirmed; `TIMEOUT_AUTO_RESOLVED` when the customer did not answer. A connectivity check, when one ran, is recorded in the request's verification log with a telemetry verdict; which resolutions always carry one is UNKNOWN (§19 Q64). |
| CLOSED | Terminal; follows RESOLVED. Same caveat. |
| UNRESOLVABLE | Terminal; given up. Reasons written in code: `CONNECTION_INACTIVE` (connection deactivated), `MAX_ESCALATION_REACHED` (SHIFTING only), the shifting not-serviceable reasons, and any valid reason the CSP gives when it closes a direct-resolve subtype as unresolved (for example `CUSTOMER_UNREACHABLE` or `DEVICE_NOT_COMPATIBLE`). |
| REDIRECTED | Terminal; not handled as a fault: REQUEST-class records, including partner-assigned pickup records. |
| RECLASSIFIED_TO_PLATFORM | Moved to the platform. |

`RECHARGE_EXPIRED` is a `SERVICE_ISSUE` subtype with no plan-liveness check: the customer's plan had lapsed, so it is not a network fault. A rule that holds pickups on "any service request not RESOLVED" would therefore count pickup records (REDIRECTED) and lapsed-plan requests. Whether the connection-validation check can verify a PAUSED connection is UNKNOWN (§19 Q64).

**Customer-side history and remedy (customer-java).** customer-java already reads a customer's legacy `SERVICE` records within the current plan cycle (by customer account id and a from/to window, with created and resolution times), through the legacy ticket service. It uses them when a `SERVICE` record resolves: an apology coupon chosen by resolution time and the number of records in the cycle, a resolution message to the customer, and a CleverTap upload; the plan-extension step is commented out. This covers records that never reach SRS, and needs no new cross-service client from customer-java (§18).

## 17. Known Issues Register

Every bug, conflict, dormant path and spec divergence found in code, ordered by severity, then by id. Gaps in the numbering are candidates that were rejected on confirmation. Types, severities and statuses follow the template. "Evidence" points to Appendix A.2.

### S1 — money moved wrongly, or a customer or CSP harmed

### ISS-NBREC-01 — Recovery and pickup timers are switched off in the prod config
| Type | Severity | Status |
|---|---|---|
| DORMANT | S1 | NEEDS-PROD-DATA |

- **What happens:** TAS and Asset Custody skip creating any AWS EventBridge timer (and skip cancels) when their scheduler flag is false; they only log "Scheduler disabled". TAS defaults the flag to false; its prod yml sets `AWS_SCHEDULER_ENABLED: false` (with the comment "flip only after the prod Lambda + IAM role exist") and QA sets it true. Asset Custody defaults it to true, but both its prod and QA yml set it false. The separate `CALLBACK_SCHEDULER_ENABLED=true` (prod yml) gates a generic, reusable per-record callback dispatcher (swap and recheck are its first users), not recovery. TAS restore timers also run on their own gate (`RESTORE_SCHEDULER_ENABLED`, default true), so this flag stops only NBREC and custody recovery/dispatch timers. Unless the prod environment overrides the flag (an env var beats the profile yml), none of these timers is created in prod: URGENT and OVERDUE (at task creation), the verification timeout (at photo submit), the 30-day customer-recovery timeout (at deactivation), and the Blocked-pickup result window. Then the threshold state never moves to URGENT or OVERDUE; a photo whose verifier never answers stays VERIFICATION_PENDING; custody never runs the recovery-timeout sweep from its own timer, so Netboxes sit in CUSTOMER_RECOVERY_PENDING indefinitely, never go LOST, and the CSP is never charged the ₹200. No in-repo scheduled caller of the sweep exists. The internal task endpoints are, by their own comments, partly called by an external scheduler outside the repo, so an external cron could be calling the recovery-timeout sweep; only prod infrastructure shows whether it does. Because the sweep is global, one caller covers every Netbox. The 30-day window value itself is not set in any prod yml.
- **Where it bites:** NBREC threshold states (URGENT/OVERDUE), the VERIFICATION_PENDING timeout, Asset Custody CUSTOMER_RECOVERY_PENDING → LOST, the Blocked-pickup result window, the CSP Security Deposit deduction, and the CSP app urgency and overdue cues.
- **Impact:** If the flag really is off in prod, pickups never escalate on time, unanswered verifications hang forever, unrecovered Netboxes are never written LOST, and Wiom never collects the ₹200, so Netboxes quietly leak. It also decides whether ISS-NBREC-02, -03, -04 and -06 can end in LOST and a charge. If prod overrides the flag, none of this applies.
- **Do not compound:** Do not assume any NBREC or custody timer (URGENT, OVERDUE, verification timeout, 30-day recovery window, Blocked-pickup window) fires in prod. Confirm `AWS_SCHEDULER_ENABLED` in the prod task environments for both csp-tas-service and csp-asset-custody-service, and check for an external caller of `/internal/task/asset-custody/evaluate-customer-recovery-timeout`, before designing anything that relies on them. Do not add a new deadline-based rule on top of these schedulers without also fixing or confirming the flag. Do not treat `CALLBACK_SCHEDULER_ENABLED=true` as evidence that recovery timers run; it is a separate gate. Any change that turns the recovery timer on will mark LOST, in one global sweep, every CUSTOMER_RECOVERY_PENDING Netbox already past 30 days. Plan that backfill and its CSP charges first (a backfill endpoint runs the same sweep).
- **Related:** ISS-NBREC-34, ISS-NBREC-35, ISS-NBREC-100; §11.6; §19 Q1.
- **Evidence:** Appendix A.2, ISS-NBREC-01.

### ISS-NBREC-02 — An automated photo approval deadlocks the pickup task
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** When the photo verifier sends APPROVED, TAS only sets the verification status to APPROVED, publishes `ES_NBREC_VERIFICATION_APPROVED` and cancels the verification timeout. The task stays VERIFICATION_PENDING with reason `PROOF_UPLOADED`; the gateway shows it as VERIFIED. No service consumes `ES_NBREC_VERIFICATION_APPROVED`, and COMPLETED needs a recovery-confirmed trigger. Every in-app exit is then closed: (a) the Wiom Ops override (`PATCH /api/internal/nbrec/candidates/{id}/verification-status`) is refused with `VERIFICATION_NOT_PENDING`; (b) report-unable is allowed only from PENDING_PICKUP or IN_PROGRESS; (c) submit-proof needs IN_PROGRESS; (d) in the CSP app VERIFIED is a passive state, so the button bar and the report-unable item are hidden. The overflow "Ticket resolve करें" is still shown, but because reason `PROOF_UPLOADED` does not count as acknowledged, the app first calls acknowledge, which TAS rejects outside PENDING_PICKUP; the app shows an "acknowledge failed" toast and never reaches the scan, although TAS would accept a recovery-confirmed command from VERIFICATION_PENDING. Remaining exits are outside the task: a CSP custody scan on the Netbox tab, a warehouse return, or a rescue or activation. Otherwise, if the 30-day sweep runs (ISS-NBREC-01), custody goes LOST with `NOT_RECOVERED_FROM_CUSTOMER`, TAS marks the task FAILED, and Compensation books the ₹200, even though the photos were approved.
- **Where it bites:** Tasks in VERIFICATION_PENDING with verification APPROVED (CSP app shows VERIFIED, "Device verified / Team has completed verification"); the Wiom Ops override; the CSP app detail and overflow menu; the Asset Custody sweep; the Compensation charge.
- **Impact:** A CSP who did the pickup correctly and had the photos approved is told the Netbox is verified, but the task never completes. It sits forever or, if the sweep runs, goes LOST and the CSP is charged ₹200 with no ₹50. The Wiom Ops team has no override once the verdict is APPROVED.
- **Do not compound:** Do not treat verification status APPROVED or the VERIFIED display state as completion, recovery or a payout trigger. Completion comes only from a recovery-confirmed signal. Do not design a Wiom Ops action on top of the existing verification-status override for approved tasks; it refuses anything not PENDING. Any fix that makes APPROVED terminal must also send the recovery-confirmed signal to Asset Custody, cancel the 30-day custody timer, and clear the CSP app's passive-state gating. Do not assume the CSP can recover from the task screen: the in-app scan is unreachable there because acknowledge fails first.
- **Related:** ISS-NBREC-03, ISS-NBREC-38, ISS-NBREC-43, ISS-NBREC-99, ISS-NBREC-103; §5.4; §19 Q18.
- **Evidence:** Appendix A.2, ISS-NBREC-02.

### ISS-NBREC-03 — A final photo rejection leaves the CSP no way to finish, and nobody at Wiom is told
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** When a rejection arrives with verification attempts at or above `max-verification-attempts`, TAS moves the task VERIFICATION_PENDING → IN_PROGRESS with reason `VERIFICATION_REJECTED_FINAL`, marks it not actionable by the CSP, and publishes `ES_NBREC_VERIFICATION_REJECTED`. The only "Wiom follow-up" is a log line: no service consumes the event, no escalation task exists, and the Wiom Ops override is refused because the status is REJECTED, not PENDING. In the CSP app the button bar and the "Ticket resolve करें" item are hidden for exhausted tasks, and if start is reached at all it returns on the exhausted check **before** branching to the scan, so the scan is blocked too, although it uses no photo attempt and TAS would accept a recovery-confirmed command from IN_PROGRESS. The "Wiom will follow up" footnote is commented out, so the CSP sees only "Photo verification failed" plus the reason. Still reachable: report-unable from the overflow menu, which sends the Netbox straight to LOST and the ₹200 (ISS-NBREC-05), and the separate Netbox-tab custody scan. Otherwise the task waits for the 30-day sweep, then LOST, FAILED and ₹200. The attempt cap comes from an environment value with no yml value, so it is UNKNOWN from code. Whether Wiom Hub or csp-attention-framework-service reacts to the event is UNKNOWN.
- **Where it bites:** Tasks in IN_PROGRESS with reason `VERIFICATION_REJECTED_FINAL`; the CSP app detail screen (banner, button bar, overflow) and its start-work check; the Wiom Ops override; the Asset Custody sweep; Compensation.
- **Impact:** A CSP who physically has the Netbox but failed photo verification cannot use the scan that would prove it. The CSP must pay ₹200 via report-unable, find the Netbox-tab scan, or wait for an automatic LOST and the same charge. Nobody at Wiom is notified.
- **Do not compound:** Do not assume `VERIFICATION_REJECTED_FINAL` triggers any Wiom Ops follow-up; nothing consumes it, so any "Wiom will handle it" design must build that consumer. Do not reuse the app's "attempts exhausted" check to gate non-photo actions: it currently blocks the scan too. If you unblock it, change the start-work flow (the check runs before the scan branch) and the overflow gating together. Do not rely on the verification-status override as the Wiom Ops escape; it accepts only PENDING. Do not hard-code the attempt cap at 2; it is environment-driven.
- **Related:** ISS-NBREC-02, ISS-NBREC-05, ISS-NBREC-91; §5.4; §19 Q19.
- **Evidence:** Appendix A.2, ISS-NBREC-03.

### ISS-NBREC-05 — "Wiom will handle it" on report-unable is an immediate LOST and ₹200
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S1 | CONFIRMED-IN-CODE |

- **What happens:** The report-unable sheet warns "Pickup ticket will be removed from you and Wiom will handle it" (Hindi: "व्योम इस पर काम करेगा"). In fact TAS cancels the task with `CSP_REPORTED_UNABLE` and cancels its timers. Asset Custody, on `ES_NBREC_CANDIDATE_CANCELLED` with that reason, moves the Netbox CUSTOMER_RECOVERY_PENDING → LOST at once with `NOT_RECOVERED_FROM_CUSTOMER` and cancels the 30-day timer. Compensation prices that as the flat non-recovery charge (code default 20000 paise = ₹200). No code creates a Wiom follow-up task. The charge applies whatever reason the CSP picks: CUSTOMER_UNREACHABLE, CUSTOMER_REFUSED, ADDRESS_NOT_FOUND, DEVICE_DAMAGED and OTHER are all treated the same. The same sheet does show the deduction line "{amount} will be deducted from security deposit if Netbox is not picked up", but only when the backend supplies `sd_deduction_display`. So the money is disclosed conditionally; the mismatch is the "Wiom will handle it" promise.
- **Where it bites:** The CSP app report-unable sheet (warning and optional deduction line); TAS task CANCELLED; Asset Custody CUSTOMER_RECOVERY_PENDING → LOST; the Compensation charge; the CSP Security Deposit.
- **Impact:** CSPs are told Wiom will take over, but are charged ₹200 immediately, including for customer-caused failures, and nobody at Wiom is assigned to recover the Netbox.
- **Do not compound:** Do not describe report-unable as a handoff to Wiom in any copy or design: it is an immediate LOST and charge with no follow-up task. Do not assume the report-unable reason code changes the money outcome; Asset Custody ignores it. Any design that adds a Wiom follow-up must change Asset Custody's handling of `CSP_REPORTED_UNABLE`, not just the app copy. Do not rely on `sd_deduction_display` always being present to disclose the charge.
- **Related:** ISS-NBREC-39, ISS-NBREC-97, ISS-NBREC-113; §5.5; Levers "Report-unable semantics"; §19 Q21.
- **Evidence:** Appendix A.2, ISS-NBREC-05.

### ISS-NBREC-06 — A Technician bind cancels the pickup but leaves the 30-day loss clock running
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | NEEDS-PROD-DATA |

- **What happens:** A `DEVICE_BOUND_TO_CONNECTION` event is accepted for a Netbox in CUSTOMER_RECOVERY_PENDING. It records the current connection and publishes `DEVICE_RESCUED`, and TAS then cancels the active pickup task. Custody stays CUSTOMER_RECOVERY_PENDING: the recovery-pending timestamp is not cleared and the recovery-timeout schedule is not cancelled; only install completion to DEPLOYED finalises custody. The global sweep selects every Netbox in this state older than the window, whatever its current connection. If the install has not completed by then, the Netbox goes LOST (`NOT_RECOVERED_FROM_CUSTOMER`, actor SYSTEM) and Compensation books ₹200 while a Technician holds it. A later install completion from LOST is accepted and reverses the liability, but only if it happens. The bind does check CSP ownership before changing anything. Whether this fires depends on the sweep running (ISS-NBREC-01).
- **Where it bites:** A CUSTOMER_RECOVERY_PENDING Netbox after a Technician bind; the TAS task CANCELLED (`DEVICE_RESCUED`); the 30-day sweep; the Compensation charge; the CSP Security Deposit.
- **Impact:** A CSP can be charged ₹200 for a Netbox that is back in a Technician's hands with the pickup task already cancelled. The charge is reversed only if the install later completes.
- **Do not compound:** Do not treat `DEVICE_RESCUED` or a cancelled pickup task as meaning the Netbox left CUSTOMER_RECOVERY_PENDING; custody changes only on install completion, rescue or activation, recovery-confirmed or return. Do not rely on the current connection to exclude a Netbox from the recovery sweep. Any change that cancels the pickup on bind must also pause or cancel the recovery window (timestamp and timer), or exclude bound Netboxes from the sweep. Do not claim the bind path lacks a CSP-ownership check; it has one.
- **Related:** ISS-NBREC-01, ISS-NBREC-34; §11.3.
- **Evidence:** Appendix A.2, ISS-NBREC-06.

### ISS-NBREC-07 — Recovered connections stay PENDING_DEACTIVATION, and a later recharge revives them
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** Recovery is triggered by customer-java's `CUSTOMER_DEACTIVATION_REQUEST`, which records reason `USER_DEACTIVATION_REQUEST` and moves the connection to PENDING_DEACTIVATION. Nothing then moves it to DEACTIVATED on a normal recovery. The P77 timer is de-wired (the scheduler no longer arms it, and its endpoint answers 202 and does nothing). `DEACTIVATION_COMPLETE` is accepted only with completion type `TIMEOUT_P77`, and nothing emits it. The P77-expiry rescue gate was deleted, so the connection stays rescue-eligible. CAEO closes only on that final transition, so a later customer recharge makes CAEO emit `CAEO_RESCUE_INTENT`, and Connection Lifecycle moves the connection to ACTIVE (window open) or PAUSED. The admin cancel-deactivation can do the same. On the custody side, after recovery the Netbox is IDLE with its last connection id kept; the rescue lookup matches only CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF, so `CL_CONNECTION_RESCUED` is a custody no-op. A rescue brings the Netbox back to DEPLOYED only if it comes **before** recovery. The connection **is** closed when the recovered Netbox reaches the warehouse: `ASSET_CUSTODY_DEVICE_RETURNED` moves a PENDING_DEACTIVATION connection to DEACTIVATED. If the connection was rescued first, that same return deactivates the now-live connection, because the warehouse return falls back to the last connection id. `DEVICE_CUSTODY_RECONFIRMED` never closes the connection for a Netbox that went through recovery: custody sets `connection_deactivated=true` and clears `current_connection_id` at recovery entry (`ACS/application/impl/InboundEventProcessingServiceImpl.java:72,78`) and again on recovery confirm (:944), so the reconfirm carries a null connection id (`CustodyStateServiceImpl.java:1589,1655`) and Connection Lifecycle's GUARD-CDC-02 null-id branch is a no-op (→ ISS-NBREC-206).
- **Where it bites:** Connection state after recovery; the CAEO record; the recharge and rescue path; the Asset Custody rescue handler; the warehouse return.
- **Impact:** Recovered customers' connections never reach DEACTIVATED until a warehouse return, and the CAEO record stays open. A recharge after recovery revives the connection to ACTIVE or PAUSED with no Netbox bound in custody. When the CSP later returns that Netbox to the warehouse, the revived live connection is force-deactivated (reason `WAREHOUSE_DEVICE_RETURN`). How often recovered connections are recharged is NEEDS-PROD-DATA.
- **Do not compound:** Do not treat PENDING_DEACTIVATION as transient or "about to be DEACTIVATED": after a recovery it is effectively terminal until a warehouse return. Do not design anything that waits for `DEACTIVATION_COMPLETE` or `CL_CONNECTION_DEACTIVATED` to follow a recovery; nothing emits it. Do not assume a rescue re-binds the Netbox: after recovery it is IDLE and the rescue is a custody no-op. Do not use the last connection id on an IDLE Netbox as proof the connection is dead. Any change that finalises recovered connections must also stop CAEO rescue intent and the warehouse-return deactivation from acting on revived connections. Any change to the rescue-eligible reasons or the P77 guard must account for `USER_DEACTIVATION_REQUEST` being the reason every customer-side recovery carries.
- **Related:** ISS-NBREC-81, ISS-NBREC-108; §4.3; Levers "connection finaliser"; §19 Q17.
- **Evidence:** Appendix A.2, ISS-NBREC-07.

### ISS-NBREC-09 — Accept-customer-return pays nothing, closes nothing and misreports its source state
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** The gateway's accept-customer-return calls Asset Custody's deactivate-and-return directly. Asset Custody first moves the Netbox to IDLE; that move exists from CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF and RETRIEVAL_PENDING, but not from DEPLOYED, so the call fails for a DEPLOYED Netbox. A second step moves it IDLE → RETRIEVAL_PENDING with initiator SYSTEM. The audit row and custody-change event say DEPLOYED → IDLE, and the API response says DEPLOYED → RETRIEVAL_PENDING, whatever the real source state. From CUSTOMER_RECOVERY_PENDING it emits no `DEVICE_RECOVERY_CONFIRMED`, so no ₹50. TAS ignores both emitted custody changes, so the pickup task stays active. The recovery timer is not cancelled, but it is harmless because the sweep selects only CUSTOMER_RECOVERY_PENDING. When the Netbox later reaches the warehouse from RETRIEVAL_PENDING, the warehouse return pays only from CUSTOMER_RECOVERY_PENDING, so the ₹50 is never paid; TAS closes the task on RETURNED and echoes a recovery-confirmed event that Asset Custody rejects. From LOST or WRITTEN_OFF it emits neither `DEVICE_CUSTODY_RECONFIRMED` nor a liability reversal, so a PENDING ₹200 or Path A due is not reversed, and it emits no Netbox Risk Exposure increase. Asset Custody does not compare the calling CSP with the Netbox's CSP (ISS-NBREC-21).
- **Where it bites:** The CSP app Accept Return flow and the "I have collected this NetBox" button; Asset Custody deactivate-and-return; Compensation (₹50); the TAS task; Payment Settlement dues.
- **Impact:** A CSP who accepts a customer's return through this flow loses the ₹50, and their pickup task stays open. If the Netbox had been LOST or WRITTEN_OFF, the loss charge still collects. Custody audit, events and API response misreport the source state as DEPLOYED.
- **Do not compound:** Do not treat accept-customer-return as equivalent to a pickup recovery confirmation; it fires none of the recovery chain. Do not read the from-state of the audit row, custody-change event or API response from this endpoint as the real prior state; it is a literal "DEPLOYED". Do not assume this endpoint works on a DEPLOYED Netbox; it fails. Any change that routes recoveries through this endpoint must also emit `DEVICE_RECOVERY_CONFIRMED` and close the TAS task. Any use on a LOST or WRITTEN_OFF Netbox must also emit the liability reversal and the exposure increase, as the restore and self-revert paths do.
- **Related:** ISS-NBREC-21, ISS-NBREC-44, ISS-NBREC-126, ISS-NBREC-133; §10; §5.6.
- **Evidence:** Appendix A.2, ISS-NBREC-09.

### ISS-NBREC-10 — A CSP loss declaration from recovery is priced as Path A and leaves the task open
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** A CSP can declare a loss (report-condition LOST) on a Netbox in CUSTOMER_RECOVERY_PENDING. The CSP app offers no button for this state, but the gateway rejects only an already-LOST Netbox, and the CUSTOMER_RECOVERY_PENDING → LOST edge exists, so a direct API call works. Asset Custody always records `lost_reason=CSP_CUSTODY_LOST`. Compensation prices any LOST whose reason is not `NOT_RECOVERED_FROM_CUSTOMER` under Path A (age band with a floor, category `CUSTODY_LOSS`), and Payment Settlement collects it from wallet, then future payouts, then the deposit, instead of the ₹200 from the CSP Security Deposit. TAS fails a task only on `NOT_RECOVERED_FROM_CUSTOMER`, so the pickup task stays active. The 30-day schedule is not cancelled but no longer affects the Netbox. Asset Custody does not check that the caller is the custodian: audit, events (and so the liability's CSP) and the exposure change all use the caller's CSP id. The gateway's pre-read returns the Netbox to its current holder or to any past holder, so a past holder could declare loss and be charged.
- **Where it bites:** The gateway report-condition endpoint; Asset Custody loss declaration; Compensation pricing; Payment Settlement reconciliation; the TAS task.
- **Impact:** The CSP is charged the age-band replacement value, at least the floor, from wallet and payouts instead of the flat ₹200 from the CSP Security Deposit. The task stays open. The charge can land on a CSP who is not the current custodian.
- **Do not compound:** Do not use `lost_reason` to infer whether a Netbox was in customer recovery when it went LOST; `CSP_CUSTODY_LOST` is written even from CUSTOMER_RECOVERY_PENDING. Do not rely on hiding the button as a guard; the gateway and Asset Custody accept the call. Any change to loss pricing must branch on the source state, not only on `lost_reason`. Any new LOST entry from CUSTOMER_RECOVERY_PENDING must also end the TAS task. Do not use the caller's CSP id as the liable CSP without checking it against the custody record.
- **Related:** ISS-NBREC-14, ISS-NBREC-38, ISS-NBREC-191; §9.3; §19 Q26.
- **Evidence:** Appendix A.2, ISS-NBREC-10.

### ISS-NBREC-11 — Blocked-pickup confirm can charge ₹200 twice and arms no 30-day timer
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** Blocked-pickup confirm moves a LOST or WRITTEN_OFF Netbox to CUSTOMER_RECOVERY_PENDING (saving only the net state), sets a fresh recovery-pending timestamp, clears `lost_reason` and stamps the ₹200 display again. It emits a custody change (LOST/WRITTEN_OFF → DEPLOYED) and `DEVICE_ENTERED_CUSTOMER_RECOVERY`, which re-raises the TAS task. The only timer it schedules is the Blocked-pickup result window, not the 30-day recovery timer. The sweep is global, so this Netbox goes LOST only when another Netbox's timer or the backfill endpoint triggers a sweep; no recurring schedule exists in code. It emits no liability reversal and no `DEVICE_CUSTODY_RECONFIRMED`, and Payment Settlement ignores custody changes, so the earlier ₹200 due is not reversed (the restore and self-revert paths do request reversal). It emits no Netbox Risk Exposure increase. If the re-raised pickup ends LOST with `NOT_RECOVERED_FROM_CUSTOMER`, Compensation dedupes only per Netbox and event, Payment Settlement only per source event, and its episode guard blocks only DAMAGE against loss, so a second `CUSTOMER_NONRECOVERY` due is created for the same Netbox.
- **Where it bites:** Wiom Ops Blocked-pickup confirm; the re-raised TAS task; the Asset Custody sweep; Compensation and Payment Settlement loss dues; CSP Netbox Risk Exposure.
- **Impact:** The CSP can pay ₹200 twice for one Netbox, and the first charge is never reversed even though the Netbox was reclassified as recoverable. No exposure-change event is emitted, so Payment Settlement's Netbox Risk Exposure projection lags until the CSP's next exposure event; ordering and the deposit card read the live count and are unaffected (§10). The 30-day consequence can fire late or never.
- **Do not compound:** Do not assume every CUSTOMER_RECOVERY_PENDING Netbox has its own 30-day timer; Blocked-pickup re-entries do not. Do not assume loss dues are unique per Netbox or episode; nothing dedupes `CUSTOMER_NONRECOVERY` per Netbox. Any path that moves a Netbox out of LOST or WRITTEN_OFF must emit the liability reversal (LOST) and the exposure-change event, as the restore path does. Any path into CUSTOMER_RECOVERY_PENDING must schedule the recovery timer. Read Netbox Risk Exposure from Asset Custody's live count, not from exposure-change deltas or Payment Settlement's projection.
- **Related:** ISS-NBREC-49, ISS-NBREC-112, ISS-NBREC-34; §11.4; §19 Q25.
- **Evidence:** Appendix A.2, ISS-NBREC-11.

### ISS-NBREC-12 — A warehouse return reverses no earlier loss charge
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** Asset Custody's warehouse confirm-return (inventory → bridge → confirm-return) accepts a return from any custody state except RETURNED and moves the Netbox to RETURNED. That "Accept-All" behaviour is deliberate and not itself the defect. The defect: the return reverses no earlier loss charge. It emits a custody change to RETURNED, an exposure decrease, `ASSET_CUSTODY_DEVICE_RETURNED`, `DEVICE_RECOVERY_CONFIRMED` (from CUSTOMER_RECOVERY_PENDING only) and the episode close, but no liability reversal and no `DEVICE_CUSTODY_RECONFIRMED`. Payment Settlement makes no ledger change on a custody change to RETURNED. So a PENDING ₹200 (`CUSTOMER_NONRECOVERY`) or Path A (`CUSTODY_LOSS`) due on a LOST Netbox still collects on its cadence date after the Netbox is physically back. A WRITTEN_OFF reversal is explicitly unimplemented (a code comment calls it an open question). Whether a 3PL- or RA-returned Netbox should keep the CSP's charge is a policy question code does not settle. The episode close records a liability disposition but moves no money.
- **Where it bites:** Warehouse return (inventory-service Pyrops RETURNED → bridge → Asset Custody); Payment Settlement loss dues.
- **Impact:** A CSP charged ₹200 or the age-band amount for a Netbox later returned to the warehouse keeps paying it. This is wrong at least when the CSP itself returns the Netbox.
- **Do not compound:** Do not treat a RETURNED custody state as meaning the CSP's loss charge was cleared; nothing reverses it. Do not "fix" this by rejecting returns from LOST or WRITTEN_OFF: Accept-All is intended, and the warehouse physically accepts every Netbox. Any fix belongs in the reversal: the warehouse return must emit a liability reversal (or equivalent) for LOST and decide WRITTEN_OFF and 3PL policy explicitly. Do not read the episode's liability disposition as a settlement action.
- **Related:** ISS-NBREC-13, ISS-NBREC-123; §9.2; §10.
- **Evidence:** Appendix A.2, ISS-NBREC-12.

### ISS-NBREC-13 — A 3PL warehouse return of a recovering Netbox pays the CSP ₹50
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** The warehouse confirm-return ends with `DEVICE_RECOVERY_CONFIRMED` (method `RETURNED_TO_WAREHOUSE`) whenever the Netbox was in CUSTOMER_RECOVERY_PENDING. It checks only the source state, never who returned it. Custody works out the returner (CSP or 3PL) and, for a 3PL return from CUSTOMER_RECOVERY_PENDING, flags the return `THREEPL_ANOMALY` ("not a recovery") and closes the episode with liability disposition LOST, yet it still emits the recovery event. Compensation treats `RETURNED_TO_WAREHOUSE` as payout-eligible. If confirmation falls within 30 days (code default) of entering recovery, it credits the payout (`RECOVERY_PAYOUT_AMOUNT_PAISE`; local 5000 = ₹50; prod set by environment) to the owning CSP and emits `COMP_RECOVERY_PAYOUT_ISSUED` with credit type `RECOVERY_RETURN`. TAS closes the task COMPLETED. SPEC-ONLY: the Compensation OS pays only `CSP_PICKUP` and `CUSTOMER_RETURN`. The code contradicts itself: the episode records LOST for the CSP while the CSP is paid for a recovery.
- **Where it bites:** Warehouse confirm-return of a CUSTOMER_RECOVERY_PENDING Netbox; custody recovery method `RETURNED_TO_WAREHOUSE`; anomaly flag `THREEPL_ANOMALY`; episode disposition LOST; Compensation payout credit; Payment Settlement wallet credit; TAS task COMPLETED.
- **Impact:** Wiom pays the CSP ₹50 (or the configured amount) for a recovery a 3PL did. The CSP's Netbox history shows LOST while the wallet shows a recovery reward. Earnings and dbt metrics count it as a CSP recovery, overstating CSP recovery performance.
- **Do not compound:** Do not use `RETURNED_TO_WAREHOUSE`, `RECOVERY_RETURN` credits or `COMP_RECOVERY_PAYOUT_ISSUED` as evidence that the CSP recovered the Netbox; for 3PL returns they are false positives. Any change to payout eligibility must gate on the returner (or the episode's liability disposition), not on the recovery method alone, and must change custody's emission and Compensation's method eligibility together. Do not add new recovery methods to the paid list without deciding the 3PL case. Do not read the `RECOVERY_RETURN` credit type as "customer returned"; warehouse returns share it.
- **Related:** ISS-NBREC-116, ISS-NBREC-126; §9.1; §10 (a missing or unknown return type is treated as CSP, so a returner gate admits returns with no returner data); §19 Q23.
- **Evidence:** Appendix A.2, ISS-NBREC-13.

### ISS-NBREC-14 — Path A loss is free for an unknown Netbox type and prices undated Netboxes at band 1
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** Path A (any custody change to LOST whose reason is not `NOT_RECOVERED_FROM_CUSTOMER`, for example `CSP_CUSTODY_LOST` or a retrieval timeout) first checks the Netbox type. If the type is null, or is not one of the configured full-cost keys (only ONT and ROUTER), Compensation logs a warning, marks the event processed and returns. No `COMP_DEVICE_LOSS_LIABILITY` is emitted, no due is ever created, and there is no retry or review queue, so the loss is permanently free. The custody record's Netbox type is nullable until a backfill completes; the Wiom Ops mark-lost quote rejects a null type up front, but the automatic LOST paths do not. Separately, a null or future commissioning date resolves to age 0, which is band 1. Band rates are environment-only; the local profile sets 100/80/60/20, so band 1 is the highest there. The event records the age as null, but the amount is still band 1. Path B (`NOT_RECOVERED_FROM_CUSTOMER`) is unaffected.
- **Where it bites:** Compensation's Path A pricing; loss-liability emission; due creation in Payment Settlement; CSP wallet and `LOSS_EXCESS` collection; "how much was deducted" displays.
- **Impact:** Wiom loses the Netbox's residual value whenever a lost Netbox has no or an unknown type. CSPs whose Netbox has no commissioning date, or a bad future one, are charged the band-1 rate even for an old Netbox; if prod band 1 is the highest rate they are overcharged, with no age shown to dispute.
- **Do not compound:** Do not assume every LOST Netbox produces a loss due; a missing due is not proof the CSP owes nothing or was refunded. Do not build reversal or refund flows that assume a due exists for every LOST episode (ISS-NBREC-16 depends on this gap). Do not present age-based charges as derived from the real age when the recorded age is null. Any change to pricing must change the shared pricing step used by both the quote endpoint and the event handler, and keep their unknown-type behaviour in step (the quote throws, the handler silently drops). Do not add new Netbox types in custody without adding a full cost in Compensation config.
- **Related:** ISS-NBREC-16, ISS-NBREC-121; §9.3; §19 Q40.
- **Evidence:** Appendix A.2, ISS-NBREC-14.

### ISS-NBREC-15 — The scan route and the rescue route refund the same Path A charge differently
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S1 | CONFIRMED-IN-CODE |

- **What happens:** A CSP custody scan of a LOST Netbox emits only a custody change, an exposure change and `DEVICE_CUSTODY_RECONFIRMED`, not a liability-reversal request. Payment Settlement's reconfirm handler routes the refund by settlement source; SD-sourced dues go back to the CSP Security Deposit, so the earlier claim that SD money is refunded to the wallet is rejected for the pinned code. What remains is WALLET and LOSS_EXCESS dues. On the scan route, a SETTLED due is refunded in full to the wallet as a settlement correction through the normal credit path, which first sweeps carry-fee overflow and then runs the general liability auto-adjust. On the reversal-request route (rescue, reinstall, verified custody scan) a WALLET due is refunded as `LOSS_LIABILITY_REVERSAL_CREDIT` with auto-discharge skipped, and a LOSS_EXCESS due discharges the outstanding amount and refunds only the cash collected. So the same Path A charge leaves different spendable wallet money depending on how the Netbox came back, and the scan route creates no reversal credit row. The Path A push chooses wallet or SD copy from `lost_reason`, not from the settlement source; that is consistent today. "Credited at cycle close" appears only in a code comment; the real push text is in CleverTap (UNKNOWN), while the credit itself is immediate.
- **Where it bites:** CSP custody scan of a LOST Netbox → Payment Settlement reconfirm handler; due status REVERSED; wallet settlement-correction entries; carry-fee overflow and liabilities swept by the refund; the refund push.
- **Impact:** A CSP who finds a lost Netbox by scanning gets less spendable wallet money than one whose Netbox comes back by rescue or reinstall. Finance sees two ledger entry types for the same economic event, and the scan route leaves no reversal credit row to audit.
- **Do not compound:** Do not treat "loss reversed" as one mechanism: two refund paths exist with different sweep behaviour, and a design must name which one it uses. Any change to loss-reversal money movement must change both the reconfirm handler and the reversal-request handler. Do not route notification copy on `lost_reason` if a due can ever settle from a pocket other than the one its loss path implies; route on settlement source. Do not rely on older text saying SD dues refund to the wallet; that is fixed in the pinned code.
- **Related:** ISS-NBREC-16, ISS-NBREC-87; §9.2.
- **Evidence:** Appendix A.2, ISS-NBREC-15.

### ISS-NBREC-16 — The custody-scan refund picks the wrong due and can refund twice
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S1 | CONFIRMED-IN-CODE |

- **What happens:** The `DEVICE_CUSTODY_RECONFIRMED` handler and the synchronous collection-status read both select the newest PENDING or SETTLED due by Netbox id only. The collection-status read accepts a CSP id but ignores it. There is no CSP filter, no loss-category filter (so DAMAGE dues match) and no filter excluding reversal credit rows; the reversal-request route's equivalent lookup has all three and documents this exact bug. A reversal credit row is written SETTLED, with recovered amount equal to its amount, a fresh creation time and the original settlement source. Scenario: a ₹200 due is reversed by a rescue or reinstall, creating a SETTLED credit row. The Netbox later goes LOST and no newer due exists (for example Compensation dropped the pricing for an unknown type, ISS-NBREC-14, or the CSP scans before the new due is created). The CSP scans. Collection-status picks the credit row and says SETTLED, so Asset Custody tells the CSP a credit is scheduled. The handler picks the same row and refunds the full amount again, to the CSP Security Deposit under a new idempotency key, or to the wallet with no idempotency against the earlier refund, then marks the credit row REVERSED. Only the newest due is ever reversed; older ones stay. Because the CSP is not filtered, after a re-dispatch another CSP's due for the same Netbox can be selected and refunded to that CSP.
- **Where it bites:** Payment Settlement due selection for custody-scan reversals and the collection-status endpoint read by Asset Custody; deposit-ledger refunds; wallet settlement corrections; credit-row status; the CSP-facing reversal info and push.
- **Impact:** Duplicate refunds of a loss charge to the CSP Security Deposit or the wallet. A DAMAGE charge can be reversed by an unrelated LOST scan. Older loss dues are never reversed. The CSP is told a credit is scheduled based on the wrong row, and a refund can land on a different CSP after re-dispatch.
- **Do not compound:** Do not reuse the Netbox-only due lookup, or the collection-status endpoint, as "the CSP's loss due for this Netbox". Any new reversal or refund flow must filter by CSP (or episode), by loss category (`CUSTODY_LOSS`, `CUSTOMER_NONRECOVERY`) and exclude reversal credit rows, as the reversal-request lookup does. Do not treat a SETTLED due as a debit without checking whether it is a reversal credit; credit rows are SETTLED too. Do not use the "REVERSAL:<due id>" key as an idempotency key across reversal paths; it keys on whichever row was picked. A fix to the handler must also fix the collection-status read, or the CSP-facing message and the money will disagree.
- **Related:** ISS-NBREC-14, ISS-NBREC-15, ISS-NBREC-17, ISS-NBREC-87.
- **Evidence:** Appendix A.2, ISS-NBREC-16.

### ISS-NBREC-18 — Any CSP can act on another CSP's pickup, and confirm recoveries with no proof
| Type | Severity | Status |
|---|---|---|
| TRUST | S1 | CONFIRMED-IN-CODE |

- **What happens:** The gateway serves NBREC commands on a short path (`/nbrec/candidates/...`) and a long path (`/api/netbox-recovery/csp/{cspId}/candidates/...`). On the long path it uses the CSP id in the URL whenever one is present and reads the token only when it is absent, although its own documentation says the CSP id always comes from the token. These handlers sit outside the gateway's declarative-route filter, and the token filter only checks that a bearer token parses. TAS takes the CSP id from the path and compares it with the task's CSP; it reads no token, and its permission check does nothing (ISS-NBREC-19). So any holder of a valid CSP token who knows another CSP's id and a task id can acknowledge, submit proof, assign, report unable or confirm recovery on that CSP's pickup. Report-unable sends the Netbox to LOST and charges the victim CSP ₹200 from the CSP Security Deposit. Recovery-confirmed needs no proof (optional body, optional proof reference) and is accepted from every active state; it marks the task COMPLETED with `CSP_PICKUP`, moves the Netbox to IDLE and pays ₹50 to the task's owning CSP. The same no-proof path lets a CSP close its own pickups and earn ₹50 without returning the Netbox.
- **Where it bites:** CSP app and Technician's app NBREC commands through csp-gateway → TAS → Asset Custody → Compensation and Payment Settlement. Records: task state, custody (LOST or IDLE), the ₹200 due, the ₹50 credit.
- **Impact:** One CSP can cause a ₹200 deduction and a LOST Netbox on another CSP, or close another CSP's pickup as recovered when nothing was returned. Any CSP can self-confirm recoveries with no proof and collect ₹50 each; the Netboxes then show as IDLE CSP stock although they are still at the customer.
- **Do not compound:** Do not treat the CSP id in any NBREC long path, or the CSP id TAS compares against, as authenticated identity; it is caller-supplied. Do not rely on the named permission checks or Permit.io for tenant isolation in the CSP platform; the check is disabled and tokens are not verified inside services. Do not use task COMPLETED, method `CSP_PICKUP`, verification APPROVED or a payout credit as proof that a Netbox was physically recovered. Any new CSP command endpoint must take the CSP id from the verified token at the gateway and drop the path variant, and a fix must cover every NBREC command handler in the gateway. Do not make proof optional on any new money-bearing command.
- **Related:** ISS-NBREC-19, ISS-NBREC-41, ISS-NBREC-42, ISS-NBREC-63; §11.5; §19 Q35.
- **Evidence:** Appendix A.2, ISS-NBREC-18.

### ISS-NBREC-19 — The named permission checks on TAS and Asset Custody enforce nothing
| Type | Severity | Status |
|---|---|---|
| TRUST | S1 | CONFIRMED-IN-CODE |

- **What happens:** In the shared authorisation library both TAS and Asset Custody use (version 1.0.1), the Permit.io client and the whole permission check are commented out. The check only requires an `Authorization` header starting with "Bearer ", with at least two dot-separated parts whose second part decodes to JSON; it verifies no signature, reads no claim and always proceeds. Both services' security chains permit every request, with no token decoder. So any caller that can reach TAS or Asset Custody directly with a hand-made unsigned token can call every NBREC command (`ACKNOWLEDGE_PICKUP`, `SUBMIT_PROOF`, `REPORT_UNABLE`, `DEVICE_RECOVERY_CONFIRMED`, `ASSIGN_TASK`) and every Asset Custody event receiver, including recovery-confirmed, internal-recovery and task-cancelled. csp-gateway does verify token signatures, so traffic through the gateway carries a real token; the hole is any caller that bypasses the gateway. Whether TAS and Asset Custody are reachable that way is UNKNOWN.
- **Where it bites:** Every TAS NBREC command and every Asset Custody inbound event endpoint; §11.5; §2 Admin.
- **Impact:** Any network-adjacent caller with a fake token can confirm recoveries (which pay the CSP through Compensation), report a CSP unable (LOST and a charge), reassign tasks or inject custody events. Nothing in the services records who the caller really was.
- **Do not compound:** Do not cite the named permission checks, Permit.io or the `NBREC_COMMAND` resource as access control in any design; treat them as labels. Do not move an action behind an existing TAS or Asset Custody endpoint to make it admin-only or CSP-only. Do not use token claims read inside TAS or Asset Custody as proof of who the caller is; they are unverified. Real enforcement exists only at the csp-gateway edge, so any new capability must be reached through the gateway and check ownership or role there. Any change that relies on authorisation must re-enable the check and add signature verification, and must not assume that is already done.
- **Related:** ISS-NBREC-18, ISS-NBREC-20, ISS-NBREC-59, ISS-NBREC-63; §19 Q35, Q39.
- **Evidence:** Appendix A.2, ISS-NBREC-19.

### ISS-NBREC-20 — The recovery-confirmation endpoints trust the caller's CSP and method
| Type | Severity | Status |
|---|---|---|
| TRUST | S1 | CONFIRMED-IN-CODE |

- **What happens:** Two Asset Custody endpoints call the same recovery handler: `POST /recovery-confirmed` (TAS-facing) and `POST /internal-recovery`. The Netbox id, CSP id and recovery method all come from the request body, and the body's required-field annotations never run. The handler checks only that an active custody record exists and is in CUSTOMER_RECOVERY_PENDING. It never compares the caller's CSP with the Netbox's CSP, and it writes the audit row and publishes the custody change and `DEVICE_RECOVERY_CONFIRMED` with the caller's CSP id. The method is parsed by name and not restricted per endpoint: the "internal team only" rule for internal-recovery and the "pickup or customer return" rule for recovery-confirmed exist only as comments, so internal-recovery accepts `CSP_PICKUP`, `CUSTOMER_RETURN` or `RETURNED_TO_WAREHOUSE`. Compensation credits the ₹50 to whichever CSP the caller named, if the method qualifies and the SLA holds. An unknown method returns a 500 (and rolls the change back). A blank CSP id is not rejected and flows into the audit row and events. Only Netboxes in CUSTOMER_RECOVERY_PENDING can be affected.
- **Where it bites:** §9.1; §11.5; Asset Custody recovery-confirmed and internal-recovery; the Compensation payout.
- **Impact:** The recovery payout can be credited to a CSP that never held the Netbox, or to a blank CSP id. An internal-team recovery can be relabelled as a paid `CSP_PICKUP` or `CUSTOMER_RETURN`. Combined with ISS-NBREC-19, nothing checks who the caller is. A malformed method returns 500 rather than 400, which callers may retry.
- **Do not compound:** Do not treat the CSP id on `DEVICE_RECOVERY_CONFIRMED` (or on the custody change it accompanies) as the verified custodian; join to the custody record instead. Do not assume internal-recovery can only produce internal-team outcomes, or that it never pays. Do not rely on the request's required-field annotations. Any new caller of the recovery handler, or any new paid recovery method, must add (a) a check that the CSP id equals the custody record's CSP and (b) a per-endpoint list of allowed methods. Any change to payout eligibility must assume the CSP id it receives may be wrong.
- **Related:** ISS-NBREC-19, ISS-NBREC-128, ISS-NBREC-163; §19 Q39.
- **Evidence:** Appendix A.2, ISS-NBREC-20.

### ISS-NBREC-21 — Accept-customer-return has no ownership check and leaves loss residue
| Type | Severity | Status |
|---|---|---|
| TRUST | S1 | CONFIRMED-IN-CODE |

- **What happens:** The gateway's accept-customer-return takes the CSP id from the verified token and passes it straight to Asset Custody, with no pre-check. Its sibling actions (initiate-return, report-condition) first read the Netbox's state for that CSP. That read fails only for a CSP that never held the Netbox; it serves a past holder its own old tenure, so it is not an ownership check (→ ISS-NBREC-191). Asset Custody loads the Netbox by id with no CSP filter and never compares the CSP. It runs X → IDLE → RETRIEVAL_PENDING (initiator SYSTEM, not cancellable); this fails for DEPLOYED and succeeds from CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF and RETRIEVAL_PENDING. The first custody change and its audit row hard-code DEPLOYED → IDLE with trigger `CSP_CUSTOMER_RETURN_ACCEPTED`, and the API response hard-codes "DEPLOYED" as the previous state. Audit rows and events carry the caller's CSP id, while the custody record keeps the original holder. For LOST and WRITTEN_OFF the path does not clear `lost_reason` or the pre-loss status, does not zero the recorded liability, and publishes no liability reversal; the confirm-custody exit from LOST does all of those. For CUSTOMER_RECOVERY_PENDING it publishes no `DEVICE_RECOVERY_CONFIRMED` and does not cancel the recovery timer (effect UNKNOWN).
- **Where it bites:** §5.6; §11.5; the gateway accept-customer-return; Asset Custody deactivate-and-return; NBREC recovery and loss states.
- **Impact:** Any authenticated CSP that knows a Netbox id can pull another CSP's LOST, WRITTEN_OFF or recovering Netbox into a non-cancellable RETRIEVAL_PENDING. Events then attribute the action to the wrong CSP, and the original holder's loss charge is neither reversed nor reconciled. Consumers and dashboards see a DEPLOYED → IDLE move that never happened.
- **Do not compound:** Do not use accept-customer-return as the way to leave LOST, WRITTEN_OFF or CUSTOMER_RECOVERY_PENDING, or as the "customer brought the Netbox back" signal for task closure, liability reversal or payouts; use the confirm-custody or recovery-confirmed paths. Do not trust the from-state on the `CSP_CUSTOMER_RETURN_ACCEPTED` custody change or the previous state in its response. Do not take the CSP id on those events as the custodian. Any new gateway Netbox action must compare the token's CSP id with the custody record's current `csp_id`. The existing initiate-return and report-condition pre-read is weaker and must not be copied as an ownership check: it admits past holders (ISS-NBREC-10, ISS-NBREC-61, ISS-NBREC-191). Any Asset Custody change must also make that comparison itself.
- **Related:** ISS-NBREC-09, ISS-NBREC-61, ISS-NBREC-133, ISS-NBREC-191.
- **Evidence:** Appendix A.2, ISS-NBREC-21.

### ISS-NBREC-22 — The masked-calling fallback hands any CSP a customer's real number
| Type | Severity | Status |
|---|---|---|
| TRUST | S1 | CONFIRMED-IN-CODE |

- **What happens:** When the IVR kill switch is off or the CSP has no IVR PIN, the CSP app calls `POST /ivr-calling/csp/{cspId}/customer-mobile` with a connection id and dials the returned number directly. The gateway resolves connection → customer → mobile and returns the raw number. The token signature is verified, so the caller must hold a real CSP token, but nothing compares the CSP id in the path with the token, checks that the connection belongs to or is assigned to that CSP, or checks that the connection's state justifies contact. Any authenticated CSP can enumerate connection ids and read customers' real numbers. Whether the lookup still resolves for churned connections is UNKNOWN. Side finding: in the app's call handler, task family "NBREC" has no calling context and returns without calling; `NETBOX_PICKUP` and `NETBOX_RETURN` map to pickup calling. Whether NBREC tasks on Home carry "NBREC" or `NETBOX_PICKUP` is UNKNOWN.
- **Where it bites:** §5.2 contact; §19 Q37; the gateway customer-mobile endpoint.
- **Impact:** Customers' raw numbers are exposed to any CSP account, including for customers it does not serve. This defeats masked calling and is a privacy and data-protection exposure. When the kill switch is off, every CSP call goes through this path.
- **Do not compound:** Do not describe customer contact in this workflow as masked or privacy-preserving; the fallback returns the raw number, and the masked-call endpoint itself returns it for CSPs outside the IVR cohort or without SIM inventory (ISS-NBREC-175). Do not widen use of the customer-mobile endpoint (to other task families or churned customers), or treat "IVR disabled" as a safe default. Do not rely on the CSP id in the path as an identity or scope check. Any new contact surface must check at the gateway that the token's CSP owns or is assigned the connection or task. Do not assume NBREC tasks on Home can trigger a call at all.
- **Related:** ISS-NBREC-175, ISS-NBREC-179; §5.2; §19 Q37.
- **Evidence:** Appendix A.2, ISS-NBREC-22.

### ISS-NBREC-23 — The ₹500 payout cap blocks larger customer refunds, permanently
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | NEEDS-PROD-DATA |

- **What happens:** payments-service hard-codes the maximum payout at ₹500 as a constant, not configuration. It rejects amounts ≤ 0 and amounts > ₹500 with a 400. The customer profile service sends the whole refund (deposit − late fee − pickup charge) as a single payout with no split, and its client throws on any non-2xx response, so the attempt fails, and the same amount is refused on every retry. Refunds of zero or less after charges are refused too. Whether real refunds exceed ₹500 depends on deposit amounts held in customer data and the external config, not in these repos.
- **Where it bites:** §1; §9.4; §19 Q29; payments-service payout validation, called from the customer profile service.
- **Impact:** Any customer whose net refund is above ₹500, or at or below ₹0, can never be paid through this path. Because of ISS-NBREC-24, the failure is not even recorded, and the customer has already received refund-status messages.
- **Do not compound:** Do not design refunds, partial refunds or late-fee waivers that produce a single payout above ₹500 without also changing the cap or adding split payouts. Do not assume a failed payout will be retried with a different amount. Do not treat a ₹0 net refund as a payout to send; it is rejected. Any change to deposit amounts or charges must check the resulting refund against (0, 500].
- **Related:** ISS-NBREC-24, ISS-NBREC-141; Levers "Customer SD".
- **Evidence:** Appendix A.2, ISS-NBREC-23.

### ISS-NBREC-24 — A failed payout request leaves no FAILED record, and the add-UPI path loses the UPI ID
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** The router-recovery-resolved step runs in one database transaction. It saves PROCESSING, then calls payments-service. If that call throws (any non-2xx, including the 400 from the ₹500 cap, or a network error), it sets FAILED and a failure reason, saves, and then throws, so the whole transaction rolls back under default rules: neither PROCESSING nor FAILED nor the reason is kept, and the order stays in its earlier state. On the add-UPI-later path (a ROUTER_PICKED_BUT_NO_UPI order and a request with a UPI ID), the service saves the UPI ID, then triggers `removed_check_deposit_refund_status` (an outbound call made before the payout and not rolled back, which tells the customer the refund amount and UPI ID), then calls the resolve step inside the same transaction and rethrows on failure. The UPI write is rolled back too: the customer has been messaged but the order still shows ROUTER_PICKED_BUT_NO_UPI with no UPI ID. payments-service derives the payout id from the order id and refuses duplicates, so a retry after a timeout should not double-pay.
- **Where it bites:** §7 step 6; §9.4; §19 Q30; the customer SD order lifecycle.
- **Impact:** Failed refunds leave no FAILED record or reason, so nothing in this service can find them to reconcile or retry. On the add-UPI path the customer is told a refund is coming to their UPI ID, but the ID is discarded and the API returns an error, so they must resubmit; with ISS-NBREC-23 it may fail again forever.
- **Do not compound:** Do not rely on order status FAILED or the failure reason to detect or report failed refunds; this path never keeps them. Do not treat `removed_check_deposit_refund_status` or `router_pickup_resolved_upi_missing` messages as evidence of a stored UPI ID or an attempted payout. Any change that adds retry, reconciliation or customer messaging on payout failure must first move the FAILED write out of the rolled-back transaction. Any change that adds side effects before the payout call must assume they are not rolled back while the database writes are.
- **Related:** ISS-NBREC-23, ISS-NBREC-25, ISS-NBREC-66.
- **Evidence:** Appendix A.2, ISS-NBREC-24.

### ISS-NBREC-25 — Re-running the refund knocks paid orders back to PROCESSING and strands failed ones
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** The router-recovery-resolved step has no status guard. It loads any non-CLOSED order (SUCCESSFUL, FAILED, PROCESSING), sets it to PROCESSING and asks payments-service for a payout keyed on the same order id. payments-service derives the payout id from that order id and saves a PENDING transaction **before** calling Razorpay, so even a payout that failed at Razorpay leaves a row. Any second request hits the unique id and is answered 200 success with `idempotentReplay` and the old status, with no new Razorpay call. The customer profile service treats any 2xx as success, so the order stays PROCESSING and `router_pickup_ticket_resolved` is sent again; no webhook arrives to move it on. So (a) a SUCCESSFUL order is knocked back to PROCESSING permanently, and (b) a payout rejected at Razorpay can never be retried, because every retry replays a PENDING row. Nothing reconciles payouts (reconciliation sweeps collections only). The customer cannot recover it either: UPI resubmission and the late-fee waiver refuse FAILED and PROCESSING orders. Re-entry triggers in code: a second legacy `ROUTER_PICKED` close, `POST /RouterPickup/ProcessRouterPicked`, the order-status endpoint, and the UPI-submit path for ROUTER_PICKED_BUT_NO_UPI.
- **Where it bites:** Customer SD order status (SUCCESSFUL/FAILED → PROCESSING); a payments-service row stuck PENDING; the `router_pickup_ticket_resolved` message re-sent; the customer's refund; any status view the Wiom Ops team uses.
- **Impact:** A refund that failed at the payment gateway is never paid and has no system re-drive. A refund already paid shows PROCESSING again, and the customer gets a duplicate "refund on its way" message. Money is not paid twice, because the idempotency key prevents that.
- **Do not compound:** Do not treat order status PROCESSING as proof that a payout is in flight at Razorpay. Do not treat a success response from payout initiation as "money moved now"; check the replay flag and returned status. Do not design a "retry refund" by re-calling the resolve step or payout initiation with the same order id; it only replays. A re-drive needs a new idempotency key or a status-aware path in payments-service. Any new caller of the resolve step must first add a status guard (skip SUCCESSFUL and PROCESSING). Do not assume payments-service reconciliation covers payouts.
- **Related:** ISS-NBREC-24, ISS-NBREC-64, ISS-NBREC-69; §19 Q30.
- **Evidence:** Appendix A.2, ISS-NBREC-25.

### ISS-NBREC-26 — A recharge cancels a refund that is already owed
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** On every successful plan activation (the recharge path), customer-java calls the customer profile service's close-order endpoint as a best-effort step. It sets the customer's non-CLOSED order to CLOSED whatever its status. For a CREATED order (Netbox not yet picked) that is the intended cancel. For ROUTER_PICKED_BUT_NO_UPI, the Netbox has been returned and a refund is owed but waiting on a UPI ID; once closed, the customer can no longer submit a UPI ID, because UPI update and the waiver look only at non-CLOSED orders, so the refund is forfeited. A FAILED order is also closed and disappears from every lookup. A PROCESSING order is closed, but the later payout result overwrites CLOSED with SUCCESSFUL or FAILED (no status filter), so that refund still completes with muddled history.
- **Where it bites:** Customer SD order status (ROUTER_PICKED_BUT_NO_UPI or FAILED → CLOSED); the customer's UPI submission; the customer's refund.
- **Impact:** A customer whose Netbox was collected, but who had not yet given a UPI ID (or whose payout failed), loses the refund if they recharge. Nothing tells them or the Wiom Ops team.
- **Do not compound:** Do not treat order status CLOSED as "refund settled" or "refund not owed"; it can mean a recharge cancelled the order after pickup. Do not add new callers of close-order without a status guard: only CREATED should be closeable on recharge. Any change to the recharge-close rule must also cover PROCESSING, where the payout result overwrites CLOSED. Do not assume the customer can still submit a UPI ID after any recharge.
- **Related:** ISS-NBREC-64, ISS-NBREC-69; Levers "Recharge-closes-order rule"; §19 Q31.
- **Evidence:** Appendix A.2, ISS-NBREC-26.

### ISS-NBREC-27 — The NBREC completion route to the customer refund has no caller
| Type | Severity | Status |
|---|---|---|
| DORMANT | S1 | NEEDS-PROD-DATA |

- **What happens:** customer-java exposes `POST /RouterPickup/ProcessRouterPicked`. Its request (event id, correlation id, customer id, Netbox id) looks like a CSP-platform event bridge. It does the full post-pickup completion: frees the Netbox, revokes the mandate, marks the customer REMOVED, removes LTP, schedules archival and triggers the customer SD refund. No code in any readable repo calls it. es-netbox-recovery-service is TAS's `netbox_recovery` module (readable); it publishes `ES_NBREC_DEVICE_RECOVERY_CONFIRMED` with `customer_id`, but its only routed subscriber is Asset Custody and it has no client for ProcessRouterPicked. A caller could only be an unmapped routing-registry subscriber or an external service (§19 Q6). The only other path that runs the same completion is the legacy record close (ISS-NBREC-28). If a Netbox is recovered only through NBREC and no legacy `ROUTER_PICKUP` record is closed as `ROUTER_PICKED`, the customer is never refunded, marked REMOVED or archived.
- **Where it bites:** customer-java's ProcessRouterPicked endpoint; the customer SD refund trigger; customer WG status REMOVED; customer archival; the Netbox-free flag.
- **Impact:** If no caller exists in production, NBREC-only recoveries leave the customer unrefunded and still active in customer records, and refunds depend entirely on the legacy close.
- **Do not compound:** Do not assume an NBREC recovery confirmation reaches customer-java or triggers the customer refund; no caller exists in readable code. Do not design refund, REMOVED or archival behaviour on top of ProcessRouterPicked until its producer is confirmed in production traffic or logs. Treat the legacy `CUSTOMER_CLOSE_TICKET` path as the only confirmed refund trigger. Any change to the completion steps must be made in both completion routines, which duplicate each other.
- **Related:** ISS-NBREC-28, ISS-NBREC-29; §16.3; §19 Q6.
- **Evidence:** Appendix A.2, ISS-NBREC-27.

### ISS-NBREC-28 — A failed NAS lookup skips the whole picked-up handling, including the refund
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** When a `ROUTER_PICKUP` record is closed as `ROUTER_PICKED`, customer-java first looks up the NAS details remotely and returns at once if the response is null, unsuccessful or empty. That skips everything after it, including the refund trigger, although the refund does not need NAS details (only freeing the Netbox does). If the remote call throws, the consumer logs it and does not retry. The order stays CREATED, and the CREATED branch of UPI submission only stores the UPI ID and never pays out, so the refund is stuck. (The 50-day close is not a refund bug: it closes a stale record on which no Netbox was picked and creates a fresh one. Its only defect is the log label `CUSTOMER_RECOVERED`.)
- **Where it bites:** customer-java's `CUSTOMER_CLOSE_TICKET` consumer; customer SD order left CREATED; Netbox not freed; customer not REMOVED; the refund.
- **Impact:** A customer whose Netbox was physically collected gets no refund, is not marked REMOVED and is not archived whenever the NAS lookup fails, including on transient failures. Nothing retries.
- **Do not compound:** Do not gate the refund or customer-state transitions on the remote NAS lookup; only freeing the Netbox needs it. Do not assume a `ROUTER_PICKED` close always produced a refund; check the order status. Do not read a `CUSTOMER_RECOVERED` log or a `RECOVERED` resolution on a pickup record as "the customer recharged"; the 50-day close writes the same value. Any fix must also cover the duplicate NBREC completion routine.
- **Related:** ISS-NBREC-27, ISS-NBREC-29; §16.3.
- **Evidence:** Appendix A.2, ISS-NBREC-28.

### ISS-NBREC-29 — `CLOSE_ALL_TICKETS` marks pickups "picked" without any refund
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | NEEDS-PROD-DATA |

- **What happens:** The `CLOSE_ALL_TICKETS` queue message makes the legacy ticket service close every OPEN record for a NAS as `ROUTER_PICKED`. That close path never sends `CUSTOMER_CLOSE_TICKET` (only a status update does), so customer-java does nothing: no Netbox free, no REMOVED, no archival, no refund. It saves the change only for `ROUTER_PICKUP` records (or `RECOVERED` resolutions): a pickup record is saved CLOSED/`ROUTER_PICKED` and logged `ROUTER_RECOVERED` with no physical recovery recorded. Other record types are closed only in memory and not saved, yet still get a system comment and, when Kapture is enabled and linked, a Kapture "closed" update, so local and Kapture states disagree. No readable repo sends `CLOSE_ALL_TICKETS`, so the sender is UNKNOWN.
- **Where it bites:** Legacy records (pickup closed `ROUTER_PICKED`; other types unchanged locally); Kapture status; `ROUTER_RECOVERED` logs; the customer SD order left open; customer WG status.
- **Impact:** When it fires, the pickup record says the Netbox was picked but the customer gets no refund and stays active. Non-pickup records show closed in Kapture but open locally. `ROUTER_RECOVERED` logs may overstate recoveries.
- **Do not compound:** Do not treat a pickup record resolved `ROUTER_PICKED` as proof of physical recovery or of a refund. Do not assume the close-all path notifies customer-java; only a status update sends `CUSTOMER_CLOSE_TICKET`. Do not count `ROUTER_RECOVERED` logs as recoveries without cross-checking. Do not assume Kapture status matches the legacy ticket service for records closed this way.
- **Related:** ISS-NBREC-27, ISS-NBREC-28; §16.3; §19 Q9.
- **Evidence:** Appendix A.2, ISS-NBREC-29.

### ISS-NBREC-30 — R15 and R25 silently undo a customer's self-drop choice
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** When the R15 or R25 timeline event fires for a customer who is not PAID, customer-java calls the pickup routine with order creation on, which posts the recovery-initiation request with `selfDrop` hard-coded to false. In the customer profile service an existing non-CLOSED order is changed unless it is SUCCESSFUL. If it has `selfDrop=true`, the request counts as deselecting self-drop: the pickup charge is fetched from the config and added back, the refund falls, and `selfDrop` becomes false. No status beyond SUCCESSFUL is checked, so CREATED, ROUTER_PICKED_BUT_NO_UPI, PROCESSING and FAILED orders can all be repriced, and no message is sent. Two routes reach it: the customer chooses self-drop in the app before R15 fires, or R15 creates the order, the customer switches to self-drop, and R25 fires later.
- **Where it bites:** The order's self-drop flag, pickup charge, total charges and refund amount; the customer's expectation of self-drop (the task stays a CSP pickup).
- **Impact:** A customer who chose to drop the Netbox off themselves silently loses the pickup charge from the refund and is put back on home pickup. On a PROCESSING order the stored amount no longer matches the payout already sent.
- **Do not compound:** Do not treat the order's self-drop flag or refund amount as the customer's last choice or the amount actually paid; system timeline events overwrite them. Do not send `selfDrop` as null to mean "no change": the recovery-initiation request rejects a null `selfDrop` before it reads any order (§3.2), so every R15 order creation would fail, and customer-java swallows that failure, leaving a pickup with no refund order. A "no change" value needs a backend change: make `selfDrop` optional when an order already exists and required only when one is created, or give system callers a separate ensure-order call. Any change to the pricing toggles there must add a status guard (CREATED only) matching the UPI-update path. Do not use the R15/R25 call as an idempotent "ensure order exists".
- **Related:** ISS-NBREC-72, ISS-NBREC-80, ISS-NBREC-142.
- **Evidence:** Appendix A.2, ISS-NBREC-30.

### ISS-NBREC-31 — A customer with no name gets a pickup but no refund order
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** Both endpoints that create a customer SD order (the app's `POST /security-deposit` and the system's `/handle-initiate-router-recovery-event`) reject a blank name before doing anything else. (1) System path (R15, not PAID): customer-java sends an empty string when the name is null; the request is rejected and the failure is logged only as a warning. customer-java still sends the legacy pickup request and the deactivation, so the pickup goes ahead with no order. When the Netbox is picked, customer-java's order-status call finds no order and fails; the error is logged and swallowed, so no refund and no "UPI missing" prompt ever happen. (2) App path: the app sends the session's user name or an empty string. A blank name gets an error, and the app shows "This UPI ID is invalid" although the UPI ID passed verification; every retry fails the same way. How many customers lack a name is a prod-data question; the mechanism is in code. Related finding: when validation passes on the R15 path, the pickup and deactivation are sent twice (ISS-NBREC-82).
- **Where it bites:** The customer app UPI screen; the R15 path in customer-java; the customer SD order (no row); the picked-up handling, whose refund trigger fails silently.
- **Impact:** The customer's deposit is never refunded: no order exists, so no payout, no ROUTER_PICKED_BUT_NO_UPI state and no reminder. Yet the Netbox is still picked up and the connection still deactivated. In the app the customer is told their UPI ID is wrong, so support sees UPI complaints instead of a missing name. The only trace is log lines.
- **Do not compound:** Do not treat a missing order as proof the customer has no deposit or that no pickup happened. Do not use the app's "UPI invalid" state as a signal of a bad UPI ID; it is set for any save failure. Any new caller of the two create endpoints must send a non-blank name, or the name rule must change; any change to that rule must be checked against customer-java and the customer app. Do not design a refund step that hangs off the order-status call without first ensuring an order exists. Do not add a third order trigger while R15 already double-sends.
- **Related:** ISS-NBREC-32, ISS-NBREC-33, ISS-NBREC-82.
- **Evidence:** Appendix A.2, ISS-NBREC-31.

### ISS-NBREC-32 — The pickup is sent before the order is built, so an order failure leaves a pickup with no refund
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S1 | CONFIRMED-IN-CODE |

- **What happens:** When no open order exists, the customer profile service first calls customer-java's T-D endpoint, which sends the legacy pickup request and the deactivation (and swallows its own failure). Only then does it fetch the deposit and build the order. These later steps can fail after the pickup and deactivation have gone out: (a) the deposit lookup returns non-2xx or no data; (b) the CSP id is missing and the customer metrics lookup returns nothing, causing a null-pointer failure; (c) the CSP lookup returns non-2xx. A database transaction cannot undo the outbound calls, and no order row is saved, so the later order-status call fails silently and no refund is ever started. (A null deposit amount cannot occur on this path; customer-java always returns a number, 0 when absent.)
- **Where it bites:** The customer profile service's recovery initiation, reached from the app's submit (when no order exists) and from R15; the legacy record; Connection Lifecycle PENDING_DEACTIVATION; the order table (no row).
- **Impact:** The Netbox is scheduled for pickup and the connection deactivated, but no order exists, so the deposit is never refunded. On the app path the error shows as "UPI invalid" (ISS-NBREC-31). Each retry re-sends the pickup and the deactivation before failing again. The R15 path swallows the failure.
- **Do not compound:** Do not assume a pickup record or a PENDING_DEACTIVATION connection implies an order exists; the order is created after those side effects and can fail independently. Do not rely on the database transaction to make pickup and order atomic. Any change that adds retries or new entry points to recovery initiation must account for each call re-sending the pickup and the deactivation when no order exists. Do not depend on the customer-metrics fallback for the CSP lookup. Do not cite a null deposit amount as a failure mode.
- **Related:** ISS-NBREC-31, ISS-NBREC-67.
- **Evidence:** Appendix A.2, ISS-NBREC-32.

### ISS-NBREC-33 — Hub customer exit archives a customer who still holds the Netbox
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** The Hub "Raise Exit Request" screen tells the operator "Please ensure that the Netbox has been collected…", but nothing checks it. Requesting an exit checks only for an existing exit. Approving it calls archival directly, skipping the `REMOVED` check that scheduled archival applies. Archival renames the customer's mobile, deletes WiFi credentials and bookings, sends `USER_CANCELLATION`, and swallows every error, so the exit is always recorded as an archival success. Approval then marks the Netbox free in the legacy remote system (the lookup still resolves, because archival does not rename the record it reads). `USER_CANCELLATION` does nothing in the CSP platform for three independent reasons: it is posted to a gateway path with no route; it carries a random connection id, so no connection would be found; and Connection Lifecycle's cancellation handler acts only on PENDING_INSTALL or REQUESTED connections. No deactivation, legacy pickup record or order call is made anywhere in the exit path. So Connection Lifecycle stays ACTIVE or PAUSED, Asset Custody keeps the Netbox DEPLOYED, no pickup task is created and the deposit is not refunded, while the legacy system marks the Netbox free.
- **Where it bites:** Wiom Hub customer exit; customer-java exit approval and archival; the legacy remote inventory (marked free); Connection Lifecycle and Asset Custody (unchanged); the customer SD order (none).
- **Impact:** The customer is archived while still holding a Netbox, which the legacy system now lists as free and allocatable. The CSP platform still counts the connection and Netbox as live, with no recovery task or LOST timer. The deposit is never refunded. The two Netbox records disagree with no reconciliation.
- **Do not compound:** Do not treat Hub exit approval as a recovery or deactivation event; it has no Connection Lifecycle, Asset Custody, TAS or order effect. Do not rely on `USER_CANCELLATION` from customer-java to reach Connection Lifecycle. Do not use the legacy "free" flag or archival status as evidence that a Netbox was recovered. Do not reuse archival as a safe building block; it skips the REMOVED check and swallows failures. Any change that makes exit approval drive recovery must add a real deactivation, the pickup and order path, and an actual REMOVED or pickup check behind the Hub copy.
- **Related:** ISS-NBREC-31, ISS-NBREC-32; §16.4.
- **Evidence:** Appendix A.2, ISS-NBREC-33.

### ISS-NBREC-52 — An exiting CSP gets its full deposit back with open ₹200 dues unpaid
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** Once a CSP's wallet enters SETTLING (exit stage S4, first tranche), reconciliation skips that CSP, so no ₹200 due is collected. At exit stage S5, the second tranche refunds the whole current deposit balance. The residual due passed to exit completion is read only from the liability ledger, and PENDING loss dues (`CUSTOMER_NONRECOVERY`) are not on it. So the ₹200 is neither netted from the refunded deposit nor counted as residual. The wallet then closes. The due stays PENDING; later reconciliation runs no longer skip the CSP but find a zero deposit, so the all-or-nothing deduction fails and rolls forward every cadence with no end.
- **Where it bites:** Payment Settlement exit stages S4 and S5; the second-tranche deposit refund; the exit residual and financial status in Exit OS; loss dues for exiting CSPs.
- **Impact:** An exiting CSP with an open Path B charge gets the full CSP Security Deposit back. The ₹200 per unrecovered Netbox is lost to Wiom and never shows as residual. Exit can close as CLEAN, and the re-entry check sees no liability.
- **Do not compound:** Do not assume reconciliation or exit settlement collects open Path B or Path A dues from an exiting CSP. Do not use the liability-ledger total or the exit residual as the complete figure of what a CSP owes; PENDING loss dues are outside it. Any exit-netting change must touch three things: the second-tranche refund amount, the residual calculation, and Exit OS's handling of `EXIT_COMPLETED`, which today ignores the residual (ISS-NBREC-189). Do not "fix" this only by removing the SETTLING skip; the second tranche would still refund the full deposit.
- **Related:** ISS-NBREC-50, ISS-NBREC-36, ISS-NBREC-37, ISS-NBREC-188, ISS-NBREC-189; §19 Q28.
- **Evidence:** Appendix A.2, ISS-NBREC-52.

### ISS-NBREC-69 — Per-customer payout guards are disabled, so one customer can be refunded twice
| Type | Severity | Status |
|---|---|---|
| DORMANT | S1 | NEEDS-PROD-DATA |

- **What happens:** In payments-service payout validation, the per-account checks that refused a payout while another SUCCESS or PENDING payout existed for the same account are commented out. The only duplicate protection left is the unique payout id derived from the order id, so it is per order, not per customer. A second order for the same customer gets a fresh order id and is paid. A second order arises in two ways: (a) close-order closes any non-CLOSED order whatever its status (including PROCESSING mid-payout, or SUCCESSFUL), and customer-java calls it on every plan activation; the next R15/R25 or app return then creates a new order. Nothing found in customer-java resets the customer's deposit amount after a refund, so the new order carries the full deposit again. (b) Duplicate open orders from the race in ISS-NBREC-68. Limits remain: the amount must be above 0 and at most ₹500. Side effect: a FAILED payout cannot be retried for the same order; the retry is answered 200 with the old FAILED status.
- **Where it bites:** payments-service payout validation; the order close and re-create cycle; Razorpay payout to the customer's UPI ID.
- **Impact:** The same customer's deposit can be refunded twice (up to ₹500 each time) if they recharge after a refund order exists and later return the Netbox again, or if duplicate open orders exist. How often needs prod data.
- **Do not compound:** Do not assume payments-service prevents paying the same customer twice; it only prevents paying the same order twice. Any change that creates a new order for a customer, reopens a closed one or retries with a new order id must first check prior SUCCESS or PENDING payouts for that account itself. Do not use CLOSED as a "refund settled" signal. Do not design a "retry failed payout" feature on the same order id; replays return the old FAILED row.
- **Related:** ISS-NBREC-25, ISS-NBREC-26, ISS-NBREC-68.
- **Evidence:** Appendix A.2, ISS-NBREC-69.

### ISS-NBREC-79 — A failed bridge call drops a warehouse return, so a returned Netbox can be marked LOST
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** When inventory publishes `INVENTORY_DEVICE_RETURNED`, csp-bridge-service calls Asset Custody confirm-return once per Netbox. If that call fails for any reason, both the per-Netbox and the outer error handlers only log it, and the consumer never rethrows, so the message is acknowledged. There is no dead-letter queue, no retry and no reconciliation job. Asset Custody then never records the Netbox as RETURNED. If it was in CUSTOMER_RECOVERY_PENDING, its 30-day timer is not cancelled, and when it fires the Netbox goes LOST with an exposure event, although it is in the warehouse. The open carry-fee spell is not closed either. How often the call fails needs production logs.
- **Where it bites:** The warehouse return leg; Asset Custody state (not RETURNED); the recovery timer; carry-fee state; CSP Netbox Risk Exposure and charges.
- **Impact:** A Netbox already in the warehouse can still count against the CSP: it stays non-RETURNED, the recovery timer marks it LOST, and carry fee stays open. Recovery needs a manual confirm-return, which Asset Custody accepts from any state, including LOST.
- **Do not compound:** Do not treat Asset Custody RETURNED, or the absence of LOST, as proof of whether the warehouse received a Netbox; inventory-service is the physical truth and the bridge drops failures silently. Do not design any charge or exposure rule that fires on the recovery timeout without reconciling against inventory returns. Any new bridge consumer must rethrow or route to a dead-letter queue. A retry is safe to add: confirm-return is idempotent per event and Netbox.
- **Related:** ISS-NBREC-78, ISS-NBREC-12.
- **Evidence:** Appendix A.2, ISS-NBREC-79.

### ISS-NBREC-83 — R15 ignores holds and treats lookup errors as non-payment
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | CONFIRMED-IN-CODE |

- **What happens:** R15's only gate is "WG status is not PAID". Before raising the pickup it does not check `holdTill`, an existing open pickup or order, or whether the Netbox is already detached; R25 defers to `holdTill`, R15 does not. `REMOVED` counts as not PAID, and the WG status lookup also returns `REMOVED`, with its policy data emptied, whenever account or plan resolution fails or the calculation throws. So a transient error during R15, for a customer who has since paid, is treated like a lapse: the order, the legacy record and the deactivation all fire. Downstream guards catch some cases (Connection Lifecycle rejects a connection already PENDING_DEACTIVATION or DEACTIVATED; Asset Custody skips a non-DEPLOYED Netbox; the profile service reuses an open order; the legacy ticket service skips if a recent open record exists), but none looks at `holdTill` or tells an error from real non-payment.
- **Where it bites:** The customer-java R15 event (still scheduled from plan end and from R11); the connection state; the CSP pickup task; customers on a payment hold.
- **Impact:** A customer on a hold, whose `holdTill` is in the future and which R25 respects, still gets an R15 pickup and deactivation. A customer whose WG lookup throws at R15 time can have the connection moved to PENDING_DEACTIVATION and a CSP pickup raised while paid up. How often the error path fires needs prod data.
- **Do not compound:** Do not treat a WG status other than PAID (especially `REMOVED`) as evidence the customer has not paid; `REMOVED` is also the error fallback. Do not assume R15 honours `holdTill` because R25 does; any hold or deferral rule must be added to both. Do not reuse `holdTill` for another kind of hold: its only writer is the `CUSTOMER_HOLD_ROUTER` queue handler (producer UNKNOWN), which also issues a festive coupon for the payable amount, so a second meaning would collide with that coupon. Do not rely on R15 for "already has a pickup" protection; the only protections are downstream. Do not remove any of those, and do not add a new R15 side effect that lacks its own guard.
- **Related:** ISS-NBREC-84, ISS-NBREC-81, ISS-NBREC-82; §3.3.
- **Evidence:** Appendix A.2, ISS-NBREC-83.

### ISS-NBREC-140 — The late-fee step-up reads the customer's current config, not the order's
| Type | Severity | Status |
|---|---|---|
| BUG | S1 | NEEDS-PROD-DATA |

- **What happens:** The handler behind every scheduled late-fee event does not use the config id stored on the order. It asks customer-java again and uses the customer's **current** config id; every other recompute uses the order's stored id. customer-java does not always return a stored value: for "migrated" customers on an active PayG plan it resolves the id live from polygon by address, and when the plan is not active PayG it returns null. Polygon versions a config on any amount or tier change (new row, new id, old one deactivated), so the live id changes whenever the config is edited. The current id can therefore (a) point to a different config, so tiers from it are applied to an order whose pickup charge and deposit came from the original, or (b) be null, in which case the step-up returns an error and the late fee silently stops stepping up.
- **Where it bites:** The customer profile service late-fee step-up, called by customer-java's late-fee events; customer-java's deposit lookup; polygon config versioning; §9.4.
- **Impact:** When it fires, the refund carries a late fee from the wrong tier table, or no step-up at all: the customer is over-charged, or Wiom refunds more than policy allows. How often depends on prod data (migrated PayG customers in recovery, config edits while orders are open, whether tiers differ).
- **Do not compound:** Do not treat the customer's current config id as the config of an open order; the order's stored config id is the only pinned reference. Any new late-fee, pickup-charge or refund recompute must read the order's stored id, and a fix to the step-up must change its lookup to match. Do not assume a late-fee event always moves the fee: it changes nothing when the config id resolves to null, a UPI ID is present, the status is not CREATED, or the fee was waived. Do not assume a config id's tiers are frozen: polygon creates a new id on amount changes but edits in place otherwise.
- **Related:** ISS-NBREC-70, ISS-NBREC-139, ISS-NBREC-143.
- **Evidence:** Appendix A.2, ISS-NBREC-140.

### ISS-NBREC-142 — The pickup charge follows the customer's choice, not how the Netbox came back
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S1 | CONFIRMED-IN-CODE |

- **What happens:** The pickup charge on the order depends only on the customer's self-drop flag: added when false, removed when true. The actual recovery method never reaches the refund calculation. TAS's completion carries a recovery method (`CSP_PICKUP`, `CUSTOMER_RETURN`, `INTERNAL_TEAM`, `INTERNAL_TEAM_DIRECT`, `RETURNED_TO_WAREHOUSE`) to customer-java's ProcessRouterPicked, which reads it but passes only the account and Netbox ids on; the order-status call to the customer profile service carries no method. So a customer who chose pickup but whose Netbox came back as `CUSTOMER_RETURN` or `RETURNED_TO_WAREHOUSE` is still charged, and a customer who chose self-drop but whose Netbox was collected by `CSP_PICKUP` or `INTERNAL_TEAM` pays nothing.
- **Where it bites:** customer-java ProcessRouterPicked → the order-status call; the pickup-charge logic in the customer profile service; §9.4.
- **Impact:** When the choice and the real method disagree, the refund is wrong by exactly the pickup charge: the customer is over-charged for a pickup that never happened, or Wiom refunds a pickup it paid a CSP to do. How often needs prod data.
- **Do not compound:** Do not use the order's self-drop flag or pickup charge as evidence of how the Netbox was recovered; they record the customer's stated intent. The real method lives on the TAS task and is dropped at customer-java's boundary. Any change that makes the charge follow the real method must carry the method through customer-java into the customer profile service and map all five methods, including `RETURNED_TO_WAREHOUSE`.
- **Related:** ISS-NBREC-27, ISS-NBREC-30, ISS-NBREC-80; Levers "Passing selfDrop".
- **Evidence:** Appendix A.2, ISS-NBREC-142.

### ISS-NBREC-175 — The "masked" call endpoint can return the customer's real number
| Type | Severity | Status |
|---|---|---|
| TRUST | S1 | CONFIRMED-IN-CODE |

- **What happens:** The gateway's masked-call endpoint (`POST /ivr-calling/csp/{cspId}/calls`) resolves connection → customer → mobile with no ownership check, and forwards the CSP id from the request path to ivr-service as the CSP user id. ivr-service returns the customer's own number as `masked_number` in three cases: (1) that user id has no active SIM inventory; (2) the global flag `wiom.ivr.user-connection.enabled` is off and the CSP is not in the IVR cohort; (3) the SIM list is empty. The path id is chosen by the caller and never compared with the token; the gateway checks only that a Bearer header is present (its edge filter verifies the token's signature). So any authenticated CSP can pass a user id that has no SIM inventory and read any connection's raw number from the "masked" endpoint, as well as from the customer-mobile endpoint (ISS-NBREC-22).
- **Where it bites:** §5.2 Contact; the gateway masked-call endpoint; ivr-service's CSP call initiation.
- **Impact:** Masked calling masks only for CSPs that are enrolled in the cohort (or have the global flag on) and have registered SIMs. For everyone else, and for any caller who supplies an unregistered user id, the customer's raw number is returned. The prod value of `IVR_USER_CONNECTION_ENABLED` is UNKNOWN: it is env-only with no default (§19 Q53).
- **Do not compound:** Do not describe the masked-call path as privacy-preserving or treat `masked_number` as masked. Do not widen it to new task families or to churned customers. Any fix must check at the gateway that the token's CSP owns or is assigned the connection, and must stop ivr-service from returning the customer number as a fallback.
- **Related:** ISS-NBREC-22, ISS-NBREC-179; §5.2; §11.5; §19 Q53.
- **Evidence:** Appendix A.2, ISS-NBREC-175.

### S2 — flow stalls, breaks or misleads

### ISS-NBREC-04 — A verifier timeout is recorded as a human rejection and uses up an attempt
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | NEEDS-PROD-DATA |

- **What happens:** When the verification timeout fires, TAS submits a synthetic REJECTED result with reason `VERIFICATION_SERVICE_TIMEOUT` through the normal path. Any non-blank reason is treated as a Wiom Ops rejection, so the rejection source is written as OPS; SYSTEM is used only for a blank reason (which gets "Photos unclear — please resubmit"). The raw code is the stored reason; the gateway passes it through, and the CSP app renders it verbatim as "कारण: VERIFICATION_SERVICE_TIMEOUT" and loads it into the photo wizard. The attempt was counted at submit, so each timeout uses an attempt with no human or automated verdict. At the cap, the timeout produces `VERIFICATION_REJECTED_FINAL` and the ISS-NBREC-03 dead end. The timer exists only if the TAS scheduler is on, which the prod yml sets off (ISS-NBREC-01). The cap is environment-driven and UNKNOWN.
- **Where it bites:** The verification record's rejection source; the task's attempt count; the CSP app rejection banner and photo-wizard reminder; anything reporting Wiom Ops rejection rates.
- **Impact:** When the scheduler is on, verifier outages show up as Wiom Ops rejections in data, show CSPs an untranslated code, and use up attempts, possibly pushing CSPs into the final-rejection dead end and toward the ₹200.
- **Do not compound:** Do not use rejection source OPS as evidence that a person rejected the photo; timeouts are tagged OPS. Do not count verifier timeouts as CSP verification failures in metrics or attempt logic without filtering the reason `VERIFICATION_SERVICE_TIMEOUT`. Do not show the stored rejection reason to CSPs as if it were human-readable. Any change to timeout handling must decide separately whether the attempt counted at submit is refunded.
- **Related:** ISS-NBREC-01, ISS-NBREC-03, ISS-NBREC-43.
- **Evidence:** Appendix A.2, ISS-NBREC-04.

### ISS-NBREC-08 — Many customer pickup requests never produce a CSP pickup task
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** The CSP pickup task is created only from `DEVICE_ENTERED_CUSTOMER_RECOVERY`, which Asset Custody emits only after `CL_DEACTIVATION_INITIATED` and only for a DEPLOYED Netbox. Four gaps: (a) Connection Lifecycle resolves the customer to exactly one ACTIVE or PAUSED connection; zero or several matches are rejected, and a connection already PENDING_DEACTIVATION counts as not found. (b) customer-java creates the order (best effort), sends the legacy pickup request, then calls Connection Lifecycle; any error is only logged, with no retry and no outbox. (c) Asset Custody rejects the signal when no non-terminal Netbox has that connection as current; whether it is redelivered is UNKNOWN. (d) For a Netbox not in DEPLOYED, Asset Custody logs "queued for reconciliation" and returns: it records nothing, schedules nothing, emits nothing, and no reconciliation consumer exists; it also fails any active swap before this check. In every case the customer gets only the legacy record and, if eligible, the order.
- **Where it bites:** Customer pickup (customer-java) → Connection Lifecycle → Asset Custody → TAS.
- **Impact:** No CSP pickup task, no 30-day clock, no ₹50 and no ₹200 for these customers. In case (b) the connection also stays ACTIVE or PAUSED while the legacy side believes a pickup is under way. The Netbox can stay with the customer indefinitely with no CSP-side signal.
- **Do not compound:** Do not assume every customer pickup request produces a TAS task or a CUSTOMER_RECOVERY_PENDING Netbox. Do not use TAS tasks as the denominator for pickup requests; use the legacy record or the order. Do not add new behaviour after the customer-java → Connection Lifecycle call as if it were reliable; it is fire-and-forget. Any fix must make that call durable (or move it before the order and legacy record) and give Asset Custody's non-DEPLOYED branch a real retry or reconciliation. Do not rely on the "queued for reconciliation" log; nothing is queued.
- **Related:** ISS-NBREC-111, ISS-NBREC-109; §3.5; §19 Q11, Q12.
- **Evidence:** Appendix A.2, ISS-NBREC-08.

### ISS-NBREC-17 — DAMAGE dues record only the highest pocket, so mixed-pocket refunds go wrong
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** The "highest pocket" settlement source (SD > FUTURE_PAYOUT > WALLET, set only when the due is fully settled) exists only in the DAMAGE waterfall. Path A (`CUSTODY_LOSS`) dues are always closed in one pass as WALLET or LOSS_EXCESS, and Path B dues are all-or-nothing from the CSP Security Deposit, so loss dues have no mixed-pocket case (the Path A part of the original claim is rejected). For DAMAGE dues: one paid partly from wallet and partly from the deposit is labelled SD and, if reversed by a custody reconfirm, refunded in full to the deposit; one that used the future-payout reservation, or one still PENDING after partial collection (no source), goes to `MANUAL_REVIEW_REQUIRED` with no refund. A DAMAGE due reaches the reconfirm handler only because of the missing category filter in ISS-NBREC-16; the reversal-request route excludes DAMAGE.
- **Where it bites:** Payment Settlement DAMAGE waterfall and the reconfirm reversal; the due's settlement source; deposit refunds; the manual-review queue.
- **Impact:** When it fires, the wallet part of a DAMAGE charge is returned to the deposit (wrong pocket), or a partly paid charge goes to finance review instead of being refunded. Reach is narrow.
- **Do not compound:** Do not use the settlement source as a per-pocket breakdown; for DAMAGE dues it records only the highest pocket touched. Pocket-accurate refunds need per-pocket amounts, which the DAMAGE path does not store. Do not carry the Path A claim forward. Fixing the category filter in ISS-NBREC-16 removes the reconfirm route to this defect. Do not design DAMAGE reversals on the settlement source without first adding per-pocket recording.
- **Related:** ISS-NBREC-16.
- **Evidence:** Appendix A.2, ISS-NBREC-17.

### ISS-NBREC-35 — URGENT and OVERDUE change a badge and nothing else
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** In TAS, the URGENT and OVERDUE timers each only skip terminal tasks, set the threshold state, bump the attention fields, log an attention entry and mark the timer processed. Neither reassigns, escalates, cancels, closes or emits a domain event. The only timer that changes task state is the verification timeout. A task past its OVERDUE deadline stays open with its CSP until Asset Custody sends LOST (30-day sweep), RETURNED, a recovery confirmation or a rescue. This matches the NBREC PRD, which defines OVERDUE as attention-only, so it is a faithfully implemented design gap.
- **Where it bites:** The task's threshold state and attention fields; the CSP app attention badge; the 7-to-30-day window between OVERDUE and LOST.
- **Impact:** An overdue pickup gets only a badge for the same CSP. No Wiom Ops escalation, reassignment or customer-facing change happens until the 30-day LOST, which itself depends on the timers (ISS-NBREC-01, ISS-NBREC-34). A pickup the CSP ignores can stay open for weeks.
- **Do not compound:** Do not assume OVERDUE triggers any operational action; it is a display and attention signal. Do not use OVERDUE as evidence the Wiom Ops team was alerted or that the task moved. Do not count on the Asset Custody LOST as a guaranteed backstop. Any design that needs escalation or reassignment on OVERDUE must add a new handler; there is no hook to extend, and cross-CSP reassignment does not exist (ISS-NBREC-36).
- **Related:** ISS-NBREC-01, ISS-NBREC-34, ISS-NBREC-36.
- **Evidence:** Appendix A.2, ISS-NBREC-35.

### ISS-NBREC-36 — No path moves a pickup to another CSP, even on exit
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** (1) TAS assignment is within one CSP only; reassignment counts only executor or self changes inside that CSP. (2) Connection Lifecycle's only CSP-change transition accepts ACTIVE or PAUSED connections, so a PENDING_DEACTIVATION connection, as during a pickup, cannot be reassigned, and TAS does not consume CSP changes. (3) On a B2 exit (at S1) or an S3 reallocation timeout, Exit OS emits a CSP-level `SYSTEM_DEACTIVATION`; Connection Lifecycle fans it out and the resulting pickup tasks are created for the exiting CSP. Demand Allocation's exit reallocation moves allocations only; custody and TAS do not follow `CL_CSP_CHANGED`, and Asset Custody's two CSP-to-CSP custody moves are unwired and accept neither CUSTOMER_RECOVERY_PENDING nor IDLE (§11.4). (4) TAS has a handler that cancels tasks on a custody change to RETRIEVAL_PENDING with reason `EXIT_DURING_RECOVERY`, but nothing produces that reason, so it is dormant. Pickups owned by an exiting CSP therefore stay with it and close only through the 30-day LOST. The PRD calls ops-driven reassignment "future", so this is a missing capability, not a divergence.
- **Where it bites:** TAS tasks (CSP fixed at creation); Connection Lifecycle reassignment; the Exit fan-out; the dormant TAS exit handler.
- **Impact:** When a CSP exits, or simply never acts, its pickups cannot move to another CSP. The Netbox stays with the customer until the 30-day LOST and the refund is delayed. Exit's fan-out can even create new pickups owned by the exiting CSP. The exit-cancel path looks like it handles exit but never fires.
- **Do not compound:** Do not assume a pickup can be reassigned across CSPs. Do not cite the TAS exit-cancel handler as existing exit handling. Do not describe the PRD's "ops-driven reassignment" as specified but missing; any design must specify it from scratch, covering the task's CSP, the connection's CSP, the custodian, and attention and notification paths. Any change to CSP-exit handling must decide what happens to the exiting CSP's open pickups and to new ones created by the fan-out.
- **Related:** ISS-NBREC-35, ISS-NBREC-37, ISS-NBREC-52, ISS-NBREC-188; §11.4; §19 Q28.
- **Evidence:** Appendix A.2, ISS-NBREC-36.

### ISS-NBREC-37 — Netboxes in recovery are skipped by the exit retrieval
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** When a CSP reaches exit stage S5, a Netbox in CUSTOMER_RECOVERY_PENDING is silently left out of the exit retrieval. The live S5 fan-out skips any Netbox with no legal move to RETRIEVAL_PENDING, and CUSTOMER_RECOVERY_PENDING can go only to IDLE, LOST or DEPLOYED; only totals are logged. The Netbox stays with the exiting CSP, its recovery timer keeps running and its pickup task stays open for that CSP. The second path, `EXIT_TRIGGERED_RETRIEVAL`, is dormant twice over: nothing in the CSP platform produces it, and if it arrived for a recovering Netbox the transition would fail before its "cancel recovery timer" branch, so that branch can never run. TAS's exit-escalation path cannot fire either: Asset Custody never sets the reason, and its outbound custody change has no field for it. Likely outcome: the Netbox goes LOST against the exiting CSP; whether that reaches exit settlement is UNKNOWN.
- **Where it bites:** Exit S5 for a CSP holding any Netbox in CUSTOMER_RECOVERY_PENDING; custody records; TAS tasks; exit settlement.
- **Impact:** Recovering Netboxes are never retrieved as part of the exit, and no log names them. The pickup stays with a CSP who is leaving, and the Netbox can be marked LOST and charged after offboarding.
- **Do not compound:** Do not assume an exit retrieves every Netbox the CSP holds. Do not build on `EXIT_TRIGGERED_RETRIEVAL` or `EXIT_DURING_RECOVERY`. Any fix must add an exit path out of CUSTOMER_RECOVERY_PENDING, carry the retrieval reason on the outbound custody change, and cancel the recovery timer, together. Do not count the "retrieved" log total as all Netboxes.
- **Related:** ISS-NBREC-36, ISS-NBREC-40, ISS-NBREC-52, ISS-NBREC-188, ISS-NBREC-190; §3.4.
- **Evidence:** Appendix A.2, ISS-NBREC-37.

### ISS-NBREC-38 — TAS marks a pickup COMPLETED before custody agrees
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** Two TAS actions mark a task COMPLETED inside TAS's own transaction: the CSP recovery-confirmed command (used by the scan) and the Wiom Ops override approve. TAS then queues `ES_NBREC_DEVICE_RECOVERY_CONFIRMED`. Asset Custody receives it later and rejects it unless the Netbox is active and in CUSTOMER_RECOVERY_PENDING (LOST, WRITTEN_OFF, RETURNED and DAMAGED are not "active"). Its rejection cannot roll back the TAS task. Concrete path: the CSP declares loss on a recovering Netbox (`CSP_CUSTODY_LOST`); TAS ignores that reason, so the task stays active; when the CSP later scans, TAS shows COMPLETED, APPROVED and `DEVICE_RECOVERED_VERIFIED` while custody stays LOST. A code comment calls the custody signal "the sole COMPLETED path", which is wrong. Whether the ₹50 is withheld and the loss charge stands was not traced.
- **Where it bites:** TAS task state, verification status and reason; custody status; the CSP app scan; the Wiom Ops override; rewards or deductions keyed off the custody chain.
- **Impact:** TAS says recovered and verified while custody says LOST (or any state other than CUSTOMER_RECOVERY_PENDING). The CSP sees success, but the Netbox does not move to IDLE and the recovery chain does not run. Dashboards built on TAS overstate recoveries.
- **Do not compound:** Do not treat a COMPLETED task or verification APPROVED in TAS as proof that custody recorded the recovery; read custody status (IDLE with a recovery method). Do not rely on the code comment that COMPLETED comes only from custody. Any new completion path must wait for custody's acknowledgement or have a compensating event. Any change to TAS's LOST handling must also cover `CSP_CUSTODY_LOST`, `OPS_MARKED_LOST` and the other reasons.
- **Related:** ISS-NBREC-10, ISS-NBREC-45.
- **Evidence:** Appendix A.2, ISS-NBREC-38.

### ISS-NBREC-40 — Exit retrievals stamp no reason and can be cancelled through leftover data
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** Both exit retrieval paths (the live S5 fan-out and the dormant exit-triggered retrieval) move a Netbox to RETRIEVAL_PENDING without writing the retrieval initiator, reason or prior status. Nothing ever clears the initiator: cancelling a return restores the Netbox without clearing it, and Blocked-pickup confirm clears only the reason and prior status. So if the Netbox once had a CSP-initiated return that was cancelled, it still carries initiator CSP and that old prior status. After the exit puts it in RETRIEVAL_PENDING, the exiting CSP's cancel passes the "CSP-initiated" check and restores it to the stale state (IDLE or CUSTODIED, even if it was DEPLOYED before the exit). Otherwise cancel is correctly refused. Either way, custody and the gateway do not record the exit as the reason. Whether an exited CSP can still reach cancel-return at S5 is UNKNOWN.
- **Where it bites:** Custody retrieval fields during exit S5; the CSP cancel-return endpoint; gateway Netbox views.
- **Impact:** The exit cause is lost from custody data. In the stale-initiator case the exiting CSP can undo the exit retrieval and push the Netbox into a wrong, fee-bearing state.
- **Do not compound:** Do not use the retrieval initiator or prior status as trustworthy history; they are never cleared and exit paths do not write them. Do not use the retrieval reason to identify exit retrievals. Any new path into RETRIEVAL_PENDING must set all three fields (initiator SYSTEM for exit). Any change to cancel-return must clear the initiator and prior status on completion.
- **Related:** ISS-NBREC-37, ISS-NBREC-183, ISS-NBREC-188; §10.
- **Evidence:** Appendix A.2, ISS-NBREC-40.

### ISS-NBREC-41 — The scan "proof" is a blank 1×1 image
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** On a scan match, the CSP app takes a separate camera frame and sends it only to a fire-and-forget scan-attempt log (with no photo if capture fails). It then passes a newly created 1×1 blank bitmap to the completion step, which compresses it, uploads it as "ocr_scan" and sends its link as the proof reference to TAS. TAS stores it on the task and puts it in `ES_NBREC_DEVICE_RECOVERY_CONFIRMED`. The debug-only sheet does the same. The proof stored against the recovery and the reward is a blank image. The Technician's app does the same (ISS-NBREC-186).
- **Where it bites:** The CSP app and Technician's app scans; the task's proof reference; the recovery-confirmed payload; any audit or dispute review.
- **Impact:** No stored proof ties a confirmed recovery, and its reward, to a physical Netbox. The only real image is linked from the separate scan-attempt log, if that capture and upload succeeded; that log is a log line only (no table), keyed by task id, and its photo link expires after 7 days (§5.4).
- **Do not compound:** Do not treat the proof reference on scan-confirmed recoveries as evidence. Do not build fraud review, dispute resolution or verification on it. Do not rely on the scan-attempt log as a durable artefact. Any proof requirement must change both apps to pass the captured frame into completion.
- **Related:** ISS-NBREC-18, ISS-NBREC-42, ISS-NBREC-174, ISS-NBREC-186; §19 Q20, Q60.
- **Evidence:** Appendix A.2, ISS-NBREC-41.

### ISS-NBREC-43 — The photo verifier's address, reasons and source labels cannot be trusted
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | NEEDS-PROD-DATA |

- **What happens:** When a CSP submits photos, TAS posts them to `${VERIFICATION_PROVIDER_URL}/verify` without waiting, swallows any error and arms the timeout. The address falls back to `http://localhost:8094/verification` and the key to empty; no profile overrides either, so whether a real verifier is configured in prod, and who runs it, is UNKNOWN. Two code facts suggest it has called back in some environment: a code comment says 100% of existing REJECTED records came with a blank reason, and a migration backfills SYSTEM because every historical rejection carries the fixed text. A blank rejection is shown to the CSP as "Photos unclear — please resubmit" with source SYSTEM, so the CSP never learns the real reason. A timeout auto-rejects with `VERIFICATION_SERVICE_TIMEOUT`, which is recorded as source OPS. After the attempt cap the task reaches the final rejection. An APPROVED result never completes the task, and the scan path skips the verifier entirely.
- **Where it bites:** The TAS photo-proof path; the CSP's rejection copy; the rejection source used for attribution and reporting.
- **Impact:** If the address is not set in prod, every photo proof is rejected after the timeout and, after the cap, reaches a final rejection. If it is set, CSPs still get a generic reason for every automated rejection. Either way the SYSTEM/OPS split cannot be trusted.
- **Do not compound:** Do not assume the verifier is live or that it returns reasons; confirm `VERIFICATION_PROVIDER_URL` in prod first. Do not show CSPs the rejection reason as a real diagnosis. Do not use source OPS to count human rejections. Do not design anything that waits on APPROVED to complete a pickup.
- **Related:** ISS-NBREC-02, ISS-NBREC-04; §19 Q18.
- **Evidence:** Appendix A.2, ISS-NBREC-43.

### ISS-NBREC-44 — The older pickup flow sends one photo twice and can finish with no proof
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** The older pickup flow is reached from the `pickup_flow/{ticketId}` route (the Home `NETBOX_RETURN` card, the full-screen notification overlay and the connections "closing" row) and from an overlay on the Netbox detail screen. (1) Its 4-digit OTP is generated on the phone and never checked by a server, and its condition and adapter answers are never sent, but neither screen is reachable in production navigation: dead UI, not a live bypass. (2) On the manual photo fallback it sends the front photo as the back photo too; only the help flow sends two different photos. (3) Completion depends on the entry point. On the route (with a view model), a scan success calls recovery-confirmed and the photo fallback calls submit-proof. On the Netbox detail overlay (no view model), the flow calls nothing, and closing it calls accept-customer-return, which can finish with no photo and no scan sent. (4) An unused report-unable client method posts a free-text reason that TAS would reject; the live report-unable sends a reason code.
- **Where it bites:** The CSP app pickup flow route and the Netbox detail overlay; TAS submit-proof (back photo equals front); Asset Custody accept-customer-return.
- **Impact:** The manual fallback sends one photo twice to TAS and the verifier, so a back or sticker photo is never captured on that path, which can cause rejections and a weaker audit trail. The detail overlay lets a CSP move a Netbox into a return through accept-customer-return without uploading proof. The OTP and condition screens suggest customer verification that does not exist.
- **Do not compound:** Do not treat the pickup-flow OTP as a customer handshake or reuse it; the live server-checked doorstep pattern in the estate is install's happy code (§5.3). Do not read Netbox condition or adapter data from this flow; the backend never receives it. Do not assume the back photo is distinct on submit-proof records. Do not wire the unused report-unable client into any UI; use the live path, which sends a reason code. Any change to pickup completion must cover both entry points.
- **Related:** ISS-NBREC-09, ISS-NBREC-133; §5.6.
- **Evidence:** Appendix A.2, ISS-NBREC-44.

### ISS-NBREC-45 — TAS echoes a recovery command that custody always rejects
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** `ES_NBREC_DEVICE_RECOVERY_CONFIRMED` is the command TAS sends to Asset Custody to move a recovering Netbox to IDLE. When custody has already closed the recovery itself (a custody scan, the internal-recovery route, or a warehouse return), TAS closes its task and then republishes the same event with a customer id. The only subscriber in readable repos is Asset Custody, which looks for an active recovering Netbox: a RETURNED Netbox gives "not found" (404), an IDLE one gives "invalid state" (422). TAS's publisher rethrows, and its outbox retries up to 5 times with backoff before giving up. No customer-side service subscribes; an unmapped subscriber in the registry is UNKNOWN. The ordinary CSP command path does not echo.
- **Where it bites:** The TAS → Asset Custody handoff after custody-driven closures; any refund or customer-side process that expected a customer-addressed recovery event.
- **Impact:** Each custody-driven closure produces one undeliverable event: six failed calls, error logs and outbox rows that end in failure. Custody state is not damaged. The echo's purpose, a customer addressee for a refund system, is not met.
- **Do not compound:** Do not treat `ES_NBREC_DEVICE_RECOVERY_CONFIRMED` as a notification; it is a state-changing command that custody rejects once the Netbox has left CUSTOMER_RECOVERY_PENDING. Do not hang a customer refund or any new consumer on it without confirming registry subscribers. A customer-addressed recovery signal needs its own event type, or the echo must stop targeting custody. Do not count these failed deliveries as real custody failures.
- **Related:** ISS-NBREC-27, ISS-NBREC-38; §15; §19 Q12.
- **Evidence:** Appendix A.2, ISS-NBREC-45.

### ISS-NBREC-46 — Only R15 starts an automatic lapse recovery; R25, P76 and U2 do not run
| Type | Severity | Status |
|---|---|---|
| DORMANT | S2 | CONFIRMED-IN-CODE |

- **What happens:** (a) R15 is live: on plan expiry it is scheduled at the end date + 15 days, and if the customer is not PAID it raises the pickup directly; unlike R25 it does not honour `holdTill`. (b) R25 is dormant: only R23 (scheduled only by R20) and R25 itself schedule it, and nothing schedules R18 or R20, so R25 fires only for events queued before the change or R25s that reschedule themselves while `holdTill` is in the future. Whether an external scheduler enqueues R20 or R23 is UNKNOWN. (c) P76 is de-wired: entering PAUSED no longer arms it, and its endpoint answers 202 with no change. (d) U2 is inert twice: its timer is armed only when `U2_MAX_DAYS` is set, which it is not by default (prod UNKNOWN), and even if armed, Exit OS sends a `SYSTEM_DEACTIVATION` with neither a connection id nor a CSP id, which Connection Lifecycle rejects. SPEC-ONLY: the Connection Lifecycle OS names P76 (90 days) as the PAUSED backstop, and the Exit OS names U2.
- **Where it bites:** Customer lapse → pickup and deactivation: the customer-java timeline, the Connection Lifecycle PAUSED backstop, the Exit zone-exhaustion path.
- **Impact:** Lapsed customers become pickup candidates only through R15 at day 15 after expiry, with no `holdTill` grace. PAUSED connections stay PAUSED until a recharge or an explicit deactivation. Zones that lose all supply never auto-deactivate their connections.
- **Do not compound:** Do not design on R25, P76 or U2; none runs. The only automatic lapse-to-pickup signal is R15, and it ignores `holdTill`. Do not set `U2_MAX_DAYS` expecting it to work: the payload is rejected until Connection Lifecycle gains a zone fan-out or Exit sends a connection or CSP id. Do not cite the OS lapse paths as current behaviour.
- **Related:** ISS-NBREC-83; §3.1; §19 Q38.
- **Evidence:** Appendix A.2, ISS-NBREC-46.

### ISS-NBREC-47 — The 30-day payout SLA is skipped on the main pickup route
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** Compensation pays the recovery payout unless confirmation is later than the entry time + `recovery-max-window-days` (30, code default), but it checks only when the entry time is present. On Asset Custody's recovery handler, which serves both the TAS route and the internal-recovery route, custody clears the recovery-pending timestamp and then builds `DEVICE_RECOVERY_CONFIRMED` from the cleared value, so the entry time is always null and the SLA is always skipped there. The warehouse-return and custody-scan paths read the timestamp first, so their events are correct. The gap is partly covered: entry into recovery arms a timer that marks the Netbox LOST after `RECOVERY_MAX_WINDOW_SECONDS` (no default), after which confirmation is refused. A late payout leaks only if that timer did not fire (ISS-NBREC-01) or the custody window is longer than Compensation's 30 days.
- **Where it bites:** The Compensation payout on the main TAS route and the internal-recovery route.
- **Impact:** The 30-day payout SLA does not hold on the main pickup route. A late recovery is paid in full whenever the custody LOST timer has not already blocked confirmation.
- **Do not compound:** Do not rely on Compensation's 30-day gate to enforce a payout SLA for TAS or internal confirmations; the only enforcement there is the custody LOST timer. Do not use the event's entry time as a source for recovery duration; it is null on the main route. Any change to the SLA must change both custody's `RECOVERY_MAX_WINDOW_SECONDS` and Compensation's `recovery-max-window-days`. The fix belongs in custody's recovery handler, which must read the timestamp before clearing it.
- **Related:** ISS-NBREC-01, ISS-NBREC-89, ISS-NBREC-125; §9.1.
- **Evidence:** Appendix A.2, ISS-NBREC-47.

### ISS-NBREC-48 — Write-off liability mixes days with money and moves ₹0
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** A Netbox in RETRIEVAL_PENDING longer than the write-off window is written off. Asset Custody sets its total liability to the carry-fee units (a day count, capped at the hard cap) plus a Netbox value from Parameter Store whose unit is UNKNOWN (local 20000), so the stored figure adds days to money. It emits `ASSET_LIABILITY_SETTLED` with that number. Payment Settlement, the only subscriber, treats it as paise but applies zero deposit and zero residual: it appends a zero deposit-forfeiture row and skips the write-off residual, so no money moves. Compensation acts only on LOST, so nothing else charges the CSP. The sources disagree: a Payment Settlement comment says write-off is ignored ("no real ledger liability"), while an Asset Custody comment calls it "a direct deposit-ledger debit". SPEC-ONLY: the Asset Custody PRD says Payment OS applies the deposit offset.
- **Where it bites:** Asset Custody write-off → Payment Settlement deposit ledger; the total liability stored on the custody record and episode and shown by the gateway.
- **Impact:** A CSP whose Netbox is written off is charged nothing; whether that is intended is unsettled. The stored total liability is a meaningless mix of units, and any screen or report that reads it shows a wrong amount. A zero row is added to the deposit ledger on every write-off.
- **Do not compound:** Do not display or report the custody total liability as money. Do not assume a write-off debits the CSP's deposit or wallet. Do not build dues, refunds or exit settlement on `ASSET_LIABILITY_SETTLED` until someone decides whether a write-off should charge. Any fix must change the custody formula (units × rate, plus value, in paise) and Payment Settlement (deposit applied and residual) together, and say whether Compensation or Payment Settlement owns the rate conversion.
- **Related:** ISS-NBREC-122, ISS-NBREC-123.
- **Evidence:** Appendix A.2, ISS-NBREC-48.

### ISS-NBREC-50 — The ₹200 is all-or-nothing from the deposit and rolls forward forever
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** A `CUSTOMER_NONRECOVERY` due is collected only from the CSP Security Deposit, all or nothing. On a cadence date, if the balance is below the outstanding amount, nothing is deducted; the attempt count goes up, the failure reason is `INSUFFICIENT_DEPOSIT`, and the scheduled date moves to the next cadence date. Each such run also emits `SD_TOPUP_REQUIRED`. There is no partial take, no wallet, payout or loss-excess fallback (unlike Path A and DAMAGE), and no attempt cap: nothing reads the attempt count. If the CSP has no wallet record, no attempt is made and the date is not rolled; a self-heal re-points it later. The CSP-facing deduction preview and PENDING dues list check only eligibility at the next cadence date, not whether the deposit is enough, so the CSP is told the ₹200 is "about to be deducted" every cadence even when it will not be.
- **Where it bites:** The reconciliation cycle; the `CUSTOMER_NONRECOVERY` due; the CSP app deduction card and PENDING list; the top-up flow.
- **Impact:** A CSP whose deposit is below ₹200 is never charged, with no end date, and keeps seeing the same "upcoming deduction" and repeated top-up requests. Wiom's ₹200 stays uncollected.
- **Do not compound:** Do not describe or display the Path B charge as certain to be deducted on the next cadence date. Do not use "PENDING due with a near date" as proof the CSP will be charged. Do not introduce partial deductions without changing the all-or-nothing deposit rule. Do not assume any non-deposit fallback exists for Path B. Any retry cap or escalation is new behaviour.
- **Related:** ISS-NBREC-51, ISS-NBREC-52, ISS-NBREC-124; §9.2.
- **Evidence:** Appendix A.2, ISS-NBREC-50.

### ISS-NBREC-51 — CSPs with no go-live date are never charged the ₹200
| Type | Severity | Status |
|---|---|---|
| DORMANT | S2 | NEEDS-PROD-DATA |

- **What happens:** A ₹200 due created when the CSP has no `go_live_at` (or no exposure record) is saved PENDING with no settlement date, and reconciliation leaves it alone. When the Wiom Ops team later sets `go_live_at`, a self-heal pass compares the due's creation time with it: a due created **before** go-live becomes `NOT_COLLECTABLE`, a terminal status. So setting go-live forward after the due exists writes the due off rather than collecting it; only backdating go-live would collect it. `go_live_at` is set only by a direct database update. This is deliberate design per the PRD; whether it bites depends on how many live CSPs lack `go_live_at`.
- **Where it bites:** The CSP's `go_live_at`; Path B (and Path A) dues; the self-heal pass; pickup screens, which show "₹200" with no go-live check while the Payment Settlement preview hides undated dues.
- **Impact:** For any CSP without `go_live_at`, every Path B ₹200 is never collected: it sits undated and then becomes NOT_COLLECTABLE if go-live is set forward. The CSP was still shown a ₹200 consequence on the task.
- **Do not compound:** Do not assume a Path B charge is collectable because the due exists; check `go_live_at` and the due's creation time. Do not design an "Ops sets go-live, then the backlog collects" flow. Do not reuse the custody ₹200 display as evidence that money will move. Any change to the go-live gate must change creation, the self-heal pass and the eligibility check together.
- **Related:** ISS-NBREC-50, ISS-NBREC-53; §19 Q5.
- **Evidence:** Appendix A.2, ISS-NBREC-51.

### ISS-NBREC-54 — A CSP mismatch on rescue or recharge leaves the Netbox LOST and the charge in place
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** Both the rescue and the recharge handlers find the Netbox by its last connection id, in CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF. If the event's CSP differs from the Netbox's CSP, the rescue route fails with `CSP_MISMATCH` (the event is not recorded as processed), while the recharge route logs a warning, records the event and returns. In both cases the Netbox stays LOST, WRITTEN_OFF or CUSTOMER_RECOVERY_PENDING, the restore step is not called and no liability reversal is emitted, so the ₹200 (or Path A) charge is not reversed. The connection-binding check on the rescue route can never fire, because the lookup already matches the connection. A realistic trigger is a connection moved to a new CSP between the Netbox going LOST and the customer's rescue or recharge.
- **Where it bites:** Asset Custody rescue and recharge handlers; loss reversal in Payment Settlement; Netbox Risk Exposure; connections whose CSP changed after the loss.
- **Impact:** The customer is reconnected, but the old CSP keeps the loss charge and the Netbox stays out of exposure. On the recharge route nothing alerts anyone; on the rescue route the event fails (and may be retried) with no correction path.
- **Do not compound:** Do not assume a recharge or rescue always restores the Netbox and reverses the ₹200. Do not rely on `CONNECTION_BINDING_MISMATCH` as a signal; it is unreachable. Any change to the CSP-match rule must be made in both handlers. Any design involving CSP reassignment must decide who owns a LOST Netbox's charge; no code does today.
- **Related:** ISS-NBREC-36; §11.3.
- **Evidence:** Appendix A.2, ISS-NBREC-54.

### ISS-NBREC-55 — A recovered Netbox starts a fresh carry-fee spell, even after an internal-team recovery
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** On recovery confirmation (the inbound event and the CSP custody scan), the Netbox moves CUSTOMER_RECOVERY_PENDING → IDLE, its idle clock restarts, its units reset to zero and carry-fee tracking opens. Every recovered Netbox was deployed, so the IDLE eligibility check never excludes it. It is not charged automatically: it first gets the grace period (7 days fallback) and may then become EXEMPT under the free allowance; it is charged only when the allowance is full or the age limit Y passes. The sharpest case is a recovery by the internal team (`INTERNAL_TEAM` or `INTERNAL_TEAM_DIRECT`): it sets "CSP never had custody", yet the Netbox still goes IDLE under the original CSP with tracking open, and nothing in the accrual reads that flag.
- **Where it bites:** Recovery confirmation and the daily carry-fee accrual; the custody record's carry-fee fields; the accrual event Compensation charges from.
- **Impact:** A CSP who recovers a Netbox at Wiom's request starts a fresh carry-fee spell on it, and the ₹50 can be offset once the Carry Fee Idle Days Threshold and the allowance are used. For internal-team recoveries, the CSP can be charged for a Netbox the system records it never held.
- **Do not compound:** Do not treat a recovered Netbox as exempt from carry fee. Do not use "CSP never had custody" as a carry-fee exclusion; nothing reads it. Any change that makes recovered or internally recovered Netboxes free must change the tracking-open step, the eligibility rule and the accrual query together.
- **Related:** ISS-NBREC-56, ISS-NBREC-128; §9.3.
- **Evidence:** Appendix A.2, ISS-NBREC-55.

### ISS-NBREC-56 — Exemption ranking uses first receipt, so recovered Netboxes are charged first
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** The exempt set (who keeps a free slot) is ranked by first receipt time (then tenure start, then creation). Receipt time is not cleared on deployment or recovery, so a recovered Netbox keeps its original receipt instant, ranks oldest and is the first to be displaced (`ALLOWANCE_EXCEEDED`) or to lose its own comparison when it clears grace. The grace and age-limit checks read the idle start date instead, which recovery resets to now. A code comment says the fee clock and the exemption rank "can never disagree"; that is false for every IDLE Netbox. Ranking on receipt is deliberate (a Netbox that went to a customer and came back should not look newer), so the penalty on recovered Netboxes is designed, though it pulls against rewarding recovery.
- **Where it bites:** The daily accrual's decision at the end of the Carry Fee Idle Days Threshold and EXEMPT age-out; the monthly trim, which uses the same ranking.
- **Impact:** A CSP holding both recovered and never-installed Netboxes sees the recovered ones charged first, and each recovered Netbox gets a fresh Y window from the recovery date.
- **Do not compound:** Do not assume the carry-fee clock and the exemption rank use the same instant for IDLE Netboxes. Do not cite the "can never disagree" comment. Any change to ranking must change the ranking rule, the monthly trim ordering and the supporting index together. Do not add new rules keyed on the idle start date expecting it to survive a recovery.
- **Related:** ISS-NBREC-55, ISS-NBREC-57; §9.3.
- **Evidence:** Appendix A.2, ISS-NBREC-56.

### ISS-NBREC-59 — Internal NBREC, Blocked-pickup and mark-lost endpoints have no caller authentication
| Type | Severity | Status |
|---|---|---|
| TRUST | S2 | CONFIRMED-IN-CODE |

- **What happens:** Three groups of internal endpoints authenticate nobody. (1) The gateway's internal NBREC endpoints (`/api/internal/nbrec/**`) declare no user token, and the gateway's filters do not protect them; the verification-status change carries no actor at all and applies the full effects of a real verifier result. (2) Asset Custody's Blocked-pickup evaluate, confirm and result endpoints are public, with no permission check; confirm takes the operator id from the request body and moves a LOST or WRITTEN_OFF Netbox back into recovery, re-stamps the ₹200, writes an audit row with that operator id and re-raises the TAS task. (3) The Wiom Ops mark-lost quote and confirm are public; the actor is a self-asserted header, and a code comment says the spoofable-actor finding is unresolved. Whether these paths are reachable from outside the network is UNKNOWN.
- **Where it bites:** Wiom Hub → gateway NBREC task list and verification override; Wiom Hub → Asset Custody Blocked pickup and mark-lost. Records: custody status, loss charges, audit actors, TAS tasks.
- **Impact:** Anyone who can reach these services can approve or reject NBREC proof, reopen recovery on LOST or WRITTEN_OFF Netboxes, or record a Netbox as lost with a charge. The audit actor is whatever the caller typed.
- **Do not compound:** Do not use the operator id, the self-asserted header or the audit actor on these flows as evidence of who acted. Do not add new money- or state-moving actions to these endpoints assuming they are authenticated. Do not assume the gateway's public-endpoint list or route filter protects its handler endpoints. No CSP-platform service currently holds a key or issuer to verify a Wiom Hub token, and the existing Hub-actor pattern (`X-User-Token` / `X-User-Roles`) does no signature check. A fix must therefore choose between enforcement in the internal-hub proxy (what it verifies today is UNKNOWN, §19 Q43) and new verification wiring in the receiving service; do not assume the `X-User-Token` pattern authenticates.
- **Related:** ISS-NBREC-19, ISS-NBREC-136; §8; §11.5.
- **Evidence:** Appendix A.2, ISS-NBREC-59.

### ISS-NBREC-60 — Confirm-custody does not check that the caller holds the Netbox
| Type | Severity | Status |
|---|---|---|
| TRUST | S2 | CONFIRMED-IN-CODE |

- **What happens:** The ownership check (the Netbox's CSP must equal the caller's) runs only in the custody **resolve** step. **Confirm** checks the idempotency token, the where-found note, the state token and that the scan session exists and has not expired, then acts on the status. For a recovering Netbox it moves it to IDLE with `CSP_PICKUP` and emits `DEVICE_RECOVERY_CONFIRMED` carrying the **caller's** CSP id, on which Compensation pays the ₹50. It never compares the caller with the Netbox's CSP, nor the session's CSP or Netbox with the request; the LOST and WRITTEN_OFF branches share the gap. A valid CSP identity is needed, but the state token is not a secret: it is the record's version and update time, returned by resolve. How another CSP could obtain that token is UNKNOWN.
- **Where it bites:** The CSP app confirm-custody flow; the Compensation payout; carry-fee tracking.
- **Impact:** A CSP holding a valid state token for another CSP's Netbox can confirm its recovery: the ₹50 goes to the caller, while the Netbox goes IDLE and starts a carry-fee spell under the owner. Audit and payout attribution disagree with ownership.
- **Do not compound:** Do not assume confirm-custody enforces ownership or binds to the session that resolved it; only resolve does. Do not treat the state token as an authorisation credential. Do not take the CSP id on `DEVICE_RECOVERY_CONFIRMED` or a payout credit as proof of ownership. Any new action on confirm-custody must re-check the Netbox's CSP and the session's CSP and Netbox.
- **Related:** ISS-NBREC-20, ISS-NBREC-21.
- **Evidence:** Appendix A.2, ISS-NBREC-60.

### ISS-NBREC-61 — A past holder's self-revert misses the real holder's charge
| Type | Severity | Status |
|---|---|---|
| TRUST | S2 | CONFIRMED-IN-CODE |

- **What happens:** Asset Custody's revert-condition takes the CSP id from a request header and never compares it with the Netbox's CSP. Its "not yet charged" check asks Payment Settlement for the collection status, which ignores the CSP and returns the newest due for the Netbox, so the real holder's PENDING due satisfies the check whoever the caller is. The Netbox is restored (LOST → prior status or IDLE) and a liability reversal is emitted with the **caller's** CSP id. Payment Settlement looks up loss dues by Netbox and that CSP, finds nothing for the caller, logs a no-op and marks the event processed, so the real holder's due stays PENDING and collects although the Netbox is back in stock. Through the gateway, the CSP id comes from a verified token and a state pre-read blocks CSPs that never held the Netbox, but serves past holders their old tenure, so a past holder can revert the current holder's LOST Netbox. Direct calls to Asset Custody are unprotected. If the past holder has an older reversible due with money collected, the handler would refund it to them (whether such rows exist needs prod data). The exposure recount also uses the caller's CSP.
- **Where it bites:** §9.2 LOST self-revert ("नेट बॉक्स मिल गया", Netbox found); §11.5.
- **Impact:** The real holder keeps a PENDING loss due that collects on its cadence date although the Netbox is back in IDLE. Custody, exposure and settlement records disagree.
- **Do not compound:** Do not treat a caller-supplied CSP id on Asset Custody endpoints as proof of custody; any new custody change must compare it with the custody record. Do not rely on the named permission checks for ownership. Do not reuse the collection-status read as an ownership check. Any change to who may emit a liability reversal must make the event carry the custody holder's CSP id. Do not assume the gateway's pre-read limits callers to the current holder.
- **Related:** ISS-NBREC-16, ISS-NBREC-21, ISS-NBREC-191; §9.2.
- **Evidence:** Appendix A.2, ISS-NBREC-61.

### ISS-NBREC-62 — The customer-keyed deactivation skips the source guard and fails on replay
| Type | Severity | Status |
|---|---|---|
| TRUST | S2 | CONFIRMED-IN-CODE |

- **What happens:** Connection Lifecycle's customer-id-keyed deactivation does not check that the source is the customer app, while the connection-id-keyed one does. Any caller that reaches the endpoint can move an ACTIVE or PAUSED connection to PENDING_DEACTIVATION with any source surface; the endpoint's permission check does nothing and its security chain permits everything. The handler looks up the ACTIVE or PAUSED connection **before** its replay check, so a redelivery of the same event after success finds nothing and returns 404 rather than an idempotent no-op. The only producer, customer-java, always sends source `CUSTOMER_APP` and a fresh event id, so a true replay comes only from a transport retry. Any 404 or 422 is only logged after the legacy pickup request was already queued.
- **Where it bites:** §3.5; §11.2.
- **Impact:** Any internal caller can deactivate a customer's connection by customer id, which starts the pickup chain. A replay returns 404, which a retrying caller reads as failure. customer-java swallows every error, so a failed deactivation leaves the legacy pickup raised while the connection stays ACTIVE.
- **Do not compound:** Do not treat `CUSTOMER_DEACTIVATION_REQUEST` as customer-authorised; the source check is skipped. Do not build a retry on a 404 from this endpoint; it is the replay outcome. If you rely on idempotency, the replay check must move ahead of the lookup. Do not assume customer-java's pickup guarantees a deactivation. Do not rely on the permission check as access control.
- **Related:** ISS-NBREC-08, ISS-NBREC-19, ISS-NBREC-171.
- **Evidence:** Appendix A.2, ISS-NBREC-62.

### ISS-NBREC-63 — Any member of a CSP can act on any of its pickups
| Type | Severity | Status |
|---|---|---|
| TRUST | S2 | CONFIRMED-IN-CODE |

- **What happens:** TAS's NBREC commands check only that the CSP id in the path equals the task's CSP. Submit-proof uses the simple guard (state and attempts); NBREC's assignee-aware guard GUARD-ES-NBREC-03 (which checks the calling app and, on a delegated task, the member against the assigned member, and blocks the owner's CSP app while a member is assigned) exists but has no caller (§11.5). Acknowledge, report-unable and recovery-confirmed have no member check either. Permission checks do nothing (ISS-NBREC-19), and the Technician's app uses the long gateway path, where the CSP id in the URL is trusted. So any member of a CSP can act on any of that CSP's tasks, and a caller who knows another CSP's id and a task id can pass the CSP match too.
- **Where it bites:** §2 Technician; §11.5; §19 Q35.
- **Impact:** Any member, not only the assigned one, can acknowledge, submit proof, report unable (cancelling the task) or confirm recovery. Assignment to a Technician is display-only. Proof and recovery records can be attributed to the wrong person.
- **Do not compound:** Do not design anything that relies on Technician assignment restricting who can act on a task. Do not rely on Permit.io roles or the named permission checks for NBREC authorisation. Do not treat the CSP id in `/api/netbox-recovery/**` paths as authenticated. Any change that wires the assignee-aware guard can use claims that already exist: the gateway token carries `cspUserId`, `userId` and `roles`, is signature-verified at the gateway and forwarded to TAS, and TAS already decodes the caller's `cspUserId` and Technician role on every request (§11.5). Wire NBREC's own GUARD-ES-NBREC-03; the install task's GUARD-ES-INSTALL-23 is the precedent for reading `cspUserId` from the token. TAS decodes the token without checking its signature, so this holds only for calls that come through the gateway.
- **Related:** ISS-NBREC-18, ISS-NBREC-19.
- **Evidence:** Appendix A.2, ISS-NBREC-63.

### ISS-NBREC-64 — A late payout result reopens a closed refund order
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** The customer profile service's order-status update, called by customer-java's payout consumer, finds the order by id and overwrites its status with SUCCESSFUL or FAILED without reading the current status. A realistic trigger: customer-java closes the order on every plan purchase, and close-order closes any non-CLOSED order, including PROCESSING with a payout in flight. When the result arrives, the CLOSED order is reopened as SUCCESSFUL (and `router_refund_completed` is sent again) or FAILED. The same gap lets a SUCCESSFUL order flip to FAILED (ISS-NBREC-65), and a duplicate SUCCESS re-sends the message. A reopened order is again visible as "open"; a reopened SUCCESSFUL order makes later order creation return the old order and skip creating a new one.
- **Where it bites:** §9.4 order states; §19 Q30.
- **Impact:** Order status no longer reflects closure. The customer can get a duplicate or late "refund completed" message. A reopened SUCCESSFUL order can suppress a later refund order for the same account; whether customers re-enter that flow needs prod data.
- **Do not compound:** Do not treat CLOSED (or SUCCESSFUL) as terminal; any payout result can overwrite it. Any new consumer of order status must tolerate CLOSED → SUCCESSFUL/FAILED, or the update must first gain a current-status guard (only PROCESSING may move). Do not use the presence of a non-CLOSED order as "a refund is owed now". Do not add another close-order caller without checking for PROCESSING.
- **Related:** ISS-NBREC-25, ISS-NBREC-26, ISS-NBREC-65.
- **Evidence:** Appendix A.2, ISS-NBREC-64.

### ISS-NBREC-65 — Payout FAILED events are published from rows payments-service refused to change
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** payments-service publishes a payout event with a hard-coded status FAILED for both `PAYOUT_FAILED` and `PAYOUT_REVERSED`, even when it refused to apply that change to its own transaction (a FAILED after SUCCESS is rejected by its guard, and REVERSED maps to no status, but the event is published from the unchanged row anyway). Only SUCCESS and FAILED are ever published, so customer-java's "anything but SUCCESS is FAILED" mapping adds nothing. The customer profile service then overwrites a SUCCESSFUL order to FAILED (ISS-NBREC-64), and sends no customer message. For a genuine reversal the money did return to Wiom, so FAILED may be right, but the customer had already been told the refund completed and is never told otherwise. For a late FAILED after success, the flip is wrong. customer-java's payout consumer catches every error, including a failed call to the customer profile service, and only logs it, so the message is lost and the order stays PROCESSING with no retry.
- **Where it bites:** §7 step 6; §9.4.
- **Impact:** Order status can disagree with the payments-service transaction. A reversed payout leaves a customer who was told the refund completed with no follow-up. A transient customer profile service outage strands orders in PROCESSING.
- **Do not compound:** Do not use the payout event status as the payout's truth; read the payments-service transaction. Do not use order FAILED to mean "payout never succeeded". Do not assume every payout result reaches the order; consumer failures are dropped, so any reconciliation or alert must sweep PROCESSING orders. Any reversal handling must change both the event publisher and the order update.
- **Related:** ISS-NBREC-64, ISS-NBREC-66, ISS-NBREC-144.
- **Evidence:** Appendix A.2, ISS-NBREC-65.

### ISS-NBREC-66 — A failed customer refund is silent and never retried
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** When payout initiation succeeds, the customer profile service sends `router_pickup_ticket_resolved` with the refund amount, telling the customer the refund is on its way. If the asynchronous result is FAILED, the order is set FAILED with no message (SUCCESSFUL has `router_refund_completed`; FAILED has nothing). The synchronous-failure branch also has no message. No code retries a FAILED order and no scheduler touches orders. The customer sees the failure only by polling the order status (`ROUTER_REFUND_ORDER_FAILED`). Because the resolve step has no status guard, a manual re-trigger would start a new payout; whether the Wiom Ops team does that is UNKNOWN.
- **Where it bites:** §7 step 6; §14.2.
- **Impact:** The customer was told a refund is coming; the payout fails, they get no message and no automatic retry, and the refund stays unpaid until someone notices. How often payouts fail needs prod data.
- **Do not compound:** Do not assume the customer is told every refund outcome; FAILED is silent. Do not treat `router_pickup_ticket_resolved` as confirmation that money was sent; it fires on initiation. Do not assume a FAILED order is retried. If you add a retry, add idempotency first: the resolve step has no status guard.
- **Related:** ISS-NBREC-24, ISS-NBREC-25, ISS-NBREC-65.
- **Evidence:** Appendix A.2, ISS-NBREC-66.

### ISS-NBREC-67 — The pickup-creation call reports success when it failed
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** When no open order exists, the customer profile service calls customer-java's T-D endpoint inside an error handler that only logs, then creates the order anyway. customer-java answers every failure of that endpoint (customer not found, no mobile, WG lookup or queue failure) with HTTP 200 and a FAILURE body, and the client checks only for 2xx, so failures look like success; only transport errors reach the handler, which swallows them too. The result is a CREATED order with no legacy pickup request and no deactivation, so no CSP task follows. A SUCCESS body does not guarantee the deactivation either, because customer-java swallows that failure internally. In reverse, if the deposit lookup then throws, the pickup and deactivation have gone out but no order exists. On the R15/R25 path customer-java sends its own pickup and deactivation after the nested call, which masks a nested failure but doubles the messages on success.
- **Where it bites:** Order creation (app submit, R15/R25); the legacy record; the deactivation; the customer sees a refund order in the app with no pickup ever scheduled.
- **Impact:** The return stalls: the order sits in CREATED with no pickup task, the Netbox is never collected and no payout is triggered. Nothing alerts except a log line.
- **Do not compound:** Do not treat an order row as proof that a pickup record, a deactivation or a CSP task exists; check each. Do not rely on HTTP status from customer-java's endpoints as success; parse the body status. Any new step in order creation must not log-and-continue on calls the order depends on. Do not add another caller that sends a pickup alongside recovery initiation. Any change that makes the call fail loudly must also handle the R15/R25 caller.
- **Related:** ISS-NBREC-32, ISS-NBREC-74, ISS-NBREC-82.
- **Evidence:** Appendix A.2, ISS-NBREC-67.

### ISS-NBREC-68 — Nothing stops two open refund orders for one customer
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** "One non-CLOSED order per customer" exists only as an unlocked check-then-insert. The database has only a non-unique index on the customer account; the order id (time-based) is the only unique column. Two concurrent creates (app submit plus R15/R25, or two app taps) can both insert. The lookup expects a single result, so with two matching rows it throws, breaking every later call for that customer: create and update, resolve and payout, UPI update, late-fee update, waiver, close, details and reminder. Because close also fails, the customer cannot be cleaned up through the API. Whether duplicates exist needs a prod query.
- **Where it bites:** The order table; every customer SD endpoint for the affected customer; the R15/R25 and app-submit race.
- **Impact:** For an affected customer the refund flow is permanently stuck (no payout, no close on recharge, no late-fee updates); only a manual database repair recovers it. Two open orders also produce two payout ids, which the payout key does not catch (ISS-NBREC-69).
- **Do not compound:** Do not assume at most one open order per customer. Any new query keyed on the customer account must not expect a single result without a uniqueness guarantee. Do not add new concurrent order creators until a partial unique index (or a row lock) exists. Do not use order-id uniqueness as a per-customer idempotency guarantee.
- **Related:** ISS-NBREC-69.
- **Evidence:** Appendix A.2, ISS-NBREC-68.

### ISS-NBREC-70 — The late fee charged and the late fee quoted use different day counts
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** **Charged:** the customer profile service counts days since order creation and treats the polygon tiers' "days from expiry" fields as days since creation. It computes the fee at creation and recomputes it on each step-up only while the order is CREATED with no UPI ID. **Quoted:** the new-user R16 and R19 PayG messages use fixed counts of 16 and 19 days after expiry. On R15-created orders (about expiry + 15) the order is about 1 day old at R16, so the customer is quoted the day-16 tier but charged the day-1 tier. For orders raised in the app before expiry, days since creation exceed days since expiry, so the charge can be higher than any quote. Old-user R16 and R19 quote no late fee at all. (Different tier-selection rules cannot diverge on configs saved through polygon, which rejects overlapping tiers.) The quoted refund is the polygon deposit amount, not the order's refund amount.
- **Where it bites:** R16/R19 PayG renewal messages; the order's late fee, charges and refund; the refund the customer finally receives.
- **Impact:** The refund or late fee the customer is told differs from what is deducted. Usually the quote overstates the fee on R15-created orders; it can understate it for orders raised before expiry; old users are never quoted a late fee. This misleads customers and drives disputes.
- **Do not compound:** Do not treat the tier "days from expiry" fields as days after expiry when computing the charge; the charge uses days since order creation. Any change to either basis must change the order calculation and the message calculation together. Do not reuse R16/R19 message values as the source of truth for the refund; read the order. Keep polygon's non-overlap validation.
- **Related:** ISS-NBREC-139, ISS-NBREC-140; §9.4; §19 Q29.
- **Evidence:** Appendix A.2, ISS-NBREC-70.

### ISS-NBREC-71 — Two definitions of "migrated" create ₹0 refund orders
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | NEEDS-PROD-DATA |

- **What happens:** The R15/R25 order gate (in customer-java) creates an order when `sdAmount != 0` or the customer is flagged migrated. The amount lookup treats a customer as migrated only when the config id, amount and transaction id are all null **and** the latest plan is PayG; only then does it fetch the migrated deposit from polygon, otherwise it returns 0. The plan check returns false on any error or when there is no NAS id. A flagged customer whose SD fields are not all null, whose latest plan is not PayG, whose plan lookup fails, or for whom polygon errors gets `sdAmount` 0. The customer profile service then creates the order anyway with no config, so pickup charge and late fee are 0 and the refund is ₹0; at resolution payments-service rejects ₹0 and the order goes FAILED. The app submit has no migrated gate and also creates ₹0 orders for customers with no deposit.
- **Where it bites:** R15/R25 orders; the app return submit; customer-java's deposit lookup; the payout at resolution; the refund shown to the customer.
- **Impact:** A flagged customer is told they have a refund order (₹0) and the Netbox is picked up, then the payout is rejected and the order ends FAILED, so no deposit is refunded even if one was owed under the migrated config.
- **Do not compound:** Do not use the migrated flag as the signal that a customer has a refundable deposit, and do not use "SD fields null + PayG" as the signal that they are migrated; the two do not match. Any change to either definition must change both. Do not rely on order existence or a positive refund; ₹0 orders are created without validation. Treat `sdAmount` 0 from the lookup as possibly a failure, not as "no deposit".
- **Related:** ISS-NBREC-23, ISS-NBREC-143; §11.1.
- **Evidence:** Appendix A.2, ISS-NBREC-71.

### ISS-NBREC-72 — The `addupipage` deeplink switches an active customer to self-drop
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** The chat deeplink `addupipage` opens the UPI screen with `selfDrop = canRenew`, where canRenew is true for ACTIVE or GRACE, and only when deposit ≠ 0, a pickup exists and no UPI ID exists. Every other entry passes an explicit choice (false from the pickup flow, summary and chat CTA; true only after the customer confirms self-drop). The screen passes the flag through to the save call. With an existing CREATED order, the customer profile service sets self-drop on, sets the pickup charge to 0 and raises the refund by that charge, while a CSP pickup already exists (it was the deeplink's precondition). Expired customers get `selfDrop=false`, which is correct. Whether this is intended is UNKNOWN.
- **Where it bites:** The customer app `addupipage` deeplink; the order's self-drop flag, pickup charge and refund; the CSP pickup task, which still exists.
- **Impact:** An ACTIVE or GRACE customer with an open pickup who adds a UPI ID via the deeplink is silently switched to self-drop: the pickup charge is waived while a CSP still does the pickup, and self-drop messages may be shown for a pickup the customer did not choose.
- **Do not compound:** Do not use the order's self-drop flag as the customer's choice for orders updated via this deeplink. Do not add new entry points to the UPI screen that derive self-drop from customer status; pass the explicit choice. Any change to self-drop semantics must account for orders flipped this way. Do not assume the pickup charge is deducted whenever a CSP pickup exists.
- **Related:** ISS-NBREC-30, ISS-NBREC-80; §19 Q32.
- **Evidence:** Appendix A.2, ISS-NBREC-72.

### ISS-NBREC-73 — A plan-inactive cancel says "cancelled" and cancels nothing
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** When a customer cancels a pickup and customer-java decides the plan is inactive, nothing is cancelled. The only precondition is an open legacy `ROUTER_PICKUP` record. On the inactive branch customer-java skips the CSP cancel-deactivation, the order close and the legacy close, fires only `cancel_netbox_pickup_plan_inactive`, and still answers SUCCESS ("Device pickup cancelled successfully", cancelled true). Its comment says an inactive plan has "no pending deactivation, order, or ticket to unwind"; that is false, because the precondition guarantees an open legacy record and every pickup created here also moved the connection to PENDING_DEACTIVATION and started the custody and TAS chain. The plan-active check also returns "inactive" on any lookup error or missing plan, so a customer with a live plan lands here when the lookup fails. The app shows the cancel row whenever the order is CREATED, with no plan check. Whether the workflow copy tells the customer to recharge to cancel is UNKNOWN; the chat mapping names that variant `RECHARGE_TO_CANCEL`.
- **Where it bites:** customer-java's cancel endpoint, called from Manage and the chat cancel CTA. Left open: the legacy record, the order, the PENDING_DEACTIVATION connection, custody CUSTOMER_RECOVERY_PENDING and the TAS task.
- **Impact:** The customer is told the pickup is cancelled, but the CSP pickup, the deactivation and the order continue. The legacy record stays open, so the customer's state stays "pickup pending". A lookup failure turns an active-plan cancel into this no-op.
- **Do not compound:** Do not treat a SUCCESS response or "cancelled true" from the cancel endpoint as proof anything was unwound; only the order-closed, legacy-close-queued and new-state fields say that. Do not reuse the plan-active check as an authoritative plan state; it fails to "inactive". Any design for inactive-plan cancellation must say what happens to the deactivation, the custody and TAS records, the order and the legacy record, or reject the cancel with a failure.
- **Related:** ISS-NBREC-74; §7 step 5; §19 Q15.
- **Evidence:** Appendix A.2, ISS-NBREC-73.

### ISS-NBREC-74 — Every cancel failure returns HTTP 200, and the app treats it as success
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** customer-java wraps every response in HTTP 200, so cancel failures go out as 200 with a FAILURE body: "No open device pickup found to cancel", "Failed to cancel deactivation with CSP: …", "Customer not found". The app never reads the body status: it counts any 2xx as success, clears its cached order status (hiding the cancel row), re-reads customer status and fires `CANCEL_RETURN_NETBOX_SUCCESS`; the chat path also saves the reply. Triggers: (a) the CSP cancel-deactivation throws; (b) no open legacy record exists, including when the legacy lookup throws (it returns null); (c) the plan-inactive no-op in ISS-NBREC-73, where the server itself says SUCCESS. The app's eligibility (order CREATED) and the server's (open legacy record) are different records, so (b) can happen with healthy services.
- **Where it bites:** The Manage "cancel return" row and the chat cancel CTA; the analytics event `CANCEL_RETURN_NETBOX_SUCCESS`; the cached order status.
- **Impact:** The customer sees the cancel succeed and the row disappear, but the deactivation, the CSP pickup and the order stay open; a CSP may still come to collect the Netbox. With the row gone, the customer cannot retry until it reappears. The analytics event overcounts cancellations.
- **Do not compound:** Do not use HTTP 2xx from any customer-java endpoint as success; read the body status (0 success, 1 failure). Do not use `CANCEL_RETURN_NETBOX_SUCCESS` as a count of cancelled pickups. Do not assume the app's and the server's cancel eligibility match. Any change to the cancel response must also change the app repository call and both callers.
- **Related:** ISS-NBREC-73, ISS-NBREC-67.
- **Evidence:** Appendix A.2, ISS-NBREC-74.

### ISS-NBREC-75 — The legacy pickup record and the NBREC chain are never reconciled
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** One pickup call writes to two unlinked systems. It queues the legacy pickup request, and the legacy ticket service opens a `ROUTER_PICKUP` record assigned to the CSP and sends a create-task message to the legacy task queue. It also sends the deactivation to Connection Lifecycle, and, if asked, creates an order. On the CSP side, the deactivation leads to custody recovery and a TAS task; that chain is event-linked and reconciles within itself (a rescue cancels the TAS task). The gap is between the legacy record and the NBREC chain, bridged only partly: (1) an active-plan cancel closes the deactivation, the order and the legacy record; (2) a recharge closes the legacy record; (3) NBREC completion (ProcessRouterPicked) frees the Netbox, sets REMOVED and updates the order, but never closes the legacy record or its task; (4) a plan-inactive cancel closes nothing. The partner-slot record is not created at trigger time. The customer's state comes from the open legacy record; the CSP sees the TAS task.
- **Where it bites:** customer-java's pickup routine; the legacy `ticket` queue; Connection Lifecycle, Asset Custody and TAS; the order; customer state; the NBREC completion callback.
- **Impact:** The legacy record and the TAS task can disagree (NBREC confirms while the legacy record and task stay OPEN, or the legacy record closes while the TAS task stays live), and customer state, chat routing and the cancel check follow one record while the CSP follows the other.
- **Do not compound:** Do not treat the legacy record and the TAS task as the same pickup or as kept in sync. Any new pickup action (cancel, reschedule, complete) must name every record it closes: legacy record, legacy task, order, connection and custody/TAS. Do not use the legacy record as the CSP-side truth, or the TAS task as the customer-side truth. Do not assume ProcessRouterPicked closes the legacy record.
- **Related:** ISS-NBREC-76, ISS-NBREC-77, ISS-NBREC-78; §16.
- **Evidence:** Appendix A.2, ISS-NBREC-75.

### ISS-NBREC-77 — The two Hub pickup screens act on different records
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** Hub "Pickup Tickets" lists and approves or rejects partner-slot router-verification rows (keyed by legacy task id), and partner-slot pushes the result to the legacy task service. Hub "Netbox Pickup Tickets" goes through the gateway to the TAS task. Neither backend calls the other, so approving on one screen has no effect on the other screen's record. Whether the same pickup appears on both depends on whether the legacy chain is live (ISS-NBREC-76).
- **Where it bites:** The two Wiom Hub pickup screens; the Wiom Ops team approving photos.
- **Impact:** The Wiom Ops team may approve on one screen and expect it done, while the other record stays PENDING: either the legacy task never closes, or the TAS task never reaches recovery confirmation, stalling custody and Compensation.
- **Do not compound:** Do not treat an approval on either Hub screen as the approval of "the pickup"; each closes only its own record. Do not add features to one screen assuming they reach the other's backend. A design that merges or retires a screen must name which backend becomes authoritative and migrate the other's pending rows.
- **Related:** ISS-NBREC-75, ISS-NBREC-76; §8.
- **Evidence:** Appendix A.2, ISS-NBREC-77.

### ISS-NBREC-78 — inventory-service and Asset Custody keep separate Netbox ledgers
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** inventory-service keeps its own Netbox status (INSTALLED → TO_BE_PICKED_UP → IDLE/LOST/INSTALLED, plus IN_WAREHOUSE). Only two readable paths change it on pickup: a RabbitMQ queue (routing key `router_pickup`) carrying legacy task states, whose publisher (the legacy task service) is not readable; and a manual RA return that sets IN_WAREHOUSE. inventory-service has no reference to Asset Custody, and Asset Custody, TAS and the gateway do not call inventory-service. NBREC completion goes to a legacy remote "mark free", not to inventory-service. An NBREC-only pickup therefore never changes the inventory-service status. The consumer also logs and drops unknown states and errors, with no dead-letter queue.
- **Where it bites:** inventory-service Netbox status and CSP inventory counts (which count TO_BE_PICKED_UP as pickups), against Asset Custody status.
- **Impact:** The two ledgers diverge: custody can show a Netbox recovered (IDLE) while inventory-service still shows it INSTALLED or TO_BE_PICKED_UP, or the reverse. CSP inventory counts and limits read from inventory-service are then wrong.
- **Do not compound:** Do not read inventory-service status as the truth for NBREC pickup state, or Asset Custody as the truth for warehouse stock; neither updates the other. Any pickup redesign that should move warehouse or CSP inventory must write inventory-service explicitly. Do not assume the `router_pickup` feed is live; its producer is not readable. customer-java's `GetCustomerStatus` does not read inventory-service: its "detached" test is the legacy remote-service NAS lookup, so writing inventory-service does not change what that status reports (§7 step 4). Do not assume custody's DEPLOYED Netbox matches inventory-service's or customer-java's: legacy swaps update only those two (→ ISS-NBREC-195).
- **Related:** ISS-NBREC-75, ISS-NBREC-79, ISS-NBREC-88, ISS-NBREC-147, ISS-NBREC-195; §10; §16.6.
- **Evidence:** Appendix A.2, ISS-NBREC-78.

### ISS-NBREC-80 — Self-drop never reaches the CSP platform, and the drop-off address is the CSP's
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** When a customer picks self-drop, the self-drop flag only waives the pickup charge and picks the self-drop message. (a) With no open order, the customer profile service calls customer-java's T-D endpoint with the account id only, which sends the deactivation, and the chain creates a TAS pickup task for the CSP. (b) With an open order, toggling self-drop only updates the order row and notifies nothing. The CSP platform has no self-drop concept anywhere. App copy tells the customer to return the Netbox to a "Wiom Care Center", but the order stores the CSP's address and mobile; no care-centre address exists in code. That address comes from the legacy partner-service (not readable; prod base URL `partner-service.i2e1.in`), keyed by the customer's partner account id: a free-text address and a mobile number, with no geolocation and no opening hours, and the map link is always empty.
- **Where it bites:** The customer app recovery sheet; the order's self-drop flag, pickup charge and stored CSP address; the CSP pickup task; a CSP field visit.
- **Impact:** A CSP gets a pickup task, and may visit, for a customer told to drop the Netbox off themselves, whose pickup charge was waived. The customer is pointed at a "Wiom Care Center" the system does not model, while the stored drop-off address is the CSP's. Where a self-dropped Netbox is received, and how custody closes, is unclear in code.
- **Do not compound:** Do not assume the CSP platform knows whether a pickup is self-drop; any self-drop-aware CSP behaviour needs a new field carried from the customer profile service through customer-java to Connection Lifecycle, Asset Custody and TAS. Do not use the order's stored CSP address as a drop-off location. Do not reuse the "Wiom Care Center" copy as if a care-centre entity exists. Changing self-drop on an existing order notifies nothing downstream; any change must add that.
- **Related:** ISS-NBREC-142, ISS-NBREC-30; §19 Q14.
- **Evidence:** Appendix A.2, ISS-NBREC-80.

### ISS-NBREC-81 — System-raised pickups are recorded as customer requests
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** Every pickup created through customer-java's routine, including those raised by R15, R25 and the customer profile service, sends the deactivation with source `CUSTOMER_APP` and reason `USER_DEACTIVATION_REQUEST`. Both Connection Lifecycle deactivation endpoints (customer-keyed and connection-keyed) store `USER_DEACTIVATION_REQUEST` and the initiator "USER_INITIATED" whatever the payload says; the emitted `CL_DEACTIVATION_INITIATED` carries the payload's own reason, so only the stored, rescue-gating value is hard-coded. The connection-keyed endpoint also accepts only source `CUSTOMER_APP`. So in Connection Lifecycle R15 and R25 pickups are indistinguishable from a customer asking to leave. Because the stored reason is `USER_DEACTIVATION_REQUEST`, these connections pass the admin-cancel and rescue-eligibility checks. A customer-java comment saying system-raised pickups are rejected with 422 can never trigger for them.
- **Where it bites:** The connection's deactivation reason and history; the `CL_DEACTIVATION_INITIATED` payload; the customer cancel flow; CAEO rescue; any churn reporting that splits voluntary from system.
- **Impact:** Analytics and the Wiom Ops team read system timeline pickups (non-payment) as customer-requested. Customers can cancel, and CAEO can rescue, pickups that were system-raised.
- **Do not compound:** Do not use the connection's deactivation reason, source or initiator to tell customer-initiated from system-initiated pickups. Do not rely on the "system reason not cancellable" 422 to block cancelling R15/R25 pickups. A fix needs both sides: customer-java must send a distinct reason, and Connection Lifecycle must store it instead of the hard-coded value. A connection-keyed request is not a ready-made route for a Wiom CX or Hub reason: it rejects any source other than `CUSTOMER_APP`. Any new system reason must be reviewed against the rescue-eligible list and the cancel check.
- **Related:** ISS-NBREC-07, ISS-NBREC-83; §11.3; §19 Q13.
- **Evidence:** Appendix A.2, ISS-NBREC-81.

### ISS-NBREC-82 — R15 sends the pickup and the deactivation twice for customers with a deposit
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** When R15 (or R25) fires for a customer who is not PAID, has a deposit (or the migrated flag) and has no open order, customer-java first calls the customer profile service, which synchronously calls customer-java's T-D endpoint; that sends one legacy pickup request and one deactivation. Control returns to R15, which sends its own legacy pickup request and a second deactivation with a fresh event id. Connection Lifecycle's dedup is by event id, so it does not catch this; the connection is already PENDING_DEACTIVATION, the state machine rejects the move, and customer-java logs the failure as an error. The legacy duplicate is caught only by the legacy ticket service's check-then-insert per NAS, which works only if the first message is saved before the second is processed (a duplicate record under concurrency is SUSPECTED).
- **Where it bites:** customer-java R15/R25; the legacy queue and records; Connection Lifecycle deactivation requests; customer-java error logs.
- **Impact:** Every first-time pickup for a customer with a deposit produces two legacy requests and two deactivation calls; one deactivation always fails with an error log, hiding real failures in noise. No second CSP task is created.
- **Do not compound:** Do not add another side effect to the pickup routine or to recovery initiation without accounting for both running in the same R15/R25 call. Do not treat a deactivation error in customer-java logs as a failed pickup; for customers with a deposit it is the expected second call. Do not rely on legacy record uniqueness per NAS; it is check-then-insert. If the call graph changes, the legacy request and the deactivation must still be sent exactly once.
- **Related:** ISS-NBREC-31, ISS-NBREC-67; §3.3.
- **Evidence:** Appendix A.2, ISS-NBREC-82.

### ISS-NBREC-84 — When R15 fires on an error, the legacy record is missing but the CSP pickup goes ahead
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** customer-java adds the NAS id to the legacy pickup request only if the WG policy data contains it, and that data has the NAS id only when the WG calculation succeeds. Every `REMOVED` path empties it, so the NAS id is missing in exactly the error cases where R15 fires (ISS-NBREC-83). The legacy ticket service then logs an error and acknowledges, and creates no record. The deactivation is keyed on the customer account, not the NAS, and is sent anyway, so Connection Lifecycle, custody and TAS start an NBREC pickup. customer-java's cancel requires an OPEN legacy record, so the customer cannot cancel, and the legacy refund trigger (on record close) never fires. A second refund trigger exists (ProcessRouterPicked), but its caller is UNKNOWN and it needs the NAS id.
- **Where it bites:** R15/R25 pickups for REMOVED or errored customers; the legacy queue; the CSP pickup task; the customer cancel API; the refund trigger.
- **Impact:** The CSP platform runs a pickup while the legacy side has no record. The customer sees no pickup and cannot cancel ("No open device pickup found to cancel"). The refund never triggers. Legacy record counts undercount pickups.
- **Do not compound:** Do not use the presence of a legacy record as the signal that a pickup or deactivation is in progress; Connection Lifecycle state or the TAS task is the authority. Do not gate customer cancel, status or refund logic only on the legacy record. Any change that makes the deactivation depend on legacy record creation, or the reverse, must handle the missing-NAS case on both sides. Do not count NBREC volume from legacy records.
- **Related:** ISS-NBREC-83, ISS-NBREC-27, ISS-NBREC-75.
- **Evidence:** Appendix A.2, ISS-NBREC-84.

### ISS-NBREC-85 — The self-drop card promises a full refund, but the late fee is still deducted
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** The self-drop card shows the full deposit labelled "Full security refund", and the self-drop sheet says "Full ₹{SD} is refunded when the Net-Box is returned". The payout is deposit minus late fee: self-drop removes only the pickup charge. Until a UPI ID is submitted, the late fee keeps stepping up by tier. The app model has no late-fee field, so the app cannot show the deduction. It fires for any self-drop customer whose order reaches a tier with a non-zero fee; tier values are polygon config rows with no seed data.
- **Where it bites:** The customer app self-drop card and sheet; the order's late fee, charges and refund; the UPI payout.
- **Impact:** Self-drop customers are told they will get the full deposit and receive less, with no explanation. Expect complaints and disputes.
- **Do not compound:** Do not use the deposit amount the app receives as the refund amount; the real amount is the order's refund, which can change until a UPI ID is submitted. Any copy that promises a refund must come from a backend field that includes the late fee; adding the late fee or refund to the details response is a prerequisite. Do not assume self-drop is fee-free. The late fee freezes once the UPI ID is submitted.
- **Related:** ISS-NBREC-86; §7.
- **Evidence:** Appendix A.2, ISS-NBREC-85.

### ISS-NBREC-86 — The pickup summary screen shows an invented late charge and the wrong refund
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** The customer profile service sends a field named "total pickup charge" that is really deposit − pickup charge (the net refund before late fee). The summary screen treats it as total charges: late charge = that − pickup (deposit − 2 × pickup) and refund = deposit − that (= pickup). With deposit ₹500 and pickup ₹100 the screen shows a ₹300 late charge, a ₹100 pickup charge and a ₹100 refund; the backend pays ₹400 less any real late fee. With pickup 0 it shows a late charge equal to the whole deposit and a ₹0 refund. The real late fee is never shown. The pickup sheet on the recovery screen computes deposit − pickup (₹400), so the two surfaces also disagree. The summary is reached from chat.
- **Where it bites:** The customer app pickup summary (from chat) against the recovery-screen pickup sheet; the details API; the UPI payout.
- **Impact:** Every customer who opens the summary sees a wrong breakdown, which can push them away from pickup or into disputes. Because it is a formula error, it fires for every customer with a deposit.
- **Do not compound:** Do not read that field as "total charges"; it is a net amount with no late fee. Do not derive a late charge on the client from these fields. Any fix must change the backend field (or add explicit late fee, total charges and refund) and both app screens together. Do not copy this arithmetic into new surfaces.
- **Related:** ISS-NBREC-85.
- **Evidence:** Appendix A.2, ISS-NBREC-86.

### ISS-NBREC-87 — The CSP is told a refund is scheduled when it may go to manual review
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** Before confirming a LOST Netbox as found, Asset Custody reads the collection status from Payment Settlement and sets the reversal kind to `CREDIT_SCHEDULED` whenever the status is SETTLED or anything was recovered. On `CREDIT_SCHEDULED`, notification sends a "refund scheduled" push and picks the pocket from `lost_reason` alone (`NOT_RECOVERED_FROM_CUSTOMER` → SD push, else wallet push). Payment Settlement handles the reconfirm independently: a due whose source is not WALLET, LOSS_EXCESS or SD (FUTURE_PAYOUT, PAYOUT, null) goes to `MANUAL_REVIEW_REQUIRED` and no money moves. Reconciliation stamps FUTURE_PAYOUT when a payout reservation settled the due, and a partly recovered due stays PENDING with no source, so both reach that branch. The pocket Payment Settlement actually uses is not used to choose the push.
- **Where it bites:** Asset Custody confirm of a LOST Netbox; the CSP refund pushes; the due's manual-review status.
- **Impact:** CSPs whose charge came from a future payout, or was partly collected before a source was stamped, are told a refund is scheduled to a named pocket; no credit happens until finance resolves the review, and the pocket named can be wrong.
- **Do not compound:** Do not treat `CREDIT_SCHEDULED` or the "refund scheduled" push as evidence that money will move; only Payment Settlement's reconfirm outcome proves a refund. Do not use `lost_reason` as the refund destination; the destination is the due's settlement source. Any change to refund messaging must take the outcome Payment Settlement decided, and handle manual review as a distinct, CSP-visible state.
- **Related:** ISS-NBREC-15, ISS-NBREC-16, ISS-NBREC-132; §14.1.
- **Evidence:** Appendix A.2, ISS-NBREC-87.

### ISS-NBREC-88 — An unpaid customer can be shown "refund completed" and blocked from recharging
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** customer-java's `GetCustomerStatus` treats a NAS that the legacy remote-service lookup (`remote.i2e1.in`; not inventory-service) does not return as detached; a lookup error counts as attached. For a detached Netbox, an order status of null or CLOSED maps to `ROUTER_REFUND_ORDER_COMPLETED`. A genuinely paid refund is reported separately (SUCCESSFUL → COMPLETED; CLOSED passes through as "CLOSED"). What writes CLOSED, and on which business event, is UNKNOWN from these repos. The order status is also null when no order exists and whenever the profile-service call fails (the error is swallowed). An unresolvable NAS id also returns COMPLETED. The app does not literally say "refund completed": on this status it puts the customer in a terminal state. The chat sticky says "Service suspended", the plan CTA fires "recharge service not available" instead of opening plans, and Manage hides AutoPay, coupons, SSID/password and "Return router".
- **Where it bites:** customer-java `GetCustomerStatus`; the customer app chat sticky, plan CTA and Manage screen.
- **Impact:** A customer who never received a refund can be shown as finished and service-stopped, blocked from recharging in the app, and left with no way to start a return. A transient profile-service error can cause this on its own when the NAS lookup also returns nothing.
- **Do not compound:** Do not use `ROUTER_REFUND_ORDER_COMPLETED` as proof a refund was paid; only order status SUCCESSFUL proves that. Do not reuse the "null or CLOSED → COMPLETED" collapse for new states. Any new terminal or recharge-blocking gate must tell "no order", "order CLOSED" and "lookup failed" apart from "refund SUCCESSFUL". Do not assume CLOSED means forfeited.
- **Related:** ISS-NBREC-147, ISS-NBREC-26; §7 step 4.
- **Evidence:** Appendix A.2, ISS-NBREC-88.

### ISS-NBREC-89 — The ₹50 reward disappears from the screen at day 7 but is paid until day 30
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | NEEDS-PROD-DATA |

- **What happens:** The gateway nulls the reward display once now is past the task's `deadline_at`, which is TAS's recovery start + `recovery-window-days` (bound with no fallback; field default 7). TAS's recovery start is the `entered_at` on `DEVICE_ENTERED_CUSTOMER_RECOVERY`, Asset Custody's processing time, not custody's own `recovery_pending_since` (the `CL_DEACTIVATION_INITIATED` time). Compensation still pays the payout if confirmation is within `recovery-max-window-days` (30, code default) of entering recovery. The two windows also start from different timestamps. If the CSP confirms after `deadline_at` but inside the Compensation window, the reward line has gone but the payout is still credited.
- **Where it bites:** The CSP app detail and home reward display; the task's `deadline_at`; Compensation's payout gate. A second surface, the Netbox tab's Netbox detail, promises the same reward on a different window (TAS `deadline_at` only while the task is actionable, otherwise custody's recovery start + a hard-coded 30 days), so the two can contradict each other (→ ISS-NBREC-199).
- **Impact:** CSPs lose the incentive cue for most of the window in which they can still earn it, which likely reduces late recoveries. The gap depends on prod `RECOVERY_WINDOW_DAYS` and any Compensation override.
- **Do not compound:** Do not use `deadline_at`, or the presence of the reward display, as the signal that the payout is no longer earnable; eligibility is Compensation's window from the entry time. Any change to either window must change the other, or the display must read Compensation's window. Any display-window change must cover both reward surfaces (the home and pickup-detail enricher and the Netbox-tab device detail) and replace the gateway's hard-coded 30 with Compensation's parameter. Do not assume the recovery window is 7 in prod.
- **Related:** ISS-NBREC-47, ISS-NBREC-198, ISS-NBREC-199; §19 Q24.
- **Evidence:** Appendix A.2, ISS-NBREC-89.

### ISS-NBREC-90 — The home card tells the CSP to assign pickups they already own
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** TAS creates tasks as `SELF` with no member id, and an explicit SELF assignment also stores no member id; TAS's own code calls that "unassigned". The gateway's card composer counts any PENDING_PICKUP task that is not delegated and has no member id as "unassigned" ("assign {count} pickups today / first in N days"), so its "self" buckets for PENDING_PICKUP can never be reached. Every self-owned pending pickup, even one the CSP explicitly took, is counted as "assign". The CSP app's detail screen maps `SELF` to "self", so it shows the task as the CSP's own.
- **Where it bites:** The CSP home feed group card against the task detail screen.
- **Impact:** The home card tells the CSP to assign pickups they already own; their "complete today" work is labelled as an assignment chore, and the card contradicts the detail screen.
- **Do not compound:** Do not use "no member id" as the signal for unassigned; in TAS, SELF always has no member id. There is no distinct UNASSIGNED state; if the product needs one, it must be added to TAS and to the composer together. In TAS a new assignee value needs the column's CHECK constraint, the seeded assignee-type reference table and the column default (`SELF`) changed together. Do not build new card lines or metrics on the composer's "unassigned" buckets.
- **Related:** ISS-NBREC-101; §5.1.
- **Evidence:** Appendix A.2, ISS-NBREC-90.

### ISS-NBREC-91 — The home card tells a finally rejected CSP to resend photos
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** After the last attempt is rejected, TAS moves the task back to IN_PROGRESS with verification REJECTED, reason `VERIFICATION_REJECTED_FINAL` and not CSP-actionable, and keeps it open. The gateway's card composer checks only "verification REJECTED" and puts it in the top bucket "{count} पिकअप की फोटो फिर भेजें" (resend photos for {count} pickups), without checking the reason, actionability or attempts. The detail screen does it right (final banner, no resubmit), and TAS refuses a resubmit. Because this is the top bucket and the task stays open until something else closes it, one exhausted pickup holds the group line on "resend photos" and hides lower buckets (overdue, assign today) for the whole group.
- **Where it bites:** The CSP home group card against the detail screen; tasks with `VERIFICATION_REJECTED_FINAL`.
- **Impact:** The CSP is told to resend photos the system will refuse, opens the task and finds no next step, while the card hides the real priority work for as long as the exhausted task stays open.
- **Do not compound:** Do not use "verification REJECTED" alone to mean "CSP must resubmit"; tell retry and final apart by reason code, actionability or attempts. Any change to resubmit rules must change the card bucket rule, the detail screen and TAS's allowed actions together. Do not assume the top card line reflects actionable work.
- **Related:** ISS-NBREC-03; §5.1.
- **Evidence:** Appendix A.2, ISS-NBREC-91.

### ISS-NBREC-92 — A FAILED pickup opens as "status unknown" with live buttons that all fail
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** When custody declares the Netbox LOST (`NOT_RECOVERED_FROM_CUSTOMER`), TAS moves the task to terminal FAILED. The gateway passes FAILED through unchanged (COMPLETED becomes RESOLVED). The app's list of passive states omits FAILED, so opening a FAILED pickup shows: (a) the fallback banner "स्थिति अज्ञात" (status unknown) / "डिवाइस लेकर आना है" (Netbox to be brought back); (b) the deadline; (c) the button bar with "टीम मेम्बर चुनें" (choose a team member) or "पिकअप शुरू करें" (start pickup); (d) the overflow "Ticket resolve करें". Every action fails in TAS with a terminal-state error ("start" goes to photo submit, which fails). FAILED pickups are reachable because closed members stay listed in the group while it has an open member.
- **Where it bites:** The CSP app detail screen for a `NETBOX_PICKUP` in FAILED, opened from the group list.
- **Impact:** A CSP whose pickup ended in a LOST (which can carry a ₹200 deduction) is told the status is unknown and the Netbox still has to be brought back, and is offered buttons that all fail. They are never told the task failed.
- **Do not compound:** Do not assume every terminal state is handled by the app; FAILED reaches it raw. Any new terminal or display state must be added to the app's passive states, banner, overflow and executor rules together. Do not use "button visible" as evidence that an action is allowed; use TAS's allowed actions and terminal flag. Do not design FAILED copy assuming a FAILED label already exists.
- **Related:** ISS-NBREC-99; §5.2.
- **Evidence:** Appendix A.2, ISS-NBREC-92.

### ISS-NBREC-93 — "Send back to Wiom" is hidden on delegated and overdue pickups
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** The overflow item "wiom को वापस भेजें" (report unable) appears only when the app's current state is exactly PENDING_PICKUP or IN_PROGRESS. That field holds the gateway's display state, which rewrites a Technician assignment to DELEGATED_NOT_STARTED, DELEGATED_IN_PROGRESS or DELEGATED_OVERDUE, and an overdue IN_PROGRESS self task to PICKUP_OVERDUE. In all four the item is hidden. TAS accepts report-unable for any non-terminal task whose raw state is PENDING_PICKUP or IN_PROGRESS, with no assignee or threshold check, and lists it in allowed actions. This item is the only entry to the sheet; the in-body link is not wired.
- **Where it bites:** The CSP app detail overflow for delegated tasks and overdue IN_PROGRESS self tasks.
- **Impact:** Once a pickup is delegated or overdue, which is when the CSP most often finds it cannot be recovered, the CSP cannot hand it back in the app. The task stays open and counts against them until the custody LOST.
- **Do not compound:** Do not gate NBREC actions on the gateway's display states; gate on TAS allowed actions or the raw state. Any new display state must be checked against every app action gate. Do not assume report-unable is unavailable to delegated or overdue tasks at the backend; it is available.
- **Related:** ISS-NBREC-99; §5.2.
- **Evidence:** Appendix A.2, ISS-NBREC-93.

### ISS-NBREC-110 — The pickup trigger and the displayed grace window use different numbers
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | NEEDS-PROD-DATA |

- **What happens:** The pickup trigger (R15 → the pickup routine) is scheduled at a hard-coded plan end + 15 days on every recharge, and R11 reschedules R15 at a hard-coded now + 4 days. The per-plan `router_pickup_days_after_expiry` (fallback constant 15) is read only by the customer status (grace vs post-grace) and by the grace days shown to clients. If a plan's value is not 15, the customer's displayed grace window and status disagree with when the pickup is raised.
- **Where it bites:** customer-java recharge → R11/R15 scheduling feeding the pickup, against the customer status and grace APIs used by the app.
- **Impact:** Example: a plan set to 30 days. The customer is told they are in GRACE until day 30, but on day 15 the pickup is created and NBREC starts. With a value below 15, the app shows grace ended while no pickup happens until day 15. The column has no seed data, so only prod plan data shows whether any plan differs from 15.
- **Do not compound:** Do not treat `routerPickupDaysAfterExpiry` as the pickup trigger offset; changing it does not move R15. Do not describe R15 as plan-configurable. Any change to the grace or pickup window must change the R15 schedule, the R11 reschedule and the per-plan value together. Query prod plan data for values other than 15 before relying on either number.
- **Related:** ISS-NBREC-147; §3.3; §19 Q44.
- **Evidence:** Appendix A.2, ISS-NBREC-110.

### ISS-NBREC-112 — A Blocked-pickup correction that raises no task only logs a warning
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** After a Blocked-pickup confirm, Asset Custody moves the Netbox to CUSTOMER_RECOVERY_PENDING and emits `DEVICE_ENTERED_CUSTOMER_RECOVERY` so TAS creates a task. It schedules one result-check timer after `blocked-pickup-correction-window-minutes`. When that fires (or someone polls the result) and TAS has no task, the result is `CORRECTED_BUT_NOT_RAISED`, and the only action is a WARN log: no retry, no re-emit, no Wiom Ops task, no state change. Confirm also does not schedule the 30-day recovery timer. Triggers: TAS fails to create the task after a confirm (delivery failure, guard error).
- **Where it bites:** Blocked Pickup Recovery after the correction window.
- **Impact:** The Netbox can sit in CUSTOMER_RECOVERY_PENDING with no pickup task, no recovery timeout and nothing escalated in the system. A code comment says routing to support relies on a Datadog alert; whether it exists is UNKNOWN. The Netbox is not collected and the custody and money outcome never resolves.
- **Do not compound:** Do not assume a confirmed correction always yields a pickup task or that `CORRECTED_BUT_NOT_RAISED` is routed anywhere in-system. Do not use that outcome as a stored state; it is recomputed live. Do not assume a corrected Netbox carries the 30-day timeout. Any feature built on Blocked pickup must add a real follow-up (re-emit, Wiom Ops task or timeout) rather than extend the log.
- **Related:** ISS-NBREC-11, ISS-NBREC-157; §11.4; §19 Q42.
- **Evidence:** Appendix A.2, ISS-NBREC-112.

### ISS-NBREC-124 — Top-up requests repeat every cadence with a moving deadline
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** In the Path B collection step, the deposit-minimum check runs **before** the deduction and emits `SD_TOPUP_REQUIRED` whenever balance minus outstanding is below the minimum, even when the all-or-nothing deduction then fails. A failed due rolls to the next cadence date, so the same top-up push fires every cadence. The check reads the wallet's mirrored deposit balance while the deduction reads the deposit ledger; they diverge only if the mirror drifts. A CSP with no wallet record is treated as balance 0: the push fires with a shortfall of minimum + outstanding, the deduction is skipped, the due is not marked as an attempt, and the push repeats every cadence. Each push carries a Top Up Deadline of now + `topup-grace-days`, but the wallet stores only the first deadline; the breach fires against that first deadline, while notification forwards the event's (later) deadline to the CSP.
- **Where it bites:** Path B collection and the Top Up Deadline check; the top-up push.
- **Impact:** CSPs get repeated top-up pushes each cadence for the same unpaid due. Each shows a later deadline than the one enforced, so a CSP who trusts the latest push can be breached before the date shown. CSPs with no wallet record are nagged forever and never charged.
- **Do not compound:** Do not use `SD_TOPUP_REQUIRED` events or their count as a signal of new shortfalls or of a successful deduction. Do not show or reuse the event's Top Up Deadline as the enforced deadline; the stored first deadline is. Any change to top-up timing must change both the emitted payload and the stored deadline. Do not assume every CSP with a Path B due has a wallet record. Read the deposit ledger, not the wallet mirror, when the balance matters.
- **Related:** ISS-NBREC-50; §9.2.
- **Evidence:** Appendix A.2, ISS-NBREC-124.

### ISS-NBREC-128 — An internal-team recovery can start a carry fee on the CSP
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | NEEDS-PROD-DATA |

- **What happens:** A recovery with method `INTERNAL_TEAM` or `INTERNAL_TEAM_DIRECT` sets "CSP never had custody", yet still moves the Netbox CUSTOMER_RECOVERY_PENDING → IDLE under the same CSP, marks it as previously deployed and opens carry-fee tracking. Nothing reads the flag except an episode snapshot and resets, so once grace and cadence pass the Netbox can accrue carry fee against the CSP. The only route for these methods is the internal-recovery endpoint; TAS always sends `CSP_PICKUP`. No caller of internal-recovery exists in any readable repo. Separately, the entry time on the resulting `DEVICE_RECOVERY_CONFIRMED` is always null (ISS-NBREC-47).
- **Where it bites:** Asset Custody IDLE status, carry-fee state and daily accrual; the carry-fee charge; through Payment Settlement, the CSP's wallet debit or liability.
- **Impact:** If the Wiom Ops team uses internal-recovery, the CSP is billed carry fee for a Netbox Wiom's own team holds and the CSP cannot return. Access logs for the endpoint would settle whether it fires.
- **Do not compound:** Do not treat "CSP never had custody" as an exclusion any downstream logic honours; it is write-only today. Do not build an internal-team recovery flow on internal-recovery until carry-fee eligibility excludes that flag, or the Netbox moves out of the CSP's custody. Any eligibility change must be made in both the tracking-open step and the eligibility rule.
- **Related:** ISS-NBREC-55, ISS-NBREC-163, ISS-NBREC-20.
- **Evidence:** Appendix A.2, ISS-NBREC-128.

### ISS-NBREC-141 — The customer refund has no floor or ceiling, so invalid amounts stall the payout
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** The refund is computed as deposit − (late fee + pickup charge unless self-drop) with no floor, on creation and on every recompute (self-drop toggles, late-fee step-ups, waiver). Polygon constrains deposit, pickup charge and late fee only to be ≥ 0, so (top late fee + pickup charge) can exceed the deposit and the result can be negative; it is 0 whenever the deposit is 0. No damage, accessory or partial-return deduction exists. payments-service rejects amounts ≤ 0 and above ₹500 with a 400; the customer profile service then sets FAILED and rethrows inside its transaction, so whether FAILED persists is UNKNOWN without tracing the outer boundary (ISS-NBREC-24 shows it rolls back on the main path).
- **Where it bites:** The refund formula in the customer profile service (create, toggle, late fee, waiver) and payout validation; §9.4.
- **Impact:** No money moves wrongly, because Razorpay is never called, but the refund stalls with no clear terminal state. Customer-facing refund amounts in messages and details can show negative numbers. Damage or partial-return cases cannot be charged at all.
- **Do not compound:** Do not assume the refund amount is a valid payout amount; it can be ≤ 0 and is unbounded above, while payouts accept only (0, 500]. Any change to deposit, pickup charge or late-fee values must keep deposit − (top late fee + pickup charge) > 0 and the refund ≤ ₹500. Do not design damage or partial-return deductions as if a hook exists; adding one must also add a floor and change every place the refund is recomputed. Do not read order FAILED as "rejected by Razorpay"; a validation rejection takes the same path, and that write may roll back.
- **Related:** ISS-NBREC-23, ISS-NBREC-24, ISS-NBREC-170.
- **Evidence:** Appendix A.2, ISS-NBREC-141.

### ISS-NBREC-143 — With no config id, the refund has no deductions or the order has ₹0
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | NEEDS-PROD-DATA |

- **What happens:** On order creation the config (pickup charge and late-fee tiers) is fetched only if the deposit is above 0 **and** a config id exists. Otherwise late fee and pickup charge are 0, the refund is the deposit, and no late-fee events are scheduled; the step-up also refuses when the config id is null, and a self-drop deselect adds back a pickup charge of 0. customer-java returns a null config id in three cases: (a) a non-migrated customer whose stored config id is null; (b) a migrated customer not on an active PayG plan (deposit also 0); (c) a migrated customer whose polygon lookup fails (error swallowed; deposit also 0). In (b) and (c) the order has deposit 0 and refund 0, and the payout of 0 is rejected.
- **Where it bites:** Order creation, the late-fee step-up and the self-drop deselect, fed by customer-java's deposit lookup; §9.4.
- **Impact:** Case (a): Wiom refunds the full deposit with no deductions. Cases (b), (c): a ₹0 order is created, the payout is rejected, and the order stalls. Which case occurs, and how often, needs prod data.
- **Do not compound:** Do not assume every order carries deductions or a config id; a null config id means no late fee ever accrues and the pickup charge is always 0. Do not treat a ₹0 deposit on an order as "the customer paid no deposit"; it can mean the migrated lookup failed or the PayG check returned false. Any rule that adds a deduction or a default config must cover the null-config path in all three places (create, step-up, deselect). Do not rely on a ₹0 order resolving cleanly.
- **Related:** ISS-NBREC-71, ISS-NBREC-140, ISS-NBREC-141.
- **Evidence:** Appendix A.2, ISS-NBREC-143.

### ISS-NBREC-147 — `GetCustomerStatus` returns GRACE forever while the Netbox is attached
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** When the Netbox is still attached and the order status is null, CLOSED, `ROUTER_REFUND_ORDER_CREATED` or `ROUTER_PICKED_BUT_NO_UPI`, `GetCustomerStatus` returns ACTIVE until expiry and GRACE every day after it. It computes the grace end (expiry + `routerPickupDaysAfterExpiry`) and passes it in, but the attached-Netbox branch never reads it; a comment "fall through — today is past grace" marks a branch that can never run. Because null and ROUTER_PICKED_BUT_NO_UPI are in the plan-window set, the later fallbacks that would return `ROUTER_REFUND_ORDER_CREATED` are unreachable for them. Any error or missing plan also returns GRACE.
- **Where it bites:** `GetCustomerStatus`, used by the customer app (renewal, chat sticky state, deeplink gating), for customers past the pickup window who still have the Netbox and no active refund order.
- **Impact:** A customer long past the pickup window keeps seeing the renewable GRACE state and never sees the return-pending state the code was apparently meant to show. Deeplink and Manage gating that use GRACE stay open indefinitely.
- **Do not compound:** Do not use GRACE from `GetCustomerStatus` as evidence the customer is inside the grace or pickup window; read plan expiry and `routerPickupDaysAfterExpiry` yourself, or use the customer-state derivation, which applies the grace days. Do not design flows that expect this status to move an attached customer to a post-grace state. GRACE is also the endpoint's error answer. "Attached" is decided by the legacy remote-service NAS lookup, not inventory-service, so writing inventory-service will not move this status; only the order leaving the plan-window set (for example the `ROUTER_PICKED` close) or the NAS dropping out of that lookup does.
- **Related:** ISS-NBREC-88, ISS-NBREC-110, ISS-NBREC-78; §7 step 4.
- **Evidence:** Appendix A.2, ISS-NBREC-147.

### ISS-NBREC-170 — The Hub hides the late-fee waiver exactly when the fee wipes out the refund
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | NEEDS-PROD-DATA |

- **What happens:** In Hub → Customer → Net Box Return Requests, the whole "A. NET-BOX REFUND DETAILS" block (including "+ Waive Fee", the late fee, UPI status and refund status) renders only when the refund total is above 0. The customer profile service computes that total as deposit − late fee − pickup charge, with no floor, and the late fee is uncapped. So when the late fee (plus pickup charge) reaches the deposit, the total drops to 0 or below and the waiver disappears, exactly when a waiver would restore a refund. The waiver endpoint itself has no such limit (it requires CREATED or ROUTER_PICKED_BUT_NO_UPI, not already waived, and a late fee above 0). Whether a total ≤ 0 occurs depends on prod tier amounts.
- **Where it bites:** The Hub customer return tab (permission `CUSTOMER_MODULE_NET_BOX_RETURN_WAVE_LATE_FEE`); orders in CREATED and ROUTER_PICKED_BUT_NO_UPI; the customer's refund.
- **Impact:** When it fires, the Wiom Ops team cannot waive a late fee from the UI for the customers who most need it, and cannot see the late fee, UPI status or refund status at all. The only workaround is calling the API directly.
- **Do not compound:** Do not use "refund total > 0" as the signal for "there is something to refund or waive"; waiver eligibility is the order status, not-yet-waived and a late fee above 0. Do not assume the refund total is ever non-negative. Any change to late-fee or pickup-charge computation must be checked against this Hub visibility rule.
- **Related:** ISS-NBREC-141, ISS-NBREC-95; §8.
- **Evidence:** Appendix A.2, ISS-NBREC-170.

### ISS-NBREC-176 — Closed pickups age out from their last attention, not their close
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** The v2 home feed keeps a closed pickup only while its `latest_attention_at` is within `pickup-terminal-retention` (30 days). NBREC sets that time only on creation, acknowledge, proof submission, a verification rejection and the URGENT/OVERDUE threshold timers, and the timers need the TAS scheduler, which the prod yml turns off (ISS-NBREC-01). No terminal transition updates it: not report-unable, not the recovery-confirmed command, and not the event-driven COMPLETED, CANCELLED or FAILED, which by design emit no new attention ("terminal suppression"). A pickup whose last attention is 30 or more days old therefore drops out of the group the moment it closes; typical cases are report-unable on a long-open unacknowledged task and a Netbox-tab custody-scan completion of an old task. Otherwise it stays visible for 30 days minus the age of its last attention. In the CSP app, a successful report-unable also removes the card locally before the refresh.
- **Where it bites:** §5.1 Home feed item 2; §5.2 RESOLVED; §5.5; §12 `ES_NBREC_PICKUP_TERMINAL_RETENTION`; ISS-NBREC-160.
- **Impact:** The retention window exists so a CSP can see that a pickup they finished is finished. For old pickups it fails: the card vanishes on close with no trace, and the shortfall is largest for the pickups that took longest. This is one direct cause of a CSP seeing a pickup "just disappear".
- **Do not compound:** Do not lengthen `pickup-terminal-retention` as a fix; it does not change the anchor. Anchor retention on the close time (`updated_at` at the terminal transition, or a new closed-at field), or update the attention time on terminal transitions without breaking the terminal suppression of unseen counts. Do not cite "30 days" as a guaranteed visibility period.
- **Related:** ISS-NBREC-160, ISS-NBREC-01; §5.1; §5.2; §5.5; §12.
- **Evidence:** Appendix A.2, ISS-NBREC-176.

### ISS-NBREC-177 — The Path B Netbox detail never shows the ₹200
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S2 | CONFIRMED-IN-CODE |

- **What happens:** The Netbox-tab detail screen for a LOST Netbox takes `lost_reason` from Asset Custody unchanged. For Path B (both report-unable and the 30-day sweep) Asset Custody writes only `NOT_RECOVERED_FROM_CUSTOMER`. The CSP app shows the "नेटबॉक्स पिकअप नहीं कर पाए / {amount} सिक्योरिटी डिपॉज़िट से काटा गया" (couldn't pick up the Netbox / {amount} deducted from Security Deposit) banner and guidance only when `lost_reason` is "PICKUP_FAILED", which is never written. The app treats "settled" as `REVERT_CONDITION` being absent; the gateway always offers `REVERT_CONDITION` for LOST and removes it only when a loss is settled, a check that excludes Path B. The deduction date is looked up only in PENDING `CUSTODY_LOSS` dues, so it is always empty for a `CUSTOMER_NONRECOVERY` due. Every Path B Netbox therefore shows the amber "नेटबॉक्स गुम मार्क किया गया" (Netbox has been marked lost) banner with no amount and no date, before and after the ₹200 is taken. It also keeps a "मिल गया" (found it) revert that Asset Custody rejects (guard GUARD-03) once the due is SETTLED; Payment Settlement's collection status does not distinguish categories.
- **Where it bites:** §5.6 Netbox detail for a LOST Netbox; §9.2 What the CSP sees; ISS-NBREC-167(b).
- **Impact:** The one per-Netbox record a CSP can open never says a ₹200 Security Deposit deduction is coming or has been taken. It shows a pending-style banner indefinitely and offers a revert that fails after collection.
- **Do not compound:** Do not key Path B UI on `PICKUP_FAILED`; key it on `NOT_RECOVERED_FROM_CUSTOMER`, and look up `CUSTOMER_NONRECOVERY` dues for the date and the settled state. Do not use the presence of `REVERT_CONDITION` as a settled signal for Path B. Do not rely on the gateway comment that "Path B already has its own settled signal via `sd_deduction_display`": the app reads that field only in the `PICKUP_FAILED` branch and on the CUSTOMER_RECOVERY_PENDING card.
- **Related:** ISS-NBREC-167, ISS-NBREC-54; §5.6; §9.2; §13.2.
- **Evidence:** Appendix A.2, ISS-NBREC-177.

### ISS-NBREC-180 — A paid recharge can be dropped or misrouted before it can rescue the pickup
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** The recharge → rescue chain starts earlier than CAEO. customer-java's legacy RabbitMQ message `RENEWAL_CAPTURE_PAYMENT` (routing key `successful.customer.recharge`) reaches csp-bridge, which calls CRV's payment-confirmed endpoint synchronously. CRV looks up the customer's connections in Connection Lifecycle, ordered newest first, takes the first row whatever its state, and emits `CUSTOMER_RECHARGE_CONFIRMED` for that connection. CAEO emits `CAEO_RESCUE_INTENT` only if its record for that connection exists, its stored entitlement is not newer (staleness guard), it has recorded the connection as PENDING_DEACTIVATION, and it is not CLOSED. Break points: (a) a CRV 4xx is caught by csp-bridge, logged "skipping retry", and the message acknowledged; that covers 422 (no Connection Lifecycle connection) and 400 (missing customer id, amount, entitlement start or end, or payment reference; start ≥ end; any other guard). (b) A customer with a newer connection than the one in recovery has the recharge applied to the newer one, so no rescue fires. (c) The CAEO no-op cases. A CRV 503 is not caught, so the message binder's default retry applies. No dead-letter queue is configured in csp-bridge.
- **Where it bites:** §11.3 Cancellation and rescue; §15 Events; the CSP's ₹200 exposure.
- **Impact:** A customer who pays during recovery can get no rescue. The pickup stays open, the Netbox can go LOST with ₹200 charged to the CSP, and nothing records that a paid recharge was dropped beyond a WARN log. How often this happens (bad payloads, customers with several connections) is NEEDS-PROD-DATA (§19 Q54).
- **Do not compound:** Do not assume every paid recharge reaches CAEO, or reaches it for the connection under recovery. Count CRV rejections and newest-connection mismatches in any "missed rescue" analysis. Any fix should retry or dead-letter CRV 4xx in csp-bridge and target the PENDING_DEACTIVATION connection rather than the newest one.
- **Related:** ISS-NBREC-54, ISS-NBREC-108, ISS-NBREC-83, ISS-NBREC-79; §11.3; §15; §19 Q54.
- **Evidence:** Appendix A.2, ISS-NBREC-180.

### ISS-NBREC-181 — A failed scan confirmation is shown as success
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** In the live OCR scan route, the recovery-confirmed call throws only for HTTP 403 and 409. Every other failure (other 4xx, 5xx, network or timeout) is caught inside the app's data layer and returned as a failure result. The scan screen's logic ignores that result, logs the analytics event `DEVICE_RECOVERY_CONFIRMED` and moves to success, which opens the scan-success sheet "नेटबॉक्स {id} का स्कैन सफल रहा, जिसके लिए {amount} आपके वॉलेट में आ गए हैं।" (Netbox {id} scanned successfully, and {amount} has been added to your wallet). Only a failed proof-image upload, or the 403/409 cases, reach a failure state.
- **Where it bites:** §5.4 scan outcome; the CSP app OCR scan path; analytics.
- **Impact:** The CSP is told the Netbox was recovered and ₹50 credited, but the TAS task stays active and custody stays CUSTOMER_RECOVERY_PENDING. If the custody sweep runs (scheduler-dependent, ISS-NBREC-01), the Netbox can later go LOST and ₹200 is charged while the CSP holds it. Analytics also over-count confirmed recoveries.
- **Do not compound:** Do not treat the app's scan-success screen or the analytics event `DEVICE_RECOVERY_CONFIRMED` as proof that TAS accepted the command; read TAS state or custody status. Any fix must check the returned result (or rethrow) before showing success, in both the CSP app and the Technician's app (ISS-NBREC-186).
- **Related:** ISS-NBREC-118, ISS-NBREC-41, ISS-NBREC-38, ISS-NBREC-01, ISS-NBREC-186 (the same defect in the Technician's app); §5.4.
- **Evidence:** Appendix A.2, ISS-NBREC-181.

### ISS-NBREC-182 — An open shifting task survives the recovery of the same Netbox
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** An open shifting task and a pickup task can both be live for the same connection. SRS closes an open shifting request only on `CL_CONNECTION_DEACTIVATED`: it marks the request UNRESOLVABLE with reason `CONNECTION_INACTIVE`, closes the request's own tasks and emits `SRS_SHIFTING_COMPLAINT_TERMINAL`, which TAS consumes to close its shifting task. SRS does not subscribe to `CL_DEACTIVATION_INITIATED`, and neither does TAS's restore/shifting module; only TAS's install and ISP Plan Renewal modules do. A customer recovery moves the connection only to PENDING_DEACTIVATION and emits `CL_DEACTIVATION_INITIATED`, and per ISS-NBREC-07 nothing emits `CL_CONNECTION_DEACTIVATED` until a warehouse return. So the CSP can hold a shifting task (move this Netbox) and a pickup task (collect this Netbox) at the same time. The reverse is unguarded too: Asset Custody's deactivation entry checks only that the Netbox is DEPLOYED, and neither TAS's pickup module nor Asset Custody looks for an open shifting request.
- **Where it bites:** SRS shifting requests and their SLA; the TAS shifting task; the TAS pickup task; Connection Lifecycle user deactivation (ACTIVE or PAUSED → PENDING_DEACTIVATION); Asset Custody's deactivation entry; §11.2; §4.3; §16.5.
- **Impact:** The CSP or Technician can be sent to relocate a Netbox that another task tells them to collect, or the reverse. The shifting request stays open, with its escalation timers and SLA, until a warehouse return finally deactivates the connection, so SRS's SLA and quality figures count a request that can no longer be served. How often both are open at once is NEEDS-PROD-DATA.
- **Do not compound:** Do not assume a recovery (`CL_DEACTIVATION_INITIATED`) closes open shifting or other SRS requests; only `CL_CONNECTION_DEACTIVATED` does, and after a recovery it arrives only at the warehouse return. Any relocation or recovery change must do one of two things: close the shifting request on `CL_DEACTIVATION_INITIATED` (SRS and the TAS restore module together), or gate pickup creation on an open shifting request. State which one wins.
- **Related:** ISS-NBREC-07; §11.2; §4.3; §16.5.
- **Evidence:** Appendix A.2, ISS-NBREC-182.

### ISS-NBREC-183 — The retrieval timeout charges Path A even when collection depends on a Wiom agent visit
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S2 | CONFIRMED-IN-CODE |

- **What happens:** The retrieval-lost sweep picks every RETRIEVAL_PENDING Netbox whose retrieval start date is older than `max-retrieval-window-days` and moves it to LOST with reason `RETRIEVAL_TIMEOUT` and actor SYSTEM. It does not check who initiated the return, the retrieval reason, any agent visit or inventory. Compensation prices any LOST reason other than `NOT_RECOVERED_FROM_CUSTOMER` as Path A: age band × full cost, floored at ₹300, taken from the wallet first. Meanwhile the CSP app tells the CSP to hand RETRIEVAL_PENDING Netboxes to a visiting "Wiom agent" and warns: "If not returned to the agent, they will be marked as lost and the amount will be deducted." So system-initiated returns charge the CSP full Path A if the agent never comes. These include the carry-fee cap recall, accept-customer-return (initiator SYSTEM) and the exit S5 fan-out.
- **Where it bites:** The Asset Custody retrieval-timeout sweep; Compensation Path A pricing; the CSP app's agent-visit section and RETRIEVAL_PENDING detail; §9.3 Path A; §10.
- **Impact:** The CSP pays the full age-band value for a Netbox that is waiting for a Wiom collection the CSP cannot schedule. The CSP cannot cancel a system return, so the charge is out of their control, which breaks "Risk follows control". How often agents miss the window is NEEDS-PROD-DATA. The prod `max-retrieval-window-days` and the sweep's trigger cadence are prod-only (see ISS-NBREC-122).
- **Do not compound:** Do not use `RETRIEVAL_TIMEOUT` as a CSP-accountability backstop for any system-initiated return, new or existing, without proof that the agent visited. Do not describe the RETRIEVAL_PENDING handover as CSP-controlled. Any change to the sweep must decide, by retrieval initiator, whether it charges Path A, charges nothing, or escalates to the Wiom Ops team, and must keep ISS-NBREC-122's write-off ordering consistent.
- **Related:** ISS-NBREC-122, ISS-NBREC-184, ISS-NBREC-188, ISS-NBREC-40; §9.3; §10; §19 Q55.
- **Evidence:** Appendix A.2, ISS-NBREC-183.

### ISS-NBREC-186 — The Technician's app also shows a failed scan confirmation as success, and can send the task id as the Netbox id
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** The Technician's app scan confirmation has the same swallowed-failure defect as the CSP app (ISS-NBREC-181), plus a fallback that guarantees failure. Its data layer throws only for 403 and 409; every other failure (other 4xx, 5xx, network) is returned as a failure result, which the scan screen's logic ignores before setting success, so the scan-success reward sheet opens. The scan screen passes a blank 1×1 image as the "captured frame", so the uploaded `ocr_scan` proof is blank. When the Netbox id is absent from the screen's navigation, the app sends the task id as the Netbox id, and the scanner then accepts any plausible id. TAS rejects that with "Device mismatch", which its install-wide error handler answers as 400; the app swallows the 400 and shows success.
- **Where it bites:** The Technician's app NBREC OCR scan route; TAS recovery-confirmed; §6.
- **Impact:** A Technician is told the pickup is complete and the reward credited while the TAS task stays active and custody stays CUSTOMER_RECOVERY_PENDING. If the custody sweep later runs, the Netbox can go LOST and ₹200 is charged while it is in hand. Any recovery confirmed from this app carries a blank proof image. How often the Netbox id is missing is NEEDS-PROD-DATA; the drill-down passes the Netbox id from the task details, which may be null.
- **Do not compound:** Do not treat the Technician's app scan-success sheet or resolved state as proof that TAS accepted the confirm; read TAS state or custody. Do not treat Technician-submitted `ocr_scan` proof as evidence. Any fix to ISS-NBREC-181 or ISS-NBREC-41 must cover both apps, and must stop the task-id-as-Netbox-id fallback.
- **Related:** ISS-NBREC-181, ISS-NBREC-41, ISS-NBREC-38, ISS-NBREC-01; §6.
- **Evidence:** Appendix A.2, ISS-NBREC-186.

### ISS-NBREC-188 — The exit S5 retrieval is followed at once by a mass write-off, and it also pulls DEPLOYED Netboxes
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** Payment Settlement handles `EXIT_STAGE_CHANGED` S5 by refunding the whole deposit balance, closing the wallet and emitting `EXIT_COMPLETED` in the same handling. Asset Custody subscribes to `EXIT_COMPLETED` and writes off every RETRIEVAL_PENDING Netbox of the CSP; per ISS-NBREC-48 no money moves. Asset Custody's own S5 fan-out moves every non-terminal Netbox with a legal edge to RETRIEVAL_PENDING. DEPLOYED → RETRIEVAL_PENDING is a legal edge, so DEPLOYED Netboxes still under the exiting CSP are included. Both services consume the same S5 event independently, so the outcome depends on delivery order. If custody's fan-out runs first, the just-retrieved Netboxes are written off within one hop. If `EXIT_COMPLETED` arrives first, only earlier RETRIEVAL_PENDING Netboxes are written off, and the S5 retrievals sit until the retrieval-timeout sweep makes them LOST and Path A charges an exited CSP whose wallet is already CLOSED.
- **Where it bites:** Payment Settlement's S5 handling and exit completion; Asset Custody's S5 fan-out and its `EXIT_COMPLETED` write-off; the custody state machine; §3.4; §10.
- **Impact:** The exiting CSP has no real retrieval window. Netboxes are written off at ₹0, or left to go LOST after offboarding. A DEPLOYED Netbox at a live customer can be put into RETRIEVAL_PENDING and written off, detaching custody from a working install. Code gives no reason to expect such DEPLOYED Netboxes to be rare: Demand Allocation reallocates the exiting CSP's live connections at S3–S5, but custody does not follow, because the only custody-reassignment path (`REALLOCATION_INITIATED`) has no producer and nothing in Asset Custody consumes `CL_CSP_CHANGED` (§11.4). Exits that raise no pickups (VOLUNTARY or B1 reaching S4 by the restriction timer) leave every DEPLOYED Netbox in place for the fan-out. How many there are is NEEDS-PROD-DATA.
- **Do not compound:** Do not treat the S5 retrieval as a recovery window; any exit Netbox design must act before S5. Do not read `EXIT_COMPLETED` as "the exit finished"; Payment Settlement emits it on S5 entry. Do not design on custody's S5 fan-out and Payment Settlement's `EXIT_COMPLETED` arriving in a fixed order. Any fix must exclude DEPLOYED from the S5 fan-out (or route it to reassignment) and move the `EXIT_COMPLETED` write-off behind a real retrieval deadline.
- **Related:** ISS-NBREC-37, ISS-NBREC-40, ISS-NBREC-48, ISS-NBREC-52, ISS-NBREC-122, ISS-NBREC-183, ISS-NBREC-189, ISS-NBREC-190; §3.4; §19 Q28.
- **Evidence:** Appendix A.2, ISS-NBREC-188.

### ISS-NBREC-189 — Exit OS discards Payment Settlement's residual, so the re-entry liability check can never block
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** On `EXIT_COMPLETED`, Exit OS only sets its settlement status to COMPLETE and checks the S5 gate; it never reads the event's exit financial status or residual amount. The exit record's residual-due field is declared, but no code sets it. So the re-entry guard that checks for a residual due above zero can never block a re-entry. Exit derives its own financial status from that never-set field: CLEAN on any non-forced completion, and WRITTEN_OFF on a P36 forced closure, because the residual is always empty.
- **Where it bites:** Exit OS's `EXIT_COMPLETED` handling, exit completion and the re-entry guard; §9.2 "During exit".
- **Impact:** Even if Payment Settlement correctly netted PENDING loss dues and reported a residual (the ISS-NBREC-52 fix), Exit would still record CLEAN or WRITTEN_OFF. Re-entry is never denied for an outstanding liability, so unpaid Netbox dues cannot stop an exited CSP from coming back. Because of ISS-NBREC-190 no non-forced completion happens in practice, so the live outcome is WRITTEN_OFF via P36.
- **Do not compound:** Do not rely on Exit's financial status or its re-entry liability check to reflect Netbox dues. Any exit-netting fix must change three things together: the second-tranche refund amount, Payment Settlement's residual calculation, and Exit's `EXIT_COMPLETED` handling (store the residual and derive the financial status from it).
- **Related:** ISS-NBREC-52, ISS-NBREC-188, ISS-NBREC-190; §9.2.
- **Evidence:** Appendix A.2, ISS-NBREC-189.

### ISS-NBREC-190 — Exit's S5 → S6 custody gate exists but can never pass
| Type | Severity | Status |
|---|---|---|
| DORMANT | S2 | CONFIRMED-IN-CODE |

- **What happens:** Exit OS gates S6 on its custody status no longer being PENDING plus settlement COMPLETE. The custody status becomes RESOLVED only on a `CUSTODY_CONFIRMED` whose custody type is `EXIT_RELEASE`. Asset Custody's `CUSTODY_CONFIRMED` has no custody-type field (it carries the event id, CSP id, confirmation time, a note, the number of Netboxes resolved and a resolution summary), and no service in csp-os-yaml produces `EXIT_RELEASE`. So Exit ignores every `CUSTODY_CONFIRMED`, and the second-tranche trigger it would emit there is dead too. Exits reach S6 only through the P36 forced closure, which runs only when an external timer sweep calls it, and they record WRITTEN_OFF. Asset Custody emits `CUSTODY_CONFIRMED` only when every Netbox of the CSP is terminal, so a CUSTOMER_RECOVERY_PENDING Netbox would hold the gate open if the contract worked.
- **Where it bites:** Exit OS's custody handling, S5 completion gate and P36 forced closure; Asset Custody's all-terminal check and its `CUSTODY_CONFIRMED` payload; §3.4.
- **Impact:** No exit waits for its Netboxes to be resolved. Every exit that completes is a P36 forced closure marked WRITTEN_OFF, whatever the custody state. If the sweep caller is not scheduled, exits stay in S5 indefinitely. The prod sweep trigger is NEEDS-PROD-DATA.
- **Do not compound:** Do not assume Exit waits for Netbox resolution before S6. Do not build an exit Netbox check on `CUSTODY_CONFIRMED` without fixing the contract, either by adding the custody type to the producer or by removing the `EXIT_RELEASE` filter. A fixed gate would block on CUSTOMER_RECOVERY_PENDING Netboxes, which the S5 fan-out skips (ISS-NBREC-37), so both must change together.
- **Related:** ISS-NBREC-37, ISS-NBREC-188, ISS-NBREC-189; §3.4; §10.
- **Evidence:** Appendix A.2, ISS-NBREC-190.

### ISS-NBREC-191 — Initiate-return and report-condition DAMAGED let a past holder move the current holder's Netbox
| Type | Severity | Status |
|---|---|---|
| TRUST | S2 | CONFIRMED-IN-CODE |

- **What happens:** The gateway's initiate-return, and report-condition with DAMAGED (which only calls initiate-return), compare no ownership. Their only guard is a state read scoped to the caller's CSP. That read returns the live record to the current holder and the caller's own past tenure to a past holder, and fails only for a CSP that never held the Netbox. Asset Custody's initiate-return then loads the Netbox by id alone and never compares the caller's CSP with the custody `csp_id`. So a past holder can move the current holder's IDLE, CUSTODIED or DEPLOYED Netbox to RETRIEVAL_PENDING; all three edges are legal. CUSTOMER_RECOVERY_PENDING has no RETRIEVAL_PENDING edge, so a recovering Netbox is safe from this path. The return is stamped initiator CSP and the carry fee is paused. The audit row, `CUSTODY_STATE_CHANGED` and `DEVICE_RETURN_REQUESTED` all carry the caller's CSP id, while the custody record keeps the real holder. Until this revision, ISS-NBREC-21's Do-not-compound told designers to copy this pre-read as an ownership check.
- **Where it bites:** §5.6 report condition DAMAGED; §10 (after a normal recovery); §11.5; the gateway initiate-return and report-condition; Asset Custody initiate-return.
- **Impact:** A former custodian can start a return of a Netbox now held by another CSP, including a recovered IDLE one or one DEPLOYED at the current holder's customer. The current holder's stock becomes RETRIEVAL_PENDING and falls under the retrieval-timeout sweep and Path A (ISS-NBREC-183). Events credit the action to the wrong CSP.
- **Do not compound:** Do not treat the gateway's state pre-read as an ownership check; it admits past holders, the same gap as ISS-NBREC-10 and ISS-NBREC-61. Any new gateway Netbox action must compare the token's CSP id with the custody record's current `csp_id`, and Asset Custody must make the same comparison itself. Do not take the CSP id on `CSP_RETURN_INITIATED` or `DEVICE_RETURN_REQUESTED` as the custodian.
- **Related:** ISS-NBREC-10, ISS-NBREC-21, ISS-NBREC-61, ISS-NBREC-183; §11.5.
- **Evidence:** Appendix A.2, ISS-NBREC-191.

### ISS-NBREC-192 — The pickup pushes open Home, not the pickup
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** csp-notification-service sends page `PICKUP_TASK_DRILLDOWN` on both `pickup_task_created` and `pickup_task_assigned`. The CSP app's list of known pages and its page handler cover only the install and restore drill-downs, so `PICKUP_TASK_DRILLDOWN` falls into the default branch, which logs "Unknown page_name … staying on HOME". The app's deep-link handler does have a pickup route, `/task/netbox-recovery/{id}`, but it names a different page, `NETBOX_RECOVERY_TASK_DRILLDOWN`, which the page handler does not cover either, so a pickup link also lands on Home. The push and the link therefore use two different names for the pickup page, and the page handler covers neither. The Technician's app does handle `PICKUP_TASK_DRILLDOWN`. The payout push's page `BELIEF_BREAK_PICKUP_50` is caught by the "belief-break" branch, which is "not yet implemented", and also stays on Home.
- **Where it bites:** §5.1 item 1; §14.1 (pickup created, pickup assigned and payout rows); the CSP app's push handling.
- **Impact:** A tapped arrival or assignment push lands on Home, where pickups show only inside the group card, so the CSP must find the pickup in the feed; a delivered push does not take the CSP to the task. The payout push opens Home, not a payout view. Whether a CleverTap campaign overrides the page in its own key-value pairs is UNKNOWN (campaign configuration, §19 Q63), but no pickup page of any kind is routable in the app.
- **Do not compound:** Do not assume a pickup push opens the pickup task or its drill-down. Any push redesign must add a pickup route (the task drill-down by task id, or the pickup list) to the app's known pages and page handler, or a deep-link path, and must ship an app release. Do not count push taps as task opens.
- **Related:** ISS-NBREC-117, ISS-NBREC-193; §14.1.
- **Evidence:** Appendix A.2, ISS-NBREC-192.

### ISS-NBREC-194 — The gateway's exit gates compare against a value Exit never returns, so they never fire
| Type | Severity | Status |
|---|---|---|
| BUG | S2 | CONFIRMED-IN-CODE |

- **What happens:** The gateway calls Exit OS `GET /exit/csp/{cspId}/status`. Exit returns `exit_state` = the exit record's stage name (S1 to S5) for an active exit (any stage except S0 and S6), or `NONE`. The gateway compares `exit_state` with "ACTIVE", a value Exit never returns. So the device-order gate `CSP_IN_EXIT` never blocks. The Netbox home also computes an "is exiting" flag the same way and never uses it (dead code), so the live effect is the order gate only. The client also fails open: on any error it returns an empty answer. Separately, Asset Custody ignores `EXIT_STAGE_CHANGED` for every stage other than S5, so it holds no exit stage for S1 to S4.
- **Where it bites:** §3.4; §11.5; Netbox ordering (§10).
- **Impact:** An exiting CSP (S1 to S5) passes the gateway's device-order exit gate and can order more Netboxes, which later fall into the S5 retrieval and mass write-off (ISS-NBREC-188). A design that adds a "CSP is not exiting" rule by copying this check would never block anyone; one placed in Asset Custody would find no exit stage before S5.
- **Do not compound:** Do not reuse the gateway's "ACTIVE" comparison. Compare against S1 to S5, or the stage set the rule needs (S4 and later, or S1 and later for B2, §3.4), and fail closed when Exit is unreachable. Do not assume Asset Custody knows a CSP's exit stage before S5. Do not cite `CSP_IN_EXIT` as a working guard.
- **Related:** ISS-NBREC-187, ISS-NBREC-188, ISS-NBREC-190; §3.4; §11.5.
- **Evidence:** Appendix A.2, ISS-NBREC-194.

### ISS-NBREC-195 — A Hub or legacy Netbox swap never reaches Asset Custody, so a later pickup names a Netbox no longer at the home
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** Wiom Hub's customer detail swaps a Netbox through inventory-service's partner swap. That call invokes the legacy remote service's Netbox change, rewrites inventory-service's own Netbox rows, writes an inventory swap audit record (from and to Netbox, partner, reason, swapped by) and publishes `inventory.device.swapped`. No readable service consumes that event. customer-java separately consumes `CUSTOMER_DEVICE_SWAPPED` (producer not readable) and rewrites only the Netbox id on its customer record. Only the custody swap saga, started from an SRS service request, updates custody. After a Hub or legacy swap, custody keeps Netbox A DEPLOYED on the connection and Netbox B in whatever custody state it had (for example IDLE or CUSTODIED). At deactivation the pickup task names A.
- **Where it bites:** §3.5; §8; §16.6; the pickup task's Netbox id; custody, inventory-service and customer-java records.
- **Impact:** The pickup task targets a Netbox that is no longer at the home. The Netbox actually at the customer gets no pickup, can sit IDLE or CUSTODIED under the CSP (carry-fee and free-stock effects), and can later go LOST or be charged. Custody, inventory-service and customer-java disagree about which Netbox serves the connection.
- **Do not compound:** Do not assume custody's DEPLOYED Netbox on a connection is the one physically at the home: Hub and legacy swaps bypass Asset Custody. Any recovery redesign that relies on the task's Netbox id must either reconcile with the inventory swap audit and `inventory.device.swapped`, or route every swap through the custody saga.
- **Related:** ISS-NBREC-78, ISS-NBREC-196; §16.6.
- **Evidence:** Appendix A.2, ISS-NBREC-195.

### ISS-NBREC-196 — Deactivation fails an in-flight swap after the physical swap, so the pickup names the swapped-out Netbox
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S2 | CONFIRMED-IN-CODE |

- **What happens:** The custody swap saga calls the legacy remote service to replace A with B before moving the swap from REQUESTED to PROVISIONAL, in one transaction; a remote failure goes straight to FAILED. So any swap still active after the transaction commits is PROVISIONAL with the network swap done. The custody change (A to RETRIEVAL_PENDING, B to DEPLOYED on the connection) happens only at commit, by validation check or by automatic confirm at `SWAP_EXHAUST_CAP` (PT20M, prod yml). On `CL_DEACTIVATION_INITIATED`, Asset Custody fails any active swap on the Netbox with reason `CONNECTION_DEACTIVATED`, before its state check. Failing sets FAILED, cancels the automatic confirm and emits `SWAP_FAILED`; it does no remote rollback and no custody change. Custody therefore keeps A on the connection: A goes to CUSTOMER_RECOVERY_PENDING and gets the pickup task, while B, which is at the home, stays IDLE or CUSTODIED. SRS handles `SWAP_FAILED` by clearing the old and new Netbox ids and swap time on its service request, and logs "flagged for ops" (a log line and a counter only). The custody swap record keeps both ids, with state FAILED and the failure reason.
- **Where it bites:** §3.5; §16.6; ISS-NBREC-111; the pickup task's Netbox id; the SRS service request.
- **Impact:** When a connection is deactivated inside the swap window (up to about 20 minutes in prod), the pickup names A, which the Technician removed, and B stays at the customer with no pickup and possibly a carry fee. The service request loses its record of which Netboxes were swapped; only the custody swap record links them. The window is narrow, so frequency is NEEDS-PROD-DATA, but each case is wrong in custody.
- **Do not compound:** Do not describe failing a PROVISIONAL swap as internal-only. Do not assume the task's Netbox is the one at the home when a custody swap record exists for the connection's Netbox, even a FAILED one with reason `CONNECTION_DEACTIVATED`. Any change to the deactivation handler must either commit or roll back a PROVISIONAL swap, not just fail it.
- **Related:** ISS-NBREC-08, ISS-NBREC-111, ISS-NBREC-195; §16.6.
- **Evidence:** Appendix A.2, ISS-NBREC-196.

### S3 — cosmetic or internal-only

### ISS-NBREC-34 — The 30-day "timer" is a global sweep, so LOST can arrive late
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** On deactivation, Asset Custody schedules a one-shot timer per Netbox (`customer-recovery-timeout-<Netbox>`, carrying the Netbox and CSP ids) at the recovery-pending time + the window. The target endpoint ignores the body: it sweeps every Netbox in CUSTOMER_RECOVERY_PENDING older than now − window to LOST (`NOT_RECOVERED_FROM_CUSTOMER`, SYSTEM). So any Netbox's timer, the backfill alias, or a call through the gateway route marks every overdue Netbox LOST. The sweep cannot mark a Netbox LOST early, because the cutoff is computed from now. The risk is lateness: a Netbox whose own timer missed it is marked LOST only when some other timer fires. A Netbox can miss its own timer because the fire time is truncated to whole seconds (so the strict "older than" comparison can exclude it), because a conflict with an existing schedule of the same name is swallowed, or because the scheduler is off (ISS-NBREC-01).
- **Where it bites:** Asset Custody CUSTOMER_RECOVERY_PENDING → LOST, the exposure change and custody-change events; TAS closes its task on that LOST.
- **Impact:** When a Netbox goes LOST, and so when the CSP's exposure and charge change and the task auto-closes, is not tied to its own deadline; it can lag without bound. It never fires early.
- **Do not compound:** Do not describe or design around the 30-day timer as a per-Netbox timeout that fires exactly at day 30. Do not send a Netbox id to this endpoint expecting it to act on one Netbox; the body is ignored. Do not reuse the endpoint or its gateway route for targeted single-Netbox actions. Any change that makes it per-Netbox must keep a sweep or backfill, because the sweep is the only thing that picks up missed timers.
- **Related:** ISS-NBREC-01, ISS-NBREC-35.
- **Evidence:** Appendix A.2, ISS-NBREC-34.

### ISS-NBREC-39 — The report-unable reason is thrown away
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** On report-unable, TAS receives a required reason code (CUSTOMER_UNREACHABLE, CUSTOMER_REFUSED, ADDRESS_NOT_FOUND, DEVICE_DAMAGED, OTHER) and optional free text. It stores only the text, as the cancellation note; the code is only logged. The task's stored reason is overwritten with the generic `CSP_REPORTED_UNABLE`, and `ES_NBREC_CANDIDATE_CANCELLED` carries only that and the note. The CSP app sends text only for OTHER, and the Technician's app always sends none, so for every reason except OTHER-with-text nothing about the reason survives.
- **Where it bites:** The TAS task's reason and cancellation note; the cancellation event consumed by Asset Custody; both apps' report-unable screens.
- **Impact:** Refused, unreachable, wrong-address and damaged cases cannot be told apart afterwards. Reporting, coaching and any future rule that treats avoidable and unavoidable non-recovery differently have no data. The ₹200 is charged the same way whatever the reason.
- **Do not compound:** Do not design rules, metrics or charge exemptions keyed on the report-unable reason; it is not stored or emitted. Do not read the task's stored reason as the CSP's choice. A change that needs the reason must store it in TAS, add it to the cancellation event, and change both apps.
- **Related:** ISS-NBREC-05, ISS-NBREC-173; §19 Q21.
- **Evidence:** Appendix A.2, ISS-NBREC-39.

### ISS-NBREC-42 — The scan's text check is weak and retries are unlimited
| Type | Severity | Status |
|---|---|---|
| TRUST | S3 | CONFIRMED-IN-CODE |

- **What happens:** After a barcode matches the expected Netbox id, the app runs text recognition and requires at least 7 of 27 text patterns (25%). If text recognition itself fails, the barcode match is accepted anyway. "Scan again" just increments an attempt counter, with no cap. The recogniser reads Latin script only, so the 9 Hindi patterns can never match, and the effective bar is 7 of the 18 Latin patterns, matched as substrings (los, pon, wan, 5g, power, internet…), so some generic English text can count. The main control is still the exact barcode match.
- **Where it bites:** The CSP app scan (barcode then text, and the OCR-only fallback).
- **Impact:** A printed or on-screen copy of the right barcode passes when text recognition errors, or when enough Latin label text is in frame. Retries are unlimited, and with the blank proof (ISS-NBREC-41) nothing catches it later. The need for the exact Netbox's barcode limits exposure.
- **Do not compound:** Do not treat a scan-confirmed recovery as proof the Netbox was present; the text check is best-effort and skipped on recogniser error. Do not rely on the Hindi patterns. Do not assume scan attempts are rate-limited. Any anti-fraud change must handle the "accept on recogniser failure" branch and, if Devanagari matters, switch recogniser.
- **Related:** ISS-NBREC-18, ISS-NBREC-41.
- **Evidence:** Appendix A.2, ISS-NBREC-42.

### ISS-NBREC-49 — Blocked-pickup confirm reports a move to DEPLOYED that did not happen
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** Blocked-pickup confirm saves the Netbox as CUSTOMER_RECOVERY_PENDING, but its audit row and custody-change event say LOST/WRITTEN_OFF → **DEPLOYED** (trigger `BLOCKED_PICKUP_RECOVERY_CONFIRMED`). No custody-change event or audit row to CUSTOMER_RECOVERY_PENDING is written. Downstream does see recovery: the same call emits `DEVICE_ENTERED_CUSTOMER_RECOVERY`, which TAS uses to open the task. Each hop is checked as a legal edge; only the net saved move is not a single edge. The result screen's lookup takes the newest "custody change to DEPLOYED" audit row, and rescue, recharge reclaim and swap write rows of the same shape, so a Netbox restored another way can read as "corrected by Blocked pickup".
- **Where it bites:** Custody audit rows; the Visibility read model; analytics rebuilding custody from custody-change events; the Blocked-pickup result screen. No money- or task-moving consumer acts on the wrong to-state.
- **Impact:** Internal records drift: the audit trail and the Wiom Ops read model show DEPLOYED while the custody table says CUSTOMER_RECOVERY_PENDING, and a replay of custody changes rebuilds the wrong state.
- **Do not compound:** Do not rebuild current custody status from custody-change events or audit to-states; read the custody record. Do not add a consumer that treats a custody change to DEPLOYED as "live with a customer". To detect entry into recovery, use `DEVICE_ENTERED_CUSTOMER_RECOVERY`. Do not use "latest audit row to DEPLOYED" as evidence of a Blocked-pickup correction. Any change to confirm must change the audit row, the event and the result lookup together.
- **Related:** ISS-NBREC-11.
- **Evidence:** Appendix A.2, ISS-NBREC-49.

### ISS-NBREC-53 — The ₹200 shown and the ₹200 charged are two unlinked parameters
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** The CSP **sees** Asset Custody's `customer-non-recovery-sd-deduction-paise`, stamped on the custody record at recovery entry and sent to TAS as `sd_deduction_display`. The CSP is **charged** Compensation's `deviceNonrecoveryChargePaise`, a code default of 20000 with no yml key. Nothing links or checks the two. Today both are 20000 (Asset Custody prod and QA yml; Compensation default), but Compensation's prod and QA profiles import its Parameter Store path, so a key there could change the charge without a code change. The same Compensation value also prices `DAMAGE_NON_REPAIRABLE`.
- **Where it bites:** The task and detail display; the loss liability for `CUSTOMER_NONRECOVERY`; the due amount.
- **Impact:** If either value is retuned, the CSP is shown one amount and charged another, silently; retuning Compensation's value also changes the damage charge.
- **Do not compound:** Do not change the Path B amount in one place; change both, and remember the Compensation value also drives `DAMAGE_NON_REPAIRABLE`. Do not treat the displayed deduction as the amount charged; the charged amount is the due's amount. Do not assume the repo default is what Compensation uses in prod.
- **Related:** ISS-NBREC-120; Levers "₹200".
- **Evidence:** Appendix A.2, ISS-NBREC-53.

### ISS-NBREC-57 — The carry-fee rollout flag does not switch off the allowance or the age limit
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** `carry-fee-custodied-enabled` (default false) only chooses the accrual population (IDLE alone, or IDLE plus CUSTODIED). The free allowance V and the age limit Y run for every IDLE Netbox, recovered ones included, from deploy, whatever the flag; a code comment records this as deliberate and signed off ("generous, not punitive"). The age limit and four velocity-tier keys are bound with no fallback, so a missing one stops Asset Custody at startup, and a startup check also stops it when Y ≤ the Carry Fee Idle Days Threshold, the tier cutoffs are inverted, or the low-tier D is ≤ 0. Prod values are UNKNOWN.
- **Where it bites:** The Asset Custody daily accrual for IDLE Netboxes; Asset Custody startup.
- **Impact:** Turning the flag off does not switch off V or Y for IDLE Netboxes. A bad or missing parameter takes down the whole service, not just carry fee.
- **Do not compound:** Do not treat the flag as a kill switch for the allowance or the age limit; it gates only CUSTODIED. Do not assume V or Y are inactive because the flag is false. Any new carry-fee parameter bound the same way will block startup if missing. Do not state Y, tier or V values; they are UNKNOWN without prod config.
- **Related:** ISS-NBREC-55, ISS-NBREC-56; §11.6.
- **Evidence:** Appendix A.2, ISS-NBREC-57.

### ISS-NBREC-58 — The ₹50 payout and the carry-fee rate are unknown from code
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | NEEDS-PROD-DATA |

- **What happens:** Compensation binds `recovery-payout-amount-paise` to `${RECOVERY_PAYOUT_AMOUNT_PAISE}` with no fallback, so the 5000 field default is always overwritten and never what prod uses; a missing key stops the service. `carry-fee-rate-paise-per-day` is bound the same way, with no field default and a minimum of 1. The prod profile imports Parameter Store and sets neither key. The only literal 5000 in config is the local profile. Since the service runs, the keys are presumably set, but their values are UNKNOWN.
- **Where it bites:** Compensation startup; the recovery payout credit; the carry-fee charge.
- **Impact:** The payout and the carry-fee rate cannot be established from the repos. A designer quoting ₹50 may be wrong in prod. A missing key is a whole-service outage.
- **Do not compound:** Do not quote ₹50, or any carry-fee rate, as the prod value. Do not rely on the Java defaults; the binding makes them dead. Any new payout or rate parameter must be provisioned in Parameter Store before deploy.
- **Related:** ISS-NBREC-198 (the gateway shows ₹50 whenever its read of Compensation fails); §12; §19 Q4.
- **Evidence:** Appendix A.2, ISS-NBREC-58.

### ISS-NBREC-76 — Whether the legacy pickup chain still runs end to end is unknown
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | NEEDS-PROD-DATA |

- **What happens:** The first leg of the legacy chain is live: customer-java queues the legacy pickup request, and the legacy ticket service creates a `ROUTER_PICKUP` record assigned to the CSP and sends a create-task message. Other live code reads that record (customer state, the cancel check, IVR PIN and pickup details). The downstream leg cannot be confirmed: the legacy task service is not readable; partner-slot's create-record endpoint has no caller in any readable app (Wiom Hub only lists and changes status); `ROUTER_RECOVERED` arrives "from the task side", from that unreadable service; and inventory-service's `router_pickup` feed comes from the same source.
- **Where it bites:** Legacy task service → partner-slot → Hub "Pickup Tickets" → task-service status → legacy record resolution (`ROUTER_RECOVERED` → `ROUTER_PICKED`).
- **Impact:** No code shows whether legacy CSP pickup tasks, the Hub "Pickup Tickets" queue and `ROUTER_PICKED` resolutions are still produced. If they are, ISS-NBREC-75 and ISS-NBREC-77 apply in full; if not, the Hub screen and that resolution path are dead.
- **Do not compound:** Do not design on partner-slot records, the Hub "Pickup Tickets" screen or `ROUTER_RECOVERED`/`ROUTER_PICKED` resolutions until prod data shows they are produced. Do not assume the legacy record itself is dead; customer state and the cancel check read it today.
- **Related:** ISS-NBREC-75, ISS-NBREC-77, ISS-NBREC-78; §19 Q7.
- **Evidence:** Appendix A.2, ISS-NBREC-76.

### ISS-NBREC-94 — The Hub state filter cannot select unacknowledged pickups
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** The Hub "Netbox Pickup Tickets" state dropdown offers only IN_PROGRESS, COMPLETED, FAILED and CANCELLED, while the gateway also accepts PENDING_PICKUP, PROOF_SUBMITTED and VERIFICATION_PENDING. Tasks awaiting verification can still be filtered through the separate verification-status dropdown (PENDING), and PROOF_SUBMITTED is never stored, so those omissions cost nothing. The real gap: the Wiom Ops team cannot filter to PENDING_PICKUP (not yet acknowledged), and PENDING_PICKUP and VERIFICATION_PENDING rows show as raw codes. A hand-edited URL parameter works around it.
- **Where it bites:** Wiom Hub → CSP Asset → Netbox Pickup Tickets filters.
- **Impact:** The Wiom Ops team cannot list unacknowledged pickups from the UI to chase CSPs. Internal only.
- **Do not compound:** Do not treat the Hub state dropdown as the full list of NBREC states; use the TAS state enum. Do not build an "awaiting verification" view assuming none exists; the verification-status filter serves it. Do not add PROOF_SUBMITTED to any filter or metric.
- **Related:** §8.
- **Evidence:** Appendix A.2, ISS-NBREC-94.

### ISS-NBREC-95 — The Hub customer return tab has no recovery actions
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** On the customer "Net Box Return Requests" tab, the only actions are "Waive late fee" and "Send UPI Reminder". There is no control to raise a pickup, retry a payout, edit the UPI ID or close the order. Permission `CUSTOMER_MODULE_NET_BOX_RETURN_REQUEST` is defined and granted but used on no control. The customer profile service does expose close-order and order-status endpoints, and Wiom Hub calls none of them. Wiom Hub **can** raise a pickup elsewhere: the CSP Asset page's "Raise Ticket" runs the Blocked-pickup flow. Whether a payout-retry or UPI-edit backend exists at all is UNKNOWN.
- **Where it bites:** Wiom Hub customer return tab; refund orders.
- **Impact:** The Wiom Ops team cannot close a stuck order from Hub although the backend supports it, and cannot correct a UPI ID or retry a payout; those need engineering access. Internal tooling plus a possible refund delay.
- **Do not compound:** Do not assume the return-request permission gates anything. Do not design a duplicate raise-pickup path; use the Blocked-pickup "Raise Ticket". Do not assume payout-retry or UPI-edit endpoints exist; verify them first. The close and order-status endpoints exist and can be reused.
- **Related:** ISS-NBREC-170, ISS-NBREC-137; §8.
- **Evidence:** Appendix A.2, ISS-NBREC-95.

### ISS-NBREC-96 — The deadline and the URGENT/OVERDUE timers start from different times
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** `deadline_at` is the event's `entered_at` (Asset Custody's processing time, which TAS stores as its `recovery_pending_since`) + `RECOVERY_WINDOW_DAYS`. Custody's own `recovery_pending_since`, which the 30-day LOST sweep uses, is the `CL_DEACTIVATION_INITIATED` timestamp, a third anchor; a recovery spell rebuilt from TAS's value is offset from the LOST clock, and a backfill must use custody's value. The URGENT and OVERDUE timers are scheduled from TAS processing time + `URGENT_THRESHOLD_HOURS` / `OVERDUE_THRESHOLD_HOURS`. They drift when the creating event is processed late, replayed or carries a backdated time, or when prod `OVERDUE_THRESHOLD_HOURS` differs from `RECOVERY_WINDOW_DAYS × 24` (defaults agree; prod values UNKNOWN). The gateway's detail state uses only the threshold state, while the card line uses the threshold state **or** a past deadline, so the card can say "past time" while the detail shows a normal state with a past deadline. Timers are never rescheduled.
- **Where it bites:** TAS task creation and timers; the gateway card line against the detail state; the app schedule section.
- **Impact:** Inconsistent overdue signals between the card and the detail. No money or state change depends on OVERDUE.
- **Do not compound:** Do not use the threshold state and `deadline_at` interchangeably as "is overdue". Pick one source of truth for any new overdue rule, penalty or metric, and note the threshold state is anchored to TAS processing time. Any change to `RECOVERY_WINDOW_DAYS` must be matched in `OVERDUE_THRESHOLD_HOURS`. Timers do not re-anchor on reassignment or replay.
- **Related:** ISS-NBREC-100, ISS-NBREC-101.
- **Evidence:** Appendix A.2, ISS-NBREC-96.

### ISS-NBREC-97 — Report-unable shows "task closed" before the call returns
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** On confirming report-unable, the app shows "जानकारी भेजी गई — यह काम बंद हुआ" (information sent — this task has been closed) **before** it calls the API. If the call fails, the toast is replaced by "कारण भेजा नहीं जा सका" (could not send the reason) and the card stays open, so the CSP briefly sees "closed" for an open task. The analytics event `RECOVERY_UNABLE_REPORTED` fires before the call, including when the offline check blocks it or the API fails, so it counts taps, not reports.
- **Where it bites:** The CSP app report-unable sheet; the toast; `RECOVERY_UNABLE_REPORTED`.
- **Impact:** Contradictory feedback (a slow failure leaves "closed" showing long enough to be believed) and overcounted analytics.
- **Do not compound:** Do not use `RECOVERY_UNABLE_REPORTED` as a count of cancelled pickups; count TAS tasks cancelled `CSP_REPORTED_UNABLE` or the cancellation event. Do not copy this optimistic-toast pattern into new NBREC actions. Any change must move both the toast and the tracking call after the result.
- **Related:** ISS-NBREC-05.
- **Evidence:** Appendix A.2, ISS-NBREC-97.

### ISS-NBREC-98 — The pickup timeline omits closing, approval and assignment events
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** The detail screen's "अपडेट" (updates) timeline is built only from the attention log, with six entry types: task created, acknowledged, proof submitted, verification rejected, deadline approaching, deadline passed. Report-unable, completion and automated approval write no log entry, so they never appear; neither do assignment and reassignment, which show only as the app's local optimistic row.
- **Where it bites:** The CSP app detail timeline; anything reading the attention log as an audit trail.
- **Impact:** A cancelled or completed pickup's timeline ends at its last proof, rejection or deadline entry, with no closing event or reason. Closure is recorded only on the task (state, cancellation reason and note) and in events.
- **Do not compound:** Do not treat the attention log or the timeline API as a complete audit of NBREC transitions. Adding a timeline entry takes three changes together: a new reason value, a log write with an attention-version bump, and title and subtitle keys in both message files; a missing key breaks the whole timeline read.
- **Related:** §5.2.
- **Evidence:** Appendix A.2, ISS-NBREC-98.

### ISS-NBREC-99 — "Ticket resolve करें" is offered in states the server will reject
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** The overflow item "Ticket resolve करें" appears for every pickup display state except RESOLVED, unless attempts are exhausted. It runs the start path, which first calls acknowledge unless the reason is `PICKUP_ACKNOWLEDGED` or `VERIFICATION_REJECTED_*`; TAS accepts acknowledge only from PENDING_PICKUP. In VERIFICATION_PENDING or VERIFIED (reason `PROOF_UPLOADED`) acknowledge fails and the CSP sees "स्वीकार नहीं हो सका, दोबारा कोशिश करें" (could not accept, try again); in CANCELLED or FAILED acknowledge fails on the terminal guard with the same toast. PROOF_SUBMITTED is effectively never visible. A CANCELLED or FAILED task can be opened as a closed group member. Related asymmetry: report-unable is hidden for overdue and delegated display states although TAS allows it (ISS-NBREC-93).
- **Where it bites:** The CSP app detail overflow in VERIFICATION_PENDING, VERIFIED, CANCELLED and FAILED; a futile acknowledge call.
- **Impact:** A CSP waiting on verification sees a "resolve" action that gives an error inviting a retry that can never succeed; 4xx noise on acknowledge.
- **Do not compound:** Do not gate NBREC actions on the detail screen's display state as if it were the raw state; write allow-lists in display-state terms or use TAS allowed actions. Do not read the "acknowledge failed" toast as a network problem. Any change to which states offer resolve must match the TAS rules: acknowledge needs PENDING_PICKUP, submit-proof IN_PROGRESS, report-unable PENDING_PICKUP or IN_PROGRESS.
- **Related:** ISS-NBREC-02, ISS-NBREC-92, ISS-NBREC-93.
- **Evidence:** Appendix A.2, ISS-NBREC-99.

### ISS-NBREC-100 — The feed and the detail screen decide "overdue" differently
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Overdue is decided three ways. The card line counts a member overdue when the threshold state is OVERDUE or `deadline_at` is past. The feed's per-task state also applies that deadline fallback. The task detail passes the raw threshold state with no fallback. With timers off (the repo's prod TAS config, ISS-NBREC-01) the threshold state never leaves NORMAL, so only the deadline fallbacks mark anything overdue, and the detail never does: a past-deadline self IN_PROGRESS task shows PICKUP_OVERDUE in the feed and IN_PROGRESS when opened.
- **Where it bites:** The gateway home feed, card line and task detail; the CSP app feed card against the detail header and banner.
- **Impact:** A CSP sees a pickup as overdue on Home, opens it, and the detail shows a normal state with no overdue treatment. Detail-driven gating never sees overdue states in prod as configured in the repo.
- **Do not compound:** Do not use the threshold state as the overdue signal for NBREC; with the prod scheduler off it stays NORMAL. Use `deadline_at` against now, or the gateway's feed derivation. Do not assume the feed and detail agree. Any change to overdue semantics must update the feed derivation, the card rule and the detail synthesis together. Do not design overdue-triggered behaviour on TAS deadline events without confirming the scheduler is on.
- **Related:** ISS-NBREC-01, ISS-NBREC-96, ISS-NBREC-101.
- **Evidence:** Appendix A.2, ISS-NBREC-100.

### ISS-NBREC-101 — A delegated pickup never shows as overdue on its own row
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** When the CSP delegates a PENDING_PICKUP task, the app first acknowledges it (→ IN_PROGRESS) and then assigns the Technician. The task is then IN_PROGRESS + TEAM_MEMBER, which the gateway always shows as DELEGATED_IN_PROGRESS, ignoring the threshold. DELEGATED_OVERDUE is produced only for PENDING_PICKUP + TEAM_MEMBER + OVERDUE, which this app never creates. The card line, by contrast, counts the same task as "delegated and overdue" ("{count} पिकअप का समय पार — तुरंत करें").
- **Where it bites:** The gateway display-state mapping; the CSP app delegation flow; the card line against per-task rows.
- **Impact:** Overdue delegated pickups look on track per task, so the CSP gets no per-task prompt to chase the Technician, while the card says they are overdue.
- **Do not compound:** Do not rely on DELEGATED_OVERDUE to find overdue delegated pickups; compute TEAM_MEMBER + past deadline. Any fix to the IN_PROGRESS + TEAM_MEMBER mapping must keep its priority consistent with the card rule. Do not remove the acknowledge-before-assign without checking TAS effects; it moves the task to IN_PROGRESS and writes the acknowledged timeline entry.
- **Related:** ISS-NBREC-90, ISS-NBREC-100.
- **Evidence:** Appendix A.2, ISS-NBREC-101.

### ISS-NBREC-103 — Approved pickups are counted as "being verified"
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** The card composer puts every member in PROOF_SUBMITTED or VERIFICATION_PENDING into the lowest bucket, "{count} पिकअप की जाँच हो रही है" ({count} pickups being verified), without checking the verification status, although its own comment says an approved proof belongs in no bucket. An automated approval leaves the task in VERIFICATION_PENDING, so an approved pickup keeps counting as "being verified" until TAS receives a recovery confirmation (custody scan, warehouse return or the Wiom Ops override); the 30-day LOST is the backstop only when none of those happens. The line shows only when no higher bucket has a member.
- **Where it bites:** The v2 home feed pickup card line, for approved but unconfirmed tasks.
- **Impact:** The CSP is told pickups are still being checked when the check has passed; the real wait is for a scan or warehouse return the CSP may not know it owes.
- **Do not compound:** Do not use VERIFICATION_PENDING, or the "being verified" count, as the signal that verification is undecided; read the verification status. Do not assume APPROVED completes a task. Any change to bucket rules must change the composer and its comment together and decide where approved-but-unconfirmed members go.
- **Related:** ISS-NBREC-02.
- **Evidence:** Appendix A.2, ISS-NBREC-103.

### ISS-NBREC-104 — "Start pickup" actually asks whether the Netbox is already back
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** A self-assigned CSP sees the primary button "पिकअप शुरू करें" (start pickup). Tapping it asks "क्या आप नेट बॉक्स वापस ले आए?" (did you bring back the Netbox?) with हाँ (yes) / नहीं (no). "No" only closes the sheet. "Yes" acknowledges the task (PENDING_PICKUP → IN_PROGRESS) and goes straight to the scan (or the photo wizard on retry). So "start" really means "I already have the Netbox, scan it now"; a CSP who taps start before going out and answers "no" cannot mark the pickup started. The label reuses a legacy key.
- **Where it bites:** The CSP app detail button and sheet; the TAS acknowledge transition.
- **Impact:** Confusing copy, and in this flow the acknowledged time records when the Netbox was in hand, not when the pickup started.
- **Do not compound:** Do not treat IN_PROGRESS or the acknowledged time from the CSP app as "CSP set out to collect"; it is set only after the CSP confirms the Netbox is in hand. Do not build a "pickup started" metric, SLA or nudge on it without changing this button. Any rename must change the button, the sheet and the start sequence together.
- **Related:** §5.4.
- **Evidence:** Appendix A.2, ISS-NBREC-104.

### ISS-NBREC-106 — A Technician removed from a pickup is never told
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** When a CSP reassigns a pickup from a Technician back to SELF, TAS emits `ES_NBREC_TASK_ASSIGNED` carrying only the new assignment (SELF, no member). csp-notification-service drops every assignment event that is not TEAM_MEMBER, so no push is sent; the event never names the previous assignee, so nothing could notify them anyway. The same applies to Technician A → Technician B: B is notified, A is not. The Technician's feed shows only cards whose executor is the caller, so the task simply vanishes; opening it by id returns 403.
- **Where it bites:** TAS assignment; csp-notification-service assignment pushes; the Technician's app feed and detail.
- **Impact:** A removed Technician may travel to the customer or keep a Netbox they no longer have a task for; a stale link returns 403.
- **Do not compound:** Do not rely on `ES_NBREC_TASK_ASSIGNED` to notify anyone except the new Technician. A "you were removed" notice needs TAS to add the prior assignee (or a separate event) and notification to stop filtering by assignee type; one without the other does nothing. Do not assume a Technician's feed keeps a reassigned task.
- **Related:** §5.3; §6; §19 Q36.
- **Evidence:** Appendix A.2, ISS-NBREC-106.

### ISS-NBREC-107 — Photo proof carries no GPS and no OCR flag
| Type | Severity | Status |
|---|---|---|
| SPEC-DIVERGENCE | S3 | CONFIRMED-IN-CODE |

- **What happens:** In the CSP app's photo proof, latitude and longitude are always null: the location capture has no production caller, deliberately, pending a product and consent decision. `is_ocr_verified` is never sent: the repository call has no such parameter, so the request default false applies, although the app tracks it. TAS accepts all three as optional, stores the OCR flag as false on the task and verification record, publishes it in `ES_NBREC_PROOF_SUBMITTED`, and forwards it to the verifier. No photo-quality check (blur, brightness) exists in the CSP app's NBREC code. SPEC-ONLY: the PRD requires these fields.
- **Where it bites:** The CSP app photo wizard → TAS submit-proof → task and verification record, `ES_NBREC_PROOF_SUBMITTED`, the verifier.
- **Impact:** The verifier and analytics never see OCR success or location for photo submissions; the stored OCR flag is uniformly false and meaningless; location-based fraud checks are impossible.
- **Do not compound:** Do not use the OCR flag, latitude or longitude on NBREC verification records or `ES_NBREC_PROOF_SUBMITTED` as signals. Do not wire device GPS into the location capture as a quick fix; the code forbids it pending a consent decision. Any change that sends the OCR flag must change the repository call's signature, not just the request object.
- **Related:** §5.4.
- **Evidence:** Appendix A.2, ISS-NBREC-107.

### ISS-NBREC-108 — A rescue lands the connection in PAUSED when no recharge window is open
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | NEEDS-PROD-DATA |

- **What happens:** CAEO emits `CAEO_RESCUE_INTENT` only on a customer recharge while its copy of the connection state is PENDING_DEACTIVATION (customer cancel does not emit it). Connection Lifecycle then asks the Renewal Validator for the active recharge window, falling back to its own last window end. If the window end is in the future, the connection goes ACTIVE and `CL_CONNECTION_ACTIVATED` (RESUME) is emitted. Otherwise it goes PAUSED (pause reason RESCUE, the P76 clock reset, pause count incremented) and only `CL_CONNECTION_RESCUED` is emitted. A code comment says the PAUSED branch deliberately keeps earlier behaviour. It resumes later on the Renewal Validator's `RECHARGE_CONFIRMED` (PAUSED → ACTIVE). How often a paying customer's rescue lands PAUSED depends on whether the validator opens the window before CAEO's rescue is processed.
- **Where it bites:** CAEO rescue intent → Connection Lifecycle rescue → later `RECHARGE_CONFIRMED`; connection state, pause metrics and consumers of `CL_CONNECTION_ACTIVATED`.
- **Impact:** A customer who paid during PENDING_DEACTIVATION can sit PAUSED, counted as a pause, until the validator's confirmation arrives; consumers keyed only on `CL_CONNECTION_ACTIVATED` learn of the rescue late. The pause count is inflated by rescues (nothing in Connection Lifecycle reads it).
- **Do not compound:** Do not assume a rescued connection is ACTIVE, or that `CL_CONNECTION_ACTIVATED` accompanies every rescue; listen to `CL_CONNECTION_RESCUED` and check the target state. Do not treat the pause count or reason RESCUE as a customer or expiry pause. Do not attribute rescue intent to customer cancellation. Any change to the window rule must keep the validator query and the fallback consistent.
- **Related:** ISS-NBREC-07; §11.3; §19 Q15.
- **Evidence:** Appendix A.2, ISS-NBREC-108.

### ISS-NBREC-109 — The deactivation reason never reaches the pickup task
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** `CL_DEACTIVATION_INITIATED` reaches Asset Custody with the deactivation reason, source and hold flags. Asset Custody reads none of them, stores none on the custody record, and does not put them on `DEVICE_ENTERED_CUSTOMER_RECOVERY`, which carries only ids, the entry time, correlation and the ₹200 display. TAS creates the pickup task from that event alone, so tasks from a customer return, an R15 expiry and a CSP exit look identical. TAS's install module reads the reason, but only to cancel install tasks.
- **Where it bites:** The Asset Custody → TAS handoff that creates the pickup task.
- **Impact:** The pickup task cannot vary priority, copy, SLA, payout or deduction by why the connection ended, or exclude cases such as a CSP exit. Analytics cannot split tasks by cause without joining back to Connection Lifecycle.
- **Do not compound:** Do not design NBREC rules that branch on deactivation cause using TAS data or `DEVICE_ENTERED_CUSTOMER_RECOVERY`. A feature that needs the cause must add it to that event, store it on the custody record (because Blocked-pickup confirm re-emits the event with no Connection Lifecycle event in hand) and update TAS's inbound record. Do not reuse the TAS install module's copy.
- **Related:** ISS-NBREC-81; §3.5.
- **Evidence:** Appendix A.2, ISS-NBREC-109.

### ISS-NBREC-111 — Asset Custody's replay check for deactivation never matches
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** For `CL_DEACTIVATION_INITIATED`, Asset Custody checks for a duplicate under a key built from the connection id and records the event under a key built from the Netbox id, so the two never match and a replay is never caught as a duplicate. The first pass cleared the Netbox's current connection, so on replay the lookup finds nothing and returns "unlinked signal", answered as HTTP 202, so it is absorbed without a change and not retried. The non-DEPLOYED branch logs and returns before recording the event, and before that check it has already failed any in-flight Netbox swap.
- **Where it bites:** Recovery start on deactivation; any in-flight swap on that Netbox.
- **Impact:** The replay mismatch itself is internal: replays show up as "unlinked signal" in logs and metrics, and the processed-event table never holds a matching row. Failing the in-flight swap is not internal. An active swap is PROVISIONAL, with the network replacement already done, so failing it leaves custody pointing at the swapped-out Netbox, and the pickup task then names a Netbox that is no longer at the home (→ ISS-NBREC-196). A non-DEPLOYED deactivation is never recorded yet still fails any active swap.
- **Do not compound:** Do not treat processed-event rows for this event as evidence that dedup works. Do not count "unlinked signal" logs or 202s as real unlinked Netboxes. Any new side effect added before the custody lookup will run again on every replay; fix the key mismatch first. Do not assume a non-DEPLOYED deactivation was recorded or reconciled. Do not describe the swap failure on deactivation as internal bookkeeping.
- **Related:** ISS-NBREC-08, ISS-NBREC-196; §11.2; §16.6.
- **Evidence:** Appendix A.2, ISS-NBREC-111.

### ISS-NBREC-113 — A report-unable LOST records no actor
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** When TAS cancels a task with `CSP_REPORTED_UNABLE`, Asset Custody moves the Netbox to LOST with a hard-coded prior status IDLE and reason `NOT_RECOVERED_FROM_CUSTOMER`, but never sets the actor type. Every other path into LOST does (timeouts SYSTEM, CSP declaration CSP, Wiom Ops mark OPS_USER), and the actor-type enum's own comment says it is recorded on every LOST Netbox. This path also hard-codes the prior status, while the timeout path for the same source state derives it.
- **Where it bites:** A Netbox marked LOST after report-unable.
- **Impact:** The Netbox summary's "marked by" is empty, error messages say the actor is "UNKNOWN", and any report or filter on the actor leaves these Netboxes out. The column is nullable, so nothing fails.
- **Do not compound:** Do not use the LOST actor type as complete attribution; report-unable losses carry null. To attribute these, use the reason `NOT_RECOVERED_FROM_CUSTOMER` with the audit log (note the timeout path writes the same reason with SYSTEM). To count time-based losses, use the 30-day sweep's audit row, reason `P_RECOVERY_MAX_WINDOW_ELAPSED` (triggered by `system`), which is written whatever the TAS task state, including for Netboxes whose task was already cancelled (for example by a Technician bind); do not classify sweep losses as "TAS FAILED with actor SYSTEM". Any new path into LOST must set the actor type; a fix here must choose it deliberately and reconcile the hard-coded prior status.
- **Related:** ISS-NBREC-05.
- **Evidence:** Appendix A.2, ISS-NBREC-113.

### ISS-NBREC-114 — Scan-confirmed payouts carry no connection id
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** On entry to CUSTOMER_RECOVERY_PENDING, Asset Custody copies the current connection id into the last connection id and clears the current one. The CSP custody-scan path then reads the **current** connection id (always empty in that state) into `DEVICE_RECOVERY_CONFIRMED`, and Compensation copies it into `COMP_RECOVERY_PAYOUT_ISSUED`. Payout events from CSP scans therefore carry no connection id. The inbound recovery path and the warehouse path read the right field.
- **Where it bites:** The CSP custody scan (CUSTOMER_RECOVERY_PENDING → IDLE) and the resulting payout event.
- **Impact:** Scan payouts cannot be tied back to the customer connection. No money is misdirected; only attribution joins lose these rows.
- **Do not compound:** Do not use the last connection id on `DEVICE_RECOVERY_CONFIRMED` or `COMP_RECOVERY_PAYOUT_ISSUED` to attribute pickups or payouts; it is empty for every scan recovery. Join by Netbox id and entry time, or use the TAS task's last connection id. Any new emitter in a post-recovery state must read the last connection id.
- **Related:** ISS-NBREC-60.
- **Evidence:** Appendix A.2, ISS-NBREC-114.

### ISS-NBREC-115 — The ₹50 is paid once per event, not once per Netbox
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** Compensation dedupes the payout on Netbox id + event id, and Asset Custody gives every emission a fresh random id, so the dedup blocks only redelivery of the same message. Once-per-episode rests entirely on custody's rule that all three emitters fire only on a CUSTOMER_RECOVERY_PENDING → IDLE (or RETURNED) move, with optimistic locking. Re-entry is legal (rescue then re-churn; Blocked-pickup correction from LOST or WRITTEN_OFF), and each later exit emits a new event that pays again. A double payout inside one spell would need two emitters to win the same transition, which the state guard prevents. Adjacent: the inbound recovery path sends a null entry time, so the 30-day gate is skipped there (ISS-NBREC-47).
- **Where it bites:** §9.1; Compensation's payout; custody's recovery emitters; Blocked-pickup re-entry.
- **Impact:** No double payout inside one spell. A Netbox that re-enters recovery earns again; whether that is intended depends on how an "episode" is defined. Repeats are detectable after the fact by Netbox id.
- **Do not compound:** Do not treat Compensation's idempotency as "one payout per Netbox" or "per episode"; it is per event. Any new path that emits `DEVICE_RECOVERY_CONFIRMED`, or any new transition into CUSTOMER_RECOVERY_PENDING, makes the Netbox payable again. If once-per-spell matters, key the payout on a recovery-spell id, but none exists: Asset Custody's custody episode spans dispatch to warehouse return, so one tenure can contain several CUSTOMER_RECOVERY_PENDING spells, and keying on it would refuse a legitimate second recovery after rescue and re-churn. Once-per-spell needs a new id, stamped on `DEVICE_ENTERED_CUSTOMER_RECOVERY`, under a name distinct from the custody episode (§4). Do not assume the 30-day gate applies on every path.
- **Related:** ISS-NBREC-11, ISS-NBREC-47.
- **Evidence:** Appendix A.2, ISS-NBREC-115.

### ISS-NBREC-116 — Every recovery payout is labelled "Customer Return" in the wallet
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** Compensation sets the payout's recovery type to its credit sub-type string: "RECOVERY_PICKUP" for `CSP_PICKUP`, otherwise "RECOVERY_RETURN". Payment Settlement tests whether the recovery type equals "CSP_PICKUP", which is never true, so it always writes `RECOVERY_RETURN` ("Recovery Payout — Customer Return"). The wallet type `RECOVERY_PICKUP` is never written, and warehouse returns are also labelled "Customer Return". The amount is correct.
- **Where it bites:** The Compensation → Payment Settlement payout mapping; the CSP wallet history label; reports splitting payouts by wallet type.
- **Impact:** A pickup reward is shown as a customer-return payout. Wallet analytics cannot tell pickups from returns or warehouse returns. The split survives only in the payout event's credit type and service logs.
- **Do not compound:** Do not use the wallet type or label as the signal for how a Netbox was recovered; use custody's recovery method or the payout event's credit type. Any fix must change both ends together and decide how `RETURNED_TO_WAREHOUSE` is labelled, since no wallet type exists for it. The fix does not touch the earnings screen, which reads Compensation's ledger and counts every paid method in one "pickup" section at the gross amount (§9.1).
- **Related:** ISS-NBREC-117, ISS-NBREC-167; §19 Q22.
- **Evidence:** Appendix A.2, ISS-NBREC-116.

### ISS-NBREC-117 — Customer-return and warehouse payouts send no notification at all
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** Notification forwards `COMP_RECOVERY_PAYOUT_ISSUED` to CleverTap only for credit type `RECOVERY_PICKUP`. For `CUSTOMER_RETURN` and `RETURNED_TO_WAREHOUSE` payouts the translator returns nothing and the handler drops the event, which suppresses both `compensation_pickup_credit_issued` and the paired `wallet_credit_posted`. No other path makes up for it: the wallet-balance event fires only on wallet state changes, not credits. A code comment cites a spec rule, so the filter is deliberate.
- **Where it bites:** csp-notification-service; CleverTap push and feed for recovery payouts.
- **Impact:** The ₹50 lands with no push or wallet-credit event. Money is correct. Whether a push shows even for pickups depends on CleverTap campaign setup.
- **Do not compound:** Do not assume every recovery payout produces a CleverTap event; only `CSP_PICKUP` does. Do not assume `wallet_credit_posted` fires for every credit. If you add a return or warehouse message, change the translator filter and decide whether the wallet-credit event should be sent separately (its deep link is the pickup belief-break page).
- **Related:** ISS-NBREC-116; §14.1.
- **Evidence:** Appendix A.2, ISS-NBREC-117.

### ISS-NBREC-118 — "₹50 added to your wallet" is shown before the payout is decided
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** After a successful scan, the CSP app shows "{amount} has been added to your wallet" as soon as the synchronous confirm returns; Compensation decides later (SLA gate, method eligibility, or drop). The amount is the task's commission display with a "₹50" fallback, and the gateway always sends that field empty for `NETBOX_PICKUP`, so the sheet effectively always shows the hard-coded ₹50. The app ignores the gateway's reward display, which carries the configured payout amount. The Technician's app passes an amount with the same fallback when the task reaches RESOLVED, but neither of its templates contains the amount or the word wallet, so a Technician sees only "pickup complete".
- **Where it bites:** The CSP app scan-success sheet; the Technician's app resolved dialog.
- **Impact:** If the payout parameter is not 5000, every scan claims the wrong amount. If Compensation denies the payout, the CSP is still told ₹50 was credited.
- **Do not compound:** Do not treat the scan sheet or the Technician dialog as evidence that a payout happened, or as the amount; the truth is Compensation's credit, `COMP_RECOVERY_PAYOUT_ISSUED` or the wallet entry. Do not reuse the commission field for NBREC amounts. If you show an amount before payout, take it from the reward display and word it as expected, not credited. Any change to the payout amount must update or remove these fallbacks.
- **Related:** ISS-NBREC-119, ISS-NBREC-58, ISS-NBREC-198 (the gateway's reward display can itself be a ₹50 fallback).
- **Evidence:** Appendix A.2, ISS-NBREC-118.

### ISS-NBREC-119 — The "recovery complete" banner never shows an amount
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** The CSP app's RESOLVED banner shows "रिकवरी पूरी हुई — {amount} मिले" (recovery complete — {amount} received) only when the commission display is non-empty; otherwise "रिकवरी पूरी हुई". The gateway hard-codes that field to empty for `NETBOX_PICKUP` on both the detail and the feed (a comment calls the Compensation integration deferred). The reward display is deliberately null once the task is not actionable, so it cannot fill the gap.
- **Where it bites:** The CSP app RESOLVED banner; the gateway detail and feed.
- **Impact:** The CSP never sees the earned amount on a resolved pickup, while the scan sheet (ISS-NBREC-118) has already claimed ₹50. Cosmetic.
- **Do not compound:** Do not assume the commission field carries any NBREC value. Do not fill it from the payout parameter alone; a resolved amount must come from the actual payout for that Netbox, because RESOLVED can happen with no payout. Do not reuse the reward display for RESOLVED.
- **Related:** ISS-NBREC-118.
- **Evidence:** Appendix A.2, ISS-NBREC-119.

### ISS-NBREC-120 — Non-repairable damage reuses the ₹200 non-recovery value
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** For a custody condition classified `DAMAGE_NON_REPAIRABLE`, Compensation prices the damage from the same value used for the Path B ₹200 (`deviceNonrecoveryChargePaise`, code default 20000), and exempts it from the age-band residual cap that applies to the other tiers. So changing the Path B charge silently changes the non-repairable damage charge, and that charge is flat, not age-based. SPEC-ONLY: a Compensation PRD diff says non-repairable should use the age-band residual, as for custody loss. Damage classification is currently unreachable (ISS-NBREC-163).
- **Where it bites:** §9.3 Damage; §12.
- **Impact:** A non-repairable return would cost ₹200 whatever the Netbox's age, and any tuning of the Path B charge moves it. The prod value may be overridden from Parameter Store.
- **Do not compound:** Do not change `deviceNonrecoveryChargePaise` thinking it only affects Path B. Check any change against the damage charge, or split the two values first. Do not assume non-repairable damage is age-banded or capped. Do not cite the PRD's residual formula as current behaviour.
- **Related:** ISS-NBREC-53, ISS-NBREC-121, ISS-NBREC-163.
- **Evidence:** Appendix A.2, ISS-NBREC-120.

### ISS-NBREC-121 — Damage and loss pricing put boundary-age Netboxes in different bands
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Age bands are computed two ways from the same month values. The damage cap uses inclusive cutoffs (≤ 12/24/36) and applies the ₹300 floor only in band 4. Path A loss pricing uses exclusive cutoffs (< 12/24/36) and applies the floor to every band. A Netbox exactly 12, 24 or 36 months old is in band N for damage and band N+1 for loss. Comments on the floor and band rates say "damage only", but Path A reads the same floor and cutoffs. At the code defaults the damage cap never binds (the raw damage amounts are ₹150 and ₹300, and the lowest residual is ₹300), so the mismatch changes money only if those values are overridden in Parameter Store.
- **Where it bites:** §9.3; Compensation's damage residual and Path A band calculation.
- **Impact:** Internal at defaults. If band months, rates, floor or damage amounts are retuned, boundary-age Netboxes are treated inconsistently, and a floor change moves Path A charges despite the comments.
- **Do not compound:** Do not treat "band 1–4" as one definition across damage and loss. Any change to the band cutoffs or the floor also changes Path A pricing. Do not assume a 12-month-old Netbox is band 1 everywhere. Do not rely on the damage cap as a live protection. If you unify the band logic, change both calculations and keep the quote endpoint consistent.
- **Related:** ISS-NBREC-14, ISS-NBREC-120.
- **Evidence:** Appendix A.2, ISS-NBREC-121.

### ISS-NBREC-122 — The write-off sweep can never fire while the retrieval window is shorter
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | NEEDS-PROD-DATA |

- **What happens:** One sweep moves RETRIEVAL_PENDING Netboxes older than `max-retrieval-window-days` to LOST (`RETRIEVAL_TIMEOUT`); another moves those older than `write-off-window-days` to WRITTEN_OFF. Both select only RETRIEVAL_PENDING on the same start date. If the retrieval window is shorter (local 30 vs 90) and both run, the Netbox always goes LOST first and the write-off sweep finds nothing. LOST → WRITTEN_OFF is legal but no sweep selects LOST. Write-off is still reachable through `EXIT_COMPLETED`, which writes off the exiting CSP's RETRIEVAL_PENDING Netboxes. Prod windows come from environment values and both sweeps run only when an external caller triggers them, so whether the sweep is dead in prod depends on config.
- **Where it bites:** §10 retrieval timeout and write-off; the two Asset Custody batch sweeps.
- **Impact:** Abandoned retrievals end as LOST (priced under Path A) rather than WRITTEN_OFF (which moves no money today), giving different money, notifications and exposure events. Only Netboxes still RETRIEVAL_PENDING at exit reach WRITTEN_OFF.
- **Do not compound:** Do not design on the write-off sweep firing for an ordinary overdue retrieval unless prod shows the write-off window is shorter. Any change to either window or sweep schedule changes which outcome a CSP gets; change them together and state which should win.
- **Related:** ISS-NBREC-48, ISS-NBREC-123, ISS-NBREC-183, ISS-NBREC-188; §19 Q3.
- **Evidence:** Appendix A.2, ISS-NBREC-122.

### ISS-NBREC-123 — Custody says a write-off liability was "cleared" that no ledger ever held
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** When a WRITTEN_OFF Netbox comes back (rescue or recharge reclaim to DEPLOYED, or a CSP scan to IDLE), Asset Custody zeroes its recorded liability and emits a reversal (a liability-reversal request, or `DEVICE_CUSTODY_RECONFIRMED` with kind `LIABILITY_CLEARED` and the cleared amount). Payment Settlement does nothing for WRITTEN_OFF, but the write-off itself never took money either (ISS-NBREC-48), so no money is wrong. The defect is the disagreement: custody comments call the write-off an "already-applied deposit offset", Payment Settlement says "no real ledger liability", the custody record carries a non-zero liability no ledger holds, and the CSP is told that amount was "cleared". SUSPECTED secondary hazard: Payment Settlement's reversal takes the newest loss due for the Netbox and CSP regardless of episode, and a late recovery after LOST emits no reversal, so a later write-off-and-rescue of the same Netbox with the same CSP could refund an older SETTLED loss due.
- **Where it bites:** §9.2 reversal; custody restore and scan of WRITTEN_OFF; Payment Settlement write-off, reconfirm and reversal handlers.
- **Impact:** No wrong money for a plain write-off then reversal. The custody liability figure and the "cleared" amount shown to the CSP are not backed by any ledger entry; a zero forfeiture row is written per write-off. The stale-due refund is a possible, unconfirmed leak.
- **Do not compound:** Do not treat the custody total liability or the "cleared" amount as money charged or refunded, or build CSP copy, dues screens or analytics on it. Do not trust custody comments calling the write-off a deposit debit. If write-off is ever made to debit the deposit, build the matching reversal in the same change. Do not assume the reversal is scoped to the current episode.
- **Related:** ISS-NBREC-48, ISS-NBREC-12.
- **Evidence:** Appendix A.2, ISS-NBREC-123.

### ISS-NBREC-125 — The ₹50 has no posture, fraud-hold or exit gate
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** Compensation pays the recovery payout after checking only the method, the per-event dedup and the 30-day SLA. It does not load posture: there is no restriction, FPV hold, fraud hold or suspension check (the bonus path has these) and no "CSP already settled" check (the support-disbursement and exit handlers have it). Payment Settlement credits the wallet with no wallet-state check. The SLA is also skipped on the main inbound path, because the entry time arrives null (ISS-NBREC-47).
- **Where it bites:** §9.1 other gates; §19 Q27; Compensation's payout; custody's recovery handler.
- **Impact:** A restricted, FPV-held, suspended or already-settled (exited) CSP still receives ₹50 per recovery. Inbound-confirmed recoveries are paid past the SLA. The custody LOST timer normally caps this, but it has its own window and scheduler.
- **Do not compound:** Do not assume the payout follows the bonus path's posture, fraud-hold or exit gates; it has none. Do not assume the 30-day SLA holds on inbound confirmations. Do not copy this handler as a template for a new credit type. Any gate added in Compensation must also be checked against the Payment Settlement credit path. Any SLA fix must read the recovery timestamp before clearing it.
- **Related:** ISS-NBREC-47.
- **Evidence:** Appendix A.2, ISS-NBREC-125.

### ISS-NBREC-126 — Many ways a Netbox comes back pay nothing
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** `DEVICE_RECOVERY_CONFIRMED`, the only payout trigger, is emitted in exactly three places, all leaving CUSTOMER_RECOVERY_PENDING: the inbound recovery confirm (→ IDLE), the CSP custody scan (→ IDLE) and a warehouse return from CUSTOMER_RECOVERY_PENDING. Nothing pays for: (a) a rescue or recharge reclaim to DEPLOYED, even from CUSTOMER_RECOVERY_PENDING, the same "Netbox recovered" situation that pays when it goes to IDLE; (b) accept-customer-return; (c) a LOST Netbox later found by CSP scan or self-revert; (d) a late recovery after LOST, because the warehouse-return payout requires the source state to be CUSTOMER_RECOVERY_PENDING.
- **Where it bites:** §9.1 eligibility; the custody restore, accept-return, LOST scan, self-revert, late-recovery and warehouse paths.
- **Impact:** A CSP who brings a Netbox back through any of these routes earns nothing, while an equivalent recovery to IDLE pays ₹50.
- **Do not compound:** Do not assume "Netbox came back" always means ₹50. Do not reuse `DEVICE_RECOVERY_CONFIRMED` for new recovery routes without checking its other consumers (TAS task closure) and the entry-time field. Any new payout route must use a paid recovery method. CSP copy promising ₹50 for found, rescued or returned Netboxes would be wrong today.
- **Related:** ISS-NBREC-09, ISS-NBREC-13.
- **Evidence:** Appendix A.2, ISS-NBREC-126.

### ISS-NBREC-127 — TDS on recovery credits depends on two flags that default to off
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | NEEDS-PROD-DATA |

- **What happens:** Both TDS flags default to false and their prod values are not in the repo. With `tds-register-on-credit-event-enabled` off, a recovery payout credit goes to the wallet with no TDS register entry. With `tds-batch-enabled` off, the pre-deduction cron and the ad-hoc trigger log "disabled" and do nothing. The same flags gate TDS on other income credits. The recovery credit type is classified (DIRECT, section 194H), so turning the flag on would register these credits.
- **Where it bites:** Payment Settlement wallet credits for recovery payouts; the TDS register and batch; any CSP tax view.
- **Impact:** If prod has the flags off, recovery rewards and other income credits reach the wallet with no TDS registered or deducted: a tax-compliance exposure for Wiom, not a wrong payout. Only prod config or the boot log shows which.
- **Do not compound:** Do not assume TDS is deducted on recovery or any CSP credit unless the prod flags are confirmed true. Do not design net-of-TDS amounts in CSP copy on this code. Do not treat the recovery credit type as unclassified. A new credit type must add a TDS mapping row and register behind the same flag.
- **Related:** §9.1; §19 Q5.
- **Evidence:** Appendix A.2, ISS-NBREC-127.

### ISS-NBREC-129 — If the free allowance cannot be computed, carry fee pauses until the age limit
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** When the Carry Fee Idle Days Threshold passes, Asset Custody first checks the age limit Y, then reads V. V is missing only when the CSP has no stored allowance at all and the first-use computation (a call to Connection Lifecycle) fails. Then nothing is written, the Netbox stays WITHIN_THRESHOLD and is retried next run; only a warning log is emitted, with no metric or alert. The fee-free period is bounded: it ends when Connection Lifecycle answers, when the monthly job succeeds, or at age Y. A CSP with any earlier month's V uses that stale value and never reaches this branch.
- **Where it bites:** The Asset Custody daily accrual; the WITHIN_THRESHOLD state; the CSP sees no notice and no charge.
- **Impact:** For a newly onboarded CSP during a Connection Lifecycle outage, Netboxes past the Carry Fee Idle Days Threshold are neither exempted nor notified for up to Y days. Wiom loses fee revenue; this is a deliberate fail-safe.
- **Do not compound:** Do not assume every Netbox past the Carry Fee Idle Days Threshold leaves WITHIN_THRESHOLD on the next run. Do not use WITHIN_THRESHOLD as proof the Netbox is still inside the Carry Fee Idle Days Threshold; compare the threshold end date with today. Any monitoring of the free allowance must alert on the "V unavailable" logs. Do not remove the age-limit-first ordering.
- **Related:** ISS-NBREC-128.
- **Evidence:** Appendix A.2, ISS-NBREC-129.

### ISS-NBREC-130 — The carry-fee overflow sweep on wallet credits never finds anything
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Every positive wallet credit first sweeps PENDING loss dues with category `CARRY_FEE_OVERFLOW`, and reconciliation explicitly skips that category. No code ever creates such a due: carry-fee overflow is written to the liability ledger instead. So the sweep always returns 0 and the skip filters nothing. The liability auto-adjust is computed on the gross credit, not the post-sweep amount; harmless only because the sweep is always 0.
- **Where it bites:** Payment Settlement wallet credits (including recovery payouts); loss dues; the liability ledger; reconciliation.
- **Impact:** None today. If anything began creating such dues, one credit would be spent twice (sweep plus auto-adjust on the gross amount).
- **Do not compound:** Do not treat loss dues as where carry-fee overflow lives; it lives in the liability ledger. Do not start writing `CARRY_FEE_OVERFLOW` dues without first making the auto-adjust use the post-sweep amount. Do not count the sweep or the skip as live settlement paths.
- **Related:** §9.1.
- **Evidence:** Appendix A.2, ISS-NBREC-130.

### ISS-NBREC-131 — The "credit due date" on a scheduled refund is always empty
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Asset Custody reads a credit due date from Payment Settlement's collection-status response, but that response has no such field, so the value is always null, including when the reversal kind is `CREDIT_SCHEDULED`. The null flows into the LOST confirm and scan-resolve responses and through the gateway. The CSP app maps the field but no screen shows it, so nothing visibly wrong appears today.
- **Where it bites:** Asset Custody confirm-LOST and scan-resolve responses; the gateway; the CSP app custody model.
- **Impact:** None visible today. Any UI that starts showing "credit expected by <date>" would always show blank.
- **Do not compound:** Do not design CSP copy that shows when a reversed charge will be credited from this field; it is always null. If a date is needed, Payment Settlement must compute and return it, and Asset Custody's parsing must match. Do not derive it in the app.
- **Related:** ISS-NBREC-87.
- **Evidence:** Appendix A.2, ISS-NBREC-131.

### ISS-NBREC-132 — Refund pushes label the refund amount as "deducted"
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | NEEDS-PROD-DATA |

- **What happens:** The CleverTap event `device_recovered_sd_refund_scheduled` (money going back to the CSP Security Deposit) puts the refund amount under the data key `sd_deducted`, and the wallet refund push does the same with `wallet_deducted`. The number is right (the refund equals what was deducted). Whether a CSP sees a refund described as a deduction depends on the CleverTap template copy, which is not in any repo.
- **Where it bites:** The two CleverTap refund events for LOST Netboxes later found.
- **Impact:** At worst a refund push frames the amount as a deduction.
- **Do not compound:** Do not infer from these key names that money was taken; on these two events the value is the amount being returned. Do not reuse the keys for new refund copy. If keys are renamed, change the CleverTap templates in the same release.
- **Related:** ISS-NBREC-87; §19 Q34.
- **Evidence:** Appendix A.2, ISS-NBREC-132.

### ISS-NBREC-133 — The app's optimistic "CUSTODIED" after accept-return contradicts the backend
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** The app's accept-return confirmation shows the Netbox moving DEPLOYED → CUSTODIED with return and report-condition actions. The backend actually moves it DEPLOYED → IDLE → RETRIEVAL_PENDING with initiator SYSTEM, so the return cannot be cancelled. This is latent: the only production caller is a parameter the Netbox detail screen declares but never invokes, and the Accept Return list now routes to the pickup detail instead.
- **Where it bites:** The CSP app Netbox detail and accept-return flow; Asset Custody deactivate-and-return.
- **Impact:** None today. If re-wired, the CSP would see CUSTODIED with a return button for a Netbox already in a non-cancellable return, until a refresh; a tap in that window would fail.
- **Do not compound:** Do not re-wire that confirmation from any new UI without first changing its optimistic state to RETRIEVAL_PENDING with no CSP actions. Do not use the app's optimistic state as the custody state after accept-return. Treat the live accept-return route as the pickup detail.
- **Related:** ISS-NBREC-09, ISS-NBREC-21.
- **Evidence:** Appendix A.2, ISS-NBREC-133.

### ISS-NBREC-134 — `DEVICE_RETURN_REQUESTED` misses most returns and has no consumer
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Asset Custody publishes `DEVICE_RETURN_REQUESTED` from three places only: CSP initiate-return, batch initiate-return and accept-customer-return. Each is commented "on every RETRIEVAL_PENDING transition", but most moves into RETRIEVAL_PENDING emit nothing of the kind: the carry-fee cap recall, the uncalled recall, exit retrieval, the S5 fan-out, the inbound swap and the swap-saga commit. (The paused-return conversion is not a transition.) The event is not in Asset Custody's registered producers, and no other service or shared contract references it. A registry subscriber outside these repos cannot be ruled out. How a system-recalled or exit-retrieved Netbox gets a physical pickup scheduled is UNKNOWN.
- **Where it bites:** Asset Custody moves into RETRIEVAL_PENDING (§10); the event contract (§15).
- **Impact:** Any downstream that relies on this event to schedule pickup sees only CSP-initiated returns. Within the CSP platform nothing consumes it, so as built it is a dead contract.
- **Do not compound:** Do not use `DEVICE_RETURN_REQUESTED` as the signal that a Netbox needs pickup or entered RETRIEVAL_PENDING. For a complete signal use the custody change to RETRIEVAL_PENDING, or add the emit at every transition. Any new path into RETRIEVAL_PENDING must decide its pickup signal. Do not assume a CSP-platform consumer exists.
- **Related:** ISS-NBREC-37, ISS-NBREC-40.
- **Evidence:** Appendix A.2, ISS-NBREC-134.

### ISS-NBREC-135 — Every NBREC action is labelled permission "ANY"
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | NEEDS-PROD-DATA |

- **What happens:** TAS's allowed-actions list hard-codes permission "ANY" on every action (ACKNOWLEDGE_PICKUP, REPORT_UNABLE_TO_RECOVER, SUBMIT_FRONT_PHOTO); a comment says all NBREC actions are for Owner, Admin and Technician. The gateway passes it through. Enforcement is separate: each command carries its own named permission, and two action ids differ from those names (SUBMIT_FRONT_PHOTO vs SUBMIT_PROOF, REPORT_UNABLE_TO_RECOVER vs REPORT_UNABLE). Whether "ANY" disagrees with enforcement depends on the Permit.io policy in prod, and ISS-NBREC-19 shows the check does nothing anyway.
- **Where it bites:** §2 Admin; §11.5; §13.1; the gateway feed.
- **Impact:** If prod restricted a command by role, a Technician would see a button marked ANY that fails. If not, the field carries no information. Either way the app cannot derive role gating from it.
- **Do not compound:** Do not use the allowed-action permission as the source of truth for role gating. Do not map action ids to permission names by name. Any role restriction must change the Permit.io policy and the permission value together.
- **Related:** ISS-NBREC-19.
- **Evidence:** Appendix A.2, ISS-NBREC-135.

### ISS-NBREC-136 — The Hub NBREC screen is open to more staff than its permissions suggest
| Type | Severity | Status |
|---|---|---|
| TRUST | S3 | CONFIRMED-IN-CODE |

- **What happens:** The Hub "Netbox Pickup Tickets" menu entry also opens for the generic `CSP_LIST` permission. `CSP_ASSET_NETBOX_PICKUP_TICKET_RESULT` gates only the menu entry. The page route has no guard, so any authenticated Hub user can open it directly. The backing gateway endpoint has no user token or permission check. Inside the page, only the evaluate, confirm and change-status buttons are permission-wrapped, client-side.
- **Where it bites:** Hub CSP Asset → Netbox Pickup Tickets; the gateway internal NBREC endpoints.
- **Impact:** Staff with only `CSP_LIST`, or no NBREC permission at all via a direct URL, can view pickup tasks with customer, CSP and photo data. Mutating actions are gated only client-side, and the server endpoint has no user check. Internal only.
- **Do not compound:** Do not treat Hub menu visibility or the `CSP_ASSET_NETBOX_PICKUP_*` permissions as an access boundary. Any new NBREC Hub action that needs role restriction must add a server-side check. Do not add behaviour keyed on the result permission expecting it to gate anything.
- **Related:** ISS-NBREC-59; §11.5.
- **Evidence:** Appendix A.2, ISS-NBREC-136.

### ISS-NBREC-137 — The UPI reminder cooldown lives only in the browser
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** The Hub "Send UPI reminder" 12-hour cooldown is stored in browser storage per account; another browser, another agent or cleared storage can resend at once. The backend checks only whether a UPI ID already exists before triggering `customer_care_triggered_addUPIID`. Entry into ROUTER_PICKED_BUT_NO_UPI fires one automatic message (`router_pickup_resolved_upi_missing`), and no recurring schedule exists; whether the orchestrator workflow itself repeats is UNKNOWN.
- **Where it bites:** §7 step 6; §14.2.
- **Impact:** Customers can get duplicate "add UPI" messages from repeated clicks. Orders stuck without a UPI ID get one nudge and nothing after it unless an agent acts, so the refund can sit unclaimed.
- **Do not compound:** Do not rely on the Hub cooldown as a rate limit; add a server-side throttle if needed. Do not assume a recurring reminder schedule exists; any cadence design must add the scheduler and confirm the workflow's behaviour.
- **Related:** ISS-NBREC-95; §19 Q34.
- **Evidence:** Appendix A.2, ISS-NBREC-137.

### ISS-NBREC-139 — Late-fee messages at order creation fire on day 0 only, or both at once
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** At order creation the late fee is computed against now, so days since creation is 0 and the fee is 0 unless a tier starts at day 0. So the creation-time trigger for `router_pickup_upi_submitted_late` (UPI ID present and fee > 0) never fires for the usual tier shape, where the first slab is 0. The late message can fire only later, when a UPI ID is submitted after a scheduled step-up raised the fee. The "fee ≤ 0" guard on `router_pickup_upi_submitted_pickup_requested` exists only on the update path; on creation it fires whenever self-drop is off and a UPI ID is given. If a day-0 tier with a fee were configured, a new order with a UPI ID would fire both pickup-requested and late, and a self-drop one would fire both self-drop and late. Polygon seeds no tiers. Side note (NEEDS-PROD-DATA): the order's creation time uses the server's default time zone while the fee calculation uses UTC; if prod is not UTC, slab boundaries shift.
- **Where it bites:** Order creation messages; §9.4; §14.2.
- **Impact:** Messages only. With a 0-fee first slab, no late message at creation, as intended. With a day-0 fee tier, two conflicting messages at creation.
- **Do not compound:** Do not treat the creation-time late trigger as live; late-fee messages come from step-ups (`router_pickup_no_action_slab_change`) and from UPI submission after accrual. Do not assume the create and update paths select messages the same way; any change must be made in both. Do not configure a day-0 fee tier without fixing the double trigger. Do not rely on the creation time and the fee calculation sharing a time zone.
- **Related:** ISS-NBREC-70, ISS-NBREC-140.
- **Evidence:** Appendix A.2, ISS-NBREC-139.

### ISS-NBREC-144 — The payout event's amount is 100× too small
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** For payouts, payments-service stores the transaction amount in **rupees** (truncated to a whole number), while Razorpay gets the right amount because the client converts to paise. The event builder treats the stored amount as paise and divides by 100 again, so payout SUCCESS and FAILED events report an amount 100× too small (₹450 shows as 4.50). customer-java reads only the status and order reference, so there is no effect today. The same mismatch means payout rows hold rupees while payment rows hold paise.
- **Where it bites:** payments-service payout transactions and payout events; customer-java's payout consumer.
- **Impact:** Internal today. Any future consumer, reconciliation or report reading the event amount or the payout row amount will be off by 100×, and mixing payout and payment rows mixes units.
- **Do not compound:** Do not use the payout event amount, or a payout row's amount, as the refunded value; use the order's refund amount or Razorpay's record. Do not add logic that reads the event amount until the publisher is fixed; a fix must also store payout rows in paise and migrate any report. customer-java maps every non-SUCCESS status to FAILED, so do not add a PENDING payout event without changing that.
- **Related:** ISS-NBREC-65.
- **Evidence:** Appendix A.2, ISS-NBREC-144.

### ISS-NBREC-145 — The "next slab" date in three customer messages is the current slab's
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** Every customer profile service message that sends slab dates puts the current slab's end date into `nextSlabExpiryDate`. The correct next-slab date is computed but never read. Three messages are affected: `router_pickup_ticket_created`, `router_pickup_no_action_slab_change` and `router_pickup_upi_submitted_self_drop`. With a late-fee config the orchestrator gets two identical dates; without one, both are null. Whether a live template shows the variable is UNKNOWN.
- **Where it bites:** The variables of those three messages; any template showing the next late-fee deadline.
- **Impact:** A template using the variable shows the wrong late-fee deadline. This becomes S2 if a live template renders it.
- **Do not compound:** Do not treat `nextSlabExpiryDate` as a real next-slab date in any template, analytics or new message; compute it properly, or fix all three call sites together. Do not copy these blocks for new messages.
- **Related:** §14.2; §19 Q34.
- **Evidence:** Appendix A.2, ISS-NBREC-145.

### ISS-NBREC-146 — The backend never verifies the UPI ID it will pay to
| Type | Severity | Status |
|---|---|---|
| TRUST | S3 | CONFIRMED-IN-CODE |

- **What happens:** The customer profile service accepts any UPI ID containing "@" and 5–100 characters long, and never calls VPA verification. The only real check is in the customer app, which calls payments-service's verify-VPA and saves only on VALID. The payout path checks only that the UPI ID is not blank. In QA, verify-VPA is stubbed to report every address VALID; in prod the stub is off.
- **Where it bites:** The two customer SD create endpoints, for any caller other than the app's UPI screen; the stored UPI ID becomes the payout destination.
- **Impact:** An unverified UPI ID can be saved and paid to. In prod the app path is protected by the real check. In QA a VALID result proves nothing.
- **Do not compound:** Do not assume a stored UPI ID has been verified. Do not add new UPI entry points that skip verify-VPA, or move verification into the customer profile service. Do not use QA results as evidence that verification works.
- **Related:** §3.2.
- **Evidence:** Appendix A.2, ISS-NBREC-146.

### ISS-NBREC-148 — Order creation from customer-java drops the CSP mobile and logs a false failure
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** (1) When customer-java creates an order, it sends the key "partnerMobileNumber", but the request field is named "partnerMobile", so the value is dropped. The customer profile service looks up the CSP itself and uses the request value only when that lookup returns nothing, so this is largely masked. (2) customer-java's client declares a Boolean response, but the endpoint returns a JSON object, so decoding is expected to fail after the order has already been created, and the caller logs "Failed to create security deposit order" (inferred from code; no decode was run).
- **Where it bites:** customer-java's R15/R25 order creation; the order's CSP mobile (fallback path only); customer-java logs and alerts.
- **Impact:** Mostly internal: logs report a failure even when the order exists, and the CSP mobile can be null when the profile service's own lookup finds nothing.
- **Do not compound:** Do not use that log line, or the client's Boolean result, as a signal of whether an order exists; query the order status. When adding fields to this request, use the exact field names. Do not assume other Boolean-typed methods on the same client decode correctly.
- **Related:** ISS-NBREC-31, ISS-NBREC-67.
- **Evidence:** Appendix A.2, ISS-NBREC-148.

### ISS-NBREC-149 — Deeplinks and chat CTAs bypass the return-eligibility checks
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** The Manage "return net-box" row requires the raise-return flag, a non-zero deposit and ACTIVE or GRACE. The `returnboxpage` deeplink checks only ACTIVE/GRACE and no pickup. The chat CTAs `dropPickupSelectionPage`, `netboxReturnMethodPage`, `enterUPIID`/`enterUPIId` open the return or UPI screens with no checks. The recovery screen re-fetches the deposit but does not gate on it, and the backend does not reject zero-deposit customers; with no order, it creates the pickup before even fetching the deposit. When the bot shows these CTAs is decided by chat config outside code (UNKNOWN).
- **Where it bites:** The `returnboxpage` deeplink and chat CTAs; downstream order creation, pickup and deactivation.
- **Impact:** A customer the Manage row would treat as ineligible can reach the return flow and create a pickup and a ₹0 order. Consistency depends on deeplinks and chat config never reaching ineligible customers.
- **Do not compound:** Do not assume the Manage-row eligibility protects the return flow; it is enforced only on that row. Any new entry point must apply the same checks, or move them into the screen or backend. Do not use the presence of a chat CTA as evidence of eligibility.
- **Related:** ISS-NBREC-71, ISS-NBREC-72; §3.2.
- **Evidence:** Appendix A.2, ISS-NBREC-149.

### ISS-NBREC-150 — The pickup-created event re-runs the pickup routine
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | NEEDS-PROD-DATA |

- **What happens:** customer-java's consumer of `ticket.created.pickup-netbox` (bound in prod) calls the pickup routine for any `ROUTER_PICKUP` payload, which sends another legacy pickup request and another deactivation with a fresh event id; customer-java has no open-record or self-produced-event check. The producer (ticket-service-java) is not readable, so whether it fires for records created from customer-java's own request is UNKNOWN, as is which service consumes the legacy queue in prod. If it is the legacy ticket service, its per-NAS check stops a loop while a recent open record exists, but it closes records older than 50 days and creates a new one. In Connection Lifecycle a repeat is not caught by dedup but is rejected by the state machine, and customer-java swallows the error.
- **Where it bites:** customer-java's pickup-created consumer → the legacy queue and Connection Lifecycle deactivation.
- **Impact:** Worst case a duplicate legacy request and deactivation per pickup. Remaining risks: a late or redelivered event re-deactivating a customer who cancelled in between, and error-log noise. A real loop needs a consumer with no open-record check and a producer that emits for every record.
- **Do not compound:** Do not route new pickup creation through a path that also emits this event without confirming customer-java will not re-issue the request and deactivation. Do not rely on Connection Lifecycle's event-id dedup; each call gets a new id. Do not assume the legacy queue consumer dedupes. Any change to pickup cancel must account for a later redelivered event.
- **Related:** ISS-NBREC-82; §19 Q8.
- **Evidence:** Appendix A.2, ISS-NBREC-150.

### ISS-NBREC-151 — Managers get pickup tasks and SD deductions but not the related money pushes
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** csp-notification-service picks recipients from a fixed event-to-role map. These go only to OWNER and MANAGER_PLUS: the pickup payout, the Path A wallet deduction, `SD_TOPUP_REQUIRED`, `SD_MINIMUM_BREACH_EXECUTED` and the carry-fee push (also wallet-balance, connection-credit and support-disbursement events). Comments say money events deliberately stay at OWNER and MANAGER_PLUS. The rule is inconsistent: MANAGER gets the pickup task but not its payout, and gets the SD deduction push but not the SD top-up or breach pushes. The payout amount itself has no in-repo prod value. A Parameter Store override of the map is possible but not visible.
- **Where it bites:** §2 Admin; §14.1.
- **Impact:** A CSP user with only MANAGER is told to do pickups and sees SD deductions, but gets no push when the pickup credit lands, when a Path A loss is taken from the wallet, when SD needs a top-up or when breach enforcement runs, and can miss the Top Up Deadline. Only awareness is affected.
- **Do not compound:** Do not assume every user who receives NBREC task pushes also receives the money pushes for those tasks; recipients are per event. A new money push must state its roles and whether MANAGER is included. Do not take ₹50 as fixed. To change recipients, edit the role map and check for a Parameter Store override; the translators never filter by role.
- **Related:** ISS-NBREC-117; §14.1.
- **Evidence:** Appendix A.2, ISS-NBREC-151.

### ISS-NBREC-153 — Six NBREC events have no consumer and no push
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** TAS publishes ten NBREC events. Only four have a subscriber in readable repos: task created and task assigned (notification), task cancelled and recovery confirmed (Asset Custody). Nothing subscribes to `ES_NBREC_PICKUP_ACKNOWLEDGED`, `ES_NBREC_PROOF_SUBMITTED`, `ES_NBREC_VERIFICATION_APPROVED`, `ES_NBREC_VERIFICATION_REJECTED`, `ES_NBREC_CANDIDATE_COMPLETED` or `ES_NBREC_CANDIDATE_FAILED`; with no routes, the publisher drops them. Notification has push translators only for task created and task assigned (plus the payout). Acknowledge, proof, verification, deadline, completed, cancelled and failed therefore send no push. The deadline reasons are not published as events at all. Subscriptions live in the routing registry, so an unmapped service (for example csp-attention-framework-service) could hold one (UNKNOWN).
- **Where it bites:** §14.1; §15.
- **Impact:** The CSP and the Technician get no push when proof is rejected, a deadline nears or passes, or a task completes or fails. No downstream system reacts to COMPLETED or FAILED through the event bus. Users must check the app.
- **Do not compound:** Do not design anything that depends on these six events being acted on today. Custody changes come from recovery-confirmed and task-cancelled, not COMPLETED. Adding a push takes a subscription, an endpoint, a translator, a role-map entry and a CleverTap campaign. Check prod registry rows before claiming nothing consumes them.
- **Related:** ISS-NBREC-03, ISS-NBREC-35.
- **Evidence:** Appendix A.2, ISS-NBREC-153.

### ISS-NBREC-155 — Wiom Hub cannot mark a recovering Netbox lost, whatever the config says
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Wiom Ops mark-lost is gated twice. The backend gate is `ops.custody-loss.states` (no default; checked at quote and again at confirm); QA allows IDLE, CUSTODIED and RETRIEVAL_PENDING, and the prod value is UNKNOWN. Wiom Hub also hard-codes the same three states and shows "Mark as lost" only for them. So Hub can never mark a CUSTOMER_RECOVERY_PENDING Netbox lost; the state machine's CUSTOMER_RECOVERY_PENDING → LOST edge serves only the recovery timeout. If prod config ever differs from Hub's list, a state the backend allows but Hub omits gets no button, and a state Hub shows but the backend omits gets a quote blocked with `MARK_LOST_STATE_NOT_MARKABLE`, a code Hub does not handle.
- **Where it bites:** §2 Wiom Ops; §8; §12; §19 Q3.
- **Impact:** Recovering Netboxes go LOST only through the timeout or report-unable. Changing the backend list alone does not change Hub.
- **Do not compound:** Do not treat `OPS_CUSTODY_LOSS_STATES` as the single control; change Hub's list together with it. Do not assume the Wiom Ops team can mark recovering Netboxes lost, or use the state-machine edge as evidence that it may. Any change to markable states must also add Hub handling for `MARK_LOST_STATE_NOT_MARKABLE`. Confirm the prod value before stating it.
- **Related:** §8.
- **Evidence:** Appendix A.2, ISS-NBREC-155.

### ISS-NBREC-157 — The Blocked-pickup window's 5–30 minute range is not enforced
| Type | Severity | Status |
|---|---|---|
| SPEC-DIVERGENCE | S3 | CONFIRMED-IN-CODE |

- **What happens:** `blocked-pickup-correction-window-minutes` is checked only as required and at least 1; the spec range 5–30 is not enforced (a code comment says so). The value sets both when the result check fires and when the result changes from `AWAITING_TASK` to `CORRECTED_BUT_NOT_RAISED`, which logs a warning that reaches support through an alert. A Parameter Store value outside 5–30 triggers it; the prod value is UNKNOWN.
- **Where it bites:** §12; the Blocked-pickup flow.
- **Impact:** Too small a value raises false "corrected but not raised" alerts before TAS could normally create the task; too large a value leaves real failures as `AWAITING_TASK` for hours with no alert. No money moves.
- **Do not compound:** Do not assume the deployed window is 10 minutes or within 5–30; read the prod value first. Do not treat `CORRECTED_BUT_NOT_RAISED` as proof TAS failed; it only means the window passed. A design depending on the range must add the bounds in code.
- **Related:** ISS-NBREC-112.
- **Evidence:** Appendix A.2, ISS-NBREC-157.

### ISS-NBREC-158 — Asset Custody's 7-day recovery window is read by nothing
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Asset Custody binds `recovery-window-seconds` (7 days) with no fallback, so a missing key stops startup although the field defaults to 604800. Nothing in the service reads it. The live 7-day pickup deadline comes from TAS's own `recovery-window-days`. Only the sibling `recovery-max-window-seconds` (30 days, auto-LOST) is used by Asset Custody.
- **Where it bites:** §12; the recovery window and pickup deadline.
- **Impact:** Changing Asset Custody's value does nothing, while TAS keeps its own; the two copies can disagree unnoticed. Its only real effect is that the service cannot start without it.
- **Do not compound:** Do not change the pickup deadline through Asset Custody's `recovery-window-seconds`; it is TAS's `recovery-window-days`. Do not delete the key without first adding a default or removing the binding. Do not confuse it with `recovery-max-window-seconds`, which is live.
- **Related:** ISS-NBREC-96.
- **Evidence:** Appendix A.2, ISS-NBREC-158.

### ISS-NBREC-159 — Carry fee and loss settlement each keep their own "1st and 16th"
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | NEEDS-PROD-DATA |

- **What happens:** Payment Settlement's `loss-cadence-days-of-month` is bound with no fallback and read from its own Parameter Store path; Asset Custody's carry-fee `cadence-days-of-month` falls back to 1,16 and is read from a different path. Only comments require them to match, and a Payment Settlement comment wrongly says they share one path. Payment Settlement's cadence alone decides loss settlement (the due date, the reconciliation gate, the cron and the mark-lost preview); Asset Custody's alone decides carry-fee start and "about to be charged" windows. Each service is consistent with itself, so the mark-lost preview matches loss settlement; what diverges is carry-fee timing against loss timing. Whether prod values differ needs prod data.
- **Where it bites:** §12; carry-fee cadence against loss-settlement cadence.
- **Impact:** If prod values differ, carry fees start on one set of days and loss deductions settle on another, breaking the one-cadence assumption in specs and CSP copy.
- **Do not compound:** Do not assume a single platform cadence; change both values together. Do not use carry-fee dates as the loss deduction date; loss dates come only from the due. Do not rely on the "shared path" comment.
- **Related:** §9.2; §19 Q5.
- **Evidence:** Appendix A.2, ISS-NBREC-159.

### ISS-NBREC-160 — "This ticket will close automatically" — nothing closes it
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** Once a pickup is COMPLETED (shown as RESOLVED), the app shows "यह टिकट {hours} घंटे में अपने आप बंद हो जाएगा।" (this ticket will close automatically in {hours} hours). `{hours}` is `ES_NBREC_AUTO_CLOSE_HOURS`, which TAS reads only to put on the detail response (the gateway and app substitute 48 for 0 or null). Nothing uses it otherwise: there is no auto-close job, and COMPLETED is already terminal. The finished pickup stays in its group only while its last attention time is within `pickup-terminal-retention` (30 days), which can be anywhere from 0 to 30 days after completion (ISS-NBREC-176). "ठीक है" (OK) only goes back.
- **Where it bites:** §5.2; §12.
- **Impact:** CSPs are told the item will disappear in about 48 hours, but it stays listed for up to 30 days, or vanishes at once for an old pickup. Misleading copy only.
- **Do not compound:** Do not treat `ES_NBREC_AUTO_CLOSE_HOURS` as a behavioural timer; visibility is controlled by `pickup-terminal-retention`, counted from the last attention time. Do not cite 30 days as a guaranteed visibility period. Do not design anything that waits for an "auto-close" event or state. To make the copy true, change it to match retention or drive both from one value.
- **Related:** ISS-NBREC-176; §5.2.
- **Evidence:** Appendix A.2, ISS-NBREC-160.

### ISS-NBREC-161 — The PLATFORM_TAKEOVER card line is not built
| Type | Severity | Status |
|---|---|---|
| SPEC-DIVERGENCE | S3 | CONFIRMED-IN-CODE |

- **What happens:** The pickup group card line can come from only nine buckets. The spec's tenth, PLATFORM_TAKEOVER ("Wiom {x} पिकअप पर काम कर रहा है", Wiom is working on {x} pickups), is left out on purpose, because no NBREC state, reason or flag expresses a takeover. The PLATFORM_TAKEOVER strings in TAS belong to the service-task family, not NBREC.
- **Where it bites:** §5.1; the v2 home feed pickup card.
- **Impact:** When Wiom takes over a pickup, the CSP's card never says so; takeover is not modelled in NBREC.
- **Do not compound:** Do not assume a takeover state or signal exists for NBREC, and do not reuse the service-task family's PLATFORM_TAKEOVER as an NBREC signal. Adding the line first needs a takeover state or flag in TAS, then a new bucket; bucket order is priority order.
- **Related:** ISS-NBREC-36.
- **Evidence:** Appendix A.2, ISS-NBREC-161.

### ISS-NBREC-162 — The dormant NBREC-specific detail screen and the attempt counter are commented out
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** (1) The CSP app comments out the dormant NBREC-specific detail screen ("REVERT: … uncomment"), which had explicit acknowledge and an attempt counter, and defines a report-unable link that is never rendered (`NbrecDrilldownContent.kt:541-549`, no call site; the CTA bar at :637-690 ignores `onReportUnable`), so in both screens report-unable is reachable only from the `TaskDrilldownScreen` overflow (:449-450); the live screen is the generic pickup detail. Report-unable is still reachable from the overflow for PENDING_PICKUP and IN_PROGRESS; explicit acknowledge has no entry point. (2) The attempt footnote (attempts n of max, or the final follow-up text) is commented out. (3) No commented-out assignee-aware proof guard exists in the app; the main button starts the pickup only when self-assigned, but the overflow "Ticket resolve करें" has no executor check. (4) The same-run carry-fee cap recall is live (rejected part of the original claim).
- **Where it bites:** §5.2; the CSP app pickup detail.
- **Impact:** CSPs never see attempts used or left, and have no explicit acknowledge step. The owner or an Admin can open the proof flow from the overflow even when the pickup is delegated.
- **Do not compound:** Do not design assuming the app shows an attempt counter or an explicit acknowledge step. Do not count the commented screen as live when changing pickup UX. Do not rely on the app to stop a non-assignee submitting proof; enforce it server-side. Do not log the cap recall as disabled; it is live.
- **Related:** ISS-NBREC-63, ISS-NBREC-99.
- **Evidence:** Appendix A.2, ISS-NBREC-162.

### ISS-NBREC-163 — Internal recovery, late recovery and damage classification have no caller
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Four Asset Custody endpoints that change Netbox state have no caller anywhere in readable code: `POST /events/asset-custody/internal-recovery` (no routing subscription; same handler as recovery-confirmed); `late-recover` (LOST → RECOVERY_HOLD); `handover-late` (RECOVERY_HOLD → RETURNED); and `classify-condition`, the only publisher of the condition-classified event (only integration tests call it, and it accepts only RETRIEVAL_PENDING). So `CUSTOMER_RETURN`, `INTERNAL_TEAM` and `INTERNAL_TEAM_DIRECT` recoveries never happen, RECOVERY_HOLD is never entered, and the damage charges never fire. internal-recovery accepts any method by name (ISS-NBREC-20).
- **Where it bites:** Custody states CUSTOMER_RECOVERY_PENDING, LOST, RECOVERY_HOLD and RETRIEVAL_PENDING; Compensation's damage and payout paths; the Wiom Ops team, who have no surface for these events.
- **Impact:** No live harm. Customer-returned and internally recovered Netboxes cannot be recorded as recovered; they stay in recovery until the sweep marks them LOST. Late recovery and damage charges are never applied.
- **Do not compound:** Do not treat late recovery, damage classification or the internal-team and customer-return methods as live behaviour. A design that turns them on must first add a caller. If you wire internal-recovery, add a method allow-list. Do not assume damage-liability or late-recovery records exist; they are always empty.
- **Related:** ISS-NBREC-20, ISS-NBREC-128, ISS-NBREC-120, ISS-NBREC-168.
- **Evidence:** Appendix A.2, ISS-NBREC-163.

### ISS-NBREC-164 — Three polygon refund-timing fields are read by nothing
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Polygon's customer SD config stores `auto_refund_days_from_expiry`, `self_drop_visible_days_expiry` (both required) and `partner_tat_expiry`. Polygon validates, writes and returns them, and customer-java and the customer profile service deserialise them, but no logic reads them, and no other repo references them.
- **Where it bites:** Polygon config; customer-side recovery and refund flows.
- **Impact:** No runtime effect. The Wiom Ops team can set these per polygon and nothing changes.
- **Do not compound:** Do not treat these fields as the source of refund timing, self-drop visibility or CSP turnaround, or design changes that only edit them. A change needing these windows must first wire a reader. Find where the behaviour is decided today, or write UNKNOWN.
- **Related:** §12; §19 Q33.
- **Evidence:** Appendix A.2, ISS-NBREC-164.

### ISS-NBREC-165 — Dormant RabbitMQ recovery queues in the customer profile service
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** The customer profile service declares recovery-initiated and recovery-resolved event objects and two durable queues, with a comment "Listener will be added later". No listener exists and nothing publishes to the queues. The handlers are live only over synchronous HTTP, called by customer-java.
- **Where it bites:** Customer SD order creation and resolution.
- **Impact:** None today. Anything that starts publishing to the queues would see messages pile up unconsumed.
- **Do not compound:** Do not design on recovery initiation or resolution arriving by RabbitMQ; the live path is HTTP from customer-java. Do not publish to these queues without adding a consumer. Any change to triggering must change customer-java's calls.
- **Related:** §16.
- **Evidence:** Appendix A.2, ISS-NBREC-165.

### ISS-NBREC-166 — The connection-keyed `USER_DEACTIVATION_REQUEST` has no producer
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Connection Lifecycle subscribes to `USER_DEACTIVATION_REQUEST`, keyed by connection id, with a guard requiring the customer app as source; it moves ACTIVE or PAUSED to PENDING_DEACTIVATION. The shared contract names the customer app as producer, but no readable repo emits it. The live path is `CUSTOMER_DEACTIVATION_REQUEST`, keyed by customer id, from customer-java, which skips the source and state guards and writes the same reason string.
- **Where it bites:** Connection Lifecycle ACTIVE/PAUSED → PENDING_DEACTIVATION; customer-initiated deactivation.
- **Impact:** No live harm. A design that sends the connection-keyed event would open a second entry point with different guards.
- **Do not compound:** Do not treat `USER_DEACTIVATION_REQUEST` as the live customer trigger. Do not use the reason string as a signal of which path fired. Any change to deactivation guards or rescue eligibility must cover the customer-keyed handler. Confirm with registry or prod data before deleting it.
- **Related:** ISS-NBREC-62, ISS-NBREC-167, ISS-NBREC-171.
- **Evidence:** Appendix A.2, ISS-NBREC-166.

### ISS-NBREC-167 — Many enum values are never written, and one live value is outside its enum
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** (a) TAS: reason `VERIFICATION_IN_PROGRESS`, cancellation `SYSTEM_CANCELLED` and attention `OPERATIONAL` are seeded but never written by NBREC. (b) The gateway branches on `lost_reason` "PICKUP_FAILED", which Asset Custody never writes. This is not only dormant: the CSP app's Path B banner keys on the same value, so the Netbox detail for every Path B LOST Netbox never shows the ₹200 (ISS-NBREC-177). (c) Anomaly `CROSS_CSP_RETURN` is never returned. (d) Wallet type `RECOVERY_PICKUP` is never written (ISS-NBREC-116). (e) Due status `DISPUTED_PENDING_REVIEW` is guarded on but never set. (f) customer-java statuses EXPIRED, PICKUP_INITIATED and PICKUP_COMPLETED are never referenced. (g) In the customer profile service, waiver code `INVALID_PHONE` is never returned, a literal "INVALID_STATUS" outside the enum is returned (and is itself unreachable), the return-type enum sits on a table never read or written, and the refund-status enum is empty. (h) Connection Lifecycle writes the deactivation reason "USER_DEACTIVATION_REQUEST", which is not in its reason enum or reference table; there is no foreign key, so it succeeds. (i) Asset Custody's custody-episode triggers `TRANSFERRED_OUT` and `TRANSFER_IN` are enum values and seed rows that no code writes.
- **Where it bites:** TAS task fields; gateway LOST screens; custody anomaly flags; the wallet ledger; due status; customer status; waiver responses; the connection's deactivation reason.
- **Impact:** No money moves wrongly. Filters or dashboards keyed on dormant values always return zero, and reference-table lookups miss the most common deactivation reason.
- **Do not compound:** Do not design flows that depend on any of these values being produced. Do not validate the connection's deactivation reason against its enum or reference table. Treat the waiver error code as an open string. Do not use the wallet type to tell pickups from returns.
- **Related:** ISS-NBREC-116, ISS-NBREC-166, ISS-NBREC-177; §13.
- **Evidence:** Appendix A.2, ISS-NBREC-167.

### ISS-NBREC-168 — Debug-only screens show ₹200/₹50 outcomes that contradict the backend
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Two CSP app screens show static copy: a late-recovery card saying "₹200 non-recovery charge stands — recovery SLA had expired" and "₹50 recovery reward not granted", and a success screen saying "NB-00891 recovered", "+ ₹50", "Just added to your wallet", all with a hard-coded Netbox id. In live code a CSP scan of a LOST Netbox reverses its dues. Neither screen is reachable in release builds: only the debug screen navigates to them, and that is shown only in debug builds.
- **Where it bites:** The CSP app Netbox feature, debug builds only.
- **Impact:** None in release. In debug or QA builds, testers may mistake the copy for the spec.
- **Do not compound:** Do not cite these screens' copy as evidence of what a CSP sees or what money moves. Any design that ships them must bind them to backend data and reconcile the "charge stands" copy with the scan reversal.
- **Related:** ISS-NBREC-163.
- **Evidence:** Appendix A.2, ISS-NBREC-168.

### ISS-NBREC-169 — The Hub reject dialog does not check the reason length
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** In Hub, the Reject button on an NBREC photo is disabled only while the reason is blank. TAS's Wiom Ops path requires 10–500 characters (defaults, overridable) and returns 400 otherwise; the gateway passes the message through and Hub shows it as a toast. The dialog closes without waiting, and reopening it clears the reason, so the Wiom Ops team must retype.
- **Where it bites:** Hub → "Netbox Pickup Tickets" detail → Reject. The task stays VERIFICATION_PENDING and no attempt is used.
- **Impact:** Avoidable 400s and retyping; no state or money effect.
- **Do not compound:** Do not treat Hub's check as the reason contract; mirror the backend bounds rather than hard-coding 10 and 500. Do not assume a rejection was applied because the dialog closed. The automated path has no length rule. Any new rejection surface must handle the reason-length 400s.
- **Related:** §8.
- **Evidence:** Appendix A.2, ISS-NBREC-169.

### ISS-NBREC-171 — `CUSTOMER_DEACTIVATION_REQUEST` appears in no LOCKED OS
| Type | Severity | Status |
|---|---|---|
| SPEC-DIVERGENCE | S3 | CONFIRMED-IN-CODE |

- **What happens:** SPEC-ONLY. Code has an event the LOCKED OS documents do not define: `CUSTOMER_DEACTIVATION_REQUEST`, keyed by customer id, sent by customer-java over synchronous HTTP (not through the outbox or registry) on every pickup, with errors only logged. Connection Lifecycle resolves the single ACTIVE or PAUSED connection for that customer and moves it to PENDING_DEACTIVATION, and throws on zero or several. The Connection Lifecycle OS defines only `USER_DEACTIVATION_REQUEST`, keyed by connection id.
- **Where it bites:** customer-java pickup → Connection Lifecycle → `CL_DEACTIVATION_INITIATED` consumers.
- **Impact:** Documentation drift: readers of the OS do not know this customer-keyed path exists. Customers with zero or several connections get no deactivation and only a log line.
- **Do not compound:** Do not treat `USER_DEACTIVATION_REQUEST` as the only customer-initiated entry. Do not assume this path is event-driven or retried. Do not extend it for multi-connection customers. Any change to deactivation triggers or the reason value must cover both handlers.
- **Related:** ISS-NBREC-62, ISS-NBREC-166.
- **Evidence:** Appendix A.2, ISS-NBREC-171.

### ISS-NBREC-172 — NBREC parameters are not in the System Parameter Registry
| Type | Severity | Status |
|---|---|---|
| SPEC-DIVERGENCE | S3 | CONFIRMED-IN-CODE |

- **What happens:** SPEC-ONLY, with stale code comments. The NBREC PRDs say the thresholds and the recovery payout are registered in SPR (one names `P_NBREC_MAX_VERIFICATION_ATTEMPTS`). On deployed main there is no SPR service or SDK, and neither TAS nor Compensation depends on one. The TAS values are bound from environment placeholders with no defaults, resolved from Parameter Store; the payout from Compensation's Parameter Store path (field default 5000). A TAS code comment still calls them "SPR-registered". The code names the attempts parameter `ES_NBREC_MAX_VERIFICATION_ATTEMPTS`.
- **Where it bites:** TAS timers, the attempt cap and the CSP's "attempt n of max" copy; the Compensation payout.
- **Impact:** No SPR approval, versioning or hot reload applies; changes are a Parameter Store edit and a restart, with no SPR audit trail. Prod values are not visible in code.
- **Do not compound:** Do not design changes that rely on SPR approval, hot reload or versioning for NBREC values. Do not trust the "SPR-registered" comment. Do not quote code defaults as prod values. A change to the attempt cap changes CSP-visible copy; coordinate with the apps. Do not use Compensation's `rate-card-version` as a version key for amounts: it is one free-text env label with no stored history and no link to parameter changes (§12).
- **Related:** §12.
- **Evidence:** Appendix A.2, ISS-NBREC-172.

### ISS-NBREC-173 — The "other reason needs 3 characters" rule is client-only
| Type | Severity | Status |
|---|---|---|
| SPEC-DIVERGENCE | S3 | CONFIRMED-IN-CODE |

- **What happens:** SPEC-ONLY, with stale code comments. The NBREC PRD requires at least 3 characters of text when the report-unable reason is OTHER, and code comments still say so, but the request definition deliberately removed the rule: only the reason code is required, and TAS stores the text as the cancellation note without checking it. Only the CSP app enforces 3 characters. The Technician's app offers OTHER but always sends no text, so the task is cancelled with an empty note.
- **Where it bites:** Report-unable → CANCELLED; the cancellation note on `ES_NBREC_CANDIDATE_CANCELLED`; both apps.
- **Impact:** Technician OTHER reports carry no explanation, so the Wiom Ops team cannot audit them. Readers of the comments or PRD assume a server guarantee that does not exist.
- **Do not compound:** Do not rely on the cancellation note being present for OTHER. Do not cite the comments or the PRD as the contract; the request definition is. Any reinstated server rule must be added to the Technician's app first, which has no text input today, or its OTHER reports will start failing.
- **Related:** ISS-NBREC-39.
- **Evidence:** Appendix A.2, ISS-NBREC-173.

### ISS-NBREC-174 — Asset Custody never receives or stores the pickup proof
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** Asset Custody's recovery-confirmed request carries only the Netbox id, the CSP id and the recovery method, so the proof reference TAS sends is dropped at the endpoint. All three places Asset Custody emits `DEVICE_RECOVERY_CONFIRMED` set the proof reference to null: the TAS command handler, the Netbox-tab custody scan and the warehouse return from CUSTOMER_RECOVERY_PENDING. The event's own comment says null is meant only for `INTERNAL_TEAM_DIRECT`. On the custody-scan path the scan photo URL is written only to the custody audit row. The only proof stored per recovery is therefore TAS's proof reference: on the in-task scan path that is the 1×1 blank image (ISS-NBREC-41); on the custody-scan and warehouse paths TAS gets no proof at all.
- **Where it bites:** §9.1; §15 `DEVICE_RECOVERY_CONFIRMED`; Asset Custody's recovery-confirmed endpoint; Compensation's ₹50 payout input.
- **Impact:** Compensation pays ₹50 on an event whose proof field is always null, and no custody record ties a paid recovery to an image. Any audit or dispute must join TAS's proof reference (blank on the scan path) or the custody audit-log photo (custody scan only).
- **Do not compound:** Do not read the proof reference on `DEVICE_RECOVERY_CONFIRMED` or on the custody record as evidence; it is always null. Do not assume adding a proof kind to the event is only an emit-side change: the inbound request must carry it first. For the custody-scan photo, read the custody audit log, not the event.
- **Related:** ISS-NBREC-41, ISS-NBREC-18, ISS-NBREC-42; §9.1; §15.
- **Evidence:** Appendix A.2, ISS-NBREC-174.

### ISS-NBREC-178 — An overdue delegated pickup would open as a dead screen in the Technician's app
| Type | Severity | Status |
|---|---|---|
| DORMANT | S3 | CONFIRMED-IN-CODE |

- **What happens:** The Technician's app chooses its NBREC screen from a fixed list of display states (§6). PENDING_PICKUP and DELEGATED_NOT_STARTED map to S02 (accept only, no report-unable). IN_PROGRESS and DELEGATED_IN_PROGRESS map to S03 with reason `PICKUP_ACKNOWLEDGED` and to S04 with `VERIFICATION_REJECTED_RETRY`; DELEGATED_IN_PROGRESS with any other reason also maps to S03. PROOF_SUBMITTED and VERIFICATION_PENDING map to S05, and RESOLVED and VERIFIED to S06. Every other state maps to UNKNOWN, which renders no bottom button and no banner. The gateway emits DELEGATED_OVERDUE for PENDING_PICKUP + TEAM_MEMBER + OVERDUE, so such a pickup would open on a dead screen. Today that combination is practically unreachable: the CSP app acknowledges before assigning (ISS-NBREC-101), and OVERDUE needs the scheduler, which the prod yml turns off (ISS-NBREC-01). A self IN_PROGRESS task with another reason code also maps to UNKNOWN, but Technicians see only TEAM_MEMBER tasks.
- **Where it bites:** §6 Technician journey; the Technician's app NBREC screen.
- **Impact:** None today. If acknowledge-before-assign is removed, or OVERDUE moves to a deadline basis, an overdue delegated pickup would give the Technician no accept, photo or report-unable action.
- **Do not compound:** Any change that makes DELEGATED_OVERDUE reachable (ending acknowledge-before-assign, deadline-based OVERDUE, turning the scheduler on) must also update the Technician's app screen mapping. Do not assume S02 offers report-unable; it does not.
- **Related:** ISS-NBREC-101, ISS-NBREC-93, ISS-NBREC-01, ISS-NBREC-39; §6.
- **Evidence:** Appendix A.2, ISS-NBREC-178.

### ISS-NBREC-179 — Call context is dropped, so no per-pickup call-attempt record exists
| Type | Severity | Status |
|---|---|---|
| DATA-INTEGRITY | S3 | CONFIRMED-IN-CODE |

- **What happens:** `call_context` exists only in the CSP app. The app sends `connection_id`, `user_type`, `request_id` and `call_context` to the masked-call and customer-mobile endpoints. The gateway's request binds only `connection_id`, so the other three fields are dropped. ivr-service then receives only the CSP user id, the customer number and alternate numbers. Its call log, written from the telephony provider's callbacks, is keyed by call id and from/to numbers, with no connection, task or context column. A separate device call log also has a `call_context` column, but it holds phone metadata (number presentation, contact name, country, geocode), not pickup context. The PIN registry is keyed per task (execution candidate) with a task type (NBREC is one value); whether NBREC pickups get PINs in practice, and whether PIN-routed calls can be joined to a pickup, is UNKNOWN (§19 Q52).
- **Where it bites:** §5.2 Contact; ivr-service call logs; the gateway masked-call request.
- **Impact:** Any design that uses "calls on N distinct days" or "`call_context=PICKUP` attempts" as evidence (for example, for a customer-caused hand-back) has no data source. Attempts can be matched only by phone number and time, which cannot tell pickup calls from other calls to the same customer.
- **Do not compound:** Do not treat `call_context` as logged anywhere server-side. Do not use the device call log's `call_context` as a pickup marker; it is phone metadata. Any call-attempt evidence rule must first add the connection or task id and the context to the gateway request, to ivr-service and to a call-log table.
- **Related:** ISS-NBREC-22, ISS-NBREC-175; §5.2; §18; §19 Q52.
- **Evidence:** Appendix A.2, ISS-NBREC-179.

### ISS-NBREC-184 — RETRIEVAL_PENDING Netboxes go to a visiting Wiom agent, and how the warehouse records that return is unknown
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | NEEDS-PROD-DATA |

- **What happens:** RETRIEVAL_PENDING Netboxes are handed to a visiting "Wiom agent", not dropped by the CSP at the warehouse. The CSP app's detail banner reads "व्योम एजेंट को सौंपें" (hand over to the Wiom agent), and the guidance reads "Hand over this Netbox to the Wiom agent. The return will be completed once you hand it over." The Netbox home has an "एजेंट विज़िट" (agent visit) section listing RETRIEVAL_PENDING Netboxes with "{days} days left to return". Asset Custody infers the returner: `RETURNED_BY_PARTNER` or CSP means the CSP, and `RETURNED_BY_RA` or 3PL means 3PL. A 3PL return from any state other than LOST is flagged `THREEPL_ANOMALY`, and the custody episode closes as `RETURNED_BY_3PL` with a LOST disposition. inventory-service carries both "Return By Partner" and "Return By RA". Code does not show which one is used when a Wiom agent collects from a CSP.
- **Where it bites:** The CSP app's Netbox detail and Netbox home; Asset Custody's returner inference and episode close; inventory-service return types; §1.2, §4.1, §4.3; §10.
- **Impact:** Designers who rely on "the CSP hands over at the warehouse" will misjudge who controls timing. If agent collections are recorded as RA, normal CSP returns from RETRIEVAL_PENDING are logged as `THREEPL_ANOMALY`, and their custody episode closes with a LOST disposition instead of RETURNED, which corrupts custody-episode reporting. Which return type is used is NEEDS-PROD-DATA. The money consequence is filed separately as ISS-NBREC-183.
- **Do not compound:** Do not describe the RETRIEVAL_PENDING handover as a CSP-driven warehouse drop. Do not read `THREEPL_ANOMALY` or a `RETURNED_BY_3PL` episode close as proof that a third party recovered the Netbox until prod shows which return type agent collections carry. Any returner-based rule (rewards, anomaly review, liability disposition) must first settle how agent-collected CSP returns are typed.
- **Related:** ISS-NBREC-183, ISS-NBREC-13; §10; §19 Q55.
- **Evidence:** Appendix A.2, ISS-NBREC-184.

### ISS-NBREC-185 — Pickup rows often show no locality, and locality search can match nothing
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** TAS sets a pickup task's locality to the Connection Lifecycle connection's zone id, or to `UNKNOWN` when the lookup fails. On v2 the gateway resolves only all-digit ids of up to 7 characters to Capacity Coverage zone names; `zone_`-prefixed ids, `UNKNOWN` and ids Capacity Coverage does not know pass through unchanged. The CSP app then hides any value that is all digits, contains "zone", or is `UNKNOWN`. On the group list's candidates-list fallback, locality is blank (the app's own comment flags this gap), so the list's locality search matches nothing; Netbox-id and task-id search still work.
- **Where it bites:** TAS pickup creation and customer enrichment; the gateway's locality resolution; the CSP app's task card identity line and group list; §5.1.
- **Impact:** For CSPs whose connections carry `zone_` ids or no zone, no pickup row shows a place, so CSPs cannot plan routes from the list. Locality search silently returns nothing on the fallback path. Numeric zone ids that Capacity Coverage resolves do show a name. Gateway code comments cite 147,048 `zone_` rows and 78,122 numeric rows across all TAS candidates; the pickup share is NEEDS-PROD-DATA.
- **Do not compound:** Do not treat TAS locality as a place name. Do not derive zone names in the gateway; its own comment forbids it, and TAS must add a real field. Do not build locality-based search, grouping or routing for pickups until TAS carries a resolvable locality on both the feed and candidates-list paths.
- **Related:** §5.1; §11.7.
- **Evidence:** Appendix A.2, ISS-NBREC-185.

### ISS-NBREC-187 — A recovered Netbox counts as free stock for device ordering, but one still at the customer does not
| Type | Severity | Status |
|---|---|---|
| CONFLICT | S3 | CONFIRMED-IN-CODE |

- **What happens:** Recovery confirmation moves a Netbox from CUSTOMER_RECOVERY_PENDING to IDLE. Ordering Stage 2 counts free stock per Netbox type as IDLE plus CUSTODIED only. When free stock is at or above `free-device-threshold-by-type` (prod yml: ROUTER 10, ONT 10), the CSP is on the hoarding path: stock gap = `target-buffer-days` (prod yml 15) × install pace − free stock, and a pace or gap of zero or less returns HOARDING_BLOCKED. Otherwise the order quantity is the gap rounded down, with no cap. Off the hoarding path the quantity is `max-order-quantity-by-type` (20 each, prod yml).
- **Where it bites:** Asset Custody ordering Stage 2 and its free-stock count; recovery confirmation (→ IDLE); §10; §12.
- **Impact:** Each completed recovery adds one unit of free stock for its type. Near the threshold it can move a CSP onto the hoarding path or into HOARDING_BLOCKED, while leaving the Netbox at the customer keeps it out of the count. Delaying pickups therefore has a hidden ordering benefit, which the ₹200 Path B charge at 30 days only partly offsets. Counting a physically held, redeployable Netbox as stock is arguably intended; the defect is the unstated incentive on pickup timing. How many CSPs sit near the threshold is NEEDS-PROD-DATA.
- **Do not compound:** Any change that makes recovered Netboxes free of carry fee, or adds a post-recovery window, must also decide whether those Netboxes count as free stock in ordering Stage 2. Do not assume carry fee is the only cost a recovered IDLE Netbox puts on the CSP.
- **Related:** §9.3 carry fee; §10; §0 top levers.
- **Evidence:** Appendix A.2, ISS-NBREC-187.

### ISS-NBREC-193 — The arrival push is timestamped with the recovery start, not the task's creation
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | NEEDS-PROD-DATA |

- **What happens:** The `pickup_task_created` CleverTap record's time (`ts`) is the event's `recovery_pending_since`, not the task creation time. TAS's `ES_NBREC_CANDIDATE_CREATED` carries no creation time at all, only the recovery start, while TAS stamps the task's own creation time separately. The sibling task-created translators (install, ISP Plan Renewal, restore) use their event's creation time. When TAS processes `DEVICE_ENTERED_CUSTOMER_RECOVERY` late or on replay, the push event reaches CleverTap backdated by that lag. The code fact is confirmed; whether CleverTap still fires a live-triggered campaign for a backdated event is UNKNOWN (campaign configuration and CleverTap behaviour, §19 Q63).
- **Where it bites:** §5.1 item 1; §14.1 pickup-created row; CleverTap delivery and analytics.
- **Impact:** In normal processing the lag is one event hop plus enrichment, so the effect is small. Under late or replayed processing, the arrival push may be suppressed or mis-ordered by CleverTap. Impact is unknown without CleverTap data.
- **Do not compound:** Do not read the CleverTap time of `pickup_task_created` as the time the task was created or the push was sent; use the TAS task's creation time. If push delivery matters, add a creation time to `ES_NBREC_CANDIDATE_CREATED` and use it as `ts`: this needs a TAS event change, not only a translator change.
- **Related:** ISS-NBREC-192; §14.1.
- **Evidence:** Appendix A.2, ISS-NBREC-193.

### ISS-NBREC-197 — Cross-CSP scan flags are written but nothing reads them
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** When a CSP's custody scan resolves a Netbox mapped to another CSP, Asset Custody checks ownership before state and returns BLOCKED_OTHER_CSP. It saves a cross-CSP flag record (Netbox, scanning CSP, mapped CSP, scan photo link, `photo_missing`, support reference "CXF-<Netbox>-<yyyyMMdd>", `reviewed` = false) and emits `CROSS_CSP_FLAG_RAISED`, which is registered as a producer event. The record's migration says it feeds a Wiom support review queue, and read queries for it (unreviewed oldest first; by Netbox) are declared, but none is called. No readable service consumes `CROSS_CSP_FLAG_RAISED`, and no Wiom Hub screen reads the flags, so `reviewed` is never set.
- **Where it bites:** §5.6 custody scan; §13.2; §15; §8 (what Wiom Ops cannot do).
- **Impact:** A CSP who finds a Netbox mapped elsewhere is told it was flagged for support, but no one reviews it. This is the same case as "the Netbox at the home is under another CSP". The existing record is the obvious base for a Wiom Ops team exception queue, and it was undocumented until now.
- **Do not compound:** Do not assume a BLOCKED_OTHER_CSP scan reaches Wiom Ops. Do not design a parallel "Netbox mapped elsewhere" queue without reusing or reconciling the cross-CSP flag record and `CROSS_CSP_FLAG_RAISED`. Do not read `reviewed` = false as a backlog that someone is working.
- **Related:** ISS-NBREC-35, ISS-NBREC-36; §5.6.
- **Evidence:** Appendix A.2, ISS-NBREC-197.

### ISS-NBREC-198 — The reward display falls back to a hard-coded ₹50 when Compensation cannot be read
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** The gateway's read of Compensation's `/internal/compensation/loss-valuation/params` swallows any error (timeout, server error, unreadable body) and substitutes built-in defaults, with the recovery payout at 5000 paise (₹50) and rate card version "default". The only trace is a warning log. Both reward surfaces use it: the home and pickup-detail reward line, and the Netbox-tab Netbox detail. The value is read live on each request, so a parameter change between display and confirmation also makes display and payout differ. Until this revision §5.2 said display and payout "cannot drift".
- **Where it bites:** §5.2 item 3; §5.6 Netbox detail reward line; §9.1 Amount; §12.
- **Impact:** During any Compensation outage or slowness, the CSP is promised ₹50 whatever the configured payout is. If the prod value is not 5000, display and payout differ. Nothing in the response tells the app it is showing a fallback.
- **Do not compound:** Do not treat `recovery_reward_display` as proof of the configured payout amount. Any "quote = payout" design must remove the default or flag it in the response, for example by passing the rate card version to the app or nulling the display on fallback.
- **Related:** ISS-NBREC-58, ISS-NBREC-89, ISS-NBREC-118, ISS-NBREC-199.
- **Evidence:** Appendix A.2, ISS-NBREC-198.

### ISS-NBREC-199 — The Netbox-tab reward line uses a different window from the pickup detail
| Type | Severity | Status |
|---|---|---|
| DISPLAY-MISMATCH | S3 | CONFIRMED-IN-CODE |

- **What happens:** For a CUSTOMER_RECOVERY_PENDING Netbox, the Netbox-tab Netbox detail shows guidance `detail.guidance.recoveryPending`, "नेट बॉक्स समय से वापस लाएं और {amount} तुरंत पाएं" (Return the NetBox on time and get {amount} instantly), filled from its own `recovery_reward_display`. The gateway computes that value with its own deadline: TAS `deadline_at` only while the task is CSP-actionable; otherwise (photo review, final rejection, no task found) custody's `recovery_pending_since` + a hard-coded 30 days; and with no deadline at all it treats the reward as still on offer. The pickup-detail line is nulled whenever the task is not actionable. So during photo review or after a final rejection, the pickup detail shows "-" while the Netbox detail still says "get ₹X". Neither surface reads Compensation's `recovery-max-window-days`.
- **Where it bites:** §5.6 Netbox detail rows; ISS-NBREC-89.
- **Impact:** The two surfaces contradict each other for the same Netbox. The gateway's 30 days is a literal, not tied to Compensation's payout window, so it drifts silently if that parameter changes. A fix to ISS-NBREC-89 that covers only the pickup-detail line would miss this surface.
- **Do not compound:** Any change to the reward display window must cover both the pickup-detail reward line and the Netbox-tab Netbox detail, and replace the hard-coded 30 with Compensation's parameter. Do not assume the reward line is hidden whenever the pickup detail shows "-".
- **Related:** ISS-NBREC-47, ISS-NBREC-89, ISS-NBREC-198.
- **Evidence:** Appendix A.2, ISS-NBREC-199.

### ISS-NBREC-200 — SRS ignores CAEO access state at service-request intake
| Type | Severity | Status |
|---|---|---|
| BUG | S3 | CONFIRMED-IN-CODE |

- **What happens:** SRS's service-request intake hard-codes the CAEO access state as ENABLED (code comment: "v1 defaults to ENABLED"), so its two CAEO branches can never run: "CAEO BLOCKED → REDIRECTED with reason `CAEO_BLOCKED`" and "BLOCKED_BY_SUPPLY → `SYSTEM_ANOMALY` / `SUPPLY_BLOCKED`, executor PLATFORM". SRS's `CAEO_ACCESS_STATE_CHANGED` handler says it stores the state "for classification context on future complaints", but it only logs and records the event as processed. Service requests on connections whose access is blocked or supply-blocked are classified as if access were enabled.
- **Where it bites:** §16.7 intake; §13.6 `SUPPLY_BLOCKED`; any rule that ties pickups to open service requests on lapsed connections.
- **Impact:** Supply-blocked faults are never routed to the platform. Service requests from customers with blocked or lapsed access are not redirected, so they follow normal class-based routing (for internet faults, a CSP service task with TAT and escalation). REQUEST-class requests still redirect, and routing still follows the primary class; the confirmed fact is that CAEO state never affects intake. Whether intake can resolve a PAUSED or PENDING_DEACTIVATION connection depends on Connection Lifecycle's lookup, which returns the latest connection in any state.
- **Do not compound:** Do not assume service requests on lapsed or supply-blocked connections are redirected or reclassified. Do not read open service tasks on PAUSED connections as CSP-attributable faults. Do not cite SRS's `CAEO_ACCESS_STATE_CHANGED` subscription as stored state; it stores nothing.
- **Related:** ISS-NBREC-182; §16.7.
- **Evidence:** Appendix A.2, ISS-NBREC-200.

---
### ISS-NBREC-201 to 206 — added after evaluation round 1 (2026-10-01)

Each was re-verified against the pinned code before entry. Agent-facing text is in `issues.md`; evidence here.

| ID | Type · Sev · Status | Stage | Evidence |
|---|---|---|---|
| ISS-NBREC-201 | BUG · S3 · CONFIRMED-IN-CODE | 03 | csp-tas `netbox_recovery/application/impl/CandidateCommandServiceImpl.java:187-218` (`@Transactional`; `enrichmentPort.enrich` at :211 before publish); `infrastructure/adapter/HttpCustomerEnrichmentAdapter.java:50-106` (RestClient: CL connection lookup, then customer-java GET customer-by-account; no per-call timeout); `NbrecGlobalExceptionHandler.java:49-51` (terminal write → 409); wiom-csp-app `core/data/.../NbrecRepository.kt:152-166` (only 403/409 thrown), `feature/home/.../viewmodel/NbrecOcrViewModel.kt:80-97` (result ignored, Success), `app/.../navigation/AppNavGraph.kt:1290-1296` (409 → feed refresh, Home, no message) |
| ISS-NBREC-202 | DORMANT · S3 · CONFIRMED-IN-CODE | 02 | wiom-csp-app `ui/drilldowns/netbox_recovery/NbrecDrilldownContent.kt:275-288` (resolver, else → UNKNOWN; VERIFIED → S06 at :286), :324-327 (UNKNOWN banner), :643-690 (CTA bar: S03 assign only, UNKNOWN none), :541-549 (`ReportUnableLink` defined, never called); live `drilldowns/pickup/PickupDrilldownContent.kt:92-94, 406-505`; `ui/TaskDrilldownScreen.kt:943-967` (`// REVERT:` block), 968-990 (live branch); git: PickupDrilldownContent added 2189c5d30 (2026-04-14), NbrecDrilldownContent 6ffe652dc (2026-04-18), commented out a11a995d1 (2026-04-29); Technician-App `netbox/NetboxDrilldownScreen.kt:108-121` (same surface model), 317-318 (acknowledge button) |
| ISS-NBREC-203 | CONFLICT · S2 · CONFIRMED-IN-CODE | 04 | wiom-csp-app `feature/home/.../viewmodel/HomeViewModel.kt:3219-3221, 3242-3247` (ToPhotoWizard when reason `VERIFICATION_REJECTED_RETRY`, else ToOcr); `ui/TaskDrilldownScreen.kt:972-981` (CTA) and :647-662 (overflow resolve); `app/.../navigation/AppNavGraph.kt:226-229, 446-447, 1151-1200` (photo graph, no scan route); `drilldowns/pickup/PickupDrilldownContent.kt:99-102, 278-284` |
| ISS-NBREC-204 | BUG · S2 · NEEDS-PROD-DATA | 03 | wiom-csp-app `feature/pickup/.../scanner/DeviceIdAnalyzer.kt:48` (Latin `TextRecognizerOptions`), :84-85, :102-134 (barcode match → NO_MATCH `TEXT_VERIFY_FAILED`), :135-151 (accepted only when recognition errors); `scanner/RouterTextVerifier.kt:17-47` (27 patterns, 9 Devanagari), :77-80 (25% threshold) |
| ISS-NBREC-205 | DISPLAY-MISMATCH · S3 · CONFIRMED-IN-CODE | 04 | wiom-hub `src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:427-430, 446` (placeholder); csp-tas `netbox_recovery/application/impl/VerificationCallbackServiceImpl.java:201-202` (generic substitution); `db/migration/V089__nbrec_add_rejection_reason_source_to_verification_records.sql:3, 12-15` (backfill by exact text) |
| ISS-NBREC-206 | DATA-INTEGRITY · S3 · CONFIRMED-IN-CODE | 08 | csp-asset-custody `application/impl/InboundEventProcessingServiceImpl.java:72, 78` (flag true, current id null at recovery entry), :944 (flag true on recovery confirm); `CustodyStateServiceImpl.java:1589, 1655` (reconfirm connection id null when flag set); csp-connection-lifecycle `application/impl/InboundEventProcessingServiceImpl.java:1499-1505` (GUARD-CDC-02 comment; null-id no-op) |

Round-1 corrections also recorded here: ISS-NBREC-07 intent is `accidental` (de-wire comment names `DEACTIVATION_COMPLETE` as the replacement finaliser; no producer); ISS-NBREC-79 also leaves the connection `PENDING_DEACTIVATION` (`CustodyStateServiceImpl.java:439-443` is the only deactivation emit, inside confirm-return) and sends a dropped `RETRIEVAL_PENDING` Netbox to the retrieval timeout and Path A; ISS-NBREC-179's call taps are countable from CleverTap `call_initiated` (wiom-csp-app `HomeViewModel.kt:1158-1186`, module PICKUP, execution id = task id); the CSP app's device call-log sync (ivr-service `devicecalllog/domain/entity/DeviceCallLog.java:27-100`, gated by Remote Config `csp_call_log_permission`, `CallLogFeatureFlag.kt:18-19, 103`).

---

## 18. Levers

Each lever is something the code already exposes. The "Affects" column is derived from the sections above; this is not a list of recommendations.

| Lever | Affects |
|---|---|
| R15 timing: plan end + 15 days (hard-coded) **and** R11 + 4 days (hard-coded); one row per account and event, so whichever runs last wins; plus the WG "PAID" margin | How soon after expiry a recovery starts; the customer's grace experience; the late-fee clock, which runs from order creation (→ ISS-NBREC-110, ISS-NBREC-83). Changing it means two constants plus the R7/R11 chain. |
| Whether R15 is recorded as a user or system deactivation | Rescue and cancel eligibility; analytics on why recovery happened. Needs both customer-java and Connection Lifecycle to change (→ ISS-NBREC-81). |
| Passing `selfDrop` or the actual recovery method across the customer/CSP boundary | Whether a CSP task is created for self-drop; the pickup-charge basis (→ ISS-NBREC-80, ISS-NBREC-142). |
| TAS `recovery-window-days`, `urgent-threshold-hours`, `overdue-threshold-hours` (field defaults 7 / 120 / 168 are unreachable class defaults; prod values UNKNOWN) | The CSP's displayed deadline, badge timing, and when the ₹50 reward stops being displayed (→ ISS-NBREC-89, ISS-NBREC-96). |
| TAS `max-verification-attempts`, `verification-timeout-hours` (field defaults 2 / 48, unreachable; prod UNKNOWN); verifier behaviour; Wiom Ops approve | Photo-path completion rate and deadlocks (→ ISS-NBREC-02, ISS-NBREC-03, ISS-NBREC-04). |
| TAS and Asset Custody `AWS_SCHEDULER_ENABLED`, or an external sweep caller | Whether any time-based consequence happens at all (→ ISS-NBREC-01). |
| `recovery-max-window-seconds` (Asset Custody) with Compensation's `recovery-max-window-days` | When a Netbox becomes LOST, the ₹200, and the end of payout eligibility. The two must move together (→ ISS-NBREC-47). |
| `recovery-payout-amount-paise` (₹50 local) | CSP incentive to recover; shown in the app and the push. "₹50" is also hard-coded in app fallbacks and the push page name (→ ISS-NBREC-58, ISS-NBREC-118). |
| `deviceNonrecoveryChargePaise` and `customer-non-recovery-sd-deduction-paise` (₹200) | The CSP deduction, charged and displayed separately; the charged value also prices non-repairable damage. Change both together (→ ISS-NBREC-53, ISS-NBREC-120). |
| `nonrecovery-cool-off-days`, `loss-cadence-days-of-month`, `sd-absolute-minimum-paise`, `go_live_at` | When the ₹200 is collected: the first cadence date **strictly after** the later of the chargeable date and the creation date, in IST; all-or-nothing from the deposit; NOT_COLLECTABLE before go-live and undated while go-live is empty. Also CSP Security Deposit top-up pressure (→ ISS-NBREC-50, ISS-NBREC-51, ISS-NBREC-124). |
| Report-unable semantics (LOST immediately, reason dropped) | CSP deduction exposure for customer-caused failure (refused, unreachable), which bears on "Risk follows control"; whether Wiom follows up (→ ISS-NBREC-05, ISS-NBREC-39). |
| Scan thresholds (7 s, 25% text match, barcode first) and proof capture | Scan success rate vs fraud resistance; whether the photo fallback is needed (→ ISS-NBREC-41, ISS-NBREC-42). |
| Cross-CSP reassignment (none today) and escalation (none) | What happens to pickups a CSP cannot or will not do, including on exit (→ ISS-NBREC-35, ISS-NBREC-36). |
| Carry fee: `idle-threshold-days`, `carry-fee-hard-cap`, rate, cadence; free allowance V = ceil(D × (L + safety days)) with D from velocity tiers; age limit Y (`carry-fee-max-undeployed-days`); `CARRY_FEE_SAFETY_DAYS`, `CARRY_FEE_DEFAULT_RESTOCK_LEAD_DAYS`, `CARRY_FEE_VELOCITY_TIER_*` (no fallback; startup fails if missing); `carry-fee-custodied-enabled` (gates only CUSTODIED); the monthly allowance recompute and trim | Cost to the CSP of holding a recovered Netbox; speed of return to the warehouse. V and Y are not behind the rollout flag, and recovered Netboxes rank by first receipt, so they rank "old" and are first to pay (→ ISS-NBREC-55, ISS-NBREC-56, ISS-NBREC-57). |
| Customer SD: polygon deposit, pickup charge, late-fee tiers; `MAX_PAYOUT_AMOUNT` (₹500, a hard-coded constant: changing it needs a code change and a deploy) | Refund amount, and whether it can be paid at all (→ ISS-NBREC-23, ISS-NBREC-141). |
| Recharge-closes-order rule; no UPI reminder schedule; no payout retry | Refunds forfeited or stuck; customer trust; "Value is never silently absorbed" (→ ISS-NBREC-26, ISS-NBREC-25, ISS-NBREC-137). |
| The "Netbox picked" trigger (legacy close vs ProcessRouterPicked) | Whether and when the customer is refunded, marked REMOVED and archived after an NBREC recovery (→ ISS-NBREC-27). |
| Unifying the legacy record with NBREC state | What the customer, Wiom Hub users and the CSP each see; cancel eligibility (→ ISS-NBREC-75). |
| Blocked-pickup rules and window | Coverage of "LOST but still recoverable" cases (→ ISS-NBREC-11, ISS-NBREC-112). |
| A connection finaliser after recovery | Recovered connections reach DEACTIVATED only when the same Netbox is received at the warehouse. The gap covers only Netboxes that stay with the CSP or are redeployed first, and how long they stay rescue-eligible (→ ISS-NBREC-07). |
| Contact-attempt capture (none today) | Whether "the CSP tried to reach the customer" can ever be evidence. Needs the connection or task id and `call_context` carried through the gateway request and ivr-service into a call-log table; today the gateway drops the context and call logs are keyed by phone numbers only (→ ISS-NBREC-179, ISS-NBREC-175). |
| Customer-chosen pickup slots with per-CSP capacity (none for NBREC) | Pickup scheduling. partner-slot already holds a per-partner booking-slot and capacity model for installs (slot titles and timings; installs per day, booking soft cap, planning and reschedule days; per-partner, per-date slot rows). Whether it is live for installs is not established here; it is the existing pattern a pickup-window design would reuse or rule out. |
| A TAS NBREC subscription to Exit OS's `EXIT_STAGE_CHANGED` | Blocking or redirecting pickup actions for an exiting CSP. TAS's install, ISP Plan Renewal and restore modules already consume the event; NBREC does not (§11.4, → ISS-NBREC-36, ISS-NBREC-37). |
| Anchor of `pickup-terminal-retention` (last attention vs close time) | Whether a CSP can see a closed pickup at all, especially an old one (→ ISS-NBREC-176). |
| Actor identity in NBREC commands (`cspUserId`, Technician role, already decoded by TAS) and NBREC's unwired GUARD-ES-NBREC-03 | Binding Technician actions to the assigned member. GUARD-ES-NBREC-03 is the NBREC-native route: on a SELF task it requires the CSP field app and a matching token CSP; on a delegated task it requires the team-member app and the assigned member, and blocks the owner's CSP app. GUARD-ES-INSTALL-23 is the precedent for reading `cspUserId` from the token (§11.5, → ISS-NBREC-63). |
| Doorstep handshake code (none for NBREC; install has the happy code) | A server-checked customer ↔ field-worker handshake at the doorstep. Install's happy code: stored on the booking, read from the customer, typed into the CSP app (S32), checked by TAS's install OTP-verify through booking-service, which marks the install complete and fires CleverTap `booking_otp_verified`. Its direction is customer → field worker. NBREC's only code is the dead phone-generated OTP (§5.3, → ISS-NBREC-44). |
| customer-java's direct SMS / WhatsApp / push channel (Gupshup; not used by NBREC) | Reaching a customer who has removed the app. Already does push → SMS fallback for customer support-record notifications (§14.2, §19 Q34). |
| Stored task location: `zone_id`, `locality` (zone id or `UNKNOWN`), `customer_address`, `customer_name`, `google_address_id` | Any locality round or per-task address use; no per-task fan-out to Connection Lifecycle is needed for these. A creation-time snapshot, never refreshed; zone granularity is UNKNOWN (prod data, §19 Q61); not exposed on the active list or the Hub list (§4.2, → ISS-NBREC-185). |
| Presentation grouping in TAS's aggregation projection (`wrapper-batch-families`, `max-batch-inline-size`) or the gateway | Grouping or sorting pickups (for example by locality) without re-typing tasks, which GUARD-TAS-08 and a database check forbid (§11.7). |
| The `idempotency_token` + processed-events pattern on NBREC assign | A retry-safe recovery-confirmed: assign already checks and records a required token in the NBREC processed-events table (§5.4). |
| The custody echo TAS receives on the normal scan path | Asset Custody's own `DEVICE_RECOVERY_CONFIRMED` comes back to TAS, finds no active task and is marked processed as a no-op. That is where a custody acknowledgement could be recorded on the task (→ ISS-NBREC-38). |
| Ordering `free-device-threshold-by-type` (10/10), `target-buffer-days` (15), `max-order-quantity-by-type` (20/20) (prod yml) | Whether recovered IDLE Netboxes push a CSP into HOARDING_BLOCKED; an incentive on pickup timing (§10, → ISS-NBREC-187). |
| Retrieval-timeout handling by retrieval initiator | Whether system-initiated returns that wait on a Wiom agent visit are charged Path A, charged nothing or escalated (→ ISS-NBREC-183). |
| Shifting versus recovery rule | Close the shifting request on `CL_DEACTIVATION_INITIATED` (SRS and TAS restore together), or gate pickup creation on an open shifting request (§11.2, §16.5, → ISS-NBREC-182). |
| Exit cut-off stage and exit timers (routing-restriction days vs S3 reallocation timeout; prod UNKNOWN) | Whether an exit raises pickups at all (B2, or reallocation timeout, only), and the first irrevocable point (S4 entry; S1 for B2) for any exit Netbox design (§3.4, → ISS-NBREC-188, ISS-NBREC-190). |
| Wiom Hub alternate-number and address edits on customer-java (`CUSTOMER_MODULE_UPDATE_ADDITIONAL_NUMBERS`, max 1 alternate by default; `CUSTOMER_MODULE_UPDATE_CUSTOMER_ADDRESS`) | The nearest existing way to give the CSP's masked call another contact (for example a collection point): an added alternate is dialled after the registered number on the next call. The address edit changes customer-java only, not the address on an existing TAS task (§5.2, §8). |
| customer-java's service-record lookup (legacy `SERVICE` records by customer account and plan cycle, with created and resolution times) and its benefits routine on resolution (apology coupons, resolution message; plan extension commented out) | The cheapest input to any customer-side rule about open or recent service requests, with no new cross-service client; covers records that never reach SRS. The benefits routine is the existing remedy for slowly resolved service requests (§16.7). |
| SRS service-request list by connection and status (`GET /srs/api/complaints?connectionId=&status=`) | A CSP-platform read of a connection's service requests; the gateway has no client for it today, and status alone does not prove a fix (§16.7). |
| TAS attention badge (unseen = latest − acked attention version; group badge = sum; per-task ack on opening the detail) | The existing "new pickup" signal on the group card and rows; feed order by latest attention time (§5.1). |
| Notification precedents: TAS install-day daily summary (cron, attention bump, per-CSP summary event, role map) and csp-notification-service's restore SLA warning (one-shot pre-deadline callback) | A pickup summary or pre-deadline reminder without a new delivery path (§14.1, §11.6). |
| Nearest deadline-shaping pattern: the gateway's CSP Working Hours service (`GET /api/working-hours/due`), read by TAS's install and ISP Plan Renewal modules | Projecting a deadline onto a working-hours window. It models one global daily window only; a public-holiday calendar is a documented TODO; there is no per-zone variant; NBREC does not use it. Not a ready lever for festival or period rules. |
| Custody swap records and the inventory swap audit (§16.6) | Tying a Netbox found at a home to the connection; deciding whether a pickup's Netbox is the one physically there (→ ISS-NBREC-195, ISS-NBREC-196). The custody swap record has no lookup by connection today. |
| Cross-CSP flag record (written on every BLOCKED_OTHER_CSP scan, never read) | The existing base for a "Netbox mapped to another CSP" Wiom Ops team exception queue (→ ISS-NBREC-197). |

---

## 19. Open questions

1. **Prod scheduler flags.** Do prod environment values override `AWS_SCHEDULER_ENABLED=false` for TAS, Asset Custody and the notification service (restore SLA warning)? Does any external cron call the Asset Custody sweeps? The sweeps are customer-recovery timeout, carry-fee accrual, retrieval-lost, write-off, the monthly `/compute-free-allowance` (run after the 1st's accrual; 409 on the 1st until it has run) and `/evaluate-blocked-pickup-window`. The custodied recall endpoints now return 404, and any external schedule for them should be removed. The Blocked-pickup window check needs a Netbox id in its body, so no generic cron can replace it: with the scheduler off it never runs. *Partly answered from code:* a code comment cites a prod trace of about 84 carry-fee accrual calls in 30 days (about 40 failed on a since-fixed locking error), so an external caller does run the accrual; its schedule, and whether the other sweeps are called, remain UNKNOWN.
2. **TAS prod values.** What are the prod values of `RECOVERY_WINDOW_DAYS`, `URGENT_THRESHOLD_HOURS`, `OVERDUE_THRESHOLD_HOURS`, `VERIFICATION_TIMEOUT_HOURS`, `MAX_VERIFICATION_ATTEMPTS`, `ES_NBREC_AUTO_CLOSE_HOURS` and `VERIFICATION_PROVIDER_URL`? All but the last are bound with no fallback.
3. **Asset Custody prod values.** What are the prod values of `RECOVERY_MAX_WINDOW_SECONDS`, `BLOCKED_PICKUP_CORRECTION_WINDOW_MINUTES`, the Carry Fee Idle Days Threshold, carry-fee cap, max retrieval window, write-off window, `device-value`, the Wiom Ops loss states (`OPS_CUSTODY_LOSS_*`), and the carry-fee keys `CARRY_FEE_MAX_UNDEPLOYED_DAYS` (Y), `CARRY_FEE_SAFETY_DAYS`, `CARRY_FEE_DEFAULT_RESTOCK_LEAD_DAYS`, `CARRY_FEE_VELOCITY_TIER_MEDIUM_MIN`/`_HIGH_MIN`/`_LOW_D`/`_MEDIUM_D` (all no fallback), the custody-scan keys `CUSTODY_SCAN_ATTEMPTS` and `CUSTODY_SESSION_LAPSE_MINUTES` (no fallback) and `CARRY_FEE_CUSTODIED_ENABLED`? One Path B value is known: the prod yml sets `customer-non-recovery-sd-deduction-paise: 20000` (₹200) directly.
4. **Compensation prod values.** What are the prod values of `RECOVERY_PAYOUT_AMOUNT_PAISE`, the carry-fee rate, the band rates and the full costs? Does any Parameter Store key override `recovery-max-window-days` or `device-nonrecovery-charge-paise`?
5. **Payment Settlement prod values.** What are the prod values of `NONRECOVERY_COOL_OFF_DAYS`, `CUSTODY_LOSS_COOL_OFF_DAYS`, `LOSS_CADENCE_DAYS_OF_MONTH` (and do they match Asset Custody's carry-fee cadence) and the two TDS flags? How many CSPs have no `go_live_at`, so that their ₹200 dues are never collected? Separately, for csp-notification-service: what is `DEVICE_LOSS_GO_LIVE_CUTOFF_AT` (no default)?
6. **NBREC to customer refund.** Who calls customer-java `POST /RouterPickup/ProcessRouterPicked`? es-netbox-recovery-service is TAS's own `netbox_recovery` module and has no client for it, so a caller could only be an unmapped routing-registry subscriber or an external service. After an NBREC-only recovery, is the customer ever refunded, marked REMOVED and archived?
7. **Legacy chain.** Is the legacy chain still live end to end in prod: legacy ticket service → task service → partner-slot → Wiom Hub "Pickup Tickets"? Who creates partner-slot rows? Who sends `ROUTER_RECOVERED`, and who publishes the inventory `router_pickup` events?
8. **Pickup-created event loop.** Who produces `ticket.created.pickup-netbox`, and does it fire for records created by customer-java's own request? Which service consumes the legacy `ticket` queue in prod?
9. **`CLOSE_ALL_TICKETS`.** Who sends it? It writes `ROUTER_PICKED` on pickup records but triggers no refund and no customer-java handling.
10. **R15 connection state.** *Partly answered from code:* on plan expiry the Renewal Validator's `RECHARGE_EXPIRED` moves an ACTIVE connection to PAUSED, and nothing moves PAUSED onward (P76 is de-wired), so a lapsed connection normally sits in PAUSED, which is eligible for the pickup deactivation; lapsed customers therefore normally do reach a CSP task. **Still open:** how many connections never received `RECHARGE_EXPIRED`, and are in some other state at plan end + 15 days.
11. **Missing tasks.** How many Netboxes lack a linked custody record (`UNLINKED_SIGNAL`) or are not DEPLOYED at deactivation?
12. **Retries.** How does the routing registry retry on `UNLINKED_SIGNAL` (answered 202), and does any subscriber besides Asset Custody receive TAS's echoed `ES_NBREC_DEVICE_RECOVERY_CONFIRMED`?
13. **R15 as a user deactivation.** Is recording R15 pickups as `USER_DEACTIVATION_REQUEST` / `USER_INITIATED` deliberate?
14. **Self-drop on the CSP side.** Is it intended that `selfDrop` never reaches the CSP platform? Where does a self-dropped Netbox physically go ("Wiom Care Center" in the copy, but the CSP's address is stored)? How should the CSP record it?
15. **Customer cancel and rescue.** (The active-plan cancel is settled from code: it is processed as a rescue and cancels the TAS task.) Is it intended that a plan-inactive cancel, or one where the plan lookup fails, leaves the order, the legacy record and the pickup open while answering "cancelled"? Does the inactive-plan workflow tell the customer to recharge? Is it intended that a rescued connection lands in PAUSED when no recharge window is open, and how often does that happen for paying customers?
16. **Live CSP completion flow.** *Answered from code.* From the task detail, the scan calls TAS recovery-confirmed and the photo path calls submit-proof. From the Netbox detail screen's "I have collected this NetBox" button, the flow calls nothing until the CSP closes the verification-pending screen, which then calls accept-customer-return. The Accept Return list's own fallback is unreachable. **Still open:** which entry CSPs actually use in production.
17. **Connection end state.** *Answered from code.* `DEVICE_CUSTODY_RECONFIRMED` does not close a recovered connection (custody sends no connection id once the connection is marked deactivated, which is always the case after recovery entry). `ASSET_CUSTODY_DEVICE_RETURNED` does close it, at warehouse receipt. **Still open:** is it intended that a recovered connection stays PENDING_DEACTIVATION until then, and that a later warehouse return deactivates a connection revived by recharge?
18. **Photo verifier.** Is the external photo verifier live in prod? Who operates it? In practice, is every photo-path completion a Wiom Ops manual approval? How many tasks are stuck APPROVED in VERIFICATION_PENDING?
19. **Final rejection follow-up.** What is the "Wiom follow-up" after `VERIFICATION_REJECTED_FINAL`, and who does it? Does Wiom Hub or csp-attention-framework-service react to `ES_NBREC_VERIFICATION_REJECTED`?
20. **Blank scan proof.** Is the 1×1 proof image intended? What proof, if any, does Wiom rely on for the scan path?
21. **Report-unable outcomes.** Should a report-unable for customer-caused reasons cost the CSP ₹200 immediately? Should the reason be stored? Should any outcome reach the customer's refund or state?
22. **Ledger label.** Does prod wallet data confirm that no `RECOVERY_PICKUP` rows are written?
23. **3PL returns.** Should a 3PL warehouse return of a recovering Netbox pay the CSP ₹50?
24. **Reward window.** Should the ₹50 remain earnable between day 7 and day 30, and should the app keep showing it then?
25. **Blocked-pickup reversal.** Is an earlier ₹200 reversed, manually or otherwise, after a Blocked-pickup correction? How often does a corrected Netbox get charged twice?
26. **Loss declaration pricing.** Is a CSP loss declaration from CUSTOMER_RECOVERY_PENDING meant to be priced under Path A and to leave the task open? Is any client other than the CSP app calling report-condition for recovering Netboxes?
27. **Payout gates.** Should the recovery payout be gated by enforcement posture, FPV hold, fraud hold or exit state?
28. **Exit handover.** On CSP exit, should pending pickups move to another CSP? Should ₹200 dues stay uncollected while the wallet is SETTLING, and should the final deposit refund net them? Does a recovering Netbox that goes LOST after offboarding reach exit settlement? Can an exited CSP still reach cancel-return at stage S5? (*Answered from code:* the S5 retrieval is followed by a write-off on Payment Settlement's `EXIT_COMPLETED`, and Exit ignores the residual, ISS-NBREC-188, ISS-NBREC-189.)
29. **Customer SD values.** What are the live deposit, pickup charge and late-fee tiers? Are any refunds above ₹500, or at or below ₹0? Were the tiers written as days since order creation or days since expiry?
30. **Payout failures.** How many orders are stuck in PROCESSING or in the rolled-back state? Is any manual re-drive used? Is a late payout result reopening a CLOSED order observed in data? How often do async payouts fail?
31. **Recharge forfeiting refunds.** Is closing a `ROUTER_PICKED_BUT_NO_UPI` or `FAILED` order on recharge meant to forfeit the refund? What else writes CLOSED?
32. **`addupipage` self-drop.** Is it intended that `addupipage` sends `selfDrop=true` for ACTIVE or GRACE customers?
33. **Unread polygon fields.** Are automatic refunds without a UPI ID, a self-drop visibility window, or a CSP turnaround time planned?
34. **Message copy.** What do the customer workflow templates and the CleverTap campaigns (`pickup_task_created`, `pickup_task_assigned`, `compensation_pickup_credit_issued`, the refund pushes) actually say, on which channels, and do any render `nextSlabExpiryDate`? Does the orchestrator repeat the UPI reminder on its own? Can a customer who has removed the app be reached by NBREC messages, or would a design need customer-java's direct SMS/WhatsApp channel (§14.2)?
35. **CSP-side authorisation.** *Partly answered from code:* inside TAS the CSP compared against the task is the path value, not a token claim, and the named permission check does nothing (§11.5). **Still open:** are the Permit.io policies meant to be re-enabled, and with which role mapping?
36. **Assignment pushes.** Is `ES_NBREC_TASK_ASSIGNED` actually delivered? TAS publishes it and notification subscribes, but it is absent from TAS's NBREC producer registration list (which registers nine other NBREC events). Does the registry drop unregistered producers? How is ivr-service's assignment subscription wired?
37. **Churned-connection lookups.** Does the IVR customer lookup (connection → customer → mobile) still resolve for a churned connection? Do NBREC tasks on Home carry family "NBREC" or `NETBOX_PICKUP` for calling?
38. **Lapse triggers.** Are P76 (de-wired) and U2 (inert) intentionally off, leaving R15 as the only automatic lapse trigger? Is the dormant R25 `holdTill` path meant to return? Does an external scheduler enqueue R20 or R23?
39. **Recovery-confirmation trust.** Which services can reach Asset Custody's recovery-confirmed and internal-recovery endpoints? Should they check that the named CSP holds the Netbox, and restrict the method per endpoint? Is internal-recovery used by anyone in prod?
40. **Path A pricing gaps.** How many Netboxes have no Netbox type or no configured full cost (so a Path A loss is free), or no commissioning date (so it prices at band 1)?
41. **Multi-pocket refunds.** (*The earlier question is answered:* on a CSP scan of a LOST Netbox, a due collected from the CSP Security Deposit is refunded to the deposit as `LOSS_CHARGE_REFUNDED` and not swept; WALLET and LOSS_EXCESS go to the wallet; any other source goes to manual review.) **Remaining:** how should dues paid partly from more than one pocket be refunded, given that a due carries a single settlement source?
42. **Blocked-pickup monitoring.** Does a Datadog (or other) alert exist on the `CORRECTED_BUT_NOT_RAISED` warning, and who acts on it?
43. **Network reachability and the internal-hub proxy.** Can TAS, Asset Custody, Connection Lifecycle or the gateway's internal endpoints be reached without going through the csp-gateway edge (ingress, network policy)? Does the internal-hub proxy (internal-user-service) verify the Wiom Hub token before forwarding, and does it strip or replace it (the gateway answers 401 to any Bearer token it cannot parse as its own)? Does it inject `X-User-Token` / `X-User-Roles`? Several defects in §17 depend on it, and any Hub-driven money-moving action needs it settled.
44. **Per-plan pickup offset.** Does any prod plan have `router_pickup_days_after_expiry` other than 15?
45. **Legacy status in Wiom Hub.** Which API feeds the numeric legacy status that Wiom Hub labels (0 TODO … 3 SEND TO WIOM)?
46. **Time zones.** Does the customer profile service run in UTC in prod? Its order creation time uses the server's zone while the late-fee calculation uses UTC.
47. **Hub customer-module users.** Which team holds the Wiom Hub customer-module return permissions, and is anyone using the return tab for refunds?
48. **Archival target.** What is the deployed `CSP_GATEWAY_SVC_BASE_URL` that customer-java uses for `USER_CANCELLATION`?
49. **Customer gateway.** How does customer-gateway-service route and authorise the customer app's calls to customer-java and the customer profile service (not readable)?
50. **Kapture in prod.** Are `ENABLE_KAPTURE` and `ENABLE_KAPTURE_WEBHOOK` both true in prod, so that a Wiom CX user resolving a Kapture record as "Router Picked" closes the legacy record and triggers the customer SD refund with no custody check? Which tool do Wiom CX users actually use for pickups: Kapture, Wiom Hub, or both?
51. **Network effect of PENDING_DEACTIVATION.** Does the network edge (RADIUS or the NAS) cut access when a connection enters PENDING_DEACTIVATION on an active plan, or only at plan expiry? Readable code shows no access change.
52. **PIN-routed calls.** Do NBREC pickups get IVR PINs in practice (the PIN registry accepts task type NBREC), and can PIN-routed calls be joined to a pickup task? This is the only possible server-side link between a call and a pickup.
53. **IVR routing flag.** What is the prod value of `IVR_USER_CONNECTION_ENABLED`, and how many CSPs are in the IVR cohort with active SIM inventory? Everyone else gets the customer's real number from the "masked" endpoint (ISS-NBREC-175).
54. **Dropped recharges.** How many `RENEWAL_CAPTURE_PAYMENT` messages does CRV reject (csp-bridge WARN "skipping retry"), and how many customers in recovery have a newer connection than the one in recovery (ISS-NBREC-180)?
55. **Wiom agent visits.** Who are the "Wiom agents" the CSP app tells CSPs to hand RETRIEVAL_PENDING Netboxes to, and who schedules their visits? Are visits guaranteed inside `max-retrieval-window-days`? Which warehouse return type ("Return By Partner" or "Return By RA") is recorded for an agent-collected CSP return? This decides whether the retrieval timeout charges CSPs for missed visits and whether normal returns are logged as 3PL anomalies (ISS-NBREC-183, ISS-NBREC-184).
56. **Kapture-created pickups.** Does a legacy `ROUTER_PICKUP` record created directly from a Kapture disposition ("ROUTER PICKUP\|SERVICE NOT AVAILABLE IN NEW AREA (SHIFTING)" and others) reach customer-java's pickup routine, and so the CSP platform, or does it stay in the legacy chain only?
57. **Exit timers.** What are the prod values of the routing-restriction period and the S3 reallocation timeout, and is the exit timer sweep (which runs the P36 forced closure) scheduled in prod? Together they decide whether an exit raises pickups and whether exits ever reach S6 (§3.4, ISS-NBREC-190).
58. **Alternate numbers.** Does the telephony provider dial the bridge's destination list (registered number, then alternates) in sequence within one masked call?
59. **Happy code to the customer.** How does the customer receive the install happy code (customer app, message, or the BDO)? The readable customer-app code reads only the verified marker.
60. **Scan-attempt log retention.** How long are TAS's `nbrec_scan_attempt_logged` log lines retained, and are they queryable by task id for support or dispute review?
61. **Zone granularity.** How many connections share a zone id in practice, and what share of pickup tasks carry a numeric (resolvable) zone id versus a `zone_` id or `UNKNOWN`? This decides whether the stored zone id is usable as a pickup locality (ISS-NBREC-185).
62. **Install-day reminder cron.** Does the daily EventBridge rule that calls TAS `POST /internal/task/install-day-reminders` exist in prod, and at what hour? It is the precedent for any daily pickup summary (§14.1).
63. **CleverTap handling of pickup pushes.** Do the `pickup_task_created`, `pickup_task_assigned` and payout campaigns override `page_name` in their own key-value pairs? Does CleverTap still fire a live-triggered campaign for an event whose `ts` is backdated by hours or days (ISS-NBREC-192, ISS-NBREC-193)?
64. **Service-request verification.** Which SRS resolutions always carry a verification-log entry with a telemetry verdict, and can the connection-validation check verify a PAUSED or PENDING_DEACTIVATION connection? This decides whether any service-request status can be read as "fault fixed" (§16.7).
65. **Swap evidence from the network.** Does the legacy remote service hold a connection-to-Netbox mapping (and history) that could independently show which Netbox serves a connection? Who produces `CUSTOMER_DEVICE_SWAPPED`, and how many Hub or legacy swaps, and deactivations inside a custody swap window, happen per month (ISS-NBREC-195, ISS-NBREC-196)?

---
## Appendix A: Source map

Paths are relative to each repository root at the refs in the header. CSP-platform services live under `csp-os-yaml/services/<service>/`. Abbreviations: `NB/` = `csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/`; `ACS/` = `csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/`; `PS/` = `csp-payment-settlement-service/src/main/java/io/wiom/csp/payment_settlement/`; `COMP/` = `csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/`; `GW/` = `csp-gateway-service/src/main/java/in/wiom/gateway/`; `NOTIF/` = `csp-notification-service/src/main/java/io/wiom/csp/notification/`; `CPS/` = `customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/`; `SRS/` (revision 3 rows) = `csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/`.

### A.1 Sections

| Section | Service | Key files |
|---|---|---|
| §2 Systems (customer app transport) | CustomerApp-KOTLIN | `core/network/src/main/java/com/wiom/core/network/AppConfig.kt:93-96, 153-169, 177-192` |
| §3 Triggers (customer app) | CustomerApp-KOTLIN | `feature/renewal/.../navigation/RenewalNavGraph.kt`; `viewmodel/ManageViewModel.kt:85-97`; `viewmodel/RouterRecoveryUpiViewModel.kt:72-129`; `ui/RouterRecoveryScreen.kt`; `feature/chat/.../navigation/ChatNavGraph.kt:186-247`; `viewmodel/ChatViewModel.kt:2087-2185`; `core/model/.../RenewalModels.kt:287-288` |
| §3 Triggers (customer profile service) | customer-profile-service | `controller/SecurityDepositController.java:27-70`; `CPS/service/impl/SecurityDepositServiceImpl.java:68-332` (165-171 pickup before order; 167 pickup call; 223-247 amount and save), `438-620` (existing-order update: 465-508 immediate payout; 80-84 SUCCESSFUL; 95-139 charge add/remove; 147-153 UPI only if empty); `validation/ValidationUtils.java:31-55`; `client/CustomerSecurityDepositClient.java` |
| §3 Triggers (customer-java) | customer-java | `service/impl/RouterPickupService.java:57-299` (95-98 NAS id; 105-185 R15 path; 154 legacy request; 157-180 deactivation); `service/impl/InternetPlanProcessor.java:625-876` (653-659 T24; 865-876 R15 schedule); `service/processor/CustomerEventR15Processor.java:50-93`, `CustomerEventT24Processor.java:85-113`, `CustomerEventR7Processor.java:74-81`, `CustomerEventR11Processor.java:74, 96-101`, `CustomerEventR3Processor.java:86`, `R25`; `service/impl/EventSchedulerService.java:33-63`; `service/impl/CustomerService.java:496-521`; `service/impl/CoreCustomerService.java:81-88, 92, 173, 179, 301, 397, 403`; `controller/EventExecutionController.java`; `config/RabbitMQConsumerConfig.java:104-160`; `service/handler/ticket/RouterPickupTicketEventHandler.java:36`; `controller/SecurityDepositController.java:108-116` |
| §3 Chat intent | booking-service-java | `config/workflow/CustomerStateIntentWorkflowMapping.java:50-125`; `domain/enums/CustomerWorkflows.java:40-69`; `service/enhancedchat/WorkflowDispatchService.java:186-195`; `resources/version-gates.yml:9` |
| §3.4–3.5 Connection Lifecycle, Exit | csp-connection-lifecycle-service, csp-exit-service | CL `application/impl/InboundEventProcessingServiceImpl.java:696-875` (749-795 customer request; 799-826 exit fan-out), `876-920` (T8 only via `DEACTIVATION_COMPLETE`), `1268-1354` (rescue: window branch, emits), `1415-1483` (device returned → DEACTIVATED), `1495-1560` (reconfirm), `1673-1688` (lookup); `domain/service/ConnectionGuards.java`; `ConnectionRescueServiceImpl.java:30-60`; `api/InternalTaskController.java:65-87` (P77 de-wired); `ConnectionTimeoutScheduler.java:96-130`; `resources/application.yml:69-150` (subscriptions); `shared-libs/csp-event-contracts/.../DeactivationComplete.java` (contract only); Demand Allocation `resources/application.yml:244-246`; Exit `application/impl/ExitServiceImpl.java:179-183, 340-356, 548-567, 758-872` |
| §3.5, §11.3 Customer Access | csp-customer-access-service | `application/impl/InboundEventProcessingServiceImpl.java:440-448, 476-490, 1072-1073` |
| §4, §10 Custody | csp-asset-custody-service | `ACS/application/impl/InboundEventProcessingServiceImpl.java:46-113` (deactivation entry), `253-366` (exit retrieval and S5 fan-out), `465-521` (bind), `600-760` (rescue vs activated), `780-850` (report-unable LOST), `860-990` (restore, reversal, recovery confirm); `ACS/api/InboundEventController.java:145-168`; `ACS/api/dto/InternalRecoveryRequest.java`; `ACS/application/impl/BlockedPickupCorrectionServiceImpl.java:44-203`; `ACS/application/impl/BlockedPickupEvaluationServiceImpl.java:35, 55-76`; `ACS/infrastructure/config/OpsCustodyLossProperties.java:16-37`; `ACS/application/impl/CustodyStateServiceImpl.java` (84-121 state read; 231-273 loss declaration; 312-484 warehouse; 604-713 sweeps and write-off; 1016-1072 accept-return; 1266-1384 resolve and scan; 1549-1691 reconfirm; 1919-1969 timeout sweep; 1985-2092 cap recall and T19; 2296-2515 cancel and revert); `ACS/domain/service/NetboxCustodyStateMachine.java`; `ACS/api/BatchTriggerController.java:28, 49, 99-165`; `ACS/infrastructure/config/AssetCustodyParameters.java`; `ACS/infrastructure/config/EventBridgeTaskScheduler.java`; `resources/application.yml:121-327`, `application-prod.yml:6, 15, 19, 58`, `application-qa.yml:46, 75-87`, `application-local.yml` |
| §4.2, §5 Pickup task | csp-tas-service | `NB/domain/model/*.java`; `NB/domain/service/CandidateStateMachine.java:66-102`, `CandidateGuards.java`, `NbrecCspActionableResolver.java`; `NB/application/impl/InboundEventProcessingServiceImpl.java:69-439` (135 deadline; 185-227 warehouse return; 332-355 exit escalation; 402-420 supersede), `CandidateCommandServiceImpl.java:58-288` (224-262 assign, no state change), `VerificationCallbackServiceImpl.java:47-258`, `ThresholdTimerServiceImpl.java`, `TasCandidatesServiceImpl.java:128-170`; `NB/api/CandidateCommandController.java:25-89`; `NB/api/dto/ReportUnableRequest.java`, `ReportUnableReasonCode.java`; `NB/api/NbrecGlobalExceptionHandler.java:39-145`; `NB/domain/exception/*.java`; `NB/infrastructure/config/NbrecParameters.java:29-43`; `NB/infrastructure/adapter/HttpVerificationProviderAdapter.java`; `NB/infrastructure/scheduling/EventBridgeThresholdTimerScheduler.java:39-57`; `aggregation/service/AggregationEngine.java:138-145`, `QueueService.java:78-81`, `CandidateCollector.java:305`; `resources/application.yml:55-96, 252-267, 457-483, 509-510`; `application-prod.yml:34-40`; `db/migration/V013, V017, V054, V077, V088, V089` |
| §5 CSP app and gateway | wiom-csp-app, csp-gateway-service | App: `feature/home/.../ui/TaskDrilldownScreen.kt` (449-458 overflow; 943-1006), `drilldowns/pickup/PickupDrilldownContent.kt`, `ui/feed/TaskCard.kt:430-444`, `ui/feed/PickupCountdownLine.kt:63-76`, `drilldowns/netbox_recovery/NbrecOcrScanScreen.kt`, `viewmodel/HomeViewModel.kt` (1958-2001 assign; 2566-2569 direct CTA; 3202-3271 start and report-unable), `NbrecOcrViewModel.kt`, `NbrecPhotoViewModel.kt`, `ReportUnableSheet.kt`; `feature/pickup/.../scanner/*`, `PickupFlowViewModel.kt`, `PickupFlow.kt`; `feature/netbox/.../NetBoxViewModel.kt`, `AcceptReturnScreen.kt`, `DeviceDetailScreen.kt`, `PickupCohortScreen.kt:23-33`, `DeductionBreakdownScreen.kt:308-318`; `core/network/.../service/HomeApiService.kt:34`; `app/src/main/assets/*labels*.json`; `maestro/flows/pickup/pickup_happy_path.yaml:105` (stale test text). Gateway: `GW/home/service/NbrecStateSynthesizer.java`, `NbrecRecoveryRewardEnricher.java`, `NbrecDetailsAutoCloseGuard.java`, `HomeFacadeService.java`; `GW/feed/service/HomeFeedService.java:263-376, 487-686`, `NbrecBatchLineComposer.java`, `NbrecReasonComposer.java`, `TaskFamilyLabels.java:62`; `GW/home/controller/NbrecController.java:32-188`; `GW/home/client/NbrecPickupCompensationClient.java`; `GW/netbox/service/NetboxFacadeService.java`, `ActionWindowBuilder.java:96-112`, `NetboxStateProjection.java:27-43`; `GW/infra/controller/InternalNbrecController.java`; `GW/ivrcalling/controller/IvrCallingController.java` |
| §6 Technician | Technician-App | `feature/home/.../netbox/NetboxDrilldownScreen.kt:109-116, 276-352, 671-690, 929-935`; `core/network/.../HomeApiService.kt:17`; `feature/home/.../netbox/data/api/NbrecApiService.kt:15-38`; `app/src/main/assets/netbox_recovery_labels_hi_en.json:94-100`; wiom-csp-app `app/src/main/assets/netbox_recovery_labels_hi_en.json:119`; gateway `GW/feed/service/HomeFeedService.java:323-329` |
| §8 Wiom Ops | wiom-hub | `src/containers/csp-asset/netbox-pickup-tickets/*` (incl. `RaiseBlockedPickupDialog.tsx`, `NetboxPickupTicketDetail.tsx`, `NetboxPickupTicketsFilters.tsx`, `helper.ts`); `src/containers/csp-asset/asset-ledger/*` (`helper.ts:10-14`); `src/containers/pickup-tickets/*`; `src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx`; `src/containers/customer-exit/*`; `src/api/*.ts` |
| §9.1–9.2 CSP money | csp-compensation-service, csp-payment-settlement-service | Compensation: `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1005-1293` (1031-1049 method and SLA gates; 1059-1060 credit sub-type; 1133-1220 Path A/B pricing; 1225-1293 damage); `COMP/domain/model/RecoveryMethod.java`; `COMP/infrastructure/config/CompensationParameters.java:30-31, 60-69, 99-165, 351-352`; `resources/application.yml:156-205`; `COMP/domain/service/CustodyLossPricingCalculator.java`; `api/LossValuationParamsController.java`. Payment Settlement: `PS/application/impl/InboundEventProcessingServiceImpl.java:808-875` (payout credit), `920-1100` (999-1017 null go-live, 1007-1015 cadence), `1081-1157` (reconfirm; refund branch 1122-1146), `1166-1293` (reversal route; SD refund 1274-1280), `1341-1361` (credit rows); `PS/application/impl/DepositServiceImpl.java:466-547` (498-547 SD refund), `571-579`; `PS/application/impl/WalletServiceImpl.java:788-947`; `PS/application/impl/ReconciliationServiceImpl.java:170-662` (187-193 SETTLING skip; 250-263 go-live self-heal; 519-608 Path B); `PS/domain/service/CadenceDateResolver.java:35-55`; `PS/application/impl/LiabilityServiceImpl.java:55-226`; `PS/api/MarkLostPreviewParamsController.java:51-59`; `PS/infrastructure/config/PaymentSettlementParameters.java`; `resources/application.yml:170-180`, `application-prod.yml:19-22`, `application-qa.yml:25-30`; `db/migration/V24, V31, V37, V45, V50, V66` |
| §9.3 Carry fee | csp-asset-custody-service | `ACS/application/impl/CarryFeeAccrualServiceImpl.java:56-458` (79-81 flag scope; 122-131 same-run cap recall; 226-236 first charge; 296-311 EXEMPT re-check; 325-334 cadence gate; 356-411 decision at the end of the Carry Fee Idle Days Threshold; 427-458 paused spells); `ACS/application/impl/CarryFeeLifecycleServiceImpl.java:35-125, 270-292`; `ACS/application/impl/ExemptSetTracker.java:42-55`; `ACS/application/impl/FreeAllowanceServiceImpl.java:114-300`; `ACS/domain/service/CarryFeeStateMachine.java`, `CarryFeeEligibility.java`, `FreeAllowanceCalculator.java`; `ACS/domain/model/CarryFeeState.java`, `PendingCadenceReason.java`; `db/migration/V53__add_custody_received_at.sql:30` |
| §9.4 Customer SD refund | customer-profile-service, customer-java, payments-service, polygon | Customer profile service: `CPS/service/impl/SecurityDepositServiceImpl.java` (198-247 amounts, 211-212 late fee at creation, 200-212 deductions need a config id; 273-323 and 591-618 workflow gates; 333-433 resolve, FAILED-then-throw; 438-620 update; 753-1008 late fee (967-1007 tier calculation); 869-961 waive and close; 1096-1480 slabs, workflows, status update); `enums/*`; `db/migration/V10-V17`. customer-java: `controller/SecurityDepositController.java:38-150`; `controller/RouterPickupController.java`; `service/impl/RouterPickupCompletionService.java:40-84`; `service/impl/TicketService.java:286-346`; `service/impl/CustomerServiceV2.java:1013-1156`; `service/impl/CustomerStateService.java`. payments-service: `domain/model/PayoutPolicy.java:18-24`; `application/usecase/PayoutValidationService.java`, `PayoutService.java`; `adapter/gateway/razorpay/*`; `adapter/messaging/PaymentEventPublisher.java`; `application/webhook/RazorpayWebhookHandler.java`. polygon: `resources/db/migration/V3, V4`; `SecurityDepositConfigService.java` |
| §10 Warehouse | inventory-service, csp-bridge-service | `application/services/impl/PyropsServiceImpl.java:98-113`; `InventoryServiceImpl.java:469-625`; `infra/rabbitmq/InventoryEventConsumer.java`, `InventoryStateChangeEvent.java`; bridge `infrastructure/rabbitmq/InventoryDeviceReturnedConsumer.java`, `adapter/csp/AssetCustodyClient.java` |
| §11.5, §16 Wiom Hub permissions | wiom-hub | `src/constants/Menus.tsx:827-840`; `src/constants/appPermissions.ts:166, 208-210, 288-289, 317-319, 510-513`; `src/routes/ExternalModuleRoutes.tsx:129-132` |
| §11.5 Authorisation library | shared-libs | `csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:36-91`; `shared-libs/csp-auth-service/pom.xml:12-13`; TAS and Asset Custody `infrastructure/config/SecurityConfig.java` |
| §14 Notifications | csp-notification-service, message orchestrator, ivr-service | `NOTIF/translate/EventTranslator.java:55-70, 151-167, 239-244, 285-302, 365-383, 654-759`; `NOTIF/inbound/InboundEventProcessingService.java:83-90, 399-420, 708-745`; `NOTIF/inbound/RecipientFanOutDispatcher.java:58-59`; `resources/application.yml:80-251` (role mapping 184-255); `application-prod.yml`; `config/DeviceLossProperties.java`; customer profile service `client/WorkflowOrchestratorClient.java`; customer-java `util/WorkflowNames.java`, `service/processor/PaygRenewalNewUserEventProcessors.java:386-394, 432-439, 606-658`; ivr-service `infra/PinRegistryController.java:130-140` |
| §16 Legacy | tickets-service-net, partner-slot, customer-java | `i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:86-141, 255-357`; `Tickets/Services/TicketService.cs:1117-1176, 2212-2305`; `Tickets/Models/Ticket.cs:97-102, 158-170`; `Controllers/v1/KaptureTicketController.cs:1336-1340`; `Utilities/Utils.cs:374-386`; partner-slot `controller/RouterController.java`, `service/impl/RouterServiceImpl.java`, `TaskServiceImpl.java`, `db/migration/V6__create_router.sql`; customer-java `service/impl/CustomerExitService.java`, `service/processor/CustomerArchivalProcessor.java:89-197`, `client/cspgateway/CspGatewayServiceClient.java`, `config/CustomerConfigurationProperties.java:55` |
| SPEC-ONLY references | csp-os-yaml | `os/Connection_Lifecycle_OS_v1_7_1_LOCKED.md`; `os/Compensation_OS_v2_5_1_LOCKED.md:105,150`; `os/Payment_Settlement_OS_v3_4_1_LOCKED.md:408`; `yaml-prd/EXECUTION_SERVICES/es-netbox-recovery-service-prd-v1.9.yaml`; `redesign/es-netbox-recovery-service-prd-v1.3-simplified.yaml:329-333`; `yaml-prd/asset-custody-prd-v1.3.yaml:586,2139`; `os/Amendments/NETBOXRECOVERY-RECHARGE/3_Custody_OS_v1_12_Amendment.md`; `ACS Diff yaml/diff-compensation-prd-v1.4-to-v1.5-sd-architecture.yaml:499, 523-528` |
| §2, §8, §16.2–16.3 Kapture (revision 1) | tickets-service-net, customer-java | `i2e1-tickets/Tickets/Controllers/v1/KaptureTicketController.cs:335, 375, 1290-1301, 1331-1350` (Router_Picked → ROUTER_PICKED, Customer_Recovered → RECOVERED; UpdateTicketStatus); `Tickets/Services/TicketService.cs:1055-1062` (isNotifyCustomer = true default), `1117-1172` (ROUTER_PICKUP RESOLVED → CLOSED; CUSTOMER_CLOSE_TICKET to CUSTOMER_FIFO); `Tickets/Constants/Constants.cs:427-431` (IsKaptureEnabled reads both flags); customer-java `service/impl/TicketService.java:287-345` (acts only on ROUTER_PICKED) |
| §2, §11.5 gateway reads; §11.5 caller identity (revision 1) | csp-gateway-service, csp-tas-service | `GW/../resources/application.yml:368-384` (connection-lifecycle, asset-custody URLs; no CAEO); `GW/customerlookup/service/CustomerLookupFacadeService.java:30-42`; `GW/infra/security/JwtService.java:49-60` (cspId, cspUserId, userId, roles claims); `GW/infra/security/UserAuthContextWebFilter.java:19-60` (any Bearer parsed; 401 on failure); `GW/home/controller/NbrecController.java:110-121`; `GW/home/client/NbrecClient.java:62`; TAS `install/infrastructure/config/CorrelationFilter.java:18-26, 94-122` (decode without signature check; skips /events/); `install/api/CandidateCommandController.java:126-136`; `install/domain/service/InstallationGuards.java:290-314` (GUARD-ES-INSTALL-23); `NB/api/NbrecCandidateTimelineController.java:48` (only NBREC reader) |
| §3.2 Validation; ISS-30 (revision 1) | customer-profile-service, customer-java | `CPS/validation/ValidationUtils.java:30-40`; `CPS/controller/SecurityDepositController.java:28-36` (validation first); customer-java `service/impl/RouterPickupService.java:128-145` (selfDrop=false; failure swallowed) |
| §3.2 Plan still active (revision 1) | csp-customer-access-service, customer-java | CAEO `application/impl/InboundEventProcessingServiceImpl.java:278-312` (CL_DEACTIVATION_INITIATED state tracking only), `430-450` (T8 on CL_CONNECTION_DEACTIVATED); customer-java `service/impl/RouterPickupService.java:76-182` |
| §4 custody episode; §9.1 once per spell; §10 (revision 1) | csp-asset-custody-service | `db/migration/V26__create_custody_episode_table.sql:1-50`, `V27__add_episode_and_holder_to_netbox_custody.sql:7, 25`, `V28__add_episode_id_to_custody_audit_log.sql:6-10`; `ACS/application/EpisodeService.java:23, 31`; `ACS/application/impl/EpisodeServiceImpl.java:42, 62`; `ACS/application/impl/DeviceOrderServiceImpl.java:317` (sole openEpisode caller); `CustodyStateServiceImpl.java:458, 1224` (closeEpisode); `ACS/domain/model/OpeningTrigger.java:6-14`; no setter for loss_liability_ref / recovery_credit_ref in `src/main` |
| §4.1 LOST row (revision 1) | csp-asset-custody-service, csp-payment-settlement-service | `ACS/infrastructure/persistence/NetboxCustodyEntity.java:75-76, 92-117, 239-240` (no lost_at); `ACS/application/impl/CustodyStateServiceImpl.java:1403-1411` (resolvePreLostStatus CRP → IDLE); `ACS/infrastructure/persistence/CustodyAuditLogEntity.java:31-34, 123`; `PS/infrastructure/persistence/RecoverableDueEntity.java:135-138` (loss_detected_at) |
| §4.2 where times are recorded; §5.4 step 3 (revision 1) | csp-tas-service | `NB/infrastructure/persistence/ExecutionCandidateEntity.java:45-229` (no acknowledged_at; assigned_at, cancellation_*, failure_reason, recovery_method, deadline_at, recovery_pending_since, updated_at); `NB/application/impl/CandidateCommandServiceImpl.java:60-81, 297-315` (ack → attention bump and nbrec_attention_event_log); `NB/infrastructure/persistence/AttentionEventLogEntity.java:23`; `NB/infrastructure/persistence/VerificationRecordEntity.java:31-71` (rejection_reason_source); `db/migration/V015__create_nbrec_verification_records_table.sql:3-19`; `NB/api/dto/NbrecCandidateSummaryResponse.java:7-30` |
| §4.3, §10, §15 warehouse return deactivation (revision 1) | csp-connection-lifecycle-service, csp-asset-custody-service | CL `application/impl/InboundEventProcessingServiceImpl.java:1415-1460` (any non-DEACTIVATED state → DEACTIVATED); `ACS/application/impl/CustodyStateServiceImpl.java:360-369` (current else last connection id), `434-442` (emit for any return referencing a connection), `476-496` (returner inference; unknown → CSP) |
| §5.1 retention; §5.5 (revision 1) | csp-tas-service, wiom-csp-app | `NB/infrastructure/persistence/ExecutionCandidateRepository.java:42-60`; `NB/application/impl/TasCandidatesServiceImpl.java:66-78`; `CandidateCommandServiceImpl.java:70, 111, 297-301`; `InboundEventProcessingServiceImpl.java:141, 421-438`; `ThresholdTimerServiceImpl.java:111`; `VerificationCallbackServiceImpl.java:271`; csp-tas-service `application.yml:466-471`; `application-prod.yml:40`; app `feature/home/.../viewmodel/HomeViewModel.kt:3257-3273` |
| §5.1 subtitles; §5.2 CANCELLED banner and passive states; §13.1 templates (revision 1) | csp-tas-service, csp-gateway-service, wiom-csp-app | `NB/application/impl/CandidateCommandServiceImpl.java:169`; `NB/application/impl/InboundEventProcessingServiceImpl.java:316-319, 340-343, 375-378, 403-406`; `GW/feed/service/NbrecReasonComposer.java:31-58`; `GW/home/service/NbrecRecoveryRewardEnricher.java:26-52`; app `feature/home/.../drilldowns/pickup/PickupDrilldownContent.kt:92-94, 276, 495-506`; `app/src/main/assets/netbox_recovery_labels_hi_en.json:350-361, 542-549` |
| §5.2 reward display source; §12 rate-card-version (revision 1) | csp-compensation-service, csp-gateway-service | `COMP/api/LossValuationParamsController.java:18-44`; `COMP/api/dto/LossValuationParamsResponse.java:12-30`; `GW/home/service/NbrecRecoveryRewardEnricher.java:43-51` |
| §5.2 Contact (revision 1) | wiom-csp-app, csp-gateway-service, ivr-service | app `core/network/.../service/IvrApiService.kt:36-48, 64-70`; `GW/ivrcalling/dto/request/CallInitiateRequest.java:6-8`; `GW/ivrcalling/controller/IvrCallingController.java:49-95`; `GW/ivrcalling/client/IvrCallingClient.java:55-61`; `GW/ivrcalling/dto/request/IvrCallInitiateRequest.java`; ivr-service `userconnection/infra/CspCallController.java:23-26`; `userconnection/application/service/impl/CallServiceImpl.java:114-147`; `userconnection/application/config/IvrRoutingProperties.java:8-11`; `resources/application.yml:198-199`; `db/migration/V16__create_table_user_connection_call_logs.sql`, `V27__create_ivr_pin_registry.sql`, `V39__create_table_device_call_log.sql`; `userconnection/domain/model/CandidateType.java:6` |
| §5.3 install comparison (revision 1) | csp-tas-service, csp-gateway-service, wiom-csp-app | TAS `install/domain/model/CandidateState.java:63-64`; `install/application/impl/CandidateWorkflowServiceImpl.java:1583-1620` (TECHNICIAN_CHANGED); `install/api/CandidateCommandController.java:121-136`; `GW/feed/service/HomeFeedService.java:493-521`; app `viewmodel/HomeViewModel.kt:1862-1940` (install assign), `1945-2010` (NBREC assign, acknowledge first) |
| §5.4 scan outcome (revision 1) | wiom-csp-app, csp-tas-service | `feature/home/.../viewmodel/NbrecOcrViewModel.kt:80-108, 218-224`; `core/data/.../repository/NbrecRepository.kt:138-168`; `feature/home/.../drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:142-148`; `app/.../navigation/AppNavGraph.kt:1253-1296`; `NB/api/NbrecGlobalExceptionHandler.java:49-52` |
| §5.6 custody scan; §12 scan keys (revision 1) | wiom-csp-app, csp-asset-custody-service | app `feature/netbox/.../ui/custody/CustodyScanAnalyzer.kt`, `CustodyLabelVerifier.kt`, `CustodyDeviceIdExtractor.kt`, `CustodyViewModel.kt:26-31, 108-125`; ACS `resources/application.yml:247-250`; `ACS/application/impl/CustodyStateServiceImpl.java:1250, 1757-1769` (attempt spent), `1834-1888` (one open session per CSP; exhausted or lapsed → fresh session), `1365-1373` (scan photo to audit only) |
| §5.6 cohort list; §9.2 (revision 1) | csp-gateway-service, csp-payment-settlement-service | `GW/netbox/service/NetboxFacadeService.java:1675-1684, 1735-1751`; `PS/api/LiabilityController.java:124-175`; `PS/application/impl/LiabilityServiceImpl.java:198-229`; `PS/application/LiabilityService.java:262-283` |
| §5.6 Netbox detail for LOST (revision 1) | wiom-csp-app, csp-gateway-service, csp-asset-custody-service | see Appendix A.2, ISS-NBREC-177 |
| §6 screen mapping and S06 copy (revision 1) | Technician-App, csp-gateway-service | `feature/home/.../netbox/NetboxDrilldownScreen.kt:99-121, 290-295, 315-352, 598, 658-694, 811-820`; `app/src/main/assets/netbox_recovery_labels_hi_en.json:470-493`; `core/common/.../labels/WiomLabels.kt:43-57`; `GW/home/service/NbrecStateSynthesizer.java:36-52` |
| §7 step 1 partner details (revision 1) | customer-profile-service, customer-java | `CPS/service/impl/SecurityDepositServiceImpl.java:666-713`; `CPS/client/PartnerClient.java:15-30`; `customer-profile-service/src/main/resources/application-prod.properties:41`; customer-java `service/impl/RouterPickupService.java:108-127` |
| §8 Hub reach and reads (revision 1) | wiom-hub, csp-gateway-service, csp-tas-service, csp-asset-custody-service, csp-compensation-service | wiom-hub `src/config/env.ts:36-47`; `src/api/axios.ts:10-24`; `src/api/csp-gateway-service.ts:490-521`; `src/api/csp-asset-custody-service.ts:200-218`; `src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTicketsFilters.tsx:28-35, 142-173`; `GW/config/SecurityConfig.java:20-27`; `GW/infra/controller/InternalNbrecController.java:35-43, 72, 93-100`; `NB/api/InternalNbrecQueryController.java:37-91`; `ACS/api/InternalNetboxCustodyController.java:16, 31-41`; `COMP/infrastructure/security/CurrentActorResolver.java:6-33`; csp-rv-service and csp-recharge-automation-service `CurrentActorResolver` (X-User-Token) |
| §9.1 ₹0 outcomes and traceability (revision 1) | csp-compensation-service, csp-payment-settlement-service, csp-gateway-service | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1021-1049` (no-payout returns), `1056-1077` (ledger row: program_ref and device_id); `PS/application/impl/InboundEventProcessingServiceImpl.java:775-783, 840-854` (remarks); `GW/wallet/dto/response/LedgerEntriesResponse.java:45-52`; `GW/home/client/NbrecPickupCompensationClient.java:8-27` (stub) |
| §9.2 projected date (revision 1) | csp-payment-settlement-service | `PS/api/MarkLostPreviewParamsController.java:35-59` |
| §11.3 recharge chain (revision 1) | customer-java, csp-bridge-service, csp-crv-service, csp-connection-lifecycle-service, csp-customer-access-service | see Appendix A.2, ISS-NBREC-180; customer-java `util/RabbitMQConstants.java:31`, `service/impl/RabbitMQPublisherService.java:50` |
| §11.4 exit stage (revision 1) | csp-tas-service | `install/api/InboundEventController.java:123-128`; `install/domain/event/inbound/ExitStageChanged.java`; `recharge/api/InboundEventController.java`; no EXIT_STAGE reference under `netbox_recovery` |
| §14.2 delivery (revision 1) | message-orchestrator-service | `service/WorkflowTriggerService.java:60-66, 537-585, 615-667` |
| §15, §16.3 customer id on NBREC events (revision 1) | csp-tas-service, csp-asset-custody-service | `NB/infrastructure/adapter/HttpCustomerEnrichmentAdapter.java:46-92`; `NB/application/impl/CandidateCommandServiceImpl.java:205-218`; `NB/application/impl/InboundEventProcessingServiceImpl.java:162, 270-292`; `NB/domain/event/outbound/EsNbrecCandidateCreated.java:10-22`; `NB/application/impl/TasCandidatesServiceImpl.java:26` (SOURCE_SERVICE = es-netbox-recovery-service); ACS `resources/application.yml:149-151` (only subscription); `ACS/infrastructure/persistence/NetboxCustodyEntity.java:75-76`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:407`; `ACS/domain/event/outbound/DeviceEnteredCustomerRecovery.java:19-28`; `ACS/domain/event/outbound/DeviceRecoveryConfirmed.java:11-25` |
| §18 partner-slot lever (revision 1) | partner-slot | `entity/InstallationSlotConfiguration.java:12-45`; `entity/SlotConfiguration.java:23-27`; `entity/SlotData.java:25-40` |
| §19 Q10 (revision 1) | csp-connection-lifecycle-service | `application/impl/InboundEventProcessingServiceImpl.java:530-585` (RECHARGE_EXPIRED ACTIVE → PAUSED), `1182-1183` (PAUSED → PENDING_DEACTIVATION, de-wired P76) |
| §13.1 AssigneeType (revision 1) | csp-tas-service | `db/migration/V054__nbrec_add_task_assignment_columns.sql:2-16`; `V055__nbrec_create_ref_assignee_type.sql:2-8` |
| §0, §3.5, ISS-81 deactivation reason stored vs sent (revision 2) | csp-connection-lifecycle-service | `application/impl/InboundEventProcessingServiceImpl.java:706` (connection-keyed source guard CUSTOMER_APP), `721`, `773` (stored reason hard-coded), `738`, `790` (emitted reason = payload); `domain/event/outbound/ClDeactivationInitiated.java:18-19` |
| §3.5 what a connection holds (revision 2) | csp-connection-lifecycle-service | `infrastructure/persistence/ConnectionEntity.java:27, 33, 36-37` (customerId, zoneId, service_address JSONB); `application/impl/ConnectionLifecycleServiceImpl.java:39-47` and `application/impl/InboundEventProcessingServiceImpl.java:121-125` (address set at creation only), `ConnectionMigrationService.java:52`; `InboundEventProcessingServiceImpl.java:63-64, 83-96` (REQUESTED/PENDING_INSTALL in-flight check); `db/migration/V001__create_connections_table.sql:8-9`; csp-tas-service `db/migration/V074__shifting_candidate_new_address.sql:1` |
| §3.1 R25 row, ISS-83 holdTill writer (revision 2) | customer-java | `service/handler/CustomerFunctions.java:802-860` (CUSTOMER_HOLD_ROUTER: parse holdTill, fall back to now, festive coupon, setHoldTill); `service/handler/CustomerSqsHandler.java:121`; `service/processor/CustomerEventR25Processor.java:86-94` |
| §2, §3.1, §13.5, §16.5 Kapture shifting and pickup dispositions (revision 2) | tickets-service-net | `i2e1-tickets/Tickets/Helpers/KaptureHelper.cs:282, 286-298, 312-313`; `Controllers/v1/KaptureTicketController.cs:465-470, 1192-1215` (subtype resolution); `Utilities/Utils.cs:376-386, 533-590` (SRS notify, new_address); `StartUpClass/BootsStrapServices.cs:143-162` (SHIFTING_COMPLETED from task extraData; SHIFTING bypass); `Services/KaptureBootstrapImplementations/HandleShiftingNotServiceableHandler.cs:44-70`; `Factories/HandleFactory.cs:44-45` |
| §16.5 Shifting (SRS, TAS, gateway, apps) (revision 2) | csp-support-resolution-service, csp-tas-service, csp-gateway-service, wiom-csp-app, Technician-App, wiom-hub | SRS `application/impl/ComplaintServiceImpl.java:201-203, 988-1137`; `db/migration/V15__shifting_complaint_columns.sql:2-3`; `resources/application-prod.yml:30-34`; `resources/application.yml:101-135`; `domain/model/UnresolvableReason.java:8-14`; `application/impl/InboundEventProcessingServiceImpl.java:93-145`. TAS `restore/domain/model/TaskFamily.java:5`, `restore/domain/model/NotServiceableReason.java`, `restore/application/impl/RestoreCandidateServiceImpl.java:625-662`; `aggregation/service/TasGuards.java:20-31`; `db/migration/V072__add_shifting_to_task_family_constraint.sql:8`. Gateway `home/controller/ShiftingActionController.java:36-63`. Apps: wiom-csp-app `feature/home/.../ui/drilldowns/shifting/*`; Technician-App `feature/home/.../shifting/ShiftingDrilldownScreen.kt`; no shifting entry in CustomerApp-KOTLIN. wiom-hub `src/containers/cx-module/refund-requests/helper.ts:2` |
| §3.4 exit stages, emission points, S5, custody gate (revision 2) | csp-exit-service, csp-demand-allocation-service, csp-payment-settlement-service, csp-asset-custody-service | Exit `domain/model/ExitState.java:4-10`; `domain/service/ExitStateMachine.java:20-30, 64-74`; `application/impl/ExitServiceImpl.java:179-183` (B2 at S1), `319-331` (restriction timer → S4, no emission), `333-357` (S3 reallocation timeout → SYSTEM_DEACTIVATION), `219-255`, `731-744`, `855-872`; Demand Allocation `application/impl/InboundEventProcessingServiceImpl.java:203-229`; see A.2 ISS-NBREC-188 to 190 |
| §4.2 stored customer and location fields, lookups (revision 2) | csp-tas-service, csp-gateway-service, wiom-csp-app | TAS `db/migration/V013__create_nbrec_execution_candidates_table.sql:4-50` (last_connection_id, zone_id, customer_address, locality), `V047__nbrec_add_customer_enrichment_columns.sql:3-6`, `V048__nbrec_add_customer_status_and_migrated_flag.sql:1-5` (mobile dropped, PII), `V054__nbrec_add_task_assignment_columns.sql:6-10`; `NB/infrastructure/adapter/HttpCustomerEnrichmentAdapter.java:49-130`; `NB/application/impl/InboundEventProcessingServiceImpl.java:105-130, 157-166`; `NB/api/dto/NbrecCandidateDetailResponse.java:20-35`; `NB/api/dto/CandidateResponse.java:17-45`; `NB/infrastructure/persistence/ExecutionCandidateRepository.java:70-82` (active by last connection + CSP); `GW/home/controller/NbrecController.java:165-182`; `GW/home/dto/response/NbrecDetails.java:20-24`; csp-connection-lifecycle-service `db/migration/V001__create_connections_table.sql:8`; app `feature/home/.../drilldowns/pickup/PickupDrilldownContent.kt:174-219` |
| §5.1 group list, §11.7 aggregation, §12 TAS wrapper keys (revision 2) | wiom-csp-app, csp-gateway-service, csp-tas-service | app `feature/home/.../ui/NbrecListScreen.kt:52-100`; `viewmodel/HomeViewModel.kt:5622-5668, 6543-6550`; `ui/feed/TaskCard.kt:77-99, 321-323, 380-395`; `GW/feed/service/HomeFeedService.java:164-219, 608, 792-797`; `GW/common/CapacityZoneIds.java:55-63`; TAS `aggregation/service/AggregationEngine.java:122-176`; `aggregation/config/TasParameters.java:13, 19-42`; `aggregation/service/TasGuards.java:23-31, 102-106`; `db/migration/V037__nbrec_aggregation_individual.sql:1-33` |
| §5.2 alternate numbers (revision 2) | ivr-service, csp-gateway-service | ivr-service `userconnection/application/service/impl/CallServiceImpl.java:113-146`; `GW/ivrcalling/adapter/HttpBookingLookupAdapter.java:28-47`; `GW/ivrcalling/controller/IvrCallingController.java:49-66` |
| §5.3, §18 happy code (revision 2) | booking-service-java, csp-tas-service, wiom-csp-app, CustomerApp-KOTLIN | booking-service-java `service/impl/BookingService.java:684-725` (verifyHappyCode: idempotent, compare booking otp, markInstallationComplete, CleverTap booking_otp_verified), `service/impl/BookingServiceV2.java:186-202`; TAS `install/application/impl/OtpServiceImpl.java:94-291`, `install/infrastructure/adapter/I2e1BookingHappyCodeOtpAdapter.java:5-50` (@Primary; comment on customer-app display), `resources/application.yml:369`; app `core/network/.../service/InstallationApiService.kt:110-113, 322-330`, `feature/installation/.../ui/screens/FinalStepScreens.kt:99-107`; CustomerApp-KOTLIN `core/model/.../BookingResponse.kt:131-158`, `feature/renewal/.../viewmodel/ManageViewModel.kt:111` (reads VERIFY_HAPPY_CODE marker only) |
| §5.4 enrichment in commit path, outcome table, analytics, scan log (revision 2) | csp-tas-service, wiom-csp-app | `NB/application/impl/CandidateCommandServiceImpl.java:186-223` (terminal check, device mismatch IllegalArgumentException, enrichment inside @Transactional); `NB/infrastructure/adapter/HttpCustomerEnrichmentAdapter.java:53-120`; `NB/api/NbrecGlobalExceptionHandler.java:35-145` (basePackages netbox_recovery; no IllegalArgumentException handler); `install/api/GlobalExceptionHandler.java:31, 37, 157-161`; `NB/domain/service/CandidateStateMachine.java:84-92`; `NB/domain/service/CandidateGuards.java:125-134`; `NB/application/impl/ScanAttemptLogServiceImpl.java:21-34` (no persistence, 7-day link, MDC fields); `NB/api/ScanAttemptLogController.java:31-38`; app `feature/home/.../viewmodel/NbrecOcrViewModel.kt:35, 80-91` (AnalyticsTracker; execution_id, device_id, flow_used) |
| §5.6 report condition DAMAGED; Netbox-tab task join (revision 2) | csp-gateway-service, wiom-csp-app, csp-asset-custody-service | `GW/netbox/service/NetboxFacadeService.java:1478-1513` (DAMAGED → initiateReturn), `660-668`, `1073-1077`; `GW/netbox/client/NetboxTasClient.java:28-34`; app `feature/netbox/src/test/.../ui/MarkLostEntryTest.kt:17-40`; `ACS/application/impl/CustodyStateServiceImpl.java:277-310` (initiateReturn: initiator CSP, carry fee paused) |
| §8 Hub list fields (revision 2) | csp-tas-service | `NB/api/dto/NbrecCandidateSummaryResponse.java:7-29`; `NB/api/InternalNbrecQueryController.java:89-105` |
| §10 Netbox Risk Exposure, free stock, agent handover (revision 2) | csp-asset-custody-service, csp-payment-settlement-service, csp-gateway-service, wiom-csp-app | `ACS/infrastructure/persistence/NetboxCustodyRepository.java:262-296`; `ACS/application/impl/ProvisioningEngineImpl.java:88-127, 163-215`; `ACS/application/impl/DepositSummaryServiceImpl.java:18-39`; `ACS/domain/service/StockGapCalculator.java:15-28`; csp-asset-custody-service `resources/application-prod.yml:44-58`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:925-955` (recovery → IDLE); `PS/application/impl/InboundEventProcessingServiceImpl.java:881-915`; `PS/infrastructure/persistence/CspExposureEntity.java:12-17`; `GW/wallet/dto/response/WalletHomeResponse.java:172-173`; app `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1102-1104, 1214-1216, 2770-2792`, `feature/netbox/.../viewmodel/NetBoxViewModel.kt:1895-1912` |
| §11.4 custody moves, exit reallocation, TAS restore exit subscription (revision 2) | csp-asset-custody-service, csp-demand-allocation-service, csp-connection-lifecycle-service, csp-visibility-service, csp-tas-service | `ACS/application/impl/InboundEventProcessingServiceImpl.java:122-190` (REALLOCATION_INITIATED), `990-1052` (T_TRANSFER: DEPLOYED only, CSP_MISMATCH, setCspId, exposure −1/+1); `ACS/api/InboundEventController.java:25-40` (only reallocation routed); csp-asset-custody-service `resources/application.yml:120-122`; csp-support-resolution-service `resources/application.yml:112`; no Java producer of REALLOCATION_INITIATED under `csp-os-yaml/services`; `ACS/domain/model/ClosingTrigger.java:16`, `OpeningTrigger.java:14`, `db/migration/V25__episode_ref_enums.sql:32, 46`; Demand Allocation `application/impl/InboundEventProcessingServiceImpl.java:203-229`; CL `resources/application.yml:81` (CL_CSP_CHANGED publisher); Visibility `resources/application.yml` (sole subscriber); TAS `resources/application.yml:230-232, 640-642, 729-731`, `restore/api/InboundEventController.java:140` |
| §11.5 GUARD-ES-NBREC-03 (revision 2) | csp-tas-service | `NB/domain/service/CandidateGuards.java:64-101` (assignee-aware overload; no caller); `NB/application/impl/CandidateCommandServiceImpl.java:91-92` (submit-proof calls the simple overload); `NB/domain/exception/CallerAppBlockedException.java:8-17`; `NB/api/NbrecGlobalExceptionHandler.java` (CallerAppBlocked and MemberMismatch → 403); `install/domain/exception/TechnicianMismatchException.java:7-17` |
| §11.6 carry-fee accrual prod trace (revision 2) | csp-asset-custody-service | `ACS/application/impl/CarryFeeAccrualServiceImpl.java:428-441` |
| §14.2 other channel (revision 2) | customer-java | `service/impl/CommunicationService.java:20-21, 35-72`; `client/gupshup/GupshupSmsClient.java:16-42`, `GupshupWhatsappClient.java`; `service/handler/CustomerFunctions.java:985-1008` (push then SMS fallback); `service/processor/AutopayPaymentProcessor.java:284-285`; `service/processor/CustomerEventT26Processor.java:176` (WHATSAPP) |
| §18 idempotency and custody echo levers (revision 2) | csp-tas-service | `NB/application/impl/CandidateCommandServiceImpl.java:51, 225-230, 268-274`; `NB/api/dto/AssignTaskRequest.java:15`; `NB/application/impl/InboundEventProcessingServiceImpl.java:236-252` |
| §2, §11.5 customer-java's Connection Lifecycle client; no TAS client (revision 3) | customer-java | `client/csplifecycle/CspConnectionLifecycleClient.java:17-46` (three calls); `client/task/TaskClient.java:24-30` (legacy task service, not TAS) |
| §3.3, §14.2 PayG post-expiry scheduling (revision 3) | customer-java | `service/impl/InternetPlanProcessor.java:661-696` (PayG only; R0/R11/R15/R16/R19 scheduled at activation); `service/impl/EventSchedulerService.java:117-158` (event set; invalidate new-user events); `controller/EventSchedulerController.java:41-48`; `util/WorkflowHelpers.java:233-252` (R16/R19 vars RefundAmount, LateFee, PickupCharge) |
| §3.4, §11.5 exit read and gates (revision 3) | csp-gateway-service, csp-exit-service, csp-asset-custody-service | see Appendix A.2, ISS-NBREC-194 |
| §3.5, §15 zone on `CL_DEACTIVATION_INITIATED` (revision 3) | csp-connection-lifecycle-service, csp-asset-custody-service | CL `domain/event/outbound/ClDeactivationInitiated.java:8-23` (zoneId); `application/impl/InboundEventProcessingServiceImpl.java:471-476, 732-737, 784-789, 863-868, 1055-1059, 1205-1210, 1249-1254` (every emit uses connection.getZoneId()); `ACS/domain/event/inbound/ClDeactivationInitiated.java:5-17`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:44-112` (zone not persisted); `ACS/infrastructure/persistence/NetboxCustodyEntity.java` (no zone field); `ACS/application/impl/BlockedPickupCorrectionServiceImpl.java` (no zone reference) |
| §4.1 sweep audit reason (revision 3) | csp-asset-custody-service | `ACS/application/impl/CustodyStateServiceImpl.java:1940-1953` (audit reason P_RECOVERY_MAX_WINDOW_ELAPSED, triggered by system); `ACS/infrastructure/persistence/CustodyAuditLogEntity.java:49-54` (reason column) |
| §4.2 deadline anchor (revision 3) | csp-asset-custody-service, csp-tas-service | `ACS/application/impl/InboundEventProcessingServiceImpl.java:71` (recovery_pending_since = event timestamp), `107-111` (DEVICE_ENTERED_CUSTOMER_RECOVERY with clockService.now()); `ACS/domain/event/outbound/DeviceEnteredCustomerRecovery.java:19-28` (enteredAt); `NB/domain/event/inbound/DeviceEnteredCustomerRecovery.java:20-27` (entered_at aliased to recoveryPendingSince); `NB/application/impl/InboundEventProcessingServiceImpl.java:118, 135` (deadline from it); `ACS/infrastructure/persistence/NetboxCustodyRepository.java:300-305` (sweep on custody recoveryPendingSince) |
| §4.2, §5.1 attention marks and order (revision 3) | csp-tas-service, wiom-csp-app | `NB/infrastructure/persistence/ExecutionCandidateEntity.java:30-36, 150-156, 240-245` (unseen = latest − acked, not stored); `NB/application/impl/InboundEventProcessingServiceImpl.java:138-146` (created at version 1, acked 0); `NB/application/impl/AttentionAckServiceImpl.java:35-75` (per-task ack; batch ack); `NB/api/AttentionAckController.java:28-46`; `aggregation/service/AggregationEngine.java:38-72` (V2_SORT recency; member order latest_attention_at DESC, tie by id), `307-333` (unseen SUM, max latestAt); app `feature/home/.../ui/feed/BatchBlockCard.kt:55-58, 212-228`; `ui/feed/TaskCard.kt:64-76, 205-210`; `viewmodel/HomeViewModel.kt:5674-5690` (NETBOX_PICKUP must not group-ack) |
| §5.1, §14.1 push pages, payload and time (revision 3) | csp-notification-service, csp-tas-service, wiom-csp-app | see Appendix A.2, ISS-NBREC-192 and ISS-NBREC-193; `NOTIF/translate/EventTranslator.java:151-166` (payload fields), `174-178` (restore sends deadline_at) |
| §5.2, §8 alternate numbers and address edits (revision 3) | wiom-hub, customer-java, csp-gateway-service, ivr-service | wiom-hub `src/api/customer.ts:401-433`; `src/containers/user-search/customer/customer-detail/CustomerInfo.tsx:35, 906-911, 1599`; customer-java `controller/CustomerController.java:116-155`; `service/impl/CustomerServiceV2.java:1178-1215` (UpdateAdditionalNumbers; cap), `1326-1341` (UpdateCustomerAddress, customer-java record only); `config/CustomerConfigurationProperties.java:130` (maxAlternateNumbers = 1); `GW/ivrcalling/adapter/HttpBookingLookupAdapter.java:31-47`; ivr-service `userconnection/application/service/impl/CallServiceImpl.java:113-142`; no edit in CustomerApp-KOTLIN (grep) |
| §5.4, §13.1 scan log fields and no-match reasons (revision 3) | csp-tas-service, wiom-csp-app | `NB/domain/model/NoMatchReason.java:3-16` (LIST_MISMATCH swap-only, never on NBREC); `NB/application/impl/ScanAttemptLogServiceImpl.java:33-80` (expected id, id read, barcode text, OCR text); app `feature/pickup/.../scanner/DeviceIdAnalyzer.kt:70-90` (only an expected-id match accepted; others kept as raw text); `feature/home/.../drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:186-197` (ID_NOT_FOUND, deviceIdRead null) |
| §5.6, §13.2 custody scan outcomes and success sheet (revision 3) | wiom-csp-app, csp-asset-custody-service, csp-gateway-service | app `feature/netbox/.../ui/custody/CustodyDeviceIdExtractor.kt:1-10` (no expected id), `CustodyViewModel.kt:125-135`; `ACS/application/impl/CustodyStateServiceImpl.java:1240-1270` (resolve; ownership before state), `1706-1739` (outcome by state), `1380-1383` (SIMPLE, no bonus); `ACS/domain/model/CustodyOutcome.java`; `GW/netbox/service/NetboxCustodyFacadeService.java:85-104` (CLOSE_PICKUP, bonus preview null) |
| §5.6 Netbox detail reward line (revision 3) | csp-gateway-service, wiom-csp-app | see Appendix A.2, ISS-NBREC-199 |
| §7 step 4 `GetCustomerStatus` detached test (revision 3) | customer-java | `service/impl/CustomerServiceV2.java:1040-1045` (detached check), `1091-1106` (remote NAS lookup; error → attached); `client/remote/RemoteClient.java:33-40`; `src/main/resources/application-prod.yml:27-28` (remote base-url remote.i2e1.in) |
| §9 complaints carry no payout (revision 3) | csp-compensation-service | `src/main/resources/application.yml:110-150` (subscriptions: no complaint or restore event) |
| §9.1 unknown method; confirmed-at; earnings vs wallet (revision 3) | csp-compensation-service, csp-payment-settlement-service, csp-gateway-service, csp-asset-custody-service | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1020-1037` (unknown method → processed, no payout), `1082-1092` (issuedAt = Instant.now()); `COMP/domain/model/RecoveryMethod.java:19-21`; `PS/application/impl/InboundEventProcessingServiceImpl.java:775-782, 843` (recovery_confirmed_at from issuedAt); `ACS/domain/event/outbound/DeviceRecoveryConfirmed.java:14-25` (confirmedAt); `COMP/infrastructure/persistence/EntitlementLedgerEntryRepository.java:90-110, 207-215` (pickup totals and rate breakdown by month); `COMP/api/CompensationQueryController.java:60-76`; `GW/assurance/service/AssuranceStripFacadeService.java:1008-1016, 1178-1184`; `PS/application/impl/WalletServiceImpl.java:813-850` (LIABILITY_AUTO_ADJUST with the same reference id) |
| §11.2 TAS replay rule (revision 3) | csp-tas-service | `NB/application/impl/InboundEventProcessingServiceImpl.java:68-103`; `NB/infrastructure/persistence/ExecutionCandidateRepository.java:84-90` (active excludes COMPLETED, CANCELLED, FAILED) |
| §11.6, §14.1 install scheduler, internal tasks and notification precedents (revision 3) | csp-tas-service, csp-gateway-service, csp-notification-service | TAS `install/api/InternalTaskController.java:20-41, 100-111`; `install/infrastructure/config/BatchAuthenticationFilter.java:16-85` (bearer check; three open paths incl. install-day-reminders); `install/application/impl/InstallDayReminderServiceImpl.java:95-152`; `src/main/resources/application.yml:167` (producer ES_INSTALL_DAY_REMINDER_SUMMARY), `376-388`, `444-455` (INSTALL_SCHEDULER_ENABLED, install only; the `450-452` comment that AWS_SCHEDULER_ENABLED "also gates restore + netbox_recovery" is stale), `517` (RESTORE_SCHEDULER_ENABLED default true); `install/infrastructure/config/SchedulerProperties.java:52-62` (restoreEnabled "independent of the shared enabled flag", own keys and target); `restore/infrastructure/scheduling/EventBridgeThresholdScheduler.java:61, 91` (only restoreEnabled checked); csp-asset-custody-service `src/main/resources/application.yml:273-279` (generic app-callback dispatcher, reusable via callback_path), `application-prod.yml:16-19`; gateway `src/main/resources/application.yml:80-85, 128-133` (tas-internal-task-install-day-reminders; InternalTaskAuthFilter); notification `src/main/resources/application.yml:60-66, 207, 223`; `NOTIF/slawarning/RestoreSlaWarningController.java:28-51` |
| §12, ISS-172 rate-card-version (revision 3) | csp-compensation-service | `src/main/resources/application.yml:182` (${RATE_CARD_VERSION}); `application-local.yml:47`; `db/migration/V5__create_entitlement_ledger_entries_table.sql:18` (a column only; no versions table); `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1074` |
| §13.5 inventory WRITTEN_OFF (revision 3) | inventory-service | `domain/enums/InventoryStatus.java:21`; `infra/rabbitmq/InventoryStateChangeEvent.java:5-16` (only LOST from DeviceLost); no other WRITTEN_OFF reference in `src/main` |
| §14.1 no push on liability reversal (revision 3) | csp-notification-service, csp-asset-custody-service | notification `src/main/resources/application.yml:80-182` (subscriptions; DEVICE_CUSTODY_RECONFIRMED at 169), `184-255` (role map; no CUSTODY_LOSS_LIABILITY_REVERSAL_REQUESTED); no LIABILITY_REVERSAL reference in `src/main`; `ACS/application/impl/CustodyStateServiceImpl.java:2514`, `ACS/application/impl/InboundEventProcessingServiceImpl.java:899` (producers) |
| §15, §16.3 registry HTTP delivery (revision 3) | csp-routing-registry-service, customer-java | `csp-routing-registry-service/src/main/java/com/wiom/registryservice/service/RegistryService.java:70-80` (subscription = service, event type, url, method), `98-105` (routes resolve to url and method); customer-java `controller/RouterPickupController.java:25-80` (event_id, causation_id, csp_id, customer_id, recovery_method) |
| §16.6 Netbox swap (revision 3) | csp-asset-custody-service, inventory-service, customer-java, wiom-hub, csp-support-resolution-service | see Appendix A.2, ISS-NBREC-195 and ISS-NBREC-196; ACS `db/migration/V19__create_device_swap_table.sql`, `V21__add_connection_id_to_device_swap.sql`; `ACS/infrastructure/persistence/DeviceSwapRepository.java:18-50` (lookups by device and complaint; none by connection); `ACS/application/impl/DeviceSwapSagaServiceImpl.java:96-129` (G1–G5 guards; swap record), `261-307` (eligibility), `349-395` (commit flip); `ACS/domain/service/DeviceSwapGuards.java:29-60`; SwapState and SwapCommitReason enums |
| §16.7 service complaints (revision 3) | tickets-service-net, csp-support-resolution-service, csp-gateway-service, customer-java | tickets-service-net `i2e1-tickets/Tickets/Utilities/Utils.cs:372-388` (partner-assigned SERVICE, CASH_COLLECTION, ROUTER_PICKUP, OTHERS, SHIFTING_TICKET → CREATE_TASK + NotifyComplaint), `543-600` (IsEligibleForSrs; payload ticket_id, customer_id, problem). SRS = `csp-support-resolution-service/src/main/java/io/wiom/csp/support_resolution/`: `SRS/application/impl/ComplaintServiceImpl.java:60-135` (terminal set; problem-type maps; SERVICE_ISSUE → CSP, RESTORE), `150-195` (minimal Kapture path via CL latest), `325-362` (CAEO hard-coded), `560-575` (list by connection and status); `SRS/application/KaptureProblemMapper.java:38-90` (title map; registry; shadow-mode fallback to other); `src/main/resources/application-prod.yml:56-58` (shadow mode true); `SRS/infrastructure/client/ConnectionLifecycleClient.java:105-123`; `SRS/api/ComplaintController.java:40-56`; `src/main/resources/db/migration/V1__create_complaints_table.sql` (connection_id, status, intake_timestamp, resolved_at, csp_id; index connection_id, status), `V11__add_ticket_id_to_complaints.sql`, `V16__add_telemetry_verdict_to_verification_logs.sql`; `SRS/domain/model/ComplaintStatus.java`, `UnresolvableReason.java`, `SecondarySubtype.java`; `SRS/application/impl/ResolutionFinalizer.java:34-105` (SYSTEM_VERIFIED; CLOSED deferred to the terminal gate); `SRS/infrastructure/messaging/TerminalStateGate.java:20-50` (RESOLVED → CLOSED or UNRESOLVABLE); `SRS/application/impl/InboundEventProcessingServiceImpl.java:78-90` (direct-resolve subtypes), `115-160` (CL_CONNECTION_DEACTIVATED → UNRESOLVABLE CONNECTION_INACTIVE), `314-392` (restore completed → SYSTEM_VERIFIED), `708-735` (direct resolve → SYSTEM_VERIFIED), `790-815` (direct unresolved, any reason); `SRS/application/impl/KaptureClosureSyncServiceImpl.java:34-60, 156-166` (closure sync → SYSTEM_VERIFIED); `SRS/application/impl/VerificationServiceImpl.java:197-215` (TIMEOUT_AUTO_RESOLVED); `SRS/application/impl/EscalationServiceImpl.java:245-345` (handoff, platform takeover; MAX_ESCALATION_REACHED for SHIFTING only); gateway `GW/netbox/client/SrsSwapClient.java` (only SRS client); customer-java `service/impl/TicketService.java:85-185` (processTicketBenefits; plan extension commented out; SERVICE tickets by account and plan cycle), `service/handler/CustomerFunctions.java:975-982`, `client/ticket/TicketServiceClient.java:36-41` |
| §18 working-hours pattern (revision 3) | csp-tas-service, csp-gateway-service | TAS `install/infrastructure/client/WorkingHoursClient.java` (class javadoc: global window, holiday calendar TODO, wall-clock fallback); `recharge/application/impl/InboundEventProcessingServiceImpl.java:163`; gateway `workinghours/dto/DueTimeResponse.java`, `config/WorkingHoursProperties.java` |

### A.2 Issue evidence

Evidence each issue was confirmed against, as recorded by the confirming checker. Paths use the abbreviations above where the checker did; other paths are relative to the named repository.

| Issue | Evidence |
|---|---|
| ISS-NBREC-01 | csp-tas-service `src/main/resources/application-prod.yml:34-40` (AWS_SCHEDULER_ENABLED: false), `application-qa.yml:27` (true), `application.yml:509-510` (default false); `install/infrastructure/config/SchedulerProperties.java:17,23`; `install/infrastructure/scheduling/EventBridgeTaskScheduler.java:50-54, 98-102` (disabled: log and return); `NB/infrastructure/scheduling/EventBridgeThresholdTimerScheduler.java:38-57`; `NB/application/impl/InboundEventProcessingServiceImpl.java:168-169`; `CandidateCommandServiceImpl.java:144`. csp-asset-custody-service `src/main/resources/application.yml:271-272` (default true), `application-prod.yml:15` (false), `:19` (CALLBACK_SCHEDULER_ENABLED true), `:58` (customer-non-recovery-sd-deduction-paise 20000), `application-qa.yml:82-87`; `ACS/infrastructure/config/SchedulerProperties.java:5`; `ACS/infrastructure/config/EventBridgeTaskScheduler.java:24-28, 55-58`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:87-94`; `BlockedPickupCorrectionServiceImpl.java:138-142`; `ACS/api/BatchTriggerController.java:28, 99-115, 117-121`; `CustodyStateServiceImpl.java:1930-1969` (global sweep); `NetboxCustodyRepository.java:303-304`; `COMP/.../CompensationEventProcessingServiceImpl.java:1161-1164`; `CompensationParameters.java:152`. `RECOVERY_MAX_WINDOW_SECONDS` has no prod yml value (`application.yml:216`; 30 days only in `application-local.yml:48`). |
| ISS-NBREC-02 | `NB/application/impl/VerificationCallbackServiceImpl.java:107-113` (override requires PENDING), `:130-166` (APPROVED advisory, no state change, timer cancelled); `CandidateCommandServiceImpl.java:64-66`, `:91-92`, `:157-159`, `:189-221`; `CandidateGuards.java:51-58`; `CandidateStateMachine.java:73, 82, 84-92`; gateway `GW/home/service/NbrecStateSynthesizer.java:59`; Asset Custody consumes only ES_NBREC_CANDIDATE_CANCELLED and ES_NBREC_DEVICE_RECOVERY_CONFIRMED; `ACS/.../CustodyStateServiceImpl.java:1310-1312, 445-452, 1930-1966`; `NB/.../InboundEventProcessingServiceImpl.java:316`; wiom-csp-app `feature/home/.../drilldowns/pickup/PickupDrilldownContent.kt:92-94, 276`; `ui/TaskDrilldownScreen.kt:449-450, 456-458, 647-662`; `app/.../navigation/AppNavGraph.kt:446-447`; `viewmodel/HomeViewModel.kt:3219-3228`; `app/src/main/assets/netbox_recovery_labels_hi_en.json:526-533` |
| ISS-NBREC-03 | `NB/application/impl/VerificationCallbackServiceImpl.java:206-212, 217-227, 255-258, 111-113`; `CandidateStateMachine.java:82, 85-87, 99`; `CandidateCommandServiceImpl.java:157-159`; csp-tas-service `application.yml:85-88, 463`; only grep hits for ES_NBREC_VERIFICATION_REJECTED are in csp-tas-service; wiom-csp-app `HomeViewModel.kt:3213-3217` (exhausted return before OCR branch at 3242-3247); `PickupDrilldownContent.kt:99-102, 124, 276, 428-434`; `TaskDrilldownScreen.kt:449-450, 456-458`; `core/model/.../NbrecReasonCodes.kt:36-42`; `netbox_recovery_labels_hi_en.json:34-41, 78-81`; `ACS/.../CustodyStateServiceImpl.java:1311` |
| ISS-NBREC-04 | `NB/application/impl/ThresholdTimerServiceImpl.java:77-87`; `VerificationCallbackServiceImpl.java:53, 58-59, 94, 183-202, 206-212, 229-233`; `CandidateCommandServiceImpl.java:110, 144`; `NB/api/CandidateQueryController.java:52-59`; `GW/home/service/HomeFacadeService.java:398-400`; wiom-csp-app `PickupDrilldownContent.kt:542-545`; `viewmodel/NbrecPhotoViewModel.kt:94-101`; `netbox_recovery_labels_hi_en.json:138-141`; firing gate csp-tas-service `application-prod.yml:40` and `install/infrastructure/scheduling/EventBridgeTaskScheduler.java:50-54` |
| ISS-NBREC-05 | wiom-csp-app `feature/home/.../drilldowns/netbox_recovery/ReportUnableSheet.kt:95-99, 140-156, 236-250`; `TaskDrilldownScreen.kt:1404-1410`; `netbox_recovery_labels_hi_en.json:190-193, 218-221`; `NB/application/impl/CandidateCommandServiceImpl.java:150-185`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:780-850`; `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1134-1136, 1161-1164`; `CompensationParameters.java:152` |
| ISS-NBREC-06 | `ACS/application/impl/InboundEventProcessingServiceImpl.java:465-483, 487-521, 372-456, 877-905`; `ACS/domain/service/NetboxCustodyGuards.java:134-138`; `CustodyStateServiceImpl.java:1930-1966`; `NetboxCustodyRepository.java:303-304`; `NB/domain/service/CandidateStateMachine.java:91`; `NB/application/impl/InboundEventProcessingServiceImpl.java:357-377`; `COMP/.../CompensationEventProcessingServiceImpl.java:1161-1164` |
| ISS-NBREC-07 | CL `api/InternalTaskController.java:65-87`; `infrastructure/scheduling/ConnectionTimeoutScheduler.java:116-137`; `application/impl/InboundEventProcessingServiceImpl.java:749-795, 878-920, 1268-1356, 1417-1460, 1495-1545`; `domain/service/ConnectionGuards.java:29-30, 154-158, 160-168`; `ConnectionStateMachine.java`; `ConnectionRescueServiceImpl.java:33-90`; csp-customer-access-service `application/impl/InboundEventProcessingServiceImpl.java:440-448, 478-490`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:617-636, 910-985`; `NetboxCustodyRepository.java:95-98`; `CustodyStateServiceImpl.java:368-369, 439-444`; customer-java `service/impl/RouterPickupService.java:157-176` |
| ISS-NBREC-08 | customer-java `service/impl/RouterPickupService.java:107-145, 154, 157-180`; `client/csplifecycle/CspConnectionLifecycleClient.java:12-19`; CL `InboundEventProcessingServiceImpl.java:749-795, 1673-1688`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:46-113` (50-55, 59-60, 62-66, 106-112); `NB/application/impl/InboundEventProcessingServiceImpl.java:71` |
| ISS-NBREC-09 | `GW/netbox/service/NetboxFacadeService.java:1619-1628`; `ACS/api/CustodyStateController.java:76-84`; `CustodyStateServiceImpl.java:1016-1072` (1031-1034 literal DEPLOYED/IDLE; 1072 response), `327-451` (446-452), `2490-2515`; `NetboxCustodyStateMachine.java:51-116`; `NetboxCustodyRepository.java:303-304`; `ACS/.../InboundEventProcessingServiceImpl.java:910-930`; `NB/.../InboundEventProcessingServiceImpl.java:176-196`; `PS/application/impl/InboundEventProcessingServiceImpl.java:170-196, 1081-1095` |
| ISS-NBREC-10 | `GW/netbox/service/NetboxFacadeService.java:1480-1495`; `GW/netbox/client/AcsClient.java:56-64`; `ACS/.../CustodyStateServiceImpl.java:84-121, 231-273`; `NetboxCustodyStateMachine.java:64-68`; `NetboxCustodyRepository.java:303-304`; `COMP/.../CompensationEventProcessingServiceImpl.java:1133-1220`; `PS/application/ReconciliationService.java:11-12`; `NB/.../InboundEventProcessingServiceImpl.java:176-196`; `NB/domain/event/inbound/CustodyStateChanged.java:44-50` |
| ISS-NBREC-11 | `ACS/application/impl/BlockedPickupCorrectionServiceImpl.java:56-148` (76-77, 87, 94, 133-136, 138-142); `ACS/.../InboundEventProcessingServiceImpl.java:87-93, 440-460`; `CustodyStateServiceImpl.java:1930-1968, 2509-2515`; `ACS/api/BatchTriggerController.java:99-110`; `NetboxCustodyRepository.java:303-304`; `COMP/.../CompensationEventProcessingServiceImpl.java:1133-1148, 1161-1165`; `PS/.../InboundEventProcessingServiceImpl.java:170-196, 920-947, 1081-1095` Revision 2: see A.1 §10 Netbox Risk Exposure (`PS/.../InboundEventProcessingServiceImpl.java:897-910` overwrite; `ProvisioningEngineImpl.java:171`, `DepositSummaryServiceImpl.java:24` live count). |
| ISS-NBREC-12 | `ACS/.../CustodyStateServiceImpl.java:312-484`; `NetboxCustodyStateMachine.java:148-154`; `ACS/.../InboundEventProcessingServiceImpl.java:449-457`; `PS/.../InboundEventProcessingServiceImpl.java:170-196, 1081-1095`; inventory-service `application/services/impl/PyropsServiceImpl.java:100-113` |
| ISS-NBREC-13 | `ACS/application/impl/CustodyStateServiceImpl.java:361, 372-373, 447-452, 461, 501-506`; `ACS/domain/model/LiabilityDisposition` (25-31); `COMP/domain/model/RecoveryMethod.java:17-21`; `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1032, 1040-1049, 1052, 1059-1060`; `COMP/infrastructure/config/CompensationParameters.java:69`; csp-compensation-service `application.yml:172`; `NB/application/impl/InboundEventProcessingServiceImpl.java:203-217`; csp-tas-service `db/migration/V077__add_returned_to_warehouse_recovery_method.sql:5`. SPEC-ONLY: `csp-os-yaml/os/Compensation_OS_v2_5_1_LOCKED.md:105,150` Revision 1: `ACS/application/impl/CustodyStateServiceImpl.java:476-496` (unknown or null return type → CSP). |
| ISS-NBREC-14 | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1160-1165, 1173-1179, 1186-1195`; `COMP/domain/service/CustodyLossPricingCalculator.java:46-48, 65-68, 81-83, 86-89, 106-109`; csp-compensation-service `application.yml:198-205`, `application-local.yml:39-42`; `ACS/infrastructure/persistence/NetboxCustodyEntity.java:202-207`; `ACS/.../CustodyStateServiceImpl.java:1447-1449` |
| ISS-NBREC-15 | `ACS/application/impl/CustodyStateServiceImpl.java:1586, 1621-1631`; `PS/application/impl/InboundEventProcessingServiceImpl.java:1118-1120, 1126-1130, 1131-1134, 1270-1273, 1302-1330`; `PS/application/impl/WalletServiceImpl.java:809-810, 832-833, 918-942`; `ReconciliationServiceImpl.java:479, 500, 605`; `NOTIF/inbound/InboundEventProcessingService.java:733-740`; `NOTIF/translate/EventTranslator.java:668-672` |
| ISS-NBREC-16 | `PS/application/impl/InboundEventProcessingServiceImpl.java:1105-1114, 1118-1120, 1126-1134, 1151, 1183, 1341-1356, 1062`; `PS/application/impl/LiabilityServiceImpl.java:112-117`; `PS/infrastructure/persistence/RecoverableDueRepository.java:86-100, 131`; `PS/application/impl/DepositServiceImpl.java:505-512`; `ACS/infrastructure/client/LiabilityProvisioningClient.java:108-112` |
| ISS-NBREC-17 | `PS/application/impl/ReconciliationServiceImpl.java:288-290, 407-418, 419-422, 428-430, 475-500, 605`; `PS/.../InboundEventProcessingServiceImpl.java:1105-1114, 1118-1120, 1124-1146`; `RecoverableDueRepository.java:96-100` |
| ISS-NBREC-18 | `GW/home/controller/NbrecController.java:32-33, 52-105, 183-188`; `GW/infra/filter/AuthGatewayFilter.java:22-61`; csp-gateway-service `application.yml:318-322`; `GW/infra/security/UserAuthContextWebFilter.java`; `NB/api/CandidateCommandController.java:25, 31-89`; `NB/domain/service/CandidateGuards.java:37-45, 108-115`; `NB/application/impl/CandidateCommandServiceImpl.java:60-62, 150-159, 189-217`; `NB/domain/service/CandidateStateMachine.java:84-88`; `shared-libs/csp-auth-service/.../PermissionAspect.java:25-53, 62-77`; `ACS/.../InboundEventProcessingServiceImpl.java:780-845, 911-985`; `COMP/.../CompensationEventProcessingServiceImpl.java:1160-1165`; `CompensationParameters.java:152` |
| ISS-NBREC-19 | `shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:36, 43-64, 66, 75-91`; `shared-libs/csp-auth-service/pom.xml:12-13`; `csp-tas-service/pom.xml:128`; `csp-asset-custody-service/pom.xml:146-148`; csp-tas-service `install/infrastructure/config/SecurityConfig.java:18-23`; `ACS/infrastructure/config/SecurityConfig.java:15-19`; csp-tas-service `install/infrastructure/config/InboundEventFilter.java:28-44`; `NB/api/CandidateCommandController.java:32, 40, 56, 66, 77`; `ACS/api/InboundEventController.java:19-174`; correction: `GW/infra/security/UserAuthContextWebFilter.java:46-47`, gateway `JwtService.java:103-107` |
| ISS-NBREC-20 | `ACS/api/InboundEventController.java:146-157, 160-168`; `ACS/api/dto/InternalRecoveryRequest.java:6-12`; `RecoveryConfirmRequest.java:6-12`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:909-928, 930-931, 968-984`; `ACS/domain/model/RecoveryMethod.java:6-24`; `ACS/api/GlobalExceptionHandler.java:25-106`; `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1008, 1031-1077` |
| ISS-NBREC-21 | `GW/netbox/controller/NetboxController.java:276-283`; `GW/netbox/service/NetboxFacadeService.java:1619-1628, 1264-1268, 1485`; `GW/netbox/client/AcsClient.java:202-211`; `ACS/api/CustodyStateController.java:76-84`; `ACS/application/impl/CustodyStateServiceImpl.java:1016-1073, 2163-2167, 84-121, 1593-1632`; `ACS/domain/service/NetboxCustodyStateMachine.java:52-57, 65-69, 72-79, 90-96, 113-116` |
| ISS-NBREC-22 | `GW/ivrcalling/controller/IvrCallingController.java:69-85, 87-95`; `GW/ivrcalling/dto/request/CallInitiateRequest.java:6-8`; `GW/config/SecurityConfig.java:25`; `GW/infra/security/UserAuthContextWebFilter.java:46-67`; wiom-csp-app `feature/home/.../viewmodel/HomeViewModel.kt:1158-1177`; `core/network/.../service/IvrApiService.kt:43`; `core/data/.../ivr/IvrService.kt:168-171`. ivr-service `PinRegistryController.java:130-140` handles PIN assignment only. Revision 1: see ISS-NBREC-175 (masked endpoint fallbacks). |
| ISS-NBREC-23 | payments-service `domain/model/PayoutPolicy.java:24`; `application/usecase/PayoutValidationService.java:62-81`; `PayoutService.java:68, 89-92`; `adapter/rest/advice/GlobalExceptionHandler.java:152-158`; `CPS/service/impl/SecurityDepositServiceImpl.java:184, 387-394`; `CPS/client/PaymentClient.java:27-44` |
| ISS-NBREC-24 | `CPS/service/impl/SecurityDepositServiceImpl.java:28, 333-335, 380-382, 396-398, 426-433, 436-438, 465-469, 471-504, 507-513`; `CPS/repository/SecurityDepositOrderRepository.java:13`; `CPS/controller/SecurityDepositController.java:38, 82`; `CPS/client/PaymentClient.java:41-43`; payments-service `application/usecase/PayoutService.java:71-77` |
| ISS-NBREC-25 | `CPS/service/impl/SecurityDepositServiceImpl.java:339-341, 381-382, 398, 409-416, 426-432, 452-460, 889-897`; `CPS/client/PaymentClient.java:41-43`; payments-service `application/support/TransactionIdGenerator.java:76-95`; `application/usecase/PayoutService.java:84-87, 93-124, 231`; `adapter/gateway/razorpay/RazorpayPayoutGateway.java:62-66`; `adapter/rest/controller/PayoutController.java:46-49`; `db/migration/V1__create_transactions_table.sql:7`; `application/usecase/ReconcilePayments.java:101`; customer-java `config/RabbitMQConsumerConfig.java:105-137`; `CPS/controller/SecurityDepositController.java:72-85` |
| ISS-NBREC-26 | customer-java `service/impl/InternetPlanProcessor.java:592-598`; `client/customerprofile/CustomerProfileServiceClient.java:30-31`; `CPS/controller/SecurityDepositController.java:147-156`; `CPS/service/impl/SecurityDepositServiceImpl.java:939-961, 442-460, 1450-1477` |
| ISS-NBREC-27 | customer-java `controller/RouterPickupController.java:25-60`; `service/impl/RouterPickupCompletionService.java:40-84`; no caller found for ProcessRouterPicked across readable repos; ES_NBREC_DEVICE_RECOVERY_CONFIRMED appears only under `csp-os-yaml/yaml-prd/`, `docs/`, `skills/` (SPEC-ONLY), not in services; legacy equivalent `service/impl/TicketService.java:286-346` via `service/handler/CustomerFunctions.java:778-791` Revision 1: `NB/application/impl/TasCandidatesServiceImpl.java:26` (SOURCE_SERVICE = "es-netbox-recovery-service"); csp-asset-custody-service `application.yml:149-151` (only subscription to ES_NBREC_DEVICE_RECOVERY_CONFIRMED); customer-java `controller/RouterPickupController.java:25-26` (no caller under any readable `src/`). |
| ISS-NBREC-28 | customer-java `service/impl/TicketService.java:290-294, 298-346`; `service/handler/CustomerFunctions.java:778-791`; tickets-service-net `Tickets/Services/TicketService.cs:1161-1176`; `CPS/service/impl/SecurityDepositServiceImpl.java:518-527`; 50-day rule `Tickets/StartUpClass/BootsStrapServices.cs:307-343`, `Tickets/Services/TicketService.cs:2230-2233` |
| ISS-NBREC-29 | tickets-service-net `Tickets/StartUpClass/BootsStrapServices.cs:346-358`; `Tickets/Services/TicketService.cs:2294-2305, 2212-2261, 2263-2285, 1161-1176`; `Constants/Constants.cs:295`; no producer of CLOSE_ALL_TICKETS in readable repos |
| ISS-NBREC-30 | customer-java `service/processor/CustomerEventR15Processor.java:77-89`; `CustomerEventR25Processor.java:84-99`; `service/impl/RouterPickupService.java:106-138, 58-72`; `controller/SecurityDepositController.java:108-116`; `CPS/service/impl/SecurityDepositServiceImpl.java:73-84, 112-138, 156-162, 165-167` Revision 1: `CPS/validation/ValidationUtils.java:38-40` (null selfDrop rejected); `CPS/controller/SecurityDepositController.java:34`; customer-java `service/impl/RouterPickupService.java:133, 137-142`. |
| ISS-NBREC-31 | `CPS/validation/ValidationUtils.java:31-37, 65-68`; `CPS/controller/SecurityDepositController.java:27-46, 56-67`; `CPS/exception/GlobalExceptionHandler.java:115-124`; customer-java `service/processor/CustomerEventR15Processor.java:77-89`; `service/impl/RouterPickupService.java:106-151, 154, 157-180`; `client/customerprofile/CustomerProfileServiceClient.java:24-28`; `service/impl/TicketService.java:298-344`; `RouterPickupCompletionService.java:77-81`; `CPS/service/impl/SecurityDepositServiceImpl.java:166-172, 334-341`; CustomerApp-KOTLIN `feature/renewal/.../viewmodel/RouterRecoveryUpiViewModel.kt:85-112`; `core/data/.../RenewalRepository.kt:228, 510-524`; `feature/renewal/.../ui/RouterRecoveryUpiScreen.kt:228-233`; `feature/renewal/.../strings/RenewalStrings.kt:957` |
| ISS-NBREC-32 | `CPS/service/impl/SecurityDepositServiceImpl.java:68-69, 72-76, 166-172, 175-181, 186-197, 223, 247, 334-341`; `CPS/client/CustomerSecurityDepositClient.java:36-50, 58-75`; `CPS/client/PartnerClient.java:26-38`; `CPS/repository/CustomerMetricRepository.java:12`; customer-java `controller/SecurityDepositController.java:38-95, 108-116`; `service/impl/RouterPickupService.java:58-72, 154-180`; `CPS/controller/SecurityDepositController.java:37-46` |
| ISS-NBREC-33 | wiom-hub `src/containers/customer-exit/RaiseExitRequest.tsx:168`; customer-java `service/impl/CustomerExitService.java:102-128, 131-170, 437-459`; `service/processor/CustomerArchivalProcessor.java:89-97, 109-165, 167-195`; `repository/shard/WgCustomerRepository.java:19-21`; `service/impl/CoreCustomerService.java:1701-1729`; `client/cspgateway/CspGatewayServiceClient.java:9-21`; csp-gateway-service `application.yml` (no route for /events/user-cancellation); CL `InboundEventProcessingServiceImpl.java:994-1009, 1016-1024, 1068, 1668-1671` |
| ISS-NBREC-34 | `ACS/application/impl/InboundEventProcessingServiceImpl.java:71, 87-94`; `ACS/api/BatchTriggerController.java:99-115`; `ACS/application/impl/CustodyStateServiceImpl.java:1928-1969`; `NetboxCustodyRepository.java:303-304`; `ACS/infrastructure/config/EventBridgeTaskScheduler.java:21-22, 24-52`; csp-asset-custody-service `application.yml:271-275`; csp-gateway-service `application.yml:100-103` |
| ISS-NBREC-35 | `NB/application/impl/ThresholdTimerServiceImpl.java:43-58, 60-75, 79-85, 107-124`; `NB/application/impl/InboundEventProcessingServiceImpl.java:176-211`. SPEC-ONLY: `csp-os-yaml/yaml-prd/EXECUTION_SERVICES/es-netbox-recovery-service-prd-v1.9.yaml:2402, 3281` |
| ISS-NBREC-36 | `NB/domain/service/CandidateGuards.java:110-114`; `NB/application/impl/CandidateCommandServiceImpl.java:226-249`; `NB/application/impl/InboundEventProcessingServiceImpl.java:116, 183-185, 332-355`; `NB/domain/event/inbound/CustodyStateChanged.java:44-45`; CL `InboundEventProcessingServiceImpl.java:800-826, 1120-1144`; Exit `ExitServiceImpl.java:773-775, 855-866`. SPEC-ONLY: `yaml-prd/EXECUTION_SERVICES/es-netbox-recovery-service-prd-v1.9.yaml:2430` |
| ISS-NBREC-37 | `ACS/domain/service/NetboxCustodyStateMachine.java:65-69, 176-180`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:288, 298-307, 326-359, 342-345, 356-357`; `ACS/domain/event/outbound/CustodyStateChanged.java:8-30`; csp-asset-custody-service `application.yml:135-137`; no producer under services/; `NB/domain/event/inbound/CustodyStateChanged.java:44-46`; `NB/application/impl/InboundEventProcessingServiceImpl.java:176-195`; Exit `ExitServiceImpl.java:548-567` |
| ISS-NBREC-38 | `NB/application/impl/CandidateCommandServiceImpl.java:189-222`; `VerificationCallbackServiceImpl.java:105-125`; `NB/domain/service/CandidateStateMachine.java:81, 85-87`; `NB/infrastructure/messaging/SpringNbrecEventPublisher.java`, `NbrecEventSender.java:25-37`; `NB/application/impl/InboundEventProcessingServiceImpl.java:176-195`; `NB/domain/event/inbound/CustodyStateChanged.java:48-49`; csp-asset-custody-service `application.yml:149-150`; `ACS/api/InboundEventController.java:146-157`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:911-928`; `NetboxCustodyRepository.java:43-44`; `CustodyStateServiceImpl.java:231-248` |
| ISS-NBREC-39 | `NB/api/dto/ReportUnableRequest.java:15-18`; `NB/api/dto/ReportUnableReasonCode.java`; `NB/api/CandidateCommandController.java:55-62`; `NB/application/impl/CandidateCommandServiceImpl.java:165, 168, 172-173, 175-181`; wiom-csp-app `ReportUnableSheet.kt:275`; Technician-App `feature/home/.../netbox/NetboxDrilldownScreen.kt:284` |
| ISS-NBREC-40 | `ACS/application/impl/InboundEventProcessingServiceImpl.java:288-295, 346-352`; `ACS/application/impl/CustodyStateServiceImpl.java:291-292, 984-985, 1052-1053, 1135-1138, 2015-2018, 2079, 2363-2367`; `BlockedPickupCorrectionServiceImpl.java:90-91`; `ACS/domain/service/NetboxCustodyGuards.java:156-160` |
| ISS-NBREC-41 | wiom-csp-app `feature/home/.../drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:175-185, 317-319, 429, 649-688`; `viewmodel/NbrecOcrViewModel.kt:54-84`; `NB/.../CandidateCommandServiceImpl.java:208, 215-218` Revision 2: see A.1 §5.4 scan log (`ScanAttemptLogServiceImpl.java:21-34`) and ISS-NBREC-186. |
| ISS-NBREC-42 | wiom-csp-app `feature/pickup/.../scanner/RouterTextVerifier.kt:17-45, 47, 53-80`; `DeviceIdAnalyzer.kt:48, 70-85, 102-120, 136-150`; `gradle/libs.versions.toml:99`; `feature/home/.../netbox_recovery/NbrecOcrScanScreen.kt:156, 402-409` |
| ISS-NBREC-43 | csp-tas-service `application.yml:480-483` (no profile override); `NB/infrastructure/adapter/HttpVerificationProviderAdapter.java:26-27, 36-53`; `CandidateCommandServiceImpl.java:139-144`; `VerificationCallbackServiceImpl.java:47-53, 128-141, 201-202, 205-211, 222`; `ThresholdTimerServiceImpl.java:79-86`; `db/migration/V089__nbrec_add_rejection_reason_source_to_verification_records.sql:8-15`; `NbrecParameters.java:31-32` |
| ISS-NBREC-44 | wiom-csp-app `feature/pickup/.../PickupState.kt:34, 40`; `PickupFlow.kt:110-129, 142, 180-190, 219-231, 243-254, 299-324`; `PickupFlowViewModel.kt:64-70, 86-91, 160-164`; `core/network/.../PickupApiService.kt:40-53, 79-82`; `core/data/.../RealPickupRepository.kt:153-178`; csp-tas-service `NB/api/dto/ReportUnableRequest.java:15-18`; `app/.../navigation/AppNavGraph.kt:1101-1145`; `app/.../MainActivity.kt:800-801`; `feature/home/.../HomeScreen.kt:1050-1051`; `feature/netbox/.../DeviceDetailScreen.kt:592-608`; `feature/netbox/.../NetBoxViewModel.kt:1748-1754`; `core/data/.../RealNetBoxRepository.kt:432-442`; `feature/home/.../HomeViewModel.kt:3257-3262` |
| ISS-NBREC-45 | `NB/application/impl/InboundEventProcessingServiceImpl.java:188-190, 203-226, 240-291`; `CandidateCommandServiceImpl.java:189, 215`; csp-tas-service `application.yml:59-66, 95`; `install/infrastructure/messaging/HttpRoutingPublisher.java:52-63`; `RoutingOutboxHandler.java:35-40`; `NB/domain/event/DomainEvent.java:12`; csp-asset-custody-service `application.yml:149-151`; `ACS/api/InboundEventController.java:145-157`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:920-929`; `NetboxCustodyRepository.java:43-44`; `ACS/api/GlobalExceptionHandler.java:52-63`; `CustodyStateServiceImpl.java:445-451, 1334-1375` |
| ISS-NBREC-46 | customer-java `service/impl/InternetPlanProcessor.java:865-875`; `service/processor/CustomerEventR15Processor.java:76-88`; `CustomerEventR25Processor.java:84-99`; `CustomerEventR20Processor.java:120`; `CustomerEventR23Processor.java:119`; CL `infrastructure/scheduling/ConnectionTimeoutScheduler.java:96-114`; `api/InternalTaskController.java:44-62`; `application/impl/InboundEventProcessingServiceImpl.java:806-821`; `domain/event/inbound/SystemDeactivation.java`; csp-exit-service `application.yml:150`; `ExitServiceImpl.java:754-766, 771-783`; `domain/event/outbound/SystemDeactivation.java`. SPEC-ONLY: `os/Connection_Lifecycle_OS_v1_7_1_LOCKED.md:324, 442, 458, 598` |
| ISS-NBREC-47 | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1039-1049`; `COMP/infrastructure/config/CompensationParameters.java:153-155`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:943, 981-984, 87-91`; `ACS/api/InboundEventController.java:146-167`; `CustodyStateServiceImpl.java:367, 445-451, 1338, 1372-1375`; `ACS/domain/event/outbound/DeviceRecoveryConfirmed.java`; csp-asset-custody-service `application.yml:216` |
| ISS-NBREC-48 | `ACS/application/impl/CustodyStateServiceImpl.java:668-676, 680-713`; `ACS/infrastructure/config/AssetCustodyParameters.java:34-39, 128-133`; `ACS/api/dto/CarryFeeSummaryResponse.java:9`; `CancelReturnPreviewResponse.java:6-8`; csp-asset-custody-service `application.yml:172, 204-205`; `ACS/domain/event/outbound/AssetLiabilitySettled.java`; `ACS/.../InboundEventProcessingServiceImpl.java:872-875`; `PS/application/impl/InboundEventProcessingServiceImpl.java:186-190, 229-256, 1077-1078`; `PS/application/impl/DepositServiceImpl.java:229-275`; `COMP/.../CompensationEventProcessingServiceImpl.java:1135-1136`. SPEC-ONLY: `yaml-prd/asset-custody-prd-v1.3.yaml:586, 2139` |
| ISS-NBREC-49 | `ACS/application/impl/BlockedPickupCorrectionServiceImpl.java:76-77, 84, 112-122, 124-129, 133-136, 157-162`; `ACS/.../InboundEventProcessingServiceImpl.java:599-600, 668-669, 744-745`; `ACS/domain/service/NetboxCustodyStateMachine.java:90-96, 113-116`; `COMP/.../CompensationEventProcessingServiceImpl.java:1136`; csp-capacity-coverage-service `InboundEventProcessingServiceImpl.java:42, 364`; `PS/.../InboundEventProcessingServiceImpl.java:192`; csp-visibility-service `InboundEventProcessingServiceImpl.java:361-374`; `NB/.../InboundEventProcessingServiceImpl.java:176-195`; csp-tas-service `application.yml:253` |
| ISS-NBREC-50 | `PS/application/impl/ReconciliationServiceImpl.java:519-529, 537-555, 557-596, 562, 601-608`; `PS/application/impl/DepositServiceImpl.java:474-478, 573-579`; `PS/application/impl/LiabilityServiceImpl.java:146-189, 200-226`; no reader of the attempt count outside reconciliation |
| ISS-NBREC-51 | `PS/application/impl/InboundEventProcessingServiceImpl.java:996-1012`; `PS/application/impl/ReconciliationServiceImpl.java:200-201, 221-230, 250-256, 525`; csp-payment-settlement-service `db/migration/V66__device_loss_deduction_schema_additions.sql:13-31, 36-37`; `ACS/.../BlockedPickupCorrectionServiceImpl.java:94, 136, 201-203`; `ACS/.../InboundEventProcessingServiceImpl.java:75` |
| ISS-NBREC-52 | `PS/application/impl/ReconciliationServiceImpl.java:187-193, 557-595`; `PS/application/impl/InboundEventProcessingServiceImpl.java:348-363`; `PS/application/impl/LiabilityServiceImpl.java:55-64`; `PS/application/impl/DepositServiceImpl.java:276-290`; `PS/application/impl/WalletServiceImpl.java:1415-1422, 1456-1477`; csp-exit-service `domain/service/ExitGuards.java:105-108` Revision 2: see ISS-NBREC-189 (Exit ignores the residual). |
| ISS-NBREC-53 | `COMP/infrastructure/config/CompensationParameters.java:30, 150-152, 351`; `COMP/.../CompensationEventProcessingServiceImpl.java:1161-1165, 1252`; csp-compensation-service `application.yml:156-200`, `application-prod.yml:3-6`; `ACS/infrastructure/config/AssetCustodyParameters.java:367-371`; csp-asset-custody-service `application-prod.yml:58`, `application-qa.yml:46`, `application.yml:254`; `BlockedPickupCorrectionServiceImpl.java:94, 136`; `NB/.../InboundEventProcessingServiceImpl.java:137` |
| ISS-NBREC-54 | `ACS/application/impl/InboundEventProcessingServiceImpl.java:629-636, 650-654, 656-660, 663, 720-727, 729-734, 739, 897-901`; `ACS/infrastructure/persistence/NetboxCustodyRepository.java:95-98`; `ACS/api/GlobalExceptionHandler.java:52-53` |
| ISS-NBREC-55 | `ACS/application/impl/InboundEventProcessingServiceImpl.java:934-955`; `CustodyStateServiceImpl.java:1341-1354`; `CarryFeeLifecycleServiceImpl.java:40-42`; `ACS/domain/service/CarryFeeEligibility.java:23-27`; `NetboxCustodyRepository.java:122-126`; `CarryFeeAccrualServiceImpl.java:210-212, 221-257, 356-411`; csp-asset-custody-service `application.yml:171`; `EpisodeServiceImpl.java:100` |
| ISS-NBREC-56 | `ACS/application/impl/CarryFeeLifecycleServiceImpl.java:96-101, 113-125`; `ExemptSetTracker.java:42-55`; `CarryFeeAccrualServiceImpl.java:278-279, 299-300, 359, 388-411`; `InboundEventProcessingServiceImpl.java:169, 937`; `CustodyStateServiceImpl.java:1094, 1343`; `DeviceOrderServiceImpl.java:356, 452`; `NetboxCustodyRepository.java:187-201` |
| ISS-NBREC-57 | `ACS/infrastructure/config/AssetCustodyParameters.java:64-70, 71-77, 336-357`; csp-asset-custody-service `application.yml:186-192, 200`, `application-prod.yml:1-6`; `CarryFeeAccrualServiceImpl.java:79-81, 85, 91, 298-311, 356-411` |
| ISS-NBREC-58 | csp-compensation-service `application.yml:168, 171-172`, `application-prod.yml:1-6`, `application-local.yml:43`; `COMP/infrastructure/config/CompensationParameters.java:60-61, 67-69`; `COMP/.../CompensationEventProcessingServiceImpl.java:1065-1066` |
| ISS-NBREC-59 | `GW/infra/controller/InternalNbrecController.java:34-45, 72-84`; `GW/config/SecurityConfig.java:25`; `GW/infra/filter/AuthGatewayFilter.java:22-31, 60-61`; csp-gateway-service `application.yml:318-322`; `GW/infra/security/UserAuthContextWebFilter.java`; csp-tas-service `NB/application/VerificationCallbackService.java:10-15`; csp-asset-custody-service `public-endpoints.yml:42-46, 57-65`; `ACS/api/BlockedPickupController.java:36-54`; `BlockedPickupCorrectionServiceImpl.java:57-136`; `ACS/api/CustodyStateController.java:230-256`; `ACS/infrastructure/config/InternalAcsAuthFilter.java:20-29, 49-52` Revision 1: wiom-hub `src/config/env.ts:38-46`; `src/api/axios.ts:12-22`; `GW/config/SecurityConfig.java:25`; `GW/infra/security/UserAuthContextWebFilter.java:43-60`; `COMP/infrastructure/security/CurrentActorResolver.java:6-33`; csp-rv-service and csp-recharge-automation-service `CurrentActorResolver`. |
| ISS-NBREC-60 | `ACS/application/impl/CustodyStateServiceImpl.java:1266-1269, 1279-1316, 1334-1355, 1372-1375, 1898-1900`; `ACS/api/CustodyStateController.java:218-227`; `ACS/api/dto/CustodyResolveResponse.java:30, 40` |
| ISS-NBREC-61 | `ACS/api/CustodyStateController.java:113-121`; `ACS/application/impl/CustodyStateServiceImpl.java:2163-2167, 2462-2471, 2502-2505, 2514-2515, 84-121`; `ACS/domain/service/NetboxCustodyGuards.java:195-201`; `ACS/infrastructure/client/LiabilityProvisioningClient.java:89-117`; `PS/application/impl/LiabilityServiceImpl.java:112-118`; `PS/application/impl/InboundEventProcessingServiceImpl.java:1182-1191, 1215-1250`; `RecoverableDueRepository.java:97-101`; `GW/netbox/controller/NetboxController.java:227-235, 312-321`; `GW/netbox/service/NetboxFacadeService.java:1404-1410`; `shared-libs/csp-auth-service/.../PermissionAspect.java:38-67`; `ACS/infrastructure/config/SecurityConfig.java:18` |
| ISS-NBREC-62 | CL `application/impl/InboundEventProcessingServiceImpl.java:696-711, 747-758, 1673-1679`; `api/InboundEventController.java:173-188`; `api/GlobalExceptionHandler.java:88-92`; `domain/service/ConnectionGuards.java:63-66`; `infrastructure/config/SecurityConfig.java:17`; `shared-libs/csp-auth-service/.../PermissionAspect.java:38-67`; customer-java `service/impl/RouterPickupService.java:153-179` |
| ISS-NBREC-63 | `NB/api/CandidateCommandController.java:25, 31-89`; `NB/domain/service/CandidateGuards.java:51-62, 70-102`; `NB/application/impl/CandidateCommandServiceImpl.java:60-62, 88-92`; csp-tas-service `install/infrastructure/config/SecurityConfig.java:22`; `shared-libs/csp-auth-service/.../PermissionAspect.java:38-67, 75-91`; `GW/home/controller/NbrecController.java:52-76, 184-188`; `GW/infra/filter/AuthGatewayFilter.java:30-61`; csp-gateway-service `application.yml:317-322`; Technician-App `feature/home/.../netbox/data/api/NbrecApiService.kt:15-38` Revision 1: `GW/infra/security/JwtService.java:51-58`; `GW/infra/security/UserAuthContextWebFilter.java:43-60`; TAS `install/infrastructure/config/CorrelationFilter.java:94-120`; `install/api/CandidateCommandController.java:128-134`; `install/domain/service/InstallationGuards.java:293-313`. Revision 2: see A.1 §11.5 GUARD-ES-NBREC-03. |
| ISS-NBREC-64 | `CPS/service/impl/SecurityDepositServiceImpl.java:1430-1480, 940-958, 71-82, 1235-1243`; customer-java `service/impl/InternetPlanProcessor.java:592-594`; `service/impl/RouterPickupService.java:237-245`; `config/RabbitMQConsumerConfig.java:120-131` |
| ISS-NBREC-65 | payments-service `application/webhook/RazorpayWebhookHandler.java:116-119, 202-220, 237-244, 255-262`; `adapter/messaging/PaymentEventPublisher.java:163-164, 186-187`; customer-java `config/RabbitMQConsumerConfig.java:106-137`; `CPS/service/impl/SecurityDepositServiceImpl.java:1459-1478` |
| ISS-NBREC-66 | `CPS/service/impl/SecurityDepositServiceImpl.java:379-382, 396-421, 425-432, 1459-1478, 1410-1413, 335-381`; `CPS/scheduler/` (no refund retry scheduler) |
| ISS-NBREC-67 | `CPS/service/impl/SecurityDepositServiceImpl.java:165-172, 175-181, 247`; `CPS/client/CustomerSecurityDepositClient.java:58-75`; `CPS/controller/SecurityDepositController.java:27-54`; customer-java `controller/SecurityDepositController.java:108-126`; `controller/CoreController.java:97-99`; `service/impl/RouterPickupService.java:58-73, 154, 157-180`; `processor/CustomerEventR15Processor.java:89`; `CustomerEventR25Processor.java:99` |
| ISS-NBREC-68 | customer-profile-service `db/migration/V10__create_security_deposit_orders.sql:6, 14, 21-22` (V11–V17 add no constraint); `CPS/model/SecurityDepositOrder.java:54`; `CPS/repository/SecurityDepositOrderRepository.java:17-18`; `CPS/service/impl/SecurityDepositServiceImpl.java:68-76, 226, 247, 340, 443, 701, 758, 879, 944, 1206`; customer-java `processor/CustomerEventR15Processor.java:89`, `CustomerEventR25Processor.java:99`, `RouterPickupService.java:138`; `CPS/controller/SecurityDepositController.java:38-46` |
| ISS-NBREC-69 | payments-service `application/usecase/PayoutValidationService.java:48-51, 125-140`; `application/support/TransactionIdGenerator.java:76-96`; `application/usecase/PayoutService.java:75-76, 91-123`; `db/migration/V1__create_transactions_table.sql:7`; `domain/model/PayoutPolicy.java:24`; `CPS/service/impl/SecurityDepositServiceImpl.java:939-962, 76-84, 226, 387-398`; customer-java `service/impl/InternetPlanProcessor.java:592-598`; `service/impl/RouterPickupService.java:240` |
| ISS-NBREC-70 | `CPS/service/impl/SecurityDepositServiceImpl.java:211-212, 773-786, 815, 963-1008, 985-998`; customer-java `model/SecurityDepositConfigData.java:49-58`; `service/processor/PaygRenewalNewUserEventProcessors.java:388-395, 433-440, 609, 654`; `processor/CustomerEventR15Processor.java:89`; polygon `services/securitydeposit/SecurityDepositConfigService.java:88, 194, 239, 418-454`; `db/migration/V4__Late_Fee_Tier_Configuration.sql:29` |
| ISS-NBREC-71 | customer-java `service/impl/RouterPickupService.java:109`; `controller/SecurityDepositController.java:55-84, 97-106`; `service/impl/PlanService.java:63-70`; `service/impl/PayGMigration.java:104, 113`; `CPS/service/impl/SecurityDepositServiceImpl.java:198-223, 229-247, 426-432`; payments-service `application/usecase/PayoutValidationService.java:68-71` |
| ISS-NBREC-72 | CustomerApp-KOTLIN `feature/chat/.../navigation/ChatNavGraph.kt:186-189, 238-247, 506-507`; `feature/renewal/.../navigation/RenewalNavGraph.kt:252-257, 270, 292, 298-319`; `feature/renewal/.../ui/RouterRecoveryUpiScreen.kt:154`; `viewmodel/RouterRecoveryUpiViewModel.kt:72-92`; `core/data/.../RenewalRepository.kt:510-523`; `core/network/.../CustomerProfileApiService.kt:25`; `CPS/controller/SecurityDepositController.java:27-46`; `CPS/service/impl/SecurityDepositServiceImpl.java:529-548` |
| ISS-NBREC-73 | customer-java `service/impl/RouterPickupService.java:196-199, 204, 206-209, 213-268, 269-272, 276-278, 290-297, 306-322, 157-180`; `controller/SecurityDepositController.java:142-144`; `util/WorkflowNames.java:67-68`; CL `InboundEventProcessingServiceImpl.java:745-793`; `ACS/domain/service/NetboxCustodyStateMachine.java:50-53`; CustomerApp-KOTLIN `feature/renewal/.../viewmodel/ManageViewModel.kt:87, 95`; booking-service-java `config/workflow/CustomerStateIntentWorkflowMapping.java:94, 109`; `domain/enums/CustomerWorkflows.java:67-68` |
| ISS-NBREC-74 | customer-java `controller/CoreController.java:93-103`; `model/ResponseStatus.java:8-9`; `controller/SecurityDepositController.java:142-149`; `service/impl/RouterPickupService.java:196-199, 232-235, 352-356`; CustomerApp-KOTLIN `core/network/.../CustomerApiService.kt:116-119`; `core/data/.../RenewalRepository.kt:539-557`; `feature/renewal/.../viewmodel/ManageViewModel.kt:87, 95, 136-160`; `feature/chat/.../viewmodel/ChatViewModel.kt:2268-2284`; `core/network/.../di/NetworkModule.kt:186-235` |
| ISS-NBREC-75 | customer-java `service/impl/RouterPickupService.java:76-183, 213-268`; tickets-service-net `Tickets/StartUpClass/BootsStrapServices.cs:255-287, 289-344`; `Tickets/Utilities/Utils.cs:374-386`; CL `InboundEventProcessingServiceImpl.java:745-793`; `ACS/domain/service/NetboxCustodyStateMachine.java:50-66`; `NB/application/impl/InboundEventProcessingServiceImpl.java:71, 157, 361`; customer-java `service/impl/RouterPickupCompletionService.java:40-84`; `service/impl/CustomerStateService.java:210-218, 277-280`; partner-slot `controller/RouterController.java:21-25` |
| ISS-NBREC-76 | tickets-service-net `Tickets/StartUpClass/BootsStrapServices.cs:86-137, 289-344`; `Tickets/Utilities/Utils.cs:374-386`; `Tickets/Controllers/v1/TicketController.cs:1115-1150`; partner-slot `controller/RouterController.java:21-33`; `service/impl/TaskServiceImpl.java:27-46`; `client/TaskServiceClient.java:13`; `db/migration/V6__create_router.sql`; wiom-hub `src/api/partner.ts:14, 115, 122`; inventory-service `application.yml:178-183`; customer-java `service/impl/CustomerStateService.java:277-280` |
| ISS-NBREC-77 | wiom-hub `src/containers/pickup-tickets/PickupTickets.tsx:13-17`; `src/api/partner.ts:14, 115, 122, 125-130`; `src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTickets.tsx:17-22, 112-135`; `src/api/csp-gateway-service.ts:509-529`; `src/constants/routes.ts:76, 97`; `GW/infra/controller/InternalNbrecController.java:72-83`; `GW/infra/client/InternalNbrecTasClient.java:78`; partner-slot `controller/RouterController.java:27-33`; `service/impl/TaskServiceImpl.java:27-46` |
| ISS-NBREC-78 | inventory-service `infra/rabbitmq/InventoryEventConsumer.java:27-38`; `InventoryStateChangeEvent.java:5-14`; `application.yml:178-183`; `domain/enums/InventoryStatus.java:17, 35-36`; `application/services/impl/InventoryServiceImpl.java:471-520, 536-566`; `application/services/PartnerDeviceQueryServiceImpl.java:59`; customer-java `service/impl/RouterPickupCompletionService.java:51` |
| ISS-NBREC-79 | csp-bridge-service `infrastructure/rabbitmq/InventoryDeviceReturnedConsumer.java:32-38, 42-44`; `application.yml:47-51, 81-87`; `adapter/csp/AssetCustodyClient.java:83-99`; `ACS/application/impl/CustodyStateServiceImpl.java:336-343, 372, 383, 391-397, 1930-1967`; `ACS/.../InboundEventProcessingServiceImpl.java:89-94` |
| ISS-NBREC-80 | `CPS/service/impl/SecurityDepositServiceImpl.java:73-163, 166-172, 218-220, 240-244, 262-272`; `CPS/client/CustomerSecurityDepositClient.java:58-61`; customer-java `controller/SecurityDepositController.java:108-116`; `service/impl/RouterPickupService.java:157-180`; `ACS/.../InboundEventProcessingServiceImpl.java:108-112`; no selfDrop in csp-os-yaml services or shared-libs; CustomerApp-KOTLIN `new_language_data.json:953, 963-964` Revision 1: `CPS/service/impl/SecurityDepositServiceImpl.java:666-713`; `CPS/client/PartnerClient.java:19-27`; `application-prod.properties:41`; customer-java `service/impl/RouterPickupService.java:111-127`. |
| ISS-NBREC-81 | customer-java `service/impl/RouterPickupService.java:159-168, 193-195`; `service/processor/CustomerEventR15Processor.java:89`; `CustomerEventR25Processor.java:99`; CL `InboundEventProcessingServiceImpl.java:773, 790, 1290`; `ConnectionRescueServiceImpl.java:51-57`; `domain/service/ConnectionGuards.java:30` Revision 2: see A.1 §3.5 deactivation reason stored vs sent. |
| ISS-NBREC-82 | customer-java `service/processor/CustomerEventR15Processor.java:77-90`; `service/impl/RouterPickupService.java:105-151, 138, 154, 157-180`; `client/customerprofile/CustomerProfileServiceClient.java:27-28`; `CPS/service/impl/SecurityDepositServiceImpl.java:73-76, 166-172`; customer-java `controller/SecurityDepositController.java:108-116`; CL `InboundEventProcessingServiceImpl.java:756-759, 768`; `domain/service/ConnectionStateMachine.java:55-59, 69-73`; tickets-service-net `Tickets/StartUpClass/BootsStrapServices.cs:307-323` |
| ISS-NBREC-83 | customer-java `service/processor/CustomerEventR15Processor.java:73-90`; `CustomerEventR25Processor.java:84-96`; `model/WgStatus.java:8-14`; `service/impl/CustomerService.java:243-260, 485-489, 517-521, 659-663`; `service/impl/InternetPlanProcessor.java:875`; `CustomerEventR11Processor.java:99`; CL `domain/service/ConnectionStateMachine.java:55-73`; `ACS/.../InboundEventProcessingServiceImpl.java:62-66`; `CPS/.../SecurityDepositServiceImpl.java:73-84`; tickets-service-net `BootsStrapServices.cs:309-323` Revision 2: see A.1 §3.1 R25 row (holdTill writer). |
| ISS-NBREC-84 | customer-java `service/impl/RouterPickupService.java:95-98, 154, 157-180, 196-199`; `service/impl/CoreCustomerService.java:259, 463`; `service/impl/CustomerService.java:517-521, 659-663`; tickets-service-net `Tickets/StartUpClass/BootsStrapServices.cs:289-304`; customer-java `service/impl/TicketService.java:333-336`; `service/impl/RouterPickupCompletionService.java:46-49, 77-78`; `ACS/.../InboundEventProcessingServiceImpl.java:108-112` |
| ISS-NBREC-85 | CustomerApp-KOTLIN `feature/renewal/.../ui/RouterRecoveryScreen.kt:182-187, 349-353`; `feature/renewal/.../strings/RenewalStrings.kt:921, 927`; `core/model/.../RenewalModels.kt:241-246`; `CPS/service/impl/SecurityDepositServiceImpl.java:96-103, 216-222, 780-786, 815-832, 389, 967-1000`; polygon `db/migration/V4__Late_Fee_Tier_Configuration.sql:3-22` |
| ISS-NBREC-86 | `CPS/service/impl/SecurityDepositServiceImpl.java:656, 216-222`; CustomerApp-KOTLIN `feature/renewal/.../ui/RouterPickupSummaryScreen.kt:53-54, 150-162, 180, 199`; `ui/RouterRecoveryScreen.kt:400, 530`; `feature/chat/.../navigation/ChatNavGraph.kt:467`; `feature/renewal/.../navigation/RenewalNavGraph.kt:279-289` |
| ISS-NBREC-87 | `ACS/infrastructure/client/LiabilityProvisioningClient.java:104-112`; `NOTIF/inbound/InboundEventProcessingService.java:729-740`; `PS/application/impl/InboundEventProcessingServiceImpl.java:1124-1146`; `PS/application/impl/ReconciliationServiceImpl.java:408, 413-424` |
| ISS-NBREC-88 | customer-java `service/impl/CustomerServiceV2.java:1024-1026, 1040-1044, 1077-1089, 1091-1096, 1117-1120` (null or CLOSED → ROUTER_REFUND_ORDER_COMPLETED); `CPS/service/impl/SecurityDepositServiceImpl.java:1396-1398, 1415-1422, 939-960`; `CPS/controller/SecurityDepositController.java:146-156`; CustomerApp-KOTLIN `feature/chat/.../viewmodel/ChatViewModel.kt:710, 2032-2037`; `feature/chat/.../ui/ChatScreen.kt:778`; `feature/renewal/.../viewmodel/ManageViewModel.kt:98`; `feature/renewal/.../ui/ManageScreen.kt:189, 224` |
| ISS-NBREC-89 | `GW/home/service/NbrecRecoveryRewardEnricher.java:44-51`; `NB/application/impl/InboundEventProcessingServiceImpl.java:135`; csp-tas-service `application.yml:466`; `NB/infrastructure/config/NbrecParameters.java:40`; `COMP/infrastructure/config/CompensationParameters.java:153-155`; `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1039-1052` |
| ISS-NBREC-90 | `GW/feed/service/NbrecBatchLineComposer.java:142-143, 152-160`; `NB/infrastructure/persistence/ExecutionCandidateEntity.java:206-209`; `NB/application/impl/CandidateCommandServiceImpl.java:240-255`; csp-tas-service `db/migration/V054__nbrec_add_task_assignment_columns.sql:6, 16`; wiom-csp-app `core/data/.../repository/CachingTaskRepository.kt:2613-2616`; `app/src/main/assets/home_labels_hi_en.json:1862-1869`; `feature/netbox/.../ui/DeviceDetailScreen.kt:661` Revision 1: csp-tas-service `db/migration/V054__nbrec_add_task_assignment_columns.sql:2-16`, `V055__nbrec_create_ref_assignee_type.sql:2-8`. |
| ISS-NBREC-91 | `NB/application/impl/VerificationCallbackServiceImpl.java:206-213, 221-223`; `TasCandidatesServiceImpl.java:117, 152-160`; `NB/domain/service/CandidateGuards.java:59-61`; `GW/feed/service/NbrecBatchLineComposer.java:100-112, 147`; wiom-csp-app `app/src/main/assets/home_labels_hi_en.json:1850-1853`; `PickupDrilldownContent.kt:98-101, 428-434` |
| ISS-NBREC-92 | `NB/application/impl/InboundEventProcessingServiceImpl.java:308-320`; `GW/home/service/NbrecStateSynthesizer.java:63-69`; `GW/home/service/HomeFacadeService.java:459-464`; wiom-csp-app `PickupDrilldownContent.kt:92-94, 244-245, 276-300, 506-511`; `netbox_recovery_labels_hi_en.json:54-56`; `pickup_labels_v1.0_hi_en.json:6-8`; `TaskDrilldownScreen.kt:456-458, 976-982`; `NB/application/impl/CandidateCommandServiceImpl.java:90, 237`; `CandidateGuards.java:131-135`; csp-tas-service `aggregation/service/AggregationEngine.java:138-145`; `NB/infrastructure/persistence/ExecutionCandidateRepository.java:49-58` |
| ISS-NBREC-93 | wiom-csp-app `feature/home/.../ui/TaskDrilldownScreen.kt:449-450, 626-645, 952`; `GW/home/service/NbrecStateSynthesizer.java:39-51`; `NB/application/impl/CandidateCommandServiceImpl.java:150-159`; `CandidateStateMachine.java:98-99`; `TasCandidatesServiceImpl.java:143-166`; `netbox_recovery_labels_hi_en.json:622-625` |
| ISS-NBREC-94 | wiom-hub `src/containers/csp-asset/netbox-pickup-tickets/helper.ts:27-32, 52-57, 59-62`; `NetboxPickupTicketsFilters.tsx:34, 156, 171`; `src/api/csp-gateway-service.ts:490-503`; `GW/infra/controller/InternalNbrecController.java:66-68, 93-99`; `NB/domain/model/CandidateState.java:9-23`; `NB/application/impl/CandidateCommandServiceImpl.java:96-109` |
| ISS-NBREC-95 | wiom-hub `src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:20-27, 376-397, 417-437`; `src/api/securityDeposit.ts:42-80`; `src/constants/appPermissions.ts:208-210, 513`; `src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTickets.tsx:160-168, 200-204`; `src/api/csp-asset-custody-service.ts:53, 64`; `CPS/controller/SecurityDepositController.java:72, 147, 213` |
| ISS-NBREC-96 | `NB/application/impl/InboundEventProcessingServiceImpl.java:135, 168-169`; `NB/infrastructure/scheduling/EventBridgeThresholdTimerScheduler.java:39-51`; `NB/application/impl/ThresholdTimerServiceImpl.java:53-54, 70-71`; `NB/infrastructure/config/NbrecParameters.java:29-30, 40`; csp-tas-service `application.yml:460-466`; `GW/home/service/NbrecStateSynthesizer.java:41, 50`; `GW/feed/service/NbrecBatchLineComposer.java:173-176` |
| ISS-NBREC-97 | wiom-csp-app `feature/home/.../viewmodel/HomeViewModel.kt:3258-3262, 3270-3271, 4282-4289`; `drilldowns/netbox_recovery/ReportUnableSheet.kt:273-277`; `ui/TaskDrilldownScreen.kt:388-390, 1404-1414`; `core/data/.../NbrecRepository.kt:182-195`; `netbox_recovery_labels_hi_en.json:66-68, 86-88` |
| ISS-NBREC-98 | `NB/application/impl/CandidateCommandServiceImpl.java:76, 130, 150-185, 189-222, 260-261`; `VerificationCallbackServiceImpl.java:146-166, 237`; `NB/application/impl/InboundEventProcessingServiceImpl.java:153`; `ThresholdTimerServiceImpl.java:116-124`; `NB/domain/model/AttentionReason.java:7-14`; `NbrecTimelineQueryServiceImpl.java:89-96, 121-131`; `NB/infrastructure/config/NbrecTimelineMessageConfig.java:18`; csp-tas-service `resources/i18n/nbrec-timeline-messages_hi.properties:4-20`; wiom-csp-app `PickupDrilldownContent.kt:617-650` |
| ISS-NBREC-99 | wiom-csp-app `TaskDrilldownScreen.kt:449-458, 641-653`; `app/.../navigation/AppNavGraph.kt:446-448`; `HomeViewModel.kt:3212-3224`; `NB/application/impl/CandidateCommandServiceImpl.java:63-66, 97-101, 112`; `CandidateGuards.java:51-58, 131-133`; `GW/home/service/HomeFacadeService.java:458-464`; `NbrecStateSynthesizer.java:57-69`; `netbox_recovery_labels_hi_en.json:594-596`; `pickup_labels_v1.0_hi_en.json:558-560` |
| ISS-NBREC-100 | `GW/feed/service/NbrecBatchLineComposer.java:173-176`; `GW/feed/service/HomeFeedService.java:487, 537-539, 681-686`; `GW/home/service/HomeFacadeService.java:458-464`; `NbrecStateSynthesizer.java:41, 50`; csp-tas-service `application-prod.yml:40`, `application.yml:509-510`; `install/infrastructure/scheduling/EventBridgeTaskScheduler.java:50-53`; `NB/application/impl/ThresholdTimerServiceImpl.java:71`; `NB/application/impl/InboundEventProcessingServiceImpl.java:139` |
| ISS-NBREC-101 | wiom-csp-app `HomeViewModel.kt:1958, 1987-1998, 2001`; `core/data/.../NbrecRepository.kt:319-327`; `GW/home/service/NbrecStateSynthesizer.java:38-42, 46-48`; `NB/application/impl/CandidateCommandServiceImpl.java:64-69`; `CandidateGuards.java:116`; `GW/feed/service/NbrecBatchLineComposer.java:162-163`; `home_labels_hi_en.json:1854-1856` |
| ISS-NBREC-103 | `GW/feed/service/NbrecBatchLineComposer.java:137-140, 147, 167`; wiom-csp-app `home_labels_hi_en.json:1882-1884`; `NB/application/impl/VerificationCallbackServiceImpl.java:117-124, 130-166`; `ACS/.../CustodyStateServiceImpl.java:445-451, 1372-1376`; `NbrecParameters.java:39` |
| ISS-NBREC-104 | wiom-csp-app `PickupDrilldownContent.kt:292-297, 326-335, 363-385`; `pickup_labels_v1.0_hi_en.json:18-20, 490-492`; `TaskDrilldownScreen.kt:972-981`; `app/.../navigation/AppNavGraph.kt:446-448`; `HomeViewModel.kt:3202-3247` |
| ISS-NBREC-106 | `NB/application/impl/CandidateCommandServiceImpl.java:244-283`; `NOTIF/inbound/InboundEventProcessingService.java:83-90`; csp-tas-service `aggregation/service/CandidateCollector.java:305`; `GW/feed/service/HomeFeedService.java:325-331`; `GW/home/service/HomeFacadeService.java:122-127` |
| ISS-NBREC-107 | wiom-csp-app `feature/home/.../viewmodel/NbrecPhotoViewModel.kt:143-154, 201-209`; `core/data/.../NbrecRepository.kt:71-87`; `core/network/.../NbrecApiService.kt:127-134`; `NB/api/dto/SubmitProofRequest.java:17-25`; `NB/application/impl/CandidateCommandServiceImpl.java:108, 123, 132`; `NB/infrastructure/adapter/HttpVerificationProviderAdapter.java:40-46` |
| ISS-NBREC-108 | csp-customer-access-service `application/impl/InboundEventProcessingServiceImpl.java:455, 476-490, 1072-1073`; CL `application/impl/InboundEventProcessingServiceImpl.java:599-650, 1268-1354` (1298-1306 comment; 1315-1320; 1336-1350) |
| ISS-NBREC-109 | `ACS/domain/event/inbound/ClDeactivationInitiated.java:14-16`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:46-113`; `ACS/domain/event/outbound/DeviceEnteredCustomerRecovery.java:19-29`; `BlockedPickupCorrectionServiceImpl.java:133-136`; `NB/application/impl/InboundEventProcessingServiceImpl.java:71-117`; csp-tas-service `install/domain/event/inbound/ClDeactivationInitiated.java:11-18`; `install/application/impl/InboundEventProcessingServiceImpl.java:414-434, 480-487` |
| ISS-NBREC-110 | customer-java `service/impl/InternetPlanProcessor.java:651-660, 865-876`; `service/processor/CustomerEventR11Processor.java:98-100`; `CustomerEventR15Processor.java:45-46, 85-86`; `util/Constants.java:25`; `service/impl/CustomerServiceV2.java:1050, 1108-1113`; `service/impl/CustomerStateService.java:109-116`; `db/changelog/postgres/migrations/V001__create_plan_tables.sql:53` |
| ISS-NBREC-111 | `ACS/application/impl/InboundEventProcessingServiceImpl.java:48, 50-55, 59-60, 62-66, 77-78, 85, 1056-1070`; `ACS/domain/model/PartitionKeys.java`; `ACS/infrastructure/persistence/ProcessedEventRepository.java:15`; `ACS/api/GlobalExceptionHandler.java:58`; `DeviceSwapSagaServiceImpl.java:325-331` |
| ISS-NBREC-112 | `ACS/application/impl/BlockedPickupCorrectionServiceImpl.java:83-99, 133-136, 138-142, 174-192`; `ACS/api/BatchTriggerController.java:154-165`; `ACS/domain/model/BlockedPickupOutcome.java:3-8`; `ACS/.../InboundEventProcessingServiceImpl.java:87-93` |
| ISS-NBREC-113 | `ACS/application/impl/InboundEventProcessingServiceImpl.java:783-821, 826`; `CustodyStateServiceImpl.java:248-252, 636-642, 1523, 1569-1577, 1935-1944`; `ACS/domain/model/LostActorType.java:3-6`; `ACS/api/dto/NetboxCustodySummaryResponse.java:73-81`; csp-asset-custody-service `db/migration/V47__add_lost_actor_and_remark_to_netbox_custody.sql:15, 22-27` |
| ISS-NBREC-114 | `ACS/application/impl/InboundEventProcessingServiceImpl.java:77-78, 981-984`; `CustodyStateServiceImpl.java:368-369, 1339, 1372-1375`; `ACS/domain/event/outbound/DeviceRecoveryConfirmed.java:21`; `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1007, 1071, 1082-1094`; `NB/application/impl/InboundEventProcessingServiceImpl.java:240-290` |
| ISS-NBREC-115 | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1012-1018, 1039-1049, 1493-1494`; `ACS/application/impl/InboundEventProcessingServiceImpl.java:924-928, 943, 981-984`; `CustodyStateServiceImpl.java:446-451, 1334-1376`; `NetboxCustodyStateMachine.java:52-56, 65-69`; `BlockedPickupCorrectionServiceImpl.java:72-84`; `NetboxCustodyEntity.java:226` Revision 1: `ACS/application/impl/DeviceOrderServiceImpl.java:317` (sole openEpisode caller); `CustodyStateServiceImpl.java:458, 1224` (closeEpisode on return); `ACS/domain/model/OpeningTrigger.java:6-14`. |
| ISS-NBREC-116 | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1059-1060, 1082-1093`; `COMP/domain/event/outbound/CompRecoveryPayoutIssued.java:17-28`; csp-compensation-service `application.yml:40`; `PS/domain/event/inbound/CompRecoveryPayoutIssued.java:18`; `PS/application/impl/InboundEventProcessingServiceImpl.java:825-826, 845-853`; csp-payment-settlement-service `db/migration/V24__add_recovery_payout_wallet_ledger_entry_types.sql:4-6`; `PS/api/appwallet/AppWalletFacadeService.java:767-768` |
| ISS-NBREC-117 | `NOTIF/translate/EventTranslator.java:285-302`; `NOTIF/inbound/InboundEventProcessingService.java:399-418`; `NOTIF/inbound/InboundEventController.java:543`; `COMP/.../CompensationEventProcessingServiceImpl.java:1059-1060`; `COMP/domain/model/RecoveryMethod.java:19-21`; `PS/application/impl/WalletServiceImpl.java:683-696` |
| ISS-NBREC-118 | wiom-csp-app `HomeViewModel.kt:3239-3241`; `NbrecOcrViewModel.kt:47-48, 81-97`; `NbrecOcrScanScreen.kt:144, 415-419`; `NbrecRewardSurfaces.kt:91-95`; `netbox_recovery_labels_hi_en.json:554-557`; `GW/home/service/HomeFacadeService.java:436-437`; `GW/feed/service/HomeFeedService.java:573`; `GW/home/service/NbrecRecoveryRewardEnricher.java:44-51`; `ACS/.../CustodyStateServiceImpl.java:1381-1384`; `COMP/.../CompensationEventProcessingServiceImpl.java:1039-1049, 1051`; csp-compensation-service `application.yml:172`; Technician-App `feature/home/.../netbox/NetboxDrilldownScreen.kt:252-256, 291-293, 815-817` Revision 1: Technician-App `app/src/main/assets/netbox_recovery_labels_hi_en.json:470-493` (no {amount}, no wallet); `NetboxDrilldownScreen.kt:290-295, 811-820`; `core/common/.../labels/WiomLabels.kt:43-57` (bundled assets only). |
| ISS-NBREC-119 | `GW/home/dto/response/TaskDrilldown.java:54-57`; `GW/home/service/HomeFacadeService.java:436-437`; `GW/feed/service/HomeFeedService.java:573`; `GW/home/service/NbrecRecoveryRewardEnricher.java:44-47`; wiom-csp-app `PickupDrilldownContent.kt:484-491`; `NbrecDrilldownContent.kt:330-333`; `netbox_recovery_labels_hi_en.json:394-401`; `COMP/domain/model/RecoveryMethod.java:19-21` |
| ISS-NBREC-120 | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1161-1164, 1249-1253, 1265`; `COMP/infrastructure/config/CompensationParameters.java:150-152, 351-352`; `ACS/domain/model/ConditionClassification.java:8`; `CustodyStateServiceImpl.java:598`. SPEC-ONLY: `ACS Diff yaml/diff-compensation-prd-v1.4-to-v1.5-sd-architecture.yaml:499, 523-528` |
| ISS-NBREC-121 | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1245-1267, 1530-1542`; `COMP/domain/service/CustodyLossPricingCalculator.java:19-22, 54-58, 86-97, 116`; `COMP/infrastructure/config/CompensationParameters.java:99, 102-123, 134, 158, 161`; csp-compensation-service `application.yml:196-205` |
| ISS-NBREC-122 | `ACS/application/impl/CustodyStateServiceImpl.java:627-643, 669-677`; csp-asset-custody-service `application-local.yml:39, 43`, `application.yml:205, 209`; `ACS/infrastructure/config/AssetCustodyParameters.java:135-139, 186-187`; `ACS/api/BatchTriggerController.java:75-89`; `ACS/.../InboundEventProcessingServiceImpl.java:194-213`; `NetboxCustodyStateMachine.java:90-96` |
| ISS-NBREC-123 | `ACS/application/impl/CustodyStateServiceImpl.java:680-706, 1162-1188, 1649-1690`; `ACS/.../InboundEventProcessingServiceImpl.java:448-458, 866-871, 895-902`; `PS/application/impl/InboundEventProcessingServiceImpl.java:186-195, 226-255, 1077-1095, 1166-1196`; `PS/application/impl/DepositServiceImpl.java:228-273`; `RecoverableDueRepository.java:97-101`; `COMP/.../CompensationEventProcessingServiceImpl.java:1134-1137` |
| ISS-NBREC-124 | `PS/application/impl/ReconciliationServiceImpl.java:185, 305-315, 538-555, 562-596`; `PS/application/impl/DepositServiceImpl.java:571-579, 708-713`; `NOTIF/translate/EventTranslator.java:368` |
| ISS-NBREC-125 | `COMP/application/impl/CompensationEventProcessingServiceImpl.java:855-861, 880-881, 960-961, 1005-1098`; `ACS/.../InboundEventProcessingServiceImpl.java:943, 981-984`; `CustodyStateServiceImpl.java:367, 448-451, 1338, 1372-1375`; `PS/application/impl/InboundEventProcessingServiceImpl.java:810-874`; `WalletServiceImpl.java:788-801` |
| ISS-NBREC-126 | `ACS/application/impl/CustodyStateServiceImpl.java:444-452, 1016-1045, 1162-1188, 1372-1375, 1581-1584, 2490-2515`; `ACS/.../InboundEventProcessingServiceImpl.java:640-663, 724-739, 877-902, 981-984`; `GW/netbox/service/NetboxFacadeService.java:1619-1628`; `COMP/domain/model/RecoveryMethod.java:7-21` |
| ISS-NBREC-127 | `PS/infrastructure/config/PaymentSettlementParameters.java:201, 226`; csp-payment-settlement-service `application.yml:170-171` (no TDS keys in prod yml); `PS/application/impl/InboundEventProcessingServiceImpl.java:150, 539, 843-870`; `PS/application/impl/BatchTriggerServiceImpl.java:282-283, 331-332`; `db/migration/V37__create_ref_credit_type_tds_mapping.sql:48`, `V50__close_pending_credit_type_classifications.sql:39-41` |
| ISS-NBREC-128 | `ACS/application/impl/InboundEventProcessingServiceImpl.java:934-955, 943, 984`; `CarryFeeLifecycleServiceImpl.java:35-40`; `ACS/domain/service/CarryFeeEligibility.java:17-28`; `ACS/api/InboundEventController.java:159-167`; `NB/application/impl/CandidateCommandServiceImpl.java:203, 215`; readers of the flag only `EpisodeServiceImpl.java:100, 167`, `DeviceOrderServiceImpl.java:375` |
| ISS-NBREC-129 | `ACS/application/impl/CarryFeeAccrualServiceImpl.java:276-283, 356-370`; `FreeAllowanceServiceImpl.java:114-131, 154-167`; `ACS/domain/service/CarryFeeGuards.java:34-36`; `ACS/api/BatchTriggerController.java:133-146`; csp-asset-custody-service `application.yml:186` |
| ISS-NBREC-130 | `PS/application/impl/WalletServiceImpl.java:806-811, 831-832, 872-913, 1199-1210`; `LiabilityServiceImpl.java:267-287`; `RecoverableDueRepository.java:110-111`; `ReconciliationServiceImpl.java:212-217`; category writers only `InboundEventProcessingServiceImpl.java:960, 1062, 1349`; `COMP/.../CompensationEventProcessingServiceImpl.java:1164, 1188` |
| ISS-NBREC-131 | `ACS/infrastructure/client/LiabilityProvisioningClient.java:83-86, 104-112`; `PS/api/LiabilityController.java:78-87`; `PS/application/LiabilityService.java:223-224`; csp-payment-settlement-service `application.yml:38`; `ACS/.../CustodyStateServiceImpl.java:1642, 1748`; `GW/netbox/service/NetboxCustodyFacadeService.java:118, 147`; wiom-csp-app `feature/netbox/.../custody/CustodyModels.kt:60`, `RealCustodyRepository.kt:236` |
| ISS-NBREC-132 | `NOTIF/translate/EventTranslator.java:673-677, 693-711, 743-759`; `NOTIF/inbound/DeviceCustodyReconfirmed.java:15-16, 34` |
| ISS-NBREC-133 | wiom-csp-app `feature/netbox/.../viewmodel/NetBoxViewModel.kt:1518-1544`; `ui/DeviceDetailScreen.kt:365-368, 655`; `ui/AcceptReturnScreen.kt:279-295`; `core/network/.../NetBoxApiService.kt:44`; `GW/netbox/controller/NetboxController.java:276`; `GW/netbox/client/AcsClient.java:204`; `ACS/.../CustodyStateServiceImpl.java:1016-1071` |
| ISS-NBREC-134 | `ACS/application/impl/CustodyStateServiceImpl.java:277-307, 965-999, 1016-1070, 1121-1157, 1985-2048, 2067-2088`; `ACS/.../InboundEventProcessingServiceImpl.java:270, 326, 346, 570-571`; `DeviceSwapSagaServiceImpl.java:368-369`; `ACS/infrastructure/messaging/EventSender.java:152-155`; csp-asset-custody-service `application.yml:57-100`; `ACS/infrastructure/messaging/RegistryRoutingClient.java:29-33` |
| ISS-NBREC-135 | `NB/application/impl/TasCandidatesServiceImpl.java:139-170`; `NB/application/TasCandidatesService.java:78-87`; `NB/api/CandidateCommandController.java:31-32, 39-40, 55-56, 76-77`; `GW/home/service/HomeFacadeService.java:501`; `GW/home/dto/response/AllowedActionResponse.java:14`; csp-tas-service `application.yml:524-526` |
| ISS-NBREC-136 | wiom-hub `src/constants/Menus.tsx:827-840`; `src/constants/appPermissions.ts:319`; `src/routes/ExternalModuleRoutes.tsx:129-132`; `src/containers/csp-asset/netbox-pickup-tickets/NetboxPickupTickets.tsx:161`; `netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:322, 335`; `RaiseBlockedPickupDialog.tsx:344`; `src/api/csp-gateway-service.ts:490-519`; `GW/infra/controller/InternalNbrecController.java:34-45, 72, 93` |
| ISS-NBREC-137 | wiom-hub `src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:40-44, 204-215, 252-263`; `CPS/controller/SecurityDepositController.java:181-189`; `CPS/service/impl/SecurityDepositServiceImpl.java:347-369, 1358-1380`; `CPS/scheduler/*.java` (no reminder job) |
| ISS-NBREC-139 | `CPS/service/impl/SecurityDepositServiceImpl.java:203-214, 273-283, 314-323, 591, 606-618, 975-997, 1085-1086, 1121-1128, 1316-1317`; `CPS/model/BaseEntity.java:23-27`; polygon `db/migration/V4__Late_Fee_Tier_Configuration.sql:10, 14`; customer-java `service/processor/LateFeeEventProcessor.java:44-59`; `client/customerprofile/CustomerProfileServiceClient.java:33` |
| ISS-NBREC-140 | `CPS/service/impl/SecurityDepositServiceImpl.java:235, 787-815` (798-807 lookup; 800-802 null abort), `117-120, 553-556, 1183-1186`; customer-java `controller/SecurityDepositController.java:56-84, 97-106`; polygon `services/securitydeposit/SecurityDepositConfigService.java:135-147, 178-196, 232-243` |
| ISS-NBREC-141 | `CPS/service/impl/SecurityDepositServiceImpl.java:217-223, 334, 386-392, 426-432`; `CPS/client/PaymentClient.java:27-43`; `CPS/client/BaseClient.java:93-104`; payments-service `application/usecase/PayoutValidationService.java:62-80`; `domain/model/PayoutPolicy.java:24`; `application/usecase/PayoutService.java:66-67, 87-90`; polygon `db/migration/V3__Security_Deposit_Configuration.sql:27-31`, `V4__Late_Fee_Tier_Configuration.sql:14` |
| ISS-NBREC-142 | customer-java `controller/RouterPickupController.java:43, 82-83`; `service/impl/RouterPickupCompletionService.java:40, 77-81`; `client/customerprofile/CustomerProfileServiceClient.java:24-25`; `CPS/service/impl/SecurityDepositServiceImpl.java:94-104, 110-133, 218-221, 525-566`; csp-tas-service `db/migration/V017__create_nbrec_enum_reference_tables.sql:107-111`, `V077__add_returned_to_warehouse_recovery_method.sql:4-6` |
| ISS-NBREC-143 | `CPS/service/impl/SecurityDepositServiceImpl.java:117, 199-214, 223, 245, 386-392, 553, 800-802, 1099-1103`; customer-java `controller/SecurityDepositController.java:55-83`; payments-service `application/usecase/PayoutValidationService.java:68-70` |
| ISS-NBREC-144 | payments-service `application/usecase/PayoutService.java:225`; `adapter/gateway/razorpay/RazorpayPayoutGateway.java:53-54`; `domain/model/PayoutPolicy.java:19-24`; `adapter/messaging/PaymentEventPublisher.java:119-121, 223-234`; `application/webhook/RazorpayWebhookHandler.java:258-260`; customer-java `config/RabbitMQConsumerConfig.java:111-131`; `model/PayoutEventDTO.java:36-37` |
| ISS-NBREC-145 | `CPS/service/impl/SecurityDepositServiceImpl.java:292-293, 299, 845-846, 849, 1199-1200, 1213, 1026-1029, 1073-1085, 1174`; no consumer of the variable in message-orchestrator-service |
| ISS-NBREC-146 | `CPS/validation/ValidationUtils.java:44-54`; `CPS/controller/SecurityDepositController.java:35, 64`; CustomerApp-KOTLIN `feature/renewal/.../viewmodel/RouterRecoveryUpiViewModel.kt:82-92`; `core/network/.../PaymentsUpiApiService.kt:9`; payments-service `application/usecase/PayoutValidationService.java:91-100`; `application-qa.properties:146`, `application-prod.properties:86` |
| ISS-NBREC-147 | customer-java `service/impl/CustomerServiceV2.java:76-80, 1035-1037, 1048-1052, 1056-1058, 1129-1156`; `service/impl/CustomerStateService.java:215-223` |
| ISS-NBREC-148 | customer-java `service/impl/RouterPickupService.java:130-142`; `client/customerprofile/CustomerProfileServiceClient.java:27-28`; `CustomerProfileFeignConfig.java`; `FeignResponseDecoderConfig.java:30-40`; `CPS/dto/request/SecurityDepositRequest.java:19`; `CPS/controller/SecurityDepositController.java:56-69`; `CPS/service/impl/SecurityDepositServiceImpl.java:188-196, 242-244` |
| ISS-NBREC-149 | CustomerApp-KOTLIN `feature/renewal/.../viewmodel/ManageViewModel.kt:87-94`; `feature/chat/.../navigation/ChatNavGraph.kt:185-186, 231-237, 506-507, 534-535`; `feature/chat/.../viewmodel/ChatViewModel.kt:2169-2173, 2181-2185`; `CPS/service/impl/SecurityDepositServiceImpl.java:164-171, 202` |
| ISS-NBREC-150 | customer-java `config/RabbitMQConsumerConfig.java:140-160`; `service/handler/ticket/RouterPickupTicketEventHandler.java:28-38`; `service/impl/RouterPickupService.java:58-72, 102, 154, 157-180`; `application-prod.yml:185, 214-216, 240-243`; tickets-service-net `Tickets/StartUpClass/BootsStrapServices.cs:288-338`; CL `InboundEventProcessingServiceImpl.java:749-768`; `domain/service/ConnectionStateMachine.java:52-55, 69-73` |
| ISS-NBREC-151 | csp-notification-service `application.yml:184-189, 225, 232, 235-237, 252-255`, `application-prod.yml`; `NOTIF/inbound/RecipientFanOutDispatcher.java:58-59`; `NOTIF/inbound/InboundEventProcessingService.java:353, 410, 467, 476`; `NOTIF/translate/EventTranslator.java:288-301`; csp-compensation-service `application.yml:171-172`; `COMP/infrastructure/config/CompensationParameters.java:67-69` |
| ISS-NBREC-153 | csp-tas-service `application.yml:78-96`; `NB/infrastructure/messaging/NbrecEventSender.java:37-65`; `install/infrastructure/messaging/HttpRoutingPublisher.java:42-46`; csp-notification-service `application.yml:80, 126`; `NOTIF/translate/EventTranslator.java:56-69, 152-166, 288-301`; csp-asset-custody-service `application.yml:149, 161`; `NB/domain/model/AttentionReason.java:12-13` |
| ISS-NBREC-155 | `ACS/infrastructure/config/OpsCustodyLossProperties.java:16-37`; csp-asset-custody-service `application.yml:322-327`, `application-qa.yml:75-80`, `application-prod.yml:6`; `ACS/.../CustodyStateServiceImpl.java:1438-1444, 1492-1500`; `ACS/domain/model/CustodyStatus.java`; wiom-hub `src/containers/csp-asset/asset-ledger/helper.ts:10-14`; `AssetLedgerTable.tsx:167`; `src/api/csp-asset-custody-service.ts:88, 112-118` |
| ISS-NBREC-157 | `ACS/infrastructure/config/AssetCustodyParameters.java:276-282`; csp-asset-custody-service `application.yml:251-252`; `BlockedPickupCorrectionServiceImpl.java:137-141, 180-189` |
| ISS-NBREC-158 | csp-asset-custody-service `application.yml:214-216`, `application-local.yml:47`, `application-prod.yml:6`; `AssetCustodyParameters.java:198-202`; readers only `InboundEventProcessingServiceImpl.java:89`, `CustodyStateServiceImpl.java:1931, 1968`; csp-tas-service `application.yml:466`; `NbrecParameters.java:40`; `NB/.../InboundEventProcessingServiceImpl.java:135` |
| ISS-NBREC-159 | csp-payment-settlement-service `application.yml:177-178`, `application-prod.yml:1-6, 19-22`; `PaymentSettlementParameters.java:115-119`; `ReconciliationServiceImpl.java:108-119`; `SchedulingServiceImpl.java:178-186`; `InboundEventProcessingServiceImpl.java:1013-1015`; `MarkLostPreviewParamsController.java:51-58`; csp-asset-custody-service `application.yml:178`, `application-prod.yml:1-6`; `AssetCustodyParameters.java:41-46`; `CustodyStateServiceImpl.java:151`; `CarryFeeAccrualServiceImpl.java:394, 422`; `GW/netbox/service/NetboxFacadeService.java:745` |
| ISS-NBREC-160 | `NB/api/NbrecCandidateDetailController.java:132`; `NB/infrastructure/config/NbrecParameters.java:42-43, 61`; csp-tas-service `application.yml:467-471`; `TasCandidatesServiceImpl.java:69-77`; `NB/domain/model/CandidateState.java:19-27`; `GW/home/service/NbrecDetailsAutoCloseGuard.java:12-16`; `NbrecStateSynthesizer.java:63-65`; wiom-csp-app `PickupDrilldownContent.kt:303-320`; `netbox_recovery_labels_hi_en.json:586-588` Revision 1: see ISS-NBREC-176 (retention anchored on latest_attention_at). |
| ISS-NBREC-161 | `GW/feed/service/NbrecBatchLineComposer.java:25-39, 60-69`; `NB/domain/model/CandidateState.java:9-27`; csp-tas-service `db/migration/V011__create_restore_enum_reference_tables.sql:91`, `i18n/restore-timeline-messages.properties:119-123`, `application.yml:634-635` |
| ISS-NBREC-162 | wiom-csp-app `feature/home/.../ui/TaskDrilldownScreen.kt:449-458, 943-1000`; `drilldowns/netbox_recovery/NbrecDrilldownContent.kt:66-77`; `drilldowns/pickup/PickupDrilldownContent.kt:124, 278-299, 556-566`; `ACS/application/impl/CarryFeeAccrualServiceImpl.java:123-130` (recall live) |
| ISS-NBREC-163 | `ACS/api/InboundEventController.java:159-168`; `ACS/api/dto/InternalRecoveryRequest.java:6-13`; `ACS/api/CustodyStateController.java:160-169, 191-199, 205-212`; `CustodyStateServiceImpl.java:581, 618`; `ACS/.../InboundEventProcessingServiceImpl.java:925-931`; csp-asset-custody-service `application.yml:121-162`; `GW/netbox/client/AcsClient.java:33-387`; wiom-hub `src/api/csp-asset-custody-service.ts:135-217`; `csp-os-yaml/integrated-test/.../AssetCustodySteps.java:139`; `COMP/.../CompensationEventProcessingServiceImpl.java:1225-1293`; `NB/.../CandidateCommandServiceImpl.java:203`; `NB/.../InboundEventProcessingServiceImpl.java:215` |
| ISS-NBREC-164 | polygon `db/migration/V3__Security_Deposit_Configuration.sql:10-12, 36-38`; `services/securitydeposit/SecurityDepositConfigService.java:92-94, 140-143, 198-200, 244-246`; `dto/securitydeposit/SecurityDepositConfigResponse.java:32-34, 79-81`; customer-java `model/SecurityDepositConfigData.java:27-29`; `service/processor/PaygRenewalNewUserEventProcessors.java:304, 392, 610`; `controller/SecurityDepositController.java:64-79`; `CPS/dto/response/SecurityDepositConfigResponse.java:28-30`; `CPS/service/impl/SecurityDepositServiceImpl.java:121-123, 209-212, 651, 815` |
| ISS-NBREC-165 | `CPS/config/RabbitMQConfig.java:13-16, 21-22, 44-52`; `CPS/dto/RouterRecoveryEvent.java:9-15`; `CPS/dto/RouterRecoveryResolvedEvent.java:9-15`; `CPS/controller/SecurityDepositController.java:56-85`; `CPS/service/impl/SecurityDepositServiceImpl.java:69, 335`; customer-java `client/customerprofile/CustomerProfileServiceClient.java:24, 27` |
| ISS-NBREC-166 | CL `resources/application.yml:106-108`; `api/InboundEventController.java:155-171`; `application/impl/InboundEventProcessingServiceImpl.java:696-742, 746-791`; `shared-libs/csp-event-contracts/.../connection/UserDeactivationRequest.java:7-10`; customer-java `client/csplifecycle/CspConnectionLifecycleClient.java:19`; `service/impl/RouterPickupService.java:159-173` |
| ISS-NBREC-167 | `NB/domain/model/ReasonCode.java:13`, `CancellationReason.java:8`, `AttentionType.java:10`; `NB/application/impl/CandidateCommandServiceImpl.java`; csp-tas-service `db/migration/V088__create_ref_nbrec_reason_code.sql:20`, `V017__create_nbrec_enum_reference_tables.sql:27, 92`; `GW/netbox/service/NetboxFacadeService.java:716, 893`, `NetboxOutcomesBuilder.java:100`; `ACS/.../CustodyStateServiceImpl.java:248, 497-513, 639, 1522, 1941`; `ACS/.../InboundEventProcessingServiceImpl.java:816`; `ACS/domain/model/AnomalyType.java:14`; `COMP/.../CompensationEventProcessingServiceImpl.java:1059-1060, 1081-1092`; `PS/application/impl/InboundEventProcessingServiceImpl.java:825-826, 1208`; `db/migration/V31__sd_architecture_payment_v3_5.sql:20`; customer-java `enums/CustomerStatus.java:10-12`, `service/impl/CustomerServiceV2.java:1014-1060, 1119-1151`; `CPS/enums/LateFeeWaiverCode.java:7`, `SecurityDepositServiceImpl.java:874-914`, `enums/ReturnType.java:3-6`, `model/CustomerRouterRecoveryDetails.java:31-33`, `repository/CustomerRouterRecoveryDetailsRepository.java:10`, `enums/RefundStatus.java:3-5`; CL `domain/model/DeactivationReason.java:3-28`, `InboundEventProcessingServiceImpl.java:721, 773`, `V008__add_deactivation_reason_and_prior_caeo_state.sql:5` Revision 1: see ISS-NBREC-177 (app keys the Path B banner on PICKUP_FAILED). Revision 2: (i) `ACS/domain/model/ClosingTrigger.java:16`, `OpeningTrigger.java:14`, `db/migration/V25__episode_ref_enums.sql:32, 46`; no other Java reference. |
| ISS-NBREC-168 | wiom-csp-app `feature/netbox/.../ui/LossFeedScreen.kt:97, 245-322`; `app/src/main/assets/netbox_labels_v1.2_hi_en.json:2322-2376`; `ui/RecoverySuccessScreen.kt:95-152`; `ui/NetBoxDebugScreen.kt:265-266`; `navigation/NetBoxNavGraph.kt:403-420`; `ui/NetBoxHomeScreen.kt:154-156`; `ACS/.../CustodyStateServiceImpl.java:1629`; `PS/.../InboundEventProcessingServiceImpl.java:1103-1106` |
| ISS-NBREC-169 | wiom-hub `src/containers/csp-asset/netbox-pickup-tickets/netbox-pickup-ticket-detail/NetboxPickupTicketDetail.tsx:72-82, 423-431, 446`; `src/api/csp-gateway-service.ts:511-529`; `NetboxPickupTickets.tsx:129-147`; `GW/infra/controller/InternalNbrecController.java:72-85`; `GW/infra/client/InternalNbrecTasClient.java:75-98`; `GW/infra/controller/RestExceptionHandler.java:46-49`; `NB/api/InternalNbrecQueryController.java:108-132`; `NB/application/impl/VerificationCallbackServiceImpl.java:107-127, 183-198`; `NbrecParameters.java:36-37`; csp-tas-service `application.yml:464-465`; `NB/api/NbrecGlobalExceptionHandler.java:85-93` |
| ISS-NBREC-170 | wiom-hub `src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:350, 373-397`; `src/api/securityDeposit.ts:42-61`; `CPS/service/impl/SecurityDepositServiceImpl.java:733-737, 815-831, 869-920, 967-1000`; `CPS/controller/SecurityDepositController.java:100, 135` |
| ISS-NBREC-171 | customer-java `service/impl/RouterPickupService.java:76, 157-179`; `client/csplifecycle/CspConnectionLifecycleClient.java:19-20`; CL `resources/application.yml:109-111`; `api/InboundEventController.java:173-189`; `application/impl/InboundEventProcessingServiceImpl.java:749-790, 1673-1688`. SPEC-ONLY: `os/Connection_Lifecycle_OS_v1_7_1_LOCKED.md:315, 547, 592`; no CUSTOMER_DEACTIVATION_REQUEST in any `os/*_LOCKED.md` |
| ISS-NBREC-172 | `NB/infrastructure/config/NbrecParameters.java:14-32, 39`; csp-tas-service `application.yml:458-467`, `application-prod.yml:6`, `pom.xml:85-86`; csp-compensation-service `application.yml:171-172`, `application-prod.yml:6`; `COMP/infrastructure/config/CompensationParameters.java:67-69`; `COMP/.../CompensationEventProcessingServiceImpl.java:1052`; no csp-spr-service on main@13c9695a6. SPEC-ONLY: `yaml-prd/EXECUTION_SERVICES/es-netbox-recovery-service-prd-v1.9.yaml:171-175, 4405`; `redesign/es-netbox-recovery-service-prd-v1.3-simplified.yaml:329-333` |
| ISS-NBREC-173 | `NB/api/dto/ReportUnableReasonCode.java:7-8, 15`; `ReportUnableRequest.java:10-17`; `NB/application/CandidateCommandService.java:40`; `NB/api/CandidateCommandController.java:61`; `NB/application/impl/CandidateCommandServiceImpl.java:150-165`; wiom-csp-app `ReportUnableSheet.kt:102-103, 117-120, 275`; Technician-App `feature/home/.../netbox/NetboxDrilldownScreen.kt:280-285, 929-935`. SPEC-ONLY: `yaml-prd/EXECUTION_SERVICES/es-netbox-recovery-service-prd-v1.9.yaml:1964, 2213` |
| ISS-NBREC-174 | `ACS/api/dto/RecoveryConfirmRequest.java:9-13` (three fields only); `ACS/api/InboundEventController.java:145-157` (passes Netbox id, CSP id, method only); `ACS/application/impl/InboundEventProcessingServiceImpl.java:975-982` (proofReference null); `ACS/application/impl/CustodyStateServiceImpl.java:1365-1373` (scanPhotoUrl → audit confirmation only; event proof null), `446-451` (RETURNED_TO_WAREHOUSE, proof null); `ACS/domain/event/outbound/DeviceRecoveryConfirmed.java:11, 20` (null intended only for INTERNAL_TEAM_DIRECT). No other `new DeviceRecoveryConfirmed(` in the service. |
| ISS-NBREC-175 | ivr-service `src/main/java/com/wiom/userconnection/application/service/impl/CallServiceImpl.java:114-129` (three `return request.customerNumber()` fallbacks); `userconnection/application/config/IvrRoutingProperties.java:8-11`; `src/main/resources/application.yml:198-199` (`enabled: ${IVR_USER_CONNECTION_ENABLED}`); `userconnection/infra/CspCallController.java:23-26`; `GW/ivrcalling/controller/IvrCallingController.java:49-66` (path cspId → cspUserId, no ownership check), `87-95` (Bearer prefix check only); `GW/ivrcalling/client/IvrCallingClient.java:55-61`; `GW/ivrcalling/dto/response/CallInitiateResponse.java` (masked_number) |
| ISS-NBREC-176 | `NB/infrastructure/persistence/ExecutionCandidateRepository.java:42-60` (latestAttentionAt >= retainedSince); `NB/application/impl/TasCandidatesServiceImpl.java:68-78`; `NB/application/impl/CandidateCommandServiceImpl.java:70, 111` (only bumps), `297-301`, `150-185` (reportUnable: no bump), `189-218` (deviceRecoveryConfirmed: no bump); `NB/application/impl/InboundEventProcessingServiceImpl.java:141` (creation), `211, 253, 316, 340, 375, 403` → `421-438` (transitionToTerminal: no new attention); `NB/application/impl/ThresholdTimerServiceImpl.java:55, 72, 107-111`; `NB/application/impl/VerificationCallbackServiceImpl.java:224, 267-271`; csp-tas-service `application.yml:471`; `application-prod.yml:40`; wiom-csp-app `feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3257-3273` (toast, then removeCard, then refresh) |
| ISS-NBREC-177 | wiom-csp-app `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxStateBanner.kt:55, 322-375`; `feature/netbox/.../ui/DeviceDetailScreen.kt:1059-1068, 1585, 1649`; `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1146-1149, 1262-1269`; `ACS/application/impl/CustodyStateServiceImpl.java:1941` and `ACS/application/impl/InboundEventProcessingServiceImpl.java:816` (only NOT_RECOVERED_FROM_CUSTOMER; no PICKUP_FAILED anywhere in Asset Custody); `ACS/application/impl/CustodyStateServiceImpl.java:2467-2469` + `ACS/domain/service/NetboxCustodyGuards.java:194-200` (GUARD-03); `PS/application/impl/LiabilityServiceImpl.java:112-118` (collection status across all categories); `GW/netbox/service/NetboxFacadeService.java:670-680` (CUSTODY_LOSS-only date), `712-718`, `888-894` (lossRecoverySettled excludes Path B), `935` (lost_reason passed through), `1003-1006`; `GW/netbox/service/ActionWindowBuilder.java:102-111` |
| ISS-NBREC-178 | Technician-App `feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:99-121` (resolveNbrecSurface; else → UNKNOWN), `315-352` (bottom bar: no UNKNOWN branch), `598` (UNKNOWN banner → null), `658-664` (S02 body has no report-unable link), `671-694` (S03/S04 bodies have it); `GW/home/service/NbrecStateSynthesizer.java:36-52` |
| ISS-NBREC-179 | wiom-csp-app `core/network/src/main/java/com/wiom/csp/core/network/service/IvrApiService.kt:36-48, 64-70`; `GW/ivrcalling/dto/request/CallInitiateRequest.java:6-8`; `GW/ivrcalling/controller/IvrCallingController.java:52-65`; `GW/ivrcalling/client/IvrCallingClient.java:55-61`; `GW/ivrcalling/dto/request/IvrCallInitiateRequest.java` (three fields); ivr-service `userconnection/infra/CspCallController.java:23-26`; `src/main/resources/db/migration/V16__create_table_user_connection_call_logs.sql:1-13`, `V42__add_legs_to_user_connection_call_logs.sql`, `V39__create_table_device_call_log.sql:23` (call_context JSONB); `devicecalllog/domain/entity/DeviceCallLog.java:171-177` and `devicecalllog/application/service/impl/DeviceCallLogServiceImpl.java:252-258` (phone metadata); `V27__create_ivr_pin_registry.sql:1-15`; `userconnection/domain/model/CandidateType.java:6` (NBREC) |
| ISS-NBREC-180 | csp-bridge-service `infrastructure/rabbitmq/PaymentConfirmedConsumer.java:20-60` (HttpClientErrorException caught, "skipping retry"); `infrastructure/adapter/csp/CrvClient.java:22-32`; `src/main/resources/application.yml:50-56, 86-94` (routing key successful.customer.recharge; no DLQ); customer-java `util/RabbitMQConstants.java:31`, `service/impl/RabbitMQPublisherService.java:50`; csp-crv-service `application/impl/CustomerRechargeValidationServiceImpl.java:41-53, 92-107, 177-189`; `domain/service/CustomerRechargeGuards.java:92-103` (row 0), GUARD-CRV-01 (format); `api/CustomerRechargeWebhookController.java:43-58` (422 / 503 / default 400); CRV Connection Lifecycle client; CL `api/CspConnectionQueryController.java:222-241` (OrderByCreatedAtDesc, any state); CAEO `application/impl/InboundEventProcessingServiceImpl.java:452-490` |
| ISS-NBREC-181 | wiom-csp-app `feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/NbrecOcrViewModel.kt:80-97` (return value discarded; Success set), `98-108`; `core/data/src/main/java/com/wiom/csp/core/data/repository/NbrecRepository.kt:140-166` (only 403/409 rethrown; others → Result.failure); `feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/NbrecOcrScanScreen.kt:142-148` (Success → success sheet); `app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:1255-1266` (live route) Revision 2: see ISS-NBREC-186 for the Technician's app. |
| ISS-NBREC-182 | csp-support-resolution-service `src/main/resources/application.yml:101-135` (subscriptions: CL_CONNECTION_DEACTIVATED, REALLOCATION_INITIATED, CAEO_ACCESS_STATE_CHANGED, swap and shifting events; no CL_DEACTIVATION_INITIATED); `application/impl/InboundEventProcessingServiceImpl.java:93-145` (SHIFTING → UNRESOLVABLE/CONNECTION_INACTIVE, close tasks, SRS_SHIFTING_COMPLAINT_TERMINAL), `288-306` (CAEO_ACCESS_STATE_CHANGED only logs); csp-tas-service `src/main/resources/application.yml:612-645` (restore module: no CL_DEACTIVATION_INITIATED; SRS_SHIFTING_COMPLAINT_TERMINAL at 643-645), `219-221`, `725-727` (install and recharge do subscribe); CL `application/impl/InboundEventProcessingServiceImpl.java:716-736` (→ PENDING_DEACTIVATION, emits ClDeactivationInitiated), `890-892` (DEACTIVATION_COMPLETE requires TIMEOUT_P77); `ACS/application/impl/InboundEventProcessingServiceImpl.java:62-69` (only guard: DEPLOYED) |
| ISS-NBREC-183 | `ACS/application/impl/CustodyStateServiceImpl.java:626-660` (select by status and start date only; LOST/RETRIEVAL_TIMEOUT, SYSTEM actor), `1042-1055` (accept-customer-return sets initiator SYSTEM); `COMP/application/impl/CompensationEventProcessingServiceImpl.java:1161-1193` (RETRIEVAL_TIMEOUT → CUSTODY_LOSS age band); `COMP/domain/service/CustodyLossPricingCalculator.java:57` (max(full cost × rate, floor)); wiom-csp-app `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1102-1104, 1214-1216, 2770-2792`; `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/viewmodel/NetBoxViewModel.kt:1895-1912` (agent-visit sheet loads RETRIEVAL_PENDING) |
| ISS-NBREC-184 | wiom-csp-app `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1102-1104` (detail.banner.retrievalPending.subtitle), `1214-1216` (detail.guidance.retrievalPending), `2770-2792` (netbox.v2.sectionAgentVisit, agentVisit.sheet.*); `feature/netbox/.../viewmodel/NetBoxViewModel.kt:1895-1912`; keys used in `feature/netbox/.../ui/NetBoxStateBanner.kt`, `DeviceDetailScreen.kt`, `ui/components/AgentVisitSheet.kt`; `ACS/application/impl/CustodyStateServiceImpl.java:478-505` (returner inference; THREEPL_ANOMALY unless from LOST), `455-467` (episode-close disposition by returner); `ACS/api/dto/ConfirmReturnRequest.java:13` ('3PL' → RETURNED_BY_3PL/LOST); inventory-service `application/constants/AppConstants.java:7-8`; `application/services/impl/PyropsServiceImpl.java:102-112` |
| ISS-NBREC-185 | `NB/application/impl/InboundEventProcessingServiceImpl.java:130` (locality or 'UNKNOWN'); `NB/infrastructure/adapter/HttpCustomerEnrichmentAdapter.java:56-73` (locality = CL zone_id); `GW/common/CapacityZoneIds.java:55-63` (all digits, ≤ 7); `GW/feed/service/HomeFeedService.java:165-190` (id unchanged when unresolved; "TAS has to add the field — the gateway must not derive it"; row counts); wiom-csp-app `feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt:88-99, 387-391`; `feature/home/.../viewmodel/HomeViewModel.kt:6543-6550` (GAP A2-G03 blank locality), `5656-5667` (candidates-API fallback) |
| ISS-NBREC-186 | Technician-App `feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NbrecOcrViewModel.kt:52-54` (deviceId nullable), `92-98` (result discarded; Success set; deviceId ?: taskId); `.../netbox/data/repository/RealNbrecRepository.kt:100-123` (only 403/409 rethrown); `.../netbox/NbrecOcrScanScreen.kt:129-136` (Bitmap.createBitmap(1,1)); `.../netbox/scanner/DeviceIdAnalyzer.kt:20, 58, 105` (null expected id accepts any match); `.../netbox/NetboxDrilldownScreen.kt:212-216, 327`; `app/src/main/java/com/wiom/technician/navigation/TechnicianNavHost.kt:98, 121-128, 511-514, 569-581` (live route, deviceId optional); `NB/application/impl/CandidateCommandServiceImpl.java:189-197` (device mismatch IllegalArgumentException); csp-tas-service `install/api/GlobalExceptionHandler.java:31, 157-161` (unscoped advice → 400) |
| ISS-NBREC-187 | `ACS/application/impl/ProvisioningEngineImpl.java:91-127`; `ACS/infrastructure/persistence/NetboxCustodyRepository.java:290-296` (IDLE, CUSTODIED per type); `ACS/domain/service/StockGapCalculator.java:17-27`; csp-asset-custody-service `src/main/resources/application-prod.yml:44-55` (go-live 2026-07-16, max-lookback-days 30, target-buffer-days 15, max-order-quantity 20/20, free-device-threshold 10/10); `ACS/application/impl/InboundEventProcessingServiceImpl.java:925-935` (CUSTOMER_RECOVERY_PENDING → IDLE on recovery confirm) |
| ISS-NBREC-188 | `PS/application/impl/InboundEventProcessingServiceImpl.java:347-361` (S5: tranche 2 refund of full balance, then completeExit); `PS/application/impl/WalletServiceImpl.java:1454-1494` (wallet CLOSED, ExitCompleted published); csp-payment-settlement-service `src/main/resources/application.yml:71`; csp-asset-custody-service `src/main/resources/application.yml:123-128` (subscribes EXIT_COMPLETED and EXIT_STAGE_CHANGED); `ACS/application/impl/InboundEventProcessingServiceImpl.java:193-213` (EXIT_COMPLETED → write-off of every RETRIEVAL_PENDING), `324-367` (S5 fan-out over active Netboxes, skips only no-legal-edge), `122-190` (reallocation path, no producer); `ACS/infrastructure/persistence/NetboxCustodyRepository.java:35-36` (active = not RETURNED/DAMAGED/LOST/WRITTEN_OFF); `ACS/domain/service/NetboxCustodyStateMachine.java:52-57` (DEPLOYED → RETRIEVAL_PENDING legal); Demand Allocation `application/impl/InboundEventProcessingServiceImpl.java:203-229`; no Java producer of REALLOCATION_INITIATED under `csp-os-yaml/services` (revision 2 check) |
| ISS-NBREC-189 | csp-exit-service `src/main/java/io/wiom/csp/exit/application/impl/ExitServiceImpl.java:731-744` (handleExitCompleted ignores residual), `580-599` (financial status derivation), `452-459` (re-entry guard call); `.../domain/event/inbound/ExitCompletedEvent.java:15-21` (exitFinancialStatus, residualAmount carried); `.../infrastructure/persistence/ExitRecordEntity.java:104-105` (residualDue; no writer in src/main); `.../domain/service/ExitGuards.java:105-108`; `src/main/resources/db/migration/V2__create_exit_records_table.sql:28` |
| ISS-NBREC-190 | csp-exit-service `.../application/impl/ExitServiceImpl.java:219-255` (EXIT_RELEASE filter; only RESOLVED writer at 239), `559` (custodyStatus PENDING), `393-407` (P36 forced closure), `622-640` (S5 gate), `580-599` (forced → WRITTEN_OFF when residualDue null); `.../domain/event/inbound/CustodyConfirmedEvent.java:10-23` (expects custodyType); `src/main/resources/application.yml:112`; `.../application/impl/ExitTimerSweepService.java:35, 85`; `.../api/InternalTaskController.java:88`; `ACS/domain/event/outbound/CustodyConfirmed.java:14-21` (no custody type); `ACS/application/impl/CustodyStateServiceImpl.java:2123-2153` (emitted only when no non-terminal Netbox); grep of csp-os-yaml for EXIT_RELEASE: only csp-exit-service |
| ISS-NBREC-191 | `GW/netbox/service/NetboxFacadeService.java:1263-1268` (initiate-return: state pre-read, then initiateReturn, no comparison), `1484-1504` (report-condition DAMAGED → initiateReturn); `GW/netbox/client/AcsClient.java:56-63` (X-Csp-Id; "current holder → live row; past holder → own tenure; never-holder → 404"); `ACS/application/impl/CustodyStateServiceImpl.java:108-117` (current holder gets the live row; past holder gets its own episode), `119-120` (DEVICE_NOT_FOUND only for a never-holder), `277-305` (initiateReturn: no CSP check; initiator CSP; carry fee paused; audit, CUSTODY_STATE_CHANGED CSP_RETURN_INITIATED and DEVICE_RETURN_REQUESTED with caller cspId), `2163-2166` (lookup by device id only); `ACS/api/CustodyStateController.java:97-103`; `ACS/domain/service/NetboxCustodyStateMachine.java:45-61` (CUSTODIED, DEPLOYED, IDLE → RETRIEVAL_PENDING legal; CUSTOMER_RECOVERY_PENDING not); register text ISS-NBREC-21 before revision 3 |
| ISS-NBREC-192 | `NOTIF/translate/EventTranslator.java:56` (pickup_task_assigned → PICKUP_TASK_DRILLDOWN), `152` (pickup_task_created → PICKUP_TASK_DRILLDOWN), `292` (COMP_RECOVERY_PAYOUT_ISSUED → BELIEF_BREAK_PICKUP_50); wiom-csp-app `core/common/src/main/java/com/wiom/csp/core/common/notifications/CtPageName.kt:8, 25-59` (no pickup entry; "Unknown page_names fall back to HOME"); `feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:3468-3474` (install and restore only), `3530-3536` (belief-break "not yet implemented; staying on HOME"), `3538-3540` (else "Unknown page_name … staying on HOME"); `app/src/main/java/com/wiom/csp/MainActivity.kt:536-560` (page_name forwarded unchanged); `core/common/src/main/java/com/wiom/csp/core/common/navigation/DeepLinkRouter.kt:415-440` (`/task/netbox-recovery/{id}` → NETBOX_RECOVERY_TASK_DRILLDOWN; present in the pinned snapshot); `HomeViewModel.kt:3455` (openPage), whose else branch at `3538-3540` logs "Unknown page_name" for both PICKUP_TASK_DRILLDOWN and NETBOX_RECOVERY_TASK_DRILLDOWN; Technician-App `core/common/.../notifications/CtPageName.kt:25`, `app/.../navigation/TechnicianNavHost.kt:208`, `feature/home/.../FeedViewModel.kt:212` (PICKUP_TASK_DRILLDOWN handled) |
| ISS-NBREC-193 | `NOTIF/translate/EventTranslator.java:95, 146, 178` (siblings use createdAt), `166` (pickup uses recoveryPendingSince), `788-790` (null → now); `NOTIF/clevertap/model/CleverTapEventRecord.java:12-27` (ts); `NOTIF/inbound/EsNbrecCandidateCreated.java:8-23` (no created-at field); `NB/domain/event/outbound/EsNbrecCandidateCreated.java:9-26`; `NB/application/impl/InboundEventProcessingServiceImpl.java:110, 148, 157-166` (task createdAt = now; event carries e.recoveryPendingSince()) |
| ISS-NBREC-194 | `GW/netbox/client/ExitClient.java:23-32` (GET /exit/csp/{cspId}/status; onErrorResume → empty response); `GW/netbox/dto/upstream/ExitStatusResponse.java:9-17`; `GW/netbox/service/NetboxFacadeService.java:130, 256` (isExiting computed, never used), `1527, 1543-1544` (CSP_IN_EXIT gate); csp-exit-service `src/main/java/io/wiom/csp/exit/api/ExitController.java:23, 71-80` (exit_state = stage name or "NONE"); `.../infrastructure/persistence/ExitRecordRepository.java:21-22` (active = not S0/S6); `.../domain/model/ExitState.java:3-11` (S0..S6 only); `ACS/application/impl/InboundEventProcessingServiceImpl.java:326-332` (non-S5 stage: no action) |
| ISS-NBREC-195 | wiom-hub `src/api/customer.ts:434-445` (swapRouterDevice → BASE_URL_INVENTORY/api/v1/partners/{partnerId}/devices/swap); `src/containers/user-search/customer/customer-detail/CustomerInfo.tsx:462-480`; inventory-service `src/main/java/com/wiom/inventory/infra/controller/PartnerDeviceController.java:37, 64-69`; `.../application/services/DeviceSwapService.java:37-89` (same partner required; ChangeRouterDevice; device rows; audit; publish); `.../infra/clients/wiomRouter/InventoryClient.java:35-36`; `src/main/resources/db/migration/V28__create_swap_audit.sql:1-8`, `V29__alter_swap_audit.sql:2`; `src/main/resources/application.yml:205-207` (routing key inventory.device.swapped); customer-java `service/handler/CustomerFunctions.java:894-920`, `service/handler/UniversalMessageHandler.java:72-73`, `service/handler/CustomerSqsHandler.java:127-128`; grep of every snapshot repo: no consumer of inventory.device.swapped / INVENTORY_DEVICE_SWAPPED, and CUSTOMER_DEVICE_SWAPPED referenced only in customer-java |
| ISS-NBREC-196 | `ACS/application/impl/DeviceSwapSagaServiceImpl.java:62-66` (initiate runs in one transaction), `113-129` (REQUESTED saved), `135-139` (remote replace; failure → markFailed), `141-146` (→ PROVISIONAL), `149-155` (auto-confirm at exhaust cap), `324-332` (failActiveSwapForDevice), `349-395` (custody flip only at commit), `420-437` (markFailed: no rollback, no custody change); `ACS/application/impl/InboundEventProcessingServiceImpl.java:50-66` (fail swap before the DEPLOYED check); csp-asset-custody-service `src/main/resources/application-prod.yml:19, 30-31` (CALLBACK_SCHEDULER_ENABLED true; SWAP_EXHAUST_CAP PT20M); csp-support-resolution-service `src/main/java/io/wiom/csp/support_resolution/application/impl/DeviceSwapServiceImpl.java:303-325` (SWAP_FAILED clears old/new device ids and swap time; log and counter) |
| ISS-NBREC-197 | `ACS/application/impl/CustodyStateServiceImpl.java:1266-1269` (ownership before state), `1775-1810` (save flag; emit CROSS_CSP_FLAG_RAISED); csp-asset-custody-service `src/main/resources/db/migration/V39__create_cross_csp_flag_table.sql:1-26` ("Feeds the Wiom support review queue"); `ACS/infrastructure/persistence/CrossCspFlagRepository.java:9-15` (read methods declared; only save used, CustodyStateServiceImpl.java:1796); `src/main/resources/application.yml:107-109` (producer registration); grep of every snapshot repo (wiom-hub included) finds no other code reference |
| ISS-NBREC-198 | `GW/netbox/client/NetboxCompensationClient.java:43-53` (onErrorResume → defaults()); `GW/netbox/dto/upstream/LossValuationParamsResponse.java:26-38` (defaults(): 5000L, "default"); `GW/home/service/HomeFacadeService.java:156-162` (NETBOX_PICKUP uses it, no own error handling); `GW/home/service/NbrecRecoveryRewardEnricher.java:44-52`; `GW/netbox/service/NetboxFacadeService.java:939, 1205` (device-detail display uses recoveryPayoutAmountPaise) |
| ISS-NBREC-199 | `GW/netbox/service/NetboxFacadeService.java:939` (recoveryRewardDisplay on device detail), `1108-1123` (CRP deadline: TAS deadline only if CSP-actionable, else recoveryPendingSince + 30 days), `1188-1205` (CRP only; no deadline → shown); `GW/home/service/NbrecRecoveryRewardEnricher.java:44-52` (null when not actionable); wiom-csp-app `feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt:1034-1045`; `app/src/main/assets/netbox_labels_v1.2_hi_en.json:1182-1185` |
| ISS-NBREC-200 | csp-support-resolution-service `src/main/java/io/wiom/csp/support_resolution/application/impl/ComplaintServiceImpl.java:325-326` (caeoState = ENABLED, "v1 defaults to ENABLED"), `341-352` (BLOCKED branch unreachable), `354-362` (BLOCKED_BY_SUPPLY branch unreachable), `328-339` (REQUEST still redirects); `.../application/impl/InboundEventProcessingServiceImpl.java:286-306` (handler logs and records processed only) |

---

## Appendix B: Verification and evaluation record

### B.1 Run summary

| | |
|---|---|
| **Date** | 2026-10-01 |
| **Mode** | verify |
| **Verified against** | csp-os-yaml `main@13c9695a6` · CustomerApp-KOTLIN `main@6905e1155` · CSP app (wiom-csp-app) `development@8b27cdebe` · booking-service-java `main@0aa6793b9` · customer-java `main@6799ce2fc` · customer-profile-service `main@a4643b840` · inventory-service `main@bc0b020c9` · ivr-service `main@37723bf7b` · wiom-hub `main@3b7a4ec84` · Technician-App `main@da3d45530` · partner-slot `main@c525cef31` · payments-service `main@6fdd43387` · polygon `main@68e848c08` · message-orchestrator-service `main@630c1cad1` · tickets-service-net `main@abd00372c` |
| **Claims checked** | 642 |
| **Corrections** | 150 applied, each confirmed by two independent code checks · 1 rejected on second opinion |
| **Result** | **NOT PASSED.** The run stopped after 5 evaluation rounds (the rubric's limit) without a passing round. See B.5. |

### B.2 Known Issues Register: candidates

173 candidates were raised during verification. **167 were kept** (142 CONFIRMED-IN-CODE, 25 NEEDS-PROD-DATA) and **6 rejected**. The evaluation revisions added 27 more (B.4), so §17 holds **194** issues: 167 CONFIRMED-IN-CODE, 27 NEEDS-PROD-DATA.

| Rejected | Reason |
|---|---|
| ISS-NBREC-102 | The counting is real but nothing is mismatched: the copy says "overdue", not "pending", and is true for every member counted. A gap against a spec's bucket definition would be SPEC-ONLY, not a code defect. |
| ISS-NBREC-105 | The Technician app has the key, with its own copy, and renders it. The CSP-only text sits on a code path whose call is commented out. Nothing user-facing conflicts, and the candidate's UNKNOWN (Technician feed scoping) is answered by gateway code. |
| ISS-NBREC-138 | The key premise is false: Wiom Hub hides the whole panel for a CLOSED order (`NetBoxReturnRequests.tsx:290-298`), so the button does not show "whatever the order status". The remaining paths need a load failure or a direct API call plus passing the customer app gate. |
| ISS-NBREC-152 | Routing depends on subscriptions only, so a missing producer registration cannot cause silent delivery failure. The IVR wiring question is UNKNOWN from code and needs prod registry data. |
| ISS-NBREC-154 | The DND bypass is intended and documented in code. The missing default fails fast at startup by design (`@NotNull` plus an unresolved placeholder), so it cannot misbehave silently. The cutoff's prod value is a NEEDS-PROD-DATA question, recorded in "Do not compound". |
| ISS-NBREC-156 | A deliberate fail-fast with validation annotations and comments saying so; not a BUG. The open question is the prod values, which belongs in the parameter table (§12), not the register. |

### B.3 Evaluation rounds

Scored per `RUBRIC.md`: the figure per dimension is the **lowest** score across that round's 8 scenarios (0–3); a round passes only if every dimension is ≥ 2, there are no critical defects and no D7 below 2. Defect counts are file defects (doc-errors and doc-gaps); "prod-data" counts defects that only production data can close.

| Round | Mean | D1 | D2 | D3 | D4 | D5 | D6 | D7 | Critical | Major | Minor | Prod-data | Result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.55 | 2 | 2 | 2 | 3 | 2 | 2 | **1** | 0 | 19 | 22 | 1 | FAIL |
| 2 | 2.36 | **1** | 2 | **1** | 2 | **1** | 2 | **1** | **1** | 18 | 23 | 1 | FAIL |
| 3 | 2.61 | 2 | 3 | **1** | 2 | 2 | 2 | **1** | 0 | 17 | 20 | 4 | FAIL |
| 4 | 2.57 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 0 | 20 | 27 | 1 | FAIL |
| 5 | 2.46 | 2 | 2 | 2 | 2 | 2 | 2 | **1** | 0 | 11 | 21 | 2 | FAIL |

**Scenarios (8 per round, fresh each round):**

- **Round 1:** customer SD refund silence after handover, with no pickup proof; customer-initiated return from the customer app (slot or self-drop); pickup card vanishes after completion or report-unable, with no record or payout visibility; owner delegates pickups to Technicians and tracks them; field ops per-CSP view of open recoveries before they go LOST; speed-tiered recovery pay and a non-recovery consequence tied to the CSP Security Deposit; pickups raised against customers who recharged again; photo proof stuck in review or rejected without explanation.
- **Round 2:** customer verifies the collector at the door; in-city home move kept as a connection, not a churn; damaged or incomplete Netbox at pickup; locality-batched pickup list with address and a working phone number; pickup task reappears after a successful scan; Wiom Ops reassigns an ignored pickup to another CSP or an internal team; recovered Netboxes adding to carry fee and Netbox Risk Exposure; open recoveries left behind when a CSP exits.
- **Round 3:** self-drop customers get no receipt and are chased later; moved-out customer tells Wiom where the Netbox is now; no notification when a pickup becomes due; reopen a report-unable pickup when the customer calls back; Netbox at the home differs from the one on the task (earlier swap); per-city or seasonal recovery deadline; recovery amount shown differs from what is paid; show the CSP an unresolved service request before pickup.
- **Round 4:** customer away for weeks flags a return so the home is not treated as churned; returned customers still get expiry/recharge reminders and SD late-fee display; scan or photo upload lost to poor signal mid-pickup; reuse a recovered Netbox for a nearby install; Wiom Ops checks report-unable claims before closing; commission paid on confirmation but Netbox never reaches the warehouse; whether missed or late pickups affect quality standing or install allocation; collectors asking customers for cash.
- **Round 5:** new tenant keeps the Netbox already on the wall; churned customer returns as resume, not rebooking; customer SD deduction for missing adapter or cable, told to the customer upfront; pickups raised while the customer is still within plan or grace; owner bulk-returns recovered Netboxes and sees them leave their books; customer hands the Netbox to a Wiom office, which cannot close the pickup task; duplicate pickup tasks for one Netbox; CSP records an agreed future pickup date so the task is not marked late.

### B.4 Revisions between rounds

All edits were re-read in code at the refs above before they were written.

| After round | Defects addressed | Issues added | Issues amended |
|---|---|---|---|
| 1 | 41 (6 doc errors, 35 gaps) | ISS-NBREC-174 to 181 (8) | 13, 22, 27, 30, 41, 59, 63, 80, 90, 115, 118, 160, 167 |
| 2 | 42 (4 doc errors, 38 gaps) | ISS-NBREC-182 to 190 (9) | 11, 36, 37, 40, 41, 44, 52, 63, 81, 83, 122, 167, 181 |
| 3 | 37 (6 doc errors, 31 gaps) | ISS-NBREC-191 to 200 (10) | 10, 21, 58, 61, 78, 88, 89, 96, 111, 113, 116, 118, 147, 172 |

Open questions Q55–Q65 were added across revisions 2 and 3. Requested fixes that code did not support were narrowed or written as UNKNOWN rather than adopted.

### B.5 What still fails

- **D7 (no document-caused false beliefs) scored 1 in every round.** In each round at least one designer formed a material false belief that the file caused. This alone fails rounds 1, 4 and 5.
- **Round 5, the last round, leaves 32 open file defects** (11 major, 21 minor; 0 critical), 2 of them closable only with production data. They were not addressed in this file when the run stopped.
- The mean score did not trend up (2.55 → 2.36 → 2.61 → 2.57 → 2.46), and major defects stayed between 11 and 20 a round. Round 2 had the only critical defect and the only D1 and D5 scores below 2; D3 was below 2 in rounds 2 and 3.
- A passing round still needs every dimension ≥ 2, zero critical defects and D7 ≥ 2 across a fresh set of 8 scenarios. Many remaining uncertainties are NEEDS-PROD-DATA (27 register issues and the UNKNOWNs in §19) and no edit to this file can close them.

## Appendix C: Round-3 evaluation additions (verified 2026-10-01 against the pinned snapshot)

Each claim below was re-read in code before the cards were changed.

- **Exit wallet lifecycle.** S4 → `processExitSettlement`: wallet to SETTLING, `getAvailableBalance()` debited as `EXIT_TRANCHE_1_PAYOUT` (ledger only; comment "bank account lookup remains a future fetch") — csp-payment-settlement-service `application/impl/InboundEventProcessingServiceImpl.java:349-363`, `WalletServiceImpl.java:1403-1446`. S5 → tranche 2 `SETTLEMENT_RELEASE` deposit-ledger entry, then `completeExit` → CLOSED (`DepositServiceImpl.java:276-302`, `WalletServiceImpl.java:1456-1483`). Withdrawal and transfer call `guardWalletStateActive` (`WalletServiceImpl.java:288, 410`); the only `RazorpayPayoutService.executePayout` call is the withdrawal path (`:327`).
- **ISS-NBREC-232.** `applyCredit` (`WalletServiceImpl.java:781-858`) checks only amount > 0; `Wallet.allowsCredits()` (`domain/model/Wallet.java:121`) has no caller. Compensation issues the recovery payout with no exit gate (`CompensationEventProcessingServiceImpl.java:1007-1050`).
- **Exit abort.** `ExitGuards.isAbortable`: not B2 and stage < S4 (csp-exit-service `domain/service/ExitGuards.java:66-68`); `abortExit` applies both guards (`ExitServiceImpl.java:90-91`). Stage table: §3.4.
- **Finance adjustment batch credits.** CREDIT rows handled as governed wallet credits with a per-`program_ref` direction check; an unmigrated program_ref keeps wallet-credit behaviour (csp-compensation-service `AdhocAdjustmentServiceImpl.java:101-143`).
- **Report-condition.** Offered only for CUSTODIED, IDLE (with RETURN) and RETRIEVAL_PENDING (csp-gateway-service `ActionWindowBuilder.java:97-99`); CUSTOMER_RECOVERY_PENDING has no RETRIEVAL_PENDING edge (`NetboxCustodyStateMachine.java:65-69`). The CSP app opens mark-lost directly for IDLE, RETRIEVAL_PENDING, CUSTODIED; comment: "the state loses DAMAGED … the cost of the design and not an oversight", product decisions 2026-09-09 and 2026-09-15 (wiom-csp-app `feature/netbox/.../MarkLostEntry.kt:1-30`); the condition picker opens only when the mark-lost preview is unavailable (`DeviceDetailScreen.kt:191-198, 339-345`).
- **Legacy DAMAGED.** `ConditionClassification.DAMAGED` ("kept for backward-compatibility") moves custody to DAMAGED (`CustodyStateServiceImpl.java:594-601`) and hits Compensation's default "no charge" (`CompensationEventProcessingServiceImpl.java:1249-1258`).
- **Inventory defective flag.** `POST /devices/defective/acknowledge` sets `router_state: "defected"` (inventory-service `InventoryController.java:117-121`, `InventoryServiceImpl.java:360-388`); Hub caller commented out (wiom-hub `src/api/inventory.ts:134-137`).
- **Client failure telemetry.** CSP app `log.e(..., throwable)` on failed acknowledge (`NbrecRepository.kt:61-63`) and in `HomeViewModel.kt:1992, 2002, 3225`; `WiomCrashlyticsTree` (always planted, `WiomLogManager.kt:55-58`) calls `recordException`; collection on, user id = account id, custom keys `csp_name`, `build_type`, `flavor` (`WiomCspApplication.kt:290-304`, `AuthRepository.kt:183-184`). Technician app: same tree (`core/logging/.../WiomLogManager.kt:58`), `RealNbrecRepository.kt:43`. Gateway line: path, cspId, candidateId, message only (`home/client/NbrecClient.java:222`).
- **Delegate display.** `isSelf = assigneeType == "SELF"` (`CachingTaskRepository.kt:2613-2616`); start CTA only when self-assigned (`PickupDrilldownContent.kt:276-299`); overflow resolve on every non-RESOLVED NETBOX_PICKUP unless attempts exhausted (`TaskDrilldownScreen.kt:452-458`); gateway delegated states ignore the viewer (`NbrecStateSynthesizer.java:38-48`).
- **Failed assign keeps the morph (ISS-NBREC-235) and ISS-NBREC-211's held copy.** `originalTask` comes from `uiState.tasks`, which on the v2 feed (`HomeApiService.kt:34`) never holds grouped pickups (`HomeFeedService.java:383-389`); rollbacks are `if (originalTask != null)` (`HomeViewModel.kt:1957-2006`); start falls back to `_selectedTask` (`:3206-3207`).
- **Hub after automated approval (ISS-NBREC-234).** `TICKET_STATES` omits VERIFICATION_PENDING; APPROVED chip green (wiom-hub `netbox-pickup-tickets/helper.ts:27-62`); actions only when `verification_status === "PENDING"` (`NetboxPickupTicketDetail.tsx:318-319`); approve success/failure toasts (`NetboxPickupTickets.tsx:112-126`).
- **Install daily reminder.** Daily cron fan-out entry separate from one-shot reminders (`install/api/InternalTaskController.java:20-36`); fire time on the external cron rule (`application.yml:376-378`); empty state list disables (`InstallDayReminderServiceImpl.java:55-59`); per-CSP and per-executor summaries (`:66-72`); notification sends `install_day_executor_reminder` (`EventTranslator.java:442`). `AWS_SCHEDULER_ENABLED` gates one-shot schedules; install has `INSTALL_SCHEDULER_ENABLED` (`application.yml:450-453, 509-510`).
- **Assignment push recipient.** Any TEAM_MEMBER id, role looked up (csp-notification-service `InboundEventProcessingService.java:83-104`).
- **No standing consequence.** No NBREC/pickup/CUSTOMER_RECOVERY reference in csp-quality, enforcement, demand-allocation, capability-intervention, visibility or exit services (grep of `src/main`).
- **Kapture router-pickup resolutions.** Ticket Unresolved / Customer Recovered / Router Picked (tickets-service-net `Tickets/Models/Ticket.cs:158-170`); unresolved or unknown values reopen Kapture only (`KaptureTicketController.cs:1290-1297, 1333-1349`).
- **Terminal task immutability.** Closed states get empty trigger sets (`netbox_recovery/domain/service/CandidateStateMachine.java:82-116`).
