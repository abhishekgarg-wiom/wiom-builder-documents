# Capability Intervention OS — v1.6.1 (Locked) + Amendments Merged
### Draft for human review and locking — prepared by Agent 12.2 (rerun 2026-09-10)

> **What this document is:** the current locked Capability Intervention OS doc (v1.6.1),
> merged with every amendment found in `working_amendments/` for this OS, in the doc's own
> original section format (§1–§13 + Residue Check appendices) — not a review report. Every
> place where the locked text and an amendment don't cleanly combine, or where this agent
> cannot determine the right call from source content alone, is marked inline with
> **[FOR HUMAN REVIEW — see #N]** and listed at the end. Nothing ambiguous has been
> silently resolved.
>
> Sources: Agent 1.2 (locked doc read, re-run 2026-09-10, now full section-by-section
> transcription) and Agent 2.2 (amendment mapping, 2026-09-07, content-verified against the
> full `working_amendments/` tree). This agent does not re-read source repos itself, and —
> per the corrected 2026-09-10 design for Agent 12.N — does not use Agent 4.2's OSTF-rubric
> review as an input.
>
> **Amendment status for this OS (per Agent 2.2): no pending amendment.** The
> `working_amendments/` tree contains nothing that maps to Capability Intervention OS by
> content (folder names in that tree do not map 1:1 to OS names, so this was confirmed by
> reading candidate files, not by folder name). This draft therefore carries forward the
> locked doc's own content unchanged — there is nothing pending to fold in.
>
> **Rerun note (2026-09-10):** the prior version of this draft carried placeholders through
> most sections because Agent 1.2's original read captured only headline structural facts.
> Agent 1.2 has since been re-run against the same source file and now provides full
> section-by-section prose (primitive definitions, complete transition logic, full parameter
> table, full invariant text INV-CI-01 through INV-CI-13, trade-offs, structural assumptions,
> feedback loops, failure modes, and version history). This rewrite replaces every prior
> placeholder with that content. Two genuine review items survive from the original pass
> (the stale lock-date banner and the Amendment Cover retention question); the third
> (completeness gap) is resolved by this rerun and has been removed from the review list.

---

## §1 — Objective

**Problem solved:** Wiom's governance stack measures partner service quality (Quality OS)
and enforces consequences (Enforcement OS, Exit OS) but had no governed mechanism to correct
capability failures before termination. Three structural risks without this OS: (1) **Binary
enforcement outcomes** — CSPs move directly from performance deterioration to enforcement or
exit with no controlled path to restore capability; (2) **Human-driven recovery attempts** —
ops improvise training/diagnostic/infrastructure support ad hoc, inconsistently,
undocumented, ungoverned; (3) **Incentive distortion** — informal recovery support risks
making underperformance financially safer than compliance.

**Outputs produced:**
1. **Intervention Plan** — governed, system-assigned recovery program for a CSP in
   capability reset.
2. **Recovery Lifecycle State** — canonical state of each active capability intervention.
3. **Routing Taper Signal** — state event consumed by D&A OS to reduce new load during
   recovery, zone-scoped by default.
4. **CI_RECOVERY_CONFIRMED** — terminal success signal emitted to Enforcement OS.
   Enforcement OS consumes it and emits RESET_CLEARED; CI OS never emits RESET_CLEARED
   directly.
5. **CI_EXIT_RECOMMENDED** — terminal failure signal emitted to Exit OS when recovery is not
   achieved.
6. **CI_TERMINATED_BY_EXIT** — terminal signal when voluntary exit supersedes an active
   intervention.

**Governing principle:** "No discretionary decisions. Every state transition is
rule-triggered. Ops may execute support actions; ops does not decide state transitions."
Quality OS measures performance, Enforcement OS decides corrective posture, CI OS governs
the recovery lifecycle, Exit OS executes termination if recommended — these
responsibilities must not be conflated.

**What it explicitly does NOT do:** measure service quality (Quality OS authority); decide
enforcement posture (Enforcement OS authority); terminate CSP participation (Exit OS
authority); control routing exposure directly (D&A OS authority — CI OS only emits state
events D&A OS consumes for taper); override Enforcement OS decisions beyond lifting
capability reset; exit a CSP directly (only emits CI_EXIT_RECOMMENDED; Exit OS owns
termination).

**Trigger chain (as diagrammed in the doc):** Quality OS detects pattern (AT_RISK
persistence or NON_COMPLIANT) → Enforcement OS evaluates the two-stage trigger rule and
emits CAPABILITY_RESET_TRIGGERED → CI OS enters INTERVENTION_ACTIVE directly on that event →
outcome is one of RECOVERY_CONFIRMED (CI_RECOVERY_CONFIRMED → Enforcement OS emits
RESET_CLEARED), CI_EXIT_RECOMMENDED (via NON_COMPLIANT immediate / AT_RISK persistence >
P189 / duration > P188 / repeated relapse), or CI_TERMINATED_BY_EXIT (voluntary exit
supersedes intervention).

**One-line definition:** *"Capability Intervention OS governs the structured recovery
lifecycle for CSPs whose service performance deteriorates, bridging the gap between
performance measurement and exit decisions."*

*No pending amendment affects this section.*

## §2 — Scope & Boundary

**In scope:** capability reset lifecycle (CAPABILITY_RESET_TRIGGERED through terminal
outcome); intervention plan assignment (deterministic mapping from trigger reason to
allowed intervention types); routing taper governance (zone-scoped signals D&A OS
consumes); recovery measurement (consuming Quality OS signals to judge
improvement/failure); support disbursement governance (financial/non-financial support
types, caps, eligibility); recurrence detection (relapse tracking within M cycles of
RECOVERY_CONFIRMED, fast-tracking to CI_EXIT_RECOMMENDED, bounded by
P_CI_MAX_RELAPSES); terminal signal emission (CI_RECOVERY_CONFIRMED, CI_EXIT_RECOMMENDED,
CI_TERMINATED_BY_EXIT).

**Two-stage trigger rule (§2.2, an OS Invariant)** — Enforcement OS evaluates this and emits
CAPABILITY_RESET_TRIGGERED when either condition holds:
- AT_RISK for N consecutive evaluation cycles (default N = 2) → trigger_source_state =
  AT_RISK_PERSISTENT.
- NON_COMPLIANT for 1 evaluation cycle → trigger_source_state = NON_COMPLIANT.

**Watch state** (Quality OS territory, not CI OS): AT_RISK for fewer than N cycles is
monitoring-only — no CI OS record exists, intervention is not triggered. Rationale: AT_RISK
often resolves in one cycle from temporary factors (outage spike, single bad week);
immediate intervention would create unnecessary system noise.

**Out of scope:** what constitutes AT_RISK/NON_COMPLIANT (Quality OS §2 SLA domain
definitions); whether to trigger enforcement (Enforcement OS authority — CI OS only
consumes CAPABILITY_RESET_TRIGGERED); CSP exit execution (Exit OS); routing band assignment
(D&A OS — CI OS only emits taper signals); compensation during normal operation
(Compensation OS — CI OS governs support disbursement only within the active intervention
window).

**Boundary rules (§2.4):**
- *Routing taper:* CI OS emits CI_ROUTING_TAPER_ACTIVE / CI_ROUTING_TAPER_LIFTED → D&A OS
  consumes and applies. CI OS never writes D&A OS state directly. Taper is zone-scoped by
  default.
- *Financial support:* CI OS governs eligibility/cap → emits
  CI_SUPPORT_DISBURSEMENT_APPROVED → Compensation OS creates the special disbursement →
  Payment OS disburses. CI OS never writes Compensation OS state directly.
- *Recovery verification:* Quality OS continues normal measurement cycles independently; CI
  OS consumes QUAL_STATE_COMPLIANT / QUAL_STATE_AT_RISK / QUAL_STATE_NON_COMPLIANT and
  interprets them against recovery criteria (P106 consecutive COMPLIANT cycles) — it never
  configures or modifies Quality OS measurement logic.
- *Exit chain:* CI OS emits CI_EXIT_RECOMMENDED → Exit OS owns everything after.
- *Voluntary exit during intervention:* exit supersedes CI; CI terminates immediately with
  CI_TERMINATED_BY_EXIT.

*No pending amendment affects this section.*

## §3 — Primitives Implemented

### 3.1 Constitutional Primitives

- **P5 — Quality-Gated Growth:** CSPs can only return to normal routing exposure through
  demonstrated improvement. RECOVERY_CONFIRMED requires sustained COMPLIANT cycles — not
  time elapsed, not ops approval. Growth is gated on evidence.
- **P6 — Pattern-Based Enforcement:** Capability reset is triggered only by Quality OS
  patterns evaluated by Enforcement OS; individual AT_RISK events do not trigger
  intervention. CI OS itself acts only on patterns — sustained COMPLIANT cycles for
  recovery, sustained non-improvement for exit.
- **P9 — Feedback Without Bargaining:** The intervention plan is system-assigned based on
  trigger reason. The CSP may execute the plan but may not negotiate its contents. Outcome
  is determined by Quality OS data, not CSP appeal.
- **P10 — Exit Easier Than Violation:** CI OS creates a governed recovery path so exit is a
  choice, not a forced consequence. A CSP who cannot recover is recommended for exit through
  a dignified structured process, not punished into leaving. Without CI OS the only path out
  of enforcement is exit. Voluntary exit during intervention terminates CI immediately — CI
  cannot hold a CSP against their will.

### 3.2 Economic Primitives

- **E2 — Incentive Integrity:** Financial support is capped below compliant bonus value.
  Recovery support must always be less profitable than genuine compliance. CI OS enforces
  this cap as an invariant, not a guideline.

One structural fact that bears directly on this section: this OS has **no human-in-the-loop
exception anywhere in its transition logic**. Ops may execute support actions but may never
trigger state transitions themselves (this is stated explicitly as INV-CI-06 — see §8) —
"a cleaner automation story than Payment Settlement OS's pending SD Amendment, which
required one named human-adjudication exception."

*No amendment affects this section (no pending amendment exists for this OS).*

## §4 — States & Transitions

### 4.1 Lifecycle states (4 total — each active intervention has exactly one canonical
state; a CSP with no active intervention has no CI OS record)

