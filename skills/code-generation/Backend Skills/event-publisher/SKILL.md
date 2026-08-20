---
name: event-publisher
description: Implementation reference for the transactional event publishing pattern. Covers the two-write atomic transaction (aggregate state + outbox_record), EventSender with @TransactionalEventListener(BEFORE_COMMIT), partition key naming and behaviour, outbox_record lifecycle, and retry/backoff configuration. Transport-agnostic — applies regardless of whether the OutboxHandler dispatches via HTTP, RabbitMQ, or any other mechanism. Use when implementing any state-changing operation that must reliably trigger downstream processing.
---

## CRITICAL RULES — Read Before Generating

1. **`outbox.schedule` takes exactly 2 arguments** — `outbox.schedule(event, partitionKey)`. Event object first, partition key string second. Any other argument count or order causes a runtime `ClassCastException` or `NoSuchMethodError`.
2. **`EventSender` must NOT have `@Transactional`** — it participates in the caller's transaction via `@TransactionalEventListener(BEFORE_COMMIT)`. Adding `@Transactional` starts a new transaction and breaks atomicity.
3. **Never call `outbox.schedule()` from business services or controllers** — call `events.publishEvent(domainEvent)` from the `@Transactional` service method; `EventSender` schedules the outbox row.
4. **`@EnableScheduling` is required on the main application class** — without it Namastack's outbox poller never runs and all outbox records stay in `PENDING` status permanently.
5. **Never add `outbox_record`, `outbox_instance`, or `outbox_partition` to Flyway migrations** — Namastack auto-creates all three on startup.

# Event Publisher — Namastack Outbox Implementation Reference

## Namastack class reference

**Correct dependency type:** `io.namastack.outbox.Outbox` (from `namastack-outbox-api`). **`ReplayAwareOutbox` is not a Namastack type** — if a service defines a class with that (or similar) name, it must be a **thin local wrapper** that **only** delegates to `io.namastack.outbox.Outbox`.

**Allowed pattern:**

- **`EventSender`** injects either `Outbox` directly **or** one **single** wrapper bean (same package: `infrastructure/messaging/`) that forwards `schedule(...)` to `Outbox`.
- **Forbidden:** a second parallel outbox implementation; **forbidden:** calling `outbox.schedule(...)` from application/domain services or controllers (publish domain events; `EventSender` schedules).

```java
import io.namastack.outbox.Outbox;

@Component
@RequiredArgsConstructor
public class EventSender {
    private final Outbox outbox;   // ← preferred: direct Namastack bean

    @TransactionalEventListener(phase = TransactionPhase.BEFORE_COMMIT)
    public void onSomethingHappened(SomethingHappened event) {
        outbox.schedule(event, "something-" + event.aggregateId());
    }
}
```

Optional wrapper (same rules: no `@Transactional` on `EventSender`, `schedule` only on `BEFORE_COMMIT` path):

```java
@Component
@RequiredArgsConstructor
public class EventSender {
    private final ReplaySafetyOutbox outbox;  // delegates to io.namastack.outbox.Outbox

    @TransactionalEventListener(phase = TransactionPhase.BEFORE_COMMIT)
    public void onSomethingHappened(SomethingHappened event) {
        outbox.schedule(event, "something-" + event.aggregateId());
    }
}
```

---

## What It Does

Namastack provides a transactional outbox backed by an `outbox_record` table in each service's PostgreSQL. Every state change that must trigger downstream processing is written atomically — domain state and the outbox entry commit together or roll back together. If the service crashes after commit, the outbox row survives and the background poller retries delivery automatically.

**Namastack auto-creates `outbox_record`, `outbox_instance`, and `outbox_partition` on startup. Never add these to Flyway migrations.**

### Required Application Annotations

The main `@SpringBootApplication` class **must** include `@EnableScheduling`. Namastack's `OutboxProcessingScheduler` registers a Spring `@Scheduled` task for polling — without `@EnableScheduling`, the scheduled task is registered but **never executed**, so `outbox_partition` rows are never seeded, partitions are never assigned to the instance, and outbox records stay in `NEW` status permanently.

```java
@SpringBootApplication
@EnableAsync
@EnableScheduling   // ← REQUIRED for Namastack outbox polling
public class MyServiceApplication { ... }
```

### AWS EventBridge TaskScheduler Naming Conflict

If the service uses AWS EventBridge Scheduler (see `aws-scheduling` skill), the wrapper class **must not** be named `TaskScheduler` — that name conflicts with Spring's `org.springframework.scheduling.TaskScheduler` bean auto-configured by `@EnableScheduling`. Name it `EventBridgeTaskScheduler` (or any other non-conflicting name) to avoid `BeanDefinitionOverrideException` on startup.

```java
// WRONG — conflicts with Spring's TaskScheduler
@Service
public class TaskScheduler { ... }

// CORRECT — no conflict
@Service
public class EventBridgeTaskScheduler { ... }
```

