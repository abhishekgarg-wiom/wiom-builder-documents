# Change log: shared files

Owner: Dhruv. The one home for changes to `shared/` (contract, standards, formats, os-owners, check script). Each agent's own CHANGELOG records only changes to that agent's files, and names the shared files a change also touched.

| Date | Version | File | Change | Why (evidence) |
| --- | --- | --- | --- | --- |
| 2026-11-30 | contract 3.0 | all | Rebuilt for the five-agent workflow | SPEC-3.0 |
| 2026-12-01 | contract 3.0 | contract, os-owners | OS owners named; Linear team asked in chat; status PRD then Todo | Dhruv, 1 Dec |
| 2026-12-01 | contract 3.0 | contract | Files read from repo wiom-builder-documents on main at full paths | Dhruv, 1 Dec |
| 2026-12-01 | prd-standard 1.3 | prd-standard, scope-and-size, formats | Phase 1: one home for each rule, bugs only on the change's path, essential AC only, pending OS changes | Dhruv, 1 Dec; phase 1 test |
| 2026-12-02 | prd-standard 1.4 | prd-standard, formats, check_output | Phase 2: closure and pickup in essential AC test 6, one meaning per state, last cheap fixes in the gate run, `--run` flag, Tests field | phase 1 re-test |
| 2026-12-02 | contract 3.4 | contract, severity 1.3, prd-standard 1.5, small-change-bar 1.2, owner-decisions, scope-and-size, strategy-check, os-owners, change-request format, check_output, check_agents | Hygiene: OS owner answers all OS questions; small-path sign-off rule (in-range parameter stays small with the OS owner's sign-off, its open item starts `os-parameter:`); Gate 2 approver is the problem owner only; check retries capped at 2; exempt owner questions counted but never trigger the past-10 rule; 5 a round in the contract; unanswered rung keeps the run waiting; resume after an OS change; one core-path definition; TB10 for every Critical or High; V-check anchors; lint compares the OS pair and the path paragraph and runs in CI | phase2/REVIEW-FINDINGS.md; Dhruv, 2 Dec |
| 2026-12-02 | contract 3.4 | every skill folder and `name:`, every skill reference, SETUP, check_agents | Skills renamed with the `prd-` prefix (e.g. `read-code` to `prd-read-code`, `os-review-core` to `prd-os-review-core`) so they stay apart from other skills. Next values, step IDs, document types, dimension IDs and file names keep their plain words. Repo Finder skill renamed `find-repos` to `repofinder-find-repos`. | Dhruv, 2 Dec |
