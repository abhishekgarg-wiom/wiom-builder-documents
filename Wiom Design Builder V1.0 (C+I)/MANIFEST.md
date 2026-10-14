# Wiom Builder (Concept+Implementation) V1.0 — MANIFEST

**Status:** v1.0 DRAFT — awaiting Ashish Agrawal's lock. **Built:** 2026-09-28 from the `Wiom Design Builder V.0` snapshot at `~/.claude/Wiom Design Builder V.0/` (left untouched; verified byte-identical before and after).

Every file in this folder, where it came from, and why it sits in its section. **Status** values: `identical` = byte-identical to V.0 · `adapted` = carried with the V1.0 edits listed in `CHANGELOG.md` · `new` = written for V1.0 · `snapshot` = byte-identical copy of the builder-documents repo's `context/` at commit df0c678a (git-blob verified). Paths are relative to this folder's root. Large vendored trees are summarised by folder.

**Partition rule.** An item is shared only when the V1.0 procedures of *both* agents call it; otherwise it lives with the one agent that calls it. Each item has exactly one home.


## Root

| V1.0 path | Status | From V.0 | Why here |
|---|---|---|---|
| `CHANGELOG.md` | new | — | Every V1.0 edit and new file. |
| `MANIFEST.md` | new | — | This file. |
| `README.md` | new | — | Start here. |
| `RUN_PROMPT.md` | new | — | The prompt to hand Claude. |

## 00 · Shared — used by both agents

