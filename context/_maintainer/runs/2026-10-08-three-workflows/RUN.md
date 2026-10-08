# Run: three workflow context folders (2026-10-08)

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
| service-task-to-resolution | PENDING (scout running) | Explore a83e3bb1df8084492 | scout report → `scout-service-task-to-resolution.md` | — | 0 |
| booking-to-install | PENDING (scout running) | Explore af72619f4ae0d57d1 | scout report → `scout-booking-to-install.md` | — | 0 |
| recharge-to-isp-renewal | PENDING (scout running) | Explore aa302b5c015629d8d | scout report → `scout-recharge-to-isp-renewal.md` | — | 0 |

## Event log

| When | Event |
|---|---|
| 2026-10-08 | Plan approved. Branch created from main@ee14b87. Run folder created. |
| 2026-10-08 | Draft PR #68 opened. |
| 2026-10-08 | Phase 1: three Explore scouts launched (read-only; reports come back to the orchestrator, who writes the scout files). |
| 2026-10-08 | Phase 0: fetched and snapshotted 22 repos (all `files=N`); shas pinned in `repos.txt` (csp-os-yaml main@15ca74fcf, CSP app development@7c2a78e3f, CustomerApp main@57883948b, booking-service-java main@0d7b57e63). |

## Next action

Phase 1: launch three Explore scouts (one per folder), write `scout-<slug>.md`, and ask the owner any blocking terminology questions before authors start.
