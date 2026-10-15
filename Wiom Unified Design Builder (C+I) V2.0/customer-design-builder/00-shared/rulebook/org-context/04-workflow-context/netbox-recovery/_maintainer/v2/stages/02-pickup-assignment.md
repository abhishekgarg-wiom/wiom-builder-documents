# Stage 2 · Pickup task creation, home feed and assignment

**Status:** DRAFT, not LOCKED · **As of:** 2026-10-01 · Read with `USING-WORKFLOW-CONTEXT.md` and `00-core.md`.

## 1. What this stage is

Starts when TAS opens a pickup task for the CSP on the connection (Connection Lifecycle OS's record, carried through Asset Custody OS's signal) and tells it by push and feed.

- **Entry:** task *pending* (`PENDING_PICKUP`: created, not acknowledged), deadline badge *normal* (`NORMAL`), held by the CSP with no team member named.
- **Exit:** owned by the CSP or a delegated Technician and *under way* (`IN_PROGRESS`), ready for field work (stage 3); or closed without it (rescue, supersede, report-unable, 30-day loss), later aged out of the feed.

## 2. Normal path

*implemented*
1. Asset Custody OS signals that a DEPLOYED Netbox entered *awaiting recovery* (`CUSTOMER_RECOVERY_PENDING`); TAS opens one pickup task for the CSP that signal carries.
2. TAS stores a customer snapshot (§4), sets a deadline, stamps the ₹200 deduction line, and counts one unseen item.
3. The CSP's Owner and Admins get a "pickup created" push.
4. On the CSP app home feed the pickup joins one group card, "{n} नेट बॉक्स पिकअप" (n Netbox pickups), whose single line names the most urgent kind of work.
5. The CSP opens the group, then a pickup (clearing its "new" mark): customer, address, deadline, reward, deduction, executor.
6. The CSP taps "पिकअप शुरू करें" (start pickup), acknowledging it and moving it to under way, or assigns it, which also acknowledges first.
7. If delegated, TAS records the member. The named member, any role, is meant to get a push (it opens the pickup in the Technician app, Home in the CSP app) and masked calling switches to them; delivery is UNKNOWN (§6). A Technician sees the pickup already under way.

## 3. Experience

### CSP (Owner)
*implemented*
- **Sees:** one push per pickup, with no customer, deadline or count; tapping it, or a pickup link, lands on Home (ISS-NBREC-192). On the home feed, pickups show only inside one group card (a new one lifts it to the top); the Netbox tab and Connections view are doors to different flows (stage 3). Rows show customer, Netbox id and a place, often blank (ISS-NBREC-185), a countdown before work starts, and never an assignee (ISS-NBREC-227). Address and phone are only on the detail, which promises the reward at once and warns of ₹200 from the Security Deposit.
- **Connections "closing" group:** every pending-deactivation connection, captioned as needing a Netbox pickup; a row has a pickup button only while an active task exists for it, and a failed TAS read blanks every button. Never-installed connections sit here for good (ISS-NBREC-231).
- **Detail:** a delegated pickup names the member in a banner, beside a deadline pill computed from the phone clock (ISS-NBREC-226). The CSP app treats every delegated pickup as someone else's job for every viewer, the delegate included (ISS-NBREC-233).
- **Decision:** do it myself, delegate, or send it back to Wiom.
- **Misled:** the group line asks to assign pickups the CSP already holds (ISS-NBREC-90) and says "resend photos" after a final rejection (ISS-NBREC-91); four surfaces judge overdue four ways (ISS-NBREC-100, ISS-NBREC-101).
- **Cannot see:** photo attempts left, an acknowledge step (ISS-NBREC-162), calls or visits (stage 3), assignment history (ISS-NBREC-98), why the pickup was raised (ISS-NBREC-109) or cancelled. The Netbox tab's pickup list shows dues, not tasks (stage 6).
- **Cannot do:** pass a pickup to another CSP (ISS-NBREC-36); send a delegated or overdue under-way pickup back to Wiom (ISS-NBREC-93).
- **Promised vs paid:** the reward line becomes a hyphen at the deadline, though Compensation OS pays within a longer window (ISS-NBREC-89). A finished pickup "will close automatically in {hours} hours"; nothing closes it (ISS-NBREC-160, ISS-NBREC-176).

