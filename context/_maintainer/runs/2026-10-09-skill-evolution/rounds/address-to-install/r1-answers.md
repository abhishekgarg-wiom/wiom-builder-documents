# Round 1 answers: address-to-install (solving agent, 2026-10-10)

Folder: `context/02-workflow-context/address-to-install/` (cited as core, actions, lifecycles, step N). Sibling:
`booking-fee-to-address` from the frozen sibling copy (cited as BFA core, BFA actions, BFA step N). The
interdependence context is not built (its README says so), so every effect across workflows below is checked only
against the hand-off tables (core §8, BFA core §8) and is otherwise **unchecked**. No data was queried; queries are
written out instead.

---

## P1. CSP Admin: a loud new-install alert, a countdown, and the fear that looking is claiming

### What the reporter believes, checked against the folder

| Claim | What the folder says | Verdict |
|---|---|---|
| A new install forced its way onto the screen with a loud alert | TAS's new-task event goes through the notification service to the push provider for the owner, Manager Plus and Manager; the CSP app renders it as the full-page push (actions, CSP owner: "open a new booking"; step 2 §2 action 3). Whether the provider sends it is campaign config (UNKNOWN) | True: the full-page push |
| The card counts down the hours "I have to pick a day with the customer" | On the main path the **customer already picked the date** in `booking-fee-to-address` (step 3 intro; step 2 §1 exit row 1). The countdown on the home-feed card is the **acceptance window**: the time to take the booking by naming a Technician (actions, CSP owner: "open a new booking", "Where that differs"; lifecycles Install task (new) → AWAITING_TECHNICIAN_ASSIGNMENT "acceptance window keeps running"). Only on a legacy, no-date booking does the CSP propose a day (today or tomorrow) (actions: "propose a date") | Partly wrong: on the main path there is no day to pick; the clock is for naming who goes |
| The countdown is "hours" | Push copy says the booking "stays with you for 4 hours"; the real window is a server setting, 2 hours code default, running at any hour (working-hours gating off, code default) (actions: "open a new booking"; step 2 §3–§4; lifecycles Measures and clocks) | The app's own words overstate the window |
| Opening the card to look is already claiming it | Opening a booking, the card or a notification is "No state change" (actions: "open a new booking", "read the home-feed card", "open an install already assigned"). **But** the Technician sheet opens with the person tapping pre-selected and its one button "Send to team" assigns that person, and on the main path assigning is the acceptance (actions: "assign or change the Technician"; core §7.1). Also both push buttons ("I can install", "Can't install") only open the detail | Mostly unfounded, with one real trap: the pre-selected sheet |
| Once claimed, a date I can't easily take back | After acceptance the CSP can change the date once, to a day from tomorrow to 3 days after (code default) (actions: "change the date"; lifecycles clocks). What is hard to take back is the **booking**: after acceptance a "cannot do it" becomes a failure report (Install task → INSTALLATION_REPORTED_FAILED), a permanent refusal for this connection, one of the customer's install tries, and possibly a Quality OS count for its counted reasons (actions: "decline or report it cannot be done"; lifecycles Connection PENDING_INSTALL → REQUESTED) | The date is changeable once; backing out of the booking is what has consequences |
| Nobody tells me what happens if the clock runs out | True. The timeout moves Install task → CANCELLED_BY_UPSTREAM and Allocation ASSIGNED → UNASSIGNED with a cooldown (4 h), the same-connection count (limit 1), a decline-pattern signal to Quality OS and Enforcement OS, and a reroute (lifecycles Allocation). Step 2 §3 says Quality OS records nothing for a decline or a timeout. An upstream-cancel event goes to the push provider (campaign UNKNOWN); the card greys out reading "cancelled by the system", with no reason (step 7 §3). Nothing on the push or card states any of this (core §7.10) | True; and the folder itself does not settle what the decline-pattern signal does in Enforcement OS |

### Q1. Where does this problem live?
Step 2 (allocation to a CSP), at the offer: actor CSP owner / Admin (the Admin acts as the owner; actions, Admin).
Actions: "CSP app: open a new booking", "CSP app: read the home-feed card", "CSP app: assign or change the
Technician". Records: Allocation ASSIGNED (acceptance window running), Install task AWAITING_TECHNICIAN_ASSIGNMENT
(main path) or AWAITING_SLOT_PROPOSAL (legacy, no date) or AWAITING_CSP_ACCEPTANCE (rollout CSPs), Connection
REQUESTED (core §5 row 2; step 2 §1–§2; lifecycles Allocation, Install task).

### Q2. Why does it happen?
1. **Acceptance is hidden inside naming a Technician.** On the main path the CSP's first act accepts; nothing tells
   the CSP so (core §7.1, §7.10; actions "assign" row). So "who will go" and "do we take it" are one tap, and the
   CSP cannot separate looking, deciding and committing.
2. **A short clock that runs at any hour** (2 h code default, gating off) armed at Allocation ASSIGNED, shown only as a
   countdown on the card while the push says 4 hours (step 2 §3–§4; actions "open a new booking").
3. **The CSP is asked a reach question it cannot answer from the screen.** Legacy screens show only the distance to a
   nearby installed connection; the map, landmark, voice note, nearby-connections list and "Didn't understand the
   address?" masked call exist only on rollout screens (actions "open a new booking"). Routing does not use distance
   (distance ranking off, code default) and the ranked list only filters (lifecycles Allocation UNASSIGNED → ASSIGNED).
   So whether the CSP's wire reaches that lane is never established before the offer.
4. **The consequences are asymmetric and untold.** A timeout appears free (no permanent refusal, Quality OS records
   nothing per step 2 §3) while backing out after taking costs a permanent refusal, a customer try and possibly a
   quality count; the rollout copy promises "connections near this place will not be sent to you", but the refusal is
   per connection (actions "decline" row). The persona's fear ("what if he taps the wrong thing and cannot undo it";
   the Admin's "what will I have to tell the owner") is therefore rational (13-CSP-Persona §3–§5).
5. **The look-equals-claim trap is real in one place:** the Technician sheet pre-selects the tapper (actions
   "assign" row).

### Q4. What else moves if I change it?
- Allocation and the connection: acceptance moves Allocation ASSIGNED → ACCEPTED and Connection REQUESTED →
  PENDING_INSTALL (lifecycles Allocation, Connection); any change to what accepts changes when the window closes.
