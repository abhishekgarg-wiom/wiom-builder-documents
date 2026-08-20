---
name: aws-scheduling
description: Use this skill when implementing time-based or delay-based task execution in a WIOM microservice using AWS EventBridge Scheduler. Covers schedule creation, internal API exposure, Bearer token auth, idempotency, async execution, and cancellation.
version: 1.1.0
---

## CRITICAL RULES — Read Before Generating

1. **Task endpoints MUST return `202 Accepted` immediately and execute async** — EventBridge has a 30-second timeout. Any synchronous execution that takes longer causes EventBridge to retry, creating duplicate executions.
2. **Idempotency check (`processed_events`) is mandatory in every batch/task handler** — EventBridge retries on `5xx` responses. Without idempotency the task runs multiple times.
3. **Bearer token must come from AWS Parameter Store** — never hardcode in source code or YAML. `${AWS_SCHEDULER_BEARER_TOKEN:}` in YAML, fetched via `spring-cloud-aws-starter-parameter-store`.
4. **`ActionAfterCompletion.DELETE` is required for delay-based (one-time) tasks** — without it, fired schedules accumulate indefinitely in EventBridge and the schedule namespace fills up.
5. **Do NOT name the AWS wrapper class `TaskScheduler`** — this name conflicts with Spring's `org.springframework.scheduling.TaskScheduler` bean auto-configured by `@EnableScheduling`. Use `EventBridgeTaskScheduler`.

# Skill: AWS Scheduling (EventBridge Scheduler)

## When to use this skill

**Load this skill ONLY if the service meets at least one of the following conditions:**

| Condition | Example |
|-----------|---------|
| Service must execute a task after a fixed delay | FPV investigation timer (P08 = 14 days) |
| Service must execute a task on a recurring cron schedule | Daily batch settlement, cycle closure |
| Service must cancel a pending task before it fires | Appeal submitted before P163 expires |
| Service exposes `/internal/task/` endpoints called by EventBridge for delay-based tasks | FPV investigation, posture visibility |
| Service exposes `/internal/batch/` endpoints called by EventBridge for recurring jobs | Settlement batch, cycle closure |

**Do NOT load this skill if:**
- The task is a domain event sent to another service — use **Namastack** for that
- The scheduling is handled by a different service — only load in the owning service

**Do NOT use EventBridge for inter-service domain events — use Namastack (routing registry) for that.**

---

## Architecture

### Recurring Batch (cron-based)

```
Ops/Config
    │ scheduleRecurring("settlement-batch", "0 2 * * ? *")
    ▼
EventBridge Scheduler (recurring rule)
    │ fires daily at 02:00 UTC
    ▼
API Destination ──► POST /internal/batch/settlement   ← recurring jobs
                          │
                    @CheckPermission
                    check processed_events
                    return 202 Accepted
                          │
                    run job async
```

---

### Delay-based Task (full round-trip)

```
STEP 1 — Schedule delay (inside service layer, no API)
─────────────────────────────────────────────────────
Business event occurs (e.g. state transition, domain event received)
    │
    ▼
Service Layer (e.g. EnforcementService.onFpvFlagged())
    │ taskScheduler.scheduleDelayed("fpv-investigation", cspId, now + P08, payload)
    │
    ▼
TaskScheduler.scheduleDelayed()
    │
    ▼
EventBridge Scheduler ──── one-time schedule created
                            name: fpv-investigation-{cspId}
                            fires at: now + P08 (14 days)
                            ActionAfterCompletion: DELETE


STEP 2 — Timer fires (at fireAt)
─────────────────────────────────────────────────────
EventBridge Scheduler
    │ fires at scheduled time
    ▼
API Destination + Connection
    │ Authorization: Bearer <token> (injected by Connection)
    ▼
POST /internal/task/{taskName}   ← delay-based tasks use /task/
    │
    @CheckPermission (csp-auth-service)
    │
    check processed_events (correlationId = EventBridge execution ID)
    │ duplicate? → return 200, skip
    │ new?       → save to processed_events
    │
    return 202 Accepted   ◄── must be within 30s
    │
    TaskExecutor.execute() ── job runs async
    │
    ▼
    Task executes
    │
    EventBridge schedule auto-deleted (ActionAfterCompletion.DELETE)


STEP 3 — Cancel (inside service layer, no API)
─────────────────────────────────────────────────────
Business event occurs (e.g. appeal submitted, determination received)
    │
    ▼
Service Layer (e.g. EnforcementService.onAppealSubmitted())
    │ taskScheduler.cancel("fpv-appeal-deadline", cspId)
    │
    ▼
EventBridge schedule deleted ── task will NOT fire
```

