# Provenance: booking-fee-to-address

Only the orchestrator writes this file.

## Run 2026-10-09 to 10 (split from booking-to-install, under the evolved skill) — **PASSED (two passing rounds)**

Built in the skill-evolution run; ledger, diagnosis, prompts, leads and the round are in `context/_maintainer/runs/2026-10-09-skill-evolution/` (`RUN.md`,
`diagnosis/`, `prompts/`, `leads/`, `rounds/booking-fee-to-address/`). The run diagnosed the 2026-10-08 run's agent transcripts,
changed the skill (S12–S38), then split `booking-to-install` (which had stopped after four rounds without a pass) into
`booking-fee-to-address` and `address-to-install`, at the owner's split point: the booking sent to CSP OS as a
connection request after the customer's address.

**Scope (owner rulings, 2026-10-09):** from the booking fee payment, through the install date (groups that pick it first) and the customer's address, to the booking sent to CSP OS as a connection request; and the booking fee refund on any cancel. Rulings applied: booking-fee-to-address owns the booking fee refund on
any cancel; the install payout hands off at its trigger (verification and release are earnings', no folder); the Wiom
CX team handles refunds; after install, internet problems go to service and plan questions to recharge.

**Code refs:** csp-os-yaml main@15ca74fcf, booking-service-java main@0d7b57e63, CustomerApp-KOTLIN main@57883948b, CSP app (wiom-csp-app-apr09) development@7c2a78e3f (owner ruling; production builds from `master`), Technician-App main@da3d45530, customer-java main@609ac097e, wiom-hub main@3b7a4ec84 and the rest of the 2026-10-08 snapshot (pinned in `context/_maintainer/runs/2026-10-08-three-workflows/repos.txt`).

**Method (evolved skill):** `interfaces.py` candidate list; 8 Sonnet interface readers (plus 3 follow-up readers
for screens left unread) wrote the staging inventory; then one fresh Opus author per new folder in parallel; an Opus
checker; a fix pass; the five-folder cross-folder check and its fix pass; one test round (Sonnet problem author, Opus
solver with sibling folders frozen at d3cdaeb, Opus grader grading under both rubrics). Inventory: 14 staging rows taken plus 11 added; 22 end as actions, 3 not design-level. Issue ids:
Keeps ISS-BOOKING ids; ISS-BOOKING-01, 05, 21, 23, 25 moved to address-to-install as ISS-INSTALL-15, 01, 13, 12, 18.

| Pass or round | Leads (critical / major / minor) | Result |
|---|---|---|
| Author (aec9e380523edbf49) | — | lint 0 |
| Checker | 1 / 1 / 12 | all fixed: ISS-BOOKING-76 (Critical: the per-account timer record carries a re-booking's cancel timers over from an old payment; orchestrator confirmed `BookingLifecycleService.java:77-101, 937-947`); ISS-24 widened; ISS-77 |
| Cross-folder check | 0 / 0 / 4 (this folder) | all fixed |
| Round 1 (three new problems; no regression problem) | 0 / 0 / 2 | **passed**; minor: every cancel stores a reason and a time (precedent missed); a refused request's date-breach messages. Passes under the 2026-10-08 rubric too. Not fixed yet (the run stops after the grade for review). |

Under the rubric a folder is PASSED after two passing rounds in a row; this folder has one.

**Orchestrator spot-checks against code, all held:** ISS-BOOKING-69 (`AddressService.java:1133-1135`: the request trigger counts CUSTOMER_SLOT_CONFIRMED as paid; the date accept has no payment check); every critical and major checker and cross-folder lead
was confirmed in code before relay.

**Owner questions:** the run's `owner-questions.md` (R3–R7) and `context/_maintainer/TERMINOLOGY-REVIEW.md` (T27, T28).

### Fix pass 2, round 2 and fix pass 3 (2026-10-10) — **PASSED**

- **Fix pass 2:** round 1's 2 minor leads (cancel reason and time; a refused request's date-breach messages), plus the owner's answers R3, R4 (code governs: the plan-at-booking group's payment is its first plan), R5 (Wiom CX team for the config screens). Lint 0.
- **Round 2:** three problems (siblings frozen at cc4b7ad): **0 / 0 / 1, passed.** Round 1 was 0 / 0 / 2, so this is the
  second passing round in a row: the folder is **PASSED** under the rubric.
- **Fix pass 3:** round 2's leads: the CSP side re-reads the booking's address each time the install detail opens (the folder said it kept the old copy); fixed in fix pass 3. Lint 0. Not re-tested (the folder had already passed).


## Sweep, 2026-10-14

Mode `MODES.md#sweep` (run `context/_maintainer/runs/2026-10-14-sweep/`, change table `prompts/change-table.md`,
K1–K9), skill at `95d534a`, code `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Author commit `a3b51e6`.
Words and issue format only, plus the duration-unit facts (K5); no test round (no ruling changed a design hazard, state, transition or hand-off; MODES.md
step 8). Status unchanged.
Terminology: v0.7
