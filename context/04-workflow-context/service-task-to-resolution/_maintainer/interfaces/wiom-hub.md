# Interfaces — service-task-to-resolution — Wiom Hub (`wiom-hub`)

All 11 candidates opened in full (whole file, plus the parent container that feeds each one its
data). One belongs to this workflow (dead code, still worth a row — see below); the rest are listed
under "Not this workflow" with reasons.

## Rows

### Interface: Wiom Hub — Welcome Call Disposition
- **Reached from:** Rendered by `wiom-hub/src/containers/welcome-call-crm/disposition/WelcomeCallDisposition.tsx:90`
  (`<WelcomeCallDispositionForm metaData={metaData} customerDetail={customerDetail}/>`), itself routed
  at `RoutesConstant.WELCOME_CALL_DISPOSITION + "/:id"`. That route registration, its two sibling
  routes (`WELCOME_CALL_CRM`, `WELCOME_CALL_DASHBOARD`) and their lazy imports are **removed in
  code** — entirely commented out in `wiom-hub/src/routes/ExternalModuleRoutes.tsx:27-33,164-175` —
  and the whole "CX Module" menu entry that would have linked to it is likewise commented out in
  `wiom-hub/src/constants/Menus.tsx:370-407`. The route-constant prefix itself is also commented out
  (`wiom-hub/src/constants/routes.ts:14,53-55`). So this screen exists in the bundle but no path in
  the running app reaches it today, and a direct URL hit would 404 (the router never registers the
  path). No role gating is enforced in the component itself — no permission check wraps any control.
- **Shows, and what decides it:** Customer/partner/plan/disposition/ticket/agent panel data comes
  from `fetchCustomerDetails(id)` (`GET {BASE_URL(ptl)}/customer/v1/outbound/welcome-calls/{id}`,
  `wiom-hub/src/api/welcomeCall.ts:13-15`), rendered by the sibling
  `WelcomeCallCustomerDetails.tsx` (not itself a candidate here). The Disposition/Sub-Disposition
  option lists come from `fetchDispositionMetaData("WELCOME_CALL_DISPOSITION_METADATA")`
  (`GET {BASE_URL(ptl)}/api/v1/metadata/WELCOME_CALL_DISPOSITION_METADATA`,
  `wiom-hub/src/api/welcomeCall.ts:18-20`), fetched in the parent
  (`WelcomeCallDisposition.tsx:37-52`) and passed down as `metaData`. On load, if
  `customerDetail.disposition` is present the form is pre-filled from it — category, subCategory,
  solution, solutionStatus, callCompleted/appDownloaded (booleans mapped to "Yes"/"No"), remarks,
  ticketCreated (derived as "Yes" iff `customerDetail.ticket.id` exists), ticketId,
  followUpDate (from `customerDetail.followUp.scheduledAt`), installationRating, internetExperience
  (`WelcomeCallDispositionForm.tsx:73-92`). "How Issue is Resolved" and "Resolution Status" dropdowns
  only populate when the selected sub-disposition's `hasSolution` / `hasSolutionStatus` flags are
  true (`:336-349`, `:378-391`); otherwise each shows a disabled "Not Applicable" field
  (`NotApplicable`, `:57-64`). Every field in the issue/resolution/contact block shows
  "Not Applicable" instead when `disposition === "Follow-up / Callback Needed"`
  (`:323,365,408,433,458,493`). The whole form is disabled, including Reset and Submit, once
  `customerDetail?.dispositionCompleted` is true (`isDisabled`, `:232`).