---

## 1. Dependency

Add to `pom.xml` (version resolved from `spring-cloud-aws-dependencies` BOM):

```xml
<dependency>
    <groupId>io.awspring.cloud</groupId>
    <artifactId>spring-cloud-aws-starter-parameter-store</artifactId>
</dependency>
<dependency>
    <groupId>software.amazon.awssdk</groupId>
    <artifactId>scheduler</artifactId>
    <version>${awssdk.version}</version>  <!-- not managed by Spring Boot BOM — must pin explicitly -->
</dependency>
```

---

## 2. EventBridge Connection (Bearer Token)

The **Connection** resource stores the Bearer token and injects it as the `Authorization` header on every call. Token is sourced from AWS Parameter Store — never hardcoded.

Authorization on `/internal/batch/` endpoints follows the **`auth` skill** — use `@CheckPermission` as with all other WIOM endpoints. Do not re-implement auth logic here.

```hcl
resource "aws_cloudwatch_event_connection" "wiom_scheduler" {
  name               = "wiom-scheduler-connection-${var.environment}"
  authorization_type = "API_KEY"

  auth_parameters {
    api_key {
      key   = "Authorization"
      value = "Bearer ${data.aws_ssm_parameter.scheduler_token.value}"
    }
  }
}

resource "aws_scheduler_schedule_group" "wiom" {
  name = "wiom-${var.environment}"
}
```

---

## 3. Configuration

```yaml
aws:
  scheduler:
    role-arn: ${AWS_SCHEDULER_ROLE_ARN}
    api-destination-arn: ${AWS_SCHEDULER_API_DESTINATION_ARN}
    bearer-token: ${AWS_SCHEDULER_BEARER_TOKEN}   # loaded from Parameter Store
    schedule-group: wiom-${spring.profiles.active}
```

Bind via `@ConfigurationProperties`:

```java
@ConfigurationProperties(prefix = "aws.scheduler")
public record SchedulerProperties(
    String roleArn,
    String apiDestinationArn,
    String bearerToken,
    String scheduleGroup
) {}
```

---

## 4. Scheduling a Delay from the Service Layer

Delayed tasks are scheduled **programmatically inside the service layer** when a business event occurs — no API endpoint required.

```java
@Service
@RequiredArgsConstructor
public class EnforcementService {

    private final TaskScheduler taskScheduler;
    private final EnforcementParameters params;
    private final Clock clock;

    // Called when FPV is flagged — start P08 investigation timer
    public void onFpvFlagged(String cspId, String correlationId) {
        Instant fireAt = clock.instant().plus(params.fpvInvestigationWindowDays(), ChronoUnit.DAYS);

        taskScheduler.scheduleDelayed(
            "fpv-investigation",
            cspId,
            fireAt,
            Map.of("csp_id", cspId, "correlation_id", correlationId, "triggered_by", "FPV_FLAGGED")
        );
    }

    // Called when appeal is submitted — cancel P163 deadline before it fires
    public void onAppealSubmitted(String cspId) {
        taskScheduler.cancel("fpv-appeal-deadline", cspId);
    }
}
```

**Rules:**
- Always call `scheduleDelayed()` inside a `@Transactional` service method — schedule creation is a side effect of a state transition
- Always call `cancel()` when the triggering condition resolves before the timer fires
- Use `clock.instant()` — never `Instant.now()` directly (testability)
- Delay values come from `@ConfigurationProperties` (e.g. `params.fpvInvestigationWindowDays()`) — never hardcoded

---

## 5. Creating a Schedule (TaskScheduler)

