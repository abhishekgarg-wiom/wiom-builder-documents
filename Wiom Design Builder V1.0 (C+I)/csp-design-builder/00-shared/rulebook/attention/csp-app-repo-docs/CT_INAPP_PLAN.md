# CT-INAPP-PLAN — CleverTap In-App Notifications (Phase 1.5)

**Status:** Approved, ready for implementation
**Author:** Architecture review, May 2026
**Scope:** Wire CT in-app notifications with HOME-only allowlist + CTA routing through the existing page-name infrastructure.
**Prerequisite:** CT-APP-PLAN v2.0 (`docs/CT_APP_PLAN_v2.0.md`) — already merged. This builds on top of that foundation.

---

## 1. Why this work

CT-APP-PLAN v2.0 is merged. The CleverTap foundation is in place:
- SDK 7.2.0 on the classpath
- `ActivityLifecycleCallback.register(this)` is the first statement of `WiomCspApplication.onCreate()`
- The `csp_l2b_sound` and `csp_belief_break` channels are created via the SDK helper
- Push routing flows through `MainActivity.parsePageNameFromIntent` → `pendingPageRoute: MutableStateFlow<PendingRoute?>` → HOME's `savedStateHandle["pending_page_route"]` → `HomeViewModel.openPage(pageName, executionId, batchId)`
- `CtPageName` enum (16 values) is shared in `core/common/notifications`

That foundation means CT in-app notifications **already render** on whatever activity is in foreground when a campaign triggers. Three things are missing:

1. **No CTA routing.** A user tap on an in-app button has no listener wired, so dashboard authors have no way to send the user to a specific page. Without this, in-apps are a one-way "show + dismiss" surface.
2. **No suppression discipline.** Marketing wants in-apps to render **only on HOME** — never on auth/OTP, camera/scanner, force-update modal, or FPN full-screen flows. Today the SDK will render them anywhere the user is.
3. **No custom analytics on in-app render/dismiss.** The app's analytics layer should reflect in-app exposure independently of CT's auto-events.

## 2. Outcome after Phase 1.5

- Marketing/CRM can author an in-app campaign in the CleverTap dashboard.
- The user sees the modal/banner only when on HOME.
- Tapping a CTA with KV `page_name=INSTALL_TASK_DRILLDOWN, execution_id=INS-1041` routes to the same drilldown a push would.
- In-apps never appear during OTP entry, camera capture, force-update, or FPN.
- Three custom events flow into CT analytics: `InApp_Shown`, `InApp_Dismissed`, `InApp_Button_Clicked`.

## 3. Approved decisions (do not re-litigate)

| Decision | Choice | Notes |
|---|---|---|
| CTA contract | Custom KV pairs on the button | Author sets `page_name`, `execution_id`, `batch_id`, `deadline_at` as KV pairs. App listener reads them. No `wiomcsp://` URL scheme for in-apps. |
| Suppression model | Allowlist (HOME-only) | In-apps suspended by default at boot; resumed only when HomeScreen is in STARTED state AND no force-update dialog is up AND not on the FPN lock-screen path. |
| Analytics on show/dismiss | Custom `pushEvent` calls | `track("InApp_Shown")`, `track("InApp_Dismissed")`, `track("InApp_Button_Clicked")` alongside CT's auto-events. |
| Routing reuse | Same `CtPageName` enum + `HomeViewModel.openPage` as push | One routing path, two entry points. No in-app-only enum cases. |
| HTML / custom templates | Out of scope | Default CT renderer only. |
| App Inbox | Out of scope | Already out-of-scope per CT-APP-PLAN v2.0 §10. |

## 4. Critical files to modify

| File | Change |
|---|---|
| `core/common/src/main/java/com/wiom/csp/core/common/notifications/PendingRouteBus.kt` (NEW) | Hilt singleton wrapping a `MutableStateFlow<PendingRoute?>` so MainActivity (push path) and the in-app listener share one channel. |
| `app/src/main/java/com/wiom/csp/CleverTapInAppListener.kt` (NEW) | Single class implementing CT's show/dismiss listener and button-click listener. Pushes analytics, validates `page_name` against `CtPageName`, publishes to `PendingRouteBus`. |
| `app/src/main/java/com/wiom/csp/WiomCspApplication.kt` | Inject the listener; wire it onto the CT singleton; call `suspendInAppNotifications()` as the **default boot state**. |
| `app/src/main/java/com/wiom/csp/MainActivity.kt` | Inject `PendingRouteBus`; replace the private `pendingPageRoute` field with `pendingRouteBus.flow` / `pendingRouteBus.publish(...)` / `pendingRouteBus.consume()`. Add a `LaunchedEffect(isForceUpdateUp)` that suspends in-apps when force-update is rendered. Add a `suspendInAppNotifications()` call inside `applyLockScreenFlagsIfFpnLaunch` when launched from FPN. |
| `feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt` | One `DisposableEffect(lifecycleOwner)` that calls `resumeInAppNotifications()` on `ON_START` and `suspendInAppNotifications()` on `ON_STOP`. |

