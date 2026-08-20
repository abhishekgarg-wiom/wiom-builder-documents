---
name: api-docs
description: Generate and review OpenAPI/HTTP API documentation following CEF v2.0 patterns with authentication, idempotency, and standard response schemas
---

# API Documentation Skill

Use this skill when documenting HTTP endpoints for microservices in the Wiom CSP Platform.

## URL & Controller Naming Convention

### Controller-Level `@RequestMapping`
- **Pattern**: `/{service-name}/{controller-name}`
- **Case**: strictly `kebab-case` for every path segment — no camelCase, no underscores
- The `{service-name}` segment identifies the microservice (e.g. `enforcement`, `quality`, `allocation`)
- The `{controller-name}` segment identifies the resource or domain area handled by that controller

```java
// CORRECT — use the short domain name only, no suffix
@RestController
@RequestMapping("/enforcement/evaluation-cycle")
public class EvaluationCycleController { ... }

@RestController
@RequestMapping("/quality/risk-assessment")
public class RiskAssessmentController { ... }

// WRONG — camelCase is not permitted
@RequestMapping("/enforcement/evaluationCycle")

// WRONG — missing service-name prefix
@RequestMapping("/evaluationCycle")

// WRONG — do not include service suffix (-svc, -srv, -service) in the path
@RequestMapping("/enforcement-svc/evaluation-cycle")
@RequestMapping("/enforcement-srv/evaluation-cycle")
@RequestMapping("/enforcement-service/evaluation-cycle")

// WRONG — do not use camelCase for the service segment
@RequestMapping("/enforcementSrv/evaluation-cycle")
@RequestMapping("/enforcementService/evaluation-cycle")
```

> **Rule**: `{service-name}` is the short domain noun only — `enforcement`, `quality`, `allocation`, `custody`, `intervention`. Strip any `-svc`, `-srv`, `-service` suffix and never camelCase it.

### Method-Level Mappings
- Individual endpoint paths are also `kebab-case`
- Full resolved path follows: `/{service-name}/{controller-name}/{action-or-event}`
- Example: `POST /enforcement/evaluation-cycle/closed`

### Anomaly Conditions
- **STOP** if any `@RequestMapping` path segment contains camelCase or underscores
- **STOP** if a controller's `@RequestMapping` does not begin with `/{service-name}/`
- **STOP** if the controller name and its `@RequestMapping` base path are inconsistent

---

## Key Documentation Elements

### Mandatory OpenAPI Annotations

Every REST controller generated or reviewed under `api/` must include explicit OpenAPI annotations.

- Every `@RestController` must have a class-level `@Tag`
- Every mapped endpoint method (`@GetMapping`, `@PostMapping`, `@PutMapping`, `@DeleteMapping`) must have:
  - `@Operation` with a short summary and a one-sentence description
  - `@ApiResponses` with the concrete response codes that endpoint can return
- Prefer documenting only the statuses the endpoint can actually return in code today
- Minimum expected status coverage by endpoint type:
  - Public health: `200`
  - Read endpoints: `200`, `403`, plus `404` if entity lookup can fail
  - App-ingress mutating endpoints: `200`, `400`, `403`, `404` if applicable, `422`, `500`
  - Internal batch endpoints: `202`, `400`, `403`, `500`
  - Internal routed event endpoints: `200`, `400`, `403`, `422`, `500`

Example:

```java
@RestController
@RequestMapping("/payment-settlement/wallet")
@Tag(name = "Wallet", description = "Wallet balance, withdrawal, and transaction APIs")
public class WalletController {

    @GetMapping("/{cspId}/summary")
    @Operation(summary = "Get wallet summary",
            description = "Returns wallet balance, settlement, and withdrawal eligibility details for a CSP.")
    @ApiResponses({
            @ApiResponse(responseCode = "200", description = "Wallet summary returned successfully"),
            @ApiResponse(responseCode = "403", description = "Caller is not authorized to view wallet summary"),
            @ApiResponse(responseCode = "404", description = "Wallet not found for the requested CSP"),
            @ApiResponse(responseCode = "500", description = "Unexpected internal error")
    })
    public ResponseEntity<WalletSummaryResponse> getWalletSummary(...) { ... }
}
```

