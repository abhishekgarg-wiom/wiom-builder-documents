---
name: coding-standards
description: Use this skill when generating or reviewing any Java class in a WIOM microservice — covers naming conventions, Lombok usage, logging, input validation, and secrets management.
version: 1.0.0
---

## CRITICAL RULES — Read Before Generating

1. **`domain/` must have ZERO Spring/JPA imports** — any `@Component`, `@Service`, `@Entity`, `@Repository`, `@Autowired`, or `@Transactional` inside `domain/` is a blocker. Pure Java only.
2. **Never use `@Autowired` on fields** — always use `@RequiredArgsConstructor` with `private final` fields for constructor injection. Field injection breaks testability.
3. **Controllers must inject service interfaces, never `*ServiceImpl`** — injecting a concrete impl instead of the interface breaks the layered architecture and makes the controller untestable in isolation.
4. **`@Valid` is required on every `@RequestBody` parameter** — missing `@Valid` means Bean Validation annotations on the DTO are never executed.
5. **No string literals matching domain enum constant values** — always reference the enum constant (`WalletEntryType.DEBIT`), never the string `"DEBIT"`. String-typed enum fields on JPA entities (`private String status`) are always a blocker.

# Skill: Coding Standards

## Standard
Google Java Style Guide — https://google.github.io/styleguide/javaguide.html

---

## Package Structure

Every WIOM microservice must follow this exact package layout under `src/main/java/<java-root-package>/`:

```
<service-name>/
├── api/                   → controllers + REST-facing DTOs only (ingress); see **Slim `api/`** below
├── application/           → use-cases / application services (orchestrate domain, no business logic)
├── domain/                → core business logic — pure Java, no Spring/JPA dependencies
│   ├── model/             → aggregate entities, value objects, enums
│   ├── service/           → domain services (state machine, guards)
│   ├── event/             → domain event POJOs (inbound + outbound contracts)
│   └── exception/         → domain-specific exceptions and error codes
├── infrastructure/        → all external integrations
│   ├── persistence/       → JPA entities, repositories, Flyway migration support classes
│   ├── messaging/         → Namastack outbox, EventSender, event handlers, routing registry
│   ├── config/            → Spring @Configuration classes (beans, Jackson, RestClient, etc.)
│   └── clients/           → REST clients to external services
└── <ServiceName>Application.java   → Spring Boot entry point at the package root
```

### Greenfield (canonical) vs legacy layout

- **Greenfield services** must use the tree above under a root package defined in the service-specific build skill §0 (often `io.wiom.csp.<servicename>` or `io.wiom.<boundedcontext>` with the same four layers).
- **Legacy / transitional services** may predate this tree (different roots, flatter packages). They are **not** retroactively “wrong” if the repo documents the deviation (ADR, README, or **ArchUnit** tests that encode the allowed layout). **New** code in those repos should still move toward the canonical layers when touching an area — do not add new cross-layer violations.

**Slim `api/` (inbound CEF events):**
- **Do not** generate parallel `api/*Request` DTOs for routed `/events/**` payloads. Define each inbound payload **once** as a Java `record` under `domain/event/inbound/` (with Jakarta Bean Validation on components where the OS requires it) and use `@Valid @RequestBody` with that record on `EventController`. Global `spring.jackson.property-naming-strategy: SNAKE_CASE` maps JSON fields; add `@JsonProperty` only when a field name cannot follow the naming strategy.
- Domain exceptions (`GuardFailureException`, typed `PaymentDomainException` subclasses) belong under `domain/exception/`, not `api/`. `api/` may hold `ErrorResponse` and `@ControllerAdvice` only.

