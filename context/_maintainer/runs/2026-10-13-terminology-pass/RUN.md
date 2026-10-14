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
| netbox-recovery | done, lint 0 | a885cbc5 (Opus) | 6948d33 |
| service-task-to-resolution | done, lint 0 | a9573964 (Opus) | f3113eb |
| booking-fee-to-address | done, lint 0 | a08cf5db (Opus) | 624bce3 |
| address-to-install | done, lint 0 | aad36bf6 (Opus) | 36e1281 |
| recharge-to-isp-renewal | done, lint 0 | aebc1ce9 (Opus) | 7a51421 |

## Next action

Done. Owner merges PR #71.

## Log
- 2026-10-13: five authors launched in parallel from `prompts/common.md`, each with a folder note (main items).
- 2026-10-13: netbox and service done; conflicts recorded in `conflicts.md` (N1–N4, S1–S6).
- 2026-10-13: recharge done; conflicts R1–R5.
- 2026-10-13: booking-fee-to-address done; conflicts B1–B5.
- 2026-10-13: address-to-install done; conflicts A1–A6. All five folders done, lint 0. PR opened.
- 2026-10-14: owner ruled on N1–A6; global files v0.7 (Operational, System incl. three §9 rows and Netbox remote service callers), template example fixed, recharge step 5 renamed; part 2 (`prompts/rulings-2026-10-14.md`) applied by four authors, all five folders lint 0. New questions Q1–Q7.
- 2026-10-14: owner ruled Q1–Q7, including production configuration out of scope (skill TEMPLATE rule (4), lint PRODCONFIG). Part 3 (`prompts/rulings-2026-10-14b.md`) applied by four authors; withdrawn ISS-NBREC-01, ISS-NBREC-127, ISS-SERVICE-11; all five folders lint 0.
- 2026-10-14: Q8 ruled (network and gateway policy is production configuration): netbox core and step 7 unknowns removed, ISS-NBREC-250 confirmed from code, service ISS note reworded; TEMPLATE rule (4) names it. Pass complete.
