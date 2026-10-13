# Interface reading: wiom-hub-1 (recharge-to-isp-renewal)

Source: `wiom-hub` candidates list at
`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/interfaces/parts/recharge-to-isp-renewal-wiom-hub-1.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-hub/src/`.

## Rows

### Interface: Wiom Hub — Plan & Billing tab (customer detail)
- **Reached from:** User Search → Customer → open a customer → tab bar → "Plan & Billing"
  (`containers/user-search/customer/customer-detail/CustomerDetails.tsx:84,100-102`, tab value
  `planbilling`). Gated only by reaching Customer Details; no extra `requiredAnyPermissions` on the
  tab itself (permission is on inner buttons, see below).
- **Shows, and what decides it:**
  - Plan Status dot + text + tooltip — `planData.wgStatus` from `fetchActivePlanInfo(nasId)`
    (`PlanAndBilling.tsx:178-197,467-484,502-530`). Tooltip text is a hard-coded explanation keyed
    off the status string (`PAID`/`DUE ON`/`OVERDUE`/`OVERDUE WITH INTEREST`/`DISCONNECTED`/`REMOVED`),
    `PlanAndBilling.tsx:467-484`.
  - Plan Type, Plan Expiry Date, Last Bill Paid On, Pending Amount (`price - totalPaid`), PayG
    (`combinedSettingId === 22` → "Yes"), Plan Duration (`timeLimit/86400` days), PayG Migrated
    (`customerType` mapped via `getPaygMigratedValue`, `PlanAndBilling.tsx:71-76,502-573`) — all from
    the same `ActivePlanData`.
  - Bills accordion (lazy-loaded on expand): Paid On, Price+GST, From/Till, Status ("Success"/"N/A"
    from `bill.status` boolean), Refund chip/button — from `fetchBills(nasId)` joined against
    `listRefundRequests({nasId})` to flag bills with a refund already raised
    (`PlanAndBilling.tsx:200-244,772-829`).
  - Transactions accordion (lazy-loaded): Transaction ID/Time/Amount, Refund Status (`getRefundStatusText`,
    0=Init Refund/1=Success Refund), Payment Mode, Transaction Status (`getPaymentStatusText`,
    0=Failed/1=Success/2=Txn Received), Details icon — from `fetchTransactions(accountId)`
    (`PlanAndBilling.tsx:44-90,247-275,917-978`).
  - ISP Recharge History accordion (lazy-loaded): Customer Recharge Time, Execution Candidate Id,
    ISP Recharge Date, ISP Expiry Date, Status, Visible From — from
    `fetchIspRechargeHistory(cspId, accountId, 0, 50)`; `cspId` is first resolved from `partnerId`
    via `fetchCspPartnersList`. "Visible From" = `obligation_window_start - 3 days`, computed client
    side (`PlanAndBilling.tsx:277-317`).
- **Actions:**
  - "Change Plan" button (permission `PERMISSIONS.CUSTOMER_MODULE_UPDATE_PLAN`) → opens Change Plan
    dialog → `fetchBasePlans(nasId)` populates an Autocomplete → Confirm calls
    `updateCombinedSettingNasMapping(nasId, selectedPlan.combinedSettingId)`, on success toasts and
    refetches plan data (`PlanAndBilling.tsx:339-376,1212-1328`).
  - Refund icon on a bill row (permission `PERMISSIONS.CUSTOMER_MODULE_REFUND_BY_TRANSACTION`; hidden
    for the oldest/booking row and rows with no price) → opens `RefundByTransactionModal`
    (`PlanAndBilling.tsx:800-828`); on success re-fetches bills and transactions.
  - "View transaction details" icon → `getTransactionDetailsById(transactionId)` → dialog shows
    Payment Gateway Transaction ID, Purpose of transaction, Payment mode, Refund status
    (`PlanAndBilling.tsx:146-164,1010-1072`). Dialog closes via "Close" button or backdrop
    (`onClose` wired, no explicit `onDismissRequest` guard).
- **Defaults and ranges:** none configured client-side; dates render in IST
  (`formatDateTimeIST`/`formatDateTime`/`formatDateOnly`, `PlanAndBilling.tsx:388-424`).
