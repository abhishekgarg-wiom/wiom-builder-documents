---
name: routing-registry
description: Implementation reference for the HTTP Routing Registry pattern — how domain events are dispatched to downstream services via HTTP. Covers yml-driven producer and subscription registration (RegistryProperties + RegistryAutoRegistrar), RegistryRoutingClient (fetches routes from registry-service), HttpRoutingPublisher (try-all-then-throw dispatch), required HTTP headers, InboundEventFilter, and subscriber idempotency requirements. Adding a new producer or subscriber requires only a yml change — no Java code change. Use when adding a new event producer, registering a new subscriber, or implementing cross-service HTTP event dispatch.
---

## CRITICAL RULES — Read Before Generating

1. **`HttpRoutingPublisher` MUST implement `io.namastack.outbox.handler.OutboxHandler`** — without this interface, the Namastack poller cannot discover the publisher and outbox records are never dispatched.
2. **All 5 headers must be sent on every dispatch call** — `Authorization`, `X-Correlation-Id`, `X-Causation-Event-Id`, `X-Source-Service`, `X-Schema-Version`. Missing any header causes auth failures or broken traceability at the subscriber.
3. **`dispatch-token` must use `${DISPATCH_BEARER_TOKEN:}`** — never a hardcoded bearer token string. Hardcoded tokens are a security blocker and fail in CI/CD environments.
4. **`SELF_URL` must be an environment variable** — never hardcode the subscription callback URL in YAML. A hardcoded URL breaks across environments.
5. **Adding a new producer or subscriber requires only a YAML change** — never add event types by changing Java code; use `registry-service.producers` and `registry-service.subscriptions` in `application.yml`.

# HTTP Routing Registry — Implementation Reference

## What It Does

The routing registry decouples event producers from consumers. A producer publishes a domain event; the registry determines which services receive it and at which URLs. Adding a new consumer requires only a subscription row in registry-service — zero producer code changes.

```
HttpRoutingPublisher.dispatch(domainEvent)
  ├── GET registry-service /api/subscriptions/routes/{eventType}
  │     → list of {serviceName, url, method}
  └── POST {subscriber-url} × N   ← headers: Authorization, X-Causation-Event-Id, X-Source-Service, X-Correlation-Id
```

---

## Producer and Subscription Registration on Startup

Declare producers and subscriptions in `application.yml`. `RegistryAutoRegistrar` reads them and registers with registry-service on startup — adding a new event type requires no code change.

### application.yml

```yaml
registry-service:
  url: ${ROUTING_REGISTRY_SERVICE_URL:http://localhost:8082}
  dispatch-token: ${DISPATCH_BEARER_TOKEN:}
  producers:
    - eventType: PartnerRegistered
      schemaVersion: "1.0"
    - eventType: PartnerUpdated
      schemaVersion: "1.0"
  subscriptions:
    - eventType: AllocationAssigned
      url: ${SELF_URL:http://partner-service:8080}/events/allocation-assigned
      method: POST
```

- **`producers`** — event types this service publishes. Registered via `POST /api/producers`.
- **`subscriptions`** — event types this service wants to receive, with the inbound URL. Registered via `POST /api/subscriptions`.
- **`dispatch-token`** — the bearer token that identifies **this** service when dispatching events to subscribers. Injected via environment variable, never hardcoded. Sent as `Authorization: Bearer <token>` on every outbound dispatch call.
- **`SELF_URL`** — injected as an env var per environment so the URL is never hardcoded.

### RegistryAutoRegistrar

