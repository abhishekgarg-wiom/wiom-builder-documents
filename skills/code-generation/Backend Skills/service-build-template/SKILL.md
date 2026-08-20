---
name: service-build-template
description: Generic template for building any WIOM microservice from its OS. Defines the mandatory §0-§14 structure that every service-specific build skill must follow. Load this template BEFORE loading the service-specific skill.
---

## CRITICAL RULES — Read Before Generating

1. **Dockerfile: do not improvise** — before writing the Dockerfile, re-read the `architecture` skill §3 code block and copy it substituting only `{service-name}`. Two-stage, `amazoncorretto:21.0.2-alpine3.19`, Datadog agent, `ENVIRONMENT` arg — all mandatory. See §3 negative examples for what NOT to do.
2. **Interface-first generation is mandatory** — Pass 3 writes `*Service.java` interfaces; Pass 5 reads them from disk before generating any controller. Never generate a controller call to a method that does not exist on the interface.
3. **Library call signatures must be copied from the skill** — do not rearrange or add arguments. The correct Namastack call is `outbox.schedule(event, partitionKey)` — 2 args, event object first, partition key string second.
4. **Never advance a pass without completing its verification** — compile must pass after Pass 9.5 before proceeding to Pass 10.
5. **Shared-lib imports must be verified from source** — never guess package names. `CheckPermission` is `com.wiom.infra.security.CheckPermission`; the package `com.wiom.auth` does not exist.

## Pre-Generation Checklist

Before writing any file in each pass, re-read the corresponding skill section — not from memory:

| Pass | Skill section to re-read before writing |
|------|----------------------------------------|
| 1 | `architecture` §3 Dockerfile (read the code block, copy it) + `config` §Mandatory application.yml Blocks |
| 2 | `database` §Flyway Migration Template + §Enum Reference Tables |
| 3 | `domain` §State machine class template + `guards` §Pattern Overview |
| 4 | `event-publisher` §EventSender + §outbox.schedule signature |
| 5 | Read generated `*Service.java` files from disk, then `auth` §5 import path |
| 6 | `aws-scheduling` §Exposing the Task API |
| 7 | `logging` §2 logback-spring.xml |
| 8 | `testing` §Complete Testing Template |
| 9 | `deployment` §Kubernetes Deployment |

---

# Service Build Template

This skill defines the **mandatory structure** for building any WIOM microservice. Every service-specific build skill (e.g., `das-build`, `enforcement-build`, `compensation-build`) must follow this template.

**Authority chain:** OS (LOCKED) → This template (structure) → Service-specific skill (content) → Code

**Prerequisite skills (load ALL before generating any code):**
architecture, config, database, domain, guards, services, events, event-publisher, routing-regisgtry, auth, headers, health-check, logging, aws-scheduling, testing, coding-standards, api-docs

---

## How to Use This Template

1. **Read the service's OS** — the LOCKED OS document is the sole source of truth for what to build.
2. **Read this template** — it defines the sections your service-specific build skill must contain (or the PRD fallback below when no such skill exists).
3. **Service-specific build skill** — if one exists (e.g. `das-build`, `enforcement-build`), read it; it fills in the template with service-specific content. If **none** exists, follow **When no service-specific build skill exists** below instead of step 3.
4. **Generate code** following the 10-pass structure defined in `CLAUDE.md`.

If the OS does not define something required by a section below, **flag it as a gap** — in the service-specific skill when one exists, or in the companion PRD / OS when using the PRD fallback. Do not invent.

### When no service-specific build skill exists

Use this branch when the service has a LOCKED OS and (typically) a companion **`docs/os/<service>-prd.yaml`**, but **no** `*-build` skill in `docs/codegen-rules/skills/`.

