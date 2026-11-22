# Concept Comparison — unclear installation completion
Status: DRAFT v1.r2
Compares: SOLUTION_CONCEPT_A.md · DRAFT v1.r2 | SOLUTION_CONCEPT_B.md · DRAFT v1.r2
Built on: DIAGNOSIS.md v1, ADAPTED procedural approval 2026-11-21
Decider: Satya

## §P1 Why these two
A = direction 1; B = direction 2. A repairs the knowledge/reconciliation loop around the existing command. B transfers responsibility for execution after durable acceptance to a server job. Slow response alone does not justify B; this is a real architecture/operating-responsibility tradeoff, not two UI variants.

| Test | Concept A — Reconcile the same completion attempt | Concept B — Server owns a durable completion job | Differs? |
|---|---|---|---|
| Mechanism — must be true · chain (§L) | Authoritative result and safe retry → correct next action (RC-A.1/2) | Durable responsibility → session-independent execution (RC-A.3) | yes |
| Leverage point (§L) | #6 information flows | #10 stock-and-flow structure (#8 balancing loops) | yes |
| Whose behaviour changes (§4 actors) | CSP recovers same task/attempt; app reads outcome | backend executor owns accepted work; CSP need not keep session alive | yes |
| Realised in (§6) | app / backend / ops | backend / app / ops | no |
| Systems paradigm (proof §2) | SP-0, direct fix; stronger failure signature not established | SP-0, direct fix; stronger failure signature not established | no |

The simplest plausible direction is A if safe contracts already exist; source inspection can overturn that ordering. No owner-requested solution was supplied. Infrastructure-only latency repair and support/training were considered and deferred for incomplete coverage or avoidable effort.

## §P2 Side by side
| | Concept A — Reconcile the same completion attempt | Concept B — Server owns a durable completion job |
|---|---|---|
| The solution in one paragraph (§1) | Keep completion tied to one installation and one logical attempt. If the response is slow or lost, the CSP can distinguish a pending or unknown result from confirmed completion and recover the authoritative outcome through the existing task. Reopening or checking again resolves that same attempt; it does not create fresh completion work. A safe repeat is possible only through server-enforced duplicate protection or after an authoritative contract proves retry safe. The CSP may continue other work, but unresolved completion remains unresolved until the server says otherwise. | Treat completion as work the server explicitly takes responsibility for. The CSP submits once; after durable server acceptance, a completion job continues independently of the app connection and can be found again through the same installation task. Acceptance is distinct from completion, and the CSP sees the current authoritative result whenever they return. The server retries only safe recoverable work and asks for legitimate missing input when needed. The CSP does not have to keep the app open or repeatedly submit an accepted job. |
| Systems paradigm · enters at · loop move (proof §0) | SP-0 · #6 information flows · restores B1 | SP-0 · #10 stock-and-flow structure (#8 balancing loops) · restores B1 |
| JTBD proof — J-F · J-E · J-S (proof §0) | PROVEN ON ASSUMPTIONS · PROVEN ON ASSUMPTIONS · N/A | PROVEN ON ASSUMPTIONS · PROVEN ON ASSUMPTIONS · N/A |
| Weakest link (proof §0) | MT-F.1 — current contracts and independent next-action behavior unknown | MT-F.1 — current contracts and independent next-action behavior unknown |
| Leading metrics — primary · verdict · first read | Correct first next-action share while outcome unresolved · EXPECTED TO MOVE · first controlled study session | Correct first next-action share while outcome unresolved · EXPECTED TO MOVE · first controlled study session |
| Gaps — verdict and highlights | NEEDS DECISIONS — 0 CRITICAL · 2 MAJOR · 0 MINOR; recovery and backend authority remain unaccepted | NEEDS DECISIONS — 0 CRITICAL · 2 MAJOR · 0 MINOR; recovery and backend authority remain unaccepted |
| Values — overall verdict | Intent aligns; recovery, effort and comprehension flags open | Intent aligns; durable execution, effort and comprehension flags open |
| Effort · reversibility (§3) | smallest if contracts exist; retain pending on rollback | larger; drain accepted jobs on rollback |
| Needs from outside design | safe read/dedupe; named completion/recovery owners | durable executor/recovery; named completion/recovery owners |
| Objective effect (§L) | correctness serves; clarity untested | correctness conditional; larger machinery |
| Main risk (§3) | stale/ambiguous read | acceptance mistaken for completion |
| First readable signal (§8) | correct first independent next action while outcome unresolved | correct first independent next action while outcome unresolved |

## §P3 What you would have to believe
- **Choose A if you believe** completion work is already safe or can be made safely repeatable without a new execution owner, and CSPs understand truthful pending/unknown states (proof MT-F.1/2; concept §9). Read contracts must distinguish current authority from stale projections; no status read can consume a happy-code attempt.
- **Choose B if you believe** accepted completion work really must outlive client sessions and can proceed without fresh customer/physical proof, with durable acceptance, dedupe and an accountable executor (proof MT-F.2; concept §9). CSPs must distinguish acceptance from completed installation (MT-E.1).

## §P4 Recommendation
Start with Concept A as the provisional conceptual recommendation: the supplied problem is missing trustworthy outcome knowledge, not demonstrated need for a new server work system. A keeps one logical attempt, reconciles truth and makes the safe next action understandable while preserving current task ownership. This accepts that work never delivered may require the CSP to return and submit safely; it does not promise completion while offline. Move toward B only if inspection shows long-running accepted work needs independent execution, or a suitable durable job facility already exists. Both remain conditional on verified completion meaning, safe effects, fresh authorized reads and usable recovery; this is not final concept acceptance.

## §P5 The decision
Future Gate C question: “Which concept do you confirm for design — A, Reconcile the same completion attempt, or B, Server owns a durable completion job?”
This question is not yet asked as an acceptance gate: current technical/owner gaps and full original critic conditions remain visible. A/B would select a concept only after remaining required decisions; a merge requires revision/recheck; neither returns to reasoning. User requested comparison before choosing.

## §G Gate log
No CONCEPT CONFIRMED. No promotion or implementation hand-off. Procedural gate reuse applies only to the synthetic brief, per ADAPTATION.md. r2 incorporates independent feedback; first pair retained.
