# Run: three workflow context folders (2026-10-08)

> **Path note (2026-10-13):** `context/02-workflow-context/` was renamed `context/04-workflow-context/` (and a new
> `context/02-os-context/` holds the OS specifications). Paths in this run's files are historical; read `02-workflow-context`
> as `04-workflow-context`.

The ledger for this run, and the single source of truth for resuming it. Plan:
`/Users/dmw/.claude/plans/ticklish-stargazing-whale.md` (approved 2026-10-08). Skill:
`skills/product/workflow-context/SKILL.md`.

## Resume protocol (read this first after any interruption)

1. Read this file, especially **Next action** and the state table.
2. `git -C /Users/dmw/Claude/wiom-builder-documents log --oneline -15` and `git status --porcelain -uall`. Work is on
   branch `context/three-workflows`; the draft PR is listed below.
3. Check the snapshot: `ls ~/Claude/.workflow-context-runs/2026-10-08/src/` should hold every repo in `repos.txt`
   with files in it. If not, rebuild:
   `skills/product/workflow-context/scripts/snapshot.sh ~/Claude/.workflow-context-runs/2026-10-08/src context/_maintainer/runs/2026-10-08-three-workflows/repos.txt`
4. For any step marked **running** whose output file is missing or incomplete, relaunch it. Agent ids don't survive a
   new session: for an author pass, use `prompts/author-fix.md`'s fresh-author mode (fill `prompts/author.md` with
   mode line "The folder exists; you are fixing leads on it", then the fix message).
5. Continue from **Next action**. Every step is safe to re-run; outputs are overwritten, not appended (except the
   three running logs, which only grow).

## Rulings (owner, 2026-10-08)

| Topic | Ruling |
|---|---|
| Folders | `service-task-to-resolution`, `booking-to-install`, `recharge-to-isp-renewal` |
| Service scope | From the customer raising the problem (customer app, chat, IVR call, Wiom CX team → tickets/Kapture → Support Resolution OS) through resolution; includes the escalation ladder, platform takeover, and the Netbox swap during a service task. Outage detection is out. |
| Booking-to-install | Starts when the booking fee payment succeeds; ends when the install task completes or fails, or the booking is cancelled and the booking fee refunded. Owns the customer security deposit collected during install. |
| Recharge-to-ISP-renewal | Starts with the first plan the install creates; ends when the CSP's ISP renewal for that connection succeeds or fails, including the renewal claim. Commission release and CSP payout hand off to earnings. Lapse hands off to netbox-recovery. |
| CSP app ref | `origin/development` (about to ship). Production builds from `master`. |
| Fetch | Allowed: `git fetch` updates remote-tracking refs only. |
| Testing | Full skill: checker, then test rounds until a pass, at most 4 per folder. |
| Issue prefixes | `ISS-SERVICE-NN`, `ISS-BOOKING-NN`, `ISS-RECHARGE-NN` |
| Terms | The CSP's earning for an ISP renewal: **ISP renewal payout**. Free days at install: **extra internet days** (keep apart from "entitlement extension", the service-failure compensation). The happy code: **Handshake** (customer to Technician). Who works PLATFORM-executor service tasks: UNKNOWN. |

## Paths

- Repo: `/Users/dmw/Claude/wiom-builder-documents` · branch `context/three-workflows`
- Run folder: `context/_maintainer/runs/2026-10-08-three-workflows/` (`leads/`, `rounds/<slug>/`, `scout-<slug>.md`,
  `prior-problems-<slug>.txt`, `owner-questions.md`, `updates-for-other-context.md`, `skill-improvements.md`)
- Snapshot: `~/Claude/.workflow-context-runs/2026-10-08/src/` (from `repos.txt`)
- Draft PR: https://github.com/wiom-tech/wiom-builder-documents/pull/68

## State

States: `PENDING → SCOUTED → AUTHORED → CHECKED → FIXED → R1 … R4 → PASSED → CROSS-CHECKED → RECORDED`

| Folder | State | Current or last agent (id) | Output | Last commit | Tokens so far |
|---|---|---|---|---|---|
| service-task-to-resolution | **PASSED** (R3); CROSS-CHECKED (leads fixed); RECORDED | Author a52850d64e6efbf62 (done) | 54 issues; cross-folder pass: 6 leads fixed, ISS-54 | (this commit) | 6.5M |
| booking-to-install | **STOPPED, not passed** (4 rounds); CROSS-CHECKED (leads fixed); RECORDED | Author a4ea6ee0ffec022b4 (done) | 68 issues (24 Critical); ISS-68 | (this commit) | 8.7M |
| recharge-to-isp-renewal | **STOPPED, not passed**; CROSS-CHECKED (leads fixed); RECORDED; waiting for owner Q20 | Author a1208877676625f71 (done) | 59 issues (16 Critical); cross-folder pass: R1–R5 fixed | (this commit) | 7.7M |
| netbox-recovery (existing) | CROSS-CHECKED (leads fixed by a fresh author against the 2026-10-08 snapshot) | fresh author (done) | provenance entry "Cross-folder pass, 2026-10-09" | d3be78e | — |