```java
@Component
@RequiredArgsConstructor
public class RegistryAutoRegistrar implements ApplicationRunner {

    @Value("${spring.application.name}")
    private String serviceName;

    private final RegistryProperties registryProperties;
    private final RestClient registryClient;

    @Override
    public void run(ApplicationArguments args) {
        registryProperties.getProducers().forEach(this::registerProducer);
        registryProperties.getSubscriptions().forEach(this::registerSubscription);
    }

    private void registerProducer(RegistryProperties.Producer producer) {
        try {
            registryClient.post()
                    .uri("/api/producers")
                    .body(new RegisterProducerRequest(serviceName, producer.getEventType(), producer.getSchemaVersion()))
                    .retrieve()
                    .toBodilessEntity();
            log.info("Registered producer: service={} eventType={}", serviceName, producer.getEventType());
        } catch (RestClientException e) {
            log.warn("Could not register producer eventType={}: {}", producer.getEventType(), e.getMessage());
        }
    }

    private void registerSubscription(RegistryProperties.Subscription subscription) {
        try {
            registryClient.post()
                    .uri("/api/subscriptions")
                    .body(new RegisterSubscriptionRequest(serviceName, subscription.getEventType(),
                            subscription.getUrl(), subscription.getMethod()))
                    .retrieve()
                    .toBodilessEntity();
            log.info("Registered subscription: service={} eventType={} url={}",
                    serviceName, subscription.getEventType(), subscription.getUrl());
        } catch (RestClientException e) {
            log.warn("Could not register subscription eventType={}: {}", subscription.getEventType(), e.getMessage());
        }
    }

    private record RegisterProducerRequest(String serviceName, String eventType, String schemaVersion) {}
    private record RegisterSubscriptionRequest(String serviceName, String eventType, String url, String method) {}
}
```

### RegistryProperties

```java
@ConfigurationProperties(prefix = "registry-service")
@Component
public class RegistryProperties {

    private String dispatchToken;
    private List<Producer> producers = new ArrayList<>();
    private List<Subscription> subscriptions = new ArrayList<>();

    // getters and setters

    public static class Producer {
        private String eventType;
        private String schemaVersion = "1.0";
        // getters and setters
    }

    public static class Subscription {
        private String eventType;
        private String url;
        private String method = "POST";
        // getters and setters
    }
}
```

**Registry endpoints called:**
```
POST /api/producers
{ "serviceName": "partner-service", "eventType": "PartnerRegistered", "schemaVersion": "1.0" }

POST /api/subscriptions
{ "serviceName": "partner-service", "eventType": "AllocationAssigned",
  "url": "http://partner-service:8080/events/allocation-assigned", "method": "POST" }
```

---

## RegistryRoutingClient

Fetches the subscriber list for a given event type from registry-service at dispatch time. Returns an empty list if registry-service is unreachable — the caller decides whether to retry.

```java
@Component
public class RegistryRoutingClient {

    private final RestClient restClient;

    public RegistryRoutingClient(RestClient.Builder builder,
            @Value("${registry-service.url:http://localhost:8082}") String registryUrl) {
        this.restClient = builder.baseUrl(registryUrl).build();
    }

    public List<RouteTarget> getRoutes(String eventType) {
        try {
            List<RouteTarget> routes = restClient.get()
                    .uri("/api/subscriptions/routes/{eventType}", eventType)
                    .retrieve()
                    .body(new ParameterizedTypeReference<>() {});
            return routes != null ? routes : List.of();
        } catch (RestClientException e) {
            log.warn("Failed to fetch routes for eventType={}: {}", eventType, e.getMessage());
            return List.of();
        }
    }

    public record RouteTarget(String serviceName, String url, String method) {}
}
```

---

## HttpRoutingPublisher

Receives a domain event and dispatches it to all registered subscribers. Uses **try-all-then-throw**: every route is attempted before signalling failure, so a failing route does not prevent subsequent routes from receiving the event.

**`HttpRoutingPublisher` must implement `io.namastack.outbox.handler.OutboxHandler`.** This is the bridge between the Namastack outbox poller and HTTP dispatch — without it, outbox records are written but never dispatched. Namastack discovers the handler via Spring's component scan and calls `handle()` for each outbox record during the poll cycle.

