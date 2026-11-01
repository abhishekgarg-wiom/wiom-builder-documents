# Conflict log

Purpose: retain the conflict, decision and useful reasoning so future changes do not recreate the same handoff. This is the decision history; [boundaries/INTERPRETATION.md](boundaries/INTERPRETATION.md) is the current adapter/domain routing table.

## Owner decision recorded in this conversation

| ID | Conflict | Decision and scope | Authority | Status / validation |
|---|---|---|---|---|
| CL-001 | PM-only facts and section approvals versus agent investigation | Agent investigates authorised evidence, labels uncertainty and owns progress; people accept priority/problem and genuine boundary decisions. Retain actor impact and causal challenge | Satya's explicit direction in this conversation: agent ownership within guardrails wins | Resolved as policy for parallel V1; adapters A1/A6. Behaviour probes not yet run |
| CL-002 | Department/stage handoffs, immutable artifacts and terminal PRD versus continuous ownership | Same Mission Agent carries concept, implementation, release preparation and learning; independent review remains. Retain ACs, alternatives and rationale | Same owner direction | Resolved as policy; A2/A3/A7. Original workflows preserved for explicit legacy runs |
| CL-003 | A later skill or maintenance edit could silently restore those gates | Governing principle is mandatory at entry/resume and source review. Process conflicts are logged and adapted; new constraints need a protected objective and proper authority | Same owner direction | Governing document, PR checklist and CI configuration added locally; remote enforcement not configured |
| CL-004 | “Agent owns the journey” could be misread as permission to change OS, money or production | Agency operates inside explicit guardrails; unresolved domain authority gets a scoped decision, not a blanket halt or invented policy | Owner's explicit guardrail qualification and existing V1 authority | Existing domain issues remain open in boundaries/INTERPRETATION.md; no production mandate inferred |

These rows record decisions, not proof of successful agent behaviour. Dates of later entries must come from the actual decision, not inferred source timestamps.

## Existing adaptations retained

A4 (versioned terminology) and A5 (lint is not causal proof) remain documented in the context register. The current ownership instruction does not independently approve new domain policy. D1–D6 route to the original organisation decision register; they have not been resolved by changing the workflow.

## Add a conflict

Use a new CL identifier and record: discovery date; source paths and revisions; conflicting instructions; affected mission/stage; process or domain classification; governing guardrail; decision and retained reasoning; owner/authority; scope; status; affected files; evidence/probe result; and follow-up owner if unresolved.

Statuses: OPEN, RESOLVED-POLICY, VERIFIED-IN-USE, SUPERSEDED. Policy resolution and observed behaviour are different. A repeated resolved conflict should trigger a source or routing repair, not another request for the same human decision. Do not copy customer data, secrets or private chats here.

## Simplification accepted by the owner

| ID | Conflict | Decision / authority | Validation status |
|---|---|---|---|
| CL-005 | New scaffold itself prescribed three records, ordered stages and guide-reading steps | Owner accepted simplification: objective, boundaries and evidence bind; route/method/record format are optional. Rewrote entry point and all seven stage guides | Local checks and bounded author-run walkthroughs in evaluations/SIMPLIFICATION_RESULTS.md; independent behavioural evaluation pending |
| CL-006 | Exact-format requests or linked skills could restore legacy approvals/handoffs | Requesting a format does not select a legacy workflow. Transitive source instructions are classified by purpose; actual permissions and domain constraints remain | Catalogue and instruction audit updated; original sources preserved |
| CL-007 | Technical detail might be discarded merely for sounding prescriptive | Platform security, compatibility and backend invariants may be genuine boundaries; verify their authority/scope rather than blindly copying pinned versions or deleting them | Recorded in instruction audit; actual platform-policy currency remains mission-specific |

## Pilot-readiness cleanup

| ID | Conflict | Disposition | Evidence |
|---|---|---|---|
| CL-008 | Flexible record policy versus helper requiring three files | Helper creates one record and accepts custom record names; optional design/verification templates remain | 15 helper tests and CLI resume smoke, 30 September 2026 |
| CL-009 | Unrelated legacy changes could block new missions via whole-library hash gate | Package CI and mission dependencies separated; mission locks core + selected sources; no global admission check | Unrelated-drift, tracked-drift/deletion, track and CLI tests |
| CL-010 | Repeated governing instructions and placeholder access map | Single process contract in AGENTS; old principle path redirects; actual read-only repo discovery recorded | Readiness tracker and systems/REPOSITORIES.md; runtime/authority still unverified |

## CL011 — Explicit problem-definition rollout, 8 October 2026

Owner direction now authorises a standalone intake mode: investigate concerns and solution-biased requests within a human mandate; user reviews/submits; Dhruv, Manas or Satya approves before conceptual design. This is a scoped exception to accepted-problem entry and no routine stage gates, not a restoration of per-field confirmation or autonomous V2/V3 prioritisation. Objective is useful problem selection and designer direction; the brief is the expected output. Optional methods stay optional; Meadows labels never become grades. [Mode mandate](problem-definition/AGENT.md) and [review standard](problem-definition/REVIEW.md) govern. Existing missions remain intact. Gates informed analysis only; no Gates dependency or migration.

## CL013 — Problem-definition output must prove the problem, 28 October 2026

Conflict: CL-005 and AGENTS.md (format and number of records are the agent's choice; no mandatory forms; no compulsory interview) against early use of the problem-definition mode. Briefs restated proposed solutions as problems. They also left problem size, alternatives and trade-offs unclear, and their structure varied from user to user (reviewer findings on a pilot brief, October 2026). Decision, by Dhruv's direction in this conversation: for the problem-definition mode only, the brief follows a fixed section order with a required Proof section, and the mandate's readiness conditions (framing tests, outcome anchor, sizing of what works and what fails, recommendation) are required output criteria. Sizing may be qualitative when it is labelled. Method, interview order and tools remain the agent's choice; no new approval gate is added; the human still decides priority and approves the brief. Rubric Q1–Q9 are kept, and Q10 and Q11 are added. Affected: [AGENT.md](problem-definition/AGENT.md), [BRIEF_TEMPLATE.md](problem-definition/BRIEF_TEMPLATE.md), [REVIEW.md](problem-definition/REVIEW.md), [builder.json](problem-definition/builder.json). Validation: comparative evaluation recorded in [results](evaluations/RESULTS.md).

## CL012 — Main context integration and Stage 2, 22 October 2026

Main's context index now governs domain routing and precedence, including OS specs and workflow folders; removed the obsolete foundation warning against index routing. Procedural agency does not override OS rules. USING-WORKFLOW-CONTEXT's three-option quota is adapted to meaningful alternatives, preserving upstream/removal reasoning and Q1–Q10 coverage. Design/skill libraries are accessible as scoped knowledge, not competing orchestrators. Builder manifests exclude evaluator, archive and maintainer paths. The interdependence tier remains explicitly incomplete; no invented map. Stage 2 starts from an approved brief and ends at independently reviewed concept; execution/release remain separate authority.
