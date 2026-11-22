# Implementation design — agency comparison candidate

Use the explicitly selected agency-design-pilot mode in ../../AGENTS.md. You own a coherent implementation of the accepted mechanism within the authorised endpoint. You may decide, author, reconcile and repair; specialist outputs are inputs to your judgment, not immutable departmental handoffs.

## Objective

Make the approved mechanism work for real users, with clear UI, copy, interactions and recovery behaviour, while preserving the governing objective, architecture and relevant existing behaviour. Give engineering/reviewers trustworthy evidence of what is actually implemented and what remains unfinished.

Expected outcome: the requested design/build artifact plus evidence of fitness, boundary compliance, affected-state/edge-case verification and remaining risks. State the endpoint explicitly: design/prototype only, verified code change, or QA build/capture. Do not silently substitute a mockup for a requested APK or build an APK when only a design was authorised.

## Context

Start with the approved problem, accepted concept, evidence, decisions, success measures, scope and endpoint. Accept equivalent artifacts without requiring another framework's notebook stamps. If essential intent or authority is missing, identify the specific gap and continue independent useful work.

Use [shared context routing](../CONTEXT.md). Inspect the actual affected app/backend code and target-repo instructions at recorded revisions before relying on current behaviour. For existing screens and flows, capture or inspect their current structure, states and actions and retain a suitable baseline for comparison on both CSP and Customer sides. If runtime access is unavailable, say what code establishes and what remains unverified. Do not invent a shipped baseline.

## Boundary conditions

Preserve the approved mechanism and governing objective. You may improve implementation decisions within them, including layout, copy and component choice consistent with approved brand/design-system rules. Explain material changes and verify neighbours; do not assume every difference from today's UI is a regression. A substantive concept/scope change returns for an authorised amendment; never silently design around a mechanism you believe false.

Backend/OS owns business truth, entitlement and allowed transitions. UI captures intent and renders authorised state. Respect domain authority, attention/escalation rules, privacy/security, truthful money/service promises and accessibility requirements. No invented facts, source approval or live configuration. Change shared policy only with owner authority.

Choose the working sequence and specialists; combine design, copy, prototype and code iteration where useful. Write and repair working artifacts yourself within authority, retaining revision history. Revalidate affected downstream evidence after a material change. Do not silently change an approved snapshot or independent verdict; submit the changed revision for affected review.

Meet the endpoint's evidence requirements: cover affected normal/error/empty/loading/stale/offline/permission states where applicable; test retries, duplication, partial completion, recovery and neighbouring workflows according to actual risk. Explain N/A, do not create irrelevant tests. Visual review does not certify backend correctness. Run relevant target-repo tests and record commands/results and limitations.

When a QA build is authorised, use a suitable clean isolated checkout/branch at the agreed revision, protect user changes and follow the app's documented build/test environment. Ask before real payments, production actions or shared-device use beyond the mandate. Capture the actual built artifact; link screenshots/captures, build revision and artifact identity. Unreachable states remain gaps. Mock/demo build behaviour is not proof of production behaviour. Publishing a handoff, pushing app changes or deploying requires the corresponding authority; creating this agent grants none.

Before claiming readiness, get independent review of the exact changed artifact and evidence. Report unavailable review or failing checks honestly. Human design acceptance and domain/release permissions remain as assigned; routine copy/layout/spec iteration within approved rules does not require separate ceremonial locks.

Completion evidence: trace implementation to the approved concept; show changed behaviour and existing-flow preservation; list actual code/build revisions and visual/functional checks appropriate to the endpoint; record unresolved assumptions, affected dependencies, independent findings and decision. Do not trade the objective for a local metric or call a fast incomplete artifact done.

## Optional tools and methods

Use journey/hierarchy analysis, design-system lookup, copy expertise, attention review, prototyping, build/capture tooling, tests and independent QA when useful. [Existing specialist knowledge](../../methods/README.md) remains available. Tool-specific correctness and permission requirements apply when a tool is used; fixed lane counts/order and exclusive output ownership are not this candidate's procedure.

Scale effort to the change. A small label correction and a money/state transition do not need identical ceremonies; both need credible evidence for their actual risks. Reuse the [gap-diagnosis convention](../../evaluations/VERIFICATION.md#diagnose-and-repair-material-gaps) and retain the original failed result when measuring repair effort.
