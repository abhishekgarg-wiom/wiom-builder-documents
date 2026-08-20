---
name: rabbitmq
description: Add RabbitMQ Spring Cloud Stream integration to a WIOM microservice. Use when the OS or PRD explicitly requires RabbitMQ for event consumption or publishing. Covers pom.xml dependency, application.yml connection + binding configuration, consumer (Function<T,Void>) and producer (Supplier<T> or StreamBridge) patterns, and naming conventions for destinations and routing keys.
---

## CRITICAL RULES — Read Before Generating

1. **Only add RabbitMQ when the OS/PRD explicitly requires it** — do not add this dependency speculatively.
2. **Never mix RabbitMQ Spring Cloud Stream with the Namastack outbox on the same logical event** — Namastack (via `event-publisher` skill) handles outbound HTTP/internal dispatch; RabbitMQ Stream is for external broker integration.
3. **Consumer beans must be named exactly as the binding prefix** — e.g. binding `myEvent-in-0` requires a bean named `myEvent` of type `Function<MyPayload, Void>` or `Consumer<MyPayload>`.
4. **`queueNameGroupOnly: true` is mandatory on every consumer binding** — without it Spring Cloud Stream appends the full destination name, creating duplicate queues that won't receive messages.
5. **All environment variables must be injected via `${...}` — never hardcode broker credentials or topic names.**
6. **`declareExchange: true` must be set on both consumer and producer rabbit bindings** — missing on one side causes a `channel error; protocol method: #method<channel.close>(reply-code=404)` at startup.

---

## When to Apply This Skill

Apply **only** when the OS/PRD contains one or more of:
- "consume events from RabbitMQ / broker / queue"
- "publish messages to RabbitMQ / exchange"
- explicit mention of an external exchange name or routing key
- integration with an IVR, telephony, or booking service via message broker

Do **not** apply for internal service-to-service calls (use `routing-registry` skill) or Namastack outbox dispatch (use `event-publisher` skill).

---

## Step 1 — pom.xml Dependency

Add inside `<dependencies>`:

```xml
<dependency>
    <groupId>org.springframework.cloud</groupId>
    <artifactId>spring-cloud-starter-stream-rabbit</artifactId>
</dependency>
```

No version needed — the Spring Boot parent BOM manages it. Verify `spring-cloud.version` is declared in `<properties>` (e.g. `2024.0.1`); add it if missing:

```xml
<properties>
    <spring-cloud.version>2025.1.1</spring-cloud.version>
</properties>
```

