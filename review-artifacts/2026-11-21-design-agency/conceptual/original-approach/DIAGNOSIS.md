# Diagnosis — unclear installation completion
Status: ADAPTED SYNTHETIC BRIEF v1 — accepted scenario, not production diagnosis
Decider: Satya
Bank: v1.0, 2026-09-24
Conditions: actor-choice=true; stuck=true; state-claim=true; tickets=false; visibility=unknown; multi-actor=unknown; irreversible=possible, not established.

## §0 Request
Full verbatim synthetic brief is preserved in ROUTING.md §0. No prescribed UI solution. Scope: conceptual comparison only.

## §A Answer provenance
D0.1: no prescribed solution (brief). D0.2: Satya, conceptual only (operator relay of user).
D1.1/D1.2: stipulated slow-network case after Complete; no field observations, prevalence, geography, app version or cause measurement supplied.
D1.4/D5.1: help CSP finish confidently while preserving correct installation record (brief).
D2.1: CSP (brief). D2.2: network condition is the test segment; owner/admin role unknown. D2.3–D2.5: prevalence, verbatim field speech and emotions not supplied.
D3.1–D3.3: no observed root-cause chain supplied; hypotheses below are analyst reasoning for this synthetic case. D3.4: affected actor CSP; required service/app behavior investigation pending. No incentive or character diagnosis.
D3.6: backend truth fixed by brief; actual endpoint, durable record and status contract unknown.
D4.1–D4.4: reframe below is analyst synthesis under approved synthetic exercise, not individual owner answers.
D5.3: functional job below paraphrases desired outcome; emotional confidence from brief; social job not established. D5.4–D5.6: measurement proposals below, no agreed numerical baseline/benchmark/target.
D6.1/D6.4/D6.5: conceptual only; boundaries from brief. D6.2/D6.3/D6.6–D6.9: implementation owners, past attempts, release constraints, recovery channels and access restrictions unverified.
No unanswered question is labelled owner UNKNOWN or WAIVED: no individual interview occurred.

## §S1 Problem Reframe Summary
The CSP is trying to finish installation, but after tapping Complete cannot tell whether completion was recorded or another action is needed while the network is slow. The immediate knowledge gap is stipulated; its technical cause is not known. Candidate causes include request not delivered, server still working, or acknowledgement lost after a successful write. Validate by comparing authoritative completion records and request traces with visible app behavior during delayed, dropped and reopened sessions. This is a synthetic case, not a production defect claim.

## §S2 JTBD
| Type | JTBD statement |
|---|---|
| Functional | When I finish an installation and confirmation is delayed, I want to know its actual status and what I need to do next, so I can finish without creating an incorrect record. |
| Emotional | When completion confirmation is delayed, I want confidence in what is known and what remains uncertain, so I can proceed without guessing. |
| Social | N/A — no separate social job established in the supplied brief; no invented embarrassment claim. |

## §S3 Success
Proposed impact measure `correct_completion_with_clear_next_action`: among all assigned delayed-response test cases, proportion ending with a correct authoritative record and the CSP independently taking the appropriate next action for the actual state. Unknown/unresolved cases remain in the denominator. Baseline, numerical target and industry/past-performance benchmarks absent. This is a measurement proposal, not an owner-confirmed canonical metric.
Guardrails: zero success claims without authoritative completion; no duplicate completion side effects; no unnecessary calls, push or escalation; no disruption of restoration/other task priority; preserve role permissions and current lifecycle.

## §S4 How sure we are
Only the hypothetical scenario and boundaries are supplied evidence. No runtime or research exists in this trial. Alternative technical explanations remain open; nothing claims a measured business or behavior outcome.

## §RC Hypotheses, not confirmed production root causes
RC-A.1: stipulated gap between a completion attempt and knowledge of its authoritative outcome.
RC-A.2: [ASSUMPTION] user retry/re-entry can lose continuity with the original attempt; must be checked, not asserted as existing bug.
RC-A.3: [ASSUMPTION] a long-running completion command may outlive its response channel; actual server processing duration and durability unknown.

## §U Unknowns
U1 endpoint/commit semantics; U2 read-after-write consistency; U3 duplicate protection and side effects; U4 authorization and concurrent clients; U5 app process persistence/reopen; U6 current state naming and terminal authority; U7 real user interpretation; U8 existing recovery/help owner; U9 prevalence, baselines, thresholds and production instrumentation.

## §G Gate log
ADAPTED procedural routing and diagnosis approval reused from Satya: “Reuse my approval for procedural gates”. No fresh interview, routing critic PASS or diagnosis critic PASS claimed. No CONCEPT CONFIRMED; no implementation authority.
