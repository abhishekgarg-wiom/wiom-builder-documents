# Feature Plan: capacity-das-eligibility-edge

> **Created:** 2026-09-02
> **Source OS(es):** `/Users/Lenovo/Downloads/Set2_Capacity_DAS_Edge_PRD.md`

## Overview

Documents the `CSP_ZONE_ELIGIBILITY` edge from the Capacity & Coverage OS service (CCS) to the Demand & Allocation OS service (DAS) after the enforcement-driven emitter is removed on the CCS side. The edge keeps carrying only **structural** eligibility signals — grant (PENDING), custody auto-authorize (AUTHORIZED), exit REVOKE (REVOKED), and seed (bulk adapter) — and DAS applies each to `csp_zone_exposures.zone_eligible` and re-folds `exposure_band` from the full state rather than latching a capacity block.

The DAS-side behavioural change (two-way `updateZoneEligibility`) is already implemented in commit `536c3dfec`. This feature therefore delivers **test coverage on the edge plus the DAS-side backfill** — no production Java.

---

## Services in this Feature

| Service | Plan file | Status |
|---------|-----------|--------|
| csp-demand-allocation-service | [capacity-das-eligibility-edge-plan.md](../../../services/csp-demand-allocation-service/docs/plans/capacity-das-eligibility-edge-plan.md) | ⬜ Planned |

---

## Implementation Order

> Listed in dependency order — implement services that emit events before the services that consume them.

1. csp-demand-allocation-service — `services/csp-demand-allocation-service/docs/plans/capacity-das-eligibility-edge-plan.md`

---

## Sibling plans required (🔴 Critical gaps from §14)

These are **not** part of this feature plan, but two of its acceptance criteria cannot pass until they ship. Both belong to services this spec explicitly does not own.

| Gap | Owning service | Work needed | Blocks |
|---|---|---|---|
| GAP-1 | `csp-capacity-coverage-service` | *Enforcement–Capacity interaction removal* — remove the enforcement-driven `CSP_ZONE_ELIGIBILITY` emitter (`InboundEventProcessingServiceImpl.java:199, 211, 233`) and produce the backfill pair list | AC-GRD-2, and the input to AC-BF-1 |
| GAP-2 | `csp-capacity-coverage-service` | Exit-revoke dead-literal fix — the revoke is gated on `"COMPLETED"`/`"TERMINATED"` but exit emits `S0…S6` | AC-ELG-2 end-to-end (its unit test still lands in the DAS plan) |

---

## Cross-Feature Dependencies

| This feature consumes | From feature |
|-----------------------|--------------|
| `CSP_ZONE_ELIGIBILITY` (structural causes only) | Enforcement–Capacity interaction removal (CCS) |
| Band-derivation semantics inside `updateZoneEligibility` | Enforcement–DAS RESTRICTED-handling change (already landed as `536c3dfec`) |
| `(csp_id, zone_id)` pair list for the DAS backfill | Enforcement–Capacity interaction removal's CCS backfill |

---

## QA Test Cases

[capacity-das-eligibility-edge-test-cases.md](./capacity-das-eligibility-edge-test-cases.md) — acceptance criteria for `/dev:run-test`
