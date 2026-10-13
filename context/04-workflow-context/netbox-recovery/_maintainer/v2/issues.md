# Netbox Recovery (NBREC): known issues

**Status:** DRAFT

## How to read this file

This catalog organizes 229 known issues (ISS-NBREC-01 to 235; six ids were withdrawn on verification) in the Netbox Recovery workflow by **stage**: the point in the lifecycle where the issue occurs (01-start through 08-after-recovery). Each entry names the issue, its status, and a multi-paragraph explanation covering the symptom, how it happens in the code, why it matters, and what to watch for in any design change.

The entry headings use four labels:
- **Type** (BUG, DORMANT, DISPLAY-MISMATCH, CONFLICT, DATA-INTEGRITY, TRUST): categorizes the kind of defect.
- **Stage** (e.g., `03-field-recovery`): where the issue materializes.
- **Status** (CONFIRMED-IN-CODE, NEEDS-PROD-DATA): whether the issue is visible in source or requires production logs to confirm.
- **LANDMINE** marker: authorisation or trust gaps, money moved wrongly, and data-integrity defects. A solution must not rely on it or widen its exposure; judge a change by the exposure it adds, not by whether it touches the same code.

**Finding an issue:** S1 and S2 issues are `###` headings; S3 issues are rows of the table at the end (`| ISS-NBREC-nn |`). Search for the bare id (`ISS-NBREC-nn `), not for a heading, or S3 issues are missed.

## S1

### ISS-NBREC-01 · Recovery and pickup timers may not run in production · DORMANT · S1 · NEEDS-PROD-DATA · 06-csp-money
- **Symptom:** An unrecovered Netbox can sit indefinitely — no escalation to urgent or overdue, no automatic loss outcome, no charge collected.
- **Mechanism:** A scheduler flag gates every recovery and pickup timer; the in-repo prod config sets it false in both TAS and Asset Custody OS (their code defaults differ). An external scheduler is confirmed for carry-fee accrual (a code comment citing about 84 prod calls in 30 days); whether it, or anything, also calls the customer-recovery-timeout sweep is UNKNOWN.
- **Consequence:** Wiom may never collect the non-recovery charge, and the CSP app's urgency cues may never appear.
- **Interaction risk:** A deliberate rollout gate (a prod config comment: enable once the dispatcher target and role exist), not a ban. Do not assume it is on. Turning it on is a legitimate option; it needs a backfill for open pickups in TAS (ISS-NBREC-207) and a plan for Asset Custody's one-time sweep of every overdue Netbox (ISS-NBREC-34).

### ISS-NBREC-02 · An approved recovery photo can leave the pickup task stuck forever · BUG · S1 · CONFIRMED-IN-CODE · 04-proof-verification   [LANDMINE]
- **Symptom:** A CSP whose recovery photo is approved sees the Netbox marked verified, but the pickup task never completes, and no in-app action is left to finish it. In Wiom Hub the same task shows a green "Approved" chip and offers no action (ISS-NBREC-234).
- **Mechanism:** Approval only records the verification outcome; nothing carries the task to completion, and every CSP app exit and the Wiom Ops override assume a different task state.
- **Consequence:** The task can stall indefinitely or later convert to a loss charge with no recovery payout, despite approved proof.
- **Interaction risk:** Do not treat photo approval as completion. A fix must also notify Asset Custody OS and clear every app exit built on the assumption that approval is terminal.

### ISS-NBREC-03 · A final rejection leaves a CSP holding the Netbox with no way to prove it · BUG · S1 · CONFIRMED-IN-CODE · 04-proof-verification   [LANDMINE]
- **Symptom:** After a final photo rejection, a CSP who still has the Netbox has no in-app action left that proves it.
- **Mechanism:** In the CSP app the task's main doors stop offering the scan at the first rejection: after a retry rejection they open the photo wizard (ISS-NBREC-203). At the final rejection the photo exits are hidden too, and the attempts-used block also stops the scan, though a scan uses no photo attempt.
- **Consequence:** The CSP's remaining paths are a self-report that charges them immediately, an unrelated custody check, or an eventual automatic charge; nobody at Wiom is told.
- **Interaction risk:** Do not leave a CSP who has the Netbox with only paths that force a charge. Any Wiom follow-up on a final rejection needs a real recipient, not a log line.

### ISS-NBREC-05 · "Wiom will handle it" on an unable-to-recover report is an immediate loss and ₹200 due · DISPLAY-MISMATCH · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** The warning shown before reporting a Netbox unrecoverable says Wiom will take over; instead the Netbox is lost at once and a ₹200 due is created, whatever reason the CSP gives, collected after the cool-off on the next cadence date if the CSP Security Deposit covers it.
- **Mechanism:** The report cancels the pickup task and moves the Netbox straight to a loss outcome; no follow-up task or person is assigned.
- **Consequence:** CSPs are charged for outcomes outside their control, including customer-caused ones, while believing Wiom will act.
- **Interaction risk:** Do not describe today's report-unable as a handoff. A design that makes it one must change the charge path and add the receiving state and owner, not only the copy.

### ISS-NBREC-06 · A bind to a live connection cancels the pickup but leaves the loss clock running · BUG · S1 · NEEDS-PROD-DATA · 05-reversal   [LANDMINE]
- **Symptom:** A Netbox already bound to a new live connection can still be charged as unrecovered weeks later.
- **Mechanism:** The bind cancels the pickup task but never clears the Netbox's recovery-pending state or its timer; only a completed reinstall does.
- **Consequence:** A CSP can be charged ₹200 for a Netbox effectively back in use, reversed only if the reinstall finishes before the window runs out.
- **Interaction risk:** Do not treat a cancelled pickup, or a new bind, as proof a Netbox left recovery-pending. Any fix must pause or exclude a bound Netbox from the loss sweep.

### ISS-NBREC-07 · A recovered connection can stay open and be revived by a later recharge · BUG · S1 · CONFIRMED-IN-CODE · 08-after-recovery
- **Symptom:** After a normal recovery the connection stays pending deactivation until a warehouse return of the same Netbox, and never closes if the Netbox is redeployed first; a recharge meanwhile silently reactivates service with no Netbox assigned.
- **Mechanism:** accidental — the finalising timer was removed on purpose, and the code comment names an inbound completion signal as its replacement, but nothing produces that signal. Asset Custody's own 'connection deactivated' flag says closed meanwhile (ISS-NBREC-206).
- **Consequence:** A revived connection runs with no Netbox behind it; a later, unrelated Netbox return then force-closes whatever connection it has since become.
- **Interaction risk:** Do not assume a recovered connection is closed, or that a revived one has a Netbox. A finaliser design must also stop the recharge and warehouse-return paths from acting on it.

### ISS-NBREC-09 · Accepting a self-drop pays the CSP nothing and leaves the pickup task open until a warehouse return · BUG · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A CSP who accepts a Netbox self-drop through this flow gets no payout, their pickup task stays open until the Netbox reaches the warehouse, and a standing loss charge on the Netbox is not reversed. The Netbox detail "brought back" button ends here too (ISS-NBREC-44, variant b).
- **Mechanism:** This path moves custody without raising the signal the payout and task-close both depend on, and it fails outright for a Netbox still deployed at the customer's home.
- **Consequence:** A legitimate recovery earns nothing; the task stays open until the later warehouse return, which completes it as `RETURNED_TO_WAREHOUSE` with ₹0 and shows the CSP "रिकवरी पूरी हुई / डिवाइस वापस आ गया" (recovery complete / device returned). No Compensation row or push is written. An existing loss charge survives the Netbox's return.
- **Interaction risk:** Do not treat this as a recovery confirmation. Any design that routes self-drops through it must also trigger the payout, close the task, and reverse any standing loss charge.

### ISS-NBREC-10 · A CSP-declared loss is priced as if the Netbox were never recovering · BUG · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A CSP can be charged the full age-based replacement price, well above the flat non-recovery charge, for a Netbox that was still mid-recovery, and the pickup task stays open.
- **Mechanism:** The declaration records a generic loss reason that pricing cannot distinguish from any other loss, and nothing checks that the declaring CSP is the Netbox's current custodian.
- **Consequence:** The CSP pays a larger amount from wallet and future earnings instead of the lower flat charge; it can land on a CSP who no longer holds the Netbox.
- **Interaction risk:** Pricing must branch on whether the Netbox was mid-recovery, not only on the loss reason, and any such declaration must verify the declaring CSP against the custody record.

### ISS-NBREC-11 · Reopening a wrongly-lost Netbox for recovery can charge the CSP twice · BUG · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** When a lost Netbox is reclassified back into recovery, the earlier charge is never reversed; if the new attempt also fails, the CSP pays the same charge a second time.
- **Mechanism:** The reclassification re-raises the pickup task but requests no reversal of the first charge, and schedules no loss timer of its own for the new attempt.
- **Consequence:** A CSP can be charged twice for one Netbox, with the first charge permanently unreversed and the second outcome delayed or never arriving.
- **Interaction risk:** Any path out of a loss outcome must reverse its matching charge; any path back into recovery must schedule its own timer rather than relying on an existing one.

### ISS-NBREC-12 · A warehouse return never reverses an earlier loss charge · BUG · S1 · CONFIRMED-IN-CODE · 08-after-recovery   [LANDMINE]
- **Symptom:** A CSP already charged for a lost Netbox keeps paying that charge even after the Netbox is physically returned to the warehouse.
- **Mechanism:** The warehouse return updates custody and closes the loss record, but nothing in that path reverses the matching charge.
- **Consequence:** A CSP who returns the Netbox themselves still pays for having lost it, with no system path to correct it.
- **Interaction risk:** The fix belongs in the return path, which must reverse the standing charge. Do not work around it by refusing returns — the warehouse is meant to accept every Netbox regardless of state.

### ISS-NBREC-13 · A third-party warehouse return still pays the CSP a recovery reward · BUG · S1 · CONFIRMED-IN-CODE · 08-after-recovery   [LANDMINE]
- **Symptom:** When a third-party logistics return brings back a Netbox that was mid-recovery, the CSP is paid the recovery reward as if they had recovered it, while the record separately shows it as lost to them.
- **Mechanism:** The payout path checks only the Netbox's prior state, not who actually returned it, even though the system separately flags this exact case as an anomaly.
- **Consequence:** Wiom pays a reward for work the CSP did not do, and CSP recovery performance reads as overstated in the record.
- **Interaction risk:** Payout eligibility must gate on who returned the Netbox, not on its prior state alone. Do not treat this reward, or the flagged state, as proof of a CSP recovery.

### ISS-NBREC-14 · An unrecorded Netbox type makes a loss free; a missing install date prices it wrong · BUG · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A lost Netbox with no recorded type is never charged at all; one with no recorded install date is priced as if brand new, which can be the costliest band.
- **Mechanism:** Pricing silently skips an unrecognised type with no retry or review queue, and treats a missing or invalid install date as age zero.
- **Consequence:** Wiom absorbs some losses for free; some CSPs are charged the top rate for what may be an old Netbox, with no age shown to dispute it.
- **Interaction risk:** Do not assume every loss produces a charge, or that an age-based charge reflects the Netbox's real age. A reversal design must not assume a charge exists to reverse.

### ISS-NBREC-15 · The same loss charge refunds differently depending on how the Netbox comes back · CONFLICT · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A CSP who finds a lost Netbox by scanning it ends up with less spendable wallet money than one whose Netbox comes back by a rescue or reinstall, for the same original charge.
- **Mechanism:** Two separate routes reverse the same charge; only one of them sweeps other outstanding amounts first before crediting the wallet, and it leaves no separate reversal record.
- **Consequence:** CSPs receive inconsistent refunds for economically identical outcomes, and one route leaves nothing to audit.
- **Interaction risk:** Any change to how a loss charge is reversed must change both routes together, and must name which route it is changing.

### ISS-NBREC-16 · The wrong-charge refund can pick the wrong record and pay out twice · DATA-INTEGRITY · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A CSP's loss charge can be refunded twice; a refund meant for an unrelated kind of charge can be paid out by mistake; after certain sequences the money can land on the wrong CSP.
- **Mechanism:** The refund lookup selects only the newest matching record for a Netbox, with no check on which CSP it belongs to, what kind of charge it was, or whether it was already a refund itself.
- **Consequence:** Duplicate payouts, refunds misattributed to the wrong kind of charge, and older unreversed charges left untouched while newer ones are refunded instead.
- **Interaction risk:** Any refund lookup must filter by CSP and charge type and exclude prior refunds. Do not treat a settled record as proof it is a debit still owed. The CSP app already invites this route: the Netbox tab's pickup list asks CSPs to bring Netboxes back before a deduction, and the pickup-failed deduction breakdown says scanning a brought-back Netbox refunds the deducted deposit (stage 6). A change to the route or its copy has to cover both surfaces.

### ISS-NBREC-18 · Any CSP can act on another CSP's pickup and confirm recoveries with no proof · TRUST · S1 · CONFIRMED-IN-CODE · 03-field-recovery   [LANDMINE]
- **Symptom:** A CSP who knows another CSP's identifier and task can acknowledge, submit proof, report unable or confirm recovery on that CSP's pickup — causing a wrongful charge or payout on either side.
- **Mechanism:** One access path takes the acting CSP's identity from the request itself rather than the verified session, and the task system performs no comparison at all.
- **Consequence:** One CSP can charge another ₹200 and mark their Netbox lost, or close a pickup and collect the recovery payout with nothing actually returned.
- **Interaction risk:** Never treat a confirmed recovery, or an identifier taken from a request, as proof of who acted or that a Netbox was returned. Any new command must take identity only from the verified session.

### ISS-NBREC-19 · The recovery system's permission checks do not run · TRUST · S1 · CONFIRMED-IN-CODE · 02-pickup-assignment   [LANDMINE]
- **Symptom:** Nothing distinguishes a legitimate CSP caller from any caller presenting a well-formed but unverified credential, across every recovery command and inbound event.
- **Mechanism:** The permission check and its verification step are both disabled; only a credential's shape is checked, never its validity.
- **Consequence:** A caller that reaches these services directly, bypassing the verified front door, can confirm recoveries, report CSPs unable, reassign tasks or inject custody changes with no real identity behind any of it.
- **Interaction risk:** Do not treat the named permission checks as access control in any design. Real enforcement exists only at the verified front door, so any new capability must be reached and checked there.

### ISS-NBREC-20 · A recovery confirmation trusts whatever CSP and method the caller names · TRUST · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A recovery payout can be credited to a CSP that never held the Netbox, or an internal-team recovery can be relabelled as a paid CSP recovery.
- **Mechanism:** The confirming CSP identifier and recovery method both come from the caller's own request, with no comparison against the Netbox's actual custody record.
- **Consequence:** The payout can go to the wrong CSP, including a blank identifier, and an internal recovery can earn a payout it should not.
- **Interaction risk:** Never treat the identifier or method on a recovery confirmation as verified. Any new caller must check the identifier against custody and restrict which methods it is allowed to claim.

### ISS-NBREC-21 · Accepting a self-drop has no ownership check and can seize another CSP's Netbox · TRUST · S1 · CONFIRMED-IN-CODE · 03-field-recovery   [LANDMINE]
- **Symptom:** Any CSP who knows a Netbox's identifier can pull another CSP's lost, written-off or mid-recovery Netbox into their own return flow, with no way to cancel it afterward.
- **Mechanism:** This action takes the acting CSP's identity from the verified session but never compares it against the Netbox's actual custodian before acting.
- **Consequence:** Records attribute the action to the wrong CSP; the original holder's standing loss charge is neither reversed nor corrected, and the prior state is misreported.
- **Interaction risk:** Never use this action as evidence the Netbox "came back from the customer" for payout or charge-reversal purposes. Any new action on a Netbox must compare the caller against its custody record first.

### ISS-NBREC-22 · A call-connection fallback hands any CSP a customer's real phone number · TRUST · S1 · CONFIRMED-IN-CODE · 03-field-recovery   [LANDMINE]
- **Symptom:** Any authenticated CSP can look up and be connected to a customer's real phone number, including for a connection they do not service.
- **Mechanism:** The fallback path checks that the caller holds a valid CSP session, but never that the CSP is assigned to that specific connection.
- **Consequence:** Customer phone numbers are exposed beyond their serving CSP; the masking this path is meant to provide does not hold.
- **Interaction risk:** Never describe contact in this workflow as masked without qualifying it. Any new contact surface must check that the calling CSP is actually assigned to the connection before resolving a number.

### ISS-NBREC-23 · A fixed payout cap permanently blocks larger customer refunds · BUG · S1 · NEEDS-PROD-DATA · 07-customer-refund
- **Symptom:** A customer whose net refund exceeds a fixed cap, or is zero or negative, can never be paid through this path — every attempt is refused the same way, including on retry.
- **Mechanism:** The cap and the zero-or-below rejection are both hard limits with no split-payment alternative.
- **Consequence:** The customer is stuck with no path to payment; paired with a related gap, no record even shows the attempt failed.
- **Interaction risk:** Any change to deposit amounts or charges must check the resulting refund stays payable under this cap, or add a split-payment path alongside it.

