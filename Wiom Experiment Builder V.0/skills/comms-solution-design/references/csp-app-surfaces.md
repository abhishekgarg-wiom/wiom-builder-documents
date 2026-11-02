# CSP partner app: communication surfaces

**Contents:** Shape of the app · Surface inventory · Owning surfaces for money and rules · Home banner · Bell · Push · Destinations (page_name and URL routes) · CleverTap in-app · FPN · Suppression contexts · Analytics · Rules of thumb

**Source:** `wiom-tech/wiom-csp-app-apr09`, `origin/master` @ `f731c71`, read 29 Oct 2026. Paths are relative to the repo root; `app/...` abbreviates the app module's Kotlin source. Re-check against the current `master` before promising a surface or route. **Use `origin/master` by name.** In the local clone `origin/HEAD` points to `origin/main`, which was last updated 1 Jul 2026.

**Doctrine for this app:** the UAF (locked, see `uaf-rules.md`), plus these docs in the repo:
- `docs/Banner_System_Spec_v1_1_LOCKED.md`, cited as *Banner Spec §n*
- `docs/CT_INAPP_PLAN.md`
- `docs/BACKEND_SUPPORT_NOTIFICATIONS.md` (the backend contract)
- `docs/features/bell/FEATURE_STATUS.md`
- `docs/features/fpn-bubble/*`

The UAF's own `docs/features/attention-framework/` folder is **not on master**. It lives on the `attention-v1` / release-03 line. A copy is in `Wiom Design Builder V.0/doctrines/attention-framework/` in the builder repo.

## The shape of the app

There are **no bottom tabs**. A single **HOME shell** stacks, top to bottom:
1. a purple header (☰ drawer, bell)
2. the **Assurance Strip** (chips: quality, earnings, connections, exposure)
3. the pending-confirmation banner
4. the **home banner slot** (one visible, plus "+N more")
5. the **feed** (task cards)
6. the archive row

Toasts float at the bottom.

- **Drawer** (`WiomDrawer.kt:92-140`): Wallet (OWNER / MANAGER_PLUS only), NetBox, My Business (Team, My Network), Profile, Support, Logout.
- **Other graphs:** installation, NBREC, recharge (plus automation), wallet, netbox, pathshala, FAQ, agreement, SLA, settings, policies, bell, CI detail, exit, FPV contest, bonus assurance, banner tasks, archive, WebView.

## Surface inventory

| Surface | Status on master | UAF role | Server-controlled? | Key files |
|---|---|---|---|---|
| **Feed card** (TaskCard, BatchBlockCard, NbrecGroupCard; IncidentBlockCard always empty) | Live | Home feed: execution attention (§5a) | Yes, server-ordered `sort_index` | `HomeScreen.kt:600-690`, `TaskCard.kt:55-101` |
| **Home banner** | Live, HOME only | Alert that routes to the owning surface | Yes, `GET feed/banners` | `HomeApiService.kt:85`, `HomeScreen.kt:526-555`, `WiomBanner.kt` |
| **Bell** | **Shown in all builds**: the icon in `WiomHeader.kt` isn't gated, though `docs/features/bell/FEATURE_STATUS.md` says it's off in prod. **Whether the backend serves `GET /bell` in production is unconfirmed.** Make it a launch-blocking question before relying on the bell. Endpoint, badge and link also drift from the doc (below) | Cross-surface inbox (§5b) | Yes, `GET /bell` | `feature/bell/*`, `BellApiService.kt:16-22`, `WiomHeader.kt` |
| **Push** (FCM + CleverTap) | Live | Delivery bridge (§5c) | Yes | `app/.../WiomFirebaseMessagingService.kt:121-832` |
| **CleverTap in-app** | Live, **HOME only** | Campaign or notice on home | CleverTap dashboard | `CleverTapInAppListener.kt`, `HomeScreen.kt:185-212` |
| **FPN: full-page install-lead alert** (+ bubble) | Live | Dispatch-critical new work (§9) | Push + server state check | `WiomFirebaseMessagingService.kt:563-690`, `FpnStateCheck.kt:339`, `MainActivity.kt:783` |
| **Belief break: inform + quiz** | **Dormant.** `PendingBeliefBreakDto` is parsed; no screen, no `/belief-break/complete` call | Lifetime class A (§4a) | — | `HomeApiService.kt:945, 994` |
| **Proof-moment ledger row** | **Dormant.** `highlight` / `highlight_label` parsed, never rendered | Proof moment (§4a, PC-5) | — | `WalletApiService.kt:298` |
| **Daily deduction notice** (full screen) | Live, Remote Config gated | Owning-surface notice for money leaving the wallet | Server state | `MainActivity.kt:352`, `DeductionNoticeGate.kt` |
| **Toast** | Live, app-wide; dropped while backgrounded | Inline feedback, not attention | App | `ToastBus`, `GlobalToastHost`, `WiomToast.kt:97` (2s, or 8s with an action) |
| **Bottom sheets** (banner detail, all banners, Assurance drilldowns, FPN dismiss / nearby) | Live | Detail behind a tap | Mixed | — |
| **Dialogs** (PendingConfirmationBlocker, AutoConfirmed, ForceUpdate, CallLogPermission) | Live | Blocking states only | Mixed | — |
| **Coach marks** (My Business tour, carry-fee ☰ ring + drawer badge) | Live | Feature discovery | App | — |
| **WhatsApp** | Outbound `wa.me` links only; the CleverTap profile has `MSG-whatsapp=true`. That's set by the app, not chosen by the partner, so it isn't consent | Not a wired campaign surface. Proposing it is an open question for product / legal | CleverTap | — |
| SMS, App Inbox | **Absent** | — | — | — |

