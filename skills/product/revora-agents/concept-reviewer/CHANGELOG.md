# Change log: Concept Reviewer

Owner: Dhruv

| Date | Version | Section | Change | Why (evidence) | Knock-on checked | Test |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-30 | 3.0 | all | Rebuilt for contract 3.0 | SPEC-3.0, round 2 evals | n/a | pending C1-C5 |
| 2026-11-30 | 3.0 | all | Review round 1 fixes: sub-agents get dimension-rules.md not AGENTS.md; carry, re-run cap, tool-down, strategy Who answers, completeness scope | REVIEW-concept-reviewer.md B1, M1-M13; CONTRACT-CHANGES-R1 | contract, severity, evidence, strategy-check, formats review and dimension searched for each rule | pending C1-C5 |
| 2026-12-01 | 3.0 | reading, tools | Paths shortened for Revora set-up: context files by file name (tier folder kept for 02 and 04), repos by name, shared files as shared/...; check script run as shared/check_output.py. | Dhruv, 1 Dec: each agent folder must stand alone with no local paths | check_agents.py OK; 70 script tests pass | not re-run |
| 2026-12-01 | 3.0 | shared contract, os-owners | Shared files only: OS owners named (Dhruv Mathur CSP OS, Manas Jaiswal Customer OS); Linear team and status rules for the Guide. No change to this agent's steps. | Dhruv, 1 Dec | check_agents.py OK; script tests pass | not re-run |
| 2026-12-01 | 3.0 | what-you-can-reach; shared contract | Shared files and context read from repo wiom-builder-documents on main at full repo paths (table above the reading list); never browse the repo or open _archive/ copies; check script run from the repo root | Dhruv, 1 Dec: agents pull shared files and context from the repo, reading only what they need | check_agents.py OK; script tests pass | not re-run |
| 2026-12-01 | 3.1 | shared prd-standard 1.3, formats, contract | Shared files only (phase 1): one home for each rule, essential AC, bugs only if they affect the change, parts waiting on an OS change leave the slice after Gate 1. No change to this agent's steps. | Dhruv, 1 Dec | check_agents.py OK | not re-run |
| 2026-12-01 | 3.1 | shared prd-standard, contract | Shared files only: OS owner option B keeps the part in the slice with the amendment as a Gate 2 dependency; sixth essential-AC test; one home covers diagrams and the brief | evals/runs-4/c-p1/P1-RESULT.md | check_agents.py OK | not re-run |
