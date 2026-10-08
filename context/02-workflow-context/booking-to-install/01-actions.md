# Booking to Install · Actions

**Status:** DRAFT · **As of:** 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The front-end view: what each actor does on each interface, when it is offered, what it moves, and what the actor
is told. States and transitions are in [02-lifecycles.md](02-lifecycles.md). Booking groups are in
[step 01](steps/01-booking-fee-paid.md).

## Customer

Interfaces: the customer app (payment screens, the install-date page, the chat with its status banner and buttons,
the address, cancel, bill and Wi-Fi pages, the rating sheet); chat messages and pushes; IVR calls (legacy groups).
After the booking fee, almost every screen is a chat message the booking service sends; the app reads only the
booking's status, payment status, group, date and install marker.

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
| Customer app: pay the booking fee | Booking payment status: BOOKING_AMOUNT_PENDING (the step before this workflow). Legacy groups G and H skip it | Booking status: NO_STATUS → VERIFIED; for the plan-at-booking and pay-at-install groups also VERIFIED → CUSTOMER_SLOT_CONFIRMED; Booking payment status: BOOKING_AMOUNT_PENDING → BOOKING_AMOUNT_VERIFIED; Customer booking state: (new) → PAID_NOT_CONFIRMED | A processing screen that asks the payment system every 5 seconds. With no definite result after 30 seconds: a pending screen with a 5-minute countdown while the payment is authorising, otherwise failed. On success, the date page (live groups) or the chat | Success comes from the payment system's check; the app never re-reads the booking and marks it paid on the phone. The screens before payment promise the money back if internet is not installed | 1 |
| Customer app: pick an install date | Every live group: a server-driven page right after payment, with no remote flag. Legacy: older deposit bookings get a native page behind a remote flag (default on); older date-before-payment bookings picked before paying | Booking status: VERIFIED → CUSTOMER_SLOT_CONFIRMED (deposit group) or no change (plan-at-booking and pay-at-install groups already read it); slot confirmed sent to TAS with the date; the connection request if an address already exists | The server's dates; unavailable ones greyed. Then the chat | When the server flags no date available, every date can be picked | 2 |
| Chat: save the address | The chat asks for it after the date (live groups) or after payment (legacy) | Live groups: once the status reads CUSTOMER_SLOT_CONFIRMED, the connection request (Connection: (new) → REQUESTED) and Customer booking state: PAID_NOT_CONFIRMED → AWAITING_CSP_ACTION. Legacy: Booking status: VERIFIED, ADDRESS_PENDING → G2_TRIGGERED, then the request | The banner reads "booking done" | The location check's result is never shown; serviceable or not arrives later as a server message | 2 |
| Customer app: name the Wi-Fi and set the password | The chat asks: on install day for the live groups; after payment for legacy standard bookings | Naming before the address: Booking status: NO_STATUS, UNVERIFIED, VERIFIED → ADDRESS_PENDING. The password: once the Netbox is linked, Booking install marker: BOOKING_CREATE_ACCOUNT → BOOKING_CREATE_SIGNAL, which arms the 24-hour Handshake auto-verify (except slot-first bookings with a date, armed at the first plan); before that, it only stores the password and makes the Handshake code | A name-taken error inline | Nothing tells the customer that a clock now runs that completes the install on the booking side 24 hours later | 2, 6 |
| Customer app: confirm the proposed date | Legacy: a chat button while Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED | Booking status: SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED → CUSTOMER_SLOT_CONFIRMED (group G: → SLOT_CONFIRMED_RECHARGE_PENDING); Install task: AWAITING_CUSTOMER_SLOT_CONFIRMATION → SLOT_CONFIRMED_BY_CUSTOMER; Slot confirmation call: ACTIVE → COMPLETED | The chat continues | The app sends the date stored on the phone | 4 |
| Customer app: choose another date | Legacy: a chat button beside the proposal | The same accept with the customer's date: TAS stores it as the confirmed date and anchors the install deadline on it, without asking the CSP | The date page, then the chat | Nothing tells the CSP the date moved except the changed date on the task | 4 |
| IVR call: answer the date call | Legacy: Slot confirmation call: ACTIVE, up to 4 tries (prod config), each naming the day | Press 1: as Customer app: confirm the proposed date. Press 2: another try. Press 9: Slot confirmation call: ACTIVE → CALLBACK and Slot callback request: (new) → SCHEDULED | A recorded message (its words are outside the code) | **Nobody** calls back after a press 9. After the last unanswered try the call record reads AUTOCONFIRMED while the date stays unconfirmed | 4 |
| Customer app: pay the deposit or install-day payment | A chat bill button on install day: the customer security deposit (deposit group, legacy standard bookings, group G) or the first plan (pay-at-install groups, which pick a plan and pay it as an installation payment). The deposit amount is the one cached on the phone | Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED; Install deposit: PENDING → PAID; Install task: FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE | Processing, then success, failed or pending. Failed says any money taken comes back in 4 to 7 days | The deposit amount is the phone's copy, 0 when missing. The app shows failed when the result is unknown. A zero-deposit group's deposit payment is taken and recorded nowhere (ISS-BOOKING-11) | 6 |
| Customer app: pick and pay the first plan | Legacy only. Group G: after agreeing the date. Group H: deposit and first plan together | Group G: Booking status: SLOT_CONFIRMED_RECHARGE_PENDING → CUSTOMER_SLOT_CONFIRMED and the slot sent to the CSP side. Group H: Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED | Plans for the location with any welcome offer, then the bill | — | 1, 6 |
| Customer app: rate the visit | The rating sheet in chat, after setup | Booking status: NETBOX_CONFIGURED → PARTNER_RATED; the Handshake code is sent in chat (held for an unnamed live-group booking); a repeat rating sends it again, except for the deposit group | The Handshake code, as a chat message | The rating is stored nowhere. The Handshake code reaches the customer only after this rating | 7 |
| In person: read the Handshake code to the Technician | Once the code has arrived in chat | Through Technician's app: enter the Handshake code | — | The booking service's auto-verify can complete the booking side without this act (ISS-BOOKING-14) | 7 |
| Customer app: connect to the Wi-Fi | A "Netbox ready" chat button | No state change | Connected when the phone's network name matches the saved name | — | 7 |
| Customer app: cancel the booking | Chat buttons at any status. Reasons come from the server: price, delay and an unclear process lead to a call request; a wrong address to a change of address; an unavailable date to a dialog that only closes | Serviceable location: Booking status: → BOOKING_CANCELLED and Booking payment status: BOOKING_AMOUNT_VERIFIED, INSTALLATION_PAYMENT_RECEIVED → COMPLETED_REFUND at once; refunds of booking fee, installation payment and deposit. Unserviceable: Booking status: → UNSERVICEABLE_V2, no deposit refund. Both: Connection: REQUESTED → DEACTIVATED or PENDING_INSTALL → PENDING_DEACTIVATION; Install task: → CANCELLED_BY_CUSTOMER | Before confirming: "₹X will not be refunded" when the fee is paid. After: the chat reloads | The booking service refunds the booking fee in full on most paths. Payment status reads refund completed before any refund. No screen shows a refund amount, date or status | 8 |
| Customer app: request a call | From the cancel reasons | Cancel call request: (new) → REQUESTED | Back to the chat | **Nobody** works these requests in the code read | 8 |
| Customer app: read the chat banner | Always | No state change | "Booking incomplete", "booking done", "setup pending", "internet on" (Booking install marker: VERIFY_HAPPY_CODE) or "service stopped" (only BOOKING_CANCELLED and BOOKING_AUTO_CANCELLED) | A system cancel (UNSERVICEABLE_V2) shows "booking done" or "setup pending". No banner covers a refund. An unknown group string runs the default group's screens | 1 to 8 |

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
  AS --> CH["CSP app: change the date"]
  AS --> CA["CSP app: call the customer"]
  AS --> SELF["CSP app: do the install itself"]
  AS --> W(["Technician works it"])
  SELF --> PF["CSP app: upload install proof"]
  W --> PF
  PF --> PAY["CSP app: see the install payout"]
  AS --> DC
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open a new booking | A full-page push or home-feed card when an install task is created; bell inbox items | No state change | Area, address and the customer's date. On Install task: AWAITING_CSP_ACCEPTANCE, a booking card with accept and decline. The home-feed card shows the acceptance window as a countdown on AWAITING_CSP_ACCEPTANCE, AWAITING_SLOT_PROPOSAL and AWAITING_TECHNICIAN_ASSIGNMENT; the push has none. A payout line "₹X on this connection" (remote flag, default off) | Accept and decline on the push only open the detail. The payout line falls back to a fixed ₹750 when the server sends none | 3 |
| CSP app: assign or change the Technician | Install task: AWAITING_TECHNICIAN_ASSIGNMENT, the main path's first CSP act (blocked before acceptance on customer-dated bookings when the app's booking flag is on); change from TECHNICIAN_ASSIGNED onward, even mid-install. The list is every active member of the CSP; a member can be added on the spot | Install task: AWAITING_TECHNICIAN_ASSIGNMENT → TECHNICIAN_ASSIGNED; Allocation: ASSIGNED → ACCEPTED if still ASSIGNED, so Connection: REQUESTED → PENDING_INSTALL; Booking status: CUSTOMER_SLOT_CONFIRMED → INSTALLATION_ROHIT_ASSIGNED | The card reads scheduled (self) or sent to a member, before the server answers | Nothing tells the CSP that naming a Technician is what accepts the booking and stops the acceptance window. The member is not checked against the CSP (ISS-BOOKING-08) | 3, 5 |
| CSP app: accept the booking | Install task: AWAITING_CSP_ACCEPTANCE (CSPs enrolled in the acceptance rollout) | Install task: AWAITING_CSP_ACCEPTANCE → AWAITING_TECHNICIAN_ASSIGNMENT or AWAITING_CSP_ACCEPTANCE → AWAITING_SLOT_PROPOSAL; Allocation: ASSIGNED → ACCEPTED; Connection: REQUESTED → PENDING_INSTALL | The date screen (with the app's booking flag), then team assignment, with no payout amount | Not enrolled: there is no accept step | 3 |
| CSP app: decline or report it cannot be done | One action with reasons from the server, offered from most states before the deposit reads PAID; some reasons first run a check of nearby connections | Before acceptance: Install task: → DECLINED; Allocation: ASSIGNED → UNASSIGNED, a permanent refusal for this connection and a reroute. After: Install task: → INSTALLATION_REPORTED_FAILED; Connection: PENDING_INSTALL → REQUESTED (retries left) or PENDING_INSTALL → PENDING_DEACTIVATION (the fourth failure, code default) | A "booking removed" page with the reason (rollout CSPs) or a "job returned" message | The CSP is not told whether this counted as a decline or a failure, or that the last allowed failure ends the customer's booking with a refund | 3, 8 |
| CSP app: propose a date | Legacy: Install task: AWAITING_SLOT_PROPOSAL; today or tomorrow only, sent with a fixed noon time | Install task: AWAITING_SLOT_PROPOSAL → SLOT_SELECTED; Allocation: ASSIGNED → ACCEPTED; Booking status: G2_TRIGGERED → SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED; Slot confirmation call: (new) → ACTIVE | "Slot sent"; the card shows waiting for the customer before the server answers | Nothing tells the CSP that the customer is called by IVR, or that nothing confirms the date if the customer never answers. The customer can pick another day, which becomes the task's date | 4 |
| CSP app: change the date | Any confirmed date, before arrival, with a change left (count from the server; 1, code default) | No state change: the date moves and the install deadline re-anchors; the booking service gets the new date | "Changing the day is free, n changes left"; the three days after the current date | The reasons are four fixed codes in the app | 4 |
| CSP app: call the customer | After the date is agreed and before close | No state change: a masked call through IVR when the app's IVR flag is on (default on) and it holds a calling code; otherwise the customer's real number | A call; the calling code beside the button | Nothing tells the CSP whether the number it reached was masked | 5 |
| CSP app: do the install itself | Only the assigned person sees the on-site steps, so the owner must have assigned themself | The Technician's rows below, through the CSP app's own copy of the steps | As for the Technician, with three differences: no recharge-information screen (removed in code); no deposit amount on the payment screen; the Handshake-code screen names the retired Technician bonus | RATING_PENDING shows as "installation complete" | 6, 7 |
| CSP app: upload install proof | Install verification: PENDING, within 48 hours | Proof to the Recharge automation service's review; no state change until a reviewer acts | A "claim ₹X" button with the install payout amount; the proof shows under review before the server answers | — | 7 |
| CSP app: see the install payout | After the install closes | No state change | "Installation complete, ₹X earned", from the CSP gateway's commission display | The install-completion credit popup is removed in code | 7 |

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
| Technician's app: open a named install | An install named to them | No state change (the app's accept-assignment call targets a state installs never carry and a route that does not exist) | The install detail with one start button | Any state the app does not know (cancelled, declined, completed, waiting for a date) shows as a new task with start | 5 |
| Technician's app: confirm arrival | Install task: TECHNICIAN_ASSIGNED, after a pay-as-you-go screen to tick that shows a fixed ₹300 | Install task: TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE; Booking status: INSTALLATION_ROHIT_ASSIGNED → INSTALLATION_ROHIT_ARRIVED; Slot confirmation call: ACTIVE → CANCELLED; for the plan-at-booking group, Booking payment status: BOOKING_AMOUNT_VERIFIED → INSTALLATION_PAYMENT_RECEIVED with no money | The selfie screen | The ₹300 is app copy, whatever the customer's group | 5 |
| Technician's app: take the selfie | Install task: ARRIVED_AT_SITE | Install task: ARRIVED_AT_SITE → INSTALLATION_IN_PROGRESS_PRE_FEE | The identity step | — | 6 |
| Technician's app: capture Aadhaar | Install task: INSTALLATION_IN_PROGRESS_PRE_FEE | Install task: INSTALLATION_IN_PROGRESS_PRE_FEE → FEE_COLLECTION_PENDING; Install deposit: NOT_APPLICABLE → PENDING; Booking install marker: BOOKING_ROHIT_ARRIVED → BOOKING_AADHAR_VERIFIED. When Install deposit already reads PAID (plan-at-booking group, or paid early), the task goes straight on to INSTALLATION_IN_PROGRESS_POST_FEE | A screen with the server's deposit amount (₹300 when none), then the payment screen | — | 6 |
| Technician's app: wait for the customer's payment | Install task: FEE_COLLECTION_PENDING. The app asks the CSP side every 10 seconds, with no limit, until Install deposit: PAID | No state change; the customer pays in their own app | Waiting; once payment is detected, a "₹300 security fee" card | The card's amount is app copy, whatever was paid. A payment made before the CSP's first action never reaches TAS, so the screen waits on a paid customer | 6 |
| Technician's app: set up and bind the Netbox | Install task: INSTALLATION_IN_PROGRESS_POST_FEE | Install task: INSTALLATION_IN_PROGRESS_POST_FEE → INSTALLATION_IN_PROGRESS_POST_FEE; the bind links the Netbox to the connection (no custody state moves); a Netbox under recovery has its pickup cancelled | Checks that the Netbox and PPPoE ID are usable | Asset Custody OS ignores a bind for a Netbox in an unexpected state without telling anyone (ISS-BOOKING-10) | 6 |
| Technician's app: take Netbox photos | As above | Install task: INSTALLATION_IN_PROGRESS_POST_FEE → INSTALLATION_IN_PROGRESS_POST_FEE; the wiring-done message | The speed test | — | 6 |
| Technician's app: run the speed test | As above | Install task: INSTALLATION_IN_PROGRESS_POST_FEE → AWAITING_CUSTOMER_OTP; the booking service creates the account and first plan (Booking status: INSTALLATION_ROHIT_ARRIVED → DEVICE_ALLOTED → NETBOX_CONFIGURED) | "Speed is fine", always | A failed test can still be submitted | 6 |
| Technician's app: show the recharge information | After the speed test | No state change | The recharge-information screen, to show the customer | Only the Technician's app has it; the CSP app's copy is removed in code | 6 |
| Technician's app: enter the Handshake code | Install task: AWAITING_CUSTOMER_OTP; sent as soon as 4 digits are typed | Install task: AWAITING_CUSTOMER_OTP → RATING_PENDING; Connection: PENDING_INSTALL → ACTIVE; Netbox custody: CUSTODIED, IDLE, CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF, DEPLOYED → DEPLOYED; the install payout chain starts | A generic "try again" on a wrong code | Tries left are not shown and there is no resend: after the third wrong code (code default) TAS refuses every code and the install is stuck. Any code passes once the booking side has auto-verified (ISS-BOOKING-14) | 7 |
| Technician's app: rate the customer | Install task: RATING_PENDING | Install task: RATING_PENDING → CONNECTION_ACTIVE; Install task status: OPEN → COMPLETED | A notice of a fixed per-task amount and pay dates | The amount comes from app copy, not from any payout record | 7 |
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
| Wiom Hub: search a booking | Always, by mobile number | No state change | Payment and booking fee, date and whether it is confirmed, the CSP (from Connection Lifecycle OS), deposit, refund status read from Booking payment status | Many booking status values show as a bare number or under one label; every BOOKING_CANCELLED reads "cancelled by customer"; "installed" at PARTNER_RATED, which comes before the Handshake; a "refunded" may be the customer cancel's own write; a cancel wipes the address and event times the screen reads. The response carries the Handshake code and Wi-Fi password, kept in the browser | 1 to 8 |
| Wiom Hub: view the installation journey | Always | No state change | The connection state, each install task, and each task's moves with reason and actor | It reads a CSP gateway route that needs no sign-in (ISS-BOOKING-23) | 3 to 8 |
| Wiom Hub: set booking fees | Booking Fee Config permissions | No state change: base fee by category and group in the polygon service | The fee tables | The per-region fees that win at booking have no screen; an unmatched location falls back to ₹10 | 1 |
| Wiom Hub: set refund-timer days | Booking Refund Config permissions | No state change | Days per stage, the stage typed as free text | The timers do nothing when they fire | 1 |
| Wiom Hub: manage CSP feed items | Attention Centre permissions | Deactivates or pushes CSP home-feed items, install items included | — | — | 3 |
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
| Wiom Hub: raise or approve a plan refund | Refund request permissions (approve and reject only) | No booking state moves; the customer backend asks the payment system to refund a plan's transaction | Request and payout status | For grouped bookings the first plan carries the booking-fee transaction, so this can refund money the booking cancel also refunds (ISS-BOOKING-22). No Wiom Hub tool cancels a booking or refunds a booking fee; who handles such a call is UNKNOWN | 8 |
