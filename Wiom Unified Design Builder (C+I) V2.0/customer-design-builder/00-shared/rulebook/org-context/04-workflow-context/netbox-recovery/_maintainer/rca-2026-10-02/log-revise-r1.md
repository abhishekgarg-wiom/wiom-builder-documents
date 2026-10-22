CHANGELOG — netbox-recovery round-1 revision (/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery)

When this run started, an earlier pass had already applied most of the 26 defect fixes and all six new issues to the stage cards and `issues.md`. I checked each fix against its defect and against the code. The gaps that were still open, I closed. A spot-check against the code under `scratchpad/src` confirmed ISS-NBREC-201 (TAS transaction and the lookup before commit), ISS-NBREC-203 (start-work routing), ISS-NBREC-204 (27 patterns, 9 of them Devanagari, 25% threshold, Latin-only recogniser) and ISS-NBREC-206 (custody flag and null connection id on reconfirm). The `ReportUnableLink` correction and the screen chronology are also confirmed: the link is defined at line 542 with no call site, and the git history in `/Users/dmw/Claude/wiom-csp-app-apr09` shows the screens added 04-14 and 04-18 and the block commented out 04-29. I skipped none of the fixes: the code supports all of them.

**Already in place, checked and kept**
- **Stage 3:**
  - ISS-NBREC-201: the hidden-commit wording in §3, §4 and §6.
  - Label-text gate: in §2, the §4 parameter row, §5 (deliberate, with the Hindi words accidental) and §6.
  - Contact in §4 and §7: call taps in CleverTap, phone call-history sync, and the IVR PIN that lets a customer call the assignee.
  - Acknowledge: the CSP app does it silently, the Technician's app has a button nobody reaches.
  - §8: the install module's call log and slot confirmation can be reused.
  - Open question 4 extended.
- **Stage 2:**
  - Only pickup and install tasks drop the customer phone; restore and ISP Plan Renewal tasks keep it.
  - "photo-verification attempts used or left".
  - Dormant screen: commented out in source, not a flag, with its dates and no SHA (§5, §10).
  - The Technician's screen uses the same surface model; ISS-NBREC-202 pointers added.
- **Stage 4:**
  - After a retry rejection the CSP app offers photos only (§1, §2 step 6, §3, a new §5 row, §8).
  - The Hub example text is the system's generic reason, and only the source field separates system from staff rejections (§3, §4).
  - Pointers to ISS-NBREC-202 on the approved-but-open and final-rejection states.
- **Stage 6:**
  - The payout shows at gross, with a separate "पिछली बकाया राशि कटी" (old dues paid) row.
  - The payout label is "राउटर पिकअप" (Router pickup).
  - The amount is read live when the payout is decided, and nothing records it on the pickup.
  - Auto-adjust is labelled deliberate.
  - TDS is a register entry per credit, withheld later in one batch row.
- **Stage 8:**
  - Every warehouse return closes custody and the connection; the episode disposition decides whether the CSP app shows Returned or Problem.
  - ISS-NBREC-79's extra consequences are in §6.
  - ISS-NBREC-206 is in §6 and §9.
- **`issues.md`:**
  - ISS-NBREC-03, -07, -42, -44, -79, -116, -162, -179, -181 and -186 amended.
  - ISS-NBREC-203 and -204 are full S2 entries.
  - ISS-NBREC-201, -202, -205 and -206 are S3 rows.

**Changed in this run**
- **`00-core.md`** (4,375 → 4,614 words, limit 5,000):
  - Header: the history of the code may be cited for when something was added or switched off.
  - §2, CSP row: "dues netted from a payout, as a separate wallet row".
  - §3, custody row: custody's own "connection deactivated" flag is not connection state (ISS-NBREC-206).
  - §5: reworded the prescriptive "must name every record" to describe behaviour: no pickup action today closes all four records.
  - §6 problem map: ISS-NBREC-202 under Stage 2, ISS-NBREC-204 and -201 under Stage 3, ISS-NBREC-203 and -205 under Stage 4, ISS-NBREC-206 under Stage 8.
  - §7: the call-history sync is behind a remote flag, so whether direct calls leave any record is unknown.
  - §8: two new unknowns — how often the label-text check rejects a matching barcode, and whether call-history sync is on (with masked-call share).
  - §9: a new "Contact and scan" line: call tapped (per pickup, per member, direct or masked), call history synced, scan rejected because the label text failed.
- **`stages/08-08-after-recovery.md`:** brought down from 3,111 to 2,997 words. I removed the §1 owners paragraph, which repeated §7, and tightened the recall/agent-visit text, the ISS-NBREC-206 sentence, the exit bullet, "who handles", the Wiom line in §7, the §10 labels and the side paths. No facts were lost.
- **`stages/02-02-pickup-assignment.md`:** "must track the window by hand" → "tracks the window only by hand" (word count unchanged).
- **`stages/07-07-customer-refund.md`:** "Engineering must close…" → "Only Engineering can close…" (2,998 words).
- **`issues.md`** (18,913 → 18,703 words):
  - Removed six leftover "No S1/S2 entries in this batch" lines.
  - Put blank lines back before six issue headings and before the S2 and S3 section headings (ISS-NBREC-182 was running into ISS-NBREC-181).
  - Header now reads "200 known issues (ISS-NBREC-01 to 206; six ids were withdrawn on verification)". The withdrawn ids are 102, 105, 138, 152, 154 and 156.
- **`_maintainer/evidence-base.md`:**
  - ISS-NBREC-162 (heading and "What happens") and the §ISS-NBREC-162 summary line: "richer" screen → "dormant NBREC-specific detail screen"; it defines a report-unable link that is never rendered, so in both screens report-unable is only in the overflow menu.
  - ISS-NBREC-07: corrected the sentence claiming a custody reconfirm closes the connection for lost or written-off Netboxes. It never does for a Netbox that went through recovery.
  - New register block "ISS-NBREC-201 to 206" with type, severity, status, stage and evidence for each, including the SHAs that are kept out of the agent-facing files.
  - Round-1 corrections recorded for ISS-NBREC-07, -79 and -179, plus the call-log sync.

**Checks on the final state**
- Word counts: core 4,614; stage cards 2,975–3,000; all within budget.
- Every card has all 10 headings.
- Every ISS id cited in the core, the cards and `issues.md` exists in `issues.md`.
- No `.java`, `.kt`, `.yml` or `.sql` paths, routes, repo names or SHAs in agent-facing files.
- No "fixed" or "required" used to mean mandatory.

One thing outside these files: `_maintainer/provenance.md` does not exist, so the template's provenance checklist item (SHAs and the last evaluation round) is still open.