| State | Structural Meaning | Terminal? |
|---|---|---|
| `INTERVENTION_ACTIVE` | Entered on CAPABILITY_RESET_TRIGGERED. Intervention record created. Routing taper applied. Plan assigned. Support disbursement approved if eligible. Window clock and P188 absolute timer running. | No |
| `RECOVERY_CONFIRMED` | CSP achieved QUAL_STATE_COMPLIANT for P106 consecutive cycles. CI_RECOVERY_CONFIRMED emitted. Taper lifted. Record closed. | Yes |
| `CI_EXIT_RECOMMENDED` | Recovery not achieved. Triggered by NON_COMPLIANT (immediate), AT_RISK persistence > P189, max duration > P188, or repeated relapse. CI_EXIT_RECOMMENDED emitted to Exit OS. Record closed. | Yes |
| `CI_TERMINATED_BY_EXIT` | Voluntary exit superseded active intervention. CI_TERMINATED_BY_EXIT emitted. Taper lifted. Record closed. Counts as neither recovery nor relapse. | Yes |

**Naming convention:** state names are plain labels (INTERVENTION_ACTIVE,
RECOVERY_CONFIRMED, CI_EXIT_RECOMMENDED, CI_TERMINATED_BY_EXIT); outbound canonical events
use the CI_ prefix (CI_RECOVERY_CONFIRMED, CI_EXIT_RECOMMENDED, CI_TERMINATED_BY_EXIT) — the
state RECOVERY_CONFIRMED and event CI_RECOVERY_CONFIRMED are distinct (state vs. bus-visible
Fact).

### 4.2 Transition map (full logic)

`[No record]` → on CAPABILITY_RESET_TRIGGERED from Enforcement OS → `INTERVENTION_ACTIVE`
(record created, taper applied zone-scoped, plan assigned, support approved if eligible,
P188 timer + window clock started). From INTERVENTION_ACTIVE, on evaluation cycle
completion:

- COMPLIANT for P106 consecutive cycles → `RECOVERY_CONFIRMED` (CI_RECOVERY_CONFIRMED
  emitted → Enforcement OS emits RESET_CLEARED; CI_ROUTING_TAPER_LIFTED emitted; record
  closed).
- NON_COMPLIANT received → `CI_EXIT_RECOMMENDED` (T3) immediately and unconditionally,
  exit_reason = NON_COMPLIANT_PERSISTENT; record closed.
- consecutive_at_risk_cycles > P189 (T4) → `CI_EXIT_RECOMMENDED`, exit_reason =
  AT_RISK_PERSISTENCE_EXCEEDED; record closed (evaluated only when T5 not triggered in the
  same invocation).
- intervention_duration > P188 (T5) → `CI_EXIT_RECOMMENDED`, exit_reason =
  INTERVENTION_DURATION_EXCEEDED; record closed (T5 takes priority over T4 when both true
  in the same invocation).
- P_CI_WALLCLOCK_FALLBACK_HOURS elapsed with no QUAL_ event (T6) → `CI_EXIT_RECOMMENDED`,
  exit_reason = QUALITY_SIGNAL_TIMEOUT; record closed.
- Voluntary exit initiated by CSP → `CI_TERMINATED_BY_EXIT`; record closed.

From `RECOVERY_CONFIRMED` (record closed): if QUAL_STATE_NON_COMPLIANT arrives within P108
cycles, Enforcement OS emits a new CAPABILITY_RESET_TRIGGERED (is_relapse = true) → a new
INTERVENTION_ACTIVE record is created (is_relapse = true); the prior closed record is never
modified or reopened. After P_CI_MAX_RELAPSES (2) relapses: immediate CI_EXIT_RECOMMENDED,
no further intervention.

### 4.3 Transition rules table (trigger / guard / output, verbatim logic)

| Transition | Trigger | Guard | Output |
|---|---|---|---|
| [None] → INTERVENTION_ACTIVE | CAPABILITY_RESET_TRIGGERED from Enforcement OS | No existing active record for this csp_id | New record created; trigger_reason, trigger_source_state, effective_at recorded; taper signal emitted (zone-scoped); plan locked; CI_INTERVENTION_PLAN_ASSIGNED emitted; CI_SUPPORT_DISBURSEMENT_APPROVED emitted if applicable; CI_ROUTING_TAPER_ACTIVE emitted with scope_type + zone_ids[]; intervention_window_start recorded; P188 timer started. |
| INTERVENTION_ACTIVE → RECOVERY_CONFIRMED | QUAL_STATE_COMPLIANT for P106 consecutive cycles | consecutive_compliant_cycles >= P106; current_state = INTERVENTION_ACTIVE | CI_RECOVERY_CONFIRMED emitted (Enforcement OS then emits RESET_CLEARED); CI_ROUTING_TAPER_LIFTED emitted; recovery_confirmed_at recorded; record closed (terminal). |
| INTERVENTION_ACTIVE → CI_EXIT_RECOMMENDED (T3) | QUAL_STATE_NON_COMPLIANT received | current_state = INTERVENTION_ACTIVE | Immediate — no window check, no counter check, no extension possible; CI_EXIT_RECOMMENDED emitted with exit_reason = NON_COMPLIANT_PERSISTENT; record closed. |
| INTERVENTION_ACTIVE → CI_EXIT_RECOMMENDED (T4) | QUAL_STATE_AT_RISK received | consecutive_at_risk_cycles > P189; current_state = INTERVENTION_ACTIVE; T5 not triggered in same invocation | CI_EXIT_RECOMMENDED emitted with exit_reason = AT_RISK_PERSISTENCE_EXCEEDED; record closed. |
| INTERVENTION_ACTIVE → CI_EXIT_RECOMMENDED (T5) | Any QUAL_ event (P188 timer evaluated each Quality OS cycle) | intervention_duration > P188; current_state = INTERVENTION_ACTIVE | CI_EXIT_RECOMMENDED emitted with exit_reason = INTERVENTION_DURATION_EXCEEDED; record closed. T5 takes priority over T4 when both true. |
| [No active record] → fast-track INTERVENTION_ACTIVE | CAPABILITY_RESET_TRIGGERED with is_relapse=true | No active record; prior RECOVERY_CONFIRMED within P108 cycles | New fast-track record; is_relapse=true; intervention_window = P109 (shortened); prior closed record unchanged. |
| INTERVENTION_ACTIVE → CI_EXIT_RECOMMENDED (T6) | P_CI_WALLCLOCK_FALLBACK_HOURS elapsed since last QUAL_ event (or since entry if none received) | current_state = INTERVENTION_ACTIVE; wall_clock_since_last_qual_event > P_CI_WALLCLOCK_FALLBACK_HOURS | CI_EXIT_RECOMMENDED emitted with exit_reason = QUALITY_SIGNAL_TIMEOUT; record closed. Ensures INV-CI-13 holds under sustained Quality OS signal failure. |
| Any active state → CI_TERMINATED_BY_EXIT | CSP initiates voluntary exit (B1) | Active CI intervention exists for csp_id | State → CI_TERMINATED_BY_EXIT; event emitted; active taper lifted immediately; active support disbursements stop; records archived; closed (terminal). |

