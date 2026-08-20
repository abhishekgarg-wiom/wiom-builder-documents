---
name: health-check
description: Use this skill when implementing a health check endpoint in a WIOM microservice — defines the standardized GET /public/health endpoint returning exactly "service is up and running."
version: 1.0.0
---

## CRITICAL RULES — Read Before Generating

1. **Endpoint path is exactly `/public/health`** — do not change it to `/health`, `/actuator/health`, or any other path. Load balancers and Kubernetes probes are configured for this exact path.
2. **Response body is exactly `"service is up and running."`** — do not change the text, add JSON wrapping, or add dynamic content. Character-for-character identical including the period.
3. **Method returns `String`, not `ResponseEntity<String>` or JSON** — the plain string return is intentional and standardized.
4. **No external dependencies inside the handler** — no database calls, no cache calls, no remote service calls. The endpoint must always be fast and always available.
5. **List this endpoint in `public-endpoints.yml`** — it must be accessible without authentication for load balancer health checks.

# Service health check API

## 1. Overview

The health check API answers a single question: **is this service process up and responding?** It is used for service availability checks by load balancers, orchestrators, and monitoring systems.

**🚨 This API is standardized and must not be modified.**

## 2. API definition

| | |
|---|---|
| **Endpoint** | `/public/health` |
| **Method** | `GET` |
| **Response type** | Plain `String` |

**Response body (exact):**

```
service is up and running.
```

## 3. Implementation steps (strict)

Create a controller:

```java
@RestController
public class HealthCheckController {
```

Add this method **as-is** (no extra logic):

```java
@GetMapping("/public/health")
public String healthCheck() {
    return "service is up and running.";
}
```

## 4. Usage rules

**Do not:**

- Change the endpoint path
- Change the response text
- Convert the response to JSON
- Add dependencies (database, cache, remote calls, etc.)

This API must remain:

- Lightweight
- Fast
- Always available

## 5. Usage example

```bash
curl http://localhost:8080/public/health
```

**Expected output:**

```
service is up and running.
```

## 6. Purpose in system

Used for:

- Load balancer health checks
- Kubernetes liveness probes
- Basic uptime validation

## 7. Best practices

- Keep the endpoint unauthenticated (when your security model allows public health checks)
- No external calls inside the handler
- Return immediately

## 8. Troubleshooting

| Symptom | What to check |
|--------|----------------|
| **404** | Controller package is scanned by Spring (component scan / application entry point) |
| **No response** | Application server started successfully; port and host match |
| **Different output** | The exact method above is used; response text matches character-for-character |
