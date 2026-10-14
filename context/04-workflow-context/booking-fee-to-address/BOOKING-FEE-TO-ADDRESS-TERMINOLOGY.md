# Booking fee to address: terminology

Status: DRAFT · As of: 2026-10-14 · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|
| request trigger | The booking service's check that sends the connection request for an I or J group once Booking status reads CUSTOMER_SLOT_CONFIRMED or CX_CONFIRMED_BUT_SLOT_BREACHED and the address has a street; runs once per booking. The code treats sending the request as Booking Confirmed; whether a date comes first differs by booking flow, a design choice of the flow; may change ([step 4](steps/04-connection-request.md)) | `triggerJGroupAllocationIfReady`, latch `g2TriggeredTime`; `onBookingConfirmed`, `publishBookingConfirmedEvent` |
| legacy address gate | The older check that sends the connection request on an address save when the status is below G2_TRIGGERED and the booking is paid (or group G or H) | `triggerG2AfterAddressSubmission`, `evaluateG2ReadinessConditions` |
| paid-not-confirmed reminders | Reminder messages while Customer booking state reads PAID_NOT_CONFIRMED | `PAID_NOT_CONFIRMED_REMINDER` (`C-08`) |
| day-5 auto-close | Cancel with refund a set number of days after the first-payment time on the customer account's record, if Customer booking state still reads PAID_NOT_CONFIRMED | `PAID_NOT_CONFIRMED_AUTO_CLOSE` (`C-09`) |
| 14-day cap | Cancel with full refund a set number of days after the same first-payment time | `LIFECYCLE_CAP_CLOSURE` (`C-05`); deferral `C-06` |
| older 14-day refund entry | A second cancel-with-refund armed by every booking payment; while the install is under way it re-arms once, and its second firing cancels unless the install is done or the Netbox signal exists (values: `02-lifecycles.md`, Clocks) | refund booking entry, `AUTOMATIC_REFUND`, queue key `BOOKING_AUTOMATIC_REFUND` |
| zero-action window | Check a set time after the connection request (fires in `address-to-install`) | `LIFECYCLE_ZERO_ACTION_WINDOW` (`C-01`) |
| slot-day check-ins | Messages at 09:00 and 15:00 India time on the install date | `LIFECYCLE_SLOT_DAY_MORNING`, `LIFECYCLE_SLOT_DAY_AFTERNOON` |
| request expiry | Connection Lifecycle OS ends a connection still REQUESTED after a set time and sends the booking service a closure | `P75`, `P75_REQUEST_EXPIRY`, closure reason `CL_DEACTIVATION_P75` |
| retired refund timers | Configurable refund timers per stage, days set in Wiom Hub's Booking Refund Config; their handler does nothing | `handleConfigurableRefunds`, table `booking_status_wise_refund_config` |
| journey reminders | Address and date reminder ladders armed after payment; each rung sends nothing | `JOURNEY_GUARDIAN_ADDRESS_ORPHAN`, `JOURNEY_GUARDIAN_SLOT_ORPHAN` |
| install date window | The dates the post-payment date page offers (rule: step 2) | `SLOT_FIRST_PICKER_PLANNING_DAYS`, `SLOT_BUFFER_DAYS`, cutoff `SAME_DAY_INSTALL_CUTOFF_HOUR_IST` |
| full-refund rule | The rule that decides whether a Wiom-side or system cancel refunds the booking payment in full (rule: step 5) | `isFullRefund`, `shouldFullRefund`, `unserviceable` |
| service charge | What a partial refund keeps (value: `02-lifecycles.md`, Measures) | `bookingServiceCharge`, `BOOKING_SERVICE_CHARGE` |
| fee resolution | The polygon service's choice of the booking fee for a location: an enforced region row, a region-and-group row, a default-region row, the base category fee, or ₹10 | `resolveV4`, `DEFAULT_FEE_VALUE` |

## 2. Business branches and actions

