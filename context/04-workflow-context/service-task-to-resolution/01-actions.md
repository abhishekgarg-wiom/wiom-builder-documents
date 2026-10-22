# Service Task to Resolution · Actions

**Status:** DRAFT · **As of:** 2026-10-14 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The front-end view: what each actor does on each interface, when it is offered, what it moves, and what the actor
is told. States and transitions are in [02-lifecycles.md](02-lifecycles.md).

## Customer

Interfaces: the customer app's chat (the app's home screen once a customer is installed or recharging; a
server-driven flow of messages and buttons, with no screen of its own for a problem), the customer app's rating
screen, a phone call to the helpline, an IVR call with an IVR PIN, and messages (chat, push, text). The customer app
has no list of past records: earlier records appear only as earlier chat messages. Its support-chat icon is not an
entry to this workflow: in the code read it shows only on booking screens and opens the pre-booking support chat, which has no
problem flow.

```mermaid
flowchart LR
  R[Customer app chat: report an internet problem] --> G{Gates}
  G -->|plan expired| RC([Recharge prompt])
  G -->|open record| OC[IVR call: key in the IVR PIN]
  G -->|resolved recently| SI[Customer app chat: same issue]
  G -->|no recent ping| NB[Customer app chat: follow the Netbox steps]
  G --> PK[Customer app chat: pick the problem]
  NB --> CR[Customer app chat: create the record]
  PK --> CR
  PK --> OK[Customer app chat: say the internet works now]
  OK --> FX([No record])
  HL[Customer app chat: call the helpline] --> H[Helpline call: report no internet]
  H --> W
  CR --> W{Waits}
  SI --> W
  W --> OC
  W --> CE[Customer app chat: call the executor]
  W --> RT[Customer app: rate the resolution]
  W --> RO[Customer app chat: reopen the record]
  W --> SF[Customer app chat: say it still does not work]
  RT --> END([Record closed])
  RO --> W
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Customer app chat: report an internet problem | The customer types in the chat. The booking service's enhanced chat (on by `code default`) classifies free text with a language model; text read as an internet problem starts the flow when the customer is active, active with a pickup raised, or inactive after expiry, and the app is at or above the chat version gate (3042, `code default`). Older apps get the help message; other customer states get their state's fallback. A "start again" button in the flow runs the same gates | Chat session: (new) → A, then the gates in one request: Chat session: A → B, B → C, C → C_ASK_SAME or C → D, D → E or D → D_ASK_NETBOX. An expired plan, or an open record, deletes the session; any later free text also deletes it | One message: a recharge prompt (expired plan); the open record with its turnaround time, then an IVR PIN message and a contact card; "same issue?" about a resolved record updated in the last 48 hours; "is your Netbox on?"; or the problem choice | The open-record check sees only the legacy tickets service's newest record and two internet subtypes, so the check can miss an open record from IVR or the Wiom CX team (ISS-SERVICE-30 (Medium)). The turnaround time shown is 4 hours for any type. The IVR PIN message comes only when an IVR PIN is shown ([IVR PIN](02-lifecycles.md#ivr-pin)); the contact card carries the CSP Admin's or owner's real number (ISS-SERVICE-10 (Critical)). Nothing says whether an area outage is known; the ping result is never shown | 1 |
| Customer app chat: follow the Netbox steps | After "is your Netbox on?", with the chat session alive | No state change: self-help messages, and a ping recheck after which the booking service sends the problem choice (pinged recently) or the Netbox question again | The next server message | A ping error looks the same as a Netbox that is off. An expired session gets an "expired" message instead | 1 |
| Customer app chat: pick the problem | Chat session: E | No state change: the app keeps the choice (supply down or frequent disconnection) and asks the message orchestrator for the self-help messages | Self-help steps, then "is it working now?" | The booking service records nothing about what the customer tried (ISS-SERVICE-39 (Low)) | 1 |
| Customer app chat: say the internet works now | After the self-help steps | No state change: a closing message from the message orchestrator | A closing message | — | 1 |
| Customer app chat: create the record | Chat session: D_ASK_NETBOX or E, with the session alive (60 minutes after the last update, `code default`) | Chat session: D_ASK_NETBOX, E → TICKET_CREATE; Legacy service record: (new) → OPEN (supply down as the service type, frequent disconnection as the others type, both in the CSP queue, from chat); Service task: (new) → INTAKE; the booking service deletes the session | A confirmation with the record and a turnaround time (4 or 24 hours) | No contact number for chat-created records. Nothing says who will come or when. If the app lost the choice it sends supply down. If the legacy tickets service fails to create the record, the customer is told nothing (ISS-SERVICE-60 (Medium)); an expired session gets an "expired" message | 1, 2 |
| Customer app chat: same issue | Chat session: C_ASK_SAME, with the session alive | Chat session: C_ASK_SAME → TICKET_CREATE; Legacy service record: RESOLVED, CLOSED → OPEN (from chat); Service task: (new) → INTAKE (a reopen, linked to the earlier task when inside its window) | A reopen message, with the IVR PIN when one is shown | The booking route reopens any record named, for any account (ISS-SERVICE-09 (Critical)). A record resolved more than 48 hours ago is refused with a "not allowed" message, though the chat offered "same issue?" because the record was updated within 48 hours (ISS-SERVICE-63 (Medium)) | 7 |
| Customer app chat: reopen the record | A message carries this button with a record's identifier (which messages carry it is message-orchestrator data, UNKNOWN in code) | Legacy service record: RESOLVED, CLOSED → OPEN, sent by the app straight to the legacy tickets service with no source, so its default source and 48-hour window apply; Service task: (new) → INTAKE | The customer's tap posted as a reply only on success; a reopen message from the legacy tickets service with the executor's number | Past 48 hours the legacy tickets service refuses and sends a "not allowed" message. The legacy tickets service checks only that the caller is signed in, not whose record it is (ISS-SERVICE-09 (Critical)) | 7 |
| Customer app chat: say it still does not work | A message about an earlier record carries this button | No state change in the code read: the app asks the message orchestrator for a message workflow named for a reopen, whose content is data (UNKNOWN in code) | Whatever that workflow sends | Nothing in the code read reopens the record (ISS-SERVICE-59 (Medium)) | 7 |
| Customer app chat: call the executor | A message carries the executor's number in a call card | No state change: with the masked number flag on (off by `code default`) the app asks the customer backend for a masked number, which the IVR service bridges only where IVR PINs are shown ([IVR PIN](02-lifecycles.md#ivr-pin)); otherwise the phone dials the number itself; an empty number dials the helpline | A call | The number is the CSP Admin's or owner's, not a Technician's (ISS-SERVICE-10 (Critical)) | 3 |
| Customer app chat: call the helpline | Always, from the chat's call icon; also a chat button whose action is named "create new" | No state change: the phone dials the helpline | A call | The "create new" button creates nothing: it only opens the dialler | 1 |
| IVR call: key in the IVR PIN | The legacy tickets service sent an IVR PIN (it sends only a shown one: [IVR PIN](02-lifecycles.md#ivr-pin)) | No state change: the IVR service connects to the named Technician, else the CSP owner, then the CSP's managers | A connected call | Whether naming a Technician repoints the IVR PIN is UNKNOWN (no subscription in the code read) | 3 |
| Helpline call: report no internet | Always, for a routed inbound call | The IVR service's helpline call flow routes the call, by checks in its code, to a stage ([step 1](steps/01-problem-raised.md#2-flow)); the stage's queue data names the call queue and the half-record's title, folder and queue. For every stage but unregistered, the IVR service raises a Kapture half-record through the newer record service; the legacy tickets service's Kapture webhook then makes it a legacy record: Legacy service record: (new) → OPEN. It reaches the CSP (Service task: (new) → INTAKE) only in, or once moved to, the CSP queue, and only with a title in Support Resolution OS's title map | The call queue its stage names; what plays there and who answers sit with the call provider and the queue data, outside the code read | High-pain routing sends a repeat caller (a fifth call today, a fifth call day in a week, or an open record past the high-pain age) to its own stage, but counts calls from one number only: chat, Kapture and calls from another number do not count, and every call still raises its own half-record (what the newer record service does with repeats is UNKNOWN). A caller whose Netbox does not ping while its Outage flag is set goes to the Outage stage, with a count of that day's Outage calls. A failed lookup routes the call as an unregistered caller's and raises no half-record (ISS-SERVICE-68 (Medium)). Whether a CSP is ever sent depends on the half-record's configured title and queue and the Wiom CX team's disposition (a record still in the call-centre queue 2 hours on, with an existing-customer disposition, is closed with no CSP sent: [Legacy service record](02-lifecycles.md)), or on the internet-down conversion, a call provider's route that re-sends the call's half-record as an open internet-supply-down record by settings, with no agent ([step 1](steps/01-problem-raised.md#2-flow)). The chat's open-record check misses it when its title or subtype is not one of the two internet ones, so the customer can raise the problem again in chat | 1 |
| Customer app: rate the resolution | A message carries the rating button with a record's identifier: the legacy tickets service's "resolved" workflow carries the identifier (which button it shows is data, UNKNOWN), or the customer types about rating and the chat finds a record resolved within 2 days. The rating screen opens for any record id a message carries, any number of times | The rating service saves the rating; then Legacy service record: RESOLVED, OPEN → CLOSED; the customer backend forwards the rating, whether or not the rating service saved it, through the CSP gateway to Quality OS against the customer's current CSP and latest connection, where it counts in the CSP's customer-rating metric | Stars and reasons; on success, back to the chat | The rating link depends on the legacy record resolving, which a CSP's Resolve does not do (ISS-SERVICE-16 (High)). A failed rating or close shows nothing; a saved rating with a failed close leaves the record RESOLVED. The customer backend takes the account from the request and counts every post, and the CSP credited is whoever holds the customer now, not the CSP that worked the record (ISS-SERVICE-61 (Critical)). The forward drops the record, so Quality OS cannot tie the rating to a task (ISS-SERVICE-41 (Low)) | 7 |
| Messages: read updates | Always | No state change | Record created; TAT breach (once, if the legacy record is still OPEN at 4 or 24 hours); resolved (from the legacy tickets service's resolve paths); an apology quoting extra internet hours after a service-type record resolves | Nothing tells the customer when the CSP resolves, when the case is escalated or taken over, or that a Technician was named. The apology promises hours that no code in the snapshot adds (ISS-SERVICE-23 (High)) | 4, 5, 7 |

## CSP owner

Interfaces: the CSP app (home feed card, the older-work archive, the restore drilldown with its timeline, the team
sheet, the Netbox swap screens, the quality screen on the home strip), pushes, and phone calls.

```mermaid
flowchart LR
  AR[CSP app: see older work] --> P[CSP app: open the restore task]
  QS[CSP app: see the quality status] --> QE([Counts seen, no task named])
  P --> ST[CSP app: send to team, picking self]
  P --> SM[CSP app: send to team, picking a member]
  P --> AM[CSP app: add a team member]
  AM --> SM
  P --> HE[CSP app: open Help from the task]
  P --> RS[CSP app: Resolved]
  ST --> RS
  SM --> CM[CSP app: change the member]
  CM --> RS
  P --> CC[CSP app: call the customer]
  P --> CX[CSP app: call the executor]
  P --> SW[CSP app: start a Netbox swap]
  SW --> CF[CSP app: confirm the Netbox is swapped]
  CF --> RT[CSP app: retry the check]
  RT --> SA[CSP app: self-attest]
  CF --> LV[CSP app: leave or continue the swap]
  CF --> HP[CSP app: ask for help during a swap]
  CF --> DONE([Swap committed, task resolved])
  SA --> DONE
  RS --> V([Shown as verifying, then resolved])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open the restore task | Any state; from a feed card (the card has no button of its own), a push, the older-work archive, or the card list behind an overdue or unseen-updates banner | No state change; an acknowledgement clears the unread count | A banner by state; the issue; for a recharge-expired task "Customer's recharge has expired — visit anyway"; for an adapter task a list of what to carry; address and map; contact, with the IVR PIN when one reads back; the Netbox ID, the customer's number with its last five digits showing and the internet-provider identifier, in every state; the deadline; the executor; the timeline, newest first, in TAS's own words. The feed card's line reads "Send to team", "Fix the issue", "Fix the issue soon" in the last hour, or overdue; after an agent closure, "Customer says internet is working" with an unread badge. The feed is one list across every task family (restore, pickup, ISP renewal, install), most recent attention first and nothing else: an action on the card, an urgent or overdue mark, a nudge, an escalation's unread bump or a Kapture closure moves it to the top, whatever its deadline; a cancellation or the CSP's own resolve leaves it where it was. The screen loads once and does not refresh while open | The restore task screens show no earnings or quality impact; the CSP's quality status sits on a separate screen (CSP app: see the quality status) that names no task. The card's line is written to carry the fix-by time ("• by …", "• … remaining"), but the CSP gateway sends no deadline on a restore card, so the time shows only once the CSP has opened that task's drilldown (ISS-SERVICE-67 (Low)); the drilldown shows the deadline. Each restore task is its own card, one per connection: the incident card the CSP app and the CSP gateway can render, grouping cards under one incident key with an affected count, never appears, because nothing in TAS feeds it ([step 2](steps/02-service-task-created.md#5-upstream-downstream-and-interfaces)). Nothing in the feed's order tells the CSP which restore task is due first; TAS sorts by deadline only the overdue tasks it passes to the overdue banner (up to 10). Escalation never shows (the tier arrives empty). A cancelled task's banner says "Issue resolved / Connection is back online" while its card line can say "Platform takeover" or "Reassigned" ("given to someone else"), though no other holder exists (ISS-SERVICE-18 (High)); an unknown state shows "Verification in progress". "Customer says internet is working" shows on every Kapture closure, though the Wiom CX team closes most without asking the customer (ISS-SERVICE-50 (High)). In closure states the contact hint reads "Installation complete" and the deadline line "Your work is complete". The executor shows as self until a Technician is named. The response carries the customer's raw number (ISS-SERVICE-10 (Critical)). The recharge-expired notice and the kit list reach the CSP app only, never the Technician App (ISS-SERVICE-57 (Medium)) | 2, 3, 4, 5 |
| CSP app: see older work | Always, from the foot of the feed | No state change | Cards whose last update is older than the older-work window (7 days, `code default`), live or closed, with the same card look; closed restore tasks stay listed for 30 days (`code default`). Opening one shows the drilldown, read-only once closed | Live-looking stale cards sit beside greyed closed ones; a stale card is still owed. This is the CSP's only list of its own past restore work | 3, 4 |
| CSP app: see the quality status | Always, from the quality chip ("Service Status") on the home strip, once the CSP gateway has returned the quality data | No state change: the CSP gateway reads Quality OS's latest daily snapshot | The verdict of that snapshot, the failing metrics, and each metric's state with its data date (the day before the snapshot). Once a verdict exists, the top bar shows the dates from the last verdict day to the next. Per metric, a summary: for resolution timeliness, tasks due, within time and late; for long-open, tasks in the lookback, breached and closed in time, with "Close every ticket within 48 hours. These tickets should be 2 or fewer." | Counts only, never which tasks, so the CSP cannot tell which service task moved a count or check one. It shows the latest daily snapshot, which can differ from the verdict a verdict day took ([Bonus hand-off](02-lifecycles.md#measures-and-clocks)). The breached count includes tasks a connection deactivation ended, which the CSP could not have closed (ISS-SERVICE-66 (Critical)); the 48-hour note does not say so. "Closed in time" counts tasks resolved within turnaround time, not within 48 hours. A sheet explaining the verdicts says 4 passing metrics keep "both" (Bonus and new work), 3 mean "Bonus may stop" and 0 to 2 "Both can stop"; in code a verdict of at risk on a verdict day sets the tier band to none, so the Bonus stops whenever that verdict reaches Compensation OS | 4, 5 |
| CSP app: send to team, picking self | Restore task: PENDING_ACCEPTANCE (or ACCEPTED not yet picked) for a CSP with more than one team member | Restore task: PENDING_ACCEPTANCE → ACCEPTED; from ACCEPTED, no call | The task as accepted, with "Resolved" as the next button | The app comment says this stamps first response; it never reaches Support Resolution OS, which still escalates on time (ISS-SERVICE-14 (High)) | 3 |
| CSP app: send to team, picking a member | As above, from the team sheet ("Who will fix?"), which pre-selects the current executor | Restore task: PENDING_ACCEPTANCE → ACCEPTED, then Restore task: ACCEPTED → ASSIGNED_TECHNICIAN; from ACCEPTED, only the second | "Executor assigned" and "Team member assigned", shown before the calls return; the Technician gets a push | On a failed call the CSP sees "Action failed — try again" while the drilldown can keep showing the member until reopened, though TAS may hold ACCEPTED (ISS-SERVICE-51 (Medium)). Anyone in the CSP can act on the task afterwards, not only the member (ISS-SERVICE-08 (Critical)) | 3 |
| CSP app: add a team member | From the team sheet ("+ Add new member"), and for a CSP with no team inline on the restore drilldown ("Add member"); any state the sheet or drilldown shows | No restore-task state change: the app adds a person to the CSP's team (name and phone, team-member role), refreshes the team list and pre-selects the new member on the sheet; the CSP then names them with CSP app: send to team, picking a member | The new member selected on the team sheet; on failure, the server's conflict message or "Couldn't add member. Try again." | A CSP with no team is not limited to accepting and resolving in one tap: it can add a Technician from the task and send the task to them | 3 |
| CSP app: change the member | Restore task: ASSIGNED_TECHNICIAN, from the executor's change link | Restore task: ASSIGNED_TECHNICIAN → ACCEPTED, then Restore task: ACCEPTED → ASSIGNED_TECHNICIAN (or only the first, when picking self) | The new member | The app shows work in progress after a take-back; TAS stores ACCEPTED. The take-back reaches the CSP's own roles as a delegation-overdue push and a recall line in the timeline. The removed Technician gets no push and the task leaves their feed | 3 |
| CSP app: Resolved | Restore task: PENDING_ACCEPTANCE (no team), ACCEPTED (self, or no team) or IN_PROGRESS; on a task named to a Technician, from the menu | For a pending task, Restore task: PENDING_ACCEPTANCE → ACCEPTED first; for a named task, Restore task: ASSIGNED_TECHNICIAN → ACCEPTED first; then Restore task: ACCEPTED → AWAITING_VERIFICATION, System check result: NOT_RUN → PENDING, Service task: ASSIGNED, ESCALATED → RESOLVED, Restore task: AWAITING_VERIFICATION → COMPLETED | A question ("… problem — have you fixed it?"), then "Resolution submitted — verifying" and a "System is verifying" banner that stays until the screen is reopened; then "Issue resolved / Connection is back online" and a completed push | The banner says the connection is back whatever the connection check said, or with no check for most subtypes (ISS-SERVICE-01 (Critical)). The customer is not told, and the legacy record stays OPEN (ISS-SERVICE-16 (High)). If the system-check call fails, the CSP sees only "Action failed — try again", and a task that was named to a Technician stays taken back from them (ISS-SERVICE-55 (Medium)). The apps hide Resolve during a live swap; the server accepts it then (ISS-SERVICE-43 (High)) | 3, 4 |
| CSP app: call the customer | Restore task not yet verifying or closed, with a connection | No state change: with the app IVR flag on (`code default`) and an IVR PIN read back, a masked number through the CSP gateway and the IVR service; otherwise the customer's own number, fetched from the CSP gateway | "Connecting call..." at once, then a call | A CSP whose IVR PINs are not shown ([IVR PIN](02-lifecycles.md#ivr-pin)) gets none back, so the app dials the customer's own number; the CSP is not told whether its number is hidden. A failed call shows nothing | 3 |
| CSP app: call the executor | A Technician is named | No state change: a plain call | A call, or "Technician call coming soon" when the member has no phone | No call feature is coming; the number is missing | 3 |
| CSP app: start a Netbox swap | The swap flag is on (a remote flag, off by `code default`) and the task is a restore task; any state; from the drilldown's menu ("Swap NetBox") | No state change: the app collects a reason (hardware, software or connectivity) and the new Netbox by scan; after three failed scans, by a search of the CSP's own stock | The swap steps | Nothing is checked yet: a failed stock search reads "No NetBox found", like a search with no match. When the phone's scanning module is not ready the swap shows a dead scanner with no way to type the ID (ISS-SERVICE-58 (Medium)) | 6 |
| CSP app: confirm the Netbox is swapped | The set-up step ("Now install the new NetBox"), after the CSP has moved the cable to the new Netbox, with optional notes | One tap sends the gate check, which saves the diagnosis, "device replaced" and the Netbox pair on the service task before checking; if it passes, the same tap sends the swap request: Swap mirror: (new) → REQUESTED; Netbox swap: (new) → REQUESTED → PROVISIONAL or FAILED in one request | "Initiating swap" (no close or help), then a countdown from the first-check delay Support Resolution OS reports (10 minutes, `code default`) and "Verifying swap…", then the status checked every 5 seconds until the first result: success, failure, or "Swap not verified". A gate rejection shows a reason screen whose "Try again" returns to the set-up step. On a failure, or when the swap request itself fails: "Something went wrong / The swap could not be completed. It has been escalated to the Wiom ops team", with only Close | There is no separate confirm: the gate rejects after the hardware is already changed. The set-up step tells the CSP to "open the web portal"; no portal or button exists. Nothing is escalated on a failure: the case stays with the CSP, and the drilldown later shows the ordinary Resolve state with no word of the failure (ISS-SERVICE-46 (Critical)). A swap request that timed out may have started a swap that goes on. A guard refusal at Asset Custody OS sends no failure: the swap cannot restart, and the app offers Resolve again. A missing old Netbox ID leaves the screen on "Initiating swap" for good (ISS-SERVICE-58 (Medium)). Under the code default no liveness check runs ([step 6](steps/06-netbox-swap.md#3-rules-timers-and-money)), so the screen polls with no end and never offers retry or self-attest | 6 |
| CSP app: retry the check | The "Swap not verified" screen (first missed check), fewer than three retries on the server | Swap check result: NOT_CONFIRMED, NO_DATA → CONFIRMED (then Netbox swap: PROVISIONAL → COMMITTED), or another miss | "Swap not verified / The new NetBox isn't online yet, or the old one is still on" (or a no-data variant), then the retry's result | The screen stops checking after the first miss, so a later verification or the automatic override at the exhaust cap never shows (ISS-SERVICE-47 (High)). The check reads the connection's ping, not the new Netbox, and never checks the old one. A refused retry (swap already committed, or three retries used) silently turns the button into self-attest | 6 |
| CSP app: self-attest | The button "Done from my side", after a refused retry or once the exhaust cap Support Resolution OS reports (20 minutes, `code default`) has passed since the first missed check; the server accepts it only on a provisional swap with three missed checks | Netbox swap: PROVISIONAL → COMMITTED (CSP override), Netbox custody moves, Service task: ASSIGNED, ESCALATED → RESOLVED | "NetBox swapped! The new NetBox is live. Now resolve the service ticket.", a reminder to return the old Netbox, and a button "Open service ticket" that goes to the home feed. If refused: "Couldn't swap the device right now. Try again in a bit.", which loops back to "Swap not verified" | The app sends a fixed statement the CSP never sees ("I confirm the customer's internet is working even though Wiom can't validate it"). "Live" is unchecked, and the task is already resolved (ISS-SERVICE-49 (High)). The app counts the exhaust cap from the first miss and the server's automatic override counts it from the provisional step, so with equal caps the app's timer opens after the override, meets a committed swap and loops on the error. Any CSP's self-attestation is accepted (ISS-SERVICE-05 (Critical)) | 6 |
| CSP app: leave or continue the swap | Close or back on any swap screen; then "Continue NetBox swap", which replaces Resolve on the drilldown while Asset Custody OS reports the swap live | Leaving changes no state: the swap goes on at Asset Custody OS and the app keeps the screen to resume. No app calls the abandon route | The home feed; later the swap screen where it stopped | Once a swap is live nothing lets the CSP leave it; Resolve comes back only when Asset Custody OS stops listing the swap as live | 6 |
| CSP app: open Help from the task | Any state, from the last item of the restore drilldown's menu (the same item sits on other task families' drilldowns) | No state change: opens the app's Help page, which offers a call to the Wiom PTL team's trust line and "Report a problem", a hosted web page outside the code read | The Help page | The only route inside the app from a restore task, or from a swap left on the drilldown, to anyone at Wiom; nothing on it names the task, and what happens to a report is UNKNOWN (outside the code read). The swap screens' own Help does nothing (ISS-SERVICE-56 (Low)) | 3, 6 |
| CSP app: ask for help during a swap | "Help" on the swap's start, set-up, verifying, photo guide and success screens | No state change: an analytics event only | Nothing | No call or support opens (ISS-SERVICE-56 (Low)); the failed, error, not-verified and initiating screens have no Help | 6 |
| Pushes: read updates | Always | No state change | New restore task; accepted; a member named; taken back; verification denied (a deadline escalation while verifying); completed; a 30-minute deadline warning | No push for an escalation, a TAT breach, a reassignment, a platform takeover, a cancellation or a swap (ISS-SERVICE-20 (High)). The deadline warning can arrive after completion | 2, 3, 5 |

## Admin

Interfaces: the CSP app, as the CSP owner. Manager and manager-plus roles get the same restore actions and the same
pushes; the app checks no role on restore actions.

```mermaid
flowchart LR
  P[CSP app: open the restore task] --> ST[CSP app: send to team, picking a member]
  P --> RS[CSP app: Resolved]
  P --> SW[CSP app: start a Netbox swap]
  ST --> END([As the CSP owner])
  RS --> END
  SW --> END
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: every CSP owner action above | As for the CSP owner | As for the CSP owner | As for the CSP owner | TAS records an Admin who resolves as "other", not as the CSP | 3, 4, 6 |

## Technician

Interfaces: the Technician App (a feed of the cards named to them, the restore drilldown, the Netbox swap screens),
pushes and phone calls. The feed lists only tasks whose executor is this member, live or recently closed; the app has
no archive, so a Technician has no view of past work beyond that.

```mermaid
flowchart LR
  F[Technician App: open the restore task] --> RS[Technician App: Resolve]
  F --> CC[Technician App: call the customer]
  F --> PS[Technician App: tap a proof step]
  F --> SW[Technician App: start a Netbox swap]
  SW --> CF[Technician App: confirm the Netbox is swapped]
  CF --> RT[Technician App: retry the check]
  RT --> SA[Technician App: self-attest]
  CF --> LV[Technician App: leave or continue the swap]
  CF --> HP[Technician App: ask for help during a swap]
  RS --> CEL([Celebration screen])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Technician App: open the restore task | A card whose executor is this member, or a push | No state change; an acknowledgement clears the unread count | The issue, the address, a deadline line (its countdown text arrives empty), the customer contact, connection details; in closure states "Installation complete". The screen loads once | The drilldown shows a cancelled task as resolved, and any unknown state as verification pending (ISS-SERVICE-18 (High)). After a Kapture closure the card shows a raw label key. The member is not told when the CSP takes the task back. No recharge-expired notice and no kit list (ISS-SERVICE-57 (Medium)) | 3 |
| Technician App: Resolve | Restore task: ASSIGNED_TECHNICIAN or IN_PROGRESS; no start step comes first | Restore task: ASSIGNED_TECHNICIAN, IN_PROGRESS → AWAITING_VERIFICATION, then as for the CSP's Resolved | A sheet ("The '…' task was assigned to you. Have you fixed it?"), which can be dismissed; on yes, at once a full screen: "The lottery has been paused for now.", a fixed monthly amount will be credited "on 1st June and 1st July", and "You'll get ₹20 for every task completed within the defined time" | Nothing in the platform code read pays a Technician per task; the screen opens before the request returns and its dates have passed (ISS-SERVICE-48 (High)). A refused or failed Resolve is only logged (ISS-SERVICE-19 (High)); leaving the drilldown at once may cancel the request itself (ISS-SERVICE-52 (Medium)) | 4 |
| Technician App: call the customer | Not verifying or closed | No state change: as for the CSP's call (the same two flags; masked only with an IVR PIN read back) | A call | As for the CSP | 3 |
| Technician App: tap a proof step | Proof steps shown (the server's list, else built from the system and customer check results), before closure; only the first pending manual step has a button | No state change: TAS refuses the action name; the drilldown reloads | Nothing useful | — | 4 |
| Technician App: start a Netbox swap | The swap flag is on (off by `code default`); from the restore drilldown's menu | As for the CSP owner's | As for the CSP owner, except that after three failed scans the app searches the CSP's stock (up to 100 Netboxes) on the phone, and a typed ID must pass a photo step | The photo is never used or sent, and is always empty in this app | 6 |
| Technician App: confirm the Netbox is swapped | As for the CSP owner's | As for the CSP owner's | As for the CSP owner, including the false "escalated to the Wiom ops team" on failure | As for the CSP owner | 6 |
| Technician App: retry the check | As for the CSP owner's | As for the CSP owner's | As for the CSP owner | As for the CSP owner | 6 |
| Technician App: self-attest | As for the CSP owner's | As for the CSP owner's | As for the CSP owner; its button "Open service ticket" goes back to the stale drilldown, whose Resolve is refused silently and then opens the celebration screen | As for the CSP owner | 6 |
| Technician App: leave or continue the swap | As for the CSP owner's | As for the CSP owner's | As for the CSP owner | As for the CSP owner | 6 |
| Technician App: ask for help during a swap | "Help" on the same swap screens as in the CSP app | No state change: the button is wired to nothing | Nothing | No call or support opens (ISS-SERVICE-56 (Low)) | 6 |
| Pushes: read updates | Always | No state change | Named to a task; every completed task of the CSP | Not told on a take-back or cancellation | 3 |

## Wiom CX team

Interfaces: Kapture (a third-party tool for customer support, mirrored by the legacy tickets service), calls from
customers, and Wiom Hub's customer detail page: its Network Diagnostics and Customer Chat tabs, and the Netbox swap
on its Customer Info tab (which team uses them is UNKNOWN in code). Wiom Hub has no service-task page, though Support Resolution OS has read routes for one service task or a list by status, which nothing calls ([Service task](02-lifecycles.md#service-task)). Kapture keeps the team's own past records; it shows
nothing of the service task.

```mermaid
flowchart LR
  C[Kapture: create an internet-problem record] --> Q[Kapture: move to the CSP queue]
  Q --> T[Kapture: change the title]
  Q --> RS[Kapture: resolve]
  RS --> RO[Kapture: reopen]
  RS --> END([Legacy record resolved])
  ND[Wiom Hub: run network diagnostics]
  CH[Wiom Hub: read the customer's chat]
  SW[Wiom Hub: swap the Netbox] --> SWE([Netbox changed at the home, custody unchanged])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Kapture: create an internet-problem record | Always | Legacy service record: (new) → OPEN through the webhook; the webhook ignores records raised from the CSP side | The record in Kapture | For a record left in the call-centre queue with an existing-customer disposition, the legacy tickets service closes it 2 hours later with no service task, and nothing tells the customer ([Legacy service record](02-lifecycles.md), OPEN → CLOSED) | 1 |
| Kapture: move to the CSP queue | An open record | The legacy tickets service re-types the record by its title and sends the intake notice; a title in the title map gives Service task: (new) → INTAKE, then classification and the restore task | The record in the CSP queue, or in the duplicate queue with a system comment | A title outside the title map gets no service task and nothing tells Kapture (shadow mode off, the main path), or a task that ends REDIRECTED with no executor (shadow mode on): [Service task](02-lifecycles.md#service-task), ISS-SERVICE-26 (Medium). The duplicate check can divert the record to the duplicate queue with no service task, when another open record of the customer has a live legacy CSP task (ISS-SERVICE-45 (High)) | 2 |
| Kapture: change the title | An open record | Through the newer record service: Service task: REDIRECTED → CLASSIFIED (a revival), an in-place class change when the deadline window is the same, or a new service task when none exists | The new title | A change to a different deadline window does nothing to the service task. Support Resolution OS refuses a title outside the title map, as at intake. The legacy tickets service alone sends no title change | 2 |
| Kapture: resolve | An open record | Legacy service record: OPEN → RESOLVED; through the newer record service, Service task: ASSIGNED, ESCALATED → RESOLVED at the agent's closing time and the restore task completes | The record resolved; the customer gets a "resolved" message and a rating link; for a supply-down or recharge-done record not resolved as completed, Kapture later shows completed once the Netbox has pinged (the ping completion check in [02-lifecycles.md](02-lifecycles.md)) | If the newer record service does not carry it, the CSP's restore task stays open (ISS-SERVICE-17 (High)) | 4 |
| Wiom Hub: run network diagnostics | The customer detail page of a customer not archived | No state change in this workflow's records: shows the Netbox's latest device data, its ping status and the last speed test; a live speed test, when the last one is over 6 hours old and the Netbox pings, sends a remote speed test to the Netbox and reads the result again 2 minutes later; two switches, each behind its own permission, queue band steering or channel optimisation on the customer's Netbox | The readings, and "request queued" or "enabled" after a switch | Nothing ties a reading or a switch to a legacy record or a service task, and nothing tells the CSP or the customer. The page refuses channel optimisation unless the speed is below 70 Mbps and the optical power reading is between -25 and -7 dBm | 1, 3 |
| Wiom Hub: swap the Netbox | The customer detail page of a customer not archived, for staff with the change-device permission. Needs no service task and no swap flag | No transition in this workflow's lifecycles. The inventory system asks the Netbox remote service to change the old Netbox for the new one (that service's code is outside the snapshot), marks the new Netbox installed and the old one idle in its own records, writes its swap audit and emits *device swapped*, which only the legacy installation service reads (it closes an open older pickup task for the old Netbox). Netbox custody, Netbox swap, the service task and the restore task do not move | "NAS swap completed successfully", or the inventory system's refusal (the same Netbox twice, an unknown Netbox, a new one in transit, two CSPs) | The page sends the two typed identifiers, not the customer's own Netbox. The inventory system refuses only a new Netbox in transit: its checks that the old Netbox is in use and the new one is not are commented out, so a typo can act on another home's Netbox, or move in one already installed elsewhere. In custody the old Netbox stays DEPLOYED on the connection and the new one stays stock, so a later pickup names the removed Netbox. When custody holds the new Netbox IDLE and ever deployed (or CUSTODIED while the custodied carry-fee switch is on, off by `code default`), carry fee can charge the CSP daily for the Netbox at the home and the carry-fee cap recall can send it to a hand-back the CSP cannot meet; a new Netbox never installed before costs the CSP nothing under the `code default` ([step 6](steps/06-netbox-swap.md#3-rules-timers-and-money); ISS-SERVICE-65 (Critical)). Nothing tells the CSP or the customer, nothing on a carry-fee charge names the swap, and an open restore task stays open | 6 |
| Wiom Hub: read the customer's chat | Always, on the customer detail page | No state change: pages through the customer's chat messages from the message orchestrator, with each message's buttons shown greyed | What the chat told the customer, including the problem flow's gate messages | Read-only: staff cannot answer the customer or press a button from it | 1, 7 |
| Kapture: reopen | A resolved or closed record | Legacy service record: RESOLVED, CLOSED → OPEN; Service task: (new) → INTAKE | The record open, priority high | — | 7 |

The Kapture panel shows the customer's address, pincode, Netbox identifier and CSP. It shows nothing of the service
task, the restore task, the named Technician or an escalation; no code read sets an outage flag on it.

## Platform executor

Interfaces: none. Who works a platform task is UNKNOWN (owner ruling, 2026-10-08).

```mermaid
flowchart LR
  A[No interface: hold a platform assignment] --> W([Waits for a Kapture closure, a deactivation or a reopen])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| No interface: hold a platform assignment | Assignment: OPEN with the platform as executor. Reached only through a hand-off limit set to 2 or less: no sender produces the system-anomaly class and nothing calls reclassification, so on the main path no case reaches it (ISS-SERVICE-13 (High)) | No state change: TAS creates no restore task; no Wiom Hub page lists it | Nothing, now or later | The service task reads ASSIGNED, as if someone holds it (ISS-SERVICE-13 (High)) | 2, 5 |
