# Booking to Install · Issues register

**Status:** DRAFT · **As of:** 2026-10-08. Every known defect, for the implementation stage. Ids are kept for life
and never reused. Critical entries are the source of the workflow steps' design hazards (§6 of each step file); no
other defect appears in the folder. Code references in backticks are relative to the run snapshot
`~/Claude/.workflow-context-runs/2026-10-08/src/`.

Fields: severity · status · home workflow step. Severity: Critical (trust or permission gap, money paid wrongly or
twice, corrupted record), High (flow breaks, stalls or misleads), Medium (real defect, narrow reach or a workaround),
Low (minor gap). Status: confirmed (read in code), needs prod data (code shows it; whether it fires depends on live
settings or traffic), suspected (reasoned from code, one link unread).

## Critical

### ISS-BOOKING-01 · An installation-payment capture message overwrites the whole booking with a blank record · Critical
- **Status:** confirmed in code; needs prod data on whether any sender still sends the message · **Step:** 01-booking-fee-paid
- **Symptom:** A booking loses its name, address, account, group, slot, happy code and deposit fields.
- **Cause:** The booking service's handler for the capture-installation-payment message builds an empty booking object and saves it over the row, which the save writes in full (`booking-service-java/src/main/java/com/wiom/service/impl/BookingCaptureInstallationPaymentService.java:97-104, 147-154`; full-row save `booking-service-java/src/main/java/com/wiom/repository/postgres/BookingRepository.java:40-158`). On the installation leg it also writes an empty booking status.
- **Effect:** A live booking or installed customer becomes a stub; refunds and the install can no longer find their transactions.
- **Risk to a solution:** Must not reuse this handler or send this message. Any new payment path must update fields, never replace the row.

### ISS-BOOKING-02 · Three create paths overwrite a live booking for the same mobile number · Critical
- **Status:** confirmed · **Step:** 01-booking-fee-paid
- **Symptom:** A paid or installed booking reverts to an unpaid one, with status and payment status 0.
- **Cause:** The field-officer lead event inserts a fresh booking with no existence check (`booking-service-java/src/main/java/com/wiom/service/impl/LeadQueueMessageHandler.java:61`, `BookingService.java:340-375`). The booking create call has no guard (`booking-service-java/src/main/java/com/wiom/controller/bookingV2/BookingControllerV2.java:100-110`, `CreateBookingService.java:388-389`). The second lookup call replaces a cancelled booking, wiping its transaction references (`BookingServiceV2.java:135-146`).
- **Effect:** Payments, the refund clock and the CSP task point at a booking that no longer holds them; a later refund result is ignored because no transaction matches (`QueueConsumerService.java:868-888`).
- **Risk to a solution:** Must not treat the mobile number as a safe key for a new booking, or rely on a booking row surviving a re-booking.

### ISS-BOOKING-03 · Booking events carry no progress or cancel guard, so they revive cancelled bookings and roll progress back · Critical
- **Status:** confirmed · **Step:** 01-booking-fee-paid (also 04, 05, 07)
- **Symptom:** A cancelled booking shows a slot, a Technician or a rating; an installed booking reads VERIFIED again. For group G and the plan-at-booking and pay-at-install groups, a repeat booking payment also writes CUSTOMER_SLOT_CONFIRMED and BOOKING_AMOUNT_VERIFIED over later values (`QueueConsumerService.java:482-497`).
- **Cause:** None of these writers checks for a cancelled status or forward progress: a booking payment on an ungrouped booking writes VERIFIED (`QueueConsumerService.java:376-386`); a slot proposal writes SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED (`SlotService.java:844`); slot accept writes CUSTOMER_SLOT_CONFIRMED (`SlotConfirmationHandler.java:201`); slot assign writes INSTALLATION_ROHIT_ASSIGNED when the integration point is empty, as after a cancel (`SlotService.java:84-85, 160`); arrival writes INSTALLATION_ROHIT_ARRIVED (`BookingService.java:2146-2148`); the breach timers write CX_CONFIRMED_BUT_SLOT_BREACHED, SLOT_PROPOSED_DATE_BREACHED and ROHIT_ASSIGNED_BUT_SLOT_BREACHED (`PartnerDelayedService.java:124, 187, 232`); the customer rating writes PARTNER_RATED (`RatingService.java:71`); deposit and installation payments write INSTALLATION_PAYMENT_RECEIVED over a refund status (`SdPaymentService.java:98`, `QueueConsumerService.java:640`).
- **Effect:** A refunded customer can be sent a Technician; a CSP can be told to install a cancelled booking; a redelivered payment message pushes a mid-install booking back to the post-payment chat.
- **Risk to a solution:** Must not read the booking status as monotonic or as proof that a booking is live. Any new writer needs a forward-only, not-cancelled guard.

### ISS-BOOKING-04 · What a payment is for, its amount and the booking group come from the customer app's payload · Critical
- **Status:** confirmed in the booking service; the payment system's own checks are UNKNOWN (code not in the snapshot) · **Step:** 01-booking-fee-paid
- **Symptom:** A payment is filed as booking fee, deposit or installation payment, and can switch the booking's group, on what the app sent.
- **Cause:** The customer app sets the payment key, queue, amount and extra data when it creates the transaction (`CustomerApp-KOTLIN/core/model/src/main/java/com/wiom/core/model/SendOtpRequest.kt:138-189`). The booking service routes on that key (`QueueConsumerService.java:236-293`), stores the paid amount as the deposit (`SdPaymentService.java:117`), and applies a group from the extra data (`QueueConsumerService.java:455`). The group-plan-location call switches the group with no deposit lock or status guard (`BookingServiceV2.java:376-378`); the amounts call writes booking fee and deposit from the request (`BookingServiceV2.java:72-77`).
- **Effect:** A small payment can be recorded as the full deposit; a group switch changes the slot path, the deposit and the free first plan mid-journey.
- **Risk to a solution:** Must not trust the payment key, amount or group from the client. Price and group must come from the server's own record.

### ISS-BOOKING-05 · Connection Lifecycle OS takes connection requests and cancellations from anyone · Critical
- **Status:** confirmed · **Step:** 02-address-and-request (also 08)
- **Symptom:** Any caller can open a connection for a customer, or cancel a customer's install.
- **Cause:** Both routes are listed public and their permission checks are commented out (`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/resources/public-endpoints.yml:43-46`; `.../connection_lifecycle/api/InboundEventController.java:29-30, 209-241`). The source checks compare strings in the body (`.../domain/service/ConnectionGuards.java:63-66`). A cancellation without a connection takes the customer's latest one and never checks that the connection is the customer's (`.../application/impl/InboundEventProcessingServiceImpl.java:1006-1022`).
- **Effect:** A forged cancellation ends a live install and sends TAS a customer cancel; a forged request can occupy allocation.
- **Risk to a solution:** Must not extend these routes or treat a connection event as proof that the customer asked.

