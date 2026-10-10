# Booking fee to address · Issues register

**Status:** DRAFT · **As of:** 2026-10-09. Every known defect whose cause lives in this workflow, for the
implementation stage. Ids are kept for life and never reused. Ids up to ISS-BOOKING-68 come from the old
`booking-to-install` folder; issues whose cause lives on this side of the split keep their old id, new ones continue
from ISS-BOOKING-69. Issues whose cause lives after the connection request moved to `address-to-install`
(prefix ISS-INSTALL); where one of them bites here, the step names it. Critical entries are the source of the
steps' design hazards; no other defect appears in the folder. Code references are relative to the run snapshot
`~/Claude/.workflow-context-runs/2026-10-08/src/`.

Fields: severity · status · home workflow step · the other records it changes. Severity: Critical (trust or
permission gap, money paid wrongly or twice, corrupted record), High (flow breaks, stalls or misleads), Medium
(real defect, narrow reach or a workaround), Low (minor gap). Status: confirmed (read in code), needs prod data
(code shows it; whether it fires depends on live settings or traffic), suspected (reasoned from code, one link
unread).

Step files: 01-booking-fee-paid, 02-install-date, 03-address, 04-connection-request, 05-cancellation, 06-refund.

## Critical

### ISS-BOOKING-02 · Three create paths overwrite a live booking for the same mobile number · Critical
- **Status:** confirmed · **Step:** 01-booking-fee-paid
- **Symptom:** A paid booking reverts to unpaid, with Booking status: NO_STATUS and Booking payment status: BOOKING_AMOUNT_PENDING.
- **Cause:** The field-officer booking message builds a new booking with no existence check (`booking-service-java/src/main/java/com/wiom/service/impl/LeadQueueMessageHandler.java:55-66`; `BookingService.java:913`). Booking create writes NO_STATUS and BOOKING_AMOUNT_PENDING with no guard (`CreateBookingService.java:382-392`; route `controller/bookingV2/BookingControllerV2.java:100-110`). The second lookup replaces any booking that is not booked and active, which includes a cancelled one, wiping its transaction references (`BookingServiceV2.java:135-146`).
- **Changes other records:** Booking status, Booking payment status, the refund entry's target; a later refund result finds no matching transaction and is dropped (`QueueConsumerService.java:868-889`).
- **Risk to a solution:** Must not treat the mobile number as a safe key for a new booking, or rely on a booking row surviving a re-booking.

### ISS-BOOKING-03 · The booking payment and the location-change route write Booking status with no progress or cancel guard · Critical
- **Status:** confirmed · **Step:** 01-booking-fee-paid (also 03). The install-side writers, the date accept included, are ISS-INSTALL-04 in `address-to-install`.
- **Symptom:** A cancelled booking reads VERIFIED, ADDRESS_PENDING, CUSTOMER_SLOT_CONFIRMED or G2_TRIGGERED again; a booking mid-install reads VERIFIED, CUSTOMER_SLOT_CONFIRMED or G2_TRIGGERED.
- **Cause:** A repeat booking-payment message writes VERIFIED over any status except a slot-first booking at CUSTOMER_SLOT_AUTO_CONFIRMED or later (`booking-service-java/src/main/java/com/wiom/service/impl/QueueConsumerService.java:372-387`), and for group G and the zero-deposit groups writes CUSTOMER_SLOT_CONFIRMED with no check at all and publishes the date to TAS again (`QueueConsumerService.java:493-499`). Booking payment status is set to BOOKING_AMOUNT_VERIFIED over a refund status (`QueueConsumerService.java:388`). The location-change address route writes G2_TRIGGERED over any status when the payment status reads BOOKING_AMOUNT_VERIFIED (`AddressService.java:744-776`). The Wi-Fi naming route (an `address-to-install` action that legacy bookings reach before the address) writes ADDRESS_PENDING over any status below G2_TRIGGERED, every cancelled value included (`BookingService.java:1128-1131`).
- **Changes other records:** Booking status and Booking payment status; a slot-confirmed message to TAS; through the request trigger, a connection request (Connection Lifecycle OS) for a booking already cancelled, if its address survived.
- **Risk to a solution:** Must not read Booking status as moving only forward, or as proof that a booking is live. Any new writer needs a forward-only, not-cancelled guard.