## Event log

| When | Event |
|---|---|
| 2026-10-09 | Phase 6: skill improvements S1–S11 applied (SKILL.md: CSP app branch per run, journey folders, unique prefix, ls-remote and fetch, experiments and remote config, several folders at once; author and checker prompts: app-promise check, open the code yourself; solver and guide: router first; TEMPLATE: router rows, cited sibling ids; lint accepts a sibling folder's Critical ids, tested). Run logs folded into `context/_maintainer/NEXT-STEPS.md`. Provenance open lines closed. |
| 2026-10-09 | netbox-recovery cross-folder pass done (lint 0), commit d3be78e. |
| 2026-10-08 | Plan approved. Branch created from main@ee14b87. Run folder created. |
| 2026-10-08 | Draft PR #68 opened. |
| 2026-10-08 | Phase 1: all three scouts done; scout notes written. Owner term rulings Q1–Q4 recorded. |
| 2026-10-09 | booking final fix pass 5 done (lint 0): round 4 and cross-folder leads; ISS-68 (Critical). Provenance written (not passed). |
| 2026-10-09 | booking round 4: 1 critical / 1 major / 4 minor — not passed (re-picked date dropped by TAS after technician assignment while the booking service saves it; Wiom Hub Refund Requests missing). Four rounds done: **stopped, not passed**. Final fix pass 5 sent with round 4 and cross-folder leads. |
| 2026-10-09 | recharge cross-folder pass done (lint 0): R1–R5 fixed. |
| 2026-10-09 | service cross-folder pass done (lint 0): ISS-SERVICE-54; §8 names the new folders. |
| 2026-10-09 | Cross-folder check: 0 critical / 10 major / 18 minor (netbox 2/6, service 3/3, booking 3/6, recharge 2/3). I9 resolved: no contradiction (netbox omits two cases). Fix passes sent: service, recharge (own authors), netbox (fresh author). Booking's go with its round 4 fixes. |
| 2026-10-09 | Phase 5 cross-folder check launched early (prompt `prompts/cross-folder-check.md`), alongside booking round 4. |
| 2026-10-09 | booking fix pass 4 done (lint 0, scope clean). Round 4 solver launched. |
| 2026-10-09 | booking round 3: 0 critical / 3 major / 9 minor — not passed (quality scoring condition; invented Wi-Fi password writer; post-install customer app). Round 4 (last) after fix pass 4. |
| 2026-10-09 | booking fix pass 3 done (lint 0, scope clean). Round 3 next. |
| 2026-10-09 | booking round 2: 1 critical / 2 major / 7 minor — not passed (the payout 'install proof' is ISP renewal proof, documented in the recharge folder; install verification rules; refund status shown in chat). Majors fell 3→2: continue to round 3. Fix pass 3 sent. |
| 2026-10-08 | recharge fix pass 4 done (lint 0): ISS-57 (Critical), 58, 59; wider screen sweep. Provenance written (not passed). |
| 2026-10-08 | recharge round 3: 1 critical / 3 major / 4 minor — not passed (Wiom Hub 'ISP Recharge History' shows unproven ISP renewals as done; wallet, install messages and usage tab missing). Majors 1→3→3: stop rule ends testing; **not passed**. Fix pass 4 sent with a sweep of every screen showing this workflow's records. Owner may choose a 4th round (rubric max is 4). |
| 2026-10-08 | service fix pass 4 done (lint 0); provenance written. Waits for the cross-folder check. |
| 2026-10-08 | **service round 3 PASSED**: 0 critical / 1 major / 3 minor (helpline half-record path). Fix pass 4 sent for its leads. Rounds: r1 0/3/5, r2 1/1/4, r3 0/1/3. |
| 2026-10-08 | booking fix pass 2 done: lint 0, scope clean; sweep found many broken app promises. Round 2 next. |
| 2026-10-08 | booking round 1: 2 critical / 3 major / 6 minor — not passed; all app-side (date picker range; red = gateway OVERDUE, orchestrator confirmed). Fix pass 2 sent with app sweep. Recharge fix pass 3 done (lint 0); round 3 started. Service round 3 problems being written. |
| 2026-10-08 | service fix pass 3 done: lint 0, scope clean; sweep found 7 more broken app promises (ISS-46 to 53). Round 3 next. |
| 2026-10-08 | recharge round 2: 1 critical / 3 major / 3 minor — not passed (portal run marked SUCCESS with nothing renewed and paid, orchestrator confirmed). Majors rose 1→3; if round 3 also doesn't fall, stop rule ends this folder. Fix pass 3 sent with app sweep. |
| 2026-10-08 | service round 2: 1 critical / 1 major / 4 minor — not passed (failed swap says 'escalated to the Wiom ops team' but nothing escalates; orchestrator confirmed). Majors fell 3→1, so continue. Fix pass 3 sent with a sweep of every app promise. |
| 2026-10-08 | recharge fix pass 2 done: lint 0, scope clean. Small note pass sent (I11 wording). Round 2 problem author launched in parallel. |
| 2026-10-08 | booking fix pass 1 done: lint 0, scope clean; main path restructured. Round 1 next. Pending for recharge author: ISS-BOOKING-54 confirms the access-ordering fact (I11). |
| 2026-10-08 | recharge round 1: 1 critical / 1 major / 1 minor — not passed (the CSP's mark-done dialog can't be dismissed and its only button claims; orchestrator confirmed). Fix pass 2 sent, with a re-read of every CSP app action row. Service round 2 solver running. |
| 2026-10-08 | service fix pass 2 done: lint 0, scope clean. Round 2 next. |
| 2026-10-08 | service round 1: 0 critical / 3 major / 5 minor — not passed (reopen not in the quality ledger; dormant verification path overstated; duplicate-partner-ticket diversion missing). Fix pass 2 sent. Recharge round 1 grader launched. |
| 2026-10-08 | booking checker: 1/8/15; critical: main path is legacy — only I3, J3, J4, J5 groups are assigned to new bookings (orchestrator confirmed in the customer app); 20 of 23 Critical issues real as written; ISS-17, 19 → High. Fix pass 1 sent. |
| 2026-10-08 | recharge fix pass 1 done: lint 0, scope clean. Round 1 next. |
| 2026-10-08 | recharge checker: 1/6/18; all 12 Critical confirmed; new Critical: correction balance forgiven, not deducted (orchestrator confirmed in code; shared with booking ISS-16, logged I10). Fix pass 1 sent. Service round 1: problems written, solver running. |
| 2026-10-08 | service fix pass 1 done: lint 0, scope clean. Its Connection trigger fix (deactivation-complete has no sender; custody reconfirm only when it names the connection) agrees with netbox-recovery. Test round 1 next. |
| 2026-10-08 | booking-to-install authored: lint 0, scope clean; Install task's 24 states match `CandidateState.java`; FEE_COLLECTION_PENDING → INSTALLATION_IN_PROGRESS_POST_FEE on FEE_PAID matches `InstallationStateMachine.java:339`. 23 Critical issues: checker to test each. Checker launched. |
| 2026-10-08 | service checker: 1/3/8; all 10 Critical issues confirmed; new Critical: failed swap after PROVISIONAL corrupts custody. Connection triggers differ from netbox-recovery (logged I9). Fix pass 1 sent to the author. |
| 2026-10-08 | recharge-to-isp-renewal authored: lint 0, scope clean; spot-checked the ISP renewal task states (match the TAS migration constraint) and ACTION_REQUIRED → RESOLVED (`recharge/.../InboundEventProcessingServiceImpl.java`, supply renewal resolved). Checker launched. |
| 2026-10-08 | service-task-to-resolution: checker launched (prompt `prompts/checker-service-task-to-resolution.md`). Folders now move independently (pipelined). |
| 2026-10-08 | service-task-to-resolution authored: lint 0, scope clean; spot-checked the Service task states (match `ComplaintStatus.java`) and RESOLVED → CLOSED (`TerminalStateGate`). Some TAS facts came from the author's helper agents: checker to cover. |
| 2026-10-08 | Phase 2: three Opus authors launched in parallel (baseline git status was clean). |
| 2026-10-08 | Phase 1: three Explore scouts launched (read-only; reports come back to the orchestrator, who writes the scout files). |
| 2026-10-08 | Phase 0: fetched and snapshotted 22 repos (all `files=N`); shas pinned in `repos.txt` (csp-os-yaml main@15ca74fcf, CSP app development@7c2a78e3f, CustomerApp main@57883948b, booking-service-java main@0d7b57e63). |

## Next action

Run done. Waiting on the owner: review and merge PR #68; answer `owner-questions.md` Q5–Q20 (Q20: a fourth test
round for recharge-to-isp-renewal, or accept it as not passed). Everything still owed is in
`context/_maintainer/NEXT-STEPS.md`. If the owner asks for Q20's round: `python3 fill_prompt.py problem-author
recharge-to-isp-renewal 4 "<mix>"`, then solver and grader, as in rounds 1–3.