**Files NOT modified:**
- `core/common/notifications/CtPageName.kt` — `PendingRoute` and the enum are reused unchanged.
- `feature/home/.../viewmodel/HomeViewModel.kt::openPage(...)` — reused unchanged.
- `core/data/.../analytics/CleverTapAnalyticsTracker.kt` — `track(...)` is reused unchanged.
- AndroidManifest, gradle files, `clevertap.properties` — no additions.

## 5. Implementation steps

Execute in order. Each step leaves the build green.

### Step 1 — `PendingRouteBus`

`core/common/src/main/java/com/wiom/csp/core/common/notifications/PendingRouteBus.kt`:

```kotlin
package com.wiom.csp.core.common.notifications

import javax.inject.Inject
import javax.inject.Singleton
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow

@Singleton
class PendingRouteBus @Inject constructor() {
    private val _flow = MutableStateFlow<PendingRoute?>(null)
    val flow: StateFlow<PendingRoute?> = _flow.asStateFlow()
    fun publish(route: PendingRoute) { _flow.value = route }
    fun consume() { _flow.value = null }
}
```

> If `core/common/build.gradle.kts` does not already pull in Hilt, add `implementation(libs.hilt.android)` and the KSP processor. Confirm during execution — most multi-module Hilt apps already wire the core modules.

**Verification:** module compiles. No runtime change.

### Step 2 — Migrate `MainActivity` to the bus

`app/src/main/java/com/wiom/csp/MainActivity.kt`:

1. Add the import: `import com.wiom.csp.core.common.notifications.PendingRouteBus`.
2. Add field: `@Inject lateinit var pendingRouteBus: PendingRouteBus`.
3. Delete the private field: `private val pendingPageRoute = MutableStateFlow<PendingRoute?>(null)` and its import for `MutableStateFlow`.
4. In `parsePageNameFromIntent`, replace `pendingPageRoute.value = PendingRoute(...)` with `pendingRouteBus.publish(PendingRoute(...))`.
5. In `AppContent`, replace `val pendingRoute by pendingPageRoute.collectAsStateWithLifecycle()` with `val pendingRoute by pendingRouteBus.flow.collectAsStateWithLifecycle()`.
6. Replace `pendingPageRoute.value = null` (after consumption) with `pendingRouteBus.consume()`.

**Verification:** push routing behaves exactly as today — `am start` with `--es page_name INSTALL_TASK_DRILLDOWN --es execution_id <known taskId>` opens the drilldown.

### Step 3 — `CleverTapInAppListener`

Create `app/src/main/java/com/wiom/csp/CleverTapInAppListener.kt`:

```kotlin
package com.wiom.csp

import com.clevertap.android.sdk.interfaces.NotificationRenderedListener  // confirm import
import com.clevertap.android.sdk.inapp.CTInAppNotification
import com.clevertap.android.sdk.InAppNotificationButtonListener
import com.clevertap.android.sdk.InAppNotificationListener
import com.wiom.csp.core.common.notifications.CtPageName
import com.wiom.csp.core.common.notifications.PendingRoute
import com.wiom.csp.core.common.notifications.PendingRouteBus
import com.wiom.csp.core.data.analytics.AnalyticsTracker
import com.wiom.csp.core.logging.WiomLog
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class CleverTapInAppListener @Inject constructor(
    private val analyticsTracker: AnalyticsTracker,
    private val pendingRouteBus: PendingRouteBus,
) : InAppNotificationListener, InAppNotificationButtonListener {

    // CT 7.x: fired before the in-app is shown; return value gates display.
    // Always return the unmodified extras — we don't suppress at this layer
    // (suppression is via suspendInAppNotifications elsewhere).
    override fun beforeShow(extras: MutableMap<String, Any>?): Boolean = true

    // Fired after the in-app is dismissed (any cause).
    override fun onDismissed(
        extras: MutableMap<String, Any>?,
        actionExtras: MutableMap<String, Any>?,
    ) {
        val campaignId = extras?.get("wzrk_id")?.toString().orEmpty()
        analyticsTracker.track(
            eventName = "InApp_Dismissed",
            properties = mapOf("campaign_id" to campaignId),
        )
    }

    // Fired when a user taps an in-app button. CT 7.x signature delivers a
    // HashMap of the button's custom KV pairs.
    override fun onInAppButtonClick(payload: HashMap<String, String>?) {
        val pageName = payload?.get("page_name")
        val executionId = payload?.get("execution_id")
        val batchId = payload?.get("batch_id")
        val deadlineAt = payload?.get("deadline_at")

        analyticsTracker.track(
            eventName = "InApp_Button_Clicked",
            properties = buildMap {
                put("page_name", pageName.orEmpty())
                executionId?.let { put("execution_id", it) }
                batchId?.let { put("batch_id", it) }
            },
        )

        if (pageName.isNullOrBlank()) return  // pure-dismiss button; no routing

        if (CtPageName.fromString(pageName) == null) {
            WiomLog.w("CT_INAPP", "Unknown page_name='$pageName' on in-app CTA; ignoring")
            return
        }

        pendingRouteBus.publish(PendingRoute(pageName, executionId, batchId, deadlineAt))
    }
}
```

