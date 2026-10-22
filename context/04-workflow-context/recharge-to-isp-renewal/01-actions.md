# Recharge to ISP Renewal · Actions

**Status:** DRAFT · **As of:** 2026-10-09 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The front-end view: what each actor does on each interface, when it is offered, what it moves, and what the actor
is told. States and transitions are in [02-lifecycles.md](02-lifecycles.md). Every screen in the interface inventory
(the maintainer's interface inventory) ends as one of these rows or as "not design-level". The customer side and the CSP side
never see each other: nothing on the customer app's screens in the inventory says whether the CSP renewed the ISP
plan, and nothing on the CSP app's says that a customer recharged.

## Customer

Interfaces: the customer app (chat home with its status banner, plans, bill, payment screens, My Rewards, My Coupons,
Manage with AutoPay and payment history), chat messages, pushes and text messages. On the customer app's screens in the
interface inventory, the dates a customer can see are the bill's date range for the plan being bought and each past
recharge's bill period in payment history; **no screen shows the current plan end, days left or a grace period
countdown**. The live states drawn are the chat banner and, for customers with a mandate, the AutoPay status and payment
date. The first plan's choice and payment at install (the pay-at-install booking groups J4N, J4R, J5N, J5R) happen on
booking and install screens that address-to-install owns.

```mermaid
flowchart LR
  B[Chat: read the status banner] --> P[Customer app: open plans]
  M[Messages: read reminders] --> P
  MI[Messages: read the install messages]
  P --> BL[Customer app: pick a plan and see the bill]
  BL --> PAY[Customer app: pay online or by scan-to-pay code]
  PAY -->|success screen| DONE([Plan queued, if the server makes it])
  PAY -->|failed screen| RT[Customer app: retry payment]
  RT --> PAY
  DONE --> MR[Messages: read the recharge messages]
  RW[Customer app: redeem a reward] --> DONE
  AV[Customer app: view autopay] --> AP[Customer app: stop autopay]
  AP --> STOP([Told autopay stopped])
  AV --> AR[Customer app: restart autopay]
  AR --> ERR([Error: no route answers])
  H[Customer app: view payment history]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Chat: read the status banner | Always, on the chat home, once the customer is past install | No state change. The app reads the customer backend's server status when chat opens (also when the success screen returns to chat), never by polling | "Live" for the server's live status and for any value it does not know; "Net inactive" with a recharge button for the grace status, and for a collected Netbox whose refund waits on a UPI ID; "Refund in process" for a refund being paid; "Service suspended" once the deposit refund is done, or when the Netbox is collected with no open refund | The server's grace status, meant as the grace period, starts the day after the plan end and never ends: it holds until the customer security deposit order changes or the Netbox is detached. It is also the answer when no plan is found and on any server error (ISS-RECHARGE-29 (High)). Raw deposit-order values, including a failed refund, show "Live". Right after paying, the banner can still say net inactive until the plan exists. Nothing on it reflects Customer access or the CSP's ISP renewal | 2, 5 |
| Messages: read reminders | Timeline event: ACTIVE at its fire time (pre-expiry, expiry-eve, expiry, post-expiry days 1, 2, 5, 8; PayG lapse days; due and overdue for long plans) | No state change | Chat messages and pushes written on the server; chat buttons open plans, coupons, rewards or payment history | The message texts are not in any repo read (UNKNOWN). The app drops every push that arrives while it is open. A plan-page link opens plans only while the server status is live, the grace status, or Netbox collected with no UPI ID | 5 |
| Customer app: open plans | The banner's recharge button; a chat plans button; a plan-page push link; My Coupons' "use coupon"; the free-trial carousel and the membership screen that some customers pass through first | No state change. A customer the server marks eligible for the PayG move sees the three-slide free-trial carousel first, which assigns a migration coupon as it opens; a customer holding the member coupon may see the membership screen first | The plan list from the plan recommendation (customer profile service), or, while a Recharge offer: LIVE reaches the customer, the offer picker with extra-internet-days chips and a "best" badge. With a live offer, My Coupons shows "Your coupon comes off the bill on its own · Just pick a recharge to use it" and opens the offer picker | Once the service has ended (deposit refund done) the chat plan buttons send a "recharge not available" message instead. The coupon message is mostly untrue. A coupon chosen on My Coupons is not carried to the bill | 2 |
| Customer app: pick a plan and see the bill | A plan picked | No state change | A bill with the plan's price and a date range the app works out: from the current plan end if still ahead, else today. A plan with advertised extra internet days gets the offer bill: those days and no coupon section ("No coupon on this plan" if the customer taps the coupon row). Any other plan gets the ordinary bill, where the customer applies a coupon by hand; only the migration reward coupon applies itself, and only when it is the biggest | The bill's range uses the same start rule as the customer backend (the current plan end, or now), so the plan's dates match it, except that the offer bill's range leaves out the extra internet days. Those days are not certain: they depend on the offer still being live when the payment reaches the server. The night-time warning sheet is coded off | 2 |
| Customer app: pay online or by scan-to-pay code | Bill total above ₹0 | A transaction at the legacy payment service carrying the plan, any coupon, any offer reward, autopay opt-in off and the message key that routes the captured payment to the customer backend. On capture, the customer backend makes plan rows: Timeline event: ACTIVE → INACTIVE then (new) → ACTIVE; Customer security deposit order: CREATED, PROCESSING, FAILED, SUCCESSFUL, ROUTER_PICKED_BUT_NO_UPI → CLOSED; Legacy ISP renewal task: (new) → TODO; Reward: (new) → CREDITED when an offer rode on it; then *recharge paid* to the CSP platform (step 4) | Online: the payment kit, then "Checking payment status · Do not close this screen until payment is complete". "Payment successful!" three seconds after the kit says charged, with no server check; otherwise up to 30 seconds of server checks, then pending only if the kit said authorizing ("we'll notify you once the payment is confirmed", a five-minute timer that resumes after a restart, then failed), else "Payment failed! Any amount if debited will get refunded within 4-7 days". Scan-to-pay: a code to show a friend (or a WhatsApp link) and server checks every 5 seconds with no limit; success opens the success screen, failure returns to the payment method screen with no message. Success shows the amount the app sent, "Plan: N days" (offer days left out), the phone's date and the transaction id, then "View details in the chat" | Success is shown before the server confirms, and before any plan exists; "failed" can follow a payment that later lands. The "refunded within 4-7 days" and "we'll notify you" promises rest on the legacy payment service, outside the repos read (UNKNOWN). A recharge lost in the customer backend or on the way to the CSP platform is never shown | 2 |
| Customer app: retry payment | The failed screen's "Retry payment" | A new transaction at the legacy payment service | The payment method screen again | The first transaction can still be captured: two payments, two plans | 2 |
| Messages: read the install messages | The first plan at install | No state change | A "Netbox configured" (or "Netbox ready") chat message from the booking service carrying the first plan's days, as extra internet days (the booking service's free-plan days) for I, I1, I3 and no group, or as first-recharge days for every other group. For I, I1 and I3 these are the Acquisition Offer, committed at booking; with no group the booking service announces them only now, after install, and no booking screen in the app read makes a booking with no group; and a payment-success text for ₹0 per plan slice with the plan's days and start date | Three tellers disagree: the Technician says "N days of net starting now", the text says a payment succeeded, and most groups' message counts first-recharge days. For grouped bookings the plan is recorded against the booking's payment transaction with nothing paid; whether a payment covered it depends on the group (the booking folders own that). Nothing later tells the customer how many of those days are left | 1 |
| Messages: read the recharge messages | A captured payment, an autopay debit, a reward or offer plan | No state change | For every plan slice, a payment-success text (or an autopay one) with the amount, the plan's days and the slice's start date. For a captured payment only, a payment-success chat message with the new plan end and length, and, when an offer's extra internet days were credited, a win-back message with the new end. For autopay, a reminder two days before, a debit-success message and text, or failure texts and messages after each failed attempt | The chat message goes out after plan processing returns, even when no plan was made; reward and booking-offer plans get the text but not the chat message; a refused offer gets no message at all. A three-month plan sends three texts. Message wording is not in the repos read | 2, 3 |
| Customer app: redeem a reward | My Rewards: Reward: CREDITED, manual type, not past its date (the app files a past-dated one under Expired) | Reward: CREDITED → REDEEMED; a free plan, which runs the recharge path (step 4) | Chat, where the server's message confirms | Automatic and booking rewards show only "applies itself", no button. The celebration's day count is read from chat text | 2 |
| Customer app: view autopay | Manage's AutoPay row: a mandate exists, the plan is not removed, and the customer opted in once | No state change | Manage: "Autopay · Active" when the mandate copy reads ACTIVE and no cancel is queued. AutoPay screen: the savings so far, "Automatic payment date: …" and a stop row; or a red "autopay service is stopped" (Unified Payments Interface autopay) banner with a restart button when the mandate is REVOKED or a cancel is queued | The date is the plan end less 12 hours (or a stored next date, moved after failed attempts), not a scheduled debit: a customer on a plan shorter than 28 days, or whose notification failed three times, sees "Active" and a date for a debit that never runs. An EXPIRED mandate shows neither active nor stopped | 3 |
| Customer app: stop autopay | AutoPay row, Autopay mandate: ACTIVE, no cancel queued | Autopay mandate: ACTIVE → REVOKED (the customer backend revokes at once and asks the gateway) | A warning that the autopay discount will be lost, a reason screen, then "Auto-Pay has been stopped"; the AutoPay screen then shows a cancel-scheduled state with a restart button | Shown even when the customer backend answered with a failure, so debits can continue. On success the mandate is revoked at once, so the "cancel scheduled" state is the app's own | 3 |
| Customer app: restart autopay | The AutoPay screen's restart button, shown only in the app's cancel-scheduled state | Nothing: no customer backend route answers it | An error message | — | 3 |
| Customer app: view payment history | Always, from Manage | No state change | One row per recharge payment with its bill period (start to end, queued future plans included) and a receipt for successful ones; non-success rows show "Processing Recharge" with "Processing may take up to few hours. You will be notified once done." | For a recharge payment in the last 15 days that made no plan, the customer backend builds a projected bill period from the latest plan and the paid plan, so a lost recharge also shows dates. Failed and pending payments look the same; refunded rows are hidden; a load failure shows "No results found" | 2 |

The customer cannot set up autopay in this app: the payment always sends the opt-in off.

## CSP owner

Interfaces: the CSP app (install task card, home feed batch card, the ISP renewal list for the manual claim flow,
automation screens for the automation flow, Connections, wallet) and pushes. This folder reads the CSP app at `development`.
Which ISP renewal screens a CSP gets is a per-CSP setting on the CSP gateway, read
from the home feed: manual claim flow unless it says automation. The database default is the manual claim flow, and
no code in the repos read writes the setting, so a CSP is on the automation flow only if someone changed it outside
the code.

```mermaid
flowchart LR
  PR[CSP app: send ISP renewal proof] --> RV([Proof reviewed by the Wiom Ops team])
  PU[Push: read a new ISP renewal task] --> HC
  CV[CSP app: view connections by group] --> HC
  HC[CSP app: open the ISP renewal list] --> F{Flow}
  F -->|manual claim flow| MD[CSP app: mark ISP renewals done]
  MD --> CL[CSP app: tap the payout dialog's only button]
  CL -->|success, nothing shown| PAID([Payout credited])
  CL -->|any connection refused| ERRB([Could not release commission])
  F -->|automation flow| LG[CSP app: save an ISP portal login]
  LG --> RUN[CSP app: run automation on a connection]
  RUN -->|success| COL[CSP app: collect the payout]
  COL --> PAID
  RUN -->|customer suspended on the portal| SUS[CSP app: retry for a suspended customer]
  RUN -->|balance, plan or portal| FIX[CSP app: fix it and run again]
  RUN -->|any other reason| WAIT([Told Wiom will finish it])
  WL[CSP app: view ISP renewal payouts in the wallet]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: send ISP renewal proof | The install task card while Install verification: PENDING and there is no proof yet or the latest was faulted (no button while one is under review) | Proof review: (new) → PENDING; a resend while one is pending makes it PENDING → SUPERSEDED and opens a new one | Before sending: "₹750 (or ₹300) ready to claim · Add photo of 3-month (or 1-month) ISP renewal" and "Claim ₹X", an education sheet ("Send photo proof of ISP renewal to claim ₹X … ₹X will be added to your wallet once verified"), camera or gallery, up to four photos. After: "Proof is being verified · Result within 48 hours". On a fault: the reason and "Resend Photo". On acceptance: "₹X has been added to your wallet · Proof approved" and "View Earnings" | No 48-hour limit exists, and the server writes no deadline, so the claim button is never hidden by time. The amount is the display amount stored when the verification was made, or ₹750 when none; Compensation OS credits the Installation ISP Renewal Payout separately, at the pilot rate or its base rate, after the Renewal Validator confirms (earnings), so "added to your wallet" can be early or a different amount. The app learns the proof state only on the next feed refresh. A fault with the reason "Other" shows as "Photo is not clear"; a too-short proof says "you can still get ₹750" whatever the track's amount | 1 |
| CSP app: open the ISP renewal list | ISP renewal task: ACTION_REQUIRED for the CSP; from the home feed batch card (never archived), the Connections "pending recharge" group, a banner or a push | No state change (attention is acknowledged) | Manual claim flow: a one-time education screen ("All 50 Mbps customers · Update to the 100 Mbps plan · Earn ₹300 on each recharge"), then one row per open task: customer name, masked phone, Netbox identifier, speed, fixed internet address or hardware address, split into a 50 Mbps "migration" group and the rest. Automation flow: a one-time "Now live – 1-click recharge · ISP portal recharges now happen directly from Wiom — no need to log in every time", then one row per open task with its amount, ticked if already collected or succeeded, crossed if failed | The batch card's two-working-hour countdown moves nothing; badges never change; tasks for ended connections stay; the card never archives. The "low balance" pill and the count of stuck ISP renewals read data only a test mode fills, so they never show | 6 |
| CSP app: mark ISP renewals done | Manual claim flow; one or more rows selected; "Did you recharge N connections? This action cannot be undone" confirmed (that dialog can be cancelled) | No state change; TAS works out the amount: its shown payout per connection ([step 6](steps/06-isp-renewal-task.md)) | A dialog that cannot be dismissed: "Great! ₹X commission will be transferred in some time", the count of rows left unselected, and one button, "Recharge Now" (rows left) or "Check Other Tasks" (none). If the amount call fails: "Could not calculate commission", with only Cancel | Nothing asks for proof of the ISP renewal; the amount is TAS's constant, not what Compensation OS will pay. The dialog promises money before anything is sent | 7 |
| CSP app: tap the payout dialog's only button | The dialog after marking done; it is the dialog's only exit (back does nothing), so every CSP who marks done sends the claim unless the app is closed | The Renewal Validator records a new ISP renewal window per connection (the claim window) and sends *ISP renewal confirmed*: Connection: PAUSED → ACTIVE, or the window extended on an ACTIVE one; Supply obligation: OPEN → RESOLVED; ISP renewal task: ACTION_REQUIRED → RESOLVED; Compensation OS credits the ISP renewal payout; ISP renewal payout claim: UNCLAIMED, IN_PROGRESS, FAILED, SUCCESS → DISBURSED | On success, nothing: the dialog closes, the list reloads after two seconds, and the app goes home when no rows are left. On failure, "Something went wrong · Could not release commission. Please try again." | The button is labelled "Recharge Now" or "Check Other Tasks", not claim, so a CSP can send the claim before renewing on the portal; the promise dialog is the last thing a CSP who claimed successfully sees. One failing connection fails the whole batch. The claim names the CSP and window from the app, unchecked (ISS-RECHARGE-01, ISS-RECHARGE-02) | 7, 8 |
| CSP app: save an ISP portal login | Automation flow; a row with no portal for its connection: a sheet of the CSP's saved portals, or a login sheet (portal address, user name, password) when none | No state change; recharge automation checks the login and saves it | The portal picked, then the run; a wrong login shows "Link, username or password is incorrect" and keeps the sheet open | A login saved here can later fail on the portal (changed password, locked account); that failure lands on the technical-issue screen, which offers no way back to this sheet | 7 |
| CSP app: run automation on a connection | Automation flow; a row whose payout claim is UNCLAIMED, whatever the task's state; a portal chosen. Tapping a row already FAILED, IN_PROGRESS or SUCCESS only reopens its screen | ISP renewal payout claim: UNCLAIMED, FAILED → IN_PROGRESS; Portal run: (new) → PROCESSING | A three-step progress (login, find the connection, renew the ISP plan) checked every 5 seconds for up to two minutes; close and back are blocked meanwhile. On success, confetti, "Total share: ₹X" and "Collect your share". On failure, a screen by reason: low ISP wallet balance (the portal, login name, customer and a tick), customer not found on this portal, customer suspended or inactive on the portal, or no plan selected on the portal. Every other reason (wrong login, locked or deactivated account, unregistered or wrong portal address, several matching records, no expiry found, unknown) and the two-minute timeout show the technical-issue screen, "Please wait, once the issue is resolved, the recharge will be done and your earnings will be credited", with only an acknowledgement button | The success screen does not prove an ISP renewal: on a portal that matches no known family it appears when nothing was renewed, and collecting pays (ISS-RECHARGE-54). Nothing on the server retries a failed run, so the technical-issue promise is not kept, and the screen offers no path to re-enter the login | 7 |
| CSP app: fix it and run again | The low-balance screen ("Yes, I have recharged" the ISP wallet), the no-plan screen ("Yes, I have selected a plan and recharged"), or the customer-not-found screen ("Change portal") | Low balance and no plan: a new portal run on the same portal, as run automation. Change portal: back to the list to pick another portal | As run automation; after "Change portal", picking a portal reopens the still-failed row, which shows the same error | The no-plan tick says "and recharged", but it only starts another run. "Change portal" never leads to a new run. These ticks and the suspended retry are the only ways to run again after a failure | 7 |
| CSP app: retry for a suspended customer | The suspended failure screen: "Recharge on this portal" or "Recharge on other portal" | This portal: as run automation, allowing a customer the portal shows as inactive. Other portal: back to the list | As run automation | — | 7 |
| CSP app: collect the payout | The automation success screen's "Collect your share"; it stays offered while the task is open: tapping a row whose payout claim reads SUCCESS reopens the success screen with the button | The same claim as above for that one connection | "₹X" and "₹Y total earnings till today" for three seconds, then the list | "Total earnings till today" is the app session's sum of collected amounts, not the wallet. Until someone collects, the ISP renewal is unconfirmed and the connection is paused at window end. The list draws an uncollected success with the same green border and tick as a collected one (the "collected" mark lasts only for the app session), so after a restart nothing tells the CSP that money is waiting | 7, 8 |
| CSP app: view ISP renewal payouts in the wallet | The drawer offers the wallet to the Owner and Manager Plus only; the install card's "View Earnings", the home earnings chip's "Recharges" link and a wallet push open it with no role check | No state change | The wallet ledger's "Recharge" filter: one line per ISP renewal payout credit (Installation ISP Renewal Payouts sit under their own filter), by month, with the time, the connection's Netbox identifier and a masked phone; the earnings chip's cycle total, "count × rate" and "You earn ₹X on each customer recharge" | The chip calls them customer recharges. The only record in the CSP app of past ISP renewals, and only of paid ones: it shows no claimant, no refused or uncollected claim, nothing for a task closed as customer expired, and a bypass success that renewed nothing looks the same. An ISP renewal history screen exists with fixed sample rows and nothing navigates to it | 7, 8 |
| CSP app: view connections by group | Always, from the home Connections chip | No state change | Groups: active, pending setup, "pending recharge" (the count of open ISP renewal tasks, whose button opens the ISP renewal list), paused, pending deactivation, deactivated | The paused group gives no reason; nothing tells the CSP that a customer recharged (the Unified Attention Framework's (UAF) bell items never arrive: it registers the events under other names) | 6, 8 |
| Push: read a new ISP renewal task | ISP renewal task: (new) → ACTION_REQUIRED; sent to the Owner, Manager Plus and Manager | No state change | A push that opens the ISP renewal list | The payout-credited push goes to the Owner and Manager Plus only | 6 |

## Admin

Interfaces: the CSP app and pushes, as the CSP owner. The ISP renewal screens check no role (no role reference in
their code). Manager Plus and Manager get the new-task push; only Manager Plus gets the payout-credited push and the
drawer's wallet. A Manager can claim ISP renewals; the drawer gives them no record of what was paid.

```mermaid
flowchart LR
  PU[Push: read a new ISP renewal task] --> HC[CSP app: open the ISP renewal list]
  HC --> MD[CSP app: mark ISP renewals done]
  MD --> CL[CSP app: tap the payout dialog's only button]
  HC --> RUN[CSP app: run automation on a connection]
  RUN --> COL[CSP app: collect the payout]
  WL[CSP app: view ISP renewal payouts in the wallet]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open the ISP renewal list, mark done, tap the payout dialog's button, run automation, collect | As for the CSP owner | As for the CSP owner | As for the CSP owner | The payout is credited to the CSP named in the claim, never to the Admin who made it; nothing records which Admin claimed | 6, 7 |
| CSP app: view ISP renewal payouts in the wallet | Manager Plus from the drawer; anyone through the links that check no role | As for the CSP owner | As for the CSP owner | No screen shows an Admin their own past ISP renewals: a task they claimed simply leaves the list, and the wallet does not say who claimed | 7, 8 |

## Technician

Interfaces: the Technician App, during the install (address-to-install owns the install steps; these two briefs
carry this workflow's words).

```mermaid
flowchart LR
  A[Technician App: play the PayG brief] --> B[Technician App: play the ISP renewal brief]
  B --> C([Install continues])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Technician App: play the PayG brief | Install steps | No state change | "N days of net starting now", N from the install task (2 if missing), and that the customer recharges when they need | N can differ from the first plan the booking service creates (the Acquisition Offer's 14 days for groups I, I1 and I3) | 1 |
| Technician App: play the ISP renewal brief | Install steps, after "Create ISP Account" | No state change | "Recharge the connection's 30-day, 100 Mbps ISP plan" (fixed text) | The first window can be 30, 90 or 120 days, or activation plus 29 or 89 days after a proof review; the dominance track asks a 3-month proof. The same brief is removed in code in the CSP app's install wizard | 1 |

## Wiom Ops team

Reviews ISP renewal proofs (owner ruling, 2026-10-09) and works Enable CSPs and Dominance Opt-In (owner ruling,
2026-10-10). Interface: Wiom Hub's ISP Verification menu: Review Queue, Enable CSPs and Dominance Opt-In, each with its
own permission group.

```mermaid
flowchart LR
  Q[Wiom Hub: open a proof from the review queue] --> D{Decide}
  D --> C[Wiom Hub: confirm proof]
  D --> F[Wiom Hub: fault proof]
  E[Wiom Hub: enable a CSP for verification]
  N[Wiom Hub: enrol a CSP in dominance]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: open a proof from the review queue | Always; one working tab, "All Pending", listing every Install verification: PENDING (the two scrutiny tabs cannot be opened), filterable by CSP and by verification state | No state change | Per row: the task reference, CSP, track, required days and display payout, when the verification was made, the photo count, and an empty "Fallback in" column. The proof page: the photos, the CSP and install, the identifier on file, the attempt number, a "48-hour fallback clock" card ("left to decide before ₹X releases unverified … The ceiling never resets") and a payout card ("Held pending verification") | The 48-hour release does not exist and the countdown has no deadline to count to; "Held pending verification" never changes, even after the payout is credited. A verification with no proof yet, and one faulted back to the CSP, sit in the same list as proofs waiting for review; nothing shows age | 1 |
| Wiom Hub: confirm proof | Proof review: PENDING (every proof is treated as full scrutiny) | Proof review: PENDING → ACCEPTED; Install verification: PENDING → VERIFIED; the Renewal Validator opens the first window and confirms it, which credits the Installation ISP Renewal Payout (earnings) | "Confirm this recharge proof? This fires Verification Done and releases ₹X to the CSP … cannot be undone", then "Verification confirmed — ₹X released" and back to the queue | ₹X is the display amount; Compensation OS credits its own rate after the Renewal Validator acts. The automatic photo reading's verdict is not shown on the dialog (it always says the reading is pending) | 1 |
| Wiom Hub: fault proof | Proof review: PENDING; a reason chosen (text needed for "Other") | Proof review: PENDING → REJECTED; Install verification stays PENDING; TAS raises the install card | "Submission faulted — CSP notified to resubmit" | The CSP sees it on the card at its next feed refresh; no push follows (the CSP notification service subscribes to no proof event). "Pass to Admin" is never offered, because no review is ever marked reduced scrutiny, and no Wiom Hub page offers the admin approve or reject | 1 |
| Wiom Hub: enable a CSP for verification | The Enable CSPs page (its add button needs a permission; the on and off switch on each row checks none) | No state change; the CSP's next installs need proof (Install verification: (new) → PENDING instead of SKIPPED) | "CSP … added", or the switch flips; "takes effect immediately on the next inbound event" | Switching a CSP off makes its next installs open the first window and credit the Installation ISP Renewal Payout with no proof; anyone who reaches the page can do it (ISS-RECHARGE-63) | 1 |
| Wiom Hub: enrol a CSP in dominance | The CSP is not yet opted in | Dominance choice: (new) → OPTED_IN or NOT_NOW → OPTED_IN | "… enrolled on …"; the payout, "Recharge Length" and plan code | The Renewal Validator reads the choice when it processes an install's seed, not at install: later installs, and installs whose proof is still waiting, get the pilot plan and payout rate. An install already on the flagged-standard proof track keeps that track's 29-day window and its ₹300 card amount, but is paid the pilot rate when its proof is accepted | 1 |

## Wiom CX team

Handles plan refunds and refund disputes (owner ruling, 2026-10-09). Interfaces: Wiom Hub's customer detail
(Plan & Billing, Network Diagnostics, Customer Chat tabs) and Refund Requests.

```mermaid
flowchart LR
  V[Wiom Hub: view plan and billing] --> R[Wiom Hub: refund a recharge]
  ND[Wiom Hub: view network diagnostics] --> V
  CH[Wiom Hub: view the customer's chat] --> V
  R --> Q[Wiom Hub: work the Refund Requests queue]
  Q --> A[Wiom Hub: approve a refund request]
  Q --> J[Wiom Hub: reject a refund request]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: view plan and billing | A customer opened | No state change | Four panels. Plan & Status: the active-plan status with a tooltip, plan type, plan expiry date, last bill paid on, pending amount, PayG flags. Bills: each bill with its dates and a refund button. Transactions: each payment with its status (failed, success, received) and refund status, with details. ISP renewal history (the panel's label uses the retired word; see the terminology file): the connection's ISP renewal tasks from TAS, with columns for a customer recharge time, an ISP renewal date, an ISP expiry date, a status and a "visible from" date | The plan status is the customer backend's active-plan computation, one of four. The ISP renewal history is not a history of ISP renewals: the customer recharge time is when TAS raised the task, the two dates are the claim window TAS fixed at creation whether or not anyone renewed, the status is the payout claim field, which a credit on the connection sets to DISBURSED on tasks nobody claimed as well as the claimed one, and whose SUCCESS can be the bypass that renewed nothing, "visible from" is the window start less three days worked out by the page, and the task's own state is not shown. A failed fetch looks like an empty panel | 2, 6, 8 |
| Wiom Hub: view network diagnostics | A customer opened who is not archived | No state change | Daily data use in megabytes for the customer's Netbox network over a chosen range (from the data-usage aggregator), the Netbox's latest status and ping delay (router outage detection), connected devices per band, and an on-demand speed test | The only service evidence on this workflow's Wiom Hub pages: whether the customer used internet after a recharge or during a pause. Nothing on the pages read joins it to plans, windows or access state | 2, 8 |
| Wiom Hub: view the customer's chat | A customer opened | No state change | The chat messages and buttons the message orchestrator sent the customer | Shows what the customer was told, including reminders and payment-success messages | 2, 5 |
| Wiom Hub: refund a recharge | A plan bought after install (refunding the install-day first-plan payment of the pay-at-install booking groups is address-to-install's, owner ruling 2026-10-10). Plan & Billing's refund button (refund-by-transaction permission) on a bill row with a price, other than the oldest (booking) row and with no request raised; or the customer search page's "Customer Refund" (its own permission), which refunds the active plan | Recharge refund request: (new) → PENDING. No money moves | One of seven fixed reasons (shifting beyond 200 m, poor CSP service or customer dissatisfaction, never activated, activated late, CSP unable to provide service, permanent technical issue, others with free text), refund dates, then a preview (plan, eligible days, per-day amount, refund amount, percentage); then "Refund initiated successfully" (Plan & Billing) or "Refund request raised successfully" (search page) | No refund starts until approval. On Plan & Billing the preview is worked out from the customer's active plan, while the saved request is worked out from the chosen payment's own plan, so the two can differ. The reason is saved only as the request's remarks: no rule, amount or approval reads it. Any dates inside the plan are accepted, past days included, up to the whole plan, so a fully used plan can be refunded in full while its days stay live. Payments older than six months, dates outside the plan, and a second plan-refund request for the same payment are refused; a booking cancel's refund of the same transaction is not checked, so a grouped booking's first plan refunds the booking payment (ISS-RECHARGE-69) | 2 |
| Wiom Hub: work the Refund Requests queue | The refund-request view permission | No state change; listing the queue asks the legacy payment service about every request whose Recharge refund payout: INITIATED, and moves it INITIATED → SUCCESS when the payment reads refunded | "Refund Requests · View and manage plan refund requests": each request with mobile, plan, remarks, amount, who raised it and when, status and refund status; filters by mobile and status; a spreadsheet download; a request page with the plan's dates, "Days Consumed" and "Days Remaining" (the plan's days less the refunded days, and the refunded days: neither is usage), the amounts and the bank reference | Opening one request does not refresh its refund status, and nothing else runs the sync, so a request nobody lists stays INITIATED after the money moved | 2 |
| Wiom Hub: approve a refund request | Recharge refund request: PENDING; the approve permission; refund dates (pre-filled, can be changed, which recomputes the amount) | Recharge refund request: PENDING → APPROVED; Recharge refund payout: (new) → INITIATED; one refund message to the legacy payment service (whole payment when every day is refunded, else a part amount in whole rupees) | "Refund approved successfully" | Saved as APPROVED with the payout INITIATED even when the message failed to send. Approval changes no plan row and tells the CSP platform nothing, so the refunded days stay on both sides | 2 |
| Wiom Hub: reject a refund request | Recharge refund request: PENDING; the reject permission; remarks | Recharge refund request: PENDING → REJECTED | "Refund request rejected" | — | 2 |

## Other Wiom staff (team UNKNOWN)

Wiom Hub pages this workflow touches whose permissions name no team: customer detail's Coupons & Extensions and its
plan setting, a CSP's Pending ISP Tickets tab, the offer engine and CSP Customer Migration. Each needs its own permission; which team holds it is UNKNOWN.

```mermaid
flowchart LR
  CO[Wiom Hub: give the customer a coupon]
  CP[Wiom Hub: change the base plan setting]
  PT[Wiom Hub: view a CSP's pending ISP renewals]
  O[Wiom Hub: create and publish a recharge offer] --> OE[Wiom Hub: end a recharge offer]
  MG[Wiom Hub: migrate customers into the CSP platform]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: give the customer a coupon | The assign-coupon permission; the customer not archived | A rupee discount coupon on the customer's account, usable on a later recharge | "Coupon … assigned successfully"; the coupon in the customer's list | It discounts a recharge; it does not add days | 2 |
| Wiom Hub: change the base plan setting | The update-plan permission | A new plan setting on the customer's Netbox in the customer backend; what it changes for the next recharge is UNKNOWN | "Plan … changed successfully" | — | 2 |
| Wiom Hub: view a CSP's pending ISP renewals | A CSP opened | No state change | The CSP's open ISP renewal tasks: customer, phone and Netbox, a creation date and an ageing (both from the last attention time), a "Blocked Payout Amount" and a status ("Marked — Payout in Process" when the payout claim field reads CLAIMED or DISBURSED, else "Pending — CSP Action") | The amount is TAS's ₹300 constant, not money anyone holds; the dates are the last attention, not creation; tasks for ended connections stay; a "mark complete" action is removed in code | 6 |
| Wiom Hub: create and publish a recharge offer | The offer permissions | Recharge offer: (new) → DRAFT, then DRAFT, PUBLISH_BLOCKED → LIVE or DRAFT → PUBLISH_BLOCKED | "Offer created as draft", "Offer published and live!" or "Failed to publish — offer saved as draft" | The form describes the audience window as days until the plan ends; the server counts days since it ended. The budget it asks for is checked only on the page | 2 |
| Wiom Hub: end a recharge offer | Recharge offer: LIVE; the end permission | Recharge offer: LIVE → ENDED | The offer list with the offer ended | Customers already on its bill lose the extra internet days, untold | 2 |
| Wiom Hub: migrate customers into the CSP platform | The migration permissions | Records in four services in whatever states the job's data gives: the connection, the access record and supply obligation, the Netbox custody row, and ISP renewal task: (new) → ACTION_REQUIRED with the ISP renewal start date typed in. No ISP renewal window is written ([02-lifecycles.md](02-lifecycles.md#connection)) | "Migration initiated" with a job number; insert results per service on request | Skips the state machines | 6 |