- **Actions: button → handler → call:** Selecting a Disposition clears Sub Disposition and stores
  the selected category's `key` (`:268-275`). Selecting Sub Disposition, Solution, Solution Status,
  Welcome Call Completed, Wiom App Downloaded are plain `handleChange` field sets (`:102-104`).
  Alternate Number strips non-digits and caps at 10 (`:466-469`). Ticket Created (Yes/No) and, when
  Yes, a free-text Ticket ID field (`:530-546`) — **no ticket-creation call exists in this
  component**; the id is only recorded, not generated or looked up. Follow-up Date & Time
  (`DateTimePicker`) only renders when Disposition is "Follow-up / Callback Needed" (`:550-574`).
  Reset → `handleReset` sets `formData` back to `initialFormData` (`:228-230`), disabled while
  `isDisabled`. Submit Disposition → `handleSubmit` → `handleFormValidation()`; on pass, opens the
  "Confirm Submission" dialog (`:168-173`, dialog `:652-741`). Confirm Submit →
  `handleConfirmSubmit` → builds a payload (`id` from the route's `:id` param as `callId`; disposition
  block with `key/category/subCategory/remarks/solution/solutionStatus/appDownloaded/callCompleted/
  installationRating/internetExperience`; `ticket.id` set only if `ticketCreated === "Yes"`;
  `followUp.scheduledAt` included only if Disposition is Follow-up and a date is set; `agent.email`
  from `localStorage.userInfo.email`) → `submitWCDispositionForm(payload)`
  (`PUT {BASE_URL(ptl)}/customer/v1/outbound/disposition`, `wiom-hub/src/api/welcomeCall.ts:23-27`)
  (`:179-226`). Dialog's Cancel → closes the dialog only (`handleCancelSubmit`, `:175-177`); the
  dialog is also dismissible via the MUI default (backdrop/Escape), equivalent to Cancel.
- **Defaults and ranges:** `initialFormData` starts every field empty/false/null (`:28-43`). The
  Follow-up date/time picker's minimum is "now + 10 minutes" (`minDateTime`, literal in
  `:561`, no config key — `code default`). Installation/Internet-experience ratings are a fixed
  5-point scale: Very Dissatisfied, Dissatisfied, Neutral, Satisfied, Very Satisfied
  (`ratingOptions`, `:45-51`).
- **Messages:** All literal strings in this component (no label/i18n file; each is `text: path:line`
  from `WelcomeCallDispositionForm.tsx`): "Disposition is required" (`:110`), "Sub Disposition is
  required" (`:113`), "Ticket Created is required" (`:116`), "Ticket ID is required" (`:119`),
  "Follow-up date is required" (`:125`), "Welcome Call Completed is required" (`:131,143`), "Wiom App
  Downloaded is required" (`:134,146`), "How issue is resolved is required" (`:149`), "Resolution
  Status is required" (`:152`), "Remarks are required" (`:137,155`). On submit: toast.success
  "successfully submitted disposition" (`:214`, states what the system did — the disposition was
  saved) only when `response.status===200 && response.data===""`; separately, `if(response.data)` also
  toasts `response.data` as a **success** toast regardless of what that string actually says
  (`:218-219` — no status/error check on this branch, so a non-empty error body from the server would
  still render as a green success toast). On a thrown request error: toast.error with
  `err?.response?.data?.message || "Failed to submit disposition"` (`:222-224`).
- **Failure and status screens; polling:** No polling. On successful submit (reaching the end of the
  try block without throwing) the dialog always closes (`setSubmitDialogOpen(false)`, `:221`,
  unconditional after both `if` branches) and, only on the `status===200 && data===""` branch, the
  form resets and the page navigates to `"/admin/cx-module/welcome-calls"` (`:216`) — a path that
  does not match the (also commented-out) `WELCOME_CALL_CRM` route constant's prefix (`/cx-module/...`
  without `/admin`), so even if the route were re-enabled this navigate target looks stale. On a
  thrown error, the dialog stays open (the catch block does not close it), so the user can retry
  Confirm Submit without re-filling the form.
- **Ends as:** not design-level: its route and menu are removed in code, so no path reaches it; welcome calls are not this workflow

### Interface: Wiom Hub — Customer Detail, Network Diagnostics tab (row added by the author, fix pass 1, 2026-10-14)
- **Reached from:** the customer detail page's "Network Diagnostics" tab, shown only for a customer not archived
  (`wiom-hub/src/containers/user-search/customer/customer-detail/CustomerDetails.tsx:81-83, 94-98`). Which team
  uses it is UNKNOWN in code.
