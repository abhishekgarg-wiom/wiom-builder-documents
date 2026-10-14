# Netbox Recovery · Actions

**Status:** DRAFT · **As of:** 2026-10-14 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The front-end view: what each actor does on each interface, when the interface offers it, what it moves, and what
the actor hears. States and transitions are in [02-lifecycles.md](02-lifecycles.md). The interface inventory lists
every screen, sheet and Wiom Hub page that holds this workflow's words, and ends each as one of the rows below or as
"not design-level" with its reason. This folder read the CSP app at its development branch; production builds from
its master branch.

## Customer

Interfaces: the customer app (the chat's Manage menu, the return-method page, the pickup summary, the UPI ID page,
the chat and its banner) and messages.

```mermaid
flowchart LR
  A[Customer app: ask for a return] --> B[Customer app: add or change the UPI ID]
  S[Customer app: open the pickup summary] --> B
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
| Customer app: ask for a return | The Manage menu's return row: a deposit above ₹0, customer status active or grace period status, and no open order (the order lookup decides, not the status; an order in processing, paid or waiting for a UPI ID shows neither return nor cancel). The row also needs the recovery-info flag, which counts as yes when that lookup fails. Chat buttons open the return-method page with no checks; a "return box" app link opens it only while the status reads active or grace period status and no pickup record exists. The grace period status never ends once the plan has expired with the Netbox attached, so with no order or a closed one the return row stays offered long after the grace period (ISS-RECHARGE-29 (High)) | Customer security deposit order: (new) → CREATED, or an update of the open order; Legacy pickup record: (new) → OPEN; Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION; Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING | The return-method page: self-drop, showing the deposit and "Full security refund" (or reward wording for a migrated customer), or home pickup. Either leads to the UPI ID page; the customer profile service writes the order when the app saves the UPI ID. Then a success tick and back to chat, with no date or visit window | Self-drop copy sends the customer to "a Wiom Care Center", which is the CSP's address, and promises a full refund that the late fee can cut. If the deposit lookup fails, the page shows ₹0 with no error. The customer is never told whether a CSP is coming. The customer backend reports the pickup from the legacy record, not the CSP's task, so it can read pending with no task behind it. Whether service stops before plan expiry is UNKNOWN | 1, 7 |
| Customer app: open the pickup summary | A chat message carries its button; no other screen opens the summary | No state change | Deposit, a late-return line (shown only when above ₹0), the pickup charge and the refund; "Refund as soon as Net-Box is returned"; one button to the UPI ID page | The summary works out its own late charge and refund, so they can differ from what the order stores and pays (ISS-NBREC-86 (High)). Its button sends self-drop off. The refund is released only by a close with resolution picked, not by the Netbox coming back ([step 7](steps/07-customer-refund.md)) | 7 |
| Messages: let the plan lapse | Always | At the day-15 lapse check: Customer security deposit order: (new) → CREATED (deposit or migrated only), Legacy pickup record: (new) → OPEN, Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION | Messages quote the day-15 lapse check's date, and later the late fee and refund | The check acts unless the status reads paid when it fires. Nothing tells a self-drop customer that the order now reads home pickup, with the pickup charge back. On a CSP exit the customer is told nothing, and no order exists to refund through | 1, 7 |
| Customer app: add or change the UPI ID | Customer security deposit order: CREATED or ROUTER_PICKED_BUT_NO_UPI. Five entries open the UPI ID page: the return-method page (self-drop on or off as chosen); three that always send self-drop off (the chat's UPI ID button, the pickup summary's button, and a "where to submit" page that nothing opens); and an "add UPI ID" app link, handled when chat loads, which needs a deposit above ₹0, a pickup record and no UPI ID on file, and sets self-drop on whenever the customer status reads active or grace period status (ISS-NBREC-72 (Critical)) | Customer security deposit order: ROUTER_PICKED_BUT_NO_UPI → PROCESSING; otherwise no state change, but a self-drop switch removes or adds back the pickup charge | The app checks the UPI ID with the payments service, then saves it; a success tick the customer can't close, then chat | On a self-drop order, the chat and summary entries re-add the pickup charge, untold (ISS-NBREC-255 (High)). Any failure, of the check or of the save, reads "This UPI ID is invalid". A FAILED order takes no new UPI ID | 7 |
| Customer app: cancel the return | The Manage menu's cancel row while the order lookup reads an open order (Customer security deposit order: CREATED), whatever the plan state, behind a "Do you want to cancel the Net-Box return process?" dialog; or the chat's cancel button | Plan running: Connection: PENDING_DEACTIVATION → ACTIVE (the staff cancel), Netbox custody: CUSTOMER_RECOVERY_PENDING → DEPLOYED, Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED, Customer security deposit order: CREATED → CLOSED, Legacy pickup record: OPEN → CLOSED. Plan ended: no state change; a cancel message | Success: the app clears its copy of the order status and returns to chat. Only a failed call shows "Something went wrong, please try again" (Manage menu) or leaves the chat button live | On an ended plan the reply says cancelled and nothing moves; every lapse pickup has an ended plan. A refusal comes back as a normal reply with a failure flag the app never reads, so it shows success and a CSP may still come | 5 |
| Chat: ask to cancel the pickup | The customer types it in chat | By customer state, not by any pickup record: active before expiry, a reassurance message; active with a pickup raised, a chat cancel-confirm flow; inactive after expiry, an inactive message; inactive with a pickup raised, a "recharge to cancel" message; removed, an inform message | A message | The chat answers an ended plan with "recharge to cancel", while Customer app: cancel the return answers "cancelled" and moves nothing | 5 |
| Customer app: recharge | Always, including while an order is open or waits for a UPI ID | Customer security deposit order: CREATED, PROCESSING, FAILED, SUCCESSFUL, ROUTER_PICKED_BUT_NO_UPI → CLOSED; Legacy pickup record: OPEN → CLOSED (retained, this NAS ID only); then the rescue chain: Connection: PENDING_DEACTIVATION → ACTIVE or PAUSED, Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED (a loss reversal request from LOST or WRITTEN_OFF), Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED, and Customer access moves with the landing | The plan is active | Nothing tells the customer that a refund owed is gone. A bulk outage-compensation plan, given by staff without payment, runs the same activation and the same closes and rescue chain. If the rescue fails a gate, the pickup goes on while the records read retained. A plan on another connection leaves the old legacy record and pickup task open | 5, 7 |
| Customer app: check the refund | Always | No state change | The chat banner reads "Refund in process" while the customer status reads refund processing, and "Service suspended" once it reads completed; with an order open, chat reads internet inactive. The Manage menu drops both return rows once the refund reads completed. The order's status and UPI ID flag decide the rest: no refund amount or date | The order holds the breakdown the app never shows. A refused or failed payout request leaves the order open as if the refund had not started (ISS-NBREC-24 (High)). After a failed payout nothing tells the customer, and the chat view falls back to "net active". With the Netbox detached and no open order, the app says the refund is complete and refuses recharge, whether or not anything paid out | 7 |

## CSP owner

Interfaces: the CSP app (home screen and its pickup group, the pickup list, the pickup detail with its scan and
photo screens, the older pickup flow, the Connections list, the Netbox tab with each Netbox's detail and the custody
scan, earnings, the wallet) and phone calls to the customer.

```mermaid
flowchart LR
  H[CSP app: open the home screen] --> PL[CSP app: open the pickup list]
  CL[CSP app: open the Connections list] --> OF[CSP app: work a pickup in the older pickup flow]
  PL --> P[CSP app: open the pickup]
  P --> N[CSP app: name a member]
  P --> S[CSP app: start]
  P --> K[CSP app: call the customer]
  S --> SC[CSP app: scan the Netbox]
  SC -->|match| OK([Recovered])
  SC -->|miss, upload a photo| PH[CSP app: send photos]
  P --> RU[CSP app: report unable]
  RU --> L([Netbox lost, ₹200])
  NB[CSP app: open the Netbox tab] --> DD[CSP app: open a Netbox's detail]
  NB --> CS[CSP app: custody scan]
  DD --> CS
  DD --> OF
  OF --> AS[CSP app: accept a self-drop]
  DD --> ML[CSP app: mark as lost]
  ML --> L2([Netbox lost, Path A])
  DD --> R[CSP app: return this Netbox]
  R --> CR[CSP app: cancel the return]
  OK --> IN[CSP app: install on a new connection]
  W[CSP app: check the wallet and dues] --> fin([Paid or charged])
  W --> DB[CSP app: open a deduction breakdown]
  DN[CSP app: see the daily deduction notice] --> NB
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open the home screen | Always | No state change | Pickups never show one by one: the home screen holds them all in one Netbox pickup group, with a line counting them by what is due (when the gateway sends no group, the CSP app's own group card rotates between "nearing the deadline" and "yet to assign"). The CSP gateway never moves pickups to the archive. Above the feed, while the Unified Attention Framework's task-banner switch is on (off by code default), one banner with "+N more": its overdue banner ("{count} tasks overdue", a warning, from one overdue item) and unseen-updates banner ("{count} unseen updates", above 10, code default) count pickups together with install and restore tasks; the third task banner counts ISP renewal tasks only. Tapping a counting banner opens the cards it counted; dismissing one hides it until the set it counted changes | The overdue banner counts a pickup only when its Pickup badge reads OVERDUE, which only TAS's overdue timer sets (armed only while TAS's scheduler flag is on, off by code default, and counted from task creation), while the group line also counts it overdue from its deadline. So the group can say pickups are overdue while the banner leaves them out, and an overdue banner on screen may be about install and restore tasks alone. No banner names pickups | 2 |
| CSP app: open the pickup list | Tapping the pickup group | No state change | Every pickup in the server's order, with open ones counted in the title and closed ones kept as history; searchable by Netbox, connection or locality. A row opens the pickup | Where the list falls back to the gateway's older feed, a pickup under photo review can show the install task's "Claim ₹" line (ISS-NBREC-262 (Low)). Rows never say who a pickup is named to | 2 |
| CSP app: open the Connections list | Always, from the home strip | No state change | Every Connection: PENDING_DEACTIVATION under "Closing down — their net-box needs to be picked up". A row carries a pickup button only if TAS listed an open pickup task for its last connection and this CSP when the list loaded; other rows do nothing on tap. The button opens the pickup, whose start runs the older pickup flow | The subtitle shows for every closing connection whatever the Netbox and task say: after Pickup task: COMPLETED, CANCELLED or FAILED, or with no task at all (no linked DEPLOYED Netbox, never-installed connections). Because Connection: PENDING_DEACTIVATION outlasts a scan, a loss or a found-lost Netbox, the claim is often false. Tapping a button looks the open task up again; if it has closed since the list loaded, or the lookup fails, and the home feed has none, the app shows a message that no pickup was found for this connection | 1, 2, 8 |
| CSP app: open the pickup | Pickup task: PENDING_PICKUP, IN_PROGRESS or VERIFICATION_PENDING | No state change | One new-pickup push, with no deadline, unlike a restore push. A banner by state (pending, named to a member, in progress, rejected with the verifier's reason word for word, final rejection, photos submitted, verified, recovered, cancelled); the Netbox, customer, place with a map link, deadline, the reward line "Return the NetBox on time and get {amount} instantly" and the warning "If not returned, {amount} will be deducted from the security deposit", the same lines a Netbox's detail shows. The connection reads closing. An updates list, newest first |  The pickup appears only once TAS has a task; the task carries no start reason and no self-drop flag. The reward line shows only while the task is the CSP's to act on and before the deadline, so it also hides under photo review and after a final rejection, yet Compensation OS still pays after the deadline. The warning's amount is the non-recovery value, not the ₹200 Path B charge (ISS-NBREC-53 (Low)). The tries-left line is removed in code. The Netbox counts in the Outstanding Netbox Count while it waits and still counts in stock; nothing says recovering frees no ordering room. Overdue shows only from the badge, which no timer sets while TAS's scheduler is off. A called-off pickup leaves the list with no push, and every cancel reads alike. The updates list skips approval, completion, report unable, cancellation, loss and naming, and names the current assignee rather than who acted (ISS-NBREC-98 (Low)) | 1, 2, 5 |
| CSP app: start | "Start pickup" on a pickup the CSP has named to itself, or the overflow's "Resolve ticket" in every display state except resolved; neither once photo tries are spent. "Start pickup" first asks "Did you bring back the Net Box?" | Pickup task: PENDING_PICKUP → IN_PROGRESS. The app acknowledges unless the task's reason reads acknowledged or photo-rejected, whatever the state | The scan opens; after a rejection with tries left, photos open instead. A failed acknowledgement shows "Acknowledgment failed, try again" and opens nothing. Under photo review, or on a cancelled or failed pickup, the overflow item always gets that toast: TAS acknowledges only from Pickup task: PENDING_PICKUP (ISS-NBREC-266 (Low)) | Records no acting member. An unnamed pickup offers "Assign team", not "Start pickup", so taking it oneself means naming oneself first or using the overflow. The app asks whether the Netbox is already in hand before the visit, and acknowledges only then | 2, 3 |
| CSP app: name a member | Pickup task: PENDING_PICKUP or IN_PROGRESS: "Assign team" on an unnamed pickup, or the "Change" link | Pickup task: PENDING_PICKUP → IN_PROGRESS when pending; otherwise no state change | The list preselects the first member who is not the CSP itself; the named member gets a push. A failure rolls the card back with a toast | The list offers every active member, any role (an Admin named this way: [Admin](#admin)). A Technician taken off hears nothing; taking it back sends no push | 2 |
| CSP app: call the customer | An open pickup | No state change: a masked call through IVR when the app's IVR flag is on and it holds an IVR PIN; otherwise the customer's real number from the CSP gateway | A call | Nothing tells the CSP whether the call hides its number; IVR can hand back the real number. Nothing tells the customer when the visit will be | 3 |
| CSP app: scan the Netbox | After CSP app: start, while Pickup task: IN_PROGRESS; blocked once photo tries are spent | Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED; Photo check: NONE, PENDING, REJECTED → APPROVED; Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE | The camera reads the Netbox label in 7-second windows. On a match, the success sheet "NetBox pickup successful", always with the app's built-in ₹50, before custody or Compensation OS acts. After each miss, a fail sheet: scan again, or upload a Netbox photo. A refusal for identity or state sends the CSP back with no amount | The amount is never Compensation OS's: the CSP gateway sends an empty commission for pickups, and the sheet shows ₹50 even after the reward line has hidden. The sheet shows success for any failure except a refusal for identity or state (ISS-NBREC-181 (High)). A right Netbox with too few readable label words gets the same "try again" as a wrong one. The proof sent is a blank one-pixel image (ISS-NBREC-41 (High)). Nothing tells the CSP or Technician about the customer's refund, and their completion does not release it | 3, 6 |
| CSP app: send photos | Pickup task: IN_PROGRESS with attempts below the cap: after a missed scan ("Upload NetBox photo", then a how-to page), or straight away after a rejection with tries left | Pickup task: IN_PROGRESS → VERIFICATION_PENDING; Photo check: NONE, REJECTED → PENDING | A front photo, a back photo and a review; a retry shows the last rejection reason word for word. After the send, the pickup reads photos submitted, with no deadline. A refusal because tries are spent ends the screen with only "back to task" | No sign when nothing checks the photos; no verdict is ever pushed. After a verifier approval the app shows the Netbox verified, with no payout or next action, while the task stays VERIFICATION_PENDING. A timer rejection shows like a reviewer's. On a delegated pickup the owner sees the Technician still working. After the final rejection only report unable is left | 4 |
| CSP app: report unable | The pickup's overflow, "Return to wiom", while the app shows Pickup task: PENDING_PICKUP or IN_PROGRESS: not on a pickup named to a member, nor on one in progress whose badge reads overdue (ISS-NBREC-93 (Medium)); one of five reasons, with 3 to 200 characters of text for "other" | Pickup task: PENDING_PICKUP, IN_PROGRESS → CANCELLED; Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST; Compensation OS prices Path B | The sheet shows "{amount} will be deducted from security deposit if Netbox is not picked up" when the server sends the amount, and "Pickup ticket will be removed from you and Wiom will handle it". The toast "Information sent — this task has been closed" shows before TAS answers; a failure shows an error toast after it | It is an immediate ₹200 loss for the recorded holder, which may be another CSP. No Wiom team takes over (ISS-NBREC-05 (High)). Wiom Ops never sees the reason | 3, 6 |
| CSP app: work a pickup in the older pickup flow | A pickup opened from the Connections list's button (the app opens it as its older pickup family, whose start leads here); or the Netbox detail's "I have collected this NetBox" on a Netbox in Netbox custody: CUSTOMER_RECOVERY_PENDING | From the Connections door, through the same TAS routes: on a scan match, a recovery confirmation with the real frame, acknowledging first (Pickup task: PENDING_PICKUP, IN_PROGRESS → COMPLETED); otherwise a photo send (Pickup task: IN_PROGRESS → VERIFICATION_PENDING). From the Netbox-detail door, nothing until the flow ends, then CSP app: accept a self-drop | The customer, address, call and map; "Close ticket" asks "Did you bring back the Net Box?", then a scanner with 8-second attempts and, after the third miss, retry or help. The photo path adds two photos, a condition and adapter question, and a 4-digit code the phone makes up for the customer to enter. "Net Box pickup completed" shows while the send is still in flight. From the Netbox-detail door, which sends nothing, the photo path ends on a reward screen showing ₹50 "for successful pickup" | Its "completed" is a waiting screen; failed sends never show, and a refused scan confirmation drops the CSP into photos without saying why (ISS-NBREC-213 (High)). Nothing checks the 4-digit code. The Connections door skips the CSP app's photo-attempts guard; the Netbox-detail door pays nothing for a Netbox in hand (ISS-NBREC-44 (High)) | 3, 4 |
| CSP app: accept a self-drop | The Netbox detail of a Netbox in Netbox custody: CUSTOMER_RECOVERY_PENDING with a live pickup: "I have collected this NetBox", at the end of the older pickup flow. The route also accepts Netbox custody: LOST, WRITTEN_OFF and RETRIEVAL_PENDING, found by Netbox identifier. The walk-in screen for a customer who brings a Netbox in has no entry: both its callers are removed in code | Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → RETRIEVAL_PENDING | The app shows the Netbox in stock with "skip setup", until a refresh shows it on its way back | Pays ₹0; the pickup task stays open until a warehouse return (ISS-NBREC-09 (High)); nothing checks that the CSP holds the Netbox. The app runs it whatever the flow's own sends returned, and its failure shows nothing | 3, 8 |
| CSP app: custody scan | The Netbox tab's scan icon (after a one-time explainer), or "This NetBox is with me" or "I found it" on a Netbox's detail; the resolve call finds Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF held by this CSP. Reads come in 5-second windows; Asset Custody OS sets how many attempts a sitting allows | Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE, then Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED; or Netbox custody: LOST, WRITTEN_OFF → IDLE, then CSP due: PENDING, SETTLED → REVERSED (from LOST only); what happens to the connection is on that lifecycle row | A confirm sheet on the Netbox's detail: "Confirming closes the pickup and returns this NetBox to your stock", and a where-found note when the server asks. Success says the Netbox is in stock; for a found lost Netbox, "Wiom will verify {id} and return the deducted amount if it checks out", and a push picked by what Payment Settlement OS had collected: nothing collected yet, a push that the Netbox is recovered, with no amount; collected, a "refund scheduled" push naming the wallet (Path A) or the Security Deposit (Path B), with the amount; a written-off Netbox, no push. After the last attempt, only "Talk to Wiom support" | No Wiom check runs: Payment Settlement OS reverses at once, or parks the due in manual review, and the "refund scheduled" push goes out either way (ISS-NBREC-87 (High)). A Netbox bound to another CSP shows a support reference that nobody reads | 3, 6 |
| CSP app: open the Netbox tab | Always | No state change | The Netbox count and how many are deployed or held; three cards: carry fee ("Return netboxes"), missing Netboxes ("{amt} about to be deducted for {count} missing netboxes") and Netbox pickup ("{amt} about to be deducted for {count} netbox pickups not done"), each opening a list that leads to each Netbox's detail; money lines show only when the server allows pending deductions to be shown. A strip "Hand these {n} Netboxes to Wiom agent" lists the Netboxes in Netbox custody: RETRIEVAL_PENDING: "If not returned to the agent, they will be marked as lost and the amount will be deducted". The carry-fee list shows each Netbox's days or daily fee | Nothing schedules a visit or names a collector; the strip shows no days left per Netbox. A Netbox in stock looks like any stock; nothing says it uses ordering room and can start carry fee | 6, 8 |
| CSP app: open a Netbox's detail | Any Netbox, from the Netbox tab's lists, the pickup or a scan | No state change | A banner and guidance by custody state, with the actions the server allows. Netbox custody: CUSTOMER_RECOVERY_PENDING: "Recover by {deadline}", the pickup's reward and warning lines, "This NetBox is with me" and "I have collected this NetBox". Netbox custody: LOST through Path A: "I found it", with the deduction date and amount while it is still pending, then "Recovery has been deducted from your wallet" once collected. Netbox custody: LOST through Path B (a report unable or the loss sweep): "Netbox has been marked lost", "If the netbox is found, share its details with us. Once verified, your money will be refunded" and "I found it", with no amount, no date and no word of the Security Deposit, and never the settled wording. A history of state changes | The app holds Security Deposit copy for a failed pickup ("{amount} deducted from Security Deposit", "Nothing for you to do now…") but shows it only for the failed-pickup loss reason, which nothing writes, so a CSP charged ₹200 from its Security Deposit reads a wallet loss still pending (ISS-NBREC-264 (High)). Only the "reported lost" reason is put into words; every other history line shows the raw reason code. Compensation OS pays the recovery reward after the deadline too; nothing checks "on time" | 3, 6, 8 |
| CSP app: mark as lost | Netbox custody: IDLE or CUSTODIED ("Mark as Lost" opens the mark-lost sheet) and RETRIEVAL_PENDING (it opens a choice of damaged or lost), on the Netbox's detail | Netbox custody: IDLE, CUSTODIED, RETRIEVAL_PENDING, CUSTOMER_RECOVERY_PENDING → LOST (the route also accepts CUSTOMER_RECOVERY_PENDING, which the app does not offer); Compensation OS prices Path A on the declaring CSP | The sheet shows the Netbox, type, age, the deduction and its date, and a "?" age-band rate card; the sheet hides rows the server leaves out, and turns confirm off when the server says the Netbox can't be marked. Success: the Netbox reads lost | A CSP waiting for a collector can end the hand-back itself at the Path A price. TAS ignores this loss, so an open pickup task (after an accepted self-drop, say) stays open. The "damaged" choice starts a CSP return instead. A failed mark shows nothing (ISS-NBREC-263 (Low)) | 6, 8 |
| CSP gateway: revert a loss | Netbox custody: LOST, before any deduction runs; the gateway offers it for every LOST Netbox | Netbox custody: LOST → IDLE or LOST → CUSTODIED, with a loss reversal request and no scan | — | No readable app calls it: on a LOST Netbox the current CSP app shows "I found it", which runs the custody scan. The route checks no permission | 6 |
| CSP app: return this Netbox | Netbox custody: IDLE or CUSTODIED, "Return" on the Netbox's detail. A batch return of three or more has no live entry | Netbox custody: IDLE, CUSTODIED → RETRIEVAL_PENDING; Carry fee: WITHIN_THRESHOLD, EXEMPT, PENDING_CADENCE, CARRY_FEE_ACTIVE → PAUSED | Days left and a loss warning | Nothing tells the CSP whether or when a collector comes. The date shown is 7 days after the hand-back started (CSP gateway code default), not the loss date | 8 |
| CSP app: cancel the return | Netbox custody: RETRIEVAL_PENDING, started by a CSP: the overflow's "Cancel return" when the server offers it | Netbox custody: RETRIEVAL_PENDING → IDLE or RETRIEVAL_PENDING → CUSTODIED; Carry fee: PAUSED → CARRY_FEE_ACTIVE (or the value held before) | A preview first; confirm stays off until it loads. Its catch-up carry fee is always ₹0: Asset Custody OS returns zero units, since a cancel restarts carry fee from the next day. Then the Netbox back in stock, or "too late" with no retry | — | 8 |
| CSP app: install on a new connection | The install form accepts Netbox custody: CUSTODIED, IDLE, CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF | On binding a Netbox under recovery: Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED; at install completion: Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED or IDLE, CUSTODIED → DEPLOYED | The cancelled pickup shows no next step | The Netbox stays CUSTOMER_RECOVERY_PENDING, with its loss clock running, until the install completes | 5, 8 |
| CSP app: open a deduction breakdown | From a deduction push, which carries the run's batch identifier and a link | No state change | One row per deducted Netbox, with its identifier and amount, in two lists: wallet deductions (Path A) and Security Deposit deductions headed "pickup failed" (Path B), with a total and, for the wallet, what was taken now and what carries to the next payment. A link opens the matching list on the Netbox tab. An empty set shows an empty message, not "0 Netboxes" | Rows carry no pickup task, loss reason or date, so the CSP cannot tell which pickup, or which day, a charge came from | 6 |
| CSP app: see the daily deduction notice | Behind a remote flag, off by code default, so the main path shows no notice. With the flag on: the first app open each day, while the server allows pending deductions to be shown and some amount is above ₹0 | No state change | "Money will be deducted on {date}", with lines for carry fee, lost Netboxes and failed pickups, a total, and "Return the netboxes to Wiom today and save this money" | The carry-fee line is the app's own projection: a rate from remote config (₹2 a day, code default) times the Netboxes about to start carry fee, not a server figure | 6, 8 |
| CSP app: check the wallet and dues | Always | No state change | Wallet credits; earnings by month with a pickup count, the rate and the carry fee; a payout push for the pickup method only; one deduction push per path per collection run; a top-up request that comes again each date; at CSP exit: S5, an exit-stage push | Nothing says why a payout was ₹0. The upcoming-charge list shows only dues collecting on the next date; undated, held and never-collectable dues do not show. The deposit history shows money entries alone: its Netbox-credit list is removed in code. No push for a warehouse return or the payout it earns, and none for a reversal on the rescue or reinstall route. At exit the Netboxes read as plain returns while the write-off can follow on the same event | 6, 8 |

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
  O[Technician App: open a named pickup] --> B[Technician App: start]
  B --> C[Technician App: scan the Netbox]
  C -->|miss, need more help| D[Technician App: send photos]
  O -->|no way to give up| X([Stays open until the owner acts])
  F[Technician App: install on a new connection]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Technician App: open a named pickup | A pickup named to them, from the home feed or the push sent on naming | No state change | A banner by state, the Netbox, the start reason, the address with a map link, a call button with the IVR PIN, the deadline with its badge. A load failure shows the error text with no retry | Nothing before naming; taken off, the Technician hears nothing. No action lets the Technician give a pickup up in any state: the report-unable dialog never opens (ISS-NBREC-261 (Medium)) | 1, 2 |
| Technician App: start | Pickup task: PENDING_PICKUP | Pickup task: PENDING_PICKUP → IN_PROGRESS | "Complete pickup", which opens the scan | A failed acknowledgement is not shown; the screen reloads as if it worked | 3 |
| Technician App: scan the Netbox | Pickup task: IN_PROGRESS; still offered after a final rejection | As for CSP app: scan the Netbox | 7-second reads; a success sheet "NetBox pickup successful" with no amount. After each miss, a fail screen: scan again, or "Need more help?". A refusal for identity or state closes the scan silently | The app keeps its own copy of the label check and attempt timing. It shows success on a failed scan, and keeps no real image (ISS-NBREC-186 (High)) | 3 |
| Technician App: send photos | After "Need more help?" and a how-to page, or "Resubmit photos" after a rejection with tries left | As for CSP app: send photos | "Photo submitted", "Verification in progress — no action needed", then a two-page notice about the Technician's own pay, shared with install and restore. After a verifier approval, "pickup complete — nothing more to do" | The task is still VERIFICATION_PENDING after that approval | 4 |
| Technician App: install on a new connection | The install form accepts Netbox custody: CUSTODIED or IDLE only | As for the CSP's install | A Netbox under recovery is refused as already in use | — | 5 |

## Wiom Ops user

Interfaces: Wiom Hub ("Netbox Pickup Tickets" with its photo review, the older "Pickup Tickets" screen, "Asset
Ledger", and the Blocked pickup correction).

```mermaid
flowchart LR
  L[Wiom Hub: browse pickups] --> ap[Wiom Hub: approve photos]
  L --> RJ[Wiom Hub: reject photos]
  L --> BP[Wiom Hub: Blocked pickup correction]
  BP --> T([A new pickup task])
  OL[Wiom Hub: approve on Pickup Tickets] --> lg([Legacy chain only])
  OL2[Wiom Hub: reject on Pickup Tickets] --> lg
  AL[Wiom Hub: browse the Asset Ledger] --> ml[Wiom Hub: mark lost]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: browse pickups | Always | No state change | Pickups by Netbox, CSP, date added, state and photo status, with filters for CSP, Netbox, state and photo status; the detail shows attempts and the latest two photos | Its state filter lists in progress, completed, failed and cancelled, so a Wiom Ops user can find a pickup not yet acknowledged or under review by its photo status alone (ISS-NBREC-94 (Low)). No deadline, named member, customer, address or capture place. No alert when photos arrive; no report-unable reason; no queue. No tool reassigns, takes over or calls off a pickup | 2, 4, 5 |
| Wiom Hub: approve photos | Photo check: PENDING, on the pickup's detail; a confirm dialog | Pickup task: VERIFICATION_PENDING → COMPLETED; Photo check: PENDING → APPROVED; Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE | "Ticket {id} approved successfully!"; the pickup reads approved | After a verifier approval the Hub shows approved and offers no decision, while the task stays VERIFICATION_PENDING. The approval reaches TAS with no user identity, and TAS records no approver | 4 |
| Wiom Hub: reject photos | Photo check: PENDING; the Hub needs a reason | Pickup task: VERIFICATION_PENDING → IN_PROGRESS; Photo check: PENDING → REJECTED | "Ticket {id} rejected."; the pickup reads rejected | The buttons are hidden on screen only; no route checks a permission | 4 |
| Wiom Hub: approve on Pickup Tickets | Legacy photo check: PENDING, on the older "Pickup Tickets" screen (Netbox, its hardware address and serial number, attempts, both photos) | Legacy photo check: PENDING → APPROVED; the verdict goes to the legacy task service | The row reads approved | A second "approved" on a different record: nothing moves the pickup task or custody, so the TAS task stays open. Whether it ends in a close with resolution picked, releasing the refund and removing the account, is UNKNOWN (ISS-NBREC-259 (High)). Nothing records the approver | 4, 7 |
| Wiom Hub: reject on Pickup Tickets | Legacy photo check: PENDING; a reason | Legacy photo check: PENDING → REJECTED; a force-close to the legacy task service at the attempt cap | The row reads rejected, with the reason | As above: the TAS task does not move | 4 |
| Wiom Hub: Blocked pickup correction | "Raise Ticket" on the pickups list, for a Netbox in Netbox custody: LOST or WRITTEN_OFF; check, then confirm | Netbox custody: LOST, WRITTEN_OFF → CUSTOMER_RECOVERY_PENDING; Pickup task: (new) → PENDING_PICKUP | The check's result (eligible, or why not); after confirm, the Hub waits up to 30 seconds for the pickup task and then shows "Pickup task raised" | Asset Custody OS records the operator the Hub sends, unchecked. The first loss charge stays (ISS-NBREC-11 (Critical)). If the task takes longer, the wait stops with no message | 2 |
| Wiom Hub: browse the Asset Ledger | Always | No state change | Custody state, days in state, type, age, holder, and for a lost Netbox the loss reason and who marked it | No anomaly flags, collection visits or dropped returns. A failed load leaves the old rows on screen with no message | 8 |
| Wiom Hub: mark lost | The Hub offers it for Netbox custody: IDLE, CUSTODIED or RETRIEVAL_PENDING; the Hub needs a remark | Netbox custody: IDLE, CUSTODIED, RETRIEVAL_PENDING, CUSTOMER_RECOVERY_PENDING → LOST; Compensation OS prices Path A | A Path A quote, or a manual-review notice when the Netbox type or commission date is missing. "This cannot be undone." The Hub prices a stale quote again before confirm; a Netbox that moved meanwhile shows "This marking was not recorded". Success names the charge | No queue sits behind the manual-review notice. The operator is a header the caller sets | 6 |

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

Interfaces: Wiom Hub's customer detail with its "Net Box Return Requests" tab and its change-device action, and the
customer exit request (team UNKNOWN).

```mermaid
flowchart LR
  A[Wiom Hub: see refund details] --> B[Wiom Hub: waive the late fee]
  A --> C[Wiom Hub: send a UPI ID reminder]
  D[Wiom Hub: approve a customer exit]
  E[Wiom Hub: change the customer's Netbox]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: see refund details | Always | No state change | Refund amounts, whether a UPI ID is added and the refund status; the legacy pickup record's status, "CSP collected Net-box" yes or no and the collection date; on a CLOSED order, only "Net-box recovery (Status closed — Customer has already recharged)" | The collected flag and that status come from the legacy chain (the legacy task service's record), not from the pickup task or custody, so they can disagree with both. A refund released with no UPI ID (Customer security deposit order: ROUTER_PICKED_BUT_NO_UPI) reads "Not started", like an order not yet released. A failed lookup shows empty amounts with no other sign | 7 |
| Wiom Hub: waive the late fee | Customer security deposit order: CREATED or ROUTER_PICKED_BUT_NO_UPI with a late fee above ₹0; once per order; the Hub needs a reason | No state change: the late fee goes to ₹0 | The fee waived | Only the screen checks permission; the order records the reason, not who waived | 7 |
| Wiom Hub: send a UPI ID reminder | No UPI ID on the order; 12 hours apart, counted in the browser | No state change: a message | "UPI reminder sent" | Only the screen checks permission, and the 12-hour gap holds only in that browser | 7 |
| Wiom Hub: approve a customer exit | Always | No state change in this workflow: the customer backend archives the customer and frees the Netbox in the Netbox remote service | A warning to confirm the Netbox has been collected first | No check backs the warning; approval starts no recovery (ISS-NBREC-33 (High)) | 1 |
| Wiom Hub: change the customer's Netbox | A customer not archived, for a Hub user with the change-device permission; the Hub needs the old Netbox typed twice, the new one, a fault reason and a typed "yes" | No state change in this workflow: the inventory system has the Netbox remote service move the connection to the new Netbox, updates its own ledger and records the swap. Netbox custody does not move | A success message that the swap is done, and the refreshed customer detail | Asset Custody OS is never told: custody keeps the old Netbox DEPLOYED on the connection and the new one in the CSP's stock, so a later deactivation start sends the removed Netbox into recovery and the pickup names it (ISS-SERVICE-65 (Critical, service-task-to-resolution)). The inventory system checks only that both Netboxes belong to one CSP and the new one is not in transit. The swap's own home is service-task-to-resolution | 1 |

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
