# Run: sweep of the five folders to the 2026-10-14 skill (2026-10-14)

Owner, 2026-10-14: "sure" (start the sweep). Mode: `MODES.md#sweep`. Branch `context/sweep-2026-10-14`.
Skill at commit `8c2f81e` (main after PR #72 and #74, plus this branch's lint-terms and "Which file wins" change).
Code: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (all five; netbox was built from 2026-10-01, which
no longer exists, and is revised to 2026-10-08 next). Change table: `prompts/change-table.md`.

## Resume protocol
1. Read this file; `git log --oneline -10`; `git status`.
2. A folder marked running with no commit: relaunch a fresh author from its saved prompt in `prompts/`.
3. After each reply: lint 0 on the folder, scope check (only that folder), commit; collect conflicts in `conflicts.md`.

## Counts before (lint-folder errors by tag; lint-terms)
| Folder | Errors | By tag |
|---|---|---|
| netbox-recovery | 119 (115 after D9) | ISSUE 89, PRODCONFIG 24, LAYOUT 4 (removed), TERM 2 |
| service-task-to-resolution | 4 | ISSUE 2, PRODCONFIG 1, TERM 1 |
| booking-fee-to-address | 54 | ISSUE 50, TERM 4 |
| address-to-install | 127 | ISSUE 124, TERM 3 |
| recharge-to-isp-renewal | 172 | ISSUE 140, TERM 32 |
| lint-terms | 29 TERMSPLIT | (30 before the link/distinction fix) |

## State
| Folder(s) | State | Commit |
|---|---|---|
| netbox-recovery | done, lint 0 | 472bb3f |
| service-task-to-resolution | done, lint 0 | 258659a |
| booking-fee-to-address + address-to-install | done, lint 0 | a3b51e6 |
| recharge-to-isp-renewal | done, lint 0 | 0986563 |

## Log
- 2026-10-14: netbox's old evidence files deleted (D9, 8c2f81e). lint-terms accepts a link or a stated distinction;
  WRITING-RULES "Which file wins" says when the home folder's name wins. Four authors launched.

## Next action
Wait for four authors; check and commit each; lint-terms to 0; merge conflicts into owner questions; provenance lines.
- 2026-10-14: all four authors done; lint 0 on all five folders; lint-terms 0; provenance sweep sections with Terminology: v0.7; two owner questions (RC1, BP1).
- 2026-10-14: RC1 (Advance-month ISP renewal, checked in Compensation OS and Recharge Validator code) and BP1 applied; lint 0 everywhere; PR #75 merged.