| Plain name | Who acts | Meaning | Identifier |
|---|---|---|---|
| booking payment | Customer | The payment made before the date page: the booking fee, or for J3 and J2 the first plan (step 1) | payment key `bookingPayment`, queue key `BOOKING_CAPTURE_PAYMENT` |
| booking-payment message | Legacy payment service | Tells the booking service a booking payment landed | `BOOKING_CAPTURE_PAYMENT` with `extraData` |
| deposit and first plan payment | Customer, group H | One payment for both, on install day | `bookingWithSDPayment` |
| date accept | Customer | The date page's confirm; also the legacy "confirm the proposed date" | route `slots/accept`, `slotAccepted`, `confirmSlot` |
| slot-confirmed message | Booking service | Sends the chosen date to TAS | `BOOKING_SLOT_CONFIRMED` |
| connection request (word: Operational Terminology §7.2) | Booking service | Its message to Connection Lifecycle OS, with the ranked CSP list | `CONNECTION_REQUEST`, plan number `paygPlanIdString` |
| customer cancellation | Booking service | Tells Connection Lifecycle OS a booking was cancelled; its source decides whether TAS records a customer or a system cancel | `USER_CANCELLATION`, `USER_INITIATED`, `SYSTEM_INITIATED` |
| customer cancel | Customer | The cancel from the customer app, with a reason | route `booking/cancel`, `CancelBookingService`, reason types `process_unclear`, `high_price`, `no_need_now`, `wrong_address`, `delay`, `other` |
| Wiom-side cancel | Booking service callers | The shared cancel used by the open cancel route, the mark-cancel and mark-unserviceable messages, every timer and closure | `cancelBooking`, route `CancelBooking`, keys `BOOKING_MARK_CANCEL`, `BOOKING_MARK_UNSERVISABLE` |
| closure | Connection Lifecycle OS to the booking service | Close the booking with a full refund: tries exhausted, no CSP findable, or the request expiry | `BOOKING_INSTALL_CLOSURE_EXHAUSTED`, `BOOKING_CONNECTION_DEACTIVATED` |
| task-cancelled message | TAS to the booking service | An install ended. A missing "further attempts" flag reads as final, and a final one closes the booking with a full refund as a closure does; with further attempts the booking service logs it and acts on nothing else | `BOOKING_INSTALL_TASK_CANCELLED`, `furtherAttemptsExpected` |
| refund request | Booking service | One message per leg to the legacy payment service (System Terminology §9). The customer backend sends the same two message types for plan refunds, which `recharge-to-isp-renewal` calls a recharge refund: one message type, two senders and purposes | `REFUND_TRANSACTION`, `CUSTOMER_PARTIAL_REFUND`, queue `payment.fifo` |
| refund started, refund completed | Legacy payment service | Results for a refund; the booking-fee leg asks for the first, the other legs ask for a key the booking service drops | `BOOKING_REFUND_INITIATED`, `REFUND_COMPLETED`; dropped `REFUND_STARTED` |
| call request | Customer | A request for a call instead of cancelling | route `callback-request`, table `cancel_booking_call_request` |
| refund-status answer | Booking service (chat) | The chat's reply to "check refund status" | `checkRefundStatus`, states `CANCEL_REFUND_INITIATED`, `CANCELLED_REFUND_COMPLETED` |
| location-change route | Customer app | Saves an address with its location from the edit and wrong-address flows | route `address/change`, `UpdateBookingAddressWithLocation`, chat action `addressScreen` |
| address save route | Customer app | Saves the address from the chat's address request | route `address/save`, chat action `openAddressScreen` |
| plan refund by transaction | Wiom CX team | See `recharge-to-isp-renewal` terminology (there: recharge refund), which owns plan refunds (owner ruling, 2026-10-09). Here: Wiom Hub's per-bill refund on Plan and Billing, which can refund a booking payment that carries the first plan | `RefundByTransaction` |

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|
| Booking refund timer | Booking service | The stage that last armed a retired refund timer | `booking_state` |
| Customer booking state | Booking service | What the customer is told; the clock for the cancel timers | `lifecycle_state`, `BookingLifecycleState` |
| install marker | Booking service | The last install signal on the booking; a cancel clears it | `integration_point` |
| refund amount | Booking service | The last refund amount a refund-completed message reported | `bookingRefundAmount` |
| deposit refund amount | Booking service | Written on every cancel of a booking with a deposit paid, sent or not | `sdRefundAmount` |
| ranked CSP list | Booking service, from Genie serviceability | The CSPs the connection request offers; filled by the stage-G1 serviceability check, or at the request when missing | `rankOrderPartners`, `/get-promise`, `candidateCsps`, `G1PromiseService`, `ensureRankOrderForJGroup` |
| total paid | Booking service | Booking payment plus deposit plus first-plan amount, quoted at the day-5 auto-close | `calculateTotalPaid` |

