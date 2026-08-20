---
name: headers
description: Use this skill when implementing or reviewing service-to-service HTTP communication in any WIOM microservice — defines all mandatory headers, MDC key mappings, and header rules per endpoint type (routed events, ingress, read endpoints).
version: 1.0.0
---

## CRITICAL RULES — Read Before Generating

1. **All 4 headers MUST be sent on every routed event dispatch** — `X-Correlation-Id`, `X-Causation-Event-Id`, `X-Source-Service`, `X-Schema-Version`. Missing any one header causes traceability failures and auth rejections downstream.
2. **`X-Idempotency-Token` is required on every ingress endpoint** — missing it must return HTTP 400. Invalid UUID format must also return HTTP 400.
3. **`InboundEventFilter` populates MDC — controllers never call `MDC.put()` directly** — MDC population happens once in the filter; duplication in controllers creates inconsistent values.
4. **`X-Source-Service` value must be `${spring.application.name}`** — never a hardcoded service name string.
5. **Routed event endpoints require all 3 request headers** — `@RequestHeader("X-Causation-Event-Id")`, `@RequestHeader("X-Source-Service")`, and `@RequestHeader("X-Schema-Version")` on every `@PostMapping` in `EventController`.

# Skill: Service-to-Service Headers

## 1. Routed Event Headers (Service → Service)

Every event dispatched via `HttpRoutingPublisher` **must** include all 4 headers. No exceptions.

| Header | Value | MDC Key | Purpose |
|---|---|---|---|
| `X-Correlation-Id` | `event.correlationId()` (fallback: `event.eventId()`) | `correlationId` / `traceId` | Trace ID — same value used for both correlation and tracing |
| `X-Causation-Event-Id` | `event.eventId()` | `causationEventId` | Links current call to the triggering event |
| `X-Source-Service` | `${spring.application.name}` | `actor` | Caller service identity for auth logging and audit |
| `X-Schema-Version` | `"1"` | — | Schema version for payload deserialization |

```java
// HttpRoutingPublisher — sent on every event dispatch
dispatchClient.method(HttpMethod.valueOf(route.method()))
    .uri(route.url())
    .header("X-Correlation-Id", event.correlationId() != null ? event.correlationId() : event.eventId())
    .header("X-Causation-Event-Id", event.eventId())
    .header("X-Source-Service", applicationName)
    .header("X-Schema-Version", "1")
    .body(event)
    .retrieve();
```

---

## 2. Ingress Headers (App → Service)

Headers required for CSP App / Customer App calls to ingress endpoints.

| Header | Required | Rules |
|---|---|---|
| `Authorization` | Yes | `Bearer <jwt>` — API Gateway JWT, verified for CSP identity |
| `X-Idempotency-Token` | Yes | UUID v4 string — missing = 400, invalid format = 400 |

```java
@PostMapping("/ingress/{action}")
public ResponseEntity<?> handleIngress(
        @RequestHeader("X-Idempotency-Token") String idempotencyToken,
        @AuthenticationPrincipal JwtAuthenticationToken jwt,
        @RequestBody SomeRequest request) {

    try {
        UUID.fromString(idempotencyToken);
    } catch (IllegalArgumentException e) {
        return ResponseEntity.badRequest().body(Map.of("error", "INVALID_IDEMPOTENCY_TOKEN"));
    }
    // ...
}
```

---

## 3. Inbound Header → MDC Mapping

`InboundEventFilter` (routed events) and `CorrelationFilter` (all requests) populate MDC from inbound headers.

| Inbound Header | MDC Key | Notes |
|---|---|---|
| `X-Correlation-Id` | `correlationId` / `traceId` | Same value — used for both business tracing and log correlation. Generated as UUID if absent (ingress). |
| `X-Causation-Event-Id` | `causationEventId` | Null for root ingress actions |
| `X-Source-Service` | `actor` | `"system"` if absent |

---

## 4. Read Endpoint Headers

Read endpoints (`GET /{domain}/...`) require only JWT auth. No routing headers needed — these endpoints are not routed via `HttpRoutingPublisher`.

| Header | Required |
|---|---|
| `Authorization` | Yes — JWT with entity ownership claims |

---

## 5. Anomalies — Agent must raise error if

- [BLOCKER] Any routed event handler (`@PostMapping` in `EventController`) is missing `@RequestHeader("X-Causation-Event-Id")` or `@RequestHeader("X-Source-Service")` — these are mandatory for MDC context and auth audit.
- [BLOCKER] `X-Idempotency-Token` header is absent from any ingress endpoint definition — missing it means idempotency cannot be enforced.
- [BLOCKER] Any dispatch call (`HttpRoutingPublisher`) is missing any of the 5 required headers: `Authorization`, `X-Correlation-Id`, `X-Causation-Event-Id`, `X-Source-Service`, `X-Schema-Version`.
- `X-Schema-Version` is hardcoded to anything other than `"1"` without a schema migration.
