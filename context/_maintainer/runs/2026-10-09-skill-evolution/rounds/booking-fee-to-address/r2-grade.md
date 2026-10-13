# Round 2 grade: booking-fee-to-address (grader, 2026-10-10)

Rubric: `skills/product/workflow-context/RUBRIC.md`. Code: snapshots under `~/Claude/.workflow-context-runs/2026-10-08/src/`.
Abbreviations: `BS/` = `booking-service-java/src/main/java/com/wiom/`; `CL/` =
`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/`; `TAS/` =
`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/`; `GW/` =
`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/`; `CSPAPP/` = `wiom-csp-app/`; `TECH/` =
`Technician-App/`; `APP/` = `CustomerApp-KOTLIN/`; `HUB/` = `wiom-hub/src/`. Folder: `core`, `actions`, `lifecycles`,
`S1`–`S6`. Sibling: `A2I` = `address-to-install` frozen at cc4b7ad.

Facts marked "r1" were confirmed in round 1 (`r1-grade.md`) under the condition named there; the condition is restated
where it matters.

**Summary:** 0 critical, 0 major, 1 minor (L1, counts for P1 and P3). **Round passes** (lint not checked here).
Regression: none. `r2-problems.md` says all three problems are new, since round 1 had no failing problem.

---

## The folder conflict, settled in code (P1 Q2.7, P3 Q9)

The question is whether the CSP side keeps the old address after a customer changes it once the install task exists.
`booking-fee-to-address` says it keeps the old address: "After the connection request, the CSP side never hears the new address: TAS
copied the address when it made the install task" (`actions` "change the address" row; `S3` §2 branch "Once a
request has gone, the CSP side keeps the old address"; core §5 router row "…the CSP kept the old one"). `A2I` says the CSP side
reads the booking live: "The install detail also reads the booking live on every open: address, landmark, map pin and the customer's
voice note" (`A2I` S2 §3; core §3 arrow).

**Verdict: `booking-fee-to-address` is wrong. `A2I` is right about TAS and partly wrong about what the apps show.** I read the chain
end to end:

1. **Writer (booking service).** The location-change route (`PATCH v1/Booking/address/change`, the route the app's edit and
   wrong-address flows call, `APP/.../ChatViewModel.kt:3182-3210`) loads the one booking row by mobile and writes
   `address`, `lat` and `lng` onto it, whatever the status (`BS/service/impl/AddressService.java:529-577`; `:764-776`
   `setAddress`; `:545-546` `setLat`/`setLng`). The save route (the booking details pencil) writes `address` only, so the
   pin stays where it was (`AddressService.java:921-937`). No route sends anything to TAS, Connection Lifecycle OS or Demand Allocation OS. The
   only "address updated" output is an analytics event and a chat message (`:827-858`, `:671-674`). Nothing on the CSP side
   consumes it: grep for address-change events in TAS, CL and DA finds none.
2. **Reader (TAS).** At creation TAS stores the booking's address JSON as `serviceAddress` (`TAS/application/impl/CandidateWorkflowServiceImpl.java:216-226, 365`):
   this is the copy. But on **every** install detail read, `InstallCandidateDetailQueryServiceImpl.getDetail` (`:45-104`)
   fetches the booking again by account (`:72`, `BookingServiceClient.getBookingDetails` → `GET /v2/Booking?accountId`,
   `TAS/infrastructure/client/BookingServiceClient.java:82-97`; receiver `BS/controller/bookingV2/BookingV2Controller.java:59-73`
   → `FetchBookingResponse` with `address`, `lat`, `lng`, `:217, 230-231`). It also fetches the voice note by account. It returns the live
   `addressHome/Street/Line/Pincode/City/LandmarkType`, `addressLat/Lng` and `voiceDirectionUrl` **beside** the
   creation copy `serviceAddress` (`:176, 216-235`).
3. **Gateway.** The CSP app's task detail calls that TAS endpoint on each fetch (`GW/home/service/HomeFacadeService.java:143-145`;
   `GW/install/client/TasInstallClient.java:64-74`). The fields pass through by name (`GW/home/dto/response/InstallDetails.java:80-104`).