- **Shows, and what decides it:** the Netbox's latest device data from the remote router service
  (`wiom-hub/src/api/customer.ts:501-503`), its ping status from router outage detection's device-status route
  (`customer.ts:516-518`), the last speed test (`customer.ts:529-531`), a usage chart.
- **Actions: button → handler → call:** live speed test (`NetworkDiagnostics.tsx:150-195`): shows the last test when
  under 6 hours old; else checks the ping, then `submitDeviceOperation` (`customer.ts:543-556`), waits 2 minutes and
  re-reads. Band steering switch (`NetworkDiagnostics.tsx:203-235`, behind `CUSTOMER_MODULE_UPDATE_BAND_STEERING`,
  `:37-39`) → `updateBandSteering` (`customer.ts:574`). Channel optimisation switch (`NetworkDiagnostics.tsx:241-275`,
  behind `CUSTOMER_MODULE_UPDATE_CHANNEL_OPTIMISATION`) → `updateChannelOptimisation` (`customer.ts:588-590`); the
  page refuses to enable it unless speed is below 70 Mbps and the optical power reading is between -25 and -7 dBm.
- **Messages:** "Band steering … request queued. It may take a few minutes to reflect on the device."; "Channel
  optimisation enabled successfully."; "Device ping failed, showing last available speed test data".
- **Failure and status screens; polling:** a toast on failure; the switch reverts.
- **Ends as:** action: Wiom Hub: run network diagnostics

### Interface: Wiom Hub — Customer Detail, Customer Chat tab (row added by the author, fix pass 1, 2026-10-14)
- **Reached from:** the customer detail page's "Customer Chat" tab (`CustomerDetails.tsx:85, 103-105`).
- **Shows, and what decides it:** the customer's chat messages, paged from the message orchestrator
  (`wiom-hub/src/containers/user-search/customer/customer-detail/CustomerChat.tsx:67, 84`;
  `wiom-hub/src/api/messageOrchestrator.ts:112-118`), with sender labels (customer, Wiom) and each message's buttons
  rendered disabled (`CustomerChat.tsx:337-353`).
- **Actions: button → handler → call:** a language toggle only (`:176`); no send or act control.
- **Ends as:** action: Wiom Hub: read the customer's chat

### Interface: Wiom Hub — Customer Detail, Customer Info tab, Change Device (Swap NAS) (row added by the author, fix pass 2, 2026-10-14, cross-folder lead)
- **Reached from:** the "Change Device" button beside the NAS ID field of the customer detail page's Customer Info tab,
  hidden for archived customers and behind permission `CUSTOMER_MODULE_CHANGE_DEVICE`
  (`wiom-hub/src/containers/user-search/customer/customer-detail/CustomerInfo.tsx:936-958, 1082`;
  `wiom-hub/src/constants/appPermissions.ts:42, 502`). Which team holds the permission is UNKNOWN in code.
- **Shows, and what decides it:** a "Swap Nas" dialog with three typed fields, old ("faulty") Netbox identifier, the
  same again, new Netbox identifier (`CustomerInfo.tsx:1137-1256`); then a "Swap Device" dialog asking for a fault
  reason and the word "yes" (`:1257-1380`). Nothing is pre-filled from the customer's own Netbox.
- **Actions: button → handler → call:** SWAP → `handleSwapClick` (fields filled, old identifier typed twice the same,
  `:430-445`) → Confirm → `handleConfirmSwap` (`:454-491`) → `swapRouterDevice` (`wiom-hub/src/api/customer.ts:434-445`),
  `POST {inventory}/api/v1/partners/{customerId}/devices/swap` with old and new identifiers, reason and the staff
  email. Server side: `inventory-service/src/main/java/com/wiom/inventory/application/services/DeviceSwapService.java:38-89`.
