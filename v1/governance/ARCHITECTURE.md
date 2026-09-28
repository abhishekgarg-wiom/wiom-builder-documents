# Backend authority, reusable app rendering

Read the repository's `skills/code-generation/app-skills/ARCHITECTURE_CONTEXT.md` and the
actual target-repo contracts. This V1 adapter resolves routing; it does not define a new wire API.

## Classify before designing screens

| Tier | Nature | Expected change |
|---|---|---|
| 1 | Calibrate a parameter without changing the kind of truth or mechanism | Authorized server configuration; validate effects and rollback |
| 2 | Add/amend schema-backed state, data, permitted actions or existing surface behaviour | Backend/schema change; demonstrate supported clients can render it |
| 3 | A genuinely new interaction that existing renderers cannot express | Client capability plus needed backend contract; make dynamic parts reusable |

Do not infer Tier 3 from “new feature,” Figma screens or a PRD. Tier classification describes
implementation; it is not approval. A server-only pricing or entitlement change may carry much
more business risk than a new visual component.

## Ownership

Backend/OS: business state and authorized transitions; task eligibility and permissions;
queue order; monetary obligations; priority/escalation; policy configuration.
App: render cached schema/data, show allowed actions, capture user intent, submit it, provide
presentation feedback and preserve work. No local scoring, reordering or inferred success.

Use generic task renderers; data-driven assurance chips and wallet rows; server-supplied
business labels/thresholds/display rules. Static presentation resources and design-system
tokens follow the current contract. Do not mistake an old example with literal strings or
hex colours for permission to hardcode dynamic policy.

Optimistic UI and offline queues are permitted only within the actual contract. Pending is
not confirmed. Specify rejection, conflict, stale schema, retry, idempotency and reconciliation.
Unknown backend values must not silently become a known business state. Backend deadlines may
be displayed locally; the app cannot decide new escalation eligibility from its own timer.

## Implementation proof

- Identify current API/schema and authoritative writers from code at a recorded commit.
- Demonstrate new state/action renders on supported versions, or declare a real compatibility limit.
- Check no local task sort, per-task-type workflow engine or client eligibility computation was added.
- Exercise stale/offline/retry and unauthorized-action cases; inspect actual app output.
- Preserve cache-first performance and payload constraints; use current target-repo budgets.

The local legacy `android-rendering` skill was inspected but is not bundled as production
authority because its API example is explicitly DRAFT. Use the actual repository's renderer
and schema contracts. If absent, specify a proposed contract and get the appropriate technical
decision; do not claim a referenced skill or endpoint exists.
