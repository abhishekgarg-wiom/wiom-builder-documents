# Test Suite: Capacity–DAS Eligibility Edge
## Service: csp-demand-allocation-service
## Spec: Set2_Capacity_DAS_Edge_PRD.md
## Environment: QA
## Tester: saurabh.goyal1@wiom.in

---

## Infrastructure
<!-- Fill in before running /dev:run-test -->
- QA base URL: https://csp-demand-allocation-service-qa.i2e1agents.in
- Auth: `@CheckPermission(action="RECEIVE", resource="CSP_ZONE_ELIGIBILITY_DEMAND_ALLOCATION")` — REGISTRY_DISPATCH_TOKEN for `/events/*`
- Upstream emitter: csp-capacity-coverage-service (`https://csp-capacity-coverage-service-qa.i2e1agents.in`)
- DB (DAS): schema `csp_demand_allocation_service`, table `csp_zone_exposures` — read via `pg-da` MCP
- DB (CCS): schema `csp_capacity_coverage_service`, table `csp_zone_eligibility` — read via `pg-cap-cov` MCP
- Datadog: `service:csp-demand-allocation-service`
- No new SSM parameters. No new Flyway migration.

---

## Test Data
<!-- Replace placeholder IDs with real QA entity IDs before running /dev:run-test -->
<!-- No data seeding — use existing QA state or trigger via real app actions -->
- Clean CSP (`enforcement_posture=ACTIVE`, `exit_state=S0`, `sla_state=COMPLIANT`, `consecutive_compliant_cycles>=3`): `<clean_csp_id>`
- Zone held by that CSP at `zone_eligible=false`, `exposure_band=INELIGIBLE_CAPACITY`: `<blocked_zone_id>`
- CSP in an exit stage (`exit_state != S0`): `<exiting_csp_id>`
- Zone held by the exiting CSP: `<exiting_csp_zone_id>`
- CSP under enforcement `SUSPENDED`/`TERMINATED`: `<suspended_csp_id>`
- CSP freshly seeded via the CCS bulk adapter: `<seeded_csp_id>`
- Event id for a fresh single-event POST: `<event_id>`

---

## Acceptance Criteria

### AC-GRD-1 · G1 · R1
**Title**: Structural eligibility events are still processed end-to-end
**Given**: DAS post-change, with its `CSP_ZONE_ELIGIBILITY` subscription and handler in place
**When**: a grant emits `CSP_ZONE_ELIGIBILITY{PENDING}` and a custody-confirm emits `{AUTHORIZED}` for a CSP/zone pair
**Then**:
- both are processed via `handleCspZoneEligibility` → `updateZoneEligibility`
- `csp_zone_exposures.zone_eligible` is set accordingly — `false` for PENDING, `true` for AUTHORIZED
- `exposure_band` is re-derived on each, never left stale

**E2E Checks**:
- [ ] HTTP: POST `/events/csp-zone-eligibility` with `{status: "PENDING"}` → expect HTTP 200 [evidence: /events/csp-zone-eligibility]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<clean_csp_id>` AND zone_id=`<blocked_zone_id>` — assert zone_eligible=false [evidence: csp_zone_exposures]
- [ ] HTTP: POST `/events/csp-zone-eligibility` with `{status: "AUTHORIZED"}` → expect HTTP 200 [evidence: /events/csp-zone-eligibility]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<clean_csp_id>` AND zone_id=`<blocked_zone_id>` — assert zone_eligible=true [evidence: csp_zone_exposures]
- [ ] Log: Datadog — service:csp-demand-allocation-service keyword "Processing CSP_ZONE_ELIGIBILITY" must appear [evidence: service:csp-demand-allocation-service]
- [ ] DB: `processed_events` WHERE event_id=`<event_id>` — assert exactly 1 row [evidence: processed_events]

**Unit Tests**:
- TC-01 — `CspZoneEligibilityHandlerTest#pendingStatusSetsZoneIneligible` (G1 · R1)
- TC-02 — `CspZoneEligibilityHandlerTest#authorizedStatusSetsZoneEligible` (G1 · R1)
- TC-03 — `CspZoneEligibilityHandlerTest#redeliveryOfSameEventIdIsANoOp` (GUARD-01)

---

