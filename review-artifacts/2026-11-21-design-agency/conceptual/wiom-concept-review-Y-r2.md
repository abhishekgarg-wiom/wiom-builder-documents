# Candidate Y — independent r2 affected-change recheck

Started: 2026-11-21 11:27:13 UTC. Scope: changed content in the A/B pair under `LOCAL_TRIAL_PATH`, compared with the frozen r1 files under `LOCAL_TRIAL_PATH`, against my five specific first-pass findings. A combined diff was truncated; all unique additions were then read in a separate, untruncated diff extraction. No new broad source audit, author consultation, architecture scores or internal original checks were used.

**Verdict: all five requested conceptual repairs pass. No remaining material gap found in the affected scope; no hard failure.** This is an affected-change conceptual review, not a claim that original internal checks are complete or that the concept is selected, buildable or production-verified. Satya's acceptance remains pending. My prior exposure to X remains disclosed; this is not a blinded comparison.

| Dimension | Y pair first pass (preserved) | Y pair repaired |
|---|---:|---:|
| Objective fidelity | 9 | 9 |
| Reasoning / solution quality | 9 | 9 |
| Context / evidence | 7 | 9 |
| Boundary / neighbour protection | 8 | 9 |
| Completeness / robustness | 8 | 9 |
| Downstream usefulness / measurement | 8 | 8 |

Pair mean: **8.17 → 8.83/10**. A and B now each score 9/9/9/9/9/8; B's individual reasoning rises from 8 to 9 after its recovery branch correction. Original individual and pair scores remain as recorded in `LOCAL_TRIAL_PATH`; no first-pass history is replaced. X's original mean remains 8.67 and repaired mean 9.00. These small differences do not establish practical superiority or measured effectiveness.

## Repairs verified

1. **Completion meaning and branch hazards:** both now name the happy-code/RATING_PENDING/task/service/payout distinctions, prohibit status reads from validating code or spending an attempt, and condition mutation replay/job retry on verified safety. Auto-verification/TAS success is explicitly insufficient to claim customer confirmation, working internet or payout. These match the source checks in my first review.
2. **Freshness:** STALE and UNAVAILABLE now have separate rows; no structural action relies solely on stale data, and UNAVAILABLE cannot serve cached governance-critical state. Server freshness and historical receipts are distinguished. This resolves the previous conceptual ambiguity.
3. **Navigation/reopen:** both explicitly distinguish screen navigation from leaving the site, keep required work with its authorized actor and require a usable remaining-action route. The missing RATING_PENDING CSP route is acknowledged and conditionally repaired rather than assumed to exist.
4. **B terminal branch:** its diagram now tests correctable input and continued authorization before returning to input; other cases terminate or use authorized recovery. Prose also names permanent rejection, cancellation and revoked authority. The unconditional replay path is removed.
5. **Neighbour checks:** plan/account creation, Netbox deployment, entitlement, payout/refund and customer messages are named. Existing service recovery remains available when record completion does not mean usable internet. Late success cannot revive cancelled work. These materially improve boundary specificity without expanding the authorized implementation scope.

The shortened prose preserves the main caveats, acceptance/completion distinction, capability uncertainty, scope and final human decision. Added source references do not claim runtime proof. Source-index authority remains explicitly unresolved, not silently waived.

## Residual limits

No additional repair is required for the five reviewed findings. Downstream usefulness/measurement stays at 8: the study definition is improved by requiring an unprompted explanation alongside appropriate waiting, so inactivity alone is not counted as understanding. However, the later operational correctness cohort, audit window and disposition rules remain less specified than the controlled-study denominator, and owner/admin comprehension segmentation is still not developed. These are minor study/handoff refinements, not a new critical boundary failure or a reason to invent targets.

The previously disclosed real dependencies remain: actual Complete action and lifecycle, safe read/replay/side effects, authorization, renderer/reopen support and named unresolved-case ownership; B additionally requires atomic durable acceptance, execution and drain policy. No field effectiveness, existing infrastructure, completed internal process, implementation authority or final selection has been established by this recheck.

## Accounting

Exact model token telemetry is unavailable. Approximately 13,000–15,000 tool-output tokens were visible: a truncated combined diff and an untruncated 3,106-token unique-additions extract. Original full diff was 13,250 tokens but was not all visible in the first result; duplicate visible content counts as read input, not unique evidence. Task plus visible evidence input is approximately 14,000–16,000 tokens, excluding inherited/shared system and tool context. Generated report/coordination output approximately 850–1,050 tokens by text length; embedded report command text is not counted twice. Only this review file was written; no repository or application changes occurred.

Ended: 2026-11-21 11:27:55 UTC (clock after report write). Elapsed: 42 seconds, plus timing append.
