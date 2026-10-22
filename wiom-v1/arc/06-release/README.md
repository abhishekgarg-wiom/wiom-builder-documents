# Take the change live

**Question:** Can this change reach its intended users within authorised exposure and risk?

Skills combined: **Engineering + business/operations + analytics**. One Mission Agent keeps responsibility.

This contract defines the question and minimum information needed when a decision depends on it. Existing evidence can be referenced. No separate artifact or fixed sequence is required; methods are optional.

## Useful starting evidence
Verified implementation at recorded revision and a reviewable rollout proposal.

## Relevant context
Use [shared Wiom context](../../foundation/README.md) and [relevant system knowledge](../../systems/README.md). Deployment runbooks, real environments/configuration, cross-repo dependencies, business constraints, monitoring and [verification rules](../../evaluations/VERIFICATION.md).

## Optional methods
- Record cohort/exposure, environment, version, dependencies, observability, stop criteria and practical rollback. Confirm supported clients and migrations.
- Identify who can authorise and execute release. General build permission does not grant production/money/rights changes. If missing, present the prepared release package and request the specific mandate.
- Execute only within recorded authority and actual permissions. Record what deployed and inspect the result. Stop or roll back on agreed guardrail breach.
- Arrange measurement with a real scheduled mechanism or named owner and due time; a written promise is not background monitoring.

## Minimum information for dependent decisions
Mission evidence: authorisation, deployed revisions, exposure, stop/rollback and follow-up; Verification evidence: deployment evidence and residual limitations.

## Boundaries and credibility
No claim of deployment without evidence. No claim of success merely because shipping worked. Production actions outside authority stay pending.

## Possible next questions
Measure and learn. Status can be released / measurement pending until outcome evidence matures.

[Back to arc](../README.md) · [Capabilities](../../methods/README.md)

## Decision authority
All versions: prepare release; execute only with separately established rollout/production authority. Version number grants no additional release rights. Only V1 is enabled for the current pilot. See the [authority matrix](../AUTHORITY.md).

## Applicable boundaries
Use the [boundary index](../../boundaries/INDEX.md) to identify rules for the actual change. Their scope and source authority govern; no stage can waive them.