### Required Headers (all endpoints)
```http
Authorization: Bearer <service-jwt-token>
X-Source-Service: <calling-service-name>
X-Correlation-Id: <uuid-for-tracing>
Content-Type: application/json
```

### Authorization Matrix Pattern
Document which services are authorized per endpoint and the reject behavior:
```markdown
| Endpoint | Authorized Services | Reject Behavior |
|----------|-------------------|-----------------|
| /service/endpoint | service-name | 403 + LOG_UNAUTHORIZED_INBOUND |
```

### Standard Response Codes
- `200 OK` - Processed successfully (includes no-ops and duplicates)
- `202 Accepted` - Accepted for asynchronous processing (batch/scheduler triggers)
- `400 Bad Request` - Invalid request schema
- `403 Forbidden` - Unauthorized service
- `422 Unprocessable Entity` - Business rule violation
- `500 Internal Server Error` - Database or processing error

### Standard Error Response Schema
```json
{
  "error": "validation_failed|unauthorized|business_rule_violation|internal_error",
  "message": "Human-readable description",
  "request_id": "req-123456",
  "timestamp": "ISO-8601"
}
```

### Idempotency Response Pattern
```json
{
  "status": "duplicate",
  "event_id": "uuid",
  "original_processing": { "timestamp": "ISO-8601", "result": "processed" },
  "message": "Event already processed successfully"
}
```

### State Transition Response Pattern
```json
{
  "status": "processed",
  "event_id": "uuid",
  "csp_id": "string",
  "state_transition": { "from": "STATE_A", "to": "STATE_B", "transition_id": "PT-1" },
  "posture_changed": true,
  "processing_timestamp": "ISO-8601"
}
```

### No-Op Response Pattern
```json
{
  "status": "no_op",
  "event_id": "uuid",
  "reason": "REASON_CODE",
  "current_state": "CURRENT_STATE",
  "processing_timestamp": "ISO-8601"
}
```

## Verification Checklist (Controller Annotation Pass)

- [ ] Every `@RestController` has class-level `@Tag`
- [ ] Every mapped controller method has `@Operation`
- [ ] Every mapped controller method has `@ApiResponses`
- [ ] `@ApiResponses` entries match actual endpoint behavior and status codes
- [ ] Batch trigger endpoints use `202 Accepted` in docs, not `200`
- [ ] Event ingress endpoints document `400/403/422/500` as appropriate
- [ ] Health endpoint documents `200` only unless code returns more

## Anomalies — Agent must raise error if

- A new or modified `@RestController` is missing class-level `@Tag`
- A mapped controller method is missing `@Operation`
- A mapped controller method is missing `@ApiResponses`
- Documented response codes materially disagree with actual controller behavior
- A batch trigger endpoint is documented as `200` when it returns `202`

## Rate Limiting Documentation Template
```markdown
### Per Service Limits
- service-name: N requests/minute

### Per Entity Limits
- Maximum N events per entity per second

### Response Time SLAs
- P50: < Xms | P95: < Xms | P99: < Xms | Timeout: Xs
```

## Monitoring Endpoints (standard)
- `GET /actuator/health` - Health check
- `GET /actuator/metrics` - Metrics
- `GET /actuator/prometheus` - Prometheus scrape

---

## Complete API Reference — Enforcement Service

The Enforcement Service exposes **7 HTTP endpoints** for consuming inbound events from upstream services. All endpoints follow the CEF v2.0 pattern with:

- **Authorization**: ServiceAuthorizationFilter via Permit.io
- **Correlation**: CorrelationFilter for request tracing
- **Ordering**: EventOrderingBuffer for per-CSP sequential processing
- **Idempotency**: Duplicate detection via processed_events table

**Base URL**: `https://enforcement-svc.wiom.internal`

**Service Discovery**: `enforcement-svc` (Kubernetes service name)

### Authentication & Authorization

**Required Headers**:
```http
Authorization: Bearer <service-jwt-token>
X-Source-Service: <calling-service-name>
X-Correlation-Id: <uuid-for-tracing>
Content-Type: application/json
```

