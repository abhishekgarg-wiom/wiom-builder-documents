---
name: android-spec-to-data
description: Given a PRD API section, endpoint list, or API spec, generates the complete data layer (DTOs, ApiService, Repository, error handling, Hilt DI) into a feature-scoped vertical slice. Maps DTOs to existing domain models if they exist, or flags fields for the domain-mapping skill. Use when a PRD, API spec, endpoint list, or "here's the API" is provided.
---

# Spec-to-Data — PRD / API Spec → Data Layer

---

## 1. Input: What This Skill Expects

An API definition — usually the API section of a PRD — containing some or all of:

| Section | Required? | What it contains |
|---------|-----------|-----------------|
| Endpoint list | YES | Method + path + purpose |
| Request bodies | YES (for mutations) | JSON fields with types |
| Response bodies | YES | JSON fields with types and annotations |
| Error envelope | YES | Error response shape + error codes |
| Auth pattern | YES | How auth works (Bearer, path params, etc.) |
| Invariants | Recommended | Business rules, state machine, guard conditions |
| Label key registry | Recommended | Label keys returned by the server |

**Accepted formats:** PRD API section, OpenAPI/Swagger YAML, structured markdown with JSON examples, a Postman collection export, or a captured response from the live endpoint.

> **The wire is the source of truth, not the document.** Where a PRD and the actual API response
> disagree, the response wins — build DTOs against the wire and flag the discrepancy. Every
> `@SerialName` must match the real field name exactly; a mismatch fails silently as a null or zero
> and is the hardest class of bug to find here. Pre-build gate Check 10 verifies this.

---

## 2. Output: What This Skill Generates

All output goes into the feature module:

```
feature/{name}/
├── data/
│   ├── api/{Name}ApiService.kt              ← Retrofit interface ONLY
│   ├── dto/
│   │   ├── {Name}Responses.kt               ← Response DTOs (grouped by endpoint or entity)
│   │   └── {Name}Requests.kt                ← Request bodies
│   ├── repository/
│   │   ├── {Name}Repository.kt              ← Interface
│   │   └── Real{Name}Repository.kt          ← Implementation
│   ├── mapper/
│   │   └── {Name}DtoMapper.kt               ← DTO → Domain extensions
│   └── di/
│       └── {Name}DataModule.kt              ← Hilt module
└── domain/
    └── model/
        └── {Name}Error.kt                   ← Structured error model
```

---

## 3. Process: Step by Step

### Step 1: Generate DTOs from Response JSON

For each endpoint response in the spec, create `@Serializable` data classes.

**Rules:**
- One DTO per API response type (not per endpoint — shared shapes get one DTO)
- Every field has `@SerialName("snake_case")`
- Every nullable field has `= null` default
- Every list field has `= emptyList()` default
- Every boolean field has `= false` default
- Every numeric field that can be missing has `= 0` default
- Group into files by entity, not by endpoint

```kotlin
// feature/{name}/data/dto/{Name}Responses.kt
@Serializable
data class CandidateListApiResponse(
    @SerialName("candidates") val candidates: List<CandidateApiResponse> = emptyList(),
)

@Serializable
data class CandidateApiResponse(
    @SerialName("execution_candidate_id") val executionCandidateId: String,
    @SerialName("device_id") val deviceId: String,
    @SerialName("csp_id") val cspId: String,
    @SerialName("state") val state: String,
    @SerialName("reason_code") val reasonCode: String? = null,
    @SerialName("reason_display_template") val reasonDisplayTemplate: String? = null,
    @SerialName("recovery_pending_since") val recoveryPendingSince: String? = null,
    @SerialName("deadline_at") val deadlineAt: String? = null,
    @SerialName("threshold_state") val thresholdState: String? = null,
    @SerialName("is_csp_actionable") val isCspActionable: Boolean = false,
    @SerialName("latest_attention_version") val latestAttentionVersion: Int = 0,
    @SerialName("acked_attention_version") val ackedAttentionVersion: Int = 0,
    @SerialName("unseen_count") val unseenCount: Int = 0,
    @SerialName("verification_attempts") val verificationAttempts: Int = 0,
    @SerialName("verification_status") val verificationStatus: String? = null,
    @SerialName("created_at") val createdAt: String? = null,
    @SerialName("updated_at") val updatedAt: String? = null,
)
```

