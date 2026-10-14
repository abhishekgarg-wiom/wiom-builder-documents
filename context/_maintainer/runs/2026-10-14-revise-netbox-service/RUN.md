# Run: revise netbox-recovery and service-task-to-resolution (2026-10-14)

Owner, 2026-10-14: revise both folders (D1), at the 2026-10-08 snapshot (D2) — "then we start point 1". Modes:
`MODES.md#revise` and `#several-folders-at-once`. Branch `context/revise-netbox-service`, in the **worktree**
`/Users/dmw/Claude/wiom-builder-documents-revise` (the main checkout stays on the owner's branch
`context/csp-os-version-bump`). Every prompt uses the worktree path as the repo.

- Skill commit: `f90b8c9` (main after PR #76). Skill read from the worktree.
- Snapshot: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (pins in
  `context/_maintainer/runs/2026-10-08-three-workflows/repos.txt`; all 22 repos present). CSP app at
  `development` (7c2a78e3f), as for the other three folders under D2 (one code base for all five).
- Duration list: `context/_maintainer/runs/2026-10-14-sweep/duration-bindings.txt`.
- Rulings: `context/_maintainer/RULINGS.md` (incl. SW-SV1, SW-NB1 to apply here).
- Cost (SKILL.md): about 8–12M tokens per folder.

## Resume protocol
1. Read this file; `git -C /Users/dmw/Claude/wiom-builder-documents-revise log --oneline -10`; `git status`.
2. Snapshot: every repo in the snapshot has files (`find <repo> -type f | wc -l`).
3. A step marked running with no output file: relaunch it fresh from its saved prompt in `prompts/`.
4. Continue from **Next action**.

## State
| Step | netbox-recovery | service-task-to-resolution |
|---|---|---|
| 2 clean `_maintainer/` (D9, stale paths) | done | done (nothing to clean) |
| 3b candidates (`inventory/candidates-*.md`) | 283 candidates, 11 readers | 406 candidates, 15 readers |
| 3b readers | pending | pending |
| 4 author (revise) | pending | pending |
| 5 checker | pending | pending |
| 6 fixes | pending | pending |
| 6b cross-folder | pending | pending |
| 7 round 1 / round 2 | pending | pending |
| 8 record | pending | pending |

## Log
- 2026-10-14: worktree and run set up; netbox provenance paths fixed (02- → 04-workflow-context); candidates built
  with `--min-hits 2 --expand-modules` and presenter servers (CSP gateway, UAF, customer backend, message
  orchestrator); 26 reader prompts filled (`tools/fill_reader.py`).

## Next action
Launch readers in batches of 12 (agent budget); check each has a row or reason for every candidate.
