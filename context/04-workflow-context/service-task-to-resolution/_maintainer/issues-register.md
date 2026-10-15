# Service Task to Resolution · Issues register

**Status:** DRAFT · **As of:** 2026-10-14 (revised at the 2026-10-08 snapshot; ids 55 onward are new in this revise). Every known defect, for the implementation stage. Ids are kept for life and never reused. Critical entries are the source of the workflow steps' design hazards (§6 of each step file); elsewhere a main file may cite any entry by id with its severity, "ISS-SERVICE-12 (High)", but never a withdrawn one. Code references for each entry are in `sources.md` under "issues-register.md".

Heading: `### ISS-SERVICE-NN · <title> · <Severity> · <status> · step <NN-slug>`; a withdrawn entry ends `· withdrawn (<who> <date>: <reason>)` in place of the status. Severity: Critical (trust or permission gap, money paid wrongly or twice, corrupted record), High (flow breaks, stalls or misleads), Medium (real defect, narrow reach or a workaround), Low (minor gap). Status: `confirmed` (both sides read in code), `suspected` (one side read, or reasoned; code outside the snapshot may settle it), `needs data` (only a count or frequency settles its reach; never a value an environment sets: `TEMPLATE.md` rule (4)), `withdrawn` (kept for its id only).

## Critical

### ISS-SERVICE-01 · Resolve closes the service task on the CSP's word · Critical · confirmed · step 04-resolve-and-close
- **Symptom:** A CSP or Technician taps Resolve and the service task closes as resolved, whatever the connection check finds.
- **Cause:** Support Resolution OS runs the connection check only for the no-internet and recharge-done-no-internet subtypes, and for every other subtype records "not run" (a "trust-based close" in a code comment). For any verdict, including a fail or no answer, it calls the same finaliser that writes RESOLVED. TAS lets Resolve start from PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN or IN_PROGRESS, so a CSP can accept and resolve in one tap without ever starting work.
- **Effect:** The quality signal carries "within turnaround time" for faults nobody fixed. Quality OS scores resolution timeliness on that flag, and the bonus tier depends on the composite quality verdict. The customer may still have no internet; nothing reopens the task.
- **Risk to a solution:** Must not treat RESOLVED or the quality signal as proof of a fix. A design that pays or rewards on resolution must add a real gate (the connection check result, or a customer confirmation) first.

### ISS-SERVICE-02 · Support Resolution OS checks no caller · Critical · confirmed · step 02-service-task-created
- **Symptom:** Any caller that can reach Support Resolution OS can create service tasks, change their titles, close them, trigger the system check, or drive Netbox swap steps.
- **Cause:** Its web security permits every request. The shared permission check has its Permit.io call removed in code and decodes the bearer token without checking the signature, so any token with a readable payload passes. Intake, title change and Kapture closure routes are listed as public on purpose ("no auth infrastructure" in the producer). The internal timer routes check a token only when one is set; the code default sets none. The same shared check guards TAS's verification callback route, which completes a restore task on a posted pass.
- **Effect:** A forged closure resolves a task and scores the CSP; a forged intake opens work for any connection; a forged timer call escalates or hands off a task.
- **Risk to a solution:** Must not count a named permission on these routes as access control, or add money- or score-moving actions behind them without an identity check. Network and gateway access policy is out of scope (production configuration, owner 2026-10-14).

### ISS-SERVICE-03 · Kapture closure scores the turnaround time on a caller-supplied time · Critical · confirmed · step 04-resolve-and-close
- **Symptom:** When a Kapture closure arrives, the service task is resolved "at" the closing time in the message, not when Support Resolution OS hears it.
- **Cause:** The closure route is public (ISS-SERVICE-02) and passes the caller's closing time straight into the finaliser, which computes "within turnaround time" from it.
- **Effect:** Any caller can mark a late task as on time, or an on-time task as late, and the quality signal carries it.
- **Risk to a solution:** Must not extend the external-time path to any other closure or to money. Take the closing time only from an authenticated source.

### ISS-SERVICE-04 · A late Netbox swap commit re-resolves a closed task and sends the quality signal again · Critical · confirmed · step 06-netbox-swap
- **Symptom:** A service task already CLOSED or UNRESOLVABLE goes back to RESOLVED when a swap commit arrives, and stays there.
- **Cause:** Support Resolution OS's swap-committed handler has no status guard; it calls the finaliser, which rewrites the status, resolution time and turnaround flag and emits the resolved event and the quality signal again. The terminal gate skips the second close because the "signal sent" flag is already set.
- **Effect:** Quality OS receives a second signal for the same task (it upserts one ledger row, so the second overwrites the first); the task record is left RESOLVED for ever, with a new resolution time.
- **Risk to a solution:** Must not rely on the service task's status or resolution time after any swap. Any new consumer of the resolved event must be idempotent per service task.

### ISS-SERVICE-05 · Netbox swap steps check no ownership · Critical · confirmed · step 06-netbox-swap
- **Symptom:** A caller can read, retry, self-attest or start a swap on any service task by its task identifier.
- **Cause:** Support Resolution OS reads the CSP header only for the eligibility check; status, retry and self-confirm resolve the swap from the task identifier alone, and confirm-physical takes the CSP from the service task, not the caller. Asset Custody OS stores the self-attesting caller's CSP but never compares it with the swap's CSP. Confirm-physical needs only the device pair the gate check saved, and the gate check saves it before its own checks, so a direct confirm after a rejected gate check (task closed, not a Netbox fault) still sends the swap request; only Asset Custody OS's Netbox and CSP guards remain. The pair stays on the record after a commit; a second confirm then flips the swap mirror to REQUESTED on a resolved task, and Asset Custody OS refuses it (the old Netbox is no longer deployed there) without sending a failure.
- **Effect:** One CSP can commit a swap on another CSP's task (moving custody of both Netboxes and resolving the task); a swap can reach a closed or unresolvable task and re-resolve it (ISS-SERVICE-04).
- **Risk to a solution:** Must not treat the swap's override actor as the task's CSP, or build on self-attestation as accountability.

### ISS-SERVICE-06 · The swap gate check writes "device replaced" on any service task before checking anything · Critical · confirmed · step 06-netbox-swap
- **Symptom:** A rejected or misdirected gate check leaves the service task marked as resolved by device replacement, with a device pair on it.
- **Cause:** Support Resolution OS saves the diagnosis, the resolution type and both Netbox identifiers first, then runs the actionable-state and fault-type checks. It does this for any task, closed ones included. Only a swap failure clears the fields; an abandon clears the pair but not the resolution type.
- **Effect:** Closed service tasks can carry a false "device replaced" resolution; reports reading that field are wrong.
- **Risk to a solution:** Must not read the resolution type as proof that a swap happened; use the swap record's committed state.

