# Exit OS — v1.11.1 (Locked) + Amendments Merged
### Draft for human review and locking — prepared by Agent 12.9 (rerun 2026-09-10)

> **What this document is:** the current locked Exit OS doc (v1.11.1), merged with every
> amendment found in `working_amendments/` for this OS, presented in the doc's own original
> §-numbered section format (§1 Objective through §13 Version History) — not a review
> report. Every place where the locked text and an amendment don't cleanly combine, or where
> this agent cannot determine the right call from source content alone, is marked inline
> with **[FOR HUMAN REVIEW — see #N]** and listed at the end. Nothing ambiguous has been
> silently resolved.
>
> Sources: Agent 1.9 (locked-doc read, rerun 2026-09-10 — now a full section-by-section
> transcription of the locked doc, superseding the 2026-09-07 metadata-only pass) and
> Agent 2.9 (amendment mapping, 2026-09-07, confirmed no pending amendment for this OS —
> that confirmation was relied on as-is for this rerun, per Agent 2.9's own status note).
> This agent does not re-read source repos itself — it works only from what Agents 1.9 and
> 2.9 recorded.
>
> **What changed in this rerun:** the prior draft (2026-09-07) carried §1–§3 and §5–§12 as
> disclosed content gaps because Agent 1.9's source context.md at that time held only
> document-level metadata. Agent 1.9 has since been re-run and its context.md now contains
> full section-by-section transcribed content for all 13 sections. This draft replaces every
> prior placeholder with that real content. The two pre-existing `[REQUIRES HUMAN DECISION]`
> gaps (RECON FIX-CRIT-022, RECON FIX-CRIT-024) are preserved below, now with their full
> surrounding context.

---

## Document header (as carried in the locked doc)

- **OS:** Exit OS
- **Version:** v1.11.1
- **Status:** LOCKED — April 6, 2026 (per the doc's own header)
- **Version-history note:** the doc's own Version History table lists its *own* v1.11.1
  entry as dated **2026-04-14** ("OS Reconciliation fix phase") — eight days after the
  header's stated lock date of April 6, 2026. This is an internal dating inconsistency in
  the locked doc itself, not something introduced by this merge. **[FOR HUMAN REVIEW — see
  #1]**
- **Lineage:** Steps 1–7 (Jan–Feb 2026) through v1.11.1 (2026-04-14), 15 dated entries
  total — this OS has already been through multiple internal "RECON" (reconciliation)
  passes prior to this draft.
- **Section shape:** 13 §-numbered sections, §1 Objective through §13 Version History —
  this is the OS's own house format, distinct from the OSTF Template v1 mandated 13-section
  shape (per Agent 1.9's read). No cross-OS format standardization is applied here; this
  draft keeps Exit OS's own shape.
- **Upstream inputs per header:** Quality OS v1.15, Enforcement OS v1.10, Compensation OS
  v2.5, Asset Custody OS v1.11, Demand & Allocation OS v1.9, Capacity & Coverage OS v1.9,
  Connection Lifecycle OS v1.7.
- **Downstream consumers per header:** Payment OS v3.4, Asset Custody OS v1.11, Demand &
  Allocation OS v1.9, Compensation OS v2.5, Capacity & Coverage OS v1.9, Data Access &
  Dashboard OS, Connection Lifecycle OS v1.7.

## Amendment status for this merge

**Confirmed: no pending amendment exists for Exit OS.** Agent 2.9 checked the full
`working_amendments/` tree by content, plus a repo-wide search for "Exit OS"/"Exit_OS";
every hit found was an incidental phrase match in unrelated files (e.g. "exit settlement" in
Payment SD drafts), not a real Exit OS amendment. Consequently **this merge has nothing to
fold in** — the sections below reproduce the locked v1.11.1 content as Agent 1.9 read it (now
fully transcribed), with no amendment-driven changes anywhere in the document.

---

## §1 — Objective

Exit OS exists to deterministically govern the lifecycle of a CSP exit as a bounded, per-CSP
state machine, ensuring controlled relationship closure without discretion while preserving
customer access and system fairness. It produces a monotonic Exit State progression and
emits the required cross-OS signals to complete closure.

**One-line lock:** "Exit OS closes a CSP relationship deterministically and within bounded
time."

## §2 — Scope & Boundary

**Does (2.1):** accepts exit triggers (voluntary CSP declaration, B1 system-viability
signals, B2 integrity-verification signals); classifies exit type (Voluntary / B1 System
Viability / B2 Integrity Termination); tracks risk posture (R0/R1/R2) as an orthogonal
overlay; manages per-CSP exit state progression S0→S1→S2→S3→S4→S5→S6; supports B1 abort
before S4 (EXIT_ABORTED); activates system levers across five classes per risk-state
compatibility rules; emits deterministic cross-OS triggers to 8 downstream OSes; manages
exit timers with SPR-governed durations and extension rules; drives exit to terminal closure
(S6) within bounded time (P36 absolute cap); manages re-entry governance post-S6; manages U2
bounded handling with ZONE_SUPPLY_EXHAUSTED auto-deactivation; maintains per-exit audit trail
(timestamps, triggers, state transitions).

**Does NOT (2.2):** compute entitlement/bonus (Compensation OS); move money or execute
wallet mutations (Payment OS); determine custody truth or classify device condition (Asset
Custody OS); interpret SLA state or compute quality scores (Quality OS); determine
enforcement posture or classify FPV (Enforcement OS); execute re-routing math or demand
allocation (D&A OS); compose/send user or partner messages (PCA / Connection Lifecycle OS
v1.5); perform customer persuasion, retention, or win-back; rely on partner cooperation for
state progression; make discretionary decisions at any point.

**Design principles (2.3):** priority order in exit scenarios is (1) preserve user access to
internet service, (2) preserve fairness of choice and prevent coercion/deception/capture, (3)
speed of continuity — only where (1) and (2) are not compromised. Platform-protection scope:
prevents coercive capture, premature capture, deceptive capture; allows clean off-platform
continuation after exit. System design assumes adversarial partner behavior as a valid
scenario, uses only system-verifiable signals, produces deterministic actions that teams
execute (not decide), and treats exit as a valid system outcome, not a failure or punishment.

**Boundary invariants (2.4):** Exit OS starts when an exit trigger fires (no pre-exit
observation role) and ends when S6 is reached and post-exit monitoring initiates. May only
mutate Exit State Records and emit cross-OS triggers. Partner obstruction never blocks state
progression. Humans cannot initiate, delay, or block exits except via formal system
declaration events (voluntary exit only) — once declared, no human can delay, block, or
reverse.

## §3 — Primitives Implemented

- **P4 — Risk Centralization:** exit risk is system-owned; partner cannot extend, pause, or
  override timers.
- **P6 — Pattern-Based Enforcement:** R0→R1 requires a pattern; R2 requires a single verified
  proof.
- **P8 — Role-Appropriate Visibility:** CSP sees state declarations and timeline but cannot
  see risk classification or internal thresholds.
- **E1 — No Retroactive Changes:** forward-only, irreversible transitions.
- **E2 — No Discretionary Deductions:** base earnings continue through S5; no manual
  clawback.
- **E3 — No Invisible Starvation:** user always informed when experience may change.
- **F1 — Income Predictability:** base earnings protected throughout exit; settlement at a
  defined cycle boundary.
- **F4 — Transparency:** full audit trail; no free-text justifications.

## §4 — Exit Taxonomy, Risk Model & State Machine

This is the core of the OS.

### 4.1 — Exit classes

- **Voluntary:** partner declaration via system; notice-eligible by default; abortable
  before S4 per BDN-EX-01; subject to risk override.
- **B1 — System Viability:** system-measured viability failure; notice-eligible by default;
  abortable before S4; does not imply wrongdoing.
- **B2 — Integrity Termination:** verified adversarial behavior; not notice-eligible;
  immediate; non-progressive; not abortable.

Exit-type classification is irreversible once set.

### 4.2 — Risk states, orthogonal overlay

- **R0 — Cooperative:** no adverse signals, default entry.
- **R1 — Uncertain:** early-warning patterns: ≥N in T window, or cross-domain ≥2 domains.
- **R2 — Hostile:** verified adversarial behavior; single verified artifact; immediate.

Escalation rules: one-way within an exit cycle; resets only after S6; R2 can trigger at any
state after S1; outcome signals cannot independently trigger R1; R1 grace runs concurrently
with the notice timer.

### 4.3 — Risk signal domains

R0→R1 is behavioral/pattern-based across three domains:

- Responsiveness Degradation (repeated non-acknowledgement, threshold P25: N in T window,
  grace P28)
- Task Non-Completion (repeated failure to complete tasks, threshold P26, grace P29)
- Workflow Evasion (view-without-execute events, threshold P27, grace P30)

Cross-domain rule: signals from ≥2 domains in overlapping windows → immediate R1.

R1→R2 is integrity/proof-based: coercive capture, premature capture/V5 violation, deceptive
capture, operational obstruction, fraud/abuse — a single verified event → immediate R2.

### 4.4 — Exit type × risk state matrix

Voluntary/R0, Voluntary/R1, B1/R0, B1/R1 all follow the full path S0→S1→S2→S3→S4→S5→S6 (R1
= "allowed, monitored"). Voluntary/R2 and B1/R2 skip notice: S0→S1→S3→S4→S5→S6. B2/Any never
gets notice: S0→S1→S3→S4→S5→S6. Mid-exit escalation: S2 --[R2 detected]--> S3 (remaining
notice forfeited).

### 4.5 — Canonical exit states

- **S0 ACTIVE** — normal operation, no exit in progress.
- **S1 EXIT_DECLARED** — exit intent/trigger recorded; irreversible except B1 abort before
  S4.
- **S2 NOTICE_PERIOD** — advance-notice window; routing/visibility unchanged; exists only if
  exit type allows notice AND risk != R2.
- **S3 ROUTING_RESTRICTED** — exit-mode isolation begins; routing controls and visibility
  restrictions activate; S3 timeout (P_EX_S3_TIMEOUT) ensures progression.
- **S4 EXECUTION** — re-routing and migration executed; system-only execution under R2; S4
  is **the point of no return** — no abort past this point.
- **S5 OFFBOARDING** — final disengagement; all routing stopped; settlements and asset
  reconciliation happen here; S5 has an **absolute cap at P36** — forced closure to S6.
- **S6 EXIT_COMPLETE** — terminal; partner removed from system graph; risk state reset;
  post-exit monitoring initiated.

### 4.6 — State transition rules (verbatim logic)

```
S0 -> S1 : Voluntary declaration, OR B1 threshold breached, OR B2 verified
S1 -> S2 : Exit type allows notice AND risk != R2
S1 -> S3 : B2 exit (no notice), OR risk = R2 at S1
S1 -> S0 : B1 abort (EXIT_ABORTED) — before S4 only, if no irreversible actions taken
S2 -> S3 : T_notice expires, OR R2 detected during S2
S2 -> S0 : B1 abort (EXIT_ABORTED) — before S4 only
S3 -> S4 : T_restrict expires OR P_EX_S3_TIMEOUT reached (forced progression)
S3 -> S0 : B1 abort (EXIT_ABORTED) — before S4 only
S4 -> S5 : All users processed, OR T_execute expires, OR no viable transitions remain
S5 -> S6 : time_in_S5 >= P36 (forced closure), OR custody resolved AND settlement
           complete (whichever first)
```

### 4.7 — B1 abort window

Voluntary/B1 exit is abortable before S4 (reallocation start); once S4 begins, exit is
irreversible. S0-S3: CSP may request abort; system evaluates; if no irreversible actions
taken → EXIT_ABORTED and CSP returns to its previous operational state. S4+: exit is
irreversible — connections being reallocated, abort would create split-state.
T_COOLOFF_ABORT is a mandatory waiting period before a new B1 can be initiated after an
abort, to prevent gaming.

> **[REQUIRES HUMAN DECISION] — RECON FIX-CRIT-022 (irreversible-action enumeration)
> [FOR HUMAN REVIEW — see #2]:** the doc proposes that S1→S0 abort is permitted if and only
> if ALL of: (1) no custody release event (CUSTODY_CONFIRMED with custody_type =
> "EXIT_RELEASE") has been emitted; (2) no settlement signal has been sent to Payment OS;
> (3) no REALLOCATION_TRIGGERED event has been emitted for this exit; (4)
> EXIT_STAGE_CHANGED with stage >= S3 has not been emitted. The doc explicitly flags this as
> unconfirmed: "Confirm the complete list of irreversible actions for the S1 abort gate."

### 4.8 — Concurrent exit trigger resolution, B-EX-2

If B1 and Voluntary triggers fire simultaneously for the same CSP, resolution is
first-write-wins with temporal ordering — the first-recorded trigger (by timestamp) sets
exit_type immutably; the second is rejected (no override, no merge, no escalation of type).
**Deterministic tie-break (EX-J1, v1.9):** on identical timestamps, lexicographic ordering of
trigger_id (UUID string) — lower trigger_id wins. exit_type is set at S1 and immutable per
INV-EXO-05. Risk state may still escalate independently per §4.2.

### 4.9 — S3 reallocation timeout

P_EX_S3_TIMEOUT bounds S3 (reallocation preparation) before automatic progression to S4. At
timeout: emit REALLOCATION_TIMEOUT_REACHED; system proceeds to S4 regardless; if D&A has not
completed a reallocation plan, the system allocates from available options (may include the
U2 path).

### 4.10 — S4 completion gate

S4→S5 fires when ANY of: (1) all users in the transition queue processed; (2) T_execute
timer expires (hard cutoff, no extensions); (3) no further viable transitions exist —
system-signal-only (Coverage OS alternate = false AND all users at terminal status). No human
may declare "no viable transitions remain"; if system signals are unavailable, condition (3)
is disabled.

### 4.11 — S5 completion gate and forced closure

S5→S6 fires via the **primary path** — CUSTODY_CONFIRMED from Asset Custody OS v1.11
filtered on custody_type == "EXIT_RELEASE" (all devices terminal) AND settlement complete
(Tranche 1 + Tranche 2) — or the **forced closure path (BDN-EX-05)**: after P36, S6 fires
regardless of settlement completion.

Forced closure rules: (1) S5 has an absolute cap, time_in_S5 >= P36 → S6 fires, no
extension; (2) a pre-closure snapshot records custody_status (resolved | written_off per
BDN-ACS-01), settlement_status (complete | partial | pending), final_liability,
residual_due; (3) unresolved settlement does not block S6 — settled = whatever completed
within P36, unpaid = POST_EXIT_RECOVERABLE_DUE, unrecoverable → write-off candidate; (4) S6
is terminal for participation, not accounting — accounting items persist in Payment OS; (5)
EXIT_COMPLETED carries exit_financial_status in {CLEAN, RESIDUAL_DUE, WRITTEN_OFF}; (6)
S5_ESCALATED + P36 reached → forced S6.

**Custody gate:** write-off (DEVICE_WRITE_OFF_CONFIRMED per BDN-ACS-01) satisfies the
custody gate as an alternative to RETURNED, for Tranche 2 deposit settlement.

> **[REQUIRES HUMAN DECISION] — RECON FIX-CRIT-024 (settlement completion signal)
> [FOR HUMAN REVIEW — see #3]:** "Settlement completion signal event is not defined. Payment
> OS emits no signal that Exit OS can gate S5→S6 on. Until resolved, S5→S6 will rely solely
> on the P36 forced closure timeout." Two options on the table: (A) define a new
> PAYMENT_SETTLEMENT_COMPLETED event in Payment OS, or (B) use EXIT_STAGE_CHANGED as a
> bidirectional handshake. This matches Agent 1.10's read of Payment Settlement OS, which
> confirms from the other side that it does NOT emit EXIT_COMPLETED and that the
> settlement-completion signal is undefined in that doc too (its own RECON
> FIX-HIGH-026/FIX-CRIT-024 note).

### 4.12 — U2 bounded handling

Connections in U2 (temporarily unavailable, no serving CSP) are time-bounded by
P_U2_MAX_DAYS; after expiry, connections auto-deactivate with CL OS deactivation_reason =
ZONE_SUPPLY_EXHAUSTED. Downstream effects: no CSP penalty in Compensation (system-caused);
user-facing visibility message "Service unavailable — no provider in your area"; analytics
classify this as zone-churn, separate from voluntary churn. Customers deactivated with
ZONE_SUPPLY_EXHAUSTED get reentry_priority = HIGH in D&A's ZONE_REACTIVATION_POOL and are
reconnected first when the zone recovers. ZONE_INACTIVE is a terminal zone state in Capacity
OS requiring zero CSPs for ≥ P_ZONE_INACTIVE_PERSISTENCE, no pipeline, no candidates —
reversible if conditions change, which re-activates ZONE_REACTIVATION_POOL.

### 4.13 — Re-entry after S6

S6 is terminal for the exit lifecycle; re-entry is fresh onboarding, not reinstatement.
Eligibility is deterministic based on prior exit conditions, outstanding liabilities
(POST_EXIT_RECOVERABLE_DUE), and exclusion status. Integrity-exited CSPs (B2/FPV) are
excluded — no re-entry, no appeal. Voluntary-exited CSPs are eligible after
T_COOLOFF_REENTRY plus onboarding gates. Performance-exited CSPs (B1 forced) are eligible
with additional scrutiny and prior CI history visible. No prior allocation, quality score, or
zone assignment carries over — clean start.

### 4.14 — Key principles

Single canonical state machine (no forks by exit type, risk state, zone type, or partner
size); monotonic forward-only progression (no reversals, no discretionary pauses except B1
abort before S4); risk does not change state order — it determines S2 existence, execution
mode, and lever availability; irreversibility rule — once S4 begins, no withdrawal, and
re-entry requires fresh onboarding.

## §5 — Parameters & Thresholds

### 5.1 — State timers

Notice period P23 (S2 duration) = 14 days, shortenable at CSP request. Routing restriction
P31 (S3 duration) = 3 days. S3 reallocation timeout P_EX_S3_TIMEOUT = TBD. Execution window
P32 (S4 max, hard cutoff) = 21 days. Offboarding window P33 (S5 base duration) = 7 days.
Offboarding extension cap P36 (max total S5 duration, absolute cap / forced S6) =
SPR-governed. Post-exit monitoring P34 (T_monitor from S6) = 90 days (max 180). Abort
cooloff T_COOLOFF_ABORT = TBD. Re-entry cooloff T_COOLOFF_REENTRY = TBD. U2 max duration
P_U2_MAX_DAYS = TBD.

### 5.2 — B1 viability thresholds

Routing viability failure P37 = N=5 consecutive routing failures in T=7 days. Capability
viability failure P38 = M=3 ignored system alerts in T=14 days. Note: P39 (B1 economic
viability trigger) is explicitly removed and no longer referenced (confirmed again at v1.11
changelog).

### 5.3 — R1 pattern thresholds

Responsiveness Degradation P25 = N3/T7days, grace 48h. Task Non-Completion P26 = N2/T5days,
grace 24h. Workflow Evasion P27 = N4/T10days, grace 72h.

Parameter-key note: §5 keys are OS-local shorthand; canonical SPR-registered IDs are
P23-P39, P132-P134, P170-P172, P203 — code/cross-OS references must use SPR canonical
P-numbers. Grace-window mapping to SPR: responsiveness grace = P170, task grace = P171,
workflow evasion grace = P203.

### 5.4 — R2 threshold

Single verified artifact, immediate escalation, no batch delay.

## §6 — Wave Assignment & Dependencies

Wave 2 (Levers + Lifecycle); can operate in degraded mode with pre-defined fallback
playbooks until Allocation and Coverage lock.

**Upstream (6.2):** Quality OS v1.15 — SLA state (locked); Enforcement OS v1.10 — FPV
verified signal for B2 (locked); Asset Custody OS v1.11 — CUSTODY_CONFIRMED filtered on
custody_type == "EXIT_RELEASE", the S5 gate (locked); Payment OS v3.4 — settlement-complete
signal, the other S5 gate (locked, but see the FIX-CRIT-024 gap above — the signal itself is
undefined); Demand & Allocation OS — routing failure count, zone supply (pending); Capacity &
Coverage OS — alternate partner availability (pending); CI OS v1.6 — CI_EXIT_RECOMMENDED,
CI_TERMINATED_BY_EXIT (locked).

**Downstream (6.3):** D&A OS reads routing reduce/freeze/reroute triggers; Compensation OS
v2.5 reads the exit-settlement trigger; Asset Custody OS v1.11 reads the exit-triggered
retrieval trigger; Payment OS v3.4 reads EXIT_TRIGGER_SETTLEMENT (TRANCHE_1/TRANCHE_2 via
discriminator) plus T_offboard extension; Capacity & Coverage OS reads the supply-graph
removal trigger; Data Access & Dashboard OS reads visibility restrictions; Connection
Lifecycle OS v1.7 reads user state changes (U0/U1/U2), SYSTEM_DEACTIVATION, EXIT_INITIATED.

## §7 — Interface Contract

This is the section Payment Settlement OS and others depend on.

### 7.1 — Reads-from

Quality OS v1.15 — QUAL_STATE_NON_COMPLIANT sustained (B1 capability trigger),
QUAL_STATE_AT_RISK sustained (B1 early warning), QUAL_STATE_INSUFFICIENT_DATA (excluded from
sustained NON_COMPLIANT window counting — skipped, not counted as compliant or
non-compliant). Enforcement OS v1.10 — ENFORCEMENT_POSTURE_UPDATED (B2 trigger; Exit OS
derives its PRE_EXIT trigger from the event's `posture_state` + `dominant_track` fields).
Demand & Allocation OS — ALLOC_STATE_ROUTING_FAILURE (B1 routing trigger),
ALLOC_STATE_ZONE_SUPPLY (zone routing assessment condition). Capacity & Coverage OS —
COVERAGE_STATE_ALTERNATE_AVAILABLE (re-routing eligibility condition at S4). Asset Custody OS
v1.11 — CUSTODY_CONFIRMED with custody_type == "EXIT_RELEASE" (S5 gate: confirms device
custody resolved). Payment OS v3.4 — settlement-complete signal **[EVENT NAME UNDEFINED —
RECON FIX-CRIT-024, see #3]** (S5 gate). CI OS v1.6 — CI_EXIT_RECOMMENDED (input: CI
recommends exit initiation), CI_TERMINATED_BY_EXIT (input: CI acknowledges exit-driven
termination).

### 7.2 — Writes-to

The emissions Payment OS and other downstream OSes consume:

- D&A OS: EXIT_STAGE_CHANGED on S3 entry (DAS derives routing taper/freeze from
  `exit_stage`; S3 entry → taper, R2 or B2 → freeze) and on S4 entry (derives re-routing
  execution).
- Compensation OS: EXIT_TRIGGER_SETTLEMENT on S5 entry — final exit settlement trigger, the
  sole signal to Compensation for exit settlement (upside concept removed per
  B-CO-1/B-CO-2).
- Asset Custody OS: EXIT_STAGE_CHANGED on S5 entry — ACS derives the retrieval trigger from
  `exit_stage`, initiating retrieval for all CSP devices.
- **Payment OS: EXIT_TRIGGER_SETTLEMENT on S5 entry / custody confirmation received (or
  write-off)** — settlement to Payment OS, with a `settlement_type` discriminator
  (`TRANCHE_1` / `TRANCHE_2`) identifying the tranche; this replaces the prior deprecated
  EXIT_TRIGGER_TRANCHE_1 and EXIT_TRIGGER_TRANCHE_2 signals. Also **Payment OS:
  EXIT_STAGE_CHANGED on T_offboard expiry without gate** — PS derives an offboard extension
  from `exit_stage`, extending by P35 up to P36. (This is exactly the pairing Payment
  Settlement OS's own read, §7 of its locked doc, describes as its trigger for entering
  SETTLING and for the forced-S6/POST_EXIT_RECOVERABLE_DUE path.)
- Capacity & Coverage OS: EXIT_STAGE_CHANGED on S6 entry — CCS derives supply removal,
  removing the partner from the supply graph.
- Data Access & Dashboard OS: EXIT_STAGE_CHANGED on S3 entry (R1: aggregate visibility) or
  R2 (none) — RMS derives visibility restriction adjustment.
- CL OS v1.7: EXIT_TRIGGER_USER_STATE_CHANGE on S3 or S4 (U0/U1/U2 updates); SYSTEM_
  DEACTIVATION on S4 reroute failure or B2 immediate (per-connection deactivation).
- D&A, Capacity, Visibility: EXIT_ABORTED on B1 abort before S4 — restores routing, capacity,
  visibility status (no upside restore; upside concept removed per B-CO-1/B-CO-2).
- CI OS v1.6: EXIT_INITIATED on S1 entry — notifies CI OS that exit has been declared.
- Onboarding Service: CSP_REENTRY_EVALUATED, CSP_REENTRY_APPROVED, CSP_REENTRY_DENIED on
  re-entry evaluation.
- XS: REALLOCATION_TIMEOUT_REACHED on S3 timeout — forces S4 progression.

**Signal-to-event mapping clarification:** the EXIT_TRIGGER_* names in the table above are
OS-level behavioral-contract labels, not standalone ESR event types. On the actual event bus
they are delivered via `EXIT_STAGE_CHANGED` (ESR §3.4) or direct service calls (e.g.
SYSTEM_DEACTIVATION to CLS). Downstream services derive trigger semantics from `exit_stage`,
`exit_type`, and stage-specific payload fields.

**SYSTEM_DEACTIVATION emission contract:** Exit OS is the sole OS-level emitter of
SYSTEM_DEACTIVATION into CL OS. Payload: event_id (UUID), event_type (SYSTEM_DEACTIVATION),
event_version ("1.0"), source_os (EXIT_OS), trigger_os (EXIT_OS), connection_id,
exit_csp_id, trigger_reference_id, exit_state, deactivation_reason
(EXIT_REALLOCATION_FAILURE or ENFORCEMENT_TERMINAL_ACTION), timestamp. Rules: one event per
connection_id (batch prohibited); Scenario A (reallocation failure) emitted after reroute
attempt fails, at/after S4; Scenario B (B2 termination) emitted immediately upon B2 trigger;
valid for any non-terminal connection state; CL OS transitions to PENDING_DEACTIVATION.

### 7.2.1 — Event payload specifications (EX-F1/F2/F3, v1.9)

Full field-level schemas defined for:

- **EXIT_INITIATED:** event_id, event_type, csp_id, exit_type, initiated_at, correlation_id.
- **EXIT_ABORTED:** event_id, event_type, csp_id, abort_stage [S1/S2/S3], aborted_at,
  abort_reason [B1_VIABILITY_RESTORED/CSP_WITHDRAWAL], correlation_id.
- **EXIT_TRIGGER_USER_STATE_CHANGE:** event_id, event_type, connection_id, csp_id,
  target_user_state [U0/U1/U2], exit_state [S3/S4], triggered_at, correlation_id.
- **CSP_REENTRY_EVALUATED/APPROVED/DENIED:** event_id, event_type, csp_id, prior_exit_type,
  evaluation_result [ELIGIBLE/INELIGIBLE, EVALUATED only], denial_reason
  [INTEGRITY_EXCLUSION/OUTSTANDING_LIABILITY/COOLOFF_NOT_MET, DENIED only], evaluated_at.
- **REALLOCATION_TIMEOUT_REACHED:** event_id, event_type, csp_id, timeout_duration,
  connections_pending, triggered_at, correlation_id.
- **EXIT_STAGE_CHANGED** payload (inlined from ESR v2.26 §3.4 for OS self-containment):
  csp_id, previous_stage (S0-S6), new_stage (S0-S6), stage_reason (string), transitioned_at.

Governance: downstream contracts must declare which stages they consume — open-ended
subscription is not permitted. ESR alignment note: if ESR is updated, this section must be
updated in the same change request.

### 7.3 — Write-back prohibition

Exit OS never writes to Quality OS or Enforcement OS.

### 7.4 — Circularity assessment

All circular dependencies have declared cycle-breaking mechanisms; no real-time circular
triggers. Exit <-> CL OS is bidirectional (Exit writes EXIT_INITIATED/SYSTEM_DEACTIVATION/
user-state changes; reads CI_EXIT_RECOMMENDED/CI_TERMINATED_BY_EXIT) but acyclic — CI
signals are input triggers, not responses to Exit's own emissions.

## §8 — Invariants (16 total)

- **INV-EXO-01** Single Canonical State Machine — one machine for all exits, risk overlays
  behavior.
- **INV-EXO-02** Monotonic Forward-Only Progression — no reversals, no discretionary pauses;
  waiting on gates with timer-driven escalation is permitted; B1 abort before S4 is the sole
  exception.
- **INV-EXO-03** Risk Monotonicity — one-way within an exit cycle.
- **INV-EXO-04** No Human Discretion in Transitions, except voluntary declaration via a
  formal system event.
- **INV-EXO-05** Exit Type Immutability — once classified, cannot change.
- **INV-EXO-06** Partner Obstruction Cannot Block Progression.
- **INV-EXO-07** Base Earnings Protection through S5.
- **INV-EXO-08** User Silence Prohibition during disruption.
- **INV-EXO-09** Timer Determinism — all timers SPR-governed.
- **INV-EXO-10** S5 Gate Completeness — S5→S6 requires custody + settlement OR the P36
  absolute cap (forced closure).
- **INV-EXO-11** No Retroactive Exit Actions — S6 cannot be reopened.
- **INV-EXO-12** System-Verifiable Signals Only.
- **INV-EX-12** S4 Is the Point of No Return — once reallocation begins, no abort, no
  reversal; structural boundary.
- **INV-EX-13** S5 Cannot Exceed P36 — custody and settlement resolved to maximum extent
  within the window; residual converts to POST_EXIT_RECOVERABLE_DUE; exit must close.
- **INV-EX-14** Exit Financial Status Is Explicit — every EXIT_COMPLETED carries
  exit_financial_status: CLEAN, RESIDUAL_DUE, or WRITTEN_OFF.
- **INV-EXO-13** Re-Entry Requires Fresh Onboarding — no expedited path, no legacy
  privilege.

## §9 — Trade-offs (6 total)

- **TRD-EXO-01** single state machine vs less per-type control (S2 conditional existence +
  lever-risk matrix suffice).
- **TRD-EXO-02** risk as orthogonal overlay vs harder reasoning (matrix is
  finite/deterministic).
- **TRD-EXO-03** hard T_execute cutoff vs some users entering U2 (U2 has defined resolution,
  bounded by P_U2_MAX_DAYS).
- **TRD-EXO-04** T_offboard with P36 absolute cap and forced closure vs exit can extend then
  force-close (protects CSP financial rights while ensuring exit finality).
- **TRD-EXO-05** R2 single-event threshold vs higher false-positive risk (verification
  standard mitigates).
- **TRD-EXO-06** 90-day post-exit monitoring vs monitoring cost (uses only
  system-verifiable signals, expires automatically).

## §10 — Structural Assumptions (6 total)

- **ASM-EXO-01** exit triggers exist upstream (Quality, Enforcement, Compensation locked;
  D&A pending, stub interface).
- **ASM-EXO-02** re-routing/migration infrastructure exists (S4 completion gate is the
  backstop).
- **ASM-EXO-03** single exit per CSP at any time (higher-severity trigger absorbed as risk
  escalation).
- **ASM-EXO-04** field ops capacity for retrieval (T_offboard extensions buffer; P36 forced
  closure is the ultimate backstop).
- **ASM-EXO-05** PCA infrastructure for communications (state progression not blocked by PCA
  failure).
- **ASM-EXO-06** D&A and Capacity OSes will lock (degraded mode with pre-registered fallback
  playbooks meanwhile).

## §11 — Feedback Loops

Participates in LOOP-SYS-04 (terminal stage — enforcement/viability drives Exit to closure;
custody confirmation feeds Payment Tranche 2) and LOOP-FPV-01 (B2 integrity → immediate
exit; resolution mechanism for verified FPV). Self-correction signal: R1 detection during S2
tightens monitoring, R2 triggers the fast path — the risk overlay is itself a
self-correction mechanism. Does NOT participate in LOOP-SYS-01 (quality self-correction),
LOOP-SYS-02 (enforcement recovery), LOOP-SYS-03 (carry-fee).

## §12 — Failure Modes & Rollback (7 modes)

- **FM-EXO-01** custody confirmation never arrives → T_offboard extends, forced S6 at P36,
  unresolved becomes POST_EXIT_RECOVERABLE_DUE.
- **FM-EXO-02** settlement fails → Payment retries, forced S6 at P36, unresolved tracked as
  POST_EXIT_RECOVERABLE_DUE.
- **FM-EXO-03** R2 during S2 → immediate S2→S3, notice forfeited.
- **FM-EXO-04** B1 trigger during active voluntary exit → absorbed, risk may escalate, type
  unchanged.
- **FM-EXO-05** no alternate supply in zone at S4 → users classified U2, bounded by
  P_U2_MAX_DAYS then ZONE_SUPPLY_EXHAUSTED auto-deactivation.
- **FM-EXO-06** evidence dispute for R2 → irreversible within the exit; dispute affects
  re-entry treatment only.
- **FM-EXO-07** PCA failure → state progression continues, communication gap logged, retry
  via alternate channel.

**Rollback protocol:** no exit state transition is ever reversed (except B1 abort before
S4); no risk escalation is ever downgraded within an exit; S5's absolute cap P36 forces S6
with POST_EXIT_RECOVERABLE_DUE for unresolved amounts; timer extensions are the only
variable; all corrections carry audit provenance.

## §13 — Version History

15 dated entries, Steps 1-7 (Jan-Feb 2026, incremental build) through v1.11.1 (2026-04-14,
"OS Reconciliation fix phase" — event payload schemas added/corrected against ESR v2.27,
cross-OS event registrations, parameter fixes, version reference sweep, type
standardizations).

Key structural milestones:

- **v1.7 (2026-03-19)** added B1 abort window, re-entry governance, S3 reallocation
  timeout, U2 bounded handling, and S5 forced closure in one amendment pass (BDN-EX-01
  through 05).
- **v1.8 (2026-04-06)** removed the upside-pause concept entirely (B-CO-1/B-CO-2) and added
  first-write-wins concurrent-trigger resolution (B-EX-2, §4.8).
- **v1.9 (2026-04-06)** added the deterministic tie-break (EX-J1) and event payload specs
  (EX-F1/F2/F3).
- **v1.11 (2026-04-08)** canonicalized signal names (ENFORCE_TRIGGER_PRE_EXIT →
  ENFORCEMENT_POSTURE_UPDATED; EXIT_TRIGGER_TRANCHE_1/2 → EXIT_TRIGGER_SETTLEMENT;
  EXIT_TRIGGER_* → EXIT_STAGE_CHANGED) and removed the B1 economic-viability trigger
  (COMP_STATE_CONTRIBUTION_MARGIN, i.e. P39).

**Cross-OS version dependency table confirms:** Quality OS v1.15 (SLA for B1), Enforcement
OS v1.10 (FPV for B2), Compensation OS v2.5 (reads margin for B1, receives exit settlement),
Payment OS v3.4 (receives Tranche 1/2, provides settlement as S5 gate), Asset Custody OS
v1.11 (receives retrieval, provides custody confirmation — write-off satisfies the gate),
SPR v1.1 (all timers P23-P39+), D&A OS v1.9, Capacity & Coverage OS v1.9, CL OS v1.7.

**Appendices referenced but not embedded in the locked doc:** Appendix A Exit Playbooks
v1.2, Appendix B Partner-Facing Exit Policies v1.1, Appendix C User Continuity Protocols
v1.2, Appendix D Post-Exit Monitoring v1.1, Appendix E System Lever Inventory v1.1 — these
exist as separate documents; Agent 1.9's scope was the single locked Exit OS file only, so
these were not fetched and remain out of scope for this merge as well.

---

## For human review (every item this agent could not resolve from source content alone)

1. **Lock-date vs. version-history-date inconsistency.** The locked doc's header states
   "LOCKED — April 6, 2026," but the document's own Version History table (§13) dates its
   v1.11.1 entry 2026-04-14 — eight days later. This is an internal inconsistency in the
   locked doc itself; Agent 1.9 flagged it but did not (and this agent cannot) determine
   which date is authoritative. — Document header / §13
2. **§4.7 — irreversible-action enumeration remains unresolved.** Carried forward from the
   locked doc's own `[REQUIRES HUMAN DECISION]` marker (RECON FIX-CRIT-022): whether the
   4-condition list (no custody release event, no settlement signal sent, no
   REALLOCATION_TRIGGERED emitted, no EXIT_STAGE_CHANGED >= S3 emitted) is the complete and
   correct gate for permitting S1→S0 abort. No amendment addresses it (none exist for this
   OS). A human needs to confirm or revise this enumeration. — §4.7
3. **§4.11 / §7.1 — settlement completion signal remains unresolved.** Carried forward from
   the locked doc's own `[REQUIRES HUMAN DECISION]` marker (RECON FIX-CRIT-024): no event is
   defined for Payment OS to signal settlement completion to Exit OS; S5→S6 currently relies
   solely on the P36 forced-closure timeout for this leg of the gate. Two named options in
   the doc: (A) new PAYMENT_SETTLEMENT_COMPLETED event, or (B) bidirectional
   EXIT_STAGE_CHANGED handshake. Cross-checked against Payment Settlement OS's own
   locked-reader context (Agent 1.10): that OS's doc independently confirms it does NOT emit
   EXIT_COMPLETED and flags the same signal as undefined from its side (its own RECON
   FIX-HIGH-026/FIX-CRIT-024) — this is a live, two-sided gap, not a one-sided omission. No
   amendment addresses it (none exist for this OS). — §4.11 / §7.1

**Also worth the reviewer's attention, not a merge conflict:** Agent 2.9 confirmed there is
no pending amendment for Exit OS at all, so this draft's only unresolved content is the two
pre-existing, self-flagged `[REQUIRES HUMAN DECISION]` gaps in §4 (items #2 and #3 above) plus
the header/version-history dating inconsistency (item #1) — none of which are introduced by
this merge, and none of which relate to amendment activity. Appendices A–E (§13) referenced
by the locked doc were out of scope for Agent 1.9's read and are not represented here; this
is a scope note, not flagged as a numbered review item since no amendment or locked-doc
content conflicts on it.
