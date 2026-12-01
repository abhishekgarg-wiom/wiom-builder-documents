# Change log: Concept Reviewer

Owner: Dhruv

| Date | Version | Section | Change | Why (evidence) | Knock-on checked | Test |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-30 | 3.0 | all | Rebuilt for contract 3.0 | SPEC-3.0, round 2 evals | n/a | pending C1-C5 |
| 2026-11-30 | 3.0 | all | Review round 1 fixes: sub-agents get dimension-rules.md not AGENTS.md; carry, re-run cap, tool-down, strategy Who answers, completeness scope | REVIEW-concept-reviewer.md B1, M1-M13; CONTRACT-CHANGES-R1 | contract, severity, evidence, strategy-check, formats review and dimension searched for each rule | pending C1-C5 |
| 2026-12-01 | 3.0 | reading, tools | Paths shortened for Revora set-up: context files by file name (tier folder kept for 02 and 04), repos by name, shared files as shared/...; check script run as shared/check_output.py. | Dhruv, 1 Dec: each agent folder must stand alone with no local paths | check_agents.py OK; 70 script tests pass | not re-run |
| 2026-12-01 | 3.0 | shared contract, os-owners | Shared files only: OS owners named (Dhruv Mathur CSP OS, Manas Jaiswal Customer OS); Linear team and status rules for the Guide. No change to this agent's steps. | Dhruv, 1 Dec | check_agents.py OK; script tests pass | not re-run |
