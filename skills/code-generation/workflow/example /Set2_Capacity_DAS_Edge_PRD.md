# Capacity–Demand-and-Allocation: the eligibility edge after enforcement decoupling

| | | | |
|---|---|---|---|
| **Owner** — Dhruv Mathur (PM) | **Reviewer** — Devender | **Status** — Draft | **Sign-off** — Pending |
| **Version** — v1.0 · 28 Aug 2026 | **Consulted — Capacity & Coverage OS** — Dhruv Mathur | **Consulted — Demand & Allocation OS** — Dhruv Mathur | **Boundary** — Capacity ↔ DAS only |

> **Scope of this document.** Source of truth for the `CSP_ZONE_ELIGIBILITY` edge from the **Capacity and Coverage OS service** (CCS) to the **Demand and Allocation OS service** (DAS) — specifically, what it carries **after** the Enforcement–Capacity interaction removal removes the enforcement-driven emitter. Covers only the Capacity↔DAS boundary. The CCS-side enforcement removal is the Enforcement–Capacity interaction removal; the DAS-side enforcement band mapping is the Enforcement–DAS RESTRICTED-handling change.
>
> **Key fact:** DAS never branched on the *cause* of a `CSP_ZONE_ELIGIBILITY` event — it only reads `isEligible()` (status == AUTHORIZED). So when the Enforcement–Capacity interaction removal removes the enforcement emitter, the enforcement-driven edge **disappears at source**; there is **nothing to remove on the DAS side**. This document documents that the edge **stays** for the legitimate emitters and that the one DAS-side change (two-way `updateZoneEligibility`, from the Enforcement–DAS RESTRICTED-handling change) keeps it correct.
>
> **Behaviour-status tag.** **✅ CURRENT** = implemented today; **🔷 CHANGED** = altered here.
>
> **Data surfaces:** CCS `csp_zone_eligibility.status` (emitter side) → DAS `csp_zone_exposures.zone_eligible`, `.exposure_band` (consumer side).

---

## 1. Objective & Guardrails

**Objective.** The `CSP_ZONE_ELIGIBILITY` edge from CCS to DAS carries only **structural** eligibility signals — grant, custody-confirm, exit-revoke, seed — and DAS applies each to `zone_eligible` and re-folds the band. After the Enforcement–Capacity interaction removal, no enforcement-driven eligibility event crosses this edge.

**Boundary.** Documents the CCS→DAS eligibility edge after the Enforcement–Capacity interaction removal. It does **not** re-specify the CCS emitters (the Enforcement–Capacity interaction removal owns which emitters exist) or the DAS enforcement band mapping (the Enforcement–DAS RESTRICTED-handling change). The one DAS-side behavioural change — making `updateZoneEligibility` two-way — is the two-way updateZoneEligibility change (specified in the Enforcement–DAS RESTRICTED-handling change spec) and **referenced** here; this work explains *why* that change keeps the edge correct once enforcement no longer drives it.

### Guardrails

| ID | Guardrail | One line | Anchors |
|---|---|---|---|
| G1 | **Edge stays for structural signals** | DAS keeps subscribing to `CSP_ZONE_ELIGIBILITY`; the edge serves grant (PENDING), custody (AUTHORIZED), exit (REVOKED via the Exit→Capacity REVOKE fix, filed as a separate bug report, BUG-exit-revoke-dead-literal.md), and seed. | R1 · AC-GRD-1 |
| G2 | **No enforcement signal on the edge** | After the Enforcement–Capacity interaction removal, no `CSP_ZONE_ELIGIBILITY` event is emitted on account of enforcement posture; the edge carries only structural causes. | R2 · AC-GRD-2 |
| G3 | **Eligibility folds, never latches** | On any `CSP_ZONE_ELIGIBILITY`, DAS sets `zone_eligible` and re-derives `exposure_band` from current signals — no one-way latch. | R3 · AC-GRD-3 |

---

## 2. User Stories & Rules