```java
@Service
@RequiredArgsConstructor
public class TaskScheduler {

    private final SchedulerClient schedulerClient;
    private final SchedulerProperties props;
    private final ObjectMapper objectMapper;

    // One-time: fires once at fireAt then auto-deletes
    public void scheduleDelayed(String taskName, String correlationId,
                                Instant fireAt, Object payload) {
        schedulerClient.createSchedule(CreateScheduleRequest.builder()
            .name(taskName + "-" + correlationId)       // unique per task instance
            .groupName(props.scheduleGroup())
            .scheduleExpression("at(" + fireAt.toString().replace("Z", "") + ")")
            .flexibleTimeWindow(FlexibleTimeWindow.builder()
                .mode(FlexibleTimeWindowMode.OFF)
                .build())
            .target(Target.builder()
                .arn(props.apiDestinationArn())
                .roleArn(props.roleArn())
                .input(objectMapper.writeValueAsString(payload))
                .build())
            .actionAfterCompletion(ActionAfterCompletion.DELETE)  // auto-cleanup
            .build());
    }

    // Recurring: fires on cron expression, persists indefinitely
    public void scheduleRecurring(String taskName, String cronExpression, Object payload) {
        schedulerClient.createSchedule(CreateScheduleRequest.builder()
            .name(taskName)
            .groupName(props.scheduleGroup())
            .scheduleExpression("cron(" + cronExpression + ")")
            .flexibleTimeWindow(FlexibleTimeWindow.builder()
                .mode(FlexibleTimeWindowMode.OFF)
                .build())
            .target(Target.builder()
                .arn(props.apiDestinationArn())
                .roleArn(props.roleArn())
                .input(objectMapper.writeValueAsString(payload))
                .build())
            .actionAfterCompletion(ActionAfterCompletion.NONE)
            .build());
    }

    // Cancel before it fires (e.g. appeal submitted before P163 expires)
    public void cancel(String taskName, String correlationId) {
        schedulerClient.deleteSchedule(DeleteScheduleRequest.builder()
            .name(taskName + "-" + correlationId)
            .groupName(props.scheduleGroup())
            .build());
    }
}
```

---

## 6. Exposing the Task API (EventBridge calls this — delay-based)

Delay-based tasks are invoked by EventBridge under `/internal/task/`.

```java
@RestController
@RequestMapping("/internal/task")
@RequiredArgsConstructor
public class TaskTriggerController {

    private final TaskTriggerService taskTriggerService;

    @CheckPermission("task:execute")
    @PostMapping("/fpv-investigation")
    public ResponseEntity<Void> executeFpvInvestigation(
            @Valid @RequestBody TaskTriggerRequest request) {

        taskTriggerService.executeFpvInvestigation(request);
        return ResponseEntity.accepted().build();  // always 202 — never block
    }
}
```

## 7. Exposing the Batch API (EventBridge calls this — recurring)

Recurring batch jobs are invoked by EventBridge under `/internal/batch/`.

```java
@RestController
@RequestMapping("/internal/batch")
@RequiredArgsConstructor
public class BatchTriggerController {

    private final BatchTriggerService batchTriggerService;

    @CheckPermission("batch:trigger")
    @PostMapping("/settlement")
    public ResponseEntity<Void> triggerSettlement(
            @Valid @RequestBody BatchTriggerRequest request) {

        batchTriggerService.triggerSettlement(request);
        return ResponseEntity.accepted().build();  // always 202 — never block
    }
}
```

### Shared request contract (used by both `/task/` and `/batch/`)

```java
public record TaskTriggerRequest(
    @NotBlank String correlationId,   // EventBridge execution ID — used for idempotency
    @NotBlank String triggeredBy,     // "eventbridge"
    String entityId,                  // optional — task-specific context (e.g. cspId)
    Instant triggeredAt
) {}
```

### Path convention

| Path prefix | Trigger type | `ActionAfterCompletion` |
|------------|-------------|------------------------|
| `/internal/task/` | Delay-based (one-time) | `DELETE` — auto-cleanup |
| `/internal/batch/` | Recurring (cron) | `NONE` — persists |

---

## 7. Service Layer — Async Execution

**Critical:** EventBridge API Destination has a **30-second timeout**. The service must return `202 Accepted` immediately and execute the job asynchronously.