---

## The Two-Write Atomic Transaction

Every state-changing service method does exactly two writes inside one `@Transactional`:

| # | Table | Who writes | Purpose |
|---|-------|-----------|---------|
| 1 | `{aggregate_table}` | Business service | Source of truth for current state |
| 2 | `outbox_record` | `outbox.schedule()` in `EventSender` | Queued for reliable downstream delivery |

Both commit together or both roll back. No state change without a dispatch attempt. No dispatch attempt without a state change.

---

## Business Service

```java
@Service
@RequiredArgsConstructor
public class PartnerRegistrationService {

    private final PartnerRepository partnerRepository;
    private final ApplicationEventPublisher events;

    @Transactional
    public PartnerResponse register(RegisterPartnerRequest request) {
        EventContext ctx = EventContext.capture();   // snapshot MDC before any async boundary

        // Write 1: aggregate state
        Partner partner = new Partner(request.name(), request.email(), request.phone(), "REGISTERED");
        partnerRepository.save(partner);

        // Build canonical domain event once — shared by outbox and event store
        PartnerRegistered event = new PartnerRegistered(
                UUID.randomUUID().toString(),   // eventId — globally unique, used for idempotency
                "Partner",                      // aggregateType
                partner.getId().toString(),     // aggregateId
                partner.getName(), partner.getEmail(), partner.getPhone(), partner.getStatus(),
                ctx.actor(),                    // "api" for root API calls; service name for routed events
                ctx.correlationId(),            // dd.trace_id from MDC
                ctx.causationId(),              // null for root actions; eventId of triggering event otherwise
                Instant.now()
        );

        // Triggers EventSender.onPartnerRegistered() via @TransactionalEventListener(BEFORE_COMMIT)
        // Write 2 happens inside that listener, still within this same transaction.
        events.publishEvent(event);

        return PartnerResponse.from(partner);
    }
}
```

**Rules:**
- `@Transactional` on the service method, not the controller
- `EventContext.capture()` at the top of the method — before any async boundary
- Call `events.publishEvent(domainEvent)` — never call `outbox.schedule()` directly from business code
- Keep the transaction short — no HTTP calls, no slow I/O inside `@Transactional`

---

## EventSender — bridges Spring events to outbox

```java
@Component
@RequiredArgsConstructor
public class EventSender {

    private final Outbox outbox;         // io.namastack.outbox.Outbox — the real namastack class
    private final EventStoreService eventStore;

    // BEFORE_COMMIT: fires inside the originating @Transactional
    // outbox_record INSERT and audit_logs INSERT are atomic with the aggregate state change
    @TransactionalEventListener(phase = TransactionPhase.BEFORE_COMMIT)
    public void onPartnerRegistered(PartnerRegistered event) {
        outbox.schedule(event, "partner-" + event.partnerId());
        eventStore.record(event, PartnerResponse.from(event));
    }

    @TransactionalEventListener(phase = TransactionPhase.BEFORE_COMMIT)
    public void onPartnerUpdated(PartnerUpdated event) {
        outbox.schedule(event, "partner-" + event.partnerId());
        eventStore.record(event, PartnerResponse.from(event));
    }

    // AFTER_COMMIT: for logging and telemetry only — never DB writes here
    @TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)
    public void onPartnerRegisteredAfterCommit(PartnerRegistered event) {
        log.info("Committed: eventId={} partnerId={} correlationId={}",
                event.eventId(), event.partnerId(), event.correlationId());
    }
}
```

**Critical rules:**
- NO `@Transactional` on the class or any method — `EventSender` must participate in the caller's transaction, not start its own
- One `BEFORE_COMMIT` listener per event type
- Any write that must be atomic with the domain state change (audit logs, derived state, event store) goes inside `BEFORE_COMMIT` — not in the business service
- `AFTER_COMMIT` is for side effects only (logging, metrics) — never database writes

---

## Partition Key

> **[BLOCKER] Argument order: 2 args only — event object FIRST, partition key string SECOND. Reversing args or adding a third arg causes a runtime `ClassCastException`. The correct call is always `outbox.schedule(event, partitionKey)` — do not invent overloads.**

The second argument to `outbox.schedule(event, partitionKey)` controls ordering.

**Convention:** `"{aggregateType}-{aggregateId}"` — e.g. `"partner-" + event.partnerId()`

**What it guarantees:**
- Events with the **same partition key** are dispatched **sequentially in creation order**
- A failure on one row blocks all subsequent rows with the same partition key until the failure resolves
- Events with **different partition keys** are processed independently — a failure for one aggregate never blocks another

**Internals (Namastack 1.3.1):** partition keys are hashed into 256 fixed buckets using MurmurHash3. The poller queries by bucket number, then groups by exact `record_key` string within the bucket. Two different partition keys may land in the same bucket but are always processed as independent ordered queues — no cross-aggregate blocking.

