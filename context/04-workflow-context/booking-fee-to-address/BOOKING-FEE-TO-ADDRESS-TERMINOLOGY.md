# Booking fee to address: terminology

Status: DRAFT · As of: 2026-10-09 · Read with `../USING-WORKFLOW-CONTEXT.md`

The words this workflow uses that the global terminology files don't define. Business and platform words:
`../../00-global-context/Wiom-Operational-Terminology.md` and `Wiom-System-Terminology.md`; they win on any
clash. Each identifier appears here once; the rest of the folder uses only the plain name. States are in
`02-lifecycles.md`, under their code values.

## 1. Rules and timers

| Plain name | Meaning | Identifier |
|---|---|---|
| request trigger | The booking service's check that sends the connection request for a slot-first group once Booking status reads CUSTOMER_SLOT_CONFIRMED or CX_CONFIRMED_BUT_SLOT_BREACHED and the address has a street; runs once per booking | `triggerJGroupAllocationIfReady`, latch `g2TriggeredTime` |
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
| booking payment | Customer | The payment made before the date page: the booking fee, or for the plan-at-booking group and the July 2026 journey the first plan (step 1) | payment key `bookingPayment`, queue key `BOOKING_CAPTURE_PAYMENT` |
| booking-payment message | Legacy payment service | Tells the booking service a booking payment landed | `BOOKING_CAPTURE_PAYMENT` with `extraData` |
| deposit and first plan payment | Customer, group H | One payment for both, on install day | `bookingWithSDPayment` |
| date accept | Customer | The date page's confirm; also the legacy "confirm the proposed date" | route `slots/accept`, `slotAccepted`, `confirmSlot` |
| slot-confirmed message | Booking service | Sends the chosen date to TAS | `BOOKING_SLOT_CONFIRMED` |
| connection request | Booking service | Asks Connection Lifecycle OS for a connection, with the ranked CSP list | `CONNECTION_REQUEST`, ranked list `rankOrderPartners`, plan number `paygPlanIdString` |
| customer cancellation | Booking service | Tells Connection Lifecycle OS a booking was cancelled; its source decides whether TAS records a customer or a system cancel | `USER_CANCELLATION`, `USER_INITIATED`, `SYSTEM_INITIATED` |
| customer cancel | Customer | The cancel from the customer app, with a reason | route `booking/cancel`, `CancelBookingService`, reason types `process_unclear`, `high_price`, `no_need_now`, `wrong_address`, `delay`, `other` |
| Wiom-side cancel | Booking service callers | The shared cancel used by the open cancel route, the mark-cancel and mark-unserviceable messages, every timer and closure | `cancelBooking`, route `CancelBooking`, keys `BOOKING_MARK_CANCEL`, `BOOKING_MARK_UNSERVISABLE` |
| closure | Connection Lifecycle OS or TAS to the booking service | Close the booking with a full refund | `BOOKING_INSTALL_CLOSURE_EXHAUSTED`, `BOOKING_CONNECTION_DEACTIVATED`, `BOOKING_INSTALL_TASK_CANCELLED` |
| refund request | Booking service | One message per leg to the legacy payment service | `REFUND_TRANSACTION`, `CUSTOMER_PARTIAL_REFUND`, queue `payment.fifo` |
| refund started, refund completed | Legacy payment service | Results for a refund; the booking-fee leg asks for the first, the other legs ask for a key the booking service drops | `BOOKING_REFUND_INITIATED`, `REFUND_COMPLETED`; dropped `REFUND_STARTED` |
| call request | Customer | A request for a call instead of cancelling | route `callback-request`, table `cancel_booking_call_request` |
| refund-status answer | Booking service (chat) | The chat's reply to "check refund status" | `checkRefundStatus`, states `CANCEL_REFUND_INITIATED`, `CANCELLED_REFUND_COMPLETED` |
| location-change route | Customer app | Saves an address with its location from the edit and wrong-address flows | route `address/change`, `UpdateBookingAddressWithLocation`, chat action `addressScreen` |
| address save route | Customer app | Saves the address from the chat's address request | route `address/save`, chat action `openAddressScreen` |
| plan refund by transaction | Wiom CX team | Wiom Hub's per-bill refund on Plan and Billing | `RefundByTransaction` |

## 3. Records and measures