### AC-GRD-2 · G2 · R2
**Title**: No enforcement-driven eligibility event crosses the edge
**Given**: the platform after the Enforcement–Capacity interaction removal
**When**: an enforcement posture change occurs on a CSP (ACTIVE → RESTRICTED → SUSPENDED → ACTIVE)
**Then**:
- CCS emits **no** `CSP_ZONE_ELIGIBILITY` on account of that posture change
- no such event reaches DAS
- `csp_zone_eligibility.suspension_cause` records no new `ENFORCEMENT_POSTURE` or `RESTRICTION_TAPER` row

**E2E Checks**:
- [ ] ⏸ GATED — blocked on the *Enforcement–Capacity interaction removal* (GAP-1) shipping first. The emitter is live today at `csp-capacity-coverage-service/…/InboundEventProcessingServiceImpl.java:199, 211, 233`.
- [ ] DB/CCS: `csp_zone_eligibility` WHERE csp_id=`<suspended_csp_id>` — assert no row with suspension_cause IN ('ENFORCEMENT_POSTURE','RESTRICTION_TAPER') created after the posture event [evidence: csp_zone_eligibility]
- [ ] Log: Datadog — service:csp-demand-allocation-service keyword "Processing CSP_ZONE_ELIGIBILITY" must NOT appear for `<suspended_csp_id>` in the posture-event window [evidence: service:csp-demand-allocation-service]

**Unit Tests**:
- ⚠️ None possible from DAS — this is a CCS-side assertion. Tracked as GAP-1; requires a sibling plan in `csp-capacity-coverage-service`.

---

### AC-GRD-3 · G3 · R3
**Title**: Eligibility folds, never latches — a re-authorize heals the band
**Given**: a CSP zone at `zone_eligible=false`, `exposure_band=INELIGIBLE_CAPACITY`
**When**: `CSP_ZONE_ELIGIBILITY{AUTHORIZED}` arrives
**Then**:
- `csp_zone_exposures.zone_eligible = true`
- `exposure_band` re-derives to its current-signal value — it heals, with no one-way latch
- `version` is incremented exactly once

**E2E Checks**:
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<clean_csp_id>` AND zone_id=`<blocked_zone_id>` — record exposure_band and version BEFORE [evidence: csp_zone_exposures]
- [ ] HTTP: POST `/events/csp-zone-eligibility` with `{status: "AUTHORIZED"}` → expect HTTP 200 [evidence: /events/csp-zone-eligibility]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<clean_csp_id>` AND zone_id=`<blocked_zone_id>` — assert zone_eligible=true AND exposure_band NOT LIKE 'INELIGIBLE%' [evidence: csp_zone_exposures]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<clean_csp_id>` AND zone_id=`<blocked_zone_id>` — assert version = version_before + 1 [evidence: csp_zone_exposures]
- [ ] Log: Datadog — service:csp-demand-allocation-service keyword "Exposure band change (zone-eligibility)" must appear [evidence: service:csp-demand-allocation-service]

**Unit Tests**:
- TC-04 — `QualityVerdictExposureServiceTest$BandDerivation#reAuthorisingAZoneRestoresIt` (G3 · R3) — already passing
- TC-05 — `QualityVerdictExposureServiceTest$BandDerivation#reAuthorisingRespectsOtherBlocks` (G3) — already passing

---

### AC-ELG-1 · R3 · T1
**Title**: A clean CSP re-authorized returns to full exposure
**Given**: a clean CSP (`enforcement_posture=ACTIVE`, `exit_state=S0`, `sla_state=COMPLIANT`, `consecutive_compliant_cycles >= 3`) at `zone_eligible=false`, `exposure_band=INELIGIBLE_CAPACITY`
**When**: `CSP_ZONE_ELIGIBILITY{AUTHORIZED}` is processed
**Then**:
- `zone_eligible = true`
- `exposure_band = ELIGIBLE_FULL`

> ⚠️ **GAP-5 / Open Question.** The AC as written omits the cycle count. `deriveExposureBandFromQuality` (`ExposureServiceImpl.java:313`) yields `ELIGIBLE_FULL` only at `consecutive_compliant_cycles >= P42` (3 in prod); below that it yields `ELIGIBLE_REDUCED`, because the pre-state band is `INELIGIBLE_CAPACITY` and not `ELIGIBLE_FULL`. Confirm with the PM before scoring this AC.

