# Netbox Recovery · Issues register

**Status:** DRAFT · **As of:** 2026-10-14. Every known defect, for the implementation stage. Ids are kept for life and never reused. Critical entries are the source of the workflow steps' design hazards (§6 of each step file, and core §7); elsewhere a main file may cite any entry by id with its severity, "ISS-NBREC-05 (High)", never a withdrawn one. Fuller pre-v4 wording of most entries sits verbatim in `builder-notes.md` ("Pre-v4 issues.md, verbatim").

Heading: `### ISS-NBREC-NN · <title> · <Severity> · <status> · step <NN-slug>`. Status: `confirmed` (both sides read in code), `suspected` (one side read, or reasoned), `needs data` (only a count or frequency settles its reach), or `withdrawn` (the heading then ends with who withdrew it, when and why). Severity: Critical (trust or permission gap, money paid wrongly or twice, corrupted record), High (flow breaks, stalls or misleads), Medium (real defect, narrow reach or a workaround), Low (minor gap).

## Critical

### ISS-NBREC-11 · Reopening a wrongly-lost Netbox for recovery can charge the CSP twice · Critical · confirmed · step 06-csp-money
- **Symptom:** A Wiom Ops reopen of a lost Netbox keeps the first loss charge; success also pays, failure charges again.
- **Cause:** Asset Custody OS moves the Netbox back to *awaiting recovery* with no reversal request; routes out of it pay, never reverse.
- **Effect:** The CSP can pay twice (ISS-NBREC-16). The reopen arms no timer of its own, but the loss sweep is global (ISS-NBREC-34), so any other Netbox's timer or an outside caller can turn it lost again and add a second Path B charge.
- **Risk to a solution:** Must not build on the reopen. Any path out of *lost* must request its reversal; any path back needs a loss timer.

### ISS-NBREC-13 · Third-party return pays the CSP · Critical · confirmed · step 08-after-recovery
- **Symptom:** A third-party return of a Netbox awaiting recovery pays the holding CSP the recovery payout.
- **Cause:** Asset Custody OS emits *recovery confirmed* on it, even while flagging "not a recovery"; Compensation OS pays. No returner id reaches custody.
- **Effect:** Wiom pays the recovery payout for work not done.
- **Risk to a solution:** Must not treat this payout as proof of a CSP recovery. Gate on return type; a returner id needs inventory system and bridge service changes.

### ISS-NBREC-16 · The wrong-charge refund can pick the wrong record and pay out twice · Critical · confirmed · step 06-csp-money
- **Symptom:** A scan can refund a charge twice, a damage charge, or another CSP's due.
- **Cause:** Payment Settlement OS's scan route refunds the newest due for the Netbox, any CSP, kind or reversal record. The other route filters; a code comment there names this double refund.
- **Effect:** Wiom pays twice; an older charge stays.
- **Risk to a solution:** Must not extend the scan route. Refund lookups must filter CSP and kind, skipping reversal records.

### ISS-NBREC-18 · Any CSP can act on another CSP's pickup · Critical · confirmed · step 03-field-recovery
- **Symptom:** Knowing another CSP's id and a task id, a CSP can run any command on that pickup.
- **Cause:** The CSP gateway prefers the path CSP id to the token. TAS checks only that id and needs no proof.
- **Effect:** A false report unable charges the victim ₹200 (ISS-NBREC-05); false recoveries pay.
- **Risk to a solution:** Must not rely on a path CSP id or a confirmed recovery as proof; take identity from the token.

### ISS-NBREC-19 · Recovery permission checks do not run · Critical · confirmed · step 02-pickup-assignment
- **Symptom:** Named permissions in TAS and Asset Custody OS pass any JSON-payload token.
- **Cause:** The shared check's Permit.io call is removed in code, and it skips the signature. Library version match: UNKNOWN.
- **Effect:** A caller past the CSP gateway can confirm recoveries, report unable, reassign or change custody.
- **Risk to a solution:** Must not count named permissions as access control. The CSP gateway holds the only identity check, weakened by ISS-NBREC-18; check new capabilities there.

### ISS-NBREC-20 · A recovery confirmation trusts the caller's CSP and method · Critical · confirmed · step 03-field-recovery
- **Symptom:** A payout can go to a non-holder, or to an internal-team recovery relabelled as a CSP one.
- **Cause:** Asset Custody OS takes CSP and method from the request body, never checks the holder, and accepts all five methods. Compensation OS pays, skipping its 30-day cut-off (ISS-NBREC-47).
- **Effect:** Wrong, internal and late recoveries get paid.
- **Risk to a solution:** Must not rely on either field as checked; new callers must check the custody holder and limit methods.

### ISS-NBREC-21 · Accepting a self-drop can seize another CSP's Netbox · Critical · confirmed · step 03-field-recovery
- **Symptom:** Any CSP knowing a Netbox id can "accept a self-drop" on another CSP's lost, written-off or recovering Netbox, taking it.
- **Cause:** Asset Custody OS finds the Netbox by id alone, never checking the holder, and marks the return system-started: nobody can cancel. It refuses a deployed Netbox, the named case.
- **Effect:** Nothing reverses the holder's loss charge (`inferred`); nobody is told.
- **Risk to a solution:** Must not treat it as a hand-back, or add callers; check the holder first.

### ISS-NBREC-22 · A call fallback hands any CSP a customer's real number · Critical · confirmed · step 03-field-recovery
- **Symptom:** Any signed-in CSP can get the real number of the customer on any connection.
- **Cause:** The CSP gateway's customer-mobile fallback checks only for a valid token, not that the CSP serves the connection. The CSP app calls it when a masked call fails.
- **Effect:** Numbers reach CSPs that don't serve them.
- **Risk to a solution:** Must not describe pickup contact as masked without this caveat, or add callers; check the CSP serves the connection. See ISS-NBREC-175 (Critical).

### ISS-NBREC-30 · the day-15 lapse check and the day-25 lapse event undo self-drop · Critical · confirmed · step 01-pickup-raised
- **Symptom:** The day-15 lapse check or the day-25 lapse event flips self-drop to pickup, re-adding the charge. **Nothing tells** the customer.
- **Cause:** On nonpayment the customer backend re-raises the pickup with self-drop off. The customer profile service rewrites any unpaid open order; neither checks for a returned Netbox or a payout in flight.
- **Effect:** Wiom refunds short; the order can drift from the payout.
- **Risk to a solution:** Must not let a lapse-timed step overwrite the customer's choice or a sent amount, or read the order's amount as the payout.

### ISS-NBREC-47 · The 30-day payout cut-off is skipped on the main pickup route · Critical · confirmed · step 06-csp-money
- **Symptom:** Compensation OS pays late payouts on TAS's confirm and internal-recovery routes.
- **Cause:** It skips the 30-day check (code default) when the recovery start time is empty; Asset Custody OS clears it on these routes. (a code comment).
- **Effect:** Only the loss sweep (ISS-NBREC-34) limits late payouts; Wiom Ops photo approvals land here (ISS-NBREC-59).
- **Risk to a solution:** Must not rely on the window as a cap. Fixing Asset Custody OS changes what CSPs earn.

### ISS-NBREC-52 · Exiting CSP paid out despite an open Netbox charge · Critical · confirmed · step 08-after-recovery
- **Symptom:** An exiting CSP gets its whole wallet at the execution stage and Security Deposit at the offboarding stage; the open Netbox charge goes uncollected.
- **Cause:** Payment Settlement OS nets no open dues at exit; its collection run skips settling wallets (a code comment). Exit netting:.
- **Effect:** Wiom loses the charge; nothing tells the Wiom Finance team. A Path B loss priced after the offboarding stage has no exit check and finds an emptied deposit and a closed wallet.
- **Risk to a solution:** Must not treat a clean exit as settled debt, or add a Netbox charge assuming exit collects it.

### ISS-NBREC-54 · A CSP mismatch leaves a loss charge in place and the pickup task open · Critical · confirmed · step 05-pickup-called-off
- **Symptom:** A connection returns under another CSP than the Netbox's record; state, charge and task stay.
- **Cause:** Asset Custody OS restores only on a CSP match; no *rescued*, so the task stays. Mostly migration data (`inferred`).
- **Effect:** The CSP keeps a charge for a Netbox in use; **nobody** reconciles.
- **Risk to a solution:** Must not rely on a return to restore, refund or cancel. Regraded from High (2026-10-02): charge kept, records split.

### ISS-NBREC-55 · Internal recovery charges a non-holder carry fee (latent) · Critical · confirmed · step 08-after-recovery
- **Symptom:** An internal-team recovery opens carry fee on a CSP that never held the Netbox.
- **Cause:** Asset Custody OS records "CSP never had custody", but nothing that charges reads it. No readable caller sends this method yet (ISS-NBREC-163); any caller could (ISS-NBREC-20).
- **Effect:** After 7 idle days (code default), the CSP pays for a Netbox it cannot return.
- **Risk to a solution:** Must not build "Wiom collects it" on this route until charging reads the flag.
- Absorbs ISS-NBREC-128.

### ISS-NBREC-59 · Internal Netbox recovery and loss endpoints check no identity · Critical · confirmed · step 04-photo-review
- **Symptom:** Any caller reaching them can approve or reject photos, mark a Netbox lost, or reopen one, naming anyone.
- **Cause:** The CSP gateway serves Wiom Hub's verdict with no user check. Wiom Hub calls Asset Custody OS directly for the Blocked pickup check, confirm and result and for the mark-lost quote and confirm; all five sit on its public, no-auth list, and it takes the actor from the request (an operator id in the body, an email header).
- **Effect:** Payouts, charges and reversals move under any name.
- **Risk to a solution:** Must not trust the recorded actor, or add or expose money-moving actions here without an identity check.

### ISS-NBREC-60 · The custody-scan confirm doesn't check the holder · Critical · confirmed · step 03-field-recovery
- **Symptom:** Asset Custody OS can confirm, and pay the caller for, another CSP's Netbox.
- **Cause:** Resolve checks the holder; confirm checks only a non-secret state token, a live scan session and a note.
- **Effect:** A caller with another CSP's token gets its payout. Reach is narrow (`inferred`): a blocked scan returns no token.
- **Risk to a solution:** Must not treat the token as ownership proof, or move money at confirm without rechecking the holder.

### ISS-NBREC-61 · A past holder's self-revert misses the real charge · Critical · confirmed · step 06-csp-money
- **Symptom:** A past holder can undo a Netbox's loss; the current holder's charge stays and collects.
- **Cause:** The CSP gateway's revert route (offered for every lost Netbox; the current CSP app does not call it) moves the Netbox back from lost with no scan and no permission check. Asset Custody OS never compares caller and recorded CSP: its charge check reads by Netbox alone, and the reversal, under the caller's CSP, does nothing.
- **Effect:** The holder pays for a Netbox back in stock; records disagree.
- **Risk to a solution:** Must not rely on a caller-named CSP as proof of custody. Compare caller and holder; reverse under the holder.

### ISS-NBREC-63 · Any CSP member can act on its pickups · Critical · confirmed · step 02-pickup-assignment
- **Symptom:** Any member can acknowledge, send photos, report unable or confirm on a pickup delegated to someone else.
- **Cause:** TAS checks only the path's CSP. Its one member-aware check, for photo sends, has no caller. Cross-CSP: ISS-NBREC-18.
- **Effect:** Delegation guides but does not limit; any member's report unable cancels the task, maybe with a charge.
- **Risk to a solution:** Must not rely on delegation or the path's CSP to limit who acts; new actions need a token-bound member check.

### ISS-NBREC-69 · Wiom can refund one customer twice · Critical · needs data · step 07-customer-refund
- **Symptom:** A customer can get a second customer security deposit refund.
- **Cause:** The payments service's per-customer duplicate checks: removed in code. Its payout id comes from the order id, so a new order pays again. The route in: a recharge closes even a paid order, which removes the customer profile service's only "already refunded" check, so a later return request opens a new order.
- **Effect:** Up to ₹500 paid twice; nothing alerts.
- **Risk to a solution:** Must not rely on the payments service to stop a second payout; check the customer's earlier payouts first, and stop the close from clearing a paid order.

### ISS-NBREC-72 · One chat entry silently waives the pickup charge · Critical · confirmed · step 07-customer-refund
- **Symptom:** One app link waives the pickup charge; a CSP still collects.
- **Cause:** The customer app's "add UPI ID" deep link (a link opened in the app, handled once the chat screen loads) opens the UPI ID page when the deposit is above ₹0, a pickup record exists and no UPI ID is on file. On this door only, the app sets self-drop from customer status: on while the status reads active or grace period status, nearly always the case, since the grace period status never ends (ISS-RECHARGE-29 (High), recharge-to-isp-renewal); the customer profile service zeroes the charge (`CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt:184-191,237-246`). Link sender: UNKNOWN.
- **Effect:** Wiom refunds a charge for a real visit.
- **Risk to a solution:** Must not derive self-drop from status, or read the order's flag as the customer's choice.

### ISS-NBREC-79 · Dropped return signal lets a returned Netbox turn lost · Critical · confirmed · step 08-after-recovery
- **Symptom:** A Netbox in the warehouse stays open in custody and can turn lost, charging the CSP.
- **Cause:** The inventory system and the bridge service each log and drop failed hand-offs, unretried; nothing compares records.
- **Effect:** The loss sweep (ISS-NBREC-34) turns it lost at the loss deadline and the CSP is charged. **Nothing tells** anyone.
- **Risk to a solution:** Must not treat custody state as warehouse truth, or charge on timeout without checking warehouse returns.

### ISS-NBREC-81 · System pickups recorded as customer requests · Critical · confirmed · step 01-pickup-raised
- **Symptom:** Connection Lifecycle OS stores every customer-backend start, the day-15 lapse check included, as a customer request.
- **Cause:** The customer backend always sends `USER_DEACTIVATION_REQUEST`; Connection Lifecycle OS hard-codes that reason in both handlers anyway.
- **Effect:** Nonpayment reads as a customer leaving: every such start passes the rescue and cancel gates, untimed, and churn data misreads it. A corrupted record the gates trust. This entry is the defect's one home: recharge-to-isp-renewal withdrew its twin, ISS-RECHARGE-39, in its favour (cross-folder fix, 2026-10-15) and cites ISS-NBREC-81.
- **Risk to a solution:** Must not rely on the stored reason or initiator, or widen the gates on it. A fix needs both services, not the customer backend alone.

### ISS-NBREC-136 · Wiom Hub's pickup screen is open to broad staff · Critical · confirmed · step 04-photo-review
- **Symptom:** Staff with only the general CSP-list permission see the pickup menu; any signed-in user can open it by address.
- **Cause:** Wiom Hub hides actions on screen only; the route checks no permission, and the CSP gateway takes no user token.
- **Effect:** Unpermitted staff can read every pickup and call verdicts, unattributed (ISS-NBREC-59 (Critical)).
- **Risk to a solution:** Must not treat Wiom Hub's permission list as access control, or add money-moving actions before a server-side check.

### ISS-NBREC-143 · No deposit config id, no deductions · Critical · needs data · step 07-customer-refund
- **Symptom:** Wiom refunds the whole deposit, with no late fee, pickup charge or step-up.
- **Cause:** The customer profile service reads deductions only when a config id exists; the customer backend can return an amount without one.
- **Effect:** Overpays up to the ₹500 cap (ISS-NBREC-23): money paid wrongly, so it stays Critical.
- **Risk to a solution:** Must not assume every order has a deduction config. A default must cover creation and step-up.

### ISS-NBREC-175 · A "masked" call can expose the real number · Critical · confirmed · step 03-field-recovery
- **Symptom:** A masked call can give a CSP the customer's real number.
- **Cause:** IVR returns it when the caller has no phone-line record, or, for CSPs outside its cohort, when the bridge flag is off (a deploy setting with no code default). The CSP gateway never checks who serves the connection.
- **Effect:** Any CSP app user can get any customer's number.
- **Risk to a solution:** Must not rely on this path for privacy, or add callers. Sibling: ISS-NBREC-22 (Critical).

### ISS-NBREC-188 · Exit writes off a CSP's in-use Netboxes · Critical · confirmed · step 08-after-recovery
- **Symptom:** At the exit's offboarding stage, Asset Custody OS sends every held Netbox, deployed included, to hand-back, then write-off.
- **Cause:** The fan-out skips only states with no legal move; exit completed follows on the same event. Reallocation has no sender.
- **Effect:** A Netbox in service reads written off, or lost against the exited CSP. When its customer leaves, **nobody** raises a pickup.
- **Risk to a solution:** Must not rely on custody state for exited CSPs' Netboxes, or extend the fan-out first.

