---
name: validation
description: Use this skill when implementing or reviewing input validation in any WIOM microservice — covers phone number normalisation and snake_case validation error responses.
version: 1.1.0
---

## CRITICAL RULES — Read Before Generating

1. **Never validate phone numbers inline inside a DTO or service** — always delegate to `PhoneNumberUtils.normalize()`. Inline regex in multiple places is a blocker.
2. **Every validation error response must use snake_case field names** — Java camelCase field names must be converted before returning to the caller. Returning `phoneNumber` instead of `phone_number` is a blocker.

---

# Skill: Input Validation

## 1. Indian Phone Number — Normalisation and Validation

### Utility class (canonical location)

Every WIOM service that handles Indian mobile numbers **must** have a single shared utility:

```
src/main/java/<root-package>/common/PhoneNumberUtils.java
```

```java
package <root-package>.common;

public final class PhoneNumberUtils {

    private PhoneNumberUtils() {}

    /**
     * Strip country-code prefixes and validate the result as a
     * 10-digit Indian mobile number (first digit 6–9).
     *
     * Accepted inputs:
     *   +917011088115  →  7011088115
     *    917011088115  →  7011088115
     *    07011088115   →  7011088115
     *    7011088115    →  7011088115  (already normalised)
     *
     * @throws IllegalArgumentException if the result is not a valid 10-digit Indian number
     */
    public static String normalize(String phoneNumber) {
        if (phoneNumber == null) {
            throw new IllegalArgumentException("Phone number must not be null");
        }
        String stripped = phoneNumber.trim().replaceAll("[\\s\\-()]", "");

        if (stripped.startsWith("+91")) {
            stripped = stripped.substring(3);
        } else if (stripped.startsWith("91") && stripped.length() > 10) {
            stripped = stripped.substring(2);
        } else if (stripped.startsWith("0") && stripped.length() > 10) {
            stripped = stripped.substring(1);
        }

        if (!stripped.matches("^[6-9]\\d{9}$")) {
            throw new IllegalArgumentException(
                "Phone number must be a valid 10-digit Indian mobile number (got: " + stripped + ")");
        }
        return stripped;
    }

    /** Returns true if the input can be normalised. Does not throw. */
    public static boolean isValid(String phoneNumber) {
        try {
            normalize(phoneNumber);
            return true;
        } catch (IllegalArgumentException e) {
            return false;
        }
    }
}
```

### Rules

- **Every DTO** that receives a phone number must expose a `getNormalizedPhoneNumber()` method that delegates to `PhoneNumberUtils.normalize()`.
- **Every service** that stores or looks up a phone number must call `getNormalizedPhoneNumber()`, never `getPhoneNumber()` directly.
- **OTP flows**: normalise on `send-otp` (before save to `otp_verification`) **and** on `verify-otp` (before lookup). Mismatch between stored and looked-up number is the most common OTP bug.
- **Bypass numbers** (test/debug): the bypass check must happen **before** normalisation.

### DTO pattern

```java
@Data
public class FetchOtpRequest {

    @NotBlank(message = "Phone number is required")
    @JsonProperty("phone_number")
    private String phoneNumber;

    public String getNormalizedPhoneNumber() {
        return PhoneNumberUtils.normalize(phoneNumber);
    }
}
```

### Normalisation table

| Input | Stored as | Valid? |
|---|---|---|
| `+917011088115` | `7011088115` | ✓ |
| `917011088115` | `7011088115` | ✓ |
| `07011088115` | `7011088115` | ✓ |
| `7011088115` | `7011088115` | ✓ |
| `1234567890` | — | ✗ 400 — first digit not 6–9 |
| `98765` | — | ✗ 400 — not 10 digits |
| `null` | — | ✗ 400 — must not be null |

---

## 2. Validation Error Response — snake_case Field Names

### Rule

Every `400` validation error response must return field names in **snake_case** to match the JSON request field names the caller sent. Java field names are camelCase; they must be converted before returning.

### `@ExceptionHandler` — Spring WebFlux (`WebExchangeBindException`)

```java
@ExceptionHandler(WebExchangeBindException.class)
public ProblemDetail handleValidation(WebExchangeBindException ex) {
    List<String> errors = ex.getBindingResult().getFieldErrors().stream()
            .map(fe -> toSnakeCase(fe.getField()) + ": " + fe.getDefaultMessage())
            .collect(Collectors.toList());
    if (errors.isEmpty()) {
        errors = ex.getBindingResult().getGlobalErrors().stream()
                .map(oe -> oe.getObjectName() + ": " + oe.getDefaultMessage())
                .collect(Collectors.toList());
    }
    ProblemDetail detail = ProblemDetail.forStatusAndDetail(HttpStatus.BAD_REQUEST, "Validation failed");
    detail.setProperty("errors", errors);
    return detail;
}

private static String toSnakeCase(String camelCase) {
    return camelCase.replaceAll("([a-z])([A-Z])", "$1_$2").toLowerCase();
}
```

### `@ExceptionHandler` — Spring MVC (`MethodArgumentNotValidException`)

```java
@ExceptionHandler(MethodArgumentNotValidException.class)
public ResponseEntity<Map<String, Object>> handleValidation(MethodArgumentNotValidException ex) {
    List<String> errors = ex.getBindingResult().getFieldErrors().stream()
            .map(fe -> toSnakeCase(fe.getField()) + ": " + fe.getDefaultMessage())
            .collect(Collectors.toList());
    return ResponseEntity.badRequest().body(Map.of(
            "status", 400,
            "detail", "Validation failed",
            "errors", errors
    ));
}

private static String toSnakeCase(String camelCase) {
    return camelCase.replaceAll("([a-z])([A-Z])", "$1_$2").toLowerCase();
}
```

### Response shape

```json
{
  "status": 400,
  "detail": "Validation failed",
  "errors": [
    "phone_number: must not be blank",
    "role: Role is required. Allowed values: OWNER, ADMIN, TECHNICIAN",
    "first_name: must not be blank"
  ]
}
```

### Conversion examples

| Java field name | Response field name |
|---|---|
| `phoneNumber` | `phone_number` |
| `emailId` | `email_id` |
| `firstName` | `first_name` |
| `lastName` | `last_name` |

---

## Verification Checklist

- [ ] `PhoneNumberUtils` exists under `<root>/common/` — no inline normalisation logic in DTOs or services
- [ ] Every DTO with a phone field has `getNormalizedPhoneNumber()` delegating to `PhoneNumberUtils.normalize()`
- [ ] Every service that reads/writes phone numbers calls `getNormalizedPhoneNumber()`, never `getPhoneNumber()` directly
- [ ] OTP send and OTP verify both normalise the phone before DB access
- [ ] `RestExceptionHandler` / `GlobalExceptionHandler` has a dedicated `WebExchangeBindException` (WebFlux) or `MethodArgumentNotValidException` (MVC) handler
- [ ] Error field names in 400 responses are snake_case — not camelCase Java field names

---

## ANOMALY: Agent must raise error if

- Phone normalisation logic (strip `+91`/`91`/`0` + regex) is copy-pasted into any DTO, service, or controller instead of calling `PhoneNumberUtils.normalize()`.
- A service calls `request.getPhoneNumber()` directly instead of `request.getNormalizedPhoneNumber()`.
- A validation error response returns `phoneNumber`, `emailId`, or any camelCase field name — must be `phone_number`, `email_id`, etc.
- No dedicated `WebExchangeBindException` (WebFlux) or `MethodArgumentNotValidException` (MVC) handler exists — the default handler returns `"Validation failure"` with no field-level detail, which is a blocker.
