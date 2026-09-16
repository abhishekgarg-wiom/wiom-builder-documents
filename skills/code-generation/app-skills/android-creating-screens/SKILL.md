---
name: android-creating-screens
description: Generates a complete Android screen including UiState, ViewModel with Hilt, Compose UI (Screen + Content composables), navigation route, analytics events in Events.kt, and unit tests. For NEW features with a Figma design or PRD, use `android-spec-to-presentation` instead — it generates into feature-scoped vertical slices with clean domain models. This skill is for legacy modules and simple Tier 3 screens with no design source (settings, about, profile).
---

# Creating Screens

> **Design tokens and visual rules:** load `wiom-design-standards` alongside this skill.


> **Logging convention:** `log` in the examples below is
> `private val log = WiomLog.forClass<TheClass>()`. `WiomLog` wraps Timber and is the only logger
> feature code may use — never `android.util.Log`, never raw `Timber`.


> ## ROUTING NOTICE (2026-04-17)
>
> **For new features with a Figma design or PRD:** Use `android-spec-to-presentation` instead. It generates presentation + domain layers into `feature/{name}/presentation/` and `feature/{name}/domain/` following the vertical slice architecture.
>
> **Use THIS skill for:**
> - Simple Tier 3 screens with no Figma design or PRD (settings, about, profile)
> - Adding screens to existing legacy modules that use the horizontal layout
> - Quick prototyping before a design exists
>
> **Routing:** see the Surface → Skill table in `docs/skills/ARCHITECTURE_CONTEXT.md`.

> ## ⛔ TIER GATE — Read Before Proceeding
>
> **This skill is ONLY for Tier 3 screens** — genuinely new interaction patterns that cannot be rendered from schema. Examples: onboarding, auth, settings, capability intervention recovery.
>
> **Do NOT use this skill for:** task surfaces, assurance strip, wallet, queue, or any surface that renders data governed by an OS. These are Tier 2 — use `android-rendering` instead.
>
> **Quick test:** Can this surface be described as `schema[type][state]` → render? If yes → wrong skill. Use `android-rendering`.
>
> **If building a Tier 3 screen:** Build its dynamic parts as generic renderers where possible, so future amendments to that surface are Tier 2, not another Tier 3.
>
> See `ARCHITECTURE_CONTEXT.md` for the full tier classification decision tree.

---

Generate all 7 artifacts in order. Never skip any — a screen is incomplete without all of them.

## Output checklist

- [ ] UiState data class
- [ ] ViewModel (`@HiltViewModel`)
- [ ] Repository method (if API call needed)
- [ ] `<Name>Screen` composable (stateful)
- [ ] `<Name>Content` composable (stateless + `@Preview`)
- [ ] Route + NavGraph registration
- [ ] `Events.kt` constants + unit tests

For full working examples, read real code in the repo rather than a template — it is always current:
- ViewModel + UiState — `feature/wallet/.../viewmodel/WalletViewModel.kt`
- Content composable — `feature/home/.../ui/drilldowns/install/InstallDrilldownContent.kt`
- Unit tests — `feature/wallet/src/test/.../WalletViewModelTest.kt`

---

## Step 1 — UiState

```kotlin
data class <Name>UiState(
    val isLoading: Boolean = false,
    val error: String? = null,
    // screen-specific fields with defaults
)
```

---

## Step 2 — ViewModel

```kotlin
@HiltViewModel
class <Name>ViewModel @Inject constructor(
    private val repository: <Name>Repository,
    val analytics: AnalyticsTracker,
    val screenContext: ScreenContextHolder,
    private val sessionManager: SessionManager,
) : ViewModel() {

    private val log = WiomLog.forClass<<Name>ViewModel>()

    private val _uiState = MutableStateFlow(<Name>UiState())
    val uiState: StateFlow<<Name>UiState> = _uiState.asStateFlow()

    private val _navEvent = MutableSharedFlow<<Name>NavEvent>()
    val navEvent: SharedFlow<<Name>NavEvent> = _navEvent.asSharedFlow()

    init { loadData() }

    private fun loadData() {
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true) }
            repository.getData()
                .onSuccess { data -> _uiState.update { it.copy(isLoading = false, data = data) } }
                .onFailure { e ->
                    log.e(e)
                    _uiState.update { it.copy(isLoading = false, error = e.message) }
                    analytics.track(Events.<NAME>_LOAD_FAILED)
                }
        }
    }

    fun onPrimaryAction() {
        viewModelScope.launch {
            analytics.track(Events.<NAME>_CTA_CLICKED)
            _navEvent.emit(<Name>NavEvent.NavigateToNext)
        }
    }
}

sealed interface <Name>NavEvent {
    data object NavigateToNext : <Name>NavEvent
    data object NavigateBack : <Name>NavEvent
}
```

