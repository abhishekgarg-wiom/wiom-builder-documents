# Round 1 grade: booking-fee-to-address (grader, 2026-10-10)

Rubric: current `skills/product/workflow-context/RUBRIC.md` (main verdict); the 2026-10-08 rubric (`ee14b87`) at the end.
Code: snapshots under `~/Claude/.workflow-context-runs/2026-10-08/src/`. Abbreviations: `BS/` =
`booking-service-java/src/main/java/com/wiom/`; `CL/` =
`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/`; `APP/` =
`CustomerApp-KOTLIN/`; `HUB/` = `wiom-hub/src/`. Folder: `core`, `actions`, `lifecycles`, `S1`–`S6` as the solver used them.

**Summary:** 0 critical, 0 major, 2 minor (L1 counts for both P2 and P3). The folder's statements the solver relied on
held up against code on every point that drives the three designs. **Round passes** (lint not checked here).

Premises: P1's "no date" is unlikely for a live group (the date page comes before the address,
`APP/feature/booking/.../navigation/BookingNavGraph.kt:4425-4440`, `SduiBookingActions.kt:320-326`), and its "no new message"
is probably false in code (see L2). P2's "if I refund her now" names a tool that does not exist for a booking fee (`HUB/api/*.ts`: no
cancel or booking-fee refund call). P3's "the list of paid bookings" has no screen in this folder; it is a data pull. The solver
caught all three.

---

## P1. Customer: paid, gave address, nothing moved; was the address accepted?

### Facts checked

