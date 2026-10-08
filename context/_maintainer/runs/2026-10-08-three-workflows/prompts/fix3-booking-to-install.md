
Pass 3: test round 2's grader's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`BOOKING-TO-INSTALL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/booking-to-install`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/booking-to-install/r2-grade.md`.
Summary of the critical and major leads:
Round 2 failed: 1 critical, 2 major, 7 minor (round 1 had 2 / 3 / 6).
1. CRITICAL (P2-L1): the payout upload the folder calls "install proof" is a photo of the CSP's ISP plan renewal, checked against the connection's PPPoE user or static IP and the plan's expiry (89 or 29 days); the CSP app says "Send photo proof of ISP renewal to claim ₹{amount}". **Cross-folder:** the recharge-to-isp-renewal folder already documents this as its "Install verification · recharge automation" and "Proof review" lifecycles (read-only: `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal/02-lifecycles.md`). One home: keep the facts there; in your folder, describe it correctly in one line where the install payout depends on it and name it as a hand-off to recharge-to-isp-renewal (core §8 and the step), not a lifecycle of your own. If your lifecycles file has an "Install verification" lifecycle, check whether it duplicates theirs and reduce yours to what the install task itself stores.
2. MAJOR (P2-L2): install verification: only CSPs on an enabled list are reviewed (every other CSP SKIPPED); no timeout (auto-release disabled, so RELEASED_UNVERIFIED is never reached and a PENDING install waits for a person indefinitely); a rejected proof stays PENDING and the CSP's card asks for a resubmit. Check against the recharge folder's wording and the code; same one-home rule.
3. MAJOR (P1-L1): the chat answers "Check refund status" from Booking payment status, and that field drops back from COMPLETED_REFUND to INITIATED_REFUND after a customer cancel; the folder says the customer is never shown a refund status.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the 7 minor leads. Never edit another folder; never run a git command that changes anything. Don't start helper agents that keep running after you reply. Reply briefly (under 200 words): per lead fixed / rejected (why) / partly; register changes; the final lint line.