> **Implementer note on listener interfaces:** the exact CT 7.x type names and method signatures (parameter types, nullability, package paths) must be confirmed against the SDK's compiled classes during implementation. Names like `InAppNotificationListener`, `InAppNotificationButtonListener`, `beforeShow`, `onDismissed`, `onInAppButtonClick` reflect intent — adjust to match the actual SDK API. Use Android Studio's "Implement methods" prompt on the listener interfaces to get the canonical signatures, then preserve the body logic shown above.
>
> If the SDK exposes a separate `onShow(CTInAppNotification)` callback, add a third event there:
>
> ```kotlin
> override fun onShow(ctNotification: CTInAppNotification?) {
>     analyticsTracker.track(
>         eventName = "InApp_Shown",
>         properties = mapOf(
>             "campaign_id" to (ctNotification?.campaignId.orEmpty()),
>             "type" to (ctNotification?.inAppType?.toString().orEmpty()),
>         ),
>     )
> }
> ```
>
> If the only show-time hook is `beforeShow`, push the `InApp_Shown` event from there *and* return `true` to allow display.

**Verification:** class compiles; not yet invoked.

### Step 4 — Wire listener + default-suspend in `WiomCspApplication`

`app/src/main/java/com/wiom/csp/WiomCspApplication.kt`:

1. Add field: `@Inject lateinit var cleverTapInAppListener: CleverTapInAppListener`.
2. After `identifyToCleverTapIfLoggedIn()` (around line 84), add:

```kotlin
CleverTapAPI.getDefaultInstance(this)?.let { ct ->
    ct.setInAppNotificationListener(cleverTapInAppListener)
    ct.setInAppNotificationButtonListener(cleverTapInAppListener)
    ct.suspendInAppNotifications()
    WiomLog.i("CT_INAPP", "Listener wired; in-apps suspended by default (allowlist model)")
}
```

**Verification:** cold start logs `CT_INAPP Listener wired; in-apps suspended by default`. CT dashboard test in-app campaign with `App Launched` trigger does NOT render (suspended).

### Step 5 — `HomeScreen` allowlist gate

`feature/home/src/main/java/com/wiom/csp/feature/home/ui/HomeScreen.kt`:

Add immediately after the existing `collectAsStateWithLifecycle` block:

```kotlin
val lifecycleOwner = LocalLifecycleOwner.current
val context = LocalContext.current
DisposableEffect(lifecycleOwner) {
    val ct = CleverTapAPI.getDefaultInstance(context)
    val observer = LifecycleEventObserver { _, event ->
        when (event) {
            Lifecycle.Event.ON_START -> ct?.resumeInAppNotifications()
            Lifecycle.Event.ON_STOP -> ct?.suspendInAppNotifications()
            else -> Unit
        }
    }
    lifecycleOwner.lifecycle.addObserver(observer)
    onDispose { lifecycleOwner.lifecycle.removeObserver(observer) }
}
```

Imports: `androidx.compose.runtime.DisposableEffect`, `androidx.compose.ui.platform.LocalContext`, `androidx.lifecycle.Lifecycle`, `androidx.lifecycle.LifecycleEventObserver`, `androidx.lifecycle.compose.LocalLifecycleOwner`, `com.clevertap.android.sdk.CleverTapAPI`.