### Booking groups

What a booking group is: Operational Terminology §7.2. The booking service stores the group on the booking; the
customer app settles it (identifiers: `group_name`; app experiment `cost_breakdown_flow`, split key
`BOOKING_FLOW_SPLIT_I3J4J5`, compiled default `J5N`; server set `BookingGroupName`). Money and dates per group:
[step 1](steps/01-booking-fee-paid.md). A payment can change a booking's group.

| Code | New bookings? | What it does |
|---|---|---|
| I3 | Live (August 2026) | Booking fee at booking; the customer picks the date right after paying; customer security deposit on install day; the first plan free, given as extra internet days: the Acquisition Offer. Shares J3's server-driven journey and differs from it only in the deposit |
| J3 | Live (August 2026) | The booking payment is the price of the first plan the customer picks (booking fee 0); no deposit; the customer picks the date right after paying |
| J4N | Live (September 2026) | Booking fee at booking; no deposit; the first plan picked and paid on install day; an itemised checkout. For new customers: an offers page shows the Acquisition Offer before checkout |
| J4R | Live (September 2026) | J4N for existing Wiom customers: a price list in place of the offers page |
| J5N | Live (September 2026); the compiled default | J4N with the location asked later: after the OTP, the stage-G1 serviceability check runs silently and its verdict comes at the last pricing page |
| J5R | Live (September 2026) | J5N for existing Wiom customers |
| J4, J5 | Drawn, then resolved | The family keys the app draws; whether the customer is new or existing picks the N or R half |
| I1 | Retired (July 2026); folded onto I3 | I with a Netbox explainer before the details |
| J2 | Retired; July to August 2026 bookings only; folded onto J3 | The first plan as the booking payment; the customer picks the date before paying, and the date is held until the payment lands |
| J1 | Never had a live booking | Declared beside J2; the code leaves it out of the stage-G1 ranked CSP list |
| I | Retired (June 2026); folded onto I3 | E's flow without the offer popup; booking fee, deposit, the customer picks the date |
| G, H | Older bookings and app builds | F's education flow with no payment before the Wi-Fi name; nothing paid at booking; the ranked CSP list made at booking. G pays its first plan once the date is agreed (the date is held until then); H pays the deposit and the first plan together on install day |
| C, D, E, F | Older bookings and app builds | Booking fee at booking, customer security deposit on install day, the CSP proposes the date. C and D test the cost breakdown page; E skips it, with an offer popup and a pre-selected offer plan; F shows the full first-plan choice |

Sets of groups the folder names. Each set is defined by the codes it contains. The codes are how flows are counted
for measurement, so a sentence about one group's behaviour names that group's code, not a set.