### Step 2: Generate Request Bodies

```kotlin
// feature/{name}/data/dto/{Name}Requests.kt
@Serializable
data class SubmitProofApiRequest(
    @SerialName("frontPhotoUrl") val frontPhotoUrl: String,
    @SerialName("backPhotoUrl") val backPhotoUrl: String,
    @SerialName("latitude") val latitude: Double? = null,
    @SerialName("longitude") val longitude: Double? = null,
    @SerialName("isOcrVerified") val isOcrVerified: Boolean = false,
)

@Serializable
data class ReportUnableApiRequest(
    @SerialName("reason") val reason: String,
)

@Serializable
data class AttentionAckApiRequest(
    @SerialName("ackedAttentionVersion") val ackedAttentionVersion: Int,
)
```

### Step 3: Generate Retrofit ApiService

**ONLY the interface. No DTOs, no request bodies — those are in `dto/`.**

```kotlin
// feature/{name}/data/api/{Name}ApiService.kt
interface PickupApiService {

    @GET("api/netbox-recovery/csp/{cspId}/candidates")
    suspend fun listCandidates(
        @Path("cspId") cspId: String,
    ): CandidateListApiResponse

    @GET("api/netbox-recovery/csp/{cspId}/candidates/{id}")
    suspend fun getCandidate(
        @Path("cspId") cspId: String,
        @Path("id") id: String,
    ): CandidateApiResponse

    @POST("api/netbox-recovery/csp/{cspId}/candidates/{id}/acknowledge")
    suspend fun acknowledge(
        @Path("cspId") cspId: String,
        @Path("id") id: String,
    ): CandidateApiResponse

    @POST("api/netbox-recovery/csp/{cspId}/candidates/{id}/submit-proof")
    suspend fun submitProof(
        @Path("cspId") cspId: String,
        @Path("id") id: String,
        @Body request: SubmitProofApiRequest,
    ): CandidateApiResponse

    @POST("api/netbox-recovery/csp/{cspId}/candidates/{id}/report-unable")
    suspend fun reportUnable(
        @Path("cspId") cspId: String,
        @Path("id") id: String,
        @Body request: ReportUnableApiRequest,
    ): CandidateApiResponse

    @POST("api/netbox-recovery/csp/{cspId}/candidates/{id}/ack")
    suspend fun ackAttention(
        @Path("cspId") cspId: String,
        @Path("id") id: String,
        @Body request: AttentionAckApiRequest,
    ): AttentionAckApiResponse
}
```

### Step 4: Generate Structured Error Model

Parse the error envelope from the spec into a sealed class:

```kotlin
// feature/{name}/domain/model/{Name}Error.kt
sealed class PickupError(val labelKey: String) {
    // From spec §1.0 error codes
    data object CandidateNotFound : PickupError("pickup.error.candidateNotFound")
    data object CspMismatch : PickupError("pickup.error.cspMismatch")
    data object InvalidTransition : PickupError("pickup.error.invalidTransition")
    data object InvalidCandidateState : PickupError("pickup.error.invalidCandidateState")
    data object TerminalStateWrite : PickupError("pickup.error.terminalStateWrite")
    data object VerificationAttemptsExhausted : PickupError("pickup.error.verificationAttemptsExhausted")
    data object InvalidPhotoUrl : PickupError("pickup.error.invalidPhotoUrl")
    data object StaleAttentionAck : PickupError("pickup.error.staleAttentionAck")
    data object DuplicateActiveCandidate : PickupError("pickup.error.duplicateActiveCandidate")
    data object NetworkError : PickupError("pickup.error.network")
    data class Unknown(val code: String, val message: String) : PickupError("pickup.error.unknown")
}
```