**Rules:**
- `domain/` must have **zero** Spring or JPA imports — it is pure Java. Any `@Component`, `@Service`, `@Repository`, `@Entity` inside `domain/` is a blocker. **Exception:** Jakarta Bean Validation annotations on `domain/event/inbound/*` records used as HTTP bodies are allowed (no Spring/JPA).
- `api/` holds `@RestController` classes, REST ingress/egress DTOs (`*Request`/`*Response` for non-event APIs), and global HTTP error types. Controllers call only `application/` services — no direct repository/client access.
- **Facade exception (read-only, app-surface only):** classes named `*FacadeService` inside `api/` may read from repositories/clients when assembling response views, but only with read-only execution (`@Transactional(readOnly = true)` for read methods) and no write side effects (`save`, `delete`, outbox publish, or mutating downstream calls). Controllers still must not call repositories/clients directly.
- `application/` orchestrates domain services and infrastructure — it may import from `domain/` and `infrastructure/` but must contain no direct JPA or HTTP client code.
- `infrastructure/persistence/` is the only place JPA entities (`@Entity`) and repositories (`@Repository`) may live.
- `infrastructure/messaging/` is the only place `EventSender`, `io.namastack.outbox.Outbox`, **optional thin wrapper beans that delegate to `Outbox`** (replay/logging only), and event handler classes may live. Only **`EventSender`** (and that optional wrapper used solely from `EventSender`) may call `outbox.schedule(...)` — see **`event-publisher`** skill.
- `infrastructure/config/` is the only place `@Configuration` beans may live (except the main application class).
- `infrastructure/clients/` is the only place `RestClient` / `WebClient` wrappers for external services may live.
- The main application class (`<ServiceName>Application.java`) lives directly in the root package — not in a sub-package.

**Package root pattern:**

```
io.wiom[.csp].<service-name-in-camelCase>
```

- **`io.wiom`** is the Java base for current services (not `com.wiom`).
- The **`.csp`** segment is **optional** — use it when the service-specific build skill §0 says so (e.g. `io.wiom.csp.capabilityintervention`). Many services use a short root without `.csp` (e.g. `io.wiom.das`, `io.wiom.payment`, `io.wiom.connectionlifecycle`).
- **`spring.application.name`** and Maven **`artifactId`** still follow **`csp-<name_from_os>-service`** (kebab-case) per platform rules — that is the **service name**, not necessarily identical to the Java package suffix.

Example for `csp-order-management-service`: `io.wiom.csp.ordermanagementservice` **or** `io.wiom.ordermanagementservice` if §0 defines that root.

---

## Naming Conventions

### Packages
- All lowercase, no underscores.
- Root pattern: `io.wiom.csp.<servicename>.<layer>` where `<layer>` is one of: `api`, `application`, `domain`, `infrastructure`
- Example: `io.wiom.csp.ordermanagementservice.api`

### Spring Boot Application / Service Name

The Spring Boot application name (`spring.application.name`) and the Maven `artifactId` must follow this pattern:

```
csp-<name_from_os>-service
```

- Derived directly from the **OS (Operational Specification) service name** — do not abbreviate or shorten.
- Use kebab-case (`-` separated), all lowercase.
- The suffix must be `-service` — never `-svc`, `-srv`, `-app`, or any other variant.

| OS name | Correct | Wrong |
|---|---|---|
| Demand & Allocation | `csp-demand-allocation-service` | `csp-das-svc`, `csp-demand-svc` |
| Asset Custody | `csp-asset-custody-service` | `csp-acs-svc`, `csp-asset-svc` |
| Order Management | `csp-order-management-service` | `csp-order-svc`, `csp-orders-service` |

### Classes
- UpperCamelCase (PascalCase).
- Suffix by layer role:
  - Controller: `OrderController`
  - Service interface: `OrderService`
  - Service impl: `OrderServiceImpl`
  - Repository: `OrderRepository`
  - Entity: `Order`
  - DTO (request): `CreateOrderRequest`
  - DTO (response): `OrderResponse`
  - Exception: `OrderNotFoundException`
  - Event: `OrderCreatedEvent`
  - Outbox: `OrderOutboxEvent`

### Methods
- lowerCamelCase, verb-first.
- Examples: `createOrder()`, `findOrderById()`, `processPayment()`

### Variables
- lowerCamelCase, descriptive, no abbreviations.
- Bad: `ord`, `tmp`, `x`, `mgr`
- Good: `order`, `orderResponse`, `processedEvent`

