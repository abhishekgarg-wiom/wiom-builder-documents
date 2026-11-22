# JTBD Proof — unclear installation completion · Concept B — Server owns a durable completion job
Proves: SOLUTION_CONCEPT_B.md · DRAFT v1.r2
Built on: DIAGNOSIS.md v1, ADAPTED procedural approval 2026-11-21
Persona: PERSONA_BRIEF.md 2026-11-21
Written: 2026-11-21 11:23
proofcheck: PASS 2026-11-21 11:23

## §0 Proof receipt
| JTBD | Verdict | Conditions failing today | Links on assumption | Weakest link |
|---|---|---|---|---|
| J-F | PROVEN ON ASSUMPTIONS | 2 of 2 | 2 | MT-F.1 capability and response unverified |
| J-E | PROVEN ON ASSUMPTIONS | 1 of 1 | 1 | MT-E.1 confidence from truthful uncertainty untested |
| J-S | N/A — diagnosis: no separate social job established | — | — | — |

- **Systems paradigm:** SP-0 Direct fix — synthetic latency symptom alone does not establish any of the table's stronger failure signatures.
- **Enters at:** #10 stock-and-flow structure (#8 balancing loops) · loop move: restores B1
- **Push or pull:** pull (S-4)
- **Manual effort:** uncertain baseline; no invented support call reduction (S-5)
- **Overall:** PROVEN ON ASSUMPTIONS
- **Weakest link:** MT-F.1 — current contracts and independent next-action behavior unknown; validate contracts then controlled scenarios.

## §1 The system today
### 1.1 System elements
| Element | Kind | What it is here | Rests on |
|---|---|---|---|
| CSP | actor | initiates completion | D2.1 · E-1 |
| Uncertain completions | stock | attempts whose outcome CSP cannot know | D1.1 · E-1 |
| Backend outcome | information | authoritative completion record, exact contract unknown | D3.6 · E-8 |
| Delayed response | delay | network is slow in stipulated case | D1.2 · E-1 |
| Correct record | goal | no premature success or duplicate record | D6.5 · E-1 |

### 1.2 Causal-loop chart (as-is)
```mermaid
flowchart LR
 U[Uncertain completion] -->|+| N[Need to establish outcome]
 N -->|+| A[Attempt to learn result]
 A -.-> F[/Feedback missing RC-A.1/]
 F -.->|missing link| U
 B1((B1 outcome knowledge resolves uncertainty))
 classDef fail fill:#fde2e2,stroke:#c0392b;
 class F fail;
```
### 1.3 Manual-effort locator
Who absorbs the difference by hand today: unknown — brief supplies uncertainty, no retry/call/support behavior; no measured manual effort claimed (D3.5, E-1).

## §2 Systems paradigm
| Failure signature (10-Wiom-Systems-Thinking §2 row) | Code | Shown by | Mechanism it explains |
|---|---|---|---|
| none of the rows established by the synthetic evidence | SP-0 | D1.1, RC-A.1 · E-1 | direct repair of outcome knowledge; do not invent incentive failure or oscillation |

- **Concept enters at:** "#10 stock-and-flow structure (#8 balancing loops)" — SOLUTION_CONCEPT_B.md §L, leverage-point cell, quoted
- **Loop move:** restores B1
- **Match:** MISMATCH — E-1 provides an information gap, not a proven systems signature; E-8 leaves infrastructure unknown. The named lever locates the proposed mechanism, while SP-0 avoids claiming unobserved behavior. Direct causal chain remains testable.

| Point | Its "Fails when" (10-Wiom-Systems-Thinking §4) | Holds here? | Evidence |
|---|---|---|---|
| #10 stock-and-flow structure | structure already exists and rebuilding is unnecessary | unknown — existing durable job infrastructure not supplied | E-8 |
| #8 balancing loops | loop removed rather than weakened | unknown — executor and retry semantics not supplied | E-8 |

## §3 Proof per JTBD
### J-F · Functional
> "When I finish an installation and confirmation is delayed, I want to know its actual status and what I need to do next, so I can finish without creating an incorrect record."

**Done when:** CSP chooses the next action appropriate to the actual backend situation, and completion is recorded correctly once or remains truthfully unresolved with permitted recovery.

