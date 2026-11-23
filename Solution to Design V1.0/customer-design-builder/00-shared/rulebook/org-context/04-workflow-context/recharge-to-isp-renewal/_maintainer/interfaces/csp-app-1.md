# Interface reading: csp-app-1 (recharge-to-isp-renewal)

Source: `wiom-csp-app` candidates list at
`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/interfaces/parts/recharge-to-isp-renewal-csp-app-1.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/wiom-csp-app/`.

## Rows

### Interface: CSP app — Home, Recharge entry points (card / chip / banner / drawer)
- **Reached from:** Home task feed's `RECHARGE` batch card tap (`HomeScreen.kt:625-634`); the
  Connections chip drilldown's "recharge pending" row CTA (`HomeScreen.kt:729-738`); a counting
  banner whose `eventTypeId` resolves to scope `RECHARGE` (`HomeViewModel.kt:6170-6182`); a
  CleverTap push with `page_name=RECHARGE_CUSTOMER_LIST` (`HomeViewModel.kt:3534-3537`,
  `CtPageName.kt:17,53`). No role gating beyond being logged in as a CSP.
- **Shows, and what decides it:** which recharge flow screen opens — the choice is made once per
  entry, from server field `renewal_flow_type` on the `/home` feed (`HomeApiService.kt:911`,
  default `"STANDARD_FLOW"`, carried through `TaskFeedData.kt:16` → `HomeUiState.kt:23`): value
  `"AUTO_RECHARGE_FLOW"` routes to the agentic graph, anything else to the manual one
  (`HomeScreen.kt:628-632,732-736,1065-1069`). The drawer's "ISP recharge" row visibility flag
  `showIspRecharge` is computed from the same field (`HomeScreen.kt:372`) but the row that would
  read it is commented out — see the orphaned-hub row below.
- **Actions:** RECHARGE batch card tap → `onRechargeGroupOpened` (acks `unseenCount`, tracks
  `batch_drilldown_opened`, `HomeViewModel.kt:5719-5738`) → navigate to
  `AppRoutes.RECHARGE_AUTOMATION_GRAPH` or `AppRoutes.RECHARGE_GRAPH`. Banner tap →
  `onBannerOpen` picks the first `RECHARGE` batch in the cached feed and returns
  `BannerDestination.RechargeFlow(automation=...)`; falls through to the plain task list if no
  batch is cached (`HomeViewModel.kt:6170-6182`, comment at `:6167-6169`).
- **Defaults and ranges:** `renewal_flow_type` default `STANDARD_FLOW` when the field is absent
  (`HomeApiService.kt:911`).
- **Messages:** none unique to this entry; it only routes.
- **Failure and status screens; polling:** none here — ownership passes to the destination graph.
- **Ends as:** action: CSP app: open the ISP renewal list

### Interface: CSP app — ISP Recharge Hub / Manage Portals / Recharge History (orphaned)
- **Reached from:** declared route `AppRoutes.ISP_RECHARGE_GRAPH = "isp_recharge_graph"`
  (`AppRoutes.kt:54`), wired into the app's NavHost (`AppNavGraph.kt:96,1357` →
  `ispRechargeNavGraph`, `IspRechargeNavGraph.kt:40,50,75,80`). The only drawer row that would open
  it is commented out (`WiomDrawer.kt:127-128`, parameter `showIspRecharge` at `:78` is otherwise
  unused), and no other button, push (`CtPageName.kt`/`HomeViewModel.openPage`) or deep link
  targets this route anywhere in the repo. These three screens are unreachable from any live UI
  element today.
- **Shows, and what decides it:** Hub — two static rows, "Manage" and "History"
  (`IspRechargeHubScreen.kt:60-71`). Manage — a hard-coded `MOCK_PORTALS` list (ISP portal
  URL/username), with comments naming the unused real endpoints (`GET/PUT/DELETE
  /api/es-recharge/automation/portal...`, `IspRechargeManageScreen.kt:44-60`). History — a
  hard-coded `MOCK_HISTORY` list (customer, portal, status, incentive, date), comment naming
  unused `GET /api/es-recharge/automation/history` (`IspRechargeHistoryScreen.kt:39-57`).
- **Actions:** Hub rows → `onManageClick`/`onHistoryClick` (`IspRechargeHubScreen.kt:38-41`).
  Manage — Add/Edit/Change-password/Delete icon buttons are all `/* TODO */` no-ops
  (`IspRechargeManageScreen.kt:78,110-112`).