### ISS-NBREC-24 · A failed refund leaves no record, and a resubmitted bank detail is silently dropped · BUG · S1 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** When a refund attempt fails, nothing shows that it failed or why; on the add-bank-detail path, the customer is told a refund is coming to the detail they just gave, but it is discarded and the request still fails.
- **Mechanism:** The failure write happens inside the same step as the failed attempt, so it rolls back with it; a customer-facing message is sent outside that step and survives regardless.
- **Consequence:** Failed refunds are invisible to reconciliation, and customers must resubmit their bank detail with no record that they already tried.
- **Interaction risk:** Any retry or reconciliation design must move the failure record outside the step that rolls back. Do not treat a sent customer message as proof anything was saved.

### ISS-NBREC-25 · Re-running a refund can knock a paid order back to processing or strand a failed one · BUG · S1 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** Re-triggering the refund step on an already-paid order shows it as processing again and re-sends the customer a "refund on its way" message with nothing new happening; a refund rejected at the payment gateway can never be retried.
- **Mechanism:** The step has no status check before running, and the safeguard against sending money twice also blocks a genuine retry of a failed attempt.
- **Consequence:** A paid refund's status is confusingly overwritten, and a gateway-rejected refund has no way forward; money is not paid twice.
- **Interaction risk:** Do not treat an in-progress status as proof a payout is active at the gateway. Any retry design needs a fresh attempt path, not a replay of the same one.

### ISS-NBREC-26 · A later recharge can cancel a refund that was already owed · BUG · S1 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** A customer whose Netbox was already collected, but who had not yet given a bank detail, loses that refund entirely if they recharge before submitting it; nobody tells them or Wiom Ops.
- **Mechanism:** Recharge closes the refund order outright regardless of its stage, including a stage that was only waiting on one missing detail.
- **Consequence:** An already-earned refund is forfeited with no warning and no recovery path.
- **Interaction risk:** Do not treat a closed refund order as "not owed." Any change to the recharge-closes-order rule must protect an order that was only waiting on one detail.

### ISS-NBREC-27 · The recovery completion route to the customer refund may have no caller at all · DORMANT · S1 · NEEDS-PROD-DATA · 07-customer-refund
- **Symptom:** A Netbox recovered purely through this workflow may never trigger the customer's refund, removal from active records, or archival — only a separate legacy closing path is confirmed to do so.
- **Mechanism:** producer side deliberate (a TAS comment says the custody-path emission exists to give a refund system an addressee); subscriber never wired; consumer intent unknown. The dedicated completion route mirrors TAS's customer-addressed recovery event exactly, but no confirmed caller reaches it. It frees the Netbox in the remote system, revokes the mandate, sets the customer REMOVED, removes the plan link and schedules archival, then updates the refund order best-effort, swallowing any failure. It does not close the legacy record or its task (ISS-NBREC-75), drops the CSP, method and confirmation time, and has no event dedupe.
- **Consequence:** If nothing calls it in production, customers recovered only through this workflow are never refunded or marked closed.
- **Interaction risk:** Do not assume a recovery confirmation reaches the customer refund step. Treat the legacy closing path as the only confirmed trigger until this is settled. TAS's customer-addressed recovery event carries the customer id on three paths: (1) in-task scan: emitted before custody validates (ISS-NBREC-38), and custody's later confirmation causes no second emission; (2) custody scan and (3) warehouse return: emitted after custody acts. Custody's own recovery event carries the last connection id, not a customer id. The QA routing config sends the TAS event only to Asset Custody, which rejects it after the fact (ISS-NBREC-45). A refund consumer needs its own event type or a filtered subscription, a post-custody emission on the in-task path, and dedupe.

### ISS-NBREC-28 · A failed lookup during pickup-closing silently skips the customer's refund · BUG · S1 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** A customer whose Netbox was physically collected can get no refund, stay marked active and never be archived, whenever a routine lookup made while closing their record fails — including on a transient failure.
- **Mechanism:** The closing step returns early on any unsuccessful lookup, even though the refund itself does not depend on that lookup's result; nothing retries.
- **Consequence:** A straightforward collection can leave the customer unrefunded with no automatic recovery.
- **Interaction risk:** Do not gate the refund on this lookup, and do not treat a "picked up" closing record as proof a refund was triggered.

### ISS-NBREC-29 · A bulk record-close marks pickups "picked" with no refund · BUG · S1 · NEEDS-PROD-DATA · 08-after-recovery   [LANDMINE]
- **Symptom:** A bulk close marks open pickups "picked" with no Netbox release, refund or status change.
- **Mechanism:** The bulk-close path updates only the legacy record; it never sends the signal that starts refund handling.
- **Consequence:** The customer stays active and unrefunded while the record says the Netbox came back.
- **Interaction risk:** Must not treat a "picked" legacy record alone as proof of recovery or of a refund. A second, admin-run bulk close also writes "picked" (ISS-NBREC-215). This queue-driven close carries no bulk-cleanup stamp or distinguishing updater; detect it as picked with no customer removal or refund-order movement.

### ISS-NBREC-30 · R15 and R25 silently undo a customer's self-drop choice · BUG · S1 · CONFIRMED-IN-CODE · 07-customer-refund   [LANDMINE]
- **Symptom:** A customer who chose self-drop is silently switched back to CSP pickup, and the pickup charge returns.
- **Mechanism:** A lapse-timed check resets the choice without checking whether the customer already dropped the Netbox off.
- **Consequence:** The refund shrinks by the pickup charge with no explanation; an in-progress payout can mismatch.
- **Interaction risk:** Must not let a system check overwrite the customer's last choice or a payout already sent.

### ISS-NBREC-31 · A customer with no name gets a pickup but no refund order · BUG · S1 · CONFIRMED-IN-CODE · 07-customer-refund   [LANDMINE]
- **Symptom:** A customer with no name on file gets the Netbox picked up and deactivated, but never refunded.
- **Mechanism:** Order creation rejects a blank name; the failure is only logged, so pickup and deactivation proceed anyway.
- **Consequence:** The deposit is never refunded; the app wrongly tells the customer their UPI ID is invalid.
- **Interaction risk:** Must not read a missing order, or an "invalid UPI" message, as proof of a bad UPI ID.

### ISS-NBREC-32 · The pickup is sent before the refund order is built, so a failure strands the refund · DATA-INTEGRITY · S1 · CONFIRMED-IN-CODE · 07-customer-refund   [LANDMINE]
- **Symptom:** The Netbox pickup and deactivation go out, then building the refund order fails, leaving no refund trail.
- **Mechanism:** The pickup fires before the order is built; a later lookup failure cannot undo the pickup already sent.
- **Consequence:** The deposit is never refunded, and each retry resends the pickup before failing again.
- **Interaction risk:** Must not assume a pickup or deactivation implies a refund order exists.

### ISS-NBREC-33 · A Hub-approved customer exit archives a customer who still holds the Netbox · BUG · S1 · CONFIRMED-IN-CODE · 08-after-recovery   [LANDMINE]
- **Symptom:** A Hub-approved customer exit archives the customer; the legacy system marks the Netbox free, nothing else changes.
- **Mechanism:** Exit approval skips the collected-Netbox check and raises no deactivation or pickup, only renaming the archived record.
- **Consequence:** The deposit is never refunded, and the platform's own Netbox record disagrees with the legacy flag.
- **Interaction risk:** Must not treat exit approval, or the legacy "free" flag, as evidence of a real recovery.

### ISS-NBREC-52 · An exiting CSP gets its full deposit back with an open due unpaid · BUG · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A CSP exiting with a small unrecovered-Netbox charge still open gets the full Security Deposit back.
- **Mechanism:** Exit collection skips a mid-exit CSP, and the refund is read from a ledger that excludes that charge.
- **Consequence:** Wiom loses the charge for good; exit can close clean though money is still owed.
- **Interaction risk:** Must not treat the exit residual, or a clean exit, as the full picture of what a CSP owes.

### ISS-NBREC-69 · Per-customer refund-duplicate guards are disabled, so a customer can be refunded twice · DORMANT · S1 · NEEDS-PROD-DATA · 07-customer-refund   [LANDMINE]
- **Symptom:** The same customer's Netbox deposit can be refunded a second time.
- **Mechanism:** The only duplicate check is per order, not per customer; closing and reopening an order gives a fresh order the full deposit again.
- **Consequence:** Wiom pays the same customer's deposit twice, up to the payout cap each time.
- **Interaction risk:** Must not assume one payout check prevents paying the same customer twice; it only blocks repeating one order.

### ISS-NBREC-79 · A failed internal signal drops a warehouse return, so a returned Netbox can be marked lost · BUG · S1 · CONFIRMED-IN-CODE · 08-after-recovery   [LANDMINE]
- **Symptom:** A Netbox already back in the warehouse is still marked lost, and the CSP is charged for it.
- **Mechanism:** The signal confirming a warehouse return is only logged on failure, never retried; custody never learns it came back.
- **Consequence:** The non-recovery charge stands and carry fee keeps accruing on a Netbox that was actually returned. The connection stays pending deactivation, because only the dropped step sends the deactivation signal. A Netbox dropped while awaiting hand-back (the normal agent collection) stays there until the retrieval timeout marks it lost and prices it at the age-band rate, not ₹200.
- **Interaction risk:** Must not treat unconfirmed custody state as proof of whether the warehouse received a Netbox.

### ISS-NBREC-83 · R15 ignores holds and treats lookup errors as nonpayment · BUG · S1 · CONFIRMED-IN-CODE · 01-start   [LANDMINE]
- **Symptom:** A customer on a payment hold, or one who has since paid, still gets a pickup and deactivation.
- **Mechanism:** The trigger checks only payment status, not any hold; a failed lookup also falls back to "not paid."
- **Consequence:** A paying customer's connection is deactivated and their deposit enters recovery handling in error.
- **Interaction risk:** Must not treat a "not paid" status as real nonpayment; it is also the error fallback.

### ISS-NBREC-140 · The late-fee step-up reads the customer's current config, not the order's · BUG · S1 · NEEDS-PROD-DATA · 07-customer-refund   [LANDMINE]
- **Symptom:** A refund's late fee jumps to the wrong tier, or silently stops increasing, mid-recovery.
- **Mechanism:** The scheduled step-up reads the customer's current pricing config, not the config pinned to the order.
- **Consequence:** The customer is over-charged from the wrong tier, or Wiom refunds more than policy allows.
- **Interaction risk:** Must not treat the current config as the order's; only the order's pinned value is reliable.

### ISS-NBREC-142 · The pickup charge follows the customer's stated choice, not how the Netbox came back · CONFLICT · S1 · CONFIRMED-IN-CODE · 07-customer-refund   [LANDMINE]
- **Symptom:** A customer is charged for a pickup that never happened, or not charged for one a CSP carried out.
- **Mechanism:** The refund charge is set from the customer's self-drop choice alone; the Netbox's real return method never reaches it.
- **Consequence:** The refund is wrong by the pickup charge whenever the choice and reality disagree.
- **Interaction risk:** Must not treat the stored self-drop choice as evidence of how the Netbox actually came back.

### ISS-NBREC-175 · The "masked" call can return the customer's real number · TRUST · S1 · CONFIRMED-IN-CODE · 03-field-recovery   [LANDMINE]
- **Symptom:** A CSP calling through the "masked" number can instead receive the customer's real phone number.
- **Mechanism:** The call request checks no ownership; the real number returns whenever masking isn't set up for that caller.
- **Consequence:** Any authenticated CSP can read a customer's raw number using an unregistered caller identity.
- **Interaction risk:** Must not describe this path as privacy-preserving or use it without an ownership check.

### ISS-NBREC-232 · Recovery payouts credited after exit S4 are stranded in a wallet that can never pay out · BUG · S1 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** After the CSP's exit reaches S4, a recovery can still earn the ₹50: a scan, a photo approved by Wiom Ops, or a warehouse return. The credit appears in the wallet ledger but is never withdrawable and is paid in neither exit tranche.
- **Mechanism:** `accidental`. Payment Settlement OS credits a wallet in any state; its closed-wallet guard is never called. Compensation OS pays with no exit check (ISS-NBREC-125). S4 pays out the balance and moves the wallet to settling (`SETTLING`); S5 releases only the Security Deposit, then closes the wallet for good. Withdrawals need an active wallet. Only the part that clears dues is used.
- **Consequence:** The CSP loses earned recovery money. Wiom's books hold an unpayable balance.
- **Interaction risk:** Do not rely on the wallet to deliver any payout issued after S4. A design that holds or defers CSP payouts across exit, for example until hand-back, must route post-S4 credits into a settlement path, or the held money is stranded the same way.

## S2

### ISS-NBREC-04 · A verifier timeout is recorded as a human rejection and uses up an attempt · BUG · S2 · NEEDS-PROD-DATA · 04-proof-verification
- **Symptom:** A timed-out photo check shows the CSP a raw error code, and counts as a used attempt.
- **Mechanism:** The timeout submits a synthetic rejection tagged as a staff decision rather than a system one.
- **Consequence:** Outages look like staff rejections in reporting, and repeats can push a CSP toward final rejection.
- **Interaction risk:** Must not count this source as a real staff decision without filtering the timeout reason.

### ISS-NBREC-08 · Many customer pickup requests never produce a CSP pickup task · BUG · S2 · CONFIRMED-IN-CODE · 01-start
- **Symptom:** A customer requests their Netbox picked up, but no CSP ever sees a pickup task.
- **Mechanism:** The task is created only after several handoffs succeed in sequence; any failure is only logged, never retried.
- **Consequence:** No pickup clock starts and no CSP payout or charge applies; the Netbox can stay with the customer.
- **Interaction risk:** Not every no-task case is a dropped start: never-installed connections also reach pending deactivation with no Netbox and, correctly, no task (ISS-NBREC-231). Split any no-task count by previous state and deactivation reason before sizing this; completed tasks are not a count of all requests.

### ISS-NBREC-17 · DAMAGE dues record only the highest pocket, so mixed-pocket refunds go wrong · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A damage charge paid from more than one source refunds to the wrong place, or stalls.
- **Mechanism:** The refund record keeps only the single largest pocket a charge was paid from, never a full breakdown.
- **Consequence:** Money from the CSP's working balance returns to the deposit instead, or a paid charge sits unresolved.
- **Interaction risk:** Must not treat the recorded pocket as a full breakdown; this path keeps no per-pocket data.

### ISS-NBREC-35 · URGENT and OVERDUE pickup states change only a badge · BUG · S2 · CONFIRMED-IN-CODE · 02-pickup-assignment
- **Symptom:** An overdue pickup shows an attention badge to the same CSP and nothing else happens.
- **Mechanism:** The overdue timers only set a display flag; none reassigns, escalates or closes the task.
- **Consequence:** A pickup a CSP ignores can sit open for weeks with no Wiom Ops escalation.
- **Interaction risk:** Must not treat the overdue badge as evidence anyone was alerted or that the task moved.

### ISS-NBREC-36 · No path moves a pickup to another CSP, even on exit · BUG · S2 · CONFIRMED-IN-CODE · 02-pickup-assignment
- **Symptom:** A pickup stays with a CSP that has exited or simply stopped acting on it.
- **Mechanism:** Reassignment only works within one CSP; nothing carries a pickup or its custody record to another.
- **Consequence:** The Netbox stays with the customer longer; an exit's own fan-out can even create new pickups for the exiting CSP.
- **Interaction risk:** Moving a pickup needs a new custody transition for an awaiting-recovery Netbox (the two dormant CSP-to-CSP custody transfers accept only a deployed Netbox and have no producer) and a TAS reassignment covering task, connection and custodian together. Successor choice and the exit signal already exist: Demand Allocation OS reroutes the exiting CSP's live allocations at S3–S5, and TAS's install, ISP Plan Renewal and restore modules already consume the exit-stage event, which the NBREC module does not.

### ISS-NBREC-37 · Netboxes mid-recovery are skipped by the exit retrieval · BUG · S2 · CONFIRMED-IN-CODE · 08-after-recovery
- **Symptom:** A Netbox out for recovery stays with an exiting CSP, untouched by the exit's own sweep.
- **Mechanism:** The exit retrieval can only move Netboxes a recovering one cannot reach from, so recovery cases are silently left out.
- **Consequence:** The recovery clock runs on after the CSP leaves, and the Netbox can end up marked lost post-exit.
- **Interaction risk:** Must not assume an exit retrieves every Netbox a CSP holds.

### ISS-NBREC-38 · TAS marks a pickup complete before custody agrees · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 04-proof-verification   [LANDMINE]
- **Symptom:** A pickup shows complete and verified while custody still shows the Netbox unrecovered.
- **Mechanism:** The task is marked complete in its own record first; custody's later confirmation can reject it with no way back.
- **Consequence:** Dashboards overstate recoveries, and the recovery chain custody should drive never runs.
- **Interaction risk:** Must not treat a completed, verified task as proof custody recorded the recovery.