```java
@Component
@RequiredArgsConstructor
public class HttpRoutingPublisher implements OutboxHandler {

    private static final String SCHEMA_VERSION = "1";

    private final RestClient dispatchClient;
    private final RegistryRoutingClient registryRoutingClient;
    private final RegistryProperties registryProperties;

    @Value("${spring.application.name}")
    private String sourceService;

    /**
     * Namastack calls this for each outbox_record during the poll cycle.
     * Deserializes the payload, then delegates to publish() for HTTP dispatch.
     */
    @Override
    public void handle(Object payload, OutboxRecordMetadata metadata) {
        if (!(payload instanceof DomainEvent event)) {
            log.error("Outbox received unexpected payload type: key={} type={}",
                    metadata.getKey(), payload != null ? payload.getClass().getName() : "null");
            throw new IllegalArgumentException(
                    "Expected DomainEvent but got: " +
                    (payload != null ? payload.getClass().getName() : "null"));
        }

        log.info("LOG_OUTBOX_DISPATCH: eventId={} eventType={} key={}",
                event.eventId(), event.getEventType(), metadata.getKey());
        publish(event);
        log.info("LOG_OUTBOX_DISPATCH_COMPLETE: eventId={} eventType={}",
                event.eventId(), event.getEventType());
    }

    public void publish(DomainEvent event) {
        List<RegistryRoutingClient.RouteTarget> routes =
                registryRoutingClient.getRoutes(event.getEventType());

        if (routes.isEmpty()) {
            log.warn("No routes for eventType={} — skipping dispatch", event.getEventType());
            return;
        }

        // Try-all-then-throw: attempt every route regardless of individual failures.
        // A failure on route N does not prevent route N+1 from receiving the event.
        // If any route failed, throw after the loop so the caller can retry.
        // On retry all routes are called again — subscribers must be idempotent (deduplicate on eventId).
        List<RestClientException> failures = new ArrayList<>();
        for (RegistryRoutingClient.RouteTarget route : routes) {
            try {
                dispatch(event, route);
            } catch (RestClientException e) {
                failures.add(e);
            }
        }

        if (!failures.isEmpty()) {
            throw failures.get(0);
        }
    }

    private void dispatch(DomainEvent event, RegistryRoutingClient.RouteTarget route) {
        log.info("Dispatching {} to {}: eventId={}", event.getEventType(), route.url(), event.eventId());
        try {
            dispatchClient.method(HttpMethod.valueOf(route.method()))
                    .uri(route.url())
                    .header("Authorization",        "Bearer " + registryProperties.getDispatchToken())
                    .header("X-Correlation-Id",     event.correlationId() != null
                                                        ? event.correlationId() : event.eventId())
                    .header("X-Causation-Event-Id", event.eventId())
                    .header("X-Source-Service",     sourceService)
                    .header("X-Schema-Version",     SCHEMA_VERSION)
                    .body(event)
                    .retrieve()
                    .toBodilessEntity();
            log.info("Dispatched {} to {}: eventId={}", event.getEventType(), route.url(), event.eventId());
        } catch (RestClientException e) {
            log.error("Dispatch failed: eventType={} url={} eventId={}: {}",
                    event.getEventType(), route.url(), event.eventId(), e.getMessage());
            throw e;
        }
    }
}
```

---

## Headers Sent to Every Subscriber

| Header | Value | Purpose |
|--------|-------|---------|
| `Authorization` | `Bearer <dispatch-token>` | Authenticates the dispatching service — token from `registry-service.dispatch-token` in YAML |
| `X-Correlation-Id` | `event.correlationId()` (or `eventId` if null) | Distributed trace ID — propagate across the call chain |
| `X-Causation-Event-Id` | `event.eventId()` | Links this call to the event that caused it |
| `X-Source-Service` | `spring.application.name` | Caller identity — used by inbound MDC filter |
| `X-Schema-Version` | `"1"` | Schema version for deserialization |

---

## Inbound Event Controller — Subscriber Side

Subscribers receive events as HTTP POST under `/events/**`. An `InboundEventFilter` populates MDC from headers before the controller runs — controllers never call `MDC.put()` directly.

```java
// config/InboundEventFilter.java
@Component
public class InboundEventFilter extends OncePerRequestFilter {

    @Override
    protected void doFilterInternal(HttpServletRequest request,
                                     HttpServletResponse response,
                                     FilterChain chain) throws ServletException, IOException {
        try {
            MDC.put("causationEventId", request.getHeader("X-Causation-Event-Id"));
            MDC.put("actor",            request.getHeader("X-Source-Service"));
            chain.doFilter(request, response);
        } finally {
            MDC.remove("causationEventId");
            MDC.remove("actor");
        }
    }

    @Override
    protected boolean shouldNotFilter(HttpServletRequest request) {
        return !request.getRequestURI().startsWith("/events/");
    }
}
```