### Constants
- UPPER_SNAKE_CASE.
- Example: `MAX_RETRY_COUNT`, `DEFAULT_PAGE_SIZE`
- **No hardcoded constants in a global/shared constants file.** Define each constant in the class that owns or uses it.
- Place the constant as close to its usage context as possible:
  - If only one class uses it → `private static final` on that class.
  - If multiple classes in the same domain use it → `package-private static final` on the primary domain class.
  - If used across multiple services → externalize to config (`@Value` / `application.yml`), not a shared constants class.
- Bad: `public class AppConstants { public static final int MAX_RETRY = 3; }` used everywhere.
- Good: `private static final int MAX_INSTALL_RETRY_COUNT = 3;` on the class that enforces retry logic.

### Enum Usage — No Hardcoded Enum Strings
- **Never pass a domain enum value as a String literal.** If a Java enum exists in `domain/model/` (e.g., `WalletEntryType`, `CashStatus`), always reference the enum constant (`WalletEntryType.DEBIT`) — never the string `"DEBIT"`.
- **Entity fields that store enum values must use `@Enumerated(EnumType.STRING)`.** Do not declare them as `private String`.
- **Service interface parameters that represent enum values must use the enum type**, not `String`. This makes the compiler enforce valid values.
- **When an inbound event provides a String** that maps to a known enum, parse it at the boundary (`EnumType.valueOf(str)`) and pass the typed enum inward. Never let raw strings propagate through service and persistence layers.
- **Every persisted enum must have a `ref_*` lookup table** in the database (see `database` skill § Enum Reference Tables).
- Bad: `walletService.debitWallet(id, amount, "DEBIT", eid, "WITHDRAWAL_INITIATED", cid, null);`
- Good: `walletService.debitWallet(id, amount, WalletEntryType.DEBIT, eid, LedgerSourceType.WITHDRAWAL_INITIATED, cid, null);`

### Timestamp Fields on JPA Entities — DB-Managed Audit Columns

Audit timestamps mapped from `created_at` / `updated_at` are **owned by the database** (defaults + triggers per **`database`** skill — Audit Timestamp Ownership). Hibernate must not overwrite them on INSERT/UPDATE.

- **`createdAt`** — annotate `@Column(name = "created_at", updatable = false, insertable = false)` so Hibernate omits the column from INSERT and UPDATE; the DB `DEFAULT now()` supplies the value on INSERT.
- **`updatedAt`** — annotate `@Column(name = "updated_at", updatable = false, insertable = false)` so Hibernate omits the column; the DB `BEFORE UPDATE` trigger supplies the value.
- **`@PrePersist` and `@PreUpdate`** — **must not** assign `createdAt` or `updatedAt`. These are DB-managed audit fields, not application clock fields.
- **Java type** — audit timestamp fields **must** use `java.time.Instant` — never `LocalDateTime`, `java.util.Date`, or `java.sql.Timestamp` for persisted audit columns.
- **Business / domain time** — when application logic needs “now” (expiry, scheduling, timeouts), use **`ClockService`** backed by `Clock.systemUTC()` (see **`config`** skill), not `Instant.now()` scattered in domain code and **not** the entity audit fields.

### Booleans
- Prefix with `is`, `has`, `can`, `should`.
- Example: `isProcessed`, `hasAuditLog`, `canRetry`

---

## Code Structure Rules

- One public class per file.
- Class member order:
  1. Static constants
  2. Instance fields
  3. Constructors
  4. Public methods
  5. Private/protected helper methods
- Max method length: 30 lines. Extract if longer.
- Max class length: 300 lines. Split by responsibility if longer.
- No magic numbers — all literals must be named constants.
- No commented-out code in committed files.
- All fields must be `private`. Expose via getters/setters or Lombok.

---

## Annotations & Lombok

- Use `@Slf4j` (Lombok) for logging — never `System.out.println`.
- Use `@RequiredArgsConstructor` for constructor injection — never `@Autowired` on fields.
- Use `@Builder` for DTOs and Events.
- Use `@Data` only on DTOs, never on JPA Entities (causes Hibernate issues).
- On entities use `@Getter`, `@Setter`, `@NoArgsConstructor`, `@AllArgsConstructor` explicitly.

---

## Logging

