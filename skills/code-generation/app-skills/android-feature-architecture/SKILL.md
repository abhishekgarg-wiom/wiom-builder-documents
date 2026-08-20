---
name: android-feature-architecture
description: Governs feature-scoped vertical slice architecture. Defines the directory structure for new features, rules for feature-private vs shared code, shared module extraction process, and migration guide for legacy horizontal features. Use when creating a new feature, deciding where code belongs, or extracting shared modules.
---

# Feature Architecture — Vertical Slice Governance

---

## 1. Principle

Every feature is a self-contained vertical slice. It owns its data, domain, and presentation layers. Only shared infrastructure (Retrofit, auth, theme, logging) lives in `core/`. A feature can be deleted by removing one directory.

---

## 2. Feature Directory Structure (MANDATORY for all new features)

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
│   └── usecase/{UseCaseName}.kt             ← Use cases (ONLY if logic spans multiple repos or is non-trivial)
├── presentation/
│   ├── viewmodel/{ScreenGroup}ViewModel.kt  ← 1 ViewModel per screen group (max 3 screens)
│   ├── state/{ScreenGroup}UiState.kt        ← UiState sealed interface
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
| Max ~200 lines per ViewModel | Indicator that logic should move to a use case or the VM should split |
| 1 UiState file per ViewModel | Co-located in `presentation/state/` |
| DTOs never leak past `data/` | Domain models are the boundary. ViewModel never sees a DTO. |
| Domain models never contain Android imports | Pure Kotlin only in `domain/` |
| Mappers are pure functions | No side effects, no network calls, no logging in mappers |
| ApiService file contains ONLY the Retrofit interface | No DTOs, no request bodies — those go in `dto/` |
| Hilt module lives in `data/di/` | Creates ApiService from shared Retrofit, provides Repository |

---

## 3. Shared Module Strategy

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
| Mappers (DTO → Domain) | YES (shared domain models) | Feature adds its own Domain → UiModel mappers |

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
4. Feature/{name} keeps:
   - repository/ (wraps shared API with feature-specific logic)
   - domain/model/ (feature-specific models that extend shared ones)
   - presentation/ (unchanged)
5. Second feature adds:
   - implementation(project(":shared:{name}-api")) in build.gradle.kts
   - Its own repository wrapping the shared API
6. Verify: neither feature imports the other feature's package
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

## 4. Migration Guide (Legacy → Vertical Slice)

For existing features using the horizontal layout (`core/data/`, `core/model/`, `core/network/`):

### When to Migrate
- Significant new work is planned for the feature
- NOT for minor bug fixes or small additions
- User explicitly requests migration

### Migration Steps

```
1. Create the feature directory structure (§2)

2. MOVE files (preserve git history with git mv):
   core/network/service/{Name}ApiService.kt → feature/{name}/data/api/
   (Split DTOs out of ApiService into feature/{name}/data/dto/)

   core/model/{name}/{Name}Models.kt → feature/{name}/domain/model/

   core/data/repository/{Name}Repository.kt → feature/{name}/data/repository/
   core/data/repository/Real{Name}Repository.kt → feature/{name}/data/repository/
   core/data/repository/Mock{Name}Repository.kt → feature/{name}/data/repository/
   core/data/repository/di/{Name}RepositoryModule.kt → feature/{name}/data/di/{Name}DataModule.kt

3. Extract mappers from Repository into feature/{name}/data/mapper/

4. Create Hilt module in feature/{name}/data/di/ that:
   - Creates ApiService from shared Retrofit
   - Provides Repository

5. Update feature/{name}/build.gradle.kts dependencies

6. Delete empty files from core/ modules

7. Verify: grep for old import paths, fix any remaining references
```

---

## 5. Dependency Rules (ENFORCED)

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

---

## 6. Use Case Rules

Use cases are OPTIONAL. Only create them when:

| Create use case | Don't create use case |
|-----------------|----------------------|
| Logic combines data from 2+ repositories | Simple fetch → map → return |
| Non-trivial business logic that doesn't belong in ViewModel or Repository | CRUD operations |
| Logic is reused by 2+ ViewModels within the same feature | Logic used by only 1 ViewModel (put it in the VM) |
| Complex validation that spans multiple domain models | Simple field validation |

```kotlin
// feature/{name}/domain/usecase/GetCandidateWithEnrichmentUseCase.kt
class GetCandidateWithEnrichmentUseCase @Inject constructor(
    private val candidateRepo: CandidateRepository,
    private val customerRepo: CustomerRepository,  // second data source
) {
    suspend operator fun invoke(candidateId: String): Result<EnrichedCandidate> {
        val candidate = candidateRepo.getCandidate(candidateId).getOrElse { return Result.failure(it) }
        val customer = customerRepo.getCustomer(candidate.customerId).getOrNull()
        return Result.success(EnrichedCandidate(candidate, customer))
    }
}
```

**If you're writing a use case that just calls one repository method and returns the result, delete it and call the repository directly from the ViewModel.**