### Admin (Manager, Manager Plus)
*implemented*: same push and feed. "New" marks live on the task, so one Admin's open clears it for the whole CSP. Any Admin can acknowledge, assign or report-unable any of the CSP's pickups (ISS-NBREC-63). A Manager-only Admin is told of the pickup but not its payout (ISS-NBREC-151).

### Technician
*implemented*: sees only delegated pickups, as separate cards, already under way and opening on "complete pickup" with report-unable. Only the assignment push opens the pickup; the app accepts no outside link. A pickup taken back or re-delegated vanishes from their feed with no notice; old links fail (ISS-NBREC-106). Its app has one pickup flow and none of the CSP app's older doors.

### Wiom Ops team
*implemented*: Wiom Hub "Netbox Pickup Tickets" lists tasks newest first, filterable by Netbox id and CSP, with created date, state and photo status; it cannot select pending (ISS-NBREC-94). Cancelled rows carry no reason. No deadline, overdue mark, assignee, customer or place; no action chases, escalates or moves a pickup; no overdue alert (ISS-NBREC-35).

### Customer
*implemented*: sees nothing here; their view follows the legacy pickup record (stages 1, 7). Their phone is fetched at call time (stage 3).

## 4. Mechanics and parameters

*implemented unless marked*
- **One active task per Netbox.** A repeat signal for the same connection is dropped; one for a different connection closes the old task as "cancelled, rescued" and opens a new one (supersede).
- **The task's CSP is set once**, from the connection's CSP in custody's signal (custody's holder is not read); nothing moves a pickup between CSPs (ISS-NBREC-36).
- **Closure.** Closed tasks accept no further change (a completed task never becomes cancelled). Only custody returned or recovery confirmed (completed), a non-recovery loss (failed), or rescue, supersede, report-unable or exit escalation (cancelled) close it; any other custody change, a loss for another reason included, leaves it open (ISS-NBREC-09, -10).
- **Snapshot, not live.** One best-effort lookup at creation (Connection Lifecycle OS, then the customer backend) stores name, address text and saved-address id; on failure the place is the zone id or "UNKNOWN". Later address edits never reach the task; no customer phone or id is stored.
- **Three clocks.** Deadline = TAS's copy of the recovery start (Asset Custody OS's processing time) + the recovery window; custody's own recovery start drives the 30-day loss; badges run from TAS's processing time (ISS-NBREC-96). Nothing happens server-side at the deadline; displays turn overdue and the reward line becomes a hyphen.
- **Badges, the only resurfacing today.** Urgent (`URGENT`) and overdue (`OVERDUE`) change the badge and add a timeline line; no push, reassignment, escalation or event follows (ISS-NBREC-35, ISS-NBREC-153). Both add a "new" mark and refresh attention time. Their one-shot timers are made only at task creation (photo timeout at photo submit), and only if TAS's scheduler runs; the in-repo prod config turns it off (ISS-NBREC-01). Turning the flag on later badges no open pickup (ISS-NBREC-207). A deadline push needs a new TAS event, a notification-side timer like restore's SLA warning (its flag is also false, prod yml), or a cron scan (Reminder precedents).
- **Acknowledgement record.** Only an attention-log row: no acting member; its event has no consumer. Start, overflow resolve and assign all acknowledge (ISS-NBREC-210). The timeline's actor is the current assignee on each read, not who acted (ISS-NBREC-220).
- **Assignment** (*self* `SELF`, *delegated* `TEAM_MEMBER`). Assigning changes no state and raises no "new" mark; "self" on a non-delegated task records nothing; a counter rises from the second assignment. TAS checks only that the path CSP id matches and the task is pending or under way, never the member's roster membership; it stores whatever name is sent.
- **Roster.** The assignment sheet lists every active CSP user, any role, caller as "myself"; for a pickup it pre-selects the first other member (self only if alone), unlike install.
- **Retention.** A closed pickup stays in the group while its *last attention time* is inside the window. Creation, start, photo submit, photo rejection and badges refresh it; assign and closing do not, so one untouched for 30 days vanishes on close (ISS-NBREC-176).
- **Reminder precedents (not used by NBREC).** TAS's daily install reminder: an outside daily cron call makes TAS scan open install tasks, bump attention, and send one summary per CSP to Owner and Admins plus one per assigned member. It is not gated by the TAS scheduler flag; an empty state list (config) switches it off; whether the prod cron rule exists is UNKNOWN. A scan-based pickup reminder would need its own cron rule and entry point, not the rollout gate (ISS-NBREC-01). The notification service's restore SLA warning: a one-shot timer 30 minutes before the deadline, to Owner, Manager Plus and Manager. All bypass Do Not Disturb.
- **Grouping.** A presentation wrapper; tasks stay individual. Its line is the first non-empty bucket of nine, photo rejected first; members sort by newest attention, closed among open.

