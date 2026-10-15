I've revised the netbox-recovery folder for round 3. All 42 defects are applied and the 7 new issues are added. Every fix was first checked against the code in the scratchpad copy. All files are within budget: core 4,842 of 5,000 words, stage cards 2,997–3,000 of 3,000, and a final scan found no code references and no ISS ids missing from `issues.md`.

Two fixes were only partly supported by the code, so I narrowed them rather than applying them as written:
- **Silent acknowledge failure:** the main and assign paths do announce failure, and that is now written in. I left out the claim that one optimistic handler is never reached. The gateway could not be traced far enough to prove no card ever carries that action.
- **Hub approver (ISS-59):** I wrote what the code shows: the gateway's Hub endpoint assumes network trust and passes no user on. I did not claim that no CSP-platform service can verify a Hub token; nothing I read showed that.

I also dropped "idempotent" from the install happy-code precedent because I couldn't confirm it. ISS-212's claim that the connections door's screen is built from the lookup alone is marked `inferred`, as the incoming text had it.

**Things removed to stay within budget.** Nothing else was lost, but you may want these back:
- Stage 3:
  - the Customer-to-assignee bullet about the legacy PIN message (a mention of IVR PINs remains in open question 4)
  - the parameter rows for the recovery window, the ₹200 shown/charged pair, and maximum alternate numbers (the first two are also in stages 2 and 6)
  - the §5 row "request CSP id trusted over the token" (still in core mechanic 6 and stage 2)
  - open question 6, "is the blank proof intended" (the intent label remains)
- Stage 2: the parameter-table note that the pickup module's concurrent-write retry settings are read by nothing. Its new §6 text says there is no retry.
- To save words, I turned these tables into prose or lists: stage 2 §5, stage 3 §5 and §7's truth table, and stage 7 §9.

**Not touched:** `_maintainer/evidence-base.md` and `catalog.md` still hold the old wording for ISS-44, ISS-153, ISS-174, ISS-39, ISS-104 and ISS-01, and have no entries for ISS-207–213. They need the same changes before the next refresh. The pre-revision copies are in the scratchpad backup listed below.

## Changelog

**`issues.md`**
- Header now says 207 issues (ISS-NBREC-01 to 213).
- **ISS-01:** both prod configs set the scheduler flag false; only the code defaults differ. Turning it on charges the whole backlog in Asset Custody OS, but in TAS it reaches only new pickups (ISS-207).
- **ISS-05:** the wording now describes behaviour instead of forbidding a real handoff: don't call today's report-unable a handoff; a real one must change the charge path and add the receiving state and owner.
- **ISS-09:** cross-reference to ISS-44 variant (b).
- **ISS-27:** lists what the completion route actually does, and that it never closes the legacy record or its task, drops the CSP, method and confirmation time, and has no event dedupe. Adds the risk that TAS's customer-addressed event fires before custody validates, and that custody's own event has no customer id.
- **ISS-44:** retitled ("still live, in two variants with different records"). Rewritten as two variants: the connections row (real camera frame as scan proof, one photo sent as both front and back, no attempts guard) and the Netbox-detail "brought back" button (walk-in return only, no payout). The Home card and notification overlay are marked dead. The phone-made 4-digit OTP is flagged as not a customer handshake.
- **ISS-59:** adds that the Hub's photo approve/reject override carries no actor, and that recording an approver needs new identity wiring, not just a field.
- **ISS-203:** qualified by door; the connections door re-offers a scanner.
- **ISS-39, 104, 153, 174 (summary rows) rewritten:**
  - 39: the reason is on no server record, but is recoverable per task from app analytics.
  - 104: possession time only on the primary button.
  - 153: names the six unsubscribed events, and says urgent and overdue are not events at all.
  - 174: TAS-route proof never reaches custody; only the custody-scan frame is kept, in its audit log.
- **New:** ISS-207 (S2, DORMANT) and S3 rows ISS-208 to 213, with code identifiers removed or given once.

**`00-core.md`**
- §4 item 4: TAS's timers are one-shot, so enabling the flag reaches no open pickup; custody's sweep is the opposite.
- §4 item 8: the "Wiom will handle it" copy is now `intent unknown`, citing the gateway comment that the takeover state was knowingly not built. The report-unable reason is now described as on no server record, only in app analytics.
- §5: new Coupling row for precedents in other workflows (install happy code, Support Resolution OS takeover).
- §6: ISS-207 and 210 under stage 2; 208, 209, 211, 212 and 213 under stage 3; ISS-39 reworded.
- §7: the "charges every overdue Netbox in one pass" line now applies to Asset Custody OS only. Added that the older pickup flow is still a live door onto the same TAS task.
- §9: acknowledged is attention-log only with no actor; custody markers that separate report-unable from the 30-day sweep; CleverTap events for the start sheet and "Yes", the report-unable reason, and scan attempts.

**`stages/02-02-pickup-assignment.md`**
- §3:
  - pickups also appear in the Connections closing group and the Netbox tab
  - countdown is orange from day one, red only after the deadline, hidden once work starts
  - the Technician's app has a single pickup flow
  - the Hub list can filter Cancelled but rows show no cancellation reason
- §4:
  - urgent and overdue publish no event, and their timers exist only from task creation (ISS-207)
  - new acknowledgement-record bullet (ISS-210)
  - the scheduler row now says one flag gates urgent, overdue and the photo timeout; install and restore have their own switches, and restore anchors its timers on the deadline
- §6: the stale-acknowledge case is now confirmed in code (ISS-211); the concurrent-write lock is now `implemented`.
- §7: failed pickup commands leave only a gateway error log line. §8: the Connections strip is listed as depending on this stage. §9 and §10 updated, including a new question on log retention.

**`stages/03-03-field-recovery.md`** (rewritten and compressed)
- New "Doors" table (ISS-212/213, older-flow OTP).
- Acknowledge: refusals, how each failure is shown, and the missing actor.
- Recovery-confirmed: the proof reference tells the routes apart; the customer-addressed event goes out at TAS's commit.
- Evidence: the real frame in storage, its 7-day link, the CleverTap scan events, and that the Technician's app captures neither.
- Contact: start-sheet and "Yes" analytics. Report-unable: the analytics reason and the custody markers that separate it from the sweep. Custody scan: its frame is kept on the audit row.
- §2: the proof upload blocks before the confirmation; the Technician's scan has no frame. §3: start and acknowledgement corrected, plus ISS-203 qualified, ISS-211 and ISS-208.
- §5: "Wiom will handle it" now `intent unknown`; blank-proof code signal corrected; new "likely inherited" row for the start question.
- §6: walk-in return merged with the "brought back" button. §7: truth-owner rows added. §8: happy code and platform takeover as precedents. §9 and §10 updated.

**`stages/04-04-proof-verification.md`**: §1 says the older flow writes the same TAS task and never touches the legacy system. §4 adds that approvals carry no source. §6 and §9 carry the corrected custody-proof wording.

**`stages/06-06-csp-money.md`**: the "Wiom will handle it" row is now `intent unknown`.

**`stages/07-07-customer-refund.md`**: §2 step 5 lists the completion route's steps and gaps. §3 adds a Channels bullet (in-app chat plus CleverTap; Gupshup route unused). §5 completion-route row and §7 delivery row replaced.

Files are in /Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery:
- 00-core.md
- issues.md
- stages/02-02-pickup-assignment.md
- stages/03-03-field-recovery.md
- stages/04-04-proof-verification.md
- stages/06-06-csp-money.md
- stages/07-07-customer-refund.md

Backup: /private/tmp/claude-502/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/scratchpad/nbrec-r3-backup/