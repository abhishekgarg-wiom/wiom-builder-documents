# Interface reading: customer-app (recharge-to-isp-renewal)

Source: `customer-app` candidates list at
`/Users/dmw/Claude/wiom-builder-documents/context/_maintainer/runs/2026-10-09-skill-evolution/interfaces/parts/recharge-to-isp-renewal-customer-app.md`.
Code read from `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/CustomerApp-KOTLIN/`.

The workflow starts "from the first plan the install creates", so the booking-side screens that
pick the customer's very first recharge (G/H chat flow, F variant, J4N/J4R pay-at-install) are
in scope alongside the renewal-module screens.

## Rows

### Interface: Customer app — First recharge plan list (chat "chooseFirstRecharge"/"confirmFirstRecharge")
- **Reached from:** Chat action `chooseFirstRecharge` (no pre-selection) or `confirmFirstRecharge`
  (pre-selected plan passed as `preSelectedPlanId`) — both open `BookingRoute.FirstRechargeSelection`
  from `ChatNavGraph.kt:543,547`. Only reachable on the G/H booking-flow variants, which skip payment
  and go straight to SSID selection after OTP, so the first recharge is chosen later via chat
  (`Experiments.kt:43,136`: `isDirectToSsidFlow`). G/H are **not** in the live assignable arm set any
  more (`Experiments.kt:382-406` lists only I3/J3/J4N/J4R/J4/J5N/J5R/J5), so this chat action is only
  reachable for a customer whose booking already carries a stored G/H `groupName` from before that
  cutover.
  Screen file: `feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargeSelectionScreen.kt`.
- **Shows, and what decides it:** Title `s.planSelectionTitleF`. One radio card per plan from
  `uiState.plans`, loaded by `viewModel.fetchPlans()` (polygon API, same source as variant F) —
  `BookingNavGraph.kt:5185`. Each card: `plan.durationLabel(s)` / `plan.durationDescription(s)`;
  selecting a card reveals a price pill `"₹${plan.price}"` only when `plan.price > 0`
  (`FirstRechargeSelectionScreen.kt:106-240`). `isConfirmFlow = preSelectedPlanId.isNotEmpty()` decides
  which analytics event fires on select/pay, not what is drawn.
- **Actions:** Tap a card → `onSelect` → if `isConfirmFlow` tracks `trackConfirmFirstPlanSelected`
  else `trackFirstPlanSelected`, then sets `selectedPlanId` (`:141-154`). Tap the revealed price pill
  → `onPayClick` → if NOT `isConfirmFlow` tracks `trackFirstPlanPayClicked`
  (`BookingViewModel.kt:3257`), then calls `onPlanConfirmed(plan)` (`:155-166`). Back arrow → `onBack`.
- **Defaults and ranges:** `selectedPlanId` pre-seeded from `preSelectedPlanId` when opened via
  `confirmFirstRecharge` (`:76-80`); otherwise nothing pre-selected.
- **Messages:** `s.noPlanAvailable` when `uiState.plans` is empty (`:117-126`, no further text seen
  in this file — string lives in `LocalBookingStrings`, not opened).
- **Failure and status screens; polling:** `uiState.isPlansLoading` draws a `CircularProgressIndicator`
  (`:107-116`); no retry button on an empty/failed catalog — only the empty-state text. No polling.
- **Ends as:** not design-level: a booking or install screen for choosing or paying the first plan before or at install; the first plan reaches this workflow from address-to-install (core §8)

### Interface: Customer app — First-recharge billing summary ("confirmFirstRechargePage_h")
- **Reached from:** `confirmFirstRecharge` chat action, after a plan is picked on the H-variant plan
  list above (per the Figma node `428-17059` comment). Screen file:
  `feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargePaymentSummaryScreen.kt`.
- **Shows, and what decides it:** Plan row `s.firstRechargePlanRowLabel(planDays)` → `"₹$planAmount"`;
  security-deposit row `s.firstRechargeSdLabel` → `"₹$sdAmount"` with refund note
  `s.firstRechargeSdRefundNote(sdAmount)`; total row `s.firstRechargeTotalLabel` →
  `"₹$totalAmount"` where `totalAmount = planAmount + sdAmount` (`:39-146`). All three amounts are
  parameters handed in by the caller, not fetched here.
- **Actions:** Bottom CTA `s.firstRechargePayCta(totalAmount)` → `onPay()` (`:65-69`), which the
  comment says "opens the SD payment screen with paymentKey = \"bookingWithSDPayment\"" — the nav
  wiring for that call site was not opened in this pass.
- **Defaults and ranges:** None; all figures are caller-supplied.
- **Messages (`BookingStrings.kt`):** `firstRechargeBillSummaryTitle` "बिल का विवरण"/"Bill summary"
  (`:744,1035`); `firstRechargePlanRowLabel` "$days दिन का रिचार्ज"/"$days day recharge"
  (`:746,1037`); `firstRechargeSdLabel` "नेट बॉक्स की सिक्योरिटी"/"Net Box security deposit"
  (`:747,1038`); `firstRechargeSdRefundNote` "नेट बॉक्स वापस करने पर ₹$amount पूरे वापस मिल जाएंगे"/
  "₹$amount fully refunded when net box is returned" (`:748,1039`) — states what will happen, not yet
  done; `firstRechargeTotalLabel` "कुल देय"/"Total due" (`:749,1040`); `firstRechargePayCta`
  "भुगतान करें (₹$total)"/"Pay (₹$total)" (`:750,1041`).
- **Failure and status screens; polling:** A `WiomLoader()` overlay is always composed
  (`:49,145-146`) but nothing in this file shows it conditionally — it is presumably driven by a
  global loader singleton, not screen state. No failure text in this file.
- **Ends as:** not design-level: a booking or install screen for choosing or paying the first plan before or at install; the first plan reaches this workflow from address-to-install (core §8)

### Interface: Customer app — First-recharge summary / "save recharge option" (H variant)
- **Reached from:** Same `confirmFirstRecharge` / `chooseFirstRecharge` chat flow; this is the
  billing-style summary whose CTA **saves** the chosen plan rather than paying for it immediately
  (Figma node `428-17178`, "बिल का विवरण"). Screen file:
  `feature/booking/src/main/java/com/wiom/feature/booking/ui/FirstRechargeSummaryScreen.kt`; backed
  by `FirstRechargeSummaryViewModel.kt`.
- **Shows, and what decides it:** Same three rows as the payment-summary screen above (plan,
  security deposit + refund note, total) built from caller-supplied `planAmount`/`sdAmount`/`planDays`
  (`:44-176`). `uiState.error`, when non-null, renders above the CTA in `NegativeText`
  (`:80-88`).
- **Actions:** CTA `s.firstRechargeSummaryCta` → `viewModel.saveFirstRechargePlan(planId, planAmount,
  sdAmount, planDays)` (`FirstRechargeSummaryScreen.kt:90-101`). The ViewModel tracks
  `Events.CHOOSE_PLAN_SAVE_CLICKED` and a generic `Events.CLICK` (`FirstRechargeSummaryViewModel.kt:44-66`),
  then calls `repository.saveFirstRechargePlan(...)` →
  `PATCH booking/group-plan` (`BookingApiService.kt:181-184`, via `BookingRepository.kt:1121-1141`,
  `SaveFirstRechargePlanRequest`). On success `uiState.isSaved = true`, which the screen immediately
  consumes to call `onSaved()` and pop back to chat (`FirstRechargeSummaryScreen.kt:56-60`).
- **Defaults and ranges:** `language` defaults to `sessionManager.language` ("hi")
  (`FirstRechargeSummaryViewModel.kt:35`).
- **Messages:** `firstRechargeSummaryTotalLabel` "नेट सेटअप के समय देना हैं"/"To pay at net setup"
  (`RenewalStrings` sibling file `BookingStrings.kt:751,1042`); `firstRechargeSummaryCta`
  "रिचार्ज का विकल्प सेव करें"/"Save recharge option" (`:752,1043`). On failure `uiState.error` shows
  the raw exception message (`FirstRechargeSummaryViewModel.kt:77-80`) — no fixed copy.
- **Failure and status screens; polling:** CTA is disabled while `uiState.isLoading`
  (`FirstRechargeSummaryScreen.kt:93`); a failed save leaves the error text up and the button
  re-enabled for retry (no auto-retry, no polling).
- **Ends as:** not design-level: a booking or install screen for choosing or paying the first plan before or at install; the first plan reaches this workflow from address-to-install (core §8)

### Interface: Customer app — Variant F first-recharge plan selection (post-OTP)
- **Reached from:** `CostBreakdownScreenModel.PostOtpPlanScreen.PlanSelection`, reached only when the
  booking's settled arm is variant **F** (`BookingNavGraph.kt:2738-2739`, `CostBreakdownScreenModel.kt:36`).
  **Not reachable in the current build**: `Experiments.Configs.COST_BREAKDOWN_FLOW`'s
  `allowedVariantKeys` lists only I3/J3/J4(N/R)/J5(N/R) (`Experiments.kt:382-406`); F is not folded
  onto a live arm by `RETIRED_ARM_FOLD` either (`Experiments.kt:589-593`), so no assignment source can
  hand a customer this arm any more. The route (`BookingRoute.PlanSelectionF`) and its own TODO comment
  confirm it: "Gate this screen behind booking-flow variant F (not yet in Experiments.kt)"
  (`PlanSelectionScreenF.kt:53-56`). Screen file:
  `feature/booking/src/main/java/com/wiom/feature/booking/ui/PlanSelectionScreenF.kt`.
- **Shows, and what decides it:** Same radio-card list shape as the chat first-recharge screen above,
  from `viewModel.fetchPlans()` (`:64-141`); no pre-selection logic (always starts with nothing
  selected, `:66`).
- **Actions:** Tap card → `trackFirstPlanSelected` + select (`:125-131`); tap revealed price pill →
  `trackPayBookingFeeClickedPlanF` + `onPlanConfirmed(plan)` → nav graph calls
  `viewModel.onPlanSelectedF(plan)` then navigates to `BookingRoute.PaymentMethod(amount = plan.price)`
  (`BookingNavGraph.kt:5163-5171`).
