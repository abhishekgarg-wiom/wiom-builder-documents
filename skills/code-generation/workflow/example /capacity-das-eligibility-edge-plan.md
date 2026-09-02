# Solution Architecture Plan: Demand & Allocation Service — Capacity↔DAS Eligibility Edge

> **Source spec:** `/Users/Lenovo/Downloads/Set2_Capacity_DAS_Edge_PRD.md`
> **Date:** 2026-09-02
> **Feature:** `capacity-das-eligibility-edge`
> **Service:** `services/csp-demand-allocation-service/`
> **Package:** `io.wiom.csp.demand_allocation`
> **Plan path:** `services/csp-demand-allocation-service/docs/plans/capacity-das-eligibility-edge-plan.md`
> **Type:** Amendment (delta only) — documents an existing edge; the one behavioural edit is owned by the *Enforcement–DAS RESTRICTED-handling change*

---

## 1. Problem Statement

The `CSP_ZONE_ELIGIBILITY` edge from Capacity & Coverage (CCS) to Demand & Allocation (DAS) currently carries two unrelated kinds of signal: **structural** eligibility (grant, custody-confirm, exit-revoke, seed) and **enforcement posture**, the latter written by CCS as `SuspensionCause.ENFORCEMENT_POSTURE` / `RESTRICTION_TAPER`. When the enforcement emitter is removed on the CCS side, the question is whether DAS needs a corresponding removal.

It does not. DAS never branched on the *cause* — `CspZoneEligibilityEvent.isEligible()` is `"AUTHORIZED".equals(status)` and nothing more. This plan's job is therefore to **prove the edge stays correct once enforcement no longer drives it**, and to close the two things that are genuinely missing: test coverage on the edge itself (the handler, the bulk path, and both fold directions), and the DAS-side backfill for the (CSP, zone) pairs the CCS enforcement backfill restores to `AUTHORIZED`.

---

## 2. Solution Overview

**Owns:** `csp_zone_exposures.zone_eligible` and `.exposure_band` (the DAS consumer-side projection of the edge).
**Does not own:** `csp_zone_eligibility.status` (CCS), which emitters exist (*Enforcement–Capacity interaction removal*), the enforcement→band mapping (*Enforcement–DAS RESTRICTED-handling change*), the exit `S6` REVOKE emission (separately-filed exit-revoke bug).

**Key design decisions:**

- **The DAS-side code change is already in place.** Commit `536c3dfec` (branch `fix/exposure-band-full-state-derivation`) made `updateZoneEligibility` two-way: it sets the field it owns and calls `applyDerivedBand`, which merges all four signals (`ExposureServiceImpl.java:226`). T1 and T2 are therefore satisfied by existing production code — this plan adds **no production Java**.
- **No enforcement branch to delete.** `handleCspZoneEligibility` (`InboundEventProcessingServiceImpl.java:288`) applies `isEligible()` uniformly. Confirmed by grep: there is no `SuspensionCause`, `cause`, or posture reference anywhere in the DAS eligibility path.
- **Fold, never latch.** `INELIGIBLE_CAPACITY` is not written as a terminal label; it is what `deriveNonQualityBand` yields *while* `zone_eligible = false` (`ExposureServiceImpl.java:341`). Because `INELIGIBLE_EXIT` (restrictiveness 7) outranks `INELIGIBLE_CAPACITY` (5), a REVOKE on an exiting CSP self-labels as `INELIGIBLE_EXIT` — AC-ELG-2 holds by the ordering, not by a special case.
- **The backfill is a reviewed SQL script, not a code path.** The two prior corrections of this exact table (`docs/migrations/2026-08-28-restriction-taper-stranded/`, `docs/migrations/2026-09-01-quality-das-eligibility-sep1/`) established a BEGIN/assert/`COMMIT`-by-hand pattern with never-loosen and no-regression assertions. AC-BF-1 reuses it rather than introducing a runner.

---

## 3. State Machine Design

**Aggregate:** `CspZoneExposureEntity` (per `(csp_id, zone_id)`)
**Initial state:** `ELIGIBLE_BASELINE` (`getOrCreateExposure`, `ExposureServiceImpl.java:265`)
**Terminal states:** none — the band is a pure derivation of current signals and every state is re-enterable.

