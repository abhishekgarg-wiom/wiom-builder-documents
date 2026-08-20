---
name: das-build
description: Build the Demand & Allocation Service (DAS) from OS v1.4. Maps states, transitions, invariants, guards, events, and the 7-stage routing pipeline to Spring Boot code following all platform skills.
---

# DAS Build Skill

**Follows:** `service-build-template` skill structure (load template FIRST)
**OS Authority:** Demand & Allocation OS v1.4 (LOCKED)
**Cross-Service Requirements:** `docs/cross-service/DAS_CrossServiceRequirements.md`
**Prerequisite Skills (load ALL before generating any code):**
service-build-template, architecture, config, database, domain, guards, services, events, event-publisher, routing-regisgtry, auth, headers, health-check, logging, aws-scheduling, testing, coding-standards, api-docs

---

## §0 Service Identity

| Key | Value |
|-----|-------|
| Service name | `demand-allocation-service` |
| Kubernetes service name | `demand-allocation-svc` |
| API prefix | `das` |
| Package | `io.wiom.das` |
| Port | `8080` (configurable via `SERVER_PORT`) |
| Database | `demand_allocation_db` |
| Source service header | `demand-allocation-svc` |

---

## §1 Allocation State Machine (OS §4.1)

Seven states. One active state per connection at any time (INV-DAO-01).

```
UNASSIGNED → ASSIGNED ─┬─ ACCEPTED → ACTIVE → [REALLOCATION_PENDING] → REASSIGNED → ACTIVE
                        ├─ DECLINED → UNASSIGNED (immediate re-entry)
                        └─ [P41 timeout] → UNASSIGNED (re-entry)
```

### State Enum

```java
public enum AllocationState {
    UNASSIGNED,
    ASSIGNED,
    DECLINED,           // Transient — immediately transitions to UNASSIGNED
    ACCEPTED,
    ACTIVE,
    REALLOCATION_PENDING,
    REASSIGNED          // Transitions to ACTIVE upon install confirmation
}
```

### Transition Table

| # | From | To | Trigger | Guard | Emission |
|---|------|----|---------|-------|----------|
| T1 | UNASSIGNED | ASSIGNED | Routing pipeline selects CSP | Pipeline completes with selected_csp | `ALLOCATION_ACCEPTED` (to CL OS) |
| T2 | ASSIGNED | ACCEPTED | CSP accepts (ingress) | allocation_state == ASSIGNED, within P41 window | Internal audit event |
| T3 | ASSIGNED | DECLINED | CSP declines (ingress) | allocation_state == ASSIGNED | `ALLOCATION_DECLINED`, re-enter routing |
| T4 | ASSIGNED | UNASSIGNED | P41 timeout | acceptance_window expired | `ALLOCATION_TIMEOUT`, re-enter routing |
| T5 | ACCEPTED | ACTIVE | CL_CONNECTION_ACTIVATED received | allocation_state == ACCEPTED, connection_id matches | `ALLOC_STOCK_CHANGE` (+1) |
| T6 | ACTIVE | REALLOCATION_PENDING | System-structural trigger | INV-DAO-03: exit/enforcement/capacity/quality trigger | `REALLOCATION_STARTED` |
| T7 | REALLOCATION_PENDING | REASSIGNED | Routing pipeline selects new CSP | Pipeline completes for reallocation | `REASSIGNMENT_COMPLETE` |
| T8 | REASSIGNED | ACTIVE | CL_CONNECTION_ACTIVATED for new CSP | allocation_state == REASSIGNED | `ALLOC_STOCK_CHANGE` (+1 new, -1 old) |
| T9 | ACTIVE | (removed) | CL_CONNECTION_DEACTIVATED | Terminal — allocation record marked DEACTIVATED | `ALLOC_STOCK_CHANGE` (-1) |
| T10 | ASSIGNED | UNASSIGNED | CSP enters exit between ASSIGNED and ACCEPTED | CSP exit_state >= S1 | Re-enter routing immediately (FM-DAO-08) |

### Invariants Enforced

- **INV-DAO-01:** Exactly ONE allocation state + ONE assigned CSP per connection at any time. Enforced by `allocations` table with `connection_id` as PK.
- **INV-DAO-03:** ACCEPTED → REALLOCATION_PENDING requires system-structural trigger. Guard rejects customer/scheduling triggers.
- **INV-DAO-12:** On CSP exit: UNASSIGNED/ASSIGNED connections re-enter routing immediately. ACCEPTED/ACTIVE follow reallocation protocol with P49 grace.

---

## §2 Exposure Band Management (OS §4.2)

Eight bands per CSP per zone.

### Exposure Band Enum

```java
public enum ExposureBand {
    ELIGIBLE_FULL,
    ELIGIBLE_REDUCED,
    ELIGIBLE_BASELINE,
    ELIGIBLE_CAPPED,
    INELIGIBLE_QUALITY,
    INELIGIBLE_EXIT,
    INELIGIBLE_ENFORCEMENT,
    INELIGIBLE_CAPACITY
}
```

### Band Transition Rules

| From | To | Trigger | Condition |
|------|----|---------|-----------|
| * | ELIGIBLE_FULL | Quality event | COMPLIANT for >= P42 consecutive cycles |
| * | ELIGIBLE_REDUCED | Quality event | AT_RISK or recovering within P43 window |
| * | ELIGIBLE_BASELINE | Onboarding | Within ramp period (< P45 cycles) |
| * | INELIGIBLE_QUALITY | Quality event | NON_COMPLIANT |
| * | INELIGIBLE_EXIT | Exit event | exit_state >= S1 |
| * | INELIGIBLE_ENFORCEMENT | Enforcement event | posture == SUSPENDED |
| * | INELIGIBLE_CAPACITY | Capacity event | zone eligibility REVOKED |
| * | ELIGIBLE_CAPPED | Redundancy check | INV-DAO-16 Tier 3 triggered OR Capacity OS concentration throttle |

