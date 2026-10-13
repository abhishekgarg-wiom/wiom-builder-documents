# WIOM CUSTOMER SYSTEM
# SERVICE QUALITY DRIVER
## Version 2.0 — LOCKED

**Date:** June 16, 2026
**Locked by:** Consolidation — Adit (Jun 16 2026). Source: v1.0 (May 18) + v1.0.1 (May 19) + v1.1 (Jun 8) + v1.2 (Jun 11) + v1.3 (Jun 12 — Closure rename cascade). Authoring gaps fixed: §11 duplicate-heading renumbered (§11.3→§11.4), CP-SQ-13 name corrected (EXIT_CONFIRMED→CLOSURE_CONFIRMED), footer version corrected (v1.2→v2.0), §2.1 item 11 partial rename corrected.
**Category:** Base-State OS

---

## §1 — OBJECTIVE

The Service Quality Driver produces canonical, decomposed, operational truth about service health per service instance. It senses quality, normalizes signals, attributes degradation causes, scores confidence, and emits canonical quality state.

It is a governed truth-production system — not a monitoring system, not an outage management system, not a support system.

**One-line lock:** SQ Driver emits truth. It does not fix internet.

**Business outcome metric:** Continuation rate by SQ state (reported, validates). Directly measurable: cohort customers by emitted quality state, compare continuation rate per cohort. Already validated by team data — see §5.1.

**Governing OS integrity metric:** % of lapsed service instances where SQ attribution aligns with post-lapse validated causal evidence (governs OS health).

**Justification:** 20-28% of non-recharges are directly quality-linked (team data, analytics-backed). 30-40% including trust-traced quality failures (first-principles estimate — different measurement boundary, not a contradiction). This invisible lapse is the headline gap SQ Driver closes.

**Buildability evidence:** 93% of recharge cycles are already classifiable into definite quality states using existing signals (team analytics). This spec is implementable now — not a future aspiration.

**Kill test:** If after one cycle: attribution accuracy (manual sample) has not improved AND downstream OSes are not consuming SQ emissions for posture/intervention decisions → SQ Driver is not producing usable truth. Diagnose.

---

## §2 — SCOPE & BOUNDARY

### 2.1 What This OS Does

1. Senses service quality per service_instance_id from telemetry, complaints, and system signals
2. Normalizes raw signals into canonical quality state (Healthy / Degraded / Intermittent / Unusable / Unknown)
3. Attributes degradation to fault domains using two-layer model (FAULT_DOMAIN + ATTRIBUTION_DETAIL)
4. Scores confidence per emission (low / medium / high)
5. Emits decomposed canonical truth — STATE + FAULT_DOMAIN + SCOPE + CONFIDENCE + temporal context + OPERATIONAL_METRICS
6. Tracks per-netbox telemetry reliability as an attribute
7. Detects cluster-wide degradation (cross-netbox correlation)
8. Learns per-netbox baselines for deviation detection
9. Maintains restoration-window observation (post-recovery stability verification)
10. Triggers truth-maintenance actions only: diagnostics, probes, verification, evidence collection, confidence recalculation
11. *(v1.1)* Manages monitoring lifecycle: ACTIVE → SUSPENDED (on CLOSURE_INITIATED) → RESUMED (on RECALL_CANCELLED) or HALTED (on CLOSURE_CONFIRMED)
12. *(v1.1)* Detects chronic below-baseline throughput via learned-baseline comparison (baseline-relative, not absolute plan speed — Layer 2)
13. *(v1.2 — AMD-SQ-01)* Evaluates plan-speed promise floor BEFORE baseline comparison (Layer 1): throughput ≤ CP-SQ-PLAN-SPEED-FLOOR-RATIO × plan_speed sustained ≥ CP-SQ-PLAN-SPEED-SUSTAINED-WINDOW → QUALITY_STATE = UNUSABLE (fault_domain = plan_speed_below_promise). Layer 2 baseline comparison only runs if Layer 1 passes.

### 2.2 What This OS Does NOT Do

- Fix the internet (→ IE team)
- Communicate with customers about outages (→ Recovery OS)
- Issue compensation or credits (→ Recovery OS / Credit Ledger)
- Suppress recharge nudges (→ Continuity OS consumes SQ truth and decides)
- Classify customers as AT_RISK or CUSTOMER_PAUSED (→ Relationship-State OS)
- Route CSP field execution (→ TAS / CSP-side systems)
- Assign blame or accountability (→ per Attribution-Not-Blame doctrine)
- Own the Issue Classification Layer (→ neutral infrastructure, pre-SQ)
- Emit synthesized quality scores (0-100), severity labels (mild/moderate/severe), or composite health grades
- Emit predictive future states ("likely to degrade")
- Emit consumer-directive signals ("suppress_nudge = true")
- Verify "does the customer know?" (→ Recovery OS verifies customer-experience truth)

### 2.3 Boundary Invariants

- May only act to improve quality truth integrity — never to optimize customer, commercial, or operational outcomes
- Canonical emission is at service_instance_id level only — never customer_id, never raw netbox_id
- Telemetry is the canonical destination — customer reports modify confidence but never override
- Schema stability is non-negotiable — new fields additive only, existing fields don't change semantics
- Non-quality complaints must exit before SQ processing via Issue Classification Layer
- SQ emissions flow one-directionally to consumers — consumers never write back to SQ

**Truth-maintenance actions — allowed vs forbidden:**

| Allowed (truth integrity) | Forbidden (outcome optimization) |
|---|---|
| Diagnostic probe to verify quality state | Customer outreach about service issues |
| Telemetry verification check | Recharge suppression decision |
| Confidence recalculation after new evidence | Compensation or credit issuance |
| Evidence collection (telemetry snapshot, log capture) | CSP dispatch or field routing |
| Telemetry-pipe health check | Recovery communication to customer |
| Opening incident state in quality truth store | AT_RISK or CUSTOMER_PAUSED classification |
| Cluster-correlation analysis across netboxes | Marketing or growth suppression |

If an action changes what the system KNOWS about quality → allowed. If an action changes what the system DOES about quality → forbidden (belongs to a consumer OS).

---

## §3 — CONSTITUTION / DOCTRINE

### 3.1 Customer Constitution (C1-C4) Implementation

| Constitution Rule | How This OS Implements It |
|---|---|
| C1 — Canonical Customer Truth | SQ Driver is the single canonical source of operational service quality truth. No other OS may override or redefine canonical operational quality state. Other OSes may produce parallel truth domains (Recovery OS produces customer-experience truth, Relationship-State OS produces classification truth) that coexist with — but do not overwrite — SQ's operational truth. When technical truth and experience truth diverge, both are valid in their domains. |
| C2 — System-Owned Failure | When FAULT_DOMAIN begins with Wiom-side causes (upstream_network, local_distribution, endpoint_equipment, installation_topology, platform_system), the failure is Wiom-owned. Attribution must be honest — never shifted to customer to avoid accountability. |
| C3 — Restorative Recovery | SQ Driver emits the quality truth that triggers C3 obligations. Recovery OS consumes SQ emissions and executes proportional restoration. SQ does NOT execute C3 itself. |
| C4 — Clarity of State | SQ emissions enable customer-facing state clarity (Recovery OS / Customer Management communicate quality state to customers). SQ does NOT directly communicate with customers. |

### 3.2 SQ-Specific Doctrinal Principles (beyond C1-C4)

| Principle | Defends against | Full statement |
|---|---|---|
| **Base-State Doctrine** | Truth being rewritten by customer experience | SQ OS emits operational technical truth. Customer-experience truth (how recovery felt, whether trust survived) belongs to Recovery OS. Customer complaints modify SQ confidence but never override technical truth. |
| **Observed-Truth-Only** | Truth being projected into predictive futures | SQ emits observed operational truth, not predicted future truth. No "likely to degrade," no "degrading," no ML-projected states. Predictive interpretation belongs to Intelligence Layer / Relationship-State OS — not SQ canonical truth. |
| **Decomposed-Truth-Only** | Truth being synthesized into evaluative narratives | SQ emits decomposed, orthogonal, observational dimensions. No 0-100 score, no mild/moderate/severe labels, no composite health grades in canonical emission. Internal continuous values allowed for calibration. |
| **Attribution-Not-Blame** | Truth being weaponized as accountability | SQ attribution represents the most probable operational fault domain supported by observed evidence. It does not assign blame, accountability, compensation, or operational consequence. |

**Governance separation:** C1-C4 principles owned by Constitution Steward (Role 7). SQ-specific principles owned by Architecture, with Service Quality Owner (Role 5) authoring amendment proposals.

---

## §4 — GOVERNED ENTITY

### 4.1 Four-Tier Entity Hierarchy *(v1.1 — AMD-EH)*

The four-tier entity hierarchy governs all OS specs at v1.1+:

```
customer_id (person — permanent, CM OS owns)
  └── service_instance_id (contract — one per service relationship; SQ tracks per SI)
        └── connection_id (physical delivery channel — PRIMARY SQ monitoring target from v1.1; B5 amendment)
              └── netbox_id (specific hardware — telemetry collection unit)
```

**SQ Driver role per tier:**

| Identifier | Meaning | SQ Role |
|---|---|---|
| customer_id | Person identity, durable | NOT used by SQ — CM OS owns |
| service_instance_id | Customer-side stock — current service relationship | Canonical SQ emission unit (cross-OS lookup key) |
| **connection_id** | **Physical delivery channel** | **PRIMARY monitoring target and PRIMARY partition key on QUALITY_STATE_CHANGED (B5 amendment). All telemetry collection and baseline learning is per connection_id.** |
| netbox_id | Physical device | Telemetry collection unit; maps to connection_id |

**product_id attribute (AMD-EH-05):** Every service_instance carries `product_id`. V1 = HOME_INTERNET. SQ Driver reads product_id for Layer 1 evaluation — plan_speed is a product attribute. Layer 1 computes plan_speed × CP-SQ-PLAN-SPEED-FLOOR-RATIO using the product's plan speed.

**Mapping:** Telemetry from netbox_id → routed via active connection_id → emitted under active service_instance_id. service_instance_id remains in QUALITY_STATE_CHANGED payload as derived parent for cross-OS consumer joins (Recovery OS, RS OS, ARR OS all index on service_instance_id).

**Transition rules (v1.1 — Connection Change Continuity Doctrine):**

| Event | SQ history carryover | Rule |
|---|---|---|
| CONNECTION_CHANGED (A1) — same customer, same SI | **RETAIN baseline and last-known state. Update monitoring target to new_connection_id. Do NOT reset state.** | Continuity Doctrine (AMD-EH Entity Hierarchy v2.2) |
| Device replacement (new netbox_id, same connection_id) | No change to SQ state — same connection continues | IDENTITY_RESOLUTION_COMPLETED is not triggered by device replacement |
| Customer exits and returns (new SI) | Fresh service_instance; NO carryover | D-012 — person continuous, service fresh |
| Netbox reassigned to new customer | Fresh service_instance; NO carryover | — |

**Critical v1.1 rule:** Quality history within a service_instance is preserved across connection_id changes. Old telemetry remains tagged with old connection_id; new telemetry flows under new connection_id; both exist on the same service_instance_id timeline.

