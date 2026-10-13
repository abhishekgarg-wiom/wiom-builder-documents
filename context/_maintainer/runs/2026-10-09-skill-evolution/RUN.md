# Run: diagnose the three-workflow run, evolve the skill, rerun booking and recharge once (2026-10-09)

> **Path note (2026-10-13):** `context/02-workflow-context/` was renamed `context/04-workflow-context/` (and a new
> `context/02-os-context/` holds the OS specifications). Paths in this run's files are historical; read `02-workflow-context`
> as `04-workflow-context`.

The ledger for this run and the single source of truth for resuming it. Plan: `PLAN.md` in this folder (a copy of the
plan the owner approved on 2026-10-09). Skill: `skills/product/workflow-context/`. Previous run:
`../2026-10-08-three-workflows/`.

## Resume protocol (read this first after any interruption)

1. Read this file, especially **Next action** and the state table.
2. `git -C /Users/dmw/Claude/wiom-builder-documents log --oneline -15` and `git status --porcelain -uall`. Work is on
   branch `context/skill-evolution` (stacked on `context/three-workflows`, PR #68, until that merges).
3. Check the snapshot: `~/Claude/.workflow-context-runs/2026-10-08/src/` holds 22 repos, each with files. If not,
   rebuild: `skills/product/workflow-context/scripts/snapshot.sh ~/Claude/.workflow-context-runs/2026-10-08/src context/_maintainer/runs/2026-10-08-three-workflows/repos.txt`.
4. Phase 1 digests: re-run `python3 tools/digest.py` (idempotent). For any step marked **running** whose output file
   is missing or incomplete, relaunch it fresh from its saved prompt in `prompts/` (agent ids don't survive a new
   session).
5. Continue from **Next action**. Every step is safe to re-run; outputs are overwritten only by their own step.

## Rulings (owner, 2026-10-09)

| Topic | Ruling |
|---|---|
| Rerun shape | A fresh author revises each existing folder under the updated skill, a checker checks it, a fix pass, then **one** test round. Stop after the grade and review together. |
| Checkpoint | Show the diagnosis and proposed skill changes before editing the skill. |
| Install payout | Booking ends when the install completes and the payout is triggered; verification and release are earnings' work (no folder). Recharge owns only the ISP renewal proof review. |
| After install | Split by subject: internet problems → service; plan and recharge questions → recharge; booking ends at install complete and names both hand-offs. |
| Refunds | By what is refunded: booking owns the booking fee refund after a cancellation and the customer security deposit refund when an install fails; recharge owns plan refunds and refund disputes. Each describes Wiom Hub's Refund Requests queue for its own refunds. |
| Wiom Hub teams | The Wiom Ops team reviews ISP renewal proofs; the Wiom CX team handles refunds. |
| Zero-deposit split | For zero-deposit groups other than J2, the whole booking payment is the booking fee; the first plan is separate. |
| Proposal | `diagnosis/PROPOSAL.md` approved as written (owner, 2026-10-09); surface readers are Sonnet, writing pointer rows. |
| Booking split | booking-to-install becomes two folders. **`booking-fee-to-address`**: from the booking fee paid to the customer's address input and the booking sent to CSP OS to spawn a connection (the connection request). **`address-to-install`**: from the connection request to the install completing or failing. The first owns the booking fee and its refund on any cancellation (a cancellation in the second hands off to it); the second owns the customer security deposit refund when an install fails. |
| Terminology | Questions are recorded in `context/_maintainer/TERMINOLOGY-REVIEW.md` for a later review; not applied in this run. |
| Snapshot | Reuse the 2026-10-08 snapshot (same shas), so results compare with earlier rounds. |

## Paths

| What | Where |
|---|---|
| Agent transcripts (evidence) | `~/.claude/projects/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/subagents/agent-<id>.jsonl` and `.meta.json` |
| Orchestrator transcript | `~/.claude/projects/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631.jsonl` |
| Code snapshot | `~/Claude/.workflow-context-runs/2026-10-08/src/` |
| Diagnosis | `diagnosis/` (`agents.tsv`, `digests/`, `leads.tsv`, analyst reports, `DIAGNOSIS.md`, `PROPOSAL.md`) |

## State

| Phase / folder | State | Agent | Output | Commit |
|---|---|---|---|---|
| 0 Set up | done | — | this file; `TERMINOLOGY-REVIEW.md`; draft PR #69 (base `context/three-workflows`) | ff99f06 |
| 1a Digests | done | `tools/digest.py` | `diagnosis/agents.tsv` (140 agents, 79 from the run), `digests/` | (this commit) |
| 1b Lead table | done (merged from the folder analysts' tables) | orchestrator | `diagnosis/leads.tsv` (57 leads) | (this commit) |
| 1c Analysts (booking, recharge, service, harness) | done | booking aabb35869f5995ede, recharge adc7c9e1e8b35c64c, service a01d40df137764008, harness a4fcfc06da520e306 (prompts `prompts/analyst-*.md`) | `diagnosis/<slug>.md`, `harness.md` | |
| 1d Synthesis | done | orchestrator | `DIAGNOSIS.md`, `PROPOSAL.md` | (this commit) |
| 1e Challenge | done; folded into `PROPOSAL.md` ("What the challenge changed") | aec154e3f83ae8ff8 | `diagnosis/CHALLENGE.md` | (this commit) |
| 2 Owner checkpoint | done: proposal approved; Sonnet pointer rows; booking split in two | owner | rulings table | (this commit) |
| 3 Skill changes | done: S12–S35 applied; consistency review (29 leads) fixed as S36 | orchestrator; reviewer aa76b1f24bd87680f | `skill-improvements.md`, `skill-review.md` | ccef98d, 304fa6a, d991fe1 |
| 4.1 Interface inventory | booking done (8 files, 101 rows; 3 follow-up readers); recharge waiting on its customer-app reader (7 of 8 files, 44 rows); service control done | 20 Sonnet readers so far | `<folder>/_maintainer/interfaces/*.md`; `interfaces/control-service/` (comparison running) | 957dd0d, 18f74e2 |
| 4 booking-fee-to-address (split from booking-to-install) | CHECKED 1/1/12; FIXED (pass 1, lint 0; ISS-76 Critical) | author aec9e380523edbf49 | `leads/booking-fee-to-address-checker.md` | (this commit) |
| 4 address-to-install (split from booking-to-install) | CHECKED 0/3/9; FIXED (pass 1 by fresh author a7845cb966e115dda, lint 0; ISS-56 to 60) | author a66ec9cf98d23b524 | `leads/address-to-install-checker.md` | (this commit) |
| 4 recharge-to-isp-renewal rerun | CHECKED 0/1/10; FIXED (pass 1, lint 0; 9 fixed, 2 to owner) | author a71dc010f7f7ba9f0; checker a8286cdbd02ef9e82 | `leads/recharge-to-isp-renewal-checker.md` | 3e2cb32 |
| 4.4 Cross-folder check | done: 0/2/31; all fixed (recharge ISS-69 Critical; NBREC-196 and RECHARGE-39 aligned to Critical); booking-to-install retired; index, registry (S45, S47), INDEX and guide updated | checker a411e459be89efbff | `leads/cross-folder-checker.md` | d3cdaeb |
| 4.5 Round 1 (three folders) | done: booking-fee-to-address 0/0/2, address-to-install 0/1/6, recharge 0/0/3: all passed, under both rubrics; not fixed (stop for review) | graders a4f5955b671a3b519, ac6364a824dd722e9, a15b93a278a508c00 | `rounds/<slug>/r1-grade.md` | f61af7d |
| 6 Fix pass and round 2 (owner, 2026-10-10) | done: fix pass 2; round 2 0/0/1, 0/0/3 (regression held), 0/0/4; all three PASSED; fix pass 3 for round 2's minors (lint 0) | | `rounds/<slug>/r2-*.md`; `RESULT.md` "Round 2" | (this commit) |
| 5 Review | done: `RESULT.md`; provenance for the three folders; index statuses; NEXT-STEPS; skill lesson S39 | orchestrator | `RESULT.md` | (this commit) |

## Event log (newest first)

| When | Event |
|---|---|
| 2026-10-10 | Round 2 passed for all three folders; all three PASSED (two passing rounds in a row). Fix pass 3 fixed round 2's eight minors. Provenance, index, RESULT, OPEN-ITEMS updated. |
| 2026-10-10 | Fix pass 2 done for all three folders (round 1 leads and owner answers); the address-to-install major re-read on both sides by the orchestrator. Round 2: problems written (address-to-install P1 re-asks r1 P2); siblings frozen at cc4b7ad; solvers launched. |
| 2026-10-10 | Owner answered R1–R10 (R8 traced in code first: the run records only; Collect sends the ordinary claim; ruled not a defect). Owner: go for the fix pass and round 2. Backlog consolidated in `context/_maintainer/OPEN-ITEMS.md`. |
| 2026-10-10 | Round 1 graded: all three folders passed (0/0/2, 0/1/6, 0/0/3), also under the 2026-10-08 rubric. Phase 5 review written (`RESULT.md`). Run stops here for the owner. |
| 2026-10-10 | Cross-folder check 0/2/31 (first run's was 0/10/18); both majors confirmed in code and fixed; all five folders lint 0. booking-to-install retired. Round 1: problems written (Sonnet), solvers launched with siblings frozen at d3cdaeb. |
| 2026-10-10 | All three folders checked and fixed. Checker leads (critical/major/minor): recharge 0/1/10 (2026-10-08 first check: 1/6/18), booking-fee-to-address 1/1/12, address-to-install 0/3/9 (old booking folder's first check: 1/8/15). Every critical and major lead confirmed in code by the orchestrator before relay. Cross-folder check launched (prompt `prompts/cross-folder-check.md`). |
| 2026-10-10 | Both booking halves authored (lint 0). The staging inventory's 101 rows split exactly: 14 to booking-fee-to-address, 87 to address-to-install (plus 11 and 10 added rows). Orchestrator confirmed ISS-BOOKING-69 (`AddressService.java:1133-1135`, `SlotConfirmationHandler`) and ISS-INSTALL-17 (`InboundEventProcessingServiceImpl.java:1614-1671`, `BookingClosureSignalEmitter.java:27`). Owner questions R4–R7; proposed terms to TERMINOLOGY-REVIEW T27. The old booking-to-install folder stays until the cross-folder check, then is removed. |
| 2026-10-10 | Recharge revise done: 88 inventory rows ended (67 actions, 21 not design-level), Recharge offer lifecycle added, ISS-60 to 66 (63 Critical: proof review and verification-list routes check no permission). Orchestrator confirmed ISS-63 (`VerificationDispatcherFilter.java:38-41`, `SecurityConfig.java:19`) and the Recharge offer states (`OfferStatus.java`). Owner questions R1–R3 logged. Checker launched. |
| 2026-10-10 | Control (service CSP app inventory vs the passed folder, `interfaces/control-service/COMPARISON.md`): 36 rows; the folder already held 21 of 24 design-level facts, every message that says what the system did included; 3 small design-level gaps (one-tap gate check and swap request; Resolve failure message after the task left the Technician; swap Help only logs). Verdict: the pass was not luck; the inventory over-includes as content (12 of 36 below design level) but works as a checklist. The 3 gaps are logged for a later service fix pass (not in this run's scope). Recharge revise author launched (a71dc010f7f7ba9f0). |
| 2026-10-10 | Booking inventory complete; the two split authors launched (baseline git status clean). Lint fixed to read every row layout (S38). Recharge waits on its customer-app reader; control comparison running. |
| 2026-10-09 | Phase 3 done (S12–S36). Phase 4: candidate lists written (booking 125, recharge 148, service control 122 with `--min-hits 2`); 15 reader prompts; first batch of 12 launched. |
| 2026-10-09 | Phase 2 done: owner approved PROPOSAL.md as written, Sonnet pointer-row surface readers, and split booking at the address input / connection request into `booking-fee-to-address` and `address-to-install`; the first owns the booking fee refund. |
| 2026-10-09 | 1e: challenger's 9 points folded in: authoring discipline ranked first (65% of leads were in code already read); fix reviewer dropped for orchestrator both-sides re-reads; surface readers become Sonnet pointer rows; merges; rerun gains a service control, the cross-folder check, double grading and inventory tagging. Phase 2: presented to the owner. |
| 2026-10-09 | 1d: `DIAGNOSIS.md` and `PROPOSAL.md` written. 1e: challenger launched. |
| 2026-10-09 | 1c done. Orchestrator re-checked four key claims (refused spawns; false "read the cited code" replies; failed-swap screen parked in builder notes; grader claim copied in `341915f`): all held. 57 leads: U 18, E 13, A 13, R 6, S 4, F 3, T 0. Main surprise: 5 of the recharge author's 8 helpers were refused by the 20-agent limit, silently. |
| 2026-10-09 | 1c: four Opus analysts launched (booking, recharge, service, harness); no helpers allowed. |
| 2026-10-09 | 1a: digests built. Early signals: the authors' contexts reached 733k–911k tokens; each author ran 7–8 helper agents (some spawned their own); authors read 10–27 files with the Read tool, mostly working through bash and helpers. The run used the skill at `ee14b87` (S1–S11 came after). |
| 2026-10-09 | Phase 0 done: terminology review list, scope rulings recorded, draft PR #69. |
| 2026-10-09 | Plan approved. Branch `context/skill-evolution` from `context/three-workflows` (PR #68 still open). Snapshot checked: 22 repos with files. |

## Next action

**Run complete.** Waiting on the owner for the items in `context/_maintainer/OPEN-ITEMS.md` (terminology review
T1–T29, merging PR #68 then #69, the service and netbox follow-ups, production checks, the engineering hand-off).