## Owning surfaces for money and rules

Campaigns, incentives and rule changes still need an owning surface (UAF §2). The bell, a CT in-app or a push can only point to it. For money, the owner is the module that already shows that money.

| Owning surface | Route | What it can carry without an app release | Don't use it for |
|---|---|---|---|
| **Earnings drilldown → Installation block** (Assurance Strip "कमाई" chip) | `/assurance/earnings`. This opens the sheet with the Installation block **collapsed**; only `?bonusExpand=true` exists, for the bonus block (`DeepLinkRouter.kt`). Opening Installation expanded is a build item | The backend-composed formula line `installation_formula_display`, built for several rates ("5 × ₹300 + 4 × ₹400 = ₹2,700"). It wraps with no line limit. The total comes from the ledger (`EarningsDrilldown.kt`, `HomeApiService.kt` `installation_block.formula_display`). **Limits** (see below) | — |
| Earnings drilldown → "बोनस (महीने के अंत में)" block | `/assurance/earnings?bonusExpand=true` | The month-end, **quality-gated** bonus | Campaign money. It would imply the quality gates apply |
| Bonus Assurance screen | `/assurance/bonus` | The quality bonus explanation | Campaign money, for the same reason |
| Wallet / ledger | `/wallet` | Credits and debits as rows (the proof-moment highlight is dormant). Entry types are fixed (`WalletModels.kt` `WalletEntryType`). The wallet's "bonus" filter groups `BONUS_CREDIT` with `FPV_RELEASED` (`WalletViewModel.kt`), so a campaign credit booked as `BONUS_CREDIT` would sit with the quality bonus. Label length limits are unmapped | Explaining a rule |
| NetBox drilldowns | `/netbox/...` | Carry fee, inventory, deductions | — |
| Task drilldown | `/task/<type>/{id}` | One task's state and action | Anything not tied to one task |

**Limits of the Installation block as an owner:**
- **Hidden until expanded.** The formula line renders only when the block is expanded (`EarningsDrilldown.kt` `InstallationBlock`). The first chip-open of a session expands and scrolls to the Carry fee block instead (`HomeViewModel.kt`, ~:5932-5944), and a bonus-at-risk state pulls the view to the Bonus block. Every pointer must say "open इंस्टॉलेशन" until an expand link (build item) ships.
- **It's a per-user formula.** Append campaign **rule text** as its own line after the existing formula. Don't fold campaign numbers into the formula until the credit is booked, because no surface may show a number that depends on undefined rules. A dedicated campaign-note field is the clean fix, and it's a build item that needs a release.
- **Hindi only.** The field has no English sibling.

**Who can see each owner (role coverage):** a CSP account has several logins (owner, managers).
- **Bell:** items are per `csp_id`, so every login on the account sees them.
- **Wallet:** OWNER and MANAGER_PLUS only (drawer).
- **Assurance chips:** whether the server sends the "कमाई" chip to MANAGER logins is unconfirmed. A link to a chip the login isn't served stays on Home silently (`HomeViewModel.kt`, ~:6104).

