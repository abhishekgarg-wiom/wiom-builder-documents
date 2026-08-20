---
name: events
description: Implement CEF v2.0 event handler pipeline with Authorization→Correlation→Ordering→Idempotency→Guards→State Mutation→Emission; document inbound/outbound contracts from the service-specific build skill
---

## CRITICAL RULES — Read Before Generating

1. **CEF pipeline order is mandatory and non-negotiable**: Authorization → Correlation → Ordering → Idempotency → Guards → State Mutation → Emission. These 7 stages must all be traceable across filter, controller, and processing service.
2. **Idempotency check runs before any business logic** — when `event_id` already exists in `processed_events`, return success (HTTP 200) immediately without re-processing. Throwing an error on duplicate is wrong.
3. **Aggregate save + outbox schedule must be in one `@Transactional` boundary** — splitting them across two transactions breaks atomicity and can result in events being lost on crash.
4. **Never route INTERNAL audit events through the outbox** — INTERNAL events use `@TransactionalEventListener(AFTER_COMMIT)` or direct in-process calls only.
5. **`outbox.schedule()` must never be called from controllers or event handler code** — call `applicationEventPublisher.publishEvent(domainEvent)` from the `@Transactional` service; `EventSender` writes the outbox row.

# Events Skill

Use this skill when implementing **inbound event handlers** under the Common Engineering Framework (CEF) v2.0, or when documenting how this service consumes and emits events.

**Authoritative details for each event type:** service-specific build skill §4 / §8 when present (e.g. `das-build`), else **`service-build-template`** *When no service-specific build skill exists* (LOCKED OS + companion `docs/os/*-prd.yaml`) — plus LOCKED OS. For handler layout and `processed_events` **partition_key** derivation from PRD `events[].partition_key`, follow that template branch — not this file alone.

**Canonical outbound delivery:** **`event-publisher`** skill — Namastack `io.namastack.outbox.Outbox` is the only implementation of the transactional outbox. It is invoked from **`EventSender`** (`@TransactionalEventListener(BEFORE_COMMIT)`), optionally via a **thin wrapper bean** in the module’s messaging layer (canonical: `infrastructure/messaging/`; legacy package per build skill §0 / ArchUnit) that delegates to `Outbox` (replay flags, logging, etc.). **Never** call `outbox.schedule(...)` from controllers or ad-hoc handler code; publish domain events from **`@Transactional` application services** and let **`EventSender`** (or wrapper) write the outbox row in the same transaction.

---

## CEF v2.0 pipeline (mandatory order)

The **logical** order is always:

1. **Authorization** → 2. **Correlation** → 3. **Ordering** (if any) → 4. **Idempotency** → 5. **Guards** → 6. **State mutation** → 7. **Emission**.

**Where each stage may live (not necessarily inside the controller method body):**

- **Authorization** — `@CheckPermission` on the controller method (see `auth`); public paths only if listed in `public-endpoints.yml`.
- **Correlation** — `X-Correlation-Id` (and related headers) into MDC via **filter/interceptor** is sufficient (`headers` skill); document if also duplicated in the handler.
- **Ordering** — **Service-specific.** Some services require strict per-partition ordering (e.g. buffer per `csp_id` or `wallet_id`). Others only need DB-level ordering or none; if the OS says “no ordering stage,” record that and skip explicit ordering code. There is **no** platform-standard `OrderedDispatchCoordinator` — design from the OS.
- **Idempotency, guards, mutation, `processed_events` insert, and outbox-backed `publishEvent`** — must run inside **one** `@Transactional` **application-layer** unit (e.g. `InboundEventProcessingService`), per **`service-build-template`** §4.1. Trace the call chain from **`POST /{api-prefix}/events/...`** into that service; all of these stages must occur **before commit** in that transaction (emission via `EventSender` / `BEFORE_COMMIT`).

For every **`POST /{api-prefix}/events/...`** handler, the **end-to-end** flow must implement all seven stages above; reviewers map filter → controller → processing service rather than requiring seven code blocks inside a single method.

---

## Handler template (structural)

Controllers stay thin: validate input, delegate to a coordinator/service that runs the pipeline. **Do not** put business logic or `outbox.schedule` in the controller.

```java
/**
 * Illustrative structure — replace names with service-specific types from the build skill.
 * CEF: Auth → Correlation → Ordering → Idempotency → Guards → Mutation → Emission
 */
@RestController
@RequestMapping("/{api-prefix}/events")
@RequiredArgsConstructor
@Slf4j
public class InboundEventControllerTemplate {

    private final InboundEventProcessingService processingService;

    @PostMapping("/{event-kebab-case}")
    @CheckPermission(action = "RECEIVE", resource = "{EVENT_TYPE}")
    public ResponseEntity<Void> handleEvent(
            @RequestBody @Valid {InboundPayload} payload,
            @RequestHeader("X-Causation-Event-Id") String causationEventId,
            @RequestHeader("X-Source-Service") String sourceService,
            @RequestHeader("X-Schema-Version") String schemaVersion) {

        processingService.handle{EventType}(payload);
        return ResponseEntity.ok().build();
    }
}
```

