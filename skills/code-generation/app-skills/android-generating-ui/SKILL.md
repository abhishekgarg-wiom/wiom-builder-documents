---
name: android-generating-ui
description: Generates Jetpack Compose UI components, reusable composables, and screen layouts — composable structure, state handling, performance, side effects, analytics, and form-factor support. Load `wiom-design-standards` alongside for tokens and visual rules. Use when building reusable composables, UI components, UI-only work, or when the user says 'build a component', 'create a composable', 'design the UI for', or 'make a reusable widget'.
---

# Generating UI

> **Design tokens and visual rules live in `wiom-design-standards` — load it alongside this skill.**
> It owns the token assignment rule and visual hierarchy, every colour / typography / spacing /
> radius token, icons, shadows, component appearance, brand guardrails, and accessibility.
>
> This skill owns *how* to build: composable structure, state handling, performance, side effects,
> analytics, form factors. It deliberately restates no token names or values, so the two cannot
> drift.

---

## Screen composable structure

Every screen = two composables:

```kotlin
// Stateful — collects ViewModel state, handles nav
@Composable
fun MyScreen(navController: NavController, viewModel: MyViewModel = hiltViewModel()) {
    val uiState by viewModel.uiState.collectAsStateWithLifecycle()
    // LaunchedEffect for analytics + nav event collection
    MyContent(uiState = uiState, onAction = viewModel::onAction)
}

// Stateless — pure UI, @Preview-able
@Composable
fun MyContent(uiState: MyUiState, onAction: () -> Unit, modifier: Modifier = Modifier) {
    // All UI here
}
```

---

## ASCII Layout Fidelity (MANDATORY)

When a spec contains an ASCII layout diagram for a component, it is a **precise layout specification**, not a rough illustration. Follow this process:

1. **Count the rows** in the diagram — each horizontal line of content = one Row in code
2. **Map each element** to its row and alignment (left, right, spanning full width)
3. **Build row by row** — each Row composable corresponds to one diagram row
4. **Verify after writing**: count Row children in code vs rows in diagram. If mismatch → fix before moving on. Every element must be in the correct row at the correct alignment.

Example — spec diagram shows:
```
│  [icon] TYPE · #ID · Locality              देखें ›    │  ← Row 1
│  45 मिनट में ठीक करना है                              │  ← Row 2
│                                          [ CTA ]      │  ← Row 3
```
Code MUST have 3 Row/line composables. "देखें ›" is in Row 1 (right-aligned), NOT a separate row at the bottom.

**Why this exists:** Agent treated ASCII diagram as rough illustration. Put "देखें ›" as a separate bottom line instead of inline with the identity row where the spec diagram places it. Diagram had 3 rows, code had 4 visual sections.

---

## Approximate vs Fixed Dimensions

When a spec uses `~` (tilde/approximate) before any dimension (e.g., `~72dp`, `~170dp`, `~160dp`), the component MUST use content-hugging sizing (`wrapContentHeight`, `wrapContentWidth`, `heightIn(min = Xdp)`), NOT a fixed dimension. The `~` value is a design reference for expected size, not a code value to hardcode.

| Spec says | Code should use | WRONG |
|-----------|----------------|-------|
| `~72dp` | `Modifier.heightIn(min = 72.dp)` or no height constraint | `Modifier.height(72.dp)` |
| `~170dp × ~72dp` | `Modifier.widthIn(min = 170.dp).heightIn(min = 72.dp)` | `Modifier.size(170.dp, 72.dp)` |
| `~160dp total` | `Modifier.wrapContentHeight()` | `Modifier.height(160.dp)` |

Only use fixed dimensions for values WITHOUT `~`: `48dp` header height, `260dp` drawer width, `4dp` accent border.

**Why this exists:** Agent hardcoded `height(72.dp)` for assurance chips where spec said `~72dp`. Connections chip has 3 lines (label + value + secondary) and text was cut off because the fixed height couldn't accommodate content with Devanagari +4dp line height headroom.

---
---

## Shared components (always prefer these)

| Component | When to use |
|-----------|-------------|
| `WiomButton` | All primary CTAs |
| `WiomOutlinedTextField` | All text inputs |
| `WiomTopAppBar` | All screens with back navigation |
| `SuccessDialog` | Success state dialogs |

---

## All 3 UI states (always handle)

```kotlin
when {
    uiState.isLoading -> Box(Modifier.fillMaxSize(), Alignment.Center) {
        CircularProgressIndicator(color = WiomColors.brandPrimary)
    }
    uiState.error != null -> /* error UI */
    else -> /* success UI */
}
```

---

## Compose performance rules

- Never allocate lambdas/objects in composition path without `remember`
- Pass individual fields to children, not entire state objects
- `key()` in `LazyColumn`/`LazyRow` for stable item identity
- `modifier: Modifier = Modifier` on every composable
- `derivedStateOf` for computed values that depend on state
- `@Stable` / `@Immutable` on reusable component parameter types

---

## Side effects

| API | Use when |
|-----|---------|
| `LaunchedEffect(Unit)` | One-time on entry (analytics, nav event collection) |
| `LaunchedEffect(key)` | Re-run when key changes |
| `DisposableEffect` | Subscribe/unsubscribe with cleanup in `onDispose` |
| `rememberCoroutineScope` | Launch coroutines from click handlers |
| `derivedStateOf` | Computed state that avoids unnecessary recomposition |

---

## Analytics — Mandatory for Every Screen