### ISS-NBREC-191 · A past holder can start or cancel a return · Critical · confirmed · step 08-after-recovery
- **Symptom:** A past holder can start or cancel a return, report damage or declare loss on another CSP's Netbox.
- **Cause:** The CSP gateway's state read passes for a past holder; nothing compares caller with holder.
- **Effect:** The holder's carry fee pauses; a deployed Netbox gets no pickup and can turn lost. **Nothing tells** the holder.
- **Risk to a solution:** Must not reuse the state read as an ownership check, or open these actions without a holder check.

### ISS-NBREC-196 · Mid-swap deactivation names the removed Netbox · Critical · step 01-pickup-raised · withdrawn (author 2026-10-15: same defect as ISS-SERVICE-42 (Critical), which keeps the one home in service-task-to-resolution, where its cause, the swap's failure handling, lives; step 1 §6 cites that id)
- **Withdrawn:** one defect, two registers (cross-folder lead, 2026-10-14 run). Re-read on both sides: the deactivation-start handler fails any live swap on the Netbox it finds by current connection, then moves that Netbox to recovery (`csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:46-79`); the swap failure only marks the swap FAILED, with no remote reversal and no custody move (`.../application/impl/DeviceSwapSagaServiceImpl.java:310-332`). The body below is kept as it stood.
- **Symptom:** The pickup names the old Netbox, which the CSP already holds, while the new one serves the home.
- **Cause:** Asset Custody OS has the remote router service move the connection to the new Netbox, then waits up to a set cap (a deploy setting with no code default) to move custody. A deactivation start fails the swap first: Asset Custody OS only marks it FAILED and emits the failure, with no remote reversal and no custody move. The same handler then sends the old Netbox, still DEPLOYED on the connection in custody, into recovery.
- **Effect:** Both Netboxes' custody records are wrong: the new one reads CUSTODIED or IDLE in the CSP's stock. The pickup, the ₹200 loss charge, the Security Deposit deduction and the carry fee act on the wrong Netbox; **nobody** asks for the one at the home. Scanning the old one pays (`inferred`). Same defect as service-task-to-resolution's ISS-SERVICE-42 (Critical), seen from the swap side.
- **Risk to a solution:** Must not read Netbox custody as truth after a failed swap, or assume the named Netbox is at the home; a fix reverses the remote mapping or moves custody to match.

### ISS-NBREC-245 · Second same-type return of a re-dispatched Netbox dropped · Critical · confirmed · step 08-after-recovery
- **Symptom:** Asset Custody OS ignores a re-dispatched Netbox's second same-type return.
- **Cause:** Return messages carry their type, not a unique id, as reference; Asset Custody OS skips a seen reference and Netbox forever.
- **Effect:** The connection stays open, and the timeout can charge the CSP. **Nothing tells** anyone.
- **Risk to a solution:** Must not extend warehouse returns as a trigger without a unique id per message (sibling of ISS-NBREC-79).

### ISS-NBREC-250 · Refund routes check no caller · Critical · confirmed · step 07-customer-refund
- **Symptom:** Any caller reaching either refund service can start a payout, set a waiting order's UPI ID, or archive any customer. The same routes raise a return for any account, which ends that customer's service and starts a pickup, and cancel any customer's pickup and close their order. Wiom Hub's late-fee waiver and reminder to add a UPI ID reach the customer profile service the same way; only the screen checks permission, and the order records a reason but no actor.
- **Cause:** Neither the customer profile service nor the customer backend checks identity: the profile service takes the account from the body, the customer backend's raise and cancel routes from a query parameter. Network and gateway access policy is out of scope (production configuration, owner 2026-10-14).
- **Effect:** A caller can redirect a refund, end any customer's service or stop any pickup, unrecorded.
- **Risk to a solution:** Must not trust a request's account or UPI ID, or add refund, Unified Payments Interface or close actions without a customer-bound caller check.

### ISS-NBREC-252 · Late-fee step-ups likely never land · Critical · suspected · step 07-customer-refund
- **Symptom:** A lapse order's late fee stays at its creation tier, usually ₹0.
- **Cause:** The customer backend stores each step-up event with a truncated account id, so the firing lookup finds no customer. Event firer: UNKNOWN.
- **Effect:** Wiom refunds more than the tiers set: money paid wrongly, so it stays Critical. ISS-NBREC-140 only bites once this is fixed.
- **Risk to a solution:** Must not price on stepped-up fees until logs show them processed. A fix raises lapse customers' losses.

### ISS-NBREC-254 · The pickup task's CSP and the CSP charged can differ · Critical · confirmed · step 01-pickup-raised
- **Symptom:** One CSP holds the pickup task and earns its payout, while report unable or the timed loss charges another CSP.
- **Cause:** Asset Custody OS opens the task for the connection's CSP, taken from the deactivation signal, and never compares it with the custody holder. Report unable and the timed loss charge the recorded holder; a scan pays the CSP the confirmation names (ISS-NBREC-20). A CSP reassignment cannot cause it: Connection Lifecycle OS changes a connection's CSP only while active or paused, no code sends the reassignment-complete or reallocation event, and Asset Custody OS ignores a connection's CSP change and cannot reassign a Netbox awaiting recovery. A split comes from records that already disagreed, most likely the separate connection and custody migration loads (`inferred`).
- **Effect:** A CSP that never had the task pays ₹200 when the task's CSP gives up; **nobody** is told. Reach: how many connection and custody records disagree (needs data).
- **Risk to a solution:** Must not assume the task's CSP is the CSP charged or paid; compare the holder with the connection's CSP when recovery starts.

### ISS-NBREC-257 · A plan on a second connection closes the old order but not the old legacy record · Critical · needs data · step 05-pickup-called-off
- **Symptom:** A customer with two connections on one account recharges the new one: the deposit order closes, the old Netbox's legacy record and pickup task stay open. A later close as picked on that record marks the account removed, revokes its autopay and archives it 30 minutes later, while the customer is live on the new connection.
- **Cause:** The customer backend closes the customer security deposit order by customer account after every plan activation, but sends the legacy tickets service only the recharged connection's NAS ID, and the legacy tickets service closes pickup records for that NAS ID alone. The release on a close as picked then acts on the whole account.
- **Effect:** A live customer's account is corrupted (removed, de-mandated, archived) and the refund release finds no open order and fails silently. Reach: whether a second connection lands on the same customer account, which code does not settle (needs data).
- **Risk to a solution:** Must not key the order, the legacy record and the release side effects to different things; key all three to the same Netbox and connection.

### ISS-NBREC-27 · A second refund release runs on TAS's completion event, with no check of who or what confirmed · Critical · suspected · step 07-customer-refund
- **Symptom:** The customer backend has two refund-release doors, not one. Besides the legacy close as picked, its picked route takes the exact payload of TAS's customer-addressed recovery event and runs the same release: Netbox freed in the Netbox remote service, autopay revoked, the whole account marked removed, archival scheduled 30 minutes later (code default), then the refund call. TAS emits that event, with the customer id, on every move to Pickup task: COMPLETED: a CSP or Technician scan, a Wiom Ops photo approval, a custody scan and a warehouse return.
- **Cause:** TAS sends each event to every route the routing registry lists for it. Asset Custody OS registers its subscription from its own config at start-up; the customer backend registers nothing in the code read, so whether the registry lists its picked route is registry data, not code (UNKNOWN). The route checks no caller (ISS-NBREC-250), and TAS emits the event as soon as the confirmation commits, with a blank-image proof and before Asset Custody OS accepts or refuses the recovery (ISS-NBREC-18, ISS-NBREC-38, ISS-NBREC-41).
- **Effect:** If the registry routes it: a confirmation on the caller's word, from any CSP that knows the task id, pays the customer's refund and removes and archives the whole account, even when custody refuses the recovery; and where both doors fire for one return, the second release replays the stored payout and pays nothing (ISS-NBREC-25). If it does not: a recovery the CSP platform records never releases the refund, the account stays active, and only a legacy close as picked refunds. Critical because, routed, it pays money and corrupts an account on an unchecked word; suspected because the routing is unread.
- **Risk to a solution:** Must not add a second customer-side trigger beside this one, or rely on it, before the registry's list of routes for the event is read. Must not route the event to this door without a customer-bound caller check, a check that custody accepted the recovery, and side effects scoped to the returned Netbox's connection (ISS-NBREC-257).

### ISS-NBREC-267 · The picked route answers every failure as delivered, so TAS never retries · High · confirmed · step 07-customer-refund
- **Symptom:** A TAS recovery event that reaches the customer backend's picked route but cannot be processed is dropped with no retry and no alert.
- **Cause:** The route answers a missing or unparseable customer id, a customer not found, a missing NAS ID and any other error with a success status and a failure message in the body. TAS's dispatcher retries only on an error status, so it counts the call delivered. TAS fills the customer id best-effort from the pickup task's last connection: it is empty when Connection Lifecycle OS's lookup fails, or when neither lookup returns anything.
- **Effect:** Where the route is wired (ISS-NBREC-27), a recovery with an empty or bad customer id, or a failure part-way through the release, leaves the refund unreleased, untold. A failure after the Netbox is freed or the account removed leaves those done and the refund not called.
- **Risk to a solution:** Must not read "dispatched" as "released". A trigger built on this door needs a failure status the dispatcher sees, and a customer id that cannot be empty.

## High

### ISS-NBREC-01 · Timers may not run in production · High · step 02-pickup-assignment · withdrawn (owner 2026-10-14: which scheduler flags an environment sets is out of scope)
- Withdrawn under `TEMPLATE.md` rule (4). Its cause was only which scheduler flags production sets. What the code does stays in the folder: TAS arms its timers only while its scheduler flag is on (off by code default); Asset Custody OS's loss timer and Payment Settlement OS's collection run sit behind the same kind of flag (on by code default). Code defects around them stay open: ISS-NBREC-34, ISS-NBREC-207, ISS-NBREC-247.

### ISS-NBREC-02 · An approved photo can strand the task forever · High · confirmed · step 04-photo-review
- **Symptom:** **The CSP sees** the Netbox verified, but the task never completes or offers an action.
- **Cause:** Verifier approval is advisory (per a comment); nothing acts on it. Wiom Ops can override only a pending check. Only a custody scan or warehouse return closes it.
- **Effect:** If the loss sweep runs, it can still charge ₹200.
- **Risk to a solution:** Do not treat approval as completion. A fix must also reach Asset Custody OS and every path assuming it.

### ISS-NBREC-03 · Final photo rejection strands the CSP; the hand-over reaches nobody · High · confirmed · step 04-photo-review
- **Symptom:** After the final rejection, **the CSP sees** "Wiom is looking into it" and no proving action.
- **Cause:** The CSP app's spent-attempts guard also blocks the scan. TAS emits *verification rejected*; nothing subscribes. hand-over; no receiver exists.
- **Effect:** Left: report unable (₹200, ISS-NBREC-05), custody scan, or a timed charge. **Nobody** handles it.
- **Risk to a solution:** Must not leave only charging paths. A receiver must read the reason code. Absorbs ISS-NBREC-249.

### ISS-NBREC-05 · "Wiom will handle it" on an unable-to-recover report is an immediate loss and ₹200 due · High · confirmed · step 06-csp-money
- **Symptom:** **The CSP sees** "Wiom will take over"; instead the Netbox is lost at once, ₹200 due.
- **Cause:** On TAS's report-unable cancel, Asset Custody OS moves the Netbox straight to *lost*, whatever the reason, skipping the window. Nobody follows up.
- **Effect:** CSPs pay for what they can't control; with ISS-NBREC-18, for another CSP's act.
- **Risk to a solution:** Report unable is no hand-off; making one needs a new charge path, state and owner.

### ISS-NBREC-06 · A bind to a live connection cancels the pickup but leaves the loss clock running · High · confirmed · step 05-pickup-called-off
- **Symptom:** A bound Netbox can still be charged as unrecovered.
- **Cause:** On a bind, TAS cancels the pickup but Asset Custody OS keeps the Netbox *awaiting recovery* until install completes. The loss sweep ignores binding.
- **Effect:** A stalled install can cost the CSP ₹200 when the loss sweep runs (ISS-NBREC-34).
- **Risk to a solution:** A cancelled pickup is not proof of leaving *awaiting recovery*. Pause the sweep for bound Netboxes.

### ISS-NBREC-07 · Recovered connection stays open; a recharge can revive it · High · confirmed · step 08-after-recovery
- **Symptom:** A recovered connection stays pending deactivation until a warehouse return; a recharge can revive it with no Netbox.
- **Cause:** Connection Lifecycle OS removed its timer finaliser; the replacement event has no sender.
- **Effect:** A later return of the old Netbox closes whatever the connection became. A recharge after the CSP holds the Netbox (in CSP stock or awaiting hand-back) passes the rescue gate: the connection goes live with no Netbox, Asset Custody OS restores nothing, the payout stands and the customer side has already closed the order and the legacy record. The same holds after a custody scan of a lost or written-off Netbox: the scan's event carries no connection, so Connection Lifecycle OS leaves the connection pending deactivation and rescuable.
- **Risk to a solution:** Must not assume a recovered connection is closed; a finaliser must also block recharge and return paths.

### ISS-NBREC-08 · Customer requests that never become CSP tasks · High · confirmed · step 01-pickup-raised
- **Symptom:** A customer asks for a pickup; no CSP sees a task.
- **Cause:** Asset Custody OS starts one only for a deployed Netbox. An unlinked one gets 202 Accepted, so the sender never retries; for a non-deployed one it logs "queued for reconciliation", with no such queue.
- **Effect:** No clock, payout or charge; the Netbox stays out.
- **Risk to a solution:** Never-installed connections rightly get no task (ISS-NBREC-231). Split no-task counts by previous state and reason before sizing this.

### ISS-NBREC-09 · Accepting a self-drop pays the CSP nothing and leaves the pickup task open until a warehouse return · High · confirmed · step 06-csp-money
- **Symptom:** Accepting a customer's self-drop pays nothing; task and any loss charge stay.
- **Cause:** Asset Custody OS moves the Netbox to *retrieval pending* without *recovery confirmed*; the warehouse return pays only from *awaiting recovery*.
- **Effect:** A real recovery earns ₹0; the charge survives (ISS-NBREC-12).
- **Risk to a solution:** Accept-return is not a recovery confirmation; routing self-drops through it must pay, close the task and reverse charges.

### ISS-NBREC-10 · Compensation OS prices a CSP-declared loss as if the Netbox were never recovering · High · confirmed · step 06-csp-money
- **Symptom:** A CSP can owe the age-band price, not ₹200, for a Netbox still *awaiting recovery*.
- **Cause:** Compensation OS prices by reason alone; a CSP's declaration is a custody loss, charged to the declarer, even a past holder (ISS-NBREC-191). Wiom Ops mark-lost does the same where its deploy setting's states include awaiting recovery (no code default).
- **Effect:** The real holder escapes the charge.
- **Risk to a solution:** Price on whether the Netbox was *awaiting recovery*; check the declarer against custody.

### ISS-NBREC-12 · Warehouse return never reverses a loss charge · High · confirmed · step 08-after-recovery
- **Symptom:** A CSP charged for a lost Netbox keeps the charge after the warehouse gets it.
- **Cause:** Asset Custody OS applies a no-reversal rule to every warehouse return (a code comment); a CSP scan does reverse (ISS-NBREC-60).
- **Effect:** Scanning before hand-in refunds; direct hand-in does not.
- **Risk to a solution:** Mirror the scan's reversal in the return path; don't refuse returns.

### ISS-NBREC-23 · ₹500 payout cap blocks larger refunds · High · confirmed · step 07-customer-refund
- **Symptom:** A refund above ₹500, or of ₹0 or less, never pays, retries included.
- **Cause:** The payments service rejects those amounts (₹500, **code default**, a constant), with no split path. Cap (a code comment); its refund effect.
- **Effect:** Lost unless paid by hand; nothing records the refusal.
- **Risk to a solution:** Fee or deposit changes must keep refunds under the cap, or add a split.

