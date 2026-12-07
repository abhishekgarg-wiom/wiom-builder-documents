# Provenance: service-task-to-resolution

Only the orchestrator writes this file.

## Run 2026-10-08 (generate)

Built in the three-folder run; ledger, prompts, leads and test rounds are in
`context/_maintainer/runs/2026-10-08-three-workflows/` (`RUN.md`, `prompts/`, `leads/`, `rounds/service-task-to-resolution/`).

**Scope (owner rulings, 2026-10-08):** from the moment a customer raises an internet problem (customer app, chat, IVR
call, Wiom CX team → tickets / Kapture → Support Resolution OS) to the service task's resolution, including the
escalation ladder, platform takeover, a Netbox swap during a service task and its self-attestation escape. Outage
detection is out. Covers inventory slugs restore-flow, restore-escalation-ladder, netbox-swap,
swap-self-attestation-escape, technician-job-execution (service part).

**Code refs** (snapshots of deployed branches, `snapshot.sh --fetch`, pinned in the run's `repos.txt`): csp-os-yaml
main@15ca74fcf, CSP app (wiom-csp-app-apr09) development@7c2a78e3f (owner ruling; production builds from `master`),
CustomerApp-KOTLIN main@57883948b, booking-service-java main@0d7b57e63, customer-java main@609ac097e, tickets-service-net
main@abd00372c, ivr-service main@22187a196, msg-intent-classifier main@bb3ae6247, router-outage-detection
main@e3c124982, Technician-App main@da3d45530, wiom-hub main@3b7a4ec84, message-orchestrator-service main@630c1cad1,
csp-attention-framework-service main@f6a317ffa (and the run's other repos). Not in the snapshot: ticket-service-java
(the newer record service).

**Method:** lean roles through the Agent tool. One Explore scout; one Opus author (resumed across five passes); one
Opus checker; three test rounds, each a Sonnet problem author, an Opus solver and an Opus grader. About 5.8M tokens.

| Pass or round | Leads (critical / major / minor) | Result |
|---|---|---|
| Author | — | 7 steps, 15 lifecycles, 38 actions, 10 Critical issues; lint 0 |
| Checker | 1 / 3 / 8 | 11 fixed, 1 partly; ISS-42 (Critical: a swap failing after the provisional step corrupts custody), 43 |
| Round 1: customer's repeat fault · CSP's escalated task taken away · Wiom CX reopen or new | 0 / 3 / 5 | not passed (reopen not in the quality ledger; dormant verification path overstated; duplicate-partner-ticket diversion missing); all fixed; ISS-44, 45 |
| Round 2: Technician waiting on a swap verdict · CSP scored on time never given · pile of failed-swap tasks | 1 / 1 / 4 | not passed (failed swap tells the CSP "escalated to the Wiom ops team" when nothing escalates); fixed; app-promise sweep added ISS-46 to 53 |
| Round 3: helpline promise and chat restart · swap "credit" vs a deduction · fault since install handed off | 0 / 1 / 3 | **PASSED**; leads fixed afterwards (helpline half-record path; carry fee; diagnose; installation-defect title), not re-tested |

**Orchestrator spot-checks against code, all held:** Service task states match `ComplaintStatus.java`; RESOLVED →
CLOSED only on first delivery of the quality signal (`TerminalStateGate`); the failed-swap message in both apps'
label files vs `DeviceSwapServiceImpl.java:320` (log only).

**Register:** 54 issues, 12 Critical (ISS-54 from the cross-folder pass).

**Proposed terms and owner questions:** see `context/_maintainer/runs/2026-10-08-three-workflows/owner-questions.md`
(Q3, Q5–Q8 for this folder): who works PLATFORM-executor tasks (UNKNOWN by ruling); "restore task" for TAS's copy only;
the expansion of "CVS"; which record service is live; "calling code".

**Cross-folder check (2026-10-09):** 0 critical / 3 major / 3 minor for this folder; all fixed (ISS-54; §8 names the
new folders); not re-tested.

## Sweep, 2026-10-14

Mode `MODES.md#sweep` (run `context/_maintainer/runs/2026-10-14-sweep/`, change table `prompts/change-table.md`,
K1–K9), skill at `95d534a`, code `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Author commit `258659a`.
Words and issue format only, plus the duration-unit facts (K5); no test round (no ruling changed a design hazard, state, transition or hand-off; MODES.md
step 8). Status unchanged.
Terminology: v0.7

## Revise, 2026-10-14/15 — PASSED 2026-10-15

- **Mode:** revise (`MODES.md#revise`; owner D1, D2, 2026-10-14), run `context/_maintainer/runs/2026-10-14-revise-netbox-service/`,
  branch `context/revise-netbox-service` (worktree). Skill at `f90b8c9` (main after PR #76).
- **Inventory slugs:** restore-flow, restore-escalation-ladder, netbox-swap, swap-self-attestation-escape,
  technician-job-execution (service part), as in 2026-10-08.
- **Code:** the 2026-10-08 snapshot (`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`; refs unchanged since the
  folder was built); CSP app at `development` (7c2a78e3f).
- **Interface inventory:** `interfaces.py` (`--min-hits 2 --expand-modules`, presenter servers) 406 candidates; 16 Sonnet
  readers (15 first-pass, 1 follow-up); 16 files, about 85 rows, closed and ended (rows added in fixes for Help, add a
  team member, Wiom Hub diagnostics and chat, the Hub swap, the quality screen).
- **Agents and passes:** revise author (Opus); checker (1 critical, 3 major, 12 minor); fix 1; cross-folder checker (all
  five folders) and fix 2; round 1 **FAIL** (1 critical, 0 major, 5 minor); fix 3; round 2 **PASS** (0/0/4); fix 4; round 3
  **FAIL** (1 critical: the Wiom Hub swap's carry fee); fix 5; round 4 **PASS** (0/0/5); fix 6; round 5 **PASS** (0/0/4);
  fix 7. **PASSED** on rounds 4 and 5 (two in a row, lint 0 with `--require-inventory`), under the owner's one-off
  exception to the 4-round stop (RULINGS RV-1). Each failing problem was re-asked in the next round and its fix held.
- **Orchestrator spot-checks in code:** shadow mode (no fallback, field false → unknown titles refused); the IVR
  connection switch (no fallback); the rating route (account from the body; forwarded to Quality OS even on a failed
  save); the long-open query (`resolved_at IS NULL`); the quality cycle-closed emission switch (no fallback); carry fee
  opening for IDLE ever-deployed Netboxes.
- **Issues:** new ISS-SERVICE-55 to 68 (Critical: 61 rating, 65 Wiom Hub swap, 66 deactivation-ended tasks as
  long-open); extended 09, 12, 13, 23, 24, 25, 26, 33, 41, 53, 56, 62; withdrawn 11 (production configuration).
- **Questions for the owner (none blocking):** calls on real numbers as the main path; the swap's dead end under its
  defaults; shifting drilldowns left out; a name for Quality OS's per-task score rows; whether an open case should count
  against the CSP; which team uses Wiom Hub's diagnostics and chat tabs; which staff swap is the main path; a global
  name for the inventory system; which team does Hub swaps; whether deactivation-ended tasks should count (recommend no);
  the verdict days (1st and 16th) as fact; whether sending the cycle verdict to earnings is the main path (recommend
  yes); which team answers the IVR's high-pain stages; whether the IVR's unregistered fallback is intended.
- **Tokens:** about 10M (readers about 3.8M; author, checker, seven fixes and the cross-folder share about 3M; five
  rounds about 3.3M).

Terminology: v0.7
