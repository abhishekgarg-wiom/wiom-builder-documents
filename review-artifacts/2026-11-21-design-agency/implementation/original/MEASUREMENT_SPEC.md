# Measurement Spec — final rating, same-attempt uncertain result

Status: PROPOSAL, prototype + guidance only. No measured user outcomes, locked metrics, tracking implementation or production readiness claim. Entry uses MISSION_NOTEBOOK §5's explicit adapted concept selection; original confirmation package is not manufactured. Sources: SOLUTION_CONCEPT, Cost/evidence criteria; DIAGNOSIS; PERSONA_BRIEF §5/§8; notebook §3; JOURNEY_MAP §§3–6; SC_DRAFT §3/§4; CODE_TRUTH_REPORT (baseline SHA 1f4e642c386470c9febd0cb378f1312c0f473739). No frozen leading-metric proof was supplied; definitions below preserve concept proposals, not a new locked leading metric.

## 1. Success definition

Production cohort C: each distinct logical final-rating intent at its first locally captured submit, before network outcome, keyed to authorized install task + business attempt. Repeated taps, delivery retries, reopen and cross-device delivery remain one member. Offline, unknown, restarted, cancelled and reassigned cases remain in C. Identity mapping and durable local capture/upload are unverified (ME-DENOMINATOR); missing telemetry must be reported as missing, not retrospectively excluded.

| Proposed measure | Numerator / denominator or observation set | Interpretation |
|---|---|---|
| Safe resolution | C members with verified correct terminal disposition and no duplicate effects / all C at declared cut | Requires backend audit joined to attempt; client success event insufficient |
| Recorded rating share | C members authoritatively recorded once / all C | Separately report valid cancellation, reassignment/supersession, verified rejection, unresolved/unknown and incorrect/duplicate effects; reconcile categories under owner taxonomy |
| Unresolved share | C members without verified terminal disposition / all C | Escape is not resolution; retention/observation cut must be declared before exposure |
| Comprehension | Unprompted participant-scenarios with correct status AND permitted next action AND correct on-site-work interpretation / all assigned participant-scenarios | Separately report not completed/unassessable scenarios, never silently drop them; owner-operator and Admin strata |
| Time to correct understanding | First tap to independently assessed correct interpretation/action across all assigned participant-scenarios | Report unresolved/censored cases and count alongside duration distribution; no success-only timing claim |
| Burden diagnostics | Re-submission actions and routine status/help requests per C member; age distribution for all unresolved C members | Distinguish read-only checks from mutations, dialer launch from completed call |

Baseline, sample size, observation cut/window, effect target, named study/analytics owner and read date: UNKNOWN, to be set before any study. Match app version, role, network condition and booking group; record incoming mix. Operational attribution needs suitable controlled exposure, not a prototype or before/after anecdote.

## 1b. Guardrails

| Guardrail | Metric and denominator | Proposed stop-line / status |
|---|---|---|
| False success | Incorrect recorded-success displays / all result displays, with affected intents / C | Any observed false-success stops candidate for repair, carried from concept; ME-STOPLINE pending decider confirmation |
| Duplicate downstream effects | Intents with duplicate plan/payout/refund/message effects / C | Any duplicate financial mutation stops candidate, carried from concept; other thresholds unknown, ME-STOPLINE |
| Lost or unauthorized work | Lost captured intents, unauthorized replays, or wrong-assignee disclosures / C, each separately | No numeric tolerance invented; ownership and cut unknown |
| Status-check safety | Checks causing mutations or happy-code-attempt consumption / all status checks | Proposed zero allowed by SC INV-3; engineering invariant, not an observed rate |
| Remaining work/service protection | Participant-scenarios wrongly implying site departure / assigned scenarios; intents with blocked usable service or urgent-work interruption / C | No baseline or acceptable swing established; ME-STOPLINE |

## 2. Proposed funnel, not a currently observable production funnel

All proposed events below are ME-EVENT-TRUTH until implemented and verified. Use branch-specific rates; do not force unknown/rejection/partial into a success-only linear path. No wizard `screen_viewed` assumption.