### ISS-NBREC-24 · Failed refund leaves no record; new UPI ID dropped · High · confirmed · step 07-customer-refund
- **Symptom:** A refused or failed payout request leaves no failure on the order: it stays CREATED, or ROUTER_PICKED_BUT_NO_UPI, and on the path that adds a UPI ID the new UPI ID is lost too.
- **Cause:** The release is one transaction. On any error from the payout request (the payments service refuses a refund above ₹500 or of ₹0 or less, or cannot be reached) the customer profile service writes FAILED, then throws, rolling back the FAILED write, the PROCESSING write and a UPI ID added in the same call (`customer-profile-service/src/main/java/com/wiom/plan_recommondation_service/service/impl/SecurityDepositServiceImpl.java:333-433,465-513`; `payments-service/src/main/java/com/wiom/payments/application/usecase/PayoutValidationService.java:62-79`). FAILED is reached only by a later payout result. The customer backend only logs.
- **Effect:** Nobody sees or retries it; the refund message already went out.
- **Risk to a solution:** Record failures outside the rolled-back transaction. A retry needs a new payout reference (ISS-NBREC-25).

### ISS-NBREC-25 · Re-running a refund strands the order · High · confirmed · step 07-customer-refund
- **Symptom:** Re-running the refund on a paid or failed order leaves it processing.
- **Cause:** The customer profile service checks no status; the payments service replays that order's payout, so no new result comes. A repeat close as picked can trigger it (`inferred`).
- **Effect:** Paid reads processing; failed never pays. Nothing pays twice.
- **Risk to a solution:** Must not read processing as a live payout. A retry needs a status check and fresh payout reference.

### ISS-NBREC-26 · A later recharge can cancel a refund that was already owed · High · confirmed · step 05-pickup-called-off
- **Symptom:** A customer whose Netbox was collected loses the refund by recharging before giving a UPI ID. **Nothing tells** anyone.
- **Cause:** On recharge, the customer profile service closes any open customer security deposit order, waiting for a UPI ID included. The customer backend swallows errors.
- **Effect:** A refund already owed is lost; no path reopens it. See ISS-NBREC-180.
- **Risk to a solution:** Must not read a closed order as "not owed". Protect orders past Netbox collection.

### ISS-NBREC-28 · Failed lookup at pickup-closing skips the refund · High · confirmed · step 07-customer-refund
- **Symptom:** A customer whose legacy record closed as picked can stay unrefunded, active and unarchived.
- **Cause:** On a picked close, the customer backend runs a lookup, Netbox release, autopay revoke, removal and archival before the refund call. Any earlier error ends it; the queue handler drops the message.
- **Effect:** Picked on record; the order never moves.
- **Risk to a solution:** Must not gate the refund on these earlier calls, or read a picked close as a started refund.

### ISS-NBREC-29 · Bulk closes mark pickups "picked" with no refund · High · confirmed · step 08-after-recovery
- **Symptom:** Two bulk closes mark legacy records picked (`ROUTER_PICKED`) with no collection, refund or removal.
- **Cause:** The legacy queue close-all (sender UNKNOWN) never tells the customer backend; the admin bulk close passes "do not notify" and stamps "Bulk_Cleanup_Script".
- **Effect:** The customer stays active and unrefunded.
- **Risk to a solution:** Must not treat a picked close as a recovery or a refund.
- Absorbs ISS-NBREC-215.

### ISS-NBREC-31 · No name on file: pickup but no refund order · High · confirmed · step 01-pickup-raised
- **Symptom:** The app blocks the return, showing "invalid Unified Payments Interface"; on the day-15 lapse check or the day-25 lapse event the pickup goes ahead with no customer security deposit order.
- **Cause:** The customer profile service rejects a blank name; the lapse path logs it and carries on.
- **Effect:** Lapse path: nobody refunds the deposit. App: the customer is stuck.
- **Risk to a solution:** Must not read a missing order, or "invalid Unified Payments Interface", as proof of a bad UPI ID.

### ISS-NBREC-32 · Pickup sent before the refund order exists · High · confirmed · step 01-pickup-raised
- **Symptom:** Pickup and deactivation go out; then the customer security deposit order fails, leaving no refund trail.
- **Cause:** With no open order, the customer profile service raises the pickup first, then fetches deposit and CSP details. A failed fetch rolls back only the order.
- **Effect:** Nobody refunds; each app retry raises the pickup again.
- **Risk to a solution:** Must not assume a pickup or deactivation means an order exists.

### ISS-NBREC-33 · Hub-approved customer exit archives a Netbox holder · High · confirmed · step 08-after-recovery
- **Symptom:** A Wiom Hub exit approval archives the customer and frees the Netbox in the Netbox remote service; no pickup follows.
- **Cause:** Approval calls archival directly, skipping the removed check; its CSP gateway cancellation hits no route.
- **Effect:** No refund; the CSP platform still shows the Netbox deployed.
- **Risk to a solution:** Must not treat exit approval or the legacy free flag as a recovery.

### ISS-NBREC-36 · No path moves a pickup to another CSP · High · confirmed · step 02-pickup-assignment
- **Symptom:** A pickup stays with a CSP that exited or stopped acting.
- **Cause:** TAS moves tasks only within one CSP; its exit cancel waits on a custody reason no code sets, and the pickup module ignores the exit-stage event.
- **Effect:** The Netbox stays out longer; **nobody** moves the work.
- **Risk to a solution:** A move needs a new custody move for an awaiting-recovery Netbox plus a TAS reassignment of task, connection and holder; TAS's other modules' exit signal is a precedent.

### ISS-NBREC-37 · Exit retrieval skips Netboxes mid-recovery · High · confirmed · step 01-pickup-raised
- **Symptom:** A Netbox awaiting recovery stays with an exiting CSP.
- **Cause:** At the exit's offboarding stage, Asset Custody OS cannot move awaiting recovery to awaiting hand-back, so it skips it. A half-built path for exactly these Netboxes exists and none of it runs: (1) Asset Custody OS's single-Netbox exit retrieval, which would cancel the loss timer of a Netbox awaiting recovery, has no sender in any readable service, and its state rules have no move from awaiting recovery to awaiting hand-back, so it would throw on such a Netbox; (2) TAS cancels an open pickup task with reason exit escalation when a custody change to awaiting hand-back carries the retrieval reason exit during recovery, but Asset Custody OS's custody change event has no retrieval-reason field and no Asset Custody OS code writes that reason (both exit moves name their trigger, exit stage changed or exit-triggered retrieval, as the transition trigger). Read both sides 2026-10-15 (round 2 grade lead P3-L3).
- **Effect:** The loss clock runs on; the Netbox can go lost after exit, priced as Path B on the exited CSP; the pickup task stays open with the exiting CSP.
- **Risk to a solution:** Must not assume an exit retrieves every Netbox a CSP holds. A transfer at exit is partly built: the custody move, the timer cancel and TAS's exit cancel exist and need a state edge, a sender and a reason the event can carry, not a new design.

### ISS-NBREC-38 · TAS marks a pickup complete before custody agrees · High · confirmed · step 04-photo-review
- **Symptom:** A task reads completed in TAS while Asset Custody OS holds the Netbox unrecovered, unpaid.
- **Cause:** Scans and Wiom Ops approvals both call TAS's recovery-confirmed command as a CSP pickup, which commits at once. Asset Custody OS refuses unless the Netbox awaits recovery; nothing reconciles.
- **Effect:** TAS counts overstate recoveries.
- **Risk to a solution:** Must not treat a completed, verified task as proof custody recorded the recovery.

### ISS-NBREC-41 · The scan "proof" is a blank image · High · confirmed · step 03-field-recovery
- **Symptom:** In either app, a main-path scan match stores a blank image as payout proof.
- **Cause:** Both apps send a blank image, which Asset Custody OS drops (ISS-NBREC-174). Only the CSP app logs a real frame, in TAS's scan-attempt log; only the older flow sends one as proof (ISS-NBREC-44).
- **Effect:** Nothing ties a payout to a physical Netbox; photo review is the only image evidence in the workflow. Kept High (2026-10-06): it removes evidence but moves no money by itself; the gaps that let a wrong confirmation pay are ISS-NBREC-18, -19 and -20.
- **Risk to a solution:** Must not treat stored proof as evidence; keeping the frame fixes only the CSP app (ISS-NBREC-209).

### ISS-NBREC-44 · The older pickup flow is still live through two doors · High · confirmed · step 04-photo-review
- **Symptom:** The older flow still runs from (a) the closing connection row and (b) the Netbox detail, unannounced.
- **Cause:** (a) acknowledges silently and confirms with the real frame, skipping the attempts guard. (b) sends nothing until closed, then runs the walk-in return (ISS-NBREC-09).
- **Effect:** Outcomes and proof differ by door; (b) pays nothing for a Netbox in hand.
- **Risk to a solution:** A change on one door misses the other. Its 4-digit code is unchecked. Absorbs ISS-NBREC-212.

### ISS-NBREC-64 · A late payout result reopens a closed order · High · confirmed · step 07-customer-refund
- **Symptom:** An order a recharge closed can turn paid or failed later, resending "refund completed".
- **Cause:** The customer profile service overwrites status with each payout result, unread. The customer backend closes open orders on every recharge, mid-payout too.
- **Effect:** It blocks new orders; beside a newer open one, every lookup fails (ISS-NBREC-68).
- **Risk to a solution:** Must not treat closed or paid as final; a new closer must allow for a payout in flight.

### ISS-NBREC-65 · Failure events go out from unchanged payout records · High · confirmed · step 07-customer-refund
- **Symptom:** An order announced as paid can flip to failed, silently.
- **Cause:** The payments service publishes failure on a failed or reversed payout, even when it refused to change its record (code comments). The customer profile service overwrites the order (ISS-NBREC-64).
- **Effect:** The order disagrees with the payout record; a swallowed error leaves orders processing for good.
- **Risk to a solution:** The payments service's payout record owns payout truth. A sweep must cover orders stuck processing.

### ISS-NBREC-66 · A failed refund is silent and never retried · High · confirmed · step 07-customer-refund
- **Symptom:** A customer told the refund started can have it fail and hear nothing.
- **Cause:** The customer profile service messages on request, not payment, and sends nothing on failure. No job revisits failed orders.
- **Effect:** Unpaid until the customer raises it; the chat banner falls back to "net active". Nothing alerts anyone.
- **Risk to a solution:** Must not assume outcomes reach the customer. A retry under a new order needs a double-pay guard (ISS-NBREC-69).

### ISS-NBREC-67 · Pickup creation reports success when it failed · High · confirmed · step 01-pickup-raised
- **Symptom:** The customer sees an order; no CSP task follows.
- **Cause:** The customer profile service logs pickup errors and creates the order anyway. The customer backend reports its failures with a success code and swallows deactivation errors.
- **Effect:** The order sits *created* with no legacy record, deactivation or task. Nobody collects or refunds.
- **Risk to a solution:** Must not read an order as proof of a task, record or deactivation. Read the reply body's status, not its code.

### ISS-NBREC-68 · Two open orders for one customer · High · confirmed · step 07-customer-refund
- **Symptom:** With two open orders, every order action for the customer fails, payout included.
- **Cause:** The customer profile service checks, then inserts, with no lock or unique rule. Concurrent creates (app and lapse, or two taps) both land.
- **Effect:** The refund sticks until a manual data fix; no alert. No double pay.
- **Risk to a solution:** Must not assume one open order per customer, or add a concurrent creator, before a database rule.

### ISS-NBREC-70 · Late fee quoted and charged disagree · High · confirmed · step 01-pickup-raised
- **Symptom:** Day-16 and day-19 lapse messages quote one late fee; a lower one comes off the refund.
- **Cause:** The customer profile service counts tiers from order creation; the messages count from expiry. Each basis is (a code comment); the mismatch is. App orders never step up (ISS-NBREC-252 (Critical)).
- **Effect:** Disputes (`inferred`).
- **Risk to a solution:** Must not use the message's day count for the charge; read the order, and change both bases together.

### ISS-NBREC-71 · Two "migrated" rules create ₹0 orders · High · needs data · step 07-customer-refund
- **Symptom:** A plan-migrated customer can get a ₹0 order and nothing back.
- **Cause:** The customer backend opens a lapse order on the migration flag, but its deposit lookup counts migration only with empty deposit fields and a PayG plan, else 0. The payments service refuses ₹0.
- **Effect:** An unpayable refund, even when a migration deposit is owed.
- **Risk to a solution:** Change both rules together; treat a 0 deposit as a possible failure.

### ISS-NBREC-73 · A plan-inactive cancel says cancelled and cancels nothing · High · confirmed · step 05-pickup-called-off
- **Symptom:** A customer whose plan ended cancels and is told "cancelled"; pickup task, deactivation, order and legacy record stay open.
- **Cause:** On an inactive plan, the customer backend skips every unwind (a code comment), though the day-15 lapse check and the day-25 lapse event open those records. A lookup error reads "inactive".
- **Effect:** A CSP still comes. The reply reads cancelled and the app clears its copy of the order status. Every lapse pickup has an ended plan (the day-15 lapse check fires after expiry), so a cancel never stops one. Nobody follows up.
- **Risk to a solution:** "Cancelled" is not proof of an unwind. Unwind each record or refuse the cancel.

### ISS-NBREC-74 · Every cancel failure is shown to the customer as success · High · confirmed · step 05-pickup-called-off
- **Symptom:** A failed cancel shows as success, and the cancel option disappears.
- **Cause:** The customer backend returns a success code for every outcome, failure only in the body; the app reads only the code. App and backend judge eligibility from different records.
- **Effect:** Pickup task, deactivation and order stay live; a CSP may still come. Nobody is told.
- **Risk to a solution:** Read the reply body. Change the reply and the app's reading together.

### ISS-NBREC-75 · Legacy pickup record and recovery chain never reconcile · High · confirmed · step 08-after-recovery
- **Symptom:** The customer's and the CSP's views of one return can disagree.
- **Cause:** One request writes an unlinked legacy record and the deactivation behind the TAS pickup task. An active-plan cancel closes both; a recharge, only the legacy record.
- **Effect:** A customer can cancel a finished pickup, or the CSP keeps a dead task.
- **Risk to a solution:** Must not treat them as one pickup; a new pickup action must name every record it closes.

### ISS-NBREC-80 · Self-drop invisible to the CSP platform · High · confirmed · step 01-pickup-raised
- **Symptom:** A self-drop customer still gets a CSP task; **nothing tells** the CSP.
- **Cause:** Self-drop lives only on the customer security deposit order. No CSP service or app carries it; the order's drop-off point is the CSP's own address.
- **Effect:** The CSP may travel needlessly; where a self-drop lands is UNKNOWN.
- **Risk to a solution:** CSP-side self-drop needs a new field through Connection Lifecycle OS, Asset Custody OS and TAS. Must not use the stored CSP address as a drop-off point.

### ISS-NBREC-83 · the day-15 lapse check ignores holds; lookup errors read as unpaid · High · confirmed · step 01-pickup-raised
- **Symptom:** The day-15 lapse check ends service despite a payment hold, or when a payer's lookup fails.
- **Cause:** The day-15 lapse check acts on any status but paid and skips the hold date the day-25 lapse event checks. The lookup returns "removed" when it cannot resolve the NAS ID, account or plan.
- **Effect:** An order opens and its late fee starts; only a rescue undoes it (ISS-NBREC-81 (Critical)).
- **Risk to a solution:** Must not treat "not paid" as nonpayment. The day-15 lapse check should take the day-25 lapse event's hold check or say why not.

### ISS-NBREC-86 · Pickup summary shows an invented late charge · High · confirmed · step 07-customer-refund
- **Symptom:** **The customer sees** a wrong late charge and refund on the chat pickup summary.
- **Cause:** The customer profile service sends deposit minus pickup charge; the customer app reads it as total charges, showing a refund equal to the pickup charge.
- **Effect:** The shown refund is far below what Wiom pays, which can deter the return.
- **Risk to a solution:** Must not read that field as a total; use explicit fields on both screens.

### ISS-NBREC-87 · CSP told a refund is scheduled when it may stall · High · confirmed · step 06-csp-money
- **Symptom:** **The CSP is told** a refund for a found Netbox is scheduled to a named pocket; it may stall in review.
- **Cause:** Asset Custody OS reads "scheduled" from collection status; the CSP notification service names the pocket from the loss reason. Payment Settlement OS sends future-payout and part-collected charges to review.
- **Effect:** Money moves only if the Wiom Finance team acts (ISS-NBREC-243).
- **Risk to a solution:** "Scheduled" is not proof money moves; wait for Payment Settlement OS's outcome.

### ISS-NBREC-88 · Unpaid customer shown "refund completed" · High · confirmed · step 07-customer-refund
- **Symptom:** **The customer app shows** refund complete for an unrefunded customer, blocks chat recharge and hides the return.
- **Cause:** The customer backend returns "refund order completed" on a missing NAS ID, or a Netbox gone from inventory with no open order or a failed lookup.
- **Effect:** The Wiom CX team handles customers locked out.
- **Risk to a solution:** Must not treat this status as paid; tell no order, closed, lookup failed and paid apart.

