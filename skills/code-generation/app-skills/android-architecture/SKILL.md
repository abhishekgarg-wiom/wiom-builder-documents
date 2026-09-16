---
name: android-architecture
description: Enforces MVVM + Clean Architecture with feature-scoped vertical slices, Hilt DI, StateFlow UDF, module boundaries, shared module strategy, and Kotlin conventions. Use for architecture decisions, module structure, shared module extraction, migration from legacy layout, code organization, or layer separation.
---

# Architecture — Vertical Slices + Clean Architecture

## Principle

Every feature is a self-contained vertical slice. It owns its data, domain, and presentation layers.
Only shared infrastructure (Retrofit, auth, theme, logging) lives in `core/`. **A feature can be
deleted by removing one directory.**

---

## 12 Non-Negotiable Rules

Violating any rule below is a blocker — refuse to generate code that breaks these:

1. **No hardcoded hex colors** — always use named color tokens (`WiomColors.brandPrimary`, `WiomColors.bgScreen`, etc.)
2. **No raw `.sp` font sizes** — always use `WiomTextStyle.*` constants
3. **No raw `N.dp` spacing** — always use `WiomSpacing.*` constants (exception: 1.dp borders)
4. **No `GlobalScope`** — always scope coroutines to `viewModelScope` or `lifecycleScope`
5. **No swallowed exceptions** — every `catch` block must log + handle or re-throw
6. **No hardcoded secrets or API keys** in source code
7. **No new screen without unit tests AND analytics events**
8. **No `!!` force-unwrap** without a guaranteed non-null proof
9. **No `Dispatchers.IO` hardcoded** — inject `@IoDispatcher` or let repository own the dispatcher
10. **No `var` fields in UI state** — all state fields must be `val`
11. **No DTOs or Room entities exposed to UI/ViewModel layer** — map to domain models
12. **No critical files modified** without explicit user instruction

---

## Module Structure

### New features (vertical slices — PREFERRED)

```
app/                    → @HiltAndroidApp, root NavGraph, MainActivity
core/common/            → Theme, shared composables, WiomLog, WiomLabels, SessionManager
core/network/           → Shared Retrofit, OkHttpClient, auth interceptor (infra only)
shared/{name}-api/      → ONLY when 2+ features need the same API (extracted, not preemptive)
feature/{name}/         → Full vertical slice: data/ + domain/ + presentation/ + navigation/
```

### Legacy modules (horizontal layout — retained for existing code)

```
core/model/             → Pure Kotlin DTOs and domain models (LEGACY — new features use feature/{name}/domain/)
core/data/              → Repositories, DataStores, DI modules (LEGACY — new features use feature/{name}/data/)
core/network/service/   → ApiServices + DTOs (LEGACY — new features use feature/{name}/data/api/ + dto/)
```

**Hard rules:**
- Feature modules never depend on other feature modules.
- New features NEVER put code in `core/model/`, `core/data/repository/`, or `core/network/service/`.
- Shared code between features goes in `shared/{name}-api/`, not in `core/`.
- Only create a new `feature/<name>/` Gradle module for screens with an independent navigation entry point (drawer item, tab, deep link). Drilldowns and sheets belong to the parent feature as sub-packages.

---

## Feature Directory Structure (MANDATORY for all new features)

```
feature/{name}/
├── data/
│   ├── api/{Name}ApiService.kt              ← Retrofit interface (suspend functions)
│   ├── dto/{Name}Responses.kt               ← Response DTOs (@Serializable)
│   ├── dto/{Name}Requests.kt                ← Request bodies (@Serializable)
│   ├── repository/{Name}Repository.kt       ← Interface
│   ├── repository/Real{Name}Repository.kt   ← Live implementation
│   ├── repository/Mock{Name}Repository.kt   ← Mock implementation (debug builds)
│   ├── mapper/{Name}DtoMapper.kt            ← DTO → Domain mapping extensions
│   └── di/{Name}DataModule.kt               ← Hilt module
├── domain/
│   ├── model/{DomainModel}.kt               ← Domain models (1 file per model or grouped)
│   ├── model/{Name}Error.kt                 ← Structured error sealed class
│   └── usecase/{UseCaseName}.kt             ← Use cases (ONLY if logic spans multiple repos)
├── presentation/
│   ├── viewmodel/{ScreenGroup}ViewModel.kt  ← 1 ViewModel per screen group (max 3 screens)
│   ├── state/{ScreenGroup}UiState.kt
│   ├── ui/{Screen}Screen.kt                 ← Stateful composable
│   ├── ui/{Screen}Content.kt                ← Stateless composable (preview-able)
│   └── components/{Component}.kt            ← Feature-specific reusable composables
└── navigation/
    ├── {Name}NavGraph.kt                    ← Navigation graph
    └── {Name}Routes.kt                      ← Route constants + helpers
```

