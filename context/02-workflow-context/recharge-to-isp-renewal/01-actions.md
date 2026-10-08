# Recharge to ISP Renewal · Actions

**Status:** DRAFT · **As of:** 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The front-end view: what each actor does on each interface, when it is offered, what it moves, and what the actor
is told. States and transitions are in [02-lifecycles.md](02-lifecycles.md). The customer side and the CSP side never
see each other: nothing tells the customer whether the CSP renewed the ISP plan, and nothing tells the CSP that a
customer recharged.

## Customer

Interfaces: the customer app (chat home with its status banner, plans, bill, payment, My Rewards, My Coupons,
AutoPay, payment history), chat messages, pushes and text messages. Outside payment history (past bill
periods) and the bill (the new plan's dates), the app shows **no current plan, expiry date, days left or grace
countdown**; the only plan state it draws is the chat banner.

```mermaid
flowchart LR
  B[Chat: read the status banner] --> P[Customer app: open plans]
  M[Messages: read reminders] --> P
  P --> BL[Customer app: pick a plan and see the bill]
  BL --> PAY[Customer app: pay online or by scan-to-pay code]
  PAY -->|success screen| DONE([Plan queued])
  PAY -->|failed screen| RT[Customer app: retry payment]
  RT --> PAY
  RW[Customer app: redeem a reward] --> DONE
  AP[Customer app: stop autopay] --> STOP([Mandate revoked])
  AP2[Customer app: restart autopay] --> ERR([Error])
  H[Customer app: view payment history]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Chat: read the status banner | Always, on the chat home | No state change. The app reads the customer backend's server status once when chat starts | "Live" before and on the expiry day; "Net inactive" with a recharge button from the day after expiry (server status grace) and when the Netbox is collected with no UPI ID; "Refund in process" for a refund-processing status the customer backend never returns; "Service suspended" once the deposit refund is done | Grace never ends on the server and is also its error answer. Raw deposit-order values, including those of an open return, show "Live". The success screen's return to chat reloads the status, which can still read grace if the plan is not made yet. Nothing on it reflects Customer access or the CSP's ISP renewal | 2, 5 |
| Messages: read reminders | Timeline event: ACTIVE at its fire time (pre-expiry, expiry-eve, expiry, post-expiry days 1, 2, 5, 8; PayG lapse days; due and overdue for long plans) | No state change | Chat messages and pushes written on the server; chat buttons open plans, coupons or rewards | The message text and buttons are not in any repo read (UNKNOWN). Pushes are dropped while the app is open. The plan-expiry analytics event never fires | 5 |
| Customer app: open plans | The banner's recharge button (grace, Netbox collected with no UPI ID); a chat button the server marked active; a plan-page push link (live, grace, Netbox collected with no UPI ID) | No state change. Opens the free-trial carousel first when PayG migration is offered (opening it assigns a coupon) | Plans from the plan recommendation (customer profile service), with an offer picker showing free days when a recharge offer is live | Once the service has ended the plan buttons send a "recharge not available" message instead | 2 |
| Customer app: pick a plan and see the bill | A plan picked | No state change | A bill with coupon or offer free days and a date range the app works out: from the current plan end if it is still ahead, else today | The created plan can differ: the app sends its own advance-pay flag, the offer strip adds free days the range leaves out, and a coupon chosen on My Coupons is not carried | 2 |
| Customer app: pay online or by scan-to-pay code | Bill total above ₹0 | A transaction at the legacy payment service carrying the plan, coupons, offer and autopay opt-in off. On capture, the customer backend makes plan rows: Timeline event: ACTIVE → INACTIVE then (new) → ACTIVE; Customer security deposit order: CREATED, PROCESSING, FAILED, SUCCESSFUL, ROUTER_PICKED_BUT_NO_UPI → CLOSED; Legacy ISP renewal task: (new) → TODO; Reward: (new) → CREDITED when an offer rode on it; then *recharge paid* to the CSP platform (step 4) | Processing; success three seconds after the payment kit says charged; otherwise up to 30 seconds of checks; at the 30 seconds, pending (a five-minute timer, then failed) only if the payment kit said authorizing, else failed; success shows the amount and "Plan: N days" | Success is shown before the server confirms and before any plan exists; "failed" can follow a payment that later lands. A recharge lost in the customer backend or on the way to the CSP platform is never shown | 2 |
| Customer app: retry payment | The failed screen | A new transaction | The payment method screen again | Two payments can each make a plan | 2 |
| Customer app: redeem a reward | My Rewards: Reward: CREDITED, manual type, not past its date | Reward: CREDITED → REDEEMED; a free plan, which runs the recharge path (step 4) | Chat, where the server confirms | The celebration's day count is read from chat text | 2 |
| Customer app: stop autopay | The AutoPay row (a mandate, plan not removed, opted in once) and Autopay mandate: ACTIVE, not already cancelling | Autopay mandate: ACTIVE → REVOKED | "Auto-Pay has been stopped" | Shown even when the customer backend answered with a failure, so debits can continue | 3 |
| Customer app: restart autopay | The app's "cancel scheduled" display | Nothing: no route answers it | An error | — | 3 |
| Customer app: view payment history | Always | No state change | Bill periods and receipts | A missing payment status shows as pending; refunded rows are hidden | 2 |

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
  MD --> CL[CSP app: claim the ISP renewal payout]
  CL --> PAID([Payout credited])
  F -->|automation flow| LG[CSP app: save an ISP portal login]
  LG --> RUN[CSP app: run automation on a connection]
  RUN -->|success| COL[CSP app: collect the payout]
  COL --> PAID
  RUN -->|subscriber suspended| SUS[CSP app: retry for a suspended subscriber]
  RUN -->|other failure| FIX([Fix balance, login or plan, then run again])
  CV[CSP app: view connections by group] --> HC
  PU[Push: read a new ISP renewal task] --> HC
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: send ISP renewal proof | The install task card while Install verification: PENDING | Proof review: (new) → PENDING, or PENDING → SUPERSEDED for a resend | "₹750 (or ₹300) ready to claim · Add photo of 3-month (or 1-month) ISP renewal", then "Proof is being verified · Result within 48 hours"; on a fault, the reason and "Resend Photo"; on acceptance, "₹ has been added to your wallet" | No 48-hour limit exists; a proof passed to an admin waits with no page to act on it. The install payout is credited by Compensation OS on the first ISP renewal confirmed, not by this screen | 1 |
| CSP app: open the ISP renewal list | ISP renewal task: ACTION_REQUIRED for the CSP; from the home feed batch card, the Connections "pending recharge" group or the batch call to action | No state change (attention is acknowledged) | First time, an education screen ("update 50 Mbps customers to the 100 Mbps plan, earn ₹300 on each"); then one row per connection: customer name, phone, Netbox identifier, speed, PPPoE ID, fixed internet address or hardware address, "pending since" | The card's two-working-hour countdown moves nothing; badges never change; tasks for ended connections stay; the batch card never archives | 6 |
| CSP app: mark ISP renewals done | Manual claim flow; one or more rows selected; "Did you recharge N connections? This action cannot be undone" confirmed | No state change; TAS works out the amount (₹300 per connection, code default) | "₹X commission will be transferred in some time", with a claim button and the count still pending | Nothing asks for proof of the ISP renewal; the amount is TAS's constant, not what Compensation OS will pay | 7 |
| CSP app: claim the ISP renewal payout | After marking done | The Renewal Validator records a new ISP renewal window per connection (the claim window) and sends *ISP renewal confirmed*: Connection: PAUSED → ACTIVE, or the window extended on an ACTIVE one; Supply obligation: OPEN → RESOLVED; ISP renewal task: ACTION_REQUIRED → RESOLVED; Compensation OS credits the ISP renewal payout; ISP renewal payout claim: UNCLAIMED, IN_PROGRESS, FAILED, SUCCESS → DISBURSED | "Recharge Successful · You earned ₹X" | One failing connection fails the whole batch with "Could not release commission". The claim names the CSP and window from the app, unchecked (ISS-RECHARGE-01, ISS-RECHARGE-02) | 7, 8 |
| CSP app: save an ISP portal login | Automation flow; a connection with no saved portal, or the CSP asks to change portal | No state change; recharge automation checks the login and saves it | The portal attached to the connection, "ISP: Portal N" | — | 7 |
| CSP app: run automation on a connection | Automation flow; ISP renewal payout claim: UNCLAIMED or FAILED, whatever the task's state; a portal chosen | ISP renewal payout claim: UNCLAIMED, FAILED → IN_PROGRESS; Portal run: (new) → PROCESSING | "Recharging on portal…" for up to two minutes of checks; on success, confetti and "Take Commission"; on failure, a screen by reason: low wallet balance (with how many customer recharges are stuck on that ISP), customer not found, subscriber suspended, plan choice needed, or system issue (also shown when the two minutes run out) | The success screen means the portal renewed the ISP plan; nothing is confirmed until the CSP collects | 7 |
| CSP app: retry for a suspended subscriber | The suspended failure screen | As run automation, allowing an inactive subscriber | As above | — | 7 |
| CSP app: collect the payout | The automation success screen | The same claim as above for that one connection | The earned amount and the session total | A CSP who closes the app here leaves the ISP renewal unconfirmed; the connection is paused at window end | 7, 8 |
| CSP app: view connections by group | Always | No state change | Groups: active, pending setup, pending recharge (an open ISP renewal task), paused, pending deactivation, deactivated | The paused group gives no reason; nothing tells the CSP that a customer recharged (the bell items never arrive) | 6, 8 |
| Push: read a new ISP renewal task | ISP renewal task: (new) → ACTION_REQUIRED; sent to the Owner, Manager Plus and Manager | No state change | A push that opens the ISP renewal list | The payout-credited push goes to the Owner and Manager Plus only | 6 |

## Admin

Interfaces: the CSP app and pushes, as the CSP owner. Manager Plus and Manager get the new-task push; only Manager
Plus gets the payout-credited push.

```mermaid
flowchart LR
  PU[Push: read a new ISP renewal task] --> HC[CSP app: open the ISP renewal list]
  HC --> MD[CSP app: mark ISP renewals done]
  MD --> CL[CSP app: claim the ISP renewal payout]
  HC --> RUN[CSP app: run automation on a connection]
  RUN --> COL[CSP app: collect the payout]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open the ISP renewal list, mark done, claim, run automation, collect | As for the CSP owner; no role check was found on these screens (inferred) | As for the CSP owner | As for the CSP owner | The payout is credited to the CSP named in the claim, never to the Admin who made it | 6, 7 |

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

A Wiom Hub user; team UNKNOWN. Interfaces: Wiom Hub's customer detail (plan and billing), Refund Requests and CSP
Customer Migration.
Two older pages for ISP renewal proof and tracking are removed in code.

```mermaid
flowchart LR
  V[Wiom Hub: view plan and billing] --> R[Wiom Hub: refund a recharge]
  R --> A[Wiom Hub: approve a refund request]
  R --> J[Wiom Hub: reject a refund request]
  V --> CP[Wiom Hub: change the base plan setting]
  MG[Wiom Hub: migrate customers into the CSP platform]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: view plan and billing | A customer opened | No state change | The active plan and its dates, bills, transactions, refund status and the connection's ISP renewal tasks from TAS | The plan's computed status is one of four in the customer backend | 2 |
| Wiom Hub: change the base plan setting | The update-plan permission | A new plan setting on the customer's Netbox in the customer backend; what it changes for the next recharge is UNKNOWN | — | — | 2 |
| Wiom Hub: refund a recharge | The refund-by-transaction permission; any of the customer's transactions, old plans included | Recharge refund request: (new) → PENDING | A preview of the refund dates and amount | — | 2 |
| Wiom Hub: approve a refund request | Recharge refund request: PENDING | Recharge refund request: PENDING → APPROVED; Recharge refund payout: (new) → INITIATED | The request approved | The plan and the customer entitlement on the CSP platform are not ended by anything read | 2 |
| Wiom Hub: reject a refund request | Recharge refund request: PENDING | Recharge refund request: PENDING → REJECTED | The request rejected | — | 2 |
| Wiom Hub: migrate customers into the CSP platform | The migration permissions | Records in several services, including ISP renewal task: (new) → ACTION_REQUIRED in any state the file gives | Per-row results | Skips the state machines | 6 |