Before an attention surface points to an owner, check that every login that gets the pointer can open the owner. If you can't confirm it, that's a launch-blocking open question.

**Terms already taken:** "बोनस" means the month-end quality bonus in this app (`assurance_strip_labels_v1.0_hi_en.json`, `earnings.bonus_section`). Route a new incentive's name to language-agent.

## Home banner (Banner Spec + code)

- **Sources (Banner Spec §2):** runtime, OS-governed or task-governed. Every banner carries `derived_from`.
- **Banner guard (§2):** remove the banner. Is any information lost that isn't already in the feed or chips? **If yes, reject it.** A banner may only summarise existing state, never introduce new awareness. **Marketing campaigns and announcements therefore fail the guard.** Route them to CT in-app, the bell or push, not the banner slot.
- **Precedence (§3, §7):**

| Tier | Source | Examples | Dismissible? |
|---|---|---|---|
| P1 | Runtime blocker | Offline, stale data | No |
| P2 | OS structural blocker | `PAYOUT_BLOCKED`, `EXIT_ACTIVE` | No; clears when the OS state changes |
| P3 | OS warning | `SLA_AT_RISK`, `CAPABILITY_INTERVENTION` (no); `CUSTODY_ATTENTION` (yes); `ACTIVE_OUTAGE_MAJOR` (no) | Mixed |
| P4 | Task warning | `OVERDUE_EXISTS`, `ACTIVE_OUTAGE_MINOR` | Yes |
| P5 | Task info | `HIGH_UNSEEN`, `BATCH_LARGE` | Yes |

- **Dismissal (§6):** a dismissed banner re-surfaces only if its count **worsens**. That is tracked server-side; the code dismisses by id (`POST feed/banners/{id}/dismiss`) and doesn't send `dismissed_value`.
- **Layout (§13.3):** single line by default. Two lines (title over subtitle) only when the condition needs awareness *and* context, as with CI. One banner shows at a time, with "+N more" opening a read-only sheet.
- **Code drift:**
  - The payload is server-composed: `title_display`, `subtitle_display`, `priority_tier`, `severity` (INFO / WARNING / CRITICAL), `dismissible`, `deep_link`, `execution_candidate_ids`, `occurrence_number`.
  - The client shows the first banner sent and never re-sorts (`CachingTaskRepository.kt:277-316`). The backend owns the ordering.
  - There's no chevron, and dismiss is allowed from the sheet (`HomeViewModel.kt:6214`).
- **Tap:** NONE, NAVIGATE or OPEN_DETAIL. `deep_link` goes through `DeepLinkRouter`. Counting banners open `banner_tasks`.
- **Events:** `banner_opened`, `banner_dismissed`, `banner_more_tapped`, `banner_tasks_opened`.
- **Don't trust the portal:** the Home-Banner-States portal (`docs/features/home-banner/index.html`) says "no stacking, no +N more". That contradicts both the locked spec and the code, so ignore it for rulings.

## Bell

- **Spec (UAF §5b, PC-1/2/6/8):** see `uaf-rules.md` §6.
- **Code:**
  - `GET /bell` and `POST /bell/{id}/read`. Not `/bell/items`, and the badge doesn't come from `bell_unread_count`.
  - Fields (`BellApiService.kt` `BellItemDto`): `id`, `csp_id`, `event_id`, `event_type`, `source_class`, `title_display`, `subtitle_display`, `body_display`, `deep_link`, `is_read`, `grouped_count`, `group_key`, `created_at`, `updated_at`.
  - **Items are per `csp_id`.** That makes a per-account cap enforceable on the bell, and means every login on the account sees the item.
  - **Length limits:** the inbox renders **only the title and subtitle, 2 lines each, with an ellipsis** (`BellInboxScreen.kt`, `maxLines = 2`). `body_display` is parsed but **never rendered**, so don't send one. Anything longer must live on the owning surface the item links to.
  - Tapping marks the item read and routes through `DeepLinkRouter`. The badge refreshes on HOME start and feed load (`HomeViewModel.kt:1628`).
  - No pagination. **No bell-specific analytics**: only `deeplink_clicked` fires.