No new screen is complete without analytics. This is a BLOCKER.

```kotlin
// In every Screen composable — must be the FIRST LaunchedEffect
LaunchedEffect(Unit) {
    // 1. Set screen context FIRST
    viewModel.screenContext.update(
        pageName = ScreenNames.YOUR_SCREEN,   // from ScreenNames object
        flow = Flows.YOUR_FLOW,               // from Flows object
        funnelStep = FunnelSteps.YOUR_STEP,   // from FunnelSteps object
    )
    // 2. Fire page loaded event
    viewModel.analytics.track(Events.YOUR_SCREEN_LOADED)
}

// 3. Track primary CTA click BEFORE calling ViewModel method
WiomButton(
    text = "Pay Now",
    onClick = {
        viewModel.analytics.track(Events.PAY_NOW_CLICKED)  // track first
        viewModel.onPayClicked()
    },
)

// 4. Track API outcomes in ViewModel
repository.fetchData()
    .onSuccess {
        analytics.track(Events.FEATURE_SUCCESS_PAGE_LOADED)
        _uiState.value = FeatureUiState.Success(it)
    }
    .onFailure {
        analytics.track(Events.FEATURE_FAILED_PAGE_LOADED)
        _uiState.value = FeatureUiState.Error("Something went wrong")
    }
```

### Analytics Checklist (Before Every PR)
- [ ] `screenContext.update(pageName, flow, funnelStep)` in `LaunchedEffect(Unit)`
- [ ] Page loaded event fired
- [ ] Primary CTA click tracked
- [ ] API success event tracked
- [ ] API failure event tracked
- [ ] All event names are `const val` from `Events.kt` — never raw strings

---

## Multi-Device and Form Factor Support

All new screens must be built adaptive — phone is not the only target.

```kotlin
// In Activity / root Composable — calculate once, pass down
val windowSizeClass = calculateWindowSizeClass(activity)

@Composable
fun FeedScreen(windowSizeClass: WindowSizeClass) {
    when (windowSizeClass.widthSizeClass) {
        WindowWidthSizeClass.Compact  -> SinglePaneFeed()       // phone portrait
        WindowWidthSizeClass.Medium   -> FeedWithSidebar()      // tablet portrait / large phone landscape
        WindowWidthSizeClass.Expanded -> FeedWithPermanentNav() // tablet landscape / desktop
    }
}
```

**Rules:**
- Use `WindowSizeClass` from Jetpack Window Manager — never screen density or `isTablet()` hacks.
- Never hardcode pixel/dp dimensions for layout decisions; use size class breakpoints.
- Test on at least: small phone (360dp), medium tablet (600dp), large tablet (840dp).
- Support both landscape and portrait on tablets; lock orientation only when absolutely required.

---

## Animation Budget for Budget Android

Budget Tier-3 India devices (2 GB RAM, Snapdragon 4xx) cannot run physics-based animations without frame drops.

**Rules:**
- Maximum animation duration: `tween(200)` — never exceed 200 ms for transitions.
- No spring physics animations (`spring()`) on any UI that targets budget hardware.
- Prefer `AnimatedVisibility` with `tween(150)` for show/hide transitions over custom `Transition` APIs.
- Use `AnimatedContent` with `tween(150)` for state-driven content swaps.

```kotlin
// Correct — budget-safe fade/slide
AnimatedVisibility(
    visible = isVisible,
    enter = fadeIn(tween(150)) + slideInVertically(tween(150)),
    exit = fadeOut(tween(150)),
) {
    content()
}
```

---

## Offline State in UI

The UI must remain fully usable when offline. Never block the screen on connectivity.

```kotlin
// UiState sealed interface includes an Offline variant
sealed interface TasksUiState {
    data object Loading : TasksUiState
    data class Success(val tasks: List<TaskUiModel>) : TasksUiState
    data class Offline<T>(val cachedData: T) : TasksUiState  // show cached data + offline badge
    data class Error(val message: String) : TasksUiState
}
```

**How to render `Offline` state:**
- Show cached data exactly as `Success` would — users can still read and interact.
- Show a non-blocking offline badge (injected at root scaffold level, not per-screen).
- Never replace screen content with an "offline" full-screen error.

**Stale-while-revalidate `LinearProgressIndicator` pattern:**

```kotlin
// ViewModel tracks background refresh separately from UI state
val isRefreshing = MutableStateFlow(false)

// Composable — non-blocking refresh indicator at top of screen
@Composable
fun TasksScreen(viewModel: TasksViewModel = hiltViewModel()) {
    val uiState by viewModel.uiState.collectAsStateWithLifecycle()
    val isRefreshing by viewModel.isRefreshing.collectAsStateWithLifecycle()

    Box(Modifier.fillMaxSize()) {
        TasksContent(uiState = uiState)

        // Non-blocking — does NOT hide cached content below
        if (isRefreshing) {
            LinearProgressIndicator(
                modifier = Modifier
                    .align(Alignment.TopCenter)
                    .fillMaxWidth()
            )
        }
    }
}
```

**Rules:**
- The UI observes a Room `Flow` directly — never block on a network call for first content.
- Show `LinearProgressIndicator` (not `CircularProgressIndicator`) during background refresh — it does not obscure content.
- Call `refreshOnOpen()` in `ViewModel.init {}` so it fires on every cold start and navigation-back entry.
- Handle refresh errors silently (log + analytics) — the user already sees valid cached data.