The edge does not drive a band state machine directly. It sets one input (`zone_eligible`); the band is re-derived from all four.

```
CSP_ZONE_ELIGIBILITY{status}
  └─ isEligible() = (status == "AUTHORIZED")
       ├─ true  [T1] → zone_eligible := true  → applyDerivedBand
       │                  capacityBand := ELIGIBLE_FULL (contributes nothing)
       │                  band := mostRestrictive(quality, enforcement, exit, capacity)
       │                  (emits: nothing — DAS is a terminal consumer on this edge)
       └─ false [T2] → zone_eligible := false → applyDerivedBand
                          capacityBand := INELIGIBLE_CAPACITY
                          band := mostRestrictive(...) — INELIGIBLE_EXIT/ENFORCEMENT still win
                          (emits: nothing)
```

**Band restrictiveness ladder** (`ExposureBand.restrictiveness()`) — the whole of T1/T2's correctness:

| Band | Rank | Contributed by |
|---|---|---|
| `INELIGIBLE_ENFORCEMENT` | 8 | posture `SUSPENDED`/`TERMINATED` |
| `INELIGIBLE_EXIT` | 7 | `exit_state != 'S0'` |
| `INELIGIBLE_QUALITY` | 6 | `sla_state = NON_COMPLIANT` |
| `INELIGIBLE_CAPACITY` | 5 | **`zone_eligible = false`** ← this edge |
| `ELIGIBLE_CAPPED` | 4 | cap exhaustion |
| `ELIGIBLE_REDUCED` | 3 | `AT_RISK`, posture `RESTRICTED` |
| `ELIGIBLE_BASELINE` | 2 | no verdict yet |
| `ELIGIBLE_FULL` | 1 | `COMPLIANT` ≥ P42 cycles |

**Guards table:**

| Guard ID | Applies to | Condition | On violation |
|---|---|---|---|
| GUARD-01 | `handleCspZoneEligibility` | `event_id` not already in `processed_events` for `(csp-<cspId>, CSP_ZONE_ELIGIBILITY)` | Silent return, 200 OK (duplicate) |
| GUARD-02 | `applyDerivedBand` | Band may only be written as `mostRestrictive` of all four signals | Structural — no other write path exists |
| GUARD-03 | bulk handler | Per-entry failure must not abort the batch | Entry logged `CSP_ZONE_ELIGIBILITY_BULK entry failed`, loop continues |

**Transient states:** none.

---

## 4. Data Model

**No schema change. No migration. No new enum.** Highest existing DAS migration is `V23__allocation_csp_exit_metadata.sql`; this feature adds no `V24`.

### 4.1 Columns this edge reads and writes — `csp_zone_exposures`

| Column | Type | Nullable | Role on this edge |
|---|---|---|---|
| `zone_eligible` | `boolean NOT NULL` default `true` | N | **Written by the edge.** The sole capacity input to the fold. |
| `exposure_band` | `varchar(30) NOT NULL` | N | **Re-derived on every edge event**, never latched. |
| `enforcement_posture` | `varchar(20)` | Y | Read-only here — owned by `ENFORCEMENT_POSTURE_UPDATED`. |
| `exit_state` | `varchar(10)` | Y | Read-only here — owned by `EXIT_STAGE_CHANGED`. Drives AC-ELG-2's `INELIGIBLE_EXIT`. |
| `sla_state`, `consecutive_compliant_cycles` | `varchar(30)`, `int` | Y / N | Read-only here — owned by the quality verdict path. |
| `version` | `bigint NOT NULL` (`@Version`) | N | Optimistic lock; bumped by the edge write. |
| `correlation_id` | `varchar(255)` | Y | Set from MDC on every edge write. |

**Indexes:** unchanged. `CspZoneExposureRepository:25` already filters routing candidates on `zone_eligible = true AND exposure_band NOT IN :ineligibleBands`.

### 4.2 Supporting tables

| Table | Purpose |
|---|---|
| `processed_events` | Idempotency on `event_id` — already keyed for `CSP_ZONE_ELIGIBILITY` |

