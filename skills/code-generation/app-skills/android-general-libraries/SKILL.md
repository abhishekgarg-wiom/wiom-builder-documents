---
name: android-general-libraries
description: Reference for the standard Android library stack — what to use, what to avoid, and how to add each dependency. Use when setting up a new project, adding a new library, asking which library to use for a task, or reviewing Gradle dependencies.
allowed-tools: Read, Write, Edit, Bash, Glob, Grep
---

# Android General Libraries

## Standard Library Stack

> **Single source of truth:** `gradle/libs.versions.toml`. The table below mirrors it — if the two
> disagree, the catalog wins and this table is the bug. Every version here was verified against the
> catalog on 2026-09-14.

| Category | Library | Version |
|----------|---------|---------|
| Build | AGP / Kotlin / KSP | `8.9.1` / `2.1.21` / `2.1.21-2.0.1` |
| SDK | compileSdk / targetSdk / minSdk | `36` / `35` / `23` |
| UI | Jetpack Compose BOM | `2025.05.01` |
| Architecture | Lifecycle / Navigation Compose / Activity Compose | `2.10.0` / `2.9.0` / `1.12.0` |
| DI | Hilt + `hilt-navigation-compose` | `2.56.2` + `1.3.0` |
| Networking | Retrofit 3 + OkHttp 4 | `3.0.0` / `4.12.0` |
| JSON | `kotlinx.serialization` | `1.8.1` |
| Concurrency | `kotlinx-coroutines` | `1.10.2` |
| Database | Room + KSP | `2.7.1` |
| Key-Value store | DataStore Preferences | `1.1.4` |
| Background work | WorkManager + `@HiltWorker` | `2.10.1` |
| Image loading | Coil 3 | `3.2.0` |
| Animation | Lottie Compose | `6.3.0` |
| Logging | `WiomLog.forClass<T>()` (wraps Timber) | Timber `5.0.1` |
| Crash / monitoring | Sentry | `8.41.0` |
| Analytics | CleverTap | `8.1.0` |
| Push / backend | Firebase BOM | `33.8.0` |
| Camera | CameraX | `1.4.1` |
| ML | ML Kit barcode / text recognition | `17.3.0` / `16.0.1` |
| Location | `play-services-location` | `21.3.0` |
| Media | Media3 | `1.6.0` |
| Images (metadata) | `exifInterface` | `1.3.7` |
| Testing | JUnit4 + MockK + Turbine | `4.13.2` / `1.14.2` / `1.2.0` |
| Network debugging | Chucker (`debugImplementation`) | `4.0.0` |
| Security | `security-crypto` | `1.1.0-alpha06` |

**Assertions:** use `org.junit.Assert.*`. Truth is **not** a dependency in this project — do not
import it or write examples using it.

**Not in this project** (previously listed here in error — do not add without a decision):
LeakCanary, Macrobenchmark, `paging-compose`, `core-splashscreen`, detekt, `kotlinx-datetime`.

---

## What to Avoid

| Avoid | Use instead | Reason |
|-------|------------|--------|
| Gson / Moshi | `kotlinx.serialization` | Native Kotlin, no reflection |
| RxJava | Coroutines + Flow | Kotlin-native, simpler lifecycle |
| `kapt` | `ksp` | Faster incremental builds |
| `LiveData` (new code) | `StateFlow` | Works outside lifecycle, testable |
| `SharedPreferences` **in new code** | DataStore | Type-safe, coroutine-native. **Existing usage (~42 files) is allowed and does not need migrating** — do not refactor it unasked. |
| Glide | Coil 3 | Compose-native, Kotlin-first |
| `GlobalScope` | `viewModelScope` / `lifecycleScope` | Lifecycle-safe |
| Dagger (direct) | Hilt | Less boilerplate, Android-aware |
| `Log.d` / `Log.e`, and raw `Timber` in feature code | `WiomLog.forClass<T>()` | WiomLog is the project abstraction and wraps Timber; 118 files use it |
| `AsyncTask` | Coroutines | Deprecated; coroutines are structured and lifecycle-safe |

---

## Gradle Setup

