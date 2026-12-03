# Which OS review runs, and when

Version 1.0 · 30 Nov 2026 · Read by: Guide (`prd-understand`, `prd-options`, `prd-concept`), CSP OS Review, Customer OS Review. Revora reads the run state's `Side:` line.

## Impact test

The Guide answers it from code facts and records it in the concept or change request, under `## OS impact`, one row per side with the code fact that shows it. The result goes in the run state as `Side:`.

| Side | In scope if the idea changes any of these |
| --- | --- |
| `customer` | what a customer sees, pays, is owed or refunded; their booking, connection or service state; their entitlement; data about them |
| `csp` | what a CSP does, earns, is paid, sees or is told; devices they hold; their tasks, quality or enforcement |
| `both` | both lists are hit, or the Guide is unsure |

- Either OS agent may find that the other side is affected. It writes a finding with Who answers `guide`: "Customer side affected: <what>" (or CSP). The Guide sets `Side: both` and runs the other agent before the next gate.
- `Side:` never narrows after Gate 1. It can widen at any time. `not decided` counts as `both`.
- **Catch-up when a side is added.** At stage `concept`, `change`, `prd` or `prd-changes` (never at `options` or in a direct run), an OS agent that finds no earlier OS review of its own side for this idea runs the full checks for the document in hand (concept checks plus, on a PRD, the PRD-level checks), whatever the stage it was started at. Its earlier-review inputs are "if any".

## When the OS agents run

| Stage | Next value | What they check |
| --- | --- | --- |
| Options, before the owner picks | `review:options` | Quick pass: each ladder option against the OS rules. Part verdicts has one row per option; a finding only for an option that breaks a rule, naming the rule. |
| Concept, before Gate 1 | `review:concept` | Full review: objectives, principles, primitives, rules, capability, and the entities, source of truth and domain the concept names, so no OS conflict is first seen after Gate 1. |
| PRD v1 | `review:prd` | PRD-level checks (states, entities, source of truth, terms, AC against the OS, domain, architecture and service levels) on every requirement and AC. Principles and rules re-run only on parts that differ from the approved concept. |
| Later PRD versions | `review:prd-final` | Only changed lines and open OS findings. |
| Small change | `review:change` | Once, concept and PRD checks together. |

The Guide never reads the OS rules files itself; OS judgement belongs to the OS agents.
