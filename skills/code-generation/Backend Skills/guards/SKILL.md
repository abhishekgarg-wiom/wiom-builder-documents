---
name: guards
description: Implement business invariant guard functions that enforce state transition rules, resource availability checks, and data integrity invariants with structured error codes
---

## CRITICAL RULES — Read Before Generating

1. **Guards are pure boolean checks — no side effects** — no repository saves, no state mutations, no external service calls inside a guard. Side effects after a guard passes belong in the application service.
2. **Guards must log before throwing** — every guard that throws an exception must first log the violation with a `LOG_*` structured prefix. A guard that throws without logging is always a blocker.
3. **Throw typed domain exceptions, never generic `RuntimeException`** — use `EntityNotFoundException` (404), `NoOpGuardException` (200), `InvalidTransitionException` (422), `InvalidPayloadException` (400). Generic exceptions do not map to correct HTTP status codes.
4. **Guards called before any `repository.save()` or state field assignment** — calling guards after mutation defeats the purpose and may leave the system in an inconsistent state.
5. **Every guard must have at least one positive and one negative unit test** — a guard with only a happy-path test is incomplete per the Test Co-Generation Rule.

# Guards Skill

Use this skill when implementing guard functions that enforce business invariants at critical state transition points.

## Pattern Overview

Guard functions enforce business rules and invariants, preventing invalid state transitions and ensuring data integrity. They fail fast with structured error codes.

## Invariant Guard Template

```java
import lombok.extern.slf4j.Slf4j;

/**
 * Template for implementing business invariant guard functions.
 *
 * Guard functions enforce business rules and invariants at critical points
 * in the application flow, preventing invalid state transitions and
 * ensuring data integrity.
 */
@Slf4j
public class InvariantGuardTemplate {

    /**
     * Template for a typical guard function.
     *
     * @param condition The business condition to validate
     * @param context Additional context for error reporting
     * @param errorCode Application-specific error code
     */
    public static void guardBusinessInvariant(boolean condition, String context, String errorCode) {
        if (!condition) {
            log.error("LOG_INVARIANT_VIOLATION: Business invariant violated. context={} errorCode={}",
                     context, errorCode);
            throw new BusinessInvariantViolationException(errorCode, context);
        }
    }

    /**
     * Example: State transition guard
     */
    public static void guardValidTransition(String fromState, String toState, String[] validTransitions) {
        String transition = fromState + "_TO_" + toState;
        boolean isValidTransition = Arrays.asList(validTransitions).contains(transition);

        if (!isValidTransition) {
            log.error("LOG_INVALID_TRANSITION: Invalid state transition attempted. from={} to={}",
                     fromState, toState);
            throw new InvalidTransitionException("ERR_INVALID_TRANSITION",
                "Cannot transition from " + fromState + " to " + toState);
        }
    }

    /**
     * Example: Resource availability guard
     */
    public static void guardResourceAvailable(boolean isAvailable, String resourceId, String operation) {
        if (!isAvailable) {
            log.warn("LOG_RESOURCE_UNAVAILABLE: Resource not available for operation. resource={} operation={}",
                    resourceId, operation);
            throw new ResourceUnavailableException("ERR_RESOURCE_UNAVAILABLE", resourceId);
        }
    }

    // Exception classes
    public static class BusinessInvariantViolationException extends IllegalStateException {
        private final String errorCode;

        public BusinessInvariantViolationException(String errorCode, String message) {
            super(message);
            this.errorCode = errorCode;
        }

        public String getErrorCode() { return errorCode; }
    }

    public static class InvalidTransitionException extends IllegalStateException {
        private final String errorCode;

        public InvalidTransitionException(String errorCode, String message) {
            super(message);
            this.errorCode = errorCode;
        }

        public String getErrorCode() { return errorCode; }
    }

    public static class ResourceUnavailableException extends IllegalStateException {
        private final String errorCode;

        public ResourceUnavailableException(String errorCode, String resourceId) {
            super("Resource unavailable: " + resourceId);
            this.errorCode = errorCode;
        }

        public String getErrorCode() { return errorCode; }
    }
}
```

## Usage Patterns

**State machine guard** — call before any transition to reject invalid paths:
```java
GuardFunctions.guardValidTransition(entity.getState(), newState, VALID_TRANSITIONS);
```

**Invariant guard** — enforce a boolean business condition with a structured error code:
```java
guardBusinessInvariant(
    !isRecoveryHold(cspId),
    "cspId=" + cspId,
    "ERR_RECOVERY_HOLD_ACTIVE"
);
```

**Resource guard** — block operations when a dependency is unavailable:
```java
guardResourceAvailable(isCiExitRecommended(cspId), cspId, "RESTRICTED_TO_PRE_EXIT");
```

## Key Principles

- Guards always log before throwing — structured `LOG_*` prefix for searchability
- Throw specific exception types (`InvalidTransitionException`, `BusinessInvariantViolationException`) — never generic `RuntimeException`
- Return 200 + log code for expected no-ops; throw 422 for actual invariant violations
- Guards are pure boolean checks — no side effects

---

## Verification Checklist

> For every item: open the named class/method and confirm by reading the code. Do not assume from class names.

**Guard Implementation**
- [BLOCKER] **Guards log before throwing**: grep all guard functions for `log.error` or `log.warn` calls. Confirm every guard that throws an exception logs the violation first with a structured `LOG_*` prefix. A guard that throws without logging is always a blocker.
- [BLOCKER] **Guards have no side effects**: open all guard classes and confirm they only perform validation checks — no repository saves, no state mutations, no external service calls. Side effects in a guard break separation of concerns and can cause double-mutations on retry.
- [BLOCKER] **Guards return structured error codes**: grep all guard classes for exception throws. Confirm every guard method throws typed exceptions with `error_code` fields, never generic `RuntimeException` or `IllegalStateException`.
- [ ] **Guard functions exist for all state transitions**: for each state transition defined in the domain model, confirm a guard function exists that validates the transition. Open the state machine class and verify each transition calls a guard.
- [ ] **Invariant guards for domain rules**: for each invariant documented in the OS/domain model, confirm a corresponding guard function exists that enforces it.

**Exception Handling**
- [ ] **Typed domain exceptions**: grep all guard classes for `Exception` extends. Confirm custom exception types exist (not generic exceptions) with `getErrorCode()` methods.
- [ ] **Guard exceptions handled globally**: open the `@ControllerAdvice` class and confirm exception handlers exist for all guard exception types, returning structured error responses.

**Integration**
- [ ] **Guards called before mutations**: grep all service implementation classes for state-changing operations. Confirm guard functions are called before `repository.save()` or state field assignments.
- [ ] **Guards called in correct order**: for complex operations with multiple guards, confirm they are called in logical dependency order (e.g., state transition guard before resource availability guard).