---

## Step 3 — Screen composable (stateful)

```kotlin
@Composable
fun <Name>Screen(navController: NavController, viewModel: <Name>ViewModel = hiltViewModel()) {
    val uiState by viewModel.uiState.collectAsStateWithLifecycle()

    LaunchedEffect(Unit) {
        viewModel.screenContext.update(ScreenNames.<NAME>, Flows.<FLOW>, FunnelSteps.<STEP>)
        viewModel.analytics.track(Events.<NAME>_PAGE_LOADED)
    }

    LaunchedEffect(Unit) {
        viewModel.navEvent.collect { event ->
            when (event) {
                <Name>NavEvent.NavigateToNext -> navController.navigate(...)
                <Name>NavEvent.NavigateBack -> navController.popBackStack()
            }
        }
    }

    <Name>Content(uiState = uiState, onPrimaryAction = viewModel::onPrimaryAction, onBackClick = { navController.popBackStack() })
}
```

---

## Step 4 — Content composable (stateless)

Always handle all three states. For a full working scaffold see
`feature/home/.../ui/drilldowns/install/InstallDrilldownContent.kt`.
Use `WiomColors` / `WiomSpacing` / `WiomTextStyle` tokens — never raw hex, `.sp`, or `.dp`.

```kotlin
@Composable
fun <Name>Content(
    uiState: <Name>UiState,
    onPrimaryAction: () -> Unit,
    onBackClick: () -> Unit,
    modifier: Modifier = Modifier,
) {
    Scaffold(topBar = { WiomTopAppBar(title = "...", onBackClick = onBackClick) }) { padding ->
        when {
            uiState.isLoading -> { /* CircularProgressIndicator */ }
            uiState.error != null -> { /* Error UI */ }
            else -> { /* Success UI + WiomButton for primary CTA */ }
        }
    }
}

@Preview(showBackground = true)
@Composable
private fun <Name>ContentPreview() {
    WiomTheme { <Name>Content(uiState = <Name>UiState(), onPrimaryAction = {}, onBackClick = {}) }
}
```

---

## Step 5 — Route + NavGraph

```kotlin
// In <Feature>Routes.kt
object <Name>Screen : <Feature>Routes("<name>_screen")

// In <Feature>NavGraph.kt — standard screen (own ViewModel)
composable(<Feature>Routes.<Name>Screen.route) { <Name>Screen(navController) }
```

### Route with arguments

```kotlin
object Detail : <Feature>Routes("<name>_detail/{itemId}") {
    fun createRoute(itemId: String) = "<name>_detail/$itemId"
    const val ARG_ITEM_ID = "itemId"
}

// NavGraph
composable(
    route = <Feature>Routes.Detail.route,
    arguments = listOf(navArgument(<Feature>Routes.Detail.ARG_ITEM_ID) { type = NavType.StringType }),
) { backStackEntry ->
    val itemId = backStackEntry.arguments?.getString(<Feature>Routes.Detail.ARG_ITEM_ID) ?: return@composable
    DetailScreen(navController, itemId)
}
```

Prefer retrieving nav arguments from `SavedStateHandle` in the ViewModel rather than from the raw
`backStackEntry` — see `android-architecture` § Process Death.

### Shared ViewModel scoped to a nested NavGraph

When all screens in a graph share one ViewModel (e.g. WalletViewModel across all wallet screens),
retrieve the parent back stack entry via `remember(backStackEntry)` — ALWAYS.

**Why:** Without `remember`, `getBackStackEntry` is called on every recomposition.
Compose fires one final recomposition during the exit animation after the graph is popped.
At that point the graph route is already off the back stack → `IllegalArgumentException` crash.
`remember(backStackEntry)` executes the lambda only on first composition and returns the cached
entry on all subsequent recompositions, including the exit-animation one.

