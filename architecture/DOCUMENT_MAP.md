# Document map — first scaffold

Baseline: merged main `df0c678`; mapping prepared 29 September 2026. Existing source material stays in place. This is an architectural inventory, not a fresh certification of every claim, every skill or deployed code.

## Proposed homes

| Home | Contains | Does not contain |
|---|---|---|
| Shared Wiom context | Purpose, strategy, settled tradeoffs, objective hierarchy, vocabulary and ways of working | Copies of every system workflow |
| System knowledge | Persona, OS, primitives, architecture intent, IA, repository ownership/access map and hard-to-discover rationale | A second manually maintained copy of the codebase |
| Stage guides | Inputs, method, outputs, checks and links for each arc stage | Duplicated global context or departmental handoffs |
| Capabilities | Reusable product, analytics, design and engineering skills | Ownership of the mission merely because a stage uses a skill |
| Mission records | This problem's objective, evidence, source revisions, decisions, code changes and results | Unreviewed changes to organisation policy |

These are logical homes first. Proposed eventual folders are `context/shared/`, `context/systems/`, `arc/`, `skills/` and private mission records. Do not rename current folders until references, publishing and discovery have been checked. The first three layers answer **why**, **how this system works**, and **what to do now**.

## All current non-archive context files

Stage labels refer to the [arc](../arc/README.md). “All” means relevant governing context persists; it does not mean rereading every document at every step.

| Existing source | Logical home / purpose | Used at | Authority / migration caution |
|---|---|---|---|
| [WIOM_ORG_CONTEXT.md](../context/organisation/WIOM_ORG_CONTEXT.md) | Shared Wiom foundation | All | Synthesis; follow linked authority and unresolved decisions |
| [SOURCES_AND_DECISIONS.md](../context/organisation/SOURCES_AND_DECISIONS.md) | Shared source authority and decision register | All | Preserve conflicts; do not silently choose a primitive version |
| [GETTING_STARTED_CHECKLIST.md](../context/organisation/GETTING_STARTED_CHECKLIST.md) | Pilot setup and access checklist | Setup | Readiness checklist, not proof that access exists |
| [00-Wiom-Company-Context.md](../context/00-global-context/00-Wiom-Company-Context.md) | Shared purpose and model boundaries | All | Retain binding sections and source qualifications |
| [01-Wiom-Market-Context.md](../context/00-global-context/01-Wiom-Market-Context.md) | Shared market and strategy evidence | Prioritise, define, concept | Refresh time-sensitive claims when used |
| [02-Wiom-Strategic-Tradeoffs.md](../context/00-global-context/02-Wiom-Strategic-Tradeoffs.md) | Shared settled choices and rationale | All relevant decisions | Do not reopen settled choices without their escalation trigger |
| [03-Wiom-Platform-Overview.md](../context/00-global-context/03-Wiom-Platform-Overview.md) | System orientation | Define through learn | Map, not proof of current implementation |
| [Wiom-Operational-Terminology.md](../context/00-global-context/Wiom-Operational-Terminology.md) | Shared business vocabulary | All | Vocabulary authority; preserve exact technical identifiers |
| [Wiom-System-Terminology.md](../context/00-global-context/Wiom-System-Terminology.md) | Shared system vocabulary | All relevant stages | Use alongside business terminology |
| [10-Wiom-Systems-Thinking.md](../context/01-solution-context/10-Wiom-Systems-Thinking.md) | Shared problem-solving method | Prioritise, define, concept, learn | Meadows leverage points; not a workflow-specific rule |
| [11-Wiom-Customer-OS-Principles-WIP.md](../context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md) | Customer system intent and constraints | All customer-impacting stages | WIP; preserve its expressly binding sections and qualifications |
| [12-Wiom-CSP-OS-Principles-WIP.md](../context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md) | CSP system intent and constraints | All CSP-impacting stages | WIP; unresolved primitive versions require scoped resolution |
| [13-CSP-Persona.md](../context/01-solution-context/13-CSP-Persona.md) | CSP knowledge shared across missions | Define, concept, implement, learn | Persona informs the mechanism and its implementation |
| [14-Customer-Persona.md](../context/01-solution-context/14-Customer-Persona.md) | Customer knowledge shared across missions | Define, concept, implement, learn | Do not assume persona coverage equals validated research for every cohort |
| [15-Wiom-Evidence-Principles-WIP.md](../context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md) | Shared evidence method | Observe through learn | WIP; preserve explicit binding rules and uncertainty |
| [netbox-recovery/](../context/04-workflow-context/netbox-recovery/00-core.md) | Optional system reference for relevant missions | Only stages touching recovery | DRAFT code-derived map; verify current code/runtime; not a pilot selection |
| [context-index.md](../context/context-index.md) | Navigation and precedence | Context loading | Needs alignment with new routing; not another source of domain truth |