### ISS-BOOKING-06 · Anyone can decline or accept an allocation for any CSP · Critical
- **Status:** confirmed · **Step:** 03-csp-allocation
- **Symptom:** A CSP loses a booking it never declined and is barred from that connection.
- **Cause:** Demand Allocation OS's manual accept and decline routes ignore the CSP in the path (`csp-os-yaml/services/csp-demand-allocation-service/src/main/java/io/wiom/csp/demand_allocation/api/AllocationController.java:31-56`; `.../application/impl/AllocationServiceImpl.java:49-55, 268-292`). A decline records a permanent refusal and a cooldown.
- **Effect:** Demand moves away from a CSP on a forged call, and its decline record counts against it.
- **Risk to a solution:** Must not build on these routes, or read an allocation decline as the CSP's own act.

### ISS-BOOKING-07 · The IVR slot-acceptance webhook and Wiom Hub's callback update confirm a slot with no proof · Critical
- **Status:** confirmed · **Step:** 04-slot
- **Symptom:** A slot reads confirmed by the customer when nobody asked them.
- **Cause:** IVR's acceptance webhook has no authentication, and a test route is still live (`ivr-service/src/main/java/com/wiom/customer/handshake/infra/controller/BroadcastCallWebhook.java:22-32`). The booking service confirms the slot on key 1 (`booking-service-java/src/main/java/com/wiom/service/impl/IvrQueueMessageHandler.java:120-153`). The callback update confirms the slot on "call done" and a time, without checking the call's status (`booking-service-java/src/main/java/com/wiom/dto/UpdateBookingCallDetailsRequest.java:39-41`; `SlotController.java:172-200`).
- **Effect:** The CSP gets a confirmed slot and the clock starts for a visit the customer never agreed.
- **Risk to a solution:** Must not treat an IVR or callback confirmation as the customer's own act.

### ISS-BOOKING-08 · TAS install commands check almost nothing about who sends them · Critical
- **Status:** confirmed · **Step:** 05-technician-and-arrival (also 06, 07)
- **Symptom:** A signed-in member of one CSP can submit wizard steps, verify a happy code or rate the customer on another CSP's install; a CSP can name any person as Technician.
- **Cause:** The shared permission check only needs a readable token payload; its policy call is commented out and it never checks the signature (`csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:39-90`). TAS takes the CSP from a header if present, else from the token without verifying it (`.../tas/install/infrastructure/config/CorrelationFilter.java:93-114`). The ownership check passes when no actor is found (`CandidateWorkflowServiceImpl.java:3065-3074`). Steps, happy code and rating skip the ownership check (`StepSubmissionServiceImpl.java:589-593`; `OtpServiceImpl.java:321-324`; `RatingServiceImpl.java:178-184`). The Technician guard applies only to the Technician role (`InstallationGuards.java:306-312`), and the check that a Technician belongs to the CSP is never called (`InstallationGuards.java:100-106`). The CSP gateway lets every install route through, checking only that a token, if sent, verifies (`csp-os-yaml/services/csp-gateway-service/src/main/resources/public-endpoints.yml:64-65`).
- **Effect:** Install progress, the happy code check and the Technician's customer rating can be driven by someone other than the CSP that holds the install.
- **Risk to a solution:** Must not count TAS's named permissions or a recorded Technician as access control; check identity at the CSP gateway from a verified token.

### ISS-BOOKING-09 · A Netbox already deployed at one home can be installed at a second, and the first connection is not ended · Critical
- **Status:** confirmed · **Step:** 06-on-site-install
- **Symptom:** One Netbox serves two connections in the records; the first connection keeps reading active.
- **Cause:** Asset Custody OS's install signal finds the Netbox in any state but returned or damaged, allows DEPLOYED to DEPLOYED, and overwrites the customer and connection (`csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/infrastructure/persistence/NetboxCustodyRepository.java:260-261`; `.../application/impl/InboundEventProcessingServiceImpl.java:400-408`).
- **Effect:** Custody, pickups and loss charges follow the wrong connection.
- **Risk to a solution:** Must not treat a DEPLOYED Netbox as bound to exactly one connection.

### ISS-BOOKING-10 · A failed Netbox bind sends a working, paid customer's connection back to waiting, and seven days later ends it · Critical
- **Status:** confirmed · **Step:** 07-handshake-and-completion (starts at 06)
- **Symptom:** The customer has internet and has paid, yet the connection reads REQUESTED, and a week later DEACTIVATED with its allocation released.
- **Cause:** Asset Custody OS rejects a bind for a Netbox in an unexpected state silently (`.../asset_custody/application/impl/InboundEventProcessingServiceImpl.java:492-501`). At installation confirmed, Connection Lifecycle OS asks whether the Netbox is bound; any error counts as unbound (`.../connection_lifecycle/infrastructure/adapter/HttpAcsBindingAdapter.java:40-66`) and the connection goes back to REQUESTED, adding one install try without checking the limit (`.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:342-375`). Demand Allocation OS and TAS ignore that move (`.../demand_allocation/application/impl/InboundEventProcessingServiceImpl.java:482-489`; `.../tas/install/application/impl/InboundEventProcessingServiceImpl.java:402-405`). The request-expiry timer then deactivates the connection (`.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:938-982`). The booking service skips its cancel and refund because the Handshake is recorded (`booking-service-java/src/main/java/com/wiom/service/impl/ConnectionDeactivatedService.java:64-75, 118-122`).
- **Effect:** A working customer whose connection record reads DEACTIVATED: Connection Lifecycle OS, Demand Allocation OS and Customer Access Entitlement OS treat it as ended; no refund and no reinstall signal. (Corrected 2026-10-08 fix pass: the earlier text said the customer was refunded.)
- **Risk to a solution:** Must not rely on Connection: ACTIVE following a Handshake, or on Connection: DEACTIVATED meaning no customer is served.

### ISS-BOOKING-11 · Deposit payments from the zero-deposit groups are taken and never refunded · Critical
- **Status:** confirmed in the booking service; whether the payment system refunds on its own is UNKNOWN · **Step:** 06-on-site-install
- **Symptom:** A customer in a zero-deposit group pays a deposit; the booking shows nothing paid.
- **Cause:** The booking service rejects a deposit payment for the zero-deposit slot-first groups and leaves the payment record in the payment system "for reconciliation", with no refund and no message (`booking-service-java/src/main/java/com/wiom/service/impl/SdPaymentService.java:84-96`). Nothing in the snapshot reconciles it.
- **Effect:** Money taken and held with no owner. Reach is narrow on the live groups: the plan-at-booking group is never asked for a deposit, and the app's deposit key from a pay-at-install group is read as an installation payment.
- **Risk to a solution:** Must not assume every captured payment is recorded on the booking.

