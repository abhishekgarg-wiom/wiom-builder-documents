# Interfaces — address-to-install — Wiom Hub (`wiom-hub`), rows on this side of the split

Copied 2026-10-09 from the staging inventory `booking-to-install/_maintainer/interfaces/wiom-hub.md` (rows on this side of the split only), rewritten in the interface-reader row layout. Code paths are relative to the repo named in the staging file, under the snapshot `~/Claude/.workflow-context-runs/2026-10-08/src/`. A row is a pointer, not a fact; **Ends as** names the action row in `01-actions.md` it became.

## Rows

### Interface: Wiom Hub — Booking Detail
- **Reached from:** Two paths to the same component (`containers/user-search/customer/booking-detail/BookingDetailContent.tsx`): **(a)** inline, as the "Booking Detail" tab inside Booking Detail Search above (no separate navigation, no permission check of its own — inherits the search screen's gate). **(b)** a standalone page `containers/user-search/customer/booking-detail/BookingDetails.tsx` at route `RoutesConstant.USER_SEARCH_BOOKING_DETAIL` (`constants/routes.ts:70`, registered `routes/ExternalModuleRoutes.tsx:270`, lazy import line 55), which reads `localStorage["BookingModuleData"]` (`BookingDetails.tsx:14-23`). **Finding:** nothing in the currently rendered UI writes that key or navigates to this route — the one handler that would (`handleNavigateBooking`, `BookingSearch.tsx:109-113`) is unused (see previous row), so path (b) is presently reachable only by direct URL or browser back/forward, not by any click in this build. A sibling screen, `containers/user-search/customer/lead-detail/LeadDetails.tsx` (route `USER_SEARCH_LEAD_DETAIL`, `routes.ts:71`), is in the same unreachable state via its own unused `handleNavigateLead`; it shows pre-booking-fee lead fields (name, mobile, `addedTime`, `getPaymentStatusLabel`) and is otherwise out of this workflow's scope (workflow starts at booking-fee-paid).
- **Shows, and what decides it:** Four accordions, each independently expandable (`BookingDetailContent.tsx:259-266`). **"Payment & Booking"** (open by default): Name; "Booking Txn ID" (`bookingTxnId\|\|bookingPaymentTxnId`); "Booking Fee" (₹`bookingFee`); "Booking Payment Date-Time" — lazily fetched from `getTransactionDetailsById(bookingTxnId)`'s `createDate` (`api/transactionDetails.ts:18-27`, `GET {paymentBaseUrl}/api/OnlineTxnApi/GetTransactionDetailsById`) once this panel is open, else `eventMap.BOOKING_CAPTURE_PAYMENT` (`BookingDetailContent.tsx:148-166,212-217`); "Installation Date" from `eventMap.BOOKING_CREATE_PLAN` (`:253-255`); "Booking Status" chip via `getLeadStatusLabel(status)` (`customerhelper.ts:259-285`), coloured red if cancelled (`status===-10\|\|-9`), green if `paymentStatus>=6`, else orange (`:205-210`); "Booking Address" joined from `parseAddress` fields (`customerhelper.ts:217-239`, `:228-230`); "Booking Cancelled By" = "System (Auto-cancelled)" (`status===-9`) / "Customer" / "N/A" (`:288`); "Booking Cancellation Date-Time" from `eventMap.BOOKING_PARTNER_DECLINED` or `cancellationBookingDate` (`:289`). **"CSP & Slot"**: "CSP LCO ID"/"CSP Name" fetched only on open, via `fetchCspConnectionsByCustomer(accountId)` (`api/csp-connection-lifecycle-service.ts:27-31`, `GET /api/connections/customer/{accountId}`) for `connections[0].csp_id`, then `fetchCspPartnersList({cspId,...})` (`api/csp-gateway-service.ts:65-81`, `GET {gatewayBaseUrl}/api/internal/csp-account/partners/list`) for `content[0].name` (`:168-197`); "Slot Confirmation Status" via `getSlotConfirmationStatus` ("Confirmed"/"Pending"/"Not confirmed" from `slotDetails.isSlotAllocated`, `customerhelper.ts:317-322`); "Slot Confirmation Pending By" via `getSlotConfirmationPendingBy` ("None"/"Customer"/"CSP", `customerhelper.ts:331-336`); "Slot Day Given By CSP" / "New Slot Given By Customer" from `slotDetails.slotStartTime` vs `eventMap.BOOKING_NEW_SLOT` (`:232-239`). **"Security Deposit"**: "Security Deposit Amount" = ₹`sdAmount` only if `sdTxnId` present, else "N/A" (`:243`); "Security Deposit Timestamp" lazily fetched on open from `getTransactionDetailsById(sdTxnId)`'s `createDate`, else `sdTimestamp`, else `eventMap.BOOKING_SD` (`:128-146,244-251`); "Security Txn ID" = `sdTxnId`. **"Refund"**: "Booking Fee Refund Status" = "Refund not eligible" if `paymentStatus===-2 && bookingRefundAmount===0`, else `getRefundStatus(paymentStatus)` → "Completed Refund"(-2)/"Initiated Refund"(-1)/"N/A" (`customerhelper.ts:288-293`, `:219-222,242`); "Booking Fee Refund Time" = "NA" if not eligible, else `eventMap.BOOKING_AUTOMATIC_REFUND` if `paymentStatus<0`, else "N/A" (`:222-226`).
- **Actions: button → handler → call:** Accordion headers toggle the `expanded` set (`handleAccordionChange`, `:259-266`) — no dismiss concept (not a dialog). Opening "Payment & Booking", "Security Deposit" or "CSP & Slot" each triggers its own one-time lazy fetch, guarded by refs so it fires once per value (`cspIdFetchedRef`, `sdTxnFetchedRef`, `bookingTxnFetchedRef`, `:104-106,112-126`). Screen is otherwise read-only — no write actions.
- **Defaults and ranges:** "Payment & Booking" starts expanded; the other three start collapsed (`useState(new Set([SECTION_KEYS.PAYMENT]))`, `:99`).
- **Messages:** All missing values render as "N/A" / "–" / "—"; no explicit success/failure wording beyond the status-chip labels already listed above.
- **Failure and status screens; polling:** The three lazy fetches swallow errors and leave the field at its fallback ("N/A"): `.catch(()=>setX(null))` (`:140-142,160-162,188-193`). No visible error state, no retry affordance, no polling.
- **Ends as:** action: Wiom Hub: view the booking detail

### Interface: Wiom Hub — Change Slot dialog (callback requests)
- **Reached from:** **Removed in code — not reachable in this build.** `containers/callback-requests/ChangeSlotDialog.tsx` is opened only from `containers/callback-requests/CallbackRequestsTable.tsx:11,123` inside `containers/callback-requests/CallbackRequests.tsx`, but the whole "Partner Modules → Call back Requests" feature is commented out: the menu entry (`constants/Menus.tsx:866-978`, specifically `:887-898`), its route constant (`constants/routes.ts:19,74`), and its lazy import/route registration (`routes/ExternalModuleRoutes.tsx:58,301-304`) are all commented out. No live navigation reaches this dialog; re-enabling it needs a code change and release. Described below from the code only, for completeness.
- **Shows, and what decides it:** Header shows the callback request's name/mobile/`proposalSlotTime`, refreshed via `fetchCallDetailsById(requestData.id)` (`api/booking.ts:13-15`) with `requestData` itself as the fallback on fetch failure (`ChangeSlotDialog.tsx:80-93`). Left panel "Partner's slot" lists each date key from `fetchPartnerSlotDetails(partnerId)` (`api/task.ts:9`) as `{totalSlots, availableSlots, slotId}`, drawn as one person icon per slot — grey/filled = booked, green = open, pink dashed = selected (`:95-110,179-258`). Right panel is a free-text "Reason for Slot change" box.
- **Actions: button → handler → call:** Clicking an open (green) slot icon → `handleSlotSelect(dateKey, index)` → sets `selectedSlot`/`selectedSlotIndex` client-side only. "Change" button → `handleChange` → `updateCallDetails(requestData.id, {ConfirmSlotTime: selectedSlot, IsCallDone: true, Remarks: reason})` → `PUT` (`api/booking.ts:18-20`); disabled unless a slot is selected and a reason is typed. "Close" / backdrop → `onClose`, dismissible with no confirmation step (plain MUI `Dialog` default — closes on backdrop click and Escape alike). On open, the request's previously proposed date is auto-selected if it matches an available date key (`:65-78`).
- **Defaults and ranges:** None configured; slot choices come entirely from the live `fetchPartnerSlotDetails` response.
- **Messages:** `"slot updated"` success panel (`:306`) — states what the system did, and it did, since shown only after the `PUT` resolves successfully. toast `"Please select a slot"`. toast `"Please provide a reason for slot change"`. toast `"Call details not available"`. toast `error.response.data.message \|\| "Failed to change slot. Please try again."`.
- **Failure and status screens; polling:** No polling; toast only on failure, dialog stays open.
- **Ends as:** action: Wiom Hub: change a slot from a callback

### Interface: Wiom Hub — Installation Journey — added 2026-10-09
- **Reached from:** Wiom Hub menu; search by mobile (`wiom-hub/src/containers/installation-journey/InstallationJourney.tsx:189-212`).
- **Shows, and what decides it:** The newest connection and each install task on it with CSP, Technician and moves, from the CSP gateway's public lookup (`wiom-hub/src/api/csp-gateway-service.ts:645-650`; `csp-os-yaml/services/csp-gateway-service/.../customerlookup/controller/CustomerLookupController.java:14-34`).
- **Actions: button → handler → call:** Search only.
- **Defaults and ranges:** none
- **Messages:** none
- **Failure and status screens; polling:** none
- **Ends as:** action: Wiom Hub: view the installation journey

### Interface: Wiom Hub — Attention Centre (Event Dashboard, Manual Send) — added 2026-10-09
- **Reached from:** Wiom Hub CSP menu (`wiom-hub/src/containers/csp/attention-centre/AttentionCentre.tsx:20-93`).
- **Shows, and what decides it:** Attention-framework events per CSP; manual send batches.
- **Actions: button → handler → call:** Deactivate → `PATCH /admin/events/{id}/deactivate`, permission check `|| true` (`EventDashboard.tsx:46, 94-103`); manual send → `POST /admin/manual-send` (`ManualSend.tsx:343-380`).
- **Defaults and ranges:** none
- **Messages:** none
- **Failure and status screens; polling:** none
- **Ends as:** action: Wiom Hub: manage CSP feed items

### Interface: Wiom Hub — Supply Chain Tasks: Mark Unserviceable and Reject Task — added 2026-10-09
- **Reached from:** Supply Chain Tasks permissions.
- **Shows, and what decides it:** Task rows from the legacy task service.
- **Actions: button → handler → call:** Both buttons call routes that do not exist (`wiom-hub/src/api/supplyChain.ts:78-83, 150-160`, carried from the 2026-10-08 folder).
- **Defaults and ranges:** none
- **Messages:** none
- **Failure and status screens; polling:** An error toast.
- **Ends as:** action: Wiom Hub: mark unserviceable or reject a task

### Interface: Wiom Hub — Customer Details: Customer Info, "Installation Images" dialog — added 2026-10-10 (fix pass 1)
- **Reached from:** Customer Details for a customer account, Customer Info tab, "View all images" behind the install-photos permission (`containers/user-search/customer/customer-detail/CustomerInfo.tsx:1097-1113`). Supersedes the "Not this workflow" note below for this dialog.
- **Shows, and what decides it:** each image submitted on the install task, by step and field, from TAS (`CustomerInfo.tsx:493-515, 1804-1860`; `api/csp-tas-service.ts:309-336`).
- **Actions: button → handler → call:** "View all images" → `GET /api/internal/install/candidates/images?account_id=` on TAS, a route the snapshot's TAS does not have (`csp-os-yaml/services/csp-tas-service/.../install/api/CandidateImagesController.java:16-31`; `InternalInstallCandidateQueryController.java:48-106`).
- **Defaults and ranges:** none
- **Messages:** "No images found"; toast "Failed to fetch installation images".
- **Failure and status screens; polling:** toast on failure.
- **Ends as:** action: Wiom Hub: view install photos

### Interface: Wiom Hub — Customer Details: Customer Chat tab — added 2026-10-10 (fix pass 1)
- **Reached from:** Customer Details, Customer Chat tab (`containers/user-search/customer/customer-detail/CustomerDetails.tsx:90-105`).
- **Shows, and what decides it:** the message log for the account from the message orchestrator, labelled Customer or Wiom, with each message's buttons, paged (`CustomerChat.tsx:25-90`; `api/messageOrchestrator.ts:95-125`).
- **Actions: button → handler → call:** load more pages.
- **Defaults and ranges:** a fixed page size.
- **Messages:** none of its own.
- **Failure and status screens; polling:** none
- **Ends as:** action: Wiom Hub: read the customer's chat

### Interface: Wiom Hub — Refund Requests queue — added 2026-10-10 (fix pass 1)
- **Reached from:** the Refund Requests menu, with the refund-request view permission (`constants/Menus.tsx:447-455`).
- **Shows, and what decides it:** plan refund requests from the customer backend (`api/refund.ts:1-60, 126-140`).
- **Actions: button → handler → call:** described in `recharge-to-isp-renewal`.
- **Defaults and ranges:** —
- **Messages:** —
- **Failure and status screens; polling:** —
- **Ends as:** not design-level: it holds plan refunds only (`recharge-to-isp-renewal`); no deposit or installation-payment refund appears in it, as the Wiom CX team section of `01-actions.md` says

## Not this workflow

- `constants/Menus.tsx`, `constants/routes.ts`, `constants/appPermissions.ts`, `routes/ExternalModuleRoutes.tsx` — menu/route/permission constant files, not screens; used only to source the "Reached from" and permission facts in the rows above.
- `containers/user-search/customer/customerhelper.ts` — formatting and status-label helper functions, not a screen; used above as the data source behind Booking Detail Search's and Booking Detail's "Shows, and what decides it" columns.
- `containers/booking-fee-config/helper.ts` — type declarations only (`IBookingFeeCategory`, `IBookingFeeGroup`, …), not a screen.
- `containers/user-search/customer/customer-detail/CustomerInfo.tsx` — the Customer Details "Customer Info" tab for an already-provisioned account (CSP name, SSID password reveal, NAS swap, mobile/address edit, "Raise Migration Request"); all of it manages an existing active connection, outside this workflow's booking-fee-paid → install-complete/fail/cancelled span. One dialog on it ("Installation Images", `CustomerInfo.tsx:1804-1933`, fed by `fetchInstallationCandidateImagesByAccountId`) shows install-evidence photos (selfie/Aadhar/device) captured during this workflow's on-site install step, but the screen itself is reached as ongoing account management, not as a step of this workflow.
- `containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx` — "Active Net-box Return Requests" panel: router-pickup charge, late-fee waiver, UPI reminder, and refund status for a customer who has already churned or recharged elsewhere (`"Net-box recovery (Status closed — Customer has already recharged)"`, `:294`). This is the device-pickup/exit flow's customer security deposit refund, not this workflow's install-time customer security deposit.
- `containers/user-search/customer/customer-detail/PlanAndBilling.tsx` — plan/recharge billing and per-transaction refund screen; it explicitly excludes the booking transaction from its refund action (`"Hide refund for booking (1st transaction, last in the desc-sorted list) and bills with amount N/A"`, `:801`), confirming booking-fee refunds are handled elsewhere (the Booking Detail "Refund" accordion, and Booking Refund Config above), not on this screen.

## Not read

Staging reader's list (the author's follow-up is in the rows above and in `added-rows` notes):

None — every file named in the candidate list was opened in full, including the ones placed under "Not this workflow" above.

## Experiment arms and remote config

None found. Every screen above is gated only by static role-based permission checks (`requiredAnyPermissions` in `constants/Menus.tsx`, and `PermissionButton`/`WithPermission` wrappers on individual actions) — no experiment arm, feature flag, or remote-config read was found in any of the files examined for this interface.
