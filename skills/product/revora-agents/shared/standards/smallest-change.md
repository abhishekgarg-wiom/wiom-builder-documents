# Smallest change first, size and risk

Version 1.0 · 30 Nov 2026 · Read by: Guide (prd-options, prd-concept and change request skills), Concept Reviewer (`simpler-option`, `evidence-measure-size`, `risk-check-metrics`), PRD Validator (X0 risk rating).

**Rule:** make the minimal change that drives the most impact first, before making a solution larger in scope.

## The ladder

| Rung | Option |
| --- | --- |
| O0 | Fix a bug that may be causing the problem. Found from code reading and data (error rates, funnel drops, failed jobs). |
| O1 | Use what already exists: a config value, copy, an existing feature, or an ops change. |
| O2 | A small change inside one existing workflow. |
| O3 | A larger solution. |

- The owner's own solution is placed on the ladder as one of the options.
- Each rung gets one row: `| Rung | Option | Expected effect on M1 | Risk | Why or why not |`. A rung with no workable option says so and why ("searched: ..., found none").
- Options that break an OS rule are dropped before the owner sees them, using the OS agents' options pass (`standards/os-routing.md`). Each dropped option is listed with the rule it breaks.
- The concept chooses the lowest rung likely to move the measure most. A higher rung needs a reason, with evidence, for why each lower rung will not work.
- **Scope bound.** The concept names the first slice (the smallest thing that moves the measure), `Out of scope` and `Later`. The PRD cannot add scope past the approved slice; a needed addition goes back to Gate 1 (`contract#loops-and-caps`).

## Size

In the concept and the change request: how many users or CSPs are affected, the expected gain on M1, and the source of each number (a query, or `owner: <what they said>, not checked`). Weak or unsourced sizing is Medium, not a stop. Day-one money (money that moves on launch) is never a default: the Guide asks the owner after sizing (`standards/owner-decisions.md`).

## Risk

Never "effort". `low`, `medium` or `high`, rated from code facts on three things, each with a reason:
- **Scope:** services, screens, states and data touched.
- **Impact area:** money, device custody, entitlement, legal meaning, how many users reached.
- **Undo:** a config flag, a value revert, a contained code path, or hard to undo.
Overall risk is the highest of the three.

## Check metrics

CM rows under `### Check metrics`: what could get worse because of this change, each with a query and a current baseline: `| ID | Metric | Why it could move | Query | Baseline | Alarm level |`. Checked at concept stage by the Concept Reviewer. At PRD stage the Validator checks only that the PRD carries the concept's values unchanged (`prd-standard.md`, V03).

## Side effects and tradeoffs

Who or what else is affected (from the callers in code facts), and what we give up.