### ISS-BOOKING-12 · First-plan activation has no duplicate check, so a second run creates a second plan · Critical
- **Status:** suspected (no duplicate check confirmed; whether plan creation runs twice in prod needs prod data) · **Step:** 06-on-site-install
- **Symptom:** A customer gets two first plans from one install.
- **Cause:** The customer backend has no check on the transaction reference, and mints a new one per call when none is passed (`customer-java/src/main/java/com/wiom/service/impl/InternetActivationService.java:152-298`). Ungrouped bookings pass none; grouped bookings pass the booking transaction, which the customer backend does not check either (`booking-service-java/src/main/java/com/wiom/service/impl/CreatePlanService.java:325-337`). Plan creation can run from the create-plan message and from the plan route.
- **Effect:** Free days granted twice; revenue counts can double.
- **Risk to a solution:** Must not run plan creation more than once without a stable key checked by the customer backend.

### ISS-BOOKING-13 · The Handshake code never changes and the booking service's check has no try limit · Critical
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Symptom:** An install can complete with no customer present.
- **Cause:** The code is 4 digits, made once and never changed, and a cancel does not clear it (`booking-service-java/src/main/java/com/wiom/service/impl/CreateSignalService.java:81, 196`; `BookingService.java:2519-2534`). The booking service's own check has no try limit and takes the code in the address of a read request (`booking-service-java/src/main/java/com/wiom/controller/BookingController.java:193`; `bookingV2/BookingV2Controller.java:32`); any caller who reaches it can try all codes. Through the apps, TAS stops after 3 wrong codes (code default) and only a resend, which no app sends, resets the count without a new code (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/OtpServiceImpl.java:79, 103-104, 305-306`). A repeat customer rating re-sends the code for every group but the deposit group (`booking-service-java/src/main/java/com/wiom/service/impl/RatingService.java:80-103`). TAS writes the code to logs (`.../tas/install/infrastructure/adapter/I2e1BookingHappyCodeOtpAdapter.java:51, 54`).
- **Effect:** The Handshake from customer to Technician does not prove the customer was there; connection activation, Netbox deployment and the CSP's install payout follow it.
- **Risk to a solution:** Must not treat a passed Handshake code as the customer's confirmation until the booking-side check is limited and the code rotates.

### ISS-BOOKING-14 · After the 24-hour auto-verify, the booking service accepts any happy code · Critical
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Symptom:** TAS completes the install whatever code the Technician types.
- **Cause:** The booking service marks the happy code verified on its own 24 hours (code default) after the Wi-Fi password is set, or after plan creation for customer-picked slots (`CreateSignalService.java:133-163`; `CreatePlanService.java:339-362`; `BookingService.java:856-880`). Its check returns verified for an already-verified booking before comparing the code (`BookingService.java:697-701`), and TAS asks that check (`.../tas/install/infrastructure/client/BookingServiceClient.java:41-70`).
- **Effect:** The booking reads installed with no act by the customer or Technician, and any code then moves TAS to RATING_PENDING, activates the connection and starts the payout chain.
- **Risk to a solution:** Must not treat the booking's happy-code flag, or TAS's success, as a Handshake.

