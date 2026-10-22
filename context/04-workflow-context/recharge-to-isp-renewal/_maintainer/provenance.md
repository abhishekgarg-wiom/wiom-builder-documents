# Provenance: recharge-to-isp-renewal

Only the orchestrator writes this file.

## Run 2026-10-08 (generate) — **stopped, not passed**

Built in the three-folder run; ledger, prompts, leads and test rounds are in
`context/_maintainer/runs/2026-10-08-three-workflows/` (`RUN.md`, `prompts/`, `leads/`, `rounds/recharge-to-isp-renewal/`).

**Scope (owner rulings, 2026-10-08):** from the first plan the install creates through every customer recharge, to the
CSP's ISP renewal for that connection succeeding or failing, including the renewal claim. The ISP renewal payout's
release and the CSP payout hand off to earnings; a lapse hands off to netbox-recovery. Covers inventory slugs
welcome-internet-first-recharge, renewal-recharge-habit, recharge-automation, recharge-batch-claim. Terms (owner):
**ISP renewal payout**, **extra internet days**.

**Code refs** (snapshots of deployed branches, pinned in the run's `repos.txt`): csp-os-yaml main@15ca74fcf, CSP app
(wiom-csp-app-apr09) development@7c2a78e3f (owner ruling; production builds from `master`), CustomerApp-KOTLIN
main@57883948b, customer-java main@609ac097e, payments-service main@6fdd43387, customer-offer-service main@e8a302731,
customer-profile-service main@a4643b840, data-usage-aggregator main@cab4a51cb, wiom-hub main@3b7a4ec84,
booking-service-java main@0d7b57e63, Technician-App main@da3d45530 (and the run's other repos). Not in the snapshot:
the legacy `payment-old-service`, and whatever backs the CSP app's `isp/api/*` calls (found to be dead code).

**Method:** lean roles through the Agent tool. One Explore scout; one Opus author (resumed across six passes); one
Opus checker; three test rounds, each a Sonnet problem author, an Opus solver and an Opus grader. About 6.8M tokens
(sum of per-launch usage; a resumed author's passes re-count its context).

| Pass or round | Leads (critical / major / minor) | Result |
|---|---|---|
| Author | — | 8 steps, 20 lifecycles, 35 actions, 12 Critical issues; lint 0 |
| Checker | 1 / 6 / 18 | all critical and major fixed; ISS-48 (Critical: correction balance forgiven, not deducted), 49–53 |
| Round 1: early recharge "added no days" · CSP marked an ISP renewal done, no payout · Technician at a pickup, customer says paid | 1 / 1 / 1 | not passed (the mark-done dialog can't be dismissed and its only button claims) |
| Cross-folder note | — | first plan's access ordering aligned with booking (ISS-RECHARGE-12, Critical; booking's ISS-BOOKING-54 was retired into it on 2026-10-10) |
| Round 2: portal automation failures · Finance reconciliation · autopay silently stopped | 1 / 3 / 3 | not passed (portal run marked SUCCESS and paid with nothing renewed, ISS-54); app sweep |
| Round 3: Admin's record of finished ISP renewals · extra internet days ran out · refund dispute | 1 / 3 / 4 | not passed (Wiom Hub "ISP Recharge History" shows unproven ISP renewals as done, ISS-57). **Stop rule: majors 1 → 3 → 3, two rounds without a fall. Testing ended without a pass.** All leads fixed afterwards with a sweep of every screen and message showing this workflow's records; not re-tested. |

**Why it didn't converge:** every round's failing leads were screens or messages nobody had documented (a dialog's
button, the wallet, Wiom Hub panels, install texts), not server behaviour, which held up. The final sweep targeted
exactly that. A fourth round (the rubric's maximum) would show whether it worked; that is an owner decision (run
folder `owner-questions.md`, Q20).

**Orchestrator spot-checks against code, all held:** ISP renewal task states (TAS migration constraint);
ACTION_REQUIRED → RESOLVED on supply renewal resolved; correction balance credited in full and forgiven
(`CompensationEventProcessingServiceImpl.java:100-121`); the non-dismissable claim dialog
(`RechargeCustomerListScreen.kt`); "bypass with commission" SUCCESS in `RenewalOrchestrationService.executeDiscoveryFlow`.

**Register:** 59 issues, 16 Critical.

**Owner questions for this folder:** Q1 (answered: ISP renewal payout), Q2 (answered: extra internet days), Q9–Q13,
Q20 in the run's `owner-questions.md`.

**Cross-folder check (2026-10-09):** 0 critical / 2 major / 3 minor for this folder; all fixed; not re-tested.

## Run 2026-10-09 to 10 (revise under the evolved skill) — **PASSED (two passing rounds)**

The skill-evolution run (`context/_maintainer/runs/2026-10-09-skill-evolution/`) diagnosed the 2026-10-08 run's agent
transcripts: 5 of this folder's author's 8 helpers had been refused by the session's 20-agent limit, and 11 of its 19
critical and major leads, all 4 criticals included, sat in those slices. The skill was changed (S12–S38) and this folder
revised once, then tested once.

**Method:** `interfaces.py` candidate list; 8 Sonnet interface readers (plus 2 follow-ups) wrote the inventory; a fresh
Opus author (a71dc010f7f7ba9f0) in revise mode ended all 88 inventory rows (67 actions, 21 not design-level), added the
Recharge offer lifecycle and applied the 2026-10-09 rulings (install verification-for-payout and release to earnings;
plan refunds stay; Wiom Ops team reviews proofs, Wiom CX team handles refunds); checker; fix pass; the five-folder
cross-folder check and fix pass; one round (siblings frozen at d3cdaeb; graded under both rubrics). Code refs as above.

| Pass or round | Leads (critical / major / minor) | Result |
|---|---|---|
| Revise | — | lint 0; ISS-60 to 66, ISS-63 Critical (proof review and verification-list routes check no permission; orchestrator confirmed `VerificationDispatcherFilter.java:38-41`, `SecurityConfig.java:19`) |
| Checker | 0 / 1 / 10 (2026-10-08's first check: 1 / 6 / 18) | 9 fixed, 2 to the owner; ISS-67 Critical (a payout credit marks every open task of the connection DISBURSED; orchestrator confirmed `InboundEventProcessingServiceImpl.java:426-445`); ISS-13 and 44 raised to Critical; ISS-68; photo reading lifecycle |
| Cross-folder check | 0 / 1 / 5 (this folder) | 5 fixed, 1 rejected (naming); ISS-69 Critical (a plan refund can refund the booking payment); ISS-39 raised to Critical to match ISS-NBREC-81 |
| Round 1 (three new problems) | 0 / 0 / 3 | **passed** (also under the 2026-10-08 rubric: 0 / 1 / 2). Minor: the advance-pay flag doesn't change the plan; offers can reach customers with days left; each portal run already stores the portal's expiry before and after (precedent missed). Not fixed yet (stop after grading). |

Under the rubric a folder is PASSED after two passing rounds in a row; this folder has one.

**Owner questions:** R1, R2, R3, R6, R8–R10 in the run's `owner-questions.md`.

### Fix pass 2, round 2 and fix pass 3 (2026-10-10) — **PASSED**

- **Fix pass 2:** round 1's 3 minor leads, plus the owner's answers R1, R2 (Wiom Ops team), R6, R8 (ISS-68 withdrawn: payout per window covered), R9 and R10 (ISS-57 and 44 rated High). Lint 0.
- **Round 2:** three problems (siblings frozen at cc4b7ad): **0 / 0 / 4, passed.** Round 1 was 0 / 0 / 3, so this is the
  second passing round in a row: the folder is **PASSED** under the rubric.
- **Fix pass 3:** round 2's leads: the recharge-expired restore notice (belongs to service-task-to-resolution; logged in OPEN-ITEMS); a portal family's low-balance status; refund reasons saved only as remarks; refund dates can cover used days (ISS-RECHARGE-70); all fixed in fix pass 3. Lint 0. Not re-tested (the folder had already passed).


## Sweep, 2026-10-14

Mode `MODES.md#sweep` (run `context/_maintainer/runs/2026-10-14-sweep/`, change table `prompts/change-table.md`,
K1–K9), skill at `95d534a`, code `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Author commit `0986563`.
Words and issue format only, plus the duration-unit facts (K5); no test round (no ruling changed a design hazard, state, transition or hand-off; MODES.md
step 8). Status unchanged.
Terminology: v0.7