**Idempotency, guards, mutation, `processed_events` insert, and `publishEvent` for outbox-backed emissions** belong in **`InboundEventProcessingService`** (or equivalent) inside **one** `@Transactional` boundary, per **`service-build-template`** §4.1.

---

## Ordering pattern (when required)

If the OS requires **sequential processing per partition key** (e.g. one CSP, one wallet):

```java
@Component
@RequiredArgsConstructor
@Slf4j
public class PartitionOrderingBuffer {

    public void enqueue(String partitionKey, InboundEnvelope envelope, Runnable work) {
        // Implementation: in-memory queue, DB claim, or dedicated component — OS-specific.
        // Guarantee: at-most-one concurrent handler per partitionKey for ordered events.
        work.run();
    }
}
```

### `processed_events.partition_key` vs Namastack outbox partition key

These are **related but not required to use the same string**:

| Concern | Typical `partition_key` role |
|--------|------------------------------|
| **`processed_events`** | Idempotency scope: uniqueness is `(event_id, partition_key)`. Choose a key that matches **how duplicates must be detected** per the LOCKED OS / service build skill — e.g. per aggregate instance (`wallet-{id}`), per handler/event-type, or a **constant** when `event_id` is already globally unique and the OS defines service-wide dedupe. |
| **Namastack `outbox.schedule(event, key)`** | **Downstream ordering** for published canonical events — convention `"{aggregateType}-{aggregateId}"` (`event-publisher` skill). |

**Rules:**

- The OS (or service-specific build skill §4.1) **must state** the `processed_events` partition strategy for each inbound event type.
- Do **not** assume `processed_events.partition_key` must equal the outbox partition key; document both when they differ.

---

## Precedence / single emission (dual-track services only)

When the OS defines a **single outward posture** derived from multiple internal dimensions (e.g. Enforcement), emit **at most one** canonical posture-changing event per transaction when the resolved posture changes. Details: **`domain`** skill §5 and **`enforcement-domain-reference.md`** (Enforcement only).

```java
public void maybeEmitResolvedPosture(String aggregateId, ResolvedPosture next) {
    if (!hasPostureChanged(aggregateId, next)) {
        return;
    }
    // Build domain event; applicationEventPublisher.publishEvent(...)
    // EventSender → Outbox.schedule in BEFORE_COMMIT
}
```

---

## Replay safety

```java
@Transactional
public void handleInbound(InboundPayload event) {
    applyDomainMutation(event);

    if (canonicalEmissionNeeded && !replayMode.isActive()) {
        applicationEventPublisher.publishEvent(new {CanonicalDomainEvent}(...));
    }

    applicationEventPublisher.publishEvent(new {InternalAuditEvent}(...));
}
```

- **Canonical** events: suppress duplicate downstream noise during replay when the OS requires it.
- **Internal** audit: policy per OS; often still published for observability.

---

## `processed_events` status values (illustrative)

| Status | Meaning |
|--------|---------|
| PROCESSED | Normal success |
| DUPLICATE | Same `event_id` + partition seen again — handler returns OK without work |
| SUPERSEDED | Later semantically equivalent event replaced an earlier one |
| FAILED | Recorded failure where applicable |
| REPLAY_SKIPPED | Skipped under replay / backfill |

Exact columns and constraints: **`database`** skill.

---

## Audit trail payload (generic shape)

```json
{
  "audit_id": "uuid",
  "aggregate_id": "uuid-or-natural-key",
  "event_id": "source-event-uuid",
  "state_before": { },
  "state_after": { },
  "transition_label": "T1",
  "occurred_at": "2026-03-30T10:00:00Z"
}
```

Replace `state_*` with fields your OS defines (single state, dual track, bands, etc.).

---

## Correlation propagation

- **Inbound:** filters populate MDC (`X-Correlation-Id`, `X-Causation-Event-Id`, `X-Source-Service`) — see **`headers`** and **`routing-regisgtry`** (`InboundEventFilter`).
- **Outbound:** Namastack / `HttpRoutingPublisher` attach required headers — see **`routing-regisgtry`** and **`event-publisher`**.

---

## Inbound event contract template

Document each consumed event in the **service-specific build skill** (§4.1). Use this table shape:

| Aspect | Value |
|--------|-------|
| **Event type** | `{EVENT_TYPE}` |
| **Endpoint** | `POST /{api-prefix}/events/{event-kebab-case}` |
| **Source** | `{upstream_service}` |
| **Auth** | `@CheckPermission(...)` |
| **Idempotency** | `processed_events(event_id, partition_key)` |
| **Partition key (`processed_events`)** | From OS — idempotency scope (may differ from outbox partition key; see § above) |
| **Guards** | Named guards + HTTP / log behavior |
| **Mutation** | Aggregates / tables touched |
| **Emission** | Canonical + internal events |

---

## Outbound event contract template