### Rules

| Rule | Enforcement |
|------|-------------|
| Max 3 screens per ViewModel | If a ViewModel serves 4+ screens, split it |
| Max ~200 lines per ViewModel | Logic should move to a use case or the VM should split |
| 1 UiState file per ViewModel | Co-located in `presentation/state/` |
| DTOs never leak past `data/` | Domain models are the boundary. ViewModel never sees a DTO. |
| Domain models never contain Android imports | Pure Kotlin only in `domain/` |
| Mappers are pure functions | No side effects, no network calls, no logging in mappers |
| ApiService file contains ONLY the Retrofit interface | No DTOs — those go in `dto/` |
| Hilt module lives in `data/di/` | Creates ApiService from shared Retrofit, provides Repository |

### 7 Mandatory Requirements (every new module)

| # | Requirement | Location |
|---|---|---|
| 1 | Repository interface | `feature/{name}/data/repository/` |
| 2 | Mock repository | `feature/{name}/data/repository/` |
| 3 | Hilt DI module | `feature/{name}/data/di/` — creates ApiService from shared Retrofit |
| 4 | ViewModel per screen group | Max 3 screens per ViewModel |
| 5 | State-driven UI | Composables render from ViewModel state ONLY |
| 6 | Debug panel | Toggles for every state variant |
| 7 | Domain models in feature | `feature/{name}/domain/model/` (pure Kotlin) |

**Scaffold this FIRST, before building any screen.**

---

## Shared Module Strategy

### When to Extract

```
Is this API/model used by only 1 feature?
├── YES → Keep in feature/{name}/data/         (feature-private, DEFAULT)
│
└── NO → Does a second feature need it RIGHT NOW (not hypothetically)?
    ├── NO → Keep feature-private. Extract later when the need is real.
    └── YES → Extract to shared/{name}-api/
```

**NEVER preemptively share.** The cost of extracting later is low. The cost of premature sharing is what created the current `core/` god modules.

### Shared Module Structure

```
shared/{name}-api/
├── api/{Name}ApiService.kt              ← Retrofit interface
├── dto/{Name}Responses.kt               ← Response DTOs
├── dto/{Name}Requests.kt                ← Request bodies
├── model/{SharedDomainModel}.kt          ← Domain models used by 2+ features
├── mapper/{Name}DtoMapper.kt            ← DTO → Domain
└── di/{Name}ApiModule.kt                ← Hilt: provides ApiService from shared Retrofit
```

### What Goes in Shared vs Feature

| Artifact | Shared module owns | Feature still owns |
|----------|-------------------|--------------------|
| Retrofit ApiService | YES | NO — imports from shared |
| DTOs | YES | NO — imports from shared |
| Domain models (used by 2+ features) | YES | NO — imports from shared |
| Domain models (feature-specific) | NO | YES — in feature/domain/model/ |
| Repository | NO | YES — each feature wraps the shared API differently |
| ViewModel | NO | YES — always feature-private |
| UiState | NO | YES — always feature-private |
| Error model | Shared if errors are common | Feature-specific errors stay in feature |
| Mappers (DTO → Domain) | YES (for shared domain models) | Feature adds its own Domain → UiModel mappers |

### Extraction Process

When a second feature needs an existing feature's API:

```
1. Create shared/{name}-api/ directory
2. MOVE (not copy) from feature/{name}/data/:
   - api/{Name}ApiService.kt
   - dto/*.kt
   - model/ (only models needed by both features)
   - mapper/ (only shared DTO→Domain mappers)
   - di/{Name}ApiModule.kt (renamed from DataModule, provides only ApiService)
3. Update feature/{name}/build.gradle.kts:
   - Add: implementation(project(":shared:{name}-api"))
   - Remove: Hilt module that creates ApiService (now in shared)
4. Feature/{name} keeps: repository/, domain/model/ (feature-specific), presentation/
5. Second feature adds: implementation(project(":shared:{name}-api")) + its own repository
6. Verify: neither feature imports the other feature's package
```

---

## Dependency Rules (ENFORCED)