- **Messages:** "NAS ID is required to fetch plan data" / "...bills data" (`PlanAndBilling.tsx:608-613,726-731`);
  "Account ID is required to fetch transactions data" (`:868-873`); "CSP ID is required to fetch ISP
  recharge history" (`:1127-1132`); "No bills found" / "No transactions found" / "No ISP recharge
  history found"; toast errors e.g. "Failed to fetch plan data", "Error fetching ISP recharge
  history", "No CSP account found for this CSP" (`:189,286,311-312`). None of these assert a system
  action was taken (they are read states), except the Change Plan success toast: `Plan "{name}"
  changed successfully` (`:363`).
- **Failure and status screens; polling:** On any fetch failure, each panel shows "No … found" / a
  toast and an empty list — no retry button, no auto-retry, no polling. Refund-list failure inside
  the Bills fetch is swallowed (`.catch(() => null)`) so bills still render without refund flags
  (`PlanAndBilling.tsx:209-215`).
- **Ends as:** action: Wiom Hub: view plan and billing

### Interface: Wiom Hub — Coupons & Extensions tab (customer detail)
- **Reached from:** Customer Details → tab "Coupons & Extensions" (`CustomerDetails.tsx:87,109-111`,
  tab value `couponsextensions`). "Give Coupon" button hidden entirely for archived customers
  (`CouponsAndExtensions.tsx:236-259`).
- **Shows, and what decides it:** Accordion 1 "Give Coupons" — Autocomplete of coupons from
  `fetchCouponsByType("naslookup")`, each option labelled `code — ₹discount - name`
  (`CouponsAndExtensions.tsx:50-71,207-235`). Accordion 2 "Assigned Coupons" — table of Issued
  Time/Expiry Time/Coupon Code/Discount from `fetchValidCoupons(accountId)` (`:74-92,298-339`).
- **Actions:** "Give Coupon" (permission `PERMISSIONS.CUSTOMER_MODULE_ASSIGN_COUPON`) →
  `assignCoupon(couponId, accountId, userEmail)` (email read from `localStorage.userInfo`); on
  success toasts `Coupon {code} - ₹{discount} assigned successfully` and refreshes Accordion 2 if
  already loaded (`CouponsAndExtensions.tsx:121-150`).
- **Defaults and ranges:** first fetched coupon is pre-selected (`:56-59`).
- **Messages:** "Failed to fetch coupons" / "Error fetching coupons"; "No assigned coupons found" vs
  "Account ID not available" depending on whether `accountId` is present (`:333-337`); assign success/
  failure toasts above.
- **Failure and status screens; polling:** no retry affordance; failures just leave the relevant
  accordion empty with a toast. No polling.
- **Ends as:** action: Wiom Hub: give the customer a coupon

### Interface: Wiom Hub — Pending ISP Tickets tab (CSP detail)
- **Reached from:** User Search → CSP → open a CSP → tab bar → "Pending ISP Tickets"
  (`containers/user-search-csp/partner/partner-detail/UserSearchPartnerDetail.tsx:101,141-143`, tab
  value `pendingtickets`). Requires a `cspId` query param; if absent the fetch is skipped entirely
  (`CspPendingTickets.tsx:138-139`).
- **Shows, and what decides it:** Grid of pending recharge-incentive claims from
  `fetchCspPendingTickets(cspId, {page, size, customerPhone?, deviceId?})`
  (`CspPendingTickets.tsx:138-194`): Customer Name & ID, Customer Mobile & Netbox ID, Ticket Type
  (`humanizeSubStatus(sub_status)` → "Recharge (…)"), Ticket Created Date (`latest_attention_at`),
  Pending Since / Ageing (days since `latest_attention_at`, client-computed), Blocked Payout Amount
  (`fixed_incentive` paise → ₹), Status chip — "Marked — Payout in Process" (blue) if
  `incentive_claimed` else "Pending — CSP Action" (orange) (`:101-105,155-172,343-363`).