### Step 5: Generate Error Parser

```kotlin
// feature/{name}/data/mapper/{Name}ErrorParser.kt
object PickupErrorParser {

    fun parse(throwable: Throwable): PickupError = when (throwable) {
        is IOException -> PickupError.NetworkError
        is HttpException -> parseHttpError(throwable)
        else -> PickupError.Unknown(code = "UNKNOWN", message = throwable.message ?: "")
    }

    private fun parseHttpError(e: HttpException): PickupError {
        val body = e.response()?.errorBody()?.string() ?: return PickupError.Unknown("HTTP_${e.code()}", e.message())
        return try {
            val json = Json.decodeFromString<ErrorApiResponse>(body)
            when (json.errorCode) {
                "CANDIDATE_NOT_FOUND" -> PickupError.CandidateNotFound
                "CSP_MISMATCH" -> PickupError.CspMismatch
                "INVALID_TRANSITION" -> PickupError.InvalidTransition
                "INVALID_CANDIDATE_STATE" -> PickupError.InvalidCandidateState
                "TERMINAL_STATE_WRITE" -> PickupError.TerminalStateWrite
                "VERIFICATION_ATTEMPTS_EXHAUSTED" -> PickupError.VerificationAttemptsExhausted
                "INVALID_PHOTO_URL" -> PickupError.InvalidPhotoUrl
                "STALE_ATTENTION_ACK" -> PickupError.StaleAttentionAck
                "DUPLICATE_ACTIVE_CANDIDATE" -> PickupError.DuplicateActiveCandidate
                else -> PickupError.Unknown(code = json.errorCode, message = json.message)
            }
        } catch (_: Exception) {
            PickupError.Unknown(code = "PARSE_FAILED", message = body.take(200))
        }
    }
}

@Serializable
data class ErrorApiResponse(
    @SerialName("error_code") val errorCode: String = "",
    @SerialName("message") val message: String = "",
    @SerialName("status") val status: Int = 0,
)
```

### Step 6: Generate Repository

```kotlin
// feature/{name}/data/repository/{Name}Repository.kt (INTERFACE)
interface PickupRepository {
    fun listCandidates(): Flow<Result<List<PickupCandidate>>>
    fun getCandidate(candidateId: String): Flow<Result<PickupCandidate>>
    suspend fun acknowledge(candidateId: String): Result<PickupCandidate>
    suspend fun submitProof(candidateId: String, request: SubmitProofParams): Result<PickupCandidate>
    suspend fun reportUnable(candidateId: String, reason: String): Result<PickupCandidate>
    suspend fun ackAttention(candidateId: String, version: Int): Result<Unit>
}

// feature/{name}/data/repository/Real{Name}Repository.kt (IMPLEMENTATION)
@Singleton
class RealPickupRepository @Inject constructor(
    private val api: PickupApiService,
    private val session: SessionManager,
) : PickupRepository {

    private val log = WiomLog.forClass<RealPickupRepository>()

    private fun cspId(): String = session.cspId
        ?: throw IllegalStateException("cspId not available in session")

    override fun getCandidate(candidateId: String): Flow<Result<PickupCandidate>> = flow {
        log.d("get", "candidateId=$candidateId")
        emit(runCatching {
            api.getCandidate(cspId(), candidateId).toDomain()
        }.recoverCatching { throw PickupErrorParser.parse(it) as Throwable }
         .onFailure { log.e("get", "getCandidate($candidateId) failed", it) })
    }.flowOn(Dispatchers.IO)

    override suspend fun acknowledge(candidateId: String): Result<PickupCandidate> =
        withContext(Dispatchers.IO) {
            log.d("acknowledge", "id=$candidateId")
            runCatching {
                api.acknowledge(cspId(), candidateId).toDomain()
            }.onFailure { log.e("acknowledge", "failed", it) }
        }

    // ... other methods follow same pattern
}
```

