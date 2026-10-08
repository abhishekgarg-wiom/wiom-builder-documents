
Pass 2: test round 1's grader's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/recharge-to-isp-renewal/r1-grade.md`.
Summary of the critical and major leads:
Round 1 failed: 1 critical, 1 major, 1 minor.
1. CRITICAL (P2-L1; 01-actions CSP owner rows and flowchart; steps/07 manual diagram): the folder has mark-done and claim as two separate taps and a successful claim showing "Recharge Successful · You earned ₹X". In code the post-mark-done dialog ("₹X ... will be transferred in some time") cannot be dismissed; its only button ("Recharge Now" / "Check Other Tasks") sends the claim; a successful claim shows nothing (that popup was removed). Orchestrator confirmed: `wiom-csp-app/feature/recharge/.../RechargeCustomerListScreen.kt:90-104` (CommissionReleased not rendered; auto-dismiss after 2s) and the claim dialog (`onDismissRequest` no-op, CTA = onClaim).
2. MAJOR (P1-L1; 01-actions Customer payment history): payment history shows every recharge's bill period, queued plans included, plus a projected period for a payment in the last 15 days that made no plan (`customer-java/.../CustomerPlanHistoryService.java:109-210, 424-460`).
3. Minor (P1-L2): a second payment-success message, sent at capture, carries the new plan end date.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


While in 01-actions.md, re-read each CSP app action row against the app code (not the server) for the same kind of mismatch: what a dialog's buttons actually do, and which success screens still exist. Never run a git command that changes anything. Reply briefly (under 250 words): per lead fixed / rejected (why) / partly; anything else you corrected; the final lint line.