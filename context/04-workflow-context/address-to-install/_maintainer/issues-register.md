# Address to Install · Issues register

**Status:** DRAFT · **As of:** 2026-10-14. Every known defect whose cause lives in this workflow, for the
implementation stage. Ids are kept for life and never reused. Critical entries are the source of the workflow steps'
design hazards (§6 of each step file); no other defect appears in the folder. Code references in backticks are
relative to the run snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`.

This register was split from `booking-to-install` on 2026-10-09. An issue taken from that register says
"Formerly ISS-BOOKING-NN" in its **Detail** line. Defects whose cause lives in `booking-fee-to-address` (the booking
fee, its refund, booking creation, the booking payment) stay there under ISS-BOOKING ids and are cited in this folder
where they bite. Defects owned by `recharge-to-isp-renewal` are cited by their ISS-RECHARGE ids (ISS-RECHARGE-12
Customer access starts blocked; ISS-RECHARGE-34 one payment can create two plans; ISS-RECHARGE-48 payout credit
forgives correction debt; ISS-RECHARGE-14 first-plan proof review has no end, High).

Heading: `### ISS-INSTALL-NN · <title> · <Severity> · <status> · step <NN-slug>` (`TEMPLATE.md`, "_maintainer").
Severity: Critical (trust or permission gap, money paid wrongly or twice, corrupted record), High (flow breaks,
stalls or misleads), Medium (real defect, narrow reach or a workaround), Low (minor gap). Status: confirmed (both
sides read in code), suspected (one side read, or reasoned), needs data (only a count or frequency settles its
reach), withdrawn. Each entry's **Detail** line holds the rest: the former id, the further steps it bites in, and
its history ("re-checked 2026-10-09" means the author opened the cited lines in that pass; "carried" means the entry
comes from the 2026-10-08 register and was not re-opened).

Step slugs: 01-connection-request · 02-csp-allocation · 03-install-date · 04-technician-and-arrival ·
05-on-site-setup · 06-handshake-and-completion · 07-failure-and-cancellation.

## Critical

### ISS-INSTALL-01 · Connection Lifecycle OS takes connection requests and cancellations from anyone · Critical · confirmed · step 01-connection-request
- **Detail:** Formerly ISS-BOOKING-05. Re-checked 2026-10-09. Also in step 07.
- **Symptom:** Any caller can open a connection for a customer, or cancel a customer's install.
- **Cause:** Both routes are listed public and their permission checks are commented out (`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/resources/public-endpoints.yml:41-46`; `.../connection_lifecycle/api/InboundEventController.java:28-31, 209-211`). The source check compares a string in the body (`.../domain/service/ConnectionGuards.java:63-66`). A cancellation without a connection takes the customer's latest one (`.../application/impl/InboundEventProcessingServiceImpl.java:1006-1022`).
- **Effect:** A forged cancellation ends a live install and sends TAS a customer cancel; a forged request can occupy allocation.
- **Risk to a solution:** Must not extend these routes or treat a connection event as proof that the customer asked.

### ISS-INSTALL-02 · Anyone can accept or decline an allocation for any CSP · Critical · confirmed · step 02-csp-allocation
- **Detail:** Formerly ISS-BOOKING-06. Re-checked 2026-10-09.
- **Symptom:** A CSP loses a booking it never declined and is barred from that connection, or an allocation reads accepted with no CSP act.
- **Cause:** Demand Allocation OS's manual accept uses the CSP in the path only for its log; the deprecated manual decline records the path's CSP as the decliner without comparing it to the allocation's CSP (`csp-os-yaml/services/csp-demand-allocation-service/src/main/java/io/wiom/csp/demand_allocation/api/AllocationController.java:31-58`; `.../application/impl/AllocationServiceImpl.java:47-55, 268-312`). The permission check on both passes any readable token (ISS-INSTALL-03).
- **Effect:** A decline records a permanent refusal for this connection and a cooldown against the named CSP, and reroutes; the manual decline does not tell TAS, so the install task is left open.
- **Risk to a solution:** Must not build on these routes, or read an allocation decline as the CSP's own act.

### ISS-INSTALL-03 · TAS install commands check almost nothing about who sends them · Critical · confirmed · step 04-technician-and-arrival
- **Detail:** Formerly ISS-BOOKING-08. Re-checked 2026-10-09 (permission check, Technician guard). Also in steps 02, 05, 06.
- **Symptom:** A caller can submit wizard steps, enter a happy code or rate the customer on another CSP's install; a call without a CSP in its token can name any person as Technician.
- **Cause:** The shared permission check only decodes the token's payload; the policy call is commented out and the signature is never checked (`csp-os-yaml/services/shared-libs/csp-auth-service/src/main/java/com/wiom/infra/security/PermissionAspect.java:37-65, 74-90`). The install-task load that checks the CSP is used by arrival, on-site cancel and failure report, and passes when no actor is found (`.../tas/install/application/impl/CandidateWorkflowServiceImpl.java:3040-3074`). Steps, happy code and rating skip that check (`StepSubmissionServiceImpl.java:589-629`; `OtpServiceImpl.java:92-108`; `RatingServiceImpl.java:56-140`). The Technician guard applies only to the Technician role (`InstallationGuards.java:306-314`), and TAS never checks that the named member belongs to the CSP (`CandidateWorkflowServiceImpl.java:1583-1640`). The CSP gateway lists every install route as public (`csp-os-yaml/services/csp-gateway-service/src/main/resources/public-endpoints.yml:62-64`); its member check before forwarding an assignment runs only when the token names a CSP (`.../gateway/install/service/InstallFacadeService.java:294-325`).
- **Effect:** Install progress, the happy code check and the Technician's customer rating can be driven by someone other than the CSP that holds the install.
- **Risk to a solution:** Must not count TAS's named permissions or a recorded Technician as access control; check identity at the CSP gateway from a verified token.

### ISS-INSTALL-04 · Booking events carry no progress or cancel guard, so they revive cancelled bookings and roll progress back · Critical · confirmed · step 04-technician-and-arrival
- **Detail:** Formerly ISS-BOOKING-03. Writers carried; deposit and installation-payment writers re-checked 2026-10-09. Also in steps 03, 05, 06.
- **Symptom:** A cancelled booking shows a slot, a Technician, an arrival or a rating; a booking mid-install reads an earlier status again.
- **Cause:** None of these writers checks for a cancelled status or forward progress: a slot proposal writes SLOT_PROPOSED_CUSTOMER_NOT_CONFIRMED (`booking-service-java/src/main/java/com/wiom/service/impl/SlotService.java:844`); a slot accept writes CUSTOMER_SLOT_CONFIRMED (`SlotConfirmationHandler.java:201`); a Technician assignment writes INSTALLATION_ROHIT_ASSIGNED when the install marker is empty, as after a cancel (`SlotService.java:84-85, 160`); arrival writes INSTALLATION_ROHIT_ARRIVED (`BookingService.java:2146-2148`); the breach timers write their values (`PartnerDelayedService.java:124, 187, 232`); the customer rating writes PARTNER_RATED (`RatingService.java:71`); deposit and installation payments write INSTALLATION_PAYMENT_RECEIVED over a refund status (`SdPaymentService.java:98`; `QueueConsumerService.java:640`). The booking payment's own writer is in `booking-fee-to-address`.
- **Effect:** A refunded customer can be sent a Technician; a CSP can be told to install a cancelled booking; Wiom Hub and the chat read a dead booking as live.
- **Risk to a solution:** Must not read the booking status as forward-only or as proof that a booking is live. Any new writer needs a forward-only, not-cancelled guard.