- **Defaults and ranges:** None.
- **Messages:** Same `s.noPlanAvailable` empty-state text as the chat variant (string not opened).
- **Failure and status screens; polling:** Loading spinner while `uiState.isPlansLoading`; no retry
  affordance shown.
- **Ends as:** not design-level: unreachable (variant F is assigned to no booking today)

### Interface: Customer app — Booking offers page ("Naveen offer", J4N)
- **Reached from:** The native OFFERS page the J4N pay-at-install arm shows between the SDUI cost
  page and checkout, in place of `sdui_j2_payment`
  (`usesBookingOffersScreen`/`BookingRoute.BookingOffers`, wired at `BookingNavGraph.kt:5773-5780`).
  Skipped straight to checkout when the campaign grants this customer no offer
  (`OfferCards.kt:73-76`). Screen file:
  `feature/booking/src/main/java/com/wiom/feature/booking/ui/offers/BookingOffersScreen.kt`;
  analytics-only `OffersViewModel.kt`; card data built by
  `feature/booking/src/main/java/com/wiom/feature/booking/ui/offers/OfferCards.kt`.
- **Shows, and what decides it:** ONE hero offer card — the campaign's longest rewarded recharge,
  picked by `OfferCards.build` ranking `freeDays` first then `paidDays`
  (`OfferCards.kt:50-83,103-122`) against the live campaign (`offer/offers/visible`, resolved by the
  host before the page opens) and the location's plan catalog. Card shows `s.days(offer.freeDays)` +
  `s.freeLabel`, pill `s.heroTag`, and terms strip `s.heroTerms(paidDays, totalDays, price)`
  (`BookingOffersScreen.kt:356-445`, `OffersStrings.kt:106-135`). Green note under it:
  `s.noteTitle`/`s.noteSubtitle` (`BookingOffersScreen.kt:326-330`). Sticky CTA quotes
  `bookingFee` (resolveV4's fee) via `s.cta(bookingFee)` (`:166-184,278-293`).
- **Actions:** Sticky CTA → `onCta`: host persists `saveJourneyPayableAmount(bookingFee)` and
  `saveJourneyOffer(eligible, applied, offerId)`, fires the funnel's `pay_booking_fee_clicked`-style
  event, then re-requests location and settles to checkout (`BookingNavGraph.kt:3271-3302`). Back
  arrow → `viewModel.onBackClicked()` (tracks `Events.BOOKING_OFFERS_BACK_CLICKED`) then `onBack()`
  (`BookingOffersScreen.kt:176-179`, `OffersViewModel.kt:76-78`). Retry CTA (see failure state below)
  → `onHandOffRetry` → re-runs the location request only; the offer lookup is not re-run
  (`BookingNavGraph.kt:3264-3270`).
- **Defaults and ranges:** None app-side; every figure is a live value from the campaign/catalog
  (doc comment "EVERY FIGURE IS LIVE", `BookingOffersScreen.kt:100-102`).
- **Messages:** `title` "हाँ! ऑफर चालू है 🎉"/"Yes, there's an offer on 🎉" (`OffersStrings.kt:58`);
  `noteTitle` "नेट लगने वाले दिन ऑफर अपने आप लगेगा"/"Applies on its own the day your net is installed"
  — states what the system will do (`:90-92`); `handOffFailedTitle`/`handOffFailedSubtitle`
  "आगे नहीं बढ़ पाए" / "आपकी लोकेशन नहीं मिली, इसलिए पेमेंट नहीं खुल पाया।" (`:190-200`).
- **Failure and status screens; polling:** `isLoading` → whole-page shimmer, heading included
  (`BookingOffersScreen.kt:104-114,461-484`). `handOffFailed` (the location fix the hand-off needed
  was refused/never arrived) → `HandOffFailedBody()` replaces the offer content and the sticky CTA
  becomes a retry button (`:269-293,511-527`). No polling.
- **Ends as:** not design-level: a booking or install screen for choosing or paying the first plan before or at install; the first plan reaches this workflow from address-to-install (core §8)

### Interface: Customer app — Recharge price list ("रिचार्ज इतने का होता है", J4R)
- **Reached from:** J4R's cost step, straight after edu2 and before checkout, in place of
  `sdui_j2_plans` (`usesPlanListScreen`, wired at `BookingNavGraph.kt:3665`). Read-only "info mode" of
  the recharge sheet — nothing is selected or recorded here; the actual first recharge for J4R is
  picked later via chat's separate `RechargeOptionsScreen` (not a seed-matched candidate, not opened
  in this pass). Screen file:
  `feature/booking/src/main/java/com/wiom/feature/booking/ui/plans/PlanListScreen.kt`.
- **Shows, and what decides it:** Rows from `plans` (location catalog, capped at
  `J2SduiStateMapper.MAX_PLANS`), one at a time openable; each row's day label chip and offer chip
  come from `J2SduiStateMapper` (shared with the `sdui_j2_plans`/`sdui_j2_payment` templates) and the
  live `offer` (`PlanListScreen.kt:107-230,243-336`). Opening the 28-day row additionally reveals a
  4-column companies comparison grid (`:259,372-399`).
- **Actions:** Tap a shut row → opens it, calls `onPlanRevealed(plan)` only on opening (not on
  shutting) → host fires `Events.PLAN_REVEAL_PRICE_CLICKED` plus a per-duration event
  (`BookingNavGraph.kt:3670-3691`). Footer CTA `s.cta` ("खर्चा कितना होगा?"/"What will it cost me?",
  `PlanListStrings.kt:37-41`) → settles on a **fresh** location fix, calls
  `settleJ2PayPlanAndServiceability(recordPlanInfo = false)` (nothing is recorded — this page picks
  no plan) and navigates to `BookingRoute.PaymentMethod(amount = bookingFee)` on success, or an
  unserviceable-at-pay-CTA route on failure (`BookingNavGraph.kt:3618-3653`).
- **Defaults and ranges:** Row list capped at `J2SduiStateMapper.MAX_PLANS` (constant not opened in
  this pass).
- **Messages:** `title` "रिचार्ज इतने का होता है"/"This is what a recharge costs"; `subtitle`
  "जितने दिन का चाहें, उतने का ही।"/"Pay for as many days as you want."; `loadFailed`
  "कुछ गड़बड़ हो गई, दोबारा कोशिश करें"/"Something went wrong, please try again"
  (`PlanListStrings.kt:28-49`).
- **Failure and status screens; polling:** `isLoading` → whole-page shimmer including title/subtitle
  (`PlanListScreen.kt:144-145,412-440`). A denied/unavailable location fix on the CTA leaves the
  customer on the page with `introStringsForPlans.locationUnavailableRetry` and no auto-retry
  (`BookingNavGraph.kt:3647-3653`). No polling.
- **Ends as:** not design-level: a booking or install screen for choosing or paying the first plan before or at install; the first plan reaches this workflow from address-to-install (core §8)

### Interface: Customer app — Plans (recommended recharge list, renewal)
- **Reached from:** Manage's recharge/renewal paths and `RenewalRoute.PlansScreen()` navigations —
  coupons-page "redeem" when `MigrationEligibility.NOT_ELIGIBLE` (`RenewalNavGraph.kt:548-550`); chat
  CTAs `openPlanPage`/`plansPage` when the customer is NOT migration-eligible and has no live VIP/offer
  branch (`ChatViewModel.kt:2060-2082`, `ChatNavGraph.kt:644-653`); VIP interstitial's CTA
  (`RenewalNavGraph.kt:1213`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PlansScreen.kt`; backed by
  `PlansViewModel.kt`.
- **Shows, and what decides it:** `uiState.plans` — `renewalDataStore.data.value.recommendedPlans`
  (normal) or, when `route.fromMigration`, `renewalRepository.getPayGPlans()`
  (`PlansViewModel.kt:78-104,185-201`). Each `PlanCard` shows `plan.displayValidity`/
  `displayValiditySubtext` and, selected, a price pill: plain `plan.displayPrice()`, or — when a
  `MIGRATION_REWARD` coupon covers this plan (`migrationRewardPlanIds.contains(plan.id)`) — the
  pre-coupon `onlinePayableAmount` struck through next to the coupon's `discountedAmount`
  (`PlansScreen.kt:141-376`).
- **Actions:** Tap a card → `viewModel.selectPlan(plan.id)`, tracks `Events.PLAN_REVEAL_PRICE_CLICKED`
  (`:111-136`). Tap the revealed price pill → `onProceed(discountedPrice)` → host tracks
  `Events.PLAN_SELECTED` and navigates to `RenewalRoute.BillSummary(planId, fromMigration, fromOffer)`
  (`RenewalNavGraph.kt:599-637`).
- **Defaults and ranges:** A one-time nudge scroll (80f forward/back twice) plays on first load, gated
  by `shouldShowPlanScroll()` — remote config `PLAN_SCROLL_MAX_SHOWS` (default 2,
  `AppRemoteConfig.kt:10`, parsed `RemoteConfigManager.kt:90`) capping how many sessions see it,
  tracked per-install in `sessionManager.planScrollShownCount` (`PlansViewModel.kt:65-73`,
  `PlansScreen.kt:74-83`).
- **Messages:** Title `strings.plansTitle` (hidden when `fromMigration`, replaced by
  `migStrings.plansMigrationTitle`, `PlansScreen.kt:91-104`); coupon tag
  `migStrings.plansCouponAppliedTag` on a discounted card (`:351`).
- **Failure and status screens; polling:** No empty/error state drawn in this file itself — an empty
  `uiState.plans` simply renders an empty `LazyColumn`. No polling.
- **Ends as:** action: Customer app: open plans

### Interface: Customer app — Offer picker ("अपना रिचार्ज चुनें", renewal recharge with a live campaign)
- **Reached from:** The chat `plansPage` CTA, the chat sticky banner's recharge CTA, and the
  `planpage` deeplink, all passing `fromOffer = true` when
  `RenewalData.visibleOffer` resolved — twinned with `PlansScreen` above, same route
  (`RenewalRoute.PlansScreen(fromOffer = true)`), different screen chosen by
  `uiState.fromOffer` (`RenewalNavGraph.kt:564-637`). NOT reached from the coupons page's own
  "redeem" (that keeps the plain list, since the customer there is spending a coupon, not chasing a
  campaign) — `CouponsScreen` has its own `onSeeOfferPlans` wired to this same route separately
  (`RenewalNavGraph.kt:552-560`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/OfferPlansScreen.kt`; shares
  `PlansViewModel.kt`.
- **Shows, and what decides it:** One row per `uiState.plans`, each shut until tapped. Shut: duration
  label + an "ऑफर" chip (shines, `.shine()`) when `uiState.offerFreeDays[plan.id] > 0`, the longest
  rewarded plan badged "best" via `uiState.bestOfferPlanId`
  (`OfferPlansScreen.kt:126-400`, `PlansViewModel.kt:107-126`). Open: price + an `OfferRewardStrip`
  animating `paidDays → totalDays` (strike-through then pop) + a select button
  (`OfferPlansScreen.kt:402-528`).
- **Actions:** Tap shut row → `viewModel.toggleOfferPlan(plan.id)`; only an OPENING fires
  `Events.PLAN_REVEAL_PRICE_CLICKED` (`PlansViewModel.kt:128-143`, `OfferPlansScreen.kt:175-191`). Tap
  select button on the open row → `onPlanSelected(plan)` → host opens
  `RenewalRoute.BillSummary(planId, fromOffer = true)` quoting the plan's own price (coupons never
  apply on this rail) (`RenewalNavGraph.kt:599-628`).
