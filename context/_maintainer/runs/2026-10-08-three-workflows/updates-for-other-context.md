# Updates owed to other context files

A running log, added to as the run finds them. Folded into `context/_maintainer/NEXT-STEPS.md` at the end. Each row:
what to change, in which file, why, and the evidence.

## Global context (`context/00-global-context/`)

| # | File | Change | Why / evidence | Found |
|---|---|---|---|---|
| G1 | Wiom-System-Terminology.md | Name the system behind the CSP app's `isp/api/v1|v2/*` calls (renewal trigger, pending claims, portal exists) | No route or controller for them in csp-os-yaml `main`; the backend is unknown (repo scout, 2026-10-08) | phase 0 |
| G2 | Wiom-Operational-Terminology.md | Rule on undefined terms used across these workflows: "Welcome Internet" (is it the Welcome offer?), "Happy Code", "candidate", "commission", the two G1 checks vs the inventory's two serviceability checks, the Confirm stage vs slot confirmed | Scoping report, 2026-10-08 | phase 0 |

## Solution context (`context/01-solution-context/`)

| # | File | Change | Why / evidence | Found |
|---|---|---|---|---|

## Interdependence context (`context/03-interdependence-context/`)

Hand-offs and shared records between the four workflow folders (netbox-recovery and the three built here).

| # | Between | What crosses | Record and owner | Found |
|---|---|---|---|---|
| I1 | booking-to-install → recharge-to-isp-renewal | The first plan the install creates | Plan (customer backend) | owner ruling |
| I2 | recharge-to-isp-renewal → netbox-recovery | Lapse starts a pickup; a recharge rescues | Connection; customer security deposit order | owner ruling; netbox §8 |
| I3 | booking-to-install → netbox-recovery | The customer security deposit collected at install is the one netbox-recovery refunds; a new install's bind cancels a pickup | Customer security deposit order; Netbox custody | netbox §8 |
| I4 | service-task-to-resolution ↔ netbox-recovery | Netbox swap shares custody; the same connection, unlinked | Netbox custody | netbox §8 |

## Platform map (`/Users/dmw/Claude/wiom-platform-map/`)

| # | Change | Evidence | Found |
|---|---|---|---|
| M1 | payments-service is described as an "empty scaffold" in one place; the repo entry describes real code | repo scout | phase 0 |
| M2 | csp-spr-service is in the deploy list and catalog but exists only on `origin/spr-qa`, not `main` | repo scout | phase 0 |
| M3 | The CSP app's production build runs from `master`; the map records `development` | `.github/workflows/release-build.yml` on development | phase 0 |
