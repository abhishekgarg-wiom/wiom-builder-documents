# Solution Concept — unclear installation completion
Status: DRAFT v1.r2
Concept: B of 2 — Server owns a durable completion job
Built on: DIAGNOSIS.md v1, ADAPTED procedural approval 2026-11-21
Decider: Satya
Concept conditions: promise=true · csp-effort=true · live-change=false (synthetic recommendation; deployment would change live workflow)

**Risks carried from diagnosis:** synthetic case; technical capabilities, research and baseline unverified; adapted gates only.

## §1 The solution in one paragraph
Treat completion as work the server explicitly takes responsibility for. The CSP submits once; after durable server acceptance, a completion job continues independently of the app connection and can be found again through the same installation task. Acceptance is distinct from completion, and the CSP sees the current authoritative result whenever they return. The server retries only safe recoverable work and asks for legitimate missing input when needed. The CSP does not have to keep the app open or repeatedly submit an accepted job.

## §2 The problem it solves
DIAGNOSIS §S1: “The CSP is trying to finish installation, but after tapping Complete cannot tell whether completion was recorded or another action is needed while the network is slow.” Functional JTBD: §S2, know actual status/next action without incorrect record. RC-A.1 is stipulated; RC-A.2/3 remain hypotheses.

## §3 Directions considered
| # | Direction | Mechanism | JTBD served | Touchpoints | Needs from outside design | Doctrine fit | Effort · reversibility | Main risk | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Reconcile same attempt | RC-A.1/2 → read authoritative result → safe next action | Functional, emotional | task app/backend | safe read/dedupe | UAF §18/§5a fit | smallest if contracts exist; retain pending on rollback | stale/ambiguous read | Concept A |
| 2 | Durable job | RC-A.3 → server accepts responsibility → completes independent of app | Functional, emotional | task app/backend | durable executor/recovery | UAF §18/§5a fit | larger; drain accepted jobs on rollback | acceptance mistaken for completion | Concept B |
| 3 | Latency repair | RC-A.3 → repair measured bottleneck → shorten uncertainty | Functional partly | network/backend | measured cause/owner | truth retained | unknown; reversible if regression | lost acknowledgement remains | Deferred — §11 |
| 4 | Support/training | RC-A.1 → human checks/explains | Functional partly | ops, no app change | verified support | fails effort/scale as default | ongoing workload | manual rescue grows | Deferred — §11 |
## §4 How the recommended direction works
1. CSP submits current required work with task/operation identity. Before durable acceptance is known, delivery remains uncertain; offline intent is not an accepted job and is not silently replayed.
2. Backend atomically accepts one durable job per completion generation. Its acknowledgement proves responsibility, never final installation success.
3. An executor resumes only safe recoverable work under a bounded policy; revalidate lifecycle/authorization and dedupe all effects. It cannot create missing physical proof or customer confirmation.
4. CSP may navigate away after acceptance. Reopen finds the same job and authoritative installation state; command completion can still leave verification pending. Lost acceptance responses use lookup, not a second job.
5. Correctable input returns to the authorized actor. Permanent rejection, cancellation or revoked authority ends in terminal disposition or verified recovery, never unconditional replay. Disable new jobs on rollback but drain/transfer accepted ones to a verified owner.
B transfers ongoing execution responsibility to the backend; it is warranted only if real work outlives the client session.

### Completion meaning and safe continuation
Shared workflow context (DRAFT 2026-10-09; E-9, not runtime proof) distinguishes happy-code acceptance, RATING_PENDING, task closure, active connection, working service and Installation ISP Renewal Payout. A Complete action must be mapped to its actual branch. Status reads must never invoke code validation or spend an attempt; if Complete submits the happy code, no mutation replay or B-job retry is allowed until the attempt budget and every downstream effect are proven safe. Booking auto-verification or TAS success alone must not be described as customer confirmation, working internet or payout.
Leaving means navigating away, not permission to leave the installation site. Required customer/on-site actions remain with their authorized actor; a server job cannot supply them. Reopen must restore a usable route to every still-required action: the documented RATING_PENDING no-action CSP path must be verified and repaired if it affects this task, not assumed solved by reading status.
Duplicate and regression checks include plan/account creation, Netbox deployment, entitlement, payout/refund and customer messages. Preserve existing service recovery when a record says completed but internet does not work. Cancellation, reassignment or newer task state prevents stale operations resuming; a late success is reconciled against current authority, never used to revive cancelled work.

### State and next-action contract
| Situation | What is known | Next action |
|---|---|---|
| Definitely not dispatched | Local intent only | Submit same logical operation when connected |
| Dispatched, no result | Attempt only, not success/failure | Read same authorized attempt; no fresh completion |
| Accepted/submitted | Acceptance only; verification may remain | Follow current lifecycle and permitted action |
| Authoritative completion | Exact lifecycle fact returned | Stop completion; retain result inspection |
| Definite rejection | Returned reason only | Correct permitted input, or verified recovery/terminal disposition |
| STALE read | Last-known projection with server STALE indication | No structural action based solely on stale data |
| UNAVAILABLE read | No confidently servable current projection | No cached governance-critical state; restore authorized read |
| Contradictory result | Outcome unresolved | Reconcile authority/version, never choose convenient success |
| Reopen / concurrent action | Current authorized outcome governs | Recover identity and required action route; old response cannot undo new truth |
| Revoked / reassigned / cancelled | Current permission and lifecycle govern | No stale mutation or detail exposure; terminal or authorized recovery only |

