# Wiom: from a problem to a measured result

One Mission Agent follows a problem through to its result, using the skills needed along the way. Teams contribute expertise; their department names do not decide the handoff order.

## Start here

**New parallel V1 home:** [Start the arc workflow](wiom-v1/README.md). It contains populated stage guides, context routes, capability adapters and a mission starter. Existing entry points below remain available.

- **Understand the process:** [problem-solving arc](arc/README.md).
- **Run a V1 mission:** [simple starter](START_HERE.md) or [interactive starter](START_HERE.html). The starter prepares a prompt; it does not run an agent itself.
- **Understand Wiom:** [shared organisation context](context/organisation/WIOM_ORG_CONTEXT.md), then its [source and decision register](context/organisation/SOURCES_AND_DECISIONS.md).
- **Understand this reorganisation:** [document map](architecture/DOCUMENT_MAP.md) and [gap register](architecture/GAPS.md).
- **See the visual explanation:** [interactive guide](v1/alignment/index.html).

## The loop

```mermaid
flowchart LR
    O[Observe] --> P[Prioritise]
    P --> D[Define problem]
    D --> C[Choose a conceptual solution]
    C --> I[Implementation design + code]
    I --> R[Release]
    R --> M[Measure + learn]
    M --> O
```

The objective guides every step. A better local number is not success if it damages the objective. For example, cheaper app installs cannot justify a higher cost per home installed.

**V1 scope:** people choose the priority and accept the problem. One Mission Agent then owns the work continuously within agreed boundaries. Release authority stays with the authorised owner. A stage is a useful output, not a compulsory new agent, meeting or document.

## Four things the agent needs

| Layer | Plain meaning | Home today |
|---|---|---|
| Shared Wiom context | Why we exist; objectives, settled choices and boundaries | [Organisation context](context/organisation/WIOM_ORG_CONTEXT.md) and [source index](context/context-index.md) |
| Relevant system knowledge | How this part works: people, OS, primitives, IA, architecture, code and data | Existing context, doctrine and actual code repositories; see [document map](architecture/DOCUMENT_MAP.md) |
| Current stage guide | What to do now, what evidence is needed and how to check the output | [Arc map](arc/README.md), using the existing [V1 workflow](v1/WORKFLOW.md) |
| Mission record | This problem's objective, decisions, evidence and next action | [Mission](v1/templates/mission.md), [design](v1/templates/design.md) and [verification](v1/templates/verification.md) records |

Store knowledge once. Each stage links to the knowledge it needs. Keep the same mission record as the work moves around the loop.

## What exists today

This is a shared library, not the app codebase. It contains organisation context, product skills, design doctrine and skills, Android/backend skills, an analytics plugin, and the V1 mission workflow and helper. Having a file here does not mean a running agent has discovered it or has access to the relevant code or live data.

| Need | Entry point |
|---|---|
| Mission orchestration | [Mission skill](skills/wiom-mission/SKILL.md), [workflow](v1/WORKFLOW.md) |
| Product reasoning | [Product library](skills/product/wiom-agents/) — overlapping diagnosis methods need reconciliation |
| Design and design system | [Design library](Wiom%20Design%20Builder%20V.0/) — explicit V.0 runs keep their original contract |
| Implementation | [V1 implementation guide](v1/IMPLEMENTATION.md), [code skills](skills/code-generation/) |
| Observation and analysis | [Analytics setup](analytics/README.md) — requires connected data tools |
| Boundaries and checking | [Boundaries](v1/governance/BOUNDARIES.md), [verification](v1/VERIFICATION.md) |
| Pilot readiness | [Setup checklist](context/organisation/GETTING_STARTED_CHECKLIST.md), [gaps](architecture/GAPS.md), [actual evaluation results](v1/evaluations/RESULTS.md) |

## Reorganisation status

This is the **first scaffold**, based on merged main at `df0c678`. Existing source files remain in place. The map proposes their logical homes; it does not approve draft doctrine, resolve conflicting primitives, move skills or certify a pilot.

Next: agree the mapping, reconcile the relevant conflicts, then move material in small checked batches and test one real mission. Do not make seven copies of the context or seven separate departmental agents.

The [previous README](https://github.com/wiom-tech/wiom-builder-documents/blob/df0c678/README.md) preserves the earlier Builder Mode explanation and historical packaging status.

Workflow-specific code maps are available through [the context index](context/context-index.md). They are optional orientation for relevant missions, not policy; current code outranks their implementation descriptions.

## Maintaining and installing

Follow [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md) and [V1 maintenance](v1/MAINTENANCE.md). Plugin setup remains in the [analytics guide](analytics/README.md) and repository build instructions. Existing Android/design plugin installation:

```text
/plugin marketplace add wiom-tech/wiom-builder-documents
/plugin install wiom-android@wiom
```

Work on a branch and use a PR. Generated plugin files and vendored skills are not edited by hand. Check publication rules before moving files into served folders. Internal use only.
