# Independent verification

The Mission Agent is accountable for the result. A separate verifier challenges it. The verifier
does not author the implementation it approves. Use an independent agent/session or a qualified
reviewer with the mission inputs and raw artifacts. If the environment cannot provide one,
complete useful self-checks and label the endpoint **independent review pending**.

Read the agent contract at `v1/agents/verifier.md`. Provide the brief, source/authority record,
actual design and code diff, test/runtime evidence and relevant unchanged interfaces. Do not
coach the verifier toward PASS or withhold inconvenient evidence. A review at concept cannot
certify code written later. Author and reviewer identifiers and the reviewed snapshot are recorded.

## Review questions

| Check | Evidence |
|---|---|
| Objective, outcome and mechanism | Are objective, problem, desired outcome, measures and boundary values distinct and sufficient? Does the local outcome serve the governing objective? Reject improvement that sacrifices it; uncertainty is not success. Are alternatives and assumptions honest? |
| Delegation and escalation | Required competence, information, permissions, proof and accountability preserved; routine execution works without default escalation; necessary help remains reachable |
| Foundation and person | PayG/model fit, relevant persona needs, emotional/social implications, CSP constraints and app rationale |
| Governance | Every applicable B01–B10 test; named source and scope; no invented policy or approvals |
| Existing system | Real existing workflow/message/renderer inventory; reuse and impact on neighbouring flows |
| Architecture | State/decision owners, tier, real contracts, backward compatibility and cache/pending behaviour |
| Design execution | Complete relevant states, meaningful copy, accessibility, component fit and actual experience |
| Implementation | Changed code/config at exact snapshot, tests and runtime evidence; untested dependencies visible |
| Outcome learning | Baseline, cohort, denominator, window, guardrails; instrumented versus actually observed distinguished |

Trigger specialist checks from the change, not from the presence of an output file. A notification
change with no attention review is a missing required check. An applicable check cannot become
N/A because the agent skipped it. N/A requires an independent reason.

## Verdicts

- **PASS:** adequate evidence for the requested endpoint; no unresolved blocking finding.
- **REWORK:** identified defects the Mission Agent can repair within authority.
- **BLOCKED:** material evidence, access or boundary decision is missing; name what resolves it.

Each finding includes severity, requirement/source, evidence, consequence and repair/decision
needed. Blocking means boundary violation, functional failure or materially unsupported readiness.
Presentation preferences are not release blockers. Do not claim all-system non-regression.

For code endpoints, automated checks and runtime/contract evidence complement judgment. The
helper `check` rejects missing/stale evidence and inconsistent claims, but cannot prove the
reviewer's honesty or a test's adequacy. Do not mistake helper PASS for independent judgment.

## Release and observation

Release needs verified implementation plus a recorded authorization with owner, environment,
scope and rollback. Shipping is not the success metric. `release` as an endpoint completes after
the agreed outcome window is evaluated; inconclusive results must be explicit. Before that,
report release complete / measurement pending. If the user requested implementation only,
do not force deployment or business outcome observation as a condition for completing that request.