### ISS-BOOKING-04 · What a payment is for, its amount and the booking group come from the customer app · Critical
- **Status:** confirmed in the booking service; the legacy payment service's own checks are UNKNOWN (code not in the snapshot) · **Step:** 01-booking-fee-paid
- **Symptom:** A payment is filed as booking fee, deposit or installation payment, and can switch the booking's group, on what the app sent.
- **Cause:** The customer app names the payment key, the reply queue and key, the amount and the extra data (group, plan) when it creates the transaction (`CustomerApp-KOTLIN/core/data/src/main/java/com/wiom/core/data/repository/BookingRepository.kt:1037-1064`; `CustomerApp-KOTLIN/core/model/src/main/java/com/wiom/core/model/SendOtpRequest.kt:159-191`; `feature/booking/.../viewmodel/BookingViewModel.kt:2482-2578`). The booking service routes on that key (`QueueConsumerService.java:236-280`), stores the paid amount as the booking payment, and applies the group and plan from the extra data, refusing only a switch to a zero-deposit group after a deposit was collected (`QueueConsumerService.java:388-474`). Booking creation marks the booking paid, with a made-up transaction and no payment, when the app's request says the area charges no fee; the server checks the polygon service only when that flag is missing (`CreateBookingService.java:169-222`; app flag `CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/viewmodel/BookingViewModel.kt:1316`).
- **Changes other records:** Booking payment status; the booking group, which decides the date path, the deposit and the first plan; Booking status.
- **Risk to a solution:** Must not trust the payment key, amount or group from the client. Price and group must come from the server's own record.