### ISS-INSTALL-05 · A customer's re-picked date reaches the booking but not the install task, splitting the record · Critical · confirmed · step 03-install-date
- **Detail:** Formerly ISS-BOOKING-68. Re-checked 2026-10-09 (TAS listener). Also in step 04.
- **Symptom:** The customer is told one install date; the CSP's card, the Technician's list and TAS's install deadline hold another. The booking reads as if no Technician were named.
- **Cause:** The booking service's slot accept has no status check: it writes the new date, moves Booking status back to CUSTOMER_SLOT_CONFIRMED (even from INSTALLATION_ROHIT_ASSIGNED) and sends the *slot-confirmed message* (`booking-service-java/src/main/java/com/wiom/service/impl/SlotConfirmationHandler.java:60-100, 210-236, 372-397`). TAS applies that message only to a task still waiting for a date; when every open task has a date it logs an "idempotent no-op" (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:268-309`). The chat offers the re-pick after a confirmed-date or no-arrival breach.
- **Effect:** Two systems hold different install dates for one booking; the booking's breach timers and messages run on a date the Technician does not hold.
- **Risk to a solution:** Must not treat the booking's date or status as the task's after a Technician is named; a re-pick must reach TAS or be refused.

### ISS-INSTALL-06 · The IVR slot-acceptance webhook and Wiom Hub's callback update confirm a slot with no proof · Critical · confirmed · step 03-install-date
- **Detail:** Formerly ISS-BOOKING-07. Re-checked 2026-10-09 (webhook).
- **Symptom:** A slot reads confirmed by the customer when nobody asked them.
- **Cause:** IVR's acceptance webhook has no authentication, and a test route is still live (`ivr-service/src/main/java/com/wiom/customer/handshake/infra/controller/BroadcastCallWebhook.java:22-32`). The booking service confirms the slot on key 1 (`booking-service-java/src/main/java/com/wiom/service/impl/IvrQueueMessageHandler.java:117-157`). The callback update confirms the slot on "call done" and a time without checking the call (`UpdateBookingCallDetailsRequest.java:39-41`; `SlotController.java:172-200`, carried); its only screen is removed in code from Wiom Hub.
- **Effect:** The CSP gets a confirmed slot and the install deadline starts for a visit the customer never agreed.
- **Risk to a solution:** Must not treat an IVR or callback confirmation as the customer's own act.

### ISS-INSTALL-07 · A Netbox already deployed at one home can be installed at a second, and the first connection is not ended · Critical · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-09. Re-checked 2026-10-09. The bind is at step 05.
- **Symptom:** One Netbox serves two connections in the records; the first connection keeps reading active.
- **Cause:** Asset Custody OS's install signal finds the Netbox in any state but returned or damaged, checks only that the installing CSP is its custodian, allows DEPLOYED to DEPLOYED, and overwrites the customer and connection (`csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody/infrastructure/persistence/NetboxCustodyRepository.java:260-261`; `.../application/impl/InboundEventProcessingServiceImpl.java:372-412`; `.../domain/service/NetboxCustodyStateMachine.java:51-56`). The bind before it silently ignores a DEPLOYED Netbox (`:493-506`), so nothing stops the second install.
- **Effect:** Custody, pickups and loss charges follow the wrong connection.
- **Risk to a solution:** Must not treat a DEPLOYED Netbox as bound to exactly one connection.

### ISS-INSTALL-08 · A failed Netbox bind sends a working, paid customer's connection back to waiting, and seven days later ends it · Critical · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-10. Re-checked 2026-10-09 (bind, booking skip). Starts at step 05.
- **Symptom:** The customer has internet and has paid, yet the connection reads REQUESTED, and a week later DEACTIVATED with its allocation released.
- **Cause:** Asset Custody OS ignores a bind for a Netbox in an unexpected state without telling anyone (`.../asset_custody/application/impl/InboundEventProcessingServiceImpl.java:493-506`). At installation confirmed, Connection Lifecycle OS asks whether the Netbox is bound; any error counts as unbound (`.../connection_lifecycle/infrastructure/adapter/HttpAcsBindingAdapter.java:40-66`), and the connection goes back to REQUESTED, adding one install try without checking the limit (`.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:342-375`). Demand Allocation OS and TAS ignore that move (carried). The request-expiry timer then deactivates the connection (`:938-982`). The booking service skips its cancel and refund while the install marker reads VERIFY_HAPPY_CODE (`booking-service-java/src/main/java/com/wiom/service/impl/ConnectionDeactivatedService.java:64-75, 118-122`); a later password save or Netbox-side signal moves the marker back, and the expiry then refunds in full (ISS-INSTALL-56).
- **Effect:** A working customer whose connection record reads DEACTIVATED: Connection Lifecycle OS, Demand Allocation OS and Customer Access Entitlement OS treat it as ended; no refund and no reinstall signal.
- **Risk to a solution:** Must not rely on Connection: ACTIVE following a task completion handshake, or on Connection: DEACTIVATED meaning no customer is served.

### ISS-INSTALL-09 · The happy code never changes and the booking service's check has no try limit · Critical · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-13. Re-checked 2026-10-09 (booking check, TAS limit).
- **Symptom:** An install can complete with no customer present.
- **Cause:** The code is 4 digits, made once and never changed, and a cancel does not clear it (`booking-service-java/src/main/java/com/wiom/service/impl/CreateSignalService.java:81, 196`; `BookingService.java:2515-2534`, carried). The booking service's own check has no try limit and takes the code in the address of a read request (`BookingService.java:685-720`; `controller/BookingController.java:193`; `bookingV2/BookingV2Controller.java:32`); any caller who reaches it can try all codes. Through the apps, TAS stops after 3 wrong codes (code default) and only a resend, which no app sends, resets the count without a new code (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/OtpServiceImpl.java:92-108, 269-316`). A repeat customer rating re-sends the code for every group but group I3 (`RatingService.java:80-103`, carried). TAS writes the code to logs (`.../tas/install/infrastructure/adapter/I2e1BookingHappyCodeOtpAdapter.java:51, 54`, carried).
- **Effect:** The task completion handshake does not prove the customer was there; connection activation, Netbox deployment and the Installation ISP Renewal Payout chain follow it.
- **Risk to a solution:** Must not treat a passed happy code as the customer's confirmation until the booking-side check is limited and the code rotates.

### ISS-INSTALL-10 · After the 24-hour auto-verify, the booking service accepts any happy code · Critical · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-14. Re-checked 2026-10-09.
- **Symptom:** TAS completes the install whatever code the Technician types.
- **Cause:** The booking service marks the code verified on its own 24 hours (code default) after the Wi-Fi password is set with the Netbox linked, or after plan creation for an I or J group booking with a date (`CreateSignalService.java:133-163`; `CreatePlanService.java:339-362`, carried; `BookingService.java:854-880`). Its check returns verified for an already-verified booking before comparing the code (`BookingService.java:698-702`), and TAS asks that check (`.../tas/install/infrastructure/client/BookingServiceClient.java:41-73`).
- **Effect:** The booking reads installed with no act by the customer or Technician, and any code then moves TAS to RATING_PENDING, activates the connection and starts the payout chain.
- **Risk to a solution:** Must not treat the booking's happy code flag, or TAS's success, as a task completion handshake.