### ISS-NBREC-125 · Recovery payout ignores exit; post-the execution stage credit strands · High · confirmed · step 08-after-recovery
- **Symptom:** Exited, restricted or held CSPs still earn the recovery payout; after the execution stage it never pays out.
- **Cause:** Compensation OS skips the closed-exit check its siblings make; Payment Settlement OS credits settling and closed wallets that never pay.
- **Effect:** An exited CSP loses earned money.
- **Risk to a solution:** Must not rely on either system to stop or deliver post-the execution stage payouts.
- Absorbs ISS-NBREC-232. Regraded from Critical (2026-10-02): payout strands, never misdirects.

### ISS-NBREC-140 · Step-up uses current config, not the order's · High · needs data · step 07-customer-refund
- **Symptom:** Late fees can step up on another config's tiers, or stop.
- **Cause:** The customer profile service stores the config id on the order, but prices step-ups from a fresh customer backend lookup, which drifts with Polygon config, address or stored id.
- **Effect:** Fees follow tiers the order never had, but only if step-ups land: this depends on ISS-NBREC-252 being fixed or wrong. Regraded from Critical (2026-10-06): no effect while ISS-NBREC-252 holds.
- **Risk to a solution:** Must not treat the customer's current config as the order's.


### ISS-NBREC-141 · No refund floor, so over-deducted refunds stall · High · confirmed · step 07-customer-refund
- **Symptom:** A refund can reach ₹0 or less; messages quote it and no payout happens.
- **Cause:** The customer profile service subtracts fees with no floor; Polygon checks only each fee is ₹0 or more. The payments service refuses; the failure mark rolls back (`inferred`).
- **Effect:** The order stays open, unpaid, with no failure recorded.
- **Risk to a solution:** Keep refunds above ₹0 and at most ₹500 (ISS-NBREC-23). **Nobody** handles a stalled order.

### ISS-NBREC-142 · Pickup charge follows the choice, not the return · High · confirmed · step 07-customer-refund
- **Symptom:** The charge follows the stated method, not how the Netbox came back.
- **Cause:** The customer profile service charges only when the order's self-drop flag is off. No refund trigger carries the return method (ISS-NBREC-27).
- **Effect:** The refund is off by the pickup charge.
- **Risk to a solution:** Must not read the stored choice as the return; a fix must pass the method and recompute.
- Regraded from Critical (2026-10-02): , charge unproven wrong.

### ISS-NBREC-180 · A paid recharge can fail to rescue a pickup, yet still closes the customer's records · High · confirmed · step 05-pickup-called-off
- **Symptom:** After a recharge, the pickup can go on and charge the CSP, while customer-side records close.
- **Cause:** Customer-side closes run on every recharge, apart from the rescue. The bridge service drops Customer Recharge Validator 4xx, and 5xx after three tries, unqueued. Customer Recharge Validator picks the newest connection.
- **Effect:** **Nothing tells** anyone. The customer has paid and reads "retained"; the CSP still collects; because the legacy record already closed as retained, a later collection never releases the refund.
- **Risk to a solution:** A recharge may miss the rescue or the right connection; read TAS and Connection Lifecycle OS. Align both sides or flag drops.

### ISS-NBREC-181 · The CSP app shows a failed scan as success · High · confirmed · step 03-field-recovery
- **Symptom:** **The CSP sees** success and a reward (ISS-NBREC-118) for confirmations TAS refused or missed.
- **Cause:** The app treats any answer but 403 or 409 as success, TAS's mismatch refusal included, and fires its recovery-confirmed analytics event (task id, Netbox id, flow).
- **Effect:** The pickup stays open; a timed loss can charge ₹200 for a Netbox the CSP holds. A timed-out call may have landed (ISS-NBREC-201).
- **Risk to a solution:** Must not treat the sheet or analytics as proof; read TAS's state; fix both apps (ISS-NBREC-186).

### ISS-NBREC-183 · Wiom's collection delay charges the CSP full loss value · High · confirmed · step 08-after-recovery
- **Symptom:** A Netbox past the hand-back window turns lost at full age-band value (Path A), even while awaiting a Wiom agent.
- **Cause:** Asset Custody OS's timeout sweep checks only state and start date, not who started the return. The CSP gateway routes it for an outside caller.
- **Effect:** The CSP pays for Wiom's delay.
- **Risk to a solution:** Must not read a timeout loss as CSP fault; split the charge by who started the return.

### ISS-NBREC-186 · Technician App fakes scan success and matches any barcode · High · confirmed · step 03-field-recovery
- **Symptom:** **The Technician sees** success for a recovery TAS refused. With no Netbox id on the pickup, any barcode passes.
- **Cause:** As ISS-NBREC-181; without an expected id the app sends the task id, which TAS refuses. Frequency UNKNOWN.
- **Effect:** The pickup stays open; a timed loss can charge the CSP while the Technician holds the Netbox.
- **Risk to a solution:** Must not treat the app's success as evidence; read TAS and custody; never scan without the expected id.

### ISS-NBREC-189 · An exited CSP's unpaid Netbox liability never blocks their return · High · confirmed · step 06-csp-money
- **Symptom:** Exit OS lets a CSP that exited owing money re-enter.
- **Cause:** Exit OS's re-entry check reads a residual-due field nothing writes. Payment Settlement OS sends the residual, Netbox losses included, on exit completed; Exit OS drops it.
- **Effect:** Unpaid losses, write-offs and carry fees cost nothing at re-entry; forced closures always read "written off" (ISS-NBREC-190).
- **Risk to a solution:** Exit OS's financial status and re-entry check are not a debt gate. Store the residual first.

### ISS-NBREC-190 · Exit OS's Netbox gate can never pass · High · confirmed · step 08-after-recovery
- **Symptom:** Exit OS holds every exit at offboarding (CSP exit: S5). Only its forced closure, which closes the exit "written off", can end it, and that closure has no `code default`.
- **Cause:** Exit OS waits for a custody type Asset Custody OS never sends, and custody never confirms while a Netbox awaits recovery. A Wiom Ops stage move checks the same gate. The forced closure fires only when the offboarding absolute cap (`OFFBOARDING_ABSOLUTE_CAP`) is set: its `code default` is empty, so no cap is armed and the exit stays at offboarding. The cap is a `Duration` with no unit, so a bare number set for it is read as milliseconds. The offboarding window timer only sends an extension signal.
- **Effect:** Tranche 2 refunds the Security Deposit before any hand-back, so later losses find no deposit (`inferred`).
- **Risk to a solution:** Must not assume this gate holds an exit open. A fix needs the type sent and awaiting-recovery Netboxes covered.

### ISS-NBREC-195 · Wiom Hub swap never reaches custody · High · withdrawn · step 01-pickup-raised · withdrawn (orchestrator 2026-10-15: same defect as ISS-SERVICE-65 (Critical) in service-task-to-resolution, the swap's home, which also finds the route open to any caller)
- **Symptom:** After a Wiom Hub swap, custody keeps the old Netbox; a later pickup names it.
- **Cause:** Wiom Hub's customer detail offers a change-device action (permission-gated, hidden for archived customers) that posts to the inventory service's swap route. The inventory service has the remote router service change the Netbox, updates its own ledger, writes a swap audit row and publishes *device swapped*, whose only consumer is the legacy installation tasks service. Nothing calls Asset Custody OS, whose swap saga serves only Support Resolution OS, so custody keeps the old Netbox DEPLOYED on the connection and the new one in the CSP's stock. The inventory service's in-use checks are commented out. Both sides read 2026-10-15: `wiom-hub/src/containers/user-search/customer/customer-detail/CustomerInfo.tsx:416-421,454-490,940-945`; `wiom-hub/src/api/customer.ts:434-437`; `inventory-service/src/main/java/com/wiom/inventory/infra/controller/PartnerDeviceController.java:64-68`; `inventory-service/src/main/java/com/wiom/inventory/application/services/DeviceSwapService.java:38-89`; only consumer `installation/I2E1-WEB/Tasks/Constants/Constants.cs:474`; deactivation start finds the Netbox by current connection, `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:50-79`.
- **Effect:** The home's Netbox reads as free stock, maybe with carry fee; a later deactivation start sends the removed Netbox into recovery, so the pickup, its charges and the loss clock name it, and the old one's scan completes the pickup (`inferred`).
- **Home:** the swap is service-task-to-resolution's (`netbox-swap`), and the cause lives there. If that folder registers this defect, this entry is withdrawn in its favour and the main files here cite its id.
- **Risk to a solution:** Check the inventory service's swap audit before trusting custody's Netbox; route swaps through the saga or add a listener.

### ISS-NBREC-208 · Technician's report unable charges the CSP silently · High · step 03-field-recovery · withdrawn (author 2026-10-14: the Technician App never opens its report-unable dialog, so no Technician report reaches TAS; see ISS-NBREC-261)
- Withdrawn on the 2026-10-14 revise. The Technician App's pickup detail declares a report-unable dialog and two bodies that hold its link, but nothing sets the dialog open and neither body is drawn (`Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/netbox/NetboxDrilldownScreen.kt:250,276-286,311-354,671-693`). The server side the entry described is unchanged and still bites through the CSP app: report unable is an immediate ₹200 Path B charge on the recorded holder (ISS-NBREC-05, ISS-NBREC-254). Earlier text: "The Technician sees 'the office will handle recovery'; a failed report returns silently."

### ISS-NBREC-213 · The older pickup flow says "pickup completed" too early · High · confirmed · step 03-field-recovery
- **Symptom:** **The CSP sees** "pickup completed" before any server accepts the scan or photo; one door's photo path promises an unpaid ₹50.
- **Cause:** "Completed" is the verification-pending screen; failed photo sends never show. The Netbox-detail door ends in the walk-in return: no pay, task open (ISS-NBREC-09).
- **Effect:** A CSP may believe it paid, then take a deduction.
- **Risk to a solution:** Must not read this "completed" as an outcome; wait for the server and cover both doors (ISS-NBREC-44).

### ISS-NBREC-228 · Archival can cut a customer off from their refund · High · suspected · step 08-after-recovery
- **Symptom:** A lapse-collected customer whose refund awaits a UPI ID can lose the entry for adding one and the account.
- **Cause:** Once the legacy lookup empties, the customer backend reads the customer as removed, closing the pushed link for adding one. Archival 30 minutes later (**code default**) deletes the login mapping.
- **Effect:** The customer can lose the refund unnoticed.
- **Risk to a solution:** Collect the UPI ID before the close, or hold archival; blocking the forfeit (ISS-NBREC-26) is not enough.

### ISS-NBREC-243 · A CSP due under review can never leave it, and reversals on it are silently dropped · High · confirmed · step 06-csp-money
- **Symptom:** A parked loss charge never leaves review; the CSP stays charged for a returned Netbox.
- **Cause:** On an unrefundable reversal, Payment Settlement OS moves the due to manual review, a Wiom Finance hand-off. No code moves it out; later reversals drop.
- **Effect:** Payment Settlement OS keeps the money.
- **Risk to a solution:** Review has no exit; disputes don't exist. A design needs an exit that moves money and replays held reversals.

### ISS-NBREC-251 · CSP-exit pickups have no customer side · High · confirmed · step 01-pickup-raised
- **Symptom:** An exiting CSP's customers get pickups with no legacy record or order; recharging cannot stop them.
- **Cause:** Exit OS's CSP-wide deactivation stores the exit's reason, which no rescue accepts. No customer-side service listens.
- **Effect:** Customers lose Netbox and service untold. **Nobody** handles the deposit.
- **Risk to a solution:** Must not assume every pickup has an order, or that a recharge rescues it. Moving an exiting CSP's customers must stop or rescue these and create customer-side records.

### ISS-NBREC-255 · Three UPI ID entries silently switch self-drop off · High · suspected · step 07-customer-refund
- **Symptom:** A self-drop customer who adds a UPI ID through chat gets the pickup charge back on the order, untold.
- **Cause:** The chat bot's "enter Unified Payments Interface" action, the pickup-summary page's submit-Unified Payments Interface action and the WhereToSubmitRouter page open the UPI ID page with self-drop off. On a created self-drop order, the customer profile service re-adds the pickup charge and overwrites the UPI ID. Who sends these chat actions: UNKNOWN.
- **Effect:** A self-drop customer loses the pickup charge from the refund. The mirror of ISS-NBREC-72; Critical once the bot is shown to reach self-drop customers.
- **Risk to a solution:** Must not read the order's self-drop flag as the customer's choice; a new UPI ID entry must not send self-drop at all.

### ISS-NBREC-259 · A second Wiom Hub photo approval acts on the legacy chain, not the pickup task · High · suspected · step 04-photo-review
- **Symptom:** Wiom Hub's older Pickup Tickets screen approves legacy photo rows; the TAS pickup task stays open and custody stays CUSTOMER_RECOVERY_PENDING, while Hub reads "approved".
- **Cause:** The slot service checks only that its own row is PENDING, records no approver, and sends the verdict to the legacy task service, whose code is not in the snapshot. Nothing links it to TAS or Asset Custody OS. A Kapture resolution removes the legacy task but leaves the row approvable.
- **Effect:** Two "approved" signals on two unlinked records. If the legacy task service turns an approval into a "recovered" report, the legacy record closes with resolution picked: the refund is released and the account removed and archived while the Netbox is still at the home.
- **Risk to a solution:** Must not read either approval as the recovery fact. Becomes Critical (money paid and a record corrupted) if the legacy task service is live and reports an approval as recovered.

### ISS-NBREC-264 · The CSP app never shows its failed-pickup Netbox screen; a Path B loss reads like a wallet loss · High · confirmed · step 06-csp-money
- **Symptom:** On a Netbox lost after a report unable or the loss sweep, the CSP app's Netbox detail shows the generic "Netbox has been marked lost", "If the netbox is found, share its details with us. Once verified, your money will be refunded" and an "I found it" button, with no amount and no word of the Security Deposit. The failed-pickup copy ("{amount} deducted from Security Deposit", "Nothing for you to do now…") never shows.
- **Cause:** The app picks the failed-pickup banner, guidance and footer only when the loss reason equals the literal `PICKUP_FAILED` (`wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/NetBoxStateBanner.kt:55,322-371`; `.../ui/DeviceDetailScreen.kt:1574-1617,1645-1657`). The CSP gateway passes Asset Custody OS's loss reason through (`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java:935`). Asset Custody OS writes `NOT_RECOVERED_FROM_CUSTOMER` (`csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/InboundEventProcessingServiceImpl.java:816`, `CustodyStateServiceImpl.java:1941`); nothing in its code writes `PICKUP_FAILED`. The gateway never asks for a Path B collection status and keeps the self-revert action on every Path B LOST Netbox (`NetboxFacadeService.java:715-720,892-894,1004-1006`), so the app always takes its "recovery pending" branch; that branch looks only for the wallet loss-recovery card, not the gateway's Security Deposit card (`DeviceDetailScreen.kt:703-745`; `NetboxOutcomesBuilder.java:99-111`), and the deduction date comes only from custody-loss (Path A) dues (`NetboxFacadeService.java:670-680`).
- **Effect:** The CSP is never told on the Netbox's detail that ₹200 came from its Security Deposit; the screen reads as a wallet loss still pending. The deduction breakdown's "pickup failed" list and the deduction push still name the Security Deposit.
- **Risk to a solution:** Must not assume the failed-pickup copy reaches CSPs. Aligning the loss-reason value between Asset Custody OS, the gateway and the app turns on copy that already exists.

### ISS-NBREC-271 · Exit OS drops Payment Settlement OS's exit financial status, so every completed exit reads written off · High · confirmed · step 06-csp-money
- **Symptom:** Every exit that reaches CSP exit: S6 records financial status WRITTEN_OFF; the CSP app's exit status shows "Final status: waived", whatever the CSP owes.
- **Cause:** At S5 Payment Settlement OS computes CLEAN or RESIDUAL_DUE and a residual (the liability balance only: loss excess, carry-fee overflow and other liability entries; open Path A and Path B dues are not counted) and sends them on exit completed. Exit OS reads that event only to set settlement complete and drops both. At S6 Exit OS writes CLEAN only through the completion gate, which cannot pass (the Exit Netbox gate); on the forced closure it writes RESIDUAL_DUE only when the exit record's residual is above zero, and nothing in Exit OS writes that residual, so it writes WRITTEN_OFF. Exit OS's re-entry route checks outstanding liability against the same unwritten residual. Both sides read 2026-10-15 (round 2 grade lead P3-L2).
- **Effect:** The exit record says money was waived while Payment Settlement OS keeps collection runs, loss excess and top-up requests going for the same CSP (ISS-NBREC-270); a re-entry is never refused for money owed.
- **Risk to a solution:** Must not read the exit's financial status as the CSP's debt. An exit status and a residual already exist: a design needs Exit OS to keep Payment Settlement OS's status and a residual that counts open Netbox dues, not a new record.