- **Defaults and ranges:** None beyond the campaign's own reward rules.
- **Messages:** `emptyTitle` "रिचार्ज के दाम नहीं आए"/"Recharge prices didn't load" +
  `emptyRetryCta` "दोबारा कोशिश करें"/"Try again" (`RenewalOfferStrings.kt:110-114`,
  `OfferPlansScreen.kt:556-576`).
- **Failure and status screens; polling:** `uiState.isLoading && rows.isEmpty()` → 5 row skeletons
  (`:153-154,531-551`); `rows.isEmpty()` otherwise → the empty-catalog message + retry
  (`viewModel::retryPlans`, re-runs the whole renewal fan-out, `PlansViewModel.kt:145-165`). No
  polling.
- **Ends as:** action: Customer app: open plans

### Interface: Customer app — Renewal bill summary
- **Reached from:** `RenewalRoute.BillSummary(planId, fromMigration, fromOffer)` from either Plans
  screen above (`RenewalNavGraph.kt:609-637`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/BillSummaryScreen.kt`; backed by
  `BillSummaryViewModel.kt`.
- **Shows, and what decides it:** Account card (`wifiName`/`mobile`). Plan row
  `uiState.planDisplayName` → `"₹${uiState.planPrice}"`, `uiState.dateRange` (computed from
  `activePlanInfo.expiryTime` or today, `BillSummaryViewModel.kt:469-485`). If
  `uiState.offerFreeDays > 0` (THE OFFER BILL — reached only when the picked plan is a VISIBLY
  rewarded one, built by `buildOfferBill`, `:258-296`): an extra-internet-days strip, and **no coupon section at
  all** — not the discount row, not "see all coupons" (`BillSummaryScreen.kt:234-243,302-342`).
  Otherwise (the ordinary bill, `:102-239`): best-eligible-coupon logic — short-term (<28-day) plans
  only accept percentage coupons; a coupon whose discount would reach or exceed the full price is
  dropped so the pay button is never left at ₹0; the MIGRATION_REWARD coupon auto-applies only when it
  is also the single biggest eligible coupon (`:100-227`). Total row `uiState.totalAmount`.
- **Actions:** "Use coupon" dashed row → if `offerFreeDays > 0` shows `CouponBlockedDialog` instead of
  opening the sheet (tracked `trackCouponBlockedPopupShown`); else opens the coupon bottom sheet
  (`BillSummaryScreen.kt:330-341,466-472`, `BillSummaryViewModel.kt:319-326`). "Apply"/row redeem →
  `viewModel.applyCoupon(couponId?)` recomputes discount and total (`:328-354`); "✕" on an applied
  coupon → `viewModel.removeCoupon()` resets total to plan price (`:356-361`). "सारे कूपन देखें" →
  opens the full-coupon `ModalBottomSheet` (list of `BillSummaryCouponCard`s, each with its own
  expand/collapse and an in-sheet "redeem" that also calls `applyCoupon` and closes the sheet,
  `BillSummaryScreen.kt:96-165,559-679`). Bottom "Pay" button (enabled only `totalAmount > 0`) →
  `onProceedToPayment(uiState.totalAmount)` → host tracks `Events.PAY_NOW_CLICKED`; if
  `viewModel.shouldShowHighRiskWarning()` shows `NightRechargeBottomSheet` else navigates straight to
  `RenewalRoute.RenewalPaymentMethod(amount)` (`RenewalNavGraph.kt:704-716`).
- **Defaults and ranges:** None beyond the coupon-eligibility rules above.
- **Messages:** `billCouponDiscount` / `billTotal` / `billSave`/`billSaved` /
  `billCouponNotAppliedSubtitle`/`billCouponBy` (coupon code lines) — not fully enumerated in this
  file (string values live in `RenewalStrings.kt`, not opened in this pass beyond the ones already
  pointed to for other screens). `couponPopupTitle`/`couponBlockedTitle` etc. are on the two dialogs
  below.
- **Failure and status screens; polling:** No loading/error state in `BillSummaryScreen.kt` itself —
  the plan is resolved synchronously from the already-loaded `renewalDataStore` in `init`
  (`BillSummaryViewModel.kt:84-239`); an unresolved `plan` simply leaves every field at its default
  (empty strings, 0 amounts) with no message. No polling. **Defect/dead code:**
  `shouldShowHighRiskWarning()` is hard-coded to `return false` — the real check (comparing
  `remoteConfigManager.current.highRiskRechargeStartTime`/`highRiskRechargeEndTime` against the clock
  and an "is ISP recharge expired" flag) is commented out (`BillSummaryViewModel.kt:388-393`), so the
  `NightRechargeBottomSheet` below can never actually be shown by this call site today, whatever the
  remote config values are.
- **Ends as:** action: Customer app: pick a plan and see the bill

### Interface: Customer app — "Your net starts in the morning" bottom sheet (night recharge)
- **Reached from:** Bill summary's Pay button, only when `BillSummaryViewModel.shouldShowHighRiskWarning()`
  returns true — which, per the defect noted on the bill row above, is never in the current build
  (`RenewalNavGraph.kt:667-686,709-712`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/NightRechargeBottomSheet.kt`.
- **Shows, and what decides it:** `activationHour` — the hour half of remote-config
  `INTERNET_ACTIVATION_TIME` (default `"09:00"`, `AppRemoteConfig.kt:7`, parsed
  `RemoteConfigManager.kt:87`), read via `BillSummaryViewModel.getInternetActivationHour()`
  (`:382-386`). `amount` — the pending payment amount captured on the Pay tap.
- **Actions:** "अभी रिचार्ज करें (₹amount)" → `onRechargeNow` → tracks
  `AnalyticsConstants.Events.NIGHT_RECHARGE_NOW_CLICKED`, navigates to
  `RenewalRoute.RenewalPaymentMethod(amount)` (`RenewalNavGraph.kt:672-676`). "सुबह रिचार्ज करूँगा" link
  → `onMorningReminder` → tracks `NIGHT_RECHARGE_MORNING_REMINDER_CLICKED`, navigates to
  `RenewalRoute.MorningReminder` clearing the back stack (`:677-683`) — that screen was not a
  seed-matched candidate and was not opened. Sheet is dismissible (`onDismissRequest`, back press or
  outside tap) via `onDismiss` (`NightRechargeBottomSheet.kt:36-38`).
- **Defaults and ranges:** `activationHour` default "09" (from `AppRemoteConfig.kt:7`'s `"09:00"`
  default).
- **Messages:** `nightRechargeTitle(time)` "आपका नेट शुबह $time बजे के बाद ही शुरू होगा"/"Your net will
  start after $time AM" (`RenewalStrings.kt:465,807`); `nightRechargeSubtitle`
  "निश्चिंत रहें, आपका रिचार्ज पूरी तरह सुरक्षित है।"/"Don't worry, your recharge is completely safe."
  (`:466,808`); `nightRechargeNowButton(amount)` "अभी रिचार्ज करें (₹$amount)"/"Recharge now
  (₹$amount)" (`:467,809`); `nightRechargeMorningLink` "सुबह रिचार्ज करूँगा"/"Recharge in the morning"
  (`:468,810`).
- **Failure and status screens; polling:** None — the sheet has no network call of its own.
- **Ends as:** not design-level: unreachable (its check is coded to return false)

### Interface: Customer app — Coupons
- **Reached from:** Manage menu "कूपन" (`RenewalNavGraph.kt:129-132`, `RenewalRoute.CouponsScreen`).
  Screen file: `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponsScreen.kt`; backed
  by `CouponsViewModel.kt`.
- **Shows, and what decides it:** Header "N coupons available" + total possible savings
  (`uiState.coupons.sumOf { it.maxSavings }`, `CouponsViewModel.kt:121-129`). One `CouponCard` per
  coupon from `renewalDataStore.data.value.coupons`, each with discount amount/suffix, a dashed code
  chip, and expandable terms (`CouponsScreen.kt:98-220,332-402`).
- **Actions:** "Use coupon" on a card → always tracks `trackApplyCouponClicked` first
  (`CouponsViewModel.kt:79-89`); then, if `viewModel.hasVisibleOffer` (a live campaign exists for this
  customer), shows `CouponOfferDialog` instead of navigating (tracks `trackOfferPopupShown`); else
  calls `onRedeemCoupon()` (host: `MigrationEligibility.MIGRATION_ELIGIBLE` → FreeTrialCarousel,
  `NOT_ELIGIBLE` → `PlansScreen()`) (`CouponsScreen.kt:120-137`, `RenewalNavGraph.kt:541-560`).
  `CouponOfferDialog`'s single CTA → `trackOfferPopupCtaClicked`, closes, then `onSeeOfferPlans()` →
  `PlansScreen(fromOffer = true)`.
- **Defaults and ranges:** None.
- **Messages:** `couponsEmpty` (empty-state text, value not opened); `couponsAvailable`/`couponsLearnMore`/
  `couponsRedeem`/`couponsClose` (labels, values not opened in this pass — only the offer-popup and
  coupon-blocked-popup strings below were read in full).
- **Failure and status screens; polling:** Empty `uiState.coupons` → `EmptyCouponsContent` (icon +
  `couponsEmpty` text, `CouponsScreen.kt:98-164`). No polling, no error/retry state in this file.
- **Ends as:** action: Customer app: open plans

### Interface: Customer app — "Your coupon comes off the bill on its own" dialog
- **Reached from:** Coupons screen's "use coupon" when `CouponsViewModel.hasVisibleOffer` is true (see
  row above). Screen file: `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponOfferDialog.kt`.
