
Pass 4: test round 3's grader's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/recharge-to-isp-renewal/r3-grade.md`.
Summary of the critical and major leads:
Round 3 failed (1 critical, 3 major, 4 minor). Testing stops here under the stop rule (majors 1 → 3 → 3); fix the leads anyway so the folder is as right as it can be.
1. CRITICAL (P3-1): Wiom Hub's "ISP Recharge History" panel (Plan & Billing tab) presents unproven records as completed ISP renewals: it shows the date the system scheduled when TAS created the task as "ISP Recharge Date / ISP Expiry Date" whether or not the CSP renewed, and its "Status" is the payout-claim field, not the task state. The folder describes the panel as plain TAS tasks. Ops could deny a refund or deduct from a CSP on it.
2. MAJOR (P1-1): the CSP app's wallet lists every paid ISP renewal per connection under the "Recharge" filter with the device identifier; only Owner and Manager Plus can open the wallet (a Manager cannot). The folder never says what the wallet shows.
3. MAJOR (P2-1): what the customer is told at install is missing: every first plan sends a `PAYMENT_SUCCESS` SMS for ₹0; every booking group except I, I1, I3 gets a "first recharge days" activation message; for groups E through J5R the first plan is activated against the booking's payment. The folder frames every first plan as free extra internet days.
4. MAJOR (P3-2): Wiom Hub's customer detail has a Network Diagnostics tab with daily data usage per connection — evidence of whether the customer had service; the folder omits it.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the 4 minor leads.

**Sweep, wider than last time:** list every screen in every app and in Wiom Hub that shows a record this workflow
writes (plans, payments, recharges, ISP renewal tasks and claims, payouts, access state, refunds, usage): the CSP app
wallet and history, Wiom Hub's customer detail tabs and CSP detail tabs, any report page. For each, say in
`01-actions.md` what it shows, where each value comes from, and where that differs from the truth. Also every message
sent to the customer at install and after each recharge (SMS, push, chat). Missing screens have been the failing leads
in every round.

Never run a git command that changes anything. Reply briefly (under 250 words): per lead fixed / rejected (why) /
partly; what the sweep found; register changes; the final lint line.