| Journey state/edge | Entry definition | Proposed event / element under observation |
|---|---|---|
| default → loading | Explicit eligible final-rating submit locally captured | `rating_submit_requested` / primary submit |
| loading → receipt/unknown/offline/error/partial/success/blocked | A new disposition is actually presented | `rating_result_presented` / result slot; transport observation kept distinct from authoritative outcome |
| unknown/receipt/offline/stale/unavailable → loading | User requests supported authorized read-only reconciliation | `rating_result_check_requested` / primary check or refresh |
| reopen → lookup → disposition | Same authorized attempt recovered without mutation | `rating_attempt_resumed`, then result event / resumed result surface |
| any state → exit sheet → work or Stay | Deliberate escape or dismissal | `rating_exit_chosen` / existing exit boundary; does not close C |
| error → correction/safe replay; partial/blocked → required step | Supported authorized next action selected | `rating_next_action_selected` / sole primary location |

Each row identifies a design element to investigate. Loss between events alone cannot attribute causality to that element: telemetry loss, network and backend faults are competing explanations. ME-ATTRIBUTION remains open until research and system evidence distinguish them; no redesign to manufacture attribution.

## 3. Event/property contracts

Naming extends `AnalyticsTracker.kt:187–192` “Install funnel — Phase 2 completion gaps + mid-step actions”; existing `INSTALLATION_COMPLETED` is at line 155. English snake_case values, uppercase constants, scalar String/Int/Long/Boolean properties. No rename proposed; do not change legacy semantics silently.

Common proposed contract P: `event_id:String:durable emitter`, `attempt_id:String:agreed opaque logical-attempt mapping`, `task_ref:String:authorized opaque task mapping`, `schema_version:String:contract`, `app_version:String:build`, `role:String:authorized context`, `entry_source:String:navigation`, `operation_kind:String:submit/lookup/navigation`, `occurred_at_ms:Long:device clock with provenance`, `result_version:String:authoritative response when present`. Keep unavailable fields explicitly unknown; never manufacture identity or server timestamps. Preserve registry screen/module/funnel context only when actually populated; verify exact keys before wiring. Do not send names, phone numbers, happy codes or free-text server errors.

| Event | Status; properties beyond P | Fire point / tracker evidence |
|---|---|---|
| `rating_submitted` | Existing; current payload must be retained and inventoried before extension | CODE_TRUTH_REPORT V:3285–3301 confirms source call on non-throwing rating POST; runtime delivery unverified |
| `installation_completed` | Existing; current payload must be retained and inventoried before extension | Same source block; not independent evidence of task authority, activation, working service or payout |
| `rating_submit_requested` | New; `stars:Int:local selection`, `delivery_observation:String:transport` | Durable first capture before send; repeated taps tracked separately without new C member |
| `rating_result_presented` | New; `presentation_state:String:SC state`, `truth_kind:String:receipt/result/local_observation`, `freshness:String:source`, `disposition:String:authorized source`, `required_step_present:Boolean:schema` | After actual render of changed disposition, including uncertain and terminal; dedup by event_id, retain meaningful state changes |
| `rating_result_check_requested` | New; `check_trigger:String:user/reopen`, `write_permitted:Boolean:source` | Immediately before read-only lookup; never counts as submit |
| `rating_attempt_resumed` | New; `recovery_origin:String:authorized recovery source` | Only after same attempt identity recovered; failed recovery emits result unavailable/blocked without invented identity |
| `rating_exit_chosen` | New; `choice:String:stay/leave/dismiss`, `presentation_state:String:current state` | Existing exit boundary action; navigation only |
| `rating_next_action_selected` | New; `action:String:correct/safe_replay/required_step/work/help`, `authorization_basis:String:source code` | Actual selected permitted action; help launch not call completion |

Proposed contracts serve CleverTap and Firebase-compatible scalar types. Neither tracker console was inspected; dual delivery is NOT established. The funnel doctrine's FN-05 finding aid warns that historical DI bound CleverTap only and Firebase was dormant; verify current binding before asserting either sink. Source event calls establish code wiring only. Backend correctness ledger is a separate required instrument: join opaque attempt, canonical terminal disposition/version and each side-effect identity/result; analytics ingestion must never control replay or reconciliation.

