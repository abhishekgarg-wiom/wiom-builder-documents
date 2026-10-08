
Pass 5: test round 4's grader's and the cross-folder checker's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`BOOKING-TO-INSTALL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-to-install`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r4-grade.md and /Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/leads/cross-folder-checker.md`.
Summary of the critical and major leads:
Two sets of leads in this final pass. Round 4 (the last) failed: 1 critical, 1 major, 4 minor; testing stops after this fix pass.
Round 4 (`rounds/booking-to-install/r4-grade.md`):
1. CRITICAL (P2-1): TAS drops a customer's re-picked date as a no-op once the task has reached AWAITING_TECHNICIAN_ASSIGNMENT or later, while the booking service still writes the new date and resets Booking status to CUSTOMER_SLOT_CONFIRMED with no status check: a split record (customer holds one date; TAS, CSP and Technician the old one). The folder says TAS always takes the latest date. Sources: TAS `BookingSlotConfirmedListener.java:268-309`, `InboundEventProcessingServiceImpl.java:767-812`; booking `SlotConfirmationHandler.java:60-236`. Register it (corrupted record → decide Critical by the definition).
2. MAJOR (P1-1): Wiom Hub's Refund Requests screen is missing: a staff refund-approval queue searched by mobile, each row with its own refund amount, amount set by a date range and changeable by the approver, one open request per payment transaction.
Cross-folder (`leads/cross-folder-checker.md`, booking-to-install section: 3 major, 6 minor):
3. MAJOR B1: ISS-BOOKING-54 says the first connection where the code takes the newest; its Effect line is stale; add recharge's consequence (no ISP renewal task can open for the first window); match ISS-RECHARGE-12's wording.
4. MAJOR B3: "recharge confirmed" and "recharge/install gate" for the Renewal Validator's event: by the owner's ruling, "ISP renewal confirmed" and the first ISP renewal window.
5. MAJOR B4: Wiom Hub Customer Detail and Refund Requests are attributed to the Wiom CX user; the other folders hold that team UNKNOWN — align (name the screen, mark the team UNKNOWN unless code names it).

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the minor leads in both files (only the booking-to-install section of the cross-folder file). Read other folders read-only where a lead points at them. Never edit another folder; never run a git command that changes anything; no helper agents left running. Reply briefly (under 200 words): per lead fixed / rejected (why); register changes; the final lint line.