### ISS-NBREC-40 · Exit retrievals stamp no reason and can be reversed through stale data · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 01-start   [LANDMINE]
- **Symptom:** An exited CSP can undo the exit's own Netbox retrieval and push it into a wrong, fee-bearing state.
- **Mechanism:** Exit retrieval writes no reason or initiator; an older, unrelated return record is never cleared and still passes the "CSP-initiated" check.
- **Consequence:** The exit's cause is lost from the record, and a reversal can land the Netbox in a stale, incorrect state.
- **Interaction risk:** Must not treat retrieval initiator or prior status as trustworthy history; exit paths never set them.

### ISS-NBREC-41 · The scan "proof" is a blank image · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 03-field-recovery   [LANDMINE]
- **Symptom:** A recovery confirmed by scan, and its payout, is backed by a stored "proof" image that is blank.
- **Mechanism:** The completion step is given a freshly created blank image instead of the camera frame actually captured.
- **Consequence:** No real evidence ties a paid recovery to a physical Netbox; any dispute or fraud review has nothing to check.
- **Interaction risk:** Must not treat the stored proof reference as evidence; it carries no real image for scan-confirmed recoveries.

### ISS-NBREC-43 · The photo verifier's address, reasons and labels cannot be trusted · DISPLAY-MISMATCH · S2 · NEEDS-PROD-DATA · 04-proof-verification
- **Symptom:** Every automated photo rejection shows the CSP the same generic reason, whatever actually went wrong.
- **Mechanism:** Whether a real photo-check service is configured in production is unconfirmed; blank-reason rejections get one generic text either way. Reported (code comment + migration): all pre-existing REJECTED rows carry that substituted text, evidence the automated path has returned verdicts in some environment.
- **Consequence:** CSPs get no real diagnosis, and any report split by rejection source cannot be trusted.
- **Interaction risk:** Confirm whether a real verifier is configured before relying on its reasons or its source labels.

### ISS-NBREC-44 · The older pickup flow is still live, in two variants with different records · BUG · S2 · CONFIRMED-IN-CODE · 04-proof-verification
- **Symptom:** The CSP app's older pickup screens open from two live doors. (a) The connections view's "closing" row opens the same pickup detail screen as the home group card, but its start and resubmit go to the older flow, which opens on its own scanner with no attempts-used guard. (b) The Netbox detail "brought back" button runs the same screens with nothing behind them. The Home Netbox-return card and the notification overlay are dead doors: they need a family label TAS never produces.
- **Mechanism:** Variant (a) silently acknowledges the same TAS task; a scan then confirms recovery with the real camera frame as proof (the only TAS completion path with a real image), and its photo fallback submits one photo as both front and back. Variant (b) sends nothing until the CSP closes it, then runs the walk-in return (ISS-NBREC-09). Neither calls the legacy pickup system.
- **Consequence:** Variant (b) leaves the task open until a warehouse return and pays nothing for a Netbox in hand; variant (a)'s photo path captures no second angle. The CSP cannot tell which flow they are in (ISS-NBREC-212), and both say "completed" early (ISS-NBREC-213).
- **Interaction risk:** A fix must cover both variants; (b) has no completion step to add proof to. The older flow's 4-digit "OTP" is generated on the phone, never checked by a server, and unreachable: do not treat it as a customer handshake or reuse it. Separately, the legacy pickup record stores a server-generated 4-digit code on creation; whether the legacy task side checks it is UNKNOWN.

### ISS-NBREC-45 · TAS resends a recovery signal that custody always rejects · BUG · S2 · CONFIRMED-IN-CODE · 04-proof-verification
- **Symptom:** Nothing visibly breaks, but every custody-driven recovery closure leaves failed internal retries.
- **Mechanism:** After custody closes a recovery itself, the task side republishes the same confirmation, which custody now rejects.
- **Consequence:** Repeated failed deliveries and error logs, with no harm to custody's own record.
- **Interaction risk:** A new refund or notification step must not hang on this signal without confirming who reads it.

### ISS-NBREC-46 · Only R15 starts an automatic lapse recovery; the other three triggers do not run · DORMANT · S2 · CONFIRMED-IN-CODE · 01-start
- **Symptom:** A lapsed customer only ever gets an automatic pickup from one of four intended triggers.
- **Mechanism:** The other three triggers are each unscheduled, de-wired or inert by default, so none of them fires in practice.
- **Consequence:** Lapsed pickups ignore grace periods a dormant trigger would have honoured, and paused or zone-exhausted connections never auto-deactivate.
- **Interaction risk:** Do not design on the dormant triggers; the only live lapse-to-pickup signal is the one still running.

### ISS-NBREC-47 · Payout SLA skipped on the main pickup route · BUG · S2 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A recovery payout can still be paid after the window Compensation OS is supposed to enforce has passed.
- **Mechanism:** On the main pickup and internal-recovery routes, Asset Custody OS clears its recovery-pending timestamp before building the confirmation event, so the event always arrives with no start time and Compensation OS's own window check never applies.
- **Consequence:** The payout SLA has no real enforcement on these routes; a late recovery is still paid in full whenever a separate loss timer hasn't already blocked it.
- **Interaction risk:** A fix must not rely on the confirmation event's timestamp as recovery duration; it is unreliable here. Any SLA change must touch both Asset Custody OS and Compensation OS together.

### ISS-NBREC-48 · Write-off liability mixes days with money · BUG · S2 · CONFIRMED-IN-CODE · 06-csp-money
- **Symptom:** A written-off Netbox shows a stored liability figure that is not a real currency amount, and no money is actually taken from the CSP.
- **Mechanism:** Asset Custody OS stores the figure as a day count plus an unlabelled value, mixing units; Payment Settlement OS receives it but applies zero deposit and zero charge, so nothing moves.
- **Consequence:** Any screen or report reading this figure as money is wrong; the CSP is charged nothing for the write-off, and it is unsettled whether that is intended.
- **Interaction risk:** Do not display or build on this stored figure as a money amount. A fix must agree between the two systems on whether a write-off should charge at all.

### ISS-NBREC-50 · The ₹200 charge is all-or-nothing and never expires · CONFLICT · S2 · CONFIRMED-IN-CODE · 06-csp-money
- **Symptom:** A CSP with an insufficient deposit balance never pays its non-recovery charge, keeps seeing "about to be deducted," and keeps getting top-up requests, with no end date.
- **Mechanism:** The charge is collected only as a single full deduction from the CSP's deposit; there is no partial take, no other funding source, and no cap on how many times collection can be retried.
- **Consequence:** The charge stays uncollected indefinitely while the CSP is repeatedly told it is imminent.
- **Interaction risk:** Do not treat this charge as certain to be deducted from a near date shown to the CSP. Any retry limit or alternate funding source is new behaviour.

### ISS-NBREC-51 · No go-live date means the ₹200 is never charged · DORMANT · S2 · NEEDS-PROD-DATA · 06-csp-money
- **Symptom:** A CSP with no recorded go-live date never has its non-recovery charge collected, even though the CSP app still shows the ₹200 consequence on the task.
- **Mechanism:** Reconciliation skips a charge with no go-live date; if the date is later set after the charge exists, a cleanup pass writes the charge off instead of collecting it.
- **Consequence:** For every such CSP, the charge is permanently lost once go-live is set, unless go-live is deliberately backdated.
- **Interaction risk:** Do not assume a charge is collectable because it exists; check the CSP's go-live date first. Any process that sets go-live afterward must not write off pending charges.

### ISS-NBREC-54 · A CSP mismatch leaves a loss charge wrongly in place · CONFLICT · S2 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A customer can be reconnected under a new CSP while the old CSP keeps a loss charge for the same Netbox, with the Netbox's own recorded state never corrected.
- **Mechanism:** When a reconnection or rescue is attributed to a different CSP than the Netbox's own record, both handling routes decline to restore the Netbox or reverse the charge, and one route fails outright with no retry.
- **Consequence:** The wrong CSP is charged with no way back; the Netbox is never returned to normal tracking.
- **Interaction risk:** Do not assume a reconnection always restores the Netbox or reverses its charge. Any design for CSP reassignment must decide, and enforce, who owns a Netbox's charge after the move.

### ISS-NBREC-55 · Recovery starts a fresh holding-fee spell, even internally · CONFLICT · S2 · CONFIRMED-IN-CODE · 08-after-recovery   [LANDMINE]
- **Symptom:** A CSP that recovers a Netbox, including one recovered by Wiom's own internal team on the CSP's behalf, can start accruing a daily holding fee on it again.
- **Mechanism:** Every confirmed recovery resets the Netbox's idle tracking and opens fee accrual under the original CSP; the flag recording that the CSP never actually held the Netbox during an internal recovery (`INTERNAL_TEAM`) is never read by this accrual.
- **Consequence:** A CSP can be billed a holding fee for a Netbox the system's own record says it never held.
- **Interaction risk:** Do not treat "never had custody" as already excluded from fee eligibility; nothing currently reads it. A fix must change where tracking opens and where eligibility is checked, together.

### ISS-NBREC-56 · Exemption ranking charges recovered Netboxes first · CONFLICT · S2 · CONFIRMED-IN-CODE · 06-csp-money
- **Symptom:** Among a CSP's free-of-fee Netboxes, the ones that were recovered and returned are the first to lose that exemption and start being charged.
- **Mechanism:** The free-slot ranking is based on when a Netbox was first received, which a recovery does not reset, while the fee clock itself is based on a different date that recovery does reset — the two intentionally-linked rules quietly disagree for every recovered Netbox.
- **Consequence:** CSPs holding both recovered and never-installed Netboxes see the recovered ones charged sooner than intended, working against the incentive to recover at all.
- **Interaction risk:** Do not assume the fee clock and the exemption ranking share a start date for a recovered Netbox. Change the ranking rule and the fee clock together, not separately.