- **Actions:** Row click on Customer cell opens a read-only "Ticket Detail" dialog showing Customer
  Name/ID, Ticket Type, Ticket Created Date, Pending Since, Blocked Payout Amount, Status, Deadline,
  Plan Activation Date, Plan Expiry Date, NetBox ID, Customer Phone, Connection ID
  (`:275-290,469-515`); closes via X icon only (`onClose` on the Dialog). Filter fields Customer
  Phone / Netbox ID with Search/Reset (`FilterActionButtons`), updates URL search params
  (`:201-229,424-445`). **An "Action" column (Mark Complete) and its confirm dialog are fully
  written but commented out** pending a real backend endpoint — the code comment says it will POST
  to `csp-tas-service …/pending-tickets/{executionCandidateId}/mark-complete`
  (`CspPendingTickets.tsx:23-25,243-266,316-405,517-539`). Today the screen is view-only.
- **Defaults and ranges:** page size 10 default, server-side pagination (`:115-117`).
- **Messages:** "No pending tickets found for this CSP" (info toast, page 0 only); error toast falls
  back through `error.response.data.message` → `.title` → "Failed to fetch pending tickets"
  (`:151-154,184-189`).
- **Failure and status screens; polling:** no polling; failures clear the grid (`rows=[]`,
  `totalCount=0`) and toast — no retry button beyond re-applying filters.
- **Ends as:** action: Wiom Hub: view a CSP's pending ISP renewals

### Interface: Wiom Hub — Offer Engine → "Welcome Offers" (list of recharge and booking offers) and Create/View Offer dialogs
- **Reached from:** Side menu "Offer Engine" → "Customer Offers"
  (`constants/Menus.tsx:121-141`, path `RoutesConstant.OFFER_ENGINE_WELCOME_OFFERS` =
  `/offer-engine/welcome-offers`), gated on `PERMISSIONS.CUSTOMER_OFFER_LIST/CREATE/PUBLISH`. Route
  registered live in `ExternalModuleRoutes.tsx:426-428`.
- **Shows, and what decides it:** `WelcomeOffers.tsx` lists offers from `listOffers({status, name,
  page, size})` (`:33-59`). Offer Type is one of exactly two values, `BOOKING` ("Booking (First
  Recharge)") or `RENEWAL` ("Renewal") — `offer-engine/helper.ts:8,22-28`. Status badge: DRAFT/
  PUBLISH_BLOCKED/LIVE/ENDED (`:12-20`). Reward Credit Type: BOOKING_REDEEM / AUTO_REDEEM (days
  applied automatically at purchase) / MANUAL_REDEEM (banked to wallet, customer redeems before
  expiry) (`:30-37`).
