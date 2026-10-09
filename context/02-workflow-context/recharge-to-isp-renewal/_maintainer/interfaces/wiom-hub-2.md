# Interfaces — recharge-to-isp-renewal — wiom-hub-2

## Rows

### Interface: Wiom Hub — ISP Verification Review Detail ("Review")
File: `wiom-hub/src/containers/isp-verification/review-detail/ReviewDetail.tsx`

- **Reached from:** Clicking "View Photos" on a row in the Review Queue (`ReviewQueue.tsx:91-93`), which navigates to route `ISP_VERIFICATION_REVIEW_QUEUE/:reviewId` (`constants/routes.ts:126`). No explicit role check inside the component itself; the Review Queue list/detail permissions are `VERIFICATION_REVIEWS_QUEUE_LIST` / `VERIFICATION_REVIEWS_QUEUE_DETAIL`, bundled under role group `VERIFICATION_REVIEW_MANAGEMENT` (`constants/appPermissions.ts:377-378,682-687`).
- **Shows, and what decides it:** Loaded by `getReviewDetail(verificationId)` → `GET /api/v1/verification/reviews/verification/{id}/detail` on `csp-recharge-automation` service (`api/verificationReview.ts:160-165`), `ReviewDetail.tsx:44-60`.
  - Header chip: `alreadyDecided ? detail.decision : 'Human review pending'` (`ReviewDetail.tsx:101,163`).
  - Scrutiny chip: `detail.scrutiny_depth` + " SCRUTINY" text, with the literal string `'ADMIN_REVIEW SCRUTINY'` replaced by `'ADMIN REVIEW'` (`ReviewDetail.tsx:105-107,168-169`).
  - "CSP & install" card: CSP name/id, contact name/phone, track label+required days+payout from `TRACK_META[detail.track]` (`helper.ts:5-8`), installed date via `formatDateDisplay` (`helper.ts:28-33`), device id, connection/LCO id, on-file identifier via `getIdentifierValue` (chooses `pppoe_username` for `PPPOE`, `router_mac` for `DHCP`, else `static_ip` → `pppoe_username` → `router_mac`, `helper.ts:80-89`), attempt number ("Resubmission N-1" if `attempt>1` else "First submission", `ReviewDetail.tsx:137`), address (`ReviewDetail.tsx:109-139`).
  - "Payout" card: amount `₹detail.payout_amount`, track label, `detail.release_path || 'Awaiting a decision'`, required-days window (`ReviewDetail.tsx:141-146`); chip reads `detail.disbursed_at ? 'Released' : 'Held pending verification'` (`ReviewDetail.tsx:271-282`).
  - "Recharge proof": photo count/index from `detail.photo_refs`, submitted date (`ReviewDetail.tsx:175-218`).
  - 48-hour fallback clock: countdown to `detail.verification_window_end` via `useCountdown` (`components/CountdownTimer.tsx:10-31`); progress bar `percentElapsed` computed client-side against a hardcoded `FALLBACK_WINDOW_HOURS = 48` (`ReviewDetail.tsx:32,74-77`), not a server-supplied percentage.
  - Reviewer-role gating within the screen: `isAdminReview = scrutiny_depth === 'ADMIN_REVIEW'`; `isReducedScrutiny = scrutiny_depth === 'REDUCED'`; `isFullScrutiny = !isAdminReview && !isReducedScrutiny` — any unexpected/missing value defaults to full scrutiny (`ReviewDetail.tsx:102-107`, comment at 102-104 states this is deliberate).
- **Actions:**
  - "View Photos" button / clicking the photo placeholder → `openPhoto(0)` → opens `PhotoViewerModal` (not a candidate for this run; not read in full) (`ReviewDetail.tsx:64-67,177-212,366-371`).
  - "Call {phone}" button → `href="tel:{detail.contact_phone}"`, only rendered if `contact_phone` present (`ReviewDetail.tsx:255-265`).
  - "Fault" button (full or reduced scrutiny, undecided) → gated by `PermissionButton` on `VERIFICATION_REVIEWS_QUEUE_MARK_FAULT` → `setActionMode('fault')` → opens `ReviewActionDialog` (`ReviewDetail.tsx:328-339`).
  - "Confirm" button (full scrutiny only) → gated by `PermissionButton` on `VERIFICATION_REVIEWS_QUEUE_MARK_CONFIRM` → `setActionMode('confirm')` (`ReviewDetail.tsx:340-350`).
  - "Pass to Admin" button (reduced scrutiny only) → plain `Button`, **no `PermissionButton`/permission gate** → `setActionMode('pass')` (`ReviewDetail.tsx:351-361`).
  - Back arrow / "Review Queue" breadcrumb → `navigate` back to the queue (`ReviewDetail.tsx:62,150-157`).
  - On dialog success (`handleActionSuccess`) → closes dialog and navigates back to the queue (`ReviewDetail.tsx:69-72`).
