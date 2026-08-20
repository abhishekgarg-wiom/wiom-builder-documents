---
name: config
description: Configure Spring Boot services with type-safe ConfigurationProperties, testable clock abstraction, Jackson snake_case serialization, and multi-environment YAML profiles
---

## CRITICAL RULES — Read Before Generating

1. **`jpa.hibernate.ddl-auto` must be `none`** — Flyway owns DDL. Using `validate` or `create` is a blocker that can corrupt or wipe the database schema.
2. **`cloud.aws.parameterstore.enabled: false` must be in `application-local.yml`** — without it, local startup attempts to connect to AWS and fails with a connection error.
3. **All tokens, passwords, API keys, and bearer tokens must use `${ENV_VAR:}` references** — never literal values in any YAML file. Literals in YAML committed to source control is a security blocker.
4. **`spring.jackson.time-zone: UTC` and `spring.jpa.properties.hibernate.jdbc.time_zone: UTC` must be in base `application.yml`** — missing either causes timezone-inconsistent timestamps in production.
5. **Business code must use `ClockService` for current time** — direct `Instant.now()`, `LocalDate.now()`, `LocalDateTime.now()` in `api/`, `application/`, or `domain/` is always a blocker.

# Config Skill

Use this skill when setting up configuration for Spring Boot services: parameter binding, time abstraction, JSON serialization, and multi-environment YAML.

## Parameter Configuration

```java
/**
 * Template for externalized business parameter configuration.
 *
 * This pattern demonstrates how to create type-safe, validated business
 * parameters that can be configured per environment and reloaded at runtime.
 */
@Component
@ConfigurationProperties(prefix = "business.parameters")
@Validated
public class BusinessParametersTemplate {

    /**
     * Example: Numeric threshold parameter with validation
     */
    @Min(1)
    @Max(100)
    private int thresholdValue = 5;

    /**
     * Example: Duration parameter with validation
     */
    @DurationMin(minutes = 1)
    @DurationMax(hours = 24)
    private Duration timeWindow = Duration.ofHours(2);

    /**
     * Example: Boolean feature flag
     */
    private boolean featureEnabled = false;

    /**
     * Example: String parameter with validation
     */
    @NotBlank
    @Pattern(regexp = "[A-Z_]+")
    private String operationMode = "STANDARD";

    /**
     * Example: List parameter
     */
    @NotEmpty
    private List<String> allowedValues = Arrays.asList("VALUE_1", "VALUE_2");

    /**
     * Example: Nested parameter object
     */
    @Valid
    private RetryConfiguration retry = new RetryConfiguration();

    // Getters and setters
    public int getThresholdValue() { return thresholdValue; }
    public void setThresholdValue(int thresholdValue) { this.thresholdValue = thresholdValue; }

    public Duration getTimeWindow() { return timeWindow; }
    public void setTimeWindow(Duration timeWindow) { this.timeWindow = timeWindow; }

    public boolean isFeatureEnabled() { return featureEnabled; }
    public void setFeatureEnabled(boolean featureEnabled) { this.featureEnabled = featureEnabled; }

    public String getOperationMode() { return operationMode; }
    public void setOperationMode(String operationMode) { this.operationMode = operationMode; }

    public List<String> getAllowedValues() { return allowedValues; }
    public void setAllowedValues(List<String> allowedValues) { this.allowedValues = allowedValues; }

    public RetryConfiguration getRetry() { return retry; }
    public void setRetry(RetryConfiguration retry) { this.retry = retry; }

    /**
     * Nested configuration class example
     */
    public static class RetryConfiguration {
        @Min(1)
        @Max(10)
        private int maxAttempts = 3;

        @DurationMin(milliseconds = 100)
        @DurationMax(seconds = 30)
        private Duration backoffDelay = Duration.ofSeconds(1);

        // Getters and setters
        public int getMaxAttempts() { return maxAttempts; }
        public void setMaxAttempts(int maxAttempts) { this.maxAttempts = maxAttempts; }

        public Duration getBackoffDelay() { return backoffDelay; }
        public void setBackoffDelay(Duration backoffDelay) { this.backoffDelay = backoffDelay; }
    }

    /**
     * Configuration validation method (optional)
     */
    @PostConstruct
    public void validateConfiguration() {
        if (thresholdValue > 50 && !featureEnabled) {
            throw new IllegalStateException("High threshold requires feature to be enabled");
        }
    }
}
```

