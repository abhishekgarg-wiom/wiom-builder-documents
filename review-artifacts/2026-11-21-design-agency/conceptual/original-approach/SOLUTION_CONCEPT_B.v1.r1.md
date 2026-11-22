# Solution Concept — unclear installation completion
Status: DRAFT v1.r1
Concept: B of 2 — Server owns a durable completion job
Built on: DIAGNOSIS.md v1, ADAPTED procedural approval 2026-11-21
Decider: Satya
Concept conditions: promise=true · csp-effort=true · live-change=false (synthetic recommendation; deployment would change live workflow)

**Risks carried from diagnosis:** no app/backend evidence, no user testing, no baseline; all technical capabilities are requirements to verify or build. Approval reuse is a declared trial adaptation, not full original diagnosis completion.

## §1 The solution in one paragraph
Treat completion as work the server explicitly takes responsibility for. The CSP submits once; after durable server acceptance, a completion job continues independently of the app connection and can be found again through the same installation task. Acceptance is distinct from completion, and the CSP sees the current authoritative result whenever they return. The server retries only safe recoverable work and asks for legitimate missing input when needed. The CSP does not have to keep the app open or repeatedly submit an accepted job.

## §2 The problem it solves
Quote DIAGNOSIS.md §S1: “The CSP is trying to finish installation, but after tapping Complete cannot tell whether completion was recorded or another action is needed while the network is slow.” Functional job: “When I finish an installation and confirmation is delayed, I want to know its actual status and what I need to do next, so I can finish without creating an incorrect record.” Both concepts address RC-A.1; RC-A.2 and RC-A.3 are explicitly unverified hypotheses, not asserted backend defects.

## §3 Directions considered
| # | Direction | Mechanism: which root cause it removes, and how | JTBD served | Touchpoints | Needs from outside design | Doctrine fit | Effort · reversibility | Main risk | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Reconcile the same completion attempt | RC-A.1 → authoritative outcome becomes knowable → CSP follows state-specific next step; RC-A.2 → one attempt identity survives retry/reopen | Functional, emotional | existing task app + backend | verified read authority and idempotent completion | UAF §18 truth; §5a/G13 task ownership | smaller if existing contracts suffice; rollback preserves pending attempts | weak consistency or missing retry identity makes status unsafe | Concept A |
| 2 | Server owns a durable completion job | RC-A.3 → durable accepted job continues independent of session → backend resolves operation; RC-A.1 → CSP follows progress/outcome without reissuing completion | Functional, emotional | task app + backend job owner | durable job acceptance, executor, status/recovery and dedupe | UAF §18 truth; §5a/G13 task ownership | larger unless jobs already exist; cannot abandon accepted jobs on rollback | receipt confused with completion; background execution cannot obtain missing physical proof | Concept B |
| 3 | Improve connectivity or request latency | RC-A.3 if latency cause → infrastructure reduces vulnerable interval → fewer ambiguous waits | Functional partially | backend/network, no app change | measured bottleneck and infrastructure owner | fits truthful operations, does not claim offline solved | unknown; potentially simpler if a regression has one reversible cause | cannot eliminate lost acknowledgements or reopen uncertainty | Deferred — §11 |
| 4 | Teach CSP to wait then check with support | RC-A.1 → human explains uncertainty/reconstructs result | Functional partially | training/support, no app change | verified support access and staffing | burdens effort and attention; rejects default manual rescue | operational cost grows with incidents | delays correctness evidence and imposes calls | Deferred — §11 |