**Authorization Matrix**:
| Endpoint | Authorized Services | Reject Behavior |
|----------|-------------------|-----------------|
| `/enforcement/evaluation-cycle-closed` | quality-svc | 403 + LOG_UNAUTHORIZED_INBOUND |
| `/enforcement/quality-at-risk` | quality-svc | 403 + LOG_UNAUTHORIZED_INBOUND |
| `/enforcement/quality-non-compliant` | quality-svc | 403 + LOG_UNAUTHORIZED_INBOUND |
| `/enforcement/quality-compliant` | quality-svc | 403 + LOG_UNAUTHORIZED_INBOUND |
| `/enforcement/quality-recovery` | quality-svc | 403 + LOG_UNAUTHORIZED_INBOUND |
| `/enforcement/integrity-violation` | allocation-svc, intervention-svc, custody-svc | 403 + LOG_UNAUTHORIZED_INBOUND |
| `/enforcement/ci-exit-recommended` | intervention-svc | 403 + LOG_UNAUTHORIZED_INBOUND |

---

### 1. POST /enforcement/evaluation-cycle-closed

**Purpose**: Primary cycle processing trigger that drives evaluation window counter

**Authorized Caller**: quality-svc

**Request Schema**:
```json
{
  "event_id": "string (uuid, required)",
  "event_timestamp": "string (ISO 8601, required)",
  "csp_id": "string (required)",
  "cycle_id": "string (required)",
  "evaluation_window_id": "string (required)",
  "total_sessions": "integer (required)",
  "performance_summary": {
    "avg_response_time_ms": "integer (required)",
    "success_rate": "number (0.0-1.0, required)",
    "availability": "number (0.0-1.0, required)"
  }
}
```

**Response Codes**: 200, 400, 403, 422, 500

**Success Response**:
```json
{
  "status": "processed",
  "event_id": "123e4567-e89b-12d3-a456-426614174000",
  "csp_id": "csp-12345",
  "processing_timestamp": "2026-03-30T10:00:00Z",
  "health_event_emitted": true
}
```

**Processing Behavior**:
1. Increment consecutive_non_compliant_windows if CSP in non-compliant state
2. Update last_evaluation_cycle_processed timestamp
3. Emit ES_HEALTHY_CYCLE_CONFIRMED (per INV-ENF-16)
4. No direct posture changes (bookkeeping only)

**Idempotency**: Duplicate event_id returns 200 with original processing result

---

### 2. POST /enforcement/quality-at-risk

**Purpose**: Performance track entry point - triggers CLEAR → PATTERN_WATCH transition

**Authorized Caller**: quality-svc

**Request Schema**:
```json
{
  "event_id": "string (uuid, required)",
  "event_timestamp": "string (ISO 8601, required)",
  "csp_id": "string (required)",
  "quality_state": "string (enum: AT_RISK, required)",
  "trigger_reason": "string (required)",
  "metrics_snapshot": {
    "avg_response_time_ms": "integer (required)",
    "success_rate": "number (0.0-1.0, required)",
    "p95_response_time_ms": "integer (required)"
  },
  "evaluation_window_id": "string (required)"
}
```

**Response Codes**: 200, 400, 403, 500

**Success Response (State Transition)**:
```json
{
  "status": "processed",
  "event_id": "123e4567-e89b-12d3-a456-426614174000",
  "csp_id": "csp-12345",
  "state_transition": {
    "from": "CLEAR",
    "to": "PATTERN_WATCH",
    "transition_id": "PT-1"
  },
  "posture_changed": false,
  "processing_timestamp": "2026-03-30T10:00:00Z"
}
```

**Success Response (No-Op)**:
```json
{
  "status": "no_op",
  "event_id": "123e4567-e89b-12d3-a456-426614174000",
  "csp_id": "csp-12345",
  "reason": "RECOVERY_HOLD_ACTIVE",
  "current_state": "PATTERN_WATCH",
  "processing_timestamp": "2026-03-30T10:00:00Z"
}
```

**Guard Conditions**:
- `performance_state = CLEAR && recovery_hold = false` → Transition
- `recovery_hold = true` → No-op with LOG_RECOVERY_HOLD_ACTIVE
- Unexpected state → No-op with LOG_UNEXPECTED_PERF_STATE

---

### 3. POST /enforcement/quality-non-compliant

**Purpose**: Escalation trigger for performance track - increments violation counter

**Authorized Caller**: quality-svc