| ID | Story | MUST | MUST NOT | Tag |
|---|---|---|---|---|
| R1 | As the **Demand and Allocation OS service**, I keep consuming `CSP_ZONE_ELIGIBILITY` for structural eligibility. | Retain the subscription, endpoint (single + bulk), handler, and `updateZoneEligibility` — they serve grant/custody/exit/seed. | Remove the DAS `CSP_ZONE_ELIGIBILITY` subscription or handler (it is not enforcement-specific). | ✅ CURRENT |
| R2 | As the **Capacity and Coverage OS service**, I emit `CSP_ZONE_ELIGIBILITY` only for structural reasons. | After the Enforcement–Capacity interaction removal, emit only on grant (PENDING), custody auto-authorize (AUTHORIZED), exit REVOKE (REVOKED, from the separately-filed Exit→Capacity REVOKE bug fix); seed notifies DAS via the bulk adapter. | Emit `CSP_ZONE_ELIGIBILITY` on account of an enforcement posture. | 🔷 CHANGED *(via the Enforcement–Capacity interaction removal)* |
| R3 | As the **Demand and Allocation OS service**, when I apply a `CSP_ZONE_ELIGIBILITY`, I re-fold the band, not latch it. | On each event set `csp_zone_exposures.zone_eligible` and recompute `exposure_band = most-restrictive(current signals)`; a re-authorize heals the band, a REVOKE labels the block by its true ground. | Hard-set `exposure_band = INELIGIBLE_CAPACITY` on `!eligible`, or leave the band stale on re-authorize. | 🔷 CHANGED *(edit owned by the Enforcement–DAS RESTRICTED-handling change)* |

---

## 3. System Behaviour

### 3a. The edge, after the Enforcement–Capacity interaction removal

```mermaid
flowchart TD
    G["grant → PENDING"] --> EMIT["CCS emits CSP_ZONE_ELIGIBILITY"]
    CU["custody confirm → AUTHORIZED"] --> EMIT
    EX["exit S6 → REVOKED (Exit→Capacity REVOKE fix)"] --> EMIT
    SEED["seed → AUTHORIZED (bulk adapter, not outbox)"] --> DASBULK["DAS /events/csp-zone-eligibility/bulk"]
    EMIT --> DAS["DAS handleCspZoneEligibility → updateZoneEligibility"]
    DASBULK --> DAS
    ENF["enforcement posture"] -. "removed by the Enforcement–Capacity interaction removal — no longer an emitter" .-> EMIT
    DAS --> Z["zone_eligible set; exposure_band re-folded (two-way updateZoneEligibility change)"]
```

### 3b. State transition table — canon (DAS reaction to the edge)

Lifecycle of the capacity contribution to a **per-(CSP, zone) `csp_zone_exposures` row**.

| ID | From | Trigger (`CSP_ZONE_ELIGIBILITY` status) | To | Side-effects (table.column) | Tag |
|---|---|---|---|---|---|
| T1 | any band, `zone_eligible`=false | AUTHORIZED (grant/custody/exit-reentry/seed) | `zone_eligible`=true; band re-folded | `csp_zone_exposures.zone_eligible` ← true; `.exposure_band` re-derived — capacity contribution drops; band heals if no other block. | 🔷 CHANGED *(two-way updateZoneEligibility change)* |
| T2 | any band | SUSPENDED / REVOKED (structural / exit) | `zone_eligible`=false; band re-folded | `csp_zone_exposures.zone_eligible` ← false; `.exposure_band` re-derived — a REVOKE folds to INELIGIBLE_EXIT (its true ground), not a mislabelled INELIGIBLE_CAPACITY. | 🔷 CHANGED *(two-way updateZoneEligibility change)* |

**No enforcement branch exists in DAS.** DAS applies `isEligible()` uniformly regardless of emitter; there was never an enforcement-specific code path here to remove. The Enforcement–Capacity interaction removal removing the enforcement *emitter* is what takes enforcement off this edge.

---

## 4. Configurability

_None._ This work removes no parameter and adds none.

---

## 5. Acceptance Criteria

### GRD — Guardrails

| AC | Given / When / Then | Verifies | Status | Tag |
|---|---|---|---|---|
| AC-GRD-1 | **Given** DAS post-change, **When** a grant emits `CSP_ZONE_ELIGIBILITY{PENDING}` and a custody-confirm emits `{AUTHORIZED}`, **Then** DAS still processes both via `handleCspZoneEligibility → updateZoneEligibility`, setting `csp_zone_exposures.zone_eligible` accordingly. | G1 · R1 | Settled | ✅ CURRENT |
| AC-GRD-2 | **Given** the platform after the Enforcement–Capacity interaction removal, **When** an enforcement posture change occurs, **Then** CCS emits **no** `CSP_ZONE_ELIGIBILITY` for it, so no such event reaches DAS. | G2 · R2 | Settled | 🔷 CHANGED |
| AC-GRD-3 | **Given** a CSP zone at `zone_eligible=false`, `exposure_band=INELIGIBLE_CAPACITY`, **When** `CSP_ZONE_ELIGIBILITY{AUTHORIZED}` arrives, **Then** `csp_zone_exposures.zone_eligible=true` and `exposure_band` re-derives to its current-signal value (heals, no latch). | G3 · R3 | Settled | 🔷 CHANGED |

### ELG — Edge behaviour (T1, T2)

