# Recharge to ISP Renewal · Actions

**Status:** DRAFT · **As of:** 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The front-end view: what each actor does on each interface, when it is offered, what it moves, and what the actor
is told. States and transitions are in [02-lifecycles.md](02-lifecycles.md). The customer side and the CSP side never
see each other: nothing tells the customer whether the CSP renewed the ISP plan, and nothing tells the CSP that a
customer recharged.

## Customer

Interfaces: the customer app (chat home with its status banner, plans, bill, payment, My Rewards, My Coupons,
AutoPay, payment history), chat messages, pushes and text messages. Payment history shows the bill period of
every recharge, queued plans included, and the bill shows the new plan's dates; beyond those the app shows **no
current plan end, days left or grace countdown**. The live states it draws are the chat banner and, for customers with
a mandate, the AutoPay status and payment date.

```mermaid
flowchart LR
  B[Chat: read the status banner] --> P[Customer app: open plans]
  M[Messages: read reminders] --> P
  P --> BL[Customer app: pick a plan and see the bill]
  BL --> PAY[Customer app: pay online or by scan-to-pay code]
  PAY -->|success screen| DONE([Plan queued])
  DONE --> MR[Messages: read the recharge messages]
  MI[Messages: read the install messages]
  PAY -->|failed screen| RT[Customer app: retry payment]
  RT --> PAY
  RW[Customer app: redeem a reward] --> DONE
  AV[Customer app: view autopay] --> AP[Customer app: stop autopay]
  AP --> STOP([Mandate revoked])
  AP2[Customer app: restart autopay] --> ERR([Error])
  H[Customer app: view payment history]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Chat: read the status banner | Always, on the chat home | No state change. The app reads the customer backend's server status once when chat starts | "Live" before and on the expiry day; "Net inactive" with a recharge button from the day after expiry (server status grace) and when the Netbox is collected with no UPI ID; "Refund in process" for a refund-processing status the customer backend never returns; "Service suspended" once the deposit refund is done | Grace never ends on the server and is also its error answer. Raw deposit-order values, including those of an open return, show "Live". The success screen's return to chat reloads the status, which can still read grace if the plan is not made yet. Nothing on it reflects Customer access or the CSP's ISP renewal | 2, 5 |
| Messages: read reminders | Timeline event: ACTIVE at its fire time (pre-expiry, expiry-eve, expiry, post-expiry days 1, 2, 5, 8; PayG lapse days; due and overdue for long plans) | No state change | Chat messages and pushes written on the server; chat buttons open plans, coupons or rewards | The message text and buttons are not in any repo read (UNKNOWN). Pushes are dropped while the app is open. The plan-expiry analytics event never fires | 5 |
| Customer app: open plans | The banner's recharge button (grace, Netbox collected with no UPI ID); a chat button the server marked active; a plan-page push link (live, grace, Netbox collected with no UPI ID) | No state change. Opens the free-trial carousel first when PayG migration is offered (opening it assigns a coupon) | Plans from the plan recommendation (customer profile service), with an offer picker showing free days when a recharge offer is live | Once the service has ended the plan buttons send a "recharge not available" message instead | 2 |
| Customer app: pick a plan and see the bill | A plan picked | No state change | A bill with coupon or offer free days and a date range the app works out: from the current plan end if it is still ahead, else today | The created plan can differ: the app sends its own advance-pay flag, the offer strip adds free days the range leaves out, and a coupon chosen on My Coupons is not carried | 2 |
| Customer app: pay online or by scan-to-pay code | Bill total above ₹0 | A transaction at the legacy payment service carrying the plan, coupons, offer and autopay opt-in off. On capture, the customer backend makes plan rows: Timeline event: ACTIVE → INACTIVE then (new) → ACTIVE; Customer security deposit order: CREATED, PROCESSING, FAILED, SUCCESSFUL, ROUTER_PICKED_BUT_NO_UPI → CLOSED; Legacy ISP renewal task: (new) → TODO; Reward: (new) → CREDITED when an offer rode on it; then *recharge paid* to the CSP platform (step 4) | Processing; success three seconds after the payment kit says charged; otherwise up to 30 seconds of checks; at the 30 seconds, pending (a five-minute timer, then failed) only if the payment kit said authorizing, else failed; success shows the amount and "Plan: N days"; then the recharge messages (next row) | Success is shown before the server confirms and before any plan exists; "failed" can follow a payment that later lands. A recharge lost in the customer backend or on the way to the CSP platform is never shown | 2 |
| Messages: read the install messages | The first plan at install | No state change | A "Netbox configured" (or "Netbox ready") chat message from the booking service carrying the first plan's days, as free-plan days for the free-plan booking groups and no group, or as first-recharge days for every other group; and a payment-success text for ₹0 per plan slice with the plan's days and start date | Three tellers disagree: the Technician says "N days of net starting now", the text says a payment succeeded, and most groups' message counts first-recharge days. For grouped bookings the plan was activated against the booking's payment, so for them "paid" is closer to the truth | 1 |
| Messages: read the recharge messages | A captured payment, an autopay debit, a reward or offer plan | No state change | For every plan slice, a payment-success text (or an autopay one) with the amount, the plan's days and the slice's start date. For a captured payment only, a payment-success chat message with the new plan end and length, and a free-days message when an offer added days. For autopay, a reminder two days before, a debit-success message and text, or failure texts and messages after each failed attempt | The chat message goes out after plan processing returns, even when no plan was made; reward and booking-offer plans get the text but not the chat message. A three-month plan sends three texts. Message wording is not in the repos read | 2, 3 |
| Customer app: retry payment | The failed screen | A new transaction | The payment method screen again | Two payments can each make a plan | 2 |
| Customer app: redeem a reward | My Rewards: Reward: CREDITED, manual type, not past its date | Reward: CREDITED → REDEEMED; a free plan, which runs the recharge path (step 4) | Chat, where the server confirms | The celebration's day count is read from chat text | 2 |
| Customer app: view autopay | The Manage row (a mandate, plan not removed, opted in once) | No state change | Manage: "Autopay · Active" when the mandate copy reads ACTIVE and no cancel is queued. AutoPay screen: "Automatic payment date: …", the savings so far and a stop link; or a red "autopay service is stopped" (Unified Payments Interface autopay) banner when the mandate is REVOKED or a cancel is queued | The date is the plan end less 12 hours (or a stored next date, moved after failed attempts), not a scheduled debit: a customer on a plan shorter than 28 days, or whose notification failed three times, sees "Active" and a date for a debit that never runs. An EXPIRED mandate shows neither active nor stopped | 3 |
| Customer app: stop autopay | The AutoPay row (a mandate, plan not removed, opted in once) and Autopay mandate: ACTIVE, not already cancelling | Autopay mandate: ACTIVE → REVOKED | A warning that the autopay discount will be lost, a reason screen, then "Auto-Pay has been stopped"; the AutoPay screen then shows the app's own "cancel scheduled" state with a restart button | Shown even when the customer backend answered with a failure, so debits can continue. On success the customer backend revoked at once, so the "cancel scheduled" state is the app's own | 3 |
| Customer app: restart autopay | The app's "cancel scheduled" display | Nothing: no route answers it | An error | — | 3 |
| Customer app: view payment history | Always | No state change | One row per recharge with its bill period (start to end, queued future plans included) and a receipt | For a recharge payment in the last 15 days that made no plan, the customer backend builds a projected bill period from the latest plan and the paid plan, so a lost recharge also shows dates. A missing payment status shows as pending; refunded rows are hidden | 2 |

The customer cannot set up autopay in this app: the payment always sends the opt-in off.

## CSP owner

Interfaces: the CSP app (install task card, home feed batch card, ISP renewal list for the manual claim flow,
automation screens for the automation flow, Connections view, wallet) and pushes. Which ISP renewal screens a CSP
gets is set per CSP (manual claim flow or automation flow) outside the code.

```mermaid
flowchart LR
  PR[CSP app: send ISP renewal proof] --> RV([Proof reviewed])
  HC[CSP app: open the ISP renewal list] --> F{Flow}
  F -->|manual claim flow| MD[CSP app: mark ISP renewals done]
  MD --> CL[CSP app: tap the payout dialog's only button]
  CL -->|success, nothing shown| PAID([Payout credited])
  CL -->|any connection refused| ERRB([Could not release commission])
  F -->|automation flow| LG[CSP app: save an ISP portal login]
  LG --> RUN[CSP app: run automation on a connection]
  RUN -->|success| COL[CSP app: collect the payout]
  COL --> PAID
  RUN -->|subscriber suspended| SUS[CSP app: retry for a suspended subscriber]
  RUN -->|balance, plan or portal| FIX[CSP app: fix it and run again]
  RUN -->|system issue| WAIT([Told earnings will come later])
  CV[CSP app: view connections by group] --> HC
  WL[CSP app: view recharge earnings in the wallet]
  PU[Push: read a new ISP renewal task] --> HC
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: send ISP renewal proof | The install task card while Install verification: PENDING | Proof review: (new) → PENDING, or PENDING → SUPERSEDED for a resend | "₹750 (or ₹300) ready to claim · Add photo of 3-month (or 1-month) ISP renewal", then "Proof is being verified · Result within 48 hours"; on a fault, the reason and "Resend Photo"; on acceptance, "₹ has been added to your wallet" | No 48-hour limit exists; a proof passed to an admin waits with no page to act on it. The install payout is credited by Compensation OS on the first ISP renewal confirmed, not by this screen; the amount on the card was set when the verification was made (the pilot rate or ₹300), while Compensation OS pays the pilot rate or its base rate (prod UNKNOWN) | 1 |
| CSP app: open the ISP renewal list | ISP renewal task: ACTION_REQUIRED for the CSP; from the home feed batch card, the Connections "pending recharge" group or the batch call to action | No state change (attention is acknowledged) | First time, an education screen ("update 50 Mbps customers to the 100 Mbps plan, earn ₹300 on each"); then one row per connection: customer name, phone, Netbox identifier, speed, PPPoE ID, fixed internet address or hardware address, "pending since" | The card's two-working-hour countdown moves nothing; badges never change; tasks for ended connections stay; the batch card never archives | 6 |
| CSP app: mark ISP renewals done | Manual claim flow; one or more rows selected; "Did you recharge N connections? This action cannot be undone" confirmed | No state change; TAS works out the amount (₹300 per connection, code default) | A dialog that cannot be dismissed: "Great! ₹X commission will be transferred in some time", the count still pending, and one button, "Recharge Now" (rows still pending) or "Check Other Tasks" (none) | Nothing asks for proof of the ISP renewal; the amount is TAS's constant, not what Compensation OS will pay. The dialog promises money before anything is sent | 7 |
| CSP app: tap the payout dialog's only button | The dialog after marking done; it is the dialog's only exit, so every CSP who marks done sends the claim | The Renewal Validator records a new ISP renewal window per connection (the claim window) and sends *ISP renewal confirmed*: Connection: PAUSED → ACTIVE, or the window extended on an ACTIVE one; Supply obligation: OPEN → RESOLVED; ISP renewal task: ACTION_REQUIRED → RESOLVED; Compensation OS credits the ISP renewal payout; ISP renewal payout claim: UNCLAIMED, IN_PROGRESS, FAILED, SUCCESS → DISBURSED | On success, nothing: the dialog closes, the list reloads after two seconds, and the app goes home when no rows are pending. On failure, "Something went wrong · Could not release commission. Please try again." | The button is labelled "Recharge Now" or "Check Other Tasks", not claim, so a CSP can send the claim before renewing on the portal; the promise dialog is the last thing a CSP who claimed successfully sees. One failing connection fails the whole batch. The claim names the CSP and window from the app, unchecked (ISS-RECHARGE-01, ISS-RECHARGE-02) | 7, 8 |
| CSP app: save an ISP portal login | Automation flow; a connection with no saved portal, or the CSP asks to change portal | No state change; recharge automation checks the login and saves it | The portal attached to the connection, "ISP: Portal N"; a wrong login shows "Link, username or password is incorrect" | A login saved here can later fail on the portal (changed password, locked account); that failure lands on the technical-issue screen, which offers no way back to this step | 7 |
| CSP app: run automation on a connection | Automation flow; a row whose payout claim is UNCLAIMED, whatever the task's state; a portal chosen. Tapping a FAILED row does not run: it shows the last error again | ISP renewal payout claim: UNCLAIMED, FAILED → IN_PROGRESS; Portal run: (new) → PROCESSING | "Recharging on portal…" for up to two minutes of checks; on success, confetti, the count and "Total share: ₹X", and "Collect your share"; on failure, a screen by reason: low ISP wallet balance (the portal, login name, customer and a tick), customer not found on this portal, subscriber suspended or inactive, or no plan selected on the portal; every other reason (wrong login, locked or deactivated account, unregistered or wrong portal address, several matching records, no expiry found, unknown) and a two-minute timeout show the technical-issue screen, "Please wait, once the issue is resolved, the recharge will be done and your earnings will be credited", with only an acknowledgement button | The success screen does not prove a renewal: on a portal that matches no known family it appears when nothing was renewed, and collecting pays (ISS-RECHARGE-54). Nothing retries a failed run, and the technical-issue screen offers no path to re-enter the login. The low-balance sheet with a count of stuck recharges and the list's "low balance" pill read data only a test mode fills, so they never show | 7 |
| CSP app: fix it and run again | The low-balance screen ("Yes, I have recharged" the ISP wallet), the no-plan screen ("Yes, I have selected a plan and recharged"), or the customer-not-found screen ("Change portal") | Low balance and no plan: a new portal run on the same portal, as run automation. Change portal: back to the list to pick another portal | As run automation; after "Change portal", picking a portal reopens the still-failed row, which shows the same error | The no-plan tick says "and recharged", but it only starts another run. "Change portal" never leads to a new run. These ticks and the suspended retry are the only ways to run again after a failure | 7 |
| CSP app: retry for a suspended subscriber | The suspended failure screen: "Recharge on this portal" or "Recharge on other portal" | This portal: as run automation, allowing an inactive subscriber. Other portal: back to the list | As above | — | 7 |
| CSP app: collect the payout | The automation success screen's "Collect your share" | The same claim as above for that one connection | "₹X" and "₹Y total earnings till today"; on failure, the error message | "Total earnings till today" is the app session's sum of collected amounts, not the wallet. A CSP who closes the app before collecting leaves the ISP renewal unconfirmed; the connection is paused at window end | 7, 8 |
| CSP app: view recharge earnings in the wallet | The drawer's wallet entry, shown to the Owner and Manager Plus only (a Manager cannot open it) | No state change | The wallet ledger's "Recharge" filter: one line per ISP renewal payout credit, by month, with the time, the connection's Netbox identifier and a masked phone; the earnings card shows the cycle's "Recharge earnings" | The only record in the CSP app of past ISP renewals, and only of paid ones: it shows no claimant, no refused or uncollected claim, nothing for a task closed as customer expired, and a bypass success that renewed nothing looks the same. The CSP app's ISP renewal history screen shows fixed sample rows and nothing navigates to it | 7, 8 |
| CSP app: view connections by group | Always | No state change | Groups: active, pending setup, pending recharge (an open ISP renewal task), paused, pending deactivation, deactivated | The paused group gives no reason; nothing tells the CSP that a customer recharged (the bell items never arrive) | 6, 8 |
| Push: read a new ISP renewal task | ISP renewal task: (new) → ACTION_REQUIRED; sent to the Owner, Manager Plus and Manager | No state change | A push that opens the ISP renewal list | The payout-credited push goes to the Owner and Manager Plus only | 6 |

## Admin

Interfaces: the CSP app and pushes, as the CSP owner. Manager Plus and Manager get the new-task push; only Manager
Plus gets the payout-credited push and can open the wallet. A Manager can claim ISP renewals but cannot see what was
paid.

```mermaid
flowchart LR
  PU[Push: read a new ISP renewal task] --> HC[CSP app: open the ISP renewal list]
  HC --> MD[CSP app: mark ISP renewals done]
  MD --> CL[CSP app: tap the payout dialog's only button]
  HC --> RUN[CSP app: run automation on a connection]
  RUN --> COL[CSP app: collect the payout]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open the ISP renewal list, mark done, tap the payout dialog's button, run automation, collect | As for the CSP owner; no role check was found on these screens (inferred) | As for the CSP owner | As for the CSP owner | The payout is credited to the CSP named in the claim, never to the Admin who made it | 6, 7 |

## Technician

Interfaces: the Technician's app, during the install (booking-to-install owns the install steps).

```mermaid
flowchart LR
  A[Technician's app: play the PayG brief] --> B[Technician's app: play the ISP renewal brief]
  B --> C([Install continues])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Technician's app: play the PayG brief | Install steps | No state change | "N days of net starting now", N from the install task (2 if missing), and that the customer recharges when they need | N can differ from the first plan the booking service creates (14 days for some booking groups) | 1 |
| Technician's app: play the ISP renewal brief | Install steps | No state change | "Recharge the connection's 30-day, 100 Mbps ISP plan" | The first window can be 30, 90 or 120 days, or activation plus 29 or 89 days after a proof review | 1 |

## Proof reviewer

A Wiom Hub user; team UNKNOWN. Interfaces: Wiom Hub's ISP Verification menu (review queue, enable CSPs, dominance
opt-in); each page needs its own permission group.