### ISS-INSTALL-11 · An upstream cancel can close an install after the connection is active and the payout has started · Critical · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-15. Re-checked 2026-10-09 (state machine).
- **Symptom:** A working connection whose install task reads CANCELLED_BY_UPSTREAM.
- **Cause:** TAS activates the connection and starts the payout chain at the task completion handshake but leaves the install task open in RATING_PENDING, with no timer, and an upstream cancel is allowed from every open state (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/domain/service/InstallationStateMachine.java:191-192, 209-214, 372-377`). A newer task on the connection supersedes the open one through this cancel (`CandidateWorkflowServiceImpl.java:323-335` in the creation method). Quality OS then overwrites the on-time outcome (`csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/application/impl/InboundEventProcessingServiceImpl.java:581-601`, carried).
- **Effect:** One install has two final records; quality and payout disagree.
- **Risk to a solution:** Must not read Install task: CONNECTION_ACTIVE as the only completion, or a cancelled install as unpaid.

### ISS-INSTALL-12 · Wiom Hub exposes the happy code, Wi-Fi password and customer address with weak access control · Critical · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-23. Carried; booking response fields re-checked by grep 2026-10-09.
- **Symptom:** Any signed-in Wiom Hub user can open any screen by its address; the booking search keeps the happy code and Wi-Fi password in the browser; anyone can look up a name and address by mobile number.
- **Cause:** Wiom Hub mounts every route for any signed-in user (`wiom-hub/src/routes/RouteGuards.tsx:5-14`; `wiom-hub/src/containers/dashboard/Dashboard.tsx:408`). The booking fetch returns the code and password (`booking-service-java/src/main/java/com/wiom/dto/FetchBookingResponse.java:228, 234`), and the Hub stores the whole response in session storage (`wiom-hub/src/containers/user-search/booking-search/BookingSearch.tsx:102-105`). The Installation Journey screen calls a CSP gateway route that needs no sign-in (`wiom-hub/src/api/csp-gateway-service.ts:585-649`). Wiom Hub's Attention Centre deactivate check always passes and Manual Send has no permission check; the UAF checks one shared key (`csp-attention-framework-service/admin_routes.py:52-57`).
- **Effect:** Anyone with the code can complete the task completion handshake; customer data leaks; any Hub user can clear or push CSP bell items.
- **Risk to a solution:** Must not show or send the happy code to anyone but the customer, or build on these open routes.

### ISS-INSTALL-13 · Deposit refunds are recorded but not sent on a partial refund, and their results never reach the booking · Critical · confirmed · step 07-failure-and-cancellation
- **Detail:** Formerly ISS-BOOKING-21. Re-checked 2026-10-09.
- **Symptom:** The booking shows a deposit refund amount; the customer never gets the deposit back, or nobody can see whether it started.
- **Cause:** The shared cancel records the deposit refund amount whenever a deposit was paid (`booking-service-java/src/main/java/com/wiom/service/impl/BookingService.java:1831-1833`) but sends the deposit refund only on a full refund (`:1754-1771`). Every system path forces a full refund; a Wiom-side cancel at a serviceable location before the third day past the preferred date does not (`:1617-1630`). The customer's own cancel on a booking marked unserviceable (older records only: both current writers mark every booking serviceable, `ServiceabilityService.java:124, 293-297`; `AddressService.java:1063`) refunds the booking fee and installation payment but not the deposit (`CancelBookingService.java:141-182`, carried; that cancel is `booking-fee-to-address`'s action). The deposit and installation refund legs ask the payment service to answer with a "refund started" key the booking service does not know, so the answer is dropped (`BookingService.java:1734-1771`; `domain/enums/BookingQueueKey.java:12-13`).
- **Effect:** Customers lose the deposit on some paths; nobody sees whether a deposit or installation refund ever started.
- **Risk to a solution:** Must not read the stored deposit refund amount as money sent, or the booking as the record of an install-day refund.

### ISS-INSTALL-14 · Deposit payments from the J groups are taken and recorded nowhere · Critical · confirmed · step 05-on-site-setup
- **Detail:** Formerly ISS-BOOKING-11. Confirmed in the booking service, re-checked 2026-10-09; whether the payment service refunds on its own is UNKNOWN.
- **Symptom:** A customer in a J group (J1 to J5R) pays a deposit; the booking shows nothing paid.
- **Cause:** The booking service rejects a deposit payment for the J groups and leaves the payment record in the payment service "for reconciliation", with no refund and no message (`booking-service-java/src/main/java/com/wiom/service/impl/SdPaymentService.java:84-96`). Nothing in the snapshot reconciles it. The J4 and J5 groups' deposit key is rewritten to an installation payment first (`QueueConsumerService.java:262-302`), so the reach is groups J1, J2 and J3.
- **Effect:** Money taken and held with no owner.
- **Risk to a solution:** Must not assume every captured payment is recorded on the booking.

### ISS-INSTALL-15 · An installation-payment capture message overwrites the whole booking with a blank record · Critical · confirmed · step 05-on-site-setup
- **Detail:** Formerly ISS-BOOKING-01. Confirmed in code (carried); whether any sender still sends the message is UNKNOWN (no sender in the snapshot).
- **Symptom:** A booking loses its name, address, account, group, slot, happy code and deposit fields.
- **Cause:** The handler for the capture-installation-payment message builds an empty booking object and saves it over the row, which the save writes in full (`booking-service-java/src/main/java/com/wiom/service/impl/BookingCaptureInstallationPaymentService.java:97-104, 147-154`; `repository/postgres/BookingRepository.java:40-158`). The message key is still routed (`QueueConsumerService.java:168-170`).
- **Effect:** A live booking or installed customer becomes a stub; refunds and the install can no longer find their transactions.
- **Risk to a solution:** Must not reuse this handler or send this message. Any new payment path must update fields, never replace the row.

### ISS-INSTALL-16 · The install-day payment screens call a pending payment failed and offer a retry, so a customer can pay twice · Critical · suspected · step 05-on-site-setup
- **Detail:** Formerly ISS-BOOKING-58, install-day leg. App behaviour confirmed, carried; whether the payment service refunds the first payment is UNKNOWN.
- **Symptom:** After the pending countdown the customer sees "Payment failed! Any debited amount will be refunded within 4–7 days" and pays again; both payments can land.
- **Cause:** The deposit pending screen goes to the failed screen when its timer ends, whatever the payment's real state, and the failed screen's only button retries (`CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/navigation/InstallationNavGraph.kt:1262-1291, 1330-1343`; `.../ui/SecurityDepositFailedScreen.kt:46-89`). No Wiom code refunds a payment that settles later; the booking service records the latest transaction (`SdPaymentService.java:98-100`; `QueueConsumerService.java:640-643`). The booking-fee leg of the same defect stays in `booking-fee-to-address` as ISS-BOOKING-58.
- **Effect:** The customer can pay the deposit or the installation payment twice, and a later cancel refunds only the one on the booking.
- **Risk to a solution:** Must not treat the app's "failed" as no payment, or add retries without a single payment record per purpose.

### ISS-INSTALL-17 · A booking that found no CSP is closed twice by Connection Lifecycle OS, and each closure refunds · Critical · confirmed · step 07-failure-and-cancellation
- **Detail:** Confirmed in code (new 2026-10-09); whether the legacy payment service refuses the second refund is UNKNOWN (its code is not in the snapshot).
- **Symptom:** A booking that no CSP could take gets a cancel and full refund when routing gives up, then a second cancel and full refund when the request expires.
- **Cause:** On a routing failure Connection Lifecycle OS sends the booking service a closure but leaves the connection REQUESTED (`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1614-1671`); the request-expiry timer later deactivates it and sends a second closure. Its emitter states it does not deduplicate closures and leaves that to the booking service (`.../infrastructure/messaging/rabbit/BookingClosureSignalEmitter.java:20-50`). The first closure reaches the booking service's closure handler, which cancels with a full refund (`booking-service-java/src/main/java/com/wiom/service/impl/BookingLifecycleService.java:480-545`). The second reaches the deactivation handler, which reads neither Booking status nor Customer booking state: it skips only a booking whose payment status is already negative, which a system cancel leaves untouched until the payment service reports the booking-fee refund started, and which never turns negative for a booking with no booking-fee transaction (`ConnectionDeactivatedService.java:64-68, 111-115`). The shared cancel then runs again with no already-cancelled guard (ISS-BOOKING-18 in `booking-fee-to-address`).
- **Effect:** Two refund requests for one booking: the booking fee (`booking-fee-to-address`), the installation payment and, on a full refund, the deposit.
- **Risk to a solution:** Must not add a closure or refund path without one shared refund record; must not rely on Connection Lifecycle OS to send one closure per booking.

## High

### ISS-INSTALL-18 · The connection request and cancellation calls are fire-and-forget, and the install side's consumers drop failed messages · High · confirmed · step 01-connection-request
- **Detail:** Formerly ISS-BOOKING-25. Re-checked 2026-10-09. Also in steps 03, 05.
- **Symptom:** A booking reads confirmed with no connection; a cancel never reaches the CSP side; a slot, fee-paid or arrival message is lost.
- **Cause:** The booking service logs and drops failures of both calls (`booking-service-java/src/main/java/com/wiom/service/impl/CspConnectionService.java:36-52, 62-95`). Its queue handler catches every error (`QueueConsumerService.java:205-208`). TAS's consumers mark a message processed in its own transaction before handling it, so a failed slot-confirmed or fee-paid message is dropped as a duplicate on redelivery (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/rabbit/idempotency/RabbitMessageIdempotencyService.java:36-45`). TAS's and Connection Lifecycle OS's messages to the booking service are sent after commit with no outbox, and publish errors are swallowed (`BookingInstallationEventBridge.java:384-410`; `BookingClosureSignalEmitter.java:64-101`).
- **Effect:** Bookings and installs drift apart until the 14-day cap (`booking-fee-to-address`) fires.