```java
@Service
@RequiredArgsConstructor
public class BatchTriggerService {

    private final ProcessedEventsRepository processedEventsRepo;
    private final SettlementBatchJob settlementBatchJob;
    private final TaskExecutor taskExecutor;

    @Transactional
    public void triggerSettlement(BatchTriggerRequest request) {
        // idempotency — EventBridge retries on 5xx, must be safe to receive twice
        if (processedEventsRepo.exists(request.correlationId())) {
            log.info("Duplicate batch trigger ignored correlationId={}", request.correlationId());
            return;
        }
        processedEventsRepo.save(request.correlationId(), "SETTLEMENT_BATCH");

        // submit async — do NOT block the HTTP thread
        taskExecutor.execute(() -> settlementBatchJob.run(request.correlationId()));
    }
}
```

---

## 8. Cancelling a Schedule

Cancel when the triggering condition resolves before the timer fires:

```java
// Example: P163 appeal window — cancel if appeal submitted before 168h expires
taskScheduler.cancel("fpv-appeal-deadline", cspId);
```

---

## 9. WIOM Timer Parameters → Schedule Mapping

| Parameter | Delay | Schedule name pattern | Cancel trigger |
|-----------|-------|-----------------------|----------------|
| P08 — FPV investigation | 14 days | `fpv-investigation-{cspId}` | EVS determination received |
| P15 — Posture visibility | 15 days | `posture-visibility-{cspId}` | N/A (one-way) |
| P162 — Evidence window | 72 hours | `fpv-evidence-{cspId}` | Evidence confirmed |
| P163 — Appeal window | 168 hours | `fpv-appeal-{cspId}` | Appeal submitted |

---

## 10. Test Cases

### Unit tests — Service layer scheduling

```java
@ExtendWith(MockitoExtension.class)
class EnforcementServiceTest {

    @Mock TaskScheduler taskScheduler;
    @Mock EnforcementParameters params;
    @Mock Clock clock;

    @InjectMocks EnforcementService enforcementService;

    @Test
    void onFpvFlagged_schedulesInvestigationTimer_withCorrectDelay() {
        Instant now = Instant.parse("2026-03-31T10:00:00Z");
        when(clock.instant()).thenReturn(now);
        when(params.fpvInvestigationWindowDays()).thenReturn(14);

        enforcementService.onFpvFlagged("csp-abc123", "corr-001");

        Instant expectedFireAt = now.plus(14, ChronoUnit.DAYS);
        verify(taskScheduler).scheduleDelayed(
            eq("fpv-investigation"),
            eq("csp-abc123"),
            eq(expectedFireAt),
            any()
        );
    }

    @Test
    void onAppealSubmitted_cancelsAppealDeadline() {
        enforcementService.onAppealSubmitted("csp-abc123");
        verify(taskScheduler).cancel("fpv-appeal-deadline", "csp-abc123");
    }

    @Test
    void onFpvFlagged_usesClockInstant_notInstantNow() {
        // Ensures testable clock is used — Instant.now() would be untestable
        Instant fixedNow = Instant.parse("2026-01-01T00:00:00Z");
        when(clock.instant()).thenReturn(fixedNow);
        when(params.fpvInvestigationWindowDays()).thenReturn(14);

        enforcementService.onFpvFlagged("csp-xyz", "corr-002");

        verify(taskScheduler).scheduleDelayed(
            any(), any(), eq(fixedNow.plus(14, ChronoUnit.DAYS)), any());
    }
}
```

### Unit tests — `BatchTriggerServiceTest`

```java
@ExtendWith(MockitoExtension.class)
class BatchTriggerServiceTest {

    @Mock ProcessedEventsRepository processedEventsRepo;
    @Mock SettlementBatchJob settlementBatchJob;
    @Mock TaskExecutor taskExecutor;

    @InjectMocks BatchTriggerService batchTriggerService;

    @Test
    void triggerSettlement_executesJob_whenNotDuplicate() {
        BatchTriggerRequest request = new BatchTriggerRequest(
            "corr-123", "eventbridge", "csp-abc123", Instant.now());
        when(processedEventsRepo.exists("corr-123")).thenReturn(false);

        batchTriggerService.triggerSettlement(request);

        verify(processedEventsRepo).save("corr-123", "SETTLEMENT_BATCH");
        verify(taskExecutor).execute(any());
    }

    @Test
    void triggerSettlement_ignored_whenDuplicate() {
        BatchTriggerRequest request = new BatchTriggerRequest(
            "corr-123", "eventbridge", "csp-abc123", Instant.now());
        when(processedEventsRepo.exists("corr-123")).thenReturn(true);

        batchTriggerService.triggerSettlement(request);

        verify(processedEventsRepo, never()).save(any(), any());
        verify(taskExecutor, never()).execute(any());
    }
}
```