- Log at entry of every public service method at `DEBUG` level.
- Log business events (created, updated, failed) at `INFO` level.
- Log exceptions at `ERROR` level with full stack trace.
- Never log passwords, tokens, or PII.
- Log format must include correlation/trace ID where available.

---

## Controller Input Validation

- Every controller method accepting a `@RequestBody` must annotate the parameter with `@Valid`.
- Use `@Validated` at the class level on controllers when method-level constraint validation (e.g., `@NotNull` on path variables) is needed.
- Request DTOs must carry Bean Validation annotations (`@NotNull`, `@NotBlank`, `@Size`, `@Pattern`, etc.) on all fields that have constraints.
- Never perform manual null checks in controllers for fields already covered by Bean Validation.
- Business rule validation (state transitions, invariant checks) must be in `domain/` — not in controllers or application services.

---

## Secrets & Configuration

- No secrets, credentials, API keys, passwords, or tokens may appear as string literals in any Java class.
- No secrets may appear in `application.yml` or `application.properties` committed to source control — use environment variable references: `${ENV_VAR_NAME}`.
- All external service URLs, credentials, and feature flags must be injected via `@Value` or bound via `@ConfigurationProperties`.
- `@Value` default fallbacks must never contain an actual secret (e.g., `@Value("${key:real-password}")` is prohibited).

---

## Verification Checklist

> For every item: open the exact file/class named and confirm by reading — do not assume from class names or directory listing alone.

**Package Structure**
- [ ] **Greenfield:** confirm directories `api/`, `application/`, `domain/`, `infrastructure/persistence/`, `infrastructure/messaging/`, `infrastructure/config/`, `infrastructure/clients/` all exist under the service root package. **Legacy:** if the tree differs, confirm documented exception (ADR / ArchUnit) exists and no **new** violations of intended boundaries.
- [ ] Grep all files under `domain/` for `import org.springframework.` and `import jakarta.persistence.` — any match is a blocker.
- [ ] Grep all `@RestController` classes and confirm every one is inside the `api/` package (legacy: mapped to repo’s allowed controller package if documented).
- [ ] Grep for `@Entity` and `@Repository` — confirm every match is inside `infrastructure/persistence/` (legacy: per ArchUnit / documented persistence root).
- [ ] Grep for `EventSender`, Namastack `Outbox`, and any `*Outbox` wrapper that calls `outbox.schedule` — confirm usage stays in the module’s documented messaging/outbox layer (canonical: `infrastructure/messaging/`) and `schedule` is not called from `api/`, `application/`, or `domain/` (legacy package roots per ArchUnit / §0).
- [ ] Grep for `@Configuration` — confirm every match (except the main `Application.java`) is inside `infrastructure/config/`.
- [ ] Grep for `RestClient` and `WebClient` field/bean declarations — confirm every match is inside `infrastructure/clients/` or `infrastructure/config/`.
- [ ] Confirm the `@SpringBootApplication` class is at the root package, not inside any sub-package.
- [ ] Controllers in `api/` must not import `infrastructure.persistence` or `infrastructure.clients` directly. `*FacadeService` classes are the only allowed exception, and only for read-only response composition with no write side effects.

**Naming Conventions**
- [ ] `spring.application.name` in `application.yml` matches `csp-<name_from_os>-service` exactly — no `-svc`, `-srv`, `-app`, no abbreviation — **unless** the repo is a documented **grandfathered** service (see **`architecture`** skill); then flag as tech-debt, not an codegen anomaly.
- [ ] Maven `<artifactId>` in `pom.xml`: same rule as `spring.application.name`.
- [ ] Root Java package: **greenfield** — matches build skill §0 (often `io.wiom.csp.<servicename>`). **Legacy** — `io.wiom.<boundedcontext>` or other documented root is acceptable if §0 / ArchUnit allows it.
- [ ] All controller classes end in `Controller`, service interfaces end in `Service`, service implementations end in `ServiceImpl`, repositories end in `Repository`.
- [ ] All boolean fields/methods start with `is`, `has`, `can`, or `should`.
- [ ] No single-letter variable names (except loop indices `i`, `j`).