## Medium

### ISS-NBREC-04 · A verifier timeout counts as a Wiom Ops rejection · Medium · confirmed · step 04-photo-review
- **Symptom:** A late verifier gives the CSP a rejection that uses an attempt.
- **Cause:** TAS's timeout files `VERIFICATION_SERVICE_TIMEOUT`, which TAS marks `OPS` like any non-blank reason, and can make final.. It needs TAS's scheduler flag on (off by code default) and timer routing (ISS-NBREC-247).
- **Effect:** Outages look like Wiom Ops rejections and can force a final one (ISS-NBREC-03).
- **Risk to a solution:** Must not count `OPS` rejections as Wiom Ops decisions without filtering the timeout reason.

### ISS-NBREC-14 · An unrecorded Netbox type makes a loss free; a missing install date prices it wrong · Medium · confirmed · step 06-csp-money
- **Symptom:** On age-band routes an untyped lost Netbox is never charged; an undated one is priced in band 1.
- **Cause:** Compensation OS skips untyped Netboxes, with no retry, and counts a missing date as age zero. Band rates: a deploy setting with no code default.
- **Effect:** Wiom absorbs some losses; some CSPs pay band 1 for old Netboxes.
- **Risk to a solution:** Not every loss leaves a charge to reverse.

### ISS-NBREC-15 · The same loss charge refunds differently depending on how the Netbox comes back · Medium · confirmed · step 06-csp-money
- **Symptom:** A scan refund can leave less spendable wallet money than a rescue refund of the same charge.
- **Cause:** Payment Settlement OS's scan route credits through the normal path, which sweeps other liabilities, with no reversal record; the rescue route credits raw, unswept, with one.
- **Effect:** Unequal refunds; the scan route leaves nothing to audit.
- **Risk to a solution:** Change both reversal routes together, and say which.

### ISS-NBREC-17 · Damage dues record only the highest pocket, so mixed-pocket refunds go wrong · Medium · confirmed · step 06-csp-money
- **Symptom:** A damage charge paid from several pockets refunds to the wrong one, or stalls.
- **Cause:** Payment Settlement OS records only the last pocket used; a refund returns all to it, or parks in manual review for future payouts.. It reaches a refund only through ISS-NBREC-16.
- **Effect:** Wallet money can go back to the Security Deposit.
- **Risk to a solution:** The recorded pocket is not a split; no per-pocket data exists.

### ISS-NBREC-34 · Each Netbox gets a one-shot loss timer, but its handler is a global sweep · Medium · confirmed · step 06-csp-money
- **Symptom:** Asset Custody OS marks Netboxes lost whenever any Netbox's timer, or an outside call, runs the sweep, not each on its own day.
- **Cause:** While its scheduler flag is on (on by code default), Asset Custody OS arms a one-shot timer per Netbox, but the timer's endpoint sweeps every Netbox past the loss deadline (a deploy setting with no code default). The CSP gateway also routes the sweep for an outside caller; with the flag off, only that route runs it.
- **Effect:** A Netbox with no timer of its own (a Blocked pickup reopen, ISS-NBREC-11) still turns lost at the next sweep. With the flag off and no outside call, no Netbox turns lost and nothing is charged.
- **Risk to a solution:** Must not assume a loss lands on the Netbox's own deadline, or that a Netbox with no timer is safe from the sweep.

### ISS-NBREC-35 · Urgent and overdue badges change nothing else · Medium · confirmed · step 02-pickup-assignment
- **Symptom:** Near or past its deadline, **the CSP sees** a badge; nothing else happens.
- **Cause:** TAS's urgent and overdue timers set a display state and attention count. They emit no event and move, alert or close nothing.
- **Effect:** An ignored task stays open with no Wiom Ops alert. **Nobody** handles it.
- **Risk to a solution:** Must not treat the badge as proof anyone was alerted or anything moved.

### ISS-NBREC-40 · Exit retrievals stamp no reason; stale data reverses them · Medium · confirmed · step 01-pickup-raised
- **Symptom:** An exiting CSP can cancel the exit's retrieval, restoring an older, fee-bearing state.
- **Cause:** Asset Custody OS's exit paths set no starter or prior state. An earlier cancelled CSP-started return left both uncleared, so a later cancel passes. Cancel never compares caller with holder.
- **Effect:** Custody loses why the Netbox went to hand-back; carry fee resumes. At the exit's offboarding stage the exiting CSP can cancel the retrieval and dodge the write-off; the window is narrow, since exit completed follows on the same event.
- **Risk to a solution:** Must not trust "who started the retrieval" or "prior state" as history.