4. **What the apps show.** The apps mix the two sources:
   - **CSP app** (`CSPAPP/core/data/.../CachingTaskRepository.kt:2415-2456`; display
     `CSPAPP/feature/home/.../install/InstallDrilldownContent.kt:916-960`). Live: the house line, the landmark type, the map pin and the voice note.
     From the creation copy: the street number, the locality and the **landmark name**. TAS reads a `landmark` key
     (`InstallCandidateDetailQueryServiceImpl.java:126`) that the booking's address JSON never has (`BS/dto/request/AddressDetailsDto.java`,
     `CustomerAddressDto`: home, streetNumber, locality, street, landMarkType, address, pincode, city), so the app falls back to the copy's `street`.
   - **Technician's app** (`TECH/core/network/.../HomeApiService.kt:99-141`). The address line comes from the creation copy first (home,
     streetNumber, locality), and the landmark name from the copy. The map pin is live.
5. **Connection Lifecycle OS** keeps its own copy of the address and location and its zone, written only at creation
   (`CL/application/impl/InboundEventProcessingServiceImpl.java:103-125`) and by the migration tool
   (`CL/application/ConnectionMigrationService.java:51-52`). Nothing updates them after a move.

So after a move with a location, the allocated CSP and the Technician see a **new map pin** (and in the CSP app a new house line)
next to the **old** landmark, street number and locality. The connection's zone, its allocated CSP and its stored location stay
the old ones. Nothing signals the change to anyone on the CSP side.

The fault belongs to this folder (L1). `A2I`'s "landmark" being live, and its silence on the apps' mix, is a sibling-folder slip.
It is not counted here, but it should be passed to that folder's fix pass.

---

## P1. Customer moving two lanes over after paying the booking fee

Premise: true. The app lets the customer enter a new address after paying, and nothing charges them again.

### Facts checked

| # | Solver fact | Verdict | Code | Folder line that led to it |
|---|---|---|---|---|
| 1 | Three doors (chat "edit address", details pencil, "wrong address" cancel reason); edit answer offered up to the Technician's arrival; button mode UNKNOWN | Right. The edit intent is mapped in the booking states up to arrival (`BS/config/workflow/BookingStateIntentWorkflowMapping.java:132` onward, spot-checked, not re-derived per state). Pencil → save route (`APP/feature/booking/.../BookingNavGraph.kt:2595-2603`). Wrong address → location-change route (`ChatViewModel.kt:3182-3210`). Button mode: template content, correctly UNKNOWN | as left | actions "change the address", "view the booking details"; S3 §2, §7 |
| 2 | Location-change route writes G2_TRIGGERED (payment BOOKING_AMOUNT_VERIFIED or G/H, a street, a location) with no status check, sends "address updated" and "booking confirmed", sends no request; the live-group trigger stays blocked | Right | `AddressService.java:529-577, 744-776, 795-805` (send commented out); trigger gate `:1120-1140` (r1 P1-15) | lifecycles row 91; S3 §2; ISS-BOOKING-03 |
| 3 | The location check's serviceable answer is never read | Right. The app ignores it (`ChatViewModel.kt:3149-3171`). The v1 controller also overwrites `serviceable` to false in its reply (`BS/controller/AddressController.java:48`) | as left | actions; S3 §3 |
| 4 | After the request the CSP side keeps the old address (TAS copy) | **False.** See the settlement above, and L1 | `TAS/.../InstallCandidateDetailQueryServiceImpl.java:45-104`; `GW/home/service/HomeFacadeService.java:143-145`; `CSPAPP/.../CachingTaskRepository.kt:2415-2456`; `TECH/.../HomeApiService.kt:99-141` | actions "change the address"; S3 §2; core §5 router row |
| 5 | `A2I`: install detail reads the booking live (address, landmark, pin, voice note) | Partly (sibling; not counted). TAS reads live; the landmark name and part of the address line come from the creation copy in both apps | as 4 | A2I S2 §3, core §3 |
| 6 | Request goes once, latched; refusal or failure only logged | Right (r1 P1-3, both sides) | `BS/service/impl/CspConnectionService.java:36-50`; `AddressService.java:1131-1172` | core §7.3; S4 §3 |
| 7 | Request carries location, address, ranked list from booking time; CL resolves the zone once | Right. CL stores zone and location at creation only | `CL/.../InboundEventProcessingServiceImpl.java:103-125` | S4 §2–3 |
| 8 | Fee for a location from polygon at booking (enforced row, region and group, default, category, ₹10 fallback) | Right (spot-check: enforced row lookup, ₹10 default) | `polygon/.../repositories/RegionExperimentFeeRepository.java:23, 40-45`; `.../constants/BookingFeeConstants.java:25` | S1 §3 |
| 9 | No money moves at the address step or on a move; nothing re-prices | Right. Neither address route reads or writes a fee or a payment | `AddressService.java:529-577, 921-1057` | S3 §3; S4 §3 |
| 10 | Customer cancel refunds in full; the dialog says it won't | Right (r1 P1-9, P1-10) | `BS/service/impl/CancelBookingService.java:173-238`; `APP/.../ChatStrings.kt:349` | lifecycles Measures; S5 §3 |
| 11 | Customer booking state per account, first-payment time kept (ISS-BOOKING-76); a create for the same mobile overwrites (ISS-BOOKING-02) | Right (r1 P2-10, P3-11) | `BS/service/impl/CreateBookingService.java:381-399`; `BookingLifecycleService.java:77-101` | lifecycles; S1 §6 |
| 12 | Every live group pays, picks a date, then gives the address | Right (r1 P1-1) | `BookingNavGraph.kt:4425-4444` | core §4; S2 §1 |
| 13 | Re-saving from booking details resends ack, card, support number and "finding an engineer" | Right. Sent on every save with a street for slot-first groups; request latched | `AddressService.java:978-1055` | S3 §2; actions |
| 14 | Decline before acceptance is permanent | Sibling (A2I), not graded | — | A2I S2 §3 |