### ISS-BOOKING-15 · An upstream cancel can close an install after the connection is active and the payout has started · Critical
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Symptom:** A working connection whose install task reads CANCELLED_BY_UPSTREAM.
- **Cause:** TAS activates the connection and starts the payout chain at the Handshake but leaves the install task non-final in RATING_PENDING, with no timer, and an upstream cancel (reallocation, enforcement, exit, system deactivation) is allowed from there (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/domain/service/InstallationStateMachine.java:191-192, 358-377`). A customer cancel cannot reach it: Connection Lifecycle OS refuses a cancellation once the connection is ACTIVE (`.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1024-1076`); no app sends the on-site cancel. Quality OS then overwrites the on-time outcome (`csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/application/impl/InboundEventProcessingServiceImpl.java:581-601`).
- **Effect:** One install has two final records; quality and payout disagree.
- **Risk to a solution:** Must not read Install task: CONNECTION_ACTIVE as the only completion, or a cancelled install as unpaid.

### ISS-BOOKING-16 · Each payout credit forgives the CSP's correction debt and still pays in full · Critical
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Symptom:** A CSP with a negative correction balance receives the full install payout, and the debt shrinks by the same amount.
- **Cause:** Compensation OS works out a net amount and moves the correction balance by that deduction (`csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:102-114`), but writes the ledger credit (`:123`) and the payout-credit event (`:177-178`) with the full base amount; the net amount is never used. Only this ISP-renewal-confirmed handler touches the balance; the recovery payout does not.
- **Effect:** money paid wrongly twice over: the debt is cleared without being collected, and the full payout lands. The same handler books ISP renewal payouts; the recharge-to-isp-renewal folder records the same defect as ISS-RECHARGE-48.
- **Risk to a solution:** must not rely on correction balances to recover wrong payouts, or route more money through confirmations, until the credit uses the net amount.

### ISS-BOOKING-18 · Several cancel paths each send a refund, with no already-cancelled guard · Critical
- **Status:** confirmed in the booking service; whether the payment system refuses a second refund is UNKNOWN · **Step:** 08-cancellation-and-refund
- **Symptom:** One booking sends two or more refund requests.
- **Cause:** The shared cancel has no guard on the current status and leaves the payment status as it was (`BookingService.java:1605-1821`). The 14-day refund entry and the 14-day cap closure both fire and most cancels leave them armed (`RefundService.java:63-66, 198-283`; `BookingLifecycleService.java:702-749`); the connection-deactivated handler checks only a negative payment status (`ConnectionDeactivatedService.java:111-115`); a customer cancel and a Wiom-side cancel can both run. The installation payment is refunded in full on every run (`BookingService.java:1733-1750`).
- **Effect:** Refunds paid twice if the payment system does not stop them.
- **Risk to a solution:** Must not add a cancel or refund path without one shared idempotent refund record.

### ISS-BOOKING-20 · An open route can fire the cap closure, and a status route writes any value · Critical
- **Status:** confirmed; network reach UNKNOWN · **Step:** 08-cancellation-and-refund
- **Symptom:** A booking is cancelled and refunded, or set to any status, by a call nobody authorised.
- **Cause:** The scheduled-event route has no key check while its siblings do (`booking-service-java/src/main/java/com/wiom/controller/EventExecutionController.java:66-71`). The status update route writes any number or name with no check (`BookingController.java:470`; `BookingService.java:1946-1997`).
- **Effect:** Refunds and status changes by anyone who can reach the booking service.
- **Risk to a solution:** Must not expose either route further or rely on them for operations.

### ISS-BOOKING-21 · Deposit refunds are recorded but not sent, and never sent on an unserviceable cancel · Critical
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Symptom:** The booking shows a deposit refund amount; the customer never gets the deposit back.
- **Cause:** The shared cancel records the deposit refund whenever a deposit was paid but sends it only on a full refund (`BookingService.java:1755, 1831-1832`). A customer cancel at an unserviceable location refunds the booking fee and installation payment but not the deposit (`CancelBookingService.java:141-182`). The payment system's acknowledgement for deposit and installation refunds uses a key the booking service drops (`QueueConsumerService.java:225-231`; `BookingQueueKey.java:12-34`).
- **Effect:** Customers lose the deposit; nobody sees whether a deposit or installation refund ever started.
- **Risk to a solution:** Must not read the stored deposit refund amount as money sent.

### ISS-BOOKING-22 · Group H's booking-fee refund targets a made-up transaction, and the first plan's transaction can be refunded twice · Critical
- **Status:** confirmed in code; refund limits in the payment system UNKNOWN · **Step:** 08-cancellation-and-refund
- **Symptom:** A refund request for a transaction that does not exist; or the booking-fee transaction refunded by both the booking cancel and a customer plan refund.
- **Cause:** For group H the deposit payment replaces the booking transaction with a made-up reference (`SdPaymentService.java:106-112`), which the cancel then refunds (`BookingService.java:1683-1708`). For the grouped bookings, the first plan carries the booking-fee transaction (`CreatePlanService.java:328-340`), and the customer backend's plan refund refunds a share of that transaction, checking only its own table (`customer-java/src/main/java/com/wiom/service/impl/PlanRefundService.java:601-616`).
- **Effect:** Refunds miss or double. The double refund needs a plan record for the transaction, so it is possible only for a booking cancelled after first-plan activation (the speed test); Plan and Billing hides "Initiate refund" on the first bill, but only in the browser, and the raise-by-device path uses the active plan's transaction (`customer-java/src/main/java/com/wiom/service/impl/PlanRefundService.java:255-268, 553-563, 605-610`; `wiom-hub/src/containers/user-search/customer/customer-detail/PlanAndBilling.tsx:207-232, 800-826`).
- **Risk to a solution:** Must not refund the booking fee from two systems, or key refunds on a transaction the booking service may have replaced.

### ISS-BOOKING-23 · Wiom Hub exposes the Handshake code, Wi-Fi password and customer address with weak access control · Critical
- **Status:** confirmed · **Step:** 07-handshake-and-completion (also 01)
- **Symptom:** Any signed-in Wiom Hub user can open any screen by its address; the booking search keeps the happy code and Wi-Fi password in the browser; anyone can look up a name and address by mobile number.
- **Cause:** Wiom Hub mounts every route for any signed-in user (`wiom-hub/src/routes/RouteGuards.tsx:5-14`; `wiom-hub/src/containers/dashboard/Dashboard.tsx:408`). The booking fetch returns the code and password (`booking-service-java/src/main/java/com/wiom/dto/FetchBookingResponse.java:228, 234`), and the Hub stores the whole response in session storage (`wiom-hub/src/containers/user-search/booking-search/BookingSearch.tsx:102-105`). The Installation Journey screen calls a CSP gateway route that needs no sign-in (`wiom-hub/src/api/csp-gateway-service.ts:585-649`); TAS's candidates-by-executor route is open too (`csp-os-yaml/services/csp-gateway-service/src/main/resources/application.yml:51-63`).
- **Also:** Wiom Hub's Attention Centre deactivate check always passes (`wiom-hub/src/containers/csp/event-dashboard/EventDashboard.tsx:46`) and Manual Send has no permission check (`wiom-hub/src/containers/csp/manual-send/ManualSend.tsx`); the attention framework checks one shared key (`csp-attention-framework-service/admin_routes.py:52-57`), so any Hub user can clear or push CSP attention items (bell inbox and pushes; home-feed install cards come from TAS and are not affected). Per-bill "Initiate refund" raises and starts a plan refund with no approval, its permission checked only in the browser (`customer-java/src/main/java/com/wiom/service/impl/PlanRefundService.java:179`; `wiom-hub/src/containers/user-search/customer/.../PlanAndBilling.tsx:809`).
- **Effect:** Anyone with the code can complete the Handshake; customer data leaks.
- **Risk to a solution:** Must not show or send the happy code to anyone but the customer, or build on these open routes.

### ISS-BOOKING-54 · Customer access starts blocked with no entitlement, because the first plan's confirmation arrives before the record exists · Critical
- **Status:** confirmed in code (ordering); what the block does to the customer's internet is UNKNOWN · **Step:** 07-handshake-and-completion (the plan is made at 06)
- **Symptom:** A newly installed customer with a free or paid first plan reads CAEO_STATE_BLOCKED with no customer entitlement end.
- **Cause:** the first plan is activated at the install's speed-test step; the customer backend publishes *recharge paid* (`customer-java/src/main/java/com/wiom/service/impl/InternetPlanProcessor.java:334-345, 1043-1047`), the bridge service forwards it and Customer Recharge Validator sends *recharge confirmed* for the customer's newest connection whatever its state (Connection Lifecycle OS lists connections newest first and the validator takes the first: `csp-os-yaml/services/csp-connection-lifecycle-service/.../api/InternalConnectionQueryController.java:89-99`; `csp-os-yaml/services/csp-crv-service/.../domain/service/CustomerRechargeGuards.java:94-103`). Customer Access Entitlement OS drops it when no record exists (`csp-os-yaml/services/csp-customer-access-service/.../application/impl/InboundEventProcessingServiceImpl.java:455-466`), and creates the record only at the first connection activation, after the Handshake, as CAEO_STATE_BLOCKED with no customer entitlement (`:53-110`).
- **Effect:** a corrupted record: Customer access contradicts the customer's plan until a later paid recharge. No proactive supply obligation can open (it needs a customer entitlement end after the window end) and no reactive one on a pause, so the CSP gets no ISP renewal task for a paying customer's first window. The recharge-to-isp-renewal folder records the same defect as ISS-RECHARGE-12.
- **Risk to a solution:** must not rely on the first plan opening Customer access, or on CAEO_STATE_BLOCKED meaning the customer has no entitlement.

### ISS-BOOKING-58 · The customer app calls a pending payment failed and offers a retry, so a customer can pay twice · Critical
- **Status:** suspected (app behaviour confirmed; whether the payment system refunds the first payment is UNKNOWN) · **Step:** 01-booking-fee-paid (also 06)
- **Symptom:** After the pending countdown the customer sees "failed, money back in 4 to 7 days" and pays again; both payments can land.
- **Cause:** The pending screen goes to the failed screen when its 5-minute timer ends, whatever the payment's real state, and the failed screen's button retries (`CustomerApp-KOTLIN/feature/booking/src/main/java/com/wiom/feature/booking/navigation/BookingNavGraph.kt:4375-4379, 4450-4497`; deposit screens mirror it). No Wiom code refunds a payment that settles later; the booking service records the latest transaction and refunds only what it holds (`booking-service-java/src/main/java/com/wiom/service/impl/QueueConsumerService.java:388-447`; `BookingService.java:1683-1708`).
- **Effect:** The customer can pay the booking fee or deposit twice, and a later cancel refunds only one.
- **Risk to a solution:** Must not treat the app's "failed" as no payment, or add retries without a single payment record per purpose.

### ISS-BOOKING-68 · A customer's re-picked date reaches the booking but not the install task, splitting the record · Critical
- **Status:** confirmed · **Step:** 04-slot (also 05)
- **Symptom:** The customer is told one install date; the CSP's card, the Technician's list and TAS's deadline hold another. The booking reads as if no Technician were named.
- **Cause:** The booking service's slot accept has no status check: it writes the new date, moves Booking status back to CUSTOMER_SLOT_CONFIRMED (even from INSTALLATION_ROHIT_ASSIGNED) and sends *slot confirmed* (`booking-service-java/src/main/java/com/wiom/service/impl/SlotConfirmationHandler.java:60-100, 210-236, 372-397`). TAS applies that message only at AWAITING_CUSTOMER_SLOT_CONFIRMATION, ASSIGNED, AWAITING_SLOT_PROPOSAL or AWAITING_CUSTOMER_SCHEDULE; at AWAITING_TECHNICIAN_ASSIGNMENT or later it logs an "idempotent no-op" (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:268-309`; `.../application/impl/InboundEventProcessingServiceImpl.java:767-812`). The chat offers the re-pick after a confirmed-date or no-arrival breach.
- **Effect:** Two systems hold different install dates for one booking; the booking's breach timers and messages run on a date the Technician does not hold, and its status loses the Technician.
- **Risk to a solution:** Must not treat the booking's date or status as the task's after a Technician is named; a re-pick must reach TAS or be refused.