- **Shows, and what decides it:** Fixed heading/subtitle; nothing campaign-specific is shown (no
  figures) — see **Messages**.
- **Actions:** Single CTA → `onSeePlans`. Dismissible: `dismissOnBackPress = true`,
  `dismissOnClickOutside = true` (`CouponOfferDialog.kt:47-53`) — both call `onDismiss`, which returns
  the customer to the coupons page with nothing changed.
- **Defaults and ranges:** n/a.
- **Messages:** `couponPopupTitle` "रिचार्ज करते समय कूपन का लाभ अपने आप मिल जाएगा"/"Your coupon comes
  off the bill on its own" — states what the system will do (`RenewalOfferStrings.kt:129-134`);
  `couponPopupSubtitle` "लाभ उठाने के लिए रिचार्ज करें"/"Just pick a recharge to use it" (`:137-138`);
  `couponPopupCta` "रिचार्ज प्लान देखें"/"See recharge plans" (`:141-142`).
- **Failure and status screens; polling:** n/a (no network call).
- **Ends as:** action: Customer app: open plans

### Interface: Customer app — "No coupon on this plan" dialog
- **Reached from:** Bill summary's "use coupon" row when `uiState.offerFreeDays > 0` (see bill row
  above). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/CouponBlockedDialog.kt`.
- **Shows, and what decides it:** Fixed heading/subtitle explaining the one-offer-per-bill rule; no
  figures.
- **Actions:** Single "ठीक है"/"Okay" CTA → `onAcknowledge` (tracks
  `trackCouponBlockedPopupCtaClicked`) → dismisses. Also dismissible via back/outside tap →
  `onDismiss` (both end identically — the bill is untouched either way).
- **Defaults and ranges:** n/a.
- **Messages:** `couponBlockedTitle` "इस प्लान पर कूपन नहीं लग सकता"/"No coupon on this plan"
  (`RenewalOfferStrings.kt:152-153`); `couponBlockedSubtitle` "आपके रिचार्ज के साथ पहले से ही ऑफर लगा
  हुआ है, एक बार में एक ही ऑफर लग सकता है।"/"This recharge already has an offer on it, and only one
  offer can be used at a time." (`:159-164`); `couponBlockedCta` "ठीक है"/"Okay" (`:173-174`).
- **Failure and status screens; polling:** n/a.
- **Ends as:** action: Customer app: pick a plan and see the bill

### Interface: Customer app — UPI AutoPay
- **Reached from:** Manage menu "ऑटो-पे" row, shown only when `uiState.showAutoPay`
  (`RenewalNavGraph.kt:125-128`, `ManageScreen.kt:190-198`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/AutoPayScreen.kt`; backed by
  `AutoPayViewModel.kt`.
- **Shows, and what decides it:** Everything derives from `renewalDataStore`'s `mandateInfo`
  (`AutoPayViewModel.kt:52-75`): green header totalling `claimedTotal` (sum of discounts for months
  before `deductionMonth`) with a checked row per claimed month; a red banner when
  `isCancelScheduled` (mandate `ACTIVE` + `revokeStatus == true`) or `isRevoked` (mandate status
  `REVOKED`), showing the forfeited `futureTotal`; otherwise the current/next month's discount row and
  any further future-month rows (`AutoPayScreen.kt:200-451`). `isAutoPayActive` = mandate `ACTIVE` and
  not revoked.
- **Actions:** Bottom "ऑटो-पे चालू रखें फिर से"-style reactivate button (only when
  `isCancelScheduled`) → opens `ReactivateAutoPayDialog` (see below). "ऑटो-पे टर्म्स" link → opens
  `AutoPayTnCDialog` (see below). "ऑटो-पे बंद करें" row (only when `isAutoPayActive`) → opens
  `StopAutoPayDialog` (see below) (`AutoPayScreen.kt:95-120,424-449`).
- **Defaults and ranges:** None.
- **Messages:** `autoPayTotalSavings`, `autoPayDisabledMessage`, `autoPayCouldHaveSavedSuffix`,
  `autoPayMonthSuffix`, `autoPayPaymentDateLabel`, `autoPayStopButton` — labels (values not opened in
  this pass).
- **Failure and status screens; polling:** `uiState.restartError`, when set, shows once in a
  `SnackbarHostState` then is cleared via `viewModel.clearRestartError()`
  (`AutoPayScreen.kt:82-87`). No polling.
- **Ends as:** action: Customer app: view autopay

### Interface: Customer app — AutoPay terms dialog
- **Reached from:** AutoPayScreen's "टर्म्स" link (above). Defined inline in
  `AutoPayScreen.kt:464-531` (`AutoPayTnCDialog`).
- **Shows, and what decides it:** `strings.autoPayTermsTitle` + five fixed bullet lines
  (`autoPayTermsLine1`..`autoPayTermsLine5`, values not opened).
- **Actions:** Single "ठीक है"-style button → `onDismiss` (text `strings.autoPayOkButton`). No other
  way out shown (no explicit `dismissOnBackPress` set on this `Dialog`).
- **Defaults and ranges:** n/a.
- **Messages:** As above; not individually enumerated (values not opened in this pass).
- **Failure and status screens; polling:** n/a.
- **Ends as:** not design-level: fixed terms text with one close button

### Interface: Customer app — "Stop autopay?" confirmation dialog
- **Reached from:** AutoPayScreen's "ऑटो-पे बंद करें" row (above). Defined inline in
  `AutoPayScreen.kt:533-606` (`StopAutoPayDialog`).
- **Shows, and what decides it:** `strings.autoPayStopDialogTitle(futureDiscountTotal)` — the rupee
  total of discounts the customer would forfeit, computed from `uiState.futureTotal`
  (`AutoPayScreen.kt:100-107,559-564`).
- **Actions:** "ऑटो-पे जारी रखें"-style primary button (`autoPayKeepButton`) → `onKeepAutoPay` → closes
  dialog, nothing else changes. Secondary button (`autoPayNoDiscountButton`) → `onStopAutoPay` →
  closes dialog and calls the host's `onStopAutoPay()`, which navigates to
  `RenewalRoute.StopAutoPayReason` (`AutoPayScreen.kt:99-107`, `RenewalNavGraph.kt:188-190`).
- **Defaults and ranges:** n/a.
- **Messages:** `autoPayStopDialogTitle(total)` (value not opened); `autoPayKeepButton`/
  `autoPayNoDiscountButton` (values not opened).
- **Failure and status screens; polling:** n/a.
- **Ends as:** action: Customer app: stop autopay

### Interface: Customer app — "Reactivate autopay" dialog
- **Reached from:** AutoPayScreen's reactivate button, shown only while `isCancelScheduled` (above).
  Defined inline in `AutoPayScreen.kt:608-701` (`ReactivateAutoPayDialog`).
- **Shows, and what decides it:** `strings.autoPayReactivateTitle(currentMonthDiscount)` — the current
  month's discount, from `uiState.currentMonthDiscount` (`:646,38`).
- **Actions:** Primary button (`autoPayReactivateButton`, shows a spinner while
  `uiState.isRestartLoading`) → `onReactivate` → `viewModel.restartAutoPay()`: guarded against a
  second tap while one is in flight (`AutoPayViewModel.kt:77-90`); calls
  `renewalRepository.restartMandate()` → `customerApi.restartMandate(RestartMandateRequest(mobile))`,
  which on success clears `mandateInfo.revokeStatus` locally (`RenewalRepository.kt:446-452`); on
  success emits `navigateToChatEvent`, which the screen collects and calls `onNavigateToChat()` →
  navigates to `ChatRoute.ChatScreen`, clearing the back stack (`AutoPayScreen.kt:89-93`,
  `RenewalNavGraph.kt:191-195`). Secondary button (`autoPayNoDiscountButton`, reused label) →
  `onDismiss` → closes with nothing changed.
- **Defaults and ranges:** None.
- **Messages:** `autoPayReactivateTitle(amount)` (value not opened).
- **Failure and status screens; polling:** On failure, `_restartState` carries the exception message
  (or a fixed Hindi fallback "कुछ गलत हुआ, फिर कोशिश करें") into `uiState.restartError`
  (`AutoPayViewModel.kt:86-88`), surfaced by the parent screen's snackbar (see AutoPayScreen row). No
  polling.
- **Ends as:** action: Customer app: restart autopay