### Leads

**L1 (minor, precedent missed; also touches P3).** `Q2/Q4 | 01-actions.md; steps/03-address.md; 00-core.md |
actions "Customer app: change the address", "Where that differs" ("After the connection request, the CSP side never hears the
new address: TAS copied the address when it made the install task"); S3 §2 business branch "The customer changes the address"
("Once a request has gone, the CSP side keeps the old address"); core §5 router row "The customer changed the address and the
CSP kept the old one" | says the CSP side keeps the old address. Lacks: (a) the CSP side reads the booking live; (b) after a move,
the CSP and the Technician see a new pin beside the old landmark, street number and locality; (c) the connection's zone, its
allocated CSP and its stored location stay the old ones, and no signal of the move reaches anyone | TAS re-reads the booking by
account on every install-detail open and returns the live house, street, landmark type, pin and voice note beside its
creation copy. The CSP app shows the live house line, landmark type, pin and voice note, with the street number, locality and
landmark name from the creation copy. The Technician's app shows the copy's address line and landmark with the live pin. The
location-change route rewrites the booking's address and coordinates and tells no CSP-side system. CL writes the connection's
zone and location only at creation | Writer: `BS/service/impl/AddressService.java:529-577, 764-776`; `BS/controller/bookingV2/AddressControllerV2.java:46-59`.
Reader: `BS/controller/bookingV2/BookingV2Controller.java:59-73` ← `TAS/infrastructure/client/BookingServiceClient.java:82-97`
← `TAS/application/impl/InstallCandidateDetailQueryServiceImpl.java:45-104, 120-130, 176, 216-235` ← `GW/home/service/HomeFacadeService.java:143-145`
← `CSPAPP/core/data/.../CachingTaskRepository.kt:2415-2456`, `CSPAPP/feature/home/.../install/InstallDrilldownContent.kt:916-960`;
`TECH/core/network/.../HomeApiService.kt:99-141`. Copy: `TAS/.../CandidateWorkflowServiceImpl.java:216-226, 365`. Connection:
`CL/application/impl/InboundEventProcessingServiceImpl.java:103-125`. Both sides read | searched the folder (not `_maintainer/`)
for "copied", "old address", "live", "detail", "keeps the old", "TAS reads the address": the only hits are the three statements above
and the core §8 hand-off row ("the address, read by TAS when it creates the install task") | minor, precedent missed | with the
fact the recommendation is still Option A (relocate in place). It is cheaper and more urgent. Cheaper: in the same-zone case the CSP
side already shows most of the new address, so A needs a change flag and a fix to the apps' mix of copy and live fields, not a new
address message to TAS. More urgent: in the other-zone case, today's behaviour is not "the old CSP installs at the old address".
It is "the old CSP is silently sent to a new pin its zone may not hold", with the connection's location and zone left stale for the
connection's life. Q2 cause 7 stops being an open conflict, and the Q9 assumption "whether the CSP side can accept a location update"
is partly answered.`