**Do not copy a version catalog out of this file.** The project already has one, and it is the
only authoritative copy:

| What | Where |
|---|---|
| Version catalog | `gradle/libs.versions.toml` |
| App module config | `app/build.gradle.kts` |
| Feature module template | any existing `feature/*/build.gradle.kts` (e.g. `feature/wallet/`) |

### Adding a new dependency

1. Add the version to `[versions]` in `gradle/libs.versions.toml`
2. Add the artifact to `[libraries]`, referencing it with `version.ref`
3. Add `implementation(libs.<alias>)` to the consuming module's `build.gradle.kts` only —
   never to the root build file
4. Update the Standard Library Stack table above in the same commit, so the two stay in sync
5. Sync and build

### Where the project infrastructure lives

Already built — read the real file, not a template. Listed here because the two bootstrap/legacy
skills that used to document them were retired in the 2026-09-14 skills cleanup.

| Infrastructure | Location |
|---|---|
| Application class (`@HiltAndroidApp`, Timber/SDK init) | `app/src/main/java/com/wiom/csp/WiomCspApplication.kt` |
| MainActivity + `enableEdgeToEdge` | `app/src/main/java/com/wiom/csp/MainActivity.kt` |
| Retrofit / OkHttp / interceptors (auth, JWT, logging) | `core/network/` |
| Analytics scaffold (`AnalyticsTracker`, CleverTap binding) | `core/data/analytics/` |
| SessionManager | `core/data/` |
| Theme + tokens (`WiomColors`, `WiomSpacing`, `WiomTextStyle`) | `core/common/theme/WiomTokens.kt` |
| Network security config | `app/src/main/res/xml/network_security_config.xml` (wired in `AndroidManifest.xml`) |

### Module dependency rules

```kotlin
// feature/{name}/build.gradle.kts
dependencies {
    implementation(project(":core:network"))   // Retrofit instance
    implementation(project(":core:common"))    // WiomLog, WiomLabels, theme, SessionManager

    // NEVER:
    // implementation(project(":core:data"))            ← legacy
    // implementation(project(":core:model"))           ← legacy
    // implementation(project(":feature:other"))        ← cross-feature dependency
}
```

See `android-architecture` for the full module-boundary rules.
## Quick Usage Patterns

### Retrofit + kotlinx.serialization

```kotlin
val retrofit = Retrofit.Builder()
    .baseUrl(BuildConfig.BASE_URL)
    .client(okHttpClient)
    .addConverterFactory(
        Json { ignoreUnknownKeys = true }.asConverterFactory("application/json".toMediaType())
    )
    .build()
```

### Coil 3 in Compose

```kotlin
AsyncImage(
    model = imageUrl,
    contentDescription = null,
    contentScale = ContentScale.Crop,
    modifier = Modifier.fillMaxWidth()
)
```

### Logging — `WiomLog`

Timber is planted once in the Application class. Feature code never calls Timber directly — it
uses `WiomLog`, which wraps it.

```kotlin
// In Application class — the ONLY place Timber is referenced
if (BuildConfig.DEBUG) Timber.plant(Timber.DebugTree())

// Everywhere else (never Log.d, never raw Timber)
private val log = WiomLog.forClass<MyViewModel>()
log.d("message")
log.e(exception, "error context")
```

### DataStore

```kotlin
// Definition
val Context.myDataStore by preferencesDataStore(name = "my_prefs")

// Read
val value: Flow<String> = context.myDataStore.data.map { prefs ->
    prefs[stringPreferencesKey("key")] ?: ""
}

// Write
context.myDataStore.edit { prefs ->
    prefs[stringPreferencesKey("key")] = newValue
}
```

### WorkManager with Hilt

```kotlin
@HiltWorker
class MyWorker @AssistedInject constructor(
    @Assisted context: Context,
    @Assisted params: WorkerParameters,
    private val repository: MyRepository
) : CoroutineWorker(context, params) {
    override suspend fun doWork(): Result = try {
        repository.sync()
        Result.success()
    } catch (e: Exception) {
        if (runAttemptCount < 3) Result.retry() else Result.failure()
    }
}
```