### ISS-INSTALL-19 · The two-day "no CSP action" timer fires on bookings a CSP is working · High · confirmed · step 02-csp-allocation
- **Detail:** Formerly ISS-BOOKING-26. Carried.
- **Symptom:** A customer whose Technician is assigned, or whose Netbox is set up, is told no CSP has acted.
- **Cause:** The timer checks Customer booking state values that mark active work, which nothing writes, and never reads Booking status (`booking-service-java/src/main/java/com/wiom/service/impl/BookingLifecycleService.java:268-334`; `domain/enums/BookingLifecycleState.java:84-90`).
- **Effect:** Wrong delay messages; Customer booking state reads NO_CSP_ACTION_YET_DELAYED on live installs.

### ISS-INSTALL-20 · A late acceptance-timeout echo can cancel and reroute the CSP that took over · High · confirmed · step 02-csp-allocation
- **Detail:** Formerly ISS-BOOKING-27. Carried.
- **Symptom:** A booking moves away from the CSP it was just rerouted to.
- **Cause:** On an acceptance timeout TAS cancels every open install on the connection, and Demand Allocation OS's timeout reroute has no CSP check; a backstop sweep sends the timeout again (`.../tas/install/application/impl/InboundEventProcessingServiceImpl.java:155-174`; `.../demand_allocation/application/impl/AllocationServiceImpl.java:203-246`; `BatchTriggerServiceImpl.java:34, 69-70`).
- **Effect:** Extra reroutes; the same-connection limit can then bar the right CSP.

### ISS-INSTALL-21 · Cancel on site strands the connection; no app sends it · High · confirmed · step 07-failure-and-cancellation
- **Detail:** Formerly ISS-BOOKING-28. Carried.
- **Symptom:** After an on-site cancel the connection stays PENDING_INSTALL, the allocation ACCEPTED, and nothing reroutes or closes the booking.
- **Cause:** TAS's on-site cancel emits only an event nobody subscribes to and cancels its timers (`CandidateWorkflowServiceImpl.java:2056-2121`). The CSP app declares the call but never uses it (`wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/HomeApiService.kt:264-269`).
- **Effect:** A stranded booking waits for the 14-day cap.

### ISS-INSTALL-22 · A pre-install cancellation or retry exhaustion never finishes · High · confirmed · step 07-failure-and-cancellation
- **Detail:** Formerly ISS-BOOKING-29. Re-checked 2026-10-09 (timer mapping).
- **Symptom:** Connections sit in PENDING_DEACTIVATION; allocations never release.
- **Cause:** The deactivation-complete timer is removed in code and nothing sends deactivation complete (`.../connection_lifecycle/infrastructure/scheduling/ConnectionTimeoutScheduler.java:74-137`). Demand Allocation OS releases only on deactivated (`.../demand_allocation/application/impl/InboundEventProcessingServiceImpl.java:348-375, 431-468`).
- **Effect:** CSP utilisation and capacity counts keep dead bookings.

### ISS-INSTALL-23 · The "installed" stage is published even when the happy code is wrong · High · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-30. Re-checked 2026-10-09.
- **Symptom:** IVR adds a customer whose install has not completed to its post-install call list.
- **Cause:** The booking service publishes the installed stage outside the code-match branch (`BookingService.java:790-806`); IVR acts on it (`ivr-service/src/main/java/com/wiom/customer/outbound/infra/listener/CustomerInstallationUpdateListener.java:42-55`, carried).
- **Effect:** False install signals after every wrong try.

### ISS-INSTALL-24 · A "task cancelled" message without the further-attempts flag closes and refunds the booking · High · confirmed · step 07-failure-and-cancellation
- **Detail:** Formerly ISS-BOOKING-31. Re-checked 2026-10-09.
- **Symptom:** A decline or failure that should reroute instead cancels the booking with a full refund.
- **Cause:** The booking service reads a missing or non-true flag as final (`QueueConsumerService.java:1339-1352`).
- **Effect:** Bookings closed while Connection Lifecycle OS still reroutes them.

### ISS-INSTALL-25 · The Technician App shows every unknown install state as a new task with a start button · High · confirmed · step 04-technician-and-arrival
- **Detail:** Formerly ISS-BOOKING-33. Carried.
- **Symptom:** A cancelled, declined or completed install shows "new task" and Start.
- **Cause:** The app's state list is short and anything unknown falls back to the delegated-not-started state (`Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/install/InstallState.kt:3-26`).
- **Effect:** Technicians visit cancelled bookings.

### ISS-INSTALL-26 · A fee-paid message is dropped when the connection is not waiting for install · High · confirmed · step 05-on-site-setup
- **Detail:** Formerly ISS-BOOKING-34. Re-checked 2026-10-09.
- **Symptom:** The customer paid, but TAS still waits at FEE_COLLECTION_PENDING.
- **Cause:** TAS resolves the fee-paid message only against a PENDING_INSTALL connection and acknowledges and drops it otherwise (`.../tas/install/infrastructure/messaging/rabbit/consumer/SuccessfulPaymentEventListener.java:150-170`), so a payment before the CSP's first act is lost. A payment after the CSP's first act but before the identity step is kept as a pre-paid flag (`.../application/impl/InboundEventProcessingServiceImpl.java:841-918`).
- **Effect:** On-site setup stalls; the Technician waits on a paid customer.

### ISS-INSTALL-27 · No app can resend the happy code, so three wrong codes leave the install stuck · High · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-53. Re-checked 2026-10-09 (TAS lock).
- **Symptom:** After three wrong codes the Technician cannot finish; the connection stays PENDING_INSTALL, the Netbox is not deployed and no payout starts.
- **Cause:** TAS refuses every code once the count reaches the limit until a resend (`InstallationGuards.java:151-158`; `OtpServiceImpl.java:269-316`). Both apps declare the resend and never call it, and show no count (`wiom-csp-app/core/network/src/main/java/com/wiom/csp/core/network/service/InstallationApiService.kt:322-336`; `Technician-App/core/network/src/main/java/com/wiom/technician/core/network/service/InstallationApiService.kt:165-179`). The install deadline no longer applies once the connection-info step is done (`CandidateWorkflowServiceImpl.java:2883-2885, 2907-2961`). The route itself works: TAS's resend resets the count (`csp-tas-service/.../install/application/impl/OtpServiceImpl.java:296-315`) and the CSP gateway exposes it (`csp-gateway-service/.../install/controller/InstallController.java:326-331`); TAS's issue step is a no-op, so the code stays the same (`I2e1BookingHappyCodeOtpAdapter.java:30-34`). Re-checked 2026-10-10, fix pass 3.
- **Effect:** A finished install stuck with no path forward; the booking side may still auto-verify and tell the customer internet is on.

