# Booking fee to address · Builder notes

**As of:** 2026-10-09. Detail that changes no design, for the implementation stage. Code references as in
`sources.md`.

## Payment
- The app sends the reply queue (`booking.fifo`) and key `BOOKING_CAPTURE_PAYMENT` inside the create-transaction call
  to the legacy payment service (`payment-old-service` behind the customer gateway); the app's update-transaction
  call always sends amount 0. The payments service in the snapshot replaces the legacy create-transaction route in
  its comments but nothing in the booking flow calls it.
- The payment handler also: increments a daily booking counter, sends a CleverTap `booking_fee_captured_ct` event,
  updates LeadSquared to BOOKED, ensures the ranked CSP list for J groups, and arms the journey-guardian address
  ladder (whose rungs send nothing).
- `overridePaymentKeyForJ4SdBug` rewrites a deposit key from the J4 and J5 groups to an installation payment.
- QA builds show a "Skip" on some screens (`BuildConfig.IS_QA`).

## Date page
- The date page is the bundled SDUI asset `sdui_j2_slot_selection`, pinned to the asset regardless of remote config.
  Pre-payment it computes dates locally (tomorrow to + 3); post-payment it uses the server list only.
- A duplicate tap on "Confirm day" is dropped while an accept is in flight.
- The accept also: cancels scheduled IVR calls, writes the refund-timer stage, cancels the proposed-date breach timer,
  arms the confirmed-date breach timer, and publishes analytics with the source.
- `SD_PAYMENT_NUDGE` is armed for an unpaid I-group date pick (older path), 240 minutes default.
- **Stale code comments (owner ruling 2026-10-14, B5).** Comments on the date hold for groups I, I1 and I3 say the
  date waits for the "₹300 SD payment" (`BookingGroupName.java:127-131`, `SlotConfirmationHandler.java:119-124`,
  `SdPaymentService.java:120-126`, `PartnerDelayedService.java:169-172`, `BookingWorkflowStateService.java:75-78`).
  They are stale: the customer security deposit is paid on install day. What the code does: the hold applies only
  while no deposit is collected and Booking payment status is below BOOKING_AMOUNT_VERIFIED
  (`SlotConfirmationHandler.java:114-118`), so on the live path it holds the date for the booking payment, which
  releases it (step 2; `02-lifecycles.md`, Booking status). The main files describe that behaviour, not the comments.

## Address
- The first address save (house, street, locality) goes through the save route with no street; the second carries
  the landmark as the street. Both write the refund-timer stage ADDRESS_VERIFIED.
- The request trigger's routing takes a Redis lock (60 seconds) per mobile; a Redis failure proceeds.
- The voice note uploads through a presigned URL and a confirm call; a 403 gives up.
- The Acquisition Offer for the J4 and J5 groups is triggered on the address save (`triggerJ4OfferOnAddressSaved`).

## Connection request
- Connection Lifecycle OS keeps event idempotency for 7 days, drops ranked CSPs it cannot map to CSP ids, and
  seeds zone eligibility best-effort.
- The request carries plan number 22 and `bookingFeeConfirmed=false`; nothing reads the flag.

## Cancel and refund
- The cancel publishes analytics (`CANCELLED`, `REFUND_INITIATED`) to S3, SQL Server and ClickHouse, CleverTap events
  and a Firestore installation event, and updates LeadSquared.
- The group-H refund message in the customer cancel is never chosen: the group is cleared before the check
  (`CancelBookingService.java:203, 226`).
- The app has a "Technician asked me to cancel" dialog whose reason type the booking service does not know; the
  booking service serves no such reason, so the dialog is unreachable.
- The intent classifier's allowed intents for the refund-initiated state omit `checkRefundStatus`; a chip tap still
  reaches the mapped workflow.
- A refund-completed message for a mobile-recharge transaction (`mr_` prefix) is only logged.
- The P75 closure handler cancels all scheduled booking events and deletes the older 14-day entry before cancelling.

## Wiom Hub
- Booking search writes `CustomerModuleData` and `BookingSearchState` to browser storage; two navigation handlers
  are defined but unused.
- Booking Refund Config's edit icon has no permission wrapper.