**Simultaneity/precedence rules (explicit in doc):**
- **T4/T5 simultaneous:** when both `consecutive_at_risk_cycles > P189` (T4) and
  `intervention_duration > P188` (T5) are true in the same handler invocation, T5 takes
  priority — exit_reason = INTERVENTION_DURATION_EXCEEDED, only one CI_EXIT_RECOMMENDED is
  emitted. Must be implemented as an ordered conditional (T5 check precedes T4 check). T5
  has Priority 1, T4 has Priority 2.
- **NON_COMPLIANT during intervention:** a single QUAL_STATE_NON_COMPLIANT while
  INTERVENTION_ACTIVE triggers immediate, unconditional CI_EXIT_RECOMMENDED (no window
  check, no counter check, no extension).
- **P188 vs RECOVERY_CONFIRMED:** when QUAL_STATE_COMPLIANT causes
  `consecutive_compliant_cycles >= P106` in the same invocation where `intervention_duration
  >= P188` also becomes true, RECOVERY_CONFIRMED wins — CI_RECOVERY_CONFIRMED is emitted and
  no CI_EXIT_RECOMMENDED is emitted. Rationale: P188 exists to prevent indefinite
  intervention, not to override a recovery achieved within the allowed evaluation cycle.
- **Terminal event precedence (overall):** (1) CI_TERMINATED_BY_EXIT — external exit
  supersedes all; (2) CI_RECOVERY_CONFIRMED — recovery beats safety-net timers; (3)
  CI_EXIT_RECOMMENDED via T5/P188 — duration beats stagnation over T4/P189.

### 4.4 Routing Taper Scoping

CI_ROUTING_TAPER_ACTIVE payload must include `scope_type` in {ZONE, PLATFORM} (default
ZONE) and `zone_ids[]` (required when scope_type=ZONE). Taper applies only to listed
zone_ids[] — CSP routing in other zones is unaffected. P102 (taper percentage) is
zone-scoped by default, escalated to PLATFORM scope only on CI_ESCALATED if degradation is
systemic rather than zone-local. CI_ROUTING_TAPER_LIFTED must match the zone_ids[] from the
original taper. Rationale: a CSP performing poorly in one zone but well in others should not
lose allocation everywhere — zone-scoped taper preserves customer experience in healthy
zones.

### 4.5 Voluntary Exit During Intervention

If a CSP initiates voluntary exit (B1) while CI is active: exit supersedes CI; CI terminates
immediately → state = CI_TERMINATED_BY_EXIT, event emitted. This is terminal for the current
CI instance and counts as neither recovery nor relapse (re-entry/historical analytics must
not treat it as either — it is a clean termination by external cause). No clawback of CI
support already executed (sunk cost); no forced continuation because intervention is "in
progress." Exit OS proceeds through the normal B1 path from the current CSP state.
Deterministic unwind: active taper lifted immediately; active support disbursements stop
with no future disbursements; CI records archived (available for re-entry eligibility
check). Rationale: exit is a CSP right (P10) — CI cannot hold a CSP against their will.

### 4.6 Bounded Rehabilitation

P_CI_MAX_RELAPSES = 2 (hard cap). After the second relapse: CI emits CI_EXIT_RECOMMENDED,
intervention is exhausted, Enforcement OS proceeds to PRE_EXIT — no third attempt, no
exception, no override. **Relapse definition:** CSP completes a CI cycle (metrics recover)
→ intervention lifted → metrics degrade again within P_CI_RELAPSE_MEMORY_WINDOW → relapse
counted. **Memory window:** P_CI_RELAPSE_MEMORY_WINDOW = 12 evaluation cycles; after 12
cycles expire without relapse, the counter resets and the CSP gets a clean slate for future
degradation (unit is evaluation cycles, not wall-clock time).