### Exposure Recalculation Timing

- On each Quality OS event (QUAL_STATE_*) — update quality-based band
- On each Enforcement OS event — update enforcement-based band
- On each Exit OS event — update exit-based band
- On each Capacity OS event — update capacity-based band
- At cycle boundary — recalculate zone concentration, redundancy tiers, ELIGIBLE_CAPPED status

**Band precedence:** INELIGIBLE_* bands take priority over ELIGIBLE_* bands. If multiple INELIGIBLE conditions apply, store the most restrictive. Exposure band represents the effective routing eligibility.

---

## §3 Seven-Stage Routing Pipeline (OS §4.3, Appendix B)

Every allocation event enters this pipeline. No stage may be skipped or reordered. Pipeline is deterministic — identical state + identical event = identical CSP selection (INV-DAO-06).

### Stage 0 — Queue Priority

```
IF reallocation_queue is non-empty:
    process next reallocation event (priority: SLA_AT_RISK > ACTIVE_STABLE > ACCEPTED > ASSIGNED)
ELSE:
    process next new_demand event
```

**Rate limits:**
- Per receiving CSP: max `P_DA_REALLOC_BATCH_PER_CSP` per cycle
- Per zone: max `P_DA_REALLOC_BATCH_PER_ZONE` per cycle
- Overflow persists to next cycle

**Anti-starvation:** If reallocation queue persists beyond `P_DA_REALLOC_STARVATION_CYCLES`, new demand gets minimum allocation floor.

### Stage 1 — Zone Resolution

```java
String zoneId = allocation.getZoneId();  // immutable per CL OS
ZoneDefinition zone = zoneDefinitionRepository.findByZoneId(zoneId)
    .orElseThrow(() -> new EntityNotFoundException("LOG_ZONE_NOT_FOUND", "zone_id=" + zoneId));
// zone.classification → ZC_A, ZC_B, ZC_C (governs P59 multiplier)
```

### Stage 2 — Mode Detection

Three mutually exclusive modes. Check in order:

```java
if (emergencyOverrideService.isActive(zoneId)) {
    return RoutingMode.EMERGENCY;
} else if (isEligibleCspCount(zoneId) <= 1) {
    return RoutingMode.CONTINUITY;
} else {
    return RoutingMode.NORMAL;
}
```

**EMERGENCY:** Dual-approved, time-bound (P_EO_MAX_DURATION), auto-expire. Override scope: disaster/safety/regulatory/legal only. No VIP, no partner preference.

**CONTINUITY:** `effective_cap = P46 × P_DA_CONTINUITY_CAP_RATIO`. Safety floor: SUSPENDED/FPV_FLAGGED → KILL continuity, emit `ZONE_SUPPLY_DEFICIT_SIGNAL`. RESTRICTED → continue at reduced cap. PATTERN_WATCH → continue at effective_cap.

**NORMAL:** Standard routing, no overrides.

### Stage 3 — Eligibility Gate

Binary pass/fail per CSP. ALL conditions must pass.

| Gate | Check | Failure |
|------|-------|---------|
| 3a | exposure_band NOT IN {INELIGIBLE_*} | `ineligible_band` |
| 3b | exit_state < S1 | `exit_freeze` |
| 3c | enforcement_posture != SUSPENDED | `suspended` |
| 3d | enforcement_posture != FPV_FLAGGED | `fpv_flagged` |
| 3e | (NORMAL) active_connections < P46 | `at_cap` |
| 3e' | (CONTINUITY) active_connections < effective_cap | `at_continuity_cap` |
| 3f | CI taper: if active + zone in scope, apply P102 ratio for NEW_DEMAND | `tapered` (not fail — reduced rate) |
| 3g | Abort cooloff: last_exit_aborted_at + P_EX_COOLOFF_ABORT > now | `abort_cooloff` (enforcement reassignment only) |
| 3h | No parallel install warning active | `parallel_install_active` |

**If eligible_set is empty:** emit `ALLOC_STATE_ROUTING_FAILURE`, connection enters retry queue (up to P50 attempts).

**P46 continuity exception:** For enforcement/exit reassignment, D&A may assign above P46. On breach: emit `P46_BREACH_BY_CONTINUITY`. Forced stop at `P_CAP_BREACH_MAX_DURATION`.

### Stage 4 — Quality Rank

Categorical. Higher tier always wins. No weighting. No blending (INV-DAO-14).

| Tier | Quality Band | Rank |
|------|-------------|------|
| 1 | COMPLIANT | Highest |
| 2 | AT_RISK | |
| 3 | ELIGIBLE_BASELINE (ramp) | |
| 4 | ELIGIBLE_REDUCED (recovering) | Lowest |

NOT_EVALUABLE_ZERO_BASE → Tier 3. INSUFFICIENT_DATA → carry forward prior state or Tier 3.

### Stage 5 — Utilization Rank (within same quality tier only)

```java
loadRatio = csp.activeConnections / P46(csp, zone)
// Sort by loadRatio ASC — lower load = more headroom = preferred
```

**Existing CSP preference:** If event carries `existing_csp_id` and that CSP is eligible AND in highest tier → assign to existing CSP regardless of load_ratio. Otherwise normal ranking.

### Stage 6 — Deterministic Tiebreak

```java
// Same quality tier + same load ratio
// Sort by onboarding_date ASC — earlier onboarded wins
// Never random. Never round-robin. Deterministic and auditable.
```

