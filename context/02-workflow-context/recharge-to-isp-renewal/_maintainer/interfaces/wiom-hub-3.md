# Interface reading: wiom-hub-3 (recharge-to-isp-renewal)

Source: candidates list at
`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/interfaces/parts/recharge-to-isp-renewal-wiom-hub-3.md`
— four files `wiom-hub-1` read only in part or not at all. Code read from
`/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-hub/src/`. Navigation/permission-gating
facts for these screens were already established in `wiom-hub-1.md` and are not re-derived here.

## Rows

### Interface: Wiom Hub — Offer Engine → Offer Detail dialog (full)
- **Reached from:** row click in the Welcome Offers list (see `wiom-hub-1.md`); unchanged.
- **Shows, and what decides it:** `getOffer(offerId)` populates the dialog
  (`OfferDetailDialog.tsx:76-95`). Offer Information: Name, Sub Title, Description, Offer Type label,
  Credit Type chip, Offer Window (`fmtDateTime(start_at)`–`fmtDateTime(end_at)`), Created By
  (`:264-277`). Eligibility: Polygon ID chip, and for `RENEWAL` offers a Cohort Window
  start–end days, from `offer.eligibility` (`:282-300`). Plan Rewards: count + one row per
  `reward_rules` entry, Trigger (plan name+days, or "Catch-all" if `trigger_plan_id` is null) →
  Free Reward (plan name+days), optional "Expires in Nd" chip (`:378-416`). Publish Readiness
  (only while `isDraft`): a progress bar and the same 5-check list as the create wizard, from
  `getOfferCompleteness(offer)` (`:242-243,551-583`).
- **Actions:**
  - "Set Polygon" (permission `CUSTOMER_OFFER_SET_ELIGIBILITY`, shown only while draft) →
    `handleSavePolygon` → `setEligibility(offerId, {polygon_id, ...cohort days if RENEWAL})`; blocked
    client-side unless Polygon ID is a number, and (for RENEWAL) both cohort-day fields are numbers
    (`:142-176,301-371`).
  - "Add Reward" (permission `CUSTOMER_OFFER_ADD_PLAN_REWARD`) → `handleAddReward` →
    `addPlanReward(offerId, {trigger_plan_id|null, free_plan_id, reward_expiry_days?})`; Free Plan is
    required, Expiry Days required only if `reward_credit_type === 'MANUAL_REDEEM'`; selecting a free
    plan pre-fills Expiry Days with that plan's day count (`:178-206,452-531`).
  - Delete-reward icon (permission `CUSTOMER_OFFER_DELETE_PLAN_REWARD`, draft only) →
    `handleDeleteReward` → `deletePlanReward(offerId, rewardId)` (`:208-221,416-432`).
  - "Publish Offer" (permission `CUSTOMER_OFFER_PUBLISH`, dialog footer, disabled unless
    `completeness.ready`) → `handlePublish` → `publishOffer(offerId)`; on success calls parent
    `onSuccess()` (list refresh); on failure reloads the offer anyway so guard state stays current
    (`:223-238,595-606`).
  - "Close" button / header X icon → `onClose`, no dismiss guard (`:246-255,593-594`).
- **Defaults and ranges:** Expiry Days input 1–90 (`:528`); pre-filled from the chosen free plan's
  duration on selection (`:489-492`).
- **Messages:** `Eligibility polygon updated` (`:168`, states action done); `A valid Polygon ID is
  required` (`:144`); `Cohort window start/end days are required for RENEWAL offers` (`:154`);
  `Plan reward added` (`:195`, states action done); `Free plan is required` (`:180`); `Reward expiry
  days is required for MANUAL_REDEEM offers` (`:185`); `Reward rule removed` (`:213`, states action
  done); `Offer published successfully!` (`:228`, states action done); `Publish failed — check guard
  errors` (`:232`); `Failed to load offer` (`:90`); `Failed to set eligibility` (`:171`); `Failed to
  add plan reward` (`:201`); `Failed to remove reward` (`:216`); `No eligibility polygon set yet.`
  (`:298`); `No plan rewards configured yet.` (`:438`); `No offer data available.` (`:589`).