- **Actions — Create Offer wizard (`CreateOfferDialog.tsx`, 4 steps):**
  - Step "Audience": Offer Name, Offer Type select (switching to `RENEWAL` also forces
    `redemption` default to `auto`; switching to `BOOKING` forces `booking`,
    `CreateOfferDialog.tsx:167-170`), Subtitle, Internal Reference, Description, Polygon
    autocomplete (loaded lazily on open via `getPolygons()`); **only for `RENEWAL`**, a required
    "Cohort Window Start/End (days)" pair — "Renewal offers target leads whose plan expires within
    this window, in days from now" (`:217-234`).
  - Step "Window & Redemption": Start/End datetime pickers (end must be after start, inline error);
    Redemption radio Auto-redeem vs Customer-redeems, disabled/forced to `booking` when offer type is
    `BOOKING` with an info alert "Booking offers automatically use BOOKING_REDEEM — redemption type
    cannot be changed"; Reward Expiry select (1–90 days, default "No expiry" — but a manual-redeem
    reward with "No expiry" is blocked with an error alert "A banked reward must carry an expiry…",
    `CreateOfferDialog.tsx:243-318`).
  - Step "Rewards": Trigger Plan (optional, catch-all if blank) and Free Plan (Bonus) autocompletes
    loaded via `getPlansBySettingId(22)`; Bonus Days stepper (1–365, pre-filled from the free plan's
    duration); "Add Reward" button requires a free plan and bonus_days>0
    (`:325-540`).
  - Step "Budget & Publish": Budget Limit (₹, digits only) with note "Sent to finance when the offer
    is published"; a live checklist of 5 publish guards (audience polygon set / window valid /
    redemption valid / at least one reward / budget set) each shown with a check or cancel icon
    (`:572-614`).
  - Final actions: "Save Draft" → `createOffer` → conditionally `setEligibility` →
    `addPlanReward` per reward (each reward failure only warns, doesn't block); "Publish Offer"
    (disabled unless all 5 guards pass) additionally calls `publishOffer(offerId)`
    (`:638-701`). Cancel resets the whole draft (`:631-636`).
- **Actions — Offer Detail dialog (`OfferDetailDialog.tsx`):** opened from the list to view/edit an
  existing offer (`getOffer(offerId)`); supports further `setEligibility`, `addPlanReward`,
  `deletePlanReward`, `publishOffer` calls (same completeness guard as above, `helper.ts:50-74`);
  file only partially read (first 60 lines) — its button wiring beyond the imports was not traced.
- **Messages:** "Offer created as draft"; "Offer published and live!"; "Failed to publish — offer
  saved as draft" (publish fails but offer remains); "Failed to set polygon eligibility"; "Failed to
  add reward for plan {id}" — all `CreateOfferDialog.tsx:658-697`. These state outcomes the system
  actually performed (created/published) vs. partial failures.
- **Defaults and ranges:** Bonus Days 1–365; Reward Expiry options none/3/7/15/30/90 days
  (`CreateOfferDialog.tsx:98-105`); Budget has no listed max.
- **Failure and status screens; polling:** no polling. Publish failure leaves the offer in DRAFT with
  a warning toast, not blocked from retry.
- **Ends as:** action: Wiom Hub: create and publish a recharge offer

### Interface: Wiom Hub — ISP Verification → Dominance Opt-In
- **Reached from:** Side menu "ISP Verification" → "Dominance Opt-In" (`Menus.tsx:408-444`, path
  `RoutesConstant.ISP_VERIFICATION_DOMINANCE_OPT_IN`), gated on
  `PERMISSION_GROUPS.VERIFICATION_DOMINANCE_OPT_IN_MANAGEMENT`. Route live in
  `ExternalModuleRoutes.tsx:473-476`.
- **Shows, and what decides it:** CSP ID text field + "Find CSP" → `getCspDominance(cspId)`
  (`csp-rv-service` API). Status chip computed client-side: `ENROLLED` if `record.enrolled`,
  `DECLINED earlier` if `consent_choice === 'NOT_NOW'`, else `NOT_ENROLLED`
  (`DominanceOptIn.tsx:38-48`). If enrolled: Payout Amount (paise→₹), "Recharge Length" (=
  `validity_window_days`), Plan Code, Enrolment Source (CSP App/Migration/Wiom Hub Panel label map),
  Consent Recorded timestamp, Created/Updated By (`:237-293`). If not enrolled: plans loaded lazily
  from `listDominancePlans()` only once eligibility is confirmed not-yet-enrolled (`:98-102`); a Plan
  select shows code/payout/validity per option.
- **Actions:** "Enrol on this plan" → opens `DominanceEnrolConfirmDialog` (confirm shows Payout
  Amount, "Recharge Length", Plan Code, warning "cannot be undone"; Cancel/Confirm & Enrol buttons,
  disabled while submitting, `onClose` blocked while submitting) → `enrolDominanceCsp({csp_id,
  plan_code})`. On success, parent screen is updated in place to the Enrolled view
  (`handleEnrolSuccess`). On a 409-style conflict (`error_code === 'RV_DOMINANCE_ALREADY_ENROLLED'`),
  the dialog closes and the screen is updated to reflect the already-enrolled state instead
  (`handleAlreadyEnrolled`, `DominanceOptIn.tsx:121-154`; `DominanceEnrolConfirmDialog.tsx:50-68`).
  "Reset" clears the search.
- **Defaults and ranges:** default plan code pre-selected from `listDominancePlans().default_plan_code`
  once loaded (`DominanceOptIn.tsx:80-84`).
- **Messages:** "{cspId} enrolled on {plan_code}" (states what the system did);
  "{cspId} is already enrolled" error toast; "This CSP declined Dominance on {date}. Enrolling now
  upgrades them straight to Opted In." info alert; "This CSP is already enrolled… plan is fixed at
  enrolment and cannot be changed here." info alert; "The plan is fixed on the record at enrolment
  and cannot be changed later." caption (`DominanceOptIn.tsx:107,289-301,375-377`).
- **Failure and status screens; polling:** Plans-load failure shows an inline error Alert with a
  "Retry" button that re-calls `fetchPlans()` (`:303-314`). No polling anywhere on this screen.
- **Ends as:** action: Wiom Hub: enrol a CSP in dominance

### Interface: Wiom Hub — CSP Customer Migration (list + request dialog)
- **Reached from:** Side menu "CSP Customer Migration" → "Customer Migration"
  (`Menus.tsx:844-865`, path `RoutesConstant.CSP_CUSTOMER_MIGRATION`), gated on
  `CUSTOMER_MIGRATION_LIST/STATUS/REQUEST_CREATE`. Route live, `ExternalModuleRoutes.tsx:386-388`.
  (Only the request-creation dialog, `CustomerMigrationForm.tsx`, and the shared `helper.ts` were
  read; the list/status-polling container itself was not a seed-matched candidate and so is **not
  read here** — see "Not read".)
- **Shows, and what decides it:** `CustomerMigrationForm` dialog fields: Customer Mobile, Device ID,
  Old LCO ID, New LCO ID, **ISP Renewal Start Date** (date picker) — this is the direct point where
  an operator records the new ISP's renewal-cycle start for a migrated connection
  (`CustomerMigrationForm.tsx:25-41`). `helper.ts` separately defines migration job statuses
  PENDING/IN_PROGRESS/PROCESSING/COMPLETED/SUCCESS/PARTIAL/FAILED with colors
  (`helper.ts:18-52`), and a failure model distinguishing a job-level failure (no per-customer
  `record`) from a per-customer `record.status === 'FAILED'` (`:78-90`) — these belong to the list/
  status screen not read here.
- **Actions:** "Initiate Migration" validates mobile is 10 digits, all four other fields non-empty,
  and the ISP renewal date matches `YYYY-MM-DD`, else a toast names the first failing field
  (`CustomerMigrationForm.tsx:60-65`, `helper.ts:161-170`); on pass, calls the parent's `onSubmit`
  with a one-row payload. "Cancel"/X reset the form and close.
- **Messages:** inline validation toasts: "Customer mobile must be a 10-digit number", "Device ID is
  required", "Old LCO ID is required", "New LCO ID is required", "ISP renewal start date is required
  (YYYY-MM-DD)" (`helper.ts:161-169`).
- **Defaults and ranges:** none pre-filled (`emptyFormRow`, `helper.ts:152-158`).
- **Failure and status screens; polling:** not observable from the dialog file alone; the list
  screen (not read) is implied to poll a status endpoint per `getJobId`/`MigrationStatusResponse`
  usage in `helper.ts:1,9-16,78-90`.
- **Ends as:** action: Wiom Hub: migrate customers into the CSP platform

### Interface: Wiom Hub — Refund Requests detail (approve/reject)
- **Reached from:** Side menu "Refund Requests" (`Menus.tsx:447-455`, path
  `RoutesConstant.CX_REFUND_REQUESTS`) → row → detail route `CX_REFUND_REQUESTS/:refundId`
  (`ExternalModuleRoutes.tsx:393-396`), gated on `PERMISSIONS.REFUND_REQUEST_VIEW`. This screen
  processes refunds raised against a customer's recharge/bill (see "Initiate Refund" action on the
  Plan & Billing tab above, and `RefundByTransactionModal` invoked from there) — only the detail
  screen's first ~90 lines were read.