### ISS-INSTALL-28 · The CSP app's change-Technician sheet assigns the person tapping by default · High · confirmed · step 04-technician-and-arrival
- **Detail:** Formerly ISS-BOOKING-55. Carried.
- **Symptom:** An Admin or owner who opens "Change" on a teammate's install and taps "Send to team" becomes the doer; the teammate is taken off and the customer is sent the new name and number.
- **Cause:** The sheet pre-selects the signed-in user and its one button sends (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/ExecutorAssignmentSheet.kt:54-102`; `TaskDrilldownScreen.kt:931-939, 1271-1285`). The card then reads "scheduled today" before the server answers (`HomeViewModel.kt:1900-1928`).
- **Effect:** Installs move to someone who never meant to take them; the field visit can be missed.

### ISS-INSTALL-29 · The CSP app's exit screens promise customer outreach and an area-wide effect that the platform does not deliver · High · confirmed · step 07-failure-and-cancellation
- **Detail:** Formerly ISS-BOOKING-62. Re-checked 2026-10-09. Also in step 02.
- **Symptom:** A CSP reports "customer unreachable" or "customer refused", is told Wiom will talk to the customer, and waits or gives up the booking; a CSP who declines is told bookings near this place will not be sent again.
- **Cause:** "Okay, I will wait" and "let Wiom talk to the customer" only close the sheet and log an analytics event (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/viewmodel/HomeViewModel.kt:2108-2126`; `app/src/main/java/com/wiom/csp/navigation/AppNavGraph.kt:548-557`); every exit submit sends only a reason code and free text (`HomeViewModel.kt:2251-2270`). The decline-confirmed screen and the coverage-assist notice say connections near this place will not be sent (`app/src/main/assets/install_labels_v1.4_hi_en.json:562-565, 574-596`), while Demand Allocation OS records the refusal for this one connection (`csp-os-yaml/services/csp-demand-allocation-service/.../infrastructure/persistence/AllocationCspExitRepository.java:22-24`). The quality promise holds by the scoring rules: Quality OS counts a reported failure only for "No one free to install it" with a Technician named, leaves "Couldn't reach the customer" unscored and excludes the rest (`csp-os-yaml/services/csp-quality-service/src/main/java/io/wiom/csp/quality/domain/service/InstallAttributionService.java:33-60`; `V41__ref_install_attributable_reasons.sql:20-33`); declines are logged only (`.../quality/application/impl/InboundEventProcessingServiceImpl.java:325-336`). The opposite promise does not hold: for rollout CSPs, choosing not to install after "customer unreachable" shows "Your quality will drop. Still not going to install this connection?" (`HomeViewModel.kt:2115-2145, 2183-2205`; `AppNavGraph.kt:529-559`; `feature/home/.../install/UnreachableQualityWarningSheet.kt`; label `decline.quality_warning.title` in `app/src/main/assets`), while that reason is outside the seeded counted set (re-checked 2026-10-10; the set is editable without a release). Rollout CSPs are never offered the one counted reason: their decline set is cable-can't-reach, no device, another; their failure-report set is customer said no, customer unreachable, no device, another (`csp-tas-service/src/main/resources/db/migration/V100__install_reason_capture_point_v2.sql:19-29`; `ReasonCaptureServiceImpl.java:95-140`); legacy CSPs get the whole shown catalog at both moments (`V098__install_reason_capture_point.sql:54-58`; `V091__install_reason_catalog.sql:40-60`).
- **Effect:** CSPs wait on calls nobody makes and misread what a decline costs them; a CSP whose customer is unreachable is told its quality will drop when the seeded rules do not count it.

### ISS-INSTALL-30 · The customer's Wi-Fi credentials reach the Netbox by an unacknowledged push, and "Netbox ready" is sent regardless · High · confirmed · step 05-on-site-setup
- **Detail:** Formerly ISS-BOOKING-66. Confirmed in the booking service (carried); the remote service is outside the snapshot.
- **Symptom:** The customer is told the Netbox is ready, but the network name or password they set does not work.
- **Cause:** The booking service pushes the name and password to a remote queue at the password save (Netbox linked) and at first-plan activation, fire-and-forget (`CreateSignalService.java:64-149`; `AccountService.java:89-127`; `CreatePlanService.java:66-83`). The "Netbox ready" message goes out inside activation, before that push (`CreatePlanService.java:246, 307`).
- **Effect:** Installs complete on a Netbox whose network the customer cannot join; nothing detects it.

### ISS-INSTALL-31 · After install, the chat can send no reply at all · High · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-67. Carried.
- **Symptom:** A newly installed customer writes in chat and gets nothing back.
- **Cause:** When the customer-status lookup fails or returns unknown, the chat falls back to the booking rail, which reads the install as complete and returns success with no message (`booking-service-java/src/main/java/com/wiom/service/workflow/CustomerWorkflowRoutingService.java:173, 213-256`).
- **Effect:** The service-request intake (hand-off to `service-task-to-resolution`) is unreachable for these customers.

### ISS-INSTALL-52 · A changed Technician, or the next CSP's Technician after a failure, never reaches the customer · High · confirmed · step 04-technician-and-arrival
- **Detail:** Confirmed in code (new 2026-10-09). Also in step 07.
- **Symptom:** The customer's chat and masked-calling link still name the first Technician after the CSP changes the Technician, or after a reroute brings a new CSP; no "Technician changed" message arrives; the no-arrival breach timer is not re-armed.
- **Cause:** TAS sends the same Technician-assigned message for a first naming and a change (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/BookingInstallationEventBridge.java:120-219`). The booking service refuses it once the install marker is set and Booking status is INSTALLATION_ROHIT_ASSIGNED or later (`booking-service-java/src/main/java/com/wiom/service/impl/SlotService.java:84-97`; `domain/entity/dynamodb/MBooking.java:751-754`), throws (`SlotService.java:236-242`), and its handler swallows the error at debug level before the masked-calling link, the message and the breach timer run (`QueueConsumerService.java:1078-1132`). The reassign message that would send "Technician changed" is never sent by TAS (`QueueConsumerService.java:1304-1322`; no sender in TAS). A failure does not reset Booking status, so a rerouted CSP's naming is refused the same way.
- **Effect:** The customer calls or waits for someone who is no longer coming; the booking's view of who installs is stale. The change works only after a no-arrival breach has moved the status below INSTALLATION_ROHIT_ASSIGNED.
- **Risk to a solution:** Must not rely on the customer knowing who the current Technician is.

### ISS-INSTALL-53 · A CSP date change reaches the customer as a message but not the booking's date, so the booking's breach messages run on the old date · High · confirmed · step 03-install-date
- **Detail:** Confirmed in code (new 2026-10-09).
- **Symptom:** The customer is told the install day changed, then at the end of the old day is told the date passed with no Technician (or that the Technician did not arrive), naming the old date.
- **Cause:** TAS moves its own date and sends the booking service a date-moved message (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/CandidateWorkflowServiceImpl.java:876-1041`; `.../infrastructure/messaging/BookingInstallationEventBridge.java:255-298`). The booking service only sends the customer a date-changed message (`booking-service-java/src/main/java/com/wiom/service/impl/QueueConsumerService.java:1157-1166`; `SlotService.java:464-490`); it never updates the booking's stored date or re-arms its breach timers. TAS re-sends the Technician-assigned message with the new date only when a Technician is named, and the booking service refuses it then (ISS-INSTALL-52).
- **Effect:** The booking's date, status and breach messages disagree with TAS's; the customer gets contradictory messages and may be offered a re-pick of a date that was never missed.
- **Risk to a solution:** Must not read the booking's stored date as the install date after a CSP date change.