## High

### ISS-BOOKING-17 · A customer cancel records the refund as completed before any refund exists · High
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Symptom:** Booking payment status reads COMPLETED_REFUND at the moment of cancel.
- **Cause:** The customer cancel writes it with the cancel (`booking-service-java/src/main/java/com/wiom/service/impl/CancelBookingService.java:239-243`).
- **Effect:** Wiom Hub and every check that reads refund status see a refund done; a failed refund is never noticed. The payment system's later results overwrite it only when a transaction matches.
- **Severity note:** moved from Critical to High in the 2026-10-08 fix pass: the refund requests are still sent; the field misleads.
- **Risk to a solution:** Must not read Booking payment status: COMPLETED_REFUND as money returned.

### ISS-BOOKING-19 · The 14-day cap can cancel an install that is under way · High
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Symptom:** A customer whose Technician has arrived, or whose Netbox is being set up, gets a cancel and a full refund, and the install stops.
- **Cause:** The cap closure checks only that the booking status is below NETBOX_CONFIGURED (`BookingLifecycleService.java:702-723`). Its "install under way" deferral reads Customer booking state: WORK_UNDER_WAY, which nothing writes (`BookingLifecycleService.java:725-733`). The cancel sends a system cancellation, so Connection Lifecycle OS moves the connection to PENDING_DEACTIVATION and TAS cancels the install task (`BookingService.java:1605-1846`; `.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1024-1072`).
- **Effect:** A working install is killed; the refund matches the cancelled booking.
- **Severity note:** moved from Critical to High in the 2026-10-08 fix pass.

### ISS-BOOKING-24 · The first-payment step can overwrite a confirmed booking, and the day-5 auto-close then cancels it · High
- **Status:** confirmed · **Step:** 02-address-and-request
- **Symptom:** A booking with an address and a CSP request gets "booking incomplete" reminders and is cancelled and refunded at day 5.
- **Cause:** On a booking payment, the group routing runs first and can mark the booking confirmed; the first-payment step then writes Booking lifecycle: PAID_NOT_CONFIRMED with no check (`QueueConsumerService.java:327, 340`; `BookingLifecycleService.java:85`). Three address paths set G2_TRIGGERED without the confirmed step, and two of them send no connection request (`ServiceabilityService.java:107-140`; `AddressService.java:529-577, 772, 795-805`; `BookingService.java:1485`).
- **Effect:** Live bookings cancelled; bookings sit with no CSP request.

### ISS-BOOKING-25 · The connection request and cancellation calls are fire-and-forget, and booking-side consumers swallow failures · High
- **Status:** confirmed · **Step:** 02-address-and-request (also 04, 06)
- **Symptom:** A booking reads G2_TRIGGERED with no connection; a cancel never reaches the CSP side; a slot or arrival message is lost.
- **Cause:** The booking service logs and drops failures of both calls (`CspConnectionService.java:33-37, 78-82`). Its queue consumer catches every error, so failed messages are acknowledged (`QueueConsumerService.java:206-208`). TAS's consumers mark a message processed before processing it, so a failed slot-confirmed or fee-paid message is dropped as a duplicate on redelivery (`.../tas/.../RabbitMessageIdempotencyService.java:36-39`). TAS's and Connection Lifecycle OS's messages to the booking service are sent after commit with no outbox (`BookingInstallationEventBridge.java:113-134, 377-380`; `BookingClosureSignalEmitter.java:95-98`).
- **Effect:** Bookings and installs drift apart until the 14-day cap fires.

### ISS-BOOKING-26 · The two-day "no CSP action" timer fires on bookings a CSP is working · High
- **Status:** confirmed · **Step:** 03-csp-allocation
- **Symptom:** A customer whose Technician is assigned, or whose Netbox is set up, is told no CSP has acted.
- **Cause:** The timer checks Booking lifecycle values that mark active work, which nothing writes, and never reads the booking status (`BookingLifecycleService.java:268-334`; `BookingLifecycleState.java:84-90`).
- **Effect:** Wrong delay messages; Booking lifecycle reads NO_CSP_ACTION_YET_DELAYED on live installs.

### ISS-BOOKING-27 · A late acceptance-timeout echo can cancel and reroute the CSP that took over · High
- **Status:** confirmed · **Step:** 03-csp-allocation
- **Symptom:** A booking moves away from the CSP it was just rerouted to.
- **Cause:** On an acceptance timeout TAS cancels every open install on the connection, and Demand Allocation OS's reroute has no CSP check; the backstop sends the cancel again (`.../tas/install/application/impl/InboundEventProcessingServiceImpl.java:155-174`; `.../demand_allocation/application/impl/AllocationServiceImpl.java:203-224`; `BatchTriggerServiceImpl.java:69-70`).
- **Effect:** Extra reroutes; the same-connection limit can then bar the right CSP.

