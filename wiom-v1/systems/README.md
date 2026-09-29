# Relevant system knowledge

Start from actual code for existing behaviour. Keep a small map of responsibilities and rationale, not a manually maintained document for every workflow. Load only relevant domains and dependencies, while carrying the shared foundation throughout.

## Read by impact

| Mission touches | Required knowledge and source |
|---|---|
| Customer experience, money or service | [Customer OS](../../context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md), [customer persona](../../context/01-solution-context/14-Customer-Persona.md), actual state/entitlement contracts |
| CSP execution | [CSP OS](../../context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md), [CSP persona](../../context/01-solution-context/13-CSP-Persona.md), [app philosophy](../../v1/context/CSP-APP-PHILOSOPHY.md), [delegation checks](../../v1/governance/CSP-EXECUTION.md) |
| App architecture or UI | [Architecture source](../../skills/code-generation/app-skills/ARCHITECTURE_CONTEXT.md), [rendering adapter](../../v1/governance/ARCHITECTURE.md), actual renderer/schema/permission contracts |
| Attention, calls, reminders or queues | [Unified Attention Framework](../../Wiom%20Design%20Builder%20V.0/doctrines/Unified_Attention_Framework_v1_5.md), [CSP surface specifications](../../Wiom%20Design%20Builder%20V.0/doctrines/csp-app-repo-docs), current owning surfaces and cross-flow message inventory |
| Escalation | [Ratification capture](../../Wiom%20Design%20Builder%20V.0/doctrines/escalation-doctrine-capture-aug31.txt), [policy draft](../../Wiom%20Design%20Builder%20V.0/doctrines/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md); do not promote draft timings into policy |
| Technician | [Persona references](../../Wiom%20Design%20Builder%20V.0/skills/persona-brief/references), relevant escalation and actual task contracts; label provisional research |
| Customer adoption | [Adoption doctrine](../../Wiom%20Design%20Builder%20V.0/skills/wiom-design-ux/customer-adoption-doctrine.md), relevant lifecycle evidence |
| Orientation | [Platform overview](../../context/00-global-context/03-Wiom-Platform-Overview.md); not current deployment authority |

## Inspect the system

Use [REPOSITORIES.md](REPOSITORIES.md) to locate code and permitted tools. Trace entry → backend state/eligibility → rendering/action → side effects/events. Inspect affected neighbours, shared queues and permissions. Establish existing IA from navigation, routes, component use and running behaviour, not from a proposed screen list.

Use functional JTBD and evidence-backed emotional/social needs where they affect the mechanism or execution. Do not invent feelings or require three job statements for every small fix. Customer objective and CSP executor jobs can coexist without making their interests identical.

## Optional maps, not a new documentation requirement

The existing [NetBox recovery note](../../context/02-workflow-context/netbox-recovery.md) is a DRAFT cross-service reference. Load it only for recovery-related work, verify its revision-dependent claims, and distinguish repository defaults from production settings. It is not the chosen pilot or an obligatory stage.

The [design workflow inventory](../../Wiom%20Design%20Builder%20V.0/skills/wiom-design-ux/workflow-inventory.md) can help locate prior reasoning. It does not prove a workflow exists in current code.

Retain decision rationale that cannot be recovered from code. Add a focused system note only when it saves repeated investigation; include source revisions, uncertainty, owner and refresh trigger.