### 4.3 Migration plan

| Migration | Change | Rationale |
|---|---|---|
| — | none | The edge writes only existing columns. |

**Backfill strategy (AC-BF-1):** one reviewed script, `docs/migrations/2026-09-02-capacity-das-eligibility-edge/02_das_eligibility_edge_backfill.sql`, run **after** the sibling CCS backfill restores `csp_zone_eligibility.status = AUTHORIZED`. It sets `zone_eligible = true` for exactly those `(csp_id, zone_id)` pairs, re-derives `exposure_band` with the same `CASE` ladder as `deriveNonQualityBand`/`deriveExposureBandFromQuality`, bumps `version`, and stamps a `correlation_id`. Pairs whose CSP is enforcement-`SUSPENDED`/`TERMINATED` or exit-`REVOKED` keep `zone_eligible = false` — enforced by an `A1` never-loosen assertion that raises rather than commits. Scope is bounded by an explicit CSP/zone pair list supplied by the CCS backfill (no table-wide `UPDATE`), and the transaction is left open for human `COMMIT`.

---

## 5. Event Architecture

### 5.1 Consumed events

| Event | Source service | Trigger action | Idempotency key |
|---|---|---|---|
| `CSP_ZONE_ELIGIBILITY` | `csp-capacity-coverage-service` | `updateZoneEligibility(cspId, zoneId, isEligible())` → re-fold band | `event_id`, partitioned `csp-<cspId>` |
| `CSP_ZONE_ELIGIBILITY` (bulk) | CCS `DemandAllocationAdapter` seed path | same, per entry, failures isolated | `event_id` per entry |

Structural causes reaching the edge after the sibling removal: grant → `PENDING` (`isEligible()=false`), custody auto-authorize → `AUTHORIZED`, exit S6 → `REVOKED`, seed → `AUTHORIZED` via bulk.

### 5.2 Emitted events

| Event | Trigger | Consumers | Outbox partition key |
|---|---|---|---|
| — | none | — | — |

DAS is a terminal consumer on this edge; applying eligibility emits nothing.

**Key payload fields added/changed by this feature:** none. `CspZoneEligibilityEvent` is unchanged; `status` is already the only field read.

### 5.3 Delivery guarantee

Inbound only. At-least-once from the CCS outbox; `processed_events` makes re-delivery a no-op. The apply is a single `@Transactional` unit — `zone_eligible`, `exposure_band`, `version` and the `processed_events` row commit together or not at all.

---

## 6. API Surface

**No endpoint added, changed, or removed.** Both rows below already exist and are asserted unchanged by AC-REG-2.

### 6.1 Inbound event endpoints (CEF v2.0 routed)

| Method | Path | Auth | Handled event | Response |
|---|---|---|---|---|
| POST | `/events/csp-zone-eligibility` | `@CheckPermission(action="RECEIVE", resource="CSP_ZONE_ELIGIBILITY_DEMAND_ALLOCATION")` | `CSP_ZONE_ELIGIBILITY` | 200 OK (also on duplicate) |
| POST | `/events/csp-zone-eligibility/bulk` | same | `CSP_ZONE_ELIGIBILITY` × N | 200 OK |

**Permit.io:** already synced — `CSP_ZONE_ELIGIBILITY_DEMAND_ALLOCATION:RECEIVE` is present in `permit-io-resources-actions.yaml:43`, in `permit-io-producer-grants.yaml:223` under capacity-coverage, and in `create_permit_resources.py:173,628`. **No `/permit-sync` run required.**

### 6.2–6.4 CSP-facing / service-to-service / scheduler

None added by this feature.

---

## 7. Service Dependency Map