- **Messages:** "NAS swap completed successfully" on HTTP 200 (`:478`); the server's refusal or "Failed to swap NAS"
  otherwise (`:484, 487`). The success message is true of the inventory system's records; Asset Custody OS is never
  told (ISS-SERVICE-65).
- **Failure and status screens; polling:** none; on success the page re-reads the customer.
- **Ends as:** action: Wiom Hub: swap the Netbox

## Not this workflow

- `EventTypeRegistry.tsx` (`wiom-hub/src/containers/csp/event-type-registry/EventTypeRegistry.tsx:1-1777`)
  — the Attention Centre's admin CRUD screen for defining **event types** (push/bell/banner
  notification templates: source class, lifetime class, delivery surface, intensity, priority,
  role targeting, CleverTap wiring, auto-resolve/escalation **of the notification itself**). The
  "resolve"/"ticket" seed hits are the generic `resolution_state` auto-clear config
  (`:211-215,916-984`) and the `OWNING_MODULE_OPTIONS` enum entry `'TICKET'`
  (`:59`) — a tag any module's event type can carry, not a reference to a specific service task or
  its resolution. No customer-reported-problem, CSP/Technician-work, escalation-to-a-task or
  Netbox-swap screen lives here; it configures the attention/push framework generically across every
  module (BOOKING, EARNINGS, ENFORCEMENT, …, `:34-63`).
- `Menus.tsx` (`wiom-hub/src/constants/Menus.tsx:1-1179`) — the app's side-nav/permission registry
  (`SideMenus`), not a screen. It supplied "Reached from" facts used above and below (e.g. the
  commented-out CX Module block at `:370-407`) but renders nothing itself.
- `appPermissions.ts` (`wiom-hub/src/constants/appPermissions.ts:1-713`) — the `PERMISSIONS` /
  `PERMISSION_GROUPS` constants map consumed by every screen's `requiredAnyPermissions` /
  `usePermissions()` / `PermissionButton` checks. Not a screen; a shared lookup table.
- `CspPendingTickets.tsx` (`wiom-hub/src/containers/user-search-csp/partner/partner-detail/CspPendingTickets.tsx:1-556`)
  — the "Pending Tickets" tab of CSP/Partner Detail (mounted at
  `UserSearchPartnerDetail.tsx:142`). Despite the name, these "tickets" are pending **recharge-incentive
  claims** blocking a CSP payout (`fetchCspPendingTickets` → `execution_candidate_id`,
  `fixed_incentive`, `sub_status` humanized as `"Recharge (...)"`, `:40-105,138-194`) — an
  Earnings/payout-queue concern, not a customer-reported internet problem or its resolution. The
  "Mark Complete" write action that would close one is commented out pending a real endpoint
  (`:243-266,364-404`).
- `DispositionForm.tsx` (`wiom-hub/src/containers/partnerIVR/ivr-form/DispositionForm.tsx:1-945`) —
  the Partner IVR call-disposition form (bucket/category/subtype/SLA, "Create Ticket", "Call
  Dispose"). It logs and tickets **CSP (partner) support calls** of any topic, not a customer's
  internet-problem report, and has no Netbox-swap, escalation-to-CSP-work or Technician content.
  Its entire feature (route, menu entry "Partner Trust Line") is **removed in code** — commented out
  in `wiom-hub/src/routes/ExternalModuleRoutes.tsx:22-24,154-159` and
  `wiom-hub/src/constants/Menus.tsx:291-338` — so it is unreachable today regardless.
- `EventDashboard.tsx` (`wiom-hub/src/containers/csp/event-dashboard/EventDashboard.tsx:1-397`) — the
  Attention Centre's read/deactivate console for already-fired **attention events** (push/bell/banner
  occurrences), filterable by status `ACTIVE/ACKNOWLEDGED/RESOLVED/EXPIRED` (`:20-27`). Same scope as
  `EventTypeRegistry.tsx` above: a generic cross-module notification log, not a service-task record.
