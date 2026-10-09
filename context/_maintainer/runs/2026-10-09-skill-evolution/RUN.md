# Run: diagnose the three-workflow run, evolve the skill, rerun booking and recharge once (2026-10-09)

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
| 0 Set up | running | — | this file; `TERMINOLOGY-REVIEW.md` | |
| 1a Digests | pending | script | `diagnosis/agents.tsv`, `digests/` | |
| 1b Lead table | pending | orchestrator | `diagnosis/leads.tsv` | |
| 1c Analysts (booking, recharge, service, harness) | pending | | `diagnosis/<slug>.md`, `harness.md` | |
| 1d Synthesis | pending | orchestrator | `DIAGNOSIS.md`, `PROPOSAL.md` | |
| 1e Challenge | pending | | `PROPOSAL.md` "Challenged" | |
| 2 Owner checkpoint | pending | owner | | |
| 3 Skill changes | pending | orchestrator | skill files; `skill-improvements` S12+ | |
| 4 booking-to-install rerun | pending | | | |
| 4 recharge-to-isp-renewal rerun | pending | | | |
| 5 Review | pending | | | |

## Event log (newest first)

| When | Event |
|---|---|
| 2026-10-09 | Plan approved. Branch `context/skill-evolution` from `context/three-workflows` (PR #68 still open). Snapshot checked: 22 repos with files. |

## Next action

Phase 0: write `TERMINOLOGY-REVIEW.md`, record the scope rulings in the old run's `owner-questions.md` and NEXT-STEPS,
commit, push, open the draft PR. Then phase 1a: write and run `tools/digest.py`.