**Historical note carried from the locked doc itself:** the locked doc contains its own
internal "Amendment Cover" section documenting a v1.2 architectural change — the state model
was collapsed from 6 states to the current 4-state model (CAPABILITY_RESET state removed,
merged into INTERVENTION_ACTIVE entry; PROLONGED_INTERVENTION state removed, replaced by
P188/P189) — that was reviewed and merged into the locked document long ago (this is
historical/already-incorporated content, confirmed by Agent 2.2 to be unrelated to the "no
pending amendment" finding above; it is not a live amendment). **[FOR HUMAN REVIEW — see
#2]** whether this historical cover section should be retained verbatim in the next locked
version, or archived/pruned now that several version increments (through v1.6.1) have
passed since it was merged.

*No pending amendment affects this section.*

## §5 — Parameters & Thresholds (SPR-Registered)

All parameters must be registered in SPR before backend service build begins — no parameter
is hardcoded.

| Parameter ID | Name | Description | Tier | Default |
|---|---|---|---|---|
| **P101** | at_risk_trigger_cycles | Consecutive AT_RISK cycles before Enforcement OS emits CAPABILITY_RESET_TRIGGERED. Bilateral invariant: P101 <= E02 (Enforcement OS) — CI must trigger before exit is possible, per INV-ENF-15. | Calibration | 2 |
| **P102** | routing_exposure_cap_ratio | Max ratio of normal routing exposure permitted during INTERVENTION_ACTIVE. Zone-scoped by default. Applies to new connection assignments only — existing active connection base unaffected. E.g. 0.30 = 30% of normal new-assignment rate. | Calibration | 0.30 |
| **P103** | financial_support_cap_ratio | Max financial support as a ratio of compliant bonus ceiling: financial_support <= P103 x compliant_bonus_ceiling. | Calibration | 0.6 |
| **P104** | financial_support_max_ratio | Max allowed value of P103 — hard ceiling on financial support cap. | Constitutional | 0.7 |
| **P106** | recovery_compliant_cycles | Consecutive COMPLIANT cycles required before RECOVERY_CONFIRMED. | Calibration | 2 |
| **P108** | relapse_detection_cycles | Cycles after RECOVERY_CONFIRMED within which a new NON_COMPLIANT triggers fast-track. | Calibration | 3 |
| **P109** | fast_track_window_cycles | Shortened intervention window for relapse cases. | Calibration | 1 |
| **P188** | max_intervention_duration_cycles | Absolute max Quality OS evaluation cycles from INTERVENTION_ACTIVE entry. Does NOT reset on compliant cycles. When intervention_duration > P188, CI_EXIT_RECOMMENDED emitted with exit_reason = INTERVENTION_DURATION_EXCEEDED. | Calibration | 12 |
| **P189** | at_risk_persistence_threshold | Consecutive QUAL_STATE_AT_RISK cycles during INTERVENTION_ACTIVE before CI_EXIT_RECOMMENDED emitted with exit_reason = AT_RISK_PERSISTENCE_EXCEEDED. Resets to 0 on any QUAL_STATE_COMPLIANT cycle. | Calibration | 6 |
| **P_CI_MAX_RELAPSES** | max_relapses | Max relapse count before CI_EXIT_RECOMMENDED. | Calibration | 2 |
| **P_CI_RELAPSE_MEMORY_WINDOW** | relapse_memory_window | Evaluation cycles after last RECOVERY_CONFIRMED within which relapses are counted; resets after 12 cycles without relapse. Unit = evaluation cycles, not time. | Calibration | 12 |
| **P_CI_WALLCLOCK_FALLBACK_HOURS** | wallclock_fallback_hours | Wall-clock fail-safe for INV-CI-13: if no QUAL_ event received for a csp_id within this many hours, CI OS emits CI_EXIT_RECOMMENDED with exit_reason = QUALITY_SIGNAL_TIMEOUT. | Calibration | TBD |

**Relationship constraints:** P188 >= 2 x P106 (a CSP must have at least P106 cycles to
achieve recovery before the absolute timer can fire; at defaults, 12 >= 2x2=4, holds). P103
is operator-configurable within [0, P104]; P104 is Constitutional-tier and cannot be changed
without OS amendment — this two-tier structure enforces the incentive-integrity constraint
(financial support always below compliant bonus) architecturally, not by convention.

**Removed parameters (historical):** P107 (extension_window_cycles) removed in v1.2 — it
governed the PROLONGED_INTERVENTION extension mechanism, which no longer exists in the
4-state model; P188 and P189 replace its function. P105 (intervention_window_cycles) was
separately removed in v1.4 as a dead/orphaned parameter (see §13).

*No pending amendment affects this section.*

## §6 — Wave Assignment & Dependencies

**Wave 3.** Depends on Enforcement OS, Quality OS, Compensation OS, D&A OS, Exit OS — all
Wave 1/2 locked OSes. Payment OS is not a direct dependency (CI OS interacts only with
Compensation OS; Payment OS is downstream of Compensation OS). Not on the critical path —
only blocks its own backend service (B5); the economic spine can be built while this OS is
in consultant review.

**Upstream dependencies:**
- **Enforcement OS v1.10:** CAPABILITY_RESET_TRIGGERED (authoritative trigger). CI OS emits
  CI_RECOVERY_CONFIRMED → Enforcement OS consumes and emits RESET_CLEARED (CI OS never emits
  RESET_CLEARED directly).
- **Quality OS v1.12:** QUAL_STATE_AT_RISK / NON_COMPLIANT / COMPLIANT, consumed to
  interpret recovery progress; Quality OS measures independently, CI OS never registers
  criteria with or modifies it. INV-CI-13 assumes Quality OS signal liveness; the
  wall-clock fallback mitigates signal failure.
- **Compensation OS v2.3:** special disbursement creation — CI OS governs eligibility/cap
  and emits approval; Compensation OS creates the disbursement record.
- **D&A OS v1.7:** routing taper — CI OS emits CI_ROUTING_TAPER_ACTIVE/LIFTED (zone-scoped);
  D&A OS consumes and applies to routing exposure; CI OS never writes D&A state directly.
- **Exit OS v1.10:** consumes CI_EXIT_RECOMMENDED to initiate exit lifecycle; CI OS does not
  interact with Exit OS beyond this signal (plus receiving voluntary-exit triggers).

**Downstream consumers:** Enforcement OS (CI_RECOVERY_CONFIRMED → emits RESET_CLEARED); D&A
OS (taper active/lifted, zone-scoped); Exit OS (CI_EXIT_RECOMMENDED); Compensation OS
(CI_SUPPORT_DISBURSEMENT_APPROVED; CI_TERMINATED_BY_EXIT to stop disbursements); RMS (all CI
OS events, for CSP capability recovery visibility).

**Explicit non-dependencies:** does NOT depend on Connection Lifecycle OS (connections
operate independently during intervention); does NOT depend on Asset Custody OS (device
custody unaffected by capability intervention); does NOT depend on Visibility OS directly
(Visibility OS governs what is shown, CI OS just emits facts).

*No pending amendment affects this section.*

## §7 — Interface Contract

### 7.1 Inbound Events

| Event | Source | Purpose |
|---|---|---|
| `CAPABILITY_RESET_TRIGGERED` | Enforcement OS | Authoritative trigger; starts CI OS lifecycle. |
| `QUAL_STATE_COMPLIANT` | Quality OS | Recovery signal — counts consecutive compliant cycles. |
| `QUAL_STATE_AT_RISK` | Quality OS | Persistence signal during INTERVENTION_ACTIVE — AT_RISK persistence vs recovery. |
| `QUAL_STATE_NON_COMPLIANT` | Quality OS | Failure signal — triggers immediate CI_EXIT_RECOMMENDED. |
| `QUAL_STATE_INSUFFICIENT_DATA` | Quality OS | Measurement gap signal; excluded from P101 consecutive-cycle counting. Wall-clock fallback is the fail-safe for prolonged INSUFFICIENT_DATA. |
| `EXIT_INITIATED` | Exit OS | Voluntary exit trigger, received while INTERVENTION_ACTIVE; triggers T7 → CI_TERMINATED_BY_EXIT immediately. Constitutional (P10) — no blocking guards. |

### 7.2 Outbound Events (canonical Facts, registered in ESR v2.5+)

| Event | Consumer | Trigger | Key Payload Fields |
|---|---|---|---|
| `CI_INTERVENTION_PLAN_ASSIGNED` | RMS, Ops | INTERVENTION_ACTIVE entered | intervention_id, csp_id, intervention_types[], financial_support_amount, financial_support_cap, support_eligibility_reason (partition_key = csp_id) |
| `CI_ROUTING_TAPER_ACTIVE` | D&A OS | INTERVENTION_ACTIVE entered | intervention_id, csp_id, routing_exposure_cap_ratio, scope_type, zone_ids[], effective_at. Taper applies to new connection assignments only. |
| `CI_ROUTING_TAPER_LIFTED` | D&A OS | RECOVERY_CONFIRMED entered | intervention_id, csp_id, zone_ids[], lifted_at |
| `CI_SUPPORT_DISBURSEMENT_APPROVED` | Compensation OS | Financial support approved during INTERVENTION_ACTIVE | intervention_id, csp_id, support_amount, support_type, approved_at |
| `CI_RECOVERY_CONFIRMED` | Enforcement OS, RMS | RECOVERY_CONFIRMED entered | intervention_id, csp_id, consecutive_compliant_cycles, recovery_confirmed_at. Enforcement OS consumes and emits RESET_CLEARED. |
| `CI_EXIT_RECOMMENDED` | Exit OS | CI_EXIT_RECOMMENDED entered | csp_id, intervention_id, exit_reason (enum: NON_COMPLIANT_PERSISTENT / AT_RISK_PERSISTENCE_EXCEEDED / INTERVENTION_DURATION_EXCEEDED / REPEATED_RELAPSE / QUALITY_SIGNAL_TIMEOUT), intervention_duration_cycles, final_quality_state, recommended_at |
| `CI_TERMINATED_BY_EXIT` | Exit OS (primary), Enforcement OS + Compensation OS (cleanup) | CI intervention terminated by CSP-initiated exit | csp_id, ci_intervention_id, termination_reason=VOLUNTARY_EXIT, active_taper_zones (if any), support_disbursed_to_date |

**Consumer-role resolution (v1.2):** Exit OS is the primary consumer (lifecycle owner) of
CI_TERMINATED_BY_EXIT; Enforcement OS and Compensation OS consume only for side-effect
cleanup (posture closure, disbursement termination).

**Removed events (historical, v1.2):** CI_INTERVENTION_EXTENDED removed (no anchor state in
4-state model; deregistered from ESR, OI-CI-05). CI_RESET_STARTED removed —
CI_INTERVENTION_PLAN_ASSIGNED is now the single INTERVENTION_ACTIVE entry event; any
downstream consumer of CI_RESET_STARTED must redirect.

**Entity scope:** all CI OS events use entity_scope = csp, partition_key = csp_id —
intervention events are scoped to the CSP, never to individual connections.

### 7.2.1 Event Payload Schemas (inlined from ESR v2.27, authoritative)

- **CI_INTERVENTION_PLAN_ASSIGNED:** intervention_id (UUID, req), csp_id (UUID, req),
  intervention_types (Array[Enum] req: TECHNICAL_TRAINING / DIAGNOSTIC_HELP /
  INFRASTRUCTURE_SUPPORT / ROUTING_TAPER / SUPERVISED_RECOVERY / FINANCIAL_SUPPORT),
  financial_support_amount (Integer paise, conditional — null if FINANCIAL_SUPPORT not in
  types), financial_support_cap (Integer paise, conditional — P103 x compliant_bonus_ceiling),
  support_eligibility_reason (String, req), assigned_at (ISO-8601 UTC, req).
- **CI_ROUTING_TAPER_ACTIVE:** intervention_id, csp_id, routing_exposure_cap_ratio (Decimal
  0.0-1.0, = P102 value), scope (String constant "NEW_ASSIGNMENTS_ONLY"), scopeType (Enum
  ZONE/PLATFORM), zoneIds (Array[UUID], required when scopeType=ZONE), effective_at.
- **CI_ROUTING_TAPER_LIFTED:** intervention_id, csp_id, scopeType, zoneIds (conditional),
  lifted_at.
- **CI_SUPPORT_DISBURSEMENT_APPROVED:** intervention_id, csp_id, support_amount (Integer
  paise, <= P103 x compliant_bonus_ceiling), support_type (constant "INTERVENTION_SUPPORT"),
  approved_at.
- **CI_RECOVERY_CONFIRMED:** intervention_id, csp_id, consecutive_compliant_cycles (Integer =
  P106 cycles achieved), recovery_confirmed_at. ESR note: terminal success event; CIS emits,
  ES consumes and emits RESET_CLEARED. **Open naming mismatch (carried forward):**
  Enforcement OS consumer expects field name `recovery_evidence_cycles`; canonical ESR name
  is `consecutive_compliant_cycles` (emitter authoritative) — Enforcement OS must be updated.
- **CI_EXIT_RECOMMENDED:** intervention_id, csp_id, exit_reason (Enum:
  NON_COMPLIANT_PERSISTENT / AT_RISK_PERSISTENCE_EXCEEDED / INTERVENTION_DURATION_EXCEEDED /
  REPEATED_RELAPSE / QUALITY_SIGNAL_TIMEOUT), intervention_duration_cycles,
  final_quality_state (Enum AT_RISK/NON_COMPLIANT), recommended_at. ESR note: terminal
  failure event, event_version = 2.
- **CI_TERMINATED_BY_EXIT:** intervention_id, csp_id, exit_type (Enum VOLUNTARY),
  support_disbursed_total (Integer paise), taper_lifted (Boolean, always true),
  terminated_at. ESR note: exit supersedes CI always, no clawback on disbursed support.
  Consumers: XS (req), ES (req, enforcement lifecycle cleanup), CS (req, compensation
  lifecycle cleanup), projection layer.

### 7.3 Intervention Type Assignment Rules (OS Invariant — deterministic, no human
discretion)