- **Bell `deep_link` must be a router path** (`/wallet`, `/task/install/{id}`). The doc's example format (`wallet_graph`, `task_drilldown/...`) dead-ends on Home.
- A new bell item type needs `source_class` admission per the UAF. The grouping key is server-set.

## Push

- **Three rails** (`WiomFirebaseMessagingService.kt`):
  1. **CleverTap** (`wzrk_*`, :153):
     - `pn_type=ES_INSTALL_CANDIDATE_CREATED` → FPN.
     - `COMP_CONNECTION_CREDIT_ISSUED` → tray notification opening the wallet.
     - Anything else → `showCtNotification` (:832). Fields: `nt` / `nm` (title / body), `wzrk_cid` (channel), `page_name` + ids (top level or inside `wzrk_ck`), `wzrk_dl` (URL). `page_name` wins over `wzrk_dl`. **No image, no expiry.** With no `wzrk_cid`, the channel defaults to `csp_l2b_sound` (:835-836).
  2. **Legacy** `jsData` = `rohit_new_install` / `fpn_notification` → FPN.
  3. **Generic task notification** (`title_hi`, `body_hi`, `task_id`, :697). **`task_id` is never read on tap**, so it only opens the app.
- **Logged out:** pushes are dropped and `pn_ignored_logged_out` fires.
- **Channels** (`WiomCspApplication.kt:427-482`), all **IMPORTANCE_HIGH**:
  - `wiom_task_alerts`: `tone_one` sound plus vibration
  - `wiom_fpn`: bypasses DND, shows on the lock screen
  - `csp_l2b_sound`: the CleverTap default
  - `csp_belief_break`
- **There is no silent or low-importance channel.** UAF Level 2a (silent push) **can't be delivered today.** Every push lands as 2b. A 2a ruling needs a new channel: name it as a build item.
- **Backend contract gap:** `attention_level`, `belief_break`, `deep_link` and `POST /push/register` from `BACKEND_SUPPORT_NOTIFICATIONS.md` are not implemented. The token goes to CleverTap only (TODO at :117).
- **No client-side de-duplication or expiry** for ordinary pushes. Caps are CleverTap-side.
- **Events:** `pn_delivered`, `pn_clicked` (sent straight to CleverTap, not through the tracker).

## Destinations

**`page_name` values (push KV and CT in-app buttons; `CtPageName` enum).** The path is `MainActivity.parsePageNameFromIntent` (:542), then `PendingRouteBus`, then `HomeViewModel.openPage` (:3524).

| `page_name` | Needs | Lands on |
|---|---|---|
| `INSTALL_TASK_DRILLDOWN`, `RESTORE_TASK_DRILLDOWN` | `execution_id` | Task drilldown |
| `DEVICE_DETAIL` | `netbox_id` / `device_id` (else NetBox home) | Device detail |
| `LOSS_BATCH_SUMMARY`, `SD_DEDUCTION_SUMMARY` | `batch_id` | Summary |
| `RECHARGE_CUSTOMER_LIST`, `NBREC_LIST`, `WALLET_HOME` | — | List or wallet |
| `BELIEF_BREAK_*` | — | Logs and stays on HOME (dormant) |

Known breaks:
- `NETBOX_RECOVERY_TASK_DRILLDOWN` has no `openPage` branch and stays on HOME.
- `NBREC_LIST` is rejected for CT in-app because it isn't in the enum.
- In-app buttons don't forward `netbox_id` or `pn_type`.

**URL deep links** (`DeepLinkRouter.kt:326-494`, host `csp.wiom.in` or a relative path). Used by the bell, banners and `wzrk_dl`.

| Area | Paths |
|---|---|
| Home and money | `/home`, `/wallet`, `/recharge`, `/recharge/customers` |
| NetBox | `/netbox`, `/netbox/carry-fee-detail/{cohort}`, `/netbox/inventory/{bucket}`, `/netbox/deduction-breakdown[/pickup-failed]?batch_id=`, `/netbox/deduction-notice`, `/netbox/pickups`, `/carry_fee_detail/{cohort}` |
| Business and account | `/team`, `/business[/network]`, `/network`, `/profile`, `/support` |
| Assurance chips | `/assurance/quality`, `/assurance/earnings[?bonusExpand=true]`, `/assurance/connections`, `/assurance/exposure`, `/assurance/bonus` |
| Programs and enforcement | `/fpv-contest`, `/exit[/status]` |
| Tasks | `/task/install/{id}`, `/task/service/{id}`, `/task/netbox-recovery/{id}` |
| Anything else | Other https URLs open in the in-app WebView. Unmatched paths fall back to Home |

