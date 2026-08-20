---
name: app-surface
description: Generate app-facing API surface layers from Surface Contract markdown plus OS/PRD, including facade services, response DTOs, identity extraction, permission view resolution, formatting utilities, and optional second-pass OpenAPI transport binding.
version: 1.0.0
---

# App Surface Skill

Use this skill when building or regenerating app-facing surfaces (for example wallet home, earnings, deposit, withdrawal history, bank account surfaces) from a Surface Contract document.

This skill is for the **app presentation layer**. It complements (not replaces) domain/event/service generation from other backend skills.

---

## Prerequisite Skills (load first)

`services`, `auth`, `headers`, `api-docs`, `config`, `testing`, `coding-standards`

---

## Required Inputs

1. LOCKED OS document
2. Companion PRD YAML
3. Surface Contract markdown (source of app-facing request/response shapes)

Optional input:
- OpenAPI source linked to the same Surface Contract path (embedded section or companion file with same base name)

---

## Authority and Conflict Resolution

When sources conflict, resolve in this order:

1. **LOCKED OS** - invariants, state/permission constraints, business boundaries
2. **Surface Contract** - app response/request payload shape and display semantics
3. **OpenAPI from Surface Contract context** - endpoint transport details (path, status, headers, operation ids)
4. Existing implementation details

If OS and Surface Contract conflict, OS wins and the contract must be corrected.

---

## Two-Run Generation Modes

### Mode A - Contract-Core Run (no OpenAPI yet)

Generate:
- app-surface facade services
- app-surface DTOs
- identity accessor + typed identity record
- permission view resolver
- formatting utilities
- unit tests for all new business/presentation classes

Default behavior:
- do **not** generate/modify transport-final controllers unless explicitly requested
- do not leave placeholders; produce fully executable code only

### Mode B - OpenAPI Bind Run (OpenAPI linked to Surface Contract available)

Generate/update:
- controllers and route bindings
- OpenAPI annotations and response documentation
- request/header/query bindings to match the OpenAPI spec exactly

Requirements:
- preserve Mode A facade signatures unless intentionally versioned
- map each OpenAPI operation to an existing facade method (or add interface-backed method first)
- OpenAPI source must be embedded in the selected Surface Contract or provided as a same-base companion file

---

## Target Structure (Template)

```text
src/main/java/<root-package>/
  api/<surface>/
    <Surface>Controller.java
    <Surface>FacadeService.java
    <Surface>PermissionViewResolver.java
    <IdentityAccessor>.java
    <Identity>.java
    <Surface>Formatting.java
    dto/
      <Surface>*Request.java
      <Surface>*Response.java
```

Notes:
- `@RestController` classes remain thin transport adapters.
- `*FacadeService` is the composition/orchestration layer for app responses.

---

## Implementation Rules

### 1) Interface-First Service Calls (mandatory)

Before generating facade/controller methods:

1. Read every dependent `application/*Service.java` interface.
2. Extract exact signatures (name, params, return type).
3. Call only those signatures.
4. If a required method is missing, add it to interface + impl first, then call it.

Never invent method calls from controllers/facades.

### 2) Facade Layer Responsibilities

- Facade methods for reads: `@Transactional(readOnly = true)`
- Facade methods for mutations: `@Transactional`
- Facade may aggregate read data from multiple services and, when needed, read repositories directly for response projection assembly
- Facade direct repository/client access must remain read-side only

Forbidden in facades using direct repository/client access:
- `save`, `delete`, state mutation writes
- direct outbox publish or event emission plumbing
- hidden business-state transitions

Write-side state transitions must remain in `application/` services.

### 3) Controller Responsibilities

- Controllers call facade/application methods only
- No repository access in controllers
- Add `@CheckPermission` on non-public endpoints
- Validate idempotency headers and request constraints at the boundary
- Keep controller methods thin and deterministic

### 4) Identity and Permission Shaping

- Use typed identity accessor pattern (for example `CspIdentityAccessor`)
- Claim names must be configuration-backed (not hardcoded literals spread across code)
- Endpoint auth (`@CheckPermission`) and response permissions are separate concerns:
  - endpoint auth controls access
  - response permission payload controls UI affordances

Response permission shaping must be deterministic and based on identity/policy data.

### 5) DTO and Formatting Rules

- Use explicit DTOs (`record` + builder where useful), no generic map payloads
- Keep formatting in dedicated utility classes, not controllers
- Follow Surface Contract for:
  - formatted display values vs raw values
  - timestamp format and timezone behavior
  - enum/string representations

### 6) Time Source

- No direct `Instant.now()` / `LocalDate.now()` in app-surface business logic
- Use injected `ClockService` for any current-time-dependent behavior
- Keep timezone conversion explicit and testable

### 7) Error and Validation

- Validate inbound request DTOs with Bean Validation (`@Valid`)
- Validate query-parameter combinations at boundary/facade as required by contract
- Map failures via global exception handler into structured error responses

---

## OpenAPI Bind Mapping (Mode B)

Maintain an explicit mapping table while binding transport:

| OpenAPI operationId | Controller method | Facade method | Status/headers verified |
|---|---|---|---|
| `<operation_id>` | `<controllerMethod>` | `<facadeMethod>` | Yes |

All OpenAPI operations in scope must be mapped; no orphan operations.

---

## Testing Requirements

- Each new `*FacadeService` has a companion unit test with positive + negative paths
- Formatting utility has deterministic unit tests (amount/date/timezone/sign formatting)
- Identity accessor has tests for missing/invalid claims and success path
- In Mode B, add/update controller tests for transport binding, headers, and status behavior
- Add/refresh contract-shape assertions for key response payloads

---

## Verification Checklist

- [ ] Required inputs loaded: LOCKED OS + PRD + Surface Contract
- [ ] Mode selected correctly (A without OpenAPI, B with OpenAPI)
- [ ] All facade/controller service calls match actual interface signatures
- [ ] No controller has repository/client access
- [ ] Any facade direct repository/client access is read-side only
- [ ] All time-dependent logic uses `ClockService`
- [ ] Endpoint auth and response permission shaping are both implemented
- [ ] DTO fields and semantics match Surface Contract
- [ ] No placeholders, deferred stubs, or TODO-style incomplete logic
- [ ] Companion tests exist for all new app-surface business/presentation classes
- [ ] `mvn compile` passes for the affected service module

Mode-specific checks:
- [ ] **Mode A**: no transport-final controller assumptions added without OpenAPI (unless explicitly requested)
- [ ] **Mode B**: every OpenAPI operation is mapped to a controller + facade method and verified
- [ ] **Mode B**: OpenAPI source used for bind is linked to the same Surface Contract path (embedded or same-base companion)

---

## Anomalies — Agent must raise error if

- A controller/facade calls a service method not declared on the service interface
- A `@RestController` directly accesses repository/client classes
- A facade with direct repository/client access performs write-side operations
- App-surface business logic uses direct system `now()` calls instead of `ClockService`
- Response permissions are hardcoded in a way that bypasses identity/policy inputs
- Surface Contract fields are omitted/renamed without explicit versioning
- OpenAPI bind run leaves unmapped operations or mismatched status/header behavior
- OpenAPI bind uses a source unrelated to the selected Surface Contract path
- Any placeholder logic is left in generated output (`TODO`, dummy returns, incomplete stubs)