## Supporting material and capabilities

This section maps families, not a file-by-file semantic audit of every skill. Their original doctrine, tests and rationale must survive later migration.

| Existing material | Role in the new structure | Action for migration |
|---|---|---|
| [V1 workflow](../v1/WORKFLOW.md), [mission skill](../skills/wiom-mission/SKILL.md) | Continuous mission ownership and stage routing | Keep operating contract; stage guides refer to it |
| [V1 context](../v1/context/) | Version-specific loading, provenance and source locks | Keep separate from timeless organisation intent; reconcile overlapping indexes |
| [V1 governance](../v1/governance/) | Boundary, architecture and CSP checks across stages | Link to authoritative doctrine; retain scope and source status |
| [Implementation](../v1/IMPLEMENTATION.md), [verification](../v1/VERIFICATION.md) | Implementation and independent checking methods | Reuse in stages 5–6; checks also inform earlier decisions |
| [Templates](../v1/templates/), [examples](../v1/examples/) | Mission continuity and illustrative outputs | Keep examples labelled; do not treat them as real release evidence |
| [Evaluations](../v1/evaluations/), [tests](../v1/tests/), [helper](../v1/scripts/) | Toolkit checks and evidence of actual evaluation coverage | Preserve results; helper checks do not prove solution quality |
| [Product library](../skills/product/wiom-agents/) | RCA, objective, solution and lint capabilities; additional diagnosis and PRD methods | Reconcile interview/gate rules before automatic V1 composition; preserve method strengths |
| [Design Builder V.0](../Wiom%20Design%20Builder%20V.0/) | Design doctrine, diagnosis, conceptual and execution capabilities, design system | Separate reusable capabilities from legacy orchestration; respect design-system ownership |
| [Android/backend skills](../skills/code-generation/) | Implementation craft | Verify discovery and code-repository instructions before invocation |
| [Analytics](../analytics/) | Observation, diagnosis and measurement capability | Verify connected tools, metric definitions and access per pilot |
| [Builder programme documents](../builder-project-docs/) | Programme rationale and historical operating model | Preserve rationale; distinguish history from current V1 authority |
| [Runbooks](../runbooks/) | Environment-specific system setup | Verify currency and relevant access |
| [Plugin](../plugin/), [build scripts](../scripts/), [server](../serve/) | Packaging and distribution | Preserve generated links; preview publication before moving sources |
| Archives under context and skills | Historical evidence and rationale | Keep out of active context and published sources; do not delete without review |

## Code access is a prerequisite for implementation

The library is not the app. Maintain a small repository map with: system responsibility, repository link, owner, permitted access, default branch, contract/event locations and environment/runbook links. Resolve actual revisions when the mission starts. Record deployed revision and configuration separately when testing runtime claims. Never store credentials in this map.

For an existing-product mission, trace the relevant code and adjacent flows before choosing a solution. Documents supply intent and orientation; code and runtime evidence can expose stale descriptions. Escalate an intent/implementation conflict instead of silently declaring either universally authoritative.

## Migration order

1. Confirm this map and select one pilot problem.
2. Wire its relevant code/data access and resolve only the conflicts it depends on.
3. Adapt the required methods into stage guides with one continuing mission record.
4. Move sources in small batches; update links, source registry, publication and plugin discovery together.
5. Run the pilot and independent checks; fill demonstrated gaps before expanding the framework.

No workflow-by-workflow documentation programme is required. See the [gap register](GAPS.md) for concrete completion evidence.