- **Failure and status screens; polling:** no polling anywhere. Publish failure leaves the offer in
  its current (non-live) status with a toast and reloads detail; every form action can be retried
  immediately, nothing is disabled permanently.
- **Ends as:**

### Interface: Wiom Hub — Refund Request Detail (approve/reject), full
- **Reached from:** unchanged from `wiom-hub-1.md`.
- **Shows, and what decides it:** `getRefundRequest(refundId)` (`RefundRequestDetail.tsx:59-76`).
  Request Information card: Request ID, Customer Mobile, NAS ID, Transaction ID, Status chip
  (`getStatusLabel/getStatusColor`), Refund Status chip (`getRefundStatusLabel/getRefundStatusColor`),
  Remarks (`:191-219`). Plan Details card: Plan ID/Name, Total Days, Start/Expiry Time
  (`formatDateDisplay`), Days Consumed, Days Remaining (`:221-229`). Refund Details card: Recharge
  Amount, Per Day Amount, Requested Amount, Refund Amount, Refund Percentage, UTR — click-to-copy
  (`:231-257`). Audit Information card: Requested By/On, Approved-or-Rejected By/On (`:259-264`).
- **Actions:** Buttons gated by `isPending = detail.status === 'PENDING'` (`:183,294-326`). "Reject"
  (permission `REFUND_REQUEST_REJECT`) opens the reject dialog. "Approve" (permission
  `REFUND_REQUEST_APPROVE`) pre-fills From/To dates from `detail.refundFromDate/refundToDate`
  (`toDateInputValue`) and opens the approve dialog. UTR value `onClick` → `handleCopyUtr` →
  `navigator.clipboard.writeText` + toast (`:185-189,237-256`). Approve dialog: From Date* / To
  Date* (both required; To must not precede From, `isRefundDateRangeValid`), Remarks (optional) →
  "Approve" → `handleApproveSubmit` → `approveRefund(refundId, {approvedBy, remarks, refundFromDate,
  refundToDate})`; `onClose` is blocked while `approving` (`:82-130,346-419`). "Cancel" just closes.
  Reject dialog: Remarks* (required) → "Reject" → `handleRejectSubmit` → `rejectRefund(refundId,
  {approvedBy, remarks})`; `onClose` blocked while `rejecting` (`:132-160,421-477`). Back-arrow icon
  → `navigate(-1)` (`:173-175,271-273`).
- **Defaults and ranges:** Approve dialog's From/To dates default to the refund's existing
  `refundFromDate`/`refundToDate` if already set, else blank (`:310-311`).
- **Messages:** `Refund request not found.` (`:176-178`, terminal empty state); load-failure fallback
  chain ending `Failed to load refund request details` (`:67,70-72`); `Refund approved successfully`
  or server `msg` (`:114`, states action done); `Failed to approve refund` (`:121,125`); `Please
  select refund from date` (`:85`); `Please select refund to date` (`:91`); `Refund From Date cannot
  be later than Refund To Date` (`:94,364-367,383-387`); `Refund request rejected` or server `msg`
  (`:145`, states action done); `Failed to reject refund` (`:151,155`); `Please enter remarks for
  rejection` (`:135`); `UTR copied to clipboard` (`:188`, states action done).
- **Failure and status screens; polling:** no polling. Approve/reject dialogs only close on a
  `response.status === 0` success; any failure leaves the dialog open with a toast so the user can
  retry without re-entering data. `Refund request not found.` offers only the back arrow, no retry.
- **Ends as:**