```
Upstream (this service consumes)
  csp-capacity-coverage-service ──[CSP_ZONE_ELIGIBILITY]──►  DAS /events/csp-zone-eligibility
  csp-capacity-coverage-service ──[CSP_ZONE_ELIGIBILITY xN]─►  DAS /events/csp-zone-eligibility/bulk  (seed)
  csp-enforcement-service       ──[ENFORCEMENT_POSTURE_UPDATED]──► sets enforcement_posture  (separate edge)
  csp-exit-service              ──[EXIT_STAGE_CHANGED]──►         sets exit_state            (separate edge)
  csp-quality-service           ──[QUALITY_VERDICT]──►            sets sla_state             (separate edge)

Downstream (this service feeds)
  DAS ──[csp_zone_exposures read]──►  RoutingEngineServiceImpl  (in-process; zone_eligible + band pre-filter)
```

**Constitutional boundaries — DAS MUST NOT:**
- Write or infer `csp_zone_eligibility.status` — CCS owns it; DAS holds a projection.
- Branch on the *cause* of an eligibility change. `isEligible()` is the entire contract; adding a cause branch re-couples DAS to enforcement.
- Hard-set `exposure_band = INELIGIBLE_CAPACITY` on `!eligible` — the band must come from the fold, or a REVOKE mislabels an exit as a capacity block.

**Cross-service contracts:**

| Producer | Field | Consumer | Consumed as | Required by |
|---|---|---|---|---|
| CCS `CSP_ZONE_ELIGIBILITY` | `status` | DAS | `zone_eligible = ("AUTHORIZED"==status)` | R1 · G1 |
| CCS enforcement path | *(none, post-removal)* | DAS | — | R2 · G2 |

---

## 8. Non-Functional Design

### 8.1 Idempotency

| Handler | Idempotency key format |
|---|---|
| `handleCspZoneEligibility` | `event.eventId()` @ `csp-<cspId>` / `CSP_ZONE_ELIGIBILITY` |
| `handleCspZoneEligibilityBulk` | same, per entry — a dedupe hit counts as `ok`, not `failed` |

### 8.2 Concurrency & optimistic locking

`@Version` on `CspZoneExposureEntity`. The edge write races the enforcement, exit and quality paths, all of which read the same rows. A `StaleObjectStateException` rolls the whole apply back (including the `processed_events` row), so the CCS outbox retry re-applies cleanly. Because the band is re-derived from the full state on every path (`536c3dfec`), a retry after any interleaving lands on the same value — the merge is idempotent in the state, not just in the event.

### 8.3 Business parameter binding

| Parameter | SSM path | Default | Used for |
|---|---|---|---|
| `P42_COMPLIANT_CYCLES` | `/prod/csp-demand-allocation-service/P42_COMPLIANT_CYCLES` | `3` | Read by the quality half of the fold; **not changed here** |

Spec §4 Configurability: *None.* This work adds and removes no parameter. **No deploy blocker.**

### 8.4 Scheduling

Not applicable — no timers on this edge.

---

## 9. Test Strategy

### 9.1 Unit tests — the fold, both directions

Home: `QualityVerdictExposureServiceTest` → nested `BandDerivation` class (already exists, added by `536c3dfec`).

| Test class | What it asserts |
|---|---|
| `QualityVerdictExposureServiceTest$BandDerivation` | T1/T2 on the zone-eligibility path; existing `reAuthorisingAZoneRestoresIt`, `reAuthorisingRespectsOtherBlocks`, `suspendingAZoneStillBlocks` **already cover AC-GRD-3**. Two named cases added below. |
| `ExposureBandTest` | `restrictiveness()` ordering — `INELIGIBLE_EXIT` > `INELIGIBLE_CAPACITY`, the ordering AC-ELG-2 rests on |

New cases:
- `authorisingACleanZoneReturnsItToFullExposure` — AC-ELG-1: `enforcement_posture=ACTIVE`, `exit_state=S0`, `sla_state=COMPLIANT`, `consecutive_compliant_cycles>=P42`, `zone_eligible=false`, band `INELIGIBLE_CAPACITY` → `{AUTHORIZED}` → `ELIGIBLE_FULL`.
- `revokingOnAnExitingCspFoldsToExitNotCapacity` — AC-ELG-2: `exit_state=S6` → `{REVOKED}` → `zone_eligible=false`, band `INELIGIBLE_EXIT` (**not** `INELIGIBLE_CAPACITY`).

### 9.2 Unit tests — handler and bulk path