**There's no route for** policies, CI detail or Pathshala by URL. Check `DeepLinkRouter.kt` before promising one; a missing route is a build item.

## CleverTap in-app (CT_INAPP_PLAN + code)

- **When:** suspended at boot (`WiomCspApplication.kt:199-204`). Resumed only while HOME is started, suspended on HOME stop (`HomeScreen.kt:185-212`). Also suspended for force update (`MainActivity.kt:495-496`) and FPN intent launches (`:694-695`).
- **Templates:** CleverTap's default renderer only. No custom or HTML templates. App Inbox is out of scope. **Length limits:** none set by the app; the CleverTap template decides (unknown, so ask).
- **CTA routing:** only via button KV `page_name` from `CtPageName` (`core/common/.../notifications/CtPageName.kt`), plus `execution_id`, `batch_id`, `deadline_at`.
  - CT_INAPP_PLAN §7 also lists `WALLET`, `EARNINGS_LEDGER`, `CI_BANNER`, `NETBOX`, `ASSURANCE_STRIP`, `EXIT` and `CSP_PROFILE` as *reserved, not yet wired*. They aren't in the enum and are ignored silently, so never configure them.
  - **There is no `page_name` route to the Earnings drilldown, policies or CI.** A button without a valid `page_name` simply closes the in-app. Pointing it at an owning surface that isn't in the enum is a build item.
  - **Untested alternative:** a CleverTap button can open a URL itself. The manifest declares App Links for `https://csp.wiom.in` with `autoVerify`, so a URL such as `https://csp.wiom.in/assurance/earnings` could reach `DeepLinkRouter`. But verification fails silently until `assetlinks.json` is live (manifest note D-02), and the tap may then open a browser. Use it only after testing on a release build.
- **Caps:** **none in the app.** Frequency caps and targeting are set in the CleverTap dashboard, so the spec must state them for whoever configures the campaign.
- **CleverTap's "user" is a login, not an account.** The profile `Identity` is the login's `userId` (`CleverTapAnalyticsTracker.kt`, ~:99). So a CleverTap "once per user" cap means once per login, and a CSP with three logins could see an in-app three times. To get once per CSP account, either:
  - target one role (for example `Role = OWNER`), or
  - have the backend write the eligibility property to one chosen login only.

  Otherwise state in the spec that the cap is per login.
- **Events:** `InApp_Shown`, `InApp_Dismissed`, `InApp_Button_Clicked` (PascalCase, the one exception to the naming convention).
- **Known leaks:**
  - **Over a lead alert (confirmed in code).** In-apps are suspended only when the FPN comes in through an intent launch (`MainActivity.kt` :694-695). The backstop check raises the same overlay through `FpnStateCheck.fire` (:256, `fpnEventBus.emit` :268) **without** suspending in-apps. That backstop runs on every app foreground (`MainActivity.onResume`, ~:516-521), the same moment a `home_viewed`-triggered in-app fires. So **every CSP in-app ruling carries a standing build item:** suspend in-apps on the backstop path too (an app release). Until it ships, an in-app can cover a new-work alert. Skip the in-app, or accept that risk explicitly in the spec.
  - **Over Home's own sheets and drawer,** because those don't stop HOME.

## FPN: full-page install-lead alert

- **What it is:** dispatch-level new work (UAF §9). **It is not a campaign surface.**
- **Fallback chain:** foreground launch → overlay service (`FpnOverlayService`) → max-priority full-screen-intent notification that stays until handled.
- **Gating:** a server state check first. Only AWAITING_SLOT_PROPOSAL, AWAITING_TECHNICIAN_ASSIGNMENT and AWAITING_CSP_ACCEPTANCE qualify.
- **Forms:**
  - AWAITING_CSP_ACCEPTANCE → the bubble (Remote Config `bubble_cohort`) or `BookingFpnOverlay` (accept / decline)
  - otherwise → `FpnOverlay` (× close, Schedule CTA)