```mermaid
flowchart LR
  Q[Wiom Hub: open the review queue] --> D{Decide}
  D --> C[Wiom Hub: confirm proof]
  D --> F[Wiom Hub: fault proof]
  D --> P[Wiom Hub: pass proof to admin]
  E[Wiom Hub: enable a CSP for verification]
  N[Wiom Hub: enrol a CSP in dominance]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: open the review queue | Always; one working tab of all pending proofs (two scrutiny tabs are placeholders) and a filter by install verification state | No state change | Each proof with the photos, the install context and the automatic photo reading's advisory verdict (expiry, duration, identifier checks) | No age or alert on waiting proofs; a faulted proof waiting on the CSP has no tab of its own | 1 |
| Wiom Hub: confirm proof | Proof review: PENDING | Proof review: PENDING → ACCEPTED; Install verification: PENDING → VERIFIED; the Renewal Validator opens the first window and confirms it, which credits the install payout | The proof moves to done | — | 1 |
| Wiom Hub: fault proof | Proof review: PENDING; a reason chosen | Proof review: PENDING → REJECTED; the CSP's card shows the reason | The proof moves to waiting on the CSP | — | 1 |
| Wiom Hub: pass proof to admin | Proof review: PENDING | No state change; an admin marker | The proof leaves the reviewer's list | No Wiom Hub page offers the admin approve or reject | 1 |
| Wiom Hub: enable a CSP for verification | Always | No state change; the CSP's next installs need proof | The verification list | — | 1 |
| Wiom Hub: enrol a CSP in dominance | The CSP is not yet opted in | Dominance choice: (new) → OPTED_IN or NOT_NOW → OPTED_IN | The enrolment and plan | The longer first window applies to later installs only | 1 |

## Customer records user

A Wiom Hub user; team UNKNOWN. Interfaces: Wiom Hub's customer detail (Customer Info, Network Diagnostics, Plan &
Billing, Customer Chat, Net Box Return Requests, Coupons & Extensions tabs), Refund Requests, a CSP's detail page
(pending ISP renewal tab) and CSP Customer Migration.
Two older pages for ISP renewal proof and tracking are removed in code.

```mermaid
flowchart LR
  ND[Wiom Hub: view network diagnostics] --> V
  CH[Wiom Hub: view the customer's chat] --> V
  V[Wiom Hub: view plan and billing] --> R[Wiom Hub: refund a recharge]
  V --> CO[Wiom Hub: give the customer a coupon]
  PT[Wiom Hub: view a CSP's pending ISP renewals]
  R --> A[Wiom Hub: approve a refund request]
  R --> J[Wiom Hub: reject a refund request]
  V --> CP[Wiom Hub: change the base plan setting]
  MG[Wiom Hub: migrate customers into the CSP platform]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: view plan and billing | A customer opened | No state change | Four panels. Plan & Status: the active-plan status, plan type, plan expiry date, last bill paid on, pending amount, PayG flags. Bills and Transactions: each payment with its status (success, received, failed, refund initiated, refunded) and a refund button. ISP renewal history (the panel's label uses the retired word; see the terminology file): the connection's ISP renewal tasks from TAS, with columns for a customer recharge time, an ISP renewal date, an ISP expiry date, a status and a "visible from" date | The plan status is the customer backend's active-plan computation, one of four. The ISP renewal history is not a history of ISP renewals: the customer recharge time is when TAS raised the task, the two dates are the claim window TAS fixed at creation whether or not anyone renewed, the status is the payout claim field (UNCLAIMED after a manual claim; SUCCESS can be the bypass that renewed nothing), "visible from" is the window start less three days worked out by the page, and the task's own state is not shown (ISS-RECHARGE-57) | 2, 6, 8 |
| Wiom Hub: view network diagnostics | A customer opened who is not archived | No state change | Daily data use in megabytes for the customer's Netbox network over a chosen range (from the data-usage aggregator), the Netbox's latest status and ping delay (router outage detection), connected devices per band, and an on-demand speed test | The only service evidence in this workflow's interfaces: whether the customer used internet after a recharge or during a pause. Nothing else read joins it to plans, windows or access state | 2, 8 |
| Wiom Hub: view the customer's chat | A customer opened | No state change | The chat messages and buttons the message orchestrator sent the customer | Shows what the customer was told, including reminders and payment-success messages | 2, 5 |
| Wiom Hub: give the customer a coupon | The assign-coupon permission | A rupee discount coupon on the customer's account, usable on a later recharge | The coupon in the customer's list | It discounts a recharge; it does not add days | 2 |
| Wiom Hub: view a CSP's pending ISP renewals | A CSP opened | No state change | The CSP's open ISP renewal tasks: customer, phone and Netbox, the task's creation date, an ageing, a "blocked payout amount" and a status | The amount is TAS's ₹300 constant, not money anyone holds; the ageing runs from the last attention time; tasks for ended connections stay; a "mark complete" action is removed in code | 6 |
| Wiom Hub: change the base plan setting | The update-plan permission | A new plan setting on the customer's Netbox in the customer backend; what it changes for the next recharge is UNKNOWN | — | — | 2 |
| Wiom Hub: refund a recharge | The refund-by-transaction permission; any of the customer's transactions, old plans included | Recharge refund request: (new) → PENDING | A preview of the refund dates and amount | — | 2 |
| Wiom Hub: approve a refund request | Recharge refund request: PENDING | Recharge refund request: PENDING → APPROVED; Recharge refund payout: (new) → INITIATED | The request approved | The plan and the customer entitlement on the CSP platform are not ended by anything read | 2 |
| Wiom Hub: reject a refund request | Recharge refund request: PENDING | Recharge refund request: PENDING → REJECTED | The request rejected | — | 2 |
| Wiom Hub: migrate customers into the CSP platform | The migration permissions | Records in several services, including ISP renewal task: (new) → ACTION_REQUIRED in any state the file gives | Per-row results | Skips the state machines | 6 |