- `NetBoxReturnRequests.tsx` (`wiom-hub/src/containers/user-search/customer/customer-detail/NetBoxReturnRequests.tsx:1-558`)
  — the "Net-box Return Requests" tab of Customer Detail (mounted at
  `CustomerDetails.tsx:104-106`). Covers security-deposit refund amount, late-fee waiver, UPI
  reminder and pickup-ticket status (`ticket_status` 0-3 = TODO/OPEN/RESOLVED/SEND TO WIOM,
  `:60-71`) for a **Netbox being returned after the customer has stopped/exited**
  (`deposit?.orderStatus === 'CLOSED'` → "customer has already recharged", `:290-298`). This is the
  exit/recovery flow's Netbox-return ticket, not a Netbox swap performed as part of resolving an
  active service task; no code here creates, escalates or resolves a service task.
- *(Moved to a row above in fix pass 1, 2026-10-14: the tab acts on the customer's Netbox, which a design for remote diagnosis needs; the reader's note below is kept.)* `NetworkDiagnostics.tsx` (`wiom-hub/src/containers/user-search/customer/customer-detail/NetworkDiagnostics.tsx:1-766`)
  — the "Network Diagnostics" tab of Customer Detail (`CustomerDetails.tsx:95-98`, gated
  `!isArchivedCustomer`): live ping/connected-devices/band-steering/channel-optimisation/speed-test
  panel plus a usage chart. Checked both seed hits directly: "diagnos" only matches the component's
  own name/props (`:12,18,765`); "resolve" only matches an unrelated `Promise` executor parameter
  name, `await new Promise((resolve) => setTimeout(resolve, ...))` (`:188`) — no ticket, task,
  escalation or resolution concept anywhere in the file.
- `PilotDebugging.tsx` (`wiom-hub/src/containers/SecondarySignal/PilotDebugging/PilotDebugging.tsx:1-760`)
  — "Wiom Net Pilot Debugging", reached from the Wiom Net menu (`Menus.tsx:645-653`,
  `RoutesConstant.WIOM_NET_PILOT_DEBUGGING`). A lookup tool for a fixed list of **Wiomnet pilot
  devices** (subscription/plan/device-ping/NAS-usage), scoped to the captive-portal pilot program.
  The "resolve" seed hit is a code comment ("check if the resolved nasId is in the shared pilot
  list", `:291`) about ID resolution, not ticket resolution; "diagnos" is the screen's own
  diagnostics terminology (`:412,422,425` etc.). No service-task, escalation or Netbox-swap content.
- `helper.ts` (`wiom-hub/src/containers/enforcement/helper.ts:1-94`) — formatting helpers for the
  **Enforcement/FPV** module (posture states ACTIVE/RESTRICTED/SUSPENDED/TERMINATED, FPV severity,
  investigation-status labels including `RESOLVED_CONFIRMED`/`RESOLVED_NO_ACTION`/`AUTO_ESCALATED`,
  contest-state labels). Not a screen (a pure helper module), and its "resolve"/"escalate" hits
  belong to FPV investigation outcomes (pre-exit enforcement), unrelated to a customer-reported
  internet problem or its resolution via CSP/Technician work.

## Not read

None — every listed candidate was opened in full, along with the controller/parent that feeds it
data (`WelcomeCallDisposition.tsx`, `api/welcomeCall.ts`, `CustomerDetails.tsx`,
`UserSearchPartnerDetail.tsx`, `ExternalModuleRoutes.tsx`, `routes.ts`).

## Experiment arms and remote config

None found. No `A/B`, experiment-arm or remote-config value in this candidate set decides which
screen a service-task-to-resolution case sees; the only config-like switches found
(`OWNING_MODULE_OPTIONS`, `DELIVERY_SURFACE_OPTIONS` in `EventTypeRegistry.tsx`, and the commented-out
routes/menu entries noted above) govern the generic attention/push framework or feature
availability, not this workflow's screen selection.
