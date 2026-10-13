# Terminology conflicts raised by the authors (for the owner)

Authors listed these instead of deciding. Each needs an owner ruling; then the ruling lands in the global
terminology files or the folder's terminology file, and the folders follow.

## netbox-recovery (6948d33)
- N1. The code uses "grace" for two CSP-side waits as well: the carry-fee wait (`IDLE_THRESHOLD_DAYS`, Asset Custody)
  and Payment Settlement OS's top-up deadline (`topup_grace_deadline`, 14 days). Written for now as "carry-fee grace"
  and "top-up grace deadline". Need names. (Same question as S2.)
- N2. Freeing the Netbox in customer-java (`RemoteClient.markDeviceFree`) calls `remote.i2e1.in`, not the legacy
  tickets service. System Terminology §3's Netbox remote service row names only the booking service as a caller.
- N3. customer-java has two pickup-day defaults: 15 (`Constants`) and 21 (`PlanConstants`). The grace period ruling
  says 15.
- N4. UAF's `homefeed.py` has a `NETBOX_PICKUP` family; the folder never mentions UAF. (Content gap, not a word.)

## service-task-to-resolution (f3113eb)
- S1. The code names it Connection *Validation* Service; the ruling says Connection Verification Service. Ruling followed.
- S2. TAS's `OVERDUE_GRACE_HOURS` written as "overdue margin"; Asset Custody's carry-fee wait as "idle threshold".
  Placeholders; netbox-recovery says "carry-fee grace" for the same wait. Need one name each.
- S3. Operational Terminology defines the IVR PIN as the customer's PIN, but the IVR service holds a pair per restore
  task (customer side and CSP side). Used "IVR PIN" for both.
- S4. The legacy tickets service's active successor (`ticket-service-java`) has no canonical name; kept under the
  folder's Proposed terms as "newer record service".
- S5. Service-failure compensation is counted in hours, not days. TERMINOLOGY-TEMPLATE's example ("extra internet
  days, never for service-failure compensation") contradicts v0.6. Folder now says "entitlement extension, given as
  extra internet hours". Fix the template example.
- S6. "Legacy rating service" (step 7, builder notes) isn't in System Terminology §9. Left unchanged.

## recharge-to-isp-renewal (7a51421)
- R1. "Legacy incentive service" and "legacy ISP integration service" aren't in System Terminology §9. Names kept.
  (Same kind of gap as S6.)
- R2. Is the 14-day free first plan for groups I, I1 and I3 the Acquisition Offer? Written as extra internet days.
- R3. The customer backend's `GRACE` status is meant to mark the grace period but never ends in code (written as such).
- R4. Renamed without a ruling: "welcome coupon" → "migration coupon" (the code calls `assignMigrationCoupon`;
  the free-trial carousel for the PayG move). Confirm the name.
- R5. The step file is still `steps/05-expiry-grace-lapse.md`; renaming it means updating every link. Leave or rename?
