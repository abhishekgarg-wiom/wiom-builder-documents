# Problem-definition output and approval

These questions define the minimum decision-useful information. They are not a fixed interview. The brief follows the [brief format](BRIEF_TEMPLATE.md), which maps each question to a section. Q1–Q9 keep their identifiers. Q10 and Q11 were added when the agent became responsible for proving the problem.

| Question | Evidence the brief should establish |
|---|---|
| Who is struggling to do what? | Person, situation, job to be done; grounded emotional/social needs when consequential |
| What is happening? | Expected versus observed experience/behaviour, examples, scale and baseline where known |
| Why does it matter? | Governing business objective, not merely a local metric or proposed feature |
| Why this problem? | Importance relative to other observed gaps within scope, cost of inaction and what challenged the initial framing |
| What explains it? | Supported causes, rival explanations, evidence against them and remaining uncertainty |
| What outcome is sought? | Desired change in experience/system performance, distinguished from objective and deliverable |
| How will success be judged? | Outcome/lagging metric, candidate leading indicators with causal rationale, baseline, target status, window and data source/measurement route |
| What must remain true? | Scope, applicable sourced boundaries and protection of neighbouring outcomes |
| What is unresolved? | Consequential unknowns, proposed investigation, whether each blocks proceeding and why |
| Q10 — Is it a problem? | Proof that the statement describes an observed difficulty and its consequence, independent of the proposed solution. The framing tests are applied, including the negated-solution check and any solution-shaped scope or outcome |
| Q11 — Is it worth solving? | Proof of size and impact: what works today, losses with denominators and confidence, reach/frequency/severity, impact on the governing outcome, and trade-offs for those already served. Then the recommendation (prioritise / investigate first / defer / not a problem as stated), leaving priority to a human |

Q4 asks why *this* problem rather than other gaps, which is a comparison. Q11 asks whether the focus itself is big and severe enough to act on, and what acting could cost those already served.

Unknowns may be recorded explicitly; do not fabricate completeness. Targets proposed by the agent are labelled proposals until agreed. Improving a leading indicator alone does not establish objective-level success. Explain when no reliable leading indicator is yet supported. Numeric boundaries need authority; qualitative boundaries can still be binding.

A short system-leverage assessment may identify mechanisms and candidate points, supporting evidence and uncertainty, or explain why not useful. Never turn a Meadows number into a grade. Problem importance, framing quality and potential intervention leverage are distinct.

## Completion check before handoff

First assess the reasoning.

- Does the Proof establish that the problem is independent of a preferred solution, including a negated solution and a solution-shaped scope or outcome?
- Does it connect the problem to the governing outcome and show it is worth solving?
- Does it justify the chosen focus against material alternatives?
- Has it preserved valid prior work and adapted to the actual starting point?
- Where decomposition helps, are subproblems observable gaps with affected people or processes, consequences and evidence, kept distinct from causes and interventions? Where it does not help, do not require artificial subdivisions.

Sizing is required, scaled to the decision. Qualitative sizing is acceptable when numbers are unavailable, provided it is labelled and names the check that would quantify it. No universal funnel or problem count applies. Assess qualitative evidence on its merits; a sample shows that something happens, not how common it is.

Check that priority follows the relevant value, severity, feasibility, dependencies and confidence, not just the largest number. Explain overlaps and population differences before comparing losses. Material scope changes remain proposals until accepted. Inspect calculations and contradictions across the summary, evidence, scope and readiness; observational differences cannot establish causal headroom. These tests extend the existing review questions, not a separate approval process.

Check the actual brief against every question above before presenting a completed draft or revised handoff. In the private review record, point each requirement to the passage that answers it, or to an explicit unresolved dependency. Judge meaning, not headings or field count. Repair omissions before delivery; do not hand the user fragments from several revisions to assemble.

For success measures, a reader must be able to reconstruct:

- The outcome that counts as success and its operational definition: unit, population, numerator/denominator or equivalent computation, material inclusions/exclusions and treatment of failures.
- The baseline and its source/date/cohort, distinguishing historical context from a current comparable baseline; the observation/maturity window and comparison basis.
- The target's status (agreed, proposed or unset), what decision/evidence would support a success claim, and relevant guardrails. Do not invent a target, universal threshold or experimental result.
- The real data source if known, or a concrete proposed measurement route if it is not; name the missing event/definition/access and the role or known owner needed to resolve it. A proposed role is not an accepted assignment, and an unverified table/API is not an existing source.
- Why each candidate leading indicator could predict the outcome, what its measurement actually captures, and the limits of that relationship. Activity, contact, useful interaction and final outcome must not silently become interchangeable.

For each consequential unknown, state what is missing, how it can be resolved, who can resolve it (role acceptable when identity is unknown), and which decision it blocks. Unknown numeric values do not by themselves prevent a useful draft or exploration. For example, an unset target can remain explicit while the measure and route are defined; it prevents claiming target achievement, not writing the brief.

Deliver one self-contained revision in the [brief format](BRIEF_TEMPLATE.md), including its readiness and challenge record: what is supported now, what remains conditional, and submission/approval status. Before delivery, check that every number cites the evidence ledger and that the decision page agrees with the body. This is an author check within the existing workflow, not a new human approval gate. A reviewer tests the same questions against the artifact, not the author's assurance that a check passed. Structural tooling can detect missing fields; it cannot certify causal reasoning or measurement usefulness.

## Review decision

The reviewer checks:

- Does the Proof show that this is a problem and that it is worth solving?
- Is the recommendation supported?
- Can a designer act on the brief?
- Are uncertainty, measures and boundaries honest and usable?

The agent's recommendation is a field in the brief. It is not a review decision. Evaluate the reasoning, not field count or wording conformity. No compulsory solution or proven root cause is required when the uncertainty can responsibly be explored during conceptual design.

Use DRAFT → SUBMITTED → APPROVED or NEEDS REVISION; NOT PROCEEDING is also valid. Submission is an explicit user action. One of Dhruv, Manas or Satya approves the exact submitted revision. Record case/title, revision identifier or immutable snapshot link, submitter/date, reviewer/date, decision, rationale and material open conditions. Do not include a prefilled approval.

Review can be a manual comment referencing the snapshot in the agreed private location. No automated queue is claimed. If the reviewer or sharing route is unavailable, mark review pending. Permission to prepare does not imply permission to send.

Approved material remains preserved. A material change to the problem, objective, success criteria or boundaries creates a new revision requiring approval before design relies on it. Minor editorial changes retain traceability. Approval accepts exploration; it does not certify later implementation or release.

## Improve the agent

Record first-review quality, revisions, elapsed time, user/reviewer/support effort, abandoned attempts and whether conceptual design returns the brief for missing information. Compare similar cases against the same standard; adoption alone is not success. Separate one-time setup from recurring effort.

Use the existing [gap diagnosis convention](../evaluations/VERIFICATION.md#diagnose-and-repair-material-gaps): expected → observed → evidence → cause → repair → recheck. Diagnose objective, boundary, context, tool/method or application failures before adding instructions. Reviewer disagreement is evidence to investigate, not automatic proof that a prompt needs changing.