| Test class | What it asserts |
|---|---|
| `CspZoneEligibilityHandlerTest` (new) | AC-GRD-1: `{PENDING}` → `updateZoneEligibility(…, false)`; `{AUTHORIZED}` → `updateZoneEligibility(…, true)`; re-delivery of the same `event_id` calls the service zero times |
| `CspZoneEligibilityBulkHandlerTest` (new) | AC-REG-1: every entry applied; one throwing entry does not abort the batch; a dedupe hit counts `ok` |
| `CspZoneEligibilitySubscriptionWiringTest` (new) | AC-REG-2: `RegistryProperties` binds a `CSP_ZONE_ELIGIBILITY` subscription at `/events/csp-zone-eligibility` — pins the wiring the spec says must not change |

### 9.3 Integration tests — real DB write paths

TestContainers + real PostgreSQL, extending `AbstractIntegrationTest`; no class-level `@Transactional`.

| Test ID | Invariant | Scenario | Assert |
|---|---|---|---|
| IT-01 | G3 · T1 | Row at `zone_eligible=false`, band `INELIGIBLE_CAPACITY`, `sla_state=AT_RISK`; POST `{AUTHORIZED}` | Row: `zone_eligible=true`, band `ELIGIBLE_REDUCED`, `version` +1, `correlation_id` stamped — one commit |
| IT-02 | R3 · T2 | Row with `exit_state=S6`; POST `{REVOKED}` | Row: `zone_eligible=false`, band `INELIGIBLE_EXIT` |
| IT-03 | GUARD-01 | POST the same `event_id` twice | Exactly one `processed_events` row; `version` bumped once |
| IT-04 | R1 · AC-REG-1 | POST 3 entries to `/bulk`, one for an unknown CSP | Two rows written, batch returns 200, `zone_eligible=true` on both |

### 9.4 Serialization tests

| Test class | Event | Asserts |
|---|---|---|
| `CspZoneEligibilityEventSerializationTest` (new) | `CSP_ZONE_ELIGIBILITY` | `status` deserializes from CCS's snake_case wire form; `isEligible()` is true for `AUTHORIZED` only — false for `PENDING`, `SUSPENDED`, `REVOKED`, `null`, and lowercase `"authorized"` |

---

## 10. Implementation Phases

| Phase | Deliverables | Compile gate |
|---|---|---|
| 1 — Schema | none | — |
| 2 — Domain model | none | — |
| 3 — Persistence | none | — |
| 4 — Config & messaging | none | — |
| 5 — Application logic | none — `536c3dfec` already delivered `updateZoneEligibility` → `applyDerivedBand` | — |
| 6 — API layer | none | — |
| 7 — Tests | §9.1 two cases, §9.2 three classes, §9.3 four ITs, §9.4 one class | `mvn test -f services/csp-demand-allocation-service/pom.xml -q` |
| 8 — Backfill | `docs/migrations/2026-09-02-capacity-das-eligibility-edge/` — README, `02_das_eligibility_edge_backfill.sql`, `99_rollback.sql` | reviewed dry-run against prod |

**File inventory:**