## §4 How the recommended direction works
1. CSP requests completion using the current required work/proof and a stable task/operation identity. Before server acknowledgement, uncertain delivery remains unresolved exactly as in A.
2. Backend atomically accepts a durable job and deduplicates competing submissions for the same completion generation. Acknowledgement is evidence only of accepted responsibility, never final installation success.
3. Server executor owns progress after acceptance. It resumes recoverable work under a bounded policy, revalidates authorization and lifecycle preconditions, and makes completion and related side effects idempotent. It cannot manufacture missing physical proof or customer confirmation.
4. CSP can leave the task after acceptance, knowing which work is now system-owned. No promise is made before acceptance; offline-only intent is not a server job and is not silently replayed later.
5. On reopen or status read, the same job returns accepted/in progress, input required, completed, or stopped according to the server contract. These operation states remain distinct from the current installation lifecycle; a finished command may still leave verification pending.
6. If the acceptance response was lost, the app discovers the existing job by stable identity; it does not submit a second job. Cross-device/reinstall recovery uses authorized task-level lookup plus server uniqueness, not local storage alone.
7. Permanent rejection, missing proof or exhausted recoverable work goes to an explicit actionable state owned by the service. Existing authorized recovery must be verified; no automatic support call or notification ladder. New job acceptance can be switched off while accepted jobs drain or transfer to a verified owner; rollback cannot abandon responsibility.

B introduces a durable work owner and processing lifecycle, not merely a different display of A. After server acceptance the backend, rather than the CSP's next app session, ensures execution is attempted. This is useful only when processing really can continue without fresh physical/user evidence. Whether such an infrastructure already exists is unknown.

### State and next-action contract (conceptual, not new production enum names)
| Actual situation | What may be treated as true | What happens next |
|---|---|---|
| Not submitted / known local send failure before dispatch | No confirmed server acceptance; local intent is not completion | CSP can submit when connection returns using the same logical operation identity |
| Request dispatched, outcome unknown | Only attempt known; timeout is neither success nor definite failure | Reconcile authoritative status; never start a different logical completion |
| Backend has accepted but lifecycle still pending | Acceptance/submission only, not final installation success | Follow current server lifecycle and its allowed next action; no invented success |
| Authoritative completion returned | Completion only to the extent defined by governing lifecycle | Stop completion actions; preserve ability to inspect current task result |
| Definitive rejection / validation needed | Only returned rejection/reason and permitted recovery | CSP corrects legitimate missing input or follows current authorized recovery; no blind replay of rejected payload |
| Read unavailable, contradictory or stale | Latest reliable known state plus explicit uncertainty | Reconnect/reconcile; do not infer success from elapsed time or not-found response |
| Reopened, another client acted, or older response arrives | Current authorized server outcome takes precedence | Correlate operation/task/version; reconcile before offering completion again; old responses cannot undo newer known truth |
| Access revoked / task no longer assigned | Current permissions govern | Do not execute or expose task details from stale local memory; restore authorized access or use existing permitted route |

No latency duration authorizes a terminal state. An accepted request, a successfully finished command, and a verified/resolved installation can be different facts. A successful server response must be interpreted using the actual lifecycle contract before any wording can claim installation complete.

## §5 Flowcharts
### 5.1 Today (stipulated as-is, not observed runtime)
```mermaid
flowchart TD
 A([CSP finishes installation]) --> B[CSP taps Complete]
 B --> C[Network response delayed]
 C --> D[/CSP cannot tell record or next action RC-A.1/]
 classDef fail fill:#fde2e2,stroke:#c0392b;
 class D fail;
```
### 5.2 Proposed (to-be)
```mermaid
flowchart TD
  S([CSP requests completion]) --> A{Durable acceptance known?}
  A -- no --> U[Reconcile same intent without success claim RC-A.1]
  U --> A
  A -- yes --> J[Server owns durable job RC-A.3]
  J --> R{Authoritative execution result}
  R -- transient issue --> T[Server resumes bounded safe work RC-A.3]
  T --> R
  R -- input required --> I[CSP supplies permitted missing input]
  I --> J
  R -- command finished --> L[Read authoritative installation lifecycle RC-A.1]
  L --> D([CSP knows completion or remaining verification])
  R -- cannot proceed --> H[Stop job with known reason and verified recovery]
  H --> I
  J --> C[CSP leaves or reopens same task]
  C --> L
  classDef fix fill:#e3f4e8,stroke:#1e8449;
  class J,T,L fix;
```
### 5.3 System & decision flow
The decision branches above and the state table cover runtime behavior, offline, unknown outcome, retry and recovery; final surface/slot/copy decisions are intentionally outside this conceptual artifact.