**Request Schema**:
```json
{
  "event_id": "string (uuid, required)",
  "event_timestamp": "string (ISO 8601, required)",
  "csp_id": "string (required)",
  "quality_state": "string (enum: NON_COMPLIANT, required)",
  "violation_details": {
    "failed_metrics": "array of strings (required)",
    "severity": "string (enum: LOW, MODERATE, HIGH, required)",
    "consecutive_failures": "integer (required)"
  },
  "evaluation_window_id": "string (required)"
}
```

**Response Codes**: 200, 400, 403, 500

**Success Response (Escalation)**:
```json
{
  "status": "processed",
  "event_id": "123e4567-e89b-12d3-a456-426614174000",
  "csp_id": "csp-12345",
  "state_transition": {
    "from": "PATTERN_WATCH",
    "to": "RESTRICTED",
    "transition_id": "PT-2"
  },
  "counter_updated": {
    "consecutive_non_compliant_windows": 5,
    "threshold_breached": "P06"
  },
  "posture_changed": true,
  "outbound_events": ["ENFORCEMENT_POSTURE_UPDATED"],
  "processing_timestamp": "2026-03-30T10:00:00Z"
}
```

**Possible Transitions**:
- CLEAR → PATTERN_WATCH (defensive, PT-2 defensive path)
- PATTERN_WATCH → RESTRICTED (PT-2, if counter >= P06)
- RESTRICTED → PRE_EXIT (PT-4, if counter >= P06+P07 && CI gate)

---

### 4. POST /enforcement/quality-compliant

**Purpose**: Auto-clear trigger - always resets performance track to CLEAR

**Authorized Caller**: quality-svc

**Request Schema**:
```json
{
  "event_id": "string (uuid, required)",
  "event_timestamp": "string (ISO 8601, required)",
  "csp_id": "string (required)",
  "quality_state": "string (enum: COMPLIANT, required)",
  "recovery_details": {
    "metrics_normalized": "boolean (required)",
    "consecutive_compliant_windows": "integer (required)",
    "recovery_duration_hours": "integer (required)"
  },
  "evaluation_window_id": "string (required)"
}
```

**Response Codes**: 200, 400, 403, 500

**Success Response**:
```json
{
  "status": "processed",
  "event_id": "123e4567-e89b-12d3-a456-426614174000",
  "csp_id": "csp-12345",
  "state_transition": {
    "from": "RESTRICTED",
    "to": "CLEAR",
    "transition_id": "PT-5"
  },
  "counter_reset": {
    "consecutive_non_compliant_windows": 0
  },
  "posture_changed": true,
  "outbound_events": ["ENFORCEMENT_POSTURE_UPDATED"],
  "recovery_cleared": true,
  "processing_timestamp": "2026-03-30T10:00:00Z"
}
```

**Auto-Clear Guarantee** (INV-ENF-06):
- Always transitions to CLEAR regardless of current state
- Always resets consecutive_non_compliant_windows = 0
- No probation periods or minimum-clear windows
- Emits RESET_CLEARED if recovery_hold was active

---

### 5. POST /enforcement/quality-recovery

**Purpose**: Recovery freeze trigger - stops all performance track escalation

**Authorized Caller**: quality-svc

**Request Schema**:
```json
{
  "event_id": "string (uuid, required)",
  "event_timestamp": "string (ISO 8601, required)",
  "csp_id": "string (required)",
  "quality_state": "string (enum: RECOVERY, required)",
  "recovery_context": {
    "intervention_type": "string (required)",
    "started_at": "string (ISO 8601, required)",
    "estimated_duration_hours": "integer (required)"
  }
}
```

**Response Codes**: 200, 400, 403, 500

**Success Response**:
```json
{
  "status": "processed",
  "event_id": "123e4567-e89b-12d3-a456-426614174000",
  "csp_id": "csp-12345",
  "recovery_hold_activated": true,
  "current_state_preserved": {
    "performance_state": "RESTRICTED",
    "consecutive_non_compliant_windows": 7
  },
  "escalation_frozen": true,
  "processing_timestamp": "2026-03-30T10:00:00Z"
}
```