### Select → Emit → Log

```java
CspCandidate selectedCsp = rankedCandidates.get(0);
// Emit ALLOCATION_ACCEPTED
// If P46 breach: emit P46_BREACH_BY_CONTINUITY
// Log: event_type, zone_id, zone_classification, mode, eligible_set, quality_ranking,
//       utilization_ranking, tiebreak_applied, selected_csp, taper_applied, override_id, timestamp
```

---

## §4 Handler Table (Event → Guard → Mutation → Emission)

### 4.1 Inbound Event Handlers (EventController)

Each handler follows CEF pipeline: Auth → Correlation → Ordering → Idempotency → Guards → Mutation → Emission.

#### H-01: CL_STATE_CHANGED (New Demand)

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/cl-state-changed` |
| **Source** | `connection-lifecycle-svc` |
| **Auth** | `@CheckPermission(action="RECEIVE", resource="CL_STATE_CHANGED")` |
| **Idempotency** | `processed_events(event_id, partition_key)` |
| **Guard: entity exists** | Connection must not already have ACTIVE/ACCEPTED allocation → 200 NO-OP `LOG_ALREADY_ALLOCATED` |
| **Guard: valid state** | CL state must be REQUESTED → 200 NO-OP `LOG_INVALID_CL_STATE_FOR_ALLOCATION` |
| **Mutation** | Create allocation record (UNASSIGNED), enqueue in `allocation_queue` (NEW_DEMAND), schedule P40 timeout |
| **Emission** | None immediate — routing pipeline processes queue asynchronously |
| **Audit** | `ALLOCATION_DEMAND_RECEIVED` internal event |

#### H-02: CL_CONNECTION_ACTIVATED

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/cl-connection-activated` |
| **Source** | `connection-lifecycle-svc` |
| **Guard: allocation exists** | Allocation must exist for connection_id → 404 `LOG_ALLOCATION_NOT_FOUND` |
| **Guard: valid state** | allocation_state IN {ACCEPTED, REASSIGNED} → 200 NO-OP `LOG_UNEXPECTED_ACTIVATION_STATE` |
| **Mutation** | Set allocation_state = ACTIVE, increment CSP active_connections count |
| **Emission** | `ALLOC_STOCK_CHANGE` (+1) to Compensation OS |

#### H-03: CL_CONNECTION_DEACTIVATED

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/cl-connection-deactivated` |
| **Guard: allocation exists** | Allocation must exist → 404 `LOG_ALLOCATION_NOT_FOUND` |
| **Mutation** | Mark allocation DEACTIVATED, decrement CSP active_connections count |
| **Emission** | `ALLOC_STOCK_CHANGE` (-1) to Compensation OS |

#### H-04: QUAL_STATE_COMPLIANT

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/qual-state-compliant` |
| **Source** | `quality-svc` |
| **Guard: CSP profile exists** | Create if not exists (auto-create on first event) |
| **Mutation** | Update `csp_quality_states` projection → recalculate exposure band. Increment consecutive_compliant_cycles. If >= P42 → set ELIGIBLE_FULL. |
| **Emission** | `EXPOSURE_BAND_CHANGED` if band changed |

#### H-05: QUAL_STATE_AT_RISK

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/qual-state-at-risk` |
| **Mutation** | Update projection → set ELIGIBLE_REDUCED. Reset consecutive_compliant_cycles. |
| **Emission** | `EXPOSURE_BAND_CHANGED` if band changed |

#### H-06: QUAL_STATE_NON_COMPLIANT

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/qual-state-non-compliant` |
| **Mutation** | Update projection → set INELIGIBLE_QUALITY. Reset consecutive_compliant_cycles. |
| **Emission** | `EXPOSURE_BAND_CHANGED` if band changed. Trigger reallocation for ACCEPTED/ACTIVE connections of this CSP in affected zones if required. |

#### H-07: ENFORCEMENT_POSTURE_UPDATED

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/enforcement-posture-updated` |
| **Source** | `enforcement-svc` |
| **Mutation** | Update `csp_enforcement_postures` projection. If SUSPENDED → set INELIGIBLE_ENFORCEMENT, trigger reallocation for affected connections. If RESTRICTED → apply routing taper. If ACTIVE → restore eligibility. |
| **Emission** | `EXPOSURE_BAND_CHANGED` if band changed. `REALLOCATION_STARTED` for each affected connection if suspension. |

#### H-08: EXIT_STATE_CHANGED

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/exit-state-changed` |
| **Source** | `exit-svc` |
| **Mutation** | Update `csp_exit_states` projection. If exit_state >= S1 → set INELIGIBLE_EXIT. |
| **Emission** | `EXPOSURE_BAND_CHANGED` if band changed. |

#### H-09: REALLOCATION_TRIGGER

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/reallocation-trigger` |
| **Source** | `exit-svc` |
| **Guard: allocation exists** | Connection must have ACCEPTED or ACTIVE allocation → 404 `LOG_ALLOCATION_NOT_FOUND` |
| **Guard: not already pending** | allocation_state != REALLOCATION_PENDING → 200 NO-OP `LOG_REALLOCATION_ALREADY_PENDING` |
| **Mutation** | Set allocation_state = REALLOCATION_PENDING. Enqueue in `allocation_queue` (REALLOCATION). If R2 → bypass P49 grace. |
| **Emission** | `REALLOCATION_STARTED` to CL OS |

#### H-10: CI_ROUTING_TAPER_ACTIVE

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/ci-routing-taper-active` |
| **Source** | `capability-intervention-svc` |
| **Guard: idempotency by intervention_id** | Duplicate CI_ROUTING_TAPER_ACTIVE for same intervention_id → 200 NO-OP `LOG_TAPER_ALREADY_ACTIVE` |
| **Mutation** | Store taper record: csp_id, intervention_id, taper_cap_ratio, scope_type, zone_ids[], effective_at. Effective rate = min(CI_taper, Enforcement_taper). |
| **Emission** | None (taper affects future routing decisions, not an event) |

