# Interfaces — booking-fee-to-address — Wiom Hub (`wiom-hub`)

Pointer rows. Rows marked "(staging)" were copied from `booking-to-install/_maintainer/interfaces/wiom-hub.md`
(2026-10-09); "(added)" rows were added by the author. Paths are relative to `wiom-hub/src/` unless a repo is
named. The staging file's Booking Detail and Change Slot dialog rows went to `address-to-install`.

## Rows

### Interface: Wiom Hub — Booking Detail Search (staging)
- **Reached from:** User Search → "Booking Detail Search", permission `BOOKING_DETAIL_BY_NUMBER` (`constants/Menus.tsx:766-772`); route `routes/ExternalModuleRoutes.tsx:266`.
- **Shows, and what decides it:** one card typed by `getSearchResultTypeFromBooking` (status 60 or −100 → Installed Customer; payment status 0 to 5 → Lead; else Booking) (`containers/user-search/customer/customerhelper.ts:57-86`); subtitle "Booking Fee Not Paid" / "Booking Fee Paid" / "Active Customer" (`containers/user-search/booking-search/BookingSearch.tsx:141-147`); payment status label, "Refund not eligible" when −2 with refund amount 0 (`BookingSearch.tsx:150-153`; `customerhelper.ts:242-256`). Data `GET {booking}/v1/Booking?mobile=` (`api/booking.ts:137-141`), which carries the Handshake code and Wi-Fi password, stored in session storage (`BookingSearch.tsx:102-105`).
- **Actions: button → handler → call:** Search, Clear; card → Customer Details; "Booking Detail" tab renders the booking detail inline (`BookingSearch.tsx:417-419`).
- **Defaults and ranges:** empty field.
- **Messages:** "No data found for this mobile number" and similar toasts.
- **Failure and status screens; polling:** toast only.
- **Ends as:** action: Wiom Hub: search a booking

### Interface: Wiom Hub — Booking detail tab: Refund section (added)
- **Reached from:** the "Booking Detail" tab of Booking Detail Search (`containers/user-search/booking-search/BookingSearch.tsx:417-419`); the rest of the tab is in `address-to-install`'s inventory.
- **Shows, and what decides it:** "Booking Fee Refund Status": "Refund not eligible" when payment status is −2 with a zero stored refund amount, else "Completed Refund" (−2), "Initiated Refund" (−1) or "N/A" (`containers/user-search/customer/booking-detail/BookingDetailContent.tsx:219-224, 242, 332-345`; `customerhelper.ts:288-293`). "Booking Fee Refund Time": a time only when payment status is negative and the event map holds the automatic-refund key, written only by the older 14-day entry's queue path (`booking-service-java/.../service/impl/QueueConsumerService.java:1196-1230`); new entries run through EventBridge, whose handler writes no event map (`booking-service-java/.../controller/EventExecutionController.java:103-148`; `dao/dynamodb/RefundBookingEntryDao.java:17-40`); the cancel clears the event map (`BookingService.java:1838`). The Payment section reads the booking transaction's create date from the legacy payment service (`BookingDetailContent.tsx:148-166`; `api/transactionDetails.ts:18-27`).
- **Actions: button → handler → call:** none (read only).
- **Defaults and ranges:** the Payment section starts open; Refund collapsed.
- **Messages:** labels above.
- **Failure and status screens; polling:** a failed transaction lookup leaves "N/A".
- **Ends as:** action: Wiom Hub: search a booking

### Interface: Wiom Hub — Booking Fee Config: Categories tab (staging)
- **Reached from:** Customer Modules → "Booking Fee Config", permissions `BOOKING_FEE_GROUPS_MANAGEMENT` or `BOOKING_FEE_MANAGEMENT` (`constants/Menus.tsx:1023-1032`).
- **Shows, and what decides it:** categories from `GET {polygon}/api/v1/booking-fee/categories` (`api/bookingFee.ts:25-27`).
- **Actions: button → handler → call:** create (`BOOKING_FEE_CREATE`) and edit value (`BOOKING_FEE_UPDATE`) (`containers/booking-fee-config/CreateBookingFeeDialog.tsx:55-69`; `EditBookingFeeDialog.tsx:77-92`).
- **Defaults and ranges:** any non-negative decimal.
- **Messages:** "Created Successfully" / "Updated Successfully" after the save returns.
- **Failure and status screens; polling:** toast; dialog stays open.
- **Ends as:** action: Wiom Hub: set booking fee categories