### ISS-BOOKING-28 · Cancel on site strands the connection; no app sends it · High
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Symptom:** After an on-site cancel the connection stays PENDING_INSTALL, the allocation ACCEPTED, and nothing reroutes or closes the booking.
- **Cause:** TAS's on-site cancel emits only an event nobody subscribes to and cancels its timers (`CandidateWorkflowServiceImpl.java:2081-2091`). The CSP app declares the call but never uses it (`wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:264-269`).
- **Effect:** A stranded booking waits for the 14-day cap.

### ISS-BOOKING-29 · A pre-install cancellation or retry exhaustion never finishes · High
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Symptom:** Connections sit in PENDING_DEACTIVATION; allocations never release.
- **Cause:** The deactivation-complete timer is removed in code and nothing sends deactivation complete (`ConnectionTimeoutScheduler.java:116-137`; `csp-connection-lifecycle-service/src/main/resources/application.yml:121`). Demand Allocation OS releases only on deactivated (`.../demand_allocation/application/impl/InboundEventProcessingServiceImpl.java:348-375, 431-468`).
- **Effect:** CSP utilisation and capacity counts keep dead bookings.

### ISS-BOOKING-30 · The "installed" stage is published even when the happy code is wrong · High
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Symptom:** IVR creates a welcome-call entry for a customer whose install has not completed.
- **Cause:** The booking service publishes the installed stage outside the code-match branch (`BookingService.java:790-806`); IVR acts on it (`ivr-service/src/main/java/com/wiom/customer/outbound/infra/listener/CustomerInstallationUpdateListener.java:42-55`).
- **Effect:** False install signals after every wrong try.

### ISS-BOOKING-31 · A "task cancelled" message without the further-attempts flag closes and refunds the booking · High
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Symptom:** A decline or failure that should reroute instead cancels the booking with a full refund.
- **Cause:** The booking service reads a missing or non-true flag as final (`QueueConsumerService.java:1341-1352`).
- **Effect:** Bookings closed while Connection Lifecycle OS still reroutes them.

### ISS-BOOKING-32 · The customer app tells the customer the fee will not be refunded on cancel · High
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Symptom:** The cancel screen says the booking fee will not be refunded; before payment the app promised a full refund if internet is not installed; the booking service refunds in full on most paths.
- **Cause:** Copy at `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/strings/ChatStrings.kt:231, 349` versus `.../booking/strings/PayAtInstallCheckoutStrings.kt:98`; no refund status or amount screen after cancel (`ChatViewModel.kt:3098-3117`).
- **Effect:** Customers are told the wrong money outcome at the decision point.

### ISS-BOOKING-33 · The Technician's app shows every unknown install state as a new task with a start button · High
- **Status:** confirmed · **Step:** 05-technician-and-arrival
- **Symptom:** A cancelled, declined or completed install shows "new task" and Start.
- **Cause:** The app's state list is short and anything unknown falls back to the delegated-not-started state (`Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/install/InstallState.kt:3-26`).
- **Effect:** Technicians visit cancelled bookings.

### ISS-BOOKING-34 · A fee-paid message is dropped when the connection is not waiting for install · High
- **Status:** confirmed · **Step:** 06-on-site-install
- **Symptom:** The customer paid, but TAS still waits at FEE_COLLECTION_PENDING.
- **Cause:** TAS resolves the fee-paid message only against a PENDING_INSTALL connection (`.../tas/install/infrastructure/messaging/rabbit/consumer/SuccessfulPaymentEventListener.java:151-158`), so a payment before the CSP's first action is lost.
- **Effect:** On-site setup stalls; the Technician waits on a paid customer.

### ISS-BOOKING-35 · Full-row saves with no version lose concurrent booking updates · High
- **Status:** suspected (frequency needs prod data) · **Step:** 01-booking-fee-paid
- **Cause:** Every booking write reads the whole row and writes it all back; queue consumers run in parallel (`BookingRepository.java:40-158`; `MBookingDao.java:59-100`).
- **Effect:** A payment, slot or naming update can vanish.

### ISS-BOOKING-53 · No app can resend the Handshake code, so three wrong codes leave the install stuck · High
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Symptom:** After three wrong codes the Technician cannot finish; the connection stays PENDING_INSTALL, the Netbox is not deployed and no payout starts.
- **Cause:** TAS refuses every code once the count reaches the limit until a resend (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/domain/service/InstallationGuards.java:152-158`; `OtpServiceImpl.java:103-104, 270-316`). Both apps declare the resend and never call it, and show no count (`wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/InstallationApiService.kt:322-336`; `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/service/InstallationApiService.kt:165-179`). The install deadline no longer applies once the connection-info step is done (`CandidateWorkflowServiceImpl.java:2878-2885`).
- **Effect:** A finished install stuck with no path forward; the booking side may still auto-verify and tell the customer internet is on.
- **Severity note:** raised from Low in the 2026-10-08 fix pass.

### ISS-BOOKING-55 · The CSP app's change-Technician sheet assigns the person tapping by default · High
- **Status:** confirmed · **Step:** 05-technician-and-arrival
- **Symptom:** An Admin or owner who opens "Change" on a teammate's install and taps "Send to team" becomes the doer; the teammate is taken off and the customer is sent the new name and number.
- **Cause:** The sheet pre-selects the signed-in user (`preferSelf` defaults true and "Change" passes no current assignee) and its one button is "Send to team" (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignmentSheet.kt:54-89`; `TaskDrilldownScreen.kt:931-939, 1271-1285`; `app/src/main/assets/install_labels_v1.4_hi_en.json:302-305, 730-733`). The card then reads "scheduled today" before the server answers (`HomeViewModel.kt:1900-1928`).
- **Effect:** Installs move to someone who never meant to take them; the field visit can be missed.