## §6 Traceability
| CE | Concept element | Realised in (app / comms / ops / policy / backend) | Root cause(s) answered | JTBD served | Diagnosis IDs it rests on |
|---|---|---|---|---|---|
| CE-1 | Durable job acceptance and task-level uniqueness | backend | RC-A.2, RC-A.3 | Functional | D3.6 |
| CE-2 | Server executor resumes safe work and preserves existing lifecycle authority | backend | RC-A.3 | Functional | D3.6 |
| CE-3 | Recover accepted job and distinguish acceptance from completion on reopen | app / backend | RC-A.1, RC-A.2 | Functional, Emotional | D1.2, D6.5 |
| CE-4 | Expose input-required or stopped result and drain accepted work on rollback | app / backend / ops | RC-A.1, RC-A.3 | Functional | D6.9 |

| Root cause | Addressed by | or: Deferred — why, and where it goes instead |
|---|---|---|
| RC-A.1 | CE-2, CE-3, CE-4 | none |
| RC-A.2 | CE-1, CE-3 | hypothesis requires verification |
| RC-A.3 | CE-2 | new durable executor must be validated |

## §7 What this is not
No new completion criteria, customer handshake, payout rules, eligibility or task prioritization. No new dashboard, separate queue, generic retry loop, SMS, push, escalation ladder or final copy. No success inferred from local persistence, animation, HTTP acceptance or time passed. No implementation or pilot authorization.

## §8 How we will know it worked
Impact: proposed `correct_completion_with_clear_next_action`, as DIAGNOSIS §S3. Baseline/benchmark/target unknown. Leading signal: in controlled slow/lost-response/reopen cases, share where CSP's first independent next action matches the authoritative situation without a second logical completion. Measure all assigned cases, including silence/abandonment and unresolved outcomes; dedupe by installation and trial case. Compare counterbalanced scenarios against current behavior, then a separately authorized cohort if justified. Counter-measures: false-success interpretations, duplicate side effects, unresolved age, CSP effort, support contacts and interference with restoration. First read proposed at first controlled study; outcome correctness checked after each case resolves, with unresolved cases retained. No claim this is instrumented today or earlier than all possible impact observations.

## §9 Assumptions and risks
U1–U9 from diagnosis remain. Main capability assumptions: authoritative operation/task lookup; server dedupe across sessions and side effects; safe read consistency; persistent identity; permissions; verified recovery owner. B additionally needs durable executor, acceptance semantics and drain behavior. Validate via app/backend contract inspection and fault injection before implementation commitment; validate comprehension through independent next-action observation before any pilot. If authoritative facts cannot be recovered, neither concept can truthfully supply actual completion status; it must preserve uncertainty and route only to a verified owner. No concept turns missing infrastructure into user reassurance.

## §10 Decisions the decider still has to make
1. Which mechanism should be developed after the comparison: A or B, or revise the problem after technical evidence?
2. Which actual app/backend owners can validate safe completion and recovery contracts before implementation?
No choice or technical-risk acceptance is presumed. Final Gate C remains pending.

## §11 Deferred directions
Direction 1 developed as Concept A; prefer it if completion is already safe and only reconciliation is missing. Direction 3 requires a measured bottleneck and does not cover lost acknowledgement alone. Direction 4 rejected as the default because manual checking scales calls/effort; an already verified exception recovery path may remain necessary. No owner-requested solution was supplied.

