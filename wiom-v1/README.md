# Wiom V1 — the agent owns the journey

**Starting from a concern or proposed solution? Use the [problem-definition starter](problem-definition/README.md).** It ends with a user-reviewed brief and named human approval before conceptual design. The existing accepted-problem mission route remains below.

**An accepted problem, a clear objective, applicable boundaries and evidence of the result. The agent chooses how to get there.**

[Readiness progress and team asks](PILOT_READINESS.md) · [Start a mission](START.md) · [Review this proposal](REVIEW.md) · [Operating contract](AGENTS.md)

## The four pillars

| Pillar | What it supplies | Where to find it |
|---|---|---|
| Objective | What must improve, for whom and why | Shared direction in [foundation](foundation/README.md); accepted objective and desired outcome in the [mission](missions/README.md) |
| Boundary conditions | What must remain true, and limits on authority | [Applicable rules](boundaries/INDEX.md), their authoritative sources, and mission-specific limits |
| Context | Understanding of Wiom, people and the actual system | [Foundation](foundation/README.md), [system knowledge](systems/README.md), relevant code, runtime/data evidence and previous decisions |
| Optional tools | Ways to investigate, design, implement and check | [Methods and specialist expertise](methods/README.md), plus tools actually available in the working environment |

The arc connects these pillars; the mission carries their application; evaluations test the claims. Methods include reasoning techniques as well as software tools. Optional tool choice never makes an applicable domain rule optional.

When a result falls short, use the existing [gap diagnosis and repair convention](evaluations/VERIFICATION.md#diagnose-and-repair-material-gaps). Do not assume every failure needs another rule or document.

## The architecture

| Home | Purpose |
|---|---|
| [foundation/](foundation/README.md) | Wiom belief, strategy, settled choices and source authority |
| [systems/](systems/README.md) | Personas, OS, architecture and code/data access |
| [boundaries/](boundaries/INDEX.md) | Applicable rules and how their authority is established |
| [arc/](arc/README.md) | Seven short contracts: question, evidence, boundaries and version-specific authority |
| [methods/](methods/README.md) | Optional product, design, analytics and engineering expertise |
| [missions/](missions/README.md) | One continuing record per problem; optional templates |
| [evaluations/](evaluations/README.md) | Verification, agency checks and actual validation results |

## Arc and ownership

Observe → prioritise → define problem → conceptual solution → implement → release → measure/learn → observe.

The arc stays the backbone. Its contracts make outputs dependable without prescribing seven documents, seven agents or seven approvals. One mission carries the objective, boundaries, evidence, decisions and result. Existing answers can be referenced; questions can overlap or be revisited.

[V1/V2/V3 authority](arc/AUTHORITY.md): V1 solves an accepted problem; V2 would diagnose a prioritised symptom; V3 would identify and prioritise problems within delegated strategy. Only V1 is operationally specified here. More autonomous prioritisation does not grant more production or policy authority.

## Rules versus methods

Classify individual statements, not entire files: OBJECTIVE guides; BOUNDARY constrains; CONTEXT informs; METHOD helps. Approved brand rules can bind copy even though a copy specialist is optional. See the [source map](foundation/SOURCE_MAP.md) and [boundary index](boundaries/INDEX.md).

The [governing principle](GOVERNING_PRINCIPLE.md) wins over conflicting process instructions. [Conflict log](CONFLICT_LOG.md) records decisions; [interpretation](boundaries/INTERPRETATION.md) retains unresolved domain issues. The agent cannot invent policy or approval.

## Parallel operation and status

Existing entry points and original source documents remain intact. Shared knowledge has one authoritative home, referenced here rather than copied into competing versions. Clone the whole repository; this folder alone is not a standalone package. [Sources](SOURCES.md) preserves integration/provenance limits.

Scaffolding, guidance and local tooling are available for team review. Real code/data access, applicable domain authority and independent review still need to be established for the pilot. Local checks are not evidence of production readiness. See [results](evaluations/RESULTS.md) and [maintenance](MAINTENANCE.md).