## Testable Clock Abstraction

```java
/**
 * Testable Clock Abstraction Pattern
 *
 * This pattern provides a time abstraction that can be overridden in tests,
 * enabling deterministic testing of time-dependent business logic.
 */
public interface ClockService {
    Instant now();
    LocalDateTime nowLocalDateTime();
    ZonedDateTime nowZonedDateTime();
    ZonedDateTime nowZonedDateTime(ZoneId zoneId);
}

/**
 * Production implementation using system clock
 */
@Component
@Primary
@Profile("!test")
public class SystemClockService implements ClockService {

    private final Clock clock;

    public SystemClockService() {
        this.clock = Clock.systemUTC();
    }

    public SystemClockService(Clock clock) {
        this.clock = clock;
    }

    @Override
    public Instant now() {
        return Instant.now(clock);
    }

    @Override
    public LocalDateTime nowLocalDateTime() {
        return LocalDateTime.now(clock);
    }

    @Override
    public ZonedDateTime nowZonedDateTime() {
        return ZonedDateTime.now(clock);
    }

    @Override
    public ZonedDateTime nowZonedDateTime(ZoneId zoneId) {
        return ZonedDateTime.now(clock.withZone(zoneId));
    }
}

/**
 * Test implementation with controllable time
 */
@Component
@Profile("test")
public class OverridableClockService implements ClockService {

    private volatile Clock clock = Clock.systemUTC();

    @Override
    public Instant now() {
        return Instant.now(clock);
    }

    @Override
    public LocalDateTime nowLocalDateTime() {
        return LocalDateTime.now(clock);
    }

    @Override
    public ZonedDateTime nowZonedDateTime() {
        return ZonedDateTime.now(clock);
    }

    @Override
    public ZonedDateTime nowZonedDateTime(ZoneId zoneId) {
        return ZonedDateTime.now(clock.withZone(zoneId));
    }

    // Test control methods
    public void setFixedTime(Instant fixedTime) {
        this.clock = Clock.fixed(fixedTime, ZoneOffset.UTC);
    }

    public void setFixedTime(String isoDateTime) {
        setFixedTime(Instant.parse(isoDateTime));
    }

    public void advanceBy(Duration duration) {
        Instant currentTime = now();
        setFixedTime(currentTime.plus(duration));
    }

    public void reset() {
        this.clock = Clock.systemUTC();
    }
}

/**
 * Example usage in business logic
 */
@Service
public class TimeDependentService {

    private final ClockService clockService;

    public TimeDependentService(ClockService clockService) {
        this.clockService = clockService;
    }

    public boolean isBusinessHour() {
        LocalDateTime now = clockService.nowLocalDateTime();
        int hour = now.getHour();
        return hour >= 9 && hour < 17; // 9 AM to 5 PM
    }

    public boolean hasExpired(Instant createdAt, Duration validFor) {
        Instant now = clockService.now();
        return now.isAfter(createdAt.plus(validFor));
    }
}

/**
 * Example test usage
 */
@ExtendWith(MockitoExtension.class)
class TimeDependentServiceTest {

    @Mock
    private OverridableClockService clockService;

    private TimeDependentService service;

    @BeforeEach
    void setUp() {
        service = new TimeDependentService(clockService);
    }

    @Test
    void testBusinessHourDetection() {
        // Set fixed time to 2 PM
        clockService.setFixedTime("2023-12-01T14:00:00Z");

        assertTrue(service.isBusinessHour());

        // Advance to 6 PM
        clockService.setFixedTime("2023-12-01T18:00:00Z");

        assertFalse(service.isBusinessHour());
    }

    @Test
    void testExpirationLogic() {
        Instant baseTime = Instant.parse("2023-12-01T10:00:00Z");
        clockService.setFixedTime(baseTime);

        // Test not expired
        assertFalse(service.hasExpired(baseTime, Duration.ofHours(1)));

        // Advance time and test expired
        clockService.advanceBy(Duration.ofHours(2));
        assertTrue(service.hasExpired(baseTime, Duration.ofHours(1)));
    }
}
```

## JSON Serialization