- **Defaults and ranges:** none real — all data is the literal mock lists above.
- **Messages:** `recharge.isp.hub.title` "ISP Recharge" (`recharge_labels_v1.0_hi_en.json:498`);
  `recharge.isp.manage.empty` "No portals added" (`:534`); `recharge.isp.history.empty` "No
  recharges yet" (`:552`); history status chips `recharge.isp.history.status.{success,failed,
  pending}` → "Success"/"Failed"/"Pending" (`:556-569`).
- **Failure and status screens; polling:** none — no network calls exist yet.
- **Ends as:** not design-level: unreachable (drawer entry commented out, nothing navigates to it; fixed sample data)

### Interface: CSP app — ISP Recharge Automation, Connection List
- **Reached from:** the automation graph entry point reached via the Home routes above when
  `renewal_flow_type=="AUTO_RECHARGE_FLOW"` (`RechargeAutomationConnectionListScreen.kt:76-89`).
- **Shows, and what decides it:** one row per pending ISP renewal task from `AgenticViewModel.loadConnections`
  → `repository.getEsRechargePendingClaims()` (`AgenticViewModel.kt:44-68`). Row state from
  `connection.status` ("CLAIMED"/"SUCCESS" green check, "FAILED" red cancel, else a ₹amount chevron,
  `RechargeAutomationConnectionListScreen.kt:481-592`); a low-balance pill replaces the ISP pill when
  the mapped portal's cached balance `isLow` (`:290-301,541`), sourced from
  `RechargeAgenticSessionState.portalBalances` (session-only, not in the API list above).
- **Actions:** row tap → if low balance, opens the Low-Balance sheet (`:301-306`); if already
  recharged this session, no-op (`:307`); if status CLAIMED/SUCCESS/FAILED/IN_PROGRESS, go straight
  to the Progress screen (`:309-325`); otherwise `viewModel.checkPortal(connection.id)` → `GET
  api/es-recharge/automation/portal-check` (`RechargeAutomationApiService.kt:65-69`) — portal exists
  → go straight to Progress; portals exist but none mapped → Saved-Portals sheet; none at all →
  Creds sheet (`:152-181`). "Help" top-bar action dials `tel:7836811111` directly, no IVR
  (`:214-227`).
- **Defaults and ranges:** none beyond the above.
- **Messages:** `recharge.agentic.list.title` "ISP Recharge Connection List"
  (`recharge_labels_v1.0_hi_en.json:254`); `recharge.agentic.list.status.failed` "Recharge Failed"
  (`:458`); low-balance pill `recharge.agentic.list.isp.lowBalance` (`:266`).
- **Failure and status screens; polling:** `PortalCheckState.Error` falls back to the Creds sheet
  silently (`:174-178`); no retry affordance on that path itself.
- **Ends as:** action: CSP app: open the ISP renewal list

### Interface: CSP app — ISP Recharge Automation, Creds sheet / Saved-Portals sheet / Low-Balance sheet
- **Reached from:** all three only from the Connection List row tap above
  (`RechargeAutomationConnectionListScreen.kt:352-455`); none is independently routable.
- **Shows, and what decides it:** Creds — connection card (name, user id, speed, device id, phone)
  plus URL/username/password fields (`RechargeAutomationCredsBottomSheet.kt:191-273,306-337`).
  Saved-Portals — radio list of `savedPortals`/API-returned portals, auto-selected when exactly one
  and `allowAutoSelect` (`RechargeAutomationSavedPortalsBottomSheet.kt:60-64`). Low-Balance — current
  vs minimum-required balance (`RechargeAutomationLowBalanceBottomSheet.kt:77-87`) and a
  `stuckCustomerCount` of other connections mapped to the same portal with nothing recharged yet
  (`RechargeAutomationConnectionListScreen.kt:427-429`).
- **Actions:** Creds submit → `viewModel.validateLogin(...)` → `POST
  api/es-recharge/automation/validate-login` (`RechargeAutomationApiService.kt:75-78`); on success
  maps connection→portal and proceeds to Progress, on failure shows `errorMessage` inline and keeps
  the sheet open (`RechargeAutomationConnectionListScreen.kt:183-206`). Saved-Portals "pick" →
  proceeds to Progress with that portal; "Open new portal" link → switches to the Creds sheet
  (`:382-394`). Low-Balance "Recharge wallet" CTA → opens the portal URL in a Custom Tab, does not
  itself recharge anything (`:439-450`). All three dismiss on backdrop/`onDismissRequest`
  (`...BottomSheet.kt` — `ModalBottomSheet` default, no custom dismiss guard in any of the three).
- **Defaults and ranges:** Creds submit button disabled until all three fields are non-blank
  (`RechargeAutomationCredsBottomSheet.kt:66`).
- **Messages:** `recharge.agentic.creds.error.invalidCreds` (`recharge_labels_v1.0_hi_en.json:358`);
  `recharge.agentic.lowBalance.snackbar` (`:302`, shown on the Connection List after a wallet top-up
  signal, `RechargeAutomationConnectionListScreen.kt:94-104`).
- **Failure and status screens; polling:** Creds shows the server/network error text directly under
  the fields with no retry limit; Saved-Portals/Low-Balance have no failure states of their own.
- **Ends as:** action: CSP app: save an ISP portal login

### Interface: CSP app — ISP Recharge Automation, Progress / Success / Error screen
- **Reached from:** Connection List row tap (success/failed/in-progress rows, or after
  portal-check/creds/saved-portals resolve) — always via `onProceedToRecharge`
  (`RechargeAutomationConnectionListScreen.kt:79,163,195,312-324,389`).
- **Shows, and what decides it:** a 3-step stepper (Login → Find connection → Recharge,
  `RechargeAutomationInProgressScreen.kt:468-530`) driven by local `ProgressStep` state, set on
  entry from `connection.status` (`:146-171`): CLAIMED/SUCCESS → `SUCCESS` directly; FAILED →
  `fetchErrorDetail`; IN_PROGRESS → resume polling; else → `triggerRenewalAndPoll`. Polling calls
  `repository.pollEsRechargeCandidate` every 5s for up to 24 attempts (2 minutes), then
  `RechargeProgressState.TimedOut` → `ERROR_SYSTEM` (`AgenticViewModel.kt:190-237`). A FAILED poll
  maps `errorSubStatus` to one of four named error cards (`RechargeAutomationInProgressScreen.kt:
  189-195`).
- **Actions:** `SUCCESS` shows a confetti GIF and a bottom bar "Collect your share" →
  `viewModel.releaseCommission` → `POST recharge/csp-app-confirmed/batch`
  (`RechargeAutomationApiService.kt:141-144`; on success navigates to `onCollectCommission`,
  `RechargeAutomationInProgressScreen.kt:124-129`). Error cards each retry differently: wallet-balance
  and plan-required cards gate a checkbox ("Yes, I have recharged"/"...selected a plan") that, after
  a 1s delay, re-triggers `triggerRenewalAndPoll` (`:655-662,721-729`); customer-suspended offers
  "Recharge on this portal" (`retrySuspendedRenewal`, passes `allowSuspendedRenewal=true`) or
  "Recharge on other portal" (exits to the portal-change flow, `:300-328`); customer-not-found offers
  only "Change portal" (`:284-298`); system error only dismisses (`:369-382`). Close (X) is disabled
  while in progress — `BackHandler(enabled = !canClose)` also swallows system back
  (`:219-220`).
- **Defaults and ranges:** poll cadence 5000 ms, 24 attempts (`AgenticViewModel.kt:199-200`).
- **Messages:** `recharge.agentic.progress.error.wallet.title` "Insufficient ISP wallet balance"
  (`recharge_labels_v1.0_hi_en.json:474`); `...error.system.body` "Please wait, once the issue is
  resolved, the recharge will be done and your earnings will be credited" (`:466`) — states a future
  system action; `...error.suspended.help` explains the customer is suspended but either portal still
  works (`:422`).
- **Failure and status screens; polling:** stops on `Success`, any `Failed`, or `TimedOut`
  (`AgenticViewModel.kt:228-236`); `TimedOut` is shown as the generic `ERROR_SYSTEM` card, visually
  identical to a real system error (`RechargeAutomationInProgressScreen.kt:197-199`).
- **Ends as:** action: CSP app: run automation on a connection

### Interface: CSP app — ISP Recharge Automation, standalone Error screen (orphaned)
- **Reached from:** nowhere. `RechargeAutomationErrorScreen` + its `ticketId`-keyed ViewModel
  (`RechargeAutomationErrorViewModel.kt:16-23`) exist but have no NavGraph route and no caller
  anywhere in the repo (only self-reference in their own file). The error states it would show
  (`GET isp/api/v1/renewal/ticket/{ticketId}`, `RechargeAutomationApiService.kt:103-106`) are instead
  shown inline by the Progress screen above via a different endpoint
  (`GET api/es-recharge/candidate/{executionCandidateId}`, `:133-136`).
- **Shows, and what decides it:** n/a — unreachable.
- **Actions / Defaults / Messages / Failure:** n/a — unreachable.
- **Ends as:** not design-level: unreachable (no route, no caller)

### Interface: CSP app — Install drilldown, Recharge Proof status banner + claim CTA (Ticket 3A)
- **Reached from:** the INSTALL-family task drilldown, once the task's `verification_status` is
  `PENDING` or the CSP's recharge proof is `CONFIRMED` (`InstallDrilldownContent.kt:250-251,316-317`,
  gates independent of the legacy `InstallState`). This is the CSP claiming its own commission for
  having the customer's connection ISP-renewed, not the customer's own recharge screen.
- **Shows, and what decides it:** a 4-colour banner selected by `task.rechargeProof?.state`
  (`InstallStateBanner.kt:226-245,487-554`): no proof yet → positive "₹{amount} ready to claim"
  (`proof.banner.not_submitted.title`, `home_labels_hi_en.json:1982`) with track-specific subtitle
  ("Add photo of 3-month ISP renewal" for DOMINANCE vs 1-month for BAU, `:1990-1997`);
  `UNDER_REVIEW` → info "Proof is being verified · Result within 48 hours" (`:1974-1980`); `REJECTED`
  → negative, with three distinct reasons: generic rejection + server reason text
  (`proof.banner.rejected.reason_prefix`, `:1970`), `DURATION_SHORT` (amber, track-specific title,
  `InstallStateBanner.kt:492-508`), and `ALREADY_CLAIMED` (`:510-516`); `CONFIRMED` → positive
  "₹{amount} has been added to your wallet · Proof approved" (`:1998-2006`). A 48-hour
  `verification_window_end` silently hides the claim CTA with no message once passed
  (`InstallDrilldownContent.kt:247,252-260`, cites PRD R8/T7).
- **Actions:** CTA bar shows exactly one button, which owns the slot ahead of the normal install CTA
  (`:313-317,636-656`): `CONFIRMED` → "View Earnings" (`proof.cta.view_earnings`,
  `home_labels_hi_en.json:2010`) → `onViewWallet()` → (per `TaskDrilldownScreen.kt:977-984`) opens the
  Wallet graph. `null` state → "Claim ₹{amount}" (`proof.cta.claim`, `:2018`) → opens
  `ProofEducationSheet` (below). `REJECTED` → "Resend Photo" (`proof.cta.resubmit`,
  `home_labels_hi_en.json:2026`) → opens the photo picker directly, skipping the education sheet
  (`TaskDrilldownScreen.kt:977-984`). The proof photo itself,
  once submitted, is tappable to a fullscreen viewer (`ProofFullscreenViewer`, not opened — outside
  candidate set) (`:985-987,1605-1610`).
- **Defaults and ranges:** verification track (`DOMINANCE` = 3-month ISP renewal required,
  `BAU` = 1-month) read from `task.verificationTrack`, default `"DOMINANCE"` when absent
  (`TaskDrilldownScreen.kt:1519`).
- **Messages:** see above; every proof-state message states what the system has done/decided
  ("Proof approved", "added to your wallet", "Proof rejected").
- **Failure and status screens; polling:** no client polling — proof state changes only arrive on
  the next feed refresh; `UNDER_REVIEW` names a 48-hour SLA but nothing in this code counts it down.
- **Ends as:** action: CSP app: send ISP renewal proof

### Interface: CSP app — Install drilldown, Proof Education sheet
- **Reached from:** "Claim ₹{amount}" CTA above (`TaskDrilldownScreen.kt:977-984,1517-1530`).
- **Shows, and what decides it:** green ₹ illustration; title "₹{amount} क्लेम करने के लिए ISP
  रिन्यूअल का फ़ोटो प्रूफ़ भेजें" / falls back to a no-amount variant when `commissionDisplay` is
  empty (`ProofEducationSheet.kt:92-101`); body text differs for DOMINANCE vs BAU track
  (`:106-115`); a mock receipt card showing plan-expiry date (from `task.planExpiryDate`, or
  `now()+3 months` if absent, `:143-151`), duration ("90 days"/"30 days" by track, `:154`), and the
  ISP identifier type/value (PPPoE/MAC/Static IP, `:137-159`).
- **Actions:** "Send Photo" CTA (`proof.cta.send_proof`, `home_labels_hi_en.json`) → `onProceed` →
  opens the photo-source picker sheet (`TaskDrilldownScreen.kt:1525-1528`). Dismissible via
  `onDismissRequest` (standard `ModalBottomSheet`, no guard).
- **Defaults and ranges:** fallback plan-expiry = today + 3 months when the server sends none
  (`ProofEducationSheet.kt:146-147`).
- **Messages:** footer "वेरिफ़िकेशन होते ही ₹{amount} आपके वॉलेट में जुड़ जाएँगे" — a stated future
  system action (`ProofEducationSheet.kt:92-96,175-186`, text confirmed in `home_labels_hi_en.json`
  under `proof.education.footer`).
- **Failure and status screens; polling:** none on this screen.
- **Ends as:** action: CSP app: send ISP renewal proof

### Interface: CSP app — Install drilldown, photo capture → submit (picker/camera/preview, hosted by TaskDrilldownScreen)
- **Reached from:** Proof Education sheet's "Send Photo" (first submission) or the status banner's
  "Resend Photo" (rejected) (`TaskDrilldownScreen.kt:977-984,1525-1601`). The picker/camera/preview
  composables themselves (`ProofPickerSheet`, `ProofCameraScreen`, `ProofPreviewScreen`,
  `ProofFullscreenViewer`) live outside this candidate file and were not opened; only the wiring in
  `TaskDrilldownScreen.kt` is reported here.
- **Shows, and what decides it:** the preview step shows every captured photo plus
  `uploadError`/`isUploading` state fed from the ViewModel (`TaskDrilldownScreen.kt:1572-1603`).
- **Actions:** camera photo → appended to `proofBatch`, advances to preview (`:1551-1570`); gallery
  pick launches `proofGalleryLauncher` (`:1538-1541,1558-1561`); preview "Remove"/"Add another"/
  "Retake" mutate the local batch (`:1584-1598`); "Submit" is debounced while a submit is already in
  flight (`isUploading`, `:1599-1601`) and calls `onProofSubmit(candidateId, photoUris)` →
  `HomeViewModel.submitRechargeProof` (`AppNavGraph.kt:504-505`, `HomeViewModel.kt:6482-6525`): each
  photo is uploaded individually with a 120-second timeout via `installationRepository
  .uploadProofPhoto`, then all S3 URLs are posted in one call to `POST
  install/candidates/{candidateId}/recharge-proof` (`InstallationApiService.kt:417-418`); on success
  the task is optimistically morphed to `rechargeProof.state=UNDER_REVIEW` client-side
  (`HomeViewModel.kt:6506-6516`) — the server is not re-polled.
- **Defaults and ranges:** 120 000 ms per-photo upload timeout (`HomeViewModel.kt:6493`).
- **Messages:** on upload failure, `_proofSubmitError` carries the raw exception message or "Upload
  failed" (`HomeViewModel.kt:6518-6520`) — not a label-file key, shown as-is in the preview screen.
- **Failure and status screens; polling:** a per-photo timeout aborts the whole submission with no
  partial-success path (`HomeViewModel.kt:6488-6501`); no automatic retry.
- **Ends as:** action: CSP app: send ISP renewal proof

### Interface: CSP app — Install wizard, Customer Details (S11) → "Create ISP Account"
- **Reached from:** install wizard step S11, after the Aadhaar capture step
  (`CustomerDetailsScreen.kt:68-86`).
- **Shows, and what decides it:** customer name (param, fallback "कस्टमर"/"Customer"), mobile from
  `vm.customerMobile` (hidden if blank), address via shared `streetHomeAddress()` helper (hidden if
  blank; mock builds substitute a literal), and a hard-coded "100 Mbps" speed line not read from any
  server field (`CustomerDetailsScreen.kt:139-218`).
- **Actions:** "ISP अकाउंट बनायें" / "Create ISP Account" primary CTA → `onNext` directly
  (`:302-311`). A comment records that until 2026-08-18 this CTA first opened a PayG-education audio
  overlay (`IspRechargeAudioScreen`, commented out at `:75-78,315-337`); that screen is parked but
  still exists untouched in its own file (not opened — outside candidate set) and the wizard route
  behind it (`s15`) is a pass-through that auto-advances without drawing anything.
- **Defaults and ranges:** none tied to recharge/ISP beyond the literal "100 Mbps" text.
- **Messages:** CTA text itself describes the action about to happen, not a completed one.
- **Failure and status screens; polling:** none on this screen.
- **Ends as:** not design-level: an install wizard step owned by address-to-install

### Interface: CSP app — Home, Earnings chip drilldown, Recharge section
- **Reached from:** Assurance-strip "earnings" chip tap on Home (`HomeScreen.kt:757-819`).
- **Shows, and what decides it:** a collapsible "Recharge" card inside the larger Earnings sheet
  (other sections — Installation, Bonus, CI support, Pickup, Carry fee — belong to other
  workflows and are not detailed here, `EarningsDrilldown.kt:239-301`). Total from
  `rechargeTotalDisplay(data)`; body prefers a backend-composed formula string
  (`data.rechargeFormulaDisplay`) else a client-built "count × rate = total" sentence
  (`earnings.recharge.detail`); a "how you earn" line keyed off `ratePerRechargeDisplay`
  (`EarningsDrilldown.kt:607-654`); a "latest entry" preview with a highlighted state when this
  section was the one with a new entry (`:655-667`).
- **Actions:** "View all" on the latest-entry preview → `onViewTransactions("recharge")` →
  (`HomeScreen.kt:776-786`) navigates to `wallet_ledger?filter=recharge` — the comment at
  `EarningsDrilldown.kt:229-238` records the full section→ledger-filter map (installation→
  installation, recharge→recharge, bonus→bonus, ci_support→corrections, pickup→recovery,
  carry_fee→penalty).
- **Defaults and ranges:** the Recharge card auto-expands only when `"recharge"` is in the chip's
  `initialExpandedSections` (server `is_new_entry` signal, `EarningsDrilldown.kt:121-123`).
- **Messages:** `earnings.recharge.title`; `earnings.row.recharge` count on the summary card
  (`EarningsDrilldown.kt:426,440-443`).
- **Failure and status screens; polling:** none — static once the chip's data has loaded.
- **Ends as:** action: CSP app: view ISP renewal payouts in the wallet

### Interface: CSP app — Wallet Ledger, Recharge filter
- **Reached from:** the Earnings-drilldown cross-link above, or the ledger's own filter bar
  (`WalletLedgerScreen.kt:83-94,135-153`).
- **Shows, and what decides it:** filter chip list includes value `"recharge"` labelled via key
  `ledger.filter.payout`, whose actual English text is **"Recharge"** (not "Payout" — the key name
  and the rendered word differ, `WalletLedgerScreen.kt:137`, text confirmed at
  `wallet_labels_v1.2_hi_en.json:798-800`). Selecting it lists only recharge-commission ledger
  entries, paginated by month (`:261-388`).
- **Actions:** entry row tap expands in place (no navigation) except TDS/TCS-deduction rows, which
  link to a separate TDS drilldown (`:332-365`) — unrelated to recharge.
- **Defaults and ranges:** initial filter can arrive via nav arg `initialFilter` from the Earnings
  deep link above (`:73,85-89`).
- **Messages:** `ledger.screen.title` "All Transactions" (`wallet_labels_v1.2_hi_en.json:194-196`).
- **Failure and status screens; polling:** `LedgerSummaryUiState.Error` shows a generic retry CTA
  (`:178-199`); no polling.
- **Ends as:** action: CSP app: view ISP renewal payouts in the wallet

### Interface: CSP app — Home/Assurance debug scenario pickers (QA tools, not production)
- **Reached from:** `BuildConfig.DEBUG`-gated bug icons on Home and the Assurance strip
  (`HomeScreen.kt:444-446,489-491`) → `HomeDebugScreen` / `AssuranceDebugScreen`.
- **Shows, and what decides it:** `HomeDebugScreen` has filter chips that swap the whole feed to a
  named scenario, including every proof/verification state this workflow uses
  (`VERIFICATION_PENDING`, `..._UNDER_REVIEW`, four `..._REJECTED_*` variants,
  `HomeDebugScreen.kt:199-206`) and an install-payment-checklist "Recharge (J4N)" variant
  (`PAY_CHECKLIST_RECHARGE`, `:219`). `AssuranceDebugScreen` has a "Recharge Pending" connections
  scenario and a "New recharge collected (earnings +)" synthetic event
  (`AssuranceDebugScreen.kt:49,70,195,267`).
- **Actions:** chip selection swaps a local mock-feed flag; no network calls.
- **Defaults and ranges:** n/a (dev tool).
- **Messages:** dev-facing chip labels only, not user-facing.
- **Failure and status screens; polling:** n/a.
- **Ends as:** not design-level: debug builds only

## Not this workflow
- `CallLogFeatureFlag.kt`, `ExitFeatureFlag.kt`, `ExitFeatureFlagModule.kt`, `IvrFeatureFlag.kt`,
  `SwapFeatureFlag.kt`, `SwapFeatureFlagModule.kt` — call-log permission ask, exit/FPV, IVR, and
  NetBox-swap remote-config gates; none touch recharge or ISP renewal.
- `docs/features/home-shell/home_labels_hi_en.json`, `docs/features/assurance-strip/
  assurance_strip_labels_v1.0_hi_en.json`, `docs/features/netbox-module/netbox_labels_v1.2_hi_en.json`
  — doc-tree copies. `WiomLabels` loads every `*_hi_en.json` only from the packaged
  `context.assets.list("")` (`WiomLabels.kt:49-52`), i.e. `app/src/main/assets/` only; these
  `docs/features/` copies are not app assets and are not loaded. Confirmed stale rather than merely
  unread: label keys used by this workflow's screens (`proof.*`) exist only in the real
  `app/src/main/assets/home_labels_hi_en.json`.
- `app/src/main/assets/netbox_labels_v1.2_hi_en.json` — NetBox device custody/swap labels; only
  seed overlap is generic "wallet"/"payout"/"claim" words, no recharge/ISP-renewal content.
- `BonusAssuranceDrilldownScreen.kt` — quality-tier bonus-rate/eligibility screen (Compensation OS
  tier rates); only touches "recharge" in a comment about a deprecated flat-rate projection that is
  no longer rendered (`:62-68`).
- `CtPageName.kt` — not a screen; a CleverTap push-routing enum. Its `RECHARGE_CUSTOMER_LIST` and
  `WALLET_HOME` values are already covered under the Home entry-points row; its
  `BELIEF_BREAK_RECHARGE_300` value is logged as "not yet implemented; staying on HOME"
  (`HomeViewModel.kt:3547-3553`).

## Not read
- `ProofPickerSheet`, `ProofCameraScreen`, `ProofPreviewScreen`, `ProofFullscreenViewer`,
  `IspRechargeAudioScreen` — referenced from `TaskDrilldownScreen.kt` / `CustomerDetailsScreen.kt`
  but defined in files outside this candidate set; only the call-site wiring is reported above.
- `wallet_labels_v1.2_hi_en.json`, `assurance_strip_labels_v1.0_hi_en.json`,
  `home_labels_hi_en.json`, `recharge_labels_v1.0_hi_en.json` — each 500–2700 lines; read by
  targeted key lookup (every key cited above is quoted from the file, with line number) rather than
  top-to-bottom, since these are flat key→{hi,en} maps with no control flow to miss.

## Experiment arms / remote config
- `renewal_flow_type` (server field on `/home` feed, not a device-local remote-config flag) —
  values `STANDARD_FLOW` (default, `HomeApiService.kt:911`) vs `AUTO_RECHARGE_FLOW`. Decides
  whether every recharge entry point (batch card, chip row, banner, CT push) opens the manual
  `RECHARGE_GRAPH` or the agentic `RECHARGE_AUTOMATION_GRAPH` (`HomeScreen.kt:628-632,732-736,
  1065-1069`, `HomeViewModel.kt:6178`).
- No Firebase Remote Config flag in this candidate set gates any recharge/ISP-renewal screen —
  the six feature-flag files in this batch (call-log, exit, IVR, swap) are all unrelated (see
  "Not this workflow").