| Aspect | Value |
|--------|-------|
| **Event type** | `{EventTypePascalCase}` |
| **Envelope** | `event_id`, `aggregate_type`, `aggregate_id`, `actor`, `correlation_id`, `causation_id`, `occurred_at` — see **`event-publisher`** |
| **Payload fields** | snake_case JSON per OS |
| **Partition key** | `"{aggregateType}-{aggregateId}"` |
| **Registration** | `registry-service.producers` in YAML — **`routing-regisgtry`** |

---

## Internal audit events

**Service-specific.** Define names, payloads, and consumers in the service build skill §4 / §8. **INTERNAL** events must **not** use Namastack outbox for cross-service dispatch; use in-process listeners (`AFTER_COMMIT`) per **`event-publisher`** checklist.

---

## Generic sequence (upstream → this service → downstream)

```text
UpstreamService --(HTTP POST + headers)--> ThisService EventController
       |                                          |
       |                                          ├─ CEF pipeline
       |                                          ├─ Transaction commits
       |                                          └─ Outbox / routing dispatches
       v                                          v
DownstreamSubscriber                    (Namastack + registry routes)
```

---

## Key principles

- **Pipeline order:** Authorization → Correlation → Ordering (if any) → Idempotency → Guards → Mutation → Emission — satisfied **across** filter, controller, and transactional processing service as documented above.
- **Idempotency before mutation** — duplicate `event_id` + partition → **success response**, no duplicate side effects.
- **Canonical cross-service events:** `ApplicationEventPublisher` + **`EventSender`** + **`Outbox`** (or thin messaging-layer wrapper delegating to it) — see **`event-publisher`**.
- **Namastack type:** only **`io.namastack.outbox.Outbox`** performs `schedule`; optional **service-specific wrapper** in `infrastructure/messaging/` must delegate to it and stay on the `EventSender` code path only.
- **Return 200 for expected no-ops** when the OS says so (duplicate, guard no-op).
- **Concrete JSON samples** for each event type live in the **service-specific build skill**, not in this generic file.

---

## Verification Checklist

> For every item: open the named class/file and confirm the exact annotation, method call, or YAML key is present. Do not assume from context.

**CEF Pipeline Implementation**
- [BLOCKER] **CEF pipeline — all 7 stages present**: confirm the **end-to-end** path for each inbound event implements: (1) Authorization, (2) Correlation (MDC — may be **filter/interceptor**), (3) Ordering if required by OS (or documented no-op), (4) `processed_events` idempotency, (5) guards, (6) state mutation, (7) emission. Trace **controller → `InboundEventProcessingService` (or equivalent) → `EventSender`**. Stages need not all appear as code inside the controller method; missing a stage anywhere in the documented chain is a blocker.
- [BLOCKER] **Idempotency — duplicate silently ignored**: open the idempotency check code. Confirm that when an `event_id` already exists in `processed_events`, the handler returns a success response (e.g. HTTP 200) without re-processing. Throwing an error on duplicate is wrong.
- [BLOCKER] **Aggregate + outbox in same transaction**: open the service method called from the event handler. Confirm it is `@Transactional` and that both `repository.save(aggregate)` and the `ApplicationEventPublisher.publishEvent(...)` call (which triggers `EventSender`) happen within that single method. Any split across two separate transactions is a blocker.

**Event Handler Structure**
- [ ] **Authorization on event endpoints**: open every `@PostMapping` event handler. Confirm each has `@CheckPermission(action="...", resource="...")` annotation unless explicitly documented as public.
- [ ] **Event payload validation**: grep all event handler methods for `@Valid` on `@RequestBody` parameters. Confirm every inbound event payload is validated.
- [ ] **Correlation ID in MDC**: open `InboundEventFilter` or equivalent filter. Confirm it reads `X-Causation-Event-Id` and `X-Source-Service` headers and puts both into MDC before request proceeds.

**Event Processing**
- [ ] **`processed_events.partition_key`**: confirm strategy is defined in the OS / service build skill per inbound event type; it **need not** equal the outbox partition key (`events` skill). Using a key that breaks idempotency (wrong scope) is a blocker.
- [ ] **Guards called before state mutation**: open event processing services. Confirm guard functions are called before any `repository.save()` or state field assignments.
- [ ] **Event emission after mutation**: confirm outbound events are emitted after successful state changes, not before.

**INTERNAL Events**
- [ ] **INTERNAL audit events — not through outbox**: grep all classes that emit `INTERNAL` events. Confirm they use `@TransactionalEventListener(AFTER_COMMIT)` or a direct service call — never Namastack `outbox.schedule(...)`. Routing INTERNAL events through the outbox is a blocker.

**Event Contracts**
- [ ] **Outbound event contracts documented**: confirm a comment block or companion doc exists for each emitted event naming: the event type string, the payload schema fields, and the partition key format.

---

*Events skill (generic). Pair with `event-publisher`, `routing-regisgtry`, `headers`, `auth`, and the service's own build skill.*