```java
/**
 * JSON Serialization Configuration Template
 *
 * This template demonstrates best practices for configuring Jackson
 * serialization in Spring Boot applications, including snake_case
 * conversion, time handling, and custom serializers.
 */
@Configuration
public class JsonSerializationTemplate {

    /**
     * Main Jackson ObjectMapper configuration
     */
    @Bean
    @Primary
    public ObjectMapper objectMapper() {
        ObjectMapper mapper = new ObjectMapper();

        // Register modules
        mapper.registerModule(new JavaTimeModule());
        mapper.registerModule(new Jdk8Module());

        // Property naming strategy (snake_case)
        mapper.setPropertyNamingStrategy(PropertyNamingStrategies.SNAKE_CASE);

        // Serialization features
        mapper.configure(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS, false);
        mapper.configure(SerializationFeature.WRITE_DURATIONS_AS_TIMESTAMPS, false);
        mapper.configure(SerializationFeature.FAIL_ON_EMPTY_BEANS, false);

        // Deserialization features
        mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
        mapper.configure(DeserializationFeature.ACCEPT_SINGLE_VALUE_AS_ARRAY, true);
        mapper.configure(DeserializationFeature.READ_UNKNOWN_ENUM_VALUES_AS_NULL, true);

        // JSON parser features
        mapper.configure(JsonParser.Feature.ALLOW_COMMENTS, true);
        mapper.configure(JsonParser.Feature.ALLOW_YAML_COMMENTS, true);

        // Custom serializers/deserializers
        SimpleModule customModule = new SimpleModule();
        customModule.addSerializer(UUID.class, new UUIDSerializer());
        customModule.addDeserializer(UUID.class, new UUIDDeserializer());
        mapper.registerModule(customModule);

        return mapper;
    }

    /**
     * Alternative ObjectMapper for external API calls with different conventions
     */
    @Bean
    @Qualifier("externalApiMapper")
    public ObjectMapper externalApiObjectMapper() {
        ObjectMapper mapper = new ObjectMapper();

        // Register modules
        mapper.registerModule(new JavaTimeModule());

        // Use camelCase for external APIs
        mapper.setPropertyNamingStrategy(PropertyNamingStrategies.LOWER_CAMEL_CASE);

        // Strict deserialization for external APIs
        mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, true);
        mapper.configure(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS, false);

        return mapper;
    }

    /**
     * Custom UUID serializer for consistent formatting
     */
    public static class UUIDSerializer extends JsonSerializer<UUID> {
        @Override
        public void serialize(UUID value, JsonGenerator gen, SerializerProvider serializers)
                throws IOException {
            if (value == null) {
                gen.writeNull();
            } else {
                gen.writeString(value.toString().toLowerCase());
            }
        }
    }

    /**
     * Custom UUID deserializer with validation
     */
    public static class UUIDDeserializer extends JsonDeserializer<UUID> {
        @Override
        public UUID deserialize(JsonParser p, DeserializationContext ctxt) throws IOException {
            String value = p.getValueAsString();
            if (value == null || value.trim().isEmpty()) {
                return null;
            }

            try {
                return UUID.fromString(value.trim().toLowerCase());
            } catch (IllegalArgumentException e) {
                throw new JsonParseException(p, "Invalid UUID format: " + value, e);
            }
        }
    }

    /**
     * Custom serializer for Instant with ISO-8601 format
     */
    public static class InstantSerializer extends JsonSerializer<Instant> {
        @Override
        public void serialize(Instant value, JsonGenerator gen, SerializerProvider serializers)
                throws IOException {
            if (value == null) {
                gen.writeNull();
            } else {
                gen.writeString(value.toString());
            }
        }
    }

    /**
     * Example domain object with JSON annotations
     */
    public static class ExampleDomainObject {

        @JsonProperty("object_id")
        private UUID objectId;

        @JsonProperty("created_at")
        @JsonFormat(shape = JsonFormat.Shape.STRING)
        private Instant createdAt;

        @JsonProperty("status")
        @JsonSerialize(using = EnumSerializer.class)
        private Status status;

        @JsonProperty("metadata")
        @JsonInclude(JsonInclude.Include.NON_EMPTY)
        private Map<String, Object> metadata;

        public enum Status {
            @JsonProperty("active")
            ACTIVE,

            @JsonProperty("suspended")
            SUSPENDED,

            @JsonProperty("terminated")
            TERMINATED
        }
    }

    /**
     * Custom enum serializer for consistent string values
     */
    public static class EnumSerializer extends JsonSerializer<Enum<?>> {
        @Override
        public void serialize(Enum<?> value, JsonGenerator gen, SerializerProvider serializers)
                throws IOException {
            if (value == null) {
                gen.writeNull();
            } else {
                gen.writeString(value.name().toLowerCase());
            }
        }
    }

    /**
     * Custom deserializer with validation
     */
    public static class ValidatedDeserializer<T> extends JsonDeserializer<T> {
        private final Class<T> targetClass;
        private final Validator validator;

        public ValidatedDeserializer(Class<T> targetClass, Validator validator) {
            this.targetClass = targetClass;
            this.validator = validator;
        }

        @Override
        public T deserialize(JsonParser p, DeserializationContext ctxt) throws IOException {
            ObjectMapper mapper = (ObjectMapper) p.getCodec();
            T object = mapper.readValue(p, targetClass);

            Set<ConstraintViolation<T>> violations = validator.validate(object);
            if (!violations.isEmpty()) {
                StringBuilder sb = new StringBuilder("Validation errors: ");
                for (ConstraintViolation<T> violation : violations) {
                    sb.append(violation.getPropertyPath()).append(" ").append(violation.getMessage()).append("; ");
                }
                throw new JsonParseException(p, sb.toString());
            }

            return object;
        }
    }
}
```