**Class & Method Structure**
- [ ] Grep for methods exceeding 30 lines — flag each one for extraction.
- [ ] Grep for classes exceeding 300 lines — flag each one for splitting by responsibility.
- [ ] Confirm all fields are `private` — no package-private or public fields on any non-record class.
- [ ] Grep for `System.out.println` — any match is a blocker.
- [ ] Grep for commented-out code blocks (`//.*[a-zA-Z]{5,}`) — any committed commented-out logic is a blocker.
- [ ] Grep for inline numeric literals in business logic (magic numbers) — all must be named `private static final` constants.

**Annotations & Lombok**
- [ ] Grep all Java files for `@Autowired` on a field — any match is a blocker; use `@RequiredArgsConstructor`.
- [ ] Grep all `@Entity` classes for `@Data` — any match is a blocker; use `@Getter`, `@Setter`, `@NoArgsConstructor`, `@AllArgsConstructor` explicitly.
- [ ] Grep for `@SneakyThrows` — any match is a blocker.
- [ ] Grep all DTO/request/response classes for `@Builder` — confirm it is present where object construction with many fields is needed.
- [ ] Confirm all classes that log use `@Slf4j` — no manual `LoggerFactory.getLogger(...)` calls.

**Controller Input Validation**
- [ ] Grep all `@RestController` methods for `@RequestBody` — confirm every one also has `@Valid` on the parameter.
- [ ] Open each request DTO. For every field that has a documented constraint, confirm a Bean Validation annotation (`@NotNull`, `@NotBlank`, `@Size`, `@Pattern`, etc.) is present.
- [ ] Grep controllers for manual null checks on `@RequestBody` fields — any manual null check on a field already covered by `@Valid` is a blocker.

**Controller-to-Service Interface Contract**
- [ ] For every service field injected into a controller, confirm the field type is a **service interface** (e.g. `WalletService`), never a concrete impl (`WalletServiceImpl`).
- [ ] For every method call on a service field in a controller, open the service interface and confirm a method with that exact name and parameter types exists. A controller calling a method that doesn't exist on the interface is a blocker.
- [ ] For every service interface method, confirm the corresponding `*Impl` class implements it. An interface method with no implementation is a blocker.
- [ ] Controller methods must pass **explicit IDs** (`@PathVariable`, `@RequestParam`) to service methods — never zero-arg convenience methods that assume identity from security context. Service interfaces always take explicit entity IDs as parameters.

**Enum Usage**
- [ ] Grep all `.java` files for String literals matching domain enum constant names (e.g., `"DEBIT"`, `"ACTIVE"`, `"PENDING"`, `"INITIATED"`, `"COMPLETED"`, `"FAILED"`) — any match used in place of an enum reference is a blocker.
- [ ] Grep all JPA entity classes for `private String` fields that store enum values — confirm each uses `@Enumerated(EnumType.STRING)` with the domain enum type. A String-typed field storing enum values is a blocker.
- [ ] Grep all service interface methods for `String` parameters that always receive enum values — confirm the parameter type is the enum, not String.

**Timestamp Fields on JPA Entities (DB-Managed Audit)**
- [ ] Grep all JPA entity files for `@PrePersist` and `@PreUpdate` — confirm no callback assigns `createdAt` or `updatedAt` (or `created_at` / `updated_at` property names).
- [ ] Grep entity files for `createdAt` (or `created_at` field mappings) — confirm `@Column` includes `insertable = false` and `updatable = false` for DB-managed audit columns.
- [ ] Grep entity files for `updatedAt` — confirm `@Column` includes `insertable = false` and `updatable = false`.
- [ ] Grep all files under `infrastructure/persistence/` (entity package) for `LocalDateTime`, `java.util.Date`, or `java.sql.Timestamp` on audit timestamp fields — any match used for `created_at`/`updated_at` mapping is a blocker (`Instant` only).

**Constants**
- [ ] Grep for any class named `AppConstants`, `Constants`, `CommonConstants`, or similar — any global constants class is a blocker.
- [ ] For each `public static final` constant, confirm it is defined in the class that uses it, not in a shared file.

