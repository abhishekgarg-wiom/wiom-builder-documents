---
name: services
description: Implement service layer patterns with optimistic locking, retry logic, and concurrent entity mutation using JPA @Version and exponential backoff
---

## CRITICAL RULES — Read Before Generating

1. **Every aggregate entity must have `@Version`** — without it there is no optimistic locking and concurrent writes silently overwrite each other.
2. **Retry on `ObjectOptimisticLockingFailureException` is mandatory** — reload the entity fresh on each retry iteration; never retry with a cached instance.
3. **Service interfaces use explicit ID params** — no zero-arg methods that assume identity from security context. Every method that operates on an entity takes an explicit `UUID` parameter.
4. **`@Transactional` on mutating service methods, `@Transactional(readOnly = true)` on reads** — missing `@Transactional` on a mutating method allows the transaction to be absent, causing partial writes to persist on failure.
5. **No business logic in controllers** — controllers call one service method, map the result, return. Any `if/else`, calculation, or repository call inside a controller is always a blocker.

# Services Skill

Use this skill when implementing service layer patterns for concurrent entity mutation with optimistic locking.

## Optimistic Locking Pattern

```java
/**
 * Service layer pattern for optimistic locking with retry logic.
 *
 * This pattern handles concurrent updates to entities using JPA's @Version
 * annotation and provides automatic retry on OptimisticLockException.
 */
@Service
@Transactional
public class OptimisticLockingServiceTemplate {

    private static final Logger log = LoggerFactory.getLogger(OptimisticLockingServiceTemplate.class);
    private static final int MAX_RETRY_ATTEMPTS = 5;

    private final EntityRepository entityRepository;
    private final ClockService clockService;

    public OptimisticLockingServiceTemplate(EntityRepository entityRepository, ClockService clockService) {
        this.entityRepository = entityRepository;
        this.clockService = clockService;
    }

    /**
     * Template for mutating an entity with optimistic locking retry.
     *
     * @param entityId The ID of the entity to mutate
     * @param mutation The mutation function to apply
     * @param <T> The entity type
     * @return The updated entity
     */
    public <T> T mutateWithRetry(UUID entityId, Function<T, Boolean> mutation) {
        for (int attempt = 1; attempt <= MAX_RETRY_ATTEMPTS; attempt++) {
            try {
                // Load fresh entity
                T entity = entityRepository.findById(entityId)
                    .orElseThrow(() -> new EntityNotFoundException("Entity not found: " + entityId));

                // Apply mutation
                boolean changed = mutation.apply(entity);

                if (changed) {
                    // Save with version check
                    T savedEntity = entityRepository.save(entity);
                    log.debug("Entity updated successfully on attempt {}: {}", attempt, entityId);
                    return savedEntity;
                } else {
                    // No changes needed
                    log.debug("No changes needed for entity: {}", entityId);
                    return entity;
                }

            } catch (ObjectOptimisticLockingFailureException e) {
                if (attempt == MAX_RETRY_ATTEMPTS) {
                    log.error("Optimistic locking failed after {} attempts for entity: {}",
                             MAX_RETRY_ATTEMPTS, entityId);
                    throw e;
                }

                log.warn("Optimistic locking conflict on attempt {} for entity: {}, retrying...",
                        attempt, entityId);

                // Brief backoff before retry
                try {
                    Thread.sleep(attempt * 10);
                } catch (InterruptedException ie) {
                    Thread.currentThread().interrupt();
                    throw new RuntimeException("Interrupted during retry backoff", ie);
                }
            }
        }

        throw new IllegalStateException("Should not reach here");
    }

    /**
     * Example usage with audit logging and guards.
     */
    public SampleEntity updateEntityState(UUID entityId, String newState, String eventId) {
        return mutateWithRetry(entityId, entity -> {
            // Apply guards
            GuardFunctions.guardValidTransition(entity.getState(), newState);
            GuardFunctions.guardEntityNotLocked(entity.isLocked());

            // Check if change is needed
            if (newState.equals(entity.getState())) {
                return false; // No change needed
            }

            // Apply mutation
            String oldState = entity.getState();
            entity.setState(newState);
            entity.setLastModified(clockService.now());

            // Audit logging
            log.info("LOG_STATE_TRANSITION: Entity state changed. entityId={} oldState={} newState={} eventId={}",
                    entityId, oldState, newState, eventId);

            return true; // Changed
        });
    }

    /**
     * Batch operation with individual retry per entity.
     */
    public List<SampleEntity> updateMultipleEntities(List<UUID> entityIds,
                                                     Function<SampleEntity, Boolean> mutation) {
        return entityIds.stream()
            .map(id -> mutateWithRetry(id, mutation))
            .collect(Collectors.toList());
    }
}
```

## Key Principles

- Always reload entity fresh inside the retry loop — stale reads cause phantom conflicts
- Mutation function returns `boolean` — `false` means no-op (skip save entirely)
- Backoff scales linearly with attempt number (`attempt * 10ms`) — prevents thundering herd
- `MAX_RETRY_ATTEMPTS = 5` is the standard ceiling; propagate the exception on final failure
- Apply guards inside the mutation function so they run against fresh state on each retry
- Use `ClockService` for all "current time" reads in service/facade logic — no direct `Instant.now()` / `LocalDate.now()`

---

## Verification Checklist

> For every item: open the named class/method and confirm by reading the code. Do not assume from annotations alone.

**Service Layer Transaction Management**
- [BLOCKER] **`@Transactional` on mutating service methods**: grep all service implementation classes (`*ServiceImpl.java`) for `public` methods that call `repository.save(`, `repository.delete(`, or any state mutation. Confirm each has `@Transactional` on the method or class. Missing annotation is a blocker.
- [ ] **`@Transactional(readOnly = true)` on read methods**: grep service impl classes for `public` methods that only call `repository.find*`, `repository.get*`. Confirm each has `@Transactional(readOnly = true)` — not bare `@Transactional`.
- [ ] **No nested @Transactional calls**: grep service impl classes for service-to-service calls within `@Transactional` methods. Confirm no `@Transactional` service calls `@Transactional` methods on other services within the same transaction boundary.

**Optimistic Locking Implementation**
- [ ] **`@Version` on aggregate entities**: open every JPA entity class that represents a domain aggregate. Confirm a field annotated `@Version` exists. Missing `@Version` means no optimistic locking.
- [ ] **Retry on `ObjectOptimisticLockingFailureException`**: grep service impl classes for `ObjectOptimisticLockingFailureException`. Confirm there is a retry loop with exponential backoff around the transaction call. No retry = no resilience against concurrent writes.
- [ ] **Fresh entity reload in retry loop**: open retry logic implementations. Confirm entity is reloaded from repository on each retry attempt — not cached from previous attempt.
- [ ] **Backoff strategy implemented**: confirm retry loops include backoff delay (linear or exponential) to prevent thundering herd on database.

**Service Interface Contracts**
- [ ] **Service interfaces are complete for all controllers**: for each controller endpoint, confirm the corresponding service interface method exists with matching name and parameter types.
- [ ] **Service interfaces use explicit ID params**: grep all `*Service.java` interface methods. Confirm every method that operates on an entity takes an explicit ID parameter (`UUID walletId`, `UUID cspId`, etc.) — no zero-arg methods that assume identity from security context.
- [ ] **Every service interface has an Impl**: for every `*Service.java` interface in `application/`, confirm a corresponding `*ServiceImpl.java` exists and implements all methods declared on the interface.
- [ ] **Unit test co-generated for every new ServiceImpl**: for each `*ServiceImpl.java` created or modified in this pass, confirm a corresponding `*ServiceImplTest.java` exists in test sources with positive and negative test cases for every public method. A ServiceImpl without its test is a blocker per Test Co-Generation Protocol.

**Business Logic Separation**
- [ ] **No business logic in controllers**: grep all `*Controller.java` files for any logic beyond: calling a service method, mapping the result to a response DTO, and returning `ResponseEntity`. Any `if/else`, calculation, or repository call in a controller is a blocker.
- [ ] **No business logic in repositories**: grep all `*Repository.java` files for any method with a body (non-interface default methods with logic). Repositories must only declare query methods.
- [ ] **Input validation before mutation**: open each service impl mutating method. Confirm input is validated (either via `@Valid` on the parameter or explicit guard/validation call) before any `repository.save(` or state change. Skipping validation is a blocker.

**Clock Source Enforcement**
- [ ] **No direct `now()` calls in business layers**: grep `src/main/java` (excluding `ClockService` implementations and test sources) for `Instant.now(`, `LocalDate.now(`, `LocalDateTime.now(`, and `ZonedDateTime.now(`. Any match in `api/`, `application/`, or `domain/` is a blocker.
- [ ] **Time-dependent services inject clock abstraction**: for every service/facade method with date/time-dependent decisions, confirm `ClockService` (or service-local clock abstraction) is injected and used.

---

## Anomalies — Agent must raise error if

- Any service/facade business logic calls `Instant.now()`, `LocalDate.now()`, `LocalDateTime.now()`, or `ZonedDateTime.now()` directly instead of using `ClockService`.
- A time-dependent service/facade method derives "today/now" from system clocks without an injected, testable clock abstraction.
