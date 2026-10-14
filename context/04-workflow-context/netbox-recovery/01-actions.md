# Netbox Recovery · Actions

**Status:** DRAFT · **As of:** 2026-10-07 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The front-end view: what each actor does on each interface, when it is offered, what it moves, and what the actor
is told. States and transitions are in [02-lifecycles.md](02-lifecycles.md).

## Customer

Interfaces: the customer app (Manage page, return page, UPI ID page, chat) and messages.

```mermaid
flowchart LR
  A[Customer app: ask for a return] --> B[Customer app: add or change the UPI ID]
  B --> W{Waits for collection}
  W --> C[Customer app: cancel the return]
  W --> CH[Chat: ask to cancel the pickup]
  W --> D[Customer app: recharge]
  W --> E[Customer app: check the refund]
  L[Messages: let the plan lapse] --> E
  E --> END([Refund paid, failed or lost])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Customer app: ask for a return (home pickup or self-drop, with a UPI ID) | The Manage row: a deposit, customer status active or grace period, and no open order. Chat actions open the return and UPI ID pages with no checks; the return-page link skips the deposit check | Customer security deposit order: (new) → CREATED, or an update of the open order; Legacy pickup record: (new) → OPEN; Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION; Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING | A confirmation, with no date or visit window. The summary before submitting shows deposit, charges and refund | The summary works out its own late charge and refund, so they can differ from what the order stores and pays. The customer is never told whether a CSP is coming. The customer backend reports the pickup from the legacy record, not the CSP's task, so it can read pending with no task behind it. Whether service stops before plan expiry is UNKNOWN | 1, 7 |
| Messages: let the plan lapse | Always | At the day-15 lapse check: Customer security deposit order: (new) → CREATED (deposit or migrated only), Legacy pickup record: (new) → OPEN, Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION | Messages quote the day-15 lapse check's date, and later the late fee and refund | The check acts unless the status reads paid when it fires. Nothing tells a self-drop customer that the order now reads home pickup, with the pickup charge back. On a CSP exit the customer is told nothing, and no order exists to refund through | 1, 7 |
| Customer app: add or change the UPI ID | Customer security deposit order: CREATED or ROUTER_PICKED_BUT_NO_UPI. Three entries (the chat bot's identifier action, the pickup summary's submit action, the WhereToSubmitRouter page) always send self-drop off | Customer security deposit order: ROUTER_PICKED_BUT_NO_UPI → PROCESSING; otherwise no state change, but a self-drop switch removes or adds back the pickup charge | The app checks the UPI ID with the payments service before sending | On a self-drop order, those three entries re-add the pickup charge, untold. A FAILED order takes no new UPI ID | 7 |
| Customer app: cancel the return | Customer security deposit order: CREATED, whatever the plan state | Plan running: Connection: PENDING_DEACTIVATION → ACTIVE (the staff cancel), Netbox custody: CUSTOMER_RECOVERY_PENDING → DEPLOYED, Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED, Customer security deposit order: CREATED → CLOSED, Legacy pickup record: OPEN → CLOSED. Plan ended: no state change; a cancel message | Success, always; the app clears its copy of the order status | On an ended plan the reply says cancelled and nothing moves; every lapse pickup has an ended plan. A failed cancel carries a failure flag the app ignores, so a CSP may still come | 5 |
| Chat: ask to cancel the pickup | The customer types it in chat | By customer state, not by any pickup record: active before expiry, a reassurance message; active with a pickup raised, a chat cancel-confirm flow; inactive after expiry, an inactive message; inactive with a pickup raised, a "recharge to cancel" message; removed, an inform message | A message | The chat answers an ended plan with "recharge to cancel", while Customer app: cancel the return answers "cancelled" and moves nothing | 5 |
| Customer app: recharge | Always, including while an order is open or waits for a UPI ID | Customer security deposit order: CREATED, PROCESSING, FAILED, SUCCESSFUL, ROUTER_PICKED_BUT_NO_UPI → CLOSED; Legacy pickup record: OPEN → CLOSED (retained, this NAS ID only); then the rescue chain: Connection: PENDING_DEACTIVATION → ACTIVE or PAUSED, Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED (a loss reversal request from LOST or WRITTEN_OFF), Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED, and Customer access moves with the landing | The plan is active | Nothing tells the customer that a refund owed is gone. If the rescue fails a gate, the pickup goes on while the records read retained. A plan on another connection leaves the old legacy record and pickup task open | 5, 7 |
| Customer app: check the refund | Always | No state change | Only the order's status and UPI ID flag: active or grace period by plan dates, with recharge and cancel, and no refund amount or date | The order holds the breakdown the app never shows. After a failed payout nothing tells the customer, and the chat view falls back to "net active". With the Netbox detached and no open order, the app says the refund is complete and refuses recharge, whether or not anything was paid | 7 |

## CSP owner

Interfaces: the CSP app (home screen, pickup list and detail, Connections list, scan, Netbox tab, wallet) and phone calls to the customer.

```mermaid
flowchart LR
  CL[CSP app: open the Connections list] --> P
  P[CSP app: open the pickup] --> S[CSP app: start]
  P --> N[CSP app: name a member]
  S --> K[CSP app: call the customer]
  K --> SC[CSP app: scan the Netbox]
  SC -->|match| OK([Recovered])
  SC -->|miss, need more help| PH[CSP app: send photos]
  K --> RU[CSP app: report unable]
  RU --> L([Netbox lost, ₹200])
  P --> AS[CSP app: accept a self-drop]
  P --> CS[CSP app: custody scan]
  OK --> ML[CSP app: mark as lost]
  ML --> L2([Netbox lost, Path A])
  OK --> R[CSP app: return this Netbox]
  R --> CR[CSP app: cancel the return]
  OK --> IN[CSP app: install on a new connection]
  W[CSP app: check the wallet] --> fin([Paid or charged])
  W --> DB[CSP app: open a deduction breakdown]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open the home screen | Always | No state change | The CSP's pickups as one Netbox pickup group, with a line counting them by what is due. Above the feed, while the Unified Attention Framework's task-banner switch is on (off by code default), one banner with "+N more": its overdue banner ("{count} tasks overdue", a warning, from one overdue item) and unseen-updates banner ("{count} unseen updates", above 10, code default) count pickups together with install and restore tasks; the third task banner counts ISP renewal tasks only. Tapping a counting banner opens the cards it counted; dismissing one hides it until the set it counted changes | The overdue banner counts a pickup only when its Pickup badge reads OVERDUE, which only TAS's overdue timer sets (armed only while TAS's scheduler flag is on, off by code default, and counted from task creation), while the group line also counts it overdue from its deadline. So the group can say pickups are overdue while the banner leaves them out, and an overdue banner on screen may be about install and restore tasks alone. No banner names pickups | 2 |
