# Solution Concept — unclear installation completion
Status: DRAFT v1.r3
Concept: A of 2 — Reconcile the same completion attempt
Built on: DIAGNOSIS.md v1, ADAPTED procedural approval 2026-11-21
Decider: Satya
Concept conditions: promise=true · csp-effort=true · live-change=false (synthetic recommendation; deployment would change live workflow)

**Risks carried from diagnosis:** synthetic case; technical capabilities, research and baseline unverified; adapted gates only.

## §1 The solution in one paragraph
Keep completion tied to one installation and one logical attempt. If the response is slow or lost, the CSP can distinguish a pending or unknown result from confirmed completion and recover the authoritative outcome through the existing task. Reopening or checking again resolves that same attempt; it does not create fresh completion work. A safe repeat is possible only through server-enforced duplicate protection or after an authoritative contract proves retry safe. The CSP may continue other work, but unresolved completion remains unresolved until the server says otherwise.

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
1. CSP submits current required work once. Retain task/attempt identity before dispatch; server uniqueness protects concurrent clients and repeats, not merely disabled taps.
2. Treat a lost response as unknown, not success or definite failure. Reconcile authoritative state with bounded reads, never a fresh logical completion. Safe retries require server dedupe or authoritative proof no write occurred; replica not-found alone is insufficient.
3. Distinguish accepted/submitted, verification pending, final completion and rejection. After reopening, recover the same identity and current permissions before offering a mutation; missing local storage requires task-level lookup.
4. CSP may navigate away; do not promise background completion. Preserve unresolved responsibility on return. Definite rejection may allow corrected input; unrecoverable uncertainty requires an existing verified owner, currently unknown.
This is an information/reconciliation repair around the existing command, not a new server executor.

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
  S([CSP requests completion]) --> P[App retains same attempt identity RC-A.2]
  P --> R{Server result known?}
  R -- final --> D([CSP knows authoritative result RC-A.1])
  R -- accepted pending --> V[Follow current server lifecycle RC-A.1]
  R -- unknown --> U[App retains unresolved attempt RC-A.1]
  U --> C{Connection available?}
  C -- no --> L[CSP can leave and return to same task]
  L --> C
  C -- yes --> Q[Read authoritative task and attempt RC-A.1]
  Q --> R
  R -- definite rejection --> F[CSP corrects allowed input or uses verified recovery]
  F --> K{Correctable and still authorized?}
  K -- yes --> P
  K -- no --> Z([Terminal disposition or authorized recovery])
  V --> Q
  classDef fix fill:#e3f4e8,stroke:#1e8449;
  class P,U,Q,D fix;
```
### 5.3 System & decision flow
See chart and §4 state contract.

## §6 Traceability
| CE | Concept element | Realised in (app / comms / ops / policy / backend) | Root cause(s) answered | JTBD served | Diagnosis IDs it rests on |
|---|---|---|---|---|---|
| CE-1 | Preserve task and attempt identity and reject duplicate logical completion | app / backend | RC-A.2 | Functional | D3.6 |
| CE-2 | Reconcile authoritative outcome and state-specific next action | app / backend | RC-A.1 | Functional, Emotional | D1.2, D3.6 |
| CE-3 | Resume unresolved task after offline/reopen; preserve permission and version checks | app / backend | RC-A.1, RC-A.2 | Functional | D6.5 |
| CE-4 | Use only verified existing recovery for genuinely unresolved or rejected attempts | app / ops | RC-A.1 | Functional | D6.9 |

| Root cause | Addressed by | or: Deferred — why, and where it goes instead |
|---|---|---|
| RC-A.1 | CE-2, CE-3, CE-4 | none |
| RC-A.2 | CE-1, CE-3 | hypothesis requires verification |
| RC-A.3 | Deferred | A does not solve long-running server ownership; investigate service processing and reconsider B |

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

**Why this concept holds.** A addresses the stipulated knowledge gap with less infrastructure if authoritative reads and safe repeat already exist. It retains unresolved responsibility rather than promising background completion. B wins if accepted work must continue independently of sessions.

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
SD-BOUNDARY-UNMAPPED: E-9/E-10 are shared-context sources not specifically indexed by this package Boundary Map; current authority requires review. SD-CAPABILITY-A: completion/reconciliation contracts unverified. O-EARLY-WORDING: acceptance versus completion comprehension central; no strings yet. DX-UNKNOWN-RECOVERY: no verified owner for irrecoverable cases. SD-OBJECTIVE-A: neighbor/effort effects not measured. Open; adaptation is not PASS.

## §G Gate log
DRAFT proposal under explicit synthetic procedural adaptation. Satya has not selected this concept. No CONCEPT CONFIRMED, no promotion, no hand-off.

- v1.r2: substantive repair from independent review, 2026-11-21; freshness, completion semantics, departure/reopen and B terminal branch corrected. No owner selection.

- v1.r3: coordinator-bounded repair of A rejection branch; proof, metrics, gap scan, values, comparison and board remain stamped r2 and require refresh before Gate C. No new selection.
