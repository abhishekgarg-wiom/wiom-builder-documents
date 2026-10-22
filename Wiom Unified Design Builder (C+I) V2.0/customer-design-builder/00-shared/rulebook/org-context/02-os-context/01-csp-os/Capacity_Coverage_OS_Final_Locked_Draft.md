# Capacity Coverage OS — v1.9.1 (Locked) + Amendments Merged
### Draft for human review and locking — prepared by Agent 12.3 (rerun 2026-09-10)

> **What this document is:** the current locked Capacity Coverage OS doc (v1.9.1),
> merged with every amendment found in `working_amendments/` that belongs to this OS, in
> the doc's own original section format (§1–§13 + Appendices) — not a review report. Every
> place where the locked text and an amendment don't cleanly combine, or where this agent
> cannot determine the right call from source content alone, is marked inline with
> **[FOR HUMAN REVIEW — see #N]** and listed at the end. Nothing ambiguous has been
> silently resolved. Pending (not-yet-merged) content is marked using this OS doc's own
> existing bracket convention for open/undecided items — the same style the locked text
> itself already uses for its one native open item in §7.2 — rendered here as
> `[PENDING AMENDMENT — <name>, not yet merged]`.
>
> **Rerun note (2026-09-10):** this replaces the 2026-09-07 draft, which was built from a
> thin Agent 1.3 read (dependency lists and open items only, no transcribed section
> content) and therefore carried placeholder gaps everywhere the locked text needed to
> actually appear. Agent 1.3 has since been re-run against the full 838-line locked
> document; this draft folds that real content — full §1–§13 prose, invariant text,
> parameter values, state mechanics — into the same merge design used before. Agent 2.3's
> amendment mapping is unchanged since 2026-09-07 and is reused as-is.
>
> Sources: Agent 1.3 (locked-doc read, rewritten 2026-09-10, full 838-line document, two
> passes) and Agent 2.3 (amendment mapping, 2026-09-07, content-verified against a formal
> verification report, a founder approval brief, and an engineering handoff doc). This
> agent does not re-read source repos itself and does not use Agent 4.3's OSTF-rubric
> review as an input.

---

## §1 — Objective

**Problem solved:** there must be one system-defined authority for where service is
structurally possible, which CSPs are authorized to serve in each geography, how much load
each CSP can safely absorb, and whether structural redundancy exists. Without it,
geographic boundaries fragment across teams, zone presence becomes negotiable, capacity
caps become static or self-declared, redundancy risk stays invisible, and D&A OS routes on
unreliable supply topology.

The OS centralizes authoritative supply topology across two structural domains:
1. **Topology Domain** — zone definitions, boundaries, classification (slow-changing,
   versioned).
2. **Calibration Domain** — capacity caps, eligibility recalibration, coverage
   verification, redundancy evaluation (cycle-bound, performance-driven).

**Outputs:** (1) Zone Topology (versioned geographic structure incl. ZC-A/B/C
classification), (2) CSP-Zone Eligibility Map, (3) Dynamic Capacity Calibration (P46 caps
per CSP per zone), (4) Effective Coverage (declared vs outcome-derived, per CSP per
subzone), (5) Coverage Truth Signals (alternate-availability, cross-zone routing
directives), (6) Structural Supply Pressure Signals (redundancy risk, saturation, deficit,
zone viability) to D&A OS, Exit OS, Dashboard OS, Strategy layer.

**Governing principle:** Supply topology is system-defined (P1), not negotiated. Zone
eligibility is earned through operational qualification, not commercial agreement.
Capacity caps are performance-derived and pattern-evaluated (P5, P6), not self-declared.
Redundancy obligations are constitutional (P11) — structural dependency must be surfaced
and escalated under defined tiers, not silently tolerated. No CSP acquires or retains zone
presence through tenure, negotiation, or territory claim (P7). The OS does not make
commercial growth decisions and does not alter allocation outcomes to achieve growth
objectives; when D&A OS escalates structural redundancy risk, this OS has a constitutional
obligation to respond with structural action — escalation requires binding remediation, not
acknowledgment.

**One-line lock:** *"There is exactly one place in the system that defines where we serve,
who is eligible to serve there, and how much they can safely handle — and every answer is
system-derived, not negotiated."*

**Boundary:** does NOT decide whether to enter a new market, recruit CSPs, prioritize
commercial expansion, override allocation, or redistribute demand. It governs structural
supply topology of authorized geographies and surfaces structural gaps; Strategy decides
how to fill them. *No amendment touches this section.*

---

## §2 — Scope & Boundary

### 2.1 Two structural domains
**Domain A — Topology (Supply Constitution):** governs *where* and *who* — zone
creation/modification/retirement, boundary definitions (polygon, naming, versioning), Zone
Classification (ZC-A/B/C) assignment/reclassification, CSP-zone eligibility
authorization/revocation, multi-zone authorization governance, cross-zone routing directive
issuance, zone conflict resolution. Event-driven or periodic review, not cycle-bound;
changes require versioning + propagation; D&A OS consumes at allocation event time using
last-finalized topology version.

**Domain B — Calibration (Supply Regulator):** governs *how much* and *what condition* —
P46 dynamic capacity cap expansion/contraction, capacity saturation measurement, redundancy
feasibility assessment, COVERAGE_STATE_ALTERNATE_AVAILABLE computation, redundancy pressure
response (Tier 2 remediation obligation), zone viability signals, effective coverage
computation, over-cap breach tracking + forced stop, zone reclassification governance,
zone-level threshold calibration. Cycle-boundary-aligned with D&A OS's evaluation cycle
(same shared clock).

**Why one OS:** the atomic unit of supply truth is a CSP's authorized capacity within a
zone. Topology defines the container, calibration defines the capacity within it —
splitting them fragments the unit; combining without domain separation blurs governance
tempo.

### 2.2 Signal & decision authority
Zone definition → D&A/Exit/Dashboard OS; Zone classification (ZC-A/B/C) → D&A OS (P59
multiplier for INV-DAO-16); CSP-zone eligibility → D&A OS routing gate; Cross-zone routing
→ D&A OS (TRD-DAO-04 override); Capacity cap (P46, dynamic, per CSP per zone) → D&A OS
Stage 1 gate + Stage 3 load ratio; Alternate availability
(`COVERAGE_STATE_ALTERNATE_AVAILABLE`) → Exit OS S4 gate condition 3; Capacity saturation →
Dashboard/Strategy; Redundancy response (Tier 2 binding remediation plan) → D&A OS
INV-DAO-16 acknowledgment; Growth pressure → Strategy/Dashboard; Zone viability → Strategy
(B1 economic viability input); Effective coverage (`COVERAGE_SHRUNK`/`COVERAGE_RESTORED`) →
D&A routing, Visibility; Supply deficit → D&A continuity mode; Over-cap breach
(`CAPACITY_BREACH_CRITICAL`) → D&A forced stop.

**Critical signal distinction:** **ZONE_REDUNDANCY_PRESSURE** (dominance risk — one CSP
holds disproportionate zone share even though the zone has enough total capacity;
problem = replaceability) vs **ZONE_SUPPLY_PRESSURE** (insufficient total capacity to meet
demand or maintain viability; problem = scarcity — severity ADVISORY or CRITICAL,
determined solely by structural capacity metrics, never commercial urgency).

### 2.3 Out of scope
Market entry, CSP recruitment, commercial expansion prioritization, overriding/influencing
allocation, redistributing demand, defining quality thresholds/SLA, enforcement execution,
compensation determination, owning connection lifecycle states, determining exit
state/risk overlay. Boundary rule: this OS surfaces structural gaps; Strategy fills them.

### 2.4 Zone as atomic geographic unit
A zone is the smallest boundary within which allocation operates. Zone properties owned
here: unique ID + version, geographic polygon, Zone Classification, eligible CSP set with
per-CSP P46 cap, aggregate capacity profile, redundancy state, zone status
(ACTIVE/RESTRUCTURING/RETIRING/SUPPLY_CONSTRAINED/ZONE_INACTIVE). Every serviceable address
maps to exactly one active zone, no overlap, no orphans. Zone boundaries are versioned;
version changes propagate to D&A at next cycle boundary; active allocations continue under
the prior version until propagation completes. Zone retirement requires all active
connections reassigned/migrated first. Zone creation does not require CSP assignment — a
zone can start ACTIVE with zero eligible CSPs.

### 2.5 P46 Dynamic Capacity Calibration (the OS's central mechanic)
P46 is zone-specific, dynamic, performance-derived — never static, self-declared, or
negotiated.

**Calibration inputs:** Load Ratio = Active connections / current P46 cap, computed at
cycle boundary against the pre-change cap. Also: sustained SLA compliance under load,
historical install throughput, mean resolution time under load, zone-specific operational
conditions, active connection stock relative to cap.

**Active connection count — source of truth:** connections in ACTIVE state only per CL OS
v1.4; CL OS is sole source of truth, Capacity OS keeps no independent counter.

**Expansion logic:** cap increases only after N consecutive cycles (P60) of COMPLIANT
performance at ≥80% of current cap. Increment proportional to current cap (P61, e.g. +10%),
rounded up, minimum +5. Takes effect at next cycle boundary.

**Contraction logic:** pattern-based (P6) — a single bad cycle never contracts. Triggers
after N consecutive cycles (P62) of SLA below AT_RISK *while operating above* P63
(contraction load threshold) — degradation while underutilized is a Quality OS concern, not
capacity's. Decrement proportional to current cap (P64), rounded up, minimum -5.

**Contraction floor:** cap cannot go below initial cap (P65). Hitting the floor once is
logged, not actioned; twice within a rolling P73 window triggers mandatory eligibility
review with an explicit outcome (AUTHORIZED/SUSPENDED/REVOKED) within P68 cycles.
Contraction never triggers reallocation of existing connections.

**Cap freeze:** while AT_RISK or NON_COMPLIANT, expansion and contraction evaluation are
suspended; qualifying cycles are preserved, not reset.

**Calibration reason publication:** every `CAPACITY_CAP_UPDATED` payload must carry
`calibration_reason` per the AMT-CCO-07 priority rule (see §7.2) — never null.

**Initial cap for new CSPs:** conservative initial cap (P65), aligned with D&A OS's
ELIGIBLE_BASELINE ramp period (P45).

### 2.6 Zone Classification (ZC-A/B/C)

| Class | Meaning | Characteristics | P59 multiplier |
|---|---|---|---|
| ZC-A | Redundancy structurally viable | Urban, high-density, multiple potential CSPs | 1x (fastest escalation) |
| ZC-B | Redundancy feasible but constrained | Peri-urban, moderate density | 1.5x |
| ZC-C | Redundancy structurally limited | Rural, low-density, may not sustain multiple CSPs economically | 2x (slowest escalation) |

Classification is this OS's determination, never CSP-declared; governs INV-DAO-16
escalation *timing* only via P59 — it does not alter allocation hierarchy, quality
precedence, or routing logic (a maturity layer, not an escape hatch — Tier 3 applies to
every classification). ZC cannot change more often than P71 cycles; every change is logged
and takes effect at next cycle boundary with P69 propagation delay. If zone active
connections < P72, classification defaults to prior state. Every zone must have a
classification before D&A OS goes live; default ZC-A.

**Three-layer reclassification governance:** `predicted_zone_class` (detection output) →
`candidate_zone_class` (system proposal after persistence check) → `effective_zone_class`
(governed truth — the only value D&A reads). Restrictive moves auto-apply after
`T_ZONE_RECLASS_PERSISTENCE`; expansion moves require explicit approval.

**Zone-level threshold calibration:** Quality OS uptime thresholds (P02-P04) should be
calibrated per ZC — Bharat/ZC-C zones get realistic measurement floors (not lower
standards), accounting for external conditions outside CSP control.

### 2.7 CSP-Zone Eligibility
Structural decision, not commercial agreement, territory allocation, or permanent grant.
**Authorization criteria (all must pass):** Wiom onboarding complete (Asset Custody OS
confirms device custody); demonstrated operational capability (Quality OS confirms
COMPLIANT or ELIGIBLE_BASELINE); geographic operational reach; zone is ACTIVE. A CSP may be
authorized for multiple zones, each with independent P46. Authorization can be revoked via
pattern-based evaluation (P6); revocation emits `CSP_ZONE_ELIGIBILITY_{CSP}_{ZONE} =
REVOKED` → D&A sets INELIGIBLE_CAPACITY, without triggering immediate reallocation. No
territory entitlement.

### 2.8 Redundancy Obligation (three-tier escalation)
CCS is the authoritative emitter of ZONE_REDUNDANCY_PRESSURE/CRITICAL (computed from D&A
zone-share input data):
- **Tier 1 — ZONE_REDUNDANCY_PRESSURE (Advisory):** single eligible CSP above P56 for
  1×P58×P59 cycles. Monitoring only.
- **Tier 2 — ZONE_REDUNDANCY_CRITICAL (Binding):** at 2×P58×P59 cycles. This OS MUST
  acknowledge AND submit a structural remediation plan within P66 cycles (authorize
  additional CSP, restructure zone boundaries, issue cross-zone routing directive, or log
  structural infeasibility). Plan must include action type, execution timeline with
  milestone, and expected structural outcome.
- **Tier 3 — ELIGIBLE_CAPPED (Automatic):** D&A OS auto-applies at 3×P58×P59 cycles —
  growth throttle on the dominant CSP.

Tier 3 applies to every zone classification including rural ZC-C (INV-CCO-16 — wait, see
§8) — rural softness is handled via the P59 multiplier, not exemption.

### 2.9 Cross-Zone Routing Directives
D&A routes within zones by default; cross-zone routing requires an explicit directive from
this OS. Directive structure: source zone, target zone, eligible CSP set, reason, validity
period (≤P70), directive version. Cannot be standing, cannot auto-renew — renewal requires
fresh structural review with a new structural assessment ID.

### 2.10 Alternate Availability (COVERAGE_STATE_ALTERNATE_AVAILABLE)
Feeds Exit OS S4 gate condition (3). Computation: for the exiting CSP's zone, count
eligible CSPs (excluding the exiting CSP and any CSP in exit-active states S1-S5 — no
mutual alternate counting) with remaining P46 headroom. Aggregate headroom = Σ(P46 cap −
active connections). Signal = TRUE if aggregate headroom ≥ P67 × exiting CSP's active
connections, else FALSE. If this OS is unavailable, Exit OS S4 condition (3) is disabled
entirely.

### 2.11 Effective Coverage Model
Dual model: `declared_coverage(csp, subzone)` (CSP's claim) vs `effective_coverage(csp,
subzone)` (system truth — D&A uses this ONLY). Signals tracked per (csp_id, subzone_id,
window): install_attempts, install_successes, install_failures, failure_reason_code.

**Shrink rule:** IF install_attempts ≥ `P_CAP_MIN_SAMPLE` AND coverage_success_rate <
`P_CAP_MIN_SUCCESS_RATE` AND this persists for `P_CAP_SHRINK_PERSISTENCE` windows → shrink
effective_coverage, emit `COVERAGE_SHRUNK`.
**Restore rule:** success rate recovers for `P_CAP_RESTORE_PERSISTENCE` windows → expand
back, emit `COVERAGE_RESTORED`.
**Reason filtering:** only coverage-related failures count; customer no-show, reschedule,
pricing confusion are excluded.
**Confidence gate:** only HIGH-confidence sub-reasons drive immediate shrink/restore;
MEDIUM needs the persistence threshold; LOW is excluded entirely. No CSP self-override, no
manual ops-driven shrink — system-verified only.

`[PENDING AMENDMENT — Serviceability Patch v1.10, not yet merged]` Would extend this
section by making point-level serviceability a first-class CCS output and routing-gate
input (per the amendment's own numbering, "extends §2.11"), adding a new coverage-surface
lifecycle sub-section (its own numbering: new §2.16, §2.17, placed after §2.15 below), 3
new parameters (see §5), 4 new invariants (see §8), and 4 new failure modes (see §12). Not
reflected in the locked text above until merged.

### 2.12 Over-Cap Tracking
When D&A emits `P46_BREACH_BY_CONTINUITY`, this OS tracks the breach, surfaces overage to
Visibility/RMS, and monitors the `P_CAP_BREACH_MAX_DURATION` timer. **Forced stop:** if the
breach persists beyond that duration, emit `CAPACITY_BREACH_CRITICAL` and D&A must stop all
allocation to that CSP/zone. **Post-forced-stop:** zone stays SUPPLY_CONSTRAINED; if
ZONE_INACTIVE entry criteria are then met, ZONE_INACTIVE supersedes SUPPLY_CONSTRAINED and
is terminal until reversed.

### 2.13 SUPPLY_CONSTRAINED Zone State
Entry: on receipt of `ZONE_SUPPLY_DEFICIT_SIGNAL` from D&A. On entry: update zone state,
emit `ZONE_SUPPLY_ACTION_REQUIRED` (execution owned by Strategy & Operations NS5, not
CCS — CCS's job ends at signal emission), emit `ZONE_CAPACITY_DEFICIT_CONFIRMED`. On
recovery: emit `ZONE_SUPPLY_RECOVERY_DETECTED`; D&A exits continuity mode.

### 2.14 RETIRING Bounded
`P_ZONE_RETIRING_MAX` is a hard cap on RETIRING duration. At expiry, this OS *recomputes*
effective coverage state from then-current supply — not a simple revert. RETIRING can never
be permanent.

### 2.15 OPERATIONAL_HOLD Mechanism
A Wiom-initiated flag pausing new-connection routing to one CSP in one zone; bypasses
calibration entirely while active. Distinguished from SUPPLY_CONSTRAINED (zone-level) and
Enforcement OS SUSPENDED (performance-triggered) — these mechanisms are separate and can
coexist; OPERATIONAL_HOLD never modifies Enforcement OS posture.

**Lifecycle:** `OPERATIONAL_HOLD_APPLIED` → `calibration_reason = OPERATIONAL_HOLD`, D&A
stops routing new connections to that CSP-zone (existing connections unaffected).
`OPERATIONAL_HOLD_LIFTED` → `calibration_reason` reverts to the next applicable reason in
priority order, routing resumes at next calibration cycle.

**Rules:** per-CSP per-zone; existing connections never affected; must carry a documented
internal-audit reason (not published to D&A or CSP-facing surfaces); bounded by
`P_HOLD_MAX_DURATION` — beyond that, `OPERATIONAL_HOLD_EXPIRY_WARNING` is emitted; does not
modify the P46 cap value or pause expansion/contraction counters. Boundary: this OS
records/publishes hold state; NS5 initiates/lifts holds.

*(§2.1 through §2.15 above are the fully locked, unamended Scope & Boundary text. §2.16 and
§2.17 do not yet exist in the locked doc — they are proposed by the pending Serviceability
patch only; see the pending-amendment marker under §2.11 above.)*

---

## §3 — Primitives Implemented

**Constitutional:** P1 (System-Led Demand) — zone definitions, eligibility, and capacity
caps are system-determined; P4 (Risk Centralization) — Wiom owns supply-topology risk; P5
(Quality-Gated Growth) — capacity expansion requires sustained COMPLIANT performance under
load; P6 (Pattern-Based Enforcement) — contraction/revocation follow pattern evaluation,
never single events; P7 (No Territory Entitlement) — zone authorization creates no
ownership; P8 (Role-Appropriate Visibility) — CSPs see their own status/cap only, never
methodology or other CSPs' caps; P11 (Replaceability) — redundancy assessment ensures no
zone silently depends on a single CSP.

**Economic:** E1 (No Retroactive Changes) — cap changes are forward-effective only; E3 (No
Invisible Starvation) — cap contraction is never silent.

**Fairness:** F2 (Allocation Fairness) — allocation inputs are system-derived and
auditable; F4 (Transparency) — every zone/eligibility/cap change is logged with full audit
trail.

**Stability:** S2 (No Territory Entitlement) — zone eligibility is earned and revocable; S3
(Exit Is Valid) — zone topology stays functional when any CSP exits.

*No amendment adds, removes, or restates a primitive in this section — both pending
amendments are additive at the mechanism/event level, not the primitive level.*

---

## §4 — States & Transitions

### 4.1 Zone State (per zone)
```
ACTIVE -> [RESTRUCTURING] -> ACTIVE (new version)
       -> RETIRING -> RETIRED
       -> SUPPLY_CONSTRAINED -> ACTIVE (on recovery) or ZONE_INACTIVE
ZONE_INACTIVE -> ACTIVE (on first CSP assignment)
```
ACTIVE (live, D&A routes within it; zero-CSP zones can start here) → RESTRUCTURING
(boundaries/classification being modified, prior version stays in force) → RETIRING (no new
allocations, existing connections being migrated, bounded by `P_ZONE_RETIRING_MAX`) →
RETIRED (archive only) → SUPPLY_CONSTRAINED (supply deficit; `ZONE_SUPPLY_ACTION_REQUIRED`
emitted to NS5) → ZONE_INACTIVE (terminal no-supply state; entry requires zero active
connections, `pipeline_present = false`, zero CSPs for ≥`P_ZONE_INACTIVE_PERSISTENCE`,
Capacity confirms — hard to enter by design; missing `ZONE_PIPELINE_STATUS` defaults
`pipeline_present` to false).

**State rules:** zone state is this OS's sole authority. RESTRUCTURING→ACTIVE requires all
existing connections mapped to the new zone version. RETIRING requires
ACTIVE_CONNECTION_COUNT = 0 before RETIRED. ZONE_INACTIVE supersedes SUPPLY_CONSTRAINED once
its criteria are met and is terminal until reversed — BUT RETIRING takes precedence over
ZONE_INACTIVE if both conditions hold simultaneously. ZONE_INACTIVE→ACTIVE fires on first
CSP assignment.

### 4.2 CSP-Zone Eligibility State (per CSP per zone)
AUTHORIZED (eligible) → SUSPENDED (temporarily ineligible, existing connections unaffected,
via pattern-based evaluation) → REVOKED (permanently removed, terminal for the current
authorization cycle) / PENDING (application under evaluation). Transitions:
PENDING→AUTHORIZED on successful evaluation; AUTHORIZED→SUSPENDED via P6;
SUSPENDED→AUTHORIZED requires demonstrated recovery over P68 cycles; PENDING→REVOKED on
evaluation failure.

### 4.3 Capacity Cap State (per CSP per zone)
Initial cap set (P65 on authorization) → Cap expansion (N cycles COMPLIANT at ≥80% cap,
P60: +P61, forward-effective) → Cap contraction (N cycles degraded under load, P62/P63:
-P64, forward-effective, existing connections unaffected) → Cap freeze (while
AT_RISK/NON_COMPLIANT: no expansion, no contraction, qualifying cycles preserved) → Cap
reset (re-authorization after revocation: returns to P65). Cap changes take effect only at
cycle boundary. Minimum cap during normal operation is P65; cap = 1 only as an absolute
system floor. Expansion can continue even after D&A OS applies a Tier 3 growth throttle —
the throttle affects allocation eligibility, not P46 calibration.

### 4.4 Redundancy State (per zone)
REDUNDANT (≥2 eligible CSPs, no single CSP >P56 of zone connections) / CONCENTRATED (≥2
eligible CSPs, one holds >P56) / SINGLE_CSP (exactly one eligible CSP) / NO_SUPPLY (zero
eligible CSPs; `ZONE_SUPPLY_PRESSURE` emitted). P55 (Tier 2 CRITICAL threshold) is stricter
than P56 (Tier 1 PRESSURE threshold): P55 < P56, so PRESSURE fires first, CRITICAL second.
Computed at cycle boundary; diagnostic, does not directly trigger allocation changes.

`[PENDING AMENDMENT — Serviceability Patch v1.10, not yet merged]` Would add a new
coverage-surface lifecycle running alongside this zone-state machine (initial radius,
shrink/expand evaluation windows — see §5 for the associated parameters), driven by
install-outcome signals (see §7).

---

## §5 — Parameters & Thresholds (SPR-Registered)

**Defined parameters (with values):**

| Param | Definition | Value | Scope/Tier |
|---|---|---|---|
| P60 | N_expansion_qualifying_cycles | 3 cycles | per-zone, Tier 2 |
| P61 | M_expansion_increment | 10% of current cap (round up, min +5) | per-zone, Tier 2 |
| P62 | N_contraction_qualifying_cycles | 4 cycles | per-zone, Tier 2 |
| P63 | M_contraction_load_threshold | 60% of cap | per-zone, Tier 2 |
| P64 | M_contraction_decrement | 5% of current cap (round up, min -5) | per-zone, Tier 2 |
| P65 | N_initial_cap | 50 connections (also contraction floor) | per-zone, Tier 2 |
| P66 | N_remediation_plan_deadline | 2 cycles | Global, Tier 1 |
| P67 | M_alternate_coverage_threshold | 30% | Global, Tier 2 |
| P68 | N_eligibility_recovery_cycles | 2 cycles | per-zone, Tier 2 |
| P69 | N_zone_version_propagation_delay | 1 cycle | Global, Tier 2 |
| P70 | T_cross_zone_directive_max_validity | 30 days | Global, Tier 2 |
| P71 | N_zone_classification_review_cadence | 12 cycles | Global, Tier 2 |
| P72 | N_min_zone_connections_for_classification | 20 connections | per-zone, Tier 3 |
| P73 | N_contraction_floor_review_window | 6 cycles | per-zone, Tier 2 |
| P152 / P_CONTINUITY_MAX_DURATION | continuity_max_duration | 240 days | Global, Calibration |

**Collision warning (RECON FIX-CRIT-019, carried forward as-is):** Asset Custody OS v1.11
incorrectly reuses "P60" for "CSP device cap" in 5 places; P60 here is exclusively
N_expansion_qualifying_cycles. ACO must be corrected to a separate P-number — see
FIX-CRIT-004 in Asset Custody OS. Do not change this OS's P60 definition.

**TBD parameters — 12–13 of roughly 25 registered parameters remain undefined in the source
itself** (pre-existing, self-acknowledged gaps, not introduced by either pending
amendment): P55 (`CCO_N_ZONE_REDUNDANCY_CRITICAL`, Tier 2 threshold, "TBD — Satyam sets
before codegen"), P56 (`CCO_N_ZONE_REDUNDANCY_PRESSURE`, Tier 1 threshold, must satisfy
P55 < P56, "TBD — Satyam sets before codegen"), `T_ZONE_RECLASS_PERSISTENCE`,
`P_CAP_BREACH_MAX_DURATION` (range noted 30-60 days), `P_ZONE_RETIRING_MAX`,
`P_CAP_MIN_SAMPLE`, `P_CAP_MIN_SUCCESS_RATE` (range noted 70-80%),
`P_CAP_SHRINK_PERSISTENCE`, `P_CAP_RESTORE_PERSISTENCE` (range noted 2-3),
`P_CAP_SECOND_CSP_TARGET` (range noted 2-4 weeks urban), `P_ZONE_INACTIVE_PERSISTENCE`,
`P_CAP_DEMAND_FLOOR` ("TBD — set before codegen"), `P_HOLD_MAX_DURATION` (recommended 30
days).

**[FOR HUMAN REVIEW — see #4]** P46 (the capacity cap itself) and P58/P59 (Tier escalation
multipliers) are referenced throughout §2 and §4 above but do not appear as rows in this
parameter table at all in the locked source — the table jumps from P56 straight to P60.
Confirmed present in Agent 1.3's full transcription, not an artifact of a thin prior read;
this is a pre-existing completeness gap in the locked doc itself, not something either
pending amendment touches.

`[PENDING AMENDMENT — Serviceability Patch v1.10, not yet merged]` Adds three new
parameters: `P_COVERAGE_INITIAL_RADIUS`, `P_COVERAGE_SHRINK_EVAL_WINDOW`,
`P_COVERAGE_EXPAND_EVAL_WINDOW`.

---

## §6 — Wave Assignment & Dependencies

**Wave 2** — Levers & Lifecycle, drafted after D&A OS v1.1 (locked) since D&A OS defines
the interface contracts this OS must satisfy.

**Upstream (reads from):** Quality OS v1.15 (SLA state, pattern history), Enforcement OS
v1.10 (suspension state), Exit OS v1.11 (exit state S0-S6, exiting CSP connection count),
D&A OS v1.7 (ZONE_DEMAND_PRESSURE, zone share + connection stock, P46_BREACH_BY_CONTINUITY,
ZONE_SUPPLY_DEFICIT_SIGNAL), Asset Custody OS v1.8 (device custody confirmation), Connection
Lifecycle OS v1.5 (activation/pause/deactivation events for the P46 load ratio),
Strategy/Onboarding NS5 (ZONE_PIPELINE_STATUS), SPR v1.2 (parameters P60-P73+).

**Downstream (writes to):** D&A OS v1.7 (ZONE_DEFINITION, ZONE_CLASSIFICATION,
CSP_ZONE_ELIGIBILITY, P46 per CSP per zone, CROSS_ZONE_DIRECTIVE,
ZONE_REDUNDANCY_PRESSURE/CRITICAL, CAPACITY_BREACH_CRITICAL,
ZONE_CAPACITY_DEFICIT_CONFIRMED, ZONE_SUPPLY_RECOVERY_DETECTED, OPERATIONAL_HOLD_
APPLIED/LIFTED); Exit OS v1.11 (COVERAGE_STATE_ALTERNATE_AVAILABLE); Dashboard OS (zone
topology, eligibility maps, cap history, redundancy state); Strategy layer
(ZONE_SUPPLY_PRESSURE, ZONE_VIABILITY); Strategy & Operations NS5
(ZONE_SUPPLY_ACTION_REQUIRED); Strategy + Dashboard OS (STRUCTURAL_NON_COMPLIANCE); D&A +
Visibility (COVERAGE_SHRUNK/RESTORED); Visibility (ZONE_SUPPLY_DEFICIT_PERSISTING,
OPERATIONAL_HOLD_EXPIRY_WARNING).

*No amendment touches this section directly*, though both pending amendments add new
cross-OS event traffic (see §7).

---

## §7 — Interface Contract

### 7.1 Reads-from
Quality OS v1.15 `EVALUATION_CYCLE_CLOSED` (per CSP at cycle boundary) and
`QUAL_PATTERN_DETECTED`; Enforcement OS v1.10 `ENFORCEMENT_POSTURE_UPDATED`; Exit OS v1.11
`EXIT_STAGE_CHANGED` (schema pinned to Exit OS v1.11 §7.2.1, inlined from ESR v2.26); D&A OS
v1.7 `ZONE_DEMAND_PRESSURE`, zone share + connection stock, `P46_BREACH_BY_CONTINUITY`,
`ZONE_SUPPLY_DEFICIT_SIGNAL`; Asset Custody OS v1.8 `CUSTODY_STATE_CHANGED`; CL OS v1.5
connection-state events; Strategy/Onboarding NS5 `ZONE_PIPELINE_STATUS`; SPR v1.2
parameters.

### 7.2 Writes-to and the `calibration_reason` contract
Writes `ZONE_DEFINITION`, `ZONE_CLASSIFICATION`, `CSP_ZONE_ELIGIBILITY`,
`CAPACITY_CAP_UPDATED` (P46 + `calibration_reason`), `CROSS_ZONE_DIRECTIVE` to D&A OS;
`COVERAGE_STATE_ALTERNATE_AVAILABLE` to Exit OS; topology/redundancy/cap history to
Dashboard OS continuously; `ZONE_SUPPLY_PRESSURE` to Strategy; `ZONE_SUPPLY_ACTION_REQUIRED`
to NS5; `CAPACITY_BREACH_CRITICAL`, `ZONE_CAPACITY_DEFICIT_CONFIRMED`,
`ZONE_SUPPLY_RECOVERY_DETECTED` to D&A; `COVERAGE_SHRUNK`/`RESTORED` to D&A + Visibility;
`ZONE_SUPPLY_DEFICIT_PERSISTING` to Visibility.

**`CAPACITY_CAP_UPDATED` payload:** `p46_cap`, `change_direction` (EXPANDED/CONTRACTED/
UNCHANGED), `calibration_reason` (enum, per AMT-CCO-07, already merged — new in v1.9),
`effective_date`.

**`calibration_reason` enum, mapping, and priority (AMT-CCO-07, already merged):**

| Value | Maps to | Set when |
|---|---|---|
| `ELIGIBLE` | Default, no blocking condition | AUTHORIZED, below cap, Quality composite ≠ AT_RISK/NON_COMPLIANT, no COVERAGE_CONSTRAINED flag, no OPERATIONAL_HOLD |
| `QUALITY_GATE` | Cap freeze (§2.5) | Quality composite = AT_RISK or NON_COMPLIANT at calibration time |
| `DEMAND_INSUFFICIENT` | Demand below floor | `ZONE_DEMAND_PRESSURE` below `P_CAP_DEMAND_FLOOR` |
| `COVERAGE_CONSTRAINED` | Effective coverage model (§2.11) | subzone(s) have effective_coverage < declared_coverage (COVERAGE_SHRUNK) |
| `OPERATIONAL_HOLD` | OPERATIONAL_HOLD mechanism (§2.15) | Hold flag active on the CSP record |

**Priority order (highest first, only one reason published):** 1. OPERATIONAL_HOLD →
2. QUALITY_GATE → 3. COVERAGE_CONSTRAINED → 4. DEMAND_INSUFFICIENT → 5. ELIGIBLE.

**`COVERAGE_SHRUNK` payload** (inlined from ESR v2.27, authoritative): zone_id, csp_id,
previous_coverage, new_coverage, shrink_reason, shrunk_at. **`COVERAGE_RESTORED` payload:**
zone_id, csp_id, previous_coverage, restored_coverage, restored_at. **`CROSS_ZONE_DIRECTIVE`
payload** (RECON FIX-CRIT-021): directive_id, source_zone_id, target_zone_id,
directive_type, issued_at.

**Native open item, carried forward unresolved, not a merge conflict:**
`[REQUIRES HUMAN DECISION (RECON FIX-CRIT-021): Enumerate all ZONE_REDUNDANCY_* and
OPERATIONAL_HOLD_* sub-events. Confirm field lists. Note: zone_id type is string per ESR
v2.26 Section 1.1.]` — this is the locked doc's own pre-existing flag, reproduced verbatim;
the payload schemas for `ZONE_REDUNDANCY_PRESSURE`, `ZONE_REDUNDANCY_CRITICAL`,
`OPERATIONAL_HOLD_APPLIED`, `OPERATIONAL_HOLD_LIFTED`, and `OPERATIONAL_HOLD_EXPIRY_WARNING`
are genuinely unspecified in the locked source (only trigger conditions and consumers are
defined). Neither pending amendment resolves it.

### 7.3 Contract rules
All signals are system-verifiable, no narrative. Topology Domain signals propagate with
version + effective date; Calibration Domain signals take effect at next cycle boundary.
`COVERAGE_STATE` is computed on demand, never pre-cached. This OS never emits allocation
recommendations. There is no emergency override for zone definitions, eligibility, or
capacity caps. D&A OS must pass `calibration_reason` through verbatim to the Exposure
Drilldown API response (no transformation/inference); D&A OS amendment required to add the
field to that read model.

`[PENDING AMENDMENT — Serviceability Patch v1.10, not yet merged]` Would add a new
install-outcome consumption contract (its own numbering: new §6.3) making CCS a consumer of
install-outcome signals for coverage-surface calibration.

`[PENDING AMENDMENT — Rescue Amendment v1.10, not yet merged]` Would add a handler for a
new `CL_CONNECTION_RESCUED` event sourced from Connection Lifecycle OS v1.8, re-incrementing
the active-connection count on a rescued/un-deactivated connection. Consumer audit only —
no other interface surface touched.

---

## §8 — Invariants

- **INV-CCO-01** Every serviceable address maps to exactly one active zone; no overlap, no
  orphan addresses.
- **INV-CCO-02** Zone definitions are versioned; every version change logged.
- **INV-CCO-03** P46 capacity cap is performance-derived and system-set — no
  self-declaration, no negotiation, no manual override.
- **INV-CCO-04** Cap expansion requires sustained COMPLIANT performance at ≥80% of current
  cap, no exceptions.
- **INV-CCO-05** Cap contraction follows pattern-based evaluation (P6); a single bad cycle
  does not contract.
- **INV-CCO-06** Zone Classification governs escalation timing only — does NOT alter
  allocation hierarchy, quality precedence, or routing logic.
- **INV-CCO-07** Tier 3 (growth throttle) must exist for ALL zone classifications; ZC-C
  zones get more time, not exemption.
- **INV-CCO-08** Tier 2 requires a structural remediation plan within P66 cycles;
  acknowledgment without action is non-compliant. A valid `REMEDIATION_PLAN_SUBMITTED`
  event = plan acceptance (`remediation_plan_accepted` set true on first valid submission);
  invalid submissions do not constitute acceptance.
- **INV-CCO-09** CSP-zone eligibility is structural and revocable — no entitlement through
  tenure.
- **INV-CCO-10** Zone retirement requires ACTIVE_CONNECTION_COUNT = 0 before RETIRED.
- **INV-CCO-11** Cross-zone directives have explicit validity not exceeding P70, no
  auto-renewal.
- **INV-CCO-12** Cap contraction does not trigger reallocation of existing connections;
  forward-effective only.
- **INV-CCO-13** This OS does not determine, influence, or optimize allocation decisions —
  D&A OS is sole allocation authority.
- **INV-CCO-14** COVERAGE_STATE_ALTERNATE_AVAILABLE is computed from system-verifiable
  data, no estimation.
- **INV-CCO-15** All cap, eligibility, and zone changes are logged with full audit trail.
- **INV-CCO-16** Cap contraction cannot push below P65; two floor-hits within P73 cycles
  triggers eligibility review; a single hit is logged, not actioned.
- **INV-CCO-17 (No Mutual Alternate Counting)** CSPs in exit-active states (S1-S5) must not
  be counted as alternate supply for each other or for any zone coverage computation.
- **INV-CCO-18 (RETIRING Is Bounded)** No zone may remain in RETIRING beyond
  `P_ZONE_RETIRING_MAX`; at expiry, state is recomputed.
- **INV-CCO-19 (Effective Coverage Is Outcome-Derived)** D&A must route using
  `effective_coverage`, not `declared_coverage`.
- **INV-CCO-20** `calibration_reason` is always present in `CAPACITY_CAP_UPDATED`, never
  null; ELIGIBLE is the default.
- **INV-CCO-21** `calibration_reason` priority order is fixed per AMT-CCO-07 §1; no
  consumer may derive or override the reason from other fields.
- **INV-CCO-22** OPERATIONAL_HOLD does not modify P46 cap value, Enforcement OS posture, or
  cap expansion/contraction evaluation counters.
- **INV-CCO-23** OPERATIONAL_HOLD is per-CSP per-zone — a hold on one CSP in one zone does
  not affect other CSPs in the same zone or the same CSP in other zones.

*(INV-CCO-01 through INV-CCO-23 above are the full, fully locked invariant set — INV-CCO-17
through INV-CCO-20 are the ones already merged from AMT-CCO-07, as annotated.)*

`[PENDING AMENDMENT — Serviceability Patch v1.10, not yet merged]` **[FOR HUMAN REVIEW —
see #1]** The Serviceability patch's own text proposes four new invariants numbered
INV-CCO-17 through INV-CCO-20 — a direct ID collision with the four already-merged,
substantively unrelated invariants of the same numbers listed above. This draft applies
Agent 2.3's recommended fix — renumbering the amendment's four proposed invariants to the
next free IDs — represented here as:

- `INV-CCO-24` (proposed, ex-"17"): CCS is sole authority for point-level serviceability.
- `INV-CCO-25` (proposed, ex-"18"): Routing occurs on effective, not declared, coverage.
- `INV-CCO-26` (proposed, ex-"19"): Serviceability only narrows the candidate set; it does
  not itself select a CSP.
- `INV-CCO-27` (proposed, ex-"20"): Coverage-surface shrink/expand is pattern-based, not
  single-event-triggered.

This renumbering has not been confirmed by a human reviewer and no cross-reference sweep
has been run against it — see item #1 at the end of this document.

---

## §9 — Trade-offs

- **TRD-CCO-01** Performance-derived caps vs CSP-declared — chose performance-derived for
  verifiability and non-negotiability.
- **TRD-CCO-02** Conservative initial cap (P65) vs generous — chose conservative for
  customer-experience protection.
- **TRD-CCO-03** Pattern-based contraction vs immediate — chose pattern-based for P6
  consistency and investment predictability.
- **TRD-CCO-04** Contraction only under load (P63) vs anytime — an underutilized CSP with
  poor quality keeps its cap; quality-while-underutilized is Quality OS's concern.
- **TRD-CCO-05** ZC as timing modifier vs routing exception — rural zones cannot escape
  redundancy obligations.
- **TRD-CCO-06** Structural remediation vs commercial recruitment — recruitment is
  Strategy layer's job.
- **TRD-CCO-07** On-demand COVERAGE_STATE vs pre-cached — accuracy beats speed here.
- **TRD-CCO-08** Versioned zone changes with P69 delay vs immediate — prevents mid-cycle
  disruption.
- **TRD-CCO-09** No standing cross-zone directives — administrative overhead, but prevents
  topology drift.
- **TRD-CCO-10** Expansion proceeds regardless of concentration — concentration is D&A's
  domain via Tier 3; Capacity governs quality-under-load truth only.

*No amendment touches this section.*

---

## §10 — Structural Assumptions

- **ASM-CCO-01** Quality OS SLA state is current at cycle boundary. Mitigation: degraded
  mode pauses cap calibration.
- **ASM-CCO-02** D&A OS data is accurate at cycle boundary. Mitigation: treated as
  authoritative.
- **ASM-CCO-03** Geographic polygons are sufficient for address mapping. Mitigation:
  unmapped addresses default to the nearest zone with an audit flag.
- **ASM-CCO-04** Strategy layer exists to consume supply pressure signals. Mitigation
  (interim): Dashboard OS surfaces them for visibility.
- **ASM-CCO-05** CSP operational reach is verifiable. Mitigation: Asset Custody + Quality
  OS confirm reach.
- **ASM-CCO-06** Cap calibration logic is tunable via SPR. Mitigation: logic is
  parameterized (P60-P65).
- **ASM-CCO-07** Zone Classification is stable at P71 cadence. Mitigation: minimum P71
  cadence plus audit trail.
- **ASM-CCO-08** Exit OS pushes connection count needed for COVERAGE_STATE. Mitigation:
  degraded mode disables S4 condition (3).

*No amendment touches this section.*

---

## §11 — Feedback Loops

- **LOOP-CCO-01** Quality → Cap Expansion → More Connections → Sustained Quality — the
  OS's primary growth mechanism.
- **LOOP-CCO-02** Load Degradation → Cap Contraction → Reduced Routing → Recovery —
  contraction is breathing room, not punishment.
- **LOOP-CCO-03** Redundancy Pressure → Remediation → Zone Health — pressure creates
  binding structural response.
- **LOOP-CCO-04** Exit → Coverage Gap → Supply Pressure → Strategy — supply gaps are never
  silent.
- **LOOP-CCO-05** Zone Classification → Escalation Timing → Remediation Pacing — as a zone
  matures and reclassifies, tighter discipline follows.

*No amendment touches this section.*

---

## §12 — Failure Modes & Rollback

- **FM-CCO-01** Quality OS unavailable → cap calibration pauses, paused cycles don't count.
- **FM-CCO-02** D&A OS data unavailable → redundancy assessment pauses, uses last-known
  data.
- **FM-CCO-03** Tier 2 deadline exceeded → `STRUCTURAL_NON_COMPLIANCE` emitted, Tier 3
  continues; late remediation accepted but flagged.
- **FM-CCO-04** Zone boundary conflict → defaults to the lower zone ID, must resolve before
  next cycle.
- **FM-CCO-05** CSP authorized but has no device custody → `ELIGIBILITY_INCONSISTENCY`
  flag, eligibility review initiated.
- **FM-CCO-06** All CSPs exit a zone → NO_SUPPLY, `ZONE_SUPPLY_PRESSURE` CRITICAL;
  connections enter `REALLOCATION_PENDING`.
- **FM-CCO-07** Cap expansion creates concentration → treated as normal; D&A handles it via
  INV-DAO-16 (by design, TRD-CCO-10).
- **FM-CCO-08** Cross-zone directive expires with active connections → reverts to
  zone-contained; existing connections stay (sticky).
- **FM-CCO-09** Zone retirement with active connections → RETIRING blocks new allocations
  until count = 0, bounded by `P_ZONE_RETIRING_MAX`.
- **FM-CCO-10** Duplicate zone definition → rejected, existing zone takes precedence.
- **FM-CCO-11** Exit OS unavailable for COVERAGE_STATE → COVERAGE_STATE = UNKNOWN, S4
  condition (3) disabled; T_execute cutoff applies instead.

**Degraded mode principles:** last-known-good state used, never estimated; cap calibration
pauses (paused cycles don't increment P60/P62 counters); all degraded-mode decisions are
flagged; the Topology Domain continues on its own data; the Calibration Domain pauses if
upstream is unavailable; redundancy assessment continues with local data; auto-resolves
when upstream is restored.

`[PENDING AMENDMENT — Serviceability Patch v1.10, not yet merged]` Adds four new failure
modes: FM-CCO-SVC-01, FM-CCO-SVC-02, FM-CCO-SVC-03, FM-CCO-SVC-04.

`[PENDING AMENDMENT — Rescue Amendment v1.10, not yet merged]` Adds three new failure
modes: FM-CCO-RESCUE-01, FM-CCO-RESCUE-02, FM-CCO-RESCUE-03. **[FOR HUMAN REVIEW — see #2]**
`FM-CCO-RESCUE-02`'s rationale text differs between the two on-disk copies of this amendment
(`RESCUEAMENDMENTS_0405/` vs. `RESCUEAMENDMENTS_0405 copy/`) — one attributes the failure to
"a deeper inconsistency such as a corrupted allocation record," the other to "possible if
D&A OS rejects rescue per FM-DAO-RESCUE-01." Both copies carry the identical commit
timestamp, so provenance alone cannot say which is the edited-forward version. Reproduced
here using the original folder's wording as a placeholder pending human confirmation — a
choice of convenience, not a determination that this copy is authoritative.

---

## §13 — Version History & Lock Status

v0.1-v0.7 (2026-03-02, iterative drafting) → v1.0 (2026-03-02, LOCKED) → v1.1 (2026-03-07,
CL OS active-count source) → v1.2 (2026-03-19, zone reclassification 3-layer model,
over-cap forced stop, INV-CCO-17/18/19 added, SUPPLY_CONSTRAINED, Tier 3 universal) → v1.3
(2026-03-23, SUPPLY_CONSTRAINED ownership by NS5, ZONE_INACTIVE pipeline guard) → v1.4
(2026-03-24, P55/P56 formally authorized) → v1.5 (2026-04-06, dead-concept removal, PROPOSED
merged into ACTIVE, ZONE_INACTIVE→ACTIVE, PENDING→REVOKED, RETIRING precedence, P152
ownership confirmed) → v1.6 (2026-04-06, mechanical fixes) → v1.7 (2026-04-07,
ZONE_REDUNDANCY_PRESSURE/CRITICAL emitter attribution corrected to CCS) → v1.8 (2026-04-08,
§7.1 canonicalized to ESR event names) → **v1.9** (April 2026, AMT-CCO-07 —
`calibration_reason` enum, OPERATIONAL_HOLD, 2 new parameters, INV-CCO-20 through 23 added)
→ **v1.9.1** (2026-04-14, OS Reconciliation fix phase: event payload schemas corrected per
ESR v2.27, cross-OS event registrations, parameter fixes, version reference sweep, type
standardizations).

**Lock status:** document text states "This document is LOCKED (v1.9)" even though the
header and change log show the current version as v1.9.1 — v1.9.1 is a
reconciliation/fix pass on top of the v1.9 lock, not a new unlock. Any further amendments
require the formal unlock procedure with version bump and consultant review.

**Appendix references (not embedded in this doc):** Appendix A — Zone Definition Interface
Specification (shared with D&A OS); Appendix B — P46 Calibration Specification; Appendix C
— Zone Classification Methodology; Appendix D — Redundancy Remediation Playbooks; Appendix
E — Cross-Zone Routing Directive Specification.

**[FOR HUMAN REVIEW — see #3]** Both pending amendments independently claim to move this OS
from v1.9.1 to "v1.10" (Serviceability patch dated April 13, 2026; Rescue amendment dated
2026-05-04). They touch different mechanisms — routing-gate serviceability vs.
rescued-connection accounting — and combine into this single draft without any content
conflict, but only one of the two can actually land as "v1.10"; the other must become
v1.11, or the two must be released together as one combined v1.10 note.

**[FOR HUMAN REVIEW — see #5]** The Rescue Amendment's own founder-approval brief
(`RESCUEAMENDMENTS_0405/0_Founder_Approval_Brief.md`) is headed "Status: DRAFT — pending
founder approval" (dated 2026-05-04), and no verification report exists for this package
(unlike AMT-CCO-07's, which has one). No later "approved" or "locked" marker for it exists
anywhere in the tree as of the most recent amendment read (2026-09-07). This draft has
provisionally included the Rescue Amendment's content above on the assumption that
"pending" amendments are meant to be represented (per this task's design), not that the
amendment is approved — a human should confirm whether a still-DRAFT, unapproved package
belongs in the locking candidate at all, or should be held out until founder approval
lands.

---

## For human review (every item this agent could not resolve from source content alone)

1. **Invariant ID collision (§8).** The Serviceability patch's proposed invariants reuse
   IDs INV-CCO-17–20, which the locked doc already assigns to four unrelated, already-merged
   invariants from AMT-CCO-07. This draft renumbers the proposal to INV-CCO-24–27 per Agent
   2.3's recommendation, but a human must confirm the renumbering and check for any other
   document that cross-references the amendment's original 17–20 numbering.
2. **Duplicate-folder text divergence (§12).** `FM-CCO-RESCUE-02`'s rationale text differs
   between `RESCUEAMENDMENTS_0405/` and `RESCUEAMENDMENTS_0405 copy/`, with identical commit
   timestamps and no history to establish which is authoritative. A human familiar with the
   repo needs to say which folder is canonical (or reconcile the two rationale texts).
3. **Version-number collision (§13).** Both pending amendments claim "v1.10" independently.
   Only one can hold that number once adopted — needs a human sequencing/versioning
   decision (the other becomes v1.11, or the two ship as one combined v1.10 release).
4. **P46/P58/P59 missing from the §5 parameter table.** These parameters are referenced
   constantly throughout the locked doc's §2 and §4 mechanics but never appear as rows in
   the §5 parameter table (which skips from P56 to P60). Confirmed against Agent 1.3's full
   transcription of the locked source, not an artifact of a thin prior read. This is a
   pre-existing authoring gap in the locked text — not something either pending amendment
   touches — but is close enough to a genuine ambiguity (are these three parameters simply
   undocumented, or does the table have a transcription drop?) to warrant a human check
   against the source repository directly.
5. **Rescue Amendment approval status (§13).** Its founder-approval brief is marked DRAFT
   with no later approval or verification-report evidence found. A human needs to confirm
   whether this still-unapproved package should be part of the locking candidate at all.

**Also carried forward, not a merge conflict, no action needed from this agent:**
- The locked doc's own native open item, `[REQUIRES HUMAN DECISION (RECON FIX-CRIT-021)]`
  in §7.2 (undefined ZONE_REDUNDANCY_*/OPERATIONAL_HOLD_* sub-event field lists), predates
  this merge and is reproduced as-is — neither pending amendment resolves it.
- 12–13 of ~25 registered parameters remain marked TBD in §5 (pre-existing, not introduced
  by either pending amendment; see the "TBD parameters" list in §5 above for values and
  hints already on record, e.g. `P_CAP_BREACH_MAX_DURATION` 30-60 days,
  `P_CAP_MIN_SUCCESS_RATE` 70-80%).