| V1.0 path | Status | From V.0 | Why here |
|---|---|---|---|
| `00-shared/README.md` | new | — | Section guide. |
| `00-shared/agents/code-truth-agent.md` | adapted | `agents/code-truth-agent.md` | Both agents call it: C1/C3 evidence and existing capabilities; I-stage feasibility and state truth. |
| `00-shared/agents/wioms-way.md` | adapted | `agents/wioms-way.md` | Both agents call it: C3 concept values verdict; I9 values scorecard. |
| `00-shared/rulebook/README.md` | new | — | The Boundary Map both agents check against. |
| `00-shared/rulebook/attention/Unified_Attention_Framework_v1_5.md` | identical | `doctrines/Unified_Attention_Framework_v1_5.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/attention-framework/FEATURE_STATUS.md` | identical | `doctrines/attention-framework/FEATURE_STATUS.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/attention-framework/IMPLEMENTATION_PLAN.md` | identical | `doctrines/attention-framework/IMPLEMENTATION_PLAN.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/attention-framework/SCENARIOS_FLOWS_STATES.md` | identical | `doctrines/attention-framework/SCENARIOS_FLOWS_STATES.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/attention-framework/Unified_Attention_Framework_Amendment_v1_4.md` | identical | `doctrines/attention-framework/Unified_Attention_Framework_Amendment_v1_4.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/attention-framework/Unified_Attention_Framework_Amendment_v1_5.md` | identical | `doctrines/attention-framework/Unified_Attention_Framework_Amendment_v1_5.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/attention-framework/Unified_Attention_Framework_v1_3.md` | identical | `doctrines/attention-framework/Unified_Attention_Framework_v1_3.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/attention-framework/belief_break_mockups.html` | identical | `doctrines/attention-framework/belief_break_mockups.html` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/csp-app-repo-docs/BACKEND_SUPPORT_NEEDED.md` | identical | `doctrines/csp-app-repo-docs/BACKEND_SUPPORT_NEEDED.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/csp-app-repo-docs/BACKEND_SUPPORT_NOTIFICATIONS.md` | identical | `doctrines/csp-app-repo-docs/BACKEND_SUPPORT_NOTIFICATIONS.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/csp-app-repo-docs/Banner_System_Spec_v1_1_LOCKED.md` | identical | `doctrines/csp-app-repo-docs/Banner_System_Spec_v1_1_LOCKED.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/csp-app-repo-docs/CT_INAPP_PLAN.md` | identical | `doctrines/csp-app-repo-docs/CT_INAPP_PLAN.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/attention/csp-app-repo-docs/bell-FEATURE_STATUS.md` | identical | `doctrines/csp-app-repo-docs/bell-FEATURE_STATUS.md` | C3 boundary check when anything might interrupt; attention-agent and comms-agent in I-stages. |
| `00-shared/rulebook/escalation/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md` | identical | `doctrines/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md` | C3 boundary check (incl. Technician Positioning Principles v1.2); attention/comms lanes in I-stages. |
| `00-shared/rulebook/escalation/escalation-doctrine-capture-aug31.txt` | identical | `doctrines/escalation-doctrine-capture-aug31.txt` | C3 boundary check (incl. Technician Positioning Principles v1.2); attention/comms lanes in I-stages. |
| `00-shared/rulebook/escalation/escalation-plan-v0.2-ladder-capture.txt` | identical | `doctrines/escalation-plan-v0.2-ladder-capture.txt` | C3 boundary check (incl. Technician Positioning Principles v1.2); attention/comms lanes in I-stages. |
| `00-shared/rulebook/org-context/00-global-context/00-Wiom-Company-Context.md` | snapshot | repo `context/00-global-context/00-Wiom-Company-Context.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/00-global-context/01-Wiom-Market-Context.md` | snapshot | repo `context/00-global-context/01-Wiom-Market-Context.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/00-global-context/02-Wiom-Strategic-Tradeoffs.md` | snapshot | repo `context/00-global-context/02-Wiom-Strategic-Tradeoffs.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/00-global-context/03-Wiom-Platform-Overview.md` | snapshot | repo `context/00-global-context/03-Wiom-Platform-Overview.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/00-global-context/Wiom-Operational-Terminology.md` | snapshot | repo `context/00-global-context/Wiom-Operational-Terminology.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/00-global-context/Wiom-System-Terminology.md` | snapshot | repo `context/00-global-context/Wiom-System-Terminology.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/01-solution-context/10-Wiom-Systems-Thinking.md` | snapshot | repo `context/01-solution-context/10-Wiom-Systems-Thinking.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md` | snapshot | repo `context/01-solution-context/11-Wiom-Customer-OS-Principles-WIP.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md` | snapshot | repo `context/01-solution-context/12-Wiom-CSP-OS-Principles-WIP.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/01-solution-context/13-CSP-Persona.md` | snapshot | repo `context/01-solution-context/13-CSP-Persona.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/01-solution-context/14-Customer-Persona.md` | snapshot | repo `context/01-solution-context/14-Customer-Persona.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md` | snapshot | repo `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/02-workflow-context/netbox-recovery.md` | snapshot | repo `context/02-workflow-context/netbox-recovery.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/SNAPSHOT.md` | new | — | Provenance and re-sync rule for the org-context snapshot. |
| `00-shared/rulebook/org-context/context-index.md` | snapshot | repo `context/context-index.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/organisation/GETTING_STARTED_CHECKLIST.md` | snapshot | repo `context/organisation/GETTING_STARTED_CHECKLIST.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/organisation/SOURCES_AND_DECISIONS.md` | snapshot | repo `context/organisation/SOURCES_AND_DECISIONS.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/org-context/organisation/WIOM_ORG_CONTEXT.md` | snapshot | repo `context/organisation/WIOM_ORG_CONTEXT.md` @ df0c678a | Layer 1 + OS rules (the "OS of Wiom"): verified snapshot of wiom-tech/wiom-builder-documents `context/` @ df0c678a. Both agents read it (C1–C3; I9 and the lanes via the Boundary Map). Not ours to edit. |
| `00-shared/rulebook/wiom-context/personas/DESIGN-STRATEGY.md` | identical | `doctrines/DESIGN-STRATEGY.md` | C2 persona-brief builds from it; copy-agent and other I-stage lanes cite it. |
| `00-shared/rulebook/wiom-context/personas/csp-personas.md` | identical | `documents/builder-documents/context/csp-personas.md` | C2 persona-brief builds from it; copy-agent and other I-stage lanes cite it. |
| `00-shared/rulebook/wiom-context/personas/customer-personas.md` | identical | `skills/persona-brief/references/customer-personas.md` | C2 persona-brief builds from it; copy-agent and other I-stage lanes cite it. |
| `00-shared/rulebook/wiom-context/personas/technician-personas.md` | identical | `documents/builder-documents/context/technician-personas.md` | C2 persona-brief builds from it; copy-agent and other I-stage lanes cite it. |
| `00-shared/skills/mission-notebook/SKILL.md` | new | — | Both agents write the one notebook per run. |
| `00-shared/skills/wiom-design-ux/SKILL.md` | identical | `skills/wiom-design-ux/SKILL.md` | C3 reads it on every run (problem-diagnosis §7 step 1); every I-stage lane reads it. Holds the glossary, customer adoption doctrine and the workflow inventory + doctrine. |
| `00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md` | identical | `skills/wiom-design-ux/customer-adoption-doctrine.md` | C3 reads it on every run (problem-diagnosis §7 step 1); every I-stage lane reads it. Holds the glossary, customer adoption doctrine and the workflow inventory + doctrine. |
| `00-shared/skills/wiom-design-ux/design-rules.md` | identical | `skills/wiom-design-ux/design-rules.md` | C3 reads it on every run (problem-diagnosis §7 step 1); every I-stage lane reads it. Holds the glossary, customer adoption doctrine and the workflow inventory + doctrine. |
| `00-shared/skills/wiom-design-ux/glossary.md` | identical | `skills/wiom-design-ux/glossary.md` | C3 reads it on every run (problem-diagnosis §7 step 1); every I-stage lane reads it. Holds the glossary, customer adoption doctrine and the workflow inventory + doctrine. |
| `00-shared/skills/wiom-design-ux/workflow-funnel-doctrine.md` | identical | `skills/wiom-design-ux/workflow-funnel-doctrine.md` | C3 reads it on every run (problem-diagnosis §7 step 1); every I-stage lane reads it. Holds the glossary, customer adoption doctrine and the workflow inventory + doctrine. |
| `00-shared/skills/wiom-design-ux/workflow-inventory-profiles.json` | identical | `skills/wiom-design-ux/workflow-inventory-profiles.json` | C3 reads it on every run (problem-diagnosis §7 step 1); every I-stage lane reads it. Holds the glossary, customer adoption doctrine and the workflow inventory + doctrine. |
| `00-shared/skills/wiom-design-ux/workflow-inventory.md` | identical | `skills/wiom-design-ux/workflow-inventory.md` | C3 reads it on every run (problem-diagnosis §7 step 1); every I-stage lane reads it. Holds the glossary, customer adoption doctrine and the workflow inventory + doctrine. |
| `00-shared/skills/wiom-design-ux/writing-playbook.md` | identical | `skills/wiom-design-ux/writing-playbook.md` | C3 reads it on every run (problem-diagnosis §7 step 1); every I-stage lane reads it. Holds the glossary, customer adoption doctrine and the workflow inventory + doctrine. |

## 01 · Conceptual Design Agent

| V1.0 path | Status | From V.0 | Why here |
|---|---|---|---|
| `01-conceptual-design-agent/README.md` | new | — | Agent card. |
| `01-conceptual-design-agent/agents/diagnosis-critic-agent.md` | adapted | `agents/diagnosis-critic-agent.md` | Conceptual only: independent critic of the stage-0 files; evidence lane for the diagnosis. |
| `01-conceptual-design-agent/agents/insight-agent.md` | adapted | `agents/insight-agent.md` | Conceptual only: independent critic of the stage-0 files; evidence lane for the diagnosis. |
| `01-conceptual-design-agent/agents/decision-architecture-agent.md` | new | — | Document 2 only: EVIDENCE and CRITIC lane for design-decision-architecture; added 2026-10-14. |
| `01-conceptual-design-agent/skills/concept-board/SKILL.md` | new | — | C4: renders the concept as words, flows and diagrams for alignment. |
| `01-conceptual-design-agent/skills/concept-board/template.html` | new | — | C4: renders the concept as words, flows and diagrams for alignment. |
| `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md` | new | — | The Conceptual Design Agent's procedure (C0–C5). |
| `01-conceptual-design-agent/skills/persona-brief/SKILL.md` | adapted | `skills/persona-brief/SKILL.md` | C2 — moved before the concept so the persona shapes the mechanism. |
| `01-conceptual-design-agent/skills/problem-diagnosis/CHANGELOG.md` | identical | `skills/problem-diagnosis/CHANGELOG.md` | C1 diagnosis + C3 concept; Gates D and C. |
| `01-conceptual-design-agent/skills/problem-diagnosis/SKILL.md` | adapted | `skills/problem-diagnosis/SKILL.md` | C1 diagnosis + C3 concept; Gates D and C. |
| `01-conceptual-design-agent/skills/problem-diagnosis/bankcheck.py` | identical | `skills/problem-diagnosis/bankcheck.py` | C1 diagnosis + C3 concept; Gates D and C. |
| `01-conceptual-design-agent/skills/problem-diagnosis/concept-format.md` | adapted | `skills/problem-diagnosis/concept-format.md` | C1 diagnosis + C3 concept; Gates D and C. |
| `01-conceptual-design-agent/skills/problem-diagnosis/diagnosis-format.md` | identical | `skills/problem-diagnosis/diagnosis-format.md` | C1 diagnosis + C3 concept; Gates D and C. |
| `01-conceptual-design-agent/skills/problem-diagnosis/question-bank.md` | identical | `skills/problem-diagnosis/question-bank.md` | C1 diagnosis + C3 concept; Gates D and C. |
| `01-conceptual-design-agent/skills/problem-diagnosis/source/Wiom-Problem-Diagnosis-Template-v1606.md` | identical | `skills/problem-diagnosis/source/Wiom-Problem-Diagnosis-Template-v1606.md` | C1 diagnosis + C3 concept; Gates D and C. |
| `01-conceptual-design-agent/skills/system-design-lens/SKILL.md` | new | — | C3 method: first principles, leverage points, persona fit, objective and boundary check (concept §L). |
| `01-conceptual-design-agent/skills/design-decision-architecture/SKILL.md` | new | — | Separate run (Document 2): drives the Design Decision Architecture by interview; added 2026-10-14. |
| `01-conceptual-design-agent/skills/design-decision-architecture/question-bank.md` | new | — | Separate run (Document 2): drives the Design Decision Architecture by interview; added 2026-10-14. |
| `01-conceptual-design-agent/skills/design-decision-architecture/output-format.md` | new | — | Separate run (Document 2): drives the Design Decision Architecture by interview; added 2026-10-14. |
| `01-conceptual-design-agent/skills/design-decision-architecture/CHANGELOG.md` | new | — | Separate run (Document 2): drives the Design Decision Architecture by interview; added 2026-10-14. |
| `01-conceptual-design-agent/skills/design-decision-architecture/references/sources.md` | new | — | Separate run (Document 2): drives the Design Decision Architecture by interview; added 2026-10-14. |
| `01-conceptual-design-agent/skills/design-decision-architecture/source/Document_1_Locked.md` | new | — | Separate run (Document 2): drives the Design Decision Architecture by interview; added 2026-10-14. |
| `01-conceptual-design-agent/skills/design-decision-architecture/source/Document_2_Brief.md` | new | — | Separate run (Document 2): drives the Design Decision Architecture by interview; added 2026-10-14. |

## 02 · Implementation Design Agent

| V1.0 path | Status | From V.0 | Why here |
|---|---|---|---|
| `02-implementation-design-agent/README.md` | new | — | Agent card. |
| `02-implementation-design-agent/agents/attention-agent.md` | adapted | `agents/attention-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/comms-agent.md` | adapted | `agents/comms-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/copy-agent.md` | adapted | `agents/copy-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/design-qa-agent.md` | adapted | `agents/design-qa-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/ds-steward-agent.md` | adapted | `agents/ds-steward-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/hierarchy-agent.md` | adapted | `agents/hierarchy-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/journey-agent.md` | adapted | `agents/journey-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/language-agent.md` | adapted | `agents/language-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/measurement-agent.md` | adapted | `agents/measurement-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/spec-author-agent.md` | adapted | `agents/spec-author-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/agents/ui-elements-agent.md` | adapted | `agents/ui-elements-agent.md` | Implementation only: design lanes barred before CONCEPT CONFIRMED. |
| `02-implementation-design-agent/skills/implementation-design-agent/SKILL.md` | new | — | The Implementation Design Agent's procedure (I0–I10), successor of design-run stages 1–9. |
| `02-implementation-design-agent/skills/visual-render/SKILL.md` | new | — | I6/I8: renders the specified screens and states as review visuals (V1's visual output). |
| `02-implementation-design-agent/skills/visual-render/frame-template.html` | new | — | I6/I8: renders the specified screens and states as review visuals (V1's visual output). |
| `02-implementation-design-agent/skills/wiom-design-system/NOTICE.md` | identical | `skills/wiom-design-system/NOTICE.md` | Vendored DS canon (owner Abhishek Garg) — ui-elements-agent and visual-render. |
| `02-implementation-design-agent/skills/wiom-design-system/README.md` | identical | `skills/wiom-design-system/README.md` | Vendored DS canon (owner Abhishek Garg) — ui-elements-agent and visual-render. |
| `02-implementation-design-agent/skills/wiom-design-system/assets/**` (4 files) | identical | `skills/wiom-design-system/assets/fonts/**` | Vendored DS canon (owner Abhishek Garg) — ui-elements-agent and visual-render. |
| `02-implementation-design-agent/skills/wiom-design-system/clarifications-from-android-v2-rebuild.md` | identical | `skills/wiom-design-system/clarifications-from-android-v2-rebuild.md` | Vendored DS canon (owner Abhishek Garg) — ui-elements-agent and visual-render. |
| `02-implementation-design-agent/skills/wiom-design-system/skills/**` (30 files) | identical | `skills/wiom-design-system/skills/**` | Vendored DS canon (owner Abhishek Garg) — ui-elements-agent and visual-render. |
| `02-implementation-design-agent/skills/wiom-design-ui/SKILL.md` | identical | `skills/wiom-design-ui/SKILL.md` | DS reference used by visual-render and build-side readers. |
| `02-implementation-design-agent/skills/wiom-design-ui/components.md` | identical | `skills/wiom-design-ui/components.md` | DS reference used by visual-render and build-side readers. |
| `02-implementation-design-agent/skills/wiom-design-ui/tokens.md` | identical | `skills/wiom-design-ui/tokens.md` | DS reference used by visual-render and build-side readers. |
| `02-implementation-design-agent/skills/wiom-motion/SKILL.md` | identical | `skills/wiom-motion/SKILL.md` | I4 motion (LOCKED doctrine + §9 procedure). |

## 90 · Parked for later versions

| V1.0 path | Status | From V.0 | Why here |
|---|---|---|---|
| `90-later-versions/README.md` | new | — | Section guide. |
| `90-later-versions/on-hold/skills/wiom-ds-design-lens/BUILD_REPORT.md` | identical | `skills/wiom-ds-design-lens/BUILD_REPORT.md` | On hold since Sep 24 2026 (not wired). |
| `90-later-versions/on-hold/skills/wiom-ds-design-lens/README.md` | identical | `skills/wiom-ds-design-lens/README.md` | On hold since Sep 24 2026 (not wired). |
| `90-later-versions/on-hold/skills/wiom-ds-design-lens/build_lens.py` | identical | `skills/wiom-ds-design-lens/build_lens.py` | On hold since Sep 24 2026 (not wired). |
| `90-later-versions/on-hold/skills/wiom-ds-design-lens/skills/**` (29 files) | identical | `skills/wiom-ds-design-lens/skills/**` | On hold since Sep 24 2026 (not wired). |
| `90-later-versions/v2-figma/agents/figma-analyst.md` | identical | `agents/figma-analyst.md` | Parked for V2 (Figma). |
| `90-later-versions/v2-figma/skills/wiom-figma/SKILL.md` | identical | `skills/wiom-figma/SKILL.md` | Parked for V2 (Figma). |
| `90-later-versions/v2-figma/skills/wiom-figma/references/color-variables.md` | identical | `skills/wiom-figma/references/color-variables.md` | Parked for V2 (Figma). |
| `90-later-versions/v2-figma/skills/wiom-figma/references/json-spec-format.md` | identical | `skills/wiom-figma/references/json-spec-format.md` | Parked for V2 (Figma). |
| `90-later-versions/v2-figma/skills/wiom-figma/references/text-styles.md` | identical | `skills/wiom-figma/references/text-styles.md` | Parked for V2 (Figma). |
| `90-later-versions/v3-code/agents/ui-builder.md` | identical | `agents/ui-builder.md` | Parked for V3 (code, tech teams). |

## 99 · Reference (records, not procedure)

| V1.0 path | Status | From V.0 | Why here |
|---|---|---|---|
| `99-reference/README.md` | new | — | Records and precedent evidence — not procedure. |
| `99-reference/documents/ESCALATION_S0_MEASUREMENT_BRIEF.md` | identical | `documents/ESCALATION_S0_MEASUREMENT_BRIEF.md` | Records and precedent evidence — not procedure. |
| `99-reference/documents/INSIGHT_RELIABILITY_VS_SPEED.md` | identical | `documents/INSIGHT_RELIABILITY_VS_SPEED.md` | Records and precedent evidence — not procedure. |
| `99-reference/documents/builder-project-docs/ProblemsBrief.html` | identical | `documents/builder-documents/builder-project-docs/ProblemsBrief.html` | Records and precedent evidence — not procedure. |
| `99-reference/documents/builder-project-docs/README.md` | identical | `documents/builder-documents/builder-project-docs/README.md` | Records and precedent evidence — not procedure. |
| `99-reference/documents/builder-project-docs/renewal-success-backend-brief.md` | identical | `documents/builder-documents/builder-project-docs/renewal-success-backend-brief.md` | Records and precedent evidence — not procedure. |
| `99-reference/documents/superseded/design-philosophies-capture-aug31.txt` | identical | `doctrines/design-philosophies-capture-aug31.txt` | Moved out of the active rulebook: a near-copy of customer-adoption-doctrine.md, and a failed Google-Doc capture (sign-in page). |
| `99-reference/documents/superseded/wiom-company-context.md` | identical | `documents/builder-documents/context/wiom-company-context.md` | Moved out of the active rulebook: a near-copy of customer-adoption-doctrine.md, and a failed Google-Doc capture (sign-in page). |
| `99-reference/documents/wiom-design-lanes.html` | identical | `documents/wiom-design-lanes.html` | Records and precedent evidence — not procedure. |
| `99-reference/evidence/renewal-success-share/CODE_TRUTH_REPORT.md` | identical | `evidence/renewal-success-share/CODE_TRUTH_REPORT.md` | Records and precedent evidence — not procedure. |
| `99-reference/evidence/renewal-success-share/DESIGN_PACKAGE.md` | identical | `evidence/renewal-success-share/DESIGN_PACKAGE.md` | Records and precedent evidence — not procedure. |
| `99-reference/evidence/renewal-success-share/DESIGN_RUN_PLAN.md` | identical | `evidence/renewal-success-share/DESIGN_RUN_PLAN.md` | Records and precedent evidence — not procedure. |
| `99-reference/evidence/renewal-success-share/JOURNEY_MAP.md` | identical | `evidence/renewal-success-share/JOURNEY_MAP.md` | Records and precedent evidence — not procedure. |
| `99-reference/evidence/renewal-success-share/MEASUREMENT_SPEC.md` | identical | `evidence/renewal-success-share/MEASUREMENT_SPEC.md` | Records and precedent evidence — not procedure. |
| `99-reference/evidence/renewal-success-share/README.md` | identical | `evidence/renewal-success-share/README.md` | Records and precedent evidence — not procedure. |

## V.0 files not carried

| V.0 path | Why |
|---|---|
| `MANIFEST.md` | superseded by the V1.0 root MANIFEST.md (V.0 keeps its own) |
| `RUN_PROMPT.md` | superseded by the V1.0 RUN_PROMPT.md (V.0 keeps its own) |
| `documents/builder-documents/builder-project-docs/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md` | byte-identical duplicate of doctrines/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md → kept once at 00-shared/rulebook/escalation/ |
| `documents/builder-documents/builder-project-docs/ESCALATION_S0_MEASUREMENT_BRIEF.md` | byte-identical duplicate of documents/ESCALATION_S0_MEASUREMENT_BRIEF.md → kept once at 99-reference/documents/ |
| `documents/builder-documents/context/user-personas.md` | byte-identical duplicate of skills/persona-brief/references/customer-personas.md → kept once at 00-shared/rulebook/wiom-context/personas/customer-personas.md |
| `documents/builder-documents/context/wiom-terminology.md` | 0-byte placeholder; the terminology home is 00-shared/skills/wiom-design-ux/glossary.md |
| `skills/design-run/SKILL.md` | split: stage 0 → 01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md; stages 1–9 → 02-implementation-design-agent/skills/implementation-design-agent/SKILL.md |
| `.DS_Store` ×6 | macOS metadata |

## Path map — V.0 → V1.0

Governed files keep their V.0 wording, so they may cite V.0 paths. Resolve any such path here. `~/.claude/agents/<x>.md` and `~/.claude/skills/<x>/` in governed text mean the V1.0 homes below, not the machine's runtime copies (which are V.0).

| V.0 path | V1.0 path |
|---|---|
| `agents/attention-agent.md` | `02-implementation-design-agent/agents/attention-agent.md` |
| `agents/code-truth-agent.md` | `00-shared/agents/code-truth-agent.md` |
| `agents/comms-agent.md` | `02-implementation-design-agent/agents/comms-agent.md` |
| `agents/copy-agent.md` | `02-implementation-design-agent/agents/copy-agent.md` |
| `agents/design-qa-agent.md` | `02-implementation-design-agent/agents/design-qa-agent.md` |
| `agents/diagnosis-critic-agent.md` | `01-conceptual-design-agent/agents/diagnosis-critic-agent.md` |
| `agents/ds-steward-agent.md` | `02-implementation-design-agent/agents/ds-steward-agent.md` |
| `agents/figma-analyst.md` | `90-later-versions/v2-figma/agents/figma-analyst.md` |
| `agents/hierarchy-agent.md` | `02-implementation-design-agent/agents/hierarchy-agent.md` |
| `agents/insight-agent.md` | `01-conceptual-design-agent/agents/insight-agent.md` |
| `agents/journey-agent.md` | `02-implementation-design-agent/agents/journey-agent.md` |
| `agents/language-agent.md` | `02-implementation-design-agent/agents/language-agent.md` |
| `agents/measurement-agent.md` | `02-implementation-design-agent/agents/measurement-agent.md` |
| `agents/spec-author-agent.md` | `02-implementation-design-agent/agents/spec-author-agent.md` |
| `agents/ui-builder.md` | `90-later-versions/v3-code/agents/ui-builder.md` |
| `agents/ui-elements-agent.md` | `02-implementation-design-agent/agents/ui-elements-agent.md` |
| `agents/wioms-way.md` | `00-shared/agents/wioms-way.md` |
| `doctrines/DESIGN-STRATEGY.md` | `00-shared/rulebook/wiom-context/personas/DESIGN-STRATEGY.md` |
| `doctrines/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md` | `00-shared/rulebook/escalation/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md` |
| `doctrines/Unified_Attention_Framework_v1_5.md` | `00-shared/rulebook/attention/Unified_Attention_Framework_v1_5.md` |
| `doctrines/design-philosophies-capture-aug31.txt` | `99-reference/documents/superseded/design-philosophies-capture-aug31.txt` |
| `doctrines/escalation-doctrine-capture-aug31.txt` | `00-shared/rulebook/escalation/escalation-doctrine-capture-aug31.txt` |
| `doctrines/escalation-plan-v0.2-ladder-capture.txt` | `00-shared/rulebook/escalation/escalation-plan-v0.2-ladder-capture.txt` |
| `doctrines/attention-framework/` | `00-shared/rulebook/attention/attention-framework/` |
| `doctrines/csp-app-repo-docs/` | `00-shared/rulebook/attention/csp-app-repo-docs/` |
| `documents/ESCALATION_S0_MEASUREMENT_BRIEF.md` | `99-reference/documents/ESCALATION_S0_MEASUREMENT_BRIEF.md` |
| `documents/INSIGHT_RELIABILITY_VS_SPEED.md` | `99-reference/documents/INSIGHT_RELIABILITY_VS_SPEED.md` |
| `documents/wiom-design-lanes.html` | `99-reference/documents/wiom-design-lanes.html` |
| `documents/builder-documents/builder-project-docs/ProblemsBrief.html` | `99-reference/documents/builder-project-docs/ProblemsBrief.html` |
| `documents/builder-documents/builder-project-docs/README.md` | `99-reference/documents/builder-project-docs/README.md` |
| `documents/builder-documents/builder-project-docs/renewal-success-backend-brief.md` | `99-reference/documents/builder-project-docs/renewal-success-backend-brief.md` |
| `documents/builder-documents/context/csp-personas.md` | `00-shared/rulebook/wiom-context/personas/csp-personas.md` |
| `documents/builder-documents/context/technician-personas.md` | `00-shared/rulebook/wiom-context/personas/technician-personas.md` |
| `documents/builder-documents/context/wiom-company-context.md` | `99-reference/documents/superseded/wiom-company-context.md` |
| `evidence/renewal-success-share/` | `99-reference/evidence/renewal-success-share/` |
| `skills/persona-brief/SKILL.md` | `01-conceptual-design-agent/skills/persona-brief/SKILL.md` |
| `skills/persona-brief/references/customer-personas.md` | `00-shared/rulebook/wiom-context/personas/customer-personas.md` |
| `skills/problem-diagnosis/CHANGELOG.md` | `01-conceptual-design-agent/skills/problem-diagnosis/CHANGELOG.md` |
| `skills/problem-diagnosis/SKILL.md` | `01-conceptual-design-agent/skills/problem-diagnosis/SKILL.md` |
| `skills/problem-diagnosis/bankcheck.py` | `01-conceptual-design-agent/skills/problem-diagnosis/bankcheck.py` |
| `skills/problem-diagnosis/concept-format.md` | `01-conceptual-design-agent/skills/problem-diagnosis/concept-format.md` |
| `skills/problem-diagnosis/diagnosis-format.md` | `01-conceptual-design-agent/skills/problem-diagnosis/diagnosis-format.md` |
| `skills/problem-diagnosis/question-bank.md` | `01-conceptual-design-agent/skills/problem-diagnosis/question-bank.md` |
| `skills/problem-diagnosis/source/Wiom-Problem-Diagnosis-Template-v1606.md` | `01-conceptual-design-agent/skills/problem-diagnosis/source/Wiom-Problem-Diagnosis-Template-v1606.md` |
| `skills/wiom-design-system/` | `02-implementation-design-agent/skills/wiom-design-system/` |
| `skills/wiom-design-ui/SKILL.md` | `02-implementation-design-agent/skills/wiom-design-ui/SKILL.md` |
| `skills/wiom-design-ui/components.md` | `02-implementation-design-agent/skills/wiom-design-ui/components.md` |
| `skills/wiom-design-ui/tokens.md` | `02-implementation-design-agent/skills/wiom-design-ui/tokens.md` |
| `skills/wiom-design-ux/SKILL.md` | `00-shared/skills/wiom-design-ux/SKILL.md` |
| `skills/wiom-design-ux/customer-adoption-doctrine.md` | `00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md` |
| `skills/wiom-design-ux/design-rules.md` | `00-shared/skills/wiom-design-ux/design-rules.md` |
| `skills/wiom-design-ux/glossary.md` | `00-shared/skills/wiom-design-ux/glossary.md` |
| `skills/wiom-design-ux/workflow-funnel-doctrine.md` | `00-shared/skills/wiom-design-ux/workflow-funnel-doctrine.md` |
| `skills/wiom-design-ux/workflow-inventory-profiles.json` | `00-shared/skills/wiom-design-ux/workflow-inventory-profiles.json` |
| `skills/wiom-design-ux/workflow-inventory.md` | `00-shared/skills/wiom-design-ux/workflow-inventory.md` |
| `skills/wiom-design-ux/writing-playbook.md` | `00-shared/skills/wiom-design-ux/writing-playbook.md` |
| `skills/wiom-ds-design-lens/` | `90-later-versions/on-hold/skills/wiom-ds-design-lens/` |
| `skills/wiom-figma/SKILL.md` | `90-later-versions/v2-figma/skills/wiom-figma/SKILL.md` |
| `skills/wiom-figma/references/color-variables.md` | `90-later-versions/v2-figma/skills/wiom-figma/references/color-variables.md` |
| `skills/wiom-figma/references/json-spec-format.md` | `90-later-versions/v2-figma/skills/wiom-figma/references/json-spec-format.md` |
| `skills/wiom-figma/references/text-styles.md` | `90-later-versions/v2-figma/skills/wiom-figma/references/text-styles.md` |
| `skills/wiom-motion/SKILL.md` | `02-implementation-design-agent/skills/wiom-motion/SKILL.md` |

---
Totals: 180 files — 126 identical · 18 adapted · 17 snapshot · 19 new. V.0 had 158 files (145 carried, 13 not carried).