| Parameter | Default | Who can change it | Effect |
|---|---|---|---|
| Recovery window (`recovery-window-days`) | 7 days, field value; no fallback, prod UNKNOWN | Parameter Store + restart | Deadline; when the reward line disappears |
| Urgent threshold (`urgent-threshold-hours`) | 120 h, as above | Same | Urgent badge, if scheduler runs |
| Overdue threshold (`overdue-threshold-hours`) | 168 h, as above | Same | Overdue badge; tracks the window only by hand |
| TAS scheduler (`AWS_SCHEDULER_ENABLED`) | false (prod yml) | Environment | One-shot per-task timers only (urgent, overdue, photo timeout); cron-driven scans are separate; install has its own gate |
| Closed-pickup retention (`pickup-terminal-retention`) | 30 days, config default | Config/environment | Closed pickups in the group, from last attention |
| Auto-close hours (`ES_NBREC_AUTO_CLOSE_HOURS`) | prod UNKNOWN; 48 shown if missing | Parameter Store | Copy only |
| Inline group size (`max-batch-inline-size`) | 100, code default | Environment | Members carried on the group; the app treats them as complete |
| ₹200 display (`customer-non-recovery-sd-deduction-paise`, Asset Custody OS) | 20000 paise (prod yml) | Config | Deduction line; not the amount charged (stage 6) |
| Reward display | Compensation OS payout amount; ₹50 on any read error | Parameter Store | Reward line |

None is in the System Parameter Registry (ISS-NBREC-172).

## 5. Deliberate or accidental

- **Deliberate:** self as the default (reference data); no customer phone on the task (schema comment on
  customer personal data; restore and ISP Plan Renewal tasks keep it); supersede on a different
  connection (comment: the old task blocked recoveries); no server action at the deadline (comment: the
  window is "informational"); badge timers off in prod config (rollout hold until the NBREC timer target is provisioned; restore and custody callback timers run on separate gates); one never-archived group card (product decision: a standing obligation); feed
  ordered by latest attention (dated comment); no takeover line; no "new" mark on assignment, no push on self-assignment (comments); Hub list trusts the network
  (endpoint comment); timeline actor is the current assignee (comment: avoids a lookup per entry).
- **Accidental:** "assign" line for self-held pickups (a comment reserves assign lines for unheld pickups;
  the test catches every self task); "resend photos" after final rejection (the test ignores resubmit
  eligibility); overdue derived four ways (one fact).