- **Authority:** LOCKED OS + companion PRD YAML (if present) + OpenAPI from the PRD `interfaces` block. Resolve `spec_ref` to **one repo-relative path** (e.g. `docs/api-specs/<service>.yaml`); do not guess between duplicate specs at repo root vs `docs/`.
- **§0 / identity:** Derive service name, API prefix, and Java root package from OS + PRD (`service_id`, etc.). If extending an **existing** Maven module, respect **grandfathered** `artifactId` / package per **`architecture`** skill §2a and **`coding-standards`** legacy rules — do not rename modules or packages unless explicitly requested.
- **Inbound events (PRD `events[]`):** Map each consumed event’s `handler:` label to a **thin controller** plus **`Inbound*ProcessingService`** (or equivalent) with **one transactional method per event**. Treat names like `*EventHandler` as **logical** handler names in the PRD, not a mandate for a parallel architecture of heavyweight handler beans unless the repo already standardizes on that.
- **`processed_events`:** Rows are unique on `(event_id, partition_key)`. Set `partition_key` from the PRD event’s **`partition_key` template** expanded with payload fields (e.g. `wallet_id`, `csp_id`). If the PRD `idempotency:` section only lists `eventId`, **still** derive `partition_key` from **`events[].partition_key`** — do not insert with a guessed constant unless the OS/PRD defines service-wide dedupe that way.
- **Downstream wiring:** PRD `dependencies[].service` short names may differ from runtime `spring.application.name` or registry entries — map using platform truth or **flag a gap**; do not hardcode guessed subscriber URLs.

Cross-check: **`events`** (CEF pipeline, `processed_events` semantics), **`event-publisher`** (outbox), **`database`** (migrations).

---

## §0 Service Identity (REQUIRED)

Every service skill must define:

| Key | Description | Example |
|-----|-------------|---------|
| Service name | Full name for directory, pom.xml | `demand-allocation-service` |
| Kubernetes service name | Used in `X-Source-Service` header | `demand-allocation-svc` |
| API prefix | Short noun for URL paths (strip `-svc`, `-service`) | `das` |
| Package | Java package root | `com.wiom.das` |
| Port | Default server port | `8080` |
| Database | PostgreSQL database name | `demand_allocation_db` |
| Source service header | Value for `X-Source-Service` on outbound events | `demand-allocation-svc` |

**Naming rules (from api-docs skill):**
- API prefix = short domain noun, kebab-case, no `-svc`/`-service` suffix
- All URL path segments must be kebab-case
- Controller `@RequestMapping` pattern: `/{api-prefix}/{controller-name}`

---

## §1 State Machine (REQUIRED)

Every service owns at least one state machine. Define from OS §4.

### What to Include

1. **State enum** — all states the entity can be in
2. **State diagram** — ASCII representation of transitions
3. **Transition table** — each row: From → To → Trigger → Guard → Emission
4. **Invariants enforced** — which INV-* invariants the state machine enforces

### Template

```
State Enum:
  - List all states from OS §4

Transition Table:
  | # | From | To | Trigger | Guard | Emission |
  |---|------|----|---------|-------|----------|
  | T1 | ... | ... | ... | ... | ... |

Invariants Enforced:
  - INV-XXX-01: <description> → <enforcement mechanism>
```

**Rules:**
- Lifecycle **state / status** changes only through a **single domain choke point** (often `{Aggregate}StateMachine`, but the type name may differ — see **`domain`** skill). No direct `setState` / `setStatus` on aggregates from application code outside that API.
- Every transition passes through at least one guard before the state field changes.
- Guards may **return result objects** with structured `error_code` on failure, **or** **throw typed domain exceptions** that expose `error_code` — consistent with **`domain`** and **`guards`**. Do **not** let raw/generic exceptions reach the HTTP boundary; map at the controller/`@ControllerAdvice` layer per **`CLAUDE.md`**.
- All state-mutating use-cases are `@Transactional` at the application service boundary.

---

## §2 Secondary State/Band Management (CONDITIONAL)

Some services manage secondary state dimensions (e.g., DAS has Exposure Bands, Enforcement has Performance/Integrity tracks). Define from OS §4.

### What to Include (if applicable)

