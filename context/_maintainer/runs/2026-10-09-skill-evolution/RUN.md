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
| 0 Set up | done | — | this file; `TERMINOLOGY-REVIEW.md`; draft PR #69 (base `context/three-workflows`) | ff99f06 |
| 1a Digests | done | `tools/digest.py` | `diagnosis/agents.tsv` (140 agents, 79 from the run), `digests/` | (this commit) |
| 1b Lead table | folded into 1c: each analyst's report opens with its folder's lead table; the orchestrator merges them into `leads.tsv` | orchestrator | `diagnosis/leads.tsv` | |
| 1c Analysts (booking, recharge, service, harness) | running | booking aabb35869f5995ede, recharge adc7c9e1e8b35c64c, service a01d40df137764008, harness a4fcfc06da520e306 (prompts `prompts/analyst-*.md`) | `diagnosis/<slug>.md`, `harness.md` | |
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
| 2026-10-09 | 1c: four Opus analysts launched (booking, recharge, service, harness); no helpers allowed. |
| 2026-10-09 | 1a: digests built. Early signals: the authors' contexts reached 733k–911k tokens; each author ran 7–8 helper agents (some spawned their own); authors read 10–27 files with the Read tool, mostly working through bash and helpers. The run used the skill at `ee14b87` (S1–S11 came after). |
| 2026-10-09 | Phase 0 done: terminology review list, scope rulings recorded, draft PR #69. |
| 2026-10-09 | Plan approved. Branch `context/skill-evolution` from `context/three-workflows` (PR #68 still open). Snapshot checked: 22 repos with files. |

## Next action

Phase 1c: wait for the four analysts. On each reply: check its report exists and has the lead table; commit. If
interrupted, relaunch any analyst whose report is missing or unfinished, with the pointer prompt: "Read
`<run>/prompts/analyst-common.md`, then do the task in `<run>/prompts/analyst-<subject>.md`." Then 1b (merge lead
tables into `leads.tsv`) and 1d synthesis.