### Interface: Customer app — Stop autopay reason
- **Reached from:** `StopAutoPayDialog`'s "ऑटो-पे बंद करें" CTA on AutoPayScreen
  (`RenewalNavGraph.kt:188-190`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/StopAutoPayReasonScreen.kt`; backed by
  `StopAutoPayReasonViewModel.kt`.
- **Shows, and what decides it:** One `ReasonCard` per `AutoPayCancelReason` entry — DID_NOT_UNDERSTAND
  ("मुझे ऑटो-पे समझ नहीं आया"), INSUFFICIENT_BALANCE ("मेरे बैंक अकाउंट में पैसा नहीं रहता"),
  STARTED_BY_MISTAKE ("मैंने गलती से ऑटो-पे शुरू किया था"), OTHER ("अन्य कारण")
  (`StopAutoPayReasonViewModel.kt:16-21`). Selecting OTHER reveals a free-text field
  (`StopAutoPayReasonScreen.kt:133-217`). Multiple reasons may be checked at once (`selectedReasons`
  is a `Set`).
- **Actions:** Tap a card → `viewModel.toggleReason(reason)` (`:44-53`). Bottom "ऑटो-पे बंद करें"
  button, shown only once `canSubmit` (at least one reason selected) → `viewModel.submitCancellation()`
  → `renewalRepository.cancelMandate(reasons, otherReason)` →
  `customerApi.cancelMandate(CancelMandateRequest(accountId, reasons, otherReason))`, which on success
  sets `mandateInfo.revokeStatus = true` locally (`RenewalRepository.kt:395-407`); on success emits
  `successEvent`, which the screen navigates on to `RenewalRoute.StopAutoPaySuccess`, popping this
  screen off the stack (`StopAutoPayReasonScreen.kt:63-65`, `RenewalNavGraph.kt:209-214`).
- **Defaults and ranges:** None.
- **Messages:** `stopAutoPayReasonTitle` "ऑटो-पे सुविधा क्यों बंद करनी है?"/"Why do you want to stop
  autopay?" (`RenewalStrings.kt:443,785`); `stopAutoPayReasonButton` "ऑटो-पे बंद करें"/"Stop autopay"
  (`:444,786`); `stopAutoPayReasonOtherHint` "अपना कारण यहाँ लिखें"/"Write your reason here"
  (`:445,787`).
- **Failure and status screens; polling:** `uiState.error`, when set, shows once in a snackbar then is
  cleared (`StopAutoPayReasonScreen.kt:67-72`, message = the exception, or the same fixed Hindi
  fallback as the reactivate dialog). CTA shows a spinner while `uiState.isLoading`. No polling.
- **Ends as:** action: Customer app: stop autopay

### Interface: Customer app — "Auto-Pay has been stopped" confirmation
- **Reached from:** Stop-autopay-reason screen's successful submit, replacing it on the back stack
  (`RenewalNavGraph.kt:209-230`). Defined in the same file,
  `StopAutoPayReasonScreen.kt:219-283` (`StopAutoPaySuccessScreen`).
- **Shows, and what decides it:** Fixed check-mark illustration + `stopAutoPaySuccessTitle`. No live
  data.
- **Actions:** Top-bar back arrow and a bottom "ठीक है"-style link both call `onDone` → navigates to
  `ChatRoute.ChatScreen`, clearing the whole back stack (`RenewalNavGraph.kt:224-229`).
- **Defaults and ranges:** n/a.
- **Messages:** `stopAutoPaySuccessTitle` "ऑटो-पे बंद हो गया है"/"Auto-Pay has been stopped" — **states
  what the system has done** (`RenewalStrings.kt:448,790`); `stopAutoPaySuccessButton`
  "ठीक है"/"OK" (`:450,792`).
- **Failure and status screens; polling:** n/a — no network call on this screen.
- **Ends as:** action: Customer app: stop autopay

### Interface: Customer app — Manage
- **Reached from:** Chat app-bar hamburger icon, shown only when `ChatUiState.isManageMenuEnabled`
  (a live connection — sticky `NET_ACTIVE` on `status >= 60` with no `VERIFY_HAPPY_CODE` pending yet —
  comment at `ChatScreen.kt:707-709,709-720`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/ManageScreen.kt`; backed by
  `ManageViewModel.kt`.
- **Shows, and what decides it:** Account card (device id, registered name/phone, "नया" badge once
  `isPhoneUpdated`). Menu rows, each conditionally shown: AutoPay (`showAutoPay` = mandate present +
  active plan not removed + `everOptedAutoPay`, with an "एक्टिव है" badge when
  `mandate.mandateStatus == "ACTIVE" && !revokeStatus`); Coupons; Change net name; Change net password
  — these three hidden once `isRouterRefundCompleted` (customer status
  `ROUTER_REFUND_ORDER_COMPLETED`); Payment history (always shown); Return net-box
  (`showRouterRecovery` = no return already raised AND deposit amount ≠ 0 AND customer status
  ACTIVE/GRACE) **or**, mutually exclusively, Cancel net-box return (`showCancelRouterReturn` = a
  refund order already exists with status `CREATED`); Help; Logout
  (`ManageViewModel.kt:64-104,ManageScreen.kt:150-258`).
- **Actions:** AutoPay/Coupons/Change-SSID/Change-password/Payment-history/Router-recovery rows each
  track their own click event then navigate to the matching `RenewalRoute` (`RenewalNavGraph.kt:122-155`).
  "Edit phone" icon → `ConfirmDialog` ("क्या आप अपना फ़ोन नंबर बदलना चाहते हैं?") → confirm navigates to
  `RenewalRoute.ChangePhoneNumber` (`RenewalNavGraph.kt:149-151`, `ManageScreen.kt:136-148`). "Cancel
  net-box return" row → its own `ConfirmDialog` → confirm calls
  `viewModel.cancelRouterReturn(onSuccess = onNavigateToChat)` → `renewalRepository.cancelRefundOrderCreated()`;
  success tracks `CANCEL_RETURN_NETBOX_SUCCESS` and hands off to chat, failure sets
  `cancelRouterReturnFailed` (shown once as a snackbar) (`ManageScreen.kt:95-119,136-148`,
  `ManageViewModel.kt:136-164`). "Logout" row → `ConfirmDialog` → confirm calls
  `viewModel.logout()` (clears analytics id, `sessionManager.clear()`, resets `renewalDataStore`) then
  `onLogoutComplete()` (`ManageScreen.kt:121-134`, `ManageViewModel.kt:166-172`).
- **Defaults and ranges:** None.
- **Messages:** `manageLogoutDialogTitle`/`manageChangePhoneDialogTitle` and their confirm/cancel
  labels (values not opened); `cancelRouterReturn.error`/`.dialogTitle`/`.dialogConfirm`/`.dialogDismiss`
  (values not opened).
- **Failure and status screens; polling:** `uiState.isLoading` (while the store has not finished a
  renewal-data fetch this screen itself triggers if needed, `ManageViewModel.kt:118-126`) draws a
  shimmer skeleton of the account card and six menu rows (`ManageScreen.kt:162-163,266-342`). A failed
  `ensureRenewalDataLoaded()` still drops the shimmer so a partial screen renders rather than
  shimmering forever (`ManageViewModel.kt:106-126`). No polling.
- **Ends as:** action: Customer app: view autopay

### Interface: Customer app — My rewards (reward wallet)
- **Reached from:** Chat's `seeOfferRewards` CTA (comment at `MyRewardsViewModel.kt:80`; the chat-side
  trigger itself was not opened in this pass). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/MyRewardsScreen.kt`; backed by
  `MyRewardsViewModel.kt`.
- **Shows, and what decides it:** Three tabs — New/Used/Expired — filing ONE list from
  `GET offer/account-rewards` by status: `AccountRewardStatus.REDEEMED` → Used;
  `AccountRewardStatus.EXPIRED` OR still `CREDITED` with a lapsed `expires_at` → Expired (redeemed
  beats lapsed: a reward claimed on its last day is Used, not Expired); anything else `CREDITED` →
  New; `UNKNOWN` status → shown nowhere (`MyRewardsViewModel.kt:79-230`). Card fill is the status:
  white (New), neutral-grey (Used), negative-pink (Expired) (`MyRewardsScreen.kt:304-327`). A
  `MANUAL_REDEEM` reward (`isManualRedeem`) carries a redeem button + optional deadline note; an
  `AUTO_REDEEM`/`BOOKING_REDEEM` reward shows only an "applies itself" info row, no deadline, no
  button (`:393-446`).
- **Actions:** Tab tap → `viewModel.onTabSelected(tab)` (tracks `MY_REWARDS_TAB_CLICKED`,
  `MyRewardsViewModel.kt:121-128`). "अभी रिडीम करें" on a MANUAL_REDEEM card → `onRedeem` →
  `viewModel.onRedeemClick(reward)`: guarded against a double tap in flight
  (`isRedeemInFlight.compareAndSet`), shows the blocking app loader, calls
  `offerRepository.redeemReward(rewardId, accountId)` → `POST offer/account-rewards/{id}/redeem`
  (comment, call itself delegated to `OfferRepository`, not opened); on success emits
  `redeemSuccessEvent`, which the screen collects to call `onNavigateToChat()` (chat confirms the
  claim); on failure sets `redeemFailed`, surfaced once as a Toast, the list stays intact
  (`MyRewardsViewModel.kt:141-169`, `MyRewardsScreen.kt:75-94`). "दोबारा कोशिश करें" on a load failure →
  `viewModel.retry()` → re-runs `loadRewards()` (`:176-179`).
- **Defaults and ranges:** None.
- **Messages:** `rewards.redeemError` (toast on redeem failure); `rewards.loadError`/`.retry` (full-page
  failure); `emptyNew`/`emptyUsed`/`emptyExpired`; `rewardTitle(days)`; `rewardSubtitleAdded` (manual
  reward — "added to" the plan) vs `rewardSubtitleLinked` (auto/booking reward — "linked with" it,
  worded differently on purpose per the design); `usedOn`/`expiredOn`/`expiresOn` date lines;
  `autoStartNote` (values of these strings not opened — only their selection logic was, from
  `MyRewardsScreen.kt:356-445`).
- **Failure and status screens; polling:** `uiState.isLoading` → centered spinner. `uiState.hasFailed`
  (the fetch itself failed — deliberately drawn differently from "zero rewards" so a customer who
  owns rewards is never told they own none) → full-page error text + retry link. Empty (fetch
  succeeded, zero rewards on the open tab) → `EmptyRewards` with a per-tab message
  (`MyRewardsScreen.kt:126-220`). No polling.
- **Ends as:** action: Customer app: redeem a reward

### Interface: Customer app — Payment history
- **Reached from:** Manage menu "भुगतान की जानकारी" row (`RenewalNavGraph.kt:145-148`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/PaymentHistoryScreen.kt`; backed by
  `PaymentHistoryViewModel.kt`.
- **Shows, and what decides it:** `uiState.items` — `renewalRepository.getPaymentHistory()`,
  deduped by `transactionId` and sorted newest-first (`PaymentHistoryViewModel.kt:59-82`). Each card:
  status icon/text (`PaymentTransactionStatus.SUCCESS` → green check "भुगतान पूरा हुआ"/"Recharge
  completed!"; otherwise an orange clock and "रिचार्ज की प्रक्रिया जारी है!"/"Processing Recharge" —
  `PENDING` and `FAILED` share this same visual branch, `PaymentHistoryScreen.kt:157-267`), amount,
  bill-period range (when `planStartTime`/`planEndTime` present), recharge/payment date, transaction
  id.