**Verification:** while on HOME → CT test in-app renders. Navigate to drilldown → next test in-app does not render. Navigate back → renders again.

### Step 6 — Force-update + FPN belt-and-braces

`MainActivity.kt`:

In `AppContent`, near the existing force-update render block (around line 138):

```kotlin
val isForceUpdateUp = current != null && (current.forceUpdate || current.isUpdateAvailable)
LaunchedEffect(isForceUpdateUp) {
    if (isForceUpdateUp) {
        CleverTapAPI.getDefaultInstance(this@MainActivity)?.suspendInAppNotifications()
    }
    // No explicit resume — HOME's DisposableEffect drives resume on next ON_START.
}
```

In `applyLockScreenFlagsIfFpnLaunch`, at the end of the `launchedFromFpn` branch (after the existing flag-application code):

```kotlin
CleverTapAPI.getDefaultInstance(this)?.suspendInAppNotifications()
```

Imports: `com.clevertap.android.sdk.CleverTapAPI` (if not already present).

**Verification:** trigger force-update dialog while on HOME → in-app does not render. Cold start with `--ez launch_from_fpn true` → in-app does not render.

### Step 7 — Documentation

Append to `docs/CT_APP_PLAN_v2.0.md` a §11 "In-App Notifications (Phase 1.5)" subsection that points to this plan and summarises:
- HOME-only allowlist behaviour
- KV-pair contract for dashboard authors (`page_name`, `execution_id`, `batch_id`, `deadline_at`)
- Custom analytics events the dashboard team can use (`InApp_Shown`, `InApp_Dismissed`, `InApp_Button_Clicked`)

## 6. Verification protocol

Run on `mockDebug` build with debug VERBOSE.

| # | Test | Expected |
|---|---|---|
| 1 | Cold start, observe LogCat | `CT_INAPP Listener wired; in-apps suspended by default`. |
| 2 | Cold start, no auth token; user is on Login/OTP screen | CT dashboard test in-app campaign with trigger `App Launched` does **not** render. |
| 3 | Login → land on HOME | LogCat: HOME ON_START → resume. CT dashboard "Test On Device" → in-app renders. |
| 4 | While on HOME, send test in-app with KV `page_name=INSTALL_TASK_DRILLDOWN, execution_id=<known taskId>` | In-app renders. Tap CTA → in-app dismisses → app navigates to that task's drilldown within ~1s. LogCat: `track InApp_Button_Clicked` and `openPage pageName=INSTALL_TASK_DRILLDOWN`. |
| 5 | Navigate from HOME → drilldown | LogCat: HOME ON_STOP → suspend. Trigger another test in-app from dashboard → does not render. |
| 6 | Navigate back to HOME | HOME ON_START → resume. Dashboard-trigger another in-app → renders. |
| 7 | While on HOME, force the force-update dialog (mock the version response) | `LaunchedEffect(isForceUpdateUp)` fires suspend. Trigger in-app → does not render until force-update is dismissed. |
| 8 | Cold start with `am start --ez launch_from_fpn true ...` | `applyLockScreenFlagsIfFpnLaunch` calls suspend. Trigger in-app → does not render. |
| 9 | Tap an OS notification while app is foregrounded on HOME with an in-app showing | In-app dismisses on its own (CT default behaviour); page-route hand-off from push fires; in-app does not stack. |
| 10 | Test in-app with no KV pairs (pure-dismiss button) | Renders; tap → no `openPage` call; user stays on HOME. LogCat: `track InApp_Button_Clicked` with empty `page_name`. |
| 11 | Test in-app with KV `page_name=NOT_A_REAL_PAGE` | Renders; tap CTA → LogCat: `Unknown page_name='NOT_A_REAL_PAGE' on in-app CTA; ignoring`. App stays on HOME. No crash. |
| 12 | Test in-app with `page_name=RECHARGE_CUSTOMER_LIST` | Renders on HOME; tap CTA → recharge nav fires (existing `_navigateToRecharge` flow). |
| 13 | Custom analytics in CT dashboard → User Profile → Events | `InApp_Shown`, `InApp_Dismissed`, `InApp_Button_Clicked` events visible with `campaign_id` / `type` / `page_name` properties. |
| 14 | Backgrounded app, in-app campaign triggers | Does not render (HOME is STOPPED). When user foregrounds → ON_START fires resume → in-app renders. |

## 7. Dashboard author contract (for marketing/CRM team)

To wire an in-app CTA so it lands the user on a specific app screen:

1. **Action:** "Close" (the app's listener intercepts the button click; the action label is irrelevant for routing).
2. **Custom Key-Value Pairs on the button:**
   - `page_name` *(required for routing)* — one of the values in `CtPageName` enum:
     - `HOME`
     - `INSTALL_TASK_DRILLDOWN` *(requires `execution_id`)*
     - `RESTORE_TASK_DRILLDOWN` *(requires `execution_id`)*
     - `RECHARGE_CUSTOMER_LIST`
     - `BELIEF_BREAK_CARRY_FEE`, `BELIEF_BREAK_WITHDRAWAL`, `BELIEF_BREAK_RECHARGE_300`, `BELIEF_BREAK_PICKUP_50`, `BELIEF_BREAK_QUALITY_BONUS` *(drilldowns not yet built — Phase 2)*
     - `WALLET`, `EARNINGS_LEDGER`, `CI_BANNER`, `NETBOX`, `ASSURANCE_STRIP`, `EXIT`, `CSP_PROFILE` *(reserved — not yet wired)*
   - `execution_id` *(required for `*_TASK_DRILLDOWN`)* — the task's `authorityEntityId`.
   - `batch_id` *(optional)* — for batched flows; accepted but currently ignored.
   - `deadline_at` *(optional)* — ISO-8601 timestamp; passed through.
3. **Buttons without KV pairs are pure dismiss** — listener no-ops, in-app closes, user stays on HOME.

Unknown `page_name` values are logged and ignored; the app does not crash. Backend can introduce new values later by adding the enum case + a `when` branch in `HomeViewModel.openPage`.

**When/where in-apps will render for the test user:**
- Only when the user is on the HOME screen.
- Not during login, OTP entry, camera capture, scanner, force-update modal, or FPN lock-screen.
- Trigger events available today: `App Launched` (auto-fired on cold start) and CT's identity events (`onUserLogin`).

## 8. Do NOT do (over-engineered or wrong for v1)

1. Do **not** add a `wiomcsp://` URL scheme to in-app CTAs. KV pairs only.
2. Do **not** call `discardInAppNotifications()` anywhere — that destroys queued in-apps. Use `suspend`/`resume` for the allowlist; CT will deliver them when next eligible.
3. Do **not** instrument the listener events as if they were CT auto-events — keep `InApp_Shown` distinct from CT's `Notification Viewed` so dashboard counters remain interpretable.
4. Do **not** wire the listener inside `MainActivity.onCreate`. It must be set in `Application.onCreate` so it's active before any activity exists.
5. Do **not** suspend in-apps from inside the listener's own callbacks (would create a recursion / state-tear hazard).
6. Do **not** extend `CtPageName` for in-app-only routes. Push and in-app share the same enum on purpose.
7. Do **not** add CT-specific Compose composables to render in-apps. CT renders via WindowManager — the SDK owns the surface; we only suppress/route.
8. Do **not** consume `pendingRouteBus` from anywhere other than the existing `MainActivity.AppContent` `LaunchedEffect`. Single consumer = single hand-off path.
9. Do **not** add HTML in-app templates or the push-templates SDK. Out of scope.
10. Do **not** call `inflateNotificationFromJson(...)` in production code. That's a CT testing helper; if needed, gate behind `BuildConfig.DEBUG`.

## 9. Out-of-scope follow-ups

- **Per-screen in-app rendering** (e.g. allow specific in-apps on wallet or netbox screens). Would require a richer allowlist API; revisit if marketing asks.
- **HTML / custom-template in-apps** with JS bridges. Would need WebView setup + bridge contract.
- **Persisting in-app impressions across app uninstalls.** CT's server-side frequency caps cover this; no app-side work needed.
- **Custom in-app render** (taking over from CT's default UI) via `CTInAppTemplate` registration.
- **Local in-apps** for offline scenarios via `inflateNotificationFromJson`.
- **App Inbox UI** (already out-of-scope per CT-APP-PLAN v2.0).

## 10. Acceptance criteria

Phase 1.5 is done when:

1. All 14 verification tests in §6 pass on a real device with `mockDebug`.
2. Marketing/CRM has the dashboard contract document (§7) and confirms a test campaign authored to that contract renders + routes correctly.
3. `preFlightCheck` passes on `mockDebug` and `prodDebug`.
4. Custom events `InApp_Shown`, `InApp_Dismissed`, `InApp_Button_Clicked` are visible in the CT dashboard for the test user.
5. The "Do NOT do" list (§8) has no violations introduced.