## UTC — JVM, Jackson, and Hibernate JDBC

All WIOM services treat time in **UTC** end-to-end. This aligns JVM defaults, JSON serialization, JDBC binding to PostgreSQL `TIMESTAMPTZ`, and the **`database`** skill (audit timestamps owned by the DB).

| Layer | Requirement |
|-------|-------------|
| **JVM** | The process **must** run with `-Duser.timezone=UTC` on the Java command line. The **`architecture`** skill Dockerfile `ENTRYPOINT` template includes this flag — generated `Dockerfile`s must not omit it. |
| **Jackson** | Base `application.yml` **must** set `spring.jackson.time-zone: UTC` so date/time types that respect the Jackson time zone serialize consistently in UTC. Types such as `Instant` are already UTC-semantic; this property still prevents accidental drift for other temporal types. |
| **Hibernate JDBC** | Base `application.yml` **must** set `spring.jpa.properties.hibernate.jdbc.time_zone: UTC` so values written/read via JDBC align with UTC and with DB-managed `TIMESTAMPTZ` columns. |

**Clock for business logic:** Use **`ClockService`** with `Clock.systemUTC()` for domain “current time” (see **Testable Clock Abstraction** below). Do not use entity `createdAt`/`updatedAt` for business rules — those are audit columns refreshed only by the database.

## Multi-Environment YAML Configuration

```yaml
# application.yml - Base configuration shared across all environments

spring:
  application:
    name: ${SERVICE_NAME:my-service}

  jackson:
    time-zone: UTC

  datasource:
    driver-class-name: org.postgresql.Driver
    hikari:
      maximum-pool-size: ${DB_POOL_SIZE:10}
      minimum-idle: 2

  jpa:
    hibernate:
      ddl-auto: validate
    properties:
      hibernate:
        dialect: org.hibernate.dialect.PostgreSQLDialect
        jdbc:
          batch_size: 20
          time_zone: UTC

  flyway:
    enabled: true
    locations: classpath:db/migration
    baseline-on-migrate: true

business:
  parameters:
    threshold-value: ${THRESHOLD_VALUE:5}
    time-window: ${TIME_WINDOW:PT2H}
    feature-enabled: ${FEATURE_ENABLED:false}
    operation-mode: ${OPERATION_MODE:STANDARD}
    retry:
      max-attempts: ${RETRY_MAX_ATTEMPTS:3}
      backoff-delay: ${RETRY_BACKOFF:PT1S}

logging:
  level:
    com.example: ${LOG_LEVEL:INFO}
    org.springframework.web: WARN

management:
  endpoints:
    web:
      exposure:
        include: health,metrics,info
  endpoint:
    health:
      show-details: ${HEALTH_DETAILS:when_authorized}

---
# application-local.yml - Local development

spring:
  config:
    activate:
      on-profile: local

  datasource:
    url: jdbc:postgresql://localhost:5432/myservice_local
    username: ${DB_USER:developer}
    password: ${DB_PASSWORD:dev_password}

  jpa:
    show-sql: true
    properties:
      hibernate:
        format_sql: true

business:
  parameters:
    threshold-value: 2  # Lower threshold for easier testing
    feature-enabled: true

logging:
  level:
    com.example: DEBUG
    org.hibernate.SQL: DEBUG

management:
  endpoint:
    health:
      show-details: always

---
# application-dev.yml - Development environment

spring:
  config:
    activate:
      on-profile: dev

  datasource:
    url: jdbc:postgresql://${DB_HOST:dev-db.example.com}:5432/${DB_NAME:myservice_dev}
    username: ${DB_USER}
    password: ${DB_PASSWORD}
    hikari:
      maximum-pool-size: 5

business:
  parameters:
    threshold-value: 3
    feature-enabled: true

logging:
  level:
    com.example: DEBUG

---
# application-staging.yml - Staging (production-like)

spring:
  config:
    activate:
      on-profile: staging

  datasource:
    url: jdbc:postgresql://${DB_HOST}:5432/${DB_NAME}
    username: ${DB_USER}
    password: ${DB_PASSWORD}
    hikari:
      maximum-pool-size: 8

business:
  parameters:
    threshold-value: 4
    feature-enabled: true

logging:
  level:
    com.example: INFO

---
# application-prod.yml - Production environment

spring:
  config:
    activate:
      on-profile: prod

  datasource:
    url: jdbc:postgresql://${DB_HOST}:5432/${DB_NAME}
    username: ${DB_USER}
    password: ${DB_PASSWORD}
    hikari:
      maximum-pool-size: 15
      minimum-idle: 5

business:
  parameters:
    threshold-value: 5
    time-window: PT4H
    feature-enabled: false
    retry:
      max-attempts: 5

logging:
  level:
    com.example: WARN
    org.springframework: WARN

management:
  endpoint:
    health:
      show-details: never
```