### Integration tests — `BatchTriggerControllerIT`

```java
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@Testcontainers
class BatchTriggerControllerIT {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16");

    @Autowired TestRestTemplate restTemplate;

    @Test
    void batchTrigger_returns202_onFirstCall() {
        var request = Map.of(
            "correlation_id", "corr-123",
            "triggered_by", "eventbridge",
            "triggered_at", Instant.now().toString()
        );

        ResponseEntity<Void> response = restTemplate.postForEntity(
            "/internal/batch/settlement"  // recurring batch, request, Void.class);

        assertThat(response.getStatusCode()).isEqualTo(HttpStatus.ACCEPTED);
    }

    @Test
    void batchTrigger_idempotent_whenCalledTwice() {
        var request = Map.of(
            "correlation_id", "corr-dupe-456",
            "triggered_by", "eventbridge",
            "triggered_at", Instant.now().toString()
        );

        // first call — executes
        ResponseEntity<Void> first = restTemplate.postForEntity(
            "/internal/batch/settlement"  // recurring batch, request, Void.class);
        assertThat(first.getStatusCode()).isEqualTo(HttpStatus.ACCEPTED);

        // second call — silently ignored, same 202
        ResponseEntity<Void> second = restTemplate.postForEntity(
            "/internal/batch/settlement"  // recurring batch, request, Void.class);
        assertThat(second.getStatusCode()).isEqualTo(HttpStatus.ACCEPTED);
    }

    @Test
    void batchTrigger_returns400_whenCorrelationIdMissing() {
        var request = Map.of("triggered_by", "eventbridge");

        ResponseEntity<Map> response = restTemplate.postForEntity(
            "/internal/batch/settlement"  // recurring batch, request, Map.class);

        assertThat(response.getStatusCode()).isEqualTo(HttpStatus.BAD_REQUEST);
    }
}
```

### Test coverage requirements

| Scenario | Test type |
|---------|-----------|
| Correct `fireAt` computed from config parameter (e.g. P08) | Unit |
| `scheduleDelayed()` called on correct business event | Unit |
| `cancel()` called when condition resolves early | Unit |
| `clock.instant()` used — never `Instant.now()` | Unit |
| Idempotent batch trigger (duplicate `correlationId`) | Unit + Integration |
| `202 Accepted` returned immediately (non-blocking) | Integration |
| `400` on missing `correlationId` | Integration |
| `TaskScheduler` / `SchedulerClient` mocked in all tests — no real AWS calls | Both |

---

## 11. Anomalies — Agent must raise error if

- [BLOCKER] Batch trigger endpoint blocks (synchronous job execution) — must return `202 Accepted` and run async. EventBridge will retry a slow response, causing duplicate execution.
- [BLOCKER] No idempotency check (`processed_events`) in the batch trigger handler — EventBridge retries on failure and without idempotency the task executes multiple times.
- [BLOCKER] `ActionAfterCompletion` is missing on one-time delay-based schedules — stale schedules accumulate in EventBridge indefinitely.
- EventBridge Scheduler is used to send domain events between services — use **Namastack** for that.
- Bearer token is hardcoded in source — must come from AWS Parameter Store (injected via EventBridge Connection resource).
- Manual `@RequestHeader("Authorization")` validation in batch controllers — `@CheckPermission` handles this; do not duplicate it.
- Schedule name is not unique per task instance — concurrent schedules will collide.
- Delay-based task endpoint is not under `/internal/task/` — must use `/internal/task/{taskName}`.
- Recurring batch endpoint is not under `/internal/batch/` — must use `/internal/batch/{jobName}`.
- Delay-based task endpoint uses `/internal/batch/` path or vice versa — path must reflect trigger type.
- `cancel()` is not called when the triggering condition resolves early — orphaned schedules will fire incorrectly.
