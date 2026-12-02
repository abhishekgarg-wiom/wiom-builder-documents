# Customer OS Review agent

Customer OS Review checks an idea against the Wiom Customer OS: `customers-os` (`os-specs/`, `proposals/register.md`, `proposals/entity-model-rulings.md`) and the customer principles file. It protects what entities and states mean, who owns each truth, the Constitution, invariants and rules, and every governed number. It leaves how the work gets done free.

Version 3.4 (contract 3.4). It runs in the PRD workflow whenever the run state's `Side:` is `customer`, `both` or `not decided`, at stages options, concept, change, prd and prd-changes (`shared/standards/os-routing.md`). A person can also ask it directly (check script `--direct`).

| File | What it is |
| --- | --- |
| `AGENTS.md` | What every run needs, on the locked template |
| `CHANGELOG.md` | Changes, owner Dhruv |
| `skills/prd-os-review-core/` | The method, verdicts, severity and stage checks. Identical copy in `csp-os-review/`; change both together |
| `skills/prd-customer-os-sources/customer-sources.md` | Where the Customer OS lives, who owns what, which sections serve which check, precedence, unsettled text, parameters |

When `customers-os` renames or adds an `os-specs/` file, update the reading block in `AGENTS.md` and `customer-sources.md` in the same change.