```kotlin
// In <Feature>NavGraph.kt
fun NavGraphBuilder.<feature>NavGraph(navController: NavController) {
    navigation(
        startDestination = <Feature>Routes.HOME,
        route = <FEATURE>_GRAPH_ROUTE,
    ) {
        composable(route = <Feature>Routes.HOME) { backStackEntry ->
            // ✅ remember(backStackEntry) — safe across exit-animation recompositions
            val parentEntry = remember(backStackEntry) {
                navController.getBackStackEntry(<FEATURE>_GRAPH_ROUTE)
            }
            <Feature>HomeScreen(
                navController = navController,
                viewModel = hiltViewModel(parentEntry),
            )
        }

        composable(route = <Feature>Routes.DETAIL) { backStackEntry ->
            val parentEntry = remember(backStackEntry) {
                navController.getBackStackEntry(<FEATURE>_GRAPH_ROUTE)
            }
            <Feature>DetailScreen(
                navController = navController,
                viewModel = hiltViewModel(parentEntry),
            )
        }
    }
}

// ❌ WRONG — crashes on back-navigation (exit-animation recomposition)
composable(route = <Feature>Routes.HOME) { backStackEntry ->
    val parentEntry = navController.getBackStackEntry(<FEATURE>_GRAPH_ROUTE)
    ...
}
```

---

## Step 6 — Analytics constants (add BEFORE writing screen code)

```kotlin
// Events.kt
const val <NAME>_PAGE_LOADED = "<name>_page_loaded"
const val <NAME>_CTA_CLICKED = "<name>_cta_clicked"
const val <NAME>_LOAD_FAILED = "<name>_load_failed"

// ScreenNames.kt
const val <NAME> = "<name>"
```

Rule: always minimum 3 events per screen — page load, primary CTA, failure.

---

## Step 7 — Unit tests

Minimum 4 tests per screen. For a full working test class see
`feature/wallet/src/test/.../WalletViewModelTest.kt`. Conventions are in `android-writing-tests`.

```
`should show data when repository returns success`
`should show error state when repository returns failure`
`should emit NavigateToNext when onPrimaryAction is called`
`should track CTA event when onPrimaryAction is called`
```

---

## Step 8 — Stale-While-Revalidate (for data screens)

For any screen that displays cached data, add this pattern so the screen renders instantly from cache while refreshing in the background.

**ViewModel changes:**
- Observe data via a Room `Flow` so first render is instant from cache.
- Add `isRefreshing: MutableStateFlow<Boolean>` to track background refresh.
- Call `refreshOnOpen()` in `init {}` — fires automatically on every cold start and back-navigation.

```kotlin
@HiltViewModel
class TasksViewModel @Inject constructor(
    private val taskDao: TaskDao,
    private val tasksRepository: TasksRepository,
) : ViewModel() {

    // Room Flow — instant cache read, no network blocking
    val uiState: StateFlow<TasksUiState> = taskDao.observeAll()
        .map { TasksUiState.Success(it.map { e -> e.toDomain() }) }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), TasksUiState.Loading)

    // Tracks whether a background network refresh is in progress
    val isRefreshing = MutableStateFlow(false)

    init {
        refreshOnOpen()
    }

    fun refreshOnOpen() {
        viewModelScope.launch {
            isRefreshing.value = true
            try {
                tasksRepository.refresh()   // network fetch → writes to Room → Flow emits
            } catch (e: Exception) {
                if (e is CancellationException) throw e
                log.e(e, "Background refresh failed — showing cached data")
                // Non-fatal: user already sees cached data
            } finally {
                isRefreshing.value = false
            }
        }
    }
}
```

**Composable — non-blocking refresh indicator:**

```kotlin
@Composable
fun TasksScreen(viewModel: TasksViewModel = hiltViewModel()) {
    val uiState by viewModel.uiState.collectAsStateWithLifecycle()
    val isRefreshing by viewModel.isRefreshing.collectAsStateWithLifecycle()

    Box(Modifier.fillMaxSize()) {
        TasksContent(uiState = uiState)

        // LinearProgressIndicator at top — never a full-screen loader over cached data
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
- Never show a full-screen `CircularProgressIndicator` when cached data is already available.
- Use `LinearProgressIndicator` at the top of the screen — it does not obscure content.
- `refreshOnOpen()` errors are non-fatal — log + analytics only, do not update error state.
- This pattern is required for all screens that display data that can be stale.

---

## Hard rules

- `collectAsStateWithLifecycle()` — never `collectAsState()`
- `_uiState.update { it.copy(...) }` — never direct mutation
- No `NavController` reference in ViewModel — emit via `SharedFlow`
- No business logic in composables
- DataStores in tests = real instances, never mocked
- All event name strings = `Events.CONSTANT`, never raw strings