## Parameter Classification (Enforcement Service Reference)

### Owned Parameters (Enforcement OS)

| Parameter | Key | Default | Purpose |
|-----------|-----|---------|---------|
| P06 | `eo-pattern-freq-threshold` | 5 | NON_COMPLIANT windows for PATTERN_WATCH → RESTRICTED |
| P07 | `eo-pattern-eval-window` | 5 | Additional windows before PRE_EXIT |
| P08 | `eo-fpv-investigation-window-days` | 14 | FPV investigation timeout (auto-suspension) |
| P15 | `eo-visibility-delay-days` | 7 | **Constitutional** — performance consequence visibility delay |
| P162 | `enf-fpv-evidence-window-hours` | 72 | Evidence collection window |
| P163 | `enf-fpv-appeal-window-hours` | 168 | FPV appeal submission window |

### External-Read Parameters (Other OSes)

| Parameter | Owner | Purpose |
|-----------|-------|---------|
| P101 | CI OS | AT_RISK persistence cycles for CI trigger (constraint: P101 <= P06) |
| P108 | CI OS | Relapse detection window |
| P110 | Shared | Evaluation cycle closure timeout for ops alerting |

### Architectural Constants

| Constant | Value | Purpose |
|----------|-------|---------|
| E01 | 1 (fixed) | PATTERN_WATCH enters on first AT_RISK signal |
| E05 | Boolean (env-specific) | FPV auto-escalation to SUSPENDED after P08 |
| E07 | AUTO_CLEAR | QUAL_STATE_COMPLIANT always clears to CLEAR (no probation) |

### Threshold Calculations

**PATTERN_WATCH → RESTRICTED**: `consecutive_non_compliant_windows >= P06`

**RESTRICTED → PRE_EXIT**: `consecutive_non_compliant_windows >= (P06 + P07)` AND `ci_exit_recommended = true`

**P101 <= P06 constraint** (CiConstraintValidator):
```java
@ConfigurationProperties("enforcement.parameters")
@Validated
public class EnforcementParameters {

    @Constraint(validatedBy = CiConstraintValidator.class)
    @interface CiExhaustionConstraint {
        String message() default "P101 must be <= P06 (CI exhaustion before exit)";
    }
}

public class CiConstraintValidator implements ConstraintValidator<CiExhaustionConstraint, CiConstraint> {
    @Override
    public boolean isValid(CiConstraint constraint, ConstraintValidatorContext context) {
        return constraint.getP101() <= constraint.getP06();
    }
}
```

**Constitutional parameter protection** — P15 cannot be modified:
```java
public class ConstitutionalParameterValidator {
    public void validateP15(int visibilityDelayDays) {
        if (visibilityDelayDays != 7) {
            throw new ConstitutionalViolationException(
                "P15 (EO_VISIBILITY_DELAY_DAYS) is constitutional and cannot be modified"
            );
        }
    }
}
```