- **Shows, and what decides it:** `getRefundRequest(refundId)` populates `detail`
  (`RefundRequestDetail.tsx:59-76`); status/refund-status label and color come from `./helper`
  (`getStatusColor/Label`, `getRefundStatusColor/Label`) — not opened in this pass.
- **Actions:** "Approve" opens a dialog collecting Remarks + a From/To date range (validated
  non-empty, `validateApproveDates`, `:82-90+`, truncated) → `approveRefund`. "Reject" opens a
  dialog collecting Remarks → `rejectRefund`. Both read-only beyond this point in the portion read.
- **Messages:** "Failed to load refund request details" (toast fallback chain `.msg → .message →
  .message → fallback`, `:69-72`); "Please select refund from date" validation error (`:85-86`).
- **Failure and status screens; polling:** not determined — dialog bodies past line 90 not read.
- **Ends as:** action: Wiom Hub: approve a refund request

## Not this workflow
- `appPermissions.ts`, `FilterKeys.ts`, `routes.ts`, `Menus.tsx`, `ExternalModuleRoutes.tsx` — these
  are shared constant/registration files referenced above for exact navigation facts; they are not
  themselves screens.
- `env.ts` — pure base-URL/feature-flag config, no screen.
- `BankAndStatement.tsx`, `BatchActionDialog.tsx`, `FinanceQueue.tsx`, `ProgramRefs.tsx` — CSP Payout
  Book / wallet-statement tooling; seeds matched only on "wallet"/"payout"/"portal", unrelated to
  customer recharge or ISP renewal.
