# Conceptual-solution review standard

Judge usefulness for implementation and contribution to the governing objective, not document length, option count or a leverage score. Starting input is the approved problem brief. Required decision-useful content may use any clear format.

| ID | Reviewer question | Evidence required |
|---|---|---|
| Q1 | Does it solve the approved problem? | Trace problem, actor/JTBD, objective, desired outcome and success criteria to proposed mechanism; explicit amendments if needed |
| Q2 | Is the current system understood? | Relevant OS ownership/rules, workflow core/router sections, existing IA and source dates; distinguish implemented behaviour from policy/live behaviour |
| Q3 | Why should the mechanism work? | Causal rationale, meaningful alternatives including reuse/removal/upstream change where relevant, selection tradeoffs and cost of inaction |
| Q4 | What changes and who owns it? | Current/proposed actor actions, information, states, money and decisions; backend truth versus rendered surface; conceptual interfaces/dependencies |
| Q5 | Does it fit people and boundaries? | Persona-based behaviour, applicable OS/company/architecture/attention/escalation/brand rules; no unsupported rule amendment or duplicated competing action |
| Q6 | What else moves? | Shared records, neighbours, queues/resources and hand-offs; impact evidence and explicitly unchecked effects where interdependence knowledge is missing |
| Q7 | Is the benefit worth the cost? | Expected objective contribution, adoption/effectiveness assumptions, rough build/operating costs and work shifted to customers/CSPs/support; uncertainty not invented ROI |
| Q8 | What happens outside the happy path? | Failure, partial completion, retry/stale state, abuse and recovery responsibilities where relevant; implementation edge/regression tests still required |
| Q9 | How will we judge success? | Approved outcome/leading/guardrail measures, baseline/target status, observation window, instrumentation/data route and invalidating signals |
| Q10 | Can implementation proceed responsibly? | Explicit assumptions, decisive unknowns, dependencies and implementation confirmations; what is ready versus blocked, no false build/release readiness |

## Review record and handoff

User reviews/submits the exact concept revision. A qualified independent reviewer checks it against the brief, source evidence and the standard; the Builder approver group follows the problem-definition rollout pattern (Dhruv, Manas or Satyam), with appropriate domain expertise obtained when needed. Review approval does not grant OS amendment or release authority. Record revision, reviewer, date, evidence-backed APPROVED / NEEDS REVISION / BLOCKED decision and conditions. Self-review alone never establishes approval. A material change reopens affected checks; retain previous snapshots.

An implementer should be able to explain the mechanism, boundaries, owning systems and evaluation criteria from this concept and its linked brief/evidence. New implementation questions are allowed; reconstructing fundamental intent or silently choosing a different mechanism indicates an inadequate handoff. Concept review is not a substitute for code, UI/copy, edge-case or regression verification during execution.

## Improve without another process

Use the existing [gap diagnosis](../evaluations/VERIFICATION.md#diagnose-and-repair-material-gaps): expected → observed → evidence → cause → repair → recheck. Distinguish wrong intent, missing/inaccessible/stale context, boundary violations, reasoning/tool failures and disproved hypotheses before changing shared instructions. Record first-review quality, revisions, elapsed time, human/reviewer/support effort, abandoned attempts and downstream returns, as for problem definition.
