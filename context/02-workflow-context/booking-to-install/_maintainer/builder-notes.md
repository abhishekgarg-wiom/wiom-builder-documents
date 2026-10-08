# Booking to Install · Builder notes

**As of:** 2026-10-08. Detail that changes no design (copy, screens, flags, routing, analytics), kept for the
implementation stage. Paths are relative to the run snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`.

## Customer app

- After the booking fee, the journey is a server-driven chat; the app turns message buttons into native screens.
  New messages are signalled through a Firestore document per mobile number; pushes show only in the background
  (`CustomerApp-KOTLIN/app/src/main/java/com/wiom/app/WiomFirebaseMessagingService.kt:25-31`).
- Launch routing order: local payment timers, install status, saved install screen, live SDUI journey, the post-payment
  date page rule, chat for status 13 and above or negative, then by payment status (`AppViewModel.kt:157-571`,
  `LoginViewModel.kt:381-597`). Payment statuses 1 to 5 are treated like paid.
- The booking response model has no Handshake-code field; the code arrives only in chat text.
- Remote config `customer_kotlin_app_config`: `SLOT_UPFRONT_ENABLED` (true), `MASKED_NUMBER_ENABLED` (false),
  `BOOKING_FLOW_SPLIT_I3J4J5` (empty; compiled default arm J5N), `REFUND_AMOUNT` (100, unused), `J2_SHOW_FREE_DAYS`.
- The chat's default booking fee before load is 100 (`ChatViewModel.kt:179`).
- `hideCancelPopup` in a message cancels immediately with a fixed reason (`ChatNavGraph.kt:487-488`).
- The "don't cancel" path triggers the workflow named in the message's context variables.
- Free text goes to both the message orchestrator and the booking service's chat route (unawaited).
- Customer-app masked dialing uses the customer backend's IVR route; fallback support number in several places.

## CSP app

- Wizard screens s3, s8c, s15 and s30 are parked (auto-skipped or commented out) as of 2026-08-18; the
  install-completion credit popup is removed.
- The client works out CTAs from state, not the server's allowed actions; unknown states show no banner.
- Optimistic writes: propose date, assign, recharge proof, and the "submitted" card after rating.
- The payment checklist always shows "Wi-Fi name set" as done; the speed test always says the speed is fine and
  upload is 0.
- A 404 on the install detail is treated as a finished, read-only task.
- `POST .../actions/call` and the reschedule-reasons route are declared and never called.
- Decline reasons come fresh from the server each time, with free-text rules and a coverage-assist check that falls
  back to skip on timeout.
- Flags: `booking_decision`, `booking_decision_banner`, `ivr_enable` (true), `netbox_swap_enabled` (false); server
  fields `csp_acceptance_cohort`, `customer_wifi_ready` (null counts as ready).

## Technician's app

- No bell inbox; opening a delegated task calls accept-assignment silently and swallows errors.
- `bookingPaid` is passed as false when the wizard starts.
- INSTALLATION_REPORTED_FAILED reuses the overdue banner text; the timeline badge is fixed at 1.
- After rating, a two-page notice about the end of the retired Technician bonus and a fixed per-task amount with
  dated pay runs.

## Booking service

- Every queue handler swallows exceptions; SQS listener up to 10 concurrent; Rabbit consumers parallel.
- Group G and H bookings get the Genie promise at create; the slot-first allocation trigger re-fills a missing ranked
  list.
- The H plan table maps ₹550 and ₹1480 to plans priced 565 and 1500 (`SdPaymentService.java:51-60`).
- The older v1 plan-update route has no freeze after payment (`BookingService.java:1910-1925`).
- `lead_squared_state` is written once for field-officer leads and never updated.
- The lifecycle is skipped when the booking has no customer account.
- The welcome-offer reward is credited on the booking payment.
- The 24-hour auto-verify sends its own "auto-confirmed" message.

## Wiom Hub

- The G1/G2 radius screen sends a fixed key in browser code (`wiom-hub/src/api/genie.ts:21`).
- `handleNavigateBooking` and `handleNavigateLead` are dead; the booking-detail and lead-detail routes read local
  storage and nothing links to them.
- Partner Disintermediation decisions have no effect downstream (publish commented out in partner-slot).
- CX refund approver identity comes from the client; approve sends to the queue before saving.

## Other services

- payments-service models booking payment intents and refunds but is not wired into this flow; its prod webhooks
  run in log-only authentication mode and the prod config points an internal endpoint at the test environment.
- IVR: the SmartFlo flow content is outside the code; a list-shaped key-press payload would fail a cast
  (`BroadcastWebhookWrapper.java:30-31`).
- Attention framework: internal routes have no authentication and take the CSP from a header (`main.py:246-247, 345`);
  a comment notes the code-issued event has fired zero times in prod.
- Polygon fee experiments can be activated but resolution ignores them.
- Demand Allocation OS: REALLOCATION_PENDING's dwell sweep re-emits a routing failure every run.
- TAS: reminders are keyed by connection and sent to the first open task; OTP values appear in logs.
- Connection Lifecycle OS: install failure reasons outside an allow-list become "CSP reported failure"; the P76 and
  P77 timers are removed in code.

## Fix pass 2 (2026-10-08): app detail that changes no design

- CSP app: raw label keys show for the on-site-cancel and awaiting-customer-schedule states; the archive link says "older than 7 days" while the feed window is configurable; the "change Technician" label key reads "Continue installation"; the timeline's English bundle says "Connection has cancelled the connection"; the self-assign card text is always Hindi.
- Technician's app: failed step submits are silent on every screen but the Handshake code; selfie, Aadhaar and photo keys are sent before the uploads finish; "100 Mbps" is fixed on the customer-details and ISP-account screens; a REPORTED_FAILED task's contact line reads "Installation complete".
- Customer app: the address voice step saves the address twice; the "booking confirmed" copy says the team will come that day, which nothing guarantees; the chat rating path never opens the store review.
- Wiom Hub: lead-created times are not converted to India time; the Installation Journey timeline breaks on refresh; fee groups with a non-default source have no effect; the refund-config row edit is not permission-gated.
