# Booking to Install · Actions

**Status:** DRAFT · **As of:** 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The front-end view: what each actor does on each interface, when it is offered, what it moves, and what the actor
is told. States and transitions are in [02-lifecycles.md](02-lifecycles.md). Booking groups are in
[step 01](steps/01-booking-fee-paid.md).

## Customer

Interfaces: the customer app (payment screens, the install-date page, the chat with its status banner and buttons,
the address, cancel, bill and Wi-Fi pages, the rating sheet); chat messages and pushes; IVR calls (legacy groups).
Until the install, almost every screen is a chat message the booking service sends, and the app reads only the
booking's status, payment status, group, date and install marker. After the Handshake the same chat switches to the
customer's plan and status from the customer backend (row "use the app after install").

```mermaid
flowchart LR
  P["Customer app: pay the booking fee"] --> D["Customer app: pick an install date"]
  D --> A["Chat: save the address"]
  A --> N["Customer app: name the Wi-Fi and set the password"]
  N --> B["Customer app: pay the deposit or install-day payment"]
  B --> R["Customer app: rate the visit"]
  R --> H["In person: read the Handshake code to the Technician"]
  H --> E(["Internet on"])
  P -.->|"legacy groups"| A
  A -.->|"legacy: CSP proposes"| C["Customer app: confirm the proposed date"]
  A -.->|"legacy: CSP proposes"| IV["IVR call: answer the date call"]
  C -.-> N
  IV -.-> N
  A --> X["Customer app: cancel the booking"]
  X --> CR["Customer app: request a call"]
  X --> END2(["Cancelled; refund by the payment system"])
  G["Customer app: read the chat banner"]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Customer app: pay the booking fee | Booking payment status: BOOKING_AMOUNT_PENDING (the step before this workflow). Legacy groups G and H skip it | Booking status: NO_STATUS → VERIFIED; for the plan-at-booking and pay-at-install groups also VERIFIED → CUSTOMER_SLOT_CONFIRMED; Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED; Customer booking state: (new) → PAID_NOT_CONFIRMED | A processing screen that asks the payment system every 5 seconds. With no definite result after 30 seconds: a pending screen with a 5-minute countdown while the payment is authorising, otherwise failed. On success, the date page (live groups) or the chat | Success comes from the payment system's check, or from the phone's payment library reporting "charged"; the app never re-reads the booking and marks it paid on the phone. When the pending countdown ends the app says "failed, money back in 4 to 7 days" and offers a retry, though the payment can still settle; no Wiom code refunds it, so a retry can charge twice. The screens before payment promise the money back if internet is not installed | 1 |
| Customer app: pick an install date | Every live group: a page right after payment (layout bundled in the app, dates from the booking service), with no remote flag; nothing is pre-selected and the confirm button shows only after a tap. Legacy: older deposit bookings get a native page behind a remote flag (default on); older date-before-payment bookings picked before paying | Booking status: VERIFIED → CUSTOMER_SLOT_CONFIRMED (deposit group) or no change (plan-at-booking and pay-at-install groups already read it); slot confirmed sent to TAS with the date; the connection request if an address already exists | Up to four dates, today (before noon) or tomorrow to today + 3, all shown available; the window is in [step 2](steps/02-address-and-request.md). Then the chat | The page offers every date as open whatever the CSP's capacity | 2 |
| Chat: save the address | The chat asks for it after the date (live groups) or after payment (legacy) | Live groups: once the status reads CUSTOMER_SLOT_CONFIRMED, the connection request (Connection: (new) → REQUESTED) and Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION. Legacy: Booking status: VERIFIED, ADDRESS_PENDING → G2_TRIGGERED, then the request | The banner reads "booking done" | The location check's result is never shown; serviceable or not arrives later as a server message | 2 |
| Customer app: name the Wi-Fi and set the password | The chat asks: on install day for the live groups; after payment for legacy standard bookings | Naming before the address: Booking status: NO_STATUS, UNVERIFIED, VERIFIED → ADDRESS_PENDING. The password: once the Netbox is linked, Booking install marker: BOOKING_CREATE_ACCOUNT → BOOKING_CREATE_SIGNAL, a push of name and password towards the Netbox, and the 24-hour Handshake auto-verify for bookings that are not slot-first with a date; before the Netbox is linked, it only stores the password and makes the Handshake code. These customer credentials are the only ones the Netbox gets | A name-taken error inline | The push has no acknowledgement; the "Netbox ready" message can arrive before it, or after it failed. Nothing tells the customer that a 24-hour clock may complete the install on the booking side | 2, 6 |
| Customer app: confirm the proposed date | Legacy: a chat button while Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED | Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED (group G: → SLOT_CONFIRMED_RECHARGE_PENDING); Install task: AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER; Slot confirmation call: ACTIVE → COMPLETED | The chat continues | The app sends the date stored on the phone | 4 |
| Customer app: choose another date | Legacy: a chat button beside the proposal; also after a confirmed-date or no-arrival breach, when the customer asks in chat to choose another slot | The same accept with the customer's date: TAS stores it as the confirmed date and anchors the install deadline on it, without asking the CSP | A date page offering at most the proposed day and tomorrow (one tile when the proposal is tomorrow; window in [step 4](steps/04-slot.md)); the button reads "Choose {day} {month}". Then the chat | The button suggests a free choice; in practice it can only confirm the CSP's day or move to tomorrow. Nothing tells the CSP the date moved except the changed date on the task | 4 |
| IVR call: answer the date call | Legacy: Slot confirmation call: ACTIVE, up to 4 tries (prod config), each naming the day | Press 1: as Customer app: confirm the proposed date. Press 2: another try. Press 9: Slot confirmation call: ACTIVE → CALLBACK and Slot callback request: (new) → SCHEDULED | A recorded message (its words are outside the code) | **Nobody** calls back after a press 9. After the last unanswered try the call record reads AUTOCONFIRMED while the date stays unconfirmed | 4 |
| Customer app: pay the deposit or install-day payment | A chat bill button on install day: the customer security deposit (deposit group, legacy standard bookings, group G) or the first plan (pay-at-install groups, which pick a plan and pay it as an installation payment). The deposit amount is the one cached on the phone | Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED; Install deposit: PENDING → PAID; Install task: FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE | Processing, then "Payment successful! Amount ₹X", failed or pending. Failed says any money taken comes back in 4 to 7 days. A server chat message confirms the payment only once the booking service records it | "Payment successful" shows when the phone's payment library reports "charged", with no server check, so the customer can be told paid while TAS never hears of it. The deposit amount is the phone's copy, 0 when missing. The app shows failed when the result is unknown. A zero-deposit group's deposit payment is taken and recorded nowhere (ISS-BOOKING-11) | 6 |
| Customer app: pick and pay the first plan | Legacy only. Group G: after agreeing the date. Group H: deposit and first plan together | Group G: Booking status: SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED and the slot sent to the CSP side. Group H: Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED | Plans for the location with any welcome offer, then the bill | — | 1, 6 |
| Customer app: rate the visit | The rating sheet in chat, after setup | Booking status: NETBOX_CONFIGURED → PARTNER_RATED; the Handshake code is sent in chat (held for an unnamed live-group booking); a repeat rating sends it again, except for the deposit group | The Handshake code, as a chat message; the sheet says the rating helps improve service | The rating is stored nowhere. The Handshake code reaches the customer only after this rating; for the zero-deposit groups the message can go out before a code exists, blank | 7 |
| In person: read the Handshake code to the Technician | Once the code has arrived in chat | Through Technician's app: enter the Handshake code | — | The booking service's auto-verify can complete the booking side without this act (ISS-BOOKING-14) | 7 |
| Customer app: connect to the Wi-Fi | A "Netbox ready" chat button | No state change | "Connected" when the phone's network name matches the saved name, then a speed video and congratulations | Nothing checks that internet works; the app moves on even if its account check fails | 7 |
| Customer app: cancel the booking | Chat buttons at any status. Reasons come from the booking service, by booking stage: an unclear process, price, "no need now", a wrong address, delay, other. Price, delay and an unclear process lead to a call request; a wrong address to a change of address. The app also has dialogs for "not available on the date" and "Technician asked me to cancel", but the booking service serves neither reason today. When the server's message hides the cancel popup, the app cancels at once with a fixed reason | Serviceable location: Booking status: → BOOKING_CANCELLED and Booking payment status: BOOKING_AMOUNT_VERIFIED, INSTALLATION_PAYMENT_RECEIVED → COMPLETED_REFUND at once; refunds of booking fee, installation payment and deposit. Unserviceable: Booking status: → UNSERVICEABLE_V2, no deposit refund. Both: Connection: REQUESTED → DEACTIVATED or PENDING_INSTALL → PENDING_DEACTIVATION; Install task: → CANCELLED_BY_CUSTOMER | Before confirming: "₹X will not be refunded" when the fee is paid. After: the chat reloads, then a cancel message with the refund amount | The customer cancel refunds booking fee, installation payment and deposit in full, against the warning. The app ignores the reply's body, so a cancel the booking service refused looks done | 8 |
| Customer app: request a call | From the cancel reasons (price, delay, unclear process); the same screen also has a cancel button that cancels with that reason | Cancel call request: (new) → REQUESTED | "Our team will call you on this number"; back to the chat | **Nobody** works these requests in the code read | 8 |
| Chat: check refund status | A suggestion chip, or the customer asks, once the booking reads cancelled | No state change | "Refund initiated" or "refund completed, ₹X", read from Booking payment status (INITIATED_REFUND or COMPLETED_REFUND); the amount is the stored refund amount, else the deposit amount | After a customer cancel the reply says completed at once, before any refund, then drops back to initiated when the payment system starts the refund, then completed again. The amount can be ₹0 or the deposit alone when no refund amount is stored yet | 8 |
| Customer app: use the app after install | Once the account reads installed, or Booking install marker: VERIFY_HAPPY_CODE | No state change here. "Net not working" in chat starts the service-request intake, which checks the plan, any open or recent request and the Netbox's ping, then raises a request in the tickets service, the start of a service task (hand-off to `service-task-to-resolution`). Plan questions are answered from the active plan (hand-off to `recharge-to-isp-renewal`). The Manage menu offers changing the network name or password, help by phone, and returning the Netbox | The chat banner now comes from the customer backend's status: "Live" for ACTIVE and for any unknown value or failed load, "Net inactive" in grace, refund wording during a Netbox return; it shows the network name. Plan start, expiry and days left on request | "Live" shows whatever the Netbox is doing, and on a failed load. When the customer-status lookup fails or returns unknown, the chat falls back to the booking side, which reads the install as complete and sends no reply at all | 7 |
| Customer app: read the chat banner | Before install | No state change | "Booking incomplete", "booking done", "setup pending", "internet on" (Booking install marker: VERIFY_HAPPY_CODE) or "service stopped" (only BOOKING_CANCELLED and BOOKING_AUTO_CANCELLED) | "Booking done" checks only that an address exists, not payment or date. A system cancel (UNSERVICEABLE_V2) shows "booking done" or "booking incomplete". No banner covers a booking refund (the chat's refund-status reply does). An unknown group string runs the default group's screens When a CSP declines, fails or times out and the booking reroutes, no message reaches the customer and the banner does not change; a system closure sends one message quoting the total paid | 1 to 8 |

## CSP owner

Interfaces: the CSP app (home feed card, full-page push, bell inbox, install detail with its booking screens and
sheets, the on-site steps, masked calling). Every role but Technician can sign in; nothing checks for the owner or
Manager roles.

```mermaid
flowchart LR
  O["CSP app: open a new booking"] --> AS["CSP app: assign or change the Technician"]
  O --> AC["CSP app: accept the booking"]
  O --> DC["CSP app: decline or report it cannot be done"]
  AC --> AS
  O -.->|"legacy, no date"| PR["CSP app: propose a date"]
  PR -.-> AS
  FC["CSP app: read the home-feed card"] --> OA["CSP app: open an install already assigned"]
  OA --> AS
  AS --> CH["CSP app: change the date"]
  AS --> CA["CSP app: call the customer"]
  AS --> SELF["CSP app: do the install itself"]
  AS --> W(["Technician works it"])
  SELF --> PF["CSP app: send ISP renewal proof"]
  W --> PF
  PF --> PAY["CSP app: see the install payout"]
  AS --> DC
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open a new booking | A full-page push or home-feed card when an install task is created; bell inbox items | No state change | Area, address and the customer's date. On the main path (task at AWAITING_TECHNICIAN_ASSIGNMENT) the older push, "another chance to earn", with a button that opens the detail; closing it only dismisses. On Install task: AWAITING_CSP_ACCEPTANCE (enrolled CSPs) a booking push with accept and decline. The home-feed card shows the acceptance window on AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL and AWAITING_TECHNICIAN_ASSIGNMENT as "this will be removed in n hours"; the push has none. A payout line "₹X on this connection" (remote flag, default off) | On the enrolled CSPs' booking push, "I can install this connection" does not accept: it opens the detail, where the CSP must accept again; closing that push says the booking "stays with you for 4 hours", a number fixed in the app while the real acceptance window is a server setting. The payout line falls back to a fixed ₹750 when the server sends none | 3 |
| CSP app: read the home-feed card | Always, one card per install task | No state change | The card's colour: amber when Install badge reads URGENT; red ("overdue") when the badge still reads NORMAL and the task's deadline, the end of the slot day, has passed. The CSP gateway works out the red at read time; TAS never stores it. On a red card the status line is a countdown, a red countdown saying the task will be removed in n days (or hours), until the install deadline; otherwise the state's reason line. For a teammate's task the line names the state ("Wait for installation day" at TECHNICIAN_ASSIGNED even after the day). A final task stays as a greyed card on the feed for 7 days (CSP gateway setting), then in the archive up to 30 days ("Booking cancelled by the system" for a system cancel; no reason line, because the closing reason is not filled) | Amber never turns red: a task whose badge fired before the slot day stays amber after the day passes. Red does not mean anyone is told; it means the 72-hour removal clock is running. At ARRIVED_AT_SITE the line shows the literal "{name}" placeholder | 3, 5, 8 |
| CSP app: open an install already assigned | Any open install task | No state change (it marks the task's attention items seen) | A state banner ("Technician set; waiting for the slot day", "Team arrived", "Installation in progress, {name} is working on it"); an "Updates" timeline built from TAS's attention log ("{name} is working on this", "Technician reached site", "Fee pending"); the date with "Change"; the assignee's name with "Change" and a call-the-Technician button; the customer contact. Only the person assigned gets a start or resume button | The timeline fills every row's name with the current assignee, even on older rows, and never says who acted; it has no entry for the red card. A non-assignee cannot see the on-site steps at all | 5, 6 |
| CSP app: assign or change the Technician | Install task: AWAITING_TECHNICIAN_ASSIGNMENT, the main path's first CSP act (blocked before acceptance on customer-dated bookings when the app's booking flag is on); change from TECHNICIAN_ASSIGNED onward, even mid-install. The list is every active member of the CSP; a member can be added on the spot. The sheet ("Who will do the installation?") opens with the signed-in user pre-selected, also when changing an assignee; its one button reads "Send to team" | Install task: AWAITING_TECHNICIAN_ASSIGNMENT → TECHNICIAN_ASSIGNED (or a change of assignee, same state); Allocation: ASSIGNED → ACCEPTED if still ASSIGNED, so Connection: REQUESTED → PENDING_INSTALL; Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED; the customer gets the new Technician's name and number | The card reads "scheduled today" (self) or sent to a member, before the server answers, whatever the slot day | Tapping "Send to team" without choosing a row assigns the person tapping, so an Admin who opens "Change" to look ends up as the doer and the teammate is taken off. Nothing tells the CSP that naming a Technician is what accepts the booking and stops the acceptance window. The member is not checked against the CSP (ISS-BOOKING-08) | 3, 5 |
| CSP app: accept the booking | Install task: AWAITING_CSP_ACCEPTANCE (CSPs enrolled in the acceptance rollout) | Install task: AWAITING_CSP_ACCEPTANCE → AWAITING_TECHNICIAN_ASSIGNMENT or AWAITING_CSP_ACCEPTANCE → AWAITING_SLOT_PROPOSAL; Allocation: ASSIGNED → ACCEPTED; Connection: REQUESTED → PENDING_INSTALL | The app at once shows the task waiting for a Technician, then the date screen (with the app's booking flag) and team assignment, with no payout amount | For a booking with no date the server moves the task to AWAITING_SLOT_PROPOSAL, not what the app first shows. Not enrolled: there is no accept step | 3 |
| CSP app: decline or report it cannot be done | One action with reasons from the server, offered from most states before the deposit reads PAID; some reasons first run a check of nearby connections | Before acceptance: Install task: → DECLINED; Allocation: ASSIGNED → UNASSIGNED, a permanent refusal for this connection and a reroute. After: Install task: → INSTALLATION_REPORTED_FAILED; Connection: PENDING_INSTALL → REQUESTED (retries left) or PENDING_INSTALL → PENDING_DEACTIVATION (the fourth failure, code default) | Before submitting, for some reasons (rollout CSPs): "customer unreachable? We will talk to the customer and connect you; the connection stays with you; no effect on quality", with "I'll wait" or "don't install"; "customer refused? We will talk to the customer; if your reason is right your service standing is not affected". After: "booking removed; bookings near this place won't be sent to you" (before acceptance), "connection taken back; we will talk to the customer" (after), or a "job returned" message | No code talks to the customer: "I'll wait" and "let Wiom talk to the customer" only log an analytics event. Quality OS counts a reported failure against the CSP only when its reason is on Quality OS's attributable list and a Technician was assigned; a reason missing from the list, or no Technician, leaves it unscored. The list holds reason texts (only "no one free to install it" counts) while TAS sends reason codes, so in code most reports go unscored (inferred). The refusal is for this one connection, not the area. The CSP is not told that the last allowed failure ends the customer's booking with a refund | 3, 8 |
| CSP app: propose a date | Legacy: Install task: AWAITING_SLOT_PROPOSAL; today or tomorrow only, sent with a fixed noon time | Install task: AWAITING_SLOT_PROPOSAL → SLOT_SELECTED; Allocation: ASSIGNED → ACCEPTED; Booking status: G2_TRIGGERED → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED; Slot confirmation call: (new) → ACTIVE | "Slot sent"; the card shows waiting for the customer before the server answers | On a live booking with no date yet, the booking service ignores the proposal: the customer never sees it, and the CSP is not told. The today-or-tomorrow limit is the app's alone; TAS accepts any date. Nothing tells the CSP that the customer is called by IVR, or that nothing confirms the date if the customer never answers. The customer can pick another day, which becomes the task's date | 4 |
| CSP app: change the date | The app shows the "Change" link only on customer-dated tasks, before arrival, with a change left (count from the server; 1, code default); TAS would accept it on any confirmed date | No state change: the date moves and the install deadline re-anchors; the customer gets a date-changed message | Four fixed reasons (the server's fifth, "other", is never offered), nothing pre-selected; the three days after the current date; then "the day has been changed" | When the current date has passed, the app offers days the server refuses; it never offers tomorrow when the current date is later | 4 |
| CSP app: call the customer | After the date is agreed and before close | No state change: a masked call through IVR when the app's IVR flag is on (default on) and it holds a calling code; otherwise the customer's real number | A call; the calling code beside the button | Nothing tells the CSP whether the number it reached was masked | 5 |
| CSP app: do the install itself | Only the assigned person sees the on-site steps, so the owner must have assigned themself | The Technician's rows below, through the CSP app's own copy of the steps | As for the Technician, with three differences: no recharge-information screen (removed in code); no deposit amount on the payment screen; the Handshake-code screen names the retired Technician bonus | RATING_PENDING shows as "installation complete". After rating, the app says "installation submitted, Wiom is checking", but for a listed CSP the next server step waits for the CSP's photo of its ISP renewal; nothing in the server pays the bonus the Handshake-code screen names | 6, 7 |
| CSP app: send ISP renewal proof | Install task verification: PENDING (CSPs on the verification list) | A photo of the CSP's ISP renewal for this connection to the Recharge automation service, which checks it in `recharge-to-isp-renewal`; no state change here until a person accepts it | "Send photo proof of ISP renewal to claim ₹X"; "₹X will be added to your wallet as soon as it is verified"; under review, "result within 48 hours"; after a rejection, "Proof rejected, resubmit" | Nothing releases an unreviewed proof, so "within 48 hours" has nothing behind it. The amount is the Recharge automation service's figure, with a ₹750 fallback in the CSP gateway; the wallet credit is Compensation OS's own rate, written later | 7 |
| CSP app: see the install payout | After the install closes | No state change | "Credited" as soon as the review passes, from the CSP gateway | The label appears before Compensation OS writes the credit, and its amount is not the one credited | 7 |

## Admin

Interfaces: the CSP app, as the owner (Manager and Manager Plus).

```mermaid
flowchart LR
  A["CSP app: every owner action"] --> B(["Moves the owner's install tasks"])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: every owner action | As for the CSP owner | As for the CSP owner | As for the CSP owner | Payouts land on the CSP; no record names the Admin who acted | 3 to 8 |

## Technician

Interfaces: the Technician's app, for installs named to them. It offers no decline, failure report, cancel on site,
date change or reassignment.

```mermaid
flowchart LR
  O["Technician's app: open a named install"] --> AR["Technician's app: confirm arrival"]
  AR --> S["Technician's app: take the selfie"]
  S --> K["Technician's app: capture Aadhaar"]
  K --> P["Technician's app: wait for the customer's payment"]
  P --> N["Technician's app: set up and bind the Netbox"]
  N --> PH["Technician's app: take Netbox photos"]
  PH --> SP["Technician's app: run the speed test"]
  SP --> RI["Technician's app: show the recharge information"]
  RI --> HC["Technician's app: enter the Handshake code"]
  HC --> RT["Technician's app: rate the customer"]
  RT --> E(["Install task closed"])
  O --> CA["Technician's app: call the customer"]
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Technician's app: open a named install | An install named to them | No state change (the app's accept-assignment call targets a state installs never carry and a route that does not exist) | The install detail: a state banner and one start or resume button | Any state the app does not know (TECHNICIAN_ASSIGNED, cancelled, declined, completed) shows "New task assigned" with start. INSTALLATION_REPORTED_FAILED shows "Overdue" and, in the contact section, "Installation complete" | 5 |
| Technician's app: confirm arrival | Install task: TECHNICIAN_ASSIGNED, after a pay-as-you-go screen to tick ("the customer pays only the ₹300 security fee; no other payment") and a 3-pin plug check | Install task: TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE; Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED; Slot confirmation call: ACTIVE → CANCELLED; for the plan-at-booking group, Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED with no money | The selfie screen | The ₹300 and "no other payment" are app copy, whatever the group: the plan-at-booking group pays no deposit and the pay-at-install groups pay their first plan on the day | 5 |
| Technician's app: take the selfie | Install task: ARRIVED_AT_SITE | Install task: ARRIVED_AT_SITE → INSTALLATION_IN_PROGRESS_PRE_FEE | The identity step | — | 6 |
| Technician's app: capture Aadhaar | Install task: INSTALLATION_IN_PROGRESS_PRE_FEE | Install task: INSTALLATION_IN_PROGRESS_PRE_FEE → FEE_COLLECTION_PENDING; Install deposit: NOT_APPLICABLE → PENDING; Booking install marker: BOOKING_ROHIT_ARRIVED → BOOKING_AADHAR_VERIFIED. When Install deposit already reads PAID (plan-at-booking group, or paid early), the task goes straight on to INSTALLATION_IN_PROGRESS_POST_FEE | The button reads "check details" but only submits. Then a screen with the server's deposit amount (₹300 when none) and "N days of internet from now", then the payment screen | The days shown come from a CSP gateway constant: 14 for the older deposit groups, 2 for everyone else, live deposit group included; no plan record backs it | 6 |
| Technician's app: wait for the customer's payment | Install task: FEE_COLLECTION_PENDING. The app asks the CSP side every 10 seconds, with no limit, until Install deposit: PAID | No state change; the customer pays in their own app | "Ask {name} ji to pay through the Wiom app", with a spinning payment step; a "Help" button that dials the Wiom PTL team's Trustline; an X that asks whether to stop setup. Once payment is detected, a "₹300 security fee" card | "Stop setup" only leaves the wizard on the phone (it can be resumed) and logs an analytics event; nothing reaches TAS, so the task stays FEE_COLLECTION_PENDING. Nothing in code lets the Trustline release a waiting task. The card's amount is app copy, whatever was paid. A payment made before the CSP's first action never reaches TAS, so the screen waits on a paid customer | 6 |
| Technician's app: set up and bind the Netbox | Install task: INSTALLATION_IN_PROGRESS_POST_FEE | Install task: INSTALLATION_IN_PROGRESS_POST_FEE → INSTALLATION_IN_PROGRESS_POST_FEE; the bind links the Netbox to the connection (no custody state moves); a Netbox under recovery has its pickup cancelled | Checks that the Netbox and PPPoE ID are usable; an optical-power reading outside −25 to −8 dBm blocks the step with "you cannot install outside this range" | Asset Custody OS ignores a bind for a Netbox in an unexpected state without telling anyone (ISS-BOOKING-10). The optical-power block exists only in the app; TAS accepts the reading and only marks the install ineligible for the rating and optical-power check | 6 |
| Technician's app: take Netbox photos | As above | Install task: INSTALLATION_IN_PROGRESS_POST_FEE → INSTALLATION_IN_PROGRESS_POST_FEE; the wiring-done message | The speed test | — | 6 |
| Technician's app: run the speed test | As above | Install task: INSTALLATION_IN_PROGRESS_POST_FEE → AWAITING_CUSTOMER_OTP; the booking service creates the account and first plan (Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED → NETBOX_CONFIGURED) | "Speed is fine" on any non-zero result, then a yes or no question | The Netbox itself runs the test over the line (the app reaches it through the Netbox), so it says nothing about the Wi-Fi to any phone. A failed test can still be submitted; a 90 Mbps threshold is configured in TAS, but no code reads it | 6 |
| Technician's app: show the recharge information | After the speed test | No state change | "The customer can now use the internet for the next N days; after that they recharge as they wish" | N is the same CSP gateway constant (14 or 2), not the first plan's real length. Only the Technician's app has this screen; the CSP app's copy is removed in code | 6 |
| Technician's app: enter the Handshake code | Install task: AWAITING_CUSTOMER_OTP; sent as soon as 4 digits are typed | Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING; Connection: PENDING_INSTALL → ACTIVE; Netbox custody: CUSTODIED, IDLE, CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF, DEPLOYED → DEPLOYED; the install payout chain starts | A generic "try again" on a wrong code | Tries left are not shown and there is no resend: after the third wrong code (code default) TAS refuses every code and the install is stuck. Any code passes once the booking side has auto-verified (ISS-BOOKING-14) | 7 |
| Technician's app: rate the customer | Install task: RATING_PENDING; no star pre-selected | Install task: RATING_PENDING → CONNECTION_ACTIVE; Install task status: OPEN → COMPLETED; a rating below 4 marks the install ineligible in the rating and optical-power check | "Now rate your own experience", then a notice promising a fixed ₹20 per task done in time, credits on dated pay runs, and CSP-paid amounts later | The copy frames the stars as the Technician's experience, but TAS stores them as the customer's rating. No code in the snapshot pays the ₹20 or the dated credits; the dates have passed | 7 |
| Technician's app: call the customer | A connection exists and the install is open | No state change: masked through IVR when the flag is on and a calling code exists; otherwise the real number | A call | As for the CSP | 5 |

## Wiom Ops user

Interfaces: Wiom Hub (Booking Detail Search, Installation Journey, Booking Fee Config, Booking Refund Config,
Attention Centre, message templates and workflows, Supply Chain Tasks). **No Wiom Hub screen cancels a booking,
reassigns its CSP or changes its date.** Wiom Hub mounts every route for any signed-in user (ISS-BOOKING-23).

```mermaid
flowchart LR
  S["Wiom Hub: search a booking"] --> J["Wiom Hub: view the installation journey"]
  F["Wiom Hub: set booking fees"]
  R["Wiom Hub: set refund-timer days"]
  AT["Wiom Hub: manage CSP feed items"]
  M["Wiom Hub: edit booking messages"]
  T["Wiom Hub: mark unserviceable or reject a task"] --> NO(["Nothing happens"])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: search a booking | Always, by mobile number | No state change | Payment and booking fee, date and whether it is confirmed, the CSP (from Connection Lifecycle OS), deposit, refund status read from Booking payment status | Many booking status values show as a bare number or under one label; a refunded booking still reads "Booking Fee Paid"; the refund amount is never shown and the refund time only for the automatic refund; the cancel time can come from a CSP-decline event; every BOOKING_CANCELLED reads "cancelled by customer"; "installed" at PARTNER_RATED, which comes before the Handshake; a "refunded" may be the customer cancel's own write; a cancel wipes the address and event times the screen reads. The response carries the Handshake code and Wi-Fi password, kept in the browser | 1 to 8 |
| Wiom Hub: view the installation journey | Always | No state change | The connection state, each install task, and each task's moves with reason and actor | It reads a CSP gateway route that needs no sign-in (ISS-BOOKING-23) | 3 to 8 |
| Wiom Hub: set booking fees | Booking Fee Config permissions | No state change: base fee by category and group in the polygon service | The fee tables | The per-region fees that win at booking have no screen; an unmatched location falls back to ₹10 | 1 |
| Wiom Hub: set refund-timer days | Booking Refund Config permissions | No state change | Days per stage, the stage typed as free text | The timers do nothing when they fire | 1 |
| Wiom Hub: manage CSP feed items | Attention Centre menu | Deactivates or pushes attention-framework items (bell inbox and pushes); install cards on the CSP's home feed come from TAS through the CSP gateway and are not touched | Deactivate has no confirmation; manual send asks to confirm only for all CSPs or more than 100 | The deactivate permission check always passes in code and manual send has none; the attention framework checks only one shared key, so any Hub user can clear or push CSP feed items (ISS-BOOKING-23) | 3 |
| Wiom Hub: edit booking messages | Message template and workflow permissions | No state change: the chat content the booking service sends | — | — | 1 to 8 |
| Wiom Hub: mark unserviceable or reject a task | Supply Chain Tasks permissions | Nothing: both call routes that do not exist in the legacy task service | — | The intended path (a mark-unserviceable message) would give Booking status: → UNSERVICEABLE_V2 with a full refund | 8 |
| Wiom Hub: callback requests and change a date | None: removed from the menu, route commented out | Would confirm a date for the customer (Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED) | — | So IVR callback requests reach no one | 4 |

## Wiom CX user

Interfaces: Wiom Hub (Customer Detail, Refund Requests).

```mermaid
flowchart LR
  C["Wiom Hub: read the customer's chat"]
  R["Wiom Hub: raise or approve a plan refund"] --> P(["Payment system refunds"])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Wiom Hub: read the customer's chat | Always | No state change | The booking chat, and install photos with a permission | — | 1 to 8 |
| Wiom Hub: raise or approve a plan refund | Refund request permissions (approve and reject only); per-bill "Initiate refund" in Plan and Billing raises and starts a refund in one step with no approval, its permission checked only in the browser | No booking state moves; the customer backend asks the payment system to refund a plan's transaction | Request and payout status | For grouped bookings the first plan carries the booking-fee transaction, so this can refund money the booking cancel also refunds (ISS-BOOKING-22). No Wiom Hub tool cancels a booking or refunds a booking fee; who handles such a call is UNKNOWN | 8 |