## 4. Comprehension gate

Proposed moderated study: slow response, receipt-only, lost response/reopen, offline ambiguous-send, correctable versus terminal rejection, partial required on-site work, stale/conflicting response, cancellation/reassignment. Use Hindi small-screen presentation and stratify owner-operators/Admins; no actual participants tested.

Research ledger events (study records, not new app screens): `rating_scenario_exposed` establishes Reach; `rating_interpretation_assessed` records unprompted status/next-action/on-site-work answers against the fixture truth; `rating_scenario_action_observed` records correct permitted behavior. Completion, quiz completion, taps and dwell never establish understanding. A scenario passes only if all three meanings are correct without prompting; ambiguous or missing answers do not pass. CCR = passing participant-scenarios / all assigned participant-scenarios, with unassessable count separate. The agent contract's Samajh ≥90% is a proposed comprehension review gate here, not a baseline-derived target, product lock or result. Decider/research owner must ratify protocol, sample and gate before use. No comprehension quiz is added to the production flow.

## 5. Instrument-before-ship checklist — future guidance only

- [ ] Verify current event registry payloads, DI bindings and console arrival for every intended tracker; verifier: operator.
- [ ] Establish durable first-submit cohort identity, capture/upload and deduplication across offline/restart/device cases; verify missing-event accounting; verifier: operator.
- [ ] Demonstrate proposed events on every Journey branch without `screen_viewed` reliance; preserve legacy event continuity; verifier: operator.
- [ ] Join same-attempt backend dispositions and downstream effect ledger; prove lookup consumes no happy-code attempt and performs no mutation; verifier: operator.
- [ ] Verify cancellation, assignment loss, stale/late result and closed-Home recovery authorization against real app/backend; verifier: operator.
- [ ] Ratify study protocol, baseline, window, target/stop-lines, named owners and shared test calendar before exposure; verifier: operator.
- [ ] Collect unprompted comprehension and permitted-action observations, with all assigned scenarios accounted for; verifier: operator.

Prototype checks can establish simulator transitions, disabled repeats, escape behavior and fixture consistency. They cannot establish durable production identity, backend deduplication, actual Home reachability, tracker delivery, working service, real comprehension or operational lift.

## 6. Open flags and accounting

ME-EVENT-TRUTH: all new instrumentation and all runtime delivery unverified; legacy source calls only verified through CODE_TRUTH_REPORT. ME-DENOMINATOR: canonical identity, first local capture/upload completeness and observation cut absent. ME-STOPLINE: concept-derived stop conditions and proposed comprehension gate await decider. ME-OWNER/ME-WINDOW/ME-BASELINE: named owners, baseline, target, sample and window unknown. ME-CALENDAR: no shared test calendar consulted. ME-NAMING: proposed extensions require analytics registry owner review. ME-ATTRIBUTION: events alone cannot prove one-element causality. ME-LEADING-PROOF: no frozen leading-metric artifact supplied. Carry CD-SERVER/CD-REOPEN/J-RESOLVER; measurement does not close them.

Completed: bounded measurement proposal, source-call citation, proposed event/property/funnel/comprehension/guardrail definitions. No experiment, user research, app, device, network, backend or tracker console executed. All app build rules/tests N/A: documentation only. Only MEASUREMENT_SPEC.md written; no other lane edited, no subagents spawned.

Boundary/source accounting: read `00-shared/rulebook/README.md` (Boundary Map) in full; used it as routing index only. Read workflow-inventory's install-execution-wizard entry and workflow-funnel-doctrine §5 targeted FN rows as draft finding aids. Binding measurement obligations cited here come from `02-implementation-design-agent/agents/measurement-agent.md` R1–R6 and its output contract, read verbatim. The historical tracker-binding caveat is not upgraded to current runtime fact. Customer acquisition/First Recharge spine is N/A to this CSP final-rating subflow. Baseline was the coordinator-supplied local SHA; no remote origin refresh under the explicit no-network scope.