- **Sound:** volume forced to max, up to 30 minutes. The bubble silences after 30 minutes or on a volume press.
- **De-duplication and backstop:** `FpnShownStore` keeps the last 50 task ids. A backstop check runs on app open, login and feed refresh, debounced to 30s.
- **Events:** `fpn_delivered`, `fpn_action_taken`, `fpn_render_failed`, `fpn_bubble_expanded`, `fpn_bubble_silenced`.
- **Ruling:** never propose an FPN for a communication. If a brief asks for a "full page", it's either a belief break (Class A, currently dormant, so it needs a build) or it doesn't qualify (§9).

## Suppression contexts

Force update · an active FPN · OTP and camera flows (CT_INAPP_PLAN) · logged out (pushes dropped) · app backgrounded (toasts dropped) · CT in-app outside HOME · runtime banners (P1) take the banner slot.

## Analytics

- **Interface:** `AnalyticsTracker.track(eventName, key, props)` (`core/data/.../AnalyticsTracker.kt:8`). Names live in `Events` (:64), props in `EventProps` (:493).
- **Naming:** snake_case.
- **Bound implementation:** only `CleverTapAnalyticsTracker`. It auto-attaches `module` and `screen`, journals to `CtEventJournal`, and adds a Crashlytics breadcrumb. `FirebaseAnalyticsTracker` exists but is unused.
- **Existing attention events (reuse first):** `pn_delivered`, `pn_clicked`, `fpn_*`, `banner_opened`, `banner_dismissed`, `banner_more_tapped`, `banner_tasks_opened`, `deeplink_clicked`, `sheet_opened`, `screen_viewed`, `InApp_*`.
- **Gap:** the bell has no impression or open events. Name new ones if the brief's metric needs them.
- **Free attribution, no release needed:**
  - `deeplink_clicked` carries the raw `deep_link`, and the router ignores unknown query params (`DeepLinkRouter.kt`, ~:262-265).
  - So adding a campaign tag to a bell item's link (for example `&cmp=diwali_2026`) attributes bell taps without a release.
- **What doesn't fire:**
  - `strip_chip_opened` fires on chip **taps** only, not when a deep link opens the chip (`HomeViewModel.kt`).
  - No event fires when an Earnings block is expanded. Adding one is a build item.

## Rules of thumb for rulings

1. **Work now:** feed card. **Notice and route:** bell. **State truth:** owning surface, plus a banner only if it passes the guard. **Background reach:** push into the same object.
2. **Announcements, campaigns, incentives, policy notices:**
   - The owner is the module surface that holds the money or rule (table above).
   - The attention surfaces are the bell, optionally a CT in-app on HOME (once per account; see CleverTap identity). The in-app can't link to most owners (see above), so its copy names where to look, for example the "कमाई" chip. It also needs the backstop-FPN suppression fix first (see Known leaks).
   - The order: owner live → bell → in-app at least 48 hours later, only for users who haven't reached the owner (`uaf-rules.md`, campaign row).
   - The owner goes live before either, and the bell item ends with the offer.
   - **No push** until a silent channel exists (§8a campaign row, DQ-4). After that, one 2a push per campaign if the miss cost is "misses a gain" or worse; never 2b.
   - **Never the banner slot** (it fails the guard), and never an FPN.
3. **A belief break or proof moment** needs a build first: the screen and the complete call, or the ledger decoration. State that cost.
4. **Silent push (2a)** needs a new notification channel, which needs an app release.
5. **A deep link not in the tables above** needs a route in `DeepLinkRouter` or `openPage`. A CT in-app destination needs a new `CtPageName` value.
6. **Caps** live in CleverTap (in-app and push) or the backend (bell, banner). **The app enforces almost none.**
7. **CleverTap and the bell don't share state.** Tapping one can't clear the other unless the backend owns eligibility and writes it to the CleverTap profile.
8. **Push follows the §8a table,** including the campaign / incentive row added by DQ-4b. Any scenario still not in the table needs a product decision and a table update first.
9. **"Per user" means per CSP account (CSP id),** not per login. A CSP account may have several logins (owner, managers).
   - The bell enforces it (items carry `csp_id`).
   - CleverTap doesn't: its identity is the login. Target one role, or have the backend write the eligibility flag to one login.
   - Check role coverage for every owner a pointer links to.