- **Defaults and ranges:** `FALLBACK_WINDOW_HOURS = 48` constant drives only the client-side progress bar, not the actual deadline, which comes from `detail.verification_window_end` (`ReviewDetail.tsx:32,74-77`).
- **Messages:**
  - `'Submission not found.'` — shown when `detail` is null after load (`ReviewDetail.tsx:94`).
  - `'...left to decide before ₹{payout_amount} releases unverified'` (`ReviewDetail.tsx:237-239`) — states what the system will do.
  - `'The ceiling never resets, pauses or extends — not on resubmission, not on repeat review.'` (`ReviewDetail.tsx:247-249`).
  - `'Wiom holds the credit until this proof is verified, or the 48-hour ceiling elapses and it auto-releases tagged released-unverified.'` (`ReviewDetail.tsx:284-287`) — states system behavior.
  - `'Decision recorded: {decision} by {reviewer_id} on {date}.'` (`ReviewDetail.tsx:311-313`) — states what the system did.
  - `'Full scrutiny — your decision is final. Confirming releases ₹{payout_amount}.'` (`ReviewDetail.tsx:315-317`).
  - `'Reduced scrutiny — fault this submission or pass it to Admin for final review.'` (`ReviewDetail.tsx:318-320`).
  - `'This submission has moved to Admin review — no reviewer action is available here.'` (`ReviewDetail.tsx:322-325`).
  - Access note on photos: `'...Access is restricted to the AI-read pipeline, Ops/Finance reviewers and the Admin; unretrievable 6 months after submission.'` (`ReviewDetail.tsx:214-218`).
  - Toast on load failure: `extractErrorMessage(error, 'Failed to load submission details')` (`ReviewDetail.tsx:50-51`, `helper.ts:35-42`).
- **Failure and status screens; polling:** Loading spinner while `loading && !detail` (`ReviewDetail.tsx:79-85`); "Submission not found." empty state with only a back arrow, no retry button (`ReviewDetail.tsx:87-97`); load-failure path shows a toast but leaves `detail` null, falling into the same "Submission not found." state (`ReviewDetail.tsx:50-54`). Countdown ticks every second client-side (`useCountdown`, `CountdownTimer.tsx:13-16`) — it is a display timer, not a polling refetch; the page does not re-fetch `detail` automatically on a timer.
- **Ends as:** action: Wiom Hub: open a proof from the review queue

---

### Interface: Wiom Hub — ISP Verification Review Action Dialog (Confirm / Fault / Pass to Admin)
File: `wiom-hub/src/containers/isp-verification/review-detail/ReviewActionDialog.tsx`

- **Reached from:** Opened only from the Review Detail screen above, by setting `actionMode` to `'confirm' | 'fault' | 'pass'` (`ReviewActionDialog.tsx:33-39`, invoked at `ReviewDetail.tsx:373-379`). Same role/permission gating as the buttons that open it (see Review Detail row).
- **Shows, and what decides it:** Title/button label/color per mode from `MODE_META` (`ReviewActionDialog.tsx:41-45`). Body text per mode (`ReviewActionDialog.tsx:112-128`):
  - confirm: `'This fires Verification Done and releases ₹{payout_amount} to {csp_name||csp_id} on the {track} track. The task closes immediately — the decision cannot be undone or re-made by anyone else.'`
  - fault: `'This marks the submission REJECTED and notifies the CSP to resubmit corrected photos.'`
  - pass: `'This sends the submission to Admin for final review — you will no longer be able to decide it.'`
  - Submission id (`review.execution_candidate_id`), identifier via `getIdentifierValue` (`helper.ts:80-89`), and (confirm mode only) "Duration read": `review.ai_read_result?.duration_read_days` days or `'Pending AI read'` if absent (`ReviewActionDialog.tsx:141-150`).
- **Actions:**
  - `onDismissRequest`: the dialog's `onClose` (X icon or "Cancel" button) is blocked while `submitting` is true (`handleClose` returns early, `ReviewActionDialog.tsx:54-59,105,185-187`).
  - "Cancel" → `handleClose` → clears `faultCode`/`faultText`, calls `onClose` (`ReviewActionDialog.tsx:54-59,185-187`).
  - Primary button (label from `MODE_META[mode].confirmLabel`: "Confirm & Relay" / "Fault & Notify" / "Pass to Admin") → `handleSubmit` (`ReviewActionDialog.tsx:61-97,188-196`):
    - mode `confirm` → `confirmReview(review.review_id)` → `POST /api/v1/verification/reviews/{id}/confirm` (`api/verificationReview.ts:167-174`).
    - mode `fault` → validates `faultCode` is set (else toast `'Select a fault reason'`) and, if `faultCode === 'OTHER'`, that `faultText` is non-empty (else toast `'Enter a reason for OTHER'`) (`ReviewActionDialog.tsx:63-71`); then `faultReview(review.review_id, { fault_reason_code, fault_reason_text })` → `POST /api/v1/verification/reviews/{id}/fault` (`api/verificationReview.ts:176-186`).
    - mode `pass` → `passReviewToAdmin(review.review_id)` → `POST /api/v1/verification/reviews/{id}/pass` (`api/verificationReview.ts:188-197`).
  - Fault-reason `Select` (fault mode only) → options from `FAULT_REASON_OPTIONS` (`helper.ts:18-26`: Photo unreadable, Required field missing, Wrong page/screenshot, Wrong connection, Recharge duration too short, Already claimed, Other (specify)); choosing `OTHER` reveals a required free-text `TextField` (`ReviewActionDialog.tsx:153-180`).