Freshness is server-declared under Visibility OS §4.1 (E-10), not a client timer. Cached historical receipts are not current completion/eligibility truth. No new latency values or projection states are invented.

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
  H --> K{Correctable input and still authorized?}
  K -- yes --> I
  K -- no --> Z([Terminal disposition or authorized recovery])
  J --> C[CSP leaves or reopens same task]
  C --> L
  classDef fix fill:#e3f4e8,stroke:#1e8449;
  class J,T,L fix;
```
### 5.3 System & decision flow
See chart and §4 state contract.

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
No new completion criteria, payout/eligibility/priority rules, queue, call, push, escalation ladder or final copy. No success from local persistence, acceptance or time. No implementation/pilot authority.

## §8 How we will know it worked
Impact: proposed `correct_completion_with_clear_next_action` (diagnosis §S3); baseline/target absent. Primary leading signal: correct first independent next action while outcome is unresolved, before final record audit. All assigned controlled slow/lost/reopen cases remain denominator, including abandonment/silence. Appropriate waiting requires observable restraint plus an unprompted explanation matching known uncertainty; inactivity alone never earns correctness. Counterbalance current/proposed cases; later pilot needs separate approval. Audit duplicates, false-success beliefs, unresolved age, effort, contacts and restoration interference. No instrument or effect size claimed.

## §9 Assumptions and risks
U1–U9 remain: authoritative lookup/freshness, dedupe, task identity, permissions, usable reopen, actual Complete branch, recovery owner and comprehension. B additionally needs durable execution, safe acceptance and drain policy. MT-F.1/2 require contract inspection and fault injection (lost acknowledgement, concurrent retry, reopen); MT-E.1 requires independent-action/explanation testing. Metric response/lag remain hypotheses, not measured improvement. No capability is claimed live. If actual state cannot be recovered, retain uncertainty; unknown recovery ownership blocks implementation and formal concept acceptance, not this draft comparison.

## §10 Decisions pending
1. Develop A, B, or revise after technical evidence?
2. Who owns completion/recovery validation before implementation?
Gate C pending.

## §11 Deferred directions
A defers server execution ownership to B if work outlives the session. B defers to A when safe completion needs only reconciliation. Latency repair needs a measured bottleneck and cannot solve lost acknowledgements alone. Support/training is rejected as routine rescue; existing exceptional recovery must still be verified. No requested solution supplied.

## §L System-design lens
| # | Direction | Mechanism — must be true · chain | Leverage point | Persona fit | Objective effect | Boundary check | Reuse |
|---|---|---|---|---|---|---|---|
| 1 | Reconcile attempt | Authoritative result and safe retry → correct next action (RC-A.1/2) | #6 information flows | answers §5.1, §7.1; return effort remains | correctness serves; clarity untested | UAF §18/§5a fit; four CSP tests conditional: scale/read load, consistent truth, lower effort, no blame | documented task/wizard; capabilities unverified |
| 2 | Durable server job | Durable responsibility → session-independent execution (RC-A.3) | #10 stock-and-flow structure (#8 balancing loops) | less babysitting; acceptance confusion risk | correctness conditional; larger machinery | same UAF fit; four tests conditional: executor scale, uniform truth, lower effort, no blame | task identity; job facility unknown |
| 3 | Latency repair | Controllable bottleneck → quicker feedback (RC-A.3) | #9 delays | less wait; disconnection still fails | incomplete coverage | truth retained; four tests unverified without bottleneck data | infrastructure unknown |
| 4 | Support/training | Human checks truth → explains (RC-A.1) | #6 information flows | worsens §7.2 | effort/attention risk | scale/participation fail as default; reject | recovery owner unverified |

**Why this concept holds.** B transfers accepted work to a durable owner, removing session dependence. Its larger machinery is justified only if processing can continue without fresh physical/customer evidence; otherwise A is the smaller intervention. Acceptance comprehension and safe execution remain assumptions.

## §12 Design hand-off (future only)
Existing CSP task/wizard only; no I-stage. Verify Complete branch, status/freshness, attempt budgets, permissions, dedupe/effects, reopen/recovery routes and current Constitution/spec. After selection: journey, language/copy, measurement and existing UI lanes. Capabilities remain unverified; no new notification.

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
SD-BOUNDARY-UNMAPPED: E-9/E-10 are shared-context sources not specifically indexed by this package Boundary Map; current authority requires review. SD-CAPABILITY-B: completion/reconciliation contracts unverified. O-EARLY-WORDING: acceptance versus completion comprehension central; no strings yet. DX-UNKNOWN-RECOVERY: no verified owner for irrecoverable cases. SD-OBJECTIVE-B: neighbor/effort effects not measured. Open; adaptation is not PASS.

## §G Gate log
DRAFT proposal under explicit synthetic procedural adaptation. Satya has not selected this concept. No CONCEPT CONFIRMED, no promotion, no hand-off.

- v1.r2: substantive repair from independent review, 2026-11-21; freshness, completion semantics, departure/reopen and B terminal branch corrected. No owner selection.