#### H-11: CI_ROUTING_TAPER_LIFTED

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/ci-routing-taper-lifted` |
| **Source** | `capability-intervention-svc` |
| **Guard: taper exists** | Taper record for intervention_id must exist → 200 NO-OP `LOG_TAPER_NOT_FOUND` |
| **Mutation** | Remove CI taper record. Enforcement taper remains if active. Restore normal rate for affected zones. |
| **Emission** | None |

#### H-12: CSP_ZONE_ELIGIBILITY_CHANGED (PROVISIONAL)

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/csp-zone-eligibility-changed` |
| **Source** | `capacity-coverage-svc` |
| **Mutation** | Update `csp_zone_eligibility` projection. If REVOKED → set INELIGIBLE_CAPACITY for that zone. If AUTHORIZED → restore eligibility. |
| **Emission** | `EXPOSURE_BAND_CHANGED` if band changed |

#### H-13: ZONE_DEFINITION_CHANGED (PROVISIONAL)

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/zone-definition-changed` |
| **Source** | `capacity-coverage-svc` |
| **Mutation** | Upsert `zone_definitions` projection. |
| **Emission** | None |

#### H-14: CSP_CAPACITY_CAP_UPDATED (PROVISIONAL)

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/csp-capacity-cap-updated` |
| **Source** | `capacity-coverage-svc` |
| **Mutation** | Upsert `csp_capacity_caps`. |
| **Emission** | None |

#### H-15: CSP_ONBOARDED (PROVISIONAL)

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/events/csp-onboarded` |
| **Source** | `capacity-coverage-svc` |
| **Mutation** | Insert into `csp_profiles`. |
| **Emission** | None |

### 4.2 Ingress Handlers (IngressController)

#### I-01: Accept Assignment

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/ingress/accept-assignment` |
| **Auth** | JWT (CSP) — csp_id from token must match allocation's csp_id |
| **Idempotency** | `X-Idempotency-Token` header required |
| **Guard: allocation exists** | 404 `LOG_ALLOCATION_NOT_FOUND` |
| **Guard: correct state** | allocation_state == ASSIGNED → 422 `LOG_INVALID_TRANSITION_ACCEPT` |
| **Guard: within P41 window** | assigned_at + P41 > now → 422 `LOG_ACCEPTANCE_WINDOW_EXPIRED` |
| **Guard: CSP match** | allocation.csp_id == jwt.csp_id → 403 `LOG_CSP_MISMATCH` |
| **Mutation** | Set allocation_state = ACCEPTED, accepted_at = now. Cancel P41 timeout scheduled task. |
| **Emission** | Internal audit event. No outbound canonical event (CL OS is notified via CL_CONNECTION_ACTIVATED later). |

#### I-02: Decline Assignment

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /das/ingress/decline-assignment` |
| **Auth** | JWT (CSP) |
| **Idempotency** | `X-Idempotency-Token` header required |
| **Guard: allocation exists** | 404 `LOG_ALLOCATION_NOT_FOUND` |
| **Guard: correct state** | allocation_state == ASSIGNED → 422 `LOG_INVALID_TRANSITION_DECLINE` |
| **Guard: CSP match** | allocation.csp_id == jwt.csp_id → 403 `LOG_CSP_MISMATCH` |
| **Mutation** | Set allocation_state = DECLINED → immediately UNASSIGNED. Record in `decline_records` (P51 cooldown, P57 same-connection limit). Cancel P41 timeout. Re-enqueue for routing. |
| **Emission** | `ALLOCATION_DECLINED` to CL OS. `DECLINE_PATTERN` to Quality OS + Enforcement OS. |
| **INV-DAO-15** | Decline does NOT affect exposure band or routing eligibility. |

---

## §5 Guard Functions

### Allocation Guards

| Guard | Log Code | HTTP | Condition |
|-------|----------|------|-----------|
| `guardAllocationExists` | `LOG_ALLOCATION_NOT_FOUND` | 404 | Allocation record must exist for connection_id |
| `guardAllocationState` | `LOG_INVALID_TRANSITION_{ACTION}` | 422 | Current state must match expected for transition |
| `guardCspMatch` | `LOG_CSP_MISMATCH` | 403 | JWT csp_id must match allocation csp_id |
| `guardAcceptanceWindow` | `LOG_ACCEPTANCE_WINDOW_EXPIRED` | 422 | assigned_at + P41 > now |
| `guardNotAlreadyAllocated` | `LOG_ALREADY_ALLOCATED` | 200 (no-op) | Connection must not have ACTIVE/ACCEPTED allocation |
| `guardNotReallocationPending` | `LOG_REALLOCATION_ALREADY_PENDING` | 200 (no-op) | allocation_state != REALLOCATION_PENDING |
| `guardSystemStructuralTrigger` | `LOG_INVALID_REALLOCATION_TRIGGER` | 422 | INV-DAO-03: only exit/enforcement/capacity/quality triggers allowed |
| `guardDeclineCooldown` | `LOG_DECLINE_COOLDOWN_ACTIVE` | (routing skip) | P51: declined CSP cannot be re-assigned same connection within cooldown |
| `guardSameConnectionLimit` | `LOG_SAME_CONNECTION_LIMIT_REACHED` | (routing skip) | P57: max times same CSP assigned same connection |
| `guardRetryLimit` | `LOG_RETRY_LIMIT_REACHED` | (escalation) | P50: max retry attempts before ROUTING_FAILURE |

### Routing Pipeline Guards (Stage 3)

| Guard | Log Code | Gate |
|-------|----------|------|
| `guardEligibilityBand` | `LOG_INELIGIBLE_BAND` | 3a |
| `guardExitFreeze` | `LOG_EXIT_FREEZE` | 3b |
| `guardNotSuspended` | `LOG_SUSPENDED` | 3c |
| `guardNotFpvFlagged` | `LOG_FPV_FLAGGED` | 3d |
| `guardCapacityCap` | `LOG_AT_CAP` | 3e |
| `guardContinuityCap` | `LOG_AT_CONTINUITY_CAP` | 3e' |
| `guardCiTaper` | `LOG_CI_TAPER_APPLIED` | 3f |
| `guardAbortCooloff` | `LOG_ABORT_COOLOFF` | 3g |
| `guardParallelInstall` | `LOG_PARALLEL_INSTALL_ACTIVE` | 3h |

---

## §6 Parameters (OS §5 — @ConfigurationProperties)

All parameters go in `DasProperties.java` and `application.yml`. Tunable via YAML without code change.

```java
@ConfigurationProperties(prefix = "das")
@Validated
public class DasProperties {
    // Allocation timing
    private Duration unassignedMaxDwell = Duration.ofHours(4);           // P40
    private Duration acceptanceWindow = Duration.ofHours(2);              // P41
    private Duration reallocationGrace = Duration.ofHours(1);             // P49
    private Duration declineCooldown = Duration.ofHours(24);              // P51