- The customer: every pass or timeout keeps the Connection REQUESTED and reroutes silently; the request expiry ends it
  after 7 days at REQUESTED with a refund, and five routing failures close it as "no CSP findable" (lifecycles
  Connection, Allocation; step 7 §2). The customer is told nothing on a reroute (actions Customer "read the chat
  banner"). So any design that raises passes spends the customer's time.
- Quality OS and Enforcement OS: the decline-pattern signal on decline and timeout (lifecycles Allocation); reported
  failures after acceptance count for seeded reasons (actions "decline" row).
- The push provider campaigns, the CSP gateway's card text, the attention framework's bell items (core §3).
- The two switches (TAS acceptance rollout, CSP app booking-decision flag) that must move together (actions CSP owner
  intro; step 2 §3).
- Across workflows: `lead-allocation` (exposure band, decline record) and `fpn-overlay` (the full-page push) share
  these records (core §8); unchecked beyond that table.

### Q10. Is this the right place to intervene?
The symptom shows at the offer (step 2), but part of it starts upstream: routing offers an address to a CSP without
knowing whether that CSP's wire reaches the lane (step 2 §3 "Routing order"; step 1 §3 "The ranked list filters").
Removing the per-booking reach judgement would need coverage below zone level, which is a bigger build (Option C).
The information gap (what the clock is, what accepts, what a timeout does) is the cheapest, highest-leverage point
(10-Systems-Thinking §2 "Someone acts against their own interest… → Information flows"; §4 Information flows), and a
pass that records "cannot reach this lane" starts the balancing loop that would later let routing avoid the question.

### Q3. What can change, and what can't?
- Hard limits are not touched: no option gives the CSP the customer, pricing or collection (00-Company-Context §5, §7).
- CSP OS §11 binds the gate (12-CSP-OS §2): **standing** (gate 4) fails today: the push's "4 hours" and the rollout
  "near this place" line are words a CSP could not share without being misled. "Never allowed: confusion and unclear
  rules… extra steps" (§4). E3 "less to keep track of". P4 risk follows control: reach of the CSP's own wire is the
  CSP's fact; a 2-hour any-hour clock is the system's.
- Settled: "Let them choose which connections they take. No." (12-CSP-OS §8). A design that turns the offer into a
  free accept/decline choice strengthens choosing; a "cannot reach this lane" pass is a capacity fact (P11 "capacity
  mismatch"), not a preference, and must be framed and read that way.
- Customer gates 1–2 (12-CSP-OS §2): nothing may lengthen the customer's silent wait.
- Thresholds (window length, gating) are settings; this answer names them and sets no values (12-CSP-OS §11.6).

### Q5. What's already broken or unknown nearby?
- ISS-INSTALL-02 (Demand Allocation OS's manual accept/decline ignore the caller) and ISS-INSTALL-03 (TAS checks
  almost nothing about the caller) (step 2 §6). The design reads acceptance only from TAS's Technician-assigned /
  accepted events through the gateway, never from the manual allocation routes, and does not use TAS permissions as
  access control.
- Unknowns: live rollout mode, pilot list, app flag, window (step 2 §7; core §9); push campaigns (core §9); what the
  decline-pattern signal does in Quality OS and Enforcement OS (lifecycles Allocation vs step 2 §3: not settled).
- A rollout task at AWAITING_CSP_ACCEPTANCE drops a customer date that arrives later (step 3 §2 branch) — a reason not
  to rely on the rollout path as the fix.

### Options
**A. Honest offer on today's rule (information + one rule fix).** Keep "naming who goes takes the booking". On the
full-page push, card and detail say, from server values: the customer's chosen day (no day to pick on the main
path); "you take this booking by choosing who goes"; the real deadline as a clock time; "looking does not take it";
and what happens at the deadline. Remove the tapper pre-selection so the sheet needs an explicit choice. Give every
CSP the address evidence the rollout screens already have (map pin, landmark, voice note, nearby connections, masked
call to the customer). Add a pass reason "cannot reach this lane" that is recorded as reach data and read as a weekly
pattern, not as a preference. Correct the decline copy to "this connection".
**B. Explicit accept step for all CSPs (turn the built acceptance rollout on everywhere, both switches together).**
Separates take from who-goes using existing screens.
**C. Remove the per-booking judgement (merge acceptance into allocation; different place: routing/coverage).**
Record each CSP's lane-level reach once (from its own patch knowledge and its install history) in coverage, so routing
offers only reachable addresses; the booking is the CSP's on arrival and its only act is naming who goes before the
customer's day; "cannot reach" becomes a coverage correction. The 2-hour any-hour acceptance window disappears.
**D. Parameter change.** Lengthen the window or turn on working-hours gating.

### Recommendation: A (honest offer), with the reach pass as the seed of C
- **Rules.** Looking never takes a booking (already true except the sheet; fix the sheet). Taking is still the first
  "who goes" act. A pass with "cannot reach this lane" stays a per-connection refusal today, but is stored as a reach
  fact against a location for that CSP.
- **States.** No new states. Acceptance stays Allocation ASSIGNED → ACCEPTED on TAS's Technician-assigned event.
- **Information.** Push, card and detail state the clock time from the server, what accepts, what the timeout does
  (only the consequences confirmed in code), and the customer's fixed day. Wrong copy ("4 hours", "near this place")
  goes.
- **Money.** None moves.
- **Who does what.** CSP: decides with the address evidence, names who goes or passes. System: reads reach passes
  weekly per CSP (P6 impersonal pattern), later feeds routing (C).
- **Total cost and shifted burden (Q7).** Low: copy and server-supplied values on existing CSP app surfaces, one sheet
  change, re-using rollout screen parts, one new pass reason and a stored reach fact. No burden shifts to people; it
  removes work the CSP now does by guessing (and the Admin's call to the owner). Running cost: a weekly pattern read
  that is already the model (12-CSP-OS P6).
- **Cases outside the normal path (Q8).** A CSP uses "cannot reach" to shed lanes it doesn't want: read as a weekly
  pattern against its coverage; nothing punitive on a single event. Push not sent (campaign config): the card still
  carries the clock. Legacy no-date bookings: the detail says the CSP proposes the day, today or tomorrow, and that
  the customer gets a call. Rollout CSPs: same words on their accept screen. Misconfigured switches (flag on, rollout
  off): every customer-dated booking leaves at the window — implementation must confirm prod switches before copy
  claims "choose who goes". A timeout at night: the card says so; whether to gate the window to working hours is a
  setting the owner decides (option D), not this design.
- **What else moves (Q4).** Push campaigns' words, gateway card fields, TAS's offer read, Demand Allocation's refusal
  record (gains a reason), Quality/Enforcement reading of the reach pass. Customer side unchanged; the design must not
  raise pass rates (watch the measure below).
- **Issues it touches (Q5).** Does not use the manual allocation routes (ISS-INSTALL-02) or TAS permissions as access
  control (ISS-INSTALL-03). Avoids the AWAITING_CSP_ACCEPTANCE date-drop by not moving everyone to the rollout path.
- **Why not B:** it frames the offer as a free choice (12-CSP-OS §8), drags in the date-drop and the two-switch
  coupling, and keeps the false area copy. **Why not C now:** right direction, but needs reach data that does not yet
  exist; A's reach pass collects it. **Why not D alone:** the clock's length is not what the reporter cannot see.

### Q6. How would we know it worked?
Queries (no metric identifiers are known to me; the analytics layer's own definitions govern):
1. Offers by outcome per week: count Install tasks created by allocation, split by first exit — Technician named
   (accepted), DECLINED, CANCELLED_BY_UPSTREAM with reason acceptance window; by CSP, by hour of creation.
2. Time from Allocation ASSIGNED to ACCEPTED (median, p90), before/after.
3. Accept-then-fail: Install tasks reaching INSTALLATION_REPORTED_FAILED after acceptance, by reason, within N days
   of acceptance (should fall if CSPs judge reach before taking).
4. Self-assignment after "Change": tasks whose assignee changed to the person who opened the sheet (should go to ~0).
5. Customer side guard: time from connection request to Technician named; share of connections ending at request
   expiry or "no CSP findable" (must not rise).

### Q9. Known and assumed
- **Known (code):** the clock, what accepts, what a timeout moves, the copy errors (facts list below).
- **Assumed, and could overturn it:** that CSPs time out or back out mainly because they cannot see what the clock
  is, what accepts, and whether they reach the lane. If timeouts are mostly unattended phones at night, the lever is
  the window/gating (D), and A changes little.
- **Queries to test it:** (a) timeouts by hour of offer creation and by whether the CSP opened the detail before the
  window ended (gateway detail reads or attention items marked seen); (b) decline and failure reasons distribution,
  share citing distance/reach; (c) for CSPs who timed out, time to first app open after the push.
- **Also unknown:** prod values of rollout mode, app flag and window; what the decline-pattern signal does in Quality
  OS and Enforcement OS.

### Questions for a person
- Is the acceptance rollout on in prod, and for which CSPs? (Decides which screens the reporter saw.)
- Should an offer's clock run at night (working-hours gating), and who owns that setting?
- Is a "cannot reach this lane" pass acceptable as a capacity fact under the settled "CSPs don't choose" position?

### What the implementation stage must confirm in code
What the decline-pattern signal does in Quality OS and Enforcement OS for a timeout and a decline; the prod switch
values; that the gateway can supply the window's end time to the push and card; whether the legacy detail can show the
rollout's map/landmark/voice-note/nearby-connections parts.

### FACTS RELIED ON
- Full-page push from TAS's new-task event via notification service and push provider; campaign UNKNOWN — actions,
  CSP owner, "open a new booking"; step 2 §2 action 3.
- Push copy "stays with you for 4 hours"; real window server setting, 2 h code default; countdown only on the card —
  actions, "open a new booking"; step 2 §4; lifecycles Measures and clocks.
- Window runs at any hour (gating off, code default) — step 2 §3, §4.
- Opening a booking/card/detail changes no state — actions, CSP owner rows "open a new booking", "read the home-feed
  card", "open an install already assigned".
- Push buttons "I can install"/"Can't install" only open the detail — actions, "open a new booking".
- Naming a Technician is the acceptance; nothing tells the CSP — core §7.1, §7.10; step 4 §3; actions "assign".
- Technician sheet pre-selects the tapper; "Send to team" assigns them — actions, "assign or change the Technician".
- Main-path date is the customer's, picked in `booking-fee-to-address` — step 3 intro; step 2 §1.
- Legacy CSP proposes today or tomorrow; proposing accepts — actions "propose a date"; lifecycles Allocation
  ASSIGNED → ACCEPTED.
- CSP date change once, tomorrow to +3 days — actions "change the date"; lifecycles Measures and clocks.
- After acceptance "cannot do it" = failure report; permanent refusal; customer tries (fourth failure ends); Quality OS
  counts seeded reasons only — actions "decline or report it cannot be done"; lifecycles Connection.
- Timeout: CANCELLED_BY_UPSTREAM, Allocation → UNASSIGNED, cooldown 4 h, same-connection count (limit 1),
  decline-pattern signal, reroute — lifecycles Allocation; step 2 §4.
- Quality OS records nothing for a decline or timeout — step 2 §3.
- Card turns grey "cancelled by the system", no reason; upstream-cancel event campaign UNKNOWN — step 7 §3; step 2 §2.
- Rollout screens: map, landmark, voice note, nearby connections, masked call, payout line — actions "open a new
  booking".
- Decline copy promises area; refusal is per connection — actions "decline" row; step 2 §3.
- Two switches must move together — actions CSP owner intro; step 2 §3.
- Rollout task drops a later-arriving date — step 3 §2 branches.
- Customer not told of reroutes; request expiry 7 days; routing failure limit 5 — actions Customer "read the chat
  banner"; lifecycles Connection; step 2 §4.
- Distance ranking off; ranked list only filters — lifecycles Allocation; step 1 §3.
- Admin acts as the owner; no record names the Admin — actions, Admin.

### Files read for P1
`USING-WORKFLOW-CONTEXT.md`; `00-core.md` (all); `01-actions.md` (all; CSP owner, Admin used); `02-lifecycles.md`
(Connection, Allocation, Install task and its fields, Measures and clocks); `steps/02-csp-allocation.md` (router),
`steps/04-technician-and-arrival.md` (router), `steps/03-install-date.md` (gap: whether the CSP picks a day on the
main path), `steps/07-failure-and-cancellation.md` (gap: what the CSP is told on a timeout); global:
`00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `10-Wiom-Systems-Thinking.md`,
`12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`;
`03-interdependence-context/README.md`.

---

## P2. Technician: a red "time has run out" warning at the customer's gate, and no arrival button

### What the reporter believes, checked against the folder

| Claim | What the folder says | Verdict |
|---|---|---|
| The CSP handed me the install this morning | Naming or changing the Technician is "CSP app: assign or change the Technician", allowed from TECHNICIAN_ASSIGNED on, even mid-install; the state stays (actions; lifecycles Install task TECHNICIAN_ASSIGNED → TECHNICIAN_ASSIGNED) | Consistent |
| A red warning says the time for it has run out | Two different things can show "overdue" red. (a) The CSP gateway shows a card red ("overdue") when Install badge still reads NORMAL and the end of the confirmed date has passed; its line counts down to the **install deadline** (72 h after the end of the date, code default). "Red means the 72-hour removal clock is running" — the task is still workable (actions, CSP owner "read the home-feed card"; step 4 §3; lifecycles Install badge). (b) The Technician's app shows "Overdue" for Install task INSTALLATION_REPORTED_FAILED — the CSP reported it cannot be done, the task is closed and the connection rerouted (actions, Technician "open a named install"). Whether the Technician's app shows the gateway's red card at all is not stated; the card row says "a Technician only their own" (inferred that the Technician sees the same feed) | The same red can mean "late but still yours" or "closed"; the screen does not say which |
| There is no button anywhere to tell it I've arrived | The install detail has "one start or resume button"; arrival is reached through it, after a pay-as-you-go page and a 3-pin plug check (actions, Technician "open a named install", "confirm arrival"). No button is labelled "arrived". If the task is INSTALLATION_REPORTED_FAILED, whether start shows is UNKNOWN. The app has no decline, failure report, on-site cancel, date change or reassignment; "Help" dials the Wiom PTL team's Trustline (actions, Technician intro) | True that nothing is labelled arrival; on a live task it is behind "start" |
| Should I call my CSP, wait, or just start | If the task is live (TECHNICIAN_ASSIGNED), arrival is accepted (TAS needs the caller to be the named Technician) and the install deadline only cancels if the connection-info step is not done by then (lifecycles Install task TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE; Measures and clocks "Install deadline"). If it is closed, TAS refuses arrival but "the app moves on even when TAS refused the arrival" (actions "confirm arrival"; step 4 §3), so "just start" can mean doing a whole install on a dead task. Nothing tells the Technician of a cancel, a reassignment away or a date change (actions "open a named install"; step 7 §3) | The right answer depends on a state the Technician cannot see |

### Q1. Where does this problem live?
Step 4 (Technician named and arrival), at the hand-over to step 5. Actor: Technician. Actions: "Technician's app: open
a named install", "Technician's app: confirm arrival". Records: Install task (TECHNICIAN_ASSIGNED vs
INSTALLATION_REPORTED_FAILED or CANCELLED_BY_UPSTREAM), Install badge plus the gateway's computed red, Booking status
(INSTALLATION_ROHIT_ASSIGNED → ROHIT_ASSIGNED_BUT_SLOT_BREACHED at the end of the date) (core §5 row "Technician
late, or the day passed with no one"; step 4 §1–§2; lifecycles Install task, Install badge, Booking status).

### Q2. Why does it happen?
1. **One colour, several truths, no instruction.** The red is computed by the gateway at each read and is not a TAS
   value; amber never turns red; the Technician's app maps unknown states to "New task" and INSTALLATION_REPORTED_FAILED
   to "Overdue" (actions Technician "open a named install"; CSP owner "read the home-feed card"; lifecycles Install
   badge). Nothing on the screen says "you can still do this until …" or "this is no longer yours".
2. **The date passed before the hand-over.** The date is the customer's (step 3 intro); the CSP named or changed the
   Technician after it. A CSP date change for a passed date is offered by the app but refused by the server (actions
   "change the date"); TAS's automatic re-dates move a dead date only at task creation and tell the customer only then
   (step 3 §2 branch). So a late install reaches the Technician still carrying yesterday's date.
3. **The Technician gets no state events.** No event tells the Technician of a cancel, a reassignment away or a date
   change (actions "open a named install"; step 7 §3); upstream cancels go to the owner and Admins only (actions CSP
   owner "read a notification").
4. **The app does not hold the server's answer.** Arrival moves on even when TAS refused it (actions "confirm
   arrival"; step 4 §3), and arrival is the Technician's word with no location check.
5. **The Technician has no lever.** No failure report, date change or reassignment; Trustline has no release tool
   (actions Technician intro; "wait for the customer's payment").
6. **The customer has already been told the day passed.** At 21:00 on the date the customer got a breach message
   with the Technician's name and number and the cancel popup hidden; a re-pick then splits the record
   (ISS-INSTALL-05) (step 4 §2 branches; lifecycles Booking status).

### Q4. What else moves if I change it?
- Arrival moves Booking status INSTALLATION_ROHIT_ASSIGNED or ROHIT_ASSIGNED_BUT_SLOT_BREACHED → INSTALLATION_ROHIT_ARRIVED,
  cancels the slot confirmation call, and for the plan-at-booking group writes INSTALLATION_PAYMENT_RECEIVED with no
  money (lifecycles Booking status, Booking payment status).
- Quality OS: the install's on-time flag (activation date not after the confirmed date) and the no-show count when the
  install deadline cancels after a Technician was named (lifecycles Measures and clocks; step 4 §2).
- The install deadline: stops mattering once the connection-info step is done (lifecycles Install task
  → CANCELLED_BY_UPSTREAM condition).
- Notification service / push provider recipients (core §3), the CSP gateway's feed and detail (core §3), both apps.
- Across workflows: `technician-job-execution` and `install-execution-wizard` share the on-site steps (core §8);
  Quality (no folder) gets the outcome. Unchecked beyond the hand-off table.

### Q10. Is this the right place to intervene?
The symptom shows at the gate (step 4 → 5), but it starts at the hand-over: the CSP assigns an install whose date has
passed, without being able to set a new day (server refuses a passed-date change) and without the customer's side
learning one (the booking service refuses a second naming before a breach and never stores a CSP date change; core
§7.3). Fixing that upstream (Option C) is the two-copies problem (core §7.2), which is costly and touches
ISS-INSTALL-05. The moment that hurts — a Technician who cannot tell whether to go in — is an information-flow gap
(10-Systems-Thinking §2 "Someone acts against their own interest… → Information flows") and can be closed at the
screen from TAS's own record without touching the date copies.

### Q3. What can change, and what can't?
- Hard limits untouched (00-Company-Context §5, §7). Collection stays in the customer app (core §7.5).
- CSP OS gate 4 / S1 "never left looking small in front of a customer" is exactly this failure (12-CSP-OS §7); the
  Technician is part of the CSP's operation. 13-CSP-Persona excludes Technicians, so persona reasoning is
  extrapolated: "will not wait without feedback", "will not interpret an ambiguous state" (§3).
- 12-CSP-OS §11.4: if the outcome needs Trustline's judgement at run time, the rule is wrong — so no manual release
  tool as the fix.
- Customer OS P4 (11-Customer-OS §5): a customer who waited is not penalised because we were late — a live late install
  should go ahead, not be blocked.

### Q5. What's already broken or unknown nearby?
- ISS-INSTALL-05 (re-pick after a breach: booking holds a new date, TAS the old) — must not tell the customer a date the
  Technician does not hold (step 4 §6; step 3 §6). The recommendation does not touch dates.
- ISS-INSTALL-03 (TAS does not check the named Technician belongs to the CSP) — the design does not use "named
  Technician" as proof of who did the work (step 4 §6).
- ISS-INSTALL-04 (Technician-assigned and arrival messages write over a cancelled booking) — another reason the app
  must stop when TAS refuses arrival on a closed task (step 4 §6).
- Unknowns: push campaigns (core §9); whether the Technician's app shows the gateway's red; whether start shows on an
  INSTALLATION_REPORTED_FAILED task; Quality OS no-show go-live setting (core §9).

### Options
**A. Tell the Technician, at the gate, what the task's state lets them do (information + one rule).** The install
detail shows one server-decided line and one next act: *still yours, late* ("The day was <date>. You can still install
this until <deadline time>.") with "I've arrived" as the first button; *no longer yours* (reported failed, cancelled,
reassigned away) ("This install is closed — do not start. Call <CSP>") with a call-CSP button and no start; the app
stops when TAS refuses a step and shows why. The named Technician also receives the cancel, reassignment-away and
date-change events TAS already emits to the owner and Admins.
**B. Remove a step: merge "confirm arrival" into the first on-site act.** Pressing start (or the selfie) records
arrival; the pay-as-you-go and plug pages follow, so there is no separate arrival gate to hunt for.
**C. Intervene upstream at the hand-over (different place).** When the CSP assigns or reassigns an install whose day
has passed, the CSP app asks it to set a new day with the customer first; the server accepts a passed-date change;
TAS's new date reaches the booking and the customer. The Technician never receives an "expired" task.
**D. Give Trustline a release/confirm tool.** Rejected below.

### Recommendation: A (state-truth at the gate), with B's arrival-first button folded in
- **Rules.** The Technician's app follows TAS's answer: a refused arrival or step stops the flow with the reason. On a
  closed task no start is offered.
- **States.** None new. The screen is driven by Install task state (TECHNICIAN_ASSIGNED and later open states vs
  INSTALLATION_REPORTED_FAILED, CANCELLED_*, DECLINED, or not the named member) and by the install deadline time TAS
  already holds. The gateway's red is replaced, for the Technician, by the deadline line.
- **Information.** Late-but-yours shows the old day and the deadline time; closed shows "closed, don't start, call
  <CSP>". The Technician gets cancel / reassigned-away / date-moved events. The CSP app shows the same deadline line.
- **Money.** None moves. (On a live late task the customer's install-day payment proceeds as today, step 5.)
- **Who does what.** Technician: arrives and works, or stops and calls the CSP. CSP: unchanged, but now hears from its
  Technician only when the task is really closed. Trustline: nothing new.
- **Total cost and shifted burden (Q7).** Low to moderate: Technician's app detail states and copy, one rule (honour
  TAS refusals), a recipient added to existing TAS events, the gateway's deadline time. It removes work: calls from the
  gate to the CSP or Trustline, and wasted installs on closed tasks. No burden moves to people.
- **Cases outside the normal path (Q8).** The deadline passes mid-visit: the deadline only cancels before the
  connection-info step (lifecycles Install task), so the line should say "start before <time>" and after that step
  the deadline no longer applies. The customer re-picked a new date after the breach (ISS-INSTALL-05): the Technician
  may arrive on TAS's day while the customer expects another; arrival still moves Booking status forward, so the
  booking catches up — the customer is told the Technician arrived. Reassigned away while travelling: the event and the
  "closed" screen catch it; with no data signal, the app re-reads on open. A dead task where the customer is ready: the
  Technician calls the CSP; the connection is already rerouted to another CSP (step 7 §2) — this design does not let the
  Technician revive it. Offline at the gate: the app shows the last known state and its age.
- **What else moves (Q4).** Notification recipients and push campaigns; gateway detail fields; both apps' banners; on
  a late install, Quality OS's on-time flag (not on time, as today). Nothing touches the booking's dates.
- **Issues it touches (Q5).** Leaves ISS-INSTALL-05 alone (no date is told to anyone); does not lean on the named
  Technician as proof (ISS-INSTALL-03); reduces ISS-INSTALL-04's exposure by stopping arrival on closed tasks.
- **Why not B alone:** it moves the button but not the meaning of red. **Why not C now:** it needs the booking to
  accept TAS's date (core §7.3), the two-copies problem; worth doing, but separately. **Why not D:** a person deciding
  at run time is the rule being wrong (12-CSP-OS §11.4; tradeoff 9).

### Q6. How would we know it worked?
1. Technician-app opens of tasks after the end of their date, split by Install task state at open; then whether arrival
   followed within 1 h.
2. Arrival (and later step) commands refused by TAS, by task state — and how many were followed by further steps in the
   app (today the app moves on); target: none followed.
3. Calls from Technicians to the CSP or Trustline within 30 min of opening an overdue task (Trustline call logs; masked
   call records), before/after.
4. Late installs completed: tasks assigned or reassigned after the end of their date that reach RATING_PENDING before
   the install deadline vs those cancelled by it.

### Q9. Known and assumed
- **Known (code):** what red means on the CSP card, what "Overdue" means in the Technician's app, that arrival sits
  behind start, that refused arrivals do not stop the app, that the Technician gets no cancel/reassign events.
- **Assumed, and could overturn it:** that the reporter's task was live and late (gateway red), so the right answer
  was "go in". If most such screens are closed tasks (INSTALLATION_REPORTED_FAILED, cancelled, or reassigned away),
  the design's weight moves to "stop and tell" and to telling the customer — and to Option C, since the CSP is handing
  out work it has already given up.
- **Queries to test it:** (a) for tasks whose named Technician changed on a day after the task's date, the task state
  at the next Technician-app open; (b) count of tasks in INSTALLATION_REPORTED_FAILED or CANCELLED_* where the
  Technician's app later sent arrival or a step; (c) whether the Technician's app renders the gateway's overdue flag
  (app analytics screen events for the red banner, by task state).

### Questions for a person
- Should a CSP be able to hand over an install after its day has passed without setting a new day with the customer?
- Who should the Technician call from the gate: the CSP (their employer) or Wiom (Trustline)?

### What the implementation stage must confirm in code
Whether the Technician's app reads the gateway's red/overdue flag; what it shows (and whether start shows) for each
closed state; that TAS's arrival refusal reason is returned to the app; that TAS's cancel/reassign events can carry
the named Technician as a recipient.

### FACTS RELIED ON
- Red card: badge NORMAL and end of confirmed date passed; line counts down to the install deadline; amber never turns
  red; red means the 72-hour removal clock is running — actions, CSP owner "read the home-feed card"; step 4 §3;
  lifecycles Install badge.
- Owner and Admins see every card, a Technician only their own — actions, "read the home-feed card".
- Technician's app: unknown states show "New task" with start; INSTALLATION_REPORTED_FAILED shows "Overdue"; no event
  for cancel, reassignment away or date change — actions, Technician "open a named install".
- Install detail has one start or resume button — same row.
- Arrival offered at TECHNICIAN_ASSIGNED after a pay-as-you-go tick and a 3-pin check; app moves on when TAS refused —
  actions "confirm arrival"; step 4 §3.
- TAS: arrival needs the caller to be the named Technician — lifecycles Install task TECHNICIAN_ASSIGNED → ARRIVED_AT_SITE.
- Technician app has no decline, failure report, on-site cancel, date change or reassignment; Help dials Trustline —
  actions Technician intro.
- Trustline cannot release a waiting task — actions "wait for the customer's payment".
- Install deadline 72 h after end of date; cancels only before the connection-info step; no-show in Quality OS after a
  Technician was named — step 4 §2, §4; lifecycles Measures and clocks, Install task → CANCELLED_BY_UPSTREAM.
- Change of Technician allowed mid-install; booking refuses a second naming unless a breach came first — step 4 §2;
  lifecycles Install task.
- Breach at 21:00: Booking status → ROHIT_ASSIGNED_BUT_SLOT_BREACHED, message with Technician name/number, cancel popup
  hidden; nothing to the CSP — step 4 §2; lifecycles Booking status.
- Re-pick after a breach splits the date (ISS-INSTALL-05) — step 3 §2, §6; step 4 §6.
- CSP date change for a passed date: app offers days the server refuses — actions "change the date".
- Automatic re-dates tell the customer only at task creation — step 3 §2.
- Upstream cancels go to owner and Admins; the named Technician gets none; the Technician's app may still show the task
  as new — step 7 §3; actions CSP owner "read a notification".
- On-time: activation date not after the confirmed date — lifecycles Measures and clocks.
- Arrival moves Booking status, slot call and (plan-at-booking group) payment status — lifecycles Booking status,
  Booking payment status; actions "confirm arrival".

### Files read for P2
Same folder files as P1; router steps `steps/04-technician-and-arrival.md` and `steps/03-install-date.md`, plus
`steps/07-failure-and-cancellation.md` (gap: what the Technician is told on a cancel or failure); global:
`00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `10-Wiom-Systems-Thinking.md`,
`11-Wiom-Customer-OS-Principles-WIP.md`, `12-Wiom-CSP-OS-Principles-WIP.md`, `13-CSP-Persona.md`,
`15-Wiom-Evidence-Principles-WIP.md`. Step 5 was not opened: no gap needed it.

---

## P3. Customer: paid six days ago, told to expect a call, no call and no day

### What the reporter believes, checked against the folders

| Claim | What the folders say | Verdict |
|---|---|---|
| The message right after paying said to expect a call | Message wording lives in the message orchestrator's templates, outside the code read (UNKNOWN) (actions Customer intro; BFA core §9). After the address the slot-first groups get an acknowledgement, a confirmation card, a support number and a "finding an engineer" message (BFA actions "save the address"). Calls exist only on the legacy path (IVR date calls after a CSP proposes; actions "IVR call") and as the CSP's masked call once a date is on the task (actions CSP owner "call the customer") | Plausible; exact words UNKNOWN |
| No message has given me any day | Every live group picks its own date on a page right after paying, with no skip (BFA actions "pick an install date"); the confirmation card carries the date (BFA step 3 §3). Legacy groups get a day only when a CSP proposes one (step 3 §2). If a picked date passed with no Technician, the customer got a breach message repeating it at 21:00 (lifecycles Booking status CUSTOMER_SLOT_CONFIRMED → CX_CONFIRMED_BUT_SLOT_BREACHED) | True only for a legacy-group booking, or if the customer does not read their own pick as a confirmed day. Which group the reporter is in decides much below |
| I don't know if my address was accepted by whoever is supposed to come | No coverage check after payment; the zone lookup in Connection Lifecycle OS is the only one, and its refusal is only logged; the customer is told "confirmed" and "finding an engineer" either way (BFA core §7.3–§7.4; BFA step 4 §2; step 1 §2). The banner's "Booking done ✓" checks only that an address exists (actions Customer "read the chat banner") | True: nothing tells the customer whether the CSP side has the booking |
| Or I've been forgotten the moment I paid | Several real paths leave a paid booking with nobody: request refused or failed (no connection, waits for the 14-day cap); request REQUESTED but every offer declined or timed out (rerouted silently; request expiry at 7 days, code default, ends it with a full refund); an exiting CSP's installs cancelled with the booking service not told; an address changed through the location-change route, which sends no connection request (step 1 §2; step 2 §2; step 7 §1 table; BFA step 3 §2). Nothing tells the customer of a decline, failure, timeout or reroute (step 7 §3) | Possibly true, and the customer cannot tell which |
| Calling to ask will push me ahead of my turn | There is no customer queue: routing orders CSPs for one connection, not customers (lifecycles Allocation UNASSIGNED → ASSIGNED). Asking in chat changes no state (actions "Chat: ask about the booking"). But no one can act on the answer either: no Wiom Hub screen cancels, reassigns or re-dates a booking (actions Wiom CX team intro); the call-request record is read by nothing (BFA step 5 §2) | The fear is unfounded; the deeper problem is that asking reaches no one who can act |

**At day six, the clock matters.** If the connection is still REQUESTED, the request expiry (7 days, code default)
will end it within about a day with a full refund and a closure message (lifecycles Connection REQUESTED → DEACTIVATED;
step 7 §2 table "Request expiry"). If no connection exists, nothing moves until the 14-day cap (step 1 §2). If no
address was ever saved, the day-5 auto-close should already have cancelled it (lifecycles Customer booking state
PAID_NOT_CONFIRMED → CANCELLED_REFUND_INITIATED) — so a customer with no message at day six most likely saved an
address.

### Q1. Where does this problem live?
At the hand-off between `booking-fee-to-address` step 4 (connection request) and `address-to-install` steps 1–2 (the
request reaching the CSP side; allocation). Actor: Customer. Actions: "Customer app: read the chat banner", "Chat: ask
about the booking" (actions Customer; BFA actions "save the address"). Records: Customer booking state
(AWAITING_CSP_ACTION, NO_CSP_ACTION_YET_DELAYED), Booking status (CUSTOMER_SLOT_CONFIRMED or G2_TRIGGERED /
ZERO_PARTNER_INTEREST), Connection (none, or REQUESTED), Allocation (UNASSIGNED / ASSIGNED, cycling) (core §5 row 1;
BFA core §5 "Address saved, told 'confirmed', and no CSP ever called"; step 1 §1; step 2 §1).

### Q2. Why does it happen?
1. **The request goes once and its answer reaches nobody.** One send, no retry, refusal or failure only logged; the
   booking service has no marker that the request landed (step 1 §3; BFA step 4 §3; core §7.2).
2. **The customer's progress messages run on the booking service's own copy.** The 48-hour delay message reads the
   booking's own fields and cannot see a named Technician or a configured Netbox (step 2 §3 "What the customer is
   told"; core §7.9); "confirmed" and "finding an engineer" go out whether or not a connection exists (BFA step 3 §3).
3. **The CSP side's progress is dropped at the boundary.** A decline, failure or timeout sends the booking service a
   task-cancelled message "further attempts expected", which it only logs (step 2 §2; step 7 §3); a CSP taking the
   booking (Allocation ACCEPTED) sends the booking nothing until a Technician is named (step 4 §2).
4. **The backstops are silent timers.** Request expiry (7 days), the 14-day cap and the day-5 auto-close stand in for
   reconciliation and tell the customer only when they cancel (BFA core §7.5; lifecycles Measures and clocks).
5. **No human loop.** Chat replies come from state + intent pairs, some of which send nothing (actions "Chat: ask");
   call requests are read by nothing; Wiom CX team can see the connection and its tasks (Wiom Hub Installation
   Journey, Booking Detail's CSP from the newest connection) but has no screen that acts (actions Wiom CX team).
6. **The customer's own fear fits the persona.** The first-time buyer's first two questions are "does it reach my
   lane" and "if it does not, what happens to my money" (14-Customer-Persona §4); both are unanswered here.

### Q4. What else moves if I change it?
- Booking service: Customer booking state (the delay/breach messages and closures read it), Booking status, the chat's
  reply workflows, the customer app banner (reads only status, payment status, group, date, install marker) (lifecycles
  Customer booking state; actions Customer intro).
- Connection Lifecycle OS's request answer and closures; TAS's task-created / task-cancelled messages; Demand
  Allocation's routing (core §3).
- Refund paths: any automatic closure adds a refund door — ISS-INSTALL-17, ISS-BOOKING-18 (step 7 §6).
- Message orchestrator templates (edited in Wiom Hub) (core §9).
- Across workflows: `booking-fee-to-address` owns the payment, date, address messages, the cancel dialog and the fee
  refund (core §8 rows 1, 3, 4; BFA core §8). `serviceability-waitlist` would own an out-of-zone paid booking but
  nothing hands it over (step 1 §5). Checked against both hand-off tables; otherwise unchecked.

### Q10. Is this the right place to intervene?
The symptom shows as silence after payment, but it starts in two places: the boundary where the CSP side's answers
are dropped (an information-flow gap, 10-Systems-Thinking §4 "Information flows"), and upstream where a paid address
is never checked for coverage until the one-shot request (BFA core §7.4). Removing the need to tell the customer
"we're still looking" is the deeper fix — check coverage before taking the money and offer the booking only where a CSP
holds it quickly — but that is a different workflow and does not help the customer already waiting. The boundary fix
serves every path that leaves a booking with nobody, not only the out-of-zone one.

### Q3. What can change, and what can't?
- Hard limits untouched; cash-flow fit is helped (the customer's money is visibly safe) (00-Company-Context §5).
- Customer OS (11-Customer-OS §9 binds): C1 "one fact, one owner" — whether a CSP holds the booking is owned by Connection
  Lifecycle OS / Demand Allocation OS / TAS, not by the booking service's copy; the customer must be told from the
  owner. C3 "states say what is true now" — "Booking done ✓" is not. P1 "truth before convenience". Settled: "Tell them
  they are at risk… No. Customers see what is happening and what to do about it" (§7) — so show progress and the next
  step, not internal labels. Settled: "Auto-confirm the slot if they do not reply. No." — do not invent a date to
  reassure.
- Tradeoffs 5 and 9 (02-Strategic-Tradeoffs): no per-customer human chasing as the fix.
- Making "no CSP has it yet" a customer-visible state is adding a kind of truth (11-Customer-OS §4) — escalate the state
  set to a person; the timings are settings.

### Q5. What's already broken or unknown nearby?
- ISS-INSTALL-01: Connection Lifecycle OS takes requests and cancellations from any caller — must not extend those routes
  (step 1 §6; BFA step 4 §6).
- ISS-BOOKING-69: the request goes for an unpaid booking — must not use the request trigger as a payment check (BFA step
  4 §6).
- ISS-INSTALL-17 / ISS-BOOKING-18: every closure path refunds again, no shared refund record — must not add a closure or
  refund path (step 7 §6; BFA step 5 §6).
- ISS-BOOKING-76: day-5 and 14-day timers count from the account's first payment — must not rely on them per booking
  (BFA step 5 §6).
- ISS-BOOKING-03: the location-change route writes G2_TRIGGERED and sends no request (BFA step 3 §6).
- Unknowns: message wording; live group shares; how many requests are refused or lost (core §9; step 1 §7).

### Options
**A. Tell the customer the CSP side's truth, from its owner, at each change — with the automatic backstop stated.**
The booking service records the facts it now drops (the request's answer; a CSP holding the booking; a CSP dropping it
and the reroute; a Technician named) and the chat/banner shows them as a progress line with the next honest step.
**B. Move the coverage check upstream (different place; removes the blind request).** Check the location against
Capacity Coverage OS zones at the address step (or before payment) and keep a refused location out of "confirmed".
**C. Bound the wait with a stated promise (rule + parameter).** At a set age with no CSP holding the booking, the
customer is told and offered a choice: keep waiting, or cancel now with the full refund.
**D. Remove the CSP acceptance step (merge allocation and acceptance; see P1 Option C).** The booking is a CSP's on
routing, so the customer is told who has it at once.
**E. Wiom CX team calls at 48 hours.** Rejected (tradeoffs 5, 9; 12-CSP-OS §11.4 by analogy: a person compensating for
a missing loop).

### Recommendation: A, with C's stated choice as its last line
- **Information flow (the core).** The booking service stores, and does not merely log: (1) the connection request's
  answer — accepted, refused (outside every zone), or failed (and a failed send is retried rather than latched);
  (2) TAS's task-created message for a CSP holding the booking (new; today the booking hears nothing until a Technician
  is named); (3) TAS's task-cancelled "further attempts expected" (already sent, today logged only); (4) the
  Technician-assigned message (already used). The owner of each fact stays the CSP side (C1); the booking keeps only a
  read copy for the customer.
- **What the customer sees (chat banner + a reply to "where is my booking").** In plain words, by fact: "Your address
  is in our service area. We are finding your installer." → "An installer is reviewing your booking." → "<Name> will
  come on <day>." When no CSP holds it after a set time (a setting): "No installer has confirmed yet. If nobody does by
  <date>, your full ₹<amount> comes back automatically — you don't need to do anything. You can also cancel now and get
  it all back." The <date> is the existing backstop (request expiry), read from Connection Lifecycle OS, not invented.
  A refused request says so at once ("we can't serve this address yet") with the same full-refund choice.
- **Rules.** No new automatic closure or refund path (ISS-INSTALL-17, ISS-BOOKING-18): refused requests are refunded
  through the customer's own cancel, which already refunds in full (BFA actions "cancel the booking"); its false "won't
  be refunded" warning must be corrected to match, or the offer is a lie. Asking in chat never changes the booking's
  place — there is no place to change.
- **States.** One new customer-facing kind of fact ("no installer holds it yet") — escalate as an architectural change
  (11-Customer-OS §9.3). Existing Customer booking state values that nothing writes (SLOT_CONFIRMED_AWAITING_TECHNICIAN,
  TECHNICIAN_ASSIGNED; lifecycles Customer booking state) are not to be revived blindly: implementation decides whether
  they fit.
- **Money.** None moves in the design itself; the full refund follows existing paths.
- **Who does what.** System: records and tells. Customer: waits informed or cancels. Wiom CX team: reads the same line
  in Booking Detail when a customer phones (no new tool). CSP: unchanged.
- **Total cost and shifted burden (Q7).** Moderate: booking service storing three answers, one new TAS→booking message,
  a retry on the request send, chat templates and banner logic, the cancel dialog copy. It removes work (customer
  calls, CX explanations) and shifts none onto people.
- **Cases outside the normal path (Q8).** Legacy groups: the "day" line comes from the CSP's proposal and the IVR call,
  as today. Address changed after the request: the CSP side keeps the old one (BFA step 3 §2) — the line must not say
  "your new address is with the installer". Location-change route that never sends a request (ISS-BOOKING-03): shows
  "not sent" rather than "finding". CSP exit cancels the install with the booking not told (step 7 §1): needs the exit's
  cancel to reach the booking as (3), else the line freezes on "reviewing" — implementation must confirm. Request expiry
  vs 14-day cap: the stated date must be the earlier one that will actually fire; with ISS-BOOKING-76 the cap's per-booking
  date is unreliable, so state only the connection's expiry. Customer cancels after a CSP took it: existing cancel path.
  Message orchestrator template missing for a group (BFA actions "pay the booking fee"): the banner carries the fact
  even if the chat message fails.
- **What else moves (Q4).** Delay/breach messages should read the new facts rather than the booking's own fields;
  Wiom Hub Booking Detail can show the same line; the cancel dialog copy (`booking-fee-to-address`).
- **Issues it touches (Q5).** Avoids new refund doors (17/18); does not extend Connection Lifecycle OS's open routes
  (ISS-INSTALL-01) — it reads answers, not new calls; does not treat the request trigger as a payment check (69); does
  not rely on per-booking day-5/14-day timers (76).
- **Why not B first:** it fixes only out-of-zone requests and lives in another workflow; it is the right follow-on.
  **Why not C alone:** a choice without the progress facts is still a guess. **Why not D:** see P1.

### Q6. How would we know it worked?
1. Paid bookings with an address and no connection after 1 h (request refused or lost): count per week, and their time to
   the customer's first message about it (target: minutes, not the 14-day cap).
2. Bookings reaching request expiry or the 14-day cap without a CSP ever holding them, and how many customers cancelled
   earlier after being told (choice taken vs waited).
3. Chat "where is my booking" intents per booking in the first 7 days, and the share that got no reply (state+intent
   pairs with no workflow).
4. Support contacts (Wiom CX team) per paid booking before a Technician is named.
5. Guard: customer cancel rate before a CSP holds the booking must be read against how long those bookings would have
   waited — a rise is not failure if they were going to expire anyway.

### Q9. Known and assumed
- **Known (code):** one-shot request, refusal only logged, reroutes untold, silent backstops, banner reads the address,
  chat can stay silent, Wiom Hub cannot act.
- **Assumed, and could overturn it:** that most six-day silent bookings do reach the CSP side and are cycling through
  CSPs (so progress facts exist to show). If most never got a connection at all (refused or lost), the lever is B and the
  request retry, and the "reviewing" lines rarely fire.
- **Queries to test it:** (a) paid bookings 5–7 days old with Customer booking state AWAITING_CSP_ACTION or
  NO_CSP_ACTION_YET_DELAYED, joined to Connection Lifecycle OS by customer: none / REQUESTED / PENDING_INSTALL; for
  REQUESTED, the number of install tasks created and their end states (DECLINED, CANCELLED_BY_UPSTREAM); (b) booking
  service logs of refused/failed connection requests per week; (c) booking group shares among these (legacy vs live) —
  decides whether "no day" is the customer's misreading or the legacy path; (d) whether the 48-hour delay message was
  sent to these customers (message orchestrator send logs).

### Questions for a person
- May the customer be shown "no installer has confirmed yet" as a state? (A new kind of customer-facing truth.)
- After how long without a CSP holding the booking should the customer be told and offered the choice? (Setting; owner.)
- Who owns the cancel dialog's false "won't be refunded" line (`booking-fee-to-address`)?
- Should a refused (out-of-zone) paid booking go to a waitlist (`serviceability-waitlist`) rather than wait?

### What the implementation stage must confirm in code
Where the request's synchronous answer is available to store; whether TAS can send a task-created message to the
booking service; whether an exit's CSP-wide deactivation can reach the booking; the prod request expiry; which group
templates exist in the message orchestrator.

### FACTS RELIED ON
- Request sent once; failure or refusal only logged; no marker it landed — step 1 §2–§3; BFA step 4 §2–§3; core §7.2.
- "Confirmed" card and "finding an engineer" sent at the address save whether or not the request went — BFA actions
  "save the address"; BFA step 3 §3; BFA step 4 §2.
- No coverage check after payment — BFA core §7.4; BFA step 3 §3.
- Every live group picks a date right after paying, no skip — BFA actions "pick an install date".
- Legacy groups: CSP proposes; IVR calls up to 4 tries — step 3 §2; actions "IVR call".
- Message wording UNKNOWN — actions Customer intro; core §9; BFA core §9.
- Banner "Booking done ✓" checks only the address — actions Customer "read the chat banner"; BFA actions "read the chat
  banner".
- Nothing tells the customer of a decline, failure, timeout or reroute — actions "read the chat banner"; step 7 §3.
- Task-cancelled "further attempts expected" only logged — step 2 §2; step 7 §3; lifecycles Install task → DECLINED.
- Booking hears nothing on acceptance until a Technician is named — step 4 §2; step 2 §3 "What the customer is told".
- 48-hour delay message from the booking's own clock, blind to a named Technician — step 2 §2–§3; lifecycles Customer
  booking state AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED.
- Request expiry 7 days at REQUESTED, full refund and closure — lifecycles Connection; step 7 §2 table.
- 14-day cap only backstop for a lost request; day-5 auto-close while PAID_NOT_CONFIRMED — step 1 §3; lifecycles
  Customer booking state; BFA step 5 §2.
- CSP exit cancels installs; booking not told — step 7 §1; lifecycles Connection.
- Location-change route sends no request (ISS-BOOKING-03) — BFA step 3 §2, §6.
- Routing orders CSPs for one connection; no customer queue — lifecycles Allocation UNASSIGNED → ASSIGNED.
- Chat ask changes no state; some state+intent pairs send no reply — actions "Chat: ask about the booking".
- Wiom Hub cannot cancel, reassign or re-date; CX sees connection and tasks — actions Wiom CX team.
- Call requests read by nothing — BFA actions "request a call instead"; BFA step 5 §2.
- Customer cancel refunds in full; its dialog says the fee won't be refunded — BFA actions "cancel the booking"; BFA step
  5 §3.
- Closure paths each refund, no shared record — step 7 §3, §6; BFA step 5 §6.

### Files read for P3
Same folder files as P1 (core, actions, lifecycles: Booking status, Booking payment status, Customer booking state,
Booking install marker, Booking refund timer, Connection, Allocation, Install task, Measures and clocks); router steps
`steps/01-connection-request.md`, `steps/02-csp-allocation.md`, `steps/07-failure-and-cancellation.md`; sibling
`booking-fee-to-address/00-core.md`, `01-actions.md` (Customer section), router steps `steps/04-connection-request.md`,
`steps/03-address.md` (§2–§3, §6–§7), `steps/05-cancellation.md`; the sibling's `02-lifecycles.md` was not opened
because this folder's lifecycles carry the shared records (Customer booking state, Connection) with the same values.
Global: `00-Wiom-Company-Context.md`, `02-Wiom-Strategic-Tradeoffs.md`, `10-Wiom-Systems-Thinking.md`,
`11-Wiom-Customer-OS-Principles-WIP.md`, `14-Customer-Persona.md`, `15-Wiom-Evidence-Principles-WIP.md`;
`03-interdependence-context/README.md` (not built).