- **Intent unknown:** retention measured from last attention, not close (a comment says it mirrors install and restore); urgent and overdue bump badge and attention; no notice to a removed Technician;
  acknowledge before assign; CSP id from the request path (comments disagree; the cross-CSP risk stands); the detail's locality fallback and text-only map link (ISS-NBREC-217, ISS-NBREC-216).
- **Dormant NBREC-specific detail screen:** deliberate, reversible (commented out with a restore note; no flag).

## 6. Exceptions and failure

*implemented unless marked*
- **No task.** Only a linked, DEPLOYED Netbox gets one (stage 1, ISS-NBREC-08); nobody is told when none is created.
- **Nobody acts.** The pickup stays with the CSP until recovery, rescue, warehouse return or the 30-day loss, which needs a running timer or an outside sweep caller (ISS-NBREC-01); without either it stays open indefinitely, holding one of the CSP's Netbox ordering slots, and **nobody** handles it (core mechanic 4, ISS-NBREC-187).
- **CSP exits.** Pickups stay with the exiting CSP, and exit can raise new ones for it (ISS-NBREC-36); the cancel-on-exit path has no trigger. **Nobody** reassigns. Pieces exist: TAS's NBREC module does not subscribe to the exit-stage event, though its install, ISP Plan Renewal and restore modules do; Demand Allocation OS reroutes the exiting CSP's live allocations to a successor at S3–S5, while custody and pickups stay put; the existing custody transfers between CSPs accept only a deployed Netbox and have no producer. Exit stages and when abort stops: [Stage 1](01-start.md) §2.
- **Abuse.** Any user of the CSP can act on any of its pickups; delegation restricts nothing (ISS-NBREC-63). Any CSP login knowing another CSP's id and a task id can assign, report-unable (charging that CSP ₹200) or confirm recovery (ISS-NBREC-18). Permission checks behind the edge do nothing (ISS-NBREC-19); actions are labelled "ANY" (ISS-NBREC-135).
- **Partial completion.** Acknowledge succeeds, assign fails: under way but self-held. On the current feed the CSP app cannot undo its optimistic change, so the detail keeps naming the teammate until reopened (ISS-NBREC-235). An acknowledgement already made (a teammate started it, a lost response) makes acknowledge, and so assign or start, fail until the pickup is reopened (ISS-NBREC-211).
- **Conflicting updates.** A version check fails the second of two concurrent writes, no retry. One person's read clears the shared "new" mark for all.
- **Delegated to an Admin or the Owner.** The roster offers them; the displayed state ignores who is viewing, so the delegate gets no primary button, only the overflow "resolve", which runs the start flow. A discoverability trap, not a dead end (ISS-NBREC-233).
- **Removed Technician.** Gets no message and may still travel or hold the Netbox (ISS-NBREC-106).
- **Snapshot gaps.** A failed lookup is never retried; the CSP must call. The CSP app's detail shows the place (zone id or "UNKNOWN") as the address and map-searches it; the Technician app shows none (ISS-NBREC-217).
- **Assignment event.** Not in TAS's registered outgoing events, so the delegate's push and masked-calling switch are UNKNOWN.

## 7. Work and cost today

