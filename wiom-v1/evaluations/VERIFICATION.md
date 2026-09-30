# Evidence before completion

Binding requirements here protect evidence credibility and independence. The earlier [verification method](../../v1/VERIFICATION.md) and [verifier contract](../../v1/agents/verifier.md) are supporting references; their record formats and procedural order are optional in this home. A source hash or structural check is not semantic review.

| Endpoint | Required evidence |
|---|---|
| Concept | Supported mechanism, meaningful alternatives, objective/persona/OS fit, boundary and impact checks, independent review of concept |
| Design | Concept plus buildable states, UI/copy, contracts, inspection/prototype evidence or reasoned N/A, independent review |
| Implementation | Actual changes at per-repo revisions, appropriate tests, running/contract evidence, adjacent-flow impact and independent review of changed snapshot |
| Release | Authorised deployment, exposure/rollback evidence, agreed outcome evaluation and next decision; before evaluation report measurement pending |

Use clear verdicts such as PASS / REWORK / BLOCKED and findings with requirement, evidence, consequence and disposition. No independent reviewer available means independent review pending, even if self-checks pass. A new material change reopens affected checks.

A concept review does not certify later code. Intermediate separate reviews are optional unless required by a real risk/authority constraint; review the actual requested endpoint. Meaningful alternative reasoning can be brief for an obvious bounded fix. No artificial comparison quota.

## Regression scope

Map changed truth owners, APIs/events, existing entry points and shared resources. Exercise applicable unchanged neighbours plus the changed path: permissions, retries/idempotency, offline/stale state, old clients, exception paths and simultaneous attention. Choose tests from the risks. Do not claim every system is regression-free.

## Toolkit checks versus pilot proof

`python3 wiom-v1/run.py check` checks links, declared source fingerprints and required files. `status` reports source drift and the recorded stage. Neither approves a concept, determines release readiness, connects tools or runs the mission.

The existing [scenario suite](../../v1/evaluations/SCENARIOS.md) and [actual results](../../v1/evaluations/RESULTS.md) are reusable evidence sources. Existing results do not certify this new workflow. Run a real pilot with independent review before claiming end-to-end effectiveness.

## Diagnose and repair material gaps

Use the existing mission or review record; no new form, artifact or stage is required. For a material gap preserve this information in the clearest format:

**Expected → Observed → Evidence → Cause → Repair → Recheck.**

Identify the expectation by accepted objective, applicable requirement or endpoint claim. Cite the observed behaviour and evidence at the relevant revision/environment. A cause is a hypothesis until supported; record uncertainty, and primary/contributing causes when several apply. Do not infer causality merely from which file was missing.

| Candidate cause | Diagnostic question | Repair if supported |
|---|---|---|
| Objective | Was the intended result unclear, mis-specified, or replaced by a proxy? | Clarify with the objective owner where intent changes; revisit affected decisions without retroactively redefining success |
| Boundary conditions | Was an applicable rule missing, ambiguous, conflicting or violated? | Resolve rule authority where needed, or repair compliance with an already clear rule; do not weaken it to pass the review |
| Context | Was relevant knowledge/evidence missing, stale, inaccessible, not retrieved or misunderstood? | Repair the source, access, retrieval or interpretation that actually failed |
| Optional tools/methods | Was a needed capability unavailable, unsuitable, misused or insufficiently tested? | Connect or improve the relevant capability/method and verify the result; do not make every tool mandatory |
| Failure to apply available guidance | Were objective, rules, context and adequate tools available and understood, but the agent failed to use them? | Repair reasoning/execution and add a targeted evaluation, rather than duplicate the instructions |
| Hypothesis disproved / not yet determined | Did a reasonable, correctly implemented mechanism fail to produce the expected outcome, or is evidence insufficient to explain the gap? | Revisit the causal hypothesis or collect missing evidence; preserve the original objective and uncertainty |

The reviewer identifies the gap and supporting evidence, and may propose a cause. The Mission Agent investigates causation, repairs within authority and keeps ownership; the independent reviewer checks affected repairs at the new snapshot. Do not ask the human to classify every finding. Human input is needed only for unavailable access/intent or decisions outside delegated authority.

Separate two repairs:

- **Mission repair:** fix this solution/implementation, or identify the specific dependency preventing repair. Record actual checks, evidence, residual limits and independent-review status. A proposed fix is not a passed recheck.
- **Shared repair, if justified:** identify the reusable defect and update the relevant source, capability or evaluation under its amendment rules. Record scope, evidence and owner/authority. “No shared change needed” is valid. Objective changes and approved-boundary amendments still need the appropriate authority; urgent authorised mission repair need not wait for unrelated library cleanup.

Example: a duplicate call notification interrupts higher-priority service work. Evidence may show the existing call surface was never retrieved (context), or that the known attention rule was ignored (application failure and boundary violation). Inspect which happened. Repair the notification behaviour and test simultaneous tasks; improve retrieval or add a focused evaluation only if the diagnosis supports it. Do not automatically add another notification rule.