| MT | Must be true | Today | Change | Response | Outcome | Falsifier | Sensor |
|---|---|---|---|---|---|---|---|
| MT-F.1 | action: CSP can distinguish known outcome from uncertainty and take correct next step | fails — RC-A.1 D1.1 ASSUMPTION synthetic stipulation | CE-3 · restores B1 at #10 stock-and-flow structure (#8 balancing loops) · NEW concept §K K4 | CSP follows actual pending/completed/rejected condition without guessing · ASSUMPTION | action | CSP treats pending as complete or repeats independent completion | correct first independent next-action share in controlled unresolved cases · first study session · research owner to assign |
| MT-F.2 | benefit: interruption or repeat does not create incorrect record or lose unresolved responsibility | fails — RC-A.2 D3.6 ASSUMPTION capability unknown, not observed defect | CE-1, CE-2, CE-3, CE-4 · restores B1 at #10 stock-and-flow structure (#8 balancing loops) · NEW concept §K K4 | CSP resumes same authorized task without independent duplicate action · ASSUMPTION | benefit | duplicate plan/account/entitlement/payout/message, consumed code attempt on read, lost attempt, stale completion or unauthorized mutation | end-of-case authoritative record audit and unresolved-case follow-up · each controlled case · engineering owner to assign |

**Verdict:** PROVEN ON ASSUMPTIONS — new required contracts, MT-F.1 and MT-F.2 responses require validation (§6).

### J-E · Emotional
> "When completion confirmation is delayed, I want confidence in what is known and what remains uncertain, so I can proceed without guessing."

**Done when:** CSP can accurately explain whether completion is known and act accordingly without unsupported confidence.

| MT | Must be true | Today | Change | Response | Outcome | Falsifier | Sensor |
|---|---|---|---|---|---|---|---|
| MT-E.1 | benefit: confidence tracks evidence, not a reassuring promise | fails — RC-A.1 D5.3 ASSUMPTION synthetic desired outcome | CE-3 · restores B1 at #10 stock-and-flow structure (#8 balancing loops) · NEW concept §K K4 | CSP's explanation and first action agree with actual state · ASSUMPTION | benefit | confident success claim while server outcome unknown | observed first action plus open explanation across slow/reopen cases · first study · research owner to assign |

**Verdict:** PROVEN ON ASSUMPTIONS — truthful uncertainty may still be hard to understand; validate without leading prompts.

### J-S · Social
N/A — diagnosis D5.3: no separate social job established in the supplied brief.

## §4 The system with the concept
```mermaid
flowchart LR
 U[Uncertain completion] -->|+| N[Need to establish outcome]
 N -->|+| A[Attempt to learn result]
 A --> C[CE-3 durable accepted work and authoritative job recovery]
 C -->|−| U
 B1((B1 outcome knowledge resolves uncertainty))
 classDef fix fill:#e3f4e8,stroke:#1e8449;
 class C fix;
```

## §5 Stress tests
| Test | Question | Result | Detail |
|---|---|---|---|
| S-1 Persona moment | Does response need forbidden capability? | ANSWERED | no long form or new call; comprehension is ASSUMPTION, validation planned |
| S-2 Nobody acts · offline · a step fails | Does uncertainty stay truthful? | ANSWERED | concept §4 distinguishes STALE/UNAVAILABLE, no validation-on-read or attempt-spending replay, usable RATING_PENDING route, navigation vs site departure and terminal recovery; current branch/owner still unverified |
| S-3 JTBD conflict | Does confidence defeat correctness? | ANSWERED | confidence only in known/unknown distinction; no premature success |
| S-4 Push or pull | Does mechanism need repeated persuasion? | PASS | task-local pull, no push campaign |
| S-5 Effort moved or removed | Who absorbs manual work? | ANSWERED | baseline unknown; measure CSP checks and support load; no reduction claimed |
| S-6 Objective guard | Does local result hurt governing objective? | ANSWERED | correctness, duplicate prevention and neighbor guardrails retained; tests required |
| S-7 Delay | Does feedback arrive within the moment? | ANSWERED | immediate knowledge of pending/uncertain intent; actual completion remains delayed until authoritative evidence, no invented SLA |

## §6 Verdict and carry-forward
| JTBD | Verdict | Reason |
|---|---|---|
| J-F | PROVEN ON ASSUMPTIONS | capability and behavior need contract checks and fault-injected study |
| J-E | PROVEN ON ASSUMPTIONS | comprehension under uncertainty untested |
| J-S | N/A | no separate job established |

**Overall:** PROVEN ON ASSUMPTIONS

- **Assumptions to carry into concept §9:** MT-F.1 and MT-F.2 capability/response — inspect contracts, fault-inject lost acknowledgement/concurrent retries/reopen, observe independent next action; MT-E.1 — test comprehension before pilot. These are required new/verified capabilities, not present production facts.
- **Sensors to carry into concept §8 / §12:** first independent next action, authoritative outcome and duplicate audit, unresolved-case retention, research/engineering owners assigned before study.
- **proofcheck warnings:** none

| Flag | Summary | Owner | State |
|---|---|---|---|
| SD-CAPABILITY-B | actual contracts unverified | engineering owner to assign | OPEN |
| JP-PARADIGM-MISMATCH | synthetic symptom does not establish stronger systems signature; direct chain explanation above | conceptual operator | EXPLAINED |