    // Exposure thresholds
    private int compliantCyclesForFull = 3;                               // P42
    private int recoveryCycles = 2;                                       // P43
    private double reducedExposureMultiplier = 0.5;                       // P44
    private int rampCycles = 2;                                           // P45

    // Capacity
    private int defaultCapacityCap = 100;                                 // P46 default
    private int retryMax = 3;                                             // P50
    private int minEligibleCsps = 1;                                      // P52
    private double baselineExposureMultiplier = 0.3;                      // P53

    // Redundancy (INV-DAO-16)
    private double concentrationAlertThreshold = 0.60;                    // P56
    private int maxSameConnectionReassignPerCsp = 2;                      // P57
    private int sustainedConcentrationCycles = 3;                         // P58

    // Reallocation batching
    private int reallocBatchPerCsp = 20;                                  // P_DA_REALLOC_BATCH_PER_CSP
    private int reallocBatchPerZone = 50;                                 // P_DA_REALLOC_BATCH_PER_ZONE
    private int reallocStarvationCycles = 5;                              // P_DA_REALLOC_STARVATION_CYCLES
    private double reallocationBatchPct = 0.15;                           // P55

    // Conversion tracking
    private int minConversionSample = 10;                                 // P_DA_MIN_SAMPLE
    private double minConversionRate = 0.5;                               // P_DA_MIN_CONVERSION

    // Continuity
    private double continuityCapRatio = 0.4;                              // P_DA_CONTINUITY_CAP_RATIO

    // Emergency override
    private Duration emergencyOverrideMaxDuration = Duration.ofHours(12); // P_EO_MAX_DURATION

    // CI taper
    private double ciTaperDefaultRatio = 0.5;                             // P102 default

    // Abort cooloff
    private Duration abortCooloff = Duration.ofHours(48);                 // P_EX_COOLOFF_ABORT
    private Duration capBreachMaxDuration = Duration.ofHours(72);         // P_CAP_BREACH_MAX_DURATION
}
```

```yaml
# application.yml
das:
  unassigned-max-dwell: 4h
  acceptance-window: 2h
  reallocation-grace: 1h
  decline-cooldown: 24h
  compliant-cycles-for-full: 3
  recovery-cycles: 2
  reduced-exposure-multiplier: 0.5
  ramp-cycles: 2
  default-capacity-cap: 100
  retry-max: 3
  min-eligible-csps: 1
  baseline-exposure-multiplier: 0.3
  concentration-alert-threshold: 0.60
  max-same-connection-reassign-per-csp: 2
  sustained-concentration-cycles: 3
  realloc-batch-per-csp: 20
  realloc-batch-per-zone: 50
  realloc-starvation-cycles: 5
  reallocation-batch-pct: 0.15
  min-conversion-sample: 10
  min-conversion-rate: 0.5
  continuity-cap-ratio: 0.4
  emergency-override-max-duration: 12h
  ci-taper-default-ratio: 0.5
  abort-cooloff: 48h
  cap-breach-max-duration: 72h