- `ResolveFpvDialog.tsx`, `enforcement/helper.ts` — FPV (fraud/enforcement) posture and contest
  states; seeds matched only on "wallet"/"portal".

## Not this workflow but adjacent (ISP Verification review/enrolment infra)
- `isp-verification/helper.ts` — shared formatters/labels (TRACK_META, FAULT_REASON_OPTIONS, Dominance
  source/consent labels) used by Dominance Opt-In above and by a Review Queue / Enabled CSPs screen
  that was **not a seed-matched candidate** and so was not opened in this pass.

## Unreachable in the current build (code exists, no live route or menu entry)
- **ISP Renewal Tracking** (`containers/isp-renewal-tracking/ISPRenewalTracking.tsx` +
  `ISPRenewalTrackingDialog.tsx` + `ISPRenewalTrackingFilters.tsx` + `ISPRenewalTrackingTable.tsx`):
  fully built — lists ISP-renewal-automation audit logs (`fetchIspRenewalAuditLogs`) filterable by
  Partner ID/Ticket ID/Status (Success/Partner Action Required/System Action Required/Processing)/
  Identifier/Portal URL, with a detail dialog showing execution status/sub-status, extracted fields
  (including `customer_plan_expiry`), and a navigable screenshot gallery. But its menu entry
  (`Menus.tsx:944-951`) and both its route registrations (`ExternalModuleRoutes.tsx:358-364`) sit
  inside a block commented out wholesale (`Menus.tsx:866-978`); grepping the whole `src/` tree for
  `<ISPRenewalTracking` outside its own folder finds only those two commented lines. `routes.ts` also
  has no live `ISP_RENEWAL_TRACKING` entry (only a commented one, `routes.ts:81-82`). **This screen
  cannot be reached by any user today.**
- **ISP Recharge Proof** (`containers/isp-recharge-proof/ISPRechargeProof.tsx` + `ISPRechargeProofFilters.tsx`
  + `ISPRechargeProofTable.tsx` + `RechargeProofViewDialog.tsx` + `helper.ts`): fully built — lists
  recharge-proof verification records (`fetchRechargeProofs`) filterable by Partner/NAS/Request/
  Device ID and Status (Pending/Success/Failed), with a detail dialog comparing OCR-extracted vs.
  WIOM-system Username/MAC/Static IP/Activation/Expiry Date plus a per-attempt audit trail and
  screenshot viewer. Same situation: menu entry (`Menus.tsx:934-942`) and both route registrations
  (`ExternalModuleRoutes.tsx:354-356,370-372`) are inside the same commented-out block;
  `routes.ts` has no live `ISP_RECHARGE_PROOF` entry. **Not reachable by any user today.**

## Not read
- `OfferDetailDialog.tsx` — only its first 60 lines (imports/state) were read; the full button/
  dialog-action wiring (edit eligibility, delete reward, publish) was not traced. Noted above as a
  partial read.
- `RefundRequestDetail.tsx` — only its first ~90 lines were read (approve/reject dialog bodies and
  final submit handlers past that point not seen).
- `CustomerMigrationForm.tsx`'s companion list/status-polling screen (the actual `CSP Customer
  Migration` list container referenced by `routes.ts`'s `CSP_CUSTOMER_MIGRATION`) was not in the
  candidates list for this interface (`wiom-hub-1`) and so was not opened — only the request-creation
  dialog and the shared `helper.ts` it imports from were read.

## Experiment arms / remote config
None found. No `useExperiment`, feature-flag-service call, or remote-config read was present in any
file read above. The only flag-shaped constant is the static `FEATURE_FLAGS.USE_NEW_PARTNER_SEARCH_API`
in `src/config/env.ts:203` (default `true`), which switches a partner-search API and is unrelated to
this workflow's screens.