- **Defaults and ranges:** `faultCode` starts unset (`''`); no other defaults (`ReviewActionDialog.tsx:48-49`).
- **Messages:**
  - Toast success, confirm: `'Verification confirmed — ₹{result.payout_amount ?? review.payout_amount} released'` (`ReviewActionDialog.tsx:78`) — states what the system did.
  - Toast success, fault: `'Submission faulted — CSP notified to resubmit'` (`ReviewActionDialog.tsx:84`).
  - Toast success, pass: `'Submission passed to Admin for final review'` (`ReviewActionDialog.tsx:87`).
  - Toast error: `extractErrorMessage(error, 'Failed to {confirmLabel.toLowerCase()}')` (`ReviewActionDialog.tsx:93`, `helper.ts:35-42`).
  - Validation toasts: `'Select a fault reason'` (`:65`), `'Enter a reason for OTHER'` (`:69`).
- **Failure and status screens; polling:** No polling. On any thrown error the dialog stays open, shows a toast, and re-enables the form (`finally { setSubmitting(false) }`, `ReviewActionDialog.tsx:94-96`) — retry is simply pressing the primary button again. On success, `onSuccess(result)` is called, which (per the parent) closes the dialog and navigates back to the queue (`ReviewActionDialog.tsx:91`, `ReviewDetail.tsx:69-72`).
- **Ends as:** action: Wiom Hub: confirm proof

---

### Interface: Wiom Hub — ISP Verification Review Queue (added by the author, 2026-10-10)
- **Reached from:** menu ISP Verification → Review Queue (review permission group) (`Menus.tsx:408-446`); route registered with no guard (`ExternalModuleRoutes.tsx:461-476`).
- **Shows, and what decides it:** one working tab, "All Pending", from `GET /reviews/all` with status PENDING by default (`ReviewQueue.tsx:35-58,107-135`; `verificationReview.ts:143-158`): one row per install verification, including those with no proof yet; columns submission, CSP, status and track with display payout, received date and photo count, "Fallback in" (NA when the deadline is empty, which it always is) (`ReviewQueueTable.tsx:19-116`). "Full Scrutiny" and "Reduced" tabs are disabled. Filters: CSP, verification state.
- **Actions: button → handler → call:** "Review Photos" (detail permission) → the review page.
- **Defaults and ranges:** status PENDING by default.
- **Messages:** "Reviewer — reviews every submission. Confirms or faults full-scrutiny items; faults or passes reduced-scrutiny items." (`ReviewQueue.tsx:100-105`).
- **Failure and status screens; polling:** no polling; no age column.
- **Ends as:** action: Wiom Hub: open a proof from the review queue

### Interface: Wiom Hub — ISP Verification Enable CSPs (added by the author, 2026-10-10)
- **Reached from:** menu ISP Verification → Enable CSPs (`Menus.tsx:408-446`).
- **Shows, and what decides it:** every row of the verification list with an Enabled or Disabled chip (`EnabledCsps.tsx:31-84`; `EnabledCspsTable.tsx:20-95`).
- **Actions: button → handler → call:** the row switch → `PUT /enabled-csps/{cspId}` with no permission gate (`EnabledCspsTable.tsx:87-92`); "Add CSP" (add permission) → `POST /enabled-csps` (`AddCspDialog.tsx:36-97`).
- **Defaults and ranges:** a new row is enabled.
- **Messages:** "Disabling a CSP here takes effect immediately on the next inbound event — no redeployment required." — **states what the system will do**; recharge automation reads the list only when a new install's verification request arrives.
- **Failure and status screens; polling:** none.
- **Ends as:** action: Wiom Hub: enable a CSP for verification

## Not this workflow

- **pilotDebuggingHelper.tsx** (`wiom-hub/src/containers/SecondarySignal/PilotDebugging/pilotDebuggingHelper.tsx`) and its screen `PilotDebugging.tsx` — a Wiomnet-pilot diagnostic lookup (by mobile/device ID/NAS ID) showing a customer's subscription/plan/usage/device-ping data for debugging the Wiomnet captive-portal pilot. It reads customer plan expiry/usage (`api/wiomNet.ts` calls), but it is a diagnostics tool for the Wiomnet pilot, not a screen in the customer-recharge → CSP ISP-renewal workflow; it has no CSP ISP-renewal verification, payout or recharge-proof content.

## Not read

(none — all three candidates opened in full)

## Experiment / remote-config

None found. No experiment arm, feature flag, or remote-config value in the files read decides which of these screens a case sees; the only mode-switching logic is the server-returned `scrutiny_depth` field (`ReviewDetail.tsx:105-107`), which is data, not a client-side config/experiment key.