---

## outbox_record Lifecycle

| Status | When set | Meaning |
|--------|----------|---------|
| `PENDING` | On `outbox.schedule()` INSERT | Awaiting dispatch |
| `DISPATCHED` | After `OutboxHandler.handle()` returns without throwing | Delivered; row retained permanently |

**Rows are never deleted.** After dispatch, status = `DISPATCHED` and the row is retained permanently.

---

## Retry and Backoff

Namastack retries failed rows automatically with exponential backoff. The `OutboxHandler` signals failure by throwing an exception from `handle()`. Namastack catches it, increments the retry count, sets `next_retry_at`, and leaves the row `PENDING`.

**Configuration:**

```yaml
namastack:
  outbox:
    poll-interval: 2000       # ms between polls of outbox_record
    batch-size: 10
    retry:
      policy: exponential
      max-retries: 5
      exponential:
        initial-delay: 1000   # ms before first retry
        max-delay: 60000      # ms cap between retries
        multiplier: 2.0       # backoff multiplier
```

**Retry schedule example** (initial-delay=1s, multiplier=2, max=60s):

| Attempt | Delay before retry |
|---------|-------------------|
| 1 | 1s |
| 2 | 2s |
| 3 | 4s |
| 4 | 8s |
| 5 | 16s |

After `max-retries` exhausted, the row stays `PENDING` permanently and an alert should fire.

---

## Maven Dependency

```xml
<!-- Requires Spring Boot 4.0. Auto-creates outbox_record table. -->
<dependency>
    <groupId>io.namastack</groupId>
    <artifactId>namastack-outbox-starter-jdbc</artifactId>
    <version>1.3.1</version>
</dependency>
```

---

## Verification Checklist

### Application Bootstrap
- [BLOCKER] `@EnableScheduling` present on the `@SpringBootApplication` class — without it Namastack's outbox poller never executes and all outbox records stay permanently `PENDING`.
- [BLOCKER] `EventSender` has NO `@Transactional` annotation on class or methods — adding it breaks atomicity with the caller's transaction.
- [BLOCKER] Every `BEFORE_COMMIT` method body calls `outbox.schedule(event, partitionKey)` with exactly 2 args — event object first, partition key string second. Any other call signature causes a runtime exception.
- [ ] No class named `TaskScheduler` exists in the codebase — conflicts with Spring's `org.springframework.scheduling.TaskScheduler` bean. AWS EventBridge wrapper must be named `EventBridgeTaskScheduler` or similar.

### Maven & Configuration
- [ ] `namastack-outbox-starter-jdbc:1.3.1` in pom.xml
- [ ] `namastack.outbox.*` config in application.yml (`poll-interval`, `batch-size`, `retry.*`)

### Domain Event Contract
- [ ] Domain event record implements `DomainEvent` with all envelope fields: `eventId`, `aggregateType`, `aggregateId`, `actor`, `correlationId`, `causationId`, `occurredAt`

### Business Service
- [ ] Business service annotated `@Transactional`, calls `events.publishEvent(domainEvent)` — never `outbox.schedule()` directly
- [ ] `EventContext.capture()` called at top of service method before any async boundary

### EventSender — Wiring (most commonly missed — verify every item)
- [ ] `EventSender` declares `private final Outbox outbox` (type `io.namastack.outbox.Outbox`) — bean is injected, not commented out
- [ ] `EventSender` declares `private final EventStoreService eventStore` — bean is injected, not commented out
- [ ] `EventSender` has no `@Transactional` annotation on class or methods
- [ ] One `@TransactionalEventListener(phase = TransactionPhase.BEFORE_COMMIT)` per event type — never `@EventListener`
- [ ] Every `BEFORE_COMMIT` method body calls `outbox.schedule(event, partitionKey)` as a real method call — not a log statement, not a comment, not deferred
- [ ] Every `BEFORE_COMMIT` method body calls `eventStore.record(event, aggregateSnapshot)` — not omitted
- [ ] `AFTER_COMMIT` listeners exist only for logging/metrics — never contain DB writes
- [ ] Partition key follows `"{aggregateType}-{aggregateId}"` convention

### Schema & Outbox Tables
- [ ] `outbox_record`, `outbox_instance`, `outbox_partition` not present in any Flyway migration — Namastack auto-creates all three
- [ ] After first startup, `outbox_partition` table contains 256 rows (partition numbers 0–255). If empty, `@EnableScheduling` is missing.

### No Placeholders (run this grep before marking pass complete)
- [ ] `grep -r "In production\|TODO\|FIXME\|placeholder\|implement later" src/main/java/**/outbox/` returns zero results
- [ ] No `EventSender` method body contains only a log statement in place of real logic
