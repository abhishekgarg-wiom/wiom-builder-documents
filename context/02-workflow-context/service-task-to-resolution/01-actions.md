# Service Task to Resolution · Actions

**Status:** DRAFT · **As of:** 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The front-end view: what each actor does on each interface, when it is offered, what it moves, and what the actor
is told. States and transitions are in [02-lifecycles.md](02-lifecycles.md).

## Customer

Interfaces: the customer app's chat (a server-driven flow of messages and buttons, with no screen of its own for a
problem), the customer app's rating screen, a phone call to the helpline, an IVR call with a calling code, and
messages (chat, push, text).

```mermaid
flowchart LR
  R[Customer app chat: report an internet problem] --> G{Gates}
  G -->|plan expired| RC([Recharge prompt])
  G -->|open record| OC[IVR call: key in the calling code]
  G -->|resolved recently| SI[Customer app chat: same issue]
  G -->|no recent ping| NB[Customer app chat: follow the Netbox steps]
  G --> PK[Customer app chat: pick the problem]
  NB --> CR[Customer app chat: create the record]
  PK --> CR
  NB --> FX([Fixed by self-help])
  H[Helpline call: report no internet] --> W
  CR --> W{Waits}
  SI --> W
  W --> OC
  W --> CE[Customer app chat: call the executor]
  W --> RT[Customer app: rate the resolution]
  W --> DR[Customer app chat: say it still does not work]
  RT --> END([Record closed])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Customer app chat: report an internet problem | The chat reads the text as an internet problem; the customer is active, active with a pickup raised, or inactive after expiry; the app is at or above the chat version gate. Older apps get the help flow; other customer states get their state's fallback | Chat session: (new) → A, then the gates in one request: Chat session: A → B, B → C, C → C_ASK_SAME or C → D, D → E or D → D_ASK_NETBOX. An expired plan, or an open record, deletes the session | One message: a recharge prompt (expired plan); the open record with its turnaround time, then a calling-code message (if codes are shown) and a contact card; "same issue?" about a record resolved in the last 48 hours; "is your Netbox on?"; or the problem choice | The open-record check sees only the legacy system's newest record and two internet subtypes, so an open record from IVR or the Wiom CX team can be missed. The turnaround time shown is 4 hours for any type. The contact card carries the CSP Admin's or owner's real number. Nothing says whether an area outage is known; the ping result is never shown | 1 |
| Customer app chat: follow the Netbox steps | After "is your Netbox on?" | No state change: self-help messages and a ping recheck whose answer the app discards | The next server message | A ping error looks the same as a Netbox that is off | 1 |
| Customer app chat: pick the problem | Chat session: E | No state change: the app keeps the choice (supply down or frequent disconnection) | Self-help steps, then "is it working now?" | The booking service records nothing about what the customer tried | 1 |
| Customer app chat: say the internet works now | After the self-help steps | No state change | A closing message | — | 1 |
| Customer app chat: create the record | Chat session: D_ASK_NETBOX or E, with the session alive (60 minutes after the last update) | Chat session: D_ASK_NETBOX, E → TICKET_CREATE; Legacy service record: (new) → OPEN (supply down as the service type, frequent disconnection as the others type, both to the CSP queue); Service task: (new) → INTAKE; the session is deleted | A confirmation with the record and a turnaround time (4 or 24 hours) | No contact number for chat-created records. Nothing says who will come or when. If the app lost the choice it sends supply down | 1, 2 |
| Customer app chat: same issue | Chat session: C_ASK_SAME | Chat session: C_ASK_SAME → TICKET_CREATE; Legacy service record: RESOLVED, CLOSED → OPEN; Service task: (new) → INTAKE (a reopen, linked to the earlier task when inside its window) | A reopen message with the calling code | The booking route reopens any record named, for any account. A reopen past 48 hours is refused with a message | 7 |
| Customer app chat: say it still does not work | A message on an earlier record carries this button | Legacy service record: RESOLVED, CLOSED → OPEN through the direct reopen; Service task: (new) → INTAKE | A reopen message with the executor's number | Sends no source, so the legacy system applies its default source and the same 48-hour window as chat | 7 |
| Customer app chat: call the executor | A message carries the executor's number | No state change: a masked call through the customer backend when the masked number flag is on (off by code default), else the phone dialler on the number, else the helpline | A call | The number is the CSP Admin's or owner's, not a Technician's | 3 |
| IVR call: key in the calling code | A calling code was sent and codes are shown (the IVR connection flag is off in prod config, so only test-cohort CSPs) | No state change: the IVR service connects to the named Technician, else the CSP owner, then the CSP's managers | A connected call | Whether naming a Technician repoints the code in prod is UNKNOWN | 3 |
| Helpline call: report no internet | Always | A half-record sent to the newer record service (not in the snapshot); what reaches Support Resolution OS is UNKNOWN | Whatever the call flow plays (UNKNOWN in code) | — | 1 |
| Customer app: rate the resolution | A message carries the rating link, usually after the legacy record turns RESOLVED; through chat, within 2 days of resolution | Legacy service record: RESOLVED → CLOSED, after the rating saves; the rating goes to Quality OS with the CSP and connection only, and counts in the CSP's customer-rating metric | Back to chat | The rating link depends on the legacy record resolving, which a CSP's Resolve does not do | 7 |
| Messages: read updates | Always | No state change | Record created; TAT breach (once, if the legacy record is still OPEN at 4 or 24 hours); resolved (from the legacy system's resolve paths); an apology quoting extra internet hours after a service-type record resolves | Nothing tells the customer when the CSP resolves, when the case is escalated or taken over, or that a Technician was named. The apology can promise days the customer backend never adds | 4, 5, 7 |

## CSP owner

Interfaces: the CSP app (home feed card, restore drilldown with its timeline, the team sheet, the Netbox swap
screens), pushes, and phone calls.

```mermaid
flowchart LR
  P[CSP app: open the restore task] --> ST[CSP app: send to team]
  P --> RS[CSP app: Resolved]
  ST -->|self| RS
  ST -->|member| CM[CSP app: change the member]
  CM --> RS
  P --> CC[CSP app: call the customer]
  P --> CX[CSP app: call the executor]
  P --> SW[CSP app: start a Netbox swap]
  SW --> CF[CSP app: confirm the swap]
  CF --> RT[CSP app: retry the check]
  RT --> SA[CSP app: self-attest]
  CF --> DONE([Swap committed, task resolved])
  SA --> DONE
  RS --> V([Shown as verifying, then resolved])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open the restore task | A card on the home feed, or a push; any state | No state change; clears the unread count | Issue type, plan notice, address, map, contact (hidden once verifying or closed), the deadline, the executor, the timeline. The card line reads "Send to team", "Fix the issue by …" or "overdue"; after an agent closure, "Customer says internet is working" with an unread badge | No earnings or quality impact is shown. Escalation never shows (the tier arrives empty). A cancelled task's banner says "Issue resolved / Connection is back online" while its card line can say "Platform takeover" or "Reassigned" ("given to someone else"), though no other holder exists. The executor shows as self until a Technician is named. The response carries the customer's raw number | 2, 3, 5 |