### ISS-NBREC-59 · Internal recovery and loss endpoints authenticate nobody · TRUST · S2 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** Several internal operations that change a Netbox's recovery state, reopen a lost Netbox, or record it as lost with a charge, accept the request from anyone who can reach them, including the Hub's photo approve/reject override, which carries no actor.
- **Mechanism:** These endpoints declare no caller identity check; one even takes "who did this" as a plain value in the request body, which is then written into the audit trail as fact.
- **Consequence:** Anyone reaching these endpoints can move money-bearing Netbox state and leave an audit trail naming whoever they chose.
- **Interaction risk:** Do not treat the recorded actor on these actions as trustworthy. Any new capability added to these endpoints inherits the same open door until a real identity check is added. Judge by marginal exposure: relaxing a guard so the existing approve also covers a state the same caller could act on one step earlier (verifier-approved tasks, ISS-NBREC-02, refused by one status check in TAS and hidden by Wiom Hub's matching button gate, shown only while verification reads pending; change both) moves the same money through the same command and adds no exposure. The gateway's Hub-facing pickup endpoint assumes network trust and passes no user on, and no CSP-platform service holds a key or issuer to verify a Hub-asserted token today, so recording a trustworthy approver needs new identity wiring, not only a field.

### ISS-NBREC-60 · Confirm-custody doesn't check who holds the Netbox · TRUST · S2 · CONFIRMED-IN-CODE · 03-field-recovery   [LANDMINE]
- **Symptom:** A CSP can confirm the recovery of a Netbox, and collect the reward for it, without the system ever checking that the Netbox belongs to that CSP.
- **Mechanism:** The ownership check runs at an earlier step in the scan flow but not at confirmation; confirmation instead checks only that a session token is well-formed, and that token is not a secret.
- **Consequence:** The reward can go to the wrong CSP while the Netbox itself moves under the true owner's name, and payout records disagree with custody records.
- **Interaction risk:** Do not treat a valid session token as proof of ownership. Any new action added at confirmation must independently recheck the Netbox's recorded CSP.

### ISS-NBREC-61 · A past holder's self-revert misses the real charge · TRUST · S2 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A CSP that no longer holds a lost Netbox can still reverse its loss, and the CSP that actually holds the open charge keeps paying it regardless.
- **Mechanism:** The self-revert action never compares the caller's CSP with the Netbox's recorded CSP, and its "not yet charged" check looks up the charge by Netbox alone, so any caller's request passes it.
- **Consequence:** The true holder's charge stays due and collects on schedule, while custody, exposure and settlement records no longer agree with each other.
- **Interaction risk:** Do not treat a caller-supplied CSP identity as proof of custody on this action. Any new use of it must compare against the actual custody record first.

### ISS-NBREC-62 · Customer-keyed deactivation skips its only source check · TRUST · S2 · CONFIRMED-IN-CODE · 01-start   [LANDMINE]
- **Symptom:** A customer's connection can be pushed into the pickup chain by any internal caller, not only the customer app, with no record of who actually asked for it.
- **Mechanism:** Connection Lifecycle OS has two ways to deactivate a connection; only one of them checks that the request came from the customer app, and the recovery chain is reachable through the one that doesn't.
- **Consequence:** A customer's return can be started without the customer's own action, and the stored reason always reads as a genuine customer request.
- **Interaction risk:** Do not treat the recorded reason on this deactivation as proof the customer asked for it. Any authorisation added here must cover both entry points, not just one.

### ISS-NBREC-63 · Any CSP member can act on any of its pickups · TRUST · S2 · CONFIRMED-IN-CODE · 02-pickup-assignment   [LANDMINE]
- **Symptom:** A pickup delegated to one person at a CSP can still be acknowledged, actioned, reported unable, or confirmed recovered by any other member of that same CSP.
- **Mechanism:** TAS checks only that the caller's CSP matches the task's CSP; the stricter check meant to also confirm the specific assigned member has no caller anywhere in the path.
- **Consequence:** Delegation is cosmetic; actions that carry money consequences, such as a report-unable charge, can be taken and attributed to the wrong person.
- **Interaction risk:** Do not design anything that assumes delegation restricts who can act on a pickup. Wiring the stricter, member-aware check is the fix; it exists but is unused.

### ISS-NBREC-64 · A late payout result reopens a closed refund order · BUG · S2 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** A refund order the customer already closed — by recharging, for instance — can flip back open days later and change status again on its own.
- **Mechanism:** When a delayed payout result arrives, the order is overwritten with that result by id alone, with no check that the order is still in a state where a result is expected.
- **Consequence:** A closed order can be shown open again, sometimes repeating a "refund completed" message, and it can stop a genuinely new refund order from being created afterward.
- **Interaction risk:** Do not treat a closed or completed order as guaranteed to stay that way. Any new logic reading order status must tolerate it changing after closure.

### ISS-NBREC-65 · FAILED payout events are published from unchanged rows · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** A refund the customer was already told is complete can later be marked failed, even in cases where Payment Settlement OS itself refused to change its own record.
- **Mechanism:** The payout system always announces a non-success outcome as "failed," whether or not it actually altered its stored transaction, and the order is then overwritten to match that announcement.
- **Consequence:** Order status can disagree with what Payment Settlement OS actually did; a customer told their refund completed may never be told it didn't, or was reversed.
- **Interaction risk:** Do not treat a failed payout event as proof the payout never succeeded; read Payment Settlement OS's own record. Any reversal handling must change both the event and the order update together.

### ISS-NBREC-66 · A failed customer refund is silent and never retried · BUG · S2 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** A customer told their refund is on its way can have it fail with no further message at all; they find out only by checking their return status themselves.
- **Mechanism:** A successful refund triggers a confirmation message; a failed one triggers nothing, and no scheduled process revisits a failed refund order afterward.
- **Consequence:** An owed refund can sit unpaid indefinitely until the customer notices and raises it themselves.
- **Interaction risk:** Do not assume every refund outcome reaches the customer. Any retry added to this step needs its own safeguard against sending the money twice, since none exists today.

### ISS-NBREC-67 · Pickup creation reports success when it failed · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 01-start
- **Symptom:** A customer can see a return order created in the app with no CSP ever coming to collect the Netbox, and nothing in the app explains why.
- **Mechanism:** The customer backend answers its own failures — customer not found, lookup errors — as a success-shaped response; the caller checks only the response's delivery, not its stated outcome, and creates the order regardless.
- **Consequence:** The return stalls permanently with only a log line marking the failure; no CSP task or refund ever follows.
- **Interaction risk:** Do not treat a response from this call as success without reading its stated outcome. Any new caller of it must do the same.

### ISS-NBREC-68 · Nothing stops two open refund orders for one customer · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 07-customer-refund   [LANDMINE]
- **Symptom:** A customer can end up with two refund orders open at once; once that happens, every refund action for that customer — creating, updating, paying, closing — starts failing.
- **Mechanism:** "One open order per customer" is checked, not enforced; two near-simultaneous creation attempts can both pass the check and both be stored, with nothing in the data itself preventing it.
- **Consequence:** The customer's refund is stuck until someone manually repairs the data; duplicate orders can also each start their own payout, risking the customer being paid twice.
- **Interaction risk:** Do not assume a customer has at most one open order. Any new path that can create an order must not add a second way to race this check.

### ISS-NBREC-70 · The late fee charged and quoted disagree · CONFLICT · S2 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** A customer's renewal messages quote one late fee and a different amount is actually deducted from their refund, usually smaller than quoted but sometimes larger.
- **Mechanism:** The actual charge counts days since the return order was created; the renewal messages quote fixed day counts measured from plan expiry instead, and the two dates rarely match.
- **Consequence:** Customers are told one number and lose a different one, which reads as broken and invites disputes.
- **Interaction risk:** Do not use the renewal message's day basis to compute or verify the real charge. Any change to either basis must update both together.

### ISS-NBREC-71 · Two definitions of "migrated" create ₹0 refund orders · CONFLICT · S2 · NEEDS-PROD-DATA · 07-customer-refund
- **Symptom:** A customer flagged as migrated to the newer plan structure can be shown a refund order that is created, then fails at payout with no deposit ever returned.
- **Mechanism:** The system that flags a customer migrated and the system that later looks up their deposit amount use different, narrower conditions for "migrated"; when they disagree, the deposit lookup returns zero and an order is created anyway.
- **Consequence:** A customer who may be genuinely owed a deposit under the migrated terms is shown a refund that was never going to pay.
- **Interaction risk:** Do not treat the migrated flag and the deposit lookup's own criteria as the same thing; align them before trusting either. Do not treat order existence as proof of a real refund.

### ISS-NBREC-72 · A chat deeplink silently waives the pickup charge · BUG · S2 · CONFIRMED-IN-CODE · 07-customer-refund   [LANDMINE]
- **Symptom:** An active customer who adds a UPI id through one specific chat link gets switched to self-drop pricing and a larger refund, while a CSP still physically comes to collect the Netbox.
- **Mechanism:** This one entry point derives the self-drop setting from the customer's own account status instead of an explicit choice; every other entry to the same screen passes an explicit yes or no.
- **Consequence:** The refund paid out is larger than it should be for a pickup that still happens at CSP cost.
- **Interaction risk:** Do not derive self-drop from account status on any new entry point; always pass an explicit choice. Do not assume the pickup charge applies just because a CSP pickup exists.

### ISS-NBREC-73 · A plan-inactive cancel says cancelled and cancels nothing · BUG · S2 · CONFIRMED-IN-CODE · 05-reversal
- **Symptom:** A customer who cancels their return is told it succeeded, but the CSP pickup, the deactivation, and the underlying record all stay open behind the scenes.
- **Mechanism:** When the customer backend decides the plan is inactive, including on a lookup error, it skips every unwind step but still answers success; its own reasoning for doing so does not match what was actually left open.
- **Consequence:** The customer believes the pickup is cancelled while it continues; a lookup failure alone can trigger this on a customer with a genuinely active plan.
- **Interaction risk:** Do not treat a success response from this cancel as proof anything was undone. Any redesign must explicitly decide what happens to each open record, not default to silent success.

### ISS-NBREC-74 · Every cancel failure is shown to the customer as success · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 05-reversal
- **Symptom:** When cancelling a return fails for any reason, the customer app still shows it succeeded, hides the cancel option, and counts it as a success in analytics.
- **Mechanism:** The customer backend answers every outcome, failure included, in a response shape the app reads as success unless the transport itself fails; the app never reads the part of the response that actually states success or failure.
- **Consequence:** The customer cannot tell the cancel failed and cannot retry until the option reappears, while the CSP pickup and order remain live.
- **Interaction risk:** Do not treat a response from this endpoint as success without reading its stated outcome. Any change to the response must update the app's reading of it at the same time.

### ISS-NBREC-75 · The legacy pickup record and the recovery chain never reconcile · CONFLICT · S2 · CONFIRMED-IN-CODE · 08-after-recovery
- **Symptom:** The customer's view of a return and the CSP's view of the same return can disagree about whether it is done, each reading a different record.
- **Mechanism:** One pickup request writes to two separate record systems; only a few specific actions close both together, and the system's own completion signal for the CSP side never closes the customer-facing one.
- **Consequence:** A pickup can be confirmed on one side while staying open on the other, so customer state, support routing, and CSP work disagree.
- **Interaction risk:** Do not treat either record alone as the full truth of a pickup. Any new action on a pickup must state explicitly which records it closes.

### ISS-NBREC-77 · Two Hub pickup screens act on different records · CONFLICT · S2 · CONFIRMED-IN-CODE · 04-proof-verification
- **Symptom:** A Wiom Ops user approving or rejecting a pickup's proof photos on one review screen can find the same pickup unaffected and still pending on the other.
- **Mechanism:** Wiom Hub has two separate pickup-review screens backed by two unrelated systems; neither one's backend calls the other, so an action on one never reaches the other's record.
- **Consequence:** A pickup can look resolved on one screen while its actual task stays open, stalling custody and payout on that Netbox.
- **Interaction risk:** Do not treat approval on either screen as resolving "the pickup"; each affects only its own record. Merging or retiring a screen must name which backend becomes authoritative.

### ISS-NBREC-78 · Two Netbox ledgers can permanently disagree · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 08-after-recovery
- **Symptom:** The same Netbox can show as recovered in one system of record while the warehouse/CSP inventory system still shows it `TO_BE_PICKED_UP` or still at a customer, or the reverse.
- **Mechanism:** The inventory system keeps its own independent Netbox status, updated only by a separate legacy feed; Asset Custody OS, TAS and the gateway never call it, so a recovery confirmed only through the modern chain never updates it.
- **Consequence:** CSP inventory counts and limits drawn from the inventory system can be wrong in either direction, with nothing that detects or corrects the disagreement.
- **Interaction risk:** Do not read either system's Netbox status as authoritative for the other's purpose. Any pickup redesign that should affect stock levels must write the inventory system explicitly.

### ISS-NBREC-80 · Self-drop invisible to the CSP platform · CONFLICT · S2 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** A customer who chooses self-drop still gets a CSP pickup visit, and is pointed to a "care centre" that exists nowhere in the system.
- **Mechanism:** Self-drop only waives the pickup charge on the order; no flag carries into Connection Lifecycle, Asset Custody or TAS, so the normal pickup still fires, and it shows the CSP's own stored address as the drop-off point.
- **Consequence:** Wasted CSP visits, and customers given contradictory instructions with no real drop-off location.
- **Interaction risk:** A self-drop flag must be carried end-to-end into TAS before any self-drop-aware behaviour is built. Never reuse the CSP's stored address as a drop-off point.

### ISS-NBREC-81 · System pickups recorded as customer requests · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 01-start   [LANDMINE]
- **Symptom:** Pickups the system raises for non-payment look, in every downstream record, identical to a customer voluntarily asking to leave.
- **Mechanism:** The customer backend always sends the deactivation with a fixed `USER_DEACTIVATION_REQUEST` reason; Connection Lifecycle stores that same fixed reason and initiator regardless of what actually triggered it.
- **Consequence:** Customers can cancel, and the recharge rescue path can rescue, pickups the system itself raised; churn reporting misreads system exits as voluntary ones.
- **Interaction risk:** A solution must not infer who initiated a pickup from the stored reason, source or initiator field, and must not let a new system-raised reason silently become cancellable or rescuable without review.

### ISS-NBREC-82 · A pickup trigger sends the pickup and the deactivation twice · BUG · S2 · CONFIRMED-IN-CODE · 01-start
- **Symptom:** A first-time pickup for a customer holding a deposit produces two legacy pickup requests and two deactivation calls; one deactivation always fails and logs as an error.
- **Mechanism:** The post-expiry pickup trigger (`R15`) calls the customer profile system, which independently sends its own pickup and deactivation before control returns to `R15`, which sends them again; the second deactivation is rejected because the connection already moved.
- **Consequence:** Error logs fill with an expected failure, hiding real ones; duplicate legacy records are possible under timing, though no second CSP task results.
- **Interaction risk:** Any new side effect added to the pickup trigger or the recovery-start path must account for both paths firing in the same call. Do not treat the logged deactivation error as a failed pickup.

### ISS-NBREC-84 · Missing legacy record, pickup proceeds anyway · CONFLICT · S2 · CONFIRMED-IN-CODE · 01-start
- **Symptom:** A CSP pickup runs while the customer sees no pickup recorded and cannot cancel it; the refund that should follow it never starts.
- **Mechanism:** The pickup trigger omits the device identifier whenever it fires on an error path, so the legacy pickup record is never created; the deactivation is keyed on the account instead and proceeds regardless, so Connection Lifecycle, Asset Custody and TAS all start the pickup.
- **Consequence:** The customer is left with an unrecorded, uncancellable pickup and no refund trigger; legacy pickup counts undercount real volume.
- **Interaction risk:** Do not use the legacy record's existence as proof a pickup is underway; use Connection Lifecycle or TAS state instead. Any fix must handle the missing-identifier case on both sides.

### ISS-NBREC-85 · Self-drop promises a full refund it doesn't pay · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** The self-drop screen tells the customer they will get the full deposit back; they receive the deposit minus a rising late fee instead.
- **Mechanism:** Self-drop only removes the pickup charge from the payout formula; the late fee keeps stepping up by tier until a payout method is submitted, and the app has no field to display it.
- **Consequence:** Self-drop customers are told one number and paid a smaller one with no explanation, reading as a broken promise.
- **Interaction risk:** Any refund copy must be sourced from a field that already includes the late fee. Do not assume self-drop is fee-free.

### ISS-NBREC-86 · Pickup summary shows an invented late charge · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** The pickup summary reached from chat shows a late charge and refund that are both wrong, and disagree with the figure the recovery screen shows for the same order.
- **Mechanism:** The backend sends a single net amount; the summary screen treats it as a gross total and derives a late charge and refund from it with a formula that does not match what the field actually holds.
- **Consequence:** Every customer with a deposit sees a wrong breakdown on this screen, which can push them away from returning the Netbox or into a dispute.
- **Interaction risk:** Do not read that field as a gross total on any new surface. A fix must add the real late fee, total and refund as explicit fields and update both screens together.

### ISS-NBREC-87 · CSP told a refund is scheduled when it may stall · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 06-csp-money
- **Symptom:** A CSP whose Netbox was marked lost and later found is told a refund is scheduled to a named pocket (wallet or Security Deposit), when it may actually be sitting in manual review with no money moving at all.
- **Mechanism:** Asset Custody sends the `CREDIT_SCHEDULED` message from a status read taken before Payment Settlement's own independent check, which can route the same case to manual review depending on where the original charge came from; the pocket named isn't necessarily the one Payment Settlement will use.
- **Consequence:** CSPs are told to expect a refund to a specific place that may never arrive there, or at all, until Finance resolves it.
- **Interaction risk:** Do not treat the "scheduled" message as proof money will move. Any messaging fix must wait on Payment Settlement's own outcome and show manual review as its own visible state.

### ISS-NBREC-88 · Unpaid customer shown as "refund completed" · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** A customer who was never refunded can be shown a terminal, service-stopped state that blocks them from recharging and hides their return option — sometimes triggered by a transient lookup error rather than an actual refund.
- **Mechanism:** The customer backend's status check maps "no open order" and "order closed" to the same `ROUTER_REFUND_ORDER_COMPLETED` status as an actual completed refund, and a failed internal lookup silently falls into the same bucket.
- **Consequence:** Customers are blocked from recharging and left with no way to start a return, with no real refund behind it.
- **Interaction risk:** Do not treat this status as proof a refund was paid. Any new gate must tell "no order," "closed" and "lookup failed" apart from an actually completed refund.

### ISS-NBREC-89 · Reward disappears from the screen while still payable · DISPLAY-MISMATCH · S2 · NEEDS-PROD-DATA · 06-csp-money
- **Symptom:** The CSP app stops showing the recovery reward partway through the window in which the CSP can still earn it.
- **Mechanism:** The app hides the reward once its own display deadline passes, but Compensation keeps the payout open on a separate, longer window measured from a different starting point; a second screen shows yet a third version of the deadline.
- **Consequence:** CSPs lose the visible incentive for much of the time they could still act, which likely reduces late recoveries, and the two reward surfaces can contradict each other.
- **Interaction risk:** Do not use the display deadline as the earnability signal. Any display change must be driven by Compensation's own window and applied to every reward surface together.

### ISS-NBREC-90 · Home card tells CSPs to assign pickups they already own · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 02-pickup-assignment
- **Symptom:** The CSP home feed tells the CSP to "assign" pickups that are already their own, self-owned work, contradicting what the task's own detail screen shows.
- **Mechanism:** TAS has no distinct unassigned state — a self-owned task (`SELF`) and a genuinely unassigned one look identical in storage — but the home card's counting logic treats that shared signal as "needs assignment."
- **Consequence:** A CSP's own pending work is mislabelled as an assignment chore, undermining trust in the home feed.
- **Interaction risk:** Do not use "no assignee recorded" as the signal for unassigned. Introducing a real unassigned state requires changing TAS and the home feed's counting logic together.

### ISS-NBREC-91 · Home card tells a finally rejected CSP to resend photos · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 04-proof-verification
- **Symptom:** After a CSP's proof is finally, irreversibly rejected, the home card still headlines "resend photos," while opening the task shows no such option, and it is refused if tried.
- **Mechanism:** TAS distinguishes a final rejection (`VERIFICATION_REJECTED_FINAL`) from a retriable one by reason and attempt count, but the home card's bucket only checks for "rejected," not which kind, and keeps surfacing it until something else closes the task.
- **Consequence:** The CSP is sent toward an action that will fail, and the one exhausted task can bury other, truly urgent work underneath it on the card.
- **Interaction risk:** Do not use a bare "rejected" signal to mean resubmission is possible. Any change to resubmission rules must update the card, the detail screen and TAS's allowed actions together.

### ISS-NBREC-92 · A failed pickup shows "status unknown" with buttons that all fail · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 03-field-recovery
- **Symptom:** Opening a pickup that closed because the Netbox was declared lost shows an unhelpful "status unknown" banner with action buttons, every one of which fails when pressed; the CSP is never told the task failed.
- **Mechanism:** The CSP app's screen states don't cover this closed outcome (`FAILED`), so it falls through to a generic fallback that still offers live actions TAS refuses because the task is already closed.
- **Consequence:** A CSP who may already carry a Security Deposit deduction for this outcome gets no explanation and a dead-end screen.
- **Interaction risk:** Do not assume every closed outcome is handled by the app. A fix must add this outcome to the app's screen states, banner and button rules together, not just one of them.

### ISS-NBREC-93 · "Send back to Wiom" hidden on delegated pickups and on started pickups gone overdue · BUG · S2 · CONFIRMED-IN-CODE · 02-pickup-assignment
- **Symptom:** The option to hand a pickup back to Wiom disappears from some pickups, but not by deadline alone. A self-held pickup that was never started keeps the option even past its deadline; only a delegated pickup, or a self pickup that was started and then went overdue, loses it.
- **Mechanism:** The app only shows this option for two specific display states; delegation or an overdue timer rewrites the display state to something else, even though TAS itself still allows the action underneath.
- **Consequence:** The CSP has no way to hand back a pickup it cannot complete; the task stays open against it until it is eventually declared lost.
- **Interaction risk:** Do not gate this action on the app's display state; gate it on TAS's own allowed actions. Check any new display state against every action gate in the app.

### ISS-NBREC-110 · Pickup trigger and displayed grace window disagree · CONFLICT · S2 · NEEDS-PROD-DATA · 01-start
- **Symptom:** A customer can be told they're still in a grace period while a pickup has already started, or the reverse, depending on the plan.
- **Mechanism:** The actual pickup trigger always fires 15 days after plan end, fixed; the grace window shown to the customer reads a separate, per-plan configurable value that can differ from 15.
- **Consequence:** Customer-facing grace messaging can contradict what is actually happening to their Netbox.
- **Interaction risk:** Do not treat the configurable grace value as the pickup trigger's offset — changing one does not move the other. Any redesign must change both together, after confirming in live plan data whether any plan differs from 15.

### ISS-NBREC-112 · A pickup correction that fails silently · BUG · S2 · CONFIRMED-IN-CODE · 06-csp-money
- **Symptom:** A Netbox can sit indefinitely in a pending-recovery state with no pickup task, no timeout and nothing escalated — with only a log line marking that it happened.
- **Mechanism:** After a particular correction path, Asset Custody expects TAS to create a follow-up task; if that creation fails, the only response is a warning log (`CORRECTED_BUT_NOT_RAISED`), with no retry, no re-creation and no flag raised anywhere a person would see it.
- **Consequence:** The Netbox is never collected, and its custody and money outcome never resolves; whether anyone is alerted depends on an external monitoring setup whose existence is unconfirmed.
- **Interaction risk:** Do not assume this correction path always yields a working pickup task. Any feature built on it needs a real follow-up action, not an extension of the log line.

### ISS-NBREC-124 · Top-up pushes repeat with a deadline that keeps moving · BUG · S2 · CONFIRMED-IN-CODE · 06-csp-money
- **Symptom:** CSPs get the same top-up push every cycle for an unpaid Security Deposit shortfall, each one showing a later deadline than the one actually enforced; CSPs with no wallet record on file get pushed forever and are never charged.
- **Mechanism:** The shortfall check (`SD_TOPUP_REQUIRED`) runs before the deduction and fires regardless of whether the deduction then succeeds; the enforced deadline is the first one ever stored, while each new push carries its own, later deadline.
- **Consequence:** A CSP who trusts the latest push can be breached before the date it showed them.
- **Interaction risk:** Do not treat repeated pushes as new shortfalls, and never show the push's own deadline as the enforced one. Any timing fix must change both together.

### ISS-NBREC-128 · Internal recovery can bill a CSP a carry fee it shouldn't owe · BUG · S2 · NEEDS-PROD-DATA · 08-after-recovery   [LANDMINE]
- **Symptom:** A CSP can be charged an ongoing holding fee for a Netbox that Wiom's own internal team recovered directly — one the CSP never held and cannot return.
- **Mechanism:** The internal-recovery path (`INTERNAL_TEAM`) records that the CSP never had custody, but nothing downstream reads that flag: the Netbox is still placed back under the CSP and fee tracking opens as if a normal field recovery happened.
- **Consequence:** If this path is ever used, the CSP is billed for a Netbox it does not have and cannot act on.
- **Interaction risk:** A solution must not treat "CSP never had custody" as already excluded from charging. Any eligibility change must be made in both the place that opens fee tracking and the place that checks eligibility, not just one.

### ISS-NBREC-141 · Customer refund has no floor, so bad amounts stall · BUG · S2 · CONFIRMED-IN-CODE · 07-customer-refund
- **Symptom:** A customer refund can compute to zero or negative, and the payout step then rejects it outright, leaving the refund stuck with no clear end state; no money moves wrongly, since the rejected payout is never sent.
- **Mechanism:** The refund formula subtracts an uncapped late fee and a pickup charge from the deposit with no lower bound, recomputed on every change, so stacked deductions can exceed the deposit.
- **Consequence:** Customers can see a negative refund figure in messages and detail screens; damage or partial-return cases have no way to be charged at all.
- **Interaction risk:** Any change to the inputs must keep the result positive and within the payout system's accepted range. Do not read a rejected payout as a customer dispute.

### ISS-NBREC-143 · Missing configuration leaves the refund wrong · BUG · S2 · NEEDS-PROD-DATA · 07-customer-refund   [LANDMINE]
- **Symptom:** Depending on which of three missing-configuration cases a customer falls into, Wiom either refunds the full deposit with no deductions applied at all, or creates a zero-value order whose payout is rejected and stalls.
- **Mechanism:** Deduction configuration for an order is only looked up when a deposit is set and an identifier for it exists; three different backend conditions (not yet on the current plan structure, migrated but inactive, or a failed lookup) can all leave that identifier blank.
- **Consequence:** In the no-deductions case, Wiom pays out more than it should have — an overpayment leak; in the other cases, the refund stalls entirely.
- **Interaction risk:** A solution must not assume every order carries valid deduction configuration. Any default for a missing identifier must close the overpayment path everywhere deductions are computed, not just one place.

### ISS-NBREC-147 · Customer status reads "grace" forever · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 05-reversal
- **Symptom:** A customer long past their pickup window, who still has the Netbox and no active return in progress, keeps being told they're in a renewable grace period, indefinitely.
- **Mechanism:** The status check computes the real grace end but never reads it on this particular path; a code comment marks the intended later branch (the post-grace state) as one that can never be reached, so `GRACE` is returned instead.
- **Consequence:** Renewal prompts, chat messaging and screen gating that key off this status stay open long after they should have moved on.
- **Interaction risk:** Do not treat this status as proof a customer is inside their grace window. Any flow depending on it should derive grace from plan expiry and the grace-length parameter rather than trusting this check.

### ISS-NBREC-170 · Wiom Hub hides the fee waiver exactly when it's needed most · BUG · S2 · NEEDS-PROD-DATA · 07-customer-refund
- **Symptom:** The whole refund panel in Wiom Hub, including the button to waive a late fee, disappears for exactly the customers whose fee has eaten their entire refund — the ones Wiom Ops most needs to help.
- **Mechanism:** The panel only renders when the computed refund total is above zero, but that total has no floor and the late fee is uncapped, so the two can cancel out and drop the whole block below the render threshold.
- **Consequence:** Wiom Ops cannot see or waive the fee from the screen for these customers; the only route left is the underlying system directly.
- **Interaction risk:** Do not gate this panel's visibility on the refund total; base it on the order's own waiver-eligibility rule, and treat the total as possibly negative wherever else it is used.

### ISS-NBREC-176 · Closed pickups vanish from the CSP's view with no trace · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 02-pickup-assignment
- **Symptom:** A pickup a CSP just finished can disappear from their feed the instant it closes, with no record the CSP ever sees — worst for the pickups that took longest.
- **Mechanism:** The feed's recently-closed window is measured from the task's last attention time. Creation, start (acknowledge), photo submit, a photo rejection and the urgent and overdue badges refresh it; assignment and closing do not. A pickup closed more than 30 days after its last such touch vanishes on close; one started recently stays, showing its closed state, until 30 days after that start.
- **Consequence:** CSPs lose the confirmation that their finished work actually finished — a direct cause of pickups appearing to "just disappear."
- **Interaction risk:** A longer window does not change what starts the clock; only a window measured from the close time keeps every closed pickup visible for the same span.

### ISS-NBREC-177 · Path B losses never show the deduction on the Netbox screen · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 06-csp-money
- **Symptom:** For one entire category of Netbox loss, the per-device detail screen never says a Security Deposit deduction is coming or has already happened — it shows an indefinite, unexplained "marked lost" banner instead, before and after the deduction.
- **Mechanism:** The screen only shows the deduction banner for one specific lost-reason value; the category covering report-unable and the automatic 30-day sweep is recorded under a different value (`NOT_RECOVERED_FROM_CUSTOMER`) the screen never checks for.
- **Consequence:** CSPs in this entire category get no warning of the deduction, and are offered a "mark found" reversal the backend will refuse once collection is settled.
- **Interaction risk:** Do not key this screen's deduction messaging on the one lost-reason value; key it on the value actually recorded for this category, and look up its own charge record for the amount and date.

### ISS-NBREC-180 · A paid recharge can fail to rescue a pickup · BUG · S2 · CONFIRMED-IN-CODE · 05-reversal   [LANDMINE]
- **Symptom:** A customer who pays to keep their connection during an active pickup can still lose it — the pickup proceeds, the Netbox can be declared lost, and the CSP is charged a Security Deposit deduction for it, with nothing but a background log showing a paid recharge was dropped.
- **Mechanism:** The recharge has to pass through several independent systems to reach the rescue logic; a rejected or malformed message is logged and dropped rather than retried, and a customer with more than one connection can have the payment applied to the wrong one entirely.
- **Consequence:** The CSP absorbs a deduction for a pickup that should have been cancelled; the customer's payment produces no visible protection.
- **Interaction risk:** A solution must not assume every paid recharge reaches the rescue step, or reaches it for the connection actually under recovery. Any fix should retry or flag a dropped message rather than silently discard it, and must target the connection genuinely under recovery.

### ISS-NBREC-181 · A failed recovery scan is shown as a success · BUG · S2 · CONFIRMED-IN-CODE · 03-field-recovery   [LANDMINE]
- **Symptom:** A CSP can be told their scan succeeded and a reward was added to their wallet, while the recovery was never actually accepted — the pickup usually stays open behind the scenes (on a timeout TAS may already have completed it, ISS-NBREC-201), and the CSP can later be charged a Security Deposit deduction for a Netbox they believe they already returned.
- **Mechanism:** The scan screen only treats two specific error codes as failure; every other kind of failure is caught and silently converted into a success result, which the screen then displays and logs as confirmed.
- **Consequence:** The CSP is given false confidence and a false reward confirmation, then risks a deduction for the same Netbox later; recovery counts in reporting are inflated.
- **Interaction risk:** A solution must not treat the scan screen's success message, or its logged event, as proof the recovery was accepted. It must check the actual recovery outcome before showing success, on every surface that runs this flow.

### ISS-NBREC-182 · An open relocation task survives a customer recovery · CONFLICT · S2 · CONFIRMED-IN-CODE · 01-start
- **Symptom:** A CSP can hold both a relocation task and a collection task for the same Netbox.
- **Mechanism:** Recovery marks the connection deactivating; the signal that closes relocation fires only later, at warehouse return.
- **Consequence:** Contradictory CSP instructions; the relocation clock keeps running against a connection it can no longer serve.
- **Interaction risk:** Decide once: close relocation on recovery start, or gate pickup creation on relocation being open.

### ISS-NBREC-183 · A Wiom-side collection delay still charges the CSP the full loss value · CONFLICT · S2 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A CSP is charged the full loss amount for a Netbox awaiting a Wiom collection visit it cannot schedule.
- **Mechanism:** The loss-timeout check ignores who started the return or whether a visit happened; every overdue Netbox is charged alike.
- **Consequence:** The CSP absorbs a cost caused by Wiom's own delay, unable to cancel the return.
- **Interaction risk:** Do not treat this charge as proof of CSP fault; separate it by who started the return.

### ISS-NBREC-186 · The Technician's app can show a failed recovery scan as a success · BUG · S2 · CONFIRMED-IN-CODE · 03-field-recovery   [LANDMINE]
- **Symptom:** A Technician sees "नेट बॉक्स पिकअप सफल रहा" (Netbox pickup successful — pickup complete; no amount) for a recovery the backend never accepted; the task stays open.
- **Mechanism:** The app treats scan failures as success, can submit a blank proof image, and can send the task id as the Netbox id.
- **Consequence:** The open Netbox can later go lost and be charged while the Technician holds it; the proof is worthless.
- **Interaction risk:** Do not treat this app's success screen or proof as evidence a recovery happened; read task and custody state instead.

### ISS-NBREC-188 · An exiting CSP's in-use Netboxes can be written off instead of recovered · BUG · S2 · CONFIRMED-IN-CODE · 08-after-recovery   [LANDMINE]
- **Symptom:** A live, in-use Netbox under an exiting CSP can be swept into a mass write-off meant for pending returns.
- **Mechanism:** Two systems react to the same exit milestone independently; whichever runs first can write off in-use Netboxes instead of reassigning them.
- **Consequence:** Custody detaches from a working install, and the exiting CSP gets no real window to return Netboxes first.
- **Interaction risk:** Do not assume a fixed order between these reactions, or that in-use Netboxes are rare; include the reassignment path.

### ISS-NBREC-189 · An exited CSP's unresolved Netbox debt can never block their return · BUG · S2 · CONFIRMED-IN-CODE · 06-csp-money   [LANDMINE]
- **Symptom:** A CSP that exited owing Netbox-related money is never stopped from re-entering, whatever they owe.
- **Mechanism:** The exit record's outstanding-balance field is never populated, so the re-entry check that reads it always finds nothing to block.
- **Consequence:** Unpaid Netbox liabilities carry no consequence for re-entry; the exit's recorded financial status can't be trusted either.
- **Interaction risk:** Do not rely on the exit's financial status or re-entry check as a working liability gate until the balance is populated.

### ISS-NBREC-190 · The exit step meant to wait for Netbox resolution never actually waits · DORMANT · S2 · CONFIRMED-IN-CODE · 08-after-recovery   [LANDMINE]
- **Symptom:** No exit is held open until its Netboxes are confirmed resolved, though a gate exists to do exactly that.
- **Mechanism:** The gate checks for a confirmation signal the Netbox system never produces, so it can never pass; exits complete via forced closure instead.
- **Consequence:** Every exit completes as a forced write-off regardless of real custody state.
- **Interaction risk:** Do not assume this gate protects anything; a working version must also cover Netboxes still mid-recovery, which bypass it today.

### ISS-NBREC-191 · A CSP that no longer holds a Netbox can still start its return · TRUST · S2 · CONFIRMED-IN-CODE · 08-after-recovery   [LANDMINE]
- **Symptom:** A CSP that once held a Netbox, but no longer does, can still start its return or report it damaged.
- **Mechanism:** The ownership check confirms only a past hold, not current custody; downstream repeats the same gap.
- **Consequence:** The current holder's active stock, including one at a live customer, can be pulled into a return it never requested.
- **Interaction risk:** Do not reuse this check as a model; compare the caller against the Netbox's current holder, not a past one.

### ISS-NBREC-192 · A pickup notification or link opens the home screen, not the pickup · BUG · S2 · CONFIRMED-IN-CODE · 02-pickup-assignment
- **Symptom:** Tapping a pickup arrival, assignment or payout notification, or a link to a pickup task, lands the CSP on Home, not the item itself.
- **Mechanism:** Pushes, bell items, banners and links from outside the app go through one in-app router. The pickup pushes (created, assigned) name one page and the router's pickup-task link, by task id, names a different one (`PICKUP_TASK_DRILLDOWN` vs `NETBOX_RECOVERY_TASK_DRILLDOWN`). The CSP app's page handler covers neither, only install and restore, so both silently stay on Home. The payout page is "not yet implemented" and also stays on Home. Other Netbox links open the Netbox tab home; any other unrecognised link to the CSP app's web domain lands on Home. Opened outside the app (app not installed, or a chooser or browser because link verification is not live), the domain serves an empty page.
- **Consequence:** The CSP must hunt for the pickup in the feed; a delivered notification can't be read as a task opened, and link analytics count the pickup link as opened in app (ISS-NBREC-222).
- **Interaction risk:** Unify on one page name across the notification service, the link route and the page handler; the Technician's app already handles the push name. Wiring one name leaves the other dead. The fix is a handler for the existing page plus an app release, not a new route. Whether link verification is live in prod is UNKNOWN.

### ISS-NBREC-194 · The order block on exiting CSPs compares against a value that never occurs · BUG · S2 · CONFIRMED-IN-CODE · 08-after-recovery   [LANDMINE]
- **Symptom:** A CSP actively exiting can still order new Netboxes, though a check exists meant to stop this.
- **Mechanism:** The order-time check compares exit status against a value the exit system never returns, so the block never triggers, and fails open on error.
- **Consequence:** Exiting CSPs keep accumulating Netboxes that later feed the exit write-off problem.
- **Interaction risk:** Do not reuse this comparison as a working exit guard; a fix must match real exit status values and fail closed.

### ISS-NBREC-195 · A Netbox swapped through an internal admin tool is never recorded in custody · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 01-start   [LANDMINE]
- **Symptom:** After certain Netbox swaps, the later pickup task still names the old Netbox, not the one now at the home.
- **Mechanism:** Some swap paths update other records but never reach the custody system, which keeps believing the old Netbox still serves the connection.
- **Consequence:** The wrong Netbox gets a pickup while the right one sits uncollected, possibly accruing charges.
- **Interaction risk:** Do not trust custody's recorded Netbox as the one physically present; reconcile against the swap record first.

### ISS-NBREC-196 · Deactivating a connection mid-swap leaves the pickup naming the removed Netbox · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 01-start   [LANDMINE]
- **Symptom:** Deactivating a connection during a brief in-progress swap leaves the pickup naming the Netbox just removed, not the one now at the home.
- **Mechanism:** Deactivation fails the in-progress swap without undoing the already-completed physical exchange, so custody keeps the old Netbox on the connection.
- **Consequence:** The Netbox actually at the customer gets no pickup and may accrue charges.
- **Interaction risk:** Do not assume the pickup's named Netbox is physically present whenever a swap record exists, even a failed one.

### ISS-NBREC-203 · After a photo rejection the CSP app offers only more photos, never the scan from the task's main doors · CONFLICT · S2 · CONFIRMED-IN-CODE · 04-proof-verification
- **Symptom:** A CSP whose first recovery photos are rejected, and who still holds the Netbox, gets sent straight back into the photo wizard from the task's main button and overflow item: the main button "फोटो फिर भेजें" (resend photos) and the overflow item "Ticket resolve करें" (resolve ticket). The task never offers the scanner again, so the second attempt is photos again, judged the same way.
- **Mechanism:** intent unknown. The CSP app's start-work step picks its destination from the task's reason code. A retry rejection (`VERIFICATION_REJECTED_RETRY`) goes to the photo wizard; every other code goes to the scanner. The photo screens have no route to the scanner. TAS itself still accepts a scan confirmation from this state, and a scan uses no photo attempt. Outside the task detail, the Connections view's closing row opens the older pickup flow with its own scanner (ISS-NBREC-212), and the Netbox-tab custody scan remains.
- **Consequence:** A CSP who could prove the Netbox in seconds by scanning is pushed into further photo attempts, toward the final-rejection dead end (ISS-NBREC-03) and the ₹200 charge paths that follow it. From the task's main doors the scan is unavailable from the first rejection onward, not only after the final one.
- **Interaction risk:** Do not assume a rejected task can fall back to the scan from the CSP app's main doors (the connections door re-offers the older flow's scanner, ISS-NBREC-212; the Technician's app differs). A design that re-offers the scan has to change the start-work routing itself, not only a button, and keep the attempts-used block (ISS-NBREC-03) consistent with it, since that block currently stops the scan as well.

### ISS-NBREC-204 · The scan's label-text check can reject the right Netbox · BUG · S2 · NEEDS-PROD-DATA · 03-field-recovery
- **Symptom:** A CSP holding the correct Netbox can point the camera at its barcode repeatedly and never get a match. When the 7-second attempt runs out, they are offered only another scan or "नेट बॉक्स की फ़ोटो अपलोड करें" (upload a Netbox photo), under a tip that blames the barcode (ISS-NBREC-224), and end up in photo review.
- **Mechanism:** A barcode that matches the task's Netbox is still rejected unless the same camera frame also shows at least 7 of 27 expected label words. The text recogniser reads Latin script only, so the 9 Hindi words can never count. In practice 7 of the 18 Latin words (port labels, the brand name, the helpline number, payment-app names) must be legible in the same frame as the barcode. The barcode is accepted without the check only when text recognition itself errors. Both apps apply the same gate (same words, threshold and Latin-only recogniser); in the Technician app a rejection leaves only a phone debug line. The gate is `deliberate`: code calls it anti-fraud against paper or on-screen copies. That the Hindi words can never match is `accidental`.
- **Consequence:** Genuine recoveries can be forced off the instant, ₹50 scan path into photo review, with its delays, rejections and attempt cap (ISS-NBREC-03, ISS-NBREC-203). Guidance alone cannot remove it (the 9 Hindi words can never count toward the 7-of-27 threshold), but today's fail-sheet tip ("barcode must be clearly visible" / "scan in good lighting") names the wrong cause, so correct guidance (fit the whole label in frame) can reduce, not eliminate, the rejection rate. How often it happens depends on the Netbox label layout and the phone camera, which code cannot settle. TAS scan log lines show it only as marker text: a barcode text carrying "(rejected — text verification failed)" or an OCR text starting "REJECTED (text verify)". The reason field reads `ID_NOT_FOUND` for these (ISS-NBREC-223), and only the last frame of each 7-second attempt is logged, so this undercounts.
- **Interaction risk:** Do not read repeated scan failures as proof that the CSP lacks the Netbox, or as only a guidance problem. ISS-NBREC-42 is the opposite failure, a check too weak against fakes. Tightening the check worsens this issue, and loosening it worsens ISS-NBREC-42; a design must weigh both. A barcode-only route already exists: the Netbox-tab custody scan accepts a decoded barcode with no text check and closes a recovering Netbox's pickup with ₹50, so loosening the task-scan gate adds little fraud exposure beyond today's (ISS-NBREC-225).

### ISS-NBREC-207 · Turning the TAS scheduler on gives no badge to pickups already open · DORMANT · S2 · CONFIRMED-IN-CODE · 02-pickup-assignment
- **Symptom:** If TAS's scheduler flag (off in the in-repo prod config) is turned on, only pickups created afterwards ever become urgent or overdue in TAS. Pickups already open stay normal for good; the CSP app shows them overdue only on the group line (gateway fallback) and on the detail's phone-clock pill; v2 group-list rows stay untinted. TAS never marks them urgent.
- **Mechanism:** The urgent and overdue timers are one-shot, armed only at task creation for a fixed number of hours after it; the photo-review timeout is armed only at photo submit. With the flag off, arming only writes a log line, and nothing arms them later: no reconcile, backfill or sweep.
- **Consequence:** Enabling the flag escalates none of the backlog. TAS's badge state and attention log under-count urgent and overdue pickups, and photos submitted while it was off never time out. Asset Custody's 30-day sweep is the opposite: it acts on every overdue Netbox at once (ISS-NBREC-01).
- **Interaction risk:** A rollout gate, not a ban (ISS-NBREC-01). A design that turns the scheduler on (badges, reminders, escalation) needs its own backfill for open tasks. Do not read TAS's normal badge as "not overdue" for tasks created while the flag was off; compare the deadline with the current time.

### ISS-NBREC-214 · A stale pickup record closed on replacement reads as a recharged, recovered customer · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 01-start
- **Symptom:** A new pickup request can arrive for a Netbox whose open legacy pickup record is more than 50 days old. The old record is then closed as recovered, with the system comment "ticket marked closed by customer_recharged key", and its Kapture copy moves to closed. Nobody recharged and nothing was collected.
- **Mechanism:** The replacement reuses the generic close routine built for the recharge case. That routine always writes the recovered resolution and the recharge comment, and pushes the comment and a closed sub-status to Kapture. When the record was with a CSP, it also tells the legacy task side to mark the CSP's task resolved with a score. Nothing is sent to the customer backend, so no refund or state change follows. Intent unknown.
- **Consequence:** Wiom CX users see in Kapture a closed "recharged" record for an abandoned pickup. What the resolved-with-score message does is UNKNOWN because the legacy task side is not readable, so a CSP may be credited for a pickup that never happened (inferred).
- **Interaction risk:** The 50-day replacement writes all three of these: the recovered resolution, the recharge comment and Kapture's closed status. None of them on a legacy pickup record is evidence of a customer recharge or a completed pickup. Sibling: ISS-NBREC-28.

### ISS-NBREC-216 · The pickup's map link searches the address text, not the customer's stored location · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 03-field-recovery
- **Symptom:** In both the CSP app and the Technician app, "view map" on a pickup opens Google Maps with a search for the displayed address words. A vague or ambiguous address can put the pin somewhere other than the customer's home.
- **Mechanism:** Both apps build a free-text map search from the address string. The pickup record also holds the id of the customer's saved address, which the customer backend can resolve to coordinates, and that id reaches the gateway's pickup detail. Neither app uses it. The install task's detail navigates by coordinates when it has them. Intent unknown.
- **Consequence:** A CSP or Technician can go to the wrong place and then report the customer unreachable or the address wrong. Neither the task nor the payout records that navigation was the cause.
- **Interaction risk:** Do not assume that a CSP who went to the address reached the customer's location. Resolving the stored address id to coordinates happens today only in the customer backend, and the pickup's address is a snapshot taken at creation, never refreshed. When the address itself is missing, see ISS-NBREC-217.

### ISS-NBREC-217 · With no customer address, the CSP app shows the locality, often a zone code or "UNKNOWN", as the address and maps it · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 02-pickup-assignment
- **Symptom:** When the address lookup failed at task creation, the pickup detail's location section in the CSP app still shows the task's locality as if it were the customer's address. That locality is the raw stored value: a numeric or "zone_" zone id, or the literal "UNKNOWN"; the detail path does no zone-name lookup (only feed rows get one). Its "view map" link searches for it.
- **Mechanism:** On a failed lookup, TAS stores no address and sets the locality to the zone id, or to "UNKNOWN" when there is no zone. The gateway's detail also falls back to that raw locality. The CSP app's detail falls back from customer address to locality. The app's guard that hides zone codes and "UNKNOWN" applies only to feed rows, not to the detail. The Technician app shows no address in this case. Intent unknown.
- **Consequence:** The CSP gets a confident-looking address that points nowhere and navigates to a search for it, a direct source of "the address doesn't match" calls (inferred).
- **Interaction risk:** The address snapshot is never refreshed after creation, so a display-only fix leaves the CSP with no address at all. This extends ISS-NBREC-185, which covers feed rows and listing only.

### ISS-NBREC-218 · A confirmed recovery records which CSP, never which member · DATA-INTEGRITY · S2 · CONFIRMED-IN-CODE · 03-field-recovery
- **Symptom:** Once a pickup is confirmed recovered, no server record shows whether the owner or a team member collected and scanned the Netbox, or which member.
- **Mechanism:** The recovery-confirmed request carries only an optional proof reference. TAS's task update, its recovery-confirmed event, Asset Custody's audit row and the payout all name only the CSP; the audit row's trigger field holds the recovery method. The token the gateway verifies and forwards to TAS carries the member id, but this command does not read it. The only member trace is the app-analytics identity on each app's recovery event. The Technician app fires that event when the photo flow returns, whether or not the server accepted the confirmation. Intent unknown.
- **Consequence:** Neither Wiom CX or Wiom Ops users nor the CSP owner can attribute a recovery, or a disputed one, to a member from server data.
- **Interaction risk:** Member-level credit, payout splits or accountability cannot rest on existing records; the actor has to be captured at the confirmation command. Do not use the timeline's actor field (ISS-NBREC-220) or the Technician analytics event as proof that the server accepted a recovery. Siblings: ISS-NBREC-113, ISS-NBREC-210.

### ISS-NBREC-221 · TAS's "completed" event fires only on custody-driven closures · CONFLICT · S2 · CONFIRMED-IN-CODE · 04-proof-verification
- **Symptom:** A pickup completed through a Wiom Ops approval or the CSP's own task scan never emits TAS's candidate-completed event. Only closures that custody drives emit it: the Netbox-tab custody scan and a warehouse return.
- **Mechanism:** Task-scan and Ops-approval completions run through TAS's recovery-confirmed command, which publishes only the recovery-confirmed event. An Ops approval first publishes the verification-approved event while the task is still awaiting verification. An advisory automated approval, which completes nothing, publishes that same event; the two differ only by a "manual-override-" prefix on the causation id. Custody-driven closures publish both the completed and the recovery-confirmed events. Intent unknown.
- **Consequence:** Nothing subscribes to the completed or approved events today (ISS-NBREC-153), so no one loses yet. Any consumer wired to them would miss completions or fire on non-completions.
- **Interaction risk:** A completion push, metric or close-out keyed on candidate-completed misses Ops approvals and task scans. One keyed on verification-approved also fires on advisory approvals. The recovery-confirmed event is the one signal present on every completion.

### ISS-NBREC-223 · The scan log loses the label-gate rejection reason · BUG · S2 · CONFIRMED-IN-CODE · 03-field-recovery
- **Symptom:** When the label-text check rejects a matching barcode, the scan-attempt line TAS stores says the Netbox id was not found, not that the label check failed.
- **Mechanism:** The CSP app's scanner reports the label-check failure, then a debug callback for the same frame overwrites the stored result with a generic id-not-found and no id read. Only the last frame of each 7-second attempt is logged. The rejection survives only as marker text in the barcode or OCR text fields. On any non-match the id-read field is empty; a different Netbox's id appears only in the raw barcode text, alongside any other barcode in the frame. Intent unknown.
- **Consequence:** ISS-NBREC-204 cannot be measured from the reason field; counts from marker text undercount.
- **Interaction risk:** Do not read id-not-found scan lines as "wrong or unreadable Netbox". The Technician's app sends no scan attempts at all (ISS-NBREC-209).

### ISS-NBREC-224 · The scan fail sheet blames the barcode when the barcode matched · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 03-field-recovery
- **Symptom:** Every failed task scan shows one sheet: "स्कैन पूरा नहीं हो पाया, फिर से कोशिश करें" (scan didn't complete, try again), with tips that the barcode must be clearly visible and to scan in good light, and "दोबारा स्कैन करें" (scan again) / "नेट बॉक्स की फ़ोटो अपलोड करें" (upload a Netbox photo).
- **Mechanism:** The same sheet serves no read, the wrong Netbox, a matched barcode rejected by the label check (ISS-NBREC-204), and a proof upload failing after a match. Intent unknown.
- **Consequence:** After a label-check rejection the barcode tip pushes the CSP to frame less label text, making the next rejection likelier; after an upload failure it suggests the scan itself was wrong.
- **Interaction risk:** A copy fix needs the scanner to tell the causes apart; today it does not keep the reason (ISS-NBREC-223).

### ISS-NBREC-225 · Task scan and custody scan apply different acceptance rules to the same barcode · CONFLICT · S2 · CONFIRMED-IN-CODE · 03-field-recovery
- **Symptom:** The task scan rejects a matching barcode unless the frame also shows 7 of 27 label words; the Netbox-tab custody scan accepts the same barcode with no text check.
- **Mechanism:** The task scanner's code comment calls the gate anti-fraud against paper or screen copies. The custody scanner's comment rejects it: gating barcodes dropped genuine Netboxes silently, no threshold over sticker text can tell a real device from a photocopy of its label, and the anti-fraud control is the captured frame. It checks text only for an id read from the printing.
- **Consequence:** A CSP failing the task scan can close the same recovering Netbox's pickup, with ₹50, from the Netbox tab.
- **Interaction risk:** The two comments record opposite decisions; neither is the settled policy. A fraud rule built on the task-scan gate is bypassed by the custody scan.

### ISS-NBREC-228 · A lapse-collected customer can be archived out of reach of their own refund · BUG · S2 · SUSPECTED · 07-customer-refund, 08-after-recovery
- **Symptom:** A customer whose Netbox was collected after a lapse pickup is owed a refund that waits for a UPI ID. They may no longer be able to give one. If they come back, they appear as a new account.
- **Mechanism:** intent unknown. The lapse start (R15, and R25 if it runs, ISS-NBREC-46) creates the refund order with no UPI ID. Unless the customer added one first, "picked" therefore leaves the order waiting for UPI. Thirty minutes later, archival renames the customer's mobile, deletes their WiFi credentials and bookings, and deletes the mapping from their login to their account in the customer login service. The refund service would still accept a UPI ID on the old order. Whether the same login can still reach that order is UNKNOWN, because the login service is not readable. `implemented` up to the mapping delete; unreachability is `inferred`.
- **Consequence:** The customer can lose their whole deposit refund with no notice. The money stays with Wiom, and the order sits in waiting for UPI indefinitely.
- **Interaction risk:** Blocking the recharge forfeit (ISS-NBREC-26) does not by itself let an archived customer add a UPI ID. Three routes exist: collect the UPI ID before archival, hold archival while an order waits for UPI, or give the customer a way in that does not depend on the old login. Do not treat a returning customer's new account as continuing the old one's order or deposit terms.

### ISS-NBREC-231 · Never-installed connections sit forever in the CSP's "closing" list, promising a pickup · DISPLAY-MISMATCH · S2 · CONFIRMED-IN-CODE · 01-start, 08-after-recovery
- **Symptom:** A CSP's "बंद हो रहा है" (closing) list fills with connections that were never installed. Its subtitle reads "इनका नेट-बॉक्स वापस लेना है" (their net-box needs to be picked up). No pickup task ever comes, and the rows never leave.
- **Mechanism:** `implemented`. Connection Lifecycle also moves connections into pending deactivation before install. Three routes do this: a customer booking cancel (`USER_CANCELLATION`), install retry exhaustion (`RETRY_EXHAUSTION`), and the exit fan-out, which covers the exiting CSP's requested and pending-install connections. The CSP stays attached, and the closing list selects only by CSP and state. With no deployed Netbox, Asset Custody rejects the signal as unlinked or skips it, so no pickup is raised, which is correct. These reasons cannot be rescued, and no finaliser runs (ISS-NBREC-07), so the rows remain. Intent unknown.
- **Consequence:** The CSP is shown pickups that will never exist, mixed in with real ones. Any count of "pending deactivation with no pickup task" is inflated by cancelled bookings and failed installs.
- **Interaction risk:** Do not read every no-task pending deactivation as a dropped recovery start (ISS-NBREC-08). First split it by previous state and deactivation reason. A fix that routes every no-task case to Wiom Ops would queue every cancelled booking. A cheaper option is to label or exclude never-installed rows in the closing list, or to finalise them. Sibling of ISS-NBREC-07.

## S3

| ID | Stage | Issue | Status |
|---|---|---|---|
| ISS-NBREC-34 | 06-csp-money | Each Netbox gets a one-shot timer at recovery start plus the window, but its handler is a global sweep. A Netbox with no timer of its own (entered while the scheduler was off, or a Blocked-pickup re-entry, ISS-NBREC-11) is lost only when another Netbox's timer, the backfill endpoint or an outside caller runs the sweep, so its loss can land late (never early). | CONFIRMED-IN-CODE |
| ISS-NBREC-39 | 03-field-recovery | The specific reason a CSP gives for not completing a pickup is kept on no server record (TAS keeps the free text as a cancellation note and the code only in a log line), so refused, unreachable, wrong-address and damaged cases can't be told apart from server data. Both apps send the reason per task to app analytics before the call; joined to TAS cancellations, that recovers it, minus taps the server never accepted (ISS-NBREC-97). | CONFIRMED-IN-CODE |
| ISS-NBREC-42 | 03-field-recovery | Against fakes the on-site scan's supporting text check is weak: it is skipped outright when text recognition errors, and retries are unlimited. The custody scan has no text check on barcodes at all (ISS-NBREC-225). Its opposite failure, genuine Netboxes rejected, is ISS-NBREC-204. | CONFIRMED-IN-CODE |
| ISS-NBREC-49 | 06-csp-money | A blocked-pickup recovery is recorded internally as a move into the deployed state rather than into recovery, so the audit trail and the live custody record disagree. | CONFIRMED-IN-CODE |
| ISS-NBREC-53 | 06-csp-money | The non-recovery charge shown to the CSP and the amount actually charged come from two separate, unlinked settings that happen to match today. | CONFIRMED-IN-CODE |
| ISS-NBREC-57 | 06-csp-money | The rollout flag meant to control the carry-fee allowance and age limit only changes which Netboxes accrue it, not whether the allowance or limit apply at all. | CONFIRMED-IN-CODE |
| ISS-NBREC-58 | 06-csp-money | The real recovery payout amount and carry-fee rate used in production cannot be confirmed from code; a missing configured value would stop the service outright. | NEEDS-PROD-DATA |
| ISS-NBREC-76 | 08-after-recovery | Whether the older pickup path still runs end to end beyond its first step is unknown; the downstream systems that would confirm it are not readable. | NEEDS-PROD-DATA |
| ISS-NBREC-94 | 02-pickup-assignment | The Wiom Ops team's pickup filter list has no option to find pickups a CSP has not yet acknowledged, although the underlying state exists. | CONFIRMED-IN-CODE |
| ISS-NBREC-95 | 07-customer-refund | The Wiom Ops team's customer-return screen offers no action to raise a pickup, retry a payout, or correct a payment detail, though some of that capability exists elsewhere. | CONFIRMED-IN-CODE |
| ISS-NBREC-96 | 02-pickup-assignment | The pickup's stated deadline and its urgency timers are anchored to different clocks, so the two can disagree about whether a task is overdue. | CONFIRMED-IN-CODE |
| ISS-NBREC-97 | 03-field-recovery | The CSP app shows a task as closed before the not-completed report is actually confirmed by the backend, briefly misleading on a call that can still fail. | CONFIRMED-IN-CODE |
| ISS-NBREC-98 | 04-proof-verification | The pickup's on-screen update history skips closing, approval, and (re)assignment events entirely, so it reads as incomplete once a task ends. | CONFIRMED-IN-CODE |
| ISS-NBREC-99 | 03-field-recovery | A "resolve" action is offered to the CSP in states where attempting it will simply fail, inviting a retry that can never succeed. | CONFIRMED-IN-CODE |
| ISS-NBREC-100 | 02-pickup-assignment | Overdue is decided four ways. (1) The group line: the gateway marks it when TAS's threshold is overdue or the deadline has passed. (2) Group-list rows on the current (v2) app: the raw TAS threshold, tinted only if TAS's scheduler set it, plus the app's countdown on not-started rows only. (3) The detail banner: the gateway's synthesis on the threshold only. (4) The detail's "कब तक करना है?" (by when?) pill: the app compares the deadline with the phone clock, red past it, orange under 4 hours, on every non-passive state including delegated. A single owner of "overdue" needs app changes as well as gateway changes. | CONFIRMED-IN-CODE |
| ISS-NBREC-101 | 02-pickup-assignment | A delegated pickup never shows as overdue on its own row: on the current (v2) app rows bypass the gateway synthesis entirely (raw TAS threshold); on v1 and the Technician's app the synthesis maps an under-way pickup held by a team member to a delegated-in-progress state. | CONFIRMED-IN-CODE |
| ISS-NBREC-103 | 04-proof-verification | Approved pickups are still counted as "being verified" until a recovery is confirmed | CONFIRMED-IN-CODE |
| ISS-NBREC-104 | 03-field-recovery | "Start pickup" asks whether the Netbox is already back in hand, but only on the primary button. The overflow resolve, choosing "myself" and delegation all acknowledge without asking, so the acknowledged time means possession only on that path and delegation time for delegated pickups. Do not read it as possession time. | CONFIRMED-IN-CODE |
| ISS-NBREC-106 | 02-pickup-assignment | A Technician removed from a pickup is never told, and the task just vanishes from their feed | CONFIRMED-IN-CODE |
| ISS-NBREC-107 | 04-proof-verification | Photo proof carries no location and no working OCR flag, so fraud checks on it are impossible | CONFIRMED-IN-CODE |
| ISS-NBREC-108 | 05-reversal | A rescue can leave the connection paused when no recharge window is open yet | NEEDS-PROD-DATA |
| ISS-NBREC-109 | 02-pickup-assignment | The reason a connection was deactivated never reaches the pickup task, so all pickups look alike | CONFIRMED-IN-CODE |
| ISS-NBREC-111 | 01-start | Asset Custody's duplicate check for deactivation never matches, so replays aren't caught and an in-flight device swap can be left pointing at the wrong Netbox | CONFIRMED-IN-CODE |
| ISS-NBREC-113 | 03-field-recovery | A report-unable loss records no actor, so who marked it is blank | CONFIRMED-IN-CODE |
| ISS-NBREC-114 | 06-csp-money | Scan-confirmed payouts carry no connection reference (money itself is correct). Every payout carries the Netbox id, so it can be matched to a Netbox, never to a task or a member | CONFIRMED-IN-CODE |
| ISS-NBREC-115 | 06-csp-money | The ₹50 payout is deduplicated once per event, not once per Netbox, so a legitimate re-entry earns again with no "once per spell" concept | CONFIRMED-IN-CODE |
| ISS-NBREC-116 | 06-csp-money | Every recovery payout is recorded as wallet type `RECOVERY_RETURN` ("Recovery Payout — Customer Return"), even a pickup: Payment Settlement compares the credit sub-type Compensation sends against a recovery-method name, so it never matches. The CSP app shows "राउटर पिकअप" (Router pickup), so the defect shows in data, not on screen | CONFIRMED-IN-CODE |
| ISS-NBREC-117 | 06-csp-money | Warehouse-return payouts send no notification (no flow produces customer-return payouts) | CONFIRMED-IN-CODE |
| ISS-NBREC-118 | 06-csp-money | "₹50 added to your wallet" is shown right after the scan, before the payout is decided, and is always a hard-coded ₹50, not the configured payout: the app reads a commission field the gateway sends empty for every pickup; the photo-approval reward dialog does the same | CONFIRMED-IN-CODE |
| ISS-NBREC-119 | 06-csp-money | The "recovery complete" banner never shows the amount earned | CONFIRMED-IN-CODE |
| ISS-NBREC-120 | 06-csp-money | Non-repairable damage would be charged the flat ₹200 non-recovery value instead of an age-based amount (path currently unreachable) | CONFIRMED-IN-CODE |
| ISS-NBREC-121 | 06-csp-money | Damage and loss pricing put a Netbox at exactly 12/24/36 months in different age bands (harmless unless pricing config changes) | CONFIRMED-IN-CODE |
| ISS-NBREC-122 | 08-after-recovery | The write-off sweep can never fire while the retrieval-timeout window is shorter, so overdue retrievals are lost rather than written off | NEEDS-PROD-DATA |
| ISS-NBREC-123 | 08-after-recovery | Custody reports a write-off liability "cleared" that no ledger ever held, and a later reversal could target the wrong settled loss for the same CSP | CONFIRMED-IN-CODE |
| ISS-NBREC-125 | 06-csp-money | The ₹50 recovery payout has no restriction, fraud-hold, suspension or already-exited check before paying. An existing hold mechanism is not consulted: Enforcement OS's FPV raise places a wallet hold that blocks withdrawals, but the payout path never checks it. | CONFIRMED-IN-CODE |
| ISS-NBREC-126 | 06-csp-money | Found-after-loss (scan or self-revert), accept-return and post-LOST recoveries pay the CSP nothing; a rescue keeps the Netbox at the home and correctly pays nothing | CONFIRMED-IN-CODE |
| ISS-NBREC-127 | 06-csp-money | Tax withholding on recovery credits depends on two flags that default to off, with production values not visible in code | NEEDS-PROD-DATA |
| ISS-NBREC-129 | 06-csp-money | When the free-holding allowance can't be computed, the carry fee silently pauses until the age limit instead of charging or exempting | CONFIRMED-IN-CODE |
| ISS-NBREC-130 | 06-csp-money | The carry-fee overflow sweep on wallet credits never finds anything to sweep, because nothing writes that category of due | CONFIRMED-IN-CODE |
| ISS-NBREC-131 | 06-csp-money | A scheduled refund's "credit due date" field is always empty, so no screen can yet show when a reversed charge credits back. | CONFIRMED-IN-CODE |
| ISS-NBREC-132 | 06-csp-money | Two refund notifications store the refunded amount under a field name that reads as "deducted"; the value itself is correct, but message copy built on the name could describe a refund as a charge. | NEEDS-PROD-DATA |
| ISS-NBREC-133 | 03-field-recovery | The CSP app's optimistic "in custody" confirmation after accepting a return disagrees with the backend's actual, non-cancellable return state; currently unreachable in the live flow, so no visible effect today. | CONFIRMED-IN-CODE |
| ISS-NBREC-134 | 08-after-recovery | The device-return-requested signal fires from only a few entry points and is read by nothing downstream, so most ways a Netbox enters the return queue produce no event at all; how pickup then gets scheduled for those paths is unclear. | CONFIRMED-IN-CODE |
| ISS-NBREC-135 | 02-pickup-assignment | Every pickup action is labelled with the same blanket permission rather than a per-action one, so the label carries no information about who may actually act; real enforcement (where it exists) lives elsewhere. | NEEDS-PROD-DATA |
| ISS-NBREC-136 | 04-proof-verification | The Hub's pickup screen opens for broader staff than its stated permission implies, including by direct link with no server-side check at all; actions that change state are gated only on-screen. | CONFIRMED-IN-CODE |
| ISS-NBREC-137 | 07-customer-refund | The cooldown on resending a UPI-details reminder is enforced only in the requesting browser, so a different browser, agent or cleared storage can resend it immediately. | CONFIRMED-IN-CODE |
| ISS-NBREC-139 | 07-customer-refund | The late-fee message sent at order creation is computed against a fee that is normally zero at that moment, so it effectively never fires then; a configuration with a fee from day zero would instead send two conflicting messages together. | CONFIRMED-IN-CODE |
| ISS-NBREC-144 | 07-customer-refund | A payout's own reported amount is understated by a hundredfold because it is treated as a smaller currency unit than it was stored in; no current reader is affected, but any future reconciliation reading the event would misread it. | CONFIRMED-IN-CODE |
| ISS-NBREC-145 | 07-customer-refund | Three customer messages meant to show the next late-fee deadline instead repeat the current one, because the correct value is computed but never used. | CONFIRMED-IN-CODE |
| ISS-NBREC-146 | 07-customer-refund | The backend that stores a CSP's payout UPI ID accepts any string shaped like one, without verifying it with the payment provider; only the app's own entry screen performs a real check. | CONFIRMED-IN-CODE |
| ISS-NBREC-148 | 07-customer-refund | A field-name mismatch drops the CSP's mobile number from security-deposit order creation (masked because the receiving side looks it up itself), and a separate response-type mismatch makes the caller log a false failure even when the order was created. | CONFIRMED-IN-CODE |
| ISS-NBREC-149 | 01-start | Deeplinks and chat prompts that open the Netbox-return flow skip the eligibility checks the in-app return option enforces (deposit present, right connection state), so an otherwise-ineligible customer reaching one could start a return and a zero-value order. A chat "don't return" button also exists; tapping it only triggers a chat message flow; no backend acts on it, so neither R15 nor the pickup stops. Which messages carry it, and whether its reply implies the customer may keep the Netbox, is UNKNOWN. | CONFIRMED-IN-CODE |
| ISS-NBREC-150 | 01-start | A pickup-created signal is consumed by a second path that re-runs the same pickup routine, re-issuing the pickup request and a repeat deactivation; worst case is a duplicate action rather than a loop, since downstream has no repeat-request check. | NEEDS-PROD-DATA |
| ISS-NBREC-151 | 02-pickup-assignment | Pickup-related money notifications (the payout, wallet deductions, deposit top-up and breach alerts) reach only the CSP owner and senior manager, while the pickup task itself and its deduction notice also reach the ordinary manager, who is then left uninformed about money tied to work they were asked to do. | CONFIRMED-IN-CODE |
| ISS-NBREC-153 | 02-pickup-assignment | Six of TAS's ten pickup events have no subscriber (acknowledged, proof submitted, verification approved, verification rejected, completed, failed), so the CSP and Technician get no notification when proof is judged or a task finishes or fails. Urgent and overdue are not events at all: the timer handlers only change the badge, attention clock and timeline, so a deadline push needs either a new TAS event or a notification-side timer like restore's SLA warning, which the notification service schedules from the created event's deadline and cancels on close (its scheduler flag is also false in prod yml). "Completed" fires only on custody-driven closures; the recovery-confirmed event is the one signal on every completion (ISS-NBREC-221). | CONFIRMED-IN-CODE |
| ISS-NBREC-155 | 06-csp-money | Wiom Ops cannot mark a Netbox that is mid-recovery as lost through the Hub, whatever the backend allows, because the Hub keeps its own separate, hard-coded list of markable states that omits that one. | CONFIRMED-IN-CODE |
| ISS-NBREC-157 | 06-csp-money | The configurable window for correcting a blocked pickup accepts any value, so its intended minutes range is not enforced; too small a value raises false alerts, too large a value delays them for hours. | CONFIRMED-IN-CODE |
| ISS-NBREC-158 | 02-pickup-assignment | Asset Custody holds its own copy of the recovery window, but nothing reads it; the live pickup deadline comes from a separate copy of the same window kept elsewhere, so the two can silently disagree. | CONFIRMED-IN-CODE |
| ISS-NBREC-159 | 06-csp-money | Carry-fee timing and loss-settlement timing are each driven by their own, separately configured monthly schedule with no shared source, despite an assumption elsewhere that they move together; whether the two currently agree is unconfirmed. | NEEDS-PROD-DATA |
| ISS-NBREC-160 | 02-pickup-assignment | After a pickup finishes, the CSP app tells the CSP it will close automatically within a fixed number of hours, but nothing enforces that: the finished task can stay visible for up to a month, or disappear sooner, driven by an unrelated setting. | CONFIRMED-IN-CODE |
| ISS-NBREC-161 | 02-pickup-assignment | The pickup summary card has no line for "Wiom is handling this pickup directly," because no pickup state or flag currently represents that situation, even though the experience calls for one. | CONFIRMED-IN-CODE |
| ISS-NBREC-162 | 02-pickup-assignment | A dormant NBREC-specific pickup detail screen, with an explicit acknowledge step and an attempts-used counter, is commented out in source: no runtime, remote or build flag, so every build since then shows the generic task detail and CSPs see neither. Restoring it takes a code change and an app release. In both screens report-unable sits only in the overflow menu. The dormant screen covers fewer states than the live one (ISS-NBREC-202). | CONFIRMED-IN-CODE |
| ISS-NBREC-163 | 08-after-recovery | Four backend actions that would record a Netbox as internally recovered, recovered late, or damage-classified have no caller anywhere in reachable code, so those paths and the damage charges they would trigger never run; affected Netboxes instead sit until a timeout marks them lost. | CONFIRMED-IN-CODE |
| ISS-NBREC-164 | 07-customer-refund | Three per-location settings meant to control refund timing, self-drop visibility and CSP turnaround are stored and editable but read by nothing, so changing them has no effect on any of those behaviours. | CONFIRMED-IN-CODE |
| ISS-NBREC-165 | 07-customer-refund | A message-queue path for when a customer's Netbox recovery starts and resolves was declared on the customer-deposit side but never wired to a listener; the live path today is still the synchronous call from the customer app's backend. | CONFIRMED-IN-CODE |
| ISS-NBREC-166 | 01-start | The connection-keyed deactivation signal the shared contract names the customer app as producing has no actual producer anywhere in code; the signal that is actually live is a differently-keyed one that skips its guards. | CONFIRMED-IN-CODE |
| ISS-NBREC-167 | 08-after-recovery | A wide set of status, reason and anomaly values across the pickup, custody, wallet and deactivation records are defined but never written in live code, and one deactivation reason that is written is not itself a member of its own reference list, so filters or lookups keyed on these values can silently return nothing. | CONFIRMED-IN-CODE |
| ISS-NBREC-168 | 06-csp-money | Two CSP app screens reachable only in debug builds show static, hard-coded payout-and-charge outcomes that contradict what a real recovery scan actually does on the live backend. | CONFIRMED-IN-CODE |
| ISS-NBREC-169 | 04-proof-verification | Wiom Hub's reject-photo dialog checks only that a reason was entered, not its length, so a reason failing the backend's character-count rule produces an avoidable error and the Wiom Ops user must retype it. | CONFIRMED-IN-CODE |
| ISS-NBREC-171 | 01-start | The live customer-initiated deactivation handler assumes exactly one active or paused connection for the customer; when the customer has none or several, it only throws and logs, so no deactivation happens for those customers. | CONFIRMED-IN-CODE |
| ISS-NBREC-172 | 02-pickup-assignment | The pickup timers, attempt cap and payout amount are plain configuration values with no approval, versioning or hot-reload behaviour behind them, although a code comment still describes the attempt cap as sitting in a managed parameter system that is not actually integrated. | CONFIRMED-IN-CODE |
| ISS-NBREC-173 | 03-field-recovery | A minimum-length rule for the free-text reason on an 'other' report-unable is enforced only by the CSP app and was deliberately dropped from the backend; the Technician's app offers the same option but never sends any text, so those reports carry no explanation at all. | CONFIRMED-IN-CODE |
| ISS-NBREC-174 | 04-proof-verification | Asset Custody's recovery-confirmation request has no proof field, so proof on the TAS routes (scan or photo) never reaches custody. Only the Netbox-tab custody scan's frame is kept, as a link on the custody audit row; no custody signal carries proof. | CONFIRMED-IN-CODE |
| ISS-NBREC-178 | 02-pickup-assignment | The Technician's app has no screen for a pickup that is both delegated and overdue without ever being started; if that combination becomes reachable, the Technician would see no accept, photo or report-unable action at all. | CONFIRMED-IN-CODE |
| ISS-NBREC-179 | 03-field-recovery | The context that would tie a masked phone call to a specific pickup is dropped before it reaches the calling system's logs, so server-side, call attempts can only be matched by phone number and time. The CSP app's call-tapped analytics event (CleverTap) does carry the pickup task, the call method and the acting user, so call taps per pickup and per member are countable from analytics (taps, not connected calls). | CONFIRMED-IN-CODE |
| ISS-NBREC-184 | 08-after-recovery | Netboxes awaiting return are described to the CSP as handed to a visiting Wiom-side collector rather than dropped at a warehouse, but which return type that collection is recorded as is unconfirmed; if it is recorded as a third-party return, a normal CSP return gets flagged as an anomaly and its custody record closes with the wrong disposition. | NEEDS-PROD-DATA |
| ISS-NBREC-185 | 02-pickup-assignment | A pickup's locality is frequently blank or unreadable because the zone-resolution step only handles one id format and the CSP app hides anything else; on one listing path locality is blank outright, so locality search there matches nothing. The pickup detail's own fallback is ISS-NBREC-217. | CONFIRMED-IN-CODE |
| ISS-NBREC-187 | 08-after-recovery | A recovered Netbox counts as free stock toward the CSP's next device order as soon as its Netbox recovery is confirmed, while one still uncollected at the customer does not, creating an unstated incentive to delay pickups that the eventual non-recovery charge only partly offsets. Both still use one slot of Netbox ordering room (Netbox Risk Exposure); only a loss or warehouse return frees it, so report-unable buys the slot back for ₹200, and recovering adds free stock plus carry fee until collected. | CONFIRMED-IN-CODE |
| ISS-NBREC-193 | 02-pickup-assignment | The push notification announcing a new pickup is timestamped with when the Netbox-recovery window began rather than when the task was actually created, unlike every comparable task-created notification, so delayed or replayed processing can backdate the push; the effect on delivery is unconfirmed. | NEEDS-PROD-DATA |
| ISS-NBREC-197 | 03-field-recovery | A scan that finds a Netbox mapped to another CSP writes a flag meant to feed a Wiom support review queue, but nothing consumes the signal it emits and no screen reads the flag, so the CSP is told it was escalated while no one ever reviews it. | CONFIRMED-IN-CODE |
| ISS-NBREC-198 | 06-csp-money | When the system holding the configured CSP payout amount cannot be reached, the display quietly substitutes a hard-coded figure with no indication to the CSP that it is a fallback, so the amount shown can differ from the amount actually paid. | CONFIRMED-IN-CODE |
| ISS-NBREC-199 | 06-csp-money | The CSP payout amount shown on the Netbox's own detail screen and the amount shown on the pickup task screen use two different eligibility windows, one of them a hard-coded figure disconnected from the configured payout window, so the two screens can show contradictory amounts for the same Netbox. | CONFIRMED-IN-CODE |
| ISS-NBREC-200 | 01-start | Service-request intake hard-codes every connection's customer-access state as enabled, so the branches meant to redirect requests from customers whose access is blocked or supply-blocked can never run, and those requests get classified as if access were normal. | CONFIRMED-IN-CODE |
| ISS-NBREC-201 | 03-field-recovery | A recovery confirmation the CSP app gives up on can still complete the pickup. Before it commits, TAS resolves the customer with two synchronous lookups, first Connection Lifecycle and then the customer backend, and neither lookup has its own time limit. The app's request can therefore time out while TAS goes on to commit `COMPLETED`. The app turns that timeout into a success sheet, so the sheet can be true, false or undetermined. If the CSP then scans again, the retry is refused as already closed, and the app returns them to Home with no message. Both outcomes feed the 'did my first scan count?' confusion. Related: ISS-NBREC-181. | CONFIRMED-IN-CODE |
| ISS-NBREC-202 | 02-pickup-assignment | The dormant NBREC-specific pickup detail screen, which ISS-NBREC-162 describes as commented out, covers fewer states than the live screen, not more. If it were restored as it is, it would show an 'unknown' banner with no actions for a self-held overdue pickup, a final rejection (reason `VERIFICATION_REJECTED_FINAL`), a cancelled task, a failed task, and any under-way task whose reason is not 'acknowledged' or 'retry'. It would show a photo-approved but uncompleted task (ISS-NBREC-02) with the same 'recovery complete' banner as a finished one. On a self-held under-way task its only button is 'assign team', with no start or scan. The live screen gives the overdue, approved, final-rejection and cancelled states their own handling. Restoring the dormant screen as it is would regress these states. The Technician's app's live detail screen uses the same surface model. | CONFIRMED-IN-CODE |
| ISS-NBREC-205 | 04-proof-verification | The Wiom Ops reject dialog in Wiom Hub uses "Photos unclear — please resubmit" as its example text. That is the same generic reason the system substitutes when an automated rejection arrives with no reason, so the dialog invites reviewers to retype it (`inferred`), and a staff rejection can read exactly like a system one. As a result, the reason text cannot tell a system rejection from a staff one. Only the rejection-source field can. Historical rejections not covered by its backfill have no source. The backfill marks every historical row carrying that exact text as SYSTEM, so a reviewer who typed it is mislabelled. | CONFIRMED-IN-CODE |
| ISS-NBREC-206 | 08-after-recovery | Asset Custody keeps its own 'connection deactivated' flag. The flag is set when recovery starts, together with clearing the Netbox's current connection, and set again on recovery confirm. All that time, Connection Lifecycle still holds the connection open as `PENDING_DEACTIVATION` (ISS-NBREC-07). So a fifth record, besides task, custody state, connection and inventory, says 'closed' while the connection is open. A consequence: when a CSP proves custody of a lost or written-off Netbox after recovery, the reconfirmation names no connection, and Connection Lifecycle's close-on-reconfirm does nothing for any Netbox that went through recovery. Connection Lifecycle's comment assumes the ordinary recovery flow has already closed the connection, which ISS-NBREC-07 shows it has not (`accidental`). Do not read the custody flag as connection state. | CONFIRMED-IN-CODE |
| ISS-NBREC-208 | 03-field-recovery | A failed report-unable in the Technician's app is silent. The app logs the "unable reported" analytics event first, ignores the server's answer, and returns the Technician to the previous screen whether the report succeeded or failed. No error is shown, the pickup stays open, and the Technician believes it has been handed back; analytics counts the report either way. Counterpart of the false scan success in ISS-NBREC-186. | CONFIRMED-IN-CODE |
| ISS-NBREC-209 | 03-field-recovery | A Technician's scan recovery leaves no real image and no scan-attempt record anywhere. On a match the Technician's app captures no camera frame and uploads only the blank 1×1 image as proof (ISS-NBREC-41). Unlike the CSP app, it sends no scan attempts, matched or failed, to TAS's scan-attempt log. A fix that keeps the frame already captured works only for the CSP app; the Technician's app needs new capture code, and its scan accuracy cannot be measured from the log. | CONFIRMED-IN-CODE |
| ISS-NBREC-210 | 02-pickup-assignment | An acknowledgement records no actor and no task-level time. TAS stores it only as an attention-log row (the time, the acknowledged reason and a fixed "CSP acknowledge" trigger); the task has only an assigned time, and the command receives only the CSP and the task. The acknowledged event has no consumer. Support cannot tell from server records which member acknowledged, or whether it came from start, the overflow resolve or assign; "acknowledged by" cannot be shown without a new field. Sibling of ISS-NBREC-113; see also ISS-NBREC-63. | CONFIRMED-IN-CODE |
| ISS-NBREC-211 | 03-field-recovery | Start or assign can be blocked by an acknowledgement that has already happened. Before start or assign, the CSP app decides whether to acknowledge from the task copy it holds. On the current (v2) feed pickups are not in the Home task list, so this is the detail fetched when the pickup was opened, or the bare row with no reason if that fetch has not landed (on a v1 gateway, the Home-feed card). TAS refuses a repeat acknowledgement, and the app refetches only on success, so every tap shows "स्वीकार नहीं हो सका, दोबारा कोशिश करें" (acknowledgement failed, try again) until the pickup is reopened. Triggers: the detail was opened before a teammate started, an earlier acknowledgement's response was lost, or the detail failed to load. ISS-NBREC-99 covers only the verification states; ISS-NBREC-235 covers the failed assign's display. | CONFIRMED-IN-CODE |
| ISS-NBREC-212 | 03-field-recovery | One pickup can finish through two different flows, depending on how the CSP opened it. The connections view's "closing" row finds the pickup by connection and opens the pickup detail screen with the older family label `NETBOX_RETURN`, which the app sets itself; the screen is built from that lookup alone (`inferred`: the feed folds open pickups into the group card), and its start opens the older pickup flow. Every other live door (the Home group card, the Netbox tab's Accept Return list, Netbox detail "view pickup ticket") opens the same-looking screen as `NETBOX_PICKUP`, where start runs the main path: acknowledgement, the attempts guard and the main scanner. The flows differ in proof (real camera frame vs blank image), acknowledgement handling and screens; nothing on the detail screen says which one the CSP is in. This corrects the earlier claim that the older flow never opens from the pickup detail screen (ISS-NBREC-44). | CONFIRMED-IN-CODE |
| ISS-NBREC-213 | 03-field-recovery | The older pickup flow tells the CSP "नेट बॉक्स का पिकअप पूरा हो गया" (Netbox pickup completed) before anything is complete. That screen is the flow's "verification pending" step: on the connections-row variant it appears the moment a scan matches, before the recovery confirmation returns, and jumps to the photo step if that confirmation fails; it also appears after a photo is submitted, though the photo has only gone to review and can still be rejected. On the Netbox-detail variant, a photo confirm leads instead to a success screen and then a reward screen showing a hard-coded "₹50 for successful pickup"; closing it runs the walk-in return, which pays nothing and leaves the pickup open until a warehouse return (ISS-NBREC-09). See also ISS-NBREC-44, ISS-NBREC-118. | CONFIRMED-IN-CODE |
| ISS-NBREC-215 | 08-after-recovery | ISS-NBREC-29's queue message is not the only bulk close. The legacy ticket service also has an internal-admin bulk close, by record id or by Kapture id, which a code comment marks as temporary and to be used carefully. It closes records as picked, recovered or migrated without notifying the customer backend, so no refund or customer-state change follows. For those three outcomes it stamps the record with `Closed_by` = "Bulk_Cleanup_Script" and sets the admin's user as the updater. That stamp is the only server-side mark separating this admin cleanup from a real collection; the queue-driven bulk close (ISS-NBREC-29) carries none. | CONFIRMED-IN-CODE |
| ISS-NBREC-219 | 06-csp-money | The wallet entry's "पिकअप कन्फर्म" (pickup confirmed at) time is when Compensation processed the payout, not when custody confirmed the recovery. Under event lag or a replay it differs from when the CSP scanned, so matching wallet rows to pickups by this time can fail. Custody's own confirmation time is on its recovery-confirmed event and audit row. | CONFIRMED-IN-CODE |
| ISS-NBREC-220 | 02-pickup-assignment | The actor on each pickup timeline entry is the task's current assignee (the CSP when unassigned), recomputed on every read, not whoever caused the entry. After a re-delegation, every past entry names the new member. A code comment records this as deliberate, to avoid a lookup per entry. No CSP app use of it was found; do not use it for attribution (ISS-NBREC-218). | CONFIRMED-IN-CODE |
| ISS-NBREC-222 | 02-pickup-assignment | Link analytics count the pickup-task link as opened in app while it lands on Home. Every link activation (banner, bell, push link, external link) is logged with the raw link, an outcome (in app, external browser, fallback) and its target; push taps are logged separately. The router reports every page-name result as in app before the page handler, which drops unknown pages, has run (ISS-NBREC-192). | CONFIRMED-IN-CODE |
| ISS-NBREC-226 | 02-pickup-assignment | The detail screen of a delegated pickup shows an on-track INFO banner naming the member beside a "कब तक करना है?" pill the app computes from the phone clock with install-task labels: red "देरी हो गई – जल्द से जल्द करें" (overdue, do it ASAP) past the deadline, orange under 4 hours. The pill is the only per-pickup red a delegated pickup gets. See ISS-NBREC-100, ISS-NBREC-101. | CONFIRMED-IN-CODE |
| ISS-NBREC-227 | 02-pickup-assignment | Group-list rows never show who a pickup is delegated to. On the current (v2) app rows carry the raw TAS state, template and threshold and no assignee name, so a delegated under-way pickup reads "पिकअप शुरू हो गया" (pickup started) exactly like a self-held one. | CONFIRMED-IN-CODE |
| ISS-NBREC-229 | 07-customer-refund | The legacy record never names the person who closed it as "Router Picked", which is the close that releases the customer's refund. A Kapture close stores one constant system id as the updater, plus Kapture's resolution subtype. The Kapture assignee arrives with the webhook but is not stored on this path. The task side stores the CSP's id and a partner comment. The admin bulk close stores the admin's user (ISS-NBREC-215). The queue bulk close sets no new updater (ISS-NBREC-29). So the updater tells close sources apart, but no refund-releasing close can be traced to a CX agent from Wiom's own records. | CONFIRMED-IN-CODE |
| ISS-NBREC-230 | 03-field-recovery | The scan-attempt analytics event is double-counted in the CSP app and fires only on success in the Technician app. The CSP app sends `nbrec_ocr_scan_attempted` twice per attempt under the same name. One copy carries only an outcome. The other carries matched, the attempt number and the scan session. A code comment says the first copy was removed, but it still fires on both match and timeout. The Technician app sends the event only on a match, so its scan accuracy reads 100% by construction. Count CSP-app attempts only from copies carrying an attempt number, or from TAS's scan log. Never measure accuracy from the Technician event (ISS-NBREC-209). | CONFIRMED-IN-CODE |
| ISS-NBREC-233 | 02-pickup-assignment | The delegate roster lists every active CSP member, the Owner and Admins included. In the CSP app, "self" means held by the CSP itself (assignee type `TEAM_MEMBER` vs SELF), not "assigned to me". So a pickup delegated to a member is someone else's job for every viewer, the assignee too. An Admin or Owner named as delegate gets no start button. Their only entry is the overflow "Ticket resolve करें" (resolve ticket). It runs the same start flow on every state short of resolved, unless photo attempts are exhausted. Only the Technician's app has a delegate-side start. It is a discoverability trap, not a dead end, since TAS lets any member act (ISS-NBREC-63). | CONFIRMED-IN-CODE |
| ISS-NBREC-234 | 04-proof-verification | Wiom Hub shows an approved-but-uncompleted pickup (ISS-NBREC-02) as done. The list gives it a green "Approved" verification chip and the raw state `VERIFICATION_PENDING`, because the Hub's state labels omit the review state. The detail shows no Approve or Reject, since both appear only while verification is pending. The Wiom Ops reviewer sees a stuck task that reads as done and offers nothing to do. The backend refusal in ISS-NBREC-02 is reached only if the detail was opened while the photo was still pending. ISS-NBREC-103 covers the CSP surfaces. | CONFIRMED-IN-CODE |
| ISS-NBREC-235 | 02-pickup-assignment | After a failed delegation, the CSP app's open pickup detail keeps naming the teammate. Before the start and assign calls, the app writes "{name} को भेजा गया" (sent to {name}) and sets the teammate as executor. On failure it can roll back only from the Home feed's copy of the task. The current (v2) feed carries pickups only inside the group card, so no copy exists and nothing is restored. The "assign failed" toast then sits beside a detail naming the teammate. TAS holds no assignee, so the Technician never sees the pickup. If the start went through but the assign failed, the pickup is under way and self-held while the detail says delegated. This lasts until the detail reloads. One cause of the failure is ISS-NBREC-211. | CONFIRMED-IN-CODE |