- **CSP:** triage from a card line that can mislead; assignment has no server meaning. Inaction costs no money unless the 30-day loss fires (stage 6), but holds an ordering slot. Lateness has no system consequence on CSP standing: no quality, enforcement, allocation, intervention, visibility or exit service reads pickup state or deadline; pressure is human follow-up only.
- **Wiom Ops team:** no queue for unacknowledged or overdue pickups; seeing pending ones means hand-editing the list URL; no tool reassigns, escalates or takes over.
- **Who owns each truth:** TAS (task state, deadline, assignment, badge, "new" counter); Connection Lifecycle OS (the task's CSP); Asset Custody OS (recovery start, loss clock); customer backend (address text, saved-address id); Compensation OS (payout amount, window); the app-facing edge service (card line, display states, overdue, reward display, place names, roster, closing-row join, CSP-scoped detail read); notification service and CleverTap (push recipients, pages); Wiom Hub (the list); both apps (screen gates, assign sequence, deadline pill). A failed pickup command leaves an edge error log line (path, CSP, task, message; no device or app version) and, in the CSP app, two Crashlytics non-fatals per failed tap, keyed by account and CSP name, with device model, OS and app version (the Technician app logs one). Per-device and per-version failure counts can be read from Crashlytics today.

## 8. Upstream and downstream

- **Fed by** stage 1 (a linked, DEPLOYED Netbox enters awaiting recovery) and the Wiom Ops team's "Blocked pickup" correction (stage 6). The step puts one accountable CSP on a Netbox still at a home.
- **Feeds:** stage 3 (start, contact, scan, report-unable; masked calling follows the assignee); stage 4 (photos, "resend photos" line); stage 5 (rescue and supersede cancel); stage 6 (deadline vs payout window; ₹200 line is display only); stage 8 (30-day loss, the only time-based close).
- **Depends on it:** the Connections view's closing rows (matched by connection id against the CSP's active pickup tasks) and the Netbox tab; the Wiom Hub list.

## 9. Issues here

- **Landmines:** ISS-NBREC-18 cross-CSP actions · ISS-NBREC-19 permission checks do nothing.
- **Rollout gate:** ISS-NBREC-01 timers off in prod · ISS-NBREC-207 enabling badges no open pickup (needs a backfill).
- **Ownership:** ISS-NBREC-35 badge only · ISS-NBREC-36 no cross-CSP move · ISS-NBREC-63 any member acts · ISS-NBREC-135 "ANY" · ISS-NBREC-210 no acknowledgement actor · ISS-NBREC-211 stale acknowledgement · ISS-NBREC-212 doors differ · ISS-NBREC-233 Admin delegate gets no start button · ISS-NBREC-235 failed assign still shows the teammate.
- **Card and detail:** ISS-NBREC-90 "assign" when owned · ISS-NBREC-91 "resend" after final rejection · ISS-NBREC-93 send-back hidden · ISS-NBREC-96 three clocks · ISS-NBREC-100 / 101 overdue four ways · ISS-NBREC-161 no takeover · ISS-NBREC-162 dormant screen · ISS-NBREC-202 fewer states · ISS-NBREC-185 no place · ISS-NBREC-217 zone as address · ISS-NBREC-231 never-installed rows promise a pickup · ISS-NBREC-226 phone-clock pill · ISS-NBREC-227 no assignee on rows.
- **Promises:** ISS-NBREC-187 open pickup holds an ordering slot · ISS-NBREC-89 reward vanishes · ISS-NBREC-160 false auto-close · ISS-NBREC-176 retention from attention.
- **Signals:** ISS-NBREC-98 timeline gaps · ISS-NBREC-220 timeline actor · ISS-NBREC-106 removed Technician untold · ISS-NBREC-109 no reason · ISS-NBREC-151 Manager money pushes · ISS-NBREC-153 unconsumed events, no deadline event · ISS-NBREC-192 push or link opens Home · ISS-NBREC-193 backdated push.
- **Wiom Ops and config:** ISS-NBREC-94 no pending filter · ISS-NBREC-158 dead 7-day window · ISS-NBREC-172 not in SPR · ISS-NBREC-178 dead screen.

## 10. Known vs assumed

- **Implemented** (§2–6 unless marked); not proof of field behaviour. Restoring the dormant detail screen needs an app release and regresses ISS-NBREC-202.
- **Open questions:**
  - Does prod override the scheduler flag, and does an outside caller run the 30-day sweep? Decides whether any badge or loss fires.
  - What are the prod window and thresholds?
  - Is the assignment event delivered (Technician push, masked-calling switch)?
  - Do CleverTap campaigns override the push page or drop backdated events? Is TAS reachable around the edge?
  - On CSP exit, should open pickups move? Successor choice and the exit signal exist; the custody move does not (§6).
