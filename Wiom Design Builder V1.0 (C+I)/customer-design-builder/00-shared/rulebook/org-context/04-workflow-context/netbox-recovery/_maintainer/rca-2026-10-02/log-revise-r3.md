Changelog for the round-4 revision of `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery`. All 28 defects were checked against the code in scratchpad `src/` before anything was written. Every fix went in, but three defects' evidence was wrong or unprovable, so I used what the code shows (see "Partial or adjusted" below).

**Budgets after the edits (`wc -w`):** core 4,995/5,000. Cards: 01 2,997 · 02 2,996 · 03 2,996 · 04 2,995 · 05 2,997 · 06 2,995 · 07 2,994 · 08 2,981, all ≤3,000. issues.md is 21,447 words with 215 entries, matching its header. Every ISS id cited in the core or a card exists in issues.md. No new code references were added (checked by grep for paths, routes, repo, class and field names). A copy of the files before this round is in `/private/tmp/claude-502/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/scratchpad/r4/backup/`.

**issues.md**
- Header count changed to "215 known issues (ISS-NBREC-01 to 221)".
- Added [LANDMINE] to the ISS-NBREC-01 and ISS-NBREC-207 headers.
- New S2 entries 214, 216, 217, 218 and 221. Wording changes: "partner" became "CSP"; "Support" became "Wiom CX users" or "Wiom CX or Wiom Ops users"; "legacy task service" became "legacy task side"; the word "fixed" was removed.
- New S3 rows 215, 219 and 220.
- ISS-16 interaction risk: the app already invites the scan-refund route (the pickup list and the pickup-failed breakdown subline), so a change has to cover both.
- ISS-29: points to ISS-215 as a second bulk close.
- ISS-176: the mechanism now says what refreshes attention time (creation, start, photo submit, rejection, badges; not assign, not close). The interaction risk was reworded from "must" to a description of behaviour.
- ISS-114: reworded to say the Netbox id is present, so a payout matches a Netbox but never a task or member.
- ISS-153: "completed" fires only on custody-driven closures (ISS-221).
- ISS-185: points to ISS-217.

**00-core.md**
- §2: CSP "Sees" now says the wallet row names the Netbox. The Technician's "earns nothing" is now `implemented` (no money record names a member).
- §3: new legacy pickup record state, closed as customer retained `RECOVERED`, with all its writers. It records no Netbox and the customer backend ignores it.
- §4 mechanic 4: the scheduler flag stops only one-shot timers; TAS's install reminders run daily under their own flag.
- §5 Precedents: adds the periodic trigger, and the legacy record's server-generated 4-digit code (checking and delivery UNKNOWN).
- §6: added 214–221; marked 01 and 207 as **LANDMINE**.
- §8: new unknown on what sets the Hub "CSP collected Net-box" flag.
- §9: added per-photo-attempt fields with no task state history, "completed: no actor", legacy close source, and the Hub collected flag and date.
- To fit the budget I compressed §4 mechanics 4, 8, 9 and 14, §6 wording, §7 (scheduler bullet, cases list, the verifier-comment sentence) and §9 contact.

**Cards**
- **01:** the duplicate-window effect now reads "closed as customer retained (not a recovery)". New §6 "Stale record replaced" bullet; ISS-214 added to §9.
- **02:**
  - §4 Snapshot: the two-step lookup and its owners, plus partial versus full failure.
  - §4 Retention: what refreshes attention time.
  - Timeline actor is the current assignee (ISS-220).
  - §6: the CSP app shows the zone id or "UNKNOWN" as the address (ISS-217).
  - §7: address owners. §3: pointer to the pickup dues list.
  - §5 compressed; the timeline actor is labelled deliberate (comment: avoids a lookup per entry).
- **03:**
  - §2 step 1: the map link is a text search, and the locality can show as the address (216, 217).
  - §4: a confirmed recovery records no actor (218).
  - §7: the confirming member is in CleverTap only.
  - §8: snapshot attributed to task creation; install navigates by coordinates; legacy 4-digit code.
  - Technician relabelled `implemented`. §5 compressed.
- **04:** §2 step 5 lists the events in order (approved, then recovery-confirmed, never completed). §4: advisory and Ops approvals publish the same event and differ only by a "manual-override-" causation id prefix. §3 queue is "newest-created first". ISS-221 added.
- **05:** §3: a legacy reopen exists in Kapture but NBREC has none, and it reverses nothing customer-side.
- **06:**
  - §2 step 2 rewritten: liability auto-adjust on the gross credit; the carry-fee due sweep always finds nothing.
  - §3: the sheet shows the task's reward-line amount (₹50 if blank).
  - New "Where the CSP can check" bullet: wallet filter, expanded row, Earnings block, gross versus net.
  - "After a loss" now names the Netbox-tab card, its dues list, the PENDING/SETTLED tabs, the copy, the server-flag gate and the breakdown subline. The QA-404 comment is recorded and prod is UNKNOWN.
  - §4: ₹0 outcomes leave no ledger row or event; new traceability line.
  - §5: push-filter row reworded; new deliberate row, "payout to the CSP whoever did it".
  - §9 regrouped. Duplicate §5 rows and the Customer subsection were removed.
- **07:**
  - §3 Hub: names the "CSP collected Net-box" and "CSP collection date" fields; how they are derived is UNKNOWN.
  - §3 CX: "recovered" never means the Netbox came back.
  - §6: two bulk closes; a Wiom CX user can reopen the legacy record. §9 compressed.
- **08:** §6: either bulk close, and only the admin one leaves a close-source stamp. "Lost" bullet points to the in-app scan-refund invitation. ISS-215 added to §9.

**Partial or adjusted**
- **ISS-218 (defect 15):** the defect said custody's audit trigger for a recovery is the literal "csp". The cited lines are the return-cancel and self-revert paths. On the recovery-confirmed path the trigger field holds the recovery method, so I wrote that, as the confirmed ISS-218 text does.
- **Defect 7:** I could not see the "2026-09-09" date in the app comment, so I wrote "fails on QA; prod UNKNOWN" with no date.
- **Defect 16:** the "deliberate" label rests on a comment about the reward popup (owner-facing whoever physically did the pickup), plus the fact that no money record has a member field. The card states it that way.
- **Defect 10:** the service behind the saved address is described as "a registry the customer backend reads", without naming the repo.

**Landmine alignment (beyond the listed defects)**
To meet the template checklist, I made the cards' §9 LANDMINE flags match issues.md:
- **Card 06:** added flags on 05, 09, 10, 14, 15, 17, 47, 54, 55, 128, 183 and 189.
- **Card 07:** removed the flag from 26; added it to 29–32, 68, 72, 140, 142 and 143.
- **Card 08:** removed it from 07 and 78; added it to 29, 55, 128, 188, 190 and 194.

**Smaller removals to fit budgets**
- Card 05: the §5 row on the redundant rescue-route check.
- Card 06: the due-status line (core §3 defines the statuses) and the display-deadline parameter row (card 02 has it).
- Card 08: the archival-delay parameter row (card 07 has it).