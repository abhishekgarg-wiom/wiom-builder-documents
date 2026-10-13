# Provenance: booking-to-install

Only the orchestrator writes this file.

## Run 2026-10-08 to 09 (generate) — **stopped after four rounds, not passed**

Built in the three-folder run; ledger, prompts, leads and test rounds are in
`context/_maintainer/runs/2026-10-08-three-workflows/` (`RUN.md`, `prompts/`, `leads/`, `rounds/booking-to-install/`).

**Scope (owner rulings, 2026-10-08):** from the booking fee payment succeeding to the install task completing or
failing, or the booking being cancelled and the booking fee refunded. Owns the customer security deposit collected
during install. The first plan is a hand-off to `recharge-to-isp-renewal`. Covers inventory slugs
customer-acquisition-booking (after payment), serviceability-waitlist (unserviceable after payment), lead-allocation,
install-slot-scheduling, install-task-lifecycle, install-execution-wizard, install-security-fee-payment,
install-decline-exit, technician-job-execution (install part), fpn-overlay. Terms (owner): the install **Handshake**,
**extra internet days**.

**Code refs** (snapshots of deployed branches, pinned in the run's `repos.txt`): csp-os-yaml main@15ca74fcf,
booking-service-java main@0d7b57e63, CustomerApp-KOTLIN main@57883948b, CSP app (wiom-csp-app-apr09)
development@7c2a78e3f (owner ruling; production builds from `master`), Technician-App main@da3d45530, customer-java
main@609ac097e, polygon main@fafe8370f, payments-service main@6fdd43387, partner-slot main@c525cef31,
customer-profile-service main@a4643b840, customer-offer-service main@e8a302731, ivr-service main@22187a196,
genie-serviceability main@577eac05f, installation main@ddc5a2170, wiom-hub main@3b7a4ec84 (and the run's other repos).
Not in the snapshot: the legacy payment service (`payment.i2e1.in`). Production split of the live booking groups is
remote config (code default sends all new bookings to J5); UNKNOWN.

**Method:** lean roles through the Agent tool. One Explore scout; one Opus author (resumed across seven passes); one
Opus checker; four test rounds, each a Sonnet problem author, an Opus solver and an Opus grader; a cross-folder
checker. About 8.7M tokens (sum of per-launch usage; a resumed author's passes re-count its context).

| Pass or round | Leads (critical / major / minor) | Result |
|---|---|---|
| Author | — | 8 steps, 20 lifecycles, 48 actions, 23 issues marked Critical; lint 0 |
| Checker | 1 / 8 / 15 | main path was legacy: only I3, J3, J4, J5 groups are assigned to new bookings (orchestrator confirmed in the customer app); main path rebuilt; ISS-17, 19 → High; ISS-54 (Critical: first plan's confirmation dropped before the access record exists) |
| Round 1: customer's date not chosen · Admin's red card · Technician waiting on the deposit | 2 / 3 / 6 | not passed; all app-side (date picker range; red is the gateway's OVERDUE, orchestrator confirmed); app sweep added ISS-55 to 63 (58 Critical: a pending payment shown failed, so a customer can pay twice) |
| Round 2: partial refund · CSP payout missing · stalled paid bookings | 1 / 2 / 7 | not passed (the payout's "install proof" is ISP renewal proof, owned by `recharge-to-isp-renewal`; install verification rules; refund status in chat) |
| Round 3: CSP's task vanished · Wi-Fi mismatch at sign-off · installed but no signal | 0 / 3 / 9 | not passed (quality scoring condition; an invented Wi-Fi password writer; the post-install customer app) |
| Round 4: two refund entries in Wiom Hub · Technician's moved date and stale address · installer changed three times | 1 / 1 / 4 | not passed (TAS drops a re-picked date after Technician assignment while the booking service saves it — ISS-68 Critical; Wiom Hub Refund Requests missing). **Four rounds: testing ended without a pass.** |
| Cross-folder check | 0 / 3 / 6 (this folder) | all fixed with round 4's leads in fix pass 5; not re-tested |

**Why it didn't converge:** nearly every failing lead was something an app shows or offers (date pickers, badges,
dialogs, Wiom Hub screens, messages after install) or a seam with another workflow, not server behaviour, which held
up in every round. The checker's critical lead also showed the first draft followed legacy booking groups; scouting
must read A/B experiment and remote-config assignment first (skill improvement S8).

**Orchestrator spot-checks against code, all held:** Install task's 24 states match `CandidateState.java`;
FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE on FEE_PAID (`InstallationStateMachine.java:339`); live
booking groups in the customer app (`Experiments.kt`, `RemoteConfigManager.kt`); the gateway promotes past-slot cards
to overdue (`HomeFeedService.java:675-677`).

**Register:** 68 issues, 24 Critical.

**Owner questions for this folder:** Q4 (answered: Handshake), Q14–Q19 in the run's `owner-questions.md`.