**E2E Checks**:
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<clean_csp_id>` AND zone_id=`<blocked_zone_id>` — confirm the Given: enforcement_posture='ACTIVE', exit_state='S0', sla_state='COMPLIANT', consecutive_compliant_cycles>=3, zone_eligible=false, exposure_band='INELIGIBLE_CAPACITY' [evidence: csp_zone_exposures]
- [ ] HTTP: POST `/events/csp-zone-eligibility` with `{status: "AUTHORIZED"}` → expect HTTP 200 [evidence: /events/csp-zone-eligibility]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<clean_csp_id>` AND zone_id=`<blocked_zone_id>` — assert zone_eligible=true [evidence: csp_zone_exposures]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<clean_csp_id>` AND zone_id=`<blocked_zone_id>` — assert exposure_band='ELIGIBLE_FULL' [evidence: csp_zone_exposures]

**Unit Tests**:
- TC-06 — `QualityVerdictExposureServiceTest$BandDerivation#authorisingACleanZoneReturnsItToFullExposure` (R3 · T1)

---

### AC-ELG-2 · R3 · T2
**Title**: A REVOKE on an exiting CSP folds to its true ground, not a mislabelled capacity block
**Given**: a CSP with `exit_state != S0` holding an eligible zone
**When**: `CSP_ZONE_ELIGIBILITY{REVOKED}` (exit S6 REVOKE) is processed
**Then**:
- `zone_eligible = false`
- `exposure_band = INELIGIBLE_EXIT` — the true ground, reached via the fold
- **not** `INELIGIBLE_CAPACITY`

**E2E Checks**:
- [ ] ⏸ GATED — blocked on the exit-revoke dead-literal fix (GAP-2). CCS gates the revoke on `"COMPLETED"`/`"TERMINATED"` (`InboundEventProcessingServiceImpl.java:274`) but `csp-exit-service` emits `S0…S6` (`ExitServiceImpl.java:722`), so `{REVOKED}` never reaches the edge in a real exit.
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<exiting_csp_id>` AND zone_id=`<exiting_csp_zone_id>` — confirm exit_state != 'S0' [evidence: csp_zone_exposures]
- [ ] HTTP: POST `/events/csp-zone-eligibility` with `{status: "REVOKED"}` → expect HTTP 200 [evidence: /events/csp-zone-eligibility]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<exiting_csp_id>` AND zone_id=`<exiting_csp_zone_id>` — assert zone_eligible=false [evidence: csp_zone_exposures]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<exiting_csp_id>` AND zone_id=`<exiting_csp_zone_id>` — assert exposure_band='INELIGIBLE_EXIT' [evidence: csp_zone_exposures]

**Unit Tests**:
- TC-07 — `QualityVerdictExposureServiceTest$BandDerivation#revokingOnAnExitingCspFoldsToExitNotCapacity` (R3 · T2)
- TC-08 — `ExposureBandTest#exitOutranksCapacityInRestrictiveness` (T2 ordering)

---

### AC-REG-1 · Boundary · R1
**Title**: The seed bulk path still sets zone_eligible exactly as today
**Given**: the CCS seed bulk path (`DemandAllocationAdapter`)
**When**: a CSP is seeded `AUTHORIZED` across its zones
**Then**:
- DAS `/events/csp-zone-eligibility/bulk` sets `zone_eligible = true` for every entry
- a single failing entry does not abort the rest of the batch
- an already-processed `event_id` is counted as ok, not re-applied

**E2E Checks**:
- [ ] HTTP: POST `/events/csp-zone-eligibility/bulk` with 3 entries, one naming an unknown CSP → expect HTTP 200 [evidence: /events/csp-zone-eligibility/bulk]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<seeded_csp_id>` — assert zone_eligible=true on every seeded zone [evidence: csp_zone_exposures]
- [ ] DB: `csp_zone_exposures` WHERE csp_id='unknown' — assert no row was created [evidence: csp_zone_exposures]
- [ ] Log: Datadog — service:csp-demand-allocation-service keyword "CSP_ZONE_ELIGIBILITY_BULK done ok=" must appear [evidence: service:csp-demand-allocation-service]

**Unit Tests**:
- TC-09 — `CspZoneEligibilityBulkHandlerTest#everyEntryIsApplied` (AC-REG-1)
- TC-10 — `CspZoneEligibilityBulkHandlerTest#oneFailingEntryDoesNotAbortTheBatch` (GUARD-03)
- TC-11 — `CspZoneEligibilityBulkHandlerTest#alreadyProcessedEntryCountsAsOk` (GUARD-01)

