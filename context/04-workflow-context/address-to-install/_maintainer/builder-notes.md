# Address to Install · Builder notes

**As of:** 2026-10-09. Detail that changes no design (copy, screens, flags, routing, analytics), kept for the
implementation stage. Paths are relative to the run snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`.
Pointers for most items are in `notes/on-site-install.md` and `notes/allocation-to-failure.md`.

## CSP app (development snapshot)

- Wizard pages s3 (pay-as-you-go), s8c (system info), s15 (ISP renewal audio) and s30 (recharge information) are
  auto-skipped or commented out; the S11 audio overlay is commented out (`wiom-csp-app/feature/installation/.../navigation/InstallationScreen.kt:39-48`;
  `.../navigation/InstallationNavGraph.kt:137-141, 216-220, 367-371, 609-625`).
- After the identity step the CSP app routes by state, fee and the Wi-Fi ready flag: paid and named → s14, paid and
  unnamed → s12 (naming ask), otherwise s8c→s12 (`.../viewmodel/InstallationViewModelNew.kt:1527-1562`).
- The client works out CTAs from state, not the server's allowed actions; unknown states show no banner. A 404 on the
  install detail is treated as a finished, read-only task.
- Optimistic writes: propose date ("waiting for the customer"), assign ("Scheduled today" / "given to {name}"),
  accept (shows waiting for a Technician even for a booking with no date), the "submitted" card after rating.
- The overflow (⋮) menu with Help / Change day / Can't install shows only when the task is customer-scheduled and the
  live rollout cohort reads ROLLOUT (`feature/home/.../ui/TaskDrilldownScreen.kt:610-659`); the whole header is hidden
  while the booking flow is active (`:521-523`).
- `isCustomerScheduled` in the app is groups J1, J2, J3 or a customer-proposed slot (`core/model/.../TaskDetail.kt:324-326`),
  wider than TAS's no-deposit set (J2, J3).
- Date-change reasons are fixed in the app; the server's fifth reason ("other") is never offered; the free-text bounds
  passed to the reason sheet are unused.
- `NetBoxDeclineAssistSheet` and a second same-named `BookingCancelConfirmSheet` have no caller.
- The executor list endpoint takes a skill parameter it does not filter by (`GW/home/service/HomeFacadeService.java:211-225`).
- `POST .../actions/call` and `cancel-onsite` are declared and never called.
- Flags: `booking_decision` (remote flag, default off), `ivr_enable` (default on), `netbox_swap_enabled` (default off).

## Technician's app

- The two "Help" buttons and the optical-power help dial the PTL Trustline number with ACTION_DIAL; no server call.
- The pay-as-you-go page is latch-once and skipped on resume once accepted.
- A failed mark-arrived, a failed selfie capture and a failed device-photo upload are all silent; the device-photo step
  closes only at the speed-test page, after the Netbox ping.
- The router-configuration budget is 298 seconds, then a 2-minute fallback, then a browser-based manual setup (TP-Link
  devices use basic authentication instead of injected credentials); a failed page load shows an endless spinner.
- The ISP account step's office options share the customer's name, number, address and Aadhaar photos over WhatsApp.
- Resume routing prefers the completed step over the state; RATING_PENDING has no resume target.
- After rating, a two-page notice about the end of the retired bonus and a fixed per-task amount with dated pay runs.
- The app declares the Handshake issue and resend routes and never calls them.

## Customer app

- The install-day pending page keeps a 300-second countdown across app restarts; the processing page polls up to 30
  seconds; the payment-status poll runs up to 41 times every 5 seconds.
- The connect page compares only the phone's network name with the saved name; a QA build shows a skip button.
- The two-step naming rail is used by groups I, I1 and every server-driven journey arm (I3, J3, J4N, J4R, J5N, J5R).
- Chat suggestion chips and replies are chosen by the booking service from the booking's state; some state and intent
  pairs are set to send nothing.

## Booking service

- Every queue handler swallows exceptions; the Technician-assigned consumer logs failures at debug level.
- A shared cancel always sends a customer cancellation to Connection Lifecycle OS, even when a closure from Connection
  Lifecycle OS triggered it (the call is refused and the error swallowed).
- The 24-hour auto-verify sends its own "auto-confirmed" message.
- Account creation also publishes a speed-test operation for the Netbox 30 minutes after the Handshake.
- The H plan table maps ₹550 and ₹1480 to plans priced 565 and 1500 (`SdPaymentService.java:36-60`).

## Platform services

- TAS writes the Handshake code to logs; reminders are keyed by connection and sent to the first open task.
- Connection Lifecycle OS maps failure reasons outside its allow-list to "CSP reported failure"; its own install
  deadline handler is a no-op (TAS owns the deadline); the deactivation-complete timer endpoint is a 202 no-op.
- Demand Allocation OS's decline-pattern signal reaches Quality OS and is logged only.
- The attention framework does not subscribe to the task-created event; the full-page push comes from the
  notification service, which fans out to owner, Manager Plus and Manager.
- Quality OS's attributable-reason table is keyed by English display text; whether TAS's reason sheet reads the
  older or newer capture-point table is not settled.

## Wiom Hub

- Booking Detail's CSP accordion reads Connection Lifecycle OS's newest connection for the account; slot fields come
  from the booking's own copy.
- `handleNavigateBooking` and `handleNavigateLead` are dead; the booking-detail and lead-detail routes read local
  storage and nothing links to them.

## Interface inventory split (2026-10-09)

Staging rows taken into this folder: all of `csp-app.md`, `csp-app-2.md` (with the unreachable NetBox sheet),
`technician-app.md`, `technician-app-2.md`, `presenters.md`, `customer-app-2.md`; from `customer-app-1.md` the
Installation bill, the two group H summaries and the Chat row; from `wiom-hub.md` Booking Detail and the Change Slot
dialog. Left to `booking-fee-to-address`: `customer-app-1.md`'s Booking details, Checkout, Juspay payment, Mandatory
install-date pick, Cancellation reason, Other cancellation reason, Call-request, Voice recording, Support chat and SDUI
rows; `wiom-hub.md`'s Booking Detail Search, Booking Fee Config (both tabs) and Booking Refund Config.

## Fix pass 1 (2026-10-10)

- **Push-provider events, detail.** The notification service uploads events, not pushes; each carries the task,
  connection and CSP identifiers, and the cancels carry the reason code. The customer-confirmed-date and the CSP's
  install-day events are flagged to bypass quiet hours; the cancels are flagged as belief breaks. The new-task event carries an
  install-task link for the push provider's WhatsApp fallback. Which events have live campaigns, and their words, is
  outside the code.
- **CSP app push routing.** The app routes a new-task push to the full-page push and a payout push to the wallet; the
  celebratory payout dialog was parked on 2026-08-18. A payout push
  missing its amount or Netbox falls back to a plain notification.
- **Technician's app overlay.** The full-screen overlay (`rohit_new_install`) is fed only by the older installation
  service; TAS-era installs reach the Technician's app as plain push-provider notifications, if a campaign exists.
- **CSP app payment page variants.** S12 copy varies by group (deposit I, I1, I3; recharge J4R, J4N; already paid J1,
  J2, J3; generic for the rest, J5N and J5R included); the amount card is commented out. The folder's claim (no
  amount; holds until the Wi-Fi is named) holds in every variant.
- **Exit sheets.** The two customer-reason sheets and the quality warning exist only for rollout CSPs (the rollout
  decline cohort) and only after acceptance; legacy CSPs go straight to the exit.
- **Checker leads rejected in part.** Lead 2 named the install deadline among the upstream cancels that reach the
  notification service; the deadline's failure emits only a timeout event routed to IVR. Lead 6 called the Technician's
  full-screen overlay the receiving side of the Technician-assigned event; push-provider pushes are drawn as plain
  notifications, and the overlay's only sender is the older installation service. Lead 4 called the install-photos
  dialog a working view; at these refs it calls a TAS route that does not exist (ISS-INSTALL-60).