### ISS-NBREC-43 · The photo verifier's reasons are untrustworthy · Medium · confirmed · step 04-photo-review
- **Symptom:** Every automatic rejection with a blank reason gives the same stock reason.
- **Cause:** A code comment says the verifier's rejections carried no reason (`reported (TAS code comment)`); TAS fills one fixed text, labelled system. The verifier's code is not in the snapshot.
- **Effect:** **The CSP gets** no real reason. When no verifier answers, photos wait for the verdict timer (armed only while TAS's scheduler flag is on, off by code default) or Wiom Ops.
- **Risk to a solution:** Must not rely on the verifier's verdicts or reason labels without checking what it sends.

### ISS-NBREC-45 · TAS echoes a recovery confirmation that custody always rejects · Medium · confirmed · step 04-photo-review
- **Symptom:** After each recovery Asset Custody OS closes itself, TAS emits a confirmation that Asset Custody OS rejects.
- **Cause:** TAS emits it, with a best-effort customer id, for a refund system (per a comment). Its only reader, Asset Custody OS, has already moved the Netbox.
- **Effect:** A failed delivery per closure; no customer-side reader exists.
- **Risk to a solution:** Must not hang a refund or customer message on this event without its own subscription.

### ISS-NBREC-46 · Only the day-15 lapse check starts a lapse pickup · Medium · confirmed · step 01-pickup-raised
- **Symptom:** The day-25 lapse event, the pause timeout and zone-supply exhaustion never start one.
- **Cause:** Nothing schedules the day-25 lapse event. The pause timeout is removed in code (a comment). Exit OS arms its zone timer only when `U2_MAX_DAYS` is set: its `code default` is empty, so no timer arms. It is a `Duration` with no unit, so a bare number set for it is read as milliseconds, not days. The timer names only the zone, which Connection Lifecycle OS rejects.
- **Effect:** Paused and zone-exhausted connections never end alone.
- **Risk to a solution:** The day-15 lapse check is the only live lapse start; the zone trigger needs both services changed.

### ISS-NBREC-48 · The write-off total mixes days with money, and a write-off charges nothing · Medium · confirmed · step 06-csp-money
- **Symptom:** On write-off, Asset Custody OS stores a total that is not money, and no money moves.
- **Cause:** It adds carry-fee days to the device value (`totalLiability`). Payment Settlement OS applies a zero charge. for both.
- **Effect:** A screen reading it as rupees is wrong; whether a free write-off is meant is UNKNOWN.
- **Risk to a solution:** Don't show the total as money; the two systems must agree whether a write-off charges.

### ISS-NBREC-50 · The ₹200 non-recovery charge is all or nothing and never expires · Medium · confirmed · step 06-csp-money
- **Symptom:** A CSP whose deposit can't cover ₹200 never pays it and gets endless top-up requests.
- **Cause:** Each collection date Payment Settlement OS takes the full charge from the deposit or nothing: no partial take, wallet fallback or attempt limit. for all or nothing (a code comment); for no limit.
- **Effect:** The charge stays open unless the CSP tops up.
- **Risk to a solution:** Must not show a near collection date as sure.

### ISS-NBREC-51 · With no go-live date, the ₹200 non-recovery charge is never collected · Medium · needs data · step 06-csp-money
- **Symptom:** A CSP with no go-live date never pays ₹200, though the app warns of it.
- **Cause:** Payment Settlement OS holds charges until go-live, then marks earlier ones never collectable (code comments). Only a database update sets go-live.
- **Effect:** Wiom loses those charges; **the CSP sees** a false warning. Count needs data.
- **Risk to a solution:** A charge existing is not a charge collectable; check go-live. Setting go-live must decide held charges.

### ISS-NBREC-62 · Customer-keyed deactivation skips its source check · Medium · confirmed · step 01-pickup-raised
- **Symptom:** Any caller naming a customer can start their pickup, as the customer's request.
- **Cause:** Connection Lifecycle OS checks the caller-supplied source only on its connection-keyed entry. A redelivery after success fails, not as a repeat.
- **Effect:** Only the customer backend calls it today.
- **Risk to a solution:** Must not read the stored reason as the customer asking (ISS-NBREC-81 (Critical)). Access control must cover both entries and bind the real caller.

### ISS-NBREC-77 · Two Wiom Hub pickup screens act on different records · Medium · confirmed · step 04-photo-review
- **Symptom:** Photos approved on one Wiom Hub screen can stay pending on the other.
- **Cause:** The older screen approves slot-service rows feeding the legacy task service; the Netbox pickup screen reaches TAS through the CSP gateway. Neither backend calls the other.
- **Effect:** One record stays open, holding custody and payout, or the legacy task. Reach depends on ISS-NBREC-76.
- **Risk to a solution:** Must not treat either approval as approving "the pickup". Merging screens must name the owning backend.

### ISS-NBREC-78 · Two Netbox ledgers can permanently disagree · Medium · confirmed · step 08-after-recovery
- **Symptom:** Asset Custody OS and the inventory system can disagree on whether a Netbox is back.
- **Cause:** The CSP platform never writes the inventory system; a legacy feed drops errors, and return messages carry skipped ids that custody marks returned.
- **Effect:** Inventory's CSP Netbox counts, used by device ordering, can be wrong.
- **Risk to a solution:** A pickup redesign that moves stock must write the inventory system itself.

### ISS-NBREC-82 · One trigger sends pickup and deactivation twice · Medium · confirmed · step 01-pickup-raised
- **Symptom:** One the day-15 lapse check start (customer security deposit, no open order) sends two legacy messages and two deactivations.
- **Cause:** The customer profile service's nested call sends both, then the day-15 lapse check sends its own; the legacy tickets service and Connection Lifecycle OS drop the repeats.
- **Effect:** Every start logs an expected failure, hiding real ones; no second TAS task.
- **Risk to a solution:** Side effects added to the day-15 lapse check or pickup start run twice; the day-15 lapse check's request is not the stored one. Narrows ISS-NBREC-84.

### ISS-NBREC-84 · Missing legacy record, pickup proceeds anyway · Medium · confirmed · step 01-pickup-raised
- **Symptom:** A CSP pickup runs with no legacy record; the customer cannot see or cancel it.
- **Cause:** A failed plan lookup leaves no NAS ID, so the legacy tickets service drops the message; the deactivation still goes.
- **Effect:** The refund tied to closing that record never starts; worst with no customer security deposit order.
- **Risk to a solution:** Must not use the legacy record as proof of a pickup; use Connection Lifecycle OS or TAS. Fix the NAS ID gap on both sides.

### ISS-NBREC-85 · Self-drop promises a full refund it doesn't pay · Medium · confirmed · step 07-customer-refund
- **Symptom:** **The customer sees** the full deposit as the self-drop refund, but gets less the late fee.
- **Cause:** Self-drop removes only the pickup charge; the app's deposit data lacks the late fee, which applies on stepped-up lapse orders or day-0 tiers.
- **Effect:** The Wiom CX team takes the dispute; a Wiom Ops user can waive it.
- **Risk to a solution:** Show refunds from a field that includes the late fee.
- Regraded from High (2026-10-02): narrow reach, stepped-up orders only.

### ISS-NBREC-89 · Reward disappears while still payable · Medium · confirmed · step 02-pickup-assignment
- **Symptom:** **The CSP app stops showing** the recovery reward while it is still payable.
- **Cause:** The CSP gateway drops it at TAS's deadline (the pickup window, a deploy setting with no code default). Compensation OS pays within 30 days of recovery start (**code default**).
- **Effect:** With a pickup window shorter than 30 days, the CSP sees no reward between the deadline and day 30, likely weakening late recoveries (`inferred`).
- **Risk to a solution:** Must not use the display deadline as earnability; drive every reward surface from Compensation OS's cut-off.

### ISS-NBREC-91 · The home feed tells a finally rejected CSP to resend photos · Medium · confirmed · step 04-photo-review
- **Symptom:** After a final rejection, the CSP app's home feed still says "resend photos", which TAS refuses.
- **Cause:** TAS marks every rejection rejected; only the reason and spent attempts mark a final one. The CSP gateway's group line checks only "rejected" and ranks it top.
- **Effect:** The CSP is told to redo work they cannot.
- **Risk to a solution:** Must not read a bare "rejected" as resubmittable; change the group line, pickup detail and TAS's allowed actions together.

### ISS-NBREC-93 · Send-back hidden on delegated and overdue pickups · Medium · confirmed · step 02-pickup-assignment
- **Symptom:** **The CSP app hides** report-unable on delegated pickups and started self-held ones gone overdue.
- **Cause:** The app offers it only in display states pending and under way, which the CSP gateway rewrites; TAS allows it for any holder.
- **Effect:** Once it reads overdue, the CSP cannot take it back; only the overflow "resolve" remains, else the loss path's deduction. While TAS's scheduler flag is off (its code default), mainly delegated pickups.
- **Risk to a solution:** Gate report-unable and naming on TAS's allowed actions, not display state.

### ISS-NBREC-100 · Five places decide overdue · Medium · confirmed · step 02-pickup-assignment
- **Symptom:** A pickup past its deadline can read overdue on the deadline row and group line and pending elsewhere.
- **Cause:** Group line, group rows, banner, deadline row (phone clock) and single-item feed each decide differently. TAS's overdue flag comes only from its overdue timer, counted from task creation and armed only while TAS's scheduler flag is on (off by code default).
- **Effect:** Mixed signals when choosing to act or send back.
- **Risk to a solution:** One owner of "overdue" needs CSP app and gateway changes. Switching the scheduler on also hides report-unable on started pickups (ISS-NBREC-93).

### ISS-NBREC-108 · A rescue can leave the connection paused when no ISP renewal window is open · Medium · needs data · step 05-pickup-called-off
- **Symptom:** A rescue can land the connection paused until the CSP's ISP renewal.
- **Cause:** Connection Lifecycle OS lands active only with a future Renewal Validator window (or stored copy); else paused (`RESCUE`), raising the pause count.
- **Effect:** Customer Access Entitlement OS then blocks the customer by supply and may give the CSP ISP renewal work on a pickup connection.
- **Risk to a solution:** Do not assume a rescue lands active; read its target state. Opposite of ISS-NBREC-242.

### ISS-NBREC-110 · Pickup day and grace period shown disagree · Medium · needs data · step 01-pickup-raised
- **Symptom:** The app can show the customer still in the grace period after the pickup starts, or the grace period ended with no pickup until day 15.
- **Cause:** The day-15 lapse check fires at plan end plus a fixed 15 days (the day-11 lapse event: now plus 4). The per-plan `router_pickup_days_after_expiry` (fallback 15, **code default**) feeds only the grace period shown. The grace period is meant to end at the Netbox recovery trigger, so the two should match.
- **Effect:** Plans not set to 15 diverge; how many there are needs plan data.
- **Risk to a solution:** The day-15 lapse check is not plan-configurable; a window change must move the day-15 lapse check, the day-11 lapse event and the per-plan value together.

### ISS-NBREC-112 · Pickup correction fails silently · Medium · confirmed · step 02-pickup-assignment
- **Symptom:** A confirmed Blocked pickup correction raises no task.
- **Cause:** Asset Custody OS emits the task event once; its follow-up needs its scheduler flag on (on by code default). A failed TAS lookup reads as "no task". Confirm cannot repeat.
- **Effect:** **The Wiom Ops user sees** "corrected but not raised", with no action. When the loss sweep runs (ISS-NBREC-34), the CSP pays for an unrequested pickup (`inferred`).
- **Risk to a solution:** Blocked pickup needs a real follow-up: re-send, a Wiom Ops task, or a second confirm.

### ISS-NBREC-118 · "₹50 added to your wallet" shows before any payout decision · Medium · confirmed · step 03-field-recovery
- **Symptom:** **The CSP sees** ₹50 "added to your wallet" when the call returns; Compensation OS may pay otherwise.
- **Cause:** The sheet opens on nearly any answer (ISS-NBREC-181). For pickups the CSP gateway always sends an empty commission field, and both apps build the sheet from it, so it always shows the app's built-in ₹50. The rate is a deploy setting with no code default.
- **Effect:** Refused scans read as credited.
- **Risk to a solution:** Must not treat the sheet as payout proof. The pre-visit field shows the set rate, not the decision (ISS-NBREC-125, ISS-NBREC-198).

### ISS-NBREC-124 · Top-up requests repeat on each collection date with a deadline that keeps moving · Medium · confirmed · step 06-csp-money
- **Symptom:** A CSP short on deposit gets a top-up push each collection date, each with a fresh 14-day deadline.
- **Cause:** Payment Settlement OS dates each request today plus 14 days (code default) but stores and enforces only the first. With no wallet record, pushes repeat uncharged.
- **Effect:** The breach notice precedes the last date shown.
- **Risk to a solution:** Repeated pushes are not new shortfalls. Fix stored and shown deadlines together.

### ISS-NBREC-147 · Customer status reads grace period forever · Medium · step 05-pickup-called-off · withdrawn (author 2026-10-15: same defect as ISS-RECHARGE-29 (High), whose home is recharge-to-isp-renewal by owner ruling TP-Q2; this folder's effect, the Manage menu's return row staying offered, is stated in 01-actions.md and cites that id)
- **Withdrawn:** one defect, two registers, two severities (cross-folder lead, 2026-10-14 run). Re-read: the status route computes the grace period end and hands it to the attached-Netbox check, which never compares today with it, and answers grace on no plan found and on any error (`customer-java/src/main/java/com/wiom/service/impl/CustomerServiceV2.java:1021-1046,1094-1131`); the customer app offers the return row while the status reads active or grace (`CustomerApp-KOTLIN/feature/renewal/src/main/java/com/wiom/feature/renewal/viewmodel/ManageViewModel.kt:82-94`). The body below is kept as it stood.
- **Symptom:** After plan expiry, with the Netbox attached, the customer backend reports the grace period status (`GRACE`) with no end.
- **Cause:** It computes the grace period end but never reads it; any error also returns `GRACE`.
- **Effect:** With no order or a closed one, the app's return option stays open forever (a created order swaps it for a cancel option). Anything keyed on the end of the grace period never fires.
- **Risk to a solution:** Do not treat this status as grace period truth; compute it from plan expiry. A fix closes the return option at once for every attached customer past the grace period (`inferred`).

### ISS-NBREC-153 · Six of ten pickup events have no listener · Medium · confirmed · step 02-pickup-assignment
- **Symptom:** **Nothing pushes** on acknowledgement, proof, photo verdicts, completion, failure or deadlines.
- **Cause:** Only created and assigned (CSP notification service) and cancelled and recovery confirmed (Asset Custody OS) have listeners; urgent and overdue publish nothing.
- **Effect:** **The CSP learns** of a photo rejection only on opening the app.
- **Risk to a solution:** Custody follows recovery confirmed and cancelled, not completed. A push needs a subscription, handler and role mapping; a deadline push, a new TAS event.

### ISS-NBREC-170 · Wiom Hub hides the fee waiver when it matters most · Medium · confirmed · step 07-customer-refund
- **Symptom:** Wiom Hub hides the customer security deposit panel, waiver included, when the refund total is ₹0 or less.
- **Cause:** Wiom Hub gates the panel on a total above zero; the total has no floor, and the tiers no cap.
- **Effect:** Wiom Ops cannot waive for the hardest-hit customers; a direct call still works.
- **Risk to a solution:** Must not gate a waiver or refund on the total; use the order's state.

### ISS-NBREC-171 · No single live connection: no CSP task · Medium · confirmed · step 01-pickup-raised
- **Symptom:** With none or several active or paused connections, no TAS pickup starts; the legacy record and order go ahead.
- **Cause:** Connection Lifecycle OS's customer-keyed handler throws; the customer backend logs it and nothing retries.
- **Effect:** The customer sees a pickup no CSP was asked to do; its refund never comes. **Nobody** handles it: no queue, no alert.
- **Risk to a solution:** Must not assume a customer-raised pickup reaches TAS. A fix targets the Netbox's connection and surfaces a refused request.

### ISS-NBREC-177 · Path B losses never show the deduction on the Netbox detail · Medium · confirmed · step 06-csp-money
- **Symptom:** For a Path B loss, the CSP app's Netbox detail never shows the ₹200 deduction.
- **Cause:** The app keys its notice on `PICKUP_FAILED`, which nothing writes; Asset Custody OS writes `NOT_RECOVERED_FROM_CUSTOMER`. The CSP gateway reads only Path A dues.
- **Effect:** The pre-report warning (step 3) is the only notice; "mark found" stays offered, then refused.
- **Risk to a solution:** Key deduction messages on the reason Asset Custody OS writes; read the Path B charge record.

### ISS-NBREC-182 · Open shifting task survives a recovery · Medium · confirmed · step 01-pickup-raised
- **Symptom:** A CSP can hold a shifting task and a pickup task for one connection.
- **Cause:** Support Resolution OS closes shifting only on *connection deactivated*, which comes after the pickup. Neither it nor TAS's service-task module hears *deactivation initiated*.
- **Effect:** Clashing jobs; the shifting clock runs against a closing connection (`inferred`). **Nobody** reconciles them.
- **Risk to a solution:** Decide which wins: close shifting at recovery start, or hold the pickup. Either touches Support Resolution OS's subscriptions and TAS.

### ISS-NBREC-184 · Wiom agent handovers may record as third-party returns · Medium · suspected · step 08-after-recovery
- **Symptom:** **The CSP app tells** the CSP to hand returns to a Wiom agent; the return type recorded is UNKNOWN.
- **Cause:** Asset Custody OS reads a third-party return as third-party, flags it and closes the episode as lost.
- **Effect:** If agents use it, normal CSP returns read as anomalies and losses.
- **Risk to a solution:** Must not rely on returner or episode outcome for agent collections until data settles it.

### ISS-NBREC-194 · Gateway exit block on Netbox orders never fires · Medium · confirmed · step 08-after-recovery
- **Symptom:** A CSP in an active exit can still order Netboxes.
- **Cause:** The CSP gateway blocks on an "active" exit value, which Exit OS never returns (it returns stages 1 to 5, or "none"); errors let orders through.
- **Effect:** New Netboxes join the exit write-off (ISS-NBREC-188). Wiom Ops can stop ordering per CSP.
- **Risk to a solution:** Match Exit OS's stage values and fail closed.

### ISS-NBREC-203 · Rejected CSPs are offered only more photos · Medium · confirmed · step 04-photo-review
- **Symptom:** After a retry rejection, start-work offers photos, not the scan; after the final one, nothing.
- **Cause:** The CSP app routes `VERIFICATION_REJECTED_RETRY` to photos behind a tries-used guard, though TAS accepts a scan, which uses no try. guard (per a comment); routing.
- **Effect:** CSPs who could scan drift to the dead end (ISS-NBREC-03). Workarounds: custody scan, older flow (ISS-NBREC-44).
- **Risk to a solution:** Re-offering the scan needs route rule and guard changed together, in an app release.

### ISS-NBREC-204 · The scan's label-text check can reject the right Netbox · Medium · needs data · step 03-field-recovery
- **Symptom:** Scanning the right Netbox can fail, pushing the CSP or Technician to photos.
- **Cause:** Both apps need 7 of 27 label words (**code default**) beside the barcode; the Latin-only reader never counts the 9 Hindi words. check (anti-fraud comment); Hindi words.
- **Effect:** Genuine recoveries drop to photo review (ISS-NBREC-03); TAS's scan-attempt log can size it.
- **Risk to a solution:** Must not read scan failures as proof the CSP lacks the Netbox. Loosening helps fakes (ISS-NBREC-42).

### ISS-NBREC-207 · Scheduler on gives no badge to open pickups · Medium · confirmed · step 02-pickup-assignment
- **Symptom:** With the scheduler on, only new pickups can badge; open ones stay normal, photo reviews untimed.
- **Cause:** TAS arms each timer once, at creation or photo send; while off it only logs, and nothing backfills. rollout gate (config comment).
- **Effect:** The backlog never escalates, while Asset Custody OS's sweep hits every overdue Netbox at once (ISS-NBREC-34).
- **Risk to a solution:** Switching on needs a backfill and a target reaching TAS (ISS-NBREC-247). For older tasks compare deadline with now.

### ISS-NBREC-209 · A Technician's scan leaves no real image and no attempt record · Medium · confirmed · step 03-field-recovery
- **Symptom:** After a Technician's scan recovery, no server record holds a picture or any scan attempt.
- **Cause:** The Technician App captures no frame, uploads a blank image (ISS-NBREC-41), and never writes TAS's scan-attempt log.
- **Effect:** Wiom Ops cannot check a disputed Technician recovery; nobody can measure Technician scan accuracy.
- **Risk to a solution:** Keeping the CSP app's frame misses this app, which needs capture code and a release. Scan-log fraud checks cover CSP-app scans only.

### ISS-NBREC-211 · Start or assign can be blocked by an acknowledgement already made · Medium · confirmed · step 03-field-recovery
- **Symptom:** **The CSP sees** "acknowledgement failed" or "assign failed" on a task already acknowledged, until they reopen it.
- **Cause:** The CSP app decides from its own stale copy; TAS refuses to acknowledge a task that isn't pending, and the app refetches nothing.
- **Effect:** The CSP cannot start or delegate, unexplained, as the deadline nears.
- **Risk to a solution:** Any new acknowledge-first action inherits this. Decide from TAS's state, or treat "already acknowledged" as success.

### ISS-NBREC-214 · Stale legacy record closed as a retained customer · Medium · confirmed · step 01-pickup-raised
- **Symptom:** A new request closes an open legacy record over 50 days old as customer retained (`RECOVERED`, "recharged" in Kapture).
- **Cause:** The 50-day check (**code default**) reuses the recharge close, which may mark the CSP's legacy task resolved with a score.
- **Effect:** Retained counts include abandoned pickups; a CSP may get unearned credit (`inferred`).
- **Risk to a solution:** Must not treat customer retained or Kapture's status as proof of recharge or collection. Sibling: ISS-NBREC-28.

### ISS-NBREC-218 · A confirmed recovery records which CSP, never which member · Medium · confirmed · step 03-field-recovery
- **Symptom:** No server record shows which member collected and scanned the Netbox.
- **Cause:** TAS's recovery-confirmed command reads no member; TAS, Asset Custody OS's audit and the payout name only the CSP. The only member trace is app analytics, which the Technician App fires whether or not TAS accepted.
- **Effect:** Nobody can tie a recovery to a member.
- **Risk to a solution:** Member credit, splits or accountability need the actor captured at the confirmation command. Siblings: ISS-NBREC-113, ISS-NBREC-210.

### ISS-NBREC-225 · Task scan and custody scan accept the same barcode differently · Medium · confirmed · step 03-field-recovery
- **Symptom:** The task scan needs 7 of 27 label words (**code default**); the Netbox-tab custody scan needs none.
- **Cause:** The task scanner's comment calls the check anti-fraud; the custody scanner's rejects it, relying instead on a best-effort frame on Asset Custody OS's audit row., each side.
- **Effect:** A CSP failing the task scan can close the pickup from the Netbox tab.
- **Risk to a solution:** Neither is settled; pick one rule for both scanners, weighing ISS-NBREC-204 against ISS-NBREC-42.

### ISS-NBREC-231 · Never-installed connections sit forever as "closing" · Medium · confirmed · step 01-pickup-raised
- **Symptom:** **The CSP sees** never-installed connections marked for pickup; no task comes, and the rows stay.
- **Cause:** Booking cancel, install retry exhaustion and the exit fan-out move them to pending deactivation, CSP attached. Asset Custody OS rightly raises no pickup; nothing finalises them (ISS-NBREC-07).
- **Effect:** Phantom pickups; inflated no-task counts.
- **Risk to a solution:** Split no-task cases by previous state and reason first (ISS-NBREC-08). Routing all to Wiom Ops queues every cancelled booking; label, exclude or finalise instead.

### ISS-NBREC-240 · A rejection after approval reopens the task without a reason · Medium · suspected · step 04-photo-review
- **Symptom:** A verifier-approved pickup can come back rejected; **the CSP sees** no reason or a stale one.
- **Cause:** TAS checks only that the task is under review, where approval leaves it (ISS-NBREC-02). A late rejection reopens it and stores its reason nowhere.
- **Effect:** An approved CSP must redo photos, perhaps into a final rejection (ISS-NBREC-03).
- **Risk to a solution:** Do not treat approval as final; completing on approval, or refusing unmatched verdicts, closes this.

### ISS-NBREC-241 · A customer cancel closes cash collection records with no payment · Medium · confirmed · step 05-pickup-called-off
- **Symptom:** An active-plan cancel also closes any open cash collection record for the Netbox, with no cash taken.
- **Cause:** The cancel reuses the recharge close key (`CUSTOMER_RECHARGED_V2`). The legacy tickets service closes every open pickup and cash collection record, and their Kapture tasks.
- **Effect:** CSP or Wiom CX team work vanishes, unexplained.
- **Risk to a solution:** Reusing this key closes cash collection too. A cancel-only close needs its own key.

### ISS-NBREC-244 · Corrected UPI ID silently dropped · Medium · confirmed · step 07-customer-refund
- **Symptom:** A new UPI ID for a failed or processing refund gets a success reply but is not saved.
- **Cause:** The customer profile service updates only created or waiting orders; the fallback keeps the existing UPI ID. A repeat payout replays the first (ISS-NBREC-25).
- **Effect:** The customer cannot fix a wrong UPI ID; the Wiom CX team follows up unrecorded.
- **Risk to a solution:** A retry must take a new UPI ID and a fresh payout; don't trust the reply.

### ISS-NBREC-247 · Pickup timers go to install's timer target · Medium · suspected · step 02-pickup-assignment
- **Symptom:** Switching TAS's scheduler on may still not fire pickup timers.
- **Cause:** TAS sends pickup timers to install's one target, which code comments say posts to install's reminder route; it refuses bodies without a connection id. Pickup has no target; dispatcher routing is UNKNOWN.
- **Effect:** TAS may refuse each, only logging; **nobody** is told (`inferred`). test logs settle it.
- **Risk to a solution:** Give pickup timers a target reaching TAS's handler and check they arrive.

### ISS-NBREC-253 · Each photo resend overwrites the earlier photos · Medium · confirmed · step 04-photo-review
- **Symptom:** After a rejection and a resend, every attempt record points at the same two photos: the latest ones.
- **Cause:** Both apps upload to one fixed storage key per pickup and side (front, back); TAS stores that key as sent. Storage versioning is UNKNOWN.
- **Effect:** No record keeps what a rejected attempt showed, so nobody can check an earlier verdict or answer a CSP who disputes it. The current reviewer always sees the current photos, since TAS refuses sends during review.
- **Risk to a solution:** A per-attempt photo history or audit needs a unique key per attempt.

### ISS-NBREC-256 · A Wiom Ops loss on an awaiting-recovery Netbox leaves the pickup open with an unpayable reward · Medium · confirmed · step 02-pickup-assignment
- **Symptom:** After Wiom Ops marks an awaiting-recovery Netbox lost, its pickup task stays open; a later scan completes it and shows the reward, but no payout follows.
- **Cause:** Mark lost writes the loss reason `OPS_MARKED_LOST`; TAS acts only on `NOT_RECOVERED_FROM_CUSTOMER` and ignores other custody changes. Asset Custody OS's active-Netbox lookup skips lost Netboxes, so the recovery confirmation moves nothing. Reachable only through a direct call when the deploy setting's mark-lost states include awaiting recovery (no code default); Wiom Hub offers no such button (ISS-NBREC-155).
- **Effect:** Path A charge plus an open task the CSP can still work for nothing.
- **Risk to a solution:** Must not widen mark-lost states without closing the pickup task.

### ISS-NBREC-258 · A Wiom Ops loss leaves the carry-fee state behind · Medium · confirmed · step 08-after-recovery
- **Symptom:** After Wiom Ops marks a Netbox lost and the CSP later finds it by a custody scan, carry fee resumes at its old stage with no new Carry Fee Idle Days Threshold.
- **Cause:** Wiom Ops mark lost stops accrual but never clears the carry-fee state; the custody scan back to stock sees tracking still open and skips the fresh start. The CSP's own loss declaration and the hand-back sweep do clear it.
- **Effect:** The CSP pays carry fee sooner than a fresh spell would allow.
- **Risk to a solution:** Must not assume every loss ends the carry-fee spell; close it on every path into lost.

### ISS-NBREC-260 · The grace period has no zone setting and two code defaults · Medium · confirmed · step 01-pickup-raised
- **Symptom:** The grace period is 15 days as set today, and the owner treats it as a configurable parameter that may differ by zone (ruling of 2026-10-14). The code has no zone input for it, and the customer backend carries two different defaults.
- **Cause:** The customer backend reads the grace period per plan (`routerPickupDaysAfterExpiry`), falling back to 15 (`Constants.ROUTER_PICKUP_DAYS_AFTER_EXPIRY`). A second default of 21 (`PlanConstants.DEFAULT_ROUTER_PICKUP_DAYS`) is declared and read nowhere. The day-15 lapse check that ends the grace period is hard-coded at plan expiry plus 15 and reads neither (ISS-NBREC-110).
- **Effect:** No zone can have its own grace period today. A plan value other than 15 moves only what the customer is shown, not when the pickup starts. The unused 21 is a second answer to "what is the default" waiting to be wired in.
- **Risk to a solution:** Treat 15 as today's value, not a constant. A per-zone grace period needs a zone input and must move the day-15 lapse check, the day-11 lapse event and the per-plan value together; settle which default stands (15 or 21) and remove the other. Cited by recharge-to-isp-renewal where it states the 15 days.

### ISS-NBREC-261 · A Technician cannot give up a pickup · Medium · confirmed · step 03-field-recovery
- **Symptom:** **On the Technician App's pickup detail**, a Technician who cannot recover the Netbox (customer away, refused, wrong address) has no action: no report-unable link shows in any state, and the only buttons are start, complete pickup, resend photos and close.
- **Cause:** The detail screen declares a report-unable dialog with five reasons and its warning, but nothing ever sets it open; the two state bodies that would show its link are defined and never drawn (`NetboxDrilldownScreen.kt:250,276-286,311-354,671-693`). Only the CSP app's pickup detail offers report unable (overflow, while Pickup task: PENDING_PICKUP or IN_PROGRESS). Supersedes the withdrawn ISS-NBREC-208.
- **Effect:** A named Technician's dead-end pickup stays open until the owner or an Admin reports unable in the CSP app, a rescue, a warehouse return or the loss deadline. Nothing tells the owner the Technician is stuck.
- **Risk to a solution:** Must not assume a Technician can hand a pickup back. A Technician-side give-up would inherit report unable's immediate ₹200 charge to the recorded holder (ISS-NBREC-05) unless the charge changes too.

### ISS-NBREC-270 · After CSP exit: S5, collection runs chase the exited CSP for top-ups · Medium · confirmed · step 06-csp-money
- **Symptom:** A CSP that has left gets a top-up request on each collection date, then a minimum-breach notice, for a Path B charge on a Netbox it can no longer collect.
- **Cause:** Payment Settlement OS skips a CSP in a collection run only while its wallet is settling (S4 to S5). At S5 it closes the wallet, and the run's roster takes every CSP with a pending due. A Path B due still open at exit, or priced after it (Compensation OS prices a loss with no exit check), finds the deposit released, so each run rolls the due on and sends a top-up request, and once the Top Up Deadline passes, a minimum-breach event. The CSP notification service pushes both to the owner and Manager Plus. A Path A due goes whole to loss excess. Both sides read 2026-10-15 (round 2 grade lead P3-L1).
- **Effect:** Pushes to a departed partner for money Wiom cannot collect through the deposit; the due never settles.
- **Risk to a solution:** An exit statement that ends dues must also stop collection runs and top-up requests for a CSP past S5.

## Low

### ISS-NBREC-39 · A report-unable reason code reaches no server record · Low · confirmed · step 03-field-recovery
- When a CSP reports unable, TAS keeps the free-text note but writes the reason code only to a log line (both apps also send it to analytics). TAS's cancellation event carries no reason. Refused, unreachable, wrong-address and damaged cases look alike on the server, and nothing varies by reason.

### ISS-NBREC-42 · The scan's text check is weak against fakes · Low · confirmed · step 03-field-recovery
- Against fakes, the scan's text check is weak: 7 of 27 words, 9 of them Hindi that the Latin reader can't read (`inferred`). A text-reader error after a barcode match skips the check. Rescans are unlimited. The custody scan has no barcode text check (ISS-NBREC-225). Tightening worsens ISS-NBREC-204.

### ISS-NBREC-49 · A Blocked pickup correction is recorded as a move to deployed · Low · confirmed · step 02-pickup-assignment
- A Blocked pickup correction records the Netbox as moving from lost or written off to deployed, in Asset Custody OS's audit trail and event, while saving awaiting recovery; Visibility OS shows deployed. (a code comment: the result lookup finds that row). Readers of custody events miss these recoveries.

### ISS-NBREC-53 · The amount shown and the ₹200 charged are unlinked · Low · confirmed · step 06-csp-money
- The non-recovery value shown (an Asset Custody OS deploy setting with no code default) and the ₹200 charged (Compensation OS, code default) are unlinked; changing one leaves the other.

### ISS-NBREC-56 · A recovered Netbox leaves the free set first · Low · confirmed · step 06-csp-money
- Asset Custody OS ranks free (no carry fee) Netboxes by receipt date. A recovered Netbox keeps its old date, so it leaves the free set first, though its fee clock restarts (a code comment). This weakens the CSP's reason to recover.

### ISS-NBREC-58 · The recovery payout and carry-fee rate have no code default · Low · confirmed · step 06-csp-money
- The recovery payout and carry-fee rate are deploy settings with no code default; Compensation OS won't start without them. TAS-side: ISS-NBREC-237.

### ISS-NBREC-76 · Whether the legacy pickup chain runs past the legacy record is unknown · Low · suspected · step 08-after-recovery
- Whether the legacy pickup chain runs past the legacy record is UNKNOWN (unreadable code). If dead, the older Wiom Hub pickup screen (ISS-NBREC-77) and the picked close are dead too; if live, ISS-NBREC-75 applies in full.

### ISS-NBREC-90 · The group line counts self-held pickups as needing assignment · Low · confirmed · step 02-pickup-assignment
- On the CSP app's home feed, the CSP gateway's group line counts the CSP's own not-started pickups as needing assignment. TAS stores no member for a self-held pickup, so self-held, never assigned and taken back look alike. A real "unassigned" state needs TAS and the group line changed together.

### ISS-NBREC-92 · The CSP app has no failed-pickup outcome · Low · confirmed · step 03-field-recovery
- When Asset Custody OS declares a Netbox lost and TAS closes the pickup as failed (`FAILED`), the CSP app has no failed outcome. **Nothing tells** the CSP the pickup failed or that a Security Deposit deduction may follow; the pickup still offers start and assign, which TAS refuses.

### ISS-NBREC-94 · Wiom Hub's pickup-task list cannot pull pending or under-review pickups · Low · confirmed · step 02-pickup-assignment
- Wiom Hub's pickup-task list filters state by under way, completed, failed and cancelled, not pending or under review, so the Wiom Ops team cannot pull pickups a CSP never acknowledged. A separate verification-status filter does list every pickup awaiting a photo verdict; rows show the task and Netbox ids, no customer.

### ISS-NBREC-95 · Wiom Hub's deposit panel offers only a waiver and a reminder · Low · confirmed · step 07-customer-refund
- Wiom Hub's customer security deposit panel offers a Wiom Ops user only a late-fee waiver and a reminder to add a UPI ID: no pickup, payout retry or payment-detail fix.

### ISS-NBREC-96 · The deadline and the badge timers start from different times · Low · confirmed · step 02-pickup-assignment
- TAS sets the deadline from the awaiting-recovery start but starts urgent and overdue timers at task creation. All three are deploy settings with no code default (ISS-NBREC-237). A lag between the starts, or differing values, makes the deadline and TAS's overdue flag disagree.

### ISS-NBREC-98 · TAS's update entries miss most events and name no actor · Low · confirmed · step 04-photo-review
- TAS writes update entries only for creation, acknowledgement, photo sent, rejection and the two deadline timers; none for approval, completion, report unable, cancellation, loss or naming a Technician. Every rejection, even the final one, reads "send the photo again". Each entry names the current assignee, not who acted. A TAS release alone can change them.

### ISS-NBREC-101 · A delegated pickup never shows overdue on its own row · Low · confirmed · step 02-pickup-assignment
- A delegated pickup never shows overdue on its own row while TAS's timers are off. The CSP app acknowledges before delegating, so the CSP gateway maps it to delegated in progress, ignoring overdue, and the row tints only from TAS's flag. The group line still counts it overdue; only the detail's deadline turns red.

### ISS-NBREC-103 · Approved pickups still count as being verified · Low · confirmed · step 04-photo-review
- Approved pickups still count as "being verified": approval leaves the TAS task under review (`VERIFICATION_PENDING`), and the CSP gateway's group line counts every such task, though its comment says approved proof belongs in no count. **The CSP is told** the check is running, not that it now owes a scan or warehouse return.

### ISS-NBREC-104 · TAS's acknowledged time means different things by path · Low · confirmed · step 03-field-recovery
- "Start pickup" asks whether the Netbox is already in hand only on the primary button; "yes" acknowledges in TAS and opens the scan. Delegating or choosing "myself" acknowledges without asking. So TAS's acknowledged time means in hand on one path and delegation time on others; never the time the CSP set out.

### ISS-NBREC-106 · A removed Technician is never told · Low · confirmed · step 02-pickup-assignment
- A Technician removed from a pickup is never told; the task vanishes from their feed. TAS's assignment event names only the new holder, and the CSP notification service drops events naming no Technician. A removed Technician may still travel to the home or keep the Netbox.

### ISS-NBREC-107 · Photo proof carries no location and no text-reading flag · Low · confirmed · step 04-photo-review
- Photo proof carries no location and no working text-reading flag. The CSP app's location capture has no caller; a comment forbids location tracking until a product and consent decision. The app tracks text-reading matches but the submit call has no field, so TAS stores false on every proof. Fraud checks on either are impossible.

### ISS-NBREC-109 · The deactivation reason never reaches the pickup task · Low · confirmed · step 02-pickup-assignment
- The deactivation reason never reaches the pickup task. Asset Custody OS ignores Connection Lifecycle OS's reason, source and holds, and sends TAS only ids, the start time and the non-recovery value. TAS cannot tell self-drop, the day-15 lapse check and CSP exit apart; varying a pickup by cause needs the reason carried, stored and read.

### ISS-NBREC-113 · A report-unable loss records no lost actor · Low · confirmed · step 03-field-recovery
- A report-unable loss records no lost actor, though every other path into lost sets one; the 30-day sweep writes the same reason with actor `SYSTEM`. **The Wiom Ops user sees** a blank "marked by" in Wiom Hub's asset ledger, and cannot tell a CSP report from the sweep. The audit row says "csp".

### ISS-NBREC-115 · One payout per recovery spell, with no spell id · Low · confirmed · step 06-csp-money
- One payout per recovery spell: Asset Custody OS's state check refuses repeats. A Netbox that re-enters recovery earns again; no spell id exists.

### ISS-NBREC-117 · Warehouse-return payouts send no push · Low · confirmed · step 06-csp-money
- Warehouse-return payouts (`RECOVERY_RETURN`) send no push: the CSP notification service passes only `RECOVERY_PICKUP`. **Nothing tells** the CSP; only the wallet shows it.

### ISS-NBREC-120 · Damage classification has no caller but a live charge behind a weak check · Low · confirmed · step 06-csp-money
- Unreachable: damage classification prices three tiers (minor, repairable capped at the Netbox's remaining value, non-repairable at the ₹200 non-recovery value, **code default**, uncapped; changing one changes both) and collects from wallet, future payouts, then Security Deposit. Nothing calls it (ISS-NBREC-163); its route's permission check passes any token (ISS-NBREC-19), so a new caller would reach a live charge.

### ISS-NBREC-122 · The shorter of two hand-back windows always wins · Low · confirmed · step 08-after-recovery
- Two Asset Custody OS sweeps share the hand-back start date: one to lost, one to written off. Whichever window is shorter wins: while the hand-back window is shorter than the write-off window, write-off never fires. Neither window has a code default.

### ISS-NBREC-123 · Asset Custody OS prices a write-off that Payment Settlement OS books at ₹0 · Low · confirmed · step 08-after-recovery
- Asset Custody OS prices a write-off and reports it cleared on a scan-back, but Payment Settlement OS books it at ₹0. Never read the custody write-off amount as money owed.

### ISS-NBREC-126 · The ₹50 pays only on an exit from awaiting recovery · Low · confirmed · step 06-csp-money
- Compensation OS pays the ₹50 only when Asset Custody OS confirms an exit from awaiting recovery. Found after loss, returned from lost, taken from a live home, or rescued: no payout.

### ISS-NBREC-127 · Tax withholding on the ₹50 credit rests on two remote flags · Low · step 06-csp-money · withdrawn (owner 2026-10-14: what an environment sets is out of scope)
- Tax withholding on the ₹50 credit rests on two remote flags, off by code default; a code comment calls them a rollout gate. The live value of a remote flag is out of scope (`TEMPLATE.md` rule (4)); withdrawn under that rule.

### ISS-NBREC-129 · Idle Netboxes go uncharged without a free-holding allowance · Low · confirmed · step 06-csp-money
- With no free-holding allowance from Connection Lifecycle OS or its own copy, Asset Custody OS leaves the CSP's idle Netboxes uncharged, retrying daily, up to an age limit (remote flag). Only a log records it.

### ISS-NBREC-131 · A reversal shown to the CSP carries no date · Low · confirmed · step 06-csp-money
- A CSP scanning back a lost Netbox whose charge was collected sees the reversal's amount and pocket but no date: Payment Settlement OS never sends one.

### ISS-NBREC-133 · A Netbox taken back from a live home shows a return option · Low · confirmed · step 03-field-recovery
- After a CSP takes a Netbox back from a live home, the CSP app shows it in stock with a return option, though Asset Custody OS already put it into a return nobody can cancel. The CSP app's entry to this flow is removed in code, so no CSP reaches it today.

### ISS-NBREC-134 · Netbox return requested reaches no subscriber · Low · confirmed · step 08-after-recovery
- Asset Custody OS emits *Netbox return requested* on 3 of 9 paths into awaiting hand-back, and nothing subscribes. Nothing tells a warehouse a Netbox needs collecting; who schedules it is UNKNOWN.

### ISS-NBREC-137 · Wiom Hub's UPI ID reminder limit lives in browser storage · Low · confirmed · step 07-customer-refund
- Wiom Hub limits reminders to add a UPI ID to one per customer per 12 hours, in browser storage only; another user or browser can resend at once.

### ISS-NBREC-144 · The payout result event reports rupees as paise · Low · confirmed · step 07-customer-refund
- The payments service's result event reports the rupee refund amount as paise (₹450 as 4.50); Razorpay pays right. Reconcile from the order or Razorpay.

### ISS-NBREC-145 · Late-fee messages give the current step's end as the next step's · Low · confirmed · step 07-customer-refund
- Messages at creation, step-up and self-drop carry the current late-fee step's end date as the next step's. If a live template shows it (UNKNOWN), **the customer is told** the wrong date.

### ISS-NBREC-146 · The customer profile service barely checks a refund UPI ID · Low · confirmed · step 07-customer-refund
- The customer profile service accepts any refund UPI ID with "@" and 5–100 characters. Only the customer app checks it with the provider; a new UPI ID entry must add that check.

### ISS-NBREC-148 · Orders the customer backend opens lose the CSP's mobile · Low · confirmed · step 07-customer-refund
- Orders the customer backend opens itself lose the CSP's mobile (wrong field name). If the customer profile service's own lookup fails, **the customer's** refund messages carry no number to call.

### ISS-NBREC-149 · Side doors into the return flow skip its checks · Low · confirmed · step 01-pickup-raised
- Ways into the return flow other than the Manage page skip its checks: chat prompts check nothing; the return-page link skips the customer security deposit check. The customer profile service accepts a zero customer security deposit, so a zero-deposit customer can start a pickup and a ₹0 order (`inferred`).

### ISS-NBREC-150 · The customer backend re-runs its pickup routine on the legacy pickup-created message · Low · suspected · step 01-pickup-raised
- The customer backend has a listener for the legacy pickup-created message and re-runs its pickup routine, with no check for an open pickup or its own echo. Whether the unreadable producer fires for its own pickups is UNKNOWN. A late message after a customer cancel could deactivate again (`inferred`).

### ISS-NBREC-151 · Manager Admins never hear payout pushes · Low · confirmed · step 02-pickup-assignment
- The CSP notification service picks recipients from a set event-to-role list. New-pickup and Security Deposit loss pushes reach manager and manager-plus Admins; payout, wallet deduction, top-up and carry-fee pushes skip the manager role (a code comment). A manager Admin running pickups never hears the payout.

### ISS-NBREC-155 · Wiom Hub cannot mark an awaiting-recovery Netbox lost · Low · confirmed · step 06-csp-money
- Wiom Hub offers "mark as lost" only for idle, custodied and retrieval-pending Netboxes (hard-coded); the backend list is a deploy setting with no code default. Wiom Ops can't mark an awaiting-recovery Netbox lost through the Hub. Pricing: ISS-NBREC-10.

### ISS-NBREC-158 · Asset Custody OS's copy of the recovery window is read by nothing · Low · confirmed · step 02-pickup-assignment
- The deadline lever is TAS's recovery window (a deploy setting with no code default; ISS-NBREC-237). Asset Custody OS also binds a recovery window and will not start without it, but no code reads it; it uses its separate 30-day maximum. Changing Asset Custody OS's copy does nothing, and the two can drift.

### ISS-NBREC-159 · Carry-fee and loss-settlement dates are separate settings · Low · confirmed · step 06-csp-money
- Carry-fee dates (Asset Custody OS; 1st and 16th, **code default**) and loss-settlement dates (Payment Settlement OS; no fallback) are separate settings that only comments tie.

### ISS-NBREC-163 · Four Asset Custody OS actions have no caller · Low · confirmed · step 08-after-recovery
- Four Asset Custody OS actions have no caller (internal-team recovery, late recovery, late handover, damage classification), so none happen. A wired late handover would not emit the event that closes the connection.

### ISS-NBREC-164 · Polygon's three deposit settings are read by nothing · Low · confirmed · step 07-customer-refund
- Polygon stores three per-polygon customer security deposit settings (expiry to auto-refund, expiry to show self-drop, CSP turnaround) that no logic reads. They are not levers until something reads them.

### ISS-NBREC-167 · Many status, reason and anomaly values are never written · Low · confirmed · step 08-after-recovery
- Many status, reason and anomaly values are defined but never written (lost reason `PICKUP_FAILED`, still checked by the CSP gateway and app), or written but unlisted. Rules keyed on them match nothing.

### ISS-NBREC-172 · Pickup settings and the payout are plain settings with no approval or history · Low · confirmed · step 02-pickup-assignment
- TAS's pickup timers and attempt cap, and Compensation OS's recovery payout (no code default; ₹50 only in the local-run settings file), are plain deploy settings: no approval, history or hot reload. Code comments say "SPR-registered", but TAS does not use the System Parameter Registry. A change needs a deploy and leaves no record.

### ISS-NBREC-173 · Report-unable "other" text is checked only in the CSP app · Low · confirmed · step 03-field-recovery
- For a report unable with reason "other", only the CSP app requires text of 3 or more characters. TAS takes text as optional (a comment records dropping the backend rule). The Technician App offers "other" but never sends text, so those reports reach TAS unexplained.

### ISS-NBREC-174 · Proof references are dropped on the way to the payout · Low · confirmed · step 04-photo-review
- TAS's *recovery confirmed* carries the proof reference; Asset Custody OS drops it, so every *device recovery confirmed*, which Compensation OS pays on, has empty proof. A Wiom Ops-approved task holds no proof link either; photos sit in TAS's task and attempt records, which all point at the latest pair (ISS-NBREC-253). Photos stored before a 2026 bucket switch fail to show in Wiom Hub, which signs the old bucket name. Only the custody scan keeps a photo link, optional and unchecked. Read proof from TAS.

### ISS-NBREC-176 · A closed pickup vanishes early and every cancel reads alike · Low · confirmed · step 02-pickup-assignment
- TAS keeps a closed pickup on the CSP's home feed for 30 days (**code default**), counted from its last attention time, which assignment, report-unable, confirmation and closes do not move. So an old pickup vanishes on closing. Rescue, supersede and report unable all read "Pickup cancelled": the CSP never sees why. (A third label waits for an exit cancel no code sends, ISS-NBREC-36.)

### ISS-NBREC-178 · The Technician App has no surface for an overdue delegated pickup · Low · confirmed · step 02-pickup-assignment
- The Technician App has no surface for an overdue delegated pickup never started. The CSP gateway's feed labels it delegated overdue; the detail reads TAS's raw flag and maps that state to an unknown surface with no start, photo or report-unable action. With TAS's scheduler flag on, these pickups strand (ISS-NBREC-247).

### ISS-NBREC-179 · No server record ties a masked call to a pickup · Low · confirmed · step 03-field-recovery
- The CSP app sends a call context with each masked call, but the CSP gateway passes on only the connection, and IVR gets only the number and caller's user id. No server record ties a call to a pickup. The app's call-tapped analytics event carries the pickup, so taps per pickup are countable.

### ISS-NBREC-185 · A pickup's place is often blank for the CSP · Low · confirmed · step 02-pickup-assignment
- A pickup's place is often blank for the CSP. TAS stores the zone id or "UNKNOWN"; the CSP gateway names only all-digit zones and the CSP app hides the rest. On the pickup group's list the place is always blank, so place search matches nothing (detail fallback: ISS-NBREC-217).

### ISS-NBREC-187 · Recovering a Netbox can cut ordering room · Low · confirmed · step 08-after-recovery
- A recovered Netbox counts as free CSP stock; at the free-stock threshold per type (a deploy setting with no code default) the CSP enters the hoarding ordering path. So recovering can cut ordering room (`inferred` pull toward delay).

### ISS-NBREC-197 · Cross-CSP custody-scan flags are reviewed by nobody · Low · confirmed · step 03-field-recovery
- When a custody scan finds a Netbox bound to another CSP, Asset Custody OS saves a review flag with a support reference and emits a cross-CSP event; **the CSP sees** the reference and a prompt to contact support. No code reads either. **Nobody** reviews these flags: no queue, no alert, no lookup screen.

### ISS-NBREC-198 · The reward line has two sources · Low · confirmed · step 02-pickup-assignment
- The CSP gateway shows the recovery payout from two sources. The task reads Compensation OS, falling back silently to a hard-coded ₹50 (**code default**). The Netbox detail asks only for lost Netboxes yet shows the reward only while awaiting recovery, so it always shows ₹50. Compensation OS pays its deploy setting, which has no code default.

### ISS-NBREC-199 · The payout shows under two rules · Low · confirmed · step 02-pickup-assignment
- The CSP gateway shows the payout under two rules. The task view shows it only while TAS marks the task the CSP's to act on, before the deadline. The Netbox detail otherwise falls back to a hard-coded 30 days from recovery start. The two views can disagree for one Netbox.

### ISS-NBREC-200 · Support Resolution's blocked-customer branches never run · Low · confirmed · step 01-pickup-raised
- Support Resolution sets every service request's customer-access state to enabled at intake (a code comment says version one defaults to enabled), so its blocked-customer branches never run. A request can raise a CSP service task while that customer's pickup is open (`inferred`).

### ISS-NBREC-201 · A hung customer lookup can outlast the app's wait · Low · confirmed · step 03-field-recovery
- Before committing a recovery confirmation, TAS looks up the customer with two synchronous calls inside the transaction, with no time limit, so a hung lookup can outlast the CSP app's wait (`inferred`). The app shows success on any answer but 403 or 409, so **the CSP sees** success whether or not TAS commits.

### ISS-NBREC-206 · Asset Custody OS's connection-deactivated flag is not connection state · Low · confirmed · step 08-after-recovery
- Asset Custody OS sets its own "connection deactivated" flag at recovery while Connection Lifecycle OS holds the connection pending (ISS-NBREC-07), so close-on-reconfirm does nothing. Don't read the flag as connection state.

### ISS-NBREC-210 · An acknowledgement records no actor and no time · Low · confirmed · step 02-pickup-assignment
- An acknowledgement records no actor and no task-level time: TAS keeps only an attention-log row with a fixed "CSP acknowledge" trigger, and the event has no subscriber. Start, resolve and assign all acknowledge, so nobody can tell which member acknowledged, or how. "Acknowledged by" needs a new field. Siblings: ISS-NBREC-113, ISS-NBREC-218.

### ISS-NBREC-217 · A failed address lookup shows the zone in the address slot · Low · confirmed · step 02-pickup-assignment
- When TAS's address lookup fails at creation, **the CSP sees** the locality (raw zone id or "UNKNOWN") in the address slot, also used for map search. TAS never refreshes the address. The CSP must call the customer to find the place (`inferred`). Extends ISS-NBREC-185.

### ISS-NBREC-221 · Approvals emit only recovery confirmed · Low · confirmed · step 04-photo-review
- **TAS emits** *candidate completed* only on closures Asset Custody OS drives (warehouse return, custody scan). Wiom Ops approvals and in-task scans emit only *recovery confirmed*, method CSP pickup. An approval's *recovery confirmed* carries no causation id and no proof reference; the "manual-override-" causation id sits on its *verification approved*. Find approvals by that join or the empty proof. Nothing subscribes to *candidate completed* yet (ISS-NBREC-153). Key completion on *recovery confirmed*, the one event every completion emits.

### ISS-NBREC-229 · No legacy record names who closed it as picked · Low · confirmed · step 07-customer-refund
- No legacy record names who closed it as picked (`ROUTER_PICKED`), the refund-releasing close; a Kapture close stores one fixed system id, so none traces to anyone in the Wiom CX team.

### ISS-NBREC-233 · The delegate list offers Admins, whose pickups then read as someone else's · Low · confirmed · step 02-pickup-assignment
- The delegate list offers every active member, Admins included. In the CSP app "self" means held by the CSP, so a pickup named to an Admin reads as someone else's, even to that Admin; only the overflow "resolve" starts it. TAS lets any member act (ISS-NBREC-63): a hidden path, not a dead end.

### ISS-NBREC-234 · Wiom Hub shows a stuck approved pickup as done · Low · confirmed · step 04-photo-review
- Wiom Hub shows a verifier-approved, never-completed pickup (ISS-NBREC-02) as approved, since its filter and labels omit review states, and offers Approve and Reject only on a pending verdict. **The Wiom Ops user sees** a stuck pickup that reads as done, with no action; nobody picks these up. ISS-NBREC-103 covers the CSP side.

### ISS-NBREC-237 · TAS's pickup settings have no code default · Low · confirmed · step 02-pickup-assignment
- TAS's pickup settings (window, badge thresholds, auto-close, photo-attempt cap, verdict timeout) bind to deploy settings with no code default; the in-code values (7 days, 120 h, 168 h, 48 h, 2 attempts, 48 h) never apply; unset, TAS does not start. Quote them as deploy settings with no code default, not as the in-code values.

### ISS-NBREC-238 · Naming a member moves no state · Low · confirmed · step 02-pickup-assignment
- Naming a member moves no state in TAS (a code comment records this); only an acknowledgement moves pending to under way. The CSP app acknowledges only when its copy reads pending, so re-naming or taking back leaves a pickup pending ("delegated, not started"). Under way starts at acknowledgement, not naming. Related: ISS-NBREC-210, ISS-NBREC-211.

### ISS-NBREC-239 · The new-pickup push carries no deadline and respects Do Not Disturb · Low · confirmed · step 02-pickup-assignment
- The new-pickup push carries the recovery start but no deadline and, unlike the restore push, does not bypass Do Not Disturb. A CSP on Do Not Disturb may not hear of a new pickup until opening the app (whether CleverTap honours the flag is UNKNOWN).

### ISS-NBREC-242 · A stale stored window can land a rescue active · Low · suspected · step 05-pickup-called-off
- When Renewal Validator reports no open window, Connection Lifecycle OS still falls back to its stored window end, though the handler's comment limits the fallback to Renewal Validator failure. Renewal Validator returns one empty answer for both. A stale future window lands the rescue active while Renewal Validator says none is open. Opposite of ISS-NBREC-108.

### ISS-NBREC-246 · Every recovery payout is booked as a return · Low · confirmed · step 06-csp-money
- Payment Settlement OS books every recovery payout as a return (`RECOVERY_RETURN`): Compensation OS never sends the pickup method value it expects. No money record tells pickup from return; the CSP app shows all as pickups. Count payouts by method (ISS-NBREC-13, ISS-NBREC-20) through Asset Custody OS.

### ISS-NBREC-262 · A pickup waiting for a photo verdict can show the install task's claim line · Low · confirmed · step 04-photo-review
- The CSP gateway's older home feed (the one the Technician App reads, and the CSP app's fallback for its pickup list) builds each pickup card with a branch meant for install proofs: whenever the card's photo status reads pending it replaces the pickup's reason line with the install line "Claim ₹{amount}" and leaves the amount blank, because the amount lookup runs for install tasks only (`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:571-597,690-703`). The CSP app prints the template with the placeholder unreplaced (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/feed/TaskCard.kt:551-554`); the Technician App's label files carry no such key. The newer feed groups pickups and builds members without this branch (`HomeFeedService.java:734,792-820`). Display only; no money moves.

### ISS-NBREC-263 · A failed mark as lost tells the CSP nothing · Low · confirmed · step 06-csp-money
- The CSP app's mark-as-lost sheet reads only whether the call is in flight; a refusal sets a failure the sheet is never given, so the spinner stops and the sheet stays open with no message (`wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/DeviceDetailScreen.kt:447-470`; `.../viewmodel/NetBoxViewModel.kt:2025-2069`). The full-screen condition report drops a failure the same way (`.../ui/ConditionReportScreen.kt:89-116`). The CSP cannot tell an unrecorded loss from a slow one; nothing is charged when the call fails.

### ISS-NBREC-265 · A Wiom Ops loss records no earlier state, so a found Netbox returns to IDLE · Low · confirmed · step 06-csp-money
- Wiom Hub's mark lost writes no earlier state (`csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/application/impl/CustodyStateServiceImpl.java:1474-1561`); the CSP's own mark as lost and the hand-back sweep do (`:247,638`). A custody scan or the self-revert restores the recorded earlier state, or IDLE when there is none (`:1583,2475`). So a CUSTODIED Netbox that Wiom Ops marked lost comes back IDLE, and a carry-fee spell opens on it (`:1608-1612`) under IDLE's rules rather than CUSTODIED's allowance.

### ISS-NBREC-266 · The pickup overflow's "Resolve ticket" shows under photo review and after closure, and only fails · Low · confirmed · step 03-field-recovery
- The CSP app shows the overflow item on a pickup in every display state except resolved and spent photo tries (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:449-458,697-714`). Its handler sends an acknowledge unless the task's reason code reads acknowledged or photo-rejected, whatever the state (`.../viewmodel/HomeViewModel.kt:3236-3245`). Under photo review (reason photos uploaded) or on a CANCELLED or FAILED task, TAS refuses it, since it acknowledges only from PENDING_PICKUP (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:60-66`), and the CSP sees "Acknowledgment failed, try again", which no retry can fix. Nothing moves.

### ISS-NBREC-268 · No Wiom record stores which report-unable reason a CSP chose · Low · confirmed · step 03-field-recovery
- The CSP app sends one of five reason codes, and free text only for "other" (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/netbox_recovery/ReportUnableSheet.kt:270-277`); the CSP gateway forwards the body (`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/controller/NbrecController.java:80-88`). TAS stores the free text as the task's cancellation note and its own fixed reason (CSP reported unable), and writes the chosen code to one log line only (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/netbox_recovery/application/impl/CandidateCommandServiceImpl.java:161-181`); the cancelled event carries the fixed reason and the note. The only other copy is the CSP app's analytics event to the push provider (`.../viewmodel/HomeViewModel.kt:4300-4309`). So no Wiom record can count report unable by reason (customer unreachable, customer refused, address not found, Netbox damaged, other); a design that needs that split has to start storing it.

### ISS-NBREC-269 · The pickup cohort's "Deducted" tab labels each charged Netbox as upcoming · Low · confirmed · step 06-csp-money
- On the CSP app's Netbox pickup list, the CSP gateway gives the already-charged tab the upcoming row label, so each Path B Netbox already taken from the Security Deposit reads "{amt} upcoming" (`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/netbox/service/NetboxFacadeService.java:1681-1684`; the app prefers the server's label, `wiom-csp-app/feature/netbox/src/main/java/com/wiom/csp/feature/netbox/ui/CohortListScreen.kt:288-290`). The missing-Netbox list's charged tab sends no label and reads "{amt} charged so far". Display only.