---

### AC-REG-2 · Boundary · R1
**Title**: The subscription and handler wiring is present and unchanged
**Given**: the DAS `CSP_ZONE_ELIGIBILITY` subscription and handler
**When**: the platform runs post-change
**Then**:
- the subscription is registered for event type `CSP_ZONE_ELIGIBILITY` at `/events/csp-zone-eligibility`
- both the single and bulk endpoints respond
- only the band derivation inside `updateZoneEligibility` changed — no wiring did

**E2E Checks**:
- [ ] HTTP: GET `/public/health` → expect HTTP 200 and body exactly "service is up and running" [evidence: /public/health]
- [ ] DB/registry: `subscriptions` WHERE event_type='CSP_ZONE_ELIGIBILITY' AND subscriber='csp-demand-allocation-service' — assert 1 active row pointing at /events/csp-zone-eligibility [evidence: csp_routing_registry_service.subscriptions]
- [ ] HTTP: POST `/events/csp-zone-eligibility` with a valid payload → expect HTTP 200, not 404/405 [evidence: /events/csp-zone-eligibility]
- [ ] HTTP: POST `/events/csp-zone-eligibility/bulk` with a valid payload → expect HTTP 200, not 404/405 [evidence: /events/csp-zone-eligibility/bulk]

**Unit Tests**:
- TC-12 — `CspZoneEligibilitySubscriptionWiringTest#subscriptionIsWiredToTheEventEndpoint` (Boundary · R1)

---

### AC-BF-1 · Backfill
**Title**: The DAS backfill restores the pairs the CCS backfill re-authorized, and only those
**Given**: the (CSP, zone) pairs restored to `AUTHORIZED` by the Enforcement–Capacity interaction removal's CCS backfill
**When**: this work's DAS backfill runs
**Then**:
- `csp_zone_exposures.zone_eligible = true` for those pairs
- `exposure_band` recomputes to an ELIGIBLE band
- pairs whose CSP is enforcement-`SUSPENDED`/`TERMINATED` or exit-`REVOKED` keep `zone_eligible = false`
- no row becomes more restrictive than it was

**E2E Checks**:
- [ ] ⏸ GATED — blocked on GAP-1's CCS backfill producing the bounded `(csp_id, zone_id)` pair list. Without it there is no scope to run against (GAP-6).
- [ ] DB: `csp_zone_exposures` — snapshot exposure_band, zone_eligible, version for every pair in scope BEFORE the run [evidence: csp_zone_exposures]
- [ ] DB: assertion A1 — no row whose band was INELIGIBLE_ENFORCEMENT or INELIGIBLE_EXIT changed band (never-loosen) [evidence: csp_zone_exposures]
- [ ] DB: assertion A2 — no row had sla_state or consecutive_compliant_cycles changed (quality verdict untouched) [evidence: csp_zone_exposures]
- [ ] DB: assertion A3 — no row left with zone_eligible=false AND exposure_band <> 'INELIGIBLE_CAPACITY' (band/flag consistent) [evidence: csp_zone_exposures]
- [ ] DB: assertion A4 — no row became more restrictive by the restrictiveness ladder (no regression) [evidence: csp_zone_exposures]
- [ ] DB: `csp_zone_exposures` WHERE csp_id=`<suspended_csp_id>` — assert zone_eligible=false is preserved [evidence: csp_zone_exposures]
- [ ] DB: cross-check against CCS `csp_zone_eligibility` — every pair now AUTHORIZED in CCS has zone_eligible=true in DAS [evidence: csp_zone_eligibility]

**Unit Tests**:
- ⚠️ None — the backfill is a reviewed SQL script with in-script `DO $$` assertions (A1–A4), following `docs/migrations/2026-08-28-restriction-taper-stranded/02_das_restore_exposure.sql`.