```
feature/{name}/  ──▶  core/network    (Retrofit, OkHttpClient)
                 ──▶  core/common     (WiomLog, WiomLabels, theme, SessionManager)
                 ──▶  shared/{x}-api  (only if extracted)

feature/{name}/  ──✗  core/data       (legacy — never for new features)
                 ──✗  core/model      (legacy — never for new features)
                 ──✗  feature/{other} (cross-feature — never allowed)
```

### Hilt Module Pattern (Every Feature)

```kotlin
// feature/{name}/data/di/{Name}DataModule.kt
@Module
@InstallIn(SingletonComponent::class)
object {Name}DataModule {

    @Provides @Singleton
    fun provide{Name}ApiService(
        retrofit: Retrofit,          // ← from core/network
    ): {Name}ApiService = retrofit.create({Name}ApiService::class.java)

    @Provides @Singleton
    fun provide{Name}Repository(
        real: Real{Name}Repository,
        mock: Mock{Name}Repository,
        @Named("isMock") isMock: Boolean,
    ): {Name}Repository = if (isMock) mock else real
}
```

### build.gradle.kts Template

```kotlin
// feature/{name}/build.gradle.kts
dependencies {
    // Shared infra (always)
    implementation(project(":core:network"))    // Retrofit instance
    implementation(project(":core:common"))     // WiomLog, WiomLabels, theme, SessionManager

    // Shared API (only if extracted)
    // implementation(project(":shared:{name}-api"))

    // NEVER depend on:
    // implementation(project(":core:data"))    ← legacy
    // implementation(project(":core:model"))   ← legacy
    // implementation(project(":feature:other-feature"))  ← cross-feature dependency
}
```

---

## Layer Responsibilities

| Layer | Location | Responsibility | Forbidden |
|-------|----------|---------------|-----------|
| UI | `feature/*/presentation/ui/` | Render state, forward events | Business logic, direct API calls |
| ViewModel | `feature/*/presentation/viewmodel/` | Hold state, delegate to data layer | Context, Activity, NavController |
| Repository | `feature/*/data/repository/` | Single source of truth, wrap API | UI concerns |
| Domain | `feature/*/domain/model/` | Pure Kotlin models, errors | Android framework imports |

---

## StateFlow UDF Pattern

```kotlin
// State — always sealed interface with all val fields
sealed interface MyUiState {
    data object Loading : MyUiState
    data class Success(val items: ImmutableList<Item>) : MyUiState
    data class Error(val message: String) : MyUiState
}

// ViewModel
private val _uiState = MutableStateFlow<MyUiState>(MyUiState.Loading)
val uiState: StateFlow<MyUiState> = _uiState.asStateFlow()
// Update: _uiState.update { it.copy(isLoading = true) }  OR  _uiState.value = MyUiState.Success(data)

// One-shot effects (navigation, snackbar) — use Channel, NOT SharedFlow
private val _effect = Channel<MyEffect>(Channel.BUFFERED)
val effect = _effect.receiveAsFlow()
// Emit: _effect.send(MyEffect.NavigateToNext)
```

---

## Hilt Scopes & Provider Rules

```kotlin
@Singleton        // one instance for app lifetime (Retrofit, OkHttp, Repositories)
@ViewModelScoped  // one instance per ViewModel lifetime
@ActivityScoped   // one instance per Activity lifetime

@HiltViewModel
class MyViewModel @Inject constructor(...) : ViewModel()

// Dispatcher qualifiers
@Qualifier @Retention(BINARY) annotation class IoDispatcher
@Qualifier @Retention(BINARY) annotation class DefaultDispatcher
```

### Rule: Never construct dependencies inside a `@Provides` lambda

Every dependency a `@Provides` method needs must arrive as a **parameter**, never be constructed inside the method body. If you find yourself writing `SomeClass(...)` or `context.getSomething(...)` inside a provider body, extract it into its own `@Provides` method and inject it.

```kotlin
// ❌ WRONG — hidden construction
@Provides @Singleton
fun provideAuthInterceptor(@ApplicationContext context: Context): Interceptor = Interceptor { chain ->
    val prefs = context.getSharedPreferences("session", Context.MODE_PRIVATE)
    ...
}

// ✅ CORRECT — injected as parameter
@Provides @Singleton
fun provideAuthInterceptor(@Named("session") prefs: SharedPreferences): Interceptor = Interceptor { chain ->
    val token = prefs.getString("auth_token", null)
    ...
}
```

---

## Repository Pattern

```kotlin
class MyRepository @Inject constructor(
    private val apiService: MyApiService,
    private val sessionManager: SessionManager,
) {
    suspend fun getData(): Result<MyData> = runCatching {
        apiService.getData(sessionManager.accountId).toDomainModel()
    }
}
```

