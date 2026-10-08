# Skill improvements found during the run

For `skills/product/workflow-context/`. Blocking bugs are fixed at once and marked so; the rest are applied in phase 6.

| # | File | Improvement | Why / evidence | Status |
|---|---|---|---|---|
| S1 | SKILL.md (step 2.4) | The CSP app's production build runs from `master`; `development` is ahead. Make the branch a per-run choice the owner makes, and record it in provenance. | Repo scout found `release-build.yml` triggers on `master`; owner chose `development` for this run | open |
| S2 | SKILL.md (step 1), TEMPLATE.md | A folder can span several inventory slugs (these three each cover 4–10). Say so; the folder's core lists the slugs it covers, and its slug can be a journey name rather than an inventory slug. | Owner named journey-level folders | open |
| S3 | SKILL.md (step 2.6) | The issue prefix rule ("the slug's first word") gives SERVICE, BOOKING, RECHARGE here; fine, but say the prefix must be unique across folders. | Run setup | open |
| S4 | SKILL.md (step 3) | Many local clones lag GitHub (10 of 19 here). Scouting should compare local and remote heads (`git ls-remote`) and decide on `--fetch` with the owner up front. | Repo scout | open |
| S5 | SKILL.md | Parallel runs: several folders at once need one shared snapshot, one run folder with a ledger, and evidence kept in the repo (not session scratch). Describe the parallel pattern and the resume protocol. | This run's design | open |
| S6 | prompts/author.md | An author delegated reading to its own helper agents and wrote some facts "from their reports". Say helpers may find code, but the author must open the cited code itself before writing a claim, and mark anything unverified in its reply. | service author reply, phase 2 | open |
| S7 | USING-WORKFLOW-CONTEXT.md, prompts/solver.md | Test solvers still read every step file instead of following the router (service round 1 read all 7). Either the router rows are too broad or the guide should say "read only the router's steps first; open another only for a named gap". | service r1 solver | open |
| S8 | SKILL.md (scout), prompts/author.md | A/B experiment arms and remote config can change which path new customers take (booking groups: only I3, J3, J4, J5 are live). Scouting must check experiment and remote-config assignment, and the folder's main path must follow what new cases do today, with legacy paths as marked branches. | booking checker lead 4 | open |
| S9 | prompts/checker.md, prompts/author.md | Checkers and authors verify server behaviour well but miss what an app's dialogs, buttons and messages promise (recharge r1 critical: a non-dismissable dialog whose only button claims; service r2 critical: 'escalated to the Wiom ops team' when nothing escalates). Both prompts should require reading the apps' label files and checking every promise against the server; also each screen's polling stop. Originally: what an app's dialogs and buttons actually do (recharge r1 critical: a non-dismissable dialog whose only button claims). Add: for each action row, open the app screen code and check every button's handler and which success screens still exist. | recharge r1 grade | open |

