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