### 4.2 Start and End Edges *(v1.1 — D-011)*

**Start edge (v1.1 — amended from v1.0):**

SQ begins ACTIVE monitoring at **POST_ACTIVATION_VERIFIED** (ESR A13, emitted by CAEO enforcement layer), NOT at INSTALL_COMPLETED.

Rationale (D-011): Three truths are separate:
- RECHARGE_CONFIRMED = payment truth (CRV/Payment layer)
- INSTALL_COMPLETED = physical installation truth (B2I OS)
- POST_ACTIVATION_VERIFIED = entitlement truth (CAEO enforcement)

SQ monitoring starts when entitlement is confirmed — not before. INSTALL_COMPLETED seeds the SI registration; POST_ACTIVATION_VERIFIED starts the active monitoring clock.

**Pre-activation behaviour:**
- INSTALL_COMPLETED received → SQ registers service_instance_id + connection_id. Monitoring NOT yet started. Watchdog context available.
- POST_ACTIVATION_VERIFIED received → SQ begins active telemetry collection and quality-state assessment from verified_at timestamp.

**Trial period:** Trial entitlement starts at POST_ACTIVATION_VERIFIED. SQ tags lifecycle_phase = TRIAL during trial window, lifecycle_phase = STEADY_STATE after first paid recharge confirms.

### 4.3 Monitoring Lifecycle *(v1.1 — Phase 1C)*

SQ Driver monitoring has four formal lifecycle states. These are not quality states — they are monitoring governance states that determine whether SQ is actively collecting and emitting.

| Monitoring state | Meaning | Entry trigger | Exit trigger |
|---|---|---|---|
| **REGISTERED** | SI known, monitoring not yet started | INSTALL_COMPLETED | POST_ACTIVATION_VERIFIED |
| **ACTIVE** | Monitoring running; telemetry collection and quality-state emission active | POST_ACTIVATION_VERIFIED | CLOSURE_INITIATED (→SUSPENDED) or CLOSURE_CONFIRMED (→HALTED) |
| **SUSPENDED** | Monitoring paused; last-known state and baseline retained; reversible | CLOSURE_INITIATED | RECALL_CANCELLED (→ACTIVE) or CLOSURE_CONFIRMED (→HALTED) |
| **HALTED** | Monitoring permanently stopped; monitoring record archived; irreversible | CLOSURE_CONFIRMED | Never (terminal) |

**State rules:**

**SUSPENDED (on CLOSURE_INITIATED):**
- SQ Driver must SUSPEND monitoring within CP-SQ-11 (default: 2 min).
- Last-known quality state is retained in monitoring record.
- Learned baseline is retained — not reset.
- No new QUALITY_STATE_CHANGED emissions while SUSPENDED.
- If new telemetry arrives during SUSPENSION: buffer silently; do not emit. This prevents false quality improvements being emitted to consumers during the closure window.
- Suspension is fully reversible.

