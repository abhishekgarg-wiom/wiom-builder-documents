
Pass 3: test round 2's grader's leads on the folder. 

Same rules and write scope as before (ONLY `00-core.md`, `01-actions.md`, `02-lifecycles.md`,
`RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md`, `steps/*.md`, `_maintainer/issues-register.md`,
`_maintainer/builder-notes.md`, `_maintainer/sources.md` in `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/recharge-to-isp-renewal`; nothing else anywhere). Code
comes only from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src`; never run git against a developer's repo.

For each lead: read the cited code yourself (and the code around it) and decide whether the folder is wrong or
missing a fact that changes a design. Fix only what the code supports, in your own words, in the fact's one home
(and its diagram), and in the register if it is a defect. Where another file restates the fact, replace the copy
with a link. Reject a lead the code doesn't support, and say why. Never
cut a design fact. Run the lint until it reports 0 errors.

Full leads: `/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-08-three-workflows/rounds/recharge-to-isp-renewal/r2-grade.md`.
Summary of the critical and major leads:
Round 2 failed: 1 critical, 3 major, 3 minor.
1. CRITICAL (P2-1): a portal run is marked SUCCESS when nothing was renewed: when the saved portal address matches no portal family and every discovery attempt fails or throws, recharge automation records SUCCESS with RENEWAL_SKIPPED_DUE_TO_ERROR ("bypass with commission"); the CSP collects, a window is recorded and the payout is paid. Orchestrator confirmed: `RenewalOrchestrationService.executeDiscoveryFlow`, lines ~200-256. The folder says SUCCESS means "renewed, or did not need renewing". Money paid wrongly: register it Critical and add it as a design hazard where it bites.
2. MAJOR (P1-1): credential, account and portal-registration failures all land on the app's "technical issue, please wait" screen (OK button only, no way to re-enter the login); the folder says the CSP fixes the login and runs again.
3. MAJOR (P1-2): the app re-runs only from the low-balance or no-plan ticks or the suspended retry; opening a FAILED row shows the error again; "Change portal" loops to the same error; a technical-issue failure is a dead end. The folder says the CSP can run again on a FAILED connection.
4. MAJOR (P3-1): the customer app's AutoPay screen shows an "Active" badge and an "Automatic payment date" from the backend's copy of the mandate, which doesn't reflect whether a debit was scheduled or attempted; the folder says the chat banner is the only live state the customer app shows.

Reply with: per lead, fixed / rejected (with reason) / partly; word counts; the final lint line.


Also fix the 3 minor leads.

**Sweep for the same kind of miss (three of the four failing leads so far were about what an app shows or offers):**
for every action row in `01-actions.md` (customer app and CSP app), open the screen code and the label files
(`app/src/main/assets/*labels*.json`, string resources) and check: every button's handler; every outcome screen per
failure reason (which reasons land where, and what the actor can do next); every status badge or date shown and where
its value comes from; every message that promises something ("will be credited", "Active", "done"): does the server
do it? Record each mismatch in the row's "Where that differs from the truth" column, and in the register if it misleads
an actor into a costly action.

Never run a git command that changes anything. Reply briefly (under 250 words): per lead fixed / rejected (why) /
partly; what the sweep found; register changes; the final lint line.