Why this lead is not major or critical. The solver saw the conflict and designed Option A to work either way: "every reader shows
the new one", plus an update to the connection. So the true fact changes A's cost and the order of its parts, not which option is
chosen. The stale connection location is a record hazard, but Option A already covers it ("if a connection exists, updates it"),
so it misled no design.

No other folder fault in P1.

---

## P2. CX user cannot tell whether a weeks-old booking has reached the CSP side

Premise: partly false, as the solver says. Wiom Hub shows a connection and its tasks (sibling screens), but it cannot tell
"not sent" from "sent and refused" from "an older connection".

### Facts checked

| # | Solver fact | Verdict | Code | Folder line |
|---|---|---|---|---|
| 1, 2 | Booking Detail and Installation Journey read the newest connection; older ones not shown; unauthenticated gateway route | Sibling (A2I `01-actions` Wiom CX team), not graded | — | A2I |
| 3 | No Hub screen cancels, reassigns, changes the date or refunds a booking fee | Right (r1 P2-1) | `HUB/api/*.ts` | core §7.10 |
| 4 | Request once; refusal or failure only logged; Customer booking state → AWAITING_CSP_ACTION whatever; no record whether it landed | Right (r1 P1-3, P1-4, P1-14). The booking stores the send time as its latch (`g2TriggeredTime`) but no answer, and no Hub screen reads that time (`HUB/containers/user-search/customer/booking-detail/BookingDetailContent.tsx`: no reader) | `CspConnectionService.java:36-50`; `AddressService.java:1131-1172`; `BookingLifecycleService.java:106-140` | S4 §1–3; core §7.3 |
| 5 | CUSTOMER_SLOT_CONFIRMED has several meanings and can be written unpaid | Right (r1 P3-6; ISS-BOOKING-69) | `QueueConsumerService.java:493-534`; `SlotConfirmationHandler.java:114-123, 199-254` | core §7.2 |
| 6 | 14-day cap from the account's first payment, below NETBOX_CONFIGURED; WORK_UNDER_WAY never written; request expiry 7 days (code default) | Right (r1 P1-8, P3-11, P3-14) | `BookingLifecycleService.java:692-765`; `CL/infrastructure/config/ConnectionLifecycleParameters.java:24` | lifecycles Clocks |
| 7 | Every cancel stores a reason and a time; no screen shows the reason; Hub cancel time "N/A" for system cancels | Right. Hub's `isCancelled` is status −10 or −9 only; UNSERVICEABLE_V2 is −6. `cancelReason` is typed in `HUB/api/booking.ts:123` and rendered nowhere | `BookingDetailContent.tsx:203, 288-289`; `BS/domain/constants/ApplicationConstants.java:51-53` | S5 §2 action 2 |
| 8 | Search card "Booking Fee Paid" for refunded; system cancel reads "Booking Amount Verified" until the payment service answers | Right (r1 P2-14, P3-5) | `HUB/containers/user-search/customer/customerhelper.ts:61-71, 286-292`; `BookingService.java:1605-1846` | actions search row; S6 §3 |
| 9 | Booking side not told of a CSP-wide deactivation; two copies of progress | Sibling (A2I core §7.2, §8), not graded | — | A2I |
| 10 | Cancellation takes the customer's newest connection when none is named | Right (r1 P2-11, both sides) | `CL/.../InboundEventProcessingServiceImpl.java:1003-1012` | lifecycles Connection |
| 11 | Banner "Booking done" checks only the address; after a system cancel it falls back to "Booking pending" | Right. A system cancel writes −6, which is not the −9/−10 "suspended" case. With the group cleared the booking takes the legacy rail, and with the address cleared that rail shows "Booking pending" | `APP/feature/chat/.../ChatViewModel.kt:1273-1335` | actions banner row |
| 12 | ISS-INSTALL-12, -17; ISS-BOOKING-03, -18, -69, -76 | Right as cited (r1 confirmations; -12 and -17 sibling) | — | S3–S6 §6 |
| — | Inference (Q2.3, Q9): a connection carries no booking reference | Right (inferred by the solver, not stated by the folder). The connection holds `customerId` (the account) and no booking id | `CL/.../ConnectionEntity.java:24-102` | — |

### Leads

None. I searched the folder for "g2Triggered", "latch", "sent time" and "connection id" to see whether a missing fact would change
Option A. The folder says the request is "latched (sent once)" but does not say the latch is a stored send time. Option A records
the outcome on the booking either way, so this changes no design and is not raised.

---