- **Actions:** Download icon (SUCCESS only) → `viewModel.downloadBill(item)` → builds `ReceiptData`
  (receipt type inferred from the transaction-id prefix: `sd*` → SecurityDeposit, `BOOKING_PAYMENT*` →
  NetBooking, else NetRecharge) and calls `PaymentReceiptGenerator.generate`; on success emits a PDF
  `Uri` the screen opens via `Intent.ACTION_VIEW` (`PaymentHistoryViewModel.kt:85-127`,
  `PaymentHistoryScreen.kt:74-84`). Info icon (non-success) → `onInfoClick` →
  `viewModel.showDialogInfo()` → shows `PaymentStatusInfoDialog` (see below). Bottom bar call button
  → `context.launchDialer("8880322222")` (`PaymentHistoryScreen.kt:96-100,305-343`).
- **Defaults and ranges:** None.
- **Messages:** `paymentHistoryTitle` "भुगतान की जानकारी"/"Payment History" (`RenewalStrings.kt:507,848`);
  `paymentHistoryEmpty` "कोई परिणाम नहीं मिला"/"No results found" (`:508,849`); `paymentHistorySuccess`
  "भुगतान पूरा हुआ"/"Recharge completed!" (`:509,850`); `paymentHistoryProcessing` "रिचार्ज की प्रक्रिया
  जारी है!"/"Processing Recharge" (`:510,851`).
- **Failure and status screens; polling:** `uiState.isLoading` → centered spinner. Empty `items` →
  `paymentHistoryEmpty` text. No retry shown on a load failure (`uiState.error` is set but not
  rendered anywhere in `PaymentHistoryScreen.kt`). No polling.
- **Ends as:** action: Customer app: view payment history

### Interface: Customer app — Payment status info dialog (pending/failed)
- **Reached from:** Payment-history card's info icon on a non-success row (above). Defined inline,
  `PaymentHistoryScreen.kt:390-417`.
- **Shows, and what decides it:** `isPending = item.status == PaymentTransactionStatus.PENDING`
  decides which fixed message shows — `paymentHistoryPendingInfo` vs `paymentHistoryFailedInfo` (so a
  `FAILED` transaction gets the failed-info copy).
- **Actions:** Single OK button → `onDismiss` → `viewModel.dismissInfoDialog()`.
- **Defaults and ranges:** n/a.
- **Messages:** `paymentHistoryPendingInfo` "इस प्रक्रिया में कुछ घंटे लग सकते हैं। भुगतान कंफर्म होते
  ही आपको ऐप द्वारा सूचित कर दिया जाएगा।"/"Processing may take up to few hours. You will be notified
  once done." — states what the system will do (`RenewalStrings.kt:517,858`); `paymentHistoryFailedInfo`
  "डेबिट की गई कोई भी राशि 4-7 दिनों के अंदर वापस आ जाएगी।"/"Any amount if debited will get refunded
  within 4-7 days." (`:518,859`); `paymentHistoryInfoOkay` "ठीक है"/"Okay" (`:519,860`).
- **Failure and status screens; polling:** n/a.
- **Ends as:** action: Customer app: view payment history

