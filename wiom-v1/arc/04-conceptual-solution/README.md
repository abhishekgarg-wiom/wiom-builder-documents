# Choose a conceptual solution

**Question:** Why should this mechanism solve the problem within the boundaries?

Skills combined: **Product + design + engineering feasibility**. One Mission Agent keeps responsibility.

This contract defines the question and minimum information needed when a decision depends on it. Existing evidence can be referenced. No separate artifact or fixed sequence is required; methods are optional.

## Useful starting evidence
Accepted problem, objective, boundaries, source evidence and relevant code access.

## Relevant context
Use [shared Wiom context](../../foundation/README.md) and [relevant system knowledge](../../systems/README.md). Persona and OS, actual workflow/IA, primitives, attention/escalation doctrine, architecture, settled tradeoffs and relevant systems leverage. Read [boundary checks](../../boundaries/README.md).

## Optional methods
- Trace existing mechanisms and ownership in code. Consider removing work, reuse, configuration, process changes or new capability; compare meaningful alternatives without an arbitrary quota.
- Explain the causal mechanism and why it should improve the objective. Describe actor roles, state owners, flow, dependencies and adjacent effects without requiring a separate design phase.
- Use persona to choose the mechanism. A task filter, delegation rule or attention policy is a conceptual decision; copy/layout normally implements that decision. Test comprehension early if it threatens the concept.
- Classify backend configuration/schema/renderer implications. Reject boundary-violating options, redesign and record chosen/rejected options with rationale. Request only decisions beyond authority.

## Minimum information for dependent decisions
Solution evidence: chosen mechanism, alternatives, tradeoffs, system flow, truth owners, persona fit, dependencies and uncertainty; retain significant decision rationale.

## Boundaries and credibility
Concept review examines objective fit, duplicate mechanisms, architecture and affected flows. Independent review is required for a verified concept endpoint; self-review is labelled honestly.

## Possible next questions
Implementation, or back to diagnosis when no mechanism addresses the supported cause within boundaries.

[Back to arc](../README.md) · [Capabilities](../../methods/README.md)

## Decision authority
All versions: agent chooses mechanisms inside objective/boundaries. Domain amendments require their actual owner. Only V1 is enabled for the current pilot. See the [authority matrix](../AUTHORITY.md).

## Applicable boundaries
Use the [boundary index](../../boundaries/INDEX.md) to identify rules for the actual change. Their scope and source authority govern; no stage can waive them.
