# Test results

Inputs: `inputs.md` (15). Expected: `expected.md`. Each run was done by a fresh agent that saw only `AGENTS.md`, `skills/` and `inputs.md`.

Success measure: main repo right on at least 13 of 15, and no needed repo missed.

| Run | Files | Main repo right | Needed repos missed | Other repos named (total) | Shape check |
| --- | --- | --- | --- | --- | --- |
| 1 | `run-1/` | 15 of 15 | 0 | 81 | all OK |
| 2 (after fixes) | `run-2/` | 15 of 15 | 0 | 57 | all OK |

Fixes between runs: tighter rules on words with two meanings, old and new pairs, two owners, problems that span a journey, which repos to add, and warnings; the check script now also checks warnings.

Fixes after run 2 (not re-run): spec note moved out of Why in `gaps.md`; never-name list read from `gaps.md`; new role `related`; the word index "Also look at" column counts as a source.

Limits of this test: the expected answers come from the same source as the index, so it checks the agent follows the index, not that the index matches the code today. No Linear ticket input was tested.
