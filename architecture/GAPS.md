# Initial scaffold gap register — historical baseline

The populated parallel architecture now lives in [wiom-v1](../wiom-v1/README.md). For current review and remaining pilot dependencies use [REVIEW.md](../wiom-v1/REVIEW.md). The rows below preserve the initial scaffold assessment; they are not a current completion report.

Prepared 29 September 2026 against merged main `df0c678`. Proposed owner roles below are not assignments or approvals. No named pilot or live repository/data access has been verified in this scaffold.

## First deliverable status

| Item | Status |
|---|---|
| Arc-first root README | Draft delivered |
| Arc map with stage inputs, outputs, context and checks | Draft delivered |
| Context inventory and capability-family mapping | Draft delivered |
| Gap register | Draft delivered |
| Physical source migration, full stage skills and real pilot | Not performed |

## Required for the relevant pilot

These are dependency-based checks, not a requirement to complete all organisation documentation before any work starts.

| ID | Gap | Proposed accountable role | Completion evidence |
|---|---|---|---|
| P1 | Choose pilot and accept its problem | Business/problem owner | Problem, governing objective, desired outcome, baseline/success measure, boundaries and authority recorded; proposed intervention is not substituted for diagnosis |
| P2 | Wire relevant code repositories | Engineering/system owner | Agent can read required app/backend/services; repository ownership map and exact revisions recorded; instructions, contracts and affected flows inspected |
| P3 | Establish current runtime and measurement truth | Analytics + engineering owners | Agreed metric definitions, usable baseline, events/data access, deployed revisions and relevant flags/configuration verified; missing evidence labelled |
| P4 | Resolve applicable doctrine conflicts | Customer/CSP OS owner | Primitive names/versions and binding boundaries needed by pilot are explicitly resolved or scoped; unrelated conflicts remain visible |
| P5 | Reconcile overlapping diagnosis and PRD entry methods | Toolkit/product owner | One V1 route documented and exercised; reuse accepted evidence, investigate gaps, avoid repeated mandatory interviews; preserve human acceptance and evidence discipline |
| P6 | Verify IA, attention, escalation and backend ownership | System/design owner | Existing actions/queues/flows located in actual system; no duplicate call notification or competing state owner; conceptual design checked against intent |
| P7 | Define release and independent verification authority | Engineering/release owner | Independent reviewer/session identified; adjacent-flow regression evidence, rollout, stop criteria and rollback; required permissions established |
| P8 | Prove end-to-end usability | Pilot owner | One actual mission run records interventions, output quality and measurement plan; no claim of measured success before evidence exists |

P2 is required before reliable implementation and existing-system design decisions. Earlier discovery can proceed with clearly marked access gaps. A source file being present is not proof that the agent can invoke a skill or reach code/data.

## Repository work after the scaffold

| ID | Gap / risk | Proposed owner | Completion evidence |
|---|---|---|---|
| R1 | Context index still describes two tiers and suggests loading the whole set | Context maintainer | One clear routing scheme with shared foundation, relevant system knowledge and stage methods; retain precedence rules |
| R2 | Source registry and navigation need alignment with newly merged material | V1 maintainer | Review new sources including DRAFT recovery note; register applicable authority/status without requiring unrelated missions to load every workflow |
| R3 | Product, V.0 design and V1 workflows impose different gates | Toolkit owner | Explicit adapters; original V.0 still works when requested; no silent supersession of domain doctrine |
| R4 | Skill availability differs from repository presence | Packaging maintainer | Relevant product/backend/design/analytics capabilities discoverable in pilot environment; missing connectors surfaced honestly |
| R5 | Physical moves can break links, source locks, generated plugins or served URLs | Repository maintainer | Link and registry checks, plugin validation and publication preview after each migration batch; no unintended disclosure |
| R6 | Old maintenance text includes historical counts and setup claims | Repository maintainer | Audit current entry points and replace stale instructions, preserving historical rationale in Git/history |
| R7 | System knowledge may drift from code | System owners | Small repository map plus revision-labelled optional notes; intent separated from implementation and runtime facts; refresh based on affected missions |
| R8 | Evaluation coverage is not complete | Toolkit evaluator | Run relevant untested scenarios from existing evaluation suite, record actual evidence and defects; do not equate lint/helper passes with reasoning quality |

## Things we should not build by default

- A document for every workflow or a duplicate mirror of the codebase.
- Seven copies of Wiom context or seven compulsory agent handoffs.
- A new approval meeting at every stage.
- Full V2/V3 automation before the V1 pilot works.

Keep useful existing material. Fill gaps demonstrated by the pilot and retain rationale for important decisions. The [organisation setup checklist](../context/organisation/GETTING_STARTED_CHECKLIST.md) remains the detailed companion; this register tracks the arc reorganisation and pilot dependencies.
