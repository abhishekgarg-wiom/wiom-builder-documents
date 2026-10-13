# Run: terminology pass on the five workflow folders (2026-10-13)

Owner, 2026-10-13: "start the terminology pass" (after merging PRs #68 and #69). Branch `context/terminology-pass`.
Applies the 2026-10-13 terminology rulings (global files v0.6) to `context/04-workflow-context/*`. Shared prompt:
`prompts/common.md`; the backlog item is in `context/_maintainer/OPEN-ITEMS.md`.

## Resume protocol
1. Read this file; `git log --oneline -10`; `git status`.
2. A folder marked running with no commit: relaunch a fresh author with "Read `<run>/prompts/common.md` and do the pass
   on `<folder>`" (it continues from the files on disk).
3. After each reply: lint 0 on the folder, scope check (only that folder changed), commit.

## State

| Folder | State | Agent | Commit |
|---|---|---|---|
| netbox-recovery | running | | |
| service-task-to-resolution | running | | |
| booking-fee-to-address | running | | |
| address-to-install | running | | |
| recharge-to-isp-renewal | running | | |

## Next action

Wait for the five authors; check, commit each; then tick the OPEN-ITEMS item, record conflicts for the owner, open the PR.
