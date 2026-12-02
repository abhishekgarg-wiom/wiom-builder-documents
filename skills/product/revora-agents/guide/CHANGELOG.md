# Guide change log

Owner: Dhruv

| Date | Version | Section | Change | Why (evidence) | Knock-on checked | Test |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-30 | 3.0 | all | Rebuilt for contract 3.0 | SPEC-3.0, round 2 evals | n/a | pending C1-C5 |
| 2026-11-30 | 3.0 | all | Review round 1 fixes: `--prev` usage, PRD pass and post-pass version, owner budget cited not invented, rung then core decisions, other-side options re-pass, simpler-option keep, Stage and Next on gate stages, step-ID lists moved into skills | build-notes/REVIEW-guide.md, REVIEW-handoffs.md | build-notes/CONTRACT-CHANGES-R1.md; contract, standards, formats searched | pending C1-C5 |
| 2026-11-30 | 3.0 | all | Review round 2 fixes: Review answers Status cited from contract, PRD Status set on every version, post-to-linear Next unless caller sets one, full run state when blocked, `gate-sign-off-N`, OS change to concept goes back to Gate 1, AGENTS.md cut to 132 lines | build-notes/REREVIEW-guide-concept.md, REREVIEW-handoffs.md | build-notes/CONTRACT-CHANGES-R2.md; check_agents.py OK; fixtures checked | pending C1-C5 |
| 2026-12-01 | 3.0 | reading, tools | Paths shortened for Revora set-up: context files by file name (tier folder kept for 02 and 04), repos by name, shared files as shared/...; check script run as shared/check_output.py. Guide gets its own copy of the four repo index files in skills/read-code/. | Dhruv, 1 Dec: each agent folder must stand alone with no local paths | check_agents.py OK; 70 script tests pass | not re-run |
| 2026-12-01 | 3.0 | post-to-linear, gate-intake; shared contract, os-owners | Guide asks the owner in chat for the Linear team (set-up question, not counted); status PRD from issue creation through review, Todo on Gate 2 approved or small-path signed off; OS owners named | Dhruv, 1 Dec | check_agents.py OK; script tests pass | not re-run |
| 2026-12-01 | 3.0 | what-you-can-reach; shared contract | Shared files and context read from repo wiom-builder-documents on main at full repo paths (table above the reading list); never browse the repo or open _archive/ copies; check script run from the repo root | Dhruv, 1 Dec: agents pull shared files and context from the repo, reading only what they need | check_agents.py OK; script tests pass | not re-run |
| 2026-12-01 | 3.1 | read-code, options, specify, resolve-findings, gate-intake; shared prd-standard 1.3, formats prd/code-facts/change-request, scope-and-size, owner-decisions, contract | Phase 1: one home for each rule (cite IDs, fix in the home); bugs only if they cause the problem or the change runs through them, today's path traced, untouched behaviour kept; essential AC only (five tests), no growth reason; a part waiting on an OS change after Gate 1 leaves the slice | Dhruv, 1 Dec; review doc YbQ3LsJy5pMq7RvPCSuLMi; C3, C5 | check_agents.py OK; 70 script tests pass | idea c replay from Gate 1 |
| 2026-12-01 | 3.1 | gate-intake, specify, resolve-findings; shared prd-standard | Phase 1 test fixes: OS owner option B keeps the part and Gate 2 goes with the amendment as a blocking dependency (only unanswered OS questions leave the slice); one home extends to diagram nodes and the brief; sixth essential-AC test (common user action branch); no new rule in v1 for a carried Medium | evals/runs-4/c-p1/P1-RESULT.md | check_agents.py OK; 70 script tests pass | not re-run |

## Skills: 2.1 to 3.0

Twelve skills cut to eight. Merged folders were deleted.

| 2.1 skill | 3.0 skill | Note |
| --- | --- | --- |
| `understand` | `understand` | Question cap 3 to 5 per round, owner list only, `Owner questions asked:` counter; Side moved to `options` (`os-impact`). |
| `read-code` | `read-code` | Unchanged role (sub-agent code reading). Adds checking reviewer claims, existing records, dead or overridden config. |
| `options-ladder` | `options` | Writes the new `options-vN.md`, ends `Next: review:options`, drops options the OS agents say break a rule. |
| `risk` | `options` and `concept` | Per-option risk in `options`; the risk table, check metrics, side effects and tradeoffs in `concept`. |
| `triage` | `concept` | Triage and `small-bar` run where the path is used. |
| `concept` | `concept` | Adds `core-decisions` (asked once at v1), `## OS impact`, `## Options dropped by OS`. |
| `change-request` | `concept` | Same skill writes the concept or the change request; AC and edge rules now cite `standards/prd-standard.md`. |
| `specify` | `specify` | Adds `existing-records`, `size-line`; `standard-walk` walks V01-V18 plus four extra checks; scope brake. |
| `design-brief` | `specify` | Written in the same run, same N. |
| `resolve-findings` | `resolve-findings` | Now also holds the after-review decision table (was in AGENTS.md); fixes every `guide` finding; PRD rounds; Validator verdicts `full-path` and `simpler-option`; stop rule; `## Carry into solutioning`. |
| `gate-intake` | `gate-intake` | Contract references by section id; gate file name `gate-<1\|2\|sign-off>-N.md`. |
| `post-to-linear` | `post-to-linear` | Gate 2 post contents per `contract#linear`; owner-questions comment carries the default list. |
| 2026-11-30 | 3.1 | resolve-findings; contract; owner-decisions | No default or cut reverses an owner answer (ask, outside the 10-question cap); Medium/Low fixed only as no-behaviour cheap fixes, else carried; check each added rule for overlap, owner answers and old versions | evals/c2/C2-RESULT.md: defaults reversed OI57, OI63, OI66; engineering 0C/4H to 3C/7H | contract#findings, prd-standard V04 | C2 re-run pending |
| 2026-11-30 | 3.2 | resolve-findings steps 5-6, ask-the-owner; contract open items; owner-decisions | Owner answers stored word for word; every row citing an answer must match it; no new rule for a Medium; overlap check against all rules | evals/c2r2/C2R2-RESULT.md: D41 kept old start date; R6 added for a Medium clashed with R18 | prd-standard V04 | C2 re-run pending |
| 2026-12-01 | 3.3 | resolve-findings ask step and step 6; owner-decisions | Answers checked against each other before options and after write-in; joint question on collision; code-impossible answer is an owner question, never default or gate; no 'as you chose' on a changed answer; citation loophole closed | evals/c2r3/C2R3-RESULT.md | prd-standard V04 | C2 re-run pending |