| Set | Codes | What they share |
|---|---|---|
| live groups | I3, J3, J4N, J4R, J5N, J5R | What every new booking runs today: pay first, then pick the date |
| I groups | I, I1, I3 | Charge a customer security deposit; the first plan is free, given as extra internet days: the Acquisition Offer |
| J groups | J2, J3, J4N, J4R, J5N, J5R (and J1, and the family keys J4, J5 before they resolve) | No customer security deposit; the success screen says "Recharge successful!" |
| live J groups | J3, J4N, J4R, J5N, J5R | Reach CUSTOMER_SLOT_CONFIRMED at the payment, with no date yet |
| J4 and J5 groups | J4N, J4R, J5N, J5R | Pay the first plan on install day; the code calls them the J4 family |
| I and J groups | I, I1, I3, J1 to J5R | The customer picks the date; the request trigger serves only these (the code's slot-first set) |
| groups C to H | C, D, E, F, G, H, and bookings with no group | The CSP proposes the date after the request; the legacy address gate sends the request |

## 4. Words that clash

| Code word | What it means here | Write |
|---|---|---|
| `LeadStatus`, `LeadPaymentStatus`, "Lead" in Wiom Hub | The booking | booking |
| `SD`, `sdAmount`, "security fee" | The customer security deposit, not the CSP's Security Deposit | customer security deposit |
| `G2_TRIGGERED` | The legacy address save that sent the connection request; no stage-G2 serviceability check runs there | address saved and request sent |
| `isServiceableAtG2` | The stage-G2 serviceability answer, written by the older location-allocation call; it decides the customer cancel's unserviceable path | stage-G2 serviceability check |
| `G1`, `postBookingG1`, `isServiceableAtG1` | The serviceability check before the booking payment, and its Genie promise that fills the ranked CSP list | stage-G1 serviceability check |
| `CUSTOMER_SLOT_CONFIRMED` | For the live J groups: payment recorded, date maybe not; read as "paid" by the request trigger | CUSTOMER_SLOT_CONFIRMED, saying whether a date exists |
| `RECHARGE` in SLOT_CONFIRMED_RECHARGE_PENDING | Held until any qualifying payment, not only a first plan | date held for payment |
| "booking confirmed" message | The customer's chat message (for groups I, I1, I3 and J1 to J5R, the confirmation card sent at the address save) is meant to mark Booking Confirmed: payment complete, install date selected, address entered, and the booking sent as the connection request. Where the code sends it without a connection request going, that is the divergence: the location-change route sends it and no request; the card goes at every address save with a street whatever the request trigger did, and nothing follows when the request is refused or fails | booking-confirmed message |
| "booking confirmation" in code comments | The request trigger: sending the request, which the code treats as Booking Confirmed. It reads Booking status as the payment; it does not wait for a date, a design choice of the flow; may change (step 4) | Booking Confirmed |
| `UNSERVICEABLE_V2` | Every system cancel, whatever the cause | system cancel |
| `COMPLETED_REFUND` | Also written by the customer cancel before any refund | refund recorded as completed |
| `ROHIT` | The Technician | Technician |
| "recharge" for the booking payment (app's "Recharge successful!") | The J groups' booking payment | booking payment |
| `FREE_PLAN_DAYS`, `usesFreePlanDays` in message variables and code | The free first plan of groups I, I1 and I3, given as extra internet days: the Acquisition Offer (an entitlement extension). A booking with no group also gets `FREE_PLAN_DAYS` in the messages after install, carrying the length of the first plan the customer backend activates; nothing in the code read commits those days at booking (`triggerFreePlanDays` runs at activation), so the code only announces them after install (`address-to-install`) | Acquisition Offer (extra internet days) |
| "welcome" in code names: `WelcomeOfferRewardService`, `triggerJ4OfferOnAddressSaved`, `BOOKING_OFFER_DAYS` | The Acquisition Offer chosen at booking: credited at the booking payment, redeemed when the first plan is activated; for the J4 and J5 groups also announced at the address save. Groups I, I1 and I3 also get theirs as the free first plan (row above) | Acquisition Offer |
| `isJ4Family` | J4N, J4R, J5N and J5R, not J4 alone | J4 and J5 groups |
| `VERIFY_HAPPY_CODE` install marker | The task completion handshake recorded, by happy code | task completion handshake (happy code) |
| `REFUND_IN_PROCESS` chat banner | A Netbox-return refund after install, not a booking refund | (not this workflow) |

## 5. Proposed terms

None open. The three proposed on 2026-10-08 and 2026-10-09 (booking group, legacy payment service, connection
request) were accepted on 2026-10-13 and now live in the global files: Operational Terminology §7.2 and System
Terminology §9.