**Repository rules:**
- Every `Flow`-returning method has `.flowOn(Dispatchers.IO)`
- Every `suspend` method uses `withContext(Dispatchers.IO)`
- Errors are parsed via `{Name}ErrorParser`
- DTO → Domain mapping uses extensions from `mapper/`
- `runCatching` wraps every API call
- Log with `WiomLog`, never Timber directly

### Step 7: Generate DTO → Domain Mapper

```kotlin
// feature/{name}/data/mapper/{Name}DtoMapper.kt
import com.wiom.csp.feature.{name}.domain.model.*

fun CandidateApiResponse.toDomain(): PickupCandidate = PickupCandidate(
    id = executionCandidateId,
    deviceId = deviceId,
    state = CandidateState.fromString(state),
    deadlineDisplay = deadlineAt ?: "",          // TODO: format in presentation layer
    thresholdState = ThresholdState.fromString(thresholdState ?: "NORMAL"),
    isCspActionable = isCspActionable,
    verificationAttempts = verificationAttempts,
    maxVerificationAttempts = 3,                  // from spec invariant INV-17
    verificationStatus = verificationStatus?.takeIf { it != "NONE" },
    rejectionReason = null,                       // GAP A2-G01 — not in API response
    unseenCount = unseenCount,
    customerName = "",                            // GAP A2-G03 — not in API response
    customerMobile = "",                          // GAP A2-G03
    customerAddress = "",                         // GAP A2-G03
)
```

**Mapper rules:**
- Pure extension functions — no side effects
- Every GAP (field UI needs but API doesn't have) is commented with the gap ID
- Every field that needs transformation is marked with TODO
- Mapper lives in `data/mapper/`, NOT inside the Repository class

### Step 8: Generate Hilt Module

```kotlin
// feature/{name}/data/di/{Name}DataModule.kt
@Module
@InstallIn(SingletonComponent::class)
object PickupDataModule {

    @Provides @Singleton
    fun providePickupApiService(
        retrofit: Retrofit,           // ← from core/network
    ): PickupApiService = retrofit.create(PickupApiService::class.java)

    @Provides @Singleton
    fun providePickupRepository(
        real: RealPickupRepository,
        mock: MockPickupRepository,
        @Named("isMock") isMock: Boolean,
    ): PickupRepository = if (isMock) mock else real
}
```

---

## 4. DTO → Domain Mapping Rules

| Scenario | Rule |
|----------|------|
| API field maps 1:1 to domain field | Direct assignment |
| API returns raw string, domain needs enum | Use `EnumType.fromString(value)` with safe fallback |
| API field is nullable, domain field is required | Provide default: `apiField ?: ""` or `?: 0` |
| API returns `"NONE"`, domain uses `null` | `.takeIf { it != "NONE" }` |
| UI needs a field that API doesn't have | Set default + add `// GAP` comment |
| API has a field that UI doesn't need | Don't map it — it's simply not in the domain model |
| API returns a timestamp, UI needs formatted display | Map raw value; formatting happens in presentation layer |
| API returns paise (Long), UI needs display string (String) | Map both: `amountPaise` (Long) + `amountDisplay` (String) if server sends both |

---

## 5. Checklist Before Declaring Done

```
□ DTOs in feature/{name}/data/dto/ — NOT in ApiService file
□ Every DTO field has @SerialName("snake_case")
□ Every nullable DTO field has = null default
□ ApiService in feature/{name}/data/api/ — ONLY Retrofit interface, no DTOs
□ All suspend functions, return DTO directly (not Response<T>)
□ Repository interface in feature/{name}/data/repository/
□ RealRepository with runCatching + WiomLog + flowOn(Dispatchers.IO)
□ Error model in feature/{name}/domain/model/{Name}Error.kt
□ Error parser in feature/{name}/data/mapper/{Name}ErrorParser.kt
□ DTO → Domain mapper in feature/{name}/data/mapper/ — NOT in Repository
□ Every GAP commented with gap ID
□ Hilt module in feature/{name}/data/di/ creates ApiService from shared Retrofit
□ No files generated in core/data/, core/model/, or core/network/service/
□ Mock repository created for debug/testing
```