Always `runCatching` → `Result<T>`. Map DTO → domain model here, never in ViewModel.

---

## Use Case Rules

Use cases are OPTIONAL. Only create them when:

| Create use case | Don't create use case |
|-----------------|----------------------|
| Logic combines data from 2+ repositories | Simple fetch → map → return |
| Non-trivial business logic (not in VM or Repo) | CRUD operations |
| Logic is reused by 2+ ViewModels within same feature | Logic used by only 1 ViewModel |
| Complex validation spanning multiple domain models | Simple field validation |

```kotlin
// feature/{name}/domain/usecase/GetCandidateWithEnrichmentUseCase.kt
class GetCandidateWithEnrichmentUseCase @Inject constructor(
    private val candidateRepo: CandidateRepository,
    private val customerRepo: CustomerRepository,  // second data source — this is what justifies it
) {
    suspend operator fun invoke(candidateId: String): Result<EnrichedCandidate> {
        val candidate = candidateRepo.getCandidate(candidateId).getOrElse { return Result.failure(it) }
        val customer = customerRepo.getCustomer(candidate.customerId).getOrNull()
        return Result.success(EnrichedCandidate(candidate, customer))
    }
}
```

**If a use case just calls one repository method and returns the result, delete it.**

---

## Domain Modeling — Three-Layer Separation

Never use the same data class across API, domain, and UI layers.

| Model Type | Layer | Purpose |
|------------|-------|---------|
| **Entity** (Room) | Database | `@Entity`. May have `@ColumnInfo`, foreign keys. |
| **Domain Model** | Domain | Pure Kotlin, no framework dependencies. Non-nullable with meaningful defaults. |
| **DTO** (API) | Network | `@Serializable`. Snake_case names, nullable fields allowed. |

Map at the repository boundary. Never expose `@Entity` or DTO classes to the ViewModel or UI layer.

---

## Single Source of Truth per Task (MANDATORY)

Card and drilldown MUST read from the same data object. Never create separate mock/data objects for card rendering vs drilldown rendering.

| Wrong | Right |
|-------|-------|
| `TaskCardData` for card + `InstallDrilldownData` for drilldown | `TaskDetail` contains all fields — card renders summary, drilldown renders detail |
| Nav arguments: taskId + taskType → look up separate data | Shared ViewModel holds full task → both card and drilldown read from it |

---

## Analytics & Logging

Feature code never imports an analytics or logging SDK directly. All analytics go through
`AnalyticsTracker`; all logging goes through `WiomLog`.

**Why:** the SDK is wired once. If we swap CleverTap for another provider, we change one Hilt
binding — no feature code changes. If feature modules import CleverTap directly, every one of them
becomes a migration task.

```kotlin
// ❌ WRONG
import com.clevertap.android.sdk.CleverTapAPI

// ✅ CORRECT
class HomeViewModel @Inject constructor(
    val analytics: AnalyticsTracker,
) {
    fun onCardOpen() { analytics.track(Events.CARD_OPEN) }
}
```

### How the analytics stack is wired

```
AnalyticsTracker (interface)
    ↑ @Binds
CleverTapAnalyticsTracker (implementation)
    ↑ @Inject
CleverTapAPI (singleton, provided by AnalyticsModule)

// To swap SDK: change one @Binds line in AnalyticsModule. Zero feature changes.
```

### Adding a new analytics provider

1. Create `<Provider>AnalyticsTracker` implementing `AnalyticsTracker`
2. Add `@Provides @Singleton fun provide<Provider>(...)` in `AnalyticsModule`
3. Change `@Binds` in `AnalyticsModule` to point at the new implementation
4. Init the SDK in `WiomCspApplication.onCreate()` — nowhere else

Never init an analytics SDK in a Fragment, Activity, ViewModel, or Repository.

### `identifyUser` — call once after login

```kotlin
// In AuthRepository, after the token is stored:
analyticsTracker.identifyUser(
    userId = response.user.id.toString(),
    name  = fullName,
    phone = response.user.phoneNumber,
)
```

Every `AnalyticsTracker` implementation must handle `identifyUser`. If a provider doesn't support
identity, implement it as `= Unit`.

### Logging rule

`WiomLog` is the logging abstraction — it wraps Timber. Never use `android.util.Log`, and never call
Timber directly from feature code.

```kotlin
// ❌ WRONG
Log.d("HomeViewModel", "task loaded")
Timber.e(e, "error loading tasks")

// ✅ CORRECT
private val log = WiomLog.forClass<HomeViewModel>()
log.d("task loaded")
log.e(e, "error loading tasks")
```

