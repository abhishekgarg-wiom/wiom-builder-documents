# Leading Metrics — unclear installation completion · Concept A — Reconcile the same completion attempt
For: SOLUTION_CONCEPT_A.md · DRAFT v1.r2
Proof: JTBD_PROOF_A.md · DRAFT v1.r2
Written: 2026-11-21 11:23
metriccheck: PASS 2026-11-21 11:23

## §0 Receipt
| LM | Metric | Role | Reads | Direction | Baseline | Verdict | First read |
|---|---|---|---|---|---|---|---|
| LM-1 | Correct first next-action share while outcome unresolved | primary | MT-F.1 | ↑ | UNKNOWN | EXPECTED TO MOVE | first controlled study session, before end-of-case audit |

- **Lagging metric:** `correct_completion_with_clear_next_action` — DIAGNOSIS §S3 proposed, not canonical or measured
- **Concept's leading-metric verdict:** EXPECTED TO MOVE

## §1 The lagging metric
- **Identifier:** `correct_completion_with_clear_next_action`
- **Baseline:** UNKNOWN — controlled current-flow comparison needed · **Benchmark chosen:** none supplied · **Target:** no numeric target approved
- **Guardrails (D6.5):** no false success, no duplicate side effects, no unnecessary contacts or neighbor disruption

## §2 Candidates considered
| Candidate | From | Kept? | Why |
|---|---|---|---|
| Correct first next action while unresolved | proof MT-F.1 Sensor | kept — LM-1 | actual user behavior before authoritative completion audit |
| Duplicate side effects | proof MT-F.2 Sensor | counter-metric | correctness guard, must not improve action by hiding incorrect record |
| Confirmation displays or read requests | activity | dropped | M-1 counts what app did, not user outcome |

## §3 Leading metrics
### LM-1 · Correct first next-action share while outcome unresolved
| Field | Value |
|---|---|
| Role | primary |
| Reads | MT-F.1 (J-F) |
| Numerator | assigned unresolved-state study cases in which CSP's first independent action matches permissible next action for authoritative situation, without a second logical completion; deliberate waiting counts only with observable restraint and an unprompted accurate explanation; inactivity alone is not correct |
| Denominator | all assigned unresolved-state study cases, including silence, abandonment and unknown outcomes; one case per installation/scenario assignment |
| Cohort | recruited CSPs matched to actual owner/admin audience after role verification; current and proposed flows counterbalanced over delayed/dropped/reopen conditions |
| Window | first independent action during each deliberately unresolved condition; full case followed through resolution or recorded unresolved cutoff set before study |
| Unit | % |
| Good direction | ↑ |
| Source | not instrumented (controlled observation and authoritative record audit needed; production event availability unknown) |
| Baseline | UNKNOWN — collect current-flow behavior in same scenarios · by first controlled study before implementation decision; calendar date not scheduled |
| Expected change | ↑ direction only |
| First read | first controlled study session, then per study batch; calendar date requires separate test authorization |
| Attribution | within-study counterbalanced scenarios; control for learning, familiarity, network condition, role and prior app version |
| Counter-metric | false-success interpretation and duplicate completion side effects per assigned case; unresolved age and abandonment retained |
| Falsifier | at first study comparison, proposed flow does not improve correct next action or produces false confidence → MT-F.1 Response unsupported |
| Lagging check | action share improves but correct_completion_with_clear_next_action does not improve at end-of-case follow-up → reconciliation/record-correctness MT-F.2 broken |

| Link | Claim | Cites | Evidence |
|---|---|---|---|
| Change | authoritative reconciliation and safe repeat identity makes known versus unknown explicit | CE-2 · MT-F.1 | NEW concept §K K4 |
| Response | CSP chooses action consistent with actual pending state | MT-F.1 | ASSUMPTION controlled study required |
| Metric | correct action increases numerator with denominator fixed | LM-1 definition | BY-CONSTRUCTION counter-metric tests false confidence |
| Lag | appropriate action can be observed before delayed backend outcome is audited; does not guarantee outcome correctness | MT-F.2 · J-F | ASSUMPTION sequential controlled cases, not assumed weeks-long business lag |

**Verdict:** EXPECTED TO MOVE — behavior and timing assumptions require controlled observation; no WILL MOVE claim.

## §4 Stress tests
| LM | M-1 | M-2 | M-3 | M-4 | M-5 | M-6 | M-7 | M-8 |
|---|---|---|---|---|---|---|---|---|
| LM-1 | PASS | ANSWERED — all assigned cases retained | ANSWERED — counterbalanced role/network mix | ANSWERED — silence and abandonment remain denominator | ANSWERED — false-confidence and duplicates guard | ANSWERED — unresolved-stage action precedes final case audit, timing assumption tested | ANSWERED — MT-F.2 and lagging check, causal claim remains hypothesis | ANSWERED — independent action, no tap/view proxy |

## §5 Hand-off
- **To concept §8 (leading signal):** correct first next action while unresolved, first study read, counter-metric false confidence and duplicate side effects.
- **To concept §12 (measurement-agent):** LM-1 not instrumented; controlled observation and authoritative audit required; assign research/engineering owners before study.
- **Assumptions to carry into concept §9:** response and lag assumptions validated in controlled slow/lost/reopen scenarios; no effect size forecast.

| Flag | Summary | Owner | State |
|---|---|---|---|
| LM-UNINSTRUMENTED-1 | current event/observation source unverified | measurement lane after selection | OPEN |
| LM-BASELINE-1 | baseline absent; study date uncommitted | research owner to assign | OPEN |