### ISS-INSTALL-56 · The install marker can move back from VERIFY_HAPPY_CODE, and the request expiry then cancels and fully refunds an installed customer · High · suspected · step 06-handshake-and-completion
- **Detail:** New 2026-10-10, fix pass 1. Both booking-service writers are read in code; whether either fires after the task completion handshake depends on a sender outside the snapshot. Also in step 07.
- **Symptom:** A customer whose task completion handshake passed reads "Setup pending" again in the customer app; if the Netbox read unbound at installation confirmed, seven days later the booking is cancelled as UNSERVICEABLE_V2 and the booking fee, installation payment and deposit are refunded while the customer has internet.
- **Cause:** Both writers of BOOKING_CREATE_SIGNAL set the marker with no check of its current value: the Netbox-side signal handler (`booking-service-java/src/main/java/com/wiom/service/impl/QueueConsumerService.java:141-143` → `BookingService.java:2429-2454, 2519-2535`; its sender is in no repo of the snapshot) and the customer's password save once a Netbox is linked (`CreateSignalService.java:76-100, 193-205`). The customer app stops offering the password save once it reads VERIFY_HAPPY_CODE: it switches to the after-install view and routes the naming button to the customer backend's change screen (`CustomerApp-KOTLIN/feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt:1176-1181, 1872-1881`; `core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt:300-313`), so the app path needs a screen opened before the task completion handshake (inferred). The deactivation handler's only install guard is the marker reading VERIFY_HAPPY_CODE; it reads neither Booking status nor the happy code flag (`ConnectionDeactivatedService.java:64-75, 118-122`; `domain/enums/InstallationCompletionIntegrationPoints.java`). Connection Lifecycle OS sends that message only at the request expiry (`csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:938-982`; `.../messaging/rabbit/BookingClosureSignalEmitter.java:63-78`), which reaches a connection whose task completion handshake passed only after an unbound reading (ISS-INSTALL-08). The closure and 14-day-cap handlers are safe: they skip Booking status NETBOX_CONFIGURED or later (`BookingLifecycleService.java:480-545`).
- **Effect:** The booking's completion record goes backwards (the customer app's banner, which reads only the marker, drops from "Live"); with ISS-INSTALL-08, money paid back to a served customer and a cancelled booking for a working install.
- **Would be Critical if:** the Netbox-side signal can arrive after the task completion handshake (a repeat signal, or a late one). Settles: the sender's code (Netbox remote service) and booking data on markers that went back.
- **Risk to a solution:** Must not read the install marker as the completion record; the happy code flag, set only by the happy code check, does not move back (`BookingService.java:709`).

### ISS-INSTALL-57 · The 24-hour auto-verify completes a booking that was cancelled after it was armed · High · suspected · step 06-handshake-and-completion
- **Detail:** New 2026-10-10, fix pass 1. The code path is read; whether a cancel is reachable between arming and the task completion handshake depends on which chat buttons the customer still holds and on the Wiom-side cancel routes' callers. Also in step 07.
- **Symptom:** 24 hours after a cancel, a cancelled and refunded booking reads installed: marker VERIFY_HAPPY_CODE, the customer account marked installed in the legacy user registry, "auto-confirmed" and installation-completed messages, the customer-timeline events on days 3, 7 and 25 after install, and any Acquisition Offer redeemed as a further plan of extra internet days.
- **Cause:** The timer is a booking-events record armed at the password save with a Netbox linked or at the first plan (`CreateSignalService.java:150-165`; `CreatePlanService.java:345-365`). Its handler checks only that the booking exists, the happy code flag is unset and a code exists (`EventExecutionService.java:57-60`; `BookingService.java:856-880`); it reads no Booking status. No cancel path clears the code or disarms the timer: the shared cancel and the customer cancel keep the code (`BookingService.java:1604-1846`; `CancelBookingService.java:141-235, 434-448`), and the one "cancel all events" call, in the deactivation handler, clears a different event table (`EventSchedulerService.java:95-130, 134-160`; `ConnectionDeactivatedService.java:76-80`). The completion steps run in full (`BookingService.java:683-760`; `AccountService.java:44-73`; `WelcomeOfferRewardService.java:76-95`). The customer app's banner shows "Service stopped" for BOOKING_CANCELLED, but "Live" for an UNSERVICEABLE_V2 booking (`ChatViewModel.kt:1273-1293`).
- **Effect:** A refunded customer marked installed, with a further plan of extra internet days from the Acquisition Offer; Customer booking state reads INSTALLED when no closure path wrote it first.
- **Would be Critical if:** a cancel is reachable between the timer's arming (Booking status DEVICE_ALLOTED or NETBOX_CONFIGURED) and the task completion handshake. Settles: the chat templates' cancel buttons; callers of the Wiom-side cancel routes; booking data.
- **Risk to a solution:** Must not rely on "cancelled" meaning no completion side effects follow.

### ISS-INSTALL-58 · Wiom Hub shows a deposit refund as a booking-fee refund and nothing of the installation-payment refund · High · confirmed · step 07-failure-and-cancellation
- **Detail:** New 2026-10-10, fix pass 1.
- **Symptom:** A Wiom CX team member checking a failed install's refund sees "Booking Fee Refund Status: Completed Refund" when the deposit refund completed, and no line for the installation payment.
- **Cause:** Booking Detail's Refund section has only "Booking Fee Refund Status" and "Booking Fee Refund Time", worked out from Booking payment status (`wiom-hub/src/containers/user-search/customer/booking-detail/BookingDetailContent.tsx:219-226, 242, 333-342`; `customerhelper.ts:287-293`). The deposit's refund-completed message writes COMPLETED_REFUND to that same field (`booking-service-java/src/main/java/com/wiom/service/impl/QueueConsumerService.java:865-915`). Installation-payment refund results are never stored. The Refund Requests queue lists plan refunds from the customer backend only (`wiom-hub/src/api/refund.ts:1-60, 126-140`).
- **Effect:** The team that answers the customer cannot see whether the install-day money came back, or reads the deposit's result as the booking fee's; no Hub screen re-sends either.

### ISS-INSTALL-60 · Wiom Hub's install-photos dialog calls a TAS route the snapshot's TAS does not have · Medium · confirmed · step 05-on-site-setup
- **Detail:** Confirmed at the snapshot refs (new 2026-10-10, fix pass 1).
- **Cause:** Customer Info's "View all images" calls `GET /api/internal/install/candidates/images?account_id=` on TAS (`wiom-hub/src/api/csp-tas-service.ts:309-336`; `CustomerInfo.tsx:493-515, 1108-1113`). TAS has only a per-task route, `/api/install/candidates/{id}/images`, and its internal install-task query controller has no images route (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/api/CandidateImagesController.java:16-31`; `InternalInstallCandidateQueryController.java:48-106`).
- **Effect:** The only Hub view of on-site photos shows "Failed to fetch installation images" at these refs.

### ISS-INSTALL-61 · The Technician App never shows a late install, and shows a reported failure as a bare red "time has run out" · High · confirmed · step 04-technician-and-arrival
- **Detail:** New 2026-10-10, fix pass 2; round 1 lead P2-1. Also in step 07.
- **Symptom:** A Technician whose install is past its date sees no red or amber timer; a Technician whose CSP reported the install failed sees a red "समय निकल गया" (time has run out) banner, no button, no reason and no message.
- **Cause:** The CSP gateway lowercases the timer state (`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/feed/service/HomeFeedService.java:487, 680-686`); the Technician App maps only `"URGENT"` and `"OVERDUE"` (`Technician-App/feature/home/src/main/java/com/wiom/technician/feature/home/TaskFeedRepository.kt:77-81`; `core/network/.../service/HomeApiService.kt:54`), so every task reads NORMAL (`TaskCard.kt:149-153`); amber comes only from the accent TAS derives from URGENT (`TaskCard.kt:55-61`; `csp-tas-service/.../aggregation/service/AggregationEngine.java:387-393`). The app's only red install banner is for INSTALLATION_REPORTED_FAILED, with no button (`feature/home/.../install/InstallDrilldownScreen.kt:348-385`; `InstallState.kt`; `app/src/main/assets/technician_labels_hi_en.json:36-38`). No event reaches the Technician on a failure report (`csp-notification-service/src/main/resources/application.yml:49-158`).
- **Effect:** A late Technician is not warned; one whose job was taken away learns it only from a red screen with no reason, after the CSP has spent one of the customer's tries.