**Recovery Freeze Behavior** (INV-ENF-05):
- Set recovery_hold = true
- Freeze consecutive_non_compliant_windows counter
- No escalation, no rollback
- Existing consequences remain (PRE_EXIT persists through RECOVERY)
- All subsequent QUAL_STATE_NON_COMPLIANT are no-ops

---

### 6. POST /enforcement/integrity-violation

**Purpose**: FPV evidence collection trigger for integrity track evaluation

**Authorized Callers**: allocation-svc, intervention-svc, custody-svc

**Request Schema**:
```json
{
  "event_id": "string (uuid, required)",
  "event_timestamp": "string (ISO 8601, required)",
  "source_service": "string (required)",
  "csp_id": "string (required)",
  "violation_type": "string (enum: VIO-01 through VIO-09, required)",
  "severity": "string (enum: LOW, MODERATE, HIGH, CRITICAL, required)",
  "evidence": {
    "violation_count": "integer (required)",
    "time_window_hours": "integer (required)",
    "evidence_strength": "string (enum: LOW, MODERATE, HIGH, required)",
    "supporting_data": "object (required)"
  },
  "determination_id": "string (EVS audit package reference, optional)"
}
```

**Response Codes**: 200, 400, 403, 422, 500

**Success Response (Threshold Breach)**:
```json
{
  "status": "processed",
  "event_id": "123e4567-e89b-12d3-a456-426614174000",
  "csp_id": "csp-12345",
  "state_transition": {
    "from": "FPV_CLEAR",
    "to": "FPV_FLAGGED",
    "transition_id": "IT-1"
  },
  "evidence_status": "threshold_breached",
  "timers_started": {
    "investigation_window": "P08",
    "evidence_collection_window": "P162"
  },
  "posture_changed": true,
  "outbound_events": ["ENFORCEMENT_POSTURE_UPDATED"],
  "processing_timestamp": "2026-03-30T10:00:00Z"
}
```

**EVS Compliance** (INV-ENF-17):
- VIO type must be VIO-01 through VIO-09
- determination_id required for FPV transitions
- Evidence evaluation per EVS v1.0 thresholds

---

### 7. POST /enforcement/ci-exit-recommended

**Purpose**: CI exhaustion signal - enables RESTRICTED → PRE_EXIT transition gate

**Authorized Caller**: intervention-svc

**Request Schema**:
```json
{
  "event_id": "string (uuid, required)",
  "event_timestamp": "string (ISO 8601, required)",
  "csp_id": "string (required)",
  "recommendation_context": {
    "intervention_attempts": "integer (required)",
    "last_intervention_date": "string (ISO 8601, required)",
    "exhaustion_criteria": "string (required)",
    "assessment_outcome": "string (required)"
  }
}
```

**Response Codes**: 200, 400, 403, 500

**Success Response**:
```json
{
  "status": "processed",
  "event_id": "123e4567-e89b-12d3-a456-426614174000",
  "csp_id": "csp-12345",
  "ci_exit_recommended": true,
  "gate_enabled": true,
  "posture_changed": false,
  "auto_created": false,
  "processing_timestamp": "2026-03-30T10:00:00Z"
}
```

**Gate Function** (INV-ENF-15):
- Sets ci_exit_recommended = true (flag only)
- No ENFORCEMENT_POSTURE_UPDATED emission
- Enables PT-4 transition (RESTRICTED → PRE_EXIT)
- Auto-creates CSP record if not exists

---

### Common Response Patterns

**400 Bad Request**:
```json
{
  "error": "validation_failed",
  "message": "Request validation failed",
  "details": [
    { "field": "event_timestamp", "error": "must be valid ISO 8601 timestamp" },
    { "field": "csp_id", "error": "must not be null or empty" }
  ],
  "request_id": "req-123456",
  "timestamp": "2026-03-30T10:00:00Z"
}
```

**403 Forbidden**:
```json
{
  "error": "unauthorized",
  "message": "Service not authorized for this endpoint",
  "authorized_services": ["quality-svc"],
  "calling_service": "unknown-svc",
  "request_id": "req-123456",
  "timestamp": "2026-03-30T10:00:00Z"
}
```

**422 Unprocessable Entity**:
```json
{
  "error": "business_rule_violation",
  "message": "FPV transition lacks EVS compliance",
  "violation": {
    "invariant": "INV-ENF-17",
    "rule": "EVS compliance required for FPV determinations",
    "missing": "determination_id"
  },
  "request_id": "req-123456",
  "timestamp": "2026-03-30T10:00:00Z"
}
```