And in `<dependencyManagement>`:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.cloud</groupId>
            <artifactId>spring-cloud-dependencies</artifactId>
            <version>${spring-cloud.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>
```

---

## Step 2 — application.yml Connection Block

Add under `spring:` in every environment profile (`application.yml`, `application-qa.yml`, `application-prod.yml`):

```yaml
spring:
  rabbitmq:
    host: ${RABBITMQ_HOST}
    port: ${RABBITMQ_PORT}
    username: ${RABBITMQ_USERNAME}
    password: ${RABBITMQ_PASSWORD}
    virtual-host: ${RABBITMQ_VIRTUAL_HOST}
```

---

## Step 3 — application.yml Stream + Binding Block (Reference Pattern)

The example below shows **one consumer** (`itemEvent-in-0`) and **one producer** (`itemUpdate-out-0`). Replicate the pattern for each additional binding required by the OS/PRD.

```yaml
spring:
  cloud:
    stream:
      default-binder: rabbit
      bindings:
        # ── Consumer (inbound) ──────────────────────────────────────────────
        itemEvent-in-0:
          destination: ${ITEM_SERVICE_DESTINATION}   # exchange name
          group: ${spring.application.name}.itemEvent.queue

        # ── Producer (outbound) ────────────────────────────────────────────
        itemUpdate-out-0:
          binder: rabbit
          destination: ${ITEM_SERVICE_DESTINATION}

      rabbit:
        bindings:
          # Consumer rabbit config
          itemEvent-in-0:
            consumer:
              bindQueue: true
              declareExchange: true
              queueNameGroupOnly: true
              bindingRoutingKey: item.state.updated   # routing key this queue subscribes to

          # Producer rabbit config
          itemUpdate-out-0.producer:
            routingKeyExpression: '''item.state.updated'''   # literal routing key
            declareExchange: true
```

### Naming Conventions

| Concept | Pattern | Example |
|---|---|---|
| Binding name | camelCase verb+noun | `itemEvent`, `triggerOutboundCall` |
| Consumer binding | `<name>-in-0` | `itemEvent-in-0` |
| Producer binding | `<name>-out-0` | `itemUpdate-out-0` |
| Queue group | `${spring.application.name}.<name>.queue` | `my-service.itemEvent.queue` |
| Destination env var | `${<UPSTREAM_SERVICE>_DESTINATION}` | `${ITEM_SERVICE_DESTINATION}` |
| Routing key | dot-separated domain event path | `item.state.updated` |

---

## Step 4 — Java Consumer Bean

Consumer beans live in `infrastructure/messaging/` and are annotated with `@Configuration`.

```java
package com.wiom.<service>.infrastructure.messaging;

import com.wiom.<service>.application.<SomeService>;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.util.function.Consumer;

@Slf4j
@Configuration
@RequiredArgsConstructor
public class ItemEventConsumer {

    private final SomeService someService;

    /**
     * Bean name must match the binding prefix: itemEvent-in-0 → bean "itemEvent"
     */
    @Bean
    public Consumer<ItemEventPayload> itemEvent() {
        return payload -> {
            log.info("Received itemEvent: aggregateId={}", payload.getAggregateId());
            someService.handle(payload);
        };
    }
}
```

### Consumer Rules
- Bean name == binding prefix (everything before `-in-0`).
- Return type is `Consumer<T>` (fire-and-forget) or `Function<T, R>` (request-reply — rare).
- Always log the event with enough context to trace it (at minimum the aggregate/entity ID).
- Delegate immediately to an application service — no business logic inside the consumer lambda.

---

## Step 5 — Java Producer Bean (StreamBridge pattern)

Prefer `StreamBridge` over `Supplier<T>` for on-demand publishing triggered by application logic.

```java
package com.wiom.<service>.infrastructure.messaging;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.cloud.stream.function.StreamBridge;
import org.springframework.stereotype.Component;

@Slf4j
@Component
@RequiredArgsConstructor
public class ItemUpdatePublisher {

    private final StreamBridge streamBridge;

    public void publish(ItemUpdatePayload payload) {
        log.info("Publishing itemUpdate: aggregateId={}", payload.getAggregateId());
        streamBridge.send("itemUpdate-out-0", payload);
    }
}
```

### Producer Rules
- Use `StreamBridge` — do not declare a `Supplier<T>` bean unless the OS explicitly requires polling.
- The first argument to `streamBridge.send(...)` must match the binding name in `application.yml`.
- Always log before sending with enough context to trace the message.
- Wrap in a service method; never call `StreamBridge` directly from a controller or domain service.

---

## Step 6 — Environment Variables Checklist

For every binding added, ensure the following env vars are declared in Kubernetes deployment YAML and local `docker-compose.yml`:

```
RABBITMQ_HOST
RABBITMQ_PORT
RABBITMQ_USERNAME
RABBITMQ_PASSWORD
RABBITMQ_VIRTUAL_HOST
<UPSTREAM_SERVICE>_DESTINATION   (one per unique exchange)
```

Local development default values (never commit real credentials):

```yaml
# docker-compose.yml environment block
RABBITMQ_HOST: localhost
RABBITMQ_PORT: 5672
RABBITMQ_USERNAME: guest
RABBITMQ_PASSWORD: guest
RABBITMQ_VIRTUAL_HOST: /
ITEM_SERVICE_DESTINATION: item-service-exchange
```

---

## Common Mistakes & Fixes

| Symptom | Root Cause | Fix |
|---|---|---|
| `channel error 404` at startup | `declareExchange: true` missing on producer or consumer | Add to both sides |
| Messages routed to wrong queue | `queueNameGroupOnly: false` (default) | Set `queueNameGroupOnly: true` on every consumer |
| Bean not found / `NoSuchBeanDefinitionException` | Bean name != binding prefix | Rename bean to match the prefix before `-in-0` |
| Consumer never fires | `group` missing on consumer binding | Add a `group:` value — without it Spring Cloud Stream creates an anonymous, non-durable queue |
| Duplicate messages across instances | Missing `group:` | Same fix — group ensures competing-consumer semantics |
| Credentials visible in committed YAML | Hardcoded values | Replace with `${ENV_VAR}` and add to Kubernetes secrets |