### Interface: Wiom Hub — Booking Fee Config: Groups tab (staging)
- **Reached from:** the same page, "Groups" tab (`containers/booking-fee-config/BookingFeeConfig.tsx:251-295`).
- **Shows, and what decides it:** groups (source, region, category, active) from `GET {polygon}/api/v1/booking-fee/groups` (`api/bookingFee.ts:56-58`).
- **Actions: button → handler → call:** create and edit category and active flag (`CreateBookingFeeGroupDialog.tsx:70-107`; `api/bookingFee.ts:81-103`).
- **Defaults and ranges:** active on by default; region digits only.
- **Messages:** as above.
- **Failure and status screens; polling:** toast.
- **Ends as:** action: Wiom Hub: map booking fee groups

### Interface: Wiom Hub — Booking Refund Config (staging)
- **Reached from:** Customer Modules → "Booking Refund Config", permissions `REFUND_CONFIG_*` (`constants/Menus.tsx:1033-1042`).
- **Shows, and what decides it:** (event name → days) rows from `GET {booking}/v1/Booking/RefundConfig` (`api/booking.ts:25-27`).
- **Actions: button → handler → call:** create or edit → `POST {booking}/v1/Booking/RefundConfig`, event name free text (`containers/booking-refund-config/CreateEditRefundConfigDialog.tsx:81-96, 175-182`). The timers it sets do nothing when they fire (`booking-service-java/.../service/impl/RefundService.java:306-310`).
- **Defaults and ranges:** days digits only.
- **Messages:** "Created Successfully" / "Updated Successfully".
- **Failure and status screens; polling:** toast.
- **Ends as:** action: Wiom Hub: set refund-timer days

### Interface: Wiom Hub — Refund Requests list and detail (added)
- **Reached from:** top-level "Refund Requests", permission `REFUND_REQUEST_VIEW` (`constants/Menus.tsx:447-455`; `routes/ExternalModuleRoutes.tsx:390-395`).
- **Shows, and what decides it:** plan refund requests from the customer backend (`api/refund.ts:4-5, 126-140`; `containers/cx-module/refund-requests/RefundRequestsTable.tsx:28-112`); no booking-fee refund is ever a row (booking cancels send refunds straight to the payment queue, `booking-service-java/.../service/impl/BookingService.java:1684-1771`).
- **Actions: button → handler → call:** approve or reject a plan refund (`RefundRequestDetail.tsx:107, 140`; `customer-java/src/main/java/com/wiom/service/impl/PlanRefundService.java:339-421`).
- **Defaults and ranges:** filters by mobile and status.
- **Messages:** status labels.
- **Failure and status screens; polling:** refund status re-read on list (`PlanRefundService.java:439-448`).
- **Ends as:** action: Wiom Hub: review refund requests

### Interface: Wiom Hub — Customer Refund (raise by device) and Plan and Billing "Initiate Refund" (added)
- **Reached from:** Customer Search "Customer Refund" (`containers/user-search/customer/Customer.tsx:242-254`, `CUSTOMER_REFUND_CREATE`); Plan and Billing per-bill button, hidden for the oldest bill in the browser (`containers/user-search/customer/customer-detail/PlanAndBilling.tsx:800-829`, `CUSTOMER_MODULE_REFUND_BY_TRANSACTION`).
- **Shows, and what decides it:** a date-range preview and amount (`RaiseRefundModal.tsx:105-138`; `RefundByTransactionModal.tsx:137-143`).
- **Actions: button → handler → call:** `requestRefund` (the device's active plan's transaction) or `refundByTransaction` (`customer-java/.../service/impl/PlanRefundService.java:79-188, 230-318, 541-622`). A first plan made by the booking service carries the booking transaction (`booking-service-java/.../service/impl/CreatePlanService.java:328-340`).
- **Defaults and ranges:** six-month age limit; one pending or approved request per transaction.
- **Messages:** none of this workflow's.
- **Failure and status screens; polling:** toasts.
- **Ends as:** not design-level: plan refunds belong to `recharge-to-isp-renewal` (owner ruling 2026-10-09); their overlap with the booking payment is written in this folder's "Wiom Hub: review refund requests" row and ISS-BOOKING-22

## Not this workflow

- Booking Detail and the Change Slot dialog: `address-to-install`.
- Customer Info, Net Box Return Requests: after install or exit.

## Not read

None.

## Experiment arms and remote config

None found.
