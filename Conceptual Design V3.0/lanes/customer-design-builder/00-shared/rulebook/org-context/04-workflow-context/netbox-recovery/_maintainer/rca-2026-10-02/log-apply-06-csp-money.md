I applied all 10 verifier corrections to `/Users/dmw/Claude/wiom-builder-documents/context/02-workflow-context/netbox-recovery/stages/06-06-csp-money.md`, verifying each against the code at `/private/tmp/claude-502/-Users-dmw-Claude-wiom-platform-map/65116cbb-dd9d-4701-903d-60e465fbe631/scratchpad/src/` before writing it in (not only the one item flagged "wrong"). All corrections were code-supported — none were skipped. The file was then compressed to stay within the 3,000-word card budget (final: 2,997 words per `wc -w`).

**Code verification performed** (file:lines read for each):
- 3PL warehouse return ("wrong"): `csp-os-yaml/.../ACS/.../CustodyStateServiceImpl.java` (entity.setStatus→RETURNED at line ~419, DeviceRecoveryConfirmed still emitted) + `LiabilityDisposition.java` (fromReturnedByType: 3PL→LOST) — confirms state is RETURNED, only the closed episode's liability disposition is LOST.
- Hub mark-lost copy vs band-1 pricing: `wiom-hub/.../helper.ts:91-100`, `MarkLostDialog.tsx:115-118,218-222` vs `CustodyLossPricingCalculator.java:100-120`, `CompensationEventProcessingServiceImpl.java:1170-1198`.
- Manual-review "finance team" intent: `csp-payment-settlement-service/.../InboundEventProcessingServiceImpl.java:1130-1145,1285-1293` (REVERSAL_UNKNOWN_SETTLEMENT_SOURCE_NEEDS_FINANCE_REVIEW).
- Deposit-below-minimum consequences: `SdProvisioningServiceImpl.java:35-70`, `ReconciliationServiceImpl.java:300-320,538-558`.
- go-live/TDS actor: `ReconciliationServiceImpl.java:228-238`, `InboundEventProcessingServiceImpl.java:828-840`.
- Wallet carry-fee-overflow sweep before credit: `WalletServiceImpl.java:800-910` (settleCarryFeeOverflowFromCredit).
- CleverTap SD-variant routing dependency: `wiom-csp-app/.../HomeViewModel.kt:3490-3516`.
- ISS-NBREC-117 vs -192 split: `NOTIF/.../EventTranslator.java:280-296` plus evidence-base.md confirmation of ISS-NBREC-192.
- `deviceNonrecoveryChargePaise` field name + absence of a yml key: `CompensationParameters.java:25-35` + grep of `application*.yml`.

## Changelog

1. **§5 table + §3 Wiom Ops** — Added: Hub's mark-lost dialog/toast promise a manual review for an undated Netbox; the backend instead prices band 1 immediately with no review queue. Kept the "deliberate" label for the band-1 pricing itself, flagged the Hub-copy contradiction separately.
2. **§6 "Who handles" + §10 Inferred** — Reworded: manual-review dues are intended by code for Wiom's finance team (now `implemented`, not purely inferred); only *who actually does the work today* remains `inferred`.
3. **§6 Abuse openings** — Corrected: "costs nothing" overstated the abuse case. Now states the ₹200 itself is never collected but the CSP still fails the deposit gate, loses Netbox-ordering ability, and draws top-up requests and a breach event at grace expiry.
4. **§6 Conflicting updates** — Fixed the wrong claim: a 3PL warehouse return does **not** leave custody state LOST (it's RETURNED); only the closed episode's liability disposition is LOST.
5. **§4 parameter table + §7 Wiom Ops** — Corrected actor: go-live is set by Wiom Ops via direct database update (not Engineering); TDS flags are flipped by Wiom Ops after finance confirms (not Engineering).
6. **§2 step 2** — Added the missing fact: before the ₹50 payout reaches the wallet, any PENDING `CARRY_FEE_OVERFLOW` due is swept from it first (oldest-first); only the remainder is credited before liability auto-adjust runs.
7. **§3 Money moves** — Added an UNKNOWN qualifier: the deduction-breakdown push routing only works if the CleverTap campaign forwards the backend's page/type/batch keys; one campaign shipped without them, so today's state is unverified from code.
8. **§1 table** — Fixed terminology: `LOST` and `IDLE` were backticked at their first (defining) use only; removed the duplicate backticks at repeat uses (3→1 for LOST, 2→1 for IDLE).
9. **§4 parameter table** — Removed the Java field name `deviceNonrecoveryChargePaise` (no code reference allowed); replaced with "Path B flat charge" and noted no config key sets it.
10. **§3 "On recovery" + §9** — Split the citation: ISS-NBREC-117 now covers only the dropped pushes; the tap-stays-on-Home behavior is attributed to ISS-NBREC-192 (new entry added to the Issues list, since no `issues.md` exists yet in this folder to also update).

**Budget compliance**: after the additions pushed the card to 3,216 words, I compressed elsewhere in the same file (table phrasing, issue-list wording, filler articles) per the template's "budgets are hard" rule — final count 2,997 words, all facts preserved, no code references introduced, every new/changed claim carries a knowledge label.

**Not done (out of this task's scope, per the computed-task boundary):** no `issues.md` promotion beyond the one line I added to this card's own §9, no changes to other stage cards, and no plan file or skill update — those were mentioned in the broader user request but weren't part of this specific "apply verifier corrections to this file" instruction.