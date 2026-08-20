---
name: authorization
description: This skill should be used when the user asks to integrate "csp-auth-service", "CheckPermission", "Permit.io", "auth SDK", "authorization", "service boundary enforcement", or "who can call what" into a Spring Boot service in the WIOM platform.
version: 2.0.0
---

## CRITICAL RULES — Read Before Generating

**IMPORT PATH: `com.wiom.infra.security.CheckPermission` — the package `com.wiom.auth` does not exist and will cause a compile failure.**

1. **`@CheckPermission` import**: always `import com.wiom.infra.security.CheckPermission`. The package `com.wiom.auth` does not exist — any import from that path fails at compile time.
2. **`PermitAccessDeniedException` import**: always `import com.wiom.infra.security.PermitAccessDeniedException`. Never guess a different package.
3. **Every non-public endpoint needs `@CheckPermission`** — including `EventController` POST endpoints. Do not list event endpoints in `public-endpoints.yml`.
4. **`csp-auth-service` must be declared as both a `<dependency>` and an `<annotationProcessorPath>`** — missing the annotation processor means `@CheckPermission` is never processed and no compile error is raised, but authorization is silently skipped.
5. **Never import `io.permit.*` directly** — all authorization flows through `@CheckPermission` only; direct Permit.io SDK usage is forbidden.

# WIOM csp-auth-service SDK Integration

Use this skill whenever integrating the `csp-auth-service` authorization SDK into a Spring Boot service.
Do NOT modify any existing business logic. Only make the changes described below.

---

## 1. Add the SDK dependency to pom.xml

In the `<dependencies>` section, add:

```xml
<dependency>
    <groupId>com.wiom</groupId>
    <artifactId>csp-auth-service</artifactId>
    <version>1.0.0</version>
</dependency>
```

### No need to add Spring Security yourself

`spring-boot-starter-security` is already declared inside the SDK and pulled in **transitively** — do not add it again in your service's `pom.xml`.

### No authentication enforced by default

By default, the SDK permits all requests — no authentication is enforced at the HTTP layer.
To enforce authentication, define your own `SecurityFilterChain` bean in your service:

```java
@Configuration
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/public/**").permitAll()
                .anyRequest().authenticated()
            )
            .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()));
        return http.build();
    }
}
```

The presence of your `SecurityFilterChain` bean automatically suppresses the SDK default — no extra configuration needed.

---

## 2. Register the annotation processor in pom.xml

Find the `maven-compiler-plugin` in `<build><plugins>`. If it does not exist, create it.
Add `csp-auth-service` as an `annotationProcessorPath` alongside any existing processors (e.g. Lombok):

```xml
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-compiler-plugin</artifactId>
    <configuration>
        <annotationProcessorPaths>
            <!-- keep any existing paths such as Lombok here -->
            <path>
                <groupId>com.wiom</groupId>
                <artifactId>csp-auth-service</artifactId>
                <version>1.0.0</version>
            </path>
        </annotationProcessorPaths>
    </configuration>
</plugin>
```

---

## 3. Add Permit.io config to application.yml

In `src/main/resources/application.yml`, append or merge — do NOT overwrite existing content:

```yaml
auth:
  permit:
    url: ${PERMIT_PDP_URL:http://localhost:7766}
    api-key: ${PERMIT_API_KEY:}
```

---

## 4. Create src/main/resources/public-endpoints.yml

Scan all `@RestController` and `@Controller` classes in the project.
For every endpoint that does NOT need user-level authorization (health checks, internal service-to-service events already protected by `ServiceAuthorizationFilter`, public reads), list them here.
Every other endpoint will be enforced at compile time.

Format:

```yaml
public-endpoints:
  - method: POST
    path: /api/auth/login

  - method: GET
    path: /actuator/health/**

  - method: "*"
    path: /error
```

Rules:
- `method` values: `GET`, `POST`, `PUT`, `DELETE`, `PATCH`, or `*` (any method)
- `path` supports exact paths, path variables (`/api/foo/{id}`), and wildcards (`/api/foo/**`)
- **When in doubt, do NOT mark as public** — add `@CheckPermission` instead
- EventController POST endpoints must NOT be listed here — they require `@CheckPermission` on each method, following the same naming convention as all other endpoints (§5)

---

## 5. Annotate secured endpoints with @CheckPermission

Import: `com.wiom.infra.security.CheckPermission`

For every endpoint NOT listed in `public-endpoints.yml`, add `@CheckPermission`.
Place it on the method (or on the class to cover all methods).

```java
@CheckPermission(action = "<ACTION>", resource = "<RESOURCE>")
```

### Naming Convention

**`action`** — derived from the **Java method name**: strip the leading verb (`get`, `create`, `update`, `delete`, `post`, `patch`, `find`, `fetch`, `handle`, etc.) and convert the remainder to `UPPER_SNAKE_CASE`.

Example: `getEntitlement` → `action = "ENTITLEMENT"`
Example: `createProducer` → `action = "PRODUCER"`

**Conflict resolution:** After deriving all actions for a controller, check for duplicates within the same `resource`. If two or more methods produce the same action string, **retain the verb** for **all** conflicting methods. Non-conflicting methods still strip the verb normally.

**Standard verb prefixes for common patterns:**

| Pattern | Verb prefix | Example method | Action |
|---------|-------------|----------------|--------|
| Single-entity read | `GET_` | `getOrder` | `GET_ORDER` |
| Paginated / list read | `LIST_` | `listOrders` | `LIST_ORDERS` |
| Create / write | `CREATE_` | `createOrder` | `CREATE_ORDER` |
| Update / mutate | `UPDATE_` | `updateOrder` | `UPDATE_ORDER` |
| Delete | `DELETE_` | `deleteOrder` | `DELETE_ORDER` |
| Find / search | `FIND_` | `findOrders` | `FIND_ORDERS` |

**When to apply:** Retain the verb whenever stripping it would produce a duplicate `(action, resource)` pair within the same controller. When in doubt — if a controller has both a single-entity getter and a list/paginated method for the same noun — retain the verb on both to be safe.

Example:
- `createOrder` → `ORDER` ← conflict with getOrder
- `getOrder` → `ORDER` ← conflict with createOrder
- `listCspOrders` → `CSP_ORDERS` ← no conflict
- `confirmDispatch` → `DISPATCH` ← no conflict

Resolution:
- `createOrder` → `CREATE_ORDER`
- `getOrder` → `GET_ORDER`
- `listCspOrders` → `CSP_ORDERS` (no change)
- `confirmDispatch` → `DISPATCH` (no change)

**`resource`** — the **last path segment** of the class-level `@RequestMapping`, converted to `UPPER_SNAKE_CASE`, joined with `_` and the service name in `UPPER_SNAKE_CASE` (strip the `Service` suffix):

```
<LAST_SEGMENT_OF_@RequestMapping_IN_CAPS>_<SERVICE_NAME_IN_CAPS>
```

Example: `@RequestMapping("/api/producers")` + service `CspService` → `resource = "PRODUCERS_CSP"`

- Use consistent `UPPER_SNAKE_CASE` for both fields — they must match Permit.io policy definitions exactly.

Example:

```java
// @RequestMapping("/api/producers")  |  Service: CspService  |  method: getEntitlement
@CheckPermission(action = "ENTITLEMENT", resource = "PRODUCERS_CSP")
@GetMapping("/{csp_id}/entitlement")
public ResponseEntity<?> getEntitlement(@PathVariable UUID cspId, @AuthenticationPrincipal Jwt jwt) { ... }
```

---

---

## 6. Add PermitAccessDeniedException handler to GlobalExceptionHandler

In the service's `@ControllerAdvice` global exception handler, add:

```java
@ExceptionHandler(PermitAccessDeniedException.class)
public ResponseEntity<Map<String, String>> handlePermitAccessDeniedException(PermitAccessDeniedException ex) {
    return ResponseEntity.status(403)
            .body(Map.of("Forbidden", ex.getMessage()));
}
```

This ensures that authorization denials from `csp-auth-service` / Permit.io are returned as structured HTTP 403 responses instead of propagating as unhandled exceptions.

---

## 7. Accessing the Security Context

When a service needs to access the authenticated user's details (e.g. to read the caller's identity for audit or business logic), add the following component:

```java
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Component;

@Component
public class SecurityContextService {

    public PermissionAspect.UserDetails getUserDetails() {
        Authentication auth = SecurityContextHolder.getContext().getAuthentication();
        if (auth != null && auth.getPrincipal() instanceof PermissionAspect.UserDetails ud) {
            return ud;
        }
        return null;
    }
}
```

Import `SecurityContextService` and inject it wherever the authenticated user context is needed.

### Usage Example

In a controller, inject `SecurityContextService` and use it to retrieve the caller's CSP ID:

```java
@RestController
@RequestMapping("/api/orders")
@RequiredArgsConstructor
public class OrderController {

    private final OrderService orderService;
    private final SecurityContextService securityContextService;

    @CheckPermission(action = "CREATE_ORDER", resource = "ORDERS_CSP")
    @PostMapping
    public ResponseEntity<?> createOrder(@Valid @RequestBody CreateOrderRequest request) {
        UUID cspId = securityContextService.getUserDetails().getCspId();
        // pass cspId to the service layer as needed
        return ResponseEntity.ok(orderService.createOrder(cspId, request));
    }
}
```

---

## Verification Checklist

After making all changes, verify:

- [ ] `pom.xml` has the `csp-auth-service` dependency
- [ ] `pom.xml` has `csp-auth-service` as an `annotationProcessorPath`
- [ ] `application.yml` contains the `auth.permit` block
- [ ] `src/main/resources/public-endpoints.yml` exists and lists all intentionally public endpoints
- [ ] Every non-public endpoint has `@CheckPermission` with a meaningful action and resource
- [ ] No existing business logic was modified
- [ ] `GlobalExceptionHandler` has a `@ExceptionHandler(PermitAccessDeniedException.class)` method returning HTTP 403
- [ ] Run: `mvn compile` — the build must pass with no `[CheckPermission]` errors
- [ ] The Permit.io SDK (`io.permit:permit-sdk-java` or any `io.permit.*` import) is **not** used directly anywhere in the service — all authorization calls go through `csp-auth-service` via `@CheckPermission` only

---

## Anomalies — Agent must raise error if

- [BLOCKER] Any class uses `import com.wiom.auth.*` for `@CheckPermission` or `PermitAccessDeniedException` — this package does not exist; the correct import is `com.wiom.infra.security.*`.
- [BLOCKER] `csp-auth-service` is declared as `<dependency>` but NOT as an `<annotationProcessorPath>` — missing the processor means `@CheckPermission` compiles silently but authorization is never enforced.
- [BLOCKER] An event handler endpoint (`@PostMapping` in `EventController`) is listed in `public-endpoints.yml` — event endpoints require `@CheckPermission`, they are NOT public.
- Any class imports `io.permit.*` or instantiates a Permit.io SDK client directly (e.g. `Permit`, `PermitClient`) — the Permit.io SDK must never be used directly; all authorization must go through `csp-auth-service` via `@CheckPermission` only.
- `io.permit:permit-sdk-java` (or any Permit.io SDK artifact) appears as a `<dependency>` in `pom.xml` — only `com.wiom:csp-auth-service` is permitted.

---

## Known Platform Notes

- **groupId**: The instruction specifies `com.wiom`. Existing WIOM libraries use `io.wiom` / `in.wiom`. If Maven fails to resolve `com.wiom:csp-auth-service`, verify the correct groupId with the platform team.
- **EventController endpoints**: These are internal service-to-service events. They follow the same `@CheckPermission` naming convention as all other endpoints: `action` = method name minus leading verb (`handle`) in `UPPER_SNAKE_CASE`, `resource` = last `@RequestMapping` segment + service name in `UPPER_SNAKE_CASE`. Example: `handleCustomerInstallationConfirmed` on `@RequestMapping("/custody/events")` → `@CheckPermission(action="CUSTOMER_INSTALLATION_CONFIRMED", resource="EVENTS_CUSTODY")`. They are NOT listed in `public-endpoints.yml`.
- **Double enforcement**: `@CheckPermission` (inbound, user-facing) provides authorization enforcement at the application layer.
- **Fail-closed**: If `csp-auth-service` is unreachable, all checks return denied. An alert fires.