### ISS-BOOKING-62 · The CSP app's exit sheets promise customer outreach that the platform does not deliver · High
- **Status:** confirmed · **Step:** 08-cancellation-and-refund (also 03)
- **Symptom:** A CSP reports "customer unreachable" or "customer refused", is told Wiom will talk to the customer, and waits or gives up the booking.
- **Cause:** "I'll wait" and "let Wiom talk to the customer" only log an analytics event (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:2109-2126`; `app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:540-555`). The quality promise holds by accident: Quality OS counts a reported failure only for a reason on its attributable list and with a Technician assigned (`csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/domain/service/InstallAttributionService.java:33-58`), and that list holds reason texts that do not match TAS's reason codes (`csp-quality-service/src/main/resources/db/migration/V41__ref_install_attributable_reasons.sql:23-33`), so most reports go unscored (inferred). The decline page's "bookings near this place won't be sent" overstates a refusal recorded for one connection (`csp-demand-allocation-service/.../RoutingEngineServiceImpl.java:350-361`).
- **Effect:** CSPs wait on calls nobody makes; quality scoring of install failures is mostly inert.

### ISS-BOOKING-64 · A listed CSP's install payout waits on a person with no timeout, while the app promises a result in 48 hours · High
- **Status:** confirmed (the review record and its rules are owned by `recharge-to-isp-renewal`) · **Step:** 07-handshake-and-completion
- **Symptom:** The CSP sent its ISP-renewal photo days ago; the install payout has not come and nothing says when it will.
- **Cause:** The verification timeout route is commented out and no timer is created ("every verification requires explicit human approval") (`csp-os-yaml/services/csp-recharge-automation-service/src/main/java/com/wiom/isp/verification/api/VerificationTimeoutController.java:25-56`); a rejected photo keeps the record PENDING (`VerificationReviewService.java:856-980`). The CSP app says "result within 48 hours" (`wiom-csp-app/app/src/main/assets/home_labels_hi_en.json:1916-2064`).
- **Effect:** Install payouts stall indefinitely when nobody reviews; CSPs are told otherwise.

### ISS-BOOKING-66 · The customer's Wi-Fi credentials reach the Netbox by an unacknowledged push, and "Netbox ready" is sent regardless · High
- **Status:** confirmed in the booking service; the remote service is outside the snapshot · **Step:** 06-on-site-install
- **Symptom:** The customer is told the Netbox is ready, but the network name or password they set does not work.
- **Cause:** The booking service pushes the name and password to a remote queue at the password save (Netbox linked) and at first-plan activation, fire-and-forget (`booking-service-java/src/main/java/com/wiom/service/impl/CreateSignalService.java:64-149`; `AccountService.java:89-127`; `CreatePlanService.java:66-83`). The "Netbox ready" message goes out inside activation, before that push (`CreatePlanService.java:246, 307`). TAS never stores or pushes a password (`csp-os-yaml/services/csp-tas-service/.../StepSubmissionServiceImpl.java:278-309`).
- **Effect:** Installs complete on a Netbox whose network the customer cannot join; nothing detects it.

### ISS-BOOKING-67 · After install, the chat can send no reply at all · High
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Symptom:** A newly installed customer writes in chat and gets nothing back.
- **Cause:** When the customer-status lookup fails or returns unknown, the chat falls back to the booking rail, which reads the install as complete and returns success with no message (`booking-service-java/src/main/java/com/wiom/service/workflow/CustomerWorkflowRoutingService.java:173, 213-256`).
- **Effect:** The service-request intake (hand-off to `service-task-to-resolution`) is unreachable for these customers, and the banner still shows "Live".

## Medium

### ISS-BOOKING-65 · The chat's refund-status reply says "completed" before any refund, then flips back, and can quote ₹0 · Medium
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Cause:** The reply reads Booking payment status (`booking-service-java/src/main/java/com/wiom/service/impl/BookingWorkflowStateService.java:244-254`; `config/workflow/BookingStateIntentWorkflowMapping.java:106-128`), which the customer cancel writes as COMPLETED_REFUND at once and the refund-started message sets back to INITIATED_REFUND with no check (`BookingService.java:2673-2687`). The amount is the stored refund amount, else the deposit, else 0: the booking-fee value is written and then overwritten (`service/workflow/impl/CancelRefundVariableBuilder.java:30-45`).
- **Effect:** Customers are told their refund is done, then that it is processing, sometimes for ₹0.

### ISS-BOOKING-63 · The CSP app's push "I can install" does not accept the booking · Medium
- **Status:** confirmed · **Step:** 03-csp-allocation
- **Cause:** Accept and decline on the full-page push only open the detail (`wiom-csp-app/app/src/main/java/com/wiom/csp/MainActivity.kt:860-869`); the dismiss copy fixes the window at 4 hours while the real one is a server setting.
- **Effect:** A CSP who tapped accept can lose the booking when the acceptance window passes.

### ISS-BOOKING-61 · The install screens tell the customer a free-days count that no plan backs · Medium
- **Status:** confirmed · **Step:** 06-on-site-install
- **Cause:** The Technician's app's deposit and recharge-information screens show "N days of internet", where N comes from a CSP gateway constant: 14 for the older deposit groups, 2 for every other group (`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/dto/response/InstallDetails.java:150-159`; `Technician-App/feature/installation/.../ui/screens/PaygSystemInfoScreen.kt:65-67`; `FinalStepScreens.kt:970-1094`). The first plan's real length comes from the booking service and the customer backend.
- **Effect:** The customer is taught the wrong date to recharge by, at the moment the recharge habit is meant to start.

### ISS-BOOKING-59 · The customer app treats a refused cancel as done · Medium
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Cause:** The booking service answers a failed cancel with a success status and a failure body; the app ignores the body and reloads the chat (`booking-service-java/src/main/java/com/wiom/controller/bookingV2/BookingControllerV2.java:305-317`; `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:3098-3117`).
- **Effect:** The customer believes the booking is cancelled while the CSP still comes.

### ISS-BOOKING-60 · Zero-deposit groups can be sent a blank Handshake code · Medium
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Cause:** The rating's code reveal skips the "no code yet" hold for the zero-deposit groups (`booking-service-java/src/main/java/com/wiom/service/impl/RatingService.java:80-103`).
- **Effect:** The customer has no code to give; the install waits for a repeat rating or the auto-verify.

### ISS-BOOKING-56 · The CSP card's colour and the install timeline misstate urgency and who acted · Medium
- **Status:** confirmed · **Step:** 05-technician-and-arrival
- **Cause:** The CSP gateway shows red only when TAS's badge still reads NORMAL after the slot day, so a card already amber never turns red (`csp-os-yaml/services/csp-gateway-service/.../feed/service/HomeFeedService.java:670-686`). The teammate status line reads "Wait for installation day" after the day; at ARRIVED_AT_SITE a literal "{name}" shows (`wiom-csp-app/feature/home/.../ui/feed/TaskCard.kt:425-460, 513-530`; `app/src/main/assets/home_labels_hi_en.json:1794-1809`). The "Updates" timeline fills every row with the current assignee and drops the actor (`csp-tas-service/.../CandidateTimelineQueryServiceImpl.java:121`).
- **Effect:** CSPs misjudge which installs are about to be removed and who did what.

### ISS-BOOKING-57 · The customer app shows "Payment successful" from the phone's payment library, before any server records the payment · Medium
- **Status:** confirmed · **Step:** 06-on-site-install
- **Cause:** On the payment library's "charged" result the app shows the success screen with the amount, with no server check (`CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/viewmodel/InstallationViewModel.kt:263-291`; `SecurityDepositSuccessScreen`); the server's own confirmation arrives later as a chat message (`booking-service-java/src/main/java/com/wiom/service/impl/SdPaymentService.java:174-189`).
- **Effect:** The customer tells the Technician they paid while TAS still waits.

### ISS-BOOKING-36 · Slot auto-confirm does not exist, yet the IVR schedule records it · Medium
- **Status:** confirmed · **Step:** 04-slot
- **Cause:** Auto-confirm is a no-op in the booking service (`SlotAutoConfirmService.java:20-24`) while the IVR schedule writes AutoConfirmed after the last try (`IvrCallSchedulerService.java:298-316`). TAS's confirm timeout and nudge have no handler (`InternalTaskController.java:118-132`).
- **Effect:** An unanswered slot proposal waits until the breach timer; the record says confirmed.

### ISS-BOOKING-37 · Proposed slot dates are not checked · Medium
- **Status:** confirmed · **Step:** 04-slot
- **Cause:** TAS never calls its slot-validity and per-day guards (`CandidateWorkflowServiceImpl.java:1089-1108`; `InstallationGuards.java:52-72`); the CSP app sends a fixed noon time.
- **Effect:** Past dates can be proposed.

### ISS-BOOKING-38 · The customer app's slot confirm fails silently, and some groups are sent back to the date page after a CSP proposal · Medium
- **Status:** confirmed · **Step:** 04-slot
- **Cause:** `ChatViewModel.kt:2211-2242` (no error shown); `SlotUpfrontPlacement.kt:92-128` (a CSP proposal does not count as the customer's choice); the reschedule button only closes the dialog (`CancelBookingReasonScreen.kt:138-141`).

### ISS-BOOKING-39 · The apps move past arrival when mark-arrived fails · Medium
- **Status:** confirmed · **Step:** 05-technician-and-arrival
- **Cause:** `wiom-csp-app/.../InstallationViewModelNew.kt:958-980`; `Technician-App/.../InstallationViewModelNew.kt:838-857`.
- **Effect:** Setup steps fail on a task TAS still reads TECHNICIAN_ASSIGNED.

### ISS-BOOKING-40 · Deposit amounts shown to the field and to the customer disagree with the booking · Medium
- **Status:** confirmed · **Step:** 06-on-site-install
- **Cause:** The Technician's app shows a fixed ₹300 (`Technician-App/.../PaymentChecklistScreen.kt:170-175, 300`); the CSP app shows no amount (`PaymentChecklistScreen.kt:364`); the customer app pays its cached deposit amount, 0 when missing, and shows failed when the result is unknown (`CustomerApp-KOTLIN/.../InstallationViewModel.kt:215-351`).

### ISS-BOOKING-41 · Money and wording shown to CSPs and Technicians is fixed in the apps · Medium
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Cause:** The CSP app's booking push falls back to a fixed ₹750 per connection (`BookingFpnOverlay.kt:404`); its happy code screen still names the retired Technician bonus (`FinalStepScreens.kt:1148-1151`); the Technician's app shows a fixed per-task amount and dates after rating (`LotterySunsetScreen.kt:120-150, 222-235`).

### ISS-BOOKING-42 · The customer's rating of the visit is never stored · Medium
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Cause:** The call to the rating service is commented out (`RatingService.java:66-67`).

### ISS-BOOKING-43 · The Technician's rating of the customer is unbounded and gates an incentive nobody reads · Medium
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Cause:** Only a not-null check (`SubmitRatingRequest.java:8`); the incentive event has no subscriber (`csp-tas-service/src/main/resources/application.yml:161`).

### ISS-BOOKING-44 · The happy-code flag is saved before completion runs · Medium
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Cause:** `BookingService.java:699-702`: if completion fails, every retry short-circuits as verified and Booking lifecycle never reaches INSTALLED.

### ISS-BOOKING-45 · TAS timers that never fire · Medium
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Cause:** Task expiry is never scheduled, so INSTALLATION_EXPIRED is unreachable; RATING_PENDING has no timeout; the badge never returns to NORMAL; reminders go to the first open install on a connection (`CandidateWorkflowServiceImpl.java:2674-2679`; `InternalTaskController.java:93-132`).

### ISS-BOOKING-46 · Connection Lifecycle OS reports every install as late · Medium
- **Status:** confirmed · **Step:** 07-handshake-and-completion
- **Cause:** TAS never sends installation complete, so the quality signal's on-time flag is always false (`.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1816-1818`).

### ISS-BOOKING-47 · Allocation states skip the state machine, and one counter never matches · Medium
- **Status:** confirmed (counter: suspected) · **Step:** 03-csp-allocation
- **Cause:** A retry writes ACCEPTED to UNASSIGNED directly; DECLINED and REASSIGNED are never stored; REALLOCATION_PENDING has no exit; the same-connection counter is matched as text against stored structured text (`.../demand_allocation/application/impl/InboundEventProcessingServiceImpl.java:521`; `AllocationServiceImpl.java:460-478`).

### ISS-BOOKING-48 · A pre-acceptance install deadline failure is refused by Connection Lifecycle OS · Medium
- **Status:** confirmed · **Step:** 03-csp-allocation
- **Cause:** Documented in code at `CandidateWorkflowServiceImpl.java:2380-2386`: the failure event reaches a REQUESTED connection and is rejected.

### ISS-BOOKING-49 · Wiom Hub's booking views mislabel statuses and cancellations · Medium
- **Status:** confirmed · **Step:** 08-cancellation-and-refund
- **Cause:** The Hub's status map lacks fourteen booking statuses and labels 40, 41 and 50 alike (`wiom-hub/src/api/booking.ts:52-73`); every BOOKING_CANCELLED shows "cancelled by customer" (`BookingDetailContent.tsx:288`); a cancel wipes the address and event times the detail view reads (`BookingService.java:1839-1840`); the Mark Unserviceable and Reject Task buttons call routes that do not exist (`wiom-hub/src/api/supplyChain.ts:78-83, 150-160`).

### ISS-BOOKING-50 · Booking fee and refund settings have gaps in Wiom Hub · Medium
- **Status:** confirmed · **Step:** 01-booking-fee-paid
- **Cause:** Refund-config event names are free text against an enum (`CreateEditRefundConfigDialog.tsx:175-177`); the region fees that win resolution have no Hub screen; polygon falls back to ₹10 silently; fee experiments have no effect (`BookingFeeResolutionService.java:56-60, 94-100, 215-276`; `BookingFeeConstants.java:25`).

### ISS-BOOKING-51 · The wrong-address flow continues at an unserviceable location · Medium
- **Status:** confirmed · **Step:** 02-address-and-request
- **Cause:** `CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:3164-3167` proceeds whenever the call succeeds.

## Low

### ISS-BOOKING-52 · The "no active interest" status is never produced · Low
- **Status:** confirmed · **Step:** 03-csp-allocation
- **Cause:** Its timer requires the status to already be NO_ACTIVE_INTEREST (`PartnerDelayedService.java:284-295`).