| Status | File | Notes |
|---|---|---|
| ✅ EXISTING | `application/impl/ExposureServiceImpl.java` | `updateZoneEligibility:226` already two-way — **do not modify** |
| ✅ EXISTING | `application/impl/InboundEventProcessingServiceImpl.java` | `handleCspZoneEligibility:288`, `…Bulk:307` — unchanged |
| ✅ EXISTING | `api/InboundEventController.java` | `:187`, `:200` — unchanged (AC-REG-2) |
| ✅ EXISTING | `domain/event/inbound/CspZoneEligibilityEvent.java` | `isEligible()` is the whole contract — unchanged |
| ✅ EXISTING | `domain/model/ExposureBand.java` | ladder AC-ELG-2 depends on — unchanged |
| ✅ EXISTING | `src/main/resources/application.yml:231` | subscription — unchanged (AC-REG-2) |
| ♻️ REUSE | `src/test/java/…/application/impl/QualityVerdictExposureServiceTest.java` | extend nested `BandDerivation` with the two AC-ELG cases |
| ⬜ NEW | `src/test/java/…/application/impl/CspZoneEligibilityHandlerTest.java` | AC-GRD-1 |
| ⬜ NEW | `src/test/java/…/application/impl/CspZoneEligibilityBulkHandlerTest.java` | AC-REG-1 |
| ⬜ NEW | `src/test/java/…/infrastructure/config/CspZoneEligibilitySubscriptionWiringTest.java` | AC-REG-2 |
| ⬜ NEW | `src/test/java/…/api/CspZoneEligibilityEdgeIntegrationTest.java` | IT-01…IT-04 |
| ⬜ NEW | `src/test/java/…/domain/event/CspZoneEligibilityEventSerializationTest.java` | wire contract |
| ♻️ REUSE | `docs/migrations/2026-09-02-capacity-das-eligibility-edge/02_das_eligibility_edge_backfill.sql` | copy structure from `2026-08-28-…/02_das_restore_exposure.sql` |
| ⬜ NEW | `docs/migrations/2026-09-02-capacity-das-eligibility-edge/README.md` | scope, dry-run projection, run order after the CCS script |

---

## 11. Reuse Opportunities

| # | Type | Existing artifact | Located in | Verdict | Notes |
|---|---|---|---|---|---|
| R-01 | Direct reuse | `applyDerivedBand` | `csp-demand-allocation-service/…/ExposureServiceImpl.java:299` | ✅ Import as-is | The two-way fold T1/T2 require, already called by `updateZoneEligibility`. **The plan adds no production code because of this.** |
| R-02 | Direct reuse | `ExposureBand.mostRestrictive` / `restrictiveness()` | `…/domain/model/ExposureBand.java` | ✅ Import as-is | Gives AC-ELG-2's `INELIGIBLE_EXIT` > `INELIGIBLE_CAPACITY` for free |
| R-03 | Reference pattern | `02_das_restore_exposure.sql` | `docs/migrations/2026-08-28-restriction-taper-stranded/` | 🔁 Copy structure | Same table, same correction shape. Reuse the `_das_before` temp snapshot and the A1 never-loosen / A3 consistency / A4 no-regression assertion blocks verbatim; swap the CSP scope list. |
| R-04 | Reference pattern | `01_das_quality_eligibility_sep1.sql` + README | `docs/migrations/2026-09-01-quality-das-eligibility-sep1/` | 🔁 Copy structure | Its README documents the trap that `exposure_band` alone reverts on the next re-derivation — the backfill must move the *input* column, not the band |
| R-05 | Reference pattern | `QualityVerdictExposureServiceTest$BandDerivation` | `…/src/test/java/…/QualityVerdictExposureServiceTest.java:491` | 🔁 Extend | Fixtures (`record(...)`, `whenCspHolds`) and naming already match; the two AC-ELG cases belong here, not in a new file |
| R-06 | Direct reuse | `AbstractIntegrationTest`, `BaseTestTemplate` | `…/src/test/java/…/` | ✅ Import as-is | TestContainers PostgreSQL harness for IT-01…IT-04 |
| R-07 | Direct reuse | `CSP_ZONE_ELIGIBILITY_DEMAND_ALLOCATION:RECEIVE` | `skills/permit-sync/*.yaml`, `create_permit_resources.py:173,628` | ✅ Already synced | No `/permit-sync` run needed |
| R-08 | Partial | `ExposureStateMachine` | `…/domain/service/ExposureStateMachine.java` | ⚠️ Diverges | Declares legal band transitions but `applyDerivedBand` never consults it. `INELIGIBLE_CAPACITY → ELIGIBLE_*` is legal, so AC-GRD-3/ELG-1 are consistent — but `INELIGIBLE_CAPACITY → INELIGIBLE_EXIT` (AC-ELG-2, T2 "any band") is **not** declared. See GAP-4. |

---

## 12. Key Invariants → Test Map

