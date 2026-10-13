# Load the right context

Paths below are relative to the library root. The machine-readable [registry.json](registry.json)
contains these paths and hashes them into each mission's context lock. Never resolve a source
from an undocumented private machine path. If a source is missing, mark the dependent decision
unverified; continue unrelated work. A context lock records local source versions; it proves
neither actual reading nor remote currency. Record what was actually read in the mission.

## Always

- `context/organisation/WIOM_ORG_CONTEXT.md`; consult `SOURCES_AND_DECISIONS.md` in that
  directory for source scope and unresolved differences. The CSP primitive code conflict
  must be resolved before dependent structural changes, not silently merged.
- `v1/context/FOUNDATION.md` and `v1/context/SOURCES.md`.
- `context/context-index.md`, both terminology files in `context/00-global-context/`.
- `00-Wiom-Company-Context.md` and `02-Wiom-Strategic-Tradeoffs.md` in that same folder.
- `v1/governance/BOUNDARIES.md`.

## Load by mission

| Touches | Required sources |
|---|---|
| Customer money, service, state or communication | `context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md`; actual affected OS/contracts from target repos; customer persona when relevant |
| CSP delegation or escalation | `v1/governance/CSP-EXECUTION.md`; current role/OS contracts; relevant attention and escalation doctrine |
| CSP | `context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md`; `13-CSP-Persona.md`; `v1/context/CSP-APP-PHILOSOPHY.md` |
| Customer experience | `context/01-solution-context/14-Customer-Persona.md`; `Wiom Design Builder V.0/skills/wiom-design-ux/customer-adoption-doctrine.md` |
| Technician | V.0 persona-brief technician reference and escalation capture's technician section; keep provisional evidence labelled |
| App work | `v1/governance/ARCHITECTURE.md`; `skills/code-generation/app-skills/ARCHITECTURE_CONTEXT.md`; current target-repo architecture/contracts |
| Notifications, reminders, banners, queue attention | V.0 `doctrines/Unified_Attention_Framework_v1_5.md` (includes G13 amendment); banner and CT specs in `doctrines/csp-app-repo-docs/`; current message inventory |
| Escalation | V.0 `doctrines/escalation-doctrine-capture-aug31.txt` and `ESCALATION_POLICY_SPEC_v0.2_DRAFT.md`; only ratified portions bind |
| Existing workflow | The matching folder in `context/04-workflow-context/` if one exists, read per its `USING-WORKFLOW-CONTEXT.md` (currently `netbox-recovery/`, `service-task-to-resolution/`, `booking-fee-to-address/`, `address-to-install/` and `recharge-to-isp-renewal/`, all DRAFT); otherwise V.0 `skills/wiom-design-ux/workflow-inventory.md` plus selected JSON profile; verify relevant claims against actual code/config |
| Recurring system problem, alternative interventions or system-building priorities | `context/01-solution-context/10-Wiom-Systems-Thinking.md`: Donella Meadows’ 12 leverage points; apply relevant points within mission authority |
| Evidence or metrics | `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md`; measurement/insight capabilities |
| Components or final copy | V.0 design-system skills for actual components; UX glossary and writing references; persona source precedence below |

## Authority and conflicts

1. Actual current user instructions govern the mission's scope and delegated authority; record
   any explicit domain-boundary amendment with its owner and scope. General “build it” is not
   approval to change prices, collections, customer rights or OS truth ownership.
2. Use `context/context-index.md`'s precedence for corporate hard limits, settled positions and
   explicitly binding sections. Terminology governs words, not reality or permission.
3. Domain doctrine governs its named subject. Draft tables, examples and proposed timings are
   not production policy. A later timestamp alone does not supersede a recorded decision.
4. Runtime evidence says what exists; doctrine says what should hold. A mismatch is a finding,
   not authority to perpetuate a defect or pretend the desired behaviour already ships.
5. Chat user decisions may clarify intent. Assistant recommendations are proposals until accepted;
   missing attachments and truncated responses are not evidence of their unseen content.

For CSP, use the top-level persona as the default interpretation of the company model. Reuse
the richer V.0 persona's field observations without importing its conflicting cash-collection
model or retired terminology. A mission needing a material conflict resolved must name both
sources and ask the responsible owner; never silently choose whichever permits the favourite idea.

Do not replay full chat history into every mission. SOURCES.md retains the retrieval scope,
provenance and unresolved decisions; original sources are fetched only for a decision that needs them.