### ISS-SERVICE-07 · Closes with no check are recorded as "system verified" · Critical · confirmed · step 04-resolve-and-close
- **Symptom:** The direct close of the three CSP-category subtypes, the Kapture closure, the swap commit (including the CSP's self-attestation and the automatic override) and the restore-task-completed path all store the verification method "system verified" and the customer outcome "not required".
- **Cause:** The shared verification-method enum has no value for "closed with no check"; the code reuses "system verified" (comments name this as a stop-gap).
- **Effect:** Quality OS and any report cannot tell a passed connection check from the CSP's word or an agent's closure.
- **Risk to a solution:** Must not use the verification method to weight or trust a resolution.

### ISS-SERVICE-08 · TAS checks the CSP but not the named Technician, and the CSP gateway trusts path CSP ids on reads · Critical · confirmed · step 03-csp-works-task
- **Symptom:** Any member of a CSP can accept, assign, recall or resolve any of that CSP's restore tasks, including one named to another Technician. Reads keyed on a CSP id in the path return that CSP's restore tasks to any caller.
- **Cause:** TAS compares the path CSP id (which the CSP gateway fills from the verified token for actions) with the task's CSP, and never compares the acting member with the named Technician; the install module has such a check, restore does not. TAS's own permission check passes any readable token. The CSP gateway lists the restore and service-resolution paths as public; its restore task, queue and timeline reads pass the path CSP id or no token check at all.
- **Effect:** A Technician can resolve work named to someone else and become its recorded resolver (the quality credit is the CSP's); customer names, addresses and phone numbers of other CSPs' restore tasks are readable through the timeline and restore task reads.
- **Risk to a solution:** Must not rely on naming a Technician to limit who acts, or on the path CSP id for reads.

### ISS-SERVICE-09 · Legacy-side routes on the customer path take no identity · Critical · confirmed · step 01-problem-raised
- **Symptom:** The legacy tickets service's resolve route, the Kapture webhook and status route, the open-record fetch and the IVR PIN trigger accept any caller. The booking service's reopen route reopens any legacy record identifier for any account. The customer app's direct reopen and close calls need only a signed-in caller: the legacy tickets service never compares the record's customer with the caller, and the close accepts a record in any status but CLOSED. The IVR service has no authentication on any route, including IVR PIN allocation and resolution, and the internet-down conversion route, which re-sends any logged call's half-record to the newer record service as an open internet-supply-down record.
- **Cause:** No authentication attribute on those controller actions; the booking reopen never compares the legacy record with the account; the legacy reopen and close check that a token exists, not whose record it is (the close only skips a log line for another account's record); the IVR service has no security layer, only an open cross-origin filter.
- **Effect:** A caller can resolve or reopen a customer's legacy record (a reopen opens a new service task for the CSP), read customers' open records, connect calls through IVR PINs, or, given a call id, turn a helpline call's half-record into an open record (what the newer record service then does is UNKNOWN).
- **Risk to a solution:** Must not add actions to these routes without an identity check, or treat a legacy status change as the customer's act.

### ISS-SERVICE-10 · The customer's raw phone number reaches the CSP app and the Technician App as a "masked" field · Critical · confirmed · step 03-csp-works-task
- **Symptom:** The drilldown's masked-phone field carries the customer's real number; the app masks it only on screen. When the IVR flag is off or no IVR PIN exists, the call button dials the real number.
- **Cause:** The CSP gateway fills the masked field with the raw mobile number ("app masks on render"); both apps fall back to the direct number. The customer app's open-record card gives the customer the CSP Admin's or owner's real number.
- **Effect:** Masked calling hides no number from a CSP that reads the response; customers and CSPs can contact each other outside the platform.
- **Risk to a solution:** Must not assume masked calling protects either party's number today.

### ISS-SERVICE-42 · A swap failed after the provisional step leaves custody contradicting the network · Critical · confirmed · step 06-netbox-swap
- **Symptom:** After a deactivation start fails a provisional swap, the new Netbox serves the customer's home while custody shows it CUSTODIED or IDLE in the CSP's stock, and the pickup is raised for the old Netbox, which the CSP already holds.
- **Cause:** At the provisional step the remote router service has already moved the connection to the new Netbox. Asset Custody OS's swap failure only marks the swap FAILED and emits the failure: no remote reversal, no custody move. The same deactivation handler then moves the old Netbox (still DEPLOYED on the connection in custody) to CUSTOMER_RECOVERY_PENDING.
- **Effect:** Both Netboxes' custody records are wrong. The Netbox recovery workflow's pickup, loss charge, Security Deposit deduction and carry fee then act on the wrong Netbox; the Netbox at the home is never asked for.
- **Risk to a solution:** Must not read Netbox custody as truth after any failed swap; a design touching swap failure must reverse the remote mapping or move custody to match.

### ISS-SERVICE-46 · The apps tell the CSP and Technician a failed swap was escalated to Wiom ops; nothing is · Critical · confirmed · step 06-netbox-swap
- **Symptom:** On a failed swap both apps show "Something went wrong / The swap could not be completed. It has been escalated to the Wiom ops team." with only a Close button. The same screen shows when the confirm call itself fails, even after a network timeout where the server went on with the swap.
- **Cause:** The copy is a bundled label in both apps. On the server, Support Resolution OS's swap-failed handler clears the swap fields, logs "flagged for ops" and counts a metric; nothing else consumes the failure, no task, push or hand-off is created, and the restore task stays with the CSP. The drilldown then shows the ordinary Resolve state, with no word of the failure.
- **Effect:** A CSP or Technician who believes the app stops working the case; the customer hears nothing; the case reaches nobody while the deadline runs and the CSP is scored on it.
- **Risk to a solution:** Must not rely on the apps' account of who holds a failed swap; a design that promises an ops hand-off must build it, or change the copy.

### ISS-SERVICE-61 · A customer rating is taken on the caller's word, counted every time it is sent, and credited to whichever CSP now holds the customer · Critical · confirmed · step 07-reopen-and-after
- **Symptom:** Any caller can post a rating for any customer account and any record, as often as it likes; each post adds one more rating to a CSP's customer-rating metric, one of the four metrics in the quality verdict that sets bonus eligibility. The CSP credited is the one on the customer's record at rating time, not the CSP that worked the record.
- **Cause:** The customer backend's rating route reads the sender account, the record and the stars from the request body; the service has no security filter and reads no token (its only filters rewrite paths and set cross-origin headers). It forwards the rating to the CSP gateway after the rating service's answer, whether that answer was a success or a failure, with a fresh event id each time. It takes the CSP from the customer record's current CSP. The CSP gateway turns that into a CSP and the customer's latest connection and drops the record. Quality OS skips only a repeated event id, stores every rating as its own row (several per connection allowed) and averages the latest 500. In the customer app, the rating screen opens for any record id a chat message carries, and nothing limits a record to one rating.
- **Effect:** The customer-rating metric can be moved for any CSP by repeated or forged posts, and a rating of one CSP's work lands on another CSP after a CSP change. A rating whose save failed still counts. Bonus eligibility follows.
- **Risk to a solution:** Must not pay, reward, rank or gate on customer ratings as they flow today, or add another rating source on the same route, without an identity check, one rating per record, and the CSP that worked the record. Network and gateway access policy is out of scope (production configuration, owner 2026-10-14); this entry is about the checks in the code. See also ISS-SERVICE-41 (Low).

### ISS-SERVICE-65 · Wiom Hub's Netbox swap changes the Netbox at a home without telling Asset Custody OS, so a later pickup names the removed Netbox, and carry fee and a cap recall can charge for the one at the home · Critical · confirmed · step 06-netbox-swap
- **Symptom:** A staff member with the change-device permission swaps a customer's Netbox from Wiom Hub's customer detail page. The inventory system then holds the new Netbox as installed on the customer's NAS ID (and the Netbox remote service is asked to change it; its code is outside the snapshot), while Asset Custody OS still holds the old Netbox DEPLOYED on the connection and the new one CUSTODIED or IDLE in the CSP's stock. When custody holds the new Netbox IDLE and it was installed before (back in stock after an earlier install), or CUSTODIED while the custodied carry-fee switch is on (off by `code default`), carry fee keeps running on it, now at the home, as if it sat in the CSP's stock, and at the carry-fee cap Asset Custody OS recalls it to a hand-back the CSP cannot meet without taking it off the home. A new Netbox CUSTODIED (received, never installed) or IDLE and never installed is neither charged nor recalled under the `code default`. A later deactivation start sends the old Netbox, already out of the home, into recovery, and nothing ever asks for the Netbox that is at the home.
- **Cause:** Wiom Hub posts the two typed Netbox identifiers, a reason and the staff email to the inventory system's swap route. The inventory system asks the Netbox remote service to change the Netbox, marks the new Netbox installed on the old one's NAS ID and customer and the old one idle, writes a swap audit row and publishes *device swapped*. The only reader of that event in the snapshot is the legacy installation service, which closes an open older pickup task it holds for the old Netbox. Nothing on the CSP platform subscribes to it (the bridge service binds only the inventory system's dispatch, approval and return messages), and Asset Custody OS's own swap is fed only by Support Resolution OS. The inventory system's swap route is open to any caller in its security setup, takes the staff identity from the request body, ignores the identifier the page puts in the path, and has its old-Netbox and new-Netbox status checks commented out: it checks only that the two Netboxes differ, exist, share a CSP and that the new one is not in transit. No service task, restore task or quality record hears of the swap.
- **Effect:** Netbox custody contradicts the network for both Netboxes, as in ISS-SERVICE-42, with no swap record on the CSP platform. Money then moves wrongly, from the day of the swap:
  - *Carry fee on the Netbox at the home.* Asset Custody OS's daily carry-fee run picks Netboxes by custody state alone: every IDLE Netbox that was ever deployed, and CUSTODIED ones too while the custodied carry-fee switch is on (off by `code default`). It never checks where the Netbox is. A new Netbox that was IDLE before the swap keeps its carry-fee clock from its arrival in stock: past the Carry Fee Idle Days Threshold (7 days, `code default`) it either takes a slot in the CSP's free allowance, which a Netbox really in stock then lacks, and can lose that slot to a newer arrival or at the age limit, or it is charged. Each charged day adds one unit; Compensation OS turns the day's units into a carry-fee debit at the per-day rate (no `code default`) and sends it to Payment Settlement OS for the CSP's wallet. The debit lists the Netboxes charged; nothing on it names the swap. A CUSTODIED new Netbox is charged the same way only while the custodied switch is on.
  - *Cap recall and a loss.* When the units reach the carry-fee cap (25, `code default`), Asset Custody OS moves the Netbox from IDLE (or CUSTODIED) to RETRIEVAL_PENDING as a system return the CSP cannot cancel, and starts its hand-back clock. The CSP can meet it only by taking the Netbox off the customer's home. When the hand-back window passes, Asset Custody OS's hand-back sweep marks it LOST, which Compensation OS prices as Path A on the CSP (netbox-recovery, step 8 and step 6).
  - *Pickup of the wrong Netbox.* On a later deactivation start, Asset Custody OS moves the old Netbox to CUSTOMER_RECOVERY_PENDING, so the Netbox recovery workflow's pickup, loss charge and Security Deposit deduction act on a Netbox the CSP already holds; the Netbox at the home is never asked for. If the cap recall came first, the Netbox at the home is already on hand-back with its own clock.
  - *Which Wiom Hub swaps cost the CSP.* Only those whose new Netbox custody holds IDLE and ever deployed, and, for any period the custodied switch is on, CUSTODIED. A swap using stock that was received and never installed costs the CSP nothing under the `code default`; its harm is the wrong Netbox in custody and the later pickup.
  - A mistyped identifier can mark a Netbox installed at another home as this customer's in the inventory system: the route refuses only a new Netbox in transit, and its checks that the old Netbox is in use and the new one is not are commented out.
  - The old Netbox, now with the CSP, stays DEPLOYED in custody, so it is never charged carry fee and never sent to hand-back.
- **Risk to a solution:** Must not trust Netbox custody to say which Netbox is at a home after any swap, or build a swap fix on the app swap alone: a design must route Wiom Hub's swap through Asset Custody OS or reconcile custody against the inventory system's swap audit. Must not read carry-fee debits, cap recalls or Path A losses as charges for stock the CSP holds: some may be for a Netbox at a home after a Wiom Hub swap. A fix must also say what happens to carry fee already charged, to a recall already started, and to a loss already priced on such a Netbox. netbox-recovery's ISS-NBREC-195 was withdrawn in favour of this entry (orchestrator, 2026-10-15). Critical: it corrupts the custody record, as ISS-SERVICE-42 does, and takes money wrongly from the CSP. (Revise fix pass 2, 2026-10-14, cross-folder lead; carry fee and the cap recall added in fix pass 5, 2026-10-15, round 3 grader lead, both sides read: Asset Custody OS's carry-fee run and Compensation OS's debit; the new Netbox's custody condition made explicit in fix pass 6, 2026-10-15, round 4 grader lead P1-L1, re-read in the carry-fee run's candidate query and eligibility. Code in `sources.md`, "Fix pass 2 of the revise", "Fix pass 5 of the revise" and "Fix pass 6 of the revise".)

### ISS-SERVICE-66 · A service task ended unresolvable by a connection deactivation counts as a long-open breach against the CSP · Critical · confirmed · step 04-resolve-and-close
- **Symptom:** When Connection Lifecycle OS deactivates a connection while a service-issue or installation-defect task on it is open, the task ends UNRESOLVABLE, and 48 hours after its classification it counts as one long-open breach against the CSP that held it. The breach stays in the long-open window whatever the reason for the deactivation and however soon after intake it came: a task deactivated an hour after intake counts the same as one left open for days. Long-open fails at more than 2 breaches (with at least 10 tasks in the window), and one failed metric lowers the verdict below compliant, which sets the cycle's tier band to none, so the CSP gets no bonus that cycle.
- **Cause:** Support Resolution OS sends the unresolvable quality signal with no resolution time, on both of its unresolvable paths (connection deactivated; the unresolved close of a direct-close subtype). Quality OS writes the resolution score row with an empty resolution time and the outcome "unresolvable". The long-open count reads only the resolution time: it counts any scored row with an empty resolution time once 48 hours have passed since classification, on the same terms as a task still open. It never reads the outcome. The resolution-timeliness count leaves the row out unless a TAT breach signal had stamped it first; then it counts as a miss.
- **Reach:** Every service-issue and installation-defect task whose connection is deactivated while it is open, except the television-camera, adapter and recharge-expired subtypes, which Quality OS excludes from scoring by `code default` (shifting tasks send no quality signal; platform-executor tasks are excluded). The unresolved close is limited to the three direct-close subtypes, which Quality OS excludes from scoring by `code default`, so today it adds no breach; a design that extends the unresolved close to any scored subtype (a "customer unreachable" end, say) turns each such end into a long-open breach. A task orphaned by auto-reassignment or held by an exiting CSP (ISS-SERVICE-62 (High), ISS-SERVICE-64 (High)) costs nothing while open, and becomes a breach the day its connection is deactivated.
- **Effect:** CSPs lose bonus for cases they did not control (a customer who stops paying while a service task is open), and the long-open count mixes ended cases with stalled ones. The record Compensation OS reads (the tier band on the closed cycle) is moved by a value Quality OS reads wrongly.
- **Risk to a solution:** Must not add a new unresolvable end (customer unreachable, customer not home, another day) for a scored subtype, or rely on long-open as a measure of stalled work, without changing Quality OS to keep unresolvable rows out of long-open (or stamp them as ended). A design that cancels or ends service tasks on a deactivation must count this penalty. Both sides read (fix pass 3, 2026-10-15, grader lead; code in `sources.md`, "Fix pass 3 of the revise").

## High

### ISS-SERVICE-43 · Resolve has no server-side swap lock · High · confirmed · step 06-netbox-swap
- **Symptom:** A Resolve during a live swap is accepted; the later swap commit then re-resolves the task (ISS-SERVICE-04).
- **Cause:** The only server check of the swap mirror sits on the task-resolution route that nothing calls. The live Resolve path (TAS's system check, then Support Resolution OS's verification route) never reads the swap state. The lock that exists is in the apps: they replace Resolve with "continue swap" while the task is in the in-progress swap list, which drops any swap Asset Custody OS does not return as live.
- **Effect:** After an Asset Custody OS refusal (no swap record) the apps show Resolve again and the server accepts it; any caller that skips the app can resolve mid-swap.
- **Risk to a solution:** Must not rely on the server to keep Resolve and a swap from both resolving the task.

### ISS-SERVICE-11 · The escalation and verification timers may not run · High · step 05-escalation · withdrawn (owner 2026-10-14: what an environment sets is out of scope)
- **Why withdrawn:** its cause lay outside the code: whether the timers' scheduler runs is set by an environment. What the code does is in step 05: every escalation, hand-off, verification and swap-timeout timer rides Support Resolution OS's task scheduler (on by code default), and the TAT breach timer its callback scheduler (off by code default).

### ISS-SERVICE-12 · Auto-reassignment names no new executor and orphans the case · High · confirmed · step 05-escalation
- **Symptom:** After a first-response miss, or at any hand-off below the hand-off limit, the CSP's restore task is cancelled, no other CSP gets one, and the service task goes back to ASSIGNED with no open assignment.
- **Cause:** Support Resolution OS's auto-reassign routine marks the assignment REASSIGNED (from OPEN, or again from REASSIGNED), raises the count and emits the reassignment with a null new executor and no executor type; TAS cancels the CSP's live restore task and creates a replacement only when the executor type is CSP. Tier 0 calls the routine, and so does every hand-off below the limit, so a task whose tier 0 was skipped (the deadline timer fired first and the task was no longer ASSIGNED) loses its card at the tier-1 hand-off instead. The hand-off then sets the service task ASSIGNED under the same executor without creating an assignment. (Fix pass 1, 2026-10-14: the hand-off path added after a checker lead; read in `EscalationServiceImpl.java:98-104, 280-346, 415-450`.)
- **Effect:** Nobody works the case; the CSP's card reads cancelled, and the drilldown shows it as resolved (ISS-SERVICE-18). Only a Kapture closure, a connection deactivation or the customer can end it.
- **Risk to a solution:** Must not treat auto-reassignment as a hand-off to another CSP.

### ISS-SERVICE-13 · A platform executor has no work surface · High · confirmed · step 05-escalation
- **Symptom:** Service tasks classed system anomaly, taken over after the hand-off limit, or reclassified to the platform get an assignment that no app or tool shows.
- **Cause:** The executor identifier is the zone (or a fixed placeholder for system anomalies); TAS refuses to create a restore task when the executor is not a CSP; Wiom Hub has no service-task page.
- **Effect:** The case waits until a Kapture closure, a deactivation or a reopen. Who works platform tasks is UNKNOWN (owner ruling). With the code-default hand-off limit (3) a hand-off never reaches the limit: each tier's hand-off fires once, only tiers 0 and 1 are armed, and the count reaches 3 only on the last hand-off, which sets ASSIGNED. Takeover needs a limit set to 2 or less.
- **Reach (fix pass 1, 2026-10-14):** nothing on the main path reaches the platform executor. No sender in the code read produces the system-anomaly class: the legacy tickets service, the only caller of the intake route, sends the title alone (a problem type only for shifting records); the title map has no outage or telemetry entry, and the seeded partner-category list holds only television or camera, adapter and recharge expired. An unknown title is refused (shadow mode off, `code default`) or becomes "other" (shadow mode on), never system anomaly. Only a new row in the partner-category list (data) or a field intake carrying a problem type (no sender) could reach it. Takeover needs a limit of 2 or less, and the reclassify route has no caller. Every case that reaches nobody on the main path is a CSP-side one (ISS-SERVICE-12 (High), ISS-SERVICE-64 (High), ISS-SERVICE-46 (Critical)).
- **Risk to a solution:** Must not route work to the platform executor expecting someone to act.

### ISS-SERVICE-14 · First response never reaches Support Resolution OS · High · confirmed · step 03-csp-works-task
- **Symptom:** A CSP that accepts within the first-response window is still escalated as a first-response miss.
- **Cause:** TAS publishes the first-response event in memory but its event sender has no listener for it, so it never enters the outbox. Support Resolution OS stamps first response only from that event, and the service task stays ASSIGNED whatever TAS does.
- **Effect:** When timers run, every task not resolved within the first-response window escalates and is auto-reassigned (ISS-SERVICE-12); Quality OS never gets the first-response signal.
- **Risk to a solution:** Must not rely on first-response data in Support Resolution OS or Quality OS.

### ISS-SERVICE-15 · The customer verification path is dead · High · confirmed · step 04-resolve-and-close
- **Symptom:** No service task ever waits for the customer to confirm; a restore task that asks for customer verification sticks in AWAITING_VERIFICATION.
- **Cause:** Nothing in the code read calls Support Resolution OS's task-resolution route (which sets PENDING_VERIFICATION) or its verification-response route. TAS calls two routes that do not exist (customer verification and resolution submission, under Support Resolution OS's service-task path) and swallows the error. Customer denial, its escalation and tier 2 are therefore unreachable. The path behind it is not a working loop: the telemetry step is a stub that always records inconclusive, the customer prompt is a log line, the customer-verification timeout resolves the task as customer unverified, and both timers ride the task scheduler that also runs tier 0.
- **Effect:** The customer is never asked whether the internet works; a restore task sent down the customer path leaves AWAITING_VERIFICATION only on an outside event.
- **Risk to a solution:** A design that adds customer confirmation must build the caller and the route, not assume either exists.

### ISS-SERVICE-16 · Nothing tells the legacy record or the customer when the CSP resolves · High · suspected · step 04-resolve-and-close
- **Symptom:** After the CSP resolves, the legacy service record stays OPEN; the customer gets no "resolved" message and no rating prompt from that event.
- **Cause:** Support Resolution OS calls only Connection Lifecycle OS and Asset Custody OS; nothing in the code read sends a resolution to the legacy tickets service. Its resolve route has no caller in the code read. The "resolved" message and the rating link come from the legacy tickets service's own resolve paths (Kapture). The newer record service, which may carry this, is not in the snapshot.
- **Effect:** The customer side and the CSP side can disagree for good: the CSP's card is complete while the customer's record is open, and the open-record gate keeps showing it.
- **Risk to a solution:** Must not assume the customer hears about a CSP resolution.

### ISS-SERVICE-17 · A Kapture closure reaches Support Resolution OS only through a service not in the snapshot · High · suspected · step 04-resolve-and-close
- **Symptom:** When the Wiom CX team resolves in Kapture, the legacy record turns RESOLVED but the CSP's restore task may stay open.
- **Cause:** The legacy tickets service's Kapture webhook marks the record RESOLVED and does not call Support Resolution OS. The closure and title-change routes in Support Resolution OS name the newer record service as their sender; its code is not in the snapshot. A code comment measures about 5,500 such closures a month that never reached Support Resolution OS before that sync.
- **Effect:** CSPs and Technicians can be sent to faults already closed.
- **Risk to a solution:** Must establish which record service is live before relying on closure sync.

### ISS-SERVICE-18 · The CSP app and the Technician App show a cancelled restore task as resolved · High · confirmed · step 05-escalation
- **Symptom:** After a platform takeover, reassignment, reclassification or unresolvable close, the drilldown banner reads "Issue resolved / Connection is back online". Any unknown state shows "Verification in progress".
- **Cause:** Both apps map CANCELLED to their resolved display state and every unknown value to verification pending. The card line, from the server template, can say "Platform takeover" at the same time.
- **Effect:** CSPs believe the customer is fixed; nobody follows up.
- **Risk to a solution:** Must not rely on the drilldown banner to tell a CSP a case was taken away.

### ISS-SERVICE-19 · One tap accepts and resolves, and the Technician sees success on failure · High · confirmed · step 03-csp-works-task
- **Symptom:** A solo CSP's first action on a new restore task is "Resolved", which accepts and claims resolution together. The Technician App shows its celebration screen even when TAS rejects the resolve.
- **Cause:** The CSP app chains accept and the system-check trigger for a pending task with no team; the Technician App navigates on tap and only logs a failure.
- **Effect:** Resolution without a visit is the easiest path (feeds ISS-SERVICE-01); Technicians think a refused resolve went through.
- **Risk to a solution:** Must account for this when reading resolution times as visit times.

### ISS-SERVICE-20 · Escalation, breach and cancellation are invisible to the CSP · High · confirmed · step 05-escalation
- **Symptom:** The CSP gets no push when a task is escalated, breaches its deadline (beyond a 30-minute warning), is reassigned, taken over or cancelled.
- **Cause:** The CSP notification service subscribes to none of those events; TAS turns a first-response miss and escalations into an unread-count bump only; the CSP gateway sends a null escalation tier, and the app's escalation badge has no caller.
- **Effect:** The ladder changes nothing the CSP can see, so it cannot drive behaviour.
- **Risk to a solution:** Must add the information flow if a design relies on escalation pressure.

### ISS-SERVICE-21 · Every provisional swap commits at the exhaust cap, verified or not · High · confirmed · step 06-netbox-swap
- **Symptom:** A swap commits (and resolves the task) even when the liveness check never confirms the new Netbox.
- **Cause:** Asset Custody OS arms an automatic override at the exhaust cap (a configured value with no code default in Asset Custody OS; Support Resolution OS tells the apps 20 minutes, its code default) that commits without a check, on its callback scheduler; the CSP's self-attestation unlocks after three misses, which a CSP can reach sooner by tapping retry. A failure after the provisional step is ISS-SERVICE-42.
- **Effect:** Custody moves (the old Netbox goes to RETRIEVAL_PENDING, the new one to DEPLOYED) on no evidence; the old Netbox's hand-back clock and loss risk start for the CSP.
- **Risk to a solution:** Must not treat a committed swap as a working connection.

### ISS-SERVICE-22 · Intake routes work on the customer's latest connection in any state · High · confirmed · step 02-service-task-created
- **Symptom:** A customer whose connection is PENDING_DEACTIVATION or DEACTIVATED can still open a service task, and it goes to that connection's CSP.
- **Cause:** Connection Lifecycle OS returns the newest connection whatever its state; Support Resolution OS checks only that a CSP is named. The customer-access state is hard-coded as enabled (ISS-SERVICE-25).
- **Effect:** CSPs get restore tasks for ended connections; a deactivated connection's task later ends UNRESOLVABLE only if the deactivation event comes after it.
- **Risk to a solution:** Must not assume intake filters dead connections.

### ISS-SERVICE-23 · The customer is told of compensation that customer-java never applies · High · confirmed · step 07-reopen-and-after
- **Symptom:** After a service-type record resolves, the customer gets an apology push quoting extra internet hours, but that path gives no entitlement extension.
- **Cause:** customer-java's plan-extension call is commented out; it still sends the "extend plan" template. The legacy tickets service's shared library holds an older extension path (a single record in the plan cycle, and a plan plus the extra hours under 29 days), but it works on an older record model: it runs only from that model's update routine, through a 10-minute in-memory queue, and nothing in the legacy tickets service's own project, nor in any other snapshot repo, calls that routine. The current legacy service record (the one the chat and Kapture write) never enters that model. Bucket values are database data. (Fix pass 1, 2026-10-14: the legacy path corrected after a checker lead; read in `tickets-service-net/i2e1-tickets/i2e1-core/services/CoreTicketService.cs:28-62, 65-128, 130-175, 604, 1035-1066`, and a search of `tickets-service-net/i2e1-tickets/Tickets/` for `CoreTicketService`.)
- **Effect:** No path in the code read adds the promised hours for any customer, single record or repeat: the apology's hours are announced and never applied.
- **Risk to a solution:** Must not count on today's compensation reaching the customer.

### ISS-SERVICE-47 · The swap screens stop checking after the first miss · High · confirmed · step 06-netbox-swap
- **Symptom:** After the first liveness miss both apps show "Swap not verified" for good. A later verification, or the automatic override at the exhaust cap, never reaches the screen; a retry or self-attest on the committed swap is refused, and the app loops between "Done from my side" and "Couldn't swap the device right now".
- **Cause:** The apps' polling loop ends on the first not-confirmed or no-data result and the not-verified screen never polls again. A refused retry silently swaps the button to self-attest; Asset Custody OS accepts self-attest only on a provisional swap with three missed checks. The apps' own self-attest timer counts the exhaust cap Support Resolution OS reports (code default 20 minutes) from the first miss, while Asset Custody OS's override counts its own cap from the provisional step, so with equal caps the apps' timer always ends after the override.
- **Effect:** Technicians are pushed to self-attest swaps that already verified or committed, or give up on a task already resolved; commit reasons stop reflecting what the Technician did.
- **Risk to a solution:** Must not read self-attest or override shares as Technician behaviour without this.

### ISS-SERVICE-48 · The Technician's Resolve shows a money promise no code keeps · High · confirmed · step 04-resolve-and-close
- **Symptom:** On every Resolve tap, whatever the server answers, the Technician App shows a hard-coded screen: "The lottery has been paused for now.", a fixed monthly amount will be credited "on 1st June and 1st July", and "You'll get ₹20 for every task completed within the defined time".
- **Cause:** The screen opens on tap, before the request returns; nothing in the platform code read computes a per-task Technician credit, and the gateway's Technician wallet credit route has no caller. The dates have passed.
- **Effect:** Technicians are told each Resolve earns ₹20, which rewards fast Resolve taps (ISS-SERVICE-01) whether or not anything is paid.
- **Risk to a solution:** Must establish whether any payment exists before designing Technician incentives.

### ISS-SERVICE-49 · The swap success screen says the new Netbox is live and asks for a Resolve already done · High · confirmed · step 06-netbox-swap
- **Symptom:** After any commit the app reaches, the success screen reads "NetBox swapped! The new NetBox is live. Now resolve the service ticket." with a button "Open service ticket", including after a self-attest with no proof.
- **Cause:** Bundled copy; Support Resolution OS resolves the task itself on commit, and the CSP app's button goes to the home feed. In the Technician App, going back lands on a stale drilldown whose Resolve is refused silently, followed by the celebration screen.
- **Effect:** Actors believe an unverified Netbox works and repeat a close that already happened.
- **Risk to a solution:** Note it when reading what Technicians believe after a swap.

### ISS-SERVICE-50 · Every Kapture closure tells the CSP "Customer says internet is working" · High · confirmed · step 04-resolve-and-close
- **Symptom:** When the Wiom CX team closes a record in Kapture, the CSP's card reads "Customer says internet is working" and the timeline says "The customer told Wiom their internet is working again".
- **Cause:** TAS shows this line for any agent closure; the closure carries no reason. A TAS comment records that 2.5% of Kapture closures are a customer saying it works and 59% are "ping is up, customer not called"; the copy was kept on purpose.
- **Effect:** CSPs stop work on faults no customer confirmed fixed. In the Technician App the card prints the raw label key instead.
- **Risk to a solution:** Must not treat this line as customer confirmation.

### ISS-SERVICE-45 · The duplicate check can divert a new record to a queue no CSP sees · High · suspected · step 02-service-task-created
- **Symptom:** A record the Wiom CX team creates in, or moves to, the CSP queue lands in the duplicate queue with a system comment; no service task or restore task is created and the customer is not told.
- **Cause:** The legacy tickets service's duplicate check diverts it when another OPEN record of the customer, of the same type or both internet problems, has a live task in the legacy task service; the intake notice is skipped on that branch.
- **Effect:** A fresh record for a fault the CSP already resolved (legacy record still OPEN) can reach nobody, if that older record still has a live legacy task. Whether it does is UNKNOWN: the legacy task service now creates no tasks (ISS-SERVICE-35).
- **Risk to a solution:** Must not tell the Wiom CX team to raise a fresh record for a recurrence without settling this.

### ISS-SERVICE-62 · A service task never resolved counts in no quality metric unless a breach signal made its row · High · confirmed · step 05-escalation
- **Symptom:** A service task that stays open (orphaned by auto-reassignment, held by an exiting CSP, after a failed swap) costs the CSP nothing in Quality OS: it is in neither the resolution-timeliness count nor the long-open count.
- **Cause:** Every Quality OS query behind those two metrics reads only resolution score rows. A row is created by two events only: the quality signal, which Support Resolution OS sends when the task resolves or turns unresolvable, and the TAT breach signal, whose handler is written to create the row because it is "the only inbound event that fires while a complaint is still open". The breach timer is armed only for seven class and subtype pairs with a CSP executor, on Support Resolution OS's callback scheduler, off by `code default`. The still-open-at-cycle-end correction marks a row only when one exists, and the flag it sets is read by no live metric (the only query that names that measure is the old long-open count, whose caller is commented out, and it does not read the flag either), so it changes no score even with a row. So under the code default, and for every subtype outside the seven pairs whatever the scheduler, an open task has no row while it stays open; long-open counts it only once it resolves late or ends unresolvable (a connection deactivated: ISS-SERVICE-66 (Critical)).
- **Effect:** Quality pressure falls on CSPs that resolve late and on tasks a deactivation ends, never on a case that simply stays open.
- **Risk to a solution:** A design that relies on long-open or resolution timeliness to penalise stalled or orphaned cases must first make sure an open task gets a row (arm the breach signal for it, or add a row-creating event). The scheduler's live setting is out of scope (`TEMPLATE.md` rule (4)); this entry states the code.

### ISS-SERVICE-64 · A service task for an exiting CSP gets no restore task and sits ASSIGNED with nobody · High · confirmed · step 02-service-task-created
- **Symptom:** When the customer's CSP is in exit, Support Resolution OS assigns the service task to that CSP, but no card appears in the CSP app and nobody else is given the case.
- **Cause:** Support Resolution OS sets the task ASSIGNED with an open assignment for the connection's CSP and emits the task-created event. TAS refuses to create the restore task when the CSP is on its exit list (marked by an exit-stage change at stage 1 or later; kept in memory, so lost on restart), and sends nothing back. Support Resolution OS does not read exit state.
- **Effect:** The case waits for the escalation ladder (which cancels nothing and names nobody, ISS-SERVICE-12 (High)), a Kapture closure, a deactivation or a reopen. Nothing tells the customer, the Wiom CX team or the CSP.
- **Risk to a solution:** Must not assume a service task in ASSIGNED has a card in front of a CSP; a design for CSP exit must route the open and new service tasks of an exiting CSP somewhere.

## Medium

### ISS-SERVICE-24 · Swap commit leaves carry-fee state, audit and the removed Netbox's cause unwritten · Medium · confirmed · step 06-netbox-swap
- **Symptom:** The new Netbox keeps its earlier carry-fee state value after it is deployed; neither Netbox gets a custody audit row or custody-changed event. The removed Netbox enters RETRIEVAL_PENDING with no retrieval reason, no initiator and no prior status, so nothing in custody says it left a home in a swap, on which visit, or for which service task.
- **Cause:** The swap commit clears the carry-fee flags by hand and skips the shared carry-fee close and the audit write that the older swap handler runs. It sets only the removed Netbox's status and hand-back start date (and clears its connection and customer); the carry-fee cap recall, by contrast, sets a reason, the initiator and the prior status, writes an audit row and emits the custody-changed event.
- **Effect:** Carry fee never charges a deployed Netbox (accrual reads only IDLE and CUSTODIED custody), but the stale state keeps the Netbox on the CSP's carry-fee summary and, when it next turns IDLE, the open step sees tracking already set and skips a fresh Carry Fee Idle Days Threshold (the days in IDLE before carry fee starts). Audit trails disagree with custody for swapped Netboxes. The Netbox history the CSP gateway serves for the CSP app's Netbox detail is built from the audit log alone, so neither Netbox's history shows the swap; only the swap record, which holds the service task, links the removed Netbox to the visit. With no initiator recorded, the CSP cannot cancel the hand-back (only a CSP-initiated one can be cancelled).
- **Risk to a solution:** Account for it when reading carry fee after a swap. A design that shows a CSP why a Netbox is on hand-back, or which Netboxes a swap moved, must read the swap record (joined to TAS for the member), or add the audit rows and cause the commit skips. (Extended in fix pass 6, 2026-10-15, round 4 grader lead P3-L1: writer and reader read.)

### ISS-SERVICE-25 · Customer access is hard-coded as enabled at intake · Medium · confirmed · step 02-service-task-created
- **Symptom:** A blocked customer's request is never redirected; the supply-blocked reclass to the platform never fires.
- **Cause:** Support Resolution OS sets the access state to enabled in code at intake. The branches behind it are written: blocked → REDIRECTED with no executor; blocked by supply → reclassified to the system-anomaly class with a supply-blocked subtype and the platform as executor, which has no work surface (ISS-SERVICE-13). Customer Access Entitlement OS emits the access-state event through its outbox and Support Resolution OS has a route for it, but the handler only logs it and records the event as processed: it stores no state for a later intake to read.
- **Effect:** Restore tasks reach CSPs for customers whose plan has lapsed (the chat gate catches only expired plans).
- **Risk to a solution:** Must not rely on intake to filter blocked customers. Turning on the written branches as they are would send supply-blocked cases to the platform executor, where nobody works them; a design must store the access state from the event Support Resolution OS already receives and replace the platform executor with a real holder.

### ISS-SERVICE-26 · A title outside the title map reaches no CSP, and nobody is told · Medium · confirmed · step 02-service-task-created
- **Symptom:** A legacy record in the CSP queue whose title is not in Support Resolution OS's title map gets no service task and no restore task. Nobody is told: not the customer, not the Wiom CX team in Kapture, not a CSP.
- **Cause:** Support Resolution OS maps the title before it writes anything. With shadow mode off (its `code default`: the base config binds it with no fallback and the field is a plain boolean), an unknown title throws a "ticket type not registered" refusal (422) and no record is written; the legacy tickets service logs the response code and never retries. With shadow mode on, the title becomes "other", the request class, and the task ends REDIRECTED with no executor; the redirected event has no consumer in config. A blank title goes to "other" in both modes. Cash-collection and pickup records sent to the same route take the same path. Kapture's "Others | Improper installation" is not in the map (a migration comment says it is), so no title reaches the installation-defect class.
- **Effect:** Internet problems with new Kapture wording reach no CSP. Under the code default not even a REDIRECTED record exists to revive by a later title change; a title change to an unknown title is refused the same way.
- **Risk to a solution:** Check the title map, and the registry of partner-category texts, when adding a new intake wording; a design that counts intakes in Support Resolution OS misses every refused one.

### ISS-SERVICE-27 · The Assignment stays OPEN after most closes · Medium · confirmed · step 04-resolve-and-close
- **Symptom:** After a system-check resolve, a Kapture closure or a swap commit, the service task is CLOSED but its assignment still reads OPEN.
- **Cause:** The shared finaliser does not close assignments; the restore-task-completed handler that would has already skipped the terminal task.
- **Effect:** Counts of open assignments overstate live work.
- **Risk to a solution:** Read the service task's status, not the assignment's.

### ISS-SERVICE-28 · Direct resolve can lose the replacement record · Medium · suspected · step 04-resolve-and-close
- **Symptom:** For an adapter close with a replacement recorded, the service task may close without the replacement flag.
- **Cause:** TAS emits "restore task completed" before "resolution submitted" on the same partition; Support Resolution OS closes the task on the first and skips the second as terminal.
- **Effect:** Replacement data is lost; the close is labelled system verified.
- **Risk to a solution:** Do not rely on the replacement fields.

### ISS-SERVICE-29 · Reopens reach Support Resolution OS for every record type and as call centre · Medium · confirmed · step 07-reopen-and-after
- **Symptom:** Any reopened legacy record, of any type and assignee, opens a new service task; chat reopens are recorded as call-centre intake. Kapture reopens have no age window; the customer app's direct reopen sends no source and gets the default source's 48-hour window.
- **Cause:** The legacy tickets service's reopen notifier has no eligibility gate and fixes the channel; the window check runs only for two named sources.
- **Effect:** Old or non-CSP records can come back as restore tasks; channel reports are wrong.
- **Risk to a solution:** Account for it when counting reopens.

### ISS-SERVICE-30 · The open-record gate misses open records · Medium · confirmed · step 01-problem-raised
- **Symptom:** A customer with an open record can create a second one in chat.
- **Cause:** The legacy fetch returns only the newest qualifying record (a newer resolved one hides an older open one), and the gate matches only two subtypes or titles, so open records from IVR or the Wiom CX team with other titles pass. The legacy create route has no one-open-record check.
- **Effect:** Duplicate records; call-centre intake skips Support Resolution OS's de-duplication, so duplicate service tasks follow.
- **Risk to a solution:** Must not assume one open service task per connection.

### ISS-SERVICE-31 · The single-Netbox ping in chat depends on an endpoint not in any snapshot · Medium · suspected · step 01-problem-raised
- **Symptom:** The booking service's ping gate calls a device-data route that no snapshot repo defines; on any error the customer is asked whether the Netbox is on.
- **Cause:** The router outage detection snapshot exposes no such route; the deployed branch may differ.
- **Effect:** If no deployed service serves the route, every chat problem report takes the "Netbox off" path first.
- **Risk to a solution:** Confirm which service serves the route before designing on the ping gate.

### ISS-SERVICE-32 · The CSP app's restore code is half wired · Medium · confirmed · step 03-csp-works-task
- **Symptom:** No start, diagnose or escalate action in the live CSP app; recall lands ACCEPTED while the app shows work in progress; proof steps do nothing.
- **Cause:** The view model holding those actions is never injected; the diagnose sheet's submit is empty; the app's proof-step ids never match its handler; the app's optimistic state after recall differs from TAS's.
- **Effect:** CSPs cannot record a diagnosis or ask for help; the screen state can disagree with TAS until refresh.
- **Risk to a solution:** Must not assume these actions are live.

### ISS-SERVICE-33 · Reclassifying a breached task to the platform leaves its breach on the CSP · Medium · confirmed · step 05-escalation
- **Symptom:** A service task that a CSP moves to the platform after its TAT breach signal has made its resolution score row still counts against that CSP: as a miss in resolution timeliness, and as a long-open breach once 48 hours have passed since classification.
- **Cause:** Support Resolution OS allows reclassification only on an open task (service task ASSIGNED or ESCALATED, its assignment OPEN), so the only row that can exist then is one a breach signal made, with no resolution time. Quality OS's reclassification handler clears that row's turnaround flag and its still-open flag (a flag no live metric reads), but not the resolution time, the breach stamp or the exclusion. The platform's later resolution reaches Quality OS as a platform-executor signal, which it skips, so the row is never completed. A task reclassified before any breach has no row, and none is made later.
- **Effect:** The correction does nothing for the case it exists for. CSP quality scores keep a miss and a breach for work moved off them. Reach is narrow today: nothing in the code read calls the reclassify route.
- **Risk to a solution:** A design that relies on reclassification (or any move to the platform) to take a case out of the CSP's quality metrics must also clear or exclude the row in Quality OS. Both sides read (fix pass 4, 2026-10-15; corrected from "after being resolved": reclassification refuses a resolved task).

### ISS-SERVICE-34 · Deactivation paths that skip PENDING_DEACTIVATION leave a swap running · Medium · confirmed · step 06-netbox-swap
- **Symptom:** A swap in flight is not failed when a connection is deactivated by a warehouse return or a custody reconfirm.
- **Cause:** Asset Custody OS fails swaps only on the deactivation-started event; those paths emit only the deactivated event.
- **Effect:** A swap can commit on a dead connection, and then re-resolve its task (ISS-SERVICE-04).
- **Risk to a solution:** Note it.

### ISS-SERVICE-35 · The legacy partner-task path is a no-op · Medium · confirmed · step 02-service-task-created
- **Symptom:** The legacy tickets service still sends create, reopen, assign and resolve messages to the legacy task service.
- **Cause:** The installation service returns success without creating anything, and its queue handlers are commented out.
- **Effect:** New records get no legacy task, so the duplicate check (ISS-SERVICE-45) matches only older records whose tasks remain; reports on legacy tasks miss new work.
- **Risk to a solution:** Must not revive this path as a second work queue without removing the first.

### ISS-SERVICE-51 · The restore drilldown never refreshes · Medium · confirmed · step 03-csp-works-task
- **Symptom:** After Resolve the CSP's screen stays "System is verifying" until reopened; failed actions leave the optimistic screen ("Executor assigned", "Team member assigned") in place.
- **Cause:** The CSP app fetches the drilldown once on open and after a successful action; the resume refresh skips restore tasks; restore pushes arrive as CleverTap notifications that refresh nothing. The app shows "Executor assigned" before it sends the calls. The Technician App also loads once.
- **Effect:** The screen disagrees with TAS for as long as it stays open.
- **Risk to a solution:** Note it.

### ISS-SERVICE-52 · The Technician's Resolve request may be cancelled by its own navigation · Medium · suspected · step 04-resolve-and-close
- **Symptom:** A Technician's Resolve may never reach TAS.
- **Cause:** The app sends the request from the drilldown's scope and navigates to the celebration screen at once, popping the drilldown, which cancels its scope; timing is UNKNOWN.
- **Effect:** Tasks the Technician believes resolved stay open.
- **Risk to a solution:** Confirm before trusting Technician resolve counts.

### ISS-SERVICE-44 · Quality OS cannot tell a recurrence from a new fault · Medium · confirmed · step 07-reopen-and-after
- **Symptom:** A reopened fault is scored as a fresh task, on its own deadline.
- **Cause:** Quality OS receives the reopen flag, lineage and lineage-root minutes on the quality signal but stores and reads none of them; its reopen column is never set. Scoring reads only each task's turnaround flag, which Support Resolution OS computes against the task's own deadline.
- **Effect:** A CSP that resolves without fixing scores within turnaround time on the first task and gets a fresh deadline on the reopen.
- **Risk to a solution:** A quality rule on recurrences is a new Quality OS build, not a setting.

### ISS-SERVICE-54 · A missed ISP renewal becomes a restore task beside the ISP renewal task · Medium · confirmed · step 02-service-task-created
- **Symptom:** A customer whose connection is PAUSED for a missed ISP renewal reports supply down; the same CSP gets a restore task and already holds an ISP renewal task for one cause.
- **Cause:** Intake reads customer access as enabled (ISS-SERVICE-25) and routes by the newest connection in any state; nothing reads the connection's pause or the supply obligation.
- **Effect:** The CSP is scored on a restore deadline for a fault that only its ISP renewal fixes; the two tasks close separately.
- **Risk to a solution:** Note it when designing intake filters or ISP renewal prompts.

### ISS-SERVICE-55 · A failed Resolve on a Technician's task leaves it taken back, and the CSP is told only "Action failed" · Medium · confirmed · step 04-resolve-and-close
- **Symptom:** A CSP who taps Resolved (from the menu) on a restore task named to a Technician sees "Action failed — try again" when the system-check call fails. The task is no longer the Technician's: it sits ACCEPTED with no Technician, and nothing says so.
- **Cause:** The CSP app sends the take-back first and the system-check trigger second. When the second call fails it shows the generic failure message and reloads the drilldown; it never names the member again. A failed accept-then-resolve on a new task leaves it ACCEPTED the same way. The app's own comments still say a take-back lands in work in progress.
- **Effect:** The Technician loses the task from their feed and gets no push (ISS-SERVICE-53); the CSP believes only the Resolve failed. Two labels share the failure key, so the exact wording depends on which label file loads last.
- **Risk to a solution:** Account for it when reading take-backs as the CSP's choice.

### ISS-SERVICE-57 · The Technician App shows neither the recharge-expired notice nor the kit list · Medium · confirmed · step 03-csp-works-task
- **Symptom:** On a restore task whose subtype is "recharge expired", the CSP app's drilldown says "Customer's recharge has expired — visit anyway"; on an adapter task it lists what to carry (an adapter and a Netbox). The Technician named to the same task sees neither.
- **Cause:** The CSP gateway adds both from a fixed map keyed by the subtype to the task detail it serves. The CSP app reads and shows them; the Technician App's detail model has no such fields and its drilldown renders only the issue label.
- **Effect:** The member who makes the visit is not told to visit despite the lapsed plan, or what to carry, unless the CSP passes it on; the deadline runs for the CSP either way.
- **Risk to a solution:** A design that relies on these lines reaching whoever visits must add them to the Technician App.

### ISS-SERVICE-58 · A swap can stop on a screen with no way forward · Medium · confirmed · step 06-netbox-swap
- **Symptom:** When the phone's scanning module is not ready, the CSP app's swap shows a scanner with no camera and no footer, and nothing to type the new Netbox's ID. In both apps, when the old Netbox's ID is unknown, the swap stops on "Initiating swap" for good. Only the phone's back button leaves either screen.
- **Cause:** The scanner-unavailable signal opens a manual-entry sheet that the CSP app's swap host never mounts (the Technician App mounts it). Both apps' gate check returns silently when the old or new Netbox ID or the reason is missing (the old ID comes from the navigation or the swap context), after the screen has moved to "Initiating swap", which has no close or help.
- **Effect:** The CSP or Technician cannot swap from that phone or that task; nothing says why. The task stays with the CSP.
- **Risk to a solution:** Note it when reading swap start counts against completions.

### ISS-SERVICE-59 · The chat's "still facing the issue" button reopens nothing in code · Medium · suspected · step 07-reopen-and-after
- **Symptom:** A customer who taps the chat button whose action is "still facing issue" on a message about an earlier record posts that reply and gets whatever messages a "reopen initiated" workflow holds. No record is reopened by anything in the code read.
- **Cause:** The customer app's handler only triggers a message-orchestrator workflow by name; no service in the snapshot handles that name, and the legacy tickets service declares the name without using it. The workflow's messages and buttons are data, not code.
- **Effect:** Unless the workflow's data offers a working reopen button, the customer believes the problem was raised again while no service task or restore task exists.
- **Risk to a solution:** Check the workflow's data before relying on this button as a reopen path.

### ISS-SERVICE-63 · The chat offers "same issue?" on a record the legacy tickets service then refuses to reopen · Medium · confirmed · step 07-reopen-and-after
- **Symptom:** A customer whose record was resolved more than 48 hours ago, but touched since (closed by a rating, a comment, any update), is asked "same issue?"; a yes gets the legacy tickets service's "not allowed" message instead of a reopen.
- **Cause:** The booking service's recently-resolved gate measures its 48 hours (`code default`) from the record's last modified time; the legacy tickets service's reopen window for the chat and default sources measures 48 hours from the resolution time.
- **Effect:** The customer is offered a reopen that cannot happen and must raise the problem again.
- **Risk to a solution:** A design that changes the reopen window must change both clocks, which start at different moments.

### ISS-SERVICE-60 · A failed record creation in chat tells the customer nothing · Medium · confirmed · step 01-problem-raised
- **Symptom:** When the legacy tickets service fails to create the record, the customer gets no confirmation and no error in chat.
- **Cause:** The booking service answers with a failure flag; the customer app reads a different field, which defaults to success, so it never triggers its "creation error" workflow. The "record created" message comes only from the legacy tickets service on success. (An expired chat session is the exception: the booking service sends its own "expired" message.)
- **Effect:** The customer waits for a visit no CSP was ever sent.
- **Risk to a solution:** Note it when reading chat drop-offs between the problem choice and a record.

### ISS-SERVICE-68 · A helpline call whose lookups fail is routed as an unregistered caller's and raises no record · Medium · confirmed · step 01-problem-raised
- **Symptom:** A registered customer calls the helpline about no internet. If any lookup in the IVR service's call flow fails (the customer's plan, the CSP's block status, the install date, the Netbox's device status, the caller's latest record), the call goes to the queue configured for an unregistered caller and no half-record is raised for Kapture.
- **Cause:** The IVR service starts each call as unregistered and records the call-flow stage only when the flow returns. Any error inside the flow is caught; the stage stays unregistered, which picks the unregistered queue, and the service skips the half-record for that stage. A Netbox device-status lookup fails when the booking carries no CSP or no Netbox identifier.
- **Effect:** The caller reaches whichever queue the unregistered stage names (queue data, outside the code), with nothing raised on any record, so no CSP is sent unless an agent logs it in Kapture.
- **Risk to a solution:** A design that reads helpline calls or the high-pain count as a measure of demand must allow for calls logged as unregistered by a failed lookup. (Revise fix pass 6, 2026-10-15, found while reading the call flow for round 4 grader lead P2-L1; one service, read whole.)

## Low

### ISS-SERVICE-36 · Reaching the maximum escalation count does nothing · Low · confirmed · step 05-escalation
- **Symptom:** A deadline timer at the maximum count logs and returns; the task keeps its status and no end state is set.
- **Cause:** No branch for the cap.
- **Effect:** No terminal outcome for a task escalated the maximum number of times.
- **Risk to a solution:** Note it.

### ISS-SERVICE-37 · Restore urgency never returns to normal, and the deadline warning can fire on a finished task · Low · confirmed · step 03-csp-works-task
- **Symptom:** A restore task marked URGENT or OVERDUE stays so; a 30-minute deadline warning push can arrive after completion.
- **Cause:** TAS never writes NORMAL after a crossing; the CSP notification service cancels its warning only on denial or recall and does not check the task at firing.
- **Effect:** Misleading marks and pushes.
- **Risk to a solution:** Note it.

### ISS-SERVICE-38 · Intake channel is inferred from the payload shape · Low · confirmed · step 02-service-task-created
- **Symptom:** Records from the customer app arrive as call-centre intake; the customer-app channel value is never written.
- **Cause:** Support Resolution OS sets call centre when only a customer identifier is sent and field when a connection identifier is sent; the legacy tickets service sends only the customer.
- **Effect:** Call-centre intake also skips de-duplication; channel reports are wrong.
- **Risk to a solution:** Note it.

### ISS-SERVICE-39 · Chat session steps are partly unwritten · Low · confirmed · step 01-problem-raised
- **Symptom:** Four troubleshooting steps and KILLED are never written; COMPLETED and the created record are never saved because the session is deleted first; the troubleshooting outcome and the Netbox-on answer are never recorded.
- **Cause:** No callers for those writes; the creation service deletes the session before the callback records completion.
- **Effect:** No record of what the customer tried before a record was created.
- **Risk to a solution:** Note it.

### ISS-SERVICE-40 · The reassignment and reallocation events have no sender · Low · confirmed · step 05-escalation
- **Symptom:** Support Resolution OS's handler that moves a task to a new CSP on reallocation never runs; TAS's restore module ignores reallocation anyway.
- **Cause:** No code in the snapshot emits the reallocation event.
- **Effect:** A CSP reassignment leaves service tasks with the old CSP.
- **Risk to a solution:** Note it when designing on CSP reassignment.

### ISS-SERVICE-41 · A rating is not linked to its service task · Low · confirmed · step 07-reopen-and-after
- **Symptom:** The customer's rating reaches Quality OS without the record or task it rates.
- **Cause:** The CSP gateway's forward carries only the CSP, the connection and the rating; the customer backend sends the record id, and the CSP gateway's request type has no field for it.
- **Effect:** Ratings cannot be joined to a resolution. The trust and attribution gaps on the same path are ISS-SERVICE-61 (Critical).
- **Risk to a solution:** Note it.

### ISS-SERVICE-53 · Smaller false or dead copy in the restore and swap screens · Low · confirmed · step 06-netbox-swap
- **Symptom:** The restore drilldown's contact hint in closure states reads "Installation complete"; "Technician call coming soon" shows when a member has no phone; "Connecting call..." shows before the number is fetched and failures are silent; "The new NetBox isn't online yet, or the old one is still on" (the old one is never checked); a take-back is pushed to the CSP as a delegation-overdue event; the Technician's swap asks to "open the web portal" with no portal; neither app calls the swap abandon route; gate-rejection copy names the wrong Netbox for some reasons.
- **Cause:** Shared or stale labels and unwired code. Also (revise 2026-10-14): in the CSP app's swap, a failed device search shows "No NetBox found", the same as a search with no match; the photo taken on the manual-entry path is never sent anywhere (both apps), and in the Technician App the captured photo is always empty, so the confirm screen shows a placeholder; the scanner's placeholder line comes from the pickup flow's labels.
- **Effect:** Small confusions.
- **Risk to a solution:** Note it.

### ISS-SERVICE-56 · Help in the swap screens does nothing · Low · confirmed · step 06-netbox-swap
- **Symptom:** Every CSP app swap screen that shows "Help" (start, physical setup, verifying, photo guide, success) only logs an analytics event when tapped; it places no call and opens no support. In the Technician App, Help is wired to nothing. The not-verified, error, failed and initiating screens show no Help at all.
- **Cause:** The CSP app's Help handler records a "call initiated" event only; the Technician App passes an empty handler.
- **Effect:** A CSP or Technician stuck on a swap screen has no way to reach anyone from that screen. The CSP app's restore drilldown has one route out: its menu's Help item opens the app's Help page (a call to the Wiom PTL team's trust line, and "Report a problem", a hosted web page outside the code read). The Technician App has no such item on the restore drilldown in the code read. (Fix pass 1, 2026-10-14: "no in-app way to reach anyone" narrowed after a checker lead; `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:766-783`, `wiom-csp-app/feature/support/src/main/java/com/wiom/csp/feature/support/ui/SupportHomeScreen.kt:78-97`.)
- **Risk to a solution:** Must not reuse the swap screens' Help button as an existing support channel.

### ISS-SERVICE-67 · The restore feed card shows its fix-by time only after the drilldown has been opened · Low · confirmed · step 03-csp-works-task
- **Symptom:** The CSP app's restore card line is written to read "Fix the issue • by {time}" and, in the last hour, "Fix the issue soon • {remaining} remaining". On a card the CSP has not yet opened, it reads "Fix the issue" or "Fix the issue soon", with no time.
- **Cause:** The CSP gateway puts a card-level deadline only on Netbox pickup and ISP renewal cards; for a restore card it sends none. The app fills the time from a deadline it holds for the task, which only the task's drilldown supplies (a later feed refresh keeps it). With none, the app cuts the line at the "•".
- **Effect:** A CSP scanning the feed sees which restore tasks are urgent (the line changes in the last hour) but not when each is due, until it opens each one. The drilldown shows the deadline.
- **Risk to a solution:** A design that relies on the feed card to show restore deadlines must add the deadline to the gateway's restore card. (Fix pass 3, 2026-10-15, grader lead; code in `sources.md`, "Fix pass 3 of the revise".)