| AC | Given / When / Then | Verifies | Status | Tag |
|---|---|---|---|---|
| AC-ELG-1 | **Given** a clean CSP (`enforcement_posture=ACTIVE`, `exit_state=S0`, `sla_state=COMPLIANT`) at `zone_eligible=false`, `exposure_band=INELIGIBLE_CAPACITY`, **When** `{AUTHORIZED}` is processed, **Then** `zone_eligible=true`, `exposure_band=ELIGIBLE_FULL`. | R3 · T1 | Settled | 🔷 CHANGED |
| AC-ELG-2 | **Given** a CSP with `exit_state != S0`, **When** `{REVOKED}` (exit S6 REVOKE, from the separately-filed Exit→Capacity REVOKE bug fix) is processed, **Then** `zone_eligible=false`, `exposure_band=INELIGIBLE_EXIT` (true ground via fold), not INELIGIBLE_CAPACITY. | R3 · T2 | Settled | 🔷 CHANGED |

### REG — Regression (Boundary)

| AC | Given / When / Then | Verifies | Status | Tag |
|---|---|---|---|---|
| AC-REG-1 | **Given** the seed bulk path, **When** a CSP is seeded AUTHORIZED, **Then** DAS's `/events/csp-zone-eligibility/bulk` still sets `zone_eligible=true` exactly as today. | Boundary · R1 | Settled | ✅ CURRENT |
| AC-REG-2 | **Given** the DAS `CSP_ZONE_ELIGIBILITY` subscription and handler, **When** the platform runs post-change, **Then** they are present and unchanged in wiring (only the band-derivation inside `updateZoneEligibility` changed, per the Enforcement–DAS RESTRICTED-handling change). | Boundary · R1 | Settled | ✅ CURRENT |

### BACKFILL

| AC | Given / When / Then | Verifies | Status | Tag |
|---|---|---|---|---|
| AC-BF-1 | **Given** the (CSP, zone) pairs restored to AUTHORIZED by the Enforcement–Capacity interaction removal's CCS backfill, **When** this work's DAS backfill runs, **Then** `csp_zone_exposures.zone_eligible=true` for those pairs and `exposure_band` recomputes to an ELIGIBLE band; pairs whose CSP is enforcement-SUSPENDED/TERMINATED or exit-REVOKED keep `zone_eligible=false`. | Backfill | Settled | 🔷 CHANGED |

---

## 6. Glossary

| Term | Meaning | Owner |
|---|---|---|
| CSP_ZONE_ELIGIBILITY (edge) | The event CCS emits to DAS on a `csp_zone_eligibility.status` change; DAS maps `isEligible() = (status==AUTHORIZED)` onto `csp_zone_exposures.zone_eligible`. After the Enforcement–Capacity interaction removal it carries only structural causes (grant/custody/exit/seed). | Capacity → Demand and Allocation |
| zone_eligible | **Canonical:** the DAS boolean capacity flag `csp_zone_exposures.zone_eligible`, set from the edge. Feeds the capacity contribution to `exposure_band`. | Demand and Allocation OS service |
| Two-way `updateZoneEligibility` | The DAS method that applies the edge. Made two-way (re-fold, not latch) by the two-way updateZoneEligibility change (specified in the Enforcement–DAS RESTRICTED-handling change spec); referenced here as the reason the edge stays correct without enforcement driving it. | Demand and Allocation OS service |

---

## 7. Notes for System Capabilities

| Capability | Needed by |
|---|---|
| DAS consumes `CSP_ZONE_ELIGIBILITY` for structural eligibility (grant/custody/exit/seed) and applies it to `zone_eligible`, re-folding the band. | T1 · T2 · R1 · R3 · G1 · G3 |
| After the Enforcement–Capacity interaction removal, no enforcement-driven `CSP_ZONE_ELIGIBILITY` crosses the edge. | R2 · G2 |

---

## Overrides

| Rule overridden | What was done instead | Rationale | Approved by |
|---|---|---|---|
| Template behaviour-status column | Added ✅ CURRENT / 🔷 CHANGED tags | PM required changed behaviour tagged distinctly. | Dhruv Mathur (PM) |
| Template §1 metrics / §4 screens / §6 measurement | Removed | System-correctness contract; no screen; correctness in ACs. | Dhruv Mathur (PM) |
| Cross-set edit ownership | The two-way `updateZoneEligibility` edit is specified in the Enforcement–DAS RESTRICTED-handling change spec, only referenced here | Avoids two documents prescribing the same code line; this document documents the edge, the Enforcement–DAS RESTRICTED-handling change owns the DAS band-derivation code. | Dhruv Mathur (PM) |