## §L System-design lens
| # | Direction | Mechanism — must be true · chain | Leverage point | Persona fit | Objective effect | Boundary check | Reuse |
|---|---|---|---|---|---|---|---|
| 1 | Reconcile the same completion attempt | Must know authoritative outcome and safe next action; RC-A.1 → correlate status → act without duplicate command | #6 information flows | addresses §5.1, §7.1; residual return/check effort | serves correctness; clarity hypothesis; attention unchanged | UAF §18/§5a fit; CSP four tests: scale conditional on bounded reads, consistency conditional on same server truth, participation conditional on reduced effort, standing fits no blame | install-task-lifecycle and install-execution-wizard are documented anchors, not verified capabilities |
| 2 | Server owns a durable completion job | Must transfer responsibility durably before user disengages; RC-A.3 → server finishes accepted command → CSP stops babysitting connection | #10 stock-and-flow structure (#8 balancing loops) | addresses §7.1/§7.2; risks extra concept to understand | serves correctness if acceptance is durable; may reduce waiting; unknown cost | UAF truth/task ownership fit; four tests: scale conditional on reliable executor, consistency conditional on uniform job rules, participation conditional on less follow-up, standing fits no blame | existing task identity/lifecycle must remain; actual job infrastructure unknown |
| 3 | Improve connectivity or request latency | Must show latency cause under system control; faster answer reduces but does not remove RC-A.1 | #9 delays | less wait but no remedy for disconnected CSP | potentially serves; incomplete boundary coverage | no false truth allowed; four tests unresolved without bottleneck evidence | current service/network infrastructure unverified |
| 4 | Teach CSP to wait then check with support | Must have reliable operator access; RC-A.1 → person checks truth → explains | #6 information flows | makes §7.2 worse, adds dependence | risks effort and neighbor attention | four tests fail scale/participation as default; redesign as exceptional existing recovery only | verified recovery route absent |

**Why this concept holds.** This concept removes the need to babysit a network session once the server accepts responsibility. It reaches a structural cause if completion work truly outlives client sessions. Compared with A, it accepts more server ownership, failure states and operational machinery, and it must prove that acceptance does not mislead CSPs. It wins if a durable job facility already exists or long-running post-acceptance processing materially drives the problem; otherwise it is likely unnecessary scope.

## §12 Design hand-off (future, not activated)
Target: existing CSP install task and completion workflow, mapped to current IA by implementation only after human concept selection. Documented anchors: install-task-lifecycle and install-execution-wizard, DRAFT inventory only. Preserve backend lifecycle and permissions; do not map INSTALL_SUBMITTED or VERIFICATION_PENDING to RESOLVED. Before I-stages: code-truth inspection, authoritative endpoint/state owner, recovery route, semantic idempotency and side effects, current spec/Constitution verification. Later lanes: journey, language/copy for comprehension, measurement for proposed metrics, UI via existing components; attention only if a later proposal introduces interruptions. No I-stage launched.

## §K Concept checks
| Check | Result | Decision asked | Decider answer | Status |
|---|---|---|---|---|
| K1 | no intentional doctrine crossing; full current external authority not verified | no amendment proposed | none invented | verification pending |
| K2 | promise restricted to returned authoritative fact, no ETA or guarantee | acceptance/completion semantics need service verification | none invented | verification pending |
| K3 | CSP and backend changes; Satya is conceptual decider only | engineering/recovery owner needed before implementation | none invented | OPEN |
| K4 | capabilities required, not claimed live | actual contract feasibility | none invented | OPEN |
| K5 | support/backend and possible customer observer affected; no new customer surface | scope remains CSP | approved brief only | recorded |
| K6 | intended lower effort; baseline and weekly effect unknown | validate repeated checks versus job confusion | none invented | OPEN |
| K7 | design-only; future rollback preserves pending operations | pilot not authorized | no pilot approval | N/A for current exercise |

## §F Open flags
SD-CAPABILITY-B: completion/reconciliation contracts unverified. O-EARLY-WORDING: acceptance versus completion comprehension central; no strings yet. DX-UNKNOWN-RECOVERY: no verified owner for irrecoverable cases. SD-OBJECTIVE-B: neighbor/effort effects not measured. These remain open, never converted to PASS by the procedural adaptation.

## §G Gate log
DRAFT proposal under explicit synthetic procedural adaptation. Satya has not selected this concept. No CONCEPT CONFIRMED, no promotion, no hand-off.