### Interface: Wiom Hub — CSP Customer Migration (job list) + Migration Status dialog
- **Reached from:** Side menu "CSP Customer Migration" → "Customer Migration" (same route as
  `wiom-hub-1.md`'s request-creation dialog); this is the list container that hosts that dialog.
  Gated `CUSTOMER_MIGRATION_LIST/STATUS/REQUEST_CREATE`.
- **Shows, and what decides it:** Title + subtitle "View migration jobs and initiate customer
  migration to a new CSP" (`CspCustomerMigration.tsx:106-111`). Grid from `fetchMigrationJobs({page,
  size})` (`:31-54`): Job ID (`getJobId`), Status chip — `getStatusLabel`/`getStatusColor` map
  PENDING/IN_PROGRESS/PROCESSING (orange) → COMPLETED/SUCCESS (green) → PARTIAL (blue) → FAILED (red)
  (`CspCustomerMigrationTable.tsx:28-54`, `helper.ts:18-52`), Connection ID/Customer ID/CSP ID
  (`formatNullable` → "N/A"), Created At (`formatDate`, en-IN) (`CspCustomerMigrationTable.tsx:56-90`).
  Default page size 20, server pagination (`CspCustomerMigration.tsx:21-22`).
- **Actions:** "New Migration Request" (permission `CUSTOMER_MIGRATION_REQUEST_CREATE`) opens
  `CustomerMigrationForm` (rows documented in `wiom-hub-1.md`); on submit here, `handleSubmitMigration`
  → `migrateCustomers(rows)` → toast `Migration initiated. Job ID: {jobId}` (states action done) or,
  if no id returned, `Migration request submitted successfully!`; closes the form, resets to page 0,
  refetches jobs (`:73-100,141-146`). Per-row "View" icon (permission `CUSTOMER_MIGRATION_STATUS`,
  disabled if the row has no job id) → `handleViewStatus` → opens `MigrationStatusDialog`
  (`:68-71,148-152`; `CspCustomerMigrationTable.tsx:92-115`). Inside that dialog: `fetchMigrationStatus
  (jobId)` on open (`MigrationStatusDialog.tsx:55-85`) shows Job ID, Status chip, and per-service
  insertion rows via `formatInsertions` (one row per top-level `insertions` key, or humanized nested
  sub-keys, each naming whichever of inserted/updated/skipped/failed actually fired — e.g. "recharge
  obligation index: inserted") (`:107-131`; `helper.ts:92-141`). If `isMigrationStatusFailed` (job-level
  `status==='FAILED'` or `record.status==='FAILED'`) a "Reason" block shows
  `getMigrationStatusFailureReason` — `record.error_reason` preferred over job-level `error_reason` —
  or "No reason provided" (`MigrationStatusDialog.tsx:133-143`; `helper.ts:72-90`). Refresh icon →
  manually re-calls `loadStatus`, disabled while loading (`:93-95`). "Close" button closes, no guard
  (`:88,151-153`).
- **Defaults and ranges:** page size 20 (`CspCustomerMigration.tsx:22`).
- **Messages:** `Failed to fetch migration jobs` fallback chain (`:43-48`); `Migration initiated. Job
  ID: {jobId}` / `Migration request submitted successfully!` (`:78-82`, state action done); `Failed to
  initiate migration` (`:91-96`); `Failed to fetch migration status` (`MigrationStatusDialog.tsx:66-71`);
  `No status available.` (`:146-148`); `No reason provided` (`helper.ts:90`/dialog `:140`).
- **Failure and status screens; polling:** no automatic polling anywhere — the status dialog fetches
  once on open and only again via the manual Refresh icon; the list only refetches on page/page-size
  change or after a successful new-migration submit. Any load failure clears state (`jobs=[]`,
  `totalCount=0`, or `status=null`) and shows a toast; no retry button beyond re-opening or re-paging.
- **Ends as:**

## Not this workflow
(none — all four candidates belong to this workflow's screens.)

## Not read
(none — all four candidate files were read in full, along with their directly-wired dialog/helper
dependencies `MigrationStatusDialog.tsx` and `containers/csp-customer-migration/helper.ts`, needed to
describe the view-icon action and status dialog completely.)

## Experiment arms / remote config
None found. No `useExperiment`, feature-flag-service call, or remote-config read appears in any of
`OfferDetailDialog.tsx`, `RefundRequestDetail.tsx`, `CspCustomerMigration.tsx`,
`CspCustomerMigrationTable.tsx`, `MigrationStatusDialog.tsx`, or `csp-customer-migration/helper.ts`.