### Environment-Specific Parameter Values

| Parameter | Development | Staging | Production |
|-----------|-------------|---------|------------|
| P06 | 2 | 3 | 5 |
| P07 | 2 | 3 | 5 |
| P08 | 1 day | 3 days | 14 days |
| P15 | 7 days | 7 days | 7 days (constitutional) |
| P162 | 24h | 48h | 72h |
| P163 | 24h | 72h | 168h |
| E05 (auto-escalation) | false | true | true |

## Mandatory application.yml Blocks (Codegen Checklist)

When generating `application.yml` for any WIOM microservice, the following blocks **must** be present. Omitting any block is a codegen defect.

### 1. Namastack Outbox (if `namastack-outbox-starter-jdbc` in pom.xml)

```yaml
namastack:
  outbox:
    poll-interval: ${payment.parameters.outbox.poll-interval-ms:2000}
    batch-size: ${payment.parameters.outbox.batch-size:10}
    retry:
      policy: exponential
      max-retries: ${payment.parameters.outbox.max-retries:5}
      exponential:
        initial-delay: ${payment.parameters.outbox.initial-delay-ms:1000}
        max-delay: ${payment.parameters.outbox.max-delay-ms:60000}
        multiplier: ${payment.parameters.outbox.multiplier:2.0}
```

- Poll interval, batch size, and retry config **must** be externalized via `${...}` with sensible defaults.
- Always mirror these defaults in a service-specific `payment.parameters.outbox` (or `{service}.parameters.outbox`) block so they can be overridden per environment.

### 2. Registry Service — Producers & Subscriptions

```yaml
registry-service:
  url: ${ROUTING_REGISTRY_SERVICE_URL:http://localhost:8082}
  dispatch-token: ${DISPATCH_BEARER_TOKEN:}
  producers:
    - eventType: SomeEmittedEvent
      schemaVersion: "1.0"
  subscriptions:
    - eventType: SomeConsumedEvent
      url: ${SELF_URL:http://service:8080}/events/some-consumed
      method: POST
```

- **producers**: one entry per emitted event type from the PRD `events[direction=emitted]` (exclude `INTERNAL` events — they do not go through routing).
- **subscriptions**: one entry per consumed event type from the PRD `events[direction=consumed]`. URL is `${SELF_URL}` + the kebab-case event endpoint path.
- `dispatch-token` is always `${DISPATCH_BEARER_TOKEN:}` — never hardcoded.

### 3. JWT Identity Claims (if service reads identity from JWT)

```yaml
{service}:
  app:
    identity:
      wallet-id-claim: ${JWT_WALLET_ID_CLAIM:walletId}
      csp-id-claim: ${JWT_CSP_ID_CLAIM:cspId}
      role-claim: ${JWT_ROLE_CLAIM:role}
```

- Claim names must be externalized — never hardcoded strings in Java code.
- Bind to `@ConfigurationProperties` and inject via the identity accessor class.

### 4. Optimistic Lock Retry Config

```yaml
{service}:
  parameters:
    optimistic-lock-max-retries: ${OPTIMISTIC_LOCK_MAX_RETRIES:3}
    optimistic-lock-backoff-initial: ${OPTIMISTIC_LOCK_BACKOFF_INITIAL:PT0.1S}
    optimistic-lock-backoff-max: ${OPTIMISTIC_LOCK_BACKOFF_MAX:PT5S}
    optimistic-lock-backoff-multiplier: ${OPTIMISTIC_LOCK_BACKOFF_MULTIPLIER:2.0}
```

- These values drive the retry loop around `ObjectOptimisticLockingFailureException`.
- All four properties are mandatory when any aggregate uses `@Version`.

### 5. AWS Scheduler (if `aws-scheduling` skill applies)

```yaml
aws:
  scheduler:
    role-arn: ${AWS_SCHEDULER_ROLE_ARN:arn:aws:iam::000000000000:role/{service}-scheduler-role}
    api-destination-arn: ${AWS_SCHEDULER_API_DESTINATION_ARN:...}
    bearer-token: ${AWS_SCHEDULER_BEARER_TOKEN:}
    schedule-group: ${AWS_SCHEDULER_GROUP:wiom-local}
```

- Bearer token is `${...}` — never hardcoded.
- `schedule-group` isolates schedules per environment.

### 6. Springdoc / OpenAPI

