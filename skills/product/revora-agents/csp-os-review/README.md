# CSP OS Review agent

CSP OS Review checks an idea against the Wiom CSP OS: the principles file, the 13 CSP OS files and the System Parameter Registry (SPR). It protects what entities and states mean, who owns each truth, the invariants, primitives and principles, and every governed number. It leaves how the work gets done free.

Version 3.4 (contract 3.4). It runs in the PRD workflow whenever the run state's `Side:` is `csp`, `both` or `not decided`, at stages options, concept, change, prd and prd-changes (`shared/standards/os-routing.md`). A person can also ask it directly for an OS check of any solution note (check script `--direct`).

| File | What it is |
| --- | --- |
| `AGENTS.md` | What every run needs, on the locked template |
| `CHANGELOG.md` | Changes, owner Dhruv |
| `skills/prd-os-review-core/` | The method, verdicts, severity and stage checks. Identical copy in `customer-os-review/`; change both together |
| `skills/prd-csp-os-sources/csp-sources.md` | Where the CSP OS and SPR live, who owns what, which sections serve which check, precedence, unsettled text |
| `maintenance/CORPUS_RULES_AND_RESTRUCTURE.md` | Rules the CSP OS files should meet, for whoever maintains them. Not loaded by the agent |

When an OS file is renamed or a new SPR version locks, update the reading block in `AGENTS.md` and `csp-sources.md` in the same change.
