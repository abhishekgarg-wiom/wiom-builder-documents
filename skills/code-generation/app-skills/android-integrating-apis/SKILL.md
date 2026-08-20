---
name: android-integrating-apis
description: Integrates a new REST API endpoint across all four layers. For NEW features, use `android-spec-to-data` instead — it generates into feature-scoped vertical slices. This skill is retained for LEGACY modules that still use the horizontal core/ layout. Use when modifying an existing legacy module's API integration.
---

# Integrating APIs

> ## DEPRECATION NOTICE (2026-04-17)
>
> **For all NEW features**, use `android-spec-to-data` skill instead. It generates DTOs, ApiService, Repository, error model, and mappers into `feature/{name}/data/` — the feature-scoped vertical slice architecture.
>
> **This skill is for LEGACY modules only** — modules that already have their code in `core/model/`, `core/network/`, and `core/data/`. When making small additions to existing legacy modules, follow the patterns below to stay consistent with the existing code. For significant new work on legacy modules, migrate to vertical slices first (see `android-feature-architecture` §4).
>
> **Routing:** `android-feature-navigator` determines which skill to use. If it routed you here, you're working on a legacy module.

Generate all four layers in order for every new endpoint.

## Layer checklist (LEGACY — core/ modules)

- [ ] DTO in `core/model/` *(new features: `feature/{name}/data/dto/`)*
- [ ] `suspend fun` in `ApiService` (`core/network/`) *(new features: `feature/{name}/data/api/`)*
- [ ] Repository method returning `Result<T>` (`core/data/`) *(new features: `feature/{name}/data/repository/`)*
- [ ] ViewModel consuming `onSuccess` / `onFailure`

---

## Layer 1 — DTO (`core/model/`)

```kotlin
@Serializable
data class MyResponse(
    @SerialName("field_name") val fieldName: String,
    @SerialName("amount") val amount: Double? = null,
    @SerialName("items") val items: List<ItemDto> = emptyList(),
)

@Serializable
data class MyRequest(
    @SerialName("account_id") val accountId: Long,
    @SerialName("plan_id") val planId: Int,
)
```

Rules: `@Serializable` + `@SerialName("snake_case")`. Default values for nullable/optional fields. Never Gson.

---

## Layer 2 — ApiService (`core/network/`)

```kotlin
interface MyApiService {
    @GET("v1/resource/{id}")
    suspend fun getResource(@Path("id") id: Long): MyResponse

    @POST("v1/resource/create")
    suspend fun createResource(@Body request: MyRequest): MyResponse

    @GET("v1/resource/list")
    suspend fun getList(@Query("account_id") accountId: Long): List<MyResponse>
}
```

Rules: Always `suspend`. Return DTO directly, not `Response<T>`. Register in `NetworkModule`.

---

## Layer 3 — Repository (`core/data/`)

```kotlin
suspend fun getData(): Result<List<MyItem>> = runCatching {
    apiService.getList(sessionManager.accountId).map { it.toMyItem() }
}

// Mapping extension (same file or <Model>Extensions.kt)
private fun MyResponse.toMyItem() = MyItem(id = fieldName, amount = amount ?: 0.0)
```

Rules: Always `runCatching`. Return `Result<T>`, not raw DTO. Map inside repository. Log failures with `Timber.e(e)`.

---

## Layer 4 — ViewModel consumption

```kotlin
private fun loadData() {
    viewModelScope.launch {
        _uiState.update { it.copy(isLoading = true) }
        repository.getData()
            .onSuccess { data -> _uiState.update { it.copy(isLoading = false, data = data) } }
            .onFailure { e ->
                Timber.e(e)
                _uiState.update { it.copy(isLoading = false, error = e.message) }
                analytics.track(Events.MY_SCREEN_LOAD_FAILED)
            }
    }
}
```

---

## Error handling