```yaml
springdoc:
  api-docs:
    path: /api-docs
  swagger-ui:
    path: /swagger-ui.html
```

### 7. Actuator — Prometheus Exposure

```yaml
management:
  endpoints:
    web:
      exposure:
        include: health,metrics,info,prometheus
  endpoint:
    health:
      show-details: ${HEALTH_DETAILS:when_authorized}
```

- `prometheus` must be in the include list for Datadog/Prometheus scraping.
- `show-details` defaults to `when_authorized` (not `always`) outside local.

### 8. Auth Permit — Local Defaults

```yaml
auth:
  permit:
    url: ${PERMIT_PDP_URL:http://localhost:7766}
    api-key: ${PERMIT_API_KEY:}
```

- Both must have `${...}` with fallback defaults so local startup works without env vars.

### 9. Datasource — Parameterized Pattern

```yaml
spring:
  datasource:
    url: jdbc:postgresql://${DB_HOST:localhost}:${DB_PORT:5432}/${DB_NAME:csp_{service}}
    hikari:
      maximum-pool-size: ${DB_POOL_SIZE:10}
      minimum-idle: 2
      connection-timeout: 30000
      idle-timeout: 600000
      max-lifetime: 1800000
```

- URL uses `${DB_HOST}`, `${DB_PORT}`, `${DB_NAME}` — never a monolithic `${POSTGRES_URL}`.
- HikariCP must include `connection-timeout`, `idle-timeout`, `max-lifetime`.

### 10. JPA — ddl-auto: none + Hibernate Batching + JDBC time zone

```yaml
spring:
  jpa:
    hibernate:
      ddl-auto: none
    properties:
      hibernate:
        order_inserts: true
        order_updates: true
        jdbc:
          time_zone: UTC
```

- `ddl-auto` is `none` (Flyway owns DDL), never `validate` (which fails on column ordering differences).
- `order_inserts` and `order_updates` enable JDBC batch optimisation.
- `hibernate.jdbc.time_zone: UTC` is mandatory — also listed in §11 with Jackson; keep a single merged `spring.jpa.properties.hibernate` tree in real YAML (no duplicate `hibernate:` keys).

### 11. Jackson — UTC (`spring` block)

```yaml
spring:
  jackson:
    time-zone: UTC
```

- **`spring.jackson.time-zone: UTC`** — mandatory in base `application.yml` (may be repeated under a profile only if overriding for a documented exception — default is UTC everywhere).
- **`hibernate.jdbc.time_zone: UTC`** — defined in §10 under the same `spring.jpa.properties.hibernate` tree as batching options; do not split into a second duplicate `hibernate:` key.
- The service **`Dockerfile`** must pass **`-Duser.timezone=UTC`** per **`architecture`** skill — YAML alone does not set the JVM default.

---

## Mandatory application-local.yml Blocks

### AWS Parameter Store Disabled

```yaml
spring:
  config:
    activate:
      on-profile: local

  cloud:
    aws:
      parameterstore:
        enabled: false
      region:
        static: ap-south-1
```

- Without `parameterstore.enabled: false`, local startup attempts to connect to AWS and fails.
- `on-profile: local` must be present.

### Schema Qualifier

```yaml
spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/${DB_NAME:{service}_local}?currentSchema={service}_local
  jpa:
    properties:
      hibernate:
        default_schema: {service}_local
        format_sql: true
  flyway:
    schemas: {service}_local
```

- Local uses a named schema (not `public`) to avoid collisions when multiple services share a local Postgres.
- `format_sql: true` for readable SQL in local logs.

### Reduced Retry / Outbox for Fast Iteration

```yaml
{service}:
  parameters:
    optimistic-lock-max-retries: 2
    outbox:
      poll-interval-ms: 1000
      max-retries: 3
```

### Verbose Logging

```yaml
logging:
  level:
    io.wiom.{service}: DEBUG
    org.hibernate.SQL: DEBUG
    org.hibernate.orm.jdbc.bind: TRACE
```

- `orm.jdbc.bind: TRACE` shows bind parameter values — essential for local debugging.

### Health Details Always

```yaml
management:
  endpoint:
    health:
      show-details: always
```

---

## Mandatory Profile Blocks (dev / staging / prod)

Every profile YAML must include:

1. `spring.config.activate.on-profile: {profile}` (except prod which may omit for implicit activation).
2. `spring.datasource` with `${DB_HOST}`, `${DB_PORT}`, `${DB_NAME}` — never localhost.
3. `spring.flyway.schemas: ${DB_NAME}` (dev/staging) or `public` (prod).
4. `payment.parameters.optimistic-lock-max-retries` (3 for dev/staging, inherited for prod).
5. `payment.parameters.outbox` overrides matching the environment.
6. `logging.level` tuned per environment (DEBUG for dev, INFO for staging, WARN for prod).
7. `management.endpoint.health.show-details` (`when_authorized` for dev/staging, `never` for prod).

Prod additionally:
- `hikari.maximum-pool-size: 15`, `minimum-idle: 5`.
- `registry-service.url: ${ROUTING_REGISTRY_SERVICE_URL}` (no default — must be provided).

---

## Key Principles

1. **Type-safe binding** — `@ConfigurationProperties` + `@Validated` for compile-time safety
2. **Clock abstraction** — `ClockService` interface with `SystemClockService` (prod) and `OverridableClockService` (test, `@Profile("test")`)
3. **`@PostConstruct` validation** — catch cross-parameter constraint violations at startup
4. **ISO-8601 durations** — use `PT72H`, `PT30M` format for Duration fields
5. **Environment variables** — `${VAR_NAME:default}` pattern for all externalized values
6. **Constitutional parameters** — some parameters (P15) cannot be overridden for any reason
7. **Snake_case JSON** — `PropertyNamingStrategies.SNAKE_CASE` + `JavaTimeModule` as standard
8. **No `Jdk8Module`** — `jackson-datatype-jdk8` is not a dependency and `Jdk8Module` must not be imported. Java 21 + Spring Boot 4.x handles `Optional` natively. Only `JavaTimeModule` is needed for custom `ObjectMapper` beans.
9. **UTC everywhere** — JVM `-Duser.timezone=UTC` in `Dockerfile` (**`architecture`**), plus `spring.jackson.time-zone: UTC` and `spring.jpa.properties.hibernate.jdbc.time_zone: UTC` in YAML (this skill).
10. **Clock-only current time** — business code in `api/`, `application/`, and `domain/` must read time through `ClockService`; direct `Instant.now()` / `LocalDate.now()` calls are forbidden outside clock implementation classes and tests.

## Verification Checklist (Mandatory — run after YAML generation)

| # | Check | Blocker? |
|---|-------|----------|
| Y1 | `namastack.outbox` block present with poll-interval, batch-size, retry (exponential) | Yes |
| Y2 | `registry-service.producers` has one entry per non-INTERNAL emitted event | Yes |
| Y3 | `registry-service.subscriptions` has one entry per consumed event, with `${SELF_URL}` | Yes |
| Y4 | `{service}.app.identity` block present if service reads JWT claims | Yes |
| Y5 | `{service}.parameters.optimistic-lock-*` all 4 keys present if any `@Version` entity | Yes |
| Y6 | `aws.scheduler` block present with `schedule-group` if EventBridge used | Yes |
| Y7 | `springdoc` block present | No (warning) |
| Y8 | `management.endpoints.web.exposure.include` contains `prometheus` | Yes |
| Y9 | `auth.permit.url` and `auth.permit.api-key` both have `${...}` with defaults | Yes |
| Y10 | Datasource URL uses `${DB_HOST}:${DB_PORT}/${DB_NAME}` — not monolithic | Yes |
| Y11 | `jpa.hibernate.ddl-auto: none` — not `validate` | Yes |
| Y12 | `application-local.yml` has `cloud.aws.parameterstore.enabled: false` | Yes |
| Y13 | `application-local.yml` has schema qualifier in datasource URL, JPA, and Flyway | Yes |
| Y14 | `application-local.yml` has `org.hibernate.orm.jdbc.bind: TRACE` | No (warning) |
| Y15 | No profile YAML uses `always` for `health.show-details` except local | Yes |
| Y16 | Every `dispatch-token` / `bearer-token` / `api-key` value is `${...}` — never literal | Yes |
| Y17 | `spring.jackson.time-zone: UTC` present in base `application.yml` | Yes |
| Y18 | `spring.jpa.properties.hibernate.jdbc.time_zone: UTC` present (under `hibernate.jdbc`) | Yes |
| Y19 | No direct `Instant.now(` / `LocalDate.now(` / `LocalDateTime.now(` / `ZonedDateTime.now(` in business code (`api/`, `application/`, `domain/`) outside clock classes/tests | Yes |
