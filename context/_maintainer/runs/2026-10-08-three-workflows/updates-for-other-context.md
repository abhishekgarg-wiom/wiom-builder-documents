# Updates owed to other context files

A running log, added to as the run finds them. Folded into `context/_maintainer/NEXT-STEPS.md` at the end. Each row:
what to change, in which file, why, and the evidence.

## Global context (`context/00-global-context/`)

| # | File | Change | Why / evidence | Found |
|---|---|---|---|---|
| G1 | Wiom-System-Terminology.md | Name the system behind the CSP app's `isp/api/v1|v2/*` calls (renewal trigger, pending claims, portal exists) | No route or controller for them in csp-os-yaml `main`; the backend is unknown (repo scout, 2026-10-08) | phase 0 |
| G2 | Wiom-Operational-Terminology.md | Rule on undefined terms used across these workflows: "Welcome Internet" (is it the Welcome offer?), "Happy Code", "candidate", "commission", the two G1 checks vs the inventory's two serviceability checks, the Confirm stage vs slot confirmed | Scoping report, 2026-10-08 | phase 0 |
| G3 | Wiom-Operational-Terminology.md | "First ping" row says plan validity starts on first ping; code starts the plan when the activation call runs, and no first-ping logic was found | recharge scout (CJ `InternetActivationService.java:252-256`) | phase 1 |
| G4 | Wiom-Operational-Terminology.md | Two different "grace" periods exist in code (customer-java's pickup grace before day 15; Customer Access's 1-day grace window); the Grace period row describes one | recharge scout | phase 1 |
| G5 | Wiom-System-Terminology.md | No owner named for service tasks moved to the "PLATFORM" executor (Wiom Ops team or Wiom CX team?) | service scout (`EscalationServiceImpl.java:369`) | phase 1 |
| G6 | Wiom-System-Terminology.md | Name `payment-old-service` (customer recharge payments, `api/AddOnPayment/CreateTransaction`) and `ticket-service-java` (calls Support Resolution OS events); neither is in the platform map's snapshot | recharge and service scouts | phase 1 |

| G7 | Wiom-System-Terminology.md | Lists the chat intent classifier as dormant; the booking service calls it for every customer chat message today | service author | phase 2 |
| G8 | Wiom-System-Terminology.md | Name "CVS" (the connection check Support Resolution OS calls on Resolve) | service author | phase 2 |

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
| I4 | service-task-to-resolution ↔ netbox-recovery | Netbox swap shares custody; a swap commit puts the old Netbox in RETRIEVAL_PENDING | Netbox custody | netbox §8; service scout |
| I5 | booking-to-install → recharge-to-isp-renewal | The first plan is created through the ordinary recharge path (`firstRecharge=true`); its days depend on the booking group | Plan (customer-java); Renewal Validator install seed | booking and recharge scouts |
| I6 | recharge-to-isp-renewal ↔ netbox-recovery | Every plan creation runs `closeSecurityDeposit`; netbox-recovery documents Customer status and Customer access lifecycles that recharge also moves | Customer status (`wgStatus`); Customer access | recharge scout |
| I7 | service-task-to-resolution ↔ recharge-to-isp-renewal | Gate A sends customers without an active plan to recharge; RECHARGE_EXPIRED subtypes; blocked-by-supply borders on service tasks | Plan; Customer access | service and recharge scouts |
| I9 | service-task-to-resolution ↔ netbox-recovery | The Connection lifecycle's transition triggers differ between the two folders (deactivation complete; custody reconfirm): one folder is wrong. Settle in the cross-folder check (phase 5). | Connection | service checker |
| I10 | recharge-to-isp-renewal ↔ booking-to-install (and earnings) | One Compensation OS defect seen from two folders: each base payout is credited in full and the CSP's negative correction balance is moved toward zero without being deducted (`CompensationEventProcessingServiceImpl.java:100-121,177`; orchestrator confirmed). booking has it as ISS-BOOKING-16; recharge to add. Interdependence context should hold it once. | Entitlement ledger; correction balance (Compensation OS) | recharge checker |
| I11 | booking-to-install → recharge-to-isp-renewal | The first plan's confirmation is sent at the speed-test step, before the Handshake creates the access record, so it is dropped and the access record starts BLOCKED. booking ISS-BOOKING-54 and recharge ISS-RECHARGE-12 now match (Critical, confirmed in code). One fact, two folders: keep wording identical. | Customer access; plan | booking and recharge checkers |
| I12 | booking-to-install → recharge-to-isp-renewal | The install payout waits on the CSP's ISP-renewal photo proof (install verification), reviewed only for enabled CSPs and with no timeout; recharge owns the record, booking links to it | Install verification; proof review (recharge automation) | booking r2 grade |
| I8 | Shifting (no folder) shares the service task pipeline (task family SHIFTING) | — | Service task; TAS candidate | service scout |

## Platform map (`/Users/dmw/Claude/wiom-platform-map/`)

| # | Change | Evidence | Found |
|---|---|---|---|
| M1 | payments-service is described as an "empty scaffold" in one place; the repo entry describes real code | repo scout | phase 0 |
| M2 | csp-spr-service is in the deploy list and catalog but exists only on `origin/spr-qa`, not `main` | repo scout | phase 0 |
| M3 | The CSP app's production build runs from `master`; the map records `development` | `.github/workflows/release-build.yml` on development | phase 0 |