| trigger_reason | Allowed intervention types |
|---|---|
| INSTALLATION_DEFECT_PATTERN | TECHNICAL_TRAINING, SUPERVISED_RECOVERY |
| SERVICE_RESOLUTION_PATTERN | DIAGNOSTIC_HELP, SUPERVISED_RECOVERY |
| INFRASTRUCTURE_FAILURE_PATTERN | INFRASTRUCTURE_SUPPORT, DIAGNOSTIC_HELP |
| MULTIPLE_DOMAIN_FAILURE | All types allowed |
| AT_RISK_PERSISTENT (no specific domain) | DIAGNOSTIC_HELP, TECHNICAL_TRAINING, SUPERVISED_RECOVERY, ROUTING_TAPER |

**Financial support eligibility:** allowed only when one of {TECHNICAL_TRAINING,
DIAGNOSTIC_HELP, INFRASTRUCTURE_SUPPORT} is an active intervention type AND the plan is
INTERVENTION_ACTIVE. Financial support is not unconditional relief — it is linked to an
approved intervention type.

### 7.4 Financial Support Cap Rule (OS Invariant)

`financial_support_amount <= P103 x compliant_bonus_ceiling <= P104 x compliant_bonus_ceiling`
(P104 is the hard ceiling). compliant_bonus_ceiling = the max bonus a fully compliant CSP of
equivalent stock size can earn in the same period, read from Compensation OS at
plan-assignment time and locked for the intervention's duration. **Additional cap:** total
support <= compliant_bonus_earnable_during_intervention_window — a CSP may not receive more
total support than it could realistically earn as a compliant CSP over the same window.
Rationale: recovery support must always be less profitable than genuine compliance, or
underperformance becomes financially rational.

### 7.5 Recurrence Rule (OS Invariant)

If RECOVERY_CONFIRMED then NON_COMPLIANT within P108 cycles → CI OS creates a new fast-track
INTERVENTION_ACTIVE record, intervention_window = P109 (shortened), is_relapse = true,
relapse_count incremented. If relapse_count >= P_CI_MAX_RELAPSES → CI_EXIT_RECOMMENDED
immediately, exit_reason = REPEATED_RELAPSE, no new record (exhausted). After
P_CI_RELAPSE_MEMORY_WINDOW expires without relapse, relapse_count resets (clean slate).
Rationale: without recurrence detection a CSP could oscillate between recovery and
deterioration indefinitely, satisfying the two-cycle COMPLIANT rule without genuine
improvement — this closes that gaming vector, and bounded rehabilitation ensures the system
does not invest indefinitely in CSPs who cannot sustain recovery.

### 7.6 Cross-OS Invariant (bilateral with Enforcement OS)

**P101 <= E02:** CI's intervention threshold must be at or below Enforcement's exit trigger
threshold, ensuring CI always fires before exit is possible. This constraint exists in both
OSs — neither may independently change its threshold without verifying the bilateral
constraint still holds.

*No pending amendment affects this section.*

## §8 — Invariants (INV-CI-01 through INV-CI-13, full text)

- **INV-CI-01:** Capability intervention is triggered only by CAPABILITY_RESET_TRIGGERED
  from Enforcement OS — no other event, no human action, no Quality OS signal directly
  triggers CI OS. *Rationale:* architectural separation (Quality OS measures, Enforcement OS
  decides, CI OS governs recovery); collapsing these creates ambiguity and gaming vectors.
- **INV-CI-02:** Capability intervention cannot increase routing exposure above pre-reset
  baseline. Routing taper (P102) may only reduce or restore to pre-reset level, never
  increase beyond it; taper applies to new connection assignments only, the existing active
  connection base is never reduced; taper is zone-scoped by default. *Rationale:* P5
  (Quality-Gated Growth) — exposure growth requires sustained compliant performance, not
  mere intervention participation; existing connections must not be disrupted by CSP-level
  governance actions.
- **INV-CI-03:** financial_support_amount must always be strictly less than
  compliant_bonus_ceiling for equivalent stock; hard ceiling is P104 x
  compliant_bonus_ceiling. *Rationale:* E2 (Incentive Integrity) — underperformance must
  never be more profitable than compliance.
- **INV-CI-04:** CI OS cannot override Enforcement OS posture — RESET_CLEARED is emitted
  only on RECOVERY_CONFIRMED and does not cancel other enforcement consequences.
  *Rationale:* Enforcement OS owns posture; CI OS governs only the recovery lifecycle.
- **INV-CI-05:** CI OS cannot directly exit a CSP; CI_EXIT_RECOMMENDED is emitted to Exit
  OS, which owns the termination lifecycle entirely. *Rationale:* P10 — dignified exit
  requires Exit OS governance, not unilateral CI OS action.