### ISS-BOOKING-18 · Several cancel paths each send a refund, with no already-cancelled guard and no shared refund record · Critical
- **Status:** confirmed in the booking service; whether the legacy payment service refuses a second refund of one transaction is UNKNOWN · **Step:** 06-refund
- **Symptom:** One booking sends two or more refund requests for the same transaction.
- **Cause:** The shared cancel runs on any booking, whatever its status, and leaves Booking payment status as it was (`BookingService.java:1605-1846`). The older 14-day refund entry is not deleted by a cancel, and it stops only on a negative payment status, installation done or status NETBOX_CONFIGURED or later, so a system cancel whose refund-started message has not landed is cancelled and refunded again (`RefundService.java:204-245`; deletion only in `ConnectionDeactivatedService.java:84-89`). The request-expiry closure checks only a negative payment status (`ConnectionDeactivatedService.java:63-67, 111-115`). The customer cancel and the Wiom-side cancel route can both run on one booking (`CancelBookingService.java:57-94`; `controller/BookingController.java:363-375`). The installation payment is refunded in full on every run (`BookingService.java:1735-1752`).
- **Also:** Connection Lifecycle OS can send two closures for one booking that found no CSP (ISS-INSTALL-17 in `address-to-install`); each reaches this shared cancel.
- **Changes other records:** money (the legacy payment service's refunds); Booking status rewritten on each run.
- **Risk to a solution:** Must not add a cancel or refund path without one shared, idempotent refund record per transaction.

### ISS-BOOKING-20 · Open booking-service routes can cancel and refund a booking, or write any status · Critical
- **Status:** confirmed; network reach UNKNOWN · **Step:** 05-cancellation
- **Symptom:** A booking is cancelled and refunded, or set to any status, by a call nobody authorised.
- **Cause:** The scheduled-event route runs any timer, the 14-day cap and the day-5 auto-close included, with no key check, while its sibling checks one (`booking-service-java/src/main/java/com/wiom/controller/EventExecutionController.java:66-71, 84-87`). The status route writes any number or name (`controller/BookingController.java:470-474`; `BookingService.java:1946-1997`). The Wiom-side cancel route takes the status to write and whether to refund in full from the request body (`controller/BookingController.java:363-371`).
- **Changes other records:** Booking status; refunds; through the cancel, Connection and the install task.
- **Risk to a solution:** Must not expose these routes further or build operations on them.

### ISS-BOOKING-22 · Group H's refund targets a made-up transaction, and the booking-fee transaction can be refunded twice · Critical
- **Status:** confirmed in code; refund limits in the legacy payment service UNKNOWN · **Step:** 06-refund
- **Symptom:** A refund request for a transaction that does not exist; or the booking-fee transaction refunded by both a booking cancel and a Wiom Hub plan refund.
- **Cause:** For group H the combined payment replaces the booking transaction with a made-up reference (`SdPaymentService.java:103-112`), which the cancel then refunds (`BookingService.java:1684-1700`). For grouped bookings the first plan carries the booking-fee transaction (`CreatePlanService.java:328-340`), and the customer backend's plan refund refunds a share of a plan's transaction, checking only its own table (`customer-java/src/main/java/com/wiom/service/impl/PlanRefundService.java:601-616`).
- **Changes other records:** money; Recharge refund request (customer backend, `recharge-to-isp-renewal`).
- **Risk to a solution:** Must not refund the booking fee from two systems, or key refunds on a transaction the booking service may have replaced.

### ISS-BOOKING-58 · The customer app calls a pending payment failed and offers a retry, so a customer can pay twice · Critical
- **Status:** suspected (app behaviour confirmed; whether the legacy payment service refunds the first payment is UNKNOWN) · **Step:** 01-booking-fee-paid
- **Symptom:** After the pending countdown the customer sees "Payment Failed! Any amount if debited will get refunded within 4-7 days." and pays again; both payments can land.
- **Cause:** The pending screen goes to the failed screen when its 5-minute timer ends, whatever the payment's state, and the failed screen's button starts a new transaction (`CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/navigation/BookingNavGraph.kt:4341-4382, 4450-4497`; `ui/PaymentPendingScreen.kt:40-68`). No Wiom code refunds a payment that settles later; the booking service keeps the latest transaction and refunds only that one (`QueueConsumerService.java:388-397`; `BookingService.java:1684-1700`).
- **Changes other records:** Booking payment status (the second payment overwrites the first's transaction); money.
- **Risk to a solution:** Must not treat the app's "failed" as no payment, or add retries without one payment record per purpose.

### ISS-BOOKING-69 · For the zero-deposit live groups, the date accept marks the booking paid-and-dated without checking payment, and the request trigger reads that as paid · Critical
- **Status:** confirmed in the booking service; how often a booking reaches it unpaid needs prod data · **Step:** 02-install-date (also 04)
- **Symptom:** A booking with no booking payment on record is sent to the CSP side as a connection request.
- **Cause:** The date accept route has no payment check; for every slot-first group outside the deferred set (the zero-deposit live groups, an older never-live group, and paid deposit-group bookings) it writes CUSTOMER_SLOT_CONFIRMED (`controller/SlotController.java:71-92`; `SlotConfirmationHandler.java:114-123, 199-254`). The request trigger treats CUSTOMER_SLOT_CONFIRMED or CX_CONFIRMED_BUT_SLOT_BREACHED as "paid" and checks only the address and its latch, never Booking payment status (`AddressService.java:1120-1180`). The app reaches the date page as soon as its own check says paid, including the payment library's "charged", before any server records the payment (`ui/PaymentProcessingScreen.kt:62-93`; `BookingNavGraph.kt:5917-5978`).
- **Changes other records:** Connection: (new) → REQUESTED for an unpaid booking; Customer booking state: AWAITING_CSP_ACTION with no first-payment time, so no 14-day cap is armed until a payment is recorded (`BookingLifecycleService.java:106-140`); if the payment then lands, ISS-BOOKING-24 resets the state and arms a day-5 cancel against the requested booking; the install task (TAS) for the plan-at-booking group, which TAS treats as prepaid.
- **Risk to a solution:** Must not read Booking status: CUSTOMER_SLOT_CONFIRMED as "paid" or as "a date exists"; payment must be checked against Booking payment status.

### ISS-BOOKING-76 · The cancel timers' clock belongs to the customer account, not the booking, so a re-booking's day-5 close and 14-day cap count from an old payment · Critical
- **Status:** confirmed in the booking service; what the scheduler does with a time already past, and whether the user registry returns the same account for the same mobile, are UNKNOWN · **Step:** 01-booking-fee-paid (bites in 05)
- **Symptom:** A customer whose earlier booking ended books and pays again; the new booking is cancelled and refunded at once (or within days), or has no day-5 close and no 14-day cap at all.
- **Cause:** The Customer booking state record is one row per customer account (`BookingLifecycleService.java:973-979`; `repository/postgres/BookingLifecycleRepository.java:26-43`, upsert on account); its delete method has no caller (`BookingLifecycleRepository.java:101-103`). The first-payment step writes PAID_NOT_CONFIRMED over any value, final ones included, and sets the first-payment time only when it is empty (`BookingLifecycleService.java:77-101`); the day-5 auto-close and the 14-day cap are scheduled from that time (`:937-947`). Neither cancel routine writes the record or clears the booking's account (`BookingService.java:1823-1846`; `CancelBookingService.java:246-257`), and a re-booking payment on the same booking row keeps the account (`QueueConsumerService.java:390-397`). Other fields carry over the same way: the "CSP ever acted", "customer chose the date" and "breached at the customer's date" flags (set once, `BookingLifecycleService.java:119-121, 541-548, 650-653`; read `:302, 673, 783, 833`), which change the delay message, freeze the promised date and suppress the slot-day check-ins of the new booking.
- **Effect:** When the old payment is more than 5 (or 14) days back, the new schedule time is already past. The schedule is one-time per account and event, replaced on conflict (`LifecycleEventScheduler.java:35-51, 65-67`; `EventBridgeSchedulerService.java:33-108`). If the scheduler fires a past time at once, the auto-close finds PAID_NOT_CONFIRMED and a live status, cancels the new paid booking with a full refund and sends a system cancellation; if it rejects the time, the failure is only logged and the booking has no backstop. Which happens is outside the code.
- **Changes other records:** Customer booking state (carried across bookings); Booking status → UNSERVICEABLE_V2; refunds; Connection and the install task through the system cancellation.
- **Risk to a solution:** Must not add a re-booking path, or rely on the day-5 and 14-day timers as a per-booking backstop, without keying the clock to the booking.

## High

### ISS-BOOKING-17 · A customer cancel records the refund as completed before any refund exists · High
- **Status:** confirmed · **Step:** 06-refund
- **Symptom:** Booking payment status reads COMPLETED_REFUND at the moment of a customer cancel at a serviceable location.
- **Cause:** The customer cancel writes it with the cancel (`CancelBookingService.java:239-244`).
- **Changes other records:** Wiom Hub's refund labels and the chat's refund-status answer, which read it; the refund-started message later moves it back to INITIATED_REFUND.
- **Risk to a solution:** Must not read Booking payment status: COMPLETED_REFUND as money returned.

### ISS-BOOKING-19 · The 14-day cap can cancel an install that is under way · High
- **Status:** confirmed · **Step:** 05-cancellation (bites in `address-to-install`)
- **Symptom:** A customer whose Technician has arrived, or whose Netbox is being set up, gets a cancel and a full refund, and the install stops.
- **Cause:** The cap skips only bookings at NETBOX_CONFIGURED or later, cancelled bookings and final Customer booking states (`BookingLifecycleService.java:692-724`). Its "install under way" deferral reads Customer booking state: WORK_UNDER_WAY, which nothing writes (`BookingLifecycleService.java:726-735`). The cancel sends a system cancellation, so Connection Lifecycle OS moves the connection to PENDING_DEACTIVATION and TAS cancels the install task (`BookingService.java:1785-1791`; `.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1027-1076`).
- **Changes other records:** Booking status, Customer booking state, Connection, the install task.

### ISS-BOOKING-24 · A booking payment recorded after the connection request resets Customer booking state, and the day-5 auto-close then cancels a booking a CSP is working · High
- **Status:** confirmed in code; how often a payment lands after the address needs prod data · **Step:** 01-booking-fee-paid (bites in 04 and in `address-to-install`)
- **Symptom:** A booking whose connection request already went gets "booking incomplete" reminders and, five days after the payment was recorded, is cancelled and refunded, its connection parked and its install task cancelled, even with a Technician named.
- **Cause:** The booking-payment handler runs the group routing first and the first-payment step last (`QueueConsumerService.java:306-345`). The first-payment step writes PAID_NOT_CONFIRMED with no check on the current value and arms the reminders, the day-5 auto-close and the 14-day cap (`BookingLifecycleService.java:77-101`). When the payment is recorded after the request: (a) zero-deposit live groups: the date pick and the address save already sent the request on status CUSTOMER_SLOT_CONFIRMED (ISS-BOOKING-69's order, which the app produces whenever it moves on before the server records the payment); the late payment keeps the status (`QueueConsumerService.java:372-386`), re-sends the date to TAS and runs the latched trigger (`:493-534`), then overwrites AWAITING_CSP_ACTION; (b) the deposit group: a date picked before the payment is recorded parks at SLOT_CONFIRMED_RECHARGE_PENDING (`SlotConfirmationHandler.java:114-125`, a live path), the late payment releases it and fires the request (`QueueConsumerService.java:541-560`), then overwrites the same way; (c) any booking whose address came first. Nothing moves Customer booking state back to AWAITING_CSP_ACTION: CSP acceptance, Technician naming and arrival set only flags (`BookingLifecycleService.java:541-562`; callers `QueueConsumerService.java:950, 1097-1103`). The day-5 auto-close's guards are only the state, a non-negative status and status below NETBOX_CONFIGURED (`:149-200`).
- **Changes other records:** Customer booking state; then Booking status → UNSERVICEABLE_V2, refunds, and a system cancellation that moves Connection: PENDING_INSTALL → PENDING_DEACTIVATION and cancels the install task.

### ISS-BOOKING-32 · The customer app warns that the booking fee will not be refunded, against what the booking service does · High
- **Status:** confirmed · **Step:** 05-cancellation
- **Symptom:** The cancel confirmation says the booking fee will not be refunded; the booking service refunds it in full on every customer cancel.
- **Cause:** The dialog title is chosen when the fee is paid (`CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/ui/CancelBookingReasonScreen.kt:169-184`); the customer cancel refunds the booking payment in full (`CancelBookingService.java:186-231`).
- **Changes other records:** none; the customer decides on the wrong money outcome.

### ISS-BOOKING-35 · Full-row saves with no version lose concurrent booking updates · High
- **Status:** suspected (frequency needs prod data) · **Step:** 01-booking-fee-paid
- **Cause:** Booking writes read the whole row and write it back; queue consumers run in parallel; the cancel deletes and re-inserts the row (`BookingRepository.java:40-158`; `MBookingDao.java:59-100`; `BookingService.java:1645-1646`).
- **Changes other records:** Booking status, Booking payment status, address and date can each vanish.

### ISS-BOOKING-70 · Some address routes write G2_TRIGGERED and say "booking confirmed" without sending the connection request · High
- **Status:** confirmed · **Step:** 03-address (also 04)
- **Symptom:** The customer is told the booking is confirmed; no connection exists; for a live group the request cannot be sent afterwards unless a later date pick writes CUSTOMER_SLOT_CONFIRMED back.
- **Cause:** The location-change route writes G2_TRIGGERED over any status when the booking is paid and the address has a street, sends the booking-confirmed message, and sends no request (its routing call is commented out) (`AddressService.java:529-577, 744-805`; routes `controller/AddressController.java:68-78`, `controller/bookingV2/AddressControllerV2.java:46-59`). The older update route writes G2_TRIGGERED and hands the booking to the retired Genie allocation queue instead of Connection Lifecycle OS (`BookingService.java:1457-1530`). The live groups' request trigger fires only from CUSTOMER_SLOT_CONFIRMED or CX_CONFIRMED_BUT_SLOT_BREACHED (`AddressService.java:1129-1140`), so a live booking moved to G2_TRIGGERED does not send it until a date pick writes CUSTOMER_SLOT_CONFIRMED again.
- **Changes other records:** Booking status; Customer booking state stays PAID_NOT_CONFIRMED, so the day-5 auto-close cancels it.

### ISS-BOOKING-73 · The customer is told the booking is confirmed and an engineer is being found whether or not the connection request was accepted · High
- **Status:** confirmed · **Step:** 04-connection-request
- **Symptom:** A customer outside every zone, or whose request failed, reads "booking confirmed" and "finding an engineer" and then hears nothing until the 14-day cap.
- **Cause:** On the save route the confirmation card, the support number and the "finding engineer" message go to every slot-first booking with a street, after the request trigger, whatever it did (`AddressService.java:982-1055`). The request's refusal is only logged (`CspConnectionService.java:46-50`).
- **Also:** the timers armed for the request still run on a refused booking: slot-day check-ins saying a Technician is pending, the confirmed-date breach (Booking status → CX_CONFIRMED_BUT_SLOT_BREACHED, a delay message), and a re-pick offer that hits the request latch (`SlotService.java:900-916`; `PartnerDelayedService.java:150-204`; `BookingLifecycleService.java:767-870`; `AddressService.java:1137-1152`).
- **Changes other records:** none; the customer holds a promise nothing keeps.

## Medium

### ISS-BOOKING-75 · The app tells pay-at-install customers "Recharge successful!" for a booking fee · Medium
- **Status:** confirmed · **Step:** 01-booking-fee-paid
- **Cause:** The success screen picks "Recharge successful!" for every zero-deposit group; the pay-at-install groups reach it and paid only the booking fee, their first plan being due on install day (`CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/navigation/BookingNavGraph.kt:4417-4424`; `navigation/SduiBookingActions.kt:320-326`).
- **Changes other records:** none; the customer believes a plan was bought.


### ISS-BOOKING-49 · Wiom Hub's booking search misfiles refunded and cancelled bookings · Medium
- **Status:** confirmed · **Step:** 06-refund. The booking-detail tab's labels are ISS-INSTALL-50.
- **Cause:** The search files every booking with a negative payment status as "Booking Fee Paid" (`wiom-hub/src/containers/user-search/customer/customerhelper.ts:62-70`; `wiom-hub/src/containers/user-search/booking-search/BookingSearch.tsx:141-147`); "Completed Refund" is shown right after a customer cancel, before any refund (ISS-BOOKING-17), and "Refund not eligible" whenever the status is COMPLETED_REFUND with a stored refund amount of zero (`BookingSearch.tsx:150-153`); a system-cancelled booking reads "Booking Amount Verified" until the legacy payment service answers.
- **Changes other records:** none; staff read the wrong money state.

### ISS-BOOKING-50 · Booking fee and refund settings have gaps in Wiom Hub · Medium
- **Status:** confirmed · **Step:** 01-booking-fee-paid
- **Cause:** Refund-config event names are free text; the refund timers they set do nothing when they fire (`wiom-hub/src/containers/booking-refund-config/CreateEditRefundConfigDialog.tsx:175-182`; `RefundService.java:306-310`). The per-region fees that win resolution have no Hub screen, and an unmatched location falls back to a fixed fee silently (`polygon` booking-fee resolution; see `_maintainer/sources.md`).

### ISS-BOOKING-51 · The wrong-address flow continues at an unserviceable location · Medium
- **Status:** confirmed · **Step:** 03-address
- **Cause:** The app proceeds whenever the location call succeeds, whatever its serviceable answer (`CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:3164-3167`).

### ISS-BOOKING-59 · The customer app treats a refused cancel as done · Medium
- **Status:** confirmed · **Step:** 05-cancellation
- **Cause:** The booking service answers a failed cancel with a success status and a failure body; the app ignores the body and reloads the chat (`controller/bookingV2/BookingControllerV2.java:305-317`; `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:3098-3117`).

### ISS-BOOKING-65 · The chat's refund-status reply says "completed" before any refund, then flips back, and can quote ₹0 · Medium
- **Status:** confirmed · **Step:** 06-refund
- **Cause:** The reply reads Booking payment status (`BookingWorkflowStateService.java:244-254`; `config/workflow/BookingStateIntentWorkflowMapping.java:106-128`), which the customer cancel writes as COMPLETED_REFUND at once and the refund-started message sets back to INITIATED_REFUND with no check (`BookingService.java:2674-2688`). The amount is the stored refund amount, else the deposit, else 0 (`service/workflow/impl/CancelRefundVariableBuilder.java:30-45`).

### ISS-BOOKING-71 · An unserviceable customer cancel sends the cancel message twice, the first with a stale amount · Medium
- **Status:** confirmed in code; reachable only for older bookings whose serviceability flag reads false (nothing in the code read writes false: `ServiceabilityService.java:296`, `AddressService.java:1063` write true) · **Step:** 05-cancellation
- **Cause:** The unserviceable path sends the same message twice: once with the stored refund amount, which this path never sets, and once with the booking payment (`CancelBookingService.java:129-136, 155, 180, 266-274`).

### ISS-BOOKING-74 · The day-5 auto-close message quotes the total paid, not the refund requested · Medium
- **Status:** confirmed · **Step:** 05-cancellation
- **Cause:** The message's amount is booking payment plus deposit plus first-plan amount (`BookingLifecycleService.java:200-207, 1010-1025`); the refund sent is booking payment plus installation payment (`BookingService.java:1648-1656`).
### ISS-BOOKING-77 · A Wiom-side partial refund can ask for a negative amount, or fail outright on a zero-fee booking · Medium
- **Status:** confirmed in code; reach limited to the open cancel route and the mark-cancel message, whose live senders are unknown · **Step:** 05-cancellation
- **Cause:** The partial refund request carries the booking payment less the service charge, with no floor (`BookingService.java:1632-1656, 1684-1700`); a fee under ₹15, the ₹10 fallback included (`polygon/src/main/java/com/wiom/polygon/polygon_service/constants/BookingFeeConstants.java:25`), gives a negative amount. A zero-fee booking holds a made-up transaction and no booking payment (`CreateBookingService.java:211-222`), so the subtraction throws after the cancel was saved; the routine returns a failure and the cancellation never reaches Connection Lifecycle OS.
- **Changes other records:** Booking status saved as cancelled while the connection stays live.

## Moved to `address-to-install`

These old ids describe causes that live after the connection request. `address-to-install` carries them under new
ids; this folder cites the new id where the defect bites here.

| Old id | New id | What |
|---|---|---|
| ISS-BOOKING-01 | ISS-INSTALL-15 | The capture-installation-payment handler blanks the booking |
| ISS-BOOKING-03 (install-side writers) | ISS-INSTALL-04 | Booking writers with no progress guard, the date accept included |
| ISS-BOOKING-05 | ISS-INSTALL-01 | Connection Lifecycle OS takes requests and cancellations from anyone |
| ISS-BOOKING-21 | ISS-INSTALL-13 | Deposit refunds recorded but not sent; none on an unserviceable customer cancel |
| ISS-BOOKING-23 | ISS-INSTALL-12 | Wiom Hub exposes the Handshake code and Wi-Fi password |
| ISS-BOOKING-25 | ISS-INSTALL-18 | The connection request and cancellation are fire-and-forget |
| ISS-BOOKING-49 (booking-detail part) | ISS-INSTALL-50 | Wiom Hub's booking detail mislabels statuses |
| ISS-BOOKING-58 (install-day leg) | ISS-INSTALL-16 | Install-day pending payment shown as failed |