**Secrets & Configuration**
- [ ] Grep all `.java` files for string literals matching password/token/key patterns — any match is a blocker.
- [ ] Grep all YAML files for values that are not `${...}` references under keys containing `password`, `token`, `key`, `secret` — any literal value is a blocker.
- [ ] Grep for `@Value` annotations with a default value — confirm no default contains an actual secret string.

---

## ANOMALY: Agent must raise error if

- Any variable is a single letter (except loop index `i`, `j`).
- Any method exceeds 30 lines without justification.
- `System.out.println` is used anywhere.
- `@Autowired` is used on a field.
- A magic number literal appears inline in business logic.
- A global/shared constants class (e.g., `AppConstants`, `Constants`, `CommonConstants`) exists — split constants to their owning classes.
- A constant is defined in class A but its only usage is in class B — move it to class B.
- Commented-out code blocks are present.
- A controller method accepting a request body does not annotate it with `@Valid`.
- A request DTO has no Bean Validation annotations on fields that have documented constraints.
- A string literal matching a credential, token, API key, or password pattern appears in any Java class.
- `application.yml` or `application.properties` contains a literal secret value (not an `${ENV_VAR}` reference).
- An `@Value` default fallback contains an actual secret as the fallback value.
- `spring.application.name` or the Maven `artifactId` does not match the pattern `csp-<name_from_os>-service` **on a new greenfield service** — suffixes like `-svc`, `-srv`, or `-app` are not permitted for new work. **Grandfathered** repos (documented list or ADR) may retain legacy names until renamed; still record as debt in review.
- Any Spring or JPA annotation (`@Component`, `@Service`, `@Repository`, `@Entity`, `@Autowired`, `@Transactional`, etc.) appears in any class inside the `domain/` package — `domain/` must be pure Java with zero framework dependencies.
- A `@RestController` class exists outside the `api/` package.
- A `@Repository` or `@Entity` class exists outside `infrastructure/persistence/`.
- An `EventSender`, Namastack `Outbox`, or outbox `schedule` call path exists outside `infrastructure/messaging/` (except tests).
- A `@Configuration` class (other than the main application class) exists outside `infrastructure/config/`.
- A `RestClient` or `WebClient` wrapper/bean exists outside `infrastructure/clients/`.
- The main `Application.java` class is not at the root package — it must not be inside any sub-package.
- A `@RestController` in `api/` directly imports or calls a JPA repository or an infrastructure client — all controller calls must go through `application/` layer.
- A `*FacadeService` in `api/` performs write-side operations (`save`, `delete`, outbox publish, mutating downstream client call) while using direct repository/client access.
- A `*FacadeService` in `api/` uses direct repository/client access for time-dependent read logic but does not use read-only transaction boundaries and explicit clock abstraction where "current time" affects output.
- A controller calls a method on a service interface that does not exist on the interface — interface mismatch is a blocker.
- A service interface declares a method but the corresponding `*Impl` class does not implement it.
- A controller injects a concrete `*ServiceImpl` instead of the `*Service` interface.
- A controller method uses a zero-arg service call to implicitly resolve identity — all entity IDs must be explicit `@PathVariable` or `@RequestParam`.
- A String literal matching a domain enum constant value (e.g., `"DEBIT"`, `"ACTIVE"`, `"PENDING_SETTLEMENT"`) is used anywhere instead of the corresponding enum reference (`WalletEntryType.DEBIT`, `WalletState.ACTIVE`, `CashStatus.PENDING_SETTLEMENT`).
- A JPA entity field that stores an enum value is declared as `String` instead of using `@Enumerated(EnumType.STRING)` with the domain enum type.
- A service interface method accepts `String` for a parameter that always holds enum values — it must accept the enum type directly.
- A `@PrePersist` or `@PreUpdate` method assigns `createdAt` or `updatedAt` (or equivalent mapped audit timestamp fields) — DB owns these; use `insertable = false`, `updatable = false` and no lifecycle callbacks for them.
- An audit timestamp field on a JPA entity is declared as `LocalDateTime`, `java.util.Date`, or `java.sql.Timestamp` — must be `Instant`.
- A DB-managed audit timestamp field (`created_at` / `updated_at`) is missing `insertable = false` or `updatable = false` on `@Column` — blocker.