```java
// event/handler/InboundEventController.java
@RestController
@RequestMapping("/events")
@RequiredArgsConstructor
public class InboundEventController {

    private final PartnerService partnerService;

    @PostMapping("/partner-registered")
    public ResponseEntity<Void> handlePartnerRegistered(
            @RequestBody PartnerRegisteredPayload payload,
            @RequestHeader("X-Causation-Event-Id") String causationEventId,
            @RequestHeader("X-Source-Service")     String sourceService,
            @RequestHeader("X-Schema-Version")     String schemaVersion) {

        // MDC already populated by InboundEventFilter — EventContext.capture() in service picks it up
        partnerService.onPartnerRegistered(payload);
        return ResponseEntity.ok().build();
    }
}
```

**Idempotency requirement:** dispatch may be retried, so the same event can arrive more than once. Subscribers must deduplicate on `eventId` before processing. The `audit_logs` UNIQUE constraint on `event_id` provides this automatically — a duplicate insert is rejected at the DB level with no additional code.

---

## End-to-End Data Flow

```
Producer publishes domain event
  └── HttpRoutingPublisher.publish(event)
        ├── GET registry-service/api/subscriptions/routes/PartnerRegistered
        │     → [{serviceName:"notification-service",
        │          url:"http://notification-service:8081/events/partner-registered",
        │          method:"POST"}]
        ├── POST http://notification-service:8081/events/partner-registered
        │     Authorization:        Bearer {dispatch-token}
        │     X-Causation-Event-Id: {eventId}
        │     X-Source-Service:     partner-service
        │     X-Correlation-Id:     {traceId}
        │     X-Schema-Version:     1
        │     Body: PartnerRegistered JSON
        └── all routes succeeded → caller stamps updated_at, marks record dispatched
```

---

## Verification Checklist

- [BLOCKER] `HttpRoutingPublisher` implements `io.namastack.outbox.handler.OutboxHandler` — without this, outbox records are written but never dispatched
- [BLOCKER] All 5 headers sent on every dispatch: `Authorization`, `X-Correlation-Id`, `X-Causation-Event-Id`, `X-Source-Service`, `X-Schema-Version`
- [BLOCKER] `registry-service.dispatch-token` configured in application.yml with `${DISPATCH_BEARER_TOKEN:}` — value must never be hardcoded
- [ ] `registry-service.producers` and `registry-service.subscriptions` declared in application.yml — no event types hardcoded in Java
- [ ] `SELF_URL` env var set per environment for subscription URLs
- [ ] `RegistryProperties` bound with `@ConfigurationProperties(prefix = "registry-service")`
- [ ] `RegistryAutoRegistrar` registers producers and subscriptions on startup using `ApplicationRunner`
- [ ] `registry-service.url` configured in application.yml
- [ ] `RegistryRoutingClient` present in `routing/` package; returns empty list on registry-service failure
- [ ] `HttpRoutingPublisher.handle()` method exists, casts payload to `DomainEvent`, and delegates to `publish()`
- [ ] `HttpRoutingPublisher` uses try-all-then-throw loop — never exits loop early on failure
- [ ] `registry-service.dispatch-token` configured in application.yml — value from environment variable, never hardcoded
- [ ] All 5 headers sent on every dispatch: `Authorization`, `X-Correlation-Id`, `X-Causation-Event-Id`, `X-Source-Service`, `X-Schema-Version`
- [ ] `InboundEventFilter` present — populates MDC from `X-Causation-Event-Id` and `X-Source-Service` for all `/events/**` requests
- [ ] Inbound controllers extract all 3 required headers: `X-Causation-Event-Id`, `X-Source-Service`, `X-Schema-Version`
- [ ] Subscribers are idempotent — deduplicate on `eventId` before processing
- [BLOCKER] When adding a `subscriptions` entry in `application.yml`, also add the corresponding grant to `skills/permit-sync/permit-io-producer-grants.yaml` under the producer service — without this, the producer's dispatch token will be denied with 403 at the subscriber's `@CheckPermission`.
- [ ] After updating `permit-io-producer-grants.yaml`, run `create_permit_resources.py` against dev and prod to provision the producer role grants in Permit.io.