1. **Enum** — all bands/tracks/states
2. **Transition rules** — what triggers band changes
3. **Recalculation timing** — event-driven or cycle-boundary
4. **Precedence rules** — if multiple dimensions exist, how they resolve

If the service has no secondary state dimension, mark this section as **N/A**.

---

## §3 Core Algorithm (CONDITIONAL)

Some services have a core algorithm beyond state transitions (e.g., DAS has the 7-stage routing pipeline, Compensation has settlement calculation). Define from OS §4.

### What to Include (if applicable)

1. **Algorithm stages** — ordered steps, none may be skipped
2. **Input** — what data each stage reads
3. **Output** — what each stage produces
4. **Determinism guarantee** — same input must produce same output (if required by OS)

If the service has no core algorithm, mark this section as **N/A**.

---

## §4 Handler Table (REQUIRED)

The most critical section. Maps every inbound event and ingress action to its processing logic.

### Contract-First Rule (prevents interface mismatch)

The service interface is the **single source of truth** for what methods exist. Generation follows a strict order:

1. **Pass 3** generates `*Service.java` interfaces and `*ServiceImpl.java` implementations. The handler table below defines what methods to put on each interface.
2. **Pass 5** reads the already-generated `*Service.java` files from disk, extracts method signatures, and generates controllers that call **only those exact methods**. If a method is missing from the interface, add it to the interface and impl first — never generate a controller call to a non-existent method.

For every endpoint in §4.1 and §4.2, the handler table **must** define:
1. The **controller method signature** — HTTP verb, path, params, return type
2. The **service method call** — the exact method name and parameter list that the controller calls

**Identity resolution rule:** Controllers always use **explicit path/query params** (`@PathVariable UUID walletId`, `@RequestParam UUID cspId`). Identity is resolved by the caller (API Gateway, `CspIdentityAccessor`), not by the controller removing params and magically reading JWT. Service interface methods always take explicit IDs — never zero-arg convenience methods that assume a security context.

### 4.1 Inbound Event Handlers (EventController)

For each consumed event, define:

```
#### H-{NN}: {EVENT_TYPE}

| Aspect | Value |
|--------|-------|
| **Endpoint** | `POST /{api-prefix}/events/{event-kebab-case}` |
| **Controller params** | `@Valid @RequestBody {InboundEventRecord} event` — the record lives in `domain/event/inbound/` (single definition; no duplicate `api/*Request`) |
| **Service call** | `processingService.process{EventType}(event)` (or `handle{EventType}(event)` per service convention) |
| **Source** | `{source-service-name}` |
| **Auth** | `@CheckPermission(action="RECEIVE", resource="{EVENT_TYPE}")` |
| **Idempotency** | `processed_events(event_id, partition_key)` |
| **Guard: {name}** | {condition} → {HTTP status} `{LOG_CODE}` |
| **Mutation** | {what state changes} |
| **Emission** | {what events are emitted} |
| **Audit** | {internal audit event} |
```

**Rules (from events skill):**
- Every handler follows CEF pipeline: Auth → Correlation → Ordering → Idempotency → Guards → Mutation → Emission
- Idempotency check is FIRST — before any business logic
- Guards throw typed exceptions (`EntityNotFoundException`, `NoOpGuardException`, `InvalidTransitionException`)
- Mutation + audit + processed_events + outbox all in same `@Transactional`
- `EventSender` has NO `@Transactional` — participates in caller's transaction

### 4.2 REST Handlers (WalletController, AdminController, etc.)

For each REST endpoint, define:

```
#### R-{NN}: {Action Name}

| Aspect | Value |
|--------|-------|
| **Endpoint** | `GET/POST /{api-prefix}/{resource}/{action}` |
| **Controller params** | `@PathVariable UUID walletId, @Valid @RequestBody {Request} request` |
| **Service call** | `walletService.doSomething(walletId, request.field(), correlationId)` |
| **Return type** | `ResponseEntity<{Response}>` |
| **Auth** | `@CheckPermission(action="...", resource="...")` |
| **Validation** | Bean Validation on request body |
| **Guard: {name}** | {condition} → {HTTP status} `{LOG_CODE}` |
| **Mutation** | {what state changes} |
| **Emission** | {canonical outbound event} |
```

**The `Service call` row is the binding contract.** The service interface must have exactly that method. The controller must call exactly that method. If the two don't match, compilation fails.

**Rules:**
- **All identity params are explicit** — `@PathVariable UUID walletId`, `@RequestParam UUID cspId`. Never zero-arg methods that assume JWT context.
- Auth: `@CheckPermission` on every non-public method
- Validation: `@Valid` on every `@RequestBody`
- Controllers are thin — call service, map to response DTO, return. No `if/else`, no repository calls.

---

## §5 Guard Functions (REQUIRED)

List every guard function with its log code and HTTP status.

### Template

| Guard | Log Code | HTTP | Condition |
|-------|----------|------|-----------|
| `guard{Name}` | `LOG_{DESCRIPTION}` | {status} | {what it checks} |

**Consolidation (payment-style services):** Prefer a single `domain/guard/{Service}Guards.java` with static `GuardResult check*(...)` methods over many one-method guard classes when the OS lists many small invariants — reduces file churn and matches reference `payment-svc` layout.

**Rules (from guards skill):**
- Guards are pure boolean checks — no side effects
- Throw specific exception types: `EntityNotFoundException` (404), `NoOpGuardException` (200), `InvalidTransitionException` (422), `InvalidPayloadException` (400), `UnauthorizedSourceException` (403)
- Every guard path is defined — no undefined state combinations (CLAUDE.md Rule 7)
- Guards log before throwing with `LOG_*` prefix

---

## §6 Parameters (REQUIRED)

All OS parameters as `@ConfigurationProperties`. Every value must be YAML-tunable.

### Template

```java
@ConfigurationProperties(prefix = "{api-prefix}")
@Validated
public class {Service}Properties {
    // Group 1: {category}
    private Duration someTimeout = Duration.ofHours(2);  // P{XX}
    private int someThreshold = 5;                        // P{XX}
    // ...
}
```

**Rules (from config skill):**
- Never `@Value` for complex config
- All secrets via environment variables: `${ENV_VAR}` — never hardcoded
- Validate cross-parameter constraints in `@PostConstruct`
- Provide sensible defaults for TBD parameters (SPR Tier 2 tunable)

---

## §7 Database Schema (REQUIRED)

Define all tables across Flyway migration files.

### Standard Migration File Order

| File | Purpose |
|------|---------|
| `V001__create_audit_function.sql` | `audit_trigger_fn()` — shared across all services |
| `V002__create_domain_tables.sql` | Service-specific domain tables |
| `V003__create_projection_tables.sql` | Local copies of upstream state (if service consumes upstream events) |
| `V004__create_processed_events.sql` | CEF mandatory idempotency table |
| `V005__create_audit_log.sql` | Application-level audit |
| `V006__create_indexes.sql` | Performance indexes on FKs and query columns |
| `V007__create_scheduled_tasks.sql` | Timer tasks (if service uses scheduling) |

**Rules (from database skill):**
- Every table has `created_at`, `updated_at` with trigger-managed timestamps
- Every domain table with concurrency control has `version` column (`@Version` in JPA)
- JSONB columns use domain POJOs with `@JdbcTypeCode(SqlTypes.JSON)` + `@Column(columnDefinition = "JSONB")` — never `String`
- `outbox_record` table NEVER in migrations — Namastack auto-creates
- `processed_events` PK is `(event_id, partition_key)`

---

## §8 Outbound Event Schemas (REQUIRED)

Define every event the service emits with field-level schema.

### Template

```java
public record {EventName}Event(
    @JsonProperty("event_id") UUID eventId,
    @JsonProperty("event_type") String eventType,
    @JsonProperty("source_service") String sourceService,
    // ... business fields, all @JsonProperty snake_case ...
    @JsonProperty("timestamp") Instant timestamp
) {}
```

**Rules:**
- Every emitted event includes full DomainEvent envelope (CLAUDE.md Rule 4)
- Every `@JsonProperty` value is snake_case (CLAUDE.md Rule 2)
- Partition key follows `"{aggregateType}-{aggregateId}"` convention
- `ALLOC_STOCK_CHANGE` patterns: respect stock authority rules — check which service owns stock truth for each entity

---

## §9 Scheduled Tasks (CONDITIONAL)

Define if the service has time-based or recurring tasks.

### Template

| # | Task Type | Endpoint | Schedule Type | Action |
|---|-----------|----------|---------------|--------|
| 1 | `{TASK_NAME}` | `/internal/task/{name}` | Delay-based | {what happens} |
| 2 | `{BATCH_NAME}` | `/internal/batch/{name}` | Recurring | {what happens} |

**Rules (from aws-scheduling skill):**
- Delay-based: `/internal/task/` — one-time, `ActionAfterCompletion.DELETE`
- Recurring: `/internal/batch/` — periodic, `ActionAfterCompletion.NONE`
- Both return `202 Accepted` immediately
- Bearer token from AWS Parameter Store — never hardcoded
- Idempotency via `processed_events`
- Schedule creation inside `@Transactional` (same transaction as state mutation)
- Call `cancel()` when triggering condition resolves before timer fires

If the service has no scheduled tasks, mark this section as **N/A**.

---

## §10 Failure Modes (REQUIRED)

Map every OS §12 failure mode to handler behavior.

### Template

| FM ID | Description | HTTP | Log Code | Behavior |
|-------|-------------|------|----------|----------|
| FM-XXX-01 | {what fails} | {status} | `LOG_{CODE}` | {what the service does} |

**Rules:**
- Every guard failure returns specific HTTP code + log code (CLAUDE.md Rule 8)
- No generic 500s for handled failure paths
- Degraded mode decisions flagged in audit log
- No permanent state changes during degraded mode

---

## §11 Invariant → Code Mapping (REQUIRED)

Map every OS §8 invariant to its enforcement mechanism.

### Template

| Invariant | Enforcement Mechanism |
|-----------|-----------------------|
| INV-XXX-01 | {how code enforces it — DB constraint, guard function, service logic} |

**Rules:**
- Every invariant from the OS must have a concrete enforcement mechanism
- If an invariant cannot be enforced in code, flag it as a gap

---

## §12 Anomaly Checklist (REQUIRED)

Service-specific anomalies in addition to the standard anomalies from all prerequisite skills.

### Template

| # | Check | OS Reference |
|---|-------|-------------|
| 1 | {what to check} | {which OS section/invariant} |

**Standard anomalies from CLAUDE.md (always included):**
All 20 anomaly checks from CLAUDE.md "Anomaly Checks — Agent Must Flag" section apply to every service. The service-specific checklist adds checks unique to this service's OS.

---

## §13 Read Endpoints (CONDITIONAL)

Define from OS §6B. If the OS does not define §6B, mark as **DEFERRED** with a gap flag.

### Template

```
| # | Endpoint | Description | Auth |
|---|----------|-------------|------|
| 1 | `GET /{api-prefix}/{entity_id}/{view}` | {what it returns} | JWT + entity ownership |
```

**Rules (from CLAUDE.md Read Endpoint Rules):**
- GET only — no state mutation, no event emission, no side effects
- Return all fields service owns — no suppression in service code
- No cross-service DB reads
- Standard `ReadResponse<T>` envelope with `data_freshness`, `last_updated_at`, `service`, `version`
- Entity ownership: CSP reads own csp_id only, customer reads own connection_id only
- `@Transactional(readOnly = true)`

---

## §14 Routing Registry Configuration (REQUIRED)

YAML configuration for producers (outbound events) and subscriptions (inbound events).

### Template

```yaml
registry-service:
  url: ${REGISTRY_SERVICE_URL:http://localhost:8082}
  producers:
    - eventType: {EventTypePascalCase}
      schemaVersion: "1.0"
  subscriptions:
    - eventType: {EventTypePascalCase}
      url: ${SELF_URL}/{api-prefix}/events/{event-kebab-case}
      method: POST
```

**Rules (from routing-registry skill):**
- Producers and subscriptions declared in `application.yml` — zero Java code changes
- `SELF_URL` from environment variable per profile — never hardcoded
- Adding a new subscriber requires only a YAML change, no Java change
- `HttpRoutingPublisher` uses try-all-then-throw — all routes attempted before error
- All 4 headers sent on every outbound dispatch: `X-Correlation-Id`, `X-Causation-Event-Id`, `X-Source-Service`, `X-Schema-Version`

---

## §15 Cross-Service Requirements (CONDITIONAL)

If the service consumes signals from upstream services whose schemas are not yet finalized, document them in a separate `docs/cross-service/{SERVICE}_CrossServiceRequirements.md` file.

### What to Include

For each upstream dependency with TBD schemas:
1. **What signal DAS needs** — field-level schema (PROVISIONAL)
2. **Where it's used** — which handler, pipeline stage, or guard
3. **Delivery mechanism** — event push or API query
4. **Degraded mode** — what happens if signal is unavailable
5. **What signals this service sends back** — if any

Mark all provisional schemas as `PROVISIONAL` so they can be reconciled when upstream OSes publish build specs.

---

## Build Pass Execution Order

The 10-pass structure from `CLAUDE.md` applies to every service:

| Pass | Skills Loaded | Deliverables |
|------|--------------|-------------|
| 1 | architecture, config | pom.xml, Dockerfile (MANDATORY: follow architecture §3 EXACTLY — two-stage, `amazoncorretto:21.0.2-alpine3.19`, Datadog agent, `ENVIRONMENT` arg, shared-libs install — re-read the §3 code block and copy it, substituting only `{service-name}`), application.yml, Properties, Jackson, Clock, logback-spring.xml |
| 2 | database | V001-V00N Flyway migrations, JPA entities |
| 3 | domain, guards, services | State machine, guards, **service interfaces**, service implementations with optimistic locking |
| 4 | events, event-publisher, routing-registry | EventSender, inbound handlers, outbound DTOs, YAML registration |
| 5 | auth, headers, health-check, api-docs | **Controllers (must read service interfaces first)**, @CheckPermission, public-endpoints.yml, health check, OpenAPI |
| 6 | aws-scheduling | EventBridge tasks, /internal/ endpoints (if applicable) |
| 7 | logging | logback-spring.xml, @Slf4j, MDC |
| 8 | testing | Unit, repository, integration, contract tests |
| 9 | deployment | Kubernetes manifests, docker-compose |
| 9½ | — | **Mandatory `mvn compile` verification** |
| 10 | code-review, coding-standards | Full anomaly + compliance review |

**Do not advance to the next pass until all verification items for the current pass are green.**

### Pass Context Discipline (MANDATORY)

This template enforces a dual-source workflow:

- **Business correctness from LOCKED OS**: implement formulas, invariants, precedence, and edge-case behavior from OS sections.
- **Scaffolding speed from PRD YAML**: generate boilerplate structure (entities, handlers, DTOs, config, wiring) from structured YAML.
- **Pass-by-pass only**: complete one pass fully before moving to the next pass.
- **Targeted re-reads each pass**: re-open only the OS/PRD sections relevant to the current pass; do not rely on memory from earlier passes.

If OS and PRD conflict, **OS wins**. Correct the PRD (or record a conformance gap) before continuing.

| Pass | Re-open LOCKED OS sections | Re-open PRD YAML sections |
|------|----------------------------|---------------------------|
| 1 | Objective, boundaries, interface intent | `service_identity`, `interfaces`, `dependencies`, `operational_config` |
| 2 | States, parameters, invariants that affect persistence | `data_model`, `concurrency` |
| 3 | State definitions, transition rules, computation logic, invariants | `state_machines`, `guard_specifications`, relevant `flows` |
| 4 | Event universe, cross-OS interfaces, invariant constraints | `events`, `idempotency`, `flows`, `registry_event_mapping` |
| 5 | API/interface rules, communication constraints | `endpoint_permissions`, `security`, `interfaces` (+ read generated `*Service.java` interfaces first) |
| 6 | Timer/cadence clauses and async behavior from OS | timer-related `flows`, `security`, `operational_config` |
| 7 | Observability/logging expectations (if present) | `observability`, relevant `security`/header-related config |
| 8 | Invariants and failure behavior to test | `testing`, `failure_modes`, invariant-linked sections |
| 9 | Capacity, operational constraints, DR expectations | `capacity`, `disaster_recovery` |
| 9.5 | (no new OS read required) | compile all generated modules; fix all errors |
| 10 | Re-open full OS critical sections and anomaly checks | cross-check full PRD for final consistency |

### Interface-First Generation Order (MANDATORY)

The #1 cause of post-generation compilation failures is **interface mismatch between controllers and service layers**. This happens when controllers and services are generated independently from the PRD/OS, each making its own assumptions about method signatures.

**The fix is a strict generation order:**

```
Pass 3 generates:  Service interface files (the CONTRACT)
                        ↓
Pass 5 reads:      The actual service interface files from disk
                        ↓
Pass 5 generates:  Controllers that call ONLY methods found on the interface
```

**Pass 3 output is the source of truth.** When generating controllers in Pass 5, the agent MUST:

1. **Read each service interface file** (`*Service.java`) from the `application/` package before generating any controller that depends on it.
2. **Extract the exact method signatures** — method name, parameter types, return type.
3. **Generate controller methods that call only those exact signatures.** If a needed method doesn't exist on the interface, add it to the interface and its `*Impl` first — never generate a controller call to a method that doesn't exist yet.
4. **Never invent service methods in the controller.** If the controller needs `walletService.getBalance(walletId)` but the interface only has `walletService.getWalletSummary(walletId)`, use what exists or update the interface first.

**Why this works:** The Java compiler will catch any mismatch between a controller and a service interface. By making the interface the single source of truth and reading it before generating the controller, the mismatch is structurally impossible.

**Anti-pattern (causes mismatch):**
```
Pass 3: generates WalletService.getWalletSummary(UUID cspId)
Pass 5: generates controller calling walletService.getWalletSummary()  ← WRONG (zero-arg)
```

**Correct pattern (interface-first):**
```
Pass 3: generates WalletService.getWalletSummary(UUID walletId)
Pass 5: reads WalletService.java → sees getWalletSummary(UUID walletId)
Pass 5: generates controller calling walletService.getWalletSummary(walletId) ← matches
```

---

## Post-Generation Compilation Verification (MANDATORY)

After **all passes are complete** (or after each pass if incremental), the agent **must** run a compilation check. This is not optional — it catches two failure classes that no individual pass can detect:

### Failure Class 1: Dangling References (Missing Classes)

A file generated in one pass references a class that was never created in any pass. Example: `BatchController` imports `BatchTaskService` but `BatchTaskService.java` was never generated.

### Failure Class 2: Wrong Import Paths (Hallucinated Packages)

A file uses an import that looks plausible but does not match the actual package of the referenced class. Example: `import com.wiom.auth.CheckPermission` instead of `import com.wiom.infra.security.CheckPermission`.

### Failure Class 3: Interface Mismatch Between Layers

A controller calls a service method with a signature that doesn't exist on the service interface. This happens when the controller is generated assuming JWT-derived identity (no explicit `cspId` param) but the service interface was generated with explicit `cspId` params, or vice versa. Example: controller calls `walletService.getWalletSummary()` but the interface only has `getWalletSummary(UUID cspId)`.

**Prevention:** After generating each layer (Pass 3 services, Pass 5 controllers), verify every method call in the controller matches an existing method signature on the service interface — same name, same parameter types, same return type.

### Failure Class 4: Wrong Library API Signatures

Codegen calls a library method with incorrect arguments (e.g. Namastack `outbox.schedule(eventType, partitionKey, event)` instead of the correct `outbox.schedule(event, partitionKey)`). This happens when the skill documents the correct signature but codegen invents a plausible alternative.

**Prevention:** For library calls (`outbox.schedule`, `RestClient` builders, AWS SDK calls), **always copy the exact call pattern from the skill code example** — never rearrange or add arguments.

### Known Library Method Signatures (Canonical)

| Library | Method | Correct Signature | Skill Reference |
|---------|--------|-------------------|-----------------|
| Namastack Outbox | `outbox.schedule` | `outbox.schedule(event, partitionKey)` — 2 args: event object first, partition key string second | `event-publisher` skill |

### Verification Steps

After the final code generation pass (before Pass 10 code review):

1. **Compile check** — Run `mvn compile -f {service}/pom.xml -q` (or equivalent). If it fails:
   - Read the error output
   - Fix every `cannot find symbol`, `package does not exist`, and `incompatible types` error
   - Re-run until compilation succeeds

2. **Cross-reference audit** — For every class that is `new`-ed, `@Autowired`, or imported in the generated code:
   - Confirm the `.java` file exists at the expected path
   - Confirm the `package` declaration in that file matches the import statement

3. **Shared-lib import verification** — For classes imported from shared libraries (`csp-auth-service`, `namastack-outbox-starter-jdbc`, etc.):
   - Look up the actual package in the shared lib source under `services/shared-libs/`
   - Confirm the import matches exactly — never guess package names for shared libs

### Known Shared Library Imports (Canonical)

These are the correct imports for commonly used shared-lib classes. **Always** use these exact paths — do not derive or guess:

| Class | Correct Import | Used In |
|-------|---------------|---------|
| `CheckPermission` | `com.wiom.infra.security.CheckPermission` | Every `@RestController` method (except public) |
| `PermitAccessDeniedException` | `com.wiom.infra.security.PermitAccessDeniedException` | `@ControllerAdvice` `@ExceptionHandler` for 403 |
| `RestTestClient` | `org.springframework.test.web.servlet.client.RestTestClient` | Integration tests (replaces removed `TestRestTemplate`) |

**Never use `com.wiom.auth.*`** — this package does not exist. The auth SDK classes are under `com.wiom.infra.security`.

When a new shared-lib class is encountered during codegen, **read the actual source file** to discover its package — never infer from the artifact name or groupId.

### Anomaly Conditions

- [BLOCKER] Generated code does not compile — fix before proceeding to Pass 10.
- [BLOCKER] A class is imported but the `.java` file does not exist in the generated code or any declared dependency.
- [BLOCKER] A shared-lib import does not match the actual package in `services/shared-libs/` — verify by reading the source file, never by guessing.

---

## Creating a New Service-Specific Build Skill

To build a new service (e.g., `exit-build`, `compensation-build`):

1. Create `docs/codegen-rules/skills/{service}-build/SKILL.md`
2. Set the metadata:
   ```yaml
   ---
   name: {service}-build
   description: Build the {Service Name} from OS v{X.Y}. Maps states, transitions, invariants, guards, events to Spring Boot code.
   ---
   ```
3. Fill in §0-§14 from the service's LOCKED OS document
4. Mark any section as **N/A** or **DEFERRED** if not applicable or if the OS doesn't define it
5. Create `docs/cross-service/{SERVICE}_CrossServiceRequirements.md` if upstream schemas are TBD
6. Reference this template: _"Follows service-build-template skill structure."_

---

*Service Build Template v1.0 | April 1, 2026 | Wiom Internal*