- **INV-CI-06:** Ops may execute support actions (deliver training, assist diagnostics,
  arrange infrastructure help) but may not trigger state transitions — all transitions are
  system-triggered by inbound events or timer expiry. *Rationale:* P6 (Pattern-Based
  Enforcement) — human discretion in state transitions creates inconsistency and challenge
  risk.
- **INV-CI-07:** Intervention is time-bounded by absolute duration — no intervention may run
  indefinitely. P188 is an absolute timer started at INTERVENTION_ACTIVE entry, does not
  reset on compliant cycles; when intervention_duration > P188, CI_EXIT_RECOMMENDED is
  emitted regardless of current quality state. This replaces the prior single-extension
  window model (PROLONGED_INTERVENTION / P107), removed in v1.2. *Rationale:* prevents
  indefinite intervention; a bounded absolute window is essential for incentive integrity;
  the absolute-duration model provides harder guarantees and simpler auditability than the
  prior extension model.
- **INV-CI-08:** Rehabilitation is bounded — CI does not offer infinite chances. After
  P_CI_MAX_RELAPSES, CI_EXIT_RECOMMENDED is emitted; the system does not invest further in a
  CSP who has demonstrated inability to sustain recovery. *Rationale:* BDN-CI-02, "The
  system invests in recovery, not in permanent life support" — also prevents financial
  support from becoming a subsidy for sustained underperformance.
- **INV-CI-09:** Voluntary exit terminates CI immediately — no CI mechanism may prevent,
  delay, or complicate a CSP's exit; CI is an offer of help, not a constraint on freedom.
  Constitutional (P10). *Rationale:* exit is a CSP right; the system respects the exit
  decision and unwinds cleanly.
- **INV-CI-10:** A CSP who relapses to NON_COMPLIANT within P108 cycles of
  RECOVERY_CONFIRMED is fast-tracked through a shortened intervention window (P109); relapse
  count is tracked against P_CI_MAX_RELAPSES. *Rationale:* prevents oscillation gaming — a
  CSP cannot cycle through intervention and recovery indefinitely without genuine
  improvement.
- **INV-CI-11:** CI_RECOVERY_CONFIRMED, CI_EXIT_RECOMMENDED, and CI_TERMINATED_BY_EXIT are
  mutually exclusive terminal outcomes for a single intervention record; a closed record is
  never reopened — relapse after RECOVERY_CONFIRMED creates a new record instead.
  *Rationale:* governance integrity — immutable records are essential for replay integrity
  and audit.
- **INV-CI-12:** All CI OS outbound events use entity_scope = csp and partition_key =
  csp_id; intervention is CSP-level governance, not connection-level. *Rationale:*
  connections continue operating independently during CSP intervention — the record is on
  the CSP, not on individual connections.
- **INV-CI-13:** Every intervention record must terminate with exactly one terminal event
  (CI_RECOVERY_CONFIRMED, CI_EXIT_RECOMMENDED, or CI_TERMINATED_BY_EXIT); no record may
  remain open indefinitely. P188 (absolute maximum duration) ensures all records reach a
  terminal state within a bounded number of evaluation cycles. **Assumption:** depends on
  Quality OS signal liveness — P188 advances only on QUAL_ event receipt; if signals stop,
  P188 does not advance and records may stall. **Fail-safe:** P_CI_WALLCLOCK_FALLBACK_HOURS
  is a wall-clock fallback timer — if no QUAL_ event is received for a csp_id within that
  window, CI OS emits CI_EXIT_RECOMMENDED with exit_reason = QUALITY_SIGNAL_TIMEOUT,
  guaranteeing termination even under sustained Quality OS signal failure. *Rationale:*
  prevents dangling intervention records that cannot be replayed or audited; an open record
  with no terminal outcome is a governance failure.

*No pending amendment affects this section.*

## §9 — Trade-offs (9.1 – 9.4, full text)

**9.1 Immediate vs Sustained Trigger.** Decision: two-stage trigger (AT_RISK for N cycles OR
NON_COMPLIANT) rather than immediate trigger on AT_RISK. Trade-off accepted: a CSP that
deteriorates quickly (AT_RISK → NON_COMPLIANT in one cycle) enters intervention faster than
one that lingers in AT_RISK — intentional, since NON_COMPLIANT is more severe and warrants
immediate response. Rationale: immediate trigger on AT_RISK would create noise from
temporary dips (outages, single bad weeks, measurement artefacts); two-stage logic
distinguishes sustained patterns from noise.

**9.2 Absolute Duration Cap and AT_RISK Persistence Threshold.** Decision (v1.2): replace
the single window-extension model (PROLONGED_INTERVENTION / P107) with two independent
absolute exit conditions — P188 (absolute duration timer, does not reset on compliant
cycles) and P189 (consecutive AT_RISK counter, resets on compliant cycles); no extension
mechanism exists. Trade-off accepted: a CSP genuinely improving but slowly may be
recommended for exit when P188 fires even with recent COMPLIANT cycles, since P188 does not
reset on compliant behaviour — a long intervention incurs an absolute time cost regardless
of trajectory. Rationale: the prior extension model created an ambiguous boundary (extend
or not?) and a second non-terminal state that complicated auditability; the absolute
duration model gives every intervention a hard maximum (P188 cycles) regardless of signal
sequencing; P189 adds an independent exit path for sustained AT_RISK without recovery; both
are Calibration-tier and adjustable if defaults create false positives; P188 >= 2 x P106
ensures sufficient time to demonstrate recovery before the absolute timer can fire.

**9.3 Financial Support Cap Below Compliant Bonus.** Decision: financial_support <= 60% of
compliant bonus ceiling (P103=0.6, hard ceiling P104=0.7). Trade-off accepted: a CSP in
genuine financial difficulty during recovery may receive less support than needed for full
recovery. Rationale: the incentive structure must remain intact — if recovery support
approached compliant earnings, the marginal value of compliance would collapse; the 60% cap
preserves meaningful economic distance between compliant and recovering states.

**9.4 Recurrence Fast-Track.** Decision: relapse within P108 cycles triggers shortened
intervention (P109=1 cycle), hard cap at P_CI_MAX_RELAPSES (2); after the second relapse,
immediate CI_EXIT_RECOMMENDED; after P_CI_RELAPSE_MEMORY_WINDOW expires, counter resets.
Trade-off accepted: a CSP who genuinely recovered but suffered an unavoidable second
deterioration within the recurrence window may be fast-tracked unfairly. Rationale: without
recurrence detection, oscillation gaming is possible; the recurrence window (P108=3 cycles)
is calibration-tier and can be widened if defaults create false positives; the memory window
provides an eventual clean slate; the hard cap on relapses is non-negotiable for incentive
integrity.

*No pending amendment affects this section.*

## §10 — Structural Assumptions (SA-CI-01 through 06, full text)

- **SA-CI-01:** Enforcement OS v1.10 can emit CAPABILITY_RESET_TRIGGERED with trigger_reason
  and trigger_source_state as specified in §7.1. *Risk if wrong:* CI OS never activates.
  *Mitigation:* validate Enforcement OS v1.10 interface contract before build spec lock; may
  need an Enforcement OS amendment note.
- **SA-CI-02:** Quality OS v1.12 emits QUAL_STATE_COMPLIANT/AT_RISK/NON_COMPLIANT with
  csp_id and sla_domain consistently. *Risk if wrong:* recovery measurement breaks.
  *Mitigation:* Quality OS v1.12 already locked with COMPLAINT_RESOLUTION_SIGNAL
  integration; signal reliability established.
- **SA-CI-03:** Compensation OS v2.3 can create a special disbursement record of type
  INTERVENTION_SUPPORT, distinct from normal bonus computation and carry-fee records, so it
  does not distort CSP earnings analytics. *Risk if wrong:* financial support cannot be
  implemented without distorting bonus measurement. *Mitigation:* validate Compensation OS
  v2.3 §7 interface before build spec; may require a minor Compensation OS amendment.
