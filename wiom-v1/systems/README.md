# Relevant system knowledge

Follow the [context index](../../context/context-index.md): principles and personas, then the owning OS specification, then relevant workflow folders. Workflow context describes implementation at its recorded date; current code establishes implemented behaviour, and runtime/data establish deployed behaviour. Neither overrides OS governance. Flag divergences rather than silently resolving them.

## Read by impact

| Mission touches | Required knowledge and source |
|---|---|
| Customer experience, money or service | [Customer OS](../../context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md), [customer persona](../../context/01-solution-context/14-Customer-Persona.md), then the owning OS spec in `02-os-context/` (see the ownership map in [System Terminology](../../context/00-global-context/Wiom-System-Terminology.md)), actual state/entitlement contracts |
| CSP execution | [CSP OS](../../context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md), then the owning OS spec in `02-os-context/` (see the ownership map in [System Terminology](../../context/00-global-context/Wiom-System-Terminology.md)), [CSP persona](../../context/01-solution-context/13-CSP-Persona.md), [app philosophy](../../v1/context/CSP-APP-PHILOSOPHY.md), [delegation checks](../../v1/governance/CSP-EXECUTION.md) |
| App architecture or UI | [Architecture source](../../skills/code-generation/app-skills/ARCHITECTURE_CONTEXT.md), [rendering adapter](../../v1/governance/ARCHITECTURE.md), actual renderer/schema/permission contracts |
| Attention, calls, reminders or queues | [Unified Attention Framework](../../Wiom%20Design%20Builder%20V.0/doctrines/Unified_Attention_Framework_v1_5.md), [CSP surface specifications](../../Wiom%20Design%20Builder%20V.0/doctrines/csp-app-repo-docs), current owning surfaces and cross-flow message inventory |
| Escalation | [Ratification capture](../../Wiom%20Design%20Builder%20V.0/doctrines/escalation-doctrine-capture-aug31.txt), [policy draft](../../Wiom%20Design%20Builder%20V.0/doctrines/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md); do not promote draft timings into policy |
| Technician | [Persona references](../../Wiom%20Design%20Builder%20V.0/skills/persona-brief/references), relevant escalation and actual task contracts; label provisional research |
| Customer adoption | [Adoption doctrine](../../Wiom%20Design%20Builder%20V.0/skills/wiom-design-ux/customer-adoption-doctrine.md), relevant lifecycle evidence |
| Orientation | [Platform overview](../../context/00-global-context/03-Wiom-Platform-Overview.md); not current deployment authority |

## Inspect the system

Use [REPOSITORIES.md](REPOSITORIES.md) to locate code and permitted tools. Trace entry → backend state/eligibility → rendering/action → side effects/events. Inspect affected neighbours, shared queues and permissions. Establish existing IA from navigation, routes, component use and running behaviour, not from a proposed screen list.

Use functional JTBD and evidence-backed emotional/social needs where they affect the mechanism or execution. Do not invent feelings or require three job statements for every small fix. Customer objective and CSP executor jobs can coexist without making their interests identical.

## Workflow context and cross-workflow gaps

Read [USING-WORKFLOW-CONTEXT](../../context/04-workflow-context/USING-WORKFLOW-CONTEXT.md), then the relevant core and router-selected steps. Exclude `_archive/` and `_maintainer/` from agent reads. Use the [draft interdependence map](../../context/03-interdependence-context/README.md) to find shared records and neighbour workflows, then verify cited sources and explicitly identify unchecked effects. It is source-derived, not complete or independently code-validated.

The existing [NetBox recovery note](../../context/04-workflow-context/netbox-recovery/00-core.md) is a DRAFT cross-service reference. Load it only for recovery-related work, verify its revision-dependent claims, and distinguish repository defaults from production settings. It is not the chosen pilot or an obligatory stage.

The [design workflow inventory](../../Wiom%20Design%20Builder%20V.0/skills/wiom-design-ux/workflow-inventory.md) can help locate prior reasoning. It does not prove a workflow exists in current code.

Retain decision rationale that cannot be recovered from code. Add a focused system note only when it saves repeated investigation; include source revisions, uncertainty, owner and refresh trigger.
