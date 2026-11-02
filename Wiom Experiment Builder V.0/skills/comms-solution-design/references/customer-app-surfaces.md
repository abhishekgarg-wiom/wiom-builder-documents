# Customer app: communication surfaces

**Contents:** Customer states · Shape of the app · Surface inventory · Chat message · Push · Deep-link routes · Suppression contexts · Analytics · Cohorts and experiments · Length limits and copy owner · Rules of thumb

**Source:** `wiom-tech/customer-app-kotlin`, `origin/main` @ `f3b07c5`, read 29 Oct 2026. Paths are relative to the repo root. Re-check against the current `origin/main` before promising a surface or route; the app changes weekly. Line numbers drift, so cite the file and symbol as well.

**Doctrine for this app:** the Customer Adoption Doctrine (`customer-adoption-doctrine.md` in the `wiom-design-ux` skill: `Wiom Design Builder V.0/skills/wiom-design-ux/` in the builder repo, or the installed skill; its source is Ashish's "Customer App Design Philosophy" Google Doc) comes **first**. The UAF also governs this app, through the customer mapping in `uaf-rules.md` [DQ-2]: chat as owner, band mapping, push rules. Where the two disagree, the Customer Adoption Doctrine wins.

## Customer states the app knows

`CustomerStatus` (`core/model/.../RenewalModels.kt`) is ACTIVE, GRACE, ROUTER_REFUND_ORDER_CREATED, ROUTER_REFUND_ORDER_PROCESSING, ROUTER_REFUND_ORDER_FAILED, ROUTER_REFUND_ORDER_COMPLETED or UNKNOWN. **There is no Welcome Internet or trial state.** Anything that depends on "on Welcome Internet", or on its end date, must be decided by the backend and carried in the message payload; the app can't derive it.

## The shape of the app, in one paragraph

After booking, **home is a chat thread** (`ChatRoute.ChatScreen`). From the top: an app bar (Manage, a rewards gift icon, a voice toggle), a state-derived status header, the thread, and the input. There is **no bottom nav, no bell or inbox, no image banner or carousel, and no generic full-page or belief-break template.** Before booking, the home is SplashHome (SDUI `location_home`), then serviceability, then a booking funnel whose screens are partly server-driven (SDUI). There is one activity with Compose navigation (`app/src/main/java/com/wiom/app/MainActivity.kt:76`, `AppNavGraph.kt:46-54`).

**What this means for design:** the original brief's four channels (in-app PN, belief-break full page, home banner, bell) are **CSP-app surfaces**. On the customer app, most communications become a **chat message**, optionally bridged by a **push**. Anything else is a build request.

## Surface inventory

| Surface | Status | Server-controlled? | Use for | Key files |
|---|---|---|---|---|
| **Chat message** (Message Orchestrator) | Live | Yes | **Default owning surface** for status, education, offers, reminders, support. Under the customer mapping it does the home feed's and the bell's jobs [DQ-2] | `core/model/.../ChatModels.kt:13-55`, `feature/chat/.../viewmodel/ChatViewModel.kt:1793-2540` |
| **Status header** ("sticky banner" under the app bar) | Live | **No**, derived locally from booking or customer status | Permanent state truth only (analogue of UAF class C). Not usable for campaigns without a code change | `feature/chat/.../ui/ChatScreen.kt:303-315, 766-830`, `ChatViewModel.kt:707-714, 1282-1333` |
| **Push** (CleverTap-rendered) | Live, narrow | Yes, via CleverTap campaigns or journeys | Delivery bridge into a chat message or one of the 3 deep-link routes | `app/.../WiomFirebaseMessagingService.kt:25-32` |
| **CleverTap in-app** | **Dormant.** The SDK would auto-render stock templates; no app hooks | Yes (CleverTap dashboard) | Avoid until wired. There is no screen targeting, no KV CTA handling and no suppression | `app/.../WiomApplication.kt:131` |
| **WhatsApp / SMS** | From CleverTap's side only | Yes | **Not usable until consent is settled.** The app sets `MSG-whatsapp` and `MSG-sms` to true for everyone at login. That isn't the customer's choice, so proposing either is an open question for product / legal | `core/data/.../CleverTapProvider.kt:31-35` |
| **Reward celebration overlay** + gift-icon unread dot | Live, hardcoded | Triggered by a chat message with CTA `viewRewardsPage` | Reward reveal only | `ChatViewModel.kt:301-327, 1756-1763`, `ChatScreen.kt:526-547` |
| **VIP membership interstitial** | Live, hardcoded | Coupon-driven | Before Plans while a live `VIP10` coupon exists. A live campaign offer outranks it | `core/model/.../RenewalModels.kt:180-187`, `ChatViewModel.kt:2060-2075` |
| **FreeTrialCarousel** (3 slides, full screen) | Live, hardcoded | No | Pay-as-you-go migration explainer for eligible users | `feature/renewal/.../ui/FreeTrialCarouselScreen.kt` |
| **SDUI dialog / toast / snackbar** | Live, **booking funnel only** | Yes (Remote Config `sdui_{screenId}`) | In-funnel messages for pre-booking users | `core/common/.../sdui/engine/SduiActionHandler.kt:52-117` |
| **Bottom sheets** (installation rating, Wiom TV promo, save contact) | Live, hardcoded | Partly (TV promo behind Remote Config) | Their specific moments only | `ChatNavGraph.kt:729-755`, `feature/booking/.../UnserviceableScreen.kt:141` |
| **Play in-app review** | Live | No | Fires after any rating on SelfieShared, with no score gate | `feature/installation/.../InstallationNavGraph.kt:738-750` |
| **Force update / No internet / Something went wrong** | Live | Remote Config min version | System states; they suppress everything else | `AppViewModel.kt:122-131`, `MainActivity.kt:337-343` |
| Notification inbox / bell / App Inbox | **Absent** | — | Build request | — |
| Image banner / carousel on home | **Absent** | — | Build request | — |
| Belief-break or generic full-page template | **Absent** | — | Build request. The doctrine's Stage 4 "Model Confirmation" says clarify and continue, **never test or block**, so a UAF-style mandatory quiz doesn't transfer | — |
| NightRechargeBottomSheet, MorningReminder | **Dormant** (`shouldShowHighRiskWarning()` returns false) | — | — | `feature/renewal/.../BillSummaryViewModel.kt` `shouldShowHighRiskWarning` (~:388-392) |
| SpecialOfferDialogE / I | **Dormant** (variant not in the live split / no call site) | — | — | `feature/booking/.../ServiceableScreen.kt:200-203` |

## Chat message: the main surface

- **Payload:** `work_flow`, `intent`, `state`, `type`, `isCtaActive`, `content{text, image_url, video_url, timestamp, contact_info, call_info}`, `ctas[{label, icon, action}]`, `context_vars`.
- **Fetching:** `GET v1/messages` and `v1/messages/new` (`core/network/.../MessageOrchestratorApiService.kt:18-33`).
- **Real-time:** a Firestore listener on `message_notifications/{mobile}` (`core/data/.../FirestoreRepository.kt:21-40`). New messages reveal with typing dots and are also fetched when the user returns to chat.
- **CTA actions are a closed list** (~45) in `ChatViewModel.onCtaClick` (`:1793-2540`). Among them:
  - plans: `openPlanPage` / `plansPage`
  - account: `paymentHistoryPage`, `myCouponsPage`, `viewRewardsPage`
  - router: `whereToSubmitRouter`, `enterUPIID`
  - Wi-Fi: `netPasswordScreen`, `openAndroidWifiSettings`
  - support: `helpSectionPage`, `createNewTicket`, `reopenTicket`, `complaint_*`, `launchKeypadWithPreFilledNumber`
  - other: `openInstallationRatingScreen`, `sendMessage`, `exitApp`

  **A new destination is a code change.**
- **Don't use the booking-flow first-recharge actions** (`openFirstRechargePage_g`, `openFirstRechargePage_h`, `confirmFirstRechargePage_h`, ~:1897-1925). They belong to the booking funnel's arms, not to a recharge after install, even though their names match "first recharge".
- **Plans variants aren't interchangeable** (`ChatViewModel.onCtaClick`, `"openPlanPage", "plansPage"` branch ~:2032-2086):
  - `plansPage` fires `recharge_cta_clicked`. It sends VIP10 coupon holders with no visible offer to the VIP interstitial first.
  - `openPlanPage` skips the interstitial and fires `migration_education_cta_clicked`.
  - Both send MIGRATION_ELIGIBLE customers to FreeTrialCarousel.

  Pick one deliberately and say why.
- **Frequency and dismissal:** there is no app-side frequency or dismissal framework. Messages persist in history. Caps, de-duplication and expiry must be **server-side in the Message Orchestrator**, so specify them there.
- **Removal:** there are only two levers.
  - The server's `isCtaActive` flag on a message.
  - A newer message: when a fetch brings a new message, the app turns off **every** older active CTA (`ChatViewModel.kt` ~:1003-1011).

  So any later message from any workflow disables this one's button. Plan for that in collisions.
- **No direct way into Plans before the plan ends.** Manage has no Plans entry: its items are AutoPay, Coupons, SSID, password, payment history, return router, Help and Logout. A coupon redeem from Coupons may lead on to Plans (unverified). The status header's "Recharge" CTA appears only in the INTERNET_INACTIVE state (GRACE or refund). So for an active customer, a disabled chat button leaves no obvious route to Plans until the plan ends. Say this in the spec's fallback, and raise a route as an open question if the comm depends on it.
- **Events:**
  - **Impression:** `message_from_wiom_delivered`, property `workflow_triggered`. It fires once per distinct workflow per fetched batch (`ChatViewModel.kt` ~:1116-1127).
  - **Tap:** `wiom_message_cta_clicked` (`Events.kt:742`). It carries only `cta_text`, with **no workflow or message id**, so it can't attribute a tap to one campaign. Adding `work_flow` and `message_id` is an app build item.

## Push: what's possible

- **Background only:** `if (isAppInForeground()) return` drops pushes while the app is open (`WiomFirebaseMessagingService.kt:25-32`). Never rely on a push to reach a user who is in the app.
- **Format:** only CleverTap-format data payloads render. Title, body, image, deep link (`wzrk_dl`) and channel (`wzrk_cid`) are whatever CleverTap's renderer supports. **The app reads no custom KV.**
- **Channel:** one, `default_channel` "WIOM Notifications" at `IMPORTANCE_DEFAULT` (`WiomApplication.kt:225-233`). On Android that **plays a sound but doesn't show heads-up**. There's no silent channel, no transactional vs promotional split, and no high-priority channel. So every push lands as **sound, no heads-up**: between the UAF's 2a and 2b, not 2a. For that reason a push is allowed only for bands 1–3, or when the miss cost is losing service or money [DQ-2]. A silent reminder needs a new channel, which is an app release.
- **Push-tap analytics:** use CleverTap's own Notification Sent / Viewed / Clicked events. The app's `deeplink_clicked` fires **only** for links carrying `wiom_flow` (`MainActivity.kt` `trackDeeplinkClicked`). `deeplink_navigation` fires only for the 3 navigable routes, once consumed. A push with no deep link fires neither.
- **Permission:** `POST_NOTIFICATIONS` is asked on every launch on Android 13+, with no explainer (`MainActivity.kt:192`). Assume a share of users have push off. WhatsApp or SMS is the fallback reach.
- **App-scheduled trigger pattern:** WorkManager fires a **CleverTap event**, and a CleverTap journey sends the push (`feature/booking/.../notification/NotificationEventScheduler.kt:41-63`, `BookingReminderWorker.kt:19-21`, event `send_cost_breakdown_notification`). Reuse this when timing depends on a user-chosen date.

## Deep-link routes (push, in-app, links)

- **Accepted links:** `wiom://`, `https://wiom.app.link` (Branch), `app.i2e1.in`, `app.wiom.in` (`app/src/main/AndroidManifest.xml:55-84`).
- **Parsing:** the route comes from `utm_campaign`, otherwise the last path segment, lowercased, and must be in `NAVIGABLE_ROUTES` (`core/data/.../deeplink/DeepLinkManager.kt:219-220, 326-329, 387`).
- **Handling:** `feature/chat/.../navigation/ChatNavGraph.kt:177-254`.

| Route | Opens | Only if |
|---|---|---|
| `planpage` | FreeTrialCarousel (migration-eligible) or `PlansScreen(fromOffer)` | `canRecharge`: status ACTIVE / GRACE / ROUTER_REFUND_ORDER_CREATED. These gates differ from the chat button's: the `plansPage` / `openPlanPage` chat actions only refuse ROUTER_REFUND_ORDER_COMPLETED, by sending the `recharge_service_not_available` workflow |
| `returnboxpage` | RouterRecovery | Customer can renew and has no pickup ticket |
| `addupipage` | RouterRecoveryUpi | Deposit > 0, a pickup ticket exists, no UPI saved |
| anything else, or ineligible | Stays on chat, **silently** | — |

- **Fallback:** the silent stay on chat is the built-in fallback for every route. Design the chat message the user lands on so that this fallback makes sense.
- **Unwired:** `couponId` and `uniqueSessionId` are parsed but never used.
- **Other parameters:** UTM values are written to the CleverTap profile. `wiom_flow` forces a booking arm. `web_payment_variant=pay_in_app` triggers the web-to-app payment handoff.
- **Events:** `deeplink_clicked` (only for `wiom_flow` links) and `deeplink_navigation` (only for the 3 routes) (`Events.kt:719, 1007`). See the push section.

## Suppression contexts (what overrides a communication)

Force update (blocking), no internet, Something went wrong (HTTP 500), a pushed app being in the foreground (the push is dropped), an ineligible deep link (silent stay on chat). A live campaign offer outranks the VIP interstitial.

## Analytics

- **Fan-out:** events go to CleverTap, Firebase, Meta and Branch with de-duplication and common properties (`page_name`, `flow`, `funnel_step`) (`core/data/.../analytics/internal/AnalyticsTrackerImpl.kt:55-83`). There's also a CleverTap-only call, `trackCleverTapOnly` (`:90`).
- **Suffix:** Firebase and Meta names get a `_2610` suffix.
- **Where:** constants in `core/data/.../analytics/Events.kt`, plus the legacy `AnalyticsConstants.kt`.
- **Naming:** snake_case: `<screen>_page_loaded`, `<action>_cta_clicked`, `*_shown`, `*_success_page_loaded` / `*_failed_page_loaded` (`claude_context/agent_app_event_instructions.md:29-70, 149-164`).
- No Mixpanel. Sentry and Crashlytics for errors.

## Cohorts and experiments

- **Remote Config:** one JSON blob, `customer_kotlin_app_config`, refetched at most hourly at app start (`core/data/.../config/RemoteConfigManager.kt:36-124`). It has **no comms or banner keys today.**
- **Live experiment:** only `cost_breakdown_flow` (booking arms), a weighted Remote Config split (`core/data/.../ab/Experiments.kt:642-644`).
- **Dormant but ready:** a CleverTap Variables path (`ab_exp_<key>_variant`, `AbManager.kt:128-160`). No experiment uses it yet. The assigned variant is attached to every event (`CommonPropertiesProvider.kt:109`).
- **For a comms experiment,** make **one assignment upstream** (backend, at eligibility). Write it once, then have every channel read it: the Message Orchestrator for chat, and a CleverTap profile property for the push segment.
  - Never split separately in CleverTap and the Message Orchestrator. A chat-plus-push treatment would then leak holdout users into one channel.
  - Don't use Remote Config or CleverTap Variables for the split: both assign on the client.
  - The holdout receives nothing from this campaign on any channel.

## Length limits and copy owner

- **Lengths:** the code sets no limits for chat text, CTA labels, or CleverTap push title and body. Write "unknown" and ask tech for the Message Orchestrator and CleverTap limits.
- **Copy owner:** standalone customer-app strings are outside copy-agent's scope. Until the Design lead names an owner, that's an open question.
- **Terms:** "Welcome Internet" appears nowhere in the app's strings. Route the customer-facing term to language-agent.

## Rules of thumb for rulings

1. Owning surface = the **chat message** for almost everything. Its own CTA goes to the action screen. The status header owns state truth but isn't server-controlled.
2. Push = a background-only bridge that **makes a sound**. It lands on chat (no deep link) or one of the 3 routes. Allowed only for bands 1–3, or when the miss cost is losing service or money [DQ-2].
3. A banner, inbox, full-page or new route request = a **build cost**. Name it in the spec, and check it against the doctrine's "every screen removes one barrier" test.
4. No quiz or blocking verification (Stage 4: clarify, never test or block). No fake urgency, no discount framing (Price Integrity, whatever Finance decides), no promise ops can't keep.
5. Caps and expiry live server-side (Message Orchestrator or CleverTap), not in the app. Any later chat message disables this one's CTA.
6. One upstream cohort assignment for every channel. No WhatsApp or SMS until users give a real opt-in. After that, they're delivery bridges at most 2a and count in the touch cap [DQ-8, DQ-9].