| CSP app: send to team, picking self | Restore task: PENDING_ACCEPTANCE (or ACCEPTED not yet picked), with more than one team member | Restore task: PENDING_ACCEPTANCE → ACCEPTED | The task as accepted, with "Resolved" as the next button | The app comment says this stamps first response; it never reaches Support Resolution OS, which still escalates on time | 3 |
| CSP app: send to team, picking a member | As above, from the team list for restore skills | Restore task: PENDING_ACCEPTANCE → ACCEPTED, then Restore task: ACCEPTED → ASSIGNED_TECHNICIAN | "Team member assigned"; the Technician gets a push | Anyone in the CSP can act on the task afterwards, not only the member | 3 |
| CSP app: change the member | Restore task: ASSIGNED_TECHNICIAN, from the executor's change link | Restore task: ASSIGNED_TECHNICIAN → ACCEPTED, then Restore task: ACCEPTED → ASSIGNED_TECHNICIAN (or only the first, when picking self) | The new member | The app shows work in progress after a take-back; TAS stores ACCEPTED. The removed Technician gets no push | 3 |
| CSP app: Resolved | Restore task: PENDING_ACCEPTANCE (no team), ACCEPTED or IN_PROGRESS for self; ASSIGNED_TECHNICIAN from the menu | For a pending task, Restore task: PENDING_ACCEPTANCE → ACCEPTED first; for a named task, Restore task: ASSIGNED_TECHNICIAN → ACCEPTED first; then Restore task: ACCEPTED → AWAITING_VERIFICATION, System check result: NOT_RUN → PENDING, Service task: ASSIGNED, ESCALATED → RESOLVED, Restore task: AWAITING_VERIFICATION → COMPLETED | A confirm question ("have you fixed it?"), then "Resolution submitted — verifying", then the resolved banner and a completed push | Resolution follows whatever the connection check says, or with no check for most subtypes. The customer is not told, and the legacy record stays OPEN. The apps hide it during a live swap; the server accepts it then | 3, 4 |
| CSP app: call the customer | Restore task not yet verifying or closed, with a connection | No state change: a masked call through the IVR service when the IVR flag is on and a code exists, else the customer's direct number | A call | The CSP is not told whether its number is hidden | 3 |
| CSP app: call the executor | A Technician is named | No state change: a plain call | A call | — | 3 |
| CSP app: start a Netbox swap (gate check) | The swap flag is on and the task is a restore task; any state | Saves the diagnosis, the resolution type and the Netbox pair on the service task before any check | Pass, or a rejection screen with a reason | Runs on closed tasks too, and marks them as device replaced | 6 |
| CSP app: confirm the swap | After a gate check and the CSP's "I have swapped the Netbox" | Swap mirror: (new) → REQUESTED; Netbox swap: (new) → REQUESTED → PROVISIONAL or FAILED in one request | A countdown (10 minutes), then a status checked every 5 seconds | A guard refusal at Asset Custody OS sends no failure: the swap cannot restart, and the app offers Resolve again | 6 |
| CSP app: retry the check | Swap check result: NOT_CONFIRMED or NO_DATA, fewer than three retries | Swap check result: NOT_CONFIRMED, NO_DATA → CONFIRMED (then Netbox swap: PROVISIONAL → COMMITTED), or another miss | "Verifying", then the result | The check reads the connection's ping, not the new Netbox | 6 |
| CSP app: self-attest | Three retries used, or 20 minutes since the swap | Netbox swap: PROVISIONAL → COMMITTED (CSP override), Netbox custody moves, Service task: ASSIGNED, ESCALATED → RESOLVED | Success | Any CSP's self-attestation is accepted; the automatic override commits at the same 20 minutes anyway | 6 |
| CSP app: abandon the swap | Before confirming | Clears the Netbox pair; the device-replaced mark stays | The drilldown | — | 6 |
| Pushes: read updates | Always | No state change | New restore task; accepted; a member named; taken back; verification denied (a deadline escalation while verifying); completed; a 30-minute deadline warning | No push for an escalation, a TAT breach, a reassignment, a platform takeover, a cancellation or a swap. The deadline warning can arrive after completion | 2, 3, 5 |