| Invariant | Statement (from spec) | Tested in |
|---|---|---|
| G1 · R1 | Edge stays for structural signals — subscription, single + bulk endpoint, handler, `updateZoneEligibility` all retained | `CspZoneEligibilitySubscriptionWiringTest#subscriptionIsWiredToTheEventEndpoint`, `CspZoneEligibilityHandlerTest`, `CspZoneEligibilityBulkHandlerTest` |
| G2 · R2 | No `CSP_ZONE_ELIGIBILITY` emitted on account of enforcement posture | **CCS-side — untestable from DAS.** See GAP-1 |
| G3 · R3 | Eligibility folds, never latches — set `zone_eligible`, re-derive band from current signals | `QualityVerdictExposureServiceTest$BandDerivation#reAuthorisingAZoneRestoresIt` (existing), `#reAuthorisingRespectsOtherBlocks` (existing), `#suspendingAZoneStillBlocks` (existing) |
| T1 | AUTHORIZED → `zone_eligible=true`, band re-folded, capacity contribution drops | `#authorisingACleanZoneReturnsItToFullExposure` (new), IT-01 |
| T2 | SUSPENDED/REVOKED → `zone_eligible=false`, band re-folded to its true ground | `#revokingOnAnExitingCspFoldsToExitNotCapacity` (new), IT-02 |
| AC-REG-1 | Seed bulk path still sets `zone_eligible=true` | `CspZoneEligibilityBulkHandlerTest`, IT-04 |
| AC-BF-1 | Restored pairs get `zone_eligible=true` + ELIGIBLE band; blocked pairs keep `false` | `02_das_eligibility_edge_backfill.sql` assertions A1–A4 |

---

## 13. Open Questions

- [ ] **AC-ELG-1 is unsatisfiable as literally written.** It says a clean CSP at `sla_state=COMPLIANT` re-authorized from `INELIGIBLE_CAPACITY` lands on `ELIGIBLE_FULL`, but `deriveExposureBandFromQuality` (`ExposureServiceImpl.java:313`) yields `ELIGIBLE_FULL` only when `consecutive_compliant_cycles >= P42` (3 in prod) — otherwise it falls to `ELIGIBLE_REDUCED`, since the pre-state band is `INELIGIBLE_CAPACITY`, not `ELIGIBLE_FULL`. This is the already-documented D3 deviation. **Owner: Dhruv Mathur (PM).** Unblocked by confirming the AC intends `consecutive_compliant_cycles >= P42`; the new test will pin that reading unless told otherwise.
- [ ] **Does the DAS backfill scope come from the CCS backfill, or must DAS derive it?** AC-BF-1 says "the pairs restored to AUTHORIZED by the *Enforcement–Capacity interaction removal*'s CCS backfill" but names no handover artifact. **Owner: Devender / CCS backfill author.** Unblocked by a CSV or `(csp_id, zone_id)` pair list from the CCS script; without one, DAS would have to re-read `csp_zone_eligibility` cross-database, which the two prior migrations deliberately avoided.
- [ ] **Is the exit-revoke bug fix in scope for this release?** G1 and AC-ELG-2 both depend on `REVOKED` actually reaching the edge, and it currently cannot (GAP-2). The spec files it as a separate bug report (`BUG-exit-revoke-dead-literal.md`) which **is not present in this repo**. **Owner: Dhruv Mathur (PM).** Unblocked by confirming whether AC-ELG-2 ships as unit-test-only (fold logic proven, emitter still dead) or gated on the exit fix.
- [ ] **`RESTRICTION_TAPER` after the enforcement removal.** CCS `:211` suspends eligibility on posture `RESTRICTED` under `SuspensionCause.RESTRICTION_TAPER`. If the removal deletes that emitter, the DAS-side taper effect disappears entirely; if it keeps it, an enforcement-caused event still crosses the edge and G2 is violated. **Owner: *Enforcement–Capacity interaction removal* author.**

---

## 14. Gap Analysis