```

---

## §7 Database Schema

### Migration Files

| File | Tables Created |
|------|---------------|
| `V001__create_audit_function.sql` | `audit_trigger_fn()` function |
| `V002__create_domain_tables.sql` | allocations, exposure_states, allocation_queue, routing_decision_log, emergency_overrides, ci_routing_tapers, conversion_windows, zone_concentration_snapshots, redundancy_tier_states, decline_records, csp_capacity_caps |
| `V003__create_projection_tables.sql` | csp_quality_states, csp_enforcement_postures, csp_exit_states, csp_zone_eligibility, zone_definitions, csp_profiles |
| `V004__create_processed_events.sql` | processed_events |
| `V005__create_audit_log.sql` | audit_log |
| `V006__create_indexes.sql` | All performance indexes |
| `V007__create_scheduled_tasks.sql` | scheduled_tasks |

### Key Table: `allocations`

```sql
CREATE TABLE allocations (
    connection_id       UUID PRIMARY KEY,
    allocation_id       UUID NOT NULL DEFAULT gen_random_uuid(),
    csp_id              UUID,
    zone_id             VARCHAR(100) NOT NULL,
    allocation_state    VARCHAR(30) NOT NULL DEFAULT 'UNASSIGNED',
    queue_type          VARCHAR(20),          -- NEW_DEMAND | REALLOCATION
    trigger_source      VARCHAR(50),          -- EXIT | ENFORCEMENT | CAPACITY | QUALITY | NEW
    retry_count         INTEGER NOT NULL DEFAULT 0,
    assigned_at         TIMESTAMP,
    accepted_at         TIMESTAMP,
    activated_at        TIMESTAMP,
    previous_csp_id     UUID,                 -- for reassignment audit
    parallel_install_active BOOLEAN NOT NULL DEFAULT false,
    version             INTEGER NOT NULL DEFAULT 0,
    created_at          TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at          TIMESTAMP NOT NULL DEFAULT NOW()
);
```

### Key Table: `exposure_states`

```sql
CREATE TABLE exposure_states (
    csp_id                          UUID NOT NULL,
    zone_id                         VARCHAR(100) NOT NULL,
    exposure_band                   VARCHAR(30) NOT NULL DEFAULT 'ELIGIBLE_BASELINE',
    consecutive_compliant_cycles    INTEGER NOT NULL DEFAULT 0,
    recovery_cycles_remaining       INTEGER NOT NULL DEFAULT 0,
    last_evaluated_at               TIMESTAMP,
    version                         INTEGER NOT NULL DEFAULT 0,
    created_at                      TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at                      TIMESTAMP NOT NULL DEFAULT NOW(),
    PRIMARY KEY (csp_id, zone_id)
);
```

### Key Table: `routing_decision_log` (INV-DAO-10)

```sql
CREATE TABLE routing_decision_log (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    connection_id       UUID NOT NULL,
    zone_id             VARCHAR(100) NOT NULL,
    zone_classification VARCHAR(10),
    routing_mode        VARCHAR(20) NOT NULL,  -- NORMAL | CONTINUITY | EMERGENCY
    eligible_set        JSONB NOT NULL,         -- CSP IDs that passed Stage 3
    eligible_set_size   INTEGER NOT NULL,
    quality_ranking     JSONB NOT NULL,         -- Per CSP quality tier
    utilization_ranking JSONB NOT NULL,         -- Per CSP load ratio
    tiebreak_applied    BOOLEAN NOT NULL DEFAULT false,
    selected_csp_id     UUID,
    taper_applied       BOOLEAN NOT NULL DEFAULT false,
    override_id         UUID,
    decision_at         TIMESTAMP NOT NULL DEFAULT NOW()
);
```

---

## §8 Outbound Event Schemas

### ALLOCATION_ACCEPTED (OS Appendix A.1 — LOCKED)

```java
public record AllocationAcceptedEvent(
    @JsonProperty("event_id") UUID eventId,
    @JsonProperty("event_type") String eventType,           // "ALLOCATION_ACCEPTED"
    @JsonProperty("event_version") String eventVersion,     // "1.0"
    @JsonProperty("source_os") String sourceOs,             // "DEMAND_ALLOCATION_OS"
    @JsonProperty("connection_id") UUID connectionId,
    @JsonProperty("csp_id") UUID cspId,
    @JsonProperty("allocation_id") UUID allocationId,
    @JsonProperty("zone_id") String zoneId,
    @JsonProperty("acceptance_timestamp") Instant acceptanceTimestamp,
    @JsonProperty("timestamp") Instant timestamp
) {}
```

### REASSIGNMENT_COMPLETE (OS Appendix A.2 — LOCKED)

```java
public record ReassignmentCompleteEvent(
    @JsonProperty("event_id") UUID eventId,
    @JsonProperty("event_type") String eventType,           // "REASSIGNMENT_COMPLETE"
    @JsonProperty("event_version") String eventVersion,     // "1.0"
    @JsonProperty("source_os") String sourceOs,             // "DEMAND_ALLOCATION_OS"
    @JsonProperty("connection_id") UUID connectionId,
    @JsonProperty("csp_id") UUID cspId,                     // new CSP
    @JsonProperty("previous_csp_id") UUID previousCspId,
    @JsonProperty("allocation_id") UUID allocationId,
    @JsonProperty("zone_id") String zoneId,
    @JsonProperty("reassignment_reason") String reassignmentReason, // EXIT_TRIGGERED | ENFORCEMENT_TRIGGERED | CAPACITY_TRIGGERED | QUALITY_TRIGGERED
    @JsonProperty("timestamp") Instant timestamp
) {}
```

### ALLOC_STOCK_CHANGE

```java
public record AllocStockChangeEvent(
    @JsonProperty("event_id") UUID eventId,
    @JsonProperty("event_type") String eventType,           // "ALLOC_STOCK_CHANGE"
    @JsonProperty("source_service") String sourceService,
    @JsonProperty("csp_id") UUID cspId,
    @JsonProperty("connection_id") UUID connectionId,
    @JsonProperty("delta") int delta,                       // +1 or -1
    @JsonProperty("reason") String reason,                  // INITIAL_ALLOCATION | DEACTIVATION
    @JsonProperty("zone_id") String zoneId,
    @JsonProperty("timestamp") Instant timestamp
) {}
```

**Stock authority rule (OS §7.3):** DAS must NOT emit `ALLOC_STOCK_CHANGE` for reassignment events. CL OS emits `CL_CSP_CHANGED` as the authoritative stock transfer signal. DAS emits only for initial allocation and de-allocation.

---

## §9 Scheduled Tasks

| # | Task Type | Endpoint | Schedule | Action |
|---|-----------|----------|----------|--------|
| 1 | `UNASSIGNED_TIMEOUT` | `/internal/task/unassigned-timeout` | Delay: P40 after UNASSIGNED entry | Emit escalation alert |
| 2 | `ACCEPTANCE_TIMEOUT` | `/internal/task/acceptance-timeout` | Delay: P41 after ASSIGNED entry | Set UNASSIGNED, re-enter routing, emit `ALLOCATION_TIMEOUT` |
| 3 | `OVERRIDE_EXPIRY` | `/internal/task/override-expiry` | Delay: P_EO_MAX_DURATION after override activation | Auto-expire override, emit `EMERGENCY_OVERRIDE_EXPIRED` |
| 4 | `CONVERSION_WINDOW` | `/internal/batch/conversion-window` | Recurring: at eval window boundary | Run §4.4 conversion tracking, emit `LOW_CONVERSION_PATTERN_DETECTED` if threshold breached |
| 5 | `CYCLE_BOUNDARY` | `/internal/batch/cycle-boundary` | Recurring: at Quality OS cycle close | Recalculate zone concentration, redundancy tiers, exposure bands, emit tier signals |

All `/internal/task/` and `/internal/batch/` endpoints require `Authorization: Bearer` token from AWS Parameter Store.

---

## §10 Failure Modes (OS §12)

| FM | Handler | HTTP | Log Code |
|----|---------|------|----------|
| FM-DAO-01 | No eligible CSP | 200 (no-op, queued for retry) | `LOG_ROUTING_FAILURE_NO_ELIGIBLE_CSP` |
| FM-DAO-02 | CSP acceptance timeout | 200 | `LOG_ACCEPTANCE_TIMEOUT` |
| FM-DAO-03 | Capacity OS unavailable | Use last-known | `LOG_DEGRADED_MODE_CAPACITY_OS` |
| FM-DAO-04 | Quality OS unavailable | Use last-known | `LOG_DEGRADED_MODE_QUALITY_OS` |
| FM-DAO-05 | No alternate CSP for reallocation | 200 (queued) | `LOG_REALLOCATION_NO_ALTERNATE` |
| FM-DAO-06 | Retry exhaustion | Emit ROUTING_FAILURE | `LOG_RETRY_EXHAUSTED` |
| FM-DAO-07 | Duplicate allocation event | 200 (dedup) | `LOG_DUPLICATE_ALLOCATION_EVENT` |
| FM-DAO-08 | CSP exits between ASSIGNED and ACCEPTED | Re-enter routing | `LOG_CSP_EXIT_DURING_ASSIGNMENT` |
| FM-DAO-09 | Routing rank tie | Tiebreak by onboarding_date | `LOG_TIEBREAK_APPLIED` |
| FM-DAO-10 | Mass reallocation | Batched per P55/P_DA_REALLOC_BATCH | `LOG_MASS_REALLOCATION_STARTED` |
| FM-DAO-11 | CSP active decline | Immediate re-route | `LOG_CSP_DECLINED_ASSIGNMENT` |
| FM-DAO-12 | Same-connection ping-pong | P57 limit per CSP | `LOG_SAME_CONNECTION_LIMIT_REACHED` |

---

## §11 Invariant → Code Mapping

| Invariant | Enforcement Mechanism |
|-----------|-----------------------|
| INV-DAO-01 | `allocations.connection_id` is PK — one row per connection |
| INV-DAO-02 | All allocation events enter same `RoutingPipeline` — no bypass |
| INV-DAO-03 | `guardSystemStructuralTrigger()` on ACCEPTED→REALLOCATION_PENDING |
| INV-DAO-04 | Exposure changes write new band, never modify historical records |
| INV-DAO-05 | Stage 3 Gate 3a rejects all INELIGIBLE_* bands |
| INV-DAO-06 | Pipeline is deterministic: same input → same output, logged in `routing_decision_log` |
| INV-DAO-07 | No manual allocation endpoint exists. Emergency override is bounded. |
| INV-DAO-08 | Exposure band driven by eligibility, not tenure or volume |
| INV-DAO-09 | Empty eligible_set → emit ROUTING_FAILURE, never estimate |
| INV-DAO-10 | Every decision logged in `routing_decision_log` with full context |
| INV-DAO-11 | DAS never modifies economic outcomes — emits signals only |
| INV-DAO-12 | On CSP exit: check allocation_state, route accordingly |
| INV-DAO-13 | P50 retry limit → ROUTING_FAILURE, never silent drop |
| INV-DAO-14 | Stage 4 is categorical — Tier 1 always above Tier 2, no blending |
| INV-DAO-15 | Decline handler does NOT modify exposure_states — emits DECLINE_PATTERN only |
| INV-DAO-16 | `RedundancyService` tracks zone concentration at cycle boundary, tiered escalation |
| INV-DAO-17 | CI taper applied only to zone_ids in event payload |
| INV-DAO-18 | Emergency override requires dual approval, time-bound, auto-expire |

---

## §12 Anomaly Checklist (DAS-Specific)

In addition to all anomalies from prerequisite skills, check:

| # | Check | Source |
|---|-------|--------|
| 1 | `RoutingPipeline` executes all 7 stages in order — no skipping | INV-DAO-02 |
| 2 | Stage 4 quality ranking is categorical (no weighted scoring) | INV-DAO-14, TRD-DAO-03 |
| 3 | Stage 6 tiebreak is deterministic (onboarding_date ASC, never random) | INV-DAO-06 |
| 4 | `ALLOC_STOCK_CHANGE` NOT emitted for reassignment events | §7.3 stock authority |
| 5 | Decline handler does NOT modify `exposure_states` | INV-DAO-15 |
| 6 | REALLOCATION_PENDING requires system-structural trigger | INV-DAO-03 |
| 7 | Emergency override has expiry time and auto-expire task | INV-DAO-18 |
| 8 | `routing_decision_log` written for every allocation decision | INV-DAO-10 |
| 9 | Exposure bands are forward-effective only (no retroactive changes) | INV-DAO-04, E1 |
| 10 | CI taper applied only to zone_ids in event payload, not globally | INV-DAO-17 |
| 11 | Empty eligible_set emits ROUTING_FAILURE, never cross-zone routes | INV-DAO-09, TRD-DAO-04 |
| 12 | P46 continuity exception emits `P46_BREACH_BY_CONTINUITY` | §4.3 Stage 3 |
| 13 | Redundancy tier tracking operates at cycle boundary, not per-event | §4.2 cycle boundary definition |
| 14 | Degraded mode flags all decisions in audit log | §12 Degraded Mode Principle 2 |
| 15 | No manual allocation endpoint exists outside emergency override | INV-DAO-07 |

---

## §13 Read Endpoints (§6B)

**STATUS: DEFERRED — OS does not define §6B for DAS.**

When §6B is defined, read endpoints will follow the standard pattern:
- `GET /das/{csp_id}/exposure-state` — CSP sees exposure bands per zone (P8 visibility)
- `GET /das/{connection_id}/allocation-status` — Allocation state for a connection
- `GET /das/zones/{zone_id}/allocation-summary` — Zone-level metrics (ops/admin only)

All read endpoints must:
- Use `@Transactional(readOnly = true)`
- Return standard `ReadResponse<T>` envelope
- Enforce entity ownership (CSP reads own data only)
- No state mutation, no event emission

---

## §14 Routing Registry Configuration

```yaml
registry-service:
  url: ${REGISTRY_SERVICE_URL:http://localhost:8082}
  producers:
    - eventType: AllocationAccepted
      schemaVersion: "1.0"
    - eventType: AllocationDeclined
      schemaVersion: "1.0"
    - eventType: AllocationTimeout
      schemaVersion: "1.0"
    - eventType: ReallocationStarted
      schemaVersion: "1.0"
    - eventType: ReassignmentComplete
      schemaVersion: "1.0"
    - eventType: AllocStateRoutingFailure
      schemaVersion: "1.0"
    - eventType: AllocStateZoneSupply
      schemaVersion: "1.0"
    - eventType: AllocStockChange
      schemaVersion: "1.0"
    - eventType: ExposureBandChanged
      schemaVersion: "1.0"
    - eventType: ZoneSupplyDeficitSignal
      schemaVersion: "1.0"
    - eventType: SingleProviderContinuityActive
      schemaVersion: "1.0"
    - eventType: P46BreachByContinuity
      schemaVersion: "1.0"
    - eventType: LowConversionPatternDetected
      schemaVersion: "1.0"
    - eventType: ConcentrationAlert
      schemaVersion: "1.0"
    - eventType: ZoneRedundancyPressure
      schemaVersion: "1.0"
    - eventType: DeclinePattern
      schemaVersion: "1.0"
    - eventType: EmergencyOverrideActivated
      schemaVersion: "1.0"
    - eventType: EmergencyOverrideExpired
      schemaVersion: "1.0"
  subscriptions:
    - eventType: ClStateChanged
      url: ${SELF_URL}/das/events/cl-state-changed
      method: POST
    - eventType: ClConnectionActivated
      url: ${SELF_URL}/das/events/cl-connection-activated
      method: POST
    - eventType: ClConnectionDeactivated
      url: ${SELF_URL}/das/events/cl-connection-deactivated
      method: POST
    - eventType: QualStateCompliant
      url: ${SELF_URL}/das/events/qual-state-compliant
      method: POST
    - eventType: QualStateAtRisk
      url: ${SELF_URL}/das/events/qual-state-at-risk
      method: POST
    - eventType: QualStateNonCompliant
      url: ${SELF_URL}/das/events/qual-state-non-compliant
      method: POST
    - eventType: EnforcementPostureUpdated
      url: ${SELF_URL}/das/events/enforcement-posture-updated
      method: POST
    - eventType: ExitStateChanged
      url: ${SELF_URL}/das/events/exit-state-changed
      method: POST
    - eventType: ReallocationTrigger
      url: ${SELF_URL}/das/events/reallocation-trigger
      method: POST
    - eventType: CiRoutingTaperActive
      url: ${SELF_URL}/das/events/ci-routing-taper-active
      method: POST
    - eventType: CiRoutingTaperLifted
      url: ${SELF_URL}/das/events/ci-routing-taper-lifted
      method: POST
    - eventType: CspZoneEligibilityChanged
      url: ${SELF_URL}/das/events/csp-zone-eligibility-changed
      method: POST
    - eventType: ZoneDefinitionChanged
      url: ${SELF_URL}/das/events/zone-definition-changed
      method: POST
    - eventType: CspCapacityCapUpdated
      url: ${SELF_URL}/das/events/csp-capacity-cap-updated
      method: POST
    - eventType: CspOnboarded
      url: ${SELF_URL}/das/events/csp-onboarded
      method: POST
```

---

## §15 No Placeholders Protocol

This skill generates complete implementations. If any handler, guard, pipeline stage, or service method cannot be fully implemented due to missing information, **STOP and raise an error identifying the exact gap.** Do not generate placeholder methods, TODO comments, or dummy return values.

---

*DAS Build Skill v1.0 | April 1, 2026 | Authority: Demand & Allocation OS v1.4 (LOCKED)*