### ISS-INSTALL-62 · The 48-hour delay message is dropped outside working hours · Medium · confirmed · step 02-csp-allocation
- **Detail:** New 2026-10-10, fix pass 2; round 1 lead P3-1.
- **Cause:** The zero-action window sends its delay message through a dispatcher that sends only between 09:00 and 21:00 India time and otherwise returns "deferred"; the caller ignores the return and nothing re-sends it (`booking-service-java/src/main/java/com/wiom/service/impl/BookingLifecycleService.java:308-331`; `QuietHoursDispatcher.java:60-75`; `config/booking/LifecycleConfiguration.java:50-60`). Only the address reminder re-schedules on a deferral (`BookingLifecycleService.java:248-256`).
- **Effect:** A customer whose request went in the evening or at night gets no delay message at 48 hours; Customer booking state still moves.

## Medium

### ISS-INSTALL-32 · The CSP app's push "I can install" does not accept the booking · Medium · confirmed · step 02-csp-allocation
- **Detail:** Formerly ISS-BOOKING-63. Carried.
- **Cause:** Accept and decline on the FPN only open the detail (`wiom-csp-app/app/src/main/java/com/wiom/csp/MainActivity.kt:860-869`); the dismiss copy fixes the window at 4 hours while the real one is Demand Allocation OS's acceptance window (2 hours, code default).
- **Effect:** A CSP who tapped accept can lose the booking when the acceptance window passes.

### ISS-INSTALL-33 · The install screens tell the customer an extra-internet-days count that no plan backs · Medium · confirmed · step 05-on-site-setup
- **Detail:** Formerly ISS-BOOKING-61. Carried.
- **Cause:** The Technician App's deposit and recharge-information screens show "N days of internet", where N comes from a CSP gateway constant: 14 for groups I and I1, 2 for every other group (`csp-os-yaml/services/csp-gateway-service/src/main/java/in/wiom/gateway/home/dto/response/InstallDetails.java:150-159`; `Technician-App/.../PaygSystemInfoScreen.kt:65-67`).
- **Effect:** The customer is taught the wrong date to recharge by. `recharge-to-isp-renewal` records the customer-facing side as ISS-RECHARGE-58.

### ISS-INSTALL-34 · The J groups can be sent a blank happy code · Medium · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-60. Carried.
- **Cause:** The rating's code reveal skips the "no code yet" hold for the J groups, J1 to J5R (`booking-service-java/src/main/java/com/wiom/service/impl/RatingService.java:80-103`).
- **Effect:** The customer has no code to give; the install waits for a repeat rating or the auto-verify.

### ISS-INSTALL-35 · The CSP card's colour and the install timeline misstate urgency and who acted · Medium · confirmed · step 04-technician-and-arrival
- **Detail:** Formerly ISS-BOOKING-56. Carried.
- **Cause:** The CSP gateway shows red only when TAS's badge still reads NORMAL after the deadline, so a card already amber never turns red (`csp-os-yaml/services/csp-gateway-service/.../feed/service/HomeFeedService.java:670-686`). The teammate status line reads "Wait for installation day" after the day; at ARRIVED_AT_SITE a literal "{name}" shows (`wiom-csp-app/feature/home/.../ui/feed/TaskCard.kt:425-460, 513-530`). The "Updates" timeline fills every row with the current assignee (`csp-tas-service/.../CandidateTimelineQueryServiceImpl.java:121`).
- **Effect:** CSPs misjudge which installs are about to be removed and who did what.

### ISS-INSTALL-36 · The customer app shows "Payment successful" from the phone's payment library, before any server records the payment · Medium · confirmed · step 05-on-site-setup
- **Detail:** Formerly ISS-BOOKING-57. Carried.
- **Cause:** On the payment library's "charged" result the app shows the success screen with the amount, with no server check (`CustomerApp-KOTLIN/feature/installation/src/main/java/com/wiom/feature/installation/viewmodel/InstallationViewModel.kt:263-291`); the server's own confirmation arrives later as a chat message (`SdPaymentService.java:174-189`).
- **Effect:** The customer tells the Technician they paid while TAS still waits.

### ISS-INSTALL-37 · Slot auto-confirm does not exist, yet the IVR schedule records it · Medium · confirmed · step 03-install-date
- **Detail:** Formerly ISS-BOOKING-36. Carried.
- **Cause:** Auto-confirm is a no-op in the booking service (`SlotAutoConfirmService.java:20-24`) while the IVR schedule writes AutoConfirmed after the last try (`IvrCallSchedulerService.java:298-316`). TAS's confirm timeout and nudge have no handler (`InternalTaskController.java:118-134`).
- **Effect:** An unanswered slot proposal waits until the breach timer; the record says confirmed.

### ISS-INSTALL-38 · Proposed slot dates are not checked · Medium · confirmed · step 03-install-date
- **Detail:** Formerly ISS-BOOKING-37. Carried.
- **Cause:** TAS never calls its slot-validity and per-day guards (`CandidateWorkflowServiceImpl.java:1089-1108`; `InstallationGuards.java:52-72`); the CSP app sends a fixed noon time.
- **Effect:** Past dates can be proposed.