**RESUMED (on RECALL_CANCELLED, → ACTIVE):**
- SQ Driver must RESUME monitoring within CP-SQ-12 (default: 5 min).
- Restore prior baseline (Connection Change Continuity Doctrine applies — same rule as CONNECTION_CHANGED: retain, don't reset).
- If buffered telemetry accumulated during suspension: process from most recent only; do not re-emit stale states.
- Emit QUALITY_STATE_CHANGED if resumed state differs from pre-suspension state.

**HALTED (on CLOSURE_CONFIRMED):**
- SQ Driver must HALT monitoring within CP-SQ-13 (default: 2 min).
- Archive monitoring record (full quality history for this SI).
- Sequence: must be preceded by CLOSURE_INITIATED SUSPEND. If CLOSURE_CONFIRMED arrives without prior CLOSURE_INITIATED (edge case): treat as ACTIVE → HALTED directly. Log anomaly.
- HALTED is permanent and irreversible. No future monitoring on this service_instance_id.

**Lifecycle SLA enforcement:**

| Transition | SLA parameter | Default | Consequence of breach |
|---|---|---|---|
| ACTIVE → SUSPENDED on CLOSURE_INITIATED | CP-SQ-11 | 2 min | Quality emissions during closure window contaminate closure-attribution truth |
| SUSPENDED → ACTIVE on RECALL_CANCELLED | CP-SQ-12 | 5 min | Quality gap after recall; missed detection during re-entry window |
| ACTIVE/SUSPENDED → HALTED on CLOSURE_CONFIRMED | CP-SQ-13 | 2 min | Post-closure quality emissions on a terminated SI |

### 4.4 Signal Architecture

**Foundational principle: Canonical telemetry authority is earned per netbox through demonstrated reliability, not assumed globally.** In the transition period, most netboxes will not have earned telemetry authority — meaning customer reports carry more weight than the mature-state architecture implies. Per-netbox graduation, not global cutover. The use of any fallback (customer report, NOC inference) is itself a signal that the telemetry gap for that netbox must be closed.

**Tiered canonical rule:**

| Scenario | Canonical source | Confidence | Triggers investigation? |
|---|---|---|---|
| Telemetry available AND verified reliable | Telemetry | High | No |
| Telemetry available but reliability unverified | Composite weighted (telemetry + complaint) | Medium | Yes — graduate telemetry |
| Telemetry pipe broken (verified) | Customer report (fallback) | Low-Medium | Yes — fix pipe |
| Telemetry missing (uninstrumented) | Customer report (fallback) | Low | Yes — instrument |
| No telemetry + no customer report | Emit "Unknown" | N/A | Yes — visibility gap |

**Per-netbox telemetry reliability is a tracked attribute** — not a global flag. Different service instances emit at different reliability tiers simultaneously.

**Data usage special handling:** Raw usage drop is multi-causal (bad internet / product irrelevance / travelling). SQ uses data usage ONLY in conjunction with independent telemetry degradation. Usage drop alone → emit nothing (or route to Relationship-State OS as low-confidence).

---

## §5 — STATES & TRANSITIONS

### 5.1 Quality State Model (NOT a lifecycle state machine)

SQ Driver has five canonical quality states. These are concurrent overlay states — a service instance carries a quality state ALONGSIDE whatever lifecycle state (ACTIVE_ENTITLED, RESOLVING, etc.) it occupies in the Stock Flow Map. Quality states can change in any order based on telemetry. There is no sequential lifecycle.

| State | Definition | Customer vocabulary |
|---|---|---|
| **Healthy** | Telemetry within normal learned baseline; no quality flags | "All good" |
| **Degraded** | Persistent below-baseline performance (baseline-relative threshold) | "Slow" |
| **Intermittent** | Repeated short-lived availability or quality instability within observation window | "Working with interruptions" |
| **Unusable** | Sustained outage OR sustained throughput below absolute operational floor | "Internet not working" / "Signal nahin aata" |
| **Unknown** | Insufficient data / confidence to assess | Not surfaced to customer |

**Empirical validation (team analytics data):**

| State | R30 continuation rate |
|---|---|
| Healthy | 91.6% |
| Degraded | Between Healthy and Unusable — exact value pending team validation |
| Unusable | 82.8% |
| Unknown | 74.1% |

This gradient validates the five-state model: distinct states produce measurably distinct continuation outcomes. Critically, **Unknown (74.1%) performs worse than Unusable (82.8%)** — proving that epistemic invisibility is more dangerous than known-bad service. This is the strongest empirical evidence for INV-SQ-10 (Unknown Is Honest — and dangerous).

Additional team evidence: frequent disconnection >8 hours/cycle correlates with -10.8pp R30 drop. 3+ internet-down tickets per cycle = quality-risk threshold; 5+ = continuation-risk state. These inform calibration parameters in §19.

**"Restored" is NOT a state.** It is a temporal transition event. A restored connection is technically Healthy, still Degraded, or still Intermittent. Mixing technical-state truth with recovery-context truth violates Base-State doctrine. Restoration context is carried via RESTORATION_WINDOW_ACTIVE boolean and TIME_SINCE_RESTORATION field.

**"Degrading" is NOT a state.** Predictive interpretation violates Observed-Truth-Only.

### 5.2 Severity Precedence

**Severity order:** Healthy < Degraded < Intermittent < Unusable

**Intermittent > Degraded because:** Instability is more consequential than steady degradation for downstream consumers. A steady 5 Mbps is predictable; an oscillating connection destroys trust faster, makes recovery harder, makes recharge suppression ambiguous. Precedence is downstream-consequence-weighted, not magnitude-weighted.

**State precedence rule:** SQ emits the most severe sustained operational condition within the observation window. Brief recoveries do NOT override a dominant unusable condition unless recovery stability thresholds are satisfied.

### 5.3 Threshold Architecture *(v1.2: Two-Layer Evaluation Order preamble added — AMD-SQ-01)*

**Two-Layer Evaluation Order (D-013, AMD-SQ-01):**

Quality states are evaluated in two layers, in order. Layer 1 pre-gates Layer 2.

**Layer 1 — Plan-Speed Promise Floor (evaluates FIRST):**

| Check | Threshold | Result if BELOW |
|---|---|---|
| Is sustained throughput ≥ CP-SQ-PLAN-SPEED-FLOOR-RATIO × plan_speed for ≥ CP-SQ-PLAN-SPEED-SUSTAINED-WINDOW? | CP-SQ-PLAN-SPEED-FLOOR-RATIO = 0.40 (40% of plan speed — default) | QUALITY_STATE = UNUSABLE with fault_domain = `plan_speed_below_promise`. Layer 2 is NOT evaluated — promise floor breach overrides baseline comparison. |

**Layer 1 UNUSABLE vs standard UNUSABLE — distinct fault domains:**
- Standard UNUSABLE: availability outage (`fault_domain` = availability_failure, upstream_network, etc.) — service completely unavailable
- Layer 1 UNUSABLE: chronic throughput below promise floor (`fault_domain` = `plan_speed_below_promise`) — service technically available but systematically below minimum viable promise

Both emit QUALITY_STATE_CHANGED with STATE = UNUSABLE. Distinction is carried in `fault_domain`. Consumers (Recovery OS, RS OS, Continuity OS, ARR OS) receive both as UNUSABLE — fault_domain tells them the cause.

**Layer 1 vs T5 compensation threshold (intentional gap — do not conflate):**
- Layer 1 UNUSABLE fires at CP-SQ-PLAN-SPEED-FLOOR-RATIO = 40% of plan speed. This triggers the Recovery investigation path.
- ARR OS T5 compensation (AMD-ARR-15) applies its own independent threshold: CP-ARR-T5-UNUSABLE-THRESHOLD = 20% of plan speed. T5 compensation applies only below 20%.
- The 20–40% band is the Recovery zone: Wiom investigates and fixes. T5 compensation does NOT automatically trigger at 40%. Whether T5 is warranted is ARR OS's determination using its own threshold (§5.2 Internal Validation Gate + T5 Rate Card).

**Layer 2 — Baseline Comparison (evaluates SECOND, only if Layer 1 passes):**

| State type | Threshold type | Reasoning |
|---|---|---|
| Degraded | **Baseline-relative (CP-SQ-25: throughput_ratio vs learned per-netbox baseline)** | "Worse than expected for this connection." NOT compared to plan speed. Comparison is throughput_ratio = (current_throughput / learned_baseline_throughput). Plan speed is a commercial promise; learned baseline is operational truth. A connection delivering 20 Mbps on a 40 Mbps plan is consistently Healthy if its learned baseline is 20 Mbps. A connection delivering 20 Mbps on a 40 Mbps plan that previously delivered 38 Mbps is Degraded. |
| Unusable | Absolute floor (CP-SQ-26: minimum viable service in Mbps) | "Below minimum viable existence" — universal, regardless of plan or baseline |
| Chronic below-plan *(v1.1)* | Throughput_ratio vs learned baseline over rolling CP-SQ-16 window | Chronic delivery below learned baseline. Plan speed is not Layer 2's reference. CP-SQ-15 (SUPERSEDED — SQ EC v1.0 §7). CP-SQ-16 (window) and CP-SQ-17 (baseline reference period) are LOCKED. |
| **Layer 1 — Plan-speed floor *(v1.2 — AMD-SQ-01)*** | **Absolute threshold: plan_speed × CP-SQ-PLAN-SPEED-FLOOR-RATIO** | **Chronic promise breach is systematically harmful and invisible to baseline comparison. P11 requires it be evaluated first. Pre-gates Layer 2.** |

**Rationale (P11 — Promise Before Optimization):**
A customer on 100 Mbps plan consistently receiving 30 Mbps has a 30 Mbps learned baseline — Layer 2 calls this Healthy. But 30 Mbps is 30% of plan speed (below 40% floor) — Layer 1 calls this UNUSABLE. Layer 1 wins. The system does not normalize chronic under-delivery against a corroded baseline.

**Wiom-side attribution:** Layer 1 breaches are attributed `fault_domain = plan_speed_below_promise` with attribution = Wiom-side. Wiom is responsible for delivering plan speed; below the floor is Wiom's failure. This triggers Recovery OS case opening per standard Wiom-side quality failure path (QUALITY_STATE = UNUSABLE with Wiom-side attribution).

**CP-SQ-15 (SUPERSEDED):** Layer 1 provides the plan-floor UNUSABLE detection that CP-SQ-15 was meant to address. Full plan-speed baseline comparison (detecting 35 Mbps vs 40 Mbps plan, which is above 40% floor but still below plan) remains deferred — pending OI-CAEO-04. Layer 1 catches the severe end (below 40% floor); the modest shortfall band (40%–99% of plan speed) is still baseline-relative detection only (Layer 2).

**Baseline-vs-plan-speed doctrine (G-FS-16 — Layer 2 scope):**
SQ Driver Layer 2 baseline detection remains **baseline-relative**. Layer 2 does NOT compare against plan speed. The Layer 1/Layer 2 distinction preserves this: Layer 1 handles the absolute minimum floor; Layer 2 handles above-floor baseline deviation. INV-SQ-21 applies to Layer 2 only.

### 5.4 State Transition Rules

| From | To | Trigger | Confidence required |
|---|---|---|---|
| Any | Healthy | Sustained telemetry within baseline for CP-SQ-27 intervals after non-Healthy | Medium+ |
| Healthy | Degraded | Sustained below-baseline for CP-SQ-28 intervals | Medium+ |
| Healthy | Intermittent | CP-SQ-29 or more state-flips within CP-SQ-30 observation window | Medium+ |
| Healthy | Unusable | Sustained below absolute floor for CP-SQ-31 intervals OR no telemetry + dead-router confirmed | Medium+ (High if dead-router) |
| Degraded | Intermittent | Stability lost — repeated flips added to persistent degradation | Medium+ |
| Degraded | Unusable | Further decline below absolute floor | Medium+ |
| Intermittent | Unusable | Dominant condition becomes sustained outage | Medium+ |
| Any | Unknown | Confidence drops below minimum emission threshold (CP-SQ-32) | N/A |
| Unknown | Any | Evidence accumulates above emission threshold | Per target state |

**No transition on single data points.** Every transition requires sustained evidence over observation window. This prevents flapping states and brief-spike-override.

---

## §6 — FACTS, SIGNALS & DECISION INPUTS

### 6.1 Canonical Emission Schema *(v1.1: B5 connection_id primary; v1.2: Layer 1 fields noted)*

```
connection_id                    // PRIMARY KEY — v1.1 (B5 amendment). All monitoring indexed here.
service_instance_id              // DERIVED PARENT — retained for cross-OS consumer joins
active_netbox_id                 // operational context (tagged)
product_id                       // governed attribute from SI (HOME_INTERNET in V1); v1.2: Layer 1 uses plan_speed from product context

STATE                            // Healthy / Degraded / Intermittent / Unusable / Unknown
FAULT_DOMAIN                     // Layer 1: 9 values in v1.2 (adds plan_speed_below_promise)
ATTRIBUTION_DETAIL               // Layer 2: optional enrichment (governed enum)
ATTRIBUTION_CONFIDENCE           // low / medium / high
SCOPE                            // localized / household-wide / area-wide
DURATION                         // observed time-in-state
CURRENT_STATE_CONFIDENCE         // low / medium / high
SEVERITY                         // low / medium / high / critical
LAST_QUALITY_EVENT               // type of most recent non-Healthy event
TIME_SINCE_RESTORATION           // clock-time since last state-flip to Healthy
RESTORATION_WINDOW_ACTIVE        // boolean (closes only when T time AND N healthy intervals both met)
OPERATIONAL_METRICS {
  throughput_ratio:               float    // vs LEARNED BASELINE — Layer 2 reference (not plan speed)
  absolute_throughput_mbps:       float    // v1.2: Layer 1 uses this for floor check (vs plan_speed × floor_ratio)
  availability_percent:           float    // in observation window
  packet_loss_percent:            float
  latency_ms:                     float
  dns_failure_rate:               float
  reconnection_count:             int
}
lifecycle_phase                   // trial / steady_state
monitoring_lifecycle_state        // REGISTERED / ACTIVE / SUSPENDED / HALTED (v1.1 — included in payload)
```

**B5 migration note for consumers:** All consumers must index on `connection_id` for quality state lookups from v1.1. `service_instance_id` remains in payload for cross-OS joins. Consumers that were previously indexing only on `service_instance_id` must update their lookup strategy.

### 6.2 Two-Layer Attribution Model *(v1.2: `plan_speed_below_promise` added as 9th FAULT_DOMAIN value)*

**Layer 1 — FAULT_DOMAIN (canonical, always emitted):**

| Layer | Value | Meaning |
|---|---|---|
| Layer 2 — existing (7) | upstream_network | ISP / backhaul / area-wide network |
| Layer 2 — existing | local_distribution | Tower, fiber path, local infrastructure |
| Layer 2 — existing | endpoint_equipment | Router / netbox fault |
| Layer 2 — existing | installation_topology | Poor cable routing, weak signal placement (technical evidence) |
| Layer 2 — existing | customer_environment | Router placement, household conditions, device-level issues |
| Layer 2 — existing | customer_behavior | Unplugged, switched off, user action |
| Layer 2 — existing | platform_system | Provisioning / auth / billing system / firmware / config |
| Layer 2 — existing | unknown | Cannot be determined from observed evidence |
| **Layer 1 — new (v1.2)** | **`plan_speed_below_promise`** | **Sustained throughput ≤ CP-SQ-PLAN-SPEED-FLOOR-RATIO × plan_speed for ≥ CP-SQ-PLAN-SPEED-SUSTAINED-WINDOW. Wiom-side attribution. Layer 1 UNUSABLE. Recovery path triggered.** |

**Layer 2 — ATTRIBUTION_DETAIL (optional enrichment, governed enum):**

Examples: isp_backhaul, fiber_cut, node_congestion, router_fault, weak_signal_placement, overloaded_device_count, unplugged_router, provisioning_mismatch, captive_portal_bug, firmware_issue, **service_not_resumed_after_payment (RDNI)**. New values added through governed process only.

**RDNI (Recharge Done, No Internet):** Customer pays → service does not resume. This is a platform_system fault (provisioning/auth/billing failure). It is the highest trust-damage preventable failure because it combines demonstrated payment intent with zero service delivery — a C2 violation by construction. Team data identifies this as a major failure category, fully preventable after H8 integration. See FM-SQ-10.

**RDNI ownership split:** SQ Driver owns detection and quality-state emission (STATE=Unusable, FAULT_DOMAIN=platform_system, ATTRIBUTION_DETAIL=service_not_resumed_after_payment). Continuity OS / Platform team owns prevention (H8 integration fix). Recovery OS owns customer-facing recovery when RDNI occurs. SQ does not own prevention or resolution — only truth.

### 6.3 Issue Classification Layer (pre-SQ routing)

Non-quality complaints must exit BEFORE SQ processing:

```
Customer issue signal → Issue Classification Layer (neutral, NOT inside SQ)
    ├── quality_related      → SQ Driver
    ├── entitlement_related  → Continuity OS
    ├── billing_related      → Billing
    ├── education_related    → Customer Management
    ├── recovery_related     → Recovery OS
    └── unknown              → triage
```

**SQ Driver must NOT own the Issue Classification Layer.** Otherwise SQ becomes default entry point for all complaints and doctrine collapses.

### 6.4 Decision Inputs (SQ-specific — not primitives)

SQ Driver does not use Constraint/Intent/Belief primitives. Its decision inputs are:

| Input | Source | Purpose |
|---|---|---|
| Telemetry streams | IE team / router | Raw quality data |
| Customer complaints | Call center / chat (post-classification) | Confidence modifier + investigation trigger |
| Learned per-netbox baseline | Computed from telemetry history | Deviation detection threshold |
| Telemetry-pipe health | Self-monitored | Distinguish "router dead" from "pipe broken" |
| Cluster-correlation signals | Cross-netbox analysis | Area-wide vs single-netbox diagnosis |
| Scheduled-maintenance flags | IE team | Prevent planned maintenance from polluting SQ stats |

---

## §7 — PERSONALIZATION / CALIBRATION CONTRACT

### 7.1 What Can Be Calibrated Per Netbox

| Parameter | Default | Calibrated range | Input |
|---|---|---|---|
| Baseline threshold (what's "normal" for this netbox) | Network-wide average | Per-netbox learned baseline | Telemetry history |
| Observation window duration | CP-SQ-30 | Per-netbox if warranted | Telemetry stability |
| Telemetry reliability tier | Unverified | Graduated per-netbox as reliability evidence accumulates | Historical telemetry-vs-complaint correlation |

### 7.2 What Must NOT Be Calibrated Per Customer

- Quality state definitions (Healthy/Degraded/Intermittent/Unusable/Unknown) — same for all
- Attribution fault domains — same taxonomy everywhere
- Confidence scoring rules — same methodology
- Absolute operational floor — universal minimum
- Constitutional principles — same for all
- Emission schema — same for all consumers

---

## §8 — INTERFACE CONTRACT

### 8.1 Reads-From *(v1.1: seven new consumed events; v1.2: no additional consumed events; SQ EC v1.0 + Architecture v2.2: five additional consumed events — 4B gap closure; Step 6B: one additional consumed event — CROSS_OS_FLAG_EMITTED)*

| Source | Signal / Event | Purpose |
|---|---|---|
| IE team / router telemetry | Uptime, ping, latency, packet loss, reconnection, router health, connected devices, data usage | Raw quality signals |
| Call center / chat | Customer complaints (post-Issue-Classification) | Confidence modifier + investigation trigger |
| IE team / NOC | Area-wide outage data, scheduled-maintenance flags | Scope classification + maintenance exclusion |
| B2I OS | INSTALL_COMPLETED | SI registration — seeds connection_id mapping. Does NOT start monitoring. |
| CAEO enforcement layer | POST_ACTIVATION_VERIFIED (A13) | *(v1.1 — D-011)* MANDATORY. Start ACTIVE monitoring from verified_at. Must NOT start before this event. |
| CL OS / CM OS | CONNECTION_CHANGED (A1) | *(v1.1 — Continuity Doctrine)* MANDATORY. Update monitoring target to new_connection_id. Retain prior baseline — do NOT reset. Emit QUALITY_STATE_CHANGED with updated connection_id if state differs. SLA: within 5 min. |
| Closure OS | CLOSURE_INITIATED | *(v1.1 — Phase 1C)* MANDATORY. SUSPEND monitoring within CP-SQ-11 (2 min). Retain last-known state and baseline. Reversible. |
| Closure OS | RECALL_CANCELLED | *(v1.1 — Phase 1C)* MANDATORY. RESUME monitoring within CP-SQ-12 (5 min). Restore prior baseline. Do not reset. |
| Closure OS | CLOSURE_CONFIRMED (CLOSURE_FINAL) | *(v1.1 — Phase 1C)* MANDATORY. HALT monitoring permanently within CP-SQ-13 (2 min). Archive monitoring record. Terminal. |
| CM OS | IDENTITY_RESOLUTION_COMPLETED (A10) | *(v1.1 — I-CM-IDN-01, AMD-CM-16)* MANDATORY. SLA: 5 min. Update monitoring target to new identifier. Exception: DEVICE_REPLACED scenario does NOT trigger identity propagation — connection_id update is Continuity Doctrine path only. |
| CRV / Payment layer | RECHARGE_CONFIRMED (B3) | *(v1.1 — B3 amendment)* MANDATORY. Read prior_continuity_state to determine whether to suppress monitoring gap detection on recharge. If prior_continuity_state = RESERVATION_WINDOW: suppress gap; customer was in valid pre-recharge window, not a service failure. |
| Continuity OS | CONTINUITY_STATE_CHANGED | *(SQ EC v1.0 §3 row 6)* MANDATORY. If new_state = RESERVATION_WINDOW: HALT Quality Truth — no entitlement = no quality truth; SQ enters Quality Truth Suspended mode. If new_state = FUNDED from RESERVATION_WINDOW: transition to SUPPRESSED pending POST_ACTIVATION_VERIFIED. |
| B2I OS | TRANSFER_COMPLETED (A17) | *(SQ EC v1.0 §4)* MANDATORY. HALT monitoring on old connection — same terminal semantics as CLOSURE_CONFIRMED HALT. Old SI monitoring terminates permanently. New SI follows its own independent activation path — no SQ state carry-over. |
| B2I OS | TRANSFER_CANCELLED (A18) | *(SQ EC v1.0 §4)* MANDATORY. Clear transfer metadata. Monitoring on original connection was never interrupted. No mode change, no reset. |
| CL OS / Identity management layer | ISP_CREDENTIAL_CHANGED (I2) | *(SQ EC v1.0 §4)* MANDATORY. Reset ISP-layer measurement baseline only (latency counters, packet loss counters tied to old credential session). Customer-facing quality_state CARRIES. No mode change. Do NOT enter SUPPRESSED window. |
| B2I OS | WORK_ORDER_CANCELLED (W1) | *(Architecture v2.2 §1E.11)* MANDATORY. HALT any pre-activation monitoring immediately. Archive or discard pre-activation baseline — no quality state was established for this SI. |
| ARR OS | CROSS_OS_FLAG_EMITTED | *(ARR OS §8.2, ESR Event 36 — AMD-ARR-13)* MANDATORY when flag_type = T3_SQ_INVESTIGATION. Initiate T3 quality investigation on the flagged service_instance_id. Emit QUALITY_INVESTIGATION_TRIGGERED (with investigation_id), execute investigation, then emit QUALITY_INVESTIGATION_COMPLETED with governed disposition. SQ Driver MUST ignore CROSS_OS_FLAG_EMITTED when flag_type ≠ T3_SQ_INVESTIGATION — those route to Recovery OS (T4_RECOVERY_REOPEN) or RS OS (CONTRADICTION_CHECK_REQUESTED). |

### 8.2 Writes-To (Semantic Event Contracts)

**QUALITY_STATE_CHANGED** *(v1.1: connection_id primary; v1.2: FAULT_DOMAIN 9-value enum — adds plan_speed_below_promise)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | connection (B5) |
| Partition key | connection_id (PRIMARY — v1.1 B5 amendment). service_instance_id retained as derived parent for cross-OS consumer lookup. |
| Authoritative emitter | SQ Driver |
| Semantic guarantee | The canonical operational quality state for this connection has changed based on sustained observed evidence. This is technical truth, not customer-experience truth. Consumers can trust this as the system's best-evidenced quality assessment at the stated confidence level. Consumer OSes decide their own consequences. Two-layer evaluation applied (Layer 1 first; Layer 2 if Layer 1 passed). STATE = UNUSABLE with fault_domain = plan_speed_below_promise indicates Layer 1 failure. |
| Idempotency key | connection_id + state + fault_domain + timestamp |
| Schema version | 1.2 (B5 — connection_id primary; service_instance_id derived; FAULT_DOMAIN 9-value enum; evaluation_layer optional field added) |
| Replay behavior | Safe — idempotent per key |
| Correction event | QUALITY_STATE_CORRECTED (if post-emission evidence overturns) |
| Required payload | connection_id (PRIMARY KEY), service_instance_id (derived parent), STATE, **FAULT_DOMAIN (9 values — adds plan_speed_below_promise)**, ATTRIBUTION_CONFIDENCE, SCOPE, CURRENT_STATE_CONFIDENCE, DURATION, SEVERITY (low/medium/high/critical), changed_at |
| Optional payload | ATTRIBUTION_DETAIL, OPERATIONAL_METRICS{throughput_ratio (vs learned baseline), absolute_throughput_mbps, availability_percent, packet_loss_percent, latency_ms, dns_failure_rate, reconnection_count}, LAST_QUALITY_EVENT, TIME_SINCE_RESTORATION, RESTORATION_WINDOW_ACTIVE, lifecycle_phase, active_netbox_id, monitoring_lifecycle_state, **evaluation_layer (1 / 2 — which layer determined the state; v1.2 optional field for diagnostic purposes)** |
| Consumer list | Continuity OS (posture decisions), Recovery OS (case trigger), Relationship-State OS (classification input), ARR OS (quality evidence for composite scoring per AMD-RS-10; Layer 1 UNUSABLE with plan_speed_below_promise = Wiom-side quality failure), IE team, Analytics, CSP-side systems |

**Layer 1 consumer note:** Consumers receiving QUALITY_STATE_CHANGED with STATE = UNUSABLE and fault_domain = plan_speed_below_promise should treat this as a Wiom-side quality failure requiring Recovery investigation. The T5 compensation question (AMD-ARR-15) is separate — ARR OS applies its own CP-ARR-T5-UNUSABLE-THRESHOLD for T5 eligibility.

---

**QUALITY_INVESTIGATION_TRIGGERED** *(v1.2: investigation_id added for tracking; triggers QUALITY_INVESTIGATION_COMPLETED)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | SQ Driver |
| Semantic guarantee | SQ Driver has detected a truth integrity gap (telemetry-complaint mismatch, dead-router ambiguity, pipe-health failure) and has initiated a truth-maintenance action (diagnostic probe, verification check, evidence collection). This is NOT a customer-facing event. |
| Idempotency key | service_instance_id + investigation_type + triggered_at |
| Schema version | 1.1 (v1.2 — investigation_id added) |
| Replay behavior | Safe — idempotent per key |
| Required payload | service_instance_id, **investigation_id** (unique identifier for this investigation — links to QUALITY_INVESTIGATION_COMPLETED), investigation_type, trigger_reason, triggered_at |
| Consumer list | IE team (may need to assist investigation), SQ audit log, ARR OS (INFORMATIONAL — awaits QUALITY_INVESTIGATION_COMPLETED for F1 Path A) |

---

**QUALITY_INVESTIGATION_COMPLETED** *(v1.2 — new emitted event; needed for ARR OS F1 Path A per AMD-ARR-13)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | SQ Driver |
| Semantic guarantee | A T3 investigation triggered via ARR OS (or independently) has been completed with a governed disposition. The disposition reflects the best-evidenced conclusion of the investigation with stated confidence. `cannot_resolve` = investigation ruled out all fixable causes with governed confidence — root cause is technically outside Wiom's operational authority to fix. |
| Idempotency key | investigation_id + completed_at |
| Schema version | 1.0 |
| Required payload | service_instance_id, connection_id, **investigation_id** (matches QUALITY_INVESTIGATION_TRIGGERED), **disposition (cannot_resolve / can_resolve / inconclusive)**, disposition_confidence (low / medium / high), fault_domain_at_completion, investigation_evidence_summary, triggered_at, completed_at |
| Optional payload | cannot_resolve_basis (structured reasons why all fixable causes were ruled out — required for audit trail when disposition = cannot_resolve); recovery_case_id (present if T3 was triggered by a T4 RECOVERY_CASE_REOPEN chain) |
| Consumer list | ARR OS (MANDATORY — F1 Path A evidence per AMD-ARR-13: cannot_resolve disposition satisfies F1 evidence standard); Recovery OS (EXPECTED — investigation informs open case resolution); IE team (MANDATORY — investigation outcome record); Analytics (INFORMATIONAL) |

**disposition semantics:**
- `cannot_resolve`: SQ investigation exhausted all fixable-cause hypotheses. Root cause is technically outside Wiom's operational control (e.g., ISP upstream beyond Wiom's network boundary, customer property infrastructure, geographic constraint). Qualifies as F1 Path A evidence in ARR OS (AMD-ARR-13).
- `can_resolve`: Investigation identified a fixable cause. Recovery path continues — Recovery OS takes corrective action.
- `inconclusive`: Investigation did not reach a confident conclusion within investigation duration. Does NOT qualify as F1 Path A evidence.

---

**CLUSTER_DEGRADATION_DETECTED** *(unchanged from v1.0)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | zone (geographic) |
| Partition key | zone_id |
| Authoritative emitter | SQ Driver |
| Semantic guarantee | Cross-netbox correlation within a geographic zone indicates area-wide quality degradation. Individual netbox emissions will carry SCOPE=area-wide. This event provides the cluster-level view. |
| Idempotency key | zone_id + detection_timestamp |
| Schema version | 1.0 |
| Required payload | zone_id, affected_service_instance_count, dominant_fault_domain, confidence, detected_at |
| Consumer list | IE team (area-wide repair), Recovery OS (proactive recovery trigger), Analytics |

### 8.3 Write-Back Prohibition

SQ Driver never writes to:
- Recovery OS (SQ emits truth → Recovery decides action. Never reversed.)
- Continuity OS (SQ emits truth → Continuity decides posture. Never reversed.)
- Customer Management / Relationship-State OS (SQ provides input → RS OS classifies. SQ does not classify.)
- Compensation OS / Credit Ledger (SQ may trigger events that lead to compensation, but never directly issues compensation)
- Any customer-facing surface (SQ does not communicate with customers)

---

## §9 — REQUIRED OUTPUTS & DEPENDENCIES

### 9.1 Required Outputs (SQ builds these)

| # | Output | What it produces | Build dependency |
|---|---|---|---|
| 1 | **Consolidated service_instance_id quality timeline** | Unified, queryable quality history per service instance (telemetry + complaints + system events, stitched from netbox_id via connection_id) | Telemetry productization (B3) — gates everything |
| 2 | **Decomposed canonical emission** | STATE + FAULT_DOMAIN + SCOPE + CONFIDENCE + temporal context + OPERATIONAL_METRICS per service_instance_id | Emission schema implementation |
| 3 | **Per-netbox learned baseline** | Deviation detection — "worse than this netbox's normal" | Telemetry history computation |
| 4 | **Telemetry-pipe health verification** | Distinguish "router dead" from "telemetry pipe broken" — critical attribution hazard | Build item |
| 5 | **Cluster-degradation detection** | Cross-netbox correlation in same zone | Cross-netbox analysis |
| 6 | **IE team structured intake** | Signal contract: signal_type, severity, locality, suspected_cause, SLA by severity, feedback loop | IE team coordination |
| 7 | *(v1.2)* **QUALITY_INVESTIGATION_COMPLETED** | Investigation disposition for T3 cases (enables ARR OS F1 Path A evidence) | Investigation infrastructure |
| 8 | *(v1.2)* **Layer 1 QUALITY_STATE_CHANGED** with fault_domain = plan_speed_below_promise | UNUSABLE emission on sustained below-floor throughput | Layer 1 evaluation engine (AMD-SQ-01) |

### 9.2 Required Dependencies (SQ consumes these — does NOT build or own)

| # | Dependency | What it provides | Owned by | Why SQ does NOT own this |
|---|---|---|---|---|
| 1 | **Issue Classification Layer** | Non-quality complaints exit before SQ processing. SQ receives only quality-classified signals. | Neutral infrastructure (Engineering + Architecture) | If SQ owns classification, it becomes default entry point for all complaints and doctrine collapses (INV-SQ-08, TRD-SQ-06). SQ consumes classified signals; SQ does not perform classification. |
| 2 | **IE team telemetry pipeline** | Per-netbox telemetry streams (uptime, ping, latency, packet loss) | IE team | SQ consumes telemetry; IE team produces it. |

---

## §10 — CONFLICT RESOLUTION

### 10.1 Telemetry vs Customer Complaint

When telemetry shows Healthy but customer reports broken:

| Possible reality | SQ response |
|---|---|
| Customer experiencing real degradation telemetry isn't catching | Increase confidence weighting on complaint. Probe to investigate. |
| Customer misperceiving (phone issue, not internet) | Still resolved by Recovery OS, but NOT counted against Wiom quality. |
| Telemetry pipe is broken | Trigger pipe-health check. |

**In none of these cases does SQ override telemetry state with customer report.** It lowers confidence and triggers investigation.

### 10.2 NPS and Customer Experience Data

NPS is customer-experience data. Under Base-State doctrine, it cannot be an SQ signal. Two valid uses: audit signal (does NPS correlate with what SQ emitted?) and Recovery OS input. NPS is data SQ can be measured against, not data SQ consumes into its state.

---

## §11 — METRICS & FALSIFICATION

### 11.1 Metric Separation

| Category | Metric | Role |
|---|---|---|
| Business outcome (reported) | Continuation rate by SQ state — cohort by emitted quality state, compare continuation per cohort. Already validated: Healthy 91.6% → Unusable 82.8% → Unknown 74.1%. | Validates SQ is producing value |
| **OS integrity (governing)** | **% of lapsed service instances where SQ attribution aligns with post-lapse validated causal evidence** | Governs SQ health |

**Measurement:** Monthly sample of ~50 lapsed customers, manual outreach. Compare system attribution against validated cause. No instrumentation needed — one ops person and phone outreach. Start now.

### 11.2 Secondary Metrics (with anti-Goodhart pairings)

| Metric | Anti-Goodhart pair |
|---|---|
| Attribution coverage rate (% of lapses where SQ had enough evidence) | Confidence calibration must remain stable as coverage rises |
| Unknown dominance (share of emissions with FAULT_DOMAIN = unknown) | Attribution accuracy must not fall as Unknown declines |
| State emission stability (flip-rate per service_instance per day) | High flips = noisy thresholds |
| Confidence distribution (share at low/medium/high) | Gradual improvement; sudden jump = suspicious |

### 11.3 Unknown Governance

Unknown is architecturally honest (INV-SQ-10) but operationally dangerous (worst R30 at 74.1%). It must be governed, not just accepted.

| Governance element | Rule |
|---|---|
| **Unknown reduction trajectory** | Unknown dominance should decline as telemetry instrumentation matures. Expected maturity trajectory: high at launch (30%+) → declining over months as per-netbox telemetry graduates. This is an expected instrumentation maturity curve, NOT a performance KRA. If trajectory stalls, diagnose the instrumentation bottleneck — do not force attribution to meet a target. |
| **Instrumentation backlog ownership** | Every service_instance_id in Unknown state feeds an instrumentation backlog owned by IE team. Each Unknown netbox gets a reason: uninstrumented / pipe broken / telemetry gap / insufficient data. |
| **Escalation threshold** | If Unknown exceeds CP-SQ-35 (default: 40%) of active service instances in any zone for > CP-SQ-36 (default: 7 days) → escalate to SQ Owner + IE team lead. |
| **Reporting** | Unknown count and trend reported weekly alongside quality state distribution. Unknown is never hidden from dashboards. |
| **Anti-gaming rule** | Unknown must decline through genuine instrumentation improvement, not through forced attribution. If Unknown declines but attribution accuracy (primary metric) also declines → instrumentation is fake, not real. Anti-Goodhart pairing enforced. |

### 11.4 Architecture Falsification

| Failure mode | Signature |
|---|---|
| Quality poor but undetected | Silent-lapse rate stays high; Unknown dominance stays high |
| Detected but no action | SQ emits non-Healthy at high confidence but Continuity posture stays Normal |
| Metrics look good but customers leaving | Trust-caused or context-shift-caused lapse the system isn't surfacing |
| Recharge pressure corrupts SQ truth | Posture-decision log shows postures inconsistent with SQ emissions |
| Synthesized scores appear in emission | Doctrine violation |
| Threshold creep | Operational floor reductions under business pressure — most likely corruption vector |
| Schema drift | Emission fields differ across versions/consumers — existential failure |

---

## §12 — INVARIANTS

| Code | Name | Rule |
|---|---|---|
| INV-SQ-01 | Decomposed Emission Only | Canonical emission never contains synthesized scores (0-100), severity labels (mild/moderate/severe), composite grades, or consumer-directive signals (suppress_nudge). Internal values allowed for calibration. |
| INV-SQ-02 | Observed Truth Only | Canonical emission never contains predicted future states. Every emitted state must be operationally observable. |
| INV-SQ-03 | Telemetry Is Destination | When verified telemetry exists, it is canonical. Customer reports modify confidence but never override. Per-netbox graduation, not global cutover. |
| INV-SQ-04 | Attribution Not Blame | FAULT_DOMAIN represents most probable operational cause supported by observed evidence. It never assigns blame, accountability, compensation, or consequence. |
| INV-SQ-05 | One-Directional Flow | SQ emits truth to consumers. Consumers never write back to SQ. Recovery OS truth never contaminates SQ truth. |
| INV-SQ-06 | Schema Stability | New fields can be added to emission schema. Existing fields never change semantics. Breaking changes require version increment + consumer migration. |
| INV-SQ-07 | Emission at service_instance_id | Canonical emission is always keyed on service_instance_id, mapped from netbox_id via active connection_id. Never raw netbox_id, never customer_id. *(⚠️ Q2: v1.1 B5 promoted connection_id to primary partition key in §6.1 and §8.2 but left this invariant verbatim — source inconsistency. Retaining v1.0/v1.1 text pending Satyam ruling on whether INV-SQ-07 should reference connection_id as primary.)* |
| INV-SQ-08 | Issue Classification Before SQ | Non-quality complaints must be routed out before SQ processing. SQ does not own the Issue Classification Layer. |
| INV-SQ-09 | Sustained Evidence Required | No state transition on single data points. Every transition requires sustained evidence over observation window (CP-SQ-28 through CP-SQ-31). |
| INV-SQ-10 | Unknown Is Honest | "Unknown" is epistemic honesty, not architectural weakness. Forcing best-guess attribution to reduce Unknown violates Observed-Truth-Only. |
| INV-SQ-11 | Restoration Window Is Technical | RESTORATION_WINDOW_ACTIVE closes only by technical observation (T time AND N healthy intervals). Never by customer recharge, usage, acknowledgment, or complaint closure. |
| INV-SQ-12 | Data Usage Is Composite Only | Raw data usage drop alone never triggers quality state change. Only usage drop + independent telemetry degradation = quality signal. |
| INV-SQ-13 | Truth-Maintenance Actions Only | SQ may act only to improve quality truth integrity (diagnostics, probes, verification). May NOT act to optimize customer, commercial, or operational outcomes. |
| INV-SQ-14 | Confidence Carries Source | Every emission carries (state, confidence, source). SQ does not pick consumer thresholds; each consumer decides its own threshold for action. |
| INV-SQ-15 | No NPS Contamination | NPS and customer-experience data are audit/validation signals. They never enter canonical SQ state. |
| INV-SQ-16 | Ticket Closure ≠ Quality Restoration | Ticket closure by CSP, support, or any operational actor is NOT evidence of quality restoration. Only sustained healthy telemetry (meeting restoration-window thresholds per CP-SQ-33 and CP-SQ-34) constitutes evidence of restoration. This prevents CSP-controlled SLA clocks from corrupting SQ truth. |
| INV-SQ-17 | 24/7 Truth Infrastructure | SQ detection must operate continuously — night-hour telemetry processing cannot be excluded. 33% of incidents occur during night hours (team data). Office-hours-only truth infrastructure structurally misses a third of all quality events. |
| INV-SQ-18 | Monitoring Starts at POST_ACTIVATION_VERIFIED | SQ Driver must NOT begin active quality state emission before POST_ACTIVATION_VERIFIED is received. INSTALL_COMPLETED seeds registration only. Violation = quality data for an unactivated service instance. (D-011, v1.1) |
| INV-SQ-19 | Lifecycle SLA Compliance | SUSPEND on CLOSURE_INITIATED (≤ CP-SQ-11), RESUME on RECALL_CANCELLED (≤ CP-SQ-12), HALT on CLOSURE_CONFIRMED (≤ CP-SQ-13) are mandatory SLA-governed transitions. Breach = contaminated quality data during closure/recall window. (Phase 1C, v1.1) |
| INV-SQ-20 | Baseline Retention on Connection Change | On CONNECTION_CHANGED (A1), SQ Driver must retain prior learned baseline and last-known quality state. Reset is prohibited. Same service relationship, different physical path = continuous quality history. (Continuity Doctrine AMD-EH, v1.1) |
| INV-SQ-21 | Baseline-Relative Detection for Layer 2 | Layer 2 quality state detection (Degraded, Intermittent, and non-floor Unusable) uses throughput_ratio vs learned per-connection baseline. Layer 2 does NOT compare against plan speed. Plan speed is a commercial promise; learned baseline is operational truth. EXCEPTION (Layer 1 — AMD-SQ-01): before Layer 2 runs, Layer 1 evaluates throughput vs plan_speed × CP-SQ-PLAN-SPEED-FLOOR-RATIO. If Layer 1 UNUSABLE fires, Layer 2 is skipped. Layer 1 does not violate this invariant — it is a pre-gate. Layer 2 baseline comparison remains plan-speed-independent. (G-FS-16, D-013, v1.2) |
| INV-SQ-22 | HALT Is Terminal | HALTED monitoring state is permanent. SQ Driver never resumes monitoring on a service_instance_id that has reached HALTED. New service requires new service_instance_id. (Phase 1C terminal semantics, v1.1) |
| INV-SQ-23 | Identity Resolution 5-Min SLA | On IDENTITY_RESOLUTION_COMPLETED (A10), SQ Driver must update monitoring target within 5 min. SLA breach = monitoring gap on identity-changed service instance. (AMD-CM-16, v1.1) |
| INV-SQ-24 | Layer 1 Must Precede Layer 2 | For every quality state evaluation cycle, Layer 1 (plan-speed floor check) MUST be evaluated first. If Layer 1 fires UNUSABLE (fault_domain = plan_speed_below_promise), Layer 2 MUST NOT run for this evaluation cycle. Layer 2 running while Layer 1 condition is true = evaluation order violation. (AMD-SQ-01, D-013, v1.2) |
| INV-SQ-25 | Layer 1 UNUSABLE Is Wiom-Side | QUALITY_STATE_CHANGED with fault_domain = plan_speed_below_promise MUST have attribution = Wiom-side. A customer systematically receiving below-floor throughput on a plan Wiom sold = Wiom's delivery failure. Customer-environment attribution on a plan_speed_below_promise fault_domain = invariant violation. (AMD-SQ-01, P11, v1.2) |

**Empirical evidence supporting SQ ≠ Recovery distinction:** Team data shows same-CSP, same-area customer pairs where one is a promoter and one is a detractor — the differentiator is recovery execution quality, not technical service quality. This validates that technical truth (SQ) and customer-experience truth (Recovery) are genuinely independent domains.

---

## §13 — TRADE-OFFS

| Code | Trade-Off | Chosen | Why Acceptable |
|---|---|---|---|
| TRD-SQ-01 | Decomposed emission vs single score | Decomposed only | More complex for consumers but prevents score politics, Goodhart drift, and dimension collapse. |
| TRD-SQ-02 | Telemetry-first vs customer-first | Telemetry as canonical destination | May temporarily ignore real issues telemetry misses. But customer-first would create survivorship bias, emotional contamination, and action-biased truth. Per-netbox graduation closes the gap. |
| TRD-SQ-03 | Five states vs binary (Healthy/Unhealthy) | Five states | Binary loses predictive and operational power. State-to-R30 gradient (Healthy 91.6% → Unusable 82.8%) proves distinct states have distinct consequences. |
| TRD-SQ-04 | Unknown as honest emission vs forced attribution | Unknown allowed | Forced attribution violates Observed-Truth-Only. 90%+ early emissions may be Unknown — this is expected maturity path, not failure. |
| TRD-SQ-05 | Per-netbox baseline learning vs static thresholds | Per-netbox learned | More compute but captures real operational deviation. Static thresholds miss "this netbox was fine at 50 Mbps, now it's at 5 Mbps." |
| TRD-SQ-06 | SQ owning Issue Classification vs neutral layer | Neutral layer | If SQ owns classification, it becomes default entry point for all complaints and doctrine collapses. |

---

## §14 — STRUCTURAL ASSUMPTIONS

| Code | Assumption | Detail |
|---|---|---|
| ASM-SQ-01 | Per-Netbox Telemetry Exists | IE team provides per-netbox_id telemetry (uptime, ping, latency, packet loss). **Partially confirmed:** team data validates 5-minute ping/uptime as cleanest continuous signal available today. Reconnection frequency and router health queryability still needs IE verification. |
| ASM-SQ-02 | One Netbox Per Service Instance | At any given time, one active netbox maps to one service instance. No multi-netbox service instances in v1. |
| ASM-SQ-03 | Geographic Zones Available | 1 sq km zones are pre-computed and available for cluster-degradation detection. |
| ASM-SQ-04 | Complaint Stream Available | Call center complaint data is available per netbox_id with timestamp and complaint type. |
| ASM-SQ-05 | IE Team Can Absorb Structured Intake | IE team has (or builds) capacity to receive structured SQ signals with severity and SLA. Needs verification. |
| ASM-SQ-06 | Issue Classification Layer Buildable | A neutral pre-SQ classification layer can be built. If not buildable, SQ does internal bounded triage as transition measure. |

---

## §15 — FAILURE MODES & ROLLBACK

| Code | Failure | Response |
|---|---|---|
| FM-SQ-01 | Telemetry pipe broken (no data from netbox) | Cannot distinguish "router dead" from "pipe broken." Emit Unknown with investigation trigger. Priority build item: telemetry-pipe health verification. |
| FM-SQ-02 | Telemetry shows Healthy but customer reports broken | Lower confidence, trigger investigation. Do NOT override telemetry. Three possible realities per §10.1. |
| FM-SQ-03 | Flapping states (rapid oscillation) | Sustained-evidence rule prevents emission on single data points. If flapping persists → emit Intermittent (the pattern IS the truth). |
| FM-SQ-04 | Non-quality complaint enters SQ pipeline | Issue Classification Layer should catch this. If it leaks through, SQ does bounded internal triage and exits non-quality before attribution. |
| FM-SQ-05 | platform_system ↔ upstream_network collapse | Most structurally dangerous attribution collapse. Identical symptoms, different teams. Requires platform-system instrumentation to separate. Emit with low confidence until separation is possible. |
| FM-SQ-06 | Consumer pressure to emit suppress_nudge boolean | Reject on doctrine. Consumers compose their own logic over decomposed truth. SQ never emits consumer-directive signals. |
| FM-SQ-07 | Threshold creep under business pressure | Calibration parameters evolve only through governed review with audit traceability. Business-outcome pressure alone is not valid justification. |
| FM-SQ-08 | Schema drift (emission fields change meaning) | Schema stability is non-negotiable (INV-SQ-06). New fields additive only. Breaking changes require version increment. |
| FM-SQ-09 | IE team cannot absorb structured intake | SQ emits into void — detection without action. Escalate to founder. IE team capacity is a gating constraint. |
| FM-SQ-10 | RDNI — Recharge Done, No Internet | Customer pays → service does not resume. platform_system fault. Highest trust-damage preventable failure. SQ must detect this via telemetry (payment event + no service resumption signal) and emit STATE=Unusable, FAULT_DOMAIN=platform_system, ATTRIBUTION_DETAIL=service_not_resumed_after_payment with high confidence. H8 integration eliminates this failure category. Until then, emit and route to platform team for urgent fix. |
| FM-SQ-11 | Night-hour detection gap | 33% of incidents occur during night hours (team data). If SQ telemetry processing runs only during business hours, a third of all quality events are structurally invisible. SQ must process telemetry 24/7. Night incidents must generate the same emissions as daytime incidents. INV-SQ-17 enforces this. |
| FM-SQ-12 | CLOSURE_INITIATED received but SUSPEND not executed within CP-SQ-11 | Quality emissions continue on closing SI, contaminating closure-attribution truth. Alert Constitution Steward. Retroactively null any emissions post-CLOSURE_INITIATED for audit purposes. |
| FM-SQ-13 | CONNECTION_CHANGED arrives but baseline reset occurs | Violation of Continuity Doctrine. Downstream consumers receive false "fresh start" quality signals for an ongoing relationship. Investigate immediately. Baseline must be restored from pre-change archive. |
| FM-SQ-14 | Monitoring starts on INSTALL_COMPLETED before POST_ACTIVATION_VERIFIED | Violation of D-011. Pre-activation quality data is not customer-entitlement-scoped. Suppress retroactively. Investigate start-edge logic. |
| FM-SQ-15 | Chronic below-plan delivery invisible (G-FS-16) | *(v1.1 version: Without CP-SQ-15, plan-speed comparison unavailable.)* **v1.2 update:** Layer 1 partially resolves this — sustained below-floor (≤40% plan speed) throughput is now detectable and emits UNUSABLE (plan_speed_below_promise). The modest-shortfall band (40%–99% of plan speed) remains invisible to Layer 1. Mitigation: CP-SQ-16 (rolling window) + CP-SQ-17 (baseline reference) provide baseline-relative chronic detection, which catches below-baseline delivery even if above the 40% floor. Full plan-speed baseline comparison (CP-SQ-15) remains deferred pending OI-CAEO-04. |
| FM-SQ-16 | Layer 1 not evaluated before Layer 2 — evaluation order violated (INV-SQ-24) | Customer in persistent below-floor throughput incorrectly reported as Healthy (Layer 2 normalized against corroded baseline). Retroactively reclassify emissions from the affected period. Apply Layer 1 evaluation retroactively. Alert Recovery OS: Wiom-side quality failure was invisible for [X] days. Root-cause investigation of evaluation engine. (AMD-SQ-01, D-013) |

---

## §16 — FEEDBACK LOOPS

### SQ Driver Participates In

| Loop | SQ Role |
|---|---|
| Quality Truth → Continuity Posture | SQ emits quality state → Continuity OS adjusts posture (Recovery-first, Deferred, Softened). SQ never knows what posture Continuity chose. |
| Quality Truth → Recovery Trigger | SQ emits quality degradation → Recovery OS decides whether to open a recovery case. |
| Quality Truth → IE Remediation | SQ emits with FAULT_DOMAIN → IE team receives structured intake for repair routing. |
| Quality Truth → Relationship-State OS Classification | SQ quality emissions feed Relationship-State OS overlay computation (Fragile/Stable). |
| Quality Truth → CSP Awareness | SQ emissions consumed by CSP-side systems for equipment-level awareness. |

### Does NOT Participate In

| Loop | Why |
|---|---|
| Customer communication | SQ doesn't communicate with customers (Recovery/Customer Management do) |
| Compensation / credit | SQ doesn't issue compensation (Recovery/Credit Ledger do) |
| Continuity decisions | SQ doesn't decide nudge/suppress (Continuity OS does) |
| CSP execution governance | SQ doesn't route CSP field work (TAS does) |

---

## §17 — DEFERRED DECISIONS

### 17.1 Build-Blocking

| Decision | Owner |
|---|---|
| IE team telemetry frequency confirmation (per-netbox_id) | IE team lead |
| IE team capacity to absorb structured intake (ticketing/SLA exists?) | IE team lead |

### 17.2 Launch-Blocking

| Decision | Owner |
|---|---|
| Operational calibration: absolute throughput floor, baseline deviation %, observation window, sustained-condition thresholds | IE team + SQ Owner + Architecture |
| Issue Classification Layer: neutral build or SQ-internal bounded triage as transition? | Engineering + Architecture |
| Telemetry-pipe health verification: build approach | Engineering |

### 17.3 Post-Launch Tunable

| Decision | Owner |
|---|---|
| Per-netbox baseline learning algorithm | IE team + Engineering |
| Confidence scoring calibration against A4 manual sample | SQ Owner |
| Cluster-degradation detection: correlation algorithm and zone-size optimization | IE team + Engineering |
| Attribution detail (Layer 2) enum expansion | SQ Owner through governed process |
| **Freshness semantics** — emission staleness threshold (how stale before consumers distrust), stale-state consumer handling, degraded-telemetry mode. Gap acknowledged: not yet defined. Increasingly important as consumer OSes go live and need real-time trust in SQ emissions. | SQ Owner + Architecture |

### 17.4 Future-OS Dependency

| Decision | Which OS |
|---|---|
| Multi-hypothesis attribution emission schema | Relationship-State OS (consumes hypotheses for classification) |
| Per-device telemetry | Future capability — IE team scope |
| STATE_STABILITY dimension (low/medium/high) | Post-MVP enrichment |
| Upstream signal expansion (BNG/CGNAT logs, ISP-upstream, tower health) | IE team scope expansion |
| Proactive in-app quality probes | Customer Management OS scope (with SQ guardrails) |

### 17.5 Active Deferred (from v1.1/v1.2)

| Decision | Status | Owner | Blocks |
|---|---|---|---|
| CP-SQ-15 — Chronic below-plan detection threshold | **SUPERSEDED** per SQ EC v1.0 §7 (see §19). Layer 1 (CP-SQ-23/24) handles the ≤40% floor. Full plan-speed baseline comparison (40%–99% band detection) still deferred — **BLOCKED on OI-CAEO-04**. | SQ Owner + IE | Full G-FS-16 resolution (modest shortfall band) |
| Chronic below-plan detection — alert path | Depends on CP-SQ-15 | SQ Owner | — |
| ~~Unknown escalation param IDs~~ | **RESOLVED (Jun 16 2026 — S-SQ-01):** CP-SQ-35 (threshold 40%) and CP-SQ-36 (persistence 7 days) registered in SPR v2.10 §2.5. OS §11.3 and §19 updated. | — | ✅ CLOSED |

---

## §18 — VERSION HISTORY

| Version | Date | Key Changes |
|---|---|---|
| v1.0 | May 18, 2026 | Initial spec. 5 quality states, 8 FAULT_DOMAIN values, per-netbox baseline learning, cluster detection. Governed truth-production system. |
| v1.0.1 | May 19, 2026 | Rename cascade: "Customer Health" → "Relationship-State OS" throughout; "Recharge OS" → "Continuity OS" throughout. RECOVERING → RETENTION_ACTIVE. SEVERITY field added to canonical emission schema (§6.1) and QUALITY_STATE_CHANGED required payload (§8.2). |
| v1.1 | June 8, 2026 | Roll-in — Gate A GO (Satyam). §4.1: four-tier entity hierarchy + product_id (AMD-EH). §4.2: start edge changed to POST_ACTIVATION_VERIFIED (D-011). §4.3 new section: monitoring lifecycle REGISTERED/ACTIVE/SUSPENDED/HALTED with SLAs (Phase 1C). §5.3: baseline-relative doctrine — throughput_ratio vs learned baseline, NOT plan speed (G-FS-16). §6.1: connection_id promoted to primary partition key; service_instance_id = derived parent (B5). §8.1: seven new consumed events (A13 POST_ACTIVATION_VERIFIED, A1 CONNECTION_CHANGED retain-baseline, CLOSURE_INITIATED SUSPEND, RECALL_CANCELLED RESUME, CLOSURE_CONFIRMED HALT, A10 IDENTITY_RESOLUTION_COMPLETED 5-min SLA, RECHARGE_CONFIRMED B3 gap suppression). §8.2: QUALITY_STATE_CHANGED connection_id primary, service_instance_id derived. INV-SQ-18–23 added. FM-SQ-12–15 added. CP-SQ-11–14 new (monitoring lifecycle SLAs); CP-SQ-15 BLOCKED, CP-SQ-16/17 LOCKED (§19). Appendix A renamed: Recharge OS → Continuity OS Posture Mapping. LOCKED — Gate A GO (8 Jun 2026). |
| v1.2 | June 11, 2026 | Phase 2 roll-in. §5.3: Two-Layer Evaluation Order preamble — Layer 1 plan-speed promise floor (CP-SQ-PLAN-SPEED-FLOOR-RATIO × plan_speed, sustained CP-SQ-PLAN-SPEED-SUSTAINED-WINDOW) evaluates FIRST; UNUSABLE fires → fault_domain = plan_speed_below_promise, Layer 2 skipped; passes → Layer 2 baseline comparison (unchanged). §6.2: plan_speed_below_promise added as 9th FAULT_DOMAIN value. §8.2: QUALITY_STATE_CHANGED schema v1.2 (9-value FAULT_DOMAIN, evaluation_layer optional); QUALITY_INVESTIGATION_TRIGGERED: investigation_id added; QUALITY_INVESTIGATION_COMPLETED new emitted event (disposition: cannot_resolve / can_resolve / inconclusive; enables ARR OS F1 Path A evidence standard per AMD-ARR-13). §9: outputs 7+8 added. INV-SQ-21 updated (Layer 1 is Layer 2's pre-gate); INV-SQ-24/25 added. FM-SQ-15 updated; FM-SQ-16 added. CP-SQ-15 deferred decision updated. CP-SQ-PLAN-SPEED-FLOOR-RATIO (0.40) + CP-SQ-PLAN-SPEED-SUSTAINED-WINDOW (4h) added to §19. LOCKED June 11, 2026. |
| v1.3 | June 12, 2026 | Exit→Closure rename cascade: EXIT_INITIATED→CLOSURE_INITIATED; EXIT_CONFIRMED→CLOSURE_CONFIRMED; EXITED_FINAL→CLOSURE_FINAL; "Exit OS"→"Closure OS". §8.1 updated. LOCKED June 12, 2026. |
| **v2.0** | **June 16, 2026** | **Consolidation. v1.0 verbatim base + all v1.0.1 through v1.3 amendments integrated. Authoring gaps fixed: §11.3/§11.3 duplicate heading renumbered to §11.3 Unknown Governance / §11.4 Architecture Falsification. CP-SQ-13 name corrected: "HALT SLA on EXIT_CONFIRMED" → "HALT SLA on CLOSURE_CONFIRMED". §2.1 item 11 partial rename miss corrected: "or HALTED (on EXIT_CONFIRMED)" → "or HALTED (on CLOSURE_CONFIRMED)". Footer version corrected: "v1.2" → "v2.0". §6.2 RDNI ownership "Continuity OS / Platform team" restored (had been dropped to "Platform team only"). 4A fix: QUALITY_INVESTIGATION_COMPLETED optional payload added (cannot_resolve_basis, recovery_case_id — from ESR v2.3). 4B gap closure: 5 consumed events added to §8.1 that were MANDATORY in RR but absent from OS — CONTINUITY_STATE_CHANGED (SQ EC v1.0 §3), TRANSFER_COMPLETED A17 (SQ EC v1.0 §4), TRANSFER_CANCELLED A18 (SQ EC v1.0 §4), ISP_CREDENTIAL_CHANGED I2 (SQ EC v1.0 §4), WORK_ORDER_CANCELLED W1 (Architecture v2.2 §1E.11). 4C/4D gap closure: CP-SQ-01–10 namespace collision resolved — 10 Layer 2 eval params registered in SPR as CP-SQ-25–34; OS §19 and all 9 body inline refs updated. CP-SQ-18–22 (SQ EC v1.0 §7) added to OS §19. CP-SQ-15 status updated BLOCKED→SUPERSEDED. Step 6A fix: QUALITY_INVESTIGATION_COMPLETED IE team obligation level upgraded to MANDATORY (aligned to ESR v2.3). Step 6A flag (Satyam): QUALITY_STATE_CHANGED idempotency key — OS has fault_domain field; ESR omits it. Step 6B fix: CROSS_OS_FLAG_EMITTED (ARR OS, ESR Event 36) added to §8.1 — SQ Driver is MANDATORY consumer when flag_type=T3_SQ_INVESTIGATION (AMD-ARR-13 T3 investigation trigger). Step 6C: all prose blocks present; no obsolete Exit OS / EXIT_* names found. Q1 logged: Unknown escalation param ID conflict (v1.0 CP-SQ-13/14 reassigned in v1.1; escalation values hardcoded pending new param IDs). Q2 logged: INV-SQ-07 pending Satyam ruling on connection_id vs service_instance_id primary. LOCKED June 16, 2026.** |

### Cross-OS Version Dependencies

| This OS Version | Requires |
|---|---|
| SQ Driver v2.0 | B2I OS v3.3 (INSTALL_COMPLETED for SI registration; TRANSFER_COMPLETED A17 HALT old SI; TRANSFER_CANCELLED A18 metadata clear; WORK_ORDER_CANCELLED W1 HALT pre-activation) |
| SQ Driver v2.0 | IE team telemetry availability (ASM-SQ-01) |
| SQ Driver v2.0 | CAEO enforcement layer (POST_ACTIVATION_VERIFIED A13; D-011 start edge) |
| SQ Driver v2.0 | Closure OS v1.3 (CLOSURE_INITIATED SUSPEND, RECALL_CANCELLED RESUME, CLOSURE_CONFIRMED HALT — Phase 1C) |
| SQ Driver v2.0 | CM OS v1.3 (IDENTITY_RESOLUTION_COMPLETED A10; I-CM-IDN-01) |
| SQ Driver v2.0 | CL OS / Identity management layer (CONNECTION_CHANGED A1 Continuity Doctrine; ISP_CREDENTIAL_CHANGED I2 baseline reset only — SQ EC v1.0 §4) |
| SQ Driver v2.0 | Continuity OS (CONTINUITY_STATE_CHANGED — HALT Quality Truth on RESERVATION_WINDOW, SUPPRESSED on FUNDED; SQ EC v1.0 §3) |
| SQ Driver v2.0 | CRV / Payment layer (RECHARGE_CONFIRMED B3 — prior_continuity_state for gap suppression) |
| SQ Driver v2.0 | ARR OS v2.0 (consumes QUALITY_INVESTIGATION_COMPLETED for F1 Path A evidence; AMD-ARR-13; SQ Driver consumes CROSS_OS_FLAG_EMITTED T3_SQ_INVESTIGATION from ARR OS — ESR Event 36) |
| SQ Driver v2.0 | ESR v2.3 (QUALITY_STATE_CHANGED v1.2 schema; QUALITY_INVESTIGATION_COMPLETED registered; QUALITY_INVESTIGATION_TRIGGERED investigation_id) |
| SQ Driver v2.0 | SPR v2.11 (CP-SQ-11–36 — all SQ Driver params; see §19 SPR alignment note) |
| SQ Driver v2.0 | SQ Driver Lifecycle EC v1.0 (monitoring lifecycle states, suppression windows CP-SQ-18–22, ISP_CREDENTIAL_CHANGED baseline-reset rule, TRANSFER_COMPLETED/CANCELLED halt/clear rules — locked Jun 10 2026) |
| SQ Driver v2.0 | Architecture v2.2 (four-tier entity hierarchy, Connection Change Continuity Doctrine, AMD-EH; WORK_ORDER_CANCELLED W1 §1E.11) |

---

## §19 — PARAMETERS & THRESHOLDS

> **SPR ALIGNMENT NOTE (Jun 16 2026 — fully resolved):** All CP-SQ-* IDs in this table are canonical SPR v2.10 IDs. Prior CP-SQ-01–10 namespace collision resolved (Jun 16 2026 4C): 10 Layer 2 eval params registered as CP-SQ-25–34. CP-SQ-11–17 were already aligned. CP-SQ-18–22 (SQ EC v1.0 §7) added from SPR. CP-SQ-23/24 aliased as CP-SQ-PLAN-SPEED-FLOOR-RATIO / CP-SQ-PLAN-SPEED-SUSTAINED-WINDOW. CP-SQ-35–36 (Unknown governance escalation threshold + persistence window) registered Jun 16 2026 (S-SQ-01 — formerly CP-SQ-13/14 in v1.0, IDs reassigned in v1.1). Total SQ Driver params in SPR: 36.

| Parameter ID | Name | Default | Range | Rationale |
|---|---|---|---|---|
| CP-SQ-11 | Monitoring SUSPEND SLA on CLOSURE_INITIATED | 2 min | 0-5 min | *(v1.1 — Phase 1C)* Time from CLOSURE_INITIATED receipt to monitoring suspended |
| CP-SQ-12 | Monitoring RESUME SLA on RECALL_CANCELLED | 5 min | 0-10 min | *(v1.1 — Phase 1C)* Time from RECALL_CANCELLED receipt to monitoring resumed |
| CP-SQ-13 | Monitoring HALT SLA on CLOSURE_CONFIRMED | 2 min | 0-5 min | *(v1.1 — Phase 1C)* Time from CLOSURE_CONFIRMED receipt to monitoring halted + record archived |
| CP-SQ-14 | Baseline retention on CONNECTION_CHANGED | RETAIN_PRIOR | RETAIN_PRIOR only | *(v1.1 — Continuity Doctrine)* RETAIN_PRIOR is the only valid value. RESET would violate doctrine. |
| CP-SQ-15 | ~~Chronic below-plan delivery detection threshold~~ | ~~BLOCKED~~ | — | *(v1.1 — G-FS-16)* **SUPERSEDED** per SQ EC v1.0 §7. Original activation-suppression concept now governed by CP-SQ-18 (LIVE) and CP-SQ-19 (PAUSED). Layer 1 (CP-SQ-23/24) provides floor detection at ≤40% plan speed. Full plan-speed baseline comparison (40%–99% band) still deferred pending OI-CAEO-04. Retained for history. |
| CP-SQ-16 | Throughput monitoring window (Layer 2 rolling) | 24 hours | 12-72 hours | *(v1.1)* Rolling window for chronic baseline-relative throughput detection. |
| CP-SQ-17 | Baseline comparison reference period | 7 days | 3-14 days | *(v1.1)* Historical period used to compute per-connection learned baseline. |
| CP-SQ-18 | SQ suppression ceiling — LIVE activation path | 5 min | 3-10 min | *(SQ EC v1.0 §7)* Maximum suppression window on LIVE activation path. After POST_ACTIVATION_VERIFIED, SQ enters suppressed mode for at most this duration before active emission begins. |
| CP-SQ-19 | SQ suppression ceiling — PAUSED activation path | 150 min | 120-240 min | *(SQ EC v1.0 §7)* Maximum suppression window on PAUSED activation path (ISP recharge delay). Cross-OS dependency: move together with CP-CON-10 (activation watchdog SLA). |
| CP-SQ-20 | Passive reservation-window health-check enabled | ON | boolean | *(SQ EC v1.0 §7)* Enhancement, not doctrine — disabling never violates SQ EC. Defaults ON if technically available; otherwise OFF without contract violation. |
| CP-SQ-21 | Passive reservation-window health-check cadence | 24 hours | 4-48 hours | *(SQ EC v1.0 §7)* Cadence of passive health checks during RESERVATION_WINDOW (before POST_ACTIVATION_VERIFIED). |
| CP-SQ-22 | Active baseline establishment window after POST_ACTIVATION_VERIFIED | 15 min | 5-30 min | *(SQ EC v1.0 §7)* Duration after POST_ACTIVATION_VERIFIED during which SQ establishes initial per-connection baseline before first state emission. |
| **CP-SQ-23 / CP-SQ-PLAN-SPEED-FLOOR-RATIO** | **Layer 1: minimum throughput as fraction of plan speed below which UNUSABLE fires** | **0.40 (40%)** | **0.25–0.60** | ***(v1.2 — AMD-SQ-01, D-013)* SPR CP-SQ-23. A customer receiving < 40% of plan speed sustained is effectively below minimum viable promise floor.** |
| **CP-SQ-24 / CP-SQ-PLAN-SPEED-SUSTAINED-WINDOW** | **Layer 1: minimum sustained hours below floor before UNUSABLE fires** | **4 hours** | **2–8h** | ***(v1.2 — AMD-SQ-01)* SPR CP-SQ-24. Prevents false positives from brief dips. Aligned with CP-ARR-23 (T5 unusability test duration = 4h) by design.** |
| CP-SQ-25 | Layer 2 degraded threshold — throughput_ratio below learned baseline | TBD | 15-40% below baseline | Layer 2 — baseline-relative. NOT plan speed. "Worse than this connection's normal." |
| CP-SQ-26 | Layer 2 unusable absolute floor | TBD | 0.5-2 Mbps | Layer 2 — absolute minimum viable service. Below this = operationally non-functional regardless of baseline. |
| CP-SQ-27 | Healthy restoration: sustained intervals required | TBD | 6-24 intervals | How many clean telemetry intervals before Healthy confirmed |
| CP-SQ-28 | Degraded: sustained intervals required | TBD | 3-12 intervals | How many below-baseline intervals before Degraded emitted |
| CP-SQ-29 | Intermittent: state-flip count threshold | TBD | 3-8 flips | How many state flips within observation window = Intermittent |
| CP-SQ-30 | State assessment observation window | TBD | 1-6 hours | Window within which state is assessed |
| CP-SQ-31 | Unusable: sustained intervals required | TBD | 2-6 intervals | Layer 2 standard Unusable — how many below-floor intervals before Unusable emitted |
| CP-SQ-32 | Minimum emission confidence threshold | Low | Low/Medium | Below this, emit Unknown instead of low-confidence state |
| CP-SQ-33 | Restoration window: minimum elapsed time | TBD | 2-24 hours | Minimum time before restoration window closes |
| CP-SQ-34 | Restoration window: minimum healthy intervals | TBD | 6-24 intervals | Minimum healthy intervals before restoration window closes |
| CP-SQ-35 | Unknown state escalation threshold — % of active SIs in a zone | 40% | 20-60% | *(S-SQ-01 — registered Jun 16 2026)* If Unknown exceeds this share of active SIs in any zone, paired with CP-SQ-36 persistence, escalate to SQ Owner + IE team lead. Originally v1.0 CP-SQ-13; ID reassigned in v1.1. |
| CP-SQ-36 | Unknown state escalation persistence window | 7 days | 3-14 days | *(S-SQ-01 — registered Jun 16 2026)* Escalation fires only after Unknown has persisted above CP-SQ-35 threshold for this many consecutive days. Originally v1.0 CP-SQ-14; ID reassigned in v1.1. |

**Candidate calibration values from team data (not locked — inform deployment readiness):**

| Parameter | Team evidence | Candidate value |
|---|---|---|
| CP-SQ-25 (Degraded threshold) | State-to-R30 gradient shows measurable drop at Degraded vs Healthy | Calibrate against team's state classification methodology |
| CP-SQ-26 (Unusable absolute floor) | Team uses "internet down" as binary — suggests operational floor is near zero | 0.5-1 Mbps as starting candidate |
| CP-SQ-29 (Intermittent flip count) | >8h disconnection/cycle = -10.8pp R30 drop | 8h sustained disconnection as Intermittent trigger candidate |
| Complaint volume threshold | 3+ internet-down tickets = quality-risk; 5+ = continuation-risk | Use as supplementary quality-state escalation signal alongside telemetry |
| Telemetry frequency | 5-minute ping confirmed as cleanest continuous signal | 5-minute intervals as baseline telemetry cadence |

**Cross-reference — Recovery OS dependency:** Team data confirms compensation extensions are operationally dormant (code commented out); coupons are the active mechanism. SQ Driver emits truth that feeds C3 restorative actions, but the downstream compensation mechanism needs Recovery OS / Credit Ledger to fix. SQ architecture assumes working compensation; Recovery OS build must restore this.

---

## APPENDIX A — Continuity OS Posture Mapping (recommended)

*(v1.2: plan_speed_below_promise added)*

SQ Driver does NOT emit posture recommendations. This appendix documents the RECOMMENDED posture mapping that Continuity OS should implement. Continuity OS owns this rule.

| FAULT_DOMAIN | Recommended Continuity posture |
|---|---|
| upstream_network / local_distribution / endpoint_equipment | Recovery-first → Deferred until Recovery confirms |
| installation_topology | Recovery-first (B2I OS may also consume) |
| platform_system | Recovery-first → Deferred until platform fix confirmed |
| customer_environment | Education-first → resume Normal after education |
| customer_behavior | Clarify-state-first → resume Normal after clarification |
| unknown (low confidence) | Conservative Deferred |
| **plan_speed_below_promise** *(v1.2)* | **Recovery-first (Wiom-side attribution — Wiom failed to deliver plan speed at minimum floor). ARR OS: T5 compensation is a SEPARATE determination based on CP-ARR-T5-UNUSABLE-THRESHOLD (20%), not this Layer 1 detection.** |

---

*End of Service Quality Driver v2.0 — LOCKED*
*SQ Driver is to internet quality what financial accounting is to financial reporting: trusted not because of computational sophistication, but because of governance infrastructure.*