**500 Internal Server Error**:
```json
{
  "error": "internal_error",
  "message": "Database write operation failed",
  "request_id": "req-123456",
  "timestamp": "2026-03-30T10:00:00Z",
  "support_code": "ERR_ENF_DB_WRITE_001"
}
```

**Duplicate Event (200 OK)**:
```json
{
  "status": "duplicate",
  "event_id": "123e4567-e89b-12d3-a456-426614174000",
  "original_processing": {
    "timestamp": "2026-03-30T09:30:00Z",
    "result": "processed"
  },
  "message": "Event already processed successfully",
  "timestamp": "2026-03-30T10:00:00Z"
}
```

---

### Client Integration Examples

**Java Client (Spring Boot)**:
```java
@Service
public class EnforcementServiceClient {

    private final RestTemplate restTemplate;
    private final String enforcementServiceBaseUrl;

    public void sendQualityAtRisk(QualityAtRiskEvent event) {
        HttpHeaders headers = new HttpHeaders();
        headers.set("Authorization", "Bearer " + getServiceToken());
        headers.set("X-Source-Service", "quality-svc");
        headers.set("X-Correlation-Id", UUID.randomUUID().toString());
        headers.setContentType(MediaType.APPLICATION_JSON);

        HttpEntity<QualityAtRiskEvent> request = new HttpEntity<>(event, headers);

        ResponseEntity<EnforcementResponse> response = restTemplate.postForEntity(
            enforcementServiceBaseUrl + "/enforcement/quality-at-risk",
            request,
            EnforcementResponse.class
        );
    }
}
```

**curl — Send Quality At-Risk Event**:
```bash
curl -X POST "https://enforcement-svc.wiom.internal/enforcement/quality-at-risk" \
  -H "Authorization: Bearer ${SERVICE_TOKEN}" \
  -H "X-Source-Service: quality-svc" \
  -H "X-Correlation-Id: $(uuidgen)" \
  -H "Content-Type: application/json" \
  -d '{
    "event_id": "123e4567-e89b-12d3-a456-426614174000",
    "event_timestamp": "2026-03-30T10:00:00Z",
    "csp_id": "csp-12345",
    "quality_state": "AT_RISK",
    "trigger_reason": "RESPONSE_TIME_DEGRADATION",
    "metrics_snapshot": {
      "avg_response_time_ms": 85,
      "success_rate": 0.95,
      "p95_response_time_ms": 150
    },
    "evaluation_window_id": "window-abc123"
  }'
```

**curl — Send Integrity Violation**:
```bash
curl -X POST "https://enforcement-svc.wiom.internal/enforcement/integrity-violation" \
  -H "Authorization: Bearer ${SERVICE_TOKEN}" \
  -H "X-Source-Service: allocation-svc" \
  -H "X-Correlation-Id: $(uuidgen)" \
  -H "Content-Type: application/json" \
  -d '{
    "event_id": "456e7890-e89b-12d3-a456-426614174000",
    "event_timestamp": "2026-03-30T10:00:00Z",
    "source_service": "allocation-svc",
    "csp_id": "csp-12345",
    "violation_type": "VIO-03",
    "severity": "MODERATE",
    "evidence": {
      "violation_count": 15,
      "time_window_hours": 24,
      "evidence_strength": "HIGH",
      "supporting_data": {
        "session_ids": ["sess-1", "sess-2"],
        "customer_impact": "MINIMAL"
      }
    },
    "determination_id": "det-abc123"
  }'
```

---

### Rate Limiting & Performance

**Per Service Limits**:
- quality-svc: 1000 requests/minute
- intervention-svc: 100 requests/minute
- allocation-svc: 500 requests/minute
- custody-svc: 100 requests/minute

**Per CSP Limits**:
- Maximum 10 events per CSP per second
- Burst capacity: 50 events per CSP per minute

**Response Time SLAs**:
- P50: < 100ms | P95: < 500ms | P99: < 1000ms | Timeout: 30s

**Monitoring**: `GET /actuator/health` | `GET /actuator/metrics` | `GET /actuator/prometheus`