### ISS-INSTALL-39 · The customer app's slot confirm fails silently, and some groups are sent back to the date page after a CSP proposal · Medium · confirmed · step 03-install-date
- **Detail:** Formerly ISS-BOOKING-38. Carried.
- **Cause:** `ChatViewModel.kt:2211-2242` (no error shown); `SlotUpfrontPlacement.kt:92-128` (a CSP proposal does not count as the customer's choice); the reschedule button only closes the dialog (`CancelBookingReasonScreen.kt:138-141`).

### ISS-INSTALL-40 · The apps move past arrival when mark-arrived fails · Medium · confirmed · step 04-technician-and-arrival
- **Detail:** Formerly ISS-BOOKING-39. Re-checked 2026-10-09 (Technician App).
- **Cause:** `Technician-App/feature/installation/.../viewmodel/InstallationViewModelNew.kt:838-857` runs the next screen whether or not the call worked; `wiom-csp-app/.../InstallationViewModelNew.kt:958-980` (carried).
- **Effect:** Setup steps fail on a task TAS still reads TECHNICIAN_ASSIGNED.

### ISS-INSTALL-41 · Deposit amounts shown to the field and to the customer disagree with the booking · Medium · confirmed · step 05-on-site-setup
- **Detail:** Formerly ISS-BOOKING-40. Carried.
- **Cause:** The Technician App shows a fixed ₹300 on the pay-as-you-go screens and the payment card (`Technician-App/.../PaygAcceptanceScreen.kt:138-153`; `PaymentChecklistScreen.kt:298-321`); the CSP app shows no amount; the customer app pays its cached deposit amount, 0 when missing (`CustomerApp-KOTLIN/.../InstallationViewModel.kt:215-351`).

### ISS-INSTALL-42 · Money and wording shown to CSPs and Technicians is fixed in the apps · Medium · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-41. Carried.
- **Cause:** The CSP app's booking push falls back to a fixed ₹750 per connection (`BookingFpnOverlay.kt:404`); its happy code screen still names the retired Technician bonus (`FinalStepScreens.kt:1148-1151`); the Technician App shows a fixed per-task amount and dates after rating (`LotterySunsetScreen.kt:120-150, 222-235`).

### ISS-INSTALL-43 · The customer's rating of the visit is never stored · Medium · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-42. Carried.
- **Cause:** The call to the rating service is commented out (`RatingService.java:66-67`).

### ISS-INSTALL-44 · The Technician's rating of the customer is unbounded and gates an incentive nobody reads · Medium · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-43. Carried.
- **Cause:** Only a not-null check (`SubmitRatingRequest.java:8`); the incentive event has no listener (`csp-tas-service/src/main/resources/application.yml:161`).

### ISS-INSTALL-45 · The happy code flag is saved before completion runs · Medium · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-44. Re-checked 2026-10-09.
- **Cause:** `BookingService.java:705-733`: the flag is saved, then completion and the lifecycle move run; if they fail, every retry short-circuits as verified and Customer booking state never reaches INSTALLED.

### ISS-INSTALL-46 · TAS timers that never fire · Medium · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-45. Re-checked 2026-10-09.
- **Cause:** Task expiry is never scheduled and its handler does nothing, so INSTALLATION_EXPIRED is unreachable; RATING_PENDING has no timeout; the badge never returns to NORMAL; reminders go to the first open install on a connection (`CandidateWorkflowServiceImpl.java:2662-2679, 2688-2745`; `InternalTaskController.java:65-134`).

### ISS-INSTALL-47 · Connection Lifecycle OS reports every install as late · Medium · confirmed · step 06-handshake-and-completion
- **Detail:** Formerly ISS-BOOKING-46. Carried.
- **Cause:** TAS never sends installation complete, so the quality signal's on-time flag is always false (`.../connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:1816-1818`).

### ISS-INSTALL-48 · Allocation states skip the state machine, and one counter never matches · Medium · confirmed · step 02-csp-allocation
- **Detail:** Formerly ISS-BOOKING-47. Re-checked 2026-10-09 (state writes); counter suspected.
- **Cause:** A retry writes ACCEPTED to UNASSIGNED directly; DECLINED and REASSIGNED are never stored; REALLOCATION_PENDING has no exit in this workflow; the same-connection counter is matched as text against stored structured text (`.../demand_allocation/application/impl/InboundEventProcessingServiceImpl.java:474-614`; `AllocationServiceImpl.java:268-312, 460-478`).

### ISS-INSTALL-49 · A pre-acceptance install deadline failure is refused by Connection Lifecycle OS · Medium · confirmed · step 02-csp-allocation
- **Detail:** Formerly ISS-BOOKING-48. Carried.
- **Cause:** Documented in code at `CandidateWorkflowServiceImpl.java:2380-2386`: the failure event reaches a REQUESTED connection and is rejected.

### ISS-INSTALL-50 · Wiom Hub's booking detail mislabels statuses and cancellations · Medium · confirmed · step 07-failure-and-cancellation
- **Detail:** Formerly ISS-BOOKING-49, booking-detail part. Carried.
- **Cause:** The Hub's status map lacks fourteen booking statuses and labels 40, 41 and 50 alike (`wiom-hub/src/api/booking.ts:52-73`); every BOOKING_CANCELLED shows "cancelled by customer", and the cancel time can come from a CSP-decline event (`BookingDetailContent.tsx:288-289`); a cancel wipes the address and event times the detail view reads (`BookingService.java:1823-1846`); the Mark Unserviceable and Reject Task buttons call routes that do not exist (`wiom-hub/src/api/supplyChain.ts:78-83, 150-160`).

### ISS-INSTALL-54 · In the acceptance rollout, a customer's date that arrives while the task waits for acceptance is dropped · Medium · confirmed · step 03-install-date
- **Detail:** Confirmed in code (new 2026-10-09); reach depends on the rollout mode (code default off).
- **Cause:** TAS's slot listener routes a late customer date only to tasks at ASSIGNED, AWAITING_SLOT_PROPOSAL or AWAITING_CUSTOMER_SCHEDULE, and acknowledges it as a no-op for a task at AWAITING_CSP_ACCEPTANCE; the parked-retry job uses the same set (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/infrastructure/messaging/rabbit/consumer/BookingSlotConfirmedListener.java:62-77, 268-309`; `.../application/impl/ParkedBookingSlotConfirmationRetryJob.java:28-61`).
- **Effect:** After the accept the task waits at AWAITING_SLOT_PROPOSAL for a date the customer already gave; a CSP proposal is then ignored by the booking service, and the install deadline ends the task.

### ISS-INSTALL-59 · The CSP app's booking-decision flag is not tied to TAS's acceptance rollout, and a CSP with the flag but outside the rollout cannot take a customer-dated booking · Medium · confirmed · step 02-csp-allocation
- **Detail:** Confirmed in code (new 2026-10-10, fix pass 1; re-judged from the code alone 2026-10-14, High → Medium: it bites only when the two switches are set out of step, and both are off by code default).
- **Symptom:** A CSP the flag covers but the TAS rollout does not opens a customer-dated booking and sees an empty booking screen; naming a Technician toasts "Please accept the booking first"; there is no accept button; the acceptance window lapses and the booking moves on.
- **Cause:** With the rollout off, TAS creates the task at AWAITING_TECHNICIAN_ASSIGNMENT and latches acceptance only when the connection moves to PENDING_INSTALL, which needs the first act (`csp-os-yaml/services/csp-tas-service/src/main/java/io/wiom/csp/tas/install/application/impl/InboundEventProcessingServiceImpl.java:296-306`; `CandidateWorkflowServiceImpl.java:775-790`). The CSP app enters its booking flow for any customer-dated task with no Technician when the flag is on (`wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/TaskDrilldownScreen.kt:506-517`; `core/model/.../TaskDetail.kt:324-326`), whose content has branches only for AWAITING_CSP_ACCEPTANCE or acceptance received (`.../install/booking/BookingFlowContent.kt:76-150`); both assign paths refuse before acceptance (`TaskDrilldownScreen.kt:893-900`; `HomeViewModel.kt:1874-1883`). The flag is global or per-CSP list (`core/data/.../featureflags/BookingDecisionFlag.kt:34-42`) and is read by the app alone; nothing in the code checks it against TAS's rollout mode, so the two can be set out of step.
- **Effect:** When the flag covers a CSP the rollout leaves out, that CSP cannot take any customer-dated booking; each one bounces to the next CSP after the window.
- **Risk to a solution:** Must not turn on the booking-decision flag for a CSP outside the acceptance rollout.

## Low

### ISS-INSTALL-55 · The CSP app shows a task waiting for a Technician right after an accept, even when the server moved it to wait for a date · Low · confirmed · step 02-csp-allocation
- **Detail:** New 2026-10-09.
- **Cause:** `wiom-csp-app/feature/home/src/main/java/com/wiom/csp/feature/home/ui/drilldowns/install/booking/BookingViewModel.kt:150-192` sets AWAITING_TECHNICIAN_ASSIGNMENT before refetching.

### ISS-INSTALL-51 · The "no active interest" status is never produced · Low · confirmed · step 02-csp-allocation
- **Detail:** Formerly ISS-BOOKING-52. Carried.
- **Cause:** Its timer requires the status to already be NO_ACTIVE_INTEREST (`PartnerDelayedService.java:284-295`).

## Not carried

Issues from the 2026-10-08 register that stay with `booking-fee-to-address` (cause there): ISS-BOOKING-02, -04, -17,
-18, -19, -20, -22, -24, -32, -35, -50, -51, -59, -65; the booking-payment and location-change writers of -03 (its
post-request writers are ISS-INSTALL-04 here); the booking-fee leg of -58 (the install-day leg is ISS-INSTALL-16 here);
the booking-search part of -49 (the booking-detail part is ISS-INSTALL-50 here). ISS-BOOKING-12, -16, -54 and -64 are
owned by `recharge-to-isp-renewal` as ISS-RECHARGE-34, -48, -12 and -14.