### Interface: Customer app — VIP membership interstitial
- **Reached from:** The chat `plansPage` CTA only (not `openPlanPage`), and only when
  `migrationEligibility == NOT_ELIGIBLE`, `isVipOfferCustomer` is true (a live, under-used `VIP10`
  coupon — `WIOM_OFFER_MAX_USED_COUNT = 2`, `RenewalModels.kt:181-187`,
  `RenewalDataStore.kt:91-95`) AND `!hasVisibleOffer` — a live plan-offering campaign always outranks
  the interstitial (`ChatViewModel.kt:2060-2082`, `ChatNavGraph.kt:462-463`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/VipMembershipScreen.kt`; backed by
  `VipMembershipViewModel.kt` (analytics/coupon-attribution only, no fetch of its own).
- **Shows, and what decides it:** Entirely static copy + a decorative confetti/crown animation; an
  offer card ("हर रिचार्ज पर ऑफर" / "ऑफर सीमित समय के लिए") (`VipMembershipScreen.kt:96-294`,
  `RenewalStrings.kt:690-701,1031-1042`).
- **Actions:** Single CTA "रिचार्ज के ऑफर देखें ›"/"View recharge offers ›" → `onCtaClick` → tracks
  `Events.VIP_MEMBERSHIP_CTA_CLICKED` with `couponProperties()`, then navigates to
  `RenewalRoute.PlansScreen(fromOffer = viewModel.hasVisibleOffer)` — the SAME picker the chat CTA
  would have opened directly, so a campaign is never hidden behind this interstitial
  (`RenewalNavGraph.kt:1206-1216`).
- **Defaults and ranges:** None.
- **Messages:** `badge` "VIP मेम्बरशिप प्रोग्राम"/"VIP membership program"; title built from
  `titlePrefix`+`titleHighlight`+`titleSuffix` = "आप हमारे **VIP ग्राहक** हैं"/"You are our **VIP
  customer**"; `subtitle` "खास ग्राहक होने की वजह से आपको ये VIP मेम्बरशिप बिल्कुल मुफ़्त दी जा रही है"/
  "As a valued long-time customer, you're getting this VIP membership completely free."
  (`RenewalStrings.kt:691-701,1032-1042`).
- **Failure and status screens; polling:** None — no network call on this screen.
- **Ends as:** action: Customer app: open plans

### Interface: Customer app — Free-trial / PayG-migration carousel (3 slides)
- **Reached from:** Coupons screen's "redeem" when `MigrationEligibility.MIGRATION_ELIGIBLE`
  (`RenewalNavGraph.kt:546-547`) and the chat `openPlanPage`/`plansPage` CTA under the same eligibility
  (`ChatViewModel.kt:2060-2062`, `ChatNavGraph.kt:645-647`). Screen file:
  `feature/renewal/src/main/java/com/wiom/feature/renewal/ui/FreeTrialCarouselScreen.kt`; backed by
  `FreeTrialViewModel.kt`.
- **Shows, and what decides it:** Slide 1 — a number cycler rolling 1→2→7→14→28 days then holding on
  "जितने दिन चाहो" (flexibility pitch). Slide 2 — an animated 50→100 Mbps speedometer (net-speed
  upgrade pitch). Slide 3 — migration-coupon cards: `couponData` from a fire-and-forget
  `renewalRepository.assignMigrationCoupon()` call (code/discount/percentage/count from the live
  response) with hardcoded `MigrationStrings` fallbacks on any failure
  (`FreeTrialViewModel.kt:63-87`, `FreeTrialCarouselScreen.kt:360-670`). Each slide auto-advances on a
  per-slide timer (11000/10000/10000 ms, `FreeTrialCarouselScreen.kt:108`) unless the customer taps.
- **Actions:** Tap left half of the screen → previous slide (or `onBack` on slide 0 via
  `BackHandler`); tap right half (slides 0–1 only) → next slide; slide 3's right tap does nothing —
  only its own CTA moves forward (`FreeTrialCarouselScreen.kt:153-203`). TTS mute toggle (shown only
  when TTS is available on-device) → `viewModel.toggleTtsMute()`, tracks
  `MIGRATION_EDUCATION_AUDIO_MUTED`/`_UNMUTED` (`FreeTrialViewModel.kt:142-158`). Slide 3's CTA → tracks
  `Events.MIGRATION_50MBPS_EDUCATION_COMPLETE`, navigates to `RenewalRoute.PlansScreen(fromMigration =
  true)` (`RenewalNavGraph.kt:1163-1166`).
- **Defaults and ranges:** Slide auto-advance durations hardcoded 11000/10000/10000 ms
  (`FreeTrialCarouselScreen.kt:108`); slide-3 fallback coupon count defaults to 3 when no live
  `couponData` arrived (`:597`).
- **Messages:** Narration strings per slide (`slideNarration`, `FreeTrialCarouselScreen.kt:207-212`);
  individual `MigrationStrings` values (`migCarouselFlexTitle` etc.) not opened in this pass.
- **Failure and status screens; polling:** No loading/error state — the carousel always renders its
  three slides; a failed `assignMigrationCoupon()` call is silently absorbed and slide 3 falls back to
  hardcoded copy (`FreeTrialViewModel.kt:85`). No polling.
- **Ends as:** action: Customer app: open plans

### Interface: Customer app — Installation bill (security deposit / first recharge)
- **Reached from:** `InstallationRoute.SecurityDepositSummary`, reached either as the plain deposit
  bill on most booking arms, or — on the pay-at-install arms — as the FIRST RECHARGE bill after a
  recharge is selected on chat's `RechargeOptionsScreen` (not a seed-matched candidate, not opened),
  which patches `booking/plan-info` and then opens this page
  (`InstallationNavGraph.kt:800-862`, comment at `RenewalNavGraph.kt:3620` is the booking-side twin
  of the same contract). Screen file:
  `feature/installation/src/main/java/com/wiom/feature/installation/ui/SecurityDepositSummaryScreen.kt`
  (stateless — no ViewModel of its own; all figures are route parameters).
- **Shows, and what decides it:** Which line items appear is decided by the NUMBERS, not a mode flag:
  `planAmount > 0` draws the recharge line (+ a green extra-internet-days strip when `freeDays > 0`); a positive
  `amount - planAmount` draws the net-box deposit line + refund note. Both can be on at once; the
  total is always the passed-in `amount` (`SecurityDepositSummaryScreen.kt:33-72`). On the
  pay-at-install arms the page reports the J4 funnel's own step name
  (`FINAL_RECHARGE_COST_PAGE_LOADED`) instead of the deposit funnel's
  (`INSTALLATION_PAYMENT_PAGE_LOADED`) — same screen, two funnels, decided by
  `CostBreakdownFlow.fromOrNull(route.groupName)?.isPayAtInstallFunnel`
  (`InstallationNavGraph.kt:822-849`).
- **Actions:** Bottom pay button `s.sdSummaryPayButton(amount)` → `onProceed` → on the pay-at-install
  arms fires `Events.FIRST_PLAN_PAY_CLICKED` first, then navigates to
  `InstallationRoute.SecurityDepositPaymentMethod(amount, paymentKey, planId, planAmount, groupName,
  planDuration, ...)` — the recharge details travel WITH the amount so the payment page cannot
  mis-record a recharge as a deposit (`InstallationNavGraph.kt:862-889`).
- **Defaults and ranges:** `planAmount`/`planDays`/`freeDays` default to 0 (plain deposit bill) unless
  passed by the caller (`SecurityDepositSummaryScreen.kt:61-67`).
- **Messages:** `sdSummaryTitle` "बिल का विवरण"/"Bill Details"; `sdSummaryNetBox` "नेट बॉक्स की
  सिक्योरिटी"/"Net Box Security"; `sdSummaryRefund(amount)` "नेट बॉक्स वापस करने पर ₹$amount पूरे वापस
  मिल जाएंगे"/"Full ₹$amount will be refunded when the Net-Box is returned"; `sdSummaryFreeNetNote`
  "नेट जोड़ दिया गया है"/"Already added to this recharge" — states what the system has already done
  (`InstallationStrings.kt:321-328,501-510`).
- **Failure and status screens; polling:** None in this file — purely a display of passed-in numbers.
- **Ends as:** not design-level: a booking or install screen for choosing or paying the first plan before or at install; the first plan reaches this workflow from address-to-install (core §8)

### Interface: Customer app — Support-chat "recharge options" price reveal
- **Reached from:** `onNavigateToPlansPage` inside the booking SDUI custom-action handler
  (`BookingRoute.SupportChatPlansReveal`, `BookingNavGraph.kt:5122-5138`) — a pre-install support-chat
  flow asking what a recharge will cost after the net box is installed. Screen file:
  `feature/support_chat/src/main/java/com/wiom/feature/supportchat/ui/SupportChatPlansRevealScreen.kt`;
  backed by `SupportChatPlansViewModel.kt`.
- **Shows, and what decides it:** `uiState.plans` — `repository.fetchPlansByLocation(lat, lng)`,
  sorted by price, with location resolved from the device's last-known/fresh fix, falling back to the
  saved booking's lat/lng (`SupportChatPlansViewModel.kt:44-69`). Fixed caption: "After the net box is
  installed, choose a plan when you want to use the net" / "नेट बॉक्स लगने के बाद, जब नेट चलाना हो"
  (`SupportChatPlansRevealScreen.kt:102-106`). Each row shows duration; price is revealed only when
  selected.
- **Actions:** Tap a row → `selectedPlanId = plan.id` — purely local UI state, revealing that row's
  price. **There is no select/confirm/pay action on this screen at all** — it is read-only, a dead end
  except for the back arrow (`SupportChatPlansRevealScreen.kt:46-159`). "दोबारा कोशिश करें" on a load
  failure → `viewModel.retryLoadPlans()` (`:39-42,130-136`).
- **Defaults and ranges:** None.
- **Messages:** "प्लान लोड नहीं हो सके"/"Could not load plans" on failure (hardcoded inline, not in a
  strings file, `SupportChatPlansRevealScreen.kt:118-137`).
- **Failure and status screens; polling:** `uiState.isLoading` → centered spinner. Empty/failed load
  → the message above + retry link. No polling.
- **Ends as:** not design-level: a read-only price list before install, with no action

### Interface: Customer app — Chat sticky banner recharge CTA and "recharge/plan" message buttons
- **Reached from:** Always visible at the top of chat (below the app bar) whenever
  `uiState.stickyState` is non-null; this is the screen's own home surface, not reached from
  elsewhere. Screen file: `feature/chat/src/main/java/com/wiom/feature/chat/ui/ChatScreen.kt`
  (`StickyBanner`, `:765-882`); action dispatch in `ChatViewModel.kt` (not a seed-matched candidate,
  read only around the cited lines).
- **Shows, and what decides it:** `ChatStickyState.INTERNET_INACTIVE` (the lapsed/paused-connection
  state, `BookingResponse.kt:248-257`) draws status text "नेट रुका हुआ है"/"Net inactive" and a
  "रिचार्ज करें"/"Recharge" CTA pill; every other sticky state (SERVICE_STOPPED,
  BOOKING_ADDRESS_PENDING, BOOKING_SERVICEABILITY_PENDING, BOOKING_DONE, SETUP_PENDING, NET_ACTIVE,
  REFUND_IN_PROCESS) shows its own status text but NO cta (`ChatScreen.kt:777-801`). Manage menu
  (hamburger icon) is gated separately on `isManageMenuEnabled` (sticky `NET_ACTIVE`, comment
  `:707-709`), not on this CTA.
- **Actions:** Tap the CTA pill → `onCtaClick` → tracks `Events.STATE_HEADER_CTA_CLICKED` with the
  sticky-state name, then: if the state is `INTERNET_INACTIVE` → host's `onRecharge()`, which checks
  `viewModel.migrationEligibility` — `MIGRATION_ELIGIBLE` → `RenewalRoute.FreeTrialCarousel`,
  `NOT_ELIGIBLE` → `RenewalRoute.PlansScreen(fromOffer = viewModel.hasVisibleOffer)` — else (any other
  sticky state) → `onCompleteBooking()` (`ChatScreen.kt:303-315`, `ChatNavGraph.kt:644-653`). Separately,
  an in-bubble CTA button with action `"plansPage"` or `"openPlanPage"` (rendered by
  `ChatMessageBubble`, not opened in this pass; dispatched via `onCtaClick(action, label, messageId,
  contextVars)` at `ChatScreen.kt:893-981`) runs a richer decision in `ChatViewModel`: migration-
  eligible → `OpenFreeTrialCarousel`; else, only for `"plansPage"` AND `isVipOfferCustomer` AND NOT
  `hasVisibleOffer` → `OpenVipMembership`; else → `OpenPlansPage` (`ChatViewModel.kt:2049-2083`,
  resolved to routes at `ChatNavGraph.kt:458-463`).
- **Defaults and ranges:** None.
- **Messages:** Sticky-state status text (`ChatScreen.kt:778-787`, see list above); CTA label
  "रिचार्ज करें"/"Recharge" (`:791`); loading state shows shimmer placeholders instead of text
  (`:828-829,851-852,866-872`).
- **Failure and status screens; polling:** `isLoading` (chat still fetching with no items yet) draws
  shimmer placeholders in place of the net name and status text; the banner itself renders nothing
  (`return`) when not loading and `stickyState == null` (`ChatScreen.kt:767`). No polling visible in
  this file (the sticky state itself is presumably refreshed by a poller elsewhere in `ChatViewModel`,
  not opened in this pass).
- **Ends as:** action: Chat: read the status banner

### Interface: Customer app — Payment method (added by the author, 2026-10-10)
- **Reached from:** the renewal bill's Pay button, `RenewalNavGraph.kt:704-716` (the night sheet branch is coded off, `BillSummaryViewModel.kt:388-393`). Screen `feature/renewal/.../ui/RenewalPaymentMethodScreen.kt`.
- **Shows, and what decides it:** "Choose payment method for ₹{amount}" (`RenewalStrings.kt:863`); the online card once the payment kit has started (`RenewalPaymentMethodScreen.kt:73,135-215`); "I don't have UPI/card" link (`:228-238`).
- **Actions: button → handler → call:** online card → `createTransaction(amount, skipUpiIntent=true)` or `updateTransaction(APP)` when one exists (`:147-163`) → `POST api/AddOnPayment/CreateTransaction` on the legacy payment service with `queueKeyName=RENEWAL_CAPTURE_PAYMENT`, plan, coupon, `offerPlanRewardId`, `subscription=false`, `advancePay` (`RenewalPaymentViewModel.kt:105-226`); then the payment kit screen. Link → scan-to-pay screen. Back → resets the transaction (`:76-79`).
- **Defaults and ranges:** `advancePay` false under 28 days, else true when the current end is more than 2 days away (`RenewalPaymentViewModel.kt:114-120,422-434`); a 30-second safety net clears the kit payload (`:92-98`).
- **Messages:** none that state a system action.
- **Failure and status screens; polling:** a failed create sets an error the screen never shows (`RenewalPaymentMethodScreen.kt:61-277`; ISS-RECHARGE-28).
- **Ends as:** action: Customer app: pay online or by scan-to-pay code

### Interface: Customer app — Payment kit, processing and pending screens (added by the author, 2026-10-10)
- **Reached from:** the payment method screen's online card (`RenewalNavGraph.kt:747-749,785-844`).
- **Shows, and what decides it:** kit screen: a spinner while the kit runs (`RenewalJuspayPaymentScreen.kt:53-81,143-154`). Processing: "Checking payment status · Do not close this screen until payment is complete" (`RenewalStrings.kt:869-871`). Pending: a 300-second countdown, persisted and resumed after a restart (`RenewalPaymentViewModel.kt:268-287`; `AppViewModel.kt:319-332`).
- **Actions: button → handler → call:** none; outcomes are automatic. Kit result `charged` → processing → success after 3 s with no server call (`RenewalPaymentProcessingScreen.kt:49-59`); otherwise `GET api/wiomapi/checkPaymentStatus` every 5 s (`RenewalPaymentViewModel.kt:228-260`) for up to 30 s, then pending only if the kit said `authorizing`, else failed (`RenewalPaymentProcessingScreen.kt:60-71`). Pending polls every 10 s and goes to failed when the timer ends (`RenewalPaymentPendingScreen.kt:49-67`; `RenewalPaymentViewModel.kt:301-319`).
- **Defaults and ranges:** 30 s, 300 s, 5 s and 10 s (code defaults).
- **Messages:** pending: "Payment may take a few more minutes · Please rest assured, we'll notify you once the payment is confirmed" (`RenewalStrings.kt:874-875`) — **states what the system will do**; no code on this screen sends a notification.
- **Failure and status screens; polling:** polling stops at success, failure, or the timer; the app never asks again after "failed".
- **Ends as:** action: Customer app: pay online or by scan-to-pay code

### Interface: Customer app — Scan-to-pay code and WhatsApp waiting (added by the author, 2026-10-10)
- **Reached from:** "I don't have UPI/card" (`RenewalNavGraph.kt:750-760`).
- **Shows, and what decides it:** a payment code from the legacy payment service's payment link (`RenewalQrPaymentScreen.kt:64-94,296-304`); "Show them this QR code", "Ask them to make a ₹{amount} payment using this QR.", "Your process will move forward." (`RenewalStrings.kt:887-899`); a WhatsApp share of the link (`:124-193`).
- **Actions: button → handler → call:** creates a transaction on entry (`pay_via=QR`); polls `checkPaymentStatus` every 5 s with no limit (`RenewalQrPaymentScreen.kt:70-90`); WhatsApp waiting: "Click here after payment is done" checks once, else "Payment is still pending!" (dismissible, sends nothing) (`RenewalQrWhatsAppWaitingScreen.kt:84-97,130-165`).
- **Defaults and ranges:** 5 s poll, no cap.
- **Messages:** none that state a completed system action.
- **Failure and status screens; polling:** a failed status returns to the payment method screen with no message (`RenewalQrPaymentScreen.kt:84-86`; ISS-RECHARGE-28).
- **Ends as:** action: Customer app: pay online or by scan-to-pay code

### Interface: Customer app — Payment success (added by the author, 2026-10-10)
- **Reached from:** kit `charged` plus 3 s, or a server status of success (`RenewalNavGraph.kt:823-844,876-884`).
- **Shows, and what decides it:** "Payment successful!", the amount the app sent (route argument), "Plan: N days" from the selected plan's length (offer days not added), the phone's date and the transaction id (`RenewalPaymentSuccessScreen.kt:67-94,166-259`; `RenewalPaymentViewModel.kt:80-103`).
- **Actions: button → handler → call:** "View details in the chat" → a fresh chat screen, which reloads the status (`RenewalNavGraph.kt:944-948`).
- **Defaults and ranges:** none.
- **Messages:** "Payment successful!" — **states what the system did**; it is shown with no server check after a kit `charged`.
- **Failure and status screens; polling:** none.
- **Ends as:** action: Customer app: pay online or by scan-to-pay code

### Interface: Customer app — Payment failed and retry (added by the author, 2026-10-10)
- **Reached from:** a kit failure, the processing timeout, a server failure status, or the pending timer (`RenewalNavGraph.kt:796-802,823-844,1005-1023`).
- **Shows, and what decides it:** "Payment failed! Any amount if debited will get refunded within 4-7 days." (`RenewalStrings.kt:878-880`) — **states what the system will do**; the refund is the legacy payment service's (not in the repos read).
- **Actions: button → handler → call:** "Retry payment" → a fresh payment method screen whose card creates a **new** transaction (`RenewalNavGraph.kt:968-979`; `RenewalPaymentMethodScreen.kt:156-161`).
- **Defaults and ranges:** none.
- **Messages:** as above.
- **Failure and status screens; polling:** none; the earlier transaction is not checked again.
- **Ends as:** action: Customer app: retry payment

### Interface: Customer app — Recharge options for the first recharge (pay-at-install arms) (added by the author, 2026-10-10)
- **Reached from:** a chat button with action `seeRechargeOptions` (`ChatViewModel.kt:1907-1914`; `ChatNavGraph.kt:550-552`); which arms' scripts send it is server-side.
- **Shows, and what decides it:** "Choose your first recharge", the location's plans with offer chips (`RechargeOptionsScreen.kt:111-197,217-437`; `RechargeOptionsStrings.kt:41-52`).
- **Actions: button → handler → call:** "Choose the ₹{price} recharge" → `PATCH booking/plan-info` with the plan and offer reward (`BookingViewModel.kt:3538-3560`; `BookingApiService.kt:186-190`) → the installation bill (`BookingNavGraph.kt:3441-3499`).
- **Defaults and ranges:** catalog capped at the booking flow's plan limit.
- **Messages:** "Taking you to the payment page..." (`RechargeOptionsStrings.kt:66-68`).
- **Failure and status screens; polling:** a failed save stays on the page with "Something went wrong, please try again".
- **Ends as:** not design-level: a booking or install screen for choosing or paying the first plan before or at install; the first plan reaches this workflow from address-to-install (core §8)

## Not this workflow
- `core/data/src/main/java/com/wiom/core/data/ab/ExperimentConfig.kt` — the generic
  `ExperimentConfig`/`Assignment` declaration schema `Experiments.kt` is built from. No
  workflow-specific content of its own; the one experiment it backs (`COST_BREAKDOWN_FLOW`) is listed
  in the experiment/remote-config section below.
- `core/common/src/main/java/com/wiom/core/common/config/FeatureFlags.kt` — `DYNAMIC_UI_ENABLED`,
  `SDUI_REMOTE_CONFIG_ENABLED`, `SDUI_ASSET_ONLY_SCREENS`, `CUSTOM_SERVER_SDUI_ENABLED`,
  `DEBUG_SKIP_SLOT_ACCEPT` are all booking-funnel SDUI-rendering switches (which screen's JSON comes
  from where, a QA-only slot-accept bypass). None gates a recharge/renewal screen.
- `core/common/src/main/java/com/wiom/core/common/sdui/repository/SduiRemoteConfigLoader.kt` —
  generic Firebase-Remote-Config reader for `sdui_{screenId}` keys, shared by every SDUI screen
  (`sdui_j2_cost`, `sdui_j2_payment`, education screens…). Holds no business logic and no fact
  specific to a recharge/renewal screen.
- `core/common/src/main/java/com/wiom/core/common/sdui/viewmodel/SduiScreenViewModel.kt` — the
  generic engine that loads/resolves/re-resolves any SDUI JSON template (form-validity derived keys
  like `user_detail_form_valid`, `address_form_valid`, `custom_ssid_valid`, `voice_phase` helpers).
  It drives many screens, most of which (location/serviceability, education, name/address capture)
  are outside this workflow, and the file itself names no renewal- or recharge-specific screen or
  field. The one screen it drives that this workflow does care about — `sdui_j2_payment`, the SDUI
  first-recharge pay screen most live customers (I3/J3) actually see — is asset/Remote-Config JSON,
  not Kotlin, and so has no code-level facts to report here; see `FeatureFlags.kt:40-64` for which
  screen ids are asset-pinned vs remote-first.
- `feature/booking/src/main/java/com/wiom/feature/booking/ui/offers/OfferCards.kt` — not a screen
  itself: it is the card-selection/ranking logic `BookingOffersScreen` and the (unopened)
  pay-at-install checkout consume. Its facts are folded into the Booking-offers-page row above.

## Not read
- `feature/chat/src/main/java/com/wiom/feature/chat/viewmodel/ChatViewModel.kt` — only the narrow
  slices around the `plansPage`/`openPlanPage` CTA dispatch (`:2040-2086`), `isVipOfferCustomer`
  (`:460`), and the `OpenVipMembership`/`OpenPlansPage`/`OpenFreeTrialCarousel` navigation events
  (`:360`) were read. The rest of this ~2000+-line file (message send/receive, voice mode, the sticky
  state's own polling/refresh, every other chat CTA action) was not traced.
- `feature/chat/src/main/java/com/wiom/feature/chat/navigation/ChatNavGraph.kt` — only the lines
  cited above (recharge/plans/VIP/offer routing) were read; the rest of this large nav graph (every
  other chat destination) was not opened.
- `core/data/src/main/java/com/wiom/core/data/repository/RenewalRepository.kt` and
  `OfferRepository.kt` — only the specific functions cited by file:line above
  (`restartMandate`, `cancelMandate`, `computeCouponDiscount`'s callers, etc.) were read; neither
  repository was read end to end, so other methods they expose may carry facts this reading missed.
- `feature/booking/src/main/java/com/wiom/feature/booking/ui/plans/RechargeOptionsScreen.kt` (the
  actual select-and-PATCH screen for the J4R first recharge, referenced repeatedly above) was never a
  seed-matched candidate for this interface pass and so was not opened at all — only its call site's
  surrounding comments in `BookingNavGraph.kt` were read.
- `RenewalStrings.kt`, `MigrationStrings.kt`, `PlanListStrings.kt` (remaining fields) — many string
  **keys** are cited by name throughout this file where their exact Hindi/English **values** were not
  opened; this is noted inline on each row ("values not opened").

## Experiment arms / remote config
- **`COST_BREAKDOWN_FLOW`** (`core/data/src/main/java/com/wiom/core/data/ab/Experiments.kt:349-409`) —
  decides which first-recharge screen a new booking case sees: G/H → First-recharge plan list (chat)
  row above (`Experiments.kt:43,136`); F → Variant F first-recharge plan selection row (now
  unreachable — F is not in the live `allowedVariantKeys`, `Experiments.kt:382-406`); J4N → Booking
  offers page row; J4R → Recharge price list row (`Experiments.kt:90-186`). Assignment is a Remote
  Config weighted split, key `BOOKING_FLOW_SPLIT_I3J4J5` (`AppRemoteConfig.kt:46-59`, parsed
  `RemoteConfigManager.kt:125-149`), default **empty** (unresolved, nothing latched). The compiled
  **default arm** when nothing else resolves is **J5N** (`Experiments.kt:363`), which maps to the J4R
  family's screens, not G/H or F.
- **`HIGH_RISK_RECHARGE_START_TIME` / `HIGH_RISK_RECHARGE_END_TIME`** (default `"22:00"`/`"06:00"`,
  `AppRemoteConfig.kt:5-6`; parsed `RemoteConfigManager.kt:85-86`) and **`INTERNET_ACTIVATION_TIME`**
  (default `"09:00"`, `AppRemoteConfig.kt:7`; parsed `RemoteConfigManager.kt:87`) — meant to decide
  whether the renewal bill's Pay button shows the "Your net starts in the morning" bottom-sheet row
  above, via `BillSummaryViewModel.shouldShowHighRiskWarning()`/`getInternetActivationHour()`
  (`BillSummaryViewModel.kt:382-393`). **Currently inert**: `shouldShowHighRiskWarning()` is
  hard-coded `return false`, so no value of these three keys can make the sheet appear in the
  current build.
- **`PLAN_SCROLL_MAX_SHOWS`** (default `2`, `AppRemoteConfig.kt:10`; parsed
  `RemoteConfigManager.kt:90`) — decides how many sessions see the Plans screen's one-time nudge
  scroll on load (`PlansViewModel.shouldShowPlanScroll`, `PlansViewModel.kt:65-73`), counted per
  install in `sessionManager.planScrollShownCount`.
