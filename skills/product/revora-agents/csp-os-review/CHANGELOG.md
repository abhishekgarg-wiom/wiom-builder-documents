# Changelog: CSP OS Review

Owner: Dhruv

Previous version: 1.0 (28 Nov 2026), the standalone CSP OS agent. 3.0 moves it to the locked template, fixes its stale workflow references (`contracts.md`, Gate 2 routing, `blocked:` without `Next:`), adds the SPR, splits the method into the shared `os-review-core` skill, and keeps standalone use.

| Date | Version | Section | Change | Why (evidence) | Knock-on checked | Test |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-30 | 3.0 | all | Rebuilt for contract 3.0 | SPEC-3.0, round 2 evals | n/a | pending C1-C5 |
| 2026-11-30 | 3.0 | all | Review round 1 fixes: direct run on both, catch-up rule, concept checks entities, source of truth and domain, numeric rules and hardcoding defined, Who answers on conflicts, tools named, customer reading list cut to sections | REVIEW-os.md, REVIEW-handoffs.md H-11 H-21 H-27 H-28 H-32, CONTRACT-CHANGES-R1.md | contract, severity.md, os-routing.md, owner-decisions.md, small-change-bar.md, formats/os-review.md | pending C1-C5 |
| 2026-11-30 | 3.0 | all | Review round 2: catch-up never at options or direct; carry across a gate; Gate 1 route for concept-changing OS findings; behaviour test scoped; options row first in Who answers; Next line before the check | REREVIEW-validator-os.md N5-N7 N14 N16 N17, REREVIEW-handoffs.md N-01 N-02 N-10, CONTRACT-CHANGES-R2.md | contract, os-routing.md, severity.md | pending C1-C5 |
| 2026-12-01 | 3.0 | reading, tools | Paths shortened for Revora set-up: context files by file name (tier folder kept for 02 and 04), repos by name, shared files as shared/...; check script run as shared/check_output.py. | Dhruv, 1 Dec: each agent folder must stand alone with no local paths | check_agents.py OK; 70 script tests pass | not re-run |
| 2026-12-01 | 3.0 | shared contract, os-owners | Shared files only: OS owners named (Dhruv Mathur CSP OS, Manas Jaiswal Customer OS); Linear team and status rules for the Guide. No change to this agent's steps. | Dhruv, 1 Dec | check_agents.py OK; script tests pass | not re-run |
| 2026-12-01 | 3.0 | what-you-can-reach; shared contract | Shared files and context read from repo wiom-builder-documents on main at full repo paths (table above the reading list); never browse the repo or open _archive/ copies; check script run from the repo root | Dhruv, 1 Dec: agents pull shared files and context from the repo, reading only what they need | check_agents.py OK; script tests pass | not re-run |
| 2026-12-01 | 3.1 | shared prd-standard 1.3, formats, contract | Shared files only (phase 1): one home for each rule, essential AC, bugs only if they affect the change, parts waiting on an OS change leave the slice after Gate 1. No change to this agent's steps. | Dhruv, 1 Dec | check_agents.py OK | not re-run |
| 2026-12-01 | 3.1 | shared prd-standard, contract | Shared files only: OS owner option B keeps the part in the slice with the amendment as a Gate 2 dependency; sixth essential-AC test; one home covers diagrams and the brief | evals/runs-4/c-p1/P1-RESULT.md | check_agents.py OK | not re-run |