`Timber.DebugTree` is planted only in debug builds (`WiomCspApplication`). Release builds are silent
by default. If a production logging backend is added later, plant a custom `Timber.Tree` — no
feature code changes needed.

---

## Kotlin Conventions

- Non-nullable by default; `Type?` only when null is semantically meaningful
- Never `!!` — use `?: return`, `?: throw`, or safe operators
- `data class` for DTOs, UI state, domain models
- `sealed interface` for nav events, result types
- `const val` for all string constants — never raw strings inline
- Never `GlobalScope` — always `viewModelScope` or `lifecycleScope`
- Never `LiveData` in new code — use `StateFlow`

### Naming

| Type | Pattern | Example |
|------|---------|---------|
| Screen composable | `<Name>Screen` | `PlansScreen` |
| Content composable | `<Name>Content` | `PlansContent` |
| ViewModel | `<Name>ViewModel` | `PlansViewModel` |
| UiState | `<Name>UiState` | `PlansUiState` |
| Repository | `<Name>Repository` | `RenewalRepository` |
| API Service | `<Name>ApiService` | `PaymentApiService` |
| Route | `<Name>Routes` | `RenewalRoutes` |

---

## Advanced Kotlin Patterns

### Value Classes (`@JvmInline`)

Zero runtime overhead. Use for type-safe domain identifiers — prevents accidental ID mix-ups.

```kotlin
@JvmInline value class UserId(val value: String)
@JvmInline value class TaskId(val value: String)

// Compiler rejects wrong ID type at call site
fun getTask(taskId: TaskId, userId: UserId) { /* ... */ }
```

### `by lazy`

Thread-safe one-time init. Use for expensive resources that may not always be needed.

```kotlin
private val heavyProcessor: DataProcessor by lazy { DataProcessor(config) }
```

### `reified` Type Parameters

Access type `T` at runtime without reflection. Use in inline utilities.

```kotlin
inline fun <reified T : Activity> Context.startActivity(block: Intent.() -> Unit = {}) {
    startActivity(Intent(this, T::class.java).apply(block))
}
```

### `buildList` / `buildMap`

Cleaner collection construction without mutable intermediaries.

```kotlin
val menuItems = buildList {
    add(MenuItem.Home)
    if (user.isAdmin) add(MenuItem.Admin)
    addAll(user.features.map { MenuItem.Feature(it) })
}
```

---

## Process Death — SavedStateHandle

All user-input state and screen arguments in ViewModels must use `SavedStateHandle`.

```kotlin
@HiltViewModel
class SearchViewModel @Inject constructor(
    private val savedStateHandle: SavedStateHandle,
) : ViewModel() {
    val query: StateFlow<String> = savedStateHandle.getStateFlow("query", "")
    fun onQueryChanged(newQuery: String) { savedStateHandle["query"] = newQuery }
}
```

Rules: Store IDs only (not full objects). Bundle limit ~500 KB. Retrieve nav args from `SavedStateHandle`, not raw `backStackEntry`.

---

## Feature Flags via Remote Config

```kotlin
interface FeatureFlagProvider {
    suspend fun isEnabled(flag: FeatureFlag): Boolean
}

enum class FeatureFlag(val key: String, val defaultValue: Boolean) {
    NEW_HOME_FEED("feature_new_home_feed_enabled", false),
}
```

Rules: Always declare `defaultValue` matching safe/off state. Never crash if key missing. Evaluate in ViewModel, not Composables. Never gate critical startup/auth behind a flag.

---

## Migration Guide (Legacy → Vertical Slice)

### When to Migrate
- Significant new work is planned for the feature
- NOT for minor bug fixes or small additions
- User explicitly requests migration

### Migration Steps

```
1. Create the feature directory structure
2. MOVE files (preserve git history with git mv):
   core/network/service/{Name}ApiService.kt → feature/{name}/data/api/
   core/model/{name}/{Name}Models.kt → feature/{name}/domain/model/
   core/data/repository/{Name}Repository.kt → feature/{name}/data/repository/
   core/data/repository/di/{Name}RepositoryModule.kt → feature/{name}/data/di/{Name}DataModule.kt
3. Extract mappers from Repository into feature/{name}/data/mapper/
4. Create Hilt module in feature/{name}/data/di/
5. Update feature/{name}/build.gradle.kts dependencies
6. Delete empty files from core/ modules
7. Verify: grep for old import paths, fix any remaining references
```