| CSP app: open the Connections list | Always, from the home strip | No state change | Every Connection: PENDING_DEACTIVATION under "Closing down — their net-box needs to be picked up". A row carries a pickup button only if TAS listed an open pickup task for its last connection and this CSP when the list loaded; other rows do nothing on tap | The subtitle shows for every closing connection whatever the Netbox and task say: after Pickup task: COMPLETED, CANCELLED or FAILED, or with no task at all (no linked DEPLOYED Netbox, never-installed connections). Because Connection: PENDING_DEACTIVATION outlasts a scan, a loss or a found-lost Netbox, the claim is often false. Tapping a button looks the open task up again; if it has closed since the list loaded, or the lookup fails, and the home feed has none, the app shows a message that no pickup was found for this connection | 1, 2, 8 |
| CSP app: open the pickup | Pickup task: PENDING_PICKUP, IN_PROGRESS or VERIFICATION_PENDING | No state change | One new-pickup push, with no deadline, unlike a restore push. The customer, place, deadline, reward line and a warning with the non-recovery value. The connection reads closing | The pickup appears only once TAS has a task; the task carries no start reason and no self-drop flag. The reward line shows only while the task is the CSP's to act on and before the deadline, so it also hides under photo review and after a final rejection, yet Compensation OS still pays after the deadline. The Netbox counts in the Outstanding Netbox Count while it waits and still counts in stock; nothing says recovering frees no ordering room. Overdue shows only from the badge, which no timer sets while TAS's scheduler is off. A called-off pickup leaves the list with no push, and every cancel reads alike | 1, 2, 5 |
| CSP app: start | Pickup task: PENDING_PICKUP (the app acknowledges only when its copy reads pending) | Pickup task: PENDING_PICKUP → IN_PROGRESS | The scan opens | Records no acting member | 2, 3 |
| CSP app: name a member | Pickup task: PENDING_PICKUP or IN_PROGRESS | Pickup task: PENDING_PICKUP → IN_PROGRESS when pending; otherwise no state change | The named member gets a push | The list offers every active member, any role (an Admin named this way: [Admin](#admin)). A Technician taken off hears nothing; taking it back sends no push | 2 |
| CSP app: call the customer | An open pickup | No state change: a masked call through IVR when the app's IVR flag is on and it holds an IVR PIN; otherwise the customer's real number from the CSP gateway | A call | Nothing tells the CSP whether the call hides its number; IVR can hand back the real number. Nothing tells the customer when the visit will be | 3 |
| CSP app: scan the Netbox | Pickup task: IN_PROGRESS; blocked after a final rejection | Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED; Photo check: NONE, PENDING, REJECTED → APPROVED; Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE | The success sheet, always with the app's built-in ₹50, before custody or Compensation OS acts. After each miss, a fail screen: scan again, or "Need more help?" | The amount is never Compensation OS's: the CSP gateway sends an empty commission for pickups, and the sheet shows ₹50 even after the reward line has hidden. The sheet shows success for any failure except a refusal for identity or state. A right Netbox with too few readable label words gets the same "try again" as a wrong one. The proof sent is a blank one-pixel image. Nothing tells the CSP or Technician about the customer's refund, and their completion does not release it | 3, 6 |
| CSP app: send photos | Pickup task: IN_PROGRESS with attempts below the cap, after "Need more help?" | Pickup task: IN_PROGRESS → VERIFICATION_PENDING; Photo check: NONE, REJECTED → PENDING | Someone is checking the photos, with no deadline | No sign when nothing checks them; no verdict is ever pushed. After a verifier approval the app shows the Netbox verified, with no payout or next action, while the task stays VERIFICATION_PENDING. A timer rejection shows like a reviewer's. On a delegated pickup the owner sees the Technician still working. After the final rejection the app says Wiom will follow up; nobody does, and only report unable is left | 4 |
| CSP app: report unable | Pickup task: PENDING_PICKUP or IN_PROGRESS; one of five reasons, optional text | Pickup task: PENDING_PICKUP, IN_PROGRESS → CANCELLED; Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST; Compensation OS prices Path B | The sheet shows the deduction when the server sends it, says Wiom will handle the pickup, and says the report went through before TAS answers | It is an immediate ₹200 loss for the recorded holder, which may be another CSP. No Wiom team takes over. Wiom Ops never sees the reason | 3, 6 |
| CSP app: accept a self-drop | Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF or RETRIEVAL_PENDING, found by Netbox identifier | Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → RETRIEVAL_PENDING | The Netbox is on its way back | Pays ₹0; the pickup task stays open until a warehouse return; nothing checks that the CSP holds the Netbox | 3, 8 |
| CSP app: custody scan | The resolve call finds Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF held by this CSP | Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE, then Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED; or Netbox custody: LOST, WRITTEN_OFF → IDLE, then CSP due: PENDING, SETTLED → REVERSED (from LOST only); what happens to the connection is on that lifecycle row | For a found lost Netbox, a push that a refund is scheduled | The push says scheduled even when the due goes to manual review. A Netbox bound to another CSP shows a support reference that nobody reads | 3, 6 |
| CSP app: mark as lost | Netbox custody: IDLE, CUSTODIED or RETRIEVAL_PENDING, on the Netbox detail | Netbox custody: IDLE, CUSTODIED, RETRIEVAL_PENDING, CUSTOMER_RECOVERY_PENDING → LOST (the route also accepts CUSTOMER_RECOVERY_PENDING, which the app does not offer); Compensation OS prices Path A on the declaring CSP | The Netbox reads lost | A CSP waiting for a collector can end the hand-back itself at the Path A price. TAS ignores this loss, so an open pickup task (after an accepted self-drop, say) stays open. The same flow's "damaged" option starts a CSP return instead | 6, 8 |
| CSP gateway: revert a loss | Netbox custody: LOST, before any deduction runs; the gateway offers it for every LOST Netbox | Netbox custody: LOST → IDLE or LOST → CUSTODIED, with a loss reversal request and no scan | — | No readable app calls it: the current CSP app sends "found it" to the custody scan. The route checks no permission | 6 |
| CSP app: return this Netbox | Netbox custody: IDLE or CUSTODIED | Netbox custody: IDLE, CUSTODIED → RETRIEVAL_PENDING; Carry fee: WITHIN_THRESHOLD, EXEMPT, PENDING_CADENCE, CARRY_FEE_ACTIVE → PAUSED | Days left and a loss warning | Nothing tells the CSP whether or when a collector comes. The date shown is 7 days after the hand-back started (CSP gateway code default), not the loss date | 8 |
| CSP app: cancel the return | Netbox custody: RETRIEVAL_PENDING, started by a CSP | Netbox custody: RETRIEVAL_PENDING → IDLE or RETRIEVAL_PENDING → CUSTODIED; Carry fee: PAUSED → CARRY_FEE_ACTIVE (or the value held before) | The Netbox back in stock | — | 8 |
| CSP app: install on a new connection | The install form accepts Netbox custody: CUSTODIED, IDLE, CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF | On binding a Netbox under recovery: Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED; at install completion: Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED or IDLE, CUSTODIED → DEPLOYED | The cancelled pickup shows no next step | The Netbox stays CUSTOMER_RECOVERY_PENDING, with its loss clock running, until the install completes | 5, 8 |
| CSP app: open a deduction breakdown | From a deduction push, which carries the run's batch identifier and a link | No state change | One row per deducted Netbox, with its identifier and amount, in two lists: wallet deductions (Path A) and Security Deposit deductions headed "pickup failed" (Path B), with a total and, for the wallet, what was taken now and what carries to the next payment | Rows carry no pickup task, loss reason or date, so the CSP cannot tell which pickup, or which day, a charge came from | 6 |
| CSP app: check the wallet and dues | Always | No state change | Wallet credits; a payout push for the pickup method only; one deduction push per path per collection run; a top-up request that comes again each date; at CSP exit: S5, an exit-stage push | Nothing says why a payout was ₹0. The upcoming-charge list shows only dues collecting on the next date; undated, held and never-collectable dues do not show. No push for a warehouse return or the payout it earns, and none for a reversal on the rescue or reinstall route. A Netbox in stock looks like any stock; nothing says it uses ordering room and can start carry fee. At exit the Netboxes read as plain returns while the write-off can follow on the same event | 6, 8 |

## Admin

Interfaces: the CSP app, as the owner (Manager and Manager Plus).

```mermaid
flowchart LR
  A[CSP app: every owner action] --> B([Moves the owner's records and money])
  C[CSP app: work a pickup named to an Admin] --> D([Reads as someone else's])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: every owner action | As for the CSP owner | As for the CSP owner | As for the CSP owner, including the new-pickup push | Every charge and payout lands on the CSP; no money record names the member who acted | 2, 3 |
| CSP app: work a pickup named to an Admin | Pickup task: PENDING_PICKUP or IN_PROGRESS, named to the Admin | As for the CSP owner | The pickup reads as someone else's, even to that Admin; only the overflow "resolve" starts it | The CSP app treats only the CSP itself as "self", so the Admin's own pickup looks delegated. On a delegated pickup the app hides report unable; the Change link still shows, and hides only once the pickup reads overdue | 2, 3 |

## Technician

Interfaces: the Technician App, for pickups named to them.

```mermaid
flowchart LR
  A[Technician App: see named pickups] --> B[Technician App: start]
  B --> C[Technician App: scan the Netbox]
  C -->|miss, need more help| D[Technician App: send photos]
  B --> E[Technician App: report unable]
  F[Technician App: install on a new connection]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Technician App: see named pickups | A pickup named to them | No state change | A push on naming; only pickups named to them | Nothing before naming; taken off, the Technician hears nothing | 1, 2 |
| Technician App: start | Pickup task: PENDING_PICKUP | Pickup task: PENDING_PICKUP → IN_PROGRESS | The scan | — | 3 |
| Technician App: scan the Netbox | Pickup task: IN_PROGRESS; still offered after a final rejection | As for CSP app: scan the Netbox | A success sheet with no amount. After each miss, a fail screen: scan again, or "Need more help?" | The app keeps its own copy of the label check and attempt timing. It shows success on a failed scan, and keeps no real image | 3 |
| Technician App: send photos | As for the CSP | As for the CSP | Someone is checking; after a verifier approval, recovery complete | The task is still VERIFICATION_PENDING after that approval | 4 |
| Technician App: report unable | Pickup task: PENDING_PICKUP or IN_PROGRESS | As for CSP app: report unable | No amount | Compensation OS charges the CSP ₹200, and nothing asks the owner first | 3 |
| Technician App: install on a new connection | The install form accepts Netbox custody: CUSTODIED or IDLE only | As for the CSP's install | A Netbox under recovery is refused as already in use | — | 5 |

## Wiom Ops user

Interfaces: Wiom Hub (Netbox Pickup Tickets list and photo review, the older Pickup Tickets screen, Asset Ledger, Blocked pickup correction).

```mermaid
flowchart LR
  L[Wiom Hub: browse pickups] --> ap[Wiom Hub: approve photos]
  OL[Wiom Hub: approve on Pickup Tickets] --> lg([Legacy chain only])
  L --> RJ[Wiom Hub: reject photos]
  AL[Wiom Hub: browse the Asset Ledger] --> ml[Wiom Hub: mark lost]
  BP[Wiom Hub: Blocked pickup correction] --> T([A new pickup task])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: browse pickups | Always | No state change | Pickups by Netbox, CSP, date added, state and photo status; newest first, with attempts and the latest two photos | No pending filter, deadline, named member, customer, address or capture place. No alert when photos arrive; no report-unable reason; no queue. No tool reassigns, takes over or calls off a pickup | 2, 4, 5 |
| Wiom Hub: approve photos | Photo check: PENDING | Pickup task: VERIFICATION_PENDING → COMPLETED; Photo check: PENDING → APPROVED; Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE | The pickup reads approved | After a verifier approval the Hub shows approved and offers no decision, while the task stays VERIFICATION_PENDING. The approval reaches TAS with no user identity, and TAS records no approver | 4 |
| Wiom Hub: reject photos | Photo check: PENDING; a reason | Pickup task: VERIFICATION_PENDING → IN_PROGRESS; Photo check: PENDING → REJECTED | The pickup reads rejected | The buttons are hidden on screen only; no route checks a permission | 4 |
| Wiom Hub: approve on Pickup Tickets | Legacy photo check: PENDING, on the older Pickup Tickets screen | Legacy photo check: PENDING → APPROVED; the verdict goes to the legacy task service | The row reads approved | A second "approved" on a different record: nothing moves the pickup task or custody, so the TAS task stays open. Whether it ends in a close with resolution picked, releasing the refund and removing the account, is UNKNOWN. The screen shows the customer's mobile; no approver is recorded | 4, 7 |
| Wiom Hub: reject on Pickup Tickets | Legacy photo check: PENDING | Legacy photo check: PENDING → REJECTED; a force-close to the legacy task service at the attempt cap | The row reads rejected | As above: the TAS task does not move | 4 |
| Wiom Hub: Blocked pickup correction | Netbox custody: LOST or WRITTEN_OFF; check, then confirm | Netbox custody: LOST, WRITTEN_OFF → CUSTOMER_RECOVERY_PENDING; Pickup task: (new) → PENDING_PICKUP | The eligibility result | Asset Custody OS records the operator the Hub sends, unchecked. The first loss charge stays | 2 |
| Wiom Hub: browse the Asset Ledger | Always | No state change | Custody state, days in state and loss reason | No anomaly flags, collection visits or dropped returns | 8 |
| Wiom Hub: mark lost | The Hub offers it for Netbox custody: IDLE, CUSTODIED or RETRIEVAL_PENDING | Netbox custody: IDLE, CUSTODIED, RETRIEVAL_PENDING, CUSTOMER_RECOVERY_PENDING → LOST; Compensation OS prices Path A | A Path A quote, or a manual-review notice when the Netbox type or commission date is missing | No queue sits behind the manual-review notice. The operator is a header the caller sets | 6 |

## Wiom CX team

Interfaces: Kapture.

```mermaid
flowchart LR
  A[Kapture: resolve as picked] --> R([Refund released])
  B[Kapture: resolve as retained] --> N([Nothing released])
  C[Kapture: reopen]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Kapture: resolve as picked | Legacy pickup record: OPEN | Legacy pickup record: OPEN → CLOSED (resolution picked), then the customer backend's release: Customer security deposit order: CREATED → PROCESSING or CREATED → ROUTER_PICKED_BUT_NO_UPI; the legacy task is removed | The case closed | Only the legacy record shows; nothing checks custody. The record stores a fixed system identifier, not the user. The Legacy photo check row stays PENDING and can still be approved on Wiom Hub | 7 |
| Kapture: resolve as retained | Legacy pickup record: OPEN | Legacy pickup record: OPEN → CLOSED (resolution retained); the legacy task is removed | The case closed | Nothing is released. The Legacy photo check row stays PENDING and can still be approved on Wiom Hub | 7 |
| Kapture: reopen | Legacy pickup record: CLOSED | Legacy pickup record: CLOSED → OPEN | The case open | No other record moves | 5 |

## Wiom Hub user with customer permissions

Interfaces: Wiom Hub's customer detail (team UNKNOWN).

```mermaid
flowchart LR
  A[Wiom Hub: see refund details] --> B[Wiom Hub: waive the late fee]
  A --> C[Wiom Hub: send a UPI ID reminder]
  D[Wiom Hub: approve a customer exit]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: see refund details | Always | No state change | Refund amounts and UPI ID status; the legacy pickup record's status, "CSP collected Net-box" yes or no and the collection date; on a CLOSED order, "Status closed — Customer has already recharged" | The collected flag and that status come from the legacy chain (the legacy task service's record), not from the pickup task or custody, so they can disagree with both | 7 |
| Wiom Hub: waive the late fee | Customer security deposit order: CREATED or ROUTER_PICKED_BUT_NO_UPI; once per order | No state change: the late fee goes to ₹0 | The fee waived | Only the screen checks permission; the order records the reason, not who waived | 7 |
| Wiom Hub: send a UPI ID reminder | No UPI ID on the order | No state change: a message | The reminder sent | Only the screen checks permission | 7 |
| Wiom Hub: approve a customer exit | Always | No state change in this workflow: the customer is archived and the Netbox freed in the Netbox remote service | A warning to collect the Netbox first | No check backs the warning; approval starts no recovery | 1 |

## Wiom Finance team

Interfaces: none in code.

```mermaid
flowchart LR
  A[No tool: work a parked due] --> B([Corrected by hand])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| No tool: work a parked due | CSP due: MANUAL_REVIEW_REQUIRED | No state change: no code moves a due out of manual review; the adjustment batch corrects money by hand | Nothing alerts the team | — | 6 |

## Collector and warehouse

Interfaces: the inventory system at the warehouse.

```mermaid
flowchart LR
  A[Inventory system: log a return by CSP] --> R([Netbox returned])
  B[Inventory system: log a return by third party] --> R
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Inventory system: log a return by CSP | Any Netbox handed in | Netbox custody: RETRIEVAL_PENDING, CUSTOMER_RECOVERY_PENDING, IDLE, LOST, WRITTEN_OFF, DEPLOYED, CUSTODIED → RETURNED; Connection: PENDING_DEACTIVATION → DEACTIVATED; raises the CSP's eligible stock limit | The batch marked in the warehouse | No custody state shows. Who collects, and from where, is UNKNOWN. A return of a Netbox on a live connection ends it, and nothing tells the customer | 8 |
| Inventory system: log a return by third party | Any Netbox handed in | As above, plus a loss logged against the CSP; the custody episode closes as lost | As above | This choice alone decides the payout, the disposition and the loss log; a Wiom agent's handover may be logged this way | 8 |
