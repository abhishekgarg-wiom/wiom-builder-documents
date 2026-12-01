# Gaps and checks before relying on the map

**No app-code or runtime validation performed in this mapping pass.** Paired sources are corroborating descriptions, not independent proof. Existing source hazards are reported at source date; their current production incidence is not known here.

| Gap | Source evidence / affected edges | What closes it |
|---|---|---|
| No complete cross-workflow code validation | All H01–H09 | Relevant code revisions, producer/consumer contracts and scenario evidence for the proposed change, reviewed by the owning team |
| Booking fee versus install-day refund responsibility | Booking core §8 describes its cancel routine sending a failed-install deposit refund; install core §8 describes install-day refund ownership | Read both step-level paths and payment service code before changing them; distinguish conceptual workflow ownership from shared implementation, ask owner if policy remains ambiguous |
| Legacy payment service outside workflow snapshot | Booking/install/recharge core §9; H01–H03/H06 | Payment owner confirms idempotency and callbacks against actual code and records; do not infer from refund statuses |
| Customer pickup/refund bridge uncertain | Recovery core §1; H07/H09 | Trace customer-addressed recovery delivery and both pickup records, then verify refund event path |
| Exit, enforcement and reassignment have no counterpart workflow folder here | Recovery, install, service and recharge core §8 | Owner-backed source for each counterpart; check absent subscriptions and different exit modes rather than assume uniform cancellation |
| Earnings, Quality and settlement consumers not fully mapped | Install/recharge/service/recovery core §8 | Counterpart workflow evidence for payout, verdict cycle, remote flags and wallet/dues; preserve known source-side distinctions |
| Outage and service task relationship incomplete | Service core §8 | Outage owner/code and relevant consumers; a bulk compensation plan can affect recovery even without a service-task link |
| Inventory/warehouse, Wiom Net, shifting and acquisition coverage incomplete | Core §8 external rows retained in sources.json | Add source-backed counterpart descriptions and join them without inventing reciprocal links |
| Customer OS specification to implemented record mapping not established | Terminology §2.3 vs workflow implementation records | System owners validate intended/actual mapping; no automatic equivalence based on similar names |
| Source dates differ, live flags and message templates unknown | Core As of dates and §9 tables | Refresh relevant sources and check configuration/data through authorised access; source hashes only detect repo drift |

## Review using cross-workflow questions

A domain reviewer should follow the map for: (1) recharge during pickup, (2) cancellation after an accepted install, (3) Wiom Hub swap before later pickup, (4) missed ISP renewal while a restore task is open, (5) failed-install payment refund followed by plan-refund request. Expected result: relevant owners/records and reciprocal sources found, source uncertainty retained, no claim that a flag/default or diagram proves live delivery. This list is a validation plan, not passed tests.

Record source revision, links followed, missed dependencies, reviewer and evidence. Diagnose gaps before adding policy; update only the affected mapping after source/code review. Do not silently “fix” governance to match a reported implementation divergence. Mark a dependency code-validated only with the exact code evidence and scope; runtime verification is a separate claim.