| # | Severity | Gap | Affected invariant | Action |
|---|---|---|---|---|
| GAP-1 | 🔴 Critical | **The enforcement emitter is still live in CCS.** `csp-capacity-coverage-service/…/InboundEventProcessingServiceImpl.java:199` emits on `SuspensionCause.ENFORCEMENT_POSTURE`, `:211` on `RESTRICTION_TAPER`, and `:233` re-authorizes on posture recovery — each re-emitting `CSP_ZONE_ELIGIBILITY`. AC-GRD-2 **fails today**; the premise of this whole document ("the edge carries only structural causes") does not hold yet. | G2 · R2 · AC-GRD-2 | Sibling plan required: `services/csp-capacity-coverage-service/docs/plans/…` for the *Enforcement–Capacity interaction removal*. This plan's DAS work is correct either way but AC-GRD-2 cannot be signed off until that ships. |
| GAP-2 | 🔴 Critical | **The exit REVOKE never fires — dead literal.** CCS `:274` gates the revoke on `"COMPLETED".equals(newStage()) \|\| "TERMINATED".equals(newStage())`, but `csp-exit-service` emits `record.getExitState().name()` (`ExitServiceImpl.java:722`) from `ExitState = {S0…S6}`. Neither literal is ever produced, so the `REVOKED` branch of the edge is unreachable in production and AC-ELG-2 is un-provable end-to-end. | G1 · R2 · AC-ELG-2 · T2 | Fix belongs in CCS (`S6` / `S5` literal), filed by the spec as `BUG-exit-revoke-dead-literal.md` — **that bug doc is absent from this repo.** Escalate; AC-ELG-2's unit test still lands here and proves the fold. |
| GAP-3 | 🟡 Medium | **The edge has no handler-level or bulk-level test anywhere.** `grep` over all of `services/*/src/test` returns zero hits for `handleCspZoneEligibilityBulk` and zero eligibility cases in `InboundEventProcessingServiceImplTest`. AC-GRD-1 and AC-REG-1 rest on untested code. | G1 · R1 · AC-GRD-1 · AC-REG-1 | Add ⬜ NEW `CspZoneEligibilityHandlerTest` + `CspZoneEligibilityBulkHandlerTest` (§9.2) |
| GAP-4 | 🟡 Medium | **`ExposureStateMachine` and `applyDerivedBand` disagree.** T2 permits "any band" → `INELIGIBLE_EXIT`, but the map declares `INELIGIBLE_CAPACITY → {ELIGIBLE_FULL, ELIGIBLE_REDUCED, ELIGIBLE_BASELINE}` only. `applyDerivedBand` never validates, so the write succeeds and the declared machine is quietly dead on this path — the same discrepancy the Sep-1 migration README had to reason around. | T2 · G3 | Decide: widen the map to admit ineligible→ineligible transitions, or document the machine as advisory-only for band derivation. Plan note — not a blocker for this feature. |
| GAP-5 | 🟡 Medium | **AC-ELG-1's stated outcome contradicts the derivation** unless `consecutive_compliant_cycles >= P42` (D3 deviation). | R3 · T1 · AC-ELG-1 | Confirm with PM (§13), then pin the confirmed reading in `#authorisingACleanZoneReturnsItToFullExposure` |
| GAP-6 | 🟡 Medium | **AC-BF-1's backfill has no runner and no input artifact.** No script exists for this correction, and the prior two both required a hand-supplied CSV of affected pairs. Without a bounded pair list the only alternative is a table-wide `UPDATE` — which the Aug-28 README explicitly scoped away from. | AC-BF-1 | ⬜ NEW `docs/migrations/2026-09-02-capacity-das-eligibility-edge/` with the A1–A4 assertion pattern; **gated on GAP-1's CCS backfill producing the pair list** |
| GAP-7 | 🟢 Low | The spec references `BUG-exit-revoke-dead-literal.md` and two sibling specs (*Enforcement–Capacity interaction removal*, *Enforcement–DAS RESTRICTED-handling change*) by prose title only; none exist as files or plans in this repo (`docs/plans/` holds 71 features, none matching). | — | Ask PM for the sibling doc paths so the plan header can link them |
| GAP-8 | 🟢 Low | The DAS-side change the spec calls 🔷 CHANGED is **already implemented** in `536c3dfec` on the current branch and not yet merged to `main`. A reader of the spec would expect work that is done. | R3 · T1 · T2 | Plan note: this feature is test + backfill only; land `fix/exposure-band-full-state-derivation` first |