## Admin

Interfaces: the CSP app, as the CSP owner. Manager and manager-plus roles get the same restore actions and the same
pushes; the app checks no role on restore actions.

```mermaid
flowchart LR
  P[CSP app: open the restore task] --> ST[CSP app: send to team]
  P --> RS[CSP app: Resolved]
  P --> SW[CSP app: start a Netbox swap]
  ST --> END([As the CSP owner])
  RS --> END
  SW --> END
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| CSP app: open the restore task, send to team, Resolved, change the member, calls, swap | As for the CSP owner | As for the CSP owner | As for the CSP owner | TAS records an Admin who resolves as "other", not as the CSP | 3, 4, 6 |

## Technician

Interfaces: the Technician's app (a feed of cards named to them, the restore drilldown, the Netbox swap screens),
pushes and phone calls.

```mermaid
flowchart LR
  F[Technician's app: open the restore task] --> RS[Technician's app: Resolve]
  F --> CC[Technician's app: call the customer]
  F --> PS[Technician's app: tap a proof step]
  F --> SW[Technician's app: Netbox swap steps]
  RS --> CEL([Celebration screen])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Technician's app: open the restore task | A card whose executor is this member, or a push | No state change; clears the unread count | The issue, the address, a deadline line (its countdown text arrives empty), the customer contact | The drilldown shows a cancelled task as resolved. The member is not told when the CSP takes the task back | 3 |
| Technician's app: Resolve | Restore task: ASSIGNED_TECHNICIAN or IN_PROGRESS | Restore task: ASSIGNED_TECHNICIAN, IN_PROGRESS → AWAITING_VERIFICATION, then as for the CSP's Resolved | A confirm sheet, then a celebration screen at once | No start step comes first: the member resolves straight from being named | 4 |
| Technician's app: call the customer | Not verifying or closed | No state change: masked through the IVR service, else the direct number | A call | As for the CSP | 3 |
| Technician's app: tap a proof step | Proof steps shown, before closure | No state change: TAS refuses the action name | Nothing useful | — | 4 |
| Technician's app: Netbox swap steps | The swap flag on | As for the CSP owner's swap actions | As for the CSP owner | As for the CSP owner | 6 |
| Pushes: read updates | Always | No state change | Named to a task; every completed task of the CSP | Not told on a take-back or cancellation | 3 |

## Wiom CX user

Interfaces: Kapture (a third-party tool for customer support, mirrored by the legacy system) and calls from customers.
Wiom Hub has no service-task page.

```mermaid
flowchart LR
  C[Kapture: create an internet-problem record] --> Q[Kapture: move to the CSP queue]
  Q --> T[Kapture: change the title]
  Q --> RS[Kapture: resolve]
  RS --> RO[Kapture: reopen]
  RS --> END([Legacy record resolved])
```

| Interface: action | Offered when | Triggers | What the actor sees next | Where that differs from the truth | Step |
|---|---|---|---|---|---|
| Kapture: create an internet-problem record | Always | Legacy service record: (new) → OPEN through the webhook; records starting with the CSP-side prefix are ignored | The record in Kapture | — | 1 |
| Kapture: move to the CSP queue | An open record | The legacy system re-types the record by its title, sends the intake notice: Service task: (new) → INTAKE, then classification and the restore task | The record in the CSP queue, or in the duplicate queue with a system comment | The duplicate check can divert it to the duplicate queue with no service task, when another open record of the customer has a live legacy CSP task ([02-lifecycles.md](02-lifecycles.md)); that record then reaches no CSP. A record whose title maps to no known problem ends REDIRECTED with no executor, and Kapture is not told | 2 |
| Kapture: change the title | An open record | Through the newer record service: Service task: REDIRECTED → CLASSIFIED (a revival), an in-place class change when the deadline window is the same, or a new service task when none exists | The new title | A change to a different deadline window does nothing to the service task. The legacy system alone sends no title change | 2 |
| Kapture: resolve | An open record | Legacy service record: OPEN → RESOLVED; through the newer record service, Service task: ASSIGNED, ESCALATED → RESOLVED at the agent's closing time and the restore task completes | The record resolved; the customer gets a "resolved" message and a rating link | If the newer record service does not carry it, the CSP's restore task stays open | 4 |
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
| No interface: hold a platform assignment | Assignment: OPEN with the platform as executor (system anomaly, hand-off limit, reclassification) | No state change: TAS creates no restore task; no Wiom Hub page lists it | Nothing | The service task reads ASSIGNED, as if someone holds it | 2, 5 |
