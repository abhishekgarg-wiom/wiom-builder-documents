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

## booking-fee-to-address (624bce3)
- B1. Does the install date count among the "details" Booking Confirmed needs? The code treats sending the connection
  request as confirmation (`AddressService.java`, `onBookingConfirmed`), reading Booking status as the payment and
  never checking the date.
- B2. No stage-G2 serviceability check runs on the live path: the wrong-address check calls the stage-G1 form
  (`postBookingG1=false`); only an older call writes `isServiceableAtG2`. The global row says G1/G2 are stages.
- B3. Seven group-set names kept (for example "live J groups", "groups C to H"), each defined with its codes in the
  terminology file. Codes only, or keep the set names?
- B4. Are I3's first-plan extra internet days part of the Acquisition Offer? (Same question as R2.)
- B5. Code comments say I3's install date waits for the deposit payment; the folder says the deposit is paid on
  install day. Not changed (a fact question, not a word).

## address-to-install (36e1281)
- A1. The Technician App's full-screen overlay uses `FpnPayload`, but the global FPN row covers the CSP app only.
  Widen the FPN row to the Technician App?
- A2. "Legacy user registry" is the global name, but which registry serves `user-registry.i2e1.in` (.NET or the Java
  port) is unknown. (Add to UNKNOWNS.md.)
- A3. The "booking confirmed" message to the customer may now match Booking Confirmed; settle with B1.
- A4. Are I and I1's 14 free days an entitlement extension (the Acquisition Offer)? Same question as R2 and B4.
- A5. Set names kept (customer-slot groups, slot-first groups, legacy groups), as B3.
- A6. "Welcome journey", "welcome-call" and the IVR slot-confirmation "handshake" are kept as they are (not the task
  completion handshake). Confirm.

## Questions shared across folders (one ruling each)
- **Other "grace" waits:** N1, S2 (carry-fee wait, top-up deadline, TAS overdue margin).
- **Free first-plan days for groups I, I1, I3 = Acquisition Offer?** R2, B4, A4.
- **Group-set names or codes only?** B3, A5.
- **Booking Confirmed needs the install date?** B1, A3.
- **Missing §9 legacy names:** S6, R1 (legacy rating, incentive, ISP integration services); S4 (the active successor
  to the legacy tickets service).

## Owner rulings, 2026-10-14

| Id | Ruling | Applied in |
|---|---|---|
| N1 | "Carry Fee Idle Days Threshold" and "Top Up Deadline" | Operational v0.7; folders |
| N2 | OK (the Netbox remote service has more callers) | System §3 row |
| N3 | Record as an issue: 15 is what is set, but it is a configurable parameter that may change by zone | Operational v0.7 (Grace period); netbox issue |
| N4 | Update the folder | netbox |
| S1 | Follow the ruling; note the code's name in the terminology file | System §3 row; service |
| S2 | Pending: the owner asked how TAS's overdue timer works first | — |
| S3 | IVR PIN for both | Operational v0.7 |
| S4 | OK | — |
| S5 | Fix the template example; "never for service-failure compensation" is wrong | TERMINOLOGY-TEMPLATE.md |
| S6, R1 | Add to System §9 Legacy systems | System v0.7 |
| R2, B4, A4 | Yes: the free first-plan days of I, I1 and I3 are the Acquisition Offer | Operational v0.7; folders |
| R3 | Owner asked for an explanation (no change yet) | — |
| R4 | "Migration coupon" is correct | Operational v0.7 (welcome coupon deprecated) |
| R5 | Rename the step file | `steps/05-expiry-grace-period-lapse.md` |
| B1 | Yes: the customer selects the date and enters the address before the connection request | Operational v0.7 (Booking Confirmed) |
| B2 | OK | — |
| B3, A5 | Orchestrator's recommendation: keep set names, each defined by its codes; name the code for one group's behaviour (letters enumerate flows for measurement) | folders |
| B5 | The deposit is paid on install day | booking-fee builder notes |
| A1 | Yes: FPN covers the Technician App | System v0.7 |
| A2 | OK | UNKNOWNS U10 |
| A3 | Settled: the "booking confirmed" message is meant to mark Booking Confirmed; sending it without a connection request is the divergence (ISS-BOOKING-70) | Operational v0.7; booking folders |
| A6 | Owner asked what the welcome journey and welcome call are (no change yet) | — |

## New questions from the rulings pass (2026-10-14)
- Q1 (from S2). Name for TAS's `OVERDUE_GRACE_HOURS` (margin past a restore task's deadline before it shows overdue;
  code default 0; a bare number in config is read as milliseconds). Proposed: "Overdue Buffer" (pairs with the
  urgent buffer) or "Overdue Margin".
- Q2 (from R3). Record the customer backend's never-ending grace status as an issue in recharge-to-isp-renewal?
- Q3 (from A6). Are "Welcome journey" (the day-3, 7, 25 customer-timeline events) and "Welcome call" (IVR's
  post-install call list) the canonical names, given "Welcome offer" was retired? Which team makes welcome calls?
- Q4 (recharge). Bookings with no group also get the free-plan-days message in code; the Acquisition Offer ruling
  covers only I, I1, I3. Do those days count too?
- Q5 (netbox). The CSP app's overdue banner counts a pickup only by its badge; with TAS's scheduler off in production
  config, overdue pickups never raise it, though the pickup group's line shows them overdue. Raise an issue?
- Q6 (booking). Booking Confirmed needs the date, but the code never checks it before the connection request: groups C
  to H get the request at the address save and the CSP proposes a date afterwards; J3, J4N, J4R, J5N, J5R can be sent
  with no date if the address came first. Record as an issue (booking-fee-to-address), or is the older-group flow an
  accepted exception?
- Q7 (U2). The CSP app's `isp/api` calls are probably an older version of the legacy ISP integration service, but
  unconfirmed (no gateway route matches). Kept in UNKNOWNS.md.

### Owner rulings on Q1–Q7, 2026-10-14

| Id | Ruling | Applied in |
|---|---|---|
| Q1 | "Overdue Time Buffer" | Operational v0.7; service |
| Q2 | Log the never-ending grace status as an issue | recharge |
| Q3 | Not canonical; "Welcome offer" stays retired. Whether the welcome call is in place is unknown | UNKNOWNS U11; address |
| Q4 | Yes: committed days are the Acquisition Offer, whatever the group | Operational v0.7; folders |
| Q5 | Don't assume which timers are on or off in production config: an implementation detail, not relevant, and not clearly apparent in source. Update the skill and remove such issues | Skill (TEMPLATE rule (4), WRITING-RULES, RUBRIC, SKILL, author prompt, lint PRODCONFIG); all folders |
| Q6 | Both are UX and design nuances of the different flows, subject to change; record them as such | Operational v0.7 (Booking Confirmed); booking folders |
| Q7 | OK | UNKNOWNS U2 |

## After part 3 (2026-10-14)
- Withdrawn as production configuration: ISS-NBREC-01 (timers in production), ISS-NBREC-127 (tax withholding on
  remote flags), ISS-SERVICE-11 (escalation timers). Restated from code: about 55 issues across the folders; one
  severity changed (ISS-INSTALL-59, High to Medium) and one raised (ISS-RECHARGE-29, Medium to High, Q2).
- A changed number: IVR slot-call tries are now the code default 6 (the config file's fallback), not the 4 the
  production profile set.
- Q8 (ruled 2026-10-14: production configuration, out of scope; applied). Network and gateway policy (can outside callers reach an endpoint): the service author deleted that
  unknown as production configuration; the netbox author kept it (ISS-NBREC-250). One ruling for both.