| Plain name | Owner | Meaning | Identifier |
|---|---|---|---|
| booking group | Booking service; drawn by the customer app | The variant a booking runs: what is paid when, who picks the date, the first plan ([step 1](steps/01-booking-fee-paid.md)) | `group_name`; app experiment `cost_breakdown_flow`, split key `BOOKING_FLOW_SPLIT_I3J4J5`, compiled default `J5N` |
| deposit group | Booking service | Live group: booking fee at booking, customer security deposit on install day | `I3`; older `I`, `I1` (folded into `I3` for new bookings) |
| plan-at-booking group | Booking service | Live group: the booking payment is priced at the first plan the customer picks; no deposit | `J3` |
| July 2026 journey | Booking service | July to August 2026 bookings only: paid its first plan as the booking payment (like group G), picked the date before paying; folded into the plan-at-booking group, no longer assigned | `J2` |
| pay-at-install groups | Booking service | Live groups: booking fee at booking, the first plan paid on install day, no deposit. Two families, each split by whether the customer is new or existing; the second asks for the location later | `J4N`, `J4R` (family `J4`); `J5N`, `J5R` (family `J5`) |
| zero-deposit live groups | Booking service | The plan-at-booking and pay-at-install groups together | `J3`, `J4N`, `J4R`, `J5N`, `J5R` |
| slot-first groups | Booking service | Groups whose customer picks the date; the request trigger serves only these | `I`, `I1`, `I3`, `J1` to `J5R` |
| legacy groups | Booking service | Older bookings and older app builds: the CSP proposes the date | no group, `C`, `D`, `E`, `F`, `G`, `H`; `J1` never had a live booking |
| Booking refund timer | Booking service | The stage that last armed a retired refund timer | `booking_state` |
| Customer booking state | Booking service | What the customer is told; the clock for the cancel timers | `lifecycle_state`, `BookingLifecycleState` |
| install marker | Booking service | The last install signal on the booking; a cancel clears it | `integration_point` |
| refund amount | Booking service | The last refund amount a refund-completed message reported | `bookingRefundAmount` |
| deposit refund amount | Booking service | Written on every cancel of a booking with a deposit paid, sent or not | `sdRefundAmount` |
| ranked CSP list | Booking service, from Genie serviceability | The CSPs the connection request offers | `/get-promise` |
| total paid | Booking service | Booking payment plus deposit plus first-plan amount, quoted at the day-5 auto-close | `calculateTotalPaid` |

## 4. Words that clash

| Code word | What it means here | Write |
|---|---|---|
| `LeadStatus`, `LeadPaymentStatus`, "Lead" in Wiom Hub | The booking | booking |
| `SD`, `sdAmount`, "security fee" | The customer security deposit, not the CSP's Security Deposit | customer security deposit |
| `G2`, `G2_TRIGGERED`, `isServiceableAtG2` | The address check that sent the connection request on the legacy path; `isServiceableAtG2` decides the customer cancel's unserviceable path | address saved and request sent |
| `CUSTOMER_SLOT_CONFIRMED` | For the zero-deposit live groups: payment recorded, date maybe not; read as "paid" by the request trigger | CUSTOMER_SLOT_CONFIRMED, saying whether a date exists |
| `RECHARGE` in SLOT_CONFIRMED_RECHARGE_PENDING | Held until any qualifying payment, not only a first plan | date held for payment |
| "booking confirmed" message | Sent at the connection request or the address save, whether or not Connection Lifecycle OS accepted it. Not the canonical Confirm | booking-confirmed message |
| `UNSERVICEABLE_V2` | Every system cancel, whatever the cause | system cancel |
| `COMPLETED_REFUND` | Also written by the customer cancel before any refund | refund recorded as completed |
| `ROHIT` | The Technician | Technician |
| "recharge" for the booking payment (app's "Recharge successful!") | The zero-deposit groups' booking payment | booking payment |
| `FREE_PLAN_DAYS`, "free days" in message variables | The deposit group's free first plan, owner-ruled **extra internet days** (never for service-failure compensation) | extra internet days |
| `REFUND_IN_PROCESS` chat banner | A Netbox-return refund after install, not a booking refund | (not this workflow) |

## 5. Proposed terms

| Term | Meaning | For which file | Status |
|---|---|---|---|
| booking group | The variant a booking runs: who picks the install date, what the customer pays when, and the first plan. Each booking carries one; a payment can change it | Wiom-Operational-Terminology.md | Proposed 2026-10-08 |
| legacy payment service | The older payment service the customer app pays through and that receives refund requests (code not in the snapshot); distinct from the payments service in the snapshot | Wiom-System-Terminology.md | Proposed 2026-10-08 |
| connection request | The booking service's request to Connection Lifecycle OS for a connection, the point where `booking-fee-to-address` hands the booking to `address-to-install` | Wiom-System-Terminology.md | Proposed 2026-10-09 |
