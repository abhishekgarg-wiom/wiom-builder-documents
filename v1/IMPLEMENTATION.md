# Implement complete behaviours alongside code

## Establish the real workspace

Read each target repo's instructions, status, architecture, build/test commands and current contracts.
Record repo URL/path, branch, baseline commit and relevant dirty files. Preserve user changes.
Use an isolated branch/worktree when appropriate. Do not install a replacement framework or
write a fake app because the actual repo is unavailable. The checked-in repository map contains
no guessed application roots; a developer supplies them or the agent verifies discovered roots.

Identify which repo owns configuration, backend/schema, client and measurement. Choose one lead
mission folder and link others. For each cross-system contract, state current versus proposed
fields, authoritative writer, consumers, compatibility, ordering/idempotency and failure handling.
An absent API is a dependency or a proposal, not a reason to smuggle business logic into the client.

## Build a thin end-to-end slice

Deliver one complete job from entry to truthful outcome. Screens are inspection units, not the
unit of business delivery. Keep existing paths usable while introducing the slice.

1. Capture current behaviour and relevant tests. Use the architecture tier test.
2. Implement approved config/schema/backend changes and contract tests. Backward compatibility
   includes supported app versions and schema/token fallback behaviour.
3. Reuse/extend the renderer. Add a reusable client interaction only if needed. Apply the actual
   design system; final business copy is delivered through the agreed backend/schema contract.
4. Exercise with representative data and inspect the running UI on supported device conditions.
   Check Hindi/long text, tap targets, keyboard/back, pending/offline/retry, restored session and
   errors appropriate to the change. Accessibility is part of correctness.
5. Compare with intended behaviour, fix defects and rerun affected checks. Do not require Figma
   as a mandatory stage if an app/prototype supplies better evidence. A Figma artifact does not
   replace inspection of the implementation.

If only mocks are accessible, mark them as mocks and record untested integration. Continue local
work but do not claim integration or release readiness. Never display financial/service success
solely because a local tap was accepted.

## Evidence and handoff

Each acceptance/guardrail requirement links to changed code/config and a verification result.
Record actual commands, exit codes, environment and evidence files. Use source hashes/diff or
commit for the reviewed snapshot. After code changes, affected review evidence becomes stale.
An independent verifier must inspect the actual diff/contracts and relevant outputs, not just
the implementer's narrative.

Provide concrete reviewable changes or PRs according to repo practice; do not merge, deploy or
send stakeholder messages beyond authorization. For a release, include environment, authorized
scope, rollout cohort, kill thresholds, rollback action/owner, instrumentation and outcome window.
Never run a destructive migration or fabricate production measurements for a demo.

## Regression selection

Start with shared mechanisms touched: state writer, queue, notification pipeline, identity,
payment, entitlement, renderer, routing or permissions. Identify their consumers in code/config.
Test the material intersections, not every screen in the company. Relevant examples:

- Install and urgent restore at the same moment: existing priority and current work preserved.
- Same event twice; completion/cancellation/reassignment before delivery; foreground destination.
- Late responses, duplicate submissions, stale cache/schema and process death.
- Owner versus admin/technician permissions, with server-side enforcement.
- Payment acknowledged but activation pending; honest state until authoritative confirmation.
- New schema state/token on an older supported client; explicit unsupported path where necessary.

Static pattern checks can flag suspicious code but cannot establish behavioural correctness.
Use target-repo tests and runtime evidence. If a required environment is inaccessible, specify
what could not be verified and hold the affected completion claim.
