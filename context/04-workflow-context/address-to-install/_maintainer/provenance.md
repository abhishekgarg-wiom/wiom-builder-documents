# Provenance: address-to-install

Only the orchestrator writes this file.

## Run 2026-10-09 to 10 (split from booking-to-install, under the evolved skill) — **PASSED (two passing rounds)**

Built in the skill-evolution run; ledger, diagnosis, prompts, leads and the round are in `context/_maintainer/runs/2026-10-09-skill-evolution/` (`RUN.md`,
`diagnosis/`, `prompts/`, `leads/`, `rounds/address-to-install/`). The run diagnosed the 2026-10-08 run's agent transcripts,
changed the skill (S12–S38), then split `booking-to-install` (which had stopped after four rounds without a pass) into
`booking-fee-to-address` and `address-to-install`, at the owner's split point: the booking sent to CSP OS as a
connection request after the customer's address.

**Scope (owner rulings, 2026-10-09):** from the connection request, through allocation to a CSP, the install date, Technician assignment and the on-site steps (customer security deposit, install Handshake), to the install completing (install payout triggered) or failing; the customer security deposit refund on a failed install. Rulings applied: booking-fee-to-address owns the booking fee refund on
any cancel; the install payout hands off at its trigger (verification and release are earnings', no folder); the Wiom
CX team handles refunds; after install, internet problems go to service and plan questions to recharge.

**Code refs:** csp-os-yaml main@15ca74fcf, booking-service-java main@0d7b57e63, CustomerApp-KOTLIN main@57883948b, CSP app (wiom-csp-app-apr09) development@7c2a78e3f (owner ruling; production builds from `master`), Technician-App main@da3d45530, customer-java main@609ac097e, wiom-hub main@3b7a4ec84 and the rest of the 2026-10-08 snapshot (pinned in `context/_maintainer/runs/2026-10-08-three-workflows/repos.txt`).

**Method (evolved skill):** `interfaces.py` candidate list; 8 Sonnet interface readers (plus 3 follow-up readers
for screens left unread) wrote the staging inventory; then one fresh Opus author per new folder in parallel; an Opus
checker; a fix pass; the five-folder cross-folder check and its fix pass; one test round (Sonnet problem author, Opus
solver with sibling folders frozen at d3cdaeb, Opus grader grading under both rubrics). Inventory: 87 staging rows plus 10 added (and more in the fix pass); about 98 end, 92 as actions. Issue ids:
ISS-INSTALL-NN; issues moved from the old register carry '(formerly ISS-BOOKING-NN)'.

| Pass or round | Leads (critical / major / minor) | Result |
|---|---|---|
| Author (a66ec9cf98d23b524 (split); fresh fix author a7845cb966e115dda) | — | lint 0 |
| Checker | 0 / 3 / 9 | all fixed: the install marker can go back from VERIFY_HAPPY_CODE (ISS-INSTALL-56, orchestrator confirmed both writers set BOOKING_CREATE_SIGNAL with no check); notification events; refund ruling applied; ISS-56 to 60 |
| Cross-folder check | 0 / 1 / 10 (this folder) | all fixed |
| Round 1 (three new problems; no regression problem) | 0 / 1 / 6 | **passed**; major P2-1: the Technician's red 'time has run out' banner shows only after the CSP reports the install failed; the gateway's overdue red never reaches the Technician's app (root cause U; inventory status: action row). Passes under the 2026-10-08 rubric too. Not fixed yet (the run stops after the grade for review). |

Under the rubric a folder is PASSED after two passing rounds in a row; this folder has one.

**Orchestrator spot-checks against code, all held:** ISS-INSTALL-17 (`InboundEventProcessingServiceImpl.java:1614-1671`, `BookingClosureSignalEmitter.java:27`: a closure on routing failure leaves the connection REQUESTED, and closures are not deduplicated); every critical and major checker and cross-folder lead
was confirmed in code before relay.

**Owner questions:** the run's `owner-questions.md` (R3–R7) and `context/_maintainer/TERMINOLOGY-REVIEW.md` (T27, T28).

### Fix pass 2, round 2 and fix pass 3 (2026-10-10) — **PASSED**

- **Fix pass 2:** round 1's 1 major (the Technician's red banner appears only after a reported failure; the gateway's lowercase overdue never reaches the app; orchestrator re-read both sides) and 6 minor leads; ISS-INSTALL-61, 62, plus the owner's answers R6 (install-day first-plan refund stays here), R7 (Wiom CX team). Lint 0.
- **Round 2:** three problems (siblings frozen at cc4b7ad): **0 / 0 / 3 (P1 re-asked round 1's failing problem: the major fix held), passed.** Round 1 was 0 / 1 / 6, so this is the
  second passing round in a row: the folder is **PASSED** under the rubric.
- **Fix pass 3:** round 2's leads: Handshake-code resend route exists but no app calls it; Clock B's escalation has no subscriber; Booking Detail shows a deposit only after payment; landmark from the creation copy; all fixed in fix pass 3. Lint 0. Not re-tested (the folder had already passed).


## Sweep, 2026-10-14

Mode `MODES.md#sweep` (run `context/_maintainer/runs/2026-10-14-sweep/`, change table `prompts/change-table.md`,
K1–K9), skill at `95d534a`, code `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/`. Author commit `a3b51e6`.
Words and issue format only, plus the duration-unit facts (K5); no test round (no ruling changed a design hazard, state, transition or hand-off; MODES.md
step 8). Status unchanged.
Terminology: v0.7