- **SA-CI-04:** D&A OS v1.7 can consume CI_ROUTING_TAPER_ACTIVE (zone-scoped) and apply
  routing_exposure_cap_ratio to new CSP connection assignment flow per zone. *Risk if
  wrong:* routing reduction cannot be enforced during intervention. *Mitigation:* validate
  D&A OS v1.7 interface before build spec — routing taper is the most critical operational
  constraint during intervention.
- **SA-CI-05:** compliant_bonus_ceiling is a readable value from Compensation OS at
  intervention plan assignment time. *Risk if wrong:* financial support cap cannot be
  computed. *Mitigation:* Compensation OS v2.3 governs bonus entitlement — ceiling should be
  derivable from SPR parameters; confirm with SD2 before build spec.
- **SA-CI-06:** Quality OS v1.12 delivers QUAL_STATE_ signals with bounded latency
  (INV-CI-13 depends on signal liveness — P188 advances only on receipt). *Risk if wrong:*
  if signals stop arriving indefinitely, records stall and INV-CI-13 is violated.
  *Mitigation:* P_CI_WALLCLOCK_FALLBACK_HOURS wall-clock fail-safe (added v1.4) — if no
  QUAL_ event arrives within the fallback window, CI OS emits CI_EXIT_RECOMMENDED with
  exit_reason = QUALITY_SIGNAL_TIMEOUT.

*No pending amendment affects this section.*

## §11 — Feedback Loops (11.1 – 11.4, full text)

**11.1 Primary Recovery Loop:** Quality OS detects pattern deterioration → Enforcement OS
evaluates trigger rule → CAPABILITY_RESET_TRIGGERED → CI OS enters INTERVENTION_ACTIVE →
Quality OS measures during the window → 2 consecutive COMPLIANT cycles →
RECOVERY_CONFIRMED → CI_RECOVERY_CONFIRMED → Enforcement OS emits RESET_CLEARED (closes
capability reset posture) → CI_ROUTING_TAPER_LIFTED → D&A OS restores normal routing
exposure (zone-scoped) → CSP re-enters normal Quality OS measurement → normal incentive
structure resumes. *What it enables:* CSPs have a deterministic path back to normal
standing; improvement is possible and measurable; the system is not purely punitive.

**11.2 Incentive Integrity Loop:** CSP in INTERVENTION_ACTIVE → financial support = P103 x
compliant_bonus_ceiling (e.g. Rs.40-60 if compliant earns Rs.100) → routing taper = P102%
of normal (e.g. 30%), zone-scoped → recovery earnings always < compliant earnings → genuine
compliance is always more profitable than sustained recovery → CSP has economic incentive to
recover, not remain in intervention. *What it enables:* the financial structure makes
compliance economically preferable; recovery support is real but insufficient as a
substitute for compliant earnings.

**11.3 Recurrence Detection Loop:** RECOVERY_CONFIRMED (record closed) → CI OS records
recovery_confirmed_at → Quality OS continues normal measurement → QUAL_STATE_NON_COMPLIANT
within P108 cycles → Enforcement OS emits a new CAPABILITY_RESET_TRIGGERED (is_relapse=true)
→ CI OS creates a new fast-track INTERVENTION_ACTIVE record (prior record unchanged) →
shortened window P109 → if relapse_count >= P_CI_MAX_RELAPSES, immediate
CI_EXIT_RECOMMENDED → Exit OS initiates exit. *What it enables:* closes oscillation gaming
— a CSP cannot cycle indefinitely through minimum-recovery-then-relapse; bounded
rehabilitation makes the system's recovery investment finite.

**11.4 Adversarial Test — P188 vs RECOVERY_CONFIRMED Simultaneous Trigger.** Setup: CSP in
INTERVENTION_ACTIVE with consecutive_compliant_cycles = P106-1 and intervention_duration =
P188-1; next QUAL_STATE_COMPLIANT pushes both counters past threshold simultaneously.
Asserts: CI_RECOVERY_CONFIRMED emitted; CI_EXIT_RECOMMENDED NOT emitted; record closed with
terminal outcome = RECOVERY_CONFIRMED, not EXIT_RECOMMENDED. *Rationale:* verifies the P188
vs RECOVERY_CONFIRMED priority rule — recovery achieved within the allowed window beats the
absolute-duration safety net; only one terminal event may ever emit.

*No pending amendment affects this section.*

## §12 — Failure Modes & Rollback

**12.1 CAPABILITY_RESET_TRIGGERED Without Active Record.** Mode: event received for a
csp_id that already has an active CI OS record. Response: log as DUPLICATE_TRIGGER with
both event_ids; do not create a second record — the existing record continues. If
trigger_source_state = NON_COMPLIANT and the existing record is on the AT_RISK_PERSISTENT
track, escalate the existing record to the NON_COMPLIANT track without resetting the window.

**12.2 Quality OS Signal Gap.** Mode: CI OS is in INTERVENTION_ACTIVE but Quality OS
signals stop arriving (service disruption, telemetry failure). Response: P188 advances only
on QUAL_ event receipt — it is a cycle counter, not a wall-clock timer — so during a gap
P188 does not advance; gaps are treated as telemetry/infrastructure incidents, ops alerting
is the governance mechanism, no separate grace rule or reset; when signals resume, P188
evaluation continues from where it left off; ops notified via LOG_QUALITY_SIGNAL_GAP.
**Wall-clock fallback (v1.4):** P_CI_WALLCLOCK_FALLBACK_HOURS defines a wall-clock
fail-safe — if no QUAL_ event is received within that window of the last QUAL_ event (or of
INTERVENTION_ACTIVE entry if none received), CI OS emits CI_EXIT_RECOMMENDED with
exit_reason = QUALITY_SIGNAL_TIMEOUT, ensuring INV-CI-13 holds even under sustained signal
failure — the fallback is a safety net, it does not replace P188 cycle-based semantics for
normal operation.

**12.3 Compensation OS Unavailable for Disbursement.** Mode: CI_SUPPORT_DISBURSEMENT_APPROVED
emitted but Compensation OS unavailable to process it. Response: event queued in a dead
letter queue, retried on Compensation OS recovery; intervention continues regardless
(disbursement failure does not pause the lifecycle); CSP notified of disbursement delay.

**12.4 Rollback.** Terminal states (RECOVERY_CONFIRMED, CI_EXIT_RECOMMENDED,
CI_TERMINATED_BY_EXIT) cannot be rolled back — CI_RECOVERY_CONFIRMED has already reached
Enforcement OS (which has emitted RESET_CLEARED), CI_EXIT_RECOMMENDED has reached Exit OS,
CI_TERMINATED_BY_EXIT has been consumed by Exit OS; all are canonical Facts and cannot be
retracted. Non-terminal rollback (INTERVENTION_ACTIVE → no record) is permitted only if
CAPABILITY_RESET_TRIGGERED was emitted in error by Enforcement OS — this requires an
Enforcement OS amendment to emit a CAPABILITY_RESET_CANCELLED event; CI OS consumes it and
closes the record with outcome = CANCELLED (a record cancellation, not a state transition).

*No pending amendment affects this section.*

## §13 — Version History & Change Log