## P3. A Technician calls, says the lane is not his, hangs up; the customer hears nothing

Premise: true as a scenario. The folders say a CSP accepts by naming a Technician.

### Facts checked

| # | Solver fact | Verdict | Code | Folder line |
|---|---|---|---|---|
| 1 | "Finding an engineer" goes at the address save whatever the request's fate | Right (r1 P1-5) | `AddressService.java:978-1055` | actions "save the address"; S4 §2 |
| 2–9, 11, 13, 14 | Naming is acceptance; any member can be named; routing filters and sorts; Technician has no hand-back; reroutes are silent; naming guard; banner; exit records; no cancel event to the Technician; rollout and flag move together | Sibling (A2I `01-actions`, S2, S4, S7, core §7), not graded | — | A2I |
| 10 | Cancel dialog says the fee is lost; customer cancel refunds in full; checkout promises it back | Right (r1 P1-9, P1-10) | as P1-10 | S5 §3; lifecycles Measures |
| 12 | The 14-day cap counts from the account's first payment and runs even mid-install | Right (r1 P3-11, P3-14; guard status < NETBOX_CONFIGURED) | `BookingLifecycleService.java:713-744` | lifecycles Clocks |
| — | Q9 "assumed": the Technician was named without a lane check; "could also be … an address changed after the task was made: see P1's folder conflict" | The alternative is real, and this folder hid it. After a post-allocation move the CSP and the Technician are shown the new pin under the old allocation, which is exactly a "not my lane" call. See L1 | as L1 | actions; S3 §2 (as L1) |

### Leads

L1 also touches P3. With the fact, P3's Q2 gains a cause: a customer's address change after allocation silently re-points the
CSP's and the Technician's map to a place the allocation was never made for. That adds two guards to the recommendation (Part A
now, Part B on data), but does not change it. First, Part B's reach loop must leave out exit records for tasks whose booking moved
after allocation. Those records carry the connection's old zone, so they would teach routing a false exclusion. Second, Q9 query 3
should check for a booking address change between task creation and the call. Minor; counted once, under P1.

No other folder fault in P3. Most of P3 rests on `A2I`, whose hand-off rows in core §8 are present and correct for the request,
the cancels and closures, and the shared customer cancel.

---

## Lead counts and pass

| Severity | Count | Leads |
|---|---|---|
| critical | 0 | — |
| major | 0 | — |
| minor | 1 | L1 (P1, P3): the folder says the CSP side keeps the old address after a move; in code TAS re-reads the booking live, the apps show the new pin mixed with old copy text, and the connection's zone, CSP and location stay old; precedent missed |

**Pass rule:** no critical and at most one major → **passes**. Lint is not checked here; the orchestrator checks it.

## Extra duties

1. **Inventory status.** No critical or major leads, so no tag is required. For the record, on L1: **absent**. The interface is the CSP
   app's install drilldown and the Technician's app's task detail. Neither has a row in `_maintainer/interfaces/` (customer-app-1,
   presenters and wiom-hub only), as expected, because they are `A2I`'s interfaces. The fact sits on this folder's side of the
   seam because this folder's change-address action states what the CSP side sees.
2. **Root cause (L1): E, at a seam (S).** `_maintainer/sources.md` cites TAS only for task creation reading the booking's date
   (`CandidateWorkflowServiceImpl.java:630-700`, fix 7) and for slot parking. It cites neither
   `InstallCandidateDetailQueryServiceImpl`, the gateway's task detail nor either app's address mapping. The "TAS copied the address" claim
   generalises from the creation path, which is true (`:216-226, 365`), to what the CSP side sees, and nobody opened the read
   path. The sibling folder, built across the same seam, had the live read. The two were never reconciled.
3. **Regression.** None this round (all three problems new; round 1 had no failing problem).

## Notes for the sibling folder (not counted)

- `A2I` S2 §3 and core §3 say the landmark is read live. TAS reads a `landmark` key the booking's address JSON never carries,
  so both apps show the landmark name from TAS's creation copy (`InstallCandidateDetailQueryServiceImpl.java:126`;
  `BS/dto/request/AddressDetailsDto.java`; `CachingTaskRepository.kt:2450-2452`; `TECH/.../HomeApiService.kt:138-140`).
- `A2I` does not say that the apps show part of the address from TAS's creation copy (the CSP app: street number, locality; the
  Technician's app: the whole address line), nor that the connection's stored location and zone never follow a move.