| # | Solver fact | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Live groups pick the date right after paying, before the address; legacy groups have no date page | Right | `APP/feature/booking/.../navigation/BookingNavGraph.kt:4425-4444` (success → SDUI date page only if `postPaymentPicksInstallDate`, else chat); `SduiBookingActions.kt:320-326` (I3, J3, J4N, J4R, J5N, J5R) | S2 §1; actions "pick an install date" |
| 2 | Address pages do not check coverage; the only check is CL's zone lookup | Right | `BS/service/impl/AddressService.java:921-1046` (`saveCustomerAddress`: no coverage call); `CL/application/impl/InboundEventProcessingServiceImpl.java:103-107` (`resolveZone` → `UnserviceableLocationException`) | core §7.4; S3 §3 |
| 3 | Request sent once; refusal or failure only logged; latch set | Right, both sides read | Sender `BS/service/impl/CspConnectionService.java:36-50` (catch-all, log only); `AddressService.java:1131-1172` (latch `g2TriggeredTime` set after the send whatever the outcome); receiver `CL/api/InboundEventController.java:28-46`, `CL/api/GlobalExceptionHandler.java:104-112` (422 `UNSERVICEABLE_LOCATION`), `CL/infrastructure/adapter/HttpCapacityCoverageAdapter.java:49-80` (404 → empty; other errors throw) | S4 §2–3; core §7.3 |
| 4 | Customer booking state → AWAITING_CSP_ACTION when sent, whatever the answer | Right | `AddressService.java:1162-1171` → `BS/service/impl/BookingLifecycleService.java:106-140` | lifecycles, Customer booking state row 3; S4 Actions 2 |
| 5 | Ack, confirmation card, support number, "finding an engineer" sent once the address has a street, whether the request went, was refused or failed | Right | `AddressService.java:978-1043` (sent after `triggerJGroupAllocationIfReady`, gated only on street and slot-first group) | actions "Chat: save the address"; S3 §3 |
| 6 | Banner's "Booking done" checks only the address | Right | `APP/feature/chat/.../viewmodel/ChatViewModel.kt:1273-1316` | actions banner row |
| 7 | No coordinates → alert logged, nothing sent | Right (latch not set; Customer booking state stays PAID_NOT_CONFIRMED) | `AddressService.java:1145-1149` | S3 §3 |
| 8 | Day-5 auto-close fires while PAID_NOT_CONFIRMED; 14-day cap; request expiry 7 days code default | Right | `BookingLifecycleService.java:149-200`, `:692-765`; `BS/config/booking/LifecycleConfiguration.java:42, 74`; `CL/infrastructure/config/ConnectionLifecycleParameters.java:24` | lifecycles Clocks |
| 9 | Every system cancel refunds the booking payment in full | Right | `BS/service/impl/BookingService.java:1617-1631` (`isFullRefund = unserviceable`); every system caller sets `unserviceable=true`: `BookingLifecycleService.java:188-193, 513-518, 739-744`, `RefundService.java:238-242`, `ConnectionDeactivatedService.java:90-96` | lifecycles Measures; S5 table |
| 10 | Cancel dialog says "won't be refunded"; checkout promises it back | Right | `APP/feature/chat/.../strings/ChatStrings.kt:349`; `APP/feature/booking/.../strings/PayAtInstallCheckoutStrings.kt:126` | S5 §3; S1 §3 |
| 11 | A refused booking stays with no connection until the 14-day cap; waitlist receives nothing | Right (the older 14-day entry fires at the same time from this booking's payment, `BS/service/impl/QueueConsumerService.java:313`, `RefundService.java:205-245`) | as 3, 8 | S4 §1, §5; core §8 |
| 12 | 48-hour zero-action window moves AWAITING_CSP_ACTION → NO_CSP_ACTION_YET_DELAYED with a delay message | Right (sibling row; confirmed `BookingLifecycleService.java:268-335`). "The next scheduled message" is Partly: see L2 | — | A2I lifecycles; S4 branch |
| 13 | Nothing tells the customer when a CSP declines or times out | Sibling (A2I actions), not graded | — | A2I |
| 14 | Booking service keeps no record of whether the request landed | Right | `CspConnectionService.java:42-49` (response logged only) | A2I S1 §1 (sibling); also this folder's core §1 |
| 15 | Location-change route writes G2_TRIGGERED and sends no request | Right | `AddressService.java:743-773, 795-805` (send commented out) | S3 §2 branch; lifecycles Booking status row |

### Leads

**L2 (minor).** `Q1/Q4 | steps/04-connection-request.md | §2 business branch "Outside every zone" | says "Nothing moves until the
zero-action message at 48 hours and the 14-day cap's cancel and refund" | for a live group the date pick armed the confirmed-date
breach for the end of working hours on the date (≤ today + 3). On a refused booking it fires: Booking status CUSTOMER_SLOT_CONFIRMED
→ CX_CONFIRMED_BUT_SLOT_BREACHED, Customer booking state → a breached value, and a delay message sent with the cancel popup hidden.
The slot-day check-ins also send "technician pending" messages that morning and afternoon. A re-pick the chat then offers runs the
request trigger, which the latch stops, so no request follows | `BS/service/impl/SlotService.java:900-915` (arms
ROHIT_ASSIGNED_DATE_BREACHED); `BS/service/impl/EventExecutionService.java:93-95`; `BS/service/impl/PartnerDelayedService.java:150-204`;
`BookingLifecycleService.java:765-865` (check-ins, no connection check); `AddressService.java:1137-1152` (latch on re-pick). One
system, no boundary | searched the folder for "breach", "check-in", "slot-day": S2 §3 names the breach arm ("fires in
address-to-install") and lifecycles Clocks lists the check-ins, but S4's branch and exit table drop them | minor | with the fact, the
recommendation is still Option B. Q4 gains one item: a refused customer is told "delayed" and offered a re-pick that goes
nowhere. The design survives, and P1's "no new message" premise is weaker than the solver assumed.`

No other folder fault. The solver's branch analysis (a)–(e) matches code.

---

## P2. CX: "she says she cancelled; my screen shows install; which record do I believe before I refund?"

### Facts checked

| # | Solver fact | Verdict | Code | Folder line |
|---|---|---|---|---|
| 1 | No Hub screen cancels a booking or refunds a booking fee; Refund Requests holds plan refunds only | Right | `HUB/api/*.ts` (no cancel call; `booking.ts` reads only); Refund Requests per `interfaces/wiom-hub.md` rows, `customer-java/.../PlanRefundService.java:908-933` | actions CX; core §7.10; S6 §2 |
| 2 | A plan refund can refund the booking transaction once the first plan exists | Right | `BS/service/impl/CreatePlanService.java:328-340` (first plan activated on the booking txn); `PlanRefundService.java:908-933` (refund by txn) | actions refund-requests row; S6 §2 |
| 3 | A refused cancel looks done; the app ignores the reply's body | Right, both sides | `BS/controller/bookingV2/BookingControllerV2.java:304-316` (HTTP 200 with failure body); `APP/feature/chat/.../ChatViewModel.kt:3098-3117` (`onSuccess` → reload, success). In code a refusal is only a missing booking, an exception or an unknown reason, since there is no status guard (`BS/service/impl/CancelBookingService.java:57-93`) | actions cancel row; S5 §3 |
| 4 | A customer cancel deletes and re-inserts the booking and clears address, date, Wi-Fi, group, install marker, event times | Right as stated; the solver's inference "the cancel leaves little history" is Partly, see L1 | `CancelBookingService.java:184-257`; `BookingService.java:1823-1846` | lifecycles Booking intro, BOOKING_CANCELLED row; S5 Actions 2 |
| 5 | Customer cancel writes COMPLETED_REFUND at once and requests every leg in full | Right | `CancelBookingService.java:173-238` | lifecycles payment row; Measures |
| 6 | A repeat booking-payment message writes VERIFIED over a cancelled status and BOOKING_AMOUNT_VERIFIED over refund statuses | Right (group is null after a cancel, so the slot-first skip does not apply) | `QueueConsumerService.java:358-388` | lifecycles; S1 §6 |
| 7 | Naming the Wi-Fi revives BOOKING_CANCELLED to ADDRESS_PENDING | Right | `BookingService.java:1128-1131` | lifecycles Booking status |
| 8 | Date accept writes over any status | Right per sources (`SlotConfirmationHandler.java:114-123, 199-201`); not re-opened beyond the guard | — | S2 §6 |
| 9 | Open status route writes any value | Right | `BookingService.java:1946-1997` | lifecycles; S5 §6 |
| 10 | One booking per mobile; a repeat create resets it | Right | `BS/service/impl/CreateBookingService.java:381-399` | lifecycles intro; S1 §6 |
| 11 | Cancellation to CL is one-way, sent once, failure logged; accepted only from REQUESTED or PENDING_INSTALL; newest connection taken | Right, both sides | `CspConnectionService.java:60-96`; `CL/application/impl/InboundEventProcessingServiceImpl.java:989-1126` (newest by customer `:1005-1012`, guard `:1079`) | lifecycles Connection |
| 12, 13, 17 | Technician not told; Booking Detail sources; CL refuses cancel once ACTIVE while BS refunds | Sibling (A2I), not graded. 17 confirmed: CL guard as 11; BS ignores the refusal | — | A2I |
| 14 | Hub search labels | Right | `HUB/containers/user-search/customer/customerhelper.ts:61-71, 286-292` | actions search row; S6 §3 |
| 15 | No cancel or refund path checks an earlier cancel | Right | `CancelBookingService.java:57-101`; `BookingService.java:1605-1646` | core §7.6; S5 §3 |
| 16 | Whether the legacy payment service refuses a second refund is UNKNOWN | Not a gap (code outside the snapshot) | — | core §9 |

### Leads

**L1 (minor; also counts in P3).** `Q2/Q4 | 02-lifecycles.md and steps/05-cancellation.md | lifecycles Booking status rows
"→ BOOKING_CANCELLED" and "→ UNSERVICEABLE_V2" ("clears address, date, … event times"; "every system cancel writes it, whatever
the cause"); S5 Actions 2 | the folder lists only what a cancel clears. It never says that every cancel also stores a cancel reason
and a cancel time on the booking. | Both cancel routines write `cancelReason` and `cancellationBookingDate`. The customer cancel
stores the customer's reason text; each system path stores its own code: PAID_NOT_CONFIRMED_AUTO_CLOSE_C09, CAP_CLOSURE_T16_C05,
CSP_CLOSURE_SIGNAL_T9, AUTO_AFTER_14_DAYS, CL_DEACTIVATION_P75, or the mark-cancel/unserviceable sender's reason. A new create does
not clear these fields. Every cancel also publishes a CANCELLED analytics event (initiated_by, reason, refund_amount) and, where a
booking-fee txn exists, REFUND_INITIATED. The account record keeps `lastLifecycleSignal`. Wiom Hub's Booking Detail shows
"Booking Cancellation Date-Time" from that field for BOOKING_CANCELLED and BOOKING_AUTO_CANCELLED. | Writers:
`BS/service/impl/BookingService.java:1834-1835, 1660-1669, 1711-1725`; `BS/service/impl/CancelBookingService.java:233-244, 286, 382`; reasons
`BookingLifecycleService.java:190, 515, 741`, `RefundService.java:241`, `ConnectionDeactivatedService.java:93`,
`QueueConsumerService.java:810, 827`. Reader: `HUB/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:288-289`;
`HUB/api/booking.ts:123-124`. Both sides read | searched the folder (not `_maintainer/`) for "reason", "audit", "analytics",
"booking log", "cancellation date", "signal". The only hits are the customer's reason list and the call-request reasons. | minor,
precedent missed | with the fact the recommendations stay the same. P2's Option A (one cancel-and-refund record) is partly built: who,
when and why already sit on the booking and in the analytics events, though the record is overwritten by revival writers and is
not append-only. P3's "every automatic close records its cause" is already true at timer level, so Option E (a report) becomes
cheap. The cause the folder warns about stays unrecorded: the request refusal under a cap close.`

Solver faults (not counted): Q2's "No durable record of a cancel" overstates what the folder said. The folder said the cancel
clears fields, not that nothing is kept.

---

## P3. Ops: paid bookings sit days with no date; were addresses checked; will they close themselves?

### Facts checked

| # | Solver fact | Verdict | Code | Folder line |
|---|---|---|---|---|
| 1 | No Ops interface in this folder | Right (scope) | — | core §2 |
| 2 | Live groups pick the date right after paying; legacy get a CSP proposal | Right | as P1-1 | S2 §1 |
| 3 | A customer who leaves the date page keeps no date; date reminders send nothing | Right | `BS/service/impl/JourneyGuardianService.java:196` (send commented out) | S2 branch; lifecycles Clocks |
| 4 | Every cancel clears address, date, event times | Right (and stores reason and time, L1) | `BookingService.java:1823-1846`; `CancelBookingService.java:246-257` | S5 Actions 2 |
| 5 | A system cancel leaves Booking payment status at BOOKING_AMOUNT_VERIFIED | Right | `BookingService.java:1605-1846` (no payment-status write) | lifecycles payment "Stays in step by" |
| 6 | CUSTOMER_SLOT_CONFIRMED does not mean a date (zero-deposit live groups) | Right | `QueueConsumerService.java:493-534` (27 written at payment for the deferred-publish groups) | lifecycles intro; core §7.2 |
| 7 | No coverage check after payment; refusal or failure only logged | Right | as P1-2, P1-3 | core §7.4; S3 §3; S4 §2–3 |
| 8 | Booking service keeps no record of whether the request landed | Right | as P1-14 | A2I S1 §1 |
| 9 | Day-5, 14-day cap, older 14-day entry, request expiry, no-CSP closure all cancel with a full refund | Right | as P1-9 | S5 table; lifecycles |
| 10 | Every system cancel writes UNSERVICEABLE_V2 whatever the cause | Right as a status fact. The solver's inference "afterwards nobody can tell which rule closed it" is False: see L1 | `BookingService.java:1823-1836` | lifecycles Booking status |
| 11 | Day-5 and 14-day count from the account's first-ever payment and are re-armed by every payment | Right | `BookingLifecycleService.java:77-101, 937-947` | lifecycles Clocks; S1 §3, §6 |
| 12 | A late payment writes PAID_NOT_CONFIRMED over AWAITING_CSP_ACTION and arms a day-5 close | Right | `BookingLifecycleService.java:84-98` (no state check) | S1 branch; lifecycles |
| 13 | Customer booking state not written by the customer cancel, Wiom-side cancel, older entry or request expiry | Right | `CancelBookingService.java` (no lifecycle call); `ConnectionDeactivatedService.java:39-101`; `RefundService.java:238-253` (its cap call no-ops on the now-negative status, `BookingLifecycleService.java:707-711`) | lifecycles "Stays in step by" |
| 14 | 14-day cap and closures end the connection and task even mid-install | Right, BS side read; the TAS side is the sibling's | `BookingLifecycleService.java:713-744` (guard < NETBOX_CONFIGURED only; WORK_UNDER_WAY never written); `CL/.../InboundEventProcessingServiceImpl.java:1023-1069` | lifecycles; A2I S7 |
| 15, 16 | CSP exit leaves bookings for the cap; no-CSP booking closed twice | Sibling / issue-register rows; 16 confirmed on the BS side: the request-expiry handler checks only payment status (`ConnectionDeactivatedService.java:63-67, 111-114`) | — | A2I; S6 §2 |
| 17 | Whether a team works out-of-zone bookings is unknown | Not a gap | — | S4 §7 |

### Leads

L1 (above) is the only folder fault that touches P3. Solver fault (not counted): Option C ("count from this booking's payment")
is offered as new. The folder already says the older 14-day refund entry runs from every booking payment (lifecycles Clocks;
`QueueConsumerService.java:313`), which is a per-booking backstop that exists today.

---

## Lead counts and pass (current rubric)

| Severity | Count | Leads |
|---|---|---|
| critical | 0 | — |
| major | 0 | — |
| minor | 2 | L1 (P2, P3: the cancel reason and time the folder never mentions; precedent missed), L2 (P1: date breach and check-ins on a refused booking) |

**Pass rule:** no critical and at most one major → **passes** (lint not checked by the grader).

### Extra duties: inventory status and root cause

No critical or major leads, so none is required. For the record, on the two minors:
- L1: Booking Detail moved to `address-to-install`'s inventory (`_maintainer/interfaces/wiom-hub.md:5, 74`): **not design-level** for
  this folder. Root cause **A**: `sources.md` cites `BookingService.java:1823-1846` as read, which includes the reason and date
  writes. They were left out as detail.
- L2: **server** (no interface; timers). Root cause **A**: S2 §3 and lifecycles Clocks carry the breach and check-ins, but S4's
  refused branch summary dropped them.

---

## Under the 2026-10-08 rubric (`ee14b87`)

The old rubric has no "precedent missed" downgrade, treats sibling facts as out of scope (same effect here), and scores Q1, Q2,
Q4 and Q10 from 0 to 3.

| Lead | Old severity | Why |
|---|---|---|
| L1 | minor (borderline major) | "Major: a fact that changes the design was missing." The fact changes what is to be built (partly built), not which option is chosen. A strict reading of "changes the design" could call it major. Even so the round has at most one major. |
| L2 | minor | A slip the design survives. |

Diagnostic scores (old rubric): P1 Q1 3, Q2 3, Q4 2 (L2), Q10 3. P2 Q1 3, Q2 2 (L1), Q4 3, Q10 3. P3 Q1 3, Q2 2 (L1), Q4 3, Q10 3.

**Pass under the old rubric:** yes. There are 0 criticals, and 0 majors (1 on the strict reading of L1), which is within the limit
of one.