Full lineage: v0.1 (Mar 15, 2026, SUPERSEDED, initial OSTF draft) → v0.2–v0.6 (Mar 15, 2026,
consultant rounds 1-5 — parameter renaming, event-ownership fixes, state-count reductions,
naming cleanups) → **v1.0** (Mar 15, 2026, LOCKED — final governance cleanup) → **v1.1**
(Mar 19, 2026, LOCKED — zone-scoped taper per BDN-CI-01; bounded rehabilitation per BDN-CI-02
[P_CI_MAX_RELAPSES=2, P_CI_RELAPSE_MEMORY_WINDOW]; voluntary exit supersedes CI per BDN-CI-03
[CI_TERMINATED_BY_EXIT + INV-CI-09]; P101<=E02 bilateral invariant confirmed) → **v1.3** (Mar
23, 2026, LOCKED — EXIT_INITIATED added to inbound events / T7; §12.2 rewritten to clarify
P188 cycle-counter semantics, no wall-clock fallback yet, Option A confirmed) → **v1.4** (Apr
6, 2026, LOCKED — reconciliation amendment: P_CI_RELAPSE_MEMORY_WINDOW set to 12 evaluation
cycles; P105 dead parameter removed; INV-CI-13 updated with Quality-OS-liveness assumption
and P_CI_WALLCLOCK_FALLBACK_HOURS fail-safe added; upstream dependency versions bumped) →
**v1.5** (Apr 6, 2026, LOCKED — mechanical fixes: T6 wall-clock fallback transition added to
§4.2/§4.3 formal tables — was defined in §12.2/§5 in v1.4 but missing from the transition
map; QUALITY_SIGNAL_TIMEOUT added to the exit_reason enum) → **v1.6** (Apr 7, 2026, LOCKED —
cross-OS audit fixes: QUAL_STATE_INSUFFICIENT_DATA added to inbound events; P101<=E02
bilateral-invariant reference added to §5) → **v1.6.1** (2026-04-14, LOCKED — OS
Reconciliation fix phase: event payload schemas added/corrected against ESR v2.27, cross-OS
event registrations, parameter fixes, version reference sweep, type standardizations; see
SESSION_SUMMARY.md).

**v1.2** (Mar 23, 2026, LOCKED — listed out of chronological order in the source table,
after v1.6.1) is the architectural upgrade from the 6-state window model to the 4-state
absolute-duration model — a 29-item change list covering: CAPABILITY_RESET state removed
(merged into INTERVENTION_ACTIVE entry); PROLONGED_INTERVENTION state removed (replaced by
P188/P189); direct CAPABILITY_RESET_TRIGGERED → INTERVENTION_ACTIVE transition;
CAPABILITY_RESET→PROLONGED_INTERVENTION and PROLONGED_INTERVENTION→CI_EXIT_RECOMMENDED
transitions removed; P107 removed; INV-CI-07 replaced with the absolute-duration invariant;
CI_INTERVENTION_EXTENDED event removed/deregistered from ESR; P188 and P189 added to §5;
T4/T5 simultaneous-evaluation rule added; NON_COMPLIANT immediate-exit semantics added;
4-state table in §4.1; CI_TERMINATED_BY_EXIT consumer list resolved; CI_ROUTING_TAPER_ACTIVE
trigger updated to INTERVENTION_ACTIVE; CI_RESET_STARTED removed entirely
(CI_INTERVENTION_PLAN_ASSIGNED is now the sole entry event); INV-CI-02/13 updated for the
new model; §9.2 trade-off rewritten; OI-CI-05/06/08 updated/resolved (OI-CI-08:
RECOVERY_CONFIRMED wins over P188 when simultaneous, resolved by Satyam Mar 23, 2026);
terminal event precedence (5-level, later rewritten to a 3-level COMPLIANT/AT_RISK-only
ordering with NON_COMPLIANT bypass stated separately) added; adversarial test §11.4 added.

**Key structural pivot:** the v1.2 amendment is the single biggest architectural change in
this OS's history — collapsing 6 states into 4 and replacing a window-extension model with
two independent absolute-duration/persistence exit conditions, explicitly framed in the
Amendment Cover as a deliberate governance upgrade, not a simplification shortcut.

### Open Items (from §13 Open Items table)

| OI | Description | Blocking? | Owner |
|---|---|---|---|
| OI-CI-01 | Validate Enforcement OS v1.10 can emit CAPABILITY_RESET_TRIGGERED with trigger_reason/trigger_source_state as specified; may need amendment. | Yes — blocks lock | SD2 + Enforcement OS owner |
| OI-CI-02 | Validate Compensation OS v2.3 special disbursement record type exists or can be added via amendment. | Yes — blocks lock | SD2 + Compensation OS owner |
| OI-CI-03 | Validate D&A OS v1.7 consumes CI_ROUTING_TAPER_ACTIVE (zone-scoped) and applies routing_exposure_cap_ratio. | Yes — blocks lock | SD2 |
| OI-CI-04 | Confirm compliant_bonus_ceiling is derivable from Compensation OS. | Yes — blocks lock | SD2 |
| OI-CI-05 | ESR registration of all CI OS canonical events; CI_INTERVENTION_EXTENDED and CI_RESET_STARTED deregistered; CI_TERMINATED_BY_EXIT confirmed registered; emitter = CIS; partition_key = csp_id everywhere. | Yes — blocks lock | ESR owner + SD2 |
| OI-CI-06 | SPR registration of P101-P106, P108, P109 (P105 removed v1.4, P107 removed v1.2), plus P_CI_MAX_RELAPSES, P_CI_RELAPSE_MEMORY_WINDOW, P_CI_WALLCLOCK_FALLBACK_HOURS, P188, P189. | Yes — blocks build spec | SD2 |
| OI-CI-07 | Enforcement OS amendment — CAPABILITY_RESET_TRIGGERED must be added to its v1.10 interface contract as a new canonical event. | Yes — blocks lock | SD2 + Enforcement OS owner |
| OI-CI-08 | P188 vs RECOVERY_CONFIRMED priority — RESOLVED (Satyam, Mar 23, 2026): RECOVERY_CONFIRMED wins on simultaneity; rule in §4.3, adversarial test in §11.4. | CLOSED | Satyam + SD2 |

**[FOR HUMAN REVIEW — see #1]** The document's own status banner reads "Status: LOCKED —
April 6, 2026 (base: v1.4 LOCKED April 6, 2026)" — but the Version History table's own
latest entry (v1.6.1) is dated 2026-04-14, eight days later. The banner was not updated when
v1.6.1 was locked. This is an internal dating inconsistency in the locked document itself,
not something introduced by this merge or by any amendment.

*No pending amendment affects this section.*

## Residue Check Appendix I

**Residue Check — v1.4 Amendment (P105 removal, B-CI-2):** confirmed P105 fully removed from
§5 parameter table, §5 relationship constraints, and documented in §13/OI-CI-06. Zero
unresolved hits.

## Residue Check Appendix II

**Residue Check — v1.2 Amendment (§2.4):** seven strings searched across the full document
(`PROLONGED_INTERVENTION`, `CAPABILITY_RESET` as a state name, `P107`, `extension_count`,
`extension_window`, `CI_INTERVENTION_EXTENDED`, `window extended`) — every occurrence found
was either an intentional historical/removal reference or a permitted event-name usage (e.g.
CAPABILITY_RESET_TRIGGERED / CAPABILITY_RESET_CANCELLED are event names, not the removed
state name). **Result: PASS — zero unresolved hits across all seven search strings.**

---

## For human review (every item this agent could not resolve from source content alone)

1. The locked doc's status banner ("LOCKED — April 6, 2026, base: v1.4 LOCKED April 6,
   2026") was not updated when v1.6.1 was actually locked — the Version History table's own
   latest entry (v1.6.1) is dated 2026-04-14, eight days after the banner's stated date.
   Confirm the correct lock date and update the banner. — §13
2. The locked doc carries an internal "Amendment Cover" section documenting the historical
   v1.2 change that collapsed the state model from 6 states to the current 4-state model.
   That change was reviewed and merged long ago and is not a live amendment (confirmed by
   Agent 2.2), but it's unclear whether this historical cover section should still be
   carried forward verbatim in the next locked version, or archived/pruned now, several
   version increments later. — §4

**Also carried forward, not a merge conflict but worth the reviewer's attention:** this OS
has no pending amendment at all, and its automation story is comparatively clean — no
human-in-the-loop exception anywhere in the transition logic (contrast with Payment
Settlement OS, which has one named human-adjudication exception pending). With this rerun,
all section content has now been transcribed from the locked source (via Agent 1.2's
re-run); locking this OS is primarily a matter of resolving items #1 and #2 above, not
completing any further transcription or resolving any substantive conflict.