| Error type | Cause | Handling |
|-----------|-------|---------|
| `HttpException` | HTTP 4xx/5xx | Caught by `runCatching` → `Result.failure` |
| `IOException` | No internet | Caught by `runCatching` → `Result.failure` |
| Null field | Missing JSON key | Default value in DTO |
| 401 Unauthorized | Expired token | `JwtTokenStore` interceptor handles transparently |

Never swallow silently: always `Timber.e(e)` + `Result.failure` + error state in ViewModel.

---

## Registering new service in Hilt

```kotlin
// NetworkModule.kt — add @Provides
@Provides @Singleton
fun provideMyApiService(retrofit: Retrofit): MyApiService = retrofit.create(MyApiService::class.java)
```

---

## OkHttp config (already in NetworkModule)
- Connect / read / write timeout: 30s
- `JwtTokenStore` interceptor — auto-attaches Bearer token
- Logging interceptor — debug builds only

---

## JWT Interceptor

Complete OkHttp `Interceptor` implementation for JWT auth. Reads token from `JwtTokenStore`, adds the `Authorization: Bearer` header, and handles 401 by refreshing the token and retrying once.

```kotlin
class AuthInterceptor @Inject constructor(
    private val tokenStore: JwtTokenStore,
    private val authRepository: AuthRepository,
) : Interceptor {

    override fun intercept(chain: Interceptor.Chain): Response {
        val token = tokenStore.getAccessToken()

        val request = chain.request().newBuilder()
            .apply { if (token != null) header("Authorization", "Bearer $token") }
            .build()

        val response = chain.proceed(request)

        // If 401, attempt a single token refresh and retry
        if (response.code == 401) {
            response.close()
            val refreshed = runBlocking { authRepository.refreshToken() }
            if (refreshed.isSuccess) {
                val newToken = tokenStore.getAccessToken() ?: return response
                val retryRequest = chain.request().newBuilder()
                    .header("Authorization", "Bearer $newToken")
                    .build()
                return chain.proceed(retryRequest)
            }
            // Refresh failed — propagate 401; caller handles logout
        }

        return response
    }
}
```

**Rules:**
- Register `AuthInterceptor` as a regular interceptor (not network interceptor) so it runs before caching.
- Use `runBlocking` inside the interceptor only — it runs on OkHttp's thread pool, not the main thread.
- On second 401 (refresh also fails), propagate the response; let the ViewModel/Repository handle logout.
- Never store tokens in memory only — `JwtTokenStore` must persist to encrypted storage (Android Keystore).

---

## Gzip + Compression

OkHttp handles gzip decompression automatically when the server sends `Content-Encoding: gzip`. Add an `Accept-Encoding: gzip` request header to signal that the client accepts compressed responses.

```kotlin
// Add to OkHttpClient.Builder() in NetworkModule
.addInterceptor { chain ->
    val request = chain.request().newBuilder()
        .header("Accept-Encoding", "gzip")
        .build()
    chain.proceed(request)
}
```

Note: OkHttp automatically decompresses the response body — no manual decompression needed in the repository or anywhere else.

---

## API Versioning

**Rules:**
- Always include the API version in the URL path: `/v1/`, `/v2/`. Never in a header for routing purposes.
- Add `@Header("X-App-Version")` to Retrofit service interfaces for server-side logging and analytics — this is for observability only, not routing.
- Never break existing `/v1/` endpoints. Add `/v2/` endpoints alongside `/v1/` and migrate clients gradually.

```kotlin
interface TaskApiService {
    // Version in URL path — canonical routing
    @GET("v1/tasks/{id}")
    suspend fun getTask(
        @Path("id") id: String,
        @Header("X-App-Version") appVersion: String = BuildConfig.VERSION_NAME,
    ): TaskDto

    // New version added alongside — v1 still works
    @GET("v2/tasks/{id}")
    suspend fun getTaskV2(
        @Path("id") id: String,
        @Header("X-App-Version") appVersion: String = BuildConfig.VERSION_NAME,
    ): TaskV2Dto
}
```
