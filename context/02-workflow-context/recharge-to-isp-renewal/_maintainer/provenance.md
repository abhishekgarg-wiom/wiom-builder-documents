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
| Cross-folder note | — | first plan's access ordering aligned with booking (ISS-RECHARGE-12 = ISS-BOOKING-54, Critical